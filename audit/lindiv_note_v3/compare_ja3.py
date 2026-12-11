#!/usr/bin/env python3
"""Mechanical comparison of paper/lindiv.tex and paper/lindiv_ja.tex (third draft):
math segments (as multisets and in order of environments), labels, \\cref/\\Cref targets, \\cite keys,
bibliography keys, numbers in tables, theorem-like environments in order.  Prints the differences."""
import re, collections, sys

en = open("paper/lindiv.tex").read()
ja = open("paper/lindiv_ja.tex").read()


def body(t):
    return t[t.index("\\begin{document}"):]


def maths(t):
    t = body(t)
    t = re.sub(r"(?<!\\)%.*", "", t)
    segs = re.findall(r"\\\[(.*?)\\\]|\\begin\{equation\}(.*?)\\end\{equation\}|(?<!\\)\$(.+?)(?<!\\)\$", t, re.S)
    out = []
    for a, b, c in segs:
        s = a or b or c
        s = re.sub(r"\\label\{[^}]*\}", "", s)
        s = re.sub(r"\\text\{[^}]*\}", "", s)
        s = re.sub(r"\s+", "", s)
        out.append(s)
    return out


def envs(t):
    return re.findall(r"\\begin\{(theorem|lemma|proposition|corollary|mainthm|definition|remark|question|table|enumerate|itemize)\}", body(t))


me, mj = maths(en), maths(ja)
ce, cj = collections.Counter(me), collections.Counter(mj)
print(f"math segments: en {len(me)}, ja {len(mj)}")
print("only in en:")
for k, v in sorted((ce - cj).items()):
    print(f"   {v} x  ${k}$")
print("only in ja:")
for k, v in sorted((cj - ce).items()):
    print(f"   {v} x  ${k}$")
for name, pat in [("labels", r"\\label\{([^}]*)\}"), ("cref", r"\\[cC]ref\{([^}]*)\}"), ("cite", r"\\cite(?:\[[^]]*\])?\{([^}]*)\}"),
                  ("bibitem", r"\\bibitem\{([^}]*)\}"), ("cite options", r"\\cite\[([^]]*)\]")]:
    a = collections.Counter(re.findall(pat, en)); b = collections.Counter(re.findall(pat, ja))
    print(f"{name}: en {sum(a.values())}, ja {sum(b.values())}; only en {dict(a - b)}; only ja {dict(b - a)}")
print("theorem-like environments in order equal:", envs(en) == envs(ja), len(envs(en)), len(envs(ja)))
# tables: compare the tabular bodies' math and numbers
def tabs(t):
    return [re.sub(r"\s+", "", x) for x in re.findall(r"\\begin\{tabular\}(.*?)\\end\{tabular\}", t, re.S)]
te, tj = tabs(en), tabs(ja)
for i, (a, b) in enumerate(zip(te, tj)):
    na = re.findall(r"\d[\d{},.]*", a); nb = re.findall(r"\d[\d{},.]*", b)
    print(f"table {i + 1}: numbers equal: {na == nb}")
    if na != nb:
        print("   en", na); print("   ja", nb)
# numbers outside math
def nums_text(t):
    t = body(t)
    t = re.sub(r"\\\[.*?\\\]|\$.+?\$|\\begin\{equation\}.*?\\end\{equation\}|\\begin\{tabular\}.*?\\end\{tabular\}", " ", t, flags=re.S)
    t = re.sub(r"\\(label|cref|Cref|cite|bibitem|ref)(\[[^]]*\])?\{[^}]*\}", " ", t)
    return collections.Counter(re.findall(r"\d+(?:\.\d+)?", t))
a, b = nums_text(en), nums_text(ja)
print("numbers outside math only en:", dict(a - b))
print("numbers outside math only ja:", dict(b - a))
print("'層' in ja:", "層" in ja)
print("newcommand/def in ja:", re.findall(r"\\(?:re)?newcommand\{?\\?(\w+)", ja), " en:", re.findall(r"\\(?:re)?newcommand\{?\\?(\w+)", en))
