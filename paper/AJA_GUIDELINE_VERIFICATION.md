# AJA Submission Guideline Verification — STARS (Paper A)

Verified against the official *American Journal of Audiology* (AJA) / ASHA
Journals sources on **17 December 2026**. Quotes are from the official pages
listed under Sources; this document records what the current manuscript does
and what remains for the author to do in the submission portal.

## Sources (official)

1. AJA Author Instructions (PDF, ASHA Journals Academy):
   <https://academy.pubs.asha.org/wp-content/uploads/AJA_Author_Instructions.pdf>
2. ASHA Journals Academy — Writing and Formatting Your Manuscript:
   <https://academy.pubs.asha.org/asha-journals-author-resource-center/manuscript-preparation/writing-and-formatting-your-manuscript/>
3. ASHA Journals Academy — Open Access:
   <https://academy.pubs.asha.org/asha-journals-author-resource-center/manuscript-submission/open-access/>
4. ASHA Journals Academy — Anonymized Review Policies:
   <https://academy.pubs.asha.org/asha-journals-author-resource-center/what-to-expect-in-peer-review/blind-review-policies/>
5. ASHA Journals Academy — Submission Instructions:
   <https://academy.pubs.asha.org/asha-journals-author-resource-center/manuscript-submission/submission-instructions/>
6. ASHA Journals Academy Knowledge Base — Is there a fee for publishing Open Access?
   <https://academy.pubs.asha.org/qa-entry/is-there-a-fee-for-publishing-open-access-how-can-i-pay-it/>
7. ASHA Journals Academy — Editorial, Production, and Peer Review Policies:
   <https://academy.pubs.asha.org/policies/>
8. CDC/NCHS — NHANES Ethics Review Board Approval (protocol numbers):
   <https://www.cdc.gov/nchs/nhanes/about/erb.html>

## 1. Is publication free? (charges, page charges, colour fees)

- ASHA journals are **subscription-based** journals with an **optional** hybrid
  open-access route. The Open Access page states: "ASHA assesses an article
  processing charge (APC) of **$2,000** for the open access option. This fee must
  be paid upon acceptance for publication." The Knowledge Base confirms the same:
  "there is a one-time Article Processing Charge (APC) of $2,000 for open access."
  "Choosing the open access option has no bearing on the nature of the peer review."
- The subscription (non-OA) route is the default: the submission flow only asks
  "If you would like to publish your paper as open access, select 'yes'… You will
  be contacted about the open access fee by ASHA staff after your paper has been
  accepted." There is no submission fee in the AJA Author Instructions.
- **No page charges, excess-page charges, or colour/print fees are listed in the
  AJA Author Instructions or in the ASHA Open Access / Policies pages** (accessed
  17 Dec 2026). AJA is described as "an online-only, international, peer-reviewed
  scholarly journal", so there is no print-colour charge. (If OA is elected, APC
  waivers are considered case-by-case; green OA self-archiving has no APC.)
- **Conclusion:** the standard subscription route is **free to authors ($0)**.
  The only author payment described is the **optional $2,000 OA APC** (or
  discretionary paid services such as Paperpal's optional grammar report, which
  is not required). Because there are no page charges, there is **no paid/free
  page threshold**; the only length constraint is the 40-page guidance below.

## 2. Length: pages, abstract, keywords, tables/figures

