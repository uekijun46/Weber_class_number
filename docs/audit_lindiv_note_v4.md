# 独立監査：ノート `paper/lindiv.tex` 第 4 稿（英語版）と `paper/lindiv_ja.tex`（日本語版）

日付：2026-12-12。監査者は、ノート、第 3 稿の監査、文献の確認のどれも書いていない別の Claude。対象はブランチ `weekend/lindiv-v4` の commit 5f0334c（英語版 21 ページ、日本語版 28 ページ）。第 3 稿は c417b3b（= 3c39036 のノート）。作業は worktree `/home/user/wt/Lx`、ブランチ `weekend/audit-lindiv-v4`。ノート、`lindiv/` のプログラム、証明書ファイルは変更していない。GitHub Actions は起動していない。新しく作ったのは、この報告と `audit/lindiv_note_v4/`（監査側のスクリプトと出力）、`docs/weekend_tasks.md` の「結果」への追記だけ。

監査側のスクリプトは `lindiv/` のプログラムも以前の監査のスクリプトも import しない（`thr_v4.py` だけは同じディレクトリの `m_check_v4.py` から読まれる）。証明書ファイルと `lindiv/hh09_compare/sstar_out.txt` はデータとして読むだけ。検査は `assert` を使わず、失敗を数えて出力する。浮動小数（mpmath、倍精度）の結果は数値の確認であって、証明ではない。

番号はノートの番号（コンパイルした `.aux` で確かめた）：補題 2.2（`lem:U`）、補題 2.3（`lem:Uprime`）、定理 4.4（`thm:large5`）、定理 4.5（`thm:large5prime`）、補題 4.10、注意 4.17（`rem:HH`）、§6.2（`subsec:programs`）。行番号は 5f0334c の `paper/lindiv.tex`。

読んだ原典：Horie–Horie, Tohoku Math. J. 61 (2009)（以下 HH09。アップロードされた PDF の pp. 551–553、555–560、564–565、568、570）、Horie–Horie, Proc. Japan Acad. 85 (2009)（以下 HH09b。pp. 155–156）、Dropbox の `fetch` で本文のテキスト：Horie–Horie, J. Math. Soc. Japan 64 (2012)（以下 HH12。全文）、Fukuda–Komatsu, Experiment. Math. 18 (2009)（以下 FK09。全文）、Horie, Proc. Japan Acad. 81 (2005)（以下 Ho05。全文）、Morisawa, Tokyo J. Math. 32 (2009)（以下 Mo09。全文）。Dropbox のフォルダのほかのファイルは開いていない。`download_link` は使っていない。

## 0. 結論

- **(A) 主張を壊す誤り：なし。** 第 3 稿から第 4 稿への差分（`paper/`、`lindiv/`、`docs/lindiv_v4_changes.md`）を 1 行ずつ読んだ。数学の主張（定理 A、B とその証明）は変わっておらず、書き直された証明（補題 2.2 の証明、補題 4.10 の第 3 段）にも穴はない。
- **定理 4.5 を残すことは、今の証明には必要。** 監査側の自前の計算（§3）で、Lemma 3 から出る閾値は、$|S^*|$ の正確な値（$|S^*|=5^s-f+1$。§2.1 で監査側が導いた）を使っても、2,939 個の素数のうち 2,934 個で $n_5(\ell)$ より 1〜10 layer 大きい。$p=5$ では $M$ も定義から正確に決まるので、Lemma 3 と $M$ の定義からこれ以上よい閾値は出ない。証明書は $n<n_5(\ell)$ の layer しか扱わない（$\ell<10^6$ の 417 個は証明書ファイルで確かめた）。
- **(B) 直しが要る：1 件。**
  - B1. 注意 4.17 の「$p=13$ では $3$ から $7$ 小さい」は誤り。比較のプログラム `lindiv/hh09_compare/thr2.py` が、$p=13$ で HH09 の $V$ とは違う集合を使っている。HH09 の定義どおりの $V$ では、差は $2$ から $6$（監査側の整数の計算で、$M$ の上界と下界の両方から同じ範囲）。
- **(C) 軽い注意：9 件**（§1.2）。
- 第 3 稿の監査の (B) 3 件は正しく直っている。(C) は 10 件が直り、直っていない C6 の一部と C7 は理由が書かれていて妥当（§4）。
- 新しく入った文献の記述は、B1 を除き原典と合う（§2）。
- 日本語版：数式、ラベル、引用、文献、定理類の並び、表の数は英語版と一致。新しい段落を 1 文ずつ比べ、英語版より強い訳は見つからなかった。B1 の数は日本語版にも同じ形である（l.896）。
- コンパイル：英語版 21 ページ、日本語版 28 ページ、どちらも警告なし。commit された 2 個の PDF は、tex から作り直した PDF とテキストが 1 行も違わない（§6）。

## 1. 指摘

