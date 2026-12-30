# REVIEW_TRANSFER_OPUSJ — hostile cross-lab review of TRANSFER §10 at `02c771f4e`

Reviewer: Claude Opus (side agent z133-rtransferj), reviewing Astra-authored work. Internal review only.
Object: `notes/z133/TRANSFER.md` at `02c771f4e`. The diff `32a1ba83c..02c771f4e` touches only this note: the
new §10 (colliding puncture) and the §0 "Additional results" and "Triage" lines. There are no new scripts or data.
Comparison: `notes/z133/TWODIC.md` at `5465c335e` (TRANSFER §10 pins `99c2011a8`; `5465c335e` is not a descendant of
`02c771f4e`). The diff `99c2011a8..5465c335e` only aligns the path/sign convention and adds "positive" to the
signs hypothesis. It does not affect §10, which uses only `v_Q(z₀)=E`, the unchanged other classes and `Q∤kpxy(p+k)`.

## Verdict: ACCEPT-WITH-FIXES (form and scope wording only; no mathematical gap found in §10)

Triage agreed: BARRIER-SCOPED (a FRONTIER §6 line, merged with the TRANSFER §7/§8.1 single-edge line, same root cause). NULL for STATUS.
No CLAIMED proof or disproof of ES. No ES conclusion is drawn, correctly.

## 1. Line-by-line check of §10 (all by hand unless marked)

**§10.1 reduction.**
* Forgetting the marks `1,r,R` maps the moving-point section of `π₁(V)` (based at S) to a section of
  `π₁(V′)`, `V′=ℙ¹−{s,0,∞,w}`. The lower-central terms map onto each other, so depth D is preserved. ✓
* In `U=(T₀−s)/(−s)`, the classes of `U` and `1−U=T₀/s` are `K(S−s)` and `K(S)` minus the same constants for the seed,
  so they are unchanged. `U−u_w=(T₀−w)/(−s)` carries the whole discrepancy `z₀`. The sentence "unchanged under
  normalization" is correct. ✓
* After filling w, the Y-section has the seed's abelian classes and the seed's restriction at 2 up to geometric
  conjugacy. I re-derived §7.4 at finite depth:
  * j=1: the class is a coboundary `(g−1)m`, and m is killed because χ is nontrivial at 2;
  * j≥2: `(q^j−q)v(τ)=0` in the torsion-free `ℤ₂(j)`. This uses only that the graded pieces are `⊕ℤ₂(j)` for a split
    rational configuration, so it holds at bad primes of the seed too;
  * conclusion: the class factors through `G_{ℚ,{2,∞}}(2)`, onto which `G_{ℚ₂}` surjects by the Frattini criterion
    (`−1,2` independent in `ℚ₂×/□`).

  So the projected section equals the seed literally after one geometric conjugation, which is lifted to P. Then the
  displacement `u(g)=s(g)s*(g)^{-1}` lies in `N·Γ_{D+1}P/Γ_{D+1}P`. ✓
* **Arbitrary outer actions (the item the brief flagged).** I re-checked the §8 extraction that this relies on.
  * The cocycle identity `h_S(gg′)∈φ_g(h_S(g′))h_S(g)·C(c_S^χ)`. ✓
  * `u=image(h_S^{-1})` is well defined in `Π_{c−1}`, because the centralizer is `⟨c_S⟩Γ_c`. ✓
  * `v=u·u*^{-1}` satisfies `v(gg′)=v(g)ψ_g(v(g′))`, where `ψ=inn(u*)∘φ̄*` is the action based at the point S, i.e. the
    tangential base at S once filled. ✓
  * The local zero at 2 comes from literal agreement of the unique normalized representatives (7). ✓
  * In the higher-degree agreement of the projected actions, inertia acts trivially on `Hom(Π^ab,gr_j)` at every odd q
    (rational punctures), so the weight argument `(q^{j−1}−q)` applies for j≥3. Degree 2 goes through the
    `A_ij`/(3),(5) data. ✓

  The "cost of one class" (outer class `D+1` ⇒ section class D) is correct. The paths are handled correctly:
  conjugators change by coboundaries that vanish on inertia (`χ(τ)=1`), and the base change from the normalized
  representative to the point-S splitting is exactly the twist by `u*`.

