# 統合ノート `paper/class_number_one.tex`：監査への対応（2026-12-23）

独立監査 `docs/audit_class_number_one.md`（(A) 0、(B) 6、(C) 17）への対応。対応した後の版は監査を受けていない。

## (B)

- **B1（$m=2^7$）.** 序の「無条件で既知」の一覧から $2^7$ を外し、GRH のもとで既知の一覧に入れた（Miller の表）。Grantham–Smith のプレプリントには 1 文で触れ、原典を確かめていないことを TeX の注釈と第 8 節に書いた。系 1.2 から $2^7$ を外した。
- **B2（[GS26, Theorem A.1] への依存）.** 外した。`kernel2/bound.py` を $\psi=1$ で $p=31,37,41,43$ に実行し直した（出力 `kernel2/out/R_k31_psi1.txt` など。$p=47$ は既存の `R_k47_psi1.txt`）。このプログラムは $g$ の符号も単調性も使わない。表 4 の最初の 5 行と表 1 を新しい値にした：$h<444.9206$、$10656.72$、$65647.61$、$66467.43$、$144939.68$。監査側の実行（`audit/class_number_one/out_psi1/`）と同じ値。補題 6.2 を適用した素数は、以前の少し大きい上界（$445.158$ など）までの全部なので、新しい上界でも足りる（命題 6.4 の証明に書いた）。注意 5.5 と注意 5.7 から $\psi=1$ の単調性の文を削った。
- **B3（行列式を計算した組）.** $m\le47$ と $m\in\{53,59,5^3\}$ を分けて書いた（後者は 2 個の行列だけ）。
- **B4（文献を確認した範囲）.** 第 8 節に「The literature」の小節を加えた。
- **B5（監査の記述）.** 第 8 節を書き直した（$m=59$ は $G_{\mathcal M}^\psi$ を独立には計算し直していない、剰余の大部分を計算し直していないのは $m=53,59$、記録だけの指摘がある）。
- **B6（表の丸め）.** 表 3、表 4 の説明に「最後の列は丸める前の値から計算した」を入れた。

## (C)

直したもの：C1、C2（531、552、566、574 行）、C5、C6、C7、C8、C9、C10、C11、C12（文を削った）、C13、C14、C15、C16、C17。C3 は一部（序の「relation between the classes」、「in an order」）。

残したもの：C3 の残り（relation、kernel、residue、index、vector、support の二重使用、height、the data の定義）、C4（記号の二重使用）。

## ほかの変更

- `k59/RESULT.md` の $f=2$ の行：「$\ell<2.78\cdot10^5$」を「$\ell^2<76823019622$、$\ell\le277063$」に直した（監査の指摘。422 個はこの条件のもの）。
- ページ数は 19。

## 2026-12-24 の変更（chat のセッション、ブランチ `chat/2026-12-24`）

MathSciNet での確認と原典の照合（`docs/literature_mathscinet_chat_2026-12-24.md`）を受けた変更。変更後の版は独立監査を受けていない。

- **Friedman の恒等式の帰属.** 命題 5.3（`prop:family`）は [Fr89, Theorem 2.1] で $P(s)=(2s-1)\psi(s)$ とした特別な場合である、と書いた（`docs/literature_mathscinet_2026-12.md` の §4.1 の指摘）。序の第 2 段の説明、小節の題（「The identities of Friedman」）、命題の後の文を直した。同じ直しを `paper/k53.tex`、`paper/k125.tex` と日本語版にも入れた。命題と証明は変えていない。
- **Ichimura–Nakajima.** 引用を [IN10, Proposition 1] にし、「$p$ は奇素数で $p<500$」と書いた（原典の p. 175〜176 で照合）。`paper/first_layers.tex` も同じ番号にした。
- **第 8 節「The literature」.** MathSciNet の項を 2026-12-24 の確認（13 本の被引用の一覧 103 件、うち 2014 年以降 55 件。検索 359 件）に書き換え、TODO の注釈を消した。原典と照合した文献（[Fr89]、[IN10]、[GS26]、[Ma78]）と、入手できなかった [Co12]（記述は [Mi15b] と [Gr21, Section 1] による）を書いた。
- 日付の行を 2026-12-24 にした。ページ数は 19 のまま。
- **日本語版** `paper/class_number_one_ja.tex`、`.pdf` を作った（19 ページ。数式、数値、番号、引用は英語版と同じ。数式の列、ラベル、引用、参照の個数が英語版と一致することをプログラムで確かめた）。

### このときの検査（独立監査ではない）

変更を書いたセッションが自分で行った検査で、監査の代わりにはならない。

- 表 4 の 8 行（$G_{\mathcal M}^\psi$、負の項、上界、$Y_0$）と 3 個の SHA-256 を、`kernel2/out/`、`k125/kernel2/out/`、各 `RESULT.md` と突き合わせた。不一致なし。
- 別に書いた短いプログラム（リポジトリのプログラムを使わない）で数え直して一致したもの：完全分解する素数の個数（$k_{23}$ の $5\cdot10^7$ 未満 130425 と $3\cdot10^4$ 未満 150、$k_{29}$ の $10^5$ 未満 327、$k_{7^2}$ の $2.2\cdot10^7$ 以下 28381、$k_{3^4}$ の $10^7$ 未満 8160、$k_{31}$、$k_{53}$、$k_{59}$ の $10^6$ 未満 2498、1457、1317、$k_{5^3}$ の $10^7$ 未満 5333）、$Y_0$ の 8 個の値、表 5 の個数の全部（$\ell\equiv1 \pmod m$ の 79192515、58012365、4549954 を含む）、定理の証明の中の位数の一覧、表 3 の $\log\operatorname{rd}$。
- 数え直していないもの：$k_{29}$ の $4\cdot10^9$ 未満と $k_{3^4}$ の $3\cdot10^{10}$ 未満の個数、証明書そのもの、上界の計算、補題 6.2 の判定。

### 同じ日の追加（利用者の指示）

- **文献表を BibTeX にした。** `paper/class_number_one.bib`、様式は amsalpha。MathSciNet にある 18 件は MathSciNet の BibTeX（2026-12-24 に取得。Gras、Weber、Neukirch、Washington の 4 件は利用者の `ju_refs.bib` にあった MathSciNet の項目）による。著者名は名を略さずに書いた。van der Linden は論文では頭文字だけなので、MathSciNet の著者の記録（MR Author ID 114240）の「Franciscus Jozef」を使った。MathSciNet にない 7 件（Chakkour、FLINT、Grantham–Smith、Johansson 2018、Liu、PARI、$\ell$ 非可除性のノート）は手で書いた（Grantham–Smith、Liu、Chakkour の名は arXiv と GitHub のページで確かめた）。引用のキーは `ju_refs.bib` の付け方（著者、年、誌名）に合わせた。`.bbl` も置いた。
- **著者欄。** Jun Ueki（お茶の水女子大学）。住所とメールアドレスは利用者の確認待ち。$\ell$ 非可除性のノートの項目の著者も仮に同じにした。
- 英語版、日本語版とも 20 ページになった。

## 2 回目の独立監査への対応（2026-12-24）

独立監査 `docs/audit_class_number_one_v2.md`（対象は a764126。(A) 0、(B) 4、(C) 20、数値の写しの誤り 0）への対応。対応した後の版は監査を受けていない。

- **B1.** Grantham–Smith の Section 4 の予告の言い換えを直した（次数は最大実部分体のもの。次数 512 未満の一部の体にも触れた）。次の文は「12 個の体のうち円分体の最大実部分体であるものは $k_{3^4}$ だけで、その次数は 81」にした。
- **B2.** 序の「$m\in\{53,59,5^3\}$ ではこの恒等式では足りない」をやめ、「$m=53$ では最初の恒等式は上界を与えない（注意 5.8）」だけを書いた。
- **B3.** 第 8 節の MathSciNet の項に、検索が返さなかった 12 件（From Reviews）を書いた。
- **B4.** 第 8 節に 2 個の監査とそれぞれの版を書き、2 回目の監査の後の変更は未監査と書いた。
- **(C) で直したもの.** C2（表 5 の説明）、C4（「For the first layers」→「For $m\ne5^3$」）、C7（`.bbl` を作り直した）、C10（[Fr89, Theorem 2.1 and the remarks after it]）、C14（命題 6.4 の証明に $m=53$ の位数の場合分け：$f\ge13$ かつ $\ell^f<B$ なら $\ell\in\{3,5\}$、位数はどちらも 52）、C16（日本語版の同語反復）、C17（序で $\ell\ne p$ を先に書いた）、C18（原典と照合した文献に [Mi14b]、Neukirch、Washington を加えた）。
- **残したもの.** C1（補題 6.2 の仮定 $\ell^{p-1}\equiv1 \pmod N$ が証明で使われていない件。仮定を外すか、[U2, Lemma 2.2] の形に由来すると書くかは利用者の判断）、C3（表 2 の $Y$ の約束）、C5、C6、C8、C9、C11（語と記号の二重使用）、C12、C13、C15、C19、C20。
- 英語版、日本語版とも 20 ページ。

### 残していた (C) のうち C1、C3、C11 の検討と対応（2026-12-24、利用者の依頼）

対応した後の版は監査を受けていない。英語版と日本語版の数式、ラベル、引用、参照は機械的に比べて一致（差は以前からある訳の構造によるものだけ）。どちらも 20 ページ。

