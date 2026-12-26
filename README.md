# Weber_class_number

> **For readers of the note:** the programs and certificates for the note *Class number one for some layers of cyclotomic ℤ_p-extensions of ℚ* are in https://github.com/uekijun46/class-number-one. This repository is the working repository; it also contains other notes and the records of the work, mostly in Japanese.

$\mathbb{Q}$ の円分 $\hat{\mathbb{Z}}$ 拡大の部分体の類数を、GRH を仮定せずに決めるための計算と証明。

状態：作業中・未査読（2026-12-23 時点。ブランチの整理と取り込みの記録は `docs/branches.md`）。

**類数 1 の結果のいちばん新しいノートは `paper/class_number_one.tex`（統合ノート、第 1 稿、2026-12-23、19 ページ）。** $m\in\{23,29,31,37,41,43,47,7^2,53,59,3^4,5^3\}$ の 12 個の体について、GRH を使わない $h(k_m)=1$ を 1 本にまとめたもの（$k_{59}$ はここで初めて文章にした）。既知の結果と合わせると、59 以下のすべての素数冪 $m$ と $m=2^6,3^4,5^3$ で $h(k_m)=1$。独立監査 `docs/audit_class_number_one.md`（(A) 0、(B) 6、(C) 17、数値の写しの誤り 0）を受け、(B) の全部と (C) の大部分を直した（`docs/class_number_one_v1_changes.md`。直した後の版は監査を受けていない）。人による確認はまだ。体ごとの詳しいノート（下の各節の `paper/k49_k81.tex`、`first_layers.tex`、`k53.tex`、`k125.tex`）は記録として残してある。$m=2^7$（$\mathbb{Q}(\zeta_{512})^+$）は Grantham–Smith (arXiv:2612.04342) が GRH なしで扱っているはずだが、原典をこのリポジトリの作業では確かめていないので、ノートの系には入れていない。$m=31,\dots,47$ の上界は、同じ日に `kernel2/bound.py`（$\psi=1$）で計算し直し、Grantham–Smith の符号の定理（Theorem A.1）に頼らない値にした：$h<444.9206$、$10656.72$、$65647.61$、$66467.43$、$144939.68$（`kernel2/out/R_k31_psi1.txt` など。以前の値 $445.158$ などより小さい）。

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
- $k_{53}$ は同じ探索では届かなかった（`docs/grh.md` の §10）。その後、別の探索と別の上界で、GRH なしに $h(k_{53})=1$ を得た（下の節）。

### Grantham–Smith の方法による無条件の結果（2026-12-04）

- **$h(k_{31})=h(k_{37})=h(k_{41})=h(k_{43})=h(k_{47})=1$（GRH を仮定しない）。** Friedman の恒等式による regulator の下界（Grantham–Smith, arXiv:2612.04342 の方法）で $h<445.16$、$10731.55$、$67081.62$、$67100.60$、$146459.92$ を得て、$\ell^f$ がこれより小さい奇素数 $\ell$ を円単数の判定で除く。単項な素イデアルは上の 4 個の集合と、$k_{31}$ の新しい証明書（$10^6$ 未満の完全分解素数 2,498 個すべて）。詳細は `first_layers/README.md`、ノートは `paper/first_layers.tex`（旧ノート `k49_k81` とは別。旧ノートは Miller の結果だけでどこまでできたかの記録）。独立監査 `docs/audit_first_layers.md`（主張を壊す誤りなし、指摘は反映済み）。

### GRH を仮定しない $k_{53}$、$k_{5^3}$、$k_{59}$（2026-12-06、12-07、12-15）

どれも人による確認はまだ。プログラムも独立監査も Claude による（監査は、対象を書いていない別のエージェントが自前の実装で行った）。証明の形はどれも 3 段：(1) 多数の素イデアルが単項であることを、関係式の $\mathbb{Z}[x]/(\Phi)$ 上の厳密な線形代数で示す（gcd 1）。(2) (1) のもとで Friedman の恒等式（核 $\varphi(s)=(2s-1)\psi(s)$、Arb）による類数の上界。(3) 上界より小さい $\ell^f$ を、円単数の判定（補題 U）で除く。

