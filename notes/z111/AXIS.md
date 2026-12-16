# What a horizontal divisor of a Pell unit must acquire

## 0. Result

Result: In a signed U-model, at **every nonzero prime ideal** whose residual fraction field has no new square roots of rational constants, reduction is injective on the positive norm-one Pell group of each fixed squarefree `d>1`. For `d=2`, at an ideal not contained in `(2)` it suffices to exclude `√−1,√2,√−2`.
Label: PROVED rel. z75 Pell windows and z83 conservation; the geometric application is conditional on the listed chart properties in §3, using ordinary algebraic geometry.
Scope: This bars a class of generic-torus approaches even with no rational anchor; it does not bar a field with missing genus data or decide ES or IE₁. The prime ideal need not be principal or maximal. In the general assertion require characteristic zero; (1) is an unconditional odd-modulus statement.
Review: cross-model, `data/z111/xreview/REVIEW_AXIS.md` (coverage there).
Triage: BARRIER-SCOPED (logic: preserving geometric identity branches)
STATUS delta: none; merge with the Pell screen.

**Inputs.** U as in z83 `IE1_DECIDER.md` §10; z79 `IE1_BASE.md` §§4,8 for Bézout and (Sep); z75 `IE1_ES.md` §2 for Pell windows and the ordinary cyclicity theorem for positive norm-one units in a real quadratic order. The proof is on paper. This is a second use of filtered halving, after `notes/z111/PELL.md` §§1–3. Unlike that test, this one does **not** require a map to a small field; it matters what constants survive along a divisor. The algebraic argument below is self-contained relative to the main inputs; the last section is an application to an architecture, not an input from it. No priority claim.

| Screen (`FRONTIER.md` §4 and `data/z58/screens/`) | Application |
|---|---|
| F1 odd squares | The theorem is about Pell solutions and their reduction; no assertion of a sign or ES on every integer. |
| F2 numerator 8 | No positive solution law for any numerator. |
| F3 composite zeros | A factorization certificate, not a prime-field dichotomy, is given on composite moduli. |
| F4 restricted zeros | No assertion about a restricted solution menu, or even that an arbitrary prime divides a Pell ordinate. |

## 1. The filter

Write R for the ring. Suppose `X,Y>0`, `X²−2Y²=1`. For **any** positive odd `m|Y`, one can write

```
              m = a b c,       (a,b)=(a,c)=(b,c)=1,
      −1 square mod a,     2 square mod b,     −2 square mod c.           (1)
```

This is the actual full-modulus statement: each of the three roots is a ring element with a congruence witness, including for nonstandard moduli. The test at 1 is empty. Over ℤ this conclusion holds for *all* positive odd m by the cyclic group of the prime field units, lifting and CRT. The point here is its proof in weak arithmetic for this family.

