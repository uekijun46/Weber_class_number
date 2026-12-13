# 監査：ノート `paper/k125.tex`（$h(k_{5^3})=1$）の第 2 稿と日本語版 `paper/k125_ja.tex`（2026-12-12）

独立の監査（ノートも第 1 稿の監査も書いていない Claude のエージェントによる）。対象はブランチ `weekend/k125-note` の bf91f90（第 2 稿）。第 1 稿は be7d5a8、第 1 稿の監査は `docs/audit_k125_note.md`（ブランチ `weekend/audit-k125-note` の ab38f05、(A) 0、(B) 4、(C) 19）、変更点の一覧は `docs/k125_note_v2_changes.md`。ブランチ `weekend/audit-k125-note-v2`（bf91f90 から）。ノートとプログラムは書き換えていない。監査側のスクリプトは `audit/k125_note_v2/`、出力は `audit/k125_note_v2/out/`。

監査した版の sha256：`paper/k125.tex` 8c370bab…（8c370bab105a95143d7cd996d675f2aadfc8d6ea4588abe40d561aa652a3a9e1）、`paper/k125_ja.tex` ecdc5169…（ecdc5169c43a0e683722f0699f3b25b6e37c14af54606674f3573fbc08eaf767）、`paper/k125.pdf` 6a24d479…、`paper/k125_ja.pdf` 6794d68e…。行番号はこの版のもの（EN は英語版、JA は日本語版）。

## 0. 結論

- **(A) 主張を壊す誤り：0 件。**
- **(B) 直しが要るもの：0 件。** 第 1 稿の監査の (B) 4 件はどれも正しく直っている（§1）。直しで入った記述（注意 3.10、ノルムの判定、第 7 節の commit と sha256、第 9 節）に、事実と合わない記述や記録より強い記述は見つからなかった。
- **(C) 軽い注意：12 件**（§3）。第 2 稿の直しで新しく入ったもの、またはその直し方についての注意が C1〜C5、C10、C11、第 1 稿からあるが第 1 稿の監査で挙がっていなかったものが C6〜C9、C12。

第 1 稿の監査の (C) 19 件は、C17（Neukirch の番号、未確認のまま）を除いて直っている（§2）。注意 3.10 の上界はプログラムと一致する。さらに、浮動小数で計算された 2 つの段階の結果を、この監査で浮動小数を使わない自前の計算で確かめ直した：ノルムの判定は証明書の全 407525 個について、行列式の剰余は `R0.txt`、`R1.txt` に保存された全部の値（$C_0$ の 41 個、$C_1$ の 50 個の素数 $l$、各 100 個）について（§4）。どれも一致した。

## 1. 第 1 稿の監査の (B) 4 件

**B1（浮動小数）：直っている。**
- EN 68–71（JA 98–101）の序の記述：検証器が浮動小数を使うのは 2 つの段階だけ、という記述は検証器の実際と合う。938defbb の `k125v/span_fast_n.py` で `np.float64` が現れるのは `check_norms` の 116、122 行だけ（ほかは 360 行の `--stop-density` の読み取りで、ピボットの止め方のパラメータ）、`k125v/det_np_n.py` では `eval_entries` の 161、168、177 行だけ（`float_bounds.py`）。`choose_sets` と `relation_rows` は numpy の int64 の整数演算で、浮動小数ではない。
- 注意 3.10（EN 428–438、JA 462–472）：数値はすべてプログラムと一致する（`float_bounds.py`）。
  - ノルムの判定：行列 `Dn`（成分は $a_i\in\{-1,0,1\}$）と `Circ`（成分は $\bar\eta_{i+j}\in[0,l)$）の積。$l$ は `norm_primes` が $2^{31}$ から下へとる $l\equiv1 \pmod{625}$ の素数で、この証明書（$|c|\le2$、$\sum|a_i|\le7$、$b\le30$）では 20 個、すべて $(2^{30},2^{31})$ にある。項の絶対値の和は $7(2^{31}-1)=15032385529<2^{34}$。証明書の全件で $4\le\sum|a_i|\le7$（`norm_recheck.py`）。検証器の docstring の上界（$\sum|a_i|\le2^{21}$ で $2^{52}$ 未満）はこれより弱い一般の上界で、どちらも正しい。
  - $l$ を法とする計算：`det_np_n.py` の小さい経路（係数がすべて $|c|<2^{\mathrm{SB}}$）。$\varphi=100$ で `Layer` のループが与える SB は 30。$100(2^{30}-1)(2^{16}-1)=7036767037030500<7.1\cdot10^{15}<2^{53}=9007199254740992$。$C_0$、$C_1$ の係数は 3 ビット（Actions run 47698608508 のログの `info` の出力「max |coefficient| 3 bits」、`out/actions_47698608508_excerpt.txt`。この監査で作り直した dump でも、絶対値の最大は 4 と 6、§4）なので、実際に使われたのは小さい経路。大きい経路の項は $(2^{16}-1)^2$ 以下で、ノートの上界 $(2^{30}-1)(2^{16}-1)$ に含まれる。
  - 仮定（ライブラリが積の各成分を項の和として何らかの順序で計算する）は `docs/audit_k125v.md` の C5（「BLAS が古典的な内積で和を取ることが前提。記録のみ」）と一致する。各項（積）も $2^{53}$ 未満の整数なので正確で、和の順序や組み分け、FMA の有無によらず部分和は正確、という議論は正しい（`det_np_n.py` の docstring と同じ）。
