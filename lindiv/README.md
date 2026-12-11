# 全 layer での $\ell$ 非可除性：$p=5$（2026-11-26、§8 は 2026-11-30 に改訂）

未査読。議論と計算は Claude による。独立監査（別の Claude）の報告は `docs/audit_lindiv.md`：主張を壊す誤りは見つからず、本文の修正が要る点 5 件はこの版で直した。定理 2′ と系 B の拡張（92 %）は 2 回目の監査 `docs/audit_lindiv_p7.md` が扱った：主張を壊す誤りは見つからず、証明書の条件を監査側が計算し直したのは無作為な約 3 % の行（定理 2 の証明書は全行）。人による確認はまだ受けていない。

以下 $p=5$、$h_n=h(k_{5^n})$、$h_0=1$。§2 以降、$\ell$ は $5$ と異なる奇素数とする（$\ell$ が奇数であることは、(iii)、補題 R、命題 F、補題 D で使う）。素数 $\ell\ne5$ に対し、$f$ は $\ell$ の $\bmod 5$ での位数、$s$ は $5^s\,\|\,\ell^f-1$ で決まる整数を表す。

## 1. 主張

$n_0(\ell)$ は、$n\ge2s$ かつ $8\ell^2\cdot5^{n+1}\le(5^{n-s+1}-4)^2$ を満たす最小の整数 $n$ を表す。おおよそ $n_0(\ell)\approx 2s-1+2\log_5(2\sqrt2\,\ell)$。

**定理 1（大きい $n$）.** $\ell$ を $5$ と異なる奇素数とし、$\ell-1>5^s(5^s-1)$ とする。$n\ge n_0(\ell)$ なら $\ell\nmid h_n/h_{n-1}$。

**定理 1′.** $\ell-1\le5^s(5^s-1)$ のときも、§6 の有限個の確認（`small_ell.py`）が通れば、同じ結論が成り立つ。

**定理 2（計算）.** $10^6$ 未満のすべての奇素数 $\ell\ne5$ について、

- $1\le n<n_0(\ell)$ のすべての $n$ で $\ell\nmid h_n/h_{n-1}$（§2 の証明書、`units2.py`）。
- $\ell-1\le5^s(5^s-1)$ のとき、定理 1′ の確認が通る。

**系 A.** $10^6$ 未満の素数は、どの $n$ でも $h(k_{5^n})$ を割らない。

**上限の引き上げ（2026-12-01）.** 閾値の改良を使った計算で、$10^6\le\ell<10^7$ の素数も同じ結論になる（`README_cauchy.md` の §7、独立監査 `docs/audit_cert.md`）。したがって $10^7$ 未満の素数は、どの $n$ でも $h(k_{5^n})$ を割らない。同じ計算を GitHub Actions で $10^7\le\ell<10^8$ にも行い、全行の検査と、別の実装による全行の円単数の条件の計算し直しに合格した（同じ §7。この範囲も独立監査を受けた（`docs/audit_cert_p5_1e8.md`、2026-12-09：(A) なし。監査側は全ジョブのログを読み直し、3 個の区間（343,946 行、全体の 6.7 %）を作り直して SHA-256 の一致を確かめ、その全行・全配置・全 layer と定理 1′ の対象を自前の実装で検査した。残りの 42 個の区間は Actions の合格の記録による））：$10^8$ 未満の素数は、どの $n$ でも $h(k_{5^n})$ を割らない。この文書の以下の部分は $10^6$ 未満について書いてある。

奇素数 $\ell\ne5$ がここでの結果。$\ell=5$ は岩澤の定理。$\ell=2$ は Ichimura–Nakajima による：$p\le509$ のとき $h(\mathbb{Q}(\zeta_{p^{n+1}}))/h(\mathbb{Q}(\zeta_p))$ は奇数（要旨による）。$h(\mathbb{Q}(\zeta_5))=1$ で、$\mathbb{Q}(\zeta_{5^{n+1}})/k_{5^n}$ は $5$ の上で完全分岐するので類群のノルム写像は全射、したがって $h(k_{5^n})\mid h(\mathbb{Q}(\zeta_{5^{n+1}}))$ は奇数。

**定理 2′（計算、$\ell\equiv-1 \pmod{25}$ の類）.** $\ell\equiv24 \pmod{25}$、$\ell\not\equiv124 \pmod{125}$、$10^6<\ell<2.2\cdot10^8$ を満たすすべての素数 $\ell$（$s=2$、$f=2$）と、$1\le n<n_0(\ell)$ のすべての $n$ について、$\ell\nmid h_n/h_{n-1}$（補題 U の証明書、`units3.py`）。

**系 B.** 素数 $\ell$ が $\ell\not\equiv1 \pmod{25}$ かつ $\ell^4\not\equiv1 \pmod{125}$ を満たすなら、$\ell$ はどの $n$ でも $h(k_{5^n})$ を割らない。条件を満たす素数の密度は 92 %。

系 B の証明：条件は「$s=1$」または「$s=2$ かつ $f\in\{2,4\}$」と同値（除かれるのは、$\bmod 125$ の既約剰余類 100 個のうち、$\ell\equiv1 \pmod{25}$ の 5 個と、$\ell^4\equiv1 \pmod{125}$ で $\ell\not\equiv1 \pmod{25}$ の 3 個）。Morisawa–Okazaki (2016) の Theorem A により、$\ell>G(5,s,f)$ なら結論が成り立つ。ここで
$$G(5,s,f)=\Bigl(\Bigl(\frac{2\sqrt\pi}{5^{3/8}\log\bigl((5^{31/125}+\sqrt{5^{62/125}+4})/2\bigr)}\Bigr)^{c}\,\frac{c+2}{2}!\Bigr)^{1/f},\qquad c=4\cdot5^{s-1},$$
$G(5,1,1)\approx375.3$、$G(5,1,2)\approx19.4$、$G(5,1,4)\approx4.4$、$G(5,2,4)\approx13980.2$、$G(5,2,2)=195446486.13\ldots$。

