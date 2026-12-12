Result: A two-step return through an even carrier can reduce arbitrarily high starting packet caps to two on prime progressions; the p-adic obstruction extends through degree four for inverse-letter carriers. The §11 endpoint cannot reach cap one, and §12 excludes infinite chains with finitely many traces. Label: PROVED (elementary; §§3,10,12 rel. Siegel, §§5,11 per-seed supply rel. Pell, §8 rel. fixed-AP PNT and Brun–Titchmarsh); §5 unbounded-L clause CONDITIONAL on Schinzel H via z86 C.
Scope: Fixed input for each transfer; §8 supply varies p. Packet caps, not lower bounds on e*, no all-prime bounded-cap or ES theorem.
Review: cross-model (`data/z87/xreview/REVIEW_SWITCH_OPUS.md` at 35d3f2e00 for R1 §§1–6, `data/z87/xreview/REVIEW_SWITCH_R2_OPUS.md` at a9ee65f43 for R2a §§1–9, required fixes incorporated); `data/z87/xreview/REVIEW_SWITCH_R2B_OPUS.md` at 339d5e719 for §§10–12 and R2a fixes.
Triage: BARRIER-SCOPED
STATUS delta: none

# SWITCH — polynomial returns and ramification

## 1. Screen and target

Keep p a fixed prime in the six Mordell classes. At the coprime window `4K=p+m`, `p∤K`, z86 `PAYMENT` C uses `s|K`, `(s,K/s)=1`, `m|s⁵+1` and `y=pK(s⁵+1)/m`, `z=y/s⁵`. It pays exactly `s²` in the root. A single term of bounded multiplicities, at *all* primes dividing s, would suffice for bounded cap. The existing switch, even with its ordinary Schinzel H input, does not prove that. The obstruction in `PAYMENT` A permits arbitrarily late windows, as needed here. `CAP_TWO` §§5–6, `CAP_GROWING` §4 and `MARKOFF_ES` §§5–7 preclude assuming principality from genus, taking a fixed-field unit to act in another order, or deducing power-freeness by finite congruences. `notes/z84/CAP_TO_ZERO.md` §3 excludes fixed-p rational returns at integer arguments when the whole root divides both coordinates. In C the carrier only divides them once per copy, not twice; that proof does not apply. We first target an algebraic return with arbitrarily varying seed and discriminant that would put s in a polynomial family (so power-free values could actually be addressed).

## 2. A local degree law

**Lemma.** Let `A,B` be nonconstant polynomials over ℚ, `U=AB−1`, and suppose every geometric zero of U has `A=B=−1`. At every finite prime, for any rational argument t,

    log⁺|A(t)| / deg A = log⁺|B(t)| / deg B = log⁺|U(t)| / deg U.

Here `log⁺=max(0,log)` with value zero at zero. In particular any negative valuation of U splits into two strictly negative valuations. This is a statement on actual specializations, not an independence heuristic on the primes.

*Proof.* Work over an algebraic closure of the local field. For a closed disk of radius ρ use the polynomial Gauss norm `||P||=|lc(P)| ∏_α max(ρ,|c−α|)` over roots with multiplicities and center c (equivalently the largest coefficient norm after scaling the disk to radius 1). The set `|U|≤1` is a finite disjoint union of disks: grow the disk about each root until its norm first reaches 1. They agree if they meet, and any point with `|U|≤1` lies in one, by taking a nearest root and the disk through it. On each, `||AB||≤1`, while both norms are at least 1 by evaluation at the root. Thus both norms are 1. All zeros of A and B are in the union, since there `U=−1` at such zeros.

Now grow the disks, merging at first contact, until one disk remains. On the resulting finite tree, along any segment parametrized by log radius, `log||P||` for `P=A,B,U` has slope the number of roots inside, by the product formula for the norm. At each merger the outgoing slope is the sum of incoming slopes. Consequently `log||A||/deg A − log||U||/deg U` is piecewise linear, zero on all initial disks, with balanced slopes at mergers and zero outgoing slope at the top. It vanishes identically: a strictly positive maximum or negative minimum would propagate to a leaf. Likewise for B. For an outside point, grow to the first disk containing it. Its distances to all roots in that disk equal the radius (otherwise a smaller grown disk would already contain it); distances to the other roots are unchanged. Thus all three point norms agree with their respective disk norms. ∎

**Corollary (all-polynomial one-sided obstruction).** Suppose rational functions `x,y` take positive integral values at infinitely many distinct integers, with `p∤x`, `4/p=1/x+1/y+1/z`, `z>0` and `y/x` an integer. Assume the reduced denominator of z has radical dividing y and bounded valuations. Then x and y are constant.

Indeed, rational functions integral at infinitely many integers are polynomials (divide, use the fixed rational grid for polynomial values and the decaying remainder). Put `A=4x/p−1`, `B=y/x`, `U=AB−1=y/z`. If U is nonconstant, every irreducible factor of U divides x. Otherwise its values after clearing denominators have prime support in a fixed finite set: any prime outside the fixed coefficient denominators dividing U but not x cannot divide y either, by `AB=1+U`; it then divides the denominator of z, contrary to linkage. Use the bounded gcd with x by Bézout. At each of the finitely many remaining primes, along samples where the factor has arbitrarily high valuation, `v(x)` stays bounded above by the same Bézout argument. Then `AB=1+U` gives `v(B)=−v(A)`; to bound this when A is close to zero one must also exclude common roots of the factor with A, which follows from `U=AB−1`. Hence `v(y)` is bounded above, contradicting the denominator bound for `z=y/U`. A nonconstant integer polynomial cannot stay bounded on the samples. Thus every zero of U has `A=B=−1`; neither A nor B can be constant since both are positive at samples. But `v_p(A)=−1` and `v_p(B)≥0`, contradicting the lemma. Constant U forces both constant. ∎

This applies directly to C, and also to `m|s⁵+p`, `y=K(s⁵+p)/m`, `z=py/s⁵`, the negative p-letter variant. In fact for those two polynomial carrier returns no valuation bound is needed: the zeros of `U=s⁵` or `s⁵/p` already vanish on x since `s|x` at all samples and `x/s` is polynomial. The argument with U also applies to every positive exponent in place of five. Returning to five, solving the parabolic limit of the trace equation gives `s=(4t²+11)/8`, `k=s+t+1/2` and `W=sk−1` with `W(t)W(−t)=Φ₁₀(s)` (where `Φ₁₀(s)=s⁴−s³+s²−s+1`). This is a true polynomial factorization with W negative at s zeros, but `s` is never integral at rational t since `8s−11` cannot be a square mod 8. The lemma is not confined to that parity obstruction.

