# z121 BUDGET — integral lifts, and where they must be independent

## §0

Result: Failure of an **integer** sign lift on positive triples forces a literal signed hit, strictly improving the fourth-root test; across changing denominators one can cancel unpaid labels by flows, but identifying lifts at different moduli gives false positives even at each sufficiently large prescribed prime `p≡1 (8)` (rel. Dirichlet GRH, §4).
Label: PROVED (§1 and §2B transfer elementary; §2 rel. Dirichlet; §2B example also fixed-AP PNT and Elsholtz–Tao Prop. 1.7; §4 rel. Maynard's dense cluster theorem, Elsholtz–Tao Prop. 1.7 and Dirichlet GRH, Lean-checked as reported in `notes/z84/LIT_SCOUT.md` §2, unrefereed, deduction not formalized). CERTIFIED (§3 numerical examples at 129361 and 3368401, author's inline divisor-residue check and trial division, independently replayed in the review below). The arbitrary-prefix strengthening in §3B is CONDITIONAL on Dickson.
Scope: One prime pivot for the sufficient conditions; selected families of offsets for the Dickson-free examples and obstructions (§2B rel. Dirichlet, PNT, ET; §3 finite; §4 rel. GRH and inputs above). No assertion that every prime has a successful window, or lacks one. No priority claim.
Review: cross-model (Opus 5.5, [REVIEW_BUDGET_OPUS](../../data/z121/xreview/REVIEW_BUDGET_OPUS.md), `c731593b7`, ACCEPT-WITH-FIXES on `54364d06c`; wording and label fixes applied). Proofs checked throughout, §3 fully replayed, §§1,2B stress-tested, §2 and §2B residue examples sampled. Analytic steps and §2B donor realization checked by hand, not replayed; original Maynard and ET statements not independently rechecked; no full §2B or Dickson instance tested.
Triage: METHOD-CX
STATUS delta: none

## 1. Saturating short relations before rounding

Use `notes/z120/SYNTHETIC.md` §§1,15. Fix a prime `p≡1 (4)` and prime `q=4x−p≡3 (4)`, `p/4<x≤3p/4`. On prime letters `r_i` in `px` let `b_i` be the bit of `(r_i/q)=(−1)^{b_i}`, `v_i≥1` the allowed multiplicities (at most the true ones), `Φ(w)=∏r_i^{w_i} mod q`. A signed hit means `Φ(w)=−1`, `|w_i|≤v_i`. It is enough: write the ratio as `a/b` in lowest terms, `ab|px`. With `c=(a+b)/q`, the denominators are `x,cpx/a,cpx/b`. Conversely a completion at x gives a hit for the full multiplicities by factoring `(qy−px)(qz−px)=(px)²` as in the source.

Let C be any integer matrix of **positive kernel** columns (`Φ(C_j)=1`; entries may have either sign). Ask for an integer column h such that

    Cᵀ h = 0,       h_i ≡ b_i (2).                                  (1)

**Theorem.** In either of the following regimes, impossibility of (1) forces a hit:

* For each j, `Σ_i |C_ij|/(v_i+2) ≤ 1`. In particular use **all** columns of ℓ¹ length ≤3, even with one paid occurrence per prime.
* With the full list and true budgets, x even, use the column of `4x/p` and any columns of ℓ¹ length ≤2. The former may be arbitrarily long and **overdraws** the twos by two.

For length ≤3 the equations over `ℤ/4` instead of ℤ are exactly the fourth-root lift in z120 §15. Here all depths can be tested at once by integral linear algebra. The contrapositive of the theorem supplies a single lift to all depths at that row, not just one solution per depth.

**Proof.** Write `W=ℤ^N∩span_ℚ C`. A bit assignment lifts in (1) iff it annihilates W mod 2: complete a basis of the saturated sublattice W to a basis of `ℤ^N` (Smith form); on the complement lift the bit functional arbitrarily. On failure take `w∈W` of odd bit sum. Then `Φ(w)` is a nonsquare; raising it to `(q−1)/2` gives `−1`. Thus there is an integral vector `Cz` of value `−1` with z rational. It suffices to round z to integers m with

    |(C(z−m))_i| ≤ v_i.                                            (2)

Use Beck–Fiala-type iterated rounding with floating variables. Subtract the initial integer parts (translate all targets accordingly and restore the integer parts in m). Keep the remaining variables inside `[0,1]`, freezing them on reaching an endpoint. Start with all rows exact. With F the set of unfrozen columns, drop any row whose active degree `d_i=Σ_{j∈F}|C_ij|` is ≤`v_i+1`. At termination its change since dropping will be strictly less than `v_i+1` (zero if there were no active entries), hence within (2) by integrality. If there are fewer surviving rows than active columns, move along a nonzero null direction of the surviving equations on F until another endpoint. Repeat until finished or there are at least `|F|>0` surviving rows, each with `d_i≥v_i+2`.