- $s=1$ と $(s,f)=(2,4)$：$G<10^6$ なので、残りは系 A。
- $(s,f)=(2,2)$：$\ell>G(5,2,2)$ は Theorem A、$\ell<10^6$ は系 A。$10^6<\ell<2.2\cdot10^8$ では $\ell-1>600=5^2(5^2-1)$ なので、$n\ge n_0(\ell)$ は定理 1、$n<n_0(\ell)$ は定理 2′。

$G(5,2,2)$ についての注意（監査の指摘）：$(s,f)=(2,2)$ では $G$ の値がそのまま計算の範囲を決めるので、式の読み違いがあると結論に穴が空く。式は PDF の p. 813 を 100 % と 200 % の拡大で画面で読んで確かめた（$5^{3/8}$、$5^{31/125}$、$5^{62/125}$）。原論文の Example 1.6 の $G(5,1,1)\approx3.8\cdot10^2$ とも合う。そのうえで、計算の上限を $G(5,2,2)$ より約 12.6 % 大きい $2.2\cdot10^8$ に取った。2026-11-30 に、利用者の PDF の文字情報でも同じ式であること、原論文の §4.3 の導出（一般の式で指数を $(p^n-1)/(p^n(p-1))$ とし、$p=5$ では $n\ge3$ として $31/125$ を得る）とも合うことを確かめた。

系 B のうち、$\ell\not\equiv\pm1 \pmod{25}$ の部分（密度 88 %）は、$G$ の値を「$10^6$ 未満」としてしか使わない。

既知の結果との関係：§8。大きい $n$ の定理（定理 1）に当たる評価は既知で、系 B のうち $s=1$、$f\in\{2,4\}$ の部分（密度 60 %）も既知。

## 2. 小さい $n$：円単数の証明書

$G=\mathrm{Gal}(k_{5^n}/\mathbb{Q})=\langle\sigma\rangle$、$\sigma\leftrightarrow 6\in(\mathbb{Z}/5^{n+1})^\times/\mu_4$。$\zeta=\zeta_{5^{n+1}}$、$\Delta=\mu_4\subset(\mathbb{Z}/5^{n+1})^\times$ とし、

$$\eta_n=\prod_{\delta\in\Delta}\frac{1-\zeta^{6\delta}}{1-\zeta^{\delta}}\in E_n=\mathcal{O}_{k_{5^n}}^\times .$$

$C_n$ は $-1$ と $\eta_n$ の共役で生成される群（$k_{5^n}$ の Sinnott の円単数群）。

**使う事実.**

(i) $[E_n:C_n]=2^{5^n-1}h_n$。

証明：$\pi_n=\prod_{\delta\in\Delta}(1-\zeta^\delta)=N_{\mathbb{Q}(\zeta)/k_{5^n}}(1-\zeta)$ とすると $\eta_n=\pi_n^{\sigma-1}$ で、$C_n/\pm1=\{\pi_n^\alpha:\alpha\in I_G\}$（$I_G$ は添加イデアル）。$G$ の自明でない指標 $\chi$（導手 $5^{m+1}$、$1\le m\le n$）について、ノルムの関係 $N(1-\zeta_{5^{n+1}})=1-\zeta_{5^{m+1}}$ から $\sum_{\tau\in G}\chi(\tau)\log|\pi_n^\tau|=\sum_{a \bmod 5^{m+1}}\chi(a)\log|1-\zeta_{5^{m+1}}^a|$。$C_n$ の単数基準はこの量の $\chi\ne1$ についての積の絶対値で、類数公式 $h_nR_n=\prod_{\chi\ne1}\bigl(-\tfrac12\sum_a\chi(a)\log|1-\zeta_{f_\chi}^a|\bigr)$ と比べると $2^{5^n-1}h_nR_n$。（Sinnott の円単数群はこの $C_n$ に等しく、指数公式とも合う。）

(ii) $(E_n/\pm1)\otimes\mathbb{Z}_\ell$ は $\mathbb{Z}_\ell[G]/(N_G)$ 上階数 1 の自由加群。（$\ell\ne5$ なので $\mathbb{Z}_\ell[G]$ は不分岐な離散付値環の直積で、$E_n\otimes\mathbb{Q}\cong\mathbb{Q}[G]/(N_G)$。）

(iii) $(E_n/C_n)\otimes\mathbb{Z}_\ell$ の $\Phi_{5^m}$ 成分（$m<n$）は $(E_{n-1}/C_{n-1})\otimes\mathbb{Z}_\ell$ の $\Phi_{5^m}$ 成分と同型。したがって、(i) と $\ell$ が奇数であることから、$h_n/h_{n-1}$ の $\ell$ 部分は $\Phi_{5^n}$ 成分の位数。

証明：$H=\mathrm{Gal}(k_{5^n}/k_{5^{n-1}})$ の位数は $\ell$ と素なので、$H$ 不変部分を取る操作は $\mathbb{Z}_\ell$ 加群で完全。$(E_n\otimes\mathbb{Z}_\ell)^H=E_{n-1}\otimes\mathbb{Z}_\ell$、$(C_n\otimes\mathbb{Z}_\ell)^H=N_H(C_n)\otimes\mathbb{Z}_\ell=C_{n-1}\otimes\mathbb{Z}_\ell$（$N_{k_{5^n}/k_{5^{n-1}}}\eta_n=\eta_{n-1}$、$\eta_0=1$）。$m<n$ の $\Phi_{5^m}$ 成分は $H$ 不変部分の成分。

$r=\min(n,s)$、$\tau=\sigma^{5^{n-r}}$（位数 $5^r$）とする。$\Phi_{5^n}(X)\equiv\prod_i P_i(X^{5^{n-r}}) \pmod \ell$、ここで $P_i$ は $\Phi_{5^r}$ の $\bmod \ell$ の既約因子で、各 $P_i(X^{5^{n-r}})$ は既約。

