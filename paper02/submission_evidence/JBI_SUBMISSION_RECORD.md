# JBI submission record — SAFE-EAR (Paper B)

**Submitted and confirmed: 2026-12-22 07:54–07:55 KST.**

| Item | Value |
|---|---|
| Journal | *Journal of Biomedical Informatics* (JBI, Elsevier; ISSN 1532-0464) |
| Portal | https://www.editorialmanager.com/jbi/ |
| Manuscript number | **JBI-26-4966** |
| Tracking ID before approval | JBI-S-26-07330 (docID 59777; msid `{4D0A2410-1487-4000-806A-131AE8BDA165}`) |
| Article type | Original Research (the Editorial Manager entry for a JBI research paper) |
| Title | A Deterministic Referral-Safety Contract for Medical-LLM Extraction of Time-Critical Otologic Symptoms: An Open Benchmark Evaluation |
| Corresponding / submitting author | Geunsik Lim, Ph.D. — `leemgs@g.skku.edu` — ORCID 0000-0003-1845-7132 (ORCID authenticated by owner) |
| Affiliation | College of Information and Communication Engineering, Sungkyunkwan University, 2066 Seobu-ro, Jangan-gu, Suwon, Gyeonggi-do 16419, Republic of Korea (EM: Sungkyunkwan University - Suwon Campus) |
| EM account | Username `leemgs@gmail.com`; verified emails on account: `leemgs@gmail.com`; `leemgs@g.skku.edu` (leemgs@g.skku.edu verified by one-time code on 2026-12-22 07:26 KST) |
| Status | **Submitted to Journal** — "Submissions Being Processed for Author: 1" |
| Initial Date Submitted | Dec 21, 2026 (Editorial Manager date; = 2026-12-22 07:54 KST) |
| Publication route | **Subscription** (₩0). Elsevier Publishing Options order summary: "Subscription publication in Journal of Biomedical Informatics — Nothing to pay". Open Access (APC USD 3,550) NOT selected. |
| Confirmation e-mail | Subject `JBI-26-4966 - Confirming your submission to Journal of Biomedical Informatics`, 2026-12-22 07:55 KST, from `JBI <em@editorialmanager.com>`, to `leemgs@g.skku.edu` (id `1a29ad13b86a6ec4`) and `leemgs@gmail.com` (id `1a29ad12fd15ad71`). |

## Files attached (9)

| Order | Item type | File | Description |
|---|---|---|---|
| 1 | Cover letter | `cover_letter_JBI.pdf` | Rebuilt cover letter; no mention of any prior journal decision |
| 2 | Response to reviewers | `response_to_reviewers_JBI.pdf` | Response to the previous editorial decision (no reviewer comments were received) |
| 3 | Statement of Significance | `statement_of_significance_JBI.pdf` | Standalone Statement of Significance (required item in JBI EM) |
| 4 | Graphical abstract | `graphical_abstract.pdf` | Vector PDF (1600×900 PNG also available) |
| 5 | Manuscript | `manuscript_JBI.pdf` | 25-page JBI manuscript (single anonymized; author details visible) |
| 6 | Declaration of competing interests | `declaration_of_competing_interest.docx` | Elsevier-format declaration, editable Word |
| 7 | Supplementary material | `supplement_JBI.pdf` | Online-only supplement, Tables S1–S8 |
| 8 | Supplementary material | `TRIPOD-AI_checklist.pdf` | TRIPOD+AI checklist (PDF) |
| 9 | Supplementary material | `TRIPOD-LLM_checklist.pdf` | TRIPOD-LLM checklist (PDF) |

The LaTeX source zip (`SAFE-EAR_JBI_LaTeX_source.zip`) was not uploaded at initial submission: the
Attach Files instructions state that source files are requested at revision. The editable sources are
held in the package and in `leemgs/stars-audiology`.

## Submission questionnaire answers

