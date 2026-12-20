# Transverse Chabauty in weak arithmetic

> **Erratum (z113):** injective Selmer-limit localization now holds in Mordell–Weil rank ≤1 rel. Lean-checked finite Sha (openai/math 386, unrefereed); transversality (1) and, in higher rank, log independence remain hypotheses (`notes/z113/LIT.md` §3 row 2).

## 0. Result

Result: Ordinary Selmer descent controls not only the p-adic specialization of an abelian point but the **direction of a nonzero infinitesimal specializing to zero**. A transverse ordinary Chabauty test therefore bounds the number of fraction-field points in every U-model, including at positive rank, under a p-adic injectivity hypothesis.
Label: PROVED rel. the ordinary inputs and precise hypotheses below, internal; no priority claim.
Scope: A fixed abelian variety and a fixed good prime, with injective localization of the inverse limit of p-power Selmer groups at that prime; in particular finite p-primary Sha and independence of the ordinary free generators' p-adic logarithms suffice. Logarithmic independence in higher rank is a Leopoldt-type hypothesis, not a consequence of the classical Chabauty rank inequality. No particular positive-rank example with all candidates rational is asserted. Not Faltings in weak arithmetic, no decision on ES or IE₁.
Review: cross-model, `data/z111/xreview/REVIEW_CHAB.md` (coverage there).
Triage: BARRIER-SCOPED (logic: excludes extra points in transverse fibres)
STATUS delta: none; merge with constant abelian descent.

