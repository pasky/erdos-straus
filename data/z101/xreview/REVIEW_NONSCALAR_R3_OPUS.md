# Cross-lab hostile review R3 (Claude Opus): z101 `notes/z101/NONSCALAR.md` §§14–19 at 65404e722

Reviewer: Claude Opus 5.5.
* **Assigned range:** `git diff d63444ee5 65404e722`. It contains two commits, b8fa302bf (§§14–19) and 65404e722 (label fixes after my R2 review).
* **Cross-checked against:** z83 `IE1_DECIDER` §7, the source of the "uniquely specified branch" pullback, and the two earlier reviews (`66d270aab:…/REVIEW_NONSCALAR_OPUS.md`, `059bfccfa:…/REVIEW_NONSCALAR_R2_OPUS.md`).
* **Limits:** STOP was absent at the start and at the end. One throwaway sympy/integer script was run (not committed).

## 0. Verdict

**§§14–19: ACCEPT as PROVED *relative to* the extended interfaces listed in §6 below. No mathematical error found, and no substantive gap that
needs an early report.** Every new algebraic step that is internal to the note re-derives, and several replay exactly (§7). The result is a
*relative* theorem whose weight rests on the R2 uses of z81 §3/§12, z82 §§3.1, 9, 10 and z83 §7 in an enlarged edge inventory. None of these has had an
independent replay, as the note's §17 "Limits" says. Required fixes are labels only.

**Prior §§10–13 fixes (my R2 review): all applied.**
* §0 now has a separate "Round 2 charts" label. It names the §8 growth/denominator checks, the §3 closed-orbit transfer and z79 §11, and states that these are independent of the
  §§1–7 chain and limited to fixed finite moduli and ordinary r.
* The §10 and §11 labels cite the R2 review.
* §12 makes properness primary in the finite case.
* §13 spells out the z81 §4 closing step (a vanishing constant term; `4≤3`) and z79 §11.
* §10 states that the denominator and nonfactorization checks carry over.
* The Review field cites `REVIEW_NONSCALAR_R2_OPUS.md`.

| part | verdict |
|---|---|
| §14 statement, pole motivation `(−2,−5)` | correct (Hilbert symbol at 5 = −1; all `(−1,−r)` split at 5) |
| §14.1 splitting, unimodular lift, `Q_*` of norm `km`, `I♭` and its local generators, det `(km)²` | correct |
| §14.2 single-`y` mark on the whole rough support, stereographic auxiliary lines, uniform `C` loss | correct **rel.** z81 §3 "first digit zero" device and z81 §12 pairs (R2) |
| §15 transporter, scalar basis selection device, comparison over `S`, finite branch via harmonic extension | correct; selection device sound (per-prime internal formula + PA CRT) |
| §16 torus: weighted projector, `D₀∈C`, Cassels small zero, minor identity, orientation, `2ρ₀` comparison | correct; identity verified symbolically, minors on integer toys |
| §17 exact descent `DWR⁴=UR⁴+D²R⁴`, `I♭⊆I⊆I♭/k`, Gram-LLL transfer and cut bounds | correct |
| §18 smooth moduli: index split `k=k₁k₂`, branch `λ`, z83 §7 transfer, `g=f(Z)f(−Z)` loss bound | correct **rel.** z83 §7 used beyond its reviewed one-line setting (R2) |
| §19 right lattices via column module | correct; square-determinant claim checked on toys |

## 1. §14: statement and reference lattice

* **Splitting.** Take `i↦[[0,−α],[1,0]]` and `j↦[[x,αy],[y,−x]]` with `x²+αy²=−β`.
  * The map is an algebra homomorphism with det = norm (sympy).
  * The four images have determinant **`4αβ`** (sympy, after imposing the relation), so it is invertible mod `m²` exactly when `gcd(m,2αβ)=1`.
  * Solvability mod `m²` is cleanest as the transfer of the true sentence "∀α,β,m with `gcd(m,2αβ)=1` ∃x,y: `x²+αy²≡−β (mod m²)`". That is equivalent to the note's
    per-prime Hensel and PA CRT argument (optional wording).
  * The lift of `SL₄(B/m²)` to `SL₄(B)` likewise transfers from ℤ.
* **`Q_*`.** It is the first vector of Gram-LLL in `B` on the horizontal-line lattice. Its norm is divisible by `m` (det ≡ norm mod m and the columns lie on one line) and is
  `≤√(8αβ)·m`, by the `n=4`, `δ=3/4` bound `|b₁|²≤2^{3/2}·vol^{1/2}` with `vol=αβm²`. So `k∈C`. In the rough case `(k,m)=1`.
