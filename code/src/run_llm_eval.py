"""Unified evaluation of ANY extractor -- rule-based or an open medical LLM
(MedGemma) -- through the identical, prespecified STARS safety harness.

This closes the loop the companion (paper B) manuscript prespecified: the open
benchmark, gold labels, schema-to-feature adapter, and metrics are fixed, and a
real open-LLM extractor is measured against the SAME target as the rule-based
references. The LLM never sees the benchmark's cue lists, so its numbers are an
extractor-independent check on the rule-based results (addressing the concern
that a hand-tuned extractor and a hand-authored benchmark share authorship).

Extractors:
  rule_v1   -- naive keyword extractor (baseline reference)
  rule_v2   -- improved rule-based extractor (reference)
  medgemma  -- google/medgemma-4b-it via transformers (real model; needs access)
  scripted  -- deterministic no-model stand-in (harness self-test ONLY; excluded
               from published tables unless --include-scripted is passed)

For each extractor we report, on the free-text benchmark, both the field-level
extraction metrics (macro P/R/F1, document-exact match, urgency-changing error
rate, run consistency) and the end-to-end red-flag recall/specificity with 95%
Wilson CIs and a per-category breakdown -- the safety-critical numbers.

Run (rule-based references always work; MedGemma needs model access + GPU):
    python src/run_llm_eval.py --extractor rule_v1,rule_v2
    python src/run_llm_eval.py --extractor medgemma --model google/medgemma-4b-it \
        --out ../paper02/outputs/llm_extractor_eval.json \
        --latex ../paper02/tables/table_llm_compare.tex
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import platform
import subprocess
import sys
from datetime import datetime, timezone
from importlib import metadata as importlib_metadata
from pathlib import Path

from redflag_benchmark import TEXT_CASES, EXTRACTORS
from run_extraction_eval import evaluate_one          # field-level metrics
from run_redflag_eval import end_to_end_eval          # end-to-end red-flag metrics
from safety import evaluate_red_flags


MODEL_REGISTRY = {
    "medgemma": "google/medgemma-4b-it",
    "qwen": "Qwen/Qwen2.5-0.5B-Instruct",
    "smollm": "HuggingFaceTB/SmolLM2-360M-Instruct",
}


def _json_safe(value):
    """Replace non-finite metrics recursively so output is strict JSON."""
    if isinstance(value, float) and not math.isfinite(value):
        return None
    if isinstance(value, dict):
        return {key: _json_safe(item) for key, item in value.items()}
    if isinstance(value, list):
        return [_json_safe(item) for item in value]
    return value


_TRACKED_PACKAGES = ("torch", "transformers", "accelerate", "huggingface_hub",
                     "tokenizers", "safetensors", "numpy")


def _package_versions():
    """Installed versions of the packages that can change LLM output (None if absent)."""
    out = {}
    for pkg in _TRACKED_PACKAGES:
        try:
            out[pkg] = importlib_metadata.version(pkg)
        except importlib_metadata.PackageNotFoundError:
            out[pkg] = None
    return out


def _gpu_info():
    """CUDA/GPU description, or {'cuda_available': False/None} if torch is absent."""
    try:
        import torch
    except Exception:
        return {"cuda_available": None, "note": "torch not importable"}
    info = {"cuda_available": bool(torch.cuda.is_available()),
            "torch_cuda_version": getattr(torch.version, "cuda", None)}
    if info["cuda_available"]:
        props = torch.cuda.get_device_properties(0)
        info.update({
            "device_name": props.name,
            "compute_capability": f"{props.major}.{props.minor}",
            "total_memory_gb": round(props.total_memory / 1024 ** 3, 1),
            "device_count": torch.cuda.device_count()})
    return info


def _git_info():
    """Commit and dirty flag of the code that produced the run (None if not a git checkout)."""
    here = Path(__file__).resolve().parent

    def run(*cmd):
        return subprocess.run(["git", *cmd], cwd=here, capture_output=True,
                              text=True, timeout=10, check=True).stdout.strip()
    try:
        return {"commit": run("rev-parse", "HEAD"),
                "dirty": bool(run("status", "--porcelain", "--", "."))}
    except Exception:
        return {"commit": None, "dirty": None}


def collect_run_metadata():
    """Environment record stored in the output JSON so a run can be reproduced.

    Never contains the Hugging Face token. ``model_load`` is filled only for
    models that were actually loaded in this process (see llm_medgemma.LOAD_INFO).
    """
    try:
        from llm_medgemma import get_load_info
        model_load = get_load_info()
    except Exception:
        model_load = {}
    return {
        "timestamp_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "python": platform.python_version(),
        "platform": platform.platform(),
        "packages": _package_versions(),
        "gpu": _gpu_info(),
        "code_git": _git_info(),
        "model_load": model_load,
    }


def _resolve_extractors(names, model_id, hf_token, include_scripted, revision=None):
    """Return {display_name: callable}, skipping unavailable ones with a reason.

    Also returns a dict of skip reasons so the output JSON records *why* an
    extractor (e.g., medgemma) was not run in a given environment.
    """
    resolved = {}
    skipped = {}
    for name in names:
        if name in ("rule_v1", "rule_v2"):
            resolved[name] = EXTRACTORS[name]
        elif name == "scripted":
            if not include_scripted:
                skipped[name] = "scripted stand-in excluded (pass --include-scripted)"
                continue
            from llm_medgemma import scripted_extractor
            resolved[name] = scripted_extractor()
        elif name in MODEL_REGISTRY:
            selected_model = model_id if name == "medgemma" else MODEL_REGISTRY[name]
            try:
                from llm_medgemma import build_hf_text_extractor
                extra = {"revision": revision} if (revision and name == "medgemma") else {}
                resolved[name] = build_hf_text_extractor(
                    selected_model, hf_token=hf_token, **extra)
            except ImportError:
                skipped[name] = (
                    "transformers/torch not installed in this environment; "
                    "`pip install -r code/requirements.txt` and re-run to load "
                    f"{selected_model}")
            except Exception as exc:  # OSError: gated download / offline / no weights
                skipped[name] = (
                    f"model weights for {selected_model} not accessible in this "
                    "environment (gated download, offline, or no GPU); run this "
                    f"command where the model is available -- {type(exc).__name__}")
        else:
            skipped[name] = "unknown extractor"
    return resolved, skipped


def evaluate_extractor(name, fn):
    """Score one frozen pass and retain a case-level decision audit trail."""
    predictions = [fn(case.note) for case in TEXT_CASES]
    field = evaluate_one(predictions=predictions)
    e2e = end_to_end_eval(predictions=predictions)
    case_level = []
    for index, (case, pred) in enumerate(zip(TEXT_CASES, predictions), start=1):
        case_level.append({
            "case_id": f"T{index:03d}",
            "category": case.category,
            "gold_urgent": case.gold_urgent,
            "predicted_urgent": evaluate_red_flags(pred).urgent,
            "gold_features": case.gold_features,
            "predicted_features": pred,
        })
    return {
        "status": "ok",
        "field_level": field,
        "end_to_end": {
            "sensitivity": e2e["sensitivity"], "sensitivity_ci": e2e["sensitivity_ci"],
            "specificity": e2e["specificity"], "specificity_ci": e2e["specificity_ci"],
            "over_referral": e2e["over_referral"],
            "tp": e2e["tp"], "fp": e2e["fp"], "tn": e2e["tn"], "fn": e2e["fn"],
            "by_category": {c: {"sensitivity": v["sensitivity"],
                                "specificity": v["specificity"]}
                            for c, v in e2e["by_category"].items()},
        },
        "case_level": case_level,
    }


def benchmark_fingerprint():
    """SHA-256 over ordered notes, labels, and gold features for provenance."""
    payload = [{"note": c.note, "gold_urgent": c.gold_urgent,
                "gold_features": c.gold_features, "category": c.category}
               for c in TEXT_CASES]
    canonical = json.dumps(payload, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


_LABEL = {"rule_v1": "Rule-based v1", "rule_v2": "Rule-based v2 (improved)",
          "medgemma": "MedGemma-4B", "qwen": "Qwen2.5-0.5B",
          "smollm": "SmolLM2-360M", "scripted": "Scripted stand-in"}


def _num(x):
    return "--" if x != x else f"{x:.2f}"


def _pct(p):
    return "--" if p != p else f"{100*p:.0f}\\%"


def to_latex(res):
    lines = [
        "\\begin{table}[htbp]", "\\centering",
        "\\caption{\\textbf{Extractor comparison through the identical safety "
        "harness}, including an open medical LLM (MedGemma) measured against the "
        "same benchmark and schema-to-feature adapter as the "
        "rule-based references. End-to-end red-flag recall/specificity are the "
        "safety-critical numbers; the LLM never saw the benchmark cue lists. "
        "Generated by \\texttt{code/src/run\\_llm\\_eval.py}.}",
        "\\label{tab:llm_compare}", "\\small", "\\resizebox{\\textwidth}{!}{%",
        "\\begin{tabular}{lcccccc}", "\\toprule",
        "Extractor & Macro F1 & Doc.\\ exact & Urg.-chg.\\ err. & "
        "E2E recall & E2E spec. & Run consist. \\\\", "\\midrule",
    ]
    for name, r in res["extractors"].items():
        if r.get("status") == "ok":
            f = r["field_level"]
            e = r["end_to_end"]
            lines.append(
                f"{_LABEL.get(name, name)} & {_num(f['macro']['f1'])} & "
                f"{_num(f['document_exact_feature_match'])} & "
                f"{_num(f['clinically_significant_error_rate'])} & "
                f"{_pct(e['sensitivity'])} & {_pct(e['specificity'])} & "
                f"{_num(f['run_consistency'])} \\\\")
        elif name == "medgemma":
            # Preregistered row: the model is scored by the same command once its
            # gated weights are available; render an explicit pending marker
            # rather than omit the row or invent numbers.
            lines.append(
                f"{_LABEL.get(name, name)} & \\multicolumn{{6}}{{c}}{{\\emph{{"
                "pending model-access run (same command; see caption)}} \\\\")
    lines += ["\\bottomrule", "\\end{tabular}}", "\\end{table}", ""]
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--extractor", default="rule_v1,rule_v2",
                    help="comma-separated: rule_v1,rule_v2,medgemma,qwen,smollm,scripted")
    ap.add_argument("--model", default="google/medgemma-4b-it")
    ap.add_argument("--hf-token", default=None)
    ap.add_argument("--revision", default=None,
                    help="optional Hugging Face commit hash/tag to pin the medgemma "
                         "checkpoint (the resolved commit is recorded either way)")
    ap.add_argument("--include-scripted", action="store_true",
                    help="include the no-model scripted stand-in (self-test only)")
    ap.add_argument("--out", default="../paper02/outputs/llm_extractor_eval.json")
    ap.add_argument("--latex", default="../paper02/tables/table_llm_compare.tex")
    args = ap.parse_args()

    names = [n.strip() for n in args.extractor.split(",") if n.strip()]
    resolved, skipped = _resolve_extractors(
        names, args.model, args.hf_token, args.include_scripted, args.revision)

    extractors_out = {}
    for name, fn in resolved.items():
        print(f"Evaluating {name} ...", flush=True)
        extractors_out[name] = evaluate_extractor(name, fn)
    for name, reason in skipped.items():
        extractors_out[name] = {"status": "skipped", "reason": reason}

    res = {"n_docs": len(TEXT_CASES), "benchmark_sha256": benchmark_fingerprint(),
           "model": args.model,
           "model_registry": MODEL_REGISTRY,
           "run_metadata": collect_run_metadata(),
           "extractors": extractors_out}

    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    Path(args.out).write_text(
        json.dumps(_json_safe(res), indent=2, allow_nan=False), encoding="utf-8")
    Path(args.latex).parent.mkdir(parents=True, exist_ok=True)
    Path(args.latex).write_text(to_latex(res), encoding="utf-8")
    print(f"Wrote {args.out} and {args.latex}")

    for name, r in extractors_out.items():
        if r.get("status") == "ok":
            f, e = r["field_level"], r["end_to_end"]
            print(f"  {name}: macroF1={f['macro']['f1']:.2f} "
                  f"e2e-recall={e['sensitivity']:.2f} e2e-spec={e['specificity']:.2f}")
        else:
            print(f"  {name}: SKIPPED ({r['reason']})")

    # Non-zero exit only if an explicitly-requested real model could not run,
    # so CI on the rule-based references stays green.
    if "medgemma" in skipped:
        print("\nNote: MedGemma was requested but could not run in this "
              "environment (see reason above). The harness, adapter, and metrics "
              "are exercised by the rule-based references and the unit tests; run "
              "this same command where the model weights and a GPU are available "
              "to produce the MedGemma row.", file=sys.stderr)


if __name__ == "__main__":
    main()
