"""Mechanical comparison of class_number_one.tex and class_number_one_ja.tex:
sequences of inline/display math, labels, citations, references, numbers in text, environments.
Printed, not asserted."""
import re, sys, difflib, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
en = open(os.path.join(ROOT, 'paper/class_number_one.tex')).read()
ja = open(os.path.join(ROOT, 'paper/class_number_one_ja.tex')).read()

def body(s):
    s = s[s.index('\\begin{abstract}'):]
    s = re.sub(r'(?<!\\)%.*', '', s)
    return s

def maths(s):
    s = body(s)
    out = []
    pat = re.compile(r'\\\[(.*?)\\\]|\\begin\{(equation|align\*|gather\*)\}(.*?)\\end\{\2\}|\$(.+?)\$', re.S)
    for mt in pat.finditer(s):
        x = mt.group(1) or mt.group(3) or mt.group(4)
        x = re.sub(r'\\label\{[^}]*\}', '', x)
        x = re.sub(r'\s+', '', x)
        x = x.replace('\\,', '').replace('\\;', '').replace('\\', '\\')
        out.append(x)
    return out

def seq(s, pat):
    return re.findall(pat, body(s))

for name, pat in [('labels', r'\\label\{([^}]*)\}'), ('cites', r'\\cite(?:\[[^\]]*\])?\{([^}]*)\}'),
                  ('cite optional args', r'\\cite\[([^\]]*)\]'), ('refs', r'\\[cC]?ref\{([^}]*)\}'),
                  ('eqrefs', r'\\eqref\{([^}]*)\}'), ('environments', r'\\begin\{([a-z*]+)\}')]:
    a, b = seq(en, pat), seq(ja, pat)
    print(f"{name}: en {len(a)}, ja {len(b)}, same sequence: {a == b}")
    if a != b:
        sm = difflib.SequenceMatcher(None, a, b)
        for op in sm.get_opcodes():
            if op[0] != 'equal':
                print('   ', op[0], a[op[1]:op[2]], '->', b[op[3]:op[4]])

ma, mb = maths(en), maths(ja)
print(f"math: en {len(ma)}, ja {len(mb)}")
sm = difflib.SequenceMatcher(None, ma, mb, autojunk=False)
for op in sm.get_opcodes():
    if op[0] != 'equal':
        print('   ', op[0], ma[op[1]:op[2]], '->', mb[op[3]:op[4]])

# numbers written outside math
def textnums(s):
    s = body(s)
    s = re.sub(r'\\\[(.*?)\\\]|\$(.+?)\$', ' ', s, flags=re.S)
    s = re.sub(r'\\(label|ref|cref|Cref|eqref|cite|url|texttt|bibliography|bibliographystyle)(\[[^\]]*\])?\{[^}]*\}', ' ', s)
    return re.findall(r'(?<![A-Za-z_])\d[\d,.]*', s)
na, nb = textnums(en), textnums(ja)
print(f"numbers outside math: en {len(na)}, ja {len(nb)}")
sm = difflib.SequenceMatcher(None, na, nb, autojunk=False)
for op in sm.get_opcodes():
    if op[0] != 'equal':
        print('   ', op[0], na[op[1]:op[2]], '->', nb[op[3]:op[4]])

# multiset comparison (word order differs between the languages); trailing punctuation removed
from collections import Counter
def norm(x):
    return re.sub(r'[.,;]+$', '', x)
ca, cb = Counter(map(norm, ma)), Counter(map(norm, mb))
print("math as multisets: only in en:", dict(ca - cb))
print("math as multisets: only in ja:", dict(cb - ca))