**Mixed payments.** Drop the requirement `x|y` but retain `p∤x` and the bounded linkage of the corollary. A nonconstant family now forces `p∤y` and `deg x=deg y`. In fact take A as before but put `B=4y/p−1`, `U=AB−1=4xy/(p z)`. Every factor of U must divide x: otherwise at primes outside a fixed set where the factor vanishes, x is a unit by Bézout, hence y is a unit too by `p²U=16xy−4p(x+y)`, violating linkage. At each remaining prime high valuation of that factor keeps `v(x)` bounded, and Bézout with `4x−p` also bounds its valuation since A and U have no common root. Thus the same identity keeps `v(y)` bounded as well; this contradicts the cap on `z=4xy/(p U)`. Similarly for y. Apply the lemma to conclude that B has negative p-valuation, necessarily −1 like A, and the degrees agree. This still leaves the equal-degree mixed branch and the `p|x,y` branch.

## 3. Two poles: rigidity of the principal conic

**Proposition.** Suppose a geometrically irreducible curve over ℚ supports infinitely many coprime-window packets with `s` nonconstant, `s,K,K/s,y/K` positive integers, `p∤K`, `U=y/z=C s⁵` for a fixed positive rational C. Assume the function s has degree ≤2 on the curve. Then C must be a rational fifth power. For `C=1`, up to interchanging `A=m/p` and `B=y/K`, the curve generated by these coordinates is birational to a z86 trace conic with a constant rational trace coefficient. This does not presuppose a fixed seed, a conic equation or an integral recurrence. In particular switching to the negative p-letter cannot produce such a family (nor can the positive p-letter).

*Proof (rel. Siegel on integral points).* Use the curve generated by the four displayed integral coordinates, passing to its normalization. The degree of s cannot increase. By Siegel the smooth completion has genus zero and their union of poles has at most two geometric points (normalization preserves S-integrality after enlarging S by finitely many primes, by monic equations). If there is one pole, it is rational and all four functions are polynomials in a rational parameter. At every zero of s we have `A=−1` since `K/s` is regular there, hence also `B=−1`. Section 2 applies directly (`v_p(A)=−1`, B integral); no integrality of the parameter is needed. Two distinct rational poles are impossible: put them at 0 and ∞. By the same integrality argument t and `1/t` are integral away from fixed primes. At each fixed prime, t can neither tend to zero nor infinity since one integral coordinate has a pole at each end. Thus there are only finitely many t. So the poles are conjugate, both simple for s. Both A,B have poles at both ends since each is nonconstant (the values −1 at s zeros preclude constants), and their respective pole orders a,b satisfy `a+b=5`.

Take the norm down to `ℚ(s)`. `N(A)N(B)=(1+C s⁵)²` with the two factors polynomials of degrees `2a,2b` and constant terms 1 (also for ramification over zero). If C is not a fifth power the binomial is irreducible: the norm of any root of degree `<5` would make the valuations of C divisible by five. Hence both positive even degrees must be multiples of five, impossible. When `C=1`, `1+s⁵=(s+1)Φ₁₀(s)`; the degree-two norm possibility would force the corresponding function `−1+αs` (divide its increment by s; the quotient has no poles), with `(−1+αs)²=(s+1)²`, impossible by positivity. Thus the orders are 2,3. Write W for the order-two coordinate. Necessarily `N(W)=Φ₁₀(s)`.

Set `k=(1+W)/s`. It is regular at s zeros by `K/s` and `AB=1+s⁵`, and has simple poles at both ends. With `T=s+k`, the function `(T²−T−1)/W` has no poles: at zeros of W reduce `s²(T²−T−1)` modulo W to `Φ₁₀(s)`, a multiple of W, and at infinity compare pole orders. It is therefore a rational constant L. Now `W` cannot be rational in s since its norm is not a square. Thus s,k generate the curve and

    (s+k)²−s−k−1=L(sk−1).

On an unbounded subsequence `k/s→ρ>0` (simple poles, positive samples), so `L=2+ρ+1/ρ`. Equality `L=4` would make `(s−k)²=s+k−3`, impossible by pole order (`ρ=1` at both conjugate poles). The slopes at infinity are conjugate irrational: for L>4 they are distinct roots of `ρ²−(L−2)ρ+1=0`, so rational slopes would give rational points at infinity. ∎

**Local signs and comparison.** For the original C packet take odd s, `m≡3 mod 4`, `f=(s⁵+1)/m`. Then `(s/p)=−1` by the exact reciprocity test of z86 §7.1, so `p∤Φ₁₀(s)`. Consider *both* orientations `W=p f` and `W=m/p` at this same point with `k=(1+W)/s`. In the first `k≡1/s mod p`, so `T²−T−1` is a p-unit. In the second k has valuation −1. Hence `v_p(L)=−1` in both cases: `L(L−4)` splits at p. At 2, for `W=p f` we have `v₂(L)=−v₂(s+1)` since T is even; `L(L−4)` is a square in ℚ₂. For `W=m/p`, k vanishes mod 4, L is odd, and `L(L−4)≡5 mod 8`, **inert**. This gives another genuine direction at positive points of C.

## 4. Finite return attempt: even the whole Vieta group cannot change s

**Proposition.** Start with *any* admissible positive quintic packet as at the beginning of §1, odd s. Use either W of §3. Apply any word in the two conic root exchanges and interchange of s,k. On the resulting pair allow either interpretation of its product minus 1 as `p f` or `m/p`. Require also an **odd output carrier**, with exact root its square as in `PAYMENT` §1 (`(r,2p)=1`). The only possible such admissible output `(s,m)` is the original one. This remains true if changing trace orientation after each admissible odd return. No conclusion for words that change the conic at a non-allowed packet (e.g. even root; see §8) or multiply by arbitrary units of the Pell order.

*Proof.* The entire group gives consecutive pairs, in either order, in

    u₀=s,  u₁=k,  uᵢ₊₁=(L−2)uᵢ+1−uᵢ₋₁.

At any first coordinate t the two neighbor products minus 1 multiply to `Φ₁₀(t)`, by the quadratic in the other coordinate. Every admissible first coordinate must be a p-unit. Since `v_p(L)=−1`, once two consecutive p-units occur, valuations on both exterior rays start at −1 and decrease by exactly one each step (unique least valuation). Thus only the two central p-units can be first coordinates.

