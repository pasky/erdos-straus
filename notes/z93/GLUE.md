## §0
Result: Both signs mix on inverse gluing at a prescribed prime, with even a power-large paid middle digit possible in most chunks; paired dilates give one-wing projections (§3) and a separated short list (§4). Label: PROVED rel. Tao's noncommutative BSG, Helfgott's product theorem for SL₂(F_p), Frobenius' dimension bound (derived below), and (§4) Selberg/Vaaler approximation.
Scope: Partial digits, **not** a new upper bound on λ yet. No ES result.
Review: §§1–3 cross-model `data/z93/xreview/REVIEW_GLUE_OPUS.md` at 43f206b6e (W1–W3 scope/wording incorporated); later sections none.
Triage: NULL
STATUS delta: none

# Twisting the gluing, before trying to close the gap

## 1. Prescribed prime, no per-interval character estimate

Let χ be Legendre mod the prescribed odd prime p. Here is a twist of the **counting** step in `ZAREMBA_TRANSFER.md` §§1,4. It does not import either 2026 preprint. The representation, not the underlying permutation action on the projective line, is essential.

**Twisted boxes.** Fix 0<s<1. For arbitrary unions A,B of intervals in [1,p−1] of lengths ≥p^s (disjoint within each union), and either sign e,

    #{a∈A : a⁻¹∈B, χ(a)=e} = |A||B|/(2(p+1)) + O(p^(−c) √(|A||B|)),           (1)

for some c=c(s)>0. In particular these are asymptotics at density p^(−d) on each side for d<c. Nothing here says one interval of length p^s contains a nonresidue.

**Proof.** Write G=SL₂(F_p), U_j for upper translation by j, S=[[0,−1],[1,0]], H=⌊p^(s/2)⌋. Let μ be the law of U_j S U_k for independent uniform j,k∈[1,H]. In every unitary representation without invariants

    ‖ρ(μ)‖op ≤ p^(−c₀(s)).                                                   (2)

Here are details to specify exactly what growth input is needed. A coset gL of a proper subgroup receives ≤1/H mass. Indeed if two k for a fixed j work then L contains the full upper unipotent group (prime field); if a second j occurs then it also contains, after cancelling upper translations, a nonidentity lower unipotent, impossible. The same bound holds for right cosets by conjugation and persists under convolution. Put ν=μ*μ̌, with check denoting inversion, so its operator is positive and self-adjoint.

For clarity derive the flattening step. Let P=‖π‖₂ (unnormalised counting norm) for a probability π with ‖π*π‖₂ ≥ P/K, K large. Restrict π to B={P²/K⁴ ≤ π ≤ K²P²}. The discarded light part has ℓ² norm ≤P/K², the heavy part ℓ¹ norm ≤1/K², so Young's inequality costs at most 4P/K² from the convolution norm. Hence ‖1_B*1_B‖₂² ≫ K^(−10)P^(−6) ≥ K^(−22)|B|³, using |B|≤K⁴/P². By the noncommutative Balog–Szemerédi–Gowers theorem in approximate-group form (Tao, *Product set estimates for non-commutative groups*), some K^O(1)-approximate subgroup D has size ≪K^O(1)|B| and a translate gD meets B in ≫ K^(−O(1))|B| points. Thus π(gD) ≫ K^(−O(1)), since the energy lower bound and trivial |B|³ upper bound give |B|≫K^(−10/3)P^(−2).

For π a convolution power of ν take K=p^δ with δ sufficiently small depending on s. D must generate G by nonconcentration, and |D|≫H K^(−O(1)) by the singleton bound. By Helfgott's product theorem for SL₂(F_p), |D³|≫min(|D|^(1+η),|G|) for absolute η>0, while |D³|≪K^O(1)|D|. Thus |D|≫|G|K^(−O(1)), impossible if ‖π‖₂ ≥ p^(−5/4), on taking δ small enough. After boundedly many squarings (depending on s) therefore ‖ν^(*m)‖₂ ≤ p^(−5/4). Every nontrivial irreducible has dimension ≥(p−1)/2: a nontrivial upper translation character must occur since conjugates generate G, and diagonal conjugation gives the square orbit. By Schur orthogonality the operator norm of this power is ≪p·p^(−5/4). Taking 2m-th roots proves (2).

