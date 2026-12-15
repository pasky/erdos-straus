# What survives base change to weak arithmetic: ideals, units and descent

## 0. Result

Result: For each fixed ordinary number field, base change to a signed U-model preserves its ideal class group and its units modulo every fixed power; as an application U proves Fermat's Last Theorem for each fixed ordinary odd regular prime exponent, including 3. Label: PROVED rel. the inputs below.
Scope: External structure in every U-model; individual arithmetic theorems, not a uniform assertion for variable number fields, primes or degrees. No decision of ES or general nonresidue existence.
Review: cross-model, `data/z110/xreview/REVIEW_UNITS.md`, `REVIEW_UNITS2.md` (coverage there).
Triage: BARRIER-BROAD (logic: arithmetic available in every U-countermodel)
STATUS delta: Logic §2 item 4 — add fixed-field ideal and unit rigidity to the tests for a countermodel. This gives an affirmative answer to Smith's 1993 Question 5.5 as posed (and examples for 5.6); no priority claim, no new ES record.

**Motivation.** The all-squares strategy for an ES countermodel is sensitive to which unit and ideal data in ordinary extensions survive in the model. In particular ordinary unit ambiguity in a congruence is not the same as an arbitrary new unit modulo a power. Compare the balanced norm windows in `notes/z78/IE1_UNITS.md` §6, `notes/z79/IE1_BASE.md` §3, the order transfer in `notes/z110/QUAD.md` and the integral-closure and division-algebra calculation in `notes/z110/BRAUER.md`. Here we need uniform control for **every** ideal and unit and an actual bounded-descent argument. A test of its strength is Smith, NDJFL 34 (1993), Question 5.5 on exponent 3 in IE₁ and Question 5.6 on other odd exponents in IE₂; see the archived `data/z66/ie1/smith1993_NDJFL_quadres_fulltext.md` §§5–6 and `lit_ie1.md`. The ordinary argument in §§3–5 is classical Kummer descent, not a new FLT proof over ℤ. No priority claim or check of later literature.

**Inputs.** `notes/z83/IE1_DECIDER.md` §10 for U and comparison; `notes/z79/IE1_BASE.md` §4 and `notes/z84/IE1_ALGO.md` §4.1 for Bézout, division and fixed-rank Gram LLL in U. We use `notes/z110/HOLZER.md` §1 (pin `5a54c535f`; box principle over the ordered real closure; relative also to Shepherdson, ordinary Minkowski and real closed field transfer) and `notes/z110/BRAUER.md` §7 (pin `03abc1e43`; the integral closure is the tensor product below; relative to the Prüfer integral closure theorem). Classical external number-field facts: class group finiteness; structure of the ordinary prime cyclotomic integer ring, total ramification at the exponent and its roots of unity; the everywhere unramified abelian case of class field theory for an ordinary totally imaginary field. No class field theory over a nonstandard field. These notes all refer to the same signed presentation. No numerical input; replay is by the proof. The two z110 dependencies are on the assembly branch at the cited pins, not in this note's original branch.

| Screen (`FRONTIER.md` §4, `data/z58/screens/`) | Check |
|---|---|
| F1 odd squares | No detection of nonsquare inputs by a local criterion. |
| F2 numerator 8 | No numerator transfer, in particular none to 131, 241 or the C-even line. |
| F3 composites | Descent does not assume external factorization or prime divisors for arbitrary model elements. |
| F4 restricted zeros | No conclusion about a restricted solution count. |

This targets §4.18 of the checklist. The logic implication goes from valid descent to constraints on possible models, not from FLT to ES.

## 1. Standard class group and balancing arbitrary units

Let R be any signed model of U with fraction field F and ordered real closure K. For a fixed ordinary number field L of degree d, write O for its integers, `B=O⊗R`, `E=L⊗F` (tensor products over ℤ and ℚ respectively). As in `BRAUER` §7, E is a field and B is the integral closure of R in E, hence Prüfer. Fix an ordinary integral basis. Use all d embeddings into `K(i)` over F, counting both members of each complex pair, and let N denote the norm to F. Coordinates over R of an element of B with all embedding sizes bounded by ordinary constants are ordinary by inversion of the fixed embedding matrix and discreteness. All size comparisons below with unspecified constants are up to ordinary constants depending only on the fixed number field, choices of basis and any fixed exponents, uniform in the model and in all varying data.

