# 独立監査（第 4 回）：統合ノートの投稿直前の PDF `ju_class_number_one.pdf`

監査者は、ノート、プログラム、これまでの変更のどれも書いていない別のエージェント（Claude、Fable 5.2）です。日付は 2027-01-01 です。

対象は、著者が手元でコンパイルした PDF `ju_class_number_one.pdf`（18 ページ、SHA-256 `f48e97b6429aea4010df347d69e125958e73db7f68fa3340785a7bc73a35db6e`、Creator「TeX output 2027.01.01:0101」、Producer「dvipdfmx (20180506)」）です。題名は "Class number one for some layers of cyclotomic $\mathbb{Z}_p$-extensions of $\mathbb{Q}$" です。この PDF の tex ソースは監査の手元にありません。比べたソースは、リポジトリ `Weber_class_number` のブランチ `chat/2026-12-24`、commit **a0d656c** の `paper/class_number_one.tex` と `paper/class_number_one.bib` です。数値の比較の基準は、第 3 回の監査が見た commit **b6c092c** です。公開リポジトリは、手元の写し `class-number-one`（commit 3c5a21f、2026-12-29）を見ました。

監査側が書いたのは、この報告と `audit/class_number_one_v4/`（スクリプトと出力、一覧は同じフォルダの `README.md`）だけです。`paper/`、既存の証明書、既存の記録は変えていません。commit、push、Actions の起動はしていません。a0d656c のソースは `/tmp` に取り出してコンパイルしました（`paper/` の中ではコンパイルしていません）。

分類は、**(A)** 主張か証明の段を壊す誤り、**(B)** 直す必要があるが主張は残る誤りや欠落、**(C)** 小さな点、です。ページは PDF のページです。

## 0. 結論

**(A) 0 件、(B) 3 件、(C) 22 件です。**

- **定理 1.1（11 個の次数）は、本文の命題と補題から従います。** 第 7 節の証明は 23 次をあわせて扱いますが、場合分けの漏れ、仮定の漏れ、循環は見つかりませんでした。23 次を定理から外したあとの個数の表現（4 個の体、ほかの 8 個の体、11 個の次数、表 1 の 12 個の体）は、全部つじつまが合っています。第 2 節以降の命題と補題は、12 個の体の全部で使える形になっています（§2.1）。
- **PDF の本文は、a0d656c のソースと単語の単位で一致します。** 違いは、題名の "(Draft)" がないこと、日付の脚注がないこと、見出し "AI Declaration" が加わったこと、文献 [Gra21] が文献表にないこと、文献表の後ろの "Editorial notes" がないこと、だけです（§1.1）。AI についての段落の文そのものは、a0d656c では謝辞の中にすでにあります。加わったのは見出しだけです。
- **数と表は、第 3 回の監査の時点から、意図した変更のほかは変わっていません。** 5 個の表の行は、見出しの $m\to p^n$ を除いて全部同じです。新しい数は、2 個の例（$k_{23}$ と $k_{31}$）の 6 個の素数などで、例のノルムは整数だけの計算で確かめ直しました（§1.2、§1.3）。
- **(B) は 3 件です。** B1：§1.2 の「[Mil15, Theorem 1.8]」は arXiv 版の番号で、文献表にある出版版（J. Number Theory 150）では Theorem 7 です。B2：18 ページの文献 [Uek26b] の URL が右の余白に約 25 mm はみ出しています。この PDF にはリンクと目次のしおりが 1 個もありません。B3：公開リポジトリの README と CITATION.cff と `paper/` の PDF が草稿のままで、「ノートは何が監査されたかを述べている」という README の文は、投稿する版には当てはまりません。
- **Chakkour–Kim の原稿について本文が述べていることは、原稿と合います**（§3）。
- **公開リポジトリの写しは本文と合います。** 注意 4.13 の 3 個の SHA-256 は、写しの 3 個のファイルを計算し直した値と一致します。`SHA256SUMS` の 655 行は全部合います。表 2 の $r$、$|T|$、$Y$、$|c|$、$a_i\ne0$ の個数は、写しの 8 個の証明書を読んで数えた値と一致します（§1.4）。

## 1. 自分で確かめたこと

### 1.1 PDF と a0d656c のソースの比較

a0d656c の `class_number_one.tex` と `.bib` を `/tmp` に取り出し、`latexmk -pdf` でコンパイルしました（20 ページ、未定義の参照なし）。この PDF と監査の対象の PDF を `pdftotext` で文字にし、合字と引用符を正規化して、単語の列を `difflib` で比べました（`scripts/compare_words.py`、出力 `out_compare_words_pdf_vs_a0d656c.txt`）。対象は 10,926 語、a0d656c は 11,777 語で、違う箇所は 82 個です。その内訳は次のとおりです。

| 種類 | 箇所の数 | 内容 |
|---|---|---|
| 内容の違い | 6 | "(Draft)"（a0d656c だけ）、日付の脚注（a0d656c だけ。脚注の文字の取り出される位置も変わるので 2 か所）、見出し "AI Declaration"（対象だけ）、文献 [Gra21]（a0d656c だけ）、"Editorial notes" の全部（a0d656c だけ、821 語） |
| 図表の位置 | 5 | 表 1 と、その前後の 1 文の順序。表 4 の見出しの取り出しの順序 |
| 文献表の行の折り方 | 5 | [Cha26]、[Uek26a]、[Uek26b] の URL の位置。語は同じ |
| 記号の取り出し方 | 66 | 総和、総乗、積分、括弧（dvipdfmx と pdfTeX でフォントの符号化が違うため）と、添字の取り出しの順序 |

