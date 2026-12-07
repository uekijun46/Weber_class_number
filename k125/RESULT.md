# h(k_{5^3}) = 1 (2026-12-07; GRH not used; not yet checked by a person)

K = k_{5^3}: the subfield of degree 125 of Q(zeta_625) (third layer of the cyclotomic Z_5-extension of Q).
Hypothesis used (known results): h(k_5) = 1 (Bauer) and h(k_25) = 1 (from h(Q(zeta_125)^+) = 1, Miller, LMS J. Comput.
Math. 17 (2014), Theorem 1.1, Table 1; the norm map of class groups from Q(zeta_125)^+ to k_25 is surjective since the
quadratic extension is ramified at 5).  Miller (2014): Theorem 1.1 (h^+_m = 1 for composite m, m != 2 mod 4, phi(m) <= 116,
m not in {136, 145, 212}), Table 1 row "125 22 2" (h^+_125 <= 2) and Section 7 (parity check: h^- odd implies h^+ odd).
Checked 2026-12-07 in the PDF of the paper (provided by the user): Theorem 1.1 (p. 405), Section 7 (p. 411: "an application of
the Parity Check Theorem shows that the real cyclotomic fields of conductors 119, 129, 141, 125, 176, 196 also have class
number 1", with h^- from Washington's table), Table 1 (p. 411, row m = 125, c = 22, h^+ <= 2).

1. **Principal prime ideals.**  Certificate: 407,525 relations c + sum a_i eta_i (|c| <= 2, a_i = +-1, 4 to 7 nonzero a_i),
   SHA-256 7c55f2cd0ce485fb6414e9b582e5d976fd806c4b5a4812224d029a07e4fbc7fb (branch k125-data,
   k125data/cert_k125_407525.txt.gz; how it is made from the 1,333,955 search relations: k125data/CERT_README.md).
   Verifier k125v/span_fast_n.py + k125v/det_np_n.py (audited: docs/audit_k125v.md, fixes applied), reproduced in GitHub
   Actions run 47698608508 (k125_verify.yml, commit on k53-search): certificate rebuilt from the relations with the recorded
   SHA-256; T = 251,373 split primes (smallest 443, largest 9,999,822,499); 251,060 unit pivots; remaining 313 x 1,655;
   dump SHA-256 fe0628b599e0e739e6dee02ef27b1c43a526da07038683b77ee24525bc3bc977; sets 0 and 1 (elem mode): |Nm det| of
   16,956 and 22,268 digits, 4 extra and 2 fresh residues agree, **gcd = 1**.  T contains all 15,677 split primes below
   31,620,443 (in particular the 5,333 below 1e7).  T.txt SHA-256 d76f5cb77baec794e28c0f5df3566afd1bcb539ec0b68bfbbac195beb2ea7505.
2. **Upper bound.**  k125/kernel2/ (audited: docs/audit_k125b.md, fix B1 applied): Friedman's identity with phi(s) =
   (2s - 1) psi(s), psi of degree 12 in u = s - 1/2 (exact rationals in out/R_k125_1e7_deg12_rerun.txt), in Arb: if the
   prime ideals above the split primes < 1e7 are principal, then h(K) < 9.5691e9 (upper end 9.569090556e9; rerun with the
   fixed scan.py, same output, command line and SHA-256 of the code in the output file).  hR = 2.37076309246444e125.
3. **Divisibility.**  Let l be a prime dividing h(K).  l = 5: Iwasawa.  l != 5: since h(k_25) = 1 and K/k_25 is totally
   ramified, the l-part of Cl(K) is a module over Z_l[X]/(Phi_125), so l^f | h(K) with f = order of l mod 125.
   - f = 1 (l = 1 mod 125): k125/luf3.c (Lemma U, layer 3; audited) over [1, 1e10): 57,641 + 4,492,313 primes, FAIL 0
     (k125data/luf_0.txt, luf_a.txt, luf_b.txt; every l passed with the first R).
   - f >= 2 and l^f < 9.5691e9: 89 primes (f = 2 or 4), Lemma U applied directly with PARI (audit/k125b/fge2_check.py,
     rerun by the author: k125data/fge2.txt), all pass.  (Also covered by lindiv/, not needed.)
   - l = 2, 3, 7: f = 100, 100, 20, so l^f > 9.6e9.
4. Hence no prime divides h(K): **h(k_{5^3}) = 1**.

Costs: search about 25 core-hours (Actions runs 47673104697, 47673107282, 47673109378, 47673111759), certificate and
verification under 1 hour, l-check about 20 core-minutes.