**補題 U.** $R\equiv1 \pmod{2\ell\cdot5^{n+1}}$ を素数、$\mathfrak{r}$ を $R$ の上の $k_{5^n}$ の素イデアル、$\omega\in\mathbb{F}_R^\times$ を位数 $\ell$ の元とする。$d_j\in\mathbb{Z}/\ell$ を $(\tau^j\eta_n \bmod \mathfrak{r})^{(R-1)/\ell}=\omega^{d_j}$ で定める（$0\le j<5^r$）。$\mathbb{F}_\ell[X]$ で

$$\gcd\Bigl(\sum_{j<5^r}d_jX^j,\ \Phi_{5^r}(X)\Bigr)=1$$

なら、$\ell\nmid h_n/h_{n-1}$。

証明：$\varphi(\varepsilon)=\log_\omega\bigl((\varepsilon \bmod \mathfrak{r})^{(R-1)/\ell}\bigr)$ は準同型 $E_n\to\mathbb{Z}/\ell$ で、$E_n^\ell$ と $-1$ を消す。$P=P_i(X^{5^{n-r}})$ 成分が非自明だとする。(ii) により、これは $q_i(\tau)\eta_n\in\pm E_n^\ell$ と同値（$q_i=(X^{5^r}-1)/P_i=\sum a_jX^j$）。すると任意の $k$ で $\varphi(\tau^kq_i(\tau)\eta_n)=\sum_ja_jd_{j+k}=0$。これは $q_i(X)\cdot\sum_jd_jX^{-j}\equiv0 \pmod{X^{5^r}-1}$、すなわち $P_i(X)\mid\sum_jd_jX^{-j}$ を意味する。$X\mapsto X^{-1}$ は $\Phi_{5^r}$ の因子を入れ替えるので、$\sum_jd_jX^j$ は $\Phi_{5^r}$ のある既約因子で割れる。∎

計算では $\zeta\in\mathbb{F}_R$ を位数 $5^{n+1}$ の元として $\tau^j\eta_n \bmod \mathfrak{r}=\prod_\delta(1-\zeta^{6\delta t_j})/(1-\zeta^{\delta t_j})$、$t_j=6^{5^{n-r}j}$。$\zeta$ を選ぶことは $R$ の上の素イデアル $\mathfrak{r}$ を選ぶことに当たる。

**$\zeta$ と $\omega$ の取り方（監査の指摘 B1 による訂正）.** $\omega$ を替えても、$\zeta$ を $\zeta^\delta$（$\delta\in\Delta$）や $\zeta^{6^{5^{n-r}}}$ の冪に替えても、gcd の条件の真偽は変わらない。$n>s$ のとき、一般の共役 $\zeta^{6^a}$（$5^{n-s}\nmid a$）に替えると真偽は変わりうる。補題 U はどの $\mathfrak{r}$ についても成り立つので、ある $\zeta$ で gcd が $1$ なら結論は正しい。再検証するときは、下の規則と同じ $\zeta$ を使うか、$\zeta^{6^a}$（$0\le a<5^{n-r}$）を順に試す。

