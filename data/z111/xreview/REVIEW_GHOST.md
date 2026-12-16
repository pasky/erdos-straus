# z111 GHOST — independent hostile review (Claude "Fable" on Astra)

Reviewer: z111-rghost (other lab than the author). Charter: `campaign-z111/REVIEW.md`. Base `0421c518db074e47580d6bcfcd2d5f2c0c8d274a`.
File reviewed: `notes/z111/GHOST.md` on branch `side-agent/z111-ghost` (no scripts or data in the lane). This report is the only file I commit.

**Current verdicts (latest pin R3 `c4d752e26cfd125ac7dcd21abbe521c787275570`).**
* **Model 1 (§§1–6; IOpen + Bézout + Gram LLL at every fixed rank, prime P without (G) or ES answer; `(Sep)` fails): ACCEPT as scoped**, at the coverage of §2.
* **§15 (DL⁺ is a theorem of U; it fails in models 1 and 2): ACCEPT**, fully re-derived (§3b).
* **Model 2 (§§8–14; adds `(Sep)` and escape-form DL) and model 3 (§§16–17; algebraic p-adic marks, adds DL⁺): NO ERROR FOUND.** The new arguments specific to each model were re-derived (§2b, §2c); the maintenance of the geometric invariants (§§9–11 and their Galois-orbit versions in §16.1–16.2) was read with spot checks only. **Cross-review of those passages is PARTIAL; I do not certify them line by line.** A STATUS row for models 2–3 should wait for a full audit of those passages; model 1 does not depend on them.
* Not an IE₁ decision, not a U-model (the elliptic window of z78 §7 fails in all three), nothing about ES in ℕ.

## 1. Pins

| Round | Author SHA | Outcome |
|---|---|---|
| R1 | `d775e5227da7b0539a083ae62b946707cd9add74` | Theorem accepted as scoped (IOpen + Bézout + Gram LLL at every fixed rank, prime `P` with no (G), no ES answer; `(Sep)` fails). No mathematical error found. Wording items a–f. `git diff --check` clean, one file changed. |
| R1a | `268587f9b8e6bbb74105e754e2e3daca9a1d5178` | Full diff since R1 read (34 changed lines, same theorem). Items a–f resolved: triage RECORD and a one-row STATUS delta with label and inputs; decoder sentence; real-orbit hypothesis made explicit (definite forms of equal determinant); injectivity of `D[Q]→L′`; `H=H°` recorded; `GL_r(R)` and persistence; restoration of Bézout/simple connectivity; floors for the final real closure; four squareclasses `1,−1,2,−2` at P. New §7 preserves leads G1, G1b (affine lemma), G2, G3, G4. ACCEPT. `git diff --check` clean. Note for the orchestrator: the delta says "replacement of the simple IOpen + Bézout clause"; the separate collection/PD/TS model in that STATUS row must be kept. |
| R2 | `dc0ddc1c143cac984dfeaf96015bcee808c76498` | New §§8–14 (second model). Full diff read. No error found; coverage in §2b; requests 1–5 (labels per model, DVR statement, sign use in §13.2, exact citation for the U-failure, G7 obstacle). `git diff --check` clean. |
| R2a | `3320c4dcd570407965ef8dab6131e072f8275190` | Full diff since R2 read (20 lines): models labelled, STATUS delta keeps the collection/PD/TS clause and compares with z83 `T_Π` (which already has IOpen + Bézout + `(Sep)` + DL but fails rank-four LLL), marked DVR lemma with `D↪ℚ[[P−1]]`, geometric unit inventory, `Pic(W)/2` ambiguity, sign use, normality for z78 §7 Thm D. Requests 1–4 resolved. My R6 (Π⁺) not yet reflected. `git diff --check` clean. |
| R3 | `c4d752e26cfd125ac7dcd21abbe521c787275570` | Full diff since R2a read (79 lines): §15 (Π⁺/DL⁺ with credit to this review's R6 and the director; U-proof and failure in models 1–2), §§16–17 (third model with marks in `ℚ_p∩ℚbar`, full DL⁺). §15 ACCEPT. §§16–17: no error found, partial coverage (§2c). Requests: unit-value mechanism without real paths, reason for `F′(X)` invertible modulo T, honest label for models 2–3, prime-ideal picture, leads G7/G8 into §7. `git diff --check` clean. |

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

## 3. Why this is not ES, not IE₁, and what remains

* The ring fails `(Sep)`, a theorem of U. Any ring homomorphism to ℤ with `e(P)=1` and divisible kernel refutes the 2–3 split at `P−1`, so the single-landing architecture cannot reach U.
* K and the ES→(G) decoder are theorems of the theory realized (MODEL §§5–6 use only division, Bézout, Gram LLL and van der Blij), so the model shows that this theory does not prove Γ′; `ES(P)` fails directly by positivity. `IOpen+Bézout ⊬ Γ′` was already implicit in `LOGIC_BEZOUT.md` by the same positivity argument (the author says so in §6).
* Open: a U-model with a prime missing `(G)_b`; whether any Gram-LLL consequence yields an instance of `(Sep)` (none known; would contradict the model).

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

## 5. Leads inventory (public `.leads`), to be completed at the final pin

At R1a: G1 (residue place/sink diagonal) — note §7, open. G1a (positivity excludes (G)) — note §6, proved. G1b (finite-rank coefficient modules) — note §7 with proof; I verified the argument (`sN ≤ r(c+(N−1)(k+1)+1)`, `N→∞`). G2 (split host `n=qr`, and the single-prime PA-host variant; U+DC reading; necessary `q≡r (8)`, pseudosquare) — note §7, open. G3 (real quadratic order under (E), −1 nonsquare) — note §7, marked unverified. G4 (one-pole curve tower) — note §7, retired with reason. G5 — the pin. G5a (positivity applies to z73 model) — note §6. G6/G6a (anchor plus p-adic marks, Brauer class `(−t,−Pd)`, target LLL + (Sep)) — in progress, not pinned.

Limitations: one reviewer, about three hours, no formalization. No unqualified promotion is proposed; a second independent audit of §§3–5 is advisable before a STATUS headline.
