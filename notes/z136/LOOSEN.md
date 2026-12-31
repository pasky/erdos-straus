# LOOSEN — the seven choices at an unlinked shift

## §0

Result: For primes `p≡1 (8)` in `(P,2P]`, the largest label R in (1) on X or Y separately lies in `[T/K,KT]` off a proportion ≤η for any fixed η>0 and `K=K(η)`, for large P. In (2) the log-power is `5.9402…` for `M≢−1 (mod R)` (also unrestricted M), `2.6374…` for `M≡−1 (mod R)`. Off a relative `o(1)` of these primes, at every `R≥(log P)^5.94` and every equal-sign (1), every payment `w≡−1 (mod R), B(w)|Z` spends more than `.003 log log P` distinct primes other than p of **each numerator and each denominator** of r,s,M in the sense of (3), even counting only primes above `(log P)^A` for fixed A. At 2521 no genuine r,s, repeats allowed, admit any M on either row with the global sign and budget of (1).

Label: **PROVED rel.** for A and B: internal cross-reviewed (ACCEPT-WITH-FIXES) [ALLOY](../z135/ALLOY.md) §4 and [OFFSET](../z135/OFFSET.md) §§1–4 (tail arguments), divisor bounds, Rankin, Stirling, fixed-progression PNT, Mertens, Selberg upper-bound sieve, Shiu, Brun–Titchmarsh, Siegel–Walfisz, fundamental lemma of sieve and Bombieri–Vinogradov. The analytic proofs in §§2–6 are at sketch level, especially §2's two-form sieve and weighted slot peeling, §5's label mass and covariance excess, and §6's prescription-dependent sieve and prime transfer. **CERTIFIED** separately: 2521 (§1, inline Python and independent checks below). Internal; no priority or effective onset claim.

Scope: Global sign, actual product budget `B(r)B(s)B(M)|Z`, rational reserve, no link, all heights. Sharing a prime is allowed if each occurrence is paid; reusing the same copy or using mixed local signs is not. At minus `r/s` already pays without M: the threshold is for the full structure (1), **not** for bare opposite pairs. The prime averages neither bound the least label pointwise nor force any hit at an arbitrary prime. No disproof of an eventual assertion or of ES.

Review: Internal hostile cross-lab Opus, all ACCEPT-WITH-FIXES at `c44db6aeb`. The finite checks are detailed in §1. No check of priority or asymptotic onset; no fresh audit of ALLOY/OFFSET beyond the relevant interfaces, or of classical theorem proofs. Post-review fixes not separately audited.

* [A](../../data/z136/xreview/REVIEW_LOOSEN_OPUS.md) `6ccd6f8e3`: §0–1 decoder and inversion, §2 at outline level, §§3–4 ranks, tails' zero branches and rigidity, §§5–6 moments and collisions, §7 valuations. Not the detailed covariance excess, BV/Cauchy beyond the modulus and multiplicity budget, or hard-class transfer.
* [B](../../data/z136/xreview/REVIEW_LOOSEN_OPUSB.md) `d0a089530`: payment, inverse enumeration, (7)–(8), §§3–4 degeneracies and rigidity, §6 coset and rank-d tests, §7. Not §2 internals, §5 mass or detailed covariance, §6 transfer or hard-class transfer.
* [C](../../data/z136/xreview/REVIEW_LOOSEN_OPUSC.md) `9975974fd`: §§5–6 line by line at careful-sketch level including covariance, sieve and BV; §0–1 decoder and inversion, (4) to (7)–(8) arithmetic, §4 exponent spot checks. Not §2 internals, §3 degeneracies/tail, §4 digit proof or §7. All three checked constants; A and C independently enumerated the coset maxima.

Triage: BARRIER-SCOPED / METHOD-CX.

STATUS delta: none.

**Actual exit.** Fix p as above and a positive `R≡3 (4)`. Use just one row; its **full** budget is Z (including the p-letter on X). The seven blocks of a choice in (1) are its six numerator/denominator terms and the unused factor of Z:

|row|N|Z|range|
|---|---|---|---|
|X|`(p+R)/4`|`pN`|`R<p`|
|Y|`(pR+1)/4`|`N`|unrestricted|

For a positive rational t let `B(t)` be numerator times denominator in lowest terms; **genuine** requires both greater than one. Seek positive rationals r,s,M with

    r,s genuine,    r≠s,    B(r) B(s) B(M) | Z,
    r ≡ σs,    r² ≡ −M     (mod R),    σ∈{1,−1}.                   (1)

At odd prime powers R, equal squares of units imply a global sign since R divides the product of the difference and sum and the base prime cannot divide both. At minus use `w=r/s`, at plus `w=rs/M`; either is `−1 mod R` with `B(w)|Z`. This is a payment: on X the denominators are `N,Z(1+w)/R,Z(1+1/w)/R`, on Y replace the first denominator by `pN`. Positivity, integrality and the sum `4/p` follow directly. No prior lift, shortness or character assumption is needed. It would suffice to force the two fractions and **one** admissible ratio `−r²` on their actual remainder at this p. No search here forces that, even on a prime-power label. In particular removing any link to the least nonresidue does not make this a test that can be restricted to arbitrarily large labels.

Screens: F1, substitute an odd square for p, coprime to R. Every odd prime l of N has `(−R/l)=1`, hence `(l/R)=1` by reciprocity; `2|N` forces `R≡7 (8)` so `(2/R)=1` there too. The intact X square also has symbol +1. Thus all available ratios have symbol +1, whereas `R≡3 (4)` gives `(−1/R)=(−M/R)=−1`: neither (1) nor a payment is possible with these letters. F2, the budget and decoder use 4 with no halving guarantee for 8/131 or 8/241. F3, the X letter p is indivisible, no transfer at 4545. F4, neither ★ nor López nor a fixed field is required or asserted universal; see the small controls below.

## 1. Statements and finite guard

