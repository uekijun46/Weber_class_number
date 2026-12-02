# 全 layer での $\ell$ 非可除性：$p=7$（2026-11-26、2026-11-30 に定理 4′ と既知の結果との関係を追加）

未査読。議論と計算は Claude による。独立監査（別の Claude）の報告は `docs/audit_lindiv_p7.md`：主張を壊す誤りは見つからず、本文の修正が要る点 4 件はこの版で直した。監査側が証明書の条件を別の実装で計算し直したのは、全行の約 11 %（$\ell<20000$ の全部、$s\ge3$ の全部、無作為な行）で、残りは構造の検査だけ。人による確認はまだ受けていない。$p=5$ の場合は `README.md`。記号と補題の番号はそちらに合わせる。2026-11-30 に加えた部分（定理 4′、系 B7 の拡張、§1 の最後の「既知の結果との関係」）は、まだ独立監査を受けていない。確認の範囲は §7。

以下 $p=7$、$h_n=h(k_{7^n})$、$h_0=1$。$\ell$ は $7$ と異なる奇素数。$f$ は $\ell$ の $\bmod 7$ での位数、$s$ は $7^s\,\|\,\ell^f-1$ で決まる整数を表す。$g=8$、$M=7^{n+1}$、$\Delta=\mu_6\subset(\mathbb{Z}/M)^\times$、$\omega\in\Delta$ は $\omega\equiv2 \pmod 7$ を満たす位数 $3$ の元。

## 1. 主張

$n_1(\ell)$ は、$n\ge3s-1$ かつ $100\cdot7^{n+1-3s}\ge36481\,\ell^2$ を満たす最小の整数 $n$ を表す。おおよそ $n_1(\ell)\approx3s-1+2\log_7(19.1\,\ell)$。

**定理 3（大きい $n$）.** $\ell$ を $7$ と異なる奇素数とする。$n\ge n_1(\ell)$ なら $\ell\nmid h_n/h_{n-1}$。

$p=5$ の定理 1 と違い、$\ell$ の大きさの条件も、小さい $\ell$ のための有限個の確認も要らない。

**定理 4（計算）.** $X$ 未満のすべての奇素数 $\ell\ne7$ と、$1\le n<n_1(\ell)$ のすべての $n$ について、$\ell\nmid h_n/h_{n-1}$（補題 U の証明書、`units3.py`）。$X$ の値は §7。

**系 A7.** $X$ 未満の素数は、どの $n$ でも $h(k_{7^n})$ を割らない。

**上限の引き上げ（2026-12-01）.** この文書では $X=10^6$（§7）。閾値の改良を使った計算で、$10^6\le\ell<10^7$ の素数も同じ結論になる（`README_cauchy.md` の §7、独立監査 `docs/audit_cert_p7.md`）。したがって $10^7$ 未満の素数は、どの $n$ でも $h(k_{7^n})$ を割らない。同じ計算を GitHub Actions で $10^7\le\ell<10^8$ にも行った（同じ §7、独立監査 `docs/audit_big.md`。監査側が自前の実装で全行を計算し直したのは 45 個の区間のうち 3 個で、残りは Actions での検査器と検証器の合格の記録による）：$10^8$ 未満の素数は、どの $n$ でも $h(k_{7^n})$ を割らない。この文書の以下の部分は $X=10^6$ について書いてある。

奇素数 $\ell\ne7$ がここでの結果。$\ell=7$ は岩澤の定理。$\ell=2$ は Ichimura–Nakajima（$p\le509$ で $h(\mathbb{Q}(\zeta_{p^{n+1}}))/h(\mathbb{Q}(\zeta_p))$ は奇数。要旨による）と、$h(\mathbb{Q}(\zeta_7))=1$、$h(k_{7^n})\mid h(\mathbb{Q}(\zeta_{7^{n+1}}))$（完全分岐）による。

