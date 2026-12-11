# 全 layer での $\ell$ 非可除性：$p=13$（2026-12-05）

未査読。議論と計算は Claude による。独立監査（別の Claude による読み直し、`docs/audit_lindiv_p13.md`、2026-12-05）：主張を壊す誤り (A) も直しが要る点 (B) もなく、軽い注意 (C) 6 件はこの版で反映した。人による確認はまだ受けていない。組み立ては $p=11$（`README_p11.md`）と同じで、違うのは格子（§3）と 2 点の取り方（§4）だけ。記号と補題の番号は `README.md`、`README_p7.md`、`README_p11.md` に合わせる。

以下 $p=13$、$h_n=h(k_{13^n})$、$h_0=1$。$\ell$ は $13$ と異なる奇素数。$f$ は $\ell$ の $\bmod 13$ での位数、$s$ は $13^s\,\|\,\ell^f-1$ で決まる整数を表す。$g=14$、$M=13^{n+1}$、$N=n-s+1$、$H=13^N/2$、$\Delta=\mu_{12}\subset(\mathbb{Z}/M)^\times$。$\omega\in\Delta$ は位数 $12$ の元を 1 個固定したもの（プログラムでは $2$ の Teichmüller 持ち上げ）。$\omega^6=-1$ なので、$\Delta/\pm1$ の代表は $\omega^i$（$0\le i\le5$）。$\Phi_{12}(\omega)\equiv0 \pmod M$、すなわち $\omega^4\equiv\omega^2-1$（$d<12$、$d\mid12$ の $\Phi_d(\omega)$ は $\bmod 13$ で $0$ でないので単元）。

## 1. 主張

$n_1(\ell)$ は、$n\ge5s-1$ かつ $10^8\cdot13^{n+1-5s}\ge1573^4\,\ell^4$ を満たす最小の整数 $n$ を表す（$13^{n+1-5s}\ge(15.73\,\ell)^4$ と同値）。おおよそ $n_1(\ell)\approx5s-1+4\log_{13}(15.73\,\ell)$。

**定理 7（大きい $n$）.** $\ell$ を $13$ と異なる奇素数とする。$n\ge n_1(\ell)$ なら $\ell\nmid h_n/h_{n-1}$。

**定理 8（計算）.** $10^6$ 未満のすべての奇素数 $\ell\ne13$ と、$1\le n<n_1(\ell)$ のすべての $n$ について、$\ell\nmid h_n/h_{n-1}$（補題 U の証明書、`units3.py`）。確認の範囲は §7。

**系 A13.** $10^6$ 未満の素数は、どの $n$ でも $h(k_{13^n})$ を割らない。

$\ell=13$ は岩澤の定理。$\ell=2$ は Ichimura–Nakajima（$p\le509$）と、$h(\mathbb{Q}(\zeta_{13}))=1$、$h(k_{13^n})\mid h(\mathbb{Q}(\zeta_{13^{n+1}}))$ による（`README_p11.md` と同じ）。

**系 B13（Morisawa–Okazaki の Theorem A に依存）.** 素数 $\ell$ が $\ell^{12}\not\equiv1 \pmod{169}$ かつ $\ell^2\not\equiv1 \pmod{13}$ を満たすなら（奇素数 $\ell\ne13$ では $s=1$ かつ $f\in\{3,4,6,12\}$ と同値、密度 $10/13\approx76.9$ %。$\ell=2$ と $\ell=13$ もこの条件を満たすが、そちらは Ichimura–Nakajima と岩澤の定理による）、$\ell$ はどの $n$ でも $h(k_{13^n})$ を割らない。

