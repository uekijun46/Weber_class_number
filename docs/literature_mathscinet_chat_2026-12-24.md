# MathSciNet での確認と原典の照合（2026-12-24）

依頼は `docs/handoff_chat_mathscinet_2026-12-24.md`（リポジトリ `uekijun46/weber_class_number`、ブランチ `lit/mathscinet`）。作業は 2026-12-24 04:10〜04:45（JST）、利用者の Mac の Claude デスクトップアプリのブラウザで行った。この文書は、そのとき実際に開いたページに基づく。

## 1. 結論

1. **12 個の体 $m\in\{23,29,31,37,41,43,47,7^2,53,59,3^4,5^3\}$ のどれについても、$h(k_m)$ を決めた文献、上から抑えた文献は、MathSciNet で新しく見つからなかった。** とくに $m\in\{47,53,59,5^3\}$ について、GRH のもとの結果も無条件の結果も見つからなかった。いちばん近いものは Kogoshi–Morisawa（MR4165985、$p=29,31$ の $\ell$ 非可除性）で、すでに記録にある。
2. **Grantham–Smith の後続の原稿は MathSciNet にない。** arXiv:2612.04342 そのものの記録もない（著者検索による）。
3. **Ichimura–Nakajima 2010 と Fukuda–Komatsu III 2011 は、出版社のサイトで本文を読んで照合した。** ノートの記述と食い違う点はない。番号は、Ichimura–Nakajima が Proposition 1（p. 176）、Fukuda–Komatsu が Corollary 1.2（p. 1628）。
4. **Coates 2012 は入手できなかった。** AMS のサイトは接続の確認の画面で止まり、ほかの場所にも見つからなかった。MathSciNet のレビュー（MR2908059）は読んだ。
5. **PDF は保存できていない。** ブラウザの PDF 表示の保存ボタンは、こちらからは押せなかった。§5 の URL を VPN のある Mac で開けば取れる。
6. MathSciNet の検索は、題名、書誌事項、レビューが対象で、本文は対象でない。

## 2. 環境

| サイト | 表示された所属 | 結果 |
|---|---|---|
| `mathscinet.ams.org` | 「Tokyo Rika Daigaku」（1 回だけ「Remote Access」） | 検索もレビューも読めた |
| `link.springer.com` | 「Access provided by JUSTICE SJ Advanced package」 | 論文の PDF を表示できた |
| `www.worldscientific.com` | 「brought to you by TOKYO UNIVERSITY OF SCIENCE」、「Full Access」 | 論文の PDF を表示できた |
| `www.ams.org/books/amsip/051/`、`bookstore.ams.org/amsip-51` | — | 「Verifying your connection」の画面（HTTP 403）のまま。先へ進んでいない |

## 3. MathSciNet

### 3.1 被引用の一覧

検索式は、記録のページのリンクと同じ `cp:番号`（From References）と `r:(MR番号 OR "refcno 番号")`（From Reviews）。

| 文献 | MR | From References（ページの数／検索の件数） | From Reviews（ページの数／検索の件数） |
|---|---|---|---|
| Miller, J. Number Theory 150 (2015) | 3304606 | 5／5 | 0／0 |
| Miller, Acta Arith. 164 (2014) | 3244941 | 21／21 | 7／4 |
| Miller, LMS J. Comput. Math. 17 (2014) | 3240817 | 10／10 | 4／0 |
| van der Linden, Math. Comp. 39 (1982) | 0669662 | 52／52 | 7／7 |
| Masley, Compositio Math. 37 (1978) | 0511747 | 46／46 | 8／8 |
| Coates (2012) | 2908059 | 7／7 | 2／0 |
| Fukuda–Komatsu III (2011) | 2835816 | 17／17 | 1／1（MR3304606 のレビュー） |
| Fukuda–Komatsu–Morisawa (2014) | 3586814 | 2／2 | 1／0 |
| Morisawa–Okazaki (2013) | 3079288 | 9／9 | 1／0 |
| Morisawa–Okazaki (2016) | 3610699 | 6／6 | 0／0 |
| Horie–Horie, Tohoku (2009) | 2598249 | 8／8 | 3／2 |
| Ichimura–Nakajima (2010) | 2734683 | 7／7 | 2／2 |
| Gras, J. Number Theory 228 (2021) | 4271818 | 2／2 | 0／0 |