**定理 4′（計算、$\ell \bmod 49$ の位数が 6 の類）.** $\ell \bmod 49\in\{19,31\}$、$\ell^6\not\equiv1 \pmod{343}$、$10^6<\ell<10^8$ を満たすすべての素数 $\ell$（$s=2$、$f=6$）と、$1\le n<n_1(\ell)$ のすべての $n$ について、$\ell\nmid h_n/h_{n-1}$（補題 U の証明書、`units3.py` の `class26`）。

**系 B7.** $X\ge141703$ とする。素数 $\ell$ が次のどちらかを満たすなら、$\ell$ はどの $n$ でも $h(k_{7^n})$ を割らない。

- (a) $\ell^6\not\equiv1 \pmod{49}$（$s=1$。密度 $6/7$）。
- (b) $\ell \bmod 49\in\{19,31\}$ かつ $\ell^6\not\equiv1 \pmod{343}$（$(s,f)=(2,6)$。密度 $2/49$）。

合わせた密度は $44/49\approx89.8$ %。

系 B7 の証明：Morisawa–Okazaki (2016) の Theorem A（$7\le p\le19$ の場合）により、$\ell>G(7,s,f)$ なら結論が成り立つ。ここで
$$G(7,s,f)=\Bigl(K_7^{\,c}\,\frac{c+2}{2}!\Bigr)^{1/f},\quad c=6\cdot7^{s-1},\quad K_p=\frac{\sqrt\pi\,(p-1)\sqrt{p+1}}{2\sqrt6\,p^{(p-2)/(2(p-1))}\log\bigl((p^{(p+1)/p^2}+\sqrt{p^{2(p+1)/p^2}+4})/2\bigr)},$$
$K_7=4.25135\ldots$。

- (a)：$G(7,1,1)\approx141701.8$、$G(7,1,2)\approx376.4$、$G(7,1,3)\approx52.1$、$G(7,1,6)\approx7.2$。残りは系 A7。$X=10^6$ に対しては余裕が大きく、$G(7,1,1)$ が $10^6$ を超えるには $K_7\ge5.9$ が要る。
- (b)：$G(7,2,6)=K_7^{\,7}\,(22!)^{1/6}=80937988.87\ldots$。$\ell>G(7,2,6)$ は Theorem A、$\ell<10^6$ は系 A7、$10^6<\ell<10^8$ は定理 3（$n\ge n_1(\ell)$）と定理 4′（$n<n_1(\ell)$）。計算の上限 $10^8$ は $G(7,2,6)$ より 23.6 % 大きい。$G(7,2,6)$ が $10^8$ を超えるには $K_7$ が 3.07 % 大きくなければならない。

Theorem A の式の確認：PDF の p. 813 を 100 % と 200 % の拡大で画面で読んだ（2026-11-26）。2026-11-30 に、利用者の PDF の文字情報でも同じ式であること、原論文の §4.3 の導出（指数 $(p^n-1)/(p^n(p-1))$ で $n\ge2$ とすると $(p+1)/p^2$。$p=7$ では $h_1=1$ を使って $n\ge2$ に限っている）と合うことを確かめた。

**既知の結果との関係（2026-11-30）.** 詳しくは `README.md` の §8.1。

