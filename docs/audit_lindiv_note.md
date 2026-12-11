# 独立監査：ノート `paper/lindiv.tex`（英語版）と `paper/lindiv_ja.tex`（日本語版）

日付：2026-12-09。監査者は、ノートを書いた側とは別の Claude。対象は branch `lindiv-p11`、commit 0607876 の `paper/lindiv.tex`（788 行、13 ページ）と `paper/lindiv_ja.tex`（799 行）。既存のファイルの変更、commit、push、branch の切り替え、GitHub Actions の起動はしていない。新しく作ったのは、この報告と `audit/lindiv_note/`（監査側のスクリプトと出力）だけ。

今回の対象は「ノートに書かれた文章そのもの」：作業ノート（`lindiv/README*.md`）を短くまとめる過程で、仮定が落ちたり、証明に穴ができたり、数字が変わったりしていないか。作業ノートと以前の監査報告は読んだが、ノートの各主張は、本文の証明を 1 行ずつ追い、数値で確かめられるものは監査側のスクリプトで確かめた。監査側のスクリプトは `lindiv/` のプログラムを import しない（以前の監査のスクリプト `lindiv/audit*/` も使っていない）。例外は 1 か所で、`check_prop52_terms.py` は `lindiv/cfg/cfg5.txt.gz`、`cfg7.txt.gz`（作業側の配置のファイル）を入力として読む。

番号はノートの番号（Lemma 2.1〜2.3、Definition 2.4、Lemma 3.1、式 (1)、Proposition 3.2、Lemma 3.3、Lemma 4.1〜4.2、Theorem 4.3〜4.4、Lemma 4.5、Theorem 4.6、Lemma 4.7〜4.8、Theorem 4.9、Lemma 4.10〜4.11、Theorem 4.12、Remark 4.13、Theorem 5.1、Proposition 5.2、Theorem 7.1、Remark 7.2）。行番号は `paper/lindiv.tex` のもの。

この文書での言葉：「証明書」は補助素数 $R$ を記録した 1 行（Definition 2.4 の unit certificate の集まり）、「配置」は Proposition 5.2 の $(d,\rho_0,K)$、「検査器」は証明書の構造を確かめるプログラム、「検証器」は Lemma 2.2 の gcd の条件を計算し直すプログラムを指す。

## 0. 結論

- **(A) 主張を壊す誤り：0 件。** Theorem A、Theorem B の主張と、それを支える補題・命題・定理（§2〜§5、§7）の証明に、主張を壊す誤りは見つからなかった。定数（$\frac{43}{30}$、$\frac{83}{30}$、$\frac{103}{60}$、$\frac{143}{15}$、$19.1$、$36481$、$\kappa_0=1.2463\ldots$、$6.5\kappa$、$\frac5{16}(H-6.5\kappa)$、$16.21$、$1621^4$、$\kappa_0=1.3104\ldots$、$15.73$、$1573^4$、「$n\ge3s+4$」「$n\ge5s+6$」）は全部、証明の中の式から導き直して合った。Table 2、§6.3、§6.4 の個数、Table 3 の値、密度は、定義から数え直して全部一致した。
- **(B) 直しが要る点：10 件**（§2）。数字の誤り 1 件（Table 1 の「$\ell\ge X$」の列）、定義の落ち 1 件（Proposition 5.2 の「項」）、記録より強い記述 4 件、根拠の書き落とし 2 件、そのほか 2 件。どれも Theorem A、B の正しさには関わらない。
- **(C) 軽い注意：19 件**（§3）。
- 日本語版：数式、数値、ラベル、引用、文献表は英語版と機械的に一致（§5）。訳で意味が動いている所は 1 か所（C17）。「層」は使われていない（「layer」）。

## 1. 確かめたこと

### 1.1 証明の読み直し（手で）

次を 1 行ずつ追った。穴や誤りがあったものは §2、§3 に書く。ここに挙げて指摘のないものは、書かれているとおりに成り立つことを確かめたもの。

