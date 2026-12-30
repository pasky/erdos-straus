# HECKE — marking the same factor on the two sides of a static repair

## §0

Result: An unramified framed `T_p` segment can fund the **same prescribed factor** m of the payment test on both sides of a near-square repair at a static denominator, with an arbitrary incoming `H≤p^.051` dividing both new integral slots. Fixing m first, even the whole resulting ℓ-range leaves too few potentially payable H's to serve an arbitrary large first landing.

Label: §§1,4 elementary PROVED (including the divisor bound); §§2–3 CONDITIONAL on (R) there and standard spectral decomposition, also relative to PNT, Dirichlet GRH as in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2 (external Lean check reported, unrefereed; transfer not formalized) for the supply of negative m. No adoption of GLN. Uniform for sufficiently large primes, no numerical onset.

Scope: All choices at the prescribed p. This gives **partial** divisibility and a real approximation for a change of **both** old slots, not a CHARGE lift before the repair, not a minimum or a decrease, not a paid exit. The terminal family is restricted. No priority claim.

Review: none.

Triage: NULL (partial payment / gap).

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

If (4) holds, `k′≡3 mod 4`; it is direct at the sizes in §2. Put `X′=(p+k′)/4=C k′−U²`. The changed slots really pay:

    4/p = 1/X′ + 1/(pC) + 1/(pℓ X′/U),      X′=U(ℓk′−U).             (5)

Thus the repaired Type II lift has coefficient 1, root U, credit U (a multiple of H), debt one. No supposition on a competing lift is needed. This is a sufficient `II₁` test, even more restricted by (1)–(2).

**Toy replay (EVIDENCE for nonvacuity of §1, outside the asymptotic sizes and §3's extra digits).** At `p=409,m=7,ℓ=2,U=15,H=1,a=1,b=14` one gets `A=22,B=113,F=119,k=87,C=30,X=124`. The remaining modulus 17 divides `a+b+4ℓ Hm ab=799`; `k′=11,X′=105` pays with denominators `105,12270,5726`. Here (★) itself misses. The identity can be checked by direct substitution.

## 2. A simultaneous real and finite-place hit

**(R)** is the unramified Ramanujan bound for classical cuspidal normalized Hecke eigenvalues over ℚ, **all** Γ₀-levels and characters, all integer weights including nonspherical unitary weights: at `p∤level`, the two Satake roots have modulus one. We use the all-weight bound because this test needs the frame, not merely its projection to the surface. The normalization is in §3.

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

We use the classical congruence spectral decomposition with its unramified Hecke action: constants are the only residual part, the continuous part is induced from unitary characters (two unit Satake roots), and on the cuspidal part one takes simultaneous normalized eigenforms with the indicated characters, including oldforms. Thus (R) gives the claimed operator bound, without a level-dependent constant. For the proposed GLN input see [GLN](../z132/GLN.md) §2, `constantterm/gln` at `2e2c0bfdd88e`, `Challenge.lean` lines 20478–92, 31042–47, 31120–32, 37630–32. Specifically `Rational.forms` sends a classical eigenform in the phase convention to a nonzero family, intertwining the normalized operator `Classical2.hecke (.maass 0)` at p, not the average by `p+1`. The χ-level is `N²` (inflate χ); `Hecke.representation` on the eigenfamily gives unit roots of `X²−b_p X+χ(p)` by `two`. This is the intended route to (R), not a verification of that dictionary, of the external proofs, or of the classical spectral decomposition.

**Support without a point-evaluation assumption.** Set `L₀=diag(√ℓ,1/√ℓ)` and `w=p^−.04`. In the chart `g=[u,v;s,f]∈G` with `u=(1+vs)/f`, consider

    1.3<f<1.7,    2.6w<v−f/2, s−f/2<3.4w,

where both differences are in `(2.6w,3.4w)`. This bounded chart W has volume `≍w²`. The matrix `L₀ M L₀/√p` in a sufficiently small `O(w)` enlargement of W satisfies (6): its lower-right is `F/(ℓ√p)` and its off-diagonals are `2A/√p,2B/√p`, with `U=(F+1)/(4ℓ)`. The real determinant gives the asserted positive size of k.

Let φ be the indicator of `L₀⁻¹ W` on the quotient and ρ a probability indicator of `L₀ B(cw)` there, using a fixed smooth local metric ball at the identity and small absolute c. Both project injectively: nonidentity matrices of Γ differ from identity in some entry by at least N, whereas ratios of any two elements in either support have entries `O(ℓ)=o(N)`. Use Haar measure (not probability measure) on the quotient. Thus `‖φ‖₂≍w`, `‖ρ‖₂≍w^(−3/2)` and

    ∫ρ Tφ = (p+1) vol(W)/V + O(√p w^(−1/2)).                         (7)

The main term is `≫p^(1−3·.131−2·.04)=p^.527`, error `O(p^.52)`. A counted incidence at a source `L₀ h` with `h∈B(cw)` chooses an actual representative M of the left coset with `L₀ M L₀ h/√p∈W`, by the definition of φ. Right multiplication by `h⁻¹` gives the required enlargement uniformly on the fixed compact chart. Each coset contributes at most one to the integral; hence at least the claimed number of matrices. This is a segment of the actual p correspondence, with a genuine gain for the stated exponents from (R): replacing `√p` by `p^(1/2+7/64)` in **this estimate** loses the margin. Wider tests or a different count could well need less.

## 4. Where the last divisor remains

At fixed p and m, even *without* (6), the number of H admitting a repair (4) for any ℓ of (1) is `≤p^(.04+o(1))`. Indeed there are `O(p^.04)` possible ℓ. Each fixes `4pℓ²+1`; it has divisor-many F, each fixing `C=(F+1)/4` with divisor-many H. This is smaller than the `p^(.05−o(1))` possible first b's in HUB. This observation does not forbid choosing m after H, or even a single successful H. Allowing all m here gives only `p^(.06+o(1))`, which does not suffice for the same deletion.

At these sizes `F/m≍p^.54` whereas (6) only gives `a+b+4ℓ Hm ab ≪p^.98/(Hm)` in (4). A paid factor, a small real error and the actual available square divisor do not decide that tied class. The large count in (7) is necessarily a count **before** the repair; there is no averaging from it to a lower bound for ES. In particular this is not a passage from ideal-class generation or a proxy main term. Compare the one-point tube cost in [POINTWISE_SPECTRAL](../../POINTWISE_SPECTRAL.md) §§3–4 and the fixed-p shell and lost class in [POINTWISE_TYPEII_SPECTRAL](../../POINTWISE_TYPEII_SPECTRAL.md) §§4,8: (7) uses the frame and finite-level digits, and does not resolve an exact shell.

|Screen|Check|
|---|---|
|F1 odd squares|The negative m in (1) is impossible at a square. The bare operator and real chart are not a square obstruction.|
|F2 numerator eight|The `4ℓU−1` and the paid divisor in (5) are for four; no extra even multiplier or conclusion for 8/131 or 8/241.|
|F3 composites|Prime p is the unramified index and the sign input; no inference for 105, 4545 or other composites.|
|F4 restricted|The prospective payment lies in `II₁`, which can miss even at primes such as 3361. No exit asserted there or at 409 or 2521. The estimates are uniform near squares, not for bounded p.|
