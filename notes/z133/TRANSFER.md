# TRANSFER — a one-place, nonabelian integrality test

## §0

Result: A peripheral outer action on a free pro-2 group, geometric **only at 2** with specified markings, would imply ES at the given p; at other finite places one need only require **vanishing**, not positive exponents or a prescribed divisor, of selected tame characters.

Label: CONDITIONAL on GLN's `ProPLawWithCuspsAtEveryPrime` as specified below, with the classical étale and pro-2 dictionary of §§2–3. No adoption of the GLN result, no Lean replay.

Scope: Exact criterion, not a construction of the required action at arbitrary p. No improvement on ES, a restricted line, or an exceptional set. One fixed prime throughout; no density or uniformity input.

Review: none.

Triage: NULL for STATUS; interface for LIFT and TWODIC.

STATUS delta: none.

## 1. Input at one p

Fix a prime `p>4`, `w=4/p`. Write `Σ` for all rational primes through `4p⁸` (a generous sufficient support), `D=⌈log₂(4p⁸)⌉` with log to base 2. In the sufficient direction one can use **any single finite Σ containing 2,p** and any D. Write `G=Gal(ℚ_Σ(2)/ℚ)` for the maximal pro-2 group unramified outside Σ and infinity, `χ` for the dyadic cyclotomic character. Use the pro-2 group

    F = ⟨ c_i (i=0,1,∞,w,r,s,R,S) : ∏ c_i=1 ⟩,

free of rank seven, in the indicated order, the labels not yet numbers. Seek the following data:

* A continuous `ρ:G→Out(F)` sending each `c_i` to a conjugate of `c_i^χ` (meaning this holds for any representative automorphism, with the appropriate χ for that element).
* At 2, the restriction is the marked outer action on the geometric pro-2 fundamental group of the punctured line with eight distinct marks

      0,1,∞,w,r,s,R=1+r,S=1+s,        r,s∈ℚ₂.

  Identify each marked inertia **subgroup** up to geometric conjugacy, not necessarily its generator. For `t=r,s−r,w−s` require `v₂(t)≤0`. For the compact version require `|v₂(d)|≤D` for every nonzero difference d between finite marks. No bound D needed for sufficiency at full depth.
* Write `K(d)` for the character class of a marked difference, read directly from ρ as in §3. For each of the following three pairs `(t,u)`

      (r,1−r),  (s−r,R−s),  (w−s,S−w),                         (1)

  require the sign of `K(t)` at infinity to be positive and, independently for each odd `q∈Σ`,

      v_q K(t)=0     OR     v_q (K(u)−K(t))=0.                  (2)

  Here `K(w−s)` etc. are formal labels until reconstructed. These are exact zeros in `ℤ₂`, not just equalities mod 2. Neither which disjunct holds nor the nonzero valuations need be supplied in advance.

**Conditional criterion.** These conditions imply `4/p=1/x+1/y+1/z` for positive integers. Conversely an ES solution supplies them with the indicated Σ,D, independently of GLN. No old shift, lift or minimum is used. This bypass would avoid choosing a tied divisor **only if** the action can be supplied without knowing a payment.

## 2. The exact GLN clause and its classical meaning

Use [Challenge.lean at constantterm/gln `2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474`](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37713), SHA-256 `7192667d9446d5714487fb3907e57df3184e74b949f0810ab0477fc7f0b54e1d`; see [GLN](../z132/GLN.md) §1 for provenance. This is the specification with intentional placeholders. In `Results.section_conjecture_theorem` take the **`ProPLawWithCuspsAtEveryPrime`** conjunct (37713), not the ordinary profinite section conjecture or a statement about `GL_n` L-functions. Lines 37205–07 assert, for every prime ℓ, number field K and extension X with the pro-ℓ hyperbolic presentation and cusp condition, `IsGeometricWithCusps ℓ X → IsPuncturedCurve ℓ X`. **No** `IsLocalLanglandsData`, eigenform, automorphy, conductor or uniform bound is required here. There is a significant geometric hypothesis. In 36438–48 it is outer unramifiedness at almost all places and a realization as a marked-by-inertia geometric pro-ℓ extension over each completion above ℓ. It is not just a condition on the action on homology.

Here `K=ℚ, ℓ=2` (not p). Inflate ρ to the absolute group `G_ℚ`, and form

    E = Aut(F) ×_{Out(F)} G_ℚ   → G_ℚ.

