"""python3 verify3.py -- checks of Theorem 3: exponent (rational, outward rounding), formula (*), and the family itself."""
import random
from fractions import Fraction as Q
from itertools import product
from math import log2
from verify_core import table, is_max_antichain, ext
# 1. exponent for K = 6; l_m replaced by a rational lower bound, checked by integer powers
a = [Q(x, 10**5) for x in (32375, 39741, 47156, 48966, 49576, 49811)]
D = 10**4
def low(m):                                     # largest p/D with 2^(-p/D) >= 1-2^(-m), checked by integers: 2^p (2^m-1)^D <= 2^(mD)
    p = int(D * -log2(1 - 2.0**-m))
    while 2**p * (2**m - 1)**D > 2**(m*D): p -= 1
    return Q(p, D)
l = [low(m) for m in range(1, 7)]
terms = [a[0], sum(Q(1,2)-t for t in a)] + [sum(a[m]-a[i] for i in range(m)) + l[m]*(1-a[m]) for m in range(6)]
x = min(terms); print('terms', [float(t) for t in terms], 'x =', float(x), 'rate', 2**-float(x))
y = Q(323734, 10**6); assert x >= y                 # and 2^(-y) < 799/1000, by integers:
assert 1000**10**6 < 799**10**6 * 2**323734
# 2. formula (*) exactly, by enumeration of all vectors, and Theorem 3 family for K = 2
def rank_set(vs):
    S = {0}
    for v in vs: S |= {s ^ v for s in S}
    return S
for n, r1, r2, j in [(4,1,1,1),(4,1,2,1),(4,1,2,2),(5,1,1,2),(3,2,2,1)]:
    cnt = 0; rhs = Q(0)
    for v in product(range(1 << r1), repeat=n):
        T = table(v, r1, 1)
        for w in product(range(1 << r2), repeat=n):
            U = table(w, r2, 1); X = (1 << j) - 1
            cnt += (not (T[X] or U[X])) and all(T[X | 1 << e] or U[X | 1 << e] for e in range(j, n))
    for v in product(range(1 << r1), repeat=j):
        for w in product(range(1 << r2), repeat=j):
            A, B = rank_set(v), rank_set(w)
            if 1 in A or 1 in B: continue
            rhs += (1 - (1 - Q(len(A), 2**r1))*(1 - Q(len(B), 2**r2)))**(n-j)
    assert Q(cnt, 2**(n*(r1+r2))) == rhs / 2**(j*(r1+r2)); print('(*) exact for', (n, r1, r2, j), float(rhs / 2**(j*(r1+r2))))
rng = random.Random(3); size = lambda X: bin(X).count('1'); ok = 0
for n, rs in [(6,(2,2)),(8,(2,3)),(8,(3,3)),(9,(3,4)),(10,(3,4)),(8,(2,3,3))]:
    for _ in range(15):
        fs = [table([rng.randrange(1 << r) for _ in range(n)], r, 1) for r in rs]; f = [max(c) for c in zip(*fs)]; h = n//2
        if not any(f): continue
        M, Z = ext(f, n); A = [z for z in Z if size(z) < h] + [X for X in range(1 << n) if size(X) == h and not f[X]]
        F = A + [Y for Y in M if not any(z & Y == z for z in A)]
        assert is_max_antichain(F, n) and max(map(size, F)) <= h; ok += 1
print(ok, 'families checked: maximal antichains with all sizes <= n/2'); print('OK')
