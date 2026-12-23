# 監査側のスクリプト（`docs/audit_class_number_one_v2.md` 用、2026-12-24）

どれもリポジトリのプログラム（`relations/`、`kernel2/`、`k53pipe/`、`first_layers/` など）を使わずに書いた。
例外は、記録の値を読むためにリポジトリの出力ファイルとデータのブランチ（`git show origin/k53-data:…` など）を読むことだけ。
検査は `assert` を使わず、結果を表示する。浮動小数による計算は証明ではない（照合のため）。

| ファイル | 内容 | 時間（2 コア） |
|---|---|---|
| `apsieve.c`、`check_counts.py` | 等差数列の上だけの篩（C）。完全分解する素数の個数、$Y_0$、$\ell\equiv1 \pmod m$ の素数の個数 | 30 秒 |
| `check_arith.py` | 生成元、判別式の指数と $\log\mathrm{rd}$、第 7 節の位数、表 5 の列挙（$m\le47$、$f\ge2$）、$\psi(1)$、表 1 の和、系 1.2 の一覧 | 2 秒 |
| `check_nmdet.py` | $m=53,59$ の $\mathrm{Nm}\det C_i$（データのブランチに保存された整数）の桁数と最大公約数、保存された剰余との一致 | 30 秒 |
| `check_bounds.py` | $hR$（円単数の対数から）、$G_{\mathcal M}^\psi$（式 (5.2)、numpy、2 本の線）、表 4 の値からの上界 | 40 秒 |
| `check_neg.py` | 負の項 $A_1\zeta_K(2\sigma_1)+A_2\zeta_K(2\sigma_2)$ の浮動小数による見積もり（点の値なので記録の上界より少し小さいはず） | 50 秒 |
| `check_family.py` | 命題 5.3 の数値的な確認（$\mathbb{Q}(\sqrt5)$、$k_3$、$k_5$。$k_7$ は和を打ち切っていて確認になっていない） | 数分 |
| `check_units.py` | 補題 6.2（と 6.3）の判定の自前の実装：$m\le47$ の 668 個、$m=53,59,5^3$ の $f\ge2$ の全部と $\ell\equiv1$ の最初の 150 個、$m=59$、$\ell=4013$ | 数分 |
| `check_relations.py`、`check_k49_order.py`、`check_relations2.py` | $k_{23}$ の全行（130425 個）、$k_{7^2}$ の全行（29834 個）と 19 の段（HNF）、$k_{29}$ の 327 個、$k_{3^4}$ の 8699 個。ノルムは Arb の球 | 1 分 |
| `check_certs_small.py` | $m\le47$ の証明書から表 2 の数 | 数秒 |
| `check_certs_big.py` | $m=53,5^3$ の証明書（データのブランチ）の SHA-256、表 2 の数、150 行の標本でノルムと定義 4.7 の条件 (2) | 1 分 |
| `check_luf_summaries.py` | $m=53$ の補題 U の要約（データのブランチ）：区間、個数、FAIL、使った $R$ の個数 | 数秒 |
| `check_miller.py` | 表 3 の $m=23,7^2$ の $I(c)$、$B$、上界（浮動小数）と $I(100)$ | 2 秒 |
| `compare_ja.py` | 英語版と日本語版の機械的な比較（ラベル、引用、参照、数式の列と多重集合、本文中の数） | 1 秒 |

出力は `*_out.txt`。注意：このフォルダの最初のいくつかのファイル（`apsieve*`、`check_counts*`、`check_nmdet*`）は、
監査の途中で別のセッションの commit a4c5e28 に巻き込まれて commit された（監査側は commit していない）。
