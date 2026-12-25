# 独立監査（第 3 回）：統合ノート `paper/class_number_one.tex`（読みやすさの改訂の第 1 弾と GRH の 2 文）

監査者：ノート、プログラム、変更のどれも書いていない別のエージェント（Claude）、2026-12-25。
対象：commit **b6c092c**（2026-12-25）の `paper/class_number_one.tex`（英語版、915 行、正）、`paper/class_number_one_ja.tex`（日本語版、955 行）、`paper/class_number_one.bib`、2 個の PDF。別のセッションが `paper/` を編集中なので、`audit/class_number_one_v3/frozen/` の写し（`git show b6c092c:…` と一致することを確かめた）を読んだ。行番号はこの写しのもの。
比較の基準：第 2 回の監査（`docs/audit_class_number_one_v2.md`）が見た commit **a764126**。その間の commit は a4c5e28、a5cf3b4、a81630a、cc8133e、3969249、471e838、d3450dd、20980fb、d6651c5、6dd6809、5d7bd51、b6c092c。
監査側が書いたのはこの報告と `audit/class_number_one_v3/`（スクリプトと出力、一覧は同じフォルダの `README.md`）だけ。`paper/`、`CLAUDE.md`、既存の監査、証明書は変えていない。git の操作（add、commit、checkout など）と Actions の起動はしていない。

分類：**(A)** 主張か証明の段を壊す誤り、**(B)** 直す必要があるが定理は残る誤りや欠落、**(C)** 小さな点。

## 0. 結論

**(A) 0 件、(B) 1 件、(C) 12 件。**

- **定理 1.1 と系 1.2 は、b6c092c でも本文の命題と補題から従う。** a764126 からの変更のうち数学にかかわるものは、補題 `lem:units` の仮定 $\ell^{p-1}\equiv1 \pmod N$ を外したこと（証明は 1 行ずつ追い、すべての奇素数 $\ell\ne p$ で正しいことを確かめた。§2.1）、系 `cor:main` の証明の短縮（表 `tab:known` の一覧で正しい。§2.2）、命題 `prop:ell` の証明の場合分けの移動と追加（正しい。§2.3）、記号の付け替え（意味の変わる付け替えはない。§1.2）。外した仮定は計算にも影響しない：判定した $\ell$ は、$n=1$ の 7 個の体では仮定を自動的にみたし、$m=5^3$ では位数が $\{1,2,4\}$ に入るので $\ell^4\equiv1 \pmod{125}$ をみたす。
- **数、表、別行立ての式は、意図した変更のほかは変わっていない。** 自前のスクリプトで、桁区切りの `\,` を取り除いて比べた（§1.1）。5 個の旧来の表の行はすべて同じで、第 2 回の監査の数値の照合は今の版にもそのまま当てはまる。
- **(B) は 1 件**：第 8 節「The literature」を短くしたとき、確認の範囲の限定（zbMATH は 2014 年以降の出版物、MathSciNet は 12 件を返さなかった）が消え、本文が実際より広い範囲を確かめたと読める。第 2 回の監査の B3 への対応が失われた（§3、B1）。
- **英語版と日本語版の内容は一致する。** ラベル 51/51、引用 50/50（省略可能な引数とも）、cref 107/107、eqref 5/5、環境 83/83、桁区切り 136/136 が一致し、別行立ての式の差は文末の句読点と、補題 `lem:split` の式の「for every $k$ …」の部分（日本語では本文に出す）だけで、a764126 からある構造の差。変更された箇所（序、各節の冒頭、命題 `prop:ell` の証明、第 8 節）を読み比べ、内容の違いは C8 の 1 か所（推量の有無）だけ。
- **文献表**：新しい項目 `AxiomMath2026ERH-Hexagon` は、ほかのプレプリントの項目と同じ形（`@unpublished`、`NOTE = {preprint. …}`、年、月）。題名、著者の欄、番号、日付は hexagonmath.org のページと一致（§4）。引用される鍵はすべて `.bib` にあり、使われない項目もない。

## 1. 変更の機械的な比較

### 1.1 数学の内容（英語版 a764126 と b6c092c）

`audit/class_number_one_v3/scripts/math_compare.py`（出力 `out_math_compare_en.txt`）。ラベルつきの環境（定理、命題、補題、系、定義、注意）33 個、証明 24 個、別行立ての式、表の行、行内の数式、数を、空白を正規化し、数字の間の `\,` を取り除いて比べた。差の全部と判定：

