# RISE — constructive lane: ES over U needs the *existence* half of reciprocity

## 0. Checkpoint

```
Result: No constructive proof of ES and no decision. Every constructive route tried stops at one missing principle: U has the exclusion half of quadratic reciprocity (K) but no known way to produce a nonresidue, a root of −1, or a class with prescribed local invariants. Positive content: (i) the first-side search Γ′ of z108 COMPLEX §2.1–2.2 is unprovable in U iff some U-model has a prime ≡1 (4) missing the bounded genus data (G)_b, and this follows from any prime ≡1 (4) whose residue field F has F^×=(F^×)²∪−(F^×)²; besides all-squares this allows Euclidean residue fields and an automorphism-twist shape; (ii) for a prime P≡1 (4), "−1 is a nonsquare mod P" is exactly property (SR) of §3 for the quaternion algebra (−1,P): a division algebra, split at the real closure of the given order, with an explicit R-order of trace discriminant −P²; so a U-proof that (SR) is impossible would prove the first supplement in U and kill the shapes with −1 nonsquare, and each such shape is an (SR) model.
Label: §1 PROVED (ℕ part rel. z108 COMPLEX §2.2 and Pollack Thm 1 as cited there; flat exits in IOpen). §2 PROVED rel. z108 COMPLEX §§2–2.1 as quoted in z109 MODEL §5, z109 MODEL §§3,4,6 (K), z83 IE1_DECIDER §10, completeness. §3 Lemma PROVED rel. Bézout in U (z79 IE1_BASE §4) and the binary step of z109 MODEL §4; the heuristic reading in §3 is Assessment. §4 Assessment with two CERTIFIED nulls (parity census: one engine plus the reviewer's independent recount; two-square landscape: one engine plus the reviewer's independent scan). §5 Assessment.
Scope: Signed models of U. No U-model with the stated properties is constructed; no U-proof of Γ′ or of the supplement is given; no complexity lower bound. §2 enlarges an existing target and is partly a reformulation of z108/z109; §3 is an interface statement, not a theorem that (SR) occurs or is excluded; (SR) is the stated property of one algebra and one order, not a local–global ramification statement (no Hasse principle over U is used or claimed). Nothing about ES in ℕ.
Review: cross-model, data/z110/xreview/REVIEW_RISE.md (R1 299f637eb, R2 0ec655e34 and later; coverage per report). Three asides are not the author's and are audited separately in data/z110/xreview/REVIEW_RISE2.md: the IE₁ induction against (E₂) (director), and the QUAD-at-P,Q remark and the graph-gluing computation (reviewer).
Triage: TARGET (proposed refinement of the logic target, §§2–3); §4 NULL / METHOD-CX.
STATUS delta: §2 item 4, after "a U-model with every unit square at one odd prime would refute IE₁ provability of ES" add: "more generally any U-model with a prime P≡1 (4) missing (G)_b (cutoff d≤2P), e.g. residue field F with F^×=(F^×)²∪−(F^×)² (`notes/z110/RISE.md` §2); the case −1∉(F^×)² is property (SR) of (−1,P) (§3)". No other change.
```

Inputs at main `8167c131b`: `notes/z108/COMPLEX.md` §§1–2.2, 7, 9 (decoder with `t≤3n/4`, `d≤2n`; the first-side search and its truth at ordinary primes; the bit-PLS remark); `notes/z109/MODEL.md` §§1,3–6; `notes/z105/CLOSURE.md` §§19–24; `notes/z83/IE1_DECIDER.md` §10. z110 pins quoted for orientation only, not audited by me: QUAD `b237acdd2`, BRAUER `0ca00ac35`, HOLZER `467966872`. No priority claim anywhere; the search Γ′, its truth, its polynomial-time solvability under GRH and the bit-PLS consequence of a U-proof are all in COMPLEX §§2.2,7.

| Screen (`data/z58/screens`) | Application |
|---|---|
| F1 odd squares | Γ′ has a factor exit, and a perfect square has no (G) (COMPLEX §2.1: `J(t,n)=−1`). Nothing here derives a solution or a certificate from a square-blind step; §4 route R records that every root available without search belongs to a residue. |
| F2 numerator 8 | No solution of any numerator is produced. (G) uses the window `n+d=4tu`. Nothing at 131, 241 or on the C-even line. |
| F3 composites | Γ′ exits on any proper factorization; no `(★)` claim at the listed composites. |
| F4 restricted primes | No restricted count is used. `(G)_b` holds at every ordinary prime `p≡1 (4)` (COMPLEX §9), including the 14 `(★)` zeros; that is not an ES statement (z108 §9: (GT) without eventual ES). |

