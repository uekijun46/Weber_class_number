# 監査 `paper/class_number_one.tex`（第 1 稿、2026-12-23）の監査側のスクリプト

報告は `docs/audit_class_number_one.md`。ここにあるのは監査側が書いたスクリプトとその出力で、既存のファイルは変えていない。
どのスクリプトも検査を `assert` で書かず、合わない項目を数えて最後に表示し、終了コードで返す。

| ファイル | 内容 | 時間 |
|---|---|---|
| `check_arith.py`、`check_arith_out.txt` | 生成元 $g$、判別式の指数、$\log\mathrm{rd}$、閾値 $t$、位数、表 5（`tab:ell`）と表 1 の最後の列、$f\ge2$ の個数（528、422、89）、系 1.2 の一覧、$58\cdot2^{47}<2^{53}$、$\psi(1)$、負の項の和の丸め | 約 10 秒 |
| `check_primes.py`、`check_primes_out.txt` | 自前の篩による素数の個数：完全分解素数（$k_{23}$、$k_{29}$、$k_{7^2}$、$k_{3^4}$、$k_{31}$、$k_{53}$、$k_{59}$、$k_{5^3}$）、$Y_0$、$T$ の外の最小の完全分解素数（$m=31,\dots,47$）、$\ell\equiv1 \pmod m$ の個数、完全分解しない素数の個数。`--big` で $10^9$ を超える範囲も数える | `--big` で約 50 秒 |
| `check_certs.py`、`check_certs_out.txt` | 証明書（元の一覧）から読み取れる表 2 の数：$r$、$|T|$、$|c|$ の最大、台の大きさの範囲、$T$ が $Y$ 未満の完全分解素数を全部含むこと、SHA-256。ノルム、$J_q$、ピボット、行列式は計算し直していない | 約 10 秒 |
| `check_index.py`、`check_index_out.txt` | 補題 6.1 の数値の確認（浮動小数、50 桁）：$\mathrm{Reg}(C)=\sqrt D\prod_{\chi\ne1}|L(1,\chi)|$ を $n=1,2,3,4$ の 6 個の体で。導手ごとの指標の個数も数える | 約 2 秒 |
| `check_units.py`、`check_units_out.txt` | 補題 6.2、6.3 の自前の実装（対象の書き方どおり）。$m\le47$ の表 5 の全部の $\ell$、$m=5^3$ の 89 個、$m=59$ の 422 個、$m=53$ の 528 個（`--all`）、$\ell\equiv1 \pmod m$ の各 40 個で補題 6.2 と 6.3 の条件が一致すること、$m=59$、$\ell=4013$ | `--all` で約 1 分 |
| `check_k59_bound.py`、`check_k59_bound_out.txt` | $m=59$ の表 4 の行の浮動小数による計算し直し（mpmath、`kernel2/` を使わない）：$hR$、$G_{\mathcal M}^\psi$、$\zeta_K(2\sigma)$、$g$ の負の部分の最大。証明ではない | 約 20 分 |
| `check_k59_far.py`、`check_k59_far_out.txt` | 同じく $m=59$：$N(\mathfrak a)\ge10^{89.658}$ の範囲（$A_2$、$\sigma_2=51/100$）の点での値。証明ではない | 約 3 分 |
| `out_psi1/R_k*_psi1.txt` | リポジトリの `kernel2/bound.py`（監査側のプログラムではない）を $\psi=1$ で $m=31,\dots,47$ に回した出力。$g$ の符号や単調性についての主張を使わない上界 | 各 2〜3 分 |

## 再現

```sh
pip install -r requirements.txt
REPO=$(git rev-parse --show-toplevel); cd $REPO
python3 audit/class_number_one/check_arith.py
python3 audit/class_number_one/check_primes.py --big
python3 audit/class_number_one/check_index.py
python3 audit/class_number_one/check_units.py --all
python3 audit/class_number_one/check_k59_bound.py
python3 audit/class_number_one/check_k59_far.py
# 証明書：k_53、k_{5^3} はデータのブランチ（origin/k53-data、origin/k125-data）から git show で読む。
# k_59 の証明書は置かれていないので作り直す（約 1 分）：
D=/tmp/k59; mkdir -p $D/rels
for i in 1 2 3 4 5 6 7 8; do git show origin/k59-data:k59data/rels_r$i.pkl.gz | gunzip > $D/rels/rels_r$i.pkl; done
(cd $D && python3 $REPO/k59/merge_dedupe.py merged.pkl rels/rels_*.pkl && python3 $REPO/k53pipe/fexport.py 59 cert59.txt merged.pkl --stats)
python3 audit/class_number_one/check_certs.py --k59 $D/cert59.txt
# kernel2/bound.py を psi = 1 で（出力は audit/class_number_one/out_psi1/ に保存したもの）：
for a in "31 first_layers/k31_1/span_primes.txt" "37 relations/k37_1/span_primes.txt" "41 relations/k41_1/span_primes.txt" \
         "43 relations/k43_1/span_primes.txt" "47 relations/k47_1/span_primes2.txt"; do set -- $a; python3 kernel2/bound.py $1 $2 "1"; done
```

`merge_dedupe.py` と `fexport.py` はリポジトリのプログラム（探索側）で、監査側のものではない。作り直した証明書の SHA-256 は
`509a5e1e…8c32`（対象の第 8 節と一致）、`fexport.py` の表示は「2-core 111590 行、イデアルの確かめで 14268 行が落ち、最後に 69863 行」。
