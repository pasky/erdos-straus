# TURNSTILE — where projected squaring must stop

## §0

Result: On a paid shift outside explicit short-relation exceptions there is no nontrivial projected subgroup, even without requiring disjoint lifts. On X even without payment a partial permutation of disjoint positions has at most two active arrows there, and no active cycle except one already using a hit block.

Label: PROVED relative to the divisor and sieve inputs specified below. No priority claim.

Scope: Obstructions to particular methods, not to ES. The pointwise restrictions have hypotheses. The counts vary p to test universality, **not** to prove existence at a prescribed prime.

Review: none.

Triage: BARRIER-SCOPED.

STATUS delta: none.

**Exit first.** For a prime `p≡1 (8)` and positive `R≡3 (4)` take one budget

    X: N=(p+R)/4, Z=pN, R<p;   Y: N=(pR+1)/4, Z=N;   S: N=(R+1)/4, Z=pN, R<p.

A hit is `w≡−1 mod R`, `B(w)|Z`, with `B` the product of the reduced numerator and denominator of a positive rational. Indeed the remainder after a first unit fraction at `N, pN, pN` respectively is `R/Z`. For `w=u/v` use the other denominators `(u+v)Z/(uR),(u+v)Z/(vR)`. A position is such a rational block without the congruence. Disjoint positions require the product of their costs to divide Z. A slot is one prime occurrence.

In the notation of [CIRCULATE](../z135/CIRCULATE.md) §§1–3 let `P₀≤H≤G=(ℤ/R)×`, `−1∈H∖P₀`, with every class in `H∖(−P₀)` represented on the reserved slots. Draw `a→b` between remaining disjoint positions when `b/a²∈H`; activity means `b/a²∉P₀`. Only one old correction is needed: there is a reserved z of class `−a²/b` on an active arrow. In particular a cycle whose product is outside `P₀` pays: the product lies in H by multiplying around the cycle, so multiply it by its negative inverse from the reserve. For a prescribed prime it would suffice to force just one such cycle. We do not assume the supply of an initial arrow, much less closure.

## 1. Short relations and the first missing class

Use `Q=G/⟨−1⟩`, `m=4N` and the additive valuation vector `v(f)` of a positive rational f. Use the **actual** image `D⊂Q` of all `B(w)|Z`. Put

    E_j = {f : B(f)|m^j},
    L = span over ℚ of v(f) with f∈E₆, f≡±1 mod R.

Call an odd prime dividing N exactly once simple. Use the following tests, separately:

* S at a hit: `dim L=1` and N has a simple prime.
* X: `dim L≤1`, and every `t∈E₄` of class `−1` uses some simple prime.
* Y at a hit `t`: `dim L≤2`, and two simple primes have different valuations in t.

**Proposition.** On each paid face passing its test, D contains no nonidentity class together with all its successive squares. In fact for `q₀≠1` in Q,

    q₀, q₀², …, q₀^(2^j) ∈ D     ⇒     2^j ≤ 24 max_l v_l(m).          (1)

There is no nontrivial dictionary `H/⟨−1⟩`. This prohibits arbitrary successive changes of basis as well as closed projected cycles on nonidentity classes. It does not prohibit the single class `−1` upstairs.

**Proof.** Each class in D has a lift in `E₂`. In X replace p by m, in Y do nothing. In S a hit necessarily uses p since the sum of the terms of a ratio of cost dividing N is at most `N+1<R`. Thus modulo global sign replace p by a ratio of cost dividing N, using that hit. This is a deduction **from** payment, allowing a doubled N, not a way to fund a new payment.

On S the vector `v(m)` spans L and is primitive by the simple prime. On X a hit yields `t∈E₂` of class `−1`. Its valuation at a simple prime has absolute value 1 or 2. Hence `v(t)` is primitive: a square cannot be `−1 mod R` by Jacobi. On Y, `v(m),v(t)` are independent since the two specified columns have determinant of absolute value 1 or 2. They span L and generate its integral lattice: otherwise an integral vector with half-integer coefficients would make one of `m,t,mt` a square in ℚ, impossible by a simple prime for m and Jacobi for the others. In particular on all three faces any rational unit with valuation vector in L reduces to 1 in Q.

Choose lifts `w_i∈E₂`. Then `w_i²/w_{i+1}∈E₆` reduces to 1 in Q. Thus `v(w_i)` doubles modulo L. Use the displayed basis vectors of L and append `v(w_i)` as last row. Take the indicated simple column(s) and one further column giving a nonzero determinant for i=0, possible because `q₀≠1`. The determinant doubles at each step from a nonzero integer. At a simple prime the basis entries have absolute value at most 2, the last row at most 2; at the extra column multiply the bounds by `max_l v_l(m)`. In dimension three the basis bounds are both 1 before this multiplication. This gives (1). Finally the dictionary represents H modulo sign since an excluded element has its negative included. ∎

## 2. X even before payment

At an X passing its test, take **any** dictionary and an arbitrary partial permutation of disjoint positions (distinct heads, distinct targets). Then at most two arrows are active. A genuine active cycle, meaning one with some nonidentity class in `G/H`, is impossible.

**Proof.** Use tildes for the substitution `p↦m`. Each active edge gives

    t = ã²/(b̃ z̃) ∈ E₄,       t≡−1 mod R.

Indeed before substitution no slot is used more than twice, including a possible loop. If there is activity, all such t are powers of the positive rational γ whose primitive valuation vector spans L. Its class in G has even order `2h` with `γ^h≡−1`, and each exponent is an odd multiple of h. Since t is not a square, the exponent is odd. At a simple prime l used by one t, all these exponents have absolute value ≤4, hence `h=1` or `3`.

Any full squaring orbit in D has all its substituted lifts in L, since doubling modulo L with bounded vectors forces zero modulo L. In particular this holds on the projected dictionary `H/⟨−1⟩`, a subgroup of Q. A nontrivial such dictionary therefore needs `h=3`, and then `H=⟨γ⟩` of order six. Since `−1∉P₀`, `P₀` has order 1 or 3. Either way the **positive** lift `γ² mod R` itself is required. Its substituted representative must be `γ^j`, `j≡2 mod 6`; at l the absolute valuation is at most 2, so `j=2` and both the p and l slots must be reserved. But t needs magnitude 3 at l, impossible using these slots only once in z. Thus activity requires `H={±1}` and no correction z is needed.

All valuations at l of the active t's are nonzero and of the same parity. Only the positions holding p or l can contribute, once each before doubling the head. If odd, each target must hold exactly one of those two slots. If even, each head must hold one, unless a target holds both. In that last case every active arrow touches their common position. Each possibility gives at most two active arrows.

In a cycle on nonidentity classes the projected positions themselves give full orbits in D, so the substituted positions are powers of γ and `h=3`. Each such position needs p or l. Thus the cycle has length two (a squaring fixed point is trivial), with one slot in each position, both powers of exponent `±1` by the valuation at l. This makes their substituted values equal up to inversion. But no signed product of those two disjoint positions using p can become 1 as a rational under substitution: oriented with p upstairs it is at least `4N/N=4`. This proves the assertion. If the projection is trivial and an edge is active, its target was already a hit. ∎
