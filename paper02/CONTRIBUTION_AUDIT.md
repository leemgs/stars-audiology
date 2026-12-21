# Paper B contribution audit (post-JAMIA desk-reject revision)

This audit separates manuscript claims that are supported now from additions
that require new data. It is intended to prevent cosmetic model-count expansion
from being mistaken for stronger clinical evidence.

## Contribution hierarchy after revision

1. **Primary methodological contribution — contract decomposition.** The paper
   separates a deterministic monotone-override invariant from the extraction
   assumption on which end-to-end recall depends, and packages it as a
   domain-neutral `SafetyContract` engine whose invariant is verified
   exhaustively over all 256 feature vectors (decision consistency, gate
   override for arbitrary model outputs, monotonicity, rule-order invariance).
2. **Primary empirical contribution — localization of residual risk.** Holding
   the safety layer and notes fixed while changing the extractor yields 56%,
   78%, and 100% end-to-end recall. The extraction bottleneck is independent of
   rule implementation and persists for an independently developed open LLM.
3. **Supporting contribution — authorship-independent stress test.** MedGemma
   did not generate benchmark cues or rule logic. This reduces circularity but
   does not make author-curated notes an external validation set.
4. **Infrastructure contribution — replaceable components.** The shared schema,
   adapter, rule layer, benchmark, metrics, contract engine, and tests allow
   either notes or extractors to be replaced while the other components remain
   fixed.
5. **Rigor contribution — ablations and failure decomposition.** Leave-one-rule-out
   and combined-rule ablation show which rule structures prevent over-referral
   (removing the asymmetry requirement lowered structured specificity from 100%
   to 87%); v2 component ablations quantify each in-sample component; a
   clause-scoped design probe (v2c) recovered all four historical-context probe
   notes while retaining benchmark performance, as a hypothesis for prospective
   testing.

## Claim boundary

| Claim | Current support | Permitted wording |
|---|---|---|
| A fired rule cannot be suppressed by a model score | Architecture + exhaustive verification over 2^8 assignments + unit tests | Structural invariant on the finite schema |
| Encoded red-flag taxonomy is covered | 19/19 structured positives (exact 95% CI 82–100) | Benchmark coverage |
| Complete clinical safety | Not evaluated | Must not be claimed |
| MedGemma performance on this benchmark | Executed 14/18 recall, 19/19 specificity | Descriptive benchmark result |
| Model superiority | Only 18 urgent notes; paired test not computable for MedGemma | Must not be claimed |
| Combined tinnitus+asymmetry rule prevents over-referral | Structured specificity drops 100%→87% when replaced by tinnitus alone | In-sample design ablation |
| Clause-scoped context handling fixes mixed-concern notes | 4/4 on four author-constructed probes; 18/18, 19/19 on benchmark | Post hoc design hypothesis |
| Real-note transportability | No patient notes | Prospective only |

## What changed after the JAMIA desk rejection (2026-12-22)

- Journal of Biomedical Informatics (Elsevier; hybrid, subscription route ₩0;
  single anonymized review; 6,000-word limit) selected as the target.
- Manuscript restructured to JBI format: Introduction / Related Work / Methods /
  Results / Discussion / Conclusion; Statement of Significance (Table 1);
  structured abstract with Objective/Methods/Results/Conclusion (265 words);
  29 references with DOIs; dedicated Elsevier generative-AI declaration section.
- Added: generic `contract.py` engine + exhaustive invariant verification;
  exact Clopper–Pearson CIs; exact McNemar test for rule v1 vs v2 (p = 0.109);
  case-level bootstrap CIs for rule-based macro-F1; leave-one-rule-out and
  combined-rule ablation; v2 component ablation and clause-scoped v2c probe;
  failure-mode decomposition; illustrative prevalence arithmetic (labelled as
  arithmetic, not prevalence); staged clinical-translation roadmap; TRIPOD-LLM
  checklist.
- Added submission artifacts: graphical abstract (required by JBI), highlights,
  standalone title page, JBI cover letter, updated checklist.

## Claim boundary on added analyses

| Added analysis | Basis | Limitation |
|---|---|---|
| Exact CIs | stored counts | small n; descriptive |
| McNemar v1 vs v2 | deterministic predictions on 37 notes | p = 0.109; underpowered, not superiority |
| MedGemma paired test | not computable | archived run lacks case-level predictions |
| Rule ablation | deterministic layer + v1/v2 predictions | structured cases and in-sample diagnostics |
| v2 component ablation / v2c | post hoc on same 37 notes | not independent validation; not a new claimed system |
| Failure-mode counts for MedGemma | derived from archived recall/support | feature-level only, no case listing |
| Prevalence arithmetic | Bayes arithmetic from measured sens/spec | illustrative only; benchmark enriched; no prevalence estimate |
| Contract verification | exhaustive over 256 feature vectors | verifies implementation, not clinical completeness |
| Stroke extension | YAML spec only | explicitly `evaluated: false`; no data, no clinical claim |

## Highest-value next study

A locked pilot on consecutively sampled, deidentified otology notes would add
more value than additional tuning on synthetic cases. Before annotation or
model execution, freeze the eligibility criteria, schema, rules, prompt, and
primary endpoint. Use two independent clinical annotators plus adjudication and
report case flow, sensitivity/specificity with confidence intervals, parse or
abstention failures, clinician review time, and inter-annotator disagreement.

## Secondary extensions

- Compare two additional independently developed LLMs only after fixing the
  prompt and analysis plan; retain per-case outputs for paired analysis.
- Add Korean notes as a separately reported transportability cohort rather than
  translating the existing benchmark and pooling results.
- Evaluate reviewer workload and false-alert burden at realistic prevalence.
- Version the guideline-to-rule traceability matrix and have it reviewed by an
  otologist before any clinical deployment claim.
