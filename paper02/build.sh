#!/usr/bin/env bash
# Build every Paper B artefact and check the result:
#   main.pdf           normal build (author details, repository URL, STARS name)
#   main_blinded.pdf   masked build (\BLIND: author, CRediT, URL and companion
#                      study name withheld) for venues that ask for anonymity
#   supplement.pdf     online-only supplement (Tables S1-S4)
#
# Requires pdflatex (TeX Live/TinyTeX, `tlmgr install` on demand) or, for the
# normal build only, tectonic.
#
#   bash build.sh
#
# Fails on a LaTeX error, and reports overfull boxes and unresolved references
# at the end, so a rebuild cannot silently ship a broken PDF.
set -euo pipefail
cd "$(dirname "$0")"

logdir=$(mktemp -d)
trap 'rm -rf "$logdir"' EXIT

if ! command -v pdflatex >/dev/null 2>&1; then
  echo "pdflatex not found: building main.pdf with tectonic (blinded and" >&2
  echo "supplement builds need pdflatex)." >&2
  tectonic -o . main.tex
  exit 0
fi

# build <jobname> <logfile> [pdflatex args...]; three passes resolve refs.
build() {
  local job=$1 log=$2
  shift 2
  for _ in 1 2 3; do
    if ! pdflatex -interaction=nonstopmode -halt-on-error "$@" >"$logdir/$log" 2>&1; then
      echo "FAILED: $job (see $job.log)" >&2
      tail -20 "$logdir/$log" >&2
      exit 1
    fi
  done
}

build main main.log main.tex
build supplement supplement.log supplement.tex
build main_blinded main_blinded.log -jobname=main_blinded '\def\BLIND{}\input{main.tex}'

status=0
for log in main.log supplement.log main_blinded.log; do
  [ -f "$log" ] || continue
  overfull=$(grep -c 'Overfull \\hbox' "$log" || true)
  undef=$(grep -ci 'undefined' "$log" || true)
  printf '%-18s overfull=%s unresolved=%s\n' "$log" "$overfull" "$undef"
  [ "$overfull" = "0" ] && [ "$undef" = "0" ] || status=1
done

python3 - <<'PY'
import pathlib
try:
    import pymupdf
except ImportError:
    raise SystemExit(0)
for name in ("main.pdf", "main_blinded.pdf", "supplement.pdf"):
    path = pathlib.Path(name)
    if path.exists():
        print(f"{name:18} {pymupdf.open(path).page_count} pages")
PY

exit "$status"