系 B13 の証明：Theorem A（$7\le p\le19$）の式（`README_p7.md` の系 B7 の証明、`README_p11.md` の §1 の注意）で $K_{13}=8.57752\ldots$、$c=12\cdot13^{s-1}$。$G(13,1,12)\approx17.5$、$G(13,1,6)\approx304.6$、$G(13,1,4)\approx5317.3$、$G(13,1,3)\approx92809.4$。残りは系 A13。$f=2$（$G\approx2.8\cdot10^7$）と $f=1$（$G\approx8.0\cdot10^{14}$）、$s\ge2$ は届かない。Theorem A の式と $h(k_{13})=1$ の使い方は、`README_p11.md` の §1 の注意のとおり本文で確かめた（2026-12-07）。系 B13 のうち $f=12$ の類は Horie–Horie の結果（Morisawa–Okazaki の Theorem 1.2 (3)：$\bmod p^2$ の原始根）で既知。$f=3,4,6$ の類は、Web 検索 1 回（2026-12-09、`docs/literature.md` の最後の追記）では既知の結果が見つからなかった（網羅的ではない。MathSciNet では探していない）。

**既知の結果との関係.** Horie–Horie (2009) の Lemma 3 からは $13^{n+1-5s}\ge(6\ell)^4$（$|S^*|\le13^s$）で足りる評価が得られ、定理 7 の $(15.73\ell)^4$ より $2.62^4\approx47$ 倍（layer で約 1.5 個）よい。定理 7 は新しい主張ではない。証明書は定理 7 の $n_1(\ell)$ までを覆っているので、結論はどちらの閾値でも成り立つ。新しさの扱いは `README_p11.md` の §1 と同じ。

## 2. そのまま使えるもの

`README_p11.md` の §2 の全部（事実 (i)〜(iii)、補題 U、U′、補題 R、命題 F と $\tilde S$ の形、補題 D（一般の $p$））を、$11$ を $13$、$g=12$ を $g=14$、$\mu_{10}$ を $\mu_{12}$ に置き換えて使う。$\ell=3$ は $p-1=12$ を割るが、議論はこれを使わない。

## 3. 格子

$\mathbb{Z}^6$ の座標を $i=0,\dots,5$（$\delta=\omega^i$ に対応）で番号づける。

$$V=\{x\in\mathbb{R}^6:\ x_4=x_2-x_0,\ x_5=x_3-x_1\},\qquad\Gamma=V\cap\mathbb{Z}^6,$$
$$\Lambda=\Bigl\{D\in\Gamma:\ D_i\equiv\omega^iD_0 \pmod M\ (0\le i\le5),\ 13^s\ell\mid D_0,\ \ell\mid D_i\ (0\le i\le5)\Bigr\}.$$

$\tau(x)=(x_1,x_2,x_3,x_4,x_5,-x_0)$ とする（符号つきの巡回置換）。

**補題 K13（被覆半径）.** $c=\ell\cdot13^{(3n+3+s)/4}$、$\kappa_0=\sqrt{2/3}\,(2+\sqrt3)^{1/4}\sqrt{4/3}=1.31042\ldots$ とする。任意の $t\in V$ と、$\Lambda$ の任意の剰余類 $x^*+\Lambda$（$x^*\in\mathbb{Z}^6$）に対し、$x\in x^*+\Lambda$ で $\max_i|x_i-x^*_i-t_i|\le\kappa_0c$ を満たすものがある。

証明：

