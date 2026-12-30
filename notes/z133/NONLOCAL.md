# NONLOCAL — a shared bad-start budget for all primitive charges

## §0

Result: At a prescribed sufficiently large prime p, for fixed `0<ε<1/100` and `p^(10ε)≤K≤p^(1/2−10ε)`, except at `O_ε(K p^(−ε))` levels `K≤k≤2K`, every reduced class mod k has both Legendre signs mod p in its first `H=ceil(p^(1/4+ε)/√K)` positive terms (§1). At these good `k≡3 mod 4` and p in the six Mordell classes, this supplies primitive opposite-sign rows of [z102 RECORD](../z102/RECORD.md) §1 simultaneously for every `X=(p+k)/4=b E x` with `(b,x)=1`, **not** payment (§2).

Extension: Above the square root §3 treats only the actual starts and the range (6). In that range, payment occurs at most at `K p^(−ε+o(1))` levels by an elementary divisor bound (§4). The analytic estimate (9) excludes even **unpaid** charges `0<n≤d` at all but `O_ε(K p^(−δ))` levels in its bands when `d≤k p^(−ε)`. Here d is a *common divisor of the two p-free slots*, not the direct lift's coefficient or credit.

Label: §§1–2 including (5) PROVED relative to the Burgess moment lemma (derived from Weil), elementary rational reconstruction, PNT, the divisor bound and Mertens; one-k comparison relative also to Burgess's interval bound. §3 PROVED relative to the same moment, Cauchy, the divisor bound and Mertens. §4 payment count PROVED by the divisor bound; (9) PROVED relative to Erdős–Turán and van der Corput differencing and second-derivative test. Assessment for the heuristic and gap to payment; illustrative finite controls only. No priority claim.

Scope: Averages over levels at the **same p**, not an assertion about a preselected level. Rational residues after two integral slots in Type I orientation, not a population of debt-one lifts or an ES proof. No effective onset.

Review: Cross-lab hostile Opus, both ACCEPT-WITH-FIXES. [A](../../data/z133/xreview/REVIEW_NONLOCAL_OPUS.md) `76c7e54ca` on `e8a64ac87`: §§1–2 line by line including (5), gap and screens; independent illustration at `p=1000000009`, 3794 class pairs and 11078 admissible rows. [B](../../data/z133/xreview/REVIEW_NONLOCAL_OPUSB.md) `e84f2e847` on `ecd953303`: extension diff, §§3–4 line by line, full replay of the three small controls and their collisions, one heuristic check of (9); §§1–2 only at edits. A F1–4 and B F-N1–5 addressed below. No separate audit of these edits, upstream proofs, priority, optimal W comparisons or effective constants.

Triage: NULL (partial payment only)

STATUS delta: none

| Screen | Here |
|---|---|
| F1 odd squares | The character must be nonprincipal. Opposite signs on units fail outright for a square Jacobi denominator. No exclusion of scaled triples. |
| F2 numerator eight | The analytic estimate does not see the numerator; the arithmetic test uses `4X=p+k`. We do not force that test, for 4 or 8. No assertion at `8/131,8/241`, nor for the even ★ slice. |
| F3 composites | The proof needs the prime conductor p; no all-Type-II or restricted solution is inferred at 105, 4545 or other composites. |
| F4 restricted | The illustrative checks found Type I solutions at 409, 2521 and 3361, not universal ★, López or one-field hits. No asymptotic assertion is applied at these primes; 409 lies outside the six Mordell classes. |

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

Indeed here `y=pX/k+O(H)` and `n=z≤2KH`; there is a good `k≡3 mod 4` by §1. Using Burgess at one fixed k instead, a block of `ceil(p^(1/4+ε))` terms gives the baseline `≫p^(3/4−ε)/K` by the same argument (in the Möbius sum apply Burgess above length `p^(1/4+ε/2)` and bound shorter blocks trivially). Thus (5) gains `√K` over this calculation with `d=1`. W ranges over **all** d; (5) is only a lower bound, with no comparison against other strategies using `d>1`. No claim that a supplied row itself is a fresh maximum. At `K=p^(1/2−10ε)` this gives slope `≫p^(1/2+4ε)` at budget `ceil(p^(3/2+10ε))`, a different budget from the `p^(1/4−δ)` bound by budget p in z108 §3 and the terminal rows in z102 §7.

## 3. Crossing the square root by keeping the actual starts

