#!/usr/bin/env python3
"""Labels cited in the body of the PDF versus labels of the reference list (from pdftotext output).
Usage: check_citations.py pdf_raw.txt"""
import sys, re
t = open(sys.argv[1], encoding='utf-8').read()
i = t.rfind('\nReferences\n')
body, refs = t[:i], t[i:]
lab = r'[A-Za-z]{2,4}(?:\d\d[a-z]?)?'
cited = set()
for m in re.finditer(r'\[([^\[\]]{2,80})\]', body):
    inner = m.group(1)
    for part in inner.split(','):
        part = part.strip()
        if re.fullmatch(lab, part):
            cited.add(part)
        else:
            break   # after the first non-label part comes "Theorem 1.1" etc.
listed = set(re.findall(r'^\f?\[(' + lab + r')\]', refs, re.M))
print('labels in the reference list (%d):' % len(listed), ' '.join(sorted(listed)))
print('labels cited in the body (%d):' % len(cited), ' '.join(sorted(cited)))
print('cited but not listed:', sorted(cited - listed))
print('listed but not cited:', sorted(listed - cited))
print('occurrences of "Gra21" in the whole text:', t.count('Gra21'))
print('occurrences of "??":', t.count('??'), ' of "[?]":', t.count('[?]'))