| 箇所 | 差 | 記録 | 判定 |
|---|---|---|---|
| `lem:units` | 仮定 $\ell^{p-1}\equiv1 \pmod N$ を削除。補題の後の「$n=1$ なら…」の文を削除。証明の最初の文を「仮定をみたす $\ell$ については [U2, Lemma 2.2] と $h(k_{p^{n-1}})=1$、同じ証明がすべての $\ell$ に適用できる」に | v1_changes「C1」 | 意図どおり、正しい（§2.1） |
| `prop:masley` とその証明、`cor:rank` の証明 | $E/F\to L/F$、$L\to L'$、$B\to W$、$\gamma\to\delta$ | 「C11（記号）」 | 意図どおり。$L$ は命題 `prop:miller`、`prop:family` でも数体を表すが、別の命題の中なので衝突しない |
| `prop:range` とその証明、`prop:one` の証明 | $A<X\to Q_0<Q_1$ | 同上 | 意図どおり |
| `prop:span`、`lem:pivot`、`lem:det` とその証明、`prop:joint` の証明 | $\Lambda,\Lambda'\to\mathcal L,\mathcal L'$ | 「利用者の指摘による変更」 | 意図どおり。$\Lambda$ は残っていない |
| `prop:family` の証明 | $\zeta_C,\Lambda_C,C,C'$ をやめ $\xi,\xi_{\mathfrak d}$。$\phi\to P$ | 同上、「C11」 | 意図どおり、正しい（§2.4） |
| `prop:lower`、`rem:shape`、`rem:neg`、式 $G^\psi_{\mathcal M}$ | 略記 $g$ をやめて $g_N^\psi$ | 「C11」 | 意図どおり。$g$ は今は生成元（182 行）だけ |
| `lem:index` とその証明、`lem:units` の証明 | $C\to C_K$ | 同上 | 意図どおり |
| `prop:ell`、その証明、第 7 節の証明 | $B\to B_m$ | 同上 | 意図どおり。$B$ は命題 `prop:miller` の量だけ |
| `rem:det` | residues → values modulo $l$ | 「C11（語）」 | 意図どおり |
| `rem:psi` | the kernel $\psi=1$ → the choice $\psi=1$ | 同上 | 意図どおり |
| `rem:shape` | 「上界は最初は Theorem A.1 で少し大きい値で得た…」の文を削除 | 第 1 弾の 4 | 意図どおり。この文を参照していた命題 `prop:ell` の証明は、数を直接書く形に変わった（§2.3） |
| `prop:one` の証明 | the data → the certificate(s)、small height → small coefficients | 第 1 弾の 1、「C11」 | 意図どおり |
| `prop:joint` の証明、`prop:boundfriedman` の証明 | $m\le47$、$31\le m\le47$ → $\{31,37,41,43,47\}$。「For the first layers」→「For $m\ne5^3$」 | 第 1 弾の 1、v2 の C4 | 意図どおり。集合の書き方は正確（前の書き方は 23、29 を含んで読めた） |
| `prop:ell` の証明 | §2.3 | v2 の C14、第 1 弾の 4 | 意図どおり、正しい |
| `cor:main` の証明 | 1 文に | 「22 ページ → 21 ページ」 | 意図どおり、正しい（§2.2） |
| `prop:iwasawa` の証明 | 引用の鍵 `Iwasawa1956AbhHamburg` → `Iwasawa1956c` | a4c5e28 | 鍵だけの変更。`.bib` の項目の中身は同じ |
| 別行立ての式 | 既知の $p^n$ の一覧（16 個）が表 `tab:known` に移った。ほかは $g\to g_N^\psi$ の 2 個だけ | 第 1 弾の 2 | 意図どおり |
| 表の行 | 表 `tab:joint` の見出し「support」→「$a_i\ne0$」、表 `tab:known` の 9 行が増えた。**ほかの表（`tab:summary`、`tab:joint` の本体、`tab:miller`、`tab:friedman`、`tab:ell`）の行は全部同じ** | | 意図どおり |
| 数 | 減ったのは文献の件数（26、108、13、103、55、359、2014）と、削除した文の 125。増えたのは表 `tab:known`、集合の要素、表 `tab:joint` の説明の 1000849、6835883、3187489、命題 `prop:ell` の証明の 52、13 など、81、512 | | 意図どおり |

表 `tab:joint` の説明の 3 個の数は自分で計算し直した：$m=31$ は $10^6$ 未満の完全分解する素数がちょうど 2498 個（$=|T|$）で、$10^6$ 以上で最小のものが 1000849。$m=53$ は `k53-data` の $T$（126761 個、全部完全分解する素数）に属さない最小の完全分解する素数が 6835883。$m=59$ は `k59-data` の `k59cert/dense/primes.txt`（58566 個、全部完全分解する素数、$10^6$ 未満の 1317 個を全部含む）に属さない最小のものが 3187489（`out_check_numbers.txt`、`out_check_k53_T.txt`）。

桁区切り：英語版、日本語版とも `\,` は 136 個、区切った数は 97 個で、どれも 3 桁ごと（`out_check_thinspace.txt`）。区切っていない 5 桁以上の整数はない。

### 1.2 記号の付け替えの後

