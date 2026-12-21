# Submission-system fields (copy-paste sheet)

Plain-text values for the online submission forms of both manuscripts. Text is
copied from the current LaTeX sources; if a manuscript changes, update this file.
Last synced with `main.tex` of each paper (Paper A 30 pp, Paper B 25 pp; Paper B
rebuilt 2026-12-22 for the Journal of Biomedical Informatics, JBI, after the
JAMIA desk rejection).

> **Check before pasting:** (1) the cover-letter dates read December 15, 2026
> (Paper A) and December 22, 2026 (Paper B); change them if you submit on a
> different day; (2) Paper B is now targeted at JBI (Elsevier): the JBI Guide for
> Authors was verified on 2026-12-22
> (https://www.sciencedirect.com/journal/journal-of-biomedical-informatics/publish/guide-for-authors)
> — 6,000-word body, 300-word structured abstract, ≤8 figures+tables, Statement
> of Significance, graphical abstract, single anonymized review, and ₩0 on the
> subscription route (open access optional). See `paper02/SUBMISSION_CHECKLIST.md`
> and `paper02/JOURNAL_SELECTION.md`; (3) the AJA masked-review procedure requires
> the **blinded** build and the separate title page, see the file list for Paper A.

---

## Paper A — *American Journal of Audiology* (AJA)

| Field | Value |
|---|---|
| Article type | Research Article (survey-weighted public-data analysis) with a planned primary contrast. The cover letter asks the editor for guidance on the best category. |
| Title (139 chars) | Perceived Stress, Tinnitus, and Audiometric Hearing Loss in Korean Adults Aged 40–69: A Survey-Weighted Cross-Sectional Analysis of KNHANES |
| Running head (54 chars) | Perceived Stress, Tinnitus, and Audiometric Thresholds |
| Author | Geunsik Lim (sole author, corresponding author) |
| Affiliation | Sungkyunkwan University, Republic of Korea |
| Corresponding e-mail | leemgs@g.skku.edu |
| ORCID | 0000-0003-1845-7132 |
| Keywords | tinnitus; hearing loss; audiometry; perceived stress; KNHANES; survey-weighted analysis |
| Abstract length | 234 words by the manuscript's count (about 240 if you also count the section headings and numbers differently), structured (Purpose, Method, Results, Conclusions); AJA range 150–250 |
| Body length | about 4,850 words; 30 pages including references, tables and figures (AJA suggests 40) |
| Tables / figures | 3 main tables + 3 supplementary tables; 2 figures |
| Reporting guideline | STROBE (checklist `paper/checklists/STROBE_checklist.md`) |
| Registration | Not registered |
| Open repository | https://github.com/leemgs/stars-audiology |

### Abstract (plain text, 234 words by the manuscript's count)

**Purpose:** STARS tests, in nationally representative survey data, whether perceived stress is associated more strongly with the tinnitus symptom than with the audiometric threshold. The primary contrast and adjustment set were planned (no external registration). The exposure is perceived stress (a single general item), not occupational stress, and every estimate is an association, not a cause.

**Method:** KNHANES V (2010–2012; adults 40–69) is the primary cohort because it carries a general perceived-stress item; U.S. NHANES (2011–2018) provides supporting analyses under a PHQ-9 distress proxy. A directed acyclic graph fixes the minimal-sufficient adjustment set (age, sex, occupational noise) and separates confounders from mediators. Outcomes are modeled with survey-weighted (Taylor-linearized) regression, per STROBE.

**Results:** In KNHANES, high perceived stress was associated with tinnitus (OR 1.42, 95% CI 1.26–1.60) but more weakly with better-ear hearing loss (OR 1.18, 0.99–1.41), the planned primary contrast (H1). The tinnitus association persisted after adjustment for depressed mood and audiometric hearing loss and for non-bothersome tinnitus. After excluding middle-ear pathology by bilateral tympanometry, the hearing-loss association strengthened (OR 1.29, 1.07–1.55); the contrast is therefore one of degree, not presence versus absence, and the odds ratios were not formally compared. NHANES showed directional consistency under a distinct proxy, not external validation.

**Conclusions:** In representative Korean adults, perceived stress tracked the tinnitus symptom more strongly than better-ear hearing loss after adjustment. The cross-sectional, single-item measures preclude causal or mechanistic inference; reverse causation remains plausible.

### Statements

- **Author contributions (CRediT):** Geunsik Lim — Conceptualization, Methodology, Software, Formal analysis, Data curation, Writing (original draft & editing), Visualization. The author read and approved the manuscript.
- **Funding:** No external funding was received for this study. Any funding for the prospective clinical extension will be disclosed at that stage.
- **Conflicts of interest:** The author declares no competing interests.
- **Ethics approval:** The analyses use publicly available, fully deidentified survey microdata (KNHANES, NHANES) under each provider's data-use terms and do not constitute new human-subjects research. A prospective clinical extension will obtain institutional review board approval before any data collection.
- **Analysis-plan status and registration:** The study was not registered. The planned primary contrast and adjustment set were the intended analysis. A fully adjusted model, false-discovery-rate control and conductive-ear exclusion (tympanometry) were added after primary estimates were available and are labeled exploratory. The versioned repository records when each analysis was added; it is a change log, not an external registration.
- **Data availability:** KNHANES data are available from the Korea Disease Control and Prevention Agency subject to official access procedures; NHANES public-use files are available from the U.S. CDC. The repository provides code, configuration, variable-mapping templates and a synthetic-data generator, and does not redistribute restricted raw data.
- **Code availability:** https://github.com/leemgs/stars-audiology (open-source license).
- **AI-use disclosure:** Generative AI tools assisted in drafting and structuring the manuscript and the code scaffold; the author reviewed and is responsible for all content.

### Files to upload

| Role | File | Note |
|---|---|---|
| Masked manuscript | `paper/main_blinded.pdf` | Blinded build of the current `main.tex` (30 pp): author block, CRediT/corresponding-author lines and repository URL are replaced by "withheld" placeholders; PDF metadata Author/Title are empty; no identifying links; the companion study is called "the companion paper" (the name SAFE-EAR appears only in the non-blinded build). Rebuild with `cd paper && pdflatex "\def\BLIND{}\input{main.tex}"` (3 passes) after any edit. `paper/main.pdf` is the **non-blinded** build; do not upload it to a masked review. |
| Title page (not anonymized) | `paper/title_page.pdf` | Upload separately. |
| Supplementary material | `paper/supplement.pdf` | Methods S1–S2, Tables S1–S3. |
| Reporting checklist | `paper/checklists/STROBE_checklist.md` | Convert to PDF or paste into the form if required. |
| Cover letter | `paper/cover_letter.md` | Dated December 15, 2026. |

---

## Paper B — *Journal of Biomedical Informatics* (JBI, Elsevier)

> **Status (2026-12-22):** SUBMITTED. After the JAMIA submission
> (`amiajnl-2026-021972`) was declined without external review on 2026-12-21
> 18:49 UTC (2026-12-22 03:49 KST), the manuscript was re-targeted to JBI and
> submitted via Editorial Manager as **JBI-26-4966** on 2026-12-22 07:54 KST
> (status **Submitted to Journal**, Original Research, subscription route ₩0).
> Confirmation e-mail 07:55 KST. Details: `paper02/submission_evidence/JBI_SUBMISSION_RECORD.md`;
> see also `paper02/JOURNAL_SELECTION.md` and `paper02/SUBMISSION_CHECKLIST.md`.

| Field | Value |
|---|---|
| Article type | Original Research (Editorial Manager entry for a JBI research paper / "Research Paper" in the JBI Guide) |
| Title (132 chars) | A Deterministic Referral-Safety Contract for Medical-LLM Extraction of Time-Critical Otologic Symptoms: An Open Benchmark Evaluation |
| Running head (49 chars) | Deterministic Referral Safety over LLM Extraction |
| Short name of the study | SAFE-EAR |
| Author | Geunsik Lim (sole author, corresponding author) |
| Affiliation | College of Information and Communication Engineering, Sungkyunkwan University, 2066 Seobu-ro, Jangan-gu, Suwon, Gyeonggi-do 16419, Republic of Korea |
| Corresponding e-mail | **leemgs@g.skku.edu** (use the same address when creating the JBI Editorial Manager account; change everywhere consistently if another address is chosen) |
| ORCID | 0000-0003-1845-7132 |
| Keywords | Natural Language Processing; Large Language Models; Patient Safety; Referral; Otolaryngology; Clinical Decision Support |
| Abstract length | 272 words, structured (Objective, Methods, Results, Conclusion); JBI limit 300 |
| Body length | 5,534 words of main text (Introduction through Conclusion, excluding abstract, references, tables, figures, captions, declarations); JBI limit 6,000; 25 pages |
| Tables / figures | 6 tables (including Statement of Significance as Table 1) + 1 figure = 7 displays (JBI limit 8); Supplementary Tables S1–S8 are online-only |
| Title page | present; standalone `paper02/title_page.pdf`; degree, department, postal address and telephone completed |
| Graphical abstract | required: `paper02/graphical_abstract.pdf` (preferred vector format) and `paper02/graphical_abstract.png` (1600×900) |
| Highlights (optional) | `paper02/highlights.txt` (5 bullets, each ≤85 characters) |
| Reporting guidelines | TRIPOD+AI (`paper02/checklists/TRIPOD-AI_checklist.md`) and TRIPOD-LLM (`paper02/checklists/TRIPOD-LLM_checklist.md`) |
| Review model | single anonymized (submission build `paper02/main.pdf`; `main_blinded.pdf` kept only if requested) |
| Charges | **Subscription route: ₩0** (do not select open access; optional OA APC USD 3,550 on the official Elsevier price list of 2026-12-02) |
| Open repository | https://github.com/leemgs/stars-audiology |

### Abstract (plain text, 272 words)

**Objective:** To test a contract-based architecture that separates a non-overridable deterministic referral rule from the fallible text extraction that feeds it, and to quantify how extraction constrains end-to-end safety for time-critical otologic symptoms.

**Methods:** Seven guideline-informed red-flag rules were evaluated on a 71-case open benchmark (34 encoded structured cases and 37 free-text notes; author-curated or synthetic, with no patient data). We measured rule coverage on encoded features and end-to-end performance through two deterministic rule references (naive v1; in-sample tuned v2) and `google/medgemma-4b-it`, using one schema, adapter, and metric set. We verified the monotone-override invariant exhaustively over all 256 feature vectors, ran leave-one-rule-out and extractor-component ablations, and report Wilson and exact Clopper–Pearson 95% confidence intervals (CIs).

**Results:** On structured cases, the layer reached 100% sensitivity (19/19; exact 95% CI, 82–100) and 100% specificity (15/15; 78–100). With identical free text, recall was 56% (10/18; 31–79) for v1, 78% (14/18; 52–94) for MedGemma-4B, and 100% (18/18; 82–100) for v2; specificity was 89%, 100%, and 100%, respectively. Misses concentrated in colloquial and ambiguous phrasing (v1, 6 of 8 missed urgent notes; MedGemma, 3 of 4). Replacing the combined tinnitus-with-asymmetry rule by tinnitus alone reduced structured specificity from 100% to 87%. A clause-scoped suppression probe recovered all four historical-context probe notes, a design hypothesis that remains to be tested prospectively.

**Conclusion:** The architecture ensures that a fired rule cannot be suppressed, but it cannot rescue a feature the extractor misses. Author-curated cases, one open LLM, and small samples limit inference. Separating the software invariant from extraction performance localizes residual risk and defines a protocol for validation on adjudicated clinical notes.

### Statements

- **Author contributions (CRediT):** Geunsik Lim — Conceptualization, Methodology, Software, Formal analysis, Writing (original draft and editing), Visualization. The author read and approved the manuscript.
- **Funding:** This research did not receive any specific grant from funding agencies in the public, commercial, or not-for-profit sectors.
- **Conflicts of interest:** The author declares that he has no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper (Declaration of Competing Interest).
- **Ethics:** This computational study used no human-subjects data; all cases are author-curated or synthetic, so institutional review board approval and informed consent were not required. Prospective evaluation on clinical notes will proceed only with the required institutional review and data governance.
- **Data Availability Statement:** All data underlying the results are the author-curated benchmark (no patient data). The benchmark, rules, contract engine, extractors, evaluation harness, tests, generated tables, archived result files and executable notebook are available at https://github.com/leemgs/stars-audiology; `paper02/outputs/` holds the run behind every reported number, including `supplementary_analysis.json`. Model-license acceptance and compatible compute are required to rerun MedGemma.
- **Supplementary material:** Online-only supplement (Tables S1–S8): S1 rule specification; S2 per-feature metrics for all three systems; S3 extraction prompt and schema; S4 post hoc historical-context probe incl. clause-scoped v2c; S5 exact/Wilson CIs; S6 leave-one-rule-out and combined-rule ablation; S7 failure-mode decomposition; S8 illustrative prevalence arithmetic. Completed TRIPOD+AI and TRIPOD-LLM checklists supplied separately.
- **AI-use disclosure (dedicated section before references in `main.tex`):** During the preparation of this work the author used Claude Code (Anthropic), an AI coding assistant running the Claude Sonnet 5.5 model, for language editing; LaTeX typesetting, reference formatting and manuscript preparation; and drafting and scaffolding of the evaluation code, unit tests and documentation. After using this tool/service, the author reviewed and edited the content as needed and takes full responsibility for the content of the published article. No AI-generated text was used as data, as a label, or as independent annotation.

### Files to upload (from `downloads/jamia-resubmission/` in the Pickle workspace)

| Role | File | Note |
|---|---|---|
| Manuscript (PDF) | `manuscript_JBI.pdf` (= `paper02/main.pdf`, 25 pp) | single anonymized review: author details visible. Masked copy `manuscript_JBI_blinded.pdf` (= `paper02/main_blinded.pdf`) only if requested |
| LaTeX source | `SAFE-EAR_JBI_LaTeX_source.zip` | main.tex, supplement.tex, tables/*.tex, title_page.tex, cover_letter.tex, checklists, figures |
| Supplementary | `supplement_JBI.pdf` (8 pp) | Tables S1–S8 |
| Graphical abstract | `graphical_abstract.pdf` (preferred) / `graphical_abstract.png` | required by JBI; PDF first, PNG backup |
| Highlights (optional) | `highlights.txt` | 5 bullets ≤85 chars |
| Title page | `title_page_JBI.pdf` | standalone |
| Cover letter | `cover_letter_JBI.pdf` and `.md`/`.txt` | dated 2026-12-22; no mention of any prior journal decision |
| Reporting checklists | `TRIPOD-AI_checklist.pdf` / `.md`, `TRIPOD-LLM_checklist.pdf` / `.md` | PDF + Markdown |
| Declaration of Competing Interest | `declaration_of_competing_interest.docx` | Elsevier format (.docx) |
| Journal comparison | `JOURNAL_SELECTION.md` | verified zero-fee SCIE candidates and official URLs |
| Claim audit | `CONTRIBUTION_AUDIT.md` | evidence/claim boundary |

### Known open limitation to keep in the letter and portal answers

The reported MedGemma result (14/18) was produced before version recording
existed and stores aggregate metrics only (no case-level predictions). The
manuscript states that the checkpoint revision, library versions and GPU were
not recorded, that the result comes from a single run, and that a paired
MedGemma test is therefore not computable. An independent rerun with the
current runner (`run_llm_eval.py`, which records `case_level` and
`run_metadata`) would fill that gap.
