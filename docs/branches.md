# ブランチの整理と `main` への取り込み

- 2026-12-11（作業 E、ブランチ `weekend/status`）：`main` に入っていないブランチ 6 個の中身と、`main` に衝突なく取り込めるかを調べた（マージはしなかった）。
- 2026-12-13（作業 E の続き、ブランチ `integrate-2026-12-13`）：利用者の指示（「適切に」）により、下の 9 個のブランチを `main` に取り込んだ。取り込まなかったブランチとその理由も下に書く。

確認の方法：`git merge-tree --write-tree --name-only <base> origin/<branch>`（git 2.43.0）。大きさは `main` にない blob の合計（未圧縮）。

## 1. 取り込んだブランチ（2026-12-13、どれも `--no-ff`、この順）

| ブランチ | 取り込んだ commit | 中身 | 衝突と解き方 |
|---|---|---|---|
| `weekend/audit-lindiv-v3` | 4f0d875 | ノート `paper/lindiv.tex` 第 3 稿の独立監査 `docs/audit_lindiv_note_v3.md`、`audit/lindiv_note_v3/` | なし |
| `weekend/literature` | 145585c | 文献の確認（作業 C）：`docs/literature.md` の 2026-12-11〜13 の追記、`lindiv/hh09_compare/` | `docs/weekend_tasks.md` の「結果」：両方を残した |
| `weekend/lindiv-v4` | 110e3aa | ノート `paper/lindiv.tex`、`lindiv_ja.tex` の第 4 稿と PDF、`docs/lindiv_v4_changes.md`、`CLAUDE.md` の lindiv の項の更新 | `lindiv/hh09_compare/thr2.py`（add/add）：`weekend/lindiv-v4` の版をとった（出力は同じで、$p=13$ の $V$ のコメントだけが違う） |
| `weekend/audit-lindiv-v4` | 9ca1526 | 第 4 稿の監査 `docs/audit_lindiv_note_v4.md`、`docs/audit_lindiv_note_v4b.md`、`audit/lindiv_note_v4/`、`audit/lindiv_note_v4b/` | `docs/weekend_tasks.md` の「結果」：両方を残した |
| `first-layers` | 7066917 | $h(k_p)=1$（$p=31,37,41,43,47$、GRH なし、Grantham–Smith の方法）：`first_layers/`、`paper/first_layers.tex`/`.pdf`、`docs/audit_first_layers.md`、`audit/first_layers/` | `README.md` の「構成」の表：`main` の `lindiv/` の行（$p=11,13$ を含む新しい行）と、ブランチが足した `first_layers/` の行を両方残した（ブランチ側の `lindiv/` の行は古い版なので `main` の行をとった） |
| `k53-search` | debc333 | $h(k_{53})=1$、$h(k_{5^3})=1$（GRH なし）の計算、検証器、記録 `k53/RESULT.md`、`k125/RESULT.md`、監査、ノート `paper/k53.tex`、`k53_ja.tex`。`k53/lu_small_f.py` が `first_layers/lu1.py` を使うので `first-layers` の後に取り込んだ | `docs/literature.md` の末尾：両方の追記を全部残し、日付順に並べた（ブランチの 2026-12-06、12-07 の追記を、`weekend/literature` の 2026-12-11 の節の前に置いた） |
| `weekend/k125-note` | 66d19a6 | ノート `paper/k125.tex`、`k125_ja.tex` の第 3 稿と PDF、`docs/k125_note_v2_changes.md` | `docs/weekend_tasks.md`（add/add、「結果」の部分だけ）：両方を残した |
| `weekend/audit-k125-note` | ab38f05 | 第 1 稿の監査 `docs/audit_k125_note.md`、`audit/k125_note/` | なし |
| `weekend/audit-k125-note-v2` | 8b274e7 | 第 2 稿の監査 `docs/audit_k125_note_v2.md`、`audit/k125_note_v2/` | `docs/weekend_tasks.md` の「結果」：両方を残した |

取り込んだ後に `docs/weekend_tasks.md` の「結果」の節を、各ブランチの追記を全部残したまま、作業の開始日と作業の順に並べ直した。`README.md` と `CLAUDE.md` には、`weekend/status` の案の内容（$k_{53}$ と $k_{5^3}$ の結果）と、今回取り込んだ作業の結果を反映した。

取り込みの後に確かめたこと：

