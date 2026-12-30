# TRANSFER — a one-place, nonabelian integrality test

## §0

Result: CONDITIONAL on GLN `ProPLawWithCuspsAtEveryPrime` for type (0,4), geometrically pro-2 sections of the thrice-punctured line over ℚ with finite support of both Kummer classes and geometric at a **point** at 2 are sections of rational points up to geometric conjugacy (§9); independently, a single changed edge at a colliding cusp is obstructed at finite depth (§§10–11).

Label: Sufficiency in §§1–4 (type (0,8)) and §9 (type (0,4), also using §7.4) CONDITIONAL on that unrefereed external formal claim and the pencil-and-paper dictionary in §§2–3. No adoption or Lean replay. The converses, §9 ramification lemma and §§5–6 are PROVED relative to the classical inputs below.

Scope: Exact reformulations, not solutions of the existence problem. At fixed p, §9 needs three separate rank-two sections coupled by the sum at 2; its point-pushing fibre has rank three. §§1–4 use one rank-seven action. Once `u=1−t` is recovered, the two tame vanishings in (2) are a **disjunctive encoding**, not a relaxation, of integrality (6). Finite-depth success, even with exact valuation zeros in ℤ₂, is not a full lift. No ES, restricted-line or exceptional-set improvement.

Inputs: Kummer theory and tangential base points, Riemann existence and the arithmetic étale exact sequence, prime-to-residue-characteristic specialization for good marked reduction (SGA 1, XIII), configuration-space fibration and Hensel/Krasner local constancy, pro-2 Magnus injectivity, Frattini, Schreier and free Lie facts, finite generation for fixed ramification, lifting the exponent, QR, CRT and Dirichlet. No priority claim; literature check owed (including Wickelgren on lower-central obstructions and Hoshi on pro-p sections).

* §7 low-depth supply: PROVED rel. [TWODIC](TWODIC.md) §§1–5 at `be5d0ade6` **replacing** its §5.1(ii) by §7.1 here, modifying §5.2 as in §7.3, and using §5.3 (Schur, Chebotarev and local/global duality included). §8.1 alone is CONDITIONAL on the uniform tangent, annihilator and lifting arguments in TWODIC §§6–9 at `3fbfd4026`. See integrated TWODIC `c88f26611` for its reviews and [LIFT](LIFT.md) `39c60b349` for the parallel low-depth argument; links here refer to the wave integration tree.
* §§7.4–7.5 and §8: PROVED rel. classical inputs given the specified first classes and local geometry. With deliberately chosen sensors (12), no rank-six moving-point section through class 8,912,967 keeps the six moving classes and dyadic conjugacy. §8 extends that obstruction to **any** rank-seven peripheral outer action through class 8,912,968 keeping **all** the first characters and marked local geometry, not merely the zero tests.
* §§10–11: PROVED rel. §§7.4,8 (projection and extraction), étale comparison, Tate uniformization and Hasse; no GLN or interpolation. Once projection rigidity fixes the seed, the obstruction is local at q. Under (16) this supersedes the special-sensor restriction for the TWODIC single edge, not its Q-independent example depth. For displacement valuation `2^N` at Q, §11 supersedes the enormous (17) and then (20) by (22)–(24): class `O((1+N) log Q)`, even `O(N+log Q)` for `Q≡3 mod 4`; one more class for outer actions. No uniformity as Q,N change, no obstruction here to changing multiple edges.

Review: internal cross-lab Opus, all ACCEPT-WITH-FIXES. Author pins first; letters link to reports at the indicated review pins. No audit of post-review edits or of the GLN proof. Later sections are not covered by earlier reports.

* `7a4c4710b` §§1–4: [A](../../data/z133/xreview/REVIEW_TRANSFER_OPUS.md) `04a08fc44`, [B](../../data/z133/xreview/REVIEW_TRANSFER_OPUSB.md) `c4b63a0db`, including GLN definitions, calibration, converse and controls; B checked (4) and continuity only in outline.
* `4acf2e0af` §§5–6: [C](../../data/z133/xreview/REVIEW_TRANSFER_OPUSC.md) `486399519`, [D](../../data/z133/xreview/REVIEW_TRANSFER_OPUSD.md) `7f84f1ae7`, compactness and metabelian test, orbit/seed replays; local constancy in outline only.
* `8d8acef0d` §7: [E](../../data/z133/xreview/REVIEW_TRANSFER_OPUSE.md) `db122a638`, [F](../../data/z133/xreview/REVIEW_TRANSFER_OPUSF.md) `f33af8f5b`, arithmetic, sensor change, interpolation, rigidity and finite-depth count; E tested an instance, F the reused duality steps. Not a full audit of TWODIC.
* `32a1ba83c` §§8–9: [G](../../data/z133/xreview/REVIEW_TRANSFER_OPUSG.md) `6b91d7f87`, [H](../../data/z133/xreview/REVIEW_TRANSFER_OPUSH.md) `909e454fa`, outer reduction and GLN section deduction. G checked §8.1's adaptation taking TWODIC as input; H checked the section extraction in outline. Neither audited TWODIC §§6–9.
* `02c771f4e` §10: [I](../../data/z133/xreview/REVIEW_TRANSFER_OPUSI.md) `08ec381ab`, [J](../../data/z133/xreview/REVIEW_TRANSFER_OPUSJ.md) `00bd12f4a`, path cover, (17)–(19), trace contradiction and application, including §7.4 and, for J, §8 extraction. No §11 coverage.
* `57d24bb8e` (including `ffdae6d44`) §11 and §§11.1–11.3: [K](../../data/z133/xreview/REVIEW_TRANSFER_OPUSK.md) `002926bad`, [L](../../data/z133/xreview/REVIEW_TRANSFER_OPUSL.md) `46d9eca79`, class check, transport moments, (20)–(24) and arithmetic replays; §10 used as input, no end-to-end section simulation.

Triage: NULL/interface for §§1–5,9; METHOD-CX for §§6–7; BARRIER-SCOPED for §§8,10–11 (merge with TWODIC).

STATUS delta: none.

## 1. Input at one p

Fix a prime `p>4`, `w=4/p`. Write `Σ` for all rational primes through `4p⁸` (a generous sufficient support), `D=⌈log₂(4p⁸)⌉` with log to base 2. In the sufficient direction one can use **any single finite Σ containing 2,p** and any D. Write `G=Gal(ℚ_Σ(2)/ℚ)` for the maximal pro-2 group unramified outside Σ and infinity, `χ` for the dyadic cyclotomic character. Use the pro-2 group

    F = ⟨ c_i (i=0,1,∞,w,r,s,R,S) : ∏ c_i=1 ⟩,

free of rank seven, in the indicated order, the labels not yet numbers. Seek the following data:

* A continuous `ρ:G→Out(F)` sending each `c_i` to a conjugate of `c_i^χ` (meaning this holds for any representative automorphism, with the appropriate χ for that element).
* At 2, the restriction is the marked outer action on the geometric pro-2 fundamental group of the punctured line with eight distinct marks

      0,1,∞,w,r,s,R=1+r,S=1+s,        r,s∈ℚ₂.

  Identify each marked inertia **subgroup** up to geometric conjugacy, not necessarily its generator. For `t=r,s−r,w−s` require `v₂(t)≤0`. For the compact version in §5 require `|v₂(d)|≤D` for every nonzero difference d between finite marks. This bounds the marks and keeps them separated in `ℚ₂`, giving a compact parameter set. No D is needed for sufficiency at full depth.
* Write `K(d)` for the character class of a marked difference, read directly from ρ as in §3. For each of the following three pairs `(t,u)`

      (r,1−r),  (s−r,R−s),  (w−s,S−w),                         (1)

  require the sign of `K(t)` at infinity to be positive and, independently for each odd `q∈Σ`,

      v_q K(t)=0     OR     v_q (K(u)−K(t))=0.                  (2)

  Here `K(w−s)` etc. are formal labels until reconstructed. These are exact zeros in `ℤ₂`, not just equalities mod 2. Neither which disjunct holds nor the nonzero valuations need be supplied in advance.

**Conditional criterion.** These conditions imply `4/p=1/x+1/y+1/z` for positive integers. Conversely an ES solution supplies them with the indicated Σ,D, independently of GLN. No old shift, lift or minimum is used. This bypass would avoid choosing a tied divisor **only if** the action can be supplied without knowing a payment.

## 2. The exact GLN clause and its classical meaning

Use [Challenge.lean at constantterm/gln `2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474`](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37713), SHA-256 `7192667d9446d5714487fb3907e57df3184e74b949f0810ab0477fc7f0b54e1d`; see [GLN](../z132/GLN.md) §1 for provenance. This is the specification with intentional placeholders. In `Results.section_conjecture_theorem` take the **`ProPLawWithCuspsAtEveryPrime`** conjunct (37713), not the ordinary profinite section conjecture or a statement about `GL_n` L-functions. Lines 37205–07 assert, for every prime ℓ, number field K and extension X with the pro-ℓ hyperbolic presentation and cusp condition, `IsGeometricWithCusps ℓ X → IsPuncturedCurve ℓ X`. **No** `IsLocalLanglandsData`, eigenform, automorphy, conductor or uniform bound is required here. There is a significant geometric hypothesis. In 36438–48 it is outer unramifiedness at almost all places and a realization as a marked-by-inertia geometric pro-ℓ extension over each completion above ℓ. It is not just a condition on the action on homology.

Here `K=ℚ` and Lean's parameter `p` is `ℓ=2`, not the ES prime. `Place K` means finite place; the real test is ours, not GLN's. Inflate ρ to the absolute group `G_ℚ`, and form

    E = Aut(F) ×_{Out(F)} G_ℚ   → G_ℚ.

