## §0
Result: On primitive quaternion orbits approaching the hard point, both Gaussian tests miss but a proportion tending to one by orbit count has actual II₁ payments with the shift parameter and paying prime both power-sized. Label: PROVED (proof sketch rel. strong approximation for SL₁(B), level-uniform congruence spectral gap for O¹ via Jacquet–Langlands and Selberg 3/16, spherical decay and smoothed lattice-point counting, Bombieri–Vinogradov)
Scope: Integer inputs on an orbit, not a prime-counting result or a fixed-prime lower bound. R1b §§5–8: fixed-prime projection bounds (rel. planar Hermite), finite tests and a gap-three whole-arm classification; neither a universal selector nor all-depth sterility or ES for a progression.
Labels R1b: §5 PROVED elementary (upper bound rel. planar Hermite); §6 CERTIFIED (author + Opus replay); §7 whole-arm theorem PROVED elementary; §8 tests CERTIFIED (author + Opus replay). R1c: §10 PROVED rel. standard ideal theory for quadratic orders; §§9,11 finite pressure tests CERTIFIED (author + Opus replay); §11 reductions elementary. No general class-selection step.
R2a §§12–13: identities PROVED elementary; 89→1 instance and unit-orbit misses CERTIFIED (author + Opus replay). Developed with known target; blind shortest-column rule 0/140 guarded or terminal (R2 review §5). R2b §§14–19: §§15–18 PROVED (elementary, Dirichlet for independent starts; §§16–17 only for moves with `2f′b′>ef`, automatic from e=f=1 starts); §§14,19 finite tests EVIDENCE. Terminal exact cancellation from a canonical state with `ef≥2f′b′` remains open; no general ES claim.
Review: cross-model (`data/z98/xreview/REVIEW_SEVENTEEN_OPUS.md`, R1a §§1–4 at cb33228ec, R1/O1–2 applied; `data/z98/xreview/REVIEW_SEVENTEEN_R1B_OPUS.md`, R1b §§5–8 at 666175574, S1–3/O1–3 applied; `data/z98/xreview/REVIEW_SEVENTEEN_R1C_OPUS.md`, R1c §§9–11 at 383bda638, O1–4 addressed; `data/z98/xreview/REVIEW_SEVENTEEN_R2_OPUS.md`, R2a §§12–13 at 34ef0be4a, O1–3 applied; `data/z98/xreview/REVIEW_SEVENTEEN_R2B_OPUS.md`, R2b §§14–19 at a6ecdc0ad, S1 scope correction and O1 applied).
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

## 7. A different direct attempt for ordinary ES: split before selecting the price

Drop 17. Take **any** prime p in the six Mordell classes. At R=(p+3)/4, a divisor r≡2 mod 3 already pays: take R, (pR/r)(r+1)/3, pR(r+1)/3. Otherwise R has all prime factors 1 mod 3 since p≡1 mod 3. Thus R is an Eisenstein norm and p+3 has the shape C²+3B² (multiply the norm by four). This is the standard gap-three test; cf. `../z91/HEIGHT.md` §9. Instead of retaining its prime factors or asking for two different norms in the same frame, vary f with a representation

    A²+3v²=(p+3)f,      A>0,   v≥0,   A,v integral.

For instance one can multiply C+B√−3 by any nonzero t+w√−3 and take f=t²+3w², changing sign if necessary. For each integer u with

    k=3f−3v²−u² >0

this actually **factors** pf+k=(A−u)(A+u), with both arms positive. No prime occurrence in an unrelated factorization has to be presumed. Seek D≡−1 mod 4fk in this product, first trying a whole arm. The representation must have v²<f: this is a narrow angular sector, not automatic after multiplying. In particular |u|<√(3f) whereas A≥√(pf). The initial k=3 window is not the price of this new split.

**Whole-arm theorem (elementary, with a five-entry integer check).** Suppose D=A−u itself pays, writing d=A+u; allowing u of either sign tests both arms. Then necessarily

    (f,k,u,v) ∈ {(1,2,−1,0),(3,2,−2,1),(4,3,−3,0),(7,2,−4,1),(9,2,−5,0)},
    p = 16e²fk² + 4ek(2u−2) + 1,      e=(D+1)/(4fk).

Conversely for any such row with e positive integral, D=4efk−1, d=D+2u positive and p as displayed, reversing gives an exact lift and a payment. Thus only the larger arm (u<0) can pay whole. This is not a classification of all Type II.

*Proof.* The near equality d=D+2u gives the exact index

    j=(k+2u−1)/f=4ek(D−1+2u)−p,       j≡3 mod 4.

But j=3−((u−1)²+3v²)/f≤3, and j>−5 by k≥1 and |u|<√(3f). At j=3 one has v=0, u=1, A=4efk; hence p+3=16e²fk², impossible at p≡1 mod 8. At j=−1, f=1−k−2u≤2√(3f−1), so f≤11. Checking u²+3v²<3f with k=3f−3v²−u² gives exactly the table (script loops through 13 for slack). Now substitute in the index. ∎

**Prime stress where the lift pays.** Take p=376609792609, f=7,k=2,e=28994. Here p≡5 mod 17, V,M and R are *all prime*. The representation (A,v)=(1623659,1) gives (D,d)=(1623663,1623655), exactly priced. This does not claim that some other cheap payment is absent; indeed 43 divides p+1, giving §1's ordinary payment with (e,f,b)=(11,1,1). The constraint j illustrates why simply making v tiny in one norm representation is insufficient.

## 8. Release both arms and test the bridge

