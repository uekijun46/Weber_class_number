# ノート `paper/k125.tex`（$h(k_{5^3})=1$）第 2 稿の変更点（2026-12-12）

第 1 稿（be7d5a8、`paper/k125.tex` sha256 5189081c…）に対する独立監査 `docs/audit_k125_note.md`（ブランチ `weekend/audit-k125-note` の ab38f05：(A) 0 件、(B) 4 件、(C) 19 件）に従って直した。英語版を先に直し、日本語版 `paper/k125_ja.tex` を合わせた（数式、数値、番号は同じ）。第 2 稿の sha256 は commit を参照。第 2 稿は監査を受けていない。

番号は第 2 稿のもの。注意 3.10（浮動小数）を新しく入れたので、第 1 稿の注意 3.10（探索）は注意 3.11 になった。ほかの番号は変わらない。ページ数：英語版 20 ページ（第 1 稿 18）、日本語版 20 ページ（第 1 稿 19）。

## (B) 直しが要るもの：4 件とも直した

- **B1（浮動小数）。**
  - 序の「All computations … use exact integer arithmetic … Floating point numbers were used only to choose parameters, never in an inequality」を書き直した：検証器は 2 つの段階で整数行列の積を倍精度の浮動小数で計算する。ライブラリが積の各成分を成分の積の和として計算するという仮定のもとで、部分和はどれも絶対値 $2^{53}$ 未満の整数で丸めは起きない。それ以外では浮動小数は探索とパラメータの選択にだけ使い、証明の不等式には使っていない。
  - 注意 3.10 を新設：2 つの段階（ノルムの判定、$l$ を法とする値の計算）、倍精度が $2^{53}$ 以下の整数を正確に表すこと、仮定（`docs/audit_k125v.md` の C5 に記録されている「BLAS が古典的な内積で和を取る」）、和の順序によらず部分和の絶対値が項の絶対値の和以下であること（`det_np_n.py` の docstring の議論）、上界（ノルム判定では $\sum|a_i|\le7$、$l<2^{31}$ で $2^{34}$ 未満。`check_norms` の docstring の上界は $\sum|a_i|\le2^{21}$ で $2^{52}$ 未満。$l$ を法とする計算では $100\cdot(2^{30}-1)(2^{16}-1)<7.1\cdot10^{15}<2^{53}$、`docs/audit_k125v.md` §3）。記録にない理由（IEEE 754 の丸めの規則など）は書いていない。
  - 命題 3.8 の証明の「the program computes the norm exactly」を、実際の方法に書き直した：$|N(\alpha)|\le b^{125}$（$b=|c|+4\sum|a_i|$）、記された積 $P_\alpha\le b^{125}$ の確認、積が $2b^{125}$ を超える素数 $l\equiv1 \pmod{625}$、$l<2^{31}$ の組の各 $l$ を法として $N(\alpha)\equiv P_\alpha$（すべての $l$ で）または $\equiv-P_\alpha$（すべての $l$ で）を確かめ、両辺が $b^{125}$ 以下なので等しい（`span_fast_n.py` の `check_norms`、`norm_primes`）。
  - 第 9 節の第 1 の監査の項目にも「浮動小数による計算を正確にする上界」を確かめた対象として加えた（`docs/audit_k125v.md` §2、§3）。