**Inputs.** U as in z83 `IE1_DECIDER.md` §§4,10 (Wilmers' least-number equivalence in IE₁ with parameters and the `∀E₁` conservation result). Use z111 `FREY.md` at `b4520216e5f79cd004305206146b650d58518a49` §§1–3, namely constant finite étale descent, injection into ordinary Selmer and the homogeneous height estimate, not the modularity argument. Use ordinary Mordell–Weil, local Kummer theory, compact p-adic Lie groups of abelian points and formal logarithms, and standard smooth and projective geometry. Here “ordinary” means standard, not ordinary reduction. No script; an external argument producing fixed arithmetic consequences. In particular we do **not** evaluate convergent p-adic series in a nonstandard ring.

| Screen (`FRONTIER.md` §4 and `data/z58/screens/`) | Application |
|---|---|
| F1 odd squares | No sign or divisor assertion about integers. |
| F2 numerator 8 | No solution law or bridge from curves to Egyptian fractions. |
| F3 composite zeros | The prime p here is an ordinary good prime, not the input to ES. |
| F4 restricted zeros | No conclusion about a restricted search. |

## 1. The hypotheses and ordinary test

Let R be the signed ring of a U-model, `K=Frac R`, and A a fixed ordinary abelian variety of positive dimension g over ℚ. Choose an ordinary prime p of good reduction and an abelian scheme over `ℤ_(p)`. For convenience take p outside the finite set needed to spread out the sufficiently positive symmetric projective embedding for `[p]` and for the height argument of FREY §3; **more precisely**, require such an embedding over `ℤ_(p)` with multiplication by p represented generically by integral forms of degree `p²` with no common zero on `A_ℚ`. One can use a symmetric normally generated ample bundle, with homogeneous coordinates chosen so the origin is `(1:0:…:0)` and, after a linear coordinate change over `ℤ_(p)`, the first g affine coordinates are smooth parameters there. All coordinates hereafter refer to this choice.

Use the ordinary localization

```
    L : S = lim_r Sel_{p^r}(A/ℚ)  →  B = lim_r A(ℚ_p)/p^r A(ℚ_p),
```

where transitions on Selmer come from multiplication by p on torsion. **Assume L injective.** In particular this holds if `Sha(A/ℚ)[p^∞]` is finite and the p-adic logarithms of a basis of the ordinary free Mordell–Weil quotient are linearly independent over `ℚ_p`. Indeed under the finiteness hypothesis S is the pro-p completion of `A(ℚ)` by Kummer (the Tate module of that Sha part vanishes), p-primary torsion embeds, and the independence gives injectivity after tensoring with `ℚ_p`.

Write `Ω⊂A(ℚ_p)` for the preimage of `L(S)` in the local group. It is a closed analytic subgroup; the kernel of projection to B is finite prime-to-p torsion. Let `W⊂Lie(A)(ℚ_p)` be its tangent space. In the finite-Sha case W is the span of the ordinary logarithms. We allow this space to be nonzero. We could shrink Ω for the point test by imposing other local conditions on ordinary Selmer classes, but will not need to.

**Transverse test.** Let X be a smooth closed ℚ-subvariety of A. Suppose that at every `a∈X(ℚ_p)∩Ω` we have, using translation by `−a`,

```
                      T_a X ∩ W = 0.                              (1)
```

Then `X(K)` specializes injectively to `X(ℚ_p)∩Ω`, which is finite. Thus if that ordinary local test set consists only of known rational points, **there are no new points**, even when the ordinary rank is positive. For example, on a smooth projective curve embedded via a rational basepoint in its Jacobian, (1) says that at each candidate at least one annihilating differential is nonvanishing there; at rank one the non-torsion generator automatically has nonzero logarithm. This is a criterion, not a claim that all Jacobians satisfy it. Under finite p-primary Sha and injectivity, (1) at a candidate forces `rank A(ℚ)+dim_a X≤g`. If (1) is imposed only at one candidate, there is at most one point over it. The finite-set assertion follows from compactness and the p-adic implicit function theorem (the tangent spaces have zero intersection, so the two systems together have full column rank). The nontrivial point here is injectivity: the ordinary p-adic remainder map on R need **not** be injective.

## 2. A small global point has a small global p-th root

At p, `V=R_(p)` is a valuation ring by Bézout. It maps to `ℤ_p` by ordinary remainders, with kernel `I=⋂_{j≥1} p^j V` over ordinary j. Congruence modulo `p^j` in V is exactly ordinary congruence, and `V/p^j V=ℤ/p^jℤ`; indeed the ordinary divisions hold in R and denominators outside `(p)` invert. The kernel I is prime. Properness gives `A(K)=A(V)` in the chosen model, and hence specialization `Q↦Q_p∈A(ℚ_p)`; equivalently, reduce primitive projective coordinates. By FREY §2 the global Kummer classes give compatible injections

```
              A(K)/p^r A(K)  ↪  Sel_{p^r}(A/ℚ).
```

Their localization at p is that of `Q_p`: the finite étale torsors after inverting p and bad primes are ordinary pullbacks and are evaluated by the same remainder homomorphism to `ℚ_p`. In particular `Q_p∈Ω`.

Use `A_j` for the kernel of reduction modulo `p^j` in `A(ℚ_p)`. For **any fixed ordinary** `j≥1` there is an ordinary `s>j` such that in every such model

```
      Q_p∈A_s   ⇒   Q=[p]D for some D∈A(K) with D_p∈A_j.          (2)
```

Indeed choose r so `p^{r−1}` kills the p-primary part of the finite group `A(ℚ_p)/A_j`. Since S is compact Hausdorff (inverse limit of finite Selmer groups), injectivity makes L a homeomorphism onto its image. Thus sufficiently near zero the inverse has zero r-th projection. For `s` sufficiently large this gives `Q=[p^r]E` globally by the injection above. Take `D=[p^{r−1}]E`; its image modulo `A_j` has p-primary part zero and is killed by p, so vanishes. It is important here to allow r larger than one even though only one p-division is requested. This proof uses neither a bounded generator list for `A(K)` nor global divisibility inferred solely from local divisibility.

## 3. Leading directions at infinitesimals

Use the first g affine coordinates `t=(t₁,…,t_g)` at the origin. On V-points reducing to zero modulo p, these generate the ideal of the origin locally; if the point is nonzero, at least one parameter is nonzero. Indeed in the local ring of the special-fibre origin the ideal of the zero section is generated by these functions by smoothness and Nakayama. Functions with unit value at that closed point evaluate in `V^×`; in particular affine expressions on its neighbourhood evaluate on the V-points in question. Normalize a nonzero t by any component dividing all the others in V. Such a component exists by the valuation property. The normalized ratios are in V with at least one unit. Their ordinary p-adic images define

```
           dir(Q) ∈ ℙ^{g−1}(ℚ_p) = ℙ(Lie A)(ℚ_p).
```

This works even if `Q_p=0` exactly. If `Q_p≠0` the direction is just the projectivized local parameter vector of that ordinary specialization. At any fixed ordinary precision k the reduced direction is a primitive row mod `p^k` up to unit, or equivalently the projective class on that finite local ring.

**Claim.** For `Q≠0` with `Q_p=0`, one has `dir(Q)∈ℙ(W)` (empty if W is zero).

Fix k and a reduced projective direction outside the reductions of `ℙ(W)` at precision k. Choose j sufficiently large that

* `j≥k+1`, and
* every ordinary nonzero point in `Ω∩A_j` has direction reducing into that allowed set.

For the latter use the formal logarithm on a sufficiently small ordinary ball: in t-coordinates it is t plus terms of order at least two, hence its direction agrees with that of t to any fixed precision sufficiently near zero, and it lies in W there. Take s from (2).

If `Q=[p]D≠0` and `D_p∈A_j`, then the directions of D and Q agree at precision k, even when both specialize to zero. Indeed, writing b for a normalizing component of `t(D)`, one has `b∈p^j V` and

```
                 t(Q) = p t(D) + b² z,         z∈V^g,               (3)
```

from the differential of `[p]` along the zero section: the error is in the square of its ideal in the local ring. Divide by `p b`; the error is in `p^k V^g`, and the normalized row stays primitive. This uses just finite algebra, not a formal logarithm at D.

First work in IE₁. Suppose a nonzero Q with `Q_p∈A_j` has the fixed excluded direction at precision k. Take such a point of **least projective height** H. Here are details allowing least search in the presence of the external-looking direction test:

* Use a bound from an initial example, primitive coordinates and bounded Bézout rows, as in FREY §3. The equations for A, `Q≠0`, and the test for `A_j` (all non-initial coordinates divisible by `p^j`, first one a p-unit) are bounded existential in this box. The origin chart contains all points reducing to the origin.
* The first g non-initial homogeneous coordinates are not all zero. Their ratios are the same as those of t. Witness a positive gcd, quotients and a Bézout row for these quotients. The quotients are primitive globally and therefore at p, so their reductions give exactly the required direction. The finite residue list is ordinary; all boxes for these witnesses are fixed polynomials in the initial height cap by ordinary division and repeated two-entry bounded Bézout. Thus Wilmers' `LE₁` applies. No test of membership in I or Ω and no infinite divisibility guard enters the search.

By the choice of j this minimizing point has `Q_p=0` exactly. It is not ordinary and has height greater than every ordinary integer. By (2) take D specializing in `A_j`; by (3) it meets the very same direction test. But `H(D)^{p²}≤C H(Q)` for an ordinary C by FREY §3 (homogeneous multiplication and projective Nullstellensatz), contradicting minimality. Thus the fixed excluded finite test is impossible. The assertion **excluding that finite test** is universal with the witnesses just described taken as inputs, hence transfers to U by z83 §10 (signed coding as there). No transfer of (2) as an unbounded division principle is needed.

Now if `dir(Q)` were outside `ℙ(W)` for a nonzero Q specializing to zero, compactness of the closed projective subspace gives an ordinary k with precisely such an excluded finite direction. This proves the claim. In particular it applies when the local logarithms of the ordinary group span a proper positive-dimensional subspace and the stated hypotheses hold. It says nothing when W is the whole tangent space.

## 4. Secants over one local point

Take distinct points `Q₁,Q₂∈X(K)` with equal ordinary specialization a, and put `Q=Q₁−Q₂`. Then `Q≠0, Q_p=0`, so §3 applies. We check that `dir(Q)` is in the translated projective tangent space of X at a, also when a is not rational.

Work over the valuation ring `V_I` localized at the prime I, with residue `Frac(V/I)⊂ℚ_p`. The two points reduce to the same point there. Take a common affine chart in X about this point and affine coordinates y for it. Let c be one of the coordinate differences dividing all the differences in `V_I`; it is nonzero and in its maximal ideal. Dividing by c gives a primitive secant, which reduces to a nonzero tangent vector at a: for each defining polynomial the divided difference reduces to its differential on this vector. All rational denominators are units in `V_I`. The same calculation for the difference morphism into A, regular near the pair, shows that `t(Q)/c` reduces to the image of this tangent vector under translation by `−a`. Indeed subtract the value at `(Q₂,Q₂)` and differentiate in the first variable. This image is nonzero by the closed immersion, so `t(Q)/c` is primitive over `V_I` and gives the same projective reduction as the row normalized over V (its pivot is still a unit after normalization). Extension to `ℚ_p` therefore puts the direction of §3 in `ℙ(T_a X)`. This contradicts (1) and proves the test.

**Limit.** Merely observing that `Q_p` is an ordinary Selmer candidate would not exclude a whole fibre of infinitesimal points. Conversely tangent control does not handle nontransverse intersections or rule out a single point over a spurious nonrational p-adic candidate. In particular Ω contains all local prime-to-p torsion, so the Ω-test alone cannot discard nonrational local candidates of that kind. The proof gives no general solution procedure for the ordinary Diophantine problem.
