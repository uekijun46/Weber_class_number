# ノート `paper/lindiv.tex` 第 4 稿：第 3 稿からの変更点

日付：2026-12-12。ブランチ `weekend/lindiv-v4`（`origin/main` の c417b3b から）。対象は `paper/lindiv.tex`（英語版、正）と `paper/lindiv_ja.tex`（日本語版）。第 3 稿は commit 3c39036（= c417b3b のノート）。この文書は、第 4 稿を監査する人が読むためのもの。

入力にしたもの：

- 第 3 稿の独立監査 `docs/audit_lindiv_note_v3.md`（ブランチ `weekend/audit-lindiv-v3`。(A) 0、(B) 3、(C) 12）。
- 文献の確認 `docs/literature.md`（ブランチ `weekend/literature`）の「追記（2026-12-11）：作業 C」と「追記（2026-12-12）」、`lindiv/hh09_compare/`（同じブランチ）。
- 利用者の方針（2026-12-12）。

ページ数：英語版 20 → 21 ページ、日本語版 27 → 28 ページ（第 4 稿の監査への対応のあとは 29 ページ。§9）。

## 0. 要点

- 主定理（定理 A、定理 B）の主張は変えていない。
- 監査の (B) 3 件は全部直した（§1）。
- (C) は 12 件中 10 件を直した。直さなかったのは C6 の一部と C7（§2）。
- **定理 4.5（`thm:large5prime`）と `small_ell.py` の計算は、証明の中に残した。** 利用者の方針は「$p=5$、$\ell-1\le5^s(5^s-1)$ の場合は Horie–Horie の Lemma 3 の引用で扱い、定理 4.5 を格下げするか削る」だったが、そうすると証明に穴が開くことが分かった（§3）。利用者の確認が要る点。
- 注意 4.17（`rem:HH`）を原典に基づいて書き直した（§4）。
- 文献を 3 本加えた（Fukuda–Komatsu 2009、Morisawa 2009、Horie–Horie PJA 2009）。§1、§2、§8 の典拠を直した（§5）。新しさの主張は強めていない。

## 1. 監査の (B) への対応

### B1（例外の layer の扱いの記述）

- 補題 2.3 の後の文（英語版の旧 l.292）：「If a layer does not satisfy the condition of Lemma 2.3, then the programs test the gcd condition」を削り、「The programs use one of the two conditions, depending on $s$ and on the range of $\ell$; see Section 6.2.」に替えた。
- §6.2（新しく `\label{subsec:programs}` を付けた）に、監査の文案を基にした段落を加えた：$s\ge3$ では gcd の条件、$s\le2$ ではまず補題 2.3 の条件を調べ、通らなければ $p\in\{11,13\}$ のプログラムは同じ $R$ で gcd の条件を、$p\in\{5,7\}$ のプログラムは次の素数 $R'\equiv1\pmod{2\ell p^{n_c(\ell)}}$ を試す。$p=5$、$\ell<10^6$ は以前のプログラム（`units2.py`）で、全 layer で gcd の条件を調べる。旧文「For a few layers, the condition of Lemma 2.2 does not hold with $R$」は「the test of the generating program fails with $R$」に直した。
- 根拠：`lindiv/units3.py` の冒頭の説明と `certify`（l.245〜301：`use_gcd = s >= 3`、`if not ok and p >= 11` で gcd、それ以外は `rest` に残して次の $R=1+k\cdot2\ell p^{\text{top}}$ へ）、`lindiv/units2.py` の冒頭、`lindiv/README.md` l.79、l.239、`lindiv/README_p7.md` l.130、l.145。`cert_gen.py` は `units3.certify` を使う。

### B2（序の「Verification」の限定）

「…then checked the mathematics and the computations, to the extent that is described in Section 9. That section also states what was not checked.」に直した（監査の指摘どおり「to the extent described in Section 9」を戻した）。

### B3（§9 の 3 か所）

監査の文案を基に直した。

1. $p\in\{5,7\}$、$10^6\le\ell<10^7$：「with two exceptions. For $p=5$, the 792 layers of the 35 lines with $s\ge7$ were recomputed only by the verifier, in a run by the instance that wrote the programs. For $p=7$, the exception is noted in Table 2.」根拠：`docs/audit_cert.md` l.144、l.204。
2. 4 個の大きい範囲：「For $p\in\{5,11,13\}$, an auditor generated some intervals again and compared the SHA-256 values … For $p=7$, the instance that wrote the programs generated 3 intervals again; the auditor compared the SHA-256 values and generated 250 lines of these intervals again. The auditors then checked all lines of these intervals with new programs, and they recomputed the gcd condition of Lemma 2.2 for all their layers, except 184 layers for $p\in\{11,13\}$.」根拠：`docs/audit_big.md` の §0（B2 (a)）と §8、`docs/audit_lindiv_p11_p13_1e7.md` l.25、l.140、l.163。
3. 「checked all lines」は記録と合うので残した。

あわせて §9 の 2 項目を事実に合わせて更新した（監査の指摘ではないが、第 3 稿の監査が済んだことで古くなった記述）：

