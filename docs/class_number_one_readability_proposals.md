# 統合ノートの読みやすさについての改訂案（2026-12-25）

対象は `paper/class_number_one.tex`（cc8133e、20 ページ、約 1 万語）。数学の内容は変えない。案だけで、まだ何も直していない。

## 0. 想定する読み手と、そのときの気持ち

| 読み手 | 最初に知りたいこと | 不安に思うこと |
|---|---|---|
| Weber の類数問題の専門家 | どの体が新しいか。Miller、Grantham–Smith との関係 | 自分の知っている結果と重なっていないか |
| 計算数論の人 | 何を計算機で確かめたか。自分で再現できるか | 浮動小数、GRH を内部で使うソフト、検証の抜け |
| AI を使った証明に慎重な人、査読者 | 誰が何を確かめたか | 文章はもっともらしいが、検証の実体が見えないこと |
| 通りすがりの数論の人 | 1 ページ目で結果と要点 | 記号と場合分けが多くて追えないこと |

どの読み手も、1 ページ目で読むかどうかを決め、表を先に見て、証明は必要な体のところだけを拾う。今の稿は、内容はそろっているが、(i) 1 ページ目が但し書きで重い、(ii) 信頼の根拠が第 8 節の文章に埋もれている、(iii) 作業の経過の跡が本文に残っている、の 3 点で損をしている。

## A. 1 ページ目（読むかどうかが決まる場所）

**A1. 概要は、なじみのある言葉で結果から始める。** $k_m$ と $\hat{\mathbb{Z}}$ 拡大の定義から入ると、結果に着くまでに 1 文かかる。新しさの内訳も入れる。案：

> We prove that the $n$-th layer of the cyclotomic $\mathbb{Z}_p$-extension of $\mathbb{Q}$ has class number $1$ for $p^n \in \{23, 29, 31, 37, 41, 43, 47, 7^2, 53, 59, 3^4, 5^3\}$. The proofs do not assume the generalized Riemann hypothesis. For eight of these twelve fields, the class number was not known before, even under this hypothesis. Together with the known results, every layer of degree at most $59$ has class number $1$. Each proof has three steps: (以下は今のまま)

**A2. 既知の結果の段落を表にする。** 今は 16 個の $p^n$ の集合、6 人の名前、7 個の引用が 1 文に並び、誰が何をしたかが読み取れない。次の形の表 1 枚で、読み手は 5 秒で結果の位置が分かる。

| $p$ | 仮定なしで既知 | GRH のもとで既知 | このノート |
|---|---|---|---|
| 2 | $2,\dots,2^6$、$2^7$ [GS26] | | |
| 3 | $3,3^2,3^3$ | $3^4$ | $3^4$ |
| 5 | $5,5^2$ | | $5^3$ |
| 7 | $7$ | | $7^2$ |
| 11〜19 | $11,13,17,19$ | | |
| 23, 29, 31 | | $23,29,31$ | $23,29,31$ |
| 37〜59 | | | $37,41,43,47,53,59$ |

**A3. 定理の直後は、新しさを 1 段落で言い切る。但し書きは後ろへ。** 今は定理の直後に、Liu の ERH、Chakkour、「to our knowledge」、Grantham–Smith の予告が続き、読み手は方法を知る前に留保を 5 個読む。定理の直後は「4 個は GRH を外した。8 個は GRH のもとでも新しい」だけにする。留保は序の最後に小節「Relation to other work」としてまとめる。「to our knowledge」は 3 回出るので 1 回にする。

**A4. 「The methods of this note are known.」の置き方。** 正直な文だが、方法の説明の最初に置くと、読み手は「では何を読めばよいのか」と思う。主張は変えずに、障害とその越え方の順に書く。案：

> The ingredients of the proofs are known. The inequality of Miller requires that all split primes below a bound are settled. We reach this bound for $m \in \{23, 29, 7^2, 3^4\}$; for $m \ge 31$, it is about $10^{11}$ or more. For the other eight fields, we combine three known tools so that far fewer prime ideals suffice: (1) the factorizations of many elements are used jointly, as vectors over $\mathbb{Z}[e^{2\pi i/m}]$; (2) the bound comes from an identity of Friedman, as in the work of Grantham and Smith; (3) the remaining prime numbers $\ell$ are excluded with cyclotomic units.

今の「The amount of computation grows quickly with $m$.」の段落（表 1 の後）の内容をここに移す形になる。

**A5.（任意）要点を 1 つ目立たせる。** 命題 4.8 の「指数が $p$ の冪なら岩澤の定理で十分」は、この方法の気の利いた点で、$m=31$ で実際に使っている。序の第 1 段の説明に 1 文入れると、専門家の目に留まる。

## B. 信頼（計算機と AI による証明への不安に先に答える）

