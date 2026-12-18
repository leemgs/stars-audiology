# SAFE-EAR submission-readiness checklist

Target article category: **Research and Applications**, *Journal of the American
Medical Informatics Association* (JAMIA, Oxford University Press / AMIA).

Verified against the live Instructions to Authors on **2026-12-17**
(https://academic.oup.com/jamia/pages/General_Instructions). Reopen that page in
the submission portal before upload; requirements change.

## JAMIA requirements for Research and Applications (verified)

| Requirement | JAMIA rule | This manuscript |
|---|---|---|
| Main-text length | up to 4,000 words, excluding Acknowledgments and References | 3,493 words (Background through Conclusion; excludes title page, abstract, keywords, references, tables, figures, declarations) |
| Structured abstract | up to 250 words; headings Objective, Materials and Methods, Results, Discussion, Conclusion | 174 words, same headings |
| Background section | main text must also contain a "Background and Significance" section | present as §1 |
| Tables | up to 4 | 4 (Tables 1-4); S1-S4 are online-only supplementary |
| Figures | up to 6 | 1 (Figure 1) |
| References | unlimited; numbered in order of first citation; 3 authors then "et al."; journal abbreviation italic per Medline; no stop after abbreviation or year; abbreviated page ranges | 14 references, ICMJE/Vancouver numbering, restyled to the JAMIA example format |
| Formatting | all submissions double-spaced | `\doublespacing`, 11 pt, 1-inch margins |
| File format | Word document; a compiled PDF is accepted if the source is LaTeX | LaTeX source + PDF |
| Title page | title; corresponding author's full name, postal address, e-mail and telephone; department, institution, city, country and degree of every author; up to five keywords (MeSH recommended); word count excluding title page, abstract, references, figures and tables | present on page 1; all four fields completed: Ph.D.; College of Information and Communication Engineering; 2066 Seobu-ro, Jangan-gu, Suwon 16419, Republic of Korea; +82-10-3071-5450 |
| Keywords | up to five, MeSH recommended | five MeSH terms |
| Figures | alt text supplied under each figure caption, preceded by "Alt text:" | supplied for Figure 1 |
| Data availability | a Data Availability Statement is required; Dryad deposit is free | present as "Data Availability Statement" |
| AI use | disclose in the cover letter *and* in Methods or Acknowledgements, with exact tool name/version, how it was used, and the author's role in directing, reviewing and verifying output (editorial request, 2026-12-18) | disclosed in all three: ScholarOne metadata, cover letter, and the Acknowledgements section of `main.tex` (Claude Code, Anthropic; Claude Sonnet 5.5 model) |
| Cover letter | must flag related papers by the same authors, published or under consideration, and previous reviews | companion STARS manuscript flagged as a separate submission for another journal |
| Charges | optional open access only: "If you do not select the open access option, your paper will be published with standard subscription-based access and you will not be charged." No page or colour charge is listed on the instructions page. | standard subscription route intended; no charge expected. The licence step after acceptance is where any charge would surface. |
| Anonymous review | the instructions state no masked-submission requirement | `main.pdf` is the submission build; `main_blinded.pdf` is kept only in case a venue or editor asks for anonymity (verified to contain no author, affiliation, ORCID, repository or companion-study identifiers) |

## Files

- [x] `paper02/main.pdf` - submission build (16 pp), 0 overfull boxes, 0 unresolved references.
- [x] `paper02/supplement.pdf` - online-only supplement, Tables S1-S4 (4 pp).
- [x] `paper02/main_blinded.pdf` - masked build (16 pp), identifier scan clean.
- [x] `paper02/cover_letter.md` - dated 2026-12-18; resubmission of `amiajnl-2026-021972` after return for author attention; discloses related manuscript, full AI-use statement, and the standard-licence intent.
- [x] `paper02/checklists/TRIPOD-AI_checklist.md` - item-by-item reporting checklist; upload as an online-only file.
- [x]* Generated tables identify their generating script (`run_redflag_eval.py`, `run_extraction_eval.py`, `run_llm_eval.py`, `make_paper_tables.py`).

## Still to do before upload (author input)

- [x] Fill the title-page placeholders: `[degree]` = Ph.D.; `[department]` =
      College of Information and Communication Engineering; `[postal address]` =
      2066 Seobu-ro, Jangan-gu, Suwon 16419, Republic of Korea; `[telephone]` =
      +82-10-3071-5450.
- [ ] Re-date the cover letter if it is not sent on 2026-12-17, and confirm the
      companion manuscript's status line.
- [ ] Decide on the open-access licence: declining it is what keeps publication
      free of charge.
- [ ] Optional: mint a DOI for the repository snapshot (Zenodo) and replace the
      plain repository URL with the DOI plus the commit hash in the Data
      Availability Statement; JAMIA asks that public datasets be cited with an
      identifier.
- [ ] Optional: deposit the benchmark on Dryad (free for JAMIA authors) so the
      71 cases have a citable accession.
- [ ] If the portal demands Word tables, export Tables 1-4 to Word; the LaTeX
      PDF is accepted as the manuscript file itself.
- [ ] JAMIA asks for a tweet with the submission; draft:
      "A deterministic referral rule layer can't rescue a red flag the extractor
      never saw: on 71 open otology cases, recall ranged 56% (naive rules) to 78%
      (MedGemma-4B) to 100% (in-sample tuned rules). #JAMIA #healthIT"

## Scientific claim audit

- [x] The manuscript calls the cases author-curated rather than clinical notes.
- [x] It states that labels, cases, rules, and v2 share authorship.
- [x] It treats structured 100% as implementation consistency, not clinical validation.
- [x] It treats v2 as an in-sample tuned reference, not model superiority.
- [x] It reports numerators, denominators, and Wilson intervals for the primary descriptive results.
- [x] It does not extrapolate 4/18 MedGemma misses to clinical prevalence.
- [x] It distinguishes a software override invariant from end-to-end safety.
- [x] It labels clinician verification and monitoring as future requirements, not evaluated workflow components.
- [x] It discloses that v2's document-level historical suppression and v1's negation window both fail on notes that mix past history with an active complaint (post hoc probe, Table S4).

## Material acceptance risks that require new work

These cannot be repaired by prose and are disclosed rather than hidden:

1. No independently adjudicated clinical notes or external validation cohort.
2. No independent clinician review of benchmark labels or rule appropriateness.
3. One author, one medical-LLM checkpoint, one zero-shot prompt, and 18 urgent
   free-text cases.
4. No prevalence-weighted alert burden, human-factors evaluation, fairness
   assessment, clinical outcome, or time-to-referral analysis.
5. No powered paired model comparison, and no case-level MedGemma prediction
   artifact: the archived run stores aggregate per-feature and end-to-end
   results only, so the four misses can be described by category but not
   re-listed note by note.

The highest-value revision after submission is a locked pilot on consecutively
sampled, deidentified notes with two clinical annotators and adjudication. Adding
more synthetic tuning is not a substitute.