- 既存の証明書ファイル（`cert_*.txt`、`rig_cert_*.txt`）は変わっていない（`git diff --diff-filter=MD` に現れない。新しく加わったのは監査の出力 `audit/k125_note/out/cert_check.txt` だけ）。
- `paper/lindiv.tex`、`lindiv_ja.tex`、`k125.tex`、`k125_ja.tex` と PDF は、それぞれ `weekend/lindiv-v4`、`weekend/k125-note` の版と同じ。
- ノートのコンパイルと Python ファイルの構文（`docs/weekend_tasks.md` の「作業 E の続き」）。
- push で起動するワークフローは `verify.yml` だけ（`on: push`、`paths: composite/**` と自身）。今回の取り込みは `composite/` と `verify.yml` を変えていないので起動しない。ほかのワークフローはすべて手動起動（`workflow_dispatch`）。

## 2. 取り込まなかったブランチ

| ブランチ | 先端 | 中身 | 大きさ | 理由 |
|---|---|---|---|---|
| `k53-data` | eb33491 | orphan ブランチ（共通の祖先なし）。$k_{53}$ の関係式 `k53data/rels_*.pkl.gz`（1,685,352 個）、証明書 `cert_k53_163976.txt.gz` と SHA-256、ログ | 32 ファイル、96.8 MB（最大 20.5 MB） | データのブランチ。検証用のワークフロー（`k53_verify.yml`、`k53_tlist.yml`）が `git fetch --depth=1 origin k53-data` でブランチ名から取りに行くので、別のブランチのまま残す。消したり書き換えたりすると証明書の再現ができなくなる |
| `k125-data` | ff2e38e | orphan ブランチ。$k_{5^3}$ の関係式 `k125data/rels_*.pkl.gz`（1,333,955 個）、証明書 `cert_k125_407525.txt.gz` と SHA-256、残差、$\ell$ の判定の結果、`CERT_README.md` | 27 ファイル、71.3 MB（最大 42.9 MB） | 同上（`k125_verify.yml` がブランチ名で取りに行く） |
| `k59-feas` | 1ef5cb1 | $k_{59}$、$k_{61}$ の見積もり（浮動小数、探索の統計。証明ではない）：`k59/`、run 47644826259 のデータ | 自前の 4 commit で 34 ファイル、2.0 MB | $k_{59}$ は実行中（並行して別のエージェントがブランチ `k59-run` で作業している）。このブランチは `.github/workflows/k53.yml`、`k53_collect.yml` を $k_{59}$、$k_{61}$ 用に書き換えている。`k53-search` を取り込んだ今の `main` には衝突なくマージできてしまうが、そうすると $k_{53}$ 用のワークフローが置き換わる |
| `weekend/k59-plan` | 4867dab | $k_{59}$ の実行計画（作業 D）：`k59/k59s.c`、`kparts.c`、`docs/k59_plan.md`（見積もり、未監査） | — | $k_{59}$ の実行中の作業の一部なので、`k59-run` が終わるまで取り込まない。今の `main` との衝突は `docs/weekend_tasks.md` の「結果」だけ（その記述は取り込み済み） |
| `note-fifth-draft` | 4dd7228 | ノート `paper/k49_k81.tex` の第 5 稿（2026-12-04）と PDF | 2 ファイル、0.9 MB | 日本語版 `paper/k49_k81_ja.tex` が第 4 稿の訳のまま。Grantham–Smith の Section 4 についての記述が、記録と原典で確かめられていない（`docs/audit_k125_note.md` の B3 を参照。$k_{5^3}$ のノートでは同じ記述を削った）。利用者の確認を待つ。今の `main` とは衝突しない |
| `weekend/status` | 237a0c4 | 作業 E の 2026-12-11 の成果（この文書の旧版と、`README.md`、`CLAUDE.md` の変更案） | — | ブランチはマージせず、内容をこの文書と `README.md`、`CLAUDE.md` に反映した |

## 3. 2026-12-11 の調べで分かったこと（記録）

- `k53/lu_small_f.py` は `first_layers/lu1.py` を読み込む（`docs/audit_kernel2_luf.md` の (C4)：使った `lu1.py` の commit を記録すること）。2026-12-13 の取り込みで両方とも `main` に入った。
- `docs/audit_span_fast.md` の B1、B3 は commit 4338050 で反映。B2（素数導手の対照の体で `span_fast.py` を動かすための adapter）の対応は、記録（commit メッセージ、`k53pipe/NOTES.md`）に見当たらなかった。`docs/audit_det_np.md` の B1〜B4 は反映（commit a78e7b3、`k53/RESULT.md`）。`docs/audit_kernel2_luf.md` は (A)、(B) なし、(C) 4 件。`docs/audit_k125v.md` の B1、B2、`docs/audit_k125b.md` の B1〜B5 は対応済みと各報告に書かれている。
- 観察のみ：`.github/workflows/k53_verify.yml` の入力 `tags` の既定値は `w8 w9 w10a w10b w10c` で、`k53/RESULT.md` の証明書（w8〜w10d から作る）と `k53_tlist.yml` の既定値 `w8 w9 w10a w10b w10c w10d` とは違う。

