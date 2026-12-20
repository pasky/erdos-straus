# Abelian specializations and a moving-prime height bound

> **Erratum (z113):** finiteness of Sha(E/ℚ)[2^∞] now holds rel. Lean-checked openai/math 386 (unrefereed); finite E(ℚ) and the other hypotheses remain, and §2's #Sel₂=4 is not automatic (`notes/z113/LIT.md` §3 row 5).

## 0. Result

Result: At a hypothetical all-squares prime P of a U-model, abelian points on certain 2-covers have simultaneous ordinary Selmer specializations. For an explicit quartic family this forces a coordinate to vanish at **every ordinary dyadic precision** when `E(ℚ)` and `Sha(E/ℚ)[2^∞]` are finite. On full-2-torsion elliptic twists with the indicated Selmer condition there are at most `256D` points up to x-height `P^D` for every ordinary positive integer D.
Label: PROVED rel. the inputs below; §4 includes a finite obstruction table (Python, independent coverage per report).
Scope: A necessary test, **not** a contradiction. No assertion that P exists, no decision on ES or on nonsquare existence. Bounds on external cardinality of specified sets, not a rank theorem over an arbitrary nonstandard fraction field.
Review: cross-model, `data/z111/xreview/REVIEW_LANDING.md` (coverage there).
Triage: BARRIER-SCOPED (all-squares strategy)
STATUS delta: none; merge with the existing all-squares screen.

**Inputs.** U as in z83 `IE1_DECIDER.md` §10; z110 `QUAD.md` §§3–4 and `SECTION.md` §§1–6, with the hypotheses and classical inputs there. Ordinary Kummer theory, classical local structure of abelian varieties (including the formal group over a local field), properness and étale covering theory, ordinary 2-isogeny descent over ℚ and the multiplication formula on elliptic curves are external inputs. Compare z111 `FREY.md` §§1–3 (reviewed pin `b4520216e5f79cd004305206146b650d58518a49`) for the untwisted case: we give the Selmer argument needed here. No priority claim.

| Screen (`FRONTIER.md` §4 and `data/z58/screens/`) | Application |
|---|---|
| F1 odd squares | P is a prime at which every unit is a square. The height bound uses a genuine quadratic extension ramified at P. |
| F2 numerator 8 | No solution law or bridge from curves to Egyptian fractions. |
| F3 composites | The numerator of a fraction with square equal to P times an integer square does not admit a denominator argument of the same kind for general composites. |
| F4 restricted zeros | No conclusion about a restricted divisor test. |

## 1. Local points in the same ordinary Selmer system

Let R be the signed ring, K its fraction field, P the hypothetical odd all-squares prime (necessarily infinite). Let A be a fixed ordinary abelian variety over ℚ for which the Galois action on `A[2]` has 2-power image. For example, an elliptic curve with **one** rational point of order two suffices: the stabilizer in `GL₂(𝔽₂)` has order two. Thus the same 2-power image property holds at each `2^r` by the congruence filtration. Take a finite set S including 2 and all bad primes of A; enlarge if needed for an abelian scheme. Write h for the product of S, `X=Spec R[1/(hP)]`. Use the section s of z110 SECTION, so that

```
              π₁(X)(2) = s(G) * ⟨τ⟩,    G=Gal(ℚ_S(2)/ℚ),    ⟨τ⟩=ℤ₂.
```

In particular the actual local maps are matched up to conjugation by the kernel of projection to G, at **all** ordinary places, including infinity. Use any connected finite étale 2-cover Y of X with a sheet fixed by s(G), meaning that the cover corresponds to an open subgroup of the displayed pro-2 group and the stabilizer of the chosen sheet contains `s(G)`. The quadratic cover `t²=P` has this property with either sheet, by SECTION §6. There the matching with the positive real sheet has `t₂=1` and uses at each odd ordinary prime the square root with odd-order reduction.

