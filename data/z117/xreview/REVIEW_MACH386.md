# REVIEW_MACH386 — cross-lab live hostile review (Claude Opus) of lane MACH386 (GPT Astra), wave z117

Reviewer: RMACH386 (Claude Opus). Author branch `side-agent/z117-mach386` (worktree 0021). Base `69ca37b9c`.
Sources: `D/sources/openai-math` (openai/math `25d68c071b48`), families 386 and 383. Prefixes: S = Sha-finiteness main.tex,
R = elliptic/Sym^m RH main.tex, B = BSD main.tex, V = Vojta/strong Bombieri–Lang main.tex, T = arithmetic tensor geometry,
A = adelic comparison main.tex. `D = .pi/side-agents/campaign-z117` in the main checkout.
Live critique log: `D/MACH386.review` (timestamped R-items). This file is the committed summary.
Reviewer-originated mathematics is marked "(reviewer)"; it is unverified by the author unless stated.

## Pins reviewed
| author SHA | note sections | verdict |
|---|---|---|
| `82ec9b0af` | §§0–3 (toric log-tangent decoder; window theorem; screens) | ACCEPT-WITH-SCOPE (fixes 1–4 below) |
| `7cd859598` | §§0–6 (+ quadratic orbit test, 386 arithmetic-square/mask/code audit, Vojta constructions) | ACCEPT-WITH-SCOPE (fixes 5–9 below) |
| `16af69462` | §§0–9 (+ §2 rate, BSD extraction audit and (5), T/A audit and translation pairs, replay script) | ACCEPT-WITH-SCOPE (fixes A–C below) |
| `ceb1ec384` | §0 outcomes, §8 comparison, joint-menu toggles (CONDITIONAL on Dickson) | ACCEPT-WITH-SCOPE (A–C applied) |
| `242d3077b` | §7 forced common zeros of the `st:15.8` forms; multiplicity bound (6) | ACCEPT |
| `2d9baf906` | §9 Tate/Witt completeness check, (7), Witt index moment (8)–(9), rank test (10) | ACCEPT (citation fixes G1–G2) |
| `78d9fb0af` | §9 pointwise convex domination; projection to a bounded-degree hypersurface | ACCEPT (G1–G2 still owed) |
| `a64f65c2a` | §9 sharp two-digit cost (ruled-surface interpolation); G1–G2 applied | ACCEPT |
| `edfa54cda`, **`27f9c6470` (final)** | §0 verdict table, §3 F1 dyadic wording, §10 Z / SharpHigherABC / BSD reverse / function-field corners | ACCEPT (no required fixes) |

## Independent source verifications (reviewer)
* S:1701–1766 Prop `abseed:requests` (TeX): p is chosen with log p ~ (log M)^{1/102}, split completely in F; a switch requires
  period(T) > C_per D^{2g} l^g; each of ιz≡s, ιz≡s+ιτ holds with probability ≥ f = P^{-2/5} over embeddings, not jointly at one
  ι unless τ reduces to 0. Unverified manuscript claim.
* Lean counterpart `lean/OAI/NumberTheory/ShaAV/Seed/Request.lean:21–69`: `Input` allows **any** prime p ∉ S with
  u.P ≤ log p ≤ 2u.P, p ≤ M, log M ≤ u.P^103, T `Killed M` and `Hard (exp (u.P^101))`, under ∀ᶠ u in largeV, ∀ p M T. The class
  `Approximation` is instantiated at `ShaAV/Finiteness.lean:39` (`letI := stageTwo`), so it is plausibly in the export cone of
  the ShaAV comparator theorem (not separately compared). The Lean `Output` differs from the TeX statement (ordinary height
  ≤ P²/D² vs ≪ P/D²; switch height ≤ u.X^20 vs ≪ 1+P f^{1+1/g}; no "splits completely" in `Input`). Any citation must quote the
  Lean statement, not the TeX one.
* R:9917–10042, 16027–16080: band projections e_J (inf J > 0) annihilate the central (frequency-0) cell, hence constants.
* S:14101–14240 (`a:app:feasibility`) and S:14820–14876 (`2d:prime`, `a:thm:masks`): "simultaneous congruences for products"
  are momentum-cone/entropy statements for pressure systems; the "prime criterion" admits any unramified prime satisfying an
  inequality, but its conclusion is an averaged entropy/height inequality, not a congruence on integers.

