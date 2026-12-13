# 週末に任せる作業の指示書（2026-12-11 作成、月曜 12-14 の朝まで）

Claude Code（Opus 5.5）のセッションに 1 個ずつ渡す想定。渡し方：「`docs/weekend_tasks.md` を読んで、作業 A を行ってください」。作業は互いに独立で、並行してよい。採否と順番は利用者が決める。

## 共通の決まり

- 最初に `CLAUDE.md` を読む（記号、用語、守ること）。返答と文書は日本語。数式は標準的な記法、`\hat{\mathbb{Z}}`、「層」ではなく layer。
- 作業ごとに新しいブランチ（下に名前を書いた）を作り、そこに commit して push する。`main` へのマージはしない。push した commit は最後に報告する。
- GitHub Actions の長時間ジョブは、利用者が明示的に許可したものだけ起動する。この文書の記述は許可ではない。
- 既存の証明書ファイルは書き換えない。検査を `assert` で書かない。浮動小数の結果を「証明済み」と書かない。「新しい」と書く前に文献を確認し、確認した範囲を書く。
- 独立監査は、監査の対象を書いていないセッションが行う。指摘は (A) 主張を壊す、(B) 直しが要る、(C) 軽い注意、に分ける。監査のセッションは対象の文書やプログラムを書き換えない。
- Actions の artifact はダウンロードできないことがある。そのときはジョブのログから読み、回避はしない。
- 環境：`pip install --break-system-packages python-flint gmpy2 sympy numpy mpmath`。日本語版の組版は `apt-get install texlive-lang-japanese texlive-luatex`、`lualatex` を 2 回。
- 終わったら、この文書の末尾の「結果」に 3〜5 行で書き足す（何をした、どこにある、残り、利用者の判断が要る点）。
- 分からない点を推測で埋めない。判断が要るところは、選択肢を並べて止める。

## 英文の書き方（利用者の指定。ノートを書く作業に適用）

語彙レベルの高い単語は 10 ページに 1 個くらい。構文は確定が早いものを選び、一直線に読めるように。if …, then … の then は落とさない。ダッシュは余程効果的な場合だけ。短く切るより流れを重視。英語ネイティブでない人にも読みやすく。数学的な明晰さを重視。数学用語に使う単語は他の意味では使わない。元をとるときは属する集合を明記。綴りは米式。be a と denote the を使い分ける。目次はページ番号だけがリンク、`\cref` は番号だけがリンク。Definition、Remark、Question は本文が立体。独自マクロは使わない。英語版が正で、日本語版（ltjsarticle）も作り、数式、数値、番号を一致させる。見本は `paper/lindiv.tex` と `paper/lindiv_ja.tex`（プリアンブルごと使ってよい）。

---

## 作業 A：ノート `paper/lindiv.tex` 第 3 稿の独立監査（優先 1）

- ブランチ：`weekend/audit-lindiv-v3`（`main` から）。長時間ジョブなし。
- 背景：第 2 稿は監査済み（`docs/audit_lindiv_note.md`、スクリプトは `audit/lindiv_note/`）。第 3 稿（`main` の 3c39036）は文章の全面的な書き直しで、監査を受けていない。第 2 稿は commit edafbdb。
- すること：
  1. 英語版のすべての主張と証明を 1 行ずつ読む。第 2 稿から形が変わったところを特に見る：補題 2.2 の証明（$\mathcal{O}_i$ を使う部分）、§3.2 の同値 (3.x)、補題 4.2（性質 (1)、(2)）、補題 4.3、定理 4.4、補題 4.10（第 1〜4 段）、補題 4.11、4.14、4.15、定理 5.1（第 1〜5 段）、定義 5.2、命題 5.3。記号の付け替え（$\beta$、$\vartheta$、$a$、$b$、$\varepsilon_0$、$\tau$、$a_0(\eta)$、$J$、$r(X)$ など）が全体で一貫しているか。
  2. 自前のプログラムで数値確認：補題 2.2、2.3、命題 3.3、補題 3.4、補題 4.2、4.7、4.11、4.15、定理 5.1、命題 5.3 を小さい例で。表 1、表 3（切り上げの向き）、定理 B の同値と密度。
  3. §6 と §9 の事実の記述（誰が何を確かめたか、個数、区間の数）を、`lindiv/README*.md`、`docs/audit_*.md`、`lindiv/out*/` の記録と 1 件ずつ照合する。
  4. 日本語版との一致（`audit/lindiv_note/compare_ja.py` と通読）。訳が英語版より強い主張になっていないか。
  5. $p=5$ の $(2,2)$ の類の検証器の実行（`lindiv/out/hv_c24/`、監査を受けていない）：記録を読み、無作為な 2 % 程度の行を自前の実装で計算し直す。