Use functions on nonzero column vectors homogeneous of degree χ, i.e. F(tv)=χ(t)F(v), with counting norm on the p+1 projective representatives (a,1), (1,0). This is a unitary G-space under pullback by inverses, with no invariant (transitive on **vectors**, and χ nontrivial). On the representatives S takes (a,1) to a(−1/a,1) for a≠0. Hence the pairing ⟨ρ(S)1_A,1_{−B}⟩ gives precisely the χ-weighted count. Replacing S by μ costs O(p^(−s/4)√(|A||B|)) by Cauchy: a translation by ≤H changes each interval at ≤2H points and acts with no sign. Apply (2). For the unweighted count use degree 1 (trivial character) and split off the constant functions; this gives the displayed main term after taking half the sum or difference. ∎

## 2. What the twist gives; a stress test of critical-denominator arguments

Fix 0<σ<η<1, put T=p^((1−η)/2). Use ordinary CF cylinders stopping at the first denominator ≥T, requiring **all** digits through that crossing to be ≤M. Use open cylinders, scaled by p and restricted to integers, and call their union A. Each has length ≍_M p^η since the stopping denominator v lies in [T,(M+1)T] and cylinder length before scaling is 1/(v(v+v_prev)). For every d>0, M sufficiently large fixed gives |A|≥p^(1−d): at each step digits >M lose ≤2/(M+1) of cylinder measure by the elementary length formula, and O(log p) steps suffice by Fibonacci growth. Integer rounding is negligible. Thus (1) gives ≥p^(1−3d) elements of **each** sign with a,a⁻¹∈A if d is sufficiently small. In particular every ordinary digit of a/p except those with preceding denominator x in [T,p/T] is bounded by M+O(1). Indeed on the left this follows by stopping; on the right a convergent with preceding denominator x has 0<|y|=|ax|_p≤p/x<T (least absolute residue), hence a⁻¹y≡±x. Bounded prefix through T for a⁻¹/p gives |y|·|a⁻¹y|_p≥p/(M+2) by the best approximation property and the convergent formula. A digit c with x|y|≤p/c is then ≤M+2. The controlled digits contribute O_M(log p) to HJ length.

**But even power-large exceptions are ubiquitous at a coarser scale.** Partition each component cylinder into consecutive chunks of length ⌈p^σ⌉, dropping remainders. For M sufficiently large depending on σ,η, **all but a proportion o(1) of these chunks** each contain an a with a⁻¹∈A and χ(a)=−1 having an even-index ordinary digit ≥p^α in the critical range, for some α=α(σ)>0. This holds also with +1, or odd index. In particular the purported contradiction just from bad points in most subintervals cannot be used to pass from (1) to ZQ_M.

To see this, fix 0<α<min{σ/10,η−σ} with 4α<c(σ/2), choose d<α/2 and M accordingly, and put D=p^((1−σ)/2−α/2), Q=⌊p^((1−σ)/2+α)⌋. For a chunk centre divided by p apply Dirichlet approximation with denominator v≤Q and error ≤1/(vQ), using reduced fractions. Those with v<D occupy at most O(p(D/Q + D²p^(σ−1)))=O(p^(1−α)) **total chunk length**, by covering the fractions with those neighbourhoods enlarged by a chunk on each side. In the rest the approximant u/v lies strictly inside the middle half of the chunk (p/(DQ)=o(p^σ)). Immediately on either chosen side take an interval of scaled distances [p/(8Q²p^α),p/(4Q²p^α)]. It has length ≍p^(σ−3α). Every integer a there has u/v as a convergent of a/p, by the 1/(2v²) criterion, and the next digit exceeds p^α by the convergent error formula. Choosing u/v **above** a/p makes that digit even-indexed ([0;c₁,…]); v∈(T,p/T). Take the union of such intervals for chunks failing the conclusion. If even a fixed positive fraction fail, this union has size ≫p^(1−d−3α). Equation (1) applied with s=σ/2 gives a contradiction. The even digit costs ≥p^α−1 in HJ length since r(p/a) differs from the sum of even digits of a/p by at most one (`ZAREMBA_TRANSFER.md` §2).

