# TRANSFER — a one-place, nonabelian integrality test

## §0

Result: A peripheral outer action on a free pro-2 group, geometric **only at 2** with specified markings, would imply ES at the given p; at other finite places one need only require **vanishing**, not positive exponents or a prescribed divisor, of selected tame characters.

Label: CONDITIONAL on GLN's `ProPLawWithCuspsAtEveryPrime` as specified below, with the classical étale and pro-2 dictionary of §§2–3. No adoption of the GLN result, no Lean replay.

Scope: Exact criterion, not a construction of the required action at arbitrary p. No improvement on ES, a restricted line, or an exceptional set. One fixed prime throughout; no density or uniformity input.

Review: none.

Additional results: §§5–6 (PROVED relative to the classical inputs cited there) give compactness even with controlled moving auxiliary primes, and a finite metabelian obstruction for a point-pushing construction. No GLN input needed for these results.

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

**Screens.** F1: this is full ES, not a Type I or II recipe at squares; scaled solutions at composites are allowed. F2: the same test for `8/p` (using the global `v_p(8/p)=−1` to calibrate the common unit under the alternative global constraints) must fail at 131 and 241. Thus neither the local condition nor the new GLN clause can by itself supply the global action. F3: no prediction on Type II at 4545. F4: neither a fixed slice nor a denominator restriction is imposed at 409,2521,3361. Near squares change none of the criterion; any supply argument must still distinguish the controls. This uses no averaging, no power main term or fixed-level theta proxy. Unlike [the bounded Kummer tests](../z77/DISPROOF_KUMMER.md) on the original coordinate opens it uses all depths on a punctured line with a fixed finite set of allowed ramified primes. Separate lifts at each depth with unbounded support do **not** directly give the hypothesis of §2; see §5 for a sufficient uniformity condition.

## 5. Compactness with auxiliary ramification: a Frobenius discount

### The normalized finite test

Keep Σ,D fixed, or enlarge Σ once. Put `I={0,1,w,r,s,R,S}`. Identify F with its pro-2 Magnus image `c_i↦1+X_i`, `i∈I`, in noncommuting series over `ℤ₂`; the loop at infinity is determined by the product relation. Use the algebra

    M_n = (ℤ/2^n)⟨X_i : i∈I⟩ / (words of length > n),    n≥2,

and `F_n` the subgroup generated by `1+X_i` in its units. Their kernels are cofinal by Magnus injectivity (already over `𝔽₂`) and compactness. By a normalized lift of an outer action mean actual automorphisms preserving the conjugacy classes of the prescribed powers, with

    c₀ ↦ c₀^χ,    c₁ ↦ h₁ c₁^χ h₁^{-1},    λ_{0∞}(h₁)=0.       (7)

Every such outer automorphism lifts uniquely with (7). Indeed fix the image of `c₀` first, then adjust by conjugation by a unique power of `c₀`, using the centralizers in §3. These normalizations are preserved by composition. The normalized lift is continuous by compactness, since the condition that conjugators with (7) exist is closed. In particular we may use the normalized action `G→Aut(F)` and then reduce to `M_n` by substitution.

At precision n ask for a continuous homomorphism from `G_{ℚ,Σ_n}(2)` into augmentation-preserving automorphisms of `M_n`, with a finite `Σ_n⊇Σ`. Require the same images of the peripheral generators and (7), with existential `h_i∈F_n` for each element and the actual cyclotomic power on `F_n`. No prior lifting of these finite automorphisms is assumed. The conjugators have well-defined off-diagonal coordinates

    A_{ij}=λ_{j∞}(h_i) mod 2^n,      i≠j,  i,j∈I.

Indeed the coefficient of `X_j X_i` in the image of `c_i` is exactly `χ A_{ij}` for `j≠i`. These coordinates are continuous 1-cocycles, as is also seen by composition. Equations (3),(5) for finite differences, with ∞ as second λ-index, therefore make sense mod `2^n`. Impose §1 at this precision: at 2 require the reduction of a normalized geometric action for some allowed configuration and marking, and at infinity the mod-2 signs. Impose (2) mod `2^n` at odd `q∈Σ`.

### Moving-prime lemma

The full §1 action exists if there are such tests for arbitrarily large n, **not necessarily compatible**, under these extra hypotheses:

1. At every extra prime `q∈Σ_n∖Σ`, all finite nonzero marked differences have `v_q K(i−j)=0 mod 2^n`. Only the class-two action is involved. No vanishing of the rest of the inertia action is required.
2. With the empty maximum interpreted as zero,

       max_{q∈Σ_n∖Σ} v₂(q²−1) = o(n).                          (8)

In particular all auxiliaries can be `3,5 mod 8`. This is a sufficient condition for passage to the limit, not a way of obtaining the tests. Conversely the full action supplies all these tests with no extras.