- From References は 13 本とも、ページの数と検索の件数が一致した。
- **From Reviews は 6 本で、サイトのリンクそのものが、ページの数より少ない件数（または「No matching publications found」）を返した。** 2 回ずつ試して同じ。足りないのは合わせて 12 件で、中身は見ていない。
- 重複を除くと 103 件、そのうち 2014 年以降は 55 件。55 件は題名を全部見た（§3.4）。

### 3.2 検索（どれも 2026-12-24）

| 検索式 | 件数 |
|---|---|
| `any:"Weber's class number problem" y:[2014 2026]` | 21 |
| `any:"class number one" any:"real cyclotomic" y:[2014 2026]` | 7 |
| `any:"class number one" any:"cyclotomic" y:[2014 2026]` | 58 |
| `any:Friedman any:regulator any:"class number" y:[2014 2026]` | 45 |
| `any:"cyclotomic $\Bbb Z_p$-extension" any:"class number" y:[2014 2026]` | 21 |
| `any:"cyclotomic Z_p-extension" any:"class number" y:[2014 2026]` | 4 |
| `any:"cyclotomic" any:"Z_p-extension" any:"class number" any:"rationals" y:[2014 2026]` | 22 |
| `any:"cyclotomic" any:"extension" any:"class number" any:"layer" y:[2014 2026]` | 53 |
| `any:"class number" any:"cyclotomic" any:"generalized Riemann hypothesis" y:[2014 2026]` | 13 |
| `any:"real cyclotomic" any:"class number" y:[2020 2026]` | 38 |
| `ti:"class number" ti:"cyclotomic" y:[2014 2026]` | 37 |
| `any:"Weber" any:"class number" y:[2025 2026]` | 18 |
| `any:"Grantham" any:"class number" y:[2020 2026]` | 4（関数体など。無関係） |
| `pc:11R29 sc:11R18 y:[2020 2026]` | 27 |
| `pc:11R18 sc:11R29 y:[2020 2026]` | 12 |
| `sc:11R29 sc:11R18 y:[2020 2026]` | 21 |
| `any:"2209" any:"class number" any:cyclotomic` | 4（無関係） |
| `any:"2809" any:"class number" any:cyclotomic` | 0 |
| `any:"3481" any:"class number" any:cyclotomic` | 0 |
| `any:"625" any:"class number" any:cyclotomic y:[2014 2026]` | 17（無関係） |

著者（`au:"…" y:[2014 2026]`）：Miller, John C. 7、Grantham, Jon 14、Smith, Michael J 10、Fukuda, Takashi 6、Komatsu, Keiichi 5、Morisawa, Takayuki 9、Gras, Georges 23、Yoshizaki, Hyuga 5。`au:"Chakkour"` は 6 件で、どれも別の分野（数値解析など）。

- 重複を除くと 359 件。題名を全部見た。
- MSC の「11R29 かつ 11R18」は、第一分類と第二分類の組み合わせ 3 通りの和で代えた（`msc:` と `c:` は 0 件を返した）。
- Grantham の 14 件に類数の論文はない。Smith の 10 件は別人のもの（音響、波動など）。

### 3.3 レビューを読んだもの

題名から関係がありうると見て、記録のページを開いたもの。

| MR | 文献 | 12 個の体との関係 |
|---|---|---|
| 4165985 | Kogoshi–Morisawa, Exp. Math. 29 (2020), 470–474 | $p\in\{29,31\}$ で、$\ell$ が $p^2$ を法とする原始根なら、すべての $n$ で $\ell\nmid h(k_{p^n})$。類数の決定ではない |
| 4804482 | Morisawa, J. Ramanujan Math. Soc. 39 (2024), 239–251 | 相対単数の 2 つの filtration の関係。類数の決定ではない |
| 3728810 | Miller, RIMS Kôkyûroku Bessatsu B64 (2017), 19–32 | 素数導手の実円分体。GRH のもとで導手 251、257、263。12 個の体は導手が $p^2$ などで、対象外 |
| 4270784 | Mishra–Schoof–Washington, Monatsh. Math. 195 (2021) | 実円分体の類群に任意の有限アーベル群が現れる。対象外 |
| 5024377 | Byeon, Ramanujan J. 69 (2026) | 同じ型の密度の結果。対象外 |
| 4391867 | Kim, Honam Math. J. 44 (2022), 146–147 | $k_{p^n}$ の類数が $p$ で割れないことの初等的な証明（要旨による） |
| 4880227、4632866 | Ram (2025、2023) | 虚 4 次巡回体、$\mathbb{Q}(\zeta_{4m})^+$ の類数が 1 より大きい族。対象外 |
| 4683653 | Ichimura–Sumida-Takahashi (2023) | 2 冪次の実巡回体の類群の 2 部分。対象外 |
| 3240810 | Fukuda–Komatsu, LMS J. Comput. Math. 17 (2014) | 虚 2 次体の上の $\mathbb{Z}_p$ 拡大。対象外 |
| 4450611 | Fukuda, J. Théor. Nombres Bordeaux 34 (2022) | $\mathbb{Q}(\zeta_p)$ の部分体の相対類数。対象外 |
| 4890566 | Yoshizaki, Springer Proc. Math. Stat. 456 (2025), 363–379 | 概説（要旨による） |
| 5141039、5049410、5106437 | Chakraborty–Rao、Prakash、Kanamura–Yoshizaki（どれも 2026） | レビューは「Pending」。キーワードは実 2 次体と円分体、連分数など。題名とキーワードの範囲では対象外 |
| 2908059 | Coates (2012) | §4.3 |
| 3304606 | Miller, J. Number Theory 150 (2015) | レビューが既知の結果の一覧を載せている（§4 の間接の照合に使った） |

