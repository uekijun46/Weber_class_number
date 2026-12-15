# 独立監査：$h(k_{59})=1$ の記録（`k59/RESULT.md`、`docs/k59_plan.md` の §14.1〜§14.7）

監査者：Claude（記録もプログラムも書いていない別のエージェント）、2026-12-15。
対象：ブランチ `k59-run`（HEAD `5e4421d`）の worktree `/home/user/wt/K`。作業ファイルは `/tmp/claude-0/audit59/`。
監査側のプログラムと出力は `audit/k59/`（新規。既存のファイルは変えていない。スクリプトの中のパスは作業場所 `/tmp/claude-0/audit59/` のまま）。
環境：4 コア、15 GB、python-flint 0.9.0、cypari2（PARI 2.19.1）、numpy、scipy、mpmath。

分類：**(A)** 主張を壊す、**(B)** 直す必要があるが主張は残る、**(C)** 小さな点（記述、注釈）。

ここで「証明書」は `k53pipe/fexport.py` が書く `cert.txt`（元 $c+\sum a_i\eta_i$ と $|N|$ の素因数分解を 1 行に 1 個並べたもの）、
「検証器」は `k53pipe/span_fast2.py`（段 (a)(b)）と `k53pipe/det_np.py`（段 (c)）を指す。

## 0. 結論

- **(A) なし。** $p=59$ に固有の点（定数、ビットの上界、表の大きさ、完全分解の判定、剰余次数）に誤りは見つからなかった。
  記録の数値（証明書の SHA-256、$T$ の大きさと SHA-256、欠けなし、823 × 3692、gcd = 1、80 区間、58,012,365 個）は
  Actions のログと、監査側の再計算（証明書の作り直し、$T$ の計算し直し、区間ごとの素数の個数）で確かめた。
- **(B) 1 件**：段 (c) の証拠（`dense.pkl`、剰余、`nmdet_*`、ログ）が Actions の artifact とログにしかなく、保存期間が過ぎると消える（§7 B1）。
- **(C) 6 件**（§7）。

監査側が自分の実装で確かめたこと（§3〜§5）：
1. 証明書を `k59-data`（`04cae9d`）から作り直し、SHA-256 が `509a5e1e…8c32` に一致。
2. 証明書の 299 行（無作為）を PARI で検算：ノルム（59 個の共役の積を $\mathbb{Z}[x]/(\Phi_{59^2})$ で厳密に計算）、
   素因数の素数性と完全分解、全部の素因数 $q\ne59$（3,332 個）について固定した 1 個の素イデアルに入る共役の数が指数に等しいこと。不一致 0。
3. $T$ を証明書から自前のコードで計算し直し、58,566 個、`primes.txt` の SHA-256 `4b680ce1…a50046` に一致。$10^6$ 未満の完全分解素数 1,317 個は全部 $T$ に入る。
4. `kernel2/bound.py` を再実行して出力が一致（4 次と 2 次の $\psi$）。$Y_0=1{,}001{,}023$、1,317 個、惰性素数 299 個、$hR$ を PARI と mpmath で別に計算して一致。
5. 補題 U を PARI で別に実装（離散対数は `znlog`、gcd は $\mathbb{F}_\ell[X]$ で）、$\ell\equiv1 \pmod{59}$ の 185 個と $f=2$ の 422 個全部で、合否と選ばれた $R$ が `k53/luf.c`、`first_layers/lu1.py` と一致。
6. `luf.yml` の 80 区間それぞれで $\ell\equiv1 \pmod{118}$ の素数の個数を PARI で数え直し、全区間で一致（合計 58,012,365）。
7. 段 (a)(b) を手元で再実行し、`dense.pkl` の SHA-256 `43d0976c…e1d5fe` が一致。段 (c) の剰余 4 個を別の実装（int64 と PARI）で計算して `det_np.py` と一致。

## 1. $p=53$ を仮定している箇所がないか（依頼の 1）

