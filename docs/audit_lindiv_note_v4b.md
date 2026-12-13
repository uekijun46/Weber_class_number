# ノート `paper/lindiv.tex` 第 4 稿の追加分の独立監査（2026-12-13）

- 対象：ブランチ `weekend/lindiv-v4` の 5f0334c → f995cca（27250c5、1640048、f995cca の 3 個の commit）。`git diff 5f0334c f995cca -- paper/ lindiv/ docs/lindiv_v4_changes.md CLAUDE.md` を 1 行ずつ読んだ（英語版 135 行、日本語版 135 行、ほか 183 行）。
- 原典：Horie (2002, JLMS 66)、Horie (2005, Tohoku 57)、Horie (2007, Tohoku 59) を Dropbox の `fetch` で取り出したテキストで読んだ（指定された 3 個の id だけ。`download_link` は使っていない。フォルダのほかのファイルは開いていない）。HH09 は前回の監査で使ったテキストで再確認した。
- 照合した記録：`weekend/literature` の 145585c の `docs/literature.md`「追記（2026-12-13）」、`docs/lindiv_v4_changes.md` の §9、§10。
- 自前のスクリプト：`audit/lindiv_note_v4b/`（`ho07_bound.py`、`gap5_s1.py`、`classes_small.py`、それぞれの出力 `*_out.txt`、`thr2_rerun_out.txt`）。前回の `audit/lindiv_note_v4/` の出力 `*.out` は `.gitignore` の `*.out` によりリポジトリに入っていない（前回の報告に数値を写してある）。検査は `assert` を使わず、浮動小数の値は「証明済み」とは書かない。
- ノートとプログラムは書き換えていない。
- 分類：(A) 主張を壊す誤り、(B) 直すべき誤り（主定理には影響しない）、(C) 改善の提案・文体。

## 要約

- **(A) 0 件、(B) 1 件、(C) 5 件。**
- 前回の B1（注意 4.17 の $p=13$ の差）は正しく直っている。`thr2.py` を f995cca の版で作り直すと `thr2_out.txt` と完全に一致し、$p=13$ の分布 $\{2:3433,3:8473,4:527,5:3327,6:2222\}$ は前回の監査側の計算（`audit/lindiv_note_v4/thr_v4.out` の $U$）と一致する。
- 前回の (C) への対応は、C1、C4、C5、C6、C8、C9 が正しく直っている。C3 を採らない理由と、C7 を一部だけ直した理由は妥当。C2 の対応で入った「all but four」は B1（下）。
- Ho02 の Lemmas 5–7、Ho05b の Lemma 2 の主張と、HH09 の Lemma 3 の証明での使われ方は、ノートの記述と合う。$\ell$ についての条件は $\ell\ne p$ だけ（Ho02 Lemma 5 は $\ell\nmid u$ の形で、HH09 では $u=qp^n$）。
- [Ho07, p. 274] の Proposition 1 の限界を自前に計算した結果は、$p=11$ で $n_0=29$、$1.634\cdot10^6$、$p=13$ で $n_0=30$、$7.178\cdot10^6$。ノートの「約 $1.6\cdot10^6$」「約 $7.2\cdot10^6$」と合う（浮動小数点の計算）。
- 「見つからなかった」が類のすべての $\ell$ についての意味だという論理は正しい。
- 序と §8 の言い方は記録より強くない。
- 日本語版は英語版と一致する。コンパイルは警告なしで、英語版 21 ページ、日本語版 29 ページ。commit された PDF とテキストの差は 0 行。

## (B)

### B1　定理 4.5 の直後の「all but four」は $\ell=19$ で誤り（英語版 l.564、日本語版 l.581）