Allow **any** divisor D≡−1 mod 4fk of the product, not just an arm. This stronger sufficient criterion is still false as a uniform forcing step, even for prime V,M. At each of 2521, 68209 and 96769, R has no divisor 2 mod 3, yet no choice of f,A,v,u above admits even this relaxed payment. V,M are both prime at 68209 and 96769; at 2521 only V=149 is prime and M=445=5·89.

For completeness the test must include nonprimitive rows. Given a payment, write s=gcd(k,d); by §6, s|f. Normalizing divides k,d,f by s and multiplies e by s², preserving D. Thus for each primitive oriented row (k,d,e,f) enumerate s²|e, putting F=sf, K=sk. K>3F is impossible by construction. K=3F forces the primitive ratio (f,k)=(1,3), so D≡−1 mod 12 divides p+3=4R; this would give a divisor 2 mod 3 of R, excluded here. Check K<3F and every integer

    √(pF+K) ≤ A ≤ √((p+3)F).

Both A²−(pF+K) and ((p+3)F−A²)/3 must be integer squares, exactly the two conditions before testing D, which already divides pF+K. No bounds on the representations except the forced interval. Replay §§7–8: `(ulimit -v 500000; timeout 12 uv run --offline --no-project python -B -m scripts.z98_seventeen_arms)` (single engine, trial primality including the large stress case, exact integer cross-multiplication). No claim that these primes are ES failures.

**Bridge, missing step and next falsifier.** The §5 mechanism plus §1 would suffice only for hard primes 5 mod 17 if one could force a norm-compatible direction and a paid content at *each* such p. By the upper bound this last availability is just a restricted Type II solution requirement; I do not append it as an explanatory hypothesis. The §7 plan instead applies at every Mordell prime and would suffice for standard ES via Mordell away from those classes and scaling from prime divisors. Its missing step was that one of the gap-three lifts has an exact price; the full finite failures in this section kill that step. On any lift the price is the actual class −1 mod 4fk, not a quadratic sign. Neither proof uses an orbit frequency, a halving argument or an inference from failure on a restricted line. F1–4 in §4 still apply to §5; §7 does not use 17 and cannot assert the split at squares (a paid Type II hit would violate T1), nor does its 4fk price imply an 8fk price. No inference at the composite or restricted prime zeros.

**Pivot test: even allowing every prime source fails.** Replace 3 in the source by *any* positive t≡3 mod 4, with no upper bound, and ask for

    A²+t v²=(p+t)F,    K=t(F−v²)−u²>0,    D|pF+K,    4FK|D+1.

At p=2521 the entire list of possible t is

    843, 3267, 8067, 158763, 175563, 1241687, 1590123, 12977163.

All are composite. Indeed enumerate s and the primitive rows as above, and all same-parity factor pairs a,b of pF+K, so A=(a+b)/2. For each v≥0 with v²<F the only possible source is (A²−pF)/(F−v²); conversely a positive integral value 3 mod 4 yields a valid lift. See `all_sources` in the same replay. This refutes a *prime-source* version even allowing new representations, not just multiplications of old ones, **only at 2521** (M composite, R prime). The R1b Opus replay §4 found prime sources already with m=1, t≤2p at both prime–prime inputs: at 68209, (t,A,v,F,K,D)=(19211,493,1,3,6,143); at 96769, (2711,443,1,2,7,391). There is a genuine cross-gap success: t=843 gives X=(p+t)/4=29² with no direct completion (the divisor residues of pX contain no opposite pair mod t), yet A=58,F=1,v=0,u=29 produces K=2, D=87, d=29.

**Next falsifiable pivot.** Try a rational rather than integral lift, first with denominator m=2. Replace F by m²F in the norm, require A²−u²=m²(pF+K), and insist on the *original* price after dividing by m². This gets past the last obstruction at 2521: take t=599 prime, F=1, A=109, v=1, u=41. Then (109−41)(109+41)/4=2550, K=29, D=1275≡−1 mod 116 (trial-divide 599 up through 23 and check 109²+599=4·3120). This does not force the price. The prime–prime examples do not test the additional freedom since m=1 already suffices. Any positive approach needs a reason to get the class with the residual factors *after removing the square*. This is not proposed as a hypothesis: assuming an already paid lift would assume a restricted solution.

## 9. R1c. Early kill for the rational-lift plan

**Single-engine exact check.** The general implication for every hard p fails at 14401≡121 mod 840 (not a 5 mod 17 input). Here R=3601=13·277 has no divisor 2 mod 3; no prime t≤2p, t≡3 mod 4, pays via the §8 lift with m=2. This includes m=1 by doubling A,u,v. Replay `(ulimit -v 500000; timeout 12 uv run --offline --no-project python -B -m scripts.z98_seventeen_lift)`. Use §8's normalization to exhaust all paid rows; enumerate equal-parity factors of m²(pF+K) to recover A,u. Set H=m²F. Then v²<H and t=(A²−pH)/(H−v²), with A²≤3pH. This checks every possible representation, not a selection by ideal class. The cutoff matters: the R1c review gives prime t=33967 at m=1 with (F,K,D,A,u,v)=(17,1206,246023,528,181,4) and prime t=11027 at m=3 with (3,82,3935,641,146,5). For arbitrary m the input to this inverse construction is a paid divisor already: I have no independent way to force that divisor by picking a lift, so drop the route.

## 10. R1c pivot: force the price by reducing a norm-square

