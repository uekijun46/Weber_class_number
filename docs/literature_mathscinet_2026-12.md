# MathSciNet での確認と原典の入手（2026-12）：実行できた範囲の記録

依頼は `docs/mathscinet_request_2026-12-24.md`。作業日は 2026-12-23（UTC。利用者の現地の日付では 12-24）。ブランチは `lit/mathscinet`（基点は `origin/integrate-k59` の 60386b6）。この文書は、このセッションで実際に開いたページと、実際に返ってきた応答だけに基づく。記憶による記述はない。行番号は、このブランチのファイルのもの。

## 1. 結論

1. **MathSciNet には入れなかった。検索は 1 件も実行できていない。** 依頼は「VPN につないだ利用者の Mac で行う」ことを前提にしていたが、このセッションはクラウドの機械で動いており、利用者の Mac には接続できなかった（§2.1）。利用者がホストを許可したあと、クラウドの機械から MathSciNet を開いた。検索のページの枠は表示されたが、検索を送ると機関の認証の画面へ回され、購読者として扱われなかった（§2.2）。したがって、統合ノート `paper/class_number_one.tex` の主張のうち $m\in\{47,53,59,5^3\}$（導手 2209、2809、3481、625）についての MathSciNet での確認は、**未確認のまま**である。依頼の「調べること」の 1（被引用の一覧）、2（検索語）、3（著者）はどれも行っていない。
2. **12 個の体について、新しい先行結果は見つかっていない。** ただしこれは、このセッションで見た arXiv の範囲（§3）に限った記述で、`docs/literature_search_2026-12-24.md` の判定を変える材料がなかったという意味である。MathSciNet での確認を含まない。
3. **Grantham–Smith (arXiv:2612.04342) の後続の原稿は、arXiv には出ていない（§3）。** MathSciNet では見ていない。
4. **Friedman 1989 の原典を入手して読んだ（§4.1）。**
   - Theorem A は p. 599 の式 (1.1)。番号も文面も、ノートの引用（統合ノート 549 行、`first_layers.tex` 128 行、`k53.tex` 141 行、`k125.tex` 508 行）と合う。総実体で $w=2$、共役差積の類が自明のとき、$s=2z$ と置くとノートの $R=4\sum g_d(N(\mathfrak a)^2/D)$ になる。正規化は合っている。
   - **相違（帰属）：ノートが「核を取り替えた変形」「Friedman の恒等式を一般化した族」と呼んでいる恒等式（統合ノートの命題 `prop:family`、`k53.tex` と `k125.tex` の同じ命題）は、同じ論文の Theorem 2.1（p. 602）の特別な場合である。** Theorem 2.1 は $P(s)=-P(1-s)$ を満たす有理関数 $P$ について恒等式を述べており、$P(s)=(2s-1)\psi(s)$ と置けばノートの命題になる。該当するノートの行は §4.1 の最後に挙げた。
5. **残りの 3 本（Ichimura–Nakajima 2010、Fukuda–Komatsu III 2011、Coates 2012）は入手できなかった（§4.2）。** 照合はしていない。
6. **Dropbox のフォルダ「Weberの類数問題」には何も置けなかった。** Friedman の PDF を置こうとしたが、Dropbox の接続がこのセッションからのファイルの送信を受け付けなかった（§4.3）。PDF はリポジトリに入れていない。
7. ノート（`paper/*.tex`）は変えていない。

## 2. MathSciNet と出版社のサイト

### 2.1 利用者の Mac への接続

クラウドのセッションから利用者の計算機のフォルダを使う仕組み（Remote Control）の一覧を 1 回取得した。結果：

- 使えるフォルダ：0 個。
- 使えないフォルダとして表示されたもの：計算機 `MacBook-Air-88` のフォルダ `claude_vpn`（理由の区分 `not_available`）、ほかに `~/Library` の中にあるフォルダ 2 個（理由の区分 `in_the_library_folder`）。

`claude_vpn` についての説明の原文：

> This folder is in the user's Remote Control list, but that computer does not offer it to cloud sessions. The usual causes: it is inside a hidden directory directly under the home directory or ~/Library, the Claude app on that computer needs updating (on Windows, to a version that serves folders there), or cloud sessions are not allowed to run commands on that computer.

