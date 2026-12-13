## §0
Result: On primitive quaternion orbits approaching the hard point, both Gaussian tests miss but a proportion tending to one by orbit count has actual II₁ payments with the shift parameter and paying prime both power-sized. Label: PROVED (proof sketch rel. strong approximation for SL₁(B), level-uniform congruence spectral gap for O¹ via Jacquet–Langlands and Selberg 3/16, spherical decay and smoothed lattice-point counting, Bombieri–Vinogradov)
Scope: Integer inputs on an orbit, not a prime-counting result or a fixed-prime lower bound. No claim of all-depth sterility or a proof for all primes in the progression.
Review: cross-model (`data/z98/xreview/REVIEW_SEVENTEEN_OPUS.md`, R1a §§1–4 at cb33228ec, R1/O1–2 applied); R1b from §5 unreviewed
Triage: NULL
STATUS delta: none

# Seventeen — the pair after the two payments

## 1. Costs and screens

Fix a hard prime p≡5 mod 17. Then p≡1 mod 24. Use `../z93/CRITICAL.md` §§8–13 and credit `../z88/EXTRACT.md` §14 for the second product. Put

    p+12=17V,    3p+2=17M,    M=3V−2,    p=17V−12.

There is a direct constructive test. If a prime r≡3 mod 4 divides V, take r or 17r to get D≡−1 mod 12 dividing p+12 (r=11 or 7 mod 12). If such a prime divides M take r or 17r, or the complement in 3p+2, to get D≡−1 mod 24: 7,11,19,23 mod 24 go to 23,19,19,23 respectively by allowing the 17, and the total is 5 mod 24. In both tests write D=4efb−1 dividing pf+b: take (e,f,b)=(3,(D+1)/12,1) for the first (12f≡1 and p≡−12 mod D), ((D+1)/24,3,2) for the second. Set d=(pf+b)/D: the triple is ebd, pebf, pedf since 4efbd=pf+b+d.

A failure of both tests means V and M are primitive sums of two squares. This means representations

    V=x²+a²,    M=y²+b²,    (x,a)=(y,b)=1,    y²−3x²=3a²−b²−2.        (1)

Indeed every odd prime factor splits in the Gaussian integers, so take just one prime above each rational prime with its full multiplicity. Conversely a prime 3 mod 4 forces nonprimitivity. The reduction uses factorization at the actual p. It is not evidence that the two products alone suffice. `POINTWISE_MORDELL17.md` §1, `../z78/R17_ENDPOINT.md` §§1–3, `../z79/R17_ALLDEPTH.md` and `../z80/R17_WALK.md` give a separate test on a profinite point with digits 1 away from 17: finite noncontact of 5 through P depth 16 and Q odd level 39. Neither that test nor hypothetical all-depth sterility is a counterexample to ES. See also `../z86/WILD.md` §4 on the danger of retaining even a single polynomial coordinate (different q, with its exceptions).

## 2. Why a polynomial search misses the geometry

For polynomial functions x,a,y,b over ℚ satisfying (1) identically all four are constant: if not, take the highest degree and compare twice that degree. The leading coefficients (including zeros) give Y²+B²=3(X²+A²), impossible after clearing denominators and taking primitive integers by reduction mod 3 and then dividing by 3. This only rules out polynomial *simultaneous representations*, not polynomial families with off-polynomial representations. There is a genuine nonlinear freedom. At p=2521 take x=10,a=7,y=18,b=11. Keep a,b fixed and multiply y+x√3 by powers of 2+√3 congruent to 1 modulo 840ab in ℤ[√3]. A positive exponent with this property exists by finiteness of the unit group. All positive iterates give distinct increasing p≡1 mod 840 satisfying (1) with primitive representations; they miss both tests, with no assertion of primality. The nonconstant coordinates of this orbit are exponential, not polynomial in the iteration index.

Even the two obvious Gaussian continuations p+1 and 4p+1 can both have only split odd primes: at 2521 these are 2·13·97 and 5·2017. Thus neither is automatic. What about moving payments?

## 3. Pressure test: releasing a growing factor while retaining both primitive norms

Here is a partial result on **integers**, not a claim about primes. It uses strong approximation for the norm-one group of a quaternion algebra split at infinity, the uniform spectral gap for congruence lattices there (Selberg via Jacquet–Langlands), and Bombieri–Vinogradov. It is an orbit test, **not** a lower bound at a prescribed input. In particular it cannot prove the desired progression by taking any limit.

Fix J divisible by 840, prime to 17, and L≥1. For arbitrarily large integers n≡1 mod J, n≡5 mod 17^L, **both** V=(n+12)/17 and M=3V−2 satisfy (1), yet one can force a third payment with a prime of size at least n^δ, δ>0 absolute. More precisely, in the primitive orbit count below, a proportion tending to one admit h≥n^δ and such a prime r with

    r | n+4h²,    r≡−1 mod 4h.