In the first regime summing `|C_ij|/(v_i+2)` shows equality throughout. These weights give a matching assigning each surviving row a distinct active column on its support, by Hall. In the second regime the long column must still be active, by the first-regime count with strict slack for pairs. Apart from row 2 (meaning the prime 2), every surviving row needs ≥2 occurrences from the other columns, as the long one contributes at most `v_i`. There are only `2(|F|−1)` available, so again equality: row 2 survives, gets nothing from the pairs and has degree `v_2+2`; every other surviving row has degree `v_i+2` and gets exactly two from pairs. Match the long column to row 2, the others by Hall with weights `|C_ij|/2` on the pair columns.

Finally in a surviving row the active expression has integral target strictly between its integral extrema, which differ by `v_i+2≥3`. The only possible violation of (2) is **one** extreme (if the target is one from the other extreme). Set the matched variable to avoid that extreme, all at once. This works also for negative entries and repetitions. Now `C(z−m)` has the original value `−1` and obeys the actual budget. ∎

## 2. Arbitrary depth can matter even for triples

A prime offset q is **forced** if `(p/q)=−1`. The hard primes are those in the six Mordell classes `𝔐` of `STATUS.md`; the constructions here use the subclass `p≡1 (840)`.

For each power `K=2^j≥4` and `n≥4`, at some forced prime offset of a prime `p≡1 (840)`, on a specified list of prime axes of x, all positive triples (including shorter or repeated ones) admit (1) mod K but not mod `2K`. A signed hit there needs at least n axes **on this list**. This compares with z120 §16, not with a search using every prime outside the list.

Use labels `a_1,…,a_n` of product `−1` and a free label z. Read a word of length `Kn` consisting in order of K copies of each `a_i`. Include as further letters `z_0=z,z_1,…,z_{Kn−1}`, z times each successive prefix product. It closes: `z_{Kn}=z_0`. The triples `z_{d+1}/(z_d a_i)` along this cycle have value one. Their sum forces `K Σ h(a_i)=0`, impossible mod `2K` because the product has negative sign.

Choose the labels generically as follows. Begin with distinct positive ordinary primes for `a_1,…,a_{n−1},z`, and set `a_n=−1/(a_1⋯a_{n−1})` over ℚ. Choose q prime `3 mod 4` so large that on the finite test set (all triples and every vector of digits `0,±1` on the list) a product is `±1 mod q` only if already so over ℚ, and all labels are units. Thus a test product of value `±1` has net z exponent zero and, after expanding prefixes, the same exponent r at every `a_i`. Each letter contributes to at most **one** coordinate modulo K after expansion in the a's. A test supported on `<n` letters therefore has `K|r`. This excludes a negative hit and proves compatibility mod K for every positive triple: just lift the bits on the a's and z and use the prefix rules. The n-letter product itself hits.

Realize every letter by a distinct prime `>max(7,q)` in the designated class mod q by Dirichlet. For R their product choose p prime large in `1 mod 840`, `4R−q mod 4R²` and any nonsquare class mod q. These are compatible reduced classes. Then each selected prime divides x exactly once. No unknown cofactor is used to pay the hits or excluded from the actual window.

## 2B. Changing x: a transfer that does work

For donor pairs of integers `Y_e,Z_e` in `(p/4,3p/4]`, take any prime `q≡3 (4)` dividing **all** `4Y_e−p,4Z_e−p`, with `q≠p`. At `x=(p+q)/4` select paid prime axes with budgets v as before. Suppose after cancelling common parts the ratios have presentations

    Y_e/Z_e = (u_e/w_e) ∏ r_i^{D_ie},                              (3)

where `u_e,w_e` belong to one auxiliary list of positive q-units. Regard them as tail and head vertices; they can be wholly **unpaid** at x. Let B be the directed incidence matrix (tail positive), and b the bits at q on the paid axes. Ask for integers h on paid axes and g on vertices with

    Dᵀ h + Bᵀ g = 0,    h≡b (2).                                  (4)

No conditions on g. In particular use just ratios with one paid prime and two auxiliary labels. These give short relations **from integer changes**, since `Y_e−Z_e` is a multiple of q. We test positive products only, at a common reduction, not individual negative edges.

**Transfer.** If (4) fails then x hits, subject to the following sparsity check. For every nonempty edge set F with positive cycle rank `d(F)=dim ker_ℚ B_F`,

    #{i : Σ_{e∈F}|D_ie| ≥ v_i+2} < d(F).                           (5)

