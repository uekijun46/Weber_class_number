# 閾値の改良に向けたメモ：Sinnott–Washington の短い式（2026-11-30、途中、未監査）

目的：Fukuda–Komatsu III と Morisawa の学位論文（§6.3）が $p=2,3$ で閾値を $\frac12\log_p\ell$ の程度にした議論（Cauchy 型の行列）を、$p=5,7$ に移す。ここまでに済んだのは「短い式」の導出と数値での確認。Cauchy 行列の議論は見通しだけで、証明はまだ。

記号は `README.md` と同じ。$p$ は奇素数、$M=p^{n+1}$、$N=n+1-s$、$u=N-s=n+1-2s$、$\Delta=\mu_{p-1}\subset(\mathbb{Z}/M)^\times$。$n\ge2s-1$ とする。

## 1. 短い式

$\chi$ を位数 $p^n$ の偶指標、$\zeta$ を標数 $\ell$ での 1 の原始 $M$ 乗根、$\mathbb{F}=\mathbb{F}_\ell(\zeta)$ とする。

**(a) Gauss 和による展開.** $R(T)=\sum_{b=1}^{\ell-1}\omega_\ell^{-1}(b)T^b/(1-T^\ell)$ とすると、標数 $0$ で
$$\tau(\bar\chi)\,L(0,\omega_\ell^{-1}\chi)=\sum_{c\in(\mathbb{Z}/M)^\times}\bar\chi(c)\,R(\zeta^c).$$
$\tau(\bar\chi)$ と $1-\zeta^{c\ell}$ は $\ell$ と素。したがって $\bmod\ \mathfrak{L}$ で、$B_{1,\omega_\ell^{-1}\chi}\equiv0$ と $\Lambda(\chi):=\sum_c\bar\chi(c)R(\zeta^c)=0$（$\mathbb{F}$ の中、$R$ の係数は $b^{-1}$）は同値。

**(b) $1+p^N$ の上での和.** $R(T)=\sum_{0<b<p^s\ell}\omega_\ell^{-1}(b)T^b/(1-T^{p^s\ell})$ とも書ける。$c=c_0(1+p^Nx)$ とすると分母は $x$ によらず、$\bar\chi$ は $1+p^N\mathbb{Z}$ の上で加法的（$2N\ge n+1$）なので、$x$ についての和で $c_0b\equiv w \pmod{p^s}$ を満たす $b$ だけが残る（$w$ は $\chi$ と $\zeta$ で決まる単数。$\zeta$ を取り替えて $w=1$ にできる）：
$$\Lambda(\chi)=p^s\sum_{c_0 \bmod p^N}\bar\chi(c_0)\,F(c_0),\qquad F(c)=\frac{1}{1-\zeta^{cp^s\ell}}\sum_{\substack{0<b<p^s\ell,\ \ell\nmid b\\ cb\equiv1\ (p^s)}}b^{-1}\zeta^{cb}.$$

**(c) 共役な指標についての和.** $\Lambda(\chi)=0$ なら $\Lambda(\chi^{\ell^i})=0$（Frobenius を施すと $\Lambda(\chi)^{\mathrm{Frob}}=\chi^\ell(\ell)\Lambda(\chi^\ell)$）。$F(c_0)$ は指標によらないので、$t\in(1+p^s)/(1+p^n)$ についての $\chi^t(c_1)\Lambda(\chi^t)$ の和を取ると、$\chi(c_1/c_0)\in\mu_{p^s}$ となる $c_0$、すなわち $c_0\in c_1\Delta$ だけが残る。$F(-c)=F(c)$。したがって：

> ある Frobenius 軌道の $\chi$ で $S(\chi)=0$ $\iff$ 対応する $\zeta$ について、すべての $c$ で $\sum_{\eta\in\Delta/\pm1}F(\eta c)=0$。

**(d) 多項式の形.** $c$ を $\zeta$ に吸収して、
$$\Psi(T)=\sum_{\eta\in\Delta/\pm1}\ \prod_{\eta'\ne\eta}\bigl(1-T^{\eta'p^s\ell}\bigr)\sum_{\substack{0<b<p^s\ell,\ \ell\nmid b\\ b\equiv\eta^{-1}\ (p^s)}}b^{-1}\,T^{\eta b}\quad\in\mathbb{F}_\ell[T]/(T^M-1)$$
とおくと、「$\gcd(\Psi,\Phi_M)=1$ なら $\ell\nmid h_n/h_{n-1}$」。項の個数は $\eta$ ごとに $\ell$ 個で、`README.md` の $S_k$（$k$ ごとに約 $\ell p^s/2$ 項、$k$ は $p^{n-s}$ 個）よりずっと短い。