- 大きい $n$ の定理は既知。Horie–Horie, Tohoku Math. J. 61 (2009) の Lemma 3 と Theorem 1 の証明から、$n\ge2s-1$ かつ $7^{n+1-s}\ge(3\,|S^*|\,\ell)^2$ なら $\ell\nmid h_n/h_{n-1}$（$|S^*|\le7^s$、$s=1$ なら $|S^*|=8-f$）。$|S^*|\le7^s$ を使っても $7^{n+1-3s}\ge9\,\ell^2$ で足り、定理 3 の $7^{n+1-3s}\ge364.81\,\ell^2$ より約 40 倍（layer で約 2 個）よい。定理 3 は新しい主張ではない。証明書は定理 3 の $n_1(\ell)$ までの全部を覆っているので、結論はどちらの閾値を使っても成り立つ。
- 合同条件で既知の類：$\ell \bmod 49$ の位数が 42 の 12 個（$(s,f)=(1,6)$。Horie 2005 の Proposition 2、本文で確認。$7^n>M=16\ell^2-8\ell+4$ なら $\ell\nmid h_n/h_{n-1}$ で、残る $(n,\ell)$ は 6 個）と、位数が 21 の 12 個 $2,4,9,11,16,23,25,32,37,39,44,46$（$(s,f)=(1,3)$。Horie–Horie 2009 の Theorem 3）。合わせて密度 $4/7$。
- 系 B7 のうち、これに加わる部分（文献には見つからなかったもの）：$(1,2)$ の類 $\ell\equiv6,13,20,27,34,41 \pmod{49}$（$\ell<376.4$ の 10 個の素数の確認が要る）、$(1,1)$ の類 $\ell\equiv8,15,22,29,36,43 \pmod{49}$（$\ell<141701.8$ の 1,892 個）、$(2,6)$ の類（定理 4′）。密度は順に $1/7$、$1/7$、$2/49$。
- 小さい $\ell$ で既知なのは $\ell\le13$（Horie–Horie 2012）と $\ell=2$。系 A7 に当たる主張は見つからなかった。
- 方法は $p=2$ の Fukuda–Komatsu、$p=3$ の Morisawa と同じ型で、新しさは主張しない。

## 2. $p=5$ の議論のうち、そのまま使えるもの

`README.md` の次の部分は、$5$ を $7$、$6$ を $g=8$、$\mu_4$ を $\mu_6$ に置き換えれば、証明も含めてそのまま成り立つ（$\ell$ が $p$ と異なる奇素数であることしか使っていない）：

- §2 の事実 (i)〜(iii)（指数は $[E_n:C_n]=2^{7^n-1}h_n$）と補題 U。
- §3 の補題 R。$K'=k_{7^n}(\zeta_\ell)$ の次数 $7^n(\ell-1)$ は $\ell$ と素。$\ell=3$ は $p-1=6$ を割るが、議論はこれを使わない。
- §4 の分解と命題 F（$n\ge2s-1$）。

**補題 U′（成分ごとの判定）.** $R$、$\mathfrak{r}$、$\omega$、$d_j$、$r$ は補題 U のとおりとし、$\Phi_{7^r}$ の $\bmod \ell$ の既約因子 $P_i$ ごとに $q_i=(X^{7^r}-1)/P_i=\sum_ja_{ij}X^j$ とする。すべての $i$ で
$$\Bigl(\prod_j(\tau^j\eta_n \bmod \mathfrak{r})^{a_{ij}}\Bigr)^{(R-1)/\ell}\ne1,\quad\text{すなわち}\quad\sum_ja_{ij}d_j\ne0$$
なら、同じ $R$ と同じ $\zeta$ で補題 U の gcd の条件が成り立つ。したがって $\ell\nmid h_n/h_{n-1}$。

証明：$\sum_ja_{ij}d_j$ は、$q_i(X)\cdot\sum_jd_jX^{-j}$ を $X^{7^r}-1$ を法として見たときの $X^0$ の係数。これが $0$ でなければ $P_i\nmid\sum_jd_jX^{-j}$。$P_i$ は既約なので、$X\mapsto X^{-1}$ で移すと、$P_i$ の相反多項式は $\sum_jd_jX^j$ と互いに素。$P_i$ が $\Phi_{7^r}$ の既約因子の全部を動くとき、相反多項式も全部を動く。∎

この判定は gcd の条件より強い（gcd の条件は「ある巡回的なずらしで $0$ でない」と同値）ので、gcd の条件を満たす $R$ を退けることがある。そのときは次の $R$ を試す。離散対数が要らないので、$\ell$ が大きいときに速い。$p=5$ でも同じ。

