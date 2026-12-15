# RISE — constructive lane: ES over U needs the *existence* half of reciprocity

## 0. Checkpoint

```
Result: No constructive proof of ES and no decision. Every constructive route tried stops at one missing principle: U has the exclusion half of quadratic reciprocity (K) but no way to produce a nonresidue, a root of −1, or a class with prescribed local invariants. Positive content: (i) the first-side search Γ′ of z108 COMPLEX §2.1–2.2 is unprovable in U iff some U-model has a prime ≡1 (4) missing the genus data (G), and this follows from any prime ≡1 (4) whose residue field F has F^×=(F^×)²∪−(F^×)²; besides all-squares this allows Euclidean residue fields and an automorphism-twist shape; (ii) for a prime P≡1 (4), "−1 is a nonsquare mod P" is exactly single ramification of the indefinite quaternion algebra (−1,P) with an explicit R-order of reduced discriminant P, so a U-proof that single ramification is impossible would prove the first supplement in U and kill the two new shapes, and conversely.
Label: §1 PROVED (ℕ part rel. z108 COMPLEX §2.2 and Pollack Thm 1 as cited there; flat exits in IOpen). §2 PROVED rel. z108 COMPLEX §§2–2.1 as quoted in z109 MODEL §5, z109 MODEL §§3,4,6 (K), z83 IE1_DECIDER §10, completeness. §3 Lemma PROVED rel. Euclidean division in R[i] over U (z79 IE1_BASE §4 pattern); the ℕ identification is a sketch (Assessment). §4 Assessment with one CERTIFIED null (parity census; one engine plus the reviewer's independent recount). §5 Assessment.
Scope: Signed models of U. No U-model with the stated properties is constructed; no U-proof of Γ′ or of the supplement is given; no complexity lower bound. §2 enlarges an existing target and is partly a reformulation of z108/z109; §3 is an interface statement, not a theorem that single ramification occurs or is excluded. Nothing about ES in ℕ.
Review: cross-model, data/z110/xreview/REVIEW_RISE.md (coverage per report).
Triage: TARGET (proposed refinement of the logic target, §§2–3); §4 NULL / METHOD-CX.
STATUS delta: §2 item 4, after "a U-model with every unit square at one odd prime would refute IE₁ provability of ES" add: "more generally any U-model with a prime P≡1 (4) missing (G), e.g. residue field F with F^×=(F^×)²∪−(F^×)² (`notes/z110/RISE.md` §2); the case −1∉(F^×)² is single ramification of (−1,P) (§3)". No other change.
```

Inputs at main `8167c131b`: `notes/z108/COMPLEX.md` §§1–2.2, 7, 9 (decoder with `t≤3n/4`, `d≤2n`; the first-side search and its truth at ordinary primes; the bit-PLS remark); `notes/z109/MODEL.md` §§1,3–6; `notes/z105/CLOSURE.md` §§19–24; `notes/z83/IE1_DECIDER.md` §10. z110 pins quoted for orientation only, not audited by me: QUAD `b237acdd2`, BRAUER `0ca00ac35`, HOLZER `467966872`. No priority claim anywhere; the search Γ′, its truth, its polynomial-time solvability under GRH and the bit-PLS consequence of a U-proof are all in COMPLEX §§2.2,7.

| Screen (`data/z58/screens`) | Application |
|---|---|
| F1 odd squares | Γ′ has a factor exit, and a perfect square has no (G) (COMPLEX §2.1: `J(t,n)=−1`). Nothing here derives a solution or a certificate from a square-blind step; §4 route R records that every root available without search belongs to a residue. |
| F2 numerator 8 | No solution of any numerator is produced. (G) uses the window `n+d=4tu`. Nothing at 131, 241 or on the C-even line. |
| F3 composites | Γ′ exits on any proper factorization; no `(★)` claim at the listed composites. |
| F4 restricted primes | No restricted count is used. (G) holds at every ordinary nonsquare `n≡1 (4)`, including the 14 `(★)` zeros; that is not an ES statement (z108 §9: (GT) without eventual ES). |

`FRONTIER` §4 preflight: 1–3 as above; 4,8–10 a genus certificate is not a tied divisor; 5–7,16 no averages; 18 this is the logic screen. Replay (sanity only; the proofs are not computational):