まず、検証に使ったファイルが監査済みの版と同じかを確かめた：`k53pipe/{fexport,k53fast,field,verify,span_fast2,det_np}.py`、
`kernel2/{bound,field,scan,gpsi}.py`、`k53/luf.c` は `origin/main` と同一（`git diff --quiet`）。`span_fast2.py` と `span_fast.py` の差は
ダンプ（`SPAN_DUMP`、`SPAN_PRIMES`）の部分だけ。Actions の実行に使ったコミット（`e56ce0c5`、`da98caa`、`b23e7661`、`2023914`）から HEAD までに
これらのファイルの変更はない（`git diff --stat`）。

数値 53、52、2809 などを直接検索した結果、コードでは出てこない（注釈だけ。§7 C3）。$p$ に依存する箇所を個別に見た：

| 箇所 | $p=59$ での確認 |
|---|---|
| 完全分解の判定 `q^(p-1) = 1 mod p^2`（`verify.K.split`、`field.Field.split`、`k53fast.split_primes`、`kernel2/field.py`、workflow の `tcheck`） | 正しい：$\mathrm{Gal}(k_p/\mathbb{Q})=(\mathbb{Z}/p^2)^\times/\mu_{p-1}$ で、$q$ の Frobenius が自明 ⇔ $q\in\mu_{p-1}$ ⇔ $q^{p-1}\equiv1 \pmod{p^2}$。PARI で数え直して $10^6$ 未満 1,317 個（最小 53、137、809、…、最大 999,853）、次は 1,001,023。 |
| 剰余次数（`kernel2/field.py`：分解する素数は次数 1、それ以外は $p$） | 次数 59 は素数なので分解群は自明か全体。$q\ne59$ は完全分解か惰性。$2000$ 未満の惰性素数 299 個（PARI で一致）。 |
| float64 の厳密性 `(p-1)*2^31*2^16 < 2^53`（`det_np.residue`、`span_fast` の段 (c)） | $58\cdot2^{47}\approx2^{52.86}<2^{53}$。`det_np.py` は `need` で確かめる（`-O` でも有効）。行列 `Rf` の成分 $<l<2^{31}$、`Vh` $<2^{15}$、`Vl` $<2^{16}$、和は 58 項。 |
| `det_np` の int64 の配列（`mx < 2^62`） | 係数の最大は 18 ビット（ログの `info`）。 |
| 補助素数 $l\equiv1 \pmod p$、$l<2^{31}$、$w$ は位数 $p$（`primes31`） | $p$ を引数に取る。`combine` で `(l, w) == ls[k]` を確かめる。 |
| `verify.K` の補助素数 $l\equiv1 \pmod{p^2}$、$l\approx2^{61}$、ノルムの上界 $2b^N+1$ | 一般の $p$ で正しい（$|\eta_i|\le p-1$）。 |
| `span_fast.periods`、`periods_irred`（$q$ の $p^2$ を法とする位数 $f$ が 29、58 など） | 一般の $f$ で書かれている。$q=53$（$f=29$）は $q<p$ だが、`base=min(q,200)` の候補多項式などに問題はない（実行は合格）。 |
| `luf.c`：`MAXP 128`、`zp[MAXP*MAXP]`（$\ge 3481$）、`(long)gj*Delta[i]`、$F=2\ell p^2<2^{50}$、128 ビットの乗算 | $p=59$ で範囲内。$\ell<8.1\times10^{10}$ で $F\approx5.6\times10^{14}$、$R<2^{63}$。 |
| `luf.c` の $\ell$ の選び方 `ell % (2p) == 1` | $\ell\equiv1 \pmod{59}$ の奇素数と同値。 |
| `lu1.py`、`lu_small_f59.py`：$\Delta=\{a^p \bmod p^2\}$、$g=1+p$ | $1+p$ は $(\mathbb{Z}/p^2)^\times/\mu_{p-1}$（位数 $p$）の生成元。 |
| $p-1=58$ の約数 $\{1,2,29,58\}$、$\ell=2$ の位数 | $59\equiv3 \pmod8$ なので 2 は平方非剰余で位数 58。位数 29 の最小の素数は 3（$3^{29}\approx6.9\times10^{13}$）。 |
| `kernel2/field.py`：判別式 $D=p^{2(p-1)}$、位数 $p$ の指標 $p-1$ 個（導手 $p^2$）、$QI^n=2000^{59}$ | 正しい。$hR$ を独立に計算（§4）。 |
| `merge_dedupe.py` | $p$ に依存しない。重複の除去は健全性に関係しない（どの部分集合の関係式も正しい）。 |