- 「This note」：第 3 稿が別の監査者の監査を受け、数学的な主張に誤りはなく、計算と検証の記述の訂正を求められ、それを入れたこと。第 3 稿から第 4 稿への変更は監査を受けていないこと。
- 「$p=5$ and $(s,f)=(2,2)$」：「この検証器の実行は監査を受けていない」を、「第 3 稿の監査者が実行の記録を読み、無作為な 9,531 行（約 2 %、251,404 個の layer）を自前の実装で計算し直して失敗 0」に替えた（監査報告 §6）。

## 2. 監査の (C) への対応

| 指摘 | 対応 |
|---|---|
| C1（ファイルの行の列） | 直した。§6.2：行は $\ell,s,f,n_p(\ell)$ と $R$。$n_c(\ell)$ は $p\in\{5,7\}$、$\ell\ge10^6$ の行だけにある、とした。 |
| C2（要旨の「円単数で扱う」） | 直した。要旨の最後を「we treat the layers below $n_p(\ell)$ by computations」にした（中間の layer の判定を含む言い方。長く書くと 1 ページ目が 2pt はみ出したので、詳しくは序の 3 段階の説明に任せた）。 |
| C3（「$\ell>13$ の定理 A は文献にない」） | 直した。序と §8 (2) を「a statement like Theorem A that covers all primes $\ell$ up to a bound larger than 13」にした。 |
| C4（凸性） | 直した。補題 4.10 の第 3 段：$r_i$ の大小の順序を固定した集合の上で凸、その閉包が多面体、とした。監査の「単体」ではなく「多面体」と書いた（順序の単体と超平面 $\sum r_i=k$ の交わりは一般に単体でないため）。 |
| C5（補題 2.2 の証明の暗黙の段） | 直した。(a) 補題の前に、$\Phi_{p^n}(X)=\Phi_{p^r}(X^{p^{n-r}})=\prod_iP_i(X^{p^{n-r}})$ と、各 $P_i(X^{p^{n-r}})$ が既約である理由（根が原始 $p^n$ 乗根で、次数が $p^n$ を法とする $\ell$ の位数）を書いた。(b) 「by Lemma 2.1(2)」の段を 3 文に分けた：$(E_n/\{\pm1\})\otimes\mathcal{O}_i$ は階数 1 の自由加群、$C_n$ の像は真の部分加群なので $\ell$ 倍に含まれる、よって $\eta_n$ の $\mathcal{O}_i/\ell\mathcal{O}_i$ 成分は 0。$E_n/\pm E_n^\ell$ は因子ごとの成分の直和。旧文の「この因子の上では全単射」は議論に要らないので削った。 |
| C6（$\tau$、$\beta$、$a$ の再使用） | 一部直した。命題 3.3 の証明の局所的な $\beta=\delta\tilde\alpha$ をやめて $\delta\tilde\alpha$ と書いた。定理 4.4 の証明の整数 $a,a'$ を $k,k'$ にした。**直さなかった**：補題 2.2 の $\beta$（$\mathbb{F}_R^\times$ の位数 $\ell$ の元）、補題 4.10・4.14 の $\beta\in\mathcal{O}$、命題 5.3 の証明の $\beta_\gamma$、§2 と §4.9・§4.13 の $\tau$。理由：どれもその補題や小節の中だけで定義して使っており、互いに参照しない。§4.9・§4.13 の $\tau$ は同じ役割（$\zeta$ の作用を与える巡回置換）で、名前を替えると対応が見えにくくなる。 |
| C7（補題 4.7 の冗長な仮定 $n\ge3s-1$） | **直さなかった。** 理由：害がなく、仮定を明示しておくほうが $N=n-s+1\ge2s$ などの読み取りが速い。監査も「冗長だが害はない」。 |
| C8（注意 4.17 で $p=5$、$s\ge2$ の比較がない） | 直した（§4。$s\ge2$ では自前の閾値が約 $s-1$ layer 小さいこと、$\ell<2\cdot10^5$ の計算機による比較）。 |
| C9（「$n_c(\ell)$ は多くの場合 $2s+7$ に近い」） | 直した。記録で確かめられる形に替えた：「For $10^6\le\ell<10^7$, the records of the computations give $6\le n_c(\ell)-2s\le10$ for all primes $\ell$ except one prime for $p=7$.」根拠：$p=5$ は `docs/audit_cert.md` l.164（6〜10）、$p=7$ は `docs/audit_cert_p7.md` l.172（6〜10 と、$\ell=3376853$ の 26）。$10^7\le\ell<10^8$ は 3 区間の記録しかないので書かなかった。 |
| C10（検証器の `layers:a:b` は著者の追加） | 直した。§6.2 に「Later, the instance that wrote the generating program added to the verifier an option that selects a range of layers.」を加えた。 |
| C11（2 番目の素数の合同式と $\zeta$ の規則） | 直した。§6.2：「the line contains another prime, which satisfies the same congruence and is used with the same rule for $z$」。根拠：`units3.py` の `certify` で、次の $R$ も $1+k\cdot2\ell p^{\text{top}}$ で、$z$ は同じ規則で取る。監査の 180 個の確認とも合う。 |
| C12（日本語版の `\cref` の分割） | 直した。日本語版も `\cref{thm:A,thm:B}`（出力は「定理 A，B」）。 |

