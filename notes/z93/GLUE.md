## §0
Result: Asymmetric gluing lowers both z86 leading constants for λ(p) by one eighth (§9), and gives an explicit coefficient 165/(4π²) uniformly as q→∞ through odd prime nonresidues at p≡1 (4) (§11). Label: PROVED rel. `WILD` §2 transfer, `Z68_SIGN` Lemma 1, ABH, Weil–Estermann, Burgess, Mertens; for the log₂ p log₃ p bound replace Burgess/Mertens by PNT and Lean-checked Dirichlet GRH (unrefereed; deduction not formalized). Independent earlier partial attacks (§§1–5, including one entire short wing plus a prefix of the other on the same pair in §5): PROVED rel. Tao's noncommutative BSG, Helfgott's product theorem for SL₂(F_p), Frobenius' dimension bound (derived below), (§4) Selberg/Vaaler approximation, (§5) Vaughan's prime exponential-sum estimate, PNT and Erdős–Turán, (§5.4) additive large sieve, the specified Bourgain–Kontorovich almost-all input and Hensley's dimension limit. §§6–8: PROVED rel. also to lower linear sieve, Dirichlet, divisor bound, Vaughan identity and finite-field Weil; fixed-scale cost obstruction even at the least q (§6.2).
Scope: Full λ at every large prime in §9; §10 gives an explicit arbitrary-q coefficient (same order; PROVED relative also to lower linear sieve and reciprocity, without Burgess), sharpened in §11 using Pólya–Vinogradov and the Katz–Deligne product bound. Not λ≤3. Partial digits and method tests in §§1–8,12. §13 proves a signed rare-endpoint conditional full-cost estimate, not a better λ bound. §14 gives pointwise one-sided central bounds rel. van der Corput and Erdős–Turán and a reduction to an unproved high moment. §15 proves joint central mixing and total-cost transfer at asymmetric depths (not an order gain) relative to §1's signed expansion, §14, finite-field Weil and Selberg approximation. §16 is a method test (PROVED by elementary Fourier and divisor estimates). §17 proves a two-point estimate and conditional reductions, **not** (42) or (46). No improvement in order; no ES result.
Review: §§1–3 cross-model `data/z93/xreview/REVIEW_GLUE_OPUS.md` at 43f206b6e (W1–W3 scope/wording incorporated); §§4–5 cross-model `data/z93/xreview/REVIEW_GLUE_R1B_OPUS.md` at 1c42f8073 (§5 accepted; G1 correction to §4.3 incorporated below); §§6–8 and G1 cross-model `data/z93/xreview/REVIEW_GLUE_R1C_OPUS.md` at c55e1beaa; §9 two independent cross-lab reviews `data/z93/xreview/REVIEW_GLUE_R2_OPUS.md` at 3058a39c6 (P1–P3 incorporated) and `data/z93/xreview/REVIEW_GLUE_LAMBDA_OPUS2.md` at e4d4c46bd; §10 and §9 P1–P3 two independent cross-lab reviews `data/z93/xreview/REVIEW_GLUE_Q_OPUS.md` at 2757808fb and `data/z93/xreview/REVIEW_GLUE_Q_OPUS2.md` at d2e953271; §§11–12 cross-lab `data/z93/xreview/REVIEW_GLUE_R2B_OPUS.md` at 82d3c3001 and §11 also `data/z93/xreview/REVIEW_GLUE_21_OPUS2.md` at 1c2efd88a; §13 cross-lab `data/z93/xreview/REVIEW_GLUE_R2C_OPUS.md` at d27998c2a; §14 cross-lab `data/z93/xreview/REVIEW_GLUE_R3_OPUS.md` at 3249bb965; §15 cross-lab `data/z93/xreview/REVIEW_GLUE_R3B_OPUS.md` at 7437dbd7d; §16 cross-lab `data/z93/xreview/REVIEW_GLUE_R3C_OPUS.md` at 28073b196 (W1 incorporated); §17 cross-lab `data/z93/xreview/REVIEW_GLUE_R4_OPUS.md` at ee595551d (E1 incorporated).
Triage: RECORD (§§9–11, repository comparison), BARRIER-SCOPED (§6.2)
STATUS delta: §1B negative CF length, replace p constants by `λ(p)≤(21/(8π²√e)+o(1)) log p log₂ p` at large primes rel. ABH, Weil–Estermann, Burgess and Mertens, or `≤(21/π²+o(1)) log₂ p log₃ p` rel. ABH, Weil–Estermann, PNT and Lean-checked Dirichlet GRH (unrefereed; deduction not formalized). Retain z86 `λ(p)≪log(2q) log₂(3q)` for every odd prime nonresidue q at p≡1 (4); explicitly `λ(p)≤(165/(4π²)+o(1)) log q log₂ q` as q→∞ (§11, rel. ABH, Weil–Estermann, lower linear sieve, Mertens, reciprocity, Pólya–Vinogradov and Katz–Deligne).

# Shorter negative words and the remaining central cost

**Reading guide.** The full-length records are (11), (12) in §9 and (21) in §11. Read §§9–11 independently of the moment and endpoint experiments: none of (29), (31), (42), (46), pointwise Zaremba, or a claim about a critical window in a preprint is an input to them. The order-level attempt ends in §17.3 at a sufficient distinct-shift correlation estimate (46) for *one* family of deep endpoints; no mechanism here supplies it. That target would give o(log p log₂ p), not O(log p), and changing the q-order would still need control across both varying moduli. For λ≤3 a fixed bound on the wings as a function of q alone is already excluded on sterile profiles (`WILD` §4A); see §18 for the actual divisibility tie.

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

To see this, fix 0<α<min{σ/10,η−σ} with 4α<c(σ/2), choose d<α/2 and M accordingly, and put D=p^((1−σ)/2−α/2), Q=⌊p^((1−σ)/2+α)⌋. For a chunk centre divided by p apply Dirichlet approximation with denominator v≤Q and error ≤1/(vQ), using reduced fractions. Those with v<D occupy at most O(p(D/Q + D²p^(σ−1)))=O(p^(1−α)) **total chunk length**, by covering the fractions with those neighbourhoods enlarged by a chunk on each side. In the rest the approximant u/v lies strictly inside the middle half of the chunk (p/(DQ)=o(p^σ)). Immediately on either chosen side take an interval of scaled distances [p/(8Q²p^α),p/(4Q²p^α)]. It has length ≍p^(σ−3α). Every integer a there has u/v as a convergent of a/p, by the 1/(2v²) criterion, and the next digit exceeds p^α by the convergent error formula. Choosing u/v **above** a/p makes that digit even-indexed ([0;c₁,…]); v∈(T,p/T). Take the union of such intervals for chunks failing the conclusion. If even a fixed positive fraction fail, this union has size ≫p^(1−d−3α). Equation (1) applied with s=σ/2 gives a contradiction. The even-index digit costs ≥p^α−1 in HJ length since r(p/a) differs from the sum of even-index digits of a/p by at most one (`ZAREMBA_TRANSFER.md` §2).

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

**Where the joint step is missing.** At u and qu in the first proposition we have prescribed the pair of ends for −p/X mod r, not for −p/r mod X. The change between u and qu need not preserve digit cost on the latter wing. Even averaging r does not fix this immediately: ABH gives an exceptional fraction for the other wing, whereas for fixed digit bound we just bought a sparse set of pairs. Forcing both via (1) would require a correlation across *varying* inversion moduli; neither (1) nor translating by a second short unipotent at r has such a conclusion. The converse projection just proved takes a full interval Y≤qu and unrestricted unit Y, not prime r at scale u. For Y≤u, for instance, one would have to intersect the a-list with {a: −pa mod qu ≤u}, a highly tilted progression; if −p≡1 mod qu this even forces the first ordinary digit ≥q. The `WILD` §3.1 separated-modulus device is relevant here; §4 below imposes a factor 4|u that in particular excludes this example when p≡1 (4). A next test is to smooth only along translations j small both absolutely and after multiplication by p, and to bound the mass of the digit set on this progression via a Fourier-decaying measure or direct approximation avoidance. Even a successful extension to a short list would still need a genuine two-modulus correlation, not just both projections.

## 4. R1b: the simultaneous short list at a separated modulus

**Theorem.** Fix 0<η<1. For some sufficiently large constant B=B(η)≥10⁴, every sufficiently large odd prime q, and every prime p≡1 (4) with χ(q)=−1 and p>q^(4B), one can fix an integer v≤q^3300, prime to q, such that for **every** prime r∈[q^B,2q^B], putting u=vr, X=qu, one has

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