Return to **any** prime p in the six Mordell classes. This attempt uses a real quadratic order, independently of the Gaussian products and the §§7–9 square lifts. In the Type II equation `pf+a+b=4efab`, put s=(a+b)/f. Then

    p² = s²+4e(p−s)ab.

I tried running this backwards *without* knowing s, choosing a level B in place of e(p−s). Factoring p²−s² gives two possible signs and can scatter a composite level between them. The following interval allows only one sign and actually forces payment. In particular it does not merely impose a congruence on a prospective divisor. Compare `Z70_CLASS.md` (class-group barriers) and `../z94/SIMULTANEOUS.md` §§5–6 (different Vieta and Pell problems).

**Proposition (elementary apart from the standard split-prime ideal interpretation in quadratic orders).** Take any prime r with p/3<r<p/2 and any integers e,f≥1. Put

    B=2er,     Q=Bf²,     D=B(Q+1),     O=ℤ[2√D],
    λ=1+2Q+2f√D.

D lies between (Bf)² and (Bf+1)². Assume p∤D. The following are equivalent:

1. p splits in O and an ideal above p has order two in the narrow class group.
2. There is a totally positive α∈O of norm p² with α∉pO.
3. There exist positive integers a,b with `4efab=pf+a+b` and `(a+b)/f=p−2r`.

In fact (3) implies p∤D even without assuming it. In this case the prime above p has order two even in the ordinary class group, not order one.

*Reduction and forcing, (2)⇒(3).* The unit λ has norm one and is >1 in the embedding used here. Multiply α by an integral power of λ to get p<α<pλ (an equality would imply α∈pO). Write α=x+2y√D. Then

    fα=a+bλ,    b=y,    a=fx−(1+2Q)b,    s=(a+b)/f=x−2Bfb.

Both a,b are positive: α>p gives α>conjugate(α), and α/p<λ gives α/conjugate(α)<λ². Taking norms gives `p²=s²+4Bab`. In particular s is an odd positive integer <p. Now r divides p−s or p+s. In the first case p−s=2r since it is even and <3r. In the second, p+s=4r since it is even and lies between 2r and 6r. But then `ab=(p−2r)/e` and

    4r−p=s≤a+b≤ab+1≤p−2r+1,

so 6r≤2p+1, impossible as 3r≥p+1. Thus **p−s=2r**. Cancel it to obtain `p+s=4eab`, an actual Type II payment with denominators eab, peaf, pebf.

*Conversely* given (3), take α=(a+bλ)/f. This belongs to O, is totally positive of norm p² and has 0<b≤ab=(p−r)/(2e)<p. Thus α∉pO, and p∤B. Modulo p we have `Q+1≡1−ef(a+b)` and `4efab≡a+b`. Hence p|Q+1 would imply p|(a−b)², i.e. a=b. Then 4ea²−p divides 2a and is coprime to a, hence equals 1, impossible mod 4.

*Ideal interpretation.* Since p∤disc(O)=16D, invertible ideals over p behave as in the maximal order. In (2) p must split and (α) is the square of a prime above p. Conversely narrow order two gives such a generator. To rule out order one even in the ordinary group, suppose α=εξ² for ξ∈O of norm ±p and ε a totally positive unit. The real coefficient of λ is 1 mod 2B. Moreover λ generates the totally positive units: any unit >1 of norm one in O is >4√D, by subtracting its conjugate, and (4√D)²>λ. Thus λ cannot be a proper power of the positive generator (equivalently, reduce by powers of λ; if a unit lies strictly between 1 and λ so does its quotient into λ, contradicting this bound). The scalar coefficient in O is multiplicative mod 2B, and the scalar coefficient of ξ² is ±p mod 2B. Hence s≡±p mod 2B. But `0<p−s<p+s=2(p−r)<4r≤2B`. Contradiction.

This explains a selection difficulty: constructing a generator of norm ±p and squaring it can **never** give the required class. One needs nonprincipal two-torsion at this specified split prime. In fact no ξ=x+2y√D of norm ±p exists at these levels (R1c review §3): reduce |ξ| into [√(p/λ),√(pλ)] by unit powers, so 4|y|√D≤√p(√λ+1/√λ)=2√(p(Q+1)), forcing |y|≤√(p/(4B))<1.

## 11. Trying to force the class, and an exact denominator bill

**First falsifier.** The prime-r restriction is too strong for a literal all-hard-prime claim. At 3361 the two primitive Type II rows (a,b,e,f)=(1,29,29,10),(5,34,5,1) have r=1679,1661 respectively, both composite. Removing a common factor from a,b,f as in §8 preserves s and hence r. This agrees with the exceptional behavior recorded in `FRONTIER.md` §4.14; no ES failure is claimed. A sufficient guard for composite r in the same interval is that the only odd j in (0,p) with

    4B | p²−j²,    fj ≤ (p²−j²)/(4B)+1

is p−2r: s must be on this list by the reduction. Both 3361 rows meet that guard with unique roots 3,39 respectively. At p=2521,68209,96769 the prime-r test itself pays with (r,e,f) respectively (1249,2,7),(33937,1,1),(48259,7,2). For replay one need test only 1≤b≤p²/(4B) by ab=(p²−s²)/(4B), checking x²=p²+4Db² and a=fs−b>0, s=x−2Bfb. This verifies the actual two-torsion by §10, not just genus conditions.

**Ambiguous form attempt.** Rather than trying p itself as a norm, split D=dc with d,c positive integers and seek integral X,Y with

    d X²−4c Y²=−p.                                                  (11)

