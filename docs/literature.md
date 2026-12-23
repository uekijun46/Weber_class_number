# 文献照合（2026-11-22）

> 記号について：この文書は以前の記号で書かれている。$B_{p,n}$ は現在の $k_{p^n}$、$\mathbb{Q}(m)$ は現在の $k_m$、「層」「合成層」は「layer」「合成数次の layer」に当たる（README の冒頭を参照）。

到達できた文献の範囲での結果。「読んで確認」と「推論」を区別して書く。

## 合成層 $\mathbb{Q}(m)$ の類数 1

| $m$（導手） | 状況 | 根拠 |
|---|---|---|
| 6 (72) | 既知・無条件 | Masley 1978 Thm 4.5、van der Linden 1982 Thm 3、Miller 2014 Thm 1.1 から降下 |
| 12 (144) | 既知・無条件 | van der Linden Thm 3、Miller Thm 1.1 から降下 |
| 10 (200) | 既知・無条件 | Miller 2014 §7 / Table 1（$h^+_{200}\le1$）から降下。van der Linden は GRH 下 |
| 18 (216) | 既知・無条件 | Miller §7 / Table 1 から降下 |
| 24 (288) | 既知・無条件 | Miller Prop. 7.11 から降下 |
| 15 (225), 14 (392), 20 (400), 21 (441), 22 (968), 26 (1352), 28 (784), 36 (432) | GRH 下のみ | LMFDB に「(GRH)」付きの記載。Miller 2014 の範囲（$\varphi(f)\le116$）の外 |

降下：$\mathbb{Q}(\zeta_f)^+/\mathbb{Q}(m)$ に不分岐な部分拡大がないので、$h(\mathbb{Q}(\zeta_f)^+)=1$ なら $h(\mathbb{Q}(m))=1$。13 体すべてで計算により確認した。

## 類数が 1 でない既知の例

Gras（arXiv:2009.05278）の脚注と Fukuda のスライド（2018）による一覧。

- Horie 2001：$31\mid h(\mathbb{Q}(2\cdot31))$、$73\mid h(\mathbb{Q}(3\cdot73))$。
- Fukuda–Komatsu 2011：上の 2 例と $1546463\mid h(\mathbb{Q}(2\cdot1546463))$。
- Fukuda–Komatsu–Morisawa 2011：$18433\mid h(\mathbb{Q}(2^8\cdot18433))$、$114689\mid h(\mathbb{Q}(2^{10}\cdot114689))$、$487\mid h(\mathbb{Q}(3^4\cdot487))$、$238627\mid h(\mathbb{Q}(3^4\cdot238627))$、$2251\mid h(\mathbb{Q}(5^2\cdot2251))$。
- Aoki–Fukuda：$107\mid h(\mathbb{Q}(2\cdot53))$。$p\nmid m$ 型の唯一の既知例。

既知の最小次数は 62、次が 106、219。$m<62$ の例は見つかっていない。

## 背景

- Coates の問い：J. Coates, "The enigmatic Tate–Shafarevich group", Fifth ICCM, AMS/IP Stud. Adv. Math. 51 (2012), §3。$\mathbb{Q}(N)$ の類群が自明か、少なくとも極めて稀か。
- Fukuda–Komatsu, "Weber's class number problem in the cyclotomic $\mathbb{Z}_2$-extension of $\mathbb{Q}$, III", Int. J. Number Theory 7 (2011)：$\ell<10^9$ は $h(B_{2,n})$ を割らない（吉崎サーベイ arXiv:2211.15201 と Miller の引用で確認）。
- Buhler–Pomerance–Robertson, Fields Inst. Commun. 41 (2004)：有限個の $(p,n)$ を除き $h(\mathbb{Q}(\zeta_{p^{n+1}})^+)=h(\mathbb{Q}(\zeta_{p^n})^+)$ という発見的予想（Miller arXiv:1410.2921 の記述による）。

## 主な文献

- J. M. Masley, Compositio Math. 37 (1978) 297–319。
- F. J. van der Linden, Math. Comp. 39 (1982)。
- J. C. Miller, "Class numbers of real cyclotomic fields of composite conductor", LMS J. Comput. Math. 17 (2014) 404–417, doi:10.1112/S1461157014000382。
- J. C. Miller, "Class numbers in cyclotomic $\mathbb{Z}_p$-extensions", arXiv:1410.2921。
- K. Horie, "A note on the $\mathbb{Z}_p\times\mathbb{Z}_q$-extension over $\mathbb{Q}$", Proc. Japan Acad. 77A (2001) 84–86, doi:10.3792/pjaa.77.84。
- G. Gras, "Weber's class number problem and p-rationality in the cyclotomic $\hat{\mathbb{Z}}$-extension of $\mathbb{Q}$", arXiv:2009.05278。
- M. Aoki, T. Fukuda, LNCS 4076 (ANTS VII, 2006) 56–71, doi:10.1007/11792086_5。
- T. Fukuda, Bordeaux seminar slides (2018), https://lfant.math.u-bordeaux.fr/seminar/slides/2018-03-06T10:00--Takashi_Fukuda.pdf

## 未確認

- Horie 2001、Coates 2012、Buhler–Pomerance–Robertson、Fukuda–Komatsu III の原論文は読めていない（bot チェックなど）。
- Masley の導手 72 と van der Linden の範囲（$\varphi(f)\le72$）は、スキャンが不鮮明なため一部推論。
- LMFDB で「(GRH)」の印がないことを無条件と解釈している（$m=6,10,12$）。
- Horie、Morisawa の $\mathbb{Z}_p\times\mathbb{Z}_q$ 塔の論文は未読。8 体について無条件証明が他にないとは言い切れない。

## 追記（2026-11-24）：$k_{7^2}$ のノートのための確認

VPN なしで到達できる範囲（arXiv、ar5iv、出版社の公開ページ、J-STAGE、numdam）での確認。記号は現在のもの（$k_{p^n}$）。

### 既知の結果の出典（Miller, arXiv:1410.2921 の Table 1、Theorem 1.8、Table 2 による）

| 体 | 仮定 | 出典 |
|---|---|---|
| $k_{2^3}$ | なし | Cohn (1960) |
| $k_{2^4}$、$k_{3^2}$、$k_5$、$k_7$ | なし | Bauer (1969) |
| $k_{2^5}$ | なし | van der Linden (1982) |
| $k_{3^3}$ | なし | Miller の表では Masley (1978)。ただし下の 2026-11-24 夜の追記を参照 |
| $k_{2^6}$ | なし | Miller（Acta Arith. 2014） |
| $k_{5^2}$、$k_{11}$ | なし | Miller（LMS J. Comput. Math. 2014） |
| $k_{13}$、$k_{17}$、$k_{19}$ | なし | Miller（J. Number Theory 2015, Theorem 1.8） |
| $k_{2^7}$ | GRH | Miller |
| $k_{3^4}$ | GRH | van der Linden (1982) |
| $k_{23}$ | GRH | Coates–Liang–Mihăilescu (2012) |
| $k_{29}$、$k_{31}$ | GRH | Miller（J. Number Theory 2015, Table 2） |

- $k_{2^3}$ については、Weber が示したとする文献（Morisawa–Okazaki の序文、吉崎サーベイ）もある。
- $k_{23}$ の無条件証明を主張する GitHub リポジトリがある（`johnchakkour/b23-class-number`、上界 $h<37.717103$、未査読）。

### $k_{7^2}$ の先行結果

- 見つからなかった。Miller の表にあるのは $k_7$ だけ。
- ある論文の引用文に「$(p,n)=(7,2)$ で $\mathbb{Q}(\zeta_{p^n})^+$ の類数が 1」とあるが、これは導手 $7^2=49$ の実円分体のことで、含まれるのは $k_7$。$k_{7^2}$ の導手は $7^3=343$。
- Horie–Horie、Fukuda–Komatsu、Morisawa–Okazaki の結果は、素数 $\ell$ を固定したときの「$\ell$ が $h(k_{p^n})$ を割らない」型で、類数そのものの決定ではない。
- 検索した範囲で、2015 年以降に $k_{p^n}$ の類数 1 を新たに証明した査読論文は見つからなかった。

### GRH を仮定した $k_{37}$、$k_{41}$、$k_{43}$、$k_{47}$

- 検索した範囲では、結果は見つからなかった。Miller の GRH 下の結果は $k_{29}$、$k_{31}$ まで。

### 書誌情報

確認できたもの：
- Miller, Acta Arith. 164 (2014), 381–397（出版社のページ。AMS の引用では 381–398）。
- Miller, Math. Comp. 84 (2015), 2459–2469。
- Miller, LMS J. Comput. Math. 17 (2014), Special issue A, 404–417。
- Bauer, J. Number Theory 1 (1969), 161–162。
- Cohn, Numer. Math. 2 (1960), 347–362。
- van der Linden, Math. Comp. 39 (1982), 693–707。
- Fukuda–Komatsu III, Int. J. Number Theory 7 (2011), 1627–1635。
- Horie–Horie, Tohoku Math. J. 61 (2009), 551–570。Morisawa–Okazaki, Tohoku Math. J. 65 (2013), 253–272。

確認できなかったもの：
- Miller, J. Number Theory 150 (2015) のページ番号（出版社のページに到達できず）。
- Johansson の ICMS 2018 の論文のページ番号（arXiv:1802.07942 は確認）。

### まだ確認できていないこと

- MathSciNet と zbMATH での被引用文献の確認（VPN が必要）。
- Hakkarainen の表の原本の目視。
- Masley、Bauer、Cohn の原論文の本文。

## 追記（2026-11-24 夕方）：MathSciNet での確認

VPN 経由で MathSciNet を使った確認。記号は現在のもの。

- **重要な言い換え**：$k_{3^4}=\mathbb{Q}(\zeta_{243})^+$ である（$(\mathbb{Z}/243)^\times/\{\pm1\}$ が位数 81 の巡回群なので）。したがって $h(k_{3^4})=1$ は「導手 243 の実円分体の類数が 1」と同じ主張。同様に $k_{3^n}=\mathbb{Q}(\zeta_{3^{n+1}})^+$。一方 $k_{7^2}$ は $\mathbb{Q}(\zeta_{343})^+$（147 次）の真部分体。
- Miller, J. Number Theory 150 (2015), 47–73（MR3304606）。ページ番号を確認。レビューにある既知の結果の一覧は、上の表と一致。$k_{3^4}$（$\mathbb{B}_{3,4}$）は「GRH 下で van der Linden」とされている。
- 被引用文献の確認：
  - MR3304606（Miller, JNT 2015）を引用する 5 件
  - MR3244941（Miller, Acta Arith. 2014）を引用する 21 件
  - MR3240817（Miller, LMS JCM 2014）または MR3356035（Miller, Math. Comp. 2015）を引用する 25 件
  - MR0669662（van der Linden 1982）を引用する 2015 年以降の 15 件
  
  題名と、関係しそうなもののレビューを見た範囲で、$k_{7^2}$ または $k_{3^4}$（導手 343、243）の類数 1 を無条件で証明したものは見つからなかった。
- キーワード検索（"class number" cyclotomic 243、同 343、"Z_3-extension"）でも該当なし。
- 関連する文献（文章化のときに引用の候補）：
  - Fukuda–Komatsu–Morisawa, "Weber's class number one problem", Iwasawa theory 2012, 221–226, Contrib. Math. Comput. Sci. 7, Springer, 2014（MR3586814）：すべての $n$ で、$10^9$ 未満の素数は $h(k_{3^n})$ を割らない（Miller のレビューによる）。
  - Kogoshi–Morisawa, Exp. Math. 29 (2020), 470–474：$k_{29}$、$k_{31}$ の類数について。
  - Bernstein, "Fast norm computation in smooth-degree Abelian number fields", Res. Number Theory 9 (2023), Paper No. 82：次数が滑らかなアーベル体でのノルムの高速計算。
  - Gras, J. Number Theory 228 (2021), 219–252（arXiv:2009.05278 の出版版。題名は "Tate–Shafarevich groups in the cyclotomic $\hat{\mathbb{Z}}$-extension and Weber's class number problem"）。
- 確認できなかったもの：Johansson の ICMS 2018 の論文は MathSciNet の検索に出ず、ページ番号は未確認のまま。Hakkarainen の表の原本の目視も未実施。

## 追記（2026-11-24 夜）：$k_{3^3}$ の典拠

- 監査（`docs/audit_relations.md` §1.3）の指摘。Miller の Table 1 は $h(k_{3^3})=1$（導手 81）の典拠を Masley (1978) としているが、不正確。
- MathSciNet のレビュー（MR0511747）で確認：Masley が $h=1$ を示したのは、素数冪導手 **70 未満**の実巡回体。100 まで延ばせることは予想として書かれている。
- van der Linden (1982) のレビュー（MR0669662）：Masley の結果と方法を延ばして、導手 200 以下のほとんどの実アーベル体と、導手 256、243 の場合を扱う。一部は GRH を仮定。導手 81 が無条件の側に入っているかは、本文を読めていないので未確認（AMS のページは自動閲覧の確認画面で止まる）。
- 対処：文献に頼らない証明を用意した。`python3 relations/subfields.py 3 4` は、素数を使わない Miller の補題で $h(k_3)<1.3455$、$h(k_{3^2})<1.3314$、$h(k_{3^3})<5.9601$ を出す。階数定理の閾値は 4、19、109 で、岩澤の定理と合わせて 3 個とも類数 1。$k_7$ も同じ方法で $h<4.8022<8$（`subfields.py 7 2`）。

## 追記（2026-11-24 夜、その 2）：原論文の PDF で確認したこと

利用者から van der Linden (1982) と Miller (J. Number Theory 2015) の PDF を受け取り、本文を読んだ。

**van der Linden, Math. Comp. 39 (1982), 693–707**
- Theorem 1（無条件）：導手 $q$ が素数冪で $\varphi(q)\le66$ なら $h(K)=1$。
  - $k_{3^3}$（導手 81、$\varphi=54$）はこれに入る。**$h(k_{3^3})=1$ の正しい典拠は van der Linden の Theorem 1。**
  - $k_3$、$k_{3^2}$、$k_7$（導手 49、$\varphi=42$）、$k_{2^5}$（導手 128、$\varphi=64$）も入る。
- Theorem 2（GRH を仮定）：$\varphi(q)\le162$ で、導手 163 の場合（$h=4$）以外は $h(K)=1$。$k_{3^4}$（導手 243、$\varphi=162$）はここ。GRH を仮定しない場合については「主張した値で割り切れ、商に現れる素数冪に下界がある」とだけ書かれている。
- Theorem 8（Rank）：巡回拡大 $L/K$（次数 $n$）と $p\nmid n$ に対し、$\#\mathrm{Cl}_p^*(L/K)$ は $p^f$ の冪（$f$ は $p \bmod n$ の位数）。証明つき。「Masley の (2.15) をより精密にしたもの」とある。Theorem 6 と合わせると、こちらで使っている一般形の階数定理になる。**階数定理の引用先として、Masley の Cor. 2.15 よりこちらが適切。**
- Corollary 12（Pushing Down）：分岐する素点が高々 1 個の $p$ 拡大 $L/K$ で、$p\mid h(L)$ なら $p\mid h(K)$。岩澤の定理と同じ内容。

