# 全 layer での $\ell$ 非可除性：$p=11$（2026-12-05）

未査読。議論と計算は Claude による。独立監査（別の Claude による読み直し、`docs/audit_lindiv_p11.md`、2026-12-05）：主張を壊す誤り (A) も直しが要る点 (B) もなく、軽い注意 (C) 6 件はこの版で反映した。監査側は自前の実装で、証明書の全行の構造と、layer の 90.2 % の円単数の条件を計算し直した（§8）。人による確認はまだ受けていない。$p=5$ の場合は `README.md`、$p=7$ の場合は `README_p7.md`。記号と補題の番号はそちらに合わせる。

以下 $p=11$、$h_n=h(k_{11^n})$、$h_0=1$。$\ell$ は $11$ と異なる奇素数。$f$ は $\ell$ の $\bmod 11$ での位数、$s$ は $11^s\,\|\,\ell^f-1$ で決まる整数を表す。$g=12$、$M=11^{n+1}$、$N=n-s+1$、$H=11^N/2$、$\Delta=\mu_{10}\subset(\mathbb{Z}/M)^\times$。$\omega\in\Delta$ は位数 $5$ の元を 1 個固定したもの（プログラムでは $\omega\equiv4 \pmod{11}$）。$\Delta/\pm1$ の代表は $\omega^i$（$0\le i\le4$）。

## 1. 主張

$n_1(\ell)$ は、$n\ge5s-1$ かつ $10^8\cdot11^{n+1-5s}\ge1621^4\,\ell^4$ を満たす最小の整数 $n$ を表す（$11^{n+1-5s}\ge(16.21\,\ell)^4$ と同値）。おおよそ $n_1(\ell)\approx5s-1+4\log_{11}(16.21\,\ell)$。

**定理 5（大きい $n$）.** $\ell$ を $11$ と異なる奇素数とする。$n\ge n_1(\ell)$ なら $\ell\nmid h_n/h_{n-1}$。

$p=7$ の定理 3 と同じく、$\ell$ の大きさの条件も、小さい $\ell$ のための有限個の確認も要らない。

**定理 6（計算）.** $10^6$ 未満のすべての奇素数 $\ell\ne11$ と、$1\le n<n_1(\ell)$ のすべての $n$ について、$\ell\nmid h_n/h_{n-1}$（補題 U の証明書、`units3.py`）。確認の範囲は §8。

**系 A11.** $10^6$ 未満の素数は、どの $n$ でも $h(k_{11^n})$ を割らない。

奇素数 $\ell\ne11$ がここでの結果。$\ell=11$ は岩澤の定理。$\ell=2$ は Ichimura–Nakajima（$p\le509$ で $h(\mathbb{Q}(\zeta_{p^{n+1}}))/h(\mathbb{Q}(\zeta_p))$ は奇数。要旨による）と、$h(\mathbb{Q}(\zeta_{11}))=1$、$h(k_{11^n})\mid h(\mathbb{Q}(\zeta_{11^{n+1}}))$（$11$ の上で完全分岐するので類群のノルム写像は全射）による。

**系 B11（Morisawa–Okazaki の Theorem A に依存）.** 素数 $\ell$ が $\ell\not\equiv1 \pmod{11}$ かつ $\ell^{10}\not\equiv1 \pmod{121}$ を満たすなら（奇素数 $\ell\ne11$ では $s=1$ かつ $f\in\{2,5,10\}$ と同値、密度 $9/11\approx81.8$ %。$\ell=2$ と $\ell=11$ もこの条件を満たすが、そちらは Ichimura–Nakajima と岩澤の定理による。$p=13$ の監査の指摘 C5）、$\ell$ はどの $n$ でも $h(k_{11^n})$ を割らない。

系 B11 の証明：Morisawa–Okazaki (2016) の Theorem A（$7\le p\le19$）により、$\ell>G(11,s,f)$ なら結論が成り立つ。式は `README_p7.md` の系 B7 の証明に書いた $G(p,s,f)$、$K_p$ で、$K_{11}=7.12464\ldots$、$c=10\cdot11^{s-1}$。$G(11,1,2)\approx492587.8$、$G(11,1,5)\approx189.2$、$G(11,1,10)\approx13.8$（同じ式の $p=7$ の値 $141701.75$、$80937989$ は `README_p7.md` の値と一致する）。残りは系 A11。

