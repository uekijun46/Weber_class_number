# Independent audit: kernel2/ (psi-kernel GS bound) and k53/luf.c, lu_small_f.py

Auditor: Claude (independent), 2026-12-06. Repo /home/claude/weber_class_number, branch k53-search (HEAD ef52a6b).
Files under audit copied to /home/claude/audit_k53a/kernel2_copy, k53_copy. Own code in /home/claude/audit_k53a/*.py, *.c.
Classes: (A) breaks a claim, (B) gap / must be fixed or stated, (C) presentation.

## Log

- Read kernel2/NOTES.md, gpsi.py, field.py, scan.py, bound.py, out/R_*.txt; k53/luf.c, lu_small_f.py; lu1.py (branch first-layers), Lemma U (origin/main lindiv/README.md §2).

## Part 1: kernel2

### Derivation (checked by hand)
- Hecke/Neukirch (ANT VII, Cor. 5.11): Z(K,s) = |d|^{s/2} L_inf(s) zeta(K,s) for a *wide* class K satisfies
  Z(K,s) = Z(K',1-s), K K' = [different], Res_{s=1} = 2^r R / w, Res_{s=0} = -2^r R/w (r = r1 + r2 = n here).
  With w = 2 this is 2^{n-1} R, as in NOTES. The different of k_p is a power of the unique prime P above p, and
  P = (N_{Q(zeta_{p^2})/k_p}(1 - zeta_{p^2})) is principal (residue degree 1), so K' = K for the principal class. OK.
- Contour shift: residues 2^{n-1}R phi(1) + (-2^{n-1}R) phi(0) = 2^n R psi(1) (phi(0) = -psi(0) = -psi(1)); reflection gives
  I = 2^n R psi(1) - I. Substitution s = 2z: term = 2 * 2^n g^psi(N a^2/D), so R psi(1) = 4 sum_C g^psi. OK.
- Lower bound: principal ideals outside M have a prime factor outside M, hence norm >= Y0. NEG is over *all* ideals of
  norm >= Y0 (overcount, safe), bounded by zeta_K(2 sigma) * sup(max(0,-g) N^{2 sigma}). OK.
  M = free monoid on: prime above p, the p primes above each split q in S, inert q < 2000 (norm q^p). Residue degrees in
  k_p are 1 or p, and q splits iff q^{p-1} = 1 mod p^2. Y0 = first split prime not in S (QI^n is irrelevant). OK.
  S is a sorted set (no duplicates); check=True verifies primality and splitting. E(z) is the exact Euler product. OK.
- hR = sqrt(D) r_K / 2^{p-1} (Res zeta_K = 2^n hR/(2 sqrt D) = prod L(1,chi)); characters of order p mod p^2 are primitive. OK.
- Residue series (pole order n at z = -m, prefactor (-1)^{mn}/(m!)^n, coefficient extraction), remainder bound on
  Re z = -K-1/2 (C_K = sqrt2 pi / Gamma(K+3/2), int |t|^k e^{-a|t|} = 2k!/a^{k+1}), crude derivative bound
  (d/dl e^{-Lam z} = -2z e^{-Lam z}, |Gamma(c+it)| <= Gamma(c+k')/|t|^{k'}), Taylor remainder sup|g''| h^2/2 with
  sup taken at the left end (e^{-Lam c} decreasing in ell), far range with c >= sigma' (nonincreasing weight),
  interval endpoints (shared doubles, exact bisection, a0 < log Y0, b0 = ell_far identical expression): all OK.
- Arb directions: neg = upper of -lower(g); sup_weighted uses upper; zeta_K ball; Rlow = 4(G - NEG)/psi(1) ball,
  checked > 0; h bound = upper of hR/Rlow. Integrands in G_M and M_k return nan when not analytic; principal log1p is
  analytic for Re z > 0 since |q^{-2z}| < 1. psi in the outputs equals run_all.sh inputs after reduction
  (e.g. 626268/10000000 = 156567/2500000). SKIPG (non-rigorous path) was not used (no WARNING line). OK.

### Independent re-implementations (own code in own/, mpmath / numpy+scipy, no Arb)
- own/hr.py (L(1,chi) = -(1/m) sum chi(a) digamma(a/m), 40 digits): hR(k_53) = 9.555148425042062e72,
  hR(k_47) = 9.665853799532002e62. Identical to field.py to all 15 printed digits.
- own/ident.py: identity R psi(1) = 4 sum_a g^psi checked on k_3, k_5 (h = 1, sum over all ideals = Mellin integral of
  zeta_K(2z), mpmath) with psi = 3.7 - 18.3u^2 + 29.9u^4: k_3: 0.849287450646193 both sides; k_5: 16.0696118230553 both.
  (Tests constants 4, 2^{-n}, pi^n, D and the psi-convention u = s - 1/2, P(z) = (4z-1)psi(2z).)
- own/gker.py (mpmath quadrature on the saddle line, 60 digits) vs gpsi.Kernel at 320/1280/2560 bits: k_53 quadratic psi at
  log10 N = 6,15,20,26,26.6,30,50,70; k_53 quartic at 10,26,75.4,76.5,77.9,80; k_47 quartic at 6,12,22,23,40,60:
  agreement to 13-14 significant digits everywhere; Arb balls contain my values (up to my quadrature error).
- own/gm_np.py (Gauss-Legendre, scipy loggamma, own prime list): G_M^psi = 3.002613961665e62 (k_53 quad.),
  3.155167246446e62 (k_53 quartic), 3.778821121434e57 (k_47 quartic), 1.669054738946e57 (k_47 psi=1); all agree with
  out/R_*.txt to 12 digits. |S| = 1457 (k_53, q < 1e6) and first split prime >= 1e6 is 1,000,003 (= Y0). For k_47:
  span_primes2 has 9,154 split primes, the first split prime not in it is 1,000,793 (= Y0).
- own/neg_np.py (float, NOT rigorous, grid 0.002 decade): finite NEG ~ 5.632e60 (theirs 5.738e60, quad.), 6.849e60 (6.977e60,
  quartic, sigma = 0.505), 7.538e54 (7.678e54, k_47); far parts 8.9e57 / 5.3e57 / 3.1e51 (theirs 1.156e58 / 1.213e58 / 5.50e51).
  Rigorous values are always slightly above the float estimates, as they should be. With my numbers:
  h < 8.108e9 (quad.), 7.739e9 (quartic) vs claimed 8.1110e9, 7.7426e9.
- The principal set for k_47 (span_primes2.txt, 9,154 primes) is unconditional: docs/audit_k47.md §4.3/§4.6 (gcd 1 without
  rows 5417, 10574), not re-audited here.

### Findings, Part 1
- (A) none.
- (C1) NOTES §3: "for the quartic also near 10^75.4..10^77.9": my float scan gives g^psi < 0 for all N >= 10^75.08 (sign change at
  75.084, still negative at 10^80); this lobe continues beyond N_far and is covered by the far bound (|g|). Wording only.
- (C2) NOTES §1: the sentence "bounded polynomially in |Im t| on vertical strips away from... by Phragmen-Lindelof" is unfinished;
  give the reference for the wide-class functional equation and residues (e.g. Neukirch ANT VII Cor. 5.11) and say
  explicitly that the classes are wide (not narrow) classes.
- Extra: own/crude_check.py: gpsi.Crude bounds for |g| and |g''| (k_53 quad.) dominate my quadrature values at
  log10 N = 6, 15, 26, 40, 60, 78 (ratios 1.2 .. 40). Consistent with a valid upper bound.

## Part 2: k53/luf.c, k53/lu_small_f.py (Lemma U, n = 1)

### By hand
- Lemma U (origin/main lindiv/README.md §2) with n = 1: r = min(1, s) = 1, tau = sigma, j < p, Phi_p; conclusion
  ell does not divide h_1/h_0 = h(k_p). R = 1 mod 2 ell p^2 (so R splits completely in Q(zeta_{p^2}); choosing z of order
  p^2 = choosing a prime r above R). OK.
- Gal(k_p/Q) = (Z/p^2)^x / mu_{p-1} is cyclic of order p generated by 1+p; Delta = {a^p mod p^2} = mu_{p-1} (p-1 distinct
  elements). sigma^j(eta) = prod_delta (1 - zeta^{g^{j+1} delta})/(1 - zeta^{g^j delta}) = D_{j+1}/D_j, D_p = D_0 (g^p = 1 mod p^2,
  checked at run time). OK.
- Equivalence: for ell = 1 mod p, Phi_p = prod_{k=1}^{p-1}(X - theta^k) over F_ell with distinct roots, so gcd = 1 iff
  sum_j d_j theta^{kj} != 0 for all k; v_j = omega^{d_j} has order | ell, so W_k = omega^{sum d_j theta^{kj}} (Horner in the
  exponent gives prod v_j^{t^j}; integer vs residue exponents agree). OK.
- Pocklington: F = 2 ell p^2 fully factored (ell prime from the sieve), a^{R-1} = 1 and gcd(a^{(R-1)/q} - 1, R) = 1 per q (different
  a allowed), F^2 > R checked strictly. Non-proved candidates are skipped (only costs). OK.
- Overflow: R < 2^64 (ell <= 1e11: F ~ 5.6e14, t small), products via u128, F*F in u128, 1 + R - zp < 2^64. OK.
- Coverage: ell = 1 mod p (f = 1) by luf; odd ell != p with f >= 2: rank theorem (ell-part of Cl is a module over
  Z_ell[G]/(e_1) = prod of unramified DVRs with residue field F_{ell^f}, trivial component = 0 since h(Q) = 1; valid also for
  ell = 2), so ell | h implies ell^f | h; lu_small_f checks those with ell^f < B; ell = p by Iwasawa (one ramified prime,
  totally ramified); ell = 2: ord_53(2) = 52, 2^52 = 4.5e15 > B. OK.
- Workflow luf.yml: a missing or crashed interval leaves a gap and the summary fails; FAIL lines are collected. OK.

### Independent re-implementation and tests
- own/lu_pari.py: PARI isprime for R, z = (PARI primitive root)^((R-1)/p^2) (a *different* prime above R than luf/lu1;
  for n = 1 the truth value is independent of this choice), omega likewise, d_j by PARI znlog (checked by re-exponentiation),
  gcd(sum d_j X^j, Phi_p) in F_ell[X] by PARI.
- Random sample: 200 primes ell = 1 mod 53, log-uniform in [107, 1e11] (seed 20261206) plus the 10 largest ell < 1e11
  (own/sample.txt): (ell, R, tries) identical to `./luf 53 ell ell+1 list` for all 210.
- Per-R comparison (harness.c includes luf.c unchanged): for ell = 107 and 743 the pass/fail sequences over the first 40
  Pocklington-proved R are identical to mine (1100010111001001110010011000011010101011 and
  1111111110111111111111111111111101111101); failure rates 0.50 and 0.075, as expected (~52/ell). So the test does fail
  naturally, and Pocklington proved every prime R that PARI found, in the same order.
- Negative control (luf_neg.c = luf.c + replace v_j by v_{j+1} v_j^{-theta}, i.e. (X - theta) times the d-polynomial, which
  must kill one eigencomponent): every ell fails, 59/59 in [0, 3e4) and 97/97 in [1e10, 1e10+1e5); all 20 R fail for 107, 743.
- Sieve: ell list of `luf 53 0 1e8` equals my numpy sieve (110,771 primes = 1 mod 106); ell list on [99.98e9, 1e11)
  (crosses several 2^22 segments, unaligned lo) equals PARI isprime enumeration (15,084); splitting the range at 99,987,654,321
  gives identical output. No ell in [0, 1e8) needed a second R (expected number of first-R failures sum 52/ell = 1.5;
  observing 0 has probability ~0.22; per-R agreement above shows this is not a code artifact).
- lu_small_f.py with B = 8.12e9: 167 ell (f in {2, 4}; f = 4: 23, 83), FAIL none. My own list (167, same) and my PARI
  implementation: all pass with the same R as lu1.check.
- Sanity check of fact (i) of Lemma U for n = 1 (own/index_check.py): Reg(C)/(2^{p-1} hR) = 1.000... for p = 3, 5, 7, 11.

### Findings, Part 2
- (A) none.
- (C3) lu1.py (branch first-layers, used by lu_small_f.py): the loops choosing z and omega do not check that a suitable x was
  found (if no x < 1000 worked, a wrong z/omega would be used silently; luf.c does check). Never happens in practice, and for
  the 167 ell used my code (z, omega of exact order) gives the same result; still, add an explicit check.
- (C4) lu_small_f.py imports lu1 from another branch; record the commit of lu1.py used (reproducibility).

## Verdict
- Claim 1 (kernel2): no error found that breaks (a) h(k_47) < 64,077.37 (unconditional, given the audited principal set
  span_primes2.txt) or (b) h(k_53) < 7.7426e9 (quartic) / 8.1110e9 (quadratic) under H(1e6). Derivation, Y0/M logic,
  hR, NEG bound and Arb directions check out; hR, G_M, g^psi and the identity re-implemented independently and agree
  (12-15 digits; NEG float estimates below the rigorous bounds by 1-2 %).
- Claim 2 (luf.c, lu_small_f.py): no error found. Equivalence with the gcd form, Pocklington, sieve, overflow, the
  sigma/g correspondence and the coverage of the remaining ell hold; independent PARI implementation agrees on 210 sampled
  ell (and per-R on 2 x 40 R), the negative control fails as it must.
- Only (C) items: C1-C4 above.
