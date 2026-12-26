# 統合ノートの再現用一式（計画、2026-12-26）

統合ノート `paper/class_number_one.tex` の読者・査読者向けに、計算の部分を再現するための整理した一式を作る。今のリポジトリは作業記録として残し、手を加えない（ノート、旧ノート、ワークフロー、監査報告が今のパスを参照しているため）。一式は最終的に別のリポジトリにして、Zenodo で DOI を取る。

利用者の方針（2026-12-26）：時間のかかる作業はいったん飛ばす。Chakkour 氏への共著の打診のメールを送り、返事が来るまでにできるところまで進める。

## 一式の構成（案）

```
class-number-one/
  README.md          英語。主張、ノートの命題とファイル・コマンド・所要時間の対応表、前提、チェックサム
  LICENSE            要決定
  CITATION.cff       著者は Chakkour 氏の返事のあと
  requirements.txt   python-flint 0.9.x、mpmath、numpy（版を固定）
  SHA256SUMS         一式のすべてのファイル
  step1_relations/   命題 4.4（関係式を一つずつ使う）：verify.py、aggregate.py、subfields.py、証明書
  step1_joint/       命題 4.11（まとめて使う）：span.py、span_fast.py、det_np.py、span_fast_n.py、det_np_n.py、証明書
  step2_bounds/      命題 5.2（Miller、aggregate.py の中）、命題 5.6（kernel2/bound.py、k125/kernel2/bound.py）、出力
  step3_exclusion/   命題 6.4：lu1.py、luf.c、lu_small_f.py、luf3.c など、出力
  outputs/           検証の出力（ノートの表の数値の出どころ）
```

ノートの節の順（段ごと）に並べ、README の表で体ごとに引けるようにする。

## 体ごとの材料（今のリポジトリでの場所）

| 体 | 第 1 段：証明書 | 第 1 段：検証器 | 第 2 段 | 第 3 段 | 注 |
|---|---|---|---|---|---|
| $k_{23}$ | `relations/k23_1/`（11 MB、全部リポジトリ内） | `relations/verify.py`、`aggregate.py` | `aggregate.py`（Miller） | なし（定理の証明の中） | |
| $k_{29}$ | `relations/k29_1/base_cert.txt` ＋ 区間の行はリリース `k29_1-rows-45395343409` | 同上 | 同上 | なし | 行の本体はリリースの添付ファイル |
| $k_{7^2}$ | `relations/cert_k7_2.txt`（2.3 MB） | 同上 | 同上 | なし | 約 9 秒 |
| $k_{3^4}$ | `relations/k3_4/base_cert.txt` ＋ 区間の行はリリース 2 個（約 490 MB） | 同上、`subfields.py` | 同上 | なし | 行の本体はリリースの添付ファイル |
| $k_{31}$ | `first_layers/k31_1/span_cert.txt` | `relations/span.py` | `kernel2/bound.py`（$\psi=1$）、`kernel2/out/R_k31_psi1.txt` | `first_layers/lu1.py` | 最大公約数 31 |
| $k_{37},k_{41},k_{43}$ | `relations/k3x_1/` | `relations/span.py` | `kernel2/out/R_k3x_psi1.txt` | `first_layers/lu1.py` | |
| $k_{47}$ | `relations/k47_1/span_cert2.txt` | `relations/span.py` | `kernel2/out/R_k47_psi1.txt` | `first_layers/lu1.py` | |
| $k_{53}$ | データのブランチ `k53-data`（pickle）から `k53pipe/fexport.py` で作る | `k53pipe/span_fast.py`、`det_np.py` | `kernel2/out/R_k53_1e6_deg4.txt` | `k53/luf.c`、`k53/lu_small_f.py` | 段 (c) は Actions |
| $k_{59}$ | `k59-data` から `fexport.py 59` | 同上 | `kernel2/out/R_k59_1e6_deg4.txt` | `k53/luf.c`、`k59/lu_small_f59.py` | 段 (c) は Actions |
| $k_{5^3}$ | `k125-data` から（`k125data/CERT_README.md`） | `k125v/span_fast_n.py`、`det_np_n.py` | `k125/kernel2/out/` | `k125/luf3.c`、PARI | 段 (c) は Actions |

## 作業の段取り

すぐできるもの（今回から）：
1. この計画と目次。
2. README の骨組み（英語）。ノートの命題ごとの対応表。
3. 小さい体（$k_{23}$、$k_{7^2}$、$k_{31}$〜$k_{47}$）のファイルを集め、手元で検証を走らせ直す（数分〜数十分）。
4. 第 2 段の出力と第 3 段のプログラムを集める。

時間のかかるもの（いったん飛ばす）：
- $k_{29}$、$k_{3^4}$ の全区間の再検証（Actions、各 2 時間前後）。
- $k_{53}$、$k_{59}$、$k_{5^3}$ の段 (c)（Actions の長いジョブ）。起動の前に利用者に確認する。
- 第 3 段の $\ell\equiv1 \pmod{p^n}$ の全数（Actions）。

決めてもらうこと：
- ライセンス（プログラムは MIT、データは CC BY 4.0 など）。
- 一式のリポジトリ名と置き場所。
- 著者欄（Chakkour 氏の返事のあと）。

## 気づいた点

- $p^n\in\{53,59,5^3\}$ の元はデータのブランチに pickle（`.pkl.gz`）で置いてある。pickle は読み込むとコードが実行されうる形式なので、一式にはテキストの証明書だけを入れる。
- $k_{29}$、$k_{3^4}$ の行の本体（計 約 500 MB）は GitHub のリリースの添付ファイルにある。Zenodo の記録には手で上げる必要がある。
- 第 2 段の $p^n\in\{31,\dots,47\}$ の上界は、`first_layers/gsk.py` ではなく `kernel2/bound.py`（$\psi=1$）の値をノートが使っている。

## 2026-12-26 の状況

- 整理した一式をブランチ `class-number-one`(main と履歴を共有しない orphan ブランチ)に置いた(commit 57222a4)。
- 短時間で回る検証はすべて一式のファイルから再実行し,`checks/` に出力を置いた。いずれもノートの値と一致した。
  - 第1段: 23, 29, 7^2, 3^4 の個別関係式(29 と 3^4 の範囲ファイルは保存済みのものを集計),31–47 の span.py(47 は 48 分)。
  - 59 の (a)(b) を再実行し,dense.pkl と primes.txt の SHA-256 が k59-data の記録と一致した。保存済みの剰余から CRT と gcd を再計算し,2 つの整数(48,686 桁,50,453 桁)の SHA-256 が記録と一致,gcd = 1。
  - 第2段: 31–47, 53, 59, 5^3 の上界。
  - 第3段: lu1.py(31–47),luf.c(53, 59, 1e8 まで),luf3.c(1e8 まで),lu_small_f.py,lu_small_f59.py,fge2_check.py。
- まだ再実行していない長い計算: 29 と 3^4 の範囲ファイル,53 と 5^3 の第1段 (c) と 53 の (a)(b),59 の剰余の計算,luf/luf3 の全範囲。
- 未決定: ライセンス,別リポジトリにするか,main への統合。