First prove in IE₁. Use `LE₁` with parameters (Wilmers' least-number principle for the bounded existential class as in z83 `IE1_DECIDER.md` §4) to minimize B among positive solutions `A²−2B²=1`, `A≤X, B≤Y`, for which

```
          m=e c,     (e,c)=1,      e|B,      −2 square mod c.           (2)
```

This is a bounded existential test with reduced roots and Bézout rows, starting at `B=Y,c=1`. If `4|B` the unit `A+B√2` has an integral positive norm-one square root `A′+B′√2`. Indeed every positive norm-one unit is `ε^j` times a square for `j=0,1`, `ε=3+2√2`, by the Pell window (§2 below). Squares have second coordinate `0 mod 4` and ε times squares `2 mod 4`. Now `B=2A′B′`, with `A′,B′` coprime. Split `e=e₁e₂` with `e₁|A′`, `e₂|B′` by taking `e₁=(e,A′)` (e is odd). Then `(2B′)²≡−2 mod e₁`. Combine this root with the old one modulo c by CRT. Thus `e₂,c e₁` work for the strictly smaller B′, a contradiction.

At the minimum `B≡2 (4)` (always B even). The positive integers `(A−1)/2` and `(A+1)/2` are coprime and their product is twice a square. Modulo 8, `A≡3`: write the unit as ε times a square and use the facts that the scalar part of a square is `1 mod 8` and its ordinate is divisible by 4. Thus `(A−1)/2` is odd, and

```
               (A−1)/2=u²,         (A+1)/4=v²,        B=2uv.
```

Here the coprime factors of `(B/2)²` are squares by Bézout: localize at each maximal and use the gcd of either factor with `B/2` as its square root up to a unit, then positivity fixes the global unit. Split `e=ab`, `a|v`, `b|u` as before. Since `u²=2v²−1`, we have `u²≡−1 mod a` and `(2v)²≡2 mod b`. This proves (1). Its universal closure with the open input guard (including a witness for `m|Y`) and polynomial witness bounds is `∀E₁`, so transfers to U. Nothing requires induction with a prime predicate or a root-nonexistence test.

**From odd divisors to ideals.** Let J be a prime ideal not contained in `(2)`. If `Y∈J`, take positive odd `q∈J` and apply (Sep) to Y with switches `p=2` and q. The factor prime to q is outside J, so the odd factor m belongs to J. Then (1) gives a root of one of `−1,2,−2` in `Frac(R/J)`. We make **no** such inference from (1) at a prime properly below `(2)`. In particular a map to `ℤ₂` itself need not detect the Pell group in this way.

## 2. Other real quadratic orders

Fix ordinary squarefree `d>1` and let `ε=a+b√d` with positive a,b generate the ordinary positive norm-one group in `ℤ[√d]`. Use the formal quadratic algebra over R. The group consists of `γ=X+Y√d`, `X>0`, `X²−dY²=1`; for descending nonidentity elements invert if necessary to take `Y>0`. Every such group element is a square or ε times a square in this group: take a Pell unit within bounded ordinary factors of `√γ` in the positive embedding by the z75 window at its integer part (invert first if needed). The ratio of γ to the square of this unit and its inverse are ordinarily bounded, hence it has ordinary coefficients. Absorb the even ordinary exponent. This is the fixed-power argument of z111 `PELL.md` §1 with the same proof at d.

**Search.** With `m|Y`, m positive and prime to `2d`, U supplies positive A,B, with `A≤X,B≤Y`, for which

```
    A+B√d=ε (s+t√d)²,    s²−dt²=1,   s>0,     m=e c,
    (e,c)=1,      e|B,       −d square mod c.                         (3)
```

Indeed minimize B in IE₁ exactly as in §1 with `A²−dB²=1` in place of its previous equation and omitting the displayed square-times-ε requirement. If the unit is a square, halve and put the `A′` part of e into c, using `(dB′)²≡−d mod A′`. The other case therefore holds. All output witnesses have fixed polynomial bounds: the sizes of the two evaluations of the square in (3) are bounded by ordinary multiples of `1+X`, hence so are its root's coefficients. Thus (3) transfers by `∀E₁` conservation.

**Field consequence.** Suppose `J≠0` is prime, `F=Frac(R/J)` has characteristic zero and contains no square root of an ordinary rational nonsquare. First J lies under **no** ordinary prime `(ℓ)`. To see this take positive `h∈J`. For every fixed prime ℓ, U supplies positive `uv=h`, `ℓ∤v` and a solution to `x+ℓx²≡ℓ mod u`. Start with `u=1,x=0`, and while `ℓ|v` lift by replacing x by `x+u z`, choosing `0≤z<ℓ` by the residue of `(ℓ−x−ℓx²)/u`, and u by `ℓu`. Use the maximum u with this certificate in IE₁ and transfer the terminal assertion, as above (also the special case of the retained-cofactor lift of z111 GHOST §15). If `J⊆(ℓ)` then `v∉J`, hence `u∈J`. This gives `√(1+4ℓ²)` in F, impossible since the radicand lies strictly between consecutive squares.

If `Y∈J`, choose a positive `q∈J` coprime to `2d` by ordinary CRT (take a linear combination of elements of J avoiding the individual primes). Apply (Sep) as before to obtain m as in (3) belonging to J. If c lies in J then F contains `√−d`. Otherwise `B∈J`, and `A=±1` in F. Thus ε or `−ε` is the square of a norm-one element in `F[√d]`. Comparing the scalar coefficient and norm, this would make one of

```
                      2(1+a),       2(1−a)
```

a square in F. The second is negative. The first is not a rational square either: otherwise `s₀=√((1+a)/2)` would be a positive integer (an odd numerator over 2 is not a rational square), and `t₀=b/(2s₀)` would satisfy `d t₀²=s₀²−1`. Thus `t₀` is integral by squarefreeness of d, yielding a positive integral norm-one square root of the fundamental unit, impossible. This proves that **no** nontrivial positive norm-one unit has ordinate in J. Apply it to a ratio to get injectivity; in fact even coincidence up to sign after reduction is excluded for distinct elements. The same ratio argument proves the `d=2` special statement of §0 from (1). ∎

## 3. Generic tori cannot keep the identity divisor

Here is the concrete consequence for a construction with **no** rational mark. Suppose D is a localization of R containing a field K of characteristic zero in which ordinary rational nonsquares stay nonsquare. If there is a geometrically integral divisor over K on which a nontrivial positive norm-one arithmetic Pell unit specializes to the identity, and this divisor has a compatible generic continuation with residue field regular over K at the union, the contraction of the corresponding prime to R violates §2. Indeed the contraction contains the nonzero ordinate and its residue embeds into that regular extension of K. No compatible K-point, no principal prime element at the limit and no order on the residue field is required.

More explicitly one can test the following setting (the constant `d=2` norm torus of `notes/z111/GHOST.md` §§23–29, model 5, is the intended example). Take a directed union of finite affine charts over a field K as above. At one stage take a product with the norm-one torus and arithmetic coordinates `w₁=X+Y√2`, `Y≠0`. Require that the coordinate functions become integral over the arithmetic ring in the sense `X,Y∈R` and that X is positive for its ordering. Permit a tower of power covers `w_{N′}^{N′/N}=w_N`, each on that same product. At each such level the **identity** `w_N=1` is one geometrically integral divisor over the old geometrically integral chart: a K-rational point of the smooth curve factor times the chart. These choices are compatible. They leave the initial ordinate zero, not the initial function identically zero on the whole chart.

The obstruction persists if the other transitions are open restrictions retaining the generic point of the chosen divisor, or are smooth with nonempty geometrically integral fibres over its generic point (including independent products with tori or torsors under connected linear groups in characteristic zero). For such a pullback take the closure of the generic fibre over the divisor; it is a geometrically integral divisor, by smoothness at the generic point, the dimension formula and geometric integrality at the two steps. The inverse images of identity at earlier power levels may have other components: keep the identity component at the new level, **not** the whole inverse image. The test applies when all levels of this one tower are included before doing the other operations over it, by taking a diagonal cofinal system with the independent smooth operations pulled back along the tower. Row maps omitting loci of codimension at least two keep the generic point. Geometrically integral charts and chosen divisors also persist under enlargement of K. On this diagonal the primes contract compatibly by dominance; their union is prime and its residue is regular over the scalar union since each algebraic equation with its coefficients and candidate root occurs at a finite level. Hence merely repairing the adelic angles for the missing scalar Pell windows while keeping this geometry **cannot** give U. This is a separate obstruction from a failed window.

In the cited architecture the ingredients for this application are the products in §§24–27 (with `d=2` supplied at the initial torus completion), row maps retaining the generic point and connected-group torsors, including (10) with a separate copy of the torus at each power level, and the true-arithmetic scalar field `K=Frac B` (ordinary rational nonsquares remain nonsquare by transfer). Flatness alone would not ensure the required geometric integrality. In fact if the stated `(Sep)` and full cofactor lift DL⁺ hold in this construction, then **(1) itself fails**: the containment `J⊆(2)` is excluded by DL⁺ as in §2, so (Sep) provides an odd divisor of Y in J, and a certificate (1) there would give a forbidden root. The conclusion about that architecture needs only the indicated chart properties, not its other asserted model properties. A repair must destroy this compatible regular branch, e.g. by introducing constants in the fibre or removing the divisor. It would still have to meet all other U-tests.