* At `W=p f` the central pair is s,k. Reversing it preserves W but cannot use the same f: `k+1=(s+1)(m+pΦ₁₀(s))/(ms)` has 2-valuation at least `v₂(s+1)+2` since `Φ₁₀(s)≡1 mod 4`. Hence `(k⁵+1)/f` is even. For either central t, going to the *outer* neighbor gives `W'=Φ₁₀(t)/(p f)`; only the interpretation `m'=p W'` has the right p-valuation, but this is nonintegral at 2 since t is odd and f even.
* At `W=m/p` the other neighbor of s gives `W'=p Φ₁₀(s)/m`, of valuation +1 at p. So this neighbor `(1+W')/s` is a p-unit and even at 2. It cannot itself be a first coordinate. As second coordinate it would require `f'=Φ₁₀(s)/m`, a 2-unit instead of an even integer. ∎

**Even returns are real (Opus R1 correction).** At `p=2689,s=17,m=7171`, `Φ₁₀(s)/m=11`; `u₋₁=1740`, taking the outer neighbor yields `m''=832826978351`. It has exact denominator `1740⁴=2⁸3⁴5⁴29⁴`, so is not an allowed cap. This counterexample to dropping oddness was found by the reviewer, who separately saw 167 even returns on 2093 seeds. I replay the example in §8, not that search. The same reviewer independently checked the dual seed at 2689 with `L=280481/2689` (a hard class).

Thus the issue for odd-to-odd returns without an intervening change of carrier parity is not failing to find a sufficiently long word in these elementary transformations. For a fixed admissible conic its Vieta step has eigenvalue with a p-adic pole; it is **not** the integral norm-one unit used to switch cones in `PAYMENT`.

## 5. What can still be varied

**Dual supply.** Given any original packet with `W=m/p` and `L>4`, this *other* trace conic contains infinitely many admissible positive quintic packets. Thus, conditional on the fixed-polynomial Schinzel H input and other hypotheses of z86 C, there are unboundedly many distinct rational trace coefficients in the **2-inert** direction at every hard p. This is not a power-free supply theorem.

Indeed, the 2-adic test gives nonsquare positive discriminant. Center at `s=k=−1/(L−4)` and write `S=s+1/(L−4)`, `J=k+1/(L−4)`. Then `S²−(L−2)SJ+J²=−(L−1)−1/(L−4)<0`. This is the norm of `S−ρJ` in the real quadratic field of §3. Multiplication by powers of a totally positive norm-one unit yields infinitely many points in the same cone with both coordinates tending to infinity (two eigenlines of positive slope). It can preserve any fixed congruences on `s,pk` including integrality: the lattice with steps `1,1/p` in the two coordinates is commensurable with the ring of integers. In a common scaled ring lattice containing that lattice and the centered seed, take the unit equal to 1 modulo a sufficiently large integer so the displacement belongs to the desired sublattice. Such a power exists by finiteness of the quotient unit group.

Use `m=p(sk−1)`, `f=(s+1)(s k'−1)/p`, `k'=(L−2)s+1−k`; their product is `s⁵+1`. The fixed rational polynomial denominators in `s,pk` allow preserving integrality and congruences of m and f, `4|pk`, oddness of s and `p∤sm`. Thus `K=s(pk)/4` works provided `(s,pk/4)=1`. Any common odd prime outside the denominators and p must divide the numerator of `L−1` by the trace equation; preserve the seed modulo those finitely many primes too. This proves admissibility, including **exact** root `s²`. To obtain unbounded L take the sequence on one fixed conic of z86 C with `m≍s³`; in the dual orientation `k≍s²` and `L≍s`. Only the *initial* supply invokes H. Distinct L need not be distinct quadratic fields.

**Remaining gap.** Even on this branching collection, congruences preserving the packet do not control all valuations of s. In particular switching to the inert direction ensures a nonsquare discriminant, not a prime or power-free carrier. The proof does not use H on recurrence values. A possible next test is a return through a *nonadmissible* intermediate with a changed signed ratio, for example replacing a common high-power part by a paid negative block; it must meet the equal-degree constraint of §2 if it is polynomial and on the coprime face. Another apparent opening is the inverse p-letter with carrier pole order two at each end: now the norm degrees could both be 10 and §3 no longer forces a trace conic. Section 7 tests this beyond the norm calculation.

## 6. Exact checks

**CERTIFIED finite controls (one engine only).** From repository root run `ulimit -v 1000000; timeout 60 uv run --offline --no-project python -B scripts/z87_switch.py`. For `3≤s≤401` odd it uses divisors of `s+1,Φ₁₀(s)` and takes the first coprime hit per input. On the prime lists it verifies the fractions, reduced denominator, signs, both local trace tests and 22 consecutive coordinates per orientation by integer and rational arithmetic, checking both interpretations at the **positive odd integral** candidates among the two possible first coordinates (even ones skipped). It does not evaluate the huge original C Pell terms. As a separate small-input check of the dual construction (outside the hard classes), `p=17, s=39, m=41011` has `L=71/17` on the `W=m/p` conic. On the centered `(S,J)` use the determinant-one matrix with rows `(-56,85),(-85,129)` six times. The exact return has `pk=173128861277612` and `s=6711133775079=3·103·12071·1799261` (trial division), so this **single** new carrier pays cap two, with no residual valuation condition. The seed already paid cap two.

|Screen|Actual test|
|---|---|
|F1 odd squares|No hits at the 29 odd squares from 9 to 3481. The reciprocity step would require `(s/n)=−1` for the coprime odd-square analogue.|
|F2 numerator eight|Sorted residual divisor search finds no integral triples at `8/n`, `n=11,17,131,241`. At 4 the carrier screen hits all twelve `r8_zeros_1e10` primes and `6955940568721`. The 4-side uses `4s|p+m`, not `8s|p+m`; the one-sided obstruction itself is not a positivity argument.|
|F3 composites|281/285 hits on `composite_zeros_le8e6`; no assertion that prime valuation or Pell supply arguments transfer.|
|F4 primes|Hits 14/14 `star_prime_zeros`, 38/38 `gstar_zeros`, also `1009,2521,3361,21841,76441,3153419441929,6955940568721`; e.g. `(s,m)=(13,2411)` at 3361. No assertion on the restricted lines. At `577, s=29, m=2051115` the dual supply applies unconditionally with `L=11119/1731`.|

**Checklist.** B1–B2: s and the discriminant need not be bounded, but `m|s⁵+1` in the class `−p mod 4s` is still tied to that actual carrier. B3–B4: neither counting integral winners nor a pigeonhole argument; the potentially infinite supply is on the relaxed surface. B5–B6: reciprocity above, no averaging in p. No pooling, sign reflection, local-to-global inference, transfer to cap zero, near-square exemption, logical or Brauer input. The first coordinate is always p-coprime in the targeted packet. No cap bound at arbitrary p is obtained.

