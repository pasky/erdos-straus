# TANDEM — two integral roots at one shift

## §0

Result: At **2521** the integral two-root target fails on X and Y with `Z=N` (no p-letter), even allowing `r=s=1`, prime powers and unbounded Y shifts; **295201** defeats two nonunit integral roots even on all three enlarged budgets at prime powers. For distinct integral pairs in (1) the Y shift R is at most `(1/(2√33)+o(1))p` in the hard classes; §4 gives a finite test for the long tail.

Label: CERTIFIED §1’s two prime-power guards, with the exact budgets and root restrictions stated there (two Python engines, coverage below). PROVED §§2–4 (elementary including quadratic reciprocity; the family at the end also uses Chebotarev and standard facts about splitting fields). Internal only; no priority claim.

Scope: At a prime `p≡1 (8)`. Except where specified, `R≡3 (4)` is a **prime power**, and X has no p-letter. The bounds in §§2–4 are for **integers** on X,Y only. The counterexamples concern sufficient tests, not ES or an eventual assertion. No assertion that even two distinct rational roots on the full budgets always exist.

Review: Internal hostile cross-lab [Opus](../../data/z135/xreview/REVIEW_TANDEM_OPUS.md) `e0ad291d7`, ACCEPT-WITH-FIXES on the note and [author script](../../scripts/z135_tandem.py) at `b25d5c05d`. Hand check §§1–4 including the inversion, replay of the author script, independent Python enumeration (review Appendix A), and exact substitution of all six rescues and both F4 examples. The wording and added script assertions after review were not separately audited.

* At 2521 the reviewer tested `Z=N` directly over prime-power R on X (`R<p`) and Y (complete cap `R≤530881`, from `R≤((p+3)²/4+1)/3` by §1’s inversion). The integral guard includes all prime powers; the nontrivial rational exclusion is for primes only.
* At 295201 the reviewer tested full X and S for integral roots and X without p for rational roots directly through `R<p`. On Y both engines use the hand-checked inversion for completeness; the reviewer also sieved prime powers directly through `R≤2·10⁶`, recovering all eight paid rows and cross-checking the integral exclusion. The rational Y test used the inversion list. Above `2·10⁶` there is no direct Y scan. No exhaustive certification for R with multiple prime factors, or claim of least examples.

Triage: METHOD-CX (universal supply of two integral roots; not a refutation of [VEER](../z134/VEER.md)).

STATUS delta: none.

|Screen|Check|
|---|---|
|F1 odd squares|At an odd square coprime to R, the signs of all available factors are positive (§2); keep a putative p-letter intact. No prediction for scaled square solutions.|
|F2 numerator eight|The shifts use division by four; the outputs do not force the further parity for eight, including at 131 and 241.|
|F3 composite zeros|The sign, extremal and Galois statements use prime p. No assertion for 4545.|
|F4 restricted|The `2521` obstruction is to this union, not only its known López-A miss. Neither ★ nor the single-field test is needed: e.g. at 409 take Y, `R=23,M=7,r=s=4`; at 3361 take Y, `R=11,M=13,r=s=3`.|

**Exit and gap.** At the prescribed p take positive integers

    X: N=(p+R)/4,  R<p;         Y: N=(pR+1)/4,  R unrestricted.
    N=L M r s,        r² ≡ s² ≡ −M mod R.                         (1)

Then `s≡±r`. In the opposite case `r/s`, and in the equal case `rs/M`, is a ratio congruent to `−1` with numerator times denominator dividing N. By VEER §§1,6 this pays, with no prehistory. For a general composite R the same implication holds **if** `s≡±r` globally; equal squares alone no longer imply it. The two direct checks in §1 show why the extra hypothesis needed for a proof cannot just be universal supply of (1). Even an eventual proof still needs the actual multiplications in (1), including two copies on the diagonal. §§2–4 do not supply them.

## 1. Finite guards, including the unbounded face

For positive rational `v=a/b` in lowest terms let `B(v)=ab`; the rational test is `B(M)B(r)B(s)|Z`, with the same congruences as in (1). Full budgets mean [VEER](../z134/VEER.md) §6 with incoming divisor 1: `Z=pX` (using X to denote its N), `Z=Y`, or `Z=p(R+1)/4` on S with `R<p`. A **nonunit root** here just means a positive representative different from the number 1, not a nonunit modulo R.

* `p=2521≡1 (840)`: with `Z=N` in X and Y, (1) has **no integral solution** at any prime-power R, even allowing `r=s=1`. For **prime** R, even rational `M,r,s` fail unless `r=s=1` (then any paid ratio as M works). At X, `R=23`, `N=636`, `M=53`, the root 4 is actually funded once and `4²<53`, but `16∤12=N/M`.
* `p=295201≡361 (840)`: on the **full** X,Y,S budgets there are no integral `M,r,s` with `r,s>1`, repetitions allowed. With `Z=N` on X,Y there are also no two **distinct** nonunit roots even allowing rational `M,r,s`.