1. *$\mathbb{Z}[\zeta_{12}]$ 加群.* $\tau$ は $V$ と $\Gamma$ を保つ（$\tau(x)$ の第 4、第 5 座標は $x_5=x_3-x_1$、$-x_0=x_4-x_2$）。$V$ 上で $\tau^4=\tau^2-1$：$\tau^2(x)=(x_2,x_3,x_4,x_5,-x_0,-x_1)$、$\tau^4(x)=(x_4,x_5,-x_0,-x_1,-x_2,-x_3)$ で、$V$ の関係式から $\tau^4(x)=\tau^2(x)-x$ が座標ごとに確かめられる。よって $\mathcal{O}=\mathbb{Z}[\zeta_{12}]$ が $\zeta\mapsto\tau$ で作用する。$\lambda(z)$ を $z\in\mathcal{O}$ の基底 $1,\zeta,\zeta^2,\zeta^3$ での $1$ の係数とし、$z\mapsto(\lambda(\zeta^iz))_{0\le i\le5}$ を考えると、これは $\tau$ と可換な単射 $\mathcal{O}\to\Gamma$ で（$\zeta^6=-1$、$\zeta^4=\zeta^2-1$ から像は $\Gamma$ に入る）、$(D_0,\dots,D_3)$ への写像の行列は行列式 $\pm1$（$\lambda(\zeta^k)$ は $k=0,\dots,6$ で $1,0,0,0,-1,0,-1$）。$\Gamma\to\mathbb{Z}^4$、$x\mapsto(x_0,\dots,x_3)$ は同型なので、$\Gamma$ は階数 1 の自由 $\mathcal{O}$ 加群。
2. *$\Lambda$ は部分加群.* $D\in\Lambda$ に対し $\tau(D)_i=D_{i+1}\equiv\omega^{i+1}D_0=\omega^i\tau(D)_0$（$i\le4$）、$\tau(D)_5=-D_0=\omega^6D_0=\omega^5\tau(D)_0$。$\tau(D)_0=D_1$ は $13^s\ell$ で割れる（$13^s\mid M$）。よって $\Lambda=\beta\cdot\Gamma$（$\mathcal{O}$ は単項イデアル整域、$h(\mathbb{Q}(\zeta_{12}))=1$）。
3. *指数.* $\Gamma\cong\mathbb{Z}^4$（座標 $x_0,\dots,x_3$）で、$D_i\equiv\omega^iD_0$（$i=1,2,3$）が指数 $M^3$。$i=4,5$ の合同は $\omega^4\equiv\omega^2-1$、$\omega^5\equiv\omega^3-\omega$ から従う。$13^s\mid D_0$ で $13^s$ 倍、$\ell\mid D_0,\dots,D_3$ で $\ell^4$ 倍（$D_4,D_5$ は従う）。$|N(\beta)|=M^3\cdot13^s\cdot\ell^4=c^4$。
4. *幾何.* $\tau$ は $\mathbb{R}^6$ の直交変換で $V$ を保つ。$V$ は $\tau$ の固有値 $e^{\pm\pi i/6}$ の 2 次元部分空間 $W_1$ と $e^{\pm5\pi i/6}$ の $W_5$ の直交和で、$z$ 倍は $W_k$ の上で $|\sigma_k(z)|$ 倍の相似。（$V$ 上で $\tau$ は $\Phi_{12}(\tau)=0$ を満たし、$\Phi_{12}$ は $\mathbb{Q}$ 上既約で $\dim V=4$ なので、$\tau$ の固有多項式は $\Phi_{12}$ で、4 個の固有値はどれも重複度 1。）$\beta$ 倍の作用素ノルムは $\max(|\sigma_1\beta|,|\sigma_5\beta|)$。
5. *単数で釣り合わせる.* $u=1+\zeta$ は単数（$N(u)=\Phi_{12}(-1)=1$）で、$|\sigma_1u|=2\cos(\pi/12)$、$|\sigma_5u|=2\cos(5\pi/12)$、比は $2+\sqrt3$。$\beta$ を $\beta u^m$ に替えて比を $[(2+\sqrt3)^{-1/2},(2+\sqrt3)^{1/2}]$ に入れると、作用素ノルムは $(2+\sqrt3)^{1/4}c$ 以下（$|\sigma_1\beta||\sigma_5\beta|=|N(\beta)|^{1/2}=c^2$ で、比が $\rho$ なら最大の方は $\rho^{1/2}c$）。
6. *被覆.* $\Gamma$ は偶数番目の座標 $(x_0,x_2,x_4)$ と奇数番目の座標 $(x_1,x_3,x_5)$ に分かれ、どちらも $\{(a,b,b-a)\}$（$\mathbb{R}^3$ の中で $(1,-1,1)$ に直交する平面の $A_2$ 格子、最短ベクトルの長さ $\sqrt2$）。$A_2$ の被覆半径は $\sqrt{2/3}$：第 2 座標の符号を替えると $\{(a,-b,b-a)\}=\mathbb{Z}^3_0$（和が $0$ の整数ベクトル）で、`README_p11.md` の §3 の丸めの議論（5 を 3 に替える）で誤差の 2 乗の最大は $k(3-k)/3\le2/3$（監査の指摘 C2）。したがって$\Gamma=A_2\oplus A_2$ の被覆半径は $\sqrt{4/3}$。
7. *最大値ノルム.* $V$ の単位ベクトルの第 $i$ 座標の最大値は、$e_i$ の $V$ への射影の長さで、どの $i$ でも $\sqrt{2/3}$（$e_0$ の射影は $e_0-\frac13(1,0,-1,0,1,0)$ の形、長さの 2 乗 $2/3$）。