### 3.4 被引用の一覧のうち 2014 年以降の 55 件（MR 番号）

5130726、5106437、5025267、5031442、4932447、4945970、4973192、4804482、4760956、4818171、4736282、4666455、4655363、4612327、4669286、4591253、4484620、4440537、4377302、4563994、4271818、4270784、4261093、4289643、4165985、4074389、4158582、4092851、4213128、4101587、3882291、3939080、4034573、3927048、3816249、3672258、3610699、3447746、3544293、3543132、3356035、3317750、3304606、3393690、3240817、3211814、3263951、3244941、3168923、5023505、3652099、3516414、4590644、3748839、3728810。

円分 $\mathbb{Z}_p$ 拡大の layer の類数を扱うのは、4165985、4804482、4655363（Yoshizaki、$p=2$）、3610699（Morisawa–Okazaki、$p=2$）、4271818（Gras）、3304606、3244941、3240817（Miller）、4945970（Ueki–Yoshizaki）。ほかは、別の体の類数、暗号、Diophantus 方程式など。

### 3.5 書誌の細かい点

- Miller の Acta Arith. の論文のページは、MathSciNet では 381–398。統合ノートの文献表と合う（zbMATH は 381–397）。
- Ichimura–Nakajima は MR2734683、Gras (2021) は MR4271818、Yoshizaki の概説は MR4890566。

## 4. 原典の照合

### 4.1 Ichimura–Nakajima, Abh. Math. Semin. Univ. Hambg. 80 (2010), 175–182

読んだ範囲：p. 175〜176（PDF の表示で読んだ）。

- 要旨（p. 175）：$p$ は奇素数、$\boldsymbol{B}_\infty$ は $\mathbb{Q}$ の円分 $\mathbb{Z}_p$ 拡大。$p<500$ のとき $\boldsymbol{B}_\infty$ のイデアル類群の 2 部分は自明。
- **Proposition 1（p. 176）**：「For all $p<500$, the 2-part $Cl_{\boldsymbol{B}_\infty}(2)$ is trivial.」
- 範囲は「500 未満」、$p$ は奇素数（§1 の最初に「a fixed odd prime number」）。主張は極限の体 $\boldsymbol{B}_\infty$ の類群についてのもの。証明の方針は、相対類数 $h_n^*$ の偶奇を Horie の限界 $N_p$ 以下の $n$ で確かめる、というもの（p. 176 の説明による）。
- Corollary 1〜3、Proposition 2 は別の主張（$k_\infty$ の 2 部分、$Cl^-_{k_\infty}(\ell)$）で、ノートは使っていない。

ノートとの照合：

- 統合ノートの第 7 節の証明（「$p<500$ なら円分 $\mathbb{Z}_p$ 拡大の類群の 2 部分は自明」）：**合う**。極限の体から $k_p$ へ下ろす議論（直極限と、ノルムとの合成が $p^{j-1}$ 倍であること）はノートの側のもの。
- `first_layers.tex` の命題「Ichimura and Nakajima」：**合う**。
- 間接の照合に使った Miller の Theorem 1.7 と MathSciNet のレビュー（「すべての $n$ と $p<500$ で $\mathbb{B}_{p,n}$ の類数は奇数」）は、原典の Proposition 1 から上の議論で出る形であり、原典の文面そのものではない。

