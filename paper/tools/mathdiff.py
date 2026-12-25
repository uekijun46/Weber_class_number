#!/usr/bin/env python3
"""Compare the mathematical content of two versions of a TeX file.
Usage: mathdiff.py OLD NEW
Reports: statements (theorem-like environments), display formulas, table rows, and the
multiset of numbers (digit groups joined, i.e. '\\,' between digits removed)."""
import re, sys, collections
def load(p):
    s = open(p, encoding="utf-8").read()
    s = s[s.index(r"\begin{document}"):]
    s = re.sub(r"(?<=\d)\\,(?=\d)", "", s)          # digit grouping does not count
    return s
def envs(s, names):
    out = []
    for n in names:
        for m in re.finditer(r"\\begin\{%s\}(.*?)\\end\{%s\}" % (re.escape(n), re.escape(n)), s, re.S):
            out.append((n, " ".join(m.group(1).split())))
    return out
def displays(s):
    out = [" ".join(m.group(1).split()) for m in re.finditer(r"\\\[(.*?)\\\]", s, re.S)]
    for n in ["equation", "align*", "gather*"]:
        out += [b for _, b in envs(s, [n])]
    return out
def rows(s):
    out = []
    for _, b in envs(s, ["tabular"]):
        out += [r.strip() for r in re.split(r"\\\\", b) if r.strip()]
    return out
def numbers(s):
    t = re.sub(r"\\(cite|label|cref|Cref|eqref|url|texttt|bibliography|bibliographystyle)(\[[^\]]*\])?\{[^}]*\}", " ", s)
    return collections.Counter(re.findall(r"(?<![A-Za-z\d.])\d+(?:\.\d+)?", t))
def report(title, a, b):
    ca, cb = collections.Counter(a), collections.Counter(b)
    gone, new = list((ca - cb).elements()), list((cb - ca).elements())
    print(f"== {title}: old {len(a)}, new {len(b)}, removed {len(gone)}, added {len(new)}")
    for x in gone: print("  - ", (x if isinstance(x, str) else x[0] + ": " + x[1])[:300])
    for x in new:  print("  + ", (x if isinstance(x, str) else x[0] + ": " + x[1])[:300])
old, new = load(sys.argv[1]), load(sys.argv[2])
report("statements", envs(old, ["theorem","proposition","lemma","corollary","definition"]),
                     envs(new, ["theorem","proposition","lemma","corollary","definition"]))
report("display formulas", displays(old), displays(new))
report("table rows", rows(old), rows(new))
na, nb = numbers(old), numbers(new)
print("== numbers: removed", dict(na - nb), "added", dict(nb - na))