この説明は「よくある原因」を挙げているだけで、今回の原因がどれかは分かっていない。使えないと表示されたフォルダには接続を依頼できないので、依頼はしていない。

### 2.2 クラウドの機械からの接続

最初は、このセッションの通信の中継（proxy）が 5 個のホストへの接続を全部断った（`CONNECT tunnel failed, response 403`）。そのあと利用者が、環境の許可するホストに `gdz.sub.uni-goettingen.de`、`mathscinet.ams.org`、`link.springer.com`、`www.worldscientific.com` を加えた。以下は許可のあとの結果である。

| サイト | 開いた URL | 表示された内容 |
|---|---|---|
| MathSciNet | `https://mathscinet.ams.org/mathscinet/` | `…/mathscinet/publications-search` に移り、検索のページの枠（「MathSciNet Publications Search」、Publications、Authors、Journals、Series、Search MSC、「No search history」）が表示された。同じホストの `…/mathscinet//myaccess` の応答は「None」、`…/mathscinet/api/ams/is-logged-in` の応答は「false」 |
| MathSciNet | `https://mathscinet.ams.org/mathscinet/publications-search?query=mr%3A3304606&…`（MR3304606 を 1 件だけ引く検索） | HTTP 302 で `https://connect.liblynx.com/wayf/…`（所属機関を選ぶ認証の画面のホスト）へ回された。このホストは許可されておらず、画面は表示されていない。検索の結果は 1 件も表示されていない |
| Springer | `https://link.springer.com/article/10.1007/s12188-010-0036-x` | HTTP 303 で `https://idp.springer.com/authorize?…` へ回された。このホストは許可されておらず、論文のページは表示されていない |
| World Scientific | `https://www.worldscientific.com/doi/abs/10.1142/S1793042111004782` | HTTP 403、Cloudflare の確認の画面（「Just a moment...」「Enable JavaScript and cookies to continue」）。論文のページは表示されていない |
| GDZ | `https://gdz.sub.uni-goettingen.de/dms/resolveppn/?PPN=GDZPPN002107007` | 開けた（§4.1） |

MathSciNet は検索を認証の画面へ回したので、依頼の指示（入れなければ止める）に従って、ここで止めた。認証の画面のホスト、Springer の認証のホストの許可は依頼していない。Cloudflare の確認を通す方法、認証を回避する方法は試していない。

2 個の DOI は zbMATH の記録で確かめた：Ichimura–Nakajima は `10.1007/s12188-010-0036-x`（Zbl 1222.11126 のページのリンク）、Fukuda–Komatsu III は `10.1142/S1793042111004782`（Zbl 1226.11119 のページのリンク）。最初に接続だけを試した `https://link.springer.com/article/10.1007/BF01393839` と `https://bookstore.ams.org/amsip-51` は、目的の文献のページであることを確かめていない（どちらも中継が断り、ページは開いていない）。

## 3. arXiv で見たこと（Grantham–Smith の後続の原稿）

取得はすべて 2026-12-23（UTC）。arXiv の検索は題名、著者、要旨などの書誌事項が対象で、本文は対象でない。

| 取得した URL | 件数 | 該当 |
|---|---|---|
| `https://arxiv.org/abs/2612.04342` | — | 版は v1 だけ（Wed, 2 Dec 2026 18:56:30 UTC、12 KB）。改訂はない |
| `https://arxiv.org/search/?query=Grantham%2C+Jon&searchtype=author`（新しい順、50 件表示） | 22 | 類数についての原稿は 2612.04342 だけ。それより新しい原稿はない（次に新しいのは 2611.33446、擬素数について） |
| `https://arxiv.org/search/?query=%22Smith%2C+Michael+J%22&searchtype=author`（同上） | 33 | 先頭の 8 件の題名を見た。類数についての原稿は 2612.04342 だけで、それが最も新しい。ほかの 7 件は天文学と機械学習（同名の別人を含むと考えられる） |
| `https://arxiv.org/search/?query=%22real+cyclotomic%22+%22class+number%22&searchtype=all` | 7 | 2026 年のものは 2609.15190（$p$-rationality の算法）だけ。12 個の体の類数を扱う題名はない |
| `https://arxiv.org/search/?query=%22Weber%27s+class+number+problem%22&searchtype=all` | 5 | 2211.15201、2210.06182、2010.06399、2009.05278、1405.1094。どれも既知の文献 |
| `https://arxiv.org/search/?query=%22class+numbers%22+%22cyclotomic+fields%22+Friedman&searchtype=all` | 0 | — |
| `https://arxiv.org/list/math.NT/2026-12?skip=0&show=2000` | 755 | 題名を正規表現 `class.?number\|class.?group\|cyclotomic\|Weber\|regulator\|Iwasawa` で絞って 20 件。円分体の類数の決定を扱うのは 2612.04342 だけ |