* **`I♭`.**
  * At `q|k`, `q∤m`: `I♭_q=Q_*D(𝒪_q)`, by `x=Q_*·(bar(Q_*)x)/(km)` with `m` a unit. This needs only that `D(𝒪)` is an order, so it holds even at
    `q|2αβ`, as the note says.
  * At `q|m`: `I♭_q=V_qD`, with split columns `(1,a),(0,km)`.
  * The scalar kernel mod `k` (reserve digits), its Hermite preimage of det `k²`, and the "same coefficient basis spans over `R_A`" step are all correct. **Total
    det `(km)²`.** ✔
* **Pole motivation.** `(−2,−5)_5=(−2/5)=−1`, so this algebra is ramified at 5. `(−1,−r)` splits at 5 because −1 is a square there. For a finite list the statement is first-order. ✔

## 2. §14.2: marking and uniform loss (rough moduli)

* **The single old quaternion `y`.** With `φ(y)≡[[1,0],[a,km]] (mod m²)` we get `N(y)=mc`, `c≡k (m)`.
  * At each `q|m`, `V_q⁻¹y=1+m·(integral)` is a unit, because the exact local splitting agrees with the scalar one to `m²`.
  * The substitution `Q=yW`, with `N(W)=k/c` a unit and the reduction quadric smooth (`q∤2αβ`), defines the generic monic-minimum valuation **at all `q|m` at once**.
  * New values are minima of old coefficient profiles, which is a PA fractional gcd.
  * This correctly avoids an external per-prime profile table. ✔
* **Stereographic parametrisation.** `X=((1−A)/D,2z_j/D)` with `D=1+A`, `A=αz₁²+βz₂²+αβz₃²`. We have `N(X)=1` and `z_j=X_j/(1+X₀)` (sympy).
  * The field `K(X)=K(z)`, so "adjoin only the sphere upstairs" is coherent.
  * Freezing `D` as a unit by serving the partial denominators first with digit 0 is the z81 §4 device (`1+LZ`) used on new edges (**R2**).
* **Uniform loss.** This step uses:
  * the backwards free-line coefficient bound;
  * a nonzero maximal minor of the birational coefficient map, whose determinant is an integral polynomial in `α,β`, hence in `C∖0`.

  This gives one `C` loss off `m`. Roughness puts the whole support of `m` outside the reserve, so "auxiliary and final valuations agree on the
  reserve" holds. ✔
* **Success branch.** `I♭=QD(R_new)`, because `Q` is a local generator everywhere and `Q⁻¹=bar(Q)/(km)` has a scalar denominator. The latter step uses z82 §10 content
  valuations at nonprincipal maximal ideals (**R1/R2**).

## 3. §15: obstruction and the scalar basis selection device

* **Transporter.** The §3 argument carries over to the parametrised compact form `SL₁((−α,−β))`, `α,β>0` in the real closure. "Real vectors have closed
  orbits" is a first-order RCF statement uniform in `(α,β)`, and invariant generators have coefficients in `ℚ(α,β)⊂F`. ✔ The z82 §9 geometric inputs (UFD, units, scalar point 1, covers) for this constant smooth quadric are **R2**. Geometrically it is `SL₂`, so I expect them to hold.
* **Selection device.**
  * Triangularize over the temporary Bézout completion. The diagonal entries divide `n²`, hence are scalar (factor calculus).
  * The integrality conditions are invariant under integral unimodular base change, so they hold on the triangular basis.
  * Per prime `q` of the cleared scalar denominator, z81 §12 pair embedding and reflection give a **scalar** off-diagonal solution mod the full `q`-power. "Solvable mod
    `q^e`" is an internal formula, so PA CRT over the (possibly nonstandard) support is legitimate.
  * This is **not** the illegitimate external per-prime profile patch that §14.2 warns about. ✔
* **Comparison.**
  * At content valuations of `B[C⁻¹]` (`2,α,β` units) the coordinate order is `M₂(𝒪)`.
  * Right ideals of `M₂(𝒪)` over a valuation ring are `Y·M₂(𝒪)`, by Morita and the fact that f.g. torsion-free modules over a Bézout domain are free.
  * Local equality then gives `H⁻¹H₀∈GL₄(S)` by z82 §10. ✔
