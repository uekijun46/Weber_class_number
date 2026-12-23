# 文献の系統的な検索（2026-12-24）：12 個の体の類数 1 の先行結果

対象はノート `paper/class_number_one.tex` の定理 1.1 の 12 個の体 $k_m$、$m\in\{23,29,31,37,41,43,47,7^2,53,59,3^4,5^3\}$。目的は、「以前には知られていなかった」という記述の範囲を記録すること。

- 調査日：2026-12-23（UTC。利用者の現地の日付では 12-24）。下に挙げるページは、すべてこの日にこのセッションで取得した。
- 記憶による記述はない。各項目に取得した URL を付けた。「こちらの計算」と書いたものは、取得した数値からこのセッションで計算したもの。
- 用語：「証明書」は、単項イデアルの生成元やその norm の一覧を収めたファイル（certificate）のこと。「検証プログラム」は、証明書を読んで各行を計算し直すプログラムのこと。
- 記号：$k_{p^n}$ は他の文献の $\mathbb{B}_{p,n}$。$k_{3^4}=\mathbb{Q}(\zeta_{243})^+$。$k_p$ の導手は $p^2$、$k_{7^2}$ の導手は 343、$k_{5^3}$ の導手は 625。

## 1. 結論

### 1.1 体ごとの判定

| $m$ | 導手 | 判定 | 典拠 |
|---|---|---|---|
| 23 | 529 | **先行する無条件の証明がある（未査読のソフトウェアのリポジトリ）。** ほかに GRH 下の結果 | J. Chakkour の GitHub リポジトリ（最初の commit は 2026-11-18、§4.1）。GRH 下：Miller の Table 1（典拠は Coates–Liang–Mihăilescu (2012) として Coates の ICCM の論文、§5.2） |
| 29 | 841 | 先行する証明は GRH 下のみ | Miller, J. Number Theory 150 (2015) の Table 2（arXiv:1410.2921v4 で確認、§5.2） |
| 31 | 961 | 先行する証明は GRH 下のみ | 同上 |
| 37 | 1369 | 見つからなかった | — |
| 41 | 1681 | 見つからなかった | — |
| 43 | 1849 | 見つからなかった | — |
| 47 | 2209 | 見つからなかった | — |
| $7^2$ | 343 | 見つからなかった | — |
| 53 | 2809 | 見つからなかった | — |
| 59 | 3481 | 見つからなかった | — |
| $3^4$ | 243 | 先行する証明は GRH 下のみ。**加えて、証明のない予告がある** | GRH 下：van der Linden (1982) の Theorem 2（zbMATH のレビューで確認、§5.3）。予告：Grantham–Smith, arXiv:2612.04342v1（2026-12-02）の Section 4（§3.1） |
| $5^3$ | 625 | 見つからなかった | — |

「見つからなかった」は、§2〜§4 の検索の範囲で、無条件の証明、GRH 下の証明、予告のどれも見つからなかったという意味。$m=37,41,43$ については、Miller の論文に「Hakkarainen の計算によれば、これらの体の類数は 10000 未満の奇素数で割れない」とある（§5.2）。これは類数の決定ではない。

### 1.2 ノートの記述に関わる発見

1. **$k_{3^4}$ について、Grantham–Smith の予告がある。** arXiv:2612.04342v1 の Section 4 に、準備中の原稿で「次数が 128 未満の最大実円分体のすべてについて、類数を確かめたか決定した」とある（原文は §3.1）。$\mathbb{Q}(\zeta_{243})^+=k_{3^4}$ は次数 81 なので、この範囲に入る。証明、数値、証明書は公開されていない（公開されているリポジトリは導手 512 だけを扱う、§4.2）。今のノートは Grantham–Smith を $k_{2^7}$ についてだけ引いている。$m=3^4$ の箇所でこの予告に触れるのが正確である。
   - 残りの 11 個の体は、この予告の範囲に入らない。理由：予告は最大実円分体についてのもので、$k_{23},\dots,k_{59}$、$k_{7^2}$、$k_{5^3}$ は最大実円分体ではない。これらを含む最大実円分体 $\mathbb{Q}(\zeta_{p^2})^+$（$p\ge23$）、$\mathbb{Q}(\zeta_{343})^+$、$\mathbb{Q}(\zeta_{625})^+$ の次数は $253$ 以上、$147$、$250$ で、どれも 128 以上。Galois 群は巡回群なので exponent は次数に等しく、32 を超える（次数はこちらの計算）。
   - 時間の前後（参考）：このリポジトリで $k_{3^4}$ の計算が入ったのは 2026-11-24（`git log`、commit 6e2eb61、94fff84）。Grantham–Smith の arXiv への投稿は 2026-12-02。どちらも査読を受けていない。
