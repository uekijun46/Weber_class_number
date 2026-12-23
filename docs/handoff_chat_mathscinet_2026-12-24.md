# chat への引き継ぎ：MathSciNet での確認と原典 3 本（2026-12-24）

この文書は、VPN につないだ利用者の Mac で動く chat に、文献の確認の残りを頼むためのものである。chat がリポジトリを見られなくても読めるように、必要なことを全部ここに書いた。書いたのはクラウドで動く Claude Code のセッションで、そこからは MathSciNet と出版社のサイトに購読者として入れなかった。

- リポジトリ：`https://github.com/uekijun46/weber_class_number`（公開）。ブランチ `lit/mathscinet`。
- この文書：`https://raw.githubusercontent.com/uekijun46/weber_class_number/lit/mathscinet/docs/handoff_chat_mathscinet_2026-12-24.md`
- これまでの記録（同じブランチの `docs/`）：
  - `literature_mathscinet_2026-12.md`：今回のセッションの記録（MathSciNet に入れなかった経過、arXiv、Friedman 1989 の照合）。
  - `literature_search_2026-12-24.md`：zbMATH Open、arXiv、GitHub での先行結果の検索。
  - `literature_originals_2026-12-24.md`：原典との照合（届かなかった原典は zbMATH のレビューなどによる）。
  - `mathscinet_request_2026-12-24.md`：もとの依頼。
  - URL は `https://raw.githubusercontent.com/uekijun46/weber_class_number/lit/mathscinet/docs/` にファイル名を続ける。

## 0. 規則

- 返答と文書は日本語。
- 記号：$k_m$ は $\mathbb{Q}$ の円分 $\hat{\mathbb{Z}}$ 拡大の $m$ 次の部分体（$k_{p^n}=\mathbb{B}_{p,n}$）。$k_p$ の導手は $p^2$、$k_{7^2}$ の導手は 343、$k_{5^3}$ の導手は 625、$k_{3^4}=\mathbb{Q}(\zeta_{243})^+$。
- 「層」と書かず layer と書く。数体は「4 個の体」と数える。造語を避ける。
- 確かめていないことを確かめたと書かない。記憶で書かず、実際に開いたページに基づくことだけを書く。
- 認証を回避する方法は試さない。入れなければ、表示された内容を報告して止める。

## 1. 今の状態

統合ノート `paper/class_number_one.tex` は、$m\in\{23,29,31,37,41,43,47,7^2,53,59,3^4,5^3\}$ の 12 個の体について $h(k_m)=1$ を GRH なしで主張し、そのうち $m\in\{37,41,43,47,7^2,53,59,5^3\}$ では「$h(k_m)$ は GRH のもとでも知られていなかった」と書いている。

| 確認の場所 | 状態 |
|---|---|
| zbMATH Open、arXiv、GitHub | 2026-12-23（UTC）に検索済み。$37,41,43,47,7^2,53,59,5^3$ は何も見つからず。$3^4$ は GRH のもとの証明（van der Linden 1982）と Grantham–Smith の予告。$23$ は Chakkour の GitHub のリポジトリ（論文はない）。$29,31$ は GRH のもとの証明（Miller 2015） |
| MathSciNet | 2026-11 に $7^2,37,41,43$ だけ確認済み。**$47,53,59,5^3$（導手 2209、2809、3481、625）は未確認** |
| Grantham–Smith (arXiv:2612.04342) の後続の原稿 | arXiv には出ていない（2026-12-23、v1 のまま）。MathSciNet では未確認 |
| Friedman, Invent. Math. 98 (1989) | **済み**。GDZ の公開 PDF で Theorem A（p. 599）と Theorem 2.1（p. 602）を読んで照合した。chat で行う必要はない |
| Ichimura–Nakajima 2010、Fukuda–Komatsu III 2011、Coates 2012 | **原典は未入手**。zbMATH のレビューなどで間接に照合しただけ |

クラウドのセッションで起きたこと（参考）：MathSciNet は検索を所属機関の認証の画面（`connect.liblynx.com/wayf/…`）へ回した。Springer は `idp.springer.com` へ回した。World Scientific は Cloudflare の確認の画面を返した。

## 2. 頼むこと 1：MathSciNet

`https://mathscinet.ams.org/mathscinet/` に、この Mac のブラウザで入る（大学の VPN の IP で認証されるはず）。