The guards change with the rules. Here are positive rescues, each checkable by substitution; the examples at `R=55,143` explicitly have global equal or opposite roots, not just mixed local signs.

|p|budget|R|M|r,s|
|---:|---|---:|---:|---|
|2521|Y|27|1/11|7, 17/13|
|2521|X without p|55|161|2, 2|
|2521|full X|23|53|4, 7563|
|2521|S|47|7563|2, 2|
|295201|Y|143|139|2, 999|
|295201|full X|11|1/73|337/3, 295201|

**Completeness of the small search.** The product test at a prime power gives a payment even for rational operands, since the cost of a reduced product or quotient divides the product of the costs. So first enumerate rows admitting some `U V|Z`, `R|U+V`, without imposing any root conditions. It suffices to visit `k=3,7,…<p` and each factorization `(p+k)/4=A u t`.

* X: `R=k`; check `k|u+t`, and on the full budget also `k|pu+t`.
* Y: order the paid terms `u<v`, `Y=Auv`, `u+v=Rt`. Then `k=(4Au²+1)/R=4Aut−p` is positive and below p since `4Au²+1<4Auv−1`; `kv=pu+t`. Thus at a factorization with `k|pu+t` recover `v=(pu+t)/k` and `R=(4Au²+1)/k`. This never cuts Y off at p.
* S: the terms must involve p since otherwise their sum is at most `(R+1)/4+1<R`. Write them as `u,pv`, `R=4Auv−1`, `u+pv=Rt`. Then `k=(p+4Au²)/R=4Aut−p` is in the range because `4Au²≤(R+1)²/4<p(R−1)`. Recover `v=(u+t)/k` and R at `k|u+t`.

For each candidate prime-power row, group all actual ratios (or just divisors) by square and check every pair with the **product** budget. At 2521 the only candidate X labels before filtering are `23,31,55`; the Y labels are `15,27,35,83`. At 295201 there are 129 full-budget rows before filtering, then 21 X, 17 S and 8 Y. Replay: `uv run --offline --no-project python -B scripts/z135_tandem.py` ([source](../../scripts/z135_tandem.py)).

## 2. What a repeat costs

On any of the budgets Z, write a paid ratio in lowest terms as `U/V` and `Z=A U V`. For the orientation `r²/M=U/V` of an **integral** repeat, put `d=gcd(r²,M)`. One needs exactly

    r²=dU,  M=dV,  d²|A.                                             (2)

Thus the squarefree kernel of U (the product of primes of odd valuation) must have its **square** dividing A, and taking that kernel as d suffices. For a nonunit repeat with `U=1` one instead needs `d=r²>1`, so `r⁴|A`. Both orientations may be tried. This is different from the rational repeat rule: if `q²|U`, take `r=q, M=q²V/U`, costing just `UV` including both copies of q. Formula (2) follows by coprimality and uses cancellation before pricing the reduced payment, not before pricing the integral pair.

For the remaining results we return to (1). Write `χ(a)=(a/p)` and let ℓ be the least quadratic nonresidue. For either N and every `a|N`,

    χ(a)=(a/R)                                                       (3)

with Jacobi symbol on the right. Indeed at each odd prime `l|N` the p residue is `−R` or `−1/R`, and at 2 divisibility of N implies `R≡7 (8)`. This is also the square screen, with Jacobi on the left at a coprime odd square. On S for the same control each odd prime `l|(R+1)/4` has `(−R/l)=1`, and a factor 2 again requires `R≡7 (8)`. This only controls the signs at R of those factors, not their χ values; (3) is not asserted on S. In (1), `χ(M)=−1`, so `M≥ℓ`. For Y **equal** sign, including repeats, also `χ(L)=−1` since `4Y≡1 mod R` and `rs` is square there.

For X a distinct pair, ordered `r<s`, satisfies `s≥R/2`, so `LM r<p/R`. Hence

    R≤M+r² < p/R + (p/(ℓR))².                                      (4)

For any X payment `N=AUV`, `U+V=KR`, the two labels `q=4AKU−1, q′=4AKV−1` both have `χ=−1`: indeed `Rq=p+4AU²`, `(A/q)=1` by reciprocity and `q≡−1 mod 4A` (and similarly with V). In particular `p∤q` since `A,U<p`. This is the usual Type II modulus bound. From `qq′=4AK²p+1`, `q+q′=4AK²R−2` and `(q−ℓ)(q′−ℓ)≥0` one obtains `R≤p/ℓ+(ℓ+1)²/(4ℓ)`.

For **diagonal Y**, put `U=min(M,r²), V=max(M,r²)`, `K=(U+V)/R`, `k=(4L U²+1)/R<p`. Then

    p+k=4LKU,         R=(p+k)²/(4L K² k)+1/k.                       (5)