- **C1（補題 6.2 の仮定）.** 仮定 $\ell^{p-1}\equiv1 \pmod N$ を外した。この仮定は `paper/lindiv.tex` の補題 2.2 で $r=\min(n,s)=n$ の場合を取ったことに由来する（そこでは $r<n$ のとき共役を $p^r$ 個だけ使う別の形の判定になる）。$N$ 個の共役を全部使う今の形の判定では、証明は $\Phi_N$ の $\ell$ を法とする既約因子だけで進み、仮定をどこでも使わない（監査の指摘どおり。証明を読み直して確かめた）。証明の最初の文を「$\ell^{p-1}\equiv1 \pmod N$ をみたす $\ell$ については [U2, Lemma 2.2] に $h(k_{p^{n-1}})=1$ を合わせたもの。同じ証明がすべての $\ell$ に適用できる」にした。補題の後の「$n=1$ ならこの条件は…」の文と、命題 6.4 の証明の「補題 6.2 が要求するとおり $\ell^4\equiv1 \pmod{125}$」の文を削った。$m=5^3$ で $f\in\{1,2,4\}$ という文は、表 5 の注の根拠として位数の場合分けのところに移した。計算には影響しない（判定した $\ell$ は変わらない）。
- **C3（表 2 の $Y$）.** 表の値は変えず、説明に「$m\in\{31,53,59\}$ では、$T$ に属さない最小の完全分解する素数はそれぞれ 1000849、6835883、3187489。ほかの体ではそれが $Y$」と書いた。1000849 は表 4 の $Y_0$、6835883 は監査側の計算（`audit/class_number_one_v2/check_certs_big_out.txt`）、3187489 は今回 `k59-data` の `k59cert/dense/primes.txt`（58566 個）から計算した。$10^6$ を残したのは、$m=53,59$ の第 2 段が使うのが $10^6$ 未満の完全分解する素数で、記録の数とも合うため。
- **C11（語の二重使用）.** kernel は準同型の核だけにした（恒等式の「核」は「多項式 $\psi$ に依存する」「$\psi=1$ という選択」に）。residue は留数と剰余次数（residue degree）だけにし、$l$ を法とする値は「values modulo $l$」にした。index は部分群の指数だけにした。height は「elements with small coefficients」に、表 2 の support は列の見出し「$a_i\ne0$」にした。the data は序で定義した（元の一覧）。表 2 の説明の「The data of」は「The parameters of」にした。
- **C11（記号の二重使用）のうち直したもの.** 命題 3.2 の拡大 $E/F$ → $L/F$（中間体は $L'$）、その証明の $B$ → $W$、$\gamma$ → $\delta$。命題 4.3 の $A<X$ → $Q_0<Q_1$。命題 5.3 の証明の類 $C$、$C'$ をやめて $\zeta_0$、$\Lambda_0$、$\Lambda_{\mathfrak d}$ にし、$\phi$ → $P$（命題の後の文の $P(s)=(2s-1)\psi(s)$ と同じ文字）。省略記号 $g=g_N^\psi$ をやめて $g_N^\psi$ と書いた。円単数の群 $C$ → $C_K$。命題 6.4 と第 7 節の上界 $B$ → $B_m$。これで $A$ は環、$C_i$ は行列、$E$ は単数群、$X$ は多項式の変数、$B$ は Miller の不等式の量だけになった。
- **C11 のうち残したもの.** 添字や引数で区別がつくもの（$A_1,A_2$、$\sigma_1,\sigma_2$、$R(K)$ と補題 6.2 の素数 $R$、$g$ と $g_d^\psi$、$t$ と $t_{kj}$、$d$ と $d_j$、$N$ と $N(\mathfrak a)$、$N_{\mathrm{far}}$）、証明の中だけで使うもの（$\phi$、$I$、$V$、$\rho$、$z$、$c$、$r$）、標準的な記号（$\pi$）。

### 利用者の指摘による変更（2026-12-24 午前）

- **記号.** 命題 5.3 の証明の $\zeta_0$、$\Lambda_0$、$\Lambda_{\mathfrak d}$ をやめ、完備化した部分ゼータ関数を $\xi$、$\xi_{\mathfrak d}$ と書いた（岩澤理論では $\Lambda$ は岩澤代数、このノートでは $\zeta$ は 1 の冪根）。同じ理由で、第 4 節の部分加群 $\Lambda$、$\Lambda'$ を $\mathcal{L}$、$\mathcal{L}'$ にした。$\Lambda$ はノートからなくなった。Dedekind ゼータ関数 $\zeta_K$ は残る。
- **「人による確認はまだ」の記述を削った**（日付の行と第 8 節。利用者の判断：利用者とやり取りしながら作っており、検証がプログラムによるものであることは本文から分かる）。日付の行は「December 24, 2026 (draft)」。
- **第 8 節の最後の小節を分けた.** 「Status of the verification」（監査の範囲と、計算し直していないもの）は第 8 節に残し、「Use of AI」は番号のない節にした（Claude を使ったこと、著者が指示したこと、内容の責任は著者にあること）。
- **謝辞**（番号のない節）：Hyuga Yoshizaki、Weber の類数問題の専門家としての知見の提供に。日本語版の氏名の漢字は利用者の確認待ち。

## 2026-12-25：読みやすさの改訂、第 1 弾（英語版だけ。chat のセッション）

利用者の判断（2026-12-25）：この稿は公表する版に向ける。直前の版（cc8133e、2026-12-24、20 ページ）が詳しい記録にあたる。タグ `class_number_one-detailed-2026-12-24` は手元に作ったが、push は代理サーバーに拒否された（403）。リモートでは commit の番号 cc8133e で指す。

案と作業前の検討は `docs/class_number_one_readability_proposals.md`。**日本語版 `paper/class_number_one_ja.tex` はまだ cc8133e のままで、英語版と合っていない。** 利用者が英語版を見たあとで合わせる。

コミットは項目ごとに分けた（ブランチ `chat/2026-12-24`）。

1. 正確さと用語（3969249）：$m$ についての不等式の略記を集合に直した（「$m\le47$」「$31\le m\le47$」→ $\{31,37,41,43,47\}$）。第 2 節に「$K=k_m$、$m=N$」の 1 文。split prime の定義は序の 1 回だけにした（第 2 節は補題 2.1(2) による言い換え）。命題 4.4 の証明の「the data」を「the certificate(s)」に。
2. 概要と序（471e838）：概要は $\mathbb{Z}_p$ 拡大の layer の言葉で始め、「8 個は GRH のもとでも知られていなかった（to our knowledge）」を入れた。序の順序は、定義（素数冪だけを扱う、の 1 文を追加）、問題、定理 1.1、新しさの段落、既知の結果の表（新しい表 1）、系 1.2、3 段の説明、表 2（旧表 1）、2 つの方法を使い分ける理由、計算機が確かめること（certificate と verifier の定義をここに移した）、Related work（Liu、Chakkour、Grantham–Smith をここにまとめた）。「For $m\ge31$ … $10^{11}$」は、記録で確かめられる $m=31$ の例の形にした。「The amount of computation grows quickly with $m$.」は削った（$m$ について単調ではない）。段階 1 の説明に「岩澤の定理により、指数が $p$ の冪であれば足りる」の 1 文。系 1.2 の証明は表 1 を指す形。「to our knowledge」は概要と序の 2 か所。
3. 節と小節の冒頭（d3450dd）：第 2〜6 節、第 8 節、4.1、4.2 の最初に、何をするかの 1〜2 文。
4. 第 8 節と経過の跡（20980fb）：文献の確認の件数（26 本、108 件、13 本、103 件、55 件、12 件、359 件）を本文から外し、`docs/literature*.md` を指す 1 文にした。「検証の状況」の計算し直していない点を箇条書きにした（内容は同じ。「independently」は「with a program of its own」に）。「4 個のノート」は第 8 節の Data に移し、「$m=59$ はここで初めて」は削った。注意 5.5 の「上界は最初は少し大きい値で得た」を削り、命題 6.4 の証明は「$B_m$ より少し大きい範囲まで判定した」と事実だけを書く形にした。「We could not obtain」→「We have not seen」。
5. 桁区切り（その次のコミット）：5 桁以上の数 97 個に `\,`。区切りを取り除くと前の版と同じ文字列になることを確かめた。表 6 の説明文を直した。

確かめたこと：

- ビルドは clean、21 ページ（前は 20 ページ。**1 ページ増えた**。増えたのは序の表、計算機の段落、節の冒頭の文。20 ページに戻すには内容を削る判断が要る）。Overfull は 2 個で、どちらも前からある（第 8 節のファイル名の行）。
- `mathdiff.py`（`/home/claude/work/`、定理・命題・補題・系・定義の本文、別行立ての式、表の行、数の多重集合を前後で比べる）：定理類は 27 個で差なし。別行立ての式は、既知の $p^n$ の一覧（表 1 に移した）が 1 個減っただけ。表の行は表 1 の 9 行が増えただけ。数は、文献の件数が減り、表 1 と集合の要素が増えただけ。
- 1、2 ページ目と第 8 節を画像と文字で見た。定理 1.1 と系 1.2 は 1 ページ目にある。
- 変更箇所に印を付けた PDF（latexdiff、桁区切りは印から外した）を利用者に送った。リポジトリには置いていない。

していないこと：日本語版、監査、第 2 弾（例、プログラムの検査の箇条書き、$\psi$ の係数の表、時間）、「検証の状況」の表（監査の記録を読んでセルごとに根拠を付ける必要がある）、GRH をめぐる記述の拡張（利用者の判断待ち。今は「[Liu26] を使わない」の 1 文のまま）。

### 追記（2026-12-25 夜）：GRH についての記述

利用者の指示：「GRH については解けたという報告がある (cite…)。今回、GRH のもとで追加で得られた結果は無い。くらい書けば済む」。序の Related work の最初の文を次の 2 文に替えた。

> Proofs of the Riemann hypothesis for the Dedekind zeta functions of totally real fields were recently reported [Axi26, Liu26]. In this note, we obtain no further result under the generalized Riemann hypothesis.

