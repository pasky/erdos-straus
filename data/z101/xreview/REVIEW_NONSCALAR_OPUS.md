# Hostile cross-model review (Claude Opus) of z101 `notes/z101/NONSCALAR.md` (Astra), commit `b9c77c9e6`

Reviewer: Claude Opus 5.5. Scope: a mathematical audit only, not new research. Read: `AGENTS.md`, `OPERATIONS.md`, the note at
`b9c77c9e6`, and the cited interfaces. These were z81 `FAREY_PROOF` §§2–5, 7, 9 and 12; z82 `FAREY_IE1` §§3.1 and 7–11; z83 `IE1_DECIDER`
§§6–11; z83 `U_TRAP` §§1–3 and 6; z84 `IE1_ALGO` §§2, 4–4.1 and 8–9; and z80 `IE1_SPLIT` §§9.1–9.2. I independently re-derived every new
algebraic step in §§1–8 of the note. Throwaway exact-arithmetic checks are in the Appendix. Only this file is committed.

## 0. Verdict

**ACCEPT-WITH-FIXES.** I found no mathematical error that breaks any stated relative claim. The fixes concern labels and scope, and
they split the note into parts of very different robustness:

| part | verdict | robustness |
|---|---|---|
| §1 line ideal `I`, `I=QD(T)`, uniqueness up to the 8 units | **correct** (re-derived; numerically checked at `l=13,17,29,37`, every line) | elementary |
| §§2–6 positive line-marked Hamilton queue (dichotomy, transporter, finite/torus descent, reserve clearing) | **no error found; PROVED only relative to a long chain of R2 interfaces (§8 below)**; first hostile check, not a replay of the cited stage lemmas | fragile: long chain, compressed |
| §7 `D₃` obstruction and its finite-type / ordinary-type generalisation | **correct**; **independent of whether §§2–6 is right** | robust: needs only the edge inventory, z84 §§4.1, 9 and Amitsur |
| §8 chart criterion | **correct** (a compactness restatement; no novelty claim needed) | robust |
| §8 partial family `A₀` | **correct but narrow**: moduli chosen by the constructor, one slope, distinct moduli per type | elementary |
| §8 same-modulus discussion | correctly left open; see §7.3 | — |

Nothing here concerns ES in ℕ, `IE₁ ⊢ ES`, or general unprovability. The note does not claim them, and neither does this review.

## 1. §1: the line ideal

* `I={v: both columns of M(v) lie on the line mod l}` is a right ideal of index `l²`, with the explicit finite-stage basis described:
  a determinant-one lift of the scalar coordinate change, then the shears. If `N(Q)=l` and `Q∈I`, then
  `adj M(Q)·M(v) ≡ 0 (mod l)` for `v∈I`. This is the purely algebraic identity `(y₂x−x₂Px, −y₁x+x₁Px)≡0`, and it needs no rank or
  primality hypothesis. Since `2,i` are invertible mod `l`, it follows that `bar(Q)v∈lD(T)`, hence `I=QD(T)`. Two solutions differ by
  an integral norm-one quaternion, i.e. by one of the 8 Lipschitz units in a discretely ordered ring. **Correct.** Check 2 in the
  Appendix confirms exactly 8 norm-`l` points on every one of the `l+1` lines.
* The slope `P` is transcendental over `k_l` on the `l`-fibre (z84 §9). The marked spheres change the valuation at `l` but not its
  restriction to the seed field, and `T/lT` still embeds into the `l`-residue field, because `w_l(x)≥1 ⇒ x/l∈R`. **Correct.**
* **Scope fix (required).** "At every large split scalar prime" means **`l≡1 (4)`, `l>C`** with a fixed scalar `i`. Hamilton
  quaternions split at *every* odd `l`. The same z84 §9 line test exists at `l≡3 (4)`: split by a PA solution of `x²+y²≡−1`. There
  LLL again forces a nonscalar norm-`l`/`2l` quaternion. The queue as written does not serve `l≡3 (4)`. The construction plausibly
  extends verbatim, since §2 only uses splitting over the henselization, but this is not stated or checked. Either extend the queue
  explicitly or restrict the Result sentence to `l≡1 (4)`. Since §7 already kills the tower, this matters only for the positive
  claim "passes one necessary test".