- **B2（9 pairs）。** 第 9 節を「9 個の行列について、検証器の $|\mathrm{Nm}(\det C)|$ を、PARI を使う監査者の独立なプログラムの値と比べた。$A$ 上の大きさ 100 の行列（75663 桁）と $k_{3^4}$ の計算から取った 3 個の行列を含む。命題 3.8 の大きさ 313 の $C_0$、$C_1$ は含まれない」に直した（`docs/audit_k125v.md` 16 行）。
- **B3（Grantham–Smith の Section 4）。** 記録になく原典も確かめられないので、Section 4 の記述と、それに続く最大実部分体の議論（監査の C12）と「その原稿が $k_{5^3}$ を扱うかは分からない」を削った。第 8 節の一覧には「Grantham と Smith のプレプリント [GS26]」だけを残した（`docs/literature.md` 259 行の確認範囲のとおり）。
- **B4（[Yo]、[Gr]）。**
  - [Yo]：「Yoshizaki, preprint, arXiv:2211.15201.」記録（`docs/literature.md` 34、259 行）にあるのは姓（吉崎）と arXiv の識別子だけなので、名の頭文字と題名は書かない。本文は「The survey of Yoshizaki [Yo]」。
  - [Gr]：「G. Gras, HAL preprint hal-02935539.」記録（`docs/literature.md` 259 行）にあるのは hal-02935539 だけ。arXiv:2009.05278 と同じものかは記録から言えないので書かない。仮の題名「survey on Weber's class number problem」は削った。頭文字 G. は `docs/literature.md` 44、129 行の Gras の論文の著者名による（hal-02935539 の著者名そのものの記録ではない。下の「確認したい点」）。

## 作業 B で未解決だった 2 点

- **$T$ の 2 個の SHA-256（監査の C4）。** 第 7 節に両方を書いた：Actions の run が書いた `T.txt`（見出しと 10 進の素数のテキスト）d76f5cb7…、`det_np_n.py` が表示する 64 ビット整数の列としての同じ一覧 e46857c68e72cd5e500b718ba8a3cd0c5bf77c65d5dcac70273f244ecb9e5e8e（全桁は監査の `audit/k125_note/out/cert_check.txt` による。`k125data/CERT_README.md` には頭だけ）。第 1 稿の監査が同じ一覧から両方を計算したことも書いた。
- **van der Linden の Theorem 1 のページ（C16）。** 命題 2.2 の証明で [vdL82, Theorem 1, p. 694]。監査が原典で確かめた Theorems 6、8 のページ（p. 695）も第 2 節の命題 2.5 の前の文に入れた。

## (C) 軽い注意