Then use §1's decoder with (e,f,b)=(1,(r+1)/(4h),h), D=r, since 4hf≡1 mod r. This is the ordinary II₁ test (`../z84/GEOM_LATTICE.md` §2), not a new identity. Even f grows as a power. The point of the orbit calculation is simultaneous genuine nonpayment on both old tests, with arbitrary finite precision and no prescribed new divisor or payment congruence in the input conditions.

**Orbit and local conditions.** In the order O=ℤ[i]+ℤ[i]j, i²=−1, j²=3, ji=−ij, write Z=β+γj; reduced norm is |β|²−3|γ|². This is a division algebra over ℚ by §2 and splits over ℝ. Take Z=g(1+j), g in Γ=O¹ (norm one). Thus V=|γ|² and M=|β|². Require g≡1 mod 17^L; this actually gives n≡5 mod 17^{L+1}. For the primes dividing J take as target

    γ=(3+2i)/(4+i),   β=i(2+i)/(4+i),   g=Z(1+j)⁻¹.

These have V=13/17 and M=5/17, giving n=1. The target g is integral there even at 2: β≡γ modulo 2 in ℤ₂[i]. Both coordinate pairs are primitive locally (division by a unit and a rotation). Work in this fixed congruence class on g, enlarging the precision at 2 if needed. Strong approximation outside infinity realizes these conditions and gives independent uniform finite quotients at additional primes ℓ∤17J: O/ℓ is a matrix algebra, norm-one reduction is onto SL₂ by smooth lifting, and multiplication by 1+j identifies its image with *all* Z of norm −2. Indeed the quaternion presentation is unramified away from 2,3 (or use the nonsingular norm form over the finite field).

