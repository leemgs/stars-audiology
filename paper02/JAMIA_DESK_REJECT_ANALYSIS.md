# JAMIA desk-reject analysis — Paper B (`amiajnl-2026-021972`)

Prepared 2026-12-22 for the revision that re-targets Paper B to the *Journal
of Biomedical Informatics* (JBI).

## 1. What the decision actually said (verified facts)

| Item | Verified value |
|---|---|
| Manuscript | *A Deterministic Referral-Safety Contract for Medical-LLM Extraction of Time-Critical Otologic Symptoms: An Open Benchmark Evaluation* (Paper B, SAFE-EAR) |
| JAMIA Manuscript ID | `amiajnl-2026-021972` (Research and Applications) |
| Decision e-mail | Gmail thread `1a299f025a95809e`, message `1a299f025a95809e` |
| Received (UTC / KST) | 2026-12-21 18:49:41 UTC / 2026-12-22 03:49:41 KST |
| From | `Journal of the American Medical Informatics Association <onbehalfof@manuscriptcentral.com>` (reply-to `thomas.k@wustl.edu`) |
| To | `leemgs@gmail.com` |
| Subject | `amiajnl-2026-021972 Manuscript decision Research and Applications` |
| Body (verbatim) | "21-Dec-2026 Dr. Lim: I write you in regards to manuscript # amiajnl-2026-021972 entitled \"A Deterministic Referral-Safety Contract for Medical-LLM Extraction of Time-Critical Otologic Symptoms: An Open Benchmark Evaluation\" which you submitted to the Journal of the American Medical Informatics Association. Based on our editorial evaluation, I regret to inform you that we will not accept your manuscript for publication. Thank you for considering the Journal of the American Medical Informatics Association for the publication of your research. I hope the outcome of this specific submission will not discourage you from the submission of future manuscripts. Sincerely, Dr. Thomas Kannampallil Editor-in-Chief, the Journal of the American Medical Informatics Association" |
| Reviewer comments | **None.** This was an editor-level rejection without external review; no reviewer report exists. |
| Submission timeline | First submitted 2026-12-17 18:47 KST; returned for author attention 2026-12-18 13:07 KST (format/title-page/AI disclosure); resubmitted 13:41 KST; returned again 18:58 KST (corresponding-author e-mail mismatch); aligned to `leemgs@gmail.com` and resubmitted 2026-12-18 19:24 KST; desk reject 2026-12-22 03:49 KST (about 3.3 days after final resubmission, 4.4 days after first submission). |
| State at rejection | 16–17 pp main PDF; 3,493-word body; 174-word structured abstract; 4 main tables + 1 figure; 14 references; single author; 71 author-curated/synthetic cases (34 structured, 37 free text; 18 urgent free-text); rule v1/v2 + one `google/medgemma-4b-it` run (14/18 recall); no patient data; no clinician adjudication; no external validation; non-OA (₩0) route selected. |

## 2. Diagnosis (inferred from the manuscript; the editor did not give reasons)

Because no reviewer comments were provided, the following is a structured
diagnosis of why this manuscript was unlikely to pass JAMIA's editorial
evaluation. Each factor cites the manuscript evidence that would have been
visible to the editor.

