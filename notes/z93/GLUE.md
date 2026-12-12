## §0
Result: Both signs mix on the near-full-dimensional inverse gluing at a prescribed prime; even a power-large paid middle digit can be forced on almost every short subinterval. Label: PROVED rel. noncommutative BSG and Helfgott growth (details below)
Scope: Partial digits, **not** a new upper bound on λ yet. No ES result.
Review: none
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

Here are details to specify exactly what growth input is needed. A coset gL of a proper subgroup receives ≤2/H mass. Indeed if two k for a fixed j work then L contains the full upper unipotent group (prime field); if a second j occurs then it also contains, after cancelling upper translations, a nonidentity lower unipotent, impossible. The same bound holds for right cosets by conjugation and persists under convolution. Put ν=μ*μ̌, with check denoting inversion, so its operator is positive and self-adjoint.

For clarity derive the flattening step. Let P=‖π‖₂ (unnormalised counting norm) for a probability π with ‖π*π‖₂ ≥ P/K, K large. Restrict π to B={P²/K⁴ ≤ π ≤ K²P²}. The discarded light part has ℓ² norm ≤P/K², the heavy part ℓ¹ norm ≤1/K², so Young's inequality costs at most 4P/K² from the convolution norm. Hence ‖1_B*1_B‖₂² ≫ K^(−10)P^(−6) ≥ K^(−22)|B|³, using |B|≤K⁴/P². By the noncommutative Balog–Szemerédi–Gowers theorem in approximate-group form (Tao, *Product set estimates for non-commutative groups*), some K^O(1)-approximate subgroup D has size ≪K^O(1)|B| and a translate gD meets B in ≫ K^(−O(1))|B| points. Thus π(gD) ≫ K^(−O(1)), since the energy lower bound and trivial |B|³ upper bound give |B|≫K^(−10/3)P^(−2).

For π a convolution power of ν take K=p^δ with δ sufficiently small depending on s. D must generate G by nonconcentration, and |D|≫H K^(−O(1)) by the singleton bound. By Helfgott's product theorem for SL₂(F_p), |D³|≫min(|D|^(1+η),|G|) for absolute η>0, while |D³|≪K^O(1)|D|. Thus |D|≫|G|K^(−O(1)), impossible if ‖π‖₂ ≥ p^(−5/4), on taking δ small enough. After boundedly many squarings (depending on s) therefore ‖ν^(*m)‖₂ ≤ p^(−5/4). Every nontrivial irreducible has dimension ≥(p−1)/2: a nontrivial upper translation character must occur since conjugates generate G, and diagonal conjugation gives the square orbit. By Schur orthogonality the operator norm of this power is ≪p·p^(−5/4). Taking 2m-th roots proves (2).

Use functions on nonzero column vectors homogeneous of degree χ, i.e. F(tv)=χ(t)F(v), with counting norm on the p+1 projective representatives (a,1), (1,0). This is a unitary G-space under pullback by inverses, with no invariant (transitive on **vectors**, and χ nontrivial). On the representatives S takes (a,1) to a(−1/a,1) for a≠0. Hence the pairing ⟨ρ(S)1_A,1_{−B}⟩ gives precisely the χ-weighted count. Replacing S by μ costs O(p^(−s/4)√(|A||B|)) by Cauchy: a translation by ≤H changes each interval at ≤2H points and acts with no sign. Apply (2). For the unweighted count use degree 1 (trivial character) and split off the constant functions; this gives the displayed main term after taking half the sum or difference. ∎

## 2. What the twist gives; a stress test of critical-denominator arguments

Fix 0<σ<η<1, put T=p^((1−η)/2). Use ordinary CF cylinders stopping at the first denominator ≥T, requiring **all** digits through that crossing to be ≤M. Use open cylinders, scaled by p and restricted to integers, and call their union A. Each has length ≍_M p^η since the stopping denominator v lies in [T,(M+1)T] and cylinder length before scaling is 1/(v(v+v_prev)). For every d>0, M sufficiently large fixed gives |A|≥p^(1−d): at each step digits >M lose ≤2/(M+1) of cylinder measure by the elementary length formula, and O(log p) steps suffice by Fibonacci growth. Integer rounding is negligible. Thus (1) gives ≥p^(1−3d) elements of **each** sign with a,a⁻¹∈A if d is sufficiently small. In particular every ordinary digit of a/p except those with preceding denominator x in [T,p/T] is bounded by M+O(1). Indeed on the left this follows by stopping; on the right a convergent with preceding denominator x has 0<|y|=|ax|_p≤p/x<T (least absolute residue), hence a⁻¹y≡±x. Bounded prefix through T for a⁻¹/p gives |y|·|a⁻¹y|_p≥p/(M+2) by the best approximation property and the convergent formula. A digit c with x|y|≤p/c is then ≤M+2. The controlled digits contribute O_M(log p) to HJ length.