### 1.1 (B)

#### B1. 注意 4.17 の $p=13$ の差の範囲（l.878。日本語版 l.896）

ノートの文：「For $p\in\{7,11,13\}$, their bound is better than ours: the integer is smaller than $n_p(\ell)$ by $2$ to $4$ for $p=7$, by $2$ to $6$ for $p=11$, and by $3$ to $7$ for $p=13$.」

原因：HH09 p. 555 の $V$ は、$(p-1)/2=g_1\cdots g_v$（$g_i$ は互いに素な素数冪）として $e^{\pi iz_1/g_1}\cdots e^{\pi iz_v/g_v}$（$0\le z_i<g_i$）全体である（HH12 p. 1073 も同じ）。$p=13$ では $6=2\cdot3$ なので $V=\{i^{z_1}e^{\pi iz_2/3}\}=\{\zeta_{12}^e: e\in\{0,2,3,4,5,7\}\}$。`thr2.py` の `Vexp(13)` は `[0,3,4,7,8,11]`、つまり $e^{2\pi iz_2/3}$ を使っていて、これは HH09 の $V$ ではない（$\langle\zeta_{12}\rangle/\langle-1\rangle$ の別の代表系）。$M$ は $V$ に依存し、Lemma 3 は HH09 の $V$ で定義した $M$ について述べている。

監査側の計算（`thr_v4.py`、`thr_v4.out`。$\ell<2\cdot10^5$ の全素数、整数の計算）：$p=11,13$ では、$M$ を 2 通りに押さえた。下界 $L$ は箱 $\{0,\dots,T\}^V$ の頂点での $|\mathfrak N(\cdot)|$ の最大（整数）、上界 $U$ は共役の対ごとの $|\sigma_k(\cdot)|^2$ の頂点での最大の積（$\mathbb{Q}(\sqrt5)$、$\mathbb{Q}(\sqrt3)$ での厳密な比較）。$L\le M\le U$ なので、$n_p(\ell)-n_{\mathrm{HH}}(\ell)$ の真の値は「$U$ による差」と「$L$ による差」の間にある。

| | $U$ による差（$U\ge M$） | $L$ による差（$L\le M$） |
|---|---|---|
| $p=13$、HH09 の $V$ | 2: 3,433、3: 8,473、4: 527、5: 3,327、6: 2,222 | 2: 1,301、3: 9,588、4: 1,544、5: 2,166、6: 3,383 |
| $p=13$、`thr2.py` の $V$ | 3: 4,652、4: 7,698、5: 83、6: 4,342、7: 1,207（`thr2_out.txt` と一致） | — |

HH09 の $V$ では、$L$ による差が 2 の素数は真の差も 2、$U$ による差が 6 の素数は真の差も 6 なので、**真の範囲はちょうど $2$ から $6$**。`thr2.py` の $V$ を使うと `thr2_out.txt` の数がそのまま再現されるので、食い違いの原因は $V$ だけである。

主張への影響：なし（定理 A、B は Lemma 3 によらない。注意自身がそう書いている）。直し：l.878 の「$3$ to $7$ for $p=13$」を「$2$ to $6$ for $p=13$」に、日本語版 l.896 も同じに。`thr2.py` の `Vexp(13)` を `[0,2,3,4,5,7]` に直して出力を作り直す。同じ数は `docs/lindiv_v4_changes.md` §4、`docs/literature.md`（ブランチ `weekend/literature` の 2026-12-11 の節の「$p=13$：$+3$〜$+7$」）、`CLAUDE.md` の「2〜7 layer」にもある（`CLAUDE.md` の次の作業の欄は「2〜6 layer」になる）。Theorem 1 の上界による差（$1$ から $5$）は $V$ によらないので、そのままでよい（監査側でも 1: 2,681、2: 8,918、3: 834、4: 2,938、5: 2,611 で一致）。

### 1.2 (C)

