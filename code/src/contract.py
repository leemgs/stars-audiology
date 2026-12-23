"""Model-neutral deterministic safety-contract engine (SAFE-EAR / Paper B).

The paper's central architectural claim is a *contract*: once an extractor
surfaces an affirmative red-flag feature, a deterministic rule layer forces the
urgent disposition and no probabilistic score can suppress it (monotone
override). This module packages that claim as a small, domain-neutral,
auditable object so the same software invariant can be re-instantiated for a
different time-critical symptom domain without changing the engine.

Nothing here evaluates clinical validity. The otology contract is the one that
is evaluated in the manuscript; any other domain specification (for example the
illustrative ``stroke_befast`` spec in ``code/config/contract_extension_spec.yaml``)
is scaffolding for future work and is explicitly marked ``evaluated: false``.

The invariant can be verified exhaustively for a finite feature schema: for a
contract with k boolean features there are 2**k assignments, and we check that
(a) ``urgent`` is true iff at least one rule fires, (b) ``gate`` returns the
urgent message for *every* model output whenever a rule fires, and (c) turning
any feature from False to True can never move a disposition from urgent back to
routine (monotonicity). ``verify_monotone_override`` performs those checks.
"""
from __future__ import annotations

import itertools
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, Iterable, List, Mapping, Optional, Sequence, Tuple

from safety import ROUTINE_MESSAGE, URGENT_REFERRAL, RED_FLAG_RULES


@dataclass(frozen=True)
class ContractRule:
    """One deterministic trigger: all ``required_features`` must be true."""

    name: str
    required: Tuple[str, ...]
    purpose: str = ""


@dataclass(frozen=True)
class ContractResult:
    urgent: bool
    triggered_rules: Tuple[str, ...]
    message: str


@dataclass(frozen=True)
class SafetyContract:
    """A deterministic referral contract over a fixed boolean feature schema.

    Parameters
    ----------
    name, domain, evaluated:
        Provenance and claim boundary. ``evaluated=False`` marks a design
        specification that has not been evaluated on any data.
    feature_keys:
        Ordered boolean feature schema (length k, so 2**k possible assignments).
    rules:
        Disjunctive rule list; each rule is a conjunction of required features.
    urgent_message, routine_message:
        Patient-safe messages returned by the gate.
    """

    name: str
    domain: str
    feature_keys: Tuple[str, ...]
    rules: Tuple[ContractRule, ...]
    urgent_message: str = URGENT_REFERRAL
    routine_message: str = ROUTINE_MESSAGE
    evaluated: bool = True

    def evaluate(self, features: Mapping[str, bool]) -> ContractResult:
        """Evaluate rules in order; missing keys are treated as False."""
        triggered: List[str] = []
        for rule in self.rules:
            if all(bool(features.get(key, False)) for key in rule.required):
                triggered.append(rule.name)
        urgent = bool(triggered)
        return ContractResult(
            urgent=urgent,
            triggered_rules=tuple(triggered),
            message=self.urgent_message if urgent else self.routine_message,
        )

    def gate(self, features: Mapping[str, bool], model_message: str) -> str:
        """Return the urgent message if any rule fires, else the model output."""
        result = self.evaluate(features)
        return result.message if result.urgent else model_message

    def verify_monotone_override(self, model_outputs: Sequence[str] = (
            "low risk; likely stress-related tinnitus",
            "no red flags; routine follow-up",
            "URGENT referral", "")) -> Dict[str, int]:
        """Exhaustively check the software invariant over all 2**k assignments.

        Returns counts so callers (and the manuscript) can cite a concrete
        verification result rather than an informal claim.
        """
        k = len(self.feature_keys)
        assignments = 0
        rule_firing_assignments = 0
        gate_violations = 0
        decision_violations = 0
        monotonicity_violations = 0
        order_invariance_violations = 0

        # Precompute the rule-fire mask of every assignment (avoids O(2^k * k!)).
        masks: Dict[Tuple[bool, ...], "frozenset[str]"] = {}
        for bits in itertools.product((False, True), repeat=k):
            assignments += 1
            features = dict(zip(self.feature_keys, bits))
            result = self.evaluate(features)
            masks[bits] = frozenset(result.triggered_rules)
            if result.urgent != bool(result.triggered_rules):
                decision_violations += 1
            if result.urgent:
                rule_firing_assignments += 1
                for output in model_outputs:
                    if self.gate(features, output) != self.urgent_message:
                        gate_violations += 1
            else:
                for output in model_outputs:
                    if self.gate(features, output) != output:
                        gate_violations += 1

        # Order invariance: the disjunction of conjunctions does not depend on
        # rule order. Check every permutation on a deterministic assignment
        # sample (all assignments when k! is small enough to stay fast).
        sample = list(masks.items())
        if len(self.rules) <= 6:
            perms = list(itertools.permutations(self.rules))
        else:
            # For 7 rules, 5,040 permutations x every assignment would be
            # needlessly slow; check all permutations on 12 fixed assignments.
            perms = list(itertools.permutations(self.rules))
            sample = sample[:12]
        for bits, expected in sample:
            features = dict(zip(self.feature_keys, bits))
            for order in perms:
                fired = frozenset(rule.name for rule in order
                                  if all(bool(features.get(key, False))
                                         for key in rule.required))
                if fired != expected:
                    order_invariance_violations += 1

        # Monotonicity: setting an additional feature True cannot turn urgent
        # into routine (and cannot remove a triggered rule).
        for bits, fired in masks.items():
            for i, value in enumerate(bits):
                if value:
                    continue
                more = bits[:i] + (True,) + bits[i + 1:]
                if fired and not masks[more]:
                    monotonicity_violations += 1
                if not fired <= masks[more]:
                    monotonicity_violations += 1

        return {
            "n_features": k,
            "n_assignments": assignments,
            "rule_firing_assignments": rule_firing_assignments,
            "decision_violations": decision_violations,
            "gate_violations": gate_violations,
            "monotonicity_violations": monotonicity_violations,
            "order_invariance_violations": order_invariance_violations,
            "n_rule_order_permutations_checked": len(perms),
            "n_assignments_for_order_check": len(sample),
            "all_properties_hold": (decision_violations == 0 and gate_violations == 0
                                    and monotonicity_violations == 0
                                    and order_invariance_violations == 0),
        }


