# 先行論文での主張の書き方（2026-12-26）

統合ノートの定理 1.1 と旧系 1.2（既知の結果と合わせた「$59$ 以下の全部」）の書き方を決めるために、同じ種類の論文が新しい結果と既知の結果をどう書き分けているかを調べた。読んだのは arXiv の abs ページ、ar5iv、出版社のページ（要旨と主定理の範囲）。本文の全部は読んでいない。

## 論文ごと

| 論文 | 題名 | 主定理の範囲 | 既知の結果の扱い | GRH の扱い |
|---|---|---|---|---|
| Masley, Compositio 1978 | Class numbers of real cyclic number fields with small conductor | 範囲で述べる（素数冪導手 71 未満の実アーベル体はすべて類数 1。原典の序文、`docs/literature_originals_2026-12-24.md` §2.3） | 範囲の中に含める | — |
| van der Linden, Math. Comp. 1982 | Class number computations of real abelian number fields | 範囲（導手 200 以下のほとんどの実アーベル体） | 範囲の中に含める | 一部は GRH を仮定、と要旨で明記 |
| Miller, Acta Arith. 2014 | Class numbers of totally real fields and applications to the Weber class number problem | 新しい体だけ（Theorem 2.1：$\mathbb{Q}(\zeta_{256})^+$） | 本文で van der Linden の導手 128 に触れるだけ。合わせた主張はない | 別の定理（Theorem 2.2：導手 512、GRH） |
| Miller, Math. Comp. 2015 | Real cyclotomic fields of prime conductor and their class numbers | 範囲（Theorem 1.1：$p\le151$ で類数 1） | 範囲に既知の $p\le67$ を含める。要旨は「67 まで既知、71〜151 が新しい」と分けて書く | 同じ定理の後半「Furthermore, under GRH, …」 |
| Miller, LMS JCM 2014 | Class numbers of real cyclotomic fields of composite conductor | （未確認） | それまでの到達範囲を条件（$m\le200$、$\varphi(m)\le72$、…）で述べる | — |
| Miller, J. Number Theory 2015 | Class numbers in cyclotomic $\mathbb{Z}_p$-extensions | 新しい体だけ（Theorem 1.8：$\mathbb{B}_{13,1}$、$\mathbb{B}_{17,1}$、$\mathbb{B}_{19,1}$） | 表を 2 つに分ける：Table 1「previously known」と Table 2「new」 | 表の中で「(under GRH)」と注記 |
| Grantham–Smith, arXiv 2026 | The class number of $\mathbb{Q}(\zeta_{512})^+$ | 新しい体だけ（Theorem 1.1） | 序文で既知の層に触れる | — （無条件） |
| Fukuda–Komatsu I–III、Kogoshi–Morisawa 2020 | Weber's class number problem in the cyclotomic $\mathbb{Z}_2$-extension of $\mathbb{Q}$ など | 類数の決定ではなく、$\ell$ の非可除性 | — | — |

## 型

1. **新しい結果だけを定理にし、既知の結果は表か序文に回す**：Miller（Acta Arith. 2014、J. Number Theory 2015）、Grantham–Smith。題名も新しい体の名前（Grantham–Smith）。
2. **範囲で一つの定理にし、既知の場合を含める**：Masley、van der Linden、Miller（Math. Comp. 2015）。どれも「その方法で範囲の全部が扱える」型の論文。Miller は要旨で既知と新規の境目（67）を書く。
3. **既知の結果と合わせた主張を「系」として別に立てる**例は、今回見た範囲にはなかった。

GRH は、どの論文でも無条件の主張と分けて書かれている（別の定理か、同じ定理の後半の「Furthermore」）。題名に個数（「twelve」など）を入れた例はなかった。

## 統合ノートへの当てはめ（案）

- 今の形（定理 1.1 は新しく証明する 12 個、既知の結果は表 1）は型 1 に当たる。Miller の J. Number Theory 2015 に最も近い。違いは、表 1 が既知と新規を 1 つの表にしていること。
- 旧系 1.2 は型 3 で、先例が見当たらない。「$59$ 以下の全部」を言いたい場合の先例は、Miller（Math. Comp. 2015）の要旨の書き方（範囲を述べ、既知の部分との境目を書く）。
- 23 は型 1 では「先行結果の検証」として定理から外す形が自然（Grantham–Smith は新しい体だけを定理にしている）。