- **C1（l.875–878、$p=11$）.** 「We then bounded $M$ from its definition and computed the least integer $n\ge2s-1$ to which their lemma applies」の整数は、$M$ の上界 $U$ から計算したもので、Lemma 3 が使える最小の整数の上界である。$p=11$ では、下界 $L$ による差は $3$ から $7$（3: 3,347、4: 7,760、5: 325、6: 5,763、7: 787）で、真の範囲は $2$〜$7$ のどこか。監査側の確認では $M=L$ らしい：$T\le6$（$p=11$）、$T\le4$（$p=13$）で箱の全点を調べると $M=L$（`m_check_v4.out`。終結式による整数の計算）、実数の立方体 $[0,1]^V$ でのノルムの形式の最大も局所探索で頂点の値と一致（浮動小数、数値の確認だけ）。その場合 $p=11$ の差は $3$ から $7$ で、ノートの「$2$ to $6$」は Horie–Horie の側に不利な（安全な）向きの数になる。文を「Since we used an upper bound for $M$, the integer is an upper bound for the least integer to which their lemma applies」のようにするか、$p=11$ も「$2$ to $6$ or more」とするとよい。
- **C2（l.561）.** 「for these primes it gives a larger bound than $n_5(\ell)$」は、注意 4.17 の除外（$\ell\in\{3,11,13,17\}$）と合わない。「for all but four of these primes」とする。なお $|S^*|$ の正確な値 $5^s-f+1$ を使うと、等しくなるか小さくなる素数は $\ell=3,11,13,17,19$ の 5 個（§3）。注意の文は「$|S^*|\le5^s$ から従う限界」と明記しているので誤りではない。
- **C3（注意 4.17 の $|S^*|$）.** $|S^*|=p^s-f+1$ はすべての $s$ で成り立つ（§2.1。監査側の導出で、原典には $s=1$ の場合しかない）。比較で「$s\le2$（$p=5$ では $s\le3$）は定義から、ほかは $|S^*|\le p^s$」としている部分は、この値に替えられる。替えても数はほとんど変わらない（$\ell<2\cdot10^5$ で $p=5$ の 1 個、$p=7$ の 4 個、$p=11$ の 1 個の素数で差が 1 動くだけで、範囲は同じ。`thr_v4.out` の `exact` と `note`）。
- **C4（l.867）.** 「Their lemma needs no condition like $\ell-1>5^s(5^s-1)$.」は、文献の記録（`docs/literature.md`：「Lemma 3 の文の仮定は … だけ」、証明が引く [Horie, Tohoku Math. J. 57 (2005), Lemma 2] と [Horie, J. London Math. Soc. 66 (2002), Lemmas 5–7] は未読）より少し強い。原典でも Lemma 3 の文の仮定は「$\ell\mid h_n/h_{n-1}$」と「$p^{2\nu}\mid qp^n$」だけで（p. 557）、証明は「As [5, Lemma 2] shows under our hypothesis」と外部の補題を使う（同頁）。「The statement of their lemma contains no condition like …」とする方が記録に合う。定理 A、B はこの補題によらないので、主張には影響しない。
- **C5（l.888）.** 「uses the fact that a nonzero element of such an ideal has a large norm \cite[Lemma~2]{HH09}」：この事実が使われるのは Lemma 2 の証明の中（p. 557：$\mathfrak N(\sum\psi(\varepsilon)\varepsilon-1)\equiv0\pmod{qp^{n-\nu}}$ と $M<qp^{n-\nu}$ から $0$）で、Lemma 2 の主張そのものは合同式の条件の同値である。「\cite[proof of Lemma~2]{HH09}」とする。
- **C6（l.1271）.** 「due to … Horie and Horie for $3\le p\le23$; see … \cite[p.~155]{HH09b}」：HH09b p. 155 は「We have shown in [1–4]」としていて、[1]（Horie 2002）と [2]（Ho05）は堀江の単著である（$p=23$ は HH09b 自身の Theorem）。「see」付きの帰属なので誤りではないが、「Horie and Horie」とまとめるのは粗い。
- **C7（補題 2.2 の証明、l.274）.** 「The image of $C_n$ in this module is a proper $\mathcal{O}_i$-submodule」の理由（テンソル積の右完全性と、直前の文の $(E_n/C_n)\otimes\mathcal{O}_i\ne0$）が書かれていない。また $(E_n/\{\pm1\})\otimes_{\mathbb{Z}_\ell[G]}\mathcal{O}_i$ は、$\mathbb{Z}$ 加群を $\mathbb{Z}_\ell$ 倍してから $\mathbb{Z}_\ell[G]$ 上でテンソルする、という暗黙の段を含む（第 3 稿からある書き方）。議論は正しい（§5.1）。
- **C8（補題 4.10 の第 3 段、l.689–690）.** 「the square of the distance from $t$ to this point」の「this point」は $r$ とともに変わる。順序を固定すれば点は $m+\sum_{i\in I}e_i$（$I$ は固定した $k$ 個の添字）で、距離の 2 乗は $\sum_{i\in I}(1-r_i)^2+\sum_{i\notin I}r_i^2$ と書ける。この式を書くと凸性が一目で分かる。$0\le r_i<1$ も集合の条件に入れる。結論 $k(5-k)/5$ は正しい（§5.2）。
- **C9（英文の書き方）.** (a) l.868「It does not replace \cref{thm:large5prime}, however.」は文末の however で、確定が遅い。「However, it does not replace …」。(b) l.856「They show $|S^*|\le p^s$ … and $M<\dots$ \cite{…}, \cite{…}.」は 1 文に引用が 3 個並び、どの引用がどの主張かを読み手が対応させる必要がある。2 文に分けるとよい。(c) l.171 の新しい文（「…: an explicit bound for the large layers \cite{…} and a computation with cyclotomic units for the other layers \cite{…}; see also \cite{FK3}.」）は、コロンとセミコロンが 1 文にある。2 文に分けると一直線に読める。(d) l.1111 以降の §6.2 の段落と §9 の書き直しは、1 文 1 事項で、方針に反する箇所は見つからなかった。ダッシュ、独自マクロ、英綴りの混入はない（新しい部分を目で見た範囲）。

