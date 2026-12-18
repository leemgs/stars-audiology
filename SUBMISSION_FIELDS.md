# Submission-system fields (copy-paste sheet)

Plain-text values for the online submission forms of both manuscripts. Text is
copied from the current LaTeX sources; if a manuscript changes, update this file.
Last synced with `main.tex` of each paper (Paper A 30 pp, Paper B 16 pp; rebuilt 2026-12-17 after merging the AJA/JAMIA guideline polish from `main`).

> **Check before pasting:** (1) the cover-letter dates read December 15, 2026
> (Paper A) and December 17, 2026 (Paper B); change them if you submit on a
> different day; (2) JAMIA's author guidelines **were** verified on 2026-12-17
> (https://academic.oup.com/jamia/pages/General_Instructions): Research and
> Applications allows 4,000 main-text words, a 250-word structured abstract, 4
> tables, 6 figures, unlimited references, double spacing, and no charge on the
> standard subscription route. See `paper02/SUBMISSION_CHECKLIST.md`; (3) the AJA
> masked-review procedure requires the **blinded** build and the separate title
> page, see the file list for Paper A.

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

## Paper B — *Journal of the American Medical Informatics Association* (JAMIA)

| Field | Value |
|---|---|
| Article type | Research and Applications |
| Title (132 chars) | A Deterministic Referral-Safety Contract for Medical-LLM Extraction of Time-Critical Otologic Symptoms: An Open Benchmark Evaluation |
| Running head (49 chars) | Deterministic Referral Safety over LLM Extraction |
| Short name of the study | SAFE-EAR |
| Author | Geunsik Lim (sole author, corresponding author) |
| Affiliation | Sungkyunkwan University, Republic of Korea |
| Corresponding e-mail | leemgs@g.skku.edu |
| ORCID | 0000-0003-1845-7132 |
| Keywords (MeSH) | Natural Language Processing; Large Language Models; Patient Safety; Referral and Consultation; Otolaryngology |
| Abstract length | 174 words, structured (Objective, Materials and Methods, Results, Discussion, Conclusion); JAMIA limit 250 |
| Body length | 3,493 words of main text (Background through Conclusion, excluding abstract, references, tables, figures, declarations); 16 pages |
| Tables / figures | 4 tables + 1 figure in the manuscript (JAMIA caps: 4 and 6); Supplementary Tables S1-S4 are online-only |
| Title page | present; degree, department, postal address and telephone completed: Ph.D.; College of Information and Communication Engineering; 2066 Seobu-ro, Jangan-gu, Suwon 16419, Republic of Korea; +82-10-3071-5450 |
| Reporting guideline | TRIPOD+AI (checklist `paper02/checklists/TRIPOD-AI_checklist.md`) |
| Open repository | https://github.com/leemgs/stars-audiology |

### Abstract (plain text, 174 words by the manuscript's count)

**Objective:** To test a contract-based architecture that separates a non-overridable referral rule from the fallible text extraction that feeds it.

**Materials and Methods:** Seven guideline-informed rules were evaluated on 71 author-curated cases (34 structured, 37 free-text; no patient data). We measured rule coverage on encoded features and end-to-end performance through naive and benchmark-tuned rule references plus google/medgemma-4b-it, using a shared schema, adapter, and metrics.

**Results:** On the structured cases, the layer reached 100% sensitivity (19/19; 95% CI, 83–100) and specificity (15/15; 80–100). With identical free text, recall was 56% (10/18; 34–75) for the naive reference, 78% (14/18; 55–91) for MedGemma-4B, and 100% (18/18; 82–100) for the in-sample tuned reference. MedGemma specificity was 100% (19/19; 83–100); misses concentrated in colloquial and ambiguous phrasing.

**Discussion:** The architecture ensures that a fired rule cannot be suppressed, but it cannot rescue a feature the extractor misses. Author-curated cases, one independently developed LLM, and small samples limit inference.

**Conclusion:** Separating the software invariant from extraction performance localizes residual risk and defines a protocol for validation on adjudicated clinical notes.

### Statements

- **Author contributions (CRediT):** Geunsik Lim — Conceptualization, Methodology, Software, Formal analysis, Writing (original draft and editing), Visualization. The author read and approved the manuscript.
- **Funding:** None.
- **Conflicts of interest:** None declared.
- **Ethics:** This computational study used no human-subjects data; all cases are author-curated or synthetic. Prospective evaluation on clinical notes will proceed only with the required institutional review and data governance.
- **Data Availability Statement:** The benchmark, deterministic rules, extractors, evaluation harness, tests, generated tables and executable notebook are available at https://github.com/leemgs/stars-audiology; the archived result files in `paper02/outputs/` record the run behind every reported number. Model-license acceptance and compatible compute are required to rerun MedGemma. No patient data are used or redistributed.
- **Supplementary material:** An online-only supplement gives the full operational rule specification (Table S1), per-feature metrics for all three systems (Table S2), the exact extraction prompt and target schema (Table S3), and the post hoc historical-context probe (Table S4). The completed TRIPOD+AI checklist is uploaded alongside it.
- **AI-use disclosure (ScholarOne metadata field, resubmission 2026-12-18):** During the preparation of this manuscript the author used Claude Code (Anthropic), an AI coding assistant running the Claude Sonnet 5.5 model, for language editing, LaTeX manuscript preparation and formatting, and drafting and scaffolding of the evaluation code, unit tests, and documentation. The author conceived and designed the study, directed all use of the tool, reviewed and verified all AI-assisted text, code, tables, and results, and takes full responsibility for the content of the manuscript. No generated text was treated as clinical evidence, as data, as a label, or as independent annotation.

### Files to upload

| Role | File | Note |
|---|---|---|
| Manuscript | `paper02/main.pdf` (with author details) or `paper02/main_blinded.pdf` (masked) | Use the masked file only if JAMIA asks for an anonymized manuscript; check the journal site. The masked build (16 pp) replaces the author block, corresponding-author/CRediT lines and the repository URL with "withheld" placeholders, drops the "(STARS)" companion-study name, has empty PDF Author/Title, and contains no identifying links. Rebuild with `cd paper02 && pdflatex "\def\BLIND{}\input{main.tex}"` (3 passes) after any edit. |
| Supplementary material | `paper02/supplement.pdf` | Supplementary Tables S1-S4 (4 pp). |
| Reporting checklist | `paper02/checklists/TRIPOD-AI_checklist.md` | Convert to PDF or paste into the form if required. |
| Cover letter | `paper02/cover_letter.md` | Dated December 17, 2026; discloses the companion manuscript and the standard-licence intent. |

### Known open limitation to keep in the letter and portal answers

The reported MedGemma result (14/18) was produced before version recording
existed. The manuscript states that the checkpoint revision, library versions
and GPU were not recorded and that the result comes from a single run.