2. **Grantham–Smith の原典を読んだ（PDF の全文、10 ページ）。** ノートの「$k_{2^7}$ の類数を GRH なしに扱っている」は原典と合う（Theorem 1.1）。ノートの「原典は読んでいない」という文と TODO は、この記録をもとに直せる。内容の要点は §3.1。
3. **$k_{23}$ の帰属は今のノートの書き方でよい。** Chakkour のリポジトリの README の数値（$5\cdot10^7$ 未満の完全分解素数 99,167 個、それより大きい素数 55 個、$h<37.72$）は、ノートの注意 `rem:23` の記述と一致した。論文や arXiv の番号は README にも `CITATION.cff` にもない。arXiv の著者検索でも該当の原稿はない（§3.3）。このリポジトリでの $k_{23}$ の関係式は 2026-11-26 に入っていて（`git log`、commit 2a195ba）、Chakkour の最初の commit（2026-11-18）のほうが早い。
4. **GRH そのものの証明を主張するプレプリントが 2026 年 11〜12 月の arXiv にある（§3.4）。** B. Liu, arXiv:2612.00545（総実体と CM 体の Dedekind ゼータ関数の拡張 Riemann 予想）、arXiv:2612.21460、arXiv:2612.28560 など。内容の当否はこの調査では判断していない。これらが正しければ、$m\in\{3^4,23,29,31\}$ の GRH 下の先行結果は条件が外れる可能性がある（どの $L$ 関数の予想が要るかの照合はしていない）。今のノート `class_number_one.tex` はこれらに触れていない（`k49_k81.tex` の第 5 稿は触れている）。ノートの証明がこれらに依存しないことを一言書く必要があるかは、利用者の判断。「GRH のもとでも知られていなかった」8 個の体の判定は、この件に影響されない。
5. **Gras の概説の一覧は $m=23$ を GRH なしの側に書いている。** HAL hal-02935539v3 の §1.1 は、Miller の表の内容として「$\ell^n=2^7,3^4,5^2,11,13,17,19,23,29,31$（$2^7,3^4,29,31$ は GRH 下）」と書く。Miller の Table 1 では $\mathbb{B}_{23,1}$ は GRH 下である（§5.2）。$k_{23}$ の典拠として Gras の概説を引くのは避ける。
6. **$h(k_{2^3})=1$ の帰属が文献で分かれる（12 個の体の外だが、ノートの序文に関わる）。** ノートは「Weber が $n\le3$ で $h(k_{2^n})=1$ を示した」と書く。吉崎の概説（arXiv:2211.15201、§2.1）は同じことを書く。Miller の Table 1 は $\mathbb{B}_{2,3}$ を Cohn (1960) とする。Grantham–Smith の §1 は、次数 4 の体は Weber（Lehrbuch der Algebra, 1899）、次数 8 の体は Cohn とし、「Cohn によれば、Weber は Reuschle の表が 100 までしかないと考えて証明に至らなかった」と書く。Weber と Cohn の原典は読んでいない。
7. **近い主題で、類数の決定ではない結果（引用の候補）。**
   - Kogoshi–Morisawa, Exp. Math. 29 (2020), 470–474（Zbl 1491.11104）：$p=29,31$ で、$\ell$ が $p^2$ を法とする原始根なら、すべての $n$ で $\ell\nmid h(k_{p^n})$（zbMATH のレビューによる）。
   - Jakhar–Ram, Can. Math. Bull. 69 (2026), 1259–1271（Zbl 08288280）：$\mathbb{Q}(\zeta_{p^e})^+$ の類数は 2 にならない、ほかに実円分体の類数の上界（zbMATH の要約による）。
   - H. Fukui の GitHub リポジトリ `hirokifukui/weber-general-n`（v1.1.1、2026-09-22、§4.3）：$\mathbb{Z}_2$ 塔と $\mathbb{Z}_3$ 塔の相対類数 $h_n/h_{n-1}$ を割る素数についての限界。原稿に「$p=3$ では $n=4$ が、類数が無条件には知られていない最初の layer である」「$h_{3,4}$ そのものについては何も主張しない」とある。
8. **書誌の食い違い。** zbMATH は Miller, Acta Arith. 164 (2014) のページを 381–397 とする（Zbl 1305.11098）。Grantham–Smith の文献表と zbMATH の Miller (2015) の引用文献欄は 381–398。`docs/literature.md` の記録（原論文の PDF で 381–398）と合うのは後者。

## 2. zbMATH Open

URL は `https://zbmath.org/?q=`＋検索式（URL エンコード）。文書のページは `https://zbmath.org/`＋Zbl 番号。zbMATH は arXiv のプレプリントも題名と著者で収録している（下の検索で 2026 年 12 月の arXiv の原稿が出る）。

### 2.1 被引用文献（検索式 `rf:`＋zbMATH の内部番号。各文書のページの「Cited in … Documents」のリンク）