- **Lemma 2.1。** (1)：$\eta_n=\pi_n^{\sigma-1}$、$C_n/\{\pm1\}=I_G\cdot\pi_n$、指標和への書き換え（$\prod_{a\equiv b\,(p^{m+1})}(1-\zeta_M^a)=1-\zeta_{p^{m+1}}^b$）、群行列式による $C_n$ の単数基準、類数公式との比較で $[E_n:C_n]=2^{p^n-1}h_n$。$\Delta\ni-1$ なので $\eta_n$ は通常の円単数の 2 乗に当たり、$2^{p^n-1}$ はそこから出る。(2)、(3)：$\ell\ne p$、$\ell$ が奇数であることの使い方、$N_H(C_n)=C_{n-1}$、$n=1$ の場合（$\eta_0=1$）。
- **Lemma 2.2。** $r=\min(n,s)$、$\Phi_{p^n}(X)=\Phi_{p^r}(X^{p^{n-r}})$、$P_i(X^{p^{n-r}})$ の既約性（次数 $fp^{n-s}$ が $\ell$ の $\bmod p^n$ での位数に等しく、因子の個数が合う。$p$ が奇数であることを使う）、「成分が非自明 $\iff q_i(\tau)\eta_n\in\pm E_n^\ell$」（$(X^{p^n}-1)/P_i(X^{p^{n-r}})=q_i(X^{p^{n-r}})$）、$\sum_ja_jd_{j+k}=0$ から $P_i\mid\sum_jd_jX^{-j}$、$X\mapsto X^{-1}$ が $\mathbb{F}_\ell[X]/(X^{p^r}-1)$ の自己同型で $\Phi_{p^r}$ の既約因子を入れ替えること。$(-1)^{(R-1)/\ell}=1$（$R\equiv1 \pmod{2\ell}$）。
- **Lemma 2.3。** $X^0$ の係数の計算。
- **Lemma 3.1。** 鏡映定理の向き（$\chi$ 偶、$\operatorname{rank}A(\chi)\le\operatorname{rank}A(\omega_\ell\chi^{-1})$）、$E_{K'}/E_{K'}^\ell$ の奇部分が $\mu_\ell$ であること（$\zeta_p\notin K'$）、Stickelberger の定理を $K'\subsetneq\mathbb{Q}(\zeta_F)$ に使うこと（一般のアーベル体の形の定理が要る。C3）、$\theta$ が $A(\psi^{-1})$ に $B_{1,\psi}$ で作用すること、$(2-\sigma_2)\theta=\sum_a\lfloor2a/F\rfloor\sigma_a^{-1}$、$\sum_a\psi(a)\lfloor2a/F\rfloor=-\sum_{0<a<F/2}\psi(a)\equiv-S(\chi)$。**「$\ell\nmid2-\psi^{-1}(2)$」に当たる仮定は Lemma 3.1 には要らない**：零化元は積 $(2-\psi^{-1}(2))B_{1,\psi}\equiv-S(\chi)$ そのもので、$S(\chi)\ne0$ ならこれが単数になる（$2-\psi^{-1}(2)\equiv0$ のときは $S(\chi)=0$ になって判定が使えないだけ）。この点が要るのは Theorem 5.1 の側で、そこには「$\chi(2)\ne1$」が書かれている。
- **式 (1)、Proposition 3.2、Lemma 3.3。** $\mathbb{F}_\ell[X]/(P_i(X^{p^{n-s}}))$ が $\mathbb{F}_\ell[Y]/(P_i)$ 上 $1,X,\dots,X^{p^{n-s}-1}$ を基底に持つことからの同値。$2N\ge n+1$ と $N\ge s$ の使い方、$m\mapsto D$ の全単射、$a<F/2\iff u\le U$ または（$u=U+1$ かつ $x_\delta<p^N/2$）。Lemma 3.3 の $\delta=1$ の項、$\delta=-1$ の項（$y_{-1}=\Pi-y_1$、$h_{-1}=1-h_1$、$e_{-1}=-e_1$、$E_{-1}=p^s-1-E_1$）、符号、$Y^{(2U+3)e_1}=1$。
- **§4.1（$p=5$）。** $V_\Pi$ の形と $V_\Pi=\Pi^{-1}V_1(y/\Pi,\cdot)$、Lemma 4.1（イデアル $\ell\mathfrak{q}^N\bar{\mathfrak{q}}^s$、正方格子、被覆半径、円板）、Lemma 4.2（差の式と、$5^s$ 乗根の個数による数え上げ）、Theorem 4.3（$n_5$ の不等式と Lemma 4.1 の仮定の同値、$b=v^{-1}$、$e_1=1$、$e_\iota=\iota^{-1}$、$5^s$ 乗で $Y$ の冪が消えること、「両辺は別々に動かせる引数に依存する」の段）。この段は正しい：左辺は $(y_1,h_1)$ だけ、右辺は $(y_\iota,h_\iota)$ だけの関数で、Lemma 4.1 により 4 個の値の組は全部実現されるので、左辺は定数になる。
- **§4.2（$p=7$）。** $(u,w)\mapsto-w+u\zeta_3$ とノルム $Q$、$\Lambda=\ell\cdot7^s\cdot\mathfrak{q}^{n+1-s}$（ノルム $a^2$）、六角格子の被覆半径 $a/\sqrt3$、$u^2,w^2,(u+w)^2\le\frac43Q$ から $\kappa=2a/3$、$D$ の範囲、除かれる集合の測度 $4\cdot\frac{143}{60}a=\frac{143}{15}a<9.54a<9.55a\le H$、2 点目、仮定の確認。$7^N\ge19.1a\iff100\cdot7^{n+1-3s}\ge36481\ell^2$（$191^2=36481$）、$\ell\ge3$ から $7^{n+1-3s}\ge3283>7^4$ で $n\ge3s+4$。
- **§4.3（$p=11$）。** Lemma 4.7：$\Lambda$ が $\sigma$ で安定、指数 $M^3\cdot11^s\cdot\ell^4=c^4$、$W_1\oplus W_2$、単数 $1+\zeta_5+\zeta_5^4$ の絶対値 $\varphi^{\pm1}$、作用素ノルム $\le\sqrt\varphi\,c$、$A_4$ の被覆半径 $\sqrt{6/5}$、$|x_i|\le(2/\sqrt5)\|x\|$、$\kappa_0^2=24\varphi/25$。Lemma 4.8：$13\kappa_0=16.2022<16.21$、$D_0$ の範囲、$\sum_iu_i=M$、$\frac H2-\frac{D_0}8-\kappa-|D_i|\ge\frac5{16}(H-6.5\kappa)$（$T=3\kappa+\theta$ を代入して確かめた）、$I_1\subset(0,M)$。「as in the proof of Lemma 4.5」で省かれた部分（$\tilde x_i=\omega^i\tilde\alpha\bmod M$、$E$、$h$、$y$、$e$ の一致、$-\delta$）は、Lemma 4.5 の該当部分がそのまま通ることを確かめた。Theorem 4.9：$(16.21\cdot3)^4=5.59\cdot10^6>11^6$ から $n\ge5s+6$。
- **§4.4（$p=13$）。** $\omega^4\equiv\omega^2-1$、$\tau$ が $V$、$\Gamma$、$\Lambda$ を保つこと、$1+\zeta_{12}$ が単数で絶対値の比が $2+\sqrt3$、$\Gamma\cong A_2\oplus A_2$、射影の長さ $\sqrt{2/3}$、$\kappa_0=1.31042$。Lemma 4.11：$12\kappa_0=15.725<15.73$、目標 $u$ が $x^*+V$ に入ること、座標 1、3、5（$H/3-\kappa>\kappa$）、座標 2、4（$\frac H2>\frac T4+\frac{9\kappa}4=3\kappa+\frac\theta4$）。「The rest of the proof is as for Lemma 4.8」で省かれた部分も通る。Theorem 4.12：$10^8\cdot13^6=4.827\cdot10^{14}<1573^4\cdot3^4=4.959\cdot10^{14}$。
- **Remark 4.13 の算術。** $((p-1)p^s\ell/2)^{\varphi(p-1)}$ から、$p=7$ で $9\ell^2$（こちらは $364.81\ell^2$、比 $40.5$、$\log_7$ で $1.90$）、$p=11$ で $625\ell^4$（比 $110.5$、$1.96$）、$p=13$ で $1296\ell^4$（比 $47.2$、$1.50$）、$p=5$、$s=f=1$、$|S^*|=5$ で $100\ell^2$、こちらは約 $40\ell^2$。Horie–Horie の原論文は今回読めなかった（§6）。
- **Theorem 5.1。** ノートの証明は概略なので、引用先の `lindiv/README_cauchy.md` §1 の証明を 1 行ずつ追った：$1/(1-z)=-\frac1M\sum kz^k$、Gauss 和、$\sum_a\psi(a)(a\bmod\ell)=0$、$\Lambda(\chi)\equiv-\tau(\bar\chi_0)B_{1,\psi}$、$2-\psi^{-1}(2)\equiv2(1-\bar\chi(2))$、$1+p^N$ の上の和、$\tau$ についての和、$F_v(-c)=F_v(c)$、$\Psi$ への書き換え。誤りは見つからなかった。ノートの概略は、この証明の筋と合っている。
- **Proposition 5.2。** $[\mathbb{F}_\ell(t_1):\mathbb{F}_\ell(\theta')]=p^u$、行ごとの消滅、分母 $p^sd_\eta(t-y_\gamma)$、$G$ の零点の数え上げ（$K\le\ell$、$K-c\ge c$、部分分数の一意性）。証明は完結している。ただし「項」の定義に落ちがある（B3）。条件 (1)〜(4) は、`README_cauchy.md` §3 と `cfg_check.py` の `check_cfg` の検査（$u\ge1$、$0<K\le\ell$、$\ell\nmid d$、行が $[0,p^u)$、$K\ge2c$、行に項のある種類で $\ell\nmid d_\eta$、位数 1 の極、行の剛性）と、B3 の点を除いて同じ。
- **§6.1 の組み立て、§7 の Theorem B の証明、Remark 7.2。**

### 1.2 数値での確認（`audit/lindiv_note/`、どれも数分以内）

| スクリプト | 確かめたこと | 結果 |
|---|---|---|
| `check_formula.py` | Proposition 3.2 の閉じた式を、$c_j$ の定義どおりの計算と照合。$p=3,5,7,11,13$ の 26 組の $(\ell,n)$、$(s,f)$ は $(1,1),(1,2),(1,3),(1,4),(1,5),(1,6),(2,1),(2,2),(2,4),(2,5)$ | 3,102 個の $\tilde\alpha$ で全部一致 |
| 同、`check_lemma33_more.py` の実行分 | Lemma 3.3：仮定を満たす組 $(\tilde\alpha,\tilde\alpha')$ を全数探索で見つけ、定義どおりに計算した差を右辺と比べる | 見つかった 160 組（$p=3,5,7$。$p=11,13$ の小さい $n$ では組が存在しない。$p=11,13$ は下の `check_twopoint.py`）で全部一致 |
| `check_twopoint.py` | Lemma 4.5、4.8、4.11 の証明の手順どおり（目標はノートに書かれたとおり）に、自前の LLL と丸めで $D$ と基点を作り、証明の途中の評価、Lemma 3.3 の仮定（全部の $\delta$、整数の演算）、定義どおりの差、$\gcd(\tilde S(\tilde\alpha),\tilde S(\tilde\alpha'),\Phi_{p^s})=1$ を確かめる。$p=7$：$\ell=3,5,13,29,43,97,19$。$p=11$：$3,5,7,23,43,241$。$p=13$：$3,5,7,17,53,79,677$。各 $n=n_p(\ell),n_p(\ell)+1$ | 40 組で全部成立（誤差は $\kappa$ の $0.17$〜$0.80$ 倍） |
| `check_p5.py` | $V_\Pi$ の形、Lemma 4.2 の式、Lemma 4.1（全数列挙、6 組の $(\ell,n)$）、Theorem 4.4 の仮定（$\ell=3,\dots,443$ の 10 個）、Theorem 4.3／4.4／4.6 の結論（$p=5$ の $\ell=3,7,11,13,19,31$ と $p=7$ の $\ell=3,5$ で、$\gcd(\sum c_jX^j,\Phi_{p^n})=1$ と式 (1) の右辺の両方）、式 (1) の同値（小さい layer 20 個。うち 3 個は両辺とも不成立） | 食い違い 0 |
| `check_units.py` | (A) Lemma 2.2、2.3 を $k_{p^n}$（$p=3,5,7$、19 組）で実行：類数 1 と分かっている layer で gcd の条件を満たす $R$ がある。Lemma 2.3 の条件は gcd の条件を導く。$P_i(X^{p^{n-r}})$ の既約性（因子の個数）。(B) 同じ 2 つの判定を、類数が $\ell$ で割れる素数導手の体（導手 313、877 の 3 次体で $\ell=7$、導手 191 の 5 次体で $\ell=11$。類数は表による既知の値で、今回は計算し直していない）に使う。(C) Lemma 2.1 (1) の単数基準の等式（mpmath、30 桁） | (A) 成立。(B) gcd は 8 個の $R$ の全部で非自明、$S(\chi)=0$ となる $\chi$ がある（3 個の体とも）。(C) 4 組で比 $1.0$（$p=3$、$n=1$ では積$/4=0.849287$ で、$\mathbb{Q}(\zeta_9)^+$ の単数基準の既知の値と合う） |
| `check_thm51.py` | Theorem 5.1：$\Psi$ をノートの定義から作り、$\Psi(T)=T\,Q(T^{p^s})$ と、「$\Psi$ が原始 $M$ 乗根で消えない $\Rightarrow$ 全部の $S(\chi)\ne0$」を小さい場合に確かめる（$p=5,7$、27 組。$(5,11,1)$ は両方とも不成立） | 反例 0 |
| `check_prop52_terms.py` | Proposition 5.2 の条件 (1)〜(4) の自前の実装を、作業側の配置 218 個（$\ell\le$ 数十の小さい素数）に使う。結論 $\gcd(Q,\Phi_{p^N})=1$ も直接確かめる | B3 を参照。結論は 218 個とも成立 |
| `counts.py` | Table 2、§6.3、§6.4 の、定義だけから数えられる数（§1.3） | 全部一致 |
| `g_table.py` | Table 3、Theorem B の条件と $(s,f)$ の条件の同値、密度（§1.4） | 全部一致 |
| `heuristic.py`、`heuristic_tailcheck.py` | Table 1（§1.5） | 「$\ell<X$」と最大の項は一致、「$\ell\ge X$」は不一致（B1） |
| `check_certfiles.py` | リポジトリにある証明書（$\ell<10^6$ の 4 個の $p$ と、$p=5$ の $(2,2)$ の類）の構造を、ノートの定義から自前で確かめる（素数の集合、$s$、$f$、$T=n_p(\ell)$、$R\equiv1 \pmod{2\ell p^T}$、$(2\ell p^T)^2>R$、Pocklington の証拠、例外の layer の範囲）。gcd の条件は小さい 26 行（362 個の layer）だけ計算し直した | 問題 0（78,496 行 $\times4$ と 481,719 行）。例外の項は 68、128、70、74、2 個で README と一致 |
| `compare_ja.py` | 日本語版との機械的な照合（§5） | 一致 |

PARI（`gp`、cypari2）は環境になく、入れていない。依頼にあった「`bnfinit` による $h_n$ との整合」は行っていない。代わりに、上の `check_units.py` の (A)（類数 1 が文献で知られている layer）と (B)（類数が表で知られている素数導手の体）で、判定の向きと符号を確かめた。

### 1.3 数字の照合（Table 2、§6.3、§6.4、Abstract、Theorem A／B）

`counts.py` は、$10^8$（$(2,2)$ の類は $2.2\cdot10^8$）までの素数を篩で作り、$s$、$f$、$n_p(\ell)$ をノートの定義から計算する。

| 項目 | ノート | 数え直し |
|---|---|---|
| 素数の個数（$<10^6$、$[10^6,10^7)$、$[10^7,10^8)$、$\ell\ne2,p$） | 78,496、586,081、5,096,876 | 一致 |
| $p=5$、$\ell<10^6$ の layer（$\sum(n_5(\ell)-1)$） | 1,423,020 | 一致 |
| $p=7$、$\ell<10^6$ | 1,422,038 | 一致 |
| $p=11$、$\ell<10^6$、$[10^6,10^7)$ | 2,345,114、20,089,113 | 一致 |
| $p=13$、$\ell<10^6$、$[10^6,10^7)$ | 2,200,893、18,861,055 | 一致 |
| $p=5$、$[10^6,10^7)$：証明書の layer＋配置 | $5{,}214{,}045+7{,}321{,}811$ | 和 12,535,856 が $\sum(n_5-1)$ に一致 |
| $p=5$、$[10^7,10^8)$ | $50{,}299{,}544+73{,}187{,}842$ | 和 123,487,386 が一致 |
| $p=7$、$[10^6,10^7)$ | $4{,}794{,}670+7{,}419{,}682$ | 和 12,214,352 が一致 |
| $p=7$、$[10^7,10^8)$ | $45{,}402{,}640+72{,}360{,}597$ | 和 117,763,237 が一致 |
| Theorem 4.4 が要る素数（$\ell-1\le5^s(5^s-1)$） | 417、926、1,596 | 一致 |
| $p=5$、$(s,f)=(2,2)$、$10^6<\ell<2.2\cdot10^8$ | 481,719 個、12,706,751 layer | 一致（範囲の書き方は B7） |
| $p=7$、$(s,f)=(2,6)$、$10^6<\ell<10^8$ | 232,011 個 | 一致 |

$p=5,7$ の $\ell\ge10^6$ で、layer の合計を証明書と配置に分ける内訳（$n_c(\ell)$ による）は探索の結果なので、数え直していない（証明書がリポジトリにない）。リポジトリの記録（`lindiv/out5c/`、`out5d/`、`out7c/`、`out7d/` の README、`README_cauchy.md` §7）とは一致する。「rechecked」の列と §9 の記述を記録と比べた結果は B5〜B8。

### 1.4 Table 3、Theorem B（`g_table.py`、mpmath 50 桁。数値であって証明済みの不等式ではない）

- Table 3 の値は全部一致：$G(5,\cdot)=375.259,\ 19.372,\ 4.401,\ 13980.218,\ 195446486.13$。$G(7,\cdot)=141701.75,\ 376.43,\ 52.13,\ 7.22,\ 80937988.88$。$G(11,\cdot)=492587.76,\ 189.23,\ 13.76$。$G(13,\cdot)=92809.42,\ 5317.34,\ 304.65,\ 17.45$。
- $G$ の式そのもの：Morisawa–Okazaki の論文の PDF（Numdam）を取得の道具を通して読み、$p=5$ の定数（$5^{3/8}$、$5^{31/125}$、$5^{62/125}$）、$7\le p\le19$ の式、$c=(p-1)p^{s-1}$、$((c+2)/2)!$、全体の $1/f$ 乗、Example 1.6 の $G(5,1,1)\approx3.8\cdot10^2$、Theorem 1.2 (3)（$3\le p\le23$、$\bmod p^2$ の原始根）、Remark 1.7 がノートの記述と合うことを確かめた。PDF の文字の抽出では分数の配置が崩れるので、式の形は Example 1.6 の値（$K_5^4\cdot3!=375.3$）で確かめた。
- Theorem B の条件と $(s,f)$ の条件の同値：$\bmod p^5$ の既約剰余類の全部で、両者の真偽が一致（$p=5,7,11,13$）。
- 密度：$\bmod125$ で $92/100=23/25$、$\bmod343$ で $264/294=44/49$、$\bmod121$ で $90/110=9/11$、$\bmod169$ で $120/156=10/13$。
- 各類で「$\ell\le G$ は Theorem A か §6.4 で覆われる」：$G<X$ となるのは、$p=5$ の $(2,2)$ 以外の全部（$p=7$ の $(2,6)$ は $8.09\cdot10^7<10^8$、$p=11$ の $(1,2)$ は $4.93\cdot10^5<10^7$）。$p=5$ の $(2,2)$ は $G=1.9545\cdot10^8>10^8$ で、$10^8\le\ell\le G$ の 203,144 個の素数は §6.4 の計算（上限 $2.2\cdot10^8$）による。この類の素数は $\ell>601$ なので Theorem 4.3 が使える。
- Remark 7.2：Ichimura–Nakajima (2012) の要旨（J-STAGE）で「$p\le509$ で $h_n/h_0$ はすべての $n\ge1$ で奇数（$K_n=\mathbb{Q}(\zeta_{p^{n+1}})$）」、(2010) の要旨（Springer）で「$p<500$ で $B_\infty$ の類群の 2 部分は自明」を確かめた。完全分岐からノルムが全射になる議論は正しい。

### 1.5 Table 1（`heuristic.py`、浮動小数）

$\sum_\ell\sum_{n\ge n_0}(\varphi(p^n)/d)\ell^{-2d}$（$d$ は $\ell$ の $\bmod p^n$ での位数）と、$-\sum\log\prod_{k\ge2}(1-\ell^{-dk})^{\varphi(p^n)/d}$ の両方を計算した。Miller の式（arXiv:1410.2921 の §4：$\prod_q\prod_j\prod_{k\ge2}(1-q^{-fk})^{\varphi(p^j)/f}$）は ar5iv の本文で確かめた。ノートの式と同じ。

| $p$、layer、$X$ | $\ell<X$（単純な形／$-\log\prod$） | ノート | 最大の項 |
|---|---|---|---|
| $5$、$n\ge4$、$10^8$ | $1.940\cdot10^{-5}$／$1.940\cdot10^{-5}$ | $1.9\cdot10^{-5}$ | $(11251,4)$：$3.95\cdot10^{-6}$、$(62501,6)$：$3.20\cdot10^{-6}$ |
| $7$、$n\ge3$、$10^8$ | $1.897\cdot10^{-4}$／$1.898\cdot10^{-4}$ | $1.9\cdot10^{-4}$ | $(1373,3)$：$1.56\cdot10^{-4}$、$(14407,4)$：$9.9\cdot10^{-6}$ |
| $11$、$n\ge2$、$10^7$ | $8.895\cdot10^{-4}$／$8.914\cdot10^{-4}$ | $8.9\cdot10^{-4}$ | $(3,2)$：$3.73\cdot10^{-4}$、$(727,2)$：$2.08\cdot10^{-4}$、$(2663,3)$：$1.71\cdot10^{-4}$ |
| $13$、$n\ge2$、$10^7$ | $4.392\cdot10^{-4}$／$4.397\cdot10^{-4}$ | $4.4\cdot10^{-4}$ | $(677,2)$：$3.40\cdot10^{-4}$、$(2029,2)$：$3.79\cdot10^{-5}$ |

「$\ell<X$」の列と「最大の項」の列は一致する。「$\ell\ge X$」の列は合わない（B1）。layer の範囲の選び方は B2。

「$\ell\mid h_n/h_{n-1}$ なら $h_n\ge\ell^d$」は正しい：$\ell\ne p$ なので $k_{p^n}$ の類群の $\ell$ 部分の $\Phi_{p^n}$ 成分は $\mathbb{Z}_\ell[\zeta_{p^n}]$ 上の加群で、位数が $h_n/h_{n-1}$ の $\ell$ 部分。剰余体は $\mathbb{F}_{\ell^d}$ なので、自明でなければ位数は $\ell^d$ の倍数。

### 1.6 文献

- 文献表の書誌は、次の出どころで確かめて、誤りは見つからなかった：\[BPR04\]、\[CL84\]、\[FK3\]、\[IN10\]、\[Iw56\]、\[Wa78\]（Miller の論文の文献表）、\[Mi15b\]（arXiv の題名と著者。「J. Number Theory 150 (2015), 47–73」は `docs/literature.md` の記録による）、\[MO\]、\[Ho05\]、\[HH09\]、\[HH12\]、\[IN\]、\[Mo12\]（Numdam にある Morisawa–Okazaki の文献表、IMPAN と J-STAGE のページ）、\[FKM\]（頁 221–226 は Yoshizaki の概説 arXiv:2211.15201 の文献表）。
- 「Weber の問題全体では主な不確かさは第 1 layer にある \[Mi15b\]」：Miller の本文（ar5iv）で、第 1 layer の和の上界が $0.2858$、「Level $>1$」の合計が $0.0154$、高い layer は「relatively small contribution」とあるのを確かめた。合っている。Miller は $p=5$ の和を $j\ge3$ で取り $0.001860$ 未満としている。監査側の計算（$n\ge3$、$\ell<10^8$）は $1.853\cdot10^{-3}$ で、これと合う。
- Miller の Table 1 による既知の類数 1：$B_{5,1}$（Bauer）、$B_{5,2}$（Miller 2014）、$B_{7,1}$（Bauer）、$B_{11,1}$（Miller 2014）、$B_{13,1}$（Miller、同じ論文の Theorem 1.8）。$B_{5,3}$ と $B_{7,2}$ は表にない。
- §8 の帰属と「見つからなかった」の範囲を、`docs/literature.md` と `lindiv/README.md` §8.1 の記録と比べた結果は B9。
- 今日の Web 検索 1 回（$p=5,7$ の小さい $\ell$ の非可除性）では、Theorem A に当たる結果は見つからなかった（出てきたのは Miller、Morisawa–Okazaki、Yoshizaki の概説、Gras の $p$ 有理性の論文、関係のない 2026 年 11 月の arXiv の論文）。これは 1 回の検索で、網羅的な確認ではない。

## 2. (B) 直しが要る点

**B1. Table 1 の「$\ell\ge X$」の列の値が 3〜5 桁小さい（117〜123 行）。**
表の値は $6\cdot10^{-14}$、$5\cdot10^{-14}$、$5\cdot10^{-12}$、$4\cdot10^{-12}$。監査側の計算では、$\ell\ge X$ の寄与は主に $d=1$ の類（$\ell\equiv1 \pmod{p^n}$）から来て、layer 1 個あたり $\int_X^\infty dt/(t^2\log t)\approx5.2\cdot10^{-10}$（$X=10^8$）、$5.9\cdot10^{-9}$（$X=10^7$）。これが $p^n<X$ の layer の個数（8、7、5、5 個）だけある。$X\le\ell<10X$ を素数の列挙で計算し、その先を積分で見積もると、合計は約 $3.8\cdot10^{-9}$（$p=5$）、$4.0\cdot10^{-9}$（$p=7$）、$2.7\cdot10^{-8}$（$p=11$）、$2.1\cdot10^{-8}$（$p=13$）。$p=11,13$ では、$10^7\le\ell<10^8$ の全部の素数についての和を「$\ell<X$」と同じ計算で取り、$2.40\cdot10^{-8}$、$1.77\cdot10^{-8}$ を得た（`heuristic_tailcheck.py`）。表の値はキャプションに書かれた見積もりの方法（layer ごとに $\int_X^\infty dt/(t^2\log t)$）とも合わない。
直し方：列の値を $4\cdot10^{-9}$、$4\cdot10^{-9}$、$3\cdot10^{-8}$、$2\cdot10^{-8}$ に替える（日本語版も）。「ほとんど全部が $\ell<X$ から来る」という本文の主張は変わらない（比は $2\cdot10^{-4}$ 以下）。

**B2. Table 1 の layer の範囲の根拠が書かれていない。$p=5$ の「$n\ge4$」は、ノートのどこにも引用されていない結果に依存する（108 行、120〜121 行）。**
本文は「the layers whose class numbers are not known to us」とだけ書く。$p=5$ で $n=3$ を外すには $h(k_{5^3})=1$ が要るが、これは文献にはなく（Miller の Table 1 は $B_{5,2}$ まで）、ノートは典拠を挙げていない。この branch のリポジトリにも結果はない（`docs/grh.md` §11 は「$k_{5^3}$ は証明書が作れない。新しい類数の結果はない」。`main` には `k125` のワークフローの commit があるが、結果の文書は今回の作業環境にはなく、無条件か GRH を仮定するかも確かめられなかった）。$p=7$ の「$n\ge3$」は \[k49\]（未査読の関連ノート）の $h(k_{7^2})=1$ に依存するが、この箇所では引用されていない。
範囲の取り方で値は大きく変わる：$p=5$ で $n\ge3$ なら $1.85\cdot10^{-3}$（$(251,3)$ の項 $1.59\cdot10^{-3}$ が支配的。Miller の $0.00186$ と同じ）で、表の値の約 100 倍。$p=7$ で $n\ge2$ なら $1.61\cdot10^{-3}$（表の値の約 8 倍）。
直し方：どの layer を既知として外したかと、その典拠・状態を明記する（例：「$h=1$ は $k_5$、$k_{5^2}$、$k_7$、$k_{11}$、$k_{13}$ で知られており \[典拠\]、$k_{7^2}$ は \[k49\]（未査読）、$k_{5^3}$ は \[…\]（未査読、仮定があれば明記）による」）。$k_{5^3}$ の典拠を書けないなら、$p=5$ の行は $n\ge3$（$1.9\cdot10^{-3}$、最大の項 $(251,3)$）にする。両方の値を並べるのが誤解が少ない。

**B3. Proposition 5.2 の「項」の定義に落ちがあり、書かれているままでは、プログラムが検査している条件と違う（610 行、614〜620 行）。**
ノートでは、項は $Q(T_1)$ の和の項（$\ell\nmid b_0(\eta)+p^si$ のもの）と読める。`README_cauchy.md` §3 と `cfg_check.py` は、$\ell\mid b_0(\eta)+p^si$ となる添字 $i$ も形式的に項（列）として数える。ノートの証明（「$t\not\equiv y_\gamma$ となる $t$ で $G(t)=0$」）もこの読み方を使っている。2 つの読み方は条件 (2)、(3)、(4) で違いが出る。監査側の実装で作業側の配置 218 個を調べると、形式的な読み方では 218 個とも条件を満たし、ノートの文面どおりの読み方では 19 個が満たさない（例：$(p,\ell,n)=(5,3,3)$、$(d,\rho_0,K)=(1,21,2)$）。結論（$\Psi(\zeta)\ne0$）は 218 個とも直接確かめて成立しており、命題そのものは正しい。
直し方：610 行の後に「Here every index $0\le i<\ell$ is counted, including those with $\ell\mid b_0(\eta)+p^si$, which do not occur in $Q$」に当たる文を入れる。条件 (2) の「index」が $i$ を指すことも書く。

**B4. Theorem 5.1 は証明の概略だけで、概略の中の記号（$F_v$、$v$、$c_1$、$\chi_0$）が定義されておらず、詳細の引用先は日本語の作業ノートである。一方、序文は「we also prove a criterion」と書く（136 行、591〜601 行）。**
$p=5,7$ の $\ell\ge10^6$ では layer の約 6 割がこの定理に依存する（Theorem A の証明の一部）。概略であることは本文に正直に書かれているが、ノートだけでは証明を追えない。引用先の証明（`README_cauchy.md` §1）は今回 1 行ずつ追って、誤りは見つからなかった。
直し方：証明の全文（1 ページ弱）をノートに入れる。入れないなら、序文の「prove」と §9 に「証明は概略で、詳細はリポジトリ」と書き、概略の中の $F_v$、$v$ を定義する。

**B5. §6.2 の「生成プログラムを import しないプログラムで検査する」は、検査器の一部について事実と違う。「すべての layer で gcd の条件を計算し直す」も Table 2 と合わない（651 行）。**
`check_complete.py` は `units2` から、`check_complete3.py` は `units3` から、`params`、`bound`（`n0`）、`pocklington` などを import する。生成プログラムを import しない検査器は `cert_check.py`（$p=5,7$ の $\ell\ge10^6$）だけ。$\ell<10^6$ の 4 個の $p$ は、独立監査の側の自前の実装が全行の構造を確かめている。$p=11,13$ の $[10^6,10^7)$ では、90 個の区間のうち監査側が自前の実装で構造を確かめたのは 4 個で、残りの 86 個の構造（$s$、$f$、$n_p(\ell)$、$R$ の素数性）は `check_complete3.py` だけによる（検証器 `h_verify.py` は $R$ の素数性を見ない）。今回、`counts.py` で $\sum(n_p(\ell)-1)$ と $n_p$ の最大値がこの範囲の記録と一致すること、`check_certfiles.py` で $\ell<10^6$ の全行が自前の実装と一致することは確かめたので、結論を疑う理由は見つかっていない。
また「another, written independently, recomputes the gcd condition of Lemma 2.2 for every layer」は、Table 2 の「sample」「$90\,\%$」「$92\,\%$」と合わない。
直し方：「構造の検査器のうち `cert_check.py` は生成プログラムを import しない。`check_complete3.py` は $s$、$f$、$n_p$、素数判定を生成プログラムと共有し、その範囲は独立監査の実装が（どこまで）確かめた」と書く。後半は「for the layers listed in Table 2」にする。

**B6. Table 2 の $p=7$、$[10^6,10^7)$ の「all」は、18 個の layer について記録より強い（668 行）。**
$\ell=3376853$（$s=8$）の $24\le n\le41$ の 18 個の layer は、証明書の円単数の条件を生成側の実装でしか計算していない（`lindiv/out7c/README.md`）。結論は、監査側が見つけた配置（`out7c/extra_cfg_3376853.txt`）で別に確かめてある。
直し方：表に注を付ける（「all but 18 layers of $\ell=3376853$, for which the conclusion was confirmed by configurations」）。

**B7. §6.4 の $p=5$、$(s,f)=(2,2)$ の類の計算について、確認の状態が書かれていない。個数の書き方も不正確（684 行、§9）。**
Theorem B (1) は、この類の $10^8\le\ell\le G(5,2,2)$ の素数 203,144 個について、Theorem A ではなくこの計算だけに依存する。記録（`docs/audit_lindiv_p7.md` §3.7）では、全行の構造は監査側が確かめ、円単数の条件を別の実装で計算し直したのは無作為な 14,240 行と例外の項のある 2 行（約 3 %）。Table 2 にも §9 にもこの計算が現れない。今回、構造は全 481,719 行を自前の実装で確かめ直した（問題 0）が、gcd の条件は計算し直していない。
また「all such primes $\ell<2.2\cdot10^8$ ($481{,}719$ primes and $12{,}706{,}751$ layers)」の個数は $10^6<\ell<2.2\cdot10^8$ のもの（$10^6$ 未満の 3,143 個は Theorem A の証明書に入っている）。
直し方：範囲を「$10^6<\ell<2.2\cdot10^8$」と書き、Table 2 に行を足すか §9 に「構造は全行、条件の計算し直しは約 3 % の抜き取り」と書く。全行の計算し直しは `README.md` §9 の速度（1 素数 10 ミリ秒）なら 2 コアで 1 時間前後の見込みで、行う価値がある（長時間ジョブではないが、利用者の判断）。

**B8. 序文の Verification の「each part of the mathematics and each computation was then checked by separate AI instances」は、§9 と記録より強い（147 行）。**
記録では：(i) $p=5$ の $[10^7,10^8)$ は独立監査を別には受けていない（§9 には書いてある）。(ii) $p=7$ の $[10^7,10^8)$ と $p=11,13$ の $[10^6,10^7)$ は、監査側が自前の実装で計算し直したのは 45 個の区間のうち 3 個、2 個ずつで、残りは Actions のログの合格の記録による。§9 の「independent audit」の定義（a reimplementation of the computations を含む）は、これらの範囲では一部の区間にしか当たらない。(iii) B7 の類。(iv) §7（Theorem B）のうち $p=11,13$ の部分は、以前の監査が「依頼により深くは扱っていない」としている（`docs/audit_lindiv_p11.md` §1.8）。今回の監査で Table 3 の値、同値、密度は確かめた。(v) §9 の箇条書きに §4.2（$p=7$ の 2 点の補題。`docs/audit_lindiv_p7.md` が扱った）と §7 がない。
直し方：序文を「were checked … to the extent described in Section 9」のように弱め、§9 に (ii)〜(v) を書く。

**B9. §8 の検索の範囲と帰属が、記録と合わない所がある（748 行、750 行、752 行）。**
- 748 行「MathSciNet, the papers citing \[HH09, HH12, MO, FKM\]」：記録（`docs/literature.md` の 2026-11-26 の追記）では、Morisawa–Okazaki 2013（Tohoku）、同 2016、Fukuda–Komatsu III、Fukuda–Komatsu–Morisawa 2014、Horie–Horie 2009 の 5 論文のどれかを引用する 23 件の「題名」を見た。\[HH12\] は入っておらず、\[FK3\] と 2013 年の論文が入っている。見たのは題名だけである。
- 750 行「for $p=5$ and $p=7$ also the class $f=(p-1)/2$ is known \[Ho05, HH09\]」：$f=(p-1)/2$ の類は Horie–Horie (2009) の Theorem 2、3。Horie (2005) は $p=5,7$ の原始根（$f=p-1$）の場合（`lindiv/README.md` §8.1 の表）。\[Ho05\] は前の文（$f=p-1$）に付けるのが正しい。
- 752 行「or by a web search (December 2026)」：$p=11,13$ の $f\ne p-1$ の類についての検索の記録がリポジトリにない（`README_p11.md` §1 は「$f=2,5$ の類が既知かは調べていない」、`README_p13.md` も同じ）。行ったのなら `docs/literature.md` に日付と語句を記録し、README の記述を合わせる。Morisawa–Okazaki の文献表にある Horie (2007, Tohoku 59)、Horie–Horie (2008, Acta Arith. 135)、同 (2010, Abh. 80) は、$p=11,13$ の原始根以外の類がありうる場所なので、見たかどうかを書くとよい（今回は本文を取得できなかった）。

**B10. 序文の $k_{p^n}$ の定義は、$p=2$ では一意でない（65 行）。**
$\mathrm{Gal}(\mathbb{Q}(\zeta_{2^{n+2}})/\mathbb{Q})\cong\mathbb{Z}/2\times\mathbb{Z}/2^n$ には、商が位数 $2^n$ の巡回群になる位数 2 の部分群が複数ある（$n=1$ なら 2 次体が 3 個、$n\ge2$ なら実の体と虚の体の 2 個）。
直し方：「the unique real subfield … of degree $2^n$」とするか、$p=2$ の括弧を外す（ノートは奇素数 $p$ しか使わない）。日本語版も同じ。

## 3. (C) 軽い注意

- **C1（100〜103 行）。** 「Hence, if $h_{n-1}=1$ and an upper bound $h_n<X$ is known, then Theorem A gives $h_n=1$」は、前の文（$h_n\ge\ell^d$）から出るのではなく Theorem A だけから出る。$h_{n-1}=1$ も要らない。$\ell^d$ の文が効くのは次の「cheaper」の文。順序を「上界 $h_n<X$ があれば Theorem A から $h_n=1$。1 個の layer なら、$h_{n-1}=1$ のとき $\ell^d$ が上界未満の素数だけ調べれば足りる」に入れ替える。
- **C2（115 行、122 行）。** Table 1 のキャプションの「computed exactly」は浮動小数の和なので「computed directly」など。$p=11$ では $(2663,3)$ の項（$1.71\cdot10^{-4}$）が 2 番目の $(727,2)$（$2.08\cdot10^{-4}$）とほぼ同じ大きさ。
- **C3。** 標準的な定理に引用がない：類数公式と円単数の指数（Lemma 2.1）、鏡映定理、アーベル体の Stickelberger の定理（Lemma 3.1 では $K'$ が $\mathbb{Q}(\zeta_F)$ の真部分体なので、円分体の形ではなく一般のアーベル体の形が要る。Washington の本の Theorem 6.10）、$A_n$ の被覆半径（Conway–Sloane）、$\mathbb{Q}(\zeta_5)$ と $\mathbb{Q}(\zeta_{12})$ の類数 1。`CLAUDE.md` の「残り」にある Washington の本の追加に当たる。
- **C4（169〜187 行）。** 「$\Phi_{p^m}$-component」の定義（$\mathbb{Z}_\ell[G]=\prod_m\mathbb{Z}_\ell[X]/(\Phi_{p^m})$ による分解）がない。$R_n$、$f_\chi$、ノルム $N$ が未定義。(1) の証明の最後に「したがって $[E_n:C_n]=2^{p^n-1}h_n$」がない。
- **C5（234 行、245〜258 行）。** $\chi$ を $\bar{\mathbb{F}}_\ell$ 値と宣言したあと、証明では標数 0 の指標として使う（$A(\chi)$、$\psi=\chi\omega_\ell^{-1}$）。位数が $\ell$ と素なので Teichmüller 持ち上げで同一視できる、と 1 文入れる。$B_{1,\psi}$、$\sigma_a$、$B(\cdot)$、rank（$\ell$ 階数）が未定義。
- **C6（336 行、393 行）。** $n_p(\ell)$ は「不等式を満たす最小の $n$」で、定理は「$n\ge n_p(\ell)$」に使う。不等式が $n$ について単調であること（$p=5$ では $(5^N-4)^2/5^{N+s}$ が $N$ について増加）を 1 文書く。
- **C7（377〜379 行、382〜387 行）。** Theorem 4.3 の証明：$Y^c$、$Y^{c'}$ の $c$、$c'$ が未定義（「for some integers」）。最後に「したがって式 (1) と Lemma 3.1 から」がない。Theorem 4.4 に「Theorem 4.3 の証明で Lemma 4.2 の後半を仮定に置き換える」の 1 文がない。
- **C8。記号の二重使用。** 主なもの：$g$（§2 では $p+1$、§5 では $2$ か $3$）。$\tau$（§2 の $\sigma^{p^{n-r}}$、§4.4 の符号つきの巡回置換、Theorem 5.1 の概略では同じ証明の中で指数 $\tau\equiv1$ と Gauss 和 $\tau(\bar\chi_0)$）。$\sigma$（$G$ の生成元、$\sigma_a$、§4.3 の巡回置換と埋め込み $\sigma_k$）。$\omega$（Lemma 2.2 の $\mathbb{F}_R^\times$ の位数 $\ell$ の元、$\omega_\ell$、§4 の $\Delta$ の元）。`\varphi`（Euler の関数、Lemma 2.2 の準同型、Lemma 4.7 の黄金比。同じ補題に単数 `\phi` もある）。$\kappa$（Lemma 4.2 の定数、§4.2〜4.4 の $\kappa$、$\kappa_0$、§5 の $\kappa(\eta)$）。$R$（補助素数、$R(T)$、$R_n$）。$E$（$E_n$、$E_\delta$、§5 の代表系 $E$）。$c$（$c_j$、$Y^c$、$c=\ell\cdot11^{(3n+3+s)/4}$、列の個数、§7 の $(p-1)p^{s-1}$）。$u$（和の添字、座標 $(u,w)$、目標 $u_i$、§5 の $N-s$）。$r$（$\min(n,s)$、$(p-1)/2$、$r_\gamma$）。$d$（序文の位数、$d_j$、$d=(D_1,D_\omega)$、配置の $d$）。$H$（Galois 群、$p^N/2$）。$T$（$R\equiv1 \pmod{2\ell p^T}$、多項式の変数、$3\kappa+\theta$）。$\theta$（Stickelberger 元、$(H-6.5\kappa)/2$）。$N$（$n-s+1$、$N_G$、$\mathbb{Z}[C_5]/(N)$）。$X$（上限、多項式の変数）。$G$（Galois 群、$G(X)$、$G(p,s,f)$）。$v$（Proposition 3.2 の $v$ と Theorem 5.1 の $F_v$ の $v$ は別のもの）。$V$（$V_\Pi$、§4.4 の部分空間）。出版版では少なくとも $g$、$\tau$、`\varphi`、$c$、$E$、$v$ を分けるとよい。
- **C9。数学用語に使う単語の別の意味での使用。** 「denote by primes the quantities」（308 行。prime はこのノートでは素数。「write $E'_\delta,\dots$ for the quantities」に）。「the two sides depend on independent arguments」（378 行。independent は 1 次独立と「独立な実装」にも使っている。「the left side depends only on $(y_1,h_1)$ and the right side only on $(y_\iota,h_\iota)$」に）。§5 で定義語にした「type」「power」「term」「index」が、ほかの所で普通の意味でも使われる（「of a known type」「a group of type $B$」「the powers $1,t_1,\dots$」「largest terms」）。
- **C10。属する集合の書き落とし。** 「for every $b\equiv1 \pmod5$」（346 行、整数）、「for all $c_1$」（598 行、$(\mathbb{Z}/M)^\times$ の元）、「for every $\tau\equiv1 \pmod{p^s}$」（593 行、$\bmod p^n$ の剰余）、「Let $\tilde\alpha,\tilde\alpha'\equiv1 \pmod p$」（308 行）。$[x<5^N/2]$（346 行）の記法の説明がない。
- **C11（579 行、587 行、633 行）。** §5 の冒頭は「$n\ge2s$」、Theorem 5.1 は「$n\ge2s-1$」。Theorem 5.1 だけは $n\ge2s-1$ で成り立つ、と書く。$n_c(\ell)$ の定義に「$2s\le n_c(\ell)\le n_p(\ell)$」を入れる（検査器は課している）。$\Psi$ の定義で、$b^{-1}$ が $\bmod\ell$ の逆元、指数が $\bmod M$ であることを書く。
- **C12（570〜573 行）。** $S^*$ が未定義。「The mechanism is the same in both proofs: an element … must vanish」は Horie–Horie の側の仕組みの説明で、§4 の証明（イデアルの格子の被覆半径）は文字どおりにはこの形ではない。「どちらも $p$ の上の素イデアルの高い冪であるイデアルの格子の幾何による」程度にする。「we have not checked every hypothesis of their lemma」と「their bound needs no condition like $\ell-1>5^s(5^s-1)$」が並ぶので、後者は「as far as we see」を付ける。
- **C13（222〜223 行）。** 「we use Lemma 2.3 when it applies and Lemma 2.2 otherwise」：記録では、$p=5$ の $\ell<10^6$ は Lemma 2.2 そのもの（`units2.py`）、`units3.py` は $s\le2$ で Lemma 2.3、$s\ge3$ で Lemma 2.2、$p\ge11$ では Lemma 2.3 が通らない layer を Lemma 2.2 で判定し直す。「depending on the range」程度にする。
- **C14（690 行）。** 「Let $p\ge7$ be a prime with $7\le p\le19$」は重複。Theorem 7.1 に $\ell\ne p$ と $p$ の範囲（$p=5$ または $7\le p\le19$）を書く。
- **C15。番号。** 小節の番号と定理の番号が同じ系列に見える（Section 4.3 は $p=11$、Theorem 4.3 は $p=5$。Section 3.1 と Lemma 3.1）。式 (1) は 1 個だけ。支障はないが、出版版では小節に番号を付けないか、定理の番号を通し番号にする手がある。
- **C16（781 行、784 行）。** \[repo\]：$p=11,13$ の部分と `paper/lindiv.tex` は branch `lindiv-p11` にあり、`main` にはない。引用する版（branch か commit）を書く。Theorem 5.1 の詳細の引用先は日本語の文書である（B4）。\[k49\] に著者がない。
- **C17（日本語版 105 行）。** 「類数が我々の知る限り知られていない layer」は、英語版の「not known to us」より強く読める（「我々の知る限り、誰にも知られていない」）。B2 の直しに合わせて書き直す。Table 2 の「sample」の訳「一部」は「抜き取り」の方が近い。
- **C18（229 行）。** 「the factored part $2\ell p^T$ of $R-1$ exceeds $\sqrt R$」は、リポジトリにある全部の証明書（$\ell<10^6$ の 4 個の $p$ と $(2,2)$ の類）で成り立つことを確かめた。一般に成り立つ主張ではなく、生成器がそういう $R$ を選び検査器が確かめる、という書き方にする。
- **C19（145〜149 行）。** 「The programs, the certificates for $\ell<10^6$, and summaries with SHA-256 values for the larger ranges」：$(2,2)$ の類と $(2,6)$ の類の証明書（`lindiv/out/c24*.gz`、`out7/c26*.gz`）もリポジトリにある。書き足せる。

## 4. 「rechecked」「audited」「independent」と記録の対応（依頼の 2）

| ノートの記述 | 記録 | 判定 |
|---|---|---|
| Table 2、$p=5$、$<10^6$：all | 監査側の実装で全 1,423,020 layer（`docs/audit_lindiv.md` §3.3） | 合う |
| $p=5$、$[10^6,10^7)$：all | 監査側の実装で 5,213,253 layer、残り 792 layer は著者が以前の監査者の検証器 `h_verify.py` で | 合う（「second implementation」の意味で） |
| $p=5$、$[10^7,10^8)$：all | Actions で `h_verify.py`（$s\le8$ の全行と、残り 12 行を別の run で）。独立監査は別にはない | 合う。§9 に書いてある |
| $p=7$、$<10^6$：sample | 監査側の実装で 10.7 % の行 | 合う |
| $p=7$、$[10^6,10^7)$：all | 監査側の実装で 4,794,652 layer。18 layer は配置で代替 | B6 |
| $p=7$、$[10^7,10^8)$：all | Actions で `h_verify.py`（全行）。監査側の実装は 45 区間のうち 3 個 | 合う（B8 の (ii)） |
| $p=11$、$<10^6$：$90\,\%$。$p=13$：$92\,\%$ | 監査側の実装で layer の 90.2 %、92.0 % | 合う |
| $p=11,13$、$[10^6,10^7)$：all | Actions で `h_verify.py`（全行。大きい行は layer を分けて別の run）。監査側の実装は 45 区間のうち 2 個ずつ | 合う（B8 の (ii)） |
| 配置「all checked from the definitions」 | `cert_check.py`（`cfg_check.check_cfg`）が全部。$p=7$ の $[10^6,10^7)$ は監査側の実装でも全部 | 合う |
| Theorem 4.4：「by two independent implementations for the last two ranges」 | `small_ell.py` と `audit_cert/d_thm1p.py` | 合う |
| §6.2「do not import the generating programs」「for every layer」 | `check_complete*.py` は import する | B5 |
| 序文「each part … each computation」 | | B8 |
| §9 の 4 項目 | $p=5,7$ の監査、§5 の監査（「thousands」は 1,860＋1,322 個）、$p=11,13$ の監査（結論を定義から確かめたのは 12 個と 19 個の $\ell$）、計算 | 合う。§4.2 と §7 の項目がない（B8 の (v)） |

## 5. 日本語版との照合（`compare_ja.py`）

- 数式の断片（`$…$`、`\[…\]`、equation）：英語版 1,252 個、日本語版 1,278 個。順序は語順の違いで入れ替わるので、多重集合として比べた。違いは全部、(i) 英語の「$\ell<10^8$」を日本語で「$10^8$ より小さい素数 $\ell$」と分けたもの、(ii) 「$\ell\ne p$」を「$p$ と異なる」と書いたもの、(iii) 文中の「$0$」「$\tau$」などを数式にしたもの、(iv) `\text{}` の中の語順、(v) $K_p$ と $G(p,s,f)$ の表示を 2 行に分けたもの、のどれかで、内容の違いはない。
- ラベル 45 個、`\cref` 94 個、`\cite` 31 個、文献表 16 項目は一致（\[k49\] の注記だけ訳してある）。Table 1〜3 の数値、定理の番号は同じ。
- 数式の外の数字：日本語版にだけある数字は「第 1 layer」「2 個の」「1 行」などの語で、数値の食い違いはない。
- 訳で意味が動く所：C17 の 1 か所。
- 「層」は使われていない。独自マクロはない（両方とも `\renewcommand` は番号の体裁だけ）。
- 英語版で直す点（B1、B2、B3、B5〜B10）は、日本語版にも同じ箇所がある。

## 6. 確かめていないこと

- $\ell\ge10^6$ の証明書（リポジトリにない）と GitHub Actions のログ。これらは以前の監査と README の記録として扱った。今回確かめたのは、定義だけから数えられる合計と、リポジトリにある証明書の構造。
- 円単数の条件の大規模な計算し直し（今回は 26 行、362 layer だけ）。
- Horie (2005)、Horie–Horie (2009、2012)、Fukuda–Komatsu III、Fukuda–Komatsu–Morisawa の本文（Project Euclid と J-STAGE の PDF は取得できなかった）。Remark 4.13 の Lemma 3 の形、§8 の Theorem 2、3 の帰属は、リポジトリの記録（`docs/literature.md`、`lindiv/README.md` §8.1）と照らしただけ。Morisawa–Okazaki の Theorem A の式、Theorem 1.2、Remark 1.7、Ichimura–Nakajima の 2 論文の要旨、Miller の式と Table 1 は、取得の道具を通して原文で確かめた。
- MathSciNet（今回の環境からは使っていない）。
- $h(k_{5^3})=1$ の結果（B2）と、関連ノート \[k49\] の内容。
- PARI による類数との照合（PARI がない）。
- 類数が $\ell$ で割れる体の類数（導手 313、877 の 3 次体の 7、導手 191 の 5 次体の 11）は表の値で、計算し直していない。
- 被覆半径 $\sqrt{6/5}$（$A_4$）と $\sqrt{2/3}$（$A_2$）は既知の値として扱った（Lemma 4.7 の中の証明の筋は読んだが、頂点の列挙は自分ではしていない）。

## 7. 監査側のファイル（`audit/lindiv_note/`）

| ファイル | 内容 |
|---|---|
| `common.py` | $s$、$f$、$n_p(\ell)$、$\Delta$、$c_j$ の定義どおりの計算、1 個の $\tilde\alpha$ の $\tilde S(\tilde\alpha)$ の定義どおりの計算、Proposition 3.2 の閉じた式 |
| `check_formula.py`、`check_lemma33_more.py` | Proposition 3.2、Lemma 3.3 |
| `check_twopoint.py` | Lemma 4.5、4.8、4.11 と Theorem 4.6、4.9、4.12（自前の LLL） |
| `check_p5.py` | §4.1、式 (1)、定理の結論の直接の確認（出力の「(3.1)」はノートの式 (1) のこと） |
| `check_units.py` | Lemma 2.1〜2.3、Lemma 3.1（既知の体） |
| `check_thm51.py`、`check_prop52_terms.py` | Theorem 5.1、Proposition 5.2 |
| `counts.py` | Table 2、§6.3、§6.4 の個数 |
| `g_table.py` | Table 3、Theorem B の同値と密度 |
| `heuristic.py`、`heuristic_tailcheck.py` | Table 1 |
| `check_certfiles.py` | リポジトリにある証明書の構造 |
| `compare_ja.py` | 日本語版との照合 |
| `*.out` | それぞれの出力 |

検査は if 文で書いてある（`assert` は使っていない）。浮動小数を使うのは `heuristic*.py`、`g_table.py`、`check_units.py` の (C)、`check_twopoint.py` の $\kappa$ との比較（mpmath 30 桁）で、ほかは整数と有限体の演算。

## 8. 作業側の対応（2026-12-09、この節は監査者ではなく、ノートを書いた側が追記した）

対象は `paper/lindiv.tex` の第 2 稿と `paper/lindiv_ja.tex`。

- B1：Table 1 の $\ell\ge X$ の列を $4\cdot10^{-9}$、$4\cdot10^{-9}$、$3\cdot10^{-8}$、$2\cdot10^{-8}$ に直した。キャプションの見積もりの方法も監査側の方法に合わせた。
- B2：既知として外す layer を、文献で類数 1 が既知のもの（$k_5$、$k_{5^2}$、$k_7$、$k_{11}$、$k_{13}$。Miller の Table 1）だけにした。表は $p=5$ が $n\ge3$（$1.9\cdot10^{-3}$）、$p=7$ が $n\ge2$（$1.6\cdot10^{-3}$）。$k_{7^2}$ は \[k49\]（未査読）によることと、外した場合の値を括弧で書いた。$k_{5^3}$ には触れていない。
- B3：§5 の用語を定義し直した（entry、index、row、level。$\ell\mid b_0(\eta)+p^si$ の添字も数えることを明記）。「term」「power」「column」は使わない。
- B4：Theorem 5.1 の証明の全文を入れた（記号は $\Omega$、$L(\chi)$、$\mathcal{T}$、$\mathcal{U}$、$\nu$、$F_\nu$、$\gamma_0$ に替えた）。Proposition 5.2 の証明も README の形に合わせて書き足した。**この 2 つの証明の今の形は、この監査のあとに書いたもの。**
- B5：§6.2 を書き直した（どの検査プログラムが生成プログラムを import しないか、共有している部分、監査側がやり直した範囲、「Table 2 に示す layer」）。
- B6：Table 2 に注を付けた。
- B7：範囲を $10^6<\ell<2.2\cdot10^8$ と書いた。全 481,719 行、12,706,751 個の layer を `audit_p7/h_verify.py` で計算し直して失敗 0（`lindiv/README.md` の §6、`lindiv/out/hv_c24/summary_parts.txt`。作業側の実行）。§9 にこの状態を書いた。
- B8：序文を「to the extent described in Section 9」にし、§9 を範囲ごとに書き直した（§4.2、§7、この監査、$p=5$ の $10^7$〜$10^8$ の監査 `docs/audit_cert_p5_1e8.md` を含む）。
- B9：検索の範囲と帰属を直した。$p=11,13$ の Web 検索は `docs/literature.md` に記録し、README_p11、README_p13 を合わせた。
- B10：$k_{p^n}$ の定義を直した。
- C：C1、C2、C3（Washington の本と Conway–Sloane の引用）、C4、C5、C6、C7、C9（「denote by primes」「independent arguments」、§5 の用語）、C10、C11、C12、C13、C14、C16（branch 名、\[k49\] の著者）、C17、C18、C19 を反映した。C8 は $g$（§5）、写像 $\varphi$（Lemma 2.2）、黄金比（Lemma 4.7）、$E$（§5）、$\tau$ と $v$（Theorem 5.1 の証明）、$\kappa$（Lemma 4.2）を分けた。残したもの：$c$、$u$、$r$、$R$、$H$、$T$、$\theta$、$N$、$X$、$G$、$V$ などの二重使用と、C15（番号づけ）。
