# MathSciNet での確認と原典の入手（2026-12）：実行できた範囲の記録

依頼は `docs/mathscinet_request_2026-12-24.md`。作業日は 2026-12-23（UTC。利用者の現地の日付では 12-24）。ブランチは `lit/mathscinet`（基点は `origin/integrate-k59` の 60386b6）。この文書は、このセッションで実際に開いたページと、実際に返ってきた応答だけに基づく。記憶による記述はない。

## 1. 結論

1. **MathSciNet には入れなかった。検索は 1 件も実行していない。** 依頼は「VPN につないだ利用者の Mac で行う」ことを前提にしていたが、このセッションはクラウドの機械で動いており、利用者の Mac には接続できなかった（§2）。したがって、統合ノート `paper/class_number_one.tex` の主張のうち $m\in\{47,53,59,5^3\}$（導手 2209、2809、3481、625）についての MathSciNet での確認は、**未確認のまま**である。依頼の「調べること」の 1（被引用の一覧）、2（検索語）、3（著者）はどれも行っていない。
2. **12 個の体について、新しい先行結果は見つかっていない。** ただしこれは、このセッションで見た arXiv の範囲（§3）に限った記述で、`docs/literature_search_2026-12-24.md` の判定を変える材料がなかったという意味である。MathSciNet での確認を含まない。
3. **Grantham–Smith (arXiv:2612.04342) の後続の原稿は、arXiv には出ていない（§3）。** MathSciNet では見ていない。
4. **4 本の原典（Friedman 1989、Ichimura–Nakajima 2010、Fukuda–Komatsu III 2011、Coates 2012）は、どれも入手できなかった（§4）。** 照合はしていない。ノートとの相違の有無は判定できない。Dropbox のフォルダ「Weberの類数問題」には何も置いていない。
5. ノート（`paper/*.tex`）は変えていない。

## 2. MathSciNet と出版社のサイトに届かなかった経過

### 2.1 利用者の Mac への接続

クラウドのセッションから利用者の計算機のフォルダを使う仕組み（Remote Control）の一覧を 1 回取得した。結果：

- 使えるフォルダ：0 個。
- 使えないフォルダとして表示されたもの：計算機 `MacBook-Air-88` のフォルダ `claude_vpn`（理由の区分 `not_available`）、ほかに `~/Library` の中にあるフォルダ 2 個（理由の区分 `in_the_library_folder`）。

`claude_vpn` についての説明の原文：

> This folder is in the user's Remote Control list, but that computer does not offer it to cloud sessions. The usual causes: it is inside a hidden directory directly under the home directory or ~/Library, the Claude app on that computer needs updating (on Windows, to a version that serves folders there), or cloud sessions are not allowed to run commands on that computer.

この説明は「よくある原因」を挙げているだけで、今回の原因がどれかは分かっていない。使えないと表示されたフォルダには接続を依頼できないので、依頼はしていない。

### 2.2 このセッションの機械からの接続

`curl` で次の URL を 1 回ずつ開こうとした。どれも、このセッションの通信の中継（proxy）が接続を断った（`CONNECT tunnel failed, response 403`、理由は「this session's network settings don't allow this host」）。応答は相手のサイトのものではない。サイトの画面（ログインの画面など）は 1 つも表示されていない。

| URL | 結果 |
|---|---|
| `https://mathscinet.ams.org/mathscinet/` | 中継が拒否（403） |
| `https://link.springer.com/article/10.1007/BF01393839` | 中継が拒否（403） |
| `https://www.worldscientific.com/doi/abs/10.1142/S1793042111004782` | 中継が拒否（403） |
| `https://bookstore.ams.org/amsip-51` | 中継が拒否（403） |
| `https://gdz.sub.uni-goettingen.de/dms/resolveppn/?PPN=GDZPPN002107007` | 中継が拒否（403） |

注意：上の Springer と World Scientific の URL の DOI は、接続できるかどうかを見るために書いたもので、目的の論文の DOI であることは確かめていない（ページが開いていないので確かめようがない）。書誌の記録として使わないこと。

認証を回避する方法は試していない。

## 3. arXiv で見たこと（Grantham–Smith の後続の原稿）

取得はすべて 2026-12-23（UTC）。arXiv の検索は題名、著者、要旨などの書誌事項が対象で、本文は対象でない。