**B1. 「計算機が確かめること」を序に 1 段落で書く。** 定理は、体ごとに 3 個の有限の主張（命題 4.4 または 4.11、命題 5.2 または 5.6、命題 6.4）に帰着し、それぞれを検証器が厳密な演算で確かめる、という見取り図。今はこれが第 4〜6 節の証明の中に散っている。

**B2. 第 8 節の「Status of the verification」を表にする。** 今の文章（「many quantities … but not all: for $m\in\{53,59\}$ …; for $m=59$ …; for $m\le47$ …」）は、正確だが読み取りにくく、読み手は「結局どこが弱いのか」を自分で整理することになる。行を主張、列を「検証器」「別の実装で計算し直した範囲」「記録による範囲」にした表なら、弱いところも含めて一目で分かり、かえって信頼される。

**B3. いちばん小さい例を 1 個、全部見せる。** 例がない。定義 4.1（関係式）と定義 4.7（許容的な元とそのベクトル）は、例が 1 個あれば半分の時間で読める。候補：$k_{23}$ の関係式 1 個（$\alpha$、ノルムの素因数分解、どの素数が解決済みになるか）と、$m=31$ の元 1 個についての $J_q(\alpha)$ と $v(\alpha)$。数値は証明書から取る。

**B4. 再現の手順と時間を書く。** 「$k_{23}$ の検証はノート PC で何分」「$m=59$ の行列式は何コア時間」。読み手は、自分で確かめられる範囲を知ると安心する。数は記録（`RESULT.md`）から取れる範囲で。

## C. 迷わないために

**C1. 2 つのグループに名前を付けて、最後まで同じ名前で呼ぶ。** 今は「the first four fields」「$m\in\{23,29,7^2,3^4\}$」「the other fields」「the eight fields of Table 2」が混じる。序で一度だけ、たとえば「Case I：$m\in\{23,29,7^2,3^4\}$、Case II：残りの 8 個」と決める。

**C2. 節と小節の最初に、目的と使い道を 1 文で書く。** 今は第 3〜6 節がどれも定義か命題からいきなり始まる。例（第 4.2 節）：「In this subsection, we prove step 1 for the eight fields of Case II (Proposition 4.11).」

**C3. プログラムの検査を述べる証明は、箇条書きにする。** 命題 4.4、4.11、5.6 の証明は「プログラムが A を確かめ、次に B を…」が 1 段落に続く。(i)(ii)(iii) に分けると、検証の単位が見える。B2 の表とも対応がつく。

**C4. $\psi_4$、$\psi_{12}$ の係数は表に出し、由来を先に言う。** 命題 5.6 の証明の途中に $\frac{156567}{2500000}$ などが突然出て、選び方（数値的な最適化、証明は選び方によらない）は後の注意 5.8 にある。順序を逆にする。

## D. 作業の経過の跡を外す

読み手に要らない情報で、しかも「なぜ値が 2 組あるのか」という疑問を生む。

- 「This note combines four earlier notes …」「The case $m=59$ is written here for the first time.」→ 削るか、第 8 節の 1 文に。
- 注意 5.5 の「上界は最初は少し大きい値で得た」と、命題 6.4 の証明の古い上界 5 個の列挙 → 表 5 に「判定した範囲」の列を作り、「$B_m$ 以上の範囲まで判定した」とだけ書く。
- 第 8 節「The literature」の検索の記録（26 本、108 件、103 件、55 件、359 件、12 件）→ 本文は 2〜3 文（どのデータベースを、いつ）にして、記録はリポジトリの文書を指す。
- 「We could not obtain [Co12]」→ 論文の文としては不自然。原典を入手して確かめるか、「Coates asked … (see [Mil15, Section 1])」と引く形にする。

## E. 細部

- **桁区切り。** 7 桁以上の数が 39 行にある（$79193043$、$16049777$ など）。$79\,193\,043$ のように区切る。
- **上界の桁数。** $7.7426\cdot10^9$ と $7.6823020\cdot10^{10}$ で桁数が違う。そろえるか、理由を 1 句書く。
- **題名（任意）。** 「twelve」は偶然の数で、覚えにくい。結果の形は「次数 59 以下のすべての layer」のほうが記憶に残る。ただし「61 以下を目標にしない」という方針とは別の話なので、判断は利用者に。

## 変えないほうがよいと考える点

- 3 段の枠組みと表 1（体ごとの 3 段）。この稿のいちばん読みやすい部分。
- 第 7 節の短い証明。
- 方法が既知であると明記すること（A4 は置き方の案で、主張を強める案ではない）。
- GRH を使わないこと、浮動小数の使い道を序で断っていること。

## 進め方の案

1. **第 1 弾（数学の本文に触れない）**：A1〜A4、B1、B2、C2、D、E の桁区切り。序と第 8 節が中心。
2. **第 2 弾（本文の形を変える）**：B3、B4、C1、C3、C4。
3. そのあとで日本語版を合わせ、変更後の版を監査に回す。