## 2. ワークフローの変更と Actions のログ（依頼の 2）

`git log -p` で `.github/workflows/k53_det.yml` の 2 個の変更（`2023914`、`e0ede06`）を読んだ。
- 入力 `p`（53 か 59 以外は失敗）、`k<p>-data` から読む、`SPAN_PRIMES` で $T$ を書き、`ymax` 未満の完全分解素数が全部 $T$ にあるかを確かめる（なければ `SystemExit(1)`、`set -euo pipefail` でパイプも失敗になる）。artifact に `primes.txt`、`primes.sha256`、`tcheck.txt` を足した。
- $p=59$ のとき `merge_dedupe.py` で重複を除き、`OK` でなければ失敗。
- 問題は見つからなかった。`tcheck` の判定は検証器と同じ式だが、監査側で PARI で別に数えて一致（§3）。

**prep（run 49506341557、job 152409397245、commit `e56ce0c5`）**：入力 `TAGS: r1 … r8`、`P: 59`、`YMAX: 1000000`。
`k59-data` の取得は 09:19:28 UTC、`k59-data` の HEAD `04cae9d` は 09:17:17 UTC のコミットで、今も HEAD（取得したのはこのコミット）。
ログ：`read 1323100, distinct 1316150, repeats 6950, … different |N| or large primes 0` / `OK`、`written 69863`、
`509a5e1efe6295e7125cee956435fdffdeba48218490bbd2bd83f9ca7dfe8c32 ../cert.txt`、
`relations verified (norms and prime ideal factorizations): 69863; primes: 58566`、
`(a) T: 58566 primes (smallest 53, largest 9995772967); rows: 69863`、`(b) pivots: 57743; remaining: 823 primes, 3692 rows`、
`dense.pkl` `43d0976c…e1d5fe`、`primes.txt` `4b680ce1…a50046`、`set 1: … primes needed 28943`、`set 2: … 29493`、
`p = 59 ; T: 58566 primes …; split primes below 1000000 : 1317 ; missing from T: none`。**RESULT.md の記述と一致。**

**res**：19 job のうち完了 5（1:9228:12304、1:12304:15380、1:24608:27684、1:27684:28943 + 2:0:1817、2:20273:23349）、取り消し（時間切れ）14。RESULT.md の「15 of the 19」と §14.6 の「4 job」は 5/14 の誤り（§7 C1。結果には影響しない）。
**埋める回（run 49588980053、commit `da98caa`）**：`dense_run` 49506341557 の artifact（digest `27bb2bbd…`）を使い、19 job とも成功。剰余ファイルの見出しのダンプのハッシュは `combine` で確かめられる。

**combine（run 49614904054、job 152794041863、commit `b23e7661`）**：同じ artifact（digest `27bb2bbd…`）、`RUNS: 49506341557 49588980053`、`SETS: 1 2`。
ログ：`dense.pkl` と `cert.txt` の SHA-256 は上と同じ、`commit e56ce0c5`、`set 1: K 28943, have 28943, missing ranges: none`、
`set 2: K 29493, have 29493, missing ranges: none`、`set 1: |Nm det| has 48686 digits (28943 primes, 4 extra residues agree)`、
`set 2: |Nm det| has 50453 digits (29493 primes, 4 extra residues agree)`、`gcd = 1`、`PASS: the gcd is a power of p`。
「unterminated last line」の削除は 0 件。追加の剰余 4 個（番号 $K..K+3$）は剰余ファイルの範囲外なので combine の中で計算し直したもの。**RESULT.md の記述と一致。**