- 出力：`docs/audit_lindiv_note_v3.md`、スクリプトは `audit/lindiv_note_v3/`。ノート自体は直さない。

## 作業 B：$k_{5^3}$ のノートを書く（優先 2）

- ブランチ：`weekend/k125-note`（`k53-search` から）。長時間ジョブなし。
- 背景：$h(k_{5^3})=1$（GRH なし）は 2026-12-07 に計算で得た。記録はブランチ `k53-search` の `k125/RESULT.md`、監査は `docs/audit_k125v.md`、`docs/audit_k125b.md`、データはブランチ `k125-data`。ノートはまだない。$k_{53}$ のノート（`k53-search` の `paper/k53.tex`、`paper/k53_ja.tex`）と同じ形にする。
- すること：英語版 `paper/k125.tex` と日本語版 `paper/k125_ja.tex`。構成の目安：主張、使う既知の結果と典拠（$h(k_5)=h(k_{5^2})=1$ の典拠は `RESULT.md` のとおり、定理番号とページつき）、単項性の証明書の議論、上界、$\ell$ の判定、計算の記録（ハッシュ、run 番号）、検証（誰が何を確かめたか。記録にあることだけ）、文献との比較（確認した範囲を明記。MathSciNet は未確認と書く）。著者欄は空欄。「方法は既知の方法の組み合わせ」という立場で、新しさを言いすぎない。数値は `RESULT.md` と監査報告から写し、不等式は安全な向きに丸める。
- 終わったら：別のセッションに「作業 B の監査」（作業 A と同じ形、出力 `docs/audit_k125_note.md`）を頼める状態にして止める。

## 作業 C：文献の確認（優先 3）

- ブランチ：`weekend/literature`（`main` から）。
- 読むもの（全文が手に入ったものだけ。要旨だけで判断しない。手に入らなければそう書く）：
  1. K. Horie, M. Horie, Tohoku Math. J. 61 (2009), 551–570。Lemma 3 の仮定の全部、$S^*$ の定義、Theorem 1 の証明での使い方。問い：$p=5$ で、こちらの定理 4.4 の仮定 $\ell-1>5^s(5^s-1)$ に当たる条件なしに使えるか。$p=5,7,11,13$ で、そこから出る閾値 $n$ はこちらの $n_p(\ell)$ と比べてどうか。
  2. K. Horie, Tohoku Math. J. 59 (2007), 259–291、Horie–Horie, J. Math. Soc. Japan 64 (2012)。問い：$p=11,13$ で $f\ne p-1$ の合同類（定理 B の (3)、(4)）に当たる結果があるか。
  3. Fukuda–Komatsu の 2009 年、2010 年の論文、Morisawa の $p=3$ の論文。問い：$p\ge5$ で定理 A のような主張があるか。
- 出力：`docs/literature.md` に追記（定理番号とページつき、長い引用はしない）。ノートに入れるべき変更の案を箇条書きで（ノートは直さない）。

## 作業 D：$k_{59}$ の実行計画を数値で固める（優先 4、準備だけ）

