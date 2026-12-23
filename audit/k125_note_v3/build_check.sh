#!/bin/bash
# Audit of the third draft of paper/k125.tex: rebuild of the English note (latexmk -pdf) and of the Japanese note
# (lualatex, 3 runs) from the working tree, in a temporary directory, and comparison with the committed PDFs
# (page counts and the text of all pages by pdftotext -layout).  The files under paper/ are only read.
#   bash build_check.sh REPO TMPDIR
set -u
REPO=${1:-../..}; T=${2:-/tmp/k125_note_v3_build}
rm -rf "$T"; mkdir -p "$T/en" "$T/ja"
cp "$REPO/paper/k125.tex" "$T/en/"; cp "$REPO/paper/k125_ja.tex" "$T/ja/"
echo "sha256 of the sources and of the committed PDFs:"
(cd "$REPO/paper" && sha256sum k125.tex k125_ja.tex k125.pdf k125_ja.pdf)
(cd "$T/en" && latexmk -pdf -interaction=nonstopmode k125.tex > latexmk.out 2>&1; echo "EN latexmk exit status $?")
(cd "$T/ja" && for i in 1 2 3; do lualatex -interaction=nonstopmode k125_ja.tex > run$i.out 2>&1
   echo "JA lualatex run $i exit status $?, lines with 'Warning' in the log: $(grep -c 'Warning' k125_ja.log)"; done)
echo "--- EN log: warnings, overfull, underfull, undefined"
grep -n 'Warning\|Overfull\|Underfull\|undefined' "$T/en/k125.log" | grep -v infwarerr
echo "--- JA log after run 3: warnings, overfull, underfull, undefined"
grep -n 'Warning\|Overfull\|Underfull\|undefined' "$T/ja/k125_ja.log" | grep -v infwarerr
echo "--- pages (committed, rebuilt)"
for f in "$REPO/paper/k125.pdf" "$T/en/k125.pdf" "$REPO/paper/k125_ja.pdf" "$T/ja/k125_ja.pdf"; do
  echo "$f: $(pdfinfo "$f" | grep Pages | tr -s ' ')"; done
pdftotext -layout "$REPO/paper/k125.pdf" "$T/c_en.txt"; pdftotext -layout "$T/en/k125.pdf" "$T/b_en.txt"
pdftotext -layout "$REPO/paper/k125_ja.pdf" "$T/c_ja.txt"; pdftotext -layout "$T/ja/k125_ja.pdf" "$T/b_ja.txt"
echo "--- text of the committed PDF and of the rebuilt PDF (pdftotext -layout): number of differing lines"
echo "EN: $(diff "$T/c_en.txt" "$T/b_en.txt" | grep -c '^[<>]')"; echo "JA: $(diff "$T/c_ja.txt" "$T/b_ja.txt" | grep -c '^[<>]')"
echo "--- table of contents of the rebuilt EN PDF"
sed -n '/Contents/,/References/p' "$T/b_en.txt"
echo "--- table of contents of the rebuilt JA PDF"
sed -n '/目次/,/参考文献/p' "$T/b_ja.txt" | head -20
echo "--- numbers of the labels (sections, statements, equations) in the two .aux files"
grep -o '^\\newlabel{[^@}]*}{{[^}]*}' "$T/en/k125.aux" | sed 's/\\newlabel{\([^}]*\)}{{\([^}]*\)}/\1 \2/' > "$T/lab_en.txt"
grep -o '^\\newlabel{[^@}]*}{{[^}]*}' "$T/ja/k125_ja.aux" | sed 's/\\newlabel{\([^}]*\)}{{\([^}]*\)}/\1 \2/' > "$T/lab_ja.txt"
tr '\n' ';' < "$T/lab_en.txt"; echo
if diff "$T/lab_en.txt" "$T/lab_ja.txt" > /dev/null; then echo "label -> number: identical in EN and JA ($(wc -l < "$T/lab_en.txt") labels, same order)"
else echo "label -> number: DIFFERENT"; diff "$T/lab_en.txt" "$T/lab_ja.txt"; fi
