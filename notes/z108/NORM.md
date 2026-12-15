## §0
Result: Fix any sufficiently large prime ℓ≡7 mod 12. Under Schinzel H, at least nonresidue ℓ, the smaller of the two actual paid values on the entire signed selection has unbounded minimum, even with both paired norms present and a signed payment guaranteed. Label: CONDITIONAL on Schinzel H (also Dirichlet and quadratic reciprocity); digit estimates PROVED, finite checks EVIDENCE
Scope: Ordinary primes, both primitive roots. The prime ℓ and its limiting digit are chosen **before** the bound. This rules out a bound depending only on ℓ, not the unrestricted signed selection or ES. No assumption of full Type II failure; no counterexample to ES.
Result (R2): Without the prescribed late offset of §5, a quadratic substitution into the same branch forces an actual moving payment identically. Under H the two factors of W can both be prime, the N row pays at a moving prime j and the other two rows fail at both primes. Label: PROVED (polynomial identities and construction relative to the elementary inputs in §8); CONDITIONAL on Schinzel H (simultaneous prime specializations); finite check EVIDENCE
Scope (R2): An infinite integer subfamily inside each indicated progression, not the whole progression. Separately §11 forces such a moving-prime hit with the four indicated Type II misses on relative density one in each fixed admissible AP. Label: PROVED relative to Bombieri–Vinogradov, PNT/Mertens in fixed progressions and QR. No claim of full Type II failure or full scaled-frame failure.
Review: cross-model `data/z108/xreview/REVIEW_NORM_OPUS.md` (3a540d3f5 on c43b877a3, R2 addendum 4a780cb8d on 28d02174b; ACCEPT at the stated labels).
Triage: BARRIER-SCOPED
STATUS delta: none

# A surviving label but no bounded arm

## 1. Target and result

Use [z102 ROTATE](../z102/ROTATE.md) §§1,11–13. At a hard prime p, let ℓ be the least positive quadratic nonresidue and χ the Legendre symbol mod p. Take **both** roots `0<U<p` of `U²≡−5ℓ² mod p` prime to ℓ. Use ℓ and every negative prime (χ=−1) in the eight absolute labels `|2ℓ+bU|`, `b=±1,±3`, as the selection Q. A signed payment means

    p+s=4qW,       s | 4qr+1,       rv=W²,       q∈Q,               (1)

all entries positive. The congruence is equivalent to `s|p²+4qv` since `4qW≡p mod s`. We seek actual divisibility, not a prime-count or character test. The usual search takes `s<p`. Write `r=f a², v=f A²` with f squarefree; then `W=f a A`, and `D=qf` is a common factor. More generally the Type I data

    p+s=4AaD,     s | 4a²D+1,     e=(4a²D+1)/s,    z=Ae−a         (2)

pay with denominators `AaD, AzD, pazD`: indeed `sz=A+pa` and `4AazD=p(a+z)+A`. Conversely a q dividing D in (2) gives (1).

**Theorem.** For every sufficiently large prime `ℓ≡7 mod 12` there is a fixed nonsquare unit θ in the ℓ-adic integers with the following property. For every integer `K≥1`, assuming H there are infinitely many primes `p≡1 mod 840` of least nonresidue ℓ, even `p≡θ mod ℓ^K`, such that:

1. Both roots are primitive. Every `q∈Q` other than ℓ satisfies `q≫_ℓ p` and **never pays**, with no bound on s or either arm. There is a payment at ℓ with `s<p`, but **every** payment has `s>K`, `r>K`, `v>K`.
2. All three rows of z102 §12 fail at every label for `1≤j≤K`, and at every non-ℓ label for **all** `j≥1` (even without `4qj²<p`). This tests all divisors, including multiplicities and the entire large private factors. At any `p/4<X≤p` divisible by a non-ℓ label, **all** tests (3) below fail, even if the label need not divide both arms. The stronger small-value and small-offset exclusions in §§3–4 are simultaneous.
3. With `p=4M+1`, both `M+1` and `3M+1` are primes `1 mod 3`. In particular the paired construction gives `i+j=M`, `0<i≤j`, `c²=p+12ij`. Nevertheless **no** data (2) with any `q∈Q` dividing D can have `b²+Dt²=3s`, for any integers b,t. Without requiring such a q, there are still no scaled data at `L=3` with `|b|,|t|≤K`, `(t,s)=1`.

The dependence `q≫_ℓ p` means a **positive constant times p**, not `q>p`. All q are units mod p. Large q are excluded using the entire quadratic specialization defining both roots, not by dropping them, assigning them a random class or supposing their prime factors shared. The order of quantifiers differs from z102 §§8–10 (specified near trials and bounded pooling, ℓ chosen last); here the actual paid values themselves have no fixed bound at fixed ℓ. The conclusion forces neither the nonexistence of a paid row nor a long initial gap if q may be chosen arbitrarily outside Q and its value is not charged.

## 2. Choose the digit once

Use the formal unit profile P equal to θ at ℓ and **1 at every other prime**. Congruences for P are read by CRT. The construction below needs only finitely many of them at any one time. The idea is related to the uncovered profiles in `FRONTIER.md` §7 (z66, Elsholtz–Tao counting); we give the estimates and the actual-integer transfer needed here. In particular we do not infer payment failure from a formal miss alone.

For `m=ℓ^a`, `a≥1`, consider two lists of positive integers, with no primitivity hypothesis:

    I:   4d x j y=m(j+y)+x;
    II:  m=4f x y−k,      hk=x+y.