- 命題 3.8 の証明のノルムの判定（EN 393–403、JA 427–437）：`read_cert` と `check_norms` の述語と一致する。$|N(\alpha)|\le b^{125}$（$b=|c|+4\sum|a_i|$）、`need(prod <= b ** N)`、積が $2b_{\max}^{125}$ を超える $l<2^{31}$、$l\equiv1 \pmod{625}$ の組、位数 $M$ の $z$（$z^M=1$、$z^{M/5}\ne1$ を検査）、すべての $l$ で $+P_\alpha$ か、すべての $l$ で $-P_\alpha$（`okp`、`okm` を $l$ にわたって積み重ねる）。「ノルムそのものは計算しない」も、この証明書のすべての元が速い経路（$\sum|a_i|\le2^{21}$、$|c|<2^{40}$）を通るので正しい。
- 第 9 節の第 1 の監査の項目に加えた「浮動小数による計算を正確にする上界」：`docs/audit_k125v.md` §2（部分和 $<2^{52}$）、§3（$7.0\cdot10^{15}<2^{53}$）にある。ただし本監査の C4 を見よ。

**B2（9 pairs）：直っている。** EN 765–767（JA 804–806）。`docs/audit_k125v.md` 16 行の 9 件は、$p=5$、$n=3$ の $100\times100$（75663 桁）、$110\times110$ の 2 個、$30\times30$、$20\times20$、$k_{3^4}$ の $40\times40$（`audit/k125v/make_dense_dump.py` による合成の行列）、$k_{3^4}$ の実際の dump の 3 組で、合わせて 9 個の行列。比較の相手は監査者の `audit/k125v/indep_det.py`（PARI の `matdet` と `polresultant`）。「9 個の行列」「$k_{3^4}$ の計算から取った 3 個の行列」「$C_0$、$C_1$ は含まれない」はすべて記録と合う。

**B3（Grantham–Smith の Section 4）：直っている。** Section 4 の記述と、最大実部分体の段落が削られ、第 8 節の一覧は「Grantham と Smith のプレプリント [GS26]」だけ（EN 741、JA 780）。`docs/literature.md` 259 行の確認範囲と一致する。

**B4（[Yo]、[Gr]）：直っている。** [Yo] は「Yoshizaki, preprint, arXiv:2211.15201.」、[Gr] は「G. Gras, HAL preprint hal-02935539.」（EN 806、840）。仮の題名はなくなった。姓と識別子は `docs/literature.md` 34、259 行と合う。[Gr] の頭文字 G. は hal-02935539 の記録ではなく同じ姓の別の論文の記録（44、129 行）によることは、`docs/k125_note_v2_changes.md` に利用者への確認事項として書かれている（この監査からは HAL にも arXiv にも届かず、確かめられなかった。§6）。

## 2. 第 1 稿の監査の (C) 19 件

表の番号は第 1 稿の監査のもの。§3 の C1〜C12（「本監査の C…」）とは別。