## Pin 82ec9b0af — §§1–3

**§1 (exact projection), PROVED elementary — ACCEPT.** Checked the toric translation of V Thm `thm:T` (V:5316–5342) against
V:5226–5262 (Euler vector θ_w via ∂log; Lemma `lem:tan-euler`: residues weighted by contact orders) and V:5405–5416
(Λ_p = T_p^0 + ℤ_p p^{-1}θ̃_p). For (ℙ¹)^J with boundary {0,∞} in each coordinate, (2) is exactly this with θ_q = (ord_q z_j)_j
in the log basis. The proof that (3) forces c_q = 0 at a shared prime (contacts form an AP of step q; a and b = a+X are not both
≡ 0; w_i ≡ a·c_q in both order cases) is correct. The line-parameter set (L/D)ℤ was re-derived case by case (private simple,
private e ≥ 2 with q∤e or q|e, shared, non-contact). The size check is correct (every q ≤ J/2 with q∤X divides some z_j, j ≤ q).
Key reading: on this ambient Thm T is **vacuous** (unit log basis, all c_q = 0), so the obstruction concerns the author's own
tying condition (3), as the note's Scope says.

**§2 (window theorem), PROVED rel. BT, Mertens, PNT in APs, plus Rankin's ω-weights and Brun's pure sieve — ACCEPT, with scope fixes.**
Reduction (d ≤ 2p+1; all prime factors > J/2; d prime at large p; v ≤ 2p/J+2) and both halves (high ω(p+v) via Rankin weights,
Markov below √(3X) needing β < 2, Brun–Titchmarsh ⇒ X L^{-1-I(β)}; low ω via the two sieve rows, distinct-root exclusions,
Bonferroni truncation at k ≍ λ, weight majorization) were checked. Low-part exponent −3+2s−β log s at s = β/2 ✓.
My earlier live objection (R2.2: that BT alone suffices for larger windows) was **wrong** and is retracted: the hit index j
ranges over all of [1,J], so u can be ≍ p; only v is small.

**Quantitative scope (reviewer).** The proof gives exceptional primes ≪ π(X)(log X)^{-η(α)+o(1)}, with
η(α) = max_{1<β<2} min(2−β+β log(β/2), 1−β+β log β − α), attained at β = (1+α)/log 2:
η(0) = 0.0861, η(0.1) = 0.0459, η(0.2) = 0.0189, η(0.3) = 0.0040, η(0.35) = 0.0007. A heuristic (a hit needs
2^{ω(p+v)} ≳ L·v, i.e. ω(p+v) ≥ (1+θ)λ/log 2 for v = L^θ) reproduces the same threshold, so the exponent is the natural one.
Independent replay of a **necessary** condition (∃ j ≤ J with a (★)/h-line hit whose tied factor d has smallest prime factor
> J/2; C engine with an spf sieve, source in the appendix), fraction of primes in (X,2X] passing it:

| α, C, h | X=1e5 | 1e6 | 1e7 | 5e7 |
|---|---|---|---|---|
| 0.3, 1, 4 | 0.690 | 0.684 | 0.679 | — |
| 0, 1, 4 (J=p) | 0.568 | — | 0.551 | 0.546 |
| 0, 1, 8 | 0.335 | — | 0.336 | — |

Exact decoder test (every prime q | d private, i.e. q > j−1 and j+q > J; d squarefree; ord_q z_j = 1;
`D/RMACH386-scratch/window_exact.c`, the appendix source plus this privacy check), fraction of primes that **do** have an
admissible denominator. It reproduces the author's independent count 3252/8392 at X = 1e5 exactly:

| α, C, h | X=1e5 | 1e6 | 1e7 |
|---|---|---|---|
| 0, 1, 4 | 0.3875 | 0.3729 | 0.3736 |
| 0, 1, 8 | — | 0.2115 | — |
| 0.2, 1, 4 | — | 0.398 | — |
| 0.3, 1, 4 | — | 0.554 | 0.5505 |