| 引用される文献 | Zbl | 検索式 | 件数 | うち 2014 年以降 |
|---|---|---|---|---|
| Miller, Acta Arith. 164 (2014) | 1305.11098 | `rf:6330481` | 21 | 21 |
| Miller, LMS J. Comput. Math. 17A (2014) | 1300.11109 | `rf:6340508` | 10 | 10 |
| Miller, J. Number Theory 150 (2015) | 1319.11078 | `rf:6403358` | 5 | 5 |
| Miller, Math. Comp. 84 (2015) | 1327.11079 | `rf:6460497` | 9 | 9 |
| van der Linden, Math. Comp. 39 (1982) | 0505.12010 | `rf:3796067` | 57 | 21 |
| Masley, Compositio Math. 37 (1978) | 0428.12003 | `rf:3666904` | 49 | 23 |
| Coates, ICCM 2010 の報告 (2012) | 1268.11088 | `rf:6059295` | 9 | 8 |
| Fukuda–Komatsu, Exp. Math. 18 (2009) | 1189.11033 | `rf:5644742` | 12 | 7 |
| Fukuda–Komatsu II (2010) | 1223.11133 | `rf:5862104` | 9 | 7 |
| Fukuda–Komatsu III (2011) | 1226.11119 | `rf:5955384` | 19 | 18 |
| Fukuda–Komatsu–Morisawa (2014) | 1361.11072 | `rf:6455253` | 5 | 4 |
| Morisawa, Acta Arith. 153 (2012) | 1325.11121 | `rf:6013244` | 6 | 5 |
| Morisawa–Okazaki, Tohoku Math. J. 65 (2013) | 1280.11069 | `rf:6214258` | 8 | 8 |
| Morisawa–Okazaki, J. Théor. Nombres Bordeaux 28 (2016) | 1415.11165 | `rf:6697280` | 7 | 7 |
| Horie–Horie, Tohoku Math. J. 61 (2009) | 1238.11101 | `rf:5687943` | 8 | 4 |
| Horie–Horie, J. Math. Soc. Japan 64 (2012) | 1276.11175 | `rf:6121405` | 5 | 5 |
| Horie–Horie, Proc. Japan Acad. 85 (2009) | 1234.11146 | `rf:5678686` | 5 | 4 |
| Ichimura–Nakajima, Abh. Hamburg 80 (2010) | 1222.11126 | `rf:5821521` | 7 | 4 |
| Hakkarainen, Math. Comp. 78 (2009) | 1214.11141 | `rf:5813059` | 4 | 4 |
| Schoof, Math. Comp. 72 (2003) | 1052.11071 | `rf:1871624` | 28 | 22 |
| Buhler–Pomerance–Robertson (2004) | 1106.11039 | `rf:2154278` | 14 | 9 |
| Kogoshi–Morisawa, Exp. Math. 29 (2020) | 1491.11104 | `rf:7330984` | 1 | 1 |
| Gras, J. Number Theory 228 (2021) | 1472.11279 | `rf:7377285` | 2 | 2 |
| Yoshizaki, J. Théor. Nombres Bordeaux 35 (2023) | 1539.11142 | `rf:7750324` | 3 | 3 |
| Fieker–Zhang, LMS J. Comput. Math. 19 (2016) | 1409.11094 | `rf:6601144` | 6 | 6 |
| Friedman, Invent. Math. 98 (1989) | 0694.12006 | `rf:4136067` | 43 | 27 |

- 重複を除くと、2014 年以降の引用する文書は 108 件。全部の題名を見た。題名に類数、円分体、$\mathbb{Z}_p$ 拡大が現れるものは 47 件。
- レビューまたは要約を読んだもの（どれも 12 個の体の類数を決めていない）：
  - Kogoshi–Morisawa (2020、Zbl 1491.11104)：上の 1.2 の 7。
  - Prakash, Indian J. Pure Appl. Math. 57 (2026)（Zbl 1589.11252）、Chakraborty–Hoque, Chin. Ann. Math. B 46 (2025)（Zbl 1577.11179）、Chakraborty–Rao, Bol. Soc. Mat. Mex. 32 (2025)（Zbl 08270083）：類群が自明でない実円分体の無限族。
  - Yoshizaki (2025、Zbl 1589.11253)、Gras (2021、Zbl 1472.11279)：概説と、$p$ 類群、Tate–Shafarevich 群。
  - Kim, Honam Math. J. 44 (2022)（Zbl 1549.11170）：$k_{p^n}$ の $p$ 類群が自明であることの初等的な証明。
  - Ram, Ramanujan J. 67 (2025)（Zbl 1571.11133）：$\mathbb{Q}(\zeta_{p^a})$ の類数がある種の平方因子のない数にならないこと。
  - Jakhar–Ram (2026、Zbl 08288280)：上の 1.2 の 7。
  - Li, Arch. Math. 119 (2022)（Zbl 1503.11137）：多項式の反復で作る体の塔。
  - Mishra–Schoof–Washington, Monatsh. Math. 195 (2021)（Zbl 1472.11277）：任意の有限アーベル群が実円分体の類群の部分群に現れること。
  - Biasse, SAC 2017（Zbl 1384.94035）、Barbulescu–Poulalion, AFRICACRYPT 2023（Zbl 1537.81058）：暗号の算法。
  - Fieker–Zhang (2016、Zbl 1409.11094)：総実アーベル体の類数の $p$ 部分を確かめる算法。これを引用する 6 件に、円分 $\mathbb{Z}_p$ 拡大の layer を扱うものはない。
  - Siksek–Visser, Algebra Number Theory 19 (2025)（Zbl 1569.11090）：円分 $\mathbb{Z}_\ell$ 拡大の上の曲線。
  - Miller, RIMS Kôkyûroku Bessatsu B64 (2017)（Zbl 1415.11164）：素数導手 251、257、263 の類数（GRH 下）。
  - Kim–Miller, Math. Comp. 88 (2019)（Zbl 1469.11435）：120 次の非アーベル体の類数 1（無条件）。
  - Schoof (2020、Zbl 1453.11140)：$\mathbb{Q}(\zeta_{l-1})$ についての Plans の定理の別証明。
  - Pandey–Ram, Acta Arith. 222 (2026)（Zbl 1592.11143）、Barbulescu–Ray (2020、Zbl 1460.11131)、Fukuda–Komatsu, LMS J. Comput. Math. 17A (2014)（Zbl 1296.11141）、Agathocleous, Acta Arith. 165 (2014)（Zbl 1331.11118）、Horie–Horie, Proc. Japan Acad. 92 (2016)（Zbl 1415.11153）：主題が別。