- **$h(k_{53})=1$（`k53/RESULT.md`）.**
  - 単項性：$10^6$ 未満の完全分解素数 1,457 個を含む 126,761 個の素数の上の素イデアルが単項。証明書は 163,976 個の関係式（SHA-256 83daf04c…）で、ブランチ `k53-data` の 1,685,352 個の関係式から作る。検証器 `k53pipe/span_fast.py`（段 (a)(b)）と `k53pipe/det_np.py`（段 (c)）を GitHub Actions で実行（run 47592715595、47598703084、47603140196、47628595709、47638348543）、gcd 1。素数の一覧の確認は run 47643229987。
  - 上界：$h(k_{53})<7.7426\cdot10^9$（`kernel2/`）。
  - $\ell$：$\ell\equiv1 \pmod{53}$、$\ell<10^{11}$ の 79,192,515 個が補題 U に合格（`k53/luf.c`、run 47553753699）。$f\ge2$、$\ell^f<10^{11}$ の 528 個も合格（`k53/lu_small_f.py`、`first_layers/lu1.py` を使う）。$\ell=2$ は $f=52$、$\ell=53$ は岩澤の定理。
  - 独立監査：`docs/audit_span_fast.md`、`docs/audit_det_np.md`、`docs/audit_kernel2_luf.md`（どれも (A) なし。(B) の指摘は反映の記録がある。`audit_span_fast.md` の B2 は 2026-12-23 に対応：`k53pipe/span_fast_test.py`、`k53pipe/ctl_out.txt`、類数が既知の 9 個の体で gcd が類数に一致。`k53pipe/NOTES.md` の §8。この対応は監査を受けていない）。
  - 文献：プロジェクトの記録と `docs/literature.md` の範囲では、GRH のもとでも知られていなかった。MathSciNet での確認は記録にない。ノート `paper/k53.tex`、`paper/k53_ja.tex`（第 1 稿）。
- **$h(k_{5^3})=1$（`k125/RESULT.md`）.**
  - 既知の結果として $h(k_5)=1$（Bauer）と $h(k_{5^2})=1$（Miller, LMS J. Comput. Math. 17 (2014) の Theorem 1.1、§7、Table 1 による $h(\mathbb{Q}(\zeta_{125})^+)=1$ と、ノルム写像の全射性）を使う。
  - 単項性：証明書は 407,525 個の関係式（SHA-256 7c55f2cd…、ブランチ `k125-data`）。検証器 `k125v/span_fast_n.py`、`k125v/det_np_n.py` を Actions run 47698608508 で再現、gcd 1。素数の集合は 251,373 個で、31,620,443 未満の完全分解素数 15,677 個を全部含む。
  - 上界：$10^7$ 未満の完全分解素数の上の素イデアルが単項なら $h(k_{5^3})<9.5691\cdot10^9$（`k125/kernel2/`）。
  - $\ell$：$\ell\equiv1 \pmod{125}$、$\ell<10^{10}$ の 57,641 + 4,492,313 個が補題 U に合格（`k125/luf3.c`）。$f\ge2$、$\ell^f<9.5691\cdot10^9$ の 89 個も合格（PARI で直接）。$\ell=2,3,7$ は $f\ge20$ で上界を超え、$\ell=5$ は岩澤の定理。
  - 独立監査：`docs/audit_k125v.md`、`docs/audit_k125b.md`（どちらも (A) なし、(B) は対応済み）。
  - 文献：`docs/literature.md`（2026-12-06 の追記）で確認した範囲では値は見当たらない。MathSciNet での確認はまだ。
  - ノート `paper/k125.tex`、`paper/k125_ja.tex`（第 3 稿、2026-12-12）。第 1 稿と第 2 稿の独立監査（`docs/audit_k125_note.md`：(A) 0、(B) 4、`docs/audit_k125_note_v2.md`：(A) 0、(B) 0）を反映した。第 3 稿は監査を受けていない。
