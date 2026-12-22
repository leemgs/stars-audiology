#!/usr/bin/env bash
set -euo pipefail
pdflatex -interaction=nonstopmode main.tex
bibtex main || true
pdflatex -interaction=nonstopmode main.tex
pdflatex -interaction=nonstopmode main.tex
cp main.pdf STARS_Annals_of_Epidemiology_manuscript_v1.0.pdf