This is a profinite extension with kernel `Inn(F)=F` (finite-rank profinite automorphism group, trivial centre of a nonabelian free pro-2 group). Give it the set of all F-conjugates of the eight closed cyclic subgroups. These data satisfy `Extension`, 29580–606, and `IsProHyperbolic`, 36412–28, by the pro-2 universal property, `2<8` and the stipulated action. Inertia off Σ acts by inner automorphisms, as required by `IsUnramifiedAt`, 36100–03. At 2 use the local configuration of §1: the geometric pro-2 quotient of the arithmetic fundamental group gives the required map to E by conjugation on F and restriction to `G_ℚ` along an embedding of algebraic closures. The projection from `G_{ℚ₂}` need not be injective. For a centreless kernel the extension is exactly the pullback of `Aut→Out`: conjugation and projection are injective together, and any discrepancy at a fixed base element is inner. This also explains why no splitting of E is required.

Here and below the classical dictionary uses the étale homotopy exact sequence, geometric base change in characteristic zero and Riemann existence for punctured curves, and the description of inertia by local parameters. To spell out the bridge to `IsGroupOfCurve` (36430–37): `Above` tests the quotient on constant covers (29450ff); D is its geometric kernel. The last kernel condition on D is precisely passage to the maximal pro-2 quotient. The set `cuspidalInertia` (29681–700) gives the peripheral subgroups: at closed points of the open curve the valuation over the trivial base valuation is trivial, hence not a cusp. At the generic point the valuative criterion on the smooth compactification gives centres at exactly the omitted points for valuations admitting no centre in the open. Nontrivial such valuations restrict to the corresponding local DVR on the function field and extend to its algebraic closure. The displayed condition `v(σa−a)<1` for every integral a is the inertia condition (the transformed valuation ring contains the original, hence agrees by incomparability over an algebraic extension). Its image on covers is local inertia; over the geometric field these are the usual loops, with all conjugates from choices of path. Conversely the prolongations at every omitted point occur. The `f` in the conclusion induces an isomorphism of the geometrically pro-2 extensions over `G_ℚ` by the exact sequence and its kernel and image conditions.

Therefore GLN gives a smooth geometrically connected curve over ℚ with the same extension and peripheral subgroups. Its compactification has exactly eight removed geometric points and genus zero: for a punctured genus-g curve with n punctures the geometric pro-2 group has abelian rank `2g+n−1`, and the n inertia generators have just the sum relation in homology. In particular n cannot be 0,1 or 2 here, and for `n≥3` their conjugacy classes of subgroups are distinct. All eight are individually rational since the action fixes each class. Normalize the resulting projective line by the three labels `0,1,∞`. This argument needs no marked uniqueness claim from GLN.

## 3. Reading the characters (before geometricity)

Use additive notation for `H¹(G_ℚ,ℤ₂(1))=lim_m ℚ×/(ℚ×)^{2^m}` by Kummer theory, with `κ(a)` the class of a. Use the analogous local convention. Signs are restrictions to the real place at m=1, and `v_q` means the projective limit of valuations mod `2^m` after restriction; for odd q this is read on tame inertia, using that roots of unity of 2-power order are unramified there.

For `g∈G` choose `φ_g` representing `ρ(g)` and write `φ_g(c_i)=h_i c_i^{χ(g)} h_i^{-1}`. For four distinct labels put

    λ_ab:F→ℤ₂,   c_a↦1, c_b↦−1, others↦0,
    J_{ab;ij}(g) = λ_ab(h_j)−λ_ab(h_i).                       (3)

Centralizers of individual basis generators in F are their closed procyclic subgroups (also each peripheral generator belongs to some basis). Equivalently, in the pro-2 Magnus embedding over `𝔽₂`, commuting with a generator means commuting with its variable, hence having only powers of that variable, and retraction onto that generator fixes the element. Thus no ambiguity survives λ. Inner changes translate both terms equally. The expression is continuous by compactness of the closed space of choices over g and constancy on fibres. Composition gives the 1-cocycle identity with action χ on the target. Replacing the loops by conjugates changes this cocycle by a coboundary: for `c_i′=d_i c_i d_i^{-1}` use `h_i′=φ_g(d_i) h_i d_i^{-1}`. If peripheral generators are matched only up to powers by units, these units must **all agree** by the single sum relation in homology; changing all generators by a common unit rescales λ by its inverse. Hence all resulting classes are well defined up to a single common unit for any change of marked model.

For geometric marked points the class of (3) is, with compatible positive generators,

    κ( f_ab(i) / f_ab(j) ),     div(f_ab)=[a]−[b].             (4)

