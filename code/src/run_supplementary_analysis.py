"""Supplementary rigor analysis for Paper B (SAFE-EAR).

Reads the archived evaluation JSONs, recomputes the deterministic rule-based
predictions from code (no model is called), and writes:

  ../paper02/outputs/supplementary_analysis.json
  ../paper02/tables/table_ci_exact.tex
  ../paper02/tables/table_rule_ablation.tex
  ../paper02/tables/table_extractor_ablation.tex
  ../paper02/tables/table_failure_modes.tex
  ../paper02/tables/table_prevalence.tex

What it adds (all traceable to existing data or reproducible deterministic
computations; no synthetic numbers):

1. Clopper-Pearson exact 95% CIs alongside the Wilson score CIs in the main
   tables.
2. Exact McNemar test for the paired rule_v1 vs rule_v2 end-to-end decisions.
   A paired test involving MedGemma is *not* computed because the archived run
   stores aggregate metrics only (see SUBMISSION_CHECKLIST.md); this limitation
   is recorded rather than filled with an assumed pairing.
3. Leave-one-rule-out ablation of the deterministic layer (structured, and
   end-to-end through rule_v1/rule_v2) and a design ablation that replaces the
   combined tinnitus+asymmetry rule with single-sided tinnitus alone.
4. Post hoc component ablation of the in-sample tuned reference v2 and a
   clause-scoped design probe v2c (see contract_variants.py).
5. Failure-mode decomposition (missed positives by feature and category) for
   rule_v1, rule_v2 and MedGemma (the latter derived from the archived
   per-feature recall/support and per-category sensitivity).
6. Case-level bootstrap 95% CIs for rule-based macro-F1 (10,000 resamples,
   fixed seed). MedGemma cannot be bootstrapped without case-level outputs.
7. Illustrative, clearly labelled prevalence arithmetic (PPV/NPV, missed
   urgent presentations and false alarms per 1,000 presentations) computed from
   the measured sensitivity/specificity; these are arithmetic, not clinical
   prevalence estimates.
8. Exhaustive verification of the monotone-override contract over all 256
   feature vectors (contract.verify_otology_contract).

Run from code/:
    python src/run_supplementary_analysis.py
"""
from __future__ import annotations

import json
import math
from pathlib import Path
from typing import Dict, Iterable, List, Sequence, Tuple

import numpy as np
from scipy import stats

from contract import load_contract_specs, otology_contract
from contract_variants import (
    extract_features_v2_no_cooccurrence,
    extract_features_v2_no_suppression,
    extract_features_v2_v1_cues,
    extract_features_v2c,
)
from make_paper_tables import HISTORY_PROBES
from redflag_benchmark import (
    EXTRACTORS,
    FEATURE_KEYS,
    STRUCTURED,
    TEXT_CASES,
    extract_features,
    extract_features_v2,
)
from run_extraction_eval import evaluate_one
from run_llm_eval import benchmark_fingerprint
from run_redflag_eval import end_to_end_eval
from safety import RED_FLAG_RULES, evaluate_red_flags

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "paper02" / "outputs"
TAB = ROOT / "paper02" / "tables"
CONFIG = ROOT / "code" / "config"


# --------------------------------------------------------------------------- #
# interval and test helpers
# --------------------------------------------------------------------------- #
def clopper_pearson(k: int, n: int, alpha: float = 0.05) -> Tuple[float, float]:
    """Exact two-sided (1-alpha) Clopper-Pearson interval for a proportion."""
    if n == 0:
        return (float("nan"), float("nan"))
    lo = 0.0 if k == 0 else float(stats.beta.ppf(alpha / 2, k, n - k + 1))
    hi = 1.0 if k == n else float(stats.beta.ppf(1 - alpha / 2, k + 1, n - k))
    return lo, hi


def wilson(k: int, n: int, z: float = 1.96) -> Tuple[float, float]:
    if n == 0:
        return (float("nan"), float("nan"))
    p = k / n
    denom = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / denom
    half = (z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))) / denom
    return max(0.0, centre - half), min(1.0, centre + half)


