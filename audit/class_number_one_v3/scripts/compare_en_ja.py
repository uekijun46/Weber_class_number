#!/usr/bin/env python3
r"""Audit v3: compare English and Japanese versions (own script).
Labels, \cite keys with optional arguments, \cref/\Cref targets (in order and as multisets),
display formulas, inline math, numbers in text, \texttt, \url, environments.
Also: every \cref target is a defined label; every cite key is in the .bib.
Usage: compare_en_ja.py EN.tex JA.tex BIB"""
import re, sys
from collections import Counter

def load(p):
    t = open(p, encoding='utf-8').read()
    t = re.sub(r'(?<!\\)%.*', '', t)
    return t

def body(t): return t.split('\\begin{document}')[1]

def norm(s): return ' '.join(s.split())

def labels(t): return re.findall(r'\\label\{([^}]*)\}', t)
def cites(t): return [ (norm(o or ''), k.strip()) for o, ks in re.findall(r'\\cite(\[[^\]]*\])?\{([^}]*)\}', t) for k in [ks] ]
def citekeys(t): return [k.strip() for ks in re.findall(r'\\cite(?:\[[^\]]*\])?\{([^}]*)\}', t) for k in ks.split(',')]
def crefs(t): return [k.strip() for ks in re.findall(r'\\[cC]ref\{([^}]*)\}', t) for k in ks.split(',')]
def eqrefs(t): return re.findall(r'\\eqref\{([^}]*)\}', t)
def displays(t):
    out = []
    for p in [r'\\\[(.*?)\\\]', r'\\begin\{equation\}(.*?)\\end\{equation\}', r'\\begin\{align\*\}(.*?)\\end\{align\*\}', r'\\begin\{gather\*\}(.*?)\\end\{gather\*\}']:
        out += [norm(m) for m in re.findall(p, t, re.S)]
    return out
def strip_punct(s): return re.sub(r'\s*[.,;:]\s*$', '', s.strip())
def inline(t):
    b = body(t)
    b = re.sub(r'\\\[(.*?)\\\]', ' ', b, flags=re.S)
    return [norm(x) for x in re.findall(r'(?<!\\)\$(.+?)(?<!\\)\$', b, re.S)]
def texttt(t): return re.findall(r'\\texttt\{([^}]*)\}', t)
def urls(t): return re.findall(r'\\url\{([^}]*)\}', t)
def envs(t): return re.findall(r'\\begin\{(\w+\*?)\}', body(t))
def numbers_text(t):
    b = body(t)
    b = re.sub(r'(?<!\\)\$(.+?)(?<!\\)\$', ' ', b, flags=re.S)
    b = re.sub(r'\\(label|cref|Cref|ref|eqref|url|texttt|cite)(\[[^\]]*\])?\{[^}]*\}', ' ', b)
    b = re.sub(r'\\(begin|end)\{[^}]*\}(\{[^}]*\})?', ' ', b)
    return re.findall(r'\d+(?:\.\d+)?', b)

def cmp(name, a, b, ordered=True):
    ca, cb = Counter(a), Counter(b)
    same_ms = ca == cb
    same_order = a == b
    print(f'== {name}: EN {len(a)}, JA {len(b)}; multiset {"equal" if same_ms else "DIFFERENT"}' + (f'; order {"equal" if same_order else "different"}' if ordered else ''))
    for k, v in sorted((ca - cb).items()): print(f'   EN only [{v}]: {k}')
    for k, v in sorted((cb - ca).items()): print(f'   JA only [{v}]: {k}')
    return same_ms

def main(en, ja, bib):
    E, J = load(en), load(ja)
    bibkeys = set(re.findall(r'@\w+\s*\{\s*([^,\s]+)\s*,', open(bib, encoding='utf-8').read()))
    for nm, T in (('EN', E), ('JA', J)):
        L = labels(T)
        dup = [k for k, v in Counter(L).items() if v > 1]
        undef = sorted(set(crefs(T) + eqrefs(T)) - set(L))
        badcite = sorted(set(citekeys(T)) - bibkeys)
        unused = sorted(bibkeys - set(citekeys(T)))
        print(f'{nm}: labels {len(L)} (duplicates {dup}); undefined cref/eqref targets {undef}; cite keys not in bib {badcite}; bib keys never cited {unused}')
    cmp('labels', labels(E), labels(J))
    cmp('cite (optional arg, keys)', cites(E), cites(J))
    cmp('cref targets', crefs(E), crefs(J))
    cmp('eqref', eqrefs(E), eqrefs(J))
    cmp('display formulas (exact)', displays(E), displays(J))
    cmp('display formulas (final punctuation stripped)', [strip_punct(x) for x in displays(E)], [strip_punct(x) for x in displays(J)])
    cmp('inline math', inline(E), inline(J), ordered=False)
    cmp('texttt', texttt(E), texttt(J))
    cmp('url', urls(E), urls(J))
    cmp('environments', envs(E), envs(J))
    cmp('numbers outside math', numbers_text(E), numbers_text(J), ordered=False)
    te = len(re.findall(r'(?<=\d)\\,(?=\d)', E)); tj = len(re.findall(r'(?<=\d)\\,(?=\d)', J))
    print(f'== thin spaces between digits: EN {te}, JA {tj}')

if __name__ == '__main__':
    main(*sys.argv[1:4])