Then `(dX+2Y√D)²/d` belongs to O, is totally positive of norm p² and is not in pO (if p divides XY then it divides both by (11), impossible). Thus this pays *before* selecting any divisor of pf+a, provided the §10 guard holds and p∤D: the resulting divisor would be 4efa−1, since pf+a=b(4efa−1). The level is still moving. At p=68209, r=33937, e=f=1, use d=18427791,c=250, X=1,Y=136. This makes b=272 before any reduction and yields a=63. This suggests choosing a level where (11) has a primitive local solution at every prime and trying to remove the rational denominator by reduction.

There is an exact check against circularity. Allow all divisor pairs d,c, without a coprimality restriction. At any guarded level with p∤D, **integral** (11) is equivalent to (3) with an even letter among a,b. Indeed its initial y is 2XY. Multiplication by λ or λ⁻¹ preserves even y when f is even; if f is odd then a+b=fs is odd anyway. Conversely orient b even in (3) and take

    d=r(2efb−1),    c=2e(2efa−1),    X=1,   Y=b/2.

Here (2efb−1)(2efa−1)=1+ef²(p−s)=1+Q and d−cb²=2efb(r−2eab)+2eb²−r=−p. At the second 3361 row this gives d=563079,c=490,Y=17. Thus asking only for the existence of an integral pair (even with X=1) is *not* an independent hypothesis; the intended extra input would have to be a constructive elimination of a denominator.

**Failure even with unit reduction and local integrality.** At p=3361, r=1123, e=f=1, D=5046762=23583·214, p splits, but

    23583 X²−856 Y²=−3361 Z²

has least positive integral Z equal to **89**, at X=549,Y=2887. Nevertheless (11) has integral solutions locally everywhere. At 2 take Y=0 (−3361/23583 is 1 mod 8); at each odd q|D take the variable with unit coefficient, since −3361 divided by that coefficient is square mod q (q=3,7,107,1123). At p use (D/p)=1 and a nonzero solution of the reduced homogeneous binary equation. All those odd places lift by the nonzero derivative. At other odd primes use the surjective norm on a quadratic finite field or split algebra and lift; real solubility is immediate. The rational point with Z=89 is itself a direct check away from 89.

To prove minimality multiply θ=dX+2Y√D by powers of λ; the coefficient lattice is invariant in both directions since d|D. Arrange

    Z√(dp/λ) ≤ |θ| ≤ Z√(dpλ).

Its conjugate has the opposite sign, so |X|≤Z√(pQ/d) by subtracting magnitudes and using (√λ−1/√λ)²=4Q. Exhaust this finite range for each Z≤89, checking `(dX²+pZ²)/(4c)` for an integral square. This checks arbitrary heights, not a naive search cutoff on X. Replay all §11 checks: `(ulimit -v 500000; timeout 12 uv run --offline --no-project python -B -m scripts.z98_seventeen_norm)`.

**Bridge, screens, decision.** For each hard prime p, a level passing the guard with p∤D and an integral (11) imply a positive triple by §§10–11. The ordinary prime reduction and Mordell would then give standard ES. No such supply is established. In particular postulating (2) in §10 for a prime r is exactly postulating a restricted Type II solution by that proposition, *and false uniformly* at 3361. The local (11) plan fails even to force a single selected class. The test respects the numerator: norm reduction produces p+s=4eab, not 8eab. It uses p prime in ideal splitting, and primitive norm p² is not forced at odd squares. No conclusion on the F2/F3 panels or any one F4 line; the F4 exception 3361 was tested explicitly. The tie is now the nonprincipal two-torsion condition at the very p of the equation. No p-average or magnitude estimate of the number of classes can supply it.

**Falsifiable next pivot.** Try a change of level before reducing a nonunit denominator. In the 89 example replace d,c first by another coprime divisor pair of the same D, then allow another r,e,f passing the guard. Keeping r=1123,e=f=1 cannot possibly solve (11) by any divisor swap by §10 and the full 3361 rows. Test whether a nonconstant change of level can decrease Z *while retaining a point* (not just local solubility), with no paid row as input. A necessary stress case is a change to a composite-r level at 3361. Without a transfer producing the integral coefficients at the new level I would retire this approach, not append a class-group hypothesis.

## 12. R2a: a level change from the original point at 3361

**Column rule (elementary).** Start with §11's rational point for e=f=1, with r and L,H positive and

    LH=2r+1,  d=rL,  c=2H,   rL X²+pZ²=8H Y²,   X,Y>0,  Z>1.

Take U=4Y−LX>0 (equivalently LX²<2pZ²). Set

    A=2Y,   C=(X+HU)/2,   P=4C−X,
    M = [[A,C],[U,P]].

C is integral by parity. Direct substitution yields det M=4AC−AX−CU=pZ²: indeed 4A−U=4Y+LX and H(16Y²−L²X²)=2pZ²−LX². Seek a short nonzero (i,j) with M(i,j)ᵀ divisible by Z in both entries. The lattice has index ≤Z by Smith reduction (Z² divides the determinant), so some such vector has squared length ≤2Z by pigeonhole on [0,⌊√Z⌋]². Take the positive absolute value h of the first quotient, skipping zero. Try **c′=2h**. The rule is to use this number as the coefficient of a new form, not to divide an already found solution by Z.

To find the companion, split h=e′H′ with 2e′ | H′+1, choose f′a=(H′+1)/(2e′) in positive integers, and put u=2H′+1. For 0<z<Z test

    2u | p f′ z²+a,    Y′=(p f′ z²+a)/(2u),    b=2Y′.

