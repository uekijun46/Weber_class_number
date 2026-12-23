import sys, random, cypari2, time
pari = cypari2.Pari(); pari.allocatemem(10**9)
pari('read("/tmp/claude-0/audit59/lu/lu.gp")')
mode = sys.argv[1]
if mode == 'f1':
    rnd = random.Random(int(sys.argv[2])); n = int(sys.argv[3]); out = []
    # spread over [3, 8.1e10): n log-uniform and uniform points, next prime = 1 mod 59
    pts = sorted([int(10 ** rnd.uniform(0.5, 10.9085)) for _ in range(n // 2)] + [rnd.randrange(3, 81 * 10 ** 9) for _ in range(n - n // 2)])
    ells = []
    for x in pts:
        l = x - x % 118 + 1
        if l < x: l += 118
        while not pari('isprime(%d)' % l): l += 118
        if l < 81 * 10 ** 9 and l not in ells: ells.append(l)
else:
    B = 76823019622
    ells = [l for l in range(3, 277200) if l != 59 and pari('isprime(%d)' % l) and l * l < B and pow(l, 2, 59) == 1 and l % 59 != 1]
t0 = time.time()
for l in ells:
    R, used = [int(v) for v in pari('lemU(%d)' % l)]
    print(l, R, used, flush=True)
print("# done %d ell in %.0f s" % (len(ells), time.time() - t0))