## 3. 定理 4.5 の扱い（利用者の確認が要る点）

**結論：定理 4.5 と `small_ell.py` の計算は証明の中に残した。Horie–Horie の Lemma 3 は注意 4.17 で比較として引用するだけにした。**

理由：Lemma 3 は $\ell-1>5^s(5^s-1)$ に当たる仮定を持たないが、その閾値は $p=5$、$s\ge2$ では $n_5(\ell)$ より大きい。$\ell-1\le5^s(5^s-1)$ の素数は $s$ が $\ell$ に比べて大きい素数なので、この差がそのまま問題になる。ノートの計算（円単数の証明書と配置）は $n<n_5(\ell)$ の layer しか扱っていないので、定理 4.5 を Lemma 3 に置き換えると、$n_5(\ell)\le n<n_{\mathrm{HH}}(\ell)$ の layer がどこにも扱われない。

数値（`lindiv/hh09_compare/gap5.py`、出力 `gap5_out.txt`。整数の計算だけ。独立の確認は受けていない）：

- 対象は $\ell<10^8$、$\ell-1\le5^s(5^s-1)$ の素数 2,939 個（ノートの 417 + 926 + 1,596 と一致）。
- $n_{\mathrm{HH}}(\ell)$ を「$5^{n+1-s}>(5^s\ell-1)^2+(5^s\ell)^2$ をみたす最小の $n\ge2s-1$」とした。これは Lemma 3（$p^{n+1-s}\le M$）、$p=5$ での $M$ の定義（$M=\max((T-1)^2,1)+T^2$、$T=|S^*|\ell$。p. 556）、$|S^*|\le5^s$（p. 552）から従う閾値。
- $n_{\mathrm{HH}}(\ell)-n_5(\ell)$ の分布：0 が 4 個（$\ell=3,11,13,17$、どれも $s=1$）、1 が 14、2 が 53、3 が 182、4 が 751、5 が 1,335、6 が 480、7 が 98、8 が 19、9 が 2、10 が 1。差はおおよそ $s-1$ か $s$。
- Theorem 1 の証明の上界 $M<(2|S^*|\ell)^2$ を使うと差はさらに大きい（$\ell=11$ だけ 0、ほかは 1〜10）。$|S^*|$ を観察した式 $5^s-f+1$ にしても、$s\ge2$ では差は 1 以上（一時的な計算。リポジトリには置いていない）。

したがって、利用者の方針の「$\ell-1\le5^s(5^s-1)$ の場合は Lemma 3 の引用で扱う」は、追加の計算（$n_5(\ell)\le n<n_{\mathrm{HH}}(\ell)$ の layer の円単数の証明書など）なしにはできない。「定理 4.5 を Remark に格下げする」と証明に穴が開くので、自然なほうとして「定理 4.5 を残す」を選んだ。$\ell=3,11,13,17$ の 4 個だけなら Lemma 3 で済むが、4 個のために証明を二通りに分ける利点はないので、それもしていない。

利用者に選んでほしい選択肢：

1. 今のまま（定理 4.5 と `small_ell.py` を残し、Lemma 3 は比較として引く）。
2. $n_5(\ell)\le n<n_{\mathrm{HH}}(\ell)$ の layer（2,939 素数、合計で約 14,000 個の layer。$s$ は最大 10、$n$ は数十まで）の円単数の証明書を新しく計算し、独立に検証してから、定理 4.5 を Remark に格下げする。$p^s$ が大きい行は `units_big.py` の範囲で、計算と監査に手間がかかる。監査済みの `small_ell.py`（2 本の独立なプログラムで確認済み）を、未監査の新しい計算に置き換えることになる。

ノートの本文では、定理 4.5 の直後に 1 文（「Lemma 3 of Horie and Horie does not need the assumption …, but for these primes it gives a larger bound than $n_5(\ell)$; see Remark 4.17.」。第 4 稿の監査の C2 を受けて「The statement of Lemma 3 … contains no assumption like …, but for all but four of these primes it gives a larger bound …」に直した。§9）を加え、注意 4.17 に上の数値（2,939 個、$\{3,11,13,17\}$ を除いて 1〜10 layer 大きい）を書いた。

## 4. 注意 4.17（`rem:HH`）の書き直し

利用者の方針（原典に基づく比較、$S^*$ の定義を 1 文、$p=5$ の具体的な上界、$p=7,11,13$ では Lemma 3 の閾値が数 layer 良いこと、数値は計算機によるもので独立の確認を受けていないこと、「lattice geometry」を直す）に従った。§9 に「引かれている補題は確かめていない」とは書いていない。

各文と典拠（すべて `docs/literature.md` の 2026-12-11 と 2026-12-12 の節の記録と照合した。利用者が示した事実と literature.md の記述に食い違いはなかった）：