**But even power-large exceptions are ubiquitous at a coarser scale.** Partition each component cylinder into consecutive chunks of length ⌈p^σ⌉, dropping remainders. For M sufficiently large depending on σ,η, **all but o(1) of these chunks** each contain an a with a⁻¹∈A and χ(a)=−1 having an even-index ordinary digit ≥p^α in the critical range, for some α=α(σ)>0. This holds also with +1, or odd index. In particular the purported contradiction just from bad points in most subintervals cannot be used to pass from (1) to ZQ_M.

To see this, fix 0<α<min{σ/10,η−σ} with 4α<c(σ/2), choose d<α/2 and M accordingly, and put D=p^((1−σ)/2−α/2), Q=⌊p^((1−σ)/2+α)⌋. For a chunk centre divided by p apply Dirichlet approximation with denominator v≤Q and error ≤1/(vQ), using reduced fractions. Those with v<D occupy at most O(p(D/Q + D²p^(σ−1)))=O(p^(1−α)) **total chunk length**, by covering the fractions with those neighbourhoods enlarged by a chunk on each side. In the rest the approximant u/v lies strictly inside the middle half of the chunk (p/(DQ)=o(p^σ)). Immediately on either chosen side take an interval of scaled distances [p/(8Q²p^α),p/(4Q²p^α)]. It has length ≍p^(σ−3α). Every integer a there has u/v as a convergent of a/p, by the 1/(2v²) criterion, and the next digit exceeds p^α by the convergent error formula. Choosing u/v **above** a/p makes that digit even-indexed ([0;c₁,…]); v∈(T,p/T). Take the union of such intervals for chunks failing the conclusion. If even a fixed positive fraction fail, this union has size ≫p^(1−d−3α). Equation (1) applied with s=σ/2 gives a contradiction. The even digit costs ≥p^α−1 in HJ length since r(p/a) differs from the sum of even digits of a/p by at most one (`ZAREMBA_TRANSFER.md` §2).

This targets the outline in Zhang arXiv:2605.02518v2 §4 pp.11–12 (`sources/z53_lit/zhang-2605.02518.pdf`), not the statement of Zaremba's conjecture. The two stopping cuts there are at t and tH with tH=√p/N^(1/20), N=p^(2ε₀), and chunk length N^(1/100); take η=2ε₀/10 and σ=2ε₀/100. One may impose the smaller digit bound throughout both stops. Even in most of these intervals one can pick well-separated bad points of Type I in nearly all chunks, with both ends controlled. In Shkredov arXiv:2603.14116v2 Prop.35 (`sources/z53_lit/shkredov-2603.14116.pdf`, p.29), the other alternative concerns **some** a in I with a⁻¹∈Z_M(t), not necessarily a⁻¹∈Z_{M*}(tH). Selecting a subset with the latter condition does not logically remove that alternative. I do not use a critical-window assertion from either preprint.

## 3. Arbitrary multiplier p at q-scale: force a sign and two good ends on one wing

Here the sign is at **another** prime, so there is no direct twist by (1). We can remove even adversarial p mod every small modulus from **one** wing by simultaneous approximation avoidance, rather than a sparse progression estimate. Nothing from the Shkredov or Zhang preprints is needed.

**Proposition.** Fix 0<η<1, d>0. Let q be any prime nonresidue at p, let r be a sufficiently large prime with q≤r^(η/2), and p>(qr)³. There are ≫r^(1−d) distinct negative HJ words at p as in `WILD` §2, with Y=r and X either u or qu, 1≤u<r. On the r wing **all** ordinary digits except those with preceding denominators in [T,r/T], T=r^((1−η)/2), are O_{η,d}(1). The bound holds even on that wing of the *unused* choice between u and qu. This is not a two-wing bound. For large q one can take r between q^(2/η) and twice that, provided p is sufficiently large in terms of q.

**Proof.** First build intervals C modulo r of cardinality ≥r^(1−δ) for arbitrarily small fixed δ>0, each constituent interval of length ≥r^(η/3), such that for every z∈C both z/r and {qz/r} have bounded ordinary digits for preceding denominators ≤T. Here is a uniform elementary construction. Start with [0,1] and divide each retained parent into R equal children at each step, R sufficiently large depending on δ. At step n+1 a parent has length R^(−n). For each m=1,q forbid

    |x−a/(mv)| ≤ 1/(R³ m v²),     R^(n−1)/4 < m v² ≤ R^n/4,

