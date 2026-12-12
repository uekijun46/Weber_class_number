#!/usr/bin/env python3
"""Auditor's word and symbol check of paper/k125.tex (second draft) for the style rules of docs/weekend_tasks.md
("a word used as a mathematical term is not used in another sense") and for the renamed symbols of the second draft.
Prints the lines; the judgement is in docs/audit_k125_note_v2.md.   python3 style_check.py TEX"""
import re, sys
src = open(sys.argv[1], encoding="utf-8").read().splitlines()
sec = 0; secname = {}
def show(title, pat, flags=0):
    print("== " + title)
    s = 0
    for k, line in enumerate(src, 1):
        m = re.match(r"\\section\{([^}]*)\}", line)
        if m: s += 1
        if re.search(pat, line, flags):
            print("  %4d (sec %d): %s" % (k, s, line.strip()[:170]))
show("'order' (math term: order of an element)", r"\border\b")
show("'part' / 'parts' (math term: l-part)", r"\bparts?\b")
show("'base' / 'bases' / 'basis'", r"\bbases?\b|\bbasis\b")
show("'argument(s)'", r"\barguments?\b")
show("symbol b: index of c_b, b_v, b_k, and b = |c| + 4 sum|a_i|", r"c_b|b_v|b_k|b = \|c\||\\le b\^|b\^\{125\}")
show("renamed symbols Z_r, delta, beta_ij, mu, X", r"Z_r|\\delta|\\beta|\\mu\b|\[X\]")
show("unnumbered subsections (amsart lists them in the table of contents)", r"\\subsection\*")
show("bibliography entries with authors not in the cited file", r"\\bibitem\{(Ue|k53|lindiv|GS26|Gr|Yo)\}")
