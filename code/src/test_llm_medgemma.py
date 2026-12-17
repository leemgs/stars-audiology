"""End-to-end validation of the open medical-LLM (MedGemma) extractor path
WITHOUT model weights.

These tests exercise the exact production code path an actual MedGemma call would
take -- prompt build -> raw generation -> robust JSON parse (fences + prose) ->
schema_to_features -> deterministic safety layer -> metrics -- using a scripted
generator in place of the model. They prove the plumbing (not the model) is
correct, so the only remaining requirement for a real MedGemma number is model
access, not code.

Run:  python src/test_llm_medgemma.py   (plain asserts; also pytest-compatible)
"""
from __future__ import annotations

import json

from llm_extract import EXTRACTION_SCHEMA, extract_with_prompt_template
from llm_medgemma import (
    ScriptedGenerator,
    build_extractor_from_generate,
    robust_parse_fields,
    scripted_extractor,
)
from redflag_benchmark import FEATURE_KEYS, TEXT_CASES, schema_to_features
from safety import evaluate_red_flags
from run_llm_eval import benchmark_fingerprint, evaluate_extractor


def test_robust_parse_handles_fences_and_prose():
    payload = {k: "unknown" for k in EXTRACTION_SCHEMA}
    payload["laterality"] = "right"
    payload["course"] = "sudden"
    payload["hearing_loss_reported"] = "yes"
    raw = ("Sure, here is the record:\n```json\n" + json.dumps(payload) +
           "\n```\nRemember, clinician review is required.")
    fields = robust_parse_fields(raw)
    assert fields["laterality"] == "right"
    assert fields["course"] == "sudden"
    # every schema key is present (missing -> unknown), so mapping never KeyErrors
    assert set(EXTRACTION_SCHEMA).issubset(fields)


def test_robust_parse_bad_output_is_conservative():
    fields = robust_parse_fields("the model refused and produced no json")
    assert all(fields[k] == "unknown" for k in EXTRACTION_SCHEMA)
    feats = schema_to_features(fields)
    # all-unknown must map to no red flag (safe/conservative default)
    assert not any(feats.values())
    assert evaluate_red_flags(feats).urgent is False


def test_schema_now_carries_asymmetry_and_progressive():
    # the two inputs the earlier schema omitted are now honored end to end
    fields = {k: "unknown" for k in EXTRACTION_SCHEMA}
    fields.update(audiometric_asymmetry="yes", tinnitus_present="yes",
                  laterality="left")
    feats = schema_to_features(fields)
    assert feats["asymmetric_hearing"] is True
    assert feats["single_sided_tinnitus"] is True
    # single-sided tinnitus WITH asymmetry is a guideline red flag
    assert evaluate_red_flags(feats).urgent is True

    fields2 = {k: "unknown" for k in EXTRACTION_SCHEMA}
    fields2.update(course="rapidly_progressive", laterality="right",
                   hearing_loss_reported="yes")
    feats2 = schema_to_features(fields2)
    assert feats2["rapidly_progressive_loss"] is True
    assert feats2["unilateral_sudden_symptom"] is True
    assert evaluate_red_flags(feats2).urgent is True


def test_scripted_generator_emits_valid_schema_json():
    gen = ScriptedGenerator()
    prompt = extract_with_prompt_template(
        "Sudden hearing loss in the right ear since yesterday with fullness.")
    raw = gen(prompt)
    fields = robust_parse_fields(raw)
    assert fields["course"] == "sudden"
    assert fields["laterality"] == "right"
    assert fields["ear_fullness"] == "yes"


def test_full_path_flags_urgent_case():
    extract = scripted_extractor()
    feats = extract("Sudden hearing loss in the right ear since yesterday.")
    assert feats["sudden_hearing_loss"] is True
    assert evaluate_red_flags(feats).urgent is True


def test_full_path_does_not_flag_benign_case():
    extract = scripted_extractor()
    feats = extract("Chronic bilateral tinnitus associated with stress; hearing "
                    "stable for years.")
    assert evaluate_red_flags(feats).urgent is False