def otology_contract() -> SafetyContract:
    """The evaluated SAFE-EAR otology contract (built from safety.RED_FLAG_RULES)."""
    from redflag_benchmark import FEATURE_KEYS

    return SafetyContract(
        name="SAFE-EAR otology referral-safety contract v1.0",
        domain="otology (sudden sensorineural hearing loss / tinnitus red flags)",
        feature_keys=tuple(FEATURE_KEYS),
        rules=tuple(ContractRule(name=name, required=tuple(req))
                    for name, req in RED_FLAG_RULES.items()),
        evaluated=True,
    )


def _contract_from_mapping(contract: Mapping) -> SafetyContract:
    return SafetyContract(
        name=contract["name"],
        domain=contract["domain"],
        feature_keys=tuple(contract["feature_keys"]),
        rules=tuple(ContractRule(name=r["name"], required=tuple(r["required"]),
                                 purpose=r.get("purpose", ""))
                    for r in contract["rules"]),
        urgent_message=contract.get("urgent_message", URGENT_REFERRAL),
        routine_message=contract.get("routine_message", ROUTINE_MESSAGE),
        evaluated=bool(contract.get("evaluated", False)),
    )


def load_contract_specs(path: str | Path) -> List[SafetyContract]:
    """Load every contract in a YAML specification file (extension points)."""
    import yaml

    data = yaml.safe_load(Path(path).read_text(encoding="utf-8"))
    if "contracts" in data:
        return [_contract_from_mapping(item["contract"]) for item in data["contracts"]]
    return [_contract_from_mapping(data["contract"])]


def load_contract_spec(path: str | Path) -> SafetyContract:
    """Load the first YAML contract specification (extension point; not a validated domain)."""
    return load_contract_specs(path)[0]


def verify_otology_contract() -> Dict[str, int]:
    """Convenience wrapper used by the supplementary analysis and tests."""
    return otology_contract().verify_monotone_override()