## 2. §2: the marked edge and its invariants

Re-derived:

* With `M(V)=[[1,0],[t,l]]` in split coordinates over the `l`-henselization, `I⊗𝒪_l = V D(𝒪_l)`, because `M(V)` is a basis matrix
  of the preimage lattice of the line.
* `Q=VZ` with `Z` generic on `SL₁` realizes both line congruences and integral quotient coordinates: bottom row minus `t` times the
  top row equals `(0,l)·M(Z)`.
* The coefficient minimum in the monic normal form of `N(Z)=1` is a valuation, since the residual `SL₂` is geometrically integral.
* The values lie in the old PA group by immediacy, so a single `l`-power patch of the z81 profile gives invariant 1.
* `l∉C`, so `l` divides no reserve modulus and invariant 2 is untouched.
* ES descent uses the minus sphere-degree valuation, whose associated graded ring `E[Q]/(N(Q))` is a domain.
* Prime persistence over `P` holds, since `l` is a unit upstairs and the fibre is geometrically integral.

**All correct as stated.**

**Interfaces asserted, not proved (rank R2, §8 below):**

* (a) the z81 §7 centre/rotation algorithm run at a **scalar** target. z80 §9.1 and z81 §7 deliberately never adjoin scalar-target
  spheres ("if `s∈B` use PA"). Nothing in that algorithm fails for `s=l`, but it has never been reviewed in this use.
* (b) the local-pair embedding (iv) at the marked `l`: a generic residue point of `SL₂`, lifted by Hensel in a saturated pair and
  transported by `V`. The sketch is plausible and parallels z81 §12.
* (c) **Branch 1 of the dichotomy** is *defined* as the success of `S_new∩O=F`. The other order invariants (relative size group,
  residue host) must hold for the angular trial unconditionally, as in z80 §9.1. The note should say explicitly that `S_new∩O=F`
  is the only invariant that can fail.

## 3. §§2–5: the dichotomy proof (strongest scrutiny)

**3.1 Reduction to `w`.**
* `f(Q_*X)=w(X)`, `w∈W(A)`. The coefficients of `w` are order-bounded by the angular Gauss rule, since `Q_*/√l` is an
  `rc(K)`-orthogonal unit quaternion.
* `(1)` `f(VX)=ρ(b⁻¹)w` is integral at `l` by the marked chart. At `q≠l` it is integral because `Q_*^{±1}` are integral and the
  monic reduction modulo `N(X)−1` keeps integrality.
* The invariants `I(w)=I(f(VX))` lie in old `A` and are integral up to `C` and bounded, so they are in `S∩O=F`.

**Correct.** The invariant ring has generators with ordinary rational coefficients, so the denominators lie in `C`.

**3.2 Closed orbit (Kempf–Ness).** For a real vector `v` of a representation of the compact real form `SU(2)`, the moment map
`μ(v)(ξ)=Im⟨ξv,v⟩` vanishes, because `ξ` acts by real skew-symmetric matrices. Hence `SL₂(ℂ)·v` is closed. **Correct.** The
real-closed transfer of this fixed-representation statement is definable: the note gives the invariant-plus-stabilizer-dimension
formulation. Unique closed orbit per invariant fibre (affine GIT, characteristic 0): correct.

* "Stabilizer finite or torus": the Lie subalgebras of `(K³,×)` over an ordered field have dimension 0, 1 or 3, since a 2-dimensional
  one would contain `a×b⊥a,b`. **Correct.**
* Dimension 3 makes `f` fibre-constant, hence old, hence in `F`. **Correct.**

