#!/usr/bin/env python3
"""Layout checks on a PDF: words outside the text block, link annotations, named destinations.
Usage: check_layout.py FILE.pdf [left_pt right_pt]
Default text block: A4 (595.28 pt wide) with margins of 30 mm (85.04 pt): x from 85.04 to 510.24 pt."""
import sys, subprocess, re
pdf = sys.argv[1]
left = float(sys.argv[2]) if len(sys.argv) > 2 else 85.04
right = float(sys.argv[3]) if len(sys.argv) > 3 else 510.24
tol = 1.5
out = subprocess.run(['pdftotext', '-bbox', pdf, '-'], capture_output=True, text=True).stdout
page, n = 0, 0
for line in out.split('\n'):
    if '<page ' in line:
        page += 1
        m = re.search(r'width="([\d.]+)" height="([\d.]+)"', line)
        if page == 1 and m:
            print('page size (pt):', m.group(1), m.group(2))
    m = re.search(r'xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*)</word>', line)
    if not m:
        continue
    x0, y0, x1 = float(m.group(1)), float(m.group(2)), float(m.group(3))
    if x1 > right + tol or x0 < left - tol:
        n += 1
        print(f'page {page}: word outside the text block: x from {x0:.1f} to {x1:.1f} pt (block {left} to {right}), '
              f'excess {max(x1 - right, left - x0):.1f} pt = {max(x1 - right, left - x0) * 25.4 / 72:.1f} mm, y = {y0:.0f}: {m.group(5)[:90]}')
print('pages:', page, ' words outside the text block:', n)
u = subprocess.run(['pdfinfo', '-url', pdf], capture_output=True, text=True).stdout.strip().split('\n')
print('URL annotations (pdfinfo -url):', max(0, len(u) - 1))
for l in u[1:]:
    print('   ', l.strip())
d = subprocess.run(['pdfinfo', '-dests', pdf], capture_output=True, text=True).stdout.strip().split('\n')
print('named destinations (pdfinfo -dests):', max(0, len(d) - 1))
i = subprocess.run(['pdfinfo', pdf], capture_output=True, text=True).stdout
for key in ('Title', 'Author', 'Creator', 'Producer', 'CreationDate', 'Pages'):
    for l in i.split('\n'):
        if l.startswith(key + ':'):
            print(l)