- レビューからの引用（`ci:`）：`ci:6330481` 3 件、`ci:3666904` 2 件、`ci:1871624` 6 件、`ci:3796067`、`ci:5955384`、`ci:6460497` は 1 件ずつ（Miller の LMS の論文、Fukuda–Komatsu II、Miller の 2017 年の論文）。新しい文書はなかった。

### 2.2 キーワード検索

| 検索式 | 件数 | 関係する文書 |
|---|---|---|
| `any:"Weber's class number problem"` | 15 | 既知の文献だけ（Fukuda–Komatsu I〜III、Morisawa、Morisawa–Okazaki、Miller、Gras、Yoshizaki、Aoki 2024） |
| `ti:"Weber" & ti:"class number"` | 13 | 同上 |
| `any:Weber & any:"class number*" & py:2014-2027` | 20 | 同上。ほかは主題が別 |
| `ti:Weber & py:2024-2027 & cc:11` | 3 | Yoshizaki 2025 だけ |
| `ti:"class number*" & ti:cyclotomic & py:2014-2027` | 38 | 2.1 に挙げたもののほか、Fujima–Ichimura、Ichimura（素数導手の実アーベル体）、Fukuda 2022（$\mathbb{Q}(\zeta_p)$ の部分体の相対類数）。12 個の体の類数の決定はない |
| `ti:"class number" & py:2026-2027` | 30 | Grantham–Smith（arXiv:2612.04342）。ほかは主題が別（Grobner, arXiv:2610.24900 は §3.4） |
| `ti:"class number*" & ti:"extension*" & py:2014-2027` | 26 | 該当なし（Souza, arXiv:2610.37490 は岩澤の類数公式の別証明。arXiv の要旨で確認） |
| `ti:"class number*" & (ti:"real abelian" \| ti:"totally real" \| ti:"real cyclic") & py:2014-2027` | 9 | 該当なし |
| `any:"class number*" & any:"Z_p-extension*" & py:2014-2027` | 29 | 該当なし |
| `any:"class number*" & any:"cyclotomic" & any:"extension of the rational*" & py:2014-2027` | 2 | 該当なし（Konomi–Morisawa の類半群） |
| `ab:"class number*" & ab:"layer*" & ab:cyclotomic & py:2014-2027` | 15 | 該当なし（Aoki の $\mathbb{Q}(\sqrt5)$ の $\mathbb{Z}_2$ 拡大など） |
| `ab:"class number*" & ab:"conductor" & ab:"real cyclotomic" & py:2014-2027` | 6 | 該当なし |
| `any:"class number one" & any:"real cyclotomic"` | 1 | Washington の本（第 2 版） |
| `any:"class number*" & any:regulator & any:Friedman` | 0（結果の一覧が空のページ） | — |
| `ab:"class number*" & ab:"243"` | 33 | 該当なし（Masley 1976 のほかは主題が別） |
| `ab:"class number*" & ab:"343"` | 18 | 該当なし |
| `ab:"class number*" & ab:"625"` | 2 | 該当なし |
| `any:"class number*" & any:"243"`、同 `"343"` | 65、51 | ページ番号などへの一致が多い。2014 年以降に該当なし |
| `any:"zeta_{243}" \| any:"zeta_{343}" \| any:"zeta_{625}" \| any:"zeta_{529}"` | 0 | — |
| `any:"B_{3,4}" \| any:"B_{7,2}" \| any:"B_{5,3}" \| any:"B_{23,1}" \| any:"B_{37,1}"` | 6 | 全部が主題の別の文書 |
| `ti:"class number*" & ti:"zeta*" & py:2010-2027` | 8 | 該当なし |

### 2.3 著者検索

| 検索式 | 件数 | 結果 |
|---|---|---|
| `ai:miller.john-c` | 6 | 最後は Kim–Miller (2019)。2020 年以降の文書はない |
| `au:Grantham, Jon*` | 24 | 類数についての文書は arXiv:2612.04342 だけ |
| `au:"Smith, Michael J" & ti:"class number"` | 0 | 著者名の形が合わなかった可能性がある。arXiv の著者検索（§3.3）で補った |
| `ai:fukuda.takashi & py:2014-2027` | 6 | 該当なし |
| `ai:komatsu.keiichi & py:2014-2027` | 5 | 該当なし |
| `ai:morisawa.takayuki` | 16 | 円分 $\mathbb{Z}_p$ 拡大については Kogoshi–Morisawa (2020) と Morisawa (2024、相対単数の filtration) まで |
| `ai:yoshizaki.hyuga` | 9 | 該当なし（zbMATH と arXiv での名前は Hyuga Yoshizaki） |
| `ai:gras.georges & py:2019-2027` | 25 | Weber の問題を扱うのは 2021 年の論文だけ。2022 年以降の題名に該当なし |
| `ai:schoof.rene & py:2003-2027` | 26 | 実円分体の類数の表は 2003 年の論文だけ（§5.3） |
| `au:Friedman, Eduardo & py:2014-2027` | 12 | 単数基準の下界。類数への応用はない |
| `au:Lemmermeyer, F* & py:2010-2027 & (ti:"class number*" \| ti:"class group*" \| ti:cyclotomic)` | 6 | 該当なし |
| `au:Horie, K* & au:Horie, M* & py:2008-2016` | 9 | 2.1 の被引用の確認に使った |
| `au:Mihailescu & au:Coates` | 0 | Coates–Liang–Mihăilescu の単独の文書は zbMATH にない |