| 番号 | 第 2 稿での状態 |
|---|---|
| C1 | 直っている。EN 122、574（JA 152、612）は「球の中心は約 …、半径は … 未満」。出力（`R_k125_1e7_deg12_rerun.txt`）は $[2.37076309246444\cdot10^{125}\pm4.28\cdot10^{110}]$、$[6.19380474943\cdot10^{114}\pm3.05\cdot10^{102}]$ で、半径はどちらもノートの値より小さい。 |
| C2 | 直っている。EN 444–448 の手順は `span_export_n.py`（a6011858）と合う。ただし本監査の C3、C10 を見よ。 |
| C3 | 直っている。EN 651、654。`luf3.c` は $R=2\ell M+1$ から $2\ell M$ ずつ増やし、Pocklington（$a=2,\dots,199$）で素数と示せた $R$ で判定する。`luf_0.txt`、`luf_a.txt`、`luf_b.txt` の「tries: 1:…」は全件が 1 個目の $R$ で通ったことを示す。 |
| C4 | 直っている。EN 704–708。d76f5cb7… は Actions のログの `sha256sum T.txt` の値、e46857c6… はログの PASS の行の「T sha256」と一致。`det_np_n.py` の値は dump の `T` 配列を int64 のバイト列にしたものの sha256（`span_fast_n.write_dump`、`Dump.__init__`）で、「64 ビット整数の列」という記述と合う。 |
| C5 | 直っている。補題 3.7(2) から 1 つ目の不等式と $t_i$ が消え、証明も合っている（$25\sum c_b^2\le t(\det C)\le100U$）。 |
| C6 | 同じ節の中の衝突は、挙げられたものについては直っている（$Z_r$、$\delta$、$\beta_{ij}$、$\mu$、$X$、第 4 節の $125$）。付け替えは全体で一貫している（`out/style_check.txt`）。ただし直しで新しい衝突が 1 つ入った（本監査の C2）。 |
| C7 | おおむね直っている。kernel、residue、fixed、cover は数学用語の意味だけになった。ただし直しで新しく入った語がある（本監査の C1）。 |
| C8 | 直っている。EN 58、206–208（JA 88、236–238）。`paper/k49_k81.tex` の第 8 節は「Four first layers under the generalized Riemann hypothesis」で、定理環境の番号は節ごとの共通の番号：Lemma 8.1（module）、8.2（vector）、Definition 8.3、Proposition 8.4、Lemma 8.5（pivot）、8.6（det）、8.7（hadamard）、Proposition 8.8（`prop:datagrh`、元の一覧と単項性の検証。GRH を使わない）、Proposition 8.9（GRH のもとの上界）。ノートの記述と合う。 |
| C9 | 直っている。[Ue] は「draft, November 26, 2026 (fourth draft)」で、`paper/k49_k81.tex` の \date と一致。著者名については本監査の C7。 |
| C10 | 直っている。Actions run 47698608508 の headSha は 938defbbd28c04b6669c6f730282360af5ef3178（`gh run view --json`）。938defbb での sha256 は `relations/span_export_n.py` a6011858…、`k125v/span_fast_n.py` a8039a71…、`k125v/det_np_n.py` c1345412…（`float_bounds.py`）。ワークフローは `cd relations; python3 span_export_n.py …` と `$GITHUB_WORKSPACE/k125v/` の 2 個を実行する。 |
| C11 | 直っている（「and a comment」）。 |
| C12 | 段落ごと削られた（B3）。 |
| C13 | 直っている（EN 728「about 20 minutes on one core」、JA「1コアで約20分に相当する量」）。 |
| C14 | 直っている（JA に「仮説なし」は残っていない）。 |
| C15 | 直っている（JA 3 行のコメントは 3 回）。`fix-cm` の影響は §5。 |
| C16 | 直っている（EN 132 の p. 694、EN 156 の p. 695）。 |
| C17 | 直っていない（変更点の一覧に未確認と明記）。この監査でも原典を見られない。 |
| C18 | 直っている。EN 594–595。$\psi=1$ の約 $10^{11.55}$ は `k125/NOTES.md` 39 行の $10^{11.554}$（浮動小数）。4 次は `R_k125_1e7_deg4.txt` の $[6.676977487\cdot10^{10}\pm0.388]$ で、上端を切り上げた $6.6770\cdot10^{10}$ は安全な向き。同じ $\mathcal{P}$（ファイルの HYPOTHESIS の行が deg12 と同じ）。 |
| C19 | 一部（本監査の C1、C2 を見よ）。if … then、ダッシュ、独自マクロ、米式の綴りについては、第 2 稿にも違反は見つからなかった（後置の if は定義の文と「only if」などだけ）。 |