This targets the outline in Zhang arXiv:2605.02518v2 §4 pp.11–12 (`sources/z53_lit/zhang-2605.02518.pdf`), not the statement of Zaremba's conjecture. The two stopping cuts there are at t and tH with tH=√p/N^(1/20), N=p^(2ε₀), and chunk length N^(1/100); take η=2ε₀/10 and σ=2ε₀/100. One may impose the smaller digit bound throughout both stops. For either sign and M≥M₀(ε₀), in all but a proportion o(1) of **our** cylinders one can pick well-separated bad points of Type I in nearly all chunks, with both ends controlled. Thus the bad-chunk condition of Shkredov's Assumption 22 holds there with δ=1−o(1), even restricting to I∩A⁻¹ in this common-bound stop model (the prime case, with fixed critical threshold). This is an existence threshold in M from the saving c(s), **not** a verification at the preprints' particular choices of constants, nor a claim any explicit M is insufficient. In Shkredov arXiv:2603.14116v2 Prop.35 (`sources/z53_lit/shkredov-2603.14116.pdf`, p.29), the other alternative concerns **some** a in I with a⁻¹∈Z_M(t), not necessarily a⁻¹∈Z_{M*}(tH). Selecting a subset with the latter condition does not logically remove that alternative (compare the application on p.35 and the construction of the refined set in §5.4). **No claim that either preprint's theorem or proof fails**; the tension with a restricted-points reading of Prop.35 is unaudited. I do not use a critical-window assertion from either preprint.

## 3. Arbitrary multiplier p at q-scale: force a sign and two good ends on one wing

Here the sign is at **another** prime, so there is no direct twist by (1). We can remove even adversarial p mod every small modulus from **one** wing by simultaneous approximation avoidance, rather than a sparse progression estimate. Nothing from the Shkredov or Zhang preprints is needed.

**Proposition.** Fix 0<η<1, d>0. Let q be any prime nonresidue at p, let r be a sufficiently large prime with q≤r^(η/2), and p>(qr)³. There are ≫r^(1−d) distinct negative HJ words at p as in `WILD` §2, with Y=r and X either u or qu, 1≤u<r. On the r wing **all** ordinary digits except those with preceding denominators in [T,r/T], T=r^((1−η)/2), are O_{η,d}(1). The bound holds even on that wing of the *unused* choice between u and qu. This is not a two-wing bound. For large q one can take r between q^(2/η) and twice that, provided p is sufficiently large in terms of q.

**Proof.** First build intervals C modulo r of cardinality ≥r^(1−δ) for arbitrarily small fixed δ>0, each constituent interval of length ≥r^(η/3), such that for every z∈C both z/r and {qz/r} have bounded ordinary digits for preceding denominators ≤T. Here is a uniform elementary construction. Start with [0,1] and divide each retained parent into R equal children at each step, R sufficiently large depending on δ. At step n+1 a parent has length R^(−n). For each m=1,q forbid

    |x−a/(mv)| ≤ 1/(R³ m v²),     R^(n−1)/4 < m v² ≤ R^n/4,

for all integers a and positive v. Distinct centres for a given m are separated by ≥4 R^(−n), and each forbidden radius is <4 R^(−n−2). Thus only one centre per m can affect a parent and at most two children per m are lost. Stop just after the first n with R^n≥4qT². The remaining intervals have lengths ≍_R 1/(qT²); their union has measure ≥(1−4/R)^(n+1)≥r^(−δ/2) for large R then large r. Scaling by r and taking interior integer points yields the asserted sizes, and the approximation inequalities give the digit condition by the convergent formula (for {qx} use translated integer numerators). This argument does not assume q is bounded. The digit bound including the opposite end is R³+2 for R=R(η,δ).

Next take z=−u/p mod r and w=(qz)⁻¹ mod r. The choices of u and qu for X give the inverse pairs (z,qw) and (qz,w) for the r wing, up to exchanging members: indeed −p/u=z⁻¹. There are ≫r^(1−2δ) ways to get z,w∈C. Use the **unweighted** proof of (1) with modulus r and replace S by the projective map z↦1/(qz). This matrix need not have determinant one. For clarity write it as S times the diagonal map z↦−qz; conjugating the inside translations through that diagonal merely changes k to −qk in (2), and right multiplication by a fixed projective permutation preserves norms and constants. The coset argument still holds, as does translation smoothing in the original coordinates. Take δ<min{d/3,c(η/3)/2}. Exactly one of ur and qur has negative sign at p. Drop u=1, glue that choice as in `WILD` §2 with uniquely largest middle digit, and use §2's best-approximation argument on the r wing. Distinct u can give the same X at most twice. ∎

