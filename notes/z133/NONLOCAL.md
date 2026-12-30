# NONLOCAL — a shared bad-start budget for all primitive charges

## §0

Result: At a prescribed large prime p, most levels k just below the square root admit both Legendre signs on **every** reduced progression in k in a short initial block (§1). This works simultaneously for the actual opposite-sign rows of [z102 RECORD](../z102/RECORD.md) §1 with any choice of divisor, including the last large one, and any prescribed partial cancellation (§2).

Label: PROVED relative to Weil's complete quadratic-character sum bound, PNT, the divisor bound and Mertens. Assessment for the gap to payment. No priority claim.

Scope: Averages over levels at the **same p**, not an assertion about a preselected level. Rational residues after two integral slots in Type I orientation, not a population of debt-one lifts or an ES proof. No effective onset.

Review: none

Triage: NULL (partial payment only)

STATUS delta: none

| Screen | Here |
|---|---|
| F1 odd squares | The character must be nonprincipal. Opposite signs on units fail outright for a square Jacobi denominator. No exclusion of scaled triples. |
| F2 numerator eight | The analytic estimate does not see the numerator; the arithmetic test uses `4X=p+k`. We do not force that test, for 4 or 8. No assertion at `8/131,8/241`, nor for the even ★ slice. |
| F3 composites | The proof needs the prime conductor p; no all-Type-II or restricted solution is inferred at 105, 4545 or other composites. |
| F4 restricted | Not even a Type I solution is claimed at 409, 2521 or 3361. None of ★, López or a one-field test is used as a necessary condition. |

## 1. One budget for bad starts

Let `χ=(·/p)` with p prime. Take `0<ε<1/100` fixed and p sufficiently large. Write

    p^(10ε) ≤ K ≤ p^(1/2−10ε),     H = ceil(p^(1/4+ε)/√K).

**Claim.** Except at `≪_ε K p^(−ε)` integers `K≤k≤2K`, simultaneously for **every** `0<r<k`, `(r,k)=1`, and integer `1≤J≤2H`,

    |∑_{0≤j<J} χ(r+kj)| ≤ H p^(−c),                  (1)

where `c=ε²/100`. In fact the exception bound counts bad **pairs** `(k,r)` as well. For example, on taking K at the top of the range the interval cost is only `p^(6ε)+O(1)` terms. No Legendre signs modulo k are being counted. The mechanism is the Burgess shift, charging the starts to **one** Weil moment and using Farey spacing across k instead of a separate error for each k.

For the proof put `B=ceil(p^(ε/4))`, `A=floor(H p^(−2c)/(20B))`. Take primes `a∈[A,2A]`. For a failing pair use one offending J. Shifting the whole j interval by `ab`, `1≤b≤B`, changes the sum by at most `4AB≤H p^(−2c)/5`. On averaging over b, extracting `χ(ka)`, and applying the triangle inequality, at least `≫H p^(−c)` indices j have

    |∑_{1≤b≤B} χ(z+b)| ≥ B p^(−c)/4,       z = (r+kj)/(ka) mod p.

This works for **each** a. Discard `a|r+kj`: none if `a|k`, and otherwise at most `1+2H/A=o(H p^(−c))` for that a. The retained fractions are reduced. The numerators and denominators are `O(KH)` and `O(KA)` respectively and `K² H A≪K p^(1/2+2ε)=o(p)`. Hence coincident starts in the field are identical as rational numbers. The denominator gives at most `p^o(1)` choices of a; then k,r,j are determined. By PNT each bad pair thus costs `H A p^(−c−o(1))` starts in aggregate, **even if all selectors depend on p**.

For `s=ceil(2/ε)` the sum over `z mod p` of the `2s`-th powers of the displayed b sums in absolute value is

    ≪_s p B^s + √p B^(2s).

Indeed expand and count tuples with every shift occurring evenly by pairings, using Weil on the rest. Since `B^s≥√p`, the number of large starts is `≪_s p^(1/2+2sc)`. The number of bad pairs is therefore at most

    K p^(−2ε+ε/4+(2s+3)c+o(1)) ≪_ε K p^(−ε).