Take `p^(1/2+10ε)≤K≤p^(1−10ε)`, same fixed p and ε as in §2, and now `H=ceil(p^ε)`. Outside `O_ε(K p^(−ε))` levels `K≤k≤2K, k≡3 mod 4`, the supply in §2 holds simultaneously for

    b≤p^ε,   d≤p^(−8ε) min(K/√p, p^(3/4)/√K),   X=d x=b E x,   (b,x)=1.    (6)

In particular `W(ceil(p²/K))≫p^(1−ε)/K` as in (5), using `d=1`. This gives a lower bound of order `Y p^(−1−ε)` at `Y=ceil(p²/K)`. The expression `p^(1−ε)/K` exceeds the `p^(1/4)` benchmark exactly for `K<p^(3/4−ε)` in this band. For larger K it does not improve the limiting exponent from z108 §3 at budget p, since W is nondecreasing. It says nothing about which rows are fresh. Unlike §1, (6) does **not** address all unit classes modulo k, just those supplied by the actual divisor choices. We do not interpolate either claim across the band between them.

Prove (1) for the classes `r≡−p x/b` in (6), temporarily allowing `d≤p^(−7ε) min(K/√p, p^(3/4)/√K)` and dropping `(b,x)=1`. Write `r` for the representative in `(0,k)` and

    y₀=(px+b r)/k,      0<y₀−p x/k<b,       r/k≡y₀/b mod p.

Consider one b and one dyad `D≤d<2D`. The **total** number of ordered pairs giving the same start `r/k mod p`, over all `k,d` here, is

    ≪ p^o(1) b (K D + D² K³/p²) ≪ p^o(1) b K² p^(−1/2−7ε).            (7)

Indeed write `y₀−y₀′=mp` for equal starts, so

    |m|≪p/(DK),     j=xk′−x′k−m k k′,      |j|≪b K²/p.

For the m bound use `x≪p/D` and `b/p≪p/(DK)` by the size ranges. For `m≠0` fix m,j,d,d′. With `A=d′−d−4mdd′≠0`,

    (A k+p d′)(A k′−p d) = d d′(4A j−p²).

The right side is nonzero (`4Aj≠p²` since p is odd) and of polynomial height, so these parameters cost divisor-many choices. The number of parameter sets is `≪D²(p/(DK))(bK²/p)=bDK` since `K²>p` and only nonzero m are counted. The **zero** value of m could cost too much in this argument. Instead fix just j and `a=d′−d`, and use

    (4a x+p)(4a x′−p)=4a j−p².

Again `4aj≠p²` by parity. When `a≠0` this gives `p^o(1)` choices for x,x′, **not necessarily for d**. In fact j now holds for every possible common translation of d,d′. For fixed x one has `O(1+K/x)=O(1+KD/p)` choices of d since `k=4dx−p`. Thus this case costs `≪p^o(1) b D (K²/p)(1+KD/p)`. For `a=0`, `j=p(x′−x)` forces `x=x′` since `b K²/p=o(p)`; there are `≪K p^o(1)` diagonal pairs. This proves (7).

For `s=ceil(2/ε)` and `c=ε²/100`, the complete moment calculation of §1 at each length `1≤J≤2H` bounds the number of field starts failing (1) by `≪p^(1/2+2sc)` since `H^s≥p²` (already `H^s≥√p` suffices). Summing the lengths and using Cauchy with (7), the count of failing pairs `(k,d)` at fixed b and dyad is

    ≪ p^o(1) (p^(1/2+2sc+ε) b K² p^(−1/2−7ε))^(1/2).                (8)

Since `∑_{b≤p^ε} b^(1/2)≪p^(3ε/2)`, summing over b and the logarithmically many dyads costs `≪K p^(−3ε/2+sc+o(1))≪_ε K p^(−ε)` in total, using `2sc<ε/10`. In the primitive sieve of §2 the term `t|x` uses `x/t` in place of x and `dt` in place of d. For `t≤p^ε` the temporary extension covers it, and each larger t costs `O(1)` trivially since `H=ceil(p^ε)`. This proves the claimed supply.

## 4. A simultaneous shortage before divisibility

**Payment alone (elementary, pointed out by review B).** Keep p fixed. For a Type I completion at `X=(p+k)/4`, `0<k<p`, let Y be the other p-free denominator. Taking `d=gcd(X,Y)` gives `X=dx,Y=dy` with coprime x,y, p-units, and `n=ky−px` positive, prime to `p x y` and dividing `p d x y` by the integral third slot. Thus `d=ne` for a positive integer e. Now

    p²+4dn=k(4dy−p),      k | p²+4n²e.