Let `P<p≤2P`, `L=log P, W=log L` (all logs natural). Use `d=2` for `M≢−1` and `d=3` for `M≡−1`, modulo R. The unrestricted maximum has the former scale. Define

    c log c − c + 1 = c log(7)/d = h,   c>1,    u=log c / log 7,
    T = L^h W^((b−1/2)/(du−1)),                                      (2)

where `b=−1` for prime or prime-power R, and for arbitrary R use `b=0` at `d=2`, `b=2^u−1` at `d=3`. The root c is unique since `log c−1+1/c` increases from zero on `(1,∞)`. Respectively `c≈6.10534,4.06619`, `h≈5.94022,2.63748`, `u≈.92973,.72085`. In particular `1/d<u<1`. The W exponents for `d=2,3` respectively are approximately `−1.745,−1.290` for primes or prime powers and `−.582,+.127` for arbitrary R (attained in order on composites).

**Theorem A.** For either row, either fixed σ and each label set in (2), the maximum R admitting (1) with `M≢−1 (mod R)` has quantile order T for `d=2`, and with `M≡−1 (mod R)` it has order T for `d=3`. With M unrestricted the maximum has the `d=2` scale. Use zero if empty; even on Y the maximum is finite since payment forces `R≤p²+1` by OFFSET §2. For every `η>0` there is `K=K(η)>1` such that outside a proportion `≤η` of the indicated primes for all sufficiently large P, the maximum belongs to `[T/K,KT]`. For the lower bound one can omit p entirely on X, take M genuine too, and have `B(M)B(r)B(s)` squarefree. The prime-power lower bound uses primes, the arbitrary-label lower bound can use composites alone. The conclusion persists on any one of the six hard classes by fixed-class PNT. This is not a limiting distribution or an assertion about an individual large prime. At `σ=−1` we still impose the reserve condition: it is redundant for payment but essential to **what is counted**. Bare opposite genuine pairs are not analysed here and might reach larger labels.

**Theorem B.** Outside a relative `o(1)` of the same primes, simultaneously on both rows, at **every** `R≥L^5.94` and **every** (1), use seven blocks: the two reduced terms of each of r,s,M, and the unused factor `Z/(B(r)B(s)B(M))`. Put `x=r/s, y=rs/M`. For **any** positive rational `v≡±1 mod R` with `B(v)|Z`, say it spends block F heavily if

    B(v) / gcd(B(v), Z/F)                                              (3)

has more than `.003 W` distinct prime divisors other than p. They may even be counted only above `L^A` for any fixed A.

* Up to inversion, x spends the four root blocks heavily, y all six used blocks. These and 1 are exceptions to the next assertion.
* Every other v spends **all seven** blocks heavily, including the unused one.

In particular at plus **every payment** on the row spends all six used blocks heavily; omitting either term of M is impossible, even splitting blocks and using every other letter. At minus, given a full (1)-triple, x itself avoids the reserve but every other payment up to inversion requires both its terms. A minus payment alone need not supply that triple. Formula (3) charges only unavoidable overlap, not support that could have been paid out of other copies. A and B together give nonvacuous examples even restricting to prime R. The threshold is purely asymptotic: e.g. `L^.00022` must eventually beat fixed log-log powers. Neither statement excludes other paid rows at the same p.

**Comparison.** [RADIAL](../z135/RADIAL.md) gives `L³/W,L³` for integral r,s,M without p. Counting seven slots by a raw first moment would instead give log-powers 6 and 3 for the two versions of (1), not an estimate for bare minus pairs. The difference from (2) is not just a prime-label factor: both new optima lie strictly inside the moment range. The matching proof below uses a local factor-count estimate, an exact active count, and balanced colors in the same-label collisions. The link and small-reserve hypotheses of [STEEP](../z135/STEEP.md) are not used. Without genuine fractions the even one-leg branch of ALLOY/OFFSET really permits much larger labels. Repetitions are not covered by A or B.

**2521 (CERTIFIED).** At `p=2521` no genuine r,s, **even allowing `r=s`**, admit any M on either full row at any R with the global sign in (1). This does not exclude sign-compatible pairs alone. First enumerate possible paid rows as in [TANDEM](../z135/TANDEM.md) §1 but without its prime-power filter. The lists are

    X: 23,31,55,87,111,471,1583;       Y: 15,27,35,83.

For Y take a paid ratio with reduced terms `a<v`, `N=Hav`, `a+v=Rt`. Then `k=(4Ha²+1)/R=4Hat−p` is positive, `3 mod 4` and below p since `4Ha(v−a)>2`. We have `kv=pa+t`; `a,t` are coprime. Completeness on unbounded Y rests on this inverse argument: `(p+k)/4=Hat` with `0<k<p`, so every paid label occurs in the loop. Conversely `k|pa+t` implies `k|4Ha²+1`, since `p=4Hat−k` and `(k,t)=1` (any common divisor divides p). For X the paid terms either omit p or are `pa,t` up to exchange. After the sign check the only remaining `(face,R)` are X at `23,55,471`, giving respectively `6,2,2` pairs, counting `r≥s` including repeats **among the paid rows**. None admits M. Full author replay:

```python
from math import gcd
p = 2521
def ratios(z, lo):
    for a in range(lo,z+1):
        if z%a == 0:
            for b in range(lo,z//a+1):
                if (z//a)%b == 0 and gcd(a,b)==1:
                    yield a,b
X,Y = set(),set()
for k in range(3,p,4):
    n = (p+k)//4
    for a,t in ratios(n,1):
        if (a+t)%k==0 or (p*a+t)%k==0: X.add(k)
        if (p*a+t)%k==0: Y.add((4*(n//(a*t))*a*a+1)//k)
print("X:", sorted(X), "Y:", sorted(Y))
for F in (X,Y):
    for R in sorted(F):
        Z = p*((p+R)//4) if F is X else (p*R+1)//4
        count = 0
        for a,b in ratios(Z,2):
            for c,d in ratios(Z//(a*b),2):
                if a*d<b*c or (a*d-b*c)%R and (a*d+b*c)%R: continue
                count += 1
                for e,f in ratios(Z//(a*b*c*d),1):
                    assert (a*a*f+b*b*e)%R != 0
        print(R,count)
```

