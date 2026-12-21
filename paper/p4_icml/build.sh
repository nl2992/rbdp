#!/bin/sh
# Build the ICML 2027 submission.
set -e
cd "$(dirname "$0")"
latexmk -pdf -file-line-error -interaction=nonstopmode -halt-on-error main.tex
