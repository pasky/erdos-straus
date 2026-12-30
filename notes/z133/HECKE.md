# HECKE — marking the same factor on the two sides of a static repair

## §0

Result: At a prescribed prime p the framed `T_p` count is **before** the repair. CRT arranges the m-part; payment is exactly `F|4pℓ²+1` or equivalently `F|pℓ+U`, independent of the counted `A,B,k` once `(ℓ,F)` is fixed. For any incoming `H≤p^.051` the matrix has `H|X,C`; the proposed repair has `H|U|X′` and `H|C`, not necessarily H dividing the third denominator. Fixing m first leaves too few potentially payable H's to serve every first landing in HUB.

Label: §§1,4 elementary PROVED (including divisor bounds). In §§2–3 the framed estimate (7) is CONDITIONAL on (R) for the Maass spectrum, relative to classical congruence spectral decomposition and Deligne / Deligne–Serre. The separate per-F estimate at the end of §3 is PROVED rel. Weil–Estermann given (1), without (R). Supply of (1) is PROVED rel. PNT and Dirichlet GRH as in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2 (external Lean check reported, unrefereed; transfer not formalized), independent of (R). No adoption of GLN. Uniform for sufficiently large primes, no numerical onset.

Scope of §§1–4: The restricted `II₁` criterion needs no initial matrix. The count supplies no CHARGE lift, minimum, decrease or exit. No priority claim.

**Second result, §§5–7.** At a different scale, for each `H,m,ℓ` of (1) and each q of (8), a genuine Type II lift crediting H exactly can reach either target factor separately or approximate both within relative `O(p^−.08)`, keeping `pC`, `H|X,C` and the m projection. This does not help payment: for fixed `(m,ℓ)` at most **one** such q can divide `4pℓ²+1`, by size. For all but `o(#q)` q of (8), **no** standard lift at the static second slot has debt `≤p^.225`, and for at least half the §5 item 1 starts at each retained q, no lift of either type at its direct slot has debt `≤p^.08`. Neither integral slot of those starts can occur in an ES solution. The ES-only exclusions already follow from Elsholtz–Tao (ET); the extra content is the debt thresholds.

Extension (§8): For all but `o(#q)` q, choose `⌊p^.001⌋` genuine lifts at each of ≫log p scales at that static slot. Every mixed pair in their array has no direct exit at debt `≤p^.052`, larger than H. The displayed debts `h≍s_i p^.9/H` stay between order `p^.87/H` and `p^.9/H`, far above the exclusions. Their decrease at constant credit H is not a descent of minima or an approach to payment.

Label: §§5–8 PROVED relative to PNT and Lean-checked Dirichlet GRH (unrefereed; transfer not formalized) for §2's nonvacuity of (1) and classical prime-character estimates, Weil for prime Kloosterman sums (§6) and elementary inputs including divisor counts. Independent of (R) or GLN. The paths use positive integral determinant-p matrices, not exclusively square lifts. No exclusion of other q's, paths changing the static slot or solutions elsewhere.

Review: Cross-lab Opus, all **ACCEPT-WITH-FIXES**; links resolve on integration. No separate audit of these fixes, external Lean inputs or asymptotic-scale numerics.

* At `83693d2c6`, [A](../../data/z133/xreview/REVIEW_HECKE_OPUS.md) `21111bdb2` and [B](../../data/z133/xreview/REVIEW_HECKE_OPUSB.md) `2bd99880c`: §§1–4, including arithmetic, conditional operator, costs and divisor obstruction; not the external GLN dictionary. Both replayed 409; A checked 2,515 repairs and proposed the Weil alternative, B checked 2,992 matrices and 588 direct repairs.
* At `d05dccd82`, [C](../../data/z133/xreview/REVIEW_HECKE_OPUSC.md) `628ef620e`: second result in §0 and §§5–7, §1 interface, both toys, the path and slot tests at 1008114241 and 1,363 lift checks; not §§2–4.
* At `ba763cc22`, [D](../../data/z133/xreview/REVIEW_HECKE_OPUSD.md) `ce0b85fb8`: §8 and changed §0, §7 counting skeleton and reused interfaces only; 64 ordered toy pairs including 56 unequal pairs, direct lifts through debt 6 and static debt one; not the spectral or §6 Weil argument.

Triage: §§1–4 and the ES-only count NULL; §§5–8 BARRIER-SCOPED (merge the debt exclusions and mixed array into the existing FRONTIER §6 retention line, not a new line).

STATUS delta: none.

## 1. Input → two-sided repair test