**Theorem.** For `Q∈A(K(Y))` there is a compatible family of ordinary classes `ξ_r∈Sel_{2^r}(A/ℚ)`; at each ordinary place v their localizations are the Kummer classes of the corresponding specialization `Q_v` on the chosen sheet (at infinity take an ordinary representative of the component over the chosen real closure of K, as detailed below). If the ordinary `Sha(A/ℚ)[2^∞]` is finite these classes come from the pro-2 completion of `A(ℚ)`. If in addition `A(ℚ)` is finite, there is **one** `T∈A(ℚ)` such that

```
                      Q_v−T ∈ ⋂_{r≥1} 2^r A(ℚ_v)  for all v.
```

In particular `Q₂` is torsion: the intersection there is the odd-order torsion group, since the compact group has an open subgroup isomorphic to `ℤ₂^{dim A}` by the local formal logarithm. At a good odd prime the difference has odd-order reduction.

*Proof.* The coordinate ring of Y is a Prüfer domain by finite étale base change from a Prüfer domain; extend Q over it by properness at the valuation rings and gluing. The multiplication torsors for `2^r` are finite étale and their actions on geometric fibres are through 2-groups: the linear part is as above and the translation kernel is a 2-group. Thus the Kummer classes live on the open stabilizer group (taking a core over X preserves 2-power Galois closure). Pull back by s and inflate to the ordinary absolute group. For every v choose a matching conjugator for the entire local map and transport the fixed sheet to the corresponding rational point of the local fibre. This same choice works for all r. The conjugator is in the projection kernel, so acts trivially on the coefficient module `A[2^r]`, which comes from the ordinary base and factors through G. Consequently one gets exactly the Kummer classes of those local points. At infinity the specialization initially lies over the chosen real closure of K, not necessarily ℝ. By real closed field elimination choose a real algebraic point in its semialgebraically connected component. This gives the same Kummer class at every level: over ℝ the identity component is divisible and the assertion for a fixed level transfers by Tarski, as the finitely many components are definable over the real algebraic numbers. This proves the Selmer assertion. The multiplication transitions on the Sha terms in the Kummer diagrams kill each fixed level on coming from sufficiently high levels, proving the remaining assertions. ∎

## 2. Bounded height on the actual quadratic twist

Now suppose `E:y²=f(x)` is an ordinary nonsingular monic integral Weierstrass cubic with full rational 2-torsion and `|Sel₂(E/ℚ)|=4`. Write `E_P: P y²=f(x)` and let H be the maximum absolute value of primitive numerator and denominator of x in R, using H=1 at infinity. Denote the four points of order dividing two by T (viewed as a subgroup). For every fixed ordinary integer `D≥1`,

```
                  #{Q∈E_P(K) : H(Q)≤P^D}  ≤ 256 D.               (2)
```

**Mod-2 count.** Enlarge S to include the primes of the discriminant. By quadratic twisting we have an abelian scheme over X, identified with E on `t²=P`, and `E_P[2]` is the constant module `𝔽₂²`. Thus `E_P(K)/2` injects into continuous characters `π₁(X)(2)→𝔽₂²` by Kummer (properness and extension just as above). On `s(G)` there are at most four restrictions: by §1 they give ordinary Selmer classes on the chosen sheet, and inflation from G is injective. On τ there are at most four choices. This gives index ≤16. The four points of T survive distinctly modulo doubling: otherwise there would be a point of order 4 on the twist and hence on E over `K(√P)`. This last field has no new algebraic constants. Indeed K is regular over ℚ and a new finite subfield would yield a quadratic extension of ℚ making P a rational times a K-square, impossible by the valuation at P (ordinary numbers are units there). If a half of a nonzero T-point on the twist were an ordinary point of E after untwisting, it would equal its negative by the nontrivial automorphism of `K(√P)/K`, also impossible. Therefore `E_P(K)/T` has index at most four over its doubles. For any ordinary `m=2^r` there are at most `m²` cosets modulo `m E_P(K)+T` by iteration, with no finite generation assumption.