`FRONTIER` §4 preflight: 1–3 as above; 4,8–10 a genus certificate is not a tied divisor; 5–7,16 no averages; 18 this is the logic screen. Replay (sanity only; the proofs are not computational):

```
ulimit -v 3000000; timeout 900 uv run --offline --no-project python scripts/z110_rise_gamma.py 4000 4000    # data/z110/rise/gamma_lt4000.txt
ulimit -v 3000000; timeout 900 uv run --offline --no-project python scripts/z110_rise_parity.py 3000        # data/z110/rise/parity_lt3000.txt
ulimit -v 2000000; timeout 900 uv run --offline --no-project python scripts/z110_rise_twosq.py 3000         # data/z110/rise/twosq_lt3000.txt
```

## 1. The search

**(G) at n** (MODEL §1): positive `d,t,u` and `r`, with `n,d` odd, `n+d=4tu`, `(d,t)=1` (Bézout row), `r²≡−t (d)` (quotient). **(G)_b** adds the cutoffs `d≤2n`, `0≤r<d` (then `t,u≤3n/4`); these are the cutoffs the decoder meets (COMPLEX §2.1).

**Γ′** (the first-side search of COMPLEX §2.1–2.2 as one sentence): for every `n>1`, `n≡1 (4)`, either `n=ab` with `1<a,b<n` or `(G)_b` holds at n. It is `∀E₁`.

**Facts (ℕ; COMPLEX §§1–2.2, restated).** If `n≡1 (4)` and (G) holds then the Jacobi symbol `(t/n)=−1`; so a square has no (G). Every ordinary prime `p≡1 (4)` has `(G)_b` with `d<p` (Pollack Thm 1 and reciprocity, COMPLEX §9 "Genus"). Ordinary composites and squares take the factor exit. Hence Γ′ is true. The script checks the first two statements for `n<4000` (`d≤27` always suffices there) and verifies an independent recipe at the 269 primes: a prime `ℓ≡3 (4)` with `(ℓ/p)=−1`, `ρ²≡−p (ℓ)`, `r≡ρ/2`, `ℓ=4s−1`, `d=(p+4r²)/ℓ`, `t=ds−r²`, `u=1`.

