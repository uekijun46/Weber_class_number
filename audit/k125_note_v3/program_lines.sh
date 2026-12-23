#!/bin/bash
# Audit of the third draft of paper/k125.tex: the lines of the programs with which the sentences changed in the third
# draft were compared (Remark 3.9, Remark 3.10, Remark 3.11, the proof of Proposition 5.3(1), Section 7).  Only reads.
#   bash program_lines.sh REPO
R=${1:-../..}
echo "== sha256 (the beginnings are given in Section 7 of the note)"
(cd "$R" && sha256sum relations/span_export_n.py k125v/span_fast_n.py k125v/det_np_n.py k125/luf3.c k125/kernel2/bound.py k125/kernel2/field125.py k125/kernel2/gpsi.py k125/kernel2/scan.py)
echo "== det_np_n.py: the auxiliary primes l < 2^47, l = 1 mod N, from the largest one downward (Remark 3.9)"
grep -n 'LBITS = \|self._l = (2 \*\* LBITS\|l -= N\|if is_prime(l): break' "$R/k125v/det_np_n.py"
echo "== det_np_n.py: the exponent SB and the bound of the second case (Remark 3.10)"
grep -n 'SB = 0\|while self.ph \* (2 \*\* (SB + 1)\|need(self.ph \* (2 \*\* 16 - 1) \*\* 2 < F53' "$R/k125v/det_np_n.py"
echo "== det_np_n.py: the three limbs of w^(k a) mod l and the two cases (Remark 3.10)"
grep -n 'def _limbs16\|return (x & 0xFFFF)\|W0, W1, W2 = \|small = M.co64 is not None\|Cf = M.co64\[s0:s1\].astype\|G = \[np.mod((Cf @ Wu)\|R = np.mod(M.co64\[s0:s1\], l)\|g = np.mod((Rt @ Wu)' "$R/k125v/det_np_n.py"
echo "== all lines with float64 in det_np_n.py and in span_fast_n.py (comments included)"
grep -n 'float64' "$R/k125v/det_np_n.py" "$R/k125v/span_fast_n.py" | sed "s#$R/##" | cut -c1-170
echo "== span_fast_n.py: the name of the certificate in the list T.txt and in the matrix file (Section 7)"
grep -n 'split primes of T (step (a) of span_fast_n.py %s\|% (p, nn, fn, cert_sha)\|meta = dict(cert=os.path.basename(fn)' "$R/k125v/span_fast_n.py" | cut -c1-200
echo "== span_export_n.py: an element whose norm is not factored completely is removed (Remark 3.11); pairs with two or more common primes"
grep -n 'return fac if x==1 else None\|if fac is None: continue\|if len(qs)>=2\|^ns=' "$R/relations/span_export_n.py" | cut -c1-200
echo "== luf3.c: the numbers a = 2, ..., 199 in the criterion of Pocklington (proof of Proposition 5.3(1))"
grep -n 'for (uint64_t a = 2; a < 200; a++)' "$R/k125/luf3.c"
echo "== the workflow: the name cert_all_b.txt and the options of the verifier"
grep -n 'span_fast_n.py cert_all_b.txt' "$R/.github/workflows/k125_verify.yml" | cut -c1-200