| # | Likely desk-reject factor | Evidence in the submitted version | Severity |
|---|---|---|---|
| 1 | **No real clinical notes / no external validation** | Title and Methods say "71 author-curated cases (34 structured, 37 free-text; no patient data)"; "not an external clinical validation set and has no independent clinical adjudication". JAMIA is the flagship AMIA journal for health-informatics applications; a purely author-curated benchmark with no real EHR/clinical text is a hard sell for Research and Applications. | Critical |
| 2 | **No clinician involvement or adjudication** | Single author specified rules, authored/curated cases, assigned labels, and tuned v2; "no independent clinical review or inter-annotator agreement assessment". | Critical |
| 3 | **Small sample, single model, single prompt; no powered comparison** | 18 urgent free-text notes; 19 benign controls; one 4B checkpoint (`google/medgemma-4b-it`), one zero-shot prompt, greedy decoding, single run; Wilson intervals wide (e.g., 56% 34–75; 78% 55–91); manuscript itself says "paired significance testing would be underpowered". | High |
| 4 | **Narrow domain and limited generalizability** | Seven conservative otology triggers; single symptom cluster; English-only synthetic notes; no workflow, time-to-referral, or clinical outcome; the `contract` is a composition property plus a small rule set, not yet integrated into a clinical system. | High |
| 5 | **Perceived incremental novelty/impact for JAMIA** | The safety-layer idea ("deterministic floor over probabilistic output") is conceptually familiar; the empirical core was 3 extractors × 37 notes; the previous version had only 14 references and no ablation, no exact intervals, no paired test, no failure-mode decomposition, no bootstrap, and no roadmap beyond one paragraph. A JAMIA editor could read it as a small benchmark evaluation rather than a generalizable informatics contribution. | High |
| 6 | **Reproducibility/provenance gaps** | The archived MedGemma run stored aggregate metrics only — no case-level predictions, checkpoint revision, library versions, or GPU record; the paper disclosed "single execution; independent rerun needed". Modern editors weigh this heavily for LLM studies. | Medium–High |
| 7 | **Reporting/LLM-specific expectations** | Only TRIPOD+AI was supplied; no TRIPOD-LLM checklist, no LLM-specific items (model version/date, prompts/settings, per-case outputs, human evaluation, intended-use/human oversight), and the AI-use disclosure was added only after a return request. | Medium |
| 8 | **Fit of article type / journal priorities** | JAMIA Research and Applications expects informatics applications with demonstrable clinical or health-system impact. This paper's contributions are methodological/benchmark-oriented; a methodology journal (e.g., JBI) is a closer match. | Medium–High |

**What was *not* the cause:** formatting. The 2026-12-18 returns were author-attention
requests (title-page fields, compiled-PDF + LaTeX upload, AI disclosure,
corresponding-author e-mail match) and were all fixed before the final
resubmission; the 2026-12-21 decision was an editorial evaluation, not another
administrative return.

## 3. Response taken in the JBI revision (2026-12-22)

1. **Re-target to a methodology journal with a ₩0 subscription route.**
   *Journal of Biomedical Informatics* (Elsevier; SCIE; IF 5.9; hybrid with no
   APC on the subscription route; single anonymized review; body ≤6,000 words,
   ≤8 displays) is the closest scope match for a contract + benchmark + ablation
   contribution. Alternatives verified: CMPB (Elsevier, ≤3,500 words) and JOMS
   (Springer, double anonymous, IF 8.8). See `JOURNAL_SELECTION.md`.
2. **Strengthen methodological rigor using only existing data/reproducible code**:
   - exhaustive verification of the monotone-override invariant over all 256
     feature vectors (decision, gate, monotonicity, rule-order invariance);
   - exact Clopper–Pearson 95% CIs alongside Wilson CIs;
   - paired exact McNemar test for rule v1 vs v2 (`p = 0.109`; honestly reported
     as underpowered rather than spun);
   - case-level bootstrap 95% CIs for rule-based macro-F1;
   - leave-one-rule-out ablation and combined-rule design ablation (asymmetry
     requirement prevents over-referral: structured specificity 100% → 87% when
     replaced by tinnitus alone);
   - post hoc v2 component ablation (suppression, co-occurrence, cue expansion)
     and a clause-scoped v2c design probe (4/4 historical probes, 18/18 recall,
     19/19 specificity on the benchmark);
   - failure-mode decomposition by feature and category;
   - illustrative prevalence arithmetic, explicitly labelled as arithmetic and
     not a prevalence estimate;
   - a domain-neutral `SafetyContract` engine plus an explicitly unevaluated
     BE-FAST extension spec.
3. **Improve reporting and transparency**: restructured to JBI's Introduction /
   Related Work / Methods / Results / Discussion / Conclusion format; Statement
   of Significance; 29 verified references with DOIs; TRIPOD-LLM checklist added
   (with honest partial/n-a marks); dedicated Elsevier generative-AI declaration
   section; staged clinical-translation roadmap.
4. **Remove circularity in claims**: the manuscript continues to state that
   MedGemma shares the author-defined schema/labels and is not external
   validation; new ablations are labelled post hoc, in-sample; the missing
   case-level MedGemma predictions are disclosed and flagged as a rerun item.

## 4. What remains unfixable without new work (must stay disclosed)

- No independently adjudicated clinical notes or external validation cohort.
- No clinician review of labels/rules or inter-annotator agreement.
- One author, one LLM checkpoint, one prompt, 18 urgent free-text notes.
- No case-level MedGemma predictions in the archived run.
- No workflow, fairness/equity, prevalence-weighted alert burden, or
  time-to-referral outcomes.
- JBI's guide says healthcare-professional involvement in evaluation is
  expected; our clinical involvement is prospective (roadmap Phases 1–3).