**3.3 Transporter `w=ρ(g)w₀`, `g∈G(A)`.**
* The `π₀`-quotient of the `Stab`-torsor over `Spec A_{K̄}` is finite étale. It is trivial by the z82 §9 divisorial-unramified
  property after constant extension, plus normality of `A_{K̄}` (a UFD).
* The `G_m`-torsor is trivial since `Pic(A_{K̄})=colim Pic(A_L)=0`.
* Uniqueness of the section with `g(o)=1` holds because the units of `A_{K̄}` are `K̄*`. Galois descent then puts `g` in `G(A)`.

**Correct relative to z82 §9 / z84 §8 (v) for the current edge inventory (R2).** The marked spheres are geometrically ordinary
smooth rank-four spheres at a nonzero target, and the scalar point `o` exists because `l>0` is a PA four-square. Check:
`f(VX)=w(bX)=w₀(g⁻¹Q_*⁻¹VX)=w₀(uX)`. ✓

**3.4 Finite stabilizer: scalar patch.**
* Joint primitivity gives `d∈B` (from `n=d²` integral).
* The tests `c·w₀(yX/d)` integral are finitely many polynomial congruences with `K` coefficients. These are reflected through the
  per-place pair to `B`, PA-selected uniformly in `q`, and Hensel-corrected to `y_q`.
* CRT with 0 on the 2-part gives `n|N(a)`.
* The Hurwitz left divisor of norm `n` exists even for non-primitive `a`: peel `p` with an arbitrary norm-`p` element when `p|a`.
  `B≡ℤ`, so this is simply a true sentence. Checked numerically in check 4a.
* `bar(y₀)y_q/n = b' + bar(y₀)(y_q−a)/n` is integral at odd `q|n` with norm 1. The 2-adic loss is `≤4^{deg}`, because
  `v₂N(primitive)≤2`.

**Correct.**

**3.5 Finite stabilizer: collision.**
* At non-principal maximal ideals `𝔪` of `B[C⁻¹]`, the content valuation on `E` is a valuation (z82 §10). Its residue field has
  characteristic 0 and contains `F`.
* `w₀(y₀X/d)` has scalar coefficients integral at principal primes up to `C`, hence is integral at `𝔪`. `w₀(uX)=w(X)` is integral
  after a power of `l`, which is a unit at `𝔪∌l`.
* "The invariant fibre is one orbit with finite stabilizer" is first-order in `I(w₀)∈F^r`, so it transfers to every algebraically
  closed field containing `F`.
* Cartan step: write `z=k₁diag(t,t⁻¹)k₂`. The integrality of both ends kills the positive weights of `w̄₁'`. The Hilbert–Mumford
  limit `φ̄₀` is torus-fixed and lies in the same fibre, which contradicts the finite stabilizer. The case `w̄₁'` = only negative
  weights would put `0` in the closure and is excluded by the same fibre. I checked that the monic lattice is
  `SL₂(𝒪)`-stable and weight-graded: its image is that of `𝒪[a,b,c,d]_{≤m}`.

**Correct.**

**3.6 Torus stabilizer: orientation.**
* The projector `adj M/tr adj M` onto the kernel of the rank-2 PSD Gram `M` is right. `tr adj M` is an `SU(2)`-, hence
  `SL₂`-invariant polynomial, so it lies in `F*`. The moments on `S³` are rational.
* `D₀∈C`: a primitive axis gives a diagonal entry of value `−v_q(D₀)`, so `D₀ | c`.
* Legendre transfer (rational ⇒ integral three squares) holds because the `4^a(8b+7)` class is stable under square factors.
* `hk=kh'` with `k=h+h'` or with a perpendicular vector: correct.
* `h'y=y·(u⁻¹hu)`, re-derived using `k⁻¹h=h'k⁻¹`.
* The orientation scalar per odd `q|n` comes from a unit pivot in Smith form `(1,n)`. The ratio is 0 at 2 after the factor 4, since
  `v₂(n)≤2`.
