# 監査側のファイル（`docs/audit_class_number_one_v4.md` 用、2027-01-01）

対象は PDF `ju_class_number_one.pdf`（18 ページ、SHA-256 `f48e97b6429aea4010df347d69e125958e73db7f68fa3340785a7bc73a35db6e`）です。
比べたソースは commit a0d656c の `paper/class_number_one.tex` と `.bib`、数値の基準は commit b6c092c です。
スクリプトは、リポジトリのプログラム（`relations/`、`kernel2/`、`k53pipe/` など）を使わずに書きました。
検査は `assert` を使わず、結果を表示して不一致を数えます。浮動小数による計算は照合で、証明ではありません。
PDF そのもの、Chakkour–Kim の原稿、Miller の論文の文字は、このフォルダに置いていません。

| ファイル | 内容 |
|---|---|
| `pdf_layout.txt`、`pdf_raw.txt` | 対象の PDF を `pdftotext -layout` と `pdftotext` で文字にしたもの |
| `out_sha256_pdf.txt` | 対象の PDF の SHA-256（作業用の写しと、アップロードされたファイル） |
| `scripts/compare_words.py`、`out_compare_words_pdf_vs_a0d656c.txt` | 対象の PDF と、a0d656c を `/tmp` で `latexmk -pdf` でコンパイルした PDF の、単語の単位の比較（違う箇所は 82 個） |
| `scripts/numbers_compare.py`、`out_numbers_compare_b6c092c_a0d656c.txt` | b6c092c と a0d656c の tex の、本文の数と表の行の比較 |
| `scripts/check_arith.py`、`out_check_arith.txt` | 小さな算術：生成元、2 個の例のノルム（中国剰余定理による整数の計算）、第 7 節の $t$ と位数、命題 6.4 と表 5、§1 の範囲の文、表 3（浮動小数）、Minkowski の上界（浮動小数）、$\psi(1)$、完全分解する素数の個数、公開リポジトリの写しの 8 個の証明書から表 2 の数。18 秒、不一致 0 |
| `out_check_nmdet_records.txt` | 公開リポジトリの写しの `records/k53`、`records/k59` の整数 $\operatorname{Nm}(\det C_i)$ の桁数と最大公約数（計算のセルの出力。スクリプトのファイルはなく、コードは下に記す） |
| `scripts/check_citations.py`、`out_check_citations.txt` | PDF の本文で引かれるラベルと文献表のラベル（27 個ずつ。`qq` は数式を拾ったもの） |
| `scripts/check_layout.py`、`out_check_layout.txt` | 本文の幅の外に出る語、リンクの注釈、参照先の数。対象の PDF と、a0d656c の pdfLaTeX の PDF |

実行のしかた：

```sh
python3 scripts/compare_words.py ju_class_number_one.pdf /tmp/build_a0/class_number_one.pdf
git show b6c092c:paper/class_number_one.tex > /tmp/b6.tex
python3 scripts/numbers_compare.py /tmp/b6.tex paper/class_number_one.tex
python3 scripts/check_arith.py /path/to/class-number-one      # numpy が要る
python3 scripts/check_citations.py pdf_raw.txt
python3 scripts/check_layout.py ju_class_number_one.pdf
```

`check_arith.py` と、`records/` の整数の確認は、Claude Science の計算のセルで実行しました（run_yr9qk4tdxbcadtb3h246esy1db、run_tyjfgy59156kb4tys3cjjsxyfw）。
`records/` の整数の確認は、各ファイルの 200 桁以上の整数を読み、桁数を数え、2 個の最大公約数を `math.gcd` で求めただけのものです。

このフォルダの外で見たもの（写しは置いていない）：

- 公開リポジトリの手元の写し `class-number-one`（commit 3c5a21f）：`sha256sum -c SHA256SUMS`（655 行が OK）、README、CITATION.cff、`records/`、`checks/`、`step2/friedman/out/`。
- Chakkour–Kim の原稿（アップロードされた PDF、8 ページ）。
- Miller, J. Number Theory 150 (2015) の出版版（利用者の Dropbox の `/Weberの類数問題/Miller2015JNT.pdf` の文字。読み取りだけ）。
- arXiv:2612.04342v1 の abs と PDF（WebFetch。返ってきたのは 2026-12-15 に取得された写し）。
- 対象の PDF の 18 ページの画像（`pdftoppm -r 80 -png`、`/tmp` に作成）。