- 引用は 2 件にした。[Liu26]（arXiv:2612.00545、前からある）と、新しく [Axi26]：Axiom Math, The Extended Riemann Hypothesis for Dedekind zeta functions of totally real fields, Hexagon preprint 2611.01389v1（2026-11-29）。題名、著者の欄、日付は hexagonmath.org のページで読んだ。Lean のリポジトリ `github.com/AxiomMath/erh-totally-real` の README も読んだ（出版済みの 3 個の定理を公理として入れる、と書いてある）。どちらも中身の正しさは判断していない。
- 語は「the Riemann hypothesis for the Dedekind zeta functions of totally real fields」にした（2 件とも題名は Extended Riemann Hypothesis。ノートのほかの箇所の generalized Riemann hypothesis と混ぜないため）。
- LAIF の項目（$k_{2^7}$）と、Alpöge と Claude による Dirichlet $L$ 関数の場合の Lean の証明は引用していない。
- 「we do not use it」は削った（概要と定理の直後に「GRH を仮定しない」とある）。

合わせて、文献が 1 件増えて 22 ページになったので、内容を変えずに 21 ページに戻した：系 1.2 の証明を 1 文にした（表 1 と定理 1.1 の一覧を指す）、第 2 節と第 8 節の冒頭の文を削った、監査の報告のファイル名の文を短くした（前からあった Overfull 2 個も消えた）。`paper/class_number_one.bbl` を作り直した（26 件）。

### 追記（2026-12-25 夜）：日本語版を合わせた

利用者の返事「はい、日本語版も」を受けて、`paper/class_number_one_ja.tex` に英語版の第 1 弾と GRH の 2 文を全部入れた。英語版と日本語版はまた合っている（どちらも 21 ページ、ビルドは clean、Overfull 0）。

- 訳語：certificate は「証明書」、verifier は「検証器」（前からの訳）。序の「データ」という呼び名はやめた（第 8 節の小見出し「データ」は英語版の Data の訳として残る）。「Related work」は「関連する研究」。split prime は前と同じく「完全分解する素数」で、定義は序の 1 回。
- 機械的な比較（`paper/tools/enja.py`）：ラベル 51/51、引用の鍵 70/70、引用の注 25/25、cref 107/107、`\texttt` 21/21 が一致。行内の数式の差（英語だけ 1 個、日本語だけ 10 個）は、改訂の前（cc8133e）と同じもので、訳の構造による。別行立ての式の差は文末の句読点だけ。
- 改訂の前の日本語版との比較（`paper/tools/mathdiff.py`）：定理類 27 個は差なし。別行立ての式は既知の $p^n$ の一覧が減っただけ。表の行は表 1 の 9 行が増えただけ。
- 桁区切りは英語版と同じ 97 個（`paper/tools/group.py`）。
- 1、2 ページ目を画像で見た。

道具 3 個（`mathdiff.py`、`enja.py`、`group.py`）を `paper/tools/` に置いた。

### 追記（2026-12-25 夜）：監査と第 2 弾を並行して進める

利用者の指示「並行できますか？」を受けた。

- **監査（3 回目）**：b6c092c の版を `audit/class_number_one_v3/frozen/` に固定して、Opus 5.6 の別のセッションに渡した（a764126 から b6c092c までの変更の監査と、英語版と日本語版の一致）。報告は `docs/audit_class_number_one_v3.md` に書かれる予定。監査の側は `paper/` を読まず、git の状態も変えない。
- **第 2 弾のうち文章だけの部分**（英語版と日本語版、b6c092c の後）：命題 4.11 の証明のプログラムの検査を (a)〜(d) の箇条書きにした。命題 5.6 の証明に見出し（The set $\mathcal{P}$、The polynomials、The enclosures）を付け、多項式の前に「$\psi_4$ と $\psi_{12}$ は数値的な最適化で選んだ（注意 5.8）」の 1 文を置いた。`paper/tools/mathdiff.py`：定理類、別行立ての式、表の行に差なし。数は「$\psi_4$」「$\psi_{12}$」の添字が 1 回ずつ増えただけ。`paper/tools/enja.py`：ラベル 51/51、cref 108/108。ビルドは clean、どちらも 22 ページ（最後のページは著者の住所と文献の数行だけ）。
- **この部分は 3 回目の監査の対象に入っていない。** 監査の報告が来たら、指摘への対応と合わせて差分だけを確かめる。
- 第 2 弾の残り（例、時間、「検証の状況」の表）は、監査の報告のあとで行う（表は監査の結果を書く場所なので）。

## 3 回目の監査（`docs/audit_class_number_one_v3.md`、対象 b6c092c）への対応（2026-12-25 夜）

監査：(A) 0、(B) 1、(C) 12。定理 1.1 と系 1.2は成り立つ。補題 6.2（仮定を外した形）の証明は 1 行ずつ確かめられた。数、表、式の差は意図したものだけ。英語版と日本語版の内容の違いは C8 の 1 か所。監査の作業ファイルは `audit/class_number_one_v3/`。

対応（英語版と日本語版の両方。6dc3c35 の後）：

- **B1**（文献の確認の範囲）：件数は出さないまま、限定を戻した。zbMATH Open は「2014 年以降」、MathSciNet は「文献表またはレビューで引用する出版物。レビューで引用する 12 件は検索が返さなかった」。項目を zbMATH と MathSciNet に分け直した。
- **C1**：概要を $k_{p^n}$ と $p^n$ で書いた（12 個の数は集合でなく並べて書いた。集合のままでは行がはみ出すため）。
- **C2**：「settled」の定義を序の本文（split prime の定義と同じ文）に置いた。表 2 の説明と第 2 節は、定義の形をやめて言い直しにした。
- **C3**：表 6 の説明から「range」をなくし、第 3 列が「$f\ge2$ かつ $\ell^f<B_m$ の素数をすべて含む」ことを書いた（証明の文と同じ内容）。
- **C4**：$m=53$ の場合分けに「$3^{52}>B_m$、したがってそのような $\ell$ はない」を足した。
- **C5**：$m=59$ の $G_{\mathcal M}^\psi$ の項目に「このノートの監査は浮動小数の計算と比べた」を足した。
- **C6**：「3 回の監査」「3 回目の監査の後の変更は監査を受けていない」に直した。3 回目の対象は「2026 年 12 月 25 日のある版」と書いた（b6c092c）。
- **C7**：補題 6.2 の証明に「$n=1$ のときはこれらの部分は零で、$K$ についての補題 6.1 だけを使う」の 1 文。
- **C8**：日本語版の「必要とする」を「必要とすると見積もられる」にした。
- **C9 (i)**：序の「$m=53$ では最初の恒等式は上界を与えない」に「浮動小数の計算によれば」を足した。
- **C10**：arXiv の一覧は「2026 年 9 月から 2026 年 12 月 23 日まで」。
- **C11**：「a third program」を「further programs」にした。
- **C12**：Hexagon の文献項目に URL を足した。

対応していないもの：**C9 (ii)**（「we obtain no further result under the generalized Riemann hypothesis」の further。利用者の指示の文なので、利用者の判断）。2 回目の監査の (C) のうち今回評価されなかったもの（C6、C9、C12、C13、C15、C19）。

確かめたこと：ビルドは clean、Overfull 0、どちらも 22 ページ。`paper/tools/mathdiff.py`：定理類、別行立ての式、表の行に差なし。`paper/tools/enja.py`：ラベル 51/51、引用の鍵 76/76、cref 109/109。**この対応と、命題 4.11・5.6 の証明の形の変更（6dc3c35）は、監査を受けていない。**

記録の訂正：謝辞の日本語表記「吉崎彪雅」は、利用者が 2026-12-25 に「漢字は大丈夫です」と確認した（上のほうの「利用者の確認待ち」は古い）。

## 2026-12-25 深夜：利用者の指示による追加（a65b5cb の後）

利用者の指示：GRH の文は新しい案にする。削るのは一通り足したあとで考える（形になったら利用者が印刷して読む）。「検証の状況」は論文に書く類のものか、という問い。

英語版と日本語版の両方に入れた。

- **GRH の文**：「This note contains no result that assumes the generalized Riemann hypothesis.」（監査 v3 の C9 (ii) の案）。
- **例 2 個**。定義 4.1 の後：$k_{23}$ の $\alpha=-\eta_1+\eta_{16}-\eta_{17}-\eta_{19}+\eta_{20}$、$N(\alpha)=7669\cdot246319\cdot1047779$（3 個とも完全分解素数。証明書 `relations/k23_1/rows_1000000_25000000.txt` の $q=1047779$ の行）。定義 4.7 の後：$k_{31}$ の $\alpha=-2+\eta_0+\eta_2+\eta_{17}-\eta_{25}$、$N(\alpha)=-85903\cdot478139\cdot926633$（`first_layers/k31_1/span_cert.txt` の行）、$v(\alpha)=x^{j_1}e_{q_1}+x^{j_2}e_{q_2}+x^{j_3}e_{q_3}$（指数は $\mathfrak{q}_q$ の選び方によるので数では書いていない）。2 個のノルム、素数であること、完全分解すること、$q^2$ で割れないことは、`paper/tools/example_norms.py`（整数だけの厳密な計算）で確かめた（利用者の Mac の Claude Science で実行、run_cx479pectvg0zd2gdpaqx4wwcm）。
- **計算時間**（第 8 節の小節 Running times）：記録にある 3 個だけ。$k_{7^2}$ の検証器 約 9 秒（`relations/README.md`）、$k_{23}$ の探索 2 コアで 228 秒を「約 4 分」（同、ログは保存されていない）、$m=5^3$ の探索 約 25 コア時間（`k125/RESULT.md`、`CLAUDE.md`）。ほかの体の時間は記録がそろっていないので書いていない。
- **「検証の状況」**：小節の名前を Audits（監査）にし、稿の日付と「3 回目の監査の後の変更は監査を受けていない」の文を「The text of this note was audited three times in the same way; the last audit examined a version of December 25, 2026.」の 1 文に替えた。プログラムの監査と、計算し直していない点の箇条書きは残した。「検証の状況」の表は作らない（経過の記録はリポジトリの監査の報告にある）。