- **$h(k_{59})=1$（2026-12-15、`k59/RESULT.md`、経過は `docs/k59_plan.md` の §13、§14）.** $k_{53}$ と同じ形で、プログラムも同じもの（入力 $p$ を取る）。
  - 単項性：$10^6$ 未満の完全分解素数 1,317 個を含む 58,566 個の素数の上の素イデアルが単項。証明書は 69,863 個の関係式（SHA-256 509a5e1e…）で、ブランチ `k59-data` の 1,316,150 個の関係式から作る。段 (a)(b) は Actions run 49506341557、段 (c) の剰余は run 49506341557 と 49588980053、CRT と gcd は run 49614904054、gcd 1。
  - 上界：$h(k_{59})<7.6823020\cdot10^{10}$（`kernel2/out/R_k59_1e6_deg4.txt`）。
  - $\ell$：$\ell\equiv1 \pmod{59}$、$\ell<8.1\cdot10^{10}$ の 58,012,365 個が補題 U に合格（`k53/luf.c`、run 49458751963）。$f=2$ の 422 個も合格（`k59/lu_small_f59.py`）。$f=29$ は $3^{29}$ が上界を超える。$\ell=2$ は $f=58$、$\ell=59$ は岩澤の定理。
  - 独立監査：`docs/audit_k59.md`（(A) 0、(B) 1、(C) 6、どれも対応済み。`docs/k59_plan.md` の §14.8）。監査側は段 (c) の剰余の大部分、CRT の値と gcd を計算し直していない（Actions のログによる）。
  - 文献：確認した範囲（`docs/literature.md`、Miller の表）では、GRH のもとでも知られていなかった。MathSciNet での確認はまだ。
- **証拠の保存（2026-12-15、12-23）.** 段 (c) の剰余、$\mathrm{Nm}\det$ の値、job のログは Actions の artifact にしかなく、保存期間（90 日）が過ぎると消える（`docs/audit_k59.md` の B1）。データのブランチに保存した：`k59-data` の `k59cert/`、`k53-data` の `k53cert/`、`k125-data` の `k125cert/`（どれも `SHA256SUMS` と `README.md` つき。`dense.pkl` は大きいので置いていない。証明書から段 (a)(b) で作り直せる）。ワークフローは `.github/workflows/archive.yml`（ブランチ `evidence-archive-run` への push で起動）。
- 探索の費用：$k_{5^3}$ は約 25 コア時間（`k125/RESULT.md`）。$k_{59}$ は Actions の 20 job の探索を 8 回（`docs/k59_plan.md` の §13）。$k_{61}$ は以前の見積もり（ブランチ `k59-feas`、浮動小数、未監査）では $10^7$ 未満の完全分解素数を覆う必要があり、今は追っていない。

## 3. 合成数次の layer（保留）

$m=6,10,12,14,15,18,20,21,22,24,26,28,36$ で、`composite/` の検証器が $h(k_m)=1$ の上界条件に合格している。方法と数値の独立監査は `docs/audit.md`、文献照合は `docs/literature.md`。$m=6,10,12,18,24$ は既知。残り 8 個は、到達できた文献では GRH 下の記載しか見つかっていない。

類数が 1 でない既知の例（Gras の論文の脚注と Fukuda のスライドによる）：

- $p\mid m$ の型：$31\mid h(k_{2\cdot31})$、$73\mid h(k_{3\cdot73})$（Horie 2001）、$1546463\mid h(k_{2\cdot1546463})$、$18433\mid h(k_{2^8\cdot18433})$、$114689\mid h(k_{2^{10}\cdot114689})$、$487\mid h(k_{3^4\cdot487})$、$238627\mid h(k_{3^4\cdot238627})$、$2251\mid h(k_{5^2\cdot2251})$。
- $p\nmid m$ の型：$107\mid h(k_{2\cdot53})$（Aoki–Fukuda）。
- これらを含む $k_m$ も類数が 1 でない。次数が最小の既知の例は $m=62$。

再検証（約 2 分）：`cd composite && sh rig_run_all.sh`。

## 4. 全 layer での $\ell$ 非可除性（$p=5$、$p=7$、$p=11$、$p=13$）

類数 1 の表とは別の方向の結果（2026-11-26、2026-11-30 に追加、未査読）。詳しくは `lindiv/README.md`（$p=5$）と `lindiv/README_p7.md`（$p=7$）、独立監査は `docs/audit_lindiv.md`、`docs/audit_lindiv_p7.md`（どちらも主張を壊す誤りなし）。