**Proof.** At an extra q the image is pro-2, so the inertia image is generated by a tame τ; write σ for arithmetic Frobenius. Use the same symbols for their substitution automorphisms. Thus `στσ^{-1}=τ^q`; the linear parts are respectively q times identity and identity for σ and τ. For τ, (7) gives `A_{0j}=A_{10}=0`. Evaluating on tame inertia, (3) gives `K(i)=−A_{i0}` for `i≠0,1`, and (5) gives `K(i−j)=−A_{ij}+K(j)` for distinct nonzero finite i,j. (A choice of compatible generators identifies evaluations with valuations, up to a unit.) Hence **all** off-diagonal coordinates vanish. Conjugation by `h_i` with linear term supported on `X_i` adds no quadratic term to `X_i`; thus τ is the identity through degree two mod `2^n`.

Inductively, if τ is the identity through degree d mod `2^m`, let L be the homogeneous correction of degree `d+1` in its images of the variables, in that same precision. In the conjugation `στσ^{-1}` the degree-`d+1` correction is `q^d L`, using the linear parts of σ and its inverse. In `τ^q` it is `qL`. Thus going from degree d to `d+1` loses at most `v₂(q^{d−1}−1)` bits, for `2≤d<n`. In particular τ is the identity through degree `d+1` mod

    2^{n−∑_{j=2}^d v₂(q^{j−1}−1)}                              (9)

when this exponent is positive. Each loss is at most `v₂(q²−1)+v₂(j−1)` by lifting the exponent. By (8) each **fixed** `M_a` therefore has trivial inertia at all extras for n large enough. This weight argument also shows that for an already existing continuous action on F, vanishing of all the indicated valuations outside a finite set automatically gives outer unramifiedness there; no (8) is then needed.

Inflate to `G_ℚ`, then project to `M_a`. By (9) the projection eventually factors through the **fixed** `G_{ℚ,Σ}(2)`. This group is topologically finitely generated by the pro-2 basis theorem and finiteness of squareclasses unramified outside Σ. There are finitely many homomorphisms to each fixed finite automorphism group. Diagonal extraction gives a compatible continuous limit. It acts on F by the cofinality above: each substitution preserves `F_a` by the generator conditions and invertibility. The power and normalized conjugacy conditions lift by compactness of the possible conjugators. Valuation disjunctions persist, since they are finite unions of closed tests, or simply because two nonzero valuations are both nonzero at some common finite precision.

For clarity, the local requirement also survives this extraction. The allowed `r,s` lie in a compact subset of `ℚ₂²` by D and the closed separation and valuation tests. At each fixed a the possible marked normalized actions on `M_a` form a locally constant **set** as a function of `r,s`. In detail, use the family of punctured lines over the ordered configuration space in characteristic zero. The outer action comes from its fundamental group by the fibre sequence: over ℂ use the locally trivial ordered-configuration fibration with aspherical base (successively forget points); alternatively take the additional moving point near ∞ as a tangential section. To see exactness after profinite completion in this case, the discrete sequence splits by adding a point outside the disk containing the finite marks, with radius a continuous choice greater than their absolute values. A characteristic finite quotient of the fibre thus survives in a finite semidirect-product quotient using the finite automorphism image of the base. Characteristic quotients are cofinal; use Riemann existence and the arithmetic exact sequences. Transport identifies the labelled inertia subgroups. The resulting normalized action at precision a is a finite monodromy representation, and specialization at a local point is locally constant up to the allowed changes of geometric marking: pull back the finite étale torsor for its finite image and use Hensel's lemma (over a splitting extension choose disjoint neighbourhoods of the finitely many points, with Galois permuting them as before). Changes of paths in a geometric fibre preserve the inertia labels; equivalently paths between the specializations can be chosen over the algebraic closure, and the conjugacy here is by the geometric monodromy image, using the torsor of such paths at the finite level. Indeed in the finite Galois cover corresponding to the kernel one can keep the same geometric connected component when continuing a chosen point, since components are open and closed over a finite extension. Allowing all labelled identifications with F then gives the same set. For fixed local marks the space of identifications is compact, a closed subset of a torsor under `Aut(F)`, since the peripheral conjugacy requirements are closed. After passing to a limit of the configurations, every precision is therefore available there, and the nested closed conditions on identifications have a common point. This proves §1 at full depth. ∎

**Scope.** The argument does not allow free movement of the first characters. Even outside Σ at a single extra prime with `q≡1 mod 2^n`, (9) alone does not force any precision in degree three. Compactness of set maps on `G_ℚ` without continuity would not suffice.

## 6. A finite obstruction on a point-pushing input

Consider a local section of the geometrically pro-2 arithmetic fundamental group of `Y=ℙ¹−{0,1,∞}` at an odd prime q. In this section of the note a *section* means a continuous right inverse over `G_{ℚ_q}`. Let `A,B` be the classes obtained by evaluating the two Kummer towers of `t,1−t` on it. We require no local point. **The following assertion already holds in the geometrically metabelian quotient** (kill the second derived subgroup of the geometric group):

    v_q(A)≠0,   v_q(B)=0    ⇒    B=0  in H¹(ℚ_q,ℤ₂(1)).      (10)

