# 独立監査：ノート `paper/lindiv.tex` 第 3 稿（英語版）と `paper/lindiv_ja.tex`（日本語版）

日付：2026-12-11。監査者は、ノートを書いた側とは別の Claude（作業 A、`docs/weekend_tasks.md`）。対象は `main` の commit 3c39036 の `paper/lindiv.tex`（20 ページ）と `paper/lindiv_ja.tex`（27 ページ）。第 2 稿は commit edafbdb。作業は worktree `/home/user/wt/A`、ブランチ `weekend/audit-lindiv-v3` で行った。ノート、`lindiv/` のプログラム、証明書ファイルは変更していない。GitHub Actions は起動していない。新しく作ったのは、この報告と `audit/lindiv_note_v3/`（監査側のスクリプトと出力）だけ。

監査側のスクリプトは `lindiv/` のプログラムも、前回の監査のスクリプト（`audit/lindiv_note/`、`lindiv/audit*/`）も import しない。入力として読むのは証明書ファイル（`lindiv/out*/`）と記録（`lindiv/out/hv_c24/`）だけ。検査は `assert` を使わず、失敗を数えて出力する。浮動小数（mpmath、倍精度）の結果は数値の確認であって、証明ではない。

番号はノートの番号（補題 2.2、補題 2.3、式 (2)、命題 3.3、補題 3.4、補題 4.2、4.3、定理 4.4、4.5、補題 4.7、4.10、4.11、4.14、4.15、定理 5.1、定義 5.2、命題 5.3 など。コンパイルした `.aux` で確かめた）。行番号は `paper/lindiv.tex` のもの。

この文書での言葉：「証明書」は補助素数 $R$ を記録した 1 行（定義 2.4 の unit certificate の集まり）、「gcd の条件」は補題 2.2 の条件、「成分の条件」は補題 2.3 の（より強い）条件、「検証器」は gcd の条件を計算し直すプログラム（`lindiv/audit_p7/h_verify.py`）を指す。

## 0. 結論

- **(A) 主張を壊す誤り：なし。** 指示書で名指しされた証明（補題 2.2 の証明の $O_i$、§3.2 の同値、補題 4.2 (1)(2)、補題 4.3、定理 4.4、補題 4.10 の第 1〜4 段、補題 4.11、4.14、4.15、定理 5.1 の第 1〜5 段、定義 5.2、命題 5.3）を含め、すべての主張と証明を 1 行ずつ読み、穴は見つからなかった。数値で確かめられるものは自前のプログラムで確かめ、食い違いは 0。
- **(B) 直しが要る：3 件。** どれも §1・§6・§9 の「計算と検証について述べた文」で、数学の主張には影響しない。
  - B1. 補題 2.3 の後の文と §6.2 の文が、例外の layer の扱いを実際と違って書いている。
  - B2. 序の「Verification」で、第 2 稿にあった限定（「§9 に述べる範囲で」）が落ちた。
  - B3. §9 の 3 か所が、監査の報告の記録より強い。
- **(C) 軽い注意：12 件**（§2）。
- 日本語版：数式、ラベル、引用、表の数、定理の番号は英語版と一致。通読した範囲で、英語版より強い訳は見つからなかった（§5）。B1〜B3 の文は日本語版にも同じ形である。
- `lindiv/out/hv_c24/`：60 個の部分の記録（481,719 行、12,706,751 個の layer、失敗 0）を数え直して一致。無作為な 9,531 行（約 1.98 %、251,404 個の layer）を自前の実装で計算し直して、失敗 0（§6）。

## 1. 指摘：(B)

### B1. 例外の layer の扱いの記述（l.292、l.1073。日本語版 l.300 付近、l.1098）

ノートの文：

- l.292「If a layer does not satisfy the condition of Lemma 2.3, then the programs test the gcd condition for this layer」
- l.1073「For a few layers, the condition of Lemma 2.2 does not hold with $R$; for such a layer, the line contains another prime.」

実際の動作（`lindiv/units3.py` の冒頭の説明と l.251〜295 を読んだ）：