- 本文：「However, for all but four of these primes, their lemma gives a larger bound than $n_5(\ell)$; see Remark 4.17.」（日本語版「これらの素数のうち4個を除くすべてに対して，彼らの補題は$n_5(\ell)$より大きい限界を与える」）。
- 注意 4.17 の第 3 段落の数（$\{3,11,13,17\}$ を除いて 1〜10 layer 大きい）は、「$|S^*|\le5^s$ から従う限界」と限定して書いてあり、正しい。しかし定理 4.5 の後の文はこの限定がなく、「彼らの補題が与える限界」の主張になっている。
- 該当の 2,939 個の素数のうち $s=1$ のものは $\ell\le21$ の 5 個（$\ell=3,11,13,17,19$）。$s=1$ では、ノート自身が注意 4.17（l.865）で引く [HH12, Lemma 4] から $|S^*|=p+1-f$ になる。これは監査側の導出ではなく、原典にある事実。
- $p=5$ では $V=\{1,i\}$ なので、$T=|S^*|\ell$ として $M=\max((T-1)^2,1)+T^2$ になる（定義どおりの値）。
- $\ell=19$ の計算（`gap5_s1_out.txt`、整数演算）：
  - $(s,f)=(1,2)$、$|S^*|=4$、$T=76$、$M=75^2+76^2=11401$。
  - Lemma 3 が使える最小の $n$ は 6（$5^6=15625>11401$）。
  - $n_5(19)=6$ なので、限界は大きくない（等しい）。
- $|S^*|\le5$ で押さえると $M=94^2+95^2=17861$、最小の $n$ は 7 になり、$\{3,11,13,17\}$ だけが例外になる。原典の事実だけを使っても、例外は $\{3,11,13,17,19\}$ の 5 個。
  - $s\ge2$ の素数は $|S^*|\le5^s$ でも差が 1 以上（前回の `hh_gap5_v4.out` の (a)）で、$|S^*|$ が小さくなっても例外は増えない（前回の (b) でも $s\ge2$ の差は 1 以上）。
- `docs/lindiv_v4_changes.md` §9 の C2 の項は、「正確な $|S^*|$ では 5 個」を C3 と同じ理由（原典にない式）で入れなかったとしている。しかし $\ell=19$ は $s=1$ で、原典の [HH12, Lemma 4] だけで決まるので、この理由は当たらない。
- 直し方の案（どちらか）：
  - 「for all but five of these primes」にし、注意 4.17 に「For $\ell=19$, [HH12, Lemma 4] gives $|S^*|=4$, and their bound equals $n_5(19)$.」の趣旨を 1 文加える。
  - または定理 4.5 の後の文にも「with the bound $|S^*|\le5^s$」の限定を付ける。
- 定理 4.5 を残す判断は変わらない。
- `CLAUDE.md` の「2,939 個の素数のうち 2,935 個で $n_5(\ell)$ より 1〜10 layer 大きく」も同じ限定（$|S^*|\le5^s$）が要る。

## (C)

1. 注意 4.17（l.859、日本語版 l.877）の「The statements of these lemmas contain no condition on $\ell$ other than $\ell\ne p$」。
   - [Ho02, Lemma 5] の条件は「$\ell\nmid u$」。HH09 では $u=qp^n$ なので $\ell\ne p$ と同じになるが、主張そのものの条件は $\ell\nmid u$。
   - 「other than $\ell\ne p$ (in [Ho02, Lemma 5], $\ell\nmid u$, which is $\ell\ne p$ where it is used)」の趣旨にすると正確。
2. §8 (3)（l.1289、日本語版 l.1316）の「the bound of [Ho07] is about $1.6\cdot10^6$ and about $7.2\cdot10^6$」。
   - [Ho07] には Theorem 1 と Proposition 1 の 2 つの限界がある。値は Proposition 1 のもの。
   - Theorem 1 の限界は、自前の計算で約 $2.36\cdot10^6$、約 $1.005\cdot10^7$ で、literature.md と一致する。
   - 「the bound of [Ho07, Proposition 1]」と書くとよい。
3. §8 (3)（l.1292、日本語版 l.1319）の「The cases for $p\in\{11,13\}$ are not mentioned in [MO, Theorem 1.2]」。
   - 直前の文脈では列挙した類を指すと読める。しかし文だけを読むと、$p=11,13$ のすべての類を指すとも読める。
   - ノート自身が、原始根の類（$3\le p\le23$）は [MO, Theorem 1.2(3)] にあると書いている。
   - 日本語版の「$p\in\{11,13\}$の場合は」はこの読み方がさらに強い。
   - 「The cases above for $p\in\{11,13\}$」（「上の $p\in\{11,13\}$ の場合は」）とするとよい。