**Independent coverage.** Opus A and B replayed the author engine, and each also wrote an independent factorization-based engine. Both checked all X paid labels directly, brute-forced the Y paid list below 20000, independently inverted Y without truncation (A via OFFSET §2 through the `p²+1` bound, B by verifying each inverse candidate paid), and confirmed all pair counts on the displayed lists and zero M-hits. B additionally tested (1) on **every** X shift without the paid-row filter: 56 shifts had genuine sign pairs but none admitted M. Opus C independently rewrote the check with divisor lists and reproduced both lists, the pair counts and no M. All three verified the Y inversion and the following controls.

This is a method counterexample only: `R=23` on X has `r=4,s=7563,M=53` without genuineness. Other controls: `409` has `R=119` on Y with `r=s=2/3,M=26` (a repeat); `3361` has `R=39` on X with `r=2/5,s=5/3361,M=17`.

## 2. A local upper count on actual shifts

Here and through §4, `L²≤R≤L^K` for any fixed sufficiently large K, unrelated to the quantile multiplier. Put `D=L^A` with A sufficiently large in terms of K (we may enlarge A in B). We give details of the `1/√W` saving as it affects both scales. Write `ρ=0,1` on X,Y respectively; thus `N≍PR^ρ`. Let `g(n)=n/φ(n)` and use `ω` for distinct prime count, with a subscript `>D` when ignoring smaller primes.

Factor `N=∏ n_i` into at most 21 ordered slots, allowing 1's and repeats of primes. Fix the short slots `n_i≤D`, of product S, and prescribe one unit class modulo R for each of the m long slots, `n_i>D`. For any fixed positive `θ,z_i` weight the factorizations by

    θ^ω(N) ∏ z_i^ω_{>D}(n_i).

Summed over the prime inputs of §1, and divided by their count, the total weighted count is

    ≪ g(RS)^C / S · R^(ρ−m) · L^(θ ∑long z_i − 1 + o(1)).           (4)

When **all** `z_i=1` and we require **any one** `ω(N)=n`, replace `L^o(1)` by `1/√W`, uniformly in n. Constants may depend on fixed parameters. Dropping this local restriction with `z_i=1` also allows a constant in place of `L^o(1)`. These bounds do not count unspecified classes as prescribed.

**Proof.** Choose a largest slot H, `N=JH`. Thus `H≍Y=PR^ρ/J`, `Y≫P^.046`. Write `ω_J` for the count excluding primes of J. We count H in its prescribed class with weight `θ^ω_J(H) z_H^ω_{>D}(H)`, keeping the remaining weight on J. The desired bound for H before normalization is

    ≪ (Y/R) g(RJ)^C L^(θ z_H−2+o(1)),                              (5)

with the same improvements as above if applicable, since `ω(N)=n` specifies `ω_J(H)` given J.

Group the largest prime q of H by `Y^(1/(2j))<q≤Y^(1/j)` for dyadic `1≤j≤W²`, writing `H=m′q`. The remaining smoother H cost `≪ Y L^C exp(−W²)` even weighted by a fixed constant to `ω(H)`, by Rankin at `1/log(Y^(1/W²))` and Mertens, negligible even ignoring primality and the class. In each group `q>D` and `q≍Y/m′`. Given m′ the simultaneous primality of q in one class modulo R and `p=4Jm′q−R` or `(4Jm′q−1)/R` costs

    ≪ Y/(m′R) · (j/L)² g(RJm′)^C

choices by the Selberg upper-bound sieve. Indeed in the class progression the two integral forms exclude two distinct classes at every prime not dividing `2RJm′`; if Y-face integrality fails discarding the tuple suffices. The progression length is comparable to `Y/(m′R)≫Y^(1/(2j))/R`, with log `≫L/j`, and both primes exceed a small fixed power of that length. Omitting all exceptional primes costs at most the indicated totient factors.

Use the weight just on m′ in this count (adding q costs at most a fixed factor); in the local case `ω_J(m′)` has at most two specified values. With `Z₁=Y^(1/j)`, `m′≫Y/Z₁` and `P⁺(m′)≤Z₁`, replace `1/m′` by `O(exp(−j)) (m′)^(−1+1/log Z₁)`. The reciprocal sum (including `g(m′)^C`) is at most

    ≪ g(J)^C L^(θ z_H) W^C

before the exponential gain: prime powers ≥2 in the Euler product cost a constant, primes of J cost `g(J)^C`, `∑_{l≤Z₁} (l^(1/log Z₁)−1)/l≪1` over primes, and the change to `z_H=1` at `l≤D` costs at most `W^C`. When `z_H=1` this last loss is absent. In the local case the full prime-power weights for one distinct prime off J sum over primes to `≤θ(W+O(1))`; for a specified count i the elementary symmetric sum is at most `[θ(W+O(1))]^i/i! ≪ L^θ/√W` by Stirling uniformly in i. Summing `j² exp(−j)` gives (5).

For the remaining long slots use harmonic summation in their prescribed classes, since Y contains `1/J`. With remaining product J′, one slot n′ of weight parameter z contributes

    ∑_{D<n′≤O(PR^ρ), n′≡a (R)} g(n′)^C θ^ω_{J′}(n′) z^ω_{>D}(n′)/n′
          ≪ g(J′)^C L^(θ z) W^C / φ(R),

with no W loss at `z=1`. Indeed Shiu's theorem (comparable-length positive multiplicative form as in STEEP §3) on a dyad of size V gives `≪1/(φ(R) log V)` times the exponential of the weighted prime reciprocal sum through `2V`; `R≤V^.3` and prime-power values are uniformly bounded, with the function `≪_ε (n′)^ε`. That exponential is `≪g(J′)^C (log V)^(θ z) W^C` by the same prime sum, without the W power at `z=1`. Summing the dyads gives the bound. Peel off the slots one at a time, absorbing extra g powers on those left (only boundedly many steps). The distinct prime count always splits as `ω(J′)+ω_{J′}(n′)`, so common factors cause no extra logarithms. We may discard the short weights in the final bound. Divide by `≍P/L` to obtain (4). ∎

