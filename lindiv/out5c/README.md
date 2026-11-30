# $p=5$、$10^6\le\ell<10^7$ の証明書の要約（2026-11-30 夜〜12-01 未明）

説明は `../README_cauchy.md` の §7。独立監査はまだ。

- 証明書のファイル（9 個、合計 118 MB）はリポジトリに置いていない。`python3 cert_gen.py 5 lo hi`（`lo` $=k\cdot10^6$、`hi` $=$ `lo` $+10^6$、$k=1,\dots,9$）で同じファイルを作り直せる。圧縮前の SHA-256 は `sha256.txt`。
- `summary.txt`：`cert_check.py 5 lo hi file --summary` の出力（`p lo hi 素数 n<n_old の layer n<n_c の layer 配置 例外 n_c の最大 R のビット数 判定`）。9 行とも `PASS`。`cert_collect.py 5 1000000 10000000 summary.txt` も `PASS`。
- `h_verify_sample_part*.txt`：監査側の検証器 `audit_p7/h_verify.py` で、全体から層別に無作為に選んだ 58,608 行の円単数の条件を計算し直した結果（失敗 0）。`h_verify_s7_part*.txt`：$s\ge7$ の 36 行の全部（失敗 0）。検証器への入力は、各行を `ell s f nc R [n:R' ...]` に直したもの（`cert_check.py --view`）。
