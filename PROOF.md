# Maximal antichains of LYM weight 2^(-n/2+o(n))

Cyrus White (whiteshade15). AI-assisted; no human referee.

**Priority.** The rate in Theorem 1 was announced before us: Chengyi Fang, *The exponential rate of the minimum Lubell weight of a
maximal antichain*, Zenodo 10.5281/zenodo.25675302 (27 Dec 2026), with a random binary matrix (see also the GitHub issue
1337isnot1337/solved-conjectures #3293). Theorem 1 is kept here only as the base of Theorem 3. Fang does not treat r_n. For r_n, the repository
blakestone-x/math (*Rank-capped maximal antichains of small Lubell weight*, 29 Dec 2026) gives limsup r_n^(1/n) < 0.80465 before us; Theorem 3 lowers this to 0.7990.

**Notation.** `L(F) = sum_{Y in F} 1/C(n,|Y|)` for a family F of subsets of [n]; `L_n` is the minimum of L over
maximal antichains of 2^[n]; `r_n` is the same minimum over maximal antichains whose members all have size at most
h = floor(n/2). Source of the questions: *Maximal antichains of small LYM weight*, arXiv 2612.22488 (abbreviated [HPW]),
Theorem 1.2 (lower bound: Theorem 3.2) and Section "Open problems", items 1, 2 and 4. There: 2^(-n/2+o(n)) <= L_n <= (4/5)^(n+o(n)), and
(0.7593...)^(n+o(n)) <= r_n <= (0.8959...)^(n+o(n)).

**Theorem 1.** For every n >= 1 and 1 <= r <= n, `L_n <= r 2^(-r) + (n+1) 2^(r-1-n)`. With r = ceil(n/2) this is
`O(n) 2^(-n/2)`; hence, with the lower bound of [HPW], `L_n = 2^(-n/2+o(n))` and `lim L_n^(1/n) = 1/sqrt(2)`.

**Theorem 2.** For 1 <= r <= h, `r_n <= r 2^(-r) + 2^(r-1-h) + (n+1) 2^(r-1-n)`. With r = floor(n/4), `r_n <= 2^(-n/4+o(n))`,
of rate 2^(-1/4) = 0.8408... .

Theorem 3 below improves this to 0.7990. Question 4 (the exact order of r_n) stays open: the lower base is still 0.7593.

## Lemma (repair)
Let f : 2^[n] -> {0,1} be monotone. Let M be the family of minimal sets with f = 1 and Z the family of maximal
sets with f = 0. Then `F = Z u {Y in M : Y contains no member of Z}` is a maximal antichain.

*Proof.* M and Z are antichains. A member of M is not contained in a member of Z (f is monotone), and by construction no
member of Z is contained in a kept member of M. So F is an antichain. Let X be any set. If f(X) = 0, X is contained in a member
of Z. If f(X) = 1, X contains some Y in M; either Y is kept, or Y, hence X, contains a member of Z. So X is comparable with a
member of F. []

## The function
Let V = F_2^r, fix t != 0 in V, and let v_1, ..., v_n be vectors of V. Put f(X) = 1 iff t lies in the span of {v_i : i in X}.
f is monotone and f(empty) = 0.

* (a) If Y is minimal with f = 1, then sum_{i in Y} v_i = t (t is a sum over some subset of Y, which has f = 1, so is Y), and
  (v_i)_{i in Y} is linearly independent: a non-empty D in Y with sum_{D} v_i = 0 would give sum_{Y\D} v_i = t, against
  minimality. So 1 <= |Y| <= r.
* (b) If f(X) = 0, some linear form u on V vanishes on every v_i, i in X, and has u(t) = 1. Then X is contained in
  Z_u = {i : u(v_i) = 0}, and f(Z_u) = 0. So every maximal set with f = 0 is some Z_u, with u one of the 2^(r-1) forms such that
  u(t) = 1.

## Proof of Theorem 1
Take v_1, ..., v_n independent and uniform in V. For a fixed non-empty Y, P(sum_Y v_i = t) = 2^(-r), so by (a)
`E L(M) <= sum_{w=1..r} C(n,w) 2^(-r) / C(n,w) = r 2^(-r)`.
For fixed u != 0 the events u(v_i) = 0 are independent of probability 1/2, so Z_u is a uniform random subset of [n] and
`E 1/C(n,|Z_u|) = sum_{j=0..n} 2^(-n) = (n+1) 2^(-n)`. By (b), `E L(Z) <= 2^(r-1) (n+1) 2^(-n)`.
Let W be the total expectation bound r 2^(-r) + (n+1) 2^(r-1-n). Some choice of the v_i has "L(M) + L(Z) <= W". If f is not
constant for that choice, the Lemma gives a maximal antichain of weight at most W. If f is constant then f = 0 and Z = {[n]},
so L(Z) = 1 and W >= 1, and the bound is trivial because every antichain has L <= 1 (LYM). []

## Proof of Theorem 2
Same f, r <= h. Let F consist of
 (i) the members of Z of size less than h, (ii) all sets of size h with f = 0, (iii) the members of M containing no set of (i) or (ii).
*Antichain.* Two sets of (i), or two of (ii), or two of (iii) are incomparable. A set of (i) is maximal with f = 0, so it is not contained in
a different set with f = 0; a set of (ii) is not contained in a smaller one. A set of (iii) has f = 1, so it is contained in no set of (i) or (ii), and
contains none by construction. *Maximal.* Let f(X) = 0 and X in Z' in Z. If |Z'| < h, X is contained in a set of (i). If |Z'| >= h, then X is contained in, or
contains, an h-subset of Z', which is in (ii). If f(X) = 1, X contains some Y in M, and Y is kept or contains a set of (i) or (ii).
*Sizes.* Sets of (iii) have size at most r <= h by (a).
*Weight.* E L(iii) <= r 2^(-r) and E L(i) <= (n+1) 2^(r-1-n) as before. For |X| = h, P(f(X) = 0) <= 2^(r-1) 2^(-h) by (b), so
E L(ii) <= 2^(r-1-h). []

## Theorem 3 (several independent linear functions)
**Theorem 3.** Let K >= 1 and 0 < a_1 <= ... <= a_K < 1/2 be fixed reals, and l_m = -log2(1 - 2^(-m)) (so l_1 = 1). Put

    x = min( a_1,  sum_{i=1..K} (1/2 - a_i),  min_{1<=m<=K} [ sum_{i<m} (a_m - a_i) + l_m (1 - a_m) ] ).

Then r_n <= 2^(-xn+o(n)). For K = 6 and suitable a_i this gives r_n <= (0.7990)^n for large n: take
(a_i) = (0.32375, 0.39741, 0.47156, 0.48966, 0.49576, 0.49811) (verify3.py, exact rationals). "Large" is very large here: with these a_i our
upper bound falls below 0.799^n only near n = 10^6 (at n = 2000 its n-th root is about 0.8017, numerical).

*Construction.* Let r_i = floor(a_i n). For each i take, independently, uniform vectors v^i_1,...,v^i_n in F_2^(r_i), a fixed t_i != 0, and
f_i(X) = 1 iff t_i in span_i(X) := span{v^i_e : e in X}. Let f = max f_i, and let F be built from f as in the proof of Theorem 2: (i) maximal sets with
f = 0 of size < h; (ii) all sets of size h with f = 0; (iii) minimal sets with f = 1 containing no set of (i) or (ii). A minimal set with f = 1 is
minimal for some f_i, so has size at most r_i < h (n large), and the proof that F is a maximal antichain with all sizes <= h applies word for word.

*Weight of (iii).* Such a set is minimal for some f_i, so the expected weight is at most sum_i r_i 2^(-r_i) = 2^(-a_1 n + o(n)).

*Weight of (ii).* For |X| = h, P(f(X) = 0) = prod_i P(f_i(X) = 0) <= prod_i 2^(r_i - 1 - h) = 2^(-n sum(1/2 - a_i) + O(1)).

*Weight of (i).* It is sum_{j<h} P_j in expectation, where P_j is the probability that a fixed j-set X is maximal with f = 0. Let c_i be the codimension of
span_i(X) in F_2^(r_i). If f(X) = 0 then every c_i >= 1. Condition on the vectors indexed by X. For e not in X, f_i(X u e) = 1 iff v^i_e lies in
t_i + span_i(X), of probability 2^(-c_i), independently over i and e. Hence

    P_j = E[ 1_{f(X)=0} (1 - prod_i (1 - 2^(-c_i)))^(n-j) ].                                   (*)

Fix d > 0 small and let m = m(j) be the number of i with r_i < j + dn (these are i = 1..m). For i > m, c_i >= r_i - j >= dn. For i <= m, c_i >= 1. So the base
in (*) is at most 1 - 2^(-m) + K 2^(-dn). Moreover for j >= r_i, P(c_i >= 1) <= 2^(r_i - j) (union over the non-zero linear forms). By independence,

    P_j <= 2^( - sum_{i<=m} max(0, j - r_i) ) (1 - 2^(-m) + K 2^(-dn))^(n-j).

If m = 0 this is at most (K 2^(-dn))^(n/2), negligible. If m >= 1, write j = bn; the exponent of the bound is, up to o(1),
-g_m(b) with g_m(b) = sum_{i<=m} max(0, b - a_i) + l_m (1 - b), and b >= a_m - d - o(1). For b >= a_m the slope of g_m is m - l_m >= 0, so
g_m(b) >= g_m(a_m) = sum_{i<m}(a_m - a_i) + l_m(1 - a_m) >= x; for a_m - d - o(1) <= b <= a_m, g_m changes by at most (K+1)(d + o(1)). So
P_j <= 2^(-(x - (K+1)d) n + o(n)) for all j < h. Let d -> 0.

*Conclusion.* The expected total is 2^(-xn+o(n)); some choice attains it. If f were constant (f = 0) the weight of (ii) would be 1, impossible for large n when x > 0. []

K = 1 gives Theorem 2. Numerically (optimising the a_i in floating point, not proved): K = 2 gives 0.8036, and K -> infinity about 0.79895. The lower bound 0.7593 is not reached.

## Remarks
1. Explicit families with the same structure: n = 7, supports of the 7 lines of the Fano plane and their complements, weight 2*7/C(7,3) = 0.4 (take r = 4, v_i = (1, i), t = (1, 0)).
   This is not a record: at n = 7 the family of [HPW] has weight 2/7. The gain is asymptotic.
2. The remaining gap for L_n is polynomial: lower bound C(n/2,n/4)^(-1) ~ sqrt(pi n/4) 2^(-n/2) for 4 | n [HPW], upper bound O(n) 2^(-n/2).
3. The construction is probabilistic (first moment); every bound in it is explicit.