**Height.** If `Q∉T` and `x=a/b` is primitive, then

```
      b · b³ f(a/b) = P (b²y)² ≠ 0,          b²y ∈ R.
```

For integrality, square the denominator of the reduced fraction `b²y`: it must divide P since its numerator is coprime to it. Hence `P≤C H(Q)^4` with ordinary C. If two points of height ≤B differ by a point outside T, the height of their difference is at most `C₁ B^4`. The sum and product of `x(Q₁+Q₂), x(Q₁−Q₂)` in homogeneous symmetric coordinates are given by fixed integral forms of bidegree (2,2) on the two projective x-lines with no common zero in characteristic zero (the Kummer addition law). Explicitly after translating x by an ordinary rational 2-torsion root write `f=x³+a x²+b x`. For affine inputs u,v the three coordinates (denominator, sum numerator, product numerator) are

```
     (u−v)²,    2((uv+b)(u+v)+2auv),    (uv−b)².
```

These follow by addition, extending by homogeneity: the only possible common zeros at finite inputs have `u=v`, `u²=b` and `2u+a=0`, impossible. At infinity the homogenized triple is also nonzero. After evaluating at primitive inputs the coefficients are bounded by `O(B^4)`. Each finite root of the corresponding quadratic has primitive height `O(B^4)` by divisibility of numerator and denominator into the nonzero outside coefficients after removing any zero and infinite roots, using Bézout. Translation back costs an ordinary constant. This proves the asserted exponent 4.

If `Q₁−Q₂=mV+T₀` is not in T, then `V∉T`; the x-map for `[m]` has degree `m²` and translation by a fixed `T₀∈T` is projective linear on the x-line. These maps do not depend on P, since the twist preserves x. The homogeneous Nullstellensatz gives `H(V)^{m²}≤C_m H(Q₁−Q₂)`: for two representing integral forms of degree `m²`, express a fixed ordinary integer times each coordinate to a sufficiently large power N as their integral combination with forms of degree `N−m²`. At primitive inputs their gcd thus divides that integer, and taking absolute values on the larger coordinate gives the estimate. With `B=P^D`, the preceding inequalities contradict infinitude of P if `m²>16D`. Choose the least such power of two m, so `m²≤64D`. Each coset can now contribute at most four points, proving (2).

## 3. A quartic exclusion beyond taking one square root

For ordinary signed integers b,k with `k(b²−k)≠0` put

```
 E : Y² = X(X²+4bX+4k).
```

Assume `E(ℚ)` and `Sha(E/ℚ)[2^∞]` are finite. At the hypothetical P, if for some `x∈R`

```
                       P = (x²−b)²−k,
```

then **`x₂=0`, `b≤0` and `k=b²−1`**. Thus even a genuinely moving square shift of this form forces the constant term of the quartic to be 1. This is a fixed-family obstruction, not a way of forcing such a representation of P.

To see it, `a=x²−b` is positive infinite. Apply SECTION §6 to `a²−P=k` (second variable 1): `a₂+1` is an ordinary positive integer since `a+√P>0`. Thus `a₂=d` is an ordinary nonnegative integer; `d²=k+1` since `P₂=1` by QUAD §§3–4. Thus `x₂²=α=b+d` is an ordinary integer, but x₂ need not a priori be rational.

On the cover `t²=P` take the point of E

```
                  X=2(a+t),        Y=2xX.
```

It satisfies the equation since `X²−4aX+4k=0`. On the positive sheet it specializes at 2 to `(2(d+1),4x₂(d+1))`. By §1 this point is torsion (`(0,0)` gives the required rational 2-torsion). Suppose `α≠0`. The point then has nonzero ordinate, and doubling gives abscissa

```
             (X²−4k)²/(4Y²) = 1/α
```