**The opposite pair, now fixing u instead.** Take u a large prime, q≤u^(η/2), p>(qu)³. With Y varying over the **full** units mod qu there are ≫(q−1)u^(1−d) choices in [1,qu) so that both X=u and X=qu have their X-wing ordinary digits bounded by a constant outside the range of preceding denominators [T,X/T], T=u^((1−η)/2). Again the choice with negative sign may then be taken (discard Y=1). Indeed build the same real intervals as for C at scale u. Write a=−Y/p mod qu and b=a⁻¹ mod qu. Require a/(qu),b/(qu) in the real intervals. Then {a/u},{b/u} also have the prefix property by the second dilation, and are inverse residues divided by u. To count, fix t∈[1,q−1], t′ its inverse mod q, and write a=t+qj, b=t′+qk, 0≤j,k<u. In each variable we obtain unions of intervals with size ≥u^(1−δ) and component lengths ≥u^(η/3) (endpoint rounding as before, allowing zero). Modulo u the equation is

    k = −t′/q + q^(−2)/(j+t/q).

This is the same unweighted estimate with two further fixed translations, which commute with the smoothing translations. If an interval contains the pole it merely contributes no pair there (projective infinity is not in the output); the proof applies to cyclic intervals. It gives ≫u^(1−2δ) choices per t. This argument uses no composite-modulus expansion.

**Where the joint step is missing.** At u and qu in the first proposition we have prescribed the pair of ends for −p/X mod r, not for −p/r mod X. The change between u and qu need not preserve digit cost on the latter wing. Even averaging r does not fix this immediately: ABH gives an exceptional fraction for the other wing, whereas for fixed digit bound we just bought a sparse set of pairs. Forcing both via (1) would require a correlation across *varying* inversion moduli; neither (1) nor translating by a second short unipotent at r has such a conclusion. The converse projection just proved takes a full interval Y≤qu and unrestricted unit Y, not prime r at scale u. For Y≤u, for instance, one would have to intersect the a-list with {a: −pa mod qu ≤u}, a highly tilted progression; if −p≡1 mod qu this even forces the first ordinary digit ≥q. The `WILD` §3.1 separated-modulus device is relevant here. A next test is to smooth only along translations j small both absolutely and after multiplication by p, and to bound the mass of the digit set on this progression via a Fourier-decaying measure or direct approximation avoidance. Even a successful extension to a short list would still need a genuine two-modulus correlation, not just both projections.

## 4. R1b: the simultaneous short list at a separated modulus

**Theorem.** Fix 0<η<1. For some sufficiently large constant B=B(η), every sufficiently large odd prime q, and every prime p≡1 (4) with χ(q)=−1 and p>q^(4B), one can fix an integer v≤q^3300, prime to q, such that for **every** prime r∈[q^B,2q^B], putting u=vr, X=qu, one has

    ≫ u q^(−1/2) choices of Y≤u, (Y,X)=1,

for which both D=u and D=X give the following bounds on the **same Y**. For a_D=−Y/p mod D and b_D=−p/Y mod D in [1,D−1], the ordinary digits of b_D/D with preceding denominator outside

    [T,D/T],      T=X^((1−η)/2)

are bounded by O_η(1). Thus either choice of D costs O_η(log q) in HJ length **outside this interval** on its D wing. Exactly one choice gives a negative word at p (discard Y=1). The other wing and the intervening cost have not been estimated by this theorem. Note that neither an exceptional set of p nor an assumption on the density of small negative signs occurs. This gets past the q-fold shortening for the second projection of §3. It does not give the two simultaneous *full* blocks in the question.

### 4.1. Separation by one extra prime power

Let w be the smallest power of two ≥q^850. In

    c≡p l (mod qw),    0<|c|≤q^800,    1≤|l|≤q⁴,    q∤l,                     (3)

all solutions have the same rational c/l (cross multiply). This rational cannot be 1 by (p/q)=−1, or −1 since p≡1 (4) and w>2q⁴. If solutions exist, take a prime h dividing the reduced numerator or denominator; h≠q. Choose K minimal with h^(K−1)>q^805, put v=2w h^K. Otherwise put v=2w. Then v≤q^3300. For every squarefree d|v the congruence in (3) has **no** solution with qw replaced by X/d. Indeed this modulus retains qw, and in the first case also h^(K−1), forcing equal h-valuations for c,l since p is a unit. This is inconsistent with the reduced rational. Unlike `WILD` §3.1 this chooses an inexpensive **fixed factor**, not a positive-density set of u; we must handle the resulting sparsity separately. The exclusion of q|l will be paid for by a full period below.

### 4.2. A simultaneous real digit set with Fourier decay above a threshold

There is an open set E⊂(0,1), depending on X,q, with

    |E|≥q^(−1/4),    #intervals ≪_η q T²,
    |∫_E exp(2πi m z) dz| ≪_η q^(−90)                        (|m|≥q^800),     (4)