- **$p=5$、系 A.** $10^6$ 未満の素数は、どの $n$ でも $h(k_{5^n})$ を割らない。
- **$p=5$、系 B.** $\ell\not\equiv1 \pmod{25}$ かつ $\ell^4\not\equiv1 \pmod{125}$ なら、$\ell$ はどの $n$ でも $h(k_{5^n})$ を割らない（素数の 92 %）。
- **$p=7$、系 A7.** $10^6$ 未満の素数は、どの $n$ でも $h(k_{7^n})$ を割らない。
- **$p=7$、系 B7.** $\ell^6\not\equiv1 \pmod{49}$ なら、$\ell$ はどの $n$ でも $h(k_{7^n})$ を割らない（素数の $6/7$）。$\ell \bmod 49\in\{19,31\}$ かつ $\ell^6\not\equiv1 \pmod{343}$ でも同じ（2026-11-30、合わせて素数の $44/49\approx89.8$ %。この部分の証明書 `out7/c26_*.txt.gz` は独立監査を受けていないが、$G(7,2,6)\approx8.09\cdot10^7<10^8$ なので、下の「$10^8$ 未満の全部」に含まれ、この証明書には頼らない）。
- **$p=11$、系 A11（2026-12-05、`lindiv/README_p11.md`、独立監査 `docs/audit_lindiv_p11.md`：(A)、(B) なし）.** $10^6$ 未満の素数は、どの $n$ でも $h(k_{11^n})$ を割らない。2026-12-07 に $10^7$ 未満に広げた（Actions、`lindiv/out11b/`、§8.1。全行を別の実装で計算し直した。この範囲の独立監査 `docs/audit_lindiv_p11_p13_1e7.md`：(A)、(B) なし）。大きい $n$ の定理（定理 5）は $\mathbb{Z}[\zeta_5]$ のイデアルの格子（階数 4、$A_4$ 格子）で示した。系 B11（$\ell\not\equiv1 \pmod{11}$ かつ $\ell^{10}\not\equiv1 \pmod{121}$ なら割らない、素数の $9/11$）は Morisawa–Okazaki の Theorem A による（式は本文で確認、2026-12-07）。
- **$p=13$、系 A13（2026-12-05、`lindiv/README_p13.md`、独立監査 `docs/audit_lindiv_p13.md`：(A)、(B) なし）.** $10^6$ 未満の素数は、どの $n$ でも $h(k_{13^n})$ を割らない。2026-12-07 に $10^7$ 未満に広げた（Actions、`lindiv/out13b/`、§7.1。全行を別の実装で計算し直した。この範囲の独立監査 `docs/audit_lindiv_p11_p13_1e7.md`：(A)、(B) なし）。大きい $n$ の定理（定理 7）は $\mathbb{Z}[\zeta_{12}]$ の格子（$A_2\oplus A_2$）で示した。系 B13（$s=1$ かつ $f\in\{3,4,6,12\}$、素数の $10/13$）も同じ。
- $\ell=2$ は Ichimura–Nakajima、$\ell=p$ は岩澤、系 B と系 B7 の大きい $\ell$ は Morisawa–Okazaki (2016) の Theorem A による。
- 方法：大きい $n$ は、鏡映定理と Stickelberger の定理で一般 Bernoulli 数の非消滅に帰着し、$\mathbb{Z}[\sqrt{-1}]$（$p=5$）、$\mathbb{Z}[\zeta_3]$（$p=7$）のイデアルの格子の被覆半径の評価で示す。小さい $n$ は、円単数が $\ell$ 乗でないことを補助素数での還元で示す（$\ell$ ごとに 1 行の証明書）。
- 既知の結果との関係（2026-11-30、`lindiv/README.md` の §8.1）：大きい $n$ の定理に当たる評価は Horie–Horie (2009) の Lemma 3 として既知（$p=7$ ではそちらの方がよい）。合同条件のうち $s=1$ で $f\in\{p-1,(p-1)/2\}$ の類（$p=5$ で 60 %、$p=7$ で $4/7$）は Horie、Horie–Horie (2009) で既知。文献に見つからなかったのは、系 A、系 A7（$10^6$ 未満の全部）と、$p=5$ の $(s,f)=(1,1),(2,4),(2,2)$、$p=7$ の $(1,1),(1,2),(2,6)$ の類。方法は $p=2$ の Fukuda–Komatsu、$p=3$ の Morisawa と同じ型で、新しさは主張しない。