at that specialization. Thus there is a torsion point with this abscissa over the number field `ℚ(√α)` of degree at most two: the original specialized point already has coordinates there and torsion equality descends by injectivity of field extension.

If a prime `q≥5` divides α this is impossible. A point on this integral Weierstrass equation with negative abscissa valuation belongs to the formal group at infinity, which has no torsion in a local field of ramification index `e<q−1` (standard formal logarithm on the maximal ideal; here `e≤2`). This argument does not require good reduction. Hence `α=±2^i 3^j`, with `i,j≥0`. It is a square in `ℤ₂`, so i is even, the sign positive and j even by reduction of the odd part modulo 8. Therefore the point is rational over ℚ. Rational torsion on this integral equation has integral abscissa: at odd primes use the same formal-group argument, at 2 doubling sends points of formal parameter in `2ℤ₂` into `4ℤ₂` where the formal logarithm is injective, so such torsion would be killed by 2, and finite 2-torsion has integral abscissa by the monic cubic. Hence `α=1`. But at abscissa 1 the squared ordinate is `1+4b+4k` odd, so one further doubling has abscissa `(1−4k)²/(4(1+4b+4k))`, not 2-integral. This is the final contradiction. Thus `α=0`, giving the conclusion.

## 4. Checking the ordinary input in one example

Take `b=8152, k=80`. Then `d=9` is allowed by the single near-square test, and `α=8161` is a square in `ℤ₂`. Yet §3 excludes `P=(x²−8152)²−80`. We are **not** claiming that other ordinary tests would all pass. For instance at 257, SECTION §6 itself is restrictive since the unit group modulo 257 has 2-power order.

Here are the ordinary descent details. For `Y²=X(X²+A X+B)` with rational 2-torsion at 0, the standard isogeny descent squareclass map is X (at 0 use B). For the two isogenous curves take

```
                (A,B)=(4b,4k),        (−2b,b²−k)
```

respectively, scaling the usual isogenous model by a square. Each corresponding isogeny Selmer group is bounded by the signed squarefree divisors c of B for which

```
                   w²=c u⁴+A u²v²+(B/c)v⁴
```

is locally soluble everywhere with `(u,v)≠(0,0)`. This is the standard two-isogeny Kummer sequence (map to the classes in `ℚ^×/ℚ^{×2}` that are in the local images everywhere). The displayed test follows by writing `X=c(u/v)²`; classes outside the stated support are excluded locally by even valuation of X away from B when its valuation is nonzero. The two special points also satisfy the test.

The first B is `2^6·5`, the second `2^4·821·5059`. After excluding negative classes by the sign of the right side when all coefficients are negative, exclusion modulo 256 and modulo 821 leaves just `{1,5}` and `{1,821·5059}` respectively. In particular 821 divides `16(b²−k)`, the residual quadratic discriminant of the **first** curve, so it too has bad reduction on this model there. A local solution can be scaled to primitive coordinates and we may divide by the unit coordinate, so both unit charts suffice. Replay the entire finite table (one elementary Python engine):

```
(ulimit -v 450000; timeout 12 uv run --offline --no-project python -B scripts/z111_landing.py)
```

Both curves have just two rational points killed by 2 (discriminants of the residual quadratic factors are nonsquares). For the isogeny `φ:E→E′`, the exact sequence `0→E[φ]→E[2]→E′[φ̂]→0` gives

```
 E′[φ̂](ℚ)/φ E[2](ℚ) ↪ Sel_φ(E/ℚ) → Sel₂(E/ℚ) → Sel_{φ̂}(E′/ℚ),
```

exact at the middle two terms by the usual isogeny Selmer sequence. The first term has size two and both isogeny Selmer groups size at most two. Therefore `|Sel₂(E/ℚ)|≤2`. The rational torsion alone contributes size two modulo doubling by Mordell–Weil, so rank is zero and `Sha(E/ℚ)[2]=0`. This verifies the hypotheses. No rank computation for a moving curve is used.