数字の違いは 1 個もありません。したがって、対象の PDF の本文は a0d656c のソースと同じ文です。見出し "AI Declaration" の下の段落は、a0d656c の 906〜907 行（謝辞の中）と同じ文です。

### 1.2 数値の比較（b6c092c と a0d656c）

`scripts/numbers_compare.py`（出力 `out_numbers_compare_b6c092c_a0d656c.txt`）で、桁区切りの `\,` を除いて、文献表より前の本文の数と、`tabular` の行を比べました。

- **5 個の表（表 1〜5）の行は、見出しの行（$m\to p^n$、$k_m\to k_{p^n}$）を除いて全部同じです。** b6c092c にあった「知られていた素数冪」の表は、§1.2 の文章に替わりました。
- b6c092c にだけある数は 24、137、111590、1316150、1333955、1685352 です。どれも探索と確認の記述の数で、a0d656c では文献表の後ろの "Editorial notes" に移り、対象の PDF にはありません。
- a0d656c にだけある数は、2 個の例の 7669、246319、1047779、85903、478139、926633、$\eta_{16}$ の 16、MSC の 2020 と 11Y40 の 40、モデル名の 5.2、5.5、5.6、[Mil15, Theorem 1.8] の 1.8 です。
- 個数が変わった数（1.1、125、3.1、2026、69863）は、削った表の説明、"Editorial notes" への移動、[CK26, Section 3.1] の追加で説明がつきます。

変わった数のうち、記録までたどる必要があるのは 2 個の例だけです。例は `docs/class_number_one_v1_changes.md` の「2026-12-25 深夜」に記録があり、下の §1.3 で計算し直しました。

### 1.3 小さな算術（計算し直したもの）

`scripts/check_arith.py`（出力 `out_check_arith.txt`、18 秒、不一致 0）。リポジトリのプログラムは使っていません。「浮動小数」と書いた行のほかは、整数と有理数だけの計算です。

- **生成元（§2）**：$g=5$（23、47）、$g=6$（41）、$g=3$（31、43、$7^2$）、$g=2$（29、37、53、59、$3^4$、$5^3$）は、どれも $(\mathbb{Z}/p^{n+1}\mathbb{Z})^\times$ の生成元です。
- **2 個の例**：ノルムを、$L\equiv1 \pmod{p^{n+1}}$ の素数 $L$ を法とする値と中国剰余定理で、補題 2.1(5) の上界を使って整数として求めました。$k_{23}$ の $-\eta_1+\eta_{16}-\eta_{17}-\eta_{19}+\eta_{20}$ のノルムは $1979275917217169=7669\cdot246319\cdot1047779$、$k_{31}$ の $-2+\eta_0+\eta_2+\eta_{17}-\eta_{25}$ のノルムは $-38060129575411261=-85903\cdot478139\cdot926633$ です。6 個とも素数で、それぞれの体で完全分解します。符号も本文と合います。公開リポジトリの写しでは、前者は `step1/data/k23/rows_1000000_25000000.txt` の $q=1047779$ の行、後者は `step1/data/k31/span_cert.txt` の行です。
- **第 7 節**：$t=47,59,197,163$。上界 $30.1354,42.7877,152.0639,99.8767$ は $t$ より小さいです。$\ell^2<t$ の素数とその位数（23：2、3、5 が 11、11、22。29：2、3、5、7 が 28、28、14、7。$7^2$：2、3、5、11、13 が 21、42、42、21、14。$3^4$：2、5、7、11 が 54、54、27、54）は本文どおりで、どれも $\ell^f>t$ です。2 の位数は 5、36、20、14、23、52、58、100 で、$2^f<B_{p^n}$ となるのは 31 と 43 だけです。
- **命題 6.4 と表 5**：$p^n\le47$ の 5 個の体で、試した上限は $B_{p^n}$ より大きく、個数（2、37、165、165、293）、$f\ge2$ の素数（5、73、3 と 163、257、281）、最大の $\ell$（373、10657、66749、66221、146359）は本文どおりです。53：位数は 1、2、4、13、26、52。$\ell^{13}<B_{53}$ の奇素数は 3 と 5 で、位数はどちらも 52。$f\in\{2,4\}$ かつ $\ell^f<10^{11}$ の素数は 528 個（$f=4$ は 23、83、401）。59：位数は 1、2、29、58。位数 29 の最小の素数は 3。$f\in\{29,58\}$ かつ $\ell^f<B_{59}$ の奇素数はありません。$f=2$ かつ $\ell^2<B_{59}$ の素数は 422 個です（$8.1\cdot10^{10}$ まで数えると 436 個）。$5^3$：$f\ge5$ かつ $\ell^f<B$ の奇素数はなく、$f\in\{2,4\}$ かつ $\ell^f<B$ の素数は 89 個です（$10^{10}$ まで数えると 90 個）。表 1 の最後の列は表 5 の 2 列の和です。
- **§1 の範囲の文**：§1.2 の一覧は $\{p^n\le19\}\cup\{5^2,3^3,2^5,2^6,2^7\}\cup\{23\}$ に等しく、§1.1 の文と合います。59 以下の素数 17 個は、§1.2 の一覧（2、3、5、7、11、13、17、19、23）と定理 1.1（29、…、59）で全部覆われます。23 は [CK26] によります。要旨の「$n=1$ かつ $29\le p\le59$、または $(7,2),(3,4),(5,3)$」は定理 1.1 の 11 個と同じ集合です。
- **表 3（浮動小数による照合）**：$e=44,56,138,364$。$\log\mathrm{rd}$ の表の値は計算値より $10^{-10}$ 以内で大きく、安全な向きです。$2c\sqrt\pi/(dB)$ を表の $B$ から計算すると、表の上界と $2\cdot10^{-4}$ 以内で合います（表の上界は丸める前の値から計算したと書かれているので、この差は丸めの範囲です）。
- **Minkowski の上界（浮動小数、§1.2 の文のため）**：$k_2$ は 1.41、$k_3$ は 2.00、$k_4$ は 4.24。$k_3$ で 2 は惰性（剰余次数 3）、$k_4$ で 3 は惰性（剰余次数 4）で、ノルム 4 以下の素イデアルは 2 の上のものだけです。したがって「Minkowski の上界から従う」は正しいです。
- **そのほか**：$\psi_4(1)=9999993/10^7>0$、$\psi_{12}(1)=5120000067/5120000000>0$、$58\cdot2^{47}<2^{53}$。完全分解する素数の個数（130425、150、327、28381、8160、2498、1457、1317、5333、15677）、最小の完全分解する素数（$k_{7^2}$ の 19）、$Y_0$（1000849、1000003、1001023、10002943）も篩で数え直して一致しました。$4\cdot10^9$、$3\cdot10^{10}$ までの個数と、$\ell\equiv1$ の素数の個数（表 5 の第 2 列の下の 3 行）は数え直していません（第 2 回の監査が数えています。値は変わっていません）。