## 3. Ranks, genuine fractions and the upper scales

Write `N=a₁b₁a₂b₂efh₀`, with `r=a₁/b₁, s=a₂/b₂, M=e/f` apart from the optional X letter p. These seven slots correspond to `a,b,c,d,e,f,h` in ALLOY §4 and OFFSET §2; the constants in (2) keep their names here. In X if p is used, insert it into one of the six positions **only** when forming the fractions. For `d=2` use `r/s≡σ, r²/M≡−1`, giving the following columns for the seven slots:

    (1,2), (−1,−2), (−1,0), (1,0), (0,−1), (0,1), (0,0).            (6)

For `d=3` prescribe `r≡ξ, s≡σξ, M≡−1` with `ξ²≡1`, giving the three signed coordinate pairs and zero. Let `H_R=1` for two equations and `H_R=2^ω(R)` for three (the choices of ξ). In X substitute `p≡4N`, translating all columns by the column of its position, if used. In Y append 1 to all columns for the product constraint `4N≡1`. Define k as the rank on the long columns minus ρ.

At fixed short slots and R there are at most `H_R R^(m−k−ρ+o(1))` choices of long classes in (4): fix all but a basis, apply the adjugate of a nonzero minor, and use cyclicity at odd prime powers for the bounded powers thereby specified. With all seven long, we can use **exactly** `H_R φ(R)^(7−d−ρ)` before any exclusions. Indeed differences with the last column generate the full integral lattice in the first coordinates; on Y the last column supplies the final basis vector as well. This gives a surjective homomorphism of unit groups with equal fibre sizes. For two equations the count includes already-paying M, which only helps the upper bound.

**Degeneracies.** In a dyad `Q≤R<2Q` we first detail why dropping a rank does not increase the answer. A nonzero relation in short slots means R divides a nonzero integer of size `L^O(1)` formed from just those slots, hence there are only `L^o(1)` choices **at fixed short slots**, not `O(Q)`.

* With two equations, `k=1` allows at most three long slots, all on one affine line in (6). There is a nonzero short relation. In Y this follows from OFFSET §2's pair elimination table: omit any two on the line (if only one, k is zero). The same monomial relation omits all collinear columns, since it is an integral combination orthogonal to the two augmented columns. The cross difference is nonzero by distinctness; vanishing in the exceptional entry forces `a₂=1` up to swapping or inverting the roots, impossible here. In X the line contains the translation center (the zero column before translation back), one of the seven points, with or without p. The eliminations just below give the relations omitting this center and any nonzero column, again omitting the whole line.
* `k=0` permits only one long slot. A **second**, short slot `z≫Q^.3` can be chosen so a nonzero relation omits it and the long slot. For Y any pair has the preceding elimination; to locate z use one of `fa₁²+eb₁², fa₂²+eb₂², a₁b₂−σb₁a₂` omitting the long slot, all nonzero multiples of R. For X the long slot is the translation center. Here are the details for both X bullets.

With no p the center is `h₀`. For an omitted root slot use the other root equation, for a reserve slot use the cross difference. Locate z by that difference. With p normalize by swapping roots and inverting both together with M; all congruences below are modulo R. The following eliminations are those of ALLOY §4, tracking the omitted center:

* `M=pe/f`, center f. Locate z among `a₁,b₁,a₂,b₂` by `a₁b₂−σb₁a₂`; this difference itself omits e and `h₀`. To omit `a₁` or `a₂` use `4b₁²b₂²e²h₀+σ`; to omit `b₁` use `4a₁²b₂⁴e²h₀+σa₂²`, and interchange the roots for `b₂`.
* `r=pa₁/b₁`, center `b₁`. Locate z among `a₂,b₂,e,f` by `fa₂²+eb₂²`, which omits `a₁` and `h₀`. To omit `a₂` use `4a₁²b₂²efh₀−σ`, to omit `b₂` or e use `4a₁²a₂²f²h₀+σ`, and to omit f use `4a₁²b₂⁴e²h₀+σa₂²`.

These follow by substituting `p≡4N` in the two equations. The only possible zero of the last kind requires `b₂=1` by `(a₂,b₂)=1`, impossible for the second genuine root. All the indicated omission relations are binomial monomial eliminations (the difference of the two exponent vectors is a linear combination of the equation rows); hence the collinear assertion applies. In the one-long case, at each candidate R the omitted short z occupies at most `R^o(1)` classes: the two omitted columns are independent on Y, and z has a nonzero column on X. Its harmonic cost in (4) is `≪ L^o(1)(Q^−.3+log D/Q)` by progression spacing, a genuine saving even with no long-slot rank after subtracting ρ.

With three equations the projection onto the two equations above shows the same rules for `k≤1` (distinct points stay distinct; a translated zero projects to zero). When `k=2` there are at most five long slots, since a plane of the signed axes contains at most five points. With at least four it must be a coordinate plane: a plane not through zero has at most one point of each opposite pair. In X the plane before translation must contain the center, so the omitted axis does not use p. Thus one of `a₁²−b₁², a₂²−b₂², e+f` is a nonzero short relation by genuineness and positivity.

Apply (4) with `θ=z_i=1` to these cases, summing over short slots by `∑_{S}g(S)^C/S` with the indicated slot multiplicities, at cost `L^o(1)`. The total fraction per dyad is at most

    L^(m−1+o(1)) Q^(1−k),

saving a further Q when there is a short relation, and additionally `Q^.3` when `k=0` (up to `L^o(1)`). Thus for `Q≥L^5.90` at two equations or `Q≥L^2.60` at three, all cases with fewer than seven long slots cost a fixed negative power of L. Indeed the full-rank six-slot costs are `L^(5+o(1))/Q` or `L^(5+o(1))/Q²`; rank one costs at most `L^(2+o(1))/Q`; rank two at three equations costs at most `L^(4+o(1))/Q² + L^(2+o(1))/Q`.

