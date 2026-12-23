# Evidence of the k_{5^3} verification (k125/RESULT.md on main)

Kept here because the Actions artifacts and logs expire (docs/audit_k59.md, B1, applies here as well).
Written by `.github/workflows/archive.yml` (run 51299150989, branch k59-run / evidence-archive-run).

- `run_47698608508/k125-verify/`: the artifact of the verification run (`T.txt`: the set of primes; `R0.txt`, `R1.txt`:
  the residues of step (c), also in `k125data/` of this branch).
- `run_47698608508/logs/`: the job log (fetched outside Actions with `gh api repos/.../actions/jobs/ID/logs`); it ends
  with "PASS: the gcd is 1".
- `run_47698608508/run.json`, `jobs.tsv`: the run record and its job.
- `SHA256SUMS`: SHA-256 of every file here except this README and SHA256SUMS itself.