## 7. Round two: the inverse p-letter on a two-pole curve

For the negative p-letter let `m=4K−p`, `p∤K`, `s|K`, `m f=s⁵+p`, `y=K f`, `z=py/s⁵`. Only an odd s with `(s,K/s)=1` is of interest for the original cost `s²`. Then `k=(1+f)/s` is an integer and, putting `H=4K/s`,

    D=H k−s³=(H+p k)/s,       p k²+s³+D=D k s.

On an algebraic curve with s of pole order two and `m,f` both of order five this gives D of order one, so a natural quadratic base change of an elliptic fibration. But the following obstruction uses *all* degree-four s maps, even if D is not specified. It is local on an actual rational point.

**Local theorem.** Let a genus zero curve over ℚ with a rational point have two conjugate poles. Suppose `s,A,B` are rational functions over ℚ regular away from these poles, s has pole order two at each, and

    AB=1+U,    U=C s^h,    A=B=−1 at every zero of s,

where `h≥3` is an odd prime, `e=−v_p(C)=±1`. Assume A,B nonconstant. There is **no** rational point with `v_p(s)=0`, `v_p(A)=−1`. This tests the valuation of m/p itself; it does not require bounded valuations or even linkage on any other point. Thus in §3 for either p-letter, `h=5`, the first possible degree of s for an infinite family is at least six (the pole orders are equal). This still assumes `s,K,K/s,y/K` integral on infinitely many points. Finitely many sporadic hits are not ruled out.

*Proof.* Norms to `ℚ(s)` now multiply to `(1+C s^h)^4`. By irreducibility as in §3 each degree is a positive even multiple of h, so both degrees are `2h`, and each of A,B has pole order h at both ends. Over a local field E of degree ≤2 over `ℚ_p` put the poles at `0,∞` in a coordinate u. All functions are Laurent polynomials. Every root of A or B over E has orbit size a multiple of h, since its s-value has valuation `−e/h` and `h∤[E:ℚ_p]`. Consequently there are at most two root radii for each. Use logs to base p, normalized `|p|=1/p`. Along the line of radii `|u|=p^r` write `H(r)` for the log Gauss norm of s (maximum over terms of log coefficient norm plus exponent times r), and `a(r),b(r)` for those of A,B. These are convex piecewise linear functions. A slope jump counts roots at that radius, by factoring and taking Gauss norms. In particular

    a(r)+b(r)=max(0,e+h H(r))

except possibly on a constant segment `H=−e/h`; such a segment is impossible, since constant coefficient norms have logs in `½ℤ`. For h=5 the minimum of H cannot equal `−e/h`: at a vertex of the five lines of slopes −2 to 2 its height has denominator dividing `2(i−j)` for two distinct slopes i,j. For h=3 a meeting of slopes differing by 3 can have denominator 3; this equality case is included below.

**If `min H≥−e/h`**, the strict inequality case gives the degree law of §2 on this two-ended tree, with `log⁺|A|=log⁺|B|=½ log⁺|U|`. Indeed `|U|≤1` is a union of disks at the roots of s, *not containing 0*: expand each until the norm reaches 1. This happens before the radius of the disk equals the norm of its center since the entire line has log norm of U positive. The nearest-root argument of §2 works on each fixed radius (the pole factor has constant norm on smaller disks). All roots of A,B lie in those disks. Grow and merge the disks of §2 up to that line and join the attachments along it. The difference of log norms of A and B has balanced outgoing slopes at each junction, by counting zeros and poles. It vanishes on the initial disks and has slope zero on both exterior rays (equal pole orders), so vanishes throughout. Evaluate at a point outside the initial disks by the same nearest-disk argument as in §2, using its radius on the line if it is in none of the smaller branches. The law excludes the specified point. In the equality case, since H has a unique minimum, the same argument works with the minimum vertex as one additional leaf of prescribed difference zero: the norm of AB there is 1, and both norms are at least 1 by evaluation at a root of s at that radius. For clarity, at this radius a root of A or B need not lie in a disk of radius strictly smaller than the center norm grown from an s zero. Count these roots only at the minimum vertex, where no balancing is needed; point norms of A and B at this radius are both ≤1.

**If `min H<−e/h`**, let `r₋<r₊` be the endpoints of the resulting open interval `I` with `H<−e/h`. On I, `a+b=0`, so both are linear with opposite slopes. If they are constant then both are zero by a root of s at the minimum. The previous balanced-tree argument on each exterior part, taking the endpoint of I at value zero, again excludes the point (on the closed interval both norms are 1). In handling an endpoint, point norms there are ≤1, as in the equality case.

Otherwise, after reversing u if necessary the slope of a is h: it is nonzero, bounded by h, and congruent to h modulo h by the root orbit sizes. Since the slopes of a start at −h and end at h, **all** its jumps are to the left of or at `r₋`; all jumps of b are at or to the right of `r₊`. Thus a has no roots to the right of `r₋` and b none to the left of `r₊` (in the sense of radii). In I each root of s has the same radius `r₀` since `a(r)=h(r−r₀)`, `b(r)=−a(r)` and the functions have value −1 there. Such a radius exists at the minimum of H. In fact no root of s is elsewhere: to the right `b` could have roots, but `a(r)>0` with no roots of A, so the value of A has that same positive log norm; likewise to the left with B. Therefore

    H(r)=H(r₀)+2|r−r₀|.

The pole pair must split over `ℚ_p`. Otherwise local conjugation acts on the coordinate by inversion times a constant and sends the radii of roots of A and of B to themselves by the same reflection. This cannot preserve two nonempty finite sets on strictly opposite sides. Use E=`ℚ_p` and scale the sample argument to `u=1`. At `r₀`, `4r₀` is integral by the two outer lines for H, and `h r₀` integral by the line for a. Thus `r₀` is integral. At the sample, if `0>r₋`, `log|A(1)|=−h r₀` is a multiple of h, impossible. Otherwise `0≤r₋`; the sample is left of `r₀`, where s has no roots, so `H(0)=0` and necessarily `e=1`, `r₋=1/(2h)` (use the line of slope −2). All jumps of a are now at `r₋` by `a+b=max(0,e+h H)`. Consequently

    log|A(1)|=a(0)=2h r₋−h r₀=1−h r₀,

which could equal 1 only at `r₀=0`, contrary to `r₀>r₋`. ∎