**luf（run 49458751963、commit `2023914`、`luf.c` は HEAD と同一）**：20 job のログを全部取り、`# luf` の行を集めた：80 行、全部 `p=59`、
区間は $[3, 81000000000)$ を隙間なく覆う、`FAIL` 0、個数の和 58,012,365、チェックサムの和 9699556223614920363（summary job の出力と一致）。
2 個目の $R$ が要った $\ell$ は全体で 1 個（$[3,1.0125\times10^9)$ の区間、§5 の $\ell=4013$）。

## 3. 証明書の作り直しと行の検算（依頼の 3）

- `git fetch origin +k59-data:refs/remotes/origin/k59-data`（`04cae9d`）、`rels_r1` … `rels_r8` を展開し、ワークフローと同じ順（`rels/rels_*.pkl` の glob、r1〜r8）で
  `k59/merge_dedupe.py` → `k53pipe/fexport.py 59`。ログは Actions と同じ（1,316,150 本、2-core 111,590 行、イデアルの確認で 14,268 行が落ちて 69,863 行）。
  **SHA-256 は `509a5e1efe6295e7125cee956435fdffdeba48218490bbd2bd83f9ca7dfe8c32` で一致。**
- **行の検算（`audit/k59/rowcheck.py`、`rc.gp`、PARI）**：$g$ を $(\mathbb{Z}/59^2)^\times$ の最小の生成元（2）、$H=\{g^{59t}\}$ として
  $\eta_i=\sum_{h\in H}\zeta^{g^ih}$ を自前で作り、$\alpha=c+\sum a_i\eta_i$ の共役 $\sigma^j\alpha$（$\zeta\mapsto\zeta^{g^j}$）59 個の積を
  $\mathbb{Z}[x]/(\Phi_{3481})$ で計算（結果が定数であることも確かめる）。各素因数は PARI の `isprime` と $q^{58}\equiv1 \pmod{3481}$ を確かめ、
  $q\ne59$ は $\mathbb{F}_{q^f}$（$f$ は $q$ の $3481$ を法とする位数）で位数 3481 の $z$ を取り、$\sigma^j\alpha \mapsto c+\sum a_i E_{i+j}$ が 0 になる $j$ の数が
  指数 $k$ に等しいかを数えた（$k=1$ も含め全部）。種 11、12、13 で 100 行ずつ、重複を除いて 299 行、素イデアルの数え 3,332 回（うち指数 2 以上 353）、
  **不一致 0**（ノルムは符号を除いて比べた。証明書は $|N|$ を書く）。59 を含む行は 66 行。
- この数えが本当に区別することの確認（`neg.py`）：`k59-data` の関係式のうち $53^2\,\|\,N$ のもの 300 本で、共役の数は 2 が 287 本、1 が 13 本
  （$\mathfrak{P}^2$ に入る元。`fexport.py` が落とす種類、§14.4 の説明と合う）。
- 数え $=k$ なら各素イデアルでの付値は 1 で、$\alpha$ の素イデアル分解は証明書の行から決まる（$v_q(N\alpha)=\sum_j v_{\mathfrak{P}_j}(\alpha)$、剰余次数 1）。

## 4. 上界（依頼の 4）

- `kernel2/` で `python3 bound.py 59 1e6 "626268/10000000,398679/100000,-9492/10000"` を再実行：時間の表示以外 `kernel2/out/R_k59_1e6_deg4.txt` と同じ
  （`h < [7.682301962e+10 +/- 2.62]`）。2 次の $\psi$（`5819/100000,376724/100000`）も `R_k59_1e6_quad.txt` と同じ（`h < [8.037101654e+10 +/- 0.681]`）。