## 2. 新しく入った文献の記述と原典

### 2.1 注意 4.17 の各文

| ノートの文 | 原典 | 結果 |
|---|---|---|
| Lemma 3：すべての奇素数 $p$、すべての素数 $\ell\ne p$ で、$\ell\mid h_n/h_{n-1}$、$n\ge2s-1$ なら $p^{n+1-s}\le M$ | HH09 p. 557 の Lemma 3（仮定は「$l$ divides $h_n/h_{n-1}$」「$p^{2\nu}$ divides $qp^n$」、結論 $qp^{n-\nu}\le M$）、$q=p$（p. 551）、$\ell$ は $p$ と異なる任意の素数（p. 551） | 一致（$p$ 奇素数で $p^{2\nu}\mid p^{n+1}\iff n\ge2\nu-1$）。外部の補題の注意は C4 |
| $\nu$ は $s$ | HH09 p. 551（$F\subseteq\mathbb{Q}(\xi_\nu)$、$[\mathbb{Q}(\xi_\nu):F]\mid\varphi(q)$）、HH12 p. 1072（$l^{p-1}\equiv1\pmod{p^\nu}$、$\not\equiv\pmod{p^{\nu+1}}$） | 一致（監査側の確認：$F$ は $\overline{\langle\ell\rangle}\supseteq1+p^s\mathbb{Z}_p$ の固定体なので $F\subseteq\mathbb{Q}(\xi_\nu)\iff\nu\ge s$、そのとき $[\mathbb{Q}(\xi_\nu):F]=fp^{\nu-s}$ が $p-1$ を割るのは $\nu=s$ のときだけ） |
| $M$ は p. 556 で $S^*$ を使って定義、$S^*$ は $\mathbb{Q}(\zeta_{p^s})$ での $\ell$ の分解体の整数環から定義（pp. 551–552） | HH09 p. 551（$F$ は $\boldsymbol P_\infty/\mathbb{Q}$ での分解体、$\mathfrak O$ はその整数環、$S$）、p. 552（$S^*$）、p. 556（$\Phi$ は $V$ から $\{0,\dots,|S^*|l\}$ への写像、$M=\max|\mathfrak N(\sum\psi(\delta)\delta-1)|$） | 一致（$F\subseteq\mathbb{Q}(\zeta_{p^s})$ なので、$\boldsymbol P_\infty$ での分解体と $\mathbb{Q}(\zeta_{p^s})$ での分解体は同じ） |
| $|S^*|\le p^s$ | HH09 p. 552「$0<|S^*|\le p^\nu$」 | 一致 |
| $M<((p-1)|S^*|\ell/2)^{\varphi(p-1)}$ | HH09 p. 560（Theorem 1 の証明）、HH12 Lemma 3（p. 1080、証明 pp. 1080–1081） | 一致 |
| $s=1$ なら $|S^*|=p+1-f$ | HH12 Lemma 4（p. 1081）：$\nu=1$ なら $|S^*|=p+1-(p-1)/[F:\mathbb{Q}]$、直前に「$(p-1)/d$ is the order of $l$ modulo $p$」 | 一致。HH12 は $\ell$ 奇素数を仮定（p. 1071）。ノートの $\ell$ は奇素数 |
| $p=5$ で $M<2|S^*|^2\ell^2$ | $V=\{1,i\}$（HH09 p. 555、p. 565）、$\mathfrak N=(\psi(1)-1)^2+\psi(i)^2$（p. 565） | 監査側の計算：凸なので最大は頂点で、$M=\max((T-1)^2,1)+T^2$（$T=|S^*|\ell\ge2$）$<2T^2$。正しい |
| $p=5$、$f=2$ に追加の条件なしで使っている（p. 565） | HH09 p. 565：$F=\mathbb{Q}(\sqrt5)$（$\ell\equiv4,9,14,19\pmod{25}$）、$|S^*|=4$、$M<32l^2$、「Lemma 3 (or [6, Lemma 8]) shows that $5^n<32l^2$」 | 一致 |
| $s=1$ で $5^n\ge50\ell^2$、$32\ell^2$、$8\ell^2$（$f=1,2,4$） | $|S^*|=5,4,2$ と上の 2 行 | 正しい（$2\cdot25$、$2\cdot16$、$2\cdot4$） |
| ノートの限界はおおよそ $5^n\ge40\ell^2$ | $n_5$ の定義（l.456）で $s=1$ | 正しい |
| $s\ge2$、$|S^*|\le5^s$ で、彼らの条件は $5^{n+1-3s}\ge2\ell^2$ から従い、ノートは $5^{n+1-2s}\ge8\ell^2$、約 $s-1$ layer | 式の比較：差は $s-\log_54\approx s-0.86$ | 正しい（「約」の範囲） |
| 証明の違い（被覆半径とノルム） | HH09 p. 556–557（Lemma 2 の証明） | 内容は合う。引用の位置は C5 |

