\\ Lemma U (n = 1) for k_p, independent implementation: discrete logarithms by znlog, gcd in F_ell[X] by PARI.
p = 59; m = p^2; g = 1 + p;
Dl = Set(vector(p-1, a, lift(Mod(a,m)^p)));
PhiP = polcyclo(p);
\\ test one prime R: returns 1 if gcd(sum d_j X^j, Phi_p) = 1 over F_ell
testR(ell, R) = {
  my(x = 2, z, om, o, d = vector(p), u, num, den, gj);
  until(z^(m/p) != Mod(1,R), z = Mod(x,R)^((R-1)/m); x++);
  x = 2; until(om != Mod(1,R), om = Mod(x,R)^((R-1)/ell); x++);
  for(j = 0, p-1,
    gj = lift(Mod(g,m)^j); num = Mod(1,R); den = Mod(1,R);
    for(k = 1, #Dl, num *= (1 - z^(gj*g*Dl[k] % m)); den *= (1 - z^(gj*Dl[k] % m)));
    if(num == 0 || den == 0, return(0));
    u = (num/den)^((R-1)/ell);
    d[j+1] = znlog(u, om, ell));
  poldegree(gcd(Pol(Mod(Vecrev(d), ell)) * Mod(1,ell), PhiP * Mod(1,ell))) == 0 };
\\ first prime R = 1 mod 2 ell p^2 (t = 1, 2, ...) that passes, at most 20 primes; 0 if none
lemU(ell) = {my(F = 2*ell*m, R = F + 1, used = 0);
  while(used < 20, if(isprime(R), used++; if(testR(ell, R), return([R, used]))); R += F); [0, used]};
