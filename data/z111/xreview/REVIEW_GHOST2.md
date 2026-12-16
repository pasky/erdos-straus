# REVIEW_GHOST2 — second independent cross-lab hostile audit of `notes/z111/GHOST.md`

Reviewer: Claude (Opus), dedicated second reviewer; author lane GHOST (Astra/GPT). Independent of any other GHOST review (none read).
Inputs: pins in the solver worktree via `git show <sha>:notes/z111/GHOST.md`; public `GHOST.live/.leads/.ready/.done`. Live critiques were posted in `campaign-z111/GHOST2.review`.

## Pins reviewed

| UTC | author SHA | scope | verdict |
|---|---|---|---|
| 01:29 | `d775e5227da7b0539a083ae62b946707cd9add74` | §§0–6 (first pin) | REVISE (minor/exposition); superseded |
| 01:48 | `268587f9b8e6bbb74105e754e2e3daca9a1d5178` | §§0–7 (R1a, same theorem) | **ACCEPT** §§0–6 (PROVED rel. inputs); §7 leads Assessment |
| 01:56 | `dc0ddc1c143cac984dfeaf96015bcee808c76498` | §§8–14 second model (+(Sep), DL) | REVISE (scope G2-6; proof-detail G2-7, G2-8); superseded |
| 02:06 | `3320c4dcd570407965ef8dab6131e072f8275190` | R2a, same theorems §§0–14 | ACCEPT (PROVED rel. inputs); coverage limitation on §§9–10.2, 12 bookkeeping; superseded |
| 02:12 | `c4d752e26cfd125ac7dcd21abbe521c787275570` | R3: §15 Π⁺/DL⁺, §§16–17 third model (algebraic local marks) | ACCEPT (PROVED rel. inputs + Hensel); same coverage limitation; superseded |
| 02:18 | `3ba5e7d5f8d5009eec80530c9e873c6ff5b4a52b` | R4: §§18–22 fourth model (abelian height windows), PW failure | model 3 ACCEPT unchanged; model 4 ACCEPT at spot-check depth (lower coverage); §22 ACCEPT; superseded |
| 02:46 | `2d5ce1b0e091f43a1fdb07ca12dd07b457188aea` | R5: §§23–29 fifth model (end extension of true arithmetic, partial PW) | models 1–4 unchanged; model 5 ACCEPT at design level (PROVED rel. inputs, cross-review partial); superseded |
| 02:50 | `a395c3d3be3560f693f7a9859b15c28fe668b8df` | R5a: clarifications only (GHOST2/3/4 requests), models 4a/4b split | verdicts unchanged; all GHOST2 requests resolved; superseded |
| 03:05 | `579f2e656eb8349e4399ba7ae8554b6cc10cc8fe` | stable pin: G10 lead, Farey/BCM comparisons | verdicts unchanged; superseded |
| 03:06 | `fa0f5710d5d817259ff666ce82740f4f50361bcd` | stable pin: model-5 character check, transfer order | verdicts unchanged; superseded |
| 03:17 | `fb0006bbcb3179caeffc7ea1675966a129fcbb49` | §7 only: AXIS pointer, G10 addendum as lead | verdicts unchanged; G10 addendum Assessment-level (quick check consistent) |

## Final verdict on the final author SHA `fb0006bbcb3179caeffc7ea1675966a129fcbb49` (GHOST.done 03:28 UTC)

Diff `0421c518d..fb0006bbc` touches only `notes/z111/GHOST.md` (+902); `git diff --check` clean (re-run by me). Every pin above was read; the final note's model text equals `fa0f5710d` (only §7 changed afterwards).