- ブランチ：`weekend/k59-plan`（`k53-search` から）。**Actions の本番の探索は起動しない。** 手元の計算と、利用者が許可した場合の短い試行だけ。
- 背景：見積もり（未監査）は探索 1,800〜5,000 vCPU 時間、段 (c) 90〜1,400 コア時間、不確かさ約 2 倍。足りない道具は support の分割の作り直しと $K=9$ の stage 1 の高速化（ブランチ `k59-feas` とその記録を見る）。
- すること：足りない道具を作り、$k_{53}$ の既知の関係式で正しさを確かめ、手元の小さい区間で収率を測り直して、(i) 要る vCPU 時間と Actions の回数、(ii) 段 (c) の密な部分の大きさの見込み、(iii) 上界に要る完全分解素数の範囲、を幅つきで出す。
- 出力：`docs/k59_plan.md`（実行するなら何を何回起動するか、止める基準、利用者に許可を求める項目の一覧）。

## 作業 E：ブランチと現状の整理（優先 5）

- ブランチ：`weekend/status`（`main` から）。
- すること：`first-layers`、`note-fifth-draft`、`k53-search`、`k53-data`、`k125-data`、`k59-feas` について、何が入っているか、`main` に衝突なく取り込めるか（`git merge-tree` で確認するだけ。マージはしない）を表にする。`README.md` の現状の節と `CLAUDE.md` の「次の作業」に、$k_{53}$ と $k_{5^3}$ の結果が入った版を案として作る。
- 出力：`docs/branches.md` と、上の 2 個の文書の変更案（このブランチの commit として）。

---

## 結果（各セッションがここに書き足す）

### 作業 A（ノート `paper/lindiv.tex` 第 3 稿の独立監査、2026-12-11、ブランチ `weekend/audit-lindiv-v3`）
- した：英語版の全部の主張と証明を 1 行ずつ読み、§3〜§5 の補題・定理、表 1〜3、定理 B、§6 の数を自前のプログラムで確かめ、§6・§9 の記述を作業ノートと監査報告に照合し、日本語版を機械的に比べて通読し、`lindiv/out/hv_c24/` の約 2 %（9,531 行、251,404 個の layer）を計算し直した（失敗 0）。
- どこ：報告 `docs/audit_lindiv_note_v3.md`、スクリプトと出力 `audit/lindiv_note_v3/`。
- 結果：(A) なし、(B) 3 件（補題 2.3 の後と §6.2 の例外の layer の扱いの記述が実際と違う；序の「§9 に述べる範囲で」が落ちた；§9 の 3 か所が監査記録より強い）、(C) 12 件。どれも数学の主張には影響しない。
- 残り：$p^r>625$ の 91 個の例外の layer は未判定。日本語版の証明部分の 1 行ずつの対照はしていない。利用者の判断：B1〜B3 の文案（報告の §1）を英語版に入れて日本語版を合わせるか。

### 作業 B（2026-12-11、ブランチ `weekend/k125-note`）