4. §8 (3)（l.1286、日本語版 l.1313）の「For $s=1$, it was known earlier for $\ell$ above a much larger explicit bound」。
   - 「it」が前の文の「the conclusion」を指すことが分かりにくい。英文の方針（1 文 1 事項、代名詞を避ける）から、「For $s=1$, the conclusion was known earlier for …」がよい。
   - 内容は正しい。自前の計算で $\nu=1$ の $M^f$ は $p=5,7,11,13$ でそれぞれ約 $8.1\cdot10^{14}$、$2.8\cdot10^{27}$、$2.9\cdot10^{59}$、$8.7\cdot10^{75}$ で、表 tab:G の値（最大 $4.9\cdot10^5$）よりずっと大きい。
5. 注意 4.17（l.857）の「The proof of their lemma uses [Ho05b, Lemma 2] and [Ho02, Lemmas 5, 6, and 7]」。
   - [Ho02, Lemma 7] は HH09 の Lemma 3 の証明ではなく、Lemma 3 が使う HH09 の Lemma 2 の証明（p. 557）で使われる。
   - 「The proofs of Lemmas 2 and 3 of [HH09] use …」とすると正確。
   - HH09 の Lemma 2 の主張の仮定は $M<qp^{n-\nu}$ と $n\ge\nu$ だけで、$\ell$ の条件はない（確認した）。

## 確かめたこと

### 1. 前回の指摘への対応（27250c5）

- B1：`thr2.py` の $p=13$ の $V$ は `[0,2,3,4,5,7]` で、HH09 p. 555（$i^{z_1}e^{\pi iz_2/3}=\zeta_{12}^{3z_1+2z_2}$）と合う。
  - f995cca の `lindiv/hh09_compare/` を `/tmp` に取り出し、`python3 thr2.py 200000` を実行した（87.8 秒）。結果は `thr2_out.txt` と完全に一致した（`thr2_rerun_out.txt`）。
  - 英語版、日本語版の「2 to 6」、`lindiv_v4_changes.md` の表、`CLAUDE.md` の「2〜6」も直っている。
- C1：「For $p\in\{11,13\}$, we used an upper bound for $M$. Hence … the true differences may be larger.」は正しい。整数 $n$ は真の最小値の上界なので、$n_p-n$ は真の差の下界になる。
  - 参考：前回の $L$（下界）による $p=13$ の分布も 2〜6 で、範囲は同じ（素数ごとの値は大きくなるものがある）。
- C4、C9(a)、C9(b)、C9(c)、C5、C6：直っている。
  - C5 の「proof of Lemma 2」は、HH09 p. 557 の「$N(\cdot)\equiv0$ と $M<qp^{n-\nu}$ から $=0$」の箇所と合う。
- C7（補題 2.2、l.275–276）：「商は $(E_n/C_n)\otimes\mathcal{O}_i$ で自明でない、したがって真の部分加群で $\ell$ 倍に含まれる」は正しい。
  - 商の形はテンソル積の右完全性による。階数 1 の自由加群で離散付値環なので、真の部分加群は極大イデアル倍に含まれる。
  - 直さなかった部分の理由も妥当。
- C8（補題 4.10 第 3 段、l.692–694）：点 $m+\sum_{i\in I}e_i$、距離の 2 乗 $\sum_{i\in I}(1-r_i)^2+\sum_{i\notin I}r_i^2$、凸性を考える集合の条件はどれも正しい。順序を固定すると $I$ も固定されるので、凸関数になる。
- C3 を採らない理由（原典にない式は使わない方針）は、$s\ge2$ については妥当。ただし $s=1$ は原典にある（B1）。

### 2. 原典との照合（1640048）

- **[Ho02, Lemma 5]（pp. 267–268）。** 仮定は、$u$ が正の整数、$\alpha\in\mathbb{Z}[\zeta_u]$、$\ell$ が $u$ を割らない素数、$\alpha=\omega^\ell$（$\omega\in\mathbb{Q}(\zeta_u)$）。結論は $\alpha^\lambda\equiv\alpha^\ell\pmod{\ell^2}$。
  - HH09 p. 558 の式 (5) で、$\mathbb{Z}[\zeta]$（$\zeta=e^{2\pi i/(qp^n)}$）の中で使われている。
- **[Ho02, Lemma 6]（p. 268）。** $p$ を奇素数に固定した §2 の中の補題。$\xi$ は 1 の原始 $p^{n+1}$ 乗根で、法 $p^n$ の類の部分和についての主張。$\ell$ は出てこない。
  - HH09 p. 559 は法 $qp^{n-\nu}$（$\nu\ge1$ なので $p^n$ より粗いか等しい）で使う。粗い類は細かい類の和なので、そのまま従う。