- 閾値の改良（2026-11-30、`lindiv/README_cauchy.md`、独立監査 `docs/audit_cauchy.md`：主張を壊す誤りなし）：Fukuda–Komatsu、Morisawa が $p=2,3$ で使った議論（Sinnott–Washington の短い式と Cauchy 型の行列）を $p=5,7$ に移し、$n_c(\ell)\le n<$（今の閾値）の layer を、$(\ell,n)$ ごとの配置の証明書（`lindiv/cfg/`、検査 `cfg_check.py`）で扱う。$\ell<10^6$ では、円単数で確かめる layer が $p=5$ で 43 %、$p=7$ で 40 % に減る。上の 4 つの主張は今の証明書だけで成り立っており、これには依存しない。上限を上げる計算（`lindiv/README_cauchy.md` の §7、2026-11-30 夜〜12-01、独立監査 `docs/audit_cert.md`）：$p=5$、$10^6\le\ell<10^7$ の 586,081 個の素数について、$n<n_c(\ell)$ の円単数の証明書と $n_c\le n<$（今の閾値）の配置を作り（`cert_gen.py`）、検査 `cert_check.py` が全部合格。監査で、定理 1 の仮定 $\ell-1>5^s(5^s-1)$ を満たさない 926 個の素数に定理 1′ の確認が要ることを指摘され、行って全部成立（`lindiv/out5c/small_*.txt`、監査側の実装と一致）。円単数の条件は、監査側の実装で $s\le6$ の全部の行が計算し直されている（$s\ge7$ の 36 行は著者が別の検証器で）。これで、**$10^7$ 未満の素数はどの $n$ でも $h(k_{5^n})$ を割らない**（系 A の上限が $10^6$ から $10^7$ に上がる。未査読、人による確認はまだ）。証明書（118 MB）はリポジトリに置かず、要約と SHA-256 を `lindiv/out5c/` に置いた。GitHub Actions での作り直し（`.github/workflows/lindiv.yml`）でも同じ SHA-256。$p=7$ の同じ範囲も計算と独立監査（`docs/audit_cert_p7.md`、主張を壊す点なし）が済んだ：**$10^7$ 未満の素数はどの $n$ でも $h(k_{7^n})$ を割らない**（系 A7 の上限が $10^7$ に上がる。`lindiv/out7c/`）。$p=5$ の $10^7\le\ell<10^8$（5,096,876 個の素数）も Actions で計算して全行の検査に合格し、$s\le8$ の全部の行の円単数の条件を別の実装で計算し直して失敗なし（`lindiv/out5d/`）。残りの $s\ge9$ の 12 個の素数も別のワークフローで計算し直して失敗なし。これで **$p=5$ では $10^8$ 未満の素数はどの $n$ でも $h(k_{5^n})$ を割らない**（$10^7$ 以上のも独立監査を受けた（`docs/audit_cert_p5_1e8.md`、2026-12-09：(A) なし。監査側は全ジョブのログを読み直し、3 個の区間（343,946 行、全体の 6.7 %）を作り直して SHA-256 の一致を確かめ、その全行・全配置・全 layer と定理 1′ の対象を自前の実装で検査した。残りの 42 個の区間は Actions の合格の記録による））。 $p=7$ の $10^7\le\ell<10^8$（5,096,876 個の素数）も Actions で計算して全行の検査に合格し、$s\le7$ の全部の行の円単数の条件を別の実装で計算し直して失敗なし（`lindiv/out7d/`、2026-12-03）。残りの $s=8$ の 4 行も別のワークフローで計算し直して失敗なし。この計算で使った新しいプログラム（`lindiv/README_cauchy.md` の §8）の独立監査（`docs/audit_big.md`、主張を壊す点なし）も済んだ：**$p=7$ でも $10^8$ 未満の素数はどの $n$ でも $h(k_{7^n})$ を割らない**（監査側が自前の実装で全行を計算し直したのは 45 個の区間のうち 3 個で、残りは Actions での検査器と検証器の合格の記録による）。

再検証：`cd lindiv && python3 check_complete.py 1000000 out/u_0.txt out/u_1.txt --recheck 400`（$p=5$、約 15 秒）、`python3 check_complete3.py 7 3 1000000 out7/u_a.txt out7/u_b0.txt out7/u_b1.txt --recheck 300`（$p=7$）、`python3 check_complete3.py 7 1000000 100000000 class26 out7/c26_0.txt.gz out7/c26_1.txt.gz --recheck 600`（$p=7$ の $(2,6)$ の類、約 1.5 分）。`python3 check_complete3.py 11 3 1000000 out11/u_0.txt out11/u_1.txt --recheck 300`（$p=11$、約 20 秒）、`python3 check_complete3.py 13 3 1000000 out13/u_0.txt out13/u_1.txt --recheck 300`（$p=13$、約 25 秒）。

