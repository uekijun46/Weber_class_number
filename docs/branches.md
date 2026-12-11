# ブランチの整理（2026-12-11、作業 E）

`main`（c417b3b）に入っていないブランチ 6 個の中身と、`main` に衝突なく取り込めるかの確認。マージはしていない。取り込むかどうか、どの順にするかは利用者が決める。

確認の方法：`git merge-tree --write-tree --name-only main origin/<branch>`（git 2.43.0）。作業木も `main` も変えない。`k53-data` と `k125-data` は共通の祖先がない（orphan ブランチ。最初の commit に親がなく、リポジトリは shallow ではない）ので、`--allow-unrelated-histories` を付けて確かめた（付けないと `refusing to merge unrelated histories`）。大きさは `main` にない blob の合計（未圧縮）。

## 表

| ブランチ | 分岐点（merge-base） | `main` にない commit | 主な中身 | 大きさ | `main` への取り込み |
|---|---|---|---|---|---|
| `first-layers` | 962e083 | 1 個（7066917、12-04） | $h(k_{31})=h(k_{37})=h(k_{41})=h(k_{43})=h(k_{47})=1$（GRH なし、Grantham–Smith の方法）：`first_layers/`（`gsk.py`、`lu1.py`、$k_{31}$ の証明書 `k31_1/`、出力 `out/`）、ノート `paper/first_layers.tex`/`.pdf`、監査 `docs/audit_first_layers.md`、`audit/first_layers/` | 44 ファイル、2.8 MB（うち `k31_1/span_cert.txt` 24,691 行） | **衝突 1 か所**：`README.md` の「構成」の表の `lindiv/` の行（`main` は $p=11,13$ を足した行、ブランチは古い行のあとに `first_layers/` の行を足した）。ブランチが足した節「Grantham–Smith の方法による無条件の結果」は衝突せずに入る |
| `note-fifth-draft` | 962e083 | 2 個（3627a59、4dd7228、12-04） | ノート `paper/k49_k81.tex` の第 5 稿と `.pdf`：著者欄の記入、Grantham–Smith（arXiv:2612.04342）と Ax26/Li26 への言及、$k_{23}$ を確かめたこと、用語（elements with small coefficients）、「Verification and the use of AI」の節、$k_{3^4}$ が Grantham–Smith の §4 の範囲に入ること | 2 ファイル、0.9 MB | **衝突なし**。日本語版 `paper/k49_k81_ja.tex` は第 4 稿の訳のまま（このブランチでは変わっていない） |
| `k53-search` | 388bbd0 | 39 個（12-06〜12-07） | $h(k_{53})=1$ と $h(k_{5^3})=1$（どちらも GRH なし）の計算、検証器、記録、監査。`k53/`（探索 `k53s.c`、`luf.c`、`RESULT.md`）、`k53pipe/`（`span_fast.py`、`span_fast2.py`、`det_np.py`、`fexport.py`）、`kernel/`、`kernel2/`（上界）、`k125/`（上界、`luf3.c`、`RESULT.md`）、`k125s/`（探索）、`k125v/`（検証器 `span_fast_n.py`、`det_np_n.py`）、ワークフロー 10 個、監査 `docs/audit_{span_fast,det_np,kernel2_luf,k125v,k125b}.md` と `audit/k53/`、`audit/k125v/`、`audit/k125b/`、ノート `paper/k53.tex`、`paper/k53_ja.tex`（第 1 稿） | 466 ファイル、14.3 MB | **衝突 1 か所**：`docs/literature.md` の末尾（`main` の 2026-12-09 の追記と、ブランチの 2026-12-06、12-07 の追記が同じ位置に足されている。両方を残せば解ける形）。ワークフロー 10 個は `main` に同じ内容で入っている（Actions の手動起動のため） |
| `k53-data` | なし（orphan） | 7 個（12-05〜12-06、Actions が commit） | $k_{53}$ の関係式 `k53data/rels_{w8,w9,w10a,w10b,w10c,w10d}.pkl.gz`（1,685,352 個）、証明書 `cert_k53_163976.txt.gz` と SHA-256、ログ、統計 | 32 ファイル、96.8 MB（最大のファイル 20.5 MB） | 共通の祖先なし。`--allow-unrelated-histories` なら衝突なし（`main` に `k53data/` はない） |
| `k125-data` | なし（orphan） | 7 個（12-06〜12-07） | $k_{5^3}$ の関係式 `k125data/rels_{w4,w5,w6,w7a}.pkl.gz`（1,333,955 個）、証明書 `cert_k125_407525.txt.gz` と SHA-256、残差 `R0.txt`、`R1.txt`、$\ell$ の判定の結果 `luf_0.txt`、`luf_a.txt`、`luf_b.txt`、`fge2.txt`、作り方 `CERT_README.md` | 27 ファイル、71.3 MB（最大のファイル 42.9 MB） | 共通の祖先なし。`--allow-unrelated-histories` なら衝突なし（`main` に `k125data/` はない） |
| `k59-feas` | 388bbd0（`k53-search` の d2458a3 から分岐） | 26 個（うち 22 個は `k53-search` の commit、自前は 4 個、12-06） | $k_{59}$、$k_{61}$ の見積もり（浮動小数、探索の収率、証明ではない）：`k59/`（`NOTES.md`、`k53s.c` の写し、`kernel/`、`cost.py`、`yields.py`）、Actions run 47644826259 のデータ `k59/data/run1/`（`rels_p59.pkl.gz` など） | 自前の 4 個で 34 ファイル、2.0 MB | **衝突 2 か所**：`.github/workflows/k53.yml`、`k53_collect.yml`（add/add）。このブランチはこの 2 個を $k_{59}$、$k_{61}$ 用に書き換えている（`k59/NOTES.md`：「the files of these names on k59-feas are new versions, main is untouched」）。`k53-search` とは衝突しないが、そのときはこの 2 個が $k_{59}$ 用の版に置き換わる |

