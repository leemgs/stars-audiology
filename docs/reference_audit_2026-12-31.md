# Reference audit — 2026-12-31

> **What this page gives you:** a live, field-by-field check of all 51 reference entries in the two STARS manuscripts (Paper A `paper/`, Paper B `paper02/`) — what was verified, what was fixed, and what still needs an author decision.

## At a glance

| Metric | Value | Source |
|---|---|---|
| 📚 Reference entries checked | **51** (Paper A 18 + Paper B 33) · 49 unique works | §1 Audit summary |
| ✅ Verified, no change | **46** (산출) | counted from §3 rows |
| 🟦 Verified, with a note (online-first / volume note) | **3** (산출) | counted from §3 rows |
| 🛠️ Fixed | **2** entries → 4 line edits | §1, §2 |
| ❌ Fabricated / retracted | **0 / 0** | §1 |
| 🔗 DOIs found in Crossref · resolved via doi.org | **46 / 46** · **46 / 46** | §1 |
| ⚠️ Author-decision notes (no action taken) | **6** (산출) | counted from §5 list |

> [!NOTE]
> Values marked (산출) were counted directly from this file's own rows (§3 table, §5 list); every other value is quoted from §1. The audit ran live on 2026-12-31 (KST).

### Verification outcome by category

```mermaid
pie showData title Outcome of the 51 entries (counted from §3 rows)
    "Verified - no change" : 46
    "Verified - online-first (Epub ahead of print)" : 2
    "Verified - volume note" : 1
    "Fixed" : 2
```

| Paper | Entries | ✅ Verified | 🛠️ Fixed | Source |
|---|---:|---:|---:|---|
| Paper A — STARS (`paper/`) | 18 | 16 (산출) | 2 | §3 Paper A table |
| Paper B — SAFE-EAR (`paper02/`) | 33 | 33 (산출) | 0 | §3 Paper B table |
| **Total** | **51** | **49** (산출) | **2** | — |

### How the audit was run

```mermaid
flowchart LR
    A["51 bibliography entries<br/>Paper A 18 + Paper B 33"] --> B{"Has a DOI?"}
    B -- "48 entries / 46 DOIs" --> C["1 Crossref REST API<br/>field-by-field compare"]
    C --> D["2 OpenAlex<br/>is_retracted check"]
    D --> E["3 doi.org redirect test"]
    E --> F["4 PubMed E-utilities<br/>PMID cross-check"]
    B -- "3 entries without DOI" --> G["5 arXiv API<br/>6 direct page fetch"]
    F --> H["7 Citation-sync script<br/>cited keys vs bibitems"]
    G --> H
    H --> I["8 Rebuild with build.sh<br/>+ PDF text diff"]
    I --> J["2 fixes applied<br/>6 author-decision notes"]
```

> [!TIP]
> Need a specific entry? The full per-reference tables in §3 are folded — expand them, or use your browser's find for the bib key.

---


**Repository:** `leemgs/stars-audiology` (`(submitted)paper-00-15-ear-p01-stars`)
**Scope:** every reference in both companion manuscripts in this repository —

- **Paper A — STARS** (`paper/`): the manual numbered bibliography that is actually compiled, `paper/sections/references_manual.tex` (18 `\bibitem` entries), and its BibTeX mirror `paper/references.bib` (18 entries, not wired into the build; see `paper/README.md` §“References”).
- **Paper B — SAFE-EAR** (`paper02/`): the numbered `thebibliography` inside `paper02/main.tex` (33 `\bibitem` entries).

No other `.tex` file in the repository carries a bibliography (`paper/supplement.tex`, `paper/title_page.tex`, `paper02/supplement.tex`, `paper02/title_page.tex` contain no reference list).

---

## 1. Audit summary