## 4. 利用者の判断が要る点

1. `note-fifth-draft`：Grantham–Smith の Section 4 の記述を原典で確かめるか削るか、日本語版を第 5 稿に合わせるか、そのうえで取り込むか。
2. データのブランチ 2 個は残し続ける（保護の設定やタグを付けるかどうか）。
3. `k59-run` が終わった後の `k59-feas`、`weekend/k59-plan` の扱い（ワークフロー `k53.yml`、`k53_collect.yml` を $k_{53}$ 用と $k_{59}$ 用でどう分けるか）。
4. 取り込み済みのブランチ（`weekend/*`、`first-layers`、`k53-search`）をリモートから消すかどうか（消さなくても害はない）。

## 5. 2026-12-23：$k_{59}$ の取り込みの準備（ブランチ `integrate-k59`）

`main`（8f60b82）から作ったブランチ `integrate-k59` に、次のものをまとめた。`main` への push はこのセッションからは許可されなかった（2026-12-15、12-23）。2026-12-23 に利用者の許可を得て、`integrate-k59` の ee9398c を fast-forward で `main` に入れた（8f60b82 → ee9398c）。この段落の訂正は、その後のコミットにある。

| 取り込んだもの | commit | 中身 | 衝突と解き方 |
|---|---|---|---|
| `k59-run` | origin/k59-run（2026-12-23 の先端） | $h(k_{59})=1$ の計算、記録 `k59/RESULT.md`、`docs/k59_plan.md`、独立監査 `docs/audit_k59.md`、`audit/k59/`、引き継ぎ `docs/handoff_2026-12-21.md`、証拠の保存のワークフロー `k59_archive.yml`、`archive.yml` | `docs/weekend_tasks.md`（add/add）：`main` の版（`k59-run` の版は古い）。`first_layers/lu1.py`（add/add）：`k59-run` の版（`main` の版に `docs/audit_k59.md` の C4 の対応を足したもの）。`.github/workflows/k53.yml`、`k53_collect.yml`：`main` の $k_{53}$ 用の版を残し、`k59-run` の版は `k59.yml`、`k59_collect.yml` として加えた（`name:` と冒頭の注釈だけ変えた） |
| `fix/span-fast-ctl` | cad3d7e | `docs/audit_span_fast.md` の B2 の対応：`k53pipe/span_fast_test.py`、`ctl_run.sh`、`ctl_out.txt`、`k53pipe/span_fast.py` の 4 行（体が $\sum\eta_i$ の値を与えられるようにした。$k_p$ では検査は前と同じ） | なし |
| （このブランチで追加） | — | 類数 1 の統合ノート `paper/class_number_one.tex`、`.pdf`（第 1 稿）、`README.md`、`CLAUDE.md` の更新、この節 | — |

確かめたこと：`main` から変わった既存のファイルは `.github/workflows/k53_combine.yml`、`k53_det.yml`（入力 `p`、既定値 53）、`first_layers/lu1.py`、`k53pipe/det_np.py`（注釈だけ）、`k53pipe/span_fast.py`、`k53pipe/NOTES.md`、`k53pipe/README.md`、`README.md`、`CLAUDE.md`、`docs/branches.md`。証明書ファイル（`cert_*.txt`、`rig_cert_*.txt`）は変わっていない。ワークフローの YAML は全部読み込める。push で起動するワークフローは `verify.yml`（`composite/**`）と、専用のブランチへの push で起動する `k59_archive.yml`（`k59-archive-run`）、`archive.yml`（`evidence-archive-run`）だけで、`main` への push では起動しない。

データのブランチの追加（どれも `main` には取り込まない）：`k59-data`（`k59data/`、`k59cert/`）、`k53-data` の `k53cert/`、`k125-data` の `k125cert/`（証拠の保存、`README.md` の「証拠の保存」）。作業用のブランチ `k59-archive-run`、`evidence-archive-run` はワークフローを起動するためだけのもの。

`main` に入れた後に不要になるブランチ：`k59-run`、`weekend/k59-plan`（`k59-run` に含まれる）、`fix/span-fast-ctl`、`integrate-k59`。`k59-feas` は見積もりの記録（$k_{61}$ を含む）で、取り込んでいない。