The fractions are flat in X, as predicted by η(0) = 0.086 and η(0.3) = 0.004. So "almost all primes" is purely asymptotic:
more than a third of primes up to 2·10^7 are in the exceptional set.

**§3 screens — ACCEPT.** F1 (T1 Jacobi argument), F3, and F4/3361 (z_5 = 99·679, 99 not squarefree, 7 | z_5 and
z_12 = 161329 = 7·23047) re-checked. Brute-force replay of hjuv−u−v = n: 3361 → only (j,d,d′) = (5,99,679); 409 → none;
h = 8 at 131, 241 → none.

**Required fixes.**
1. State the rate η(α) and the numerical caveat above in §0/§2.
2. Triage METHOD-CX (self-built decoder; Thm T vacuous on the ambient), not BARRIER-SCOPED; align the §0 Result sentence.
3. Label: add Rankin/Hardy–Ramanujan ω-moments and Brun's pure sieve; cite the shared technique of z108 `STANDARD.md` §§6–11
   (same 2 log 2 − 1 exponent). The statement itself is not a duplicate (it constrains the tied factor, not the least
   denominator).
4. Minor: the factor (a+1) in the row-one exclusion is unnecessary; J > 4p+2 is trivially empty.

## Pin 7cd859598 — §§4–6 and the revised §0

* §0 now has Triage METHOD-CX and the right Scope (fix 2 done). Fixes 1, 3 and 4 were still owed at this pin.
* §2 example verified: 78121 ≡ 1 (840) is prime; u = 7102 = 2·53·67; d = 85223 is prime; 1+12p = 11d; x = 3u = 21306,
  P⁺(x) = 67, x/P⁺(x) = 318.
* **§4 orbit test, PROVED rel. Weil — ACCEPT.** s ≡ −(N+1) (mod t²) makes (x+1)/t integral (trace (s+2)/t, since s+2 ≡ −tp;
  norm (N+s+1)/t²). gcd(s,N) = 1 gives coprimality. Both conjugates exceed 1, so h = (log N)/2, the minimum. χ_p(s²−4N) =
  χ_p(s²−4). The incomplete character sum and the ≤ 2 zero residues are handled correctly. Independent replay of all 19
  screen traces (`D/RMACH386-scratch/orbit_screen.py`; 9, 4545, 131, 241, 3361 and the 14 (★) prime zeros): all conditions hold.
  This is the algebraic-point analogue of z113 `LIT.md` §4 item 1 ("rational points are free") and should cite it.
* §4 descent: correct. Fix 5: q | N splits in the level's own quadratic field (Δ ≡ s² mod q); other levels may ramify q in
  the compositum, which scales valuations uniformly and leaves the contraction (N)^{max(a,b)}. Add this sentence.
* §4 Lean distinction: verified (`ShaFiniteness/Twist/Defs.lean:41–45` `Hard`; `Twist/Approx.lean:36–40` `Often` = a fraction ≥ r
  of the embeddings `FinEmb K p`). Fix 6: the Lean `Often` has no "conditional on the embedding of F′" clause, unlike TeX Def
  `2a:switch`; mention it.
* §5 source quotes spot-checked against R:9633–9676 (`B:gp`), R:37696–37735 (`wI:band`, `wI:digitthm`: codim ρμ, μ = tℓ;
  containment for w > t log 2, equality only for w > t log p) and S:44442–44484 (`edge:main`: small pairing difference for
  some nonzero e, not a prescribed group difference). Fix 7: in `B:gp` the scale is λ = 1/t with t ∈ ℤ≥1, not "each
  scale λ > 0".
* §5 projection check: correct. Fix 8: state that the lift W is fibrewise (R:9998–10003), so W(f+c) = W(f) + c·1 and
  e_J(1) = 0 on bands with inf J > 0. W is not asserted multiplicative.
* §6: the simulation-of-shape (u = 1, v ≡ (n+1)/(t−1) mod ℓ^s, n′ = (t−1)v−1 ≡ n) is correct and trivial; Assessment.
  Fix 9: none beyond keeping the label Assessment.

## Pin 16af69462 — §2 rate, §§7–9

* Fixes 1, 3, 5, 6, 7, 8 applied (rate η with the 3252/8392 sample; Rankin weights and Brun's pure sieve in the Label;
  compositum ramification; Lean `Often` remark; λ = 1/t; fibrewise lift). Author script `scripts/z117_mach386_checks.py` replays
  cleanly (950 MB limit, < 15 s).
