# Building the STARS manuscript (`main.tex`)

This folder holds the LaTeX source for the STARS manuscript targeted at the
*Annals of Epidemiology* (Elsevier, Original Article). `main.tex` is the root document; it
`\input`s every section (`sections/`) and table (`tables/`), and draws the one
figure (DAG) inline with **TikZ** (no external image files).

## TL;DR

```bash
cd paper
./build.sh          # runs pdflatex -> bibtex -> pdflatex x2, then copies the PDF
```

Output: `main.pdf` (also copied to `STARS_Annals_of_Epidemiology_manuscript_v1.0.pdf`).

## What you need

A full TeX distribution — **TeX Live 2021 or newer** (or MacTeX, which bundles
TeX Live). MiKTeX works too and will fetch packages on demand. The document
uses only mainstream packages, all shipped with a *full* TeX Live install:

`geometry`, `lmodern`, `setspace`, `booktabs`, `longtable`, `array`,
`graphicx`, `hyperref`, `amsmath`, `authblk`, `natbib`, `lineno`, `enumitem`,
`xcolor`, `microtype`, `url`, `fontenc`, `inputenc`, `tikz` (with the
`shapes.geometric`, `arrows.meta`, `positioning`, `fit`, `backgrounds`
libraries), and `fancyhdr`.

Install a full TeX Live so no package is missing mid-build:

| Platform | Command |
|----------|---------|
| Debian/Ubuntu | `sudo apt-get install texlive-full` |
| Fedora | `sudo dnf install texlive-scheme-full` |
| macOS | `brew install --cask mactex` (or the smaller `basictex` + `tlmgr install ...`) |
| Windows | Install TeX Live or MiKTeX from their official installers |

Check the toolchain is on your `PATH`:

```bash
pdflatex --version
bibtex   --version
```

## How to build

### Option A — the provided script (recommended)

```bash
cd paper
./build.sh
```

`build.sh` runs the standard four-pass LaTeX sequence:

```
pdflatex main.tex   # 1st pass: writes .aux (labels, citations)
bibtex   main       # resolves \cite keys
pdflatex main.tex   # 2nd pass: pulls in the bibliography
pdflatex main.tex   # 3rd pass: settles all cross-references / page numbers
```

The multiple passes are required so that `\ref`, `\citep`, line numbers, and the
running head resolve correctly. It finishes by copying `main.pdf` to the
versioned filename.

### Option B — `latexmk` (handles the passes for you)

```bash
cd paper
latexmk -pdf main.tex      # runs as many passes as needed
latexmk -c                 # optional: clean aux files (keeps the PDF)
```

### Option C — Overleaf / no local install

Upload the **entire `paper/` folder** (preserving the `sections/` and `tables/`
subfolders) to a new Overleaf project, set **`main.tex`** as the main document,
and set the compiler to **pdfLaTeX**. It builds as-is.

### Option D — Docker (reproducible, no host install)

```bash
cd paper
docker run --rm -v "$PWD":/work -w /work texlive/texlive:latest ./build.sh
```

### Optional blinded build

**Annals of Epidemiology uses single-anonymized review** (the reviewer knows the
author's name). A blinded copy (`main_blinded.pdf`) can still be produced if a
journal or editor asks for one: it is built with the `\ifblind` toggle and
suppresses the author block, corresponding-author/CRediT identities, and
repository URL. A non-anonymized title page is in `title_page.tex`.
(full original AJA masked-review notes are retained in
`AJA_GUIDELINE_VERIFICATION.md` for the record).

If double-anonymized review is requested, submit **two** things: a
non-anonymized **title page** and an **anonymized manuscript**.

- **Title page** — compile the standalone `title_page.tex` (authors,
  affiliations, corresponding author, CRediT, ORCID slots, funding, conflicts,
  AI-use disclosure):
  ```bash
  pdflatex title_page.tex
  ```
- **Anonymized manuscript** — build `main.tex` with the blinding toggle on. It
  suppresses the author block, the corresponding-author/CRediT identities, and
  the repository URLs:
  ```bash
  pdflatex -interaction=nonstopmode -jobname=main_blinded "\def\BLIND{}\input{main.tex}"
  pdflatex -interaction=nonstopmode -jobname=main_blinded "\def\BLIND{}\input{main.tex}"
  pdflatex -interaction=nonstopmode -jobname=main_blinded "\def\BLIND{}\input{main.tex}"
  ```
  (`-jobname=main_blinded` writes `main_blinded.pdf` without overwriting
  `main.pdf`; the manual `thebibliography` needs no bibtex pass.)
  The normal `./build.sh` (no `\def\BLIND{}`) still produces the full,
  non-anonymized PDF — the toggle defaults to off.

  The current manuscript body contains no unguarded author or institutional identifiers
  and no identity-revealing self-citations. The toggle suppresses the remaining author
  block, contribution identities, corresponding-author details, and repository
  URL. Re-run the masking audit after any substantive revision.

### Build all Paper A PDFs

```bash
./build_all.sh   # main.pdf, main_blinded.pdf, supplement.pdf, title_page.pdf
```

### Reporting checklists

The filled STROBE checklist lives in `checklists/STROBE_checklist.md` and maps
each item to the manuscript section that addresses it. Upload it as
Supplementary Material (the Declarations section refers to it). The TRIPOD+AI
checklist belongs to the companion SAFE-EAR paper under `../paper02/`.

## A note on the bibliography

The manuscript renders its reference list from a **manual** `thebibliography`
environment in `sections/references_manual.tex`, numbered in citation order
(`natbib` with `numbers,sort&compress`). The 18 entries are mirrored in
`references.bib`. If a reference changes, edit both files so they do not drift.
The Annals of Epidemiology guide accepts any consistent reference format at
submission and applies its numbered journal style at proof.

## Files at a glance

```
paper/
├── main.tex                 # root document (edit \input order here; \ifblind toggle)
├── title_page.tex           # standalone non-anonymized title page (masked submission)
├── build.sh                 # 4-pass build + copy to versioned PDF
├── build_all.sh             # build main + blinded + supplement + title page
├── references.bib           # BibTeX source (not currently wired in; see above)
├── sections/                # abstract, introduction, methods, results, ...
│   └── references_manual.tex# the reference list actually rendered
├── tables/                  # table_*.tex (all \input from main.tex)
├── checklists/              # filled STROBE reporting checklist
├── ANNALS_GUIDELINE_VERIFICATION.md # Annals rules, fees, 3-journal comparison (2026-12-23)
├── AJA_GUIDELINE_VERIFICATION.md # prior AJA rules record (17 Dec 2026)
├── SUBMISSION_CHECKLIST.md  # Annals of Epidemiology submission readiness checklist
├── highlights.txt           # 5 highlights (<=85 characters each)
└── REVIEW_NOTES.md          # bibliography + manuscript/code consistency audit
```

## Troubleshooting

- **`! LaTeX Error: File 'tikz.sty' not found` (or similar):** your TeX install
  is not the *full* scheme. Install `texlive-full` / `texlive-scheme-full`, or
  `tlmgr install pgf lineno authblk enumitem microtype` for the specific
  missing packages.
- **Cross-references show as `??` or citations as `[?]`:** you did not run
  enough passes. Use `./build.sh` or `latexmk -pdf`, which run all passes.
- **Line numbers / running head look wrong on page 1:** these settle on the
  final pass; rebuild fully rather than running a single `pdflatex`.
