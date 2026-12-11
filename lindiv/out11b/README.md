# p = 11, 10^6 <= ell < 10^7 (GitHub Actions, run 47679273182, 2026-12-07)

Workflow `lindiv.yml` (branch `lindiv-p11`, commit fdf8a9e), inputs p=11, lo=1000000, hi=10000000, block=200000,
dmax=200000. 45 jobs, all passed. Certificates are artifacts of that run (`cert-11-*`), not stored here.

- primes 586,081; layers 20,089,113; max n1 60; max bits of R 237; exceptional entries 36.
- check_complete3.py: PASS for all 45 intervals; cert_collect.py: the intervals tile [10^6, 10^7).
- audit_p7/h_verify.py: 586,078 lines, 20,088,939 layers, 0 failures.
- not recomputed by h_verify (11^s > dmax): ell = 2120879, 3164419, 4556137 (s = 6).
- SHA256SUMS: one line per interval, copied from the job logs. The first interval was regenerated locally
  (`python3 units3.py 11 1000000 1200000 0 1`) with the same SHA-256.

See README_p11.md, section 8.1.