1. 次の論文を引用している文献（「Citations」の「From References」と「From Reviews」）のうち、2014 年以降のものの題名とレビューを見る：
   Miller, J. Number Theory 150 (2015)（MR3304606）、Miller, Acta Arith. 164 (2014)、Miller, LMS J. Comput. Math. 17 (2014)、van der Linden, Math. Comp. 39 (1982)（MR0669662）、Masley, Compositio Math. 37 (1978)（MR0511747）、Coates 2012（MR2908059）、Fukuda–Komatsu III（MR2835816）、Fukuda–Komatsu–Morisawa 2014（MR3586814）、Morisawa–Okazaki 2013（MR3079288）、同 2016（MR3610699）、Horie–Horie 2009（MR2598249）、Ichimura–Nakajima 2010、Gras, J. Number Theory 228 (2021)。
2. 検索（Anywhere、2014 年以降）：「cyclotomic Z_p-extension」と「class number」、「Weber's class number problem」、「class number one」と「real cyclotomic」、「Friedman」と「regulator」と「class number」。MSC 11R29 かつ 11R18 の 2020〜2026 年。
3. 著者：Miller, John C.、Grantham, Jon、Smith, Michael J.、Fukuda, Takashi、Komatsu, Keiichi、Morisawa, Takayuki、Gras, Georges、Yoshizaki, Hyuga。
4. Grantham–Smith が Section 4 で予告した後続の原稿が出ていないか。予告の原文：「In a manuscript that we are preparing, as of this writing, we have checked or determined the class number of every such field with degree less than 128 or degree less than 512 with Galois group of exponent up to 32.」（such field は maximal real cyclotomic fields）。

見るもの：$m\in\{47,53,59,5^3\}$ の $h(k_m)$ を、GRH のもとでも無条件でも、決めたか上から抑えた文献があるか。あわせて $3^4,7^2,23,29,31,37,41,43$ の 2026-11 以降の新着。

記録するもの：検索式、件数、該当したものの MR 番号と題名とレビューの要点、該当なしならその旨、日付。

## 3. 頼むこと 2：原典 3 本

出版社のサイトで PDF を取り、決め手になる文を、ページと定理の番号つきで引用する。ノートの記述（下の引用）と違う点があれば挙げる。ノートそのものは変えない。

### 3.1 Ichimura–Nakajima

H. Ichimura, S. Nakajima, On the 2-part of the ideal class group of the cyclotomic $\mathbb{Z}_p$-extension over the rationals, Abh. Math. Semin. Univ. Hambg. 80 (2010), 175–182。DOI `10.1007/s12188-010-0036-x`（zbMATH Zbl 1222.11126 のページのリンクによる）。

確かめること：「$p<500$ なら $\mathbb{Q}$ の円分 $\mathbb{Z}_p$ 拡大の類群の 2 部分は自明」という主張の文面と番号。$p$ の範囲（500 未満か、以下か、奇素数だけか）、主張がすべての layer についてのものか、極限の体についてのものか。

ノートの記述：

- `paper/class_number_one.tex` 801 行：「For $m \in \{31, 43\}$, the class number $h(k_m)$ is odd: Ichimura and Nakajima \cite{IN10} proved that the $2$-part of the class group of the cyclotomic $\mathbb{Z}_p$-extension of $\mathbb{Q}$ is trivial if $p < 500$, the class group of this extension is the direct limit of the class groups of the fields $k_{p^j}$, and the map from the $2$-part of the class group of $k_p$ to that of $k_{p^j}$ is injective for every $j$, since its composite with the norm map is multiplication by $p^{j-1}$.」
- `paper/first_layers.tex` 167–176 行：命題「Ichimura and Nakajima」（「If $p < 500$, then $h(K)$ is odd.」、$K=k_p$）。証明の 1 文目：「Ichimura and Nakajima \cite{IN10} proved that the $2$-part of the ideal class group of the cyclotomic $\mathbb{Z}_p$-extension $k_{p^\infty}$ of $\mathbb{Q}$ is trivial if $p < 500$.」

間接の照合：Miller（arXiv:1410.2921v4）の Theorem 1.7「(Ichimura, Nakajima). For all positive integers $n$ and primes $p<500$, the class number of $\mathbb{B}_{p,n}$ is odd.」。

### 3.2 Fukuda–Komatsu III

T. Fukuda, K. Komatsu, Weber's class number problem in the cyclotomic $\mathbb{Z}_2$-extension of $\mathbb{Q}$, III, Int. J. Number Theory 7 (2011), 1627–1635。DOI `10.1142/S1793042111004782`（zbMATH Zbl 1226.11119 のページのリンクによる）。

確かめること：Corollary 1.2 の文面（$10^9$ 未満のすべての素数 $\ell$ がどの $n\ge1$ でも $h(k_{2^n})$ を割らない、という形か。除外される素数があるか）。

ノートの記述：