Indeed use the cyclic covers `Z^{2^m}=f_ab(T)`; take a rational interior base point B and paths `P_i` from B to tangential base points at the marks. Writing the loops by transport to B and `s_B,s_i` for the base and tangential Galois actions, conjugators are `s_B(g)P_i^{-1}s_i(g)^{-1}P_i`. On this cover at `i≠a,b`, the tangential fibre is the ordinary fibre of roots of `f_ab(i)`. Choose the roots at i by transport of the root at B. The conjugator translates by the base Kummer cocycle minus the i-cocycle; subtraction in (3) cancels the base. This works at every m, using compatible roots. It proves (4), also over `ℚ₂`; reversing conventions globally just changes the common unit.

Set `K(1)=0`, `K(i)=J_{0∞;i1}` for other finite nonzero marks. For finite distinct nonzero i,a use

    K(i−a)=J_{a∞;i0}+κ(−1)+K(a).                             (5)

Here J denotes its class. Formulas (4)–(5) give the classes of all indicated differences up to the **same** unit (odd units fix `κ(−1)`). At odd q outside Σ these classes have zero valuation by construction. In particular the tests make sense before a rational point or a divisor is known.

## 4. Payment and calibration

Let primes on the marks denote the reconstructed rational numbers. The local and global calculations at 2 give `κ₂(d′)=e κ₂(d)` for all the differences above with one `e∈ℤ₂×`. Since `v₂(w)=2`, the equality `v₂(w′)=2e∈ℤ` forces `e∈ℤ` (the integer on the left is even). The map `ℚ₂×→lim ℚ₂×/(ℚ₂×)^{2^m}` is injective by `ℚ₂×=2^ℤ×{±1}×(1+4ℤ₂)`. Thus `w′=w^e` and `1−w′=(1−w)^e`. As rational numbers these sum to one; strict decrease in e for `0<w<1` gives `e=1`. All the local marks are now exactly the reconstructed rationals; in particular `R′=1+r′`, `S′=1+s′` and `w′=4/p`. This calibration does not follow from the abstract unmarked isomorphism class of a curve alone.

At every odd q and for each pair (1) we therefore have `u′=1−t′`, and (2) reads

    v_q(t′)=0   or   v_q((1−t′)/t′)=0   ⇔   v_q(t′)≤0.        (6)

Indeed negative valuation makes `1−t′` have the same valuation; positive valuation makes it a unit. Outside Σ the first disjunct holds. At 2 use the local hypothesis. Signs are positive since the common unit is odd. Hence

    x=1/r′,   y=1/(s′−r′),   z=1/(w′−s′)

are positive integers with reciprocal sum `4/p`. Alternatively, if using arbitrary geometric local marks, impose `K(w)=κ(4/p)`, `K(1−w)=κ(1−4/p)`, `K(R−r)=K(S−s)=0` globally and (2) also at 2. The same calibration and injectivity give the conclusion.

Conversely sort an ES triple `x≤y≤z`. Then `x≤3p/4`, `y≤2px/(4x−p)≤3p²/2`, `z≤pxy≤9p⁴/8`. Mark `r=1/x, s=r+1/y` and the indicated translates. They are distinct since `0<r<s<w<1`. All finite differences have numerators and denominators bounded by `4p⁸` (common denominator `pxyz`, absolute value <2). Thus D suffices, and outside Σ the marked line has good reduction with disjoint sections. Prime-to-residue-characteristic specialization for a smooth proper curve with disjoint punctures gives unramified outer pro-2 action there. Its image is pro-2: trivial on `F/Φ(F)` by split marking and χ mod 2, and the kernel on Frattini quotients is pro-2 by the finite 2-group basis theorem on characteristic quotients. The resulting ρ satisfies all tests by (3)–(6).

**Screens.** F1: this is full ES, not a Type I or II recipe at squares; scaled solutions at composites are allowed. F2: the same test for `8/p` (using the global `v_p(8/p)=−1` to calibrate the common unit under the alternative global constraints) must fail at 131 and 241. Thus neither the local condition nor the new GLN clause can by itself supply the global action. F3: no prediction on Type II at 4545. F4: neither a fixed slice nor a denominator restriction is imposed at 409,2521,3361. Near squares change none of the criterion; any supply argument must still distinguish the controls. This uses no averaging, no power main term or fixed-level theta proxy. Unlike [the bounded Kummer tests](../z77/DISPROOF_KUMMER.md) on the original coordinate opens it uses all depths on a punctured line with a fixed finite set of allowed ramified primes. A separate lift at each depth with unbounded support does **not** give the hypothesis of §2.