結論：Grantham–Smith が Section 4 で予告した原稿（次数 128 未満の最大実円分体の類数）は、この日の arXiv には出ていない。12 月の math.NT の一覧の件数（755）は、同じ日の `docs/literature_search_2026-12-24.md` の §3.2 の件数と同じで、その記録のあとに加わった原稿はない。

この節は題名だけによる。要旨と本文を開いたのは 2612.04342 の abs ページだけである。

## 4. 原典の照合

### 4.1 Friedman, Invent. Math. 98 (1989), 599–622：入手して読んだ

**入手。** EuDML の記録 `https://eudml.org/doc/143745`（著者 Eduardo Friedman、Inventiones mathematicae、第 98 巻第 3 号、599–622）の「Access to full text」の先が GDZ（Göttinger Digitalisierungszentrum）の `PPN356556735_0098`（Inventiones Mathematicae の第 98 巻）で、その目次の `LOG_0035` が「Analytic formulas for the regulator of a number field.」（著者 Friedman, Eduardo、1989、Springer）。PDF は `https://gdz.sub.uni-goettingen.de/download/pdf/PPN356556735_0098/LOG_0035.pdf`（25 ページ：GDZ の表紙 1 ページと論文の 24 ページ。1,952,322 バイト、SHA-256 `69677576e51694181139fba5ee1026715a7fb3f2d00e8ed24f63003f8aa8e963`）。購読は要らなかった。

**読んだ範囲。** PDF は走査した画像で、文字の情報がない。p. 599〜603（論文の最初の 5 ページ）を画像にして目で読んだ。下の引用はその書き写しである。p. 604 以降は読んでいない。

**Theorem A（p. 599、§1 Introduction）。** 直前の文は「Let $k$ be a number field of degree $n$, discriminant $D$, regulator $R$, containing $w$ roots of unity and having $r_1$ real and $r_2$ complex places.」。

> **Theorem A.**
> $$\frac{2^{r_1}R}{w}=\sum_{\mathfrak a}\frac{1}{2\pi i}\int_{2-i\infty}^{2+i\infty}\Bigl(\frac{\sqrt{|D|}}{2^{r_2}\pi^{n/2}\mathrm{N}\mathfrak a}\Bigr)^{s}\,\Gamma(s/2)^{r_1}\Gamma(s)^{r_2}(2s-1)\,ds. \tag{1.1}$$
> Here $\mathfrak a$ runs over all principal integral ideals of $k$, $\mathrm{N}\mathfrak a=\mathrm{Norm}_{k/\mathbb{Q}}(\mathfrak a)$ and the ideal class of the different of $k$ is assumed to be trivial. If it is non-trivial, we must include in the sum all integral ideals $\mathfrak a$ belonging either to the principal class or to the class of the different and we must multiply the left-hand side by 2. Moreover, if $\mathrm{N}\mathfrak a\gg\sqrt{|D|}$, then the term corresponding to $\mathfrak a$ in (1.1) is positive and decreases like $\exp(-n\pi(\mathrm{N}\mathfrak a/\sqrt{|D|})^{2/n})\cdot(\mathrm{N}\mathfrak a/\sqrt{|D|})^{(3-r_1-r_2)/n}$.

