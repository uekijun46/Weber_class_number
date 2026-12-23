# 原典との照合（2026-12-24）

対象：`paper/class_number_one.tex`（以下「統合ノート」）と、`paper/first_layers.tex`、`paper/k53.tex`、`paper/k125.tex`、`paper/k49_k81.tex`（`main` の版と、ブランチ `note-fifth-draft` の版）が文献に帰している主張。

方法：このセッションで実際に取得して読んだ本文だけに基づく。記憶では判定していない。取得は 2026-12-23（UTC）。届いたホストは arxiv.org、zbmath.org、hal.science、eudml.org、www.numdam.org。行番号は、このブランチ（`lit/originals`、基点 07a77a3）のファイルのもの。

判定の語：

- **一致**：原典の本文を読み、ノートの記述と合っていた。
- **相違**：原典の本文を読み、ノートの記述と違う点があった（どう違うかを書く）。
- **原典に届かず**：原典は読めなかった。二次資料（zbMATH の要約やレビュー、原典を引用する別の論文）が何と言っているかを書く。

読んだファイルの識別（SHA-256 の先頭 16 桁）：Grantham–Smith v1 `ea0edf6821acc87d`、Liu v2 `46945ef6c0c0266c`、Liu v1 `8731b508459ae84f`、Yoshizaki `13bbbab7336b19d7`、Gras（HAL v3）`84a3c5f338577b10`、Gras（arXiv v3）`5a628deb1b79b766`、Masley `8753491cf3ac7b6d`、Miller（arXiv:1410.2921v4）`5e780a711e620cea`、Friedman–Ramírez-Raposo `d1156032568b28ac`。PDF はリポジトリに入れていない。

## 1. 一覧

| 項目 | ノートの主張（ファイル：行） | 実際に読んだもの | 判定 |
|---|---|---|---|
| 1a | Grantham–Smith は $h(\mathbb{Q}(\zeta_{512})^+)=1$ を仮説なしで示した（`first_layers.tex`:45、統合ノート:50、`note-fifth-draft` の `k49_k81.tex`:58） | arXiv:2612.04342v1 の全文（https://arxiv.org/pdf/2612.04342 ） | **一致**（Theorem 1.1）。統合ノート 49 行と 834 行の「原典を読んでいない」は外せる |
| 1b | Friedman の恒等式の形 $R=4\sum g(N(\mathfrak a)^2/D)$ と $g_n$ の定義（`first_layers.tex`:111–131、統合ノート:530–546） | 同上、Section 3.1 | **一致**（$1/2^n$、$(\pi^n x)^{-z}$、$(4z-1)$、係数 4 のすべて） |
| 1c | Theorem A.1（`first_layers.tex`:135–144 の命題「Grantham and Smith」、統合ノート:604–605） | 同上、Appendix A | **一致**。ただし `first_layers.tex` の文面に小さい不正確が 2 点（§2.1） |
| 1d | $G_{\mathcal M}$ の積分表示（`first_layers.tex`:192–197、統合ノート:570–573）と尾部の評価（`first_layers.tex`:205–217） | 同上、Section 3.3、Appendix B | **一致** |
| 1e | 類数公式 $hR=\sqrt D\,r_K/2^{n-1}$（`first_layers.tex`:103–105、統合ノート:184–186） | 同上、Section 2 | **一致** |
| 1f | Section 4 の内容（`note-fifth-draft` の `k49_k81.tex`:74） | 同上、Section 4（全文を §2.1 に引用） | **相違**（言い換えが原文より狭い。原文は 12 個の体のうち $k_{3^4}$ を覆う。統合ノートにはこの言及がない） |
| 2 | Friedman の Theorem A（統合ノート:546、`first_layers.tex`:128、`k53.tex`:141、`k125.tex`:508） | 原典（Invent. Math. 98）は**届かず**（EuDML の記録 https://eudml.org/doc/143745 の本文は GDZ にあり、GDZ は拒否）。zbMATH Zbl 0694.12006、Zbl 1176.11054、arXiv:1810.03675 の Lemma 9、Grantham–Smith の Section 3.1 を読んだ | **原典に届かず**。二次資料 3 個は、$g$ の正規化、$R/w$ の形、「共役差積の類が自明なら係数 4」のすべてでノートと合う |
| 3a | 階数の系は「Masley の Corollary 2.15 の一般形」で、van der Linden の Theorems 6、8 の帰結（統合ノート:200、`k125.tex`:156、`k49_k81.tex`:250） | Masley, Compositio Math. 37 (1978) の全文（https://www.numdam.org/item/CM_1978__37_3_297_0.pdf ）、p. 304–305 | **相違**：Masley の Corollary 2.15 そのものが、次数 $n$ の巡回拡大 $E/F$ についての一般形で、統合ノートの命題 3.2 と同じ主張。「一般形」と呼ぶ必要はない |
| 3b | $k_{3^3}$ の類数 1 の典拠（統合ノート:47 は Masley を含む一覧、222 行は van der Linden の Theorem 1。`CLAUDE.md` は「Masley 1978 ではない」） | 同上、Theorem 3.2（p. 310）と Table 2（p. 314） | **相違（リポジトリの記録の側）**：Theorem 3.2 は導手 70 未満だが、Table 2 の行（$f=81$、$n=27$）は $h\le5$、消去 2PC/3PD/5R、$h=1$。Miller の表が $\mathbb{B}_{3,3}$ を Masley に帰しているのは原典と合う |
| 4 | Ichimura–Nakajima：$p<500$ なら円分 $\mathbb{Z}_p$ 拡大の類群の 2 部分は自明（統合ノート:798、`first_layers.tex`:167–176） | 原典（Abh. Math. Semin. Univ. Hambg. 80）は**届かず**。zbMATH Zbl 1222.11126 のレビューと、Miller（arXiv:1410.2921v4）の Theorem 1.7 | **原典に届かず**。二次資料 2 個はノートと合う。arXiv に著者の原稿は見つからない |
| 5 | Coates の問い（統合ノート:42、`k49_k81.tex`:45）と、GRH のもとでの $h(k_{23})=1$ の典拠（統合ノート:48） | 原典は**届かず**。zbMATH Zbl 1268.11088 のレビュー、Miller の Table 1 と p. 2 の文、Gras（HAL v3）の §1.3 と脚注 | **原典に届かず**。二次資料はノートと合う |
| 6a | [Gr]：HAL hal-02935539、「survey」（`k125.tex`:746、819） | HAL の記録（https://hal.science/hal-02935539 ）、v3 の PDF、arXiv:2009.05278v3、zbMATH Zbl 1472.11279 | **相違（書誌）**：概説ではなく研究論文。出版版は J. Number Theory 228 (2021), 219–252 で、題名が原稿と違う。layer の一覧の記述は原稿と合う |
| 6b | [Yo]：arXiv:2211.15201、「$p=5$ は $\ell$ による可除性の結果だけ」（`k125.tex`:747、853） | arXiv:2211.15201v1 の全文、zbMATH Zbl 1589.11253 | **相違**：数体の節は $p=2$ だけを扱う。$p=5$ の layer の類数についての結果は載っていない。出版版がある |
| 7 | [Li26] と [Ax26]（`note-fifth-draft` の `k49_k81.tex`:84、1086、1116） | arXiv:2612.00545 の abs、v1 と v2 の PDF。Hexagon は**届かず** | [Li26] は**相違（書誌）**：題名は v2 で変わった。取り下げられていない。[Ax26] は**届かず** |
| 8 | Fukuda–Komatsu III の Corollary 1.2（Grantham–Smith が使う。`k49_k81.tex`:55、`k125.tex`:757 は別の文脈で引用） | 原典は**届かず**。zbMATH Zbl 1226.11119 のレビュー、Yoshizaki の Theorem 2.3、Miller の Theorem 1.4 | **原典に届かず**。二次資料 3 個は一致：$10^9$ 未満のすべての素数 $\ell$ はどの $n\ge1$ でも $h(k_{2^n})$ を割らない。除外される素数はない |
| 9 | Hecke の関数等式の相手の類 $C'$（統合ノート:550 は $\mathfrak d\mathfrak a^{-1}$ の類、`k53.tex`:120 と `k125.tex`:487 は $(\mathfrak d\mathfrak a)^{-1}$ の類）、Neukirch の番号 | Neukirch は**届かず**。Grantham–Smith の Section 3.1、arXiv:1810.03675 の Lemma 9 | **原典に届かず**。届いた 2 個は「共役差積の類」と書いており、統合ノートの $\mathfrak d\mathfrak a^{-1}$ と合う。`k53.tex`、`k125.tex` の $(\mathfrak d\mathfrak a)^{-1}$ とは一般には合わない |