Stickelberger の定理の使い方についての注意：$B_{1,\psi}$ が $\ell$ 単数なら $A(\psi^{-1})=0$（$(c-\sigma_c)\theta$ で $c=p+1$ などを取れば $c-\bar\psi(c)$ は単数）。`README.md` の補題 R は $c=2$ を使っている。

## 2. 数値での確認（`short5.py`）

$\gcd(\Psi,\Phi_M)$ の次数から数えた「$\Psi=0$ となる軌道の個数」と、定義どおりの $c_j$ から数えた「$S(\chi)=0$ となる軌道の個数」を比べた。全部一致。

- $p=5$：$\ell=3,7,11,13,19,31,101,151$、$n\le3$（$13$ は $n\le4$）。$(\ell,n)=(11,1)$ では両方とも 2 個の軌道で消える（Horie–Horie 2012 の Remark 4 の例）。ほかは $0$ 個。
- $p=7$：$\ell=3,5,13,29,43$、$n\le2$。全部 $0$ 個で一致。
- $p=3$：$\ell=7$、$n\le4$。$n=1$ で両方とも 1 個（同 Remark 3 の例）、ほかは $0$ 個。

## 3. Cauchy 行列の議論の見通し（$p=5$、証明はまだ）

$T_1=T^{5^s}$（位数 $5^N$）、$T_1^{5^u}=\theta'$（位数 $5^s$）。$\{T_1^i:0\le i<5^u\}$ は $\mathbb{F}_\ell(T_1)$ の $\mathbb{F}_\ell(\theta')$ 上の基底。$b=b_0(\eta)+5^si$ と書くと、
$$\Psi=0\iff(1-T_1^{\iota\ell})\,H_1(T_1)+(1-T_1^{\ell})\,T_1^{\kappa}H_\iota(T_1^{\iota})=0,\qquad H_\eta(X)=\sum_{i=0}^{\ell-1}\frac{X^i}{b_0(\eta)+5^si}.$$
基底で展開すると、行は $\rho=e \bmod 5^u$（$e$ は $T_1$ の指数）、未知数は $\theta'$ の冪。

- $H_1$ の部分は、行 $\rho$ に $1/(b_0+5^s\rho+5^Nj)$（$j\le\ell/5^u$）が並ぶ。$p=3$ と同じ Cauchy 型。
- $H_\iota$ の部分は、行 $\rho$ に $i'\equiv\iota^{-1}(\rho-\kappa) \pmod{5^u}$ の項が並ぶ。$i'$ は $\rho$ の 1 次式ではないが、$\{(d,d'):d\equiv\iota d' \pmod{5^N}\}$（$\mathbb{Z}[\sqrt{-1}]$ のイデアル、最短の長さ約 $5^{N/2}$）の短いベクトルの方向に行を等差的に取れば、折り返しのない範囲で 1 次式になる。そのとき 2 つの部分を横に並べた行列は、行の助変数が共通の Cauchy 行列になる。
- 取れる行は約 $5^u/5^{N/2}=5^{(u-s)/2}$ 個、列は約 $4\ell/5^u$ 個。行が列より多ければよいので、$5^{(3u-s)/2}\gtrsim4\ell$、すなわち
$$n\approx\tfrac73s+\tfrac23\log_5(c\,\ell).$$
今の $n_0\approx2s-1+2\log_5(2\sqrt2\,\ell)$ と比べると、$\ell\approx10^6$、$s=1$ で約 19 が約 9 になる。

確かめていないこと：$(1-T_1^{\iota\ell})$、$(1-T_1^\ell)$ を掛けてできる 4 つの部分の列の値が重ならないこと（重なると係数が打ち消しうる）、折り返しの範囲、$\theta'$ の冪のずれが行によらないようにする条件、Cauchy 行列が最大階数であることから矛盾を導く最後の一歩。$p=7$（$\Delta/\pm1$ が 3 個、六角格子）も同じ形になるはず。

## 4. 次

1. §3 を $p=5$ で証明に起こす。先に、行列の階数を小さい $(\ell,n)$ で数値的に調べる。
2. 証明できたら、閾値を入れ替えて証明書を作り直す（今の証明書は今の閾値までの layer を全部覆っているので、そのまま有効）。
3. 出典：Morisawa の学位論文の Lemma 6.5、6.12、6.13（Fukuda–Komatsu の補題）、Washington の本の §16.2。
