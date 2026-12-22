# Annals of Epidemiology Submission Readiness Checklist — STARS (Paper A, v1.0, 2026-12-23)

Verified against the *Annals of Epidemiology* Guide for Authors on 23 December
2026 (https://www.sciencedirect.com/journal/annals-of-epidemiology/publish/guide-for-authors).
Detailed rules, three-journal comparison, and source URLs are in
`ANNALS_GUIDELINE_VERIFICATION.md`.

> **Verify again before submitting.** Elsevier updates its guides periodically.
> Items marked ⚠️ need an action in the submission portal.
> Status: ✅ present/compliant · ⚠️ attention needed · ❌ missing.

---

## 0. Article type and scope

- **Original Article** — survey-weighted analysis of publicly available secondary
  survey data (KNHANES V; NHANES comparison).
- Annals accepts analyses of publicly available/secondary data only when they show
  **clear added value** (methodological innovation or a novel etiological/research
  question). This manuscript's added value: the first symptom-versus-threshold
  contrast of perceived stress in the same 40–69 sample, DAG-based separation of
  confounder vs mediator, survey-weighted reproducibility, and an open pipeline.
- The cover letter includes the required statement on (i) dataset appropriateness
  and (ii) key data intricacies and how they were addressed.

## 1. Length and structure

| Item | Requirement | Current Paper A | Status |
|---|---|---|---|
| Main text | ≤3,000 words | **~2,680 words** (Introduction through Conclusions) | ✅ |
| Abstract | ≤200 words, structured Purpose / Methods / Results / Conclusions | **199 words**, four headings | ✅ |
| Tables / figures | ≤6 total | **3 tables + 1 figure = 4** (Supplementary Tables S1–S3 online-only) | ✅ |
| Keywords | 3–10 | **6** | ✅ |
| Highlights | Encouraged; 3–5 bullets ≤85 characters each | `paper/highlights.txt` | ✅ |
| Sections | Introduction, Methods, Results, Discussion (Conclusion allowed), Acknowledgements, References | Present; Declaration sections before references | ✅ |

## 2. Formatting and files

| Item | Status | Notes |
|---|---|---|
| Editable source | ✅ | LaTeX `.tex` sources (`paper/main.tex`, `sections/`, `tables/`); PDF review copy. Annals accepts .tex source; Word (.docx) also acceptable. A PDF is not an acceptable source file. |
| Title page | ✅ | `paper/title_page.tex` / PDF: title, author, full affiliation and postal address, corresponding e-mail, ORCID. |
| Double spacing / line numbers | ✅ | `\doublespacing`, `\linenumbers` (review convenience). |
| References | ✅ | 18 references, numbered [1]–[18] in citation order (natbib numbers); `references.bib` mirrors the same 18; all cited ↔ all listed |
| Figures | ✅ | 1 TikZ vector figure (DAG) with caption; tables as editable LaTeX |
| Cover letter | ✅ | `paper/cover_letter.md` (<1 page; no prior-journal mention; no funding/declarations/suggested reviewers) |
| Generative-AI declaration | ✅ | Section “Declaration of generative AI and AI-assisted technologies in the manuscript preparation process” before references (and on title page) |
| CRediT | ✅ | In Declarations and title page |
| Competing-interest declaration | ✅ | “The author declares that he has no known competing financial interests or personal relationships…” |
| Ethics / consent | ✅ | KNHANES V IRB Nos. & NHANES NCHS ERB protocols; written informed consent stated |
| Data / code availability | ✅ | Statement in Declarations; repository URL https://github.com/leemgs/stars-audiology |
| STROBE checklist | ✅ | `paper/checklists/STROBE_checklist.md` (updated 2026-12-23 for the new structure) |
| Supplement | ✅ | `paper/supplement.pdf` (Supplementary Methods S1–S2; Tables S1–S3) |
| Anonymization | ✅ | Annals uses **single-anonymized** review; submit the non-blinded `main.pdf`. `main_blinded.pdf` + `title_page.pdf` exist if a blinded copy is ever requested. |

## 3. Charges

| Item | Finding | Source |
|---|---|---|
| Subscription route | **₩0** — no submission fee; no mandatory page charges listed; subscription publication free | Annals Guide for Authors / Elsevier journal page |
| Optional open access | APC **USD 3,490** (Elsevier price list; subscription is the default) | Elsevier open-access page |
| Decision rule | **Do not select open access** at submission unless the OA fee is intended | — |

## 4. Consistency checks (23 Dec 2026)

| Item | Status | Notes |
|---|---|---|
| KNHANES numbers = results = tables = JSON | ✅ | ORs/CI/prevalence match `code/outputs/knhanes_results.json` |
| NHANES numbers = table = JSON | ✅ | Match `code/outputs/nhanes_results.json` |
| Word/abstract counts | ✅ | Main text ~2,680; abstract 199; title block updated |
| Citations ↔ bibliography | ✅ | 18 ↔ 18; order of first citation = list order |
| Table/figure references | ✅ | Tables 1–3 and Figure 1 all cited and defined; no undefined refs; no overfull boxes |
| Prior journal decision | ✅ | Cover letter contains no mention of any prior journal decision |

## 5. Pre-submission action list (portal steps)

1. In Editorial Manager (Annals of Epidemiology), select article type **Original Article** and the **subscription (non-OA)** route.
2. Upload: cover letter; title page; manuscript source (`.tex` or `.docx`; PDF review copy may be uploaded as a supplementary review file); `highlights.txt`; `supplement.pdf`; STROBE checklist (PDF or md); figure files if requested.
3. Enter author metadata: Geunsik Lim, College of Information and Communication Engineering, Sungkyunkwan University, 2066 Seobu-ro, Jangan-gu, Suwon, Gyeonggi-do 16419, Republic of Korea; e-mail leemgs@g.skku.edu; ORCID 0000-0003-1845-7132.
4. If the portal asks whether the manuscript was previously submitted elsewhere or declined, answer factually (AJA-26-00483 editorial desk decline, 23 Dec 2026 KST); the cover letter itself does not mention it.
5. Complete the competing-interest/declarations tool; confirm the generative-AI declaration is present before references.
6. After submission, record the manuscript number and confirmation e-mail in the repository.