命題 F は次の形で使う。$\tilde\alpha\equiv1 \pmod 7$ を $\bmod M$ の剰余とし、$\tilde\alpha=g^j$ と書く（$j \bmod 7^n$）。$\mathcal{A}=\mathbb{F}_\ell[Y]/(Y^{7^s}-1)$ で
$$\tilde S(\tilde\alpha)=\sum_{m<7^s}c_{j+m7^{n-s}}Y^m$$
とおく（添字は $\bmod 7^n$）。$\tilde S(g^j)=Y^{-\lfloor j/7^{n-s}\rfloor}S_{j \bmod 7^{n-s}}$ なので、既約因子 $P_i$ について「すべての $k$ で $S_k\equiv0$」と「すべての $\tilde\alpha$ で $\tilde S(\tilde\alpha)\equiv0$」は同値。命題 F の証明は $\alpha=g^k$ を $\tilde\alpha$ に置き換えてもそのまま通り、

$$\tilde S(\tilde\alpha)=\sum_{\delta\in\Delta}Y^{-E_\delta e_\delta}\,W_\Pi(y_\delta,h_\delta,e_\delta),$$

ここで $\tilde x_\delta=\delta\tilde\alpha \bmod M\in(0,M)$、$N=n-s+1$、$x_\delta=\tilde x_\delta \bmod 7^N$、$E_\delta=\lfloor\tilde x_\delta/7^N\rfloor$、$y_\delta=x_\delta \bmod \ell$、$h_\delta=[x_\delta<7^N/2]$、$e_\delta=(x_\delta v)^{-1} \bmod 7^s$、$v=(g^{7^{n-s}}-1)/7^N$、$\Pi=7^N \bmod \ell$、$U=(\ell\cdot7^s-3)/2$、$W_\Pi$ は `README.md` の §4 のとおり。

$p=5$ との違いは、$\Delta/\pm1=\{1,\omega,\omega^2\}$ が 3 個の元からなり、$\tilde x_1+\tilde x_\omega+\tilde x_{\omega^2}\equiv0 \pmod M$ という関係があること。$p=5$ の定理 1 の証明（2 項の和が $0$ になることから $5^s$ 乗して位相を消す）は使えない。代わりに、$\tilde\alpha$ を $\bmod M$ で動かして位相 $E_\delta$ まで制御し、2 点の差を取る。

## 3. 差の補題

**補題 D7.** $n\ge2s-1$ とする。$\tilde\alpha,\tilde\alpha'\equiv1 \pmod 7$ が次を満たすとする（$'$ は $\tilde\alpha'$ についての量）：すべての $\delta\in\Delta$ で $E_\delta=E'_\delta$、$y_\delta=y'_\delta$、$e_\delta=e'_\delta$。$\delta\ne\pm1$ で $h_\delta=h'_\delta$。$h_1=1$、$h'_1=0$。$y_1\ne\Pi/2$。このとき $\mathcal{A}$ で