- $s\ge3$ の行は、はじめから gcd の条件で判定する（補題 2.3 は使わない）。
- $s\le2$ の行は成分の条件（補題 2.3）で判定する。通らないとき、$p\ge11$ では同じ $R$ で gcd の条件を試し、それでも通らなければ次の $R$ に進む。**$p\in\{5,7\}$ では gcd の条件を試さず、すぐ次の $R$ に進む**（`units3.py` の l.13「it may reject an R that the gcd condition accepts, in which case the next prime R is tried」、l.16「p = 5, 7: unchanged」）。

したがって l.292 の文は $p\in\{5,7\}$、$s\le2$ では誤り。l.1073 の文は、2 番目の素数を持つ layer で「補題 2.2 の条件が $R$ で成り立たない」と述べるが、$p\in\{5,7\}$ では成分の条件だけが成り立たず、gcd の条件は最初の $R$ で成り立つ layer がある。

監査側の確認（`exc_check.py`、`exc_check.out`）：リポジトリにある証明書ファイルの、2 番目の素数を持つ全 345 個の layer のうち、$p^{\min(n,s)}\le625$ の 254 個について、最初の $R$（ファイルの $\zeta$ の規則）で成分の条件と gcd の条件を、2 番目の素数で gcd の条件を、自前の実装（離散対数を使わない shift の形。§6 を見よ）で判定した。

| ファイル | 最初の $R$ で gcd も不成立 | 最初の $R$ で gcd は成立（成分の条件だけ不成立） | 未判定（$p^r>625$） |
|---|---|---|---|
| $p=5$：`out/u_0.txt`、`u_1.txt`（$\ell<10^6$） | 49 | 0 | 19 |
| $p=5$：`out/c24*_*.txt.gz`（$(s,f)=(2,2)$ の類） | 0 | **2**（$\ell=95274449$ の $n=11$、$\ell=211584449$ の $n=26$） | 0 |
| $p=7$：`out7/u_a.txt`、`u_b0.txt`、`u_b1.txt`（$\ell<10^6$） | 50 | **62** | 16 |
| $p=7$：`out7/c26_*.txt.gz`（$(2,6)$ の類） | 0 | **3** | 0 |
| $p=11$：`out11/u_*.txt` | 42 | 0 | 28 |
| $p=13$：`out13/u_*.txt` | 46 | 0 | 28 |

2 番目の素数では 254 個とも gcd の条件が成立。最初の $R$ で成分の条件が成り立った layer は 0 個（ファイルと整合）。$p=5$ の `u_*.txt` で gcd も不成立なのは、`units2.py`（離散対数で gcd を直接計算）で作ったファイルだから。

主張への影響はない（2 番目の素数で単位の証明書になっている。$(2,2)$ の 2 個の layer は、最初の $R$ でも 2 番目の素数でも gcd の条件が成り立つことを、離散対数による計算でも確かめた：`c24_negative.out`）。ただし文は事実と違うので直す。文案：「For $s\le2$, the generating program first tests the condition of Lemma 2.3. If it fails, the program for $p\ge11$ tests the gcd condition with the same $R$; the program for $p\in\{5,7\}$ tries the next prime. For a few layers, the test of the generating program fails with $R$; for such a layer, the line contains another prime.」（`units2.py` の範囲は gcd を直接使う、と添えてもよい。）この文は第 2 稿にもあり、前回の監査では指摘していなかった。

### B2. 序の「Verification」の限定が落ちた（l.178。日本語版 l.187）

第 2 稿 l.150：「The mathematics and the computations were then checked by separate AI instances …, **to the extent described in Section 9**.」（前回の監査の B8 を受けて入れた限定。）
第 3 稿 l.178：「Separate instances of the same system, … then checked the mathematics and the computations.」次の文が「Section 9 describes what was checked and what was not checked.」なので意味は通るが、l.178 だけを読むと「数学と計算が確かめられた」と無条件に読める。実際、第 3 稿の文章、§5 の証明の今の形、`hv_c24` の検証器の実行は、この監査より前には監査を受けていない（§9 自身がそう書いている）。「to the extent described in Section 9」を戻すこと。

### B3. §9 の 3 か所が監査の記録より強い（l.1258、l.1263。日本語版 l.1285〜1289）

