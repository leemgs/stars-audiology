# Submission-system fields (copy-paste sheet)

Plain-text values for the online submission forms of both manuscripts. Text is
copied from the current LaTeX sources; if a manuscript changes, update this file.
Last synced with `main.tex` of each paper (Paper A rebuilt 2026-12-23 for
*Annals of Epidemiology* after the AJA-26-00483 editorial desk decline; Paper B
rebuilt 2026-12-22 for the *Journal of Biomedical Informatics*, JBI, after the
JAMIA desk rejection).

> **Check before pasting:** (1) the cover-letter dates read December 23, 2026
> (Paper A) and December 22, 2026 (Paper B); change them if you submit on a
> different day; (2) Paper A is now targeted at *Annals of Epidemiology*
> (Elsevier): the Guide for Authors was verified on 2026-12-23
> (https://www.sciencedirect.com/journal/annals-of-epidemiology/publish/guide-for-authors)
> — 3,000-word Original Article, 200-word structured abstract (Purpose, Methods,
> Results, Conclusions), ≤6 tables/figures, single-anonymized review, ₩0 on the
> subscription route, numbered references in citation order, generative-AI
> declaration before references. See `paper/ANNALS_GUIDELINE_VERIFICATION.md` and
> `paper/SUBMISSION_CHECKLIST.md`; (3) no prior-journal mention in the cover
> letter (answer the portal's prior-decision question factually if asked).

---

## Paper A — *Annals of Epidemiology* (Elsevier)

| Field | Value |
|---|---|
| Article type | Original Article (survey-weighted analysis of publicly available secondary survey data) |
| Title (139 chars) | Perceived Stress, Tinnitus, and Audiometric Hearing Loss in Korean Adults Aged 40–69: A Survey-Weighted Cross-Sectional Analysis of KNHANES |
| Running head (54 chars) | Perceived Stress, Tinnitus, and Audiometric Thresholds |
| Author | Geunsik Lim (sole author, corresponding author) |
| Affiliation | College of Information and Communication Engineering, Sungkyunkwan University, 2066 Seobu-ro, Jangan-gu, Suwon, Gyeonggi-do 16419, Republic of Korea |
| Corresponding e-mail | leemgs@g.skku.edu |
| ORCID | 0000-0003-1845-7132 |
| Keywords | tinnitus; hearing loss; audiometry; perceived stress; KNHANES; cross-sectional studies |
| Abstract length | **199 words**, structured (Purpose, Methods, Results, Conclusions); Annals limit 200 |
| Main-text length | **~2,680 words** (Introduction through Conclusions; Annals limit 3,000); 18 pages including references, tables, figure, declarations |
| Tables / figures | 3 main tables + 3 supplementary tables; 1 figure (DAG) = 4 displays (Annals limit 6) |
| Highlights | `paper/highlights.txt` — 5 bullets, each ≤85 characters |
| Reporting guideline | STROBE (`paper/checklists/STROBE_checklist.md`); completed checklist uploaded as Supplementary Material |
| Registration | Not registered |
| Charges | **Subscription route: ₩0** (do not select open access; optional OA APC USD 3,490) |
| Review model | Single anonymized (submit `paper/main.pdf`; `main_blinded.pdf` + `title_page.pdf` exist if a blinded copy is ever requested) |
| Open repository | https://github.com/leemgs/stars-audiology |

### Abstract (plain text, 199 words)

**Purpose:** To compare the associations of perceived stress with the tinnitus symptom and the audiometric threshold in nationally representative Korean adults aged 40–69.

**Methods:** We analyzed KNHANES V (2010–2012; domain n=10,467) with survey-weighted logistic regression. We contrasted perceived stress (single item, high versus low) with tinnitus and better-ear hearing loss (>25 dB HL), adjusting for age, sex, and occupational noise (a DAG-based minimal set). U.S. NHANES (2011–2018) provided a directional comparison using a PHQ-9 proxy.

**Results:** Weighted prevalence was 21.1% for tinnitus, 15.4% for hearing loss, and 24.3% for high perceived stress. Perceived stress was associated with tinnitus (OR 1.42, 95% CI 1.26–1.60) but more weakly with hearing loss (OR 1.18, 0.99–1.41; not formally compared). The tinnitus association persisted after adjustment for depressed mood (OR 1.29, 1.13–1.47) and hearing loss (OR 1.44, 1.27–1.64); after tympanometric exclusion of middle-ear pathology, the hearing-loss OR was 1.29 (1.07–1.55). NHANES showed a similar pattern under a PHQ-9 proxy.

**Conclusions:** Perceived stress was associated more strongly with tinnitus than with audiometric hearing loss. Cross-sectional single-item measures preclude causal inference, and reverse causation remains plausible.

### Statements

- **Author contributions (CRediT):** Geunsik Lim — Conceptualization, Methodology, Software, Formal analysis, Data curation, Writing (original draft & editing), Visualization. The author read and approved the manuscript.
- **Funding:** This research did not receive any specific grant from funding agencies in the public, commercial, or not-for-profit sectors.
- **Competing interests:** The author declares that he has no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.
- **Ethics approval and consent:** KNHANES V IRB Nos. 2010-02CON-21-C, 2011-02CON-06-C, 2012-01EXP-01-2C; NHANES NCHS Ethics Review Board Protocols #2011-17 and #2018-01; written informed consent obtained.
- **Analysis-plan status and registration:** The study was not registered. The primary contrast and adjustment set were planned; fully adjusted model, FDR control, and tympanometry-restricted analysis were added after the primary estimates and are labeled exploratory.
- **Data availability:** KNHANES (KDCA) and NHANES (U.S. CDC) public-use data under official access procedures; repository provides code, configuration, and variable mappings but does not redistribute restricted raw data.
- **Code availability:** https://github.com/leemgs/stars-audiology
- **Generative-AI declaration (section before references):** During the preparation of this work the author used Claude Code (Anthropic), an AI coding assistant, to assist with language editing, LaTeX typesetting, reference formatting, and drafting and scaffolding of the analysis code. After using this tool/service, the author reviewed and edited the content as needed and takes full responsibility for the content of the published article.

### Files to upload

| Role | File | Note |
|---|---|---|
| Manuscript (source) | `paper/main.tex` (+ `sections/`, `tables/`) | Annals accepts editable .tex source (PDF is not accepted as source; convert to .docx if preferred). PDF review copy: `paper/main.pdf` (18 pp). |
| Title page | `paper/title_page.pdf` | Author details, full postal address, corresponding e-mail, ORCID, CRediT, funding, competing interest, ethics, AI declaration. |
| Cover letter | `paper/cover_letter.md` | Dated December 23, 2026; <1 page; includes the secondary-data appropriateness/intricacies statement; no prior-journal mention. |
| Highlights | `paper/highlights.txt` | 5 bullets ≤85 characters each. |
| Supplementary material | `paper/supplement.pdf` | Supplementary Methods S1–S2, Tables S1–S3. |
| Reporting checklist | `paper/checklists/STROBE_checklist.md` | Updated 2026-12-23 for the Annals structure. |
| Blinded copy (only if requested) | `paper/main_blinded.pdf` | Optional; Annals default is single-anonymized. |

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