This is a profinite extension with kernel `Inn(F)=F` (finite-rank profinite automorphism group, trivial centre of a nonabelian free pro-2 group). Give it the set of all F-conjugates of the eight closed cyclic subgroups. These data satisfy `Extension`, 29580–606, and `IsProHyperbolic`, 36412–28, by the pro-2 universal property, `2<8` and the stipulated action. Inertia off Σ acts by inner automorphisms, as required by `IsUnramifiedAt`, 36100–03. At 2 use the local configuration of §1: the geometric pro-2 quotient of the arithmetic fundamental group gives the required map to E by conjugation on F and restriction to `G_ℚ` along an embedding of algebraic closures. It is the map from the full local arithmetic fundamental group to E that kills the geometric pro-2 kernel; the restriction identifying `G_{ℚ₂}` with a decomposition subgroup of `G_ℚ` is injective. For a centreless kernel the extension is exactly the pullback of `Aut→Out`: conjugation and projection are injective together, and any discrepancy at a fixed base element is inner. This also explains why no splitting of E is required.

Here and below the classical dictionary uses the étale homotopy exact sequence, geometric base change in characteristic zero and Riemann existence for punctured curves, and the description of inertia by local parameters. To spell out the bridge to `IsGroupOfCurve` (36430–37): `Above` tests the quotient on constant covers (29450ff); D is its geometric kernel. The last kernel condition on D is precisely passage to the maximal pro-2 quotient. The set `cuspidalInertia` (29681–700) gives the peripheral subgroups: at closed points of the open curve the valuation over the trivial base valuation is trivial, hence not a cusp. At the generic point the valuative criterion on the smooth compactification gives centres at exactly the omitted points for valuations admitting no centre in the open. Nontrivial such valuations restrict to the corresponding local DVR on the function field and extend to its algebraic closure. The displayed condition `v(σa−a)<1` for every integral a is the inertia condition (the transformed valuation ring contains the original, hence agrees by incomparability over an algebraic extension). Its image on covers is local inertia; over the geometric field these are the usual loops, with all conjugates from choices of path. Conversely the prolongations at every omitted point occur. For `f` in the global conclusion, the image contains Δ and projects onto `G_ℚ`, hence is all of E. Its kernel lies in D and equals the kernel of the geometric pro-2 quotient, so f induces an isomorphism of the geometrically pro-2 extensions.

Therefore GLN gives a smooth geometrically connected curve over ℚ with the same extension and peripheral subgroups. The eight specified peripheral subgroups are nontrivial and pairwise nonconjugate: in homology their lines are the seven coordinate lines and the line of their sum. Each must be the image of some cusp inertia. Thus the number n of removed geometric points is at least eight, and the geometric abelian rank `2g+n−1=7` gives genus zero and exactly eight cusps. All eight are individually rational since the action fixes each class. Normalize the resulting projective line by the three labels `0,1,∞`. This argument needs no marked uniqueness claim from GLN.

## 3. Reading the characters (before geometricity)

Use additive notation for `H¹(G_ℚ,ℤ₂(1))=lim_m ℚ×/(ℚ×)^{2^m}` by Kummer theory, with `κ(a)` the class of a. Use the analogous local convention. Signs are restrictions to the real place at m=1, and `v_q` means the projective limit of valuations mod `2^m` after restriction; for odd q this is read on tame inertia, using that roots of unity of 2-power order are unramified there.

For `g∈G` choose `φ_g` representing `ρ(g)` and write `φ_g(c_i)=h_i c_i^{χ(g)} h_i^{-1}`. For four distinct labels put

    λ_ab:F→ℤ₂,   c_a↦1, c_b↦−1, others↦0,
    J_{ab;ij}(g) = λ_ab(h_j)−λ_ab(h_i).                       (3)

Centralizers of individual basis generators in F are their closed procyclic subgroups (also each peripheral generator belongs to some basis). Equivalently, in the pro-2 Magnus embedding over `𝔽₂`, commuting with a generator means commuting with its variable, hence having only powers of that variable, and retraction onto that generator fixes the element. Thus no ambiguity survives λ. Inner changes translate both terms equally. The expression is continuous by compactness of the closed space of choices over g and constancy on fibres. Composition gives the 1-cocycle identity with action χ on the target. Replacing the loops by conjugates changes this cocycle by a coboundary: for `c_i′=d_i c_i d_i^{-1}` use `h_i′=φ_g(d_i) h_i d_i^{-1}`. If peripheral generators are matched only up to powers by units, these units must **all agree** by the single sum relation in homology; changing all generators by a common unit rescales λ by its inverse. Hence all resulting classes are well defined up to a single common unit for any change of marked model.

For geometric marked points the class of (3) is, with compatible positive generators,

    κ( f_ab(i) / f_ab(j) ),     div(f_ab)=[a]−[b].             (4)

Here is the classical computation in outline, using the tangential fibre functors of Deligne, *Le groupe fondamental de la droite projective moins trois points* (standard input, not independently formalized). Use the cyclic covers `Z^{2^m}=f_ab(T)`; take a rational interior base point B and paths `P_i` from B to tangential base points at the marks. Writing the loops by transport to B and `s_B,s_i` for the base and tangential Galois actions, conjugators are `s_B(g)P_i^{-1}s_i(g)^{-1}P_i`. On this cover at `i≠a,b`, the tangential fibre is the ordinary fibre of roots of `f_ab(i)`. Choose the roots at i by transport of the root at B. The conjugator translates by the base Kummer cocycle minus the i-cocycle; subtraction in (3) cancels the base. This works at every m, using compatible roots. It proves (4), also over `ℚ₂`; reversing conventions globally just changes the common unit.

Set `K(1)=0`, `K(i)=J_{0∞;i1}` for other finite nonzero marks. For finite distinct nonzero i,a use

    K(i−a)=J_{a∞;i0}+κ(−1)+K(a).                             (5)

Here J denotes its class. Formulas (4)–(5) give the classes of all indicated differences up to the **same** unit (odd units fix `κ(−1)`). At odd q outside Σ these classes have zero valuation by construction. In particular the tests make sense before a rational point or a divisor is known.

## 4. Payment and calibration

Let primes on the marks denote the reconstructed rational numbers. The local and global calculations at 2 give `κ₂(d′)=e κ₂(d)` for all the differences above with one `e∈ℤ₂×`. Since `v₂(w)=2`, the equality `v₂(w′)=2e∈ℤ` forces `e∈ℤ` (since `e∈ℤ₂`, the ordinary integer `2e` lies in `2ℤ₂∩ℤ=2ℤ`). The map `ℚ₂×→lim ℚ₂×/(ℚ₂×)^{2^m}` is injective by `ℚ₂×=2^ℤ×{±1}×(1+4ℤ₂)`. Thus `w′=w^e` and `1−w′=(1−w)^e`. As rational numbers these sum to one; strict decrease in e for `0<w<1` gives `e=1`. All the local marks are now exactly the reconstructed rationals; in particular `R′=1+r′`, `S′=1+s′` and `w′=4/p`. This calibration does not follow from the abstract unmarked isomorphism class of a curve alone.

At every odd q and for each pair (1) we therefore have `u′=1−t′`, and (2) reads

    v_q(t′)=0   or   v_q((1−t′)/t′)=0   ⇔   v_q(t′)≤0.        (6)

Indeed negative valuation makes `1−t′` have the same valuation; positive valuation makes it a unit. Outside Σ the first disjunct holds. At 2 use the local hypothesis. Signs are positive since the common unit is odd. Hence

    x=1/r′,   y=1/(s′−r′),   z=1/(w′−s′)

are positive integers with reciprocal sum `4/p`. Alternatively, if using arbitrary geometric local marks, impose `K(w)=κ(4/p)`, `K(1−w)=κ(1−4/p)`, `K(R−r)=K(S−s)=0` globally and (2) also at 2. The same calibration and injectivity give the conclusion.

Conversely sort an ES triple `x≤y≤z`. Then `x≤3p/4`, `y≤2px/(4x−p)≤3p²/2`, `z≤pxy≤9p⁴/8`. Mark `r=1/x, s=r+1/y` and the indicated translates. They are distinct since `0<r<s<w<1`. All finite differences have numerators and denominators bounded by `4p⁸` (common denominator `pxyz`, absolute value <2). Thus D suffices, and outside Σ the marked line has good reduction with disjoint sections. Prime-to-residue-characteristic specialization for a smooth proper curve with disjoint punctures gives unramified outer pro-2 action there. Its image is pro-2: trivial on `F/Φ(F)` by split marking and χ mod 2, and the kernel on Frattini quotients is pro-2 by the finite 2-group basis theorem on characteristic quotients. The resulting ρ satisfies all tests by (3)–(6).

**Screens.** F1: this is full ES, not a Type I or II recipe at squares; scaled solutions at composites are allowed. F2: the same test for `8/p` (using the global `v_p(8/p)=−1` to calibrate the common unit under the alternative global constraints) must fail at 11, 17, 131 and 241. Thus neither the local condition nor the new GLN clause can by itself supply the global action. F3: no prediction on Type II at 4545. F4: neither a fixed slice nor a denominator restriction is imposed at 409,2521,3361. Near squares change none of the criterion; any supply argument must still distinguish the controls. This uses no averaging, no power main term or fixed-level theta proxy. Unlike [the bounded Kummer tests](../z77/DISPROOF_KUMMER.md) on the original coordinate opens it uses all depths on a punctured line with a fixed finite set of allowed ramified primes. Separate lifts at each depth with unbounded support do **not** directly give the hypothesis of §2; §5 needs the first characters to be unramified to the indicated precision at auxiliary primes, which is not supplied by TWODIC's fixed displacement.

## 5. Compactness with auxiliary ramification: a Frobenius-weight bound

### The normalized finite test

Keep Σ,D fixed, or enlarge Σ once. Put `I={0,1,w,r,s,R,S}`. Identify F with its pro-2 Magnus image `c_i↦1+X_i`, `i∈I`, in noncommuting series over `ℤ₂`; the loop at infinity is determined by the product relation. Use the algebra

    M_n = (ℤ/2^n)⟨X_i : i∈I⟩ / (words of length > n),    n≥2,

and `F_n` the subgroup generated by `1+X_i` in its units. Their kernels are cofinal by Magnus injectivity (already over `𝔽₂`) and compactness. By a normalized lift of an outer action mean actual automorphisms preserving the conjugacy classes of the prescribed powers, with

    c₀ ↦ c₀^χ,    c₁ ↦ h₁ c₁^χ h₁^{-1},    λ_{0∞}(h₁)=0.       (7)