| 文 | 典拠 |
|---|---|
| Lemma 3：$\ell\mid h_n/h_{n-1}$、$n\ge2s-1$ なら $p^{n+1-s}\le M$。すべての奇素数 $p$、$\ell\ne p$ | HH09 Lemma 3（p. 557）。仮定は「$\ell\mid h_n/h_{n-1}$」と「$p^{2\nu}\mid qp^n$」だけ（$p$ 奇素数で $n\ge2\nu-1$）。$\ell$ は $p$ と異なる素数（p. 551） |
| $\nu$ は $s$ | HH09 p. 551 の定義、HH12 p. 1072 の言い換え |
| $M$ は p. 556 で $S^*$ を使って定義、$S^*$ は分解体の整数環から定義（1 文） | HH09 pp. 551–552、p. 556 |
| $|S^*|\le p^s$、$M<((p-1)|S^*|\ell/2)^{\varphi(p-1)}$ | HH09 p. 552、Theorem 1 の証明（p. 560）、HH12 Lemma 3（pp. 1080–1081） |
| $s=1$ なら $|S^*|=p+1-f$ | HH12 Lemma 4（p. 1081） |
| $p=5$ で $M<2|S^*|^2\ell^2$ | $M$ の定義から（$V=\{1,i\}$、$\mathfrak{N}=(\psi(1)-1)^2+\psi(i)^2$）。HH09 p. 565 が $f=2$ で同じ計算（$M<32\ell^2$） |
| $p=5$、$f=2$ に追加の条件なしで使っている | HH09 p. 565 |
| $s=1$：$50\ell^2$、$32\ell^2$、$8\ell^2$ | 上の 2 行から（$|S^*|=5,4,2$） |
| $s\ge2$：$5^{n+1-3s}\ge2\ell^2$ と $5^{n+1-2s}\ge8\ell^2$、約 $s-1$ layer | 式の比較 |
| 2,939 個の素数で 1〜10 layer 大きい | `gap5.py`（§3） |
| $\ell<2\cdot10^5$ の比較：$p=5$、$s=1$ で差は高々 1、$s\ge2$ で 1〜5（23 個は等しい）、$p=7$ で 2〜4、$p=11$ で 2〜6、$p=13$ で 2〜6（第 4 稿では 3〜7 と書いていたが、`thr2.py` の $p=13$ の $V$ の誤りによるもので、第 4 稿の監査の B1 で直した。§9）。Theorem 1 の上界では 1〜4、1〜5、1〜5 | `lindiv/hh09_compare/thr2_out.txt`（ブランチ `weekend/literature` の作業 C の計算。$|S^*|$ は $s\le2$（$p=5$ は $s\le3$）で定義から計算、他は $p^s$。$M$ は $p=5,7$ で頂点での最大、$p=11,13$ で区間演算の上界） |
| 「独立の確認は受けていない」 | 事実 |
| 証明の違い：どちらも $p$ の上の素イデアルの高い冪で割れる $\mathbb{Z}[\zeta_{p-1}]$ のイデアルを使う。こちらは格子の被覆半径、HH09 は「そのようなイデアルの 0 でない元のノルムは大きい」（Lemma 2） | literature.md の HH09 Lemma 2（p. 556–557）の記録 |

第 3 稿にあった「by about two layers for $p=7$ and $p=11$, and by about 1.5 layers for $p=13$」（$|S^*|\le p^s$ と Theorem 1 の上界による見積もり）、「$5^n\ge100\ell^2$」、「As far as we see」、「we have not checked all assumptions of their lemma」は削った。

`lindiv/hh09_compare/` の 4 個のファイル（`sstar.py`、`sstar_out.txt`、`thr2.py`、`thr2_out.txt`）はブランチ `weekend/literature` から内容を変えずに写した（ノートがこのディレクトリを参照するため）。ただし第 4 稿の監査の B1 への対応で `thr2.py` の 1 行と `thr2_out.txt` を直したので（§9）、`weekend/literature` の同じファイルとはマージで衝突する。こちらの版が正しい。`gap5.py` と `gap5_out.txt` を新しく加えた（リポジトリの根から `python3 lindiv/hh09_compare/gap5.py 100000000`、約 1 分）。`thr2.py` は `sstar_out.txt` を読むので、そのディレクトリで実行する。

## 5. 文献の変更

- 文献表に 3 本を加えた（書誌は `docs/literature.md` の記録から。巻号の no. は既存の項目に合わせて省いた）：
  - `FK09`：T. Fukuda, K. Komatsu, Weber's class number problem in the cyclotomic $\mathbb{Z}_2$-extension of $\mathbb{Q}$, Experiment. Math. 18 (2009), 213–222。
  - `HH09b`：K. Horie, M. Horie, The ideal class group of the $\mathbb{Z}_{23}$-extension over the rational field, Proc. Japan Acad. Ser. A Math. Sci. 85 (2009), 155–159。
  - `Mo09`：T. Morisawa, A class number problem in the cyclotomic $\mathbb{Z}_3$-extension of $\mathbb{Q}$, Tokyo J. Math. 32 (2009), 549–558。
