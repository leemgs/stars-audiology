# TRIPOD-LLM Checklist — SAFE-EAR (Paper B)

Reporting checklist for the LLM evaluation component of the study, following
the TRIPOD-LLM statement (Gallifant et al., *Nature Medicine* 2025;31:60–69;
doi:10.1038/s41591-024-03425-5). Scope: this study is an **LLM evaluation (E)**
of schema-constrained information extraction from short otologic free-text
notes, with a deterministic referral rule layer as the downstream task. The
primary objects evaluated are the deterministic rule layer and three extractors
(rule v1, rule v2, `google/medgemma-4b-it`). No patient/EHR data are used and
no clinical outcome is evaluated.

**Legend:** ✅ addressed · ◑ partial (reason stated) · n/a not applicable ·
**[Prospective]** planned/not evaluated in this study.

| Item | TRIPOD-LLM item | Status | Where / note |
|---|---|---|---|
| 1 | Title identifies development/fine-tuning/evaluation of an LLM, task, target population, outcome | ✅ | Title: evaluation of medical-LLM extraction of time-critical otologic symptoms; outcome = red-flag features/urgent referral |
| 2 | Abstract (TRIPOD-LLM for Abstracts) | ✅ | Structured abstract: Objective / Methods / Results / Conclusion (265 words) |
| 3a | Healthcare context/use case and rationale | ✅ | Introduction (SSNHL emergency; LLM-assisted documentation/triage) |
| 3b | Target population, intended use, intended users | ✅ | Introduction; Methods §3.1, §3.3; Discussion §5.2 |
| 4 | Objectives; stage of LLM development/evaluation | ✅ | Introduction (RQ1–RQ3); §3.1 (`google/medgemma-4b-it`, released checkpoint, zero-shot evaluation only) |
| 5a | Data sources separately for training/tuning/evaluation | ✅ | §3.4: 71 author-curated/synthetic cases, no patient data; MedGemma was not trained or tuned by the authors |
| 5b | Relevant data points and distribution/descriptors (source, language, country) | ✅ | §3.4: 34 structured (19 urgent/15 benign) + 37 free-text (18 urgent/19 benign); English; four challenge categories; laterality/onset metadata |
| 5c | Oldest/newest dates of text used in development and evaluation | n/a | Evaluation cases are author-constructed in 2026 and are not temporally sampled; no temporal provenance applies (stated in §3.4) |
| 5d | Data pre-processing and quality checking across corpora/settings | ✅ | §3.4, §3.6: deterministic normalization, cue lists, schema adapter; single author |
| 5e | Missing/imbalanced data handling; reasons for omission | ✅ | Complete synthetic cases; urgency imbalance (18 urgent text notes) stated; sparse feature supports reported (§4.2, Supp. Table S2/S7) |
| 6a | LLM name, version, last training date | ◑ | `google/medgemma-4b-it` (MedGemma Technical Report, 2025); exact checkpoint revision/last training date were not recorded in the archived run — disclosed in §4.6 and Limitations; rerun path records `resolved_commit_hash` |
| 6b | LLM development process (architecture, training, fine-tuning, alignment) | n/a | No development, fine-tuning, or alignment by the authors; released checkpoint evaluated as-is (technical report cited) |
| 6c | How text was generated: prompt engineering, settings, consistency | ◑ | §3.6: single zero-shot prompt, greedy decoding (`do_sample=False`), max 256 new tokens, one user turn, no image input; prompt verbatim in Supp. Table S3; run-to-run consistency 1.00 (greedy). Archived run did not store inference date/checkpoint hash |
| 6d | Initial and post-processed LLM output | ✅ | §3.6: raw JSON output → robust parser (fence/prose tolerant; brace-balanced) → schema fields → boolean features; all-unknown fallback can only under-flag |
| 6e | Classification rationale, probabilities, thresholds | n/a | No probabilistic threshold: deterministic mapping of schema fields to boolean features; `unknown`/missing → False (conservative) |
| 7a | Quality metrics for generative outputs (consistency, accuracy, errors) | ✅ | §3.5, §4.2: per-feature P/R/F1, document exact feature match, urgency-changing error rate, end-to-end recall/specificity, run consistency |
| 7b | Metric relevance to downstream deployment; correlation with human evaluation | ◑ | §3.5, §4.6: urgency-changing error rate is the downstream-relevant metric; no human evaluation or deployment outcome assessed (Limitations) |
| 7c | Outcome definition, how predictions computed, inference date, metrics | ◑ | §3.5–3.6: formulas/code and metrics fixed; inference date and exact environment were not stored in the archived MedGemma run (disclosed); backend archived JSON remains the source of every number |
| 7d | Assessor qualifications, instructions, demographics, inter-assessor agreement | ◑ | Labels and cases authored by one informatics researcher; no independent assessors or inter-assessor agreement (Limitations) |
| 7e | Performance compared with other LLMs, humans, benchmarks | ✅ | Three systems compared on identical notes (rule v1, rule v2, MedGemma-4B); no human clinician comparator (§4.6, Table 4) |
| 8a | Annotation guideline with examples | ✅ | §3.4, §3.6: labels encode intended rule semantics before extraction; rule traceability Supp. Table S1; schema Supp. Table S3 |
| 8b | Number of annotators, multi-annotator proportion, agreement | ◑ | Single author annotated/curated all cases; 0% multi-annotated; no agreement statistic (disclosed) |
| 8c | Background/experience of annotators or labelling models | ✅ | Single author, informatics researcher (not a clinician); no model-labelled data (Limitations) |
| 9a | Prompt design, curation and selection process | ✅ | §3.6, Supp. Table S3: one fixed zero-shot prompt with fixed schema; no examples/cue lists/gold labels |
| 9b | What data were used to develop the prompts | ✅ | Schema only; no benchmark data used (stated §3.6) |
| 10 | Summarization preprocessing | n/a | Task is field extraction, not summarization |
| 11 | Instruction tuning/alignment details | n/a | No instruction tuning or alignment performed |
| 12 | Compute (hardware, time, cost, FLOPs) | ◑ | §4.6: free-tier GPU with greedy decoding; exact GPU model/time/FLOPs were not archived (disclosed) |
| 13 | Ethical approval / consent / waiver | ✅ | No human-subjects data; ethics statement in Declarations; future clinical evaluation requires institutional review and governance |
| 14a | Funding source and role | ✅ | Declarations: no specific grant from public, commercial, or not-for-profit sectors |
| 14b | Conflicts of interest | ✅ | Declarations: none declared |
| 14c | Protocol access | ◑ | No formal / registered protocol; the released repository (code, rules, benchmark, archived JSONs) serves as the executable analysis record (stated §3.8) |
| 14d | Registration information | ✅ | Not registered (single-author methodological benchmark; no prospective clinical trial) |
| 14e | Data availability | ✅ | Declarations: open benchmark and archived result files at `https://github.com/leemgs/stars-audiology`; no patient data |
| 14f | Code availability | ✅ | Declarations: rules, contract engine, extractors, harness, tests, notebook released at the same repository |
| 15 | Patient and public involvement | ✅ | No patient or public involvement (author-curated benchmark); stated in Declarations/Acknowledgements |
| 16a–16d | Patient/EHR flow, characteristics, split distribution, events | n/a | No patient/EHR data. Case flow (71 cases: 34 structured + 37 free-text; 18/19 urgent/benign) reported in §3.4 and Table 2 |
| 17 | LLM performance per prespecified metrics | ✅ | §4.1–4.6, Tables 2–6, Supplementary Tables S2, S5–S7 |
| 18 | LLM updating results | n/a | No LLM updating. The rule-based v1→v2 improvement is an extractor reference, not LLM updating (§3.6) |
| 19a | Overall interpretation including fairness | ✅ | §5.1: interpretation; fairness not evaluated and stated as a limitation (no demographics) |
| 19b | Limitations: bias, statistical uncertainty, generalizability | ✅ | §5.3 Limitations; §5.4 Threats to validity |
| 19c | Challenges in using data for the task/domain (representation, missingness, harmonization, bias) | ◑ | §5.3: English-only, synthetic, benchmark enriched for red flags; single-concern notes; no real-note ambiguity |
| 19d | Intended use, input, end-user, autonomy/human oversight | ✅ | §3.3: research prototype, not diagnostic or autonomous triage; extractor returns schema only; urgent rule overrides model; clinician review required |
| 19e | Handling poor-quality or unavailable input data | ✅ | §3.6: conservative all-unknown parse fallback can only under-flag; parse-failure escalation listed as a future governance requirement (§3.3, §5.2 roadmap) |
| 19f | Required user interaction and expertise | ◑ | **[Prospective]** roadmap Phase 2–3: clinician verification, review time, escalation and monitoring are specified but not evaluated |
| 19g | Next steps for applicability and generalizability | ✅ | §5.2, §5.4, §6: locked retrospective pilot on adjudicated notes; clause-scoped design probe; multilingual/setting transportability to be reported separately |

**Scope note.** This checklist covers the realized content of the SAFE-EAR
manuscript (`../main.tex`). The deterministic contract and open benchmark are
reported with real results; real clinical-note validation, clinician
adjudication, workflow outcomes, and transportability to other domains or
languages are explicitly prospective. The companion STARS survey manuscript
(`../../paper/`) is a separate study with its own STROBE checklist and shares
no patient data, participants, or results with this paper.

Reference: Gallifant J, Afshar M, Ameen S, et al. The TRIPOD-LLM reporting
guideline for studies using large language models. *Nat Med*. 2025;31(1):60–69.
doi:10.1038/s41591-024-03425-5.