**All seven long.** For each R and `ω(N)=n`, use (4) first on the tuples with `θ=c/7`, then on N alone without root conditions with `θ=c` (the Y class of N is prescribed, X free). The fraction with a hit is at most

    ≪ g(R)^C L^(c−1) / √W · c^(−n) min(1, 7^n H_R/R^d).             (7)

Sum in n by two geometric series since `1<c<7`; the last two factors cost `≪(H_R/R^d)^u`.

On the selected label set the sum of `g(R)^C H_R^u` in a dyad is `≪ Q (log Q)^b`. For prime powers this is Chebyshev and the negligible higher powers. For all integers expand `a₀^ω(R) g(R)^C` in squarefree divisor weights with prime terms `a₀−1+O(1/l)` at l, where `a₀=1` or `2^u`; sum by Mertens. Thus the bound in a dyad is

    ≪ L^(c−1) Q^(1−du) W^(b−1/2),                                    (8)

apart from the power-small cases. Since `c−1=h(du−1)`, this is `O((Q/T)^(1−du))`.

**Above the polylog range.** We need the *proofs* of ALLOY §4 and OFFSET §§2–4, not just their statements excluding rows with an even divisor. In X the only zero deletion in ALLOY §4 forces `b₂=1` after the indicated symmetries (`d=1` there, the (4) escape), not genuine. In Y the OFFSET §2 zero requires `a₂=1` after symmetries (`c=1` there); the §4 zero of J leads to the same equality. The displayed OFFSET escape `r=V/2,s=1/2` is not genuine either. Thus **the tuples here** are counted even on rows with an unrelated escape. ALLOY §4 gives `≪P (log(2P))^C Q^(−1/3)` primes cumulatively for X at `R≥Q`; OFFSET (2) gives `≪P (log(2P))⁶ Q^−.0002` per dyad on Y. With K sufficiently large the total above `L^K` is negligible. Summing (8) from any fixed large multiple of T gives the upper half of A.

## 4. Every block is necessary near the upper edge

Use (6) and `L^5.94≤Q≤L^5.95`, clipping the final dyad if necessary. Below, all deletions cost a fixed negative power of L per dyad (plus the tail in §3). Larger Q have already been handled by (8). Three preliminary restrictions hold simultaneously:

1. All seven slots are long by §3.
2. `ω(N)≤(c+.01)W` with the two-equation c. Indeed use the single-N part of (7) alone above this count: `≪ Q L^(c−1−(c+.01)log c+o(1))=o(1)` with a power margin.
3. Each slot contains more than `.79W` distinct primes above D. Give a defective slot `z_i=.9` in (4), other z's one and `θ=c/7`. By restriction 2, the all-long count with `k=2` costs at most

       L^[c−1−.1 c/7 + (c+.01) log(7/c) + .79 log(10/9) + o(1)] / Q ≪ L^−.002.

We can also exclude a square `q²|N` for any prime `q>D` throughout `R≤L^K`. Indeed count integers N up to `O(PL^K)` by the union over squares and sum over R; this costs `O(PL^(2K)/D)` inputs, negligible at our choice of A (take `A>4K+10`). Thus x and y automatically spend their indicated blocks heavily by restriction 3: these large primes occur just once and cannot cancel.

Suppose v in B fails to spend one block F heavily, counting only primes `>D` other than p. At each prime of N assign the `|ν(v)|` used copies to the slots of (1), outside F first, with their common sign. The copies that must go into F are exactly those charged by (3). Thus this slot splits into three subslots of digits `ι=−1,0,1` in v, with at most `.003W` distinct primes `>D` in each nonzero subslot. Split all other slots by the same three digits, for 21 positions in all. Let `j=ν_p(v)` on X; `j=0` on Y. The extra equation `v≡±1` appends ι to each column, with the X translation adding j and the constant `4^j` handled separately. Every base color has a long subslot, and F has a long **zero-digit** subslot by restriction 3.

If the rank after subtracting ρ is three, use (4) with `θ=c/21`. On the three special subslots set `z=3` for digit zero, `3/500` otherwise, with 1 on all remaining slots. The sum of the three special prime counts is at least `.79W`; the sum for nonzero digits at most `.006W`. Thus by restrictions 2–3, summing over short slots and R costs at most

    L^[c−1 + 6θ/500 + (c+.01) log(21/c) − .79 log 3 + .006 log 500 + o(1)] / Q²,

which is `≪L^−.04` even at the lower end. Restriction 3 exploits balance: when the forbidden block holds a seventh of the primes, only six sevenths have three free digit choices, giving `3^(6/7)<√7` per prime. A raw count with 19 color options would have `19>7^(3/2)`.

Otherwise, on the long subslots ι is an affine function `λ·z+τ` of the original untranslated columns z in (6). In X with p-position column `z_p` (zero if unused), `τ=λ·z_p−j`. Since every base color occurs, τ is a digit by the last column. If `|τ|=1`, the opposite pairs force all values to equal τ, contradicting the zero digit on F. Thus τ vanishes. The three values `l_r,l_s,l_M` on the numerator positions are integers of absolute value at most one with

    l_r + l_s + 2l_M = 0.

Consequently the digits are those of a single rational `v₀∈{1,x,1/x,y,1/y}`; this holds also at p on X, since `j=λ·z_p`. There is only one long subslot per color. Thus `v/v₀` uses only short subslots and represents ±1. Unless `v=v₀` over the rationals, R divides a nonzero sum or difference of the two cleared terms; at fixed short slots only `L^o(1)` choices of R remain. The rank-two count costs `≪ L^(6+o(1))/Q²`. Hence only the five displayed words can fail to spend all seven blocks. This proves B.

## 5. Lower construction at exactly the active count

This adapts [RADIAL](../z135/RADIAL.md) §§4–6. In particular we use its normalization by tag mass, but we need both the local Poisson factor and a different collision bound. Fix `Q=T/K₀` with `K₀>1` fixed before P grows. In `Q<R≤2Q`, `R≡3 (4)`, use primes in the prime and prime-power cases; otherwise use composites. We use a subset satisfying

    g(R)≤C₀,   ω(R)≤C₀ log W,    ∑_{l|R, l>B} 1/l ≤ B^−.25,           (9)