確かめたこと：ビルドは clean、Overfull 0、どちらも 22 ページ。`mathdiff.py`：定理類、別行立ての式、表の行に差なし。`enja.py`：ラベル 51/51、引用の鍵 76/76、cref 110/110。**a65b5cb とこの追加は監査を受けていない。**

### 追記（2026-12-25 深夜）：表 1 の見出し

利用者の問い「仮定なし・予想のもと、はそれぞれどういう意味か」を受けて、表 1 の列の見出しを「unconditional」「assuming GRH」（日本語版は「無条件」「GRHを仮定」）にし、説明文を「証明されていない仮定を使わずに証明された結果」「一般 Riemann 予想（GRH）を仮定して証明された結果」にした。

「計算し直していない点」についての利用者の問い（原理的に難しいのか）への答えの要点：原理的な困難はない。$m=59$ の $G_{\mathcal M}^\psi$ と $m\le47$ の上界は、監査の側の浮動小数の計算（mpmath など）との比較がすでにある。行列式の剰余は、$m=59$ では約 5.8 万個のうち別の実装で計算し直したのは 4 個（`docs/audit_k59.md` の 7）。全部を別の実装でやり直すのは、もとの計算と同じ規模の計算になる（Actions の長時間ジョブが要る）。どこまで行うかは利用者の判断待ち。

## 2026-12-26：追加の計算し直しと、「Audits」の小節の短縮

利用者の指示（2026-12-25 深夜）：小さい作業（段 (c) の確認の標本を増やす、$G_{\mathcal M}^\psi$ を別のプログラムで厳密に計算し直す、誤りが見つかるしくみを書く）だけを行う。細かいことはリポジトリにだけ書く。Actions の長時間ジョブは起動しない。

行ったこと：

- **段 (c) の整数の確認（$m=53$、$59$）**：証明書から `dense.pkl` を作り直し（SHA-256 は記録と一致）、保存してある 4 個の整数 $\operatorname{Nm}(\det C_i)$ を、もとの計算に現れない素数で確かめた（集合 1 は 40 個、集合 2 は 24 個の素数。全部一致）。プログラムは `audit/det_check/`。
- **$G_{\mathcal M}^\psi$ の厳密な計算し直し（8 個の体）**：`audit/g_check/g_check.py`（積分路 $\operatorname{Re}z=1/2$、自前の裾の評価）。8 個とも、囲い込みはノートの値より上にある。
- **記録**：`docs/recomputed.md`（結果の表、確認の強さ、誤りが見つかるしくみ、計算し直していないもの、再現の手順）。
- **ノート**：第 8 節の「Audits」から、計算し直していない点の箇条書き（3 項目）を除き、「計算し直したものと計算し直していないものは `docs/recomputed.md` に記した」の 1 文にした。日付を 2026 年 12 月 26 日にした。英語版と日本語版の両方。

計算は GitHub Actions ではなく、チャットのセッションのクラウドの作業環境（2 コア）で行った。利用者の Mac の Claude Science の環境は、メモリ 3 GB、空き容量 0.3 GB で、1.4 GB の行列を扱えなかった。

確かめたこと：ビルドは clean、Overfull 0、どちらも 22 ページ。`mathdiff.py`：定理類 27、別行立ての式 19、表の行 62 に差なし（消えた数は、除いた箇条書きの中のものと日付だけ）。`enja.py`：`\texttt` 21/21。**今回のプログラムとこの変更は、監査を受けていない。**

## 2026-12-26（朝）：$k_{23}$ のリポジトリについての書き方

利用者の指摘：$p=23$ については、Chakkour のリポジトリの考えでこちらの研究が進んだという経緯があったはず。

記録で確かめた経緯（チャット「素数冪円分拡大のWeber問題」、時刻は UTC）：

- 2026-11-23：ノルムが $\pm q$ でなくても、ほかの素因数の上の素イデアルが単項と分かっていればよい、という形の関係式を「改良案」として挙げた（LLL で探す案。試していない）。この時点の $k_{7^2}$ の結果は、PARI で求めた生成元によるものだった。
- 2026-11-24 02:51：Chakkour のリポジトリの README を読んだ。同じ形の関係式を、Gauss 周期の係数 $\{-1,0,1\}$ の元の全数探索で作り、23 次で証明まで通している。
- 同日、その後：Gauss 周期の $\pm1$ 係数の和のノルムの大きさを測り、$k_{7^2}$ で関係式の試作を作った（`explore/relations_k49/`）。`relations/` の方法はここから始まった。

したがって、「我々の関係式は独立に見つけた」（Remark 4.6）と「我々の証明はそれに依存しない」（序）は、データについては正しいが、方法の経緯については言い過ぎだった。旧ノート `k49_k81.tex` の序にあった「同じ形の関係式が [Ch26] でも使われている」という文も、統合ノートでは落ちていた。

直したこと（英語版と日本語版）：

- 序の「Related work」：リポジトリが同じ種類の関係式を係数 $\{-1,0,1\}$ の元で使うこと、第 4 節のプログラムを書く前（2026 年 11 月）にこれを読み、23 次の体では係数の小さい元で十分な関係式が得られることを知ったこと、$m=23$ の証明は自分たちの関係式を使い、リポジトリのデータは使わないこと、を書いた。
- Remark 4.6：「found independently」を「computed with our own programs … we did not use the relations of the repository」に替え、全数探索の対象（係数が $\{-1,0,1\}$ の元）を書いた。

リポジトリの内容は 2026-12-26 に README を読み直して確かめた（元の形、行の形、個数、$c=50$、$h<37.717103$。コミットの日付は README からは読めない）。ビルドは clean、Overfull 0、どちらも 22 ページ。`mathdiff.py`：定理類、別行立ての式、表の行に差なし。未監査。

### 追記（2026-12-26 朝）：経緯の説明ではなく先行研究として書く

利用者の指摘：経緯の説明や謝辞ではなく、先行研究として扱うべき。

上の「直したこと」のうち、序の「Related work」に入れた経緯の文（いつ読んだか、何を知ったか）は取り除き、次の形にした（英語版と日本語版）。

- 定理 1.1 の後：「For $m = 23$, Chakkour [Cha26] reported a proof that does not assume it.」を足した。
- 表 1：$23$ を「without GRH」の列にも [Cha26] をつけて入れ、説明文に「to Chakkour for $m = 23$, whose proof is reported in the software repository [Cha26]」を足した。
- 第 1 段の説明：「Chakkour [Cha26] used relations in this way for $m = 23$.」を足した。
- Related work：「Chakkour reported an unconditional proof in the software repository [Cha26]; we found no paper that contains it. His proof uses the inequality of Miller and relations of the same kind as in Section 4.1, for elements $c + \sum_i a_i \eta_i$ whose coefficients all lie in $\{-1, 0, 1\}$. For $m \in \{23, 29, 7^2, 3^4\}$, steps 1 and 2 of this note use the same method; we find the elements by lattice reduction and not by an exhaustive search. Our proof for $m = 23$ uses relations that we computed with our own programs (Remark 4.6).」
- Remark 4.6 は上の形のまま。

「claims」は「reported」にした（ERH の証明の報告と同じ語）。先方の検証プログラムは、こちらでは実行していない。ビルドは clean、Overfull 0、どちらも 22 ページ。`mathdiff.py`：定理類と別行立ての式に差なし、表の行の差は表 1 の 1 行だけ。未監査。

### 追記（2026-12-26 朝、続き）：但し書きを除き、$m=23$ が新しくないことを書く

利用者の指摘：「we found no paper that contains it」は不要。すでに出ているものについて、こちらが先取権を主張するような書き方はおかしい。

- 「we found no paper that contains it」を除いた。「reported」もやめ、「Chakkour [Cha26] proved the equality $h(k_{23}) = 1$ without the generalized Riemann hypothesis.」にした。
- 概要に「For $p^n = 23$, a proof without this hypothesis was given before by Chakkour.」を足した（概要の「8 個は GRH のもとでも知られていなかった」だけだと、残りの 4 個は無条件の証明が新しいと読めるため）。
- 定理 1.1 の後：「For $m = 23$, the equality was proved without this hypothesis by Chakkour [Cha26]; this case of Theorem 1.1 is not new.」
- 表 1 の説明文：「and to Chakkour for $m = 23$ [Cha26]」。
- Related work の最後の文：「For $m = 23$, we repeat the proof with relations that we computed with our own programs (Remark 4.6).」

定理 1.1 の一覧に 23 を残すことは変えていない（利用者の判断、2026-12-24）。英語版と日本語版の両方。ビルドは clean、Overfull 0、どちらも 22 ページ。未監査。

利用者の補足（同日）：$m=23$ は「ついでの独立検証」という位置づけになる。概要、定理 1.1 の後、Related work の 3 箇所を「our computation is a second verification of his result」（日本語版は「その結果の独立な検証である」）の形にした。英語版で independent を避けたのは、一次独立の語と紛れないようにするため。

### 追記（2026-12-26 朝）：題名と概要を、個数ではなく範囲で書く

利用者の判断：題名は範囲で書く形にする（「twelve」は新しい結果の個数に読めるが、実際は新しいもの 8 個、GRH のもとで既知 3 個、先行結果の検証 1 個）。

