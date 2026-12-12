# Copied unchanged (except this line) from audit/k125_note/compare_ja.py of the first audit (branch weekend/audit-k125-note, ab38f05).
#!/usr/bin/env python3
"""Mechanical comparison of paper/k125.tex and paper/k125_ja.tex (adapted from audit/lindiv_note/compare_ja.py on main): the sequence of math segments ($...$, \\[...\\], equation),
the labels, the \\cref/\\cite keys, the table rows and the bibliography."""
import re, sys, difflib
def body(fn):
    t = open(fn, encoding="utf-8").read()
    return t[t.index(r"\begin{document}"):]
def maths(t):
    pat = re.compile(r"\\\[(.*?)\\\]|\\begin\{equation\}(.*?)\\end\{equation\}|(?<!\\)\$(.*?)(?<!\\)\$", re.S)
    out = []
    for m in pat.finditer(t):
        s = next(g for g in m.groups() if g is not None)
        out.append(re.sub(r"\s+", "", s))
    return out
def norm_math(s):
    s = re.sub(r"\\text\{[^}]*\}", r"\\text{}", s)          # words inside \text{} are translated
    s = s.rstrip(".,")
    return s
en = body(sys.argv[1] if len(sys.argv) > 1 else "../../paper/k125.tex"); ja = body(sys.argv[2] if len(sys.argv) > 2 else "../../paper/k125_ja.tex")
me = [norm_math(x) for x in maths(en)]; mj = [norm_math(x) for x in maths(ja)]
print("math segments: en", len(me), "ja", len(mj))
sm = difflib.SequenceMatcher(None, me, mj, autojunk=False)
nd = 0
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag != "equal":
        nd += 1
        print(f"--- {tag}: en[{i1}:{i2}] = {me[i1:i2]}\n          ja[{j1}:{j2}] = {mj[j1:j2]}")
print("differing blocks:", nd)
for name, pat in (("labels", r"\\label\{([^}]*)\}"), ("refs", r"\\[cC]ref\{([^}]*)\}"), ("cites", r"\\cite(?:\[[^\]]*\])?\{([^}]*)\}"), ("cite-notes", r"\\cite\[([^\]]*)\]")):
    a = re.findall(pat, en); b = re.findall(pat, ja)
    print(name, "en", len(a), "ja", len(b), "same sequence:", a == b)
    if a != b:
        from collections import Counter
        ca, cb = Counter(a), Counter(b)
        print("   only/more in en:", {k: v - cb.get(k, 0) for k, v in ca.items() if v > cb.get(k, 0)})
        print("   only/more in ja:", {k: v - ca.get(k, 0) for k, v in cb.items() if v > ca.get(k, 0)})
# numbers outside math
def numbers(t):
    t = re.sub(r"\\\[(.*?)\\\]|\\begin\{equation\}(.*?)\\end\{equation\}|(?<!\\)\$(.*?)(?<!\\)\$", " ", t, flags=re.S)
    t = re.sub(r"\\(label|cref|Cref|cite|bibitem)(\[[^\]]*\])?\{[^}]*\}", " ", t)
    return re.findall(r"\d[\d{},.]*\d|\d", t)
na, nb = numbers(en), numbers(ja)
from collections import Counter
ca, cb = Counter(na), Counter(nb)
print("numbers outside math: en", len(na), "ja", len(nb))
print("   more in en:", {k: v - cb.get(k, 0) for k, v in ca.items() if v > cb.get(k, 0)})
print("   more in ja:", {k: v - ca.get(k, 0) for k, v in cb.items() if v > ca.get(k, 0)})
# bibliography
be = re.findall(r"\\bibitem\{([^}]*)\}(.*)", en); bj = re.findall(r"\\bibitem\{([^}]*)\}(.*)", ja)
print("bibitems en", len(be), "ja", len(bj))
for (k1, t1), (k2, t2) in zip(be, bj):
    if k1 != k2 or t1.strip() != t2.strip(): print("   differs:", k1, "|", t1.strip()[:110], "||", k2, "|", t2.strip()[:110])

# multiset comparison (word order differs between the languages)
ce, cj = Counter(me), Counter(mj)
print("\nmultiset of math segments: only/more in en:")
for k, v in ce.items():
    if v > cj.get(k, 0): print("   ", v - cj.get(k, 0), "x", k[:300])
print("multiset of math segments: only/more in ja:")
for k, v in cj.items():
    if v > ce.get(k, 0): print("   ", v - ce.get(k, 0), "x", k[:300])