| model | content (scope per note §0) | GHOST2 verdict | depth of my coverage |
|---|---|---|---|
| 1 (§§1–6) | signed IOpen + Bézout + positive Gram LLL in every fixed rank; prime P≡1 at every ordinary modulus, no (G) of any size, no ES, no root of a fixed rational nonsquare; fails (Sep) | **ACCEPT** (PROVED rel. inputs) | full: §§1–2 and §6 re-derived independently, §§3–5 read in full with spot re-derivations |
| 2 (§§8–14) | adds (Sep) and DL via rational marks `e_p`, `e_*`; (G) killed by a Brauer–Manin-type argument; fails Π⁺ and the elliptic window | **ACCEPT** (superseded in STATUS by model 3) | §§8.1, 10.3, 11.1, 12.2–12.3, 13, 14 re-derived; §§9–10.2, 12 protection spot-checked |
| 3 (§§15–17) | IOpen + Bézout + (Sep) + DL⁺ + all fixed-rank Gram LLL via algebraic local marks; same failures at P; fails the elliptic window (not U); also Farey/Th(n)/binary reduction via z82 §2 | **ACCEPT** (PROVED rel. inputs incl. Kneser–Bruhat–Tits, Hensel, Hilbert reciprocity); this is the only STATUS candidate | §15 independently re-derived; §§16–17 checked; bookkeeping (§§9–12,16.1) spot-checked only |
| 4a/4b (§§18–22) | model 3 plus fixed abelian height windows (4a even a Fermat-cubic point; 4b only A with A(ℚ) dense); both fail moving PW at d=P²−1 | ACCEPT at spot-check depth; **not for STATUS** | (A)/π₁, cohomology, units, §20 archimedean bound, §22 checked; changed-invariant re-reading of §§8–17 not replayed |
| 5 (§§23–29) | end extension of a nonstandard true-arithmetic B; model-3 tests plus PW for all nonscalar radicands and scalar `d₀c²`, `c|L₀`; fails at `d=2q²` and the elliptic window | ACCEPT at design level; **not for STATUS** | obstruction (§27), (8)/Lemma 1.2 transfer, twisting, LLL slack, Pell towers, §28 checked; §§23.1–23.2 many-sorted and adelic-genericity machinery read only |

**Why this is not ES, IE₁ or U.** Every model fails a U-theorem (models 1: (Sep); 1–2: Π⁺ of §15; 2–5: elliptic window of `IE1_UNITS` §7; 2–4: supplied-unit PW (§22); 5: PW at `d=2q²`). The failures at P concern one nonstandard prime in a weak-theory model; nothing about ES in ℕ. At P, `−1, 2, −2` are nonsquares, so (E) fails: the obstruction to (G) is positivity (model 1) or one global Brauer class (models 2–5), not RISE Thm 2.1(c).

**STATUS placement (for the export).** One row only, replacing the simple "IOpen + Bézout does not prove ES" clause of STATUS §1E (`LOGIC_BEZOUT.md`), stating model 3, and keeping `LOGIC_BEZOUT_NORM_COLLECTION.md` separate. Say explicitly that `T_Π` (`IE1_DECIDER` §§6–8) already has IOpen+Bézout+(Sep)+DL(+Lag, Dirichlet, PW, Farey) ⊬ ES but fails rank-four LLL (z84 §9), so the new content is that **fixed-rank Gram LLL in every rank is compatible with (Sep)+DL⁺ and ¬Γ′**. It sits next to the z84 row "Rank-four LLL excludes three power cuts". Label: PROVED rel. inputs, internal cross-review only (GHOST, GHOST2, focused GHOST3 on §§8–12/16–17); "cross-review owed" on the full invariant-maintenance bookkeeping if the export wants a two-review standard for a RECORD.

**Outstanding (non-blocking).** No open GHOST2 request. Limitations: (i) the marked-point bookkeeping of §§9–12,16.1 was spot-checked, not replayed line by line by me; (ii) models 4–5 at spot/design level only; (iii) the §7 G10 addendum is an Assessment-level lead (my quick sketch check consistent), not reviewed to PROVED.

**Leads inventory (GHOST.leads vs final §7 and later sections).** G1 → §7 residual-place diagonal; G1a → §6 positivity; G1b → §7 affine iterations (lemma re-derived, OK); G2 → §7 true-arithmetic host; G3 → §7 real quadratic order (unverified); G4 → §7 retired; G5–G9b → §7 construction leads and §§1–29; G10 and its addendum → §7. Nothing in the public leads is missing from the note.

## R1 `d775e5227…` — what was checked

**Claim.** A countable signed `IOpen` Bézout DOR `R=e⁻¹ℤ ⊂ D` with Gram LLL (δ=3/4, size-reduced) for every positive definite integral Gram in every fixed rank, and an infinite prime P, `P≡1` mod every ordinary m, with no (G) of any size and no ES triple. Not U ((Sep) fails at `P−1`), no `IE₁` decision. Label PROVED rel. standard inputs.