## 3. (C) 軽い注意

**C1. 直しで、数学用語の語が別の意味で使われるようになった。** 規則「数学用語に使う単語は他の意味では使わない」に照らして：
- order（元の位数、$\ell$ の位数）：EN 422「always in the same order」、432「in some order」、433「whatever the order of summation」（どれも第 2 稿で新しく入った。422 は C7 の「fixed list」の言い換え）。
- part（$\ell$-part）：EN 58「the parts of [Ue, Section 8]」、208「we use only these parts」（C8 の直しで入った）。変更点の一覧の「part は $\ell$-part だけ」と合わない。
- base：EN 436「in base $2^{16}$」と EN 651「with the bases $a<200$」（Pocklington の底）が別の意味（どちらも新しい）。basis（EN 216）とも近い。
- argument：EN 777「did not check its arguments」が残っている（変更点の一覧は arguments を input / proofs に替えたとしている。§7 では「input」に直っている）。argument は本稿で数学用語としては使われていないので害は小さい。

**C2. 第 3 節の中で記号 $b$ が 2 つの意味になった。** EN 396–402 の $b=|c|+4\sum_i|a_i|$（第 2 稿で新しく入った）は、同じ節の EN 332–357、421 の添字 $b$（$c_b x^b$、$b\equiv r$）と衝突する（EN 296 の $b_v$ もある）。C6 の方針（同じ節の中の衝突を直す）に照らして、別の文字にするとよい。

**C3. 注意 3.11 の選別の説明に、コード上の条件が 1 つ足りない。** `span_export_n.py` は、ノルムがプログラムの素数の一覧（$10^7$ 未満の完全分解する素数、探索の大きい素数、$10^6$ 未満で `q < 1000 or q^4 ≡ 1 (mod 25)` をみたす完全分解しない素数）で分解しきれない元も除く（`factor` が `None` を返す場合）。EN 445 はこれを書かない。この条件で実際に除かれた元があったかは確かめていない。注意は証明の外なので、証明には影響しない。

**C4. 注意 3.10 の 2 か所の言い方が、プログラムの実際より少し強いか、あいまい。**
- EN 436「and it checks these bounds」：小さい経路の条件 $|c|<2^{30}$ は分岐の条件（満たさなければ大きい経路に回る）で、FAILED になる検査ではない。$100(2^{30}-1)(2^{16}-1)<2^{53}$ は SB の選び方で成り立つ（`need` で検査されるのは大きい経路の上界と $W<2^{47}$）。どの場合も上界は成り立つので、結論は変わらない。
- EN 436「the program writes the integers in base $2^{16}$」：$2^{16}$ 進に分けるのは $w^{ua} \bmod l$（$<2^{47}$）の側で、行列の成分の係数（3 ビット）はそのまま使う（大きい経路では両方を分ける）。「どの整数を」が読み取れない。
- 第 9 節の第 1 の監査の項目（EN 762）の「the bounds that make the computations with floating point numbers exact (\cref{rem:float})」は、監査が確かめたのが注意 3.10 の $2^{34}$ そのものであるように読める。監査の記録にあるのは $2^{52}$ と $7.0\cdot10^{15}$（どちらも正しい上界）。

**C5. 第 9 節の第 3 の監査の項目（EN 781）「checked that every inequality is rounded in the safe direction」。** 第 1 稿の監査の §0 と §4 の記述は「記録のある不等式の丸めはすべて安全な向き」で、対象は §4 の表の 7 件。「every inequality」は少し強い。また第 2 稿で新しく入った不等式（$6.6770\cdot10^{10}$、$2^{34}$、$7.1\cdot10^{15}$）は第 1 稿の監査の対象ではない（この監査で確かめた：§1、§2 の表の C18）。