Count with d|a for squarefree d|v, ignoring units for now. Write L=X/d. The sequence to test against (0,1/q] is {−p j/L} with 0≤j<L and j/L∈E; d divides u. Use the Fourier majorant and minorant of the interval of degree ⌊q⁴⌋ (Selberg polynomials, or Vaaler's sawtooth approximation). The constant coefficient is 1/q+O(q^(−4)), and the others at frequency l differ from the interval Fourier coefficients by O(q^(−4)), by the L¹ error. For frequencies q|l **including zero**, use positivity, not the termwise O(1/K) errors which could total O(L/q), K=⌊q⁴⌋ (G1). The q|l part of either polynomial S± is (1/q)∑_{s=0}^{q−1} S±(y+s/q). The q translates of the half-open interval I=(0,1/q] partition the circle, so this part is 1/q ± G±(y), where G± is the periodization by the same averaging of ±(S±−1_I). Each G± is a nonnegative trigonometric polynomial of degree ≤K and integral O(1/K). Consequently its sum on y_j={−pj/L} restricted to j/L∈E is bounded above by its sum over **all** j mod L, exactly L∫G±=O(L/q⁴) because p is a unit mod L and K<L. This handles both majorant and minorant. At other frequencies (3) gives |pl|_L>q^800. The discrete coefficient on E, normalized by L, is O_η(q^(−90)+qT²/L) by (4): replace each selected grid point by a centred cell of width 1/L, differing in union from E by O_η(qT²/L) in length. At the centred representative m of the frequency this multiplies the coefficient by sinc(πm/L)≥2/π. For B sufficiently large qT²/L≤q^(−100). Summing the coefficients therefore gives

    |E|L/q + O_η(q^(−2)L).

Inclusion-exclusion costs at most four terms and φ(v)/v≥1/3; multiples of q and r cost at most u/q+u/r further points by counting Y=−pa mod X directly. This proves (5).

Finally require a∈A, b=a⁻¹∈C. Put D₀=qv, slice a=t+D₀j and b=t′+D₀k for t running through the units mod D₀ and t′=t⁻¹ mod D₀. Over F_r we need

    k=−t′/D₀+D₀^(−2)/(j+t/D₀).

Write A_t,C_{t′} for the sliced sets. Each |C_{t′}|=r|E|+O_η(qT²+1), by interval counts and removal of at most one multiple of r. A shift j↦j+n preserves the tilt except near the endpoints provided |pn|_r is small. Put H=⌊r^(η/3)⌋. Among |n|≤H there are ≫H/q^12 distinct shifts with |pn|_r≤r/q^12: bin the p-multiples of 0 through H in ⌈q^12⌉ intervals and subtract a fixed member of the fullest bin. Take these translations on the input side, and all 1,…,H on the output side. Either set changes under the corresponding shift by symmetric difference of size at most

    O_η(H qT² + r/q^12 + 1).

Indeed the real set is a union of O_η(qT²) intervals, and the tilt permutes j affinely mod r before testing an interval. Both translation sets have size ≥r^(η/4) for B sufficiently large, so the coset and flattening argument of §1 still gives an operator saving r^(−c₁(η)) (coset mass ≤2r^(−η/4)); the fixed translations and diagonal factor are handled as in §3. The smoothed count on each slice differs from |A_t||C_{t′}|/(r+1) by O_η(r^(1−c₁)); unsmoothing costs at most the symmetric differences since the projective map is injective. Choose B large enough that r^(−c₁)+H qT²/r≤q^(−10) uniformly. Summing errors costs O_η(X/q^10), whereas the main term is ≫ X|E|²/q by (5). This gives the asserted count because a↦Y is injective and reductions mod u of (a,b) are also inverse. For the D wing use §2 on the two prefixes. All choices of B above depend only on η, not on M, which is chosen last. ∎

## 5. R1b: a same-pair theorem by a maximal CRT moment

Here we can actually cross the two moduli, asymmetrically. The new device is that one end of the long wing asks only for an **additive frequency**, which may be chosen adversarially *after* examining every short row. The resulting correlation estimate handles any bounded row test depending on the opposite variable modulo a prime. We use both ends of the short wing for concreteness. The proof does not depend on §4. See §5.4 for an upgrade to the entire X wing at the chosen sign.

**Theorem.** Fix 0<η<1. For a constant C=C(η), every sufficiently large odd prime q and every prime p≡1 (4) with χ(q)=−1 and p>q^C, there are a scale N between q and q^(C/40) and an integer Y∈[N⁸,N⁹] with the following property. For ≥N^.99 primes X∈[N,2N], the pair (X,Y) is coprime with X∤q, and for **both** D=Y,qY:

* On the X wing the ordinary digits of (−p/D mod X)/X with preceding denominator outside [T_X,X/T_X], T_X=X^((1−η)/2), are O_η(1).
* On the D wing the ordinary digits of the **inverse** slope (−X/p mod D)/D with preceding denominator ≤N^.001 are O_η(1).

Choosing D by χ(XD)=−1 gives actual negative words with all these constraints, not just good projections. Inversion reverses HJ words and preserves cost. Thus we get O_η(log q) cost on the indicated parts of **both** wings in their chosen orientations, not a bound for the full length. The small exponent .001 is just for room in the estimates.

### 5.1. Maximal correlation for arbitrary short rows

Let f_X(Y)∈[0,1] be arbitrary X-periodic functions for primes X∈[N,2N], and m_X their means. Write e(t)=exp(2πit). For any M≥N⁸ all but O(M N^(−.7)) integers Y≤M satisfy

    sup_α |∑_X (f_X(Y)−m_X) e(αX)| ≤ N^.95.                                 (6)

Indeed at a fixed frequency the fourth moment averaged over Y≤M is O(N²): in the expansion, tuples with a singleton vanish over a complete period by CRT, and the others give O(N²); the endpoints of periods cost O(N⁸/M) in all. The derivative in α is O(N²), so a grid of mesh ≤N^(−1.06) suffices for large N. Markov at half threshold and the union bound give (6), since 2−3.8+1.06<−.7. This uses no average over p and no relation between the f_X.

Use as f_X the indicator of X∤Y and the two end conditions on X for both D, checked on Y mod X, including a fixed common digit cap. By the proof in §3 before selecting the sign, m_X≥N^(−.001) for a sufficiently large cap, provided q≤N^min{η/2,.0001}. Indeed allowing the input to range over all residues mod X exactly matches the u-list of that proof.

### 5.2. Selecting a good long modulus without a small rational resonance

Put α_Y=(−1/p mod qY)/(qY), always assuming p>qY. Besides (6) require

    ‖l α_Y‖ ≥ N^(−.5)    for every 1≤l≤N^.1,                                  (7)

where the norm is distance to the nearest integer. We show that both can be imposed at some scale, even if p is chosen by CRT to create obstructions. Set N₀=q^A with fixed A>max{10000,2/η}, N_{i+1}=N_i^1.01, up through the first fixed index J with N_J≥N₀^200. Take Y₀ uniform among integers in [N₀⁸,2N₀⁸] and Y_{i+1}=d_i Y_i, independently multiplying by random integers in [N_i^.08,2N_i^.08]. Thus N_i⁸≤Y_i≤2^(J+1)N_i⁸. For sufficiently large C depending only on A,J, all sizes in this argument meet N≤q^(C/40), qY<p and the gluing size constraints. They are powers of q with fixed exponents.

With probability 1−o(1), (6) holds for each (N_i,Y_i), and also for **every** (N_J,F Y_J), 1≤F≤N_J^.25. Indeed the largest point mass of Y_i is at most N_i^(−8+o(1)): each tuple has probability O_J(N_i^(−8)) and the number of ordered factorizations into i+1 parts of any such Y_i is N_i^o(1) by the divisor bound for fixed i. Apply (6) with M=2^(J+2)N_i⁸, enlarging M at the last scale by N_J^.25 and summing the exceptional count over ≤N_J^.25 possible F. This costs at most N_J^(−.2+o(1)) there. Fix one such chain.

If (7) fails all along the chain there are nonzero integers c_i with

    p c_i ≡ −l_i (mod qY_i),    1≤l_i≤N_i^.1,    |c_i|<q Y_i N_i^(−.5).

Then c_i/l_i is **constant**: consecutive cross determinants are multiples of qY_i with absolute value at most qY_i times

    N_i^(−.5) N_{i+1}^.1 + 2N_i^.08 N_{i+1}^(−.5) N_i^.1 = o(1).

The identical argument compares Y_J to F Y_J at the same scale since (1+F)N_J^(−.4)=o(1). Write the reduced common rational as a/b, b>0, with |a|,b≤N₀⁹≤N_J^.045. If |ab|>1 choose a prime h|ab, so h∤pa+b. If a/b=1 take h=2 (valuation of p+1 is 1); if −1 take h=q (q∤1−p by reciprocity). Choose F the smallest power of h exceeding 2N_J^.1, hence F≤N_J^.25. Failure at F Y_J would give c=ma, l=mb with 1≤m≤N_J^.1 and F|m(pa+b), impossible. Thus at least one pair (N,Y) satisfies (6),(7); all candidates have N⁸≤Y≤N⁹ for large q.

### 5.3. Intersecting on the same pair

For every integer 1≤h≤N^.01, Dirichlet approximation to hα_Y with parameter ⌈2N^.5⌉ gives a reduced fraction a/b with error ≤1/b², N^.09<b≤3N^.5 by (7). By the classical Vaughan estimate for a linear phase with this approximation,

    |∑_{n≤L} Λ(n)e(n hα_Y)| ≪ (L/√b + L^(4/5) + √(Lb)) log⁴(2L)

for N≤L≤2N. Removing prime powers and partial summation therefore give |∑_X e(X hα_Y)|≪N^.96. Erdős–Turán gives unnormalised interval discrepancy O(N^.99) for {X α_Y} on these primes, using PNT for their count. For the signed weights f_X−m_X use the following positive-weight comparison.

More explicitly, take a fixed large R and build the real set E of §3 through denominator N^.001 with the two dilations 1,q. Its measure is ≥N^(−.001) by taking R large, and it has O_R(q N^.002)≤N^.003 intervals by construction. To avoid any signed discrepancy issue use the positive weights

    w_X=f_X−m_X+1,          0≤w_X≤2.

For 1≤h≤N^.01, their exponential sums are O(N^.96) by (6) and the prime estimate, and their total differs from the prime count by ≤N^.95. Thus for **both** weights w_X and 1 we have discrepancy O(N^.99) per interval. Subtracting these estimates on E gives

    ∑_{X: {X α_Y}∈E} f_X(Y)
      ≥ N^(−.001) ( |E| #{X} − O(N^.993) ) − O(N^.993) ≫ N^.998/log N.

The first term used only m_X≥N^(−.001); the term |E|N^.95 was absorbed. On these primes the two dilates of the fractional part are the required inverse slopes at qY and Y respectively. Both are reduced since X∤qY. This proves the theorem. ∎

### 5.4. One *entire* short wing and the same long prefix

**Corollary (relative to the following published input).** In §5's theorem we may require **every** ordinary digit on the X wing to be bounded by an absolute constant, retaining the D wing prefix, if we ask this for the actual negative choice of D only. Thus on one and the same pair we get

    r(X/(−p/D mod X)) ≪ log q,     ∑_{even i : x_{i−1}≤N^.001} c_i ≪ log q,

where c_i are the ordinary digits of (−X/p mod D)/D and x_{i−1} are their preceding denominators. Here one may fix η=1/2, so the scale and size constants are absolute. No use of pointwise Zaremba or any conjecture on character signs in thin sets.

Input: Bourgain–Kontorovich, *On Zaremba's conjecture*, Ann. Math. 180 (2014), Thm 1.8, in the form in `sources/lit2026g/zaremba_bk.txt`: for fixed sufficiently large alphabet [1,M] of dimension δ_M>δ₀, outside O_M(N^(1−c_M/log log N)) exceptional denominators in [N,2N], there are ≫_M N^(2δ_M−1001/1000) reduced numerators with all digits ≤M. All denominators are admissible here (the two digit matrices for 1,2 generate both unit triangular groups by quotients on the two sides, and inverses cost nothing in finite reductions; equivalently the digit semigroup has all denominators locally). The multiplicity can absorb the factor two from the two finite CF conventions. Take δ_M>.9998 by Hensley's limit. This gives ≥X N^(−.002) numerators at every nonexceptional prime X in the dyadic interval for large N. We do not need a power saving for the exceptional count: it is o(N/log N), but one must **not** simply discard it from a thin selected subset of primes.

Here is the required modification for that last point. For each of the two guesses σ=±1 for χ(Y) define the row test at X using D=Y if χ(X)σ=−1 and D=qY otherwise. Test X∤Y and that the ordinary digits of (−p/D mod X)/X are all ≤M. This is genuinely periodic in Y mod X for the fixed guess. The mean is independent of the guess (inversion and multiplication permute the units) and is ≥N^(−.002) on nonexceptional X. Impose (6) for **both** guesses, also multiplying each row test by the indicator that X is nonexceptional. On the chain of §5.2 impose (6) even after multiplying each candidate Y by **any** integer d≤N^.06. This is possible: enlarge the range of multipliers in the probability estimate to N_i^.31 at every stage, including the final extra F, and the total failure bound at a stage is still N_i^(−.08+o(1)). First find a candidate Y satisfying (7), before this extra multiplication.

For d in [N^.06/2,N^.06] put β_d=α_{dY}. Since dβ_d≡α_Y mod 1, for each fixed h≤N^.01 the frequencies hβ_d are pairwise separated modulo 1 by ≥N^(−.62): multiply a difference by dd′ and use (7) on h(d′−d). Write S(θ)=∑ e(Xθ) over the **nonexceptional** primes in the dyadic interval. The additive large sieve gives ∑_d |S(hβ_d)|² ≪ (N+N^.62)N. Consequently for some d,

    ∑_{1≤h≤N^.01} |S(hβ_d)|/h ≪ N^.97 log N.

Apply the positive-weight discrepancy comparison in §5.3 with Y replaced by dY (still ≤N⁹), α_Y by β_d, all prime sums restricted to the nonexceptional primes, and the guess σ=χ(dY). The last display replaces the use of Vaughan, and (6) remains available for the guessed test at dY. There are ≫N/log N nonexceptional primes by PNT and the cited exceptional count. Thus the same argument gives at least ≫N^.997/log N hits, replacing the mean lower bound N^(−.001) by N^(−.002). Each has the required sign and the actual chosen short wing fully bounded. The construction uses the same long prefix test at both dilates, not an independence assumption about exceptional prime sets. ∎

**Remaining tie.** The other end of the long wing would bring frequencies e(h p X⁻¹/(qY)) with inversion modulo the varying qY; (6) pays only for additive frequencies. And a rare large even-index digit still defeats a total bound, whereas boundedness of every odd-index digit is unnecessary. The present theorem does not force low total even-index digit sums. No conclusion for λ≤3 follows, even if those sums could be made logarithmic.

## 6. R1c: a resonance of the weighted inverse estimate

This concerns a possible **method**, not an obstruction to short words. Even imposing (7) and many prime factors on Y cannot give (6) for inverse phases in place of additive ones at an arbitrary prescribed scale.

**Example (relative to the lower linear sieve, PNT, Dirichlet).** Let q grow through odd primes and N=q^A for fixed A≥10000. Take an integer t∈[N^3.2,2N^3.2] congruent to 1 mod 4, a nonresidue mod q, with no prime factor ≤2N. Indeed fix a single such residue class mod 4q and apply the lower linear sieve with level N^2.5 and sieving limit 2N; divisibility counts have remainder O(1) for each squarefree modulus coprime to 4q and we omit the primes dividing 4q. The level ratio tends to 2.5, and the total error O(N^2.5) is negligible against ≫N^3.2/(q log N). Now take arbitrarily large primes p congruent to t modulo 4q and every positive integer ≤3N⁹ with all prime factors ≤2N (one admissible class modulo the lcm). In particular χ(q)=−1.

Consider Y∈[N⁸,2N⁸] products of 100 distinct primes in [N^.08,2^.01 N^.08]. There are N^(8−o(1)) such Y by PNT. All but O(N^7.7) satisfy (7): otherwise Y divides tc+l for 0<|c|≤2q N^7.5, 1≤l≤N^.1. None of these integers vanishes, and each has N^o(1) divisors. For X prime in [N,2N] we have

    e(p X⁻¹/Y) = e(−t Y⁻¹/X) e(t/(XY)),                   (8)

inverses taken modulo the respective denominators. In particular the second factor is 1+O(N^(−5.8)). Put f_X(Y)=(1+cos(2πtY⁻¹/X))/2 on units and zero otherwise. The real part of (f_X−m_X)e(−tY⁻¹/X) has mean 1/4+O(1/X) over Y mod X by complete additive orthogonality. After centering these bounded real variables, CRT gives second moment O(N) for the sum over X averaged over Y∈[N⁸,2N⁸]: off-diagonal endpoint errors total O(N⁴/N⁸). Thus except on O(N⁷ log²N) integers Y the real part of the corresponding sum in (8) is ≫N/log N. So (6) can fail at inverse frequency **one** even on almost all of the indicated smooth family passing (7). This is not a counterexample to the particular bounded-digit weights or to changing scales.

### 6.1. All four ends and a compulsory large **paid** digit

More strongly, this construction is a counterexample to **total cost from the same-pair constraints on a fixed scale**, not just to Fourier cancellation. Keep any Y above, any d≤N^.06, D=dY or qdY, and X as above. Write s=(−p/D mod X), b=(−p/X mod D). We have the exact equality

    b/D = (X−s)/X − t/(XD).                                                   (9)

Indeed p≡t modulo XD, so CRT gives this modulo 1, and the right side is strictly between 0 and 1 since t<D. Thus (X−s)/X is a convergent of b/D, by error <1/(2X²), and lies **above** it. The next ordinary digit is even-indexed and ≥D/(tX)−2 ≫ N^3.8. In particular these actual negative glues, regardless of which D is needed, cannot have logarithmic length. Yet whenever the X wing has all ordinary digits ≤M, the D wing b/D has digits O_M(1) through preceding denominator X−1: indeed k‖kb/D‖≥1/(M+2)−k²t/(XD) for each 1≤k<X. (The last error is k²t/(XD).)

This is nonvacuous **including** the inverse D prefix. In the family of Y above, discard those failing (7), and those failing (6) at any dY, d≤N^.06, for either guess of §5.4 with the nonexceptional restriction. The latter discards O(N^(8+.12−.7)) integers, applying (6) up to 2N^(8+.06) for each d. Thus almost every Y in this family passes both tests. For each such Y the additive large sieve argument of §5.4 selects some d and ≥N^.99 primes X with the whole X cost controlled and the inverse D prefix through N^.001 bounded. Equation (9) then gives **both ends** of the long wing on the same pair, and still a single unavoidable payment ≫N^3.8. The argument is relative to §5.4's inputs. Other scales, nonsmooth moduli and λ(p) itself are not addressed by this counterexample.

### 6.2. Even with **least** nonresidue q: a power of q is compulsory on a fixed asymmetric box

A stronger cost obstruction uses a different p. The profinite family “1 off q” is that of `notes/z86/WILD.md` §4. The increment over the bounded-in-q short-word obstruction there is an explicit payment on growing asymmetric boxes, compatible with the full selection of §5.4. Fix a sufficiently large prime q, N=q^A with fixed A≥10000. Take arbitrarily large primes p congruent to 1 modulo **all** integers ≤3N¹⁰ coprime to q, but in a fixed nonsquare class mod q. These exist by Dirichlet and have **least nonresidue exactly q**, by reciprocity and the 2-adic condition. For **every** coprime pair

    2≤X≤2N,     N⁸≤D≤N⁹,    Q_D=q^ord_q(D)≤N³,

the D wing costs ≫N in HJ length, regardless of sign. In fact put b=−p/X mod D. Then D/Q_D divides Xb+1, so b/D+1/(XD) is a rational strictly between 0 and 1 of denominator at most X Q_D. This upper approximant is a convergent, and the next digit is even-indexed and at least D/(X Q_D²)−2. For D≤M in this range, the excluded D with Q_D>N³ number at most M/N³, since they are all multiples of the same power. More precisely an O(log q) cost at such a cut would require Q_D ≫ √(D/(X log q)) by the same test. This obstruction also allows X to be divisible by q. It is not a fixed-scale lower bound on λ itself.

**Compatibility with the selection hypotheses.** Put Q=q^(⌈.2 log N/log q⌉), Y=(Q/q)V, with V coprime to q and N⁸≤Y≤2N⁸. Then α_Y=j/Q−1/(QV) modulo 1 with q∤j, since p≡1 mod V but p is not 1 mod q. Thus (7) holds: for l≤N^.1 the distance is at least 1/Q−l/(QV)≫N^(−.201). There are ≫N^(8−.201) such Y, so the O(N^(8+.12−.7)) exceptional count from §6.1 does not exhaust them. Apply §5.4 to a surviving Y, obtaining again a full bounded X wing and the inverse D prefix for ≥N^.99 primes X with D=dY or qdY, d≤N^.06. Here Q_D≤N^.261; the payment is ≫N^6.47 in every case. This time the obstruction holds at the least q and the exceptional-set comparison does not require smooth V. The explicit test shows why a product density argument at a fixed scale must retain the freedom to enter substantially higher q-powers or change scales.

## 7. Factorized inverse-phase estimate, with the precise weight limitation

**Lemma (relative to finite-field Weil and Vaughan's identity).** For Y as in §6 (product of 100 distinct primes in [N^.08,2^.01 N^.08]), **any** integer a coprime to Y and **any** real α, for an absolute κ>0,

    |∑_{N≤X≤2N prime} e(α X + a X⁻¹/Y)| ≪ N^(1−κ).                              (10)

There is no dependence on the height of a. This is the elementary factorized-modulus van der Corput argument; no novelty claim. In particular for either p≡t or unrestricted p>Y it applies with a=hp and 1≤|h|<N^.08. The contrast with §6 is exactly the weight f_X(Y)−m_X, not just the presence of the additive phase in (10).

**Proof.** First on any subinterval of an interval of length L≥N^.49 (L≤3N), the corresponding sum on integers coprime to Y is ≪ L N^(−κ₀) for some absolute κ₀>0 even if a is merely nonzero modulo **one** prime s|Y. Write the exponential as a product of the additive phase and 100 CRT factors, one per prime w, with local numerator a times the inverse of Y/w mod w. Set the value of each local factor at nonunits to 1 so it has modulus one, at initial cost O(L N^(−.08)+1) with an absolute constant from the number of primes.

Difference successively by the 99 primes other than s, using shifts wj, 1≤j≤H=⌊N^.01⌋ at the w step. Namely the squared absolute sum normalised by L² is ≪1/H plus the average of absolute normalised shifted correlations, by averaging H translates of the zero-extended function and Cauchy (the enlarged support length is ≤2L). Each such step removes the w factor, even if it is already a product of prior translates, and the linear additive phase becomes constant at step one. The final correlations on an interval of length at most L have phase mod s given by a nonzero constant times

    ∑_{ε∈{0,1}^99} (−1)^|ε| / (x + ∑ ε_i w_i j_i).

Except for O(1/H) of all shift tuples, the poles are distinct mod s: each collision fixes one coordinate mod s and H<s. The modified values at poles cost O(L/s+1) with a large absolute constant. On full periods the rational Weil bound is O(√s) due to the simple poles (not an Artin–Schreier difference plus a constant); the leftover costs ≤s. Thus the average of absolute normalised correlations is O(1/H+s^(−1/2)+s/L). Iterated Cauchy/Jensen at the preceding stages gives the asserted saving, however small.

Apply Vaughan's identity at both cutoffs N^.2 on [N,2N], also with any upper endpoint in this range. The Type I sums have outer m≤N^.4 and inner lengths ≍N/m before endpoint truncation, with possible log weights handled by partial summation; the inner coefficient is a m⁻¹ mod Y. Restrict factors to units since we are evaluating Λ on units. Type II has m,n>N^.2; partition dyadically, denote the longer scale by M≥c√N, the other by V≤C√N, MV≍N. Coefficients in both types are ≪N^o(1) by the divisor bound. Cauchy over m costs M N^o(1) in the squared bound. Opening the inner square, the diagonal costs O(MV N^o(1)), and each of O(V²) off-diagonal m-sums has inverse coefficient a(n⁻¹−n′⁻¹), nonzero at some s|Y since |n−n′|<Y, n≠n′. The additive phase remains linear and endpoint restrictions give intervals. Use the integer bound at L≍M and absorb divisor and logarithmic losses. This proves power saving for Λ, then (10) after removing prime powers and partial summation. ∎

Thus the inverse end by itself, or against an arbitrary **additive** twist, really has small Fourier coefficients on these moduli. Even adding (7) for the other end would only give a density statement counting X *without the short-row restriction*. The positive-proportion strategy for total cost cannot be deduced from this cancellation: §6.1 applies on the very same moduli.

## 8. Separate p-scale test

For p≤q^C the natural target is O(log p) with an absolute constant (or O_C(log q)). In §1 the twist charges no extra exponent on top of the unsigned gluing; §2 warns that an empty-chunk proof is unavailable. Here is another way to get genuinely short prescribed pieces in that regime, **not** to cross the critical interval.

**Proposition (relative to Weil).** At every sufficiently large prime p, take any X≍p^.05 and any unit s mod X, 1≤s<X. There exists Y∈[p^.8,2p^.8] with χ(XY)=−1, −p/Y≡s mod X, such that b=(−p/X mod Y) and its inverse a mod Y both give fractions b/Y,a/Y with ordinary digits bounded by an absolute constant through preceding denominator p^.01. One may for example take consecutive Fibonacci numbers X,s, making the entire short wing bounded as well. This does not require the BK input or either pointwise preprint.

Indeed, for Y≡−p/s mod X,

    b/Y ≡ −s/X − p/(XY),       a/Y ≡ X Y⁻¹/p − X/(pY)          (mod 1),

with inverse on the right mod p, by reciprocity. Choose one ordinary fundamental interval from a fixed bounded alphabet stopping at denominator p^.01 (first crossing), of length ≍p^(−.02). The first real phase sweeps ≍p^.15 periods with derivative ≍p^(−.65); take a preimage interval where its value mod 1 lies inside the middle half of the fundamental interval, of length ≍p^.63. Restricting to the progression gives ≍p^.58 terms. To put the second phase in the same cylinder, test X Y⁻¹/p in its middle half. With either prescribed sign of χ(Y) the main term is ≍p^.56 and the error O(√p log² p): complete the progression interval in its running index, and the target interval in F_p, using Fourier coefficient ℓ¹ norms O(log p) in normalised convention. The nonconstant frequencies give Kloosterman sums and their quadratic twists after the affine change to Y (Weil, including one-frequency degeneracies). The correction X/(pY) is negligible. This proves the claim; all glues have central digit ≥2, though it need not be uniquely largest.

**Scope and next test.** Neither §8 nor §5.4 implies a numerical improvement for λ. Already for these particular bounded ends a crude bound from y=|k b|_Y and the two prefix tests is only c≤Y/p^.02 for an uncontrolled ordinary digit c, multiplied by O(log p) digits, much worse than `WILD`. For §1 with threshold T=p^((1−η)/2) this crude cap is p^η. To get O(log p) by that gluing one needs *one* χ-negative glued point with

    ∑_{i even, T≤x_{i−1}≤p/T} c_i ≤ C log p,

not an absolute cap on every digit. Large odd digits may be useful. In particular in the convergent description a forced huge approximant **above** the input consumes this budget, as in (9); one below does not. A next test is to force an approximant from below near the entire missing scale and bound the residual even sums on both adjacent transitions. Merely forcing a polynomial-size odd digit inside the gap is not enough. This approach and (10) make no use of a critical-window assertion from a preprint.

## 9. R2a: a full-length saving by unbalanced gluing

**Theorem (PROVED relative to the inputs below; two independent hostile reviews in §0).** At all sufficiently large primes p (including 3 mod 4), write χ=(·/p), r(p/A) for negative continued-fraction length with digits ≥2, λ(p) for its minimum at 1≤A<p with χ(A)=−1, and log_j for j-fold iterated log. Then

    λ(p) ≤ (21/(8π²√e) + o(1)) log p log₂ p.                              (11)

Relative also to the Dirichlet GRH input of `WILD` §2.2 (Lean-checked, unrefereed, `notes/z84/LIT_SCOUT.md` §2; deduction not formalized),

    λ(p) ≤ (21/π² + o(1)) log₂ p log₃ p.                                   (12)

These are 7/8 of the respective z86 leading constants; comparison only to the repository, no external priority claim. No claim of removing an iterated logarithm. This part does **not** rely on §§1–8 or the Zaremba preprints. It counts *all paid digits*, not just prefixes and suffixes. The one very large digit in the glued HJ word costs one; no shortening by dropping any uncontrolled subword.

### 9.1. A sharp upper first moment on a short list

Fix 3/4<α<1, put U=⌊N^α⌋ and let N→∞. Fix c₀>0 and X∈[c₀N,N], an integer prime to p. Assume

    c ≡ p l (mod X), c l ≠ 0   ⇒   |c l| > N^(1/3).                          (13)

p can otherwise be arbitrary. In the list 1≤Y≤U, (Y,X)=1, use a=−Y/p mod X (least positive representative). For every fixed ε>0, a positive fraction (depending on ε, uniformly for large N) satisfy

    r(X/a) ≤ (6/π²+ε) log N log₂ N.                                         (14)

Here r is HJ length, and the same length holds at a⁻¹=−p/Y mod X by reversal. This sharp constant, as opposed to a bound up to an unspecified factor, is important.

Write ρ=φ(X)/X. The list has size ρU+O(τ(X)), with ρ≥N^(−o(1)). For the ordinary digits of a/X, every even-index digit ≥T has a preceding convergent n/k **above** a/X with

    1≤k<X,     1≤l=Xn−ak≤X/(Tk),    (k,n)=1,    kY≡p l (mod X).            (15)

For fixed Y this injection has no multiplicity: the odd-index convergents have distinct denominators. Only one sign of l is used. Conversely in counting this larger set of lattice hits n=(ak+l)/X is an integer. Relax coprimality to absence of common primes ≤B, for B sufficiently large fixed, using inclusion-exclusion over d dividing P=∏_{ℓ≤B prime}ℓ. When d|k,n one has d|l, and **after division** by d we still have the same congruence with k/d,l/d. Conversely the divided congruence implies divisibility of n for the original pair. This is exact even when (d,X)>1: no modular cancellation of d is used. Hence the number of these digits on the whole list is at most

    ∑_{d|P} μ(d) H_d(T),
    H_d(T)=#{1≤Y≤U, (Y,X)=1,   k,l≥1, kl≤X/(T d²), kY≡p l (mod X)}.

Using the closed upper endpoint for k makes no difference to this upper bound. Uniformly for integer 1≤T≤(log N)² and fixed d we show, for some γ>0,

    H_d(T) = ρU/(T d²) · (log X + O_d(1+log T)) + O_d(U N^(−γ)).           (16)

**Small k≤N^(3/4).** For fixed k the lattice in (Y,l) given by kY≡p l has determinant X, and adding e|Y for e|X gives determinant eX since Y ranges over all integers in the original lattice. Apply Möbius to test (Y,X)=1. In the rectangle (0,U]×(0,L_k], L_k=X/(T d² k), this gives

    ρ U L_k/X + O(τ(X)(1+J_k)),

where J_k is the largest integer number of positive multiples of one nonzero vector of the **original** lattice fitting in [−U,U]×[−L_k,L_k]. Indeed after scaling to a unit square the boundary error is O(1+1/λ₁) for the shortest vector length λ₁, and passing to a sublattice only increases that length. For example, count on parallel lines along a shortest primitive vector, with O(1) rounding per line. Writing Δ for the scaled covolume, their spacing Δ/λ₁ is ≫λ₁ by reducing the second basis vector along the first: its parallel projection is at most λ₁/2 and its length at least λ₁, so λ₁²≪Δ. Thus rounding costs O(1+λ₁/Δ)=O(1+1/λ₁). The sum of chord lengths times the spacing differs from area by O(spacing) by bounded variation, giving that error after dividing by the covolume (also for half-open edges).

We detail the sum of J_k, adapting `WILD` §3.2. Put ξ=α−3/4>0. Values J_k≤N^(ξ/3) cost O(N^(3/4+ξ/3)) altogether. For axis vectors the l-axis gives ≤1 and the Y-axis contributes at most U·gcd(k,X)/X for each k, costing ≪ U N^(3/4) τ(X)/X by the divisor sum. For non-axis long lines split k dyadically, K≤k<2K. Map (Y,l) to (c,l)=(kY,l) in the single lattice c≡p l mod X, in the box

    |c|≤2KU,    |l|≤X/(KTd²).

Each relevant line has ≥N^(ξ/3) positive multiples of its primitive vector in this box. For lines having between J and 2J such multiples (dyadic), the primitive vectors lie in the box divided by J. If these span the plane there are O(U/J²+1) by area and determinant X: triangulate the hull of all lattice points in the divided box using **every** lattice point as a vertex. Triangulate the extreme hull vertices first. Inserting a point inside a triangle or subdividing an edge (including a collinear boundary point) adds at least one nondegenerate triangle, so n points give at least n−2 triangles of area ≥X/2. If the representatives do not span the plane there is at most one line. Thus the original box contains ≪ U/J+J nonzero lattice points on such lines. By (13), J≪√(UX/N^(1/3))≪N^(α/2+1/3), a power smaller than U. Each point can come from at most τ(|c|)=N^o(1) different k. This counts all the multiples needed for the sum of J_k, since the images for fixed k are injective. Summing dyadically and including τ(X) still costs O(U N^(−γ)) for some γ>0. Thus the small-k contribution is ρU/(T d²) times ∑_{k≤N^(3/4)}1/k, to this accuracy.

**Large k>N^(3/4).** Now l≤X/(Td²N^(3/4)), and for each such l use the entire interval N^(3/4)<k≤X/(Td²l). Completion of the k and Y intervals for k≡p l/Y mod X, Y a unit, gives the zero mode ρU/X times the number of integers in that k interval. The error by Weil–Estermann is

    ≪ X^(1/2+o(1)) (l,X)^(1/2).

Indeed at a nonzero frequency pair j,h use (jl,h,X)≤(l,X)(j,h,X); summing the normalized interval coefficients times (j,h,X)^(1/2) costs X^o(1) as in `WILD` §3.2 (sum over common divisors of j,h,X, excluding (0,0)). Crucially, ∑_{l≤L}(l,X)^(1/2)≤L τ(X) by summing divisors, so the total error is ≤N^(3/4+o(1)), not N^(7/8+o(1)). Reordering the zero-mode count in k gives ∑_{N^(3/4)<k≤X/(Td²)}⌊X/(Td²k)⌋ times ρU/X. Floor errors cost O(ρU/(Td²)). Adding the small-k part proves (16).

Therefore the digit count is at most

    ρU/T · ( log X ∏_{ℓ≤B}(1−ℓ⁻²) + O_B(1+log T) ) + O_B(U N^(−γ)).

Take T₀=⌈log N log₂ N⌉. Only o(ρU) choices have a paid digit >T₀. Summing the count over 1≤T≤T₀ bounds the truncated total by

    (∏_{ℓ≤B}(1−ℓ⁻²)+o(1)) ρU log N log₂ N,

since (log T₀)²=o(log N log₂ N). Take B large so the product is <6/π²+ε/3. Markov leaves a positive fraction with the desired bound after removing the o(ρU) exceptional choices, since HJ length is at most one plus the even-index sum. This proves (14).

### 9.2. Joining on those same pairs

Suppose X with χ(X)=−1 satisfying (13) occur ≫N times in [c₀N,N], p>N³, with fixed implied constant along the sequence. Suppose also that all but o(U) of 1≤Y≤U have χ(Y)=+1. Then we have

    λ(p) ≤ (6(1+α)/π² + o(1)) log N log₂ N.                                 (17)

Indeed one may insist on ρ≫1 for ≫N of these X since ∑_{X≤N} X/φ(X)≪N by expanding the Euler product (∑_d μ²(d)/(dφ(d))<∞). Use (14) and discard the o(U) negative Y per X. This leaves ≫_ε NU pairs, from which we can also discard Y≤c₁U for sufficiently small fixed c₁. For each Y≥c₁U the list −p/X mod Y has multiplicity at most 1+N/Y. Thus the Aistleitner–Borda–Hauke (ABH) upper bound at Y used in `WILD` §2, with deviation a fixed large multiple of log Y, removes as small a fraction of NU as desired. Glue the two actual HJ wings as in `WILD` §2: with X′=−p/Y mod X, Y′=−p/X mod Y use reverse(HJ(X/X′)), (p+X′Y+XY′)/(XY), HJ(Y/Y′). The middle letter is integral by CRT and >N. The continuant is p and the denominator A satisfies XA≡+Y mod p (`Z68_SIGN.md` Lemma 1), hence χ(A)=−1 without any condition on χ(−1). Send ε to zero to obtain (17). No independence of sign, length and position was assumed.

### 9.3. Supplying the signs and separation at fixed p

For (11) fix θ>1/(4√e) sufficiently close to that threshold with θ<1/3 and take N=p^θ. For (12) fix a small ν>0 and take N=(log p)^(2+ν). In either case we prove the limsup bound (17). Suppose on a sequence p→∞ its leading coefficient is exceeded by a fixed positive amount.

Every prefix 1≤Y≤J with J→∞, J≤U, must then have o(J) negatives, uniformly in the sequential sense. Indeed a mixed prefix with both signs in fixed positive proportions would give the `WILD` §2 transfer at J, with coefficient at most 12α/π² in units of log N log₂ N, strictly less than 6(1+α)/π². A prefix with negatives in positive proportion but almost no positives would also yield such a mixed prefix: the positive harmonic mass through J is ≥(1/2+o(1))log J by 1*χ≥0 (`WILD` §2.1). Partial summation gives a prefix between J^(1/4) and J with positive proportion bounded below, and consecutive proportions change by o(1) there. This proves the assertion. It gives uniform o(1) over J∈[c N^κ,√N] for any fixed c,κ>0 when nonempty: otherwise selecting a violating J along a subsequence contradicts the sequential assertion. Also the negative harmonic mass to U is o(log U) by partial summation (discard J≤U^δ first and then let δ↓0).

**Unconditional supply.** The negative primes ℓ≤√N have reciprocal mass o(1). To recall the argument, write H for their reciprocal mass and w(n) for the number dividing n. On negative n≤U the sum of w(n)/n is ≫ H log U, by taking n=ℓm with m of positive sign and U/ℓ≥N^(α−1/2)/2. Over all n≤U the sum of w(n)²/n is ≤(1+log U)(H+H²), by expanding. Cauchy gives the claim. On the other hand take β>1/4 and κ>0 such that 1<β/((1−κ)θ)<√e and 1−κ>1/2. Burgess gives (1/2+o(1))p^β negatives through p^β (choose β<1), so by removing one negative prime divisor and Mertens the negative primes ℓ≤N^(1−κ) have reciprocal mass ≥1/2−log(β/((1−κ)θ))−o(1)≫1. Thus there are ≫N negative X=mℓ in (N/2,N] using √N<ℓ≤N^(1−κ) negative and m positive in sign: all but o(N/ℓ) possible m work by the prefix assertion, and ℓ is unique. For (13) discard at most N^(1/3+o(1)) integers X: there are O(N^(1/3) log N) pairs c,l to test and each nonzero pl−c has N^o(1) divisors since p=N^(1/θ). This supplies (17), a contradiction.

**Dirichlet GRH supply.** As in `WILD` §2.2, take m≤N^b with 0<b<1/10 and (2+ν)(1−b)>2. There are ≫ N/(m log N) primes ℓ∈(N/(2m),N/m] of the sign opposite to χ(m) by the smooth explicit formula and PNT (the weighted error at scale z is O(√z log(pz))). Summing in m gives ≫_b N distinct negative X=mℓ. Now p is not polynomial in N. But every pl−c in the separation test has O(log p) distinct prime factors, and these X all have m≤N^.1. Thus at most N^(1/3+.1+o(1))log p≤N^(1/3+.1+.5+o(1))=o(N) candidates fail (13). This too supplies (17), a contradiction.

Finally let α↓3/4, and θ↓1/(4√e) or ν↓0 respectively. Since log N log₂ N is asymptotic to θ log p log₂ p or to (2+ν) log₂ p log₃ p, these are (11) and (12). The inputs are elementary besides ABH (Thms 1,6 and Barkan–Hickerson as cited in `ZAREMBA_TRANSFER.md` §2), Weil–Estermann, Burgess and Mertens for (11), and PNT and Dirichlet GRH for (12) instead of Burgess and Mertens. This argument does not treat the arbitrary q endpoint by setting N=q: neither the supply of negative X at that scale nor the polynomial-height separation count is then justified.

## 10. An explicit arbitrary-q fallback (same order as z86)

**Corollary (PROVED relative to ABH, Weil–Estermann, §9.1, the mixed-prefix transfer of `WILD` §2, Mertens, quadratic reciprocity and the lower linear sieve).** Uniformly as an odd prime q→∞ and p ranges over primes ≡1 mod 4 with (q/p)=−1,

    λ(p) ≤ (42/π² + o(1)) log q log₂ q.                                      (18)

We do not need (11) or Burgess: p>2XY suffices to glue, without uniqueness of the middle digit. For any fixed δ∈(0,.1) take U=⌊q^(3+δ)⌋, N=q^(4+δ), α=(3+δ)/(4+δ), so U=⌊N^α⌋. Apply ABH at p for p≤2NU, with coefficient (42+12δ)/π²+o(1); henceforth suppose p>2NU. We target that same coefficient as a limsup at this δ, then send δ↓0. If p stays bounded the claim is immediate.

Suppose by contradiction the targeted coefficient is exceeded by a fixed amount along a sequence. Then every prefix up to U of length tending to infinity has o(1) negative proportion. For this inference one must check the mixed-prefix transfer size condition: even for J=U the middle digit need **not** be uniquely largest, since p may be below J³. But p>2J² suffices for the length conclusion of `WILD` §2: the proof counts pairs, glues with middle letter ≥2, and distinctness of the resulting words is unnecessary. The mixed bound would have coefficient 12(3+δ)/π², smaller than the target. Thus §9.3's interpolation applies, and the same Cauchy argument for w there gives

    ∑_{ℓ≤q^1.3, χ(ℓ)=−1} 1/ℓ = o(1)                                        (19)

on primes ℓ, since U/ℓ≫U^.5.

We need ≫U integers u∈(U/2,U] such that X=qu is separated at threshold q^1.01 in place of N^(1/3) in (13). This threshold suffices in §9.1 since the bound for J becomes ≪√(UX/q^1.01)≪U q^(−.005); all other estimates there are unchanged.

Take a prime z∈[q^1.1,q^1.2]. Its possible values have reciprocal mass ≫1 by Mertens. Any violations |cl|≤q^1.01 with c,l nonzero and c≡p l mod qz have a single rational slope a/b=c/l by cross multiplication (2q^2.02<qz for q>2^12.5). If there is a violation, put t=ab for this reduced rational. Then |t|≤q^1.01 and (t/q)=−1: q divides neither coordinate, since it would divide both and q²>q^1.01; thus (t/q)=(p/q)=(q/p). We will append to z a product D of primes ℓ∈(q^.01,q^1.3] different from q,z with

    χ(ℓ)=1,      (t/ℓ)=−1,      q^.51<D≤q^1.3.                               (20)

There is ≫1 reciprocal mass of choices uniformly. Indeed the dimension-one lower linear sieve on odd n with Jacobi (t/n)=−1 gives ≫1 reciprocal mass of n in [q^1.2,q^1.3] free of prime factors ≤q^.01. On a dyadic interval of scale V inside that range use the nonprincipal character on units modulo 4|t| (test at q). Divisibility by squarefree d coprime to 2t gives density φ(4|t|)/(8|t|d) with error O(|t|) in the count by complete periods, and other d contribute zero. Level q^.08 gives sieve ratio 8 and total remainder O(q^1.09); the main term is ≫V/log q since factors of 2t up to the sieve limit cancel against the initial density and the remaining factors of 2t thereabove are bounded in number, each ≫q^.01. The dimension condition follows by comparison with all primes by Mertens. Sum over ≫log q disjoint dyadic intervals.

Removing one prime with (t/ℓ)=−1 from these n costs at most a bounded factor in reciprocal mass, since the remaining rough cofactor has reciprocal sum bounded by the Euler product on (q^.01,q^1.3]. By (19), deleting negative χ and q,z still leaves ≫1 reciprocal mass of primes of the desired two signs. If a positive constant of this mass lies above q^.51 take D to be one such prime. Otherwise draw ordered factors from the rest with replacement, stopping when their product first exceeds q^.51. At most 52 factors suffice, with product ≤q^1.02. Normalizing the reciprocal weights to probabilities shows the stopped words have total reciprocal mass ≫1 (each weight is its probability times the total prime mass to a power ≤52), and multiplicity per product is bounded. This proves (20).

For X a multiple of qzD, a violation of the separation threshold would have c=ma, l=mb. For each ℓ|D, (20) and reciprocity imply ℓ∤pb−a. Thus even with repetitions, ℓ^e‖D implies ℓ^e|m, so D|m, impossible since |m|≤q^.505. If z admitted no violation to begin with take D=1. The integers u=zDw in (U/2,U] number ≫U after summing over z,D: zD≤q^2.5, and multiplicities are bounded since u has O(1) prime factors above q^.01 counted with repetitions. This proves the claimed supply.

Discard the o(U) u of negative sign. Also restrict to φ(X)/X≫1 on ≫U choices by averaging u/φ(u) as in §9.2. Then χ(X)=−1. For each such X, (14) gives ≫_ε U choices of Y, and we may insist on χ(Y)=+1 and Y≫_ε U. For the other wing the list u↦−p/(qu) mod Y has bounded multiplicity on units (q∤Y). ABH thus discards as small a proportion of U² pairs as desired. Joining costs at most (6(7+2δ)/π²+o(1)) log q log₂ q, by the same ε argument as in §9.2, a contradiction. This proves (18). The explicit coefficient is a fallback relative to the unspecified constant in `WILD` §3, not an order improvement or a claim that the earlier implicit optimal constant was larger.

## 11. R2b: crossing 3/4 in the arbitrary-q case

**Theorem (PROVED relative to §10's inputs, Pólya–Vinogradov, and the complete Kloosterman product estimate specified below; two independent hostile reviews in §0).** At p≡1 (4) prime, uniformly as q→∞ through odd prime nonresidues,

    λ(p) ≤ (165/(4π²) + o(1)) log q log₂ q.                                 (21)

The short-list exponent can be taken down to any fixed α just above 47/63, rather than 3/4, **for a chosen family of composite X**, not for all separated X. This improves the coefficient of (18) by a factor 55/56, not the order of growth. The mechanism is differencing in a dual variable of the actual bilinear complete sums against the *other* factors of the modulus. The construction does not use either pointwise Zaremba preprint. The independent fallbacks §§9–10 do not use this section.

### 11.1. Product estimate and differencing

Write S(a,b;m)=∑_{x mod m}^* e((a/x+bx)/m) with modular division. Write K(z)=q^(−1/2) S(1,z;q). For any fixed r≥1, distinct t_i mod q, nonzero A mod q and arbitrary h, the input is

    ∑_{z mod q} e(hz/q) ∏_{i=1}^r K(A(z+t_i)) ≪_r √q.                        (22)

This is the distinct-translates Kloosterman case of the Katz–Deligne product method (Fouvry–Kowalski–Michel, *A study in sums of products*, Phil. Trans. R. Soc. A 373 (2015)). To specify the input independently of theorem numbering: use Katz's rank-two Kloosterman sheaf, geometrically irreducible, pure of weight zero after normalization, lisse on the multiplicative group, with nontrivial tame unipotent local monodromy at zero and Swan conductor 1 at infinity. On the common affine open omitting −t_i, take the tensor of the indicated pullbacks and the linear Artin–Schreier twist. At −t₁ inertia acts nontrivially on the first factor and trivially on every other one, including the twist. Inertia alone has a fixed line (one unipotent Jordan block); its geometric normal closure is the key. This normal closure still acts trivially on those others, and has **no fixed vector** on the first dual, since its invariants would be stable under the full geometric group and the first pullback remains geometrically irreducible on deleting further points. Thus there are no geometric invariants of the dual tensor. By duality H_c² vanishes; H_c⁰ vanishes on the affine open. Rank, number of punctures and largest breaks are bounded in terms of r (linear pullbacks and twist, tensor break bounded by the maximum), so Grothendieck–Ogg–Shafarevich bounds dim H_c¹ in terms of r. Trace formula and Deligne's RH give (22), adding the O_r(1) omitted terms by Weil and the value at zero. This also explains why distinctness of the shifts is essential. Ordinary interval completion gives O_r(√q log q) on any interval of length ≤q, also with a linear twist. K is real by x↦−x.

Suppose u=R₁R₂R₃R₄, each factor coprime to q, pairwise coprime, with

    R_i ≤ q^γ_i,      γ=(.93,.87,.74,.49).

For arbitrary functions F_i of period R_i bounded by 1, every A≠0 mod q, and every interval I of integers of length ≤q,

    |∑_{j∈I} K(Aj) ∏ F_i(j)| ≪ q^(1−1/32+o(1)).                            (23)

At step i apply the shifted Cauchy inequality with shifts R_i d, 1≤d≤H_i=⌊q^(1−γ_i)⌋. Concretely, for a sum of F_i(j)G(j) with G zero-extended outside the interval, average the translates, **pull F_i outside** the shift average by periodicity and apply Cauchy in j. The support has length O(q); the squared sum normalized by q² is bounded by a constant times 1/H_i plus the average absolute shifted correlations of G normalized by q. Thus no unimodularity of F_i is assumed. The remaining factors are again bounded and periodic, the interval is intersected with a translate, and the q-trace is a product on the doubled set of shifts. Starting from {0}, if all old shifts were distinct mod q, at most O(1) choices d produce a collision since H_i<q and q∤R_i. Discard these by the trivial estimate at cost O(1/H_i) at that stage. After four steps (22) applies with r=16. Working backwards, the normalized saving exponent is at least

    min{(1−γ₁)/2,(1−γ₂)/4,(1−γ₃)/8,(1−γ₄)/16,1/32} = 1/32

up to o(1), proving (23).

### 11.2. Applying (23) to the sharp moment

Take 47/16<b<2.95, U=⌊q^b⌋, N=q^(1+b), α=b/(1+b), and X=qu with U/2<u≤U as above. Assume separation |cl|>q^1.01 as in §10. Then (14) still holds. In (16) split at k₀=U q^(−τ) where 0<τ<1/32−(3−b)/2. Equivalently the operative constraint is b>47/16+2τ. The small-k proof is unchanged except that J_k≤q^(τ/3) costs O(U q^(−2τ/3)), and J≪U q^(−.005) by separation. For large k we need l≤L=X/(Td²k₀)≪q^(1+τ). For fixed l count k in the interval (k₀,X/(Td²l)] and units Y≤U with k≡p l/Y mod X. Both interval transforms use the convention X⁻¹∑ e(−h n/X). Let B(j) be the transform for Y and C_l(h) that for k. Completion gives

    ∑_{h,j mod X} C_l(h) B(j) S(hpl,j;X).

The term h=j=0 is exactly as in §9.1. For h=0, j≠0 use the Ramanujan bound |S(0,j;X)|≤(j,X), costing X^o(1) per l by |B(j)|≪1/|j| in centred representatives. For h≠0 and q∤hl, by CRT the q factor is √q K(Aj) for some A≠0, and the other factors are periodic in j modulo R_i and by Weil–Estermann bounded by τ(R_i)√(R_i·gcd(hl,R_i)). Thus (23) applies after normalization. On intervals of length q partitioning the centred j range, the sum of the suprema plus total variations of B is O((log X)/q). Indeed |B|≪min(U/X,1/|j|), U/X≍1/q, the derivative on |j|≤q is O(U²/X²), and elsewhere the geometric series gives O((U/X)/|j|+1/j²). Hence by partial summation

    |∑_j B(j) S(hpl,j;X)| ≪ X^(1/2+o(1)) (hl,u)^(1/2) q^(−1/32).

For q|hl use the trivial completion bound with q^(1/2) in place of q^(−1/32). This is harmless on summation. In fact (hl,u)≤(h,u)(l,u) and |C_l(h)|≪1/|h|. Summing √(h,u)/|h| over nonzero centred h costs X^o(1), and imposing q|h costs only q^(−1)X^o(1) by substitution. Similarly ∑_{l≤L}√(l,u)≤L τ(u) with a factor 1/q gain when q|l. Thus the total nonzero-mode error is

    ≪ X^(1/2+o(1)) L q^(−1/32) ≪ q^((1+b)/2+1+τ−1/32+o(1)) = o(U)

with power room. This proves (16) with a power error and hence (14) in this range. Note that cancellation is on j **before** summing l, and no cancellation is posited for arbitrary coefficients on that j interval.

### 11.3. Enough such X

As in §10, use ABH directly when p≤2NU, and otherwise suppose the limsup coefficient 6(1+2b)/π² at this fixed b is exceeded by a fixed amount along a sequence. The mixed-prefix argument would have coefficient 12b/π². It follows that all but o(U) integers through U have positive sign, as do almost all in every growing prefix, and (19) holds. We construct ≫U separated u with the required four factors.

Replace z of §10 by z₁ z₂, primes with log_q z₁∈[.40,.41], log_q z₂∈[.67,.68]. This keeps reciprocal mass ≫1 and still gives uniqueness of the short rational slope modulo qz, since 1+.40+.67>2.02. In case of a violation take t as in §10. We need the detecting primes of (20) to be smaller. Apply the same lower linear sieve on dyadic blocks in [q^.62,q^.66] at level q^.06, roughness q^.012. The error on multiples of d coprime to 2t is now O_ε(q^(.505+ε)) per d, by Pólya–Vinogradov for the nonprincipal character of modulus 4|t| (or induce from its primitive character, losing a divisor bound, and include the elementary principal-term unit count). Hence the summed error is negligible. The main term, reciprocal mass, and deletion of χ-negative primes work as in §10, deleting q,z₁,z₂ too. If using the stopped product from small primes, insist on distinct primes: the collision probability in ≤52 draws is o(1) by the lower cutoff and positive reciprocal mass. We obtain ≫1 reciprocal mass of squarefree D=D₁D₂>q^.51 where D₁≤q^.66 and D₂≤q^.51. Indeed for a single prime use D₂=1; otherwise split off the last prime, the preceding product being ≤q^.51. For z not admitting a violation just use D₁=D₂=1. In either case multiples of qzD are separated as before.

Form four blocks initially (z₂,D₁,D₂,z₁). Multiply the first three by distinct new prime factors to put their respective base-q logarithms in [.90,.903], [.84,.843], [.73,.733]. Each choice has reciprocal mass ≫1 uniformly by Mertens since the exponent intervals for the added primes have fixed length and stay inside [.05,1], and exclusion of boundedly many previous prime factors costs o(1). Multiply the last block by a free integer w to put u∈(U/2,U], avoiding q and primes in the first three blocks. This leaves ≫U/(zD·product of added primes) choices: the w scale is at least a constant times q^(.458−.41), and the excluded primes are bounded in number, each ≥q^.012. The final fourth block has base-q logarithm at most 2.95−.90−.84−.73=.48. Thus all four blocks qualify. Multiplicity is bounded since every prescribed prime except the unrestricted factors of w is ≥q^.012. The reciprocal masses therefore yield ≫U distinct u. Finish as in §10 with ABH at Y and (14) at X, then send b↓47/16 to give (21). ∎

**Why this saving does not propagate directly to (11)–(12), or down to 1/2.** In this particular completion-and-difference argument the dual j scale is J=X/U. Factors removed by shifts must be O(J); a residual prime P estimated by interval completion must be ≲J² even to reach the trivial bound, since the error budget there is √P. For U near X^.75 this does not treat the X with a prime factor exceeding X^(.5+c) (c fixed positive, α sufficiently close to .75) allowed by §9.3; its GRH supply explicitly uses such a factor. More generally the large-k estimate asks for a saving J^s with s>(3−4α)/(2(1−α)) from the completed sum (cutting at k just below U). This follows by requiring X^.5 J^(1−s)<U. At α=1/2 this requires s>1; even a square-root saving would reach only α>2/3 by this budget. Finally for §11's J≍q and b=log_q U, c saving in q, the shift-length budget of r such differences requires b≤r−(2^(r+1)−2)c while completion mod q gives c≤2^(−r−1). Indeed H_i must reach q^(2^i c) at step i and H_i R_i≲q. Since one also needs b>3−2c, r≤3 gives no improvement and r≥4 gives c≤1/32. This is a calculation of the limits of these error bounds only; it does not rule out more cancellation in the bilinear sum.

## 12. R2b second route: monitoring a block of digits instead of one digit

There is a different bilinear structure when monitoring the *previous denominator* as well as (15). Here is a proved nonzero-mode estimate, for now at a prime modulus. This route has not entered (21).

**Lemma.** Let P be prime, u a unit, I any interval of residues mod P, K L=P, P^.1≤K≤P^.9. For any subintervals of [K,2K] and [L,2L], summing k,l over their respective integer points with (k,l)=1, and 1≤|h|≤P^.005, one has

    |∑_{k,l} 1_I(u l/k mod P) e(hP l⁻¹/k)| ≪ P^.99,                          (24)

where the exponential uses inverse mod k. In (15), when X=P, u=p and Y in I, one has n≡l/P mod k and hence n⁻¹≡P/l mod k. For an upper convergent the preceding denominator is this inverse (n k_prev−k n_prev=1). Conversely for the unique admissible residue Y with kY≡p l, the indicated primitive condition (n,k)=1 is exactly (l,k)=1. Thus (24) detects a coordinate that determines the reversed continued-fraction prefix, on these primitive candidates.

**Proof (rel. Weil–Estermann and rational-function Weil).** Expand 1_I at cost O(log P) in coefficient ℓ¹. For each frequency r the extra phase is e(r u l k⁻¹/P) with inverse mod P. When K≤P^.6 fix k. Complete the l-sum mod k, splitting into periods and treating the extra linear phase as a real twist; the normalized Fourier coefficients of a twisted interval of length ≤k have ℓ¹ norm O(log(2k)) by the geometric series. The Kloosterman bound gives in total

    ≪ P^o(1) K (1+L/K) √(K|h|) ≤ P^(.953+o(1)),

since P∤k. When K>P^.6, reciprocate the h-phase to e(−hP k⁻¹/l)e(hP/(kl)) with inverse now mod l. The smooth factor costs O(1+|h|) by partial summation for each l, so it remains to sum in k the product of a bounded l-periodic weight (including (k,l)=1) and e(r u l k⁻¹/P).

For r=0 the l-periodic weight has period sum bounded by (h,l)≤|h| by Ramanujan; the incomplete remainder costs O(l). For r nonzero mod P use the shifted Cauchy inequality of §11.1 with shifts l j, 1≤j≤⌊P^.05⌋, first removing the l-periodic factor. The shift range is O(P^.45)=o(K). The off-diagonal correlations on intervals of length ≤2K have phase

    e_P( r u l ((k+lj)⁻¹ − k⁻¹) ),        0<|j|≤P^.05.

Each costs O(√P log P) by completion and rational-function Weil: the two simple poles are distinct and remain so after adding a linear phase. Therefore the k-sum before partial summation is ≪K(P^(−.05)+√P log P/K)^(1/2)≪K P^(−.025). Summing l and including the smooth cost and Fourier ℓ¹ proves (24). ∎

**What this does and does not address.** This is a way to control the angular coordinate at the 2/3 transition between the two elementary one-variable completions: the extra modulus l from the angle itself gives a short period to difference out. It gives saving relative to the zero mode only if |I| is sufficiently close to P in exponent. In particular it does **not** solve the original 3/4 problem for prime P. A possible use is to show a nearly full list (length P^(1−δ)) has the typical leading HJ cost on almost all its members: derive lower concentration by detecting short blocks with (24), then combine with the sharp upper first moment. This would attack the second wing when making Y larger than u in §11. There remain the actual convergence inequalities, scale endpoints, composite moduli, sufficient separation on the second side and a quantitative intersection with the first side. No such concentration is asserted here.

## 13. R2c: a rare two-ended selection with **total** remaining cost

**PROVED relative to §1's signed boxes, Burgess, finite-field Weil, Katz's Kloosterman monodromy and Deligne RH.** This result is for the prescribed prime p itself. It strengthens the type of information in §§1–2, not the numerical λ bounds in §§9–11. We can make a rare low-cost selection at **both** ends and still control *all* the remaining paid digits, including those at the critical scale. The limitation is the depth of selection, made quantitative below.

**A bilinear lemma.** Let I,J be intervals of positive integers contained in [K,2K],[L,2L], with max I · max J < p, K,L≥p^.18, KL≥p^.99. For e∈{0,1}, A,B∈F_p not both zero,

    |∑_{k∈I,l∈J} χ(kl)^e e_p(A k/l + B l/k)| ≪ K L p^(−.002).                 (25)

Here e_p is the additive character and all quotients inside it are in F_p. If A=B=0 but e=1 the same holds by Burgess on the longer interval: its ambient length ≥p^.495, and the r=2 upper bound O(p^(3/16+o(1)) times the square root of the interval length) suffices even on subintervals.

**Proof.** Swap variables if needed to ensure B≠0. Average the shift k↦k+ab, 1≤b≤V=⌊p^.09⌋, 1≤a≤H=⌊K p^(−.10)⌋. This costs O(K L p^(−.01)) at endpoints, defining the summand as zero at poles. Write x=k/a, y=a/l. The b-sum becomes, up to factors of modulus one independent of b,

    F(x,y)=∑_{b≤V} χ(x+b)^e e_p(A y (x+b) + B/(y(x+b))).

For the multiplicity m(x,y) of (k,l,a), ∑m=|I||J|H≤O(KLH) and ∑m²≪KLH log p: xy=k/l determines the rational exactly by the product restriction, and for fixed k,l there are O(gcd(k,l)) pairs in these intervals with that ratio. Each such pair determines at most one a for the given x. Sum the gcd by divisors.

For r=12 we have

    ∑_{x∈F_p,y∈F_p^×}|F(x,y)|^(2r) ≪_r p² V^r + p V^(2r) ≪ p V^(2r).                 (26)

In the notation of the sum y≠0 is essential, and one may allow all x for the upper bound. On expansion, a tuple with matching multisets of positive and negative b's costs p², giving the first term. Otherwise put c=∑±b and R(x)=∑±1/(x+b). There is at least one simple pole, since p>2r. Away from the omitted x values the y-phase is A c y+B R(x)/y. If A c=0, summing over y gives −1 except at O_r(1) zeros of R, again O_r(p) per nonmatching tuple. If A c≠0, we get √p times the normalized Kloosterman trace K(A c B R(x)) of §11.1 (mod p), with a possible quadratic twist χ(∏(x+b)). The sum of that twisted trace over x is O_r(√p). For clarity, this uses Katz's geometric SL₂ monodromy and Deligne RH, as in `notes/z80/R_BELOW_619.md` around (K). The nonconstant rational map of bounded degree is separable for large p. After removing branch values the pullback is along a finite étale cover, hence the geometric image remains Zariski dense by connectedness; restricting open sets does not reduce it. A rank-one Kummer twist preserves irreducibility, so there is no top cohomology. The rank, number of punctures and breaks are bounded in terms of r by the degree bound and tame ramification of the map (degree <p) and twist. The trace formula gives the stated estimate, allowing boundedly many removed terms. This proves (26). By Hölder the shifted sum divided by KL is

    ≪ (log p)^(1/(2r)) · (p/(KLH))^(1/(2r)).

Indeed use ∑m, ∑m² and ∑|F|^(2r) with exponents 1−1/r, 1/(2r), 1/(2r), then divide by HVKL. Since KLH≫p^1.07, this proves (25). ∎

### 13.1. Statement of the selection

Fix 0<η≤.0001, T=p^η. Let E be a union of ordinary open CF cylinders stopping at the first denominator ≥T with digits ≤M through the crossing; M is a fixed constant. We may choose all such cylinders as in §2, or any subset; similarly G, possibly different. Assume |E|,|G|≥p^(−d) with d<η/10, where size denotes length before scaling. This is possible for all sufficiently large fixed M by §2. For the full such set, even though M is large, the measure is at most p^(−c(M,η)) for some c>0: at least log T/log(M+1) digits are required, each step losing a proportion ≫1/M by the cylinder formula. Thus these are genuinely rare constraints. By taking d smaller if needed depending on the saving in (1) at s=1/2, for either prescribed sign there are

    (1+o(1)) p |E| |G| / 2

members a with a/p∈E, a⁻¹/p∈G (least positive inverse) and that sign. For each fixed ε>0 a positive fraction of **these same members** have

    r(p/a) ≤ ( (6/π²)(1−2η) + ε ) log p log₂ p.                              (27)

This controls the remaining total, not the maximum of all digits. It is not the hoped-for O(log p) as only a small fraction of the logarithmic scale was removed. It does not import pointwise Zaremba.

### 13.2. Conditional first moment

For an even-index digit c≥H take the preceding convergent n/k with l=pn−ak>0. As in (15), kl≤p/H; now (n,k)=1 is equivalent to (l,k)=1, and a≡−l/k, a⁻¹≡−k/l mod p. Both k,l are <p for H≥2. The digits with k<T or l<T are bounded by M+2 by the two prefix tests (§2), contributing only O_M(log p) in all. For the rest count primitive k,l≥T, kl≤p/H satisfying both cylinder and sign tests. Let B₀ be a fixed large prime cutoff. Enlarge to pairs with no common prime ≤B₀ and use inclusion-exclusion. For each divisor m of the primorial through B₀, after dividing both coordinates by m we count the same tests on

    k,l≥T/m,     kl≤P_H:=p/(H m²),

with no coprimality condition. We show for 2≤H≤(log p)² that this count equals

    (|E||G|/2) · P_H ((1−2η) log p + O(1+log H)) + O_m(|E||G|P_H)             (28)

where the error constants may also depend on η,d,M. The O(1+log H) bracket is population-dependent; this transfers only the leading coefficient, not equality of secondary terms.

**Interior.** For k,l≥p^.18 split each into intervals of ratio 1+(log p)^(−2), using whole rectangles contained in the hyperbolic region for a lower bound and all meeting it for an upper bound. Even the latter have max I · max J < p since H≥2. Rectangles with lower-corner product <p^.99 cost O(p^.99 log p) trivially in total. Else expand both digital indicators on F_p by additive Fourier inversion and the sign indicator as (1±χ)/2. Each digital indicator has normalized Fourier ℓ¹ norm ≪_M T² log p since there are O_M(T²) intervals, and constant coefficient equal to its real length up to O_M(T²/p). The two arguments −l/k and −k/l give exactly (25) (including the harmless factor χ(−1) in the signed term). Thus all terms except the unsigned constant pair cost at most p^(1−.002+4η+o(1)) in total, negligible even compared with |E||G|P_H. Main terms for the upper and lower covers differ by O(|E||G|P_H): indeed the boundary strip changes the product cap by O(P_H/log²p) and counting by k costs O(P_H/log p+P_H/p^.18) integer points. This proves relative density |E||G|/2 on the interior up to the stated absolute error.

**One small coordinate.** For T/m≤k<p^.18, fix l mod k, represented by n∈{1,…,k} with pn≡l mod k. The representative a/p is exactly n/k−l/(pk) with 0<l/(pk)≤1/(Hm² k²), strictly between 0 and 1. Initially l ranges over [T/m,P_H/k] in that progression; the E test restricts this to the subset of that real segment mapping into E. For large p, for a given k,n it meets at most O_{m,M}(1) cylinders, by the minimum length ≫_M T⁻². On each resulting interval the other end and sign have density |G|/2 with **additive** count error ≪_M T² √p log² p. Indeed complete the progression in its running index mod p and the indicator of G at −k/l mod p. Apart from the unsigned zero modes these are Kloosterman sums and quadratic twists with linear argument after affine change to l, costing O(√p) by Weil (including single-frequency cases). The restriction l≠0 and endpoint rounding errors are harmless. Summed over k,n the errors cost ≪_{m,M} p^(.36+.5+2η) log²p, negligible.

For clarity we justify replacing the remaining E weight by its length **on average in k**, not on each k-grid. Endpoints of the cylinders have reduced denominators in [T,C_M T]; each cylinder is between Farey neighbours, and any interior rational has denominator ≥T. For k>C_M T a nonendpoint n/k is at distance ≥1/(k C_M T) from all endpoints, so the E test on the progression is exactly the test n/k∈E. For each cylinder in a dyadic range K≤k<2K the number of such pairs (n,k) in the interior, allowing nonprimitive pairs and also truncation to any subinterval in k, equals its area (cylinder length times the integral of k) up to O_M(K/T+1). Indeed the endpoint vectors form a unimodular basis. In its coordinates this is a planar region in the positive quadrant cut by the two bounds on k, of diameter O(K/T), with boundedly many straight edges; count by unit squares. Endpoint pairs cost O(K/T+1) as well. Weighting by the progression count P_H/k²−T/(mk)+O(1) thus gives the expected cylinder-length factor with errors per cylinder O_M((K/T+1)P_H/K²) by partial summation, plus the trivial rounding error summed over ≤O(p^.36) pairs. The sum of the former over these K is O_M(P_H/T²).

For T/m≤k≤C_M T a contributing n/k is within O_m(T⁻²) of the cylinder. Its reduced denominator is ≫_{m,M}T by the interior property or separation from the nearest endpoint unless it is itself an endpoint (then the assertion also holds). Thus even counting unreduced pairs there are O_{m,M}(1) candidates per cylinder by rational spacing. Both their contribution and the area prediction for this k range cost O_{m,M}(P_H/T²) per cylinder before the factor |G|/2. Since the number of cylinders is O_M(|E|T²), the total additional cost is O_{m,M}(|E||G|P_H). Consequently the main term for small k is |E||G|/2 times the number of unrestricted pairs there, to this accuracy. The proof for small l follows by exchanging k,l and E,G; the doubly small overlap costs O(p^.36). Finally the total count without the tests is P_H((1−2η) log p+O_m(1+log H)) by summing the hyperbola. This proves (28).

Now sum over the finitely many m with signs as in §9.1. The factor on the leading term is ∏_{ℓ≤B₀}(1−ℓ⁻²). Take B₀ sufficiently large, and sum over 2≤H≤⌈log p log₂ p⌉. A negligible fraction of the selected points have a paid digit above this ceiling in the unprotected range, by the single bound at the ceiling. The truncated first moment, including the O_M(log p) protected cost and the contribution of the units in each digit, is at most

    ( (6/π²)(1−2η)+ε/2 ) log p log₂ p

per selected point on average, for large p. Here the denominator is the signed count from (1), and ∑_{H≤⌈log p log₂ p⌉}(1+log H)/H=O((log₂ p)²). Markov proves (27). ∎

**Gap.** The point of this transfer is that a polynomially rare selection does not necessarily lose its entire density factor in the remaining moment. Unlike the concentration question in §12, it gives an actual low-cost tail with such selection. But getting an order improvement by the same calculation would require η approaching 1/2, or a way of repeatedly conditioning new ranges. The elementary Fourier ℓ¹ loss T⁴ on the interior already precludes that with (25), and the edge completion budget would also fail. (27) alone is numerically weaker than (11); it gives additional structure, not another λ record. Nor does (25) accommodate the arbitrary second-wing weights from §6.

### 13.3. An order-level test in the lattice picture (conditional only)

There is a specific operator question that would give an order saving without taking a variable-parameter limit in the expansion theorem. For each fixed 0<δ<1/10 take T=p^(1/2−δ), endpoints E,G as above with M large depending on δ and density losses small enough to use (1). Put

    Λ_a=p^(−1/2){(k,l)∈ℤ² : l≡−ak (mod p)},
    g_K=diag(√p/K,K/√p).

Let F_H count primitive vectors of a lattice in [1,2)×(0,1/H]. In these coordinates the selected digit vector (k,l) from (15) at modulus p with K≤k<2K and c≥H gives a primitive vector counted by F_H(g_K Λ_a), since in the displayed lattice the basis coordinates are k,(l+ak)/p. It suffices to take one fixed family of E,G per δ (for instance the full digit-≤M cylinders through T for each p, or subsets of length ≥p^(−d) each), the same for all K,H. Consider the following upper bound, **not proved** here:

    ∑_{a/p∈E, a⁻¹/p∈G} F_H(g_K Λ_a) ≤ C p |E| |G| / H                       (29)

for all K∈[T,p/T], H∈[2,(log p)²], with C absolute (more generally C=C(δ) with δC(δ)→0). Only nonzero residues are counted. The sign was intentionally dropped. This is a question about a marked subset of the inverse graph, not the claim of cancellation with arbitrary row weights from §6.

**Implication.** If (29) holds with the stated quantifiers then λ(p)=o(log p log₂ p). Indeed the signed denominator count follows from (1), so the average number of unprotected paid digits ≥H is O(C(δ)δ log p/H) over the negative points, by dyadic K starting at T. Truncate at ⌈log p log₂ p⌉, removing o(1) of the points. The resulting average cost is O(C(δ)δ log p log₂ p)+O_M(log p). Take the limsup for each fixed δ before sending δ to zero. This argument would not by itself give O(log p).

A feature of this test is the exact dynamics: on the p+1 index-p sublattices (adjoin the line at infinity), a↦a+j acts by lower shear [[1,0],[−j,1]] and a⁻¹↦a⁻¹+j by upper shear [[1,−j],[0,1]]. The respective endpoint indicators tolerate shifts j≪p^δ away from negligible boundary strips. They do **not** make the lattice marker invariant. In particular (2) directly estimates a product of the two shear averages on the nonconstant subspace, whereas a typical marked term would insert multiplication by a nonconstant observable **between** them. A possible next test is a relative mixing bound for this operator with a smooth compact test function on the modular surface, then controlling the cusp truncation and the anisotropy g_K. Near the ends of the K-range a shear is rescaled by as much as p^(2δ); an error estimate depending polynomially on this factor must be checked, not silently absorbed.

**First reduction of (29) (PROVED).** For fixed 0<ε<δ/4 we can in fact restrict the unresolved range to |log(K/√p)|≲ε log p, by choosing d sufficiently small *after* ε. It suffices to treat the digit events with k,l≥T. Swap k,l and a,a⁻¹ if k is larger, and sum over dyadic ranges of the **smaller** coordinate starting at T. Here is the bound for K≤√p·p^(−ε), k∈[K,2K), l≤p/(KH). We cover the integers a in E having such a vector by a union A of whole grid intervals of length ⌈p^ε⌉ (in integer units, merging the last short cell). Indeed a/p=n/k−l/(pk) lies within 1/(K²H) of n/k. After extending to cells it still lies within 2/(K²H) for large p. There are O_M(|E|K²) eligible (n,k): per cylinder, the interior fraction count is O_M((1+K/T)²) by the unimodular basis above. Outside it, within 1/K² of an endpoint of denominator ≤C_M T, the determinant with that endpoint is O_M(T/K), hence there are only O_M(1) integer determinant values and O(1+K/T) solutions per value. Thus |A|≪_M p |E|/H. For an **absolute** constant in (29), take K≥C_M T: then each cylinder contributes O(K² times its length) by the same basis (both endpoint denominators are ≤C_M T and their product is the reciprocal length, so the two coordinate bounds are ≥1); the exterior pairs must be endpoint multiples and obey the same bound. The finitely many dyadic K<C_M T cost only O_M(log₂ p) in the truncated expectation, negligible after normalization. Apply the unweighted (1) to A and the integer version of G at s=ε/2. For sufficiently small d depending on ε the error is negligible compared with p|E||G|/H. This bounds the number of such points; for H≥3 at most one primitive vector occurs in that box since two independent ones would have determinant of magnitude <p, and proportional primitive vectors coincide. Small H can be absorbed in O(log p) by Fibonacci. This leaves the central scales, even for an order gain: choosing ε small but fixed still leaves a nonempty gap, and letting ε depend on p loses the fixed-density comparison used in (1).

Thus it suffices to obtain (29) for |log(K/√p)|≤ε log p for some fixed 0<ε<δ/4 at each δ, taking d small enough for both expansions and δ C(δ)→0. For the dyadic edges one may apply the reduction with ε/2, in either orientation, and use (29) in the original orientation if neither coordinate is small.

## 14. R3a: the central marker at every individual good endpoint

We can control the previously unresolved central scales **uniformly on a single cylinder**, even on short subintervals of it. Below, for the two-sided problem this bounds the degrees of the marked inverse graph on both vertex sets. It is not yet a relative mixing bound. This part uses a real third derivative instead of a character sum.

Fix 0<δ<1/10 and 0<ε<δ/100, T=p^(1/2−δ), and take ordinary prefix cylinders at the first denominator ≥T with digits ≤M through the crossing, M fixed. Let

    p^(1/2−ε)≤K≤p^(1/2+ε),                    2≤H≤(log p)².

For a∈[1,p−1] let W(a)=F_H(g_K Λ_a), so W counts primitive (k,l) with K≤k<2K, 0<l≤p/(HK), ak+l≡0 mod p. It is 0 or 1: the determinant between two candidates is strictly smaller than p in absolute value, and primitive vectors on the same positive ray coincide. In this range primitiveness is equivalently (k,l)=1 because k,l<p.

**Local bound (PROVED rel. van der Corput's third derivative test and Erdős–Turán).** Let C be any of the cylinders and I any subinterval of C with |I|≥p^(−δ/40)|C|. Then

    ∑_{a/p∈I} W(a) ≪ p |I|/H.                                               (30)

The constant is absolute, for p sufficiently large depending on M,δ,ε. There is also the bound with a⁻¹/p∈I instead, as detailed below. Only positive upper bounds are asserted.

**Proof.** Write C=P((0,1)) with P(t)=(u+u′t)/(v+v′t) and |uv′−u′v|=1. Here T≤v≤(M+1)T and v/(M+1)≤v′≤v. The marked slope gives

    n/k=a/p+l/(pk),      n=(ak+l)/p,     (n,k)=1.

Its distance to I is at most 1/(HK²). It lies inside C since K/v→∞ and the endpoints have denominators ≤2v (a primitive n/k cannot equal either). Parametrize n/k=P(s/r) in reduced terms, with 0<s<r and k=vr+v′s. Put R=K/v; thus R/2≤r≤2R. Set z=v² |I|, so z≥p^(−δ/40)/2. Since |P′|≥1/(4v²), for fixed r all possible s lie in an interval of length O(Rz+1) with an absolute constant, ignoring coprimality. Each such pair r,s contributes at most 1+W₀ possible a, with

    0<pP(s/r)−a≤ W₀:=p/(HK²).

For W₀≥1 this proves (30) since R² z W₀=p|I|/H. For W₀<1 we must count fractional parts of pP(s/r) within W₀ of zero. For 1≤j≤p^(δ/20), the absolute third derivative in s of jpP(s/r) is

    6 j p r (v′)² / (v r+v′s)^4 ≍_M j p/(K²R) =: λ_j  (up to constants).

In particular p^(−1.04δ)≪_M λ_j ≪_M p^(−.91δ) by the choice of ε. Use the third derivative test for fixed sign and λ≤|f‴|≤Cλ (ratio at most 16 here for fixed r since v′≤v). The third derivative bound on any subinterval (enlarging length in the upper bound to O(R)) costs O_M(R λ_j^(1/6)+R^(1/2) λ_j^(−1/6)), hence ≪_M R p^(−.14δ). Erdős–Turán gives an error O_M(R p^(−.05δ)) per r, using the full R bound on the number of terms in its truncation error. This is o(Rz W₀), since W₀≥p^(−2ε)/(log p)². The product z W₀ loses at most .045δ in the exponent plus logarithms, against .05δ in the discrepancy error. Thus the main upper bound and the absorbed error O(Rz W₀) per r have absolute constants once p is sufficiently large in terms of M,δ,ε. Summing proves (30).

For the inverse version one must allow the other coordinate to be smaller than the central scale, not just interchange the two sides of the dyadic box. Write b=a⁻¹, so bl+k≡0. For a relevant l one has l≥T for large p: if l<T then l‖lb/p‖≥1/(M+2), whereas k<2K and l<T give lk/p=o(1). For l in [L,2L) with T≤L≤p/(HK), the analogous reduced fraction n′/l is within 2K/(pL) of I. This is o(1/(vL)) since Kv/p→0, so it lies in C or equals an endpoint. For L large relative to v one can count possible (r,s) as above, but for very small subintervals I and small L this may introduce a rounding error. We give the inverse estimate here for **I=C** first. Then l≥v by the endpoint denominators and the Farey property (L<v/2 is empty, and L∈[v/2,v) permits only endpoints since the minimum interior denominator is 2v+v′), and there are O((L/v)²) candidates; each costs at most 1+2K/L possible b. If L≤2K this costs O(K L/v²) and sums geometrically to O(p|C|/H). If L>2K then L is central, and the same third derivative argument with K replaced by L and threshold 2K/L gives O(K L/v²), since 2K/L≥p^(−2ε). Summing again proves the bound. For a subinterval I, put z=v²|I|. At L≥v the parameter count is O((L/v)² z+L/v), including endpoints. When L≤2K the added term costs O(K/v) per scale, negligible even after O(log p) scales since K v H log p/(p z)=o(1). For L>2K the third derivative estimate works unchanged. This establishes the inverse claim as well.

### 14.1. A weighted moment route to the joint test

Here is a different sufficient condition for the centre. It does not involve the p-Hecke points in its statement; that dependence is paid for by a finite list of weights. Write B=⌊p^σ⌋, 0<σ≤δ/4, take ε<σ/100, and let G be the **full** digit set of §13.3. On the finite projective line put g(a)=1_{a⁻¹/p∈G}−β, with the indicator zero at 0 and ∞ and β its mean. Write

    Z_w(a)=B⁻¹∑_{j=1}^B w_j g(a+j),       |w_j|≤1.

**Second moment (PROVED relative to §1 inputs).** For every fixed choice of weights, E_a |Z_w(a)|² ≪ p^(−c(σ)) with c(σ)>0. Apply §1 to the composition of weighted translation (choose translation signs according to pullback), inversion with sign absorbed in the reflected target, and uniform translation by 1,…,B on the target side. Inserting that last average costs O_M((B p^(−2δ))^(1/2)) in normalized L² by the number of endpoints. In (2) the measure now has weights, but its absolute value is dominated by the unweighted μ; all convolution powers of its adjoint square are dominated pointwise by those of the corresponding unweighted square. The same ℓ² estimate and Schur argument therefore work on the orthocomplement of constants. Apply to the centered indicator, of norm ≤1.

**Trajectory count (PROVED).** For fixed K,H the vectors

    w_j(a)=W(a+j),    1≤j≤B,

number O(B^21) as a varies; here one need only consider a∈F_p. Indeed on the lattice Λ_a before applying g_K a mark asks for a primitive vector (x,y) with

    K/√p ≤ x < 2K/√p,         0 < y−jx ≤ √p/(HK).

If there is at least one mark, that vector has length between p^(−ε) and O(B p^ε). Complete it to a unimodular basis and reduce the other vector along the first. Its length is O(B p^ε) too, by the reciprocal spacing. Consequently all possible marked vectors have integer coordinates bounded by O(B² p^(2ε)) in that basis. We need only test primitive integer pairs in that box. For every j each such pair uses four linear comparisons on the four real entries of the basis matrix. The O(B⁵ p^(4ε)) affine hyperplanes give O((B⁵ p^(4ε))⁴) sign patterns including faces (standard fixed-dimensional arrangement bound, also by recursively inserting the hyperplanes). Since p^(16ε)≪B^.16 by ε<σ/100, adding the zero trajectory gives O(B^21). This list can be taken independently of the indicator g.

**Sufficient strengthening (unproved).** Suppose for some σ as above at each δ, taking M sufficiently large, and some fixed r, one had

    sup_{|w_j|≤1} E_a |Z_w(a)|^(2r) ≪ B^(−24).                             (31)

It would suffice to have this for the actual list above. Then the mean of max_w |Z_w| on that list is ≪B^(−3/(2r)), by summation and Hölder. Shift a in the correlation E_a 1_E(a/p) W(a) g(a) by j=1,…,B; removing the shift on the first indicator costs O_M(Bp^(−2δ)). Thus this correlation has a power saving, since the remaining inner average is Z_{w(a)}(a). Provided d in §13.3 can be taken with 2d<3σ/(2r) (no circular dependence on M), the saving absorbs |E||G|/H. The constant β part is bounded by (30), with absolute implied constant. This proves the central (29) under (31). The degree estimates (30) alone instead give only O(p min(|E|,|G|)/H); ordinary unmarked expansion does not restore the missing factor in this argument.

There is a caution on the quantifiers. For σ=δ/4, arbitrary interval unions of component length p^(2δ) on the target side need **not** satisfy (31). Take a segment of ⌊p/B^10⌋ consecutive nonzero inputs, include the inverses of all its points in the target by centring an interval of length ⌈p^(2δ)⌉ at each (shifting at the edges), then merge overlaps. The density is O(B^(−2)), and one may add a disjoint or overlapping interval of length ⌊p/4⌋ to make it macroscopic. Yet all-ones weights give a moment ≫ B^(−10) on the interior of that segment regardless of r. This is not a counterexample to (31) for CF sets or for σ very small relative to δ. It precludes a naive uniform higher-moment promotion of the second-moment proof at that choice of σ.

## 15. R3b: actual central mixing for asymmetric continued-fraction endpoints

The high moment in §14 is accessible for some genuine CF sets by using their Fourier size. We reduce the trajectory exponent from 21 to just over **3** by using upper covers on the lattice space rather than exact trajectories. This allows an eighth moment. The result below treats the central region itself, **not** both depth exponents approaching 1/2.

**Central theorem.** Fix 0<δ<1/10 and 0<θ<1/16. Put T_E=p^(1/2−δ), T_G=p^θ. Let E,G be as in §13.1 (arbitrary subunions with fixed digit cap M), stopping at T_E,T_G respectively. Fix 0<σ<δ/4 so small that 4σ<1/2−8θ. If 0<ε<σ/100 and |E|,|G|≥p^(−d) with d sufficiently small relative to ε,σ, then for every p^(1/2−ε)≤K≤p^(1/2+ε), 2≤H≤(log p)²,

    ∑_{a/p∈E, a⁻¹/p∈G} W(a) ≪ p |E| |G| / H,                               (32)

with W as in §14. The constant is absolute once p is sufficiently large in terms of all fixed parameters. This version does not require the sign in the numerator. The sign restriction will be imposed by the denominator count and in the two outer ranges below.

### 15.1. A small family of upper trajectories

Let B=⌊p^σ⌋, U_j=[[1,0],[−j,1]]. Write W(Λ) for the primitive-vector test on a covolume-one lattice in

    [K/√p,2K/√p) × (0, √p/(KH)].

Thus W(Λ_a)=W(a) and U_j Λ_a=Λ_{a+j}. Let W⁺ be the primitive-vector count with both ends of each interval enlarged outwards by p^(−2ε), and W⁺⁺ with twice that enlargement. All three are O(1) absolutely. For example, after rescaling by g_K as in §13.3 the boxes fit a fixed bounded disc: two independent lattice points in the disc imply a shortest-vector lower bound by determinant one (equivalently, Minkowski II with λ₁λ₂≍1); otherwise there are at most two primitive points.

There is a family of O(B^3.2) nonnegative sequences w=(w₁,…,w_B), bounded by an absolute constant, such that for every Λ some w has

    W(U_j Λ) ≤ w_j ≤ W⁺⁺(U_j Λ)         (1≤j≤B).                             (33)

To prove this, restrict to lattices with at least one mark during this time, using the zero sequence otherwise. In SL₂(ℝ) write g=[[a,b],[c,(1+bc)/a]] and take the open box D

    |a−1|<ρ/B,     |b|<ρ/B²,     |c|<ρ,      ρ=p^(−4ε).

Its Haar volume is ≍ρ³/B³ by the local smooth positive density. For g∈D, U_j g U_j⁻¹ is I+O(ρ) for 1≤j≤B by multiplication; the same holds for D⁻¹D. The projection of D onto DΛ in the space of unimodular lattices is injective for any marked Λ. At a marked time j₀, U_{j₀}Λ has a basis of norm O(p^ε) by the completion argument of §14.1 (the marked vector has norm between p^(−ε) and O(p^ε)). A stabilizer I+O(ρ) in this basis is an integer matrix I+O(p^(2ε)ρ), necessarily I. This proves injectivity by conjugating back. Since the space has finite Haar volume, a maximal disjoint family DΛ_i with marked centres has size O(B³p^(12ε))=O(B^3.2). Every marked Λ is in D⁻¹DΛ_i for some i. Thus w_j=W⁺(U_j Λ_i) works: corresponding vectors in or near the test box move by O(p^ε ρ)=o(p^(−2ε)) in either direction, preserving primitivity. This proves (33), with no choice depending on the opposite endpoint.

### 15.2. Eighth moment and assembly

Use the inversion map on F_p with 0 sent to 0. Put β=|{b∈F_p:b/p∈G}|/p and g(a)=1_G(a⁻¹/p)−β. For any one sequence in (33),

    E_a |B⁻¹∑_j w_j g(a+j)|⁸ ≪ B^(−4) + p^(−1/2+8θ+o(1)) ≪ B^(−4).          (34)

Indeed the tuples in the expansion having no singleton shift cost O(B⁴) before normalization. At all other tuples expand the centered digital function **before** inversion by additive Fourier series, with no constant term. Its normalized ℓ¹ norm is O_M(T_G log p): up to frequency O(T_G²) by Parseval and Cauchy, and above it by the same method on dyadic blocks using the interval structure. More precisely, for a block J≤|n|<2J in centred frequencies, the ℓ² mass squared is O_M(T_G²/J) by averaging translation differences over 1≤h≤⌈2p/J⌉ (each changes the indicator on O_M(h T_G²) points; the multiplier |1−e_p(nh)|² has mean ≫1 on this block). Thus the ℓ¹ norm per block is O_M(T_G). In every expanded term the rational phase ∑ n_i/(a+j_i) has at least one nonzero simple pole at a singleton shift. Complete additive Weil, with the O(1) poles handled separately, gives O(p^(−1/2)) in the mean with constant depending only on the number of poles (≤8). Sum the eight Fourier frequencies absolutely to obtain (34).

The expected maximum absolute weighted average in (34) over the family is therefore O(B^(−.1)). Shift the sum on the left of (32) by j, average over j, and undo the shift on the first indicator only, costing O_M(p B p^(−2δ)) by the cylinder count. Apply (33) pointwise to the nonnegative remaining summands. After splitting off β, the centered term costs O(p B^(−.1)). The β term is at most

    β ∑_{a/p∈E} W⁺⁺(Λ_a) + O_M(p B p^(−2δ))

by shifting the enlarged marker back, again at the boundary cost. Here β=|G|+O_M(p^(2θ−1)). The sum is ≪p|E|/H by the same first-orientation proof of (30). For precision: the enlarged test has k between K/2 and 3K, |l|≤2p/(KH), with both signs allowed. The reduced rational n/k is within O(1/(HK²)) of the cylinder, still in its interior as K/v→∞; the test on pP(s/r) is now within O(p/(HK²)) of an integer on either side. The same length, third derivative and discrepancy estimates work with absolute constant enlargements. Thus (32) follows, for instance with 2d<.1σ. ∎

### 15.3. Total cost with one deep endpoint

**Corollary (PROVED relative to §1's signed expansion, (30), complete rational-function Weil and the estimates above).** With the depths in §15, for every ξ>0, fix ε sufficiently small in terms of δ,θ,ξ, then d sufficiently small in terms of ε,σ. Choose M large enough to have endpoint sets of the stated size (in particular the full digit-capped sets will do). For either prescribed sign, a positive proportion of those a with this sign and a/p∈E, a⁻¹/p∈G have

    r(p/a) ≤ ( (6/π²)(1/2+δ−θ) + ξ ) log p log₂ p.                           (35)

For fixed δ,θ,ξ choose σ, then ε, then d, then M; all are fixed before p→∞. Thus the coefficient relative to the typical leading coefficient can be made arbitrarily close to **7/16** with rare bounded-digit restrictions on both ends. This is a more extensive rare-event transfer than §13, **not** a λ improvement: (11) has smaller absolute constant, and (35) still has a fixed positive fraction of the ordinary cost. In particular (32) at these asymmetric depths does not prove (29) for the depths needed there.

Here are details on retaining the coefficient in the noncentral range. Write Z=p^(1/2−ε), W₁ for either E or G, W₂ for the other, T₁ for the stopping denominator threshold of W₁. Count primitive marked points 0<l≤p/(Hk), T₁≤k≤Z with 3≤H≤(log p)², at the corresponding orientation. Split k dyadically, so for a given residue multiplicity on each piece is at most one by the determinant test (a rectangle [K,2K)×(0,p/(HK)]). For a₁/p in the first endpoint set the eligible primitive n/k satisfy

    n/k−1/(Hk²) ≤ a₁/p < n/k,       l=pn−a₁k.

All candidates can be covered on each dyadic piece by a union of integer cells of length ⌈p^ε⌉ (merge the last short cell). For each relevant rational the cover costs at most p/(Hk²)+O(p^ε) points, a relative cost 1+O(Hp^(−ε)). It suffices to include the rationals interior to cylinders C of W₁ and those just outside, within 1/(Hk²); we may overcount the cells.

For each cylinder C the latter rationals including endpoints cost O_M(|C|) in the sum of 1/k². Indeed unless equal to an endpoint, k is O_M(T₁) by separation from it. Rational spacing gives O_M(1) candidates in that range and each k≥T₁. For interior reduced fractions,

    ∑_{n/k∈C, T₁≤k≤Z}^{reduced} 1/k² = (6/π²)|C| log(Z/T₁)+O_M(|C|).

To verify it, the two endpoint vectors form a unimodular basis, so that counting such fractions with k≤t amounts to counting **coprime** positive integer points in a triangle with intercepts t divided by the two endpoint denominators. Its area is |C| t²/2. Möbius inversion up to t/T₁ with the boundary error from unit squares gives (6/π²)|C| t²/2 + O_M((t/T₁) log(2t/T₁)) for t≥T₁ (including the tail of the main series). Now partially sum; the integrated error is O_M(T₁⁻²), as claimed.

Apply (1) to the cell union of each dyadic piece and W₂ at s=ε/2, imposing the sign in the count. The other orientation has the same sign since χ(a⁻¹)=χ(a). All expansion errors together are negligible even divided by the signed population and summed over H, since their number is polylogarithmic and 2d<c(ε/2) may be required. The signed population is (1+o(1))p|E||G|/2 by (1), with power-saving relative error. Consequently the expected number of hits in this orientation is at most

    H⁻¹((6/π²) log(Z/T₁)+O_M(1)) + O(p^(−c′))

for some c′>0. Outside these two ranges, any unprotected paid digit has both coordinates ≥Z and hence k≤p/Z. Use (32) over the O(ε log p+1) dyadic scales, costing O((ε log p+1)/H) with an **absolute** constant. The sum of both logarithmic widths is (1/2+δ−θ−2ε) log p. With digits protected by the two endpoints costing O_M(log p), the truncation and Markov argument of §13.2 proves (35) by taking ε small before choosing d,M. ∎

### 15.4. Can one choose an easier weight than G?

A restriction on this **particular** proof of (34) is sharp in its use of the absolute Fourier norm. Even replacing the digital set by a freely chosen subpopulation or by a probability measure supported on it cannot buy a power in that norm. This applies also to the one-sided paid-digit condition, not just bounded ordinary digits.

**Lemma (elementary apart from Selberg approximation).** Let R≤p^.5, 1≤D=p^o(1), and let μ be any probability on 1≤a<p such that on its support all even-index digits of a/p with preceding denominator ≤R are ≤D. Write μ̂(h)=E_μ e_p(ha). Then

    ∑_{h mod p} |μ̂(h)| ≥ R p^(−o(1)).                                       (36)

Indeed for each 1≤k≤R the fractional part of ka/p avoids the interval immediately below 1 of length 1/((D+3)k). Otherwise n/k=⌈ka/p⌉/k is above a/p by at most 1/((D+3)k²). Reduce n/k: its denominator k′≤k still gives a convergent by Legendre's criterion, and the next digit exceeds D and is even by the convergent error formula and side. Take a Selberg minorant in that interval at degree ⌈4(D+3)k⌉. Its mean is ≫1/((D+3)k), and each coefficient is O(1/((D+3)k)) by the L¹ approximation error. Integrating gives ∑_{1≤j≤⌈4(D+3)k⌉}|μ̂(jk)|≫1. In summing over k, each integer index occurs ≤p^o(1) times by the divisor bound and the indices are ≤p^(1+o(1)), so reduction modulo p costs at most p^o(1) more. This proves (36).

Thus θ<1/16 is the threshold of the **termwise** eighth-moment Weil budget p^(−1/2)‖μ̂‖₁⁸. It is not a necessary threshold for (32) or an impossibility of a different proof of the moment. For the full cylinders above, the L¹ upper bound in §15.2 and this lower bound on the normalized transform agree in exponent up to the density loss. Allowing a total even sum ≤C log p everywhere on the support does not eliminate the lower bound. To move further by moment methods, one needs cancellation among the several-frequency Weil sums or some other input rather than just a positive weight of small Wiener norm.

**Revised order-level test.** The entropy calculation lowers the demand of (31) even in the original symmetric-depth problem. For each fixed δ it suffices to find *one* family G at depth p^(1/2−δ) and σ≤δ/4 with

    E_a |Z_w(a)|^(2r) ≪ B^(−3−κ)

for some fixed r and κ>0, uniformly just on the model sequences of (33) for each given central K,H (the net depends on the test box but not on E,G). Indeed take ε<min(σ/100,κσ/30), so the net costs O(B^(3+κ/2)). The centered error is then O(B^(−κ/(4r))), and take 2d<σκ/(4r) as well as d small enough for off-centre mixing. This is sufficient only if the family remains available after imposing these parameter inequalities (in particular the rarity exponent cannot be chosen independently *after* fixing G). The main terms have absolute constants, so §13.3 applies. This reduction is not a proof of the displayed moment for deep G; (36) explains why the summed absolute errors of the present Weil expansion cannot supply it.

## 16. R3c: full cost versus Fourier budget, allowing leakage

A softened endpoint might be cheap *on average* without excluding every large digit. Thus (36), which uses support exclusions, does not by itself settle the low-Wiener-weight strategy. Here is a stronger test using cancellation between the frequencies of rational approximants. It applies also to signed combinations of a broad class of trace functions when the final weight is nonnegative. It does **not** preclude cancellation in the actual shifted products (34).

**Theorem (PROVED, elementary).** Let μ be a probability on 1≤a<p, p prime tending to infinity. Put L=log p and suppose for fixed 0≤θ<1/2 that

    ‖μ̂‖₁ := ∑_{h mod p} |E_μ e_p(ha)| ≤ p^(θ+o(1)).

Then

    E_μ r(p/a) ≥ (3/π²)(1−2θ)² L² − o(L²).                                 (37)

Here and in (41) the budget's o(1) is uniform in the summation range; the fixed interior margins absorb it. In particular even a soft weight giving expected HJ cost O(L log L), without pointwise exclusions, needs norm at least p^(1/2−o(1)). This is about an expectation: it is **not** a lower bound for λ or for what a first moment with truncation and removal of a small exceptional set can do. The uniform probability itself has bounded norm and typical cost of order L log L, not L².

**Proof.** For dyadic K and integer H≥3 let D_{K,H}(a) count

    K≤k<2K,     1≤l≤p/(Hk),     a≡−l/k mod p,

without a primitivity restriction, 2K<p. Each pair gives n=(ak+l)/p and hence an approximation n/k above a/p with error ≤1/(Hk²). If j=(n,k), the reduced rational is an upper convergent with next ordinary digit c even-*indexed*, and 1/(c+2) < 1/(H j²) by the error formula. For each fixed convergent and j the pair k,l is unique at given a. Consequently over any disjoint k blocks and any choices of threshold ranges H≥3,

    ∑_{K,H} D_{K,H}(a) ≤ ∑_{even-index digits c} ∑_{j≥1}(c+2)/j²
                        ≤ ζ(2) (r(p/a)+O(L)).                              (38)

Here the digit count is O(L) by Fibonacci. No truncation of c has been made; keeping multiplicity in (38) is important.

Test each block against μ by Fourier inversion. At nonzero frequency h the complete Fourier sum of D is, up to sign,

    ∑_{K≤k<2K} ∑_{l≤p/(Hk)} e_p(h l/k) ≪ p^o(1)(K+p/(HK)).                  (39)

Indeed the inner sum is bounded by O(min{p/(HK),p/|h/k|_p}) with centred residue distance. For |h/k|_p≤V there are ≪(1+KV/p)p^o(1) possible k: write k v=h+np, a nonzero integer of size O(p²), and use the divisor bound for the O(1+KV/p) choices of n, with h centred. Sum over dyadic V. Thus for fixed small ε>0, uniformly for

    K≥p^(θ+ε),     3≤H≤p^(1−θ−ε)/K,

we have E_μ D_{K,H}=(log 2 + o(1))/H. The zero mode contributes H⁻¹∑_{K≤k<2K}1/k+O(K/p) and the other frequencies cost ≪p^(θ−1+o(1))(K+p/(HK))=o(1/H). Summing H then K gives

    ∑ E_μ D_{K,H} ≥ (1/2)(1−2θ−2ε)² L² + o(L²),

by summing the linear function log(p^(1−θ−ε)/K) on the dyadic grid (O(L) total endpoint errors). Apply (38), then send ε to zero. This proves (37).

**A wider dictionary.** Suppose instead pμ(a), extended by zero at a=0, is a linear combination of functions each with *normalized* Fourier coefficients bounded by C/√p off at most C frequencies, and bounded there by C, with sum of absolute coefficients ≤p^(θ+o(1)), for fixed 0≤θ<1/4 and absolute C. Then

    E_μ r(p/a) ≥ (3/π²)(1/2−2θ)² L² − o(L²).                               (40)

Indeed the Fourier ℓ¹ sum of the **unnormalized** sums (39) over h is O(p K log p), by summing absolute geometric-series bounds for each k. For each dictionary term the exceptional nonzero frequencies cost (39), the rest cost O(K p^(−1/2) log p) in the expectation. After weighting we still have the same relative asymptotic in the triangle K≥p^(θ+ε), H≤p^(1/2−θ−ε)/K. Sum as before. Examples include additive characters, their products with bounded-degree rational additive phases with a nonzero simple pole (Weil, poles omitted), and normalized classical Kloosterman traces of linear arguments with nonzero slope (by direct Fourier transformation). No uniform claim about arbitrary functions termed “trace functions” is intended.

Thus replacing linear modes by these packets and then using termwise square-root bounds in the eighth moment would still be far short if the chosen endpoint weight must have low expected **total** cost: even a coefficient budget just below p^(1/4) is excluded by (40), versus p^(1/16) for that termwise approach. We next strengthen the obstruction to partial prefixes, truncated moments, and even some signed tests.

### 16.1. Primitive inversion at no power loss

Allow μ even to be real signed with mass 1 on [1,p−1]. In the dictionary case likewise permit a signed final combination, normalized to this mass and zero at residue 0. Take fixed exponents

    θ < x < y < 1−θ             for the ordinary Fourier budget,
    θ < x < y < 1/2−θ           for the wider dictionary budget.

For each a let S⁎(a) sum over **even-index** ordinary digits c of a/p with preceding denominator k∈[p^x,p^y]. For preceding convergent n/k put l=pn−ak. Give each digit the score

    #{H integer : 3≤H≤⌊L⌋, kl≤p/H}.

Thus S⁎≥0 and its difference from the sum of min(c,⌊L⌋) in that range is O(L) pointwise (two removed thresholds and the convergent formula). Then

    ∑_a μ(a) S⁎(a) = ((6/π²)(y−x)+o(1)) L log L.                            (41)

In particular the actual **truncated** leading cost on every such interior band is unchanged for probability weights, not just lower bounded. A real signed minorant nonpositive away from points of total cost o(L log L) on the band cannot have both such a budget and bounded total positive mass, since the nonnegative score is then uniformly o(L log L) on its positive support. There is no inference for minorants with arbitrarily large positive mass or for a signed cancellation strategy used *inside* the shifted products.

**Proof.** For H≥3, the primitive pairs in D_{K,H} are precisely the score contributions, by the upper-convergent argument; gcd(k,n)=gcd(k,l) since k<p. Apply Möbius over j|k,l. After division by j the frequency sum is of the form (39) on the k range scaled by 1/j, with cap p/(H j²) on the product. Thus the bound at nonzero frequency is

    ≪ p^o(1) (K/j + p/(HKj)).

Summing over all j≤2K costs only a logarithm. Similarly the absolute sum over frequencies used in the dictionary case is O(p K log² p) after inversion. These arguments work for any subinterval of [K,2K), including end blocks. At frequency zero the normalized count for a full block is

    ∑_{j≤2K} μ_Mob(j) [ (log 2)/(H j²) + O(1/(HjK)+K/(jp)) ],

by summing reciprocal k after division (μ_Mob denotes Möbius). The same formula holds for half-open subintervals replacing log 2 by their logarithmic width; singleton endpoints can instead be absorbed by enlarging the half-open upper bound by one at integer equality. Summing errors, the tail of ∑μ_Mob(j)/j², and all nonzero frequencies as in (39)–(40) gives an absolute power saving uniformly for H≤L in the stated interior range. This proves (41) by summing dyadic blocks and thresholds. ∎

**Bearing on deep endpoint selection.** For an endpoint with preceding denominators protected up to p^(1/2−δ), even for mean rather than pointwise protection (only a bound on the weighted *mean* truncated cost there), (41) requires Fourier exponent ≥1/2−δ, and dictionary exponent ≥min{1/4,1/2−δ}, to reduce it to o(L log L). It is therefore not enough to exploit the choice of a more efficient subpopulation and pay absolute coefficient sums in (34). This does not rule out an aggregate estimate using cross-frequency cancellation.

### 16.2. A non-Fourier sufficient condition and the remaining loss

For clarity the deep-set gap can instead be posed as a one-sided distribution question with two different shift lengths. Use the symmetric depths of §13.3. Write B=⌊p^σ⌋, with 0<σ<δ/100, and N=⌊p^δ⌋. For some 0<ρ<1/10 ask, for every S⊂F_p with |S|≥p/B^3.5, J⊂[1,B] with |J|≥B^(1−ρ), and a uniform independent choice of a∈S,j∈J,t∈[1,N], whether

    Pr[(a+j)⁻¹ + t ∈ G⁺] ≤ |G| + O(B^(−ρ)),                                 (42)

where G⁺={b+t mod p : b/p∈G, 1≤t≤N}, and 0⁻¹=0. Only a **chosen** family G at each δ is needed. Total variation closeness to uniform would be stronger than needed. As before all constants including ρ and σ must allow d sufficiently small. This is a question, not an available estimate.

**Sufficiency.** Since |G⁺|/p=|G|+O_M(p^(−δ)), and every hit of G before translation gives a hit of G⁺, (42) bounds from above the centered average over S×J. Integrate over superlevel sets J of any one nonnegative model weight of (33), using the trivial bound for smaller J. Then E_{a∈S} Z_w(a)≪B^(−ρ). Thus for each such weight at most p/B^3.5 inputs exceed B^(−ρ/2) for large p. Union over the O(B^3.2) models costs a proportion O(B^(−.3)). The upper-cover argument of §15.2 now gives (29) for the central scales by taking 2d<σρ/2, in addition to the off-centre conditions. This needs no eighth moment or two-sided bound. The protected-end constants remain fixed before p→∞.

**Loss.** The §1 mixing argument applied with these two sets of shifts bounds the probability error by O(p^(−c)√(|G⁺|/|S|)) with c depending on the smaller shift exponent. The square-root ratio can cost B^1.75. Even the hoped-for operator saving B^(−1/2) alone would not meet this budget. Thus neither this norm argument nor termwise Weil applied to (34) resolves (42). The point of the asymmetric choice N≫B^100 is to leave room for a stronger estimate on sparse inputs; it is not itself a gain. This condition is sufficient only, and may be much stronger than the actual central test.

## 17. R4a: isolating the sparse-input loss in (42)

We have **not** proved (42) at the needed size of S. Here is a test of it separating the two-point question from the higher joint input. The possible need for many separate estimates with repeated poles in (34) is avoidable. The sufficient higher-order condition below involves just the **distinct** eight-shift terms and only their upper excess. This section does not change any λ bound.

### 17.1. The actual two-point operator

Let 0<δ<1/10 be fixed, N=⌊p^δ⌋, B=⌊p^σ⌋, σ<δ/100 to be chosen sufficiently small. Take a target indicator f on F_p of a union of intervals of length ≫_M p^(2δ), extended by zero at ∞. In particular we may take the integer version of G, or G⁺ of §16.2 (merge overlaps, using cyclic intervals). With β the mean on the projective line define

    g_j(x)=f(1/(x+j))−β,       1≤j≤B.

We use uniform x on the projective line; changing to x∈F_p with 0⁻¹=0 in any single product of ≤8 factors costs O(1/p). Uniformly for j≠k,

    E_x g_j(x)g_k(x) ≪_M p^(−c(δ)),      E_x g_j(x)² = β(1−β).               (43)

Indeed in the coordinate y=1/(x+j) the second inverse is y/(1+(k−j)y). This determinant-one lower shear has nonzero lower-left entry. In the proof of (2) put it in place of S and use two independent intervals of translations of length N, since both tested functions are smooth on the larger scale p^(2δ). The coset bound is uniform: two right-shift choices at one left shift force the full upper unipotent group in the subgroup, a second left shift adds a conjugate fixing a different line. These generate SL₂ (translate the second fixed point to zero with an upper translation). Thus §1 applies with translation insertion cost O_M(p^(−δ/2)) in normalized L². This proves (43) and holds for arbitrary distinct shifts mod p, not just small ones. It avoids any height dependence on k−j.

In particular the centered translates satisfy, for all complex weights w,

    E_x |∑ w_j g_j(x)|² = (β(1−β) + O_M(B p^(−c(δ)))) ∑ |w_j|².             (44)

Choose σ small compared with c(δ). For an arbitrary J⊂[1,B] and source S⊂F_p of density α this gives, up to negligible power errors, an absolute bias bound √(β/(α|J|)) on S×J. This identifies the diagonal loss, even without appealing to a hypothetical optimal operator saving in §16.2. At α=B^(−3.5) and |J|=B it is B^1.25 √β. It is the **passage to a sparse set of inputs**, not remaining pairwise cancellation, which is not justified by this second moment. This calculation alone does not disprove (42).

### 17.2. A single distinct-shift sufficient condition

Define the real numbers

    C(j₁,…,j₈) = E_x ∏_{i=1}^8 g_{j_i}(x),
    D₈(f) = B^(−8) ∑_{ordered distinct j₁,…,j₈∈[1,B]} max{0,C(j₁,…,j₈)}.

No shifts t or source sets appear in D₈. The following reduction is elementary. For any real 0≤w_j≤1,

    E_x |B⁻¹∑ w_j g_j(x)|⁸ ≤ 2 D₈(f) + O(B^(−4)).                           (45)

To see it write z_j=w_j g_j(x), P_i=∑ z_j^i. The sum over ordered distinct tuples of the products of z_j is P₁⁸ plus a fixed linear combination of monomials ∏P_{s_i} indexed by partitions of 8 other than all-singletons (inclusion-exclusion of coincidences). Such a monomial has magnitude ≤|P₁|^a B^b with a+2b≤8, a≤6. Hence the error in the identity is ≤(1/2)|P₁|⁸+O(B⁴), by splitting at a sufficiently large constant times √B. Move this term to the left, average and use nonnegativity of the weights. This avoids erroneously estimating all repeated tuples trivially at cost O(B^(−1)). The same proof works with D₈ replaced by the single **signed**, weighted distinct sum divided by B⁸ for the chosen w, without taking any positive parts.

For instance, take f to indicate the further enlargement G⁺−[1,N] modulo p. Its mean is still |G|+O_M(p^(−δ)). A bound D₈(f)≪B^(−4) would imply (42) at ρ=.01: every hit after the shift t forces a hit of f beforehand. Take w=1_J, use Hölder on the source S at density ≥B^(−3.5), and multiply by B/|J|. The resulting error is ≪B^(.01−.5/8). Endpoint conventions cost negligibly. For the actual central test one can drop this extra uniformity altogether: (45) at f=1_G with D₈(f)≪B^(−3−κ), for any fixed 0<κ<1, suffices by the revised criterion of §15.4. The fixed bound on the model weights there can be scaled to 1. In fact one only needs the weighted upper estimate for each model, or a summed estimate on the family as below. All these estimates of D₈ or of the weighted sum at **deep** G remain unproved.

### 17.3. Restricted test with no arbitrary source or trajectory weights

Here is the most economical version obtained in this direction. It uses just one G family, and a single **independent** Haar lattice rather than the p-correlated lattice. Write dν for Haar probability on the space of unimodular lattices, U_j as in §15.1, and W⁺ the upper model test there (for the given K,H). Take f=1_G, and let

    m=∫ W⁺(Λ) dν(Λ),            R_j(Λ)=W⁺(U_j Λ)−m.

For fixed δ choose 0<κ<1, 0<σ<min(δ/100,c(δ)/2) with c from (43), 0<ε<min(σ/100,κσ/30), and the deep equal thresholds T=p^(1/2−δ) of §13.3. The following **one-sided** estimate is sufficient for the order-level improvement; it is **not proved**:

    B^(−8) ∑_{ordered distinct j_i∈[1,B]} C(j₁,…,j₈) ∫ ∏_{i=1}^8 R_{j_i}(Λ) dν(Λ)
         ≪ B^(−3−κ).                                                           (46)

Here ≪ denotes an upper bound without absolute values. It is required only for p^(1/2−ε)≤K≤p^(1/2+ε), 2≤H≤(log p)², for one sufficiently dense admissible G family, with 2d<σκ/16 and d also small enough for the two unmarked mixing estimates (§13.3, (1)), at each arbitrarily small fixed δ. No uniformity for every measurable subset of an endpoint, arbitrary S, or arbitrary J is required. The j's do not range over a large part of F_p, and the lattice in (46) is not constrained by x. This is not a necessary condition.

**Proof of sufficiency.** With x,Λ independent and Z(x,Λ)=B⁻¹∑_j R_j(Λ)g_j(x), (46) gives

    E_x ∫ |Z(x,Λ)|⁸ dν(Λ) ≪ B^(−3−κ)

by the signed distinct-sum version of (45), since the weights are uniformly bounded. Conversely the distinct expression is bounded above by a constant times this moment plus O(B^(−4)) by the same polynomial identity. For comparison, (43) gives E_x∫|Z|²=β(1−β) Var_ν(W⁺)/B + O_M(p^(−c(δ))); it does not give the requisite eighth moment.

In the original average with x∈F_p, restrict to x/p∈E and average over shifts 1≤j≤B as in §15.2, paying O_M(Bp^(−2δ)) to undo the shift on the first indicator. If there is a mark on Λ_x during these times, the whole neighbourhood DΛ_x from §15.1 has Haar measure ≫B^(−3)p^(−12ε), and every Λ there satisfies

    W(U_jΛ_x) ≤ W⁺(U_jΛ) ≤ W⁺⁺(U_jΛ_x).

Use the first inequality against the nonnegative f(1/(x+j)), averaging over this neighbourhood. The term in β is bounded using the second inequality and (30) as in §15.2. The remaining centered term is Z(x,Λ) plus m B⁻¹∑g_j(x). For x with no mark the original shifted expression is zero; on the marked x we bound the latter term in **absolute** value. Its mean absolute value is O(B^(−1/2)) by (44) with σ sufficiently small, requiring e.g. σ<c(δ)/2. The remaining error in the whole normalized count is at most

    O((B³ p^(12ε) E_x ∫|Z(x,Λ)|⁸ dν(Λ))^(1/8)) ≪ B^(−κ/16)

by Hölder. This absorbs the losses in |E||G|/H by the indicated condition on d. This proves central (29), hence the implication in §13.3 with the stated order of quantifiers. The constants in the errors may depend on fixed δ and the chosen M; only the main upper bound from (30) must be absolute. No density exponent is sent to zero inside a fixed-p count.

**Open step.** Even after the pair estimate, centering both factors and eliminating all partial diagonals, I do not have the distinct eight-shift bound (46). One could seek cancellation in the j average between the real horocycle correlation and the inverse-residue correlation, or a stronger estimate on just the latter as in §17.2. The norm tests of §16 apply to termwise absolute-value strategies, not to (46). No assertion about mixing of this order is imported from a Zaremba theorem.

## 18. Screens

Prior screens: `FRONTIER.md` §§2–4; `ZAREMBA_TRANSFER.md` §§1–5, including the per-interval Burgess conflict, which (1) bypasses only in aggregate. The z86 reviews `REVIEW_WILD_LAMBDA_OPUS2.md` and `EXPORT_OPUS.md` audit **ABH-sized** exceptional sets; (1) has a power loss, not an ABH exception estimate. No bounded-in-q short-cut conclusion survives `notes/z86/WILD.md` §4A at fixed q. Neither the repeated defect of §§6–7 there nor the separate coordinate matches of `notes/z88/OVERLAP.md` §§1–3 settle a compatible pair. At a cut p=bXY−X′Y−XY′ with XA≡Y mod p, forcing X′=Y′=1 and χ(XY)=−1 would give the desired three letters (`Z68_SIGN.md` §§2–3; the broader contraction needs X′Y′|b). Without contraction the integral test at an admissible first denominator x still needs actual divisors of px opposite mod 4x−p (B2), not (1). No bounded congruence menu (B1), ES-sized power count (B3), product coverage (B4), or averaging over p (B6); no lifting from signed or relaxed words.

|`data/z58/screens`|Logical screen, no new finite census|
|---|---|
|F1 odd squares (B5/T1)|Jacobi is trivial on units; the no-invariant twist fails in §1 and there is no negative sign supply in §9.|
|F2 numerator 8; 11,17,131,241 and `r8_zeros_1e10`|The only contemplated exit uses `DEDEKIND_ES.md` Cor.4.6 at p≡1 (8), requiring 4, not 8, in the five-slice test; long negative words imply neither.|
|F3 `composite_zeros_le8e6`, 4545|Prime field used in coset escape and transitivity; no Type II assertion.|
|F4 `star_prime_zeros`, `gstar_zeros`, 3361|No fixed line predicted. A large paid digit is not a contraction, consistent with the failed 3361 cuts in `WILD` §5.|

Replay: mathematical proofs; no computational inputs. For source inspection: `pdftotext -layout sources/z53_lit/zhang-2605.02518.pdf - | awk 'NR>=600&&NR<=647'` and `pdftotext -layout sources/z53_lit/shkredov-2603.14116.pdf - | awk 'NR>=1593&&NR<=1623||NR>=2037&&NR<=2075'`.