## 3. arXiv

### 3.1 Grantham–Smith, arXiv:2612.04342v1 の原典

- `https://arxiv.org/abs/2612.04342`：題名「The class number of $\mathbb{Q}(\zeta_{512})^+$」、著者 Jon Grantham、Michael J. Smith、2026-12-02 投稿、v1 のみ、10 ページ。コメント欄にコードと証明書の場所として `https://github.com/31and8191/weber512` がある。
- `https://arxiv.org/pdf/2612.04342v1` の全文を文字に直して読んだ。
  - Theorem 1.1：$\mathbb{Q}(\zeta_{512})^+$（次数 128）の類数は 1（無条件）。
  - 方法：解析的類数公式から $hR<7.92\cdot10^{114}$。Friedman の恒等式（Invent. Math. 98 (1989) の Theorem A）と、$1.2\cdot10^8$ 未満の 15,900 個の完全分解素数の上の素イデアルが単項であること、2 の上の素イデアルから $R>7.92\cdot10^{105}$。Proposition 3.1：$h<10^9$。最後に Fukuda–Komatsu III の Corollary 1.2。
  - Theorem A.1：すべての整数 $n\ge2$ で、重み関数 $g_n$ は $(0,\infty)$ にちょうど 1 個の零点を持ち、最大値までは狭義に増加し、その後は狭義に減少して 0 に近づく。Friedman (Publ. Mat. 2007) の Theorem 2 の証明の正規化の誤りを直した、とある。
  - Section 4 の原文：「In a manuscript that we are preparing, as of this writing, we have checked or determined the class number of every such field with degree less than 128 or degree less than 512 with Galois group of exponent up to 32. For the latter we use the norm-relations techniques of Biasse, Fieker, Hofmann, and Page [2].」（such field は直前の文の maximal real cyclotomic fields）。続けて、導手 1024 の体は Friedman の公式では手が届かない、とある。
  - 「checked or determined」が無条件の結果を指すかは、文面からは決まらない。どの体が含まれるかの一覧もない。
  - 序文は $\mathbb{Z}_2$ 塔の歴史だけを述べる。奇素数 $p$ の layer への言及はない。
- 後続の原稿：arXiv の著者検索（§3.3）と 2026 年 11 月、12 月の math.NT の一覧（§3.2）に、Grantham–Smith の別の原稿はない。

### 3.2 月ごとの一覧（math.NT、cross-list を含む）

`https://arxiv.org/list/math.NT/2026-12?skip=0&show=2000` の形で取得し、題名を正規表現 `class.?number|class.?group|cyclotomic|Weber|regulator|Iwasawa|Riemann hypothesis`（9 月と 10 月は `class.?number|cyclotomic|Weber|regulator|Riemann hypothesis for|extended Riemann|generalized Riemann`）で絞った。

| 月 | 全件数 | 一致 | 12 個の体の類数に関わるもの |
|---|---|---|---|
| 2026-12（12-23 まで） | 755 | 32 | arXiv:2612.04342 だけ |
| 2026-11 | 845 | 23 | なし |
| 2026-10 | 854 | 23 | なし |
| 2026-09 | 812 | 21 | なし |

題名に「class number」を含んで主題の別のもの：2612.15733、2612.21176、2612.21858、2611.10606、2611.12528、2611.24948、2611.34150、2611.36495、2610.03976、2610.07180、2610.16953、2610.21511、2610.23690、2610.24900、2610.28001、2610.33110、2610.34556、2610.37377、2610.37490、2609.05950、2609.16678、2609.16960、2609.27434。

### 3.3 検索ページ

URL は `https://arxiv.org/search/?query=…&searchtype=all`（著者検索は `searchtype=author`）。arXiv の検索は題名、著者、要旨などの書誌事項が対象で、本文は対象でない。

| 検索語 | 件数 | 関係する結果 |
|---|---|---|
| `Weber class number` | 44 | 2211.15201（Yoshizaki）、2210.06182、2010.06399、2009.05278（Gras）、1405.1094（Miller）。新しいものはない |
| `class number cyclotomic Z_p-extension` | 9 | 1410.2921（Miller）だけ |
| `class number real cyclotomic field unconditional` | 2 | 2609.15190（Hofmann–Johnston、$p$-rationality と単数群の $p$ 飽和の算法。要旨によれば類数を計算しない方法）、ほか 1 件は主題が別 |
| `Friedman regulator class number` | 1 | 2612.04342 |
| `class number real cyclotomic` | 68 | 2612.04342 は出ない（要旨に real cyclotomic の語がない）。12 個の体に関わるものはない |
| `"class number" "cyclotomic" "extension of the rationals"` | 1 | 1410.2921 |
| `"class number" "Z_p-extension" rationals layer` | 1 | 1410.2921 |
| `"class number" "real cyclotomic" "generalized Riemann hypothesis"` | 1 | 1407.2373（Miller） |
| `"class number" "512"` | 2 | 2612.04342、ほか 1 件は主題が別 |
| `"class number" cyclotomic "without assuming"`、`"class number" "cyclotomic" "unconditionally"`、`"class number one" "totally real" regulator`、`"class number 1" cyclotomic layer`、`class number totally real field upper bound principal ideals Miller` | 各 0 | — |
| 著者 `Grantham, Jon` | 22 | 類数については 2612.04342 だけ |
| 著者 `Smith, Michael J` | 33 | 類数についての原稿は 2612.04342 だけ（ほかは天文学、材料の力学など、主題の別の原稿） |
| 著者 `Miller, John C` | 33 | 数論は 1405.1094、1407.2373、1410.2921、1606.09320（最後は 2016 年。ほかは同名の別人の天体物理の原稿） |
| 著者 `Chakkour` | 2 | 別人の原稿だけ。J. Chakkour の原稿はない |