**Allowing a nonintegral ratio does change the polynomial problem.** A genuine rational identity on the `p|x,y` branch of §2 is

    P=1+3u²,    a,b=P(P+6) ± 6u(P+2),    ab=P⁴+48,
    x=p P(P+6)a/96,    y=p P(P+6)b/96,    z=p(P⁴+48)/(4P⁴).

At `v_p(u)≥0` both x,y are divisible by p; at `v_p(u)<0` both valuations are `1+8v_p(u)<0` (p>3). This does **not** exemplify the `p∤x` equal-degree branch (R2 Opus correction). It satisfies the reciprocal equation directly, has a varying quotient y/x and generically only *one* copy of P on each integral side versus four copies in the last denominator. It fails **every** rational specialization for odd p: if `v₂(u)<0` or `>0` (including u=0), then `v₂(z)=−2`; at `v₂(u)=0`, `P≡4 mod 8` and `v₂(z)=−6`. This time it is cancellation at 2 rather than the p-adic law that must change.

## 8. Cancelling the entire even part on a second return

**Proposition (fixed-p transfer).** Use positive integers `s,g,t` and a hard prime p satisfying

    g|Φ₁₀(s),    st=pg+1,    s≡5 mod 8,    t≡768 mod 1024,
    (t,s−1)=4,    (s,t−1)=1.

Write `k=s(t+1)−1`, `w=k/4`. There is a chain of three exact rational payments, changing trace orientation in the middle:

|quintic base b|m|`f=(b⁵+1)/m`|reduced denominator of z|
|---|---|---|---|
|s|`Φ₁₀(s)/g`|`(s+1)g`|`s⁴`|
|t|`Φ₁₀(t)/g`|`(t+1)g`|`t⁴` — not allowed|
|k|`s Φ₁₀(k)/g`|`(t+1)g`|`w⁴`, **odd**|

In each row `x=(p+m)/4`, `y=p x f`, `z=y/b⁵`. In particular the **odd carrier w** in the last row has root `w²` and actual cap `2 max v_ℓ(w)`. The last ratio is `2¹⁰ w⁵`, not `w⁵`: the 2-digit is paid *inside* the ordinary budget. We neither require nor count an even-root relaxation.

*Proof.* The first switch uses the edge `st−1=p g`, so the outer neighbor on either side has product minus one `Φ₁₀(s)/(p g)` resp. `Φ₁₀(t)/(p g)` by §4; it is the `W=m/p` orientation. At t change to `W=p f_t` and reverse the pair: `tk−1=(t+1)(st−1)`. These are exact Vieta moves, not a Pell power. The three m and f follow since `k+1=s(t+1)`. Indeed g is odd, coprime to s,t and divides `Φ₁₀(t),Φ₁₀(k)` by reciprocity of the polynomial and `k≡s mod g`. Also `g≡−1 mod 8`. None of `s,t,k` is divisible by p (`st≡tk≡1 mod p`). None of the m can be divisible by p. Indeed `4s|p+m_s` below gives `m_s≡3 mod 4`; thus `(s/m_s)=−1` by `s⁵≡−1 mod m_s`, and `(s/p)=(s/m_s)` by reciprocity and `m_s≡−p mod s`. This does **not** assume `p∤m_s`. Consequently `p∤s⁵+1` since `p≡1 mod 4`. The same nondivisibility follows for t and k since `st≡1` and `k≡s mod p`.

For the first two rows, `4x/b=(c−1+b−b²+b³)/g` with `(b,c)=(s,t),(t,s)`. The numerator is divisible by g (multiply by b), and by 4, by the congruences. This quotient divided by 4 is coprime to b at odd primes by the two gcd conditions. For t it is odd since `s−1≡4 mod 8`. Also `f` is prime to b. Thus the exact denominators are `s⁴,t⁴` respectively. For the third row

    x/k=(k⁴+t)/(4(t+1)g).

The numerator is divisible by `(t+1)g` from `tk−1=p f` and `k⁵+1=m f` (k is a unit modulo f). No odd prime of k divides `x/k` since `(k,t)=(s−1,t)=4`. Now `k≡4 mod 8`, so `k⁴≡256 mod 1024` and `k⁴+t≡0 mod 1024`. Hence `v₂(x)≥2+10−2=10=5v₂(k)`; the endpoints of the 2-budget **include equality**. This checks every valuation, and `w|y` holds. ∎

**Corollary (PROVED rel. fixed-AP PNT and Brun–Titchmarsh).** For every n≥2 there are infinitely many hard primes p, in fact a positive lower proportion of primes for each fixed n, with an input packet of cap at least `2n` for which this particular return pays cap **two**. This concerns the packets, *not* large values of the optimum e*. The starting carrier can be fixed in terms of n.

Fix `g=71`, take a positive s with `s≡117 mod 8·5·7·71`, `s≡0 mod 3^n` by CRT; `71|Φ₁₀(117)`. Choose t by

    t≡768 mod 1024,      st≡1 mod 71,      st≡72 mod 35,
    t≡2 mod ℓ for every odd prime ℓ|s(s−1).

These are compatible since s is neither 0 nor 1 at `5,7,71`. They force the gcd conditions, and `p=(st−1)/71` is an integer `1 mod 840` (at 3 use `3|s`). At 71 lift the congruence modulo `71²` to keep p a unit. The resulting affine form p in the progression parameter is primitive: at the other prescribed primes this follows from the displayed choices; the step contains no other primes. And `w=(71p+s)/4` is odd and a unit at every odd prime of the progression step: at 71 use s, at 5 and 7 use `71+s`, and at primes of `s(s−1)` use `s(t+1)−1`. Thus p can be taken prime with w squarefree. Explicitly, at every remaining odd prime q the joint condition prime p and `q²∤w` loses at most `1/φ(q²)` of the p-unit classes, a positive limiting product for fixed cutoffs by PNT in progressions. For primes p up to X, the tail from `Y<q≤X^.2` costs `O_s(X/(Y log X))` by Brun–Titchmarsh (one residue modulo `q²`); larger squares cost `O_s(X^.8+√X)` by counting terms, since `w≪_s X`. Let Y be sufficiently large after fixing s. The proposition now gives the claimed cap drop. ∎

**Arbitrarily large cancellation, including odd primes.** In the proposition one may replace `(t,s−1)=4` by `(t,s−1)=4d` and `d⁴|t` for odd d, and take `w=k/(4d)`. At each `ℓ^a∥d` one has `v_ℓ(s−1)=v_ℓ(k)=a` and `ℓ∤g` by `st=pg+1`. The intermediate denominator is now `t⁴/d` by the displayed formula for `4x/t` (its numerator has valuation a), still not allowed. The final quotient `x/k` contains `ℓ^(4a)` from `k⁴+t`, whether or not the two terms cancel further. All other odd primes of k are coprime to t as before. Thus **every** prime in `4d` has been fully paid, with final denominator exactly `w⁴`.