- 古い形の残り：$\Lambda$、$E/F$、略記の $g$、$\zeta_C$、$\phi(s)$ はない。$\phi$ は命題 `prop:span` の証明の準同型だけ、$C$ は補題 `lem:det` の証明の行列だけ、$X$ は補題 `lem:units` の多項式の変数だけ、$A$ は環（と $A_1,A_2$、$A^T$）だけ。
- 1 つの議論の中で 2 つの意味をもつ記号は見つからなかった。$P$（命題 `prop:family` の証明の $P(s)$）と $P_i$（補題 `lem:units` の証明の既約因子）、$\mathcal P$ は別の節。$R$（補題 `lem:units` の素数）と $R(K)$ は a764126 からあり、記録で残すとしたもの。
- 定義の前の使用：$B_m$ は命題 `prop:ell` で定義され、それより前には出ない。$\xi_{\mathfrak d}$ は使う文の中で定義される。365 行「a ring $A$」は 369 行の定義より前だが、不定冠詞で導入して直後に定義しているので問題にしない。「settled」は C2。

## 2. 数学（読んで確かめたこと）

### 2.1 補題 `lem:units`（仮定を外した形）

証明（755〜769 行）を 1 行ずつ追った。$\ell$ は奇素数で $\ell\ne p$ とする。

1. $\vartheta\colon E\to\mathbb Z/\ell$ は準同型で $\pm E^\ell$ で消える（$\ell$ が奇数なので $-1$ も消える）。$R\equiv1 \pmod M$ なので $\mathfrak r$ の剰余体は $\mathbb F_R$ で、$\beta$ は $R\equiv1 \pmod\ell$ から存在する。
2. $\ell\nmid N$ なので $X^N-1$ は $\mathbb F_\ell$ 上で重根をもたず、$\mathbb Z_\ell[X]/(X^N-1)$ は Hensel の補題で持ち上げた因子ごとの不分岐な離散付値環の積で、極大イデアルは $\ell$ で生成される。ここで使うのは $\ell\ne p$ だけ。
3. $V=(E/\{\pm1\})\otimes\mathbb Z_\ell$ は有限生成で捩れがなく、$E\otimes\mathbb Q\cong\mathbb Q[G]/(\sum_\gamma\gamma)$ なので、離散付値環の積 $\mathbb Z_\ell[X]/(\sum_jX^j)$ の上の階数 1 の自由加群。これも $\ell\ne p$ だけで成り立つ。
4. $X^{p^{n-1}}-1$ の因子（$X-1$ を除く）の部分は、$G_1=\operatorname{Gal}(K/k_{p^{n-1}})$ の固定部分で、$p$ が $\mathbb Z_\ell$ の単数なので冪等元 $\frac1pN_{G_1}$ で取り出せる。$\eta$ の $k_{p^{n-1}}$ へのノルムは同じ形の単数なので、$C_K$ の像の部分は $k_{p^{n-1}}$ の対応する群の像。補題 `lem:index` を $K$ と $k_{p^{n-1}}$ に使うと、指数の $\ell$ 部分はそれぞれ $h(K)$、$h(k_{p^{n-1}})=1$ の $\ell$ 部分（$2$ の冪は $\ell$ が奇数なので効かない）。よって $\ell\mid h(K)$ なら、$\Phi_N$ のある因子 $P_i$ の成分で $\eta$ の成分は生成元でなく、$\ell$ 倍に入る。$h(k_{p^{n-1}})=1$ は、$n\ge2$（$m=5^3$）では命題 `prop:sub` から、$n=1$ では $k_1=\mathbb Q$ から（この場合の書き方は C7）。
5. $(X^N-1)/P_i$ の持ち上げは、$P_i$ 以外の因子の成分を $\ell$ 倍に写し、$P_i$ の成分では $\eta$ がすでに $\ell$ 倍に入る。$E/\{\pm1\}$ は自由アーベル群なので、$V$ で $\ell$ 倍に入ることは $\pm E^\ell$ に入ることと同じ。よって $\sum_ja_jd_{j+k}=0$（すべての $k$）。
6. これは $(\sum_ja_jX^j)(\sum_id_iX^{-i})\equiv0 \pmod{X^N-1}$ を意味し、$X^N-1$ が重根をもたないので $P_i\mid\sum_jd_jX^{N-j}$。$P_i$ の根 $\theta$ は 1 の原始 $N$ 乗根なので、$\theta^{-1}$ は $\sum_jd_jX^j$ と $\Phi_N$ の共通根。