**C6. 英語版の目次に、第 7 節の番号のない小見出し 3 個が載っている**（第 1 稿から。第 1 稿の監査では挙がっていない）。amsart は `\subsection*` も目次に入れるので、目次に「Principal prime ideals」「The upper bound」「Divisibility」（第 3、4、5 節の題と同じ語）が第 7 節の下に番号なしで並ぶ（`out/build_check.txt`）。日本語版（ltjsarticle）の目次には載らないので、目次が英語版と日本語版で違う。

**C7. [Ue] の著者名（EN 834「J. Ueki」）は、引いているファイルにない。** `paper/k49_k81.tex` の著者欄は「% \author{}   % to be filled in」。同じ形の [k53]、[lindiv] は著者名なしで引いている（第 1 稿から）。利用者が決める点。

**C8. [GS26] の題名と著者の頭文字の出どころ。** EN 804 の「J. Grantham and M. J. Smith, The class number of $\mathbb{Q}(\zeta_{512})^+$」は `paper/k53.tex` 348 行の文献表と同じで、`docs/literature.md` などの記録には識別子 arXiv:2612.04342 しかない（`git grep`）。第 2 稿は [Yo]、[Gr] を「記録にある識別子だけで引く」方針で直したが、[GS26] には同じ基準が当てはまっていない。この監査からは arxiv.org に届かず（プロキシが拒否）、確かめられなかった。

**C9. 序の「これら 2 つの段階を除けば、浮動小数は探索とパラメータの選択にだけ使った」（EN 71）について。** 証明の計算で浮動小数が現れる箇所は、ほかに `luf3.c` 127 行の `sqrtl`（$\ell$ のふるいに使う小さい素数の上限、$+2$ の余裕つき）と `scan.py` 51 行（積分路 $c$ の選択）がある。前者は上限が小さすぎても合成数が $\ell$ の候補に残るだけで素数が落ちることはなく、後者はパラメータの選択なので、記述は誤りではない。記録のため挙げる。

**C10. C2（第 1 稿の監査）の直しの文「every pair of elements that have two split primes in common which occur in no other remaining element」**（EN 447）。コードは「同じ 2 個の元だけに現れる完全分解する素数が 2 個以上ある」組を除く。「two」は「two or more」が正確。

**C11. 日本語版の数式の書き方の小さい違い**（第 2 稿で新しく入ったもの）：JA 471 は $100\cdot(2^{30}-1)(2^{16}-1)$ を 2 回書く（EN 437 は 1 回）。JA 456 は「$2^{47}$より小さい素数$l$」で、EN 422 の $l<2^{47}$ を分けて書く。内容は同じ。

**C12. 第 7 節の行列のファイルと $T$ の一覧のチェックサムは、証明書のファイル名に依る**（第 1 稿から）。`span_fast_n.py` は dump の meta に証明書のファイル名を書き、`T.txt` の見出しにも書く。この監査で証明書を `cert.txt` という名前で検証器にかけると dump は b518497e…、`T.txt` は 41102124… になり、ワークフローと同じ `cert_all_b.txt` という名前にすると fe0628… と d76f5cb7… になった（`out/span_fast_rerun.txt`。$T$ の int64 の列の sha256 e46857c6… と meta の証明書の sha256 はどちらでも同じ）。ノートは証明書を `cert_k125_407525.txt.gz`（展開したもの）と呼ぶので、その名前で作り直した読者は第 7 節と違う値を得る。ファイル名（`cert_all_b.txt`）を一言書くとよい。

## 4. プログラムとの照合と、浮動小数を使わない計算し直し

すべて `audit/k125_note_v2/`、出力は `out/`。検査は `assert` を使わず、NG の数を数えて最後に表示する。