| 番号 | 内容 | 対応 |
|---|---|---|
| C1 | $h(K)R(K)=2.37076309246444\ldots$ の省略記号 | 直した：「Arb は $h(K)R(K)$ を含む球を与え、中心は約 $2.37076309246444\cdot10^{125}$、半径は $5\cdot10^{110}$ 未満」。同じ形の $G_{\mathcal M}^\psi=6.19380474943\ldots$（命題 4.3）も同じ書き方にした（出力の球の中心の印字が丸めた値なので、省略記号の先頭の桁が真の値の桁とは限らない）。 |
| C2 | 注意 3.10（第 2 稿の 3.11）の除去の手順が不完全 | 直した：`span_export_n.py` の手順を順に書いた（$10^7$ より上の素数で他に現れないもの、完全分解する素因数のないもの、指数 >1 を除く。ガロア作用で同じになるものは 1 個だけ残す。他に現れない素数をもつ元と、他に現れない 2 個の素数を共有する 2 個の元の組の除去をくり返す）。探索と選別は証明に要らないことも書いた。 |
| C3 | luf3 の $R$ は厳密に最小とは限らない | 直した：$R\equiv1 \pmod{2\ell M}$ を小さい順に調べ、Pocklington（底 $a<200$）で素数と証明できた最初の $R$ を使う。最小の素数とは限らないが補題 5.1 はどの素数でもよい。「最初に使った $R$ で通った」。 |
| C4 | $T$ の 2 個のチェックサム | 上に書いたとおり。 |
| C5 | 補題 3.7(2) の 1 つ目の不等式は使われていない | 削った（$t_i$ の定義と証明の該当部分も）。 |
| C6 | 記号の衝突 | 同じ節の中の衝突を直した：分解体 $D_r\to Z_r$（判別式 $D$ と同じ節）、$H$ の元 $h\to\delta$（類数 $h$ と同じ節。第 5 節の $\delta\in H$ と揃う）、行列の成分 $c_{ij}\to\beta_{ij}$ と係数 $c\to c_b$（第 3 節の $c$、$c_b$、$c_j$）、多項式の変数 $t\to X$ と多項式 $m\to\mu$（$t(a)$ と同じ節）、第 4 節の $N$ を $125$ に（イデアルのノルム $N(\mathfrak a)$、$N_{\mathrm{far}}$ と同じ節）。節をまたぐもの（$s$、$\sigma$、$R$、$l$ と $\ell$、$x$、$A$、$n$、$U$、$g/G$、$L$）は直していない：同じ節の中では 1 つの意味で、出典（[k53]、[lindiv]、検証器）の記号と揃っているため。 |
| C7 | 1 つの語を複数の意味で使う | 直した：Friedman の「kernel」はやめ「family of identities」「the choice $\psi=1$, which gives the identity of Friedman」に（kernel は準同型の核だけに）。「residues modulo prime numbers」は「values modulo $l$」に（residue は留数と residue degree だけ）。「we fix」「fixed list」「is fixed」は「choose / always in the same order / uses one」に（fixed は固定体だけ）。「This covers」は「This includes」に（cover は区間で覆うことだけ）。ほかに気づいたもの：「acts as the identity」→「acts trivially」（identity は恒等式だけ）、「indices / supports」→「the set of $i$ with $a_i\ne0$」（index は部分加群の指数だけ）、「not part of the proof」「only a part」→ 言い換え（part は $\ell$-part だけ）、「even under GRH」→「with or without GRH」（even は偶多項式だけ）、「command line」「line of comment」→ 言い換え（line は積分路だけ）、「means」→「implies」（mean は平均だけ）、「linear program」→「numerical optimization」（program はプログラムだけ）、「the trace form」→「the formula for $t(a)$」、「classified」→「divided」、「arguments」→「input / proofs」。日本語版も対応する語を直した（「核を取り替えた」→「恒等式の族」、「剰余」→「値」、「固定する」→「選び、以後変えない」など）。 |
| C8 | [Ue] Section 8 は GRH の節 | 直した：第 3 節の冒頭に「[Ue] の Section 8 は上界が GRH を仮定する 4 個の体を扱う。そこでの線形代数（Lemma 8.1 から Lemma 8.7 まで）と Proposition 8.8 の元の一覧の検証はこの予想を使わず、これらの部分だけを使う」。序の (1) にも一言。 |
| C9 | [Ue] の書誌 | 直した：「draft, November 26, 2026 (fourth draft)」（`CLAUDE.md`、`paper/k49_k81.tex` の \date）。 |
| C10 | 第 7 節の版の特定 | 直した：run 47698608508 は `k53-search` の commit 938defbb（監査がジョブのログで確認）。`span_export_n.py` のチェックサムの頭 a6011858 を加えた（938defbb の版を手元で sha256 した値。`span_fast_n.py`、`det_np_n.py` もこの commit で a8039a71…、c1345412… と一致することを確かめた）。 |
| C11 | luf3 の 2 版の違い | 直した：「and a comment」を加えた。 |
| C12 | 最大実部分体でないことの議論 | B3 でその段落ごと削ったので対象がない。 |
| C13 | 日本語版「約20コア分」 | 直した：「計算は 1 コアで約 20 分に相当する量であった」。英語版も「about 20 minutes on one core」。 |
| C14 | 日本語版「仮説なしに」 | 直した：「無条件で」。 |
| C15 | 日本語版のコメント「2 回」 | 直した：「相互参照が落ち着くまで 3 回」。あわせて日本語版の冒頭に `\RequirePackage{fix-cm}` を入れ、フォントの大きさの置き換えの警告（`k53_ja.tex` と同じもの）を消した。 |
| C16 | van der Linden の Theorem 1 のページ | 上に書いたとおり。 |
| C17 | Neukirch の番号 [Ne99, Chapter VII, Corollary 5.11] は原典で未確認 | 直していない。原典を確かめる手段がこのセッションにない。同じ引用は [k53]（`paper/k53.tex` 120 行）にもある。確かめられるまで記録の未確認事項として残す。 |
| C18 | 注意 4.5 の数値の出どころの混在 | 直した：$\psi=1$ は浮動小数の計算で約 $10^{11.55}$（`k125/NOTES.md`）、4 次の偶多項式は Arb で $6.6770\cdot10^{10}$（約 $10^{10.82}$、`k125/kernel2/out/R_k125_1e7_deg4.txt` の上端 $6.676977487\cdot10^{10}+0.388$ を切り上げ）と分けて書いた。 |
| C19 | 英文の書き方 | C6、C7 を直した。if … then の then の脱落、ダッシュ、独自マクロ、綴りは、書き換えた部分も含めて規則に合わせた（if は「then」を置くか後置の形）。 |

