#!/usr/bin/env python3
"""Compare the numbers and the table rows of two versions of class_number_one.tex.
Usage: numbers_compare.py OLD.tex NEW.tex
Thin spaces between digits are removed. The body is cut at \\section*{Editorial notes}
(or at the bibliography) and reported separately. No assert is used."""
import sys, re, collections

def load(path):
    t = open(path, encoding='utf-8').read()
    # strip comments
    t = re.sub(r'(?<!\\)%.*', '', t)
    return t

def norm(t):
    t = re.sub(r'(?<=\d)\\,(?=\d)', '', t)
    return t

def body(t):
    i = t.find(r'\begin{document}')
    j = t.find(r'\bibliographystyle')
    return t[i:j], t[j:]

def numbers(t):
    t = norm(t)
    # remove labels, refs and cites so that keys do not count as numbers
    t = re.sub(r'\\(label|cref|Cref|eqref|ref|cite)(\[[^\]]*\])?\{[^}]*\}', lambda m: (m.group(2) or ''), t)
    return collections.Counter(re.findall(r'\d+(?:\.\d+)?', t))

def tables(t):
    t = norm(t)
    out = []
    for m in re.finditer(r'\\begin\{tabular\}.*?\\end\{tabular\}', t, re.S):
        rows = [re.sub(r'\s+', ' ', r).strip() for r in m.group(0).split(r'\\')]
        out.append(rows)
    return out

old, new = load(sys.argv[1]), load(sys.argv[2])
ob, orest = body(old); nb, nrest = body(new)
co, cn = numbers(ob), numbers(nb)
print('== numbers in the body (before the bibliography) ==')
print('distinct numbers: old', len(co), 'new', len(cn))
only_old = {k: v for k, v in co.items() if k not in cn}
only_new = {k: v for k, v in cn.items() if k not in co}
print('numbers only in old (%d):' % len(only_old), sorted(only_old.items(), key=lambda x: (len(x[0]), x[0])))
print('numbers only in new (%d):' % len(only_new), sorted(only_new.items(), key=lambda x: (len(x[0]), x[0])))
chg = {k: (co[k], cn[k]) for k in co if k in cn and co[k] != cn[k] and len(k) >= 3}
print('numbers of >=3 characters whose multiplicity changed (%d):' % len(chg), sorted(chg.items(), key=lambda x: (len(x[0]), x[0])))
print()
print('== tables ==')
to, tn = tables(old), tables(new)
print('number of tabular environments: old', len(to), 'new', len(tn))
# match tables by best row overlap
for i, rn in enumerate(tn):
    best = max(range(len(to)), key=lambda j: len(set(rn) & set(to[j]))) if to else None
    ro = to[best]
    same = len(set(rn) & set(ro))
    print(f'-- new table {i} ({len(rn)} rows) vs old table {best} ({len(ro)} rows): identical rows {same}')
    for r in rn:
        if r not in ro:
            print('   new only:', r[:300])
    for r in ro:
        if r not in rn:
            print('   old only:', r[:300])