```
ulimit -v 3000000; timeout 900 uv run --offline --no-project python scripts/z110_rise_gamma.py 4000 4000    # data/z110/rise/gamma_lt4000.txt
ulimit -v 3000000; timeout 900 uv run --offline --no-project python scripts/z110_rise_parity.py 3000        # data/z110/rise/parity_lt3000.txt
```

## 1. The search

**(G) at n** (MODEL §1): positive `d,t,u` and `r`, with `n,d` odd, `n+d=4tu`, `(d,t)=1` (Bézout row), `r²≡−t (d)` (quotient). **(G)_b** adds the cutoffs `d≤2n`, `0≤r<d` (then `t,u≤3n/4`); these are the cutoffs the decoder meets (COMPLEX §2.1).

**Γ′** (the first-side search of COMPLEX §2.1–2.2 as one sentence): for every `n>1`, `n≡1 (4)`, either `n=ab` with `1<a,b<n` or `(G)_b` holds at n. It is `∀E₁`.

**Facts (ℕ; COMPLEX §§1–2.2, restated).** If `n≡1 (4)` and (G) holds then the Jacobi symbol `(t/n)=−1`; so a square has no (G). Every ordinary prime `p≡1 (4)` has `(G)_b` with `d<p` (Pollack Thm 1 and reciprocity, COMPLEX §9 "Genus"). Hence Γ′ is true. The script checks the first two statements for `n<4000` (`d≤27` always suffices there) and verifies an independent recipe at the 269 primes: a prime `ℓ≡3 (4)` with `(ℓ/p)=−1`, `ρ²≡−p (ℓ)`, `r≡ρ/2`, `ℓ=4s−1`, `d=(p+4r²)/ℓ`, `t=ds−r²`, `u=1`.

**Proposition 1.1 (flat exits; IOpen).** For each ordinary odd prime ℓ, IOpen proves Γ′ on `{n≡1 (4) : n is a nonresidue mod ℓ}` and on `n≡5 (8)`.
First split off the finitely many cases in which an ordinary prime `q≤ℓ` divides n (factor exit, or n is the numeral q). Otherwise, for `ℓ≡3 (4)` use the recipe with this ℓ: `0<r<ℓ` depends only on `n mod ℓ`, `d=(n+4r²)/ℓ≤2n`, and `(d,r)=1` because a common prime would be an ordinary prime `<ℓ` dividing n; the Bézout row for `(d,t)=(d,r²)` comes from `d mod r²`. For `ℓ≡1 (4)` take `t=ℓ` and an ordinary prime `d₀≡−n (4ℓ)` chosen by the class of n; `(−ℓ/d₀)=−(d₀/ℓ)=−(n/ℓ)=1`, so `(d₀,ℓ,(n+d₀)/4ℓ,r₀)` is `(G)_b`. For `n≡5 (8)`: `(3,2,(n+3)/8,1)`. Only divisions by ordinary numbers occur.
So Γ′ has content only at **infinite pseudosquares**: `n≡1 (8)` that are nonzero squares modulo every ordinary odd prime. There t is a Jacobi nonresidue of n, so no component of a certificate can be an ordinary function of n.

## 2. Which models would decide it

**Theorem 2.1.** (a) `U⊢ES ⇒ U⊢Γ′`, and `IE₁`, `IE₁⁻`, U agree on Γ′. (b) `U⊬Γ′` iff some signed model of U has a prime `P≡1 (4)` at which `(G)_b` fails. (c) This holds in particular if some signed model R of U has a prime `P≡1 (4)` whose residue field `F=R/PR` satisfies

```
                 F^× = (F^×)² ∪ −(F^×)².                                   (E)
```

Each of (b), (c) gives `IE₁⊬ES`.
*Proof.* (a) MODEL §5 (COMPLEX §2.1): in U an ES answer at odd `n>1`, `n≡1 (4)` yields a proper factor or `(G)_b`; Γ′ is `∀E₁`; z83 §10. (b) Completeness; an element without proper factorization is prime by Bézout. (c) K (MODEL §§3,6): (G) at P makes `t` and `−t` both nonsquares modulo P, for the same unit t; under (E) there is no (G) of any size. ∎

`¬(G)_b` at P is a universal condition, and all-squares (COMPLEX §3, MODEL §5) is the case `−1∈(F^×)²` of (E). The case `−1∉(F^×)²` splits into exactly two subcases (if every `a²+b²`, `(a,b)≠0`, is a nonzero square then sums of squares are squares and F is Euclidean; otherwise some `a²+b²=−c²≠0`); I did not find it in the repository.