### 1.4 公開リポジトリの写し

- `sha256sum -c SHA256SUMS`：655 行が全部 OK です。`git ls-files` は 656 個で、差は `SHA256SUMS` 自身です。
- 注意 4.13 の 3 個の SHA-256 は、`step1/data/k53/cert.txt`、`k59/cert.txt`、`k125/cert.txt` を `sha256sum` で計算した値と一致します。README の「Checksums」の 3 行とも一致します。
- 表 2（`check_arith.py` の J）：8 個の証明書を読み、行の数 $r$、ノルムを割る完全分解する素数の集合 $T$ の大きさ、$|c|$ の最大、$a_i\ne0$ の個数の範囲、$T$ に属さない最小の完全分解する素数を数えました。全部、表 2 とその説明（1000849、6835883、3187489、ほかは $Y$）に一致します。$a_i$ は全部 $\pm1$ です。ノルムと定義 4.7 の条件 (2) は計算し直していません。
- `records/k53`、`records/k59` の整数 $\operatorname{Nm}(\det C_i)$（`out_check_nmdet_records.txt`）：桁数は 43113 と 44278、48686 と 50453 で、表 2 と合い、それぞれの最大公約数は 1 です。$5^3$ は `records/k125/RESULT.md` と job のログに 16956 桁、22268 桁、gcd 1 とあります（整数そのものは `records/` になく、計算し直していません）。
- 表 3、表 4 と `checks/s1_*_agg.txt`、`checks/s2_*.txt`、`step2/friedman/out/`：$G_{\mathcal M}^\psi$、負の項、上界の 8 行と、Miller の不等式の 4 行は、出力の値を安全な向きに丸めたものになっています。$\sigma_1,\sigma_2$ は出力では $101/200$、$103/200$、$51/100$、$13/25$ で、本文の「$101/200$ と $13/25$ の間」と合います。
- README：定理の 11 個の次数、23 次は Chakkour–Kim の先行結果で同じプログラムが 2 つ目の証明を与えること、命題と注意と表の番号（Propositions 4.4、4.11、5.2、5.6、6.4、Remarks 4.12、4.13、Table 4、Section 1.1）は、対象の PDF と合います。合わない点は B3 です。

### 1.5 文献と帰属

- **Miller, J. Number Theory 150 (2015) の出版版**：利用者の Dropbox の `/Weberの類数問題/Miller2015JNT.pdf` の文字を読みました（読み取りだけ）。Table 1（p. 49）は、$\mathbb{B}_{2,3}$ を Cohn (1960)、$\mathbb{B}_{2,4}$、$\mathbb{B}_{3,2}$、$\mathbb{B}_{5,1}$、$\mathbb{B}_{7,1}$ を Bauer (1969)、$\mathbb{B}_{2,5}$ を van der Linden (1982)、$\mathbb{B}_{2,6}$ を Miller（Acta Arith.）、$\mathbb{B}_{3,3}$ を Masley (1978)、$\mathbb{B}_{5,2}$、$\mathbb{B}_{11,1}$ を Miller（LMS J. Comput. Math.）、GRH のもとで $\mathbb{B}_{2,7}$ を Miller、$\mathbb{B}_{3,4}$ を van der Linden、$\mathbb{B}_{23,1}$ を Coates, Liang, Mihăilescu (2012) に帰しています。Table 2 は $\mathbb{B}_{13,1},\mathbb{B}_{17,1},\mathbb{B}_{19,1}$ を「Theorem 7」、$\mathbb{B}_{29,1},\mathbb{B}_{31,1}$ を GRH のもとの計算としています。§1.2 の帰属は、定理の番号（B1）を除いて、この表と合います。表に 2、3、$2^2$ はありません。「Coates posed the following natural question: Do all $\mathbb{B}_{p,n}$ have class number 1?」もあり、§1.1 の Coates の文と合います。
- **Grantham–Smith (arXiv:2612.04342v1)**：abs と PDF を WebFetch で読みました（返ってきたのは 2026-12-15 に取得された写しです）。題名、著者、Theorem 1.1、Theorem A.1、Section 3.1、Section 4 の内容は、本文の記述と合います。Section 1 は、次数 2 の体を Wantzel（Euclid 整域）、次数 4 の体を Weber（Minkowski の上界と Reuschle の表）、次数 8 の体を Cohn に帰しています。次数 3 の体の記述はありません（C5）。
- **そのほかの帰属**（van der Linden の Theorem 1、Theorem 2、Theorems 6 and 8、Masley の Corollary 2.15、Miller の Acta Arith. の Lemma 5.1、LMS J. Comput. Math. の Theorem 1.1、Ichimura–Nakajima の Proposition 1、Neukirch の Chapter VII, Theorem 5.9、Friedman の Theorem 2.1 と Theorem A）は、`docs/literature.md`、`docs/literature_originals_2026-12-24.md`、`docs/literature_mathscinet_chat_2026-12-24.md` の記録と合います。第 3 回の監査のあとに変わっていない文で、原典は今回は見ていません。
- **「To our knowledge … was not known before, even under GRH」**：記録（`docs/literature_search_2026-12-24.md`、`docs/class_number_one_readability_proposals.md` の 2.2）の範囲では合います。8 個の次数（37、41、43、47、$7^2$、53、59、$5^3$）は、定理の 11 個から、GRH のもとで既知の 29、31、$3^4$ を除いたものと一致します。2026-12-24 以降の arXiv の一覧は、今回も確かめられませんでした（§5）。