- 題名：「Class number one for the layers of degree at most $59$ of cyclotomic $\mathbb{Z}_p$-extensions of $\mathbb{Q}$」（柱は「Layers of degree at most 59」）。日本語版：「$\mathbb{Q}$の円分$\mathbb{Z}_p$拡大の次数$59$以下のlayerの類数は$1$である」。どちらも改行の位置を手で指定した。
- 概要：最初に「$p^n\le59$ のすべての素数冪と $3^4$、$5^3$ で類数は 1」を述べ、次に「そのために 12 個の場合を証明する。$59$ 以下のほかの素数冪では既知」と書く形にした。最後のほうにあった「Together with the known results, …」の文は除いた。
- 定理 1.1 の一覧（12 個）と系 1.2 は変えていない。一覧から 23 を外すかどうかは、Chakkour 氏への連絡の結果を見てから決める。

英語版と日本語版の両方。ビルドは clean、Overfull 0、どちらも 22 ページ。`mathdiff.py`：定理類、別行立ての式、表の行に差なし。未監査。

### 追記（2026-12-26 朝）：題名は証明する体の次数を明示する形に

「次数 $59$ 以下」の題名は、結果（$3^4$、$5^3$ を含む）と合わなかった（利用者の指摘）。全部を明示的に並べる形を検討し、利用者の案で次の題名にした。

- 英語版：「Class number one for the layers of degree $p$ ($23 \le p \le 59$), $7^2$, $3^4$, $5^3$ of cyclotomic $\mathbb{Z}_p$-extensions of $\mathbb{Q}$」（柱は「Layers of class number one」）。
- 日本語版：「$\mathbb{Q}$の円分$\mathbb{Z}_p$拡大の次数$p$（$23 \le p \le 59$），$7^2$，$3^4$，$5^3$のlayerの類数は$1$である」。

$23\le p\le59$ の素数は 9 個（23、29、31、37、41、43、47、53、59）で、$7^2$、$3^4$、$5^3$ と合わせて定理 1.1 の 12 個に一致する。概要は、12 個の証明を先に述べ、「既知の結果と合わせると $59$ 以下の全部」を後に置く順序に戻した。検討したほかの形：既知のものを含めて全部を並べる題名（他の人の結果も題名に入る）、「small degree」、12 個を全部書き並べる題名。23 の扱いが変われば、題名の下限も変わる。ビルドは clean、Overfull 0、どちらも 22 ページ。未監査。

### 追記（2026-12-26 朝）：表 1 の縦横を入れ替え、$p$ の列を除く

利用者の指摘：表 1 の左端の $p$ の列は不要。縦横を変えると見やすい。

- 行を「without GRH」「assuming GRH」「Theorem 1.1」の 3 行にし、それぞれに素数冪を小さい順に並べた（$p$ ごとの区分はやめた）。日本語版の行の見出しは「GRHを仮定しない」「GRHを仮定」「定理 1.1」。
- [GS26] と [Cha26] は表の中から除き、説明文の帰属の文だけに残した（説明文には前から入っている）。
- 説明文の「second column」「third column」を「first row」「second row」に、系 1.2 の証明の「second column」を「first row」に直した（日本語版は「第2列」「第3列」を「第1行」「第2行」に）。説明文に「in increasing order」（小さい順に）を足した。

並びは確かめた：第 1 行は 2, 3, 4, 5, 7, 8, 9, 11, 13, 16, 17, 19, 23, 25, 27, 32, 64, 128、第 2 行は 23, 29, 31, 81, 128、第 3 行は 23, 29, 31, 37, 41, 43, 47, 49, 53, 59, 81, 125。$59$ 以下の素数冪 25 個は、第 1 行と第 3 行の和に全部入る。ビルドは clean、Overfull 0、どちらも 22 ページ。`mathdiff.py`：定理類と別行立ての式に差なし、表の行の差は表 1 だけ。英語版では表が低くなったため、2 ページ目の下に空きができた（削る段階で変わる）。未監査。

## 2026-12-26 朝：利用者のプレプリント（mkc シリーズ）の体裁に合わせる、内部メモの印、概要の整理

利用者の指示：(1) 直近のプレプリント（mkc シリーズなど）の体裁に合わせる。(2) 英語版も題名に「ドラフト」と入れる。(3) 特に第 8 節で、研究ノート的で投稿論文向きでない箇所は、それと分かるようにする。(4) 概要に先行文献の解説が混ざっている。

参照したもの：Dropbox の `ju_mkc2_Lie_arXiv.tex` と `ju_mkc1_arXiv.tex`（2026-11-30）。

- **体裁**（英語版）：`amsart` から `article`（11pt、a4paper、余白 30 mm）。`hyperref` は `linktocpage=true`（目次はページ番号だけがリンク）、色付きのリンクはやめた（mkc と同じ）。`lineno` と `time` を読み込む（`\linenumbers` は mkc と同じく注釈のまま）。式の番号は節ごと（`\numberwithin{equation}{section}`）、列挙は「(1)」。題名は太字で、著者は `\Large`、日付の行はなし。概要の後に、印のない脚注で日付（`\today` と `\now`、ビルドした機械の時刻なので UTC と書いた）、2020 MSC、Keywords を置き、`{\small\tableofcontents}`。謝辞は `\section*{Acknowledgments}` に、研究費の欄は `%% TODO(Jun)` の注釈だけ（番号は入れていない）。AI の利用は mkc と同じく謝辞の中に移した（「Use of AI」の節はなくした）。文献表は `{\small …}`、住所と電子メールは文献表の後。環境の名前（theorem など）は変えていない（出力は同じ）。
- **題名**：最後の行に「(Draft)」。日本語版は「（草稿，日本語版）」を題名の中に移した。
- **MSC と Keywords**（私の案、要確認）：11R29（主）；11R18、11R23、11Y40（副）。Keywords：Weber's class number problem, cyclotomic $\mathbb{Z}_p$-extension, class number, identity of Friedman, cyclotomic unit。
- **AI の文**：mkc の文に合わせて「This work was carried out in November and December 2026 in extensive collaboration with Claude (Anthropic; models Fable 5.2, Opus 5.5, and Opus 5.6, accessed through claude.ai and Claude Code) on the programs, on the computations and their audits, and on the manuscript. The author takes full responsibility for the content of this note.」とした。mkc にある「All mathematical content has been verified by the author」は入れていない（まだ利用者が読む前のため）。モデルの一覧は要確認。
- **内部メモ**：mkc の `\internal` と同じ命令（枠つき、「Internal note, not for the published version.」、日本語版は「内部メモ．公表する版には入れない．」）を定義し、表示する設定にした。公表する版では `\renewcommand{\internal}[1]{}` の注釈を外せば消える。印を付けたのは次の 6 箇所：序の「どの資料を確かめたかは第 8 節」の文、Remark 4.13（探索）、第 8 節の Data の後半（ブランチ上のファイル、RESULT.md、以前の 4 個のノート）、Running times、The literature、Audits。Data の前半（リポジトリ、証明書のチェックサム）と Floating point numbers（証明が使う仮定）は本文のまま。序の「Section 8 describes these records and the audits of the programs」は「… these records」にした。
- **概要**：「To our knowledge, … not known before」と「For $p^n = 23$, … Chakkour …」の 2 文を除いた（新しさと先行結果の話は序に任せる）。「Together with the known results, … $p^n\le59$」は結果（系 1.2）なので残した。

ビルドは clean、Overfull 0、未定義の参照なし。英語版 20 ページ、日本語版 22 ページ。`mathdiff.py`：定理類 27、別行立ての式 19、表の行 57 に差なし。`enja.py`：ラベル、引用、cref、texttt は一致。未監査。

### 追記（2026-12-26 朝）：第 2 節の冒頭

利用者の指摘：第 2 節の冒頭が磨かれていない。

直したこと（英語版と日本語版）：

- 節の最初に、何をする節かの 1 文と、「12 個の体ではどれも $p$ は奇数」の 1 文を足した（ほかの節には入れてあったが、第 2 節だけ抜けていた）。
- 「Then $K = k_{p^n}$; in the notation of Section 1, this is the field $k_m$ with $m = N$.」は同じことを 2 度言っていたので、「the number $N$ is the number $m$ of Section 1」を $N$ を置く文に移し、$K$ の性質（$K=k_{p^n}$、総実、$K/\mathbb{Q}$ が $N$ 次巡回）を 1 文にまとめた。
- Gauss 周期 $\eta_i$ が $i \bmod N$ だけによる理由（$g^N\in H$）を書いた（以前の版にはあったが落ちていた）。
- $g$ の選び方を、同じ $g$ ごとにまとめ（$g=5$ は 23 と 47）、「ほかの体」を $\{29, 37, 53, 59, 3^4, 5^3\}$ と書き出した。それぞれの $g$ が $(\mathbb{Z}/M\mathbb{Z})^\times$ を生成することは計算で確かめた。証明書と第 4 節の例の番号 $i$ がこの選び方によることを 1 文で書いた。

ビルドは clean、Overfull 0、ページ数は変わらない（英語版 20、日本語版 22）。`mathdiff.py`：定理類に差なし、別行立ての式は $\eta_i$ の式の末尾の句点だけ。未監査。

### 追記（2026-12-26 朝）：記号 $N$、$M$ をやめる

利用者の指摘：「$N=p^n$、$M=p^{n+1}$ とおき」は置く必要がない。

- 次数の文字を第 1 節と同じ $m$ にそろえた（$N\to m$）。$M$ は $p^{n+1}$ と書いた。第 2 節の冒頭は「Let $m = p^n$, where $p$ is an odd prime number and $n$ is a positive integer.」から始まる。
- ノルムの記号 $N(\mathfrak{a})$、$N_{K/\mathbb{Q}}$ と、パラメータ $N_{\mathrm{far}}$ はそのまま。
- 置き換えは機械的に行った（$N$ の 63 箇所、$M$ の 8 箇所。最初の置き換えで $N_{\mathrm{far}}$ を誤って $m_{\mathrm{far}}$ にし、`\pmod{M}` の 2 箇所を落としたので直した）。確認：第 2 節冒頭の書き直した段落のほかは、古いファイルに同じ置き換えをしたものと新しいファイルが文字どおり一致する（英語版、日本語版とも）。$m$ は第 2〜7 節でも次数の意味だけで使われていた。