* The Bézout combination contracts the ratios to `r∈R` with `n|r²+D'`. z82 §3.1 then gives a scalar `r₀`, since `D'∈C`.
* With `y₀` a left divisor of `h'+r₀` of norm `n`, `(h'−r₀)y₀=−n·bar(b)` (check 4b: 140 random cases, Hurwitz-integral).
* Subtracting gives `2r₀ bar(v)y₀≡0`. `gcd(r₀,n)|D'∈C`, so `2r₀` is invertible mod `n` in `B[C⁻¹]`.

**Correct.** I note that the congruence is *global* in `R[C⁻¹]`, so the non-principal `𝔪` need no separate local argument.

**3.7 §6 reserve clearing.** `a≡Dx (mod D²)`, `D²|N(a)`, and `a=b'b` with `N(b)=D²` (right divisor). Then
`(Dx)bar(b)/D²=b'+e·bar(b)` is integral of norm `l`, and since `2D` is a unit mod `l` the line is kept. **Correct.**

**3.8 Consistency checks passed.**
* In a Hamilton-rigid old tower (e.g. the first marked sphere over `T_Π`), branch 2 would produce an old nonscalar norm-`l`
  quaternion, which rigidity forbids. So the proof implies that branch 1 always holds there. This is consistent: by rigidity `g` is
  scalar, and a scalar `T₀y₀/d` on a transcendental line is impossible.
* The `P/−P` coupling in §8 is exactly branch 2: `iQ` is old.

## 4. §7: the second quaternion (the robust result)

* `N_{D₃}=a²+b²+3c²+3d²` is the determinant of the displayed matrix. The map is an algebra homomorphism with conjugation ↦ adjugate
  for every `D_r=(−1,−r)` (check 1). The LLL bound is `m⁴≤2⁶·9l⁴`, i.e. `m≤4.899l`; in general `m≤√(8r)·l`. `l|m`. Check 3 observed
  `m/l∈{1}` for `r=3` and `{1,3,4}` for `r=7`.
* Brauer: `[(−1,−3)]∉{0,[(−1,−1)]}`. The sum is `(−1,3)`, ramified at 3, and the statement is first-order, so it transfers to `K`.
  - Scalar Hamilton sphere (minus degree, then generic reduction): the composite residue is `k(C_D×C_D)`, whose Brauer kernel is
    exactly `⟨[D]⟩` (Amitsur).
  - Nonscalar spheres: the z84 §9 scaled valuation; the Brauer map into the smooth 3-dimensional quadric is injective.
  - Lines, rows, `DL`, paired edges and floors leave the residue unchanged.

  So `[D₃]∉⟨[D]⟩` persists and `⟨1,1,3,3⟩` stays anisotropic on the final residue. Rigidity follows, and with it the contradiction
  with the transcendental slope `P`. **Correct.**
* **Required framing fix.** §7 uses only (i) the edge inventory with its pole valuations, (ii) the z84 §9 setup at `l` (`T/lT` a
  field, `P` transcendental), and (iii) the z84 §4.1 Gram-LLL `U`-theorem. It does **not** use the correctness of §§2–6. State
  this, so that a later failure of §§2–6 does not appear to undercut the METHOD-CX.
* **Generalisation.**
  - A fixed finite list of ordinary types `⇒` some `D_r` outside the generated subgroup is rigid. Correct.
  - "All ordinary types, each stage finite, misses `D_r` for nonstandard `r∈C`": correct, because "`(−1,−r)` lies outside a fixed
    finite subgroup for all large primes `r≡3 (4)`" is first-order. Also `j=m/l≤√(8r)` is `C`-bounded, hence scalar.
  - The proviso that the types are ordinary is essential. A tower adding `D_r` spheres for **all** `r∈C` is exactly the
    "variable types" escape the note names.

## 5. Valid weaker / class-wide statement worth isolating (independent of NONSCALAR's construction)

