# z111 GHOST — independent hostile review (Claude "Fable" on Astra)

Reviewer: z111-rghost (other lab than the author). Charter: `campaign-z111/REVIEW.md`. Base `0421c518db074e47580d6bcfcd2d5f2c0c8d274a`.
File reviewed: `notes/z111/GHOST.md` on branch `side-agent/z111-ghost` (no scripts or data in the lane). This report is the only file I commit.

**Final verdicts at the final author commit `fb0006bbcb3179caeffc7ea1675966a129fcbb49` (named in `GHOST.done`; identical to the stable main pin `fa0f5710d5d817259ff666ce82740f4f50361bcd` outside §7).**

| Part of `notes/z111/GHOST.md` | Verdict | Coverage |
|---|---|---|
| Model 1, §§1–6: IOpen + Bézout + Gram LLL at every fixed rank; infinite prime P, 1 modulo every ordinary m, with no (G) of any size and no ES answer; `(Sep)` fails | **ACCEPT as scoped** | §§1, 1.2, 2, 2.2, 6 re-derived line by line; §§3–5 read with targeted re-derivations (§2 below) |
| §15: DL⁺ (retained coprime cofactor) is a theorem of U and fails in models 1, 2 | **ACCEPT** | fully re-derived; originated in this review (§3b) |
| Model 2, §§8–14 (adds `(Sep)` and escape-form DL) and model 3, §§16–17 (marks in `ℚ_p∩ℚbar`, adds DL⁺) | **NO ERROR FOUND; not certified in full** | arguments specific to each model re-derived (§2b, §2c); maintenance of the geometric invariants (§§9–11, §13 bookkeeping, §16.1–16.2) read with spot checks only |
| Model 4, §§18–22 (fixed abelian height windows; fails moving PW) | **NOT REVIEWED to acceptance standard** | read once; four elementary points checked (§2d) |
| Model 5, §§23–29 (true-arithmetic initial segment, adelic marks, PW for nonscalar radicands) | **NOT REVIEWED** | statement, scope and the genus-obstruction paragraph of §27 read (§2d) |

No part is an IE₁ decision or a U-model (the author says so; the note exhibits a failing U-theorem for each model). Nothing concerns ES in ℕ. No unqualified promotion is proposed: a STATUS row can rest on this report only for model 1 and §15.

## 1. Pins