This proves (1). The saving comes from the products of the reduced denominator with the amplifying prime; using only disjointness of the original intervals would lose a factor A.

## 2. Transfer to actual partial cancellations

Take p in the six Mordell classes and any good `k≡3 mod 4` in the band; `X=(p+k)/4`. Choose **afterwards** any factorization

    X = b E x,     d=bE.

We use the all-d gap of [z99 RECORDS](../z99/RECORDS.md) §1 and [z108 RECORD](../z108/RECORD.md) §1. The first denominator is X. For the second denominator `Y=dy`, put

    n = 4dxy−p(x+y) = k y−p x = b z > 0.                    (2)

Thus b is an amount cancelled from the charge n by construction, while E is available for further cancellation. Precisely, choose

    z ≡ −p x/b mod k,      y=(px+bz)/k,
    (z,x)=1,              χ(E z)=−1.                         (3)

These are integer tests: `(k,pxb)=1`. We have `4XY−p(X+Y)=dn=b²E z`, so `χ(xy)=χ(Ez)=−1`, and `p∤y` when `p∤z`. Here `x<y` since `k<p`. For **primitivity** also require `(b,x)=1`, imposed from now on: then `(x,y)=1` by (2),(3). Also `(n,xy)=1` by (2). The exact reciprocal identity is

    4/p = 1/X + 1/Y + z/(p E x y).                           (4)

Consequently the remaining numerator in lowest terms is `z/(z,E)`; payment is exactly `z|E`. At payment the three denominators are `X,Y,p E x y/z` and the solution is Type I. This is the classical endpoint test, not a new identity. No old second or third slot is retained. The parameters do not denote the quadratic-lift minimum of [z129 CHARGE](../z129/CHARGE.md) §3.

**Supply.** For every such choice with `(b,x)=1`, there are `≫H/log p` distinct z satisfying (3) in `0<z≤kH`, hence distinct Y. For r the class of (3), count `z=r+kj` on `0≤j<H`. The number coprime to x is `H φ(x)/x + O(τ(x))` by Möbius inversion. For its signed sum apply (1) on multiples of each `t|x`: dividing by t gives exactly an initial block in the class `r/t mod k` of length at most H, and extracts `χ(t)`. Thus the error in splitting by sign is `≤τ(x) H p^(−c)`. The divisor bound, Mertens and `kH<p` prove the assertion. This argument uses the full set of good progressions at one k, not independence of the choices of b,E,x. In particular with `b=1` it covers every `d|X`.

**Inverse slope.** With `x=X,d=1`, z102's envelope `W(Y₀)=max x/n` over all admissible rows with `y≤Y₀` satisfies

    W(ceil(p²/K)) ≫ p^(3/4−ε)/√K.                           (5)

Indeed here `y=pX/k+O(H)` and `n=z≤2KH`; there is a good `k≡3 mod 4` by §1. No claim that a supplied row itself is a fresh maximum. At `K=p^(1/2−10ε)` this gives slope `≫p^(1/2+4ε)` at budget `ceil(p^(3/2+10ε))`, a different budget from the `p^(1/4−δ)` bound by budget p in z108 §3 and the terminal rows in z102 §7.

**Gap (Assessment).** The exceptional set is small at this p, also for `p=m²+O(1)` in the hard classes. But (3) fixes only a class and sign of a *new* integer z; it does not prove that z occurs among the divisors of E. Even at `b=1,x=X` every supplied row necessarily misses, since `E=1` and `χ(z)=−1`. More generally each choice has at most `τ(E)=p^o(1)` compatible z against the power-size supply above under the very same counting measure. No prime is pooled between shifts, no bounded menu or signed reflection is used, and one cannot infer occurrence by averaging over k, by subgroup generation, or by the size of the supply. The unproved step would have to select the exact divisor on one of these fibres (FRONTIER §§3–4, B2/B3), or change the fibre.