ビルドは clean、Overfull 0、ページ数は変わらない。未監査。

### 追記（2026-12-26 朝）：第 2 節の冒頭を削って整える

利用者の指摘：「磨く」は洗練するという意味だった。前の対応は書き足すことしか検討していなかった。

削ったもの：節の目的の文、「12 個の体ではどれも $p$ は奇数」の文（直後の「$p$ を奇素数とする」と重複）、「it is a Gaussian period」の独立した言い方、証明書と例の番号についての文（$g$ の選び方の文に「The certificates use …」としてまとめた）、$g=2$ の体の書き出し（「the other fields」に戻した）。$H$ と巡回群、$K$ の定義と性質を、それぞれ 1 文にまとめた。

長さ（英語版、式は 1 語と数える）：今朝の最初の書き直しの前 182 語・13 文、最初の書き直しの後 226 語・15 文、今回 165 語・10 文。日本語版は 1064 字から 850 字。数学の内容は変えていない（定理類、別行立ての式、表に差なし）。未監査。

### 追記（2026-12-26 朝）：$m$、$K$ を置き直さない；概要を題名に合わせる

利用者の指摘：(1) 第 2 節で $m=p^n$ と置く必要も $K=k_m$ と置く必要もない。(2) 概要の書き方が良くない。題名の改訂の考えが活かされていない。同じ主張の一部分だけが繰り返されている。

- **$m$ と $K$**：第 1 節で一度だけ決める形にした。「In this note, we consider only the case that $m = p^n$ is a power of a prime number $p$.」と「Let $K = k_m$ be one of the twelve fields.」。第 2 節の冒頭は「For all twelve fields, the prime number $p$ is odd.」から始め、$K$ の性質を「The field $K$ is the subfield of …」と述べる。第 3 節の終わりの「In the rest of this note, $K = k_{p^n}$ denotes one of these twelve fields.」も、同じことの繰り返しなので除いた。
- **概要**：$k_{p^n}$ を「the layer of degree $p^n$」で定義し（題名の「layers of degree」と同じ言い方）、主張を題名と同じ形にした：「We prove, without assuming the generalized Riemann hypothesis, that $k_{p^n}$ has class number $1$ if $p^n$ is a prime number $p$ with $23 \le p \le 59$ or one of $7^2$, $3^4$, $5^3$.」12 個の数の列挙、「Together with the known results, … for every prime power $p^n \le 59$」（主張の一部の繰り返し）、「it is a field of degree $p^n$」は除いた。系 1.2 は序に残っている。

英語版と日本語版の両方。ビルドは clean、Overfull 0。`mathdiff.py`：定理類、別行立ての式、表に差なし。未監査。

### 追記（2026-12-26 朝）：系 1.2 を除く

利用者の指摘：定理 1.1 と系 1.2 は同じことを言っているように見える。

系 1.2（「$m\le59$ または $m\in\{2^6,2^7,3^4,5^3\}$ なら $h(k_m)=1$」）は、定理 1.1 に表 1 の既知の結果を足しただけで、数学的に新しい内容を持たない。$3^4$、$5^3$ は定理 1.1 の繰り返し、$2^6$、$2^7$ は先行結果である。系とその証明を除いた（英語版と日本語版）。どこまで分かっているかは表 1 が示している。ほかの番号は節ごとなので変わらない。ビルドは clean、Overfull 0。`mathdiff.py`：定理類は系 1.2 が 1 個減っただけ。未監査。

## 2026-12-26 午前：題名と序の冒頭（利用者の指示）

- 題名を「…the layers of degree $23 \le p \le 59$, and $7^2$, $3^4$, $5^3$ of …」にした（括弧書きをやめた）。日本語版は「次数$23 \le p \le 59$，および$7^2$，$3^4$，$5^3$のlayer」。
- 系 1.2 は戻さない（表 1 で足りる、と利用者）。
- 序の冒頭を「これまで～が知られていた。本稿では次を示す」の形にした：Coates の問いの後に、GRH なしで知られていた範囲（$m\le19$ のすべての素数冪、$5^2,3^3,2^5,2^6,2^7$、最近の $m=23$（Chakkour））を 1 文で述べ、定理 1.1 を「In this note, we prove the following theorem without assuming GRH」で導く。定理の後に、$23$ は Chakkour によること、ほかの 11 個は知るかぎり新しいこと、GRH のもとでの既知（$29,31,3^4$）を書いた。
- 表 1 は序の最後の小節（「Related work」を「Earlier results and related work」に改名）に移した。
- 数式・定理の文は変わっていない（`paper/tools/mathdiff.py`）。英日の比較で新しい差はない。先行論文の書き方の調査は `docs/statement_styles_survey.md`。
- （同日、続き）定理 1.1 の前に「GRH のもとでは $m\in\{29,31,3^4\}$ も証明されていた（§1.1）」の 1 文を入れ、定理の直後の段落を削った（利用者の指示）。「知るかぎり GRH のもとでも知られていなかった 8 個」の文と内部メモは §1.1（序の最後の小節を番号つきにして `sec:earlier`）へ移した。§8 の文献の内部メモの参照も §1.1 に直した。
- （同日、続き）旧表 1 を削り、§1.2「Earlier results and related work」で帰属を文章で書いた（利用者の指示）。帰属は Miller（J. Number Theory 2015）の Table 1 に従う（`docs/literature.md` の 2026-11-24 の表、`docs/literature_originals_2026-12-24.md` §2.3）：$m\in\{2,3,2^2\}$ は「classical」、$2^3$ Cohn、$\{2^4,3^2,5,7\}$ Bauer、$3^3$ Masley、$2^5$ van der Linden、$2^6$ Miller (Acta Arith.)、$\{5^2,11\}$ Miller (LMS JCM)、$\{13,17,19\}$ Miller (JNT Thm 1.8)、$2^7$ Grantham–Smith、$23$ Chakkour。GRH のもと：$3^4$ van der Linden Thm 2、$23$ [Coa12]、$\{29,31\}$ Miller JNT Table 2、$2^7$ Miller (Acta Arith.)。「classical」は Miller の表を見直さずに書いた語（要確認）。序の前半を §1.1「Results and methods」にした。
- （同日、続き）§8 を内部資料だけの節にした（利用者の指摘：地の文が §8 を参照していた）。§8 の地の文だった 2 段落を本文へ移した：「Floating point numbers」は注意 4.12（`rem:det`）の最後へ、「Data」の前半（証明書の置き場所と SHA-256）は新しい注意 4.13（`rem:data`）へ。序の 2 か所の参照をこの 2 つの注意に替えた。§8 の見出しの前に「投稿する版では見出しごと消す」というコメントを入れた。`sec:record` を参照するのは内部メモだけになった。
- （同日、続き）§1.1 で $K$ を導入するのをやめ、$k_m$ で書いた（利用者の指摘）。$K = k_m$ は §2 の冒頭で導入する（「Let $K = k_m$ be one of the twelve fields of Theorem 1.1; the prime number $p$ that divides $m$ is odd.」）。
- （同日、続き、利用者の指示）(1) 日本語版の 1 ページ目の脚注（Date、MSC、Keywords）は英語のままにした（日付は数字の形）。(2) §1.2 の最初の文を「…were proved without GRH (cf. [Mil15, Table 1]).」（日本語版「…証明されていた（[Mil15, Table 1]を参照）．」）にし、「この段落の最後の 2 文を除き、帰属は～に従う」を削った。(3) 本文での初出を「the generalized Riemann hypothesis (GRH)」「一般化Riemann予想（GRH）」とし、以後は GRH と書く（「this hypothesis」「この予想」もやめた）。要旨は略さない（日本語版は「一般化Riemann予想」に替えた）。(4) 内部メモの枠の見出しを「Editorial note.」「編集メモ．」にした。
- （同日、続き、利用者の指摘）(1) 編集メモの中の注意環境（`rem:search`、探索の記述）をやめ、枠の中の普通の段落（見出し「The search.」「探索．」）にした。番号のある環境が編集メモの中にあると、消したときに番号が変わるため。後ろの番号は変わらない（この注意は §4 の最後だった）。(2) §1.1 と §3 の題の重なりをなくした：§1.1「Main result and outline of the proof」（主結果と証明の概略）、§3「Preliminaries」（準備）。§3 の最初の文を「3 段が使う既知の事実をまとめる」の形にした。
- （同日、続き）§2 の題を「The fields $k_{p^n}$ and Gaussian periods」（体$k_{p^n}$とGauss周期）にした（「体」だけでは何の体か分からない、と利用者）。
- （同日、続き）§2 の第 1 段落を書き直した（学部の Galois 理論の内容なのに読みにくい、と利用者）：$\mathbb{Q}(\zeta)/\mathbb{Q}$ の Galois 群を $(\mathbb{Z}/p^{n+1}\mathbb{Z})^\times$（位数 $(p-1)p^n$ の巡回群）と書き、その位数 $p-1$ の部分群 $H$ の固定体が $m$ 次のただ一つの部分体、したがって $k_m$ であること、$-1\in H$ なので総実であること、の順にした。自己同型を $a\in H$ で名指しするのをやめた。$K$ をやめて $k_m$ に統一するかは利用者の返事待ち。
- （同日、続き、利用者の判断）記号 $K$ をやめて $k_m$ に統一した（$O_{k_m}$、$N_{k_m/\mathbb{Q}}$、$h(k_m)$、$\zeta_{k_m}$、$C_{k_m}$ など）。例の「let $K = k_{23}$」「let $K = k_{31}$」は「let $m = 23$」「let $m = 31$」に、§5.2 の「Now let $K$ be one of the eight fields」は「Now let $m$ be one of the eight values」にした。機械的な置き換え以外の差分は 7 行だけであることを確かめた。§1.1 の「In this note, we consider only the case that $m$ is a prime power.」を第 2 文に移した（「$m = p^n$ が素数 $p$ の冪」という重複した言い方をやめた）。
- （同日、続き、利用者の指摘）§2 冒頭を「Let $m = p^n$ be one of the twelve degrees …」にした。$(\mathbb{Z}/p^{n+1}\mathbb{Z})^\times$ と $\operatorname{Gal}(\mathbb{Q}(\zeta)/\mathbb{Q})$ の同一視を明示し（$p$ と素な整数 $a$ の類 ↔ $\zeta\mapsto\zeta^a$）、$H$ は $(\mathbb{Z}/p^{n+1}\mathbb{Z})^\times$ の部分群と明記した。記号 $G$ をやめ、5 か所を $\operatorname{Gal}(k_m/\mathbb{Q})$ と書いた。
- （同日、続き、利用者の指摘）$\zeta$ をやめ、§2 冒頭で「正の整数 $j$ に対して $\zeta_{p^j} = e^{2\pi i/p^j}$」と置いて、$\zeta_{p^{n+1}}$ と書くことにした（§2 以降のすべて）。§4.2 の $\omega = e^{2\pi i/m}$ は $\zeta_m$ に、補題 6.1 の証明の $\zeta_j = e^{2\pi i/p^{j+1}}$ は $\zeta_{p^{j+1}}$ にした。§2 の第 1 段落では $k_{p^n}$（次数 $p^n$）と書き、その後は $k_m$。
- （同日、続き、利用者の判断：続編で合成数次を扱う可能性があり、また文献によっては $k_m$ を $k_{p^m}$ の意味で使うため）§1.1 の定義の文（正の整数 $m$ に対する $k_m$ の定義）を除き、記号 $m$ をすべて $p^n$ にした（$k_{p^n}$、$O_{k_{p^n}}$、$\mathbb{Z}/p^n\mathbb{Z}$、$\Phi_{p^n}$、$\zeta_{p^n}$、$g_{p^n}^\psi$、$2^{p^n-1}$、定理 1.1 の「Let $p^n \in \{\dots\}$」、表の列見出しなど）。数式の中の $m$ だけを置き換え、機械的な置き換え以外の差分は §1.1 の 2 文（「In this note, we consider only the fields $k_{p^n}$, where …」）と §2 の最初の文だけであることを確かめた。
- （同日、続き）1 の冪根の記号を「For a nonzero integer $m$, let $\zeta_m = e^{2\pi i/m} \in \mathbb{C}$.」と定義する形にした（利用者の提案）。
- （同日、続き）日本語版で「3段」（3 つの段）と「第3段」（3 番目の段）が紛れるので、前者を「3つの段」にした（5 か所）。
- （同日、続き）リポジトリの URL を地の文から文献表へ移した（`Ueki2026repo`、本文では「in the repository [Uek26b]」）。注意 4.13 も同じ文献を引く。DOI（Zenodo）は未取得。
- （同日、続き、利用者の指示：構文の取りにくい箇所、主述の入れ子）英語版を通読し、次を直した（日本語版も合わせた）。§1.1 の既知の範囲の文（Chakkour を別の節に）、「the prime number $p$ that divides $p^n$」→「$p$」、Grantham–Smith の方法の文（コロンと so that を 2 文に）、浮動小数の文（挿入句をやめた）、§1.2 の Grantham–Smith の予告（2 文に）、命題 3.2 の証明（3 文に）、van der Linden の定理（主語の長い関係節をやめ「a real abelian field has class number 1 if …」）、命題 3.3 の後の文、§4.1 の「More generally」（Let/Suppose/Then の 3 文に）、命題 4.4 の証明 (4)（2 文に）、注意 4.5（2 文に）、§4.2 の例（2 文に）、命題 4.11 の文面（Let … Then … の後に (1)〜(3) の箇条。内容は同じ）、証明 (b)（素イデアルの固定を 2 文に）、注意 4.12（合わせるプログラムの文を 3 文に、浮動小数の条件の関係節をやめた）、命題 5.3 の証明の Hecke の文（2 文に）、補題 6.1 の証明（単数規準を式で示し、因子の説明を 3 文に）、補題 6.2 の証明（X の作用を先に置いた、Dirichlet の定理を文頭に、moreover を別の文に）、命題 6.4 の証明の $p^n=53$（4 文に）、定理の証明の Ichimura–Nakajima の部分（何が彼らの結果かが分かるように 5 文に）。
- 注意 4.13 は、本文で定義していない語（release、branch、探索で見つけた元、プログラムの出力から 5 個を除く）を含んでいたので、「証明書と検証器はリポジトリ [Uek26b] にある」と SHA-256 だけにした。残りは §8 の編集メモ「Data」に移した。
- （同日、続き）1 ページ目の脚注に「Programs and certificates. https://github.com/uekijun46/Weber_class_number」を加えた（PDF だけを受け取った読者のため、利用者の提案）。