- **float_bounds.py**（NG 0）：938defbb の 3 個のプログラムの sha256 の頭（a6011858、a8039a71、c1345412）、ワークフローが実行するファイル、2 個のプログラムの中の `np.float64` の位置、注意 3.10 の不等式（$7(2^{31}-1)<2^{34}$、SB = 30、$100(2^{30}-1)(2^{16}-1)=7036767037030500<7.1\cdot10^{15}<2^{53}$、大きい経路の上界）、検証器のノルム用の素数 20 個がすべて $(2^{30},2^{31})$ にあること。
- **norm_recheck.py**（NG 0、約 2 分）：証明書（sha256 7c55f2cd…）の **全 407525 個** について、命題 3.8 の証明のノルムの判定を、浮動小数を使わずに（Python の整数と numpy の int64 の整数演算だけで）やり直した。$P_\alpha\le b^{125}$ は全件で成立。素数は検証器とは別の、$2^{30}$ 未満の $l\equiv1 \pmod{625}$ を 23 個（積 690 ビット $>2\cdot30^{125}$ の 615 ビット）、$z$ は検証器と別の選び方（$a$ を 999 から下へ）。全件ですべての $l$ について $N(\alpha)\equiv+P_\alpha$（204196 個）またはすべての $l$ について $\equiv-P_\alpha$（203329 個）。$|N(\alpha)|=P_\alpha$ が全件で従う。負の対照（`--neg`：2 個の元のノルムを入れ替え、1 個を変える）では 3 件が失敗として検出された（`out/norm_recheck_neg.txt`）。第 1 稿の監査は 3000 個の標本を PARI で確かめていた。
- **det_exact_recheck.py**（NG 0、約 3 分）：dump を監査済みの検証器（938defbb の `span_fast_n.py`）で証明書から作り直し、sha256 が第 7 節の fe0628… と一致することを確かめた（`T.txt` も d76f5cb7…。C12 を見よ）。その dump の組 0、1（$C_0$、$C_1$）から、`R0.txt` の 41 個、`R1.txt` の 50 個の **保存された全部の** 素数 $l$ について、100 個の値 $\det C(w^u) \bmod l$ を浮動小数を使わずに計算し直した（成分の値は numpy の int64 の整数の行列積：係数は $C_0$ で絶対値 4 以下、$C_1$ で 6 以下なので部分和は $100\cdot8\cdot2^{47}<2^{63}$ 未満。行列式は FLINT の `nmod_mat`）。9100 個の値がすべて保存された値と一致した。第 1 稿の監査は、保存された値から $|\mathrm{Nm}\det C_i|$ と gcd 1 を独立に計算し直しているので（`audit/k125_note/det_check.py`）、これと合わせて、行列のファイルから gcd 1 までが浮動小数によらずに確かめられたことになる（行列のファイルそのものはピボットの段階の出力で、その段階は独立にはやり直していない。§6）。dump 全体（5 組）の係数の最大は 8（meta の `max_coef_bits` 4）で、使われた 2 組は 3 ビット。
- **build_check.sh**、**compare_ja.py**、**style_check.py**：§5、§3。
- 記録の照合：Actions run 47698608508 のログ（`gh run view --log`、抜粋は `out/actions_47698608508_excerpt.txt`）で、headSha 938defbb、証明書の sha256（d45d93…、7c55f2…）、dump の sha256 fe0628…、$C_0$、$C_1$ の非零成分 26647、47865、係数 3 ビット、elem 方式の素数 37 個と 46 個、16956 桁と 22268 桁、4 個の追加の剰余の一致、gcd 1、T.txt d76f5cb7…、R0 8e7732b7…、R1 f27942c6…、$31620443$ 未満の 15677 個。ジョブは 20:35:42 から 21:28:18 まで（「less than 1 hour」と合う）。`k125-data` の R0.txt（41 行 = 37 + 4）、R1.txt（50 行 = 46 + 4）。`final` は `combine_values(..., fresh=FRESH)` で、行列から 2 個の剰余を計算し直す（EN 424 の記述と合う）。

## 5. 組版と日本語版

`build_check.sh`（`out/build_check.txt`）。