**Miller, J. Number Theory 150 (2015), 47–73**
- 出版版の番号は arXiv 版と違う。上界の補題は **Lemma 1**（arXiv 版では Lemma 2.2）、$k_{13}$、$k_{17}$、$k_{19}$ の定理は **Theorem 7**（arXiv 版では Theorem 1.8）。補題の出典は Acta Arith. の論文とされている。
- Lemma 1 の文面を確認。$S$ は「完全分解して単項素イデアルになる素数の集合の部分集合」で、こちらの使い方と合う。
- Rank Theorem は素数次の形でしか述べられていない（Masley の Cor. 2.15 を引用）。
- Table 1 は $\mathbb{B}_{3,3}$ の典拠を Masley (1978) としているが、同じ論文の Section 6 の本文には「van der Linden が $\mathbb{B}_{3,3}$ の類数 1 と、GRH 下で $\mathbb{B}_{3,4}$ の類数 1 を示した」とある。表の側の誤記と考えられる。
- Table 1 は $\mathbb{B}_{3,4}$ を「1 (under GRH)、van der Linden (1982)」としている。2015 年の時点で $k_{3^4}$ の無条件の結果は知られていない。
- Theorem 5（Fukuda–Komatsu–Morisawa）：すべての $n$ で、$10^9$ 未満の素数は $h(k_{3^n})$ を割らない。こちらの $k_{3^4}$ の証明はこの結果を使っていない（閾値 163 だけを使う）。
- Hakkarainen (Math. Comp. 78 (2009), 555–573) は、導手 2000 未満のアーベル体の類数の「約数」を計算したもの、と説明されている（$k_{37}$、$k_{41}$、$k_{43}$ で 10,000 未満の奇素数が類数を割らない）。類数そのものを決める表ではない。
- 文献表では Acta Arith. の論文のページが 381–398。MathSciNet も 381–398。以前に出版社のページとして 381–397 と記録したものと食い違う。ノートでは 381–398 に合わせた。

**ノート `paper/k49.tex` の修正**：引用の番号を出版版に合わせた（Lemma 1、Theorem 7）。階数定理の引用を van der Linden の Theorems 6, 8 に変更。$h(k_7)=1$ に van der Linden の Theorem 1 を追加。本文で確認していない Math. Comp. 2015 の論文（Lemma 3.1）への引用を削除。

## 追記（2026-11-24 夜、その 3）：Miller, Acta Arith. の PDF で確認したこと

- 書誌：Acta Arith. 164 (2014), no. 4, **381–398**（PDF は 18 ページ。最後のページ 398 は文献表と著者の住所）。EuDML の「381–397」は誤り。
- 無条件の上界は **Lemma 5.1**。文面は J. Number Theory の Lemma 1 と同じで、$S$ は「完全分解して単項素イデアルになる素数の集合の部分集合」。GRH 下の版は Lemma 5.2（$F$ は Gauss 関数、上界に因子 $e^{(c/4)^2}$）。
- (4.1)：$h=\dfrac{4\mathcal{H}(F)/n}{C-\mathcal{G}(F)-\log\mathrm{rd}(K)+\frac1{hn}\sum_\rho\Phi(\rho)+\frac2{hn}\sum_{\mathfrak{P}}\sum_m\frac{\log N\mathfrak{P}}{N\mathfrak{P}^{m/2}}F(m\log N\mathfrak{P})}$。和は Hilbert 類体のすべての素イデアルにわたる。
- $F=f/\cosh(x/2)$ で $f$ が非負かつ Fourier 変換が非負なら、$\Phi$ は臨界帯全体で非負（Odlyzko の概説を引用）。
- Section 6（導手 256、$c=210$）：完全分解素数の和 $>0.7023$ に、完全分岐する 2 の項 $>0.0331$ を足して $B>0.0021$、$h<5539$。最後は Fukuda–Komatsu の結果（小さい素数の非可除性）で $h=1$。
- 「van der Linden は導手 128 で 2 の上の分岐する素イデアルの寄与を使った」と Section 5 にある。
- ノートの修正：補題の引用を Lemma 5.1 に、ページを 381–398 に。分岐する素数の項についての注意を追加。

## 追記（2026-11-24 夜、その 4）：Johansson の 2 論文を原典で確認

利用者から受け取った PDF による。
- F. Johansson, Numerical integration in arbitrary-precision ball arithmetic, in: Mathematical Software – ICMS 2018 (J. H. Davenport et al., eds.), Lecture Notes in Comput. Sci. 10931, Springer, Cham, 2018, **pp. 255–263**（章の脚注と目次で確認。次の章は 264 ページから）。積分の方法は Petras のアルゴリズム（適応的な二分と Gauss–Legendre 求積）で、誤差の上界は厳密。
- F. Johansson, Arb: efficient arbitrary-precision midpoint-radius interval arithmetic, IEEE Trans. Comput. 66 (2017), no. 8, **1281–1292**（12 ページ、DOI 10.1109/TC.2017.2690633）。
- これで、ノート 2 本の文献表に未確認の印（CHECK）は残っていない。

## 追記（2026-11-25 夜）：GRH を仮定する $k_{37}$、$k_{41}$、$k_{43}$ についての MathSciNet での確認

VPN 経由。対象は「GRH 下で $h(k_{37})=h(k_{41})=h(k_{43})=1$」と、その方法（`docs/grh.md` の §6）。

- 検索 `any:(Weber "class number" cyclotomic)`、2014〜2026 年：20 件。題名を見た範囲で、次数 37、41、43 の layer の類数を扱うものはない。
- 検索 `any:("class number" ("Z_p-extension" …) (GRH OR "Riemann hypothesis"))`、2014〜2026 年：1 件（Miller, J. Number Theory 2015）。
- 検索 `any:("class number" cyclotomic ("37,1" OR "41,1" OR "43,1" OR "Z_{37}" OR "Z_{41}" OR "Z_{43}"))`：0 件。
- 被引用文献：MR3304606（Miller, JNT 2015）を引用する 5 件、MR3244941（Miller, Acta Arith. 2014）を引用する 21 件（2026 年の 3 件を含む）。題名を見た範囲で該当なし。
- Miller, JNT 2015 のレビュー（MR3304606）による GRH 下の既知の結果：$k_{2^7}$（Miller）、$k_{3^4}$、$k_{13}$（van der Linden）、$k_{17}$、$k_{19}$、$k_{23}$（Coates の ICCM 2010 の報告、MR2908059 を典拠としている）、$k_{29}$、$k_{31}$（Miller のこの論文）。$k_{37}$ 以上はない。
- **この範囲では、GRH 下の $h(k_{37})=h(k_{41})=h(k_{43})=1$ は見つからなかった。** レビューと題名による確認で、本文の全文検索ではない。arXiv の未出版の原稿は別に確認が要る。

**方法の位置づけ（新規性を主張しすぎないための記録）。**

- 「関係式の行列の行列式は類群の位数の倍数である」は、類群計算の標準的な事実。Hafner–McCurley, "A rigorous subexponential algorithm for computation of class groups", J. Amer. Math. Soc. 2 (1989), no. 4, 837–850（MR1002631）のレビューに、関係式の疎な行列の行列式 $h$ を小さい素数を法として計算して中国剰余定理で復元し、それが類群の位数の倍数である、とある。
- 一般の数体への拡張は Buchmann, "A subexponential algorithm for the determination of class groups and regulators of algebraic number fields", Séminaire de Théorie des Nombres, Paris 1988–1989, 27–41, Progr. Math. 91, Birkhäuser Boston, 1990（MR1104698）。レビューによると、新しい要素は単数群の扱いで、関係式の格子に単数の対数の格子を加えて類群と単数基準を同時に求める。GRH と滑らかさの仮定の下で準指数時間。
- こちらの議論はこの標準的な事実の特別な場合である：倍数が 1 になれば、単数も単数基準も要らない。違いは 3 点。(1) 類群が因子基底で生成されることを Bach の上界ではなく Miller の補題（GRH）に任せる。(2) Galois 群の作用を使って行列を $\mathbb{Z}[\zeta_p]$ 上の小さい行列にする。(3) PARI を使わず、整数の厳密な計算だけの検証器で確かめる。
- Bach, "Explicit bounds for primality testing and related problems", Math. Comp. 55 (1990), no. 191, 355–380（MR1023756）：GRH 下の明示的な上界（レビューで書誌を確認。類群の生成元の上界 $12(\log|d|)^2$ はこの論文によるとされるが、本文では未確認）。$k_{37}$ では $12(\log|d|)^2\approx8.1\cdot10^5$ で、それ未満の完全分解素数をすべて $T$ に入れる必要がある。今の $T$ は $10^6$ 未満の 2,135 個のうち 2,049 個なので、Bach の上界ではなく Miller の補題を使っている。
- 関連：Biasse–Espitau–Fouque–Gélin–Kirchner, "Computing generator in cyclotomic integer rings", EUROCRYPT 2017, Part I, 60–88, LNCS 10210（MR3652099）。円分整数環での単項イデアルの生成元の計算。Miller の Acta Arith. の論文を引用している。

## 追記（2026-11-26）：arXiv などの検索（GRH 下の $k_{37}$、$k_{41}$、$k_{43}$）

- Web 検索（3 通りの語句、arXiv を含む）で、次数 37、41、43 の第 1 layer の類数を GRH 下で決めた原稿は見つからなかった。確認できたのは検索結果の範囲で、arXiv の全件を調べたわけではない。
- Miller (2015, arXiv:1410.2921) の Table 1 では、GRH 下の $k_{17}$、$k_{19}$、$k_{23}$ は Coates–Liang–Mihăilescu (2012) に帰されている。
- **arXiv:2604.15858（Ming-Xing Luo「Module Lattice Security (Part I): Unconditional Verification of Weber's Conjecture for $k\le12$」、2026-04-17 投稿、cs.CR と quant-ph）：確認した（2026-11-26）。結論：この主張には頼れない。ノートの序文の「知られている場合」の一覧は変えない。**
  - 読み方：最初は arXiv の PDF を取得する道具を通して抜き書きを読んだ。その後、利用者が用意した PDF（v2、2026-05-07 付、24 ページ）の本文を直接読み、下の各点を該当箇所で確かめた（Table 1、Lemma 3.1、Theorem 3.1、Lemma 3.3 とその証明、Lemma 3.4、Theorem 3.2、Definition 3.2、Proposition 3.2、Example 3.1、Theorem 3.3、Algorithm 1、Proposition 3.3）。全 24 ページを通読したわけではない。
  - 主張：導手 $2^k$ の実円分体の類数 $h_k^+$ は $k=9,\dots,12$ で 1（Theorem 3.3）。出発点は Miller の $h_8^+=1$。
  - 議論の骨組み：奇素数 $\ell\mid h_k^+$ なら、位数最大の偶指標 $\chi$ の固有空間が零でない。$\psi=\chi^{-1}\omega_\ell$（$\omega_\ell$ は $\ell$ を法とする Teichmüller 指標）について $\ell\mid\mathrm{Nm}(B_{1,\psi})$（Theorem 3.2、Herbrand–Ribet として引用）。Lemma 3.3 (iii) で、これを $\ell\mid\mathrm{Nm}(B_{1,\chi^{-1}})$ と同値とする。そこで $10^9$ より大きく $\ell\equiv\pm1 \bmod 2^{k-1}$ で、ある「Bernoulli 数のノルム」を割る素数の有限集合 $S_k$ を作り、1 個ずつ調べる。
  - 問題 1（決定的）：$\psi=\chi^{-1}\omega_\ell$ は $\ell$ に依存する（導手 $2^k\ell$）。したがって「有界な 1 個の整数の素因数は有限個」という $S_k$ の有限性の議論は成り立たない。これを避けるための Lemma 3.3 (iii) は、証明がなく（「Stickelberger 元と岩澤理論を使う標準的な結果」とあるだけ）、しかも書かれているままでは意味をなさない：$\chi$ は偶指標なので $B_{1,\chi^{-1}}=0$ である。
  - 問題 2：実際に素因数分解している数は、$h_k^+$ ではなく相対類数（マイナス部分）の因子である。本文の例は $k=7$ で $|N|=692092928=2^{15}\cdot21121$。$21121=359057/17=h^-(\mathbb{Q}(\zeta_{128}))/h^-(\mathbb{Q}(\zeta_{64}))$ である（$17\cdot21121=359057$ はこちらで計算。$h^-$ の値 17、359057 は記憶による既知の値で、原典では未確認）。つまり導手 $2^k$ の奇指標の $B_1$ のノルムを見ている。「$\ell\mid h_k^+$ なら $\ell$ は $\mathbb{Q}(\zeta_{2^k})$ の相対類数を割る」という定理は、$\ell\ne2$ では知られていない（鏡映定理が結ぶのは $\mathbb{Q}(\zeta_{2^k\ell})$ の中の成分）。
  - 問題 3：文献の記述が合わない。Table 1 は $k=9,\dots,12$ を「Fukuda–Komatsu、条件つき」としているが、Fukuda–Komatsu の結果は「$10^9$ 未満の素数は $h_n$ を割らない」（無条件、すべての $n$）で、類数 1 の証明ではない。GRH 下で知られているのは Miller の導手 512（$k=9$）まで（MathSciNet の MR3304606 のレビュー）。$k=10,11,12$ は GRH 下でも知られていない。
  - 問題 1 の補足（PDF で確認）：Lemma 3.3 の証明の最後は「ノルムの $\ell$ 進付値が等しい。完全な証明は Stickelberger 元と岩澤理論を使うが、Weber 予想の文脈では標準的な結果（Fukuda–Komatsu）」とあるだけ。直後に「$\chi^{-1}$ は導手 $2^k$、位数 $2^{k-2}$ なので Lemma 3.4 の評価が使える」とあるが、Lemma 3.4 は奇指標についての補題で、$\chi^{-1}$ は偶指標である。Theorem 3.2 の証明は、Herbrand の定理が $\mathbb{Q}(\zeta_\ell)$ についてのものだと自分で述べたうえで、「高い円分体の場合を使った」と書くだけである。
  - 問題 4：Theorem 3.1 (ii)「奇素数 $\ell\mid h_k^+$ なら $\ell\equiv\pm1 \bmod 2^{k-1}$」は、証明が引用（Fukuda–Komatsu の §3）に任されている。この形の定理があるかは未確認。私の記憶にある既知の結果は、小さい法（16 や 64）についてのもので、$2^{k-1}$（$k=12$ で 2048）ではない。
  - 問題 3 の補足：序文は「Miller は $K_8^+$ の単数群全体を計算し Sinnott の指数公式で証明した」「Fukuda–Komatsu は GRH の下で Bach の上界により $k\le12$ まで確かめ、Schoof が独立に確かめた」と書く。前者は Miller の論文（原論文で確認済み。判別式の評価と単項素イデアルによる）の内容と合わない。後者に当たる結果は、確認した文献の範囲にはない。
  - そのほか：計算のコードも出力も示されていない。$k=12$ では 726 桁の数の素因数分解が要るとされ、本文が挙げる素因数分解の能力（約 250 桁）を超える。証明の文が途中で切れている箇所がある。
  - 外部の評価：同じ著者の連作（Part IV まで）を取り上げた解説記事（postquantum.com、2026-05-25）は、Part I には具体的な批判も確認も載せていない。査読は受けていない。数論の側からの確認は見つからなかった。

## 追記（2026-11-26 夜）：全 layer での $\ell$ 非可除性の文献

「すべての $n$ で $\ell\nmid h(k_{p^n})$」型の結果。$f$ は $\ell$ の $\bmod p$ での位数、$s$ は $p^s\,\|\,\ell^f-1$。

| | $p=2$ | $p=3$ | $p\ge5$ |
|---|---|---|---|
| 合同条件 | $\ell\not\equiv\pm1 \pmod{64}$（Morisawa–Okazaki 2016, Cor. B） | $\ell\not\equiv\pm1 \pmod{27}$（Morisawa） | $3\le p\le23$ で $\ell$ が $\bmod p^2$ の原始根（Horie–Horie）。$p=5$ では $\ell \bmod 25\in\{2,3,4,8,9,12,13,14,17,19,22,23\}$（Horie–Horie 2009） |
| 大きい $\ell$ | $\ell>G(p,s,f)$（Morisawa–Okazaki 2016, Thm. A） | 同左 | 同左 |
| 小さい $\ell$ | $\ell<10^9$（Fukuda–Komatsu III） | $\ell<4\cdot10^5$（Morisawa）、$\ell<10^9$（Fukuda–Komatsu–Morisawa、Miller の引用による） | $\ell=2$ かつ $p\le509$（Ichimura–Nakajima, J. Math. Soc. Japan 64 (2012), 317–342）、$3\le\ell\le13$ かつ $p\le101$（Horie–Horie, J. Math. Soc. Japan 64 (2012), 1071–1089） |