**$S^*$ の監査側の確認（`sstar_v4.py`、`sstar_v4.out`）。** $S$ と $S^*$ は格子の台（係数が 0 でない添字の集合）で定義されるが、格子の台はその $\mathbb{Q}$ 上の張る空間の台と同じなので、整数環でなく $F$ そのものから決まる。監査側は 2 通りで計算した。

- 方法 A（定義どおり）：冪基底 $\xi^0,\dots,\xi^{\varphi(p^s)-1}$ の上での $\sigma_h-1$（$h\in H$、$H$ は $(\mathbb{Z}/p^s)^\times$ の位数 $f$ の部分群）の核を FLINT で求め、台の和集合を $S$、各基底ベクトルに $1-x^{p^{s-1}}$ を掛けたものの台の和集合を $S^*$ とする。
- 方法 B（閉じた形、監査側の導出）：$(1-x^q)\Phi_{p^s}(x)=1-x^{p^s}$（$q=p^{s-1}$）なので、$1-x^q$ を掛ける写像は $x^e$ の剰余を $x^e-x^{e+q}$ に送る。$F$ は軌道和 $\sum_{h\in H}\xi^{jh}$ で張られるから、$S^*=\{w\in\mathbb{Z}/p^s: w-q\notin wH\}$。$h\ne1$ なら $1-h$ は単数なので、$S^*=\mathbb{Z}/p^s\setminus\{q(1-h)^{-1}: h\in H,\ h\ne1\}$、$|S^*|=p^s-f+1$。

結果：$(p,s,f)$ の 36 通り（$p=3$ の $s\le3$、$p=5$ の $s\le4$、$p=7,11,13$ の $s\le2$）で A と B が一致し、核の階数は $[F:\mathbb{Q}]$。HH09 の例（p. 562：$p=3$、$\nu=2$、$S^*=\{0,1,2,3,4,5,7,8\}$。p. 565：$|S^*|=4$。pp. 568、570：$p=7$、$F=\mathbb{Q}(\sqrt{-7})$、$S^*=\{0,1,3,4,5\}$）と一致。HH12 Lemma 4 を $p\le23$ の全部の $f$ で確かめた。`sstar_out.txt` の 38 行の $|S|$、$|S^*|$ と全部一致。失敗 0。

### 2.2 そのほかの文献の記述

| ノートの記述 | 原典 | 結果 |
|---|---|---|
| §1：FK09 の Theorem 1.2（大きい layer の明示的な限界）と Lemma 3.1（円単数の計算） | FK09 p. 214 Theorem 1.2（$\ell\nmid h(\Omega_m)$ なら全 $n$ で $\ell\nmid h(\Omega_n)$、$m$ は明示的）、p. 216 Lemma 3.1（$p\equiv1\pmod{2^{n+2}\ell}$ の素数での円単数の判定、Aoki–Fukuda の Lemma 1 の特別な場合） | 一致 |
| §1：Mo09 の Theorem 2 と Lemma 4（$p=3$） | Mo09 p. 549 Theorem 2（$\ell\ge5$、$m_\ell$ は明示的）、p. 553 Lemma 4（$p\equiv1\pmod{3^{n+1}\ell}$ での判定） | 一致 |
| §2：同じ種類の判定が FK09 Lemma 3.1、Mo09 Lemma 4 | 上のとおり | 一致 |
| §8 (3)：Ho05 の Propositions 1、2（$p=5,7$） | Ho05 p. 42 Proposition 1（$p=5$、$\ell$ が $\bmod25$ の原始根なら自明）、p. 43 Proposition 2（$p=7$、$\bmod49$） | 一致 |
| §8 (3)：HH09b p. 155 | HH09b p. 155：「$\ell$ が $\bmod p^2$ の原始根で、$p\le19$ または $\ell>\frac32(p-1)\varphi(p-1)\log_2(p\log p)$ なら自明」を [1–4] の結果とし、Theorem で $p=23$ | 一致（帰属の粗さは C6） |
| §8 (3)：HH12 と HH09b に $p=11,13$、$f\ne p-1$ の結果はない | HH12 は判定法（Theorem 1–3）と個別の $\ell\le13$（Propositions 1–5、pp. 1086–1088）、HH09b は $p=23$ | 一致（読んだ範囲で見つからない） |
| 文献表の 3 項目（FK09、HH09b、Mo09） | 各論文の第 1 頁 | 巻、年、頁は一致 |
| §8 (2)：$\ell\le13$、$p\le101$ は HH12 | HH12 の要旨と Propositions 1–5 | 一致 |