where l denotes primes, B a sufficiently large fixed constant. Its mass under `a₀^ω(R)=H_R^u` is `≍ Q (log Q)^b`, with absolute C₀ sufficiently large. The constants can be independent of B and `K₀` in the limit. For primes this follows from PNT in the fixed class. For composites, before (9) use the squarefree divisor expansion of `a₀^ω` as in §3, with **nonnegative** coefficients `(a₀−1)^ω(d′)` on squarefree d′. For the lower bound keep odd divisors at most `√Q` and use `≫ Q/d′` multiples of each such divisor d′ in the progression. Their harmonic weight is `≫(log Q)^(a₀−1)`: take primes through `Q^ε`, then the expected log product in that Euler product is `O(ε log Q)` by Mertens, so a fixed fraction is below `√Q`. Removing primes costs `O(Q/log Q)`. Upper moments with g or with `2^ω` inserted follow by the same expansion; Markov gives the first two cuts. The weight of multiples of `l≤2Q` is `≪ Q (log Q)^b/l` by extracting l, giving the last cut.

For each R put

    n = n_R = ⌈log( Q^d/H_R ) / log 7⌉ = cW + O(log W).              (10)

All constants in `O(log W)` allow fixed `K₀` and (9). On the uniform unit-digit model take independent uniform nonzero residues of p at each odd prime l, with `p≡1 (8)`. Call l active if `l|N` on the chosen row. For `l∤R` its probability is `1/(l−1)`, otherwise zero. Choose fixed `0<δ<10^−6`, and use all trial primes

    I = (B,P^δ],   I₀=(B,exp(W²)],   I₁=I∖I₀.

Require exactly n active primes in I. Require their product at most `P^.0002` and at most `√W` of them in `I₀`. Assign each independently one of the seven colors of (6), including unused. Retain assignments with each count within `n^(2/3)` of `n/7`. The active product means the product of **all** active primes in I, not just colored nontrivially. Used primes in the two colors of a ratio form its numerator and denominator.

**Six last tags.** In each of six fixed disjoint prime intervals `(P^α,P^β]` inside `(P^.001,P^.005]`, one per nonzero color, require a further active prime. Use just the chosen one per interval, so several choices can be counted. Incorporate them in the ratios. This gives genuine reduced ratios, squarefree combined cost, and distinct roots by unique factorization. In the two-equation case require the residue conditions of (6) and `r²≢1` (precisely excluding `M≡−1`). In the three-equation case count each allowed ξ separately, with the three target residues from §3. For any one preliminary assignment and label (including ξ if needed), the sum C of `∏ 1/(l−1)` over compatible six tags **before** testing activity satisfies

    c₁ / φ(R)^d ≤ C ≪ 1/φ(R)^d                                       (11)

for some absolute `c₁>0` and large P. Indeed in two equations choose the r residue freely except for the `2^ω(R)` involutions, negligible by (9), then s and M are specified. In three all three are specified. For each of the ratios one tag can be left free and the other prescribed for a fixed target, with reciprocal masses comparable to 1 and `1/φ(R)` by Siegel–Walfisz and partial summation, since R is polylogarithmic. Give each compatible completed assignment weight `c₁/(φ(R)^d C)≤1`. Let `T_R` sum these weights with all required activations, and `T_* = ∑ T_R`.

**First moment.** Put

    A₀=∏_{l∈I}(1−1/(l−1)),   λ=∑_{l∈I}1/(l−2)=W+O_{B,δ}(1),
    p_n=A₀ λ^n/n!,     J_R=c₁ 7^n H_R/φ(R)^d ≍ 1.

The probability of an exact active set off the primes of R is `A_R ∏ 1/(l−2)` over its members, where `A_R` omits forbidden primes from `A₀`. Thus by (9) the probability of n actives is `p_n(1+O(B^−.25))`. Indeed draw n ordered primes with replacement with weights `1/(l−2)` normalized by λ, and divide the mass by `n!`. Forbidden draws cost `O((n/λ)B^−.25)`, and coincidences `O((n/λ)²/B)`. The expected log product in this sampling is `O(δ L)` by Mertens, so the product cut costs `O(δ)` in relative terms; the expected `I₀` count is `O(log W)`. The balanced assignment cut loses `o(1)` by Chebyshev. Thus (11) gives

    μ_R=𝔼 T_R = (1+O(B^−.25+δ)+o(1)) p_n J_R,
    p_n ≍_{B,δ} W^(−1/2) L^(c−1) (H_R/Q^d)^u,
    μ=𝔼 T_* ≍_{B,δ} K₀^(du−1).                                      (12)

The second line is Stirling at `cW`: `A₀≍exp(−λ)`, `c log c−c+1=h`, and the shift `n−cW=O(log W)` multiplies the local mass by `c^(−(n−cW))` up to constant factors. The last line uses (9)–(10) and (2); the implicit comparison constants are uniform in fixed `K₀` in the limit.

**Different rows of the moment (same face).** If `R≠S`, a prime can be active at both only if it divides `R−S` by the two linear forms. This excludes shared tags. For prescribed active sets and preliminary assignments bound the tag contribution by the product of the normalized factors from (11), dropping the disjointness of the tag choices after bounding the probabilities. The joint probability of the two exact counts is at most

    p_{n_R} p_{n_S} (1+O(B^−.25)) ∏_{l|R−S, l>B}(1+C₂/l).            (13)