For an integral nonzero finitely generated B-ideal I use its full R-basis determinant `D(I)>0` (absolute value, in R); it contains a nonzero scalar by taking a norm. Such a basis exists by Bézout. The determinant is multiplicative and `D(xB)=|N(x)|`. For multiplicativity one can check determinant ideals after localizing at each maximal of R: the ring above is semilocal, and the localized invertible ideals are principal there, so ordinary multiplication of matrix determinants suffices. Equality of positive generators follows since the only R-units are `±1`.

**Small vectors.** For positive `t_σ∈K`, constant on conjugate pairs with product 1, there is `0≠x∈I` with

```
              |σ(x)| ≤ C D(I)^(1/d) t_σ                       (1)
```

for a fixed ordinary C. Indeed take the matrix of the R-basis in real embedding coordinates (real and imaginary parts for one of each pair), dividing each real component by its t. Its absolute determinant is an ordinary positive constant times `D(I)`. Apply `HOLZER` §1, allowing a factor `√2` on complex sizes. These inequalities are also lower bounds with C replaced by a positive ordinary constant, since `N(x)` is nonzero and `D(I)` divides `|N(x)|`.

**Small-index ideals are ordinary.** For `x` from (1), `J=x I⁻¹` is integral with `D(J)≤C^d`. Thus `D(J)` is an ordinary positive integer and by adjugates `D(J)B⊆J`. But `B/mB=O/mO` for ordinary `m>0` by integer remainders. So J is the extension of an ordinary ideal. Every invertible fractional ideal class over B is therefore an extension of an ordinary one (scale into B, take I as above, and invert the class of J).

**Unit balancing.** For *any* such t there is `u∈B^×` with `|σ(u)|` between positive ordinary constant multiples of `t_σ`, with constants independent of t. Indeed take `h≥1` annihilating the ordinary class group and apply (1) with `I=B` and target `t_σ^(1/h)`. Then `xB` is the extension of an ordinary ideal of bounded index. There are only finitely many possibilities by the preceding quotient argument. Choose, for each, an ordinary generator δ of its h-th power. Now `u=x^h/δ` works. This does not assume that x itself is a unit or that its ordinary ideal is principal.

**Exact rigidity.** Extension induces isomorphisms

```
          Cl(O)  →  Pic(B),         O^×/(O^×)^k  →  B^×/(B^×)^k      (2)
```

for every fixed ordinary `k≥1`. For the first injectivity test take an ordinary integral ideal whose extension is `xB`. The absolute norm of x is its ordinary index, by using an ordinary integral basis of the ideal. Multiply x by a unit with target `|N(x)|^(1/d)/|σ(x)|`. Then the new generator is ordinary, and contracting its ideal gives the original ordinary ideal (reduce modulo a common ordinary nonzero index multiple). For units, given ε in B take a unit u with targets `|σ(ε)|^(1/k)`. Then `ε/u^k` and its inverse are ordinarily bounded in every embedding, hence ordinary. Conversely an ordinary unit which is a k-th power upstairs has an ordinarily bounded k-th root there, necessarily ordinary. This proves (2).

**Bounded-descent use.** For a nonzero pair x,y in B (at least one nonzero) one can multiply both by a single unit v so that at every embedding

```
       max(|σ(vx)|,|σ(vy)|) ≤ C' (∏_τ max(|τ(x)|,|τ(y)|))^(1/d),
```

by taking the ratio on the right without `C'` to the corresponding maximum on the left before multiplication as targets. No field logarithm, nonstandard exponent or fundamental unit search is used.

## 2. Two power-extraction lemmas

From here let l be a fixed ordinary odd prime **regular in the sense** `l∤|Cl(ℤ[ζ])|` for a primitive l-th root ζ. Use §1 with `L=ℚ(ζ)`, `O=ℤ[ζ]`, `d=l−1`, `λ=1−ζ`. Then `lB=λ^(l−1) B`, `N(λ)=l`, and `B/λB=𝔽_l` by the ordinary statements and tensor product. Write bars for complex conjugation on this field extended over F. It acts as ordinary conjugation in every embedding.

**Coprime products.** If nonzero pairwise comaximal `b_j∈B` (a fixed finite list) have product a unit times `t^l`, then each `b_j=u_j w_j^l`, `u_j∈B^×`. In fact `(b_j,t)^l=b_j B` as ideals: locally either `b_j` is a unit or all other factors are, in which case `b_j` is associated to `t^l`. Apply (2), since the ideal class has order dividing l. Also `t` is associated to `∏ w_j` by localization (the same alternatives for `(b_j,t)`), or by normality and equality of l-th powers of principal ideals.