**§10.2 path cover.**
* `ker(P→P₀)` is the closed normal closure of `c_w` (pro-2 completion is right exact). ✓
* Legendre: `c₄=16(1−U+U²)` and `Δ=16U²(U−1)²` were recomputed from `a₂=−(1+U), a₄=U`. ✓
* Full rational 2-torsion ⇒ arithmetic monodromy on `E[2^b]` lies in `ker(GL₂(ℤ/2^b)→GL₂(𝔽₂))`, a 2-group. Hence:
  * the geometric monodromy factors through `P₀`;
  * the Galois permutation image on Ω is a 2-group;
  * `h≤2^{4b}`, crude (`2^{3(b−1)}` would do). ✓
* Ω and (18). Realize the cover as the component containing `id` of the Isom-scheme
  `Isom(E_{u_S}[2^b]×Y, E[2^b])`. `id` is a ℚ-point over `u_S`, so the component descends to a geometrically
  connected ℚ-curve, and its fibre at `u_w` is a Galois-stable G-torsor with action `θ↦ρ_wθρ_S^{-1}`. The seed action
  on `H=π₁(W′)^(2)` is the natural Galois action based at that rational point, so the meridians are permuted as Ω and
  scaled by χ. ✓
* Schreier: rank `1+2h` ✓.
* The meridians at Ω are independent and form a direct summand of `H^ab`. The cusps over `0,1,∞` remain, and the only
  relation in the puncture classes is the total-sum relation. So the image of N in `H^ab/2^l` is exactly
  `(ℤ/2^l)[Ω](1)`. ✓
* The augmentation is `λ_{w∞}`: each meridian maps to a conjugate of `c_w`, since all lifts are unramified (simple
  zeros). ✓
* Order of `P/H′H^{2^l}` is `h·2^{l(1+2h)}`. A group of order `2^n` has class ≤ n−1, so `Γ_{D+1}P⊂H′H^{2^l}` holds as
  soon as `D≥log₂h+l(1+2h)−1`. Bound (17) exceeds this. ✓

**§10.3 trace contradiction.**
* `v(στσ^{-1})=σv(τ)+(1−τ^q)v(σ)` and `v(τ^q)=(1+τ+…+τ^{q−1})v(τ)`. In τ-coinvariants this gives `σv̄(τ)=qv̄(τ)`. ✓
* Coinvariants of a permutation module are `(ℤ/2^l)[Ω/⟨τ⟩]`, so the coefficients are constant on the σ-orbits of the
  τ-orbits. ✓
* The augmentation of `v(τ)` is `κ(z₀)(τ)=v_q(z₀)·unit mod 2^l`. Coboundaries vanish on τ. This is nonzero mod
  `2^{r₀+1}`. ✓
* All orbit lengths are powers of 2. If all were `≥2^l` the sum would vanish, so some length divides `j=2^{r₀}`. ✓
* `γ=τ^{−a}σ^j` fixes some θ, so `ρ_w(γ)=θρ_S(γ)θ^{-1}` and the traces agree mod `2^b`. ✓
* Good fibre: arithmetic Frobenius on `T₂` has characteristic polynomial `x²−a_qx+q`, so the trace of `σ^j` is an
  integer of size `≤2q^{j/2}`. ✓
* Multiplicative fibre: the reduction is nonsplit when `−1` is a nonsquare (e.g. `Q≡3 mod 8`). After an unramified
  quadratic twist ε, Tate uniformization gives an upper-triangular form with diagonal `(χ,1)`. Inertia is unipotent, so
  the trace of γ is `ε(σ)^j(q^j+1)`. ✓
* The difference is nonzero (`2q^{j/2}<q^j+1`) and `<4q^j<2^b`. Contradiction. ✓

**Application to TWODIC.** By hand:
* `u_S=−1/s`, `1−u_S=S/s`, `u_w=−Q^E/(sxy)`;
* `s≡w` mod Q, so `v_Q(s)=0` when `Q∤kp`;
* `v_Q(S)=0` iff `Q∤p+k`;
* `v_Q(u_w)=E` given `Q∤xy`.

`Q∤p+k` is forced in TWODIC §5.1/§7.2 (the tests `(p+k)/k` square mod Q) and in TRANSFER §7.1. For TWODIC §§1–4 it is
an extra assumption, and the note says "Assuming". ✓
Consistency with TWODIC §§6–9 (any m, N chosen after m): D in (17) is doubly exponential in `Q^{2^N}`, far beyond m+1,
so there is no contradiction, as the note says. TWODIC §5.3's local match at Q (tangent at s) is a different local
section. It is not over the seed after filling w, which is exactly why local Kummer matching did not see the
obstruction. ✓