- **[Ho02, Lemma 7]（pp. 268–269）。** $V$ は $\zeta_{2n_1}^{c_1}\cdots\zeta_{2n_u}^{c_u}$ の集合、$z(\xi)\ge0$（$\xi\ne1$）、$\sum z(\xi)\xi=0$ なら $z=0$。$\ell$ も $p$ も出てこない。
  - HH09 の Lemma 2 の証明（p. 557）で使われている。$z(1)$ の符号は仮定にない。
- **[Ho05b, Lemma 2]（p. 378）。** 仮定は、$\ell$ が $p$ と異なる素数、$\sigma$ が $\mathrm{Gal}(B_n/\mathbb{Q})$ の生成元、$F$ が $\mathbb{Q}(\xi_n)$ に含まれ、$\ell$ の分解体を含む体。$p$ は任意の素数で、$n$ は固定した正の整数。
  - HH09 では $F=\mathbb{Q}(\xi_\nu)$ として、p. 557 で使われている。$\nu\le n$ は $p^{2\nu}\mid qp^n$ から従う。
- HH09 の Lemma 3 の証明（pp. 557–559）が引く外部の補題は、上の 4 個だけ。HH09 の Lemma 1 は使われない。
- [Ho07, Lemma 8]（p. 270）：仮定は $F=\mathbb{Q}(\sqrt{p^*})$ と $\ell\mid h_n/h_{n-1}$、結論は $M\ge p^n$。$M$ は p. 268 で、$V$ から $\{0,\dots,(p+3)\ell/2\}$ への写像で定義されている。
  - HH09 の Lemma 3 で $\nu=1$、$|S^*|=(p+3)/2$ とした形で、「同じ形の補題」という書き方は正しい。
  - HH09 は p. 565（と p. 568）で「Lemma 3 (or [6, Lemma 8])」と引いている。
- [Ho07, Theorem 1]（p. 262）と [Ho07, Proposition 1]（p. 274）：$p$ は奇素数（§2）、$F=\mathbb{Q}(\sqrt{p^*})$ で、限界以上の $\ell$ で $B_\infty$ の $\ell$ 類群が自明。
  - 「$\ell\equiv q^2\pmod{p^2}$（$q$ は原始根）」と「$(s,f)=(1,(p-1)/2)$」が同じであることは、法 $p^2$ の剰余類を数えて確かめた（`ho07_bound_out.txt`：類の数 4、12、40、24）。
- [Ho07] が扱うのは、$F$ が 2 次体の場合（§2）と、$p=3$（§3）、$p=2$（§4）だけ（序と節の見出し）。$p=11$ の $f=2$、$p=13$ の $f\in\{3,4\}$ の結果はない、という記述は正しい。
- [Ho05b, Theorem 1]（p. 375）：仮定は $\ell^{\varphi(q)}\not\equiv1\pmod{qp^\nu}$、$\ell\nmid H$、$\ell\ge M^f$ で、$B_\infty$ の $\ell$ 類群が自明。
  - $\nu=1$ では、条件は $\ell^{p-1}\not\equiv1\pmod{p^2}$、つまり $s=1$。$H$ は次数 $p^{2\nu-1}/q=1$ の体 $\mathbb{Q}$ の類数で $1$。「For $s=1$ … [Ho05b, Theorem 1]」は正しい。
- 文献表：Ho02（J. London Math. Soc. (2) 66 (2002), 257–275）、Ho05b（Tohoku Math. J. (2) 57 (2005), 375–394）は、原典の 1 ページ目と合う。

### 3. [Ho07] の限界の計算（`ho07_bound.py`、mpmath 50 桁、浮動小数点）

| $p$ | Proposition 1 の $n_0$ | Proposition 1 の限界 | Theorem 1 の限界 |
|---|---|---|---|
| 5 | 15 | 30922.5 | 47674.6 |
| 7 | 13 | 44553.8 | 73066.1 |
| 11 | 29 | $1.634\cdot10^6$ | $2.356\cdot10^6$ |
| 13 | 30 | $7.178\cdot10^6$ | $1.005\cdot10^7$ |