This is the actual remaining divisibility. When it holds, u=4e′f′a−1 gives p f′ z²+a+b=4e′f′ab. Therefore s=(a+b)/f′ is integral, s=4e′ab−pz², and r₀=(pz²−s)/2 is a positive integer (2e′ab>s since a≥1,b≥2). Define

    B′=2e′r₀,   d′=r₀(2e′f′b−1),   c′=2h,   X′=1.

The algebra at (11) gives **both** c′d′=B′(B′f′²+1) and 4c′Y′²−d′=pz². At z=1 this immediately supplies the usual triple. Also test the guard at the **original p**, not at pz²: require p∤B′(B′f′²+1), try every r′|B′/2 in (p/3,p/2), retaining primes or the singleton guard of §11 with B′,f′. A successful r′ interprets the new form with e″=B′/(2r′); there is no promise that e″=e′ or that a successful r′ exists. A decrease here refers to a presented denominator; for the §11 input we know the starting denominator is minimal.

**Actual run, no paid row input.** At p=3361,r=1123,L=21,(X,Y,Z)=(549,2887,89) one gets U=19 and M=[[5774,1291],[19,4615]]. The unique shortest direction up to sign is (−4,1), producing (−245,51); this also follows from i≡−4j mod 89. At h=245 the only possible e′ are 1 and 5. For e′=5 take f′=1,a=5, u=99. Then 3361+5=198·17, so **Z drops from 89 to 1**. The actual new coefficients are

    B′=16610,   d′=563079,   c′=490,   (X′,Y′)=(1,17),
    563079−4·490·17²=−3361.

The guard is the composite r′=1661 with singleton s=39 verified in §11. The other hit (e′,f′,a,z)=(5,5,1,79) gives B′=103820610 and fails the guard. The coefficients 563079 and 490 are exactly the §11 circularity image of the unique even-b row at 3361; both 3361 starts below reach h=245. This example was developed knowing the desired output, not blind evidence for success elsewhere. The R2 Opus review §5 found zero terminal or guarded nonterminal releases among 140 blind shortest-column starts (two unguarded only). The algorithm itself only uses the nonintegral start; there is no call to the paid-row enumerator. Even the short-vector choice is fixed before testing divisors of h.

**Pressure.** Shortest need not work. From (p,r,L,X,Y,Z)=(3361,1453,51,61,778,9) the shortest is (1,2), h=186, no receiver. The first hit by squared length is at 122 via (1,11), h=245. At (2521,1237,3,1,2,3) the shortest is (1,1), h=689. The first hit instead requires squared length **43265**: (208,1), h=965, z=1, B′=2466, d′=28359,c′=1930,Y′=2, with composite guard 1233. Both inputs have prime source guard; their stated Z need not be minimal. Replay `(ulimit -v 500000; timeout 12 uv run --offline --no-project python -B scripts/z98_seventeen_drop.py)` (one engine, exact, checking both entries and all divisors, all z below Z; enumerate the disk up to the exhibited length, up to simultaneous sign). No minimality statement for other projection rules.

## 13. R2a. Does the new coefficient actually come from the old arithmetic?

**Freedom and its limit.** Discarding shortness is circular when gcd(A,C)=1. Every h can then be imposed by Ai+Cj=Zh, and the second congruence follows since multiplying Ui+Pj by either A or C gives a multiple of Z by the determinant. Prescribing h from an already paid row and rationalizing it this way is no progress. Conversely the shortest search in §12 fixes the vector independently of testing receivers. The new price at h, including 2-adic integrality, is not guaranteed by the short-vector bound. In particular with z=1 and the guard, every success has c′=2e′(2e′f′a−1) as in §11. Even allowing z>1, a successful receiver places the **actual** product `p f′ z²+a` in the required class, not merely its sign.

**All unit translates.** Apply λ of §10 to the signed input dX+2Y√D before taking the column. This replaces (X,Y) by `((1+4r)X+8H Y, rL X+(1+4r)Y)` and left-multiplies M by

    T = [[1+8r,−2r],[−4,1]] ∈ SL₂(ℤ).

Hence even if signs are unrestricted in the source, the short direction lattice does not change. For each fixed vector, writing (x,y) for its original divided column, the signed first coordinates xₙ on all translates have x₀=x, x₁=(1+8r)x−2r y, x₋₁=x+2r y, and recurrence xₙ₊₁=(2+8r)xₙ−xₙ₋₁. In particular xₙ≡x mod 2r. There is also a height cutoff. For a receiver `h=e′(2e′f′a−1)<2e′²a(a+b)≤4(e′ab)²` because f′≤a+b. Since a+b≤ab+1 and pz²=4e′ab−s we have 3e′ab≤pz²+1, so h<p²(Z−1)⁴ for any strict decrease.

At **both** shorter stress starts in §12 (Z=3 at 2521, Z=9 at 3361), neither side of the unit orbit of the unique shortest direction gives *any* strict receiver. In the first case only h=689,6809137,10585 remain below the bound; in the second only 186,113520,1319783334,2048916,23820697230. Both |x₁| and |x₋₁| exceed |x₀| and the recurrence gives strict growth thereafter outwards. See `unit_test` in the §12 replay. This concerns the orbit by λ powers and simultaneous sign, not all changes of the form. It kills even the attempt to force a decrease by waiting for arbitrary powers at the short vector.

**An invariant for a possible next step.** Orient (i,j) so that M(i,j)ᵀ=Z(h,t)ᵀ with h>0. There is a second, exact constraint independent of the unit exponent:

    2h²+4rht−r t² = p F,     F=L i²+(4r+2)ij+H j².