**ノートの正規化との照合。** 総実体（$r_1=n$、$r_2=0$）で $w=2$、共役差積の類が自明とする。(1.1) の左辺は $2^{n-1}R$。右辺で $s=2z$ と置くと、$ds=2\,dz$、$\bigl(\sqrt{D}/(\pi^{n/2}\mathrm{N}\mathfrak a)\bigr)^{2z}=(\pi^n\,\mathrm{N}\mathfrak a^2/D)^{-z}$、$2s-1=4z-1$、積分路は $\operatorname{Re}z=1$ になる。したがって各項は $2\cdot2^n\,g_n(\mathrm{N}\mathfrak a^2/D)$（$g_n$ はノートの定義、$c=1$）で、$R=4\sum_{\mathfrak a}g_n(\mathrm{N}\mathfrak a^2/D)$。これは統合ノートの命題 `prop:family` の $\psi=1$ の場合（533–546 行）、`first_layers.tex` の命題 `prop:friedman`（111–125 行）と同じ式である。判定：**一致**。

- 統合ノート 549 行「For $\psi = 1$, this is the identity of Friedman \cite[Theorem A]{Fr89} in the form used in \cite[Section 3.1]{GS26}.」：番号（Theorem A）も内容も原典と合う。
- 統合ノート 88 行「an identity of Friedman \cite{Fr89} expresses the regulator as a sum over the principal ideals」：Theorem A は、共役差積の類が自明という仮定のもとで、単項イデアルの上の和として述べられている。原典と合う（`docs/literature_originals_2026-12-24.md` の §3 の 6 は「共役差積が単項のときの形」と書いていたが、原典の Theorem A の主文がその形である）。
- `first_layers.tex` 128–130 行「This is the special case of \cite[Theorem A]{Fr89} for totally real fields with principal different … In the general formula there are two sums, one over the principal ideals and one over the ideals in the class of the different. If the different is principal, then the two sums coincide.」：内容は合う。ただし原典の言い方は「2 個の和」ではなく、「共役差積の類が自明でなければ、単項類か共役差積の類に属するすべての整イデアルを和に含め、左辺に 2 を掛ける」。「2 個の和」は Grantham–Smith の言い方である。
- ノートは積分路を「$c>0$ は任意」とする。原典の (1.1) は $\operatorname{Re}s=2$（$z$ では $\operatorname{Re}z=1$）。被積分関数は $\operatorname{Re}z>0$ に極がないので矛盾しない。

**式 (1.2)（p. 600）。**

> $$G(x)=\frac{1}{2\pi i}\int_{2-i\infty}^{2+i\infty}x^{-s}\,\Gamma(s/2)^{r_1}\Gamma(s)^{r_2}(2s-1)\,ds, \tag{1.2}$$
> appearing in (1.1) with $x=\mathrm{N}\mathfrak a\,\pi^{n/2}2^{r_2}/\sqrt{|D|}$, …

同じページに、Theorem A の証明の要約がある：「formula (1.1) is proved by shifting the contour of integration to the line $\operatorname{Re}s=\frac12$, thereby picking up $\frac{2^{r_1}R}{w}$ as the residue at 1, and observing that the integral now vanishes because the integrand is odd over the new contour.」

**Theorem 2.1（p. 602、§2 Regulator formulas）。** 直前の定義：「$\mathrm{Cl}(k)$ is the (wide) ideal class group of $k$, $\partial_k$ is the ideal class of the different of $k$. … The conjugate class $\mathfrak A'$ of $\mathfrak A$ is $\mathfrak A'=\partial_k\mathfrak A^{-1}$. If $\mathcal T\subseteq\mathrm{Cl}(k)$ then $\mathcal T'=\{\mathfrak B\in\mathrm{Cl}(k)\mid\mathfrak B'\in\mathcal T\}$」、$\zeta_{\mathcal T}(s)=\sum_{\mathfrak A\in\mathcal T}\sum_{\mathfrak a\in\mathfrak A}(\mathrm{N}_{k/\mathbb{Q}}(\mathfrak a))^{-s}$、$\xi_{\mathcal T}(s)=\bigl(\sqrt{|D_k|}/(2^{r_2}\pi^{n/2})\bigr)^{s}\Gamma(s/2)^{r_1}\Gamma(s)^{r_2}\zeta_{\mathcal T}(s)$。