### 3.4 GRH の証明を主張するプレプリント（文脈。内容は判断していない）

一覧と検索（`"extended Riemann hypothesis" "Dedekind zeta" totally real`、3 件）で見つけ、要旨を読んだもの。

- B. Liu, On the Extended Riemann Hypothesis for Totally Real and CM Fields, arXiv:2612.00545（2026-11-30 投稿、v2 は 12-03）。要旨：すべての総実体と CM 体の Dedekind ゼータ関数について拡張 Riemann 予想を証明する、とある。コメント欄に、最初の版は 2026-11-29 に Hexagon に投稿した、とある。
- B. Liu, An alternative proof of the extended Riemann hypothesis for Dedekind zeta functions, arXiv:2612.21460（2026-12-14）。数体の Dedekind ゼータ関数と位数有限の Hecke $L$ 関数。Lean による形式化は進行中、とある。
- B. Liu, Two alternative proofs of Artin holomorphy and the extended Riemann hypothesis, with applications, arXiv:2612.28560（2026-12-16）。
- B. Liu, On a complete written proof of the Generalized Riemann Hypothesis for Dirichlet L-Functions, arXiv:2611.38136（2026-11-27）。
- W. D. Banks, The Alpöge-Claude proof of the Riemann hypothesis, arXiv:2612.09198（2026-12-05）。要旨：Lean で形式化された、Dirichlet $L$ 関数の Riemann 予想の証明の解説。
- H. Grobner, All totally real abelian number fields of class number one are Euclidean, arXiv:2610.24900（v3 は 2026-12-03）。コメント欄に、総実体と CM 体についての ERH の主張が急速に出ていることへの言及がある。類数の決定ではない。
- 一覧にはほかに 2612.00887、2612.01091、2612.03144 などの関連する題名がある（要旨は読んでいない）。
- `"class number" Alpöge` の検索は 0 件。これらの主張から類数の結果を導いたと述べる原稿は、検索の範囲では見つからなかった。

## 4. GitHub

GitHub の API は、このセッションに結び付いていないリポジトリには使えなかった（`gh api repos/…` は 403）。公開リポジトリは `git clone` で取得できたので、内容と履歴は clone で確かめた。`gh search repos` は使えた。

### 4.1 `johnchakkour/b23-class-number`

- 取得：`git clone https://github.com/johnchakkour/b23-class-number`。HEAD は 16e277c（2026-12-08）。commit は 12 個。最初の commit は 9ed16cf（2026-11-18、題は「Unconditional proof that the class number of B_{23,1} is 1」）で、証明書、検証プログラム、探索のプログラムを含む。最後の commit は 2026-12-08（文面の修正）。ブランチは `main` だけで、tag はない。
- README の主張：$\mathbb{B}_{23,1}$ の類数は 1（GRH を仮定しない）。以前は GRH 下で知られていた（Miller の Table 1）、とある。
- 方法（README による）：
  - 各完全分解素数 $q$ について、norm が $\pm q$、または $\pm q$ と「素イデアルが単項と分かっている素数」の積になる元を示す。
  - Miller, Math. Comp. 84 (2015) の Lemma 3.1 を $c=50$、証明書の 99,222 個の素数に使い、$h<37.717103$。
  - 岩澤の定理と Masley の階数定理（Compositio Math. 37 (1978) の Corollary 2.15）から、$h>1$ なら $h\ge47$。
- 証明書：$5\cdot10^7$ 未満の完全分解素数 99,167 個と、それらの行が依存するより大きい素数 55 個。探索は、係数が $\{-1,0,1\}$ の元 $47{,}071{,}589{,}413$ 個の全数の探索。
- 論文、arXiv の番号への言及はない。`CITATION.cff` の種類は software。README の末尾に、コードは AI の助けを得て書いた、とある。
- この調査では検証プログラムを実行していない。査読の有無は README からは分からない（ノートの「査読つきの出版物にはまだ現れていない」は、zbMATH と arXiv に該当の文書がないことと合う）。

### 4.2 `31and8191/weber512`（Grantham–Smith のリポジトリ）