such that both z and {qz} have bounded digits for preceding denominators <T. Here |E| denotes length. This construction uses elementary oscillation after grouping prefixes by a bounded integer matrix, not a Fourier-decay hypothesis for a changing fractal.

Put V=q^100. For z and {qz} independently, require the ordinary digits bounded by a large fixed M until the first denominator ≥V inclusive. **Restart** on each of the two remaining tails, imposing the same condition through first denominator ≥T/V. Use open fundamental cylinders for both stages. This defines E. For each variable the total stopping denominator lies between T and 2(M+1)²T by the continuant product rule, so there are O_M(T²) disjoint intervals before scaling; overlaying the two lists gives the bound on components. To see the lower bound on |E|, use the simultaneous R-adic construction of §3 through denominator 3(M+1)²T, with M=2R³. It forces the required digits: at each preceding denominator x up to this bound the distance to the convergent exceeds 1/(R³ x²), so the following digit is ≤R³. Discard rational endpoints, of measure zero. Since log(qT²)≤(B+3303)log q, taking R sufficiently large after B ensures the retained measure (1−4/R)^(O(1)+log_R(qT²)) is ≥q^(−1/4).

For the Fourier estimate write the two first-stage branches as

    P(t)=(a+a′t)/(b+b′t),      W(t′)=(f+f′t′)/(g+g′t′),
    z=P(t),      qz−k=W(t′),       0≤k<q.

Denote the corresponding matrices by the same letters. They have determinant ±1, V≤b,g≤(M+1)V, 0<b′≤b and 0<g′≤g. For each intersecting pair the integer matrix

    J=W⁻¹ [[q,−k],[0,1]] P

has entries O_M(q). Indeed in either column (A,B₁) of P one has |A−zB₁|≤1/V by the convergent formula (also for the previous convergent), and likewise in W at qz−k. Expanding the cross determinants gives the claim. For fixed P,J the pair W,k is unique: [[q,−k],[0,1]]P J⁻¹ determines W, and changing k translates its cylinder by a nonzero integer. For fixed J, the allowed t-set is independent of P: require t and J(t) in the second-stage open cylinders. This already forces the displayed k to be the correct integer part. There are O_M(q⁴) states J.

Within one state bound the integral by Cauchy on 0<t<1 applied to

    ∑_P exp(2πi m P(t)) / (b+b′t)².

There are O_M(V²) branches. The L² norm squared has diagonal cost O_M(V^(−2)). For distinct branches, (P−P₁)′ is a difference of signed reciprocal squares of affine functions. When the signs agree, its magnitude is ≫_M |(b−b₁)+(b′−b₁′)t|/V³, with the linear polynomial nonzero: same bottom rows and same determinant would make the branches integer translates. For opposite signs the magnitude is ≫_M V^(−2). Outside a set of length O(ρ), 0<ρ<1, the magnitude is therefore ≫_M ρ/V³ by integrality. The derivative is monotone on boundedly many pieces (differentiate once more). By the first-derivative test with amplitude of sup norm and total variation O(V^(−4)), each cross integral costs

    ≪_M V^(−4)(ρ + V³/(ρ|m|)).

Use ρ=(V³/|m|)^(1/2), take square roots after summing, then sum over J. This gives O_M(q⁴(V⁻¹+(V³/|m|)^(1/4))), sufficient for (4).

### 4.3. The tilt and the shifts

Let A be the units a mod X with a/X∈E and 1≤(−pa mod X)≤u, and C the units b with b/X∈E. First,

    |A| ≫ |E| X/q.                                                            (5)