ブランチ同士（`first-layers`、`note-fifth-draft`、`k53-search`、`k59-feas` の組 5 個）は `git merge-tree` で衝突なし。

## ブランチごとの補足

### `first-layers`

- 主張：$p\in\{31,37,41,43,47\}$ で $h(k_p)=1$（GRH を仮定しない）。上界 $h<445.158$、$10731.548$、$67081.618$、$67100.600$、$146459.914$（`first_layers/README.md`）。`main` の CLAUDE.md、README.md では $k_{37}$〜$k_{47}$ はまだ「GRH を仮定する結果」と書かれている。
- 独立監査 `docs/audit_first_layers.md`（`first_layers/README.md` によれば主張を壊す誤りなし、指摘は反映済み）。
- `k53-search` の `k53/lu_small_f.py` はこのブランチの `first_layers/lu1.py` を読み込む（`k53/RESULT.md` の段 3、監査 `docs/audit_kernel2_luf.md` の (C4)：使った `lu1.py` の commit を記録すること）。`k53-search` には `first_layers/` がない。`paper/k53.tex` も文献 [FL] としてこのノートを引く。

### `note-fifth-draft`

- `main` の CLAUDE.md の「次の作業」1 は第 4 稿（2026-11-26）を前提に書かれている。第 5 稿は `main` に入っていない。
- 日本語版は「英語版が正、内容を変えるときは英語版を先に変えて日本語版を合わせる」決まりなので、取り込むなら日本語版の更新が残る。

### `k53-search`

