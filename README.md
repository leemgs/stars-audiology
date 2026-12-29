<p align="center">
  <img src="./stars-audiology.png" alt="STARS — Stress, Tinnitus, and Audiometric Research Study" width="100%">
</p>

# STARS

**STARS** = **S**tress, **T**innitus, and **A**udiometric **R**esearch **S**tudy.

This repository holds **two companion manuscripts** and the shared, reproducible
code behind them. One is an empirical epidemiology study; the other is a
patient-safety engineering study for LLM-assisted otology triage. Together they
answer *"why the problem matters"* (Paper A) and *"how to make the AI-assisted
pipeline safe"* (Paper B).

Repository: <https://github.com/leemgs/stars-audiology>

---

## Paper A — STARS (`paper/`, → *Annals of Epidemiology*)

### Core idea
In a nationally representative Korean sample (KNHANES, adults 40–69), **perceived
stress was associated more strongly with the tinnitus _symptom_ than with
better-ear hearing loss** after adjustment for occupational noise, age, and sex.
This is a **symptom-vs-threshold contrast of degree**, not evidence that stress is
unrelated to hearing thresholds: the primary hearing-loss estimate was weak and
imprecise, and it strengthened after excluding middle-ear pathology.

### Core contributions
1. **A survey-weighted, reproducible result with a planned primary contrast** — stress ↔ tinnitus
   **OR 1.42** (95% CI 1.26–1.60, *p*<0.001) vs. stress ↔ better-ear hearing loss
   **OR 1.18** (0.99–1.41, *p*=0.07 after adjustment); after excluding middle-ear
   pathology using bilateral tympanometry, the hearing-loss estimate was
   **OR 1.29** (1.07–1.55; exploratory, added after the primary estimates). NHANES gives directional consistency under a distinct
   distress proxy, not external validation of perceived stress.
2. **An open, reproducible analysis scaffold** — harmonized variable mappings,
   design-based estimators (domain estimation, conservative single-PSU handling),
   model cards, and a synthetic-data path, so every number can be regenerated.
3. **A planned prospective cross-national validation plan** that is clearly
   separated from the completed analyses. The clinician-governed extraction and
   referral-safety evaluation is reported independently, with results, in Paper B.

> **What Paper A does _not_ claim.** It is **cross-sectional**, so it reports an
> **association, not causation**, and does **not** show that stress *causes* or
> that stress management *prevents* tinnitus (reverse causation — bothersome
> tinnitus raising stress — cannot be excluded). Clinically it supports
> *considering* stress when counseling patients with **stable** tinnitus, while
> **cautioning against attributing acute or asymmetric hearing loss to "stress"** —
> which is exactly the danger Paper B guards against. Because stress and tinnitus
> were measured with single self-report items, measurement error may bias the
> estimate in either direction; OR 1.42 is not presented as a lower bound.

### Submission-ready artifacts

- `paper/main.tex` contains the focused *Annals of Epidemiology* Original Article
  (18 pages, ~2,680-word main text, 3 main tables, 1 figure) with a structured
  **Purpose / Methods / Results / Conclusions** abstract of 199 words and six keywords.
- `paper/title_page.tex` is the title page; the `\ifblind` toggle in
  `paper/main.tex` can produce a blinded copy (`main_blinded.pdf`), though Annals
  uses single-anonymized review (submit `main.pdf`). Its title matches the manuscript title.
- `paper/cover_letter.md` has the submission date and ORCID filled in, while
  `paper/SUBMISSION_CHECKLIST.md` and `paper/ANNALS_GUIDELINE_VERIFICATION.md`
  record the verified journal rules and the remaining portal/editorial actions.
- `paper/supplement.tex` (4 pages; Supplementary Methods S1–S2, Tables S1–S3),
  `paper/highlights.txt`, and `paper/checklists/` (STROBE) contain the supplementary
  methods, highlights, and reporting checklist intended for upload with the manuscript.
- 18 references (6 newly added for the literature-gap revision), each verified via
  PubMed/Crossref (DOI), numbered in citation order, and each cited in the text.

---

## Paper B — SAFE-EAR (`paper02/`, → *Biomedical Signal Processing and Control*, BSPC)

### Core idea
When an LLM assists otology documentation/triage, a low model score must **never**
suppress referral for a time-critical emergency such as **sudden sensorineural
hearing loss (SSNHL)**. The paper frames a **deterministic, guideline-informed
red-flag layer**, placed *last*, as a testable **safety contract**: once an
affirmative red-flag feature reaches the layer, no downstream model score can
reverse the urgent disposition. The contract carries an explicit assumption — the
extractor must surface the feature — and the paper measures how much **end-to-end
recall depends on the _extraction_ step rather than the rule layer**.

### Core contributions
1. **A contract-based decomposition** of referral safety into a verifiable
   deterministic invariant (7 guideline-informed rules; unit-tested) and a
   measurable extraction assumption. On correctly-extracted structured features
   the layer covers the encoded benchmark taxonomy (sensitivity 19/19, specificity
   15/15) — a statement about *benchmark coverage*, not complete clinical safety.