| Metric | Result |
|---|---|
| Manuscript reference entries audited | **51** (Paper A 18 + Paper B 33) |
| Unique works | **49** (two works are cited in both papers: `chandrasekhar2019ssnhl`, `tunkel2014cpg`) |
| Entries with a DOI | 48 entries → **46 unique DOIs** |
| Entries without a DOI (official URL / arXiv ID only) | 3 entries → 3 unique works: `who2021world` (WHO report), `medgemma2025report` (arXiv:2507.05201), `medgemma2026docs` (Google developer docs) |
| DOIs found in Crossref | **46 / 46** |
| DOIs resolved through `doi.org` | **46 / 46** (publisher landing pages; HTTP 200/302, or 403 from bot protection *after* a successful redirect) |
| OpenAlex record present & `is_retracted = false` | **46 / 46** |
| PubMed record found (title / journal / volume / issue / pages cross-check) | **45 / 46** (all except the EMNLP proceedings paper, which is not a PubMed-indexed item) |
| Non-DOI entries live-verified | **3 / 3** (WHO report page, arXiv API, Google docs page fetched 2026-12-31) |
| Fabricated / non-existent references | **0** |
| Retracted references | **0** |
| **Errors fixed** | **2 entries** (both in Paper A: 1 truncated title, 1 title typography) → 4 line edits (manual list + `references.bib`) |
| DOIs / URLs added | **0** (every entry already carried a valid, resolving DOI or official URL) |
| Citation ↔ bibliography sync, Paper A | 18 cited keys ↔ 18 `\bibitem`s; no undefined, no uncited; numbering = first-citation order; `references.bib` key set identical to the manual list |
| Citation ↔ bibliography sync, Paper B | 33 cited keys ↔ 33 `\bibitem`s; no undefined, no uncited; numbering = first-citation order |
| Build after fix, Paper A | `paper/main.pdf` — **18 pages** (unchanged), 0 LaTeX errors, 0 undefined citations, 0 `??`, no overfull boxes |
| Build check, Paper B | no edit made; clean rebuild of `main.pdf` (27 pp), `main_blinded.pdf` (27 pp), `supplement.pdf` (15 pp): 0 unresolved, 0 overfull (committed PDFs left byte-identical) |

**Method (all live, 2026-12-31 KST):**

1. Crossref REST API per DOI — `https://api.crossref.org/works/{DOI}` — compared title, author order, container title, volume, issue, pages/article number, issued/print/online dates, DOI, type.
2. OpenAlex per DOI — `https://api.openalex.org/works/https://doi.org/{DOI}` — `is_retracted`, `biblio.first_page/last_page`, `publication_year`, authors, venue.
3. `doi.org` redirect test per DOI — `curl -sIL https://doi.org/{DOI}`.
4. PubMed E-utilities (`esearch` + `esummary`, bulk DOI `[DOI]` query) — PMID, title, journal, year, volume, issue, pages, publication type (retraction/erratum check).
5. arXiv API — `https://export.arxiv.org/api/query?id_list=2507.05201` — title, author list, version/date.
6. Direct page fetch — WHO `https://www.who.int/publications/i/item/9789240020481`; Google `https://developers.google.com/health-ai-developer-foundations/medgemma`.
7. Citation-sync script over the actual `\input` file graph of `paper/main.tex` and over `paper02/main.tex` (keys cited vs `\bibitem` keys, first-citation order vs bibliography order, duplicate-key check).
8. Rebuild with the repository's own scripts (`paper/build.sh`, `paper02/build.sh`) under TinyTeX (pdfLaTeX + BibTeX), then text-diff of the old vs new PDF page by page.

---

## 2. Modified entries — before / after with evidence

Only two entries needed a change; both are in Paper A and were edited identically in the rendered manual bibliography (`paper/sections/references_manual.tex`) and its BibTeX mirror (`paper/references.bib`), per `paper/README.md` (“If a reference changes, edit both files so they do not drift”).

| Entry (file, line) | Before | After | Evidence |
|---|---|---|---|
| `vonelm2007strobe` — `paper/sections/references_manual.tex` L17; `paper/references.bib` L145 | …Epidemiology (STROBE) **statement.** *Ann Intern Med.* 2007;147(8):573–577. | …Epidemiology (STROBE) **statement: guidelines for reporting observational studies.** *Ann Intern Med.* 2007;147(8):573–577. | Published title per Crossref record for `10.7326/0003-4819-147-8-200710160-00010` = “The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) Statement: Guidelines for Reporting Observational Studies”; identical on OpenAlex and PubMed (PMID 17938396). The subtitle had been dropped. |
| `mahboubi2013noise` — `paper/sections/references_manual.tex` L14; `paper/references.bib` L115 | Noise-induced hearing threshold shift among **U.S.** adults and implications for noise-induced hearing loss: National Health and Nutrition Examination Surveys. | Noise-induced hearing threshold shift among **US** adults and implications for noise-induced hearing loss: National Health and Nutrition Examination Surveys. | Published title per PubMed (PMID 22389092), Crossref and OpenAlex: “among US adults …” (no periods). Journal, year 2013, 270(2):461–467, authors, and DOI unchanged and confirmed. |

