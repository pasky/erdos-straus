# Cross-lab hostile review R2 (Claude Opus): z101 `notes/z101/NONSCALAR.md` §§10–13 at d63444ee5

Reviewer: Claude Opus 5.5. I am a fresh reviewer, not the author of the first audit.

**Assigned material**
* The diff `git diff 768a09e63 d63444ee5 -- notes/z101/NONSCALAR.md`: new §§10–13, the §0 "Round 2" line, the Review line and the §8 pointer.
* As prerequisites: `git show d63444ee5:notes/z101/NONSCALAR.md` (§§0–9) and the first audit `git show 66d270aab:data/z101/xreview/REVIEW_NONSCALAR_OPUS.md`.
* For the ES specialization, `notes/z81/FAREY_PROOF.md` §4, to see which lemma §13 reuses.

**Scope of this review**
* Audit only. No new research, no master edits, no U / actual-ES broadening.
* The STOP file was absent at the start and at the end.
* One throwaway sympy script (§6) ran under `ulimit -v` 4 GB. It is not committed.

## 0. Verdict

**ACCEPT with label fixes. I found no mathematical error in §§10–13.** Each step of the same-modulus pole argument (§10), the floor
and line steps (§11), the torsor descent with punctures (§12) and the closure, prime and ES checks (§13) re-derives. The decisive matrix
identities replay symbolically.

**Independence from the §§1–7 chain.** Round 2 is **independent of the fragile R2 chain of §§1–7**. That chain consists of the PA cut, z81 §7/§12 at scalar
targets, and z82 §3.1/§9 in the enlarged tower. §§10–13 use only polynomial places over ℚ, classical algebraic geometry and
invariant theory, Shepherdson, and three campaign lemmas already reviewed (§5 below). This makes the Round 2 result more robust than
§§2–6, and §0 should say so.

| part | verdict |
|---|---|
| §10 common modulus, independent angles iff no collision of `(r/s², h/s)` | **correct** (PROVED, rel. §8 growth/denominator lemmas) |
| §10 collision repair | **correct**, including the `2r_*\|b` claim and the Bézout division by the scale |
| §11 stage, hull invariant, floor step, line step | **correct** |
| §12 claim (`g∈G_r(B)`, `ε(g)=1`) and local correction | **correct**; the puncture argument is the right one and is needed |
| §13 IOpen, `P` prime, `m` prime, ES exclusion, no Bézout | **correct**, rel. z79 `IE1_BASE` §11 (strict types at odd squares) |
| scope statements ("not Bézout or U", fixed finite moduli, ordinary `r`) | **accurate**; see §4 for sharpening |

## 1. §10: one modulus, several algebras (re-derived)

* **Reduction to `w`.** A bounded chart element is independent of `R,Y` by the §8 growth argument, which the first audit checked. All generators lie
  in `ℚ[T,1/m,P][Q]` and `X_j=bar(Q_*)Q_j/m`. So `f=w(X)` with coefficients in `ℚ(i)(T)`, which can have poles only at `t=±i`.
  * The coefficients are bounded at `∞` because `Q_*/√m` is an `N_r`-isometry whose limit rotation is invertible, and fresh angular residues forbid
    cancellation.
* **At `t=i`.** `u=1+it` is a simple zero there and `v=2`. `M_i(Q_*)=diag(u,v)` and `B_j=[[1/u,0],[p_j/v,u]]`. The quotient generators are integral at this place
  because `M_t−M_i` is a multiple of `t−i` and `v_u(m)=1`.
  * The factorisations `B_j=L(zh_j)L(zs_jP)diag(1/u,u)=L(zs_jP)diag(1/u,u)L(h_j/m)` and
    `L(zsP)=Ad(diag(1,s))L(zP)` hold (sympy, §6).
  * In the Sym^d model the `x^d` coefficient is `Σc_a u^{−a}(P/v)^{d−a}`, also verified. Gauss in the residue-transcendental `P` separates
    the powers of `P`, so `ord_u c_a ≥ a`. Hence `w` is regular and its reduction is the extremal-weight vector, which is killed by
    `Σ E_j/s_j`.
  * Complete reducibility and the constant change of basis cost nothing, because the valuation is trivial on `ℚ̄`.
