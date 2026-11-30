# Weber_class_number

$\mathbb{Q}$ の円分 $\hat{\mathbb{Z}}$ 拡大の部分体の類数を、GRH を仮定せずに決めるための計算と証明。

状態：作業中・未査読（2026-11-23 時点）。

## 記号と用語

- $k_m$ は、$\mathbb{Q}$ の円分 $\hat{\mathbb{Z}}$ 拡大の $m$ 次の唯一の部分体を表す。$k_1=\mathbb{Q}$ で、$k_d\subset k_m$ は $d\mid m$ と同値。
- $m=p^n$ のとき、$k_{p^n}$ は円分 $\mathbb{Z}_p$ 拡大の第 $n$ layer。素数冪は必ず $k_{7^2}$ のように冪の形で書く。
- $m$ が素数冪でないとき、$k_m$ を「合成数次の layer」と呼ぶ。$k_6=k_2k_3$ など。
- 他の文献との対応：$k_{p^n}=\mathbb{B}_{p,n}$（Miller）、$k_{2^n}=\mathbb{B}_n$（$p=2$ の文献）、$k_m=\mathbb{Q}(m)$（Gras）。
- 「証明書」は、完全分解する素数 $p$ ごとに与える、ノルムが $\pm p$ の整数 $\alpha\in O_K$ のこと。「検証器」は、証明書と解析的な上界を計算し直すプログラムのこと。
- スクリプト名、ディレクトリ名（`B72/` など）、古い報告（`docs/literature.md`、`docs/audit.md`）には、以前の記号 $B_{p,n}$、$\mathbb{Q}(m)$、「層」「合成層」が残っている。

当面の対象は素数冪次の $k_{p^n}$。合成数次の結果（3 節）は保留。

## 1. $h(k_{7^2})=1$（49 次、導手 343）

GRH を使わない証明の計算部分が揃い、検証器の第三者監査も済んだ（`docs/audit_b72.md`）。到達できた文献の範囲では先行結果は見つかっていない。

### 証明の段

1. **証明書。** $p\le 2.2\cdot10^7$ かつ $p^6\equiv1 \pmod{343}$ をみたす素数（$k_{7^2}$ で完全分解する素数）は 28,381 個ある。そのすべてに、$|N(\alpha)|=p$ となる $\alpha\in O_{k_{7^2}}$ がある。よって、これらの $p$ の上の素イデアルはすべて単項。
2. **解析的な上界。** Miller の補題（arXiv:1410.2921, Lemma 2.2）を $c=80$ で使う。

| 量 | 値 |
|---|---|
| 積分 $I(80)$ | $\le 1.2651137825$ |
| 素数についての和 | $\ge 1.4092610134$ |
| $B$ | $\ge 0.0360122$ |
| 類数 | $h<160.7121$ |

3. **階数定理。** Masley の Cor. 2.15（巡回拡大 $E/F$ に対する一般形）と $h(k_7)=1$ より、素数 $\ell\ne7$ が $h$ を割れば $\ell^{\mathrm{ord}_{49}(\ell)}\mid h$。その最小値は $\ell=197$ のときの 197。
4. **岩澤の定理**より $7\nmid h$。
5. $h<160.7121<197$ なので $h=1$。

### 確認の状況

- 検証器 `B72/verify_cert.py`（FLINT と Arb、PARI 不使用）が全行と上界を確認。
- `audit/b72_indep_check.py`：全行を PARI の別経路（極大整環への所属と終結式）で再確認。
- 第三者監査（`docs/audit_b72.md`）：補題の定数と仮定を文献と照合。積分と素数についての和を別の方法（テイラーモデル、区間演算）で再計算し一致。全行を別実装で再確認。$h(k_7)=1$ を `bnfcertify` で無条件に確認。
- 監査の指摘で直した点：検査を `assert` から明示的な失敗に変更。表示する数値を安全な向きに丸めるよう変更（以前の表示「$h<160.71$」は丸めのため不等式として正しくなかった。正しくは $h<160.7121$）。

### 再現

```sh
pip install python-flint cypari2
cd B72 && python3 verify_cert.py cert*.txt        # 約 40 分
cd .. && python3 audit/b72_indep_check.py 0 1      # 約 12 分
```

証明書の生成は GitHub Actions（`b72-certificates`）で行った。PARI の `bnfinit` と `bnfisprincipal` は生成元の探索にだけ使っている（1 素数あたり平均 13 秒）。単項でない素イデアルは 1 つも現れなかった。

### 前提として信頼しているもの

