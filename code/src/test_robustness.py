"""Tests for the supplementary robustness analyses (run_robustness_analysis.py).

These tests exercise the deterministic, data-derived parts: rule-design-space
enumeration, decision-boundary decomposition, perturbation stress tests, the
analytic independence check, and structural verification of the illustrative
portability specifications. They do not call any model and do not assert
clinical validity.
"""
from __future__ import annotations

import json
from pathlib import Path

from run_robustness_analysis import (
    decision_boundary_section,
    independence_check_section,
    perturbation_section,
    portability_section,
    rule_design_space_section,
)

ROOT = Path(__file__).resolve().parents[2]
LLM = ROOT / "paper02" / "outputs" / "llm_extractor_eval.json"


def test_rule_design_space_counts():
    sec = rule_design_space_section()
    assert sec["n_rule_subsets_nonempty"] == 127
    assert sec["n_relaxed_designs"] == 255
    assert sec["structured_perfect_count"] == 4
    assert sec["rule_v2_perfect_count"] == 16
    assert sec["rule_v1_perfect_count"] == 0
    assert sec["min_rule_count_for_perfect"] == {"structured": 5, "rule_v2_e2e": 4}
    assert sec["best_rule_v1"]["sensitivity"] == 10 / 18


def test_decision_boundary_v1_misses_are_one_feature_from_urgent():
    sec = decision_boundary_section()
    v1 = sec["rule_v1"]
    assert v1["tp"] == 10 and v1["fn"] == 8 and v1["fp"] == 2 and v1["tn"] == 17
    assert v1["fn_distance_to_urgent"] == {"1": 8}
    assert v1["fn_zero_evidence_coverage"] == 8
    v2 = sec["rule_v2"]
    assert v2["fn"] == 0 and v2["tp"] == 18


def test_perturbation_controls_and_history_failure_mode():
    sec = perturbation_section()
    rows = {r["name"]: r for r in sec["perturbations"]}
    for name in ("none", "benign_prefix", "negation_prefix", "sentence_reverse",
                 "lower_nopunct"):
        r = rows[name]["systems"]
        assert r["rule_v2"]["sensitivity"] == 1.0
        assert r["rule_v2"]["specificity"] == 1.0
        assert r["rule_v1"]["sensitivity"] == 10 / 18
    # An unrelated "History of ..." sentence collapses the document-level
    # suppression of v2 (7/18 recall) while the clause-scoped probe holds.
    for name in ("history_prefix", "history_suffix"):
        r = rows[name]["systems"]
        assert abs(r["rule_v2"]["sensitivity"] - 7 / 18) < 1e-12
        assert abs(r["v2c_clause_scoped"]["sensitivity"] - 1.0) < 1e-12
        assert abs(r["v2c_clause_scoped"]["specificity"] - 1.0) < 1e-12


def test_independence_model_overpredicts_dependent_errors():
    llm = json.loads(LLM.read_text(encoding="utf-8"))
    sec = independence_check_section(llm)
    assert sec["rule_v1"]["independence_expected_recall"] > sec["rule_v1"]["observed_recall"]
    assert sec["medgemma"]["independence_expected_recall"] > sec["medgemma"]["observed_recall"]


def test_portability_specs_are_unevaluated_and_structurally_verified():
    sec = portability_section()
    assert len(sec) == 4
    assert sec[0]["evaluated"] is True
    for row in sec[1:]:
        assert row["evaluated"] is False
        assert row["verification"]["all_properties_hold"] is True
    assert {tuple([r["n_features"], r["n_rules"]]) for r in sec} == {
        (8, 7), (6, 4), (4, 3), (6, 6)
    }


if __name__ == "__main__":
    tests = [v for k, v in globals().items()
             if k.startswith("test_") and callable(v)]
    for t in tests:
        t()
        print("  ok ", t.__name__)
    print(f"{len(tests)}/{len(tests)} tests passed")
