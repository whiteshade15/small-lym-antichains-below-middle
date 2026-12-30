"""python3 verify.py  -- exact checks of PROOF.md (standard library, seed fixed, about 1 min)."""
import random
from fractions import Fraction as Q
from math import comb
from itertools import product
def table(v, r, t):                       # f[X] for all X, by spans (bitmask of reachable vectors)
    n = len(v); S = [1]*(1 << n)          # S[X] = set of subset sums, as a bitmask on V
    for X in range(1, 1 << n):
        i = X.bit_length()-1; s = S[X ^ (1 << i)]
        S[X] = s | sum(1 << (a ^ v[i]) for a in range(1 << r) if s >> a & 1)
    return [s >> t & 1 for s in S]
def ext(f, n):
    N = 1 << n
    M = [X for X in range(N) if f[X] and all(not f[X ^ (1 << i)] for i in range(n) if X >> i & 1)]
    Z = [X for X in range(N) if not f[X] and all(f[X | (1 << i)] for i in range(n) if not X >> i & 1)]
    return M, Z
L = lambda F, n: sum((Q(1, comb(n, bin(Y).count('1'))) for Y in F), Q(0))
def is_max_antichain(F, n):
    if any(a != b and a & b == a for a in F for b in F): return False
    return all(any(a & X in (a, X) for a in F) for X in range(1 << n))
def fam1(f, n):
    M, Z = ext(f, n); return Z + [Y for Y in M if not any(z & Y == z for z in Z)], M, Z
def fam2(f, n):
    h = n//2; M, Z = ext(f, n); size = lambda X: bin(X).count('1')
    A = [z for z in Z if size(z) < h] + [X for X in range(1 << n) if size(X) == h and not f[X]]
    return A + [Y for Y in M if not any(z & Y == z for z in A)]
def b1(n, r): return Q(r, 2**r) + Q((n+1)*2**r, 2**(n+1))
def b2(n, r): h = n//2; return Q(r, 2**r) + Q(2**r, 2**(h+1)) + Q((n+1)*2**r, 2**(n+1))
# 1. exhaustive average for small (n, r): the first moment bounds, all choices of v
for n, r in [(2,1),(3,1),(3,2),(4,1),(4,2),(5,2),(6,2),(4,3)]:
    tot1 = tot2 = Q(0); cnt = 0
    for v in product(range(1 << r), repeat=n):
        f = table(v, r, 1); cnt += 1; F, M, Z = fam1(f, n)
        if any(f): assert is_max_antichain(F, n)
        tot1 += L(M, n) + L(Z, n)
        if r <= n//2 and any(f):
            G = fam2(f, n); assert is_max_antichain(G, n) and all(bin(X).count('1') <= n//2 for X in G); tot2 += L(G, n)
        elif r <= n//2: tot2 += 1
    assert tot1/cnt <= b1(n, r)
    if r <= n//2: assert tot2/cnt <= b2(n, r)
    print('n,r =', n, r, 'mean L(M)+L(Z) =', float(tot1/cnt), '<=', float(b1(n, r)))
# 2. random larger cases
rng = random.Random(20261230)
for n, r in [(8,4),(9,5),(10,5),(11,6)]:
    best = 2
    for _ in range(12):
        v = [rng.randrange(1 << r) for _ in range(n)]; f = table(v, r, 1)
        if not any(f): continue
        F, M, Z = fam1(f, n); assert is_max_antichain(F, n) and all(bin(Y).count('1') <= r for Y in M); best = min(best, L(F, n))
        if r <= n//2: assert is_max_antichain(fam2(f, n), n)
    print('n =', n, 'best L =', float(best), 'bound', float(b1(n, r)), 'best of [HPW] family', float(min(Q(2*comb(2*k+1, k+1), comb(n, k+1)) for k in range((n-2)//2+1))))
# 3. numerical size of the bounds
for n in (50, 100, 200, 400):
    print(n, 'rate Thm1', float(min(b1(n, r) for r in range(1, n)))**(1/n), 'rate Thm2', float(min(b2(n, r) for r in range(1, n//2)))**(1/n))
print('OK')