- $h(k_{5^3})=1$ のノートの第 1 稿を書いた：英語版 `paper/k125.tex`（amsart、18 ページ）、日本語版 `paper/k125_ja.tex`（ltjsarticle、19 ページ）。構成は 1 序、2 体と既知の結果（$h(k_5)=h(k_{5^2})=1$ の典拠、岩澤、階数定理、完全分解しない素数）、3 単項な素イデアル（$A=\mathbb{Z}[x]/(\Phi_{125})$ 上の線形代数）、4 上界（Friedman の恒等式の族、$h<9.5691\cdot10^9$）、5 可除性（補題 U）、6 定理の証明、7 計算の記録（run 番号と SHA-256）、8 文献との比較（MathSciNet は未確認と明記）、9 検証。数値は `k125/RESULT.md`、`k125data/CERT_README.md`、`k125/kernel2/out/R_k125_1e7_deg12_rerun.txt`、2 つの監査報告から写した。著者欄は空欄。PDF は commit していない。
- 両方とも警告なしでコンパイルできる（英語版 `latexmk -pdf`、日本語版 `lualatex` を 2〜3 回。日本語版のフォントの大きさの置き換えの警告は `k53_ja.tex` と同じもの）。
- 残り：このノートの独立監査（下の依頼文の案）、利用者による推敲。利用者の判断が要る点：PDF を commit するか（既存の `paper/*.pdf` は commit されている）、Gras と arXiv:2211.15201 の概説の書誌（題名、著者名が記録になく、識別子だけで引いた）、van der Linden の Theorem 1 のページ番号（記録にない）、$T$ の一覧の SHA-256 が `RESULT.md`（Actions の `T.txt`、d76f5cb7…）と `CERT_README.md`（手元の実行、e46857c6…）で違う件（別のファイルと思われるが記録からは確定できない。ノートには前者だけを書いた）。
- 第 2 稿（2026-12-12、同じブランチ）：監査 `docs/audit_k125_note.md`（ブランチ `weekend/audit-k125-note`、(A) 0、(B) 4、(C) 19）に従って直した。(B) は 4 件とも直し（浮動小数の厳密な使用を注意 3.10 に書き、ノルムの判定の実際の方法、第 9 節の 9 個の行列、Grantham–Smith の Section 4 の削除、[Yo]・[Gr] を記録にある識別子だけで引く）、$T$ の 2 個の SHA-256 と van der Linden の Theorem 1 の p. 694 を入れ、(C) は C17（Neukirch の番号、未確認）以外を直した。英語版、日本語版とも 20 ページ、PDF も commit。変更点は `docs/k125_note_v2_changes.md`。第 2 稿の監査（`docs/audit_k125_note_v2.md`、ブランチ `weekend/audit-k125-note-v2`、(A) 0、(B) 0、(C) 12）を受けて第 3 稿にした（C8 [GS26] の書誌と C9 は記録のみ、ほかは直した。21 ページ）。第 3 稿は未監査。

**作業 B の監査の依頼文（案）**：

> `docs/weekend_tasks.md` を読んで、「作業 B の監査」を行ってください。対象はブランチ `weekend/k125-note` の `paper/k125.tex`（英語版、正）と `paper/k125_ja.tex`（日本語版）。ブランチ `weekend/audit-k125-note`（`weekend/k125-note` から）を作り、出力は `docs/audit_k125_note.md`、監査側のスクリプトは `audit/k125_note/`。ノートは直さない。長時間ジョブなし、Actions は起動しない。指摘は (A) 主張を壊す、(B) 直しが要る、(C) 軽い注意、に分ける。
> 1. 英語版のすべての主張と証明を 1 行ずつ読む。特に、第 1 層用の議論を第 3 層に広げたところ（補題 3.1 の加群の構造に $h(k_{5^2})=1$ を使う部分、補題 2.7 と補題 3.2 の完全分解しない素数の扱い、補題 3.7 のトレース形式と係数の上界 $c^2\le4U$、注意 3.9 の行列式の計算）、命題 2.2 の $h(k_{5^2})=1$ の議論（ノルム写像の全射性）、命題 4.3 の $\mathcal{P}$ と $Y_0$、補題 5.1 を lindiv の Lemma 2.2 から引く条件（$\ell^4\equiv1 \pmod{125}$ で $r=3$）、補題 5.2、命題 5.3 の場合分け、第 6 節の論理。
> 2. 数値を記録と 1 件ずつ照合する：`k125/RESULT.md`、`k125/kernel2/out/R_k125_1e7_deg12_rerun.txt`、ブランチ `k125-data` の `k125data/CERT_README.md`、`span_fast_n_b.log`、`R0.txt`、`R1.txt`、`luf_*.txt`、`fge2.txt`、`docs/audit_k125v.md`、`docs/audit_k125b.md`。不等式の丸めの向き（$4.6305\cdot10^{106}$、$3.9702\cdot10^{94}$、$2.4775\cdot10^{115}$、$9.5691\cdot10^9$、$3.1\cdot10^{102}$ など）。自前の小さいスクリプトで確かめられるもの（$D=5^{468}$、完全分解する素数の個数 619、5333、15677、最小の 3 個、$Y_0$、297、199、244、89 個の $\ell$ とその $f$、$\psi(1)$、$57641+4492313=4549954$）。
> 3. 第 7 節と第 9 節の事実の記述（誰が何を確かめたか、run 番号、チェックサム、版）を、記録と 1 件ずつ照合する。記録より強い記述がないか。
> 4. 引用の番号（[k53] の Proposition 3.1、3.2、5.1、Remark 4.2、Lemma 6.3、[lindiv] の Lemma 2.1、2.2、Definition 2.4、Theorem A、[Ue] の Section 8、Proposition 8.8、Miller (LMS JCM 2014) の Theorem 1.1、Table 1、Section 7 とページ）と、第 8 節の確認範囲の記述を `docs/literature.md` と照合する。
> 5. 日本語版との一致（数式、数値、番号）。訳が英語版より強い主張になっていないか。
> 6. 英文の書き方（`docs/weekend_tasks.md` の「英文の書き方」）に反する箇所を (C) として挙げる。

