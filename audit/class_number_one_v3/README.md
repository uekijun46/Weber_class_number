# 監査 v3 の作業ファイル（統合ノート、b6c092c）

報告は `docs/audit_class_number_one_v3.md`。ここにあるのは監査側が書いたスクリプトと出力だけで、`paper/tools/` は使っていない。

- `frozen/`：監査の対象（b6c092c）と比較の基準（a764126）の写し。監査側は変えていない。
- `scripts/math_compare.py`：2 つの版の英語版で、ラベルつきの環境の本文、証明、別行立ての式、表の行、行内の数式、数を比べる（数の中の `\,` は取り除く）。出力 `out_math_compare_en.txt`。
- `scripts/compare_en_ja.py`：英語版と日本語版のラベル、引用（省略可能な引数つき）、cref、eqref、別行立ての式、行内の数式、`\texttt`、URL、環境、数式の外の数を比べ、未定義の cref と .bib にない引用を探す。出力 `out_compare_en_ja_b6c092c.txt`（対象）、`out_compare_en_ja_a764126.txt`（基準）。
- `scripts/check_numbers.py`：変更された箇所の数（試した範囲と $B_m$、表 `tab:ell` の $m\in\{31,\dots,47\}$ の個数、命題 `prop:ell` の証明の位数の場合分け、表 `tab:joint` の説明の 1000849 と 3187489、系の一覧）。出力 `out_check_numbers.txt`。$m=59$ の $T$ は `k59-data` の `k59cert/dense/primes.txt` を `work/k59_primes.txt` に写して使った。
- `scripts/check_k53_T.py`：$m=53$ の $T$（`k53-data` の `k53cert/run_47643229987/k53-tlist/primes.txt`、`work/k53_primes.txt` に写した）から、$T$ に属さない最小の完全分解する素数（6835883）。出力 `out_check_k53_T.txt`。
- `scripts/check_thinspace.py`：桁区切り `\,` の置き方。出力 `out_check_thinspace.txt`。
- `work/`：比較用の中間ファイル（区切りを取り除いた tex、英語版の diff、PDF の文字、lindiv.tex の写し）。

python3、sympy 1.14 を使った。どれも数秒で終わる。