In particular no check beyond counting is needed if each paid row has ≤`v_i+1` occurrences in total. The actual words have allowance **v**, not `v+1`.

Indeed, for given h the first equation in (4) is equivalent to h annihilating `D ker_ℚ B`, by summing along paths, using integer potentials on a spanning forest. Thus (4) is (1) on the images under D of an integral cycle basis; what changes is the origin of the columns and the rounding check (5), which allows long cycles. As in §1 failure gives `w=Dz` integral of odd bit sum with `Bz=0`. Multiply z by `(q−1)/2`, obtaining an integral output of value `−1`. Round z as in §1 keeping `Bz=0` exact, never dropping the vertex rows. At any unfinished stage the fractional edges F support the remaining unknowns with integral vertex demands. They cannot be a forest by a leaf test. After dropping low-degree paid rows, (5) permits a nonzero null direction. Thus we reach integral m with `Bm=0` and `|D(z−m)|≤v`. By (3), `Φ(Dm)=1`, since the auxiliary factors cancel and `Y_e/Z_e≡1 (q)`. This gives the promised hit. In particular **none** of the vertex primes has to occur at x or be funded as a correction.

**Separation on selected lists.** This can fire when every donor window misses, (1) with all positive triples on the chosen paid list is feasible, and every hit on that list uses ≥n distinct axes, for any even `n≥4`. Here p varies and triple feasibility is vacuous: there are no nonzero positive columns of length ≤3 on the list. Use two groups of n letters. In each group designate half with exponent +1 and half −1; write the two signed monomials as U,V. Give the letters classes mod a prime `q≡3 (4)` with `U=V=−1` and no nonzero vector of digits `0,±1` of support `<n` or nonzero vector of length ≤3 evaluating to `±1`. As in §2 use independent ordinary primes over ℚ apart from the last letter of each group determined by its equation. Any such identity would have exponent vector an integral combination of the two disjoint signed vectors. Take q sufficiently large, then distinct prime representatives of all letters in `[R,(1+1/(100n))R]` for R large by fixed-AP PNT.

Use two disjoint directed cycles, the edge labels successive single terms in `UV` and `U/V` respectively. The cycle products are positive. Each paid letter occurs twice, so (5) holds. The two cycle equations force the h-sum on U to vanish, impossible by parity. Neither cycle alone is inconsistent: its one equation has coefficients `±1` and even prescribed parity. To physically realize (3), give successive vertices along each cycle residue classes `s_next=s_current·r_i^{±1}` starting at 1. Choose distinct auxiliary primes in these classes, of sizes within 1% of M times the corresponding **real** prefix product, for M sufficiently large, by fixed-AP PNT. Even across the closing edge the ratio `A_e/B_e=(u_e/w_e)r_i^{±1}` lies between 1/2 and 2, by the balanced signs and close sizes. Use M large enough to keep all primes distinct and all vertex primes greater than `q+1`; `A_e,B_e` here denote the coprime numerator and denominator, not matrix entries.

Choose arbitrarily large prime p in `1 mod 840`, `4P−q mod 4P²` for P the product of the paid primes, `1` modulo all vertex primes and nonsquare modulo q, by CRT and Dirichlet. Each paid prime occurs exactly once in x; no vertex prime divides x. For each edge take `Y_e=t A_e, Z_e=t B_e`. Both are in range and congruent to x mod q on an interval and residue class of t with `≫p` choices (parameters fixed before p). By the same Elsholtz–Tao upper bound as §4 we can avoid **all** successful donor denominators and use distinct ones throughout. The construction programs the two cycle products, not a way to find the required circulations at general p. Indeed unrestricted paths between arbitrary residue representatives can also encode a preselected hit twice; allowing those paths does not itself constitute supply.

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

This is stronger than just hiding and reassigning quadratic bits (`notes/z103/FOURIER.md` §4). Even assuming the **entire prefix** through the conflict misses need not fix it. At `p=3368401` all positive offsets `k≡3 (4)` through 23 miss, including the composite `k=15` (the divisor-residue check works there too). In order, the factors of x to use in the same check are `[13,211,307], [2,29,14519], [3,3,3,31189], [2,2,2,105263], [5,11,61,251], [2,3,140351]`; `|S|`, the number of divisor residues of px modulo k, is `1,2,5,4,8,10`, respectively. At 7, `2³≡1` forces `h(2)=0 mod 4`, whereas at 23 the negative letter `140351≡5` squares to 2, forcing `h(2)=2 mod 4`. The 7-row here is not forced.

## 3B. Even arbitrary missed prefixes can contain the clash (CONDITIONAL on Dickson)