Miller の補題、Masley の階数定理、岩澤の定理、$h(k_7)=1$、FLINT / Arb / PARI の実装の正しさ。

### 文章

`paper/k49.tex`（英語の下書き）。

## 2. 生成元の求め方の改良と $k_{3^4}$

PARI の類群計算を使わず、小さい元 $c+\sum a_i\eta_i$（$\eta_i$ は Gauss 周期）のノルムの素因数分解から単項性を導く方法を `relations/` に実装した。詳細は `relations/README.md`。

- **$k_{7^2}$**：2 つ目の証明書（2.4 MB）で $h<152.0639<197$。検証は約 9 秒、探索は 2 コアで約 20 分。
- **$k_{3^4}$（81 次、導手 243）**：$3\cdot10^{10}$ 未満の完全分解素数 16,049,777 個すべてに検証済みの行があり、上界は $h<99.8767<163$（$c=100$）。$k_{3^4}=\mathbb{Q}(\zeta_{243})^+$ で、GRH 下でしか知られていなかった。検証器と論理の独立監査（`docs/audit_relations.md`）で、証明を壊す誤りは見つからなかった。真部分体の類数 1 も文献に頼らずに確かめた（`relations/subfields.py`）。MathSciNet での確認でも先行結果は見つからなかった。文章化はこれから。
- **定数倍の改良と $k_{29}$ の試行**：`docs/improvements.md`。分岐する素数の項を足すと上界は $h(k_{3^4})<65.92$、$h(k_{7^2})<93.94$ になる（ノートでは未使用）。$k_{29}$ は全区間が通り、$h(k_{29})<42.7877<59$（`relations/README.md`。監査はこれから）。
- **$k_{23}$**：Chakkour の先行する主張（未査読）を、こちらの方法で再現した。$5\cdot10^7$ 未満の完全分解素数 130,425 個すべてで、$h<30.1354<47$。探索は約 8 コア分（`relations/README.md`）。
- **ノートの第一稿**：`paper/k49_k81.tex`（$k_{3^4}$、$k_{7^2}$、$k_{29}$ を新しい方法でまとめたもの）。
- 小さい元のノルムの大きさは $p$ で決まる。$p$ が小さいほど小さい（`explore/norm_yield.py`）。

| 体 | 次数 | 小さい元のノルムの中央値 |
|---|---|---|
| $k_{3^4}$ | 81 | $10^{12}$ |
| $k_{7^2}$ | 49 | $10^{18}$ |
| $k_{29}$、$k_{31}$ | 29、31 | $10^{20}$、$10^{22}$ |
| $k_{37}$、$k_{47}$ | 37、47 | $10^{28}$、$10^{38}$ |
| $k_{5^3}$、$k_{11^2}$ | 125、121 | $10^{35}$、$10^{57}$ |

### GRH を仮定する結果（無条件の結果とは別）

- **$k_{37}$（2026-11-25）**：GRH を仮定すると $h(k_{37})<2.4082<149$、したがって $h(k_{37})=1$。仮定なしの部分は「完全分解素数 3,832 個の上の素イデアルがすべて単項」で、多数の関係式の $\mathbb{Z}[\zeta_{37}]$ 上の線形代数で示す（`relations/span.py`、証明書 `relations/k37_1/span_cert.txt`）。生成元も単数も求めない。PARI は使わない。詳細は `docs/grh.md` の §6。
- **$k_{41}$（2026-11-25）**：同じ方法で、仮定なしに「完全分解素数 4,434 個の上の素イデアルがすべて単項」、GRH を仮定して $h(k_{41})<2.3768<83$（`relations/k41_1/`、`docs/grh.md` の §7）。
- **$k_{43}$（2026-11-25）**：同じ方法で、仮定なしに「完全分解素数 3,528 個の上の素イデアルがすべて単項」、GRH を仮定して $h(k_{43})<2.2505<173$（`relations/k43_1/`、`docs/grh.md` の §8）。
- **$k_{47}$（2026-11-26）**：同じ方法で、仮定なしに「完全分解素数 9,154 個の上の素イデアルがすべて単項」、GRH を仮定して $h(k_{47})<1.8753<283$（`relations/k47_1/span_cert2.txt`、`docs/grh.md` の §9）。
- 4 個とも独立監査が済んだ（`docs/audit_k37.md`、`docs/audit_k41_k43.md`、`docs/audit_k47.md`：証明を壊す誤りなし）。文献は MathSciNet で確認した（`docs/literature.md` の追記：GRH 下の既知の第 1 layer は $k_{31}$ まで）。ノート `paper/k49_k81.tex` の第 7 節にまとめてある。
- $k_{53}$ は同じ探索では届かなかった（`docs/grh.md` の §10）。

