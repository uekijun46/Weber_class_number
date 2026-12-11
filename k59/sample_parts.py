# Pick n parts of a kparts.c file at random (fixed seed) and print the k59s.c tasks "w start count tag", one per line.
#   python3 sample_parts.py PARTS.txt n seed [maxcount] > tasks.txt   (maxcount: only the first maxcount supports of each part)
import sys, random
fn, n, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); mc = int(sys.argv[4]) if len(sys.argv) > 4 else None
hdr = open(fn).readline(); w = int(hdr.split('w=')[1].split()[0]); N = int(hdr.split('N=')[1].split()[0])
rows = [l.split() for l in open(fn) if not l.startswith('#')]
for j in sorted(random.Random(seed).sample(range(len(rows)), n)):
    print(w, rows[j][2], min(int(rows[j][1]), mc) if mc else rows[j][1], f"p{N}_w{w}_{len(rows)}_{j}")
