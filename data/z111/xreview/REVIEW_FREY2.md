# REVIEW_FREY2 — independent hostile review of `notes/z111/FREY.md`

Reviewer: FREY2 (Claude, cross-lab to the Astra-authored note). Single timeboxed audit, 00:42–01:05 UTC Dec 16 2026.
Reviewed pin: `3a4fa3af34ed28b934b7342df6e07e5da0252025` (`notes/z111/FREY.md`, 167 lines, §§0–7). No other pin existed in
`FREY.ready` at review time. Other reviews were not read. Read the dependent statements of `notes/z83/IE1_DECIDER.md` §10
(definition of U, rule IR), `notes/z110/UNITS.md` §0, `notes/z110/BRAUER.md` §1 and `notes/z84/IE1_ALGO.md` §4.1, but did
not re-audit them.

## Verdict

**REVISE (minor; labels and inputs only). The mathematics: ACCEPT.** I found no mathematical gap in §§1–7. Every step I
tried to break survived (list below). The revisions are about labels, not mathematics. The result is a *transfer* of
the ordinary Fermat Last Theorem (FLT) to U-models. It uses FLT over ℚ (Wiles, Taylor–Wiles) in the reducible branch of
§6, but §0, the Inputs paragraph and the STATUS delta do not list it. That must be fixed before export (R1).

Scope I accept: for **each fixed ordinary n>2**, every signed U-model satisfies FLT_n, hence `U ⊢ FLT_n` by completeness,
and so do `IE₁⁻` and `IE₁`. This is PROVED rel. the classical inputs (R1 list) and the earlier reviewed z84/z110 U-lemmas
(R2). It is not a uniform statement with variable exponent and says nothing about ES. The side theorems are:
* (§1) `π₁(Spec R[1/h]) ≅ π₁(Spec ℤ[1/h])` for ordinary h;
* (§2) for a fixed abelian variety D/ℚ, an injection `D(K)/m → Sel_m(D/ℚ)`;
* (§3) `D(K)=D(ℚ)` if D(ℚ) is finite and some Sha[q^∞] is finite, together with the curve corollary;
* (§4) `X₀(l)(K)=X₀(l)(ℚ)` for prime l≥17.

Every application is to a fixed ordinary D.

## Step-by-step audit (what I checked, how it could fail, why it does not)

**§1 (finite étale descent).**
* Regularity of K/ℚ: an algebraic α∈K has Nα integral, so Nα∈R by normality (a ∀E₁ consequence of IE₁, hence of U by
  Kaye conservation). Cauchy's root bound and discreteness then make Nα ordinary. ✓
* B is free over the Bézout ring A, since finitely generated torsion-free modules over a Bézout domain are free. Field
  factors exist because idempotents are integral. ✓
* The scaling exponents are ordinary because localization uses ordinary k. ✓
* Discriminant: an A-unit divides an ordinary `h^j` in R, so it is ordinary. ✓
* The minimum bound: for x≠0 in an R-order, `N(x)∈R∖0`, so |N(x)|≥1, and AM–GM gives `|x|²≥d`. ✓
* K is dense in L: R is an integer part, hence cofinal. Approximating within a factor 2 needs entrywise error ≤ λ_min/2,
  which is possible by density even when λ_min is infinitesimal. ✓
* The LLL bounds: b₁*²≥1/2, and the ratios are ≥1/2. The product is ≤2^d|disc|, which is ordinary, so each b_i* is
  bounded above and below by ordinary constants. Then the coordinates of bounded vectors are bounded. ✓
* Submultiplicativity of the Minkowski norm gives ordinary structure constants. `h^a·1` has ordinary coordinates. ✓
* disc(Λ₀) is an ordinary integer that is a unit in A, so its primes divide h and Λ₀[1/h] is étale over ℤ[1/h]. ✓
* Full faithfulness: by linear disjointness (K regular) and normality. ✓
* The gluing remark is sound: Spec A is quasi-compact, and on overlaps both sides are the integral closure. ✓

**§2 (Selmer).**
* A K-point has primitive coordinates in R (Bézout), so it is an A-point of the spread-out projective abelian scheme. ✓
* Pulling back `[m]` gives a finite étale D[m]-torsor, which descends with its action by full faithfulness. ✓
* Local conditions:
  * v∤h: unramified at good reduction with v∤m. ✓
  * v|h: R/v^kR=ℤ/v^k gives R→ℤ_v, and A→ℚ_v restricts to the standard ℤ[1/h]→ℚ_v. So the local class is δ_v(P̄),
    with P̄∈D(ℚ_v) because a primitive row stays primitive. ✓
  * ∞: transfer between real closed fields. ✓