$$\tilde S(\tilde\alpha)-\tilde S(\tilde\alpha')=\frac{2\,Y^{(U+1-E_1)e_1}}{y_1-\Pi/2}.$$

右辺は $\mathcal{A}$ の単元なので、どの既約因子 $P_i$ を法としても $0$ でない。

証明：差に寄与するのは $\delta=\pm1$ の項だけ。$\delta=1$ の項の差は $Y^{-E_1e_1}\bigl(W_\Pi(y_1,1,e_1)-W_\Pi(y_1,0,e_1)\bigr)$ で、括弧の中は $u=U+1$ の項 $Y^{(U+1)e_1}/(y_1+\Pi(U+1))$。$U+1\equiv-1/2 \pmod \ell$ なので分母は $y_1-\Pi/2$。$\delta=-1$ では $y_{-1}=\Pi-y_1$、$h_{-1}=1-h_1$、$e_{-1}=-e_1$、$E_{-1}=7^s-1-E_1$ で、項の差は
$$Y^{-(E_1+1)e_1}\bigl(W_\Pi(\Pi-y_1,0,-e_1)-W_\Pi(\Pi-y_1,1,-e_1)\bigr)=Y^{-(E_1+1)e_1}\cdot\frac{-Y^{-(U+1)e_1}}{\Pi-y_1-\Pi/2}=\frac{Y^{-(E_1+U+2)e_1}}{y_1-\Pi/2}.$$
$2U+3=\ell\cdot7^s$ より $Y^{(2U+3)e_1}=1$ なので、2 つの和は $2Y^{(U+1-E_1)e_1}/(y_1-\Pi/2)$。∎

## 4. 2 点の補題

**補題 L7.** $n\ge3s-1$、$N=n-s+1$、$a=\ell\cdot7^{(n+1+s)/2}$ とし、$7^N\ge19.1\,a$ とする。このとき整数 $\tilde\alpha,\tilde\alpha'\in(0,M)$ で、$\tilde\alpha\equiv\tilde\alpha'\equiv1 \pmod 7$ かつ補題 D7 の仮定を全部満たすものがある。

証明：$H=7^N/2$、$\kappa=2a/3$ とおく。$M=2\cdot7^s\cdot H$。

*格子.* $\tilde L=\{(u,w)\in\mathbb{Z}^2: w\equiv\omega u \ (M)\}$、$\Lambda=\{(u,w)\in\tilde L: 7^s\ell\mid u,\ \ell\mid w\}$。$(u,w)\mapsto z=-w+u\zeta_3$ で $\mathbb{Z}^2$ を $\mathbb{Z}[\zeta_3]$ と同一視すると、ノルムは $Q(u,w)=u^2+uw+w^2$。$\{(u,w):w\equiv\omega u \ (7^m)\}$ は、$\zeta_3\mapsto\omega$ による $\mathbb{Z}[\zeta_3]\to\mathbb{Z}/7^m$ の核なので $\mathfrak{q}^m$（$\mathfrak{q}\mid7$）。$\Lambda=\ell\cdot7^s\cdot\mathfrak{q}^{n+1-s}$ で、これは単項イデアルなので、$\sqrt Q$ について最短の長さ $a$ の六角格子。被覆半径は $a/\sqrt3$。また $t=-u-w$ とすると $u^2,w^2,t^2\le\frac43Q$ なので、$\sqrt Q$ で $a/\sqrt3$ 以内の 2 点は、$u$、$w$、$u+w$ のどれも高々 $\kappa$ しか違わない。

*差 $d$.* $\Lambda$ の点 $d=(D_1,D_\omega)$ を、$(2.1a,-1.05a)$ から $\sqrt Q$ で $a/\sqrt3$ 以内に取る。$D_{\omega^2}=-D_1-D_\omega$ とすると
$$\tfrac{43}{30}a\le D_1\le\tfrac{83}{30}a,\qquad |D_\omega|,|D_{\omega^2}|\le\tfrac{103}{60}a$$
（$2.1a\pm\kappa$ と $1.05a+\kappa$。第 3 の座標 $-u-w$ の目標値も $-1.05a$）。
$D_1\equiv0 \pmod{7^s\ell}$、$D_\omega\equiv0 \pmod \ell$、$D_\omega\equiv\omega D_1 \pmod M$ なので、$D_\omega,D_{\omega^2}$ も $7^s\ell$ で割れ、$D_{\omega^2}\equiv\omega^2D_1 \pmod M$。

*基点.* $u_0=H-D_1/2$ とする。$D_1/2\ge\tfrac{43}{60}a>\kappa=\tfrac{40}{60}a$ なので $(u_0-\kappa,u_0+\kappa)\subset(H-D_1,H)$。次に実数 $w_0\in(H,2H)$ を
$$\mathrm{dist}(w_0,H\mathbb{Z})>|D_\omega|+\kappa,\qquad\mathrm{dist}(u_0+w_0,H\mathbb{Z})>|D_{\omega^2}|+\kappa$$
となるように取る。条件に反する $w_0$ の集合の $(H,2H)$ での測度は高々 $2(|D_\omega|+\kappa)+2(|D_{\omega^2}|+\kappa)\le4\cdot\tfrac{143}{60}a=\tfrac{143}{15}a<9.54a$ で、$H=7^N/2\ge9.55a$ より小さいので、取れる。

$\mathcal{C}$ を、$\tilde L$ の点 $(u,w)$ で $u\equiv1 \pmod{7^s}$、$u\equiv0$、$w\equiv0 \pmod \ell$ を満たすものの集合とする（$w\equiv0$ は剰余類を 1 個に決めるためだけの条件で、後では使わない）。中国剰余定理で空でなく、$\Lambda$ の剰余類。被覆半径の評価から、$\mathcal{C}$ の点 $(\tilde x_1,\tilde x_\omega)$ で $(u_0,w_0)$ から $\sqrt Q$ で $a/\sqrt3$ 以内のものがある。すると

- $\tilde x_1\in(H-D_1,H)\subset(0,H)$（$D_1\le\tfrac{83}{30}a<H$）、
- $\mathrm{dist}(\tilde x_\omega,H\mathbb{Z})>|D_\omega|$、$\tilde x_\omega\in(H,2H)$、
- $\mathrm{dist}(\tilde x_1+\tilde x_\omega,H\mathbb{Z})>|D_{\omega^2}|$、$\tilde x_1+\tilde x_\omega\in(H,3H)$。

$\tilde\alpha=\tilde x_1$ とおく。$\omega\tilde\alpha \bmod M=\tilde x_\omega$、$\omega^2\tilde\alpha \bmod M=M-\tilde x_1-\tilde x_\omega=:\tilde x_{\omega^2}$（$3H<M$）。$M\in H\mathbb{Z}$ なので $\mathrm{dist}(\tilde x_{\omega^2},H\mathbb{Z})>|D_{\omega^2}|$。

*2 点目.* $\tilde\alpha'=\tilde\alpha+D_1$ とおく。$\tilde\alpha'\in(H,H+D_1)\subset(H,2H)$。$\delta=\omega,\omega^2$ について、$\tilde x_\delta+D_\delta$ は $\delta\tilde\alpha'$ と $\bmod M$ で合同で、$\tilde x_\delta$ と同じ開区間 $(jH,(j+1)H)$ に入るので、$\tilde x'_\delta=\tilde x_\delta+D_\delta$。

*仮定の確認.* 区間 $(jH,(j+1)H)$ は、$E$ と $h$ が一定の範囲（$7^N$ は奇数なので境界に整数はない、または境界は除かれている）。よって $\delta=\omega,\omega^2$ で $E_\delta=E'_\delta$、$h_\delta=h'_\delta$。$\delta=1$ では $E_1=E'_1=0$、$h_1=1$、$h'_1=0$。$\tilde x'_\delta-\tilde x_\delta=D_\delta\equiv0 \pmod{7^s\ell}$ と $E_\delta=E'_\delta$ から $x'_\delta-x_\delta=D_\delta$ で、$y_\delta=y'_\delta$、$e_\delta=e'_\delta$。$y_1=\tilde x_1 \bmod \ell=0\ne\Pi/2$（$\Pi\not\equiv0$）。$\tilde\alpha\equiv1 \pmod{7^s}$、$7^s\mid D_1$ なので $\tilde\alpha\equiv\tilde\alpha'\equiv1 \pmod 7$。$-\delta$ については $\tilde x_{-\delta}=M-\tilde x_\delta$ から同じ性質が従う。∎

$7^N\ge19.1a$ は $7^{(n+1-3s)/2}\ge19.1\,\ell$、すなわち $100\cdot7^{n+1-3s}\ge36481\,\ell^2$ と同値で、$n_1$ の定義の不等式。左辺は $n$ について増加なので、$n\ge n_1(\ell)$ で成り立つ。$n_1$ の定義の「$n\ge3s-1$」は $7^{n+1-3s}$ を整数にするためのもので、不等式からは $n\ge3s+4$ が出る。補題は十分条件で、$n_1$ は最小とは限らない（監査の全数探索では、$\ell=3$ で $n\ge4$、$\ell=29$ で $n\ge7$ から 2 点が取れる。$n_1$ は 7 と 9）。

## 5. 定理 3 の証明

$n\ge n_1(\ell)$ とする。$n\ge3s-1\ge2s-1$ なので命題 F が使える。補題 L7 の $\tilde\alpha,\tilde\alpha'$ に補題 D7 を使うと、$\tilde S(\tilde\alpha)-\tilde S(\tilde\alpha')$ は $\mathcal{A}$ の単元。よって $\Phi_{7^s}$ のどの既約因子 $P_i$ についても、$\tilde S(\tilde\alpha)$、$\tilde S(\tilde\alpha')$ の少なくとも一方は $P_i$ を法として $0$ でなく、ある $k$ で $S_k\not\equiv0 \pmod{P_i}$。§4 の同値と補題 R により $\ell\nmid h_n/h_{n-1}$。∎

**注意（$p=5$ について）.** 同じ証明は $p=5$ でも通る（$\Delta/\pm1=\{1,\iota\}$、正方格子）。そのときは定理 1 の条件 $\ell-1>5^s(5^s-1)$ と定理 1′ の確認が要らなくなる代わりに、閾値が $n\approx3s-1+2\log_5(c\,\ell)$ の形になり、$s$ だけ大きくなる。$p=5$ の計算は定理 1 と 1′ に基づいていて、この注意は使っていない。

**注意（一般の $p$ について）.** 証明に使ったのは、$\Delta/\pm1$ の元 $\delta$ について $\delta d \bmod M$ がすべて小さくなる $d$ があることと、基点が取れること。一般の $p$ では $\mathbb{Z}[\zeta_{p-1}]$ のイデアルの格子（階数 $\varphi(p-1)$）の問題になる。$p=11,13$ は階数 $4$。未着手。

## 6. プログラムと検算

| ファイル | 内容 |
|---|---|
| `units3.py` | 一般の $p$ の証明書の生成。行の書式は `units2.py` と同じ（`ell s f n1 R [n:R' ...]`）。$\zeta$ の規則も同じで、$n_0$ を $n_1$ に替える：$x=2,3,\dots$ のうち $z=x^{(R-1)/7^{n_1}}$ の位数が $7^{n_1}$ になる最初の $x$、layer $n$ では $\zeta=z^{7^{n_1-n-1}}$。$s\le2$ の行は補題 U′ の判定、$s\ge3$ の行は gcd の条件そのもので作った。どちらの行も、この $\zeta$ で gcd の条件を満たす。因子の既約性は、個数と次数（$\ell$ の $\bmod 7^r$ での位数）と積で検査する |
| `check_complete3.py` | 証明書の完全性の検査（素数の照合、$s,f,n_1$、Pocklington の判定）と、無作為な行の再計算 |
| `refl_p.py` | 一般の $p$ の $\tilde S(\tilde\alpha)$：定義どおりの計算（`brute_c`、`brute_St`）と閉じた式（`formula_St`） |
| `twopoint7.py` | 補題 L7 の証明の手順どおりに $d$ と基点を作り、補題 D7 の仮定と結論を確かめる |
| `twopoint7_brute.py` | 補題 D7 の結論を、定義どおりの計算で確かめる |

検算：

- 閉じた式：`refl_p.py 7`。$(\ell,n)=(3,2),(3,3),(3,4),(5,2),(5,3),(13,2),(13,3),(29,2),(29,3),(97,3),(97,4),(197,3),(19,5)$ で、すべて（または無作為な 300 個）の $\tilde\alpha$ について、定義どおりの計算と $\mathcal{A}$ の元として一致。$(s,f)$ は $(1,1),(1,2),(1,6),(2,1),(2,2),(3,6)$。
- 補題 L7 と補題 D7：`twopoint7.py`。$\ell=3,5,13,29,97,197,19$ で $n=n_1,n_1+1$ のとき、証明の手順で $d$ と基点が取れ（$d/a$ の成分は証明の範囲内）、差が補題 D7 の右辺に一致。
- 補題 D7 の結論を定義から：`twopoint7_brute.py`。$\ell=3,5$、$n=7$ で、$\tilde S(\tilde\alpha)-\tilde S(\tilde\alpha')$ を定義どおりに計算すると $2Y^3$ になり、右辺と一致（各 3 組）。
- `units3.py` の行が `units2.py` の gcd の条件を満たすこと：$p=5$ の 12 個の $\ell$ で確認。$s\ge3$ の 3 個（$251,443,1249$）では、監査済みのファイルと同じ行になる。

## 7. 結果（2026-11-26）

$X=10^6$。証明書は `out7/u_a.txt`（`units3.py 7 3 200000 0 1`）、`out7/u_b0.txt`、`out7/u_b1.txt`（`units3.py 7 200000 1000000 r 2`、$r=0,1$）。

- $10^6$ 未満の奇素数 $\ell\ne7$ は 78,496 個。全部に 1 行ずつあり、失敗はない。
- 証明書のある layer は合計 1,422,038 個（各 $\ell$ で $n=1,\dots,n_1(\ell)-1$）。$n_1$ の最大値は 34。
- 2 個目以降の素数 $R$ が要った $\ell$ は 102 個（`n:R'` の項は 128 個）。$R$ は最大 38 桁。
- `check_complete3.py 7 3 1000000 out7/u_a.txt out7/u_b0.txt out7/u_b1.txt --recheck 300`：欠けも余分もなし、$s,f,n_1$ は定義と一致、すべての $R$ が $\equiv1 \pmod{2\ell\cdot7^{n_1}}$ で Pocklington の判定法を通る。無作為な 300 行を計算し直して全部成立。
- $s$ ごとの素数の個数：$s=1$ が 67,290、$s=2$ が 9,605、$s=3$ が 1,374、$s=4$ が 197、$s=5$ が 27、$s=6$ が 3。

したがって系 A7 は $X=10^6$ で、系 B7 の (a) は（$10^6\ge141703$ なので）そのまま成り立つ。

**定理 4′（2026-11-30）.** 証明書は `out7/c26_0.txt.gz`、`out7/c26_1.txt.gz`（`units3.py 7 1000000 100000000 r 2 class26`、$r=0,1$。2 コアで 40 分弱）。

- 対象の素数（$10^6<\ell<10^8$、$\ell \bmod 49\in\{19,31\}$、$\ell^6\not\equiv1 \pmod{343}$）は 232,011 個。全部に 1 行ずつあり、失敗はない。
- 証明書のある layer は合計 5,886,388 個（各 $\ell$ で $n=1,\dots,n_1(\ell)-1$）。$n_1$ の最大値は 27。2 個目の素数 $R$ が要った layer は 3 個。$R$ は最大 34 桁。
- `check_complete3.py 7 1000000 100000000 class26 out7/c26_0.txt.gz out7/c26_1.txt.gz --recheck 600`：欠けも余分もなし（対象の素数の集合は検査の側で作り直す）、$s,f,n_1$ は定義と一致、すべての $R$ が $\equiv1 \pmod{2\ell\cdot7^{n_1}}$ で Pocklington の判定法を通る。無作為な 600 行を計算し直して全部成立。
- 監査側の実装（`audit_p7/h_verify.py`、2 回目の監査で監査者が書いたもの。`units3.py` とは別の実装）での計算し直し：`h_verify.py 7 rand:24000:20261130`（$\ell$ の順に並べた行を 24,000 個の区間に分け、各区間から無作為に 1 行）で 24,000 行（全体の 10.3 %）、608,907 個の layer を計算し直して全部成立。2 個目の $R$ を使う 3 行（73 個の layer）は 2 通りの方法で全部成立。
- この類の $10^6$ 未満の素数は `out7/u_*.txt` に入っている。
- 独立監査（別の Claude による読み直し）は、この部分についてはまだ。

したがって系 B7 の (b) も成り立つ。

## 8. 次にできること

- 系 B7 の残り：$(2,3)$ の類は $G(7,2,3)\approx6.6\cdot10^{15}$、$(2,2)$、$(2,1)$ と $s\ge3$ はさらに大きく、この方法では届かない。
- 定理 4′ の独立監査と、証明書の全行の計算し直し（監査側の実装で 1 行あたり約 40 ミリ秒、全部で 2 コア約 80 分）。
- 閾値を Horie–Horie (2009) の Lemma 3 のものに替えると、$n_1$ が約 2 小さくなり、証明書が短くなる（結論は変わらない）。
- $p=11,13$（階数 4 の格子）。
