# Evidence of the k_53 verification (k53/RESULT.md on main)

Kept here because the Actions artifacts and logs expire (docs/audit_k59.md, B1, applies to k_53 as well).
Written by `.github/workflows/archive.yml` (run 51298836595, branch k59-run / evidence-archive-run): every artifact of
the runs below, except `dense.pkl` (0.3 GB uncompressed artifact; rebuilt from the certificate by steps (a)(b); its
SHA-256 was compared with `dense.sha256` before it was dropped).  The job logs in `run_*/logs/` were fetched outside
Actions with `gh api repos/.../actions/jobs/ID/logs`; three jobs of run 47598703084 (conclusion "failure") had no log left.

- `run_47592715595`: steps (a)(b) (`k53-dense` without `dense.pkl`).
- `run_47598703084`, `run_47603140196`, `run_47628595709`: residues Nm(det) mod l of step (c) (`k53-res-*`, gzip).
- `run_47638348543`: CRT and gcd (`k53-combine-result`).
- `run_47643229987`: the list of primes T (`k53-tlist`).
- `run_47553753699`: Lemma U for l = 1 mod 53, l < 10^11 (`luf-job*`).
- `run_*/run.json`, `run_*/jobs.tsv`: the run record and its jobs.
- `SHA256SUMS`: SHA-256 of every file here except this README and SHA256SUMS itself.