Expand using the source equation and LH=2r+1 (the left side is −det[(h,t)ᵀ,T(h,t)ᵀ]/2). In the receiver trial set E=e′f′²z². Then

    F(1+4Ep) = F + 2E[(2r+1)e′²−2r(t+e′)²]
                 + 2E(2h+e′)(2h−e′+4rt).

Thus an **exact cancellation** of the first line with (F,u)=1 forces u|1+4Ep. This gives u|pf′z²+a by multiplying the latter by 4e′f′, a unit modulo u; the condition for 2u is then just pf′z²+a even. This is a more restrictive test, not a conjectured universal law. For example F is odd at the shortest 89→1 hit so that hit cannot be explained this way. **Early kill of exact cancellation for the last step.** In fact at z=1 this cancellation can pay only at t=−2e′ and u+v−2=8r, where v=4e′f′b−1. Indeed uv=1+4Ep, so substituting the cancellation value of F and cancelling 2Eu gives

    2r t [(t+2e′)v−2e′] = e′²(u+v−2).

The right side is positive, but less than 2r e′v: since v≥3e′f′b and b=2Y′≥2 (so (a+b)/b≤ab) we have e′(u+v−2)/v≤4e′(a+b)/(3b)≤4e′ab/3≤4(p+1)/9<2r. The left side is nonpositive on −2e′<t≤0 and at least 2r e′v for t≥1 or t<−2e′. The remaining endpoint gives the stated equality. At 3361 the only even-b row has u=99,v=679 (both primitive rows have squarefree e so no rescaling); thus even changing direction cannot force a terminal payment this way. Relaxing to arbitrary divisibility of the first line when (F,u)=1 would merely assume the original odd price. A falsifiable next pivot is to look instead for a **nonterminal** cancellation z>1, keeping the guard: the estimate used p rather than pz² and no longer kills this. Test it first at Z=3 on 2521 (only z=2) and Z=9 on 3361, requiring the actual new point to admit another step.

**Bridge and gap.** The 3361 descent is genuine at one input. It does not show existence of a suitable source at every hard p, nor a uniform change at a nonintegral point. To prove standard ES one could supply such starts across the six Mordell classes and force strict moves to Z=1 with the guard maintained and with the hypotheses of each next move preserved (the new level need not have e=f=1, so the present rule does not even iterate in that generality). The base payment is literal, then use Mordell and scaling. No such supply or descent principle proved. F1–4 and B1–6: there is no square-blind existence step or p-average; the 4efab identity is not for 8, no implication from composite or restricted zeros, and 3361 is explicitly tested. Shortness, the invariant and the guard alone have not forced 2u|pf′z²+a in general.

## 14. R2b. Nonterminal cancellation, without any direction cutoff

For the proposed test at 2521 and 3361, §13 requires

    2r | e′²(u+v−2),    u=4e′f′a−1,  v=4e′f′b−1,
    p z² f′+a+b=4e′f′ab,    b positive even,   1<z<Z.

There is **no** such row even without imposing the guard or membership of the source lattice. At 2521, r=1237, Z=3 the only trial z=2 has no row at all. At 3361, r=1453, Z=9 the counts before the 2r check for z=2,…,8 are 2,18,2,28,18,47,24, all zero afterwards. Exact single-engine check: `(ulimit -v 500000; timeout 12 uv run --offline --no-project python -B -m scripts.z98_seventeen_cancel)`. Indeed writing n=pz² and c=4e′a gives n/c<b≤(n+a)/(c−1), hence 7e′a≤(8e′−1)a≤n+2 since b≥2. The quotient (a+b)/(cb−n) must be a positive integer f′. There is no normalization assumption at the composite n.

## 15. Remove the guard between moves and supply starts independently

The output of a successful column test already satisfies an exact relation. Work directly with states of positive integers

    n=p Z²,   nf+a+b=4efab.                                    (15)

It is enough to get to Z=1, as (15) then gives the triple eab, peaf, pebf. At Z>1 this is **not** an ES payment at p. A nonterminal state need not have p as a split prime in any auxiliary order. We may allow *all* these states before a move, with no parity condition. In particular every §12 receiver is eligible for the next move, even if its B′ lacks a guard. This addresses repeatability of the input format, not existence of a next output.

**Supply, not using any solution (relative to Dirichlet).** For any hard p take a prime q≡3 mod 8 with (p/q)=−1, using reciprocity and Dirichlet. Put e=f=1, a=(q+1)/4. Solve 4pZ²≡−1 mod q (possible since (−p/q)=+1), choose an odd representative Z>1, and set b=(pZ²+a)/q. This is a positive even integer and (15) holds. No upper bound on the start is needed if there is true strict descent. The character condition is unavailable at odd squares.

**The same column arithmetic.** Write s=(a+b)/f, r=(n−s)/2>0 (an integer since s=4eab−n). Use

    L=2efb−1,   H=2efa−1,   LH=1+2er f²,
    M = [[b,a],[1,4efa−1]],     det M=pf Z².

Indeed at even b this is the §12 construction with X=U=1, Y=b/2 and the general e,f: rL+pZ²=2eH b². No need to divide b by two for the matrix. Define (h,t)ᵀ=M(i,j)ᵀ/Z integral with h>0. Equivalently **h=bt−pf Z j**, i=Zt−(4efa−1)j. Direct expansion gives

    2e h²+4efr ht−r t²=p F,     F=L i²+2LH ij+H j².