**Counting input and uniformity (proof sketch).** We use the smoothed counting scheme of Duke–Rudnick–Sarnak / Eskin–McMullen (see the latter's *Mixing, counting, and equidistribution in Lie groups*, Duke Math. J. 71 (1993)), not a level-uniform conclusion from qualitative mixing. In the real identification with SL₂(ℝ) use a Frobenius ball of radius R. The count in any single further class mod ℓ is its Haar prediction with error O_{J,L}(R^{2−η}), η>0 absolute, uniformly in ℓ. For clarity, this consequence of the spectral gap can be obtained by smoothing both endpoints of the lattice count on Γ(17^L Jℓ)∖SL₂(ℝ) with mass-one balls of radius ε at identity and the required integral translate, using unnormalized quotient volume. These supports inject for ε small independently of ℓ (translate by an element of Γ normalizing the subgroup), and the L² norms are O(ε^{-3/2}). Unfolding sandwiches the count between the two smoothed kernels integrated over balls of radii R(1±Cε) by matrix norm distortion. The constant term gives ball volume divided by covolume. For the rest the integrated operator is bi-SO(2)-invariant, hence acts on spherical vectors only; Selberg's gap and the standard spherical function bound give norm O(R^{2−c}) for some absolute c>0 (Cartan radius t=2 log R+O(1), density sinh t and spherical decay O((1+t)exp(−c′t)), taking e.g. c′=1/8 since the uniform λ₁≥3/16 excludes complementary parameters s>3/4 in λ=s(1−s)). Ball volume is ≍R² and enlarging costs O(εR²). Thus ε a sufficiently small negative power of R gives the claim. The gap applies also to this order by containment of a fixed principal congruence subgroup of a maximal order, and its analogues at each level. The same estimate works at composite levels, in particular after imposing finitely many extra fixed conditions.

**Primitivity sieve.** For ℓ∤17J, bad reduction γ=0 or β=0 has density O(ℓ^{-2}): the remaining norm equation has at most ℓ+1 solutions for each choice, out of ℓ³−ℓ. Removing all such classes through a fixed large cutoff leaves a positive density bounded below independently of the cutoff (in the fixed J,L class). For larger ℓ≤R^κ use the same local bound and the uniform count summed over O(ℓ) bad classes; the total error is o(R²) if 2κ<η. Above R^κ, either ℓ²|V or ℓ²|M. Both are positive O(R²) since coordinates are O(R) and M=3V−2. For each value there are O_ε(R^ε) quadruples by the two-squares divisor bound. Summing O(R²/ℓ²) choices of multiples for either V or M gives o(R²) with ε<κ. Thus even beyond a fixed cutoff T the bad count is O_{J,L}(R²/T)+o_T(R²).

**Forcing a new prime in this population.** Reduce κ>0 so 14κ<η and κ<1/4. Take all

    R^{κ/8} ≤ h ≤ R^{κ/4},      R^κ ≤ r ≤ R^{2κ} prime,      r≡−1 mod 4h.

The constraint n≡−4h² mod r prescribes V=(12−4h²)/17 and M=(2−12h²)/17, both nonzero for all large R as integers modulo r by the size margins. Each norm value has r+1 representatives since r≡3 mod 4. Thus the local proportion is w_r=(r+1)²/(r³−r). At a given r the events for distinct h are disjoint, since h² cannot coincide mod r. At two different r the conditions are independent in the finite quotient, even with the two h's equal.

Take the uniform measure on **all** g in the ball in the fixed J,L class before sieving. Let W count occurrences and μ=Σ_{h,r} w_r on this list. Then

    E W = μ + o(1),    E W² ≤ μ² + μ + o(1).

Indeed use the single-class estimate for the first moment and the diagonal, and for pairs at distinct primes use the same estimate at modulus rr′. There are O(R^{2κ+κ/4}) pairs (h,r) in the list and each event uses O(R^{4κ}) classes. Thus even summing all the individual pair errors after normalizing by ball mass costs O_{J,L}(R^{−η+13κ}). This includes replacing the normalized main-term counts by exact proportions, using the fixed-class count for the denominator.

Here μ≫log R. To see it, replace w_r by 1/r from below. On each dyad [Y,2Y) inside the prime interval, Bombieri–Vinogradov for prime counts gives

    Σ_h #{r in dyad: r≡−1 mod 4h}
      = (Li(2Y)−Li(Y)) Σ_h 1/φ(4h) + O(Y/log²Y).

The moduli are distinct and ≤4Y^{1/4}, the classes reduced. The h sum is ≫log R by the harmonic sum; after weighting by at least 1/(2Y), each of ≫log R dyads gives ≫1. Consequently W≥μ/2 off a proportion o(1) by the two moments. The primitive points have positive lower proportion by the sieve (take T sufficiently large), so the conclusion persists there. Since n≪R², δ=κ/20 works for h and r, also for f. Distinct orbit points need not give distinct n, but each fixed n has finitely many representations. This completes the pressure test. The argument proves neither that the least paying prime is large nor a proportion statement for unweighted n.

As the R1a reviewer points out, *some* ES payment for orbit-almost-all already follows from Vaughan's exceptional-set estimate (`FRONTIER.md` §1). Indeed for n≪X=R² the weights are bounded by r₂(V)r₂(M) with r₂ the ordinary two-square count, whose product has second moment ≪X log^C X by Cauchy–Schwarz and the divisor fourth moment on each affine range. Another Cauchy–Schwarz against the exceptional set is o(X). The content here is the particular power-sized II₁ band, not the qualitative almost-all conclusion.

## 4. Scope and remaining step

| Screen | Outcome |
|---|---|
| F1 odd squares | 5 is nonsquare mod 17. No such input is a square. |
| F2 11,17,131,241 and `r8_zeros_1e10` | The identity needs 4efb−1, not 8efb−1. No numerator-eight prediction. |
| F3 `composite_zeros_le8e6`, 4545 | The triple when produced is exact even for a composite; no claim to cover that panel, or of primality on the orbit. |
| F4 `star_prime_zeros`, `gstar_zeros`, 3361 | Neither fixed line is assumed universal; in particular 3361 misses II₁. No assertion for each prime from an orbit count. |

B1–6: the two specified payments at 17 miss throughout these primitive sequences. The new prime is an actual factor, not a coset argument. But the operator average is over **different integers n** and has a power-sized population for that reason. At fixed p even a full orbit search with V=(p+12)/17 fixed does not change p+4h². The missing step is to make h depend on the representations in (1) with r≡−1 mod 4h still dividing that *one* value p+4h², or to change type. I have no such selection argument. No ES proof for the progression.

**Pointwise checks (EVIDENCE, single integer/Fraction engine).** Run `(ulimit -v 500000; timeout 12 uv run --offline --no-project python -B scripts/z98_seventeen.py)`. At p=2521, 6180049 (the §10 CRITICAL example), 45361, both old tests miss; (h,r,f)=(4,47,3), (9,251,7), (3,4127,344) respectively give exact triples. These checks are independent of whether the points belong to the particular orbit or the asymptotic size bands. The example 45361 arose from a short projection: p+12=213²+2², so p+4=(213−2)(213+2) has a factor 3 mod 4 as well. This does not force such a short projection in general.

Replay of the small stress case (the rest is analytic): `uv run --offline --no-project python -B -c 'p=2521; v=10**2+7**2; assert p==17*v-12 and 3*v-2==18**2+11**2 and p+1==2*13*97 and 4*p+1==5*2017; assert all(n%d for n in (13,97,2017,p) for d in range(2,n))'`.

## 5. R1b: the price of an actual two-norm projection at fixed p

In the rest there is **no orbit average**. Aim to leave both Gaussian tests by combining their two actual norm values in a new direction. If V,M are prime, each has only the rotations by units and conjugation to offer (unique factorization in ℤ[i]). I therefore release the lengths of both multipliers and allow a common dilation s. Compare the earlier mixed-content attempt for p+1 and 4p+1 in `../z97/RECIPROCITY.md` §11.

For coprime f,k>0 seek a positive integer D dividing pf+k, D≡−1 mod 4fk. This pays by §1 with b=k. To obtain the divisor by common projection, require that a difference of **positive multiples of V,M** be formally proportional to pf+k as an affine function, not merely congruent after evaluation. The coefficients are forced:

    L=3k−2f,    T=k−12f,    LV−TM=2(pf+k).

Thus LT>0 is required (LT=0 gives the two failed supports). Let g=gcd(L,T), which divides 34, and take

    a=V |L|/g,    c=M |T|/g.

Choose Gaussian integers A,B with |A|²=sa, |B|²=sc. Look at **divisors of the content** gcd(Re(A−B),Im(A−B)). For such a D one has D|2s(pf+k), so if D≡−1 mod 4fk and (D,s)=1 there is an actual payment. Otherwise one must check D|pf+k separately. This isolates an exact tie, not simply a divisor of a new shift with an unrelated modulus.

The possible directions already have a restriction. Since V,M are primitive norms, a simultaneous choice at any dilation requires |L|,|T| each to be sums of two squares: a 3 mod 4 prime cannot occur in both because g|34, and the valuations of s would have to be both even and odd. Conversely those conditions give undilated representations by the two-squares theorem since g has no inert primes. Each representation of sa can be split into a Gaussian factor of norm V and one of norm s|L|/g by distributing the split primes; similarly on the other side. Thus the representation search in this formulation neither demands non-existent extra choices at prime V,M nor excludes varying the orientation.

**Coordinate budget (elementary, relative to planar Hermite for the upper bound).** For an already paid D in an admissible direction the least dilation realizing D in the content is between

    D²/(√a+√c)²    and    (2/√3) gcd(17,g) D.

For the lower bound A−B is nonzero and has length at least D. For the upper take initial Gaussian A₀,B₀ with squared lengths m a, m c, m=gcd(17,g), so D|m(a−c). Use the integral linear map z↦A₀z−B₀ conjugate(z). Its determinant is m(a−c). The inverse image of Dℤ[i] has index at most D by Smith form: the product of the two gcd's of the elementary divisors with D is at least D. A shortest nonzero vector z in that lattice has |z|²≤2D/√3. Set s=m|z|², A=A₀z, B=B₀ conjugate(z). The upper bound uses the desired D as input: it **cannot** explain availability of D. In particular with unrestricted s, after the norm-direction filter, the projection sees every divisor already paying, not just certain unusually structured ones.

## 6. A prime–prime input where the minimum is 281

At p=96769 (also the whole-factor stress case in `../z93/CRITICAL.md` §11), V=5693, M=17077 are prime. The least successful s, even allowing **all** representations, both orientations, and all paid divisors of the content, is **281**. Single-engine exact computation, no independent review. This is a minimum for §5 only, not for general Gaussian methods.

Indeed every paying direction gives 4efkd=pf+k+d as in §1. It suffices to take (k,d)=1: a common factor divides pf, cannot involve p since 4efkd=pf+k+d would be impossible for k,d≥p (divide by kd), and then divides f. Conversely in a primitive row (k,f)=1. Enumerate the smaller letter b=min(k,d) and call the larger w. Then (4eb−1)w≤p+b and 4ebw>p, so 4b²−2b≤p and ew≤(p+b)/(4b−1)≤p/b. Up to w≤⌊√(p/b)⌋ the only candidate e is ⌊p/(4bw)⌋+1 since b+w<4bw. For larger w loop e≤⌊√(p/b)⌋ and use the exact interval on w. After checking f and both orientations, 22 primitive unordered rows yield only four norm-compatible (f,k,D):

    (1,20,8799), (5,109,80659), (43,4,2063), (71,2200,6872799).

For each s write A−B=DZ, q=|Z|²>0. Then q≤s(√a+√c)²/D² and

    2 Re(A conjugate(Z)) = s(a−c)/D + Dq = y,
    4asq−y² = (2 Im(A conjugate(Z)))².

The necessary square test excludes all s≤280. At s=281 the third direction admits q=425 and, actually,

    A=3475+6864i,    B=−23344−26144i,    A−B=2063(13+16i).

So the content itself pays: e=3,d=2017, triple (24204,49932804,25178616417). Replay `(ulimit -v 500000; timeout 12 uv run --offline --no-project python -B scripts/z98_seventeen_mix.py)`; integer checks including denominators. This is evidence against expecting the undilated projections, not against the possibility of a pointwise selector.