In particular `R≤(p+3)²/(12ℓ)+1/3` by monotonicity on `3≤k<p`. For `R>p²/B` and `B≥1`, `L K² k=(p+k)²/(4(R−1/k))<2B`, so these labels alone give a finite list: recover U from (5), `V=KR−U`, and require one side an actual square. A large bound for Y must not be interpreted as a supply of useful R.

## 3. Distinct integral Y pairs are short

At each sufficiently large p in the six Mordell classes, every **distinct** pair on Y satisfies

    R ≤ (1/(2√33) + o(1)) p.                                       (6)

This also allows a root equal to 1. We do not assert optimality. The bound is pointwise, not an estimate of the number of primes it covers.

Order `r<s` and write `s=εr+jR` with `ε=±1`, `j≥1`. Set

    K=(M+r²)/R,       W=(4LM²+ε)/R.

Both are positive integers: modulo R, `1≡4Y≡−ε4LM²`. Two useful consequences are

    R | 4L r⁴+ε,       p=4LM(jr+εK)−εW.                            (7)

In the plus case `W≡3 (4)` and `L≥ℓ≥11`. In the minus case `W≡1 (4)` and W cannot be a square: `p≡W mod 4LM` would imply `χ(M)=1` by reciprocity at the odd primes of M, using `χ(2)=1`. Also `4LM²≡1 mod W`.

If `ε=−1` and L is a square, R divides one of `2√L M±1` and one of `2√L r²±1` since it is an odd prime power. Therefore `√L M,√L r²≥(R−1)/2`, and `s≥R/2` gives `p+1/R≥2LMr≫R^{3/2}`. Otherwise

    LW ≥ 33.                                                        (8)

Indeed this was shown for plus. For minus with L nonsquare and `LW<33`, the only possible nonsquare W are `5,13`. At 13, `L=2` violates the square condition modulo W; at 5, `2≤L≤6` and that condition leave `L=6` after excluding squares, but then `p≡5 mod 8` by (7).

It suffices for (6) to consider `R>p/B` with any sufficiently large fixed B. More generally, let `B≥1` vary. Since `s≥jR/2` and `pR+1=4LMrs`, we have `LMjr≤p`.

* If `M≥R/2`, then `Ljr≤2B`, and `R≤4Lr⁴+1≪B⁴` by (7). This is impossible for fixed B at large p.
* If `M<R/2`, then `r²≥K R/2` and `4LM²≥WR/2`, so `p≥LMjr≥jR√(LWK)/4`. Hence `j²LWK≤16B²`.

For fixed B in the latter case the labels are bounded, `M=O_B(√R)`, `r²=K R+O_B(√R)`, and `s=jR+O_B(√R)`. Substitution gives `p/R=2j√(LWK)+O_B(R^{−1/2})`. Together with (8) this proves (6).

## 4. A fixed-prime test for the long distinct tail

For `B≥1`, all distinct integral Y pairs at `R>p/B` can be tested using the two lists from §3, without any further shift hypothesis:

1. `Ljr≤2B`: try **divisors** R of `4Lr⁴+ε`, compute s, then M by (1).
2. `j²LWK≤16B²`: test for positive integral roots M of

       W(p+εW−ε4LMK)²=(4LMj)² [K(4LM²+ε)−W M].                     (9)

   This quartic comes from (7). Recover R from W, r by (7), then s. In both lists recheck all conditions in (1), including primality or prime power, sign and range; squaring in (9) is not sufficient. There are `O(B² log²(2B))` label tuples in the second list by summing the elementary triple-product bound over j. This counts polynomials, not bit operations.

For **each fixed** `B≥1`, infinitely many soluble `p≡1 mod 840` have neither a distinct Y pair at `R>p/B` nor a diagonal Y pair at `R>p²/B`. This is a local obstruction to the long search, not a construction at a prescribed prime. List 1 disappears at large p. For list 2 evaluate each polynomial (9) with `p=0`, obtaining a nonzero polynomial with constant `W³` on taking left minus right. Modulo the true p it has a root M with `χ(M)=−1`. Thus it suffices to split p completely in the common splitting field of all these polynomials **with the variable replaced by its square**: outside finitely many bad primes, every root then has both square roots in the prime field. This contradicts (3). The field is fixed before p. Include a cyclotomic field enforcing `p≡1` through moduli `≤⌈2B⌉` and modulo 840; then `ℓ>2B` also excludes (5) for `R>p²/B`.

To ensure solubility independently, choose a prime `f≡3 mod 4` unramified in the resulting Galois field. The intersection of the resulting field with `ℚ(ζ_f)` is trivial by total ramification at f. By Chebotarev infinitely many primes split as requested and satisfy `p≡−1 mod f`; at each, `p=4·1·b·C−1−b` with `b=(p+1)/f`, `C=(f+1)/4`, a ★ payment. This last construction gives no obstruction at all to using much shorter shifts. In particular neither the polynomial test nor a long-label estimate fills the short-shift gap of (1).
