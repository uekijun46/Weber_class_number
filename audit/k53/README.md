# Independent audits of the k_53 computation (2026-12-06)

Own code and outputs of the three auditing agents (each worked without modifying the audited files):
- `audit_k53a/`: kernel2/ (psi-kernel bound) and k53/luf.c, lu_small_f.py — report docs/audit_kernel2_luf.md.
  `own/` = independent re-implementation (mpmath/numpy) of hR, G_M^psi, the kernel, the NEG estimate; PARI check of Lemma U.
- `audit_k53b/`: k53pipe/span_fast.py, fexport.py — report docs/audit_span_fast.md.  `neg/` = corrupted certificates, `tests/`.
- `audit_k53c/`: k53pipe/span_fast2.py, det_np.py — report docs/audit_det_np.md.  `indep_nm.py` = PARI computation of Nm(det).
Copies of the audited sources and large data files are not included (they are in the repository or regenerable).
Scripts contain absolute paths of the working environment (/home/claude/...).