- 確認の手段：Morisawa–Okazaki 2013（Tohoku Math. J. 65, pp. 254–255）と 2016（J. Théor. Nombres Bordeaux 28, p. 813 の Theorem A の式）は PDF を画面で読んだ。Remark 1.7（小さい $\ell$ の 2 個の結果）は本文の抽出による。
- $p=5$ の Theorem A の定数（式から計算）：$G(5,1,1)\approx375.26$、$G(5,1,2)\approx19.37$、$G(5,1,4)\approx4.40$、$G(5,2,4)\approx13980.2$、$G(5,2,2)\approx1.95\cdot10^8$、$G(5,2,1)\approx3.8\cdot10^{16}$。$p=7$：$G(7,1,1)\approx1.42\cdot10^5$、$G(7,1,2)\approx376$、$G(7,1,3)\approx52$。
- MathSciNet（2026-11-26）：Morisawa–Okazaki 2013（MR3079288）、2016（MR3610699）、Fukuda–Komatsu III（MR2835816）、Fukuda–Komatsu–Morisawa 2014（MR3586814）、Horie–Horie 2009（MR2598249）のいずれかを引用する 23 件の題名を見た。$p\ge5$ の小さい $\ell$ を扱う新しい結果は題名からは見つからなかった。Morisawa, J. Ramanujan Math. Soc. 39 (2024)（MR4804482）は相対単数の filtration で、非可除性の主張ではない。MR3586814 にはレビューがない。
- 読めていないもの：Horie–Horie, J. Math. Soc. Japan 64 (2012), 1071–1089（MR2998917）の本文（Project Euclid は CAPTCHA、J-STAGE は購読者限定）。レビューによれば、$\ell$ を固定して $p$ を動かし、Leopoldt の鏡映定理と類数公式の代数的な考察を使う。`lindiv/` の方法と重なる可能性が高い。
- なぜ $p\ge5$ が難しいか：$p=2,3$ では $k_{p^n}$ は実円分体で $\Delta=\{\pm1\}$。$p\ge5$ では $\Delta=\mu_{p-1}$ の元の $p$ 進展開の桁が入る（Washington の定理の証明で使われる部分）。$p=5$ では $\mathbb{Z}[\sqrt{-1}]$ の正方格子の問題になり、明示的に扱える（`lindiv/README.md`）。
- 追記（同日、深夜）：Morisawa–Okazaki 2016 の Theorem A の式を、PDF の p. 813 を 200 % に拡大して読み直した。$p=5$ は $2\sqrt\pi/\bigl(5^{3/8}\log((5^{31/125}+\sqrt{5^{62/125}+4})/2)\bigr)$、$7\le p\le19$ は $\sqrt\pi(p-1)\sqrt{p+1}/\bigl(2\sqrt6\,p^{(p-2)/2(p-1)}\log((p^{(p+1)/p^2}+\sqrt{p^{2(p+1)/p^2}+4})/2)\bigr)$ を $c$ 乗して $\frac{c+2}{2}!$ を掛け、全体を $1/f$ 乗する。$G(5,2,2)=195446486.13\ldots$、$G(7,1,1)\approx141702$、$G(7,2,6)\approx8.09\cdot10^7$。

## 追記（2026-11-30）：Horie–Horie の 2 論文と Morisawa–Okazaki (2016) の本文

読んだもの：Horie–Horie, Tohoku Math. J. 61 (2009), 551–570（J-STAGE の PDF、全ページ）、Horie–Horie, J. Math. Soc. Japan 64 (2012), 1071–1089（利用者の PDF、全ページ）、Morisawa–Okazaki, J. Théor. Nombres Bordeaux 28 (2016), 811–828（利用者の PDF、全文の文字情報）。上の 2026-11-26 の追記のうち「読めていないもの」は解消した。詳しい対応は `lindiv/README.md` の §8.1。

- **Horie–Horie (2009).** $\nu$ は `lindiv/` の $s$ と同じ。
  - Lemma 3：$\ell\mid h_n/h_{n-1}$ かつ $n\ge2\nu-1$ なら $p^{n+1-\nu}\le M$（$p$ 奇素数の場合）。Theorem 1 の証明で $M<((p-1)|S^*|\ell/2)^{\varphi(p-1)}$、$|S^*|\le p^\nu$。これは `lindiv/` の定理 1、定理 3 と同じ型の閾値で、$p=7$ では `lindiv/` のものより約 40 倍よい。
  - Lemma 1：$n\ge\nu$ かつ $\ell\mid h_n/h_{n-1}$ なら $\ell<\Theta\cdot(\tfrac{p-1}{2}\log(\tfrac{p^{n+1}}{\pi}\sin\tfrac{\pi}{p}+\cos\tfrac{\pi}{p}))^{[F:\mathbb{Q}]}$。Theorem 1 は両方を合わせて、類ごとに有限個の $(n,\ell)$ に帰着する。
  - Theorem 2（$p=5$）：$\ell \bmod 25\in\{2,3,4,8,9,12,13,14,17,19,22,23\}$ なら $k_{5^\infty}$ の $\ell$ 類群は自明。原始根の 8 個は Horie (2005) で既知、新しいのは $4,9,14,19$（$(s,f)=(1,2)$）。有限個の $(n,\ell)$（$n\le14$、$\ell\le26959$）を Mathematica で確かめている。
  - Theorem 3（$p=7$）：$\ell \bmod 49$ が位数 42 または 21 の 24 個の類なら自明。位数 42 の 12 個は Horie (2005)、新しいのは位数 21 の $2,4,9,11,16,23,25,32,37,39,44,46$（$(s,f)=(1,3)$、$n\le13$、$\ell\le44543$ を確認）。
  - Proposition 1〜3（$p=3$ の $\ell\equiv8,17 \pmod{27}$、$p=2$ の $\ell\equiv9,7 \pmod{16}$）は「$\ell\nmid h_{n_0}$ または $\ell$ が大きい」という条件つき。序文に、Fukuda–Komatsu の方法で改良できるかもしれない、とある。
- **Horie–Horie (2012).** $\ell$ を固定して $p$ を動かす。Lemma 2 が Leopoldt の鏡映定理、Lemma 1 が相対類数の類数公式。Theorem 1（$n\ge2\nu-1$）と Theorem 3（任意の $n$）は「ある指数和が $\ell$ と素なら $\ell\nmid h_n/h_{n-1}$」という判定法で、閾値は 2009 年の Lemma 3 を引く。計算：$\ell=3$ で $p\le173$、$\ell=5$ で $p\le137$、$\ell=7$ で $p\le131$、$\ell=11$ で $p\le109$、$\ell=13$ で $p\le101$。$(\ell,p)=(7,3)$、$(11,5)$ では $n=1$ で判定法が使えず、既知の $h_1=1$ を使う（Remarks 3, 4）。
- **Morisawa–Okazaki (2016).** Theorem A の式は、文字情報でも 2026-11-26 に画面で読んだものと同じ。§4.3 の導出：$\ell\le\bigl(K^d\,\frac{d+2}{2}!\bigr)^{1/f}$、$K=\sqrt\pi(p-1)\sqrt{p+1}/\bigl(2\sqrt6\,p^{(p-2)/2(p-1)}\log((p^{e}+\sqrt{p^{2e}+4})/2)\bigr)$、$e=(p^n-1)/(p^n(p-1))$。$p=5$ は $n\ge3$（$h_1=h_2=1$ を使う）で $e=31/125$、$7\le p\le19$ は $n\ge2$ で $e=(p+1)/p^2$。Remark 1.7：小さい素数は扱わない、として Ichimura–Nakajima と Horie–Horie (2012) を挙げる。Theorem 1.2 (3) は「$3\le p\le23$ で $\ell$ が $\bmod p^2$ の原始根」だけを挙げ、Horie–Horie (2009) の Theorem 2、3 の残りの類には触れていない。
- **$p=5$、$p=7$ の現状（文献の範囲）。** どの $n$ でも $\ell\nmid h(k_{p^n})$ と分かっているのは、$s=1$ で $f\in\{p-1,(p-1)/2\}$ の類（密度は $p=5$ で 60 %、$p=7$ で $4/7$）、$\ell>G(p,s,f)$、$\ell\le13$。`lindiv/` が加えるのは、$10^6$ 未満の全部、$p=5$ の $(s,f)=(1,1),(2,4),(2,2)$、$p=7$ の $(1,1),(1,2),(2,6)$ の類。
- Web 検索（2026-11-30）：$p\ge5$ の小さい $\ell$ を扱う結果は見つからなかった。Aoki の学位論文（早稲田、2020）の序文は、小さい $\ell$ の結果として $p=2$（Fukuda–Komatsu、$\ell<10^9$）と $p=3$（Morisawa、$\ell<10^9$）だけを挙げている（検索結果の抜粋による）。
- 読めていないもの：Horie, Proc. Japan Acad. Ser. A 81 (2005), 40–43。Fukuda–Komatsu の原論文、Fukuda–Komatsu–Morisawa (2014)。
- 追記（同日、VPN 経由）：Fukuda–Komatsu III（Int. J. Number Theory 7 (2011)、PDF の本文）と Fukuda–Komatsu–Morisawa (2014)（Springer の HTML 版）を読んだ。どちらも小さい $\ell$ の結果は $p=2$（III）、$p=2,3$（2014、$\ell<10^9$）だけ。閾値は $m(2,\ell)=2s+\lfloor\frac12\log_2(\ell-1)\rfloor-2$、$m(3,\ell)=2s+\lfloor\frac12\log_3(\ell-1)+\frac12\rfloor-1$ で、証明は鏡映定理と Sinnott–Washington の方法。`lindiv/` の組み立て（鏡映定理による閾値＋閾値までの計算）と同じ型であることを本文で確認した。$p=2,3$ では $\Delta=\{\pm1\}$ なので閾値は $\frac12\log_p\ell$ の程度で、$p=5,7$ の $2\log_p\ell$ より小さい。Yoshizaki, Weber's class number problem and its variants（Springer PROMS 456, 2025）は購読外で本文は読めず、文献表だけ見た：$p\ge5$ の小さい $\ell$ を扱う論文は挙がっていない。Horie (2005) は Project Euclid の bot 確認で読めなかった。
- 追記（同日）：Horie, Proc. Japan Acad. Ser. A 81 (2005), 40–43 を利用者の PDF で読んだ。Proposition 1（$p=5$、$\ell$ が $\bmod 25$ の原始根）、Proposition 2（$p=7$、$\bmod 49$ の原始根）は引用のとおり。Lemma 2：$\ell$ が $\bmod p^{\min(2,n)}$ の原始根で、$p^n>M$ または $\ell\ge\log\|\eta\|/\log2$ なら $\ell\nmid h_n/h_{n-1}$。$M=8\ell^2-8\ell+4$（$p=5$）、$16\ell^2-8\ell+4$（$p=7$）。残る $(n,\ell)$ は $p=5$ で 8 個、$p=7$ で 6 個で、手で確かめている。序文によれば Horie (2002) の Theorem 3 は、任意の奇素数 $p$ で、$\ell$ が $\bmod p^2$ の原始根かつ $\ell\ge\frac{3}{2\log2}(p-1)\varphi(p-1)(\log p+\log\log p)$ なら自明。Yoshizaki (2025) は概説で、数論側の新しい結果は含まない（利用者による）。
- 追記（同日、方法の確認の途中）：Fukuda–Komatsu II（J. Théor. Nombres Bordeaux 22 (2010), 359–368、公開 PDF の本文）を読んだ。Theorem 1.1：$m_\ell=2c-3+[\log_2\ell]$（$2^c$ は $\ell-1$ または $\ell^2-1$ を割る 2 の冪）として、$n\ge m_\ell$ なら $\ell\nmid h_n/h_{m_\ell}$。証明は Horie の単数 $\eta_n$ を使う（$\ell\mid h_n/h_{n-1}$ なら $\eta_n^{\alpha}$ が $\ell$ 乗になることから $\bmod \ell$ の合同式を作り、$\ell<2^{n-2c+3}$ のとき指数が一意に決まることを使う。Horie–Horie 2009 の Lemma 3 と同じ仕組み）。$m_\ell$ までの確認は第 1 論文（Experiment. Math. 18 (2009)）の算法で行い、$\ell<1.2\cdot10^8$ に 3 か月。$p=2$ の閾値の変遷：第 1 論文 $3c-1+2[\log_2(\ell-1)]-2\delta_\ell$（Bernoulli 数、Sinnott–Washington）、II $2c-3+[\log_2\ell]$（Horie の単数）、III $2c-1+[\frac12\log_2\ell]$（鏡映定理と Sinnott–Washington の精密化）。第 1 論文（算法と Proposition 4.7）は Taylor & Francis では購読外、Project Euclid は bot 確認で、まだ読めていない。
- 追記（同日、方法の確認）：Morisawa の学位論文（早稲田、利用者の PDF、76 ページ。第 6〜8 章を読んだ。Acta Arith. 153 (2012) の内容は第 5 章以降に当たる）。$p=3$ の閾値は 3 通り（$3^s\,\|\,\ell^2-1$）：第 1 $3s+2+\lfloor\log_3(\ell-1)\rfloor+\cdots$（Sinnott–Washington の有理関数の次数）、第 2 $2s-1+\lfloor\log_3\ell\rfloor$（Horie の単数）、第 3 $2s+\lfloor\frac12\log_3(\ell-1)+\frac12\rfloor$。
  - 第 3 の閾値の仕組み（§6.3）：鏡映定理で $(A_n/A_{n-1})/\ell\cong\varepsilon_1V$ とし、Mazur–Wiles で $v_\ell(B_{1,\omega_\ell^{-1}\psi_n^{-j}})=0$ に帰着。Sinnott–Washington の短い式 $h(T)=\sum_{b=0}^{\ell-1}T^b/(1+3^sb)$ を、位数 $3^{n+1-s}$ の 1 の冪根 $T$ で評価する。$u=n-2s+1$、$T^{3^u}=\theta$（$\theta$ の位数は $3^s$、$T^{3^u}-\theta$ は既約）で割った余りの係数は $s_i(\theta)=\sum_{j\le e}\theta^j/(1+3^s(i+3^uj))$（$0\le i<3^u$、$e=\lfloor(\ell-1)/3^u\rfloor$）。これが全部 $0$ なら、Cauchy 型の行列 $(1/(\alpha+\beta i+\gamma j))$ が $(1,\theta,\dots,\theta^e)$ を消すが、この行列は最大階数（Fukuda–Komatsu の補題）。行の個数 $3^u$ が列の個数 $e+1\approx\ell/3^u$ を超えれば矛盾、すなわち $3^{2u}>\ell$。これが $\frac12\log_3\ell$ の出どころ。
  - 計算の算法（第 7 章）：Aoki–Fukuda (ANTS 2006) の Lemma 1。$q\equiv1 \pmod{3^{n+1}\ell}$ を満たす素数 $q$ で、円単数 $\xi_n^{e_\chi}$ の $(q-1)/\ell$ 乗が $1$ でなければ $|A_{n,\chi}|=1$。`lindiv/` の補題 U、U′ と同じ判定。
  - 結果（第 8 章）：$\ell<4\cdot10^5$、$\ell\equiv26,53 \pmod{81}$ では $\ell<1.82\cdot10^9$。
  - `lindiv/` との対応：$S_k$ への分解（`lindiv/README.md` の §4）は Sinnott–Washington の設定と同じもの。`lindiv/` の閾値は「全部の剰余の組を実現する」議論で、第 2 の閾値の段階。第 3 の閾値に当たる Cauchy 行列の議論は使っていない。