* **At `t=−i`.** `M_{−i}=J M_i J⁻¹` with `J=[[0,1],[−r,0]]`, and `Ad(J)(E/s)=−(r/s)F`, both verified. So `w` is also killed by
  `Σ(r_j/s_j)F_j`.
  * `w` is now regular everywhere and bounded at `∞`, so it is constant in `T`. Its reductions are therefore `w` itself.
* **Lie argument.** The bracket is `Σλ_jH_j`, with `λ_j=r_j/s_j²`. Iterating `ad` gives `Σλ_j^nE_j/s_j` and the analogous F-sums.
  * Vandermonde then gives the twisted-diagonal `sl₂` of each λ-class. The class elements `Σ E_j/s_j` and `λΣ s_jF_j` match `Ad(diag(1,s_j))`.
  * For `r=1,3`, `s=1` we get two full left groups. They act transitively, so `w` is constant, and evaluation at
    `T=R=0, Y=1, Q_j=1, m=1` makes it an integer.
* **Offsets.** Invariance under the class groups moves the left factors away, so `w((L(h_j/m)Z_j))` is integral, with `v(1/m)=−1` and
  constant coefficients. This forces `Σh_jF_j`.
  * Projecting by the class `H` and bracketing with the class `E` gives the weights `h_j/s_j`. A second Vandermonde step separates the individual
    slots when (2) is distinct. **Correct.**
* **Collisions.**
  * `φ(a,b,c,d)=(a,b,μc,μd)` with `μ=s_k/s_j` is an isometry and an algebra isomorphism `D_{r_k}→D_{r_j}` (because `μ²r_j=r_k`). It satisfies
    `M_{r_j}(φQ)=diag(1,1/μ)M_{r_k}(Q)diag(1,μ)`, verified. So the slope maps to `p_k/μ`, which equals `p_j` iff `h_j/s_j=h_k/s_k`.
  * Class repair: `2de_j²|b` for all j implies `2d·lcm(e_j)²|b`, so `2r_*|b` holds.
  * The first quotient is divided by `μ`, which is legitimate because `μN₁=m q₁^*` and `1=m−μ(b/μ)bT²` give `N₁/m=N₁−(b²/μ)T²q₁^*∈A`. This is
    exactly the "explicit polynomial Bézout" the note invokes. **Correct.**
* **Consistency with the first audit's §6.3 coupling.** `adj M₁(Q₁)·M₃(Q₃)` has all entries divisible by `m` in the
  polynomial `t`-presentation (sympy). The resulting chart matrix is integral but **unbounded**: its entries are of size `m`, since `t`-matrices are not
  homomorphisms over the field. In the constant-`i` presentation it would be bounded but integral only at one root, because the two roots differ by
  `Ad(J_r)` and `J_1≠J_3`. This is exactly the λ-mismatch. So there is no contradiction with §10, and the open question in §8 is correctly
  closed.

## 2. §§11–12: the IOpen chart ring

* **Arithmetic ring `{f∈B: v_p(f)≥0, ε(f)∈ℤ}`.** This is a subring with `Frac` equal to `Frac B`.
  * Discreteness follows from the hull invariant plus `ε`.
  * `T/n` belongs to the ring for every ordinary `n`, which gives the inverse `(1−m)/n` of `n` mod `m`.
  * `t` is a unit mod `m`, by `t·(−t)=1−m`.
  * The seed invariant holds: drop `R,Y`, then `v_p≥0` gives `ℚ[T]`, and bounded gives a constant.
* **Floor step.** The re-expansion coefficients of `Σb_i(α−ξ)^i` in `ξ` are bounded by residue genericity. `b_e` is then a nonzero rational and
  `h=−b_{e−1}/(eb_e)` is within a bounded distance of `α`. Integrality holds because nonzero rationals are units at polynomial places, and `h−ε(h)+n` is a floor.
  * In the other branch `θ` is a new floor.
  * **Correct.** The note's remark that this fails at arithmetic primes is apt.
* **Line step.** `(t−ι)(t+ι)=m` with `v_p(t+ι)=0` gives the full-precision congruence. The quotient lies in `B[X]`, is integral at every `p`, and
  `ε(m)=1`. `Q` is in the ring with `N_r(Q)=m` and `ε(Q)=(1,0,0,0)`.
  * The residue field stays purely transcendental over `k_p`:
    * Gauss steps are rational, and so is `G_r` at `p|m`, which is split because `t²=−1` in `k_p`.
    * At `p∤m` the norm-one quadric has the rational point 1.
  * The value group stays `ℤ`.