**Claim (PROVED rel. z84 §§4.1, 9 and `BCM_TS_LDIV` §7.1; my derivation).** Let `T` be a signed Bézout power cut over the PA scalars
`B` of the z81 §2 shape, with integer division, satisfying the rank-four Gram-LLL theorem of `U` (z84 §4.1). Suppose `T` has a
nonscalar element. Then for every scalar cut prime `l>C`, `l≡1 (4)`, and **every** `r∈C⁺`, there is a **non-scalar** tuple with

```
a²+b²+r(c²+d²) = j·l,     1 ≤ j ≤ √(8r)     (so j∈C).
```

*Proof.*
1. By the z84 §9 digit argument there is `t∈T` with `t mod l∉k_l`.
2. The `D_r` matrix presentation over `T/lT` is valid: `i, 2, r` are units, `r<l`.
3. The column-line lattice for slope `t` has an explicit basis of determinant `±l²`.
4. Gram-LLL with `diag(1,1,r,r)` gives `m=jl≤√(8r)·l`, and `j∈C⊂B` by initiality.
5. `l²∤m`, so the vector is nonzero mod `l`.
6. A scalar vector would put a nonzero scalar column on the line `(1,t)`, forcing `t∈k_l`.

For `r=1` this is z84 §9's converse. **Consequence:** any `U`-model of this shape must break rigidity for every definite type
`(−1,−r)`, `r∈C`, at each such `l`. This is the architecture-free core of NONSCALAR §7 ("a repair must work with variable types").
It is a necessary test, not a construction obstruction for other shapes. Proposed as the FRONTIER §4 item 18 refinement (§9 below).

## 6. §8: charts

**6.1 Criterion ("exact").**
* Forward: freeze the bounded tested values (discreteness), give the unbounded ones lower bounds `≥N`, and transfer the existential
  RCF sentence to ℝ. The final ray holds by semialgebraicity. The single chart comes from the semialgebraic `β(P)=sup{N≤P: …}→∞`
  together with definable choice.
* Converse: RCF compactness with constants for all ground calls.
  - The gap tests give discreteness.
  - Open coherence makes the calls functions on the generated ring.
  - Open floor certificates give `IOpen` (Shepherdson).
  - All `∀E₁` axioms hold with witnesses in the ring, so it is a `U`-model; Kaye conservation then gives `IE₁ ⊬ ES`.

**Correct.** It is a real-closed-host analogue of `U_TRAP` §2 and `IE1_DECIDER` §11, without `DC`; no novelty claim is needed. The
sentence "this would give `U+¬ES`" is correctly conditional.

**6.2 Partial family `A₀`.** Re-derived:
* `2r_j` and `t_j` are invertible mod `l_j=1+(b_jT)²` when `2r_j|b_j`.
* The adjugate argument gives `I_j=Q_jD_{r_j}(A₀)` (check 1 gives conjugation ↦ adjugate). The basis `Q_j·{1,i,j,k}` is
  orthogonal with lengths `l,l,rl,rl`, hence LLL-reduced.
* The `l_j`-place valuation (with `V=[[1,0],[P,l_j]]·generic SL₂`) reduces to a generic point of the rank-one cone once `R,Y` are
  forgotten. This yields the two denominator checks and Gauss's lemma over ℤ.
* There is no cancellation of the top `T`-degree, since the graded ring `ℤ[T,Q]/(N_r(Q)−b_j²T²)` is a domain (rank 5).
* Bounded elements are integers.
* Additivity of degree on the integral cone gives the nonfactorization of `P`.
* The ES descent ends at the strict odd-square contradiction.

**Correct.**

**Scope fixes (required wording):**
1. The moduli are **chosen by the constructor** (`l_j=1+(b_jT)²`, with `b_j` tuned so that `2r_j` is invertible), one per type, with
   one slope `P`. A `U`-request supplies the modulus and slope adversarially.
