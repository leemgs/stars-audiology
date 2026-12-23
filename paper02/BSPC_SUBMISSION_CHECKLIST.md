# SAFE-EAR — BSPC submission checklist (manuscript BSPC-S-26-28109)

Status recorded **2026-12-23 20:30 KST**. The manuscript was transferred from
the *Journal of Biomedical Informatics* (`JBI-26-4966`, declined 2026-12-23
without external review) through Elsevier's Transfer Your Manuscript service
and now appears in BSPC Editorial Manager as **BSPC-S-26-28109** (Incomplete
Submissions; **not yet submitted**).

## Requirements verified against the live BSPC Guide for Authors (2026-12-23)

Source: https://www.sciencedirect.com/journal/biomedical-signal-processing-and-control/publish/guide-for-authors

| Requirement | BSPC rule | Current manuscript / file | Status |
|---|---|---|---|
| Article type | Full paper, normally about 5,000 words | Full paper; Introduction–Conclusion 5,510 words (source count; excludes abstract, references, tables, captions, declarations) | OK (about 5,000) |
| Abstract | Fewer than 250 words, standalone | 244 words in `main.tex` PDF and in `abstract_BSPC.txt` / `.docx` | OK |
| Keywords | 1–7; avoid multi-word keywords with "and"/"of" | 6 keywords | OK |
| Highlights | Required; 3–5 bullets, each ≤85 characters, separate editable file with "highlights" in the name | `highlights_BSPC.txt` + `highlights_BSPC.docx`; 5 bullets, max 82 chars | OK |
| Graphical abstract | Encouraged (not mandatory); ≥1328 px wide, longest side horizontal | `graphical_abstract.png` (1600×900) + `.pdf` (existing; unchanged) | Available |
| Declaration of generative AI | New section before reference list when first submitted | Present ("Declaration of generative AI and AI-assisted technologies…") | OK |
| Competing interests | Declaration at submission | Declared (no competing interests); manuscript statement present | OK |
| Funding | State if none | Standard no-funding sentence | OK |
| Research data | Option C: deposit in repository, link dataset, or explain | GitHub repo `https://github.com/leemgs/stars-audiology`; Data Availability Statement in manuscript | OK |
| Review model | Single anonymized | `main.pdf` (author visible) is the submission build; `main_blinded.pdf` kept for any request | OK |
| References | Numbered in square brackets in order of appearance; consistent style; DOIs | 33 references, reordered to match first-citation order | OK |
| Structure | Clearly defined, numbered sections | Numbered sections Introduction–Conclusion; 7 tables, 2 figures | OK |
| File format | Editable `.tex`/`.docx` (PDF alone not accepted as source) | LaTeX source available; upload `main.tex` + tables/figures/supplement source | **To upload in EM** |
| Publishing route | Subscription route = ₩0 (OA optional, APC) | Select **Subscription** in EM and cover letter | **To confirm in EM** |

## Files prepared for BSPC (in `paper02/`)

| File | Pages / size | Notes |
|---|---|---|
| `main.pdf` | 27 pp | BSPC/Elsevier manuscript (author details visible; single anonymized) |
| `main_blinded.pdf` | 27 pp | Masked build; scanned for author, affiliation, e-mail, ORCID, URL, STARS — none found |
| `supplement.pdf` | 15 pp | Online-only supplement, Tables S1–S14 |
| `cover_letter_BSPC.pdf` / `.md` / `.tex` | 1 p | New BSPC cover letter: transfer history, JBI-vs-this improvements, Subscription ₩0 request, explicit biosignal-scope transparency |
| `abstract_BSPC.txt` / `.docx` | 244 words | Plain-text abstract for the EM field; matches the PDF abstract word-for-word |
| `highlights_BSPC.txt` / `.docx` | 5 bullets | 75, 82, 71, 78, 76 characters — all ≤85 |
| `title_page.pdf` / `.tex` | 1 p | BSPC title-page metadata (article type, word counts, ORCID, CRediT) |
| `statement_of_significance.pdf` | 1 p | Not required by BSPC; kept as a plain-language summary |
| `graphical_abstract.pdf` / `.png` | 1 p / 1600×900 | Optional for BSPC |
| `checklists/TRIPOD-AI_checklist.pdf` | — | Reporting checklist |
| `checklists/TRIPOD-LLM_checklist.pdf` | — | Reporting checklist |
| `figures/fig_robustness.pdf` | — | Figure 2 (separate figure file for upload) |

## Portal actions for the main agent (not yet done in this task)

1. Open the BSPC EM draft **BSPC-S-26-28109** (Incomplete Submissions) and
   replace the JBI-era items:
   - Manuscript: `main.pdf` (27 pp)
   - Abstract field: paste `abstract_BSPC.txt` (244 words — must not exceed 250)
   - Highlights: upload `highlights_BSPC.docx` (or `.txt`), 5 bullets ≤85 chars
   - Cover letter: `cover_letter_BSPC.pdf`
   - Title page: `title_page.pdf`
   - Supplementary material: `supplement.pdf` + TRIPOD checklists
   - Graphical abstract (optional): `graphical_abstract.pdf`
2. Select **Subscription** (₩0) in the publishing-options screen; do not select
   the paid open-access option.
3. Delete/replace JBI-only files from the draft: `cover_letter_JBI.pdf`,
   `response_to_reviewers_JBI.pdf`, `statement_of_significance_JBI.pdf` (the
   Statement of Significance is not a BSPC item; if EM keeps a prior-decision
   question, use the BSPC cover letter's accurate transfer statement).
4. Complete the declarations (competing interests, funding, generative AI,
   data availability, Helsinki/no human-subjects data) and confirm the previous
   journal history (JAMIA desk decline; JBI desk decline + transfer).
5. Upload editable source (LaTeX `.tex`, tables, figure PDF, supplement) and
   preview the built PDF before the final Submit click (needs the user's
   explicit go-ahead).

## Data availability field text (≤200 characters)

The 197-character text used at JBI submission is still accurate:

> All data are author-curated or synthetic (no patient data). Benchmark, rules, contract engine, extractors, harness, tests and archived results are open at https://github.com/leemgs/stars-audiology.

(Length 197 characters including spaces. Re-verified 2026-12-23.)

## Known scientific risk

BSPC's stated scope is centred on biomedical signals/images and *related data*,
with emphasis on signal processing, robustness and clinical translation. The
manuscript is explicitly a **text-based clinical data-stream benchmark with no
audio/EEG/ECG/imaging biosignals**; the revision states this in a dedicated
subsection (Scope relative to biomedical signals), frames the contract as a
data-stream interface that can accept biosignal-derived feature vectors, and
does not overstate biosignal validation. An editorial desk reject on scope
remains possible; no additional claims were manufactured to reduce that risk.