### 1.6 文献表

`scripts/check_citations.py`（出力 `out_check_citations.txt`）：文献表は 27 項目で、本文で引かれるラベルも同じ 27 個です（出力の `qq` は数式 $[\mathfrak q_q]$ を拾ったものです）。[Gra21] は本文のどこにもありません。「??」と「[?]」はありません。各項目の語は、a0d656c の `.bib` からコンパイルした文献表と同じです（§1.1）。b6c092c からの `.bib` の変更は、[CK26] と [Uek26b] の追加、[Axi26] の URL、Cohn の題名の訂正（"real class number calculation"）、[Uek26a] の URL です。[CK26] の題名と著者は原稿と合います。

### 1.7 体裁

18 ページを 80 dpi の画像にして全部見ました。`scripts/check_layout.py`（出力 `out_check_layout.txt`）で、本文の幅（左右 30 mm の余白）の外に出る語を数えました。

- はみ出しは 1 か所です（B2）。
- 目次のページ番号（1、1、3、4、5、6、6、8、11、11、11、14、16）は実際のページと合います。
- 表 1〜5 に崩れはありません。1 ページの脚注（MSC、Keywords、リポジトリの URL）は印なしで下にあり、日付はありません。題名に "(Draft)" はありません。
- 表 2 は命題 4.11 の証明の箇条 (a) と (b) の間に入っています（C20）。17 ページの [Cha26] は語の間が広く空いています（B2 と同じ原因）。

## 2. 読んで確かめたこと

### 2.1 定理 1.1 の証明と、12 個の体への適用範囲

- **§2 の冒頭**「Let $p^n$ be 23 or one of the eleven degrees in Theorem 1.1」のあと、補題 2.1、命題 3.1、系 3.4、補題 3.5、§4.1 の定義と補題と命題 4.3、§4.2 の補題 4.6〜4.10 と命題 4.8、§6 の補題 6.1〜6.3 は、12 個の体の全部について述べられています。体を限るのは、命題 4.4（4 個の体）、命題 4.11 と 5.6 と 6.4（8 個の体）、命題 5.2（4 個の体）で、どれも明示されています。
- **真部分体の類数 1**：$n=1$ の 9 個の体の真部分体は $\mathbb{Q}$ だけです。$7^2$ は $k_7$、$3^4$ は $k_3,k_{3^2},k_{3^3}$、$5^3$ は $k_5,k_{5^2}$ で、命題 3.3 の 6 個の体で足ります。導手は 9、27、81、25、49 で $\varphi\le66$、$k_{5^2}$ は $\mathbb{Q}(\zeta_{125})^+$ から総分岐の 2 次拡大のノルムで降ろします。漏れはありません（書き方は C8）。
- **第 7 節**：$\ell\mid h$ とすると、系 3.4 で $\ell\nmid p^n$、$\ell^f\le h$。4 個の体では $\ell^f<t$ から $f\ge2$、$\ell^2<t$ となり、列挙した素数は全部 $\ell^f>t$ で矛盾します。8 個の体では $\ell^f<B_{p^n}$ で、奇数の $\ell$ は命題 6.4 が除き、$\ell=2$ は $2^f>B_{p^n}$（6 個の体）か Ichimura–Nakajima（31、43）が除きます。場合分けは尽きています。命題 3.3、命題 5.2、5.6、6.4 のどれも定理 1.1 や [CK26] を使わず、循環はありません。定理 1.1 の証明は 23 次の結果を使いません。
- **命題 6.4 の証明**：表 5 の素数が「$\ell^f<B_{p^n}$ の奇素数 $\ell\nmid p^n$ の全部」を含むことは、§1.3 のとおり 8 個の体の全部で確かめました。
- **個数の表現**：「four fields」（p. 6、p. 11）、「the other eight fields」（p. 2 の 3 か所、p. 2〜3、p. 6、p. 11）、「the eight fields of Table 2」（p. 3）、「eight values in Table 2」（p. 12）、「eight fields of Table 4」（p. 14）、「eight values of Table 4」（p. 16）、「the other eight values」（p. 17）、「eleven degrees」（p. 4）、「twelve fields of Table 1」（p. 5、p. 6）、「Among the fields of Theorem 1.1, only $k_{3^4}$」（p. 4）は、表 1 の 12 行（4 + 8）、表 2、4、5 の 8 行、定理の 11 個と合います。