| 取得した URL | 件数 | 該当 |
|---|---|---|
| `https://arxiv.org/abs/2612.04342` | — | 版は v1 だけ（Wed, 2 Dec 2026 18:56:30 UTC、12 KB）。改訂はない |
| `https://arxiv.org/search/?query=Grantham%2C+Jon&searchtype=author`（新しい順、50 件表示） | 22 | 類数についての原稿は 2612.04342 だけ。それより新しい原稿はない（次に新しいのは 2611.33446、擬素数について） |
| `https://arxiv.org/search/?query=%22Smith%2C+Michael+J%22&searchtype=author`（同上） | 33 | 類数についての原稿は 2612.04342 だけ（先頭の 8 件を見た。ほかは天文学と機械学習。同名の別人を含むと考えられる） |
| `https://arxiv.org/search/?query=%22real+cyclotomic%22+%22class+number%22&searchtype=all` | 7 | 2026 年のものは 2609.15190（$p$-rationality の算法）だけ。12 個の体の類数を扱う題名はない |
| `https://arxiv.org/search/?query=%22Weber%27s+class+number+problem%22&searchtype=all` | 5 | 2211.15201、2210.06182、2010.06399、2009.05278、1405.1094。どれも既知の文献 |
| `https://arxiv.org/search/?query=%22class+numbers%22+%22cyclotomic+fields%22+Friedman&searchtype=all` | 0 | — |
| `https://arxiv.org/list/math.NT/2026-12?skip=0&show=2000` | 755 | 題名を正規表現 `class.?number\|class.?group\|cyclotomic\|Weber\|regulator\|Iwasawa` で絞って 20 件。円分体の類数の決定を扱うのは 2612.04342 だけ |

結論：Grantham–Smith が Section 4 で予告した原稿（次数 128 未満の最大実円分体の類数）は、この日の arXiv には出ていない。12 月の math.NT の一覧の件数（755）は、同じ日の `docs/literature_search_2026-12-24.md` の §3.2 の件数と同じで、その記録のあとに加わった原稿はない。

題名だけを見た原稿（要旨と本文は開いていない）：上の表の「該当」に番号を挙げたもの以外の全部。

## 4. 原典の入手

4 本とも入手できなかった。照合はしていないので、定理の番号、文面、ページの引用はここにはない。

| 文献 | このセッションで開いたもの | 結果 |
|---|---|---|
| E. Friedman, Invent. Math. 98 (1989), 599–622 | EuDML の記録 `https://eudml.org/doc/143745`（著者 Eduardo Friedman、Inventiones mathematicae、第 98 巻第 3 号、599–622。「Access to full text」の先は `http://gdz.sub.uni-goettingen.de/dms/resolveppn/?PPN=GDZPPN002107007`） | 本文は GDZ にあり、GDZ は中継が拒否（§2.2）。**未入手** |
| H. Ichimura, S. Nakajima, Abh. Math. Semin. Univ. Hambg. 80 (2010), 175–182 | なし（Springer は中継が拒否） | **未入手** |
| T. Fukuda, K. Komatsu, Int. J. Number Theory 7 (2011), 1627–1635 | なし（World Scientific は中継が拒否） | **未入手** |
| J. Coates, AMS/IP Stud. Adv. Math. 51 (2012), 43–50 | なし | **未入手** |

Dropbox のフォルダ「Weberの類数問題」（Dropbox の直下、`/Weberの類数問題`）の一覧を 1 回取得した（ファイル 25 個）。4 本のどれも入っていない。ファイル名の形は `Miller2015JNT.pdf`、`Horie2007Tohoku.pdf`、`FukudaKomatsu2009ExpMath.pdf` のように、著者、年、誌名の略を続けたもの。入手できたときの名前の案：`Friedman1989Invent.pdf`、`IchimuraNakajima2010AbhHamburg.pdf`、`FukudaKomatsu2011IJNT.pdf`、`Coates2012ICCM.pdf`。

照合のときに見るノートの箇所（行番号は `lit/mathscinet` の `paper/class_number_one.tex`。ほかのノートの箇所は `docs/literature_originals_2026-12-24.md` の §1 の表）：

- Friedman：549 行（「the identity of Friedman \cite[Theorem A]{Fr89} in the form used in \cite[Section 3.1]{GS26}」）、88 行。
- Ichimura–Nakajima：801 行。
- Coates：42 行、48 行。
- Fukuda–Komatsu III：統合ノートは引いていない。`paper/k49_k81.tex` と `paper/k125.tex` が引く。

## 5. 届かなかったもの、していないこと

- MathSciNet：全部（被引用の一覧、検索、著者、MSC 11R29 かつ 11R18 の 2020〜2026 年）。
- 4 本の原典の PDF の入手、Dropbox への保存、ノートとの照合。
- GDZ にある Friedman の論文は公開されている電子化で、購読は要らないはずである（このセッションでは開けていないので、確かめてはいない）。ホスト `gdz.sub.uni-goettingen.de` が許可されれば、クラウドのセッションからも取れる見込みがある。
- MathSciNet、Springer、World Scientific は購読が要る。クラウドの機械からは、ホストが許可されても大学の認証は通らないと考えられる（試していない）。

## 6. 次に行う人へ

この依頼を終えるには、次のどちらかが要る。

1. VPN につないだ Mac の上で直接動くセッション（Claude のデスクトップのアプリか、端末の `claude`）で、`docs/mathscinet_request_2026-12-24.md` を実行する。
2. Mac の Claude のデスクトップのアプリの設定（Settings → Claude Code → Remote Control）で、フォルダ `claude_vpn` がクラウドのセッションに提供される状態にする。§2.1 の説明のとおり原因は特定できていないので、この設定で直るとは限らない。

結果は、この文書に追記するか、`docs/literature.md` に追記する。