The progression proof still works with *any prescribed* d coprime to `2·3·5·7·71`: add `s≡1+d mod d²`, and at primes of d replace `t≡2` by `t≡0 mod d⁴` (impose this last condition once on the block). Both p and w are units there by construction, and w remains integral affine in the progression parameter. Equivalently for the sieve, `4d w=71p+s`, with `4d` invertible at all unprescribed primes. Thus one may simultaneously demand arbitrarily high initial cap and arbitrarily high valuations actually erased from the new quintic base, while still obtaining cap two. No growth rate in d or n is asserted.

**Checks and scope.** `ulimit -v 1000000; timeout 60 uv run --offline --no-project python -B scripts/z87_switch_even.py` (one engine; run separately from §6). This independently replays the reviewer's 2689 even example, not their full census. The new hard-prime tests are `(p,s,g)=(110881,29,31),(12103561,117,71)`. The second starts with `s=3²·13` at cap four, goes through `t=7344896`, and ends with `k=859352948`, `w=41·109·48073` (trial division), `v₂(x)=10` exactly, cap two. It also tests `p=2359316048161,s=77,g=31,d=19`, where `t=949854512896`, `w=3·320784199531` and both 2 and 19 disappear. It checks all fractions and denominator identities. Separately it evaluates the mixed identity at `u=i/j`, `|i|≤23,1≤j≤18`; direct inverse-letter packets for odd `3≤s≤99` exist at all 14 star controls plus 2689 and 3361 (none in this box at 2521), checking D and the reduced cost; no conflict with §7's curve theorem.

F1–F4 of §6 still apply: the first return uses `4t|p+m_t`, and the second consumes a full 2-digit budget specific to division by four (the equality example would lose one copy if divided by eight). No composite or restricted-line assertion. The progression supply chooses p only after s; it cannot force the return at prescribed p. At fixed p the missing seed condition includes `g|Φ₁₀(s)` and `s|pg+1` together with the stated 2-adic digits; even obtaining such a seed would not guarantee squarefree w by the progression sieve. No use of H on recurrences or of finite prime avoidance in lieu of squarefreeness.

## 9. Paying after cancellation at the *same* window

**Exact test and size gap.** Start from a §1 packet, s odd. Write `u=pK/s` (coprime to s). Retain one paid copy of s, replace the root `s²` by a divisor r, put `H=s²/r`, and allow *any* paid signed factor `U/V` off s: `UVw=u`, `U,V` coprime. The targeted ratio `y/z=s r² U/V` succeeds exactly for

    m | U−V H².

Indeed `m|s⁵+1` and `(m,H)=1` identify this with `m|s r² U+V`. Take `y=pK(s r² U+V)/(mV)`, `z=yV/(s r² U)`; since `U|u/V`, these give integral y and **exact** denominator `r²` of z (the numerator `s r² U+V` is a unit at every prime of s). Thus `rad(r)|y`. `V>1` coprime to p makes `y/K` nonintegral. There is no assumption of independence of the factors of u.

For *any* sequence of z86 C packets at fixed p with `m≍s³`, every successful strict cancellation (`H>1`) of this type has

    s^(3/4) ≪ r ≪ s.

Constants may depend on p and the comparability bounds. Indeed `u≍s²=o(m)`, so `V H²≥m`: equality `U=V H²` is excluded by coprimality with s. If `p²H²≥m` the upper bound follows at once. Otherwise use `4su=p(p+m)` to obtain `m|4s w U²−p² H²`. The difference is odd, not zero, so `4s w U²≥m`. This gives `U/V≥m/(4su)≫1`, hence `V≪s` and `H²≫s²`. For the lower bound we can assume `p² r²<m/2`; now `m|4w V²+p²r²` by multiplying `s r² U+V` by `4w V`. Thus `V/U≥m/(8u)≫s`, `U≪√s`, and `s r² U≥m−V≫m` gives the result. In particular removing only a small repeated-prime defect cannot work in this box. A bounded cap can still have a composite root in the displayed interval; this is not a bound on the actual maximum valuation. Changing the first coordinate as in §8 escapes the test entirely.

**Actual mixed returns** (same §8 replay). On the numerator-eight control prime `10773657233` at numerator four, exhaustive search over the paid factors for `s=27,m=271` found `r=9,U/V=499/4`, lowering cap six to two. At hard `p=359125552801≡1 mod 840`, `s=117,m=2616911`, `r=39,U/V=2863313/2` gives cap **one** rather than four (`z=18740278888361018284/1521`). This one was planted by choosing U modulo m first, then `p=4sUV·134−m` prime. The script rechecks the individual certificates by trial division and exact fractions, not the discovery searches. Neither example presumes an allowed even denominator. Both have genuinely nonintegral y/K. The large-s asymptotic gap is not applied in these finite tests.

## 10. Fixed-p reseeding: when can the C conic feed §8?

Here `Φ=Φ₁₀`. A **core seed** will only mean positive integers `s,t,g` satisfying `st=pg+1`, `g|Φ(s)`. The restrictions at 2 and the gcd tests in §8 are additional. Each core has

    λ = ((s+t)²−s−t−1)/g ∈ ℤ,     L=λ/p.

Indeed `t≡1/s mod g`. Also g is odd (Φ has no root modulo 2), hence λ is odd. Conversely the trace equation `p((s+t)²−s−t−1)=λ(st−1)` with `λ` integral prime to p forces `st≡1 mod p` and then `g|Φ(s)`. When there is growth, this integer-coefficient specialization is more rigid than just having a solution of a trace conic.

**Uniform finite incompatibility at the very same C packet.** In z86 C use `s,b` for the two coordinates, `d=2D`, `R=pd`, `F=(sb−1)/R`, `G=Φ(s)/F`, `m=(s+1)G/d`. To keep `(s,m)` while obtaining a core seed would require `g=Φ(s)/m=dF/(s+1)`. This is not integral: `(s+1)/d≡3 mod 4` by C's digits but its gcd with F divides `Φ(−1)=5`. In fact the same failure holds without those digits for **all** positive integral points with `d|s+1`, `F` integral, `F|Φ(s)`, `p>25` and `d>2` on this same z86 trace equation. Otherwise `s+1≤5d`, `s≥2`. In the quadratic for b, the sum of roots is `(R+3+5/R)s+1`, and the value at 0 is positive while that at 1 is `s²+(1−L)s+L−1<0` for `L=R+5+5/R` and `2≤s<R/5`. If b is the integer larger root it must equal `(R+3)s+1` since `5s/R<1`. This gives `b≡−2 mod d`, contradicting `sb≡1 mod d`.