1. l.1258（$p\in\{5,7\}$、$10^6\le\ell<10^7$）「The auditors … recomputed the gcd condition of Lemma 2.2 for all layers, with the exception that is noted in Table 2.」
   $p=5$ では、$s\ge7$ の 35 行（792 個の layer）は監査側では計算しておらず、著者が監査側の `h_verify.py` で計算し直した記録による（`docs/audit_cert.md` l.144、l.204、B2）。表 2 の注（$\ell=3376853$ の 18 個の layer）は $p=7$ の例外で、これとは別。文案：「…for all layers except the 792 layers of the 35 lines with $s\ge7$ for $p=5$, which were recomputed by the verifier, and the exception noted in Table 2」。
2. l.1263「For each range, an auditor generated some intervals again, compared the SHA-256 values, and then checked all lines and all layers of these intervals」
   (a) $p=7$（$10^7\le\ell<10^8$）では、3 個の区間を作り直したのは著者で、監査側は SHA-256 を比べ、その中から 250 行を作り直した（`docs/audit_big.md` l.3、l.15 の B2 (a)、l.150）。(b) $p=11,13$ では、4 個の区間の 1,725,134 個の layer のうち 184 個は監査側で計算しておらず、Actions の `h_verify.py` の記録による（`docs/audit_lindiv_p11_p13_1e7.md` l.25、l.140）。$p=5$（`docs/audit_cert_p5_1e8.md`）は文のとおり。
   文案：「For $p\in\{5,11,13\}$, an auditor generated some intervals again …; for $p=7$, the author generated three intervals again, and the auditor compared the SHA-256 values and generated 250 lines again. The auditors then checked all lines of these intervals and the gcd condition for all their layers, except 184 layers for $p\in\{11,13\}$.」
3. l.1258、l.1263 の「checked all lines」自体は記録と一致する（行の検査は全行）。

## 2. 指摘：(C)

- C1（l.1068）「The line contains $\ell$, $s$, $f$, $n_p(\ell)$, $n_c(\ell)$, and a prime $R$」。$\ell<10^6$ のファイル、$p=11,13$ のファイル、$(2,2)$・$(2,6)$ の類のファイルの行は `ell s f top R [n:R2 …]` の 5 列（+例外）で、$n_c$ の列はない（$n_c=n_p$ に当たる。$(2,2)$ の類では `top`$=n_5(\ell)$ を全行で確かめた）。「for $p\in\{5,7\}$ and $\ell\ge10^6$」と限るか、「$n_c(\ell)$ (if different from $n_p(\ell)$)」とする。
- C2（要旨）「$n_p(\ell)$ より下の layer は円単数を使う計算で扱う」。$p\in\{5,7\}$、$\ell\ge10^6$ では中間の layer を配置（命題 5.3）で扱う。要旨としての簡略化で、序の 3 段階の説明は正確。
- C3（l.174、§8 l.1221）「Theorem A for $\ell>13$ has not appeared」。$\ell<X$ の全部という形の主張としては正しいが、定理 B の既知の類（$p^2$ を法とする原始根など）は個々の $\ell>13$ を全 $n$ で扱っている。「statements like Theorem A (for all $\ell$ below a bound)」とする方が誤解がない。
- C4（補題 4.10 の第 3 段、l.681）「a convex function of $r$ on a polytope」。凸性は $r_i$ の大小の順を固定した各部分（単体）で成り立つ、と書く方が正確。結論（頂点で最大、$k(n-k)/n$）は数値でも確かめた（§3）。
- C5（補題 2.2 の証明）$P_i(X^{p^{n-r}})$ の既約因子の個数（$\Phi_{p^n}$ の因子との対応）を暗に使っている。1 文あるとよい。「by Lemma 2.1(2)」の段も圧縮されている（読めば分かる）。
- C6（記号）$\tau$ が §2、§4.9、§4.13 で別の写像。$\beta$ が補題 2.2、命題 3.3 の証明、補題 4.10 で別の意味。定理 4.4 の証明の局所的な $a,a'$ と格子の尺度 $a$。どれも局所的で混乱は小さい（第 3 稿で直した $\beta,\vartheta,a,b,\varepsilon_0,a_0(\eta),J,r(X)$ は一貫していた）。著者が残した $X$、$V$、$N$、$E$、$d$ の二重使用は既知。
- C7（補題 4.7、l.565）仮定 $n\ge3s-1$ は、もう一つの仮定 $7^N\ge19.1a$ から従う（$7^{(n+1-3s)/2}\ge19.1\ell$ より $n\ge3s+1$）。冗長だが害はない。
- C8（注意 4.17）Horie–Horie の限界との比較は $p=5$ では $s=1$ だけを述べる（「For $p=5$ and $s=1$」と明記されているので誤りではない）。$s\ge2$ での比較は書かれていない。監査側では $s\ge2$ の比較はしていない。
- C9（l.1048）「In most cases $n_c(\ell)$ is close to $2s+7$」。$\ell\ge10^6$ の証明書はリポジトリになく、監査側では確かめられなかった（`docs/audit_cert.md` には $n_c-2s\ge6$ が全行で成り立つとある）。
- C10（§9 の最後の項）検証器 `h_verify.py` の `layers:a:b` の選択肢は 2026-12-07 に著者が加えたもの（ファイルの注釈）。「検証器は監査者が書いた」（l.1082）は元の形については正しい。加えた部分は短く、監査側の再計算（§6）とも食い違わない。
- C11（§6.2）2 番目の素数が満たす合同式と $\zeta$ の規則が書かれていない。ファイルの 2 番目の素数は $R$ と同じ形（$2\ell p^{\text{top}}$ を法として 1。`u_0.txt`、`out7/u_a.txt`、`out11/u_0.txt`、`c24_1.txt.gz` の全 180 個で確かめた）で、`exc_check.py` は $R$ と同じ $\zeta$ の規則で判定して全部合格した。「the other prime satisfies the same congruence and is used with the same rule」と 1 文あるとよい。
- C12（日本語版）`\cref{thm:A,thm:B}` を日本語版では 2 個の `\cref` に分けている（1 か所）。出力は同じ。

