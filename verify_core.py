"""Shared brute-force tools."""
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
def is_max_antichain(F, n):
    if any(a != b and a & b == a for a in F for b in F): return False
    return all(any(a & X in (a, X) for a in F) for X in range(1 << n))