- 記録 `k53/RESULT.md`（$k_{53}$）と `k125/RESULT.md`（$k_{5^3}$）。どちらも「人による確認はまだ」と明記。
- 作業 B（`weekend/k125-note`）と作業 D（`weekend/k59-plan`）はこのブランチから作られる。
- 監査で (A) は 0 件。(B) の扱い：`docs/audit_span_fast.md` の B1、B3 は commit 4338050 で反映。B2（素数導手の対照の体で `span_fast.py` を動かすための adapter）の対応は、このブランチの記録（commit メッセージ、`k53pipe/NOTES.md`）に見当たらなかった。`docs/audit_det_np.md` の B1〜B4 は反映（commit a78e7b3、`k53/RESULT.md`）。`docs/audit_kernel2_luf.md` は (A)、(B) なし、(C) 4 件。`docs/audit_k125v.md` の B1、B2、`docs/audit_k125b.md` の B1〜B5 は対応済みと各報告に書かれている。
- 参考（観察のみ）：`main` の `.github/workflows/k53_verify.yml` の入力 `tags` の既定値は `w8 w9 w10a w10b w10c` で、`k53/RESULT.md` の証明書（w8〜w10d から作る）と `k53_tlist.yml` の既定値 `w8 w9 w10a w10b w10c w10d` とは違う。

### `k53-data`、`k125-data`（データのブランチ）

- `k53_collect.yml`、`k125_collect.yml` が `git checkout --orphan` で作るデータ専用のブランチ（ワークフローの説明：「it holds only data files, so that they can be fetched with git」）。検証用のワークフロー（`k53_verify.yml`、`k53_tlist.yml`、`k125_verify.yml`）は `git fetch --depth=1 origin k53-data`（`k125-data`）でブランチ名から取りに行く。
- 取り込むかどうかの観点（判断は利用者）：
  - 取り込まない場合：`main` の clone が軽いまま（今の 2 個で合わせて約 168 MB）。検証のワークフローは今のまま動く。代わりに、ブランチを消したり書き換えたりすると証明書の再現ができなくなるので、残しておく必要がある（保護の設定やタグなど）。
  - 取り込む場合：GitHub の 1 ファイル 100 MB の上限には当たらない（最大 42.9 MB）が、50 MB 近いファイルがあり、clone のたびに約 168 MB が増える。履歴から後で消すのは難しい。共通の祖先がないので `--allow-unrelated-histories` が要る。ワークフローの `git fetch origin k53-data` の部分も合わせて変えることになる。
  - 中間の案：記録（SHA-256、`CERT_README.md`、`luf_*.txt`、`fge2.txt` など小さいもの）だけを `main` に写し、関係式の `.pkl.gz` はデータのブランチに残す。`lindiv/out5c/` で証明書を置かずに要約と SHA-256 を置いたのと同じ形。

### `k59-feas`

- `k53-search` の途中（d2458a3）から分かれたので、`k53-search` の 22 個の commit を含む。`k53-search` のその後の 17 個の commit（$k_{5^3}$ の部分、`k53/RESULT.md` の T の確認の記録、ノート `paper/k53.tex` など）は含まない。
- 中身は見積もり（浮動小数、探索の統計）だけで、証明の一部ではない（`k59/NOTES.md` の冒頭）。
- 取り込むなら、`k53.yml`、`k53_collect.yml` をどちらの版にするか（または $k_{59}$ 用を別の名前にするか）を決める必要がある。そのままマージすると $k_{53}$ 用のワークフローが置き換わる。

## 利用者の判断が要る点

1. `first-layers` と `note-fifth-draft` を `main` に取り込むか。取り込むなら `README.md` の 1 行の衝突を解く（両方の行を残す）。`note-fifth-draft` なら日本語版の更新が残る。
2. `k53-search` を取り込むか。取り込むなら `docs/literature.md` の末尾の衝突を解く（両方の追記を残す）。`k53/lu_small_f.py` が `first_layers/lu1.py` に依存するので、`first-layers` と一緒に取り込むのが自然。
3. データのブランチ 2 個を `main` に取り込むか、別のブランチのまま残すか、記録だけを写すか。
4. `k59-feas` を取り込むか。取り込むならワークフロー 2 個の扱い。
5. マージの順番。ブランチ同士は衝突しないので、`main` との衝突（上の 3 か所と、`k59-feas` の 2 か所）を解けば、どの順でもよい。