**Verified independently (my reading, no reliance on the author):**
1. §1: `R` Bézout from `D` Bézout (the γ, Δ identity recomputed); HN/stable-block existence over a non-complete ordered value group (the span-of-stable-small-slope argument: `h(S+B)−h(S) ≤ Δdim·μ(B) < Δdim·μ(V)` so the span is proper; minimum then exists by induction). Correct.
2. §1.2 Lemma (bounded ⇒ closed orbit of `e(w)`): Kempf rational optimal class over perfect K; re-splitting by an adapted D-basis is P(λ)-conjugation (optimality kept); QR `g=klu` with highest weights first; `(luw)_m=lv` finite; `log χ(l)=Σ_drops (a_j−a_{j+1}) log(prefix normalized volume)` is positive infinite by stability; `f(lv)=χ(l)^b f(v)`, `f(v)∈D∖0` bounded below. Second half: invariants rational ⇒ same quotient fibre; equivariant ideal map gives a bounded nonzero unstable vector otherwise. Correct.
3. §2 equation (1) and §2.1 bare finiteness: the lift `F̃=Z·s(φ_Z)` (Z=g⁻¹Z₀) is frame-independent by equivariance; `gF̃=Z₀s(φ_Z)` finite by the largest-coefficient test at a residue-generic h; then (1) gives `f(T)=e(F̃)(1)∈ℚ`. Correct, **given** that `gw` is in the real orbit of `w₀` (G2-1 below).
4. §2.2: within a stable block the normalized Gram `(Z₀h)ᵀ(Z₀h)` is finite with det 1; 7/8 ordinary LLL of its standard part, lift, exact nearest-integer size reduction (right-to-left): the adjacent μ is rounded first, its square has unchanged standard part, strict 7/8 vs 3/4 slack. Across strictly increasing slopes the b* ratio is infinite in the right direction. Equal slopes: grouped block finite after cross size reduction. Correct.
5. §6 positivity: the sector `d,t,u>0` is clopen in the `P>0` component (`4tu=P+d>0`; `d=0 ⇒ r²+t=0`); at e: `d=4tu−1≡3 (4)`, `(t/d)=1` by reciprocity, `(−t/d)=−1`. Replayed by brute force for `t,u<120` (14161 coprime cases, no −t square mod d; `RGHOST2-scratch/g1.py`). ES: each `x>P/4` in the positive sector, so positivity propagates; `4/1` is not a sum of three unit fractions. (Sep) failure at `h=P−1`, `(p,q)=(2,3)`: one of `e(a),e(b)` is 0, contradicting a row. No root of 2, −1, −2 mod P by geometric integrality of the P-fibre. Correct.
6. §§3–5 (stabilization, saturation, row/floor/deformation/frame, return to Bézout): read in full; deformation multiplicity `min(ord_e b_k+k)`, Mittag-Leffler choice of tangent vectors, content-ideal argument of §4.2, frame order via `a^j b^i ∉ ℚ` (torsion Pic trivial on saturated base). No gap found at the level of detail given; exposition is very compressed (see open items).

## Open items (R1) — all resolved in R1a
* **G2-1 (must, exposition/logic).** §2.1's justification that `gw ∈ G(L)·w₀` is a non sequitur (geometric orbit ≠ real orbit; e.g. a det-5 binary form with `e(S)` negative definite). The correct argument is the Geometry/path argument of §4.3; it must be stated as a hypothesis-explicit lemma in §2.1.
* **G2-2 (should).** `H` is forced connected under the hypotheses (lift of `1_Q` is bounded, stabilizer `ZH°Z⁻¹`); the disconnected-H machinery is vacuous; add as remark.
* **G2-3 (should).** Fix weight/QR conventions; cite Levi-semistability of the leading component (Kempf/Hesselink/Kirwan/Ness); note `⟨λ,ker χ⟩=0` and the split one-dimensional torus `M/(ker χ)°`.
* **G2-4 (scope).** State (E) fails at P (−1, 2, −2 nonsquares ⇒ ≥4 squareclasses), M of RISE Cor. 2.4 fails, `⊬S₄`, `⊬(Sep)`; new content vs `LOGIC_BEZOUT.md` is only the LLL closure; STATUS delta should **replace** the §1E row "IOpen + Bézout does not prove ES".
* **G2-5 (leads).** G1b, G2, G3 from `GHOST.leads` absent from the note.

## R1a `268587f9b…`
Full diff vs `d775e5227` checked. G2-1 (real orbit now via Geometry path, explicit hypothesis), G2-2 (H=H°), G2-3(a,b), G2-4 ((E) fails, M fails, STATUS delta replaces the §1E IOpen+Bézout clause, triage RECORD), G2-5 (§7 leads) resolved. Residual nits: the redundant old sentence "g w is in the orbit over L" in §2.1; G2-3(c) implicit. §7 affine lemma re-derived (OK; the degree offset depends on the fixed independent list, not on N).