For example the two pure coefficients before division by Z² are LpZ² and HpZ² by applying rL+n=2eH b² in both orientations; the mixed one is 2LH pZ².

This column image already includes all unit translates. More explicitly the action on (h,t) corresponding to §13 is

    T = [[1+8er f²,−2rf],[−4ef,1]].

It has determinant one and preserves the quadratic form on the left. For the norm action, use d=rL, c=2eH as in §11: multiplying dX+2Y√D by λ gives X′=(1+4erf²)X+8efHY, Y′=rfLX+(1+4erf²)Y. Consequently `(2Y,4efY−LX)` transforms by T. For the full matrix write A=2Y, U=2efA−LX, C=(X+HU)/(2ef)=HA−rfX and P=4efC−X, specializing to A=b, U=X=1, C=a at the canonical start. Substitution gives C′=C+2rfX and P′=P−4efC, i.e. the second column (C,P) transforms by T as well. For h≡bt mod pfZ, the new first coordinate minus b times the second is congruent to `2ft(4erfb+2eb²−r)=2ft nL≡0`. Thus T preserves the same image lattice, with equality by unimodularity. Unit waiting does not supply an escape from the following statements.

## 16. A repeatability test stronger than individual misses

Consider a strict transition from (15) to another such state, now priming all target letters and writing z<Z, b′ even. Put u=4e′f′a′−1, v=4e′f′b′−1, h=e′(u−1)/2, E=e′f′²z². Thus 1+4Ep=uv. The analogue of §13 is

    F(1+4Ep) = F+2E[e e′²−4efr e′t−2r t²]
                 +2E(2h+e′)[e(2h−e′)+4efr t].

Here exact cancellation means the first line on the right vanishes. We even omit (F,u)=1, and require an actual receiver, not an unpaid formal cancellation.

**Proposition (elementary, scope corrected after R2b review).** Assume `2f′b′>ef`, equivalently `v>2efe′`. This is automatic from the §15 supply starts e=f=1, not assumed for their successors. Every such exact-cancellation transition has

    t=−2ef e′,     e′f′(a′+b′)=1+2er f²,     f | z,      f′≥3 odd.

In particular no two consecutive strict exact-cancellation transitions satisfying this hypothesis on both moves can end at denominator one. The second move would require its source f to divide 1, whereas the first produces f′≥3. This includes every source direction regardless of length or of any guard.

*Proof.* Substitute F from the first line and cancel 2Eu, obtaining

    2r t [(t+2ef e′)v−2ef e′] = e e′² (u+v−2).

We have s≤ab+1≤(n+4)/3, so 2r≥2(n−2)/3. As in §13, using b′ even so b′≥2 and (a′+b′)/b′≤a′b′, we have e′(u+v−2)/v≤4(pz²+1)/9<2r. The right side in the display is positive and less than 2r e e′v. For t≥1 or t<−2ef e′ the left side is at least 2r ef e′v; for −2ef e′<t≤0 it is nonpositive because the bracket is at least v−2efe′>0. This forces t=−2ef e′ and then u+v−2=8er f², giving the second equality. Thus e′f′ is odd and coprime to f. Since e′(a′+b′)≤3e′a′b′/2≤(pz²+1)/2 and 2r≥2(n−2)/3, we get f′>1.

Finally h=bt−pf Zj is divisible by f. Hence 2f|u−1 and then 2f|v−1 by their sum. Consequently 4f² divides (u−1)(v−1)+u+v−2=4p e′f′²z². Coprimality with e′f′ and squarefreeness of p give f|z. ∎

There is even forced growth `f′≥4(n−2)ef²/(3(pz²+1))`. The obstruction arises from the *actual* new state and persists without the prime-r restriction. It does not exclude escaping from (15) by a different kind of move.

Without the hypothesis the sign argument leaves the window `−2efe′<t<−2efe′+2efe′/v`: there the bracket and t can both be negative. The remaining steps cannot be inferred in that case.

## 17. No terminal exact cancellation when 2f′b′>ef

**Theorem (elementary).** At a hard prime p, no exact-cancellation move in §16 from (15) with `2f′b′>ef` can have z=1. This includes every integral direction, without any bound on the old Z. The condition must hold on the terminal move itself, in the chosen orientation. The actual §12 success was neither a move from this canonical format nor an exact cancellation.

*Proof.* Suppose otherwise. By §16 we have f=1, t=−2ee′. Set

    A=a′,   B=b′,   S=A+B=f′s′,          P=2e′f′A,   R=2e′f′B,
    d=2eb−1,   c=2ea−1.

Thus P,R are positive even, d,c positive odd. Now

    dc=1+2er=e′f′S,         PR=e′f′²(p+s′)≡dc mod p.

The first identity is the sign cost of cancellation. The column equation supplies more: h=e′(P−1)≡bt=−2ee′b mod p. Since e′≤e′AB≤(p+1)/3 and f′≤S≤AB+1≤(p+4)/3, p does not divide e′ or P. Consequently

    P+d=pK,          R+c=pJ

for positive integers K,J. It matters that the complementary quantities c,d are positive *integers*, not just residue labels. Multiplying the first equality by 2B and the second by 2A gives

    2Bd=pm−S,   2Ac=pn−S,    m=2BK−f′,   n=2AJ−f′,

with m,n positive integers. Since 4ABdc=f′S(p+s′), multiplication and cancellation give

    p m n=S(m+n+f′).