## 2. 項目ごとの引用

### 2.1 Grantham–Smith, arXiv:2612.04342

書誌：Jon Grantham, Michael J. Smith, "The class number of $\mathbb{Q}(\zeta_{512})^+$"、arXiv:2612.04342v1 [math.NT]、投稿 2026-12-02 18:56:30 UTC、版は v1 だけ（abs ページ、2026-12-23 取得）。Comments：「10 pages. Code and certificates: this https URL」。原稿の日付は December 3, 2026。`/tmp/claude-0/s/501048701454/scratchpad/lit/gs26.pdf` と取り直した PDF は SHA-256 が一致した。

**Theorem 1.1（p. 2）。**

> We prove the following unconditional theorem.
> Theorem 1.1. Let $\mathbb{Q}^{[7]} = \mathbb{Q}(\zeta_{512})^+$, the degree-128 field in the Weber tower. Then $h(\mathbb{Q}^{[7]}) = 1$.

要旨の最初の文は「We prove unconditionally that the field $\mathbb{Q}(\zeta_{512})^+$ has class number 1.」。（原稿の記号は $\mathbb{Q}$ に角括弧つきの添字 $[k]$ を付けたもの。ここでは $\mathbb{Q}^{[k]}$ と写した。）

**類数公式（Section 2、p. 2）。**

> For a totally real field, the analytic class number formula (see Washington [17]) gives $r_K = \dfrac{2^n h_K R_K}{2\sqrt D}$, and thus $h_K R_K = \dfrac{\sqrt D}{2^{n-1}}\, r_K$.

ここで $r_K=\operatorname{Res}_{s=1}\zeta_K(s)$ で、$K=\mathbb{Q}^{[7]}$ では「the product of the 127 values $L(1,\chi^*)$」。`first_layers.tex` の式 (cnf)（103–105 行）と統合ノートの式 (2.1)（184–186 行）は同じ正規化。

**Friedman の恒等式（Section 3.1、p. 2–3）。**

> Theorem A of Friedman [5] expresses the regulator in terms of a sum over principal ideals and a sum over ideals in the class of the different. […] The different is therefore principal. The two sums in Friedman's formula thus coincide, and we use the fact that there are two roots of unity to obtain the simplified form of Friedman's identity
> $$R_K = 4 \sum_{\substack{0\ne\mathfrak a\subseteq O_K\\ \mathfrak a \text{ principal}}} g\Bigl(\frac{(N\mathfrak a)^2}{D}\Bigr).$$
> Let $\Gamma$ be the gamma function. For a totally real field of degree $n$, Friedman's weight function is
> $$g_n(x) = \frac{1}{2^n}\,\frac{1}{2\pi i}\int_{c-i\infty}^{c+i\infty} (\pi^n x)^{-z}(4z-1)\Gamma(z)^n\,dz, \qquad x>0,\ c>0.$$

`first_layers.tex` 111–125 行、統合ノート 530–542 行（$\psi=1$）と、係数 4、$1/2^n$、$(\pi^n x)^{-z}$、$(4z-1)$、$\Gamma(z)^n$ のすべてが同じ。仮定（1 の冪根が $\pm1$ だけ、共役差積が単項）も同じ。

**Theorem A.1（Appendix A、p. 5）と、その使い方。**

> Friedman's Theorem 2 [6] characterizes the zeroes of the weight function $g$ and its derivatives. Unfortunately, there is a normalization error in the proof. We prove, instead, a theorem that provides the results we need in this paper. We specialize his argument to totally real fields and correct it.
> Theorem A.1. For every integer $n\ge2$, the function $g_n$ has exactly one zero in $(0,\infty)$. It is strictly increasing up to a single maximum, strictly decreases thereafter, and tends to zero as $x\to\infty$.

証明の最後（p. 8）：「Before the maximum, $g_n$ is strictly increasing and goes from negative to positive. Past the maximum, it is strictly decreasing with limit 0.」。本文での使い方（Section 3.1、p. 3）：「Theorem A.1, proved by specializing and correcting Friedman's argument [6, Theorem 2], shows that $g$ is negative for small values of $x$, crosses zero once, and is positive after that.」、Section 3.3（p. 4）：「from Appendix A, we have that $g$ is strictly increasing while it is negative.」。

`first_layers.tex` の命題 3.2（135–139 行）「ちょうど 1 個の零点 $x_0$、$(0,x_0]$ で負かつ狭義増加、$(x_0,\infty)$ で正」は Theorem A.1 から従う。不正確な点が 2 個ある。

- 137 行「negative and strictly increasing on $(0,x_0]$」：$g_n(x_0)=0$ なので、負なのは $(0,x_0)$。
- 142 行「which corrects [Fr07, Theorem 2]」：原文が誤りと言っているのは Theorem 2 の**証明**の正規化で、主張そのものではない。原文は Friedman の議論を総実体に特殊化して直した、と書く。「whose proof specializes and corrects the argument of [Fr07, Theorem 2]」が原文に合う。

統合ノート 605 行「For $\psi=1$, Grantham and Smith use such a statement for $g_d^1$」は上の引用と合う。604 行の TODO は外せる。

**$G_M$ の積分表示（Section 3.3、p. 4–5）と尾部（Appendix B、p. 9）。**