## 3. 証明の通読と数値の確認

### 3.1 通読

すべての補題、定理、命題、注意を 1 行ずつ読んだ。特に：

- 補題 2.2：$O_i$（$\mathcal O/\mathfrak r$ の $P_i$ 成分）の議論、$\mathfrak r$ の選び方と $\zeta$ の規則、gcd の条件 $\Rightarrow$ $\ell\nmid h_n/h_{n-1}$。補題 2.3 が gcd の条件を含むこと（逆数多項式の議論）。
- §3.2 の同値（式 (2)）：鏡映定理と Stickelberger による $S(\chi)\ne0$ への帰着、$c_j$ と $\tilde S(\tilde\alpha)$ の定義、$P_i$ との対応。
- 命題 3.3、補題 3.4：閉じた式と 2 点の差の式。
- 補題 4.2 (1)(2)、補題 4.3、定理 4.4、4.5（$\mathbb Z[i]$）、補題 4.7、定理 4.8（$\mathbb Z[\zeta_3]$）、補題 4.10 第 1〜4 段、4.11、定理 4.12（$\mathbb Z[\zeta_5]$、$A_4$）、補題 4.14、4.15、定理 4.16（$\mathbb Z[\zeta_{12}]$、$A_2\oplus A_2$）。定数 $16.21$、$15.73$、$19.1$、$9.55$、$5/16$、$6.5\kappa$ を導き直した。
- 定理 5.1 第 1〜5 段（$\Psi$、$Q(T_1)$、$L(\chi)$ と $S(\chi)$ の関係、$F_\nu(-c)=F_\nu(c)$、結論）、定義 5.2、命題 5.3。
- 定理 B の証明（§7、Morisawa–Okazaki の $G(p,s,f)$ との組み合わせ）、注意 7.2。
- 記号の付け替え：$\beta$、$\vartheta$、$a$、$b=3\kappa+\theta$、$\varepsilon_0$、$\tau$、$a_0(\eta)$、$J$、$r(X)$。第 3 稿で直した記号は、定義と使用が全部の箇所で一致（$\tau$、$\beta$ の局所的な再使用は C6）。

### 3.2 数値の確認（`audit/lindiv_note_v3/`）

