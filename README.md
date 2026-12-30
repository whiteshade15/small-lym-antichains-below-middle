# Maximal antichains of small LYM weight, below the middle layer

Cyrus White (whiteshade15). Found and written with an AI system (Claude), checked by separate AI agents, no human referee.

For maximal antichains F of subsets of [n], let L(F) = sum of 1/C(n,|Y|). Horn, Paprzycki and Walsh (arXiv 2612.22488, open problem 4) ask for the
exponential order of the minimum r_n of L when all members have size at most n/2; they prove (0.7593...)^(n+o(n)) <= r_n <= (0.8959...)^(n+o(n)).

**Result.** r_n <= 0.7990^n for all large n (PROOF.md, Theorem 3), by random vectors over the field with two elements, using several independent systems at once.
The question stays open (0.7593 against 0.7990). The bound is asymptotic: the explicit upper bound falls below 0.799^n only near n = 10^6.

## Prior work
- Chengyi Fang, *The exponential rate of the minimum Lubell weight of a maximal antichain* (27 December 2026, Zenodo 10.5281/zenodo.25675302,
  github.com/F1Justin/MathLab): the unrestricted minimum is 2^(-n/2+O(log n)), which answers problems 1 and 2, by a random binary matrix. PROOF.md contains a short proof
  of 2^(-n/2+o(n)) by the same method, only as a base for Theorem 3; the priority is Fang's. That paper does not treat problem 4.
- github.com/blakestone-x/math, *Rank-capped maximal antichains of small Lubell weight* (29 December 2026), builds on Fang and was the first improvement on problem 4 that we know of:
  limsup r_n^(1/n) < 0.80465, with a mixture of one and two independent affine constraints per element. It also treats sizes at most h = o(n), which we do not.
  Our bound 0.7990 is smaller. We found our proof without knowing that text and read it on 30 December, before publishing; the two methods are close.
- Problem 3 (sizes at most a fixed K): the-omega-institute/trureturing, issues 44531 and 44573. Not treated here.

## Caveats
Novelty of 0.7990 is assumed, not established: arXiv, Zenodo, OpenAlex, GitHub and the web were searched on 30 December 2026.
No human has reviewed the proof. Most fragile point: the weight of the small maximal sets with f = 0 when their size is near one of the ranks r_m, and the thin numerical margin (0.79899 against 0.7990).

Check: `python3 verify.py` and `python3 verify3.py` (standard library, seconds, last line OK).