Their sizes are `≪_ε m^{2/3+ε}` and `≪_ε m^{2/5+ε}`, respectively. Indeed in I order `j≤y` by symmetry; `d x j ≪ m` by dividing by y and absorbing x. Two of d,x,j have product `≪m^{2/3}`. Given d,j, `u=4d x j−m` divides `m(4d j²+1)` since `uy=mj+x` gives `u(4d j y−1)=m(4d j²+1)`; given x,j it divides `mj+x`; given d,x use `(4d x j−m)(4d x y−m)=m²+4d x²`. Each choice costs only the ordinary divisor bound. For II take `x≤y`, so `fxy≪m`, `fxhk≪m`. If `k≤m^{2/5}`, k alone leaves only divisor choices in `m+k`. Otherwise two of f,x,h have product `≪m^{2/5}`. Given f,x use `k|m+4f x²`; given x,h use `4fhx−1|mh+x`; given f,h use `(4fhx−1)(4fhy−1)=4fh²m+1`. Summing the pair counts costs at most logarithms beyond the stated powers before divisor losses.

Avoid the following classes of θ for **every** a. Use both orderings of the symmetric letters throughout, ignoring fractions with nonunit denominators. In the first line `s₀=4fhx−1`.

|source|forbidden θ|modulus|
|---|---|---|
|II|`−s₀`|`ℓ^{ceil(a/2)}`|
|I|`−4d j²`, `−1/(4d j²)`, `−y/j`|`ℓ^a`|

The total Haar measure is bounded by a constant times `∑_{a≥1}(ℓ^{a(2/5+ε)−ceil(a/2)}+ℓ^{a(−1/3+ε)})=o(1)` as ℓ tends to infinity, say `ε=1/40`. Thus there is a nonsquare unit θ outside this list, even after deleting all rational values. In particular no valuation at θ of the linear shifts used below is infinite. This needs no effectivity assertion for a particular ℓ.

**Why not θ=−1?** Even with ℓ fixed first, the involution can buy a false simplification. At any `ℓ≡3 mod 4` and that profile, `s=2ℓ+1`, `r=ℓ+1` have `s²=4ℓr+1`. In fact `(p+s)/(4ℓ)` is divisible by `(ℓ+1)/2` on the indicated finite digits: use `p≡−1 mod ℓ` and `p≡1 mod 2(ℓ+1)`. Since `4|ℓ+1`, this pays `r|W²`. A test of only square r would miss this reason to change the digit.

## 3. Small values with complete factorizations

Fix a finite range `1≤n≤B`, write `n=d j²` with d squarefree, and set

    h₀=4dj,     C=1+4n,     N=p²+4n,     A=p+4n,     B'=4np+1.

Take p large and matching P at all the finitely many digits used below. Ask for the following prime cofactors (§5 supplies them):

* For `ℓ|d`, `N/C` is prime.
* For A and B' remove the part of C prime to ℓ and the exact power of ℓ in the polynomial evaluated at P; the remaining cofactor is prime. These are integers by the imposed digits.

**Claim.** None of the following positive divisors exists:

|number|divisor class modulo `h₀`|
|---|---|
|C or N|`−p`|
|A|`−1` or `−p`|
|B'|`−1`|

First, every prime divisor of C or N has quadratic character `χ_{−4d}=+1` by the displayed square congruences, since p is prime larger than B. Thus a divisor in class `−1` is impossible; so is `−p` if `ℓ∤d`, since then p is 1 mod `4d`. Suppose that `ℓ|d` and `s|C` has class `−p`. Write `n=m f h²` with `m=ℓ^a`, `ℓ∤fh`, f squarefree. Then `a` is odd and `h₀=4fhℓ^{(a+1)/2}`. Both s and `C/s` are `−1 mod 4fh`, hence

    (4fhx−1)(4fhy−1)=1+4mfh².

This is exactly II with `k=(x+y)/h`, and `s≡−θ mod ℓ^{(a+1)/2}` contradicts §2. For N the target is preserved by complementation, so one of the two divisors avoids the prime cofactor and divides C. This uses the private prime even if it is much larger than the tested modulus.

At A the two targets interchange under complementation, and at B' the sole target is preserved. Thus again one side must use only the fixed factors. Without a factor ℓ on that side this was disposed of at C. Otherwise let this side be `m t`, `m=ℓ^a`, `t|C`. Necessarily `ℓ∤n` and `mt≡−1 mod h₀`. Put `u=C/t`; then `u≡−m mod h₀`. Hence `u=4d j x−m` with x positive, and `y=(m j+x)/u` is integral by `xC−ju=mj+x`. This gives I and `θ≡−4d j²` or `−1/(4d j²) mod m`, again forbidden. This proves the claim without any squarefreeness restriction on the actual polynomial values.

In particular no reflected mark with `X=(p+s)/4`, `ρσ=X²`, `s|4ρ+1` can have `min(ρ,σ)≤B`: take `n=ρ` in C or `n=σ` in N; `n|X²` gives `dj|X`. Taking `B≥ℓ K²` handles both (1) at ℓ with either arm ≤K and all three §12 rows there. This is stronger than excluding only the initial terms of the two progressions.

## 4. Small offsets and bounded scaled frames

We can simultaneously forbid **all** `s≤S`, `s≡3 mod 4`, at

    X=(p+s)/4,       R|X²,       s|4R+p^b,      b=0,1,2.           (3)