### 2.2 第 3 回の監査のあとに形が変わった証明

命題 4.11 の文面（箇条 (1)〜(3)）と証明（(a)〜(d)）、命題 5.6 の証明（集合 $\mathcal P$、多項式、囲い込み）、補題 6.1 の証明、命題 3.2 の証明、補題 6.2 の証明の「$n=1$ のとき」の文を読みました。内容は第 2 回、第 3 回の監査が確かめた形と同じで、誤りは見つかりませんでした。命題 5.6 の「ノルムが $Y_0$ 未満の素イデアルは全部 $\mathcal P$ に属する」は、$n=1$ では惰性の素数のノルムが $2^{31}$ 以上であること、$5^3$ では剰余次数 5 の素数が $q<25.2$、剰余次数 25 以上の素数がないことから正しいです。

### 2.3 新しい文

- 「Together with the earlier results, Theorem 1.1 shows that $h(k_p)=1$ for every prime number $p\le59$」は、§1.2 の一覧と定理から従います（§1.3）。23 は [CK26] によりますが、本文も 23 次の証明を与えています。
- 「Our method also applies to $p^n=23$; it gives a second proof of the theorem of Chakkour and Kim (Remark 4.5)」、表 1 の脚注、§1.2 の「our computation verifies their result a second time, with relations that we computed with our own programs」、注意 4.5 の「we did not use the relations of the repository」は、互いに矛盾しません。言い方のそろえ方は C3 です。

## 3. Chakkour–Kim の原稿との照合

著者たちから私信で受け取った原稿（8 ページ）を読み、ノートがこの原稿について述べる文（題名と著者、23 次を GRH なしで証明したこと、証明書が [Cha26] にあること、Miller の不等式、係数が $\{-1,0,1\}$ の元の関係式、[CK26, Section 3.1]、$h(k_{23})<37.72$、Coates–Liang–Mihăilescu の帰属）を 1 文ずつ照合しました。ノートの文で原稿と合わないものは見つかりませんでした。

原稿は未公表なので、照合の表はこのリポジトリには置きません（親のセッションが、監査者の書いた表をこの段落に置き換えました。表のある版は、プロジェクトの文書 `claude/audit_class_number_one_v4.md` にあります）。

## 4. 指摘

### 4.1 (A)

ありません。

### 4.2 (B)

**B1（p. 3、§1.2「Miller proved the cases … and $p^n\in\{13,17,19\}$ [Mil15, Theorem 1.8]」）。**
文献表の [Mil15] は出版版（J. Number Theory 150 (2015), 47–73）ですが、「Theorem 1.8」は arXiv 版（arXiv:1410.2921v4）の番号です。出版版では「Theorem 7. The fields $\mathbb{B}_{13,1}$, $\mathbb{B}_{17,1}$ and $\mathbb{B}_{19,1}$ have class number 1.」で、Table 2 も「Theorem 7」と書いています（Dropbox の `Miller2015JNT.pdf` の p. 49 の Table 2 と、その後の定理の文で確かめました）。記録 `docs/literature.md` の 152 行にも「出版版の番号は arXiv 版と違う。… Theorem 7（arXiv 版では Theorem 1.8）」とあり、b6c092c の版と旧稿（`k49_k81.tex`、`first_layers.tex`）は「Theorem 7」でした。2026-12-26 に §1.2 を文章に書き直したとき、`docs/literature.md` の 59〜69 行の表（arXiv 版による）から番号を取ったためと思われます。
直し方：`\cite[Theorem 7]{Miller2015JNT}` にします。日本語版（173 行）も同じです。「[Mil15, Table 1]」「[Mil15, Table 2]」は出版版でも同じ番号です。

**B2（p. 18、文献 [Uek26b]。PDF の全体）。**
[Uek26b] の行「, *class-number-one*, Software repository, https://github.com/uekijun46/class-number-one,」が右の余白にはみ出しています。URL の右端は左から 581.3 pt で、本文の右端（510.2 pt）を 71.0 pt（25.1 mm）越え、紙の端まで 4.9 mm です。印刷すると切れるおそれがあります。あわせて、この PDF にはリンクの注釈が 0 個、参照先が 0 個で、URL、引用、相互参照、目次のどれもリンクになっておらず、しおりもありません（`pdfinfo -url`、`pdfinfo -dests`）。a0d656c を pdfLaTeX でコンパイルした PDF では、はみ出しは 0 個、URL のリンクは 11 個あります。対象の PDF は dvipdfmx で作られていて、hyperref がこの経路に合うドライバーで動いていないため、URL が行で折れず、リンクも作られていないと考えられます（ソースが手元にないので、原因は推定です）。17 ページの [Cha26] の行が広く空くのも同じ原因です。
直し方：(i) リポジトリと同じく `latexmk -pdf`（pdfLaTeX）で作る。(ii) dvipdfmx を使い続けるなら、`\documentclass[11pt,a4paper,dvipdfmx]{article}` のようにドライバーを指定する。(iii) どちらでも直らなければ、[Uek26b] の `HOWPUBLISHED` の URL の前で改行を許す（[Uek26a] のように URL が次の行に送られる形にする）。作り直したら `scripts/check_layout.py` で確かめられます。

