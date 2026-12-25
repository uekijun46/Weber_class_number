#!/usr/bin/env python3
"""Compare the English and the Japanese version mechanically: labels, cite keys, cref targets, inline and display mathematics."""
import re, sys, collections
def load(p):
    s = open(p, encoding="utf-8").read(); return s[s.index(r"\begin{document}"):]
def items(s):
    d = {}
    d["labels"] = re.findall(r"\\label\{([^}]*)\}", s)
    d["cites"] = [k.strip() for m in re.findall(r"\\cite(?:\[[^\]]*\])?\{([^}]*)\}", s) for k in m.split(",")]
    d["cite notes"] = re.findall(r"\\cite\[([^\]]*)\]", s)
    d["crefs"] = [k.strip() for m in re.findall(r"\\[cC]ref\{([^}]*)\}", s) for k in m.split(",")]
    t = re.sub(r"\\\[.*?\\\]", " ", s, flags=re.S)
    for n in ["equation", "align*", "gather*"]:
        t = re.sub(r"\\begin\{%s\}.*?\\end\{%s\}" % (re.escape(n), re.escape(n)), " ", t, flags=re.S)
    d["inline math"] = [re.sub(r"\s+", "", m) for m in re.findall(r"(?<!\\)\$(.+?)(?<!\\)\$", t, flags=re.S)]
    disp = re.findall(r"\\\[(.*?)\\\]", s, flags=re.S)
    for n in ["equation", "align*", "gather*"]:
        disp += re.findall(r"\\begin\{%s\}(.*?)\\end\{%s\}" % (re.escape(n), re.escape(n)), s, flags=re.S)
    d["display math"] = [re.sub(r"\\text\{[^}]*\}", "T", re.sub(r"\s+", "", x)) for x in disp]
    d["texttt"] = re.findall(r"\\texttt\{([^}]*)\}", s)
    return d
a, b = items(load(sys.argv[1])), items(load(sys.argv[2]))
for k in a:
    ca, cb = collections.Counter(a[k]), collections.Counter(b[k])
    oa, ob = list((ca - cb).elements()), list((cb - ca).elements())
    print(f"== {k}: EN {len(a[k])}, JA {len(b[k])}, only EN {len(oa)}, only JA {len(ob)}")
    for x in oa[:40]: print("   EN:", x[:110])
    for x in ob[:40]: print("   JA:", x[:110])