## 3. 合成数次の layer（保留）

$m=6,10,12,14,15,18,20,21,22,24,26,28,36$ で、`composite/` の検証器が $h(k_m)=1$ の上界条件に合格している。方法と数値の独立監査は `docs/audit.md`、文献照合は `docs/literature.md`。$m=6,10,12,18,24$ は既知。残り 8 個は、到達できた文献では GRH 下の記載しか見つかっていない。

類数が 1 でない既知の例（Gras の論文の脚注と Fukuda のスライドによる）：

- $p\mid m$ の型：$31\mid h(k_{2\cdot31})$、$73\mid h(k_{3\cdot73})$（Horie 2001）、$1546463\mid h(k_{2\cdot1546463})$、$18433\mid h(k_{2^8\cdot18433})$、$114689\mid h(k_{2^{10}\cdot114689})$、$487\mid h(k_{3^4\cdot487})$、$238627\mid h(k_{3^4\cdot238627})$、$2251\mid h(k_{5^2\cdot2251})$。
- $p\nmid m$ の型：$107\mid h(k_{2\cdot53})$（Aoki–Fukuda）。
- これらを含む $k_m$ も類数が 1 でない。次数が最小の既知の例は $m=62$。

再検証（約 2 分）：`cd composite && sh rig_run_all.sh`。

## 4. 全 layer での $\ell$ 非可除性（$p=5$、$p=7$）

類数 1 の表とは別の方向の結果（2026-11-26、2026-11-30 に追加、未査読）。詳しくは `lindiv/README.md`（$p=5$）と `lindiv/README_p7.md`（$p=7$）、独立監査は `docs/audit_lindiv.md`、`docs/audit_lindiv_p7.md`（どちらも主張を壊す誤りなし）。

- **$p=5$、系 A.** $10^6$ 未満の素数は、どの $n$ でも $h(k_{5^n})$ を割らない。
- **$p=5$、系 B.** $\ell\not\equiv1 \pmod{25}$ かつ $\ell^4\not\equiv1 \pmod{125}$ なら、$\ell$ はどの $n$ でも $h(k_{5^n})$ を割らない（素数の 92 %）。
- **$p=7$、系 A7.** $10^6$ 未満の素数は、どの $n$ でも $h(k_{7^n})$ を割らない。
- **$p=7$、系 B7.** $\ell^6\not\equiv1 \pmod{49}$ なら、$\ell$ はどの $n$ でも $h(k_{7^n})$ を割らない（素数の $6/7$）。$\ell \bmod 49\in\{19,31\}$ かつ $\ell^6\not\equiv1 \pmod{343}$ でも同じ（2026-11-30、合わせて素数の $44/49\approx89.8$ %。この部分は独立監査がまだ）。
- $\ell=2$ は Ichimura–Nakajima、$\ell=p$ は岩澤、系 B と系 B7 の大きい $\ell$ は Morisawa–Okazaki (2016) の Theorem A による。
- 方法：大きい $n$ は、鏡映定理と Stickelberger の定理で一般 Bernoulli 数の非消滅に帰着し、$\mathbb{Z}[\sqrt{-1}]$（$p=5$）、$\mathbb{Z}[\zeta_3]$（$p=7$）のイデアルの格子の被覆半径の評価で示す。小さい $n$ は、円単数が $\ell$ 乗でないことを補助素数での還元で示す（$\ell$ ごとに 1 行の証明書）。
- 既知の結果との関係（2026-11-30、`lindiv/README.md` の §8.1）：大きい $n$ の定理に当たる評価は Horie–Horie (2009) の Lemma 3 として既知（$p=7$ ではそちらの方がよい）。合同条件のうち $s=1$ で $f\in\{p-1,(p-1)/2\}$ の類（$p=5$ で 60 %、$p=7$ で $4/7$）は Horie、Horie–Horie (2009) で既知。文献に見つからなかったのは、系 A、系 A7（$10^6$ 未満の全部）と、$p=5$ の $(s,f)=(1,1),(2,4),(2,2)$、$p=7$ の $(1,1),(1,2),(2,6)$ の類。方法は $p=2$ の Fukuda–Komatsu、$p=3$ の Morisawa と同じ型で、新しさは主張しない。

