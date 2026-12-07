# p = 13, 10^6 <= ell < 10^7 (GitHub Actions, run 47716885621, 2026-12-07)

Workflow `lindiv.yml` (branch `lindiv-p11`), inputs p=13, lo=1000000, hi=10000000, block=200000, dmax=30000.
45 jobs, all passed. Certificates are artifacts of that run (`cert-13-*`), not stored here.

- primes 586,081; layers 18,861,055; max n1 59; max bits of R 251; exceptional entries 26.
- check_complete3.py: PASS for all 45 intervals; cert_collect.py: the intervals tile [10^6, 10^7).
- audit_p7/h_verify.py: 586,061 lines (s <= 4), 18,860,018 layers, 0 failures.
- not recomputed in this run (13^s > dmax): the 20 lines with s >= 5 (README_p13.md, section 7.1).
- SHA256SUMS: one line per interval, copied from the job logs.