Every such outer automorphism lifts uniquely with (7). Indeed fix the image of `c₀` first, then adjust by conjugation by a unique power of `c₀`, using the centralizers in §3. These normalizations are preserved by composition. The normalized lift is continuous by compactness, since the condition that conjugators with (7) exist is closed. In particular we may use the normalized action `G→Aut(F)` and then reduce to `M_n` by substitution.

At precision n ask for a continuous homomorphism from `G_{ℚ,Σ_n}(2)` into augmentation-preserving automorphisms of `M_n`, with a finite `Σ_n⊇Σ`. Impose (7) and, for each element and **all eight** labels `i∈I∪{∞}`, require an `h_i∈F_n` with image of `c_i` equal to `h_i c_i^χ h_i^{-1}` using the actual cyclotomic power. In particular require `h_∞`; the product relation does not guarantee peripherality at ∞. No prior lifting of these finite automorphisms is assumed. Define

    A_{ij}=χ^{-1} · [X_j X_i](image of c_i) mod 2^n,    i≠j,  i,j∈I.

Expanding the conjugate gives `A_{ij}=λ_{j∞}(h_i)` mod `2^n`, independent of the choice of conjugator. These coordinates are continuous 1-cocycles, as is also seen by composition. Equations (3),(5) for finite differences, with ∞ as second λ-index, therefore make sense mod `2^n`. Impose §1 at this precision: at 2 require the reduction of a normalized geometric action for some allowed configuration and marking, and at infinity the mod-2 signs. Impose (2) mod `2^n` at odd `q∈Σ`.

### Moving-prime lemma

The full §1 action exists if there are such tests for arbitrarily large n, **not necessarily compatible**, under these extra hypotheses:

1. At every extra prime `q∈Σ_n∖Σ`, all finite nonzero marked differences (including `i−0`) have `v_q K(i−j)=0 mod 2^n`. Only the class-two action is involved. No vanishing of the rest of the inertia action is required.
2. With the empty maximum interpreted as zero,

       max_{q∈Σ_n∖Σ} v₂(q²−1) = o(n).                          (8)

In particular all auxiliaries can be `3,5 mod 8`. This is a sufficient condition for passage to the limit, not a way of obtaining the tests. Conversely the full action supplies all these tests with no extras.

**Proof.** At an extra q the image is pro-2, so the inertia image is generated by a tame τ; write σ for arithmetic Frobenius. Use the same symbols for their substitution automorphisms. Thus `στσ^{-1}=τ^q`; the linear parts are respectively q times identity and identity for σ and τ. For τ, (7) gives `A_{0j}=A_{10}=0`. Evaluating on tame inertia, (3) gives `K(i)=−A_{i0}` for `i≠0,1`, and (5) evaluated on inertia (where `κ(−1)` vanishes) gives `K(i−j)=−A_{ij}+K(j)` for distinct nonzero finite i,j. (A choice of compatible generators identifies evaluations with valuations, up to a unit.) Hence **all** off-diagonal coordinates vanish. Conjugation by `h_i` with linear term supported on `X_i` adds no quadratic term to `X_i`; thus τ is the identity through degree two mod `2^n`.

Inductively, if τ is the identity through degree d mod `2^m`, let L be the homogeneous correction of degree `d+1` in its images of the variables, in that same precision. In the conjugation `στσ^{-1}` the degree-`d+1` correction is `q^d L`, using the linear parts of σ and its inverse. In `τ^q` it is `qL`. Thus going from degree d to `d+1` loses at most `v₂(q^{d−1}−1)` bits, for `2≤d<n`. In particular τ is the identity through degree `d+1` mod

    2^{n−∑_{j=2}^d v₂(q^{j−1}−1)}                              (9)

when this exponent is positive. Each loss is at most `v₂(q²−1)+v₂(j−1)` by lifting the exponent. By (8) each **fixed** `M_a` therefore has trivial inertia at all extras for n large enough. This weight argument also shows that for an already existing continuous action on F, vanishing of all the indicated valuations outside a finite set automatically gives outer unramifiedness there; no (8) is then needed.

Inflate to `G_ℚ`, then project to `M_a`. By (9) the projection eventually factors through the **fixed** `G_{ℚ,Σ}(2)`. This group is topologically finitely generated by the pro-2 basis theorem and finiteness of squareclasses unramified outside Σ. There are finitely many homomorphisms to each fixed finite automorphism group. Diagonal extraction gives a compatible continuous limit. It acts on F by the cofinality above: each substitution preserves `F_a` by the generator conditions and invertibility. The power and normalized conjugacy conditions lift by compactness of the possible conjugators. Valuation disjunctions persist, since they are finite unions of closed tests, or simply because two nonzero valuations are both nonzero at some common finite precision.

For clarity, the local requirement also survives this extraction. The allowed `r,s` lie in a compact subset of `ℚ₂²` by D and the closed separation and valuation tests. At each fixed a the possible marked normalized actions on `M_a` form a locally constant **set** as a function of `r,s`. In detail, use the family of punctured lines over the ordered configuration space in characteristic zero. The outer action comes from its fundamental group by the fibre sequence: over ℂ use the Fadell–Neuwirth configuration fibration with aspherical base (successively forget points). To see exactness after profinite completion in this case, the discrete sequence splits by adding a point outside the disk containing the finite marks, with radius a continuous choice greater than their absolute values. A characteristic finite quotient of the fibre thus survives in a finite semidirect-product quotient using the finite automorphism image of the base. Characteristic quotients are cofinal; use Riemann existence and the arithmetic exact sequences. Transport identifies the labelled inertia subgroups.

For the resulting finite representation at precision a use the finite étale cover corresponding to its kernel. Hensel's lemma over a splitting extension continues each fibre point in a disjoint neighbourhood, with the same Galois permutations. This continuation preserves geometric connected components, open and closed over a finite extension. Thus the paths comparing nearby fibres may be chosen geometric at this level, so the resulting conjugacies preserve the inertia labels. Allowing all labelled identifications with F gives the same set. For fixed local marks the space of identifications is compact, a closed subset of a torsor under `Aut(F)`, since the peripheral conjugacy requirements are closed. After passing to a limit of the configurations, every precision is therefore available there, and the nested closed conditions on identifications have a common point. This proves §1 at full depth. ∎

**Scope.** The argument does not allow free movement of the first characters. In particular a TWODIC displacement with nonzero fixed `v_Q=E`, trivial at 2 and unramified at all other old odd primes, must ramify at some auxiliary prime. Otherwise its class would be `κ(±Q^E)` for the integer E in that construction, contradicting dyadic injectivity. This violates hypothesis 1 for that fixed displacement at sufficiently high precision when those primes count as extras. Choosing new displacements divisible to increasing precision at the sensors does not control the changing **old** support (TWODIC §§9–10). Even outside Σ at a single extra prime with `q≡1 mod 2^n`, (9) alone does not force any precision in degree three. Compactness of set maps on `G_ℚ` without continuity would not suffice.

## 6. A finite obstruction on a point-pushing input

Consider a local section of the geometrically pro-2 arithmetic fundamental group of `Y=ℙ¹−{0,1,∞}` at an odd prime q. In this section of the note a *section* means a continuous right inverse over `G_{ℚ_q}`. Let `A,B` be the classes obtained by evaluating the two Kummer towers of `t,1−t` on it. We require no local point. **The following assertion already holds in the geometrically metabelian quotient** (kill the second derived subgroup of the geometric group):

    v_q(A)≠0,   v_q(B)=0    ⇒    B=0  in H¹(ℚ_q,ℤ₂(1)).      (10)

In particular the unit class must vanish, even when its order divides `v_q(A)` so a cup-product test could miss it.

**Proof.** Use prime-to-q good reduction of the three marked points and an integral base point away from them (e.g. −1). Inertia acts trivially on the geometric pro-2 group P via this splitting. Equivalently one can work with the arithmetic group of the special fibre over `𝔽_q` after killing the base-point inertia. The section sends wild inertia trivially in this quotient. In the base-point splitting write the section `(c(g),g)`. Here τ denotes the P-component of a tame 2-generator, and σ acts by `inn(c(Frob))` composed with the base-point Frobenius action. Comparing components of the tame relation gives `στσ^{-1}=τ^q`. The same applies in the indicated metabelian quotient. Normalize the tame generator using compatible 2-power roots of a uniformizer, so the two abelian coordinates of τ are `v_q(A),v_q(B)` (the base-point Kummer classes have valuation zero).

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

since `S≡1+w`, `r≡w−1/y`. These are necessary tests when Q avoids the numerators and denominators, not sufficient conditions on a section. Fix k=4 or 8, p>k, and choose the seed g larger than `p+k`. One may arrange **failure** of the finite test for arbitrarily large Q. Keep `kQ^{32}≡−p mod g`, `Q≡3 mod 8`. For k=4 take `( (p−4)/Q )=+1` in Legendre notation; then `4/(4−p)` is a nonsquare. For k=8 take `( (p+8)/Q )=+1`; then `(p+8)/8` is a nonsquare. Each extra prescription is attainable by QR and CRT (positive odd integer prime to g; impose at its odd prime factors the matching signs), then Dirichlet. For `z=1` at k=4 or `z=0` at k=8 this excludes **any** local section of the displayed finite quotient with those coordinates: B is an unramified nonsquare but `v_Q(A)=32≢0 mod 64`. Failure at that z is forced for every admissible Q if `p−4` is square (k=4) or `p+8` is square (k=8), by the same symbols.

This test alone is a METHOD-CX, not a general obstruction. Other Q can pass: [review C §3](../../data/z133/xreview/REVIEW_TRANSFER_OPUSC.md) reports all 30 applicable Möbius instances of (10) passing e.g. at `(p,k,g,Q)=(409,4,487,109987)` and at both 8 controls. See §7.1 for simultaneous compatible symbols. Passing (10) is not a section, and failure here is not evidence against ES.

## 7. A higher obstruction even when every local Kummer test is met

