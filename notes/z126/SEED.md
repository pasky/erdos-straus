# SEED — scarcity of the second inverse orbit, before choosing a trace

## §0

Result: A set of positive lower relative density in **each** hard prime class has **no** inverse trace with two reduced orbits. After removing the additional exceptions of §7 one still has positive lower relative density, now with at most one reduced packet per real quadratic field even across different traces and both the inverse and direct channels. These exclusions persist at logarithmically growing least-nonresidue thresholds along a subsequence. Simultaneously one may prescribe any finite list of odd minimum roots `r>1` and obtain arbitrarily many single orbits of each with no ES completion at either reduced integral coordinate (arithmetic exclusion) or any other coordinate in those orbits (size and denominator exclusions). Other prescribed-root singletons can land directly in Type II, uniquely at the retained denominator under (12); at equality an explicit singleton admits a Type I transfer (§9). Type I landings at a retained W of `r>1` packets in the last band (13), over all traces, representatives and normalization conventions together, involve only `O_ε(X^(1/2+ε))` primes up to X (§10).

Label: PROVED. Sections 2,5,8–10 elementary (including the divisor bound for §10) rel. [OFFAXIS](../z124/OFFAXIS.md) §§1,3 (normalization and the same-trace theorem) and quadratic reciprocity; density §§1,3–4,6 **ineffective** rel. also the ordinary divisor bound, upper-bound sieve, Mertens, Siegel's lower bound for real Dirichlet L-values and fixed-AP PNT. The growing threshold in §6 additionally uses [STEER](../z111/STEER.md) §4's clean-scale prime input incl. z79 clean scales, Landau–Page, log-free zero density and the smoothed explicit formula. Section 7 is ineffective relative to §§3–4 and additionally uses [MINWIND](../z115/MINWIND.md) §§6–7 and [HSUPPLY](../z113/HSUPPLY.md) §3's elementary unit comparison. The simultaneous examples of §8 use §6. The §10 theorem and its exceptional-count corollary are elementary (Chebyshev suffices to compare with all primes; use fixed-AP PNT for relative density among primes `1 mod 4`). The positive-density control of §10 also uses §7 (ineffective via Siegel) and fixed-AP PNT. No priority claim.

Scope: Ordinary primes. Inverse means **exact** `c=1` linked roots; not arbitrary capped packets. A simultaneous obstruction to requiring a second orbit on *some* adaptively chosen inverse trace, even with no search, size or landing restriction. The single-orbit assertion concerns the supplied orbits, **not all** single orbits; the examples can and will have ES solutions elsewhere. No proof or disproof of ES or eventual ES.

Review: Cross-lab Opus [A](../../data/z126/xreview/REVIEW_SEED_OPUS.md) §§1–4 and Theorem D's applicability in §6; [B](../../data/z126/xreview/REVIEW_SEED_OPUSB.md) §§5–6 and deductions from D (including a separate arithmetic replay, appendix). Both ACCEPT-WITH-FIXES on `6b43c64b7`. [C](../../data/z126/xreview/REVIEW_SEED_OPUSC.md) ACCEPT-WITH-FIXES on `2a845cae2`, §7 by hand and independent replay of both channels through primes below 30000. Dispositions below. [D](../../data/z126/xreview/REVIEW_SEED_OPUSD.md) ACCEPT-WITH-FIXES on `f76dedaf9` for §§8–9 and §5's explicit threshold, including independent arithmetic replays, exhaustive completion at the equality example, and 3361; the simultaneous planting was checked only for asymptotic size. [E](../../data/z126/xreview/REVIEW_SEED_OPUSE.md) ACCEPT-WITH-FIXES on `7cc6b7267` for §10, its §9 interfaces and D dispositions. E §3 checked (16) symbolically and on 213,346 Type I landings (`p<15000, 3≤r≤45, h≤240`), six control examples, the §9 equality certificate and 3361; the `w=0` case was checked by hand, not observed in the replay. No independent re-audit of the upstream analytic inputs or asymptotic constants.

Triage: BARRIER-SCOPED / METHOD-CX

STATUS delta: none

|Screen|Application|
|---|---|
|F1 odd squares|The kernel K of any inverse packet has `(K/p)=−1`; this is the essential sign at the actual prime. No assertion about mixed or scaled triples on squares.|
|F2 numerator eight|The planted levels use `4kq=ph+r²`, not an extra factor of two. No passage to `8/241` or `8/131`; 131 is outside the prime class.|
|F3 composite zeros|The determinant divisibility in §2 uses a field and the denominator test in §5 uses the prime p. Section 7 uses reciprocity and the two prime-level uniqueness arguments of MINWIND §6 (direct uniqueness fails at 285) and OFFAXIS §3. No Type II conclusion at 4545.|
|F4 restricted zeros|Both types are allowed in §5, not ★, `II₁` or a fixed gcd. In particular full II is available at 3361 although `II₁` fails. No assumptions on any minimum winding (global odd, symmetric or at a specified center).|

**Screening.** One-prime identities are in §§2,5,8–9 and the per-tuple step of §10. The prime counts in §§3–4,6 rule out any strategy requiring a double trace at every hard prime; §10 rules out requiring a retained-W Type I landing in (13) at every hard prime. None of these counts supplies a packet at a prescribed prime. No leading-term prediction for a number of ES solutions, pooling, parity-to-class inference, finite cover, local-global principle, signed reflection or near-square exemption enters. Section 5 excludes actual integral completions at the given denominators with the *full* factors available. Changing the trace and both coordinates can still ask for a new tied divisor (B2). The count concerns different reduced orbits, not the two orientations or infinitely many representatives of one. In particular [SYNTHETIC](../z120/SYNTHETIC.md) §§10–14 does not supply these packets: its root need not divide both integral coordinates and the p-divisibilities need not be those here.

## 1. Uniform statement