- 表示は球なので、上界そのもの（`hb`、`.upper()` の値）を 25 桁で出させた（`bound.py` の写しの表示だけ変えたもの、ファイルは変えていない）：
  **$hb = 76{,}823{,}019{,}617.385\ldots$**。よって $h<7.682301962\times10^{10}$ は正しく、`lu_small_f59.py` の $B=76{,}823{,}019{,}622$ も $hb$ より大きい（§7 C2）。
- 仮定の一致：`bound.py` の仮定は「`split_primes_below(59, 10^6)` の 1,317 個の上の素イデアルが全部単項」、加えて 59 の上の素イデアル（$N(1-\zeta_{59^2})$ で生成）と
  2000 未満の惰性素数（$q\mathcal{O}_K$ が素イデアル）。§2、§3 の $T$ はこの 1,317 個を全部含む。
- $Y_0$ と個数：PARI で $10^6$ 未満の完全分解素数 1,317 個、$10^6$ 以上で最初の完全分解素数 1,001,023（$=Y_0$）、2000 未満の惰性素数 299 個。一致。
- $hR$：$hR=\prod_{\chi}\frac12\bigl|\sum_{a}\chi(a)\log|1-\zeta_{3481}^a|\bigr|$（位数 59 の指標 58 個）を mpmath（30 桁）で計算して $6.80156954607108\times10^{84}$、
  Arb の値 `[6.80156954607108e+84 +/- 9.95e+68]` と一致（浮動小数による照合で、証明ではない）。$G_M^\psi$ は計算し直していない（プログラムは $p=53$ の監査と同じで、$n$ に依存するのは誤差の上界の一般式だけ）。

## 5. $\ell$ の判定（依頼の 5）

- **独立実装（`audit/k59/lu.gp`、`run.py`）**：$R\equiv1 \pmod{2\ell\cdot59^2}$ を $t=1,2,\dots$ の順に、PARI の `isprime` で素数のものを最大 20 個、
  $z$ は $x=2,3,\dots$ で $x^{(R-1)/59^2}$ の位数が $59^2$ になる最初のもの（`lu1.py`、`luf.c` と同じ規則）、$\omega$ は位数 $\ell$ の元、
  $d_j=\log_\omega\bigl((\sigma^j\eta)^{(R-1)/\ell}\bigr)$ を `znlog` で求め、$\gcd(\sum_j d_jX^j,\Phi_{59})$ を $\mathbb{F}_\ell[X]$ で計算。`luf.c` の「指数の Horner」とも `lu1.py` の表とも違う方法。
- $f=1$：$[3,8.1\times10^{10})$ に散らした 185 個（$10^3$ 未満 2、$10^3$〜$10^6$ 34、$10^6$〜$10^9$ 35、$10^9$ 以上 114。最小 709、最大 80,337,954,161）。
  全部合格し、選ばれた $R$ と試した個数が `./luf 59 ℓ ℓ+1 list` と **全部一致**。
- $f=2$：$\ell\equiv-1 \pmod{59}$、$\ell^2<B$ の 422 個（最大 277,063。`lu_small_f59.py` の個数と一致）全部で合格し、$R$ が `lu1.check` と **全部一致**。
- 否定側の一致：`luf.c` で 2 個目の $R$ が要った $\ell=4013$ について、独立実装でも最初の $R=502{,}893{,}109$ は不合格、2 個目 $R=782{,}278{,}169$ で合格。
- 区間の素数の個数：80 区間それぞれで $\ell\equiv1 \pmod{118}$ の素数を PARI の `forprimestep` で数え、`luf.c` の `checked` と全区間で一致（合計 58,012,365。`count_out.txt`）。ふるいの取りこぼしはない。
- `luf.c 59 3 300000` のチェックサム 5076409483752（452 個）も再現した。
- 位数：$58$ の約数 $1,2,29,58$。$f=29$ の最小の素数は 3 で $3^{29}>B$。$\ell=2$ は $f=58$、$2^{58}>B$。$f=58$ の素数はすべて $\ge2$。よって $f\ge29$ は何も要らない。