- 注意：$G(11,1,2)$ は $10^6$ の約半分で、余裕は 2 倍。
- Theorem A の式の確認（2026-12-07）：利用者の Dropbox の写し（`MorisawaOkazaki JTNB_2016__28_3_811_0.pdf`、$p=7$ のときに読んだものと同じ論文）の本文を文字で読んだ。p. 813 の $7\le p\le19$ の式は $p$ を変数として書かれていて、`README_p7.md` に書いた式と同じ（分母の $p^{(p-2)/2(p-1)}$、対数の中の $p^{(p+1)/p^2}$、$((c+2)/2)!$、全体の $1/f$ 乗）。§4.3（p. 825〜826）では $h_1=1$ の一覧に $(11,1)$、$(13,1)$ があり、$n\ge2$ で $(p^n-1)/(p^n(p-1))\ge(p+1)/p^2$ を使う。$n\ge2$ に帰着する文の $p$ の範囲は「$7\le p\le17$」と書かれている（定理の文面と最後の不等式は $7\le p\le19$。$p=19$ だけの書き落としと見られ、$p=11,13$ には関係しない）。文字の抽出で読んだので、分数の配置は式の形から判断した。
- 既知の部分：同じ論文の Theorem 1.2 (3)（Horie–Horie）は、$3\le p\le23$ で $\bmod p^2$ の原始根である $\ell$（$s=1$、$f=p-1$）がどの $h_n$ も割らないことを述べている。系 B11 のうち $f=10$ の類はこれで既知。$f=2,5$ の類については下の項を見よ。
- $s=1$、$f=1$ の類（$\ell\equiv1 \pmod{11}$、$\ell\not\equiv1 \pmod{121}$、密度 $1/11$）は $G(11,1,1)\approx2.4\cdot10^{11}$ で、届かない。$s\ge2$ の類も届かない（$G(11,2,10)\approx7.3\cdot10^{16}$ が最小）。
- 系 B11 のうち $f=10$ の類は既知（下の Theorem 1.2 (3)）。$f=2,5$ の類は、Web 検索 1 回（2026-12-09、`docs/literature.md` の最後の追記）では既知の結果が見つからなかった（網羅的ではない。MathSciNet では探していない）（$p=5,7$ では $f=(p-1)/2$ の類が Horie–Horie (2009) で既知だった。`README.md` の §8.1）。

**既知の結果との関係.** 大きい $n$ の定理に当たる評価は、Horie–Horie (2009) の Lemma 3 から任意の奇素数 $p$ について得られる（`README.md` の §8.1 の (1)）：$n\ge2s-1$ かつ $11^{n+1-s}\ge(5\,|S^*|\,\ell)^4$（$|S^*|\le11^s$）なら $\ell\nmid h_n/h_{n-1}$。$|S^*|\le11^s$ を使うと $11^{n+1-5s}\ge(5\ell)^4$ で足り、定理 5 の $(16.21\,\ell)^4$ より $3.242^4\approx110$ 倍（layer で約 2 個）よい。定理 5 は新しい主張ではない。証明書は定理 5 の $n_1(\ell)$ までの全部を覆っているので、結論はどちらの閾値を使っても成り立つ。小さい $\ell$ で既知なのは $\ell\le13$（Horie–Horie 2012、$p\le101$）と $\ell=2$。系 A11 に当たる主張が文献にあるかは、$p=5,7$ と同じ範囲でしか調べていない。方法は $p=2$ の Fukuda–Komatsu、$p=3$ の Morisawa と同じ型で、新しさは主張しない。

## 2. $p=5,7$ の議論のうち、そのまま使えるもの

次の部分は、$5$（または $7$）を $11$、$6$（または $8$）を $g=12$、$\mu_4$（または $\mu_6$）を $\mu_{10}$ に置き換えれば、証明も含めてそのまま成り立つ（$\ell$ が $p$ と異なる奇素数であることしか使っていない）：