- 閾値の改良（2026-11-30、`lindiv/README_cauchy.md`、独立監査 `docs/audit_cauchy.md`：主張を壊す誤りなし）：Fukuda–Komatsu、Morisawa が $p=2,3$ で使った議論（Sinnott–Washington の短い式と Cauchy 型の行列）を $p=5,7$ に移し、$n_c(\ell)\le n<$（今の閾値）の layer を、$(\ell,n)$ ごとの配置の証明書（`lindiv/cfg/`、検査 `cfg_check.py`）で扱う。$\ell<10^6$ では、円単数で確かめる layer が $p=5$ で 43 %、$p=7$ で 40 % に減る。上の 4 つの主張は今の証明書だけで成り立っており、これには依存しない。上限を上げる計算（`lindiv/README_cauchy.md` の §7、2026-11-30 夜〜12-01、独立監査 `docs/audit_cert.md`）：$p=5$、$10^6\le\ell<10^7$ の 586,081 個の素数について、$n<n_c(\ell)$ の円単数の証明書と $n_c\le n<$（今の閾値）の配置を作り（`cert_gen.py`）、検査 `cert_check.py` が全部合格。監査で、定理 1 の仮定 $\ell-1>5^s(5^s-1)$ を満たさない 926 個の素数に定理 1′ の確認が要ることを指摘され、行って全部成立（`lindiv/out5c/small_*.txt`、監査側の実装と一致）。円単数の条件は、監査側の実装で $s\le6$ の全部の行が計算し直されている（$s\ge7$ の 36 行は著者が別の検証器で）。これで、**$10^7$ 未満の素数はどの $n$ でも $h(k_{5^n})$ を割らない**（系 A の上限が $10^6$ から $10^7$ に上がる。未査読、人による確認はまだ）。証明書（118 MB）はリポジトリに置かず、要約と SHA-256 を `lindiv/out5c/` に置いた。GitHub Actions での作り直し（`.github/workflows/lindiv.yml`）でも同じ SHA-256。$p=7$ の同じ範囲は Actions で実行中（独立監査はまだ）。

再検証：`cd lindiv && python3 check_complete.py 1000000 out/u_0.txt out/u_1.txt --recheck 400`（$p=5$、約 15 秒）、`python3 check_complete3.py 7 3 1000000 out7/u_a.txt out7/u_b0.txt out7/u_b1.txt --recheck 300`（$p=7$）、`python3 check_complete3.py 7 1000000 100000000 class26 out7/c26_0.txt.gz out7/c26_1.txt.gz --recheck 600`（$p=7$ の $(2,6)$ の類、約 1.5 分）。

## 構成

| 場所 | 内容 |
|---|---|
| `B72/` | $k_{7^2}$ の証明書、生成 `gen_cert.py`、検証 `verify_cert.py` |
| `paper/` | $h(k_{7^2})=1$ のノートの下書き |
| `docs/` | 監査報告 `audit_b72.md`（$k_{7^2}$）、`audit_relations.md`、`audit_relations_2.md`（`relations/` と $k_{3^4}$）、`audit.md`（合成数次）、文献照合 `literature.md` |
| `audit/` | 監査と独立確認のスクリプト |
| `relations/` | 小さい元の関係式による単項性の証明。$k_{7^2}$ の 2 つ目の証明書、$k_{3^4}$ の途中経過 |
| `composite/` | 合成数次の検証器と証明書 |
| `lindiv/` | $p=5$、$p=7$ の全 layer での $\ell$ 非可除性：ノート `README.md`、`README_p7.md`、証明書 `out/`、`out7/`、生成 `units2.py`、`units3.py`、検査 `check_complete.py`、`check_complete3.py`、監査側のスクリプト `audit/`、`audit_p7/` |
| `explore/` | 探索用スクリプト（浮動小数、非厳密） |
| `.github/workflows/` | 合成数次の再検証（push 時）、$k_{7^2}$ の証明書生成（手動起動） |

## 未確認の点

- 新規性は、到達できた文献の範囲での確認。Hakkarainen の表、Horie と Morisawa の $\mathbb{Z}_p\times\mathbb{Z}_q$ 拡大の論文は未読。
- van der Linden (1982) と Miller (J. Number Theory 2015) は原論文の PDF で確認した（`docs/literature.md`）。Masley、Poitou、Bauer、Miller の他の論文は、要約やレビュー経由で読んだだけ。
- $k_{3^4}$：公開した全行を別の実装（PARI）でも検証し直し、修正後の検証器は再監査を受けた（`relations/README.md`、`docs/audit_relations_2.md`）。人による確認はまだ受けていない。
- すべて未査読。
