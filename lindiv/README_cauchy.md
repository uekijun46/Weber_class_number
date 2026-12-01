# 閾値の改良：短い式と Cauchy 型の行列（$p=5,7$、2026-11-30）

未査読。議論と計算は Claude による。独立監査の結果は冒頭の「監査」の項に書く（まだなら「未監査」）。経緯と途中の版は `NOTES_short_form.md`。

**監査（2026-11-30）：** 独立監査（別の Claude）の報告は `docs/audit_cauchy.md`。主張を壊す誤り (A) は見つからず、反例もなかった。本文の修正が要る点 (B) 4 件と軽い点 (C) のうち本文に関わるものは、この版で直した。監査側が自前の実装で確かめた範囲：定理 S の証明の中の等式（$\mathbb{F}_\ell(\zeta)$ の中で 38 組、880 個の等式）、§2 の等式 83 件、命題 C の条件 1〜4（$p=5$ で 1,860 個、$p=7$ で 1,322 個の配置）、結論 $\gcd(\Psi,\Phi_M)=1$ の直接の確認（596 個の layer）。確かめていないもの：補題 R と今の閾値（前提として扱った）、$p\ge11$。人による確認はまだ受けていない。

**§7（上限を上げる計算）の監査（2026-12-01）：** 上の監査は §1〜§5 についてのもの。§7 は別の独立監査を受けた（`docs/audit_cert.md`）。主張を壊す点 (A) が 1 件あった：$n\ge n_{\mathrm{old}}$ に使う `README.md` の定理 1 には仮定 $\ell-1>5^s(5^s-1)$ があり、$10^6\le\ell<10^7$ の 926 個の素数はこれを満たさない（定理 1′ の確認が要る）。この確認を行い（926 個とも成立、監査側の実装の結果と一致）、検査器とワークフローに組み込んだ。ほかの指摘 (B) 3 件、(C) 8 件も反映した（§7 の最後）。人による確認はまだ受けていない。

**§7 の $p=7$ の監査（2026-12-01）：** `docs/audit_cert_p7.md`。主張を壊す点はなく、$p=5$ の定理 1′ に当たる見落としも $p=7$ にはない。指摘 (B) 3 件、(C) 5 件は反映した（§7 の最後）。

目的：`README.md`（$p=5$）、`README_p7.md`（$p=7$）の「大きい $n$ の定理」の閾値 $n_0(\ell)$、$n_1(\ell)$（以下まとめて $n_{\mathrm{old}}(\ell)$）より小さい $n$ でも $\ell\nmid h_n/h_{n-1}$ を言い、円単数の証明書で確かめる layer を減らす。方法は Fukuda–Komatsu III、Morisawa の学位論文 §6.3 が $p=2,3$ で使ったもの（Sinnott–Washington の短い式と Cauchy 型の行列）を $p\ge5$ に移したもの。

## 0. 記号

$p\in\{5,7\}$、$\ell\ne p$ は奇素数。$f$ は $\ell$ の $\bmod p$ での位数、$p^s\,\|\,\ell^f-1$。$h_n=h(k_{p^n})$。
$n\ge2s$ とし、$M=p^{n+1}$、$N=n+1-s$、$u=N-s=n+1-2s\ge1$。$p^N\cdot p^s=M$、$2N\ge n+1$。
$\Delta=\mu_{p-1}\subset(\mathbb{Z}/M)^\times$、$r=(p-1)/2$。$w=g^{p^n} \bmod M$、$g=2$（$p=5$）、$g=3$（$p=7$）とする（$\Delta$ の位数 $p-1$ の元）。$\Delta/\pm1$ の代表を $\eta\in E=\{1,w,\dots,w^{r-1}\}$ と取る（整数 $\bmod M$）。配置（§3）が条件を満たすかどうかは $w$ の取り方によるので、証明書はこの $w$ についてのもの（監査の指摘 B1）。
$\chi$ は位数 $p^n$ の偶指標（$(\mathbb{Z}/M)^\times\to\bar{\mathbb{F}}_\ell^\times$、核は $\Delta$）。$S(\chi)=\sum_{0<a<\ell M/2,\ (a,p\ell)=1}\chi(a)a^{-1}$。`README.md` の補題 R：すべての $\chi$ で $S(\chi)\ne0$ なら $\ell\nmid h_n/h_{n-1}$（$p=7$ でも同じ）。