Count with d|a for squarefree d|v, ignoring units for now. Write L=X/d. The sequence to test against (0,1/q] is {−p j/L} with 0≤j<L and j/L∈E; d divides u. Use the Fourier majorant and minorant of the interval of degree ⌊q⁴⌋ (Selberg polynomials, or Vaaler's sawtooth approximation). The constant coefficient is 1/q+O(q^(−4)), and the others at frequency l differ from the interval Fourier coefficients by O(q^(−4)), by the L¹ error. Thus for q|l≠0 the cost is O(q^(−2)L) or smaller even trivially, since the interval coefficient vanishes. At other frequencies (3) gives |pl|_L>q^800. The discrete coefficient on E, normalized by L, is O_η(q^(−90)+qT²/L) by (4): replace each selected grid point by a centred cell of width 1/L, differing in union from E by O_η(qT²/L) in length. At the centred representative m of the frequency this multiplies the coefficient by sinc(πm/L)≥2/π. For B sufficiently large qT²/L≤q^(−100). Summing the coefficients therefore gives

    |E|L/q + O_η(q^(−2)L).

Inclusion-exclusion costs at most four terms and φ(v)/v≥1/3; multiples of q and r cost at most u/q+u/r further points by counting Y=−pa mod X directly. This proves (5).

Finally require a∈A, b=a⁻¹∈C. Put D₀=qv, slice a=t+D₀j and b=t′+D₀k for t running through the units mod D₀ and t′=t⁻¹ mod D₀. Over F_r we need

    k=−t′/D₀+D₀^(−2)/(j+t/D₀).

Write A_t,C_{t′} for the sliced sets. Each |C_{t′}|=r|E|+O_η(qT²+1), by interval counts and removal of at most one multiple of r. A shift j↦j+n preserves the tilt except near the endpoints provided |pn|_r is small. Put H=⌊r^(η/3)⌋. Among |n|≤H there are ≫H/q^12 distinct shifts with |pn|_r≤r/q^12: bin the p-multiples of 0 through H in ⌈q^12⌉ intervals and subtract a fixed member of the fullest bin. Take these translations on the input side, and all 1,…,H on the output side. Either set changes under the corresponding shift by symmetric difference of size at most

    O_η(H qT² + r/q^12 + 1).

Indeed the real set is a union of O_η(qT²) intervals, and the tilt permutes j affinely mod r before testing an interval. Both translation sets have size ≥r^(η/4) for B sufficiently large, so the coset and flattening argument of §1 still gives an operator saving r^(−c₁(η)) (coset mass ≤2r^(−η/4)); the fixed translations and diagonal factor are handled as in §3. The smoothed count on each slice differs from |A_t||C_{t′}|/(r+1) by O_η(r^(1−c₁)); unsmoothing costs at most the symmetric differences since the projective map is injective. Choose B large enough that r^(−c₁)+H qT²/r≤q^(−10) uniformly. Summing errors costs O_η(X/q^10), whereas the main term is ≫ X|E|²/q by (5). This gives the asserted count because a↦Y is injective and reductions mod u of (a,b) are also inverse. For the D wing use §2 on the two prefixes. All choices of B above depend only on η, not on M, which is chosen last. ∎

## 5. Screens

Prior screens: `FRONTIER.md` §§2–4; `ZAREMBA_TRANSFER.md` §§1–5, including the per-interval Burgess conflict, which (1) bypasses only in aggregate. The z86 reviews `REVIEW_WILD_LAMBDA_OPUS2.md` and `EXPORT_OPUS.md` audit **ABH-sized** exceptional sets; (1) has a power loss, not an ABH exception estimate. No bounded-in-q short-cut conclusion survives `notes/z86/WILD.md` §4A at fixed q. Neither the repeated defect of §§6–7 there nor the separate coordinate matches of `notes/z88/OVERLAP.md` §§1–3 settle a compatible pair. At a cut p=bXY−X′Y−XY′ with XA≡Y mod p, forcing X′=Y′=1 and χ(XY)=−1 would give the desired three letters (`Z68_SIGN.md` §§2–3; the broader contraction needs X′Y′|b). Without contraction the integral test at an admissible first denominator x still needs actual divisors of px opposite mod 4x−p (B2), not (1). No bounded congruence menu (B1), ES-sized power count (B3), product coverage (B4), or averaging over p (B6); no lifting from signed or relaxed words.

|`data/z58/screens`|Logical screen, no new finite census|
|---|---|
|F1 odd squares (B5/T1)|Jacobi is trivial on units; the no-invariant twist fails.|
|F2 numerator 8; 11,17,131,241 and `r8_zeros_1e10`|The only contemplated exit uses `DEDEKIND_ES.md` Cor.4.6 at p≡1 (8), requiring 4, not 8, in the five-slice test; long negative words imply neither.|
|F3 `composite_zeros_le8e6`, 4545|Prime field used in coset escape and transitivity; no Type II assertion.|
|F4 `star_prime_zeros`, `gstar_zeros`, 3361|No fixed line predicted. A large paid digit is not a contraction, consistent with the failed 3361 cuts in `WILD` §5.|

Replay: mathematical proofs; no computational inputs. For source inspection: `pdftotext -layout sources/z53_lit/zhang-2605.02518.pdf - | awk 'NR>=600&&NR<=647'` and `pdftotext -layout sources/z53_lit/shkredov-2603.14116.pdf - | awk 'NR>=1593&&NR<=1623||NR>=2037&&NR<=2075'`.