* §2 Scale paragraph (J = p, h = 4): verified. v ≥ 2 gives u ≤ (p+2)/7 and d ≤ (4p+1)/6 < (3p−2)/4 ≤ p−j for p > 8; v = 1 iff
  some b | p+1 with b ≡ 3 (mod 4) has p+(p+1)/b prime.
* **§7 BSD audit — ACCEPT.** Spot-checked B:1428–1505 (velocity laws; the supersingular P with log P > 20L is chosen via Elkies),
  B:61391–61424 (`st:15.1`, three hypotheses, Gram ⪰ 200a·diag(R_i)), B:61700–61727 (`st:15.8`, index q^{(q+1)r_q²}, Siegel box),
  Lean `RankCircuits/Arithmetic.lean:49–72` (`RankBound`: pointRank ≤ analytic order) and `Analytic/HW.lean:33–50`
  (`arithmetic_of_window` with hypotheses `PNT.Effective`, `EC.Existence`, `Tests`). Φ_q vanishes at every 𝔽_q-pair, so the
  integral forms carry no residue choice: correct.
* **(5), PROVED rel. Dirichlet — ACCEPT.** X = Σ w_D χ_D over distinct nontrivial quadratic characters has mean 0 and second moment
  Σ w_D²; (X−m)(1−X) ≥ 0 gives m ≤ −Σ w_D². The adaptive examples were replayed independently
  (`D/RMACH386-scratch/pin3_check.py`): at 577, D = 247925, 329, 1477 (squarefree parts 9917, 329, 1477), all QR mod 577,
  gcd(s,N) = 1, product 347095²; at 4545, D = 418605, 167265, 89397 (squarefree parts 418605, 2065, 9933), product 79116345².
* **§8 translation pairs, PROVED for relabelling-invariant observables — ACCEPT.** f′(flip_I E) = c·f(E) with c² = 1. The
  full cyclic-exponent graph codes are isomorphic by coordinatewise negation. Bit boxes differ by input flips and an output
  translation that adds 2 in a C₄ coordinate without carry, so each digit reading is relabelled. Replayed: t = 116,
  102001 / 525632881 (both ≡ 361 mod 840, c = 57, −1 hits none / {3·541, 37568339}); t = 16, 31588201 / 126567841 (both
  ≡ 1 mod 840, letters (13,3,3,13) → (13,11,11,13), c = 9, −1 hits none / four bit patterns).
* Required fixes. A: the §0 Result sentence should summarise §§4, 7, 8 as well, since export reads §0. B: compare §8 with
  z112 `GAIN2.md` §1 and FRONTIER l.2744–2745 (divisor-lattice translation symmetry). The general fact that class-blind statistics
  cannot see −1 is not new; the concrete order-2 pairs and their use against the T/A observables are. C: in §7, say that
  (5) is an elementary character fact about a trace analogue, not a property of B's bundles.

## Pin ceb1ec384 — joint-menu toggles

* Fixes A–C applied (§0 "Additional outcomes"; §8 comparison with FRONTIER B2, z112 `GAIN2.md` §1 and the z69 divisor-lattice
  translations; the fixed-law sentence in §7).
* F1 sentence: ℓ | 1+tm² gives (−t/ℓ) = 1, and for 4 | t this is a character mod t with value −1 at −1, so the letters generate a
  subgroup missing −1. Correct.
* **Joint-menu construction, CONDITIONAL on Dickson (K = 2^m(H+1) linear forms) and Dirichlet — ACCEPT.** Checked: R_it ≡ 1
  mod L_t; at marked t ≡ 16 (mod 32) the prime t+1 is neutral, g (3 mod 16, 1 on the odd part) has order 4 with −1 ∉ ⟨g⟩, the
  fourth letter is forced to be −g, list (g,g,−g,−g) misses −1 and list (g⁻¹,g⁻¹,−g,−g) hits it, c = g²; at unmarked t no divisor
  of t+1 is ≡ −1 mod L_t (also for U₇). Admissibility at r | M, r | A_it (numerators nonzero and smaller than r) and at large r
  is correct; primes shared between levels divide u−t and lie in the fixed t+1 contents. Optional: name x in P = P₀+MAx as
  the Dickson variable.