合わせて $\kappa_0=\sqrt{2/3}\cdot(2+\sqrt3)^{1/4}\cdot\sqrt{4/3}$。∎

## 4. 2 点の補題

**補題 L13.** $n\ge2s-1$ とし、$13^N\ge15.73\,c$ とする。このとき整数 $\tilde\alpha,\tilde\alpha'\in(0,M)$ で、$\tilde\alpha\equiv\tilde\alpha'\equiv1 \pmod{13}$ かつ補題 D の仮定を全部満たすものがある。

証明：$\kappa=\kappa_0c$。$12\kappa_0=15.7250\ldots<15.73$ なので $H>6\kappa$。$\theta=(H-6\kappa)/2>0$、$T=3\kappa+\theta$。

*差 $D$.* 補題 K13 を $x^*=0$、$t=T\cdot(1,0,\tfrac12,0,-\tfrac12,0)\in V$ に使い、$D\in\Lambda$ で $|D_i-t_i|\le\kappa$ を取る：$D_0\in[2\kappa+\theta,4\kappa+\theta]$、$|D_1|,|D_3|,|D_5|\le\kappa$、$D_2\in[T/2-\kappa,T/2+\kappa]$、$D_4\in[-T/2-\kappa,-T/2+\kappa]$。$D_0\le4\kappa+\theta=H/2+\kappa<H$。

*基点.* $\mathcal{C}$ を、$x\in\mathbb{Z}^6$ で $x_4=x_2-x_0$、$x_5=x_3-x_1$、$x_i\equiv\omega^ix_0 \pmod M$（$0\le i\le5$）、$x_0\equiv1 \pmod{13^s}$、$x_0\equiv0 \pmod\ell$、$x_i\equiv x^*_i \pmod\ell$ を満たすものとする。$x^*_0$ を中国剰余定理で取り、$x^*_i=\omega^ix^*_0 \bmod M$（$i=1,2,3$）、$x^*_4=x^*_2-x^*_0$、$x^*_5=x^*_3-x^*_1$ とすれば $x^*\in\mathcal{C}$（$i=4,5$ の合同は $\omega^4\equiv\omega^2-1$ などから）で、$\mathcal{C}=x^*+\Lambda$。目標を
$$u=\Bigl(H-\tfrac{D_0}2,\ \tfrac H2-\tfrac H6,\ \tfrac{3H}2-\tfrac{D_0}4,\ \tfrac{3H}2+\tfrac H6,\ \tfrac H2+\tfrac{D_0}4,\ \tfrac{3H}2-\tfrac H6\Bigr)$$
とする。$u_4=u_2-u_0$、$u_5=u_3-u_1$ なので $u-x^*\in V$。補題 K13 により $\tilde x\in\mathcal{C}$ で $|\tilde x_i-u_i|\le\kappa$ を取る。$\tilde\alpha=\tilde x_0$、$\tilde\alpha'=\tilde\alpha+D_0$。

*位置.* 区間を $I_j=(jH,(j+1)H)$ と書く。