- `paper/k49_k81.tex` 55 行：「For a fixed prime number $\ell$, the question whether $\ell$ divides $h(k_{p^n})$ for some $n$ has been studied by Horie and Horie \cite{HH09}, Fukuda and Komatsu \cite{FK11}, Morisawa and Okazaki \cite{MO13}, and Fukuda, Komatsu, and Morisawa \cite{FKM14}, among others.」
- `paper/k125.tex` 757 行：「The criterion with cyclotomic units is of the type used by Fukuda and Komatsu \cite{FK3} and by Morisawa \cite{Mo12}; we use it in the form of \cite[Lemma 2.2]{lindiv}.」
- 統合ノートはこの論文を引いていない。Grantham–Smith が Corollary 1.2 を使っている（「Corollary 1.2 of [7] rules out every possible prime divisor of $h_K$」、$h_K<10^9$ を示したあと）。

間接の照合：Yoshizaki（arXiv:2211.15201v1）の Theorem 2.3「([FK11, Corollary 1.2]). If a prime number $l$ satisfies $l<10^9$, then we have $l\nmid h(\mathbb{B}_n)$ for all $n\ge1$.」。`docs/literature.md` には、2026-11-30 に別のセッションが VPN 経由でこの論文の本文を読んだ記録がある（閾値 $m(2,\ell)=2s+\lfloor\frac12\log_2(\ell-1)\rfloor-2$）が、Corollary 1.2 の文面の引用は記録にない。

### 3.3 Coates

J. Coates, The enigmatic Tate–Shafarevich group, in: Fifth International Congress of Chinese Mathematicians, AMS/IP Stud. Adv. Math. 51, Amer. Math. Soc., Providence, RI, 2012, pp. 43–50（MR2908059、Zbl 1268.11088）。

確かめること：(i) $\mathbb{B}_{p,n}$ の類数についての問いの文面と場所（zbMATH のレビューと Gras によれば Section 3）。問いが素数冪次の layer だけについてか、合成数次の layer も含むか。「すべて類数 1 か」という形か。(ii) $p=17,19,23$ の GRH のもとの結果についての記述（誰の結果として、どの仮定で）。

ノートの記述：

- `paper/class_number_one.tex` 42 行：「Coates \cite{Co12} asked whether $h(k_{p^n}) = 1$ holds for every prime number $p$ and every positive integer $n$.」
- 同 48 行：「Under the generalized Riemann hypothesis, the equality was known in addition for $p^n \in \{2^7, 3^4, 23, 29, 31\}$; see \cite[Table 1 and Table 2]{Mi15b}, \cite[Theorem 2]{vdL82}, and \cite{Co12}.」（[Co12] は $p=23$ の典拠として引いている。）
- `paper/k49_k81.tex` 45 行（42 行と同じ文）、54 行（「these results are due to Weber, Cohn, Bauer, Masley, van der Linden, Coates, Liang, Mihăilescu, and Miller」）。

間接の照合：Miller（arXiv:1410.2921v4）の Table 1「$\mathbb{B}_{17,1}$, $\mathbb{B}_{19,1}$, $\mathbb{B}_{23,1}$　1 (under GRH)　Coates, Liang, Mihăilescu (2012)」、p. 2「Coates [3] posed the following natural question: Do all $\mathbb{B}_{p,n}$ have class number 1?」。

## 4. 結果の置き場所

- PDF：Dropbox のフォルダ「Weberの類数問題」（Dropbox の直下）に、`IchimuraNakajima2010AbhHamburg.pdf`、`FukudaKomatsu2011IJNT.pdf`、`Coates2012ICCM.pdf` の名前で置く。リポジトリには入れない。Friedman の PDF（`Friedman1989Invent.pdf`）は、クラウドのセッションから Dropbox へ送れなかったので、利用者が置く。
- 記録：同じフォルダに、テキストのファイル `mathscinet_2026-12.md` として置く（結論を先に、次に検索の記録、原典の引用、届かなかったもの）。クラウドのセッションは Dropbox のファイルを読めるので、そこから `docs/literature_mathscinet_2026-12.md` に追記する。
- 最後に、(a) 12 個の体のうち先行結果が見つかったものがあるか、(b) 3 本の原典の引用とノートとの相違、(c) できなかったこと、を短く報告する。

## 5. 参考：Friedman 1989 の照合の結果（済み）

- Theorem A は p. 599 の式 (1.1)。番号も正規化もノートの引用と合う。
- ノートが「核を取り替えた変形」「Friedman の恒等式を一般化した族」と呼ぶ命題は、同じ論文の Theorem 2.1（p. 602）で $P(s)=(2s-1)\psi(s)$ と置いた特別な場合である。ノートの帰属の書き方は、まだ直していない。
- 詳しくは `docs/literature_mathscinet_2026-12.md` の §4.1。