$\eta\in E$ に対し $b_0(\eta)\in(0,p^s)$ を $b_0(\eta)\equiv\eta^{-1} \pmod{p^s}$ で定める。
$$\Psi(T)=\sum_{\eta\in E}\ \prod_{\eta'\in E,\ \eta'\ne\eta}\bigl(1-T^{\eta'p^s\ell}\bigr)\sum_{\substack{0<b<p^s\ell,\ \ell\nmid b\\ b\equiv\eta^{-1}\ (p^s)}}b^{-1}\,T^{\eta b}\ \in\ \mathbb{F}_\ell[T]/(T^M-1)$$
（$b^{-1}$ は $\bmod \ell$ の逆元、指数は $\bmod M$）。

## 1. 定理 S（短い式、十分条件）

**定理 S.** （$n\ge2s-1$ で成り立つ。$u\ge1$ は使わない。）$\bar{\mathbb{F}}_\ell$ のどの原始 $M$ 乗根 $\zeta$ でも $\Psi(\zeta)\ne0$ なら、位数 $p^n$ のすべての $\chi$ で $S(\chi)\ne0$。したがって $\ell\nmid h_n/h_{n-1}$。

逆は $s\ge2$ では成り立たない（`NOTES_short_form.md` の §1 の訂正。知られている例はどれも $n=2s-1$）。

**証明.** ある $\chi$ で $S(\chi)=0$ として、$\Psi(\zeta')=0$ となる原始 $M$ 乗根 $\zeta'$ を作る。原始 $M$ 乗根 $\zeta\in\bar{\mathbb{F}}_\ell$ を 1 つ固定する。

*(1) Frobenius.* $S(\chi)$ の定義で $a^{-1}\in\mathbb{F}_\ell$ なので $S(\chi)^{\ell^k}=S(\chi^{\ell^k})$。$p$ は奇数で $p^s\,\|\,\ell^f-1$ だから、$\ell^{fk} \bmod p^n$（$k\ge0$）は $\tau\equiv1 \pmod{p^s}$ を満たす剰余の全体 $\mathcal{T}=(1+p^s\mathbb{Z})/(1+p^n\mathbb{Z})$ を動く。よって $\tau\in\mathcal{T}$ のすべてで $S(\chi^\tau)=0$。

*(2) $S$ から $\Lambda$ へ.* $R(T)=\bigl(\sum_{b=1}^{\ell-1}b^{-1}T^b\bigr)/(1-T^\ell)$ とし、
$$\Lambda(\chi)=\sum_{c\in(\mathbb{Z}/M)^\times}\bar\chi(c)\,R(\zeta^c)\ \in\bar{\mathbb{F}}_\ell$$
とおく（$\zeta^{c\ell}\ne1$）。主張：$S(\chi)=0$ なら $\Lambda(\chi)=0$。

標数 $0$ で示す。$\zeta_0$ を $\mathbb{C}$ の原始 $M$ 乗根、$\chi_0$ を位数 $p^n$ の偶指標、$\omega$ を $\bmod \ell$ の Teichmüller 指標（$\mathbb{Q}(\zeta_{\ell-1})$ の $\ell$ の上の素イデアルを 1 つ決める）、$\psi=\chi_0\omega^{-1}$（導手 $F=\ell M$）、$R_0(T)=\sum_{b=1}^{\ell-1}\omega^{-1}(b)T^b/(1-T^\ell)$ とする。$z=\zeta_0^{c\ell}$ は $1$ でない $M$ 乗根なので $1/(1-z)=-\frac1M\sum_{k=0}^{M-1}kz^k$。また $\chi_0$ は原始的なので、すべての整数 $a$ で $\sum_c\bar\chi_0(c)\zeta_0^{ca}=\chi_0(a)\tau(\bar\chi_0)$。$a=b+\ell k$ とおくと $1\le a<F$、$\ell\nmid a$、$k=\lfloor a/\ell\rfloor$ で、
$$\sum_c\bar\chi_0(c)R_0(\zeta_0^c)=-\frac{\tau(\bar\chi_0)}{M}\sum_{a=1}^{F-1}\Bigl\lfloor\frac a\ell\Bigr\rfloor\psi(a).$$
$\lfloor a/\ell\rfloor=(a-(a \bmod \ell))/\ell$ で、$\sum_a\psi(a)(a \bmod \ell)=\sum_{b=1}^{\ell-1}\omega^{-1}(b)\,b\sum_{k \bmod M}\chi_0(b+\ell k)=0$。よって右辺は $-\tau(\bar\chi_0)\cdot\frac1{M\ell}\sum_a\psi(a)a=-\tau(\bar\chi_0)B_{1,\psi}$。

左辺は $\ell$ で整（$1-\zeta_0^{c\ell}$ は $p$ を割る）。$\mathfrak{L}$ を、$\omega$ を決めるのに選んだ素イデアルの上にある $\mathbb{Q}(\zeta_0,\zeta_{\ell-1})$ の素イデアルとする。$\tau(\bar\chi_0)$ は $\mathfrak{L}$ で単数（$\tau(\chi_0)\tau(\bar\chi_0)=M$）なので、$B_{1,\psi}$ も $\mathfrak{L}$ で整。$\mathfrak{L}$ を法として、$\omega^{-1}(b)\equiv b^{-1}$、$\Lambda(\chi)\equiv-\tau(\bar\chi_0)B_{1,\psi}$（$\chi$ は $\chi_0$ の還元、$\zeta$ は $\zeta_0$ の還元。どの $\chi$、$\zeta$ もこうして得られる）。一方、`README.md` の補題 R の証明の 3 より $(2-\psi^{-1}(2))B_{1,\psi}\equiv-S(\chi)$、$2-\psi^{-1}(2)\equiv2(1-\bar\chi(2))$。$p=5,7$ では $2^{p-1}\not\equiv1 \pmod{p^2}$ なので $2\notin\Delta$、$\chi(2)\ne1$ で、$2(1-\bar\chi(2))\ne0$。したがって $S(\chi)=0$ なら $B_{1,\psi}\equiv0$、$\Lambda(\chi)=0$。(1) と合わせて、すべての $\tau\in\mathcal{T}$ で $\Lambda(\chi^\tau)=0$。

*(3) $1+p^N$ の上の和.* 多項式として $\sum_{0<b<p^s\ell,\ \ell\nmid b}b^{-1}T^b=\bigl(\sum_{b=1}^{\ell-1}b^{-1}T^b\bigr)\sum_{j<p^s}T^{\ell j}$、$1-T^{p^s\ell}=(1-T^\ell)\sum_{j<p^s}T^{\ell j}$。$\zeta^{cp^s\ell}\ne1$ なので
$$R(\zeta^c)=\frac{1}{1-\zeta^{cp^s\ell}}\sum_{0<b<p^s\ell,\ \ell\nmid b}b^{-1}\zeta^{cb}.$$
$U=\{1+p^Nx \bmod M:x \bmod p^s\}$ は位数 $p^s$ の部分群で、$2N\ge n+1$ より $(1+p^Nx)(1+p^Ny)\equiv1+p^N(x+y)$。$\chi$ の核は $\Delta$ なので $\theta_\chi=\bar\chi(1+p^N)$ は原始 $p^s$ 乗根、$\bar\chi(1+p^Nx)=\theta_\chi^x$。$\vartheta=\zeta^{p^N}$ も原始 $p^s$ 乗根なので、$\theta_\chi=\vartheta^{-v}$ となる $v\in(\mathbb{Z}/p^s)^\times$ がただ 1 つある。$c=c_0(1+p^Nx)$ とすると $\zeta^{cb}=\zeta^{c_0b}\vartheta^{c_0bx}$、$\zeta^{cp^s\ell}=\zeta^{c_0p^s\ell}$。$x$ について足すと $\sum_x\vartheta^{(c_0b-v)x}$ は $c_0b\equiv v \pmod{p^s}$ のとき $p^s$、それ以外は $0$。したがって、$(\mathbb{Z}/M)^\times/U$ の代表系 $C_0$ について
$$\Lambda(\chi)=p^s\sum_{c_0\in C_0}\bar\chi(c_0)\,F_v(c_0),\qquad F_v(c)=\frac{1}{1-\zeta^{cp^s\ell}}\sum_{\substack{0<b<p^s\ell,\ \ell\nmid b\\ cb\equiv v\ (p^s)}}b^{-1}\zeta^{cb}.$$
（$\bar\chi(c)F_v(c)$ は $c$ の $U$ 剰余類だけで決まる：$F_v(c_0(1+p^Nx))=\vartheta^{vx}F_v(c_0)$。）$\tau\equiv1 \pmod{p^s}$ なら $\theta_{\chi^\tau}=\theta_\chi$ なので、$\chi^\tau$ でも同じ $v$、同じ $F_v$ で $\Lambda(\chi^\tau)=p^s\sum_{c_0}\bar\chi(c_0)^\tau F_v(c_0)$。

*(4) $\tau$ についての和.* $c_1\in(\mathbb{Z}/M)^\times$ を取る。位数が $p$ 冪の 1 の冪根 $\varepsilon$（位数は $p^n$ 以下）について、$\sum_{\tau\in\mathcal{T}}\varepsilon^\tau=\varepsilon\sum_{y \bmod p^{n-s}}(\varepsilon^{p^s})^y$ は、$\varepsilon^{p^s}=1$ のとき $p^{n-s}\varepsilon$、それ以外は $0$。$\varepsilon=\chi(c_1/c_0)$ では、$\varepsilon^{p^s}=1$ は $(c_1/c_0)^{p^s}\in\Delta$、すなわち $c_0\in c_1\Delta U$ と同値（$(\mathbb{Z}/M)^\times=\Delta\times(1+p\mathbb{Z})/(1+M\mathbb{Z})$ で、後者の巡回群の $p^s$ 乗して $1$ になる元の全体が $U$）。$\Delta\cap U=\{1\}$ なので、$C_0$ が $\delta c_1$（$\delta\in\Delta$）を含むように取れば、
$$0=\sum_{\tau\in\mathcal{T}}\chi(c_1)^\tau\Lambda(\chi^\tau)=p^n\sum_{\delta\in\Delta}F_v(\delta c_1).$$
$F_v(-c)=F_v(c)$（$b\mapsto p^s\ell-b$ と置き換える：$b^{-1}$ は符号を変え、$\zeta^{-cb}$ は $\zeta^{-cp^s\ell}\zeta^{cb'}$ になり、$-z^{-1}/(1-z^{-1})=1/(1-z)$）。$\ell$ は奇数なので $\sum_{\eta\in E}F_v(\eta c_1)=0$。これがすべての $c_1$ で成り立つ。

*(5) $\Psi$ へ.* $c_1\equiv v \pmod{p^s}$ となる $c_1\in(\mathbb{Z}/M)^\times$ を取り、$\zeta'=\zeta^{c_1}$（原始 $M$ 乗根）とおく。$F_v(\eta c_1)$ の和の条件 $\eta c_1b\equiv v$ は $b\equiv\eta^{-1} \pmod{p^s}$ になり、$\zeta^{\eta c_1b}=\zeta'^{\eta b}$。$\sum_\eta F_v(\eta c_1)=0$ に $\prod_{\eta\in E}(1-\zeta'^{\eta p^s\ell})\ne0$ を掛けると $\Psi(\zeta')=0$。∎

## 2. 項の種類

$T_1=T^{p^s}$ とする。$\eta\in E$ に対し $\kappa(\eta)=(\eta b_0(\eta)-1)/p^s \bmod p^N$（$\eta b_0(\eta)\equiv1 \pmod{p^s}$）。$b=b_0(\eta)+p^si$（$0\le i<\ell$）と書くと $T^{\eta b}=T\cdot T_1^{\kappa(\eta)+\eta i}$。積 $\prod_{\eta'\ne\eta}(1-T_1^{\eta'\ell})$ を展開すると
$$\Psi(T)=T\cdot Q(T_1),\qquad Q(T_1)=\sum_{(\eta,A)}(-1)^{|A|}\sum_{\substack{0\le i<\ell\\ \ell\nmid b_0(\eta)+p^si}}\frac{T_1^{\,o(\eta,A)+\eta i}}{b_0(\eta)+p^si},$$
$A$ は $E\setminus\{\eta\}$ の部分集合、$o(\eta,A)=\kappa(\eta)+\ell\sum_{\eta'\in A}\eta' \bmod p^N$。組 $(\eta,A)$ を「種類」と呼ぶ。$r\cdot2^{r-1}$ 個（$p=5$ で 4 個、$p=7$ で 12 個）。

## 3. 命題 C

$\theta'$ を原始 $p^s$ 乗根、$K_0=\mathbb{F}_\ell(\theta')$ とする。種類 $(\eta,A)$ の項 $i$ の指数を $e=o(\eta,A)+\eta i \bmod p^N\in[0,p^N)$ とし、その「行」を $e \bmod p^u$、「冪」を $\lfloor e/p^u\rfloor \bmod p^s$ と呼ぶ。行 $\rho$ にある項は、種類ごとに $i\equiv\eta^{-1}(\rho-o(\eta,A)) \pmod{p^u}$、$0\le i<\ell$ のもの（$\ell\mid b_0+p^si$ のものも、ここでは形式的に数える）。

**命題 C.** 整数 $d,\rho_0,K$ が次を満たすとする。$\eta\in E$ に対し $d_\eta$ は $\eta^{-1}d \bmod p^N$ の絶対値最小の代表。

1. $0\le\rho_0+td<p^u$（$0\le t<K$）、$1\le K\le\ell$、$\ell\nmid d$（最後の条件は証明では使わない。検査では課している）。
2. どの種類 $(\eta,A)$ についても、行 $\rho_t=\rho_0+td$ の項の（添字、冪）の組の集合は、行 $\rho_0$ のそれの添字に $td_\eta$ を足したものに等しい（$0\le t<K$）。行 $\rho_0$ に項のある種類では $\ell\nmid d_\eta$。
3. 行 $\rho_0$ の項（列と呼ぶ）の個数 $c$ について $c\ge1$、$K\ge2c$。
4. 列 $(\eta,A,i)$ に対し $y=-(b_0(\eta)+p^si)(p^sd_\eta)^{-1}\in\mathbb{F}_\ell$ とおく。ほかのどの列の $y$ とも等しくない $y$ を持つ列がある。

このとき、どの原始 $p^N$ 乗根 $t_1$ でも $Q(t_1)\ne0$。したがってどの原始 $M$ 乗根 $\zeta$ でも $\Psi(\zeta)\ne0$。

**証明.** $Q(t_1)=0$ とする。$\theta'=t_1^{p^u}$ は原始 $p^s$ 乗根。$[\mathbb{F}_\ell(t_1):\mathbb{F}_\ell]$ は $\ell$ の $\bmod p^N$ での位数 $fp^{N-s}$、$[K_0:\mathbb{F}_\ell]=f$ なので、$[\mathbb{F}_\ell(t_1):K_0]=p^u$。$t_1$ は $X^{p^u}-\theta'$ の根だから、$1,t_1,\dots,t_1^{p^u-1}$ は $K_0$ 上 1 次独立。$Q$ の $T_1^e$ の係数を $q_e\in\mathbb{F}_\ell$ とすると $Q(t_1)=\sum_{\rho<p^u}t_1^\rho\sum_{m<p^s}q_{\rho+p^um}\theta'^m$ なので、どの行 $\rho$ でも
$$\sum_{\text{行 }\rho\text{ の項},\ \ell\nmid b_0+p^si}\frac{(-1)^{|A|}\,\theta'^{\,m}}{b_0(\eta)+p^si}=0\qquad(m\text{ は項の冪}).$$
行 $\rho_t$ に使う。2 により、行 $\rho_t$ の項は、列 $\gamma=(\eta,A,i_\gamma)$（冪 $m_\gamma$）ごとに添字 $i_\gamma+td_\eta$、冪 $m_\gamma$ の項 1 個。その分母は $b_0(\eta)+p^si_\gamma+p^sd_\eta t=p^sd_\eta(t-y_\gamma)$。$\ell\mid$ 分母 は $t\equiv y_\gamma$ と同値。$r_\gamma=(-1)^{|A|}\theta'^{m_\gamma}/(p^sd_\eta)\ne0$、
$$G(X)=\sum_\gamma\frac{r_\gamma}{X-y_\gamma}\in K_0(X)$$
とおくと、$t \bmod \ell$ がどの $y_\gamma$ とも異なる行 $\rho_t$ では $G(t)=0$。$K\le\ell$ なので $t=0,\dots,K-1$ は $\bmod \ell$ で相異なり、相異なる $y_\gamma$ の個数は $c$ 以下だから、そのような $t$ は $K-c\ge c$ 個以上ある。$y$ ごとに留数をまとめる：$G=\sum_{y}R_y/(X-y)$、$R_y=\sum_{\gamma:y_\gamma=y}r_\gamma$。4 により、ある $y$ で $R_y=r_\gamma\ne0$ なので $G\ne0$。$R_y\ne0$ である $y$ の個数を $c'\le c$ とすると、$G$ は次数 $c'-1$ 以下の $0$ でない多項式を $c'$ 次の多項式で割ったもので、零点は $c'-1$ 個以下。$c$ 個以上の零点を持つことに反する。∎

**系.** $(\ell,n)$ に命題 C の条件を満たす $(d,\rho_0,K)$ があれば $\ell\nmid h_n/h_{n-1}$（命題 C、定理 S、補題 R）。

## 4. 配置の証明書と検査

$n_c(\ell)$：$n_c\le n<n_{\mathrm{old}}(\ell)$ のすべての $n$ に配置 $(d,\rho_0,K)$ が見つかっている最小の値（$2s\le n_c\le n_{\mathrm{old}}$）。配置が見つからないことは何も意味しない（$n_c$ が大きくなるだけ）。

- `cfg_gen.py p lo hi r m`：素数ごとに 1 行 `ell s f nold nc d:rho0:K ...`（$n=n_c,\dots,n_{\mathrm{old}}-1$ の順）。探索は `cauchy_p.py` の `find`：$d$ は $(p^N,w)$ の Euclid の互除法の余り、$\rho_0$ は種を固定した乱数、$K=2c$。
- `cfg_check.py p lo hi file...`：`cfg_gen.py`、`cauchy_p.py`、`units3.py` を使わない検査。各行について、$\ell$ が素数であること、$s,f,n_{\mathrm{old}}$ が定義と合うこと、$2s\le n_c\le n_{\mathrm{old}}$、$n_c\le n<n_{\mathrm{old}}$ の各 $n$ の配置が命題 C の条件 1〜4 を満たすこと（種類の定義から行ごとに項を作り直して比べる）を確かめ、$[lo,hi)$ の奇素数 $\ell\ne p$ が 1 回ずつ現れることを確かめる。合格は、最後の行が `PASS`（欠け、余分、問題がどれも 0）で終了コードが 0 のとき（監査の指摘 B2）。
- 種類の一覧が $\Psi$ を再現すること（§2 の等式）は、$p=5$（$\ell=13,7,101,251$）、$p=7$（$\ell=3,5,13,29,43,97$）で、$\mathbb{F}_\ell[T]/(T^M-1)$ の元として確かめた（$p=5$ は $s=1,2,3$、$p=7$ は $s=1,2$）。
- 定理 S の数値での確認：$s=1$ では $\Psi$ の零点と $S(\chi)$ の零点の個数が一致する（`short5.py`。$(p,\ell,n)=(5,11,1)$、$(3,7,1)$ の消える例を含む）。$s\ge2$ では一致しない例がある（$p=3$、$\ell=73,829$、$n=3$。$\Psi$ だけが消える。定理 S とは矛盾しない）。

## 5. 結果

証明書：`cfg/cfg5.txt.gz`、`cfg/cfg7.txt.gz`（`cfg_gen.py p 3 1000000 0 1`）。検査：`cfg_check.py p 3 1000000 cfg/cfgp.txt.gz` がどちらも `PASS`（$p=5$ で約 40 秒）。監査側も $p=7$ の全部と $p=5$ の $\ell\le645581$ までを `cfg_check.py` で通し、別の実装との突き合わせ（53,229 個の配置）で食い違いがないことを確かめている。

| | 素数の個数 | 配置の個数 | $n<n_{\mathrm{old}}$ の layer | $n<n_c$ の layer | 比 | $n_c-2s$ の範囲（最頻） |
|---|---|---|---|---|---|---|
| $p=5$、$\ell<10^6$ | 78,496 | 812,672 | 1,423,020 | 610,348 | 0.429 | 1〜9（6） |
| $p=7$、$\ell<10^6$ | 78,496 | 860,528 | 1,422,038 | 561,510 | 0.395 | 1〜7（6） |

- どの素数でも $n_c<n_{\mathrm{old}}$（配置が 1 つも見つからない素数はない）。
- 生成は 1 素数あたり数十ミリ秒（乱数による探索が遅い）。検査は 1 素数あたり約 0.5 ミリ秒。

## 6. 使い方と見積もり（上限を上げる計算の前に書いた分。実際の計算は §7）

系 A（`README.md`）、系 A7（`README_p7.md`）は、今の証明書（$n<n_{\mathrm{old}}(\ell)$ の全部）で成り立っており、この文書には依存しない。この文書の結果を使うと、$n<n_c(\ell)$ の円単数の証明書と、$n_c\le n<n_{\mathrm{old}}$ の配置と、$n\ge n_{\mathrm{old}}$ の定理で同じ結論が出る。上限を上げる計算では、円単数の証明書を $n<n_c(\ell)$ だけ作ればよい。これはこの文書が独立監査を通ってから行う。

**上限を上げる計算の見積もり（2026-11-30、$\ell\approx10^6$ の 300 個の素数で測った）.**

| | 円単数の証明書（$n<n_{\mathrm{old}}$） | 同（$n<n_c$） | 補助素数 $R$ の大きさ |
|---|---|---|---|
| $p=5$ | 20.5 ミリ秒／素数 | 9.6 ミリ秒／素数（8.5 layer） | 93 ビット以下 → 67 ビット以下 |
| $p=7$ | 41.9 ミリ秒／素数 | 22.4 ミリ秒／素数（7.4 layer） | 117 ビット以下 → 70 ビット以下 |

- $R\equiv1 \pmod{2\ell p^{n_c}}$ で足りるので $R$ が小さくなる。$s=1$ の素数（大部分）では $\ell<10^8$ まで 64 ビットに収まる見込みで、そのときは多倍長演算が要らない実装にできる（未実装）。
- 配置の探索は、乱数ではなく構成的に $\rho_0$ を選ぶ形に直せば、検査と同じ程度（1 ミリ秒以下）になるはず（未実装）。
- 素数の個数：$10^7$ まで約 $5.9\cdot10^5$ 個、$10^8$ まで約 $5.7\cdot10^6$ 個、$10^9$ まで約 $5.1\cdot10^7$ 個。$p=5$ の円単数の証明書は、今の閾値のままなら $10^7$ まで約 3.4 コア時間、$10^8$ まで約 33 コア時間。$n<n_c$ だけなら約 1.6 コア時間と約 15 コア時間（配置の探索を直したあとの見積もり。今の探索のままだと探索の方が長くかかり、得にならない）。$10^8$ 以上は GitHub Actions 向き。
- 証明書の大きさは 1 素数あたり約 80 バイト（圧縮後、配置と円単数の合計）。$10^8$ までで約 0.5 GB になり、リポジトリには置けない。区間ごとの要約と再生成の手順を置く形にする必要がある。

$p\ge11$：$E$ が 5 個以上になり、$d_\eta$ が全部小さい $d$ は階数 4 以上の格子の短いベクトル。定理 S と命題 C はそのまま成り立つはず（定理 S の (2) で $2^{p-1}\not\equiv1 \pmod{p^2}$ を使う）が、$d$ の探し方を変える必要がある。未着手。

## 7. 上限を上げる計算（2026-11-30 夜〜12-01。独立監査 `docs/audit_cert.md`、指摘は反映済み）

§6 の「未実装」のうち、配置の探索の高速化と、$n<n_c(\ell)$ だけの円単数の証明書は実装した。

**主張.** $p=5$：$10^6\le\ell<10^7$ のすべての素数 $\ell$ は、どの $n$ でも $h(k_{5^n})$ を割らない。系 A（`README.md`）と合わせて、$10^7$ 未満のすべての素数についてそうなる。

$p=7$：$10^6\le\ell<10^7$ のすべての素数 $\ell$ は、どの $n$ でも $h(k_{7^n})$ を割らない。系 A7（`README_p7.md`）と合わせて、$10^7$ 未満のすべての素数についてそうなる（下の「結果：$p=7$」）。

$p=5$ の $10^7\le\ell<10^8$ も計算と検査が済み、全部の行の円単数の条件が別の実装で計算し直された（下の「結果：$p=5$、$10^7\le\ell<10^8$」）。したがって **$p=5$ では $10^8$ 未満の素数はどの $n$ でも $h(k_{5^n})$ を割らない。** ただし $10^7$ 以上の範囲の計算は、独立監査を別には受けていない（プログラムと手順は、$10^6\le\ell<10^7$ の監査とその指摘の反映を経たもの。監査側の自前の実装による全行の計算し直しは、この範囲では行われていない）。

**証明の組み立て**（$\ell$ ごと）。

$p=7$ では、定理 1 を `README_p7.md` の定理 3（仮定なし）、補題 U を同じ文書の円単数の証明書の約束に読み替える。以下は $p=5$ の形で書く。

- $n\ge n_{\mathrm{old}}(\ell)$：`README.md` の定理 1。**定理 1 には仮定 $\ell-1>5^s(5^s-1)$ がある。** これを満たさない素数（この範囲で 926 個：$s=5$ の 757 個のうち 739 個と、$s\ge6$ の 187 個の全部）では定理 1′ を使い、その確認（`small_ell.py`）が要る。最初の版ではこれを落としていた（監査の指摘 A1）。$p=7$ の定理 3（`README_p7.md`）にはこの種の仮定がない。
- $n_c(\ell)\le n<n_{\mathrm{old}}(\ell)$：命題 C の配置と定理 S（§1〜§3）。
- $1\le n<n_c(\ell)$：円単数の証明書（`README.md` の補題 U。補題 U が layer $n$ に要るのは $R\equiv1 \pmod{2\ell p^{n+1}}$ なので、$R\equiv1 \pmod{2\ell p^{n_c}}$ で $n<n_c$ の全部に使える）。

**プログラム.**

- `cfg_find.py`：配置の探索。候補 $(d,\rho_0)$ の判定を、行を全部作らずに種類ごとの不等式で行う（条件 2 は、$i_0=\eta^{-1}(\rho_0-o)\bmod p^u$、$W=(K-1)|d_\eta|$ として、$d_\eta>0$ なら $i_0<p^u-W$ かつ $(i_0-\ell)\bmod p^u<p^u-W$、$d_\eta<0$ なら $i_0\ge W$ かつ $(i_0-\ell)\bmod p^u\ge W$ で足りる）。1 素数あたり約 1 ミリ秒（$p=5$）、約 1.5 ミリ秒（$p=7$）。乱数は自前の線形合同法で、種は $(p,\ell,n)$ から決めるので、同じ入力から同じ出力が出る。この判定は信用しない：書き出した配置は全部、検査器が定義から確かめ直す。$n_c$ は `cfg/` の値とほぼ同じ（$\ell\approx10^6$ の 65 個の素数で 4 個が 1 だけ大きい。試行回数を増やせば揃うが、全体では遅くなる）。
- `cert_gen.py p lo hi`：素数ごとに 1 行 `ell s f nold nc R [n:R' ...] | d:rho0:K ...`。`|` の前は $1\le n<n_c$ の円単数の証明書、後ろは $n=n_c,\dots,n_{\mathrm{old}}-1$ の配置。円単数の証明書の約束は `units3.py` のものの閾値を $n_c$ に替えたもの：$R\equiv1 \pmod{2\ell p^{n_c}}$、$\zeta$ は「$x=2,3,\dots$ のうち $z=x^{(R-1)/p^{n_c}}$ の位数がちょうど $p^{n_c}$ になる最初のもの」から layer $n$ では $\zeta=z^{p^{n_c-n-1}}$（行にある $n_{\mathrm{old}}$ ではなく $n_c$ を使う）。区間を分けて作ってつなげても、1 回で作っても、同じファイルになる。
- `cert_check.py p lo hi file... [--small FILE]...`：`cert_gen.py`、`cfg_find.py` を使わない検査。各行について、(1) $\ell$ が素数、$s,f,n_{\mathrm{old}}$ が定義どおり、$2s\le n_c\le n_{\mathrm{old}}$、(2) 配置が $n_{\mathrm{old}}-n_c$ 個あって命題 C の条件 1〜4 を満たす（`cfg_check.py` の `check_cfg`）、(3) $R$ と $R'$ が $\equiv1 \pmod{2\ell p^{n_c}}$ で素数（Pocklington の判定、検査器の中に書いてある）、例外の layer が $[1,n_c)$ に入る、(4) $p=5$ で $\ell-1\le5^s(5^s-1)$ の素数は、`--small` のファイル（`small_ell.py` の出力）に同じ $s,f$ で `ok` とある、を確かめ、$[lo,hi)$ の奇素数 $\ell\ne p$ が 1 回ずつ現れることを確かめる。数は符号や先頭の 0 のない 10 進表記だけを受け付ける。
  - **この検査の `PASS` は、円単数の条件そのもの（補題 U、U′）を含まない。** $R$ を同じ形の別の素数に替えたファイルも `PASS` になる。円単数の条件は計算し直すしかない：`--view FILE` で `ell s f nc R ...` の形に書き出し、監査側の検証器 `audit_p7/h_verify.py`（生成側のものを何も読み込まない。逆にこの検証器は $R$ の素数性や例外の layer の範囲を見ないので、`cert_check.py` と組で使う）にかける。`--units K` は無作為な $K$ 行を生成側の実装で計算し直すだけ。
  - (4) の `ok` の中身（定理 1′ の計算）もこの検査は計算し直さない。監査側の実装は `audit_cert/d_thm1p.py`。
- `cert_collect.py`：区間ごとの `--summary` の行を集め、区間が $[lo,hi)$ を隙間も重なりもなく覆い、どれも `PASS` であることを見る。集計の道具で、証明書そのものは読まない。
- `units3.py` の変更：`certify` に `top`（$n_c$）を渡せるようにした。$s\ge3$ で使う離散対数の表の大きさを $\sqrt{\ell\cdot(\text{個数})}$ 程度に変えた（`Dlog2`。値は同じで、$s=3,4$ が約 10 倍速くなる。表は $2^{23}$ 個まで）。

**1 素数あたりの時間は $s$ で決まる**（$p=5$、$\ell\approx5\cdot10^6$、Python、1 コア）：$s=1$ で約 0.4 ミリ秒、$s=2$ で約 3 ミリ秒、$s=3$ で 0.03 秒、$s=4$ で 0.13 秒、$s=5$ で 0.55 秒、$s=6$ で 2.8 秒、$s=7$ で 20 秒。$s$ が 1 増えると素数は $1/p$ に減り、時間は $p$ 倍前後になるので、どの $s$ も全体に同じ程度の時間を使う。§6 の「1 素数あたり 9.6 ミリ秒」は、この平均。

**結果：$p=5$、$10^6\le\ell<10^7$**（手元の 2 コア、9 個の区間、実時間 61 分、合計 6,648 コア秒）。

| 素数 | $n<n_{\mathrm{old}}$ の layer | 円単数の証明書（$n<n_c$） | 配置 | 例外の layer | $n_c$ の最大 | $R$ | 定理 1′ が要る素数 |
|---|---|---|---|---|---|---|---|
| 586,081 | 12,535,856 | 5,214,045（41.6 %） | 7,321,811 | 11 | 28 | 93 ビット以下 | 926 |

- `cert_check.py`（`--small` つき）：9 個の区間とも `PASS`（欠け 0、余分 0、問題 0）。`cert_collect.py`：`PASS`。
- 定理 1′：`small_ell.py 1000000 10000000`（4 つの区間に分けて実行、`out5c/small_*.txt`）で 926 個とも `ok`。監査側の実装 `audit_cert/d_thm1p.py` の結果と、判定も「使った組の個数」も一致。
- $n_c-2s$ の分布：6 が 1,219 個、7 が 353,267 個、8 が 229,678 個、9 が 1,911 個、10 が 6 個。$n_c=n_{\mathrm{old}}$ の素数はない。
- $s$ の分布：$s=1$ が 468,853 個、2 が 93,796 個、3 が 18,718 個、4 が 3,770 個、5 が 757 個、6 が 151 個、7 が 29 個、8 が 6 個、9 が 1 個（$\ell=7812499$。この 1 個に約 20 分と見ている。単独では測っていない）。
- 円単数の条件の計算し直し：
  - 監査（`docs/audit_cert.md`）：監査側が今回書いた検証器 `audit_cert/c_units.py` で、$s\le6$ の全部の行と $s=7$ の 1 行（5,214,045 個の layer のうち 5,213,253 個）を計算し直して失敗 0。
  - 残りの $s\ge7$ の 35 行（792 個の layer）は、著者が以前の監査の検証器 `audit_p7/h_verify.py` で $s\ge7$ の 36 行の全部（814 個の layer、$\ell=7812499$ を含む）を計算し直した分だけ（失敗 0、`out5c/h_verify_s7_part*.txt`）。
  - そのほか著者は、同じ検証器で、$\ell$ の順に並べて等分した 58,608 個の区画から 1 行ずつ無作為に選んだ 58,608 行（521,608 個の layer）を計算し直している（失敗 0）。
  - どの計算し直しも、生成側と同じ $\zeta$ のままで通った。
- ファイルは 118 MB（gzip で 46 MB、1 素数あたり 79 バイト）。リポジトリには置かない。`out5c/summary.txt`（区間ごとの検査結果）と `out5c/sha256.txt`（圧縮前のファイルの SHA-256）を置く。`cert_gen.py 5 lo hi` で同じファイルを作り直せる（約 2 コア時間）。

**依存しているもの.** 補題 R、補題 U、定理 1、定理 1′（`README.md`）、定理 S、命題 C（§1、§3）。どれも独立監査は受けているが、人による確認はまだ。計算の側では、監査側が自前の実装で確かめていないのは、上の $s\ge7$ の 35 行の円単数の条件だけ。

**GitHub Actions（`.github/workflows/lindiv.yml`）.** 入力は $p$、$lo$、$hi$、1 ジョブの区間の長さ、`dmax`。各ジョブは次を順に行い、全部が通ったときだけ区間の要約を書く。最後のジョブが要約を集め、どれかのジョブが失敗していれば全体を失敗にする。

1. 区間をコア数に分けて `cert_gen.py`。
2. $p=5$ のとき、定理 1′ の確認を `small_ell.py` と `audit_cert/d_thm1p.py` の 2 つの実装で行い、結果の一致と全部の `ok` を確かめる。
3. `cert_check.py`（全行）。
4. `audit_p7/h_verify.py` で、$p^s\le$ `dmax`（既定 $4\cdot10^5$：$p=5$ なら $s\le8$、$p=7$ なら $s\le6$）の全部の行の円単数の条件を計算し直す（生成側と同じ $\zeta$ で通ることを要求）。$p^s>$ `dmax` の行は一覧に書き出すだけで、計算し直さない。

実行の記録（どれも合格。証明書は各 run の artifact にあり、リポジトリには要約と SHA-256 を置く）：

| run | 版 | 範囲 | 区間 | 実時間 | 円単数の条件を別の実装で計算し直した行 |
|---|---|---|---|---|---|
| 46449859623 | 4e53d3a | $p=5$、$10^6$〜$10^7$ | 9 | 21 分 | 抜き取り 18,000 行 |
| 46449883251 | 4e53d3a | $p=7$、$10^6$〜$10^7$ | 9 | 1 時間 58 分 | 抜き取り 18,000 行 |
| 46517027188 | 72506db | $p=7$、$10^6$〜$10^7$ | 9 | 1 時間 46 分 | $s\le6$ の全部（586,072 行）。残り 9 行 |
| 46517289087 | 72506db | $p=5$、$10^7$〜$10^8$ | 45 | 2 時間 49 分 | $s\le8$ の全部（5,096,864 行）。残り 12 行 |
| 46616280208 | 187af1d（`lindiv_lines.yml`） | $p=5$、上の実行の残り 12 行 | 12 | 1 時間 46 分 | 12 行の全部 |

- 4e53d3a の版は、手順 4 が各ジョブ 2,000 行の抜き取りで、手順 2 がない。72506db が上に書いた版。
- $p=5$ の $10^6$〜$10^7$ は、SHA-256 が 9 個とも手元のファイルと一致した（手元は Python 3.13、Actions は 3.12）。$p=7$ の $10^6$〜$10^7$ は、2 回の実行と手元での作り直しの 3 つで 9 個とも一致した。
- **ワークフローの「合格」は、$p^s>$ `dmax` の行の円単数の条件を計算し直していなくても出る**（行数は最後に表示され、一覧が `all_unverified.txt` に残る）。そういう行は `lindiv_lines.yml`（終わった run の artifact から行を取り出して `h_verify.py` にかける）か手元で別に計算し直す。

**結果：$p=7$、$10^6\le\ell<10^7$**（独立監査 `docs/audit_cert_p7.md`、要約は `out7c/`）。

| 素数 | $n<n_{\mathrm{old}}$ の layer | 円単数の証明書（$n<n_c$） | 配置 | 例外の layer | $n_c$ の最大 | $R$ |
|---|---|---|---|---|---|---|
| 586,081 | 12,214,352 | 4,794,670（39.3 %） | 7,419,682 | 21 | 42 | 146 ビット以下 |

- 監査側が自前の実装で確かめたもの：全行の構造（素数の集合、$s,f,n_1(\ell)$、$R$ の素数性など）、配置の全部（7,419,682 個）、円単数の条件 4,794,670 個の layer のうち 4,794,652 個（失敗 0、全部が生成側と同じ $\zeta$）。
- 残りの 18 個の layer は $\ell=3376853$（$s=8$、$f=3$）の $24\le n\le41$。この素数は `cfg_find.py` が配置を 1 つも見つけず（$n_c=n_{\mathrm{old}}=42$）、証明書では 41 個の layer を全部円単数で確かめている。監査側は、この 18 個の layer に命題 C の配置 $(d,\rho_0,K)=(1,\rho_0,2)$ を見つけ（`out7c/extra_cfg_3376853.txt`、監査側の実装と `cfg_check.py` の両方で条件 1〜4 が成立）、結論 $\ell\nmid h_n/h_{n-1}$ をそちらで確かめた。証明書に書かれた、この 18 個の layer の円単数の条件（146 ビットの $R$）は、生成側の実装で通っただけ。
- したがって、586,081 個の素数の全部で、どの layer も、著者の生成器と別の実装で確かめられている。
- そのほか：Actions（run 46517027188）で `h_verify.py` が $s\le6$ の全部の行（586,072 行、4,794,456 個の layer）を計算し直して失敗 0。著者は手元で $s=7$ の 8 行の全部（173 個の layer）を `h_verify.py` で計算し直して失敗 0（`out7c/h_verify_s7_*.txt`）。
- **配置が見つからないのは探索の制限**（監査の指摘 B3）：`cfg_find.py` は、行に項のない種類にも $(K-1)|d_\eta|<p^u$ を求めるので、$p^s>\ell$ では候補がなくなる。探索を広げれば、この素数で $7^8$ 個の共役を使う layer は 34 個から 16 個に減る（未実装。生成されるファイルが変わるので、次の計算の前に行う）。

**結果：$p=5$、$10^7\le\ell<10^8$**（run 46517289087、要約は `out5d/`。この範囲の計算は独立監査を別には受けていない。プログラムと手順は、$10^6\le\ell<10^7$ の監査とその指摘の反映を経たもの）。

| 素数 | $n<n_{\mathrm{old}}$ の layer | 円単数の証明書（$n<n_c$） | 配置 | 例外の layer | $n_c$ の最大 | $R$ | 定理 1′ が要る素数 |
|---|---|---|---|---|---|---|---|
| 5,096,876 | 123,487,386 | 50,299,544（40.7 %） | 73,187,842 | 18 | 31 | 102 ビット以下 | 1,596 |

- 全行の検査 `cert_check.py`：45 個の区間とも `PASS`。定理 1′：1,596 個とも、2 つの実装（`small_ell.py`、`audit_cert/d_thm1p.py`）が一致して `ok`。
- 円単数の条件：`h_verify.py` が $s\le8$ の全部の行（5,096,864 行、50,299,206 個の layer）を計算し直して失敗 0（生成側と同じ $\zeta$）。
- $s\ge9$ の 12 行（338 個の layer）は、上の実行では計算し直されなかった：$\ell=10045807$、$23437499$、$35156249$、$49108307$、$50781251$、$54687499$、$62500001$、$72545807$、$74218751$、$80358307$、$89843749$（$s=9$）、$78124999$（$s=10$）。これらは `lindiv_lines.yml`（run 46616280208）で、上の実行の artifact から行を取り出して `h_verify.py` にかけ、12 行とも失敗 0（生成側と同じ $\zeta$。`out5d/verify_lines_s9.txt`。$s=9$ は 1 行 14〜22 分、$s=10$ は 106 分）。
- 合わせて、5,096,876 行の全部（50,299,544 個の layer）の円単数の条件が、生成側と別の実装（`h_verify.py`）で計算し直されている。
- 時間：ジョブの合計 35.4 時間（4 コアの計算機）、最長のジョブは 135 分（$\ell=78124999$ のある区間）。

見積もり：$10^9$ までは $p=5$ で $s=12$ の素数が現れうる（Python のままでは 1 個に 20 時間程度で、1 ジョブの上限 6 時間を超える）。$p=7$ は $7^s$ が効くので、$10^8$ までで $s=9$ の素数が現れうる（同じく上限を超える見込み）。どちらも、配置の探索を広げること（上の B3）と、$p^s$ の大きい素数のための速い実装が先に要る。

**監査の指摘への対応（`docs/audit_cert.md`）.** A1、B1：上のとおり（定理 1′ の確認、検査器の (4)、ワークフローの 2、この節と `out5c/README.md` の記述）。B2：検査の `PASS` が円単数の条件を含まないことを明記し、ワークフローの 4 を抜き取りから全行に変えた。B3：要約を全部の手順のあとで書くようにし、最後のジョブでジョブの結果も見る。C1：`cfg_check.py` の `assert` を明示的な検査に替えた。C2：数の書式を確かめる。C3：抜き取りの説明を書き直した。C4：`cert_collect.py` の説明を直した。C5：検証器の標準エラーを残す、行数の一致を見る、共役の $\zeta$ で通った layer を不合格にする、`--units` を外す。C6：種は `--seed` で渡す。C7、C8：上の説明に書いた。

**$p=7$ の監査の指摘への対応（`docs/audit_cert_p7.md`）.** B1：この節と `out7c/README.md` を 2 回目の実行と手元での作り直しに合わせて書き直し、証明の組み立てに $p=7$ の読み替えを書いた。B2：ワークフローの最後の表示に、計算し直していない行数を入れた。上の「実行の記録」にも書いた。B3、C4：`cfg_find.py` の説明を直し、$\ell=3376853$ の記述を「探索の制限」に改めた。監査側の配置を `out7c/extra_cfg_3376853.txt` に置いた。探索を広げるのは次の計算の前。C1、C2：`out7c/README.md` にファイル名の対応と各ファイルの説明を書いた。C3：$\ell=3294173$ も計算し直した（`out7c/h_verify_s7_3294173.txt`）。C5：$s\ge7$ の行の計算し直しには、監査側の根での値の判定（`audit_cert_p7/c_fft7.py`）の方が速い（`h_verify.py` の $7^8$ 次の gcd は遅い）。ワークフローの `dmax` はそのまま。
