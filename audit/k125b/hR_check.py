# independent hR for k_{5^3}: hR = 2^{-124} prod_{j=1}^{124} |sum_{a in (Z/625)^x} chi_j(a) log|1 - zeta_625^a||
import mpmath as mp
mp.mp.dps = 40
M = 625
g = 2
# check 2 is a primitive root mod 625
o = 1; x = 2
while x != 1: x = x*2 % M; o += 1
if o != 500: raise SystemExit('2 not primitive')
logs = {}
x = 1
for k in range(500):
    logs[x] = k; x = x*g % M
L = {a: mp.log(2*abs(mp.sin(mp.pi*a/M))) for a in logs}
prod = mp.mpf(1)
for j in range(1, 125):
    s = mp.mpc(0)
    for a, k in logs.items():
        s += mp.expjpi(mp.mpf(2*j*k)/125) * L[a]   # chi_j(g^k) = e^{2 pi i j k/125}, trivial on mu_4 (k = 0 mod 125)
    prod *= abs(s)
hR = prod / mp.mpf(2)**124
print('hR =', mp.nstr(hR, 25))
# discriminant check: conductor of chi_j = 625/(5^{v5(j)}) * ... order of chi_j = 125/gcd(j,125); conductor 5*order
import math
e = 0
for j in range(1,125):
    ordj = 125//math.gcd(j,125); f = 5*ordj
    e += round(math.log(f,5))
print('log5 D =', e)