- 追記（2026-12-09、ノート `paper/lindiv.tex` の文献の確認）：
  - $p=11,13$ の合同類（$f\ne p-1$）：Web 検索 1 回（語句は「Horie "Z_{13}-extension" OR "Z_{11}-extension" over the rational field l-class group trivial primes congruent」）。出てきたのは Horie–Horie (2012、$\ell\le13$ かつ $p\le101$)、Horie–Horie, Proc. Japan Acad. Ser. A 85 (2009), 155–159（$p=23$、$\bmod 529$ の原始根）、M. Horie, Abh. Math. Semin. Univ. Hambg. 80 (2010)（$p=17,19$、$\bmod p^2$ の原始根。要旨による）で、原始根以外の類の結果は見つからなかった。網羅的な確認ではない。MathSciNet では探していない。読んでいないもの：Horie, Tohoku Math. J. 59 (2007), 259–291（任意の $p$ で「certain primary components」の自明性。$p=11,13$ の原始根以外の類がありうる）、Horie–Horie の 2008 年の Acta Arith. の論文。ノートの §8 にはこのとおり書いた。
  - ヒューリスティクス：Miller, Class numbers in cyclotomic $\mathbb{Z}_p$-extensions（arXiv:1410.2921v4）の §3（総実巡回体の Cohen–Lenstra）、§4（$\mathbb{B}_{p,n}$ への特殊化：$\prod_{q\ne p}\prod_{j\le n}\prod_{k\ge2}(1-q^{-fk})^{\varphi(p^j)/f}$、$f$ は $q$ の $\bmod p^j$ の位数）、§13 の表（$p>31$ の第 1 layer の寄与が約 0.2858、全体の上界が約 0.3012）を、要約の取得と独立監査（`docs/audit_lindiv_note.md` の §1.5、§1.6）で確かめた。同じ論文の Table 1 で類数 1 が既知とされているのは $\mathbb{B}_{5,1}$、$\mathbb{B}_{5,2}$、$\mathbb{B}_{7,1}$、$\mathbb{B}_{11,1}$、$\mathbb{B}_{13,1}$（$\mathbb{B}_{5,3}$、$\mathbb{B}_{7,2}$ は表にない）。
  - 書誌：Washington, Invent. Math. 49 (1978), 87–97（EuDML は 87–98 と表示。Miller と Sinnott の引用は 87–97）、Iwasawa, Abh. Math. Sem. Univ. Hamburg 20 (1956), 257–258、Buhler–Pomerance–Robertson (Fields Inst. Commun. 41, 2004, 149–157)、Cohen–Lenstra (LNM 1068, 1984, 33–62)、Ichimura–Nakajima, Abh. Math. Semin. Univ. Hambg. 80 (2010), 175–182（Miller の文献表）、Morisawa, Acta Arith. 153 (2012), 35–49（IMPAN のページ）。
  - 訂正：$f=(p-1)/2$ の類（$p=5,7$）の典拠は Horie–Horie (2009) の Theorem 2、3。Horie (2005) は原始根（$f=p-1$）の場合。MathSciNet で題名を見たのは Morisawa–Okazaki 2013、同 2016、Fukuda–Komatsu III、Fukuda–Komatsu–Morisawa 2014、Horie–Horie 2009 のどれかを引用する 23 件（Horie–Horie 2012 を引用する論文は見ていない）。

## 追記（2026-12-06）：$k_{5^3}$ の類数

- 確認した範囲：Miller (2015, J. Number Theory 150) の Table 1、Table 2（無条件は $5, 5^2$ まで、GRH のもとでも $5^3$ はない）、Gras の概説 (HAL hal-02935539、計算済みの layer として $2^7, 3^4, 5^2, 11, \dots, 31$ を挙げ、$5^3$ はない)、吉崎の概説 (arXiv:2211.15201、$p=5$ は $\ell$ 非可除性の方向のみ)、Grantham–Smith (arXiv:2612.04342)、ウェブ検索 2 回（2026-12-06）。
- どれにも $h(k_{5^3})$ の値（無条件、GRH のもと、いずれも）は見当たらない。MathSciNet での確認はまだ。

## 追記（2026-12-07）：$h(k_{25})=1$ の典拠

- Miller, LMS J. Comput. Math. 17 (2014), 404–417 の公開 PDF（cambridge.org）を要約つきの取得道具で確認：Theorem 1.1（合成数 $m\not\equiv2 \pmod 4$、$\varphi(m)\le116$、$m\ne136,145,212$ なら $h^+_m=1$、GRH は $m=212,512$ のみ）。導手 125 は Table 1 の行「125 22 2」（$h^+_{125}\le2$）と §7 の偶奇の議論で $h^+_{125}=1$。$\mathbb{Q}(\zeta_{125})^+/k_{25}$ は 5 で分岐する 2 次拡大なので類群のノルム写像が全射で、$h(k_{25})=1$。
- 追記（同日）：利用者の Dropbox の `/Weberの類数問題/` に、以前取得した文献の PDF がまとめてある（Miller の Acta Arith. 2014、Math. Comp. 2015、JNT 2015、van der Linden 1982、Horie 2005、Horie–Horie 2012、Morisawa–Okazaki 2016、Fukuda–Komatsu 2009 など）。Miller (JNT 2015) の Table 1 には「B5,2 1 Miller (2014) [14]」とあり、[14] が LMS J. Comput. Math. 17 (2014) の論文（PDF で確認）。LMS の論文そのものはこのフォルダにない（公開 PDF は cambridge.org にある）。
- 追記（同日、利用者の PDF）：Miller, LMS J. Comput. Math. 17 (2014) の PDF（14 ページ）を直接読んだ。Theorem 1.1（p. 404）：合成数 $m\not\equiv2 \pmod 4$ で $\varphi(m)\le116$、$m\ne136,145,212$ なら $h^+_m=1$。§7（p. 411）：Table 1 の上界のあと、「Parity Check Theorem（Masley）を適用すると、導手 119、129、141、125、176、196 の実円分体も類数 1」（$h^-$ は Washington の表による）。Table 1（p. 411）の行は $m=125$、$c=22$、$h^+_m\le2$。よって $h(\mathbb{Q}(\zeta_{125})^+)=1$ を原典で確認した。

## 追記（2026-12-11）：作業 C（週末の文献確認）

対象は `docs/weekend_tasks.md` の作業 C の 3 項目。

**読めたもの、読めなかったもの（このセッション）**

- 読めた（全ページ。PDF や本文のテキストはリポジトリに置かない）。最初の 2 本は利用者がアップロードした PDF、残りの 2 本は利用者の Dropbox：
  - K. Horie, M. Horie, The ideal class group of the $\mathbb{Z}_p$-extension over the rationals, Tohoku Math. J. 61 (2009), 551–570（受理 2008-11-04、改訂 2009-07-27。書誌は p. 551 で確認。全 20 ページ）。
  - K. Horie, M. Horie, The ideal class group of the $\mathbb{Z}_{23}$-extension over the rational field, Proc. Japan Acad. Ser. A 85 (2009), no. 10, 155–159, doi:10.3792/pjaa.85.155（全 5 ページ）。
  - Horie–Horie, The $l$-class group of the $\mathbb{Z}_p$-extension over the rational field, J. Math. Soc. Japan 64 (2012), no. 4, 1071–1089, doi:10.2969/jmsj/06441071（受理 2010-07-02、改訂 2011-03-01）。利用者の Dropbox（研究資料のフォルダ）の PDF を、Dropbox の MCP ツール `fetch` で取り出した本文のテキストで全ページ読んだ。数式は文字の抽出なので、添字や分数の形は文脈で読んだ。
  - T. Fukuda, K. Komatsu, Weber's class number problem in the cyclotomic $\mathbb{Z}_2$-extension of $\mathbb{Q}$, Experiment. Math. 18 (2009), no. 2, 213–222（受理 2008-04-05、改訂 2008-09-25）。同じく Dropbox の `fetch` で全ページ。
- 読めなかった：Horie, Tohoku Math. J. 59 (2007), 259–291、Fukuda–Komatsu (2010)、Morisawa の $p=3$ の論文。リポジトリ内（全ブランチ）に PDF も本文の抜き書きもない。ネットワークでの取得は拒否された（下の「取得の試み」）。（2026-12-12 に Horie (2005, PJA) と Morisawa (2009, Tokyo J. Math.) を読んだ。この節の最後の「追記（2026-12-12）」を見よ。）（2026-12-13 に Horie (2002, JLMS)、Horie (2005, Tohoku)、Horie (2007, Tohoku) を読んだ。「追記（2026-12-13）」を見よ。）

### 取得の試み（最初に行ったもの）

- curl（エージェントのプロキシ経由）：`www.jstage.jst.go.jp`、`projecteuclid.org`、`arxiv.org`、`www.numdam.org` は、どれも `CONNECT tunnel failed, response 403`（プロキシの説明は「connect_rejected, HTTP 403 (this session's network settings don't allow this host)」）。
- WebFetch：`www.jstage.jst.go.jp` は「getaddrinfo ENOTFOUND（このセッションで許可されていないホスト）」。案内に従い、別のホストで同じものを探すことはしなかった。プロキシの回避もしていない。

### Horie–Horie, Tohoku Math. J. 61 (2009)

記号：$q=p$（$p$ 奇素数）、$\xi_b=e^{2\pi i/p^b}$、$\boldsymbol{B}_n=k_{p^n}$、$h_n$ はその類数、$F$ は $\ell$ の $\boldsymbol{P}_\infty=\mathbb{Q}(\zeta_{p^\infty})$ での分解体（p. 551）。

- **$\nu$ の定義（p. 551）。** $F\subseteq\mathbb{Q}(\xi_\nu)$ かつ $[\mathbb{Q}(\xi_\nu):F]\mid\varphi(q)$ を満たす唯一の正の整数。$p$ 奇素数では $\nu=s$（$s$ はノートの $s$）。理由（こちらの確認）：$\ell$ の分解群は $\overline{\langle\ell\rangle}=\mu_f\times(1+p^s\mathbb{Z}_p)$ なので $F$ は $\mathbb{Q}(\zeta_{p^s})$ の位数 $f$ の部分群の固定体で、$[\mathbb{Q}(\xi_s):F]=f\mid p-1$。論文の例（p. 562 で $p=3$、$\ell\equiv8\pmod{27}$ に $\nu=2$、p. 565、568 で $s=1$ の類に $\nu=1$）とも合う。
- **$S$、$S^*$ の定義（pp. 551–552）。** $\mathfrak{O}$ を $F$ の整数環とする。$S$ は $\varphi(p^\nu)$ 未満の非負整数の最小の集合で、$\mathfrak{O}\subseteq\sum_{m\in S}\mathbb{Z}\xi_\nu^m$ を満たすもの。$\Gamma=\langle\gamma\rangle$ を位数 $p^\nu$ の巡回群とし、$S^*$ は $p^\nu$ 未満の非負整数の最小の集合で、$\sum_{m\in S}b_m\xi_\nu^m\in\mathfrak{O}$ を満たすすべての整数列 $(b_m)$ について $(1-\gamma^{p^{\nu-1}})\sum_{m\in S}b_m\gamma^m\in\sum_{w\in S^*}\mathbb{Z}\gamma^w$ となるもの。$0<|S^*|\le p^\nu$（p. 552）。
- **$M$ の定義（p. 556）。** $(p-1)/2=g_1\cdots g_v$（$g_i$ は相異なる素数の冪）とし、$V$ は $e^{\pi iz_1/g_1}\cdots e^{\pi iz_v/g_v}$（$0\le z_i<g_i$）全体（$\langle e^{2\pi i/(p-1)}\rangle/\langle-1\rangle$ の代表系）。$\Phi$ を $V$ から $\{0,1,\dots,|S^*|\ell\}$ への写像全体、$\mathfrak{N}$ を $\mathbb{Q}(e^{2\pi i/(p-1)})$ から $\mathbb{Q}$ へのノルムとして、$M=\max_{\psi\in\Phi}|\mathfrak{N}(\sum_{\delta\in V}\psi(\delta)\delta-1)|$。
- **Lemma 2（p. 556）。** $M<qp^{n-\nu}$ かつ $n\ge\nu$ のもとで、ある合同式の解が特定の形に限られることを述べる補題。ノルムが $M$ 以下で $\mathfrak{p}^{n-\nu}$（$\mathfrak{p}$ は $p$ の上の素イデアル）で割れる元は $0$、という議論（p. 557）と、外部の [3, Lemma 7]（Horie, J. London Math. Soc. 66 (2002)）を使う。
- **Lemma 3（p. 557）の仮定の全部。** 文に書かれた仮定は「$\ell$ が $h_n/h_{n-1}$ を割る」と「$p^{2\nu}$ が $qp^n$ を割る」の 2 個だけ。結論は $qp^{n-\nu}\le M$。ほかに全体を通した設定として、$p$ は素数、$\ell$ は $p$ と異なる素数（p. 551）、$n$ は正の整数（§1 の冒頭、p. 553）。$p$ 奇素数では、2 番目の仮定は $n\ge2\nu-1$ と同値で、結論は $p^{n+1-\nu}\le M$。**$\ell-1>5^s(5^s-1)$ に当たる条件はない。**$\ell=2$ は証明の中で別に扱われている（式 (6)、p. 558）。
  - 証明（pp. 557–559）は外部の補題を使う：[5, Lemma 2]（Horie, Tohoku Math. J. 57 (2005)。$\eta^{\beta\sigma}$ が $\ell$ 乗になる素イデアル $\mathfrak{l}$ の存在）、[3, Lemma 5]（$\bmod\ \ell^2$ の合同式）、[3, Lemma 6]（部分和が $\bmod\ \ell$ で $0$）、および上の Lemma 2。[3]（Horie 2002）と [5] は読んでいないので、それらの補題の仮定がほかの制約を持ち込まないかは確かめていない。Lemma 3 の文にはそのような仮定は現れない。
- **Theorem 1 の証明での使い方（pp. 559–560）。** 各 $\psi\in\Phi$ について共役ごとに $|\sum_\delta\psi(\delta)\delta^\rho-1|<\frac{\varphi(q)}{2}|S^*|\ell$。したがって $M<\bigl(\frac{\varphi(q)|S^*|\ell}{2}\bigr)^{\varphi(p-1)}$。$\ell\mid h_{n'}/h_{n'-1}$、$p^{n'}\ge p^{2\nu}/q$ なら、Lemma 3 と合わせて $qp^{n'-\nu}<\bigl(\frac{\varphi(q)|S^*|\ell}{2}\bigr)^{\varphi(p-1)}$。これを Lemma 1（p. 554：$n\ge\nu$ かつ $\ell\mid h_n/h_{n-1}$ なら $\ell<\Theta(\cdots)^{[F:\mathbb{Q}]}$）と合わせて、$n'$ が有限集合 $N$ に入ることを示す。Theorem 1（p. 552）自体は「$\ell\nmid h_{\nu-1}$」を仮定する。
- **$p=5,7$ での使い方（Theorem 2、3 の証明）。** $p=5$、$\ell\equiv4,9,14,19\pmod{25}$（$F=\mathbb{Q}(\sqrt5)$、$\nu=1$）：$S^*$ を計算して $|S^*|=4$、$V=\{1,i\}$、$\mathfrak{N}(\cdots)=(\psi(1)-1)^2+\psi(i)^2$ から $M<32\ell^2$、「Lemma 3（または [6, Lemma 8]）から $5^n<32\ell^2$」（p. 565）。追加の条件は置いていない。$p=7$、$F=\mathbb{Q}(\sqrt{-7})$：$|S^*|=5$、$M<100\ell^2$、$7^n<100\ell^2$（p. 568）。

