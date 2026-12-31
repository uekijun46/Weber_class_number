#!/usr/bin/env python3
"""Word-level comparison of two PDFs (pdftotext without -layout).
Usage: compare_words.py A.pdf B.pdf
Normalizes ligatures, removes page numbers on lines of their own, and prints the
word-level differences (difflib opcodes other than 'equal') with context.
No assert is used; differences are counted and printed."""
import sys, subprocess, re, difflib, unicodedata

def words(pdf):
    t = subprocess.run(['pdftotext', pdf, '-'], capture_output=True, text=True).stdout
    t = unicodedata.normalize('NFKC', t)
    for a, b in [('\ufb01', 'fi'), ('\ufb02', 'fl'), ('\ufb00', 'ff'), ('\ufb03', 'ffi'), ('\ufb04', 'ffl'),
                 ('\u2019', "'"), ('\u2018', "'"), ('\u201c', '"'), ('\u201d', '"'), ('\u2013', '-'), ('\u2014', '--')]:
        t = t.replace(a, b)
    lines = [l for l in t.split('\n') if not re.fullmatch(r'\s*\d{1,2}\s*', l)]
    t = '\n'.join(lines).replace('\f', ' ')
    # join words hyphenated at line ends
    t = re.sub(r'(\w)-\n(\w)', r'\1\2', t)
    return t.split()

a = words(sys.argv[1]); b = words(sys.argv[2])
print('words:', len(a), len(b))
sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
n = 0
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == 'equal':
        continue
    n += 1
    print(f'--- [{n}] {tag}  A[{i1}:{i2}] B[{j1}:{j2}]')
    print('   context:', ' '.join(a[max(0, i1-8):i1]))
    print('   A:', ' '.join(a[i1:i2])[:1500])
    print('   B:', ' '.join(b[j1:j2])[:1500])
print('number of differing blocks:', n)
