# z121 BUDGET — integral lifts, and where they must be independent

## §0

Result: Failure of an **integer** sign lift on positive triples forces a literal signed hit, strictly improving the fourth-root test; the exact changing-window identity also admits a joint test with all positive pairs, but identifying the lifts across offsets gives false positives even at each sufficiently large prescribed input.
Label: PROVED (elementary §§1,3; §2 also Dirichlet; §4 rel. Maynard's dense cluster theorem, Elsholtz–Tao Prop. 1.7 and Dirichlet GRH as in `notes/z84/LIT_SCOUT.md` §2, Lean verification reported, unrefereed, deduction not formalized).
Scope: One arbitrary prime offset for the sufficient conditions; selected *families* of offsets for the obstruction. No assertion that every prime has a successful window, or lacks one. No priority claim.
Review: none
Triage: METHOD-CX
STATUS delta: none

## 1. Saturating short relations before rounding

Use `notes/z120/SYNTHETIC.md` §§1,15. Fix a prime `p≡1 (4)` and prime `q=4x−p≡3 (4)`, `p/4<x≤3p/4`. On prime letters `r_i` in `px` let `b_i` be the bit of `(r_i/q)=(−1)^{b_i}`, `v_i≥1` the allowed multiplicities (at most the true ones), `Φ(w)=∏r_i^{w_i} mod q`. A signed hit means `Φ(w)=−1`, `|w_i|≤v_i`. It is enough: write the ratio as `a/b` in lowest terms, `ab|px`. With `c=(a+b)/q`, the denominators are `x,cpx/a,cpx/b`. Conversely a completion at x gives a hit for the full multiplicities by factoring `(qy−px)(qz−px)=(px)²` as in the source.

Let C be any integer matrix of **positive kernel** columns (`Φ(C_j)=1`; entries may have either sign). Ask for an integer column h such that

    Cᵀ h = 0,       h_i ≡ b_i (2).                                  (1)

**Theorem.** In either of the following regimes, impossibility of (1) forces a hit:

* For each j, `Σ_i |C_ij|/(v_i+2) ≤ 1`. In particular use **all** columns of ℓ¹ length ≤3, even with one paid occurrence per prime.
* With the full list and true budgets, x even, use the column of `4x/p` and any columns of ℓ¹ length ≤2. The former may be arbitrarily long and **overdraws** the twos by two.

The equations over `ℤ/4` instead of ℤ are exactly the fourth-root lift in z120 §15. Here all depths can be tested at once by integral linear algebra. The contrapositive of the theorem supplies a single lift to all depths at that row, not just one solution per depth.

**Proof.** Write `W=ℤ^N∩span_ℚ C`. A bit assignment lifts in (1) iff it annihilates W mod 2: complete a basis of the saturated sublattice W to a basis of `ℤ^N` (Smith form); on the complement lift the bit functional arbitrarily. On failure take `w∈W` of odd bit sum. Then `Φ(w)` is a nonsquare; raising it to `(q−1)/2` gives `−1`. Thus there is an integral vector `Cz` of value `−1` with z rational. It suffices to round z to integers m with

    |(C(z−m))_i| ≤ v_i.                                            (2)

Here is a floating-variable proof. Subtract the initial integer parts. Keep the remaining variables inside `[0,1]`, freezing them on reaching an endpoint. Start with all rows exact. With F the set of unfrozen columns, drop any row whose active degree `d_i=Σ_{j∈F}|C_ij|` is ≤`v_i+1`. At termination its change since dropping will be strictly less than `v_i+1` (zero if there were no active entries), hence within (2) by integrality. If there are fewer surviving rows than active columns, move along a nonzero null direction of the surviving equations on F until another endpoint. Repeat until finished or there are at least `|F|>0` surviving rows, each with `d_i≥v_i+2`.

In the first regime summing `|C_ij|/(v_i+2)` shows equality throughout. These weights give a matching assigning each surviving row a distinct active column on its support, by Hall. In the second regime the long column must still be active, by the first-regime count with strict slack for pairs. Apart from row 2 (meaning the prime 2), every surviving row needs ≥2 occurrences from the other columns, as the long one contributes at most `v_i`. There are only `2(|F|−1)` available, so again equality: row 2 survives, gets nothing from the pairs and has degree `v_2+2`; every other surviving row has degree `v_i+2` and gets exactly two from pairs. Match the long column to row 2, the others by Hall with weights `|C_ij|/2` on the pair columns.

Finally in a surviving row the active expression has integral target strictly between its integral extrema, which differ by `v_i+2≥3`. The only possible violation of (2) is **one** extreme (if the target is one from the other extreme). Set the matched variable to avoid that extreme, all at once. This works also for negative entries and repetitions. Now `C(z−m)` has the original value `−1` and obeys the actual budget. ∎

## 2. Arbitrary depth can matter even for triples

For each power `K=2^j≥4` and `n≥4`, at some forced prime offset of a hard prime p, on a specified list of prime axes of x, all positive triples (including shorter or repeated ones) admit (1) mod K but not mod `2K`. A signed hit there needs at least n axes **on this list**. This compares with z120 §16, not with a search using every prime outside the list.

Use labels `a_1,…,a_n` of product `−1` and a free label z. Read a word of length `Kn` consisting in order of K copies of each `a_i`. Include as further letters `z_0=z,z_1,…,z_{Kn−1}`, z times each successive prefix product. It closes: `z_{Kn}=z_0`. The triples `z_{d+1}/(z_d a_i)` along this cycle have value one. Their sum forces `K Σ h(a_i)=0`, impossible mod `2K` because the product has negative sign.

Choose the labels generically as follows. Begin with distinct positive ordinary primes for `a_1,…,a_{n−1},z`, and set `a_n=−1/(a_1⋯a_{n−1})` over ℚ. Choose q prime `3 mod 4` so large that on the finite test set (all triples and every vector of digits `0,±1` on the list) a product is `±1 mod q` only if already so over ℚ, and all labels are units. Thus a test product of value `±1` has net z exponent zero and, after expanding prefixes, the same exponent r at every `a_i`. Each letter contributes to at most **one** coordinate modulo K after expansion in the a's. A test supported on `<n` letters therefore has `K|r`. This excludes a negative hit and proves compatibility mod K for every positive triple: just lift the bits on the a's and z and use the prefix rules. The n-letter product itself hits.

Realize every letter by a distinct prime `>max(7,q)` in the designated class mod q by Dirichlet. For R their product choose p prime large in `1 mod 840`, `−q mod 4R` and any nonsquare class mod q. These are compatible reduced classes. Then `R|x`. No unknown cofactor is used to pay the hits or excluded from the actual window.

## 3. Shared lifts do not follow from simultaneous misses

By reciprocity at any such row the bit of a prime `r|x` is the bit of `(r/p)`, independent of the window (for 2 use the supplement). On forced rows `(p/q)=−1` even the p bit is shared. But **not** the higher digits. Already at `p=129361≡1 (840)`:

| q | x | prime a | a² mod q | (a/q) |
|---|---|---|---|---|
| 59 | `3²·5·719` | 719 | 3 | −1 |
| 743 | `2·3²·13·139` | 139 | 3 | +1 |

Each positive triple `a²/3` forces `h(3)≡2h(a) mod 4`. These are contradictory on the common prime 3, yet neither full `px` box hits. Short exact check (trial division also verifies the displayed primes, and `p^{(q−1)/2}≡−1` in each row):

```python
p = 129361
for q, factors in [(59,[3,3,5,719]), (743,[2,3,3,13,139])]:
    S = {1}
    for r in factors + [p]:
        S |= {r*d % q for d in S}
    assert S.isdisjoint({q-d for d in S})
```

This is stronger than just hiding and reassigning quadratic bits (`notes/z103/FOURIER.md` §4). The selected windows are not meant to exhaust ES.

## 4. A forced inconsistency at every large p using the exact window changes

**Theorem.** Fix any `J≥2`. There exist `η>0` and an integer H such that, at **each** sufficiently large prescribed prime `p≡1 (8)`, there are J forced prime offsets `q_i∈[Q,2Q]`, `Q=p^{1−η}`, with these simultaneous properties:

1. Every full box misses. In particular every row admits its own integral lift for the long-column test of §1.
2. Even just the long columns `4x_i/p` have **no common lift mod `2^H`** with the correct bits on primes, meaning one h on the union of the primes satisfying all rows. This works pairwise on any two selected rows. The only overlap needed for the contradiction is equality of h on the common primes, not on all integers or residues.

Thus there is a uniform arithmetic supply of failed simultaneous lifts, even with exact valuation changes; the missing inference is to a failed **individual** lift. The columns in this theorem are the long ones, not prime triples as in §3.

**Proof.** Use Maynard, [*Dense clusters of primes in subsets*, arXiv:1405.2593v2](https://arxiv.org/abs/1405.2593v2), Hypothesis 1 and Theorem 3.1 with `θ=1/4, α=2, B=1, δ=1/4`. Unlike `notes/z81/GEOM_COMB.md` §2 the coefficients will vary with p. Fix a sufficiently large number k of forms so the theorem supplies at least J primes (`δ log k/C≥J` in its notation). Set `η=1/(200k)`. Select primes a,b of opposite signs at p in

    [p^{3η}, p^{3η}(1+p^{−η}/(100k))].

The ordinary and twisted prime number theorems under Dirichlet GRH suffice: the length `≫_k p^{2η}` beats the weighted error `O(p^{3η/2}log²p)`. For `1≤i≤k` set

    m_i = a^i b^{2k−i},     A_i = 64 m_i²,     A = min A_i,
    T = ⌈(p+5Q/4)/A⌉,        X = ⌊Q/(10A)⌋.

For `t=T+n`, `X≤n<2X`, all `L_i(n)=A_i t−p` lie in `[Q,2Q]`: `A_i/A≤1+p^{−η}/10` for large p. Here `A=p^{.06+o(1)}`, `X=p^{.94−η+o(1)}`. Both coefficients of each L are positive ≤`X²`, and the forms are distinct, primitive and admissible: at each prime other than p take `t=0` modulo it, and at p take `t=1`.

Use all positive integers for Maynard's set of arguments, and as prime set take the primes with `(q/p)=−1`. The integer distribution and concentration hypotheses are immediate by counting residues. In a class `n≡u (d)`, `d≤X^{1/4}`, `(L_i(u),d)=1`, the prime count is

    I_i/(2φ(A_i d)) + O(√Q log² p),

where `I_i` is the integral of `1/log y` over `[L_i(X),L_i(2X)]`. Indeed this is one reduced class modulo `A_i d`; the p-twist of every character in that expansion is nonprincipal as `p∤A_i d`. Apply the GRH estimates and partial summation, absorbing prime powers and endpoint errors. Comparing with `d=1` gives Maynard's normalization `φ_L(d)=φ(A_i d)/φ(A_i)`; total discrepancy `≪X^{1/4}√Q log²p` saves a power of p against X, enough for all fixed k. Also `φ(A_i)/A_i` times the individual prime count is asymptotic to `X/(2 log Q)`, more than `δ X/log X`. Hence `≫_k X/log^k X` arguments give at least J such primes together. All the distribution estimates are over auxiliaries at this same p.

For fixed i each successful x at `q_i=L_i(n)` gives an ordinary ES solution and determines n. By Elsholtz–Tao Prop. 1.7 the total number of solutions at p is `≤p^{3/5+o(1)}` (also used in `notes/z104/SPLICE.md` §6). Even deleting those n for any i leaves a choice. Take J of its prime rows. They are forced by reciprocity and have

    x_i=16t m_i²,      x_i/x_j=(a/b)^{2(i−j)}.

Both a,b are paid in every row. Subtract the equations of the long columns in (1):

    2(i−j)(h(a)−h(b)) = 0.

The difference of h's is odd. Take `2^H>2k`. This proves the contradiction even at fixed finite depth. ∎

## 5. Screens and gap

| Screen | Outcome |
|---|---|
| F1 odd squares | On unit rows all letters from x have positive Jacobi sign, as does a square input treated as one block. The zero lift works. Neither the negative product in §2 nor opposite p-signs in §4 can be supplied. This is not a claim about scaling via proper factors. |
| F2 numerator 8 / C-even | The long column for 4 overdraws 2 by exactly **two**, saturating the last-row count in §1. Three extra twos at 8 break it. The triple lemma alone is numerator-blind and asserts no failure of a lift at `8/131`, `8/241`, or any C-even zero. |
| F3 composites | No lower bound at 4545 or other restricted composite zeros. The prime-input count and character arguments of §4 are not applied there. |
| F4 fourteen (★) zeros, 3361 | No restriction to (★) and no assertion of a successful prime offset at any test input. For example `3361, x=841, q=3` has `29²=x` and the single positive column `29²` already forces `29≡−1`; this need not pay a prescribed subline. |

`FRONTIER.md` §§3–4: the positive test uses the full residue at a moving modulus, not a local-global inference, universal coverage, signed-denominator reflection or a transferred cap. It has no lower-bound main term. The large supply in §4 is deliberately of **nonpayments**, not power-many solutions, and has no implication from selected rows to all rows. Neither choosing q to violate (1) in one actual budget nor a justified compatibility condition that would yield that violation is proved, including at near-squares. Ordinary ES remains open.