### 4.2 Fukuda–Komatsu, Int. J. Number Theory 7 (2011), 1627–1635

読んだ範囲：p. 1627〜1628。$h_n$ は $\mathbb{B}_n=\mathbb{Q}(2\cos(2\pi/2^{n+2}))$ の類数。

- **Theorem 1.1（p. 1628）**：$\ell$ は奇素数、$2^c$ は $\ell\equiv1 \pmod 4$ かどうかに応じて $\ell-1$ か $\ell^2-1$ を割り切る 2 の冪のうち最大のもの、$m_\ell=2c-1+[\frac12\log_2\ell]$。このとき $n\ge m_\ell$ なら $\ell\nmid h_n/h_{m_\ell}$。
- **Corollary 1.2（p. 1628）**：$\ell$ が $10^9$ 未満の素数（「a prime number less than $10^9$」）なら、すべての $n\ge1$ で $\ell\nmid h_n$。除外される素数はない。
- **Theorem 1.3（p. 1628）**：$\ell\not\equiv\pm1 \pmod{32}$ なら、すべての $n\ge1$ で $\ell\nmid h_n$。
- 序（p. 1627）には、Weber が $h_n$ は奇数であることを示し $h_1=h_2=h_3=1$ を確かめたこと、Cohn、Bauer、Masley、van der Linden が $h_4=h_5=1$ を確かめたことが書いてある。

ノートとの照合：

- `k49_k81.tex` 55 行、`k125.tex` 757 行：どちらも方法や問題の型に触れるだけで、**合う**。
- Grantham–Smith の使い方（Corollary 1.2 で $10^9$ 未満の素因子を除く）：**合う**。
- **`docs/literature.md` 248 行の閾値 $m(2,\ell)=2s+\lfloor\frac12\log_2(\ell-1)\rfloor-2$ は、Theorem 1.1 の式 $2c-1+[\frac12\log_2\ell]$ と形が違う。** $s$ の定義か、本文の別の箇所の式による違いと思われるが、確かめていない。ノートはこの式を使っていない。

### 4.3 Coates (2012)：入手できず

- MathSciNet のレビュー（MR2908059、Kloosterman）によると、概説で、後半は Birch–Swinnerton-Dyer 予想の一般化を論じる。レビューが挙げる予想のひとつは「$F$ が総実なら、定数 $C(F)$ があって、$F$ の円分 $\hat{\mathbb{Z}}$ 拡大の $n$ 次の部分体の類数はどの $n$ でも $C(F)$ 以下」という形である。「すべての $\mathbb{B}_{p,n}$ の類数は 1 か」という問いの文面は、レビューにはない。
- Miller の論文のレビュー（MR3304606）は、「Coates が『すべての $\mathbb{B}_{p,n}$ の類数は 1 か』と問うた」「$\mathbb{B}_{17,1}$、$\mathbb{B}_{19,1}$、$\mathbb{B}_{23,1}$ は GRH のもとで類数 1」をこの文献に帰している。
- したがって、統合ノートの 2 つの記述（Coates の問い、GRH のもとの $p=23$ の典拠）は、原典ではなく Miller と Gras に基づく。統合ノートの第 8 節にその旨を書いた（2026-12-24）。

## 5. PDF の場所（保存はしていない）

- Ichimura–Nakajima：`https://link.springer.com/content/pdf/10.1007/s12188-010-0036-x.pdf`（8 ページ）→ `IchimuraNakajima2010AbhHamburg.pdf`
- Fukuda–Komatsu III：`https://www.worldscientific.com/doi/pdf/10.1142/S1793042111004782`（9 ページ）→ `FukudaKomatsu2011IJNT.pdf`
- Friedman 1989：`https://gdz.sub.uni-goettingen.de/download/pdf/PPN356556735_0098/LOG_0035.pdf`（購読は要らない）→ `Friedman1989Invent.pdf`
- Coates 2012：電子版の場所は分からない。

## 6. できなかったこと

- Coates 2012 の原典の照合。
- 4 本の PDF の Dropbox への保存。
- MathSciNet の From Reviews のうち、サイトの検索が返さなかった 12 件の確認。
- Friedman 1989 の Theorem 2.1 の文面を、この作業でもう一度読むこと（クラウドのセッションの書き写しによる）。