> Let $E(z)=\sum_{\mathfrak a\in M}(N\mathfrak a)^{-2z} = \dfrac{1}{1-2^{-2z}}\prod_{p\in S}(1-p^{-2z})^{-128}$, $\Re z>0$. Define $G_M=\sum_{\mathfrak a\in M} g\bigl((N\mathfrak a)^2/D\bigr)$. We substitute in the formula for $g$ and interchange the sum and integral. We can do this because $E(c)<\infty$ and because we know the integral defining $g$ is absolutely convergent due to the decay in the gamma factor. Then accounting for symmetry, for a given $c>0$, we get
> $$G_M = \frac{1}{2^{128}\pi}\,\Re\int_0^\infty (\pi^{128}/D)^{-z}(4z-1)\Gamma(z)^{128}E(z)\,dt, \qquad z=c+it.$$

> $|\Gamma(c+it)|\le\dfrac{\Gamma(c+8)}{t^8}$, $t\ge8$. […] $|E(c+it)|\le E(c)$, $|4(c+it)-1|\le(4c+3)t$, $t\ge8$.

`first_layers.tex` の補題 4.1（192–197 行）、補題 4.2（205–217 行）、統合ノートの式 (5.1)（570–573 行、$\psi=1$）は、128 を次数に替えた同じ式。

**Section 4（p. 5）の全文。**

> 4 Related work
> The technique of using Friedman's formula for the regulator can of course be used to determine the class number of other maximal real cyclotomic fields. In a manuscript that we are preparing, as of this writing, we have checked or determined the class number of every such field with degree less than 128 or degree less than 512 with Galois group of exponent up to 32. For the latter we use the norm-relations techniques of Biasse, Fieker, Hofmann, and Page [2].
> Friedman's formula does not appear to give a sufficiently small bound to resolve the class number of $\mathbb{Q}^{[8]}$ with principal-ideal inputs within reach of a reasonable calculation.

読み方。「such field」は直前の文の「maximal real cyclotomic fields」、つまり $\mathbb{Q}(\zeta_N)^+$。「degree」は、Theorem 1.1 が $\mathbb{Q}(\zeta_{512})^+$ を「the degree-128 field」と呼んでいるので、$\mathbb{Q}(\zeta_N)^+$ の次数 $\varphi(N)/2$ と読むのが自然。仮説なしかどうかは、この節には書かれていない。

12 個の体との関係（下の表は `python3` で計算した。$k_{p^n}$ の導手は $p^{n+1}$ で、$k_{p^n}$ を含む実円分体はどれも $\mathbb{Q}(\zeta_{p^{n+1}})^+$ を含む）：

| $m$ | 導手 $f$ | $[\mathbb{Q}(\zeta_f)^+:\mathbb{Q}]$ | $k_m=\mathbb{Q}(\zeta_f)^+$ か | $\operatorname{Gal}$ の指数 | Section 4 の範囲か |
|---|---|---|---|---|---|
| $23$ | 529 | 253 | いいえ | 253 | 外 |
| $29$ | 841 | 406 | いいえ | 406 | 外 |
| $31$ | 961 | 465 | いいえ | 465 | 外 |
| $37$ | 1369 | 666 | いいえ | 666 | 外 |
| $41$ | 1681 | 820 | いいえ | 820 | 外 |
| $43$ | 1849 | 903 | いいえ | 903 | 外 |
| $47$ | 2209 | 1081 | いいえ | 1081 | 外 |
| $7^2$ | 343 | 147 | いいえ | 147 | 外 |
| $53$ | 2809 | 1378 | いいえ | 1378 | 外 |
| $59$ | 3481 | 1711 | いいえ | 1711 | 外 |
| $3^4$ | 243 | 81 | **はい** | 81 | **内（次数 81 < 128）** |
| $5^3$ | 625 | 250 | いいえ | 250 | 外 |

- 実円分体そのものであるのは $k_{3^4}=\mathbb{Q}(\zeta_{243})^+$ だけ（$p=3$ では $(p-1)/2=1$）。次数 81 は 128 未満なので、Section 4 の第 1 の範囲に入る。
- ほかの 11 個の体は、どの実円分体とも一致しない。それらを含む最小の実円分体 $\mathbb{Q}(\zeta_f)^+$ は次数が 128 以上で、Galois 群は巡回群だから指数は次数に等しく、32 を超える。よって第 2 の範囲（次数 512 未満かつ指数 32 以下）にも入らない。
- したがって、Section 4 の予告が 12 個の体について含むのは $k_{3^4}$ だけ。「degree」を円分体 $\mathbb{Q}(\zeta_N)$ の次数と読む場合は、$\varphi(243)=162\ge128$ で、$k_{3^4}$ も含まれない。原文だけからは、どちらの読み方かを決める文はない（上の「degree-128 field」が唯一の手がかり）。
- `note-fifth-draft` の `k49_k81.tex` 74 行「they have checked or determined the class numbers of all maximal real subfields of cyclotomic fields of degree less than 128」は第 1 の範囲だけの言い換えで、第 2 の範囲を落としている。また「of degree less than 128」が実部分体と円分体のどちらにかかるかが、原文より曖昧になっている。

**序文の歴史の記述（p. 1–2）。** 統合ノート 40 行に関係するので引用する。

> Cohn [4] attributes $h(\mathbb{Q}^{[2]})=1$ to Weber [19]. […] To prove that $h(\mathbb{Q}^{[3]})=1$, it suffices to check ideals of norm up to 111. Cohn says that Weber thought Reuschle's tables only went up to 100 instead of 1000, so he failed to prove that the class number was 1. Cohn, apparently a more careful reader, was able to prove the result more than 60 years after it should have been proven.
> Bauer [1] reported that $h(\mathbb{Q}^{[4]})=1$, but did not provide details of his technique. Masley [10] showed that $h(\mathbb{Q}^{[4]})\le2$ using Odlyzko's discriminant bounds; class number 1 then follows from Weber's parity theorem.
> […] Van der Linden [15] […] show[s] that $h(\mathbb{Q}^{[5]})=1$. He also shows $h(\mathbb{Q}^{[6]})=1$ under the generalized Riemann hypothesis (GRH). Miller [11] extends these techniques to unramified principal prime ideals to show that $h(\mathbb{Q}^{[6]})=1$. Under GRH, he is able to show that $h(\mathbb{Q}^{[7]})=1$.

ここで $\mathbb{Q}^{[k]}$ は次数 $2^k$ の体で、$k_{2^k}$ に当たる。[19] は Weber の Lehrbuch der Algebra II（1899）、[18] が Acta Math. 8（1886）。つまりこの原稿は、$k_{2^3}$ の類数 1 を Cohn に帰している（Miller の Table 1 も「$\mathbb{B}_{2,3}$　1　Cohn (1960)」）。統合ノート 40 行の「Weber proved … $h(k_{2^n})=1$ if $n\le3$」とは合わない。Yoshizaki（この文書の §2.6 の引用）は Weber が $n=1,2,3$ を示したと書いており、二次資料の間で分かれる。Weber と Cohn の原典には届いていない。