仮定 $\ell^{p-1}\equiv1 \pmod N$ はどこにも使われていない。**すべての奇素数 $\ell\ne p$ について完全で正しい。** 最初の文「仮定をみたす $\ell$ については [U2, Lemma 2.2] と $h(k_{p^{n-1}})=1$」も確かめた：`paper/lindiv.tex`（b6c092c）の補題 `lem:U` は第 2 節の 2 番目の補題（番号 2.2）で、$p^s\,\|\,\ell^f-1$（$f$ は $\ell$ の $p$ を法とする位数）、$r=\min(n,s)$ とおいて、$\gcd(\sum_{j<p^r}d_jX^j,\Phi_{p^r})=1$ なら $\ell\nmid h_n/h_{n-1}$ を述べる。$\ell^{p-1}\equiv1 \pmod{p^n}$ は $s\ge n$、つまり $r=n$ と同値で、そのときの $\sigma=(\zeta\mapsto\zeta^{p+1})$ と $\eta_n$ はノートの $\tau$ と $\eta$ に等しい。よって $r=n$ の場合に $h_{n-1}=1$ を合わせたものがノートの補題になる。正しい。

補題の後の注意（771〜772 行）と補題 `lem:split` は変わっていない。

### 2.2 系 `cor:main` と表 `tab:known`

- 59 以下の素数冪は 25 個（2、3、4、5、7、8、9、11、13、16、17、19、23、25、27、29、31、32、37、41、43、47、49、53、59）。どれも表 `tab:known` の第 2 列（$2,\dots,2^6,2^7,3,3^2,3^3,5,5^2,7,11,13,17,19$）か定理 1.1 の一覧に入る。$2^6$ と $2^7$ は第 2 列、$3^4$ と $5^3$ は定理の一覧（`check_numbers.py`）。証明は正しい。
- 表の第 2 列は a764126 の無条件の一覧（16 個）に、[GS26, Theorem 1.1] の $2^7$ を足したものと一致。第 3 列は a764126 の GRH の一覧 $\{2^7,3^4,23,29,31\}$ と一致。説明の帰属（Weber、Cohn、Bauer、Masley、van der Linden、Miller と 7 個の引用、Grantham–Smith、GRH の側の 3 個の引用）は a764126 の本文と同じ文献、同じ番号。
- 序の「For $m\in\{23,29,31,3^4\}$, it was known under this hypothesis」と「Among the twelve fields …, only $k_{3^4}=\mathbb Q(e^{2\pi i/243})^+$ is the maximal real subfield of a cyclotomic field; its degree is $81$」（$\varphi(243)/2=81$）も表と一致。

### 2.3 命題 `prop:ell`、表 `tab:ell`

自前の計算（`check_numbers.py`、sympy の素数判定と位数、比較は有理数で厳密に）：

- 試した範囲は $B_m$ より大きい：$445.158>444.9206$、$10731.548>10656.72$、$67081.618>65647.61$、$67100.600>66467.43$、$146459.914>144939.68$。
- 表 `tab:ell` の $m\in\{31,37,41,43,47\}$ の個数は、$\ell^f$ がそれぞれの範囲より小さい奇素数 $\ell\nmid m$ の個数：$\ell\equiv1 \pmod m$ が 2、37、165、165、293、$f\ge2$ が 1（$5$、$f=3$）、1（$73$、$f=2$）、2（$3$、$f=8$ と $163$、$f=2$）、1（$257$）、1（$281$）。最大の $\ell$ は 373、10657、66749、66221、146359。全部一致。参考：$B_m$ で数えると $m=37,41,47$ では 1、2、4 個少ない（10657、65929 と 66749、145043 など）。「include all … with $\ell^f<B_m$」はこの意味で正しい。
- $m=53$：位数は 52 の約数 1、2、4、13、26、52。$\ell^{13}<B_{53}$ をみたす奇素数 $\ell\ne53$ は 3 と 5 だけで、どちらも位数 52。よって $f\ge13$ かつ $\ell^f<B_{53}$ の $\ell$ は存在しない（文の書き方は C4）。
- $m=59$：位数は 1、2、29、58。位数 29 の最小の素数は 3、$3^{29}=68630377364883>B_{59}$。
- $m=5^3$：位数は 100 の約数。$f\ge5$ かつ $\ell^f<B$ なら $\ell<B^{1/5}<100$ で、そのような奇素数 $\ell\ne5$ はない。
- 2 の位数（5、36、20、14、23、52、58、100）と「$m\notin\{31,43\}$ なら $2^f>B_m$」も確かめた（変更はない）。

説明の新しい文「For $m=53$, the range is larger than \cref{prop:ell} requires」は記録（$10^{11}$ まで判定）と合う。

### 2.4 命題 `prop:family` の証明（$\xi$ の形）