| 対象 | スクリプト / 出力 | 範囲 | 結果 |
|---|---|---|---|
| 命題 3.3（定義と閉じた式） | `check_sec3.py` / `.out` | 92,221 個の $\tilde\alpha$（$p=3,5,7,11,13$） | 不一致 0 |
| 式 (2) の両辺 | 同上 | 42 個の layer | 不一致 0（$(5,11,1)$ だけ両辺とも不成立で整合） |
| 補題 3.4 | 同上 | 探索で見つけた 11,055 組 | 差の式の不一致 0 |
| 補題 4.2 | `check_sec4.py` / `.out` | 小さい $(\ell,N,s)$ の全数探索 10 通り | 仮定が成り立つ 3 通りで反例 0 |
| 補題 4.3、定理 4.4、4.5 | 同上 | $\ell=3,\dots,149$ の 10 個；結論は $\ell\le31$ の 7 個で $n=n_5,n_5+1$ | 不成立 0 |
| 補題 4.7（$p=7$） | 同上 | $\ell=3,5,13,19,29,31,43,97$、$n=n_7,n_7+1$（16 個） | 構成した $\tilde\alpha,\tilde\alpha'$ が補題 3.4 の仮定と差の式をみたし、gcd が 1 |
| 補題 4.11（$p=11$） | 同上 | $\ell=3,5,7,23,43,241$、$n=n_{11},n_{11}+1$（12 個） | 同上 |
| 補題 4.15（$p=13$） | 同上 | $\ell=3,5,7,17,53,79,677$、$n=n_{13},n_{13}+1$（14 個） | 同上 |
| 定数 | 同上 | $\kappa_0(11)=1.2463196\ldots$、$13\kappa_0<16.21$；$\kappa_0(13)=1.3104203\ldots$、$12\kappa_0=15.72504<15.73$；$191^2=36481$；$43/30,83/30,103/60$；$5/16$ の恒等式；$1+\zeta_{12}$ の比 $2+\sqrt3$；第 3 段の丸め（無作為 20,000 点で最大 1.0999 ≤ 1.2、0.6622 ≤ 2/3） | 全部成立（mpmath の数値。整数の不等式は整数で） |
| 定理 5.1 | `check_sec5.py` / `.out` | 14 通り（$p=5,7$）で $\Psi=T\cdot Q(T_1)$、第 2〜4 段の恒等式と結論 | 不一致 0 |
| 命題 5.3 | 同上 | 自前の全数探索（$K=2J$）で 42 個の配置（$(5,3,3)$、$(5,3,4)$、$(7,3,3)$、$(7,5,3)$） | 結論は全部成立 |
| 表 1 | `tables.py t1` / `tables_t1.out` | $\ell<10^5$ は全部の項、$\ell\ge10^5$ は $d=1$ の項、$\ell\ge X$ は $10X$ まで和と積分 | $1.85\cdot10^{-3}$、$1.61\cdot10^{-3}$、$8.89\cdot10^{-4}$、$4.39\cdot10^{-4}$；$\ell\ge X$：$4.3,4.5,27,21\cdot10^{-9}$；最大の項と $p=7$、$n\ge3$ の $1.90\cdot10^{-4}$、$(1373,3)$ も表と一致（浮動小数） |
| 表 3（切り上げの向き） | `tables.py t3` / `tables_t3.out` | 17 個の $G(p,s,f)$（50 桁） | 全部が正しく切り上げ（例 $G(5,2,2)=195446486.13\to1.9545\cdot10^8$、$G(7,2,6)=80937988.88\to8.0938\cdot10^7$）。$X$ を超えるのは $G(5,2,2)$ だけ |
| 定理 B の同値と密度 | 同上 | $p^4$ を法とする全剰余類 | 条件と $(s,f)$ の形の不一致 0；密度 $23/25$、$44/49$、$9/11$、$10/13$；$\{19,31\}$ |
| 表 2 と §6 の数 | `tables.py counts` / `tables_counts.out` | 全素数を定義から | 素数の個数、layer の数（$\sum(n_p-1)$ = 証明書の layer + 配置の layer：例 $p=5$、$10^7\le\ell<10^8$ で $50{,}299{,}544+73{,}187{,}842=123{,}487{,}386$）、417/926/1,596、$(2,2)$ の 481,719 個と 12,706,751 個、$(2,6)$ の 232,011 個：全部一致 |

