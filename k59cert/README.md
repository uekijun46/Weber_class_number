# Evidence of step (c) of the k_59 verification

Kept here because the Actions artifacts and logs expire (docs/audit_k59.md, B1, on the branch k59-run).
Written by `.github/workflows/k59_archive.yml` (run 49634571728); the job logs in `logs/` were empty when fetched inside
that run and were then fetched again outside Actions with `gh api repos/.../actions/jobs/ID/logs` and replaced.

- `dense/`: the artifact `k53-dense` of run 49506341557 without `dense.pkl` (1.4 GB; rebuilt from the certificate by
  steps (a)(b), SHA-256 in `dense.sha256`), with `primes.txt` (the set T, 58,566 primes) and `tcheck.txt`.
- `res/RUN/k53-res-J/`: the residues Nm(det) mod l (gzip) of runs 49506341557 and 49588980053.
- `combine/`: `nmdet_*_set1.txt`, `nmdet_*_set2.txt` (|Nm det| of the two sets) and `gcd.txt` of run 49614904054.
- `logs/`: the job logs and run records of runs 49458751963 (luf), 49506341557, 49588698163, 49588980053, 49614904054.
- `SHA256SUMS`: SHA-256 of every file here except this README and SHA256SUMS itself.