* **§12 obstructed line.** The violator gives bounded coefficients, and its invariants are bounded and integral, hence rational.
  * The image lies in the closed orbit of `w₀=ε(w)`: Kempf–Ness for the compact `G_r(ℝ)`, both vectors real, and a unique closed orbit per fibre.
  * The stabilizer is defined over ℚ, so `h` is rational and `L` is imaginary quadratic.
  * **Finite quotient.**
    * Geometric π₁ is that of the punctured `T`-line. The product formula holds in characteristic 0, and `SL₂` and `𝔸ⁿ` are simply connected.
    * Unramified at each puncture: over the henselized `v_p` the torsor is `b`-isomorphic to the pullback of the smooth orbit torsor at the integral point
      `w(b·)∈O(𝒪)`. An `e`-th root of a value-1 element cannot exist in an unramified extension of a strictly henselian field with value group ℤ.
    * So the cover is trivial over `𝔸¹`, and the identity sheet at the rational point `ε` descends.
    * This is where the punctures matter. The note is right that the §3 constant-units argument alone would be wrong here.
  * **Torus.**
    * `Pic(B⊗L)=0`: Nagata at a matrix entry of `SL₂`, Hochschild–Serre and Hilbert 90 for `L`, then adjoin `T` and localize.
    * `B*=ℚ*·∏p^ℤ`, so the class is `λ=c∏p^{n_p}`.
    * At field places, local triviality up to a unit forces `n_p` even, because the extension stays unramified on a purely transcendental residue.
    * At split places `p=N(p₊)` with `p₊` a unit.
    * `c=λ(0)` is a norm because the identity lies in the fibre at `ε`.
    * **Correct.**
  * **Local correction.**
    * Finite case: properness of `G→G/H` puts `u` in `G(𝒪)`. This replaces the PA-setting §4 collision and is cleaner.
    * Torus case: `u⁻¹hu` is integral through the regular function `gH°↦ghg⁻¹` on the finite sheet. The `h`-stable lattice is the sum of its eigenlattices
      with exponents `±n`.
      * Field place: the semilinear Galois action, twisted by a constant integral cocycle, swaps the lines, so `n=0`.
      * Split place: use `(p₊/p₋)^{±n}`, with `ε=1` and units at the other places. For `m=1+36T²`, `p_±=1±6Ti` (verified).
    * `V⁻¹Q=(k⁻¹u)⁻¹` is integral at every `p`, so `Q=Q_*gk` is an old answer on the line with arithmetic quotients. **Correct.**

## 3. §13 closure (re-derived)

* **IOpen.** Shepherdson's criterion applies: the union is an integer part of its real closure, and every target lies over a finite stage under a fair countable queue.
* **`P` prime.** `B=B'[R]` with `P` linear in `R`, so `B/(P)` is a domain. `v_p(P)=0` and `ε(P)=1`, so a factor `f=Pf'` keeps `f'` in the ring.
* **`m` prime.** The ideal `mA` is the `v_m`-kernel, since `f/m` keeps the other places and `ε`. The quotient is a domain, and correctly not claimed to be a field.
* **ES descent.**
  * For each pole/degree valuation (θ, Y, T, group coordinates with integral leading cones), the nonconstant terms' reciprocals would sum to zero. Positivity
    forbids that, so all three terms survive.
  * The terms then land in `ℚ[R]` with `ε`-integral constant terms.
  * `P=M²` with `M≡1 (840·den)` gives integer values, each coprime to `M` or divisible by `M²`.
  * This is the z81 §4 pattern ending in z79 `IE1_BASE` §11.
* **No Bézout.** A common divisor of `T,R` is a `B`-unit `c∏p^{n_p}` with all `n_p=0`, hence an ordinary integer. Since `2d` also divides both, no gcd exists.
  **Correct.**

## 4. Scope, barriers and what is assumed beyond reviewed sources

**Assumptions beyond reviewed sources.** All of these are R0, classical:
* étale π₁ product formula in characteristic 0 and simple connectivity of `SL₂`;
* the norm sequence for `R¹_{L/ℚ}G_m`, Shapiro, Hilbert 90, Hochschild–Serre for Pic, Nagata's UFD criterion;
* complete reducibility of `SL₂`;
* Shepherdson's criterion;
* henselization ⊂ completion for rank-one fields;
* compactness for realizing real orders with prescribed residues.

