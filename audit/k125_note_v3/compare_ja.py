#!/usr/bin/env python3
"""Audit of the third draft: comparison of paper/k125.tex (EN) and paper/k125_ja.tex (JA).  Own code.
Compared: the sequence of environments (theorem, lemma, ..., proof, enumerate, itemize), the sequence of labels, the
sequence of citations with their optional arguments, the bibliography, all numbers (in mathematics and in text), all
mathematical formulas (as multisets, after removing spaces), the \\texttt strings, and, statement by statement, the
formulas and numbers inside every theorem-like environment.

    python3 compare_ja.py EN.tex JA.tex
"""
import sys, re, collections

def body(fn):
    s = open(fn, encoding="utf-8").read()
    s = re.sub(r"(?<!\\)%.*", "", s)                         # comments
    return s[s.index(r"\begin{document}"):]

def math_parts(s):
    """formulas: $...$, \\[...\\], and the environments equation, align*, gather*"""
    out = []
    for m in re.finditer(r"\\\[(.*?)\\\]|\\begin\{(equation|align\*?|gather\*?)\}(.*?)\\end\{\2\}|(?<!\\)\$(.*?)(?<!\\)\$", s, re.S):
        t = m.group(1) or m.group(3) or m.group(4) or ""
        t = re.sub(r"\\label\{[^}]*\}", "", t)
        t = re.sub(r"\s+", "", t)
        t = t.rstrip(".,;")                                  # punctuation at the end of displayed formulas
        t = t.replace(r"\text{in}", "").replace(r"\text{foreverywith}", "")
        out.append(t)
    return out

def numbers(s):
    s2 = re.sub(r"\\(label|cref|Cref|eqref|cite|bibitem|begin|end)(\[[^\]]*\])?\{[^}]*\}", " ", s)
    return re.findall(r"\d+(?:\.\d+)?", s2)

def envs(s): return re.findall(r"\\(begin|end)\{(theorem|proposition|lemma|corollary|definition|remark|proof|enumerate|itemize|thebibliography|abstract)\}", s)
def labels(s): return re.findall(r"\\label\{([^}]*)\}", s)
def cites(s): return re.findall(r"\\cite(\[[^\]]*\])?\{([^}]*)\}", s)
def refs(s):
    out = []
    for m in re.finditer(r"\\(?:cref|Cref|eqref)\{([^}]*)\}", s): out += m.group(1).split(",")
    return out
def tts(s): return re.findall(r"\\texttt\{((?:[^{}]|\\[{}_])*)\}", s)
def bib(s): return re.findall(r"\\bibitem\{([^}]*)\}(.*)", s)
def statements(s):
    return re.findall(r"\\begin\{(theorem|proposition|lemma|corollary|definition|remark)\}(.*?)\\end\{\1\}", s, re.S)

NG = 0
def report(name, a, b, show=True, multiset=False):
    global NG
    if multiset:
        ca, cb = collections.Counter(a), collections.Counter(b); same = ca == cb
    else: same = a == b
    print("%s  %s: EN %d, JA %d" % ("same" if same else "DIFF", name, len(a), len(b)))
    if not same:
        NG += 1
        if show:
            ca, cb = collections.Counter(a), collections.Counter(b)
            for x in sorted((ca - cb).elements(), key=str): print("     only EN:", x)
            for x in sorted((cb - ca).elements(), key=str): print("     only JA:", x)
    return same

en, ja = body(sys.argv[1]), body(sys.argv[2])
report("environments (sequence)", envs(en), envs(ja))
report("labels (sequence)", labels(en), labels(ja))
report("citations with optional arguments (sequence)", cites(en), cites(ja))
report("references by \\cref and \\eqref (sequence, lists split)", refs(en), refs(ja))
report("bibliography items (key and text)", bib(en), bib(ja))
report("\\texttt strings (multiset)", tts(en), tts(ja), multiset=True)
report("formulas (multiset)", math_parts(en), math_parts(ja), multiset=True)
ne, nj = numbers(en), numbers(ja)
ce, cj = collections.Counter(ne), collections.Counter(nj)
miss = sorted((ce - cj).elements()); extra = sorted((cj - ce).elements())
print("numbers: EN %d, JA %d; in EN and not in JA (with multiplicity): %s" % (len(ne), len(nj), miss if miss else "none"))
print("         in JA and not in EN (with multiplicity): %s" % (extra if extra else "none"))
if miss: NG += 1

print("--- statement by statement (formulas as multisets, then numbers as multisets)")
se, sj = statements(en), statements(ja)
print("statements: EN %d, JA %d" % (len(se), len(sj)))
bad = 0
for k, ((ke, te), (kj, tj)) in enumerate(zip(se, sj)):
    lab = (labels(te) or ["?"])[0]
    me, mj = collections.Counter(math_parts(te)), collections.Counter(math_parts(tj))
    xe, xj = collections.Counter(numbers(te)), collections.Counter(numbers(tj))
    if ke != kj or me != mj or (xe - xj):
        bad += 1
        print("  %s %s:" % (ke, lab))
        for x in sorted((me - mj).elements()): print("     formula only EN:", x)
        for x in sorted((mj - me).elements()): print("     formula only JA:", x)
        if xe - xj: print("     numbers only EN:", sorted((xe - xj).elements()))
print("statements with a difference: %d" % bad)
print("sections with a difference in the sequence of structural comparisons: %d" % NG)