At **every** `1≤K≤p` the number of such levels `K≤k≤2K` with `d≤k p^(−ε)` is at most `∑_{ne≤2K p^(−ε)} τ(p²+4n²e) ≪ K p^(−ε+o(1))`. Even without `n|d`, the first identity bounds the number at any given d with `0<n≤d` by `d p^o(1)`. This already saves a power on summing through `d≤K^(1/2−η)` for fixed `η>0` and polynomial K in the bands below.

**Size refinement.** It is the near-misses `n∤d`, particularly from the square-root scale of K up, that motivate the reciprocal-arc method of [z132 SEAM](../z132/SEAM.md) §3, with no markers and a variable order of differencing. For every band `p^(10ε)≤K≤p^(1−10ε)`, there is `δ=δ(ε)>0` such that outside `O_ε(K p^(−δ))` levels `K≤k≤2K`, `k≡3 mod 4`, one has simultaneously

    d | X,   d ≤ k p^(−ε),    x=X/d      ⇒      no integer y has 0<k y−p x≤d.      (9)

Assessment: treating the fractional parts below as uniform suggests a count on the scale `K p^(−ε)` (sum the widths `d/k` over admissible pairs); this is not proved for the distinct exceptional levels. The δ from repeated differencing can be much smaller than ε.

To prove (9), fix `d≤2K p^(−ε)` and let k vary in `−p mod 4d`. Put `N=K/d≫p^ε`. The fractional part of

    f(k)=p x/k=p²/(4d k)+p/(4d)

would have to lie within `d/K` of an integer. In progression units, at frequency `1≤h≤p^ε`, put `F=h p²/(4d K)` and `r=ceil(log F/log N+1/2)`. We have `2≤r≪1/ε` since `F/N=p² h/(4K²)` and `F≤p^(2+ε)`. The r-th derivative of `h f` has constant sign and magnitude comparable, with constants depending on ε, to `F N^(−r)`, between `N^(−3/2)` and `N^(−1/2)`. After `r−2` successive differences with shifts in `[1,N^(1/(8r))]` its second derivative is between a constant times `N^(−3/2)` and a constant times `N^(−3/8)`, by integrating the r-th derivative. The second-derivative test on the remaining interval gives `≪_ε N^(1−3/16)` for the differenced sum. Van der Corput differencing back (normalized squared bound at each step costs `O_ε(N^(−1/(8r)))` plus a constant times the maximum next normalized bound) yields `O_ε(N^(1−δ₀))` at every tested frequency, for some `δ₀(ε)>0`. By Erdős–Turán the count is `≪_ε N(p^(−ε)+N^(−δ₀) log p)`. Sum over d using `∑ N≪K log p` and reduce δ. This counts all candidate pairs, without assuming that one d is typical of those dividing X. ∎

**Small controls (illustrative, not an asymptotic test).** See [review B, §4 and appendix `r.py`](../../data/z133/xreview/REVIEW_NONLOCAL_OPUSB.md) for the exact independent replay script. At `p=409,2521,3361` (409 outside the six Mordell classes), loop over `3≤k<p`, `k≡3 mod 4`, `d|X`, `b|d`, set `x=X/d`, `E=d/b`, and take the first five z in (3)'s progression, discarding `z≥p`. With `(b,x)=(x,z)=1` and `χ(Ez)=−1`, the numbers of parameter rows satisfying `z|E` were 12, 14, 20 respectively, giving 9, 6, 13 distinct paid `(X,Y)` pairs in B's replay (b can duplicate a payment). These are Type I solutions. I checked (4) and its numerator by rational subtraction on all retained rows. Grouping by b and the field start `r/k` **before** the coprimality/sign cuts gives both `m=0` and `m≠0` between distinct entries at each prime; both determinant factorizations in §3 checked by substitution where applicable. These checks do not estimate the number of good k.

**Gap (Assessment).** The whole d-range of §3 lies inside the elementary exclusion range of §4, including near squares: all but at most `K p^(−ε+o(1))` of the levels have **no** payment there. Even the size test fails outside the possibly larger exceptional set of (9). In §2 one can choose d much larger, but (3) fixes only a class and sign of a *new* integer z; it does not show that z occurs among the divisors of E. Even at `b=1,x=X` every supplied row necessarily misses, since `E=1` and `χ(z)=−1`. More generally each choice has at most `τ(E)=p^o(1)` compatible z against the power-size supply above under the same counting measure. No prime is pooled between shifts, no bounded menu or signed reflection is used, and this note gives no way to infer occurrence by averaging over k, by subgroup generation, or by the size of the supply. The unproved step would have to select the exact divisor on one of these fibres (FRONTIER §§3–4, B2/B3), or change the fibre.