**問い 1 の答え。**

- **$p=5$ で $\ell-1>5^s(5^s-1)$ なしに使えるか：** Lemma 3 の文の仮定は $\ell\mid h_n/h_{n-1}$ と $n\ge2s-1$ だけで、$\ell-1>5^s(5^s-1)$ に当たる条件はない（p. 557）。論文自身も $p=5$ に追加の条件なしで使っている（p. 565）。したがって、文に書かれたとおりに引用するなら、ノートの定理 4.4 の仮定 $\ell-1>5^s(5^s-1)$ も定理 4.5（`thm:large5prime`）の計算も、閾値の部分には要らない。ただし、証明が引く [3]（Horie 2002）の Lemma 5、6 と [5]（Horie 2005）の Lemma 2 は読んでいない。
- **閾値の比較。** Lemma 3 から「$n\ge2s-1$ かつ $p^{n+1-s}>U$ なら $\ell\nmid h_n/h_{n-1}$」が出る。ここで $U$ は $M$ の上界。比べた $U$ は次の 2 通り。
  - (a) Theorem 1 の証明の上界 $((p-1)|S^*|\ell/2)^{\varphi(p-1)}$。
  - (b) $M$ の定義（p. 556。$V$ の定義は p. 555）から直接求めた値。$p=5,7$ では $\mathfrak{N}=|\cdot|^2$ が $\psi$ の値について凸なので、最大値は箱 $[0,|S^*|\ell]^V$ の頂点でとる。そこで $M$ そのものを整数の計算で求めた（$p=5$ では $M=(T-1)^2+T^2$、$T=|S^*|\ell$）。$p=11,13$ では、共役の対ごとの最大値の積を上界とし、mpmath の区間演算（120 ビット）で評価した。
  - $|S^*|$ は定義どおりに計算した（`lindiv/hh09_compare/sstar.py`。$F$ の整数環を $\mathbb{Z}[\zeta_{p^s}]$ の不変部分として PARI の `matkerint` で求める）。結果は論文の 3 個の例、$p=3,\ \nu=2$ の $S^*=\{0,1,2,3,4,5,7,8\}$（p. 562）、$p=5,\ f=2$ の $|S^*|=4$（p. 565）、$p=7,\ f=3$ の $S^*=\{0,1,3,4,5\}$（p. 568、p. 570 の Remark 4）と一致した。計算した範囲（$s\le2$、$p=5$ は $s\le3$）では $|S^*|=p^s-f+1$ だった（この式は観察で、証明していない）。$s$ がこれより大きいところでは $|S^*|\le p^s$ を使った。
  - $\ell<2\cdot10^5$ の全素数で、ノートの $n_p(\ell)$ との差 $n_p(\ell)-n_{\mathrm{HH}}(\ell)$ を (b) で数えた（`lindiv/hh09_compare/thr2_out.txt`）。正なら Horie–Horie の閾値のほうが小さい。$p=5,7$ は整数の計算。$p=11,13$ は区間演算で、判定が曖昧な場合は 0 件だった。
    - $p=5$：$-5$〜$+1$。$(s,f)=(1,4)$ は全部 $+1$。$(1,2)$ は $0$ または $+1$、$(1,1)$ は $-1$ または $0$、$(2,4)$ は $-1$ または $0$、$(2,1)$、$(2,2)$ は $-1$ または $-2$、$s\ge3$ は $-2$〜$-5$。つまり、ノートの $n_5(\ell)$ は $s\ge2$ では良く、$s=1$ では同じか 1 layer 悪い。
    - $p=7$：$+2$〜$+4$（$(1,6)$ が $+3$、$+4$）。
    - $p=11$：$+2$〜$+6$（$(1,10)$ が $+5$、$+6$）。
    - $p=13$：$+2$〜$+6$（$(1,12)$ が $+5$、$+6$）。
    - $p=11,13$ の数は $M$ の上界から出したもので、Horie–Horie に不利な（安全な）向き：真の差はこの数以上。$p=13$ については、ノートの第 4 稿の監査（ブランチ `weekend/audit-lindiv-v4` の `docs/audit_lindiv_note_v4.md` の B1）が $M$ の下界からも同じ範囲 $2$〜$6$ を得ていて、真の範囲はちょうど $2$〜$6$。$p=11$ の下界による確認はしていない。
    - 訂正（2026-12-12）：最初の版では、`thr2.py` の $p=13$ の $V$ が HH09 p. 555 の定義（$(p-1)/2=6=2\cdot3$ から $V=\{e^{\pi iz_1/2}e^{\pi iz_2/3}\}=\{\zeta_{12}^e:e\in\{0,2,3,4,5,7\}\}$）と違い（$\{0,3,4,7,8,11\}$ を使っていた）、$p=13$ の差を「$+3$〜$+7$」と書いていた。上記の監査の B1 の指摘で直し、出力を作り直した（監査の $U$ による数と一致：2: 3,433、3: 8,473、4: 527、5: 3,327、6: 2,222）。$p=5,7,11$ の $V$ は定義どおりで、数は変わらない。
    - (a) では差は 1 小さめになる。$p=5$ は $-5$〜$+1$、$p=7$ は $+1$〜$+4$、$p=11$ は $+1$〜$+5$、$p=13$ は $+1$〜$+5$。
    - ノートの Remark 4.13（`rem:HH`）の「$p=7,11$ で約 2 layer、$p=13$ で約 1.5 layer」は、$|S^*|\le p^s$ と (a) を使った場合の値。$|S^*|$ の実際の値を使うと、差はもっと大きい。
  - 「$p=5$、$s=1$ で $5^n\ge100\ell^2$」は、(a) で $|S^*|=5$（$f=1$）のときの値。(b) では $M=(5\ell-1)^2+25\ell^2<50\ell^2$ なので $5^n\ge50\ell^2$ で足りる。$f=2$ では $5^n\ge32\ell^2$（論文 p. 565）、$f=4$ では $5^n\ge8\ell^2$ で足りる。
  - これらの数値は計算機による比較で、整数の計算と区間演算によるが、独立の確認は受けていない。

### Horie–Horie, Proc. Japan Acad. Ser. A 85 (2009), 155–159

- **主結果（Theorem、p. 155）。** $p=23$ で、$\ell$ が $\bmod 23^2$ の原始根なら、$\boldsymbol{B}_\infty$ の $\ell$ 類群は自明。
- **序文（p. 155）。** 先行研究 [1–4]（Horie 2002 JLMS、Horie 2005 PJA、Horie–Horie 2008 Acta Arith. 135、Horie–Horie の $\mathbb{Z}_{17}$、$\mathbb{Z}_{19}$ の論文（Abh. Hamburg、印刷中））で、次が示されているとする：$\ell$ が $\bmod p^2$ の原始根で、$p\le19$ または $\ell>\frac32(p-1)\varphi(p-1)\log_2(p\log p)$ なら自明。どの文献が $p=11,13$ を扱うかは、この論文には書かれていない。
- **§1（pp. 155–156）。** $\ell>2$ を仮定する。$M$ を別の形で定義する（$z:V\to\{0,\dots,2\ell\}$ で、ちょうど 1 個の値が $\ell$ で割れない写像の上の最大）。Lemma 1（p. 156）：$H(u)=\{\psi_u\}$ が $n=n_0$ で成り立てば、すべての $n\ge n_0$ で成り立つ。Lemma 2（p. 156）：$u\in\{1,\dots,2\ell-1\}\setminus\{\ell\}$ が $p\nmid u$（$u<\ell$ のとき）または $p\nmid2\ell-u$（$u>\ell$ のとき）を満たし、$H(u)=\{\psi_u\}$ なら、すべての $n'\ge n$ で $\ell\nmid h_{n'}/h_{n'-1}$。証明は [3, Lemma 2]（Horie–Horie 2008、読んでいない）に帰着する。その補題の仮定（原始根の条件などがあるか）は分からない。
- **§2（pp. 156–158）。** $p=23$ に特化する。$M<50412966(2\ell)^{10}$（p. 157）、$n'\le31$、$\ell'\le1523$。$n\le5$、$n=6$、$n\ge7$ に分けて計算する（Table I〜III、p. 158）。
- **ノートとの関係。**
  - 定理 A：$p=23$ だけなので直接の関係はない。
  - 定理 B の (3)、(4)：$f=p-1$ の類（$p=11,13$）が既知であることの典拠として、序文の記述を使える（ただし証明はこの論文にはなく、[1–4] の引用）。$f\ne p-1$ の類には触れていない。
  - 定理 4.4：Lemma 2 は、ある layer での有限の判定がそれより上のすべての layer に伝わる、という形の判定法。ノートの閾値（$n\ge n_p(\ell)$）とは別の型。

### 2026-11-30 の記録とノート監査の食い違いについて

- 2026-11-30 の記録（この文書と `lindiv/README.md` の §8.1）に書かれた Horie–Horie (2009) の内容は、原典と合っていた。具体的には次の項目。
  - Lemma 3 の結論の形（p. 557）、$M<((p-1)|S^*|\ell/2)^{\varphi(p-1)}$（p. 560）、$|S^*|\le p^\nu$（p. 552）。
  - Lemma 1 の形（p. 554）。
  - Theorem 2、3 の類と、どの類が [4] で既知か（p. 553）。$n\le14$、$\ell\le26959$（p. 565）、$n\le13$、$\ell\le44543$（p. 568）。
  - Proposition 1〜3（pp. 552–553）、序文の Fukuda–Komatsu への言及（p. 553）。
- 2009 年の論文にないのは「$s=1$ なら $|S^*|=p+1-f$」で、記録でも出典は 2012 年の論文の Lemma 4 になっている。これは 2012 年の論文の Lemma 4（p. 1081）で確かめ、一致した（$f=(p-1)/[F:\mathbb{Q}]$、上の 2012 年の項）。
- 2026-11-30 の記録にある Horie–Horie (2012) の内容（Lemma 1 が類数公式、Lemma 2 が鏡映定理、Theorem 1 と Theorem 3 が判定法、閾値は 2009 年の Lemma 3 を引く、$\ell=3,5,7,11,13$ の $p$ の範囲、$(7,3)$、$(11,5)$ の扱い）も原典と合っていた。記録にない点として、$\nu=2$ の 3 組を扱う Lemma 5（p. 1085）がある。
- ノート監査（`docs/audit_lindiv_note.md`）の「原論文は今回読めなかった」は、監査のセッションが自分で取得できなかったという意味で、記録の内容と矛盾するものではない。ただし、記録には Lemma 3 の仮定の一覧と $S^*$ の定義がなかった。今回、それを原典で確かめた（上記）。
- ノートの Remark 4.13 の式（$n\ge2s-1$ なら $p^{n+1-s}<((p-1)|S^*|\ell/2)^{\varphi(p-1)}$、$|S^*|\le p^s$）は原典と合う。

### Horie–Horie, J. Math. Soc. Japan 64 (2012), 1071–1089

- **設定（pp. 1072–1073）。** $\nu$ の定義は 2009 年と同じ（$F\subseteq\mathbb{Q}(\xi_\nu)$、$[\mathbb{Q}(\xi_\nu):F]\mid p-1$）。言い換えとして「$\ell^{p-1}\equiv1\pmod{p^\nu}$、$\ell^{p-1}\not\equiv1\pmod{p^{\nu+1}}$」が書かれている（p. 1072）。これはノートの $s$ と同じ（$\ell^{p-1}-1$ と $\ell^f-1$ の $p$ 進付値は等しい）。$S$、$S^*$ の定義（pp. 1072–1073）と $M$ の定義（p. 1073。$\Phi$ は $V$ から $\{0,\dots,\ell|S^*|\}$ への写像全体）は 2009 年の論文と同じ。
- **Theorem 1（p. 1074）。** $n\ge2\nu-1$ とする。$\ell-1$ と素な正の整数 $j\le\ell-2$ のそれぞれについて、$p\nmid c$ を満たすある整数 $c$ で、ある指数和（$\xi_\nu$ の冪の和で、係数は $(z_{n-\nu+1}(bc)+p^{n-\nu+1}r)^j$）が $\ell$ と素なら、$\ell\nmid h_n/h_{n-1}$。証明（pp. 1078–1079）は Lemma 1（相対類数の類数公式、p. 1076）、Lemma 2（Leopoldt の鏡映定理、p. 1077）、Washington, Math. Ann. 214 (1975) の §IV の計算による。§4（p. 1084）で、判定は $\mathbb{F}_\ell[X]$ での $\gcd(P_{n,j,c}(X),\Phi_{p^\nu}(X))=1$ に言い換えられる。
- **Theorem 2（p. 1074）。** 直前に「[4, Lemma 3]（= Tohoku 2009 の Lemma 3）は、$n'\ge2\nu-1$ かつ $p^{n'-\nu+1}>M$ なら $\ell\nmid h_{n'}/h_{n'-1}$ を意味する」とある。Theorem 2：$n_0\ge2\nu-2$、$\ell\nmid h_{n_0}$ で、$n_0<n$、$p^{n-\nu+1}\le M$ の全部の $n$ で Theorem 1 の仮定が成り立てば、$\ell$ 類群は自明。
- **Theorem 3（p. 1075）。** $\nu$ によらない、任意の $n\ge1$ での判定法。小さい $n$（$n\le2\nu-2$）用。
- **Lemma 3（pp. 1080–1081）。** $M<((p-1)\ell|S^*|/2)^{\varphi(p-1)}$（2009 年の Theorem 1 の証明の評価と同じ）。
- **Lemma 4（p. 1081、証明は pp. 1081–1084）。** $\nu=1$ なら $|S^*|=p+1-\frac{p-1}{[F:\mathbb{Q}]}=|S|+1$。直前（p. 1081）に、$d=[F:\mathbb{Q}]$ とおくと「$(p-1)/d$ は $\ell$ の $\bmod p$ での位数」とある。つまり $\nu=1$ では $f=(p-1)/[F:\mathbb{Q}]$ で、Lemma 4 は $|S^*|=p+1-f$、$|S|=p-f$（p. 1081）。
  - 照合：こちらの計算（`lindiv/hh09_compare/sstar_out.txt`）の $s=1$ の全部の $(p,f)$（$p=5,7,11,13$）で $|S^*|=p+1-f$、$|S|=p-f$ となり、Lemma 4 と一致した。2026-11-30 の記録の「$s=1$ なら $|S^*|=p+1-f$（2012 の Lemma 4）」も原典と一致した。$s\ge2$ の値（観察 $|S^*|=p^s-f+1$）は Lemma 4 の範囲外で、原典には対応する主張がない。
  - 一般の $s$ での $[F:\mathbb{Q}]$ と $f$ の関係：$F$ は $\mathbb{Q}(\zeta_{p^s})$ の位数 $f$ の部分群の固定体なので $[F:\mathbb{Q}]=p^{s-1}(p-1)/f$（こちらの確認。原典は $\nu=1$ の場合だけ書く）。
  - 前回の閾値の比較への影響：なし。前回は $|S^*|$ を定義どおりに計算した値を使っていて、それが Lemma 4 と一致したため。
