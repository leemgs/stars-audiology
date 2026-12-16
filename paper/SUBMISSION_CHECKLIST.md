# AJA Submission Readiness Checklist — STARS (v0.9, verified 2026-12-17)

Cross-checked against the *American Journal of Audiology* (AJA) / ASHA Journals
author requirements on 17 December 2026. AJA is an ASHA journal: submissions go
through Editorial Manager, use **APA 7th-edition** style, and ASHA journals use
**single-anonymized review by default**; **double-anonymized review is available
on request at submission** (contact aja@asha.org before submitting).
Full source quotes and URLs are in `AJA_GUIDELINE_VERIFICATION.md`.

> **Verify again before submitting.** ASHA updates its author instructions
> periodically. Items marked ⚠️ need an action in the submission portal.
> Status: ✅ present/compliant · ⚠️ attention needed · ❌ missing.

---

## 0. Article type

The manuscript is framed as a **Research Article (survey-weighted public-data
analysis) with a planned primary contrast (not externally registered)**, leading
with the primary KNHANES symptom-versus-threshold finding; the cross-national
validation and AI/safety components are a **prospective companion** (design
only, no results). The cover letter asks the editor for guidance on category.
AJA's Research Article suggested maximum is **40 manuscript pages including
citations, tables, and figures** (supplemental materials excluded).

---

## 1. Manuscript structure & formatting

| Item | Status | Notes |
|------|--------|-------|
| Structure follows AJA's suggested order (Title page, Abstract, Introduction, Method, Results, Discussion, Acknowledgments, Data Availability, References, Tables/Figures) | ✅ | Introduction now contains the nested *Related Work and Prior Evidence* subsection; Method contains the nested *Data Sources and Selection* subsection. |
| Title page with full title, running head, all authors + affiliations | ✅ | `title_page.tex` (standalone, non-anonymized); running head "Perceived Stress, Tinnitus, and Audiometric Thresholds". |
| **Masked manuscript (only if double-anonymized review is requested)** | ✅ | `main_blinded.pdf` is built with `\ifblind`: author block, CRediT/corresponding-author details, repository URLs, and the companion-study name are suppressed; PDF metadata author field is empty; identifier scan = 0 hits. ASHA's default is single-anonymized. |
| Double-spaced, 12 pt | ✅ | `\doublespacing`, `12pt` class option. |
| Continuous line numbers | ✅ | `lineno` package active. |
| Page numbers | ✅ | `fancyhdr` centred footer. |
| Title-page article-type / word-count block | ✅ | Abstract 234 words; body ~4,850 words (Introduction–Conclusion); 3 main tables + 2 figures; supplement 3 tables. |
| Length within AJA guideline | ✅ | `main.pdf` **30 pages** (29 blinded; 4 supplement; 2 title page) — within the suggested 40-page maximum. |
| ⚠️ Manuscript file format | ⚠️ | ASHA asks for a standard document format (.doc/.docx), tables as editable Word/Excel, figures as ≥300 DPI JPEG/TIFF/PNG. Our LaTeX PDF is the review copy; convert to .docx/.xlsx + figure image files at upload (or confirm with aja@asha.org). |

## 2. Abstract & keywords

| Item | Status | Notes |
|------|--------|-------|
| Structured abstract | ✅ | Purpose / Method / Results / Conclusions headings present (ASHA-required structure). |
| Abstract word limit | ✅ | 234 words including headings — within ASHA's recommended 150–250 words (submission limit is set above 300). |
| Statistics in abstract | ✅ | Effect sizes (ORs with 95% CIs) only; no other test statistics. |
| Keywords | ✅ | Six focused keywords; AJA Author Instructions state no numeric keyword limit (accessed 17 Dec 2026). |

## 3. References (APA 7th edition)

| Item | Status | Notes |
|------|--------|-------|
| **APA 7 reference style** | ✅ | Alphabetical, `&`, italic journal + volume, issue in parentheses, en-dash page ranges, DOIs as https links. |
| In-text citations resolve | ✅ | 13 `\citep`/`\citet` keys ↔ 13 `\bibitem` entries; no orphan citations, no uncited entries (automated check 17 Dec 2026). |
| Complete bibliographic data (vol/issue/pages/DOI) | ✅ | See `REVIEW_NOTES.md §1`. |
| Manual vs BibTeX source | ✅ | `sections/references_manual.tex` is the rendered list; `references.bib` mirrors the same 13 entries. |

## 4. Tables & figures

| Item | Status | Notes |
|------|--------|-------|
| All tables cited in text, in order | ✅ | 3 main tables — `tab:results_knhanes` (Table 1), `tab:results_knhanes_extended` (Table 2), `tab:results` (Table 3); 3 supplementary tables (S1–S3). |
| All figures cited in text | ✅ | 2 TikZ figures — `fig:framework` (Figure 1) and `fig:dag` (Figure 2). |
| Table titles / figure captions self-contained | ✅ | Captions define abbreviations and the "not causal" caveat. |
| Figures legible / vector | ✅ | Both figures are TikZ (vector). |