## 6. RESULT.md の 1〜4 の論理（依頼の 6）

1. 段 (c) の gcd = 1 から「$T$ の素数の上の素イデアルが生成する類群の部分群は自明」（`span.py` の議論、$p=53$ で監査済み。$p$ の冪の例外（岩澤）は使っていない）。
   $T\supseteq\{10^6$ 未満の完全分解素数$\}$ は §2、§3 で確かめた。59 の上の素イデアルは証明書の行から外され（事実 (2)）、上界のモノイドにも単項として入る。
   よって `bound.py` の仮定が成り立つ。惰性素数は $q\mathcal{O}_K$ が素イデアルなので単項、2000 以上の惰性素数はノルム $\ge2000^{59}>Y_0$。分岐する素数は 59 だけ。抜けはない。
2. $h<hb=7.6823019618\times10^{10}$。
3. $h>1$ なら素数 $\ell\mid h$ があり、階数定理（$\ell\ne59$ のとき、$\mathrm{Cl}(k_{59})$ の $\ell$ 部分は $\mathbb{Z}_\ell[G]/(N_G)\cong\mathbb{Z}_\ell[\zeta_{59}]$ 上の加群で、
   この環は剰余体 $\mathbb{F}_{\ell^f}$ の不分岐な離散付値環の直積。$N_G$ が消えるのは $h(\mathbb{Q})=1$ による）で $\ell^f\le h<hb$。
   $f=1$：$\ell<hb<8.1\times10^{10}$ は全部 `luf.c` で合格。$f=2$：422 個合格。$f\in\{29,58\}$：該当なし。$\ell=59$：岩澤の定理（$k_{59}/\mathbb{Q}$ は 59 次の巡回拡大で、分岐する素数は 1 個、$h(\mathbb{Q})=1$）。
   補題 U は $\ell$ が奇数で $\ell\ne p$ を要し、$\ell=2$ は位数で除かれている。
4. よって $h=1$。論理に抜けは見つからなかった。

補足：段 (a)(b) は手元で計算し直して `dense.pkl` の SHA-256 が一致した（§8）。段 (c) の剰余は 4 個だけ別の実装で照合し、残りは計算し直していない（Actions で数百コア時間）。
段 (c) の gcd = 1 は Actions のログ（上の 3 個の run）による。

## 7. 指摘

### (B)
- **B1. 段 (c) の証拠が消える。** `dense.pkl`（artifact `k53-dense`）、剰余（`k53-res-*`）、`nmdet_*_set*.txt`（`k53-combine-result`）と run のログは
  GitHub の保存期間（公開リポジトリの既定で 90 日）が過ぎると消える。証明書は `k59-data` から作り直せるので段 (a)(b)(c) を再実行することはできるが、
  「gcd = 1 を得た」記録そのもの（`nmdet` の 2 個の値、combine のログ）は残らない。$k_{53}$ も同じ状況と思われる。
  直し方：combine のログの要所と `nmdet_*_set*.txt`（各 5 万桁、数十 KB）、`primes.txt` をリポジトリかデータ用ブランチに保存し、SHA-256 を RESULT.md に書く。主張は残る。

### (C)
- **C1.** RESULT.md の「15 of the 19 jobs stopped at the time limit」と §14.6 の「4 job が範囲を終え、15 job は…上限で止まった」：実際は完了 5、取り消し 14
  （§14.6 が「9228:15380」としているのは 2 個の job）。結果には影響しない。
- **C2.** `h < 7.682301962e10` は Arb の球（半径 2.62）の中央の表示で、それだけでは安全な向きの丸めになっていない。上界そのものは $76{,}823{,}019{,}617.39$（§4）で、
  記述は正しい。`bound.py` は `hb` を上に丸めた 10 進で出す（または RESULT.md に $7.6823020\times10^{10}$ などと書く）とよい。