- $n_0$ を定める不等式をみたす $n$ の集合は、どの $p$ でも $\{1,\dots,n_0\}$ だった（$n<400$ で確認）。
- Lemma 6 の右辺は、$(p,n)=(5,14)$ で 27010.9、$(7,13)$ で 44553.8。HH09 の有限の範囲 $\ell\le26959$（p. 565）、$\ell\le44543$（p. 568）と、literature.md の値とも合う。
- 注意：p. 262 の $\Lambda$ の式は、取り出したテキストでは分数線の範囲があいまい。$\Lambda=\log(\cdots)+(\log(p/\pi)+\pi^2/(2p^4))/(2\varphi(p-1))$ と読むと literature.md の値になる。もう一方の読み方では、Theorem 1 の限界が Proposition 1 の限界より小さくなり、「より良い限界」という p. 274 の位置づけと合わない。ノートが使うのは Proposition 1 だけなので、影響はない。

### 4. 「見つからなかった」の論理（§8 (3)）

- 「In the rest of this item, we mean the conclusion for all primes $\ell$ with the given invariants」により、主張は類全体についての結論に限られる。
- 大きい $\ell$ についての部分的な結果（定理 MO の $\ell>G$、[Ho05b] の $s=1$、[Ho07] の $f=(p-1)/2$）は、どれも明記されている。
- 列挙した 11 個の類のそれぞれに、$13<\ell\le G(p,s,f)$ の素数がある（`classes_small_out.txt`。最小はそれぞれ 31、43、149、29、41、31、43、31、29、31、17）。したがって、定理 MO と [HH12]（$\ell\le13$）を組み合わせても類全体は出ない。
- $p=11$ の $f=5$、$p=13$ の $f=6$ では、[Ho07] の限界（$1.6\cdot10^6$、$7.2\cdot10^6$）が $G$（189.3、304.7）より大きいので、[Ho07] を加えても類全体は出ない。
- 「見つからなかった」の対象の分類は、定理 B の証明の不変量の列（l.1238–1241）と照合した。$p=5$ は $f=2$、$f=4$ が既知。$p=7$ は $f=3$、$f=6$ が既知。$p=11$、$p=13$ は $f=p-1$ だけが既知。残りがちょうど列挙されている。

### 5. 序と §8 の言い方

- 序（l.176）の「In the literature that we checked (see Section 8), we have not found …」は、§8 (2) と (3) の調べ方の記述、および literature.md の記録より強くない。
- §8 (3)（l.1288）の「In the literature that we checked, we did not find …」も同じ。
- literature.md の「残る未読の文献」（Horie–Horie Acta Arith. 2008、Fukuda–Komatsu 2010 など）があるので、「調べた範囲で」の限定は必要で、現在の書き方は適切。
- 「We checked these statements and their use in [HH09], but we did not check the proofs of these lemmas line by line.」は、literature.md の記録（証明は 1 行ずつは確かめていない）と合う。

### 6. 日本語版、コンパイル、PDF

- 日本語版の差分 135 行を英語版の差分と 1 文ずつ対照した。英語版より強い訳はない。
  - 「ずっと大きい」は much larger、「4個を除くすべて」は all but four で、同じ強さ。
  - (C) 3 の「$p\in\{11,13\}$の場合は」だけ、英語版より広く読める。
- 前回と同じ比較スクリプト（`/tmp` に置いた `compare_ja3.py`）の結果：ラベル 49、`\cref` 172、`\cite` 77、`\cite` の注 43、`\bibitem` 25 は英語版と日本語版で同じ。定理類の環境 45 個は同じ並びで、表 3 個の数も同じ。数式の列の差は前回と同じ種類（語順）だけ。
  - `lindiv_v4_changes.md` §10 の「`\cref` 171」は 1640048 の時点の数。f995cca の序で `\cref{sec:literature}` が 1 個増えて 172 になった。
- f995cca の `paper/` を `/tmp` に取り出してコンパイルした。英語版 `latexmk -pdf` は 21 ページ、日本語版 `lualatex` を 3 回で 29 ページ。どちらも警告 0。
- 作り直した PDF と commit された PDF の `pdftotext` の差は、英語版も日本語版も 0 行。

## 確かめていないこと