## 3. 定理 4.5 を残した理由の計算し直し（`hh_gap5_v4.py`、`hh_gap5_v4.out`）

素数は監査側のふるいで作った（sympy も `lindiv/` も使わない）。$s,f$、$n_5(\ell)$（l.456 の定義）、$n_{\mathrm{HH}}$（$5^{n+1-s}>M$ をみたす最小の $n\ge\max(2s-1,1)$、$M=\max((T-1)^2,1)+T^2$）はすべて整数の計算。所要 5 秒。

- 対象：$\ell<10^8$、$\ell\ne5$、$\ell-1\le5^s(5^s-1)$ の素数 **2,939 個**（$\ell<10^6$ が 417、$10^6$〜$10^7$ が 926、$10^7$〜$10^8$ が 1,596。ノートの数と一致）。
- (a) $|S^*|=5^s$（ノートの計算と同じ条件）：$n_{\mathrm{HH}}-n_5$ は 0 が 4（$\ell=3,11,13,17$）、1 が 14、2 が 53、3 が 182、4 が 751、5 が 1,335、6 が 480、7 が 98、8 が 19、9 が 2、10 が 1。`gap5_out.txt` と完全に一致。ノートの「$\{3,11,13,17\}$ を除いて 1〜10 layer 大きい」は正しい。
- (b) $|S^*|=5^s-f+1$（正確な値。§2.1）：$-1$ が 3（$\ell=3,13,17$）、0 が 2（$\ell=11,19$）、1 が 17、2 が 51、3 が 181、4 が 751、5 が 1,334、6 が 480、7 が 98、8 が 19、9 が 2、10 が 1。$s\ge2$ の素数は全部 1 以上。**$p=5$ では $M$ がこの式で正確に決まるので、これが Lemma 3 と $M$ の定義から出る最良の閾値である。** Lemma 3 だけで $n\ge n_5(\ell)$ を覆えるのは 5 個の素数だけで、残りの 2,934 個では $n_5(\ell)\le n<n_{\mathrm{HH}}(\ell)$ の 1〜10 個の layer が残る。
- (c) Theorem 1 の証明の上界 $M<(2|S^*|\ell)^2$：$|S^*|=5^s$ なら 0 が $\ell=11$ だけ、ほかは 1〜10（`lindiv_v4_changes.md` §3 と一致）。
- 証明書がそれらの layer を覆っていないこと：$\ell<10^6$ の 417 個は `lindiv/out/u_0.txt`、`u_1.txt` の行の `top` が全部 $n_5(\ell)$ に等しく（食い違い 0）、412 個で `top`$<n_{\mathrm{HH}}$（(b) の値）。$\ell\ge10^6$ の証明書はリポジトリにないが、行の形式（$R\equiv1\pmod{2\ell p^{n_c}}$、配置は $n_c\le n<n_p$）と検査器の条件 $n_c\le n_p$（§6.2）から、$n\ge n_p(\ell)$ の layer は設計上扱われない。

したがって、定理 4.5 を Lemma 3 の引用に置き換えるには、$n_5(\ell)\le n<n_{\mathrm{HH}}(\ell)$ の layer を扱う追加の計算が要る、という第 4 稿の判断（`lindiv_v4_changes.md` §3）は正しい。

## 4. 第 3 稿の監査の指摘の扱い

