#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
for dir in JSP-*/; do
  (cd "$dir"; pdflatex -interaction=nonstopmode -halt-on-error Essay.tex >build.log
    grep -q 'Output written on Essay.pdf (3 pages,' build.log
    if grep -q Overfull build.log; then echo "Overflow in $dir"; exit 1; fi)
done