Let `p≡1 (8)` be prime. H can be **any** integer from 1 through `p^.051`, e.g. the minimum debt at an incoming direct level in [HUB](../z132/HUB.md) §5. We retain H numerically, not the old denominators or their product. Choose

    m ∈ [p^.02,2p^.02] prime,   m≡3 mod 4,   (p/m)=−1,   m∤H,
    L=p^.06,   L≤ℓ≤2L,      4pℓ² ≡ −1 mod m.                         (1)

ℓ need not be prime. Take a positive integral matrix

    M = [ k  2A ]     det M = p,      k,F≡3 mod 4,     k,F<p,
        [ 2B  F ]

and impose

    C=(F+1)/4=ℓ U,    H|U,A,B,     m|F,      A≡B≡U mod m.            (2)

The comma after `H|` means separate divisibilities. At the direct level k let `X=(p+k)/4=kC−AB`. Thus `H|X,C` and

    4/p = 1/X + 1/(pC) + AB/(pXC).                                  (3)

The product AB in (3) need not have the square-class support required of a lift. **Do not call (3) an unpaid minimum.** The proposed last move keeps `pC`, replaces AB by the actual funded divisor `U²|C²`, and changes k to `k′=(p+4U²)/F`. This is [SMALL](../z131/SMALL.md) §1 (3)–(4) with `y=U,z=ℓ,w=t=1`; the initial side (3) is more general. The following three conditions are equivalent:

    k′ integral;     F/m | (4pℓ²+1)/m;     F/m | a+b+4ℓ Hm ab,       (4)
    a=(A−U)/(Hm),    b=(B−U)/(Hm).

Indeed `4ℓU=F+1`. Modulo F we have `4ℓ²(p+4U²)≡4pℓ²+1`, and

    4ℓ (AB−U²) = Hm ((F+1)(a+b)+4ℓ Hm ab).

Use `(4ℓH,F)=1` and `F|p+4AB`. This cancels only the paid m, even if `m²|F`. In particular m divides both `p+4U²` and `AB−U²`; it is not just a splitting prime. Equivalently, on the static two-unit split, `Uℓ=C` and `pℓ+U≡0 mod m` for the *actual* pair of factors of C. Full divisibility by F, not by m, is required.

In fact (4) is just `F|4pℓ²+1 ⟺ F|pℓ+U` by `4ℓU=F+1`. **Only `(ℓ,F)` matters at fixed p.** The m-part is imposed by CRT in (1)–(2), not obtained by the operator. Every divisor F passing this test with `F≡−1 mod 4Hℓ` gives the following repair without an initial matrix at all. In particular `k′≡3 mod 4` and `ℓk′−U=(ℓp+U)/F>0`; `k′` is direct at the sizes in §2. Put `X′=(p+k′)/4=C k′−U²`. Then

    4/p = 1/X′ + 1/(pC) + 1/(pℓ X′/U),      X′=U(ℓk′−U).             (5)

Thus the repaired Type II lift has coefficient 1, root U, credit U (a multiple of H), debt one. No supposition on a competing lift is needed. This is a sufficient `II₁` test, even more restricted by (1)–(2).