> **Theorem 2.1.** Let $P(s)$ be a rational function that satisfies the identity $P(s)=-P(1-s)$ and has no poles in $1/2\le\operatorname{Re}s\le\delta$ for some $\delta>1$. Assume $\mathcal T\subseteq\mathrm{Cl}(k)$ satisfies $\zeta_{\mathcal T}=\zeta_{\mathcal T'}$. Then
> $$\frac{P(1)\,2^{r_1}R\,|\mathcal T|}{w}=\frac{1}{2\pi i}\int_{\delta-i\infty}^{\delta+i\infty}P(s)\,\xi_{\mathcal T}(s)\,ds. \tag{2.1}$$

証明の中の文：「The functional equation $\xi_{\mathcal T}(s)=\xi_{\mathcal T'}(1-s)$ [Sie] (see also [La], p. 254, although there the definition of the conjugate class is incorrect)」。

> *Remarks.* i) Formula (2.1) can be rewritten as an infinite series like (1.1) with $2s-1$ replaced by $P(s)$.
> ii) Theorem A in §1 follows from Theorem 2.1 on letting $\delta=2$, $P(s)=2s-1$, $\mathcal T=$ principal class if $\partial$ is trivial, $\mathcal T=$ principal class $\cup\ \partial$ in general.

Remark iii)（p. 602–603）は、$P$ が有理関数でなくてもよい場合と、$P(s)=-P(1-s)$ や $\zeta_{\mathcal T}=\zeta_{\mathcal T'}$ を仮定しない形 (2.1′) を述べ、「The above formula, with a clever and complicated choice of $P(s)$, is the basis of Zimmert's method [Zi], although he does not write this down explicitly.」と続く。p. 603 の式 (2.6) は (1.1) を Meijer の $G$ 関数で書き直したもの。

**相違（帰属）。** ノートの命題 `prop:family` は、$\psi$ を $s-1/2$ の偶多項式（実係数）として
$$\psi(1)\,R(L)=4\sum_{\mathfrak a}g_d^{\psi}\bigl(N(\mathfrak a)^2/D_L\bigr)$$
を述べる。Theorem 2.1 で $P(s)=(2s-1)\psi(s)$、$\mathcal T=\{$単項類$\}$ と置く。$P$ は多項式なので極がなく、$\psi$ が $s-1/2$ について偶なので $P(1-s)=-P(s)$、$P(1)=\psi(1)$。共役差積の類が自明なら $\mathcal T'=\mathcal T$ で、$\zeta_{\mathcal T}=\zeta_{\mathcal T'}$。総実体で $w=2$ のとき、(2.1) の左辺は $\psi(1)2^{n-1}R$。右辺を項ごとに積分して $s=2z$ と置くと、上の Theorem A の計算と同じく各項が $2\cdot2^n g_n^{\psi}$ になる（項ごとの積分は Remark i) が述べている）。したがって **命題 `prop:family` は [Fr89, Theorem 2.1] の特別な場合で、式も一致する**。ノートの証明（積分路を移して $s=1$ と $s=0$ の留数を使う）は、Remark iii) の (2.1′) の導き方と同じ型である。

原典と合わないノートの記述（どれも、この恒等式をノートの側の変形または一般化として書いている）：

- `paper/class_number_one.tex` 89 行「we use a variant of the identity with a modified kernel (\cref{prop:family})」、531 行の小節の題「An identity of Friedman with a modified kernel」、549 行（$\psi=1$ の場合だけを [Fr89, Theorem A] に帰し、一般の $\psi$ の典拠を挙げていない）。
- `paper/k53.tex` 29 行「a variant of an identity of Friedman, with a modified kernel」、59 行「a one-parameter family of identities of the same kind (\cref{prop:family})」、93 行の節の題「A family of identities」、141 行。
- `paper/k125.tex` 30 行「a family of identities that generalizes an identity of Friedman」、61 行「the family of identities of \cite[Section 3]{k53}, which contains the identity of Friedman」、462 行、508 行、756 行「with the family of identities of \cite{k53}」。
- 日本語版の対応する行：`paper/k53_ja.tex` 53 行、165 行、`paper/k125_ja.tex` 61 行、91 行、544 行、795 行。

