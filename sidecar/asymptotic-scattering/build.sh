#!/bin/sh
# Build one review document. TEX_LOCK is optional on an independent machine.
set -eu
case "${1:-}" in
  paper-zh|paper-en|significance-zh|significance-en) target=$1 ;;
  *) printf '%s\n' 'usage: sh build.sh <paper-zh|paper-en|significance-zh|significance-en>' >&2; exit 2 ;;
esac
cd "$(dirname "$0")"
mkdir -p .aux output/pdf
export SOURCE_DATE_EPOCH=1797033600 FORCE_SOURCE_DATE=1 TZ=UTC
set -- latexmk -xelatex -outdir=.aux -auxdir=.aux -interaction=nonstopmode -halt-on-error -file-line-error "$target.tex"
if [ -n "${TEX_LOCK:-}" ]; then
    /usr/bin/lockf -k "$TEX_LOCK" /usr/bin/nice -n 12 "$@"
else
    "$@"
fi
if grep -En '(^!|LaTeX Error:|Missing character:|[Oo]verfull |undefined (references|citations)|multiply defined|Warning: (Citation|Reference) .+ undefined|destination with the same identifier|has been referenced but does not exist)' ".aux/$target.log"; then
    printf '%s\n' 'Review the diagnostics before replacing the PDF.' >&2
    exit 1
fi
cp ".aux/$target.pdf" "output/pdf/$target.pdf"