**この原稿にないもの。** $k_{5^3}$、$k_{7^2}$、第 1 layer の体についての記述はない（全文を読んだ）。`k125.tex` 748 行が「調べた資料」に挙げているのは、この意味で正しい。プログラムのリポジトリ（https://github.com/31and8191/weber512/ ）はこのセッションからは開けなかった。

### 2.2 Friedman, Invent. Math. 98 (1989), 599–622

原典には届かなかった。EuDML の記録（https://eudml.org/doc/143745 、Zbl 0694.12006、第 98 巻第 3 号、599–622）は本文を GDZ（gdz.sub.uni-goettingen.de）に置いており、GDZ は 1 回試して拒否された。

読めた二次資料。

(i) zbMATH Zbl 0694.12006（B. Z. Moroz によるレビュー）。Theorem A の文面はない。「the author gives here a new analytic formula for the regulator $R_k$ of a number field $k$ […] obtains new lower bounds for the regulator and, in particular, exhibits the three number fields with $R_k\le1/4$ and the nine number fields with $R_k/w_k\le1/8$」。

(ii) zbMATH Zbl 1176.11054（Friedman, "Regulators and total positivity", Publ. Mat., Barc. 51, Spec. Iss., 119–130 (2007) の要約。`first_layers.tex` の [Fr07]）。

> The classical regulator $R$ of a number field $K$ is given [cf. the author, Invent. Math. 98, No. 3, 599–622 (1989; Zbl 0694.12006)] by a rapidly convergent series of the form $\dfrac Rw=\sum_{m=1}^\infty a_m g(m^2/|D|)$, where $w$ is the number of roots of unity in $K$, $D$ is the discriminant of $K$, $a_m$ counts certain integral ideals in $K$ of absolute norm $m$, and $g:(0,\infty)\to\mathbb{R}$ is defined as $g(x):=\dfrac{1}{2^{r_1}4\pi i}\int_{2-i\infty}^{2+i\infty}(4^{r_2}\pi^{[K:\mathbb{Q}]}x)^{-s/2}(2s-1)\Gamma(\tfrac s2)^{r_1}\Gamma(s)^{r_2}\,ds$ […] Namely, $g(x)$ has a unique zero in $(0,\infty)$, and the same holds for each derivative of $g$.

（zbMATH の表示では $4^{r_2}$ が「$4r^2$」、$\Gamma(s)^{r_2}$ が「$\Gamma(\frac s2)^{r_2}$」になっている。下の (iii) の式に合わせて読んだ。）

(iii) E. Friedman, G. Ramírez-Raposo, arXiv:1810.03675, Lemma 9（p. 6。出典は [ADF, Lemmas 4 and 5]）。

> $g(x):=\dfrac{1}{2^{r_1}4\pi i}\int_{2-i\infty}^{2+i\infty}(\pi^n4^{r_2}x)^{-s/2}(2s-1)\Gamma(s/2)^{r_1}\Gamma(s)^{r_2}\,ds$ $(x>0,\ n:=r_1+2r_2)$. Suppose $0<d_1\le|D_k|\le d_2\le d_3$, and assume $g(4/d_3)\ge0$. Then for any $N\in\mathbb{N}$ we have $R_k\ge2G(d_1,d_2,N)$ […] If the ideal class of the different of $k$ is trivial, then $R_k\ge4G(d_1,d_2,N)$.

照合。総実（$r_2=0$、$r_1=n$）で $s=2z$ と置くと、$\frac{1}{2^n4\pi i}\cdot2\int(\pi^nx)^{-z}(4z-1)\Gamma(z)^n\,dz=\frac{1}{2^n}\frac{1}{2\pi i}\int\cdots dz$ で、ノートの $g_n$ と同じ。$w=2$ で、共役差積の類が自明なら 2 個の和が一致して $R=4\sum g$ になる、という形も (ii)、(iii)、Grantham–Smith の Section 3.1 の 3 個で一致する。統合ノート 546 行「For $\psi=1$, this is the identity of Friedman [Fr89, Theorem A] in the form used in [GS26, Section 3.1]」の後半（[GS26] の形）は原典で確かめた。前半（Theorem A という番号と文面）は、Grantham–Smith が「Theorem A of Friedman [5]」と書いていることによる。

### 2.3 Masley, Compositio Math. 37 (1978), 297–319

Numdam の PDF（24 ページ、1 ページ目は Numdam の表紙）の全文。文字の読み取りが崩れている箇所は、ページの画像で読んだ（p. 304、305、310、314、315）。

**Theorem 2.14 と Corollary 2.15（p. 304–305）。**

> Theorem 2.14 (Structure): Let $E/F$ be a cyclic extension of degree $n$ and let $p$ be a prime which divides neither $n$ nor $h(\tilde E)$ for $F\subset\tilde E\subsetneq E$. Let $q=p^a$ for some positive integer $a$. Then the $q$-rank of $C(E)$ is divisible by $f$, the order of $p$ modulo $n$.

> Corollary 2.15 (Rank): Suppose $E/F$ is a cyclic extension of degree $n$. Let $p$ be a prime which does not divide $h(\tilde E)$ for any field $\tilde E$ with $F\subset\tilde E\subsetneq E$ and which does not divide $n$. If $p\mid h(E)$ then the $p$-rank of $C(E)$ is a multiple of $f$, the order of $p$ modulo $n$, and $p^f\mid h(E)$.

統合ノートの命題 3.2（202–207 行）は、記号を替えただけで Corollary 2.15 と同じ主張（次数 $d$ の巡回拡大、$\ell\nmid d$、真の中間体の類数を $\ell$ が割らない、結論 $\ell^f\mid h(E)$）。したがって 200 行「it is the general form of the rank corollary of Masley」は、Masley の系が素数次などの特別な場合であるかのように読め、原典と合わない。素数次の形で述べているのは Miller（arXiv:1410.2921v4、p. 4）：「we will use the following version of the Rank Theorem (see Masley [14], Cor 2.15) […] Rank Theorem. Let $K$ be a number field of prime degree $p$ over the rationals. If a prime $q$ not equal to $p$ divides the class number of $K$, then $q^f$ divides the class number, where $f$ is the order of $q$ modulo $p$.」。リポジトリの `README.md` 36 行は「Masley の Cor. 2.15（巡回拡大 $E/F$ に対する一般形）」と正しく書いている。

**$k_{3^3}$（導手 81、次数 27）。** 序文（p. 298）：「In particular, we show that the class number of any real abelian field of prime power conductor less than 71 has class number one.」。Section 3（p. 309–310）：

> In this section we apply the results of the preceding sections to calculate the class numbers of most of the real cyclic number fields of prime power conductor less than 100. Our results are compiled in Table 2 which we explain below. The class number was one for all the fields for which we were able to make a complete computation.

> Theorem 3.2: Any real abelian number field of prime power conductor less than 70 has class number one.

