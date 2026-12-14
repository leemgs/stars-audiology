# Running the MedGemma evaluation on a free GPU

The SAFE-EAR harness (`code/src/run_llm_eval.py`) scores an **actual open medical
LLM (MedGemma)** on the same prespecified benchmark, schema-to-feature adapter,
and metrics as the rule-based references. The model is a gated, GPU-dependent
download, so it cannot run in the restricted CI sandbox — but it runs fine on a
**free** GPU.

## Fastest path: `medgemma_eval_colab.ipynb`

1. Open the notebook in **Google Colab** (`File → Upload notebook`, or push to a
   Gist and use *Open in Colab*) or **Kaggle Notebooks**.
2. Select a **GPU** runtime. A free **T4 (16 GB)** is enough for
   `google/medgemma-4b-it` (~8 GB in bf16).
3. Accept the MedGemma license once at
   <https://huggingface.co/google/medgemma-4b-it> (free) and create a read token
   at <https://huggingface.co/settings/tokens>.
4. `Run all`. The final cells print `llm_extractor_eval.json` (including
   `run_metadata`) and offer the result files for download.
5. Paste that JSON back into the Claude chat — Claude inserts the measured
   MedGemma row into the paper and finalizes it.

The notebook installs deps, logs in to Hugging Face, clones this repo, runs

```
python run_llm_eval.py --extractor rule_v1,rule_v2,medgemma \
    --model google/medgemma-4b-it --out /content/llm_extractor_eval.json
```

and shows the result. Optionally set `REVISION` in the run cell to a Hugging Face
commit hash to pin the checkpoint (`--revision`). Decoding is greedy (deterministic); the 37-note benchmark
takes a few minutes on a T4.

## Other free options

- **Kaggle Notebooks** — 30 GPU-hours/week free (T4×2 or P100). Same steps; the
  notebook already falls back to the working directory for the output path.
- **Hugging Face Spaces** (free CPU, or a short community-GPU grant) — clone the
  repo and run the same command; CPU works for the 4B model but is slow.
- **Lightning AI Studio / Paperspace free tiers** — any environment with a
  ~16 GB GPU and internet to Hugging Face works.

## What comes back

`llm_extractor_eval.json` contains, for each extractor, the field-level metrics
(macro P/R/F1, document-exact match, urgency-changing error rate, run
consistency) and the end-to-end red-flag recall/specificity with Wilson CIs and a
per-category breakdown — the numbers the manuscript needs for the MedGemma row.
Because MedGemma is developed independently of this benchmark's cue lists, its
end-to-end recall is an extractor-independent check on the rule-based results.

## Version and environment record

Every run of `run_llm_eval.py` now writes a `run_metadata` block into the output
JSON, and the notebook also saves `pip_freeze.txt`. Together they record:

- UTC timestamp, Python version, platform;
- versions of `torch`, `transformers`, `accelerate`, `huggingface_hub`,
  `tokenizers`, `safetensors`, `numpy` (`null` if not installed);
- GPU name, compute capability, memory and CUDA version (`cuda_available: false`
  on CPU-only runs);
- the code commit (and whether the working tree was dirty);
- for each loaded model (`model_load`): the requested `--revision`, the
  **resolved checkpoint commit hash** that transformers actually loaded, the
  pipeline task, dtype, `max_new_tokens` and `do_sample=false`.

The Hugging Face token is never recorded. If no model was loaded (for example
MedGemma was skipped), `model_load` is empty, which the notebook flags.

The MedGemma result reported in the manuscript (14/18 red-flag cases) was produced
before this record existed, so its checkpoint revision, library versions and GPU
are unknown. A new run is therefore a *replication* run: report it next to the
original number and state any difference, rather than replacing it.
