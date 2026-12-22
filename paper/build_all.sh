#!/usr/bin/env bash
# Build all Paper A artifacts:
#   main.pdf (full), main_blinded.pdf (optional double-anonymized review),
#   supplement.pdf, title_page.pdf
# Requires pdflatex on PATH (TeX Live / TinyTeX).
set -euo pipefail
cd "$(dirname "$0")"

# Main manuscript (manual thebibliography; bibtex is not needed)
pdflatex -interaction=nonstopmode main.tex >/dev/null
pdflatex -interaction=nonstopmode main.tex >/dev/null
pdflatex -interaction=nonstopmode main.tex >/dev/null

# Blinded build in its own jobname so main.pdf/main.aux stay intact
for _ in 1 2 3; do
  pdflatex -interaction=nonstopmode -jobname=main_blinded \
    "\def\BLIND{}\input{main.tex}" >/dev/null
done

# Supplement and standalone title page
pdflatex -interaction=nonstopmode supplement.tex >/dev/null
pdflatex -interaction=nonstopmode supplement.tex >/dev/null
pdflatex -interaction=nonstopmode title_page.tex >/dev/null
pdflatex -interaction=nonstopmode title_page.tex >/dev/null

cp main.pdf STARS_Annals_of_Epidemiology_manuscript_v1.0.pdf
echo "Built main.pdf, main_blinded.pdf, supplement.pdf, title_page.pdf"