- Funding/acknowledgements confirmation: confirmed (no funding agencies; funding statement is in the manuscript).
- "Has this paper been previously rejected by JBI or another journal?": **Yes** — "Journal of the American Medical Informatics Association (JAMIA), amiajnl-2026-021972; declined without external review (no reviewer comments), 2026-12-21. Substantially revised and re-targeted to JBI." A response-to-reviewers file was uploaded as requested by the question.
- Aims and Scope confirmations: confirmed / acknowledged.
- Helsinki declaration: Yes (computational study; no human-subjects data).
- Statement of Significance (≤150 words) at end of Introduction: Yes.
- Word count: 5,534 words (Introduction through Conclusion; excluding structured abstract, keywords, references, figures, tables, captions, and declarations). Limit 6,000.
- Figures + tables: 7 (6 tables + 1 figure). Limit 8.
- Structured abstract: 272 words (Objective, Methods, Results, Conclusion). Limit 300.
- Preprint posting (SSRN First Look): No.
- Imaging-paper scope question: Yes (read the statement).
- Data availability: Other — "All data are author-curated or synthetic (no patient data). Benchmark, rules, contract engine, extractors, harness, tests and archived results are open at https://github.com/leemgs/stars-audiology." (197 characters; published verbatim).
- Suggested / opposed reviewers: none.
- Funding Information: "Funding information is not available" (no external funding).
- Author contributor roles (CRediT): Conceptualization; Formal analysis; Methodology; Software; Visualization; Writing – original draft; Writing – review & editing.

## Pre-submission JBI guideline check (2026-12-22)

Official Guide for Authors (ScienceDirect, https://www.sciencedirect.com/journal/journal-of-biomedical-informatics/publish/guide-for-authors) checked against the package:

- Covered journal article types: Original Research / research paper; statements required are the competing-interest declaration and a generative-AI declaration.
- **Corrections applied before submission**
  - Cover letter: removed the sentence about a prior decline by another informatics journal; companion-study separation retained; "methodology journal" framing added; recompiled (1 page, 0 overfull).
  - Keywords: `Referral and Consultation` → `Referral` (JBI: avoid keywords using "and" or "of"). 6 keywords total.
  - Cross-reference: replaced hardcoded "Section 5.2" with `\ref{sec:generalizability}` (resolves to Section 5.1).
  - Ethics declaration: added that IRB approval and informed consent were not required (no human-subjects data).
  - Declaration of Competing Interest: replaced "None declared" with the Elsevier-standard statement in the manuscript and title page.
  - Title page: added CRediT author contributions and the standard funding sentence; kept acknowledgements out of the title page (JBI: no acknowledgements on title page).
  - Word/abstract counts recomputed from the compiled text: main text **5,534 words**, structured abstract **272 words** (earlier numbers 4,277/265 were incorrect; both still well within the 6,000/300 limits).
  - Statement of Significance table: widened the label column (0.21/0.73\textwidth) with ragged-right so headings and text no longer hyphenate awkwardly; standalone `statement_of_significance.pdf` generated for the EM required item.
  - Graphical abstract: fixed two text-overflow defects (urgent-referral box text wrapped; guarantees panel text lifted off the border); regenerated PNG 1600×900 + vector PDF.
  - checklists: converted TRIPOD+AI and TRIPOD-LLM to PDF (reportlab), retaining honest partial/n.a. marks.
  - Created `declaration_of_competing_interest.docx`, `response_to_reviewers_JBI.pdf`.
  - Cleaned the uploaded LaTeX source zip: includes only manuscript sources, tables, checklists, figures and archived JSON; internal analysis documents are not included.
  - Build: `main.pdf` 25 pp, `main_blinded.pdf` 25 pp, `supplement.pdf` 8 pp, cover letter 1 p, title page 1 p, statement of significance 1 p, response 1 p; all logs overfull 0, unresolved 0.
- Final built submission PDF (34 pp, downloaded from EM): `JBI-26-4966_submission_proof.pdf`. Pages: 1 metadata+abstract, 2 cover letter, 3 response, 4 statement of significance, 5 graphical abstract, 6–30 manuscript (25 pp), 31 declaration of competing interest, 32–34 supplementary-file cover pages (supplement, TRIPOD+AI, TRIPOD-LLM).
- Screenshots: `jbi-submit-confirm.png` (Author's Decision: "Thank you for approving ..."), `jbi-submitted-list.png` (Submissions Being Processed: JBI-26-4966, Submitted to Journal).

## Notes

- The EM text for the article type is "Original Research"; the cover letter and title page call this a "Research Paper" (the JBI Guide's wording). This naming mismatch does not affect the submission record.
- The confirmation e-mail shows `%ARTICLE TYPE%` in the template (an Editorial Manager template placeholder), not an error in the submission.
- We answered the previous-rejection question truthfully (Yes) and supplied the response document. The cover letter itself contains no prior-decision content, per the user's instruction.
