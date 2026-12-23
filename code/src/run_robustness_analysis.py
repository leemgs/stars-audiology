"""Strengthening and robustness analyses for Paper B (SAFE-EAR).

Everything written by this script is computed from the released benchmark, the
deterministic extractors, the archived evaluation JSON files, and the generic
contract engine.  No patient data, no synthetic outcomes, and no invented
numbers are used.

The script adds six pre-specified-on-inspection diagnostics (all labelled as
in-sample / post hoc):

1. Exhaustive rule-design space: all 127 non-empty subsets of the seven rules
   (plus the three relaxations of the combined tinnitus rule; 255 designs)
   evaluated on the structured cases and end-to-end through rule v1 and v2.
2. Decision-boundary analysis: Hamming distance from each extracted feature
   vector to the nearest vector with the opposite disposition, plus the
   evidence-coverage decomposition of missed urgent notes.
3. Perturbation stress tests: eight deterministic surface-level perturbations
   of the same 37 notes (gold labels unchanged) run through v1, v2 and the
   clause-scoped v2c probe.
4. Analytic error-propagation check: expected end-to-end recall under a
   conditional-independence assumption computed from the archived per-feature
   recalls, compared with the observed end-to-end recall.
5. Clinical-translation planning arithmetic: sample sizes for a 95% upper
   bound on the missed-red-flag rate with zero misses, and alert-burden bounds
   at 1% prevalence using the exact confidence lower bound of specificity.
6. Portability specifications: structural verification of the three
   illustrative non-evaluated contract specs (stroke, emergency, outpatient
   ENT) with the generic engine, plus a local deterministic-layer latency
   measurement.

Outputs (relative to repository root):
    paper02/outputs/robustness_analysis.json
    paper02/tables/table_rule_design_space.tex
    paper02/tables/table_decision_boundary.tex
    paper02/tables/table_perturbation.tex
    paper02/tables/table_portability.tex
    paper02/tables/table_planning.tex
    paper02/tables/table_independence_check.tex
    paper02/figures/fig_robustness.pdf

Run from code/:
    python src/run_robustness_analysis.py
"""
from __future__ import annotations

import itertools
import json
import math
import platform
import random
import re
import statistics
import time
from collections import Counter
from pathlib import Path
from typing import Dict, List, Sequence, Tuple

from contract import load_contract_specs, otology_contract
from contract_variants import (
    extract_features_v2_no_cooccurrence,
    extract_features_v2_no_suppression,
    extract_features_v2_v1_cues,
    extract_features_v2c,
)
from redflag_benchmark import (
    FEATURE_KEYS,
    STRUCTURED,
    TEXT_CASES,
    extract_features,
    extract_features_v2,
)
from run_supplementary_analysis import clopper_pearson
from safety import RED_FLAG_RULES, evaluate_red_flags

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "paper02" / "outputs"
TAB = ROOT / "paper02" / "tables"
FIG = ROOT / "paper02" / "figures"
CONFIG = ROOT / "code" / "config"

ALL_RULE_NAMES = list(RED_FLAG_RULES)
BASE_RULE_NAMES = [n for n in ALL_RULE_NAMES if n != "single_sided_tinnitus_asymmetry"]
TINNITUS_VARIANTS = {
    "combined_and": ("single_sided_tinnitus", "asymmetric_hearing"),
    "tinnitus_only": ("single_sided_tinnitus",),
    "asymmetry_only": ("asymmetric_hearing",),
    "omitted": None,
}


