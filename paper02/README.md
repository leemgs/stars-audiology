# paper02 — SAFE-EAR (companion paper B)

**A Deterministic Referral-Safety Contract for Medical-LLM Extraction of
Time-Critical Otologic Symptoms: An Open Benchmark Evaluation.**

This is the **companion paper** to the STARS survey study in [`../paper/`](../paper).
STARS reports the empirical finding (in a cross-sectional analysis, perceived stress
was associated more strongly with the tinnitus symptom than with the audiometric threshold) and specifies a prospective AI/safety
component; **this paper develops that safety/extraction component with real
results** on an open benchmark. It was submitted to the ***Journal of Biomedical
Informatics* (JBI)** — an Elsevier SCIE-indexed methodology journal that is free
to publish in via its standard (non-open-access) subscription route — on
2026-12-22 (manuscript number **JBI-26-4966**, Original Research, subscription
route ₩0) after the
previous target (JAMIA, `amiajnl-2026-021972`) declined the manuscript without
external review on 2026-12-22. The manuscript follows JBI's Research Paper
format: structured abstract (Objective / Methods / Results / Conclusion),
numbered square-bracket references in order of first citation, Statement of
Significance, and a dedicated generative-AI declaration section before the
reference list. Limits were verified against the live JBI Guide for Authors on
2026-12-22: 6,000 words of body text, a 300-word structured abstract, at most 8
figures and tables, a graphical abstract, and no charge on the subscription
route (open access is optional). See `SUBMISSION_CHECKLIST.md` for the
item-by-item compliance table and `JOURNAL_SELECTION.md` for the verified
comparison of zero-fee SCIE candidates.

## What is real here (and what is prospective)

- **Real results — deterministic layer:** a guideline-informed red-flag safety
  layer on a 71-case open benchmark (rule coverage **100%** recall / 0%
  over-referral). End-to-end safety is dominated by *extraction*, and the
  benchmark *discriminates* it.
- **Real results — an actual open medical LLM (MedGemma):** `google/medgemma-4b-it`
  was scored through the *same* harness and adapter as the rule-based references
  (deterministic decoding, run on a free-tier GPU). End-to-end red-flag recall
  spans **naive 56% → MedGemma-4b-it 78%** (14/18; specificity **100%**) **→ tuned
  100%** on identical cases; MedGemma macro-F1 **0.75**, urgency-changing error
  **10.8%**, run-consistency **1.00**. Because MedGemma never authored the
  benchmark nor saw its cue lists, **its 78% is independent of the two
  rule-extractor implementations**. This reduces implementation circularity but
  is not external validation: cases, labels, schema, and adapter remain
  author-defined. The 4/18 misses motivate, but do not validate, clinician
  verification in a future workflow study.
- **Real results — rigor package (added in the JBI revision):**
  - exhaustive verification of the monotone-override contract over all 256
    feature vectors (decision consistency, gate override for arbitrary model
    outputs, monotonicity, rule-order invariance);
  - exact Clopper–Pearson 95% CIs alongside Wilson CIs (Supplementary Table S5);
  - paired exact McNemar test for rule v1 vs v2 (`p = 0.109`; underpowered);
  - case-level bootstrap 95% CIs for rule-based macro-F1 (v1 0.55–0.87; v2
    0.87–0.98);
  - leave-one-rule-out ablation and a combined-rule design ablation
    (Supplementary Table S6);
  - post hoc v2 component ablation and clause-scoped v2c design probe
    (Table 6; v2c 18/18 recall, 19/19 specificity, 4/4 on historical probes);
  - failure-mode decomposition by feature and category (Supplementary Table S7);
  - illustrative prevalence arithmetic, explicitly not a prevalence estimate
    (Supplementary Table S8);
  - a generic `contract.py` engine and an explicitly unevaluated BE-FAST stroke
    extension spec (`code/config/contract_extension_spec.yaml`).
- **Still prospective:** evaluation on **real** clinical free text (rather than the
  open benchmark) needs IRB-approved, deidentified data; larger MedGemma variants
  and few-shot prompting remain to be tested; the staged clinical-translation
  roadmap (Phases 1–3) is not evaluated.
- **No patient data:** every benchmark case is author-curated or synthetic.

## Reproduce the results

From `../code/` — the rule-based references and unit tests run anywhere (no GPU):

```bash
python src/run_redflag_eval.py \
    --out ../paper02/outputs/redflag_eval.json \
    --latex-dir ../paper02/tables
python src/run_extraction_eval.py \
    --out ../paper02/outputs/extraction_eval.json \
    --latex ../paper02/tables/table_extraction.tex
python src/test_safety.py            # deterministic-layer unit tests
python src/test_llm_medgemma.py      # full LLM path, validated without weights
python src/make_paper_tables.py      # composes the multi-run tables (Table 3,
                                     # Supplementary Tables S2 and S4)
python src/run_supplementary_analysis.py   # exact CIs, ablations, failure modes,
                                           # bootstrap, prevalence, contract check
python -m pytest -q src               # full test suite (30 tests)
```