| 指摘 | 第 4 稿 | 判定 |
|---|---|---|
| B1（例外の layer の扱い） | l.292 の文を削り §6.2 へ。§6.2 に $s\ge3$／$s\le2$、$p\in\{11,13\}$／$\{5,7\}$、`units2.py` の範囲を書いた | `units3.py` の `certify`（l.245–301：`use_gcd = s >= 3`、`if not ok and p >= 11` で同じ $R$ の gcd、失敗した layer は `rest` に残して次の $R=1+k\cdot2\ell p^{\text{top}}$）、`units2.py` の `certify`（l.124–156：全 layer で離散対数による gcd）、`cert_gen.py`（`certify(p, ell, top=nc)`）と一致。2 番目の素数が同じ合同式と同じ $z$ の規則で使われることも一致。補足：行の $R$ は `line()` で「最も多く使われた $R$」として書かれるが、リポジトリの証明書ファイル（1,027,714 行、例外の項 345 個）では例外の素数は全部 $R$ より大きく、$R$ は常に最初に試した素数だった（監査側の集計）。 |
| B2（序の限定） | 「to the extent that is described in Section 9. That section also states what was not checked.」 | 直っている |
| B3（§9 の 3 か所） | §9 の書き直し | `docs/audit_cert.md` l.144、l.204（35 行、792 個）、`docs/audit_big.md` l.15–18、l.149–150（著者が 3 区間を作り直し、監査者が SHA-256 を比べ 250 行を作り直した）、`docs/audit_lindiv_p11_p13_1e7.md` l.25、l.140（184 個）、`docs/audit_cert_p5_1e8.md` §0（3 区間、全 layer）と一致 |
| §9「This note」「$(2,2)$」の更新 | 第 3 稿の監査の結論と 9,531 行・251,404 個・失敗 0 | 第 3 稿の監査報告 §0、§6 と一致 |
| C1 | 行の列を直した | 一致 |
| C2 | 要旨 | 直っている |
| C3 | 序と §8 (2) | 直っている（HH12 の $\ell\le13$ と整合） |
| C4 | 補題 4.10 第 3 段 | 正しい（書き方は C8） |
| C5 | 補題 2.2 の前と証明 | 正しい（§5.1、残りの暗黙の段は C7） |
| C6、C7 | 一部・未対応、理由あり | 妥当 |
| C8 | 注意 4.17 に $p=5$、$s\ge2$ | 正しい（§2.1） |
| C9 | 「$6\le n_c(\ell)-2s\le10$、$p=7$ の 1 個を除く」 | `docs/audit_cert.md` l.164（6〜10）、`docs/audit_cert_p7.md` l.172（6〜10 と $\ell=3376853$ の 26）と一致 |
| C10、C11、C12 | 直した | 一致 |

## 5. 書き直された証明

### 5.1 補題 2.2 の前と証明（C5 の直し）

- $\Phi_{p^n}(X)=\Phi_{p^r}(X^{p^{n-r}})$、各 $P_i(X^{p^{n-r}})$ が既約である理由（根は原始 $p^n$ 乗根で、$\Phi_{p^n}$ の既約因子の次数はすべて $p^n$ を法とする $\ell$ の位数 $=p^{n-r}\deg P_i$）：正しい（$p$ 奇素数、$r=\min(n,s)$、$s\ge1$ で、$p^n$ を法とする位数は $p^{n-r}$ と $p^r$ を法とする位数の積）。
- $(E_n/\{\pm1\})\otimes\mathcal{O}_i$ が階数 1 の自由加群：$\mathcal{O}_i$ は $\mathbb{Z}_\ell[G]/(N_G)$ の直積因子（$n\ge1$）なので、補題 2.1(2) から従う。正しい。
- $C_n$ の像が真の部分加群なら $\ell$ 倍に含まれる（離散付値環上の階数 1 の自由加群）。$\eta_n$ の $\mathcal{O}_i/\ell\mathcal{O}_i$ 成分は 0。$q_i(\tau)=q_i(X^{p^{n-r}})=(X^{p^n}-1)/P_i(X^{p^{n-r}})$ は他の因子の上で 0。$E_n/\pm E_n^\ell$ が成分の直和なので、$q_i(\tau)\eta_n$ はどの成分でも 0。正しい。旧文の「この因子の上では全単射」は要らない、という変更点の一覧の判断も正しい。

### 5.2 補題 4.10 の第 3 段（C4 の直し）

順序を固定すると、$\{1\ge r_{(1)}\ge\dots\ge r_{(5)}\ge0,\ \sum r_i=k\}$ の頂点は、順序の単体の辺 $v_a v_b$（$a\le k\le b$、$v_j=(1^j,0^{5-j})$）と超平面の交点で、そこでの距離の 2 乗は $(k-a)(b-k)/(b-a)$。最大は $a=0$、$b=5$ の $k(5-k)/5\le6/5$。ノートの結論と一致（「単体」でなく「多面体」と書いた理由も正しい）。

## 6. 日本語版、コンパイル、PDF

- 機械的な比較（第 3 稿の監査のスクリプト `compare_ja3.py` を /tmp に写して第 3 稿と第 4 稿にかけ、出力を比べた）：ラベル 49、`\cref` 169（集合として一致。第 3 稿の C12 の差は消えた）、`\cite` 66、文献 23、`\cite` の注 34、定理類の環境 45 の並び、表 1〜3 の数が一致。数式の列の差は、第 3 稿からある語順・地の文との書き分けによるものと、$Y^{a}\to Y^{k}$ の両方への反映だけ。「層」は使われていない。
- 通読：新しい段落（序の方法と検証、§2 の判定の典拠、補題 2.2 の証明、定理 4.5 の後の文、補題 4.10 第 3 段、注意 4.17、§5 の $n_c$ の文、§6.2、§8、§9）を英語版と 1 文ずつ比べた。英語版より強い訳は見つからなかった。B1 の数（l.896）と C2、C4 の文は日本語版にも同じ形である。
- コンパイル（/tmp/claude-0/Lx/build）：英語版 `latexmk -pdf` で 21 ページ、日本語版 `lualatex` 3 回で 28 ページ。どちらの `.log` にも警告（未定義の参照、overfull/underfull、hyperref、フォント）はない。
- commit された PDF：`paper/lindiv.pdf`、`paper/lindiv_ja.pdf` と作り直した PDF を `pdftotext -layout` で比べ、どちらも差 0 行。ページ数も一致。