* **Finite branch.**
  * Harmonic extension: for the Laplacian with matrix `M⁻¹`, `Δ(N^s f_j)=2s(2j+2s+2)N^{s−1}f_j` (sympy, `j=2,3`, `s≤3`). The change of basis has coefficients in `F`.
  * (3) is integral up to `C` and survives integral base change. `w₀((Y/d)X)` and `w₀((Y₀/d)X)` are both integral with `N(Y/d)=1`.
  * The collision step (§4 Cartan, or properness of `G→G/H` for finite `H`, as in §12) gives `Y⁻¹Y₀∈GL₂(𝒪)`. ✔ Optional: cite properness here too.

## 4. §16: torus branch (exact pieces verified)

* **Projector and `D₀`.** The orthogonal projector onto `h` in `diag(α,β,αβ)` has diagonal `M_ii h_i²/D₀`. A primitive coordinate then gives `D₀|αβ·c`, so `D₀∈C`. ✔
* **Cassels.** An isotropic integral quadratic form in `n` variables has a zero with `max|x|≤(3H)^{(n−1)/2}` (Cassels 1955). For fixed `n=4` this is first-order, so it transfers to
  `B`. The form is isotropic over `K` via `h`. The coordinates of the small zero are in `C`, and `w≠0` by definiteness. Equal-norm pure quaternions are conjugate (Skolem–Noether). ✔
  Optional: state the explicit bound.
* **Identity.** For all quaternions in `(−α,−β)`:

  `(a·b̄)z + z(b̄·a) = 2⟨b,z⟩a − 2⟨a,z⟩b + 2⟨a,b⟩z`.

  This was checked symbolically; the residual is exactly `2⟨a,b⟩z`. Here `⟨h′y,y⟩=N(y)⟨h′,1⟩=0`, so the note's identity holds. ✔
* **Minors.**
  * The consequence `2αβ·(a_k b_l−a_l b_k)≡0 (mod n)` was tested on 63 integer instances with integral `h′=y h_q y⁻¹`, for `(α,β)∈{(1,1),(1,3),(2,5),(3,7),(6,5)}`.
    There were **0 violations**.
  * There is no unit-pivot assumption at `q|2αβ`. ✔
* **Orientation.** `ρ` via a Bézout combination of jointly primitive entries (the horizontal gcd divides `n²`, a scalar). Then `n|ρ²+N(h″)`. The scalar `ρ₀` comes from z82 §3.1 (**R2**).
  * Conjugating and subtracting gives `2ρ₀ȲY₀≡0`. Here `gcd(ρ₀,n)|N(h″)∈C`, so `2ρ₀` is invertible after inverting `C`. ✔

## 5. §§17–19

* **§17.** `D²R⁴⊆DWR⁴` (as `DW⁻¹` is integral) and `DW≡U (D²)` give `DWR⁴=UR⁴+D²R⁴`, which is scalar Hermite. ✔
  * `kI⊆I♭⊆I` and the intermediate module have scalar descriptions via reserve representatives mod `k`. ✔
  * Left multiplication scales the `M`-Gram by `N(T)∈B⁺`, so Gram-LLL in `B` transfers. ✔
  * Cut bounds: each squared length is ≥1 and their product is ≤ const·`(αβ)²m⁴`, with the transform via the adjugate. `j≤√(8αβ)`. ✔
  * The witnesses come from a finite temporary-completion prefix, which is the §2 pattern (R2, as before).
* **§18.**
  * `k=k₁k₂` and `m′=mk₁` give `kI⊆I♭⊆I` with det `(km)²`, and `v_q(km)=v_q(m′)` on the support. ✔
  * `km/N(y)=1/(1+(m′)²t/(km))` with `v_q((m′)²/(km))=v_q(m′)>0`, so the branch `λ≡1` is unique (odd residue characteristic) and `V_q⁻¹yλ` is an integral unit
    of norm 1. ✔
  * z83 §7 transfer: the pattern matches z83 §7's (one uniform branch polynomial, provisional free-line field, ACVF QE for value candidates and the disc-invariant digit test).
    Here there are three free lines and a degree-2 branch instead of one line and a degree-1 lift (**R2**, plausible).
  * **Smooth scalar loss, verified line by line.**
    * `f(−Z)` has the same monic minimum, because `Z↦−Z` is integral.
    * `g=f(Z)f(−Z)` has old-field coefficients, since they are even in `λ`.
    * Its minimum is exactly `2μ_q`, because the reduction of `N(Z)=1` is a domain (`q∤2αβ`).
    * The backwards estimate gives `v(g(Z))≤2μ_q+v_q c`.
    * The factors give `v(f(Z))≥0` (arithmetic) and `v(f(−Z))≥μ_q`.

    Together these give `μ_q≥−v_q(c)`, uniformly in `q`. This is the key new step and it is **correct**. It does not need the provisional valuation to be generic on the sphere,
    as the note says.
