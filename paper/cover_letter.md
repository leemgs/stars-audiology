# Cover Letter (Draft)

> Draft for the STARS submission to the *American Journal of Audiology* (AJA).
> Optionally address the letter to the handling editor by name; otherwise the
> generic "Dear Editor" greeting is submission-ready.

---

**December 15, 2026**

To the Editor-in-Chief
*American Journal of Audiology* (AJA)
American Speech-Language-Hearing Association

**Re: Submission of “Perceived Stress, Tinnitus, and Audiometric Hearing Loss in Korean Adults Aged 40–69: A Survey-Weighted Cross-Sectional Analysis of KNHANES.”**

Dear Editor,

I am pleased to submit my manuscript, **STARS** (**S**tress, **T**innitus, and **A**udiometric **R**esearch **S**tudy), for consideration in the *American Journal of Audiology*. I propose it as a **Research Article (survey-weighted public-data analysis) with a planned primary contrast**, and I would welcome your guidance on the most appropriate article category.

**What the manuscript is.** STARS reports a survey-weighted, reproducible analysis of the associations among perceived stress, tinnitus, and hearing outcomes in adults, built around one planned primary contrast and a plan for prospective follow-on components. The study was not externally registered. The primary contrast and a minimal sufficient adjustment set (from a causal DAG) were the planned analysis; several sensitivity analyses (a fully adjusted model, false-discovery-rate control, and conductive-ear exclusion by tympanometry) were added after the primary estimates were available and are labeled exploratory in the manuscript. The work is accompanied by fully open, reproducible code that regenerates every number, and its repository history records when each analysis was added.

**Primary finding (real KNHANES data).** In the Korea National Health and Nutrition Examination Survey (adults 40–69; otologic cycles 2010–2012)—which, unlike NHANES, carries a general perceived-stress item—high perceived stress was associated with **tinnitus** (OR 1.42, 95% CI 1.26–1.60, *p* < 0.001) but only weakly and non-significantly with the **audiometric threshold** (OR 1.18, 0.99–1.41, *p* = 0.07), which was instead dominated by occupational noise and age. This planned **symptom-versus-threshold contrast** (hypothesis H1) is the manuscript’s central contribution; the two odds ratios come from separate models with overlapping confidence intervals and were not formally compared, so the contrast is descriptive. In supporting U.S. NHANES analyses, the same directional pattern recurred under a PHQ-9 distress proxy—directional consistency, not external validation of the stress exposure. I am explicit that all estimates are cross-sectional associations, that reverse causation (tinnitus→stress) cannot be excluded, and that bias from the single-item exposure may operate in either direction.

**Why it fits AJA and why it matters clinically.** The work is deliberately audiology-centered: it separates tinnitus presence from bothersome tinnitus and analyzes better-ear, worse-ear, and high-frequency thresholds rather than a single better-ear summary. Clinically, it supports incorporating stress into counseling for stable tinnitus while cautioning against using psychosocial context to dismiss acute or asymmetric hearing loss. The separate SAFE-EAR companion study evaluates a deterministic referral-safety layer; those engineering results are not claimed as findings of this epidemiologic manuscript.

**Contributions.**
1. A reproducible survey-weighted result contrasting the association of perceived stress with the tinnitus **symptom** and with the audiometric **threshold**, without unsupported causal claims.
2. An open, reproducible scaffold—harmonized variable mappings, unit-tested design-based estimators (with domain estimation and conservative single-PSU handling), model cards, and safety tests—so others can regenerate every number and add local cohorts.
3. A planned KNHANES→NHANES external-validation plan (calibration, recalibration, common support, and subgroup fairness), clearly separated from the completed analyses.

**Rigor and reporting.** The observational analyses follow STROBE; TRIPOD+AI applies to the companion SAFE-EAR paper, and the planned clinical extension will follow SPIRIT. All code, configuration, tables, and a synthetic-data path are openly available at <https://github.com/leemgs/stars-audiology>.

**Length.** To respect AJA's length guidance, the prospective program components (external-validation and clinical-extension protocols) and the methods-detail tables have been moved to Supplementary Materials, and the abstract is 234 words (within ASHA's recommended 150–250 words). The manuscript is 30 pages including references, tables, and figures (32 including the separate title page), within AJA's suggested 40-page guideline; it reports its sensitivity analyses (worse-ear, high-frequency, tympanometry-based conductive exclusion, and confounder-vs-mediator treatments) transparently rather than selectively, and we would gladly shorten at the editor's discretion.

**Responsible-AI statement.** Any prediction model in STARS is a research risk-stratification tool with a declared intended use—never a screening, diagnostic, or triage device—and open medical language models are confined to clinician-verified research extraction. Generative AI tools assisted in drafting; the author reviewed and takes full responsibility for all content.

**Declarations.** This manuscript is original, is not under consideration elsewhere, and has not been published previously. The author has approved the submission and agrees to be accountable for the work. The analyses use fully deidentified, publicly available survey data; any prospective clinical extension will proceed only under institutional review board approval. The author declares no competing interests. No external funding supported this work.

I believe STARS offers AJA readers a transparent, reproducible, and clinically safe template for studying stress-related auditory outcomes, and I thank you for considering it.

Sincerely,

**Geunsik Lim** (sole and corresponding author) — Sungkyunkwan University, Republic of Korea — leemgs@g.skku.edu — ORCID [0000-0003-1845-7132](https://orcid.org/0000-0003-1845-7132)