* **(E₁) F not formally real** (like `𝔽_q`, `q≡3 (4)`: two squareclasses, `−1` a sum of two squares). Then P is a sum of four squares by the Hurwitz descent, not of two.
* **(E₂) F Euclidean** (formally real, every element or its negative a square; e.g. real closed). Then no nontrivial sum of squares is divisible by P and Lagrange fails at P. What would force `−1` into a sum of two squares modulo P is exactly `L₃(P)`: `P∣x²+y²+1`; in ℕ this is pigeonhole or Chevalley–Warning, and I know no proof from Bézout, LLL, exact Minkowski or Legendre–Holzer, all of which need a root modulo P as input.
* In both subcases the z110 QUAD cyclotomic exclusion is silent at P when F is formally real (no homomorphism from an order of a totally imaginary field), and for (E₁) it only says that `Φ_m` has no root unless `P≡1 (m)`.

**Proposition 2.2 (twist; PROVED rel. MODEL §§4,6).** Let `(R,≤)⊨U`, σ a ring automorphism of R, `Q>0` a prime with `Q≡3 (4)`, and suppose `P:=−σ(Q)>0`. Then P is a prime, `P≡1 (4)`, and `−1` is a nonsquare modulo P. If `R/QR` has exactly two squareclasses, (E) holds at P and `ES(P)` fails in `(R,≤)`.
*Proof.* σ fixes ℤ, so `P−1=−4σ((Q+1)/4)`; `PR=σ(QR)` and `R/PR≅R/QR`. U proves that `−1` is a nonsquare modulo a positive `Q≡3 (4)` (MODEL §4, binary step); this is a statement about the ring `R/QR`. ∎
Such an R has an order that is not ring-definable; in particular not every positive element is a sum of four squares. **No such R is constructed.**

## 3. The missing half, in one algebra

**Lemma 3.1 (U).** Let `R⊨U`, F its fraction field, `P≡1 (4)` a positive prime, and `A=(−1,P)_F` with `i²=−1`, `j²=P`, `ij=−ji`. Put `β=(1+j)/2`. Then `O=R⊕Ri⊕Rβ⊕Riβ` is an R-order (`β²=β+(P−1)/4`, `βi=i−iβ`, `(iβ)²=(P−1)/4`), its reduced-trace Gram matrix is block diagonal with blocks `[[2,1],[1,(P+1)/2]]` and `[[−2,−1],[−1,(P−1)/2]]` of determinants `P` and `−P`, so O is Azumaya over `R[1/P]`; A splits over the real closure of F since `P>0`; and

```
   A is a division algebra  ⇔  P is prime in R[i]  ⇔  −1 is a nonsquare modulo P.
```

*Proof.* The identities are direct. `R[i]` is norm-Euclidean by rounding with integer division, so it is Bézout by the same descent as for R. If `−1` is a nonsquare, `R[i]/P` is a field. An isotropic vector of the norm form is `N(α)=P·N(γ)` with `α,γ∈R[i]` not both zero and, by Bézout, coprime; then `P∣αᾱ` gives `P∣α`, hence `P∣N(γ)`, `P∣γ`, a contradiction. If `s²≡−1 (P)`, let `π=gcd(P,s+i)` in `R[i]`. Then `N(π)` divides `P²`, so it is `1`, `P` or `P²` (P is prime in R). `N(π)=P²` would give `P∣s+i`; `N(π)=1` would give `1=aP+b(s+i)`, hence `s−i∈(P,s²+1)=(P)`. Both are false, so `N(π)=P·N(1)` is an isotropic vector. ∎

So for a prime `P≡1 (4)` of a U-model: **`−1∉(F^×)²` iff the indefinite algebra `(−1,P)` is ramified at P and nowhere else.** Consequences.

