"""Property and regression tests for the generic safety contract and ablations.

Run:  python -m pytest src/test_contract.py   (or: python src/test_contract.py)

These tests cover the *software invariant* (monotone override), its exhaustive
verification over the finite feature schema, the equivalence of the generic
engine with the original safety layer, and the post hoc ablation variants used
in the supplementary analysis. They do not assert clinical validity.
"""
from __future__ import annotations

from itertools import product
from pathlib import Path

from contract import load_contract_spec, load_contract_specs, otology_contract
from contract_variants import (
    _extract_v2_like,
    extract_features_v2_no_suppression,
    extract_features_v2c,
)
from make_paper_tables import HISTORY_PROBES
from redflag_benchmark import FEATURE_KEYS, TEXT_CASES, extract_features_v2
from safety import evaluate_red_flags


def test_otology_contract_equals_original_safety_layer():
    contract = otology_contract()
    for bits in product((False, True), repeat=len(FEATURE_KEYS)):
        features = dict(zip(FEATURE_KEYS, bits))
        a = evaluate_red_flags(features)
        b = contract.evaluate(features)
        assert a.urgent == b.urgent
        assert list(a.triggered_rules) == list(b.triggered_rules)


def test_monotone_override_holds_exhaustively():
    report = otology_contract().verify_monotone_override()
    assert report["n_features"] == 8
    assert report["n_assignments"] == 256
    assert report["decision_violations"] == 0
    assert report["gate_violations"] == 0
    assert report["monotonicity_violations"] == 0
    assert report["order_invariance_violations"] == 0
    assert report["all_properties_hold"] is True


def test_rule_order_invariance_checked_for_all_rule_permutations():
    report = otology_contract().verify_monotone_override()
    assert report["n_rule_order_permutations_checked"] == 5040


def test_untested_extension_spec_is_marked_unevaluated():
    spec = Path(__file__).resolve().parents[1] / "config" / "contract_extension_spec.yaml"
    contract = load_contract_spec(spec)
    assert contract.evaluated is False
    assert "NOT EVALUATED" in contract.name
    report = contract.verify_monotone_override()
    assert report["all_properties_hold"] is True
    assert report["n_assignments"] == 64


def test_all_extension_specs_are_unevaluated_and_structurally_verified():
    spec = Path(__file__).resolve().parents[1] / "config" / "contract_extension_spec.yaml"
    contracts = load_contract_specs(spec)
    assert len(contracts) == 3
    assert all(c.evaluated is False for c in contracts)
    assert all(c.verify_monotone_override()["all_properties_hold"] for c in contracts)
    assert sorted(len(c.feature_keys) for c in contracts) == [4, 6, 6]


def test_v2_ablation_replicates_reference_exactly():
    for case in TEXT_CASES:
        assert _extract_v2_like(case.note) == extract_features_v2(case.note)


def test_v2_no_suppression_trades_specificity_for_historical_false_alarms():
    fp = 0
    for case in TEXT_CASES:
        if not case.gold_urgent and evaluate_red_flags(
                extract_features_v2_no_suppression(case.note)).urgent:
            fp += 1
    assert fp == 2  # the two resolved/historical benign notes


def test_v2c_clause_scoped_benchmark_and_probes():
    hits = 0
    false_alarms = 0
    for case in TEXT_CASES:
        pred = evaluate_red_flags(extract_features_v2c(case.note)).urgent
        if case.gold_urgent and pred:
            hits += 1
        if (not case.gold_urgent) and pred:
            false_alarms += 1
    assert hits == 18
    assert false_alarms == 0
    probe_hits = sum(evaluate_red_flags(extract_features_v2c(note)).urgent
                     for note, _ in HISTORY_PROBES)
    assert probe_hits == 4


if __name__ == "__main__":
    import inspect
    tests = [v for k, v in globals().items()
             if k.startswith("test_") and callable(v)]
    for t in tests:
        t()
        print("  ok ", t.__name__)
    print(f"{len(tests)}/{len(tests)} tests passed")