**Theorem (point-pushing only).** Take either `k=4`, p prime `≡1 mod 8`, or `(k,p)=(8,131),(8,241)`. Use [TWODIC](TWODIC.md) §§1–5 at `be5d0ade6`, with its inputs (including Tate and Poitou–Tate duality, Chebotarev, Kummer theory, the étale dictionary and free pro-2 facts), replacing TWODIC §5.1(ii) by §7.1 here, adapting TWODIC §5.2 as below and using TWODIC §5.3 for matching. There are a rational seed, a finite ramification set and a tuple of global completed difference classes satisfying (1)–(2) and the sign and local requirements in this precise sense:

* A section of the moving-point group through geometric class three induces an outer action through class four, with **exact** seed matching at 2. At each place all the difference classes agree with the Kummer data of some **full local section**. We do not require that these local sections give the higher coordinates of the constructed global section.
* There is **no** global moving-point section through geometric class `d=8,912,967` with these same difference classes and with restriction at 2 geometrically conjugate to the seed section at that depth. This holds regardless of which intermediate lifts are used or which extra primes are allowed. Thus there is no such section at all depths either, without invoking GLN.

This section alone concerns point-pushing with exact abelian classes and dyadic conjugacy; §8 extends it to outer actions. The example deliberately puts **all** auxiliary support on (12). The sensor test says nothing for sensors splitting completely in L; it does not by itself obstruct TWODIC's original choices. §§10–11 instead use Q, assuming (16). No assertion about all choices of classes or all intermediate depths is intended. The positive construction and the obstruction apply **at the same p**, including the numerator-eight controls. For k=4 the restriction to `1 mod 8` is just for squareclasses below. The seed uses a nonresidue and does not apply at odd squares. These are not assertions about prime lines, 4545, or ES failures.

**Sensor lemma (proved in §7.5).** For `n≥2`, put `b(n)=n+(n−1)(2^n+1)`. A section matching the seed at 2 up to geometric conjugacy and keeping the five non-w moving classes, through class `1+2b(n)` or higher, must have `v_a K(S−w)=0 mod 2^{n−1}` at **every** good prime a satisfying (12). A full section would therefore have zero valuation at all such primes.

### 7.1. Choice of arithmetic data

Write `w=k/p`, `E=65536`. Use TWODIC §1's prime g, `h=(g+1)/k=2h′`, `h′(p−k)≡1 mod 4`, `(p/g)=−1`; prime `Q≡3 mod 8` with `k Q^E≡−p mod g`; and

    y=ph,   x=(y+Q^E)/g,   r=1/x,   s=r+1/y,   S=1+s,   R=1+r.

Thus `w−s=Q^E/(xy)`. The moving point on `V=ℙ¹−{0,1,∞,w,r,s,R}` starts at the rational S. For `z=0,1,r,R,s` put `h_z=(S−z)/(w−z)`, and let

    M=ℚ(√w,√(1−w),√h_z : z=0,1,r,R,s).

Arrange the four Q-tests (11) to be square, `(g/Q)=−1`, and the seven displayed radicands independent modulo squares and `⟨−1,2⟩`. This replaces the independence proof in TWODIC §5.1(ii) at `be5d0ade6`, which used the first two ratios in (11) as rational identities rather than **reductions** of `h₀,h₁` ([review D](../../data/z133/xreview/REVIEW_TWODIC_OPUSD.md); repaired in TWODIC `3fbfd4026`).

* `p±k` are coprime odd nonsquares (at k=4 they are `5 mod 8`; check directly for the two k=8 cases). As in TWODIC §5 choose g greater than `p+k` using Dirichlet and CRT, forcing `y+1` and `y−1` each to have a separate odd prime factor of multiplicity one outside `2p(p²−k²)`. Use two distinct primes greater than `p+k` and prescribe h modulo their squares; the resulting classes of g are reduced. The parity and symbol restrictions on g use only 2 and p. Also g does not divide `y±1`, since `kh≡1 mod g`. We can thus impose all four Legendre signs (11) by QR and CRT in the choice of Q, independently of `Q≡3 mod 8` and the requirement modulo g. Of the two opposite roots at g choose `(Q/g)=+1`, giving `(g/Q)=−1` since both primes are 3 mod 4.
* In the variable x the four ratios `h₀,h₁,h_r,h_R` have respectively a private zero, zero, pole, pole at

      −y/(y+1),   −y,   1/w,   1/(w−1).

  Indeed their numerators and denominators follow by substituting `S=1+1/x+1/y`; for instance `h_R=x/[y((w−1)x−1)]`. Also `h_s=xy/Q^E`. The four entries and 0 are distinct and none equals `y/g` (in particular `1/w=y/(g+1)`). Impose private simple odd divisibility at these five x-values in turn, using five new primes avoiding all fixed constants, earlier moduli, denominators and nonzero differences. After substituting `x=(y+Q^E)/g` and clearing denominators, each linear condition gives a nonconstant polynomial in Q with nonzero constant and simple roots in characteristic zero. Schur's theorem on prime divisors supplies infinitely many candidate primes; outside finitely many exceptions the roots mod the chosen prime are nonzero and simple. Prescribe a root with a nonroot lift modulo its square. These are compatible reduced classes for Q; finish by Dirichlet, avoiding finitely many bad values. The first four valuations isolate the respective ratios and the fifth detects `h_s` after those have been eliminated. Finally `w,1−w` are independent modulo `⟨−1,2⟩` and squares by p and the odd nonsquare `p−k` prime to p. This proves the claimed independence.

### 7.2. Sensors that agree on squares but disagree upstairs

Choose `α=√S`, `β=√w`, `γ=√(1−S)`, `δ=√(1−w)` in M; they are independent quadratic directions by §7.1 (`S=w h₀`, `1−S=(1−w)h₁`). Put

    U=(α−1)/(β−1),       L=M(√U).

Changing α to `−α` changes U by the square of `γ/(α−1)`; changing β to `−β` changes it by the square of `(β−1)/δ`. Hence L is normal over ℚ. U is **not** square in M: independent sign changes of α and γ could not commute on its square root, since the former multiplies the root by `±γ/(α−1)` and the latter only changes its sign or fixes it. The same calculation shows that `Gal(L/ℚ)` is nonabelian. Its order-two kernel over M is central, equals its commutator subgroup and has nonidentity element ε; the whole group has exponent dividing 4. In particular L is disjoint from the dyadic cyclotomic tower: its maximal abelian subextension M is, by §7.1 and the quadratic subfields of that tower.

Take all auxiliary sensors a outside the old finite set B (enlarge it for L and all bad primes) subject to

    a≡3 mod 8,     Frob_a(L/ℚ)=ε.                               (12)

Thus every `h_z` is square at a, as required in TWODIC §5, **but** for either choice of each root in `𝔽_a`,

    (±√S−1)/(±√w−1)   is nonsquare.                           (13)

Indeed the different choices change the ratio by squares in the split residue field; exclude all collisions. This is a finite Frobenius condition, not an independence assumption about a chosen sensor.

### 7.3. Why the actual PT construction still works

Use TWODIC §2 with its §3 module T and `m=2`; here we record the change to TWODIC §5.2 so that (12) is paid for. In its notation `D=Hom(T,μ_{2^∞})` has trivial divisible submodule `D₀` and quotient a sum of `(ℚ₂/ℤ₂)(−1)`. To interpolate at Q and vanish at `B∖{Q}` it suffices to kill the restrictions at Q of classes `c∈H¹(G_B,D)` trivial at the chosen sensors. By the Artinian and closedness arguments of TWODIC §2 we may take finitely many sensors A attaining the common kernel for **all** (12). By Chebotarev and centrality, for every f in the clopen set `C={f∈G_B: χ₂(f)≡3 mod 8, f|_L=ε}` we have `c(f)∈(f−1)D`. Here `G_B` is the full restricted Galois group, and this section uses a cocycle representative.

For arbitrary f with `χ₂(f)=λ≡3 mod 8` take `f₀∈C` with that **same** λ, possible by the disjointness just proved. Set `d₀=f f₀^{-1}`, `f_j=d₀^j f₀`. Then `f_{4j}∈C`, and `(d₀−1)²=0` on D. The cocycle formula

    c(f_j)=j c(d₀)+binom(j,2)(d₀−1)c(d₀)+d₀^j c(f₀)

makes `P_j=(f_j−λ^{-1})c(f_j)` a polynomial of degree at most three in the integral binomial basis, with coefficients in D. It vanishes on `j=0,4,8,12` since `(f_j−λ^{-1})(f_j−1)=0`. Lagrange interpolation gives `128 P₁=0` (the denominators divide `4³·i!·(3−i)!` before cancellation, `0≤i≤3`, so after multiplying by 128 the coefficients are 2-integral; the identity on the four binomial polynomials works also on torsion). This assertion is unchanged by a coboundary.

As in TWODIC §2, `8c` is locally cohomologous at Q to a homomorphism into `D₀`: the unramified cohomology on the quotient vanishes, and inertia invariants in its H¹ are killed by `Q²−1` of 2-valuation 3. Apply the last interpolation identity to this representative on Frobenius and its products with inertia. The factor `1−λ^{-1}` on `D₀` has valuation one, so `8·128·2=2048` kills the restriction of c. Therefore start with the local lift of `2κ(Q)` to T, interpolate with multiplier 2048 and then multiply the cocycle by 16 as in TWODIC §4. This gives exactly `E=65536` and does not change the §4 odd-weight lift: all sensors still have `v₂(a²−1)=3`.

In particular the only difference class changed is `K(S−w)`, by a global `z₀` with `v_Q(z₀)=E`, zero localization at 2 and the other old places, and possible further valuations only at A. At Q the new value is `κ_Q(s−w)` since `xy≡y²/g` and `(−g/Q)=+1`; the other classes match the tangent at s with parameter 1 by (11). At a sensor take the tangent at w with the indicated completed parameter since the other ratios split. At the other old places use the seed, and at remaining unramified places lift Frobenius, as in TWODIC §5.3. This verifies simultaneous **local Kummer** matching. The old `t₃=w−s` has valuation E at Q, so (2) uses its second disjunct there; at the new primes it is a unit. The ordinary first two denominators already work. The prescribed match at 2 of the global section is exact up to geometric conjugacy by the odd-weight lift.