$\xi(s)=(\sqrt{D_L}\pi^{-d/2})^s\Gamma(s/2)^d\sum_{\mathfrak a}N(\mathfrak a)^{-s}$（$\mathfrak a$ は 0 でない単項イデアル）は a764126 の $\Lambda_C$ と同じ関数。関数等式 $\xi(s)=\xi_{\mathfrak d}(1-s)$ の $\xi_{\mathfrak d}$（$\mathfrak d$ の類のイデアルで同じように定義したもの）は、a764126 の $\Lambda_{C'}$（$C'$ は $\mathfrak d\mathfrak a^{-1}$ の類）と一致する：$C$ が単項類なら $C'$ は $\mathfrak d$ の類。共役差積が単項なので $\xi_{\mathfrak d}=\xi$。「extends to a meromorphic function」は前より正確。留数と積分の議論は第 2 回の監査が確かめた形と同じ（$\phi\to P$ だけ）。

## 3. 新しい記述、書き直した記述（序と第 8 節）

- **(a) 表 `tab:known` と系の証明**：§2.2。正しい。
- **(b)「for $m=31$, for example, the inequality of Miller would require split primes up to about $10^{11}$ or more」**：`docs/improvements.md` §5 の「$k_{31}$ は $10^{11}$ 以上が要る」（浮動小数の見積もり）と合う。仮定法で書いてあるので見積もりとして読める。日本語版は C8。前の文「For the other eight fields, the norms … are too large for this」は a764126 の「For $m\ge31$, …」と同じ主張の範囲（記録で数があるのは $m=31$ だけだが、主張は定性的なので指摘しない）。
- **(c) 計算機が確かめることの段落（149〜161 行）**：命題 `prop:one`、`prop:joint`（証明書から完全分解する素数の有限集合が解決済み）、`prop:boundmiller`、`prop:boundfriedman`（Arb による不等式）、`prop:ell`（8 個の体の $\ell$ の判定）の証明の書き方と合う。certificate（第 1 段の元の一覧）と verifier（それを検証するプログラム）はここが最初の使用で、ここで定義されている。第 8 節「Data」の書き方（$m\in\{29,3^4\}$ はリリースのファイル、$m\in\{53,59,5^3\}$ はデータのブランチから作る）とも矛盾しない。$\ell$ の判定のプログラムが体によって複数ある点は C11。
- **(d) 第 1 段の「By a theorem of Iwasawa, it suffices that these vectors generate a submodule whose index is a power of … $p$」**：命題 `prop:span` の主張（指数が有限で $p$ の冪）と同じで、$m=31$（指数は 31 を割る）で使われている。正しい。
- **(e) Related work**：
  - Riemann 予想の 2 文と [Axi26]：hexagonmath.org/2611.01389v1 を読んだ（2026-12-25）。題名「The Extended Riemann Hypothesis for Dedekind zeta functions of totally real fields」、著者の欄「Axiom Math」、番号 hexagon:2611.01389v1（版は 1 だけ）、投稿日 2026-11-29。`.bib` の項目（題名、著者、Hexagon 2611.01389v1、November 2026）と一致。ページには、3 個の既出の結果（平均 Colmez、Brumer–Stark、Cureton–Thorner の零点のない半平面）を証明なしに引くこと、Lean で形式化したことが書かれている。ノートの「were recently reported」はこの状況と矛盾しない。正しさは判断していない（依頼どおり）。
  - [Liu26]：arxiv.org/abs/2612.00545v2 の記録（取得した写しの日付は 2026-12-17）で、題名「On the Extended Riemann Hypothesis for Totally Real and CM Fields」、著者 Baiying Liu、v1 2026-12-02、v2 2026-12-04。`.bib`（v2、December 2026）と一致。
  - 「In this note, we obtain no further result under the generalized Riemann hypothesis」：利用者の指示どおりの内容。書き方は C9。
  - Chakkour の文「the software repository claims an unconditional proof; we found no paper that contains it」：`docs/literature_search_2026-12-24.md` と `CLAUDE.md` の記録（リポジトリだけで論文はない、最初の commit は 2026-11-18）と合う。リポジトリそのものは今回見ていない。
  - Grantham–Smith の 3 文：`docs/literature_originals_2026-12-24.md` に写された Section 4 の全文（「every such field with degree less than 128 or degree less than 512 with Galois group of exponent up to 32」、such field は最大実円分体）と合う。次数が最大実部分体のものであることが明示され、第 2 回の監査の B1 は解決している。「some such subfields of degree less than 512」は「指数 32 以下」を言い換えずにまとめたもので、狭くも広くもない。
- **(f) 第 8 節**：
  - 「Data」の最後の文の 4 個のノート（`k49_k81.tex`、`first_layers.tex`、`k53.tex`、`k125.tex`）は b6c092c の `paper/` にある。`k49_k81.tex` は $k_{23}$ も扱う（740〜744 行など）。`RESULT.md` の 3 個と `kernel2/out`、`k125/kernel2/out` もある。
  - 「The literature」：`docs/literature*.md` は 5 個のファイル（`literature.md`、`_mathscinet_2026-12.md`、`_mathscinet_chat_2026-12-24.md`、`_originals_2026-12-24.md`、`_search_2026-12-24.md`）があり、文が指す先は存在する。原典と照合した文献に [Mi14b]、Neukirch、Washington を加えたのは記録（v2 の C18）と合う。「We have not seen [Co12]」は記録と合う。**範囲の書き方は B1**。arXiv の一覧の期間は C10。
  - 「Status of the verification」：1 つ目の項目（$m\in\{53,59\}$ の $l$ を法とする値の大部分は計算し直していない）は `docs/audit_class_number_one_v2.md` §1.3、`docs/audit_k59.md` §8 と合う。3 つ目の項目は `CLAUDE.md` の記録と合う。2 つ目の項目は C5。「The first draft of December 23, 2026, and the version of December 24, 2026, were also audited」は `docs/audit_class_number_one.md`（8856cdf）と第 2 回（a764126）に合う。「No audit found an error that breaks a claim」は 12 個の体の監査（`docs/audit.md`、`audit_k23.md`、`audit_k29.md`、`audit_relations.md`、`audit_first_layers.md`、`audit_span_fast.md`、`audit_det_np.md`、`audit_kernel2_luf.md`、`audit_k59.md`、`audit_k125v.md`、`audit_k125b.md`）の結論と合う。この監査の後で更新が要る文は C6。

## 4. 削除した文

- 注意 `rem:shape` の「上界は最初は Theorem A.1 で少し大きい値で得た」：命題 `prop:ell` の証明が前はこの注意を参照していたが、今は 5 個の数を直接書き「which are slightly larger than $B_m$」としている。参照は残っていない。経緯は消えたが、証明に要るのは「判定した範囲が $B_m$ より大きい」ことだけで、それは書かれている（§2.3）。
- 「The amount of computation grows quickly with $m$」：ほかの文が依存していない。
- 文献の件数（26、108、13、103、55、359）：証明は依存しないが、範囲の限定が一緒に消えた（B1）。
- 「we do not use it」（Liu）：定理の直後の「The proof does not assume the generalized Riemann hypothesis」で足りる。
- 「This note combines four earlier notes」「The case $m=59$ is written here for the first time」：第 8 節に 1 文で移った。$m=59$ の詳しい記録は「Data」の `k59/RESULT.md` で指される。
- `cref` の参照先：英語版、日本語版とも、`\cref`、`\Cref`、`\eqref` の 107 + 5 個の参照先はすべて定義されたラベル（51 個、重複なし）。PDF の文字に「??」と「[?]」はない（`pdftotext` で確かめた。どちらも 21 ページ）。

## 5. 指摘

### 5.1 (A)

なし。

### 5.2 (B)

**B1. 第 8 節「The literature」の確認の範囲が、実際より広く書かれている（英語版 880 行、日本語版 920 行）。**
今の文は「zbMATH Open and MathSciNet: the publications that cite one of the main papers on this subject, among them …」。記録（`docs/literature_search_2026-12-24.md`、`docs/literature_mathscinet_chat_2026-12-24.md` §3.1、§6）では、zbMATH で見たのは 26 本の論文を引用する出版物のうち **2014 年以降**の 108 件だけで、MathSciNet では 13 本の被引用の一覧のうち **12 件をサイトが返さなかった**。a764126 の後の版（cc8133e の 843 行）にはこの 12 件の文があり（第 2 回の監査の B3 への対応）、zbMATH の項には「from 2014 on」があったが、20980fb で件数を外したときに両方が消えた。今の文では、引用する出版物を年の制限なく全部見たと読める。`CLAUDE.md` の「確認できた範囲を明記する」に関わる。最後の文「The files `docs/literature*.md` … list the searches」は詳細の在りかを示すが、本文の範囲の記述を正すものではない。証明には影響しない。
直し方：件数は出さずに限定だけを残す。例：「zbMATH Open: the publications from 2014 on that cite one of the main papers … . MathSciNet: the publications that cite one of these papers, except 12 that the site did not return.」日本語版も同じ。

### 5.3 (C)

- **C1（概要、27〜28 行）.** 最初の文で $k_{p^n}$ を定義し、次の文で $k_m$ を使うが、概要の中に $m=p^n$ がない。「We prove that $k_{p^n}$ has class number $1$ for $p^n\in\{\dots\}$」とするか、「for $m=p^n\in\{\dots\}$」とする。日本語版 59〜60 行も同じ。
- **C2（「settled」の定義の位置）.** 序の本文 144、151 行が「settled」を使うが、定義は表 `tab:summary` の説明（140 行）と第 2 節（212 行）にしかない。PDF では表 2 が 144 行の文より前に置かれるので読めるが、本文だけを読む人には未定義。第 1 段の説明（94 行の後）に「a split prime is settled if …」の 1 文を置く。日本語版も同じ。
- **C3（表 `tab:ell` の説明、811 行）.** (i) 「range」が 2 回、数学の用語（写像の値域）でない意味で使われている（利用者の語の規則）。「the intervals that were tested」「the tested interval is larger than …」などにする。(ii) 「For $m\in\{53,59,5^3\}$, the remarks give the ranges that were tested」：$m=59$、$5^3$ の備考が述べるのは $\ell\equiv1 \pmod m$ の範囲だけで、第 3 列（$f\ge2$）の範囲（$\ell^f<B_m$）は備考にも説明にもない（証明の「include all … with $\ell^f<B_m$」から分かる）。「for the third column, $\ell^f<B_m$」を足す。日本語版 850 行も同じ。
- **C4（命題 `prop:ell` の証明、819 行）.** 「if $f\ge13$ and $\ell^f<B_m$, then $\ell\in\{3,5\}$, and both of these prime numbers have order $52$」は正しいが、結論（そのような $\ell$ はない）を読者に推させる。「…order $52$, and $3^{52}>B_m$; hence there is no such $\ell$」とする。日本語版 858 行も同じ。
- **C5（第 8 節、898 行）.** 「For $m=59$, the audit reran the program … and did not recompute $G_{\mathcal M}^\psi$ with a program of its own」は `docs/audit_k59.md`（体の監査）については正しいが、統合ノートの第 1 回の監査（`docs/audit_class_number_one.md` §1.4、mpmath）と第 2 回の監査（§1.1 の 4、numpy）は $m=59$ を含む $G_{\mathcal M}^\psi$ を浮動小数で計算し直し、12 桁ほど一致している。安全な側の書き方（確認を少なく言う）だが、不正確。「the audit of the field」と特定するか、「the audits of this note compared $G_{\mathcal M}^\psi$ with floating point computations」を足す。日本語版 938 行も同じ。
- **C6（第 8 節、901〜903 行）.** この監査の後では、「The files `docs/audit_class_number_one*.md` are the reports of these two audits」は 3 個のファイルを指すことになり、「The changes made after the second audit were not audited」も正しくなくなる。この監査への対応のときに 3 回目の監査（対象 b6c092c）を書き加える。
- **C7（補題 `lem:units` の証明、762〜764 行、a764126 からある）.** 「by \cref{lem:index} for $K$ and for $k_{p^{n-1}}$」と「\cref{lem:index} … hold for every field $k_{p^j}$ with $j\ge1$」は、$n=1$（8 個の体のうち $m=31,\dots,59$ の 7 個）では $k_{p^0}=\mathbb Q$ を指し、補題の範囲の外。この場合は $V$ に $X^{p^{n-1}}-1=X-1$ の因子の部分がないので、議論は自明に通る。仮定を外して「すべての $\ell$」と言うようになったので、「If $n=1$, there are no such factors」の 1 句を足すとよい。日本語版 800〜802 行も同じ。
- **C8（日本語版 175 行）.** 英語版「the inequality of Miller would require split primes up to about $10^{11}$ or more」（仮定法、記録では浮動小数の見積もり）を「Millerの不等式は約$10^{11}$以上までの完全分解する素数を必要とする」と断定で訳している。「必要とすることになる（見積もり）」などにする。英語版と日本語版の内容の違いはこの 1 か所だけ。
- **C9（107 行、165 行）.** (i) 107 行「For $m=53$, the first identity gives no bound with our prime ideals」は注意 `rem:psi` の浮動小数の計算によるが、序では事実として書かれている（`CLAUDE.md`「浮動小数の結果を証明済みと書かない」）。「in a floating point computation」を足すか、注意を指していることで足りるとするかは著者の判断。(ii) 165 行「we obtain no further result under the generalized Riemann hypothesis」の further は何に対してかがはっきりしない。「This note contains no result that assumes the generalized Riemann hypothesis」とすると誤読がない（利用者の指示の文なので任意）。
- **C10（881 行、第 2 回の監査の C8 の残り）.** 「the listings of the section Number Theory from September to December 2026」：記録では 12 月の一覧は 23 日まで（`docs/class_number_one_readability_proposals.md` の 2.2 も「12-24 以降の一覧は見ていない」）。「to December 23, 2026」とする。日本語版 921 行も同じ。
- **C11（153 行）.** 「a third program applies the criterion of step 3」：記録では、$m=53$ は $\ell\equiv1$ が `k53/luf.c`、$f\ge2$ が `k53/lu_small_f.py`、$m=5^3$ の $f\ge2$ は PARI で補題を直接適用、$m\le47$ は `first_layers/lu1.py` と、体と $\ell$ の種類でプログラムが違う。「further programs apply …」とする。命題 `prop:ell` の証明の「a program」も同じ（任意）。
- **C12（`.bib` の新しい項目）.** 形はほかのプレプリントと同じで誤りはないが、Hexagon は新しい置き場所で、「Hexagon 2611.01389v1」だけでは読者が辿りにくい。`NOTE` に URL（`https://hexagonmath.org/2611.01389v1`）を足すとよい（任意）。

第 2 回の監査の (C) のうち、今回の変更で触れられていない C6、C9、C12、C13、C15、C19 は評価し直していない（C8 は上の C10）。

## 6. 行った検査と結果

| 検査 | 方法 | 結果 |
|---|---|---|
| 凍結した写しが commit と同じ | `git show b6c092c:paper/…`、`a764126:paper/…` と `diff -q`（6 ファイル） | 一致 |
| 英語版の数学の差（a764126→b6c092c） | `math_compare.py`（`\,` を除いて比較） | 差は §1.1 の表のとおり。意図しない変更なし |
| 補題 `lem:units` の証明 | 読んで 1 行ずつ。`paper/lindiv.tex` の補題 `lem:U` と照合 | すべての奇素数 $\ell\ne p$ で正しい（C7 は書き方） |
| 試した範囲 $>B_m$ | `check_numbers.py`（有理数で比較） | 5 個とも PASS |
| 表 `tab:ell` の $m\le47$ の個数、$f\ge2$ の素数、最大の $\ell$ | 同上（sympy） | 全部一致 |
| 命題 `prop:ell` の証明の位数の場合分け（$m=53,59,5^3$） | 同上 | 正しい（C4 は書き方） |
| 2 の位数と $2^f>B_m$ | 同上 | 一致 |
| 表 `tab:joint` の説明の 1000849、6835883、3187489 | 自前の篩と、`k53-data`、`k59-data` の $T$ | 一致。$|T|$ も 126761、58566 で一致 |
| 系 `cor:main` の一覧 | 59 以下の素数冪 25 個と表 `tab:known` | 全部覆われる |
| 表 `tab:known` と a764126 の一覧、帰属 | 読み比べ | 一致 |
| 桁区切り | `check_thinspace.py` | 97 個、全部 3 桁ごと。英日で同じ |
| 記号の残りと二重の意味 | grep と読み | 残りなし、衝突なし |
| 英日の一致（b6c092c） | `compare_en_ja.py`、変更箇所の読み比べ | ラベル、引用、参照、環境は一致。式の差は句読点などの構造だけ。内容の差は C8 だけ |
| 英日の一致（a764126、比較の基準） | 同上 | 同じ種類の構造の差だけ（b6c092c の差と同じもの） |
| 参照先の定義、引用の鍵 | 同上 | 未定義 0、`.bib` にない鍵 0、使われない項目 0 |
| PDF | `pdfinfo`、`pdftotext` | どちらも 21 ページ、「??」「[?]」なし |
| `.bib` の差 | `diff` | 新しい項目 1 個と鍵の変更 1 個だけ |
| [Axi26] の書誌 | hexagonmath.org/2611.01389v1 を WebFetch | 題名、著者の欄、番号、日付が一致 |
| [Liu26] の書誌 | arxiv.org/abs/2612.00545v2 を WebFetch（取得された写しは 2026-12-17） | 題名、著者、v2（2026-12-04）が一致 |
| Grantham–Smith の言い換え | `docs/literature_originals_2026-12-24.md` の原文の写し | 合う（v2 の B1 は解決） |
| 「$10^{11}$ or more」 | `docs/improvements.md` §5 | 合う（見積もり） |
| 第 8 節の参照先のファイル | `git cat-file -e b6c092c:…` | すべて存在 |
| 「Status」の各項目 | `docs/audit_*.md` | B1、C5 のほかは合う |

## 7. 確かめていないこと

- 証明書、行列式、上界、補題 `lem:units` の判定そのものの計算し直し（変わっていない部分で、第 2 回の監査の照合が今の版にも当てはまることを、数と表が同じであることで確かめただけ）。
- コンパイル（監査側では PDF を作り直していない）。警告の有無はソースと PDF の文字からの推定で、ログは見ていない。PDF が凍結した tex から作られたものかは、ページ数と文字の照合の範囲でしか確かめていない。
- Hexagon と Liu のプレプリントの中身の正しさ（依頼どおり判断していない）。Liu の arXiv のページは WebFetch が返した写し（2026-12-17 取得）で、それ以後の版の有無は確かめていない。
- Chakkour のリポジトリ、Grantham–Smith の原典（今回は記録の写しによる）、MathSciNet、zbMATH（外のデータベースは見ていない。記録との照合だけ）。
- 日本語版の、変更されていない節の読み比べ（機械的な比較だけ）。
- `paper/tools/*.py`（使っていない。中身も見ていない）。
- 第 2 回の監査の (C) のうち変更で触れられていないもの（§5.3 の最後）。
- 謝辞の日本語の氏名の表記：記録（`docs/class_number_one_v1_changes.md`）は「利用者の確認待ち」のままだが、利用者のメモリーには「吉崎彪雅」で確認済みとある。本文はこの表記と一致する。記録の更新は対象外。