- **§4 の計算（pp. 1084–1088）。** $(\ell,p)\in\{(3,11),(7,5),(11,71)\}$（$\nu=2$）は Lemma 5（p. 1085）。それ以外は $\nu=1$ で、$p^n<(\ell(p-1)(p+1-\frac{p-1}{[F:\mathbb{Q}]})/2)^{\varphi(p-1)}$ の $n$ を調べる（p. 1086。Lemma 3 と Lemma 4 による閾値）。結果は次のとおり。どれも「$\ell$ を固定して $p$ を動かす」形で、$p=11$ では $\ell=3,5,7,13$、$p=13$ では $\ell=3,5,7,11$ が入る。
  - Proposition 1（p. 1086）：$\ell=3$、$p\le173$。
  - Proposition 2（p. 1087）：$\ell=5$、$p\le137$。
  - Proposition 3（p. 1087）：$\ell=7$、$p\le131$。$(7,3)$ は $n=1$ で判定が使えず、$h_1=1$ を使う（Remark 3）。
  - Proposition 4（p. 1088）：$\ell=11$、$p\le109$。$(11,5)$ は $h_1=1$（Bauer、Masley）を使う（Remark 4）。
  - Proposition 5（p. 1088）：$\ell=13$、$p\le101$。
- **問い 2 の答え。** Horie–Horie (2012) には、$p=11,13$ で $f\ne p-1$ の合同類（定理 B の (3)、(4)）に当たる結果はない。あるのは個別の $\ell\le13$ についての結果（Proposition 1〜5）で、これらはノートの定理 A に含まれる。Theorem 1〜3 は判定法で、合同類についての主張ではない。Horie (2007) は読めていないので、文献全体としての問い 2 は未解決のまま。
- **ノートとの関係。** Theorem 1 の型（鏡映定理と類数公式で、$\mathbb{F}_\ell$ 上の指数和が $\Phi_{p^\nu}$ と素であることに帰着し、$\gcd$ で判定する）は、ノートの §3 の大きい layer の議論（鏡映定理と Stickelberger の定理で $\bar{\mathbb{F}}_\ell$ の指標和に帰着する）と同じ型。ノートの本文の式と項ごとの対応までは比べていない。

### Fukuda–Komatsu, Experiment. Math. 18 (2009), 213–222

- **扱う範囲。** $p=2$ だけ（$\Omega_n=\mathbb{Q}(2\cos(2\pi/2^{n+2}))$）。
- **Theorem 1.2（p. 214）。** $\ell$ 奇素数、$2^c$ を $\ell-1$（$\ell\equiv1\pmod4$ のとき）または $\ell^2-1$ を割る 2 の最大冪とし、$m=3c-1+2[\log_2(\ell-1)]-2\delta_\ell$。$\ell\nmid h(\Omega_m)$ なら、すべての $n$ で $\ell\nmid h(\Omega_n)$。証明（pp. 214–215）は Sinnott–Washington の方法（有理関数 $f_1(T)$、Lemma 2.1）、類数公式による相対類数の評価、Washington の本の Theorem 10.8、10.11（Lemma 2.3：$\ell$ 階数の下界 $2^{n-c+\delta_\ell}$）。
- **Corollary 1.3（p. 214）。** $\ell<10^7$ なら、すべての $n$ で $\ell\nmid h(\Omega_n)$。
- **§3（pp. 215–219）。** Lemma 3.1（p. 216。Aoki–Fukuda の Lemma 1 の特別な場合）：$p\equiv1\pmod{2^{n+2}\ell}$ の素数 $p$ で、円単数 $\xi_n^{e_{\chi,\ell}}$ の $(p-1)/\ell$ 乗が $1$ でなければ $|A_{n,\chi}|=1$。Lemma 3.2、3.7（pp. 216–217）がその具体形、Lemma 3.8（p. 218）が離散対数による版、§3.5 が FFT による高速化。
- **§4（pp. 219–221）。** Theorem 4.1（p. 219）：$h_6>1$ なら $h_6>10^{11}$。Theorem 4.2（p. 219）：閾値を $m_1=3c+[\log_2(\ell-1)]+[\frac12\log_2(\ell-1)]-\delta_\ell$ に改良。証明は Mazur–Wiles、鏡映定理と、Lemma 4.5（p. 220、Cauchy 型の行列式が $0$ でない）、Corollary 4.6、Proposition 4.7（p. 220）。
- **問い 3（この論文の分）の答え。** $p\ge5$ についての主張はない。定理 A のような「小さい $\ell$ の全部」の主張は $p=2$ についての Corollary 1.3（$\ell<10^7$）だけ。
- **ノートとの関係。** 組み立ては、(i) 明示的な閾値（Theorem 1.2、4.2）と、(ii) 閾値までの layer を円単数の補助素数での還元で確かめる（Lemma 3.1）、の 2 段で、ノートの「大きい layer」と「小さい layer」（補題 U）と同じ型。ノートの補題 U は Lemma 3.1 と同じ判定（2026-11-30 の Morisawa の学位論文の項でも、Aoki–Fukuda の Lemma 1 として同じ指摘がある）。Lemma 4.5 の Cauchy 型の行列式は、`lindiv/README_cauchy.md` の閾値の改良と同じ種類の道具。ノートの §1（171 行）と §3（874 行）は $p=2$ について Fukuda–Komatsu III だけを引いている。

### 問い 2、3 の残り

- 問い 2：Horie (2007) は全文を確認できなかった。上の PJA の論文と Horie–Horie (2012) には、$p=11,13$ の $f\ne p-1$ の類の結果はない。
- 問い 3：Fukuda–Komatsu (2010)、Morisawa（$p=3$）は、このセッションでは読んでいない（未確認）。読んだ Fukuda–Komatsu (2009) には $p\ge5$ の主張はない。過去の記録の範囲でも、$p\ge5$ で定理 A のような主張は見つかっていない。

### ノートに入れる変更の案（ノートは直していない）

- Remark 4.13（`rem:HH`）：
  - 「we have not checked all assumptions of their lemma」は、次のように直せる：「The statement of their Lemma 3 assumes only that $\ell$ divides $h_n/h_{n-1}$ and that $n\ge2s-1$. Its proof uses lemmas of [Horie 2002] and [Horie 2005], which we have not checked.」。
  - 「As far as we see, their bound needs no condition like $\ell-1>5^s(5^s-1)$」は、原典で確かめたので「as far as we see」を外せる。Horie–Horie 自身が $p=5$ に追加の条件なしで使っている（p. 565）ことも書ける。
  - 「by about two layers for $p=7$ and $p=11$, and by about $1.5$ layers for $p=13$」は、$|S^*|\le p^s$ を使った場合の値。$|S^*|$ の実際の値と $M$ の定義を使うと、$p=7$ で 2〜4、$p=11$ で 2〜6（$M$ の上界による。真の差はこれ以上）、$p=13$ で 2〜6 layer になる（$\ell<2\cdot10^5$、計算機による。$p=13$ は 2026-12-12 に訂正、上を見よ）。「at least two layers」とするか、両方を書く。
  - 「For $p=5$ and $s=1$, … $5^n\ge100\,\ell^2$」は、$f=1$ と Theorem 1 の上界の場合。$M$ の定義からは $50\ell^2$（$f=1$）、$32\ell^2$（$f=2$、論文 p. 565）、$8\ell^2$（$f=4$）。$p=5$ で $s\ge2$ ならこちらの閾値のほうが 1〜5 layer 小さい、と書ける。
  - 「Both proofs use the geometry of a lattice」は、Horie–Horie の側については不正確。彼らの議論（Lemma 2、p. 557）は「ノルムが $M$ より小さく $\mathfrak{p}^{n-\nu}$ で割れる $\mathbb{Z}[e^{2\pi i/(p-1)}]$ の元は $0$」というノルムの評価で、格子の被覆半径は使わない。共通点はこの元を $0$ にする仕組み、と書き直す。
  - $S^*$ の定義を 1 文で入れる（pp. 551–552 の定義。監査の C12 の残り）。
- 定理 4.5（`thm:large5prime`）と、それに当たる計算（$\ell-1\le5^s(5^s-1)$ の素数）：Horie–Horie の Lemma 3 を引けば不要になる。ただし、上の外部補題を読んでいないので、今の自前の証明と計算を残し、Remark で「Lemma 3 of [HH09] would also cover these primes」と注意するだけにするのが安全。
- §8（`sec:literature`）の $f=p-1$ の類の帰属（1227 行付近）に、Horie–Horie, Proc. Japan Acad. Ser. A 85 (2009), 155–159 の序文（p. 155）を加えられる。そこには「$\bmod p^2$ の原始根かつ $p\le19$ なら自明」が [1–4] の結果として書かれている。
- §8 の $p=11,13$ の $f\ne p-1$ の類：「we do not know whether the conclusion is known」の根拠に、Horie–Horie (2012) と Horie–Horie (PJA 2009) を読んだがこの類の結果はなかったことを加えられる。Horie (2007) を読んでいないことは今のまま明記し、「to our knowledge」を外さない。
- §8 の (2)「for $3\le\ell\le13$ and all $p\le101$ \cite{HH12}」は原典（Proposition 1〜5、pp. 1086–1088）と合う。
- §1（171 行）、§3（874 行）：$p=2$ の三段の方法と補題 U に当たる判定の典拠として、Fukuda–Komatsu (2009) の Theorem 1.2、Lemma 3.1（と、その元の Aoki–Fukuda (2006) の Lemma 1。後者は未読）を加えられる。
- 大きい layer の議論（§3、§4）：Horie–Horie (2012) の Theorem 1（鏡映定理と類数公式で指数和の $\gcd$ の判定に帰着する）が同じ型であることを、Remark 4.13 か §8 の (1) で一言書く案。ノートの式との項ごとの対応は確かめていない（書くなら確かめてから）。
- 文献表に [HH09PJA] を加えるかは、上の帰属を入れるかによる（利用者の判断）。

### 追記（2026-12-12）：Horie (2005, PJA) と Morisawa (2009)

どちらも利用者の Dropbox（研究資料のフォルダ）の PDF を、Dropbox の MCP ツール `fetch` で取り出した本文のテキストで全ページ読んだ。数式は文字の抽出で、分数や添字の形は文脈で読んだ。読めない部分はなかった。フォルダのほかのファイルは開いていない。

**書誌**

- K. Horie, Primary components of the ideal class group of the $\mathbb{Z}_p$-extension over $\mathbb{Q}$ for typical inert primes, Proc. Japan Acad. Ser. A Math. Sci. 81 (2005), no. 3, 40–43（2005-03-14 受付）。
- T. Morisawa, A class number problem in the cyclotomic $\mathbb{Z}_3$-extension of $\mathbb{Q}$, Tokyo J. Math. 32 (2009), no. 2, 549–558（2008-11-27 受付、2009-02-09 と 2009-05-26 に改訂）。

**Horie (2005, PJA) と Tohoku 2009 の Lemma 3 の関係**

- Tohoku 2009 の文献表（p. 570）では、[4] が Horie, Proc. Japan Acad. Ser. A 81 (2005), 40–43（この論文）で、[5] は K. Horie, The ideal class group of the basic $\mathbb{Z}_p$-extension over an imaginary quadratic field, Tohoku Math. J. (2) 57 (2005), 375–394。
- Lemma 3 の証明（p. 557）が引くのは「[5, Lemma 2]」なので、**この PJA の論文ではない**。PJA の論文 [4] は、Tohoku 2009 では Theorem 2、3 の既知の部分（p. 553、p. 565 の「[4, Proposition 1]」、p. 568 の「[4, Proposition 2]」）として引かれている。
- Lemma 3 の証明が引く [3] は K. Horie, Ideal class groups of Iwasawa-theoretical abelian extensions over the rational field, J. London Math. Soc. (2) 66 (2002), 257–275（Lemma 5、6、7）。未読。
- 参考のため、PJA の論文の Lemma 2 も記す（p. 41）。仮定は「$\ell$ が $\bmod p^{\min(2,n)}$ の原始根（つまり $\bmod p^n$ の原始根）」と「$p^n>M$ または $\ell\ge\log\|\eta\|/\log2$」で、結論は $\ell\nmid h_n/h_{n-1}$。証明は「[1]（Horie 2002）の Lemma 2、3、8 から従う」の 1 行。ここでの $M$ は、$V$ から $\{0,\dots,2\ell\}$ への写像のうち、ちょうど 1 個の値が $\ell$ で割れないもの（$\ell=2$ では正のもの）の上の最大（p. 40）で、Tohoku 2009 の $M$（$\{0,\dots,|S^*|\ell\}$ への写像全体）とは定義が違う。原始根の仮定があるので、$\ell-1>5^s(5^s-1)$ の問いとは別の状況（$s=1$、$f=p-1$ の場合だけ）を扱う補題である。
- そのほかの内容：Lemma 3（p. 41。$\ell$ が $\bmod p^n$ の原始根で、$c\equiv d\pmod{p^n}$ かつ $s_2(c)-s_1(c)\not\equiv s_2(d)-s_1(d)\pmod\ell$ なら $\ell\nmid h_n/h_{n-1}$。証明は [1] の Lemma 6、8）、Lemma 4（p. 42）、Proposition 1（p. 42：$p=5$、$\ell$ が $\bmod 25$ の原始根なら自明。$M=8\ell^2-8\ell+4$（$\ell>2$）、残る $(n,\ell)$ は 8 個）、Proposition 2（p. 43：$p=7$、$\bmod 49$ の原始根。$M=16\ell^2-8\ell+4$、残る $(n,\ell)$ は 6 個）。2026-11-30 の記録（この文書と `lindiv/README.md` の §8.1 の表）の内容と合っていた。$\ell=2$ も含む（$p=5$ で $M=25$）。

**判断事項 1（定理 4.5 と $\ell-1\le5^s(5^s-1)$ の素数の計算を、Tohoku 2009 の Lemma 3 の引用に置き換えられるか）について、今回言えること**

- 今回読んだ PJA の論文は、Lemma 3 の証明が引く文献ではなかった。したがって、外部の補題の確認は前回から進んでいない。Lemma 3 の証明が引く外部の補題は、[5]（Tohoku 57 (2005)）の Lemma 2 と、[3]（J. London Math. Soc. 66 (2002)）の Lemma 5、6、7。どちらも未読。（Lemma 1 の証明は [5] の Lemma 2、3、4、6 も引くが、Lemma 3 には要らない。）
- 言えるのは前回と同じ範囲：Lemma 3 の文の仮定は $\ell\mid h_n/h_{n-1}$ と $n\ge2\nu-1$ だけで、$p=5$ でも追加の条件はない（Tohoku 2009 の p. 557。Horie–Horie 自身が $p=5$、$f=2$ に使っている、p. 565）。Horie–Horie (2012) も、この Lemma 3 を条件なしの形で引いている（p. 1074）。
- 置き換えを「原典の証明まで確かめた」と言うには、Horie, Tohoku Math. J. 57 (2005), 375–394 の Lemma 2 と、Horie, J. London Math. Soc. 66 (2002), 257–275 の Lemma 5〜7 が要る。それまでは、定理 4.5 と計算を残し、Remark で Lemma 3 を参照する案（前回の案）のままにする。
- 引用として使うこと自体は、査読済みの論文の補題を文のとおりに使うことなので可能。その場合は、ノートの §9（検証）に「Lemma 3 の証明が引く補題は確かめていない」と書く。どちらにするかは利用者の判断。

**Morisawa (2009) と問い 3**

- **扱う範囲。** $p=3$ だけ（$\Omega_n=\mathbb{Q}(2\cos(2\pi/3^{n+1}))$）。
- **Theorem 1（p. 549）。** Horie (2007) の結果として、$\ell\equiv2,4,5,7\pmod9$ なら、すべての $n$ で $\ell\nmid h_n$。
- **Theorem 2（p. 549）。** $\ell\ge5$、$3^s\,\|\,\ell^2-1$ とし、$m_\ell=3s+2+[\log_3(\ell-1)]+[\log_3\frac{\ell-1}{2}]+[\log_3(2s+1+[\log_3(\ell-1)])]$ とおく。$\ell\nmid h_{m_\ell}$ なら、すべての $n$ で $\ell\nmid h_n$。
  - 証明（pp. 550–552）は Sinnott–Washington の有理関数 $f_1(T)$（Lemma 1、Washington の本の p. 387）、次数の比較（Lemma 2）、Washington の本の Theorem 10.8、10.11 による $\ell$ 階数の評価（Lemma 3）、相対類数の上界（式 (1)）。Fukuda–Komatsu (2009) の Theorem 1.2 と同じ組み立て。