原典に合う書き方の例（ノートは変えていない）：「\cref{prop:family} is the special case $P(s)=(2s-1)\psi(s)$ of \cite[Theorem 2.1]{Fr89}, for a totally real field whose different is principal; for $\psi=1$, it is \cite[Theorem A]{Fr89}.」。ノートの側に残るのは、$\psi$ の選び方と、それを使った上界の計算である。

**一致した点（参考）。** 関数等式の相手の類は、原典では $\mathfrak A'=\partial_k\mathfrak A^{-1}$（p. 602）。統合ノート 553 行、`k53.tex` 120 行、`k125.tex` 487 行の「the class of $\mathfrak d\mathfrak a^{-1}$」と合う。

### 4.2 入手できなかった 3 本

| 文献 | このセッションで開いたもの | 結果 |
|---|---|---|
| H. Ichimura, S. Nakajima, Abh. Math. Semin. Univ. Hambg. 80 (2010), 175–182 | zbMATH Zbl 1222.11126 のページ（DOI を見ただけ）。Springer のページは認証のホストへ回されて開けず（§2.2） | **未入手** |
| T. Fukuda, K. Komatsu, Int. J. Number Theory 7 (2011), 1627–1635 | zbMATH Zbl 1226.11119 のページ（DOI を見ただけ）。World Scientific のページは Cloudflare の確認の画面で開けず（§2.2） | **未入手** |
| J. Coates, AMS/IP Stud. Adv. Math. 51 (2012), 43–50 | zbMATH Zbl 1268.11088 のページ（出版社へのリンクはなかった） | **未入手** |

この 3 本については、定理の番号、文面、ページの引用はここにはない。ノートとの相違の有無は判定できない。照合のときに見るノートの箇所は、統合ノートの 801 行（Ichimura–Nakajima）、42 行と 48 行（Coates）、`paper/k49_k81.tex` と `paper/k125.tex`（Fukuda–Komatsu III。統合ノートは引いていない）。ほかのノートの箇所は `docs/literature_originals_2026-12-24.md` の §1 の表にある。

### 4.3 Dropbox

Dropbox のフォルダ「Weberの類数問題」（Dropbox の直下、`/Weberの類数問題`）の一覧を 1 回取得した（ファイル 25 個）。4 本のどれも入っていなかった。ファイル名の形は `Miller2015JNT.pdf`、`Horie2007Tohoku.pdf`、`FukudaKomatsu2009ExpMath.pdf` のように、著者、年、誌名の略を続けたもの。

Friedman の PDF を `/Weberの類数問題/Friedman1989Invent.pdf` として置こうとした（Dropbox の接続の `put_file`、1 回）。接続は「この呼び出しではファイルの送受信ができない」という趣旨の応答で断った。**PDF は Dropbox に入っていない。** 上の GDZ の URL から同じ PDF が取れる（購読は要らない）。残りの 3 本の名前の案：`IchimuraNakajima2010AbhHamburg.pdf`、`FukudaKomatsu2011IJNT.pdf`、`Coates2012ICCM.pdf`。

## 5. 届かなかったもの、していないこと

- MathSciNet：全部（被引用の一覧、検索、著者、MSC 11R29 かつ 11R18 の 2020〜2026 年、Grantham–Smith の後続の原稿）。
- Ichimura–Nakajima、Fukuda–Komatsu III、Coates の原典の入手と照合。
- 4 本の PDF の Dropbox への保存。
- Friedman の論文の p. 604 以降。
- 利用者が許可した 4 個のホストのうち、役に立ったのは `gdz.sub.uni-goettingen.de` だけである。`mathscinet.ams.org`、`link.springer.com`、`www.worldscientific.com` は、クラウドの機械からは購読者として扱われないので、許可を外しても、このセッションでできたことは変わらない。

## 6. 次に行う人へ

残りを終えるには、VPN につないだ Mac の上で直接動くセッション（Claude のデスクトップのアプリか、端末の `claude`）で `docs/mathscinet_request_2026-12-24.md` を実行する必要がある。クラウドのセッションから Mac のフォルダ `claude_vpn` を使う方法は、§2.1 のとおり今は使えず、原因は特定できていない（Mac の Claude のデスクトップのアプリの Settings → Claude Code → Remote Control がその設定の場所だが、そこで直るとは限らない）。

結果は、この文書に追記するか、`docs/literature.md` に追記する。