- §1「The method」：旧文「Fukuda and Komatsu used this three-step method for $p=2$ [FK3], and Morisawa used it for $p=3$ [Mo12, FKM]」を、「a method of this kind」として、$p=2$ は [FK09, Theorem 1.2]（大きい layer の閾値）と [FK09, Lemma 3.1]（円単数の計算）、$p=3$ は [Mo09, Theorem 2 and Lemma 4] を典拠にし、[FK3]、[Mo12, FKM] は「see also」にした。「three-step」は外した（FK09、Mo09 は 2 段で、中間の段に当たるのは FK3 などの議論。§5 の定理 5.1 の前の文はそのまま）。
- §2、補題 2.3 の後：「Criteria of the same kind are used for $p=2$ in [FK09, Lemma 3.1] and for $p=3$ in [Mo09, Lemma 4].」を加えた（literature.md：どちらも Aoki–Fukuda の Lemma 1 の特別な場合で、補題 2.2 と同じ型の判定）。literature.md の案の「§3（874 行）」は第 5 節の定理 5.1 の前の文を指すように見えるが、そこは中間の layer の判定（FK3 の議論）の話なので、Lemma 3.1・Lemma 4 は補題 2.2 の後に置いた。
- §8 (1)：「a lattice argument of the same kind」を削り、「Our proofs differ from the proof in [HH09]; see the end of Remark 4.17.」にした。
- §8 (3)：$f=p-1$ の類の典拠を「Horie [Ho05, Propositions 1 and 2] for $p\in\{5,7\}$ and Horie and Horie for $3\le p\le23$; see [MO, Theorem 1.2(3)] and [HH09b, p. 155]」にした（PJA 2009 の序文。$p\le19$ は先行論文 [1–4] の結果として述べられ、$p=23$ はその論文の Theorem）。
- §8 (3)：$p=11,13$、$f\ne p-1$ の類について「We read [HH12] and [HH09b] and found no result on these cases there.」を加えた。Horie (2007) は未読のまま明記し、「we do not know whether the conclusion is known」は残した。
- 「Horie 2005」：ノートの `Ho05` は Proc. Japan Acad. Ser. A 81 (2005), 40–43（文献表のとおり）。本文で Propositions 1、2 を明記して特定した。HH09 の Lemma 3 の証明が引く「[5] = Tohoku Math. J. 57 (2005)」はノートでは引用していない（利用者の方針で、引用先の補題の確認には触れない）。
- §8 (2) の「For $p=2$ and $p=3$ … all primes $\ell<10^9$ [FK3, FKM]」と MathSciNet の検索の記述は変えていない（FK09 の Corollary 1.3 は $\ell<10^7$、Mo09 の Corollary 1 は $\ell<10^4$ で、より古い範囲なので加えなかった）。
- 新しさの主張は強めていない（「We do not claim that the method is new」「We do not regard these theorems as new」はそのまま。C3 の直しで、かえって弱めた）。

## 6. その他の変更

- 日付と稿の番号（英語版 December 12, 2026、fourth draft。日本語版も同じ）。
- 節の見出しの数式に `\texorpdfstring` を付けて hyperref の警告（第 3 稿でも英語版 13 件、日本語版 13 件あった）をなくした。日本語版は `\RequirePackage{fix-cm}` で cm フォントの 4.5pt の警告（第 3 稿から 4 件）をなくした。どちらも出力の見た目は変わらない。
- 新しい `\label`：`subsec:programs`（§6.2）。番号はほかに変わっていない（注意 4.17 などの番号は第 3 稿と同じ）。

## 7. 確かめたこと

- コンパイル：英語版 `latexmk -pdf`（21 ページ）、日本語版 `lualatex` 3 回（28 ページ）。どちらも警告なし（未定義の参照、overfull、hyperref、フォント）。
- `audit/lindiv_note/compare_ja.py`：ラベル 49 個、`\cite` 66 個、`\cite` の注 34 個、文献 23 個は英語版と日本語版で同じ並び。`\cref` は 169 個で集合として同じ（並びの違いは語順によるもので、第 3 稿からある 4 か所と、§9 の 1 か所）。数式の列の差は、第 3 稿の比較（`/tmp` で同じスクリプトを第 3 稿にかけた）と比べて、語順と「高々 1」「$0$ でない」のような地の文と数式の書き分けによるものだけ。
- 注意 4.17 の数値は `gap5_out.txt` と `thr2_out.txt` に合わせた。

## 8. 監査で見てほしい点

- 補題 2.2 の証明の書き直し（C5）：$\mathcal{O}_i$ 成分と $E_n/\pm E_n^\ell$ の分解の議論。
- 補題 4.10 の第 3 段（C4）の書き方。
- 注意 4.17 の各文が原典（または literature.md の記録）と合うか。特に「$p=5$ で $M<2|S^*|^2\ell^2$」「$s=1$ で $|S^*|=p+1-f$」、$\ell<2\cdot10^5$ の比較の数（`thr2_out.txt`）、2,939 個の比較（`gap5.py` を自前で作り直して確かめてほしい）。
- §6.2 の生成プログラムの動作の記述が `units2.py`、`units3.py`、`cert_gen.py` と合うか。
- §9 の記述が監査報告の記録と合うか（B3 の 3 か所と、「This note」「$(2,2)$」の更新）。
- 日本語版が英語版より強い主張になっていないか（新しい段落：§2 の判定の典拠、注意 4.17、§6.2、§8、§9）。

## 9. 第 4 稿の監査への対応（2026-12-12）