### 作業 C（2026-12-11〜13、ブランチ `weekend/literature`）
- 全ページ読んだもの：Horie–Horie の Tohoku Math. J. 61 (2009) と Proc. Japan Acad. 85 (2009)（利用者のアップロード）、Horie–Horie, J. Math. Soc. Japan 64 (2012)、Fukuda–Komatsu, Experiment. Math. 18 (2009)、Horie, Proc. Japan Acad. 81 (2005)、Morisawa, Tokyo J. Math. 32 (2009)（利用者の Dropbox、`fetch` のテキスト）。定理・補題の主張と仮定、一部の証明を読んだもの：Horie, Tohoku Math. J. 59 (2007)、Horie, J. London Math. Soc. 66 (2002)、Horie, Tohoku Math. J. 57 (2005)（同じく Dropbox）。記録は `docs/literature.md` の 2026-12-11 の追記（2026-12-12、2026-12-13 の小節を含む）、計算は `lindiv/hh09_compare/`。
- 問い 1：Lemma 3（Tohoku 2009、p. 557）の仮定は $\ell\mid h_n/h_{n-1}$ と $n\ge2s-1$ だけ。証明が引く Horie 2002 の Lemma 5〜7（pp. 267–269）と Horie 2005 Tohoku の Lemma 2（p. 378）も、$p=5$ を含むすべての奇素数 $p$ で成り立ち、$\ell$ についての条件は $\ell\ne p$ だけ（2026-12-13 に確認。証明の 1 行ごとの検算はしていない）。閾値：$p=5$ ではノートの $n_5(\ell)$ が $s\ge2$ で良く、$s=1$ で同じか 1 悪い。$p=7,11,13$ では Horie–Horie が 2〜6 layer 良い（$p=13$ の数は 2026-12-12 に訂正）。
- 問い 2：Horie 2007 の Theorem 1（p. 262）と Proposition 1（p. 274）は $s=1$、$f=(p-1)/2$ の類を、$\ell$ が明示的な限界以上の場合に扱う（こちらの計算で $p=11$ は約 $1.6\cdot10^6$、$p=13$ は約 $7.2\cdot10^6$）。$p=11$ の $f=2$、$p=13$ の $f=3,4$ の結果は、Horie 2007、Horie–Horie 2012、PJA 2009 のどれにもない。Horie 2007 の Theorem 2 は $p=3$、$\ell\equiv2,4,5,7\pmod9$（Morisawa 2009 の Theorem 1 が引くもの）。$p=5,7$、$f=(p-1)/2$ の典拠は Horie–Horie 2009 の Theorems 2、3 のままでよい。問い 3：Fukuda–Komatsu 2009（$p=2$、$\ell<10^7$）と Morisawa 2009（$p=3$、$\ell<10^4$）に $p\ge5$ の主張はない。
- 利用者の判断が要る点：(i) 定理 4.5 と $\ell-1\le5^s(5^s-1)$ の計算を Lemma 3 の引用で置き換えるか（引用は可能になったが、置き換えると 1〜10 layer 分の計算が新たに要る）。(ii) Horie 2002、Horie 2005 Tohoku、PJA 2009、Fukuda–Komatsu 2009、Morisawa 2009 を文献表に加えるか。(iii) §9 の「文献に見つからなかった」を「類の全部の $\ell$ について」に限定するか（Horie 2005 Tohoku の Theorem 1 が、どの類でも非常に大きい $\ell$ を扱う）。変更の案は `docs/literature.md` の 2026-12-13 の小節。ノートは直していない。