第 2 稿から第 3 稿で変わった数は、表 3 の切り上げ（13980.3、189.3、304.7、376.5、4.5、52.2、5317.4、7.3、92809.5 など）と、新しい 1.96、2.2、8.1、15.73、492587.8 だけ（`git show edafbdb` との比較）。どれも上の表で確かめた。

## 4. §6 と §9 の事実の照合

| ノートの記述 | 照合先 | 結果 |
|---|---|---|
| 生成器は決定的、作り直して SHA-256 と比べられる（§6.3） | `audit_cert*.md`、`audit_big.md` | 一致 |
| 検査器は $p\in\{5,7\}$、$\ell\ge10^6$ では生成器のコードを使わない；他の範囲では 2 個の関数を共有（l.1077〜1078） | `check_complete*.py`、`cert_check.py` の import | 一致（`check_complete3.py` は `units3` から `params`、`bound`、`pocklington` を、`check_complete.py` は `units2` から同種のものを import。`cert_check.py` は `cfg_check` だけ） |
| 検証器は監査者が書き、生成器のコードを使わない（l.1081〜1082） | `h_verify.py`（`audit_p7/cert.py` だけを import） | 一致（`layers:a:b` は著者の追加、C10） |
| 表 2 の「recomputed」の列 | `audit_lindiv*.md`、`audit_cert*.md`、`audit_big.md`、`audit_lindiv_p11_p13_1e7.md` | 列の記述は一致。§9 の文は B3 |
| 例外の layer の扱い（l.292、l.1073） | `units3.py`、証明書ファイル | B1 |
| ファイルの行の形（l.1068） | 証明書ファイル | C1 |
| $(2,2)$ の類：481,719 行、12,706,751 個の layer、検証器が全部を計算し直した（§6.4、§9） | `lindiv/out/hv_c24/summary_parts.txt` | 60 個の部分の和が 481,719 行、12,706,751 個の layer、`FAILED layers: 0` が 60 個。方法は全部 shift の形、共役の $\zeta$ は 0 |
| §9：$p\in\{5,11,13\}$ は監査者が全実行のログを読んだ；$p=7$ は読んでいない | `audit_cert_p5_1e8.md`、`audit_lindiv_p11_p13_1e7.md`、`audit_big.md` | 一致 |
| §9：二人の監査者が $(2,2)$ の全行を gcd 以外で検査 | `docs/audit_lindiv_note.md` と前回の監査 | 一致 |
| §8 の文献の記述（HH12 の $3\le\ell\le13$、$p\le101$；FK、FKM の $\ell<10^9$；IN の $\ell=2$） | `docs/literature.md` l.126、l.224、l.235 | 一致。原典は見ていない |

## 5. 日本語版

- 機械的な比較（`compare_ja3.py` / `compare_ja3.out`）：数式の列の差は、文末の句点の位置、数式の分割（`$\ell$` を地の文に出したもの）、量化子の語順だけで、数式の内容の差はない。ラベル 48 個、`\cite` 46 個、文献 20 個、定理類の環境の並び 45 個、表 1〜3 の数が一致。地の文の数の差は、英語版で数式に入れた $1.5$、$18$、$50$ などを日本語版で地の文に書いたもの。「層」は使われていない。
- コンパイル（`lualatex` 2 回、/tmp で）：27 ページ、未定義の参照なし。英語版と日本語版の `.aux` の 48 個のラベルの番号が全部一致。
- 通読：要旨、序（定理 A、B、Weber の問題との関係、方法、検証）、§6.2、§8、§9 を英語版と 1 文ずつ比べた。英語版より強い訳は見つからなかった。B1〜B3 の文は日本語版にも同じ形である（l.300 付近、l.1098、l.187、l.1285〜1289）。直すときは英語版を先に直して合わせる。
- 証明の部分（§2〜§5、§7）は数式の比較と拾い読みで、1 行ずつの対照はしていない。

## 6. `lindiv/out/hv_c24/` の計算し直し