- `README.md` の §2 の事実 (i)〜(iii)（指数は $[E_n:C_n]=2^{11^n-1}h_n$）、補題 U、`README_p7.md` の補題 U′。
- `README.md` の §3 の補題 R。$K'=k_{11^n}(\zeta_\ell)$ の次数 $11^n(\ell-1)$ は $\ell$ と素。$\ell=5$ は $p-1=10$ を割るが、議論はこれを使わない。
- `README.md` の §4 の分解と命題 F（$n\ge2s-1$）、`README_p7.md` の §2 の $\tilde S(\tilde\alpha)$ の形：$\tilde\alpha\equiv1 \pmod{11}$ を $\bmod M$ の剰余として、
$$\tilde S(\tilde\alpha)=\sum_{\delta\in\Delta}Y^{-E_\delta e_\delta}\,W_\Pi(y_\delta,h_\delta,e_\delta)\in\mathcal{A}=\mathbb{F}_\ell[Y]/(Y^{11^s}-1)$$
（$\tilde x_\delta=\delta\tilde\alpha \bmod M\in(0,M)$、$x_\delta=\tilde x_\delta \bmod 11^N$、$E_\delta=\lfloor\tilde x_\delta/11^N\rfloor$、$y_\delta=x_\delta \bmod \ell$、$h_\delta=[x_\delta<11^N/2]$、$e_\delta=(x_\delta v)^{-1} \bmod 11^s$、$v=(g^{11^{n-s}}-1)/11^N$、$\Pi=11^N \bmod \ell$、$U=(\ell\cdot11^s-3)/2$）。
- `README_p7.md` の補題 D7。証明は $\delta=\pm1$ の項しか見ていないので、一般の奇素数 $p$ でそのまま成り立つ。以下これを**補題 D**（一般の $p$）と呼ぶ：$n\ge2s-1$ とし、$\tilde\alpha,\tilde\alpha'\equiv1 \pmod p$ が、すべての $\delta\in\Delta$ で $E_\delta=E'_\delta$、$y_\delta=y'_\delta$、$e_\delta=e'_\delta$、$\delta\ne\pm1$ で $h_\delta=h'_\delta$、$h_1=1$、$h'_1=0$、$y_1\ne\Pi/2$ を満たすなら、$\tilde S(\tilde\alpha)-\tilde S(\tilde\alpha')=2Y^{(U+1-E_1)e_1}/(y_1-\Pi/2)$ で、これは $\mathcal{A}$ の単元。

新しく要るのは、補題 D の仮定を満たす 2 点の存在（$p=7$ の補題 L7 に当たるもの）だけ。$p=7$ では $\mathbb{Z}[\zeta_3]$ の六角格子を使った。$p=11$ では $\Delta/\pm1$ が 5 個の元からなり、格子は $\mathbb{Z}[\zeta_5]$ の階数 4 のイデアルになる。

## 3. 格子

$\mathbb{Z}^5$ の座標を $i\in\mathbb{Z}/5$（$\delta=\omega^i$ に対応）で番号づけ、$\mathbb{Z}^5_0=\{x\in\mathbb{Z}^5:\sum_ix_i=0\}$ とする。$\sigma$ を巡回置換 $(\sigma x)_i=x_{i-1}$ とする。

$$\Lambda=\Bigl\{D\in\mathbb{Z}^5_0:\ D_i\equiv\omega^iD_0 \pmod M\ (\text{すべての }i),\ 11^s\ell\mid D_0,\ \ell\mid D_i\ (\text{すべての }i)\Bigr\}.$$

$D\in\Lambda$ なら $D_i\equiv\omega^iD_0\equiv0 \pmod{11^s}$（$11^s\mid M$）なので、$11^s\ell$ はすべての $D_i$ を割る。

**補題 K（被覆半径）.** $c=\ell\cdot11^{(3n+3+s)/4}$、$\kappa_0=\sqrt{24\varphi/25}=1.24632\ldots$（$\varphi=(1+\sqrt5)/2$）とする。任意の $t\in\mathbb{R}^5$、$\sum_it_i=0$ と、$\Lambda$ の任意の剰余類 $x^*+\Lambda$（$x^*\in\mathbb{Z}^5$）に対し、$x\in x^*+\Lambda$ で
$$\max_i|x_i-x^*_i-t_i|\le\kappa_0\,c$$
を満たすものがある。（すなわち、$\sum_i u_i=\sum_ix^*_i$ を満たす任意の実数ベクトル $u$ の近く、各座標の差が $\kappa_0c$ 以内に剰余類の点がある。）

証明：

1. *$\mathbb{Z}[\zeta_5]$ 加群.* $\sigma$ は $\mathbb{Z}^5_0$ の上で $1+\sigma+\dots+\sigma^4=0$ を満たすので、$\mathcal{O}=\mathbb{Z}[\zeta_5]$ が $\zeta\mapsto\sigma$ で作用する。$\mathbb{Z}[C_5]\to\mathbb{Z}^5$、$x\mapsto x\cdot e_0$ は同型で、$\mathbb{Z}^5_0$ は添加イデアル $=(1-\sigma)\mathbb{Z}[C_5]$ に対応する。$x\mapsto x(1-\sigma)$ の核は $(1+\sigma+\dots+\sigma^4)$ なので、$\mathbb{Z}^5_0=\mathcal{O}\cdot v$（$v=e_0-e_1$）は階数 1 の自由 $\mathcal{O}$ 加群。
2. *$\Lambda$ は部分加群.* $D\in\Lambda$ に対し $(\sigma D)_i=D_{i-1}\equiv\omega^{i-1}D_0$、$\omega^i(\sigma D)_0=\omega^iD_4\equiv\omega^{i+4}D_0=\omega^{i-1}D_0$（$\omega^5\equiv1$）。$(\sigma D)_0=D_4$ は $11^s\ell$ で割れる。よって $\sigma\Lambda\subset\Lambda$ で、$\Lambda=\mathfrak{a}\cdot v$（$\mathfrak{a}$ は $\mathcal{O}$ のイデアル）。$\mathcal{O}$ は単項イデアル整域なので $\mathfrak{a}=\beta\mathcal{O}$。
3. *指数.* $\mathbb{Z}^5_0\to\mathbb{Z}^4$、$D\mapsto(D_0,\dots,D_3)$ は同型。$\omega\not\equiv1 \pmod{11}$ より $\omega-1$ は $\bmod M$ の単元で、$1+\omega+\dots+\omega^4\equiv0 \pmod M$。よって $D_i\equiv\omega^iD_0$（$i=1,2,3$）から $D_4=-\sum_{i<4}D_i\equiv\omega^4D_0$ が従い、$\{D\in\mathbb{Z}^5_0: D_i\equiv\omega^iD_0\}$ の指数は $M^3$。条件 $11^s\mid D_0$ で $11^s$ 倍、条件 $\ell\mid D_0,\dots,D_3$ で $\ell^4$ 倍（$D_0 \bmod 11^s\ell$ と、$M$ の倍数を足して $D_1,D_2,D_3 \bmod \ell$ が自由に取れる。$D_4\equiv0 \pmod \ell$ は和から従う）。よって $|N(\beta)|=[\mathcal{O}:\mathfrak{a}]=[\mathbb{Z}^5_0:\Lambda]=M^3\cdot11^s\cdot\ell^4=c^4$。
4. *幾何.* $\mathbb{R}^5_0=\mathbb{Z}^5_0\otimes\mathbb{R}$ を標準的な内積で見る。$\sigma$ は直交変換で、$\mathbb{R}^5_0$ は $\sigma$ が角度 $\pm2\pi/5$ の回転として働く 2 次元の部分空間 $W_1$ と、$\pm4\pi/5$ の $W_2$ の直交和。$z\in\mathcal{O}$ の掛け算は $W_k$ の上で $|\sigma_k(z)|$ 倍の相似（$\sigma_1,\sigma_2$ は $\zeta\mapsto e^{2\pi i/5},e^{4\pi i/5}$ の埋め込み）。したがって $\beta$ 倍の作用素ノルムは $\max(|\sigma_1\beta|,|\sigma_2\beta|)$。
5. *単数で釣り合わせる.* $\phi=1+\zeta+\zeta^4\in\mathcal{O}^\times$ は $|\sigma_1\phi|=\varphi$、$|\sigma_2\phi|=\varphi^{-1}$。$\beta$ を $\beta\phi^m$ に替えても $\mathfrak{a}$ は変わらず、比 $|\sigma_1\beta|/|\sigma_2\beta|$ は $\varphi^{2m}$ 倍になるので、比が $[\varphi^{-1},\varphi]$ に入るように取れる。すると $\max(|\sigma_1\beta|,|\sigma_2\beta|)\le\sqrt\varphi\,(|\sigma_1\beta||\sigma_2\beta|)^{1/2}=\sqrt\varphi\,|N(\beta)|^{1/4}=\sqrt\varphi\,c$。
6. *被覆.* $\mathbb{Z}^5_0$（$A_4$ 格子）の被覆半径は $\sqrt{6/5}$ 以下（Conway–Sloane, *Sphere Packings, Lattices and Groups*, Chap. 4 の $A_n$ の被覆半径 $\sqrt{a(n+1-a)/(n+1)}$、$a=\lfloor(n+1)/2\rfloor$ と同じ値。引用に頼らない証明は証明の後の段落）。$t\in\mathbb{R}^5_0$ に対し $a\in\mathbb{Z}^5_0$ を $\|a-\beta^{-1}t\|\le\sqrt{6/5}$ に取ると、$\beta a\in\Lambda$ で $\|\beta a-t\|\le\sqrt\varphi\sqrt{6/5}\,c$。
7. *最大値ノルム.* $x\in\mathbb{R}^5_0$ なら $x_i=-\sum_{j\ne i}x_j$ から $x_i^2\le4(\|x\|^2-x_i^2)$、すなわち $|x_i|\le(2/\sqrt5)\|x\|$。$(2/\sqrt5)\sqrt\varphi\sqrt{6/5}=\sqrt{24\varphi/25}=\kappa_0$。剰余類 $x^*+\Lambda$ には $t$ の代わりに $u-x^*$ を使う。∎

被覆半径 $\le\sqrt{6/5}$ の証明（監査の指摘 C1 による）：$t\in\mathbb{R}^5_0$ を $t_i=m_i+r_i$（$m_i\in\mathbb{Z}$、$0\le r_i<1$）と書くと、$k=\sum_ir_i=-\sum_im_i$ は $0\le k\le4$ の整数。$r_i$ の大きい方から $k$ 個の座標で $m_i+1$、残りで $m_i$ を取った点は $\mathbb{Z}^5_0$ に入り、$r$ を降順に並べると誤差の 2 乗は $F(r)=\sum_{i\le k}(1-r_i)^2+\sum_{i>k}r_i^2$。$F$ は凸なので、多面体 $\{1\ge r_1\ge\dots\ge r_5\ge0,\ \sum_ir_i=k\}$ の頂点で最大になる。この多面体は、頂点 $(1^j,0^{5-j})$ の単体と超平面の交わりなので、頂点は $(1^k,0^{5-k})$ と $(1^a,\mu^{b-a},0^{5-b})$（$a<k<b$、$\mu=(k-a)/(b-a)$）の形。これらを全部計算すると最大値は $k=2,3$、$r=(k/5,\dots,k/5)$ での $k(5-k)/5=6/5$（監査側が有理数で全部の頂点を計算した。`audit_p11/lattice_k.py`）。

（以前の版では、引用を避ける代わりに Babai の最近平面の評価 $1.2332\ldots$ を挙げていた。上の証明でこれは要らない。）

## 4. 2 点の補題

**補題 L11.** $n\ge2s-1$ とし、$11^N\ge16.21\,c$（$c$ は補題 K のとおり）とする。このとき整数 $\tilde\alpha,\tilde\alpha'\in(0,M)$ で、$\tilde\alpha\equiv\tilde\alpha'\equiv1 \pmod{11}$ かつ補題 D の仮定を全部満たすものがある。

証明：$\kappa=\kappa_0c$ とおく。$13\kappa_0=16.2022\ldots<16.21$ なので $H=11^N/2>6.5\kappa$。$\theta=(H-6.5\kappa)/2>0$、$T=3\kappa+\theta$ とおく。

*差 $D$.* 補題 K を $x^*=0$、$t=T\cdot(1,-\tfrac14,-\tfrac14,-\tfrac14,-\tfrac14)$ に使い、$D\in\Lambda$ で $|D_i-t_i|\le\kappa$ を満たすものを取る。
$$2\kappa+\theta\le D_0\le4\kappa+\theta,\qquad|D_i|\le T/4+\kappa\quad(i=1,\dots,4).$$
$D_0\le4\kappa+\theta=H/2+0.75\kappa<H$。

*基点.* $\mathcal{C}$ を、$x\in\mathbb{Z}^5$ で $x_i\equiv\omega^ix_0 \pmod M$（すべての $i$）、$\sum_ix_i=M$、$x_0\equiv1 \pmod{11^s}$、$x_0\equiv0 \pmod \ell$、$x_i\equiv x^*_i \pmod \ell$（$i=1,\dots,4$）を満たすものの集合とする。ここで $x^*$ は次のように作る：$x^*_0$ を中国剰余定理で $x^*_0\equiv1 \pmod{11^s}$、$x^*_0\equiv0 \pmod\ell$ に取り、$x^*_i=\omega^ix^*_0 \bmod M$（$i\ge1$）とし、$\sum x^*_i\equiv0 \pmod M$（3. と同じ理由）なので $x^*_1$ に $M$ の倍数を足して $\sum_ix^*_i=M$ にする。$\mathcal{C}=x^*+\Lambda$（差は $\Lambda$ の条件をちょうど満たす）。

目標の点 $u$ を
$$u_0=H-\tfrac{D_0}2,\qquad u_i=\bigl(j_i+\tfrac12\bigr)H+\tfrac{D_0}8\quad(i=1,\dots,4),\qquad(j_1,j_2,j_3,j_4)=(2\cdot11^s-3,0,0,0)$$
とする。$M=2\cdot11^sH$ なので $\sum_iu_i=(j_1+3)H=M=\sum_ix^*_i$。補題 K により、$\tilde x\in\mathcal{C}$ で $|\tilde x_i-u_i|\le\kappa$ を満たすものがある。$\tilde\alpha=\tilde x_0$、$\tilde\alpha'=\tilde\alpha+D_0$ とおく。

*位置.*

- $D_0/2\ge\kappa+\theta/2>\kappa$ より $\tilde x_0\in(H-D_0,H)\subset(0,H)$、$\tilde\alpha'\in(H,H+D_0)\subset(H,2H)$。
- $i\ge1$：$u_i$ は区間 $I_i=(j_iH,(j_i+1)H)$ の中にあり、端までの距離は $H/2-D_0/8$ 以上。$\tilde x_i$ の端までの距離は $H/2-D_0/8-\kappa$ 以上で、
$$\frac H2-\frac{D_0}8-\kappa-|D_i|\ \ge\ \frac H2-\frac{T+\kappa}8-\kappa-\frac T4-\kappa=\frac H2-\frac{3T}8-\frac{17\kappa}8=\frac{5}{16}(H-6.5\kappa)>0$$
（$T=3\kappa+\theta$、$\theta=(H-6.5\kappa)/2$ を代入）。よって $\tilde x_i$ と $\tilde x_i+D_i$ はどちらも $I_i\subset(0,M)$ に入る（$j_i\le2\cdot11^s-1$）。
- $\tilde x\in\mathcal{C}$ と上の位置から、$\tilde x_i=\omega^i\tilde\alpha \bmod M$（$0<\tilde x_i<M$ で合同）。$D\in\Lambda$ より $\tilde x_i+D_i\equiv\omega^i\tilde\alpha' \pmod M$ で、$0<\tilde x_i+D_i<M$ なので $\omega^i\tilde\alpha' \bmod M=\tilde x_i+D_i$（$i\ge1$）。

*仮定の確認.* 区間 $(jH,(j+1)H)$ の上で $E$ と $h$ は一定（端は $H\mathbb{Z}$ の点。$11^N$ は奇数なので奇数番目の端は整数でないが、偶数番目の端は整数。上の位置の議論で、どの点も開区間の内部に厳密に入っている）。よって $\delta=\omega^i$（$i\ge1$）で $E_\delta=E'_\delta$、$h_\delta=h'_\delta$。$\delta=1$ では $E_1=E'_1=0$、$h_1=1$、$h'_1=0$。$\tilde x'_\delta-\tilde x_\delta=D_\delta\equiv0 \pmod{11^s\ell}$ と $E_\delta=E'_\delta$ から $x'_\delta-x_\delta=D_\delta$ で、$y_\delta=y'_\delta$、$e_\delta=e'_\delta$（$\delta=1$ も同じ）。$y_1=\tilde\alpha \bmod \ell=0\ne\Pi/2$。$\tilde\alpha\equiv1 \pmod{11^s}$、$11^s\mid D_0$ なので $\tilde\alpha\equiv\tilde\alpha'\equiv1 \pmod{11}$。$-\delta$ については $\tilde x_{-\delta}=M-\tilde x_\delta$ から同じ性質が従う（区間は $M-I_i=((2\cdot11^s-1-j_i)H,(2\cdot11^s-j_i)H)$）。∎

$11^N\ge16.21\,c$ は $11^{n+1-s}\ge16.21\,\ell\cdot11^{(3n+3+s)/4}$、すなわち $11^{(n+1-5s)/4}\ge16.21\,\ell$、すなわち $10^8\cdot11^{n+1-5s}\ge1621^4\ell^4$ と同値で、$n_1$ の定義の不等式。左辺は $n$ について増加。不等式から $n+1-5s\ge4\log_{11}(16.21\cdot3)>6$ なので $n\ge5s+6>2s-1$（$n_1$ の定義の「$n\ge5s-1$」は $11^{n+1-5s}$ を整数にするためのもの）。補題は十分条件で、$n_1$ は最小とは限らない。

## 5. 定理 5 の証明

$n\ge n_1(\ell)$ とする。$n\ge2s-1$ なので命題 F が使える。補題 L11 の $\tilde\alpha,\tilde\alpha'$ に補題 D を使うと、$\tilde S(\tilde\alpha)-\tilde S(\tilde\alpha')$ は $\mathcal{A}$ の単元。よって $\Phi_{11^s}$ のどの既約因子 $P_i$ についても、$\tilde S(\tilde\alpha)$、$\tilde S(\tilde\alpha')$ の少なくとも一方は $P_i$ を法として $0$ でなく、ある $k$ で $S_k\not\equiv0 \pmod{P_i}$。`README_p7.md` の §2 の同値と補題 R により $\ell\nmid h_n/h_{n-1}$。∎

**注意（補題 R の判定が自動的に消える場合）.** `README.md` の §7 の注意のとおり、$\chi(2)=1$ なら $S(\chi)$ は自動的に $0$ になる。$p=11$ では $2^{10}\not\equiv1 \pmod{121}$ なので、位数 $11^n$（$n\ge1$）の $\chi$ で $\chi(2)=1$ となるものはなく、この場合は起きない（監査の指摘 C6）。

**注意（$p=13$ について）.** $\Delta/\pm1$ は位数 6 の巡回群で、$\sigma$ に当たる掛け算 $\omega$（$\Delta$ の生成元）は座標を「$x_{i+6}=M-x_i$」の符号つきで回す。同じ組み立てが使える（`README_p13.md`：格子は $A_2\oplus A_2$、単数は $1+\zeta_{12}$）。

## 6. プログラムと検算

| ファイル | 内容 |
|---|---|
| `units3.py` | 証明書の生成（`units3.py 11 lo hi r m`）。$n_1$ は `n1_p11`。行の書式と $\zeta$ の規則は `units2.py`、`README_p7.md` §6 と同じ。$p\ge11$ では、成分ごとの判定（補題 U′）が通らない layer を、同じ $R$ と同じ $\zeta$ で gcd の条件そのもので判定し直す（$\ell=3$ では $\Phi_{121}$ の既約因子が 22 個あり、補題 U′ はほとんど通らない）。$p=5,7$ の動作は変わらない |
| `check_complete3.py` | 証明書の完全性の検査と、無作為な行の再計算（$p$ によらない） |
| `refl_p.py 11` | 命題 F（閉じた式）を定義どおりの計算と照合 |
| `twopoint11.py` | 補題 L11 の証明の手順どおりに $D$ と基点を作り（LLL と最近点の探索）、補題 D の仮定と結論（閉じた式による差）を確かめる |

検算：

- 命題 F：`refl_p.py 11`。$(\ell,n)=(3,3),(3,4),(5,2),(5,3),(7,2),(13,4),(23,2),(23,3),(43,2),(43,3),(233,3),(241,3),(727,3)$ で、すべて（または無作為な 300 個）の $\tilde\alpha$ について、定義どおりの計算と $\mathcal{A}$ の元として一致。$(s,f)$ は $(1,1),(1,2),(1,5),(1,10),(2,1),(2,2),(2,5),(2,10)$。
- 補題 L11 と補題 D：`twopoint11.py`。$\ell=3,5,7,23,43,233,241,727,2663,45989,99991$（$s\le4$）で $n=n_1,n_1+1$ のとき、証明の手順で $D$ と基点が取れ（実際の最大値ノルムの差は $\kappa$ の $0.19$〜$0.51$ 倍）、補題 D の仮定が成り立ち、閉じた式で計算した差が補題 D の右辺に一致。
- `units3.py` の変更（$p\ge11$ だけの再判定）が $p=5,7$ に影響しないこと：`units3.py 7 3 5000 0 1` の 667 行は `out7/u_a.txt` の該当行と同じ、`units3.py 5 1000000 1100000 0 1 class24` の 286 行は `out/c24_*.txt.gz` の該当行と同じ。
- 補題 D と定理 5 の結論を定義から：作業側では作っていない。監査の指摘 C2 のとおり、1 個の $\tilde\alpha$ の $\tilde S(\tilde\alpha)$ は $c_j$ の定義の $a$ のうち $a\equiv\delta\tilde\alpha\gamma^m \pmod M$（$\gamma=g^{11^{n-s}}$、$m<11^s$）を直接足せば $10\cdot11^s\ell/2$ 項で求まり、手間は $M$ によらない。監査側はこれで 12 個の $\ell$（$s=3$ の $2663$ を含む）について $n=n_1,n_1+1$ で、差が補題 D の右辺に一致し $\gcd(\tilde S,\tilde S',\Phi_{11^s})=1$ となることを確かめた（`docs/audit_lindiv_p11.md` の §3.3）。

## 7. 依存しているもの、未確認のこと

- `README.md` の §8 の依存（類数公式、鏡映定理、Stickelberger の定理、Ichimura–Nakajima）。
- $\mathbb{Q}(\zeta_5)$ の類数が 1 であること、$\mathbb{Q}(\zeta_{11})$ の類数が 1 であること（系 A11 の $\ell=2$）。
- $A_4$ の被覆半径 $\sqrt{6/5}$（Conway–Sloane）。引用を避ける場合は §3 の最後。
- 系 B11：Morisawa–Okazaki (2016) の Theorem A の式。$p=11$ について本文で確かめた（§1、2026-12-07）。
- 独立監査は済み（`docs/audit_lindiv_p11.md`）。人による確認はまだ。

## 8. 結果（2026-12-05）

証明書は `out11/u_0.txt`、`out11/u_1.txt`（`units3.py 11 3 1000000 r 2`、$r=0,1$。手元の 2 コアで約 55 分）。SHA-256 は `33fc7317…86685e5`（`u_0.txt`）、`b6ca68d5…542f8ff8`（`u_1.txt`）、全桁は `out11/SHA256SUMS`。

- $10^6$ 未満の奇素数 $\ell\ne11$ は 78,496 個。全部に 1 行ずつあり、失敗はない。
- 証明書のある layer は合計 2,345,114 個（各 $\ell$ で $n=1,\dots,n_1(\ell)-1$）。$n_1$ の最大値は 52（$s=5$）。
- 2 個目以降の素数 $R$ が要った $\ell$ は 44 個（`n:R'` の項は 70 個）。$R$ は最大 63 桁。
- `check_complete3.py 11 3 1000000 out11/u_0.txt out11/u_1.txt --recheck 300`（約 20 秒）：欠けも余分もなし、$s,f,n_1$ は定義と一致、すべての $R$ が $\equiv1 \pmod{2\ell\cdot11^{n_1}}$ で Pocklington の判定法を通る。無作為な 300 行を計算し直して全部成立。$n_1$ の値は、浮動小数の式 $\max(5s-1,\lceil5s-1+4\log_{11}(16.21\ell)\rceil)$ とも全部の $\ell$ で一致。
- 以前の監査者の実装（`audit_p7/h_verify.py`。生成側のものを読み込まない）での計算し直し：
  - `h_verify.py 11 rand:3000:20261205 ../out11/u_0.txt`：3,000 行、89,622 個の layer、失敗 0。
  - `h_verify.py 11 rand:3000:20261206:0:1000000 ../out11/u_1.txt`（$s\ge3$ の行は除いて抽出）：3,000 行、89,273 個の layer、失敗 0。
  - $s=3,4$ の全部の行（639 行、`out11/s34_lines.txt`）：`h_verify.py 11 lt:1000000 ../out11/s34_lines.txt part:i:2`、$i=0$ は 320 行、12,751 個の layer、失敗 0。$i=1$ は 319 行、12,708 個の layer、失敗 0。
  - $s=5$ の 6 行（`out11/s5_lines.txt`）：同じく 2 個に分けて 3 行ずつ、150 個と 150 個の layer、失敗 0（各約 70 分）。
  - 合わせて、$s\ge3$ の全部の行（645 行）と、$s\le2$ の無作為な 6,000 行（全体の約 7.6 %）、計 6,645 行、204,654 個の layer（全体の約 8.7 %）を別の実装で計算し直して失敗 0。
  - どの行も、証明書の $\zeta$ の規則のままで通った（共役の $\zeta$ は要らなかった）。
- 独立監査の側の自前の実装（`audit_p11/`）での計算し直し：全行の構造（素数の照合、$s,f,n_1$、$R$ の合同と Pocklington の判定）と、$s=1$ の全 71,363 行、$s=2$ の 471 行、$s=3$ の 75 行、$s=4$ の 7 行、$s=5$ の 14 個の layer、例外の項 70 個の全部。layer の数で 90.2 %、失敗 0。
- $s$ ごとの素数の個数：$s=1$ が 71,363、$s=2$ が 6,488、$s=3$ が 587、$s=4$ が 52、$s=5$ が 6（$\ell=275393,359209,587603,607097,681311,966307$）。$f$ ごとでは $f=1,2,5,10$ が $s=1$ で 7,158、7,114、28,510、28,581。

したがって系 A11 が成り立ち、系 B11 も成り立つ。

### 8.1. $10^6\le\ell<10^7$（2026-12-07、GitHub Actions）

利用者の確認のあと、ワークフロー `lindiv.yml` を $p=11,13$ に広げて（`units3.py` で作り、`check_complete3.py` で検査し、以前の監査者の検証器 `audit_p7/h_verify.py` で円単数の条件を計算し直す）、ブランチ `lindiv-p11` から起動した：run 47679273182（入力 `p=11`、`lo=1000000`、`hi=10000000`、`block=200000`、`dmax=200000`、45 ジョブ、2 時間 7 分、ジョブの合計 25.7 時間、最長 79 分、**合格**）。

- 素数 586,081 個（$10^6\le\ell<10^7$ の全部）、証明書のある layer は 20,089,113 個。$n_1$ の最大値は 60、$R$ は最大 72 桁（237 ビット）。2 個目以降の $R$ が要った $\ell$ は 27 個（`n:R'` の項は 36 個）。
- 45 個の区間とも `check_complete3.py` が合格：欠けも余分もなし、$s,f,n_1$ は定義と一致、すべての $R$ が $\equiv1 \pmod{2\ell\cdot11^{n_1}}$ で Pocklington の判定法を通る。区間が $[10^6,10^7)$ をすき間なく覆うことは `cert_collect.py` で確かめた。
- 円単数の条件は、$11^s\le2\cdot10^5$（$s\le5$）の全部の行、586,078 行、20,088,939 個の layer を `h_verify.py` で計算し直して失敗 0（共役の $\zeta$ が要った layer も 0）。
- $s=6$ の 3 行（$\ell=2120879$、$3164419$、$4556137$、$n_1=58,59,60$、合わせて 174 個の layer）は、別のワークフロー `lindiv_lines.yml` で計算し直した：run 47717025668（利用者の確認のあと、2026-12-07。上の run の artifact から行を取り出し、`h_verify.py` に足した選択肢 `layers:a:b` で 1 行を 5 layer ずつ 36 個のジョブに分けた。各行 12 個）。36 個とも失敗 0 で、確かめた layer の数は各ジョブで期待どおり、合計 $57+58+59=174$。1 個のジョブは GitHub 側のエラー（artifact の取得で Server Error）で落ち、そのジョブだけ再実行して合格。ジョブは最長 34 分。
- 証明書（`cert-11-*` の artifact）はリポジトリに置かない。区間ごとの SHA-256 は `out11b/SHA256SUMS`（ジョブのログから写した）。生成は決定的で、最初の区間 $[10^6,1.2\cdot10^6)$ を手元で作り直すと（14,440 行）SHA-256 が一致した。artifact は 2027-03-06 に期限が切れるが、作り直したファイルは `out11b/SHA256SUMS` の値で照合できる。

**結論（未査読）**：$10^7$ 未満の素数は、どの $n$ でも $h(k_{11^n})$ を割らない。この範囲の全行の円単数の条件が `h_verify.py` で計算し直されている。

**独立監査（`docs/audit_lindiv_p11_p13_1e7.md`、2026-12-07、$p=13$ と合わせて）**：主張を壊す誤り (A) も直しが要る点 (B) もない。監査側はジョブのログを自前のスクリプトで読み直し（全区間の合格、被覆、合計、SHA-256 90 個、計算し直しの範囲の被覆）、4 個の区間（$p=11$ は $[5.0,5.2)\cdot10^6$ と $[9.8,10)\cdot10^6$）を作り直して SHA-256 の一致を確かめ、その全行を自前の実装（`audit_1e7/ucheck.py`）で検査した（184 個の layer を除く全部、失敗 0）。残りの区間の円単数の条件は、ログで確かめた Actions の合格の記録による。軽い注意 (C) 5 件は反映した（ジョブの数を 36 に直した。artifact の期限を書いた。docstring を直した。(C1) の `lindiv_lines.yml` の集計の自動化は、今回は監査側がログで確かめたので、次に使うときに足す）。

## 9. 次にできること

- 閾値を Horie–Horie (2009) の Lemma 3 のもの（$11^{n+1-5s}\ge(5\ell)^4$）にすれば証明書は約 2 layer 短くなる（結論は変わらない）。
- 閾値の改良（`README_cauchy.md` の定理 S、命題 C）は $p=11$ では配置の探し方を作り直す必要がある（引き継ぎ `claude/lindiv_handoff.md` の §5）。
- $p=13$（§5 の注意）。