No other field of any of the 51 entries was changed. In particular: no author order, venue, year, volume, issue, page range, article number, or DOI was altered, because all of them matched Crossref + OpenAlex + PubMed (where indexed).

---

## 3. Complete verification table — every reference

<details>
<summary>Full verification tables — Paper A (18) and Paper B (33), one row per reference</summary>


Legend — *Live verification* column: **Crossref ✓** = `api.crossref.org/works/{DOI}` returned a record whose title/journal/volume/issue/pages/year were compared field by field with the manuscript entry; **OpenAlex is_retracted=false** = `api.openalex.org/works/https://doi.org/{DOI}` exists and is not flagged retracted; **doi.org redirect ✓** = `https://doi.org/{DOI}` resolved to the publisher landing page (publisher HTTP status after redirect in parentheses — 403 is publisher bot protection on the correct article page, not a dead DOI); **PMID** = PubMed ID (title/journal/volume/issue/pages cross-checked via E-utilities). Verification URLs follow the patterns `https://api.crossref.org/works/{DOI}`, `https://api.openalex.org/works/https://doi.org/{DOI}`, `https://doi.org/{DOI}`, `https://pubmed.ncbi.nlm.nih.gov/{PMID}/`.

Notes on specific rows:
- `aroor2017befast` and `goh2024dx`: the Crossref display title stops at the colon, but PubMed (PMID 28082668, 39470709) and OpenAlex give the full published titles, which match the manuscript entry exactly (“…: reducing the proportion of strokes missed using the FAST mnemonic”; “…: a randomized clinical trial”).
- `park2014tinnitus`: Crossref returns the J-STAGE markup `2009^|^ndash;2011`; rendered as `2009–2011` in the manuscript — correct.
- `tunkel2014cpg`, `chandrasekhar2019ssnhl`: supplement issues `151(2_suppl)`/`161(1_suppl)` in Paper B and `151(2 Suppl)`/`161(1 Suppl)` in Paper A; both match the PubMed forms (`151(2_suppl):S1–S40`, `161(1_suppl):S1–S45`) and Crossref issue `S2`/`S1`.

### Paper A — 18 entries

