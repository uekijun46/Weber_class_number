"""Sum the luf summaries kept on the branch k53-data (m = 53): intervals, counts, FAIL, number of R tried.
Printed, not asserted."""
import subprocess, re
files = [f for f in subprocess.run(['git', 'ls-tree', '-r', '--name-only', 'origin/k53-data', 'k53cert/run_47553753699/'],
                                   capture_output=True, text=True).stdout.split() if 'summary' in f]
iv = []; tot = 0; fails = 0; tries = {}
for f in files:
    for ln in subprocess.run(['git', 'show', 'origin/k53-data:' + f], capture_output=True, text=True).stdout.splitlines():
        mm = re.match(r'# luf p=53 \[(\d+), (\d+)\): ell = 1 mod 53 checked (\d+), FAIL (\d+), .*tries: (.*)', ln)
        if mm:
            iv.append((int(mm.group(1)), int(mm.group(2)))); tot += int(mm.group(3)); fails += int(mm.group(4))
            for t in mm.group(5).split():
                k, v = t.split(':'); tries[int(k)] = tries.get(int(k), 0) + int(v)
iv.sort()
gaps = [(a[1], b[0]) for a, b in zip(iv, iv[1:]) if a[1] != b[0]]
print(f"intervals {len(iv)}, from {iv[0][0]} to {iv[-1][1]}, gaps {gaps}, checked {tot}, FAIL {fails}, tries {tries}")