**B3（公開リポジトリ `class-number-one` の README、CITATION.cff、`paper/`）。**
1 ページの脚注と [Uek26b] が指すリポジトリは、投稿する版と次の点で合いません。(i) `paper/class_number_one.pdf` は a0d656c の草稿（題名に "(Draft)"、20 ページ、"Editorial notes" つき）です。(ii) README の「(draft, December 2026)」「A PDF of the current draft is in `paper/`」「Status. Draft, not peer reviewed.」と、CITATION.cff の「Draft; paper/class_number_one.pdf in this repository.」。(iii) README の「the note states what was audited」は、"Editorial notes" の「Audits」の段落を指していますが、投稿する版にはこの段落がなく、本文は監査について何も述べません（"audits" の語は AI Declaration に 1 回出るだけです）。定理の内容（11 個の次数、23 次は先行結果）とプログラムの説明は合っています。
直し方：投稿する版を公開するときに、`paper/` の PDF を差し替え、README と CITATION.cff の「draft」の記述を改めます。(iii) は、「the audits are recorded in the working repository (`docs/audit_*.md`)」のように、記録の在りかを README に書く形にします。"Editorial notes" の「Data」の内容（リリース `data-2026-12`、`records/`、`checks/`）は README にすでにあります。

### 4.3 (C)

内容と帰属にかかわるもの：

