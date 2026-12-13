#!/bin/bash
# Auditor's rebuild of paper/k125.tex (latexmk -pdf) and paper/k125_ja.tex (lualatex 3 times) from the commit given as $1
# (default bf91f90), in a temporary directory, and comparison with the PDFs committed in the same commit:
# page counts, the text of every page (pdftotext -layout), warnings in the logs.  Also builds k125_ja.tex without
# \RequirePackage{fix-cm} to see what fix-cm changes.   bash build_check.sh REPO [REV] [TMPDIR]
set -u
REPO=${1:-.}; REV=${2:-bf91f90}; T=${3:-/tmp/claude-0/B2x/build_check}
rm -rf "$T"; mkdir -p "$T/en" "$T/ja" "$T/ja_nofix"
git -C "$REPO" show $REV:paper/k125.tex > "$T/en/k125.tex"
git -C "$REPO" show $REV:paper/k125_ja.tex > "$T/ja/k125_ja.tex"
git -C "$REPO" show $REV:paper/k125.pdf > "$T/com_en.pdf"
git -C "$REPO" show $REV:paper/k125_ja.pdf > "$T/com_ja.pdf"
sed 's/^\\RequirePackage{fix-cm}.*$//' "$T/ja/k125_ja.tex" > "$T/ja_nofix/k125_ja.tex"
(cd "$T/en" && latexmk -pdf -interaction=nonstopmode k125.tex > latexmk.out 2>&1; echo "EN latexmk exit status $?")
for d in ja ja_nofix; do
  (cd "$T/$d" && for i in 1 2 3; do lualatex -interaction=nonstopmode k125_ja.tex > run$i.out 2>&1; echo "$d lualatex run $i exit status $?, warnings in log: $(grep -c 'Warning' k125_ja.log)"; done)
done
echo "--- EN log: warnings, overfull/underfull"
grep -n 'Warning\|Overfull\|Underfull' "$T/en/k125.log" | grep -v infwarerr
echo "--- JA log (with fix-cm): warnings, overfull/underfull"
grep -n 'Warning\|Overfull\|Underfull' "$T/ja/k125_ja.log" | grep -v infwarerr
echo "--- JA log (without fix-cm): warnings"
grep -n 'Warning' "$T/ja_nofix/k125_ja.log" | grep -v infwarerr
echo "--- pages"
for f in "$T/com_en.pdf" "$T/en/k125.pdf" "$T/com_ja.pdf" "$T/ja/k125_ja.pdf" "$T/ja_nofix/k125_ja.pdf"; do echo "$(basename $(dirname $f))/$(basename $f): $(pdfinfo $f | grep Pages | tr -s ' ')"; done
echo "--- text of the committed PDF vs the rebuilt PDF (pdftotext -layout; empty diff = identical)"
pdftotext -layout "$T/com_en.pdf" "$T/c_en.txt"; pdftotext -layout "$T/en/k125.pdf" "$T/b_en.txt"
pdftotext -layout "$T/com_ja.pdf" "$T/c_ja.txt"; pdftotext -layout "$T/ja/k125_ja.pdf" "$T/b_ja.txt"
echo "EN: $(diff "$T/c_en.txt" "$T/b_en.txt" | wc -l) differing lines"; echo "JA: $(diff "$T/c_ja.txt" "$T/b_ja.txt" | wc -l) differing lines"
echo "--- table of contents of the rebuilt EN PDF"
sed -n '/Contents/,/References/p' "$T/b_en.txt"
echo "--- table of contents of the rebuilt JA PDF"
sed -n '/目次/,/参考文献/p' "$T/b_ja.txt" | head -25
echo "--- JA with vs without fix-cm: pages and number of differing text lines"
pdftotext -layout "$T/ja_nofix/k125_ja.pdf" "$T/n_ja.txt"; echo "$(diff "$T/n_ja.txt" "$T/b_ja.txt" | grep -c '^[<>]') differing lines (line breaks)"