> We conjecture that 70 may be replaced by 100. […] Using our techniques we can use this improved but conditional class number bound function to replace 70 by 100 in theorem 3.2.

Table 2（p. 314、「Real cyclic fields of prime power conductor < 100」）の行（列は $f$、$n$、rd、$h\le$、Elimination、$h=$）：

| $f$ | $n$ | rd | $h\le$ | Elimination | $h=$ |
|---|---|---|---|---|---|
| 9 | 3 | 4.33 | 1 | | 1 |
| 27 | 9 | 14.67 | 1 | | 1 |
| 81 | 27 | 45.83 | 5 | 2PC/3PD/5R | 1 |
| 25 | 5 | 13.14 | 2 | 2PU | 1 |
| 49 | 7 | 28.11 | 4 | 2, 3PU | 1 |
| 64 | 16 | 30.65 | 2 | 2PC | 1 |

記号の説明（p. 310）：「$h\le$」は Theorem 1.8（Class Number Bound）による上界、PC は Parity Check Theorem (2.21)、PD は Pushing Down Theorem (2.7)、PU は Pushing Up Corollary (2.2)、R は Rank Corollary (2.15)。p. 311：「A blank in the "$h=$" column of Table 2 indicates that Bauer [1] computed $h$, but we know of no independent verification. A question mark indicates that we are unaware of any computation of $h$.」。行 $(81,27)$ は空欄でも疑問符でもなく $h=1$。上界 $h\le5$ は Theorem 1.7、1.8 の関数 $G(x)$ から出ている。この関数は定義（p. 299）により、次数 $n$ の総実体の根判別式の下限以下の値を取る関数（「class number bound function」）で、Odlyzko の仕事 [23–26] による、仮説なしのもの。仮説つきの関数（「this improved but conditional class number bound function」、p. 311）が出てくるのは「70 を 100 に替える」ところだけ。Theorem 3.2 が 70 で止まるのは、導手 71、次数 35 の体（rd 62.86）に上界がなく「?」だから（Table 2、p. 315）。

結論：Theorem 3.2 の文面は導手 81 を含まないが、Table 2 は $k_{3^3}$（と $k_3$、$k_{3^2}$、$k_5$、$k_7$、$k_{2^4}$）の類数 1 を、消去の方法つきで与えている。Miller の Table 1 の「$\mathbb{B}_{3,3}$　1　Masley (1978) [14]」は原典と合う。`docs/literature.md` 134–135 行（MathSciNet のレビューだけに基づく「不正確」という判断）と `CLAUDE.md` の項目 2 の「Masley 1978 ではない」は、原典に照らすと言い過ぎ。統合ノート 47 行の一覧に Masley があるのは正しく、222 行の van der Linden の Theorem 1 による証明もそのままでよい。

### 2.4 Ichimura–Nakajima, Abh. Math. Semin. Univ. Hambg. 80 (2010), 175–182

原典には届かなかった（Springer）。arXiv の著者検索（Ichimura）に該当する原稿はなかった。

zbMATH Zbl 1222.11126（A. Nickel によるレビュー）：

> […] we denote by $h_{F_n}$ the class number of $F_n$, and by $Cl_{F_\infty}$ the direct limit of the ideal class groups of $F_n$. […] In the paper under review the authors show that $Cl_{F_\infty}(2)$ is trivial if $p<500$ and either $F=\mathbb{Q}$ or the order of $2 \bmod p$ is even and $F$ is the maximal subfield of the $p$-th cyclotomic field $\mathbb{Q}(\zeta_p)$ such that $[F:\mathbb{Q}]$ is a power of two. For this, they use an explicit bound $N(p)$ as above which is easily obtained from work of K. Horie […].

Miller, arXiv:1410.2921v4, p. 2：

> Theorem 1.7 (Ichimura, Nakajima). For all positive integers $n$ and primes $p<500$, the class number of $\mathbb{B}_{p,n}$ is odd.

統合ノート 798 行と `first_layers.tex` 172 行の文（$p<500$、$F=\mathbb{Q}$、類群は直極限）はレビューと合う。$h(k_{p^n})$ が奇数という帰結は、Miller の定理の形でそのまま述べられている。書誌（80 巻 2 号、175–182）は zbMATH と合う。関連：同じ著者の J. Math. Soc. Japan 64 (2012), 317–342（Zbl 1247.11136）は $p\le509$ で $h_n/h_0$ が奇数（$h_n$ は $\mathbb{Q}(\zeta_{p^{n+1}})$ の類数）。

### 2.5 Coates, The enigmatic Tate–Shafarevich group

原典には届かなかった（AMS/IP Stud. Adv. Math. 51。arXiv にはない）。

zbMATH Zbl 1268.11088（T. Ward によるレビュー）。書誌：「Fifth international congress of Chinese mathematicians. Proceedings of the ICCM '10, Beijing, China, December 17–22, 2010. Part 1. […] AMS/IP Studies in Advanced Mathematics 51, pt.1, 43-50 (2012)」。類数に関係する箇所：

> In section 3, the author states some speculative conjectures about abelian varieties over the compositum of different $\mathbb{Z}_p$-extensions. To be more precise, given a number field $F$ we write $F(cyc)$ for the compositum of the cyclotomic $\mathbb{Z}_p$-extensions of $F$ for all primes $p$. […] He also discusses a conjecture on class numbers of subfields of $F(cyc)$ with some numerical results in this direction.

Miller, arXiv:1410.2921v4：Table 1（p. 2）「$\mathbb{B}_{17,1}$, $\mathbb{B}_{19,1}$, $\mathbb{B}_{23,1}$　1 (under GRH)　Coates, Liang, Mihăilescu (2012) [3]」（[3] は Coates のこの論文）、p. 2「Coates [3] posed the following natural question: Do all $\mathbb{B}_{p,n}$ have class number 1?」、Section 8「we have proved that the class numbers of $\mathbb{B}_{p,1}$ are 1 for $p\le31$ (conditional on GRH in the cases of $p=23$, 29 and 31)」。

Gras（HAL v3、§1.3 と脚注 1）：「the case of $\hat{\mathbb{Q}}$ ($F=\mathbb{Q}$) being at the origin of a question of Coates [9, Section 3] on the possible triviality of the $\mathcal{C}_{\mathbb{Q}(N)}$ in $\hat{\mathbb{Q}}$, or at least of their extreme rarity.」、「I warmly thank John Coates for sending me his conference paper (loc.cit.), not so easy to find for me, but which contains very useful numerical and bibliographical information.」。

統合ノート 42 行（Coates の問い）、48 行（GRH のもとでの 23 の典拠に [Co12]）は、これらと合う。Gras によると、Coates の問いは合成数次の layer $\mathbb{Q}(N)$ も含み、「自明か、少なくとも極めて稀か」という形。問いのある節は Section 3（zbMATH のレビューと Gras が一致）。

### 2.6 Gras と Yoshizaki