- **Corollary 1（p. 550）。** $\ell<10^4$ なら、すべての $n$ で $\ell\nmid h_n$。
- **§3（pp. 552–557）。** Lemma 4（p. 553。Aoki–Fukuda の Lemma 1 の特別な場合：$p\equiv1\pmod{3^{n+1}\ell}$ の素数 $p$ で、円単数 $\xi_n^{e_{\chi,\ell}}$ の $(p-1)/\ell$ 乗が $\bmod\mathfrak{p}$ で $1$ でなければ $|A_{n,\chi}|=1$）。$\ell\equiv\pm1\pmod3$ と $n\le s$、$n\ge s+1$ の 4 通りに分けた Criterion 1〜4（pp. 554–557）。
- **問い 3 の答え（この論文の分）。**
  - $p\ge5$ についての主張はない。定理 A のような主張は $p=3$ についての Corollary 1（$\ell<10^4$）だけ。
  - 方法は、明示的な閾値（Theorem 2）と、閾値までの layer の円単数の判定（Lemma 4、Criterion 1〜4）の 2 段。ノートの「大きい layer」と「小さい layer」（補題 U）と同じ型。ノートの補題 U は Lemma 4 と同じ判定である。
  - ノートの大きい layer の閾値は、この論文の Sinnott–Washington の次数の議論とは違う道（鏡映定理、Stickelberger の定理、$\mathbb{Z}[\zeta_{p-1}]$ の格子）による。
- 記録との関係：2026-11-26 の表の「$p=3$、$\ell<4\cdot10^5$（Morisawa）」と、2026-11-30 の学位論文の項の「$\ell<4\cdot10^5$」は、学位論文（と Acta Arith. 153 (2012)）の値。この Tokyo J. Math. の論文の値は $\ell<10^4$。ノートは \cite{Mo12}（Acta Arith. 2012）と \cite{FKM} を引いていて、この論文は引いていない。

**ノートに入れる変更の案（2026-12-12 の追加。ノートは直していない）**

- §8 の (3)（1227 行付近）の「due to Horie \cite{Ho05} for $p\in\{5,7\}$」は、原典の Proposition 1（p. 42）、Proposition 2（p. 43）と合う。
- §1（171 行）の「Morisawa used it for $p=3$ \cite{Mo12,FKM}」には、Morisawa, Tokyo J. Math. 32 (2009) の Theorem 2 と Lemma 4 を加えられる（Corollary 1 は $\ell<10^4$。Acta Arith. 2012 より前の論文）。
- Remark 4.13：前回の案のうち「Its proof uses lemmas of [Horie 2002] and [Horie 2005]」は、[Horie 2005] を Tohoku Math. J. 57 (2005), 375–394 と特定して書く（同じ年の Proc. Japan Acad. の論文と紛れないように）。

**残る未読の文献（2026-12-12 現在）**

- K. Horie, Ideal class groups of Iwasawa-theoretical abelian extensions over the rational field, J. London Math. Soc. (2) 66 (2002), 257–275。Tohoku 2009 の Lemma 3 の証明が Lemma 5〜7 を引く。
- K. Horie, The ideal class group of the basic $\mathbb{Z}_p$-extension over an imaginary quadratic field, Tohoku Math. J. (2) 57 (2005), 375–394。Tohoku 2009 の Lemma 3 の証明が Lemma 2 を引く。
- K. Horie, Certain primary components of the ideal class group of the $\mathbb{Z}_p$-extension over the rationals, Tohoku Math. J. (2) 59 (2007), 259–291。問い 2（$p=11,13$ の $f\ne p-1$ の類）。
- K. Horie, M. Horie, The narrow class groups of some $\mathbb{Z}_p$-extensions over the rationals, Acta Arith. 135 (2008), 159–180。PJA 2009 の Lemma 2 の証明が Lemma 2 を引く。
- T. Fukuda, K. Komatsu, Weber's class number problem in the cyclotomic $\mathbb{Z}_2$-extension of $\mathbb{Q}$, II, J. Théor. Nombres Bordeaux 22 (2010), 359–368（2026-11-30 に別のセッションが公開 PDF で読んだ記録はある。このセッションでは未読）。
- T. Morisawa, Mahler measure of the Horie unit and Weber's class number problem in the cyclotomic $\mathbb{Z}_3$-extension of $\mathbb{Q}$, Acta Arith. 153 (2012), 35–49（2026-11-30 に学位論文を読んだ記録はある。このセッションでは未読）。
- M. Aoki, T. Fukuda, An algorithm for computing $p$-class groups of abelian number fields, in: ANTS VII, Lecture Notes in Comput. Sci. 4076, Springer, 2006, 56–71（補題 U に当たる判定の元）。

### 追記（2026-12-13）：Horie (2002, JLMS)、Horie (2005, Tohoku)、Horie (2007, Tohoku)

利用者の Dropbox（`/Weberの類数問題/`）の 3 本を、Dropbox の MCP ツール `fetch` で取り出した本文のテキストで読んだ（`download_link` は使っていない。このフォルダのほかのファイルは開いていない）。3 本とも文字の抽出は読める状態だった。数式は文字の抽出なので、添字や分数の形は文脈で読んだ。読めずに補った式はない。PDF も本文のテキストもリポジトリに置かない。

**書誌（各論文の 1 ページ目で確認）**

- K. Horie, Ideal class groups of Iwasawa-theoretical abelian extensions over the rational field, J. London Math. Soc. (2) 66 (2002), 257–275, doi:10.1112/S0024610702003502（受理 2001-02-13、改訂 2001-11-30）。以下 [Ho02]。
- K. Horie, The ideal class group of the basic $\mathbb{Z}_p$-extension over an imaginary quadratic field, Tohoku Math. J. (2) 57 (2005), 375–394（受理 2003-10-14、改訂 2004-11-15）。以下 [Ho05T]。同じ年の Proc. Japan Acad. 81 (2005), 40–43（ノートの \cite{Ho05}）とは別の論文。
- K. Horie, Certain primary components of the ideal class group of the $\mathbb{Z}_p$-extension over the rationals, Tohoku Math. J. (2) 59 (2007), 259–291（受理 2005-12-14、改訂 2006-11-21）。以下 [Ho07]。ノートの \cite{Ho07} の書誌と合う。
- 読んだ範囲：3 本とも全ページのテキストを取り出せた（[Ho07] は 33 ページ）。読んだのは、序文、記号の定義、下に挙げる定理・命題・補題の主張と仮定、[Ho05T] の Lemma 2 の証明、[Ho07] の Proposition 1 の証明と Proposition 2 の証明の前半、文献表。ほかの証明（[Ho07] の Lemma 4〜14 の証明など）は読んでいない。証明を 1 行ずつ確かめることはしていない（3 本とも）。

**問い 1：Tohoku 2009 の Lemma 3 の証明が引く補題**

Tohoku 2009（HH09）での使われ方（2026-12-11 にアップロードされた PDF で再確認）：[5, Lemma 2] = [Ho05T, Lemma 2] を p. 557 で、$F=\mathbb{Q}(\xi_\nu)$ として使う。[3, Lemma 5] = [Ho02, Lemma 5] を p. 558 の式 (5) で、$\mathbb{Z}[\zeta]$（$\zeta=e^{2\pi i/(qp^n)}$）の中で使う。[3, Lemma 6] = [Ho02, Lemma 6] を p. 559 で、法 $qp^{n-\nu}$ の合同類の部分和について使う。[3, Lemma 7] = [Ho02, Lemma 7] を Lemma 2 の証明（pp. 556–557）で使う。

- **[Ho02, Lemma 5]（pp. 267–268）。** 仮定：$u$ は正の整数、$\ell$ は $u$ を割らない素数、$\lambda$ は $\ell$ の Frobenius、$\alpha\in\mathbb{Z}[\zeta_u]$ が $\alpha=\omega^\ell$（$\omega\in\mathbb{Q}(\zeta_u)$）。結論：$\alpha^\lambda\equiv\alpha^\ell\pmod{\ell^2}$。$\ell$ についての条件は $\ell\nmid u$ だけ。HH09 では $u=qp^n$ で、$\ell\ne p$（$p=2$ なら $\ell$ は奇数）なので成り立つ。
- **[Ho02, Lemma 6]（p. 268）。** 仮定：$u$ は整数、$n\ge1$、$\xi$ は 1 の原始 $p^{n+1}$ 乗根、$A$ は整数の有限集合、$\kappa\colon A\to\mathbb{Z}$、$A^*=\{a\in A\mid a\equiv u\pmod{p^n}\}$。結論：(i) $\sum_{a\in A}\kappa(a)\xi^a=0$ なら $\sum_{a\in A^*}\kappa(a)\xi^a=0$。(ii) 同じことが整数 $m$ を法として成り立つ。$\ell$ についての条件はない。§2 の中にあり $p$ は奇素数だが、証明が使うのは $\Phi_{p^{n+1}}(y)\in\mathbb{Z}[y^{p^n}]$ だけ。HH09 は法 $qp^{n-\nu}$（$\nu\ge2$ なら $p^n$ より粗い）で使うが、粗い法の類は細かい法の類の和なので、(ii) からそのまま従う。（[Ho05T] の Lemma 5（p. 383）が同じ内容を一般の $b'<b$ で述べている。）
- **[Ho02, Lemma 7]（pp. 268–269）。** 仮定：$n_1,\dots,n_u$ は 1 より大きい、互いに素な素数冪。$V$ は $\zeta_{2n_1}^{c_1}\cdots\zeta_{2n_u}^{c_u}$（$0\le c_i<n_i$）の集合で、HH09 の $V$（p. 555）と同じ形。$z\colon V\to\mathbb{Z}$ は $\xi\ne1$ で $z(\xi)\ge0$、かつ $\sum z(\xi)\xi=0$。結論：$z\equiv0$。$\ell$ についての条件はない。HH09 の Lemma 2 では $z(1)=\psi(1)-1$（負になりうる）に使うが、$z(1)$ の符号は仮定にないので問題ない。
- **[Ho05T, Lemma 2]（p. 378、証明 pp. 378–381）。** 仮定：$\ell$ は $p$ と異なる素数、$\sigma$ は $\mathrm{Gal}(B_n/\mathbb{Q})$ の生成元、$F$ は $\mathbb{Q}(\xi_n)$（$\xi_n=e^{2\pi i/p^n}$、p. 376）に含まれ、$\mathbb{Q}(\xi_n)/\mathbb{Q}$ での $\ell$ の分解体を含む体。$n$ は固定した正の整数（p. 377）。結論：$\ell\mid h_n/h_{n-1}$ と、「$F$ の $\ell$ の上の素イデアル $\mathfrak{l}$ があって、$\mathfrak{l}\ell^{-1}$ のすべての元 $\alpha$ で $\eta_n^{\alpha_\sigma}$ が $E_n$ の $\ell$ 乗」とが同値。$\ell$ の大きさ、$\ell\nmid p-1$、原始根などの条件はない。$p=2$、$\ell=2$ も含む。証明は同じ論文の Lemma 1（p. 377）と、$h_n$ が $p$ と素であること（Fröhlich、Iwasawa）を使う。HH09 での使い方：$F=\mathbb{Q}(\xi_\nu)$ は $\nu$ の定義から分解体を含み、$\mathbb{Q}(\xi_\nu)\subseteq\mathbb{Q}(\xi_n)$ は $\nu\le n$ から従う（Lemma 3 の仮定 $p^{2\nu}\mid qp^n$ から $n\ge2\nu-1\ge\nu$）。
- 参考：[Ho05T] の Lemma 7（p. 384）は、HH09 の Lemma 3 の前の形（$M$ の代わりに、$V$ から $\{0,\dots,2f\ell\}$（$f=\varphi(p^\nu)$）への写像で定義した $\mu(\ell)$）。[Ho07] の Lemma 8（p. 270）は、$F$ が 2 次体の場合の同じ形の補題（下）。
- **(a) $p=5$ を含むすべての奇素数 $p$ で成り立つか。** 成り立つ。4 つの補題の主張に $p$ の制限はない（[Ho02] の Lemma 6、7 は奇素数 $p$ の節にあり、[Ho05T] の Lemma 2 は任意の素数 $p$）。
- **(b) 隠れた仮定はあるか。** $\ell-1>5^s(5^s-1)$ のような条件、$\ell$ の大きさ、$\ell\nmid p-1$、原始根の条件は、どの補題の主張にもない。$\ell$ についての条件は $\ell\ne p$（[Ho02, Lemma 5] では $\ell\nmid qp^n$ の形）だけ。なお、[Ho02] の Lemma 2（p. 264）、Lemma 8（p. 270）、Theorem 3（p. 263）は $\ell$ が原始根であることを仮定するが、HH09 の Lemma 3 の証明はこれらを引かない。
- **結論。** 「Lemma 3 を確認したうえで引用する」ための材料は、主張と仮定の照合の範囲ではそろった。HH09 の Lemma 3 は、$p=5$ を含むすべての奇素数 $p$、すべての素数 $\ell\ne p$、$n\ge2\nu-1$ で、文のとおりに使える。確かめていないのは、引用された補題の証明の 1 行ごとの正しさ（査読済みの論文の補題として受け入れる範囲）と、HH09 の Lemma 2、3 の証明の 1 行ごとの検算。
- 判断事項 1 への影響：Lemma 3 の引用は可能になったが、2026-12-11 の比較のとおり、$\ell-1\le5^s(5^s-1)$ の 2,939 個の素数のうち 4 個を除いて Lemma 3 の閾値は $n_5(\ell)$ より 1〜10 大きい。置き換えるなら、その分の layer の計算が新たに要る。定理 4.5 とその計算を残すかどうかは、引き続き利用者の判断。

**問い 2：Horie (2007) の内容**

- **扱う場合。** $\ell$ の $P_\infty=\bigcup_u\mathbb{Q}(\zeta_{p^u})$ での分解体 $F$ が 2 次体の場合（序文、p. 259）。$p$ が奇数なら $F=\mathbb{Q}(\sqrt{p^*})$ で、これは「$\ell\equiv q^2\pmod{p^2}$（$q$ は $\bmod p^2$ の原始根）」と同値（p. 260）。ノートの記号では $s=1$ かつ $f=(p-1)/2$。$p=2$ では $\ell\equiv3,5\pmod8$。
- **Theorem 1（p. 262）。** 奇素数 $p$、$F=\mathbb{Q}(\sqrt{p^*})$。$\ell\ge\Delta((p-1)\varphi(p-1)\Lambda)^2(1+\log\Lambda/(\Lambda-1))^2/(4(\log2)^2\sqrt p)$ なら $B_\infty$ の $\ell$ 類群は自明（$\Delta$、$\Lambda$ は p. 262 で $p$ だけから定義）。
- **Proposition 1（p. 274）。** 同じ仮定で、より良い限界：$n_0$ を p. 274 の不等式をみたす最大の正の整数とし、$\ell\ge\frac{\Delta}{\sqrt p}\bigl(\frac{(p-1)((n_0+1)\log p-\log\pi+\pi^2/(2p^4))}{4\log2}\bigr)^2$ なら自明。証明は Lemma 6（p. 267：$\ell\mid h_n/h_{n-1}$ なら $\ell$ は $n$ の式で上から抑えられる）と Lemma 8（p. 270：$\ell\mid h_n/h_{n-1}$ なら $M\ge p^n$。$M$ は p. 268 で、$V$ から $\{0,\dots,(p+3)\ell/2\}$ への写像で定義）と、$M\le((p-1)(p+3)\ell/4-1)^{\varphi(p-1)}$（p. 274）。
  - Lemma 8 は HH09 の Lemma 3 の $\nu=1$、$f=(p-1)/2$ の場合にあたる（$|S^*|=p+1-f=(p+3)/2$ は HH12 の Lemma 4 と合う）。HH09 は p. 565、p. 568 で「Lemma 3（または [6, Lemma 8]）」と両方を引き、有限個の残りの範囲を [6, Lemma 6] で出している。