`make_paper_tables.py` runs before `run_supplementary_analysis.py`: it reads the
archived result JSONs and composes the tables that need more than one run (the
three-system by-category table and the per-feature and probe tables). It never
calls a model, so every cell in those tables traces to a stored run.
`run_supplementary_analysis.py` reads the archived JSONs and recomputes the
deterministic rule-based predictions; it writes
`outputs/supplementary_analysis.json` and tables S5–S8 plus the main ablation
table. The rule-based evaluation JSONs were verified to reproduce bit-for-bit.

Reproduce the **MedGemma** row (needs a GPU + accepted MedGemma license + `HF_TOKEN`):

```bash
python src/run_llm_eval.py --extractor rule_v1,rule_v2,medgemma \
    --model google/medgemma-4b-it \
    --out ../paper02/outputs/llm_extractor_eval.json \
    --latex ../paper02/tables/table_llm_compare.tex
```

The runner also supports two ungated compact-model controls through the same
prompt, parser, adapter, and metrics:

```bash
python src/run_llm_eval.py --extractor qwen,smollm \
    --out ../paper02/outputs/compact_llm_eval.json \
    --latex ../paper02/tables/table_compact_llm.tex
```

The registered checkpoints are `Qwen/Qwen2.5-0.5B-Instruct` and
`HuggingFaceTB/SmolLM2-360M-Instruct`. They are executable extensions, not
manuscript results unless the weights are actually run; this avoids filling a
comparison table with inferred or invented values.

Each run now stores a `run_metadata` block in the output JSON (library versions,
GPU, resolved checkpoint commit, decoding settings, code commit; never the token).
The reported MedGemma result (14/18) predates this record, so a rerun is a
*replication*: write it to a different `--out` path (for example
`--out ../paper02/outputs/llm_extractor_eval_rerun.json`), optionally pin the
weights with `--revision <commit>`, and compare it with the reported numbers
instead of overwriting them. Because the archived run stores aggregate metrics
only, case-level MedGemma predictions are unavailable (disclosed in the
manuscript); a rerun with the current runner retains a `case_level` audit trail.

No local GPU? Open the turnkey **free-GPU notebook**
[`code/notebooks/medgemma_eval_colab.ipynb`](../code/notebooks/medgemma_eval_colab.ipynb)
(Colab/Kaggle free-tier T4 is enough for the 4B model).

Benchmark and code: `code/src/redflag_benchmark.py`, `safety.py`, `contract.py`,
`contract_variants.py`, `llm_extract.py`, `llm_medgemma.py`,
`run_redflag_eval.py`, `run_extraction_eval.py`, `run_llm_eval.py`,
`run_supplementary_analysis.py`.

## Build the PDFs

```bash
cd paper02 && bash build.sh
```

`build.sh` writes `main.pdf` (25 pp), `main_blinded.pdf` (masked, 25 pp) and
`supplement.pdf` (8 pp), then reports overfull boxes and unresolved references
for each; it exits non-zero if any are found. With only tectonic available it
builds `main.pdf` alone. Also compile the standalone title page and cover
letter with `pdflatex title_page.tex` / `pdflatex cover_letter.tex`, and build
the graphical abstract with `python3 make_graphical_abstract.py`.

| File | What |
|------|------|
| `main.tex` | JBI-format manuscript (inline bibliography, ordered by first citation, DOIs) |
| `supplement.tex` | Online-only supplement: Tables S1–S8 |
| `cover_letter.md` / `cover_letter.pdf` | JBI cover letter |
| `title_page.tex` / `title_page.pdf` | Standalone title page |
| `graphical_abstract.png` / `.pdf` | Required graphical abstract (1600×900 px) |
| `highlights.txt` | Optional highlights (5 bullets ≤85 chars) |
| `checklists/TRIPOD-AI_checklist.md` | TRIPOD+AI item-by-item checklist |
| `checklists/TRIPOD-LLM_checklist.md` | TRIPOD-LLM item-by-item checklist |
| `CONTRIBUTION_AUDIT.md` | Evidence/claim boundary and prioritized next validation study |
| `SUBMISSION_CHECKLIST.md` | JBI compliance table, portal actions, scientific risks |
| `JOURNAL_SELECTION.md` | Verified zero-fee SCIE journal comparison (official URLs) |
| `tables/`  | Auto-generated result tables (`\input` by `main.tex` / `supplement.tex`) |
| `outputs/` | Archived result JSONs + `supplementary_analysis.json` |

## Masked (anonymized) build

JBI uses **single anonymized review**, so `main.pdf` (author details visible) is
the submission build; `main_blinded.pdf` is kept only in case a venue or editor
asks for anonymity. It is built with the `\BLIND` toggle (title-page block,
author block, corresponding-author and CRediT lines, repository URL and the
companion-study name are withheld) via
`pdflatex -jobname=main_blinded "\def\BLIND{}\input{main.tex}"`. The masked PDF
has been scanned for the author name, affiliation, e-mail, ORCID, repository URL
and companion-study name and contains none of them.