- **C3.** 注釈が $p=53$ のまま：`det_np.py` の docstring「52 * 2^31 * 2^16 < 2^53」（$p=59$ では $58\cdot2^{47}<2^{53}$、コードの `need` は一般の $p$ で正しい）、
  `k53_det.yml` の冒頭「PASS if a power of 53」、`k53_combine.yml` の「k_53」。
- **C4.** `first_layers/lu1.py` の `check` は、$z$（位数 $p^2$）と $\omega$（位数 $\ell$）の探索が `range(2, 1000)` で見つからなかったときに検査せずに進む。
  $p=59$ の 422 個では、独立実装（見つかるまで探す）と $R$ が全部一致したので影響はない。`luf.c` は見つからなければその $R$ を不合格にする。
- **C5.** `merge_dedupe.py` の入力順は glob の辞書式順。タグが r10 以上になると r1, r10, r2, … の順になり、証明書のバイト列（SHA-256）が変わる。
  健全性には関係しない（重複は全部同じ $|N|$ と大きい素数）。再現の手順に「glob の順」と書いておくとよい。
- **C6.** RESULT.md 項目 3 の「$f=29$: $3^{29}>7.7\times10^{10}$」は「位数 29 の最小の素数は 3」という前提を書いていない（3 の位数は 29 で正しい）。

## 8. 段 (a)(b) の手元での再実行と段 (c) の剰余の照合

- 作り直した `cert.txt` で `SPAN_DUMP=… SPAN_PRIMES=… OPENBLAS_NUM_THREADS=1 python3 -O span_fast2.py cert.txt --timing --nogrh` を手元（1 コア）で実行
  （18:53〜19:45 UTC、periods 956 秒）：`relations verified … 69863; primes: 58566`、`(a) T: 58566 primes (smallest 53, largest 9995772967)`、
  `(b) pivots: 57743; remaining: 823 primes, 3692 rows`。**`dense.pkl` の SHA-256 `43d0976ce56222f56a766fd34b0c4b34769b432e8f14b3f96745ad8706e1d5fe`、
  `primes.txt` の `4b680ce1…a50046` とも Actions と一致**（`audit/k59/span_ab_local.txt`）。
- 段 (c) の剰余の照合（`audit/k59/resid.py`）：この `dense.pkl` の集合 1、2 について、行列の成分の評価を int64 の厳密な計算
  （係数 $<2^{20}$ を確かめ、和は $<58\cdot2^{20}\cdot2^{31}<2^{57}$）で行い、$w$ は PARI の `znprimroot` から作る（4 個のうち 3 個は `det_np.py` と違う 1 の 59 乗根、1 個は偶然同じ。
  $\mathrm{Nm}$ は $w$ の選び方によらない）、行列式は PARI の `matdet`（$\mathbb{F}_l$ 上）。`det_np.py res` の値と比べた：
  集合 1 の番号 0、1（$l=2147482591$、$2147482237$）、集合 2 の番号 29491、29492（$l=2110862471$、$2110859521$）で **4 個とも一致**
  （`r_1_0.txt`、`r_2_end.txt`）。$p=59$ での float64 の評価（$58\cdot2^{47}<2^{53}$）が正しく働いていることの確認になる。
  全部の剰余（約 58,000 個）の計算し直しはしていない。

## 9. 確かめていないこと

- 段 (c) の剰余の大部分と CRT の値、gcd（Actions のログによる。照合したのは剰余 4 個）。
- `kernel2` の $G_M^\psi$ と NEG の独立な計算（$hR$ だけ照合）。
- `k59s.c` などの探索側（証明には入らない。関係式は段 (a) と §3 で確かめ直している）。
- 文献の確認（RESULT.md の「$h(k_{59})$ は知られていなかった」）。
