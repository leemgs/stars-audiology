# paper02 — SAFE-EAR (companion paper B)

**A Deterministic Referral-Safety Contract for Medical-LLM Extraction of
Time-Critical Otologic Symptoms: An Open Benchmark Evaluation.**

This is the **companion paper** to the STARS survey study in [`../paper/`](../paper).
STARS reports the empirical finding (in a cross-sectional analysis, perceived stress
was associated more strongly with the tinnitus symptom than with the audiometric threshold) and specifies a prospective AI/safety
component; **this paper develops that safety/extraction component with real
results** on an open benchmark, and targets the *Journal of the American Medical
Informatics Association* (JAMIA) — a SCIE-indexed venue that is free to publish in
via its standard (non-open-access) route — rather than an audiology journal.
The manuscript follows JAMIA's *Research and Applications* format (structured
abstract, ICMJE/Vancouver numbered references). Its limits were verified against
the live Instructions to Authors on 2026-12-17: 4,000 words of main text, a
250-word structured abstract, at most 4 tables and 6 figures, unlimited
references, double-spaced, and no charge on the standard subscription route
(open access is optional). See `SUBMISSION_CHECKLIST.md` for the item-by-item
compliance table and the four title-page fields the author must still fill.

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
- **Still prospective:** evaluation on **real** clinical free text (rather than the
  open benchmark) needs IRB-approved, deidentified data; larger MedGemma variants
  and few-shot prompting remain to be tested.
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
python src/make_paper_tables.py      # composes the multi-run tables (Table 2,
                                     # Supplementary Tables S2 and S4)
```

`make_paper_tables.py` runs last: it reads the archived result JSONs and composes
the tables that need more than one run (the three-system by-category table and
the per-feature and probe tables). It never calls a model, so every cell in those
tables traces to a stored run.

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
instead of overwriting them.

No local GPU? Open the turnkey **free-GPU notebook**
[`code/notebooks/medgemma_eval_colab.ipynb`](../code/notebooks/medgemma_eval_colab.ipynb)
(Colab/Kaggle free-tier T4 is enough for the 4B model).

Benchmark and code: `code/src/redflag_benchmark.py`, `safety.py`,
`llm_extract.py`, `llm_medgemma.py`, `run_redflag_eval.py`,
`run_extraction_eval.py`, `run_llm_eval.py`.

## Build the PDFs

```bash
cd paper02 && bash build.sh
```

`build.sh` writes `main.pdf` (16 pp), `main_blinded.pdf` (masked) and
`supplement.pdf` (4 pp), then reports overfull boxes and unresolved references
for each; it exits non-zero if any are found. With only tectonic available it
builds `main.pdf` alone.

| File | What |
|------|------|
| `main.tex` | Self-contained manuscript (inline bibliography) |
| `supplement.tex` | Online-only supplement: S1 operational rules, S2 per-feature metrics for all three systems, S3 extraction prompt and schema, S4 post hoc historical-context probe |
| `cover_letter.md` | Cover letter for JAMIA |
| `CONTRIBUTION_AUDIT.md` | Evidence/claim boundary and prioritized next validation study |
| `SUBMISSION_CHECKLIST.md` | Final portal checks and scientific risks that still require new data |
| `tables/`  | Auto-generated result tables (`\input` by `main.tex`) |
| `outputs/` | Result JSONs produced by the evaluation scripts |

## Masked (anonymized) build

`paper02/main_blinded.pdf` is built with the `\BLIND` toggle (title-page block,
author block, corresponding-author and CRediT lines, repository URL and the
companion-study name are withheld). `build.sh` rebuilds it with
`pdflatex -jobname=main_blinded "\def\BLIND{}\input{main.tex}"`. JAMIA's
instructions state no masked-submission requirement, so upload it only if the
journal or an editor asks; `main.pdf` is the submission build. The masked PDF has
been scanned for the author name, affiliation, e-mail, ORCID, repository URL and
companion-study name and contains none of them.