- 取得：`git clone https://github.com/31and8191/weber512`。HEAD は b4c1be1（2026-11-14）。commit は 2 個（2026-11-10、2026-11-14）。
- 内容：導手 512 だけ。15,900 個の完全分解素数、16,525 個の単項性の証明書、探索と検査のプログラム、解析的な上界の入力と記録。`CHANGELOG.md` によれば、2026-11-10 の版は 4,737 個の素数と「450 億までの素因数の除外の計算」を使い、2026-11-14 の版で 15,900 個に増やして Fukuda–Komatsu の Corollary 1.2 を直接使う形にした。
- 導手 243、343、625、$p^2$ についての内容はない。`*.md`、`*.py`、`*.cpp`、`*.gp`、`*.bib`、`Makefile`、`*.cff`、データ以外の `*.json` を、語 `243|343|625|529|841|961|1369|1681|1849|2209|2809|3481` で検索して 0 件。`conductor` を含む行は、導手 512、Miller の結果として引く導手 256、および留数を計算するプログラム `analytic/proofs/cyclotomic_regulator_bound.cc` の引数（導手 $m\le10000$ と部分群の生成元を受け取る一般的な形）だけ。このプログラムを実行するスクリプト `scripts/run_analytic.py` が渡す導手は 512 だけ。
- 同じ所有者のほかのリポジトリの一覧は取得できなかった（API とウェブのページがどちらも拒否された）。

### 4.3 `gh search repos`

| 検索語 | 結果（上位） |
|---|---|
| `"class number" cyclotomic` | `twinheterodox/number-fields-and-arithmetic-geometry`、`hirokifukui/weber-general-n`、`johnchakkour/b23-class-number`、`31and8191/weber512`、ほか 1 件（多項式の Java のパッケージ） |
| `real cyclotomic class number` | `31and8191/weber512`、ほか 1 件（同上） |
| `Weber class number` | `uekijun46/Weber_class_number`（このリポジトリ）だけ |
| `b23-class-number`、`weber512` | それぞれ該当のリポジトリ |
| `class number cyclotomic Z_p-extension`、`cyclotomic Zp extension class number`、`Friedman regulator class number`、`class number unconditional GRH certificate` | 0 件 |
| `"class number" "Z_p-extension"`、`"class number" cyclotomic unconditional`、`"class number" "real cyclotomic"`（README を対象） | 0 件 |
| `class number one number field certificate`、`Weber class number problem`、`"Weber" "class number problem"`（README を対象） | 主題の別のリポジトリだけ |

- `hirokifukui/weber-general-n`（clone で確認、HEAD は cc1bc58、2026-09-22、v1.1.1）：著者は Hiroki Fukui。$\mathbb{Z}_2$ 塔（$n\ge2$）と $\mathbb{Z}_3$ 塔（$n\le5$ の定数）で、相対類数 $h_n/h_{n-1}$ を割りうる素数 $\ell$ についての限界。$p=3$、$n=4$ の系（`proofs/statements/cor_P3n4.tex`）：$\ell\equiv1\pmod{81}$ かつ $\ell>1.0728\cdot10^{33}$、または $\ell\equiv-1\pmod{81}$ かつ $\ell>3.2753\cdot10^{16}$ なら $\ell\nmid h_{3,4}/h_{3,3}$。原稿（`paper/draft/main_1.1.1.tex` の 428 行）に「The layer $n=4$ is the lowest whose class number is not known unconditionally … Nothing is claimed for $h_{3,4}$ itself」とある。$k_{3^4}$ の類数の決定ではない。
- `twinheterodox/number-fields-and-arithmetic-geometry`（clone で確認、HEAD は f7211be、2026-12-23）：類数 1 の虚 2 次体の判別式の限界など。12 個の体とは無関係。

## 5. そのほかの原典

### 5.1 Gras の概説（HAL）

- `https://hal.science/hal-02935539`（題名「Tate–Shafarevich groups in the cyclotomic $\hat{\mathbb{Z}}$-extension and Weber's class number problem」、版は v1〜v3、ページに表示される投稿日は 2020-11-08）。PDF は `https://hal.science/hal-02935539v3/file/Non-p-rational.pdf`（28 ページ）。
- §1.1 の原文：「the results given in [46, 47, Tables 1, 2] only concern $\ell^n = 2^7, 3^4, 5^2, 11, 13, 17, 19, 23, 29, 31$ ($2^7, 3^4, 29, 31$ under GRH)」。$3^4$ より上の $3$ 冪、$5^3$、$7^2$、37 以上の素数はない。
- Gras の 2022 年以降の文書は、zbMATH の著者検索（§2.3、arXiv の原稿を含む 25 件）で題名を見た。Weber の問題や円分 $\hat{\mathbb{Z}}$ 拡大の類数を扱うものはない。HAL の検索ページは自動の閲覧として拒否された（§6）。

### 5.2 Miller, Class numbers in cyclotomic $\mathbb{Z}_p$-extensions（arXiv:1410.2921v4）

- `https://arxiv.org/pdf/1410.2921`（v4、2015-01-01、「Accepted by the Journal of Number Theory」）。
- Table 1（以前から知られていた類数）：$\mathbb{B}_{3,4}$ は「1 (under GRH)、van der Linden (1982)」。$\mathbb{B}_{17,1}$、$\mathbb{B}_{19,1}$、$\mathbb{B}_{23,1}$ は「1 (under GRH)、Coates, Liang, Mihăilescu (2012) [3]」（[3] は Coates の ICCM の論文）。
- Table 2（新しい結果）：$\mathbb{B}_{13,1}$、$\mathbb{B}_{17,1}$、$\mathbb{B}_{19,1}$ は 1（Theorem 1.8）。$\mathbb{B}_{29,1}$、$\mathbb{B}_{31,1}$ は「1 (under GRH)、Pari via SageMathCloud」。
- §8：$\mathbb{B}_{p,1}$ の類数 1 は $p\le31$ で証明済み（$p=23,29,31$ は GRH 下）。
- §11：Hakkarainen の結果を $\mathbb{B}_{37,1}$、$\mathbb{B}_{41,1}$、$\mathbb{B}_{43,1}$ に使うと、これらの類数は 10000 未満の奇素数で割れない。
- 本文を `B47|B53|B59|B7,2|B5,3|B49` で検索して 0 件。$k_{47}$、$k_{53}$、$k_{59}$、$k_{7^2}$、$k_{5^3}$ は現れない。

