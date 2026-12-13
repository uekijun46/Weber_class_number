# Merge relation pickles (k53post.py format, plain or .gz) and drop repeats by (c, coefficients); search side only.
#   python3 merge_dedupe.py OUT.pkl IN.pkl[.gz] ...
# A repeat with a different |N| or different large primes is reported (it should not happen: the search is deterministic).
import sys, pickle, gzip
out = sys.argv[1]; seen = {}; n = 0; bad = 0
for f in sys.argv[2:]:
    R = pickle.load(gzip.open(f) if f.endswith('.gz') else open(f, 'rb'))
    k0 = len(seen)
    for r in R:
        n += 1; k = (r[0], tuple(tuple(x) for x in r[1]))
        if k in seen:
            if seen[k][2] != r[2] or seen[k][3] != r[3]: bad += 1
        else: seen[k] = r
    print("%s: %d relations, %d new" % (f, len(R), len(seen) - k0), flush=True)
pickle.dump(list(seen.values()), open(out, 'wb'))
print("read %d, distinct %d, repeats %d, repeats with different |N| or large primes %d" % (n, len(seen), n - len(seen), bad))
print("OK" if bad == 0 else "INCONSISTENT REPEATS")