## 2026-12-26 夜：題名

- 題名を "Class number one in cyclotomic $\mathbb{Z}_p$-extensions of $\mathbb{Q}$" にした（日本語版は「$\mathbb{Q}$の円分$\mathbb{Z}_p$拡大における類数$1$」）。次数の列挙は abstract と定理 1.1 にあるので題名からは外した。Miller の "Class numbers in cyclotomic $\mathbb{Z}_p$-extensions" (J. Number Theory 150, 2015) をもじった形。$\mathbb{Q}$ 以外の円分 $\mathbb{Z}_p$ 拡大での Weber の類数問題の研究もあるので "of $\mathbb{Q}$" は残した。
- 同日、さらに題名を "Class number one for some layers of cyclotomic $\mathbb{Z}_p$-extensions of $\mathbb{Q}$"（日本語版「$\mathbb{Q}$の円分$\mathbb{Z}_p$拡大のいくつかのlayerの類数は$1$である」）に変えた。"Class number one in …" は一般の場合を解いたように読めるので、一般の場合が解けたときのために取っておく。
- abstract の最後に 2 文を足した："The Weber--Coates class number problem asks whether every layer of every cyclotomic $\mathbb{Z}_p$-extension of $\mathbb{Q}$ has class number $1$. Our results give further evidence for a positive answer."
- §1.1 の Coates の文の後に "We call this question the Weber--Coates class number problem." を足した（利用者の判断。この呼び名が文献で使われているかは確かめていない。「とよぶ」としたので新しさの主張はない）。Keywords の "Weber's class number problem" は検索のためにそのまま残した。
- abstract を組み直した（2 文を足しただけでは長いので）。問題 → 結果 → 3 つの段、の 3 文にした。記号 $k_{p^n}$ の定義と "further evidence" の文はやめた（問題を最初に述べれば位置づけは伝わる）。§1.1 の呼び名の文は前の文とセミコロンでつないだ。
- abstract をさらに直した（利用者との検討、案 B'）：$p$ と $n$ の量化は 1 文目の "for every prime number $p$ and every $n \in \mathbb{Z}_{>0}$" で行い、結果は "if $n = 1$ and $23 \le p \le 59$, or if $(p, n)$ is one of …" と条件で書く。数論の読者向けなので "without GRH" と略す。
- abstract の最後の文を "In each case, after showing that many prime ideals are principal, we bound … and exclude …" にした（"we show that many prime ideals are principal, bound …" では、bound と exclude の主語が that 節の "many prime ideals" とも読める）。
- さらに abstract の最後の文を "Each proof has three steps: showing that …, bounding …, and excluding …" にした（動名詞を 3 つ並べる。"after showing that" はぎこちない）。
- abstract の最後の文を "In each case, we first show that …; we then bound … and exclude the prime numbers below this bound." に決めた（利用者の判断。上界は第2段と第3段に共通なので、後半の 1 節にまとめる）。
- 命題 4.11 の証明は列挙で終わるので、終了マークが次の行に落ちていた。最後の項目 (d) に \qedhere を置き、同じ行の右端に出るようにした（英語版と日本語版）。
- §1.2 の「我々の知るかぎり…」の後の編集メモ（第 8 節を参照するもの）を削った（利用者の指示）。第 8 節への参照は本文に残っていない。
- 残りの編集メモ（探索、データ、計算時間、文献、監査）をすべて文献表と著者の住所の後に移し、見出し "Editorial notes"（日本語版「編集メモ」、番号なし、改ページ）の下にまとめた。第 8 節「The record of the computations」はなくなった。投稿する版では、この見出しから \end{document} の前までを消せばよい（ソースにコメントで記した）。
- 題名の「(Draft)」「（草稿，日本語版）」を別の行にせず、題名の最後の行に添えた（題名の改行位置は "layers" の後、「拡大の」の後のまま）。
- 編集メモの枠と、項目ごとの「Editorial note.」「編集メモ．」の見出しをやめた。見出し "Editorial notes"「編集メモ」の下に、太字の小見出しで始まる普通の段落として並べる。マクロ \internal の定義も消した。
- 文献表の Cohn (1960) の題名を "A numerical study of Weber's real class number calculation. I" に直した（"real class number of calculation" は誤り。MathSciNet の記録 MR 122809 に同じ誤りがあり、そこから写したと思われる。Springer の DOI 10.1007/BF01386236、EuDML、Grantham–Smith と Miller の文献表は "calculation"）。
- §1.2 の「$p^n \in \{2, 3, 2^2\}$ の場合は古典的である」を "follow from the Minkowski bound (see also [GS26, Section 1])" に替えた（日本語版「Minkowskiの限界から従う（[GS26, Section 1]も見よ）」）。Miller の Table 1 にこの 3 つの体はない。GS26 の序文は $k_2$ を Wantzel、$k_{2^2}$ を（Cohn によれば）Weber の Lehrbuch II、$k_{2^3}$ を Cohn に帰す。吉崎さんの概説の「Weber が $n=1,2,3$」は、本人に確かめたところ詳しく調べたものではなかった（利用者が LINE で確認、2026-12-26）。
- 日本語版の題名の改行を「いくつかのlayerの」の後に移した（2 行の長さの釣り合い）。
- 謝辞を \subsection* にし、住所と電子メールを小さい字の 1 段落にした。日本語版は電子メールの行だけが 1 ページに落ちていたので、23 ページから 22 ページに減った。
- 1 ページ目の脚注と文献 [Uek26b] のリンクを、リポジトリの先頭（main の日本語の README が出る）ではなく、共有用ブランチ https://github.com/uekijun46/Weber_class_number/tree/class-number-one に向けた。
- リポジトリを分けた（利用者の判断、案 A：ノートごとに 1 つの公開リポジトリ）。プログラムと証明書の一式は https://github.com/uekijun46/class-number-one（MIT License）。ノートの脚注と文献 [Uek26b]（題名 class-number-one）をそこに向けた。[Uek26a]（lindiv）のリンクは main の paper/lindiv.pdf そのものに向けた（リポジトリの先頭だと日本語の README が出るため）。
- 編集メモ「データ」を書き直した：大きなデータは class-number-one のリリース data-2026-12、整数 Nm(det C_i) と gcd の確認と RESULT.md は records/、上界の出力は step2/friedman/out と checks/。監査と文献検索の記録は「作業用のリポジトリ」（URL を明記）にあると書いた。作業用リポジトリの main の README の冒頭に、新しいリポジトリへの英語の案内を 1 行足した（利用者の了承）。class-number-one ブランチは、このセッションからは消せなかった（プロキシが削除を通さない）。
- 文献のキー Ueki2026repo を Ueki-class-number-one-repo に改めた（ju_refs.bib のほかの研究の資料と区別するため。利用者の指示）。

