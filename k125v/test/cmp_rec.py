# compare the records of ref_instr/span_n_values.py (reference) and span_fast_n.py --record: every field must be equal
import json, sys
a = json.load(open(sys.argv[1])); b = json.load(open(sys.argv[2])); bad = 0
for k in ["T", "npiv", "cols", "alive", "rows_after_b", "cand", "all_blocks", "blocks", "values"]:
    if k not in a or k not in b: print("%-13s missing (ref %s, fast %s)" % (k, k in a, k in b)); bad += 1; continue
    eq = a[k] == b[k]; bad += not eq
    info = len(a[k]) if hasattr(a[k], "__len__") else a[k]
    print("%-13s %s (%s)" % (k, "EQUAL" if eq else "DIFFERENT", info))
print("values:", [len(str(v)) for v in a.get("values", [])], "digits;", "ALL EQUAL" if not bad else "MISMATCH")
sys.exit(1 if bad else 0)
