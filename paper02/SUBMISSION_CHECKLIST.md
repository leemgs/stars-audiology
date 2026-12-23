# SAFE-EAR submission-readiness checklist — Journal of Biomedical Informatics (JBI)

> **Archived record (2026-12-22 JBI submission `JBI-26-4966`).** JBI declined the
> manuscript on 2026-12-23 (desk reject, no external review); the manuscript was
> transferred to BSPC (`BSPC-S-26-28109`). The current checklist is
> `BSPC_SUBMISSION_CHECKLIST.md`.

Target article category: **Research Paper** (original research), *Journal of
Biomedical Informatics* (Elsevier; AMIA-endorsed methodology journal).

Official Guide for Authors verified on **2026-12-22**:
<https://www.sciencedirect.com/journal/journal-of-biomedical-informatics/publish/guide-for-authors>
(spelling and requirements can change; reopen the guide in the portal before upload).
Fees cross-checked against the official Elsevier APC price list (prices as of
2026-12-02): <https://legacyfileshare.elsevier.com/els_com_pricing/article-publishing-charge.xlsx>.

## JBI requirements (verified 2026-12-22)

| Requirement | JBI rule | This manuscript |
|---|---|---|
| Article type | Research Paper (original research); methodological novelty with general applicability and comparison with current approaches | original research method + benchmark; comparison of three extractors |
| Main-text length | ≤6,000 words (Introduction, Related Work, Methods, Results, Discussion, Conclusion) | 5,534 words (Introduction–Conclusion; excludes abstract, references, tables, figures, captions, declarations) |
| Structured abstract | ≤300 words: Objective, Methods, Results, Conclusion | 272 words, same four headings |
| Keywords | 1–7 keywords; avoid multi-word keywords using "and" or "of" | 6 keywords (Natural Language Processing; Large Language Models; Patient Safety; Referral; Otolaryngology; Clinical Decision Support) |
| Statement of Significance | at end of Introduction: table with Problem or Issue; What is Already Known; What this Paper Adds; Who would benefit; ≤150 words | included as Table 1 (≤150 words) |
| Displays | total figures + tables ≤8 | 1 figure + 6 tables = 7 |
| Graphical abstract | required at submission; ≥1328 px wide, longest side horizontal, readable at 13 cm; separate file; preferred formats TIFF, EPS, PDF or MS Office | `graphical_abstract.pdf` (vector, preferred upload) and `graphical_abstract.png` (1600×900) |
| Cover letter | separate file; short (<1 page); aim/findings; fit to aims & scope; novelty/implications; no funding/declarations/suggested reviewers | `cover_letter.md` / `cover_letter.pdf` — no mention of any prior journal decision (general non-duplicate statement only) |
| Declaration of Competing Interest | required; Elsevier declarations tool (.docx) at submission | statement in manuscript and title page ("The author declares that he has no known competing financial interests..."); standalone `declaration_of_competing_interest.docx` prepared; complete the portal declaration |
| Title page | title; author names; affiliations (institution, city, country, full postal address); corresponding author e-mail; ORCID if available | included on p.1 and as standalone `title_page.pdf` |
| Structure | Introduction, Related Work, Methods, Results, Discussion, Conclusion; Conclusion states applicability | matches; applicability sentence at end of Conclusion |
| References | no strict style at submission; consistent; numbered in square brackets in order; DOI where available | 29 references, numbered in order of first citation, with DOIs/URLs |
| File format | editable .doc/.docx or .tex (LaTeX source + PDF); LaTeX template encouraged; single-column or LaTeX double-column permitted | LaTeX source + PDF |
| Review model | single anonymized review | submission build is `main.pdf` (author visible); `main_blinded.pdf` exists only if a masked copy is later requested |
| Research data | Option C: deposit in repository (GitHub is on JBI's accepted list), provide link, or explain | GitHub repository + archived result JSONs; Data Availability Statement |
| Generative AI | declare at submission in a new section at the end before reference list (Elsevier format) | dedicated section before references + Methods disclosure |
| Reporting guidelines | appropriate EQUATOR guideline (TRIPOD+AI / TRIPOD-LLM) | completed TRIPOD+AI and TRIPOD-LLM checklists supplied |
| Charges | **Subscription route: no APC**; Open Access is optional (Elsevier APC list 2026-12-02: USD 3,550 / EUR 3,240 / GBP 2,840 / JPY 462,320 excl. taxes). Guide lists no page or colour charges; colour figures appear free online. | plan: select the **subscription route** at acceptance (do not select open access) — ₩0 publication fee |

## Files (paper02/)

- [x] `main.pdf` — submission build (25 pp, 0 overfull boxes, 0 unresolved references).
- [x] `main.tex` — JBI-format manuscript (Introduction / Related Work / Methods / Results / Discussion / Conclusion; Statement of Significance; 29 refs with DOIs).
- [x] `supplement.pdf` — online-only supplement, Tables S1–S8 (8 pp, 0 overfull).
- [x] `supplement.tex` — supplement source.
- [x] `main_blinded.pdf` — optional masked build (25 pp), identifier scan clean (kept only if requested).
- [x] `cover_letter.md` — dated 2026-12-22; JBI cover letter (fit, novelty, companion-study separation, subscription route; no mention of any prior journal decision).
- [x] `title_page.pdf` — standalone title page (funding, ethics, CRediT, competing-interest statement; no acknowledgements on title page per JBI guide).
- [x] `graphical_abstract.png` / `graphical_abstract.pdf` — required graphical abstract (1600×900 px; text inside boxes, no overflow).
- [x] `highlights.txt` — optional 5 bullets, each ≤85 characters.
- [x] `checklists/TRIPOD-AI_checklist.md` / `.pdf` — TRIPOD+AI item-by-item checklist.
- [x] `checklists/TRIPOD-LLM_checklist.md` / `.pdf` — TRIPOD-LLM item-by-item checklist (honest partial/n-a marks).
- [x] `declaration_of_competing_interest.docx` — standalone Declaration of Competing Interest (Elsevier format, no signature required).
- [x] `statement_of_significance.tex` / `statement_of_significance.pdf` — standalone Statement of Significance (required EM item).
- [x] `response_to_prior_review.tex` — response document for the previous editorial decision (no reviewer comments were received).
- [x] `outputs/supplementary_analysis.json` — exact CIs, paired test, ablations, failure modes, bootstrap, prevalence arithmetic, contract verification.
- [x] `tables/` — auto-generated tables: main Tables 2–6; Supplementary Tables S1–S8.
- [x] `JOURNAL_SELECTION.md` — verified comparison of zero-fee SCIE medical informatics candidates with official URLs.

## Submission portal — completed 2026-12-22 (Manuscript JBI-26-4966)

- [x] Created the JBI Editorial Manager registration via Elsevier Identity with **leemgs@g.skku.edu** verified on the account (username `leemgs@gmail.com`) and ORCID 0000-0003-1845-7132 linked ("ORCID authenticated by owner").
- [x] Uploaded `declaration_of_competing_interest.docx` as item type **Declaration of competing interests**.
- [x] Selected article type **Original Research** (the EM entry for a JBI research paper) and the **subscription** publishing option in Elsevier Publishing Options — order summary "Subscription publication in Journal of Biomedical Informatics — Nothing to pay" (₩0); Open Access not selected.
- [x] Converted TRIPOD+AI and TRIPOD-LLM checklists to PDF and uploaded as **Supplementary material**, with `supplement_JBI.pdf`.
- [x] Uploaded `statement_of_significance_JBI.pdf` (required EM item), `graphical_abstract.pdf`, `cover_letter_JBI.pdf`, and `response_to_reviewers_JBI.pdf` (the portal asks for a response file because the previous-rejection question was answered Yes: JAMIA, amiajnl-2026-021972, declined without external review).
- [x] Approved the built submission PDF (34 pp proof) — confirmation e-mail `JBI-26-4966 - Confirming your submission to Journal of Biomedical Informatics` (2026-12-22 07:55 KST), status **Submitted to Journal**. See `submission_evidence/JBI_SUBMISSION_RECORD.md`.
- [ ] Optional: deposit the repository snapshot on Zenodo/Figshare and add the DOI + commit hash to the Data Availability Statement; JBI encourages data citation.
- [ ] At revision, upload the LaTeX source files when requested (`SAFE-EAR_JBI_LaTeX_source.zip` is ready).

## Scientific claim audit

- [x] The manuscript calls the cases author-curated rather than clinical notes.
- [x] It states that labels, cases, rules, and v2 share authorship.
- [x] It treats structured 100% as implementation consistency, not clinical validation.
- [x] It treats v2 as an in-sample tuned reference, not model superiority.
- [x] It reports numerators, denominators, Wilson and exact Clopper–Pearson intervals.
- [x] It does not extrapolate 4/18 MedGemma misses to clinical prevalence.
- [x] It distinguishes a software override invariant from end-to-end safety.
- [x] It labels clinician verification and monitoring as future requirements, not evaluated workflow components.
- [x] It discloses that v2's document-level historical suppression and v1's negation window fail on mixed-concern notes (probe, Table S4).
- [x] It discloses that the archived MedGemma run lacks case-level predictions (no paired MedGemma test; missed-feature counts derived from stored recall/support).
- [x] It labels all ablation variants and the clause-scoped probe as post hoc, in-sample diagnostics.
- [x] It labels the prevalence arithmetic as illustrative arithmetic, not a prevalence estimate.

## Material acceptance risks that require new work

These cannot be repaired by prose and are disclosed rather than hidden:

1. No independently adjudicated clinical notes or external validation cohort.
2. No independent clinician review of benchmark labels or rule appropriateness.
3. One author, one medical-LLM checkpoint, one zero-shot prompt, and 18 urgent free-text cases.
4. No prevalence-weighted alert burden, human-factors evaluation, fairness/equity assessment, clinical outcome, or time-to-referral analysis.
5. No case-level MedGemma prediction artifact: the archived run stores aggregate per-feature and end-to-end results only.
6. No healthcare-professional involvement in the evaluation; JBI's Guide says this is expected, and the manuscript's clinical-translation roadmap (Phase 1–3) is prospective only.

The highest-value revision after submission is a locked pilot on consecutively
sampled, deidentified notes with two clinical annotators and adjudication.
Adding more synthetic tuning is not a substitute.