### 作業 D（2026-12-11、ブランチ `weekend/k59-plan`。このブランチはマージしていない。$k_{59}$ はブランチ `k59-run` で実行中）

- **作業 D（$k_{59}$ の実行計画、ブランチ `weekend/k59-plan`、Actions は起動していない）**：足りなかった道具を `k59/` に作った：`k59s.c`（$K=9$ で stage 1 の 16 bit 分割をやめる。開始の組合せと個数で部分を指定）、`kparts.c`（Lyndon 語の列挙による均等な部分。総数を $\binom{N}{w}/N$ と照合）。$k_{53}$ の既知の関係式（`k53-data` の $w=9,10$、4 部分 495 本）と `k59-feas` の run1（3 部分 91 本）で過不足なく一致。旧版より $w=9$ で 1.29 倍、$w=10$ で 2.15 倍速い（この機械）。
- 手元の 104 部分で収率を測り直した（$w=10$ 9.9e-8、$w=11$ 4.23e-8、$w=12$ 2.76e-8）。見積もり（`docs/k59_plan.md`、浮動小数・模型で証明ではない）：(i) 探索は $R=1.5\times10^6$ 本で 3,100〜5,100 vCPU 時間（中央 3,800、Actions 7〜12 回）、$R=1.2\times10^6$ で 2,000〜3,400（5〜8 回）。(ii) 段 (c) の密な部分は $R=1.5\times10^6$ で $n\approx650$（350〜900、段 (c) 10〜440 コア時間）、$1.2\times10^6$ で $n\approx820$（650〜1,150）。(iii) 上界は $Y=10^6$（完全分解素数 1,317 個）で足り、$\ell$ の判定は約 32 コア時間。模型では $R\ge1.2\times10^6$ なら $3\times10^6$ までも核に入る。
- 残り・利用者の判断：目標の本数 $R$、run1 の関係式を使うか、$\lvert c\rvert$ の範囲、Actions の workflow（下書き `k59/workflow_draft/k59_search.yml`、未設置・未実行）と検証の workflow の $p=59$ 化、AVX2 の runner での確認。許可を求める項目の一覧は `docs/k59_plan.md` の §9。この文書の数は監査を受けていない。

### 作業 E（2026-12-11、ブランチ `weekend/status`。このブランチはマージしていない。内容は 12-13 の取り込みで `README.md`、`CLAUDE.md`、`docs/branches.md` に反映）

- `docs/branches.md`：6 個のブランチの中身、大きさ、`git merge-tree` による `main` との衝突の有無の表。衝突は `first-layers`（`README.md` の 1 行）、`k53-search`（`docs/literature.md` の末尾）、`k59-feas`（ワークフロー `k53.yml`、`k53_collect.yml` の add/add。$k_{59}$ 用に書き換えた版）。`note-fifth-draft` は衝突なし。`k53-data`、`k125-data` は共通の祖先のない orphan ブランチ（96.8 MB、71.3 MB）で、`--allow-unrelated-histories` なら衝突なし。
- `README.md`（状態の行、§2 に $k_{53}$、$k_{5^3}$ の節、構成の表）と `CLAUDE.md`（「次の作業」に 5、6 を追加し、以下を繰り下げ）の変更案を、このブランチの commit として書いた。内容は `k53/RESULT.md`、`k125/RESULT.md`、監査報告から写した。
- 気づいた点：`k53/lu_small_f.py` が `first-layers` の `first_layers/lu1.py` に依存する。`docs/audit_span_fast.md` の B2 の対応は記録に見当たらない。`main` の `k53_verify.yml` の既定の `tags` に w10d がない（観察のみ）。
- 利用者の判断：各ブランチを取り込むか、その順番、データのブランチの扱い（取り込む、別に残す、記録だけ写す）、`k59-feas` のワークフロー 2 個の扱い。マージはしていない。

### 作業 B の監査（2026-12-12、ブランチ `weekend/audit-k125-note`）