## Pin 242d3077b — forced zeros of the BSD congruence forms

* **PROVED (elementary; multiplicity part rel. PNT in fixed APs, or rel. Lean-checked Dirichlet GRH, unrefereed, for varying
  orbits) — ACCEPT.** Re-derived: Φ_q(α+Z,1) has constant term ≡ 0 at each degree-one place over q and a unit Z-coefficient, so the
  Z^j-coefficient of F(α+Z,1) has w-valuation ≥ (r_q−j)₊. The norm bound gives exactly (6). At j = 0 the square product of the
  three discriminants makes one split sum ≥ A/3−O(1), contradicting (6) for b > 6. The multiplicity range
  log N/log Y < γ/b − 4/b² − ε and the GRH partial-summation step are correct. Scope (section-zero condition only) is honest.
* Correction to my R7 note: the author's slope tMA/((t+1)A_it) in the Dickson step is right.

## Pin 2d9baf906 — Tate classes plus Witt jets

* Source checks: C:158–196 (main theorem: smooth proper over finitely generated fields of characteristic p, ℓ ≠ p; integral
  coefficients only over finite fields) against the Lean `TateDivisorsSurface.lean` scope (projective, dimension ≤ 2, finite
  field); C:1723ff (`thm:supply` assumes the cycle map is **not** surjective); C:724–800 (rank fractions, simultaneous
  approximation with η_t ≤ t^{−10}). The note's TeX/Lean split is right.
* (7) and the fibre statements: correct (u+B ≤ 2uBC; the integer lies strictly between 0 and 2p and is ≡ 0 mod p).
* **(8) Witt index moment, PROVED (elementary) — ACCEPT.** Re-derived: triangular isobaric translation; D_{ij}^p = D_{i,j+1} from
  (T_t−1)^p = T_t^p−1 and p·V^j[t] = V^{j+1}[t^p]; a nonzero base-tangent derivative exists for irreducible f; the common shift
  Y ↦ Y+P preserves the leading coefficient and the resultant; the Sylvester column bound Σ_i(a′−iW)₊ ≥ a′²/(4W) for
  a′ ≤ 2nW; the norm bookkeeping 1+12+2√72 ≤ 36. The base case is the multiplicity Schwartz–Zippel lemma of
  Dvir–Kopparty–Saraf–Sudan.
* **(10) rank test, PROVED — ACCEPT.** Re-derived: column combinations give det index ≥ δkρD. The Witt vectors whose slot i has
  Δ-order ≥ p^i form an ideal (isobaric addition, bihomogeneous multiplication), which carries the index through B = (p+u)/Q.
  Also checked: N = Q−[q] has N^s = 0, the inverse formula, the weight bound (2s+1)kD, and (8) with b = 2, R = 4^{s−1}.
* Fixes. G1: name the DKSS lemma for the base case, and add a no-priority sentence for (8). G2: say that the ideal property
  above, not merely "each term contains an increment", gives slot-i order ≥ p^i. Triage: the hybrid test is METHOD-CX; (8)
  is a clean lemma.

## Pin 78d9fb0af — degree-uniform projection

* **PROVED (elementary) — ACCEPT.** Re-derived the pointwise domination (m_f(z)/(36d))^R ≤ U(a) by a rational convex combination
  of 1/p, ord_a G/deg G and 0: base case G = f; products by degree-weighted averages and convexity; the Y-dependent step via
  min(1,x) ≤ √x, d_H ≤ 2d²/W and 1/d ≤ 1/p; coefficients 1+12+2√72 ≤ 36; Jensen at power R. (8) follows by summing over
  𝔽_p^b. Projection: renormalising away the 1/p term keeps the bound ≥ β since β > 1/p; G = ∏G_i^{Mλ_i/deg G_i}; the Frobenius
  splitting G^n = Σ X^i H_i^q with G^n ∈ ((X_j−a_j)^q) on the locus forces every H_i to vanish there; deg H_i < b/β + M/q.

## Pin a64f65c2a — sharp two-digit cost