監査報告は `docs/audit_lindiv_note_v4.md`（ブランチ `weekend/audit-lindiv-v4`）：(A) 0、(B) 1、(C) 9。英語版を先に直し、日本語版を合わせた。主定理の主張は変わらない。

### B1（注意 4.17、$p=13$ の差）

- 原因：`lindiv/hh09_compare/thr2.py` の $p=13$ の $V$ が HH09 p. 555 の定義と合っていなかった。p. 555 の $V$ は $i^{z_1}e^{\pi i z_2/3}$（$0\le z_1<2$、$0\le z_2<3$）で、$\zeta_{12}^{3z_1+2z_2}$ だから指数は $\{0,2,3,4,5,7\}$。`thr2.py` の該当の 1 行をこれに直し、`python3 thr2.py 200000`（`lindiv/hh09_compare/` で実行、約 95 秒）で `thr2_out.txt` を作り直した。
- 新しい $p=13$ の差（$M$ の上界による）：$\{2: 3433, 3: 8473, 4: 527, 5: 3327, 6: 2222\}$。監査報告の $U$ による分布と完全に一致した。$p=5,7,11$ の行と「Theorem 1 の上界」の行（$p=13$ で 1〜5）は変わらない。どの $p$ でも `ambiguous=0`。
- ノート：「by $3$ to $7$ for $p=13$」を「by $2$ to $6$ for $p=13$」にした（英語版、日本語版）。この文書の §4 の表、`CLAUDE.md` の「2〜7」も直した。
- `weekend/literature` ブランチの `thr2.py`、`thr2_out.txt` は同じ誤りを含む（`docs/literature.md` とともに別に直される予定なので、ここでは触れていない）。

### (C) への対応

- C1（$p=11$ の「2〜6」）：直した。注意 4.17 に「For $p\in\{11,13\}$, we used an upper bound for $M$. Hence, for these $p$, the integer is an upper bound for the least integer to which their lemma applies, and the true differences may be larger.」を加えた（Horie–Horie の側に不利な、安全な向きの数であることの明記）。監査の観察（$M$ は下界 $L$ に等しいらしく、そのとき $p=11$ の差は 3〜7）は小さい $T$ と数値の探索によるものなので、数としては書かず「may be larger」にとどめた。
- C2（「for these primes」と 4 個の例外）：直した。定理 4.5 の後の文を「The statement of Lemma 3 of Horie and Horie contains no assumption like $\ell-1>5^s(5^s-1)$, but for all but four of these primes it gives a larger bound than $n_5(\ell)$; see Remark 4.17.」にした。「4 個」は注意 4.17 と同じく $|S^*|\le5^s$ による比較（`gap5.py`）の数。監査の「正確な $|S^*|$ では 5 個（$\ell=19$ が加わる）」は C3 と同じ理由で本文には入れていない。（**訂正（§11）**：$\ell=19$ は $s=1$ で、原典の [HH12, Lemma 4] から $|S^*|=4$ になり、閾値が $n_5(19)$ と等しい。C3 と同じ理由で入れないとしたのは誤りで、追加の監査の B1 を受けて「all but five」に直した。）
- C3（$|S^*|=p^s-f+1$ をすべての $s$ で使う）：直していない。理由：この式は監査側の導出で、原典には $s=1$ の場合（HH12 Lemma 4）しかない。ノートは原典にある事実だけで比較を書く方針にしている（利用者の方針「原典に基づく比較」）。監査報告のとおり、替えても範囲は変わらない（$\ell<2\cdot10^5$ で差が 1 動く素数が数個あるだけ）。
- C4、C9(a)（「Their lemma needs no condition」）：直した。「The statement of their lemma contains no condition like $\ell-1>5^s(5^s-1)$. However, it does not replace Theorem 4.5.」にした（文頭の However）。
- C5：直した。「\cite[proof of Lemma~2]{HH09}」にした。
- C6（§8 (3) の帰属）：直した。「due to Horie [Ho05, Propositions 1 and 2] for $p\in\{5,7\}$; for $3\le p\le23$, it follows from papers of Horie and of Horie and Horie; see [MO, Theorem 1.2(3)] and [HH09b, p. 155].」にした。
- C7（補題 2.2 の証明）：一部直した。「proper」の理由を書いた：「The quotient of this module by the image of $C_n$ is $(E_n/C_n)\otimes_{\mathbb{Z}_\ell[G]}\mathcal{O}_i$, which is not trivial. Hence the image of $C_n$ is a proper $\mathcal{O}_i$-submodule, and it is contained in $\ell$ times this module.」（商がこの形になることの根拠であるテンソル積の右完全性は名前を書いていない。この加群は離散付値環 $\mathcal{O}_i$ 上の階数 1 の自由加群（直前の文）なので、真の部分加群は $\ell$ 倍に含まれる）。$\mathbb{Z}$ 加群を $\mathbb{Z}_\ell$ 倍してから $\mathbb{Z}_\ell[G]$ 上でテンソルするという暗黙の段は直していない。理由：第 3 稿からの書き方で、この分野の標準的な記法（監査も議論は正しいとしている）。書き足すと記号が増え、補題の読みやすさが下がる。
- C8（補題 4.10 の第 3 段）：直した。$k$ 個の添字の集合 $I$ を固定し、点を $m+\sum_{i\in I}e_i$、距離の 2 乗を $\sum_{i\in I}(1-r_i)^2+\sum_{i\notin I}r_i^2$ と書いた。凸性を考える集合の条件に $0\le r_i<1$ を入れた。
- C9(b)：直した。$|S^*|\le p^s$ と $M$ の上界を 2 文に分け、それぞれに典拠を付けた。
- C9(c)：直した。§1 の Fukuda–Komatsu、Morisawa の文を 2 文に分けた（コロンとセミコロンをなくした）。
- C9(d)：対応不要（指摘なし）。

