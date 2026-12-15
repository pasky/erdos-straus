## §0
Result: Fix any sufficiently large prime ℓ≡7 mod 12. Under Schinzel H, at least nonresidue ℓ, the smaller of the two actual paid values on the entire signed selection has unbounded minimum, even with both paired norms present and a signed payment guaranteed. Label: CONDITIONAL on Schinzel H (also Dirichlet and quadratic reciprocity); digit estimates PROVED, finite checks EVIDENCE
Scope: Ordinary primes, both primitive roots. The prime ℓ and its limiting digit are chosen **before** the bound. This rules out a bound depending only on ℓ, not the unrestricted signed selection or ES. No assumption of full Type II failure; no counterexample to ES.
Review: none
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

**Paired input.** See [PairedNorm](https://github.com/cktang88/erdos-strauss-conjecture/blob/0b5819dc/research/PairedNorm.md) at the same snapshot. Here `X=M+1` and `Y=3M+1` are odd primes `1 mod 3`. Thus the first offset fails and Y has no divisor `2 mod 3`; this does **not** assert all scaled tests fail. Each prime is represented by `x²+3y²`: use a root of −3 and collide two points of `[0,⌊√X⌋]²` modulo X under that slope; the nonzero norm of the difference is a multiple of X below `4X`, cannot be `2X` mod 3, and for `3X` divide the first coordinate by 3 and interchange. Similarly for Y. Multiplication gives `c²+3D₀²=XY=3M²+p`. Then `|D₀|<M` by `XY<3(M+1)²` and nonsquareness of p; the equation modulo 4 forces `D₀` even. Taking `(M±|D₀|)/2` gives the asserted split, with no choice of signs left out of the exclusion. In particular an unbounded successful signed search cannot be replaced by a bounded arm or signed `L=3` completion just by choosing a different split.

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
