# $p=5$、$10^6\le\ell<10^7$ の証明書の要約（2026-11-30 夜〜12-01）

説明は `../README_cauchy.md` の §7。独立監査は `../../docs/audit_cert.md`（指摘は反映済み）。

- 証明書のファイル（9 個、合計 118 MB）はリポジトリに置いていない。`python3 cert_gen.py 5 lo hi --search 1`（`lo` $=k\cdot10^6$、`hi` $=$ `lo` $+10^6$、$k=1,\dots,9$。`--search 1` は探索の版を生成時のものに合わせるため）で同じファイルを作り直せる。圧縮前の SHA-256 は `sha256.txt`。GitHub Actions での作り直し（run 46449859623）でも 9 個とも同じ SHA-256 になった。
- `small_*.txt`：`small_ell.py` の出力（定理 1′ の確認）。`README.md` の定理 1 の仮定 $\ell-1>5^s(5^s-1)$ を満たさない 926 個の素数の全部で `ok`。監査側の実装（`../audit_cert/d_thm1p.py`）の結果と一致。
- `summary.txt`：`cert_check.py 5 lo hi file --small small_*.txt --summary` の出力（`p lo hi 素数 n<n_old の layer n<n_c の layer 配置 例外 n_c の最大 R のビット数 定理 1′ が要る素数 判定`）。9 行とも `PASS`。`cert_collect.py 5 1000000 10000000 summary.txt` も `PASS`。**この `PASS` は円単数の条件の計算し直しを含まない**（下の 2 項と監査で別に確かめている）。
- `h_verify_sample_part*.txt`：以前の監査の検証器 `audit_p7/h_verify.py` で、$\ell$ の順に並べて等分した区画から 1 行ずつ無作為に選んだ 58,608 行の円単数の条件を計算し直した結果（失敗 0）。`h_verify_s7_part*.txt`：$s\ge7$ の 36 行の全部（失敗 0）。検証器への入力は、各行を `ell s f nc R [n:R' ...]` に直したもの（`cert_check.py --view`）。この検証器は $R$ の素数性と例外の layer の範囲を見ないので、`cert_check.py` と組で使う。
- 監査（`docs/audit_cert.md`）では、監査側が今回書いた検証器で $s\le6$ の全部の行と $s=7$ の 1 行の円単数の条件を計算し直している（失敗 0）。