## 7. 比較の数の計算し直し（`thr_v4.py`、`thr_v4.out`、`m_check_v4.py`、`m_check_v4.out`）

$\ell<2\cdot10^5$ の全素数（各 $p$ で 17,982 個）。$n_p(\ell)$ はノートの定義（l.456、568、641、756）から整数で。$|S^*|$ は「exact」（$p^s-f+1$）と「note」（ノートの条件）の 2 通り。$M$ は $p=5,7$ では頂点での最大（凸なので正確。$p=7$ は $|X+Y\omega|^2=X^2+XY+Y^2$、HH09 p. 568 の式と同じ）、$p=11,13$ では §1.1 の $L$ と $U$。所要 43 秒。

| | ノートの文 | 監査側（note の条件） | 監査側（exact） |
|---|---|---|---|
| $p=5$、$s=1$ | 差は高々 1 | $(1,1)$：$-1,0$、$(1,2)$：$0,1$、$(1,4)$：$1$ | 同じ |
| $p=5$、$s\ge2$ | 1〜5 大きい、23 個は等しい | $(2,4)$ の 23 個が 0、ほかは $-1$〜$-5$ | 同じ（$s\ge3$ の 1 個が $-4$ から $-3$ へ） |
| $p=7$ | 2〜4 | 2: 5,815、3: 8,563、4: 3,604 | 2: 5,811、3: 8,567、4: 3,604 |
| $p=11$ | 2〜6 | $U$：2〜6、$L$：3〜7 | 同じ（C1） |
| $p=13$ | **3〜7** | **$U$：2〜6、$L$：2〜6**（B1） | 同じ |
| Theorem 1 の上界 | 1〜4、1〜5、1〜5 | 1〜4、1〜5、1〜5 | 同じ |

`thr2_out.txt` の $p=5,7,11$ の数は、監査側の note の条件の数と全部一致した。$p=13$ は、`thr2.py` の $V$ を使ったときだけ一致した。

`m_check_v4.py` での確認：$V$ を定義から作り直して `thr_v4.py` の $V$ と一致（$p=13$ で `thr2.py` の $V$ とは違う）。小さい $T$ で箱の全点を整数で調べ、$L\le M\le U$（実際には $M=L$）。大きい $T$ で $L$、$U$ を 50 桁の浮動小数と比べ、相対差 $10^{-30}$ 未満（数値の確認）。

## 8. 確かめていないこと

- Lemma 3 の証明が引く外部の補題（Horie, Tohoku Math. J. 57 (2005), Lemma 2。Horie, J. London Math. Soc. 66 (2002), Lemmas 5–7）。原典が手元になく、読んでいない。
- MO（Morisawa–Okazaki 2016）の Theorem 1.2(3) の帰属（原典を開いていない）。
- $p=11,13$ の真の $M$。下界と上界だけを整数で計算し、$M=L$ は小さい $T$ と数値の探索での観察にとどまる（C1）。
- $\ell\ge10^6$ の証明書（リポジトリにない）。§9 の記述は以前の監査報告と照合しただけ。
- 第 3 稿から変わっていない部分の証明の読み直し（第 3 稿の監査が全部を読んでいる）。今回は差分と、差分が触れる前後だけを読んだ。
- 日本語版の、差分以外の部分の 1 文ずつの対照。

## 9. ファイル（`audit/lindiv_note_v4/`）

| ファイル | 内容 |
|---|---|
| `sstar_v4.py` / `.out` | $S^*$ の定義どおりの計算と閉じた形 $|S^*|=p^s-f+1$ の照合、原典の例、HH12 Lemma 4、`sstar_out.txt` との比較 |
| `hh_gap5_v4.py` / `.out` | 2,939 個の素数での $n_{\mathrm{HH}}-n_5$（3 通りの $|S^*|$ と上界）、$\ell<10^6$ の証明書の `top` |
| `thr_v4.py` / `.out` | $\ell<2\cdot10^5$ の比較（$p=5,7,11,13$、HH09 の $V$ と `thr2.py` の $V$） |
| `m_check_v4.py` / `.out` | $V$ の定義、$M$ の全点探索（小さい $T$）、$L$、$U$ の浮動小数との比較、立方体での最大の数値探索 |

実行はリポジトリの根から：`python3 audit/lindiv_note_v4/sstar_v4.py`、`python3 audit/lindiv_note_v4/hh_gap5_v4.py 100000000`、`python3 audit/lindiv_note_v4/thr_v4.py 200000`、`python3 audit/lindiv_note_v4/m_check_v4.py`。