## そのほかの変更

- 日付と状態：「December 12, 2026 (second draft; not yet checked by a person)」。
- 第 9 節に第 3 の監査（本稿の第 1 稿の監査）の項目を加えた：通読と記録との照合、丸めの向き、証明書全体の形式と素因数の素数性、ノルムの標本 3000 個、dump の作り直し（sha256 一致）、新しい素数 2 個での行列と保存された値の対応、保存された値から gcd 1 までの独立な計算、補題 5.1 の 89 個と 160 個。ピボットの段階は独立には繰り返していないこと。指摘の件数と、4 件を本稿で直したこと。「This note itself has not been audited」は「This second draft has not been audited」に。
- 第 9 節の第 1 の監査の「The full certificate … was not checked with an independent program」は、第 3 の監査で一部（形式、素因数、ノルムの標本、行列式の部分）が独立に確かめられたので、「この監査の結果は第 7 節の実行に依る。第 3 の監査も見よ」に直した。
- 監査報告の置き場所（第 1、2 の監査は `k53-search`、第 3 の監査は `weekend/audit-k125-note`）を書いた。
- PDF（`paper/k125.pdf`、`paper/k125_ja.pdf`）を commit した（既存の `paper/*.pdf` の慣習）。

## 組版

- 英語版：`latexmk -pdf k125.tex`、20 ページ、LaTeX の警告なし。Underfull の情報が 3 件（\vbox 2 件と文献表の 1 行）残るが、第 1 稿にも同じものがあった。
- 日本語版：`lualatex k125_ja.tex` を 3 回、20 ページ、警告なし、Overfull/Underfull なし。
- `audit/k125_note/compare_ja.py`（ブランチ `weekend/audit-k125-note`）で英語版と日本語版を比べた：ラベル 40 個の並び、引用の鍵、引用の注記 37 個、文献表 23 項目が一致。英語版にあって日本語版にない数値はない。数式の違いは第 1 稿と同じ種類（語順と言い換え）。

## 利用者に確認したい点

1. [Gr] の頭文字「G.」は hal-02935539 の記録ではなく、同じ姓の Gras の別の論文の記録（`docs/literature.md` 44、129 行）による。気になるなら「Gras, HAL preprint hal-02935539」にする。
2. [Yo] は姓だけ（記録にあるのは「吉崎」だけ）。原典で名と題名を確かめれば補える。
3. C17（Neukirch の番号）は未確認のまま。

## 第 2 稿の監査への対応（第 3 稿、2026-12-12）

第 2 稿（bf91f90）の独立監査 `docs/audit_k125_note_v2.md`（ブランチ `weekend/audit-k125-note-v2` の 8b274e7）は (A) 0、(B) 0、(C) 12。判断の要る点は調整役の決定（利用者の方針「自然な判断で進める」による）に従った。英語版を先に直し、日本語版を合わせた。日付の欄を「third draft」「第3稿」にした。英語版・日本語版とも 21 ページ。英語版は LaTeX の警告なし（Underfull の情報 3 件は第 1 稿から同じ）、日本語版は 3 回で警告なし。