**Gras。** hal-02935539 と arXiv:2009.05278 は同じ論文（HAL の記録に「ARXIV : 2009.05278」「DOI : 10.1016/j.jnt.2021.04.019」）。

- 出版版：Georges Gras, "Tate–Shafarevich groups in the cyclotomic $\hat{\mathbb{Z}}$-extension and Weber's class number problem", J. Number Theory 228 (2021), 219–252（zbMATH Zbl 1472.11279、HAL の記録の題名もこれ）。
- 原稿：HAL は v1（2020-09-10）、v2（2020-09-30）、v3（2020-11-08）。arXiv は v1（2020-09-11）、v2（2020-10-01）、v3（2020-11-10）。v3 の PDF の題名は "Weber's class number problem and $p$-rationality in the cyclotomic $\hat{\mathbb{Z}}$-extension of $\mathbb{Q}$"（28 ページ、Date: November 5, 2020）で、出版版の題名と違う。
- 概説ではなく研究論文（要旨：「We give a new method testing $\mathcal{T}_K\ne1$ (Theorem 4.6, Table 6.2) and characterize the $p$-extensions $F$ of $K$ in $\hat{\mathbb{Q}}$ with $\mathcal{C}_F\ne1$」）。
- layer についての記述（v3、§1.1、p. 2）：

> The computation of the class number have been done in few cases because of limitation of the order of magnitude of the degree $N$ and of $p$; for instance, the results given in [46, 47, Tables 1, 2] only concern $\ell^n=2^7,3^4,5^2,11,13,17,19,23,29,31$ ($2^7,3^4,29,31$ under GRH).

（[46]、[47] は Miller の Acta Arith. 2014 と J. Number Theory 2015。）`k125.tex` 746 行の「$k_{2^7}$、$k_{3^4}$、$k_{5^2}$、$k_{11},\dots,k_{31}$ を挙げ、$k_{5^3}$ はない」は原稿と合う。括弧の中に 23 がないので、この文は $k_{23}$ を GRH なしの側に置いているが、Miller の表では $k_{23}$ は GRH のもと。Gras の側の書き落としと考えられる。出版版にこの文が残っているかは確かめていない（Elsevier には届かない）。

**Yoshizaki。** Hyuga Yoshizaki, "Weber's class number problem and its variants"、arXiv:2211.15201v1（2022-11-28、15 ページ、「Dedicated to Professor Toshie Takata」）。出版版：M. Morishita et al. (eds.), Low Dimensional Topology and Number Theory, Springer Proc. Math. Stat. 456, Springer, Singapore, 2025, pp. 363–379（zbMATH Zbl 1589.11253、DOI 10.1007/978-981-97-3778-9_14）。

類数 1 が知られている layer についての記述（§2.1、p. 2–3。冒頭に「In this section, we focus on the most well-studied case $p=2$.」）：

> In 1886, H. Weber [Web00, Theorem C] showed that $h(\mathbb{B}_n)$ are odd for all positive integers $n$. He also showed $h(\mathbb{B}_n)=1$ for $n=1,2,$ and 3 by hand calculations. After Weber's study, the development of computers allowed researchers to determine the class numbers of $\mathbb{B}_n$ as bellow.
> • $h(\mathbb{B}_4)=1$ (Bauer [Bau69, Ergebnis], Masley [Mas78, Theorem 3.2])
> • $h(\mathbb{B}_5)=1$ (Linden [vdL82, Theorem 1])
> • $h(\mathbb{B}_6)=1$ (Miller [Mil14, Theorem 2.1])
> • $h(\mathbb{B}_7)=1$ under Generalized Riemann Hypothesis (Miller [Mil14, Theorem 2.2])

奇数の $p$ については、Problem 1.1（すべての $p$ についての問い）と Theorem 2.12（類数の $p$ 進収束）があるだけで、$\mathbb{Q}$ の円分 $\mathbb{Z}_p$ 拡大の layer の類数や、素数 $\ell$ による可除性の結果は述べられていない。「$p=5$」が出てくるのは §4 の関数体と結び目の例（p. 10、13）で、$\mathbb{Q}$ 上の layer の話ではない。`k125.tex` 747 行「for $p=5$, it treats only results on the divisibility by prime numbers $\ell$」は原典と合わない。合う書き方：「its historical part treats only $p=2$, and no class number of a layer with $p=5$ appears」。

### 2.7 Liu, arXiv:2612.00545 と Hexagon の原稿

abs ページ（2026-12-23 取得）：

- 著者：Baiying Liu。分類：math.NT、math.RT。
- 版：v1 は 2026-11-30 23:30:50 UTC（226 KB）、v2 は 2026-12-03 18:55:16 UTC（226 KB）。v2 が現在の版。取り下げの表示はない。
- 題名：v2 は "On the Extended Riemann Hypothesis for Totally Real and CM Fields"。v1 の PDF の題名は "On the Generalized Riemann Hypothesis for Totally Real and CM Fields"。
- Comments：「Comments are welcome. Revision based on the new version of the DKSW paper. The first version of this paper was submitted to Hexagon on November 29, 2026 [22]」。
- 要旨（v2）：

> We prove the Extended Riemann Hypothesis for the Dedekind zeta function of every totally real or CM field. We compare upper and lower covolume bounds on the same automorphic family over an auxiliary CM field. The comparison gives a one-sided bound for a centered prime remainder. Artin formalism gives zero- and pole-freeness off the critical line in the open strip for Artin factors with a totally real or CM splitting field. For a finite-order Hecke character over a totally real or CM field, we characterize when the cyclic extension cut out by the character is itself totally real or CM. This gives the Riemann hypothesis for the characters satisfying that condition and for their imaginary norm twists. Over $\mathbb{Q}$, the Dirichlet theorem and the norm-shift identity give the Riemann hypothesis for every continuous unitary Hecke character. We also obtain a critical-line result for unitary Weil representations with finite projective image under conditions on their determinant and splitting field. By cyclic automorphic induction, we obtain cuspidal standard L-functions satisfying the Riemann hypothesis in every rank over every totally real or CM base field.

- v2 の PDF（約 190 ページ）の Theorem 1.1（p. 4）：「If $F$ is totally real or CM, every zero of $\zeta_F$ in $S$ has real part 1/2.」（$S$ は開いた帯 $0<\operatorname{Re}s<1$）。謝辞（p. 7）：「A companion Lean 4 development formalizes the Dedekind-zeta conclusions of Theorem 1.1 relative to two Brumer–Stark results from the literature.」、AI の利用の記載がある。文献 [22] は「B. Liu, On the Generalized Riemann Hypothesis for Totally Real and CM Fields, Hexagon preprint 2611.01371, 2026.」。
- 証明の正しさは、このセッションでは評価していない。読んだのは abs、目次、序文の定理と謝辞、文献表。

`note-fifth-draft` の `k49_k81.tex` 1116 行の題名「On the generalized Riemann hypothesis for totally real and CM fields」は v1 の題名。84 行「Proofs of the Riemann hypothesis for the Dedekind zeta functions of totally real fields have recently been announced」は、[Li26] については要旨と合う。