2. **An open 71-case benchmark + two-level evaluation** (34 structured, 37
   free-text; author-curated/synthetic, **no patient data**) that separates *rule
   coverage* from *end-to-end* performance, localizing where residual risk arises.
3. **An authorship-independent stress test with a real open medical LLM
   (MedGemma).** Scored through the *same* harness/adapter as the rule-based
   references, end-to-end red-flag recall is **naive 56% (10/18) → MedGemma-4b-it
   78% (14/18; specificity 100%) → in-sample tuned 100% (18/18)** on identical
   cases. MedGemma did not author the benchmark or see its cue lists, which
   reduces implementation circularity — but cases, labels, schema, and adapter
   remain author-defined, so this is **not external validation**, and with only 18
   urgent notes it is a descriptive comparison, **not a model ranking**.
4. **Rigor and ablations package** — exhaustive verification of the monotone
   override over all 256 feature vectors, exact Clopper–Pearson CIs, paired
   exact McNemar test for rule v1 vs v2 (p = 0.109), case-level bootstrap for
   macro-F1, leave-one-rule-out and combined-rule ablation, post hoc v2
   component ablation and clause-scoped v2c design probe, failure-mode
   decomposition, illustrative prevalence arithmetic, and a domain-neutral
   contract engine with an explicitly unevaluated extension spec.
5. **Fully reproducible open release** — rules, benchmark, schema-to-feature
   adapter, metrics, the MedGemma runner, and a **free-GPU notebook** that
   reproduces the MedGemma row. The 4/18 MedGemma misses motivate (but do not
   validate) mandatory clinician verification; the decisive next study is a locked,
   prospective pilot on adjudicated, deidentified real notes
   (`paper02/CONTRIBUTION_AUDIT.md`).

### Submission-ready artifacts

- `paper02/main.tex` — full paper: 5,510-word body (Introduction–Conclusion;
  BSPC normally about 5,000), **7 tables + 2 figures**, abstract of 244 words,
  6 keywords, 33 numbered references with DOIs in first-citation order, and an
  Elsevier generative-AI declaration section (see
  `paper02/BSPC_SUBMISSION_CHECKLIST.md`).
- `paper02/supplement.tex` — online-only supplement (`supplement.pdf`,
  Supplementary Tables S1–S14).
- BSPC-specific files: `paper02/cover_letter_BSPC.*`, `paper02/abstract_BSPC.*`,
  `paper02/highlights_BSPC.*` (5 bullets), `paper02/figures/fig_robustness.*`.
- Shared files: `paper02/title_page.pdf`, `paper02/graphical_abstract.png` / `.pdf`,
  `paper02/declaration_of_competing_interest.docx`,
  `paper02/checklists/TRIPOD-AI_checklist.md` and
  `paper02/checklists/TRIPOD-LLM_checklist.md`, `paper02/JOURNAL_SELECTION.md`,
  and `paper02/CONTRIBUTION_AUDIT.md` (claim boundary: what is and is not supported).
- Earlier-venue records: `paper02/SUBMISSION_CHECKLIST.md` (JBI),
  `paper02/JAMIA_DESK_REJECT_ANALYSIS.md`, `paper02/response_to_prior_review.tex`,
  `paper02/statement_of_significance.tex` and `paper02/submission_evidence/`.

> **Submission history.** JAMIA (`amiajnl-2026-021972`) declined the paper
> without external review; it was then submitted to JBI as `JBI-26-4966`
> (2026-12-22), which declined it without external review on 2026-12-23. The
> manuscript was transferred via Elsevier's Transfer Your Manuscript service to
> BSPC as `BSPC-S-26-28109` (Incomplete Submissions; **not yet submitted** as of
> 2026-12-23). See `paper02/README.md`, `paper02/BSPC_SUBMISSION_CHECKLIST.md`
> and `paper02/JOURNAL_SELECTION.md`.

---

## Paper A vs. Paper B at a glance

| | **Paper A — STARS** | **Paper B — SAFE-EAR** |
|---|---|---|
| **Question** | Is perceived stress associated with the tinnitus *symptom* vs. the audiometric *threshold*? | Can a deterministic safety layer keep LLM-assisted otology triage safe, and what bounds it? |
| **Type** | Empirical epidemiology (observational, cross-sectional) | Patient-safety engineering + open benchmark (methods) |
| **Data** | Real public survey microdata (KNHANES/NHANES, adults 40–69) | 71-case referral benchmark, author-curated/synthetic — **no patient data** |
| **Method** | Survey-weighted, design-based regression | Guideline-derived deterministic red-flag rules + extraction + one evaluation harness |
| **Headline result** | Stress → **tinnitus OR 1.42** vs. **better-ear hearing loss OR 1.18**: a contrast of degree, with the threshold result sensitive to middle-ear exclusion | Structured rule coverage 19/19 (spec. 15/15); end-to-end recall **naive 56% → MedGemma 78% → in-sample tuned 100%** → **residual risk sits in extraction** |
| **Role of AI** | None in the empirical result; prospective cross-national validation is separated from completed analyses | AI/LLM extraction **is the subject**; a real MedGemma eval is executed as an **authorship-independent stress test** (not external validation) |
| **Claim discipline** | Association, **not** causation or prevention | Benchmark 100% is in-sample, **not** a deployment guarantee; 18 urgent notes support no model ranking |
| **Target venue** | *Annals of Epidemiology* (SCIE; Elsevier; ₩0 subscription route) | *Biomedical Signal Processing and Control*, BSPC (Elsevier; ₩0 subscription route), after JAMIA and JBI desk rejections |