| Item | Official AJA / ASHA rule (17 Dec 2026) | Current Paper A | Status |
|---|---|---|---|
| Research Article length | "Suggested maximum length: **40 pages including citations, tables, and figures** (supplemental materials not included)" | `main.pdf` **30 pages** (29 blinded, 4 supplement, 2 title page); main + title page = 32 pages, < 40 | ✅ compliant |
| Page-limit detail | "A guideline of **40 pages** (including title page, abstract, text, acknowledgments, references, appendixes, tables, and figures) is suggested as an upper limit… longer manuscripts… will be considered but authors should submit a cover letter providing a rationale" | 30 pages in `main.pdf`; cover letter states the 40-page guidance | ✅ compliant |
| Abstract length | "ASHA recommends that abstracts be **150–250 words**. The size limit… is set above 300 words" | 234 words including the structured headings (measured on `sections/abstract.tex`) | ✅ compliant |
| Abstract structure | Must be structured as **Purpose / Method / Results / Conclusions**; "no statistics other than effect sizes should be provided within the abstract" | Exactly Purpose / Method / Results / Conclusions; reports ORs with 95% CIs (effect sizes) and no p-values/tests | ✅ compliant |
| Keywords | No numeric keyword limit stated in the AJA Author Instructions (accessed 17 Dec 2026) | 6 keywords | ✅ no stated limit |
| Tables / figures | "There is not a prescribed limit on the number of tables or figures" | 3 main tables + 2 TikZ figures; Supplementary Tables S1–S3 | ✅ compliant |
| Formatting | Double-spaced; continuous line numbers; single spaces after periods; each table/figure on its own page; tables as editable Word/Excel; figures ≥300 DPI image files; manuscript as .doc/.docx | `main.pdf`: 12 pt, double-spaced, continuous line numbers, separate floats — ✅. **⚠️ author action at upload:** provide .doc/.docx manuscript, editable table files, and 300-DPI figure files (or confirm with aja@asha.org that PDF is accepted) | ⚠️ portal step |
| References | APA 7th edition; alphabetical, then chronological; journal names spelled out and italicised; page numbers; DOI | APA 7 reference list; 13 cited keys = 13 list entries (automated check) | ✅ compliant |
| Data Availability Statement | Required since January 1, 2022; must appear in the manuscript before References | Present in Declarations (before figures/references) | ✅ compliant |
| Ethics statement | Must state ethics approval (or not required), **name of the ethics committee/IRB, approval number/ID**, and that participants gave informed consent | Updated 17 Dec 2026: KNHANES V IRB Nos. 2010-02CON-21-C, 2011-02CON-06-C, 2012-01EXP-01-2C; NHANES NCHS ERB Protocol #2011-17 / #2018-01; consent stated | ✅ compliant |
| Reporting guideline | ASHA **encourages** (does not require) submitting completed EQUATOR checklists | Completed STROBE checklist (`checklists/STROBE_checklist.md`) provided as Supplementary Material | ✅ compliant |
| AI disclosure | Must declare text based on generative AI; AI cannot be an author; AI-generated images/video prohibited | AI-Use Disclosure present; no AI images/video | ✅ compliant |

## 3. Review model (masked review)

- **Default:** "ASHA journals use **single-anonymized review**, which means that
  the reviewer knows the author's name, but the authors do not know the
  reviewers' identities."
- **Double-anonymized review:** "Authors may request a double-anonymized review…
  Requests must be made at the time of submission and the author is responsible
  for removal of identifying information from the manuscript. To participate…
  contact the appropriate journal (**aja@asha.org**) before beginning the online
  submission process." Steps listed there: no author names/affiliations,
  acknowledgments, footnotes, identifying running headers/footers, or
  funding references; check figures; minimise self-citation; do not include
  unpublished references; remove identifying information from file names and
  **file metadata**.
- **Current Paper A:** a blinded build (`main_blinded.pdf`) and a standalone
  non-anonymized `title_page.pdf` are prepared in case double-anonymized review
  is requested. Automated checks on `main_blinded.pdf` found **0** occurrences
  of author/institution/repository identifiers (Geunsik, leemgs, skku,
  Sungkyunkwan, github, ORCID, SAFE-EAR, Ajou, stars-audiology) and the PDF
  metadata author field is empty. The companion-study name is suppressed in the
  blinded build.
- **Correction to prior notes:** the earlier README/checklist described AJA as
  using masked (double-anonymized) peer review by default. That is not correct;
  ASHA's default is single-anonymized, with double-anonymized only on request.
  The README and SUBMISSION_CHECKLIST have been corrected.

## 4. Reviewer-perspective weaknesses found and addressed (17 Dec 2026)