2. The answered LLL call is on the **unreduced polynomial** congruence basis. `A₀` lacks `⌊P/l_j⌋`, so the reduced-representative
   basis that a natural floor subcall produces is not available.
3. `A₀` lacks integer division by every standard `m≥2` (already `⌊T/m⌋`), and for `m∤840` even `P mod m` is missing. In fact
   `A₀` itself fails the rank-four Hamilton line test at every standard prime `l≡1 (4)` with `l∤840` and slope `P`:
   - the input basis exists with polynomial entries, via the `SL₄(ℤ)` lift of the scalar coordinate change, so no nonscalar
     pivot needs inverting;
   - a short vector is bounded, hence an integer vector;
   - it would force `(P−c)/l∈A₀`;
   - the second denominator check rules that out.

   Finite charts can evade this by substituting `R` on a progression, as the note says for parity. Item 3 should be stated
   alongside the "division by 2" remark.

**6.3 Same-modulus caveats.** The §7 obstruction is a **same-scalar-modulus, two-type** phenomenon: rigidity of `D₃` at a modulus
where `D` has been served. §8 avoids exactly this by giving each type its own modulus. Hence **§8 is no evidence against §7-type
obstructions**, and the note rightly leaves the common-modulus test (`1+(6T)²`, `r=1,3`) open. The `P/−P` example is correct: left
multiplication by `i` (`diag(τ,−τ)`) maps line `P` to line `−P`, and the two answers differ by an ordinary unit. It is a falsifier of
independent marks only. One more coupling, which I add without deciding the open test: at a common modulus `m`,
`Z=adj M₁(Q₁)·M₃(Q₃)/m` is an integral matrix of determinant 1, by the adjugate identity of §1. Any bounded nonconstant monic
polynomial in the open test must survive these `SL₂` couplings.

## 7. First gaps (where the chain is not proved inside the note)

Listed in order of appearance. None is a found error.
1. **§2 / z81 §7 at a scalar target.** The valuation algorithm at `q≠l` with `s=l∈B` has never been reviewed in that use (z80 and
   z81 avoid scalar targets).
2. **§2 pair embedding (iv) at the marked `l`.** It is a sketch. Later steps use it through z82 §3.1 (orientation) and §4's
   reflection of tests.
3. **§2 branch-1 invariants.** The relative size group and residue host under the angular trial at a scalar target come from z80
   §9.1 by citation.
4. **§3.** z82 §9's divisorial-cover triviality and the scalar point for towers containing `DL` marks and earlier marked spheres
   (z84 §8 (v)). These are geometric and likely fine.
5. **§5.** z82 §3.1 applied in the temporary completion of the **enlarged** tower. It needs (iv) at every prime of `n`, including
   marked primes.

## 8. Conditional interfaces and their ranks

R0 = classical theorem; R1 = cross-reviewed earlier lemma used within its reviewed scope; R2 = reviewed lemma used **beyond** its
reviewed scope (the new tower or a scalar target); R3 = new in this note and re-derived here.

| interface | used in | rank |
|---|---|---|
| Kempf–Ness real-vector closedness, affine GIT, Hilbert–Mumford, Cartan decomposition over valued fields, `ACF₀` transfer | §§3–4 | R0 |
| Hurwitz divisor theorem, Legendre three squares, Amitsur conic kernel, Brauer group of ℚ | §§4–5, 7 | R0 (true in `B≡ℤ`) |
| z84 §4 / §4.1 fixed-rank (Gram) LLL in `U`; z84 §9 decoder setup at `l` | §7 | R1 |
| z81 §§3–4 invariants 1–3, power cut, ES descent; z83 §§6–8 `T_Π` queue | §§1–2, 6 | R1 |
| z81 §7 sphere valuations with **scalar** target `l` | §2 | R2 |
| z81 §12 pair embeddings at the **marked** `l` | §§2, 4–5 | R2 |
| z82 §9 cover/scalar-point property and z84 §8 (v) for the enlarged inventory | §3 | R2 |
| z82 §3.1 scalar-root orientation in the enlarged temporary completion | §5 | R2 |
| z80 §9.1 angular trial order invariants at a scalar target | §2 branch 1 | R2 |
| dichotomy, transporter, scalar patch, collision, projector/orientation, reserve clearing | §§2–6 | R3, verified |
| D₃ / finite-type / ordinary-type rigidity via pole valuations | §7 | R3, verified |
| chart criterion; partial family `A₀` | §8 | R3, verified |