| 番号 | 内容 | 対応 |
|---|---|---|
| C1 | order、part、base、argument の多義 | 直した：「always in the same order」→「from the largest one downward」（`det_np_n.py` の補助素数は $2^{47}$ から下へとる）。「in some order」「whatever the order of summation」→「however the additions are arranged」。「parts」→「results」。「in base $2^{16}$」は書き方ごと変えた（C4）。Pocklington の「bases $a<200$」→「the numbers $a=2,\dots,199$」。第 9 節の「its arguments」→「its input」。 |
| C2 | 第 3 節の $b$ の衝突 | ノルムの上界の $b=\lvert c\rvert+4\sum\lvert a_i\rvert$ を $\kappa$ にした。 |
| C3 | 注意 3.11 の選別の条件の不足 | 「ノルムをプログラムの素数の一覧で分解しきれなかった元」の除去を加えた。実際に除かれた元があったかは確かめていない（記録にない）。 |
| C4 | 注意 3.10 と第 9 節の言い方 | 注意 3.10：$2^{16}$ 進に分けるのは $w^{ka} \bmod l$（$<2^{47}$）で、係数が $2^{30}$ 未満ならそのまま使い（指数 30 はプログラムが $100(2^{30}-1)(2^{16}-1)<2^{53}$ をみたす最大のものとして選ぶ）、そうでなければ係数も $l$ を法として分ける（項は $(2^{16}-1)^2$ 以下で、$100(2^{16}-1)^2<2^{53}$ はプログラムが確かめる）と、分岐と SB の選び方のとおりに書いた。$C_0$、$C_1$ では 1 つ目の場合（係数は高々 3 ビット、run のログによる。第 2 稿の監査の §1）。第 9 節の第 1 の監査の項目は、監査が確かめた上界（ノルムの判定で $2^{52}$ 未満、$l$ を法とする計算で $2^{53}$ 未満）を記録どおりに書き、本稿の上界は注意 3.10 を見よとした。 |
| C5 | 第 3 の監査の「every inequality」 | 「計算した値の記録がある不等式」に弱めた。 |
| C6 | 英語版の目次の第 7 節の小見出し | `\addtocontents{toc}{\protect\setcounter{tocdepth}{1}}` を第 7 節の小見出しの前に、`{3}` を第 8 節の前に置いて目次から外した（日本語版と同じ目次になる。日本語版にも同じ行を入れたが、ltjsarticle では元から載らない）。 |
| C7 | [Ue] の著者名 | 著者名を外した（[k53]、[lindiv] と同じ形）。 |
| C8 | [GS26] の題名と頭文字の出どころ | 直していない。書誌は同じリポジトリの `paper/k53.tex` 348 行の文献表と同じで、`docs/literature.md` などの記録には識別子 arXiv:2612.04342 しかない。[Yo]、[Gr] は第 1 稿で仮の題名を書いていたので記録にある識別子だけにしたが、[GS26] は既存のノートの文献表にある書誌を写したもので記録の状況が違う、という判断で残した。原典で確かめたものではない。 |
| C9 | 序の「2 つの段階を除けば浮動小数は探索とパラメータの選択だけ」 | 直していない。監査のとおり記述は誤りではない（`luf3.c` の `sqrtl` はふるいの上限で、小さすぎても素数は落ちない。`scan.py` は積分路の選択）。記録としてここに残す。 |
| C10 | 「two split primes in common」 | 「two or more」に直した。 |
| C11 | 日本語版の数式の書き方 | 直した：$100\cdot(2^{30}-1)(2^{16}-1)$ は 1 回だけ書く。「$l \equiv 1 \pmod{125}$，$l < 2^{47}$をみたす素数$l$」。 |
| C12 | dump と `T.txt` の sha256 が証明書のファイル名に依る | 第 7 節に、`span_fast_n.py` が証明書のファイル名を行列のファイルと一覧に書き込むのでこの 2 つのチェックサムは名前に依ること、値はワークフローと同じ名前 `cert_all_b.txt` で得たこと、64 ビット整数の列としての一覧のチェックサムは名前によらないことを書いた。 |

そのほか：第 9 節に第 4 の監査（本稿の第 2 稿の監査）の項目を加えた：第 3 の監査のあとの修正の確認、注意 3.10 とノルムの判定のプログラムとの照合、浮動小数を使わないノルムの判定の全 407525 個のやり直し（別の素数 $l$）、作り直した行列のファイルから保存された全部の値（$C_0$ の 41 個、$C_1$ の 50 個の素数、9100 個）の計算し直し、すべて一致、修正が要る点なし、軽い注意 12 個。監査報告の置き場所（`weekend/audit-k125-note-v2`）も書いた。「This second draft has not been audited」は「This third draft …」にした。第 3 稿は監査を受けていない。