Hence m+n+f′=wp for an integer w≥1 and mn=wS. But m+n≤mn+1, so w(p−S)≤1+f′≤1+S. This contradicts p>2S+1 by the displayed bound S≤(p+4)/3 and p>11. ∎

Thus finishing from (15) by exact cancellation would require `ef≥2f′b′` on the final step. The no-go uses that particular method of ensuring the price, not the mere integrality of a point in the new order or absence of Type II payments at p.

## 18. Could a noncanonical seed finish directly?

A §12 seed need not have the canonical denominator-one letters X=U=1. The proof of §17 would then want the complementary numbers d=LX/U, c=HU/X instead of integers (local names here, not the norm coefficients of §12). In fact for a terminal exact cancellation §§12–13 give

    dc=2r+1=e′f′S,      PU+LX≡0 mod p,

where P=2e′f′A, S=A+B as in §17. The congruence follows from U h−A₀ t≡0 mod p with A₀=2Y, t=−2e′, h=e′(P−1) and 2A₀=LX+U. If both d,c are integers, the very same contradiction applies: since 2r+1=e′f′S is coprime to p, p∤LH, and one may first divide X,U by gcd(X,U) in the congruence **provided that gcd is prime to p**. Here impose that proviso (e.g. at any primitive seed with p∤Z, for which p|X,U would imply p|Y and then p²|pZ²). Then p∤U after division, since p|U would imply p|X. Thus P+d≡0 and the rest of §17 follows. This argument does not exclude arbitrary rational d,c.

There is a separate direction constraint even without the proviso. Put M=LH=2r+1. A direct terminal cancellation requires

    L i²+2Mij+H j² = −2e′³f′²,       M=e′f′²s′.

Indeed t=−2e′ makes the squared term in §13's first line unchanged. Every negative value −N of this form satisfies N≥M−1. For a useful sharper test, write x=|i|, y=|j| (the signs oppose) and reduce to x≤Hy, y≤Lx by reflecting x to 2Hy−x or y to 2Lx−y whenever decreasing. The new letter is positive by negativity of the form, so this terminates. Then Lx/y+Hy/x≤M+1 by convexity on [1/L,H]. Consequently

    N≥(M−1)xy,       (Mxy−N/2)²−M(xy)² = ((Lx²−Hy²)/2)².

In particular s′≤2e′²+1/(e′f′²), so **e′=1 is impossible**: s′≡3 mod 4 and equality at s′=3 would force f′=1, M=3. This test is specific to the chosen cancellation. Trying to manufacture a source *after* fixing a Type II solution would again reverse the quantifiers. In particular the independent starts of §15 do not supply a noncanonical source with the fractional coefficients needed to bypass §17.

## 19. Dropping exact cancellation instead

There is a simple genuine contraction on (15) that needs no cancellation identity. For a common divisor g>1 of a,b,Z, use `(a/g,b/g,e,fg,Z/g)` in (15) by dividing the original equality by g. This absorbs a factor 2 of even Z as long as a letter is even (the other is then even too), but odd letters may remain. Independently if g|Z and g²|e one can replace e,f,Z by e/g²,fg²,Z/g. Neither step treats a general primitive state.

Another attempt is to keep only one factor of the known product

    (4efa−1)(4efb−1)=1+4ef²pZ².

For instance with q≡3 mod 4 prime dividing the product when e=1, replace fZ by its least absolute residue at q. If this gives 0<z<Z, then e′=f′=1, a′=(q+1)/4 and b′=(pz²+a′)/q are an actual descent to (15); no parity is needed. This is a true divisor transfer at the same p, not the use of a unit orbit. It can fail intrinsically at the very last step even after allowing either sign and arbitrary coefficients.

**Sharp obstruction at denominator two.** For the hard prime p=2521≡5 mod 17, take e=f=1, Z=2. Now 16p+1=11·19·193. The two labels must be 3 mod 4, so (up to order) they are (11,3667) or (19,2123), both giving valid states, with both letters odd. Every actual denominator-one row of (15) has both its labels coprime to this entire product. In fact the primitive rows in §8 have labels 47,87,111,1275,1931,8903, unchanged under any nonprimitive scaling, and no label even equals any of the four old ones modulo p up to sign. This also covers inverses since each partner is inverse mod p. Replay `support()` in the §14 command. Thus neither retaining a factor nor transporting an old label by sign and inversion can give a strict step here. This only tests those preservation rules, not arbitrary simultaneous changes of both labels or a Type I exit.

**Decision / bridge.** A forced descent on (15), starting independently by §15 and finishing at Z=1, would give Type II at every hard prime, hence standard ES via Mordell and scaling. The guard and the existence of initial states are no longer the missing inputs. The decisive missing step is a rule that **changes both labels** and forces the exact positive divisibility independently of any known output. Exact column cancellation cannot finish from a canonical state if `2f′b′>ef` (in particular from a supply start); the complementary case remains open and the cheap alternatives above can already die at Z=2. Without such a new mechanism I would **retire the lane**, not run another round enlarging the column or level search. A concrete falsifier for a proposed replacement is whether it can leave both old supports at 2521 while producing the complete new denominator-one identity without taking a paid row as input. The R2a known-target hit at 3361 does not meet that general need.

F1–4 and B1–6: the supply uses a prime nonresidue and the last-step contradiction uses primality at the fixed input, not a local inference at odd squares. The numerator 4 occurs in (15) and in both complementary products; there is no halving rule or prediction for the 8 failures. No claim is made for composite zero panels, a fixed star line or any class selected by averaging. All descents require integral coefficients at the original p; merely postulating such a terminal output would assume a restricted solution.
