# k53pipe: exporter, verifier and closure report at the scale of 1e6 relations (2026-12-06, unaudited)

Full notes: `NOTES.md`.  `fexport.py` gives byte-identical output to `relations/span_export.py` (tested on k_37);
`span_fast.py` is a faster re-implementation of `relations/span.py` (same mathematics; matches the recorded k_37 and
k_47 outputs; needs an independent audit before a k_53 certificate relies on it); `closure.py` reports the core after
singleton removal.  `gen_fake.py` / `synth_prove.py` make FAKE data for timing only (not mathematics).
`bound_grh.py`, `field.py`, `verify.py` are copies of the files in `relations/`.

Control runs of `span_fast.py` on fields with known class numbers (item B2 of `docs/audit_span_fast.md`, 2026-12-23):
`span_fast_test.py`, `ctl_run.sh`, output `ctl_out.txt`; see `NOTES.md`, section 8.