Write `A=4K` (not OFFAXIS's matrix A). At a prime `p≡1 (4)` use the inverse packets of OFFAXIS (1): positive integers

    K squarefree,   s=nh,    Axy=ph+r²,    x+y=sr,   (h,r)=1.                 (1)

The coordinates (Egyptian denominators) are `Knrx, Knry, pKxy/r²`; (1) gives their reciprocal sum `4/p`. The trace parameter is `N=Ks²`. Its two involutions exchange x,y or replace `r` by `Asx−r` keeping x and resetting y. Reduce at `x≤y`, `2r≤Asx`. By OFFAXIS §§1,3 there is one reduced representative per orbit, `h≡3 (4)`, `(K/p)=−1`, `K≥2`, `(r,pKxy)=1`, and **all** packets at a trace have the same h (so also n). The reduced representative satisfies

    p/4 < Knxr < p,      F=4Knxr−p=(A x²+r²)/h.                              (2)

Call p **double** if *any* N supports two distinct reduced orbits. This includes the possibility that neither pays anywhere. A second passing mark giving a different orbit in OFFAXIS §3 requires a double prime.

**Theorem D.** Take `X` large, `B≥2` and a reduced residue `a mod L`, `a≡1 (4)`, where `L≤X^.001` is eight times an odd squarefree number. Uniformly, the number of primes `X<p≤2X`, `p≡1 mod 4`, `p≡a mod L`, with a double trace of kernel `K≥B` is

    ≪_ε  X B^(−1+ε) / (φ(L) log X)  +  X^.998.                              (3)

Thus for fixed B, among primes in **any** one fixed such class with `p≡1 (8)` and unit squares at all odd primes `≤B` specified in L (include every one of them), the relative upper density of double primes is `O_ε(B^(−1+ε))`. Indeed by reciprocity every prime factor of `K≤B` would be a residue. Apply fixed-AP PNT and dyadic summation; the constant is independent of the class and L. Such digits exist in each of the six classes mod 840. Take B sufficiently large and fixed to get positive lower relative density of nondoubles in each, before imposing any solubility requirement. The requisite B and density bound are ineffective through Siegel. Section 6 gives stronger controls.

## 2. A signed Markov tree and a second gap

The determinant product is adapted from [HSUPPLY](../z113/HSUPPLY.md) §3.1, which treats a different price and uses a paid orbit. **Neither** packet need pay here. The determinant descent was also observed independently in the z126 UNROLL lane; the cubic first layer agrees with the TWINS construction. We give all details needed for the count.

**Lemma.** For two distinct reduced packets at the same N there exist positive integers M,C such that

    h² = A M² + C² + A n h M C.                                               (4)

With `H=gcd(h,M,C)` one has `H≡h≡3 (4)` (using the packet condition on h), `h≥H(1+4Kn²H²)`. For fixed `K,n,H`, at most `O(log²(2Y))` positive triples satisfying (4) with `h≡3 (4)` and `gcd(h,M,C)=H` have `h≤Y`. Also

    h ≪ p²/(K² n³),            K³ n⁵ H³ ≪ p².                                 (5)

**Proof.** Write `x_i≤y_i`. The two slopes `x_i/r_i,y_i/r_i mod p` are exactly the roots of `A z(s−z)=1`, counted with multiplicity. Choose `ξ_i` one of the two ends in each packet with equal slopes modulo p. If both are the larger ends switch both. Order the two packets so `ξ₁/r₁>ξ₂/r₂` over the rationals. Equality is impossible: the homogeneous form `Q(ξ,r)=Aξ(sr−ξ)−r²` has the same positive value `ph`, so equality of ratios forces identical pairs up to sorting. Set

    M=(ξ₁ r₂−ξ₂ r₁)/p,    C=(A(sr₁−ξ₁)ξ₂−r₁r₂)/p.

Both are integral by the common slope. Expanding `Q(ξ₁,r₁)Q(ξ₂,r₂)` gives `p²` times the right side of (4). Here `M>0` and `C≠0` since A is nonsquare. For `ξ_i=x_i`, `sr₁−ξ₁≥sr₁/2` and `ξ₂≥2r₂/(As)` give `C>0`. The mixed orientation `(x₁,y₂)` is excluded by `x₁/r₁≤s/2≤y₂/r₂`. In the other mixed case `ξ₁=y₁,ξ₂=x₂`, if `C<0` replace `(M,C)` by `(M+sC,−C)`. This preserves (4) and

    p(M+sC)=As x₁x₂−x₁r₂−x₂r₁ ≥ 0

by reduction. Equality forces both `r_i=As x_i/2`, again identical by homogeneity.

To count (4), include a sign `ε=±1` on its last term and scale to

    u²+v²+ε μ u v w = w²,    (u,v,w)=(√A M,C,h)/H,    μ=√A n H.

Here u is a multiple of `√A`, v,w integers, all lower-bounded by 1 when nonzero. We allow `u=0` at termination. For `ε=+1`, `w>μuv` is largest. Replace w by `w−μuv=(u²+v²)/w`, switching the sign. This is less than `max(u,v)` since `μ≥√8>2`. For `ε=−1`, let `t=max(u,v)` and b the other. Then `t>(μ/2)bw`, so t is strictly largest. Replace it by `|μ b w−t|=|b²−w²|/t<max(b,w)` and restore the appropriate sign (keep minus if the new signed root is positive). All are ordinary integral Vieta operations before scaling: subtract multiples `AnMC`, `AnMh` or `nCh` in the h,C or M coordinate respectively, allowing sign. They preserve H, the oddness of C and `h mod 4`; thus v cannot vanish. Descent of the largest coordinate ends at `(0,1,1)` by the gcd, proving `H≡h≡3 (4)`.

Reversing, the first nonzero node is `(μ,1,1)` with minus sign. Subsequently a child must replace one of the two smaller entries by a new largest one. For each choice there is at most one child: use the other signed quadratic root and its absolute value (equivalently fix the sign of the retained term and allow the replaced variable to be signed). A plus node first requires replacing w; the other two entries then have product at least μ, since an entry at least μ is already present before that replacement. Hence `w≥1+μ²` on plus nodes: the old w was positive and the new one is `μuv` plus the old one. This proves the claimed height bound.

For clarity, the tree count needs more than an exponential growth estimate along one path. At the first node give the two smaller entries ordered weights `(1,1)` in a fixed order and the largest weight 2. Replace the chosen weight in the ordered pair by the old largest weight, and give the new largest the sum of the two new smaller weights. Each entry of weight j is at least `(μ/2)^(j−1)`: every new largest is greater than `μ/2` times the product of the other entries. The ordered pairs evolve by `(a,b)→(a+b,b)` or `(a,a+b)`, with unique predecessor by subtraction. At a plus node `w≤Y` bounds both weights by `O(log(2Y))`. This proves the uniform count.

Finally the two F's from (2) must differ. Equality would give equal products `x_i r_i` and equal sums `A x_i²+r_i²`. Thus the unordered pairs `{A x_i²,r_i²}` agree, with no cross-identification since A is nonsquare. But the packets differ. The F's are congruent modulo `4Kn`, so their maximum exceeds `4Kn`, while `A x_i²+r_i²≤(A+1)(p/(Kn))²`. This yields (5). ∎

## 3. Large parameters and thin boxes

A necessary condition at a reduced packet is `(r,x)=1`, `r≡α x mod h`, `α²≡−A mod h`; indeed `(Ax,h)=1` since `(r,h)=1` and `h | A x²+r²`. There are at most `2^ω(h)` choices of α. For `X<p≤2X` cover (2) by dyadic boxes of sides of order `T,R` with `TR≍X/(Kn)`. The reduction inequalities `2/(As)≤x/r≤s/2` require only `O(log(2Knh))` such boxes. Distinct primitive pairs in one box have distinct slopes separated by `≥h/(4T²)` by the determinant. Thus per box, per root class there are

    O(1+X/(Knh))                                                             (6)

possible p, even dropping primality and the class modulo L.

Two summations used below, over the indices `K,n,H,h` of §2 (counting triples in (4) also suffices):

* With (5), `p≤2X`, the total cost of the 1 in (6), including boxes and α, is `≪_ε X^(2/3+ε)`. Indeed `K n^(5/3) H≪X^(2/3)`, sum the divisor bound on `KH` then `n^(−5/3)`, and use the tree count and `h≪X²`.
* `Σ (Knh)^(−t) < ∞` for every fixed `t>1/2`, and for `K≥B` the tail is `≪_{t,δ} B^(1−2t+δ)` for arbitrarily small fixed `δ>0`. To see this sum h in dyads from `K n² H³` using the tree count. The sum per `K,n,H` is at most `O_t((K² n³ H³)^(−t) log²(2KnH))`. This is also why a saving in K is available despite arbitrary n,h.

Consequently for `Knh>X^.01` the second term of (6), including all boxes and α, costs `O(X^.9975)`: extract `(Knh)^(−1/4)`, then sum with e.g. exponent `2/3` after absorbing the root and box counts by the divisor bound. This uses the large-parameter cutoff only for the error in (3).

## 4. Small parameters and the uniform prime cost

Suppose `Knh≤X^.01`. Fix a box and α as in §3. Substitute `r=α x+h j` with a fixed integral representative α. In the `(x,j)` lattice we count prime values of the integral binary quadratic form

    P(x,j)=Q(x,αx+h j)/h,     disc(P)=Δ=A(A s²−4)=16K(Ks²−1).

It is integral by the root condition and `Δ>0` is nonsquare since `Δ(nh)²=16N(N−1)`. The parallelogram of the box has area `O(X/(Knh))` and perimeter `O(X^.505)` (take `0≤α<h`; the original sides are `O(√(X/(Kn))√(As))` or smaller).

We detail the sieve to make the conditioning on *all* the small digits legitimate. Include all lattice points of the parallelogram, not only reduced ones, for an upper bound. Use the ordinary upper-bound combinatorial sieve of dimension at most two with absolute constant at primes `ℓ∤2LΔ`, through `z=X^c` for sufficiently small absolute c, with level `X^.05`. For odd `ℓ∤Δ` write `χ(ℓ)=(Δ/ℓ)`. The fraction of pairs avoiding `P=0 mod ℓ` is

    (1−1/ℓ)(1−χ(ℓ)/ℓ),

by counting the isotropic lines. The fraction representing a fixed unit is `(1−χ(ℓ)/ℓ)/ℓ`: the split form is a product and the nonsplit form a scaled norm. Thus for `ℓ|L`, `ℓ` odd good, the unit density times `φ(ℓ)` restores exactly the omitted sieve factor if `ℓ<z`, and is at most 1 otherwise. For an odd bad prime dividing L it is at most 2 (a quadratic level set at a nonzero value has at most `2ℓ` points); the factor at 8 is bounded. The dimension condition follows from `≥(1−1/ℓ)²` and Mertens with its usual interval error.

More explicitly, sieve all pairs first subject to `P≡a mod L`. For any squarefree sieve divisor `d≤X^.05`, impose also `P≡0 mod d`. CRT gives the product densities above times the area, with error `O(X^.505 Ld+(Ld)²)` by summing the boundary error `O(1+perimeter/(Ld))` over at most `(Ld)²` classes. Even summing with fixed divisor-power weights costs `≪X^.62` per box/root since `L≤X^.001`. The sieve is used only for an upper bound and only for prime values exceeding X. There are `≪X^.02` small tuples `K,n,h,α,box` by the divisor bound.

After restoring the L factors the main-term density costs

    ≪_δ Δ^δ / (φ(L) log X)                                                   (7)

for each `δ>0`. Indeed the bad primes cost at most a fixed power of the divisor count of `2Δ`. Use Mertens for the first Euler factor; the second product differs by a bounded factor from the inverse primitive quadratic `L(σ,χ₀)` at `σ=1+1/log z` up to the omitted bad primes. Here `χ₀` denotes the primitive character inducing the discriminant character. Comparison follows by summing `log ℓ/(ℓ log z)` below z and `ℓ^(−σ)` above by partial summation, and the absolutely convergent higher powers. For conductor f one has `1/L(σ,χ₀)≪_δ f^δ` uniformly: away from 1 by `≥f^(−δ)` use the trivial Euler bound, and closer use Siegel at 1 with exponent `δ/2` and `|L′(σ,χ₀)|≪log²(2f)` from periodic cancellation beyond f. This is ineffective. In particular a dependence on the whole primorial in the numerator of (7) is unnecessary.

Multiply (7) by the area, sum using `Δ≪(Knh)²`, and absorb box and root counts into an arbitrarily small power of `Knh`. The second summation of §3 with t arbitrarily close to one gives (3), including all earlier errors. ∎

## 5. A single orbit at a prescribed prime: excluding every retained denominator

We give a separate pointwise arithmetic test. Fix an odd integer `r>1`, a fixed `h≡3 (4)` coprime to r with `h>8r²`, and choose

    q prime,   q≡2hr−1 (4hr),   n=(q+1)/(hr),
    p≡1 (4) prime,   ph≡−r² (q),    k=(ph+r²)/(4q).                          (8)

Let `p→∞`, `q=p^o(1)` (fixed q allowed). Then `k=p^(1+o(1))` is integral, since also `4|ph+r²`. Use the **unnormalized** (1) with `K=k`, `x=1,y=q`. To normalize `k=K j²`, multiply `x,y,n` by j, leaving the two actual denominators `knrx,knry`, h, r, trace `k n²h²` and the exchanges unchanged. In (8) `n≡2 (4)`, q and k are coprime to r, and the packet is reduced for large p. Its least root is exactly r. We claim that for all sufficiently large p along any such sequence **no positive integral ES triple uses even one integral coordinate of any representative on this orbit**. An explicit sufficient threshold is `k>(q+1)⁴r⁴/h`, as checked below using §8. The orbit is already alone at its trace whenever `k>h`: by §2 a double trace would have `h>4K(jn)²=4kn²`, using the **normalized** n. No bound `K≥k^δ` is needed.

First take either `b=1,q`. Write

    W=knrb,   F=4W−p=(Ck+D)/h,    C=4b²,    D=r².

Here `W,F=k^(1+o(1))` and `(F,pW)=1` since `p∤knrq` and `F=4W−p`. A completion at W requires one of

    F | a₁+a₂,   (a₁,a₂)=1,   a₁a₂|W;      or      F | 4J+1,  J|W².           (9)

Indeed `(FY−pW)(FZ−pW)=(pW)²` for the two remaining denominators. If each factor contains p once, divide by p and take the ratio of a divisor of `W²` to W in lowest terms; otherwise use the factor `p²J` and `p≡4W mod F`. These are respectively the Type II and Type I options.

In the first option order `a₁≥a₂`, so `a₁≥F/2`. Put `c=W/a₁`, `t=(a₁+a₂)/F`. All `c,a₂,t` are `k^o(1)`. Multiplying `W/c+a₂=tF` by `hc` gives a linear equation in k with integral coefficients `k^o(1)` in magnitude, so both coefficients vanish. Hence `a₁/a₂=Ck/D`, a reduced fraction. This requires `4kb²r²|knrb`, or `4br|n`, impossible.

In the second option write `J=t u²v`, `k=u v w`, `t|(nrb)²` by distributing valuations: at each prime l take `v_l(t)=max(0,v_l(J)−2v_l(k))`, then give each copy in k exponent 0,1 or 2 in `J/t` (no coprimality of u,v,w required). Now

    F | 4t u²v+1,      F | 4t D²+C² v w²,      F | C w−4t D u.

Multiply the first congruence by `C² v w²` or `C w` and use `Ck≡−D`. The first two positive expressions force `u²v,v w² ≥ k^(1−o(1))` so `u,w≤k^(1/2+o(1))`. The last congruence is thus an equality, giving `4J=Ck/D`, impossible since `D>1` is coprime to Ck. There is no assumption on large factors of k.

To exclude unreduced representatives, every p-unit coordinate of an ES triple is `<2p²`. Indeed a least denominator `M≤3p/4` is a p-unit. For any other p-unit W use `E=4M−p`: the positive factor `EW−pM` divides `(pM)²` and is a p-unit, so `W≤pM+M²<2p²`. On the first r-change at retained end b the new root is `r′=4knhb−r` and

    kn b r′ ≥ 4h(kn)²−knr > p²h/(4r²)−p > 2p².

Here the expression increases with b from 1, use (2), and the last bound holds for `p>4r²`.

The other new end `nh r′−b` is larger than b. Subsequent outward exchanges increase both the root and the sorted smaller end, by the alternating reduction of OFFAXIS §1. All integral coordinates stay p-units by its exactness. The fractional third coordinate has reduced denominator the current root squared, never 1. This proves the asymptotic claim. ∎

**Explicit threshold check.** For `k>(q+1)⁴r⁴/h` we have `k>h`, `p>q>h>8r²`, and the packet is reduced since `nhr=q+1`, `r<2knh`. For both ends `F≥4k/h`, whereas (12)'s right side, with `x=b`, is at most

    max{(q+1)², ((q+1)²+(q+1)⁴)r⁴/h²} < 4k/h.

Thus §8 independently rules out both options since `4br∤n`. This step is uniform in q. A threshold really is needed: [review B](../../data/z126/xreview/REVIEW_SEED_OPUSB.md) gives `(r,h,q,p,k,n)=(3,79,7109,48953,136,30)`, `F=7` at `W=12240`, with the Type II triple `(12240,85716703,61716026160)` (direct substitution).

## 6. Controls with and without a growing prefix

**Fixed classes.** In any one fixed progression of §1 with `a≡1 (4)`, fix a finite list of odd `r>1`, choosing h as in (8) for each. Almost all its primes have arbitrarily many of the §5 orbits of each root, in the sense that every fixed required count holds on a relative-density-one subset. The same holds for paid orbits by adding `r=1`, where we use only (8) and the packet identity, not the exclusions (`h≡3 (4)` gives `4|ph+1`, no size restriction on h needed). For a fixed r use primes q in the indicated progression outside L, each requiring one unit digit at q. The reciprocal sum diverges by fixed-AP PNT, and any fixed finite sublist gives independent events in the relative prime distribution by CRT and fixed-AP PNT. Partition a long finite list into as many blocks as the required count and make each block's miss probability arbitrarily small; take the limit in p first. For fixed r,h the traces are distinct since `(q+1)²/q` is strictly increasing for `q>1`. Different minimum roots cannot represent the same orbit. Section 5 already gives pointwise singleness on the supplied traces for large p. Intersect these finitely many density-one conclusions with the nondoubles of §1 for the stronger conclusion that **every** trace at those inputs has at most one orbit.

**Growing prefix.** In each hard class and for every such fixed finite root list, there are infinitely many soluble primes p with least nonresidue `≫log p`, no double trace, and `≫log p/log log p` of the §5 orbits for **each** prescribed r. The implied constants may depend on the list. We include the details to distinguish this from a CRT construction allowing p to be arbitrarily far beyond its imposed prefix.

Use the clean scales U of STEER §4 with `X=U^A₀` for a sufficiently large fixed `A₀>1000`. The input there gives `≫X/(φ(L) log X)` primes in `(X,2X]` in **each** reduced class of modulus `L≤U`: expand one class by characters, each coefficient of modulus `1/φ(L)`, and use the summed smoothed primitive error `<IX/5` there (I the weight's integral). Each conductor/primitive character induces at most one character at L, deleting imprimitive prime terms is negligible, and the weight is fixed bounded and supported in `(1,2)`. This is the clean subsequence input, not a prime-count assertion at all growing moduli on every scale.

Take `B=c log U` for a sufficiently small fixed c, impose `1 mod 8` and unit square digits through B matching the chosen hard class. In `(B,2B]` choose disjoint lists of primes q for the progressions (8), including one list for `r=1`. Each may have `≫B/log B` members by fixed-AP PNT: allocate disjoint fixed subintervals of proportional length. Prescribe the indicated p digits at all of them. The resulting L is eight times an odd squarefree integer, `≤U` by PNT. All these q satisfy §5's size condition uniformly. Now `L≤X^.001` and (3) with e.g. `ε=1/2` costs `o(X/(φ(L) log X))`. Reciprocity excludes all smaller kernels. A surviving prime has the claimed properties, including actual Type I solutions from the root-one list. ∎

## 7. Even changing trace in the same real field

**Theorem F.** The bound (3), ineffective via §4, also holds for the number of primes in the same range and class having **any** inverse or direct packet of kernel `K≥B` whose trace unit `λ_N=2N−1+2√(N(N−1))` is not the least `λ_m>1` in its field `ℚ(√(N(N−1)))`, where m ranges over integers `≥2` in the same field convention. In particular in both conclusions of §6 one can require at most **one reduced packet per field**, combining the entire inverse channel with all direct packets, even unbased. No restriction on changing field follows.

This is not a pointwise uniqueness assertion. For example [MINWIND](../z115/MINWIND.md) §7 gives two different Type II payments in the field of `λ₄₇` at `1209542881`. And [HSUPPLY](../z113/HSUPPLY.md) §3 concerns collisions with a paid doubled launch in a **different** period convention, not uniform exclusion of all collisions of these two channels.

**Proof.** Write `N=K s²` as before. By HSUPPLY §3 the minimum is well-defined: for squarefree radicand R, the elements `u+v√R>0` with u odd integral, v even integral and norm 1 form a cyclic group, by discreteness of their logarithms; above 1 these are exactly `λ_m` in that field, with `m=(u+1)/2`. If `λ_N=λ_m^j`, then

    2√N=(√m+√(m−1))^j+(√m−√(m−1))^j.

For nonsquare N, j must be odd and `N/m` a square of an integer by expansion. Hence in the nonminimal case `m=K b²`, `j≥3`, and `s≥b(4m−3)≥K b³` by the cubic formula and monotonicity. Over `N≤Y` there are `O(log(2Y))` possible j per m.

For **inverse** packets use (2), (6), and the quadratic sieve of §4 without change. Do not use (4) or the difference of two F's: now just `F≥1` gives `h≪X²/(K n²)`, hence

    K² b³ n ≤ K s n ≪ X².

For the unit error in (6), the resulting bound `K b^(3/2) ≪ X` alone can cost order X choices. Instead use the extra divisibility at `j=3`:

    s=b(4K b²−3),      4K b²−3 | n(4Kx²+r²),
    hence  4K b²−3 | n(3x²+b²r²).                                           (10)

For (10), `4K b²−3 | nh` and `h | 4Kx²+r²`; multiply by b² and use `4K b²≡3 mod (4K b²−3)` for the second divisibility. For `j≥5`, `s≫ b m²` from the fifth power, so `K³ b⁵ ≪ X²`. This yields `O_ε(X^(2/3+ε))` possible `K,b,j` and splittings `nh=s`. For the cubic with `K≤X^.8`, `K² b³≪X²` gives `≪X^(2/3)∑_{K≤X^.8} K^(−2/3) ≪ X^(14/15)` choices of K,b. For `K>X^.8` one has `b≪X^(2/15)`, `n x r ≪ X^.2` and (10) leaves only `X^o(1)` choices of K for each `b,n,x,r` by the divisor bound. In that last range the total `X^(1/3+o(1))` tuple cost bounds even the entire cubic contribution there, as each tuple fixes p. These estimates include the unit errors after the `X^o(1)` costs of boxes, roots, powers and splittings.

For **direct** packets, by MINWIND §§6–7 write

    K=CD squarefree,   p=4Cxy−D r²=4K s x r−4C x²−D r²,    x+y=sD r,
    x≤y,   r≤2sCx,     K s x r < p,      D≡3 (4).

Thus K is nonsquare, and `(K/p)=−1`: indeed `G=4K s x r−p=4C x²+D r²≡−p mod 4K` is a unit at `2Kxr`, `−K≡(2Cx/r)² mod G`, and `G≡3 (4)`; now use the same even quadratic character as OFFAXIS §1. We have `xr≍X/(Ks)`, `1/(2sC)≤x/r≤sD/2`. Use ordinary boxes with no root-class restriction: per box `O(X/(Ks))` pairs since x and r are positive integers. The form in x,r has the **same** discriminant `16K(N−1)` and its box for `Ks≤X^.01` has the same perimeter bound as §4. Thus the same prime bound applies, with `O(τ(K))` choices of C,D instead of root classes.

In both channels the main summations of §§3–4 still apply with `Knh=Ks`: for each `t>1/2` sum `(Ks)^(−t)` first over j, a geometric tail by the unit formula, then over `K≥B,b≥1` using `Ks≥K² b³`. Absorb all divisor and box costs in arbitrarily small powers of `Ks`; this gives the same `B^(1−2t+δ)` estimate for arbitrarily small δ and the same large-parameter cutoff. The small-parameter sieve error and the unit errors above are within (3).

Finally both channels require `(K/p)=−1`, so the all-square prefix in §§1,6 still removes the bounded kernels. At a surviving prime any two packets in one field would now have identical N. Direct and inverse cannot coincide at N by OFFAXIS §3; direct reduced uniqueness is MINWIND §7, and two inverse orbits were excluded in §1. ∎

In the direct channel a nonminimal packet always has a companion at the generator by MINWIND §7 part 2. Thus for direct packets alone the exclusion of proper trace powers is equivalent to at most one packet per field, without any density qualification on the equivalence.

## 8. Positive transfer through a singleton, and the exact large-shift alternative

There **is** a family of useful singletons even when every field is isolated. The test on the supplied data is a divisibility with no new factor search. The point of the converse below is to say when there cannot be *another* payment, even if the factorizations of the coordinates have not been restricted.

**Lemma.** Take any exact (1), not necessarily reduced. Write `K=k` and allow also the unnormalized convention of §5; use the **same** convention throughout (12)–(15), as the threshold depends on the splitting. Assume `r>1`; for either end x put `W=knrx`, `F=4W−p`. Then

    4xr | n   ⇒   ES with denominators  W, pWh/r², pWh/(4kx²).               (11)

The inverse orbit itself need not reach root one. The new direct trace, MINWIND §7's `N=Y+Z` for denominators `(W,pY,pZ)`, is **strictly smaller**:

    N_direct = W h (1/r² + 1/(4kx²)) = (F/(p+F)) k n² h².

Conversely, let ℓ be the least quadratic nonresidue modulo p. If

    F > max{ n² h² r²/x,   n² r⁶/3 + (n² r⁴ h−3)²/(12ℓ) },                    (12)

**every** ES completion at W is (11), up to exchange. Thus (11) is a necessary and sufficient test in this range. Equality can admit a Type I landing (§9).

**Proof.** The two summands `4kx²` and `r²` of `hF` are coprime. Their product divides W under (11), giving the solution by direct substitution. In ET language this is the Type II tuple

    a=r²,   b=4kx²,   c=h,   d=n/(4xr),       4abcd=a+b+pc.

Conversely any such coprime Type II tuple with odd square `a=r²>1`, `4|b`, gives this transfer. Write `b=4kx²` with k squarefree, take `n=4xrd` and `y=nhr−x`; then `y>0`, (1) holds, and `(h,r)=1` since `h|a+b`. Moreover `y≥x`, `r≤2knhx` so this is a **reduced** higher-root packet, not an outward step from a hidden Type I solution. The trace formula follows by adding the two p-multipliers. On the sets of §7 the field necessarily changes as well.

For uniqueness use (9), valid for every such W. Indeed `(F,pW)=1`: by (2) at the reduced representative `p∤Kn`, invariant throughout (also `p∤kn` before normalization), and `p∤xr` everywhere by OFFAXIS §1. In the Type II case write `a₁≥a₂`, `a₁+a₂=F T`, `W=e a₁a₂`. Substitution in `4xW=nr(Fh−r²)` yields

    F(4x e a₂ T−nhr)=4x e a₂²−nr³.

Since `e a₂≤2W/F < nhr/(2x)`, we have `4x e a₂² < n² h² r²/x`. Under (12) the absolute value of the right side is below F. Thus both sides vanish, and `a₁/a₂=4kx²/r²` as rationals. The product condition forces `4xr|n`. The coprime pair determines the two denominators uniquely by the factorization in §5.

In the Type I case write `4J+1=F T`, `Z=W²/J`. The quantity `U=(4x²Z+n²r⁶)/F` is a positive integer since `16x²W²=n²r²(Fh−r²)²`. Put `g=n²r⁶`, `d=n²r²h²`, `β=n²r⁴h`. Multiplying out gives

    F(TU−d)=gT+U−2β,      (FT−1)(TU−d)=n²r²(r²T−h)².

As `(h,r)=1` and `r>1`, `j=TU−d` is strictly positive. In fact `j=4m` with **the squarefree kernel of m a quadratic nonresidue modulo p**. Indeed `F≡T≡h≡3 (4)`, `U≡−g mod 4` and `g≡d mod 4`, giving `4|j`. Set `δ=(r²T−h)/4`. Then `Jm=(nrδ)²`. Without assuming `p∤δ`, write `m=sf(J) z²` with z integral, where sf denotes the squarefree kernel. Since `4J≡−1 mod F`, we have `(sf(J)/F)=−1`. This gives `(sf(J)/p)=−1` as `F≡−p mod 4W`, `sf(J)|W`, and the positive-radicand character is even. Thus `m≥sf(J)≥ℓ`, whether or not p divides z. Now `U≡−g mod 4` gives `U≥3` (it is 0 or 3 modulo four), and `(gT−3)(U−3)≥0` gives `gT+U≤gTU/3+3`. Thus `F≤g/3+(β−3)²/(12m)`, contradicting (12). ∎

**Both outcomes can be planted together.** In §6 for each fixed `r>1`, keep the bad lists and add a disjoint list with the same h but `q≡−1 mod 4hr²` in place of (8)'s q progression. Still set `n=(q+1)/(hr)` and `k=(ph+r²)/(4q)` with the same p digit. Now `4r|n`. At `x=1`, (11) pays and (12) holds for large p since `q=p^o(1)` and `k=p^(1+o(1))`. The fixed-AP and growing-prefix arguments of §6 are unchanged, including the isolation in §7. Thus there are simultaneously prescribed minimum roots of the same size, with **no** retained-coordinate exit on one list but a **unique** such completion at the chosen W on the other. The extra parity for numerator eight would require even d in this Type II tuple; one can take `q≡4hr²−1 mod 8hr²` to make d odd. This is not a test of all Type II tuples at a prime.

## 9. The last Type I band: one candidate, and equality

Keep the notation and `r>1` of §8. Suppose

    F > max{ g/4+(β−4)²/(16ℓ),   g/3+(β−3)²/(24ℓ) }.                          (13)

**Proposition.** There is a Type I completion at W iff n is odd and the following tests pass, with no factorization of W:

    m=(β−3)²/[4(3F−g)]  is a prime nonresidue at p,
    T=(d+4m)/3  is integral,            4mx | β−3.                            (14)

It is unique up to exchange. For `x=1`, `ℓ≥3`, the last divisibility follows already from integrality of m and its being a prime nonresidue (use `β≡3 mod 4` and `m | (β−3)²`). This is **not** a rule that forces the first two tests.

**Proof.** In §8 any `U≥4` gives `gT+U≤gTU/4+4` and `F≤g/4+(β−4)²/(16ℓ)`. Thus `U=3`, n is odd and `3F=g+(β−3)²/(4m)` by the exact identity. Also `m<2ℓ`, so m itself is a prime nonresidue since its squarefree kernel has a prime nonresidue factor `≥ℓ`. We have `T=(d+4m)/3`. With `δ=(r²T−h)/4` the identities imply

    4k x²=hF−r²=(β−3)δ/m,            Jm=(nrδ)².                              (15)

Indeed `12δ=h(β−3)+4mr²`. The requirement `J|W²` is equivalent to `δ²|m(kx)²`, hence to `δ|kx` because m is squarefree; by (15) this is `4mx | β−3`.

Conversely n odd and (14) give `T≡3 (4)`, positive integral δ and integral `J=(FT−1)/4`. Substitution gives (15), so `J | W²`. Reversing the second test of (9) pays: use

    W,    (pW+p²J)/F,     (pW+W²/J)/F.

Both numerators vanish modulo F by `p≡4W` and `4J≡−1`, and the third denominator is a p-unit. No previously known ES triple or second packet goes into (14). ∎

**Exact equality example (CERTIFIED, integer arithmetic: author Python substitution and Lucas check; independent Opus Python/SymPy replay, also exhaustive divisors of `(pW)²`, [D §2](../../data/z126/xreview/REVIEW_SEED_OPUSD.md)).** Use unnormalized k and

    n=5, r=13, h=4703, x=1, y=nhr−1, m=17,
    v=(β−3)/(4m)=49383229,    T=31149811031,   δ=1316079514884,
    k=vδ=64992256065725480436,        F=55277274986796071,
    p=4knr−F=16897931299813638117289 ≡169 mod 840.

The example is designed by choosing m dividing `β−3`, then computing T and δ from (14)–(15) and taking `k=vδ`. Direct substitution verifies (1), reduction, (13)–(15), and `F=g/3+(β−3)²/(12ℓ)` with `ℓ=17`, larger than `n²h²r²`. In particular `4xr∤n` yet there is an ES completion, so the strict inequality in (12) matters. The inverse trace has only one reduced orbit since `4kn²>h`. For a short primality certificate, `p−1=2³·3·7·1289·20605873·3786869353` (trial division through 61538 suffices for the factors). Repeated squaring gives `17^(p−1)≡1 mod p` and `17^((p−1)/l)≢1 mod p` at each listed prime l, proving primality by order. The primes `2,3,5,7,11,13` are all residues by reciprocity or the Euler test, and 17 is negative by the order check.

## 10. Simultaneous scarcity of the Type I transfer in the last band

Here a denotes the square part's root in m, not an ET leg or a residue class; q below is not §5's prime, and `Z=W²/J` as in §8's Type I case.

**Theorem.** For `1≤Y,B≤X`, the number of primes `p≤X`, `p≡1 (4)`, at which **any** exact packet of §8 with `r>1` has a Type I completion at the chosen W with

    U≤Y,                m=sf(m) a²,    a≤B

is `≪_ε X^ε (Y²+X^(1/2) Y^(3/2) B^(1/2))`. There is no reduction requirement or restriction to a particular factorization of k. Thus for the entire band (13) take `Y=3,B=1` by §9. The example there shows that the exclusion cannot be pointwise at all hard primes.

**Proof.** Write `S=x+y=nhr`, `u=nr³`, so `β=uS`, `g=u²`. Since `UF=4x²Z+g` and `hF=4kx²+r²`, we have

    r²(β−U)=4x²(kU−hZ).

Thus `4x² | β−U` by coprimality. Put `q=(β−U)/(4x)`, an integer multiple of x, and `w=4q−u`. The identities in §8 give

    mZ=q²,           U=u y−w x,           pU=4Zxy+u w.                        (16)

Indeed `4m(FU−g)=(β−U)²` follows by eliminating T using `TU=d+4m`; for the last equation multiply by x, use `p x=F y−u` from (1), and substitute `UF` and U. In particular q is nonzero.

If `w<0`, then `U≥S`. If `w=0`, then `x≤q=u/4`, `U=uy`, so `S≤2U`. Otherwise `q>0`, `Z=sf(m) b²` for a positive integer b and `q=sf(m)ab`, so `a Z≥q`. Now

    a p U ≥ 4 q x y = u y S−U y ≥ S²/2−U S,

because `u y≥max(x,y)` by (16). In all cases `S≪Y+√(BXY)`.

For each S there are `X^o(1)` splittings into `n,h,r`. For each such choice and U the nonzero integer `β−U` determines x up to divisors, hence y and q; `Z|q²` fixes Z up to divisors as well. These integers are of polynomial height in X. The last identity of (16) determines p. This proves the claimed bound. ∎

**Positive control, sharp scale for bounded U.** One can attain `U=3, a≍p` at a positive lower relative density of primes in each hard class even requiring the isolation in §7. Here the control uses a *fixed* shift F after fixing the square prefix. It does not force any such shift for all primes.

Take `r=11`, `n=x=1`, and a large fixed square prefix through `B₀>11`. Choose fixed odd squarefree Z and F, both with all prime factors above `B₀`, such that

    Z≡−3/4 mod 11,       Z≡2 mod 3,       F=(4Z+r⁶)/3.

Indeed prescribe unit digits of Z through `B₀` so that F too is a unit (at 3 lift the chosen digit modulo 9; the odd primes other than 3,11 exclude at most two digits each). In a fixed progression with these digits the two positive affine forms can both be made squarefree: exclude at most two classes modulo each further prime square by CRT through a fixed large cutoff, then sum the elementary `O(H/l²+1)` errors for primes l above the cutoff through `O(√H)` for progression parameter up to H. The finite product is bounded below away from zero as the cutoff grows. Also `(F,Z)=1`.

Prescribe `p≡−r³ mod F`, `p≡−F mod rZ` and require `p+r³+F` to be a unit times r at r by choosing a lift modulo r². These conditions are compatible with `p≡1 (8)` and square digits through `B₀` matching the hard class, since `−F≡1 mod r`. Use fixed-AP PNT. For the upper count in §7 drop the lift at r, costing a relative factor of only 11. Thus for sufficiently large fixed `B₀`, a set of positive lower relative density remains with full field isolation. Set

    h=(p+r³+F)/(rF),    k=(Fh−r²)/4,    y=hr−1,    W=kr=(p+F)/4.

Then h is integral, `h≡3 (4)`, `(h,r)=1`, and k is integral. This is (1) with `K=k` before squarefree normalization, reduced for large p. Since `Z|W` and `16W²≡r⁶≡−4Z mod F`, the choice `J=W²/Z` gives a Type I landing by (9). It has `U=(4Z+r⁶)/F=3`, and in (16) `q=(r⁴h−3)/4≍p`. Thus `m=q²/Z` and `a=q/Z≍p` since Z is squarefree. The implied constants depend on the progression. The large square part is genuinely available without any double trace, though here the prime digits were chosen to give the exit.

**Remaining gap.** Under (12) one must supply a coprime Type II tuple with one nontrivial odd square and the other leg divisible by four; this cannot be a threshold-free all-hard-prime argument, for instance the only two Type II triples at 3361 (complete census, review D §2) have coprime leg pairs `{5,34}` and `{1,29}`. A Type I argument cannot rely on the narrow band of §9 even after an arbitrary choice of trace and factors. At almost all primes `p≡1 (4)`, every retained-W Type I landing from `r>1` needs `U³ a>p^(1−ε)` for each fixed `ε>0` (dyadically sum the theorem over the excluded ranges with a smaller exponent loss). In general `U=3` gives `3F=4x²Z+n²r⁶` with `Z|W²`. A concrete remaining test is the **sufficient subcase** `n=x=1`, Z odd, `Z|W`: seek `F=(4Z+r⁶)/3` with `F | p+r³` and `r Z | p+F` for a **prescribed** p, with positive integral `h=(p+r³+F)/(rF)≡3 (4)`, `(r,hFZ)=(F,Z)=1`, allowing variable odd `r>1`. The control demonstrates the large square part needed on most inputs but takes the opposite order of quantifiers. A nonresidue factor in `β−3` alone is not enough. Nothing above supplies such a match, or an exit changing both coordinates, at an arbitrary prescribed prime.

**Review dispositions.** A F1–5: made ineffectivity, hypothesis on a, exceptional method, packet congruence, fixed gcd and mixed orientation explicit; specified the absolute sieve and full parallelogram. A F6: notation and strict gap; the tree count here is a direct subtraction argument, with no novelty claim. B F1–7: clarified the arithmetic vs size exclusions, valuation split, coprimality, normalization in the singleness bound, first exchange and root-one requirements. Kept the original asymptotic proof, with an additional uniform threshold deduced from §8 instead of the reviewer's suggested one, and included the small counterexample. C F1–6: made the additional exceptional set and ineffectivity explicit, expanded the composite screen and cubic divisibility and count, recorded the direct converse and the distinction from HSUPPLY's paid-only result. D F1–4: made the p-unit condition explicit using reduction, clarified the trace, threshold direction and complete 3361 exclusion, and cited both equality checks. E F1–5: scoped the sufficient `U=3` test and retained-W count, distinguished single-prime identities from counts, corrected the attribution of ineffectivity and recorded E's review coverage.