**Changing g on the same s requires splitting both old factors.** Fix p and one such C conic, let s grow with `F,G≍s²` (constants may depend on the conic). For any new core `g|Φ(s)`, decompose

    F=A C,   G=B E,   g=B C,   m'=Φ(s)/g=A E

by taking `C=gcd(F,g)`. Then **each** of A, B, C, E is `≫s^(1/3)` and `≪s^(5/3)`. Indeed `g|Φ(t)` with `t=(pg+1)/s`, so `g≪(g/s)^4` and `g≫s^(4/3)`. Also `h=(m'+p)/s` is an integer coprime to `m'` (a common prime would divide p, but `p∤Φ(s)`); `m'|p⁴−p³h+p²h²−ph³+h⁴` by homogeneity, so `m'≫s^(4/3)` as well (for large s, `m'≥s−p`). Thus `B/A=g/F` and `C/E=g/G` both lie between constant multiples of `s^(−2/3)` and `s^(2/3)`. Since `F≡−1/R`, `G≡−R`, `g≡−1/p mod s`, we have `s|B−d A` and `s|E−pR C`. The first difference cannot vanish since d is even and B odd, the second since `p∤Φ(s)` in C. Hence one member of each pair is `≫s`, proving the lower bounds, then the upper bounds by the factorizations. This does not exclude factorization-dependent rules or treat growing d uniformly.

**No rational-function core transfer, even at unbounded carrier degree (PROVED rel. Siegel).** Suppose rational functions on an irreducible curve yield infinitely many distinct positive core seeds at rational points. In the function field generated by the seeds themselves, λ is constant, and the smooth completion has exactly two points at infinity over a real quadratic field **inert at 2**. In particular no fixed rational map on the **integral points** of a z86 C conic can give infinitely many such seeds, even after changing s. It is not necessary to assume bounded valuations.

Indeed use Siegel as in §3 on the image with integral coordinates `s,t,g,λ`. The single pole or two conjugate poles case remains; the poles are real by compactness at the real place. If λ varies, use the two root exchanges in the trace quadratic, now over the ring of functions regular off these ends. Along the positive samples `L→+∞` after restricting to a subsequence. Coordinates stay positive by the root product `t²−t+L−1>0`. Minimize the sum of pole orders of the two coordinates under these exchanges; use the common order at conjugate ends. Neither can be a constant c: if the other varies it takes `1/c` away from the poles, forcing `Φ(c)=0`, impossible for positive c; if both constant and `st=1` the same contradiction holds. Write the orders as `a≥b>0`; then `ord_pole L≤a−b` by the trace identity. Thus `a>b` and the product formula for the order-a root and its mate gives order at most `max(2b,a−b)<2a`, contradicting minimality. With λ constant the pair parametrizes the trace conic; unbounded positive points give `L≥4`, equality excluded since λ is odd. The slopes at infinity have discriminant `L(L−4)≡5 mod 8`, proving the assertion. A dominant map from a C conic must send its conjugate poles to the target poles: no other source point can map to a target pole, since only finitely many source rationals can then have the source and image coordinates simultaneously integral by Siegel with ≥3 poles. The fields must therefore agree, but the original discriminant splits at 2. Here the last assertion concerns maps on infinitely many **integral C points** with integral images; no restriction is asserted on arbitrary rational source parameters.

## 11. A sign switch reaching the exact corridor, and a failed universal launch

**Actual last-step valuation theorem.** Retain `st=pg+1`, `g|Φ(s)`, `s,t>1`, `k=s(t+1)−1`. At the last step `f=(t+1)g`, `m=sΦ(k)/g`, the formal payment always gives

    x=k(k⁴+t)/(4f),    y=p k(k⁴+t)/4,    z=p(k⁴+t)/(4k⁴).

Even if the preceding step was not an allowed packet, this identity needs no approximation. In particular **cap zero and cap one are both impossible at this endpoint**, including if one drops the gcd constraints and permits extra cancellations. Indeed `p∤k`; if the reduced denominator is odd and all its valuations are ≤2, then at every odd `ℓ^a∥k` one needs `v_ℓ(k⁴+t)≥4a−2≥2a`; at 2 one needs `v₂(k⁴+t)≥4v₂(k)+2`. Hence `k²|t`, impossible since `k>t`. The §8 cap two is sharp in this operation. This does not preclude changing the paid ratio or moving to a third conic in a different way.

For **every** core `d₀=(t,s−1)=(t,k)` divides `λ−p`, by reducing `p((s+t)²−s−t−1)=λ(st−1)` modulo `d₀`. Also `(s,t−1)|λ−p`. At fixed λ the cancellable primes and even their common multiplicities are thus confined to one fixed integer. More precisely at any odd `ℓ|k` with `a=v_ℓ(k)`, the exact valuation of the last reduced denominator is `(4a−v_ℓ(t))₊`; outside `λ−p` this is `4a`. Already for cap two we would need `ℓ^(4a−4)|t` whenever a≥2. The same calculation at 2 explains the exceptional digit in §8.

**A single local test for all gcd requirements.** For `v≥1` suppose

    s≡1+2^v mod 2^(v+1),    t≡3·2^(4v) mod 2^(4v+2),
    (s,t−1)=1,              (t,s−1)=2^v.

Then the initial s packet and final k packet are valid with exact roots `s²` and `(k/2^v)²`. The first calculation in §8 still works since `−1+s−s²+s³=(s−1)(s²+1)` is divisible by 4. In the last, `k/2^v` is odd, so `k⁴+t≡0 mod 2^(4v+2)`; the odd-prime calculation is unchanged. For `v=1` even the **rational** t-stage does not have `t|x_t`, since `v₂(s−1+t−t²+t³)=1`. We claim nothing about its admissibility. For `v=2` these are exactly §8's original digits (d=1). Both gcd tests can be decided on residues modulo `λ−p` by the preceding paragraph, once the 2-adic tests hold.

**Fixed-p supply test (PROVED rel. Pell).** Factor `p+1=ab`, set `s₀=−a,t₀=−b`, `λ=(a+b)²+a+b−1`, `H=λ−4p>0`, `B=λ−2p`, `Δ=λH≡5 mod 8`. Require `p∤λ`. This is a negative core with g=1 on the required *inert* conic. Let `x+y√Δ>1` be a norm-one Pell unit, `x≡−1 mod H`. Apply the matrix of z86 C §7.3 with `R=p`, coefficient λ, and any signed odd index n, including the outer minus. Specifically with `u+z√Δ=(x+y√Δ)^n` set

    (Hs+p,Ht+p)ᵗ=−[[u−Bz,2pz],[−2pz,u+Bz]] (Hs₀+p,Ht₀+p)ᵗ.