## R2 `dc0ddc1c1…` — second model (§§8–14)
**Claim.** Marks `e_p` (each ordinary p) and `e_*`, `R={a: e_p(a)∈ℤ_(p) ∀p}`; adds global (Sep) and all DL to model 1's lattice closure; (G) excluded by a Brauer–Manin-type argument: the (G) quaternion `C=(−t,−Pd)` is unramified on `W=X[1/P]`, all μ₂-classes on W have the same evaluation at all marks (§13.1, from (A): `π₁(D̄)=1, H²(D̄,ℤ/m)=0`, and generation of `H²(W̄,ℤ/2)` by deformation cups `(P,t)`), C is split at every finite p (evaluated at `e_p`, p-integral witnesses) and nonsplit at ∞ (at `e_*`, positivity) — contradicting Hilbert reciprocity. Not U: elliptic window of z78 IE1_UNITS §7 fails (field points constant).

**Re-derived independently:** §8.1 (DOR, R/mR=ℤ/m, Bézout transfer with CRT rational patch, floor correction, `C∈SL_r(ℚ)` fix of `e_p(T)`); §13.2 local Hilbert symbols at odd p, at 2 and at ∞; §13.1 HS/Gysin computation incl. Steinberg `(P,t)=(P,−c)`; §10.3 Gysin/Künneth/residue argument for (3); §11.1 central-lift obstruction via (2) and Hasse + Kneser–Bruhat–Tits at every mark; §12.3 escape by an ordinary prime p (correct and neat); §14 constancy of E-points and primitive rows. Read but only spot-checked: §§9–10.2 jets/uniform order bounds, §12 protection and the two-step detachment.

**Open (R2):** G2-6 (must, scope: `T_Π` of `IE1_DECIDER` §§6–8 already has IOpen+Bézout+(Sep)+DL+… ⊬ ES; new content is simultaneous Gram LLL); G2-7 (inventory lemma for geometric units behind the zero-winding condition); G2-8 (state the DVR-at-marks lemma with hypotheses; protection only in the next completion after §11). Plus one-sentence note that Brauer evaluation is independent of the μ₂-lift.

## R2a `3320c4dcd…`
Diff vs `dc0ddc1c1` checked: G2-6 (T_Π comparison, novelty = simultaneous LLL), G2-7 (geometric unit inventory: polynomial lines none; rows descend by normality; (3) exponents vanish by exceptional orders; semisimple torsor scalar units only; torus monomials with their root tower), G2-8 (Marked DVR lemma; frame coordinates protected only in the next completion) and the Pic(W)/2 remark resolved. Spot checks of §12.2's two-step detachment at a common point: `E_U∩E_V=∅` (t_U=1 on E_V), h₀ of order 0 on both exceptionals, a and b constant nonzero on the respective exceptionals, so the three rows are installable. **Limitation:** §§9–10.2 (jets, uniform order bounds when centres split) and §12 no-mixing were read and spot-checked, not replayed line by line.

## R3 `c4d752e26…` — DL⁺ and the third model
**§15 (independently re-derived).** DL⁺ (`h=de`, `(e,b)=1`, `F(x)≡a (d)`) is a U-theorem by the theorem rule on the invariant `((e,b)=1 ∨ d≥j)`: step `d↦cd`, `x↦x+kd` with `c=gcd(e,b)`, `F(x+kd)≡F(x)+kd (cd)` as `c|b`. Any unital `φ:R→ℤ_(2)` killing some `h>0` violates Π⁺ (`b=2,G=X²,a=2`): `φ(d)=0`, `2φ(x)²+φ(x)−2=0`, disc 17. Hence models 1 and 2 fail Π⁺ (second not-U witness).
**§16.** Marks `e_p:D→ℤ_p∩ℚbar`, `e_*` rational and alone in the real component. Checked: DOR/residues/Bézout/LLL-lattice transfer; finiteness under conjugate-orbit deformation variables (Galois-norm argument); H²(W̄,ℤ/2) as a filtered union of permutation modules, invariants = orbit sums `(P,T_O)` vanishing at marks; evaluation at algebraic marks is the restriction of one rational class; local constancy on `W(ℚ_p)` covers vanishing t or d at `e_p`.
**§17.** `h=s z e c` with J-part z solved by Newton along the exceptional product T (F′ a nonzero constant on each exceptional over a J-mark), quotient fixed by a rational shift `zδ`; S-part and `c₁` by iteration; `(ec₂,b)=1`. Checked.
Non-blocking requests: no positivity at `e_p` used in model 3 (state it); §0 headline = model 3; name the induction rule in §15.