- 英語版：`latexmk -pdf`、20 ページ。LaTeX の警告なし。Underfull が 3 件（`\vbox` 2 件、文献表の [GS26] の行 804–805）。第 1 稿（be7d5a8、18 ページ）も同じ 3 件（行番号 765–766）で、新しいものはない。
- 日本語版：`lualatex` 3 回、20 ページ。3 回目で警告 0、Overfull/Underfull なし。
- commit された PDF と作り直した PDF：ページ数（20、20）一致、`pdftotext -layout` の本文が全ページ一致（差 0 行）。目次の番号とページも一致する（英語版の目次の小見出しは C6）。
- `fix-cm`：外すと 3 回目に「Font shape … size <4.5> not available」が 3 件と「Size substitutions with differences」が出る（第 1 稿の警告と同じもの）。入れると 4.5 pt の CM フォントが置き換えなしで使われ、行の折り返しが少し変わる（本文の差 356 行、どれも改行の位置）が、ページ数は 20 のまま、フォントは同じ CM の Type 1。組版の問題は見つからなかった。
- `compare_ja.py`（第 1 稿の監査のものをそのまま写した。`out/compare_ja.txt`）：ラベル 40 個の並び、引用の鍵 63 個の並び、引用の注記 37 個、文献表 23 項目が一致。参照の違いは `\cref{a,b}` を 2 つに分けたもの（5 件）だけ。英語版にあって日本語版にない数値はない。数式の多重集合の違いのうち第 2 稿で新しいのは C11 の 2 件と「0 でない」の書き方だけ。
- 訳の強さ：第 2 稿で変わった日本語版の文（序の浮動小数の段落、注意 3.10、命題 3.8 の証明、注意 3.11、第 7〜9 節の追加）を英語版と 1 文ずつ比べた。英語版より強い主張になっている箇所は見つからなかった（「一般Riemann予想を仮定してもしなくても」は with or without、「これらの上界を確かめる」は it checks these bounds の訳で、C4 は日本語版にも同じように当てはまる）。

## 6. 確かめられなかったこと

- Neukirch の番号（第 1 稿の監査の C17）、[Gr]（hal-02935539）の著者と題名、[Yo]（arXiv:2211.15201）の著者名、[GS26] の題名と著者（C8）。この環境から arxiv.org と hal.science はプロキシに拒否される。MathSciNet も見ていない。
- 注意 3.11 の選別で `factor` が `None` になって除かれた元があったか（C3）。探索の出力（`rels_*.pkl.gz`）から `span_export_n.py` を走らせ直してはいない。
- 証明書全体のピボットの段階（251060 回）を独立の実装でやり直してはいない（第 1 稿の監査と同じ）。この監査が浮動小数を使わずにやり直したのは、ノルムの判定の全件と、保存された行列式の剰余の全部（§4）。$\bar\eta$ と $J_q$ による素イデアルの判定（`relation_rows`）は int64 の整数演算で、この監査ではやり直していない（第 1 稿の監査が標本 23700 組で確かめている）。
- 命題 5.3(1) の 4549954 個のうち補題 U を自前に適用した個数は、第 1 稿の監査の 160 個から増やしていない。この監査で確かめたのは $R$ の選び方の記述（C3）がコードと記録に合うことだけ。
- 仮定（BLAS が古典的な内積で和を取る）そのものは確かめていない（確かめようがない）。この監査の §4 の計算し直しは、この仮定によらずに、実際に得られた値が正しいことを、ノルムでは全件、行列式の剰余では保存された全部（91 個の素数、9100 個の値）について確かめたもの。浮動小数の結果を「証明済み」とは書かない。

## 7. 利用者の判断が要る点

1. C1、C2、C4、C12 の言い方を直すか、書き足すか（どれも内容は正しい）。
2. C6：英語版の目次から第 7 節の小見出しを外すか（`\subsection*` を `\paragraph` などにする、または日本語版と揃える）。
3. C7、C8：[Ue] の著者名と [GS26] の書誌をどの記録に基づいて書くか。

## 8. 再現の手順

```
cd audit/k125_note_v2
python3 float_bounds.py ../..                                  # 938defbb が要る
git show origin/k125-data:k125data/cert_k125_407525.txt.gz | gunzip > cert_all_b.txt     # この名前で（C12）
python3 norm_recheck.py cert_all_b.txt ; python3 norm_recheck.py cert_all_b.txt 40000 --neg
git archive 938defbb k125v relations | tar -x -C SRC
python3 -O SRC/k125v/span_fast_n.py cert_all_b.txt --rows 4,400 --rows-protect 2 --stop-density 0.5 --primes T.txt --dump d_b.npz
git show origin/k125-data:k125data/R0.txt > R0.txt ; git show origin/k125-data:k125data/R1.txt > R1.txt
python3 det_exact_recheck.py d_b.npz R0.txt R1.txt $(seq 0 49)
bash build_check.sh ../.. bf91f90
python3 compare_ja.py ../../paper/k125.tex ../../paper/k125_ja.tex ; python3 style_check.py ../../paper/k125.tex
```

大きいデータ（証明書、dump、剰余ファイル）はリポジトリに置いていない。