### 7.4. The projection is rigid

Let `Π=π₁(V̄,S)^(2)` and let `Π₀` denote the geometric group after filling in w. Use the seed sections as splittings throughout. The following applies to the projection to `Π₀` since the changed difference disappears.

**Rigidity lemma.** On a projective line over ℚ with split rational punctures and a rational interior base point, take the geometrically pro-2 extension, either in full or at any positive lower-central class. Fix a decomposition map at 2. If a continuous section with arbitrary ramification has the base point's abelian classes and is geometrically conjugate to its section at 2, the **same conjugation** identifies them globally.

**Proof.** Conjugate globally by that geometric element to make agreement at 2 literal. If the displacement cocycle is zero through degree `j−1`, its next component is an ordinary 1-cocycle in a sum of `ℤ₂(j)` by the free lower-central graded description and split punctures. At `j=1` it is a coboundary by equality of the Kummer classes; the primitive is fixed by the local group at 2, hence zero. For `j≥2` the cocycle kills every odd inertia: wild inertia contributes nothing and Frobenius forces `(q^j−q)` times the tame value to vanish in a torsion-free lattice. It therefore factors together with the cyclotomic action through the maximal pro-2 group unramified off 2 and infinity. The local group at 2 surjects there by the Frattini criterion (`−1,2` independent over `ℚ₂`), so the cocycle is zero. This proves the assertion by induction. We use the usual integral graded description for free pro-2 groups: ordinary basic commutators span each closed lower-central quotient over `ℤ₂` by collection and density; their leading Magnus terms are independent by the free Lie basis theorem. At infinite depth use separation by finite 2-groups. The proof needs the indicated dyadic surjection over ℚ; it cannot be transferred as written to fields where one dyadic decomposition group does not generate. ∎

### 7.5. Contradiction already at finite depth

At least one sensor a has

    v₂(v_a z₀) ≤ 16.                                           (14)

Indeed the local zero at 2 gives `E log₂ Q + ∑_{a∈A}(v_a z₀) log₂ a=0`, with the **2-adic logarithm** killing signs, by the finite-support global Kummer description. This follows also by factoring each finite-precision rational representative into primes. All these logarithms have valuation two since their arguments are `3 mod 8`. With `E=2^16` this proves (14).

For the sensor lemma take any good a satisfying (12). Work with the globally conjugated section from §7.4, lifting the conjugator from `Π₀` to Π. Its displacement at the available depth lies in the image of `ker(Π→Π₀)`, hence of the index-two subgroup H cut out by the `T₀` coordinate mod 2. Indeed the lower-central terms map onto their counterparts, and this coordinate survives filling w. Thus locally we can lift to the cover `Y²=T₀` of V with base `Y=α=√S` over `ℚ_a`; the sign of α is immaterial by (13). The deck group has order two, so the geometric pro-2 group of the cover is H (take cores). After filling in w the lifted displacement projects to zero at the available depth, using the same lift of the seed. Paths to the local base may be chosen compatibly with the seed splitting. This forces the character of `Y−1` on the lifted section to be the **actual** `κ_a(α−1)` through the needed finite precision, because this function is a unit on the cover even after filling in w. In particular we are not free to change the section to the tangent at w once this projected coordinate is tested.

For each sign `β′=±√w` project on this cover to the three-punctured line with

    t=(Y−β′)/(1−β′),      1−t=(1−Y)/(1−β′).

Transport the base `t(α)` to the base −1 of §6 by an étale path. The second class is the class of `(α−1)/(β′−1)`, a unit nonsquare by (13). Take `N=2^n`. The argument of §6 in `P/(H_N′ H_N^{2^{n−1}})`, for the free rank-two P and second-coordinate kernel `H_N` mod N, now forces the first valuation to vanish mod `2^{n−1}`: all orbit lengths are divisible by `2^{n−1}`. Adding for both signs gives `v_a K(S−w)=0 mod 2^{n−1}` by `(Y−β)(Y+β)=T₀−w` and the denominators being units. This proves the claimed vanishing subject to the depth check. In the example take `n=18` at the a in (14): the seed is a unit there, giving the contradiction.

**Depth check.** All cover operations just used factor through the indicated quotient, not just through the full group. The rank-two test quotient has order `2^b`, `b=b(n)=n+(n−1)(N+1)` (`4,456,483` at `n=18`), by the rank `N+1` of `H_N`. The kernel of the map from H to this test quotient has index at most `2^b` in H, and intersecting it with its conjugate by a representative of `Π/H` gives a normal subgroup of Π of index at most `2^{1+2b}`. Hence it contains `Γ_{d+1}Π` for `d=1+2b` by nilpotence of finite 2-groups. The same argument for the filled-in cover and the single `Y−1` character mod N needs only `1+2n≤d`. Thus the test and the claimed equality of the second character are valid on the finite-depth section: projecting a kernel from Π under filling w lands in `Γ_{d+1}Π₀`. The local geometric maps and the character kernels used for the tests are preserved by the Galois action via their rational local base points. No optimality of d is intended. ∎

## 8. The same higher obstruction for arbitrary peripheral outer actions

**Corollary.** For the data of §7 there is no peripheral outer action, even on the quotient of F of class `c=d+1=8,912,968`, with exactly those completed first characters and the marked local geometry at 2 of §1 (with `w=k/p` in place of `4/p`, including the two k=8 examples). The local marking may be any labelled identification of the class-c groups, taking inertia subgroups to conjugates, not necessarily sending the loops to the preferred generators. The action need not be presented as a point-push, or come with a section. No restriction on auxiliary primes is needed. The obstruction is to those first characters, not just to extending a particular choice of the lower lifts. It does **not** show that all first characters allowed by the zero tests fail.

Here ‘first characters’ means the classes `K(i−j)` on **all** finite differences, in the chosen coordinates of §3. They are defined on every class-c quotient for `c≥2`. To check this and the normalizations below, write `F_c=F/Γ_{c+1}F`. The centralizer of the image of a basis generator is generated topologically by that generator and the centre `Γ_c/Γ_{c+1}`. Indeed a commuting element has leading linear part parallel to that generator; strip off that power. A first remaining nonzero homogeneous Lie term of degree between 2 and `c−1` would commute with the corresponding variable in the free associative algebra. Such a polynomial involves only that variable and is not a nonzero Lie term of degree ≥2, impossible by the free Lie description in §7.4. This also proves the centre assertion by using two generators. The argument applies to each peripheral loop since each belongs to some basis. In particular (7) gives a unique representative automorphism, with the same composition and continuity proof. Formulas (3)–(5) are unaffected by the central ambiguity. A labelled change of marking still changes all the Kummer classes by a common unit, by the homology relation.

**Proof.** Identify the putative action at 2 with the marked geometric action there by a single change of coordinates, also made globally. No rescaling of the recovered characters is needed: the local w-coordinate is prescribed, and its nonzero 2-valuation fixes the unit in the comparison. More explicitly, the `K(w)` used here is the oriented geometric class `κ(k/p)` by construction; in an oriented geometric marking the local value is the same. Equality up to one unit on restriction implies that unit is one. All other differences (including the displaced one) restrict at 2 to the seed classes; injectivity in §4 therefore identifies the actual local marks with the seed marks. Choose the reference geometric identification by restriction of the global seed, so that the local outer actions now agree literally. The previous change of marking was just an automorphism of the fixed abstract `F_c`, which one may use globally regardless of its arithmetic origin.

Let `φ_g` and `φ_g*` denote the normalized representatives (7) of the putative and seed outer actions, respectively. Filling in S gives actions on `Π_c=Π/Γ_{c+1}Π`, identified with the quotient by the closed normal subgroup generated by `c_S`. The two projected actions **agree**. Indeed their normalizations descend, and their `K` data for the remaining labels coincide. Through degree two, the difference of each pair of off-diagonal cocycles `A_{ij}` of §5 on the remaining labels is thus a coboundary by (3),(5),(7). Each difference vanishes literally at 2, so the coboundary is zero as in §7.4. These coordinates determine the action modulo `Γ₃`. At a next degree j, `3≤j≤c`, the difference of the actions (compose one with the inverse of the other) is a cocycle in

    Hom(Π^ab, Γ_jΠ/Γ_{j+1}Π),

a sum of `ℤ₂(j−1)`: automorphisms trivial in the preceding quotient multiply each generator by a central element, and conjugation acts on this map by the indicated source and target weights. Again the cocycle vanishes by §7.4. This proves equality on `Π_c`.

To extract a section, write `φ_g(c_S)=h_S(g)c_S^χ h_S(g)^{-1}` and put `u(g)=image(h_S(g)^{-1})` in `Π_{c−1}`. This is well defined by the centralizer calculation; the final central layer is discarded here. It is a continuous cocycle under the common projected action: composition gives `h_S(gg′)=φ_g(h_S(g′))h_S(g)` up to right multiplication by that centralizer. Use `u*` for the seed analog. The twist of the projected action by `u*` on `Π_{c−1}` is exactly the action based at S. Indeed in the full geometric seed group one may first choose the tangential splitting at S, so `c_S` maps exactly to its cyclotomic power. Passing from the normalized representative to one with this property is conjugation by `h_S^{-1}` up to the centralizer; filling the cusp gives the ordinary S splitting. Equivalently transport paths as in §3. Thus `u(g)u*(g)^{-1}` is a cocycle for the S splitting and gives a genuine section at depth `c−1` of the moving-point group. Its displacement is zero at 2 by literal agreement of the normalized actions. Its j-coordinate in abelianization is `−A_{Sj}+A*_{Sj}`. Equations (3),(5),(7), with the projected coordinates unchanged, identify these classes with the differences of the `K(S−j)` from the geometric seed values. Hence this is precisely a section excluded by §7. ∎

### 8.1. Comparison with every fixed depth in TWODIC