- $i=0$：$D_0/2\ge\kappa+\theta/2>\kappa$ より $\tilde x_0\in(H-D_0,H)$、$\tilde\alpha'\in(H,2H)$。
- $i=1,3,5$：$u_i$ は $I_0$、$I_1$、$I_1$ の中で端から $H/3$ 離れている。$|D_i|\le\kappa$、$H/3-\kappa-\kappa>0$（$H>6\kappa$）なので、$\tilde x_i$ と $\tilde x_i+D_i$ は同じ区間に入る。
- $i=2$：$u_2=\tfrac{3H}2-\tfrac{D_0}4\in I_1$。下側：$\tilde x_2\ge u_2-\kappa>H$ は $H/2>D_0/4+\kappa$ から（$D_0/4+\kappa\le2\kappa+\theta/4<H/2$）。$D_2>0$ なので上側だけ見ればよい：$\tilde x_2+D_2\le\tfrac{3H}2-\tfrac{D_0}4+\kappa+D_2$、$D_2-\tfrac{D_0}4\le\tfrac T2+\kappa-\tfrac{T-\kappa}4=\tfrac T4+\tfrac{5\kappa}4$ なので、$\tfrac H2>\tfrac T4+\tfrac{9\kappa}4$ なら $<2H$。
- $i=4$：$u_4=\tfrac H2+\tfrac{D_0}4\in I_0$。上側：$\tilde x_4\le u_4+\kappa<H$ は上と同じ。$D_4<0$ なので下側：$\tilde x_4+D_4\ge\tfrac H2+\tfrac{D_0}4-\kappa+D_4$、$D_4+\tfrac{D_0}4\ge-\tfrac T4-\tfrac{5\kappa}4$ なので、同じ条件 $\tfrac H2>\tfrac T4+\tfrac{9\kappa}4$ で $>0$。
- 条件 $\tfrac H2>\tfrac T4+\tfrac{9\kappa}4=3\kappa+\tfrac\theta4$：$\tfrac H2-3\kappa-\tfrac\theta4=\tfrac{H-6\kappa}2-\tfrac{H-6\kappa}8>0$。

これで $0<\tilde x_i<M$ かつ $\tilde x_i+D_i$ も $\tilde x_i$ と同じ区間（$i\ge1$）。あとは `README_p11.md` の補題 L11 の証明の「位置」の最後の項と「仮定の確認」がそのまま通る（$\tilde x_i=\omega^i\tilde\alpha \bmod M$、$\omega^i\tilde\alpha' \bmod M=\tilde x_i+D_i$、$E$、$h$、$y$、$e$ の一致、$y_1=0\ne\Pi/2$、$\tilde\alpha\equiv1 \pmod{13}$、$-\delta$ の座標）。∎

$13^N\ge15.73c$ は $13^{(n+1-5s)/4}\ge15.73\ell$、すなわち $n_1$ の定義の不等式と同値。$10^8\cdot13^6<1573^4\cdot3^4$ なので、不等式から $n+1-5s\ge7$、$n\ge5s+6>2s-1$（浮動小数の $4\log_{13}(47.19)=6.01$ は余裕が小さいので整数の不等式で書く。監査の指摘 C3）。

## 5. 定理 7 の証明

`README_p11.md` の §5 と同じ（補題 L11 を補題 L13 に替える）。∎

$2^{12}\equiv40\not\equiv1 \pmod{169}$ なので、`README_p11.md` の §5 の注意と同じく、補題 R の判定が $\chi(2)=1$ で自動的に消える場合は起きない。

## 6. プログラムと検算

| ファイル | 内容 |
|---|---|
| `units3.py` | 証明書の生成（`units3.py 13 lo hi r m`）。$n_1$ は `n1_p13`。$p\ge11$ の再判定は `README_p11.md` の §6 のとおり |
| `check_complete3.py` | 完全性の検査と無作為な行の再計算 |
| `refl_p.py 13` | 命題 F を定義どおりの計算と照合 |
| `twopoint13.py` | 補題 L13 の証明の手順どおりに $D$ と基点を作り、補題 D の仮定と結論を確かめる |