def test_extractor_runs_over_whole_benchmark():
    # the LLM-style extractor must produce the full feature dict for every note,
    # so the unified runner can score it exactly like the rule-based extractors
    extract = build_extractor_from_generate(ScriptedGenerator())
    for case in TEXT_CASES:
        feats = extract(case.note)
        assert set(feats) == set(FEATURE_KEYS)
        assert all(isinstance(v, bool) for v in feats.values())


def test_run_metadata_is_complete_and_json_safe():
    from run_llm_eval import collect_run_metadata
    meta = collect_run_metadata()
    for key in ("timestamp_utc", "python", "platform", "packages", "gpu",
                "code_git", "model_load"):
        assert key in meta
    for pkg in ("torch", "transformers", "accelerate", "huggingface_hub"):
        assert pkg in meta["packages"]        # None when not installed, never missing
    assert "commit" in meta["code_git"] and "dirty" in meta["code_git"]
    text = json.dumps(meta)                   # must serialize without torch present
    assert "hf_" not in text                  # no token-shaped strings


def test_runner_writes_run_metadata(tmp_path=None):
    import tempfile
    from pathlib import Path
    from unittest import mock
    import run_llm_eval
    with tempfile.TemporaryDirectory() as d:
        out, tex = Path(d) / "o.json", Path(d) / "t.tex"
        argv = ["run_llm_eval.py", "--extractor", "rule_v1", "--out", str(out),
                "--latex", str(tex)]
        with mock.patch("sys.argv", argv):
            run_llm_eval.main()
        res = json.loads(out.read_text(encoding="utf-8"))
    assert "run_metadata" in res and "packages" in res["run_metadata"]
    assert res["extractors"]["rule_v1"]["status"] == "ok"


def test_load_records_revision_and_resolved_commit_without_token():
    # Fake torch/transformers so the real load_medgemma code path runs offline.
    import sys
    import types
    import llm_medgemma

    seen = {}

    class _Cfg:
        _commit_hash = "abc123deadbeef"

    class _Model:
        config = _Cfg()

    def fake_pipeline(task, **kw):
        seen.update(kw)
        pipe = lambda *a, **k: [{"generated_text": "{}"}]   # noqa: E731
        pipe.model = _Model()
        return pipe

    fake_torch = types.SimpleNamespace(bfloat16="bf16")
    fake_tf = types.SimpleNamespace(pipeline=fake_pipeline)
    saved = {k: sys.modules.get(k) for k in ("torch", "transformers")}
    sys.modules["torch"], sys.modules["transformers"] = fake_torch, fake_tf
    llm_medgemma.LOAD_INFO.clear()
    try:
        llm_medgemma.load_medgemma("org/model", hf_token="hf_SECRET", revision="v1")
    finally:
        for k, v in saved.items():
            if v is None:
                sys.modules.pop(k, None)
            else:
                sys.modules[k] = v
    info = llm_medgemma.get_load_info()["org/model"]
    llm_medgemma.LOAD_INFO.clear()
    assert seen["revision"] == "v1"
    assert info["requested_revision"] == "v1"
    assert info["resolved_commit_hash"] == "abc123deadbeef"
    assert info["do_sample"] is False
    assert "hf_SECRET" not in json.dumps(info)


def test_unified_evaluation_retains_case_level_audit_trail():
    result = evaluate_extractor("scripted", scripted_extractor())
    audit = result["case_level"]
    assert len(audit) == len(TEXT_CASES)
    assert audit[0]["case_id"] == "T001"
    assert set(audit[0]) == {"case_id", "category", "gold_urgent",
                             "predicted_urgent", "gold_features",
                             "predicted_features"}
    assert len(benchmark_fingerprint()) == 64


def _run_all():
    import inspect
    mod = globals()
    tests = [v for k, v in mod.items() if k.startswith("test_") and callable(v)]
    passed = 0
    for t in tests:
        t()
        passed += 1
        print(f"  ok  {t.__name__}")
    print(f"{passed}/{len(tests)} tests passed")


if __name__ == "__main__":
    _run_all()