### 確かめたこと

- コンパイル：英語版 `latexmk -pdf`（21 ページ）、日本語版 `lualatex` 3 回（29 ページ。C7、C8 の書き足しで 1 ページ増えた）。どちらも警告なし。
- `audit/lindiv_note/compare_ja.py`：ラベル 49、`\cite` 66、`\cite` の注 34、文献 23 は同じ並び、`\cref` 169 は集合として同じ。数式の列の差は §7 と同じ種類（語順と地の文との書き分け）だけ。
- 第 4 稿の監査への対応の部分は監査を受けていない。

## 10. Horie 2002、2005（Tohoku）、2007 の確認の反映（2026-12-13）

入力：`docs/literature.md`（ブランチ `weekend/literature`、145585c）の「追記（2026-12-13）」と、その「ノートに入れる変更の案」。英語版を先に直し、日本語版を合わせた。主定理の主張は変えていない。定理 4.5 と `small_ell.py` は残した（理由は §3 のとおり。Lemma 3 の閾値は 2,939 個のうち 4 個を除いて $n_5(\ell)$ より大きい）。

- 文献表に `Ho02`（Horie, J. London Math. Soc. (2) 66 (2002), 257–275）と `Ho05b`（Horie, Tohoku Math. J. (2) 57 (2005), 375–394）を加えた。`Ho05`（Proc. Japan Acad. 81）はそのまま。
- 定理 4.5 の直後の文：Lemma 3 の主張にも、その証明が使う補題（[Ho02, Lemmas 5–7]、[Ho05b, Lemma 2]）の主張にも $\ell-1>5^s(5^s-1)$ のような仮定がないことを確かめた、と書いた。後半（4 個を除いて大きい限界）は別の文にした。
- 注意 4.17：1 文目の後に、証明が使う補題を挙げ、その主張に $\ell\ne p$ 以外の $\ell$ の条件も奇素数 $p$ の条件もないこと、主張と HH09 での使われ方を確かめたが補題の証明を 1 行ずつは確かめていないこと（literature.md の記録どおり）を 3 文で書いた。$s=1$、$f=(p-1)/2$ では同じ形の補題が [Ho07, Lemma 8] にあり、HH09 p. 565 が両方を引くことを 1 文加えた（literature.md は「にあたる」と書いているが、$M$ の定義の形が少し違うので「同じ形の補題」とした）。第 3 段落の「The statement of their lemma contains no condition like …」は、上で述べたことの繰り返しになるので「Their lemma applies also to the primes $\ell$ with $\ell-1\le5^s(5^s-1)$.」にした。
- §8（`sec:literature`。literature.md の番号では §9）の (3)：
  - 「We have not read [Ho07] …」と「For $p\in\{11,13\}$ and $f\ne p-1$, we do not know whether the conclusion is known.」を削った。
  - [Ho07, Theorem 1 and Proposition 1]（$s=1$、$f=(p-1)/2$、すべての奇素数 $p$、明示的な限界より大きい $\ell$）と、$p\in\{5,7\}$ の残りは HH09 Theorems 2、3、を書いた（$p\in\{5,7\}$ の典拠は HH09 のまま）。
  - 「文献に見つからなかった」の意味を明記した：定理 B のどの類でも $\ell>G(p,s,f)$ は定理 MO から従い、$s=1$ では [Ho05b, Theorem 1] がずっと大きい限界の上で先に与えている。だから「見つからなかった」はその類のすべての $\ell$ についての結論の意味だ、と書いた。[Ho05b, Theorem 1] は $s=1$ についてだけ書いた（$\nu=2$ の場合は $\ell\nmid h(k_{p^2})$ の仮定が付くので、書くと文が長くなる）。
  - 見つからなかった場合の列に $p=11$ の $f\in\{2,5\}$、$p=13$ の $f\in\{3,4,6\}$（いずれも $s=1$）を加えた。$f=(p-1)/2$ の限界は「約 $1.6\cdot10^6$」「約 $7.2\cdot10^6$」と書き、[Ho07, p. 274] の式による我々の浮動小数点計算であることを明記した（literature.md の値 $1.63\cdot10^6$、$7.18\cdot10^6$。案の文の「1.7」は 1.63 の丸めと合わないので 1.6 にした）。[Ho07] に $p=11$ の $f=2$、$p=13$ の $f=3,4$ の結果がないことを書いた。
  - 注意：序（§1）の「the cases of Theorem B that are listed in Section 8」は文を変えていないが、列に $p=11,13$ の類が加わったので、序の「To our knowledge … have not appeared」の及ぶ範囲が $p=11,13$ の類に広がった。根拠は [Ho07] を読んだこと（以前は未読のため「知らない」としていた）。調べ方の記述（MathSciNet、ウェブ検索、HH12、HH09b）は同じ。
  - [Ho07] の Theorems 2、3（$p=2,3$）は加えなかった（(3) の話題から外れる）。
