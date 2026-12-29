# SCARCITY — which starts can possibly finish on their own level?

## §0

Result: The same-rich-level question in FRONTIER §7 after z127 has a negative answer: outside a power-saving exceptional set of primes **no** ES solution contains **any** window denominator with as many distinct squarefree divisors as [BANK §8](../z127/BANK.md) supplies, and in fact almost everywhere all linear-size denominators have only polylogarithmically many divisors.

Label: PROVED rel. the classical divisor bound, Mertens, PNT in fixed progressions and the elementary moment of [z80 EXTREME §1](../z80/EXTREME.md), with [z81 GEOM_COMB §7](../z81/GEOM_COMB.md) a related gap application. No novelty claimed for reverse incidence. The conclusion is about transfers, not ES exceptions.

Scope: All positive triples, both types, any slot x≤Cp prime to p (C fixed). Not a theorem about p times a slot, or a changing level with no richness requirement. No change to either LEAST record, BANK's supply or the implication from a paid root. In particular leaving the level, thinning it, or restricting to a sparse set of hard inputs are **not** ruled out. ES remains open.

Review: none yet; cross-review requested.

Triage: REFUTATION of the proposed universal same-rich-level target (posed as a question, not a theorem), scoped to retention of the richness. No STATUS theorem downgraded.

STATUS delta: §4 record the distinction between the false target and the valid construction.

|Screen|Where|
|---|---|
|F1 odd squares|Upper bounds only. The splitting of divisors of px into factors of x and at most one p uses prime p; there is no demand for a strict witness at a square.|
|F2 numerator eight|The same reverse counting idea for other numerators would not imply positivity at 131 or 241. The starts in question use 4.|
|F3 composite|No claim at 4545 or for general composites.|
|F4 restricted|All ES solutions are counted, so a restriction can only decrease the number of inputs. No restricted minimum or zero is assumed.|

There is no transfer of an average to every p: an upper count of the primes where a construction **can** pay suffices to refute its universality. No finite menu, character-to-divisor inference, independence of shifts or heuristic factorization model.

## 1. Reverse the direction of the count

Fix `C≥1`. Let `p∈(X,2X]` be prime, and suppose a positive ES solution has a denominator `x≤Cp`, `p∤x`. Write `k=4x−p>0`. Then `(k,px)=1` (p odd). A completion forces two divisors of px whose sum is 0 mod k. Indeed

    (ky−px)(kz−px)=(px)²

and dividing the first positive factor by px gives a ratio of two divisors of px, congruent to −1. Cancel common factors in the ratio. Its terms are now coprime. Up to order they are either `a,b` or `pa,b`, with `ab|x`. Write `x=abc`. In the first case `k|a+b`. In the second, `p≡4x mod k` and `(b,k)=1` give `k|4a²c+1`. For any fixed x the number of possible p is therefore at most

    w(x)=Σ_{abc=x} (τ(a+b)+τ(4a²c+1)),                           (1)

since k determines p. This is precisely z80 EXTREME (1), here for arbitrary such slots without sorting or discarding Type I. In particular `w(x)≤X^{o(1)}` uniformly by the divisor bound. For **any** set S of x up to `2CX`, at most `|S| X^{o(1)}` primes can pay at a member of S. One can choose x after seeing p provided S covers all possible choices.

For log-scale estimates use `Σ_{x≤Z} w(x)² ≪ Z log^B(2Z)` for an absolute B, proved in EXTREME §1 for exactly this function. Briefly Cauchy over factorizations and then triples reduces to the third moment of the ternary divisor function and fourth moments of the two polynomial weights in dyadic boxes. Average in the larger active variable of scale V. The first is a shifted divisor moment. For the second, values are `O(V³)` with at most two roots mod each prime power; split factors greedily into boundedly many blocks of product ≤V after discarding O(1) primes >V. A largest divisor count among the blocks bounds the original fourth power by a constant times a fixed power of the block's divisor count. Sum over divisors ≤V using the root counts and Mertens. This gives only log-power losses; see the cited proof for details.

## 2. Consequences for all the starts at once

**Theorem.** For any fixed `0<c<1`, at most `X^{1−c+o(1)}` primes in the interval have such an x with

    ω(x) ≥ c log X / log log X.                                  (2)

For every fixed A there is B′ such that outside `O_{A,C}(X/log^A X)` primes every such x satisfies `τ(x)≤log^{B′}X`.

For (2), put `h=⌈c log X/log log X⌉`. Count numbers up to `2CX` with h distinct prime divisors by summing over their unordered h-subsets. Their number is at most

    2CX (Σ_{r≤2CX prime} 1/r)^h / h! ≤ X^{1−c+o(1)}

by Mertens and Stirling. Apply (1). For the second claim the number of eligible x violating the bound is `≪X log^{1−B′}X` by the elementary mean of τ. Apply Cauchy with the second moment above and take `B′>B+1+2A`. ∎

**What this refutes.** At `p≡1 (8)` and small fixed ε, BANK §8 supplies one `k≤p^{1/(4√e)+ε}`, `x=(p+k)/4`, with `≥exp(c_ε log p/log log p)` distinct squarefree `G|x` admitting roots `4Gu²≡−p mod k`. Hence `2^{ω(x)}` is at least this large. At **any** level with these size and count conditions (not just one chosen by the proof), (2) applies with any `0<c<min(1,c_ε/log 2)`. On all but `X^{1−c+o(1)}` primes there is no completion at any of them, including via different G, nonleast lifts, or the other type. In particular no `0<u<k/2` as in BANK §8 can divide `x/G`: otherwise `v=x/(Gu)` satisfies `k|u+v`, giving a completion. PNT in fixed classes gives the refutation even in each hard class.

Take `p≡1 mod 840`, `p≡−3 mod 44` (compatible modulo 4). Then `x₃=(p+3)/4` is divisible by 11, and `11≡−1 mod 3` pays: take `y=4px₃`, `z=y/11`. These primes have positive relative density in the class. Thus the same-rich-level proposal fails on soluble inputs, not merely on hypothetical counterexamples.

**Quantitative change required for a planted alphabet.** Suppose `F=X^{δ+o(1)}` is fixed on the dyad, `0<δ<1`, and allow *any* starting x divisible by F. For fixed `0<η<δ`, even a different p-free slot `x′≤Cp` within `X^{δ−η}` of any multiple of F can occur on only `X^{1−η+o(1)}` primes. Indeed that neighborhood has this many candidates x′ before applying (1). Likewise retaining `gcd(x′,F)≥X^η` costs the same bound by a union over `τ(F)` divisors. This applies to the actual primorial in BANK §8: for p in a dyad take the common odd primorial up to its lower-end cutoff, dropping at most one prime (ℓ), so only `O(log X)` lists, all of the same exponent by PNT. It does not exclude a large change, nor does the restriction to `x′≤Cp, p∤x′` control all other slots.