検算：

- 命題 F：`refl_p.py 13`。$(\ell,n)=(3,2),(3,3),(5,2),(5,3),(7,3),(17,2),(17,3),(29,2),(53,2),(79,3),(19,3),(23,3),(191,3),(677,3),(103,2)$ で一致（$(103,2)$ は監査の指摘 C6 で追加）。$(s,f)$ は $s=1$ の $f=1,2,3,4,6,12$ と $s=2$ の $f=1,3,6,12$。
- 補題 K13 の定数：$1+\zeta$ の 2 つの絶対値の積が 1、$\Gamma$ の Gram 行列が $A_2\oplus A_2$、射影の長さ $\sqrt{2/3}$、$\tau$ が $\Gamma$ を保つことを数値で確かめた。
- 補題 L13 と補題 D：`twopoint13.py`。$\ell=3,5,7,17,53,103,19,23,677,239$（$s\le4$、$f=1,2,3,4,6,12$）で $n=n_1,n_1+1$ のとき、証明の手順で $D$ と基点が取れ（最大値ノルムの差は $\kappa$ の $0.17$〜$0.58$ 倍）、補題 D の仮定が成り立ち、閉じた式の差が右辺に一致。

## 7. 結果（2026-12-05）

証明書は `out13/u_0.txt`、`out13/u_1.txt`（`units3.py 13 3 1000000 r 2`、$r=0,1$。手元の 2 コアで約 70 分、監査の計算と並行）。SHA-256 は `out13/SHA256SUMS`。

- $10^6$ 未満の奇素数 $\ell\ne13$ は 78,496 個。全部に 1 行ずつあり、失敗はない。
- 証明書のある layer は合計 2,200,893 個。$n_1$ の最大値は 48（$s=5$ の $\ell=220861$）。
- 2 個目以降の素数 $R$ が要った $\ell$ は 48 個（`n:R'` の項は 74 個）。$R$ は最大 61 桁。
- `check_complete3.py 13 3 1000000 out13/u_0.txt out13/u_1.txt --recheck 300`（約 24 秒）：欠けも余分もなし、$s,f,n_1$ は定義と一致、すべての $R$ が $\equiv1 \pmod{2\ell\cdot13^{n_1}}$ で Pocklington の判定法を通る。無作為な 300 行を計算し直して全部成立。
- 以前の監査者の実装（`audit_p7/h_verify.py`。生成側のものを読み込まない）での計算し直し、失敗はどれも 0：
  - 無作為な行：`h_verify.py 13 rand:3000:20261205:0:1000000 ../out13/u_0.txt` と `rand:3000:20261206:0:1000000 ../out13/u_1.txt`（$s\ge3$ の行は除いて抽出）。6,000 行、167,883 個の layer。
  - $s=3,4$ の全部の行（463 行、17,624 個の layer）：`out13/hv_chunks/`（24 行ずつ、5 行ずつに分けた入力と出力）。
  - $s=5$ の 1 行（$\ell=220861$、$13^5$ 個の共役、47 個の layer）はこの実装では遅すぎるので計算し直していない（独立監査の側で 15 個の layer）。
- 独立監査の側の自前の実装（`audit_p13/`）での計算し直し：全行の構造と、$s=1$ の全 72,454 行、$s=2$ の 614 行、$s=3$ の 70 行、$s=4$ の 2 行（と例外の項の 12 個の layer）、$s=5$ の 15 個の layer、例外の項 74 個の全部。layer の数で 92.0 %、失敗 0。上と合わせると、別の実装で計算し直していないのは $s=2$ の一部の行と $s=5$ の 32 個の layer だけ。
- $s$ ごとの素数の個数：$s=1$ が 72,454、$s=2$ が 5,578、$s=3$ が 433、$s=4$ が 30、$s=5$ が 1。$s=1$ の $f=1,2,3,4,6,12$ は 6,030、6,045、12,088、12,079、12,057、24,155。