**Further conditional transfer**, taking [TWODIC](TWODIC.md) §§6–9 at `3fbfd4026` as input, including its uniform tangent and relative lifting bounds (not independently re-audited here). Given **any** m and sensor precision a in that note, one may impose the higher obstruction at a later finite depth on the very same data. Namely, choose N sufficiently large depending on m,a, `E=2^N`. Then get the moving-point section through class m, the class-`m+1` peripheral outer action and all the local Kummer agreements of that note, but no peripheral outer action with those first data and local geometry at class

    d+1 = 2+2[n+(n−1)(2^n+1)],       n=N+2.                 (15)

There is no assertion of a depth bound uniform in m or in the seed. To check the adaptation:

* TWODIC §7.2's marker list contains the five roots of §7.1 here, so also gives the stated independence for M. Enlarge B for L after the seed is fixed; this does not change any available inertia row. Require (12). The rest of the local Kummer matching uses only the splitting already implied by (12).
* In TWODIC §8.1 replace the progression of even indices for the polynomial test by `0,4,…,4m²`, using the choice of `f₀` and `d₀` of §7.3 here. Its degree bound `m²` is unchanged. Clearing the Vandermonde denominators costs a power depending only on m, again by checking the integer-valued binomial basis. This is the only change to its annihilator argument; in particular the full cyclotomic coset after interpolation is retained. The local exponent bounds, nonlinear recursion and choice of N after m,a are unchanged apart from constants depending on m.
* In (14) replace 16 by N. With `n=N+2` the same orbit-length argument at the double cover and depth check, then §8, give exactly (15). We can make N large enough that the obstructed class exceeds `m+1`.

Thus arbitrary prescribed low-depth success and **failure at a later finite stage** are compatible, also at ordinary numerator four, without assuming failure of ES. In particular increasing the allowed ramification while keeping one of these sets of first characters cannot repair it. This is different from failing to show compactness when the first characters themselves change.

## 9. A smaller GLN interface: the one-place pro-2 section consequence

Here the same GLN hypothesis used in §2 has a consequence for a single familiar arithmetic curve, with **no** fixed rational calibration mark other than `0,1,∞`. This is not a projection of the ordinary section-conjecture clause, which would need the full profinite geometric group.

**Conditional theorem.** Put `Y=ℙ¹_ℚ−{0,1,∞}`. Take a continuous section over `G_ℚ` of the arithmetic fundamental group of Y with the geometric kernel replaced by its maximal pro-2 quotient. Assume

1. at 2 the section is geometrically conjugate to the one at some `t∈Y(ℚ₂)`;
2. its two abelian Kummer classes (the functions `T₀,1−T₀` on Y) have nonzero valuations at only finitely many primes.

Then t is rational, and the section is geometrically conjugate to its point section. Conversely a rational point supplies such a section. This uses `ProPLawWithCuspsAtEveryPrime` for **type (0,4)** only, plus the same classical comparison and pro-2 inputs as above. No geometricity at other places, real sign, or finite ramification bound is needed beyond 1–2. The support need not be prescribed in advance. The local point is an interior point, not a tangent.

**Ramification lemma (independent of GLN).** If the two Kummer classes have valuation support in a finite set B, the section is unramified off `B∪{2,∞}` relative to the −1 splitting.

**Proof.** Use the rational base point −1. Its splitting acts unramifiedly on the geometric pro-2 group at every odd q, by prime-to-q specialization of the pointed marked line. Outside the finite set of hypothesis 2 and the prime 2 the displacement cocycle kills inertia: it does so on abelianization by the valuation hypothesis and because the −1 splitting has only dyadic valuation support. For a first nonzero remaining tame image in lower-central degree j the Frobenius relation gives `q^j τ=qτ`, as the splitting acts by q on homology, and inner changes do not affect a leading term. This is impossible for `j≥2` by torsion-freeness. Wild inertia has no image, and the lower-central quotients separate points (all finite 2-groups are nilpotent). This proves the lemma. ∎

**Proof of the conditional theorem.** Use the family `ℙ¹−{0,1,∞,T₀}` over Y. Point-pushing gives a peripheral outer action on the free pro-2 kernel Φ of the fibre, rank three (§5 and TWODIC §3). The geometric base fixes the marked loops in homology. The kernel in `Out(Φ)` of the action on mod-2 homology is pro-2 by the finite Frattini criterion on characteristic quotients, so the geometric base acts through its maximal pro-2 quotient. Pull this action back along the given section. As in §2 take `E=Aut(Φ)×_{Out(Φ)}G_ℚ`, with `Δ=Φ`. The type is (0,4); `conj_mem` holds since the four labels are preserved with cyclotomic powers. The lemma and good reduction of the fibre at −1 give cofinite `IsUnramifiedAt`. At 2 geometric conjugacy changes only the marking, so the line with `0,1,∞,t` realizes `IsGroupOfCurve` via the embedding θ and conjugation map of §2. GLN and the same count of peripheral lines now give a rationally split line with `0,1,∞,t′`, `t′∈Y(ℚ)`.

For the Kummer extraction take the tangential fibre base at ∞ with parameter `1/Z` and tangent 1, defined over Y. The cyclic covers of `Z` and `1−Z` on the total space have at the moving mark the towers of `T₀` and `1−T₀`, and at marks 1 and 0 respectively the trivial tower. The common base translations in each comparison cancel in (3), also with this tangential base. Transport along the given section therefore gives exactly its two Kummer cocycles. Thus there is one `e∈ℤ₂×` with

    κ₂(t)=e κ₂(t′),       κ₂(1−t)=e κ₂(1−t′),

and the same comparison globally between the section characters and the characters of t′.

At least one of `v₂(t′),v₂(1−t′)` is nonzero (two units cannot sum to one over `𝔽₂`). Hence `e=a/b` with coprime odd integers, `b>0`. By injectivity of dyadic Kummer completion,

    t^b=(t′)^a,        (1−t)^b=(1−t′)^a.

Thus t is algebraic; every complex conjugate has the same distances from 0 and 1. Two such circles have at most two intersection points, so `[ℚ(t):ℚ]≤2`. Taking norms in the first equation shows `b | v_q(t′)` for every rational prime q, as b is odd and coprime to a. Hence `(t′)^a` is a rational b-th power (including the sign), and b-th powers are injective on `ℚ₂×`; t is rational. Relabel `0,1,∞` simultaneously to put `t′` in `(0,1)` (use `1/t′` or `1/(1−t′)` if needed). The relations persist because all transformed differences are signed monomials in the two old ones and an odd unit fixes `κ(−1)`. With this labelling the real b-th roots are positive, and strict decrease of `x^u+(1−x)^u` in u for `0<x<1` forces `e=1`. Thus `t=t′` and the global classes agree exactly. Apply the rigidity argument of §7.4 with this point as seed, after a single geometric conjugation to agree at 2. This gives the asserted equality of sections. ∎

**Input/output for ordinary ES.** Conditional on that theorem, for one prime `p>4` it suffices to supply **three separate** sections on Y as above, with dyadic points `t_i` satisfying

    ∑ t_i = 4/p in ℚ₂,             v₂(t_i)≤0.

For their first and second Kummer classes `A_i,B_i` require positive real sign of `A_i` and at every odd q either `v_q A_i=0` or `v_q(B_i−A_i)=0`. One may take all valuations zero off the fixed Σ of §1, and impose the separation bounds of §1 just on `t_i,1−t_i`. No joint action, cross terms or common odd-prime choices are required. The theorem gives rational t's with the actual Kummer data, so (6) makes `1/t_i` positive integers; the dyadic sum is a rational identity. Conversely a solution yields such sections by §4's size bounds, since the positive reciprocals lie strictly between 0 and 1. The sum and signs here are indispensable; local coordinates alone impose neither. An averaged supply, or good coordinates with no coherent lift, would not suffice.

This is a NULL/interface result: it reduces the rank of the separate lifts, not the strength of the unproved existence step. **Conditional on the theorem**, a finite-support search for sections agreeing with one **already rational** dyadic point having a defective reciprocal cannot repair it through all depths: the point's two global characters are fixed. The same conditional criterion with sum `8/p` is exact for `p>8`, so it fails at 131 and 241. A supply argument must distinguish those controls.

**Falsifier.** Pro-p section assertions fail in other settings (compare Hoshi, *Publ. RIMS* 46 (2010), 829–848; see [review H](../../data/z133/xreview/REVIEW_TRANSFER_OPUSH.md), not a priority audit). A section as above with nonrational dyadic t would contradict the GLN clause under the stated dictionary. For instance, as [review G](../../data/z133/xreview/REVIEW_TRANSFER_OPUSG.md) notes, even support `{2,5}` permits both abelian classes locally for `t=−5^b`, `b∈ℤ₂`: every dyadic unit is `±5^c` and `1−t=1+5^b` has valuation one. This supplies no full section.

## 10. The colliding puncture: an obstruction independent of all sensors

Notation in §§10–11 is local: Y is the three-punctured line, G the monodromy image, M a module and D the section depth. In the application `E=2^N` denotes an exponent, distinct from the elliptic family `E_U`; in the path-cover proof N instead denotes a group kernel. The special sensor choice in §7 gives an absolute depth for the input `E=65536`. Here is a different obstruction requiring **no** condition on any sensor, nor even a bound on the number of auxiliary primes. The depth below depends on local arithmetic. Its additional inputs are the classical Tate-curve representation at multiplicative reduction, the Frobenius polynomial and Hasse bound at good reduction, and the geometric fundamental group description of finite étale covers.

### 10.1. Statement

Let the displacement from a rational, split configuration be confined to a single pair of marks S,w. We use the notation of §§7–8: after forgetting S the projected action is the marked seed's; the desired moving-point section has the same abelian classes as the seed except for the `T₀−w` coordinate; and its restriction at 2 must agree with the seed up to geometric conjugacy. Thus after filling in w, the projected **section** must be the seed by §7.4. In particular by §8 an arbitrary peripheral outer action on `F/Γ_{D+2}F` with those exact first data and local geometry at 2 yields a section through class D. For the obstruction on sections themselves it suffices to retain four deleted points on the moving line. Normalize by any three of them as `0,1,∞`, leaving the fourth, w, at `u_w` and the moving seed S at `u_S`. The discrepancy in the `U−u_w` coordinate is unchanged under such normalization since the other differences are fixed. In particular we may use the affine normalization below. Define `z₀∈H¹(ℚ,ℤ₂(1))` as the section's `U−u_w` Kummer class minus the seed's.