- **私の計算（浮動小数点。上の式を、読んだとおりに入れたもの。独立な確認はしていない）。** Proposition 1 の限界：$p=5$ で $n_0=15$、約 $3.09\cdot10^4$。$p=7$ で $n_0=13$、約 $4.46\cdot10^4$。$p=11$ で $n_0=29$、約 $1.63\cdot10^6$。$p=13$ で $n_0=30$、約 $7.18\cdot10^6$。Theorem 1 の限界はそれぞれ約 $4.77\cdot10^4$、$7.31\cdot10^4$、$2.36\cdot10^6$、$1.005\cdot10^7$。照合：Lemma 6 の式に $p=5$、$n=14$ と $p=7$、$n=13$ を入れると約 27011、約 44554 で、HH09 の有限の範囲 $\ell\le26959$（p. 565）、$\ell\le44543$（p. 568）と合う（その直下の該当する素数）。$p=3$ では Lemma 6 と Lemma 8 から $(\ell,n)$ が 5 組に絞られる（p. 278）のとも合う。
- **Theorem 2（p. 275）と Proposition 2（p. 277）。** $p=3$、$\ell\equiv2,4,5,7\pmod9$ なら、すべての $n$ で $\ell$ は $\mathbb{Q}(\zeta_{3^n})$ の類数を割らない（Theorem 2）。Proposition 2 は $B_\infty$ の $\ell$ 類群が自明という形。$\ell\equiv2,5$（原始根）は [Ho02, Lemma 10] による。$\ell\equiv4,7$（$F=\mathbb{Q}(\sqrt{-3})$）は、Lemma 6 と Lemma 8 で $(\ell,n)\in\{(7,2),(13,2),(13,3),(31,4),(43,4)\}$ に絞り、Lemma 4、Lemma 10（p. 276）などで 1 組ずつ除く（pp. 277–280）。Morisawa (2009) の Theorem 1 が引くのはこの結果。
- **Theorem 3（p. 280）と Proposition 3（p. 289）。** $p=2$、$\ell\equiv3,5\pmod8$ なら、すべての $u$ で $\ell$ は $\mathbb{Q}(\zeta_{2^u})$ の類数を割らない。
- **問い 2 の答え。** ノートの定理 B の (3)、(4) のうち、$p=11$ で $f=5$、$p=13$ で $f=6$（どちらも $s=1$、$f=(p-1)/2$）は、[Ho07] の Theorem 1 と Proposition 1 が、$\ell$ が明示的な限界（上の計算で約 $1.63\cdot10^6$、約 $7.18\cdot10^6$）以上の場合を扱う。限界より下の $\ell$ は [Ho07] にはない。$p=11$ で $f=2$（$[F:\mathbb{Q}]=5$）、$p=13$ で $f=3,4$（$[F:\mathbb{Q}]=4,3$）の結果は [Ho07] にない（2 次体の場合と $p=2,3$ だけを扱う）。
- **ノートの定理 B、§8 との関係。** §8 の証明は Morisawa–Okazaki の Theorem A（$G(11,1,5)=189.3$、$G(13,1,6)=304.7$）と定理 A を使う。[Ho07] の限界はこれより大きいので、§8 の証明を変える必要はない。[Ho07] は、$f=(p-1)/2$ の類の大きい $\ell$ についての、より早い（2007 年の）文献になる。
- **$p=5,7$、$s=1$ の「既知」の典拠として。** ノート §9 が既知とする $p\in\{5,7\}$、$s=1$、$f=(p-1)/2$ の類について、[Ho07] は大きい $\ell$（約 $3.1\cdot10^4$ 以上、約 $4.5\cdot10^4$ 以上）だけを扱い、残りは HH09 の Theorem 2、3 の証明が [Ho07] の Lemma 6、8、10 を引きながら片づけている（pp. 565–568）。したがって典拠は HH09 の Theorems 2、3 のままが正しく、[Ho07] だけを典拠にするのは不適切。[Ho07] は補助的に添える程度。$s=1$ の他の $f$（$p=5$ の $f=1$、$p=7$ の $f=1,2$）は [Ho07] にない。

**[Ho05T] の Theorem 1 について（問いの外だが §9 に関係する）**

- **Theorem 1（p. 375）。** $q=p$（$p$ 奇数）、$\nu\ge1$、$f=\varphi(p^\nu)$、$M$ は p. 375 の式（$p$ と $\nu$ だけで決まる）。$H$ を $B_\infty$ の $p^{2\nu-1}/q$ 次の部分体の類数とする。$\ell^{\varphi(q)}\not\equiv1\pmod{qp^\nu}$、$\ell\nmid H$、$\ell\ge M^f$ なら $B_\infty$ の $\ell$ 類群は自明。
- $\nu=1$ なら条件は $s=1$（$f$ は任意）、$H=1$。$\nu=2$ なら $s\le2$ で、$H=h(k_{p^2})$。私の計算（浮動小数点、独立な確認なし）では $M^f$ はおよそ、$\nu=1$ で $p=5$：$10^{15}$、$p=7$：$10^{27}$、$p=11$：$10^{60}$、$p=13$：$10^{76}$。$\nu=2$ で $p=5$：$10^{134}$、$p=7$：$10^{366}$。
- したがって、ノートの定理 B のどの類でも、$\ell$ が非常に大きい部分は 2005 年から知られている（$p=7$、$s=2$ では $\ell\nmid h(k_{49})$ も要る）。ノートで新しいのは、類の中の全部の $\ell$ についての主張である。§9 の「文献に見つからなかった」の文は、この意味に限定して書くのがよい。

**ノートに入れる変更の案（2026-12-13 の追加。対象は `weekend/lindiv-v4` の 27250c5 の `paper/lindiv.tex` と `paper/lindiv_ja.tex`。ノートは直していない）**

- 文献表：次の 2 本を加える。K. Horie, Ideal class groups of Iwasawa-theoretical abelian extensions over the rational field, J. London Math. Soc. (2) 66 (2002), 257–275。K. Horie, The ideal class group of the basic $\mathbb{Z}_p$-extension over an imaginary quadratic field, Tohoku Math. J. (2) 57 (2005), 375–394（キーは \cite{Ho05} と紛れないもの、たとえば Ho02、Ho05b）。
- 定理 4.5（thm:large5prime）の直後の文（英語版 563 行、日本語版 580 行）：「The statement of Lemma~3 of \cite{HH09} contains no assumption like …」を、「Neither Lemma~3 of \cite{HH09} nor the lemmas used in its proof (\cite[Lemmas~5--7]{Ho02}, \cite[Lemma~2]{Ho05b}) contain an assumption like $\ell-1>5^s(5^s-1)$」に変える。後半（4 個を除いて大きい限界を与える）はそのまま。
- Remark 4.17（rem:HH、英語版 855 行〜）：
  - 1 文目の後に、「The proof of their lemma uses \cite[Lemma~2]{Ho05b} and \cite[Lemmas~5, 6, and~7]{Ho02}. We checked that the statements of these lemmas contain no condition on $\ell$ other than $\ell\ne p$, and no condition on $p$. We did not check their proofs line by line.」を加える。
  - $s=1$ の文の後に、「If $s=1$ and $f=(p-1)/2$, their lemma is \cite[Lemma~8]{Ho07}; see \cite[p.~565]{HH09}.」を加えてもよい。
  - 「Hence \cref{thm:A,thm:B} do not depend on the lemma of Horie and Horie.」はそのまま正しい。
- §8（sec:classes）：変更は不要。[Ho07] の Proposition 1 の限界は表 tab:G の値より大きく、証明には使わない。§9 で触れれば足りる。
- §9（sec:literature）の (3)：
  - 「We have not read \cite{Ho07}, which may contain such results.」（英語版 1284 行、日本語版 1311 行）を削り、次の趣旨に替える：「For $s=1$ and $f=(p-1)/2$, Horie \cite[Theorem~1 and Proposition~1]{Ho07} proves the conclusion for every odd prime $p$ and every prime $\ell$ above an explicit bound; for $p=11$ and $p=13$ this bound is about $1.7\cdot10^6$ and $7.2\cdot10^6$. For $p\in\{5,7\}$, Horie and Horie \cite[Theorems~2 and~3]{HH09} treat the remaining primes. \cite{Ho07} contains no result for $p=11$, $f=2$, or for $p=13$, $f\in\{3,4\}$.」（限界の値はこちらの計算なので、載せるなら「our computation from the formula in \cite[p.~274]{Ho07}」と書く。）
  - 「For $p\in\{11,13\}$ and $f\ne p-1$, we do not know whether the conclusion is known.」を、「For $p=11$, $f=2$, and for $p=13$, $f\in\{3,4\}$, we did not find the conclusion in the literature; for $f=(p-1)/2$ it was known for $\ell$ above the bound of \cite{Ho07}.」の趣旨に変える。
  - 「We did not find the following cases in the literature」の前に、「For every class in \cref{thm:B}, the conclusion for $\ell$ larger than an explicit (very large) bound follows from \cite[Theorem~1]{Ho05b} and from \cref{thm:MO}. We mean the conclusion for all $\ell$ in the class.」の趣旨を加える。
  - $p=2,3$ について同じ型の結果として、\cite[Theorems~2 and~3]{Ho07}（$p=3$、$\ell\equiv2,4,5,7\pmod9$。$p=2$、$\ell\equiv3,5\pmod8$）を挙げてもよい。
  - $p\in\{5,7\}$、$s=1$、$f=(p-1)/2$ の典拠は \cite[Theorems~2 and~3]{HH09} のままでよい（上の問い 2 の最後の項）。
- §1 の「Some cases of \cref{thm:B} were known before」と「the cases of \cref{thm:B} that are listed in \cref{sec:literature}」は、§9 を上のように直せば、そのままでよい。

**残る未読の文献（2026-12-13 現在）**

- K. Horie, M. Horie, The narrow class groups of some $\mathbb{Z}_p$-extensions over the rationals, Acta Arith. 135 (2008), 159–180。PJA 2009 の Lemma 2 の証明が Lemma 2 を引く。
- T. Fukuda, K. Komatsu, Weber's class number problem in the cyclotomic $\mathbb{Z}_2$-extension of $\mathbb{Q}$, II, J. Théor. Nombres Bordeaux 22 (2010), 359–368（2026-11-30 に別のセッションが読んだ記録はある。このセッションでは未読）。
- T. Morisawa, Mahler measure of the Horie unit and Weber's class number problem in the cyclotomic $\mathbb{Z}_3$-extension of $\mathbb{Q}$, Acta Arith. 153 (2012), 35–49（学位論文を読んだ記録はある。このセッションでは未読）。
- M. Aoki, T. Fukuda, An algorithm for computing $p$-class groups of abelian number fields, ANTS VII, LNCS 4076 (2006), 56–71。
- K. Horie, Primary components of the ideal class group of an Iwasawa-theoretical abelian number field, J. Math. Soc. Japan 59 (2007), 811–824（HH09 の文献 [7]。ノートの議論に直接は要らない）。
- [Ho02] と [Ho05T] は、上に挙げた箇所以外の証明を読んでいない。

## 追記（2026-12-24）：原典との照合と先行結果の検索

利用者の指示で、引用している主張を原典と照合し、12 個の体の類数の先行結果を検索した。記録は別のファイルにある。

- `docs/literature_originals_2026-12-24.md`：原典との照合（Grantham–Smith、Masley 1978、Gras、Yoshizaki、Miller の arXiv 版は全文。Friedman 1989、Ichimura–Nakajima、Coates、Fukuda–Komatsu III、Neukirch は届かず、zbMATH のレビューなどによる）。
- `docs/literature_search_2026-12-24.md`：先行結果の検索（zbMATH Open、arXiv、GitHub、HAL）。MathSciNet は届かない。

この文書の前の記述のうち、今回の照合で改めるべき点：

- 70 行の表の「$k_{2^7}$：GRH、Miller」：無条件の証明が Grantham–Smith (arXiv:2612.04342v1, Theorem 1.1) にある。
- 134〜135 行（$k_{3^3}$ の典拠は Masley 1978 ではない）：Masley の Table 2（p. 314）に導手 81、次数 27 の行があり、$h=1$ とある。Theorem 3.2 の文面は導手 70 未満だが、表は 100 未満の素数冪の導手を扱う。
- Gras の文献（265 行など「Gras の概説 (HAL hal-02935539)」）：出版版は G. Gras, Tate–Shafarevich groups in the cyclotomic $\hat{\mathbb{Z}}$-extension and Weber's class number problem, J. Number Theory 228 (2021), 219–252（Dropbox の PDF で題名と §1.1 を確認）。
- 吉崎の概説：Hyuga Yoshizaki, Weber's class number problem and its variants, arXiv:2211.15201、Springer Proc. Math. Stat. 456 (2025), 363–379。数体については $p=2$ だけを扱う。

### 追記（2026-12-24 の続き）：Dropbox の本で確かめた引用

利用者の Dropbox にある本の PDF で、次の引用を確かめた（`get_files` で取り、`pdftotext` で該当のページを読んだ）。

- **Neukirch, Algebraic Number Theory, Chapter VII.** 部分ゼータ関数の関数等式は **Theorem (5.9)**（p. 465）：$Z(\mathfrak{K},s)=Z_\infty(s)\zeta(\mathfrak{K},s)$、$Z_\infty(s)=|d_K|^{s/2}\pi^{-ns/2}\Gamma_K(s/2)$ は $\mathbb{C}\setminus\{0,1\}$ に解析接続され、$Z(\mathfrak{K},s)=Z(\mathfrak{K}',1-s)$、ここで $\mathfrak{K}\mathfrak{K}'=[\mathfrak{d}]$。$s=0$ と $s=1$ の極は 1 位で、留数は $-\frac{2^r}{w}R$ と $\frac{2^r}{w}R$。ノートが引いていた **Corollary (5.11)**（p. 467）は Dedekind ゼータ関数そのものについての主張で、引用の番号が誤りだった。`paper/k53.tex`、`k125.tex`、`class_number_one.tex` と日本語版を Theorem 5.9 に直し、相手の類を $\mathfrak{d}\mathfrak{a}^{-1}$ の類と書き直した（`docs/audit_k125_note.md` の C17、`docs/audit_k125_note_v3.md` の C6 の件）。総実で $w=2$ のとき留数は $2^{d-1}R$ で、ノートの証明と合う。
- **Washington, Introduction to Cyclotomic Fields (2nd ed.).** Theorem 4.9（p. 38 付近）：偶指標 $\chi\ne1$ について $L(1,\chi)=-\frac{\tau(\chi)}{f}\sum_{a=1}^{f}\bar\chi(a)\log|1-\zeta_f^a|$。Theorem 10.4 (b)：$L/\mathbb{Q}$ が Galois で $\mathrm{Gal}(L/\mathbb{Q})$ が $p$ 群、分岐する有限素点が高々 1 個なら $p\nmid h_L$。どちらもノートの使い方と合う。
- Dropbox で見つからなかったもの（検索した語）：Friedman 1989、Ichimura–Nakajima 2010、Fukuda–Komatsu III (2011)、Coates 2012。
- 同じ日に、Masley の系 2.15 の言い方（「van der Linden の帰結で、Masley の系の一般形」→「Masley の系 2.15。van der Linden も参照」）を `paper/k49_k81.tex`、`k125.tex` と日本語版で直した（旧稿 `paper/k49.tex` は直していない）。