| # | Issue found | Fix applied |
|---|---|---|
| 1 | STROBE checklist was still the protocol-stage version ("pre-analysis protocol", "[Planned: KNHANES]", references to sections that no longer exist) | Rewritten for the completed study with honest partial marks (13, 14, 16a, 16c) and current section names |
| 2 | README/checklist wrongly said AJA uses double-anonymized review by default | Corrected: single-anonymized by default; double-anonymized on request via aja@asha.org |
| 3 | Ethics statement lacked IRB names, approval numbers, and consent (ASHA requires these) | KNHANES V IRB numbers and NHANES NCHS ERB protocol numbers added in Methods §Ethics and Declarations; consent stated |
| 4 | Analytic N range "9,142–9,532" contradicted Table 2 (N=8,217 / 8,510 / 8,781) | Corrected to 8,217–9,532 across all models; primary models 9,504 (tinnitus) and 9,176 (hearing loss); non-missing outcome counts added |
| 5 | Methods claimed the KNHANES hearing examination was "fielded only in 2008–2012 and discontinued thereafter", making 2010–2012 "the most recent" pairing with perceived stress. Published KNHANES studies show pure-tone audiometry through 2013 | Inaccurate claim removed; KNHANES V (2010–2012) is described as the prespecified fixed window, with a data-vintage limitation added to the Discussion (limitation 11) |
| 6 | Methods listed thresholds at 8 kHz; KNHANES audiometry covers 0.5–6 kHz (0.5, 1, 2, 3, 4, 6 kHz) | Corrected to the 0.5–6 kHz frequencies available in the KNHANES files |
| 7 | Figure 1 labelled Stage 2 "NHANES external validation", contradicting the text ("NHANES provides directional consistency, not external validation") | Relabelled "NHANES supporting analysis (validation target)"; caption states the validation and Stage 3 components are prospective |
| 8 | Figure 2 confounder box included education and occupation under "minimal sufficient set" and included sleep (not available in KNHANES V) | Minimal sufficient set box now shows age, sex, occupational noise only; sleep removed; caption explains extended covariates |
| 9 | Public Dataset Selection called NHANES the "External-Validation Dataset" | Renamed "Supporting Dataset and Future External-Validation Target: NHANES"; text aligned with the Results |
| 10 | Supplementary Table S2 listed NHANES perceived-stress availability as "Yes"; Table S3 cited PHQ-9 as the KNHANES depression source and "stress-related item" in NHANES | S2: NHANES perceived stress = "No (PHQ-9 proxy)". S3: KNHANES depression = BP5 (2-week item); NHANES = PHQ-9; perceived stress unavailable in NHANES; noise row corrected |
| 11 | Key operational definitions were missing from the Methods (stress item and cut-point; tinnitus/bothersome wording; PTA derivation; tympanometry criterion; depressed mood; occupational noise) | Added to Methods §Exposure and §Outcomes from the verified codebook mapping |
| 12 | NHANES analytic domain N and prevalence N were not reported | Analytic domain n=8,370 added to Results; prevalence N row added to Table 3 (5,354 tinnitus; 4,808 hearing loss; PHQ-9 N=7,293 in note) |
| 13 | Missing limitations: fixed 2010–2012 window; no unadjusted (crude) estimates (STROBE 16a); no descriptive characteristics table (STROBE 14) | Limitations 11–12 added to the Discussion; checklist records the partial items honestly |
| 14 | Manuscript section order did not follow AJA's suggested Introduction → Method → Results → Discussion | Related Work nested as a subsection of Introduction; Data Sources and Selection nested in Method |
| 15 | Title-block counts stale (~4,700 body words; ~240 abstract) | Updated to ~4,850 body words (Introduction–Conclusion) and 234 abstract words |
| 16 | Title block / checklist said "5 main tables"? No — 3 main + 3 supplementary verified. Citation ↔ reference match re-audited: 13 ↔ 13 | Verified; no orphan citations |
| 17 | Title-page/abstract statement of page count in cover letter ("28 pages") | Updated to the rebuilt 30-page count (still within the 40-page guideline) |

## 5. What still needs the author (portal steps, not automatable here)

1. Decide single-anonymized (default) vs double-anonymized review; if the
   latter, email aja@asha.org before submitting and upload `main_blinded.pdf` +
   `title_page.pdf`.
2. Convert the manuscript to .doc/.docx, tables to editable Word/Excel, and
   export the two TikZ figures as ≥300 DPI image files (or confirm with the
   Editorial Administrator that PDF is accepted).
3. Enter the ORCID, conflict-of-interest/financial disclosure, funding, and
   AI-use fields in Editorial Manager.
4. Confirm the article category (Research Article) in the cover letter (already
   asks the editor for guidance).
5. Do not select the open-access option unless the $2,000 APC is intended; the
   subscription route carries no author charge.