- **C1（p. 1、要旨）.** 「The Weber–Coates class number problem asks whether …」は、この呼び名が既にあるものとして読めますが、呼び名は §1.1 で「we call this question the Weber–Coates class number problem」と導入するものです（記録でも、文献での使用は確かめていません。今回の検索でも見つかりませんでした）。要旨だけを読む人のために、「A question of Coates, which extends Weber's class number problem, asks whether …」とするか、このままにするかは著者の判断です。要旨の「GRH」は略さずに書くほうが安全です（要旨に定義のない略語を認めない雑誌があります）。
- **C2（p. 2 の §1.1、p. 3 の §1.2「with the certificate in [Cha26]」）.** 「certificate」は p. 3 で「第 1 段の元の一覧」として定義する語ですが、その前の p. 2 で、他人のリポジトリのデータについて定義なしに使っています。「with the data in the repository [Cha26]」とすると、定義した語を別の意味で先に使うことがなくなります。
- **C3（p. 2、p. 3 の表 1 の説明、p. 4）.** 23 次の位置づけの言い方が「a second proof」（2 か所）と「verifies their result a second time」（1 か所）に分かれています。後者は「彼らの結果はすでに 1 度検証されていて、これが 2 度目」とも読めます。「gives a second proof of their result」にそろえるとよいです。また、$h(k_{23})=1$ は番号のある主張としてはどこにも述べられておらず、「second proof」が指す文がありません。第 7 節の証明の最初の文を「We treat $p^n=23$ together with the degrees in Theorem 1.1; this also proves $h(k_{23})=1$ again.」のようにするか、注意 4.5 に 1 文を足すとよいです。
- **C4（p. 3「Remark 4.13 describes where the certificates are」）.** 注意 4.13 が述べるのは「証明書と検証器はリポジトリ [Uek26b] にある」と 3 個の SHA-256 だけで、直前の文と同じ内容です。また、29 次と $3^4$ 次の範囲のファイルは、リポジトリの本体ではなくリリース `data-2026-12` にあります（README）。文を「Remark 4.13 gives the checksums of the three largest certificates.」にし、注意 4.13 に「the large files are in the release `data-2026-12` of this repository; see its README」を足すとよいです。
- **C5（p. 3、§1.2 の最初の 2 文）.** (i)「(cf. [Mil15, Table 1])」の cf. は「比べよ」の意味なので、「(see [Mil15, Table 1])」が合います。(ii)「The cases $p^n\in\{2,3,2^2\}$ follow from the Minkowski bound (see also [GS26, Section 1])」：[GS26] の Section 1 が扱うのは 2 冪次の体だけで、$p^n=3$ の記述はありません。「; for $p^n\in\{2,2^2\}$, see also [GS26, Section 1]」とします。
- **C6（p. 4「In it, they have checked or determined …」）.** 準備中の原稿の中で確かめた、と読める時制です。「According to this announcement, they have checked or determined …」とします。続く文は、予告が $k_{3^4}$（次数 81）を含むことを読者に推させる形なので、「Hence the announcement includes the field $k_{3^4}$.」を足すと明確です。
- **C7（p. 4「we find the elements by lattice reduction and not by an exhaustive search」、p. 7 の注意 4.5「by lattice reduction for each split prime」）.** 記録（`relations/README.md` の 24 行）では、行の探索は「無作為な小さい元」と「素数ごとの格子の簡約」の両方です。$k_{23}$ の行が全部格子の簡約によるのかは、記録からは分かりませんでした。両方を使ったのなら「by random elements with small coefficients and by lattice reduction」とします。
- **C8（p. 6「By Proposition 3.3, for each of the twelve fields of Table 1, every proper subfield has class number 1」）.** $n=1$ の 9 個の体では真部分体は $\mathbb{Q}$ だけで、命題 3.3 は使いません。「Every proper subfield of each of the twelve fields of Table 1 is $\mathbb{Q}$ or one of the fields of Proposition 3.3; hence it has class number 1.」とします。
- **C9（p. 7、命題 4.4 の証明の最後の段落）.** プログラムが確かめることとして、ノルム、因数分解、素数であることだけが書かれています。命題 4.3 の条件（$q$ がちょうど 1 回割ること、ほかの完全分解する素因数が $q$ より小さいか、前の行にあること）と、範囲の中の完全分解する素数が全部行をもつことも確かめているはずなので、「and it checks the conditions of Proposition 4.3」を足します。
- **C10（p. 12「let $\mathcal M$ denote the set of all products of elements of $\mathcal P$」）.** 相異なる元の積だけとも読めます。式 (5.1) の Euler 積は重複を許す積と単位イデアルを含みます。「the set of all nonzero ideals of $O_{k_{p^n}}$ whose prime factors all belong to $\mathcal P$ (including $O_{k_{p^n}}$ itself)」とします。
- **C11（p. 11、命題 5.2 の証明「explicit bounds for the two remaining parts」）.** 2 つの部分が何かが書かれていません。「for the parts near $0$ and near $\infty$」のように書きます。
- **C12（p. 16、命題 6.4 の証明）.** (i)「the test succeeded with the first prime number $R$ that the program used, except for $p^n=59$ and $\ell=4013$」が、直前の「$p^n\in\{53,59,5^3\}$ かつ $\ell\equiv1$」だけについての文か、表 5 の全部についての文かが分かりません。範囲を書きます。(ii) 59 の場合、位数 29 だけを述べ、位数 58 に触れていません。「the least odd prime number of order 29 or 58 is 3, with $3^{29}>B_{p^n}$」とします。
- **C13（p. 17、第 7 節の後半）.** 「Hence $2^f>B_{p^n}$ unless $p^n\in\{31,43\}$」のあと、この 6 個の体で矛盾することが書かれていません。「; this contradicts $\ell^f<B_{p^n}$」を足すと、最後の「This is a contradiction. Hence $h(k_{p^n})=1$.」まで一直線に読めます。
- **C14（p. 3「All inequalities are proved with exact integer arithmetic, …」）.** 計算機が確かめるのは不等式だけではありません（最大公約数、互いに素であること、因数分解）。「All these statements are proved with …」とします。
- **C15（p. 2、(2)「the first identity gives no bound」）.** 「the first identity」が何を指すかが、前の 2 文からは取りにくいです。「the identity with $\psi=1$」とします。
- **C16（p. 17、AI Declaration）.** (i) 期間「in November and December 2026」：PDF の日付は 2027-01-01 で、この監査も 2027 年 1 月です。この監査への対応を版に入れるなら「from November 2026 to January 2027」になります。(ii) モデル名（Fable 5.2、Opus 5.5、Opus 5.6）と経路（claude.ai、Claude Code）は記録と合います（git の commit の署名に Fable 5.2 と Opus 5.5、`docs/audit_class_number_one_v2.md` と `docs/class_number_one_v1_changes.md` に Opus 5.6、commit の `Claude-Session` の行）。ほかのモデルを使っていないことは、記録からは確かめられません。11 月の作業は、手元の写しが浅い複製で commit としては見えませんが、`README.md` と `relations/README.md` の日付（2026-11-24 から）で確かめました。(iii)「the computations and their audits」の audits は、本文のほかの場所に説明がなくなりました（"Editorial notes" を外したため）。「and their independent checks」とするか、B3 の README の文で補います。(iv) 著者が数学の内容を確かめたという文はありません（記録では、利用者が読む前だったので入れなかったとあります）。投稿先の規定が求めるなら足します。見出しの名前も投稿先の規定に合わせます。
- **C17（p. 17、謝辞）.** 事実は記録と合います（原稿は 2026-12-28 に受領、リポジトリの README を 2026-11-24 に読んで方法が進んだ）。ソースには研究費の欄の TODO が注釈で残っています。記載するなら投稿の前に入れます。
- **C18（文献表）.** (i) [Mil14a]：「LMS J. Comput. Math. 17 (2014), 404–417」に「suppl. A」がありません。Miller 自身の文献表（J. Number Theory の出版版）は「17 (suppl. A) (2014) 404–417」です（第 2 回の監査の C12 の残り）。(ii) [CK26]：「preprint, 2026」だけで、読者が入手する手がかりがありません。公開されたら番号を足します。(iii) [Uek26a]：草稿の PDF を補題 6.2 の一部の典拠として引いていますが、証明は本文に全部あります。引用を残すかどうかは著者の判断です。
- **C19（p. 11、注意 4.12「For $p^n=59$, the condition is $58\cdot2^{47}<2^{53}$」）.** 58 と $2^{47}$ の意味（項の数 $p-1$ と、積の大きさ $2^{31}\cdot2^{16}$）が本文から分かりません（第 2 回の監査の C6 の残り）。1 句で説明します。
- **C20（体裁）.** (i) 表 2 が命題 4.11 の証明の箇条 (a) と (b) の間に入っています（p. 10）。表を命題の文の直後か証明の後に置くと読みやすいです。(ii) PDF の題名と著者の情報が空です（`pdfinfo`）。`\hypersetup{pdftitle=…,pdfauthor=…}` を入れるとよいです。
- **C21（記号と語、新しく気づいたもの）.** (i) p. 6 の命題 3.3 の証明の $\mathbb{Q}(e^{2\pi i/125})^+$ は、§2 で $\zeta_m$ を定義した後なので $\mathbb{Q}(\zeta_{125})^+$ と書けます。(ii) §4.2 の題「Relations used jointly」：定義 4.1 の「relation for $q$」は §4.2 では使われず、§4.2 の元は「admissible」な元です。定義した語を節の題で別の意味に使っています（第 2 回の監査の C11 の残りのうち、今の構成でとくに紛れるもの）。題を「Factorizations used jointly」とする案があります。(iii) p. 9 の命題 4.8 の証明「Let $\alpha$ be admissible for $T$」は「Let $\alpha\in O_{k_{p^n}}$ be an element that is admissible for $T$」、p. 14 の注意 5.7「For a point $y$」は「For a point $y\in[Y_0,N_{\mathrm{far}})$」とすると、元の属する集合が明示されます。(iv) p. 11「the constant of Euler」は、英語では「Euler's constant」がふつうです（「the inequality of Miller」などは一貫しているので、ここだけの指摘です）。
- **C22（p. 4「To our knowledge, …」と題名）.** (i) 文献を確かめた範囲の記述は "Editorial notes" とともに PDF からなくなり、作業用のリポジトリの `docs/literature*.md` にだけ残ります。arXiv の一覧の記録は 2026-12-23 までです。投稿の前に、12-24 以降の math.NT の一覧を一度見るとよいです。(ii) 題名は [CK26] の題名と始まりが同じです（"Class number one for some …"）。記録では、利用者が原稿を見たうえで題名はこのままと判断しています。