| Round | Author SHA | Outcome |
|---|---|---|
| R1 | `d775e5227da7b0539a083ae62b946707cd9add74` | Theorem accepted as scoped (IOpen + Bézout + Gram LLL at every fixed rank, prime `P` with no (G), no ES answer; `(Sep)` fails). No mathematical error found. Wording items a–f. `git diff --check` clean, one file changed. |
| R1a | `268587f9b8e6bbb74105e754e2e3daca9a1d5178` | Full diff since R1 read (34 changed lines, same theorem). Items a–f resolved: triage RECORD and a one-row STATUS delta with label and inputs; decoder sentence; real-orbit hypothesis made explicit (definite forms of equal determinant); injectivity of `D[Q]→L′`; `H=H°` recorded; `GL_r(R)` and persistence; restoration of Bézout/simple connectivity; floors for the final real closure; four squareclasses `1,−1,2,−2` at P. New §7 preserves leads G1, G1b (affine lemma), G2, G3, G4. ACCEPT. `git diff --check` clean. Note for the orchestrator: the delta says "replacement of the simple IOpen + Bézout clause"; the separate collection/PD/TS model in that STATUS row must be kept. |
| R2 | `dc0ddc1c143cac984dfeaf96015bcee808c76498` | New §§8–14 (second model). Full diff read. No error found; coverage in §2b; requests 1–5 (labels per model, DVR statement, sign use in §13.2, exact citation for the U-failure, G7 obstacle). `git diff --check` clean. |
| R2a | `3320c4dcd570407965ef8dab6131e072f8275190` | Full diff since R2 read (20 lines): models labelled, STATUS delta keeps the collection/PD/TS clause and compares with z83 `T_Π` (which already has IOpen + Bézout + `(Sep)` + DL but fails rank-four LLL), marked DVR lemma with `D↪ℚ[[P−1]]`, geometric unit inventory, `Pic(W)/2` ambiguity, sign use, normality for z78 §7 Thm D. Requests 1–4 resolved. My R6 (Π⁺) not yet reflected. `git diff --check` clean. |
| R3 | `c4d752e26cfd125ac7dcd21abbe521c787275570` | Full diff since R2a read (79 lines): §15 (Π⁺/DL⁺ with credit to this review's R6 and the director; U-proof and failure in models 1–2), §§16–17 (third model with marks in `ℚ_p∩ℚbar`, full DL⁺). §15 ACCEPT. §§16–17: no error found, partial coverage (§2c). Requests: unit-value mechanism without real paths, reason for `F′(X)` invertible modulo T, honest label for models 2–3, prime-ideal picture, leads G7/G8 into §7. `git diff --check` clean. |
| R4 | `3ba5e7d5f8d5009eec80530c9e873c6ff5b4a52b` | Diff since R3 read in full for §§0–17 (requests of R3 resolved: unit-value mechanism via the unit inventory, reduced divisor of T, honest §0 label, prime-spectrum/henselian check of `R/ker e_p`); accepted. New §§18–22 (model 4) read once, not audited. `git diff --check` clean. |
| R5 | `2d5ce1b0e091f43a1fdb07ca12dd07b457188aea` | §§1–22 unchanged except one §0 line; new §§23–29 (model 5) not audited. `git diff --check` clean. |
| R5a | `a395c3d3be3560f693f7a9859b15c28fe668b8df` | Diff since R5 read in full for §§0–17: §0 rewritten per model with review pointers and "none is a model of U"; §7 leads extended (G5–G9b, pointers to the director's `PELL.md`, `ORDER.md`); bookkeeping clarifications in §§9–13, 16–17 (jets over `ℚbar`, Gauss content, order-stabilization level `j₀`, no rational character of the frame group, side assignment at primes dividing a nonzero value, diagonal levels, linear systems for tangent lifts over `k_p`). No theorem changed; no objection. Changes to §§18–29 not audited. `git diff --check` clean. |
| stable | `579f2e656eb8349e4399ba7ae8554b6cc10cc8fe` | Diff since R5a read in full (9 lines; §§0, 7, 15, 23, 29). §0: model-3 STATUS text marked "review partial, not proposed for STATUS". §7: G10 as an unverified lead. §15: sanity replay of the existing `scripts/z83_ie1_mixed.py`; I replayed it (`9564 lifts, 114186 coprime divisor escapes; maximum 6 enlargements`, identical); as the author says, it is not a test of the retained-cofactor form. §29: new comparison sentence "all five constructions include full Farey brackets, `Th(n)` and proper binary reduction" from rank-two Gram LLL; I checked the substitution into z82 `FAREY_IE1` §2 (`A·A/2≤S⁴` gives `A²≤2S⁴`, hence `|S²x−by|,|y|<2S`, `y≠0` for `S≥2`, `|yt−x|<4/S≤32/Q`), so it holds rel. that section for every ring with IOpen + Bézout + rank-two Gram LLL; for models 2–5 it inherits their review status. Verdicts unchanged. `git diff --check` clean; cumulative diff since base is the single file `notes/z111/GHOST.md` (893 lines). |
| stable 2 | `fa0f5710d5d817259ff666ce82740f4f50361bcd` | Diff since `579f2e656` read (28 lines): one phrase of the §0 Label (model 5 "sketch-level, partial review, not proposed for STATUS") and edits inside §§23–27 (model 5, answering another reviewer). §§1–22 are byte-identical apart from that Label line, so all verdicts carry over. Model 5 edits not audited. `git diff --check` clean. |
| leads | `fb0006bbcb3179caeffc7ea1675966a129fcbb49` | Diff since `fa0f5710d` read (§7 only: pointer to the director's `AXIS.md`, and a "G10 addendum" marked "lead, not for promotion"). I checked the addendum's argument as a lead: correct relative to supplied-unit PW being a U-theorem at `d=2` and `d=2H²` (z75 `IE1_PUSH2` §1, not re-audited) and true arithmetic in the initial segment B; the conclusion sharpens to `n | (r−a_n)`. It is a necessary condition on U end extensions of a true-arithmetic B, not a statement about any of the five models. All model text byte-identical; verdicts unchanged. `git diff --check` clean. |
| final | `fb0006bbcb3179caeffc7ea1675966a129fcbb49` | `GHOST.done` names this commit. Ancestry from the base, cumulative `git diff --check` and the scoped diff checked: one file, `notes/z111/GHOST.md`, 902 lines; author worktree clean apart from the harness `.pi/`. §§1–17 as reviewed (the only differences from the texts I read section by section are the edits listed in the rows above). |

## 2. What was checked, and how (model 1)

**Claim (R1 §0).** There is a countable signed discretely ordered ring `R=e⁻¹ℤ` which is Bézout, satisfies `IOpen`, has an LLL-reduced unimodular basis (size-reduced, Lovász at 3/4, exact) for every positive definite symmetric matrix over R of every ordinary rank, and has an infinite prime `P`, `P≡1` modulo every ordinary m, with no (G) data of any size and no ES triple. `(Sep)` fails at `P−1` (the 2–3 split), so R is not a model of U, `IE₁⁻` or `IE₁`.

**Independently re-derived line by line (no reliance on the author's wording).**
* §1: `R=e⁻¹ℤ` Bézout from D Bézout; submodularity of the coarse height; existence of a flag with stable blocks in an incomplete ordered group (the step "the span of all stable subspaces of smaller slope is proper" holds: each added stable B raises the height by less than `(dim increase)·slope(B)`); "every proper subspace of a block has infinite normalized volume".
* §1.2 (no bounded unstable tensor): Kempf's optimal cocharacter over K; splitting its flags by an adapted D-basis is conjugation by `P(λ)(K)` and stays optimal; semistability of the lowest component for `(ker χ)°` (first-order/second-order argument); existence of a χ^b-semi-invariant f over ℚ with `b>0`; the factorization `g=klu` and finiteness of `l·v`; Abel summation `χ(l)=∏ vol(prefix)^{drop}` and its infinitude from strict stability; `f(v)∈D∖0` is not infinitesimal because finite elements of D are rational. The closed-orbit statement via the ideal of the closed orbit.
* §2: identity (1); the left-H-equivariant splitting `ℚ[H]→ℚ[G]` and its independence of the frame; "a regular function on Q finite at T lifts to a bounded tensor, hence equals `e(v)(1)∈ℚ`"; injectivity of `D[Q]→L′` (same largest-coefficient test); the existence of a bounded frame `Z₀` (closedness of real orbits, standard parts).
* §2.2: exactness of the LLL tests (7/8 slack inside blocks, infinite ratio across strictly increasing slopes, joint reduction of equal-slope groups); the output change is in `GL_r(R)`; reducedness is an open condition on Gram entries and persists in later rings.
* §6: P prime in every level and in R; positivity propagation for (G) and for ES along the real component of `P>0`; impossibility of (G) at `n=1` (`(t/4tu−1)=1`); the `(Sep)` instance is z79 `IE1_BASE` §8 with `p=2,q=3,h=P−1`; no root modulo P of a rational nonsquare.

**Hand tests (reviewer's, all consistent with the note).** (i) Rank 2, determinant 5 with infinite leading coefficient: the reduced Gram must be ordinary; the transporter is a torsor under the norm-one torus of `ℚ(√−5)`; a bounded weight-m function exists iff the ideal `(a,b+√−5)^m` is principal up to ℚ, in which case the minimal stabilizer is trivial and T already lies in `G(D)` over a saturated base; otherwise a generic angle is adjoined and the Gram becomes `e(S)`. (ii) Trivial stabilizer gives `gT=Z₀`. (iii) Landing consistency of van der Blij: a unimodular symmetric matrix keeps its signature along the component because its determinant is `±1`. (iv) Over `ℚ[x]` no stable block of rank ≥2 exists (ordinary reduction over a polynomial ring), so the new operation only acts over bases of dimension ≥2; no contradiction. (v) With a minimal-stabilizer tuple over a saturated base the group H is automatically connected (the lift of the indicator of Q is a bounded tensor moved by `H∖H°`); the note's component-torsor paragraph is therefore harmless.

**Brute-force replay.** `RGHOST-scratch/g_square.py` (outside the repository): no (G) at `n=1,9,25,…,169` with `d≤400`, and (G) present at the nonsquares tested. This only replays the terminal arithmetic fact; the theorem itself is not computational.

**Read and spot-checked, not fully re-derived.** §3.1–3.3: `π₁` of the deformation `A[t,𝔪/t]` (loop dies along the section through the zero tangent vector), P-fibre claims, finiteness on pointed covers for row, floor and deformation, the pointed-cover subgroup `(N∩π₁^geom)·s(Gal)`, the exceptional multiplicity `c=min(ord_e b_k+k)`, "automatic after Bézout" via Prüfer. §4.1–4.3: the frame inequalities (`a^j b^i∈D∖ℚ` when the class is non-torsion; torsion classes die on a saturated base), covers of frames and of transporters via the characteristic polynomial, the vertical/horizontal divisor split in §4.2. §5: the inverse-limit choice of tangent vectors. I followed every argument and found no gap, but I did not stress the stabilization bookkeeping (§3.1 third bullet, §4.2) or the diagonal limits with independent examples.

**Same-engine versus independent coverage.** There is no engine. All checks above are my own derivations from the stated inputs. External inputs taken as stated and not re-proved: Kempf's rationality theorem, Matsushima, complete reducibility, the homotopy exact sequence for torsors under connected groups in characteristic zero, invariance of geometric `π₁` under algebraically closed extension, Shepherdson, integral closure of Prüfer domains, z84 §4.1 (statement of Gram LLL), z109 MODEL §§5–6 and z108 COMPLEX §2.1 (K and the decoder), z79 §8 (Sep).

## 2b. What was checked for model 2 (§§8–14)

**Re-derived independently.**
* §8.1: `R={a∈D : e_p(a)∈ℤ_(p) ∀p}` is discrete, has ordinary residues modulo every m, is Bézout when D is (the rational γ with `v_pγ=min`; a D-row with locally unimodular evaluations becomes an R-row after adding one rational multiple of `(g,−f)`), contains `TC` for a suitable `C∈SL_r(ℚ)`; P stays prime; floors by a rational correction.
* §12.2 (Sep for arbitrary coprime switches): side assignment by zero evaluation; coincident marks can be sent to different sides (selected lifts at `t=0`, unselected at `t=1`); detachment; partition of `div h₀`; the three divisorial coprimalities with no simultaneous marked zero; valuation redistribution. Hand walk-through of the 2–3 split of `P−1` from `ℚ[P]` (two deformations and one row) reproduces `P−1=(t y)(t₂)`.
* §12.3: both branches of (3a) and the iteration `x↦c−bG(x)`.
* §13: Hochschild–Serre step (the `(1,1)` piece is `(a,P)`, zero at marks), `(P,t_a)` at marks with `t_a=0` through `(1+tc,t)=(1+tc,−c)` and `c(m)=d(P−1)(v)≠0`, unramifiedness of `C=(−t,−Pd)` on `W`, the local symbols at odd p and at 2, real invariant at `e_*`, reciprocity.
* §10.3 for operation (3), §11.1 (lifting obstruction via (2), Picard group of the S-torsor, `z=1` at all marks, Hasse principle for the S-torsor at each mark), §14 (no new field point on `y²=x³−2`; z78 §7 Thm D is a U-theorem).

**Replay (reviewer's script, outside the repository).** `RGHOST-scratch/hilbert_g.py`: for all 6544 integer pairs `(t,u)`, `|t|,|u|≤60`, `d=4tu−1`, `(d,t)=1`, `−t` a square modulo d, every finite Hilbert symbol `(−t,−d)_p` is `+1` and no case has `t,d>0`. This replays only the local arithmetic of §13.2.

**Read, no objection found, not re-derived.** §9.2 (order bounds for algebraic power-series coefficients), §10.2 (uniform order bound independent of the number of split variables; new jets), §11.2 (restoration of (A) through the factorial-power torus tower; real paths), §13 first two paragraphs (diagonal bookkeeping, "protect a finite list at each step"). These are the places a second audit should attack.

## 2c. What was checked for model 3 (§§16–17)

**Re-derived independently.** §16.1 arithmetic with integrality in `ℤ_p` (ordinary residues, rational corrections by density, Bézout, the unimodular ℤ-lattice with prescribed local components `e_p(T)⁻¹ℤ_p^r`). §16.2: the order on the ℚ-form through a conjugation-stable point `t_a=Z_O η_a` and the norm argument giving "finite ⇒ rational" without geometric finiteness of old coefficients. §16.3: `k_p`-points of the simply connected torsor from `ℚ_p`-points; orbit products `T_O` and the classes `(P,T_O)` at marks; evaluation of `C=(−t,−Pd)` at a p-adic mark including `t_p=0` and `d_p=0`. §17: finiteness of J, the simple Hensel root in `k_p`, `F(X)−a∈T·D`, Newton lifting to a power of T divisible by z, the rational correction `Y+zδ` making the quotient p-integral, `s c₁ | b^{k+l}`, CRT, and the complementary cofactor `e c₂` coprime to b.

**Consistency checks (reviewer's).** The Π⁺ obstruction of §3b does not apply to `e_p:R→ℤ_p∩ℚbar` (henselian) nor to `e_*:R→ℚ` (not integral, so an odd cofactor may vanish there). `ker(e_*|R)` is a maximal ideal with residue field ℚ and `R/ker(e_p|R)` becomes a henselian discrete valuation ring in the limit. z110 BRAUER (which uses only Bézout, `(Sep)`, Gram LLL and the integer part) gives `Br(R)=0` in models 2–3; this is consistent with (2) of §8.2 and reciprocity.

**Not re-derived.** The assertion that the jet, order-bound, separated-pullback and protection arguments of §§9, 12 "are geometric" and carry over to Galois orbits of algebraic centres with growing fields of definition (§16.1–16.2), and everything listed as not re-derived in §2b.

## 2d. Models 4 and 5 (not reviewed to acceptance standard)

Model 4 (§§18–22). Checked only: all marks sit at `z=O` with frames 1, so the H-coordinates at every mark are the rational coordinates of O and one rational normalization makes the tuple integral and primitive at every p-adic mark; the H-frame has magnitude `M^{w(H)}=n²`; the final inequality of §20.3 (`M^{l w[F:ℚ]/N²}·|∏σ(a c_j^l)|` bounded, with the product a nonzero element of the old D) does give a contradiction once the preceding comparisons are granted; Pell solutions in `ℚ[P]` for `d=P²−1` are `T_k(P)` of ordinary degree, so a free line above all powers of P refutes the PW window; the Fermat-cubic variant contradicts a U-theorem by design. Not checked: `Pic(B)=Pic_{A/ℚ}(Dbar)` and its exhaustion by free Galois-stable lattices under `[m]^*`; (A) at the limit of the frame/isogeny tower; independence of the ordinary local norms from the moving class; (7); compatibility with jets, separation and marks under §18's changed invariant.

Model 5 (§§23–29). Read: §23 statement, §29 scope, and the genus paragraph of §27. The obstruction there no longer needs a landing: `(−t,−Pd)=C₀+(a,P)` with `C₀∈Br(K)[2]`, K the fraction field of the true-arithmetic scalars; every internal finite invariant of `C₀` vanishes (local computation as in §13.2 with P a unit square, which I re-checked), the real one does not, and reciprocity for algebras of a fixed dimension transfers. This is coherent, and "no unital map R→ℚ" agrees with the necessary condition of §3b. Everything else (many-sorted elementary extensions, generic adelic lifts, relative transporter without a permanent rational point, norm tori, the PW arguments) is unaudited by me.

## 3. Why this is not ES, not IE₁, and what remains

* Each model fails a named theorem of U, so none decides `IE₁ ⊢ ES`: model 1 fails `(Sep)` (2–3 split of `P−1`) and DL⁺; model 2 fails DL⁺ (Π⁺ at `h=P−1`, `a=2`); model 3 fails the elliptic height window of z78 `IE1_UNITS` §7 (no new field point on `y²=x³−2`; base and step of that window hold in every normal IOpen ring, and R is Bézout); model 4 (as claimed) fails supplied-unit PW at `d=P²−1`; model 5 (as claimed) fails PW at one scalar `d=2q²` and the elliptic window.
* What the accepted part shows: K and the ES→(G) decoder are theorems of IOpen + Bézout + Gram LLL (z109 MODEL §§5–6 use only division, Bézout, Gram LLL and van der Blij), so model 1 shows that this theory proves neither Γ′ nor ES. `IOpen+Bézout ⊬ Γ′` was already implicit in `LOGIC_BEZOUT.md` by the same positivity argument (the author says so in §6); z83 `T_Π` already has IOpen + Bézout + `(Sep)` + DL with `¬ES(P)` but fails rank-four LLL (the author says so in §8). The new content is the closure under all fixed-rank Gram LLL (model 1) and its combination with `(Sep)`, DL⁺ (models 2–3, not certified in full here).
* Necessary conditions extracted on the way (§3b and the director's generalization): in a U-model no ring homomorphism to ℚ, or to any ring that is not henselian at a prime b, can kill a positive element while keeping b a nonunit; so rational landings and rational marks are excluded for U.
* Open: a U-model with a prime missing `(G)_b`, or a U-proof of Γ′. Nothing here bears on B2 or on ES in ℕ.

## 3b. Reviewer-originated observation (marked as such; director notified in `ISSUE-RGHOST`; needs independent check)

**Π⁺.** For `F(X)=X+2X²`: `∀h>0 ∀a ∃d,e,x [de=h ∧ d≥1 ∧ e odd ∧ 0≤x<d ∧ d | F(x)−a]`. It is `∀E₁` and a theorem of U by one application of the induction rule to `S(j): ∃d,e,x (de=h, d≥1, 0≤x<d, d|F(x)−a, (e odd ∨ d≥j))`; this is the state of z83 `IE1_DECIDER` §1 with the odd cofactor kept (base `d=1,x=0`; step: keep, or double d using that exactly one of `x,x+d` works modulo `2d`).

**It fails in both models.** A ring homomorphism `φ:R→ℤ_(2)⊂ℚ` (`φ=e` in model 1, `φ=e₂` in model 2) with `φ(P−1)=0` sends an odd e to a nonzero value, so `φ(d)=0`, and `d | x+2x²−2` gives a rational root of `2X²+X−2` (discriminant 17). So `Π⁺(P−1,2)` fails.

**Status.** The author (§15, G8) and the director (`GHOST.direct` 02:07) each re-derived Π⁺ and generalized it to DL⁺ (`X+bG`, cofactor coprime to b); I re-derived DL⁺ at R3 (invariant `((e,b)=1 ∨ d≥j)`, step `d↦cd`, `c=gcd(e,b)`, `x↦x+kd`). A check by the second reviewer was requested by the director.

**Consequences.** (i) In model 2 "all DL" is true for the z83 §6 formulation only through its coprime-divisor escape: by the author's (3a) every h not dividing an ordinary power of b has a divisor >1 coprime to b, so no digit lifting at infinite precision occurs. A STATUS row must say this. (ii) Any architecture whose marks are ring homomorphisms to ℚ (or to a non-2-henselian ring) killing a positive element is not a U-model, independently of the elliptic window; marks would have to take values in p-henselian rings. Neither point contradicts a claim of the pins; both sharpen the scope.

## 4. Items raised at R1 (all resolved in R1a)

a. Triage `RECORD` (logic relaxation; same STATUS gate) and a STATUS delta of at most 6 lines naming the theory once, "PROVED (internal; rel. Kempf, Matsushima, étale `π₁` inputs)", the failures of M, `S₄`, `Q₂,₃` at P and of `(Sep)`.
b. One sentence each: K and the decoder hold in the realized theory; `IOpen+Bézout ⊬ Γ′` already followed from z73.
c. Write the injectivity of `D[Q]→L′`.
d. Do not rely on a disconnected H (reviewer remark (v); optional to record).
e. State that the final change is in `GL_r(R)` and that reducedness persists.
f. §6: say that each transporter stage destroys Bézout and simple connectivity, restored before the next request, and that floors are for the real closure of the final fraction field.

## 5. Leads inventory (public `GHOST.leads` against the note at the stable pin)

| Lead | Where in the note | Status |
|---|---|---|
| G1 residue-place / sink diagonal | §0.1, §7 | open, kept |
| G1a connected positivity excludes (G) | §6 | proved (used) |
| G1b finite-rank coefficient modules | §7 with proof | verified by me; insufficient alone |
| G2 split host `n=qr`, PA-host variant, U+DC reading | §7 | open, kept |
| G3 real quadratic order under (E) | §7 | unverified lead |
| G4 one-pole curve tower | §7 | retired with reason |
| G5, G5a bounded tensors; positivity for z73 model | §§1–2, §6, §7 | model 1 |
| G6, G6a several marks; `H²` off P rather than `H¹` on the P-fibre | §§8–14, §7 | model 2 |
| G7 geometric Picard frames for abelian windows | §§18–22, §7 | model 4, unreviewed here |
| G8, G8a Π⁺/DL⁺ and algebraic p-adic marks | §§15–17, §7 | §15 accepted; model 3 |
| G9, G9a bare norm-torus adjunction after LLL | §22, §29, §7 | retired with reason |
| G9b PA-scalar architecture; open angle test for scalar multiples | §§23–28, §7 | model 5, unreviewed here; residual problem stated in §28 |
| G10 horizontal divisors through the identity of the norm torus versus filtered halving; `r²+2=YT` repair idea | §7 | unverified lead, kept as such |
| G10 addendum: in a U end extension of true-arithmetic B, every nonscalar Pell unit γ of 2 has a scalar r with `γ²ε^{−2r}` divisible by every ordinary n | §7 (also `GHOST.leads` 03:15) | lead; argument checked by me rel. PW∈U; not promoted |

Inventory result: every lead in `GHOST.leads` (G1 through the G10 addendum, 21 entries) is represented in §7 or in a model section of the final note. One item exists only in `GHOST.done`: an ad hoc finite analogue of §28 (six pairs `(m,q)`, 75,072 rotation checks) with no script in the repository; the author states that no proof relies on it, and it is not replayable. Nothing else was found missing.

Reviewer-originated items are confined to §3b of this report (Π⁺) and three remarks sent to the author (automatic connectedness of the minimal stabilizer, the U+DC reading of G2, the consistency check `Br(R)=0`); none is used to accept anything it helped to produce except §15, which was re-derived by the author, the director and (per the director) is being checked by the second reviewer.

## 6. Outstanding issues

1. Models 2–3: the invariant maintenance (§§9–11, §13 first paragraphs, §16.1–16.2) needs a full independent audit; my partial reading found no gap. Until then the STATUS delta proposed in §0 of the note (which is model 3) is not supported by this report alone.
2. Model 1, §§3–5: the stabilization bookkeeping (§3.1 third bullet, §3.3 deformation, §4.2) was followed, not stress-tested.
3. Models 4–5: unreviewed by this report.
4. The proposed STATUS replacement must keep the separate collection/PD/TS clause of the existing §1E row (the note now says so) and should state "DL⁺" only for model 3; for model 2 "DL through its coprime-divisor escape".
5. Label: the note's single "PROVED rel. the named inputs" covers five constructions of very different review depth; master files should carry a label per model.

Limitations: one reviewer, about three hours for 902 lines of dense geometric argument, no formalization, no engine. For model 1 a second independent audit of the stabilization bookkeeping in §§3–5 is advisable; for models 2–5 it is required before any promotion.