**Proposition 1.1 (flat exits; IOpen).** For each ordinary odd prime ℓ, IOpen proves Γ′ on `{n≡1 (4) : n is a nonresidue mod ℓ}` and on `n≡5 (8)`.
First split off the finitely many cases in which an ordinary prime `q≤ℓ` divides n (factor exit, or n is the numeral q). Otherwise, for `ℓ≡3 (4)` use the recipe with this ℓ: `0<r<ℓ` depends only on `n mod ℓ`, `d=(n+4r²)/ℓ≤2n`, and `(d,r)=1` because a common prime would be an ordinary prime `<ℓ` dividing n; the Bézout row for `(d,t)=(d,r²)` comes from `d mod r²`, with coefficients reduced below d and t, and the quotient `(r²+t)/d=s` is ordinary. For `ℓ≡1 (4)` take `t=ℓ` and an ordinary prime `d₀≡−n (4ℓ)` chosen by the class of n; `(−ℓ/d₀)=−(d₀/ℓ)=−(n/ℓ)=1`, so `(d₀,ℓ,(n+d₀)/4ℓ,r₀)` is `(G)_b`. For `n≡5 (8)`: `(3,2,(n+3)/8,1)`. Only divisions by ordinary numbers occur; all displayed data are positive and meet the cutoffs `d≤2n`, `0≤r<d` for n above an ordinary bound depending on ℓ (`d₀` and `r₀<d₀` are ordinary; `r<ℓ<(n+4r²)/ℓ≤2n`). Below that bound the recipe can violate the cutoffs (reviewer's examples: `n=41`, `ℓ=17`, `d₀=163`; `n=73`, `ℓ=59`), and those finitely many n are numerals, where Γ′ is true.
So the inputs not handled by these exits are the **infinite pseudosquares**: `n≡1 (8)` that are nonzero squares modulo every ordinary odd prime.

## 2. Which models would decide it

**Theorem 2.1.** (a) `U⊢ES ⇒ U⊢Γ′`, and `IE₁`, `IE₁⁻`, U agree on Γ′. (b) `U⊬Γ′` iff some signed model of U has a prime `P≡1 (4)` at which `(G)_b` fails. (c) This holds in particular if some signed model R of U has a prime `P≡1 (4)` whose residue field `F=R/PR` satisfies

```
                 F^× = (F^×)² ∪ −(F^×)².                                   (E)
```

Each of (b), (c) gives `IE₁⊬ES`.
*Proof.* (a) MODEL §5 (COMPLEX §2.1): in U an ES answer at odd `n>1`, `n≡1 (4)` yields a proper factor or `(G)_b`; Γ′ is `∀E₁`; z83 §10. (b) Completeness; an element without proper factorization is prime by Bézout. (c) K (MODEL §§3,6): (G) at P makes `t` and `−t` both nonsquares modulo P, for the same unit t; under (E) there is no (G) of any size. ∎

`¬(G)_b` at P is a universal condition, and all-squares (COMPLEX §3, MODEL §5) is the case `−1∈(F^×)²` of (E). The case `−1∉(F^×)²` splits into exactly two subcases (if every `a²+b²`, `(a,b)≠0`, is a nonzero square then sums of squares are squares and F is Euclidean; otherwise some `a²+b²=−c²≠0`); I did not find it in the repository.

* **(E₁) F not formally real** (like `𝔽_q`, `q≡3 (4)`: two squareclasses, `−1` a sum of two squares). Then P is a sum of four squares, not of two (conditional Hurwitz descent with factor escape, z79 `IE1_BASE` §12, in U by z83 §10).
* **(E₂) F Euclidean** (formally real, every element or its negative a square; e.g. real closed). Then a sum of squares is divisible by P only if every term is, and Lagrange fails at P. (Director's remark, 21:05: a model of **IE₁** cannot have (E₂), by induction on the bounded existential formula "x is a square mod P", which is closed under `+1`; this argument does not automatically transfer to U, and a U-model with (E₂) would still refute `IE₁⊢ES` by conservation.) What would force `−1` into a sum of two squares modulo P is exactly `L₃(P)`: `P∣x²+y²+1`; in ℕ this is pigeonhole or Chevalley–Warning, and I know no proof from Bézout, LLL, exact Minkowski or Legendre–Holzer, all of which need a root modulo P as input.
* The z110 QUAD cyclotomic exclusion is vacuous at P under (E₂) (no homomorphism from an order of a totally imaginary field to a formally real field). Under (E₁) it says that `Φ_m` has a root modulo P only if `P≡1 (m)`; in the twist below, applied at Q and at `P=−σ(Q)` it forbids every ordinary root of unity of order `m>2` in the residue field (reviewer's observation: otherwise `Q≡P≡1` and `P≡−Q (m)`).

**Lift test for (E₁) (a computation, not a theorem about all lifts).** Under (E) with `−1` a nonsquare, every nonsquare a has a root `s²≡−a (P)`. Each representative `s'=s+kP` gives a modulus `m'=(s'²+a)/P` at which `−a` is a square, and K (with `n=P`, `t=a`) would be contradicted by any divisor d of `s'²+a`, prime to a, with `d≡−P (4a)`. For `d=m'` and odd a the congruence modulo a reads `s'²≡−P² (a)`, so it needs `−1` to be a square modulo a, hence `a≡1 (4)` (MODEL §4); the congruence modulo 4 reads `s'²+a≡3 (4)`, so it needs `a≡3 (4)`. The two are incompatible for every odd a. For proper divisors d one needs a factorization of `s'²+a`, which U does not supply. This is what reciprocity predicts: with (E) and `P≡1 (4)` every coherent Jacobi sign at P is trivial, as at a perfect square, so K alone cannot refute (E₁).

**Proposition 2.2 (twist; PROVED rel. MODEL §§4,6).** Let `(R,≤)⊨U`, σ a ring automorphism of R (it fixes ℤ, so it cannot reverse the order; it changes the sign of one element), `Q>0` a prime with `Q≡3 (4)`, and suppose `P:=−σ(Q)>0`. Then P is a prime, `P≡1 (4)`, and `−1` is a nonsquare modulo P. If `R/QR` has exactly two squareclasses, (E) holds at P and `ES(P)` fails in `(R,≤)`.
*Proof.* σ fixes ℤ, so `P−1=−4σ((Q+1)/4)`; `PR=σ(QR)` and `R/PR≅R/QR`. U proves that `−1` is a nonsquare modulo a positive `Q≡3 (4)` (MODEL §4, binary step); this is a statement about the ring `R/QR`. ∎
Such an R has an order that is not parameter-free ring-definable, and Q is not a sum of four squares (σ would preserve its sign). Hence, by the conditional Hurwitz descent, `−1` is not a sum of two squares modulo Q; so with two squareclasses the twist is a special case of **(E₂)** at Q and at P, never of (E₁). **No such R is constructed.**

## 3. The missing half, in one algebra

**Lemma 3.1 (U).** Let `R⊨U`, F its fraction field, `P≡1 (4)` a positive prime, and `A=(−1,P)_F` with `i²=−1`, `j²=P`, `ij=−ji`. Put `β=(1+j)/2`. Then `O=R⊕Rβ⊕Ri⊕Riβ` is an R-order (`β²=β+(P−1)/4`, `βi=i−iβ`, `(iβ)²=(P−1)/4`); in this basis the Gram matrix of `trd(xy)` is block diagonal with blocks `[[2,1],[1,(P+1)/2]]` and `[[−2,−1],[−1,(P−1)/2]]` of determinants `P` and `−P`, (by the usual discriminant criterion O is then Azumaya over `R[1/P]`, including at 2; compare the unit crossed products of z110 BRAUER §3; this is not used below); A splits over the real closure of `(F,≤)` since `P>0`; and

```
   A is a division algebra  ⇔  −1 is a nonsquare modulo P  ⇔  R[i]/P is a domain.
```

*Proof.* The identities are direct. The norm form is `a²+b²−P(c²+d²)`. If `s²≡−1 (P)`, the binary step of MODEL §4 gives `P=a²+b²`, an isotropic vector. Conversely let `a²+b²=P(c²+d²)` in R, not all zero, with `gcd(a,b,c,d)=1` (Bézout). If `−1` is a nonsquare modulo P then `P∣a²+b²` forces `P∣a,b` (otherwise one of them is a unit modulo the prime P and the quotient is a root of `−1`), hence `P∣c²+d²`, `P∣c,d`, a contradiction. The last equivalence is `R[i]/P=F_P[x]/(x²+1)` with `F_P=R/PR`. ∎

**Definition (SR) at P:** A is a division algebra, has an R-order whose `trd(xy)` Gram determinant is `−P²`, and splits over the real closure of the given ordering. This is a property of this algebra and this order; it is **not** asserted that A splits at other completions or orderings (in the twist of Prop. 2.2 it does not split at the ordering transported by σ, in which P is negative), and no local–global principle over U is used.

So for a prime `P≡1 (4)` of a U-model: **`−1∉(F_P^×)²` iff (SR) holds at P.** Consequences.

* If U proves that (SR) holds at no prime `P≡1 (4)` (an exclusion), then U proves the first supplement `S₄`: every prime `≡1 (4)` divides some `x²+1`; then (E₁), (E₂) and the twist are impossible and only all-squares remains among the shapes of §2. In the other direction, each model of shape (E₁), (E₂) or twist satisfies (SR) at its P. These are one-way statements about this algebra; nothing is claimed about other algebras or about (SR) forcing (E). All-squares is untouched by (SR).
* Heuristic reading in ℕ (Assessment, not used): U has the exclusions K and `Br(R)=0` (z110 BRAUER); Γ′ and `S₄` are existence statements of the kind that in ℕ come from Dirichlet's theorem, from `|Cl/Cl²|=|Cl[2]|`, or from evaluating a Gauss sum. No equivalence with a class-existence statement over U is shown.
* Rigidity test (the reviewer's computation, 21:12, replacing my cruder claim): for the trace-polar norm lattice of O the classes `j/P, ij/P` have discriminant pairing `−2I/P`; graph gluing to `diag(εP,εP)` asks for `MᵀM≡2εI (P)`. For `ε=+` the ordinary matrix with columns `(1,1),(−1,1)` works for every P, so the unimodular overlattice exists regardless of `−1` and gives no information; for `ε=−` one needs `−1` to be a sum of two squares modulo P, i.e. `L₃(P)`. The lattices have rank `4+2=6`. Thus this gluing separates (E₁) from (E₂) but does not contradict (SR). A contradiction would have to manufacture an object of ordinary discriminant from the nonsquareness of `−1`; I found none.

## 4. Constructive routes tried, and the step where each stops

A U-proof is a landscape (CLOSURE §24) all of whose unit-neighbour local minima read witnesses. Over ordinary boxes the squared defect of the equation has a zero iff the statement holds there, so global minima carry no information; the content is the absence of spurious local minima. (Reviewer's correction to my first live note: the tube `|∂_iP|≤½∂_i²P` describes local minima only at interior coordinates of separately quadratic energies.)

| route | test | where it stops |
|---|---|---|
| P. Parity/involution: a finite set of odd size whose second involution fixes ES solutions | exact census of unordered solutions `f=f_I+f_II` at the 46 primes `p≡1 (24)`, `p<3000` (reviewer's independent enumeration agrees) | all four parities of `(f_I,f_II)` occur (14, 8, 14, 10 primes); no solution has two equal denominators; `R(p)` is even. This kills the naive counts only; no odd invariant was found. |
| R. Reduction with free roots (Bézout, LLL, Minkowski, Legendre–Holzer) | which moduli come with a root without a search | From `n=k²+j` the free roots modulo n are those of integers `a²−bn`. By K, for `n>1`, `n≡1 (4)`, a positive `A≡3 (4)` dividing `n+B²` with B even and `(A,B)=(B,n)=1` is a nonsquare modulo n (it gives (G) with `d=(n+B²)/A`, `u=1`, `t=(n+d)/4`, `r=B/2`, and `4At≡B² (n)`), so no such A arrives together with a root modulo n. Conics through a supplied point and complements `a^⊥⊂I_{3,1}`, `Q(a)=−p`, were tried by hand without producing a certificate: in each case the needed congruence failed 2-adically or required `−1` or a nonresidue as input. No theorem about all constructions is claimed. |
| S. Scan for t, or for the window, with certified exit | — | a root certifies "square", (G) certifies "nonsquare", the last scan state certifies nothing false and is a valid stuck state; I know no U-proof of "root or (G)" for a given t. |
| C. Midpoint of the continued fraction of `√P` (gives `P=a²+b²` with numbers `<2√P`) | — | (Assessment) an end-of-path search on the principal cycle of reduced forms: in ℕ the cycles of non-principal classes of odd order contain no symmetric form (class number 3 at 229), and the open invariants I could attach to a state, `±Q∈(F^×)²`, do not separate classes. I found no polynomially bounded potential that an open predicate can certify at an arbitrary (possibly fake) state. Direct test (`scripts/z110_rise_twosq.py`, one engine): on all forms `(a,b,c)`, `b²−4ac=P`, `a>0>c`, the potential `|a+c|` (zero exactly at `P=b²+4a²`) with the four elementary `SL₂` substitutions, `b↦−b`, and (mode 3) every refactorization `a'c'=ac` in one step has a local minimum with `a+c≠0` at 195 of the 211 primes `P≡1 (4)` below 3000 (3228 such minima; the reviewer's independent scan of all 45,666 forms agrees for all four move sets), e.g. `(2,−3,−4)` at `P=41`, a class-number-one discriminant; so the obstruction is not only the class group. For the elementary substitutions together with `b↦−b`, a non-principal class of odd order and its inverse form a closed finite set without zero (ℕ, classical). Legendre's Pell descent works only from a supplied unit (already in `IE₁⁻`, STATUS §2 item 4). |
| D. Descent on n from a least failing prime (`LU₁` in IE₁) | — | ES below P gives uncontrolled triples for other denominators; no implication to (G) or ES at P found. |

## 5. Assessment and next step

* The constructive lane failed, and the failure is localized: ES ⇒ Γ′ ⇒ a certified nonresidue, and already Γ′ and `S₄` ask U for an existence statement of PPP/PPA shape (non-surjectivity of squaring; the second end of a path), while every tool now known in U is a descent that consumes roots. Reciprocity *laws* alone cannot refute (E): a prime with (E) has every coherent Jacobi sign trivial, exactly like a perfect square, so a refutation must use primality or non-squareness through an existence principle. This is an Assessment, not an independence proof; relativized PLS-versus-PPA separations do not apply to an interpreted ring.
* Decision points for Γ′ (not for ES itself, which is stronger). (1) (SR) in U: a proof of its exclusion gives `S₄` and excludes (E₁), (E₂), twist; a model with (SR) and two squareclasses at P gives `IE₁⊬ES`. (2) `L₃` in U (every odd n divides some `x²+y²+1`): a proof excludes (E₂) and every sign-changing twist at a prime Q (with or without two squareclasses, since `L₃(Q)` makes Q a sum of four squares); with two squareclasses the twist is a special case of (E₂) by Prop. 2.2. It does not exclude (E₁). (3) All-squares as pursued by QUAD.
* What may be used. Γ′, `S₄` and `L₃` (each with its factor escape) are `∀E₁`, so a proof in full IE₁, with parameters and the least-number principles for `E₁` and `U₁` formulas, would transfer to U (z83 §10). Exclusions of a *shape* proved in IE₁ from a `∀∃` hypothesis at P, such as the director's argument against (E₂) or the least-nonsquare argument (in IE₁, (E) with `−1` a nonsquare gives `−1=(a−1)+(−a)` for the least nonsquare a, hence (E₁)), do not transfer and do not obstruct U-countermodels. I found no `E₁` set of residues that is closed under successor without assuming two squareclasses, so no IE₁ proof of any of the three sentences.
* Routes P, R, S, C, D should be retired as constructive strategies unless a root-producing principle is proved in U.