for all integers a and positive v. Distinct centres for a given m are separated by ≥4 R^(−n), and each forbidden radius is <4 R^(−n−2). Thus only one centre per m can affect a parent and at most two children per m are lost. Stop just after the first n with R^n≥4qT². The remaining intervals have lengths ≍_R 1/(qT²); their union has measure ≥(1−4/R)^(n+1)≥r^(−δ/2) for large R then large r. Scaling by r and taking interior integer points yields the asserted sizes, and the approximation inequalities give the digit condition by the convergent formula (for {qx} use translated integer numerators). This argument does not assume q is bounded.

Next take z=−u/p mod r and w=(qz)⁻¹ mod r. The choices of u and qu for X give the inverse pairs (z,qw) and (qz,w) for the r wing, up to exchanging members: indeed −p/u=z⁻¹. There are ≫r^(1−2δ) ways to get z,w∈C. Use the **unweighted** proof of (1) with modulus r and replace S by the projective map z↦1/(qz). This matrix need not have determinant one. For clarity write it as S times the diagonal map z↦−qz; conjugating the inside translations through that diagonal merely changes k to −qk in (2), and right multiplication by a fixed projective permutation preserves norms and constants. The coset argument still holds, as does translation smoothing in the original coordinates. Take δ<min{d/3,c(η/3)/2}. Exactly one of ur and qur has negative sign at p. Drop u=1, glue that choice as in `WILD` §2 with uniquely largest middle digit, and use §2's best-approximation argument on the r wing. Distinct u can give the same X at most twice. ∎

**Where the joint step is missing.** At u and qu we have prescribed the pair of ends for −p/X mod r, not for −p/r mod X. The change between u and qu need not preserve digit cost on the latter wing. Even averaging r does not fix this immediately: ABH gives an exceptional fraction for the other wing, whereas for fixed digit bound we just bought a sparse set of pairs. Forcing both via (1) would require a correlation across *varying* inversion moduli; neither (1) nor translating by a second short unipotent at r has such a conclusion. A sharper next test is to exploit a common divisor across a family of X's (not across X and Y), to retain some of the information at a fixed modulus while changing the other wing.

## 4. Screens

Prior screens: `FRONTIER.md` §§2–4; `ZAREMBA_TRANSFER.md` §§1–5, including the per-interval Burgess conflict, which (1) bypasses only in aggregate. The z86 reviews `REVIEW_WILD_LAMBDA_OPUS2.md` and `EXPORT_OPUS.md` audit **ABH-sized** exceptional sets; (1) has a power loss, not an ABH exception estimate. No bounded-in-q short-cut conclusion survives `notes/z86/WILD.md` §4A at fixed q. Neither the repeated defect of §§6–7 there nor the separate coordinate matches of `notes/z88/OVERLAP.md` §§1–3 settle a compatible pair. At a cut p=bXY−X′Y−XY′ with XA≡Y mod p, forcing X′=Y′=1 and χ(XY)=−1 would give the desired three letters (`Z68_SIGN.md` §§2–3; the broader contraction needs X′Y′|b). Without contraction the integral test at an admissible first denominator x still needs actual divisors of px opposite mod 4x−p (B2), not (1). No bounded congruence menu (B1), ES-sized power count (B3), product coverage (B4), or averaging over p (B6); no lifting from signed or relaxed words.

|`data/z58/screens`|Logical screen, no new finite census|
|---|---|
|F1 odd squares (B5/T1)|Jacobi is trivial on units; the no-invariant twist fails.|
|F2 numerator 8; 11,17,131,241 and `r8_zeros_1e10`|The only contemplated exit uses `DEDEKIND_ES.md` Cor.4.6 at p≡1 (8), requiring 4, not 8, in the five-slice test; long negative words imply neither.|
|F3 `composite_zeros_le8e6`, 4545|Prime field used in coset escape and transitivity; no Type II assertion.|
|F4 `star_prime_zeros`, `gstar_zeros`, 3361|No fixed line predicted. A large paid digit is not a contraction, consistent with the failed 3361 cuts in `WILD` §5.|

Replay: mathematical proofs; no computational inputs. For source inspection: `pdftotext -layout sources/z53_lit/zhang-2605.02518.pdf - | awk 'NR>=600&&NR<=647'` and `pdftotext -layout sources/z53_lit/shkredov-2603.14116.pdf - | awk 'NR>=1593&&NR<=1623||NR>=2037&&NR<=2075'`.