**In one line:** *Paper A* reports that perceived stress is associated more
strongly with the tinnitus **symptom** than with better-ear hearing loss, without
claiming causation or absence of a threshold association; *Paper B* builds and
evaluates a **safety contract** for the rare, dangerous acute case hidden among
common benign "stress-related" tinnitus presentations.

## How the two papers relate

- **Paper A supplies the clinical motivation.** Because "stress-related tinnitus"
  is common and usually benign, the dangerous case is the **rare acute
  presentation hiding among many benign ones**. A cross-sectional association
  cannot justify dismissing measured, acute, or asymmetric hearing loss as
  "just stress."
- **Paper B supplies the safeguard.** It is the executed, results-bearing version
  of STARS's prospective safety component: a deterministic red-flag floor + a
  measurement showing that residual risk lies in extraction (not the rules), which
  motivates human-in-the-loop verification in a future clinical workflow study.

They are **complementary, not overlapping**: Paper A is *why it matters*, Paper B
is *how to make it safe*.

---

## Repository layout

| Folder | What it contains |
|--------|------------------|
| `paper/`   | **Paper A (STARS)** — LaTeX manuscript (sections, bibliography, tables, TikZ figures), standalone title page, supplement, STROBE checklist, cover letter, submission checklist, and compiled PDFs: the empirical stress–tinnitus–threshold survey study. |
| `paper02/` | **Paper B (SAFE-EAR)** — LaTeX manuscript, online supplement, auto-generated result tables, result JSONs, TRIPOD+AI and TRIPOD-LLM checklists, cover letter, title page, graphical abstract, highlights, journal-selection note, submission checklist, contribution audit, and compiled PDFs: the deterministic referral-safety layer, open benchmark, and the executed MedGemma evaluation. |
| `code/`    | Reproducible pipeline shared by both papers: survey-weighted KNHANES/NHANES analysis (Paper A) and the red-flag safety layer, open benchmark, extractors, MedGemma runner, and evaluation harness (Paper B), with tests. See `code/notebooks/` for the free-GPU MedGemma reproduction notebook. |
| `ppt/`     | English and Korean presentation decks (`pptxgenjs` source scripts + built `.pptx`). |

---

## Building the manuscripts

Requires a TeX Live/TinyTeX installation (`pdflatex`; `paper02/build.sh` falls back
to `tectonic` for `main.pdf` only).

```bash
bash paper/build_all.sh     # Paper A: main.pdf, main_blinded.pdf, supplement.pdf, title_page.pdf
(cd paper && bash build.sh) # Paper A: main.pdf only
bash paper02/build.sh       # Paper B: main.pdf, supplement.pdf, main_blinded.pdf + overfull/undefined-ref check
# Masked build by hand (\BLIND toggle), e.g. for Paper A:
cd paper && pdflatex -jobname=main_blinded "\def\BLIND{}\input{main.tex}"
```

Paper A main text is ~2,680 words (Annals limit 3,000; 199-word abstract).
Paper B limits are tracked in `paper02/BSPC_SUBMISSION_CHECKLIST.md`. Re-check
each journal's Guide for Authors at submission time.

## Running the code

Python ≥ 3.10; dependencies are in `code/requirements.txt` (`transformers`,
`accelerate` and `torch` are only needed to run MedGemma). Raw KNHANES/NHANES
files are never committed (`code/data/` is git-ignored); everything else runs on
synthetic data or the archived JSONs. Full instructions, including how to obtain
the survey data, are in [`code/README.md`](code/README.md).

```bash
cd code
pip install -r requirements.txt
python src/run_pipeline.py --config config/study_config.yaml   # synthetic smoke test; temporary output only
python src/run_redflag_eval.py --out ../paper02/outputs/redflag_eval.json --latex-dir ../paper02/tables
python src/run_supplementary_analysis.py                       # Paper B supplementary analyses
python -m pytest -q src                                        # unit tests
```

Configuration lives in `code/config/` (`study_config.yaml`, `knhanes_mapping.yaml`,
`contract_extension_spec.yaml`). `run_llm_eval.py` accepts a Hugging Face token
via `--hf-token` for the gated MedGemma checkpoint; the free-GPU reproduction is
`code/notebooks/medgemma_eval_colab.ipynb`.
