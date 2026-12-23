"""Check the kept evidence of step (c) for m = 53, 59 (own code, reads the data branches with git show):
 - digits of |Nm det C_1|, |Nm det C_2| and their gcd;
 - every kept residue (l, Nm det mod l) agrees with the kept integer;
 - the moduli l are distinct primes below 2^31, and their number and product (digits) per set.
Printed, not asserted."""
import subprocess, sys, gzip, io, math
from sympy import isprime
sys.set_int_max_str_digits(0)

def git_show(ref):
    return subprocess.run(['git', 'show', ref], capture_output=True, check=True).stdout

def git_ls(branch, prefix):
    out = subprocess.run(['git', 'ls-tree', '-r', '--name-only', branch, prefix], capture_output=True, text=True,
                         check=True).stdout.split()
    return out

CASES = {
    53: ('origin/k53-data', 'k53cert/', 'k53cert/run_47638348543/k53-combine-result/nmdet_6948c26ffe412b9a_set%d.txt',
         {1: 43113, 2: 44278}, {1: 23534, 2: 24000}),
    59: ('origin/k59-data', 'k59cert/res/', 'k59cert/combine/nmdet_43d0976ce56222f5_set%d.txt',
         {1: 48686, 2: 50453}, {1: 28943, 2: 29493}),
}
for m, (br, resdir, nmpat, digits_claim, nprimes_claim) in CASES.items():
    vals = {}
    for s in (1, 2):
        txt = git_show(f'{br}:{nmpat % s}').decode().split()
        vals[s] = int(txt[2])
        print(f"m={m} set {s}: |Nm det| digits {len(str(abs(vals[s])))} (claim {digits_claim[s]})")
    print(f"m={m}: gcd = {math.gcd(vals[1], vals[2])}")
    files = [f for f in git_ls(br, resdir) if f.endswith('.txt.gz') and '/r_' in f]
    res = {1: {}, 2: {}}
    conflicts = 0
    for f in files:
        sset = int(f.rsplit('/', 1)[1].split('_')[1])
        if sset not in (1, 2):
            continue
        data = gzip.decompress(git_show(f'{br}:{f}')).decode().splitlines()
        for ln in data:
            if ln.startswith('#') or not ln.strip():
                continue
            a = ln.split()
            idx, l, r = int(a[0]), int(a[1]), int(a[-1])
            if idx in res[sset] and res[sset][idx] != (l, r):
                conflicts += 1
            res[sset][idx] = (l, r)
    for s in (1, 2):
        d = res[s]
        ls = [d[i][0] for i in sorted(d)]
        bad = sum(1 for i in d if vals[s] % d[i][0] != d[i][1])
        distinct = len(set(ls)) == len(ls)
        allprime = all(isprime(l) and l < 2**31 for l in ls)
        logprod = sum(math.log10(l) for l in ls)
        print(f"m={m} set {s}: residues kept {len(d)} (claim of primes used {nprimes_claim[s]}), indices 0..{max(d)}, "
              f"contiguous {sorted(d) == list(range(len(d)))}, distinct {distinct}, all primes < 2^31 {allprime}, "
              f"log10(prod l) = {logprod:.1f}, residues disagreeing with the kept integer: {bad}")
    print(f"m={m}: conflicting duplicate residues: {conflicts}")
