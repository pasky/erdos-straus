# Hostile cross-lab review — z123 RAMIFY (§§1–2), commit eebff35cd

Reviewer: Claude Opus (side agent z123-rramify). Author lab: Astra (GPT).
Object: `git show eebff35cd:notes/z123/RAMIFY.md`. The diff d9d8e4c6e..eebff35cd touches only this file. There are no scripts or data.
Inputs read: RAMIFY §§0–2 in full; EISEN (`notes/z114/EISEN.md`) §§0, 5, 6, 8, 9 and 10, to check the cited conventions and the decoder.

**Verdict: ACCEPT-WITH-FIXES.** All fixes are form or exposition. I found no mathematical error in §§1–2.
**Triage: NULL** (the note's own triage line should be normalised to this; see fixes). **STATUS delta: none** (agreed).
**Claimed proof of ES:** none. Nothing in the note claims ES, Type II or eventual ES, and the scope sentences say so correctly.

## 1. What was checked by hand, line by line

**Invariance and slits (§1 preamble).** I checked these identities:
* `|θ₃(−1/z)|² = |z||θ₃(z)|²` and `Im(−1/z) = y/|z|²` give S-invariance of `u`.
* ρ-invariance holds because `θ₃(−z̄)` is the complex conjugate of `θ₃(z)`.
* Γ(2) lies inside the theta group.
* S maps the line x=1 to the arc on (−1,0) and x=−1 to the arc on (0,1). So the reflections in the lower sides are S-conjugates of the reflections in the verticals.
* Hence the gradient is tangent along all Γ(2)-images of the sides. ✓

The orientation matches EISEN §8: A(Q) is the tile under the arc on (0,1), and B(Q)=Q−2. S sends the A entrance and exit to the B entrance and exit, and it preserves orientation, so "S preserves the sign convention" is correct. ✓

**Three derivative signs (§1.1).**
* On x=±1, `θ₃(1+iy)=θ₄(iy)=∏(1−q^{2k})(1−q^{2k−1})²`. Every factor is strictly increasing in y, so `u_y>0`. ✓
* On x=0: `y u_y = 1/2 − 2πyE`, and `E′=−πVar(n²)`. The bound `Var ≥ E(1−E)` holds because n² is a nonnegative integer, so n⁴ ≥ n². ✓
* `E(1)=1/(4π)` follows from `u_y(i)=0`, which is S-symmetry along the axis. ✓
* The step "yE is strictly decreasing for y≥1" is correct but left implicit. The derivative satisfies `(yE)′ ≤ E(1−πy(1−E))`, and this is <0 because E is decreasing, so `E(y) ≤ 1/(4π)` and `πy(1−E) ≥ π−1/4 > 1`. Hence `y u_y > 0` for y>1. ✓ (fix N3)

**Inequality (1), `u_x<0` on the right half of Q.**
* `u_x = ∂_x log|θ₃|²` is harmonic, since θ₃ has no zeros by the triple product.
* The left boundary is the **whole** imaginary axis, because the two lower arcs are tangent to it at 0. There `u_x=0` by ρ.
* On x=1, `u_x=0` by reflection.
* On the arc: `S(x+i√(x(1−x))) = −1+i√((1−x)/x)`, as stated. The tangent has a nonzero x-component on the open arc, so `u_x<0` there. ✓
* Cusp 0: the region is a horn with `x<|z|²`. So `Im Sz ≈ 1/|z|`, the chart error is `O(e^{−π/|z|}/|z|²) → 0`, and `−x/|z|² ∈ (−1,0]`. ✓
* Cusp 1: `U(t)=log(√b|θ₂(t)|²)` follows from `θ₃(1+w)=θ₄(w)` and `θ₄(−1/t)=√(−it)θ₂(t)`. ✓
* At cusp 1, with `t′=t²`, I recomputed `u_x = (a²−b²)U_a + 2ab U_b = a(1−πb) + o(1)`. This is ≤ o(1) for a∈[0,1]. It is unbounded below, which is harmless because only an upper limsup is needed. ✓
* The maximum principle on the sphere-closure, and the strong maximum principle, apply. ✓

**Inequality (2).**
* The image region is correct: `|z|>1 ⇔ a<1/2`, `x>0 ⇔ b²>a(1−a)`, `x<1 ⇔ a>0`. ✓
* `U_a=0` at a=0 follows from θ₂(−t̄) being the conjugate of θ₂(t). At a=1/2 it follows from the composite a↦1−a, i.e. reflection at 0 together with |θ₂| having period 1. The note states this tersely (fix N3). ✓
* On the circle: `a=1/(1+y²)` decreases as y increases, so U decreases in a. The gradient is tangent there because the reflection is conjugated to inversion in the circle. ✓
* As t→0: `Re z = 1−a/|t|² ∈ (0,1)` and `Im z ≈ 1/b → ∞`, which gives `U_a = −a/|t|² + o(1)`. ✓
* The corner `t=(1+i)/2` is an interior point of ℍ with boundary value 0, so it is harmless. ✓

**Tangent cone (§1.2) — the new chamber inequality.**
* Right normal: for leftward motion on a circle centred at c, `v=(−y,x−c)` and `Rv=(x−c,y)`. So `du(Rv)` is exactly (3). ✓
* Case table:
  * AA is impossible for |z|≥1, because a semicircle with both ends in (−1,1) lies in the open unit disk.
  * The ends listed for BB, BA and AB are forced by the open intervals cut off by the sides.
  * All three cases are leftward.
  * AB has x<0 and BA has x>0.
  * At x=0 only BB occurs, with height `√(α|β|)>1`.

  ✓ (Side remark: i lies on no positive geodesic, consistent with i being the S-fixed critical point of u.)
* The ρ-plus-reversal reduction preserves both (3) and positivity, since `R(−ρv) = ρ(Rv)` for an orientation-reversing isometry. It also preserves |z|≥1. ✓
* `c>c₁` is equivalent to `(1−c)² < (x−c)²+y²`. This is correct, and uses that the other end is <1 in both remaining cases. ✓
* `∂_c LHS = −u_x > 0` by (1). ✓
* `c₁ ≤ 0` when |z|≥1, so 1 is the *past* (right) end. The t-image is a vertical line travelling downward, with right normal −e_a. `dU(−e_a) = −U_a > 0` by (2) when |z|>1, and the value is 0 when |z|=1. The latter is right, because u is invariant under inversion in the unit circle (S∘ρ), so its radial derivative vanishes there. Strictness for the actual c>c₁ follows. ✓
* Crossing points: in a vertical chart with leftward travel, `du(Rv) = |v_x|u_y > 0`. ✓
* Strictness needs irrational ends, or at least ends not at vertices of the current tile. For example, the unit circle (ends ±1) gives 0 at its points with x>0. The hypothesis is stated. ✓

**(4) and ramification (§2).**
* Cauchy–Riemann with R = rotation by −π/2: `dφ(v) = Im(F′v) = Re(F′·(−iv)) = dh(−iv)`. ✓
* `h = u(z) − u(pz)`: the √y factors cancel to `−½log p`. ✓
* D is conformal and orientation-preserving, so `D_*Rv = RD_*v`. The g term is strictly negative by the reversed lemma applied to D(γ) in the pz-plane. ✓
* Θ-invariance of the g tape holds because `DγD⁻¹ ∈ Γ(2)` for γ∈Γ(2)∩Γ₀(p): c/p is even because p is odd. ✓
* The "no critical point" statement is the contrapositive of a pointwise nonvanishing gradient. The local form, with disjoint *open* cones, is correct because the lemma uses only the current tiles' entrance and exit. ✓
* "Original tapes": paired-directed means f-positive and g-negative in the original orientation, i.e. both positive in EISEN §8's reversed-g convention. The note states this correctly in §2 but not in §0 (fix N1).

**§2.1 base and monodromy.**
* The return map is the first return to {J∈ℝ_{>0}}, by monotonicity. ✓
* The square-root sheet flips at each step: arg √J advances by π. ✓
* The base embeds in Y: the imaginary axis is the omitted 0–∞ edge, and F acts simply transitively on oriented omitted edges. So no nontrivial element of Θ maps the base into itself, and "pointing right" is well defined downstairs. (This is not said in the note; nonessential.)
* "Fixed base vector ⇔ Type II":
  * ⇐: Thm 6.1 gives γ∈C with ν=1. By EISEN §6, −fγ is a product of L and R with nonnegative entries; it is strictly positive because both letters occur. So it has a positive attracting fixed point and a negative repelling one, both quadratic irrationals. The axis therefore crosses the imaginary axis rightward, inside both base quadrangles.
  * Segment z0→γz0 reads the reduced words fγ and gγ, by the tree property (EISEN §10).
  * The total arg change is 2πν.
  * ⇒: the lift of a fixed vector is a γ-invariant geodesic, i.e. an axis. Its words are directed. They begin and end with the forced letters because the common slits at the base cells cannot be crossed: on common slits the original orientations agree, since orientation is by colour. Pure powers are excluded by EISEN §8. So γ∈C with ν=1.

  ✓
* In the p≡1 mod 4 setting the forced ends are of type AA: `α∈(−1,−1/p)`, `β∈(1/p,1)`, at crossing height in (1/p,1). This is consistent with the replay below.
* "Periodic odd trajectory at each prime without a Type II premise": Thm 8.1 gives γ∈C with odd ν, and the axis gives a vector of period ν. ✓
* The caveat "not necessarily first returning then" and the explicit **Gap** paragraph are accurate. A periodic vector of odd period r≥3 is not a fixed vector. The paired-directed set may be a Cantor-like set on the section. No connectivity or shortening is claimed. ✓
* The non-inference of a base visit from a fixed vector elsewhere (the MINWIND §6 pointer) is correctly flagged. ✓

## 2. Independent numerical replay (EVIDENCE, one engine; float64 theta series, `uv`, `ulimit -v 2 GB`, <60 s each)

Method:
* u and h are computed from truncated θ₃ series with analytic log-derivatives.
* The Γ(2) reduction to Q is done by translating by 2 and applying A^{±1}.
* "Locally positive" means the reduced past end lies in (−1,0)∪(1,∞) and the reduced future end in (0,1)∪(−∞,−1). This is exactly the lemma's tile-local hypothesis.
* Points were sampled with x∈(−1,1), y∈[0.02,5] log-uniform, and uniform directions.

| check | samples kept | result |
|---|---|---|
| (1) `u_x<0` on the right half of Q | 50 000 | max u_x = −7.6e−10 (near cusps); 0 violations |
| (2) `U_a<0` on its chamber | 50 000 | max = −1.9e−16 (near the a=0, 1/2 edges); 0 violations |
| single-tape `du(Rv)>0`, f locally positive | 30 961 | min 7.4e−6 (near vertex-ended limits); 0 violations |
| paired (4), p = 5, 13, 17, 29 | 4 399 / 7 643 / 7 989 / 8 242 | min dh(Rv) ≈ 0.51–0.55; 0 violations |
| paired (4) at n = 9 (square), 4545 (composite) | 2 953 / 7 228 | min ≈ 0.57 / 0.54; 0 violations |
| **falsifier**: f+ and g+ (unpaired) at n = 5, 9, 4545 | ~10 000 each | dh(Rv) of both signs (≈40/37/27% negative), so the pairing is essential |
| Cauchy–Riemann, finite difference of arg J vs dh(Rv) | 1 point | 1.3315215388 vs 1.3315215388 |
| p=5 Type II element `fγ=A B A²`, `gγ=B⁻²A⁻¹B⁻¹` (from (7) with u=v=v′=w′=1, w=u′=2) | 4 000 steps along the axis | `DfγD⁻¹=gγ` ✓; axis ends −0.2899, 0.6899 (type AA) ✓; z0 = 0.447i ∈ (1/5,1)·i ✓; arg J increment = 2π·1.0000000 with every step positive ✓ |

The n = 9 and 4545 rows confirm what the screens F1 and F3 already say: (4) is level-free and local, so it cannot by itself distinguish primes, squares or composites.

## 3. Critique and debate

* **Substance is correct, and the weight should be calibrated.** The real content is the single-tape chamber lemma (§1.2). The two-tape statement (4) is a one-line corollary. The "no ramification" statement is a reformulation of (4).

  The return-map formalism in §2.1 re-encodes EISEN Thm 6.1/8.1 as "fixed base vector ⇔ Type II" and "odd periodic vector exists". It adds a geometric dynamical picture but no new arithmetic constraint. The open problem — forcing period 1 from odd period, equivalently EISEN §10's capacity Ω−2α — is exactly unchanged. NULL triage is right.
* **Possible over-reading to pre-empt.** "J turns strictly forwards" invites the thought that the section is a circle map with rotation number, so that the odd periods might be shortened. The Gap paragraph refutes this correctly.

  The same picture already exists combinatorially: EISEN §10 notes nonnegative ν on every directed circuit. RAMIFY gives the pointwise version of that monotonicity. Fixed vectors elsewhere on the section do not imply Type II (MINWIND §6). Recommend one sentence saying that (4) is the pointwise refinement of EISEN §10's "every directed circuit has ν≥0", so readers do not count it twice.
* **The hypothesis is not vacuous.** The paired-directed sample fraction is ~5–10% of locally f-positive directions. Complete paired-directed geodesics exist, for example the axes of C, so the theorem is not void.
* **Falsifier screens.** F1 and F3 are correct and honest. F2 is cryptic. Of its two numbers, 131 ≡ 3 (4) is indeed outside the class, and 241 is a no-8-Type-II prime per EISEN §6. Acceptable. F4 uses `II₁` and ★ without a pointer (fix N4).

## 4. Required fixes (all minor; none affects a claim)

* **N1 (§0 Result).** "directed itineraries on both tapes" is ambiguous: with both tapes positive in the original orientation, the sign fails (falsifier row). Write "paired-directed (f crossings positive, g crossings negative in the original orientation; EISEN §8 convention)".
* **N2 (§0 Triage).** Use a single class from AGENTS §3: `Triage: NULL`. Move "geometric structure of the existing relaxation" into Scope.
* **N3 (§1.1).** Spell out two steps:
  * `(yE)′ ≤ E(1−πy(1−E)) < 0`, using `E ≤ 1/(4π)`;
  * the zero of `U_a` at a=1/2, via a↦1−a.
* **N4 (§2.1 and F4).** Define "O cell" (= the base cell: both base quadrangles, i.e. EISEN §10's base region). Give a pointer for `II₁` and ★ (FRONTIER §1 S₁ census, `data/z58/screens/`).
* **N5 (optional).** One sentence noting that §1 and (4) are level-free: they hold for any odd n with D=diag(n,1). Primality enters only through EISEN §8's supply of odd trajectories. The note already implies this.

## 5. Coverage pins

* **Checked:** RAMIFY §0 and §§1–2.1 completely, every inequality and case by hand. EISEN §§5, 6, 8 and 10 as cited (conventions, C, Thm 6.1, common-slit facts, tree/reduced-word property), read for consistency but not re-proved.
* **Not checked:**
  * EISEN Thm 5.1 (theta multiplier, winding formula (5)) and Thm 8.1's strong connectivity. These were cross-reviewed earlier (REISEN) and are taken as given.
  * MINWIND §6 (pointer only).
  * The numerics are float64, finite-sample EVIDENCE. They are not a certificate and were not run very close to cusps (y<0.02).
* Replay scripts were scratch files in `/tmp/ramrev/` and are not committed, per the task constraint. The method is fully described in §2 and is reproducible from that description.