**A conceptual cross-check, which also supports correctness.** The obstruction is purely local at q once §7.4 fixes the
Y-projection. Over `ℚ_q`, a section lying over the point section `u_S` (a good residue disc of Y) cannot acquire
inertia at the cusp w, which reduces into the cusp 0, a different disc. Genuine q-adic points in the disc of `u_S`
indeed give unit `T−u_w` discrepancies, so the dichotomy is sharp. The Legendre trace argument is a valid finite
certificate of this residue-disc fact.

## 2. Replays (uv, `ulimit -v 1e6`, `timeout 40`, one process, `mktemp -d` scratch; script not kept)
* TWODIC §1 seeds with k=4, p=17, E=32: `(g,Q)=(7,43),(71,883),(167,283)`. All three satisfy the seed identities,
  `w−s=Q^E/(xy)`, `u_S=(S−s)/(−s)`, `v_Q(u_S)=v_Q(1−u_S)=0` and `v_Q(u_w)=32`, i.e. (16) at Q. Note that `g=7` is
  below TWODIC §5's `g>p+k`; the check is for §1 only.
* Legendre curves mod `q∈{3,5,7,11,13}`, all good `u`, `j∈{1,2,4,8}`: no congruence
  `a_{q^j}≡±(q^j+1) mod 2^b` with `b=⌈log₂(4q^j+1)⌉`. The Hasse bound held. (This is a sanity check of an elementary
  inequality, not new evidence.)

**Not checked:**
* §§1–6 and §9;
* §7's sensor and Poitou–Tate construction and §7.5's depth arithmetic;
* §8.1's conditional transfer;
* the TWODIC constructions themselves.

§7.4 and §8 were checked only as inputs to §10. There is no Lean, and no explicit computation of the Galois action on
Ω, which the trace argument makes unnecessary.

## 3. Required fixes (form and scope)
1. **§10 notation collisions.** Rename the symbols in §10, or say once that they are local to §10:
   * G: §1 Galois group vs §10.2 monodromy image;
   * N: kernel vs `E=2^N` and `N=2^n` of §7;
   * M: §7 field vs §10 module;
   * D: §1 bound and §7.3 dual module vs §10 depth;
   * E: exponent vs `E_U`;
   * Y: §7.5 cover coordinate vs §9/§10 curve.
2. **§10.1, "This reduction applies equally to arbitrary peripheral outer actions … at the cost of one class".** State
   it explicitly: an outer action on `F/Γ_{D+2}F` with the exact §8 first data and the local geometry at 2 yields, by §8,
   a section through class D, to which §10.2 applies.
3. **§10.2, "By projection rigidity and a single global conjugation".** Add "(§7.4 at finite depth D, applied on Y with
   seed `u_S`; the conjugating element of `P₀` lifted to P)".
4. **§10.1 application.** Split the conditions:
   * `Q∤p+k` is automatic for TWODIC §5.1/§7.2 and TRANSFER §7.1;
   * it is an extra condition for TWODIC §§1–4 (E=32, 512).
   The current "These exclusions hold for…" is right but easily misread as covering §§1–4.
5. **§0.** The Result line still describes only §9 and §§1–4. Add one clause for §10 (BARRIER-SCOPED: single-edge
   displacement at a colliding cusp, PROVED rel. Tate curve, Hasse, étale π₁ comparison and §§7.4, 8). Update
   `Review: none` to cite this file and any Astra-side review.
6. *Optional:* add the one-sentence residue-disc interpretation of §1 as the reason. It also explains the closing
   "Frobenius would have to act as if a good Legendre fibre were multiplicative", whose phrasing is loose: it is the
   two fibres `u_S` and `u_w` that are compared, not one fibre.
7. *Optional, for the export:* §10 supersedes §7's "special sensors" scope for the TWODIC single edge (it covers every
   sensor choice). It keeps only §7's absolute depth bound (≈8.9·10⁶ versus a doubly exponential D). Consider
   compressing §§7–8.1 to their depth statement and pointing to §10. Merge into one FRONTIER §6 line.

## 4. Stress points considered and cleared
* **Nontrivial inertia on Ω** (multiplicative fibre). This is handled by the coinvariants; v is not assumed to be a
  homomorphism on inertia. ✓
* **Sign ε of the nonsplit reduction.** Covered by ±. When j is even the sign is +, and either way the bound holds. ✓
* **Completed, non-integral exponents and arbitrary extra ramification.** The argument uses only the restriction to
  `G_{ℚ_q}` and §7.4, which is sensor-free. ✓
* **Dependence on paths and base.** Only coboundaries change, and these vanish on τ. The fibre-torsor identification
  is canonical via the rational point `id`. ✓
* **Overclaim risk.** The scope sentences (single edge, other characters fixed, rational seed, not several labels, no
  ES conclusion) are accurate.
