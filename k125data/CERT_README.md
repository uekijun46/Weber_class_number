# Certificate for k_{5^3} (2026-12-07)

- Relations: rels_w4/w5/w6/w7a.pkl.gz (1,333,955 relations; search runs 47673104697, 47673107282, 47673109378, 47673111759).
- `python3 relations/span_export_n.py 5 3 cert_all.txt rels_w4.pkl rels_w5.pkl rels_w6.pkl rels_w7a.pkl --Y 1e7`
  -> 407,530 relations, sha256 d45d93ef6ff72d770abddcc68415652071a51ade91f58d5f8995cc0f230a8a4c.
- With cert_all.txt, step (b) of k125v/span_fast_n.py (--rows 4,400 --rows-protect 2 --stop-density 0.5) left the column of the
  large prime 4789839557 empty, so no set of full rank existed (fails safe: no conclusion).  The 5 relations containing it
  were removed: `grep -vF " 4789839557^" cert_all.txt > cert_all_b.txt` (407,525 relations,
  sha256 7c55f2cd0ce485fb6414e9b582e5d976fd806c4b5a4812224d029a07e4fbc7fb) = cert_k125_407525.txt.gz.
- `python3 -O k125v/span_fast_n.py cert_all_b.txt --rows 4,400 --rows-protect 2 --stop-density 0.5 --dump d_b.npz`:
  T = 251,373 primes (smallest 443, largest 9,999,822,499), 251,060 unit pivots, remaining 313 primes x 1,655 rows, 5 sets;
  dump sha256 fe0628b599e0e739e6dee02ef27b1c43a526da07038683b77ee24525bc3bc977, T sha256 e46857c6...
- `det_np_n.py d_b.npz res 0 0 41 R0.txt`, `res 1 0 50 R1.txt`, `final --cert cert_all_b.txt R0.txt R1.txt`:
  set 0 |Nm det| 16,956 digits (37 primes), set 1 22,268 digits (46 primes), 4 extra + 2 fresh residues agree, gcd = 1: PASS.
- T contains every split prime below 3e7 (14,902 primes); the least split prime not in T is 31,620,443.
- Reproduced in GitHub Actions run 47698608508 (k125_verify.yml): same certificate and dump SHA-256, PASS (gcd 1), T contains all 15,677 split primes below 31,620,443.  Human check: not yet.

## l-check (2026-12-07, local, one core per range)

- `gcc -O3 -march=native k125/luf3.c`, `./luf3 100000000 4900000000`, `./luf3 4900000000 10000000000` (luf_a.txt, luf_b.txt):
  4,492,313 primes l = 1 mod 125 in [1e8, 1e10), FAIL 0, every l passed with the first R.  luf3.c sha256 in luf3_src.sha256.
- Audited: docs/audit_k125b.md (no (A); fixes B1-B3 applied).  [1, 1e8) by the fixed luf3: luf_0.txt (57,641 primes, FAIL 0).  f >= 2: fge2.txt (89 primes, all pass).
- Summary of the proof: k125/RESULT.md on the branch k53-search.