### 5.3 zbMATH のレビューで確かめたこと

- van der Linden (1982)、Zbl 0505.12010：Theorem 1（素数冪導手 $q$、$\varphi(q)\le66$ なら $h=1$）。Theorem 2（GRH 下。$q=163$ で $h=4$、ほかの $\varphi(q)\le162$ の体は $h=1$）。導手 243 は $\varphi=162$ で Theorem 2 に入る。レビューの文は印刷版のスキャンから機械で作ったもので、誤りがありうる、と注記がある。
- Schoof (2003)、Zbl 1052.11071：素数導手 $l<10000$ の $\mathbb{Q}(\zeta_l)^+$ の類群のある部分群の位数の表。類数そのものと一致する確率が高いとするが、証明はない。素数導手だけなので、導手 243、343、625、$p^2$ は表にない（要約による。本文は取得できなかった）。
- Hakkarainen (2009)、Zbl 1214.11141：導手 2000 以下の実アーベル体の類数を割る 10000 未満の奇素数（次数を割らないもの）の表。類数の決定ではない。
- Masley (1978)、Zbl 0428.12003：素数導手 71 未満のアーベル体の類数 1 など。
- Miller, LMS J. Comput. Math. (2014)、Zbl 1300.11109：合成数の導手 $m$（$\varphi(m)\le116$ など）と $m=256$。GRH 下で $h^+_{512}=1$。
- Coates (2012)、Zbl 1268.11088：Tate–Shafarevich 群についての解説。レビューには「$F(\mathrm{cyc})$ の部分体の類数についての予想と、その方向の数値的な結果も論じている」とあるだけで、個々の体は挙げていない。

### 5.4 Biasse–Fieker–Hofmann–Page（arXiv:2002.12332v4）

- Grantham–Smith が Section 4 で挙げる方法の論文。`https://arxiv.org/pdf/2002.12332` の Table 1、Table 2 を見た。無条件に確かめた類数の導手は 255、272、320、340、408、480、273、315、364、456、468、504、520、560、624、720、780、840、455、585、728、936、1008、1092、1260、1560、1680、2520。全部が合成数で素数冪でない。12 個の体に関わる導手はない。

### 5.5 Yoshizaki の概説（arXiv:2211.15201v1）

- `https://arxiv.org/pdf/2211.15201`。類数 1 の一覧は $\mathbb{Z}_2$ 塔（$n\le7$、$n=7$ は GRH 下）だけ。奇素数 $p$ の layer の類数の決定は挙げていない。

## 6. 調査の限界

- **MathSciNet は使っていない**（このセッションからは届かない）。$m=37,41,43,7^2$ についての 2026 年 11 月の MathSciNet の確認は `docs/literature.md` にある。$m=47,53,59,5^3$ の MathSciNet での確認は、まだない。zbMATH Open での確認は、この文書で 12 個の体の全部について行った。
- zbMATH の検索は題名、レビュー、要約、キーワード、引用文献の対応づけが対象で、本文は対象でない。arXiv の検索も本文は対象でない。本文の中だけで 12 個の体の類数に触れる文書は、この調査では見つからない。
- 被引用文献は題名を全部見たが、レビューを読んだのは §2.1 に挙げたものだけ。zbMATH の引用文献の対応づけは完全ではない、とページに注記がある。
- 取得できなかったもの：
  - Schoof (2003) の本文（`www.ams.org` は許可されていないホスト）。
  - HAL の検索（自動の閲覧として拒否された。API のホストは許可されていない）。
  - GitHub の API とウェブのページ（所有者ごとのリポジトリの一覧、issue、Actions の記録）。
  - LMFDB、Google Scholar、出版社のページ。
  - Liu の原稿のコメント欄にあるプレプリントの置き場「Hexagon」。場所が分からず、探していない。AI を使った計算の結果がそこに置かれている場合、この調査には現れない。
- 探していないもの：学位論文、研究集会の講演の記録やスライド、個人のウェブページ、MathOverflow、arXiv の math.NT 以外の分類（cross-list されていないもの）、2026 年 8 月以前の月ごとの一覧。
- Grantham–Smith の準備中の原稿は公開されていない。どの体を含むか、無条件の結果かどうかは、Section 4 の 1 文からしか分からない。
- Chakkour のリポジトリと Grantham–Smith のリポジトリの検証プログラムは実行していない。主張の正しさは確かめていない。
- §3.4 のプレプリントの内容は判断していない。
- `gh search repos` は検索語との一致が粗い。上位の結果だけを見た。
- 12 月の一覧は 2026-12-23 までの分。それ以後の投稿は含まない。