## 5. Required disclosures & statements

| Item | Status | Notes |
|------|--------|-------|
| **Disclosure of Financial & Nonfinancial Relationships** | ✅ | Conflicts + funding declared. ⚠️ ASHA has specific disclosure fields in Editorial Manager — enter them there too. |
| Author contributions (CRediT) | ✅ | Present in Declarations (suppressed in blinded build). |
| **Ethics / IRB statement** (name/ID + consent) | ✅ | KNHANES V: IRB of the Korea Centers for Disease Control and Prevention, Nos. 2010-02CON-21-C, 2011-02CON-06-C, 2012-01EXP-01-2C; NHANES: NCHS Ethics Review Board Protocol #2011-17 (2011–2012, 2015–2016) and #2018-01 (from 26 Oct 2017; continuing #2011-17); consent stated. |
| Acknowledgments | ✅ | Added before Data Availability. |
| Data availability statement (required, before References) | ✅ | KNHANES (KDCA), NHANES (CDC), code repository. |
| Code availability | ✅ | GitHub repository stated (suppressed in blinded build). |
| **AI-use disclosure** | ✅ | Generative-AI drafting disclosed; no AI images/video; AI not an author. |
| Reporting-guideline checklist (STROBE) | ✅ | `checklists/STROBE_checklist.md` rewritten 17 Dec 2026 for the completed study and uploaded as Supplementary Material. ASHA encourages (does not require) checklists. |
| ORCID for each author | ✅ | Sole-author ORCID 0000-0003-1845-7132 in the cover letter and title page; enter in portal metadata. |

## 6. Cover letter

| Item | Status | Notes |
|------|--------|-------|
| Cover letter present | ✅ | `cover_letter.md` — asks the editor for article-category guidance. |
| Bracketed placeholders filled | ✅ | Date and ORCID filled; generic "Dear Editor" salutation. |
| Originality / not-under-review statement | ✅ | Included. |
| Length statement | ✅ | Updated to 30 pages (within AJA's suggested 40-page guideline); abstract 234 words (<250). |

## 7. Publication charges (verified 17 Dec 2026)

| Item | Finding | Source |
|------|---------|--------|
| Subscription (non-OA) route | **$0 to authors** — no submission fee, no page charges, no excess-page charge, and no colour/print fee are listed in the AJA Author Instructions (journal is online-only) | `AJA_GUIDELINE_VERIFICATION.md` §1 |
| Optional open-access route | **$2,000 APC**, paid only on acceptance if OA is selected; APC waivers considered case-by-case; green OA has no APC | ASHA Open Access page / Knowledge Base |
| Page threshold | None (no page charges); only the suggested 40-page maximum applies | AJA Author Instructions |

## 8. Consistency (see `REVIEW_NOTES.md` and `AJA_GUIDELINE_VERIFICATION.md` §4)

| Item | Status | Notes |
|------|--------|-------|
| KNHANES abstract = results = tables = JSON | ✅ | All prevalence/OR/CI values match `code/outputs/knhanes_results.json`. |
| NHANES results in text = table = JSON | ✅ | Match `code/outputs/nhanes_results.json`; analytic domain n=8,370 and prevalence N added. |
| Analytic N range consistent | ✅ | Corrected to 8,217–9,532 across all reported models; primary models 9,504 (tinnitus) / 9,176 (hearing loss). |
| KNHANES / NHANES cycle windows consistent | ✅ | KNHANES V (2010–2012); NHANES 2011–2012, 2015–2016, 2017–2018. |
| Perceived-stress / PHQ-9 roles consistent | ✅ | Table S2 corrected: NHANES perceived stress = No (PHQ-9 proxy). |
| Figure 1/2 consistent with text (NHANES supporting, not validation; minimal sufficient set) | ✅ | Figure 1 Stage 2 relabelled "supporting analysis (validation target)"; Figure 2 shows age, sex, occupational noise as the minimal sufficient set. |

---

## Pre-submission action list (ordered)

1. Decide single-anonymized (default) vs double-anonymized review; if the
   latter, email aja@asha.org before submitting and upload `main_blinded.pdf` +
   `title_page.pdf`.
2. Convert the manuscript to .doc/.docx, tables to editable Word/Excel, and
   export the two TikZ figures as ≥300 DPI image files (or confirm with
   aja@asha.org that PDF is accepted).
3. Enter ORCID, financial/nonfinancial disclosures, funding, and AI-use fields
   in Editorial Manager.
4. Do not select the open-access option unless the $2,000 APC is intended; the
   subscription route is free.
5. Upload `checklists/STROBE_checklist.md` and `supplement.pdf` as
   Supplementary Material files with 1–2 sentence descriptions.
6. Re-run `./build_all.sh` after any text change and confirm zero overfull
   boxes, undefined references, and identifier leaks.