Here S is any fixed positive integer. Put `c=(s+1)/4`, `D_s=c_{ℓ'} ℓ^{v_ℓ(θ+s)}` with the first factor the part of c prime to ℓ. Require `X/D_s` prime by §5. Choose B in §3 at least `max_s D_s²` as well. Complementing R in `X²` sends b to `2−b`, so we may assume that the new large prime occurs at most once in R. If absent, (3) contradicts §3 at `n=R`. If present once, write `R/X=U/V` reduced, so `UV|D_s`; the required congruence is one of

    s | U+V,    s | pU+V,    s | U+pV.

If `ℓ∤s` they all give `s|U+V`. This is impossible for `UV|c` by `U+V≤c+1<s`. Otherwise after a swap `U=m U₀`, `m=ℓ^a>1`, `U₀V|c`. Then `θ≡−s mod m`, `c=f U₀ V`, `s=4f U₀ V−1`, and `s|m+4f V²` by multiplying `mU₀+V` by `4fV`. Write `k=(m+4f V²)/s`. Taking `x=V`, `y=U₀k−V>0`, `h=U₀` gives II with `s₀=s`, a contradiction.

If `ℓ|s`, then `D_s=c`, `s=m t`, `m=ℓ^a` the full ℓ-part. Again `s|U+V` is impossible. In the other two cases `t|U+V`; write `c=dUV`, `x=(U+V)/t`. Since `4dUV=mt+1`, this gives I with `(j,y)=(U,V)` in one order. The congruence modulo m forbids θ by §2. This proves (3).