Indeed the inactive product relative to `A₀²` costs at most this factor: at independent positions of the digit list with distinct required residues, `1−2/(l−1)≤(1−1/(l−1))²`. The losses from primes of R or S use (9). Relative to the local factor `(1−1/(l−1))²` of `A₀²`, each admissible specified single or double activation has weight `(l−1)/(l−2)² ≤ 1/(l−3)`: a double requires coincident active residues, then has probability `1/(l−1)`. Charge the preceding upper bounds on inactive losses over all primes (each bound ≥1), and use `1/(l−3)` for either activation. With k shared primes fixed, sum the remaining single primes after dropping exclusions by the elementary symmetric bound with sum `λ+O(1/B)` and counts `n_R−k,n_S−k`. Relative to the two factorial weights the loss is at most `(1+O(1/B)) C^k` since both `n/λ` are bounded. Sum the shared primes by expanding the displayed product with a sufficiently large `C₂`.

The mean **excess over one** of the product in (13) on distinct shifts, weighted by `H_R^u H_S^u`, is `O(1/B)+o(1)`. Expand over squarefree `d′|R−S`; terms `d′>√Q` cost `Q^(−1/2+o(1))` uniformly by divisor bounds. For each R and smaller d′, the mass fraction in `S≡R mod d′` is `≪ C^ω(d′)/d′`: for primes use Brun–Titchmarsh; for composites put `g′=(R,d′)` and apply Shiu to `a₀^ω(S/g′)` in the unit class modulo `d′/g′`, using `a₀^ω(S)≤a₀^ω(g′)a₀^ω(S/g′)` and `d′/g′≤(Q/g′)^.5`. The remaining Euler product excess is `O(∑_{l>B} l^−2)`. For weighting the excess by the actual `p_n J_R` instead, the comparison costs an absolute constant in the limit: in Stirling in (12) the `B,δ` factor `exp((c−1)(λ−W)) A₀ exp(λ)` is common to all shifts up to `1+o(1)`, and rounding (10) and (9) cost only absolute constants. Consequently

    ∑_{R≠S} 𝔼(T_R T_S) ≤ (1+O(B^−.25+δ)+o(1)) μ².                 (14)

## 6. Same shift and transfer

Two completed assignments counted at one R have the **same** n active primes in I. At each active prime write the pair of its color vectors, using (6) at `d=2` and signed coordinate axes and zero at `d=3`, with no X translation since we never use p in the lower construction. Include tag primes similarly (zero on an unused side). Let m be the dimension over the rationals of the span of the paired columns **outside** `I₀`, hence from `I₁` and the tags. Each projection has rank d by the tags. There are only boundedly many possible spans. The two sets of congruences are the `2d` rows of this matrix with their respective short contributions restored.

**Cost per pattern.** We can bound the prime reciprocal sums, for fixed colors, by the active weight `O(p_n)` summed over short/long positions, times a bounded factor for tags and a saving of `Q^(−m+o(1))` from m pivots. To be precise, order the n prime positions and divide by `n!`; mark j of them in `I₀` (`j≤√W`), with at most `binom(n,j)` choices. The two tags per interval are either the same prime or distinct; encode this first. Drop product restrictions. For each fixed pattern choose m independent columns outside `I₀`, depending only on the pattern. Given the remaining primes, a nonzero minor restricts these pivots to `O(1)^ω(R)` tuples of unit classes, just **one** if the minor is unimodular. Each pivot then costs `≪1/φ(R)` relative to its unrestricted interval sum. For a tag this is Brun–Titchmarsh and partial summation; for an `I₁` pivot the reciprocal sum in the class is `≪W/φ(R)` by the same estimate, against unrestricted `λ₁=∑_{l∈I₁}1/(l−2)∼W`. Distinctness of the primes can now be dropped in upper bounds, keeping the original product weights. Thus summing the position weights uses just

    A_R/n! · ∑_j binom(n,j) (λ−λ₁)^j λ₁^(n−j) ≪ p_n.

When counting patterns we may charge `exp(o(W))` for extra choices on `I₀` in power-saving estimates, **not** in the generic full-rank estimate. There are `H_R²` choices for the ordered signs ξ in three equations (one in two).

**Full rank.** If no tags are shared the twelve tags alone give a unimodular pivot set. More generally, if all 49 color pairs occur in `I₁`, we can use a unimodular minor: take a basis among the six colors on each side paired with zero. Thus their contribution to `𝔼 T_R²` is

    ≪ p_n 49^n H_R² / φ(R)^(2d) ≪ p_n

by (9)–(10). If a pair is missing, the bound `49·48^(n−j) 49^j` on colorings absorbs the `Q^o(1)` loss for a general minor by a fixed power of L.

**Intermediate rank.** Let `m=d+i` with `0<i<d`. At fixed first vector, the allowed second vector lies in a fixed coset of an i-dimensional subspace (the kernel of projection onto the first component). Partition the seven second colors into their cosets, of sizes `m_t`. By balance, the number of ordered colorings at the prescribed span is at most

    7^n exp( (n/7) ∑_t m_t log m_t + o(W) ).                         (15)

Indeed the first coloring picks the second coset at each long position. Each coset must occur `m_t n/7+O(n^(2/3)+j)` times or there are no balanced choices. Thus no extra choice of those positions is charged. In every case

    ∑ m_t log m_t < (7i/d) log 7.

For `d=2,i=1` a line contains at most three points in (6). The zero coset has odd size and nonzero sizes occur in symmetric pairs; the maximum is at most `6 log 3` (compare `3 log 3+4 log 2`). The crude count of `1+9+9=19` possible pairs on some spans would **not** suffice. For `d=3,i=1` an axis gives `3 log 3`, a line parallel to a difference of distinct nonopposite axis points gives at most `4 log 2`, all other fibers are singletons. For `d=3,i=2` the zero coset has at most five points, nonzero cosets at most three, again paired; the maximum is at most `5 log 5`. By (10), (15) therefore saves a power of L against `7^n Q^i`. With the pivot bound and `H_R²=L^o(1)` the contribution is `o(p_n)`.

**Rank d.** The span is the graph of an invertible linear map. All six tags must be shared (a nonzero pair with zero on one side is impossible), and each has a prescribed color on both sides, so this is the identity. Thus the large colors agree. If all small colors agree too, the entire label is determined, including ξ by r; the sum of squared weights is at most `μ_R`.

