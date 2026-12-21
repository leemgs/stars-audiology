"""Post hoc ablation variants of the deterministic reference extractor (v2).

These variants exist only to decompose *why* the in-sample tuned reference (v2)
performs as it does on the 37-note benchmark. They are NOT new competing systems
and are NOT independent validation: every variant was prompt-engineered or
written after inspecting the same 37 notes. The manuscript reports them as
post hoc, in-sample diagnostics.

Variants
--------
* ``extract_features_v2`` (reference, imported from redflag_benchmark)
* ``extract_features_v2_no_suppression``  -- v2 without document-level
  historical/resolved-context suppression.
* ``extract_features_v2_no_cooccurrence`` -- v2 without the ``sudden(ly)`` +
  hearing-term co-occurrence rule.
* ``extract_features_v2_v1_cues``         -- v2 framework (suppression +
  co-occurrence) but with the original v1 literal cue lists only.
* ``extract_features_v2c``                -- clause-scoped v2: the same cue
  lists and rules as v2, but historical suppression and the negation window
  are applied per clause instead of per document. This is a design probe
  motivated by the four historical-context notes in Supplementary Table S4;
  it is evaluated post hoc on the same benchmark and on those four author-
  constructed probes, and is not a validated fix.

``_extract_v2_like`` reproduces ``redflag_benchmark.extract_features_v2``
exactly when all options are at their defaults (verified by a unit test).
"""
from __future__ import annotations

import re
from typing import Dict, List

from redflag_benchmark import FEATURE_KEYS, _HIST, _present

# v1 literal cue lists (see redflag_benchmark.extract_features).
_V1_SUDDEN = ["sudden hearing", "sudden loss", "sudden drop", "sudden change",
              "went dead", "dropped out"]
_V1_RAPID = ["rapidly progressive", "progressive hearing", "progressive loss",
             "over the past few days", "over days"]
_V1_LATERAL = ["right ear", "left ear", "one side", "unilateral", "on the right",
               "on the left", "right worse", "left worse"]
_V1_VERTIGO = ["vertigo", "spinning", "room was spinning"]
_V1_FULLNESS = ["fullness", "blocked", "feels full"]
_V1_SINGLE_TINNITUS = ["left-sided tinnitus", "right-sided tinnitus",
                       "single-sided tinnitus", "tinnitus only in",
                       "ringing only in the left", "ringing only in the right",
                       "one-sided tinnitus"]
_V1_ASYMMETRY = ["asymmetric", "asymmetry", "lopsided", "worse on"]
_V1_NEURO = ["facial weakness", "neurologic", "focal", "diplopia", "numbness"]

# v2 literal cue lists (see redflag_benchmark.extract_features_v2).
_V2_SUDDEN = _V1_SUDDEN + ["sudden decline", "conked out", "cut out", "went out",
                           "stopped working", "quit working", "went muffled",
                           "hearing drop", "hearing cut"]
_V2_RAPID = _V1_RAPID + ["progressive drop", "faded quickly",
                         "over a couple of days", "over the past day"]
_V2_LATERAL = _V1_LATERAL + ["one ear", "right side", "left side", "right-sided",
                             "left-sided", "on one side"]
_V2_VERTIGO = _V1_VERTIGO + ["dizzy", "dizziness"]
_V2_FULLNESS = _V1_FULLNESS + ["plugged"]
_V2_SINGLE_TINNITUS = _V1_SINGLE_TINNITUS + ["tinnitus on the left",
                                             "tinnitus on the right"]
_V2_ASYMMETRY = _V1_ASYMMETRY
_V2_NEURO = _V1_NEURO

# Clause/sentence boundary for the clause-scoped probe. Splitting on terminal
# punctuation keeps each clause's negation and historical context local.
_CLAUSE_SPLIT = re.compile(r"[.;!?]+|\n+")


def _clauses(text: str) -> List[str]:
    parts = [p.strip() for p in _CLAUSE_SPLIT.split(text) if p.strip()]
    return parts or [text]


def _extract_v2_like(text: str,
                     expanded_cues: bool = True,
                     cooccurrence: bool = True,
                     historical_suppression: bool = True,
                     clause_scoped: bool = False) -> Dict[str, bool]:
    """One-pass v2 logic with toggleable components (also used per clause)."""
    t = text.lower()
    historical = bool(_HIST.search(" ".join(re.findall(r"[a-z']+", t))))
    if expanded_cues:
        sudden_cues, rapid_cues = _V2_SUDDEN, _V2_RAPID
        lateral_cues, vertigo_cues = _V2_LATERAL, _V2_VERTIGO
        fullness_cues, tinnitus_cues = _V2_FULLNESS, _V2_SINGLE_TINNITUS
    else:
        sudden_cues, rapid_cues = _V1_SUDDEN, _V1_RAPID
        lateral_cues, vertigo_cues = _V1_LATERAL, _V1_VERTIGO
        fullness_cues, tinnitus_cues = _V1_FULLNESS, _V1_SINGLE_TINNITUS

    sudden = _present(t, sudden_cues)
    if cooccurrence and not sudden and _present(t, ["sudden", "suddenly"]) and \
            _present(t, ["hearing", "hear", "loss", "deaf", "ear"]):
        sudden = True
    rapid = _present(t, rapid_cues)
    if historical_suppression and historical:
        sudden = rapid = False

    lat = _present(t, lateral_cues)
    vertigo = _present(t, vertigo_cues)
    unilateral_acute = lat and (sudden or rapid or vertigo)
    fullness = _present(t, fullness_cues)
    single_tinnitus = _present(t, tinnitus_cues)
    asymmetry = _present(t, _V2_ASYMMETRY)
    neuro = _present(t, _V2_NEURO)
    return {
        "sudden_hearing_loss": sudden,
        "rapidly_progressive_loss": rapid,
        "unilateral_sudden_symptom": unilateral_acute,
        "aural_fullness_acute_onset": fullness and (sudden or rapid),
        "single_sided_tinnitus": single_tinnitus,
        "asymmetric_hearing": asymmetry,
        "vertigo": vertigo,
        "focal_neurologic_sign": neuro,
    }


def _or_features(a: Dict[str, bool], b: Dict[str, bool]) -> Dict[str, bool]:
    return {k: bool(a.get(k, False) or b.get(k, False)) for k in FEATURE_KEYS}


def extract_features_v2_no_suppression(text: str) -> Dict[str, bool]:
    return _extract_v2_like(text, historical_suppression=False)


def extract_features_v2_no_cooccurrence(text: str) -> Dict[str, bool]:
    return _extract_v2_like(text, cooccurrence=False)


def extract_features_v2_v1_cues(text: str) -> Dict[str, bool]:
    return _extract_v2_like(text, expanded_cues=False)


def extract_features_v2c(text: str) -> Dict[str, bool]:
    """Clause-scoped v2: apply the v2 logic independently per clause and OR."""
    out = {k: False for k in FEATURE_KEYS}
    for clause in _clauses(text):
        out = _or_features(out, _extract_v2_like(clause, clause_scoped=True))
    return out


V2_ABLATIONS = {
    "v2_full": "Rule-based v2 (improved, reference)",
    "v2_no_suppression": "v2 without historical suppression",
    "v2_no_cooccurrence": "v2 without sudden+hearing co-occurrence",
    "v2_v1_cues": "v2 with v1 cue lists only",
    "v2c_clause_scoped": "v2 clause-scoped (post hoc design probe)",
}