* If U proves that an indefinite quaternion algebra with an order of prime reduced discriminant splits (no single ramification), then U proves the first supplement `S₄`: every prime `≡1 (4)` divides some `x²+1`. Then (E₁), (E₂) and the twist are impossible, and only all-squares remains among the shapes of §2. Conversely each of (E₁), (E₂), twist is a single-ramification model.
* The same reading of Γ′ in ℕ (sketch): (G) at p with `φ=[d,2r',e]` of determinant `up`, `d≡−p (4u)`, makes the positive ternary form `⟨p⟩⊥φ` anisotropic at p (this is K) and, by the product formula, at no other finite prime, i.e. it presents the definite algebra ramified at `{p,∞}`; conversely such a presentation needs a nonresidue. Thus Γ′ is the statement "the class with invariants at `{P,∞}` exists", `S₄` is "the class with invariant at `{P}` alone does not". U has the exclusions K and `Br(R)=0` (BRAUER); both displayed statements are the other half of the reciprocity sequence, which in ℕ comes from Dirichlet's theorem, from `|Cl/Cl²|=|Cl[2]|`, or from the value `−P` of the Gauss sum of the anisotropic plane.
* Why unimodular rigidity does not see it (checked on the obvious candidates only): gluing the norm lattice of O with `⟨P,P⟩` or `⟨−P,−P⟩` along `F²` uses no property of `x²+y²` modulo P, exists for every P, and gives `I_{4,2}` or `I_{2,2}`; the hypothesis `−1∉(F^×)²` never enters a characteristic-vector computation. A contradiction would have to manufacture an object of **ordinary** discriminant from inertness of P in `R[i]`; I found none.

## 4. Constructive routes tried, and the step where each stops

A U-proof is a landscape (CLOSURE §24) all of whose unit-neighbour local minima read witnesses; global minima are free, the content is the absence of spurious local minima. (Reviewer's correction to my first live note: the tube `|∂_iP|≤½∂_i²P` describes local minima only at interior coordinates of separately quadratic energies.)

| route | test | where it stops |
|---|---|---|
| P. Parity/involution: a finite set of odd size whose second involution fixes ES solutions | exact census of unordered solutions `f=f_I+f_II` at the 46 primes `p≡1 (24)`, `p<3000` (reviewer's independent enumeration agrees) | all four parities of `(f_I,f_II)` occur (14, 8, 14, 10 primes); no solution has two equal denominators; `R(p)` is even. This kills the naive counts only; no odd invariant was found. |
| R. Reduction with free roots (Bézout, LLL, Minkowski, Legendre–Holzer) | which moduli come with a root without a search | From `n=k²+j` the free roots modulo n are those of integers `a²−bn`; by K every divisor of `n+B²` that comes with a square root modulo n is `≡1 (4)`. Conics `nx²+uy²=cz²` through a supplied point reach, in the cases worked out (ordinary u, base point `z=1`), only ambiguous forms `[u₁,0,nu₂]`, where `z≡−n (4u)` fails at a place of `2u` for a pseudosquare n. Positive ternary complements `a^⊥⊂I_{3,1}`, `Q(a)=−p`, have determinant p for free but are anisotropic at 2, not at p. Sketches, not a theorem about all constructions. |
| S. Scan for t, or for the window, with certified exit | — | a root certifies "square", (G) certifies "nonsquare", the last scan state certifies nothing false and is a valid stuck state; "root or (G)" for a given t is not known in U. |
| C. Midpoint of the continued fraction of `√P` (gives `P=a²+b²` with numbers `<2√P`) | — | END-OF-LINE on the principal cycle of reduced forms: other classes are cycles without a symmetric point (class number >1, e.g. 229), and the open invariants `±Q∈(F^×)²` are genus invariants. No bounded potential found; the regulator distance is not polynomially bounded. Legendre's Pell descent works only from a supplied unit (already in `IE₁⁻`, STATUS §2 item 4). |
| D. Descent on n from a least failing prime (`LU₁` in IE₁) | — | ES below P gives uncontrolled triples for other denominators; no implication to (G) or ES at P found. |

## 5. Assessment and next step

* The constructive lane failed, and the failure is localized: ES ⇒ Γ′ ⇒ a certified nonresidue, and already Γ′ and `S₄` ask U for an existence statement of PPP/PPA shape (non-surjectivity of squaring; the second end of a path), while every tool now known in U is a descent that consumes roots. This is an Assessment, not an independence proof; relativized PLS-versus-PPA separations do not apply to an interpreted ring.
* Decision points, in order of leverage. (1) Single ramification in U (§3): a proof excludes (E₁), (E₂), twist and gives `S₄`; a model gives `IE₁⊬ES` as soon as it has two squareclasses at P. (2) `L₃`/Lagrange in U: decides (E₂) versus (E₁) and whether the order is ring-definable. (3) All-squares as pursued by QUAD; constraints from roots of unity do not touch `−1∉(F^×)²`.
* Routes P, R, S, C, D should be retired as constructive strategies unless a root-producing principle is proved in U.