**[Ax26]（「Axiom Math, …, Hexagon preprint hexagon:2611.01389」）。** 届かなかった。Hexagon のホストは許可されていない（1 回試して拒否）。Liu の v2 の文献表にこの番号はない。同じ文献表にある Hexagon の原稿は 2611.01134v1、2611.01218v1、2611.01371（どれも Liu）、2611.01307v1（M. Jaswal）で、番号の形は [Ax26] と同じ。[Ax26] の著者、題名、内容は確かめられていない。

### 2.8 Fukuda–Komatsu III, Int. J. Number Theory 7 (2011), 1627–1635

このセッションでは原典に届かなかった（World Scientific）。`docs/literature.md` 248 行に、2026-11-30 に別のセッションが PDF の本文を読んだ記録がある。

zbMATH Zbl 1226.11119（R. Quême によるレビュー）：

> Theorem: Let $\ell$ be an odd prime number and $2^c$ be the exact power of 2 dividing $\ell-1$ or $\ell^2-1$ according as $\ell\equiv1 \bmod 4$ or not and put $m_\ell=2c-1+[\frac12\log_2\ell]$. Then $\ell$ does not divide $h_n/h_{m_\ell}$ for any integer $n\ge m_\ell$. Corollary: Let $\ell$ be a prime number less than $10^9$. Then $\ell$ does not divide $h_n$ for all $n\ge1$.

Yoshizaki（p. 3）：「Theorem 2.3 ([FK11, Corollary 1.2]). If a prime number $l$ satisfies $l<10^9$, then we have $l\nmid h(\mathbb{B}_n)$ for all $n\ge1$.」。Miller（p. 1）：「Theorem 1.4 (Fukuda, Komatsu). For all positive integers $n$, the class number of $\mathbb{B}_{2,n}$ is not divisible by any prime less than $10^9$.」。

3 個とも、除外される素数は「$10^9$ 未満のすべての素数」で、例外はない。Grantham–Smith は $h_K<10^9$（Proposition 3.1）を示してから「Corollary 1.2 of [7] rules out every possible prime divisor of $h_K$」（p. 5）と結論しており、上界と系の範囲は合っている。注意：zbMATH のレビューの $m_\ell$ の式（$2c-1+[\frac12\log_2\ell]$）は、`docs/literature.md` 248 行に記録された原典の式（$2s+\lfloor\frac12\log_2(\ell-1)\rfloor-2$）と形が違う。ノートはこの式を使っていない。

### 2.9 Neukirch, Chapter VII, Corollary 5.11 と類 $C'$

Neukirch の本には届かなかった。番号（Chapter VII, Corollary 5.11）は未確認のまま。

届いた資料が類について言っていること：Grantham–Smith の Section 3.1「a sum over principal ideals and a sum over ideals in the class of the different」、Friedman–Ramírez-Raposo の Lemma 9「If the ideal class of the different of $k$ is trivial, then $R_k\ge4G(d_1,d_2,N)$」。どちらも、単項イデアルの類 $C$ の相手を「共役差積 $\mathfrak d$ の類」としている。

- 統合ノート 550 行「$C'$ denotes the class of $\mathfrak d\mathfrak a^{-1}$ for an ideal $\mathfrak a$ in $C$」：$C$ が単項類なら $C'=[\mathfrak d]$ で、上の 2 個と合う。
- `k53.tex` 120 行、`k125.tex` 487 行「$C'$ is the class of $(\mathfrak d\mathfrak a)^{-1}$」：$C$ が単項類なら $C'=[\mathfrak d]^{-1}$ で、一般には $[\mathfrak d]$ と違う。Friedman の定式化（二次資料による）とは合わない。
- これらのノートが使うのは $\mathfrak d$ が単項の場合だけで、そのときはどちらの書き方でも $C'=C$。証明には影響しない。
- 関数等式そのものを述べた原典（Neukirch、Lang、Hecke）は読めていない。`docs/audit_k125_note_v3.md` の C6 の導出（$CC'=[\mathfrak d]$）は、届いた 2 個の資料と合う。

## 3. `paper/class_number_one.tex` への帰結

行番号は今の版のもの。文案は英語（ノートが英語のため）。

1. **49–50 行（TODO と $k_{2^7}$ の文）。** TODO は外せる。文案：「The field $k_{2^7}$ is the maximal real subfield of $\mathbb{Q}(e^{2\pi i/512})$, and Grantham and Smith proved in the recent preprint \cite[Theorem 1.1]{GS26} that its class number is $1$, without this hypothesis.」。系 1.2（61–64 行）に $2^7$ を戻すかどうかは利用者の判断（典拠は査読前の原稿。戻すなら「by the preprint [GS26]」と明記する）。
2. **59 行の後、または 830–834 行（$k_{3^4}$ についての予告）。** 今の版には Section 4 への言及がない。原文は $k_{3^4}=\mathbb{Q}(e^{2\pi i/243})^+$（次数 81）を範囲に含む。文案：「Grantham and Smith state in \cite[Section 4]{GS26} that, in a manuscript in preparation, they have checked or determined the class number of the maximal real subfield of every cyclotomic field for which this subfield has degree less than $128$, and of some further ones. This range contains $k_{3^4}$, which is the maximal real subfield of $\mathbb{Q}(e^{2\pi i/243})$ and has degree $81$. The other eleven fields of \cref{thm:main} are not maximal real subfields of cyclotomic fields, and the maximal real subfields that contain them are outside the stated range.」。「次数」の読み方（§2.1）に 1 個の解釈が入るので、原文の語句「every such field with degree less than 128 or degree less than 512 with Galois group of exponent up to 32」をそのまま引用する形にしてもよい。
3. **40 行（Weber と $n\le3$）。** Grantham–Smith の序文と Miller の Table 1 は $k_{2^3}$ を Cohn (1960) に帰す。47 行の一覧に Cohn があるので、40 行は「Weber \cite{We86} proved that $h(k_{2^n})$ is odd for every $n$.」だけにすれば、どの二次資料とも矛盾しない（`k49_k81.tex` 43 行も同じ文）。Weber と Cohn の原典は未確認。
4. **200 行（階数の系の帰属）。** 文案：「The following is the rank corollary of Masley \cite[Corollary 2.15]{Ma78}; see also \cite[Theorems 6 and 8]{vdL82}.」。命題の見出し「[Masley, van der Linden]」はそのままでよい。同じ文が `k125.tex` 156 行、`k49_k81.tex` 250 行にある。
5. **222 行（命題 3.3 の証明）。** 変更は不要。加えるなら：「These five fields also appear with class number $1$ in \cite[Table 2]{Ma78}.」（導手 9、27、81、25、49 の行を §2.3 で確かめた）。47 行の一覧の Masley は正しい。
6. **86 行（Friedman の恒等式の説明）。** 「an identity of Friedman \cite{Fr89} expresses the regulator as a sum over the principal ideals」は、共役差積が単項のときの形。原文に合わせるなら：「… expresses the regulator as a sum over the ideals of two ideal classes, which both are the class of principal ideals for our fields」。必須ではない。
7. **546 行。** 変更は不要。「in the form used in [GS26, Section 3.1]」は原典で確かめた。Friedman の Theorem A の文面は未確認のままなので、第 8 節にそう書く（下の 9）。
8. **604–605 行（TODO と注意 5.5）。** TODO は外せる。文案：「For $\psi=1$, Grantham and Smith prove that $g_d^1$ has exactly one zero and is strictly increasing up to a single maximum \cite[Theorem A.1]{GS26}, and they use this to bound the negative terms; the bounds of this note for $m\le47$ were first obtained in that way, with slightly larger values, and the present bounds do not depend on it.」。
9. **829–834 行（文献の確認の範囲）。** 834 行「We have not read the preprint \cite{GS26} itself; what we say about it relies on its title and on secondary records.」は事実でなくなった。文案：「We read the first version of the preprint \cite{GS26} (December 2, 2026). We could not obtain \cite{Fr89}, \cite{IN10}, \cite{Co12}, and \cite{Ne99}; what we say about them relies on reviews in zbMATH and on the way in which \cite{GS26} and \cite{Mi15b} cite them.」。833 行の zbMATH については §5 の追加の確認を参照（題名の範囲では確認できたと書ける。MathSciNet は未確認のまま）。
10. **798 行（Ichimura–Nakajima）。** 変更は不要。Miller の定理（arXiv 版の Theorem 1.7）が「$h(k_{p^n})$ は奇数」をそのまま述べているので、`\cite{IN10}` に「see also \cite{Mi15b}」を足せば、直極限と単射性の説明を短くできる。出版版での定理の番号は、このセッションでは確かめていない（下の 12）。
11. **550 行（$C'$）。** 変更は不要（届いた資料と合う）。`k53.tex` 120 行と `k125.tex` 487 行は「the class of $\mathfrak d\mathfrak a^{-1}$」に直すのがよい。
12. **47 行の「\cite[Table 1 and Theorem 7]{Mi15b}」。** arXiv:1410.2921v4 では $k_{13}$、$k_{17}$、$k_{19}$ の定理は Theorem 1.8。arXiv 版で予想を除いて定理だけを数えると 7 番目になるので、出版版の番号（Theorem 7）と矛盾はしないが、出版版はこのセッションでは読めていない（`docs/literature.md` に、以前 PDF で読んだ記録がある）。
13. **862 行（[GS26] の書誌）。** 著者、題名、番号は abs と一致。変更は不要。