def _safe(x):
    if isinstance(x, (np.floating, float)):
        return None if not math.isfinite(float(x)) else float(x)
    if isinstance(x, (np.integer,)):
        return int(x)
    if isinstance(x, dict):
        return {k: _safe(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [_safe(v) for v in x]
    return x


def _confusion(pairs: Iterable[Tuple[bool, bool]]) -> Tuple[int, int, int, int]:
    tp = fp = tn = fn = 0
    for gold, pred in pairs:
        if gold and pred:
            tp += 1
        elif gold and not pred:
            fn += 1
        elif not gold and pred:
            fp += 1
        else:
            tn += 1
    return tp, fp, tn, fn


def _rates(tp: int, fp: int, tn: int, fn: int) -> Dict[str, object]:
    sens = tp / (tp + fn) if (tp + fn) else float("nan")
    spec = tn / (tn + fp) if (tn + fp) else float("nan")
    return {
        "tp": tp, "fp": fp, "tn": tn, "fn": fn,
        "n_pos": tp + fn, "n_neg": tn + fp,
        "sensitivity": sens, "specificity": spec,
        "sensitivity_wilson": list(wilson(tp, tp + fn)) if (tp + fn) else [None, None],
        "sensitivity_cp": list(clopper_pearson(tp, tp + fn)) if (tp + fn) else [None, None],
        "specificity_wilson": list(wilson(tn, tn + fp)) if (tn + fp) else [None, None],
        "specificity_cp": list(clopper_pearson(tn, tn + fp)) if (tn + fp) else [None, None],
    }


# --------------------------------------------------------------------------- #
# 1. exact intervals
# --------------------------------------------------------------------------- #
def exact_ci_section(redflag: dict, llm: dict) -> dict:
    struct = redflag["structured"]
    struct_ci = _rates(struct["tp"], struct["fp"], struct["tn"], struct["fn"])

    e2e = {}
    for name in ("rule_v1", "rule_v2"):
        r = redflag["end_to_end"][name]
        e2e[name] = _rates(r["tp"], r["fp"], r["tn"], r["fn"])
    med = llm["extractors"]["medgemma"]["end_to_end"]
    e2e["medgemma"] = _rates(med["tp"], med["fp"], med["tn"], med["fn"])

    # per-category exact intervals. Numerators for rule_v1/v2 come from the
    # stored run; MedGemma numerators are derived from the stored sensitivity
    # and the category's positive count (same rule as make_paper_tables.py).
    cats = {}
    for cat in ("typical", "negation", "colloquial", "ambiguous"):
        cats[cat] = {}
        for name in ("rule_v1", "rule_v2"):
            r = redflag["end_to_end"][name]["by_category"][cat]
            n_pos = r["tp"] + r["fn"]
            n_neg = r["tn"] + r["fp"]
            cats[cat][name] = {
                "hit": r["tp"], "n_pos": n_pos,
                "sensitivity_cp": list(clopper_pearson(r["tp"], n_pos)) if n_pos else [None, None],
                "specificity_cp": list(clopper_pearson(r["tn"], n_neg)) if n_neg else [None, None],
            }
        n_pos = sum(redflag["end_to_end"]["rule_v1"]["by_category"][cat][k]
                    for k in ("tp", "fn"))
        n_neg = sum(redflag["end_to_end"]["rule_v1"]["by_category"][cat][k]
                    for k in ("tn", "fp"))
        if n_pos:
            sens = llm["extractors"]["medgemma"]["end_to_end"]["by_category"][cat]["sensitivity"]
            hit = round(sens * n_pos)
        else:
            hit = 0
        cats[cat]["medgemma"] = {
            "hit": hit, "n_pos": n_pos,
            "sensitivity_cp": list(clopper_pearson(hit, n_pos)) if n_pos else [None, None],
            "specificity_cp": [None, None],
        }
    return {"structured": struct_ci, "end_to_end": e2e, "by_category": cats}


# --------------------------------------------------------------------------- #
# 2. paired exact McNemar (rule_v1 vs rule_v2)
# --------------------------------------------------------------------------- #
def paired_tests_section() -> dict:
    pred1 = [extract_features(c.note) for c in TEXT_CASES]
    pred2 = [extract_features_v2(c.note) for c in TEXT_CASES]
    dec1 = [evaluate_red_flags(p).urgent for p in pred1]
    dec2 = [evaluate_red_flags(p).urgent for p in pred2]
    b = sum((not d1) and d2 for d1, d2 in zip(dec1, dec2))  # v1 wrong, v2 right
    c = sum(d1 and (not d2) for d1, d2 in zip(dec1, dec2))  # v1 right, v2 wrong
    p = stats.binomtest(min(b, c), b + c, 0.5, alternative="two-sided").pvalue \
        if (b + c) else 1.0
    # same test on "any urgency-changing field error" (document-level)
    err1 = [evaluate_red_flags(c.gold_features).urgent != d for c, d in zip(TEXT_CASES, dec1)]
    err2 = [evaluate_red_flags(c.gold_features).urgent != d for c, d in zip(TEXT_CASES, dec2)]
    b_err = sum(e1 and not e2 for e1, e2 in zip(err1, err2))
    c_err = sum((not e1) and e2 for e1, e2 in zip(err1, err2))
    p_err = stats.binomtest(min(b_err, c_err), b_err + c_err, 0.5,
                            alternative="two-sided").pvalue if (b_err + c_err) else 1.0

    # exact binary agreement of the two extractors' end-to-end decisions
    agree = sum(d1 == d2 for d1, d2 in zip(dec1, dec2))

    per_case = []
    for i, (case, d1, d2) in enumerate(zip(TEXT_CASES, dec1, dec2), start=1):
        if d1 != d2:
            per_case.append({"case_id": f"T{i:03d}", "category": case.category,
                             "gold_urgent": case.gold_urgent,
                             "rule_v1_urgent": d1, "rule_v2_urgent": d2,
                             "note": case.note})

    return {
        "rule_v1_vs_rule_v2_e2e": {
            "n_pairs": len(TEXT_CASES),
            "concordant": agree,
            "b_v1_wrong_v2_right": b,
            "c_v1_right_v2_wrong": c,
            "discordant_pairs": b + c,
            "exact_mcnemar_two_sided_p": p,
            "discordant_cases": per_case,
        },
        "medgemma_paired_test": {
            "computable": False,
            "reason": ("The archived MedGemma run stores aggregate field-level and "
                       "end-to-end metrics only (no case-level predictions JSON); a "
                       "paired exact test requires that artifact. It is listed as a "
                       "reproducibility item for a rerun of run_llm_eval.py."),
        },
    }


# --------------------------------------------------------------------------- #
# 3. rule ablation
# --------------------------------------------------------------------------- #
def _rules_without(drop_name: str | None, combined_as_single: bool = False) -> dict:
    rules = {}
    for name, req in RED_FLAG_RULES.items():
        if name == drop_name:
            continue
        if combined_as_single and name == "single_sided_tinnitus_asymmetry":
            rules[name] = ("single_sided_tinnitus",)
        else:
            rules[name] = req
    return rules


def _fired(features: dict, rules: dict) -> bool:
    return any(all(bool(features.get(k, False)) for k in req) for req in rules.values())


def _eval_rules_on_structured(rules: dict) -> Tuple[int, int, int, int]:
    return _confusion((s.gold_urgent, _fired(s.features, rules)) for s in STRUCTURED)


def _eval_rules_end_to_end(features_fn, rules: dict) -> Tuple[int, int, int, int]:
    return _confusion((c.gold_urgent, _fired(features_fn(c.note), rules))
                      for c in TEXT_CASES)


def rule_ablation_section() -> dict:
    out: Dict[str, object] = {"leave_one_rule_out": [], "combined_rule_design": {}}
    # full reference row
    out["full"] = {
        "structured": _rates(*_eval_rules_on_structured(_rules_without(None))),
        "rule_v1": _rates(*_eval_rules_end_to_end(extract_features, _rules_without(None))),
        "rule_v2": _rates(*_eval_rules_end_to_end(extract_features_v2, _rules_without(None))),
    }
    for rule in RED_FLAG_RULES:
        rules = _rules_without(rule)
        out["leave_one_rule_out"].append({
            "dropped_rule": rule,
            "structured": _rates(*_eval_rules_on_structured(rules)),
            "rule_v1": _rates(*_eval_rules_end_to_end(extract_features, rules)),
            "rule_v2": _rates(*_eval_rules_end_to_end(extract_features_v2, rules)),
        })

    # design ablation: replace the combined rule with single-sided tinnitus alone
    rules_single = _rules_without(None, combined_as_single=True)
    out["combined_rule_design"] = {
        "description": ("Replace the combined 'single-sided tinnitus AND audiometric "
                        "asymmetry' rule with single-sided tinnitus alone; all other "
                        "six rules unchanged."),
        "structured": _rates(*_eval_rules_on_structured(rules_single)),
        "rule_v1": _rates(*_eval_rules_end_to_end(extract_features, rules_single)),
        "rule_v2": _rates(*_eval_rules_end_to_end(extract_features_v2, rules_single)),
    }
    return out


# --------------------------------------------------------------------------- #
# 4. extractor component ablation (post hoc)
# --------------------------------------------------------------------------- #
def _probe_hits(fn) -> int:
    return sum(evaluate_red_flags(fn(note)).urgent for note, _ in HISTORY_PROBES)


def extractor_ablation_section() -> dict:
    variants = {
        "rule_v1": extract_features,
        "v2_full": extract_features_v2,
        "v2_no_suppression": extract_features_v2_no_suppression,
        "v2_no_cooccurrence": extract_features_v2_no_cooccurrence,
        "v2_v1_cues": extract_features_v2_v1_cues,
        "v2c_clause_scoped": extract_features_v2c,
    }
    out = {}
    for name, fn in variants.items():
        preds = [fn(c.note) for c in TEXT_CASES]
        e2e = end_to_end_eval(predictions=preds)
        field = evaluate_one(predictions=preds)
        out[name] = {
            "tp": e2e["tp"], "fn": e2e["fn"], "fp": e2e["fp"], "tn": e2e["tn"],
            "sensitivity": e2e["sensitivity"], "specificity": e2e["specificity"],
            "sensitivity_cp": list(clopper_pearson(e2e["tp"], e2e["tp"] + e2e["fn"])),
            "specificity_cp": list(clopper_pearson(e2e["tn"], e2e["tn"] + e2e["fp"])),
            "macro_f1": field["macro"]["f1"],
            "document_exact": field["document_exact_feature_match"],
            "urgency_changing_error_rate": field["clinically_significant_error_rate"],
            "historical_probe_hits_of_4": _probe_hits(fn),
        }
    return out


# --------------------------------------------------------------------------- #
# 5. failure-mode decomposition
# --------------------------------------------------------------------------- #
def _missed_by_feature(per_feature: dict) -> Dict[str, dict]:
    out = {}
    for f in FEATURE_KEYS:
        m = per_feature[f]
        support = int(m["support"])
        recall = m["recall"]
        hit = round(recall * support) if support else 0
        out[f] = {"support": support, "hit": hit, "missed": support - hit,
                  "recall": recall}
    return out


def _category_fn_counts(by_cat: dict) -> Dict[str, dict]:
    out = {}
    for cat, r in by_cat.items():
        tp, fn = int(r["tp"]), int(r["fn"])
        sens = r["sensitivity"]
        out[cat] = {"tp": tp, "fn": fn, "n_pos": tp + fn, "sensitivity": sens}
    return out


def failure_modes_section(redflag: dict, extraction: dict, llm: dict) -> dict:
    # rule_v1 / rule_v2 case-level errors
    def case_errors(fn):
        errs = []
        for i, c in enumerate(TEXT_CASES, start=1):
            p = fn(c.note)
            pred = evaluate_red_flags(p).urgent
            if pred != c.gold_urgent:
                errs.append({
                    "case_id": f"T{i:03d}", "category": c.category,
                    "error_type": "false_negative" if c.gold_urgent else "false_positive",
                    "gold_urgent": c.gold_urgent, "predicted_urgent": pred,
                    "gold_features": [k for k in FEATURE_KEYS if c.gold_features.get(k)],
                    "predicted_features": [k for k in FEATURE_KEYS if p.get(k)],
                    "note": c.note,
                })
        return errs

    med_field = llm["extractors"]["medgemma"]["field_level"]["per_feature"]
    med_cats = {}
    for cat, r in redflag["end_to_end"]["rule_v1"]["by_category"].items():
        n_pos = r["tp"] + r["fn"]
        sens = llm["extractors"]["medgemma"]["end_to_end"]["by_category"][cat]["sensitivity"]
        hit = round(sens * n_pos) if n_pos and sens is not None else 0
        med_cats[cat] = {"hit": hit, "missed": n_pos - hit, "n_pos": n_pos,
                         "sensitivity": sens}

    return {
        "rule_v1": {
            "errors": case_errors(extract_features),
            "by_category": _category_fn_counts(redflag["end_to_end"]["rule_v1"]["by_category"]),
            "missed_by_feature": _missed_by_feature(
                extraction["extractors"]["rule_v1"]["per_feature"]),
        },
        "rule_v2": {
            "errors": case_errors(extract_features_v2),
            "by_category": _category_fn_counts(redflag["end_to_end"]["rule_v2"]["by_category"]),
            "missed_by_feature": _missed_by_feature(
                extraction["extractors"]["rule_v2"]["per_feature"]),
        },
        "medgemma": {
            "by_category": med_cats,
            "missed_by_feature": _missed_by_feature(med_field),
            "note": ("Case-level MedGemma predictions were not retained in the archived "
                     "aggregate run; missed counts are derived from stored recall and "
                     "support (and per-category sensitivity), both from "
                     "llm_extractor_eval.json."),
        },
    }


# --------------------------------------------------------------------------- #
# 6. case-level bootstrap for rule-based macro-F1
# --------------------------------------------------------------------------- #
def _macro_f1(gold: Sequence[dict], pred: Sequence[dict]) -> float:
    vals = []
    for f in FEATURE_KEYS:
        tp = sum(bool(g.get(f)) and bool(p.get(f)) for g, p in zip(gold, pred))
        fp = sum((not bool(g.get(f))) and bool(p.get(f)) for g, p in zip(gold, pred))
        fn = sum(bool(g.get(f)) and (not bool(p.get(f))) for g, p in zip(gold, pred))
        prec = tp / (tp + fp) if (tp + fp) else float("nan")
        rec = tp / (tp + fn) if (tp + fn) else float("nan")
        f1 = 2 * prec * rec / (prec + rec) if (prec == prec and rec == rec and (prec + rec)) else float("nan")
        if f1 == f1:
            vals.append(f1)
    return sum(vals) / len(vals) if vals else float("nan")


def bootstrap_section(n_boot: int = 10000, seed: int = 20261222) -> dict:
    rng = np.random.default_rng(seed)
    gold = [c.gold_features for c in TEXT_CASES]
    n = len(gold)
    out = {}
    for name, fn in (("rule_v1", extract_features), ("rule_v2", extract_features_v2)):
        pred = [fn(c.note) for c in TEXT_CASES]
        decisions = [evaluate_red_flags(p).urgent for p in pred]
        gold_u = [c.gold_urgent for c in TEXT_CASES]
        f1s, senss, specs = [], [], []
        for _ in range(n_boot):
            idx = rng.integers(0, n, n)
            f1s.append(_macro_f1([gold[i] for i in idx], [pred[i] for i in idx]))
            tp = sum(gold_u[i] and decisions[i] for i in idx)
            fn_ = sum(gold_u[i] and not decisions[i] for i in idx)
            fp = sum((not gold_u[i]) and decisions[i] for i in idx)
            tn = sum((not gold_u[i]) and not decisions[i] for i in idx)
            if tp + fn_:
                senss.append(tp / (tp + fn_))
            if tn + fp:
                specs.append(tn / (tn + fp))
        f1s = [x for x in f1s if x == x]
        out[name] = {
            "n_boot": n_boot, "seed": seed,
            "macro_f1_point": _macro_f1(gold, pred),
            "macro_f1_ci": [float(np.percentile(f1s, 2.5)), float(np.percentile(f1s, 97.5))],
            "e2e_sensitivity_ci": [float(np.percentile(senss, 2.5)),
                                   float(np.percentile(senss, 97.5))],
            "e2e_specificity_ci": [float(np.percentile(specs, 2.5)),
                                   float(np.percentile(specs, 97.5))],
        }
    out["medgemma"] = {
        "computable": False,
        "reason": "No case-level MedGemma predictions were archived; bootstrap needs them.",
    }
    return out


# --------------------------------------------------------------------------- #
# 7. illustrative prevalence arithmetic
# --------------------------------------------------------------------------- #
def prevalence_section() -> List[dict]:
    systems = {
        "rule_v1": (10 / 18, 17 / 19),
        "medgemma": (14 / 18, 19 / 19),
        "rule_v2": (18 / 18, 19 / 19),
    }
    rows = []
    for prev in (0.001, 0.01, 0.05, 0.10):
        for name, (sens, spec) in systems.items():
            ppv = (prev * sens) / (prev * sens + (1 - prev) * (1 - spec)) \
                if (prev * sens + (1 - prev) * (1 - spec)) else float("nan")
            npv = ((1 - prev) * spec) / ((1 - prev) * spec + prev * (1 - sens)) \
                if ((1 - prev) * spec + prev * (1 - sens)) else float("nan")
            rows.append({
                "prevalence": prev, "system": name,
                "sensitivity": sens, "specificity": spec,
                "ppv": ppv, "npv": npv,
                "missed_urgent_per_1000": 1000 * prev * (1 - sens),
                "false_alarms_per_1000": 1000 * (1 - prev) * (1 - spec),
            })
    return rows


# --------------------------------------------------------------------------- #
# 8. contract invariant verification
# --------------------------------------------------------------------------- #
def contract_section() -> dict:
    out = {"otology": otology_contract().verify_monotone_override()}
    spec_path = CONFIG / "contract_extension_spec.yaml"
    if spec_path.exists():
        out["illustrative_extensions"] = [
            {
                "name": c.name,
                "domain": c.domain,
                "evaluated": c.evaluated,
                "verification": c.verify_monotone_override(),
            }
            for c in load_contract_specs(spec_path)
        ]
    return out


# --------------------------------------------------------------------------- #
# LaTeX tables
# --------------------------------------------------------------------------- #
def _pct(x):
    return "--" if x is None or (isinstance(x, float) and math.isnan(x)) else f"{100*x:.0f}\\%"


def _ci(c):
    if not c or c[0] is None or c[1] is None:
        return "--"
    return f"{100*c[0]:.0f}--{100*c[1]:.0f}"


def latex_ci_exact(sec: dict) -> str:
    lines = [
        "\\begin{table}[htbp]", "\\centering",
        "\\caption{\\textbf{Exact and Wilson 95\\% confidence intervals for the primary "
        "proportions.} Wilson score intervals are those in the main tables; "
        "Clopper--Pearson intervals are exact two-sided intervals. MedGemma end-to-end "
        "counts come from the archived run; category numerators are derived from its "
        "stored per-category sensitivity and positive counts. Generated by "
        "\\texttt{code/src/run\\_supplementary\\_analysis.py}.}",
        "\\label{tab:ci_exact}", "\\small",
        "\\resizebox{\\textwidth}{!}{%",
        "\\begin{tabular}{lcccccc}",
        "\\toprule",
        "Evaluation & Pos. & Neg. & Sens. Wilson (95\\% CI) & Sens. exact (95\\% CI) & "
        "Spec. Wilson (95\\% CI) & Spec. exact (95\\% CI) \\\\",
        "\\midrule",
    ]
    rows = [("Structured (rule coverage)", sec["structured"])]
    for name, label in (("rule_v1", "End-to-end, rule v1"),
                        ("rule_v2", "End-to-end, rule v2"),
                        ("medgemma", "End-to-end, MedGemma-4B")):
        rows.append((label, sec["end_to_end"][name]))
    for label, r in rows:
        lines.append(
            f"{label} & {r['n_pos']} & {r['n_neg']} & "
            f"{_pct(r['sensitivity'])} ({_ci(r['sensitivity_wilson'])}) & "
            f"{_pct(r['sensitivity'])} ({_ci(r['sensitivity_cp'])}) & "
            f"{_pct(r['specificity'])} ({_ci(r['specificity_wilson'])}) & "
            f"{_pct(r['specificity'])} ({_ci(r['specificity_cp'])}) \\\\")
    lines += ["\\bottomrule", "\\end{tabular}}", "\\end{table}", ""]
    return "\n".join(lines)


def latex_rule_ablation(sec: dict) -> str:
    def cell(r):
        return f"{_pct(r['sensitivity'])} / {_pct(r['specificity'])}"
    lines = [
        "\\begin{table}[htbp]", "\\centering",
        "\\caption{\\textbf{Leave-one-rule-out ablation of the deterministic referral "
        "layer.} Each row removes one of the seven rules (or, in the last row, replaces "
        "the combined tinnitus+asymmetry rule with single-sided tinnitus alone); cells "
        "give sensitivity / specificity. Structured = 34 encoded-feature cases; "
        "end-to-end through the deterministic references on 37 notes. Because several "
        "rules share the same urgent presentations, removing one rule can be absorbed "
        "by the remaining OR rules; the ablation therefore measures redundancy rather "
        "than clinical necessity. Post hoc, in-sample diagnostic. Generated by "
        "\\texttt{code/src/run\\_supplementary\\_analysis.py}.}",
        "\\label{tab:rule_ablation}", "\\small",
        "\\resizebox{\\textwidth}{!}{%",
        "\\begin{tabular}{lccc}",
        "\\toprule",
        "Rule removed / design variant & Structured (sens./spec.) & Rule v1 E2E & Rule v2 E2E \\\\",
        "\\midrule",
    ]
    full = sec["full"]
    lines.append("None (full seven-rule layer) & "
                 f"{cell(full['structured'])} & {cell(full['rule_v1'])} & {cell(full['rule_v2'])} \\\\")
    for row in sec["leave_one_rule_out"]:
        name = row["dropped_rule"].replace("_", "\\_")
        lines.append(f"Remove: {name} & {cell(row['structured'])} & "
                     f"{cell(row['rule_v1'])} & {cell(row['rule_v2'])} \\\\")
    cr = sec["combined_rule_design"]
    lines.append("\\midrule")
    lines.append("Single-sided tinnitus alone (no asymmetry requirement) & "
                 f"{cell(cr['structured'])} & {cell(cr['rule_v1'])} & {cell(cr['rule_v2'])} \\\\")
    lines += ["\\bottomrule", "\\end{tabular}}", "\\end{table}", ""]
    return "\n".join(lines)


def latex_extractor_ablation(sec: dict) -> str:
    labels = [
        ("rule_v1", "Rule-based v1 (baseline)"),
        ("v2_full", "Rule-based v2 (in-sample reference)"),
        ("v2_no_suppression", "v2 without historical suppression"),
        ("v2_no_cooccurrence", "v2 without sudden+hearing co-occurrence"),
        ("v2_v1_cues", "v2 with v1 cue lists only"),
        ("v2c_clause_scoped", "v2 clause-scoped (post hoc design probe)"),
    ]
    lines = [
        "\\begin{table}[htbp]", "\\centering",
        "\\caption{\\textbf{Post hoc component ablation of the in-sample tuned rule "
        "extractor.} All variants are evaluated on the same 37 notes; they were written "
        "after inspecting the benchmark and are not independent comparators. The last "
        "column counts urgent decisions on the four author-constructed historical-context "
        "probe notes (Supplementary Table S4; all expected urgent, not benchmark cases). "
        "Generated by \\texttt{code/src/run\\_supplementary\\_analysis.py}.}",
        "\\label{tab:extractor_ablation}", "\\small",
        "\\resizebox{\\textwidth}{!}{%",
        "\\begin{tabular}{lcccccc}",
        "\\toprule",
        "Extractor variant & E2E recall & E2E spec. & Macro F1 & Doc. exact & "
        "Urg.-chg. err. & Probe (of 4) \\\\",
        "\\midrule",
    ]
    for key, label in labels:
        r = sec[key]
        lines.append(
            f"{label} & {_pct(r['sensitivity'])} & {_pct(r['specificity'])} & "
            f"{r['macro_f1']:.2f} & {r['document_exact']:.2f} & "
            f"{100*r['urgency_changing_error_rate']:.0f}\\% & "
            f"{r['historical_probe_hits_of_4']}/4 \\\\")
    lines += ["\\bottomrule", "\\end{tabular}}", "\\end{table}", ""]
    return "\n".join(lines)


def latex_failure_modes(sec: dict) -> str:
    feat_order = FEATURE_KEYS
    flabel = {
        "sudden_hearing_loss": "Sudden hearing loss",
        "rapidly_progressive_loss": "Rapidly progressive loss",
        "unilateral_sudden_symptom": "Unilateral acute symptom",
        "aural_fullness_acute_onset": "Acute aural fullness",
        "single_sided_tinnitus": "Single-sided tinnitus",
        "asymmetric_hearing": "Asymmetric hearing",
        "vertigo": "Vertigo",
        "focal_neurologic_sign": "Focal neurologic sign",
    }
    lines = [
        "\\begin{table}[htbp]", "\\centering",
        "\\caption{\\textbf{Missed feature positives by extractor (support = positive "
        "notes).} Counts derive from stored per-feature recall and support in the "
        "archived evaluation files; MedGemma case-level outputs were not archived, so "
        "its missed positives are feature-level counts only. End-to-end false negatives "
        "by category: rule v1 2 typical / 4 colloquial / 2 ambiguous; MedGemma 1 typical "
        "/ 2 colloquial / 1 ambiguous; v2 0. Generated by "
        "\\texttt{code/src/run\\_supplementary\\_analysis.py}.}",
        "\\label{tab:failure_modes}", "\\small",
        "\\begin{tabular}{lcccc}",
        "\\toprule",
        "Feature & Support & Rule v1 missed & Rule v2 missed & MedGemma missed \\\\",
        "\\midrule",
    ]
    for f in feat_order:
        a = sec["rule_v1"]["missed_by_feature"][f]
        b = sec["rule_v2"]["missed_by_feature"][f]
        c = sec["medgemma"]["missed_by_feature"][f]
        lines.append(f"{flabel[f]} & {a['support']} & {a['missed']} & {b['missed']} & "
                     f"{c['missed']} \\\\")
    lines += ["\\bottomrule", "\\end{tabular}", "\\end{table}", ""]
    return "\n".join(lines)


def latex_prevalence(rows: List[dict]) -> str:
    labels = {"rule_v1": "Rule v1", "medgemma": "MedGemma-4B", "rule_v2": "Rule v2 (in-sample)"}
    lines = [
        "\\begin{table}[htbp]", "\\centering",
        "\\caption{\\textbf{Illustrative prevalence arithmetic (not a clinical "
        "prevalence estimate).} PPV, NPV, missed urgent presentations and false alarms "
        "per 1,000 presentations are computed from each system's measured sensitivity "
        "and specificity assuming those operating characteristics hold in a population "
        "at the stated prevalence. The benchmark is enriched for red flags, so the true "
        "prevalence-dependent workload is unknown. Generated by "
        "\\texttt{code/src/run\\_supplementary\\_analysis.py}.}",
        "\\label{tab:prevalence}", "\\small",
        "\\resizebox{\\textwidth}{!}{%",
        "\\begin{tabular}{lcccccc}",
        "\\toprule",
        "Prevalence & System & PPV & NPV & Missed urgent / 1,000 & False alarms / 1,000 \\\\",
        "\\midrule",
    ]
    for r in rows:
        lines.append(
            f"{100*r['prevalence']:.1f}\\% & {labels[r['system']]} & "
            f"{_pct(r['ppv'])} & {_pct(r['npv'])} & "
            f"{r['missed_urgent_per_1000']:.1f} & {r['false_alarms_per_1000']:.1f} \\\\")
    lines += ["\\bottomrule", "\\end{tabular}}", "\\end{table}", ""]
    return "\n".join(lines)


# --------------------------------------------------------------------------- #
def main():
    redflag = json.loads((OUT / "redflag_eval.json").read_text(encoding="utf-8"))
    extraction = json.loads((OUT / "extraction_eval.json").read_text(encoding="utf-8"))
    llm = json.loads((OUT / "llm_extractor_eval.json").read_text(encoding="utf-8"))

    result = {
        "generated_by": "code/src/run_supplementary_analysis.py",
        "benchmark_sha256": benchmark_fingerprint(),
        "exact_ci": exact_ci_section(redflag, llm),
        "paired_tests": paired_tests_section(),
        "rule_ablation": rule_ablation_section(),
        "extractor_ablation": extractor_ablation_section(),
        "failure_modes": failure_modes_section(redflag, extraction, llm),
        "bootstrap": bootstrap_section(),
        "prevalence_illustration": prevalence_section(),
        "contract_verification": contract_section(),
    }

    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "supplementary_analysis.json").write_text(
        json.dumps(_safe(result), indent=2, allow_nan=False) + "\n", encoding="utf-8")
    TAB.mkdir(parents=True, exist_ok=True)
    (TAB / "table_ci_exact.tex").write_text(latex_ci_exact(result["exact_ci"]), encoding="utf-8")
    (TAB / "table_rule_ablation.tex").write_text(latex_rule_ablation(result["rule_ablation"]), encoding="utf-8")
    (TAB / "table_extractor_ablation.tex").write_text(
        latex_extractor_ablation(result["extractor_ablation"]), encoding="utf-8")
    (TAB / "table_failure_modes.tex").write_text(
        latex_failure_modes(result["failure_modes"]), encoding="utf-8")
    (TAB / "table_prevalence.tex").write_text(
        latex_prevalence(result["prevalence_illustration"]), encoding="utf-8")

    print("Wrote supplementary_analysis.json and 5 supplementary tables.")
    print("paired rule_v1 vs rule_v2 exact McNemar p =",
          f"{result['paired_tests']['rule_v1_vs_rule_v2_e2e']['exact_mcnemar_two_sided_p']:.4g}")
    print("contract verification:", result["contract_verification"]["otology"])
    print("rule ablation (structured, drop single_sided_tinnitus_asymmetry):",
          result["rule_ablation"]["leave_one_rule_out"][4]["structured"]["sensitivity"],
          result["rule_ablation"]["leave_one_rule_out"][4]["structured"]["specificity"])
    for k, v in result["extractor_ablation"].items():
        print(f"  {k:22} recall={100*v['sensitivity']:.0f}% spec={100*v['specificity']:.0f}% "
              f"macroF1={v['macro_f1']:.2f} probe={v['historical_probe_hits_of_4']}/4")


if __name__ == "__main__":
    main()