**Scaled extension.** Use the [ScaledFrame](https://github.com/cktang88/erdos-strauss-conjecture/blob/0b5819dc/research/ScaledFrame.md) requirement `b²+Dt²=3s`, `(t,s)=1` on (2). For each `1≤b≤K`, require `3p+b²` prime after removing a fixed factor `H_b` given by the full prescribed parts at primes dividing `3+b²` and at ℓ. This factor is finite: the ℓ-part is trivial since `(-3/ℓ)=1` but θ is nonsquare. The other parts are as in `3+b²`. One may take absolute values and ignore `t=0` or `b=0`, since `s≡3 mod 4` and `s|(2ab)²−t²` (by (2)) with `(t,s)=1`.

Now `3p+b²=(12Aa−t²)D`. If `D|H_b` then `s≤K²(1+H_b)` for `t≤K`, excluded by first choosing S this large and at least K, since `R=a²D` works in (3). Otherwise `D≫_K p`, whence a and A are bounded and `s≥D/3`. Thus `2ab=t` by divisibility and size. Then `s=b²(1+4a²D)/3` yields `b²|3`, so `b=1`. This gives `(3p+1)/4=a(3A−a)D`, impossible for a prime left side and large D since `a(3A−a)=1` has no positive solution. No claim is made for growing b or t at unrestricted D.

## 5. Realizing the same digit, both roots and all private factors

Here are the simultaneous H details. The order is θ, K, the bounds S then B, then the prime-polynomial list. In addition to p and the previous cofactors require `(3p+1)/4` prime (`(p+3)/4` is already there at s=3, increasing S if necessary). Its prescribed parts are exactly 4: away from ℓ use `P=1`, at ℓ use `(-3/ℓ)=1`. We also want the signed labels themselves prime after fixed parts.

Choose a finite set of primes containing 2,3,5,ℓ, all primes up to the bounds above and up to the sum of degrees of the proposed polynomials (at most four per polynomial), and the primes of all prescribed factors. Include all primes through `4ℓ+3` as well. This suffices for the least nonresidue assertion: all primes below ℓ will be squares mod p by reciprocity and the 2-supplement, and ℓ will be a nonsquare. Take local p-digits P there to sufficiently high precision, including `p≡θ mod ℓ^K`. Use a second integer variable V with the following local values:

* `V=1` at 2 and 5, and `V=0` at other primes except ℓ;
* at ℓ take a unit different from `±θ mod ℓ`.

We intend the roots `(p±V)/2`. At every prescribed prime `V²+20ℓ²` is a unit. The labels `2ℓ+b(p±V)/2` are units at ℓ. At 2,5 their local values are `2ℓ` or `2ℓ+b`; elsewhere outside ℓ they are `(4ℓ+b)/2`, all nonzero. Divide each label by its **full** prescribed part, with eventual sign chosen positive. The parts are bounded in terms of ℓ alone. This is why the lower bound on q is uniform in K.

**Ensure a genuine late payment.** Choose a prime `s_*` arbitrarily large, `s_*≡−θ mod ℓ`, `s_*≡3 mod 4`. Then `(-4ℓ/s_*)=(s_*/ℓ)=+1` by reciprocity and `ℓ≡3 mod 4`. Choose by Dirichlet an even larger prime a in a root class `4ℓ a²≡−1 mod s_*`. Add a, outside the previous set, to the prescribed primes with `p≡−s_*`, `V≡0 mod a`; this overrides the generic digit there. Indeed we can first take `s_*` so large that no undivided polynomial above (including labels) vanishes at `p=−s_*, V=0`, then take a larger than all the absolute numerators and denominators there and than `s_*`. So this changes none of the prescribed parts. It gives `4ℓ a | p+s_*` and `s_*|4ℓ a²+1`, hence (1) with `r=a²` once `p>s_*`. All earlier finite congruences are retained. The infinitely many p are **soluble**, not candidate counterexamples.

Let T be the final prime set. Choose a product J of sufficiently high powers of T, allowing for the denominators and the divided factors (one extra digit at 2 for the roots). Use Dirichlet to choose an arbitrarily large prime F outside T with

    F≡(V²+20ℓ²)/p mod J

in the prescribed digits. Then `F≡1 mod 4` and `1 mod 5`. Thus `−20ℓ²` is square mod F. By CRT take `V₀` with the prescribed residues modulo J and `V₀²≡−20ℓ² mod F`. Use

    V=V₀+FJ t,        p=(V²+20ℓ²)/F.

This gives integral polynomials after all divisions, units at T. In particular the N cofactors in §3 are exact since `ℓ|d` implies `ℓ∤C`, and outside ℓ the formal value of N is C. For A, B' and the linear polynomials of §4 the exact valuations are likewise the prescribed ones. The eventual roots are in `(0,p)`, primitive at ℓ and distinct.

All affine positive shifts or positive multiples plus constants of p here, and p itself, are irreducible quadratics by strict positivity on real V. Each N is an irreducible quartic: after clearing F it reads `(V²+20ℓ²)²+4nF²`. A monic even quartic of this form with a rational quadratic factor either factors in `V²` (impossible by negative discriminant), or has square constant by comparing odd coefficients; there is no real root. But `z²=(20ℓ²)²+4nF²` would force `z≡±20ℓ² mod F²` while `z=O_{B,ℓ}(F)`, impossible for sufficiently large F. The labels, after scaling, have discriminant `F²−16ℓF/b−80ℓ²`, not square for large F: after multiplying by `b²` this is `(bF−8ℓ)²−(64+80b²)ℓ²`, strictly between consecutive squares. Translation and scaling preserve irreducibility.

Outside T and F the leading coefficients are units (all primes of the small multipliers were included). At F the polynomial p becomes affine with nonzero slope `2V₀J`; V becomes constant. Thus every polynomial remains nonzero there too. The degree bound handles all primes outside T. There is no fixed prime divisor of the product. Drop duplicates if needed and apply **Schinzel H** once to the whole list. This is the only conjectural input.

## 6. The large labels and the paired norm

For `α=U/ℓ mod p`, `α²=−5`, and `h=√(4+5b²)=3` or 7, one has `(2+bα+h)²=2(2+h)(2+bα)`. The factor `2(2+h)` is 10 or 18, a square mod p by the prescribed small primes. Thus every whole label has character −1; all removed prime factors have character +1 by reciprocity. The remaining prime is negative and `≫_ℓ p` since `V=O(√p)` for fixed F. No label is zero mod p by its norm. This exhausts Q.

**Even one-sided occurrences.** A short payment at any of these large primes would already violate z102 §2 (4), `q≪ℓ^{1/2}p^{7/8}`. Here is a stronger argument independent of that estimate. Let `p/4<X≤p` be divisible by such q, so `X=qJ₀` with `J₀` bounded in terms of ℓ alone. Put `s=4X−p`. For (3), by complementation it suffices to take `R=q^i R₀`, `i=0,1`, `R₀|J₀²`. Since `4qJ₀≡p mod s` and `gcd(s,qJ₀)=1`, one needs s dividing a member of the corresponding list:

    i=0:    4R₀+1,  4R₀+p,  4R₀+p²;
    i=1:    R₀p+J₀,  R₀+J₀,  R₀+J₀p.

But s is a nonconstant polynomial in V with a nonzero linear term, of degree at most two, even if the leading p-term cancels. It is coprime over the rationals to every listed polynomial. Indeed the nonconstant ones are irreducible by §5 (take F sufficiently large also for the finitely many `R₀` here; the bound on `J₀` can be fixed before F since `q/p` tends to `|b|` divided by twice the removed part). The quadratics in the list have no linear V-term. Coprimality after the affine substitution for V implies that the gcd of integer values divides a fixed nonzero integer by polynomial Bézout. Since `|s|→∞`, all these tests fail. This uses all possible positions of the large prime, not just its minimum valuation across two arms.

To cover (2) at arbitrary s, we can always put the smaller of a,z first, retaining D and A: `s'=4AzD−p` satisfies `s'e=4z²D+1` by (2). In detail, write `(a,z)=g(u,w)` meaning `a=gu,z=gw` with coprime u,w, ordered `u≤w` after swapping. Then `g|A`, `A=gh`, and `4g²hDuw=p(u+w)+h`. If `p|h`, division by p contradicts `4g²(h/p)Duw>u+w+h/p`. Hence `h|u+w`, so `4g²hDu≤2p+2`. If the smaller first denominator `g²hDu` were `≥p/2`, equality is forced since `p≡1 mod 4`. This requires `u=w=1`, `h=2`, impossible since `8g²D≠2p+2` mod 8. Thus the smaller offset is short. For `q=ℓ`, the scaled identity at `L=3` would give `b²≡−3p mod ℓ`, impossible. These arguments do not require a fixed t or `D=q`.

For z102 §12 at a large q, an A target would give `p+4qj²=(4qj u−1)v`, so `p=4qj(uv−j)−v` with `uv−j>0`. For B' both divisors are `−1 mod 4qj`, giving `p=4q uv−(u+v)/j`. In both cases `p=4qxy−k` with `k>0` dividing `x+y`: take `(x,y,k)=(j,uv−j,v)` or `(u,v,(u+v)/j)`. Then `X=qxy≤p/2` and `R=q x²` give (3) at `s=k`, `b=1`, impossible. The N target gives a payment as in z102 §12 (take either divisor and `v=j²`, since `j|W`); hence is excluded as well.

**Paired input.** See [PairedNorm](https://github.com/cktang88/erdos-strauss-conjecture/blob/0b5819dc/research/PairedNorm.md) at the same snapshot. Here `X=M+1` and `Y=3M+1` are odd primes `1 mod 3`. Thus the first offset fails and Y has no divisor `2 mod 3`. These are the confinement conditions sufficient for the paired square, **not** the two hypotheses of `PairedNorm`: in particular we do not assert `¬ScaledFrame.At p 3 2`. The signed and bounded exclusions in §1 do not cover unrestricted b at other labels. Each prime is represented by `x²+3y²`: use a root of −3 and collide two points of `[0,⌊√X⌋]²` modulo X under that slope; the nonzero norm of the difference is a multiple of X below `4X`, cannot be `2X` mod 3, and for `3X` divide the first coordinate by 3 and interchange. Similarly for Y. Multiplication gives `c²+3D₀²=XY=3M²+p`. Then `|D₀|<M` by `XY<3(M+1)²` and nonsquareness of p; the equation modulo 4 forces `D₀` even. Taking `(M±|D₀|)/2` gives the asserted split, with no choice of signs left out of the exclusion. In particular an unbounded successful signed search cannot be replaced by a bounded arm or signed `L=3` completion just by choosing a different split.

## 7. Self-check and limits

```
(ulimit -v 500000; timeout 12 uv run --offline --no-project python -B scripts/z108_norm.py)
```

Python integer and Fraction checks (one engine, **EVIDENCE**). Using only the fixed parts and testing the possible private-prime exponents, the finite digits `(ℓ,θ)=(103,3)` pass the exclusions through `B=2048,S=63`; no assertion that the rational value 3 works at all depths or that the H specializations are small. Conversely the involution problem of §2 is real: `p=7029961`, `ℓ=19`, `X=(p+3)/4=1757491` and `(3p+1)/4=5272471` prime. Here `s=39, W=92500, r=20` give `(1757500,317007305000,481848430457320)`. This is a true paid row missed by rejecting its nonsquare r in advance.

|`data/z58/screens`|Scope / test|
|---|---|
|F1 odd squares|No negative unit prime exists on an odd square. The nonsquare θ and the actual negative labels are essential.|
|F2 numerator 8|All offsets, the decoder and the I/II lists use 4. No inference for 8/131 or 8/241. The 4 hard primes of the 12 R₈ controls pass the §6 label-character calculation, not a C-even claim.|
|F3 composites|None of the 285 composites is in scope. The specialization requires a prime, not a Jacobi substitute at 4545.|
|F4 restricted zeros|The same label-character check passes all 9/14 hard star and 20/38 hard G-star controls. The guaranteed solution in §5 is Type I, not an asserted hit on either restricted line.|

**FRONTIER §§3–4.** B1: H is used for a method obstruction, not an unconditional existence inference. B2: the tied divisors are tested in the full classes, not just their signs. B3,B6: no average over p; the covering estimates are on θ only. B4: no assumptions about random or shared factors. B5: F1. No signed denominators, weak-arithmetic deduction, or inference from a bounded cap. The next positive target would need a way to select an **unbounded** arm at a single negative prime when all rotated primes are linearly large, or to exploit the extra condition of *full* Type II failure. Even knowing that the two paired norms split and allowing all of their representations does not give a bounded prescription of the kind excluded here.

## 8. R2: a moving payment inside the unpatched progression

**Positive result.** Omit the entire `s_*` paragraph of §5. In choosing T there include all primes up to **twice** the old sum-of-degrees bound plus 100. Keep the resulting progression `V≡V₀ mod FJ`, with F as large as required there and `F>16ℓ`. For every such choice we can construct a quadratic progression of V **inside it** on which the following holds.

* For **every** sufficiently large integer parameter, `p=(V²+20ℓ²)/F` pays by (1) at ℓ, with `0<s<p`, `W=aA`, `r=a²`, `v=A²`. All four of `s,W,r,v` are comparable to p. This is an integer identity, without primality or H. Here and below comparison constants may depend on the progression.
* **Assuming H**, infinitely many of these p satisfy all conclusions of §1, now with **a,A themselves distinct primes**, both comparable to `√p`. The §12 row of z102 at `q=ℓ, j=A` has `4ℓj²<p` and exactly two complementary N divisors in class. The other two rows miss at **both** `j=a,A` (without a size cutoff). At this paid s both direct Type II tests in §10 also miss, and the reflected mark is unique.

In particular the working j is a growing prime of W, not just a prime selected from an unrelated norm. There is no prescribed hit at a fixed offset. The auxiliary reciprocal `e` is fixed in each family, but can be taken arbitrarily large **after** the original progression is fixed. The two auxiliary primes below are used to make the quadratic substitution integral and preserve prime admissibility. We do not find the substitution for an arbitrary already given V.

**Identity.** Write `C=20ℓ²`. Choose a large prime e and set t equal to twice a still larger prime as below. Define

    H₀=e²C+eF,       V=(y²+H₀−t²)/(2et),     p=(V²+C)/F,
    a=(eV+t+y)/(2eℓ),     z=(eV+t−y)/(2F),    A=(a+z)/e.         (4)

The point is to complete the square **before** asking for the other factor:

    (eV+t)²−y²=eF(pe+1),           4ℓ a z=pe+1.

Once (4) is integral this gives `s=4ℓaA−p=(4ℓa²+1)/e` and the denominators of (2) with `D=ℓ`. All entries are eventually positive. As y tends to infinity, `a/V→1/(2ℓ)`, `z/V→e/(2F)`, so `s/p→F/(eℓ)` and `4ℓA²/p→(ℓ/F)(1+F/(eℓ))²`. Both are strictly less than 1 for large e. The auxiliary square in (4) is forced on a full quadratic sequence; we do **not** solve `y²=(eV+t)²−eF(pe+1)` by assuming a factorization at the input.

**Local construction (Dirichlet and quadratic reciprocity).** Denote the prime-polynomial list in V after removing the fixed parts in §5 by `R_i(V)`; these are the rational polynomials whose values we wanted prime, including p. Write `D₀` for the degree sum. They are units on the prescribed digits at T. Outside T and F their leading coefficients are units. At F the choice of `V mod F` is already fixed; varying its next digit varies `p mod F` freely, so one can avoid all zeros there as in §5.

Take e arbitrarily large outside `T∪{F}`, with

    e≡−1 mod 16,     e≡−1 mod r  (odd r∈T other than ℓ),
    e≡−θ⁻¹ mod ℓ².

Also require an auxiliary odd prime `r₀` outside `T∪{F}` to divide `eC+F` exactly once; choose it first and impose one more unit class modulo `r₀²`. Since `e≡3 mod 4` and `(e/ℓ)=+1`, `(-ℓ/e)=+1`. Require the §5 digits of p through at least two digits at ℓ and four digits at 2 at the outset.

Here is the local inverse of (4): take a local V, form p, choose a unit a and put

    z=(ep+1)/(4ℓa),   A=(a+z)/e,   t=eℓa+Fz−eV,   y=eℓa−Fz.

At each of the following places choose these values in the local integers. We need units a,A, all `R_i(V)` units, and t a unit except `v₂(t)=1`.

1. At T use the §5 digits of V and p. At odd places z vanishes modulo the prime (at ℓ this uses the two digits). Thus A is a unit. Away from ℓ choose a nonzero residue avoiding `ℓa=V`; at ℓ use that V is a unit. At 2 we have `4|z`; choose a odd with `ℓa−V≡2 mod 4`. This gives the required valuation of t and A odd.
2. At F choose V lifting the specified root to avoid the list as above. Exclude `a≡V/ℓ` and the at most two roots of `4ℓa²+ep+1≡0 mod F`, besides zero. At e choose V freely to avoid the list. Take `4ℓa²≡−1 mod e`; then `z≡−a`, t is a unit and A integral. Varying the next digit of a makes A a unit since `4ℓa²+ep+1` has simple derivative in a.
3. Approximate these t-values by `t=2τ` with τ an arbitrarily large prime, also requiring `−H₀` square modulo τ. Indeed the symbol is a residue character by reciprocity and the unprescribed `r₀` has odd valuation, so one can choose its digit to give the positive sign, fixing any other missing unit digits of the conductor. Use Dirichlet. At τ choose a root `y²≡−H₀ mod τ`; varying the next digit makes V arbitrary mod τ. Avoid the list and the zeros of a,A, which are nonconstant affine in V mod τ at that root (`τ>F+eℓ`).

At the old places approximate the previously chosen y-values, taking the t and y precisions arbitrarily high before fixing τ and the progression of y. This is legitimate by continuity at the finitely many local inverse data (t nonzero); all denominators in (4) have prime factors only among `T,F,e,τ`. CRT now gives an ordinary progression of y. With sufficient excess precision at those primes all the expressions in (4) and the substituted list have integer **coefficients** in its progression index, and a,A and the substituted list take unit values there. In particular V is in the original progression. This proves the unconditional construction.

## 9. Keeping the prime conditions after composition

**Irreducibility.** Each `R_i` is irreducible by §5. For a root α, adjoining y above `V=α` requires a square root of

    t²+2eαt−H₀.

The field norm over the conjugates of α is a monic polynomial in t of even degree, with simple roots: two different factors cannot share a root since `H₀≠0`, and a repeated root in one factor requires `α²=−C−F/e`, excluded by taking e large after the finite list. Thus the norm polynomial is not a square. For all sufficiently large **integer** t its value is not a rational square either. Indeed subtract the square of the rational polynomial obtained by matching the leading half plus the middle coefficient; the nonzero remainder has degree less than half the degree. Hence the positive square root differs from that polynomial by `O(1/t)` but is not equal for large t. Rational square roots of values would have bounded denominators. This proves the assertion and gives full doubled degrees by the tower law. Also a,z,A are irreducible quadratics: a and z have positive numerators `(y±t)²+H₀` over positive denominators, and A is a positive combination.

We include a,A themselves in the prime list. Outside the local places of §8 and with the integral progression index, a has unit leading coefficient; for A the quadratic and linear coefficients before translating y are proportional by a common unit to `F+eℓ` and `2t(F−eℓ)` respectively. They cannot vanish together. All previous leading coefficients stay units outside those places. This checks local admissibility there by the degree bound.

**Exact-factor extension.** We will use the complete factorizations of finitely many extra polynomials. Put `s'=(4ℓz²+1)/e=4ℓzA−p`. Include the irreducible factors over the rationals of

    s,   s',   (s+1)/4,    p+4ℓj²,   4ℓj²p+1     (j=a,A).          (5)

Their combined degree is at most 36. Take primitive integer representatives in the progression index with positive leading coefficients. At each local place of §8 choose an index avoiding exact zero, and remove from every added polynomial the full part of its value at these local places, restricting the index once more to a progression of sufficient precision to keep the quotients integral polynomials and units there. This does not change admissibility of the earlier list. Outside the local places each added polynomial remains nonzero modulo the prime by primitivity and the unit progression step, and the total degree is below that prime. Apply H to the union, discarding duplicates. Consequently every divisor of a value in (5) is the value of one of finitely many rational polynomials dividing the corresponding polynomial over the rationals, for sufficiently large successful indices. Indeed clear the fixed rational contents; the varying prime factors exceed all fixed denominators, and their multiplicities are the actual polynomial multiplicities. This last assertion needs no uniformity in e or t.

In fact s, s' and `(s+1)/4` are each irreducible quartics. After a translation and scaling the relevant expressions have the form

    (Y²+H₀)² + c t²,       c>0 fixed rational independent of t.

Use the even-quartic argument of §5: `H₀²+c t²` is not square for large `t=2τ`, since after clearing a fixed square denominator a putative root is `O(τ)` and must agree up to sign with the fixed cleared H₀ modulo `τ²`. The same computation for s' uses the denominator `4Ft` of z in place of `4eℓt` for a. These three polynomials need not themselves have prime values without removing fixed factors.

## 10. What actually pays on the new row

Throughout, infinitely many divisibilities of specialized integer values from a fixed pair of rational polynomials imply the corresponding polynomial divisibility when the divisor polynomial has positive degree. This follows by polynomial division: the remainder divided by the divisor tends to zero, while the quotient polynomial at integer arguments has bounded denominators. Finite lists suffice by §9.

**The N payment at `j=A` is exact.** We have `p²+4ℓA²=s s'`, with both s and s' congruent to `−p mod 4ℓA`. They are distinct eventually by their leading coefficients. Modulo the polynomial A, p is nonconstant: put

    B=F+eℓ,     D=F−eℓ,    a=(y+eF A)/B,
    A=[B(y²+t²+H₀)+2Dt y]/(4e²ℓFt).

Then `p=4ℓaA−(4ℓa²+1)/e`, and `a²` is nonconstant mod A since `D≠0`. Any further divisor in class, after complementing if necessary, would be constant or a rational constant times s or s', by irreducibility and §9. Reduction mod A excludes constants and forces the multiplier to be 1. Thus the two actual targets are the entire list.

**At the same offset s.** Put `X=ℓaA`. Modulo the irreducible s, a generates the quadratic subfield `a²=−1/(4ℓ)`, and y has degree two over it. In this field A and `A²` both lie outside the subfield: `A=(Ba−y)/(eF)` and its trace to the subfield is `2(Ba+t)/(eF)≠0`, using the trace `−2t` of y. Now `R|X²` is a monomial `ℓ^h a^i A^j` with each exponent from 0 to 2, since a,A are distinct large primes. For `s|4R+1` one needs `j=0`, then `i=2,h=1` by the displayed square; this is precisely the paid mark. For `s|X+R` one would need `R/X=−1` in the field, impossible first by the exponent of A, then by that of a and positivity of the constant. The dual direct test `s|p+4R`, `R|((s+1)/4)²` also fails: R is a fixed rational multiple of a power of `(s+1)/4`, hence constant mod s, whereas `p≡4ℓaA` is outside the subfield. None of these exclusions assumes that the other offset tests for this p fail.

**Both other §12 rows miss at both primes.** Use `j=a` or A. The relevant polynomials `p+4ℓj²`, `4ℓj²p+1` are positive on the real line. All their real polynomial divisors thus have even degree. A quadratic divisor in the target `−1 mod 4ℓj` would have the form `λj−1`, λ positive rational. On setting `j=c=1/λ` in the polynomial quotient, p must be constant. At `j=a` this is impossible because `p=(4ℓc z−1)/e` and `z=(eℓc−y)/F` there. At `j=A`, constancy of `4ℓca−(4ℓa²+1)/e` requires that the two values of a at the roots of `A−c` sum to `ec`; these roots are distinct nonreal as the divisor has no real zero. Their sum in a is `−2Dt/B²+2eFc/B`, hence `c=2t/(e B)`. But the real minimum of A is `t/(eB)+B H₀/(4e²ℓFt)`, less than c for large t. This contradicts absence of real zeros. A target divisor of degree zero is impossible by size. At `p+4ℓj²` the last possibility is a positive rational multiple at most 1 of the whole polynomial. Reduction mod j excludes it: p is nonconstant mod A, and `p≡−1/e mod a`.

At `4ℓj²p+1` the complement is also in class, so only a pair of quartics remains. Write them as `ju−1,jv−1` with quadratic rational polynomials u,v. Thus `4ℓp=uv−k` where `k=(u+v)/j` is constant and positive. It is a multiple of `4ℓ`: at the specializations both u,v are multiples of `4ℓ`, and the equation gives the assertion. Consequently

    (u−v)²=k²j²−4(4ℓp+k).

Write `j=j₂ y²+j₁ y+j₀`. Here `j₂ j₁ j₀≠0` and `j₀/j₂=t²+H₀`. Since p is even in y, comparing cubic and linear coefficients forces `u−v` to have degree two with nonzero linear term and the same constant-to-leading ratio as j. Thus, writing `p₄=1/(4e²t²F)` for the leading coefficient,

    (4ℓp(0)+k)/(4ℓp₄)=(t²+H₀)².

But `p(0)/p₄=(H₀−t²)²+4e²Ct²`, forcing `k=4ℓ/e`, impossible. This proves all assertions in §8.

**Finite check (EVIDENCE).** `p=1349401` of least nonresidue 19 gives the pattern at `a=179,A=103,s=51811`, `e=47`. The other N divisor at A is `35144735`; both direct tests and both companion rows at both primes miss. Exact witness and divisor checks, one engine:

```
(ulimit -v 500000; timeout 12 uv run --offline --no-project python -B scripts/z108_norm_moving.py)
```

This controls the decoder and the local conclusions, **not** the asymptotic hypotheses on F, t, the §5 lifts or other signed labels. The §7 screens still apply to §§8–10: primality and nonsquareness for the signed assertions, denominator 4, no (★) inference. The polynomial identity itself does not need any of those primality hypotheses.

## 11. Moving prime of W without H: almost all in a fixed progression

**Theorem (relative to Bombieri–Vinogradov, PNT/Mertens in fixed progressions and QR).** Fix a prime `ℓ≡7 mod 12`, `ℓ>7`, and a reduced class `b mod L`, `4ℓ|L`, forcing hard primes of least nonresidue ℓ, with b nonsquare mod ℓ. For relative density one among primes p in this class in `[X,2X]`, there is a payment at ℓ with

    X^.14 < s < X^.18 prime,     log^20 X < j < X^.01 prime,
    W=j a,       r=a²,     v=j².

Both direct tests at the paid s and both other §12 rows at `q=ℓ,j` miss. In particular this is **not** the criterion requiring joint Fourier spread on all three lists. This result is independent of the quadratic progression above; it says nothing about typicality inside it or conditional on full Type II failure. Arbitrary *fixed* compatible congruences may be included in L.

**Supply.** Take primes s in the displayed band, `s≡−b mod 4ℓ`. For each choose one root `d=d_s` of `4ℓd²≡−1 mod s`, possible by `(-ℓ/s)=(s/ℓ)=+1`. For primes j in the indicated band ask for

    p≡b mod L,     p≡−s mod j,     p≡4ℓj d mod s.                 (6)

These are reduced and give the payment since `a=(p+s)/(4ℓj)≡d mod s`. We discard some j at each s before counting. Discard if the positive residue of s mod j is below `log^5 X`, or if `s|ℓj d+R` for some `R|((s+1)/4)²`. The latter removes the dual direct hits. The former loses `O(log^6 X)` candidates per s by counting prime divisors of `s−i`. The latter loses at most `τ((s+1)²)` per s since `j<s`. Thus the loss in `∑1/((s−1)(j−1))` is `o(1)`: use the lower bound on j and `∑_{n≤Y}τ(n²)≪Y log²(2Y)` on dyads (majorize by the ternary divisor function). By Mertens the surviving sum μ is `≍_L log log X`.

On primes in the base progression, the count of surviving (6) has mean `μ+o(1)` and variance `O_L(μ+1)`. Indeed use Bombieri–Vinogradov on single moduli `Lsj` and pairwise lcms, at most `LX^.38`, all of bounded multiplicity by unique factorization and the separated bands. For the variance, distinct s and distinct j give the product of the two weights in the main term. Equal s but different j are incompatible. Equal j and distinct s, even counting incompatible pairs as compatible for the main-term upper bound, cost at most

    ∑_j 1/(j−1) · (∑_s 1/(s−1))² ≪_L log log X.

Diagonals cost μ. Normalize by the base prime count using the same theorem with arbitrary log saving. Thus almost all have at least `μ/2` choices. We show the remaining unwanted events have negligible total count, not just small frequency in one fixed band of divisors.

**Both other §12 rows.** For `p+4ℓj²` or `4ℓj²p+1` a hit gives a divisor u at most the square root in class `−1` or `−p` mod `4ℓj` (take the complement when necessary). Thus `u≤O(X^.51)` and `u≥log^5 X` by the exclusions in (6). The two classes are fixed by (6). No such divisor is divisible by j or s: modulo s a zero of the first polynomial requires `s|4ℓj²+1`; a zero of the second requires `s|1+64ℓ³j⁶` by squaring `16ℓ²j³ d≡−1`. Both are impossible by size. Since the linear coefficient in p is a unit modulo u whenever the divisibility holds, the count of integers p in (6) for this u is `≪_L X/(s j u)+1`. The reciprocal sum on the two classes is `≪1/log^5 X+log X/j`. Even summing the unit errors trivially, the total over s,j is `o(X/log X)`.

**Direct test at `X₀=ℓj a`.** A hit `s|X₀+R`, `R|X₀²`, would give `s|u+v`, `uv|X₀` by reducing `R/X₀`. Write `u=λh`, `v=νk`, `λν|ℓj`, `a=h k f`, all positive. There are boundedly many λ,ν. In dyadic boxes of product `≍_ℓ X/j` the largest variable is much larger than s, and is fixed modulo s by `h k f≡d`. The middle variable has size at least `X^.01` for large X and is restricted to at most two residues mod s given the smallest:

* If f is largest use `λh+νk≡0`, so `max(h,k)≥s/(2ℓj)`.
* If h is largest then `λd+ν k² f≡0`. Thus `s|4ℓν²k⁴f²+λ²`, forcing `max(k,f)≫_ℓ (s/j²)^{1/6}`. The case k largest is symmetric.

All variables are units at s. Consequently each box costs `≪_ℓ X/(sj) · X^{−.01}` by counting the middle and largest in their classes; the logarithmic number of boxes is harmless. Summing over the prime bands proves the assertion. This argument uses a prime at a growing offset to pay the whole square-arm congruence before counting the remaining divisors of W, not just quadratic signs at their prime factors.

**Limit.** The input average in (6) cannot be removed by this proof. A fixed p would need one progression of (6) to contain it (or another exit), despite all the orders, residue constraints and sizes being coupled. The §7 screens apply as in §8, with the additional restriction to primes in a fixed class and no exception-free threshold.