For every sufficiently large bound K there are, under Dickson, infinitely many primes `p≡1 (840)` with **every** additive offset through K missing, but with the conflict of §3 on 3 at two forced prime offsets within the prefix. This is a clash on prime triples alone, unlike §4. Adapt the fixed-prefix construction of `notes/z81/GAP_ES.md` §2.

Write `A_k=(k+1)/4` for `k≡3 (4)`. Choose two primes q in `[.9K,K]` congruent to `11 mod 12` such that `a²≢3b² mod q` for all `ab|A_q`. Indeed a violation has `max(a,b)≫√K`. Writing `A_q=abc`, if a is larger then `bc≪√K` and `q|1−3(4b²c)²`; if b is larger, `ac≪√K` and `q|(4a²c)²−3`. These nonzero integers are polynomially bounded. Thus only `O(√K log K)` primes are lost against the fixed-AP PNT. For each q choose a distinct prime `r_q>K` with `r_q²≡3 mod q`, one with each Legendre sign, by reciprocity and Dirichlet.

We want `p≡c_q mod q`, with `c_q=−d` for d a nonzero square mod q in `[K/4,K/2]` congruent to `1 mod 4`. This leaves `≫K` choices by Pólya–Vinogradov, and `p+k` never vanishes at q for the tested k, since `d+q>K`. Avoid also

    c_q^j r_q^e a/b ≡ −1 mod q,     0<|j|≤2, |e|≤2, ab|A_q.

Only `O(τ(A_q)²)=o(K)` choices are lost. For `j=0` the congruence is already impossible: all prime factors of `A_q` have positive sign by reciprocity, so e must be odd, excluded by the square test on `a,b` in either order.

At all primes ≤K other than the two q prescribe p equal to 1 to precision beyond every valuation of `4kA_k`, also imposing `1 mod 840`. At each `r_q` prescribe `p≡−q+r_q mod r_q²`. Now require primality of p and of all the affine forms

    F_k=(p+k)/(4A_k R_k),      R_q=r_q at the two q, otherwise R_k=1.

On this progression the forms have distinct roots and are integral. They are units at all progression primes by construction (`q∤4A_k` by size; at `r_q` use `|k−q|<r_q`). Elsewhere there are fewer forms than residues, all nonconstant modulo the prime. Dickson therefore applies. One can additionally impose `p≡−1` at a fresh prime `t>K`, `t≡3 (4)`, ensuring ES later with no local conflict since `k−1` is a unit there.

At any other k, `p≡F_k≡1 mod k` since neither q divides k, and all primes of `A_k` have positive Jacobi sign at k. At the two q the extra letter `F_q≡c_q/r_q mod q`; including the p digit gives exactly a sublist of the excluded congruences, now also with `j=0`. Thus every full box misses, and `r_q²/3` gives the contradictory equations as claimed.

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

**Assessment.** Here even the sum of absolute principal arguments of **any** character on all prime occurrences is `O(log p)=O(log Q)`, simply by the size of `px_i`. An `O(log² q_i)` inverse bound on such a sum would not isolate these different local lifts.

## 5. Screens and gap

| Screen | Outcome |
|---|---|
| F1 odd squares | On unit rows all letters from x have positive Jacobi sign, as does a square input treated as one block. The zero lift works. Neither the negative product in §2 nor opposite p-signs in §4 can be supplied. This is not a claim about scaling via proper factors. |
| F2 numerator 8 / C-even | The long column for 4 overdraws 2 by exactly **two**, saturating the last-row count in §1. Three extra twos at 8 break it. The triple lemma alone is numerator-blind and asserts no failure of a lift at `8/131`, `8/241`, or any C-even zero. |
| F3 composites | No lower bound at 4545 or other restricted composite zeros. The prime-input count and character arguments of §4 are not applied there. |
| F4 fourteen (★) zeros, 3361 | No restriction to (★) and no assertion of a successful prime offset at any test input. For example `3361, x=841, q=3` has `29²=x` and the single positive column `29²` already forces `29≡−1`; this need not pay a prescribed subline. |

For §2B, `h=0, g=0` solve (4) on unit rows at odd squares; §3B requires forced prime offsets, impossible there. Neither makes a numerator-8 claim.

`FRONTIER.md` §§3–4: the positive test uses the full residue at a moving modulus, not a local-global inference, universal coverage, signed-denominator reflection or a transferred cap. It has no lower-bound main term. The large supply in §4 is deliberately of **nonpayments**, not power-many solutions, and has no implication from selected rows to all rows. Neither choosing q to violate (1) in one actual budget nor a justified compatibility condition that would yield that violation is proved, including at near-squares. Ordinary ES remains open.