All lattice statements are rank four in ambient dimension four (Gram metric), or eight (Euclidean embedding).

## 9. Required fixes and proposed master text (orchestrator's call)

1. **§0 Label.** Split it:
   - "§7 PROVED rel. edge inventory, z84 §§4.1, 9 and Amitsur (independent of §§2–6)";
   - "§§2–6 PROVED rel. the R2 interfaces listed in this review (first hostile check; not a replay of z81 §7/§12 at scalar targets or
     z82 §§3.1, 9 in the enlarged tower)";
   - "§8 criterion PROVED (compactness); `A₀` PROVED (narrow)".

   Set `Review:` to this file.
2. **§0 Scope.** Replace "every large split scalar prime in one ES-countermodel" with "every scalar cut prime `l>C`, `l≡1 (4)`, in
   one `¬ES(P)` model of the positive `T_Π` package. Not a `U`-model (§7); `l≡3 (4)` lines not served."
3. **§7.** Add the sentence that §7 does not depend on §§2–6. Add the §5 class-wide statement above, or cite it.
4. **§8.** Add the three scope items of §6.2 and the observation of §6.3 that `A₀` avoids common moduli.
5. **Triage.** METHOD-CX for the architecture "scalar norm spheres of finitely many, or all ordinary, quaternion types in z81–z84
   power cuts". FRONTIER §6, one line, merged with the z84 rigidity line if it shares the root cause.

   **Proposed line:** "Scalar-target Hamilton spheres line-marked at every split cut prime (`NONSCALAR` §§2–6, rel.) still fail
   rank-four Gram-LLL for `(−1,−3)`. Finitely many or all ordinary quaternion types leave some `(−1,−r)`, `r∈C`, rigid (§7)."

   **Optional FRONTIER §4 item 18 refinement:** "…and must break rigidity for every `(−1,−r)`, `r∈C` (`a²+b²+r(c²+d²)=jl`, `j≤√(8r)`,
   nonscalar), not just for four squares (`NONSCALAR` §7; review §5)."

   STATUS delta: none (agree).

## Appendix: replay of the throwaway checks (not committed as a script)

Exact integer/rational Python, run with `uv run --offline --no-project python`, under `ulimit -v 6000000`, in under a minute:

1. For `D_r=(−1,−r)`, `r∈{1,3,7}`, and `l∈{13,29,37,61}`: on 200 random pairs, the matrix
   `[[a+τb, c+τd],[r(−c+τd), a−τb]]` is multiplicative mod `l`, conjugation maps to the adjugate, and `det≡N_r`.
2. Hamilton at `l∈{13,17,29,37}`: each of the `l+1` column-lines contains exactly 8 norm-`l` Lipschitz points.
3. `D₃`/`D₇` line lattices at primes `101≤l<400`, `l≡1 (4)`, 6 random slopes each: exact `3/4`-LLL in the metric `diag(1,1,r,r)`
   gives a first vector with `l|m` and `m<√(8r)·l`. Observed `m/l∈{1}` (`r=3`) and `{1,3,4}` (`r=7`).
4. a. For random small `a` (including non-primitive), every divisor `m|N(a)` with `m<60` admits a left Hurwitz divisor of norm `m`.
   b. For a pure `h'≡0 (4)`, `n` odd, `r₀²≡−D'`: `(h'−r₀)y₀∈nH` for the left divisor `y₀` of `h'+r₀` (140 cases).

These checks confirm the identities used. They cannot test the nonstandard tower constructions.