**Primary units (Kummer's lemma).** If `ε∈B^×` and `ε≡v^l mod λ^l` for `v∈B`, then ε is an l-th power of a B-unit. Write `ε=ε₀ u^l` with `ε₀∈O^×` by (2). The congruence for `ε₀` holds already in O with some ordinary representative w of `v/u mod λ^l` by the ordinary quotient property. For clarity, the ordinary Kummer argument is as follows. Adjoining an l-th root of `ε₀` gives a cyclic extension of L of degree 1 or l, unramified away from λ by the unit condition. It is also unramified at λ: the monic polynomial

```
                 ((w+λX)^l−ε₀)/λ^l
```

has integral coefficients and unit constant derivative modulo λ, by `lB=λ^(l−1)B` already over O and w prime to λ. It gives the same extension in the nontrivial case. Thus the extension is trivial by ordinary unramified abelian class field theory and regularity. Its root is a unit. This proves the primary-unit assertion over B. Observe also that for any `v∈B` with reduction `c∈{0,…,l−1}` modulo λ we have `v^l≡c^l mod λ^l` by binomial expansion.

## 3. First case of the Fermat equation

Suppose `x^l+y^l+z^l=0` for nonzero signed ring elements. Remove their common gcd. The remaining elements are pairwise coprime: a common divisor of two has its l-th power dividing the l-th power of the third and so divides that element by normality. Coprimality persists in B. Suppose none is divisible by l in R, equivalently none by λ in B. For `l=3` nonzero cubes of units mod 9 are `±1`, impossible in a sum of three. Assume `l≥5`.

The factors `x+ζ^j y`, `0≤j<l`, with product `(−z)^l`, are pairwise comaximal. A common maximal would contain either x and y or λ, by subtraction, since the nonzero root differences are λ times units. The latter is impossible by the product. Thus `x+ζy=u w^l` by §2. The unit `u/ū` has absolute value 1 at every embedding, hence is ordinary. It is a root of unity by the ordinary Kronecker theorem and equals `ζ^r` for some r since it is `1 mod λ` (conjugation is trivial on `B/λB`; the ordinary roots are `±ζ^r`). Conjugating and using `w^l≡w̄^l mod λ^l` with w a unit modulo λ gives

```
                     x+ζ y ≡ ζ^r(x+ζ⁻¹ y) mod lB.
```

The sole linear relation on `1,ζ,…,ζ^(l−1)` over `R/lR` is the sum of all l terms. At most four exponents occur here, so all coefficients agree term by term. The sets `{0,1}` and `{r,r−1}` modulo l must agree, forcing `r=1`, hence `x≡y mod l`. Permuting gives `x≡y≡z mod l`, impossible: `0=x^l+y^l+z^l≡3x mod l` by ordinary Fermat in `𝔽_l`, yet `l≥5` and `x≢0 mod l`.

## 4. Second case: one actual shortening

Work more generally in B with nonzero comaximal x,y, neither divisible by λ, a unit ε and

```
                   x^l+y^l=ε z^l,     z≠0,   λ|z.              (3)
```

This includes the remaining case of §3 after permutation. We will preserve (3), **strictly decrease** `|N(z)|`, and control

```
                 H(x,y)=N(x x̄ + y ȳ)=∏_σ (|σ(x)|²+|σ(y)|²).
```

In particular H is a positive integral polynomial value; no height logarithm or list of powers has to be encoded.

Each `x+ζ^j y` is zero modulo λ. Exactly one is zero modulo `λ²`: after division by λ the pairwise differences are units modulo λ, and there are l classes. Rotate y by a power of ζ to put this index at zero; H is unchanged. Set

```
               B_j=(x+ζ^j y)/λ,          ∏ B_j=ε (z/λ)^l.
```

The `B_j` are pairwise comaximal by subtraction (their differences are units times y, and a common maximal would also contain x). They are all nonzero. Write `B_j=u_j w_j^l` as in §2. Then `λ|w_0`, `λ∤w_j` for `j≠0`, the w's are pairwise comaximal and

```
                     1 ≤ |N(w_0)| ≤ |N(z)|/l.
```

Use `B_1+ζ B_{−1}=(1+ζ)B_0`. Divide by `u_1`. The coefficient `η=ζ u_{−1}/u_1` satisfies `η≡−(w_1/w_{−1})^l mod λ^l`, where the quotient is taken in the residue ring (a unit modulo λ is invertible modulo `λ^l`). Since l is odd, §2 gives `η=θ^l` for a unit θ. Thus take

```
          x'=w_1,     y'=θ w_{−1},     z'=w_0,     ε'=(1+ζ)u_0/u_1.
```

Here `1+ζ` is a unit by its ordinary norm. These satisfy (3). Moreover `|σ(x')|^l=|σ(B_1)|/|σ(u_1)|` and `|σ(y')|^l=|σ(B_{−1})|/|σ(u_1)|`. Since `|σ(x+ζ^j y)|²≤2(|σ(x)|²+|σ(y)|²)`, multiplication over embeddings yields

```
                    H(x',y')^l ≤ (2^(l+1))^d H(x,y)/l².       (4)
```

Both `|N(u_1)|=1` and `|N(λ)|=l` were used. This pair-height control matters: a norm bound on z alone does not bound the coordinates in (3).

## 5. Bounded states, not infinite descent in a non-well-order

Take integral parameters `D≥1`, `T≥(2^(l+1))^d`. At any state with `H≤T`, `|N(z)|≤D` one may multiply x,y by a common unit and independently multiply z by a unit, absorbing the ratio of l-th powers into ε. By §1 we can then assume

```
            |σ(x)|, |σ(y)| ≤ C' T^(1/(2d)),      |σ(z)| ≤ C' D^(1/d)
```

at every embedding; H and `|N(z)|` do not change. These bounds imply `|σ(z)| ≥ (C' D^(1/d))^(1−d)` by `|N(z)|≥1`. Equation (3) therefore bounds every `|σ(ε)|` by an ordinary polynomial in `T+D`, and also its inverse by taking the product at the other embeddings. The fixed inverse embedding matrix gives ordinary polynomial coordinate bounds for all four elements and the inverse of ε. A Bézout witness `ax+by=1` in B can also be compressed: reduce a in the integral basis modulo the positive scalar `|N(y)|` (a multiple of y in B); then `b=(1−ax)/y` is integral with polynomially bounded coefficients by the adjugate formula. The condition `λ|z` has the same easy bound for its quotient. Nondivisibility at λ can be certified by an ordinary nonzero residue and the quotient, again polynomially bounded. Thus **one fixed** polynomial box in `D+T` suffices for every normalized state and its certificates.

Use the bounded-existential theorem rule of U. Supply an initial certified state (3) with the bounds `|N(z)|≤D`, `H≤T`, and open validity checks on all coefficients, including the witnesses just described. Invalid input has an open exit. Explicitly let `Valid(D,T,s₀)` check `D≥1`, `T≥(2^(l+1))^d`, all identities, nonzero tests and certificates in the supplied state `s₀`, `|N(z₀)|≤D` and `H(x₀,y₀)≤T`. It is open, including the coefficientwise tests for the inverse and the Bézout row. Let `W(s)` denote the same open state tests (3) and certificates, without D,T or their bounds. At level `j≥0` the induction predicate is

```
  ¬Valid(D,T,s₀)  or  ∃s in Box(D,T) [ W(s) ∧ |N(z)|+j≤D ∧ H(x,y)≤T ].
```

The box bounds absolute values of all integral basis coordinates including the certificates by `C(1+D+T)^e`, for ordinary integers C,e chosen once by the preceding estimates for l. Sign splitting gives the bounded-existential syntax over nonnegatives. The base holds by normalization. The successor is a consequence of U by completeness: in **every** such model, for every j and every valid state in that box, §4 supplies a shortened solution, (4) keeps H at most T, and §1 rebalances it. This is a theorem with the validity guard, not induction under a new axiom. All state formulas use the fixed integral ring table, not a varying number field. At `j=D` there can be no such state. Thus no valid initial data exist. Any solution of (3) could have furnished these by taking D and T large enough. This completes the proof.

**Extent.** For each fixed ordinary regular odd prime l we have the universal exclusion in U, hence in IE₁ and IE₂; also for each ordinary positive multiple of l by substitution. For 3, regularity follows already from norm Euclideanity of ordinary Eisenstein integers. Nothing here applies the theorem rule at a variable rank. In particular the ideal and unit conclusions do not say that the class groups of fields with discriminant depending on a proposed ES-counterexample prime are controlled. It is this moving-field step, rather than ordinary unit denominators, that remains problematic.