- §7（`sec:classes`、literature.md の番号では §8）は変えていない。
- 確かめたこと：英語版 21 ページ、日本語版 29 ページ、どちらも警告なし。`compare_ja.py`：ラベル 49、`\cite` 77、`\cite` の注 43 は同じ並び、`\cref` 171 は集合として同じ、文献 25。数式の列の差は §9 と同じもの（語順）だけ。
- 追記（同日、コーディネーターの指示）：序の「To our knowledge, the following results have not appeared in the literature」を「In the literature that we checked (see Section 8), we have not found the following results」に、§8 (3) の「We did not find the following cases in the literature」を「In the literature that we checked, we did not find the following cases」に弱めた（日本語版も同じ）。§8 (2) は直後に調べ方が書いてあるので変えていない。
- この節の変更は監査を受けていない。

## 11. 追加の監査（`docs/audit_lindiv_note_v4b.md`）への対応（2026-12-13）

監査報告：ブランチ `weekend/audit-lindiv-v4` の 697b650。(A) 0、(B) 1、(C) 5。英語版を先に直し、日本語版を合わせた。主定理の主張と定理 4.5 を残す判断は変わらない。

- B1（定理 4.5 の後の「all but four」）：直した。$\ell=19$ は $(s,f)=(1,2)$ で、[HH12, Lemma 4] から $|S^*|=5+1-2=4$、$T=76$、$M=75^2+76^2=11401<5^6=15625$ なので、Lemma 3 は $n\ge6$ で使え、$n_5(19)=6$ と等しい。整数演算で自分で確かめた（$\ell=3,11,13,17,19$ の $n_5$ はそれぞれ 4、6、6、6、6。正確な $|S^*|$ による閾値は 3、6、5、5、6。$|S^*|\le5$ による閾値は 4、6、6、6、7）。監査の数と一致した。
  - 定理 4.5 の後の文を「for all but five of these primes, the bound that we obtain from Lemma 3 of [HH09] is larger than $n_5(\ell)$」にした。
  - 注意 4.17 の第 3 段落の「$\{3,11,13,17\}$ を除いて」（$|S^*|\le5^s$ による比較）はそのままにした。その後に、$\ell=19$ の 1 文（[HH12, Lemma 4] による $|S^*|=4$ と $M=11401<5^6$）と、「したがって、彼らの補題から我々が得る限界は $\ell\in\{3,11,13,17,19\}$ を除いて $n_5(\ell)$ より大きい」の 1 文を加え、2 か所の関係が分かるようにした。
  - $s\ge2$ の素数には原典の $|S^*|\le5^s$ だけを使うので、文は「the bound that we obtain」（我々が得る限界）とした。監査によれば、$|S^*|$ の正確な値を使っても $s\ge2$ の差は 1 以上のまま。
  - §9 の C2 の項に訂正を書き、`CLAUDE.md` の「2,935 個」を「2,934 個（例外は $\ell=3,11,13,17,19$）」に直した。
- (C1) [Ho02, Lemma 5] の条件：直した。「Their only condition on $\ell$ is $\ell\ne p$, except that [Ho02, Lemma 5] assumes that $\ell$ does not divide a positive integer $u$. In [HH09], this lemma is used with $u=p^{n+1}$, and hence this condition is also $\ell\ne p$.」（$u=qp^n$、$q=p$）。
- (C2) §8 (3) の限界：「the bound of [Ho07, Proposition 1]」にした。
- (C3) 「The cases for $p\in\{11,13\}$ …」：「The cases above for $p\in\{11,13\}$ are not mentioned in [MO, Theorem 1.2].」にした（日本語版「上に挙げた$p\in\{11,13\}$の場合は」）。
- (C4) 「it was known earlier」：「the conclusion was known earlier」にした。
- (C5) [Ho02, Lemma 7] の使われる場所：注意 4.17 を「Their proof of this lemma uses [HH09, Lemma 2]. The proofs of Lemmas 2 and 3 of [HH09] use [Ho05b, Lemma 2] and [Ho02, Lemmas 5, 6, and 7].」にした。定理 4.5 の後の文も「the statements of Lemmas 2 and 3 of [HH09] and of the lemmas used in their proofs」にした（HH09 の Lemma 2 の仮定は $M<qp^{n-\nu}$ と $n\ge\nu$ だけ。literature.md の記録と監査報告）。
- 確かめたこと：英語版 22 ページ、日本語版 30 ページ（それぞれ 1 ページ増えた）、どちらも警告なし。`compare_ja.py`：ラベル 49、`\cite` 83、`\cite` の注 47 は同じ並び、`\cref` 172 は集合として同じ、文献 25。数式の列の差は以前と同じもの（語順）だけ。
- この節の変更は監査を受けていない。