* H¹(ℚ)→H¹(K) is injective because inflation is injective along the surjection G_K→G_ℚ. ✓
* (1): `δ_q(P)=q^{r−1}_*δ_{q^r}(P)`. The induced map on Sha is multiplication by q^{r−1}, which kills Sha[q^∞] for
  large r. So δ_q(P)=δ_q(T) for some T∈D(ℚ), and P−T∈qD(K). ✓

**§3 (rank-zero rigidity).**
* Choosing L: with `n·exp(D(ℚ))`, `φ_{L^n}(T)=φ_L(nT)=0`, so translations are projective linear over ℚ. The theorem of
  the cube gives `[q]^*L≅L^{q²}`. The pulled-back coordinate sections have no common zero, so a single tuple of forms
  suffices. ✓
* The Nullstellensatz bound (2) is correct. (The relation holds modulo I_D; the note says "in the homogeneous
  coordinate ring", which is acceptable.) ✓
* If Q∉D(ℚ) then H(Q) is nonstandard, since primitive coordinates bounded by an ordinary constant are ordinary. With
  d=q²≥4 this gives H(Q)<H(P). ✓
* The induction-rule use: the step premise is true in all U-models, so it is a U-theorem by completeness. V is bounded
  existential with an open matrix, using bounded Bézout rows (∀E₁, IE₁-provable). The base case uses the row bound. At
  j=B the conclusion is contradictory because H≥1. It does **not** iterate the descent externally. ✓

**§4.**
* Genus of X₀(l) for primes in [5,59]: replayed. It is 0 at 5, 7 and 13 and ≥1 for 11 and for every prime ≥17. ✓
* [0]−[∞]≠0 by the degree-one argument. A vanishing integral for all ω would make the Abel–Jacobi class zero, so some
  eigenform f has L(f,1)=2π∫₀^∞f(iy)dy≠0. ✓
* Kolyvagin–Logachev (with Gross–Zagier, the Bump–Friedberg–Hoffstein/Murty–Murty auxiliary nonvanishing, and Shimura
  algebraicity for the conjugates) gives finite A_f(ℚ) and finite Sha. Prime level makes this the standard case. ✓
* The map X₀(l)→A_f is nonconstant because the curve generates J₀(l). ✓
* (Optional remark: Mazur's Eisenstein-quotient theorem would be an alternative input.)

**§5 (universal ramification).** This is the crux of the note, and I tried hardest to break it. It holds.
* The base `S=Spec ℤ[1/2l][s,1/(1−s^l)]` is regular, and {s=0}≅Spec ℤ[1/2l] is an irreducible divisor.
* The only codimension-1 point to check is its generic point. That is a DVR with residue field ℚ (characteristic 0).
  There t=s^l, c₄ is a unit and v(Δ)=2l, so v(q_Tate)=2l. Then q^{1/l} is unramified (the root of a unit in residue
  characteristic 0), and the quadratic twist by c₆ is unramified. ✓
* Zariski–Nagata purity applies on this ordinary regular base. ✓
* The group law extends because G×_S G is normal. ✓
* Local structure at each maximal m of R[1/2l]: pairwise coprimality means at most one of A, B, A+B lies in m. In each of
  the three cases I checked that t is (±ratio)^l with s∈R_m, 1−t a unit and the twist a unit. ✓
* The pullback along R_m→S is legitimate for any ring map, so non-Noetherian valuation rings of arbitrary rank cause no
  problem. The gluing is the §1 remark. ✓
* The descended scheme is an F_l²-module because it is E[l] over K̄. det=χ_l comes from the Weil pairing and full
  faithfulness, so ρ is odd. ✓

**§6 (local checks).**
* Specialization factors as A→A'=R_(v)[1/v]→ℚ_v, and A' is a normal localization of A. ✓
* Non-vanishing case: each coordinate is v^k·(unit of R_(v)), so Δ is a unit in A' and the specialization is Ē[l]. ✓
* Vanishing case: on A' the twisted Legendre pullback equals the extension by normality. Local constancy follows because
  the Isom scheme is finite étale, using the v-adic implicit function theorem. ✓
* At v=l: good reduction, or multiplicative reduction with l | v(Δ). The finite-flat Kummer model is standard
  (Serre 1987 §4.1). Twists by l-adic units are unramified for odd l. ✓
* At v=2: replayed symbolically (`chk.py` below).
  * The substitution gives exactly `y²+xy=x³+((B−A−1)/4)x²−(AB/16)x`.
  * c₄=A²+AB+B².
  * Δ=A²B²(A+B)²/256, so v₂=2lj−8.
  * The model is integral because A≡−1 (4) and v₂(B)≥l.
  * So the reduction is multiplicative and the conductor exponent is ≤1. ✓
  * Note that the twist by A≡−1 (4) is *ramified* at 2. The note correctly avoids it by computing the actual curve with
    A fixed and B=β^l small (t=−(β/ā)^l), not by twisting a Legendre computation. Worth one explicit sentence (R4).
* Strong Serre: N(ρ) | 2, k(ρ)=2 (finite flat) and trivial ε. The weight-2 cusp spaces at levels 1 and 2 are both 0. ✓
* Reducible case: complex conjugation has distinct eigenvalues, so an F̄_l-line is an F_l-eigenline. That gives a
  K-rational cyclic subgroup, hence a point of Y₀(l)(K). By (3), j(E)∈ℚ. So t is algebraic in K, hence t∈ℚ, hence
  b/a, c/a∈ℚ. This contradicts **FLT over ℚ (Wiles, Taylor–Wiles)**. ✓

**§7.**
* Exponent 4: the coprime-product-square step in a GCD domain uses gcd(u,w)²=gcd(u²,uv)=u. ✓
* u is odd mod 4, giving v=2b², the second parametrization, rs=b² and d⁴+e⁴=a² with a<z=a⁴+4b⁴. ✓
* Removing the gcd uses normality. The descent uses the same IR scheme. ✓
* The odd primes 3–13 come from z110 UNITS (all regular). ✓
* Reduction of composite n is fine. ✓

## Attacks tried, all failed

1. A new étale cover of R[1/h] with nonstandard discriminant. This is excluded: an étale discriminant is an A-unit,
   hence ordinary, and the Hermite-type LLL argument makes the order ordinary.
2. Frey-curve ramification at nonstandard primes p | abc. This is handled uniformly by the universal Legendre family.
   It does not need any discrete valuation at those primes.
3. Specialization when ā=0 in ℤ_v (a ∈ ∩v^kR). Handled by the punctured ring A' and local constancy. It needs no
   embedding of K into ℚ_v.
4. The 2-adic twist issue. Avoided, as noted above.
5. Infinite descent with nonstandard heights. Correctly replaced by IR on U-theorems.
6. The Sha-transition direction and compatibility. Correct.
7. Sanity check against known countermodels. The claims concern only *fixed* ordinary D with finite D(ℚ), and the known
   z78/z79 windows involve positive-rank curves or variable data. So I found no contradiction with any existing
   countermodel. In nonstandard models of true arithmetic, (1) and §3 are elementary consequences of the ℚ-statements,
   which is consistent.

## Required or suggested revisions

* **R1 (required, labels).** The Inputs paragraph, the §0 Label and the STATUS delta must name every external input:
  * FLT over ℚ (Wiles; Taylor–Wiles);
  * the strong form of Serre's conjecture (Khare–Wintenberger with Kisin, plus the Ribet, Edixhoven, Diamond et al.
    level and weight optimization);
  * Kolyvagin–Logachev with Gross–Zagier, the auxiliary nonvanishing of twists (Bump–Friedberg–Hoffstein /
    Murty–Murty) and Shimura algebraicity;
  * Zariski–Nagata purity and the coarse moduli interpretation of X₀(l).

  Say plainly that the theorem *transfers* FLT_n to U-models. It is not an independent proof of FLT.
* **R2 (dependency disclosure).** The result depends on the U-provability of fixed-rank Gram LLL (z84 §4.1, z110 BRAUER
  §1), on bounded Bézout rows, and on z110 UNITS for 3–13. I did not re-audit these here, and the STATUS row should cite
  them.
* **R3 (triage and priority).** "BARRIER-BROAD" fits poorly. This is a positive logic theorem: it extends the STATUS logic
  row's answer to Smith 1993 Q5.5 from regular primes to all fixed n, in IE₁. Whether it counts as HEADLINE for the logic
  section is the director's call. A literature priority check is owed before any external use.
* **R4 (editorial).**
  * In §0, "the ordinary quotient of the étale fundamental group off ordinary primes is the entire group" should read
    `π₁(Spec R[1/h])→π₁(Spec ℤ[1/h])` is an isomorphism.
  * In §3, write the I_D term in the Nullstellensatz explicitly.
  * In §6, add one sentence that the 2-adic computation is on the actual curve because the twist by A is ramified at 2.
  * Optional: l=11 (genus 1) could also be handled by §§4–6.

## Coverage and limitations

This was an independent first-principles reading of the whole note, with special attention to §§4–7. The classical
inputs were checked only against my knowledge of their published statements; no literature was consulted, by
instruction.

Replay: `chk.py` in `D/FREY2-scratch/` (sympy, under 1 s) checks:
* the 2-adic change of variables, c₄ and Δ;
* the Legendre j-invariant and discriminant;
* the genus of X₀(p) for primes in [5,59].

The note has no computational component of its own, so there is nothing same-engine to compare. The note was not
formalized in Lean, and the dependent z84/z110 lemmas were not re-audited.

## Addendum — final pin `b4520216e5f79cd004305206146b650d58518a49` (00:55 UTC Dec 16)

I rechecked the full diff `3a4fa3af…..b4520216…` (one commit, one file, +12/−10 lines in `notes/z111/FREY.md`). Nothing
outside the hunks below changed.

**Final verdict: ACCEPT** (scope as in the main verdict: each fixed ordinary n>2, every signed U-model, hence U, IE₁⁻ and
IE₁ prove FLT_n; PROVED rel. the now fully listed ordinary inputs and the reviewed z84/z110 U-lemmas; a transfer, not a
new proof of FLT; no ES content).

**How each revision was addressed:**
* **R1 resolved.** The §0 Label now reads "PROVED rel. … strong Serre modularity, modular rank-zero finiteness and
  ordinary FLT (or Mazur–Kenku). This is a transfer to U, **not** a claim of a new proof of ordinary FLT". The Inputs
  paragraph now names:
  * Khare–Wintenberger, Kisin, and Ribet/Edixhoven/Diamond;
  * Gross–Zagier, Kolyvagin–Logachev, BFH or Murty–Murty, and Shimura algebraicity;
  * Wiles and Taylor–Wiles;
  * Zariski–Nagata purity and the modular interpretation of X₀(l).

  The STATUS delta carries the same inputs.
* **R2 resolved.** The STATUS delta cites z84 LLL and z110 UNITS. The Inputs paragraph already cited BRAUER §1.
* **R3.** Triage is now "RECORD (repository comparison in logic only; no external priority check)". This is acceptable.
  The director decides placement. The priority check is still owed before any external use, and the note says so.
* **R4 resolved.**
  * The §0 π₁ wording is now an isomorphism statement.
  * §3 states that the Nullstellensatz difference lies in the homogeneous ideal of D.
  * §6 says the 2-adic computation is done on the actual twisted curve, because A≡−1 (4).
  * The optional l=11 remark was not adopted. That is harmless.

**The new mathematics, checked:**
1. **§3, rationality of the line-bundle identities.** If L is trivial over a field extension, then H⁰(L) commutes with
   flat base change, so a nowhere-vanishing section exists over ℚ. ✓
2. **§6, opening.** If one entry specializes to 0 in ℤ_v, the specialized Bézout rows make the other two v-adic units.
   The kernel of R→ℤ_v (∩v^kR) is prime but need not be maximal. Both statements are correct, and neither changes the
   argument. ✓
3. **§6, the Mazur–Kenku exit.**
   * Once t=−B/A∈ℚ (from (3)), the substitution X=Ax shows that E is the quadratic twist by A∈K of the Legendre curve
     E_t/ℚ. Here t≠0,1 because B≠0 and A+B≠0.
   * Twisting multiplies the Galois action by ±1, so the invariant line in E[l] is an invariant line in E_t[l] over K.
   * E_t[l](K̄)=E_t[l](ℚ̄), and G_K→G_ℚ is surjective, so the line is G_ℚ-stable. This gives a rational l-isogeny.
   * E_t has full rational 2-torsion. Combined with the l-isogeny this gives a rational cyclic 2l-isogeny, since l is
     odd.
   * For l≥17, 2l≥34 is even and lies in neither Kenku's list {≤19, 21, 25, 27, 37, 43, 67, 163} nor any other.
     Contradiction. ✓

   This exit avoids FLT over ℚ in the reducible branch. It still uses (3), and strong Serre in the irreducible branch.
   Both exits are correctly marked as alternatives.

**Remaining issues (none blocking):**
* The literature priority check is still owed, as the note states.
* The z84/z110 U-lemmas were not re-audited here; I relied on their earlier reviews.
* I checked the classical inputs against my knowledge of their published statements only, without consulting the
  literature.
* There is no Lean formalization.

My earlier step-by-step audit of the unchanged §§1–2, §4, §5 and §7 carries over verbatim.