In particular the unit class must vanish, even when its order divides `v_q(A)` so a cup-product test could miss it.

**Proof.** Use prime-to-q good reduction of the three marked points and an integral base point away from them (e.g. −1). Inertia acts trivially on the geometric pro-2 group P via this splitting. Equivalently one can work with the arithmetic group of the special fibre over `𝔽_q` after killing the base-point inertia. The section sends wild inertia trivially in this quotient. The image τ of a tame 2-generator in P satisfies `στσ^{-1}=τ^q` for the image σ of a lift of arithmetic Frobenius. The same applies in the indicated metabelian quotient. Normalize the tame generator using compatible 2-power roots of a uniformizer, so the two abelian coordinates of τ are `v_q(A),v_q(B)` (the base-point Kummer classes have valuation zero).

For `N=2^n`, use the cover `Y_N: y^N=1−t`. Its geometric group `H≤P` is the kernel of the second coordinate mod N. By the second hypothesis `τ∈H`. The group `H^ab` is visible in the metabelian quotient since `P″⊂H′`. The compactification of this cover has **genus zero**: the punctures are `0,∞` and the N roots of unity in the y-coordinate. Take as abelian basis the loops at 0 and the N roots. The coefficients of τ at the N roots sum to `v_q(A)` since those are the simple zeros of t and `y=0` is neither zero nor pole of t. The action of σ on these loops is multiplication by q together with the permutation

    i ↦ qi+b  (mod N),     i labels y=ζ_N^i,

where b is the section's Frobenius translation on the Kummer fibre of `1−t`, i.e. B evaluated at Frobenius mod N up to changing origin (and harmless orientation convention). Indeed a lift acts on the coordinate y by the base Galois action and a deck transformation, exactly its action on the torsor defining that Kummer class. Taking `y=1` above `t=0` as origin gives the same torsor identification by transporting a root from the base point. The cover has good reduction at q, so base inertia acts trivially here too.

If `B≠0` then, since `v_q(B)=0`, B is an unramified class, represented by b nonzero mod `q−1` in `ℤ₂/(q−1)`. Let `s=v₂(b)<v₂(q−1)`. Every orbit length j must satisfy

    n ≤ v₂( ((q−1)i+b) · (1+q+…+q^{j−1}) )
      = s + v₂(1+q+…+q^{j−1}).

The 2-parts of all orbit lengths therefore tend uniformly to infinity by lifting the exponent. But `στσ^{-1}=τ^q` forces the coefficients to be constant on each orbit, so their sum is divisible by arbitrarily high powers of 2. Contradiction. ∎

**Finite version.** If `q≡3 mod 8` and the unramified unit B is nonsquare, b is odd; for `N=128` all orbit lengths are divisible by 64 (for even j the displayed geometric sum has valuation `1+v₂(j)`). The same proof in `P/(H′H^{64})` forces `v_q(A)=0 mod 64` if `v_q(B)=0 mod 128`. Here the two valuation tests on a quotient refer to the first coordinate mod 64 and second mod 128, which factor through that quotient. This finite 2-group is preserved by the Galois action: the second-coordinate kernel is stable and its Frattini-type quotient is characteristic in it.

**Application to [TWODIC](TWODIC.md) §§1–3, pin `3417508f6`.** Keep that seed and vary only the indicated `K(S−w)`. For any other fixed finite puncture z with `z−w` a Q-unit and `S−z` a Q-unit, forget down to

    t=(moving point−w)/(z−w),    1−t=(moving point−z)/(w−z).

The displacement fixes the second character; the new first coordinate has valuation `E=32` at Q. Thus (10) demands that `(S−z)/(w−z)` be a square mod Q for the *old* S. In particular for `z=0,1,r,R` the test values are respectively

    (p+k)/k,   k/(k−p),   y+1,   1/(1−y)        mod Q,         (11)

since `S≡1+w`, `r≡w−1/y`. These are necessary tests when Q avoids the numerators and denominators, not sufficient conditions on a section. Fix k=4 or 8, p>k, and choose the seed g larger than `p+k`. One may arrange **failure** of the finite test for arbitrarily large Q. Keep `kQ^{32}≡−p mod g`, `Q≡3 mod 8`. For k=4 take `( (p−4)/Q )=+1` in Legendre notation; then `4/(4−p)` is a nonsquare. For k=8 take `( (p+8)/Q )=+1`; then `(p+8)/8` is a nonsquare. Each extra prescription is attainable by QR and CRT (positive odd integer prime to g; impose at its odd prime factors the matching signs), then Dirichlet. This excludes a lift of **that displacement** even to the displayed finite metabelian quotient of the moving-point group. It is not a no-go for arbitrary peripheral outer actions, another seed or moving several characters. No ES conclusion follows.
