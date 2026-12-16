# z111 GHOST — independent hostile review (Claude "Fable" on Astra)

Reviewer: z111-rghost (other lab than the author). Charter: `campaign-z111/REVIEW.md`. Base `0421c518db074e47580d6bcfcd2d5f2c0c8d274a`.
File reviewed: `notes/z111/GHOST.md` on branch `side-agent/z111-ghost` (no scripts or data in the lane). This report is the only file I commit.

**Current verdict (R1a pin `268587f9b8e6bbb74105e754e2e3daca9a1d5178`, superseding R1 `d775e5227da7b0539a083ae62b946707cd9add74`): ACCEPT the theorem as scoped, at the coverage stated in §2.** The R1 wording items a–f are resolved in R1a. Not an IE₁ decision, not a U-model, nothing about ES in ℕ.

## 1. Pins

| Round | Author SHA | Outcome |
|---|---|---|
| R1 | `d775e5227da7b0539a083ae62b946707cd9add74` | Theorem accepted as scoped (IOpen + Bézout + Gram LLL at every fixed rank, prime `P` with no (G), no ES answer; `(Sep)` fails). No mathematical error found. Wording items a–f. `git diff --check` clean, one file changed. |
| R1a | `268587f9b8e6bbb74105e754e2e3daca9a1d5178` | Full diff since R1 read (34 changed lines, same theorem). Items a–f resolved: triage RECORD and a one-row STATUS delta with label and inputs; decoder sentence; real-orbit hypothesis made explicit (definite forms of equal determinant); injectivity of `D[Q]→L′`; `H=H°` recorded; `GL_r(R)` and persistence; restoration of Bézout/simple connectivity; floors for the final real closure; four squareclasses `1,−1,2,−2` at P. New §7 preserves leads G1, G1b (affine lemma), G2, G3, G4. ACCEPT. `git diff --check` clean. Note for the orchestrator: the delta says "replacement of the simple IOpen + Bézout clause"; the separate collection/PD/TS model in that STATUS row must be kept. |

## 2. What was checked, and how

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

## 3. Why this is not ES, not IE₁, and what remains

* The ring fails `(Sep)`, a theorem of U. Any ring homomorphism to ℤ with `e(P)=1` and divisible kernel refutes the 2–3 split at `P−1`, so the single-landing architecture cannot reach U.
* K and the ES→(G) decoder are theorems of the theory realized (MODEL §§5–6 use only division, Bézout, Gram LLL and van der Blij), so the model shows that this theory does not prove Γ′; `ES(P)` fails directly by positivity. `IOpen+Bézout ⊬ Γ′` was already implicit in `LOGIC_BEZOUT.md` by the same positivity argument (the author says so in §6).
* Open: a U-model with a prime missing `(G)_b`; whether any Gram-LLL consequence yields an instance of `(Sep)` (none known; would contradict the model).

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