ほかのノートへの帰結。

- `first_layers.tex` 137 行：「on $(0,x_0]$」は「negative on $(0,x_0)$, strictly increasing on $(0,x_0]$」に。142 行：「which corrects [Fr07, Theorem 2]」は「whose proof specializes and corrects the argument of [Fr07, Theorem 2]」に。
- `k125.tex` 746 行：「The survey of Gras」は「The article of Gras」に。819 行の書誌：「G.~Gras, Tate--Shafarevich groups in the cyclotomic $\hat{\mathbb{Z}}$-extension and Weber's class number problem, J. Number Theory \textbf{228} (2021), 219--252; preprint version: Weber's class number problem and $p$-rationality in the cyclotomic $\hat{\mathbb{Z}}$-extension of $\mathbb{Q}$, hal-02935539v3, arXiv:2009.05278v3.」。引用している文は原稿（v3）の §1.1。
- `k125.tex` 747 行：§2.6 の文案に。853 行の書誌：「H.~Yoshizaki, Weber's class number problem and its variants, in: Low Dimensional Topology and Number Theory, Springer Proc. Math. Stat. \textbf{456}, Springer, Singapore, 2025, pp.~363--379; arXiv:2211.15201.」。
- `note-fifth-draft` の `k49_k81.tex` 74 行：原文の語句を引用する形に（§2.1）。この稿の対象の体のうち、Section 4 の範囲に入るのは $k_{3^4}$。1116 行：題名を v2 のもの（Extended Riemann Hypothesis）にするか、v1 と明記する。1086 行の [Ax26] は未確認。
- `CLAUDE.md` の項目 2 の「Masley 1978 ではない」と `docs/literature.md` 134–135 行：Masley の Table 2 に $(81,27)$、$h=1$ の行があることを追記するのがよい（このブランチでは既存のファイルを変えていない）。

## 4. 届かなかったもの

- Friedman, Invent. Math. 98 (1989)：GDZ（gdz.sub.uni-goettingen.de）が拒否。Theorem A の文面と番号は未確認。
- Friedman, Publ. Mat. 51 (2007)（[Fr07]）：本文は未取得（EuDML の記録 https://eudml.org/doc/41917 の先は別のホスト）。zbMATH の要約だけ。
- Ichimura–Nakajima (2010)、Fukuda–Komatsu III (2011)、Coates (2012)、Neukirch：出版社のホストには届かない。
- Miller, J. Number Theory 150 (2015) の出版版、Gras の出版版：Elsevier には届かない。arXiv と HAL の版を読んだ。
- Weber (1886)、Cohn (1960)：未取得。$k_{2^3}$ の帰属は二次資料の間で分かれる（§2.1）。
- Hexagon の原稿（[Ax26]）：ホストが許可されていない。
- Grantham–Smith のプログラムのリポジトリ（github.com/31and8191/weber512）：このセッションに付いておらず、開けなかった。
- MathSciNet：届かない。
- 利用者の Dropbox の PDF：このセッションには道具がない。

## 5. 追加の確認（zbMATH、題名の範囲）

統合ノート 833 行が「まだ」としている zbMATH を、次の範囲で見た（2026-12-23）。

- Miller, J. Number Theory 150 (2015)（Zbl 1319.11078）を引用する 5 件、Miller, Acta Arith. 164 (2014)（Zbl 1305.11098）を引用する 21 件の題名。
- 検索「"class number" & "cyclotomic" & ("Z_p-extension" | "Weber") & py:2015-2026」の 15 件の題名。

題名の範囲で、次数 47、53、59、$5^3$（および 37、41、43、$7^2$）の layer の類数を決めたものはなかった。いちばん近いのは Kogoshi–Morisawa, Exp. Math. 29 (2020), 470–474（Zbl 1491.11104）で、レビューによると「for $p=29,31$, $h_{p,n}$ is indivisible by $\ell$ provided $\ell$ is a primitive root modulo $p^2$」という型の結果（`docs/literature.md` 127 行の記録と合う）。本文の全文検索ではなく、arXiv の未出版の原稿は Grantham–Smith 以外は見ていない。

書誌の細かい点：zbMATH は Miller の Acta Arith. の論文を 381–397 としている（統合ノート 876 行は 381–398。Grantham–Smith と Kogoshi–Morisawa の文献表は 381–398、Yoshizaki は 381–397）。以前の記録（`docs/literature.md` 92 行）のとおり、資料によって分かれる。