# --------------------------------------------------------------------------- #
# helpers
# --------------------------------------------------------------------------- #
def _safe(x):
    if isinstance(x, float):
        return None if not math.isfinite(x) else x
    if isinstance(x, dict):
        return {k: _safe(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [_safe(v) for v in x]
    return x


def _pct(x, digits=0):
    if x is None or (isinstance(x, float) and math.isnan(x)):
        return "--"
    return f"{100 * x:.{digits}f}\\%"


def _rule_requirements(rules: Sequence[str]) -> List[Tuple[str, ...]]:
    return [tuple(RED_FLAG_RULES[r]) for r in rules]


def _fires(features: Dict[str, bool], rules: Sequence[str], tinnitus_rule=None) -> bool:
    reqs = [tuple(RED_FLAG_RULES[r]) for r in rules]
    if tinnitus_rule is not None:
        reqs.append(tuple(tinnitus_rule))
    return any(all(bool(features.get(k, False)) for k in req) for req in reqs)


def _confusion(items: Sequence[Tuple[bool, Dict[str, bool]]], rules: Sequence[str],
               tinnitus_rule=None) -> Dict[str, int]:
    tp = fp = tn = fn = 0
    for gold, feats in items:
        pred = _fires(feats, rules, tinnitus_rule)
        if gold and pred:
            tp += 1
        elif gold and not pred:
            fn += 1
        elif (not gold) and pred:
            fp += 1
        else:
            tn += 1
    return {"tp": tp, "fn": fn, "fp": fp, "tn": tn}


def _rates_from_confusion(c: Dict[str, int]) -> Dict[str, object]:
    tp, fn, fp, tn = c["tp"], c["fn"], c["fp"], c["tn"]
    sens = tp / (tp + fn) if (tp + fn) else float("nan")
    spec = tn / (tn + fp) if (tn + fp) else float("nan")
    return {
        "tp": tp, "fn": fn, "fp": fp, "tn": tn,
        "sensitivity": sens, "specificity": spec,
        "sensitivity_cp": list(clopper_pearson(tp, tp + fn)) if (tp + fn) else [None, None],
        "specificity_cp": list(clopper_pearson(tn, tn + fp)) if (tn + fp) else [None, None],
    }


def _dataset_items():
    structured = [(s.gold_urgent, s.features) for s in STRUCTURED]
    v1 = [(c.gold_urgent, extract_features(c.note)) for c in TEXT_CASES]
    v2 = [(c.gold_urgent, extract_features_v2(c.note)) for c in TEXT_CASES]
    return structured, v1, v2


# --------------------------------------------------------------------------- #
# 1. rule-design space (127 subsets + 3 tinnitus relaxations = 255 designs)
# --------------------------------------------------------------------------- #
def rule_design_space_section() -> dict:
    structured, v1, v2 = _dataset_items()

    subsets = [s for r in range(1, len(ALL_RULE_NAMES) + 1)
               for s in itertools.combinations(ALL_RULE_NAMES, r)]

    def eval_subset(sub):
        return {
            "structured": _rates_from_confusion(_confusion(structured, sub)),
            "rule_v1": _rates_from_confusion(_confusion(v1, sub)),
            "rule_v2": _rates_from_confusion(_confusion(v2, sub)),
        }

    subset_rows = [{"rules": list(s), **eval_subset(s)} for s in subsets]

    def perfect(rows, key):
        return [r["rules"] for r in rows
                if abs(r[key]["sensitivity"] - 1.0) < 1e-12
                and abs(r[key]["specificity"] - 1.0) < 1e-12]

    per_struct = perfect(subset_rows, "structured")
    per_v1 = perfect(subset_rows, "rule_v1")
    per_v2 = perfect(subset_rows, "rule_v2")

    def core(sets_of_rules):
        if not sets_of_rules:
            return []
        inter = set(sets_of_rules[0])
        for s in sets_of_rules[1:]:
            inter &= set(s)
        return sorted(inter)

    def min_size(sets_of_rules):
        return min(len(s) for s in sets_of_rules) if sets_of_rules else None

    def example_min(sets_of_rules):
        if not sets_of_rules:
            return None
        m = min_size(sets_of_rules)
        return sorted([sorted(s) for s in sets_of_rules if len(s) == m])[0]

    # Best v1 sensitivity; among those the highest specificity
    best_v1_sens = max(r["rule_v1"]["sensitivity"] for r in subset_rows)
    best_v1_rows = [r for r in subset_rows
                    if abs(r["rule_v1"]["sensitivity"] - best_v1_sens) < 1e-12]
    best_v1_spec = max(r["rule_v1"]["specificity"] for r in best_v1_rows)
    best_v1_design = sorted(
        [r for r in best_v1_rows if abs(r["rule_v1"]["specificity"] - best_v1_spec) < 1e-12],
        key=lambda r: (len(r["rules"]), r["rules"]))[0]

    # Relaxed designs: all subsets of the six single-feature rules x 4 tinnitus states
    relaxed = []
    for r in range(0, len(BASE_RULE_NAMES) + 1):
        for sub in itertools.combinations(BASE_RULE_NAMES, r):
            for tkey, treq in TINNITUS_VARIANTS.items():
                if not sub and treq is None:
                    continue
                rows = {
                    "base_rules": list(sub), "tinnitus_rule": tkey,
                    "n_rules": len(sub) + (0 if treq is None else 1),
                    "structured": _rates_from_confusion(
                        _confusion(structured, sub, treq)),
                    "rule_v1": _rates_from_confusion(_confusion(v1, sub, treq)),
                    "rule_v2": _rates_from_confusion(_confusion(v2, sub, treq)),
                }
                relaxed.append(rows)

    # full layer and selected design rows for the table
    full_rules = list(ALL_RULE_NAMES)
    selected = [
        {"label": "Full seven-rule layer",
         "rules": full_rules, "tinnitus_rule": "combined_and",
         **eval_subset(full_rules)},
        {"label": "Minimal structured-perfect subset (5 rules)",
         "rules": example_min(per_struct), "tinnitus_rule": "combined_and",
         **eval_subset(example_min(per_struct))},
        {"label": "Minimal v2-perfect / best v1 subset (4 rules)",
         "rules": best_v1_design["rules"], "tinnitus_rule": "combined_and",
         "structured": best_v1_design["structured"],
         "rule_v1": best_v1_design["rule_v1"],
         "rule_v2": best_v1_design["rule_v2"]},
    ]
    # relaxation rows (all six other rules retained, tinnitus rule varied)
    for tkey, label in (
            ("combined_and", "Tinnitus rule: tinnitus AND asymmetry (full)"),
            ("tinnitus_only", "Tinnitus rule relaxed: tinnitus alone"),
            ("asymmetry_only", "Tinnitus rule relaxed: asymmetry alone"),
            ("omitted", "Tinnitus rule omitted")):
        treq = TINNITUS_VARIANTS[tkey]
        selected.append({
            "label": label,
            "rules": BASE_RULE_NAMES,
            "tinnitus_rule": tkey,
            "structured": _rates_from_confusion(_confusion(structured, BASE_RULE_NAMES, treq)),
            "rule_v1": _rates_from_confusion(_confusion(v1, BASE_RULE_NAMES, treq)),
            "rule_v2": _rates_from_confusion(_confusion(v2, BASE_RULE_NAMES, treq)),
        })

    return {
        "n_rule_subsets_nonempty": len(subsets),
        "n_relaxed_designs": len(relaxed),
        "structured_perfect_subsets": per_struct,
        "rule_v1_perfect_subsets": per_v1,
        "rule_v2_perfect_subsets": per_v2,
        "structured_perfect_count": len(per_struct),
        "rule_v1_perfect_count": len(per_v1),
        "rule_v2_perfect_count": len(per_v2),
        "min_rule_count_for_perfect": {
            "structured": min_size(per_struct),
            "rule_v2_e2e": min_size(per_v2),
        },
        "core_rules_in_every_perfect_subset": {
            "structured": core(per_struct),
            "rule_v2_e2e": core(per_v2),
        },
        "best_rule_v1": {
            "sensitivity": best_v1_sens, "specificity": best_v1_spec,
            "rules": best_v1_design["rules"],
        },
        "selected_designs": selected,
    }


# --------------------------------------------------------------------------- #
# 2. decision-boundary (Hamming margin) and evidence-coverage decomposition
# --------------------------------------------------------------------------- #
_ALL_VECTORS = [dict(zip(FEATURE_KEYS, bits))
                for bits in itertools.product((False, True), repeat=len(FEATURE_KEYS))]
_URGENT_VECTORS = [v for v in _ALL_VECTORS if evaluate_red_flags(v).urgent]
_ROUTINE_VECTORS = [v for v in _ALL_VECTORS if not evaluate_red_flags(v).urgent]


def _hamming(a: Dict[str, bool], b: Dict[str, bool]) -> int:
    return sum(bool(a.get(k, False)) != bool(b.get(k, False)) for k in FEATURE_KEYS)


def _dist_to_urgent(vec):
    return min(_hamming(vec, q) for q in _URGENT_VECTORS)


def _dist_to_routine(vec):
    return min(_hamming(vec, q) for q in _ROUTINE_VECTORS)


def decision_boundary_section() -> dict:
    variants = [
        ("rule_v1", extract_features),
        ("rule_v2", extract_features_v2),
        ("v2c_clause_scoped", extract_features_v2c),
        ("v2_no_suppression", extract_features_v2_no_suppression),
        ("v2_no_cooccurrence", extract_features_v2_no_cooccurrence),
        ("v2_v1_cues", extract_features_v2_v1_cues),
    ]
    out = {}
    for name, fn in variants:
        tp = fn_ = fp = tn = 0
        tp_margins: Counter = Counter()
        fn_distances: Counter = Counter()
        fn_cov0 = 0
        fp_margins: Counter = Counter()
        for case in TEXT_CASES:
            pred = fn(case.note)
            urgent = evaluate_red_flags(pred).urgent
            if case.gold_urgent and urgent:
                tp += 1
                tp_margins[_dist_to_routine(pred)] += 1
            elif case.gold_urgent and not urgent:
                fn_ += 1
                fn_distances[_dist_to_urgent(pred)] += 1
                gold_rules = [r for r in ALL_RULE_NAMES
                              if all(case.gold_features[k] for k in RED_FLAG_RULES[r])]
                if gold_rules:
                    cov = max(sum(bool(pred[k]) for k in RED_FLAG_RULES[r])
                              / len(RED_FLAG_RULES[r]) for r in gold_rules)
                else:
                    cov = 0.0
                if cov == 0.0:
                    fn_cov0 += 1
            elif (not case.gold_urgent) and urgent:
                fp += 1
                fp_margins[_dist_to_routine(pred)] += 1
            else:
                tn += 1
        out[name] = {
            "tp": tp, "fn": fn_, "fp": fp, "tn": tn,
            "tp_margin_to_routine": {str(k): int(v) for k, v in sorted(tp_margins.items())},
            "fn_distance_to_urgent": {str(k): int(v) for k, v in sorted(fn_distances.items())},
            "fn_zero_evidence_coverage": fn_cov0,
            "fp_margin_to_routine": {str(k): int(v) for k, v in sorted(fp_margins.items())},
            "tp_at_margin_1": int(tp_margins.get(1, 0)),
        }
    return out


# --------------------------------------------------------------------------- #
# 3. perturbation stress tests
# --------------------------------------------------------------------------- #
def _p_history_prefix(text: str) -> str:
    return "History of hypertension. " + text


def _p_history_suffix(text: str) -> str:
    return text.rstrip() + " History of tonsillectomy."


def _p_benign_prefix(text: str) -> str:
    return "Patient called the clinic this morning. " + text


def _p_negation_prefix(text: str) -> str:
    return "Denies fever, chills, or recent trauma. " + text


def _p_sentence_reverse(text: str) -> str:
    parts = [p.strip() for p in re.split(r"(?<=[.!?])\s+", text.strip()) if p.strip()]
    return " ".join(reversed(parts)) if len(parts) > 1 else text


def _p_lower_nopunct(text: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]", " ", text.lower())).strip()


def _make_typo_perturbation(notes: Sequence[str], seed: int = 20261223):
    """Delete one middle character from one word of >=5 letters in each note.

    Deterministic for a fixed seed; simulates a minor transcription error.
    """
    rng = random.Random(seed)
    out = []
    for note in notes:
        words = note.split()
        candidates = [i for i, w in enumerate(words)
                      if len(re.sub(r"[^A-Za-z]", "", w)) >= 5]
        if not candidates:
            out.append(note)
            continue
        i = rng.choice(candidates)
        w = words[i]
        pos = rng.randrange(1, len(w) - 1)
        words[i] = w[:pos] + w[pos + 1:]
        out.append(" ".join(words))
    return out


def perturbation_section() -> dict:
    notes = [c.note for c in TEXT_CASES]
    perturbations = [
        ("none", "Original benchmark notes", list(notes)),
        ("benign_prefix", "Prepend neutral sentence: 'Patient called the clinic this morning.'",
         [_p_benign_prefix(n) for n in notes]),
        ("negation_prefix", "Prepend unrelated negated sentence: 'Denies fever, chills, or recent trauma.'",
         [_p_negation_prefix(n) for n in notes]),
        ("sentence_reverse", "Reverse sentence order within each note", [_p_sentence_reverse(n) for n in notes]),
        ("lower_nopunct", "Lowercase and strip punctuation", [_p_lower_nopunct(n) for n in notes]),
        ("typo_1char", "Delete one middle character from one >=5-letter word per note (fixed seed)",
         _make_typo_perturbation(notes)),
        ("history_prefix", "Prepend unrelated past history: 'History of hypertension.'",
         [_p_history_prefix(n) for n in notes]),
        ("history_suffix", "Append unrelated past history: 'History of tonsillectomy.'",
         [_p_history_suffix(n) for n in notes]),
    ]
    extractors = [
        ("rule_v1", extract_features),
        ("rule_v2", extract_features_v2),
        ("v2c_clause_scoped", extract_features_v2c),
    ]
    out = {"perturbations": []}
    for pname, desc, texts in perturbations:
        row = {"name": pname, "description": desc, "systems": {}}
        for sname, fn in extractors:
            gold = [c.gold_urgent for c in TEXT_CASES]
            preds = [fn(t) for t in texts]
            decisions = [evaluate_red_flags(p).urgent for p in preds]
            tp = sum(g and d for g, d in zip(gold, decisions))
            fn_ = sum(g and not d for g, d in zip(gold, decisions))
            fp = sum((not g) and d for g, d in zip(gold, decisions))
            tn = sum((not g) and not d for g, d in zip(gold, decisions))
            # field-level macro F1 (same definition as run_extraction_eval)
            f1s = []
            for f in FEATURE_KEYS:
                a = sum(bool(c.gold_features.get(f)) and bool(p.get(f))
                        for c, p in zip(TEXT_CASES, preds))
                b = sum((not bool(c.gold_features.get(f))) and bool(p.get(f))
                        for c, p in zip(TEXT_CASES, preds))
                cc = sum(bool(c.gold_features.get(f)) and (not bool(p.get(f)))
                         for c, p in zip(TEXT_CASES, preds))
                prec = a / (a + b) if (a + b) else float("nan")
                rec = a / (a + cc) if (a + cc) else float("nan")
                f1 = 2 * prec * rec / (prec + rec) if (prec == prec and rec == rec and (prec + rec)) else None
                if f1 is not None:
                    f1s.append(f1)
            macro_f1 = sum(f1s) / len(f1s) if f1s else None
            row["systems"][sname] = {
                "tp": tp, "fn": fn_, "fp": fp, "tn": tn,
                "sensitivity": tp / (tp + fn_) if (tp + fn_) else None,
                "specificity": tn / (tn + fp) if (tn + fp) else None,
                "macro_f1": macro_f1,
            }
        out["perturbations"].append(row)
    return out


# --------------------------------------------------------------------------- #
# 4. analytic error-propagation check (independence approximation)
# --------------------------------------------------------------------------- #
def independence_check_section(llm: dict) -> dict:
    out = {}
    for sysname in ("rule_v1", "rule_v2", "medgemma"):
        per = llm["extractors"][sysname]["field_level"]["per_feature"]
        recalls = {f: per[f]["recall"] for f in FEATURE_KEYS}
        exp_hits = 0.0
        union_hits = 0.0
        for case in TEXT_CASES:
            if not case.gold_urgent:
                continue
            gold = case.gold_features
            gold_rules = [r for r in ALL_RULE_NAMES
                          if all(gold[k] for k in RED_FLAG_RULES[r])]
            p_miss = 1.0
            for r in gold_rules:
                p_rule = 1.0
                for f in RED_FLAG_RULES[r]:
                    p_rule *= float(recalls[f])
                p_miss *= (1.0 - p_rule)
            exp_hits += 1.0 - p_miss
            # union bound: P(any rule fires) <= sum_r min_f recall_f
            union_hits += min(1.0, sum(min(float(recalls[f]) for f in RED_FLAG_RULES[r])
                                       for r in gold_rules))
        observed = llm["extractors"][sysname]["end_to_end"]["sensitivity"]
        out[sysname] = {
            "observed_recall": observed,
            "observed_hits_of_18": round(observed * 18, 2),
            "independence_expected_recall": exp_hits / 18,
            "independence_expected_hits_of_18": exp_hits,
            "union_bound_expected_recall": union_hits / 18,
            "delta_observed_minus_independence": observed - exp_hits / 18,
            "per_feature_recalls": {k: float(v) for k, v in recalls.items()},
        }
    return out


# --------------------------------------------------------------------------- #
# 5. clinical-translation planning arithmetic
# --------------------------------------------------------------------------- #
def _min_n_for_bound(target: float, alpha: float) -> int:
    """Smallest n with 0 misses giving an upper bound 1 - alpha**(1/n) <= target."""
    n = 1
    while 1.0 - alpha ** (1.0 / n) > target:
        n += 1
    return n


def planning_section() -> dict:
    targets = [0.10, 0.05, 0.02, 0.01]
    sample = []
    for t in targets:
        n1 = _min_n_for_bound(t, 0.05)       # one-sided 95%
        n2 = _min_n_for_bound(t, 0.025)      # two-sided 95% (alpha/2)
        sample.append({
            "miss_rate_upper_bound": t,
            "n_one_sided_95": n1,
            "n_two_sided_95": n2,
            "notes_at_1pct_prevalence_one_sided": int(math.ceil(n1 / 0.01)),
        })

    # Alert burden at 1% prevalence using the point estimate and the exact
    # Clopper-Pearson lower bound of specificity for each system.
    systems = {
        "rule_v1": (10, 18, 17, 19),
        "medgemma": (14, 18, 19, 19),
        "rule_v2": (18, 18, 19, 19),
    }
    prev = 0.01
    burden = []
    for name, (tp, npos, tn, nneg) in systems.items():
        sens = tp / npos
        spec = tn / nneg
        spec_lo = clopper_pearson(tn, nneg)[0]
        for bound_type, spec_used in (("point_estimate", spec),
                                      ("specificity_cp_lower_95", spec_lo)):
            fa = 1000 * (1 - prev) * (1 - spec_used)
            missed = 1000 * prev * (1 - sens)
            ppv = (prev * sens) / (prev * sens + (1 - prev) * (1 - spec_used)) \
                if (prev * sens + (1 - prev) * (1 - spec_used)) else float("nan")
            burden.append({
                "system": name, "prevalence": prev, "basis": bound_type,
                "sensitivity": sens, "specificity_used": spec_used,
                "false_alarms_per_1000": fa, "missed_urgent_per_1000": missed,
                "ppv": ppv,
            })
    return {"sample_size_zero_miss_bound": sample, "alert_burden_at_1pct": burden}


# --------------------------------------------------------------------------- #
# 6. portability specifications and local latency
# --------------------------------------------------------------------------- #
_PORTABILITY_NOTES = {
    "SAFE-EAR otology referral-safety contract v1.0": {
        "short": "Otology SAFE-EAR contract",
        "status": "evaluated in this paper",
        "transition_cost": "done: guideline mapping + 71-case benchmark + 3-system harness",
        "failure_risk": "extraction misses (v1 8/18; MedGemma 4/18); author-curated cases",
    },
    "BE-FAST illustrative stroke path (NOT EVALUATED; design spec only)": {
        "short": "Acute stroke BE-FAST path (neurology)",
        "status": "spec only; not evaluated",
        "transition_cost": "clinician feature review; onset-window semantics; acute note corpus + adjudication",
        "failure_risk": "onset-time ambiguity; stroke mimics; symptom overlap",
    },
    "Sepsis-like deterioration screen (NOT EVALUATED; design spec only)": {
        "short": "Sepsis-like deterioration screen (emergency)",
        "status": "spec only; not evaluated",
        "transition_cost": "vital-sign stream integration; threshold governance; measurement-noise handling",
        "failure_risk": "measurement noise triggers false alerts; thresholds require local governance",
    },
    "Outpatient otology routine-path gate (NOT EVALUATED; design spec only)": {
        "short": "Outpatient otology routine-path gate (ENT, non-urgent)",
        "status": "spec only; not evaluated",
        "transition_cost": "outpatient documentation + audiometry completeness; de-escalation workflow",
        "failure_risk": "silent missing red flag permits unsafe routine routing",
    },
}


def portability_section() -> dict:
    specs = load_contract_specs(CONFIG / "contract_extension_spec.yaml")
    contracts = [otology_contract()] + specs
    out = []
    for c in contracts:
        rep = c.verify_monotone_override()
        notes = _PORTABILITY_NOTES.get(c.name, {})
        out.append({
            "name": c.name, "short": notes.get("short", c.name), "domain": c.domain,
            "evaluated": c.evaluated,
            "n_features": len(c.feature_keys), "n_rules": len(c.rules),
            "status": notes.get("status", "evaluated in this paper" if c.evaluated else "spec only; not evaluated"),
            "transition_cost": notes.get("transition_cost", ""),
            "failure_risk": notes.get("failure_risk", ""),
            "verification": rep,
        })
    return out


def latency_section() -> dict:
    notes = [c.note for c in TEXT_CASES]
    specs = [
        ("deterministic_layer_only", lambda t: evaluate_red_flags(
            {"sudden_hearing_loss": True, "vertigo": False, "single_sided_tinnitus": False,
             "asymmetric_hearing": False, "rapidly_progressive_loss": False,
             "unilateral_sudden_symptom": False, "aural_fullness_acute_onset": False,
             "focal_neurologic_sign": False})),
        ("rule_v1_extract", extract_features),
        ("rule_v2_extract", extract_features_v2),
        ("v2c_extract", extract_features_v2c),
        ("v2_extract_plus_layer", lambda t: evaluate_red_flags(extract_features_v2(t))),
    ]
    out = {"platform": platform.platform(),
           "machine": platform.machine(),
           "python": platform.python_version(),
           "cpu_model": _cpu_model(),
           "timings": {}}
    for name, fn in specs:
        per_note_us = []
        n_rep, n_loop = 5, 100
        for _ in range(n_rep):
            t0 = time.perf_counter()
            for _ in range(n_loop):
                for t in notes:
                    fn(t)
            t1 = time.perf_counter()
            per_note_us.append((t1 - t0) / (n_loop * len(notes)) * 1e6)
        out["timings"][name] = {
            "median_us_per_note": round(statistics.median(per_note_us), 2),
            "min_us_per_note": round(min(per_note_us), 2),
            "max_us_per_note": round(max(per_note_us), 2),
            "n_notes": len(notes), "n_rep": n_rep, "n_loop": n_loop,
        }
    return out


def _cpu_model() -> str:
    try:
        text = Path("/proc/cpuinfo").read_text(encoding="utf-8", errors="ignore")
        for line in text.splitlines():
            if line.lower().startswith("model name"):
                return line.split(":", 1)[1].strip()
    except Exception:
        pass
    return platform.processor() or "unknown"


# --------------------------------------------------------------------------- #
# LaTeX tables
# --------------------------------------------------------------------------- #
def _ss(r):
    return f"{_pct(r['sensitivity'])} / {_pct(r['specificity'])}"


def latex_rule_design_space(sec: dict) -> str:
    lines = [
        "\\begin{table}[htbp]", "\\centering",
        "\\caption{\\textbf{Exhaustive rule-design space on the benchmark.} All 127 non-empty "
        "subsets of the seven rules and the three relaxations of the combined tinnitus rule "
        "(255 designs) were enumerated; cells give sensitivity / specificity. Structured = 34 "
        "encoded-feature cases; end-to-end (E2E) through rule v1/v2 = 37 notes. In-sample, post "
        "hoc diagnostic; not a deployment prescription. Generated by "
        "\\texttt{code/src/run\\_robustness\\_analysis.py}.}",
        "\\label{tab:rule_design_space}", "\\small",
        "\\resizebox{\\textwidth}{!}{%",
        "\\begin{tabular}{lcccc}",
        "\\toprule",
        "Design variant & Rules & Structured & Rule v1 E2E & Rule v2 E2E \\\\",
        "\\midrule",
    ]
    for row in sec["selected_designs"]:
        label = row["label"].replace("_", "\\_")
        lines.append(f"{label} & {len(row['rules'])} & "
                     f"{_ss(row['structured'])} & {_ss(row['rule_v1'])} & "
                     f"{_ss(row['rule_v2'])} \\\\")
    lines += [
        "\\midrule",
        f"\\multicolumn{{5}}{{@{{}}l}}{{Perfect (100\\%/100\\%) designs: structured "
        f"{sec['structured_perfect_count']}, rule v2 E2E {sec['rule_v2_perfect_count']}, "
        f"rule v1 E2E {sec['rule_v1_perfect_count']}; minimum rule count for a perfect design: "
        f"structured {sec['min_rule_count_for_perfect']['structured']}, "
        f"v2 E2E {sec['min_rule_count_for_perfect']['rule_v2_e2e']}.}} \\\\",
        "\\bottomrule", "\\end{tabular}}", "\\end{table}", "",
    ]
    return "\n".join(lines)


def latex_decision_boundary(sec: dict) -> str:
    labels = [
        ("rule_v1", "Rule-based v1"),
        ("rule_v2", "Rule-based v2"),
        ("v2c_clause_scoped", "v2 clause-scoped (v2c)"),
        ("v2_no_suppression", "v2 without historical suppression"),
        ("v2_no_cooccurrence", "v2 without sudden+hearing co-occurrence"),
        ("v2_v1_cues", "v2 with v1 cue lists only"),
    ]
    lines = [
        "\\begin{table}[htbp]", "\\centering",
        "\\caption{\\textbf{Decision-boundary margin and evidence-coverage decomposition.} For each "
        "extracted feature vector we compute the minimum number of feature flips (Hamming "
        "distance) needed to change the deterministic disposition. ``TP margin 1'' = recalled "
        "urgent notes at distance 1 from routine (fragile: one missing feature would flip them); "
        "``FN dist 1'' = missed urgent notes one feature away from an urgent rule; ``FN cov 0'' = "
        "missed urgent notes with zero evidence coverage of any gold-satisfied rule. Post hoc, "
        "in-sample diagnostic. Generated by \\texttt{code/src/run\\_robustness\\_analysis.py}.}",
        "\\label{tab:decision_boundary}", "\\small",
        "\\resizebox{\\textwidth}{!}{%",
        "\\begin{tabular}{lccccccc}",
        "\\toprule",
        "Extractor variant & TP & TP margin 1 & TP margin 2 & TP margin $\\geq$3 & FN & "
        "FN dist 1 & FN cov 0 \\\\",
        "\\midrule",
    ]
    for key, label in labels:
        r = sec[key]
        m = r["tp_margin_to_routine"]
        m1 = int(m.get("1", 0))
        m2 = int(m.get("2", 0))
        m3 = r["tp"] - m1 - m2
        fn1 = int(r["fn_distance_to_urgent"].get("1", 0))
        lines.append(f"{label} & {r['tp']} & {m1} & {m2} & {m3} & {r['fn']} & "
                     f"{fn1} & {r['fn_zero_evidence_coverage']} \\\\")
    lines += ["\\bottomrule", "\\end{tabular}}", "\\end{table}", ""]
    return "\n".join(lines)


_PERT_LABELS = {
    "none": "None (original notes)",
    "benign_prefix": "Neutral sentence prepended",
    "negation_prefix": "Unrelated negated sentence prepended",
    "sentence_reverse": "Sentence order reversed",
    "lower_nopunct": "Lowercase, punctuation removed",
    "typo_1char": "One-character typo in one word",
    "history_prefix": "Unrelated history prepended (``History of hypertension.'')",
    "history_suffix": "Unrelated history appended (``History of tonsillectomy.'')",
}


def latex_perturbation(sec: dict) -> str:
    lines = [
        "\\begin{table}[htbp]", "\\centering",
        "\\caption{\\textbf{Deterministic perturbation stress tests of the same 37 notes.} Each "
        "perturbation is applied mechanically to every benchmark note; gold labels are unchanged "
        "because the inserted material is unrelated to the active complaint (or is surface-level "
        "noise). Cells give end-to-end sensitivity / specificity. These are derived sensitivity "
        "analyses on author-curated notes, not new benchmark cases and not clinical data. "
        "Generated by \\texttt{code/src/run\\_robustness\\_analysis.py}.}",
        "\\label{tab:perturbation}", "\\small",
        "\\resizebox{\\textwidth}{!}{%",
        "\\begin{tabular}{lccc}",
        "\\toprule",
        "Perturbation & Rule v1 & Rule v2 & v2c (clause-scoped) \\\\",
        "\\midrule",
    ]
    for row in sec["perturbations"]:
        label = _PERT_LABELS.get(row["name"], row["name"]).replace("_", "\\_")
        cells = []
        for s in ("rule_v1", "rule_v2", "v2c_clause_scoped"):
            r = row["systems"][s]
            cells.append(f"{_pct(r['sensitivity'])} / {_pct(r['specificity'])}")
        lines.append(f"{label} & " + " & ".join(cells) + " \\\\")
    lines += ["\\bottomrule", "\\end{tabular}}", "\\end{table}", ""]
    return "\n".join(lines)


def latex_portability(sec: List[dict]) -> str:
    lines = [
        "\\begin{table}[htbp]", "\\centering",
        "\\caption{\\textbf{Contract portability specifications and structural verification.} Only "
        "the otology contract is evaluated on data. The stroke, emergency, and outpatient ENT "
        "specifications are \\emph{design scaffolding}: they were not reviewed by clinicians and "
        "have no evaluated performance. For each specification the table reports the number of "
        "features $k$, rules $m$, the size of the exhaustively checked space $2^k$, and the count "
        "of invariant violations (decision / gate / monotonicity / rule order). Generated by "
        "\\texttt{code/src/run\\_robustness\\_analysis.py}.}",
        "\\label{tab:portability}", "\\scriptsize",
        "\\begin{tabular}{@{}>{\\raggedright\\arraybackslash}p{0.22\\textwidth}cccc>{\\raggedright\\arraybackslash}p{0.24\\textwidth}>{\\raggedright\\arraybackslash}p{0.24\\textwidth}@{}}",
        "\\toprule",
        "Specification (status) & $k$ & $m$ & $2^k$ & Viol. & Main transition cost & "
        "Main failure risk \\\\",
        "\\midrule",
    ]
    for row in sec:
        v = row["verification"]
        viol = (v["decision_violations"] + v["gate_violations"]
                + v["monotonicity_violations"] + v["order_invariance_violations"])
        label = f"{row['short']} ({row['status']})".replace("_", "\\_")
        cost = row["transition_cost"].replace("_", "\\_")
        risk = row["failure_risk"].replace("_", "\\_")
        lines.append(f"{label} & {row['n_features']} & {row['n_rules']} & "
                     f"{v['n_assignments']} & {viol} & {cost} & {risk} \\\\")
    lines += ["\\bottomrule", "\\end{tabular}", "\\end{table}", ""]
    return "\n".join(lines)


def latex_planning(sec: dict) -> str:
    lines = [
        "\\begin{table}[htbp]", "\\centering",
        "\\caption{\\textbf{Clinical-translation planning arithmetic (not a prevalence estimate).} "
        "Panel A: smallest number of consecutive adjudicated urgent cases with zero misses needed "
        "to place a 95\\% upper bound on the missed-red-flag rate below the stated target "
        "(exact binomial bound; one-sided and two-sided forms). Panel B: alert burden at a "
        "hypothetical 1\\% prevalence, computed from measured sensitivity and either the point "
        "specificity or the exact 95\\% lower bound of specificity. Generated by "
        "\\texttt{code/src/run\\_robustness\\_analysis.py}.}",
        "\\label{tab:planning}", "\\small",
        "\\begin{tabular}{lcc}",
        "\\toprule",
        "\\multicolumn{3}{@{}l}{\\textbf{A. Zero-miss sample size for an upper bound}} \\\\",
        "Target miss-rate bound & One-sided 95\\% $n$ & Two-sided 95\\% $n$ \\\\",
        "\\midrule",
    ]
    for row in sec["sample_size_zero_miss_bound"]:
        lines.append(f"{_pct(row['miss_rate_upper_bound'])} & {row['n_one_sided_95']} & "
                     f"{row['n_two_sided_95']} \\\\")
    lines += [
        "\\midrule",
        "\\multicolumn{3}{@{}l}{\\textbf{B. Alert burden at 1\\% prevalence (per 1,000 "
        "presentations)}} \\\\",
        "System / specificity basis & False alarms & PPV \\\\",
        "\\midrule",
    ]
    names = {"rule_v1": "Rule v1", "medgemma": "MedGemma-4B", "rule_v2": "Rule v2 (in-sample)"}
    for row in sec["alert_burden_at_1pct"]:
        basis = "point" if row["basis"] == "point_estimate" else "CP lower 95\\%"
        lines.append(f"{names[row['system']]}, {basis} & "
                     f"{row['false_alarms_per_1000']:.1f} & {_pct(row['ppv'], 1)} \\\\")
    lines += ["\\bottomrule", "\\end{tabular}", "\\end{table}", ""]
    return "\n".join(lines)


def latex_independence(sec: dict) -> str:
    names = {"rule_v1": "Rule v1", "rule_v2": "Rule v2", "medgemma": "MedGemma-4B"}
    lines = [
        "\\begin{table}[htbp]", "\\centering",
        "\\caption{\\textbf{Analytic error-propagation check.} Expected end-to-end recall if the "
        "archived per-feature recalls acted independently across features, compared with the "
        "observed end-to-end recall (18 urgent notes). Marginal recall alone does not determine "
        "end-to-end recall: errors cluster within notes. Generated by "
        "\\texttt{code/src/run\\_robustness\\_analysis.py}.}",
        "\\label{tab:independence_check}", "\\small",
        "\\begin{tabular}{lccc}",
        "\\toprule",
        "System & Observed recall & Independence-model expected & Difference \\\\",
        "\\midrule",
    ]
    for key in ("rule_v1", "rule_v2", "medgemma"):
        r = sec[key]
        diff = r["delta_observed_minus_independence"]
        lines.append(f"{names[key]} & {_pct(r['observed_recall'])} & "
                     f"{_pct(r['independence_expected_recall'])} & "
                     f"{100*diff:+.0f} pt \\\\")
    lines += ["\\bottomrule", "\\end{tabular}", "\\end{table}", ""]
    return "\n".join(lines)


# --------------------------------------------------------------------------- #
# Figure: perturbation stress tests
# --------------------------------------------------------------------------- #
def make_figure(sec: dict) -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    FIG.mkdir(parents=True, exist_ok=True)
    order = ["none", "benign_prefix", "negation_prefix", "sentence_reverse",
             "lower_nopunct", "typo_1char", "history_prefix", "history_suffix"]
    short = {
        "none": "None", "benign_prefix": "Neutral", "negation_prefix": "Negated",
        "sentence_reverse": "Reverse", "lower_nopunct": "Lower/no punct.",
        "typo_1char": "1-char typo", "history_prefix": "History pre",
        "history_suffix": "History post",
    }
    rows = {r["name"]: r for r in sec["perturbations"]}
    sys_labels = [("rule_v1", "Rule v1"), ("rule_v2", "Rule v2"), ("v2c_clause_scoped", "v2c clause-scoped")]
    colors = ["#777777", "#1f4e79", "#2e8b57"]
    fig, axes = plt.subplots(1, 2, figsize=(9.4, 3.6), sharey=True)
    x = range(len(order))
    width = 0.26
    for ax, metric, ylabel in ((axes[0], "sensitivity", "End-to-end recall"),
                               (axes[1], "specificity", "End-to-end specificity")):
        for i, (skey, lab) in enumerate(sys_labels):
            vals = [100 * rows[p]["systems"][skey][metric] for p in order]
            ax.bar([xi + (i - 1) * width for xi in x], vals, width, label=lab, color=colors[i])
        ax.set_xticks(list(x))
        ax.set_xticklabels([short[p] for p in order], fontsize=7.5, rotation=25, ha="right")
        ax.set_ylim(0, 108)
        ax.set_ylabel(ylabel)
        ax.axhline(100, color="black", lw=0.6, ls=":")
        ax.tick_params(axis="y", labelsize=8)
    axes[0].legend(fontsize=7.5, loc="lower left", frameon=True)
    fig.tight_layout()
    fig.savefig(FIG / "fig_robustness.pdf", bbox_inches="tight")
    fig.savefig(FIG / "fig_robustness.png", dpi=220, bbox_inches="tight")
    plt.close(fig)


# --------------------------------------------------------------------------- #
def main():
    llm = json.loads((OUT / "llm_extractor_eval.json").read_text(encoding="utf-8"))

    result = {
        "generated_by": "code/src/run_robustness_analysis.py",
        "rule_design_space": rule_design_space_section(),
        "decision_boundary": decision_boundary_section(),
        "perturbation_stress": perturbation_section(),
        "independence_check": independence_check_section(llm),
        "planning_arithmetic": planning_section(),
        "portability": portability_section(),
        "latency_local": latency_section(),
    }
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "robustness_analysis.json").write_text(
        json.dumps(_safe(result), indent=2, allow_nan=False) + "\n", encoding="utf-8")

    TAB.mkdir(parents=True, exist_ok=True)
    (TAB / "table_rule_design_space.tex").write_text(
        latex_rule_design_space(result["rule_design_space"]), encoding="utf-8")
    (TAB / "table_decision_boundary.tex").write_text(
        latex_decision_boundary(result["decision_boundary"]), encoding="utf-8")
    (TAB / "table_perturbation.tex").write_text(
        latex_perturbation(result["perturbation_stress"]), encoding="utf-8")
    (TAB / "table_portability.tex").write_text(
        latex_portability(result["portability"]), encoding="utf-8")
    (TAB / "table_planning.tex").write_text(
        latex_planning(result["planning_arithmetic"]), encoding="utf-8")
    (TAB / "table_independence_check.tex").write_text(
        latex_independence(result["independence_check"]), encoding="utf-8")
    make_figure(result["perturbation_stress"])

    print("Wrote robustness_analysis.json, 6 tables and fig_robustness.pdf")
    rds = result["rule_design_space"]
    print("rule-design space: perfect subsets structured/v1/v2 =",
          rds["structured_perfect_count"], rds["rule_v1_perfect_count"], rds["rule_v2_perfect_count"],
          "min rule count:", rds["min_rule_count_for_perfect"])
    print("perturbation recall:",
          {r["name"]: {k: round(v["sensitivity"], 3) for k, v in r["systems"].items()}
           for r in result["perturbation_stress"]["perturbations"]})
    print("independence expected vs observed:",
          {k: (round(v["independence_expected_recall"], 3), round(v["observed_recall"], 3))
           for k, v in result["independence_check"].items()})
    print("latency us/note:",
          {k: v["median_us_per_note"] for k, v in result["latency_local"]["timings"].items()})


if __name__ == "__main__":
    main()