Suppose for some odd q

    v_q(u_S)=v_q(1−u_S)=0,              v_q(u_w)>0.            (16)

**Theorem.** Under these hypotheses the q-valuation of the displacement `z₀` must vanish for a full lift. In fact if `v_q(z₀)≠0`, write `r₀=v₂(v_q(z₀))`, `j=2^{r₀}`, `l=r₀+1`. The section is already impossible through any class D satisfying

    b=⌈log₂(4 q^j+1)⌉,         D ≥ 4b+l(1+2·2^{4b}).          (17)

Here the logarithm is to base 2. A smaller b suffices as soon as the two Frobenius traces below differ mod `2^b`. The explicit (17) is enormous for TWODIC and superseded by §11. Condition (16) is sufficient; we do not treat two good fibres here. This is **not** an assertion that the first characters of every soluble seed are fixed at every prime by low-depth tests.

**Local form.** Under (16) no `G_{ℚ_q}`-section through class D lifting the point section `u_S` on Y can have the indicated change of valuation of `U−u_w`. Only the restriction of `z₀` to q is used once the projection is fixed.

**Application at the same p.** For [TWODIC](TWODIC.md) with arbitrary `E=2^N`, use the fixed marks `s,0,∞` and set `U=(T₀−s)/(−s)`. Then `u_S=−1/s`, `u_w=−Q^E/(sxy)` and `s≡w=k/p mod Q`. Assuming `Q∤p+k` (and the seed hypotheses `Q∤kpxy`), (16) holds with `q=Q`. The exclusion `Q∤p+k` is automatic in §7 here and TWODIC §§5.1,7.2 (the square test on `(p+k)/k`), but an **extra** condition in TWODIC §§1–4. The displacement valuation there is exactly `E`. Thus **every** such choice, even at numerator 4 and with all the full local Kummer agreements of that construction, eventually fails with these same first characters. The depth need not be uniform in the changing seed. Compare TWODIC §§6–10 at `99c2011a8`: prescribing m before the seed, which may change the old support, does not contradict (17). Unlike its §10 finiteness argument, (17) applies even at one seed with arbitrary new ramification and nonintegral completed exponents. It only treats a single moving edge with the other characters fixed. It does not treat simultaneous changes of several labels or nonrational initial data.

### 10.2. A finite path cover

Use the affine coordinate U and write `Y=ℙ¹−{0,1,∞}`, `V′=Y−{u_w}`. Use base `u_S`, let `P→P₀` be the geometric pro-2 groups of `V′→Y`, and `N` its kernel. The groups have ranks three and two. The kernel N is normally generated by one meridian at `u_w`. By projection rigidity (§7.4 at depth D on Y with seed `u_S`) and a single global conjugation lifting the conjugator from `P₀` to P, the displacement of the section through class D has values in the image of N: the kernel of `P/Γ_{D+1}→P₀/Γ_{D+1}` is this image since the lower-central terms map onto their counterparts.

Use the Legendre family on Y

    E_U : Z²=X(X−1)(X−U).

Its `2^b`-torsion is finite étale over Y. All its 2-torsion is rational over the base, so the monodromy image on `2^b`-torsion is a 2-group: it lies in the kernel of reduction modulo 2. In particular the geometric monodromy factors through P₀. Let G be its **geometric** image, `h=|G|≤2^{4b}`. The corresponding connected pointed geometric cover of Y has a fibre Ω at `u_w` consisting of the transport maps

    θ: E_{u_S}[2^b] → E_{u_w}[2^b]

along geometric paths. Indeed paths agree in that fibre exactly when their quotient acts trivially on the source torsion. This realizes Ω as a G-torsor, not necessarily the set of all group isomorphisms. The Galois action via the seed on this fibre is

    θ ↦ ρ_w(g) θ ρ_S(g)^{-1},                                (18)

where `ρ_w,ρ_S` are the arithmetic representations of the indicated elliptic curves. This follows by transport on the finite étale sheaf, or by taking the finite cover with kernel extended by the seed splitting. In particular this permutation action has 2-power image.

Pull the cover back to `V′`, where it is obtained by deleting the h points Ω. Let `H=ker(P→G)` be its geometric pro-2 group; the index is a power of 2 and H is normal, so the full geometric pro-2 group of the cover is obtained (take cores). It is free of rank `1+2h`. The image of N in `H^ab/2^l` is exactly

    M=(ℤ/2^l)[Ω](1).                                         (19)

Indeed the conjugates of the meridian at `u_w` give meridians at all h lifts. They are independent in homology, including modulo `2^l`, because at least one other puncture remains; this follows from the one sum relation on all peripheral generators of a punctured compact surface. The action via the seed permutes these generators by (18) and scales by the cyclotomic character as indicated. The augmentation of (19) is projection to the `U−u_w` coordinate: the lifts are all simple zeros. The subgroup `H′H^{2^l}` (closed commutators and powers) is normal in P, and the quotient by it has order `h·2^{l(1+2h)}`. Thus the bound in (17) puts `Γ_{D+1}P` in this subgroup. The projection from the finite-depth image of N to M is already well defined and Galois-equivariant. In particular the displacement gives an ordinary continuous 1-cocycle with values in M, whose augmentation is the prescribed class mod `2^l`.

### 10.3. Inertia, orbits and the trace contradiction

Locally at q the action on M and the cocycle together have 2-power image, so wild inertia and the prime-to-2 part of tame inertia are invisible. Let τ be a tame 2-generator, σ an arithmetic Frobenius, and write v for the cocycle. In the τ-coinvariants, `στσ^{-1}=τ^q` gives

    σ v(τ) = q v(τ).

Indeed the extra term on the left before taking coinvariants is `(1−τ^q)v(σ)` and the right side is a geometric sum on `v(τ)`. Inertia has cyclotomic character 1 and σ has character q. Consequently the coefficients of `v(τ)` after passing to coinvariants, one coefficient per inertia orbit in Ω, are constant on the permutation orbits of σ on those inertia orbits. Their sum is nonzero mod `2^l`, since it gives `v_q(z₀)` up to a unit. The permutation action has 2-power image. Hence some orbit has length dividing j. Equivalently, for some θ in Ω, `σ^j θ=τ^a θ` for some integer a. By (18) the two matrices at `τ^{−a}σ^j` must be conjugate mod `2^b`.

But (16) gives good reduction at `u_S` and multiplicative reduction at `u_w`: the Legendre discriminant is `16U²(1−U)²` and `c₄=16(1−U+U²)` is a unit at the latter place. At the good fibre the trace is an integer of absolute value `≤2q^{j/2}`. At the multiplicative fibre, after at most an unramified quadratic twist the Tate module is an extension with diagonal characters `χ₂,1`; the trace is thus `ε(σ)^j(q^j+1)`, even on the indicated product with inertia. The sign is positive for even j; for `j=1` it is `(−1/q)` from the node's tangents on `Z²=X²(X−1)`. The two integers differ and their absolute difference is less than `4q^j`. This contradicts the congruence, proving (17). ∎

The reason local Kummer matching did not suffice is explicit here. At Q the proposed local tangent at s can mimic the seed's abelian characters after filling w, but its projection cannot mimic the fixed **section**: the trace comparison would identify the good and multiplicative fibres' distinct Frobenius-power traces.

## 11. Polynomial depth via odd moments of a transport matrix

**Theorem.** Under the hypotheses of §10, put `r=r₀=v₂(v_q(z₀))` if `v_q(z₀)≠0`. The section is already impossible through class

    b = 3r+1 + ⌈ (2r+2) (1 + ((2r+1)/2) log₂ q) ⌉,           (20)

and the corresponding outer action through class `b+1` by §8. Here log is to base 2. Formula (20) replaces **the entire bound on D** in (17), not just its parameter b. After projection rigidity the proof uses only the restriction to `G_{ℚ_q}` and the augmentation; the obstruction is local given that projection. Bound (20) alone gives `m ≪ (1+N)² log Q` for a TWODIC moving-point section under the collision and matching conditions. This is superseded by (22)–(24) below. These bounds constrain depth vs. cost, not depth alone: neither Q nor N is bounded in that construction.

**Proof.** Use the path cover of §10.2 at precision b, and for this proof take M in (19) with coefficient exponent `2^b` (not `2^l`). We cannot treat all of M at class b. Instead we use a list of simultaneous quotients, each inexpensive in class. Write `T_S,T_w` for the integral dyadic Tate modules of the good and multiplicative fibres; denote by `ε` the at-most-quadratic unramified twist character in §10.3. By Tate uniformization there is a surjection

    L:T_w → ℤ₂(ε)

with inertia-trivial target. We first choose a basis `e₀,e₁` of `T_S` lifting `P₀=(0,0),P₁=(1,0)` modulo 2. For every path θ, `θe₀,θe₁` reduce to the same named torsion points of the other fibre. The kernel of L mod 2 is the line of `P₁`: the nonsingular reduction of `P₁` at `u_w≡0` places it in the identity component. Over the splitting unramified extension the subgroup with nonsingular reduction in this minimal multiplicative equation is the image of the units in the Tate parametrization. Its 2-torsion is `μ₂`, exactly the mod-2 kernel of the quotient map. In particular `Lθe₀` is odd.

We may scale L by a unit so that simultaneously

    t_θ = Lθe₀ ≡ 1 mod 4         for all θ.                    (21)

Indeed, the geometric transports of a half of `P₀` can differ only by `P₁`. Over the geometric base use the half `R=(a, i a(1−a))`, `a²=U`, `i²=−1`: the tangent passes through `P₀`, and the point for `−a` is `R+P₁` by the addition law. All other halves differ from R by globally constant 2-torsion sections. Thus modulo 4 the columns `θe₀` differ by 0 or `2θe₁`, killed mod 4 by L. This proves (21).