Otherwise some color vector differs at a prime in `I₀`. The difference of the two monomial systems gives a rational that is **not** one, by unique factorization at that prime; square the equation in the three-row case to cancel any two choices of ξ. It equals one mod R. The cleared nonzero difference H depends only on small primes and their colors, with `log(2|H|)≪W^(5/2)` by the small-count cap. Fix these before choosing R. The number of possible R is at most

    (2Q)^.8 ∏_{l|H} (1−l^−.8)^−1 ≤ Q^.8 L^o(1),

since `∑_{l|H} l^−.8 ≪ 1+(log(2|H|))^.2` by splitting at `log(2|H|)`. For each such R still use d large pivots. Group by `n=O(W)` first, allowing `O(W)` possible counts. Summing all other positions as in the pattern bound then costs at most

    Q^(.8−d+o(1)) · L^(−h+o(1)) · L^(dh+o(1)) = o(1)

in total: `p_n=L^(−h+o(1))`, `7^n=L^(dh+o(1))` and at most `7^j=L^o(1)` extra small colorings. All estimates are uniform in the small choices, so their original factorial and interval weights still apply. Consequently

    ∑_R 𝔼 T_R² ≪_{B,δ} μ + o(1).                                      (16)

**Transfer to prime inputs.** We detail why imposing the exact active count through a *fixed power* of P loses neither a log power nor the small relative variance in (14). Expand the first and second moments of the statistic, prescribing the active sets, colors and tags as unordered sets and individual tag choices. Incompatible prescriptions contribute zero. A specified active prime for one shift in I either forces or precludes activation for the other; enforce the other set there too. Positive activations give one unit class per prime. Exactness then asks for the avoidance at each remaining prime in I of at most two unit classes. The tag tests are separate from I, and require only positive activation. The product modulus of all the positive tests, including `p≡1 (8)`, is at most

    8 P^(2·(.0002+6·.005)) < P^.07.

Apply the classical fundamental lemma of sieve with sifting limit `P^δ` and level `P^.05` to the remaining primes, local densities `0,1/(l−1),2/(l−1)`. It gives upper and lower divisor weights bounded in absolute value by 1, supported at this level, whose model sums are the product of the survival probabilities times `1+O(ε(δ))`, with `ε(δ)→0` as `δ→0`. The dimension-two product condition holds uniformly by Mertens since `B>5`. The weights may depend on the prescription; they are used **before** averaging over actual primes.

Each expanded test is now a single reduced class of modulus `m≤P^.2` after splitting the forbidden classes. Its normalized prime main term is exactly the digit mass by CRT and the prime normalization in `1 mod 8`. For each modulus the absolute multiplicity is `≤L^C C^ω(m)` with C fixed: there are only log-power many shifts and ξ labels, and each odd prime of the modulus has boundedly many statuses (active in the first or second set or both, assigned colors, tags, or one sieve position with a choice of forbidden class). There are no unspecified trial primes in a modulus. For the maximum progression error `E_m` on `(P,2P]`, Bombieri–Vinogradov gives `∑_{m≤P^.2} E_m ≪_J P/L^J` for every fixed J. Also `E_m≪PL/m`, so `∑ C^(2ω(m)) E_m ≪ PL^C′` by the Euler product for a fixed C′. Cauchy absorbs the multiplicities with error `o(P/L)`. This proves that each moment transfers up to relative `O(ε(δ))+o(1)` and additive `o(1)`. No conditional distribution at an already prescribed p is used.

By (12), (14), (16) and the second moment inequality, the prime miss fraction is at most

    O(δ+B^−.25+ε(δ)) + O_{B,δ}(K₀^(1−du)) + o(1).

Choose δ small, B large, then `K₀` large. This proves the lower half of A.

## 7. Prescribed-prime test and gap

**Valuation test at one p (elementary).** One can instead start with *any* oriented words `x≡σ, y≡−σ` with `B(x),B(y)|Z`, `x≠1` over the rationals. For them to arise as `x=r/s, y=rs/M`, first ignore genuineness and whether M already pays. The minimum budget in the divisibility order is

    lcm(B(x),B(y)) · ∏_{|i|>|j|, i≢j (2)} q,

where `i=ν_q(x), j=ν_q(y)` at each prime q of Z. In particular with squarefree Z the condition is precisely that the x support be contained in the y support. This test takes the two signs asymmetrically even though either can be the paying sign.

Indeed putting `t=ν_q(rs)`, the three exponents must be `(t+i)/2, (t−i)/2, t−j` respectively. The cost at q is `max(|t|,|i|)+|t−j|` with `t≡i (2)`. For `|j|≥|i|` take t of size `|i|` towards j; otherwise take the nearest t to j of the required parity. These attain the minima above, and all choices give `r²/M=xy≡−1`. At actual valuation z of Z all feasible t form a step-two interval cut out by

    |i|+|t−j| ≤ z,        |j| ≤ z,        |2t−j| ≤ z.

To require genuine r,s, guess one prime witnessing each of the four strict signs of their exponents, allowing repetitions. This only intersects the intervals with half-lines. After each guess admitting nonempty intervals, take their lower endpoints. If these give `M≡−1` and this shortcut is forbidden, an alternative exists **iff** some non-singleton interval has `q²≢1 mod R`: one step there suffices and otherwise every change preserves M's residue. Thus at fixed words no enumeration of all possible reserves or of all prime powers of Z is needed. This is a recognition rule, not a way to produce the initial negative word.

**Gap.**

To complete (1) after fixing r,s, the actual remainder for M is `Z/(B(r)B(s))`. At minus `r/s` already pays without that completion, so A does not give a cutoff for bare minus pairs. If `M≡−1`, the selected reserve is already a payment. In B with the plus sign this is impossible, as is every repair discarding the reserve. But B only constrains a pair **if found**. Moreover requiring `R/T→∞` cannot be universal by A, and the rank and active-prime estimates do not force even one suitable small-row factorization at an input specified in advance. In particular nothing here eliminates the possibility of simultaneous misses on both faces at infinitely many large p, or proves that possibility.