英語と書き方について、著者の方針に照らして確かめたこと：ダッシュ（em ダッシュ、en ダッシュの挿入句）はありません。英式の綴りは見つかりませんでした。「If …, then …」の then を落とした文はありません（then のない if は、定義の「… is settled if …」の形と、「by … if $r=p$」の形だけです）。「Let … be a …」と「Let … denote the …」の使い分けに誤りは見つかりませんでした。

## 5. 第 3 回の監査の指摘への対応の確認

対象の PDF で確かめました。"Editorial notes" にかかわる指摘は、節そのものが PDF にないので、a0d656c のソースで確かめました。

| 指摘 | 対応 | 確認 |
|---|---|---|
| B1（文献の確認の範囲） | a0d656c の "Editorial notes" に「from 2014 on」「did not return 12 further publications」が戻っている。対象の PDF にはこの節がない | ソースでは直っている。PDF では該当なし（C22） |
| C1（要旨の $k_m$） | 要旨は問題、結果、方法の 3 文になり、$k_m$ を使わない | 直っている |
| C2（settled の定義の位置） | p. 2 の本文に定義がある | 直っている |
| C3（表 5 の説明の range、第 3 列の範囲） | 「range」はなく、第 3 列が $\ell^f<B_{p^n}$ の全部を含むと書いてある | 直っている |
| C4（53 の場合分け） | 「$3^{52}>B_{p^n}$. Hence no prime number …」がある | 直っている |
| C5、C6（「Status」の文） | "Editorial notes" の「Audits」に移り、短くなった。PDF にはない | 該当なし |
| C7（補題 6.2 の証明の $n=1$） | 「If $n=1$, then these parts are zero, …」がある | 直っている |
| C8（日本語版の断定） | 対象の外 | 見ていない |
| C9 (i)（53 で最初の恒等式が上界を与えない） | 「a floating point computation indicates that …」 | 直っている（言い方は C15） |
| C9 (ii)（further） | 「This note contains no result that assumes GRH.」 | 直っている |
| C10（arXiv の一覧の期間） | a0d656c の "Editorial notes" は「to December 23, 2026」 | ソースでは直っている |
| C11（a third program） | 「further programs」 | 直っている |
| C12（Hexagon の URL） | 文献 [Axi26] に URL がある | 直っている |

第 2 回の監査の (C) のうち残るものは、C18 (i)（旧 C12）、C19（旧 C6）、C21 (ii)（旧 C11 の一部）に書きました。旧 C13（Cohn の題名）は直っています。旧 C15（浮動小数の仮定を序で述べる）は、p. 3 の「Floating point numbers were used only in …」で対応されています。

## 6. 確かめていないこと

- **長い計算のやり直し**（依頼どおり）：証明書の全行のノルムと因数分解、定義 4.7 の条件 (2)、行列式の剰余、$G_{\mathcal M}^\psi$ と負の項の囲い込み、補題 6.2 の判定そのもの。これらは、数と表が第 3 回の監査の時点と同じであること、公開リポジトリの写しの記録と出力が本文と合うことを確かめただけです。$4\cdot10^9$、$3\cdot10^{10}$ までの完全分解する素数の個数と、表 5 の第 2 列の下の 3 行も数え直していません。
- **対象の PDF の tex ソース**：手元にないので、PDF の文字と画像、a0d656c との比較から判断しました。B2 の原因（hyperref のドライバー）は推定です。Dropbox の `/Weberの類数問題/ju_weber_class_number_one/` に同じ大きさの PDF があることは検索の結果で見えましたが、そのフォルダは開いていません。
- **2026-12-24 以降の arXiv**：math.NT の一覧を WebFetch で取ろうとしましたが、返ってきたのは 2026-12-25 に取得された写しの一部（50 件）でした。12-24 から 2027-01-01 までに、8 個の次数にかかわるプレプリントが出ていないことは確かめられていません。
- **原典**：今回見たのは Miller の J. Number Theory の出版版（Dropbox の PDF の文字）と Grantham–Smith の arXiv 版（WebFetch の要約）だけです。Coates の論文は、これまでと同じく誰も見ていません。Friedman、Ichimura–Nakajima、van der Linden、Masley、Neukirch、Washington は記録によります。MathSciNet と zbMATH は見ていません。Hexagon と Liu のプレプリントは第 3 回の監査の確認によります。
- **[Mil14a] の「suppl. A」**：Miller 自身の文献表によるもので、MathSciNet の記録では確かめていません。
- **「Weber–Coates」という呼び名**：ウェブ検索 1 回で使用例が見つからなかっただけです。
- **注意 4.12 の仮定**（数値計算ライブラリが行列の積の各成分を積の和として計算すること）：仮定として本文に明記されています。53、59、$5^3$ の行列式の計算はこの仮定の上にあります。今回は調べていません。
- **日本語版**：対象の外です。B1 の箇所（173 行）だけ見ました。
- **公開リポジトリ**：手元の写し（3c5a21f）を見ました。GitHub の上の今の状態とリリース `data-2026-12` の中身は見ていません。