**Campaign inputs (R1, reviewed):**
* the §8 growth argument and second denominator check (first audit §6.2);
* the §3 Kempf–Ness/RCF closed-orbit transfer (first audit §3.2);
* z79 `IE1_BASE` §11 (strict Type I/II impossible at odd squares), via the z81 §4 pattern.

Nothing else in Round 2 uses the PA cut, z81 §7/§12, z82 §§3.1, 9 or z84 interfaces.

**Barriers.**
* The ring lacks Bézout, so it is not an `IE₁⁻` model (FRONTIER: `IE₁⁻` proves signed Bézout) and not `U`. This is the z79 §§7–8 domain-landing
  obstacle, as the note says.
* It serves only a **fixed finite list of moduli** `1+t_a(T)²`, chosen in advance, and only **ordinary** `r`. Neither ring-valued moduli
  (every prime element `≡1 (4)`) nor nonstandard `r` are served.
* So §7's obstruction and the class-wide test (first audit §5) are **not contradicted**. They are about signed Bézout PA power cuts, and they need every
  scalar cut prime and every `r∈C`.
* What Round 2 does show: same-modulus, multi-type quaternion line answers with arbitrary nested slopes are **not by themselves rigid** in an
  `IOpen` chart. §7-type rigidity is an artifact of the Bézout/PA-cut architecture or of fixed type lists, not of line charts per se.
* Existing `IOpen ⊬ ES` results (z58 Thm 6.2; z80 models with Bézout) remain the stronger unprovability facts. §11 is a METHOD-CX about which
  tests the §7 obstruction can and cannot be blamed on.

**Triage.** METHOD-CX, with STATUS delta none (I agree). At most one FRONTIER §6 line, merged with the NONSCALAR §7 line, for example:
"…; conversely an `IOpen` chart ring (no Bézout) answers every ordinary type and every nested slope at one modulus `1+(6T)²`
(`NONSCALAR` §§10–13), so the rigidity needs Bézout/PA-cut or fixed types."

## 5. Fixes

**Required (labels only):**
1. §11 Theorem and the §0 Round-2 line: replace "PROVED rel. classical inputs" with "PROVED rel. classical inputs and the reviewed campaign lemmas §8
   (growth/denominator), §3 (closed-orbit transfer), z79 `IE1_BASE` §11 (strict types at odd squares)". Add "independent of §§1–7 / the R2 chain".
2. The §0 Review field and the §10/§11 "no review yet / unreviewed" tags: cite this file for §§10–13.

**Optional:**
3. §12, finite case: make the properness argument primary. The cited "§4 collision" was written for the PA/C-denominator setting.
4. §13: state explicitly the z81 §4 closing step (at least one constant term is zero, and 4>3 rules out all three multiples of `M²`), and cite z79 §11.
5. §10: spell out in one sentence that the §8 second denominator check and the nonfactorization argument carry over with the marks at `t=±i`.
6. §0 Round-2 scope: add "fixed finite moduli list; ordinary `r` only; not ring-valued moduli or `r`".

## 6. Replay (throwaway sympy, not committed)

Verified symbolically:
* `M_i` is multiplicative with `det=N_r` for `r∈{1,3,7,r}`.
* `M_{−i}=JM_iJ⁻¹`.
* `M_i(Q_*)=diag(u,v)`, and both `B_j` factorisations including `L(h/m)` on the right.
* The twist `Ad(diag(1,s))`, and `Ad(J)(E/s)=−(r/s)F`.
* The Sym^d `x^d` coefficient formula (d=3).
* The collision transport `M_{r_j}(φQ)=diag(1,1/μ)M_{r_k}(Q)diag(1,μ)`.
* Divisibility of `adj M₁·M₃` by `m` under the line congruences.
* `1+36T²=(1+6Ti)(1−6Ti)`.

All passed.

## 7. Not checked

* Kempf–Ness transfer details: I accepted them from the first audit.
* The precise positivity bookkeeping of the degree descent on the `G_r` quadrics: I accepted it as the standard z81 pattern.
* Realisability of the real orders by compactness: I checked it as a sketch only.
* z79 `IE1_BASE` §11 itself (cited).
* Priority and novelty against outside literature.
* §§1–9 beyond the prerequisites needed here.

No provider, auth or quota error occurred.
