# 第 1 layer 5 個の類数 1(Grantham–Smith の方法、GRH なし)

2026-12-04。未査読。ノートは `paper/first_layers.tex`(英語、第 1 稿)。独立監査は `docs/audit_first_layers.md`。

旧ノート `paper/k49_k81.tex` は「Miller の結果だけで、新しいアイディアなしにどこまでできたか」の記録なので、ここの結果は入れない。

## 主張

$p\in\{31,37,41,43,47\}$ について、$h(k_p)=1$(GRH を仮定しない)。

## 方法

1. Friedman の恒等式 $R=4\sum_{\mathfrak{a}\ \text{単項}}g_p(N\mathfrak{a}^2/D)$($D=p^{2(p-1)}$)。単項と分かっている素イデアルの積全体 $M$ の上の和 $G_M$ を Mellin 積分で厳密に計算し、$M$ の外の単項イデアルの負の項を $\sup|g(x^2/D)|x^{2\sigma}\cdot\zeta_K(2\sigma)$ で抑える(重み $g$ の形は Grantham–Smith の Theorem A.1)。類数公式 $hR=\sqrt D\,r_K/2^{p-1}$ と合わせて $h<B$。
2. 階数定理(Masley–van der Linden):$\ell\mid h$ なら $\ell^f\mid h$($f$ は $\ell$ の $\bmod p$ での位数)。$\ell^f<B$ の奇素数 $\ell\ne p$ を円単数の判定(`lindiv/README.md` の補題 U の $n=1$ 版)で除く。$\ell=p$ は岩澤の定理、$\ell=2$ は $2^f\ge B$ か Ichimura–Nakajima(2010、$p<500$ で円分 $\mathbb{Z}_p$ 拡大の類群の 2 部分は自明)。

単項と分かっている完全分解素数の集合:

| 体 | ファイル | 個数 |
|---|---|---|
| $k_{31}$ | `first_layers/k31_1/span_primes.txt`(新しい証明書 `span_cert.txt`) | 2,498($10^6$ 未満の全部) |
| $k_{37}$ | `relations/k37_1/span_primes.txt` | 3,832 |
| $k_{41}$ | `relations/k41_1/span_primes.txt` | 4,434 |
| $k_{43}$ | `relations/k43_1/span_primes.txt` | 3,528 |
| $k_{47}$ | `relations/k47_1/span_primes2.txt` | 9,154 |

## 結果(`out/`)

| 体 | $G_M$ | 負の項の上界 | $hR$ | $h<B$ | 除いた奇素数 $\ell$ |
|---|---|---|---|---|---|
| $k_{31}$ | $3.47155\cdot10^{31}$ | $4.44\cdot10^{28}$ | $6.17366\cdot10^{34}$ | $445.158$ | 3 個 |
| $k_{37}$ | $9.81475\cdot10^{39}$ | $9.39\cdot10^{37}$ | $4.17279\cdot10^{44}$ | $10731.548$ | 38 個 |
| $k_{41}$ | $1.44328\cdot10^{46}$ | $3.68\cdot10^{44}$ | $3.77395\cdot10^{51}$ | $67081.618$ | 167 個 |
| $k_{43}$ | $3.34982\cdot10^{50}$ | $3.81\cdot10^{48}$ | $8.88866\cdot10^{55}$ | $67100.600$ | 166 個 |
| $k_{47}$ | $1.66905\cdot10^{57}$ | $1.91\cdot10^{55}$ | $9.66585\cdot10^{62}$ | $146459.914$ | 294 個 |

## プログラム

- `gfun.py`:重み $g_n$ の区間。留数(冪級数)と直線上の積分の 2 通り。
- `gsk.py p primes_file [c]`:$hR$、$G_M$、$Y_0$、$N_1$、負の項の上界、$h$ の上界。Arb の区間演算(精度 160 ビット)。`c` を省くと浮動小数の鞍点で選ぶ(積分の値は $c$ によらない)。
- `lu1.py p B`:$\ell^f<B$ の奇素数 $\ell\ne p$ をすべて列挙し、円単数の判定を行う。`R` の素数性は FLINT の証明つき判定。
- `xcheck.py`:$G_M$ の浮動小数による別の実装(10 桁一致)。
- `index_check.py`:円単数の regulator と $hR$ の比が $2^{p-1}$ であること($p=31,37,43$)。
- `friedman_check.py`:Friedman の恒等式の正規化($k_5$、$k_7$ で全イデアルの和と $hR$ が 15 桁一致。時間がかかる)。
- `lu_control.py`:判定の対照実験(導手 313 の 3 次体、類数 7 で $\ell=7$ が不合格になる)。

依存:python-flint 0.9 以上、mpmath、numpy、scipy、sympy(`lu_control.py` のみ)。

## $k_{31}$ の証明書

- 探索:`relations/span_search.py 31 w J:j 1e6 1e9 OUT`、$w=3,\dots,8$(約 $2\cdot10^8$ 個の元)。大きい素数を含まない関係式 80,599 個から 25,000 個を無作為に取り、`relations/span_export.py` で `k31_1/span_cert.txt`(24,689 行)にした。
- 検証:`cd relations && python3 -O span.py ../first_layers/k31_1/span_cert.txt --rows 1000,1000000 --core 60`。最大公約数 31(岩澤の定理により合格)。出力は `k31_1/span_output.txt`。既定の `--rows 4,400 --core 120` では行を捨てすぎて行列式が全部 0 になる。

## 届かなかったもの

`claude/gs_first_layers.md`(プロジェクトの文書)に記録。$k_{5^3}$ と $k_{53}$ 以降は、単項性の証明書が壁。$k_{53}$ の関係式の探索(大きい素数を $10^{10}$ 未満で 3 個まで)は閉じた集合ができなかった。