These are integer points by the row sums and the condition at H, and ultimately positive by the two negative-seed projections (the centered form in §5 is negative, and `H=(a−b)²+a+b+3` gives `p/H<min(a,b)` since `ab=p+1`). **If one n gives the displayed digits and gcd residues** there are arbitrarily large positive core seeds with these exact tests. Indeed keep the matrix power modulo `H·2^(4v+2)(λ−p)` and parity, using its finite order there. Then all gcd tests are preserved, not just finitely many of the possible bad primes in them. Integrality of g and `g|Φ(s)` follow from §10. This is a method of forcing all return congruences and gcds, not the remaining bound on prime multiplicities of `k/2^v`.

Two successful launches from negative points, without Schinzel H, at actual hard primes:

|p|a,b|λ|Pell convergent count|n|s,t modulo 1024|v|bits in `k/2^v`|
|---|---|---|---|---|---|---|---|
|1009|101,10|12431|754|−5|319,112|1|12784|
|4729|55,86|20021|54|25|469,768|2|6044|

**Method counterexample at 2521.** Not every hard p passes this launch. For *every* unordered factorization `p+1=ab` at p=2521 the least positive norm-one Pell unit in `ℤ[√Δ]` fails `x≡−1 mod H`: `(a,H,convergent count,x mod H)` are `(1,6357967,56902,2724842)`, `(2,1586347,48130,679862)`, `(13,32971,128,1)`, `(26,5167,246,1)`. This is necessary for the matrix switch since `(p,H)=1` and both centered coordinates start at p modulo H. Since `x²≡1 mod H`, no power works. Even allowing norm-one units in the quadratic order of discriminant Δ cannot help here: their cubes lie in `ℤ[√Δ]` by reduction modulo 2 in the field of four elements, and a half-integral unit whose rational part is −1 modulo odd H retains that property on cubing. This is not a classification of all positive points on the conics, or of negative seeds with `g≠1`.

**A genuine reroute at that same p.** At `2521`, change g before taking a unit. The positive core `(107,26176,1111)`, `λ=621755`, misses the required t digit for v=1. Use the same matrix **without** the outer minus, at power −4 of the least norm-one unit (15068 convergents). Its rational part is 1 mod H. The resulting residues `s,t≡171,944 mod 1024` satisfy v=1 and `(s−1,t,λ−p)=2`, `(s,t−1,λ−p)=1`. This gives infinitely many exact corridor seeds on the changed conic, by the congruence argument above; a positive initial point stays in the centered positive cone. Here only residues are evaluated, not the full return or its cap. Thus varying g really can solve **both** the local digit and coprimality problems on an input where the negative factor launch fails. It has not paid all odd multiplicities.

## 12. Iterating with variable g

**Fresh factors.** Suppose a §8 return has odd carrier `w=k/C` with `C=4d` (or `C=2^v` in §11). If one applies the same operation at w with a new g', it must divide `Φ(w)`. But `g|Φ(k)` and both `s` and `t+1` divide `k+1`. Any divisor common to `Φ(w)` and `k⁵+1` divides `C⁵−1` by subtraction. Consequently

    gcd(Φ(w),g) | C⁵−1,     gcd(Φ(w),m_k f_k) | C⁵−1.

For the ordinary `C=4` the only possible common factors divide `341=11·31` (3 never divides Φ). Thus the old factorization cannot pay for arbitrarily large g' by reusing those factors. Indeed `g'≫_p w^(4/3)` by §10. On all three successful outputs of §8 tested at `110881,12103561,2359316048161` there is **no** second core at w even allowing *all* its new factors. This is an exact finite check, not a universal obstruction to a second return.

**Changing finitely many traces cannot provide an infinite chain (PROVED rel. Siegel).** Fix p and two core coefficients λ, λ'. There are only finitely many integral seed pairs joined by a return with next carrier `w=(st+s−1)/C` as above. Indeed C ranges over a finite set for fixed λ since it divides `(t,s−1)|λ−p`. For fixed C an infinite set would lie on a common irreducible curve (the first trace, with a quadratic equation for the next partner); take the normalization of a component carrying infinitely many integral points. Both projections are nonconstant, and by Siegel and §10 there are exactly two conjugate poles on the source. Over the algebraic closure choose a parameter u making them `0,∞`. In `ℂ[u,1/u]` the two centered linear factors of each trace multiply to a nonzero constant by §5, so each is a monomial. In particular, with `q=1/(L−4)` and ρ one of the two slopes of the first trace, for some nonzero α,β and integer j>0,

    s=α u^j+β u^(−j)−q,    t=ρ α u^j+ρ⁻¹ β u^(−j)−q.

Now `st+s−1` has both `u^(±2j)` terms, and the coefficients of `u^j,u^(−j)` are `α(1−q−qρ), β(1−q−q/ρ)`, not both zero. This contradicts the two monomials plus constant for the new w. The argument also rules out an algebraic one-parameter family of such joined returns even if the traces were not assumed constant initially: §10 forces both constant. In particular a finite menu of core coefficients cannot be iterated indefinitely with these carriers; they strictly grow since `C|t` and `w=(st+s−1)/C>s`. No exclusion of unrelated factorizations on a genuinely unbounded sequence of traces is claimed.

**Replay and boundary.** `ulimit -v 1000000; timeout 60 uv run --offline --no-project python -B scripts/z87_switch_reseed.py` (CERTIFIED finite checks, lane engine with independent R2b Opus checks as scoped in the review). Integer continued fractions for the least unit, using the first even convergent count (continued-fraction period or twice that period) with next complete denominator 1, reduced modulo H for the misses and modulo `1024H(λ−p)` for the reroute. The positive launches evaluate both full returns and verify the exact reduced denominators by integer fractions. Neither new w was divisible by `q²` at primes `q<300`; this last check supplies **no** power-free certificate. The three attempted iterations use complete factorizations of `Φ(w)` with trial division or recursive Lucas order checks and enumerate all divisors. No claims on the restricted lines, averages over p or inference from a finite avoidance list. All signs and the threshold at 2 are for numerator four. The new gap is not sign switching alone: after §11 one still needs the non-fixed valuations, and §12 precludes treating repeated returns as a finite-trace algebraic process.