* **§19.**
  * `I⊇m²R⁴` by adjugates, and `LR⁴⊆I` (`m²|L`).
  * Right ideals of `M₂(R/L)` correspond to column submodules (matrix units). The preimage `J⊆R²` has a two-column basis by Bézout.
  * `det A=(det C)²` locally, and the scalar determinant coprime to `2αβ` is a square.
    * Integer toys: every right ideal `yD+mD` (48 cases, `(α,β)∈{(1,3),(2,5),(3,7)}`, `m` prime ∤ `2αβ`) has square determinant.
  * `C′=C·diag(1,k₁)` and the `k₂` condition reproduce §18 with the local generator `C·diag(1,k)`. ✔
  * The limits stated (a scalar determinant, a splitting, a right action of the full coordinate order, no general forms) are accurate.

## 6. Interfaces beyond established results (the weight of the theorem)

R1 = reviewed lemma used inside its reviewed scope. R2 = reviewed lemma used beyond it. R3 = new here, re-derived in this review.

| interface | where | rank |
|---|---|---|
| Cassels small zeros; Skolem–Noether; Fischer decomposition; Morita for `M₂`; LLL bound; `SL₄` lift and local solvability (transfer from ℤ) | §§14,16,19 | R0 |
| z81 §3 free lines and the "serve first with digit 0" freeze for `D=1+A` on new edges | §14.2, §18 | **R2** |
| z81 §12 pair embedding at marked places (rough and smooth), and reflection in the selection device | §§14.2,15,18 | **R2** |
| z82 §9 UFD/unit/scalar-point/cover properties for `SL₁((−α,−β))` with nonstandard `α,β∈C` | §15 | **R2** |
| z82 §10 content valuations (generator/inverse, comparison over `S`) | §§14.2,15,16 | R1/R2 |
| z82 §3.1 scalar root `ρ₀` in the enlarged temporary completion | §16 | **R2** (already flagged in review 1) |
| z83 §7 uniquely-specified-branch profiles/digits with three provisional lines and branch `λ` | §18 | **R2** |
| z84 §8 interface (i)–(v) insertion of the new sphere edges; temporary-completion prefix pattern of §2 | §§14.2,17 | **R2** |
| selection device; minor identity; `g=f(Z)f(−Z)` loss; column-module reduction; exact descent | §§15–19 | R3, verified |

## 7. Exact narrow pieces replayed (sympy / exact integers)

* The split map for `(−α,−β)` is multiplicative, has det = `N`, and its basis det is `4αβ`.
* Stereographic `N(X)=1` and its inverse.
* The general §16 identity with residual `2⟨a,b⟩z`.
* The Fischer formula.
* The §16 minor divisibility (63 instances, 0 violations).
* §19 square determinants (48/48).

These confirm the internal algebra. They cannot test the nonstandard-tower interfaces in §6.

## 8. Fixes

**Required (labels):**
1. The §14 Result header and the §0 "Round 2 power cut" line should list the R2 interfaces of §6 explicitly: z81 §3 freeze on new edges, z81 §12 at
   marked places, z82 §§3.1, 9, 10 in the enlarged inventory, z83 §7 beyond its one-line setting, and the z84 §8 insertion. At present §0 names only "z83
   unique-branch transfer", and §14 names "z84 §8 interfaces, their extensions". This matches the review-1 convention (relative to named R2 interfaces).
2. §0 Review field: cite this file for §§14–19.

**Optional:**
3. §14.1: phrase the splitting and the `SL₄` lift as transfers of true ℤ-sentences.
4. §15: give properness of `G→G/H` as the collision proof, as in §12.
5. §16: give Cassels' explicit bound.
6. §15: state in one sentence why the per-prime reflection plus PA CRT in the selection device is legitimate (internal formula), in contrast with the §14.2 warning.

## 9. Not checked

* An independent replay of the R2 interfaces in §6. Those are the stage lemmas of z81/z82/z83/z84 in the enlarged inventory, which this review reads only at the level of their
  interfaces.
* The full z84 §8 bookkeeping for a model with all tasks queued.
* Priority.

No provider, auth or quota error occurred.