したがって系 A13 が成り立ち、系 B13 も成り立つ。

### 7.1. $10^6\le\ell<10^7$（2026-12-07、GitHub Actions）

利用者の確認のあと、`lindiv.yml`（$p=11$ の `README_p11.md` §8.1 と同じ手順）をブランチ `lindiv-p11` から起動した：run 47716885621（入力 `p=13`、`lo=1000000`、`hi=10000000`、`block=200000`、`dmax=30000`、45 ジョブ、2 時間 0 分、ジョブの合計 23.2 時間、最長 76 分、**合格**）。

- 素数 586,081 個（$10^6\le\ell<10^7$ の全部）、証明書のある layer は 18,861,055 個。$n_1$ の最大値は 59、$R$ は最大 251 ビット。`n:R'` の項は 26 個。
- 45 個の区間とも `check_complete3.py` が合格（欠けも余分もなし、$s,f,n_1$ は定義と一致、すべての $R$ が $\equiv1 \pmod{2\ell\cdot13^{n_1}}$ で Pocklington の判定法を通る）。区間が $[10^6,10^7)$ をすき間なく覆うことは `cert_collect.py` で確かめた。
- 円単数の条件は、$13^s\le3\cdot10^4$（$s\le4$）の全部の行、586,061 行、18,860,018 個の layer を `h_verify.py` で計算し直して失敗 0（共役の $\zeta$ が要った layer も 0）。
- $s\ge5$ の 20 行（$s=5$ の 19 行：$\ell=1256923,2006897,2378191,2819911,2970343,3079537,3222581,3460693,3603737,3933791,4305083,4346323,5450339,6574081,6833707,7275427,7940197,8911031,9432757$、$s=6$ の $\ell=7654109$。合わせて 1,037 個の layer）は、`lindiv_lines.yml` で 1 行を 5 layer ずつに分けて `h_verify.py` で計算し直した（利用者の確認のあと、2026-12-07）。最初の run 47737159987 では 219 個のジョブのうち 113 個が、始めの artifact の取得で落ちた。112 個は GitHub の API の回数制限、1 個（`verify (4305083, 31, 36)`）は Server Error（各ジョブが 45 個の artifact を全部取りに行っていたため。検証の失敗ではない）。ワークフローを、行を含む artifact 1 個だけを取るように直し（commit 921facb、入力 `lo`、`block`、`only`）、落ちた 113 個の範囲だけを run 47758927386 で計算し直した。2 つの run を合わせると、20 行とも範囲が $[1,n_1)$ をすき間なく覆い、確かめた layer の数は各範囲で期待どおり、失敗 0。ジョブは最長 168 分（$\ell=7654109$ の layer 51〜55）。
- 証明書（`cert-13-*` の artifact）はリポジトリに置かない。区間ごとの SHA-256 は `out13b/SHA256SUMS`（ジョブのログから写した）。artifact は 2027-03-06 に期限が切れるが、生成は決定的で、作り直したファイルはこの値で照合できる（独立監査で 2 個の区間について一致を確かめた）。

**結論（未査読）**：$10^7$ 未満の素数は、どの $n$ でも $h(k_{13^n})$ を割らない。この範囲の全行の円単数の条件が `h_verify.py` で計算し直されている。

**独立監査（`docs/audit_lindiv_p11_p13_1e7.md`、2026-12-07）**：(A)、(B) なし。$p=11$ の §8.1 の末尾と同じ手順（$p=13$ で作り直した区間は $[1.0,1.2)\cdot10^6$ と $[9.8,10)\cdot10^6$）。(C) は反映した。

## 8. 依存しているもの、未確認のこと

- `README_p11.md` の §7 と同じ（$\mathbb{Q}(\zeta_5)$ の代わりに $\mathbb{Q}(\zeta_{12})$ の類数 1、$A_4$ の代わりに $A_2$ の被覆半径）。
- 独立監査は済み（`docs/audit_lindiv_p13.md`）。人による確認はまだ。