- 記録：60 個の部分の要約（上の §4）。
- 監査側の実装（`c24_recheck.py` / `c24_recheck.out`）：4 個のファイル（`lindiv/out/c24_0/1.txt.gz`、`c24x_0/1.txt.gz`）を読み、全行で、重複なし（0）、layer の数の和 12,706,751、2 番目の素数を持つ行 2 個を確かめた。種 20261211 で無作為に 9,531 行（約 1.98 %。2 個の例外の行と最初と最後の行を含む）を選び、各行で：類 $(2,2)$、$(s,f)$、`top`$=n_5(\ell)$（定義の整数の不等式）、Pocklington（$F=2\ell5^{\text{top}}$、$F^2>R$）、$\zeta$ の規則（$x=2,3,\dots$ の最初の $z=x^{(R-1)/5^{\text{top}}}$ で位数がちょうど $5^{\text{top}}$ のもの、$\zeta=z^{5^{\text{top}-n-1}}$）、全 layer の gcd の条件。
- gcd の条件は 2 つの方法で計算した。方法 S（離散対数なし）：$\Phi_{5^r}$ の $\mathbb F_\ell$ 上の各既約因子 $P_i$ について、$(X^{5^r}-1)/P_i=\sum_j a_{ij}X^j$ とおき、ある $k$ で $\prod_j u_{j+k}^{a_{ij}}\ne1$ となること（$u_j$ は円単数の $\mathfrak r$ での値の $(R-1)/\ell$ 乗）。これは gcd の条件と同値。方法 D：baby-step giant-step の離散対数で $d_j$ を求め、FLINT の gcd。方法 S は 251,404 個の layer、方法 D は部分標本の 204 行・5,395 個の layer。
- 結果：失敗 0、両方法の食い違い 0、$k=0$ で足りなかった layer 0。時間 331 秒。
- 陰性対照（`c24_negative.py` / `.out`）：全部の $u_j=1$ にすると、両方法とも不成立と判定する。2 個の例外の layer は、最初の $R$ でも 2 番目の素数でも gcd の条件が成り立つ（両方法）。最初の $R$ では成分の条件（$k=0$）が不成立（B1）。

## 7. 確かめていないこと

- $\ell\ge10^6$ の証明書（リポジトリにない）と Actions の実行の記録。§9 の各範囲の主張は、以前の監査の報告と照合しただけ。
- `exc_check.py` で $p^{\min(n,s)}>625$ の 91 個の layer（時間の都合）。
- 補題 2.1（類数公式、単数指数）と定理 7.1（Morisawa–Okazaki）、Horie–Horie、Ichimura–Nakajima の原典。引用の形と仮定の写し方だけを読んだ。
- 文献の網羅性（§8 の「見つからなかった」）。
- 日本語版の証明部分の 1 行ずつの対照（§5）。
- 表 1 の値は浮動小数の計算で、$\ell\ge10^5$ では $d\ge2$ の項を省いた（$10^{-16}$ 程度以下）。
- 第 2 稿の監査で確かめた表 2 の数と配置の数は、定義から決まるものを数え直した（§3.2）だけで、配置そのものは見ていない。

## 8. ファイル（`audit/lindiv_note_v3/`）

| ファイル | 内容 |
|---|---|
| `common3.py` | 共通の定義（$(s,f)$、$n_p$、$\Delta$、$\Phi$、$c_j$、$\tilde S$、命題 3.3 の閉じた式） |
| `check_sec3.py` / `.out` | 命題 3.3、式 (2)、補題 3.4 |
| `check_sec4.py` / `.out` | §4 の定数、補題 4.2、4.3、定理 4.4、4.5、補題 4.7、4.11、4.15 の構成 |
| `check_sec5.py` / `.out` | 定理 5.1、命題 5.3 |
| `tables.py`、`tables_t1.out`、`tables_t3.out`、`tables_counts.out` | 表 1、表 3、定理 B、表 2 と §6 の数 |
| `c24_recheck.py` / `.out` | `hv_c24` の 2 % の計算し直し |
| `c24_negative.py` / `.out` | 陰性対照と 2 個の例外の layer |
| `exc_check.py` / `.out` | 2 番目の素数を持つ layer の判定（B1） |
| `compare_ja3.py` / `.out` | 英語版と日本語版の機械的な比較 |

実行はリポジトリの根から `python3 audit/lindiv_note_v3/<名前>.py`（`tables.py` は `t1`、`t3`、`counts` を引数に取る）。