## 2026-12-28：Chakkour 氏の返事を受けて

- Chakkour 氏（博士号はまだなので「Mr」）は共著を辞退。引用と謝辞を希望。指導教員 Henry H. Kim 氏との論文 "Class number one for some cyclic extensions"（投稿中、原稿を受領）がある。$h(B_{23,1})=1$ を、リポジトリの証明書で GRH なしに示している。未公表の原稿なので、その内容の記録は公開リポジトリには置かない（プロジェクトの `claude/chakkour_kim_review.md`）。
- 氏の提案どおり、$p^n=23$ の先行結果を "Chakkour and Kim [CK26], with the certificate in [Cha26]" の形で引くようにした（§1.1 の 2 か所、§1.2 の 2 か所、注意 4.5 に "see also [CK26, Section 3.1]"、編集メモ「文献」）。文献表に ChakkourKim2026-B23（unpublished, "submitted"）を足した。"his result" は "their result" に。
- 原稿と照合：99,222 個（= 99,167 + 55）、$h<37.7172$、係数 $\{-1,0,1\}$、Miller の不等式（Acta Arith. の Lemma）は、注意 4.5 と §1.2 の記述と合う。
- 謝辞に 1 文を足した（文言は送ったメールに合わせた。利用者の確認待ち）。
- §1.2 の GRH のもとの $p^n=23$ を "by Coates, Liang, and Mihăilescu (see [Coa12])" にした（Miller の Table 1 と Chakkour–Kim の序文の帰属）。
- 謝辞の Chakkour 氏の文に、やり取りと原稿の共有への感謝を足した（利用者の指示）。経緯の確認：2026-11-24 のチャット「素数冪円分拡大のWeber問題」で氏のリポジトリの README を読んだ。$k_{7^2}$ を PARI の生成元で検証し終えた段階で、前日に改良案として挙げていた形の関係式（ノルムが $\pm q$ と単項と分かっている因子の積）が 23 次ですでに動いていることが分かり、その日のうちにこの形に進んだ。氏のデータは使っていない。
- 利用者の判断：題名はこのまま。Chakkour–Kim の論文の残りの体（導手が素数の体）には手を広げない。
- 文献 [CK26] の状態を "submitted" から "preprint" に変えた。投稿したかどうかは著者でない者が書くことではないため（利用者の指示）。
- $p^n = 23$ を Chakkour–Kim の先行結果として扱う形にした（利用者の指示）。定理 1.1 の次数から 23 を外し、要旨の範囲を $29 \le p \le 59$ にした。要旨と定理の直後に、既知の結果と合わせると $p \le 59$ のすべての素数 $p$ で $h(k_p)=1$ となることを書いた。定理の直後と表 1 の脚注では、本文の 23 次の計算を Chakkour–Kim の結果の 2 つ目の証明として位置付けた。定理を指して「12 個の体」と書いていた 4 か所は直した（§1.2：「定理 1.1 の体のうち」、§2：「23 または定理 1.1 の 11 個の次数」、§3 の 2 か所：「表 1 の 12 個の体」）。§7 の証明の冒頭には、23 次もあわせて扱うことを書いた。英日両版。
- 要旨から、Chakkour–Kim の結果と合わせて $p \le 59$ を述べる一文を外した。直近に得た情報に寄りすぎるため（利用者の指摘）。その帰結は定理 1.1 の直後の文に残っている。

## 2027-01-01：第 4 回の独立監査（投稿直前の PDF）

- 利用者が手元で作った投稿直前の PDF（18 ページ、SHA-256 f48e97b6…）を、ノートを書いていない別のセッションが監査した。報告は `docs/audit_class_number_one_v4.md`、スクリプトと出力は `audit/class_number_one_v4/`。(A) 0 件、(B) 3 件、(C) 22 件。未公表の原稿との照合の表は、このリポジトリの報告からは外した。
- B1 を直した：§1.2 の `[Mil15, Theorem 1.8]` は arXiv 版の番号で、文献表の出版版では Theorem 7（`docs/literature.md` に記録がある。2026-12-25 に §1.2 を文章に書き直したときに入った誤り）。英日両版。
- B2（利用者の PDF で [Uek26b] の URL がはみ出す）は利用者の手元のコンパイルの問題、B3（公開リポジトリの草稿の記述）は投稿する版を公開するときの作業。(C) は利用者の判断を待つ。
- 利用者の判断：文献の確認は今の範囲で足りる。長い計算はやり直さない。
- 第 4 回の監査の (C) を、利用者の指示で一通り反映した（英日両版と、利用者の投稿用の tex）。入れたもの：C3（23 次は "second proof" にそろえ、§7 の最初の文に $h(k_{23})=1$ も得られることを書いた）、C4（注意 4.13 への参照の文と、大きなファイルがリリースにあること）、C5 の (ii)（[GS26, Section 1] は $p^n\in\{2,2^2\}$ だけ）、C6、C7（"mainly by lattice reduction"）、C8、C9、C10、C11、C12、C13、C14、C15、C19、C20 の (ii)（英語版に pdftitle）、C21 の (i) と (iii)。文献 [Mil14a] に suppl. A を足した（C18）。
- 入れなかったもの：C1（要旨は利用者と決めた形）、C2（"with the certificate in [Cha26]" は Chakkour 氏の提案の言い方）、C5 の (i)（"cf." は利用者の指定）、C16（期間。作業は UTC では 12 月 31 日）、C17、C20 の (i)、C21 の (ii) と (iv)、C22。
- 利用者の投稿用の tex には、1 行目に `\pdfoutput=1`（arXiv が pdfLaTeX を使うため。ドライバーなしの latex では [Uek26b] の URL が 71 pt はみ出す）と `\PassOptionsToPackage{hyphens}{url}` を入れ、`\end{document}` の後ろの Editorial notes を消した（arXiv ではソースが公開されるため）。
- 英語の言い回しを見直した（利用者の指摘："used one at a time" は数学の論文で見ない）。§4.1 と §4.2 の題名を "Settling split primes one by one"、"Settling split primes by linear algebra" にした。ほかに 28 か所：floating-point、a criterion involving、facts about、used simultaneously、$A$-module structure、has determinant、Euler's constant、Dedekind's formula、Dirichlet's unit theorem、Hecke's theorem、interchanging、shift the line of integration、justified、left-hand / right-hand side、statement about、applications of など。内容は変えていないので、日本語版は変えていない。"the inequality of Miller"、"the identity of Friedman" はそのまま。
- 利用者の投稿用の tex では、`\end{document}` の後ろの Editorial notes を戻した（利用者の意図）。
- 利用者の指示で、名前のついた結果を所有格の形にそろえた（Miller's inequality、Friedman's identity、Masley's rank corollary、a Hadamard-type bound。§5.1、§5.2 の題名とキーワードも）。"a theorem of Iwasawa" のような不定冠詞の形と、"the theorem of Chakkour and Kim" はそのまま。
- 表 2 を命題 4.11 の前に移した（証明の (a) と (b) の間に入っていたため）。英語版。
- 謝辞に研究費の文を入れた："The author is partially supported by JSPS KAKENHI Grant Number JP23K12969."（文面と番号は arXiv:2604.09469 の謝辞による）。英日両版。
- 2027-01-01（JST）：公開リポジトリ class-number-one をリリース v1.0.0 として公開し（commit 289bc9b、利用者の操作）、Zenodo で DOI 10.5281/zenodo.25841901 を得た。文献 [Uek26b] に版と DOI を入れた。研究費の文は "The author has been partially supported by …" に直した（JSPS の推奨の形、利用者の指示）。arXiv に上げる tex と bbl の写しを `paper/arxiv_v1/` に置いた。