For every odd `1≤m≤2r+1` use the following map from M, with all modules reduced mod `2^b`:

    θ ↦ (Lθ)^m  in  W_m = Sym^m(T_S^∨) ⊗ ℤ₂(ε^m χ₂).

Here the power denotes the homogeneous polynomial on `T_S` given by the m-th power of the displayed linear form. The map is extended linearly on the basis of M; (18) gives equivariance for the decomposition group `G_{ℚ_q}` only, with the cyclotomic factor from the source meridians. L and ε are local and no global equivariance is needed. Denote the composite on N by `Φ_m`. Inertia acts trivially on the target.

**Class check.** Each `Φ_m` kills `N∩Γ_{b+1}P`. Indeed under conjugation by P on N the map is equivariant for the geometric action on the target by substitution of the inverse transport at S: if `c_w` is a chosen meridian transported along a path `θ₀`, the conjugate by h corresponds to `θ₀ ρ(h)^{-1}` for the geometric monodromy ρ on the source torsion. This action, written J, is the identity mod 2. Extend the map to a crossed homomorphism of P by assigning `Φ_m(c_w)` to that basis generator and zero to the other two. Such an extension exists by freeness, mapping to the finite 2-group formed by the target and the image of J. On N it is an ordinary homomorphism, and agrees with `Φ_m` on every conjugate of `c_w`, hence on N. The semidirect-product map sends `Γ_jP` into pairs with translation divisible by `2^{j−1}` and linear part the identity mod `2^j`. This follows by induction: in a commutator with an arbitrary image, the translation differences gain one power since all linear parts are identity mod 2, and the term acting on an arbitrary translation is divisible by `2^j` from the inductive linear part. The linear commutator is identity mod `2^{j+1}`. This proves the class check. We used the extension solely for this check; only its restriction to N needs Galois equivariance.

**Frobenius check.** Thus applying `Φ_m` to the finite-depth displacement gives a local cocycle with values in `W_m`. On tame inertia its value is killed by `σ−q`, for arithmetic Frobenius σ, exactly as in §10.3 (now without taking coinvariants). Write `A=ρ_S(σ)` on `T_S`. After removing the unit factor q, the operator has determinant of 2-valuation

    ν_m = v₂ det(Sym^m A − ε(σ)^m I).

Indeed the action uses inverse transpose, changing the determinant only by a unit, as is also seen on eigenvalues. The determinant displayed is an integer by the integral Frobenius polynomial, nonzero since all the good-fibre eigenvalue products have absolute value `q^{m/2}>1`. Its absolute value is at most `(1+q^{m/2})^{m+1}`, so `ν_m≤b−3r−1` by (20). The adjugate now shows that the cocycle value on a tame generator vanishes mod `2^{3r+1}`.

**Recovering the sum.** Choose **one** lift in N of the displacement of this tame generator and let `c_θ` be the coefficients of its image in M. This is possible even though M as a whole need not factor through the class-b quotient. All the moments above do factor, so evaluating at `e₀` gives

    ∑ c_θ t_θ^m = 0 mod 2^{3r+1}     (m=1,3,…,2r+1).

For `t≡1 mod 4`, the odd polynomial

    P_r(t) = t ∑_{j=0}^r (−1)^j binom(2j,j) (t²−1)^j / 4^j

is `1 mod 2^{r+1}`. The infinite series without the leading t is `(t²)^{-1/2}` with branch congruent to 1 mod 4: it squares to `1/t²` by the power-series identity, and `v₂(t²−1)≥3` gives both convergence and the asserted branch (the first correction is divisible by 4 and subsequent terms have valuation at least j). The omitted tail has valuation at least `r+1`. Since `2^{2r} P_r` has integer coefficients, the moment congruences imply `∑ c_θ=0 mod 2^{r+1}` by (21). But the sum is the valuation of `z₀` up to a unit, a contradiction. ∎

### 11.1. Linear in r at every odd q

**Improvement.** In (20) one may instead take

    b = 3r+1 + ⌈2+(2r+1)(2 log₂ q+3)⌉.                       (22)

Write `α,β` for the eigenvalues of A in a dyadic splitting field with normalized valuation `v₂(2)=1`, and let `λ=α/β`. These are units; both eigenvalues are 1 mod 2 in the valuation ring since `(A−I)/2` is integral. They are distinct since q is prime and the trace an integer. When the trace is nonzero,

    v₂(λ²−1) = v₂(α−β)+v₂(α+β) ≤ log₂(4q)

by squaring the difference and using the Hasse bound. For `k≠0`, lifting the exponent gives `v₂(λ^k−1)≤log₂(4q)+v₂(k)`: odd powers preserve `v₂(λ−1)≤v₂(λ²−1)`, and `λ≡1 mod 2` gives `v₂(λ²−1)≥2`. Thus after the first squaring each further squaring gains exactly one bit, since then the factor of the form `1+λ^{2i}` has valuation one. Among the `m+1` valuations

    v₂(α^i β^{m−i} − ε(σ)^m)      (0≤i≤m)

select a maximum at `i₀`. This one is at most `2+m log₂ q` by multiplying with the factor interchanging α and β; the product is a nonzero integer of absolute value `≤(1+q^{m/2})²`. For every other i the valuation is at most `v₂(λ^{i−i₀}−1)` by subtraction. Summing and using `v₂(i₀!(m−i₀)!)≤m` gives

    ν_m ≤ 2 + m(2 log₂ q + 3).

If the trace is zero, the square of each eigenvalue product is `−q^m` for odd m, so each valuation is at most `v₂(q^m+1)=v₂(q+1)` and the displayed bound still holds. Substitution in the proof of (20) gives (22).

### 11.2. Additive dependence for `q≡3 mod 4`

**Improvement for the actual collision primes.** If `q≡3 mod 4`, one may take the section depth

    b = r+1+⌈2 log₂(q+1)⌉+⌊log₂(r+1)⌋.                       (23)

The outer obstruction uses one more class. This version uses LIFT's parallel suggestion (relayed by the director) to test by `1−(1−t)^{r+1}` using **all** positive degrees through `r+1`. The saving over the determinant bound comes from selecting a single integral eigenline. It needs no choice of geometric basis at level four.

Indeed `A≡I mod 2` gives `tr A≡q+1≡0 mod 4` by expanding the determinant. Thus `(A−I)/2` has odd discriminant `(tr A)²/4−q`. It admits an eigenbasis over the integers of an unramified extension of degree at most two, by the distinct residual roots and Hensel lifting (equivalently the two integral idempotents). Take an eigenvector u of A in this basis with `Lθ₀(u)` a unit for one transport, possible by surjectivity of L. Scale u by a unit lifting `Lθ₀(u)^{-1}` mod `2^b`. As the geometric action is identity mod 2, `t_θ=Lθ(u)≡1 mod 2` simultaneously. Let α be the corresponding eigenvalue.

Use the same class check, now for each `1≤m≤r+1`. Evaluating `(σ−q)Φ_m=0` on the tame cocycle at u shows

    (α^m−ε(σ)^m) ∑ c_θ t_θ^m = 0 mod 2^b.

The scalar is nonzero. Its valuation is at most `v₂(α²−1)+v₂(m)`, by the same lifting argument applied to `α/ε(σ)`. But

    v₂(α²−1) ≤ v₂ det(I−A²) ≤ 2 log₂(q+1)

by the integral good-reduction point count over `𝔽_{q²}`. Thus all the indicated moments vanish mod `2^{r+1}`. The polynomial `1−(1−t)^{r+1}` has no constant term and is 1 mod `2^{r+1}` at every `t_θ`, so the sum of coefficients again vanishes mod `2^{r+1}`. Since the coefficients themselves were over `ℤ/2^b`, extension of scalars has not weakened this contradiction.

Thus (23) requires `m < N+1+⌈2 log₂(Q+1)⌉+⌊log₂(N+1)⌋` for the TWODIC section with `E=2^N` under (16), already for its §9.1 local target over the fixed projection. This is a check on any proposed explicit loss bound, not a contradiction to its construction with N and Q chosen after m.

### 11.3. Short alternative at arbitrary q; factorial saving

One can avoid the valuation clustering in §11.1. Here we use LIFT's tensor-projector and factorial-polynomial suggestions, relayed by the director, with step four from (21). Let k be least positive with `2k+v₂(k!)≥r+1`. A further valid bound at **any odd q** is

    b = r+1+⌈2+k(1+(3/2)log₂ q)⌉.                             (24)

In the class check use the tensor powers `(Lθ)^{⊗m}`, `1≤m≤k`, instead of symmetric powers; the geometric action is still trivial mod 2. Inverting the Frobenius operator after cancellation of q means inverting `1−ε(σ)^m(A^{-T})^{⊗m}`. Over a splitting field the two spectral projectors on the dual have entries of valuation at least `−v₂(α−β)≥−(1/2)log₂(4q)` by the difference-of-eigenvalues formula (the inverse eigenvalues have the same difference valuation). On any m-fold tensor product of these projectors, inversion of the scalar eigenfactor loses at most `2+m log₂ q` bits by the two-factor integer argument of §11.1; the inverse eigenvalues are dyadic units. In the self-conjugate case of even m and `i=m/2` use the single integer `q^{m/2}−1` after clearing a unit, with the same bound. Thus the inverse matrix loses at most `2+m(1+(3/2)log₂ q)` bits in total, since sums do not worsen the bound. Applying it to lifts of the congruence and evaluating at `e₀` gives the moments through k zero mod `2^{r+1}`. No choice of an integral eigenbasis is required.

For `t≡1 mod 4` in `ℤ₂` use

    1−∏_{j=0}^{k−1}(1−t/(4j+1)).

Its constant term vanishes, and the product has valuation at least `2k+v₂(k!)` by the integer-valued binomial polynomial at `(t−1)/4`. This gives the contradiction as before. With only `t≡1 mod 2` over `ℤ₂`, step two instead gives `k+v₂(k!)`. This factorial argument is not used on arbitrary elements of an unramified extension in §11.2.