- Ho02 の Lemmas 5–7、Ho05b の Lemma 2 の証明の 1 行ごとの正しさ（主張と仮定と使われ方だけを照合した）。HH09 の Lemma 2、3 の証明の 1 行ごとの検算。
- Ho05b の Lemma 2 の証明が使う同じ論文の Lemma 1 と、Fröhlich、Iwasawa の結果。
- [MO, Theorem 1.2] の原典（前回と同じく未読）。§8 (3) の「not mentioned in [MO, Theorem 1.2]」は確かめていない。
- literature.md が未読として挙げる文献（Horie–Horie, Acta Arith. 135 (2008) など）に、§8 (3) の類の結果があるかどうか。
- [Ho07] の Theorem 1 の $\Lambda$ の式の読み方（上の §3 の注意。ノートには影響しない）。
- 第 4 稿で変わっていない部分の読み直し。

## 追記：110e3aa の確認（2026-12-13）

- 対象：`git diff f995cca 110e3aa -- paper/ docs/lindiv_v4_changes.md CLAUDE.md` を 1 行ずつ読んだ（英語版、日本語版それぞれ 20 行、`lindiv_v4_changes.md` §9 の訂正と §11、`CLAUDE.md` の 1 段落）。
- **(A) 0 件、(B) 0 件、(C) 0 件。** 上の B1 と (C) 1〜5 は、すべて正しく直っている。新しい誤りや、記録より強い記述は見つからなかった。

### 各指摘の対応

- **B1：直っている。**
  - 定理 4.5 の後の文（英語版 l.563–564）は「for all but five of these primes, the bound that we obtain from Lemma 3 of [HH09] is larger than $n_5(\ell)$」になった。
  - 注意 4.17（l.883–885）に、$\ell=19$ の計算が加わった：$(s,f)=(1,2)$、[HH12, Lemma 4] で $|S^*|=4$、$M=75^2+76^2=11401<5^6$、$n\ge6=n_5(19)$。これは `gap5_s1_out.txt` と一致する。
  - 結論の 1 文「$\ell\in\{3,11,13,17,19\}$ を除いて大きい」も正しい。2,939 個のうち $s=1$ の素数はこの 5 個だけで、$s\ge2$ は $|S^*|\le5^s$ でも差が 1 以上だから。
  - 「$\{3,11,13,17\}$ を除いて」（$|S^*|\le5^s$ による比較）との関係も、文の順で分かる。
  - `CLAUDE.md` の「2,934 個（例外は $\ell=3,11,13,17,19$）」と、`lindiv_v4_changes.md` §9 の訂正、§11 も合っている。
- **(C) 1：直っている。** 「[Ho02, Lemma 5] は $\ell\nmid u$ を仮定し、[HH09] では $u=p^{n+1}$ で使われる」は正しい。HH09 p. 558 で使うのは $\mathbb{Z}[\zeta]$、$\zeta=e^{2\pi i/(qp^n)}$、$q=p$。
- **(C) 2〜4：直っている。** 「[Ho07, Proposition 1]」、「The cases above for $p\in\{11,13\}$」（日本語版「上に挙げた$p\in\{11,13\}$の場合は」）、「the conclusion was known earlier」。
- **(C) 5：直っている。** 「Their proof of this lemma uses [HH09, Lemma 2]. The proofs of Lemmas 2 and 3 of [HH09] use …」は、HH09 pp. 556–559 の構成と合う。
  - 定理 4.5 の後の文を「the statements of Lemmas 2 and 3 of [HH09]」に広げたことも正しい。HH09 の Lemma 2 の仮定は $M<qp^{n-\nu}$、$n\ge\nu$、$j\in H$ だけで、$\ell$ の条件はない。

### 日本語版、コンパイル、PDF

- 日本語版の差分は英語版と 1 文ずつ対応する。英語版より強い訳はない。「5個を除くすべて」「大きくないのは…だけ」は英語版と同じ内容。
- 比較スクリプト（前回と同じ）の結果：ラベル 49、`\cref` 172、`\cite` 83、`\cite` の注 47、`\bibitem` 25 は英語版と日本語版で同じ。定理類の環境 45 個は同じ並びで、表 3 個の数も同じ。数式の列の差は以前と同じ種類（語順）だけ。
- 110e3aa の `paper/` を `/tmp` に取り出し、commit された PDF を消してからコンパイルした。英語版 `latexmk -pdf` は 22 ページ、日本語版 `lualatex` を 3 回で 30 ページ。どちらも警告 0。
- 作り直した PDF と commit された PDF の `pdftotext` の差は、英語版も日本語版も 0 行。ページ数も同じ。
