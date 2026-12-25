#!/usr/bin/env python3
"""Audit v3: compare mathematical content between two versions of the note.
Own script (does not use paper/tools). Thin spaces between digits are stripped.
Usage: math_compare.py OLD.tex NEW.tex
Prints: per labeled environment, whether body changed (with unified diff);
display formulas (\[..\], equation, align*) as multisets; table rows; numbers multiset."""
import re, sys, difflib
from collections import Counter

def load(p):
    t = open(p, encoding='utf-8').read()
    t = re.sub(r'(?<=\d)\\,(?=\d)', '', t)
    # drop comments
    t = re.sub(r'(?<!\\)%.*', '', t)
    return t

ENVS = ['theorem','proposition','lemma','corollary','definition','remark','proof']

def envs(t):
    out = {}
    cnt = Counter()
    for m in re.finditer(r'\\begin\{(theorem|proposition|lemma|corollary|definition|remark)\}(\[[^\]]*\])?(.*?)\\end\{\1\}', t, re.S):
        body = m.group(3)
        lab = re.search(r'\\label\{([^}]*)\}', body)
        key = lab.group(1) if lab else f'{m.group(1)}#nolabel'
        out[key] = (m.group(1), m.group(2) or '', ' '.join(body.split()))
    return out

def proofs(t):
    # attach each proof to the nearest preceding label of a theorem-like env
    res = []
    for m in re.finditer(r'\\begin\{proof\}(.*?)\\end\{proof\}', t, re.S):
        pre = t[:m.start()]
        labs = re.findall(r'\\begin\{(?:theorem|proposition|lemma|corollary)\}[^\n]*\n?\s*(?:.*?)\\label\{([^}]*)\}', pre, re.S)
        lab = re.findall(r'\\label\{((?:thm|prop|lem|cor):[^}]*)\}', pre)
        key = lab[-1] if lab else '?'
        res.append((key, ' '.join(m.group(1).split())))
    return res

def displays(t):
    pats = [r'\\\[(.*?)\\\]', r'\\begin\{equation\}(.*?)\\end\{equation\}', r'\\begin\{align\*\}(.*?)\\end\{align\*\}']
    out = []
    for p in pats:
        for m in re.finditer(p, t, re.S):
            out.append(' '.join(m.group(1).split()))
    return Counter(out)

def tablerows(t):
    rows = []
    for m in re.finditer(r'\\begin\{tabular\}(.*?)\\end\{tabular\}', t, re.S):
        for r in m.group(1).split('\\\\'):
            r = ' '.join(r.split())
            r = re.sub(r'\\(toprule|midrule|bottomrule)', '', r).strip()
            if r: rows.append(r)
    return Counter(rows)

def inlinemath(t):
    body = t.split('\\begin{document}')[1]
    return Counter(' '.join(x.split()) for x in re.findall(r'(?<!\\)\$(.+?)(?<!\\)\$', body, re.S))

def numbers(t):
    body = t.split('\\begin{document}')[1]
    body = re.sub(r'\\(label|cref|Cref|ref|eqref|cite|url|texttt)\{[^}]*\}', ' ', body)
    body = re.sub(r'\\cite\[[^\]]*\]\{[^}]*\}', ' ', body)
    return Counter(re.findall(r'\d+(?:\.\d+)?', body))

def show_counter_diff(name, a, b):
    ra = a - b; rb = b - a
    print(f'== {name}: old-only {sum(ra.values())}, new-only {sum(rb.values())}')
    for k,v in sorted(ra.items()): print(f'  - [{v}] {k}')
    for k,v in sorted(rb.items()): print(f'  + [{v}] {k}')

def main(o, n):
    A, B = load(o), load(n)
    ea, eb = envs(A), envs(B)
    print(f'== labeled environments: old {len(ea)}, new {len(eb)}')
    for k in sorted(set(ea)|set(eb)):
        if k not in ea: print('  NEW ENV', k); continue
        if k not in eb: print('  REMOVED ENV', k); continue
        if ea[k] != eb[k]:
            print(f'  CHANGED {k}')
            for l in difflib.unified_diff(ea[k][2].split('. '), eb[k][2].split('. '), lineterm='', n=0):
                if l.startswith(('---','+++','@@')): continue
                print('     ', l)
    unchanged = [k for k in ea if k in eb and ea[k]==eb[k]]
    print(f'  unchanged: {len(unchanged)}')
    pa, pb = proofs(A), proofs(B)
    print(f'== proofs: old {len(pa)}, new {len(pb)}')
    da = dict(pa); db = dict(pb)
    for i,(k,body) in enumerate(pa):
        nb = pb[i][1] if i < len(pb) else None
        if pb[i][0]!=k: print('  proof key mismatch', i, k, pb[i][0])
        if body != nb:
            print(f'  CHANGED proof after {k}')
            for l in difflib.unified_diff(body.split('. '), nb.split('. '), lineterm='', n=0):
                if l.startswith(('---','+++','@@')): continue
                print('     ', l)
    show_counter_diff('display formulas', displays(A), displays(B))
    show_counter_diff('table rows', tablerows(A), tablerows(B))
    show_counter_diff('inline math', inlinemath(A), inlinemath(B))
    show_counter_diff('numbers', numbers(A), numbers(B))

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