- `paper/k125.tex`（sha256 5189081c…）と `paper/k125_ja.tex`（2a0543f8…）を監査した（`docs/audit_k125_note.md`、スクリプトと出力は `audit/k125_note/`）。**(A) 主張を壊す誤り 0 件**、(B) 4 件、(C) 19 件。ノートは直していない。
- (B)：序の「浮動小数は不等式に使っていない」は検証器の float64 の厳密な使用（$2^{53}$ 未満）と合わない。第 9 節の「9 pairs of matrices」は記録（9 個の行列の比較）と合わない。第 8 節の Grantham–Smith の Section 4 の記述は記録になく確認できない。文献表の [Yo]（著者なし、記録では吉崎）と [Gr] の題名が仮のもの。
- 数値：小さい数（$D$、619、5333、15677、$Y_0$、297／199／244、89 個の $\ell$、57641 など）と丸めの向きを自前に再計算して一致。証明書の形式と素因数分解の全件、ノルムの標本 3000 個、剰余ファイルから gcd 1 まで、dump を作り直して（sha256 一致）行列と剰余の対応を新しい素数 2 個で確認。補題 U は 89 個と標本 160 個。証明書全体の独立な再検証はしていない。
- 作業 B の未解決点のうち、$T$ の 2 個の sha256 は同じ一覧の別の表現（見出しつきの `T.txt` と int64 のバイト列）と確かめ、van der Linden の Theorem 1 は p.694 と原典で確かめた。利用者の判断が要る点は監査報告の §8。

### 作業 B の第 2 稿の監査（2026-12-12、ブランチ `weekend/audit-k125-note-v2`）

- `paper/k125.tex`、`k125_ja.tex` の第 2 稿（bf91f90）を独立に監査した：`docs/audit_k125_note_v2.md`、スクリプトと出力は `audit/k125_note_v2/`。結果は (A) 0、(B) 0、(C) 12。第 1 稿の監査の (B) 4 件はすべて正しく直っていた。(C) 19 件は C17（Neukirch の番号）を除いて直っていた。
- 注意 3.10 の上界（$2^{34}$、$7.1\cdot10^{15}<2^{53}$）、ノルムの判定の書き直し、commit 938defbb と 3 個のプログラムの sha256 は、プログラムと Actions のログに合っていた。浮動小数で計算した 2 つの段階は、浮動小数を使わない自前の計算でやり直し、すべて一致した（ノルムは証明書の全 407525 個、行列式の剰余は保存された 91 個の素数の全部）。両方の版を組版し直すと 20 ページずつで、commit された PDF と本文が一致した。
- (C) の主なもの：直しで入った語（order、parts、base）と記号 $b$ の衝突。注意 3.10 の「checks these bounds」と「base $2^{16}$」の言い方。英語版の目次に第 7 節の番号のない小見出しが載ること。第 7 節の dump と $T$ のチェックサムが証明書のファイル名（`cert_all_b.txt`）に依ること。[Ue] の著者名と [GS26] の書誌の出どころ。
- 確かめられなかったこと：Neukirch、[Gr]、[Yo]、[GS26] の原典（arxiv.org と hal.science にこの環境から届かない）、ピボットの段階の独立な再実行。利用者の判断が要る点は報告の §7。

### 作業 A の続き：ノート `paper/lindiv.tex` の第 4 稿と監査（2026-12-12〜13、ブランチ `weekend/lindiv-v4`、`weekend/audit-lindiv-v4`）