**証明書の $\zeta$ の規則.** `units2.py` は、$x=2,3,\dots$ のうち $z=x^{(R-1)/5^{n_0}}$ の位数がちょうど $5^{n_0}$ になる最初の $x$ を取り、layer $n$ では $\zeta=z^{5^{n_0-n-1}}$ を使う。$n$ だけに別の素数 $R'$ を使う場合（行の `n:R'` の項）も同じ規則。

`units2.py` は、各 $\ell$ で $R\equiv1 \pmod{2\ell\cdot5^{n_0}}$ を満たす素数を 1 個取り、$n<n_0$ の全 layer に使う（通らない layer だけ次の素数を使う）。$R$ が素数であることは Pocklington の判定法で証明する（$R-1$ の素因数分解済みの部分 $2\ell\cdot5^{n_0}$ が $\sqrt R$ を超える）。

## 3. 大きい $n$：鏡映定理と Stickelberger の定理

$M=5^{n+1}$、$F=\ell M$。$\chi$ を $G$ の位数 $5^n$ の指標（$\Delta$ 上自明な $\bmod M$ の偶指標）、$\omega_\ell$ を $\bmod \ell$ の Teichmüller 指標、$\psi=\chi\omega_\ell^{-1}$（導手 $F$ の奇指標）とする。$\mathfrak{L}$ は $\mathbb{Z}_\ell[\chi]$ の極大イデアル。$K'=k_{5^n}(\zeta_\ell)$、$A$ は $K'$ の類群の $\ell$ 部分、$A(\cdot)$ は固有成分。$[K':\mathbb{Q}]=5^n(\ell-1)$ は $\ell$ と素。

**補題 R.** $S(\chi)=\sum_{0<a<F/2,\ (a,5\ell)=1}\chi(a)a^{-1}\in\mathbb{F}_\ell(\chi)$ とする。$S(\chi)\ne0$ なら $A(\chi)=0$。したがって、位数 $5^n$ のすべての $\chi$ で $S(\chi)\ne0$ なら $\ell\nmid h_n/h_{n-1}$。

証明：
1. 鏡映定理：$\chi\ne1$ は偶指標なので $\mathrm{rank}_\ell A(\chi)\le\mathrm{rank}_\ell A(\omega_\ell\chi^{-1})$。（$K'\ni\zeta_\ell$ なので Kummer 理論が使える。Kummer 対で $A(\chi)/\ell$ は $B(\omega_\ell\chi^{-1})$ と双対。$B\to A[\ell]$ の核は $E_{K'}/E_{K'}^\ell$ から来る。$K'$ は CM 体で $[E_{K'}:\mu E_{K'}^+]\le2$、$\ell$ は奇数なので、$E_{K'}/E_{K'}^\ell$ の奇部分は $\mu_\ell$ で、指標は $\omega_\ell\ne\omega_\ell\chi^{-1}$。）
2. Stickelberger：$\theta=\sum_{(a,F)=1}\{a/F\}\sigma_a^{-1}$ について $(2-\sigma_2)\theta\in\mathbb{Z}[\mathrm{Gal}(K'/\mathbb{Q})]$ は類群を消す（$F$ は奇数）。$\psi$ の導手はちょうど $F$ なので $\sum_a\{a/F\}\psi(a)=B_{1,\psi}$。$A(\psi^{-1})$ 上で $\theta$ は $B_{1,\psi}$ 倍なので、$(2-\psi^{-1}(2))B_{1,\psi}$ が $A(\psi^{-1})=A(\omega_\ell\chi^{-1})$ を消す。
3. $(2-\psi^{-1}(2))B_{1,\psi}=\sum_{a=1}^{F-1}\psi(a)\lfloor 2a/F\rfloor=\sum_{F/2<a<F}\psi(a)=-\sum_{0<a<F/2}\psi(a)\equiv-S(\chi) \pmod{\mathfrak{L}}$（$\psi(a)\equiv\chi(a)a^{-1}$）。
よって $S(\chi)\ne0$ なら $A(\omega_\ell\chi^{-1})=0$、したがって $A(\chi)=0$。∎

$\chi(\delta\cdot6^j)=\xi^j$（$\xi\in\bar{\mathbb{F}}_\ell$ は 1 の原始 $5^n$ 乗根）と書くと $S(\chi)=\sum_{j<5^n}c_j\xi^j$、

$$c_j=\sum_{\substack{0<a<F/2,\ \ell\nmid a\\ a\equiv\delta\cdot6^j \ (\mathrm{mod}\ M),\ \delta\in\Delta}}a^{-1}\in\mathbb{F}_\ell .$$

## 4. $S$ の分解と閉じた式

$n\ge s$ とし、$N=n-s+1$、$\mathcal{A}=\mathbb{F}_\ell[Y]/(Y^{5^s}-1)$ とする。$k\in[0,5^{n-s})$ に対し

$$S_k=\sum_{m<5^s}c_{k+m5^{n-s}}Y^m\in\mathcal{A}.$$

$\sum_jc_jX^j=\sum_kX^kS_k(X^{5^{n-s}})$ で、$\Phi_{5^n}$ の既約因子は $P_i(X^{5^{n-s}})$ なので：

> 「すべての $\chi$ で $S(\chi)\ne0$」$\iff$「$\Phi_{5^s}$ のすべての既約因子 $P_i$ について、ある $k$ で $S_k\not\equiv0 \pmod{P_i}$」。

**命題 F.** $n\ge2s-1$ とする。$\alpha=6^k \bmod M$、$v=(6^{5^{n-s}}-1)/5^N \bmod 5^s$（$v\equiv1 \bmod 5$）、$\delta\in\Delta$ に対し

- $x_\delta=\delta\alpha \bmod 5^N\in(0,5^N)$、$E_\delta=\lfloor(\delta\alpha \bmod M)/5^N\rfloor$、
- $y_\delta=x_\delta \bmod \ell$、$h_\delta=[x_\delta<5^N/2]$、$e_\delta=(x_\delta v)^{-1} \bmod 5^s$、

とおく。$\Pi=5^N \bmod \ell$、$U=(\ell\cdot5^s-3)/2$、

$$W_\Pi(y,h,e)=\sum_{\substack{0\le u\le U+h\\ y+\Pi u\ne0}}\frac{Y^{eu}}{y+\Pi u}\in\mathcal{A}$$

とすると

$$S_k=\sum_{\delta\in\Delta}Y^{-E_\delta e_\delta}\,W_\Pi(y_\delta,h_\delta,e_\delta).$$

証明：$j=k+m5^{n-s}$ のとき $\delta6^j=\beta\gamma^m$、$\beta=\delta\alpha$、$\gamma=6^{5^{n-s}}=1+5^Nv$。$2N\ge n+1$ なので $\gamma^m\equiv1+5^Nvm \pmod M$。よって $\beta\gamma^m \bmod M=x_\delta+5^ND$、$D\equiv E_\delta+vmx_\delta \pmod{5^s}$（$N\ge s$ を使う）。$m\mapsto D$ は全単射で $m\equiv(D-E_\delta)e_\delta$。$a=x_\delta+5^ND+Mt=x_\delta+5^Nu$（$u=D+5^st\ge0$）と書くと $Y^m=Y^{(u-E_\delta)e_\delta}$。条件 $a<F/2$ は $u+x_\delta/5^N<\ell5^s/2$、すなわち $u\le U$ または（$u=U+1$ かつ $x_\delta<5^N/2$）。∎

**組にまとめる.** $x_{-\delta}=5^N-x_\delta$、$E_{-\delta}=5^s-1-E_\delta$、$e_{-\delta}=-e_\delta$ なので、$\iota\in\Delta$ を $\iota\equiv2 \pmod 5$ の元として

$$S_k=Y^{-E_1e_1}V_\Pi(y_1,h_1;e_1)+Y^{-E_\iota e_\iota}V_\Pi(y_\iota,h_\iota;e_\iota),$$
$$V_\Pi(y,h;e)=W_\Pi(y,h,e)+Y^{-e}W_\Pi(\Pi-y,1-h,-e)=\Pi^{-1}V_1(y/\Pi,h;e).$$

## 5. 格子の補題

**補題 L.** $N\ge s\ge1$、$\iota^2\equiv-1 \pmod{5^N}$ とし、$\ell\cdot5^{(N+s)/2}/\sqrt2\le5^N/4-1$ とする。このとき、$b\equiv1 \pmod 5$、$y_1,y_\iota\in\mathbb{Z}/\ell$、$h_1,h_\iota\in\{0,1\}$ をどう取っても、整数 $0<x<5^N$ で

- $x\equiv b \pmod{5^s}$、$x\equiv y_1 \pmod \ell$、$[x<5^N/2]=h_1$、
- $x'=\iota x \bmod 5^N\in(0,5^N)$ が $x'\equiv y_\iota \pmod \ell$、$[x'<5^N/2]=h_\iota$

を満たすものがある。

証明：$L=\{(x,x')\in\mathbb{Z}^2: x'\equiv\iota x \ (5^N)\}$ は、$\mathbb{Z}^2=\mathbb{Z}[\sqrt{-1}]$ と見ると指数 $5^N$ で商が巡回群のイデアルなので $\mathfrak{q}^N$（$\mathfrak{q}\mid5$）。条件 $x\equiv b \ (5^s)$、$x\equiv y_1$、$x'\equiv y_\iota \ (\ell)$ を満たす $L$ の点は、$\Lambda=L\cap(5^s\ell\mathbb{Z})^2=\ell\,\mathfrak{q}^N\bar{\mathfrak{q}}^s$ の剰余類をなす（中国剰余定理で空でない）。$\Lambda$ は単項イデアルなので辺の長さ $\ell\cdot5^{(N+s)/2}$ の正方格子で、被覆半径は $\ell\cdot5^{(N+s)/2}/\sqrt2$。$h_1,h_\iota$ が指定する開正方形（辺 $5^N/2$）は半径 $5^N/4-1$ の閉円板を含むので、剰余類の点を含む。∎

$N+s=n+1$ なので、補題の条件は $n_0$ の定義の不等式と同じ。$x\equiv1 \pmod 5$ なので $x=6^k \bmod 5^N$ となる $k\in[0,5^{n-s})$ がただ 1 個ある。

## 6. 定数でないこと

**補題 D.** $\mathcal{A}$ で、$y\ne1/2$ のとき
$$V_1(y,1;e)-V_1(y,0;e)=\frac{2\,Y^{-(U+2)e}}{y-1/2},$$
$y=1/2$ のとき差は $0$。

証明：$h$ を $0$ から $1$ にすると、$W_1(y,h,e)$ には $u=U+1$ の項 $Y^{(U+1)e}/(y+U+1)$ が加わり、$W_1(1-y,1-h,-e)$ からは $u=U+1$ の項 $Y^{-(U+1)e}/(1-y+U+1)$ が除かれる。$U+1\equiv-1/2 \pmod \ell$ なので差は $(Y^{(U+1)e}+Y^{-(U+2)e})/(y-1/2)$。$2U+3=\ell5^s$ より $Y^{(2U+3)e}=1$。∎

**系 D.** $\ell-1>5^s(5^s-1)$ とする。$\Phi_{5^s}$ のどの既約因子 $P_i$ についても、$(y,h)\mapsto V_1(y,h;e)^{5^s} \bmod P_i$ は定数でない。

証明：体 $\mathbb{F}_\ell[Y]/P_i$ で考える。定数 $\kappa$ だとする。$\kappa=0$ なら $V_1\equiv0$ で補題 D に反する。$\kappa\ne0$ なら $V_1$ の値は $X^{5^s}=\kappa$ の根で、高々 $5^s$ 個。その差で $0$ でないものは高々 $5^s(5^s-1)$ 個。補題 D の差は $y\ne1/2$ で $\ell-1$ 個の相異なる $0$ でない値を取る。∎

**定理 1 の証明.** $n\ge n_0(\ell)$ とし、ある $P_i$ ですべての $k$ について $S_k\equiv0$ とする。$b=v^{-1}$ に補題 L を使うと、任意の $(y_1,h_1,y_\iota,h_\iota)$ に対し、$e_1=1$、$e_\iota=\iota^{-1}$ となる $k$ がある。その $k$ で $Y^{c}V_1(y_1/\Pi,h_1;1)\equiv-Y^{c'}V_1(y_\iota/\Pi,h_\iota;\iota^{-1})$。$5^s$ 乗すると $V_1(\cdot;1)^{5^s}\equiv-V_1(\cdot;\iota^{-1})^{5^s}$ が、両辺の引数を独立に動かして成り立つ。よって $V_1(\cdot;1)^{5^s}$ は定数で、系 D に反する。したがってどの $P_i$ でもある $k$ で $S_k\not\equiv0$。§4 と補題 R により $\ell\nmid h_n/h_{n-1}$。∎

**注意（監査の指摘 C1）.** $V_1(y,h;e)=2W_1(y,h,e)$ が成り立つ（$\delta$ と $-\delta$ の寄与は等しい）。したがって §4 の後半と補題 D は $W$ だけで書ける：$W_1(y,1,e)-W_1(y,0,e)=Y^{(U+1)e}/(y-1/2)$。上の書き方のままでも正しい。

**定理 1′.** $\ell-1\le5^s(5^s-1)$ のときは、系 D の代わりに「$V_1(\cdot;1)^{5^s}$ がどの $P_i$ でも定数でない」ことを直接計算で確かめる（`small_ell.py`：$V_1(y,h;1)^{5^s}-V_1(0,0;1)^{5^s}$ と $\Phi_{5^s}$ の gcd を $(y,h)$ について順に取り、$1$ になることを見る）。

## 7. 計算と検算

プログラム：

| ファイル | 内容 |
|---|---|
| `units2.py` | §2 の証明書の生成（$\ell$ ごとに 1 行：`ell s f n0 R [n:R' ...]`） |
| `refl5g.py` | §4 の式（`formula_S`）、定義どおりの計算（`brute_S`）、$n_0$ |
| `small_ell.py` | 定理 1′ の確認 |
| `refl5g_checks.py` | 補題 D、$V_\Pi$ の式、補題 L の検算 |
| `check_complete.py` | 証明書の完全性の検査（素数の照合、$s,f,n_0$、Pocklington の判定）と、無作為な行の再計算 |
| `thm1_instances.py` | 定理 1 の結論を、定義どおりの計算で確かめる例 |
| `units3.py` | 一般の $p$ の証明書の生成（離散対数を使わない判定。`README_p7.md` の補題 U′）。定理 2′ と $p=7$ に使う |
| `check_complete3.py` | `units3.py` の出力の完全性の検査と、無作為な行の再計算 |
| `validate_gcd.py`、`check_refl.py` | 類数が既知の体での検算 |
| `audit/` | 監査側のスクリプトと記録（`docs/audit_lindiv.md`） |
| `lindiv.py`、`refl5.py` ほか | 最初の版（成分ごとの証明書、$s=1$、$f=1$ だけの式）。`units_p5_small.txt`、`results_large_n.txt` はその出力 |

検算：

- 命題 F：`formula_S` と `brute_S` が $\mathcal{A}$ の元として一致。$(\ell,n)$ は $(11,2),(11,3),(31,3),(19,2),(19,3),(3,2),(3,3),(3,4),(7,3),(7,4),(7,5),(43,3),(43,4),(149,3),(101,3),(101,4)$ で、すべての $k$。$(s,f)$ は $(1,1),(1,2),(1,4),(2,1),(2,2),(2,4)$ を含む。
- 補題 D と $V_\Pi=\Pi^{-1}V_1(y/\Pi,\cdot)$：$\ell=3,7,11,19,43,101$ で数値的に一致。
- 補題 L：全数列挙で、$(\ell,n)=(7,7),(43,9),(19,6),(11,6),(31,7),(331,10)$ のとき全部の組が実現。$n_0-1$ では実現されない組があることが多い（$(7,6)$ では 980 個中 625 個だけ実現）。補題 L の不等式は十分条件で、$n_0$ は最小とは限らない（監査によれば $(101,10)$ では全部実現される）。
- 補題 U：類数が既知の素数導手の体で、$\ell\mid h$ のとき（$\mathbb{Q}(\sqrt{229})$、$\mathbb{Q}(\sqrt{257})$ で $\ell=3$、$\mathbb{Q}(\sqrt{401})$ で $\ell=5$、導手 313、877 の 3 次体で $\ell=7$、導手 191 の 5 次体で $\ell=11$）は 12 個の $R$ すべてで gcd が非自明。$\ell\nmid h$ の体では gcd が $1$ になる $R$ がある。
- 補題 R：$\ell\mid h$ の体（$\mathbb{Q}(\sqrt{229})$ で $\ell=3$、導手 877 の 3 次体で $\ell=7$）で対応する $S(\chi)$ が $0$。なお $\chi(2)=1$ のとき $S(\chi)$ は自動的に $0$ になるが、これは判定が弱くなるだけで、誤りにはならない。

結果は §9。

## 8. 依存しているもの、未確認のこと

依存：

- 実アーベル体の類数公式（(i) の証明）、Leopoldt の鏡映定理、Stickelberger の定理。
- 系 A の $\ell=2$：Ichimura–Nakajima, J. Math. Soc. Japan 64 (2012), 317–342（$p\le509$）。
- 系 B：Morisawa–Okazaki, J. Théor. Nombres Bordeaux 28 (2016), 811–828 の Theorem A と、その定数 $G(5,s,f)$ の値（式は PDF の p. 813 で確認、数値はこちらで計算）。
- python-flint（$\mathbb{F}_\ell[X]$ の gcd と因数分解）、gmpy2、numpy。

### 8.1 既知の結果との関係（2026-11-30）

読んだもの：Horie–Horie, Tohoku Math. J. 61 (2009), 551–570（J-STAGE の PDF、全 20 ページ）、Horie–Horie, J. Math. Soc. Japan 64 (2012), 1071–1089（利用者の PDF、全 19 ページ）、Morisawa–Okazaki (2016)（利用者の PDF、全文）。記号の対応：Horie–Horie の $\nu$ はここでの $s$、$\boldsymbol{B}_n$ は $k_{p^n}$、$F$ は $\ell$ の分解体で $[F:\mathbb{Q}]=p^{s-1}(p-1)/f$。

**(1) 大きい $n$ の定理は既知。** Horie–Horie (2009) の Lemma 3：$\ell\mid h_n/h_{n-1}$ かつ $n\ge2s-1$ なら $p^{n+1-s}\le M$。ここで $M$ は $\mathbb{Q}(\zeta_{p-1})$ からのノルムで決まる定数で、Theorem 1 の証明の中で
$$M<\Bigl(\frac{(p-1)\,|S^*|\,\ell}{2}\Bigr)^{\varphi(p-1)},\qquad |S^*|\le p^s$$
が示されている（$s=1$ なら $|S^*|=p+1-f$、2012 の Lemma 4）。したがって、任意の奇素数 $p$ で、$n\ge2s-1$ かつ $p^{n+1-s}\ge((p-1)|S^*|\ell/2)^{\varphi(p-1)}$ なら $\ell\nmid h_n/h_{n-1}$。

- $p=5$、$s=1$、$f=1$：Horie–Horie は $5^n\ge100\,\ell^2$、定理 1 はおおよそ $5^n\ge40\,\ell^2$。同じ形で、定数が少し違うだけ。Horie–Horie の側には $\ell-1>5^s(5^s-1)$ に当たる条件がない。
- $p=7$：Horie–Horie は $7^{n+1-3s}\ge9\,\ell^2$ で足りる（$|S^*|\le7^s$ を使った場合）。`README_p7.md` の定理 3 は $7^{n+1-3s}\ge364.81\,\ell^2$ で、約 40 倍（layer で約 2 個）弱い。
- 証明の道具：2009 年の論文は円単数を直接扱う（$\eta^\alpha$ が $\ell$ 乗であることから $\mathbb{Z}[\zeta]$ での $\bmod \ell^2$ の合同式を作り、指数を $\bmod p^{n+1-s}$ で比べる）。2012 年の論文は鏡映定理と相対類数の類数公式を使い、閾値は 2009 年の Lemma 3 を引く。ここでの証明（鏡映定理、Stickelberger の定理、$\mathbb{Z}[\sqrt{-1}]$ の格子）は別の道だが、中心にある仕組みは同じ：$\mathbb{Z}[\zeta_{p-1}]$ の元で、ノルムが小さく、$p$ の上の素イデアルの高い冪で割れるものは $0$。

したがって、定理 1（と `README_p7.md` の定理 3）は新しい主張ではなく、既知の型の評価の別証明として扱う。証明書は $n<n_0(\ell)$（ここでの定義）の全部を覆っており、定理 1 はここで証明してあるので、系 A、系 B の結論はこの点に左右されない。

**(2) 合同条件で既知の類。** どの $n$ でも $\ell\nmid h(k_{5^n})$ であることは、次の類では既知。

| $(s,f)$ | $\ell \bmod 25$ | 密度 | 出典 |
|---|---|---|---|
| $(1,4)$ | $2,3,8,12,13,17,22,23$（原始根） | 40 % | Horie, Proc. Japan Acad. Ser. A 81 (2005), 40–43 の Proposition 1（利用者の PDF で本文を確認、2026-11-30。$5^n>M=8\ell^2-8\ell+4$ なら $\ell\nmid h_n/h_{n-1}$ で、残る $(n,\ell)$ は 8 個） |
| $(1,2)$ | $4,9,14,19$ | 20 % | Horie–Horie (2009) の Theorem 2 |

系 B のうち、これに加わる部分（文献には見つからなかったもの）：

| $(s,f)$ | 類 | 密度 | 必要な確認 |
|---|---|---|---|
| $(1,1)$ | $\ell\equiv6,11,16,21 \pmod{25}$ | 20 % | $\ell<375.26$ の 14 個の素数（$11,31,41,61,71,131,\dots,331$） |
| $(2,4)$ | $\ell\equiv7,18 \pmod{25}$、$\ell^4\not\equiv1 \pmod{125}$ | 8 % | $\ell<13980.2$ の 135 個の素数 |
| $(2,2)$ | $\ell\equiv24 \pmod{25}$、$\ell\not\equiv124 \pmod{125}$ | 4 % | $\ell<1.9545\cdot10^8$（定理 2′） |

Horie–Horie (2009) の Theorem 1 は、どの類についても「有限個の $(n,\ell)$ を除いて成り立つ」という形の明示的な評価を与える（例：$p=3$、$\ell\equiv8,17 \pmod{27}$ では $\ell\nmid h_{18}$ または $\ell>34681575$ なら十分、Proposition 1）。$p=5$、$p=7$ でそれを実行しているのは、上の表の $(1,2)$（$p=7$ では $(1,3)$）の類だけ。

**(3) 小さい $\ell$。** 既知なのは、$\ell=2$（Ichimura–Nakajima、$p\le509$）と $3\le\ell\le13$（Horie–Horie 2012、$p\le101$。$\ell=3$ は $p\le173$ まで）。Morisawa–Okazaki (2016) の Remark 1.7 は「小さい素数は扱わない」として、この 2 つを挙げている。系 A（$\ell<10^6$）に当たる主張は見つからなかった：MathSciNet で関連 5 論文を引用する 23 件の題名（2026-11-26）、Web 検索（2026-11-30）。Fukuda–Komatsu–Morisawa (2014) は本文を読んだ（2026-11-30、Springer の HTML 版）：小さい $\ell$ の結果は $p=2,3$ の $\ell<10^9$（Theorem 3）だけで、$p\ge5$ は Theorem 4（大きい $\ell$）にしか現れない。Yoshizaki の概説（Springer PROMS 456, 2025）の文献表にも、$p\ge5$ の小さい $\ell$ を扱う論文は挙がっていない（本文は未読）。

**(4) 方法の位置づけ。** 「明示的な閾値を証明し、閾値までの layer は円単数が $\ell$ 乗でないことを補助素数での還元で確かめる」という組み立ては、$p=2$ の Fukuda–Komatsu、$p=3$ の Morisawa と同じ型（本文で確認、2026-11-30：Fukuda–Komatsu–Morisawa の Theorem 2 は（$p=2$ の部分は Fukuda–Komatsu III の Theorem 1.1 に当たり、そちらもほぼ同じ形の閾値）、$m(2,\ell)=2s+\lfloor\frac12\log_2(\ell-1)\rfloor-2$、$m(3,\ell)=2s+\lfloor\frac12\log_3(\ell-1)+\frac12\rfloor-1$ として「$\ell\nmid h(k_{p^{m}})$ なら全部の $n$ で割らない」。証明は鏡映定理と Sinnott–Washington の方法（$p=3$ を含む形では岩澤主予想も使う）。$m$ までの layer は計算機で確かめ、$\ell<10^9$ を得ている。それ以前の Fukuda–Komatsu の閾値は $3c_\ell-1+2[\log_2(\ell-1)]-2\delta_\ell$、Aoki, Tokyo J. Math. 39 (2016) の引用による）。Horie–Horie (2009) の序文にも、Fukuda–Komatsu の議論で Proposition 1〜3 を改良できるかもしれない、とある。ここでの結果は、この型の計算を $p=5$（と $p=7$）で実行したもの、という位置づけになる。方法の新しさは主張しない。

**(5) Morisawa–Okazaki の Theorem A の式。** PDF の文字情報で式を読み直し、§4.3 の導出とも照合した（§1 の注意）。Theorem A の証明は、$p=5$ では $h_1=h_2=1$（$h_2$ は Miller）を使って $n\ge3$ に限っている。

### 8.2 未確認

- Fukuda–Komatsu の 2009 年、2010 年の論文と Morisawa の $p=3$ の 2 論文（どれも題名と要旨では $p=2$ または $p=3$ だけ）。
- 系 A と、系 B の (2) の 3 個の類が本当に文献にないか。専門家（Horie–Horie の方法、Fukuda–Komatsu の計算を知る人）に尋ねるのが確実。

## 9. 結果（2026-11-26）

**円単数の証明書（定理 2 の前半）.** `out/u_0.txt`、`out/u_1.txt`（`units2.py 3 1000000 r 2`、$r=0,1$）。

- $10^6$ 未満の奇素数 $\ell\ne5$ は 78,496 個。全部に 1 行ずつあり、失敗はない。
- 証明書のある layer は合計 1,423,020 個（各 $\ell$ で $n=1,\dots,n_0(\ell)-1$）。$n_0$ の最大値は 32。
- 2 個目以降の素数 $R$ が要った $\ell$ は 50 個（`n:R'` の項は 68 個）。$R$ は最大 30 桁。
- 完全であることは行の照合で確かめる（生成時に書かせた終了の印は、プログラムが途中で止まっても書かれるので、根拠にしない）。
- 独立監査が、別の実装で全 78,496 行の全 layer（1,423,020 個）の gcd の条件を計算し直し、全部成立（`docs/audit_lindiv.md` の §3.3）。
- `check_complete.py 1000000 out/u_0.txt out/u_1.txt --recheck 400`：欠けも重複もなし、$s,f,n_0$ は定義と一致、すべての $R$ が $\equiv1 \pmod{2\ell\cdot5^{n_0}}$ で Pocklington の判定法を通る。無作為に選んだ 400 行の gcd の条件を計算し直して全部成立。
- 計算時間は 1 素数あたり数ミリ秒から数十ミリ秒（$\ell\approx10^6$ の近くで約 33 ミリ秒、Python、1 コア）。

$(s,f)$ ごとの素数の個数：

| $s$ | $f=1$ | $f=2$ | $f=4$ |
|---|---|---|---|
| 1 | 15,683 | 15,666 | 31,469 |
| 2 | 3,151 | 3,143 | 6,260 |
| 3 | 628 | 627 | 1,250 |
| 4 | 118 | 127 | 245 |
| 5 | 31 | 26 | 51 |
| 6 | 5 | 4 | 10 |
| 7 | 1 | 0 | 1 |

**定理 1′ の確認（定理 2 の後半）.** `out/small_0.txt`、`out/small_1.txt`（`small_ell.py 3 20000`、`small_ell.py 20000 1000000`）。$\ell-1\le5^s(5^s-1)$ を満たす $10^6$ 未満の奇素数 $\ell\ne5$ は 417 個（$s=1$ が 5 個、$s=2$ が 17 個、$s=3$ が 56 個、$s=4$ が 210 個、$s=5$ が 108 個、$s=6$ が 19 個、$s=7$ が 2 個）。全部通った。

**$\ell\equiv-1 \pmod{25}$ の類（定理 2′）.** `out/c24_0.txt.gz`、`out/c24_1.txt.gz`（`units3.py 5 1000000 195500000 r 2 class24`、$r=0,1$）と `out/c24x_0.txt.gz`、`out/c24x_1.txt.gz`（`units3.py 5 195500000 220000000 r 2 class24`）。行の書式と $\zeta$ の規則は `units2.py` と同じで、各行は同じ $\zeta$ で補題 U の gcd の条件を満たす（`README_p7.md` の補題 U′）。

- 対象の素数は 481,719 個（$10^6<\ell<1.955\cdot10^8$ に 430,634 個、$1.955\cdot10^8\le\ell<2.2\cdot10^8$ に 51,085 個）。全部に 1 行ずつあり、失敗はない。
- 証明書のある layer は合計 12,706,751 個。$n_0$ の最大値は 29。2 個目の素数 $R$ が要った layer は 2 個。$R$ は最大 32 桁。
- `check_complete3.py 5 1000000 220000000 class24 out/c24_0.txt.gz out/c24_1.txt.gz out/c24x_0.txt.gz out/c24x_1.txt.gz --recheck 400`：欠けも余分もなし、$s,f,n_0$ は定義と一致、すべての $R$ が Pocklington の判定法を通る。無作為な 400 行を計算し直して全部成立。
- この類の $10^6$ 未満の素数 3,143 個は `out/u_*.txt` に入っている。
- 全行の計算し直し（2026-12-09、ノートの独立監査の指摘 B7 を受けて）：4 個のファイルの全 481,719 行、12,706,751 個の layer を、以前の監査者の検証器 `audit_p7/h_verify.py`（生成側のものを読み込まない）で計算し直して失敗 0（共役の $\zeta$ が要った layer も 0）。60 個に分けて実行した（`h_verify.py 5 lt:220000000 <4 個のファイルをつないだもの> part:i:60`、2 コアで約 2 時間 10 分）。各部分の最後の行は `out/hv_c24/summary_parts.txt`。この実行は作業側が行ったもので、独立監査は受けていない。
- 計算時間は 1 素数あたり約 10 ミリ秒（Python、1 コア）。

**定理 1 の結論の直接の確認.** `thm1_instances.py`：$\ell=3,11,13,19,7$ で $n=n_0,n_0+1$ のとき、定義どおりに計算した $S_k$ が、どの既約因子についてもある $k$ で $0$ でない。

## 10. 次にできること

- 系 A の上限を上げる：`units3.py` で 1 素数あたり約 10 ミリ秒。$10^7$ までは手元で、$10^8$ から $10^9$ は GitHub Actions 向き。
- 系 B の残り（$\ell\equiv1 \pmod{25}$ は $G(5,2,1)\approx3.8\cdot10^{16}$、$s\ge3$ はさらに大きい）は、この方法では届かない。
- $p=7$ は `README_p7.md`。$p=11,13$ は階数 4 の格子になる。未着手。