- **ノート `paper/lindiv.tex`、`paper/lindiv_ja.tex`（第 4 稿、2026-12-12〜13）.** 第 3 稿の独立監査（`docs/audit_lindiv_note_v3.md`：(A) 0、(B) 3）と文献の確認（`docs/literature.md` の 2026-12-11〜13 の追記：Horie–Horie (2009) の Lemma 3 などを原典で確認、計算は `lindiv/hh09_compare/`）を反映した。第 4 稿とその追加分の独立監査（`docs/audit_lindiv_note_v4.md`、`docs/audit_lindiv_note_v4b.md`：どちらも (A) 0、(B) 1）を反映した。変更点は `docs/lindiv_v4_changes.md`。監査への対応の部分は監査を受けていない。

## 構成

| 場所 | 内容 |
|---|---|
| `B72/` | $k_{7^2}$ の証明書、生成 `gen_cert.py`、検証 `verify_cert.py` |
| `paper/` | ノート。類数 1 の統合ノート `class_number_one.tex`（いちばん新しい）、体ごとの詳しいノート `k49_k81.tex`、`first_layers.tex`、`k53.tex`、`k125.tex`（と日本語版）、旧稿 `k49.tex`、$\ell$ 非可除性のノート `lindiv.tex` |
| `docs/` | 監査報告 `audit_b72.md`（$k_{7^2}$）、`audit_relations.md`、`audit_relations_2.md`（`relations/` と $k_{3^4}$）、`audit.md`（合成数次）、文献照合 `literature.md` |
| `audit/` | 監査と独立確認のスクリプト |
| `relations/` | 小さい元の関係式による単項性の証明。$k_{7^2}$ の 2 つ目の証明書、$k_{3^4}$ の途中経過 |
| `composite/` | 合成数次の検証器と証明書 |
| `lindiv/` | $p=5$、$p=7$、$p=11$、$p=13$ の全 layer での $\ell$ 非可除性：ノート `README.md`、`README_p7.md`、`README_p11.md`、`README_p13.md`、証明書 `out/`、`out7/`、`out11/`、`out13/`、生成 `units2.py`、`units3.py`、検査 `check_complete.py`、`check_complete3.py`、監査側のスクリプト `audit/`、`audit_p7/` |
| `first_layers/` | Grantham–Smith の方法による第 1 layer 5 個の類数 1：`gsk.py`（上界）、`lu1.py`（円単数の判定）、$k_{31}$ の証明書 `k31_1/`、出力 `out/` |
| `k53/`、`k53pipe/`、`kernel/`、`kernel2/`、`k125/`、`k125s/`、`k125v/` | $k_{53}$、$k_{5^3}$ の探索、検証器、上界、記録（`k53/RESULT.md`、`k125/RESULT.md`）。関係式と証明書はデータのブランチ `k53-data`、`k125-data` |
| `k59/` | $k_{59}$ の探索（`k59s.c`、`kparts.c`）、記録 `RESULT.md`。検証器と上界は `k53pipe/`、`kernel2/`、`k53/luf.c` を $p=59$ で使う。関係式と証明書の材料はブランチ `k59-data` |
| `explore/` | 探索用スクリプト（浮動小数、非厳密） |
| `.github/workflows/` | 合成数次の再検証（push 時）、$k_{7^2}$ の証明書生成、$k_{53}$、$k_{5^3}$、`lindiv/` の計算と検証（手動起動） |

## 未確認の点

- 新規性は、到達できた文献の範囲での確認。Hakkarainen の表、Horie と Morisawa の $\mathbb{Z}_p\times\mathbb{Z}_q$ 拡大の論文は未読。
- van der Linden (1982) と Miller (J. Number Theory 2015) は原論文の PDF で確認した（`docs/literature.md`）。Masley、Poitou、Bauer、Miller の他の論文は、要約やレビュー経由で読んだだけ。
- $k_{3^4}$：公開した全行を別の実装（PARI）でも検証し直し、修正後の検証器は再監査を受けた（`relations/README.md`、`docs/audit_relations_2.md`）。人による確認はまだ受けていない。
- すべて未査読。