* G1 and G2 applied.
* **Lower bound D/m ≫_δ √p, PROVED rel. (8) — ACCEPT.** Restricting to the fixed-C line cannot lower the index. The cleared
  determinant has u-weight ≤ 5kD and is nonzero at the winning lift; almost all p bases on the line are rejected; (8) with
  b = 1, R = 2 gives D/m ≥ (δ/180 − o(1))√p.
* **Interpolation with weight ≤ 2(⌈36√p⌉+1)m, PROVED rel. ruled-surface intersection theory and Nakai–Moishezon — ACCEPT.**
  Checked on 𝔽_p = ℙ(𝒪⊕𝒪(p)): H = S+pF, H² = p, H·S = 0, H·F = 1, and H⁰(aH) is the polynomials of weight ≤ ap. A chain of
  p infinitely-near blowups along v = 0 turns the Witt index into the order on the last exceptional. D₀ = aH − ΣE_ij is nef
  (affine curves by Cauchy and (8); S, F and the strict exceptionals directly) with D₀² > 0. ND₀+A is ample. The effective
  NH−A misses the desired lift. Weight and order bookkeeping, product selectors and descent to 𝔽_p were also checked.

## Final pin 27f9c6470 — verdict table and last corners

* Replays at `27f9c6470`: `scripts/z117_mach386_checks.py` (950 MB limit) is green. The §3 inline replay prints [(5,5,34)] and
  passes the 131/241 h = 8 asserts. `git diff --check 69ca37b9c..27f9c6470` is clean. Only `notes/z117/MACH386.md` and
  `scripts/z117_mach386_checks.py` changed (no master files).
* §3 F1, dyadic wording: correct. With (−t/d) = (−1/d)(2/d)^{v₂(t)}∏(r/d), d ≡ 3 (mod 4) gives −1, and (r/d) = 1 for odd r | t. The
  factor (2/d) = 1 is needed only for odd v₂(t), and then 8 | d+1.
* **§10 Z torsion-coset test, PROVED — ACCEPT.** xy = N > 1 has defect 1 and every non-torsion point has defect ≥ 1, so the curve is
  the only optimum. The rounding obstruction (product formula over the menu) is correct under Z's displayed hypothesis; Z is an
  unverified manuscript claim there.
* **§10 SharpHigherABC placement, PROVED — ACCEPT.** The tuple (tuv, −u, −v, −p) sums to zero. u and v are units over p. The
  Lean comparator's radical (`SharpHigherABC.lean:16–63`: primes with unequal coordinate valuations, normalised by [E:ℚ]) is
  ≥ log p, while the height is ≤ log(2p+3/t); hence slack, and no exclusion.
* §10 BSD reverse direction: verified statically. `OAI/NumberTheory/BSD.lean:16–33` has independentPoints := RADCOM.independent
  and main := of_bounds EllipticRank.upper rankLowerBound.
* The §0 table agrees with R1–R11. Triage METHOD-CX and STATUS delta none: agreed.

Author `D/MACH386.done` (20:33 UTC) names final SHA `27f9c6470b8fee1ee21db3b7269f757334870442`, which is the pin reviewed
above; the author worktree is clean apart from the untracked `.pi/`. Full coverage of that SHA: §§0–11 reviewed (R1–R12).

## Overall assessment (reviewer)

The lane delivered what its remit asked: a surgical, line-referenced audit of the internal engines of families 386 (S, R, B,
C) and 383 (V, T, A, plus Z and SharpHigherABC). The TeX/Lean provenance discipline is correct throughout. Intermediate TeX
lemmas are cited as unverified manuscript claims. Lean intermediate declarations are cited as static call paths, not as
separately compared results. Only top-level comparator statements are "rel. Lean-checked, unrefereed".
The mathematical outputs are all METHOD-CX-scale:
* §1–2: the tied toric decoder and the window theorem. The rate is tiny (η(0) = 0.086), and more than a third of primes up
  to 2·10^7 are "exceptional".
* §4: free algebraic orbits whose contraction is blind.
* §7: the fixed-law trace lemma (5) and the forced common zeros (6).
* §8: order-2 relabelling pairs, plus a Dickson-conditional joint menu.
* §9: the degree-uniform Witt index moment (8), the projection version, the rank test (10), and the sharp √p two-digit cost.
* §10: the Z and SharpHigherABC checks.