**Toy replay (EVIDENCE for nonvacuity of §1, outside the asymptotic sizes and §3's extra digits).** At `p=409,m=7,ℓ=2,U=15,H=1,a=1,b=14` one gets `A=22,B=113,F=119,k=87,C=30,X=124`. The remaining modulus 17 divides `a+b+4ℓ Hm ab=799`; `k′=11,X′=105` pays with denominators `105,12270,5726`. Here the (★) family `p=4uBC−u−B` itself misses ([FRONTIER](../../FRONTIER.md) §2.1). The identity can be checked by direct substitution.

## 2. A simultaneous real and finite-place hit

**(R)** is the unramified Ramanujan bound for the cuspidal Maass principal and complementary series over ℚ, all Γ₀-levels and characters, **both** parities (weight zero for even χ, weight one for odd χ): at `p∤level`, the two Satake roots have modulus one. For the other cuspidal components use Deligne for holomorphic weights ≥2 and Deligne–Serre for weight one, and their conjugates. This covers all K-types of the framed space in §3, not just the surface projection; unramified eigenvalues are common to the K-types within each representation.

**Theorem, conditional as above.** At every sufficiently large such p, every H permits `≫p^.02/log p` choices of m, each permitting `≫p^.04` choices of ℓ. For **each** allowed triple in (1), there are `≫p^.527` distinct matrices in (2) satisfying

    1.2 < F/(ℓ√p) < 1.8,
    p^.46 < A−U, B−U < 2p^.46.                                     (6)

In particular `U,A,B≍√p`, `k,k′≍√p/ℓ`, and `0<k−k′≪p^.46/ℓ` for the prospective correction (possibly rational). The count remains `≥p^(.527−o(1))` for distinct pairs `(X,C)` since these determine AB, with at most `τ(AB)` choices. It is not a count of distinct static slots C. In (6) the relative error in **each** factor is `O(p^−.04)` and both error digits vanish modulo `Hm`; the product is from an actual factorization of `kF−p`, not two marginal slot counts.

For m use PNT and the fixed-p GRH prime-character estimate on the four sign projections for `−1,p` (log-weighted errors `O(p^.01 log²p)`, nontrivial twists of conductors ≤4p), discarding the `O(1)` primes of H in the range. Then `−p` is a unit square at m so (1) gives two classes of ℓ. No average in p. The matrix supply follows next.

## 3. Framed operator and cost

Use `N=4Hℓ m≪p^.131`, `Γ=Γ(N)≤SL₂(ℤ)`, `G=SL₂(ℝ)`, and `V=vol(Γ\G)≍[SL₂(ℤ):Γ]≪N³` with one fixed Haar normalization. Impose **one** class of matrices of determinant p modulo N:

    M ≡ diag(−p,−1) mod 4Hℓ;
    F≡0, k≡1, A≡B≡(4ℓ)⁻¹ mod m.

These are compatible by (1) and give (2). Denote by Δ *all* integral matrices of determinant exactly p in that class. Use the unnormalized operator

    Tφ(g) = ∑_{M∈Γ\Δ} φ(p^(−1/2) M g).

It has degree `p+1` and norm `≤2√p` on the orthogonal complement of constants, under (R) and the standard spectral inputs below. Here are details accounting for the changing level and class.

By surjectivity of `SL₂(ℤ)→SL₂(ℤ/N)` and normality of Γ, left translation reduces the class to `diag(1,p)` at unitary cost. Conjugate by `diag(1,N)`, so the group becomes

    Γ′={γ∈Γ₀(N²): γ₁₁≡γ₂₂≡1 mod N}.

The transformed set consists exactly of integral determinant-p matrices with lower-left entry divisible by `N²` and diagonal `1,p mod N`. There are the p left cosets `[1,j;0,p]` (`0≤j<p`) and `γ_p diag(p,1)` with `γ_p∈Γ₀(N²)` of lower-right entry p modulo N, obtainable by reduction. Indeed every integral determinant-p matrix has a kernel line modulo p, and these representatives exhaust the lines; multiplying on the right by the inverse representative with the same line gives an integral matrix in Γ′. Decompose under `Γ₀(N²)/Γ′` by the lower-right Dirichlet characters mod N. In the χ-space the last branch carries `χ(p)`, so this is `√p` times the standard normalized operator. Specifically at weight zero divide `χ(p) f(pz)+∑_j f((z+j)/p)` by `√p`; in the phase-weight convention the upper triangular representatives have trivial phase. No trivial-nebentype-only or spherical-only bound suffices for this deduction.

We use the classical congruence spectral decomposition with its unramified Hecke action: constants are the only residual part, the continuous part is induced from unitary characters (two unit Satake roots), and on the cuspidal part one takes simultaneous normalized eigenforms with the indicated characters, including oldforms. The standard operator in each χ-space is normal, so these inputs and (R) give the claimed bound without a level-dependent constant. The weight-zero route in [GLN](../z132/GLN.md) §§2–3 could address at most even parity: `−I` forces odd χ to have odd K-types, and an odd-character weight-one Maass input is also needed. We do not infer (R) from GLN.

**Support without a point-evaluation assumption.** Set `L₀=diag(√ℓ,1/√ℓ)` and `w=p^−.04`. In the chart `g=[u,v;s,f]∈G` with `u=(1+vs)/f`, consider

    1.3<f<1.7,    2.6w<v−f/2, s−f/2<3.4w,

where both differences are in `(2.6w,3.4w)`. This bounded chart W has volume `≍w²`. The matrix `L₀ M L₀/√p` in a sufficiently small `O(w)` enlargement of W satisfies (6): its lower-right is `F/(ℓ√p)` and its off-diagonals are `2A/√p,2B/√p`, with `U=(F+1)/(4ℓ)`. The real determinant gives the asserted positive size of k.

Let φ be the indicator of `L₀⁻¹ W` on the quotient and ρ a probability indicator of `L₀ B(cw)` there, using a fixed smooth local metric ball at the identity and small absolute c. Both project injectively: nonidentity matrices of Γ differ from identity in some entry by at least N, whereas ratios of any two elements in either support have entries `O(ℓ)=o(N)`. Use Haar measure (not probability measure) on the quotient. Thus `‖φ‖₂≍w`, `‖ρ‖₂≍w^(−3/2)` and

    ∫ρ Tφ = (p+1) vol(W)/V + O(√p w^(−1/2)).                         (7)

The main term is `≫p^(1−3·.131−2·.04)=p^.527`, error `O(p^.52)`. A counted incidence at a source `L₀ h` with `h∈B(cw)` chooses an actual representative M of the left coset with `L₀ M L₀ h/√p∈W`, by the definition of φ. Right multiplication by `h⁻¹` gives the required enlargement uniformly on the fixed compact chart. Each coset contributes at most one to the integral; hence at least the claimed number of matrices. Replacing `√p` by `p^(1/2+7/64)` in **this framed estimate with these windows and digits** loses the margin. This is not a necessity statement for obtaining pre-repair matrices.

**Per-F alternative (rel. Weil–Estermann, given (1); review A).** Drop the extra digits of §3 and take any F in (6) with `F≡−1 mod 4Hℓ` and `m∥F`. Write `Q=F/m≍p^.54`, so `(Q,2Hm)=1`. In (2) put `A=U+Hm a, B=U+Hm b`, with each difference in `(p^θ,2p^θ)`. Modulo m the determinant condition is automatic; modulo Q it is the modular hyperbola `AB≡−p/4`, with the two variables in progressions of unit step modulo Q (i.e. step coprime to Q) of length `D=p^θ/(Hm)` up to rounding. The resulting k is direct by size and the mod-4 condition. As in §6, completion gives the count

    D² φ(Q)/Q² + O(Q^(.5+o(1))).

For composite Q the nonzero frequency pairs `(i,j)` cost `≤τ(Q)√Q·gcd(i,j,Q)^(1/2)` by Weil–Estermann. Majorize the gcd factor by the sum of `√d` over common divisors `d|Q`. At nonzero frequencies divisible by d the normalized absolute progression coefficients sum to `O((log Q)/d)` by the geometric series (the unit step permutes these frequencies); a zero coordinate costs `≤1`. Thus the axes and interior together give the stated error, including rounding of the main term.

The main term wins at `θ=.46` for `H≤p^(.035−ε)` with fixed `ε>0`, and at `θ=.49` for **all** `H≤p^.051`, since in both cases `D≫Q^(.75+δ)` for some fixed `δ>0`. There are `≍p^.48/H` such F by CRT, excluding the `m²|F` class. Hence the qualitative supply needs no (R) with the wider windows, even separately at each of these F. This does not remove the GRH input used to find m.

## 4. Where the last divisor remains

At fixed p and m, even *without* (6), the number of H admitting a repair (4) for any ℓ of (1) is `≤p^(.04+o(1))`. Indeed there are `O(p^.04)` possible ℓ. Each fixes `4pℓ²+1`; it has divisor-many F, each fixing `C=(F+1)/4` with divisor-many H. This is smaller than the `p^(.05−o(1))` possible first b's in HUB. This observation does not forbid choosing m after H, or even a single successful H. Allowing all m but still `L≤ℓ≤2L` gives only `p^(.06+o(1))`, larger than HUB's `p^.05` scale, so this counting argument no longer rules out serving every H.

At these sizes `F/m≍p^.54` whereas (6) only gives `a+b+4ℓ Hm ab ≪p^.98/(Hm)` in (4). More importantly, `F|4pℓ²+1 ⟺ F|pℓ+U` is the [SMALL](../z131/SMALL.md) §1 (3) test at `t=1`: each `(ℓ,F)` determines success or failure for **all** its matrices. At fixed ℓ at most `τ(4pℓ²+1)=p^o(1)` values of F work. Any such F with `F≡−1 mod 4Hℓ` gives (5) directly. Neither the real window nor the matrix count in (7) selects a payable F, and the CRT choice `m|F` has already been made before that count. In particular this is not a passage from ideal-class generation or a proxy main term. Compare the one-point tube cost in [POINTWISE_SPECTRAL](../../POINTWISE_SPECTRAL.md) §§3–4 and the fixed-p shell and lost class in [POINTWISE_TYPEII_SPECTRAL](../../POINTWISE_TYPEII_SPECTRAL.md) §§4,8: (7) uses the frame and finite-level digits, and does not resolve an exact shell.

|Screen|Check|
|---|---|
|F1 odd squares|The negative m in (1) is impossible at a square. The bare operator and real chart are not a square obstruction.|
|F2 numerator eight|The `4ℓU−1` and the paid divisor in (5) are for four; no extra even multiplier or conclusion for 8/131 or 8/241.|
|F3 composites|Prime p is the unramified index and the sign input; no inference for 105, 4545 or other composites.|
|F4 restricted|The prospective payment lies in `II₁`, which can miss even at primes such as 3361. No exit asserted there or at 409 or 2521. The estimates are uniform near squares, not for bounded p.|

## 5. A genuine lift at a static slot with a split cofactor

For this and the following sections change the range of F, **not** the arithmetic (1)–(5). This gives room both for an individual-F approach to the factor targets and for the direct-slot exclusion. We no longer impose the extra digits of §3. Use positive integral matrices of (2) as states with F fixed, `k=(p+4AB)/F` integral and direct (`3 mod 4` and `0<k<p`). Thus every state still gives (3). An edge is any one of:

* add a signed multiple of `HF` to A or B, adjusting k to keep the determinant (a row or column shear);
* for a prime `r∈[p^.06,2p^.06]`, `r≡1 mod m`, with `r|A`, replace `(A,B)` by `(A/r,rB)` or traverse such an edge backwards. This is conjugation `M → diag(1/r,1) M diag(r,1)`, integral on the indicated domain.

Require both ends to be states. At these sizes `r∤HF`. These are **not** claims of invariance of the set of CHARGE lifts, or of the fixed residue class in §3. The second move changes a factorization without changing the rational triple; the first generally changes its first and last slots.

**Theorem.** For every sufficiently large prime `p≡1 (8)` and every H,m,ℓ as in (1), take **all** primes q satisfying

    F=m q ∈ [p^.8,2p^.8],      F≡−1 mod 4Hℓ,       (−p/q)=1.         (8)

There are `≫p^.72/(H log p)` of them. At each, `C=(F+1)/4=ℓ U` with `H|U`, `U≍p^.74`. Items 1–3 hold together at the F of each q in (8); item 4 further restricts q.

1. There are `≥p^(.1−o(1))/H` genuine direct Type II states `A=B=T=Hh` of exact credit H and debt h (exhibited lift, not asserted minimal), with

       √(pF)/4 < T < √(pF)/3,        k_T=(p+4T²)/F,     X_T=(p+k_T)/4.

2. Every state of (2) at this F can be reached from any other in at most 260 edges. In particular from **each** state in 1, one can attain `A=U` or `B=U` separately. The test for `(U,U)` is exactly `q|4pℓ²+1`. At fixed `(m,ℓ)` **at most one q** of (8) can pass: any two distinct such primes have product `≥p^1.56/4>4pℓ²+1` for large p. The separate reachability statements impose no such divisibility.
3. There are `≫p^.398` states simultaneously satisfying

       p^.66 < A−U, B−U < 2p^.66.                                    (9)

   These give distinct left `SL₂(ℤ)` cosets of determinant-p matrices at fixed F. They also give `≥p^(.398−o(1))` different direct X at that F. Here `k,k′≍p^.68`, `k−k′≪p^.60`; these states are not claimed to be the genuine lifts in 1. This support statement uses Weil rather than (7).
4. Apart from `o(#q)` of (8), **every** direct lift retaining `pC` as its second slot has debt `>p^.225` (any positive coefficient, no credit restriction, both types). At each of the retained q, after a further deletion of `o(#q)` if necessary, one can take at least half the states in 1 so that **every** lift at `k_T` has debt `>p^.08` (arbitrary second slot, both types). There are `≥p^(.82−o(1))/H²` distinct such `X_T` over q. Neither `pC` nor such `X_T` occurs in an ES solution. For the ES-only exclusion with these quantifiers, ET already suffices (§7); the stronger statements exclude a range of debts.

The lower bounds are on **different** populations than in §§2–3. In particular we do not multiply counts from those sections with these. The large counts of states are not counts of the still-missing classes, and a failure on most of these orbits, even with no change of p, is not a failure on all of them.

**Supply and genuine states.** For (8) use the progression `q≡−1/m mod 4Hℓ` with the independent sign, by the GRH prime-character estimate as in §2. The dyadic scale is `p^(.78+o(1))`, the modulus `≪p^.111`; the twist is ramified at p. The main term in log weight is `≫p^.72/H`, error `≪p^.39 log²p`, proving the lower bound. Now `U²≡−p/4 mod m` by (1),(2). Prescribe `T=Hh≡U mod m` and either root `T²≡−p/4 mod q`, possible by (8). This gives one class of h modulo F. Take the interval in 1 and impose `(h,C/H)=1`. There are `≍p^.1/H` progression places before sieving; no prime of `C/H` divides F. Inclusion–exclusion costs `2^ω(C/H)=p^o(1)` in rounding and the surviving fraction is `≥2^−ω(C/H)=p^−o(1)`. Thus we have at least the stated supply. The resulting k is `3 mod 4` with `p/4<k_T<p/2` for large p. Since `X_T=k_T C−T²` and `(T,k_T)=1` by primality and `T<p`, `(T,X_T)=(T,C)=H`. So these give true Type II lifts of coefficient 1, root T, and credit H. Their second slot is `pC` by (3). Here `T≍p^.9`, not `O(√p)`; the directness comes from `4T²<4pF/9`.

## 6. The integral orbit and its support

**Reduction.** One can decrease A and B independently to their representatives in `[1,HF]` by the first edge, keeping all entries positive, k integral and nonincreasing. Within (2), A and B are units at F by the determinant, and in that box their values are uniquely determined by the single unit `A mod q`: the m-digit is fixed, H divides both, and `B≡−p/(4A) mod q`. Conversely every such unit gives a state by CRT, satisfying the m part of the determinant by (1). Indeed `k≤p/F+4H²F<p` for large p. The residue `3 mod 4` follows since `p≡1 mod 4` and `F≡−1 mod 4`.

For a prime r as in §5, first change A by adding `e HF` with `0≤e<r` so it is divisible by r. Apply the conjugation and reduce the enlarged B to its representative. There are at most three edges: `(A+e HF)/r≤HF`. Throughout, the two entries remain multiples of H and equal U modulo m (use `r≡1 mod m`). At no point does their product exceed `r(HF)²`, so `k≤p/F+4rH² F≪p^.962<p`. This realizes division by r on `A mod q` in the reduced box. Taking A or B equal to U individually is possible there because `(U,F)=1` and `U<HF`.

**Bounded routing.** Use all primes r of §5 with uniform probability. For any nonprincipal multiplicative character ψ mod q the absolute mean `|E ψ(r)|` is `≤p^(−.01+o(1))`: the denominator is `≫p^.06/(m log p)` and expanding the progression modulo m, the twisted prime count is `≪p^.03 log²p` by Dirichlet GRH since every twist still has the q component. The logarithm of the conductor is `O(log p)`; no cancellation over a p range. By character orthogonality the product of 80 independent draws hits **every** prescribed unit mod q, since `q p^(−.80+o(1))=o(1)` bounds the relative error. Repetitions are permitted; crucially, at **each** division the r factor is actually supplied by the preceding integral shear, and the product bound is reestablished before the next step. This is not a claim that the initial divisor bank contains such products. Including reduction at each end and reversing the final reduction costs at most 244 edges. The bound is for reachability, not for sampling one path uniformly among all edges.

**Both legs at once to precision (9).** Write `A=U+Hm a, B=U+Hm b`. In the prescribed intervals the ranges of a,b each have length `J=p^.66/(Hm)≫p^.589`. They give (2); the remaining condition is exactly `AB≡−p/4 mod q`. The count is

    (q−1) J²/q² + O(√q log²q).

Indeed expand the two progression indicators in additive characters mod q. The normalized ℓ¹ norms of their Fourier coefficients are `O(log q)` by the geometric series and `(Hm,q)=1`, and the inverse permutation contributes a Kloosterman sum bounded by `2√q` at every nonzero frequency pair, including the axes. The endpoint rounding at the zero pair is absorbed. The main term is `≫p^.398` vs `p^(.39+o(1))`. All pairs have A and B smaller than F and give direct k in the stated range by size. At fixed F the kernel line mod p determines B using the row `(2B,F)` and `B<p`, then A by its reduction mod F since `(B,F)=1`. Distinct states here thus give distinct left cosets already at level one. For the direct X count, X and F determine the integer product AB exactly, hence the factor pair up to `p^o(1)`. Across different F we only assert this bound on multiplicity for the ordered pair `(X,C)`, not for unmarked Hecke cosets.

**Example (EVIDENCE, arithmetic only, outside the size prescriptions).** At `p=1008114241≡1 mod 840`, use `H=2,m=11,ℓ=2,q=29,F=319,C=80,U=40`. A genuine lift has `T=141874`, `k_T=255551855`, `X_T=315916524`. The pairs

    (141874,141874) → (238,141874) → (238,238)
     → (37880,238) → (40,225386) → (40,172)
     → (11524,172) → (172,11524) → (172,40)

use shears by multiples of 638 and the primes 947 and 67, both `1 mod 11`. Check primality by trial division and directness at each pair using `k=(p+4AB)/319`. The target `(40,40)` fails at 29. Neither starting integral slot has an ES completion: enumerate `y z|80` for `319|p z+y`, and `y V|315916524` for `255551855|V+α y` with both α below. Both tests give empty lists. These are the debt-one screens of §7, not a numerical verification of its thresholds.

## 7. Two exclusions among the same genuine starts

For clarity the standard lift notation at an arbitrary direct level d is now

    X=(p+d)/4=G y V,     u=y h,     (V,h)=1,
    d z=V+α y h²,        α=1 (II) or p (I).

These are the equations of [ISLAND](../z132/ISLAND.md) §1 with renamed letters. The credit is `Gy`, debt h, second slot `pGyz`; this includes unrestricted coefficients and positive lifts (multiply the defining congruence by V). We need only necessary conditions for the two counts.

**Static.** At `pGyz=pC` we have `F V=p z+α y h²`, excluding I since `F,V<p`. To count any occurrence with `h≤Z=p^.225`, strip the fixed product `Hℓ` from `Gyz=C`, writing

    G=G₀G₁,   y=y₀y₁,   z=z₀z₁,   G₀ y₀ z₀=Hℓ.

Such an assignment exists by prime valuations, with `p^o(1)` choices. Two of `G₁,y₁,z₁` have product `≪(p^.74/H)^(2/3)`. Fix that pair, in `≤(p^.74/H)^(2/3) p^o(1)` ways including the choice of which pair. All three of G,y,z are now determined mod m, since `4Gyz≡1 mod m`. Thus `p z+y h²≡0 mod m` leaves at most two classes of h. Finally, depending on the pair, F divides one of the known **positive** integers

    (y,z): p z+y h²;   (G,y): p+4G y² h²;   (G,z): 4G p z²+h².

The latter tests follow by multiplying the first by `4Gy,4Gz` respectively. Each leaves only divisor-many F. The number of q lost is at most

    p^o(1) (p^.74/H)^(2/3) (1+Z/m) = o(p^.72/(H log p));

indeed the ratio up to subpowers is `≤p^(.74·(2/3)+.205−.72+.051/3)≤p^−.004`. This counts against the actual primes of (8), not against possible real values of C.

An ES solution retaining `pC` would split `F/(pC)` and force `F|p z+y` with `y z|C` by [SMALL](../z131/SMALL.md) §1: the two coprime summands in the divisor test cannot both use only C, since `C+1<F`. This is already covered by the same count with `h=1` (whether or not a direct level was specified). For this ES-only exclusion one can instead use Elsholtz–Tao Prop. 1.7: at prime p there are `≤p^(.6+o(1))` solutions, hence that many possible denominators up to a constant. Each `pC` fixes q in (8), and `#q≥p^(.669−o(1))`.

**Direct.** For any `d` with `H|X`, count the existence of a lift of either type with `h≤p^.08`. Strip H from `G y V` in the same manner. Fix the two smallest remaining factors, costing `≤(p/H)^(2/3) p^o(1)` choices. With h and α also fixed we now have, according to which pair was fixed,

    (y,V): d | V+α y h²;   (G,y): d | p+4α G y² h²;   (G,V): d | 4G V²+α p h².

These follow by multiplying by `4Gy,4GV` and using `4G y V≡p mod d`. Thus at most `p^(.08+o(1))(p/H)^(2/3)` direct d are bad in this sense. This also covers any ES solution at X, by splitting `d/(pX)`: there must be a pair with `yV|X` and `d|V+α y`, up to exchange.

Over (8), after the static deletion, the count in §5 item 1 is at least `p^(.82−o(1))/H²`. For each such d the multiplicity in this count is `≤p^o(1)`: indeed `4T²≡−p mod d`, `T<d` since `d>p/4` while `T≪p^.9`, and there are at most `2^ω(d)` roots; T fixes F and q. Thus the direct deletion is negligible even as a count of the constructed states: the ratio is at most `p^(.08+2/3−.82+4·.051/3+o(1))=o(1)`. Moreover the number of q where it deletes more than half of item 1 is negligible, by the uniform lower bound `p^(.1−o(1))/H` per q. This proves §5 item 4.

For the direct ES-only exclusion, the same multiplicity bound and ET already give `≤p^(.6+o(1))` starts using a solution denominator, against `≥p^(.718−o(1))` distinct `X_T`. Since each q has `≥p^(.049−o(1))` starts, losing a majority this way affects only `o(#q)` q. The gain beyond this comparison is the two **positive debt thresholds**, not the absence of an ES solution using a generic slot.

**Meaning.** Separate access to `A=U` and `B=U` is reachability in the unit group mod q. Neither it nor a joint approximation changes (4): at most one q for the fixed `(m,ℓ)` can divide `4pℓ²+1`, without any statistics. The static count above also rules out cheap lifts using *other* choices of factors at the retained slots. This does not exclude using a special q discarded in §7 or changing the static slot. The two large costs at `X_T,pC` refer to unrestricted competitors retaining one specific slot in its specified role, not to the minimum over levels. All screens of §4 apply; the elementary upper counts alone, unlike (1),(8), need no nonresidue supply.

## 8. Many decreasing square states and all their mixed pairs

**Extension, same H,m,ℓ and all but `o(#q)` in (8).** Write `I=⌊.03 log p/log 4⌋`, `s_i=4^−i` for `0≤i≤I`. For each remaining q there are sets `𝒯_i` of `⌊p^.001⌋` distinct roots T at each of the scales

    s_i √(pF)/4 < T < s_i √(pF)/3.

They are in **one** common class modulo HF, meet the genuine credit-H requirements of §5 item 1 apart from the changed sizes, and their full Cartesian square (take the union of the sets before squaring) consists of matrix states

    A=T,    B=T′,        k=(p+4TT′)/F,     X=(p+k)/4.

At **every** one of these k, no direct lift of either type has debt `≤p^.052`. The static exclusion of §7 holds on the whole array. Consequently arbitrary choices of one T at each scale can be joined in order on the diagonal, by two shears at each step, with no possible ES completion of either integral slot anywhere on this path. Between consecutive diagonal states the genuine displayed debts `T/H` drop by a factor at least three, with a total drop `≫p^.03`. But the credit stays H throughout the diagonal, and `h=T/H≍s_i p^.9/H` stays between order `p^.87/H` and `p^.9/H`. These displayed debts never approach the exclusion thresholds; the decrease is not a descent toward payment, nor a statement about minima. The mixed states need not be lifts. The statement concerns the rectangular array, **not** all possible paths in §6.

**Proof.** In §5 item 1 use just one orientation at q for the entire construction. Use the same class and coprimality condition at every scale. The full sets before selection, `𝒜_i(q)`, have size `≥W_i p^−o(1)` uniformly by the same inclusion–exclusion, where

    W_i=s_i p^.1/H ≥ p^.07/H ≥ p^.019.

Mixed pairs automatically satisfy (2); positivity and `k<p` follow from the size bound at `i=0`. Call d bad when it is a direct level, H divides its X, and some lift there has debt at most `p^.052`. By §7 there are at most

    B₀=p^(.052+o(1)) (p/H)^(2/3)

bad d. We need an upper bound on the number of ordered pairs in `𝒜_i(q)×𝒜_j(q)` landing at a bad d, summed over q of (8) with everything else fixed. Suppose `i≤j`. Equal pairs cost at most `B₀ p^o(1)` by the §7 root argument: `d≫p^.94` since `s_i≥p^−.03` and `T≪p^.9`. Unequal pairs cost `≤B₀ W_i p^o(1)`, including both orders if `i=j`. Indeed take

    n=|T−T′|/(HF) ∈ [1,O(W_i)],       β=nH.

Then `p+4TT′=dF` implies

    (2β²F+d)² − (2β(T+T′))² = d²+4β²p.

For fixed d,n the positive integer on the right has polynomial size, so there are at most divisor-many F and sums `T+T′`. F fixes q and the difference up to sign. `B₀` bounds levels, not pairs; the identity converts that into a pair bound with loss `O(W_i)` up to divisor factors.

Choose q uniformly from (8), and at that q draw `⌊p^.001⌋` elements independently with replacement from each `𝒜_i(q)`. For any two different draw positions, including within a scale, the probability of a bad d is therefore

    ≤ B₀ p^o(1) / ((#q) W_j)
    ≤ p^(.052+2/3−.72−.07+4·.051/3+o(1)) ≤ p^−.003

for sufficiently large p. For the diagonal of a single draw use the equal-pair bound divided by `(#q) W_i p^−o(1)`, with the same conclusion. Collisions within one scale at different positions cost at most `p^(−.019+o(1))` per pair. There are `p^(.002+o(1))` position pairs, so the probability of *any* failure tends to zero. A q permitting no selection has conditional failure probability one. Remove those q and the exceptional q of §7. This proves the claimed simultaneous statement without any independence assumption about the direct levels. ∎