- 第 4 稿（ブランチ `weekend/lindiv-v4`、5f0334c〜110e3aa）：第 3 稿の監査と作業 C の文献確認を受けた版。変更点は `docs/lindiv_v4_changes.md`（主定理の主張は変えていない）。下の 2 回の監査への対応も含む。
- **第 4 稿の監査（ブランチ `weekend/audit-lindiv-v4`、2026-12-12）**：`docs/audit_lindiv_note_v4.md`、スクリプトは `audit/lindiv_note_v4/`。(A) 0、(B) 1、(C) 9。B1：注意 4.17 の「$p=13$ で 3〜7 layer」は、`lindiv/hh09_compare/thr2.py` が HH09 と違う $V$ を使ったための誤りで、正しくは 2〜6（ノート、日本語版、`lindiv_v4_changes.md`、`literature.md`、`CLAUDE.md` の「2〜7」も）。第 3 稿の監査の (B) 3 件は正しく直っている。定理 4.5 を残す判断は正しい：$|S^*|=5^s-f+1$（監査側の導出）を使っても、2,939 個中 2,934 個で Lemma 3 の閾値は $n_5(\ell)$ より 1〜10 layer 大きい。残り：B1 と (C) の反映（利用者の判断）、Lemma 3 の証明が引く外部の補題は未確認のまま。
- **第 4 稿の追加分（5f0334c→f995cca）の監査（ブランチ `weekend/audit-lindiv-v4`、2026-12-13）**：`docs/audit_lindiv_note_v4b.md`、スクリプトは `audit/lindiv_note_v4b/`。(A) 0、(B) 1、(C) 5。前回の B1 と (C) への対応は正しい（`thr2.py` を作り直して `thr2_out.txt` と一致）。Ho02 の Lemmas 5–7、Ho05b の Lemma 2、Ho07 の Theorem 1・Proposition 1・Lemma 8 の記述は原典と合い、$\ell$ の条件は $\ell\ne p$ だけ（Ho02 Lemma 5 は $\ell\nmid u$ の形）。[Ho07, p. 274] の限界は自前の計算で $1.634\cdot10^6$、$7.178\cdot10^6$。「見つからなかった」の論理も正しい。
- B1：定理 4.5 の後の「all but four」は、ノートが引く [HH12, Lemma 4]（$s=1$ で $|S^*|=p+1-f$）を使うと $\ell=19$ でも限界が $n_5(\ell)$ と等しくなるので、正しくは 5 個（または「$|S^*|\le5^s$ では」と限定する）。定理 4.5 を残す判断は変わらない。残り：B1 と (C) の反映、補題の証明の 1 行ごとの確認と [MO, Theorem 1.2] は未確認のまま。

### 作業 E の続き：`main` への取り込み（2026-12-13、ブランチ `integrate-2026-12-13`）

- 利用者の指示（「適切に」）により、`weekend/audit-lindiv-v3`、`weekend/literature`、`weekend/lindiv-v4`、`weekend/audit-lindiv-v4`、`first-layers`、`k53-search`、`weekend/k125-note`、`weekend/audit-k125-note`、`weekend/audit-k125-note-v2` を `--no-ff` で `main` に取り込んだ。衝突は両方の内容を残して解いた（`lindiv/hh09_compare/thr2.py` だけは `weekend/lindiv-v4` の版。出力は同じでコメントだけの差）。この節は各ブランチの追記を全部残し、作業の開始日と作業の順に並べ直した。
- 取り込まなかったもの：`k53-data`、`k125-data`、`k59-feas`、`weekend/k59-plan`、`note-fifth-draft`、`weekend/status`（理由は `docs/branches.md`）。`weekend/status` の案の内容は `README.md` と `CLAUDE.md` に反映した。
- 確認：`paper/` の lindiv、lindiv_ja、k125、k125_ja、k53、k53_ja は作業用の写しでコンパイルでき（英語版 `latexmk -pdf`、日本語版 `lualatex` 3 回）、`pdftotext` の本文とページ数が commit 済みの PDF と一致したので、PDF は作り直していない。`k53/`、`k53pipe/`、`kernel/`、`kernel2/`、`k125/`、`k125s/`、`k125v/`、`first_layers/`、`lindiv/`、`relations/` の Python ファイル 286 個が `py_compile` を通った。証明書ファイル（`cert_*.txt`、`rig_cert_*.txt`）は変わっていない。push で起動するワークフローは `verify.yml`（`composite/**` か自身が変わったときだけ）で、今回の取り込みでは条件に当たらない。
- 利用者の判断が要る点：`note-fifth-draft` の扱い、データのブランチを残し続けること、`k59-run` が終わったあとの `k59-feas`、`weekend/k59-plan` の扱い。