## R4 `3ba5e7d5f…` — fourth model and the moving-norm separation
Model 4 adds, for every fixed ordinary abelian variety A (selective version: A(ℚ) Zariski dense), points of height in `[n,n³]` at every infinite n via relative rigidified-Picard frame towers with `[m]` transitions. Spot-checked: (A)/π₁ at the union (fibre-torus images killed by i!-divisible character inclusions; `π₁(X_i)×π₁(A)` killed by old (A) and `[m]`); H¹,H² of A die under `[m]^*`, so §13.1 and the Brauer obstruction persist; no new geometric units; weights `w(λ)/N_i²` transition-invariant; §20.3 finiteness via (7), an ordinary section of `L₀^l` nonzero at b and the Galois norm `∏σ(a c_j^l)∈D∖0`; selective version adds no points on ordinary B with B(ℚ) finite. §22: Pell `x²−(P²−1)y²=1` has only `ℚ[P]` solutions in models 2–4 (characters carry trivial √d-involution), so the supplied-unit PW window fails — a further not-U witness. Requests (non-blocking): effectivity remark for w(λ)>0, model-4 label kept separate from the STATUS row, explicit FLT3 reference.

## R5 `2d5ce1b0e…` — fifth model (end extension of a nonstandard true-arithmetic B)
Claim: IOpen+Bézout+(Sep)+DL⁺+all fixed-rank Gram LLL, end-extending B, plus PW for all nonscalar radicands and scalar `d₀c²` with `c|L₀`, with no (G)/ES at P; PW fails at `d=2q²` (q>L₀) and the elliptic window fails, so not U. Checked at design level: the (G) obstruction now via injective generic adelic marks at **all internal primes** and transferred reciprocity for a fixed-dimension K-algebra representing `C₀` (with (9) `H²(W̄,ℤ/2)=0`); (8) suffices for Lemma 1.2's lower bound; strengthened (1) by the joint-orbit isomorphism; §25.1 twisting at temporary K-points; `C∈SL_r(K)` harmless since K is relative finite; §25.3 ε-slack argument; §26 Pell-tower finiteness (σ-pairing); §27 PW bracketing; §28 d=2q² failure. Read-through only: §§23.1–23.2 many-sorted elementarity and generic adelic lifting.

## R5a `a395c3d3b…`
Clarification pin, same theorems. All GHOST2 requests from R4/R5 resolved (w(λ)>0 effectivity; 4a/4b not STATUS rows; R∩K=B and independence from ES in ℕ; fixed dimension n² for C₀; σ-pairing; C∈SL_r(K) relative-finite cost). Added §10.2/§13 bookkeeping detail read, no new issue.

## Stable pins `579f2e656…`, `fa0f5710d…`
New mathematics checked: (i) all five models satisfy full Farey/Th(n)/proper binary reduction via rank-two Gram LLL: `|b₁|⁴≤2S⁴` for `(S²x−by)²+y²` (weaker than z82 §2's `3A²≤4S⁴` but its proof only needs coordinates `<2S` and `y≠0`); (ii) model-5 character check: a nontrivial K-character of H would yield, via `Pic D=0`, a bounded equivariant tensor non-constant on Y; (iii) transfer order for (8) via the Ev-schema. Re-ran `scripts/z83_ie1_mixed.py` (9564 lifts, 114186 escapes, max 6 enlargements; matches; an ordinary z83 check, not a GHOST model).

## `fb0006bbc…` (§7 only)
Two §7 bullets; model text unchanged. G10 addendum (in a U end extension of true B, for nonscalar Pell γ of d=2 some `γ²ε^{−2r}` is infinitely divisible in G) re-derived in sketch: PW at `d=2H²`, `H=Y_{l!}` gives `θ²≡ε^{2r(θ)} (mod H)`; with `γ=ε^{a_n}β_n^n`, strong divisibility of ordinates forces `n|2(r−a_n)`. Consistent; Assessment-level only, correctly marked not for promotion.

## Independent vs same-engine coverage
All checks are by hand from the note text and standard theorems, independently of the author's reasoning and of the other reviews (none read). Computations: (1) my own brute-force replay of the n=1 Jacobi exclusion (`t,u<120`, 14161 coprime cases, none with −t a square mod `4tu−1`; script in the campaign scratch `RGHOST2-scratch/g1.py`, not committed); (2) re-run of the author's pointer `scripts/z83_ie1_mixed.py` (same engine as the author; it checks z83's ordinary DL instance, not a GHOST model). The constructions are noncomputational; no Lean, no numerical certificate of any model.