(8) and its projection version are the most reusable new lemma. No ES claim, no B2 transfer, no conditional ES. Nothing
warrants a STATUS change. A one-line FRONTIER §6 entry for the 386/383 internal audit (pointing to §0's table) is the most
that is justified.

## Duplication check
No duplication of z108 `FAMILY.md` (family 385), z112 `GAIN2.md`/`DRIFT.md` (Dec 14 manuscripts B/H/A, EMW), z113 `LIT.md`
(headline 386 statements and their B2 transfer: §4 there) or z116 `VOJTAINV.md` (Vojta as a black box) found at `82ec9b0af`.

## Verdict
At `82ec9b0af`, `7cd859598`, `16af69462`, `ceb1ec384`: ACCEPT-WITH-SCOPE; `242d3077b`, `2d9baf906`, `78d9fb0af`, `a64f65c2a`, `27f9c6470` (final): ACCEPT. No ES claim, no B2 transfer. All named modules (S, R, B, C; V, T, A, Z, SharpHigherABC) audited; no required fixes outstanding.

## Appendix: replay source (`D/RMACH386-scratch/window.c`)
Usage `./window X C alpha h` (`gcc -O2 -o window window.c -lm`; memory ≈ 16X bytes).

```c
// For primes p in (X,2X], h in {4,8}, J = floor(p/(C*log(p)^alpha)):
// does there exist j<=J and a factorization (hju-1)(hjv-1)=1+hjp with d=hju-1 having all prime factors > J/2 ?
// (MACH386 §2 "candidate"; equivalently a (2)-(3) reduced-denominator hit.)  Enumerate v<=2p/J+2, b|p+v, b≡-1 (mod hv).
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
static uint32_t *spf; static uint64_t N;
static int isprime64(uint64_t n){ if(n<2) return 0; if(n<=N) return spf[n]==n; for(uint64_t q=2;q*q<=n;q++) if(n%q==0) return 0; return 1;}
static uint64_t spf64(uint64_t n){ if(n<=N) return spf[n]; for(uint64_t q=2;q*q<=n;q++) if(n%q==0) return q; return n;}
int main(int argc,char**argv){
  uint64_t X=strtoull(argv[1],0,10); double C=atof(argv[2]), alpha=atof(argv[3]); int h=atoi(argv[4]);
  N=4*X+100; spf=calloc(N+1,4);
  for(uint64_t i=2;i<=N;i++) if(!spf[i]){ for(uint64_t k=i;k<=N;k+=i) if(!spf[k]) spf[k]=i; }
  uint64_t np=0, hit=0;
  for(uint64_t p=X+1;p<=2*X;p++){ if(spf[p]!=p) continue; np++;
    double L=log((double)p); uint64_t J=(uint64_t)floor(p/(C*pow(L,alpha))); if(J<1) J=1;
    uint64_t vmax=2*p/J+2; int found=0;
    for(uint64_t v=1; v<=vmax && !found; v++){
      uint64_t m=p+v; // enumerate divisors b of m
      uint64_t pr[64]; int ex[64]; int k=0; uint64_t t=m;
      while(t>1){ uint64_t q=spf64(t); int e=0; while(t%q==0){t/=q;e++;} pr[k]=q; ex[k]=e; k++; }
      int idx[64]={0};
      while(1){ uint64_t b=1; for(int i=0;i<k;i++) for(int e=0;e<idx[i];e++) b*=pr[i];
        if((b+1)%(h*v)==0){ uint64_t j=(b+1)/(h*v); if(j>=1 && j<=J){ uint64_t u=m/b; uint64_t d=h*j*u-1;
            if(d>1 && 2*spf64(d)>J){ found=1; break; } } }
        int i=0; while(i<k){ idx[i]++; if(idx[i]<=ex[i]) break; idx[i]=0; i++; } if(i==k) break; }
    }
    if(found) hit++;
  }
  printf("X=%llu C=%g alpha=%g h=%d primes=%llu with_window_denominator=%llu frac=%.4f\n",(unsigned long long)X,C,alpha,h,(unsigned long long)np,(unsigned long long)hit,(double)hit/np);
  return 0;
}
```