| # | Key | First author, year, title (Crossref/OpenAlex) | Identifier | Live verification | Status |
|---|-----|----------------------------------------------|------------|-------------------|--------|
| 1 | `who2021world` | World Health Organization (2021). World report on hearing. | WHO ISBN 9789240020481 — [WHO page](https://www.who.int/publications/i/item/9789240020481) | WHO page fetched 2026-12-31: “World report on hearing”, 3 March 2021, 252 pp. ✓ | Verified — no change |
| 2 | `mccormack2016review` | McCormack et al. (2016). A systematic review of the reporting of tinnitus prevalence and sev… | [10.1016/j.heares.2016.05.009](https://doi.org/10.1016/j.heares.2016.05.009) | Crossref ✓; OpenAlex is_retracted=false; doi.org redirect ✓ (publisher HTTP 200); PMID 27246985 | Verified — no change |
| 3 | `tunkel2014cpg` | Tunkel et al. (2014). Clinical Practice Guideline: Tinnitus | [10.1177/0194599814545325](https://doi.org/10.1177/0194599814545325) | Crossref ✓; OpenAlex is_retracted=false; doi.org redirect ✓ (publisher HTTP 403); PMID 25273878 | Verified — no change |
| 4 | `kamil2015accuracy` | Kamil et al. (2015). Factors Associated With the Accuracy of Subjective Assessments of H… | [10.1097/AUD.0000000000000075](https://doi.org/10.1097/AUD.0000000000000075) | Crossref ✓; OpenAlex is_retracted=false; doi.org redirect ✓ (publisher HTTP 403); PMID 25158982 | Verified — no change |
| 5 | `mazurek2012stress` | Mazurek et al. (2012). Stress and tinnitus—from bedside to bench and back | [10.3389/fnsys.2012.00047](https://doi.org/10.3389/fnsys.2012.00047) | Crossref ✓; OpenAlex is_retracted=false; doi.org redirect ✓ (publisher HTTP 200); PMID 22701404 | Verified — no change |
| 6 | `hasson2011stress` | Hasson et al. (2011). Stress and prevalence of hearing problems in the Swedish working po… | [10.1186/1471-2458-11-130](https://doi.org/10.1186/1471-2458-11-130) | Crossref ✓; OpenAlex is_retracted=false; doi.org redirect ✓ (publisher HTTP 200); PMID 21345187 | Verified — no change |
| 7 | `baigi2011tinnitus` | Baigi et al. (2011). Tinnitus in the General Population With a Focus on Noise and Stress… | [10.1097/AUD.0b013e31822229bd](https://doi.org/10.1097/AUD.0b013e31822229bd) | Crossref ✓; OpenAlex is_retracted=false; doi.org redirect ✓ (publisher HTTP 403); PMID 21716113 | Verified — no change |
| 8 | `park2014tinnitus` | Park et al. (2014). Prevalence and Associated Factors of Tinnitus: Data From the Korean… | [10.2188/jea.JE20140024](https://doi.org/10.2188/jea.JE20140024) | Crossref ✓; OpenAlex is_retracted=false; doi.org redirect ✓ (publisher HTTP 302); PMID 24953134 | Verified — no change |
| 9 | `jun2015prevalence` | Jun et al. (2014). The prevalence of hearing loss in South Korea: Data from a populati… | [10.1002/lary.24913](https://doi.org/10.1002/lary.24913) | Crossref ✓; OpenAlex is_retracted=false; doi.org redirect ✓ (publisher HTTP 403); PMID 25216153 | Verified — no change |
| 10 | `joo2015hrqol` | Joo et al. (2015). Association of Hearing Loss and Tinnitus with Health-Related Qualit… | [10.1371/journal.pone.0131247](https://doi.org/10.1371/journal.pone.0131247) | Crossref ✓; OpenAlex is_retracted=false; doi.org redirect ✓ (publisher HTTP 200); PMID 26121026 | Verified — no change |
| 11 | `lee2018tinnitus` | Lee et al. (2018). Nationwide analysis of the relationships between mental health, bod… | [10.1038/s41598-018-25576-5](https://doi.org/10.1038/s41598-018-25576-5) | Crossref ✓; OpenAlex is_retracted=false; doi.org redirect ✓ (publisher HTTP 200); PMID 29728692 | Verified — no change |
| 12 | `bhatt2016prevalence` | Bhatt et al. (2016). Prevalence, Severity, Exposures, and Treatment Patterns of Tinnitus… | [10.1001/jamaoto.2016.1700](https://doi.org/10.1001/jamaoto.2016.1700) | Crossref ✓; OpenAlex is_retracted=false; doi.org redirect ✓ (publisher HTTP 403); PMID 27441392 | Verified — no change |
| 13 | `mahboubi2013noise` | Mahboubi et al. (2012). Noise-induced hearing threshold shift among US adults and implicati… | [10.1007/s00405-012-1979-6](https://doi.org/10.1007/s00405-012-1979-6) | Crossref ✓; OpenAlex is_retracted=false; doi.org redirect ✓ (publisher HTTP 200); PMID 22389092 | **Fixed** — title “U.S.” → “US” |
| 14 | `hoffman2017declining` | Hoffman et al. (2017). Declining Prevalence of Hearing Loss in US Adults Aged 20 to 69 Years | [10.1001/jamaoto.2016.3527](https://doi.org/10.1001/jamaoto.2016.3527) | Crossref ✓; OpenAlex is_retracted=false; doi.org redirect ✓ (publisher HTTP 403); PMID 27978564 | Verified — no change |
| 15 | `chakrabarty2024depression` | Chakrabarty et al. (2024). Contribution of Tinnitus and Hearing Loss to Depression: NHANES Pop… | [10.1097/AUD.0000000000001467](https://doi.org/10.1097/AUD.0000000000001467) | Crossref ✓; OpenAlex is_retracted=false; doi.org redirect ✓ (publisher HTTP 403); PMID 38291574 | Verified — no change |
| 16 | `vonelm2007strobe` | von Elm et al. (2007). The Strengthening the Reporting of Observational Studies in Epidemi… | [10.7326/0003-4819-147-8-200710160-00010](https://doi.org/10.7326/0003-4819-147-8-200710160-00010) | Crossref ✓; OpenAlex is_retracted=false; doi.org redirect ✓ (publisher HTTP 403); PMID 17938396 | **Fixed** — truncated subtitle restored |
| 17 | `tennant2021dag` | Tennant et al. (2020). Use of directed acyclic graphs (DAGs) to identify confounders in ap… | [10.1093/ije/dyaa213](https://doi.org/10.1093/ije/dyaa213) | Crossref ✓; OpenAlex is_retracted=false; doi.org redirect ✓ (publisher HTTP 403); PMID 33330936 | Verified — no change |
| 18 | `chandrasekhar2019ssnhl` | Chandrasekhar et al. (2019). Clinical Practice Guideline: Sudden Hearing Loss (Update) | [10.1177/0194599819859885](https://doi.org/10.1177/0194599819859885) | Crossref ✓; OpenAlex is_retracted=false; doi.org redirect ✓ (publisher HTTP 403); PMID 31369359 | Verified — no change |

### Paper B — 33 entries

| # | Key | First author, year, title (Crossref/OpenAlex) | Identifier | Live verification | Status |
|---|-----|----------------------------------------------|------------|-------------------|--------|
| 1 | `chandrasekhar2019ssnhl` | Chandrasekhar et al. (2019). Clinical Practice Guideline: Sudden Hearing Loss (Update) | [10.1177/0194599819859885](https://doi.org/10.1177/0194599819859885) | Crossref ✓; OpenAlex is_retracted=false; doi.org redirect ✓ (publisher HTTP 403); PMID 31369359 | Verified — no change |
| 2 | `agrawal2022llmextract` | Agrawal et al. (2022). Large language models are few-shot clinical information extractors | [10.18653/v1/2022.emnlp-main.130](https://doi.org/10.18653/v1/2022.emnlp-main.130) | Crossref ✓; OpenAlex is_retracted=false; doi.org redirect ✓ (publisher HTTP 200); PubMed n/a (ACL Anthology) | Verified — no change |
| 3 | `uzuner2010i2b2` | Uzuner et al. (2011). 2010 i2b2/VA challenge on concepts, assertions, and relations in cl… | [10.1136/amiajnl-2011-000203](https://doi.org/10.1136/amiajnl-2011-000203) | Crossref ✓; OpenAlex is_retracted=false; doi.org redirect ✓ (publisher HTTP 403); PMID 21685143 | Verified — no change |
| 4 | `singhal2023llmclinical` | Singhal et al. (2023). Large language models encode clinical knowledge | [10.1038/s41586-023-06291-2](https://doi.org/10.1038/s41586-023-06291-2) | Crossref ✓; OpenAlex is_retracted=false; doi.org redirect ✓ (publisher HTTP 200); PMID 37438534 | Verified — no change |
| 5 | `hu2026llmie` | Hu et al. (2026). Information extraction from clinical notes: are we ready to switch … | [10.1093/jamia/ocaf213](https://doi.org/10.1093/jamia/ocaf213) | Crossref ✓; OpenAlex is_retracted=false; doi.org redirect ✓ (publisher HTTP 403); PMID 41533750 | Verified — no change |
| 6 | `kaster2025rulellm` | Kaster et al. (2025). Comparison of rule- and large language model-based phenotype extrac… | [10.1093/jamia/ocaf155](https://doi.org/10.1093/jamia/ocaf155) | Crossref ✓; OpenAlex is_retracted=false; doi.org redirect ✓ (publisher HTTP 403); PMID 40966762 | Verified — no change |
| 7 | `chuang2024spec` | Chuang et al. (2024). SPeC: A Soft Prompt-Based Calibration on Performance Variability of… | [10.1016/j.jbi.2024.104606](https://doi.org/10.1016/j.jbi.2024.104606) | Crossref ✓; OpenAlex is_retracted=false; doi.org redirect ✓ (publisher HTTP 200); PMID 38325698 | Verified — no change |
| 8 | `williams2024acuity` | Williams et al. (2024). Use of a Large Language Model to Assess Clinical Acuity of Adults i… | [10.1001/jamanetworkopen.2024.8895](https://doi.org/10.1001/jamanetworkopen.2024.8895) | Crossref ✓; OpenAlex is_retracted=false; doi.org redirect ✓ (publisher HTTP 403); PMID 38713466 | Verified — no change |
| 9 | `glicksberg2024er` | Glicksberg et al. (2024). Evaluating the accuracy of a state-of-the-art large language model … | [10.1093/jamia/ocae103](https://doi.org/10.1093/jamia/ocae103) | Crossref ✓; OpenAlex is_retracted=false; doi.org redirect ✓ (publisher HTTP 403); PMID 38771093 | Verified — no change |
| 10 | `wong2021sepsis` | Wong et al. (2021). External Validation of a Widely Implemented Proprietary Sepsis Pred… | [10.1001/jamainternmed.2021.2626](https://doi.org/10.1001/jamainternmed.2021.2626) | Crossref ✓; OpenAlex is_retracted=false; doi.org redirect ✓ (publisher HTTP 403); PMID 34152373 | Verified — no change |
| 11 | `finlayson2021datashift` | Finlayson et al. (2021). The Clinician and Dataset Shift in Artificial Intelligence | [10.1056/NEJMc2104626](https://doi.org/10.1056/NEJMc2104626) | Crossref ✓; OpenAlex is_retracted=false; doi.org redirect ✓ (publisher HTTP 403); PMID 34260843 | Verified — no change |
| 12 | `hager2024` | Hager et al. (2024). Evaluation and mitigation of the limitations of large language mode… | [10.1038/s41591-024-03097-1](https://doi.org/10.1038/s41591-024-03097-1) | Crossref ✓; OpenAlex is_retracted=false; doi.org redirect ✓ (publisher HTTP 200); PMID 38965432 | Verified — no change |
| 13 | `vankessel2026omission` | van Kessel et al. (2026). Omission and hallucination prevalence of clinical guidelines in dia… | [10.1136/bmjhci-2025-101959](https://doi.org/10.1136/bmjhci-2025-101959) | Crossref ✓; OpenAlex is_retracted=false; doi.org redirect ✓ (publisher HTTP 403); PMID 42031418 | Verified — 2026;33(1):e101959 |
| 14 | `goh2024dx` | Goh et al. (2024). Large Language Model Influence on Diagnostic Reasoning | [10.1001/jamanetworkopen.2024.40969](https://doi.org/10.1001/jamanetworkopen.2024.40969) | Crossref ✓; OpenAlex is_retracted=false; doi.org redirect ✓ (publisher HTTP 403); PMID 39466245 | Verified — no change |
| 15 | `gaber2025workflows` | Gaber et al. (2025). Evaluating large language model workflows in clinical decision supp… | [10.1038/s41746-025-01684-1](https://doi.org/10.1038/s41746-025-01684-1) | Crossref ✓; OpenAlex is_retracted=false; doi.org redirect ✓ (publisher HTTP 200); PMID 40346344 | Verified — no change |
| 16 | `yin2026stress` | Yin et al. (2026). From scoring to stress testing: strengthening safety validation of … | [10.1007/s00405-026-10589-y](https://doi.org/10.1007/s00405-026-10589-y) | Crossref ✓; OpenAlex is_retracted=false; doi.org redirect ✓ (publisher HTTP 200); PMID 42704472 | Verified — online-first (Epub ahead of print); no vol/issue/pages in Crossref yet |
| 17 | `sogalow2026prompt` | Sogalow et al. (2026). Impact of Prompt Formulation and Case Complexity on Large Language … | [10.1002/ohn.70524](https://doi.org/10.1002/ohn.70524) | Crossref ✓; OpenAlex is_retracted=false; doi.org redirect ✓ (publisher HTTP 403); PMID 43037008 | Verified — online-first (Epub ahead of print); no vol/issue/pages in Crossref yet |
| 18 | `freyer2024regulators` | Freyer et al. (2024). A future role for health applications of large language models depe… | [10.1016/S2589-7500(24)00124-9](https://doi.org/10.1016/S2589-7500(24)00124-9) | Crossref ✓; OpenAlex is_retracted=false; doi.org redirect ✓ (publisher HTTP 200); PMID 39179311 | Verified — no change |
| 19 | `wu2021fda` | Wu et al. (2021). How medical AI devices are evaluated: limitations and recommendatio… | [10.1038/s41591-021-01312-x](https://doi.org/10.1038/s41591-021-01312-x) | Crossref ✓; OpenAlex is_retracted=false; doi.org redirect ✓ (publisher HTTP 200); PMID 33820998 | Verified — no change |
| 20 | `medgemma2025report` | Sellergren A, Kazemzadeh S, Jaroensri T, et al. (2025). MedGemma Technical Report. | arXiv:2507.05201 — [abs/2507.05201](https://arxiv.org/abs/2507.05201) | arXiv API `id_list=2507.05201`: title “MedGemma Technical Report”; authors A. Sellergren, S. Kazemzadeh, T. Jaroensri (v4; first posted 2025-07-07) ✓ | Verified — no change |
| 21 | `medgemma2026docs` | Google Health AI Developer Foundations (2026). MedGemma documentation. | [developers.google.com/…/medgemma](https://developers.google.com/health-ai-developer-foundations/medgemma) | URL fetched 2026-12-31: live page “MedGemma | Health AI Developer Foundations | Google for Developers” ✓ | Verified — no change |
| 22 | `sutton2020cds` | Sutton et al. (2020). An overview of clinical decision support systems: benefits, risks, … | [10.1038/s41746-020-0221-y](https://doi.org/10.1038/s41746-020-0221-y) | Crossref ✓; OpenAlex is_retracted=false; doi.org redirect ✓ (publisher HTTP 200); PMID 32047862 | Verified — no change |
| 23 | `kesselheim2011alert` | Kesselheim et al. (2011). Clinical Decision Support Systems Could Be Modified To Reduce ‘Aler… | [10.1377/hlthaff.2010.1111](https://doi.org/10.1377/hlthaff.2010.1111) | Crossref ✓; OpenAlex is_retracted=false; doi.org redirect ✓ (publisher HTTP 403); PMID 22147858 | Verified — no change |
| 24 | `semigran2015symptom` | Semigran et al. (2015). Evaluation of symptom checkers for self diagnosis and triage: audit… | [10.1136/bmj.h3480](https://doi.org/10.1136/bmj.h3480) | Crossref ✓; OpenAlex is_retracted=false; doi.org redirect ✓ (publisher HTTP 403); PMID 26157077 | Verified — no change |
| 25 | `goddard2012automation` | Goddard et al. (2012). Automation bias: a systematic review of frequency, effect mediators… | [10.1136/amiajnl-2011-000089](https://doi.org/10.1136/amiajnl-2011-000089) | Crossref ✓; OpenAlex is_retracted=false; doi.org redirect ✓ (publisher HTTP 403); PMID 21685142 | Verified — no change |
| 26 | `aroor2017befast` | Aroor et al. (2017). BE-FAST (Balance, Eyes, Face, Arm, Speech, Time) | [10.1161/STROKEAHA.116.015169](https://doi.org/10.1161/STROKEAHA.116.015169) | Crossref ✓; OpenAlex is_retracted=false; doi.org redirect ✓ (publisher HTTP 403); PMID 28082668 | Verified — no change |
| 27 | `singer2016sepsis` | Singer et al. (2016). The Third International Consensus Definitions for Sepsis and Septic… | [10.1001/jama.2016.0287](https://doi.org/10.1001/jama.2016.0287) | Crossref ✓; OpenAlex is_retracted=false; doi.org redirect ✓ (publisher HTTP 403); PMID 26903338 | Verified — no change |
| 28 | `collins2024tripodai` | Collins et al. (2024). TRIPOD+AI statement: updated guidance for reporting clinical predic… | [10.1136/bmj-2023-078378](https://doi.org/10.1136/bmj-2023-078378) | Crossref ✓; OpenAlex is_retracted=false; doi.org redirect ✓ (publisher HTTP 403); PMID 38626948 | Verified — no change |
| 29 | `gallifant2025tripodllm` | Gallifant et al. (2025). The TRIPOD-LLM reporting guideline for studies using large language… | [10.1038/s41591-024-03425-5](https://doi.org/10.1038/s41591-024-03425-5) | Crossref ✓; OpenAlex is_retracted=false; doi.org redirect ✓ (publisher HTTP 200); PMID 39779929 | Verified — no change |
| 30 | `sounderajah2025stardai` | Sounderajah et al. (2025). The STARD-AI reporting guideline for diagnostic accuracy studies us… | [10.1038/s41591-025-03953-8](https://doi.org/10.1038/s41591-025-03953-8) | Crossref ✓; OpenAlex is_retracted=false; doi.org redirect ✓ (publisher HTTP 200); PMID 40954311 | Verified — no change |
| 31 | `norgeot2020miclaim` | Norgeot et al. (2020). Minimum information about clinical artificial intelligence modeling… | [10.1038/s41591-020-1041-y](https://doi.org/10.1038/s41591-020-1041-y) | Crossref ✓; OpenAlex is_retracted=false; doi.org redirect ✓ (publisher HTTP 200); PMID 32908275 | Verified — no change |
| 32 | `vasey2022decideai` | Vasey et al. (2022). Reporting guideline for the early stage clinical evaluation of deci… | [10.1136/bmj-2022-070904](https://doi.org/10.1136/bmj-2022-070904) | Crossref ✓; OpenAlex is_retracted=false; doi.org redirect ✓ (publisher HTTP 403); PMID 35584845 | Verified — no change |
| 33 | `tunkel2014cpg` | Tunkel et al. (2014). Clinical Practice Guideline: Tinnitus | [10.1177/0194599814545325](https://doi.org/10.1177/0194599814545325) | Crossref ✓; OpenAlex is_retracted=false; doi.org redirect ✓ (publisher HTTP 403); PMID 25273878 | Verified — no change |

</details>



---

## 4. Citation ↔ bibliography sync

**Paper A (`paper/main.tex` → `sections/…`, `tables/…`)**
- 18 `\bibitem` entries in `sections/references_manual.tex`; 18 distinct `\citep`/`\citet` keys in the compiled files; **0 undefined citations, 0 uncited entries**.
- Bibliography order equals first-citation order (1 `who2021world` … 18 `chandrasekhar2019ssnhl`).
- `paper/references.bib`: 18 entries, key set identical to the manual list; the two fixes were mirrored there. This file is documented (`paper/README.md`) as a mirror only and is not `\bibliography`-ed by the build, so BibTeX's “I found no \bibdata command” notice is pre-existing and harmless.
- No duplicate keys or duplicate entries.

**Paper B (`paper02/main.tex`)**
- 33 `\bibitem` entries, 33 distinct `\cite` keys, **0 undefined, 0 uncited**, numbering = first-citation order (1 `chandrasekhar2019ssnhl` … 33 `tunkel2014cpg`), matching the comment “order of first citation” and `paper02/title_page.tex` (“References: 33”).
- No duplicate keys or duplicate entries.

---

## 5. Conflicts / author-decision notes (no action taken)

1. **`paper/sections/related_work.tex` is not compiled but cites `collins2024tripodai` (TRIPOD+AI), which is not in Paper A's bibliography.** `paper/main.tex` does not `\input` `related_work.tex`, so the built manuscript has no undefined citation; `collins2024tripodai` exists only in Paper B's bibliography. Adding it to Paper A would create an uncited 19th reference and contradict the 18-reference count recorded in `README.md` and `paper/SUBMISSION_CHECKLIST.md`, so it was left untouched. If `related_work.tex` is reinstated as a compiled section, add the verified TRIPOD+AI entry (`10.1136/bmj-2023-078378`) at that time.
2. **Two Paper B entries are online-first (2026).** `yin2026stress` (Crossref: online 2026-09-07, *Eur Arch Otorhinolaryngol*, no vol/issue/pages yet) and `sogalow2026prompt` (online 2026-11-16, *Otolaryngol Head Neck Surg*, no vol/issue/pages yet) are marked “(Epub ahead of print)” in the manuscript, which matches their current Crossref/OpenAlex records as of 2026-12-31. Re-check before submission for assigned volume/issue numbers.
3. **`medgemma2026docs`** carries “(accessed 8 Aug 2026)”. The URL is live (fetched 2026-12-31); the historical access date cannot be independently verified and was not altered.
4. **`medgemma2025report`** (arXiv:2507.05201) has no journal DOI because it is a preprint; arXiv API confirms title “MedGemma Technical Report”, first authors A. Sellergren, S. Kazemzadeh, T. Jaroensri, and the manuscript's arXiv ID and URL. No DOI was added (arXiv DataCite DOI not needed since the arXiv ID and URL already identify it).
5. **Style, not corrected:** Paper B lists the first three authors then “et al.” for most multi-author works (e.g., `uzuner2010i2b2`, `agrawal2022llmextract`), while the Elsevier numbered style nominally allows up to six before “et al.”. This is a consistent, deliberate formatting choice across the 33 entries, so it was left unchanged; no factual author error was found in any entry.
6. **Paper A `references.bib` is not wired into the build** (documented in `paper/README.md`). It was kept byte-for-byte in sync with the rendered manual list apart from the same two fixes.

---

## 6. Build & PDF verification after fixes

| Item | Value |
|---|---|
| Build command (Paper A) | `cd paper && bash build.sh` (pdflatex → bibtex → pdflatex ×2; TinyTeX, TeX Live 2026) |
| PDF | `paper/main.pdf` — 18 pages, 357,958 bytes, SHA-256 `e01f34f8cd652b0cc7b3a8615e94b2a2b2b3f0190e8bb1ab0e33288e8f091b0f` (before: 18 pages, 358,016 bytes) |
| LaTeX log | 0 errors, 0 `undefined` citations/references, 0 overfull boxes, 0 occurrences of `??` in the PDF text |
| PDF text diff | only the two edited reference lines change (p. 15 `mahboubi2013noise`; p. 16 `vonelm2007strobe`); page count unchanged (18) |
| Paper B | not modified; clean rebuild verified 27 / 27 / 15 pages with 0 unresolved and 0 overfull; committed PDFs restored unchanged |
