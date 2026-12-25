#!/usr/bin/env python3
"""Audit v3: thin spaces inside numbers: every grouped number has groups of 3 digits after the first group (1-3 digits);
numbers of >=5 digits without grouping are listed (outside \\texttt and labels)."""
import re, sys
for f in sys.argv[1:]:
    t = open(f, encoding='utf-8').read()
    t2 = re.sub(r'\\texttt\{[^}]*\}', ' ', t)
    t2 = re.sub(r'\\(label|cref|Cref|cite|url)(\[[^\]]*\])?\{[^}]*\}', ' ', t2)
    grouped = re.findall(r'\d+(?:\\,\d+)+', t2)
    bad = [g for g in grouped if not re.fullmatch(r'\d{1,3}(?:\\,\d{3})+', g)]
    # decimals: thin spaces only in integer part
    ungrouped = [x for x in re.findall(r'(?<![\d,.])\d{5,}(?![\d])', t2)]
    print(f, 'grouped', len(grouped), 'bad grouping', bad, 'ungrouped >=5 digits', sorted(set(ungrouped)))
