# Hostile cross-lab review: INTERSECT §§6–10 at `d08044a7f` (Opus, independent)

Reviewer: Claude Opus (side agent z131-rintersecti). Author lab: Astra/GPT. Object: `git show d08044a7f:notes/z131/INTERSECT.md`, the
new §§6–10 relative to the corrected `92b2e8b0c` (diff `92b2e8b0c..d08044a7f`, note only; no scripts or data in that diff).
Primary source: Hughes arXiv:2612.15815v1 text at `.pi/side-agents/campaign-z131/h.txt` (pp. 23–39: §4 kernel and goodness tests,
(6.1), (7.1)–(7.3), Lemma 27, Lemma 31, (8.1)–(8.12), Lemma 35). Context: SIDESTEP `c8f7eced4` §§1, 5–7 and REACH `454061169` §1
(the definition of `M_g`). WIDE `a772426e7` was only grepped.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical gap in the star lemma (9) or its proof in §§7–10. The required fixes concern
form and interface: §0 is stale, and the application to SIDESTEP cites the wrong commit and is imprecise. **Triage of §§6–10:** a
lemma that, if it survives a second review, discharges SIDESTEP's (FR). That would make SIDESTEP §7's (H), and hence REACH's three
strict decreases, depend only on REACH's and SIDESTEP's other inputs, with no hypothesis left on (FR). The orchestrator must see
this. **It is not an ES claim** and is not a CLAIMED proof, so I did not send an alert.

## 1. What §§6–10 actually prove (restated)

(9): for M in `[exp(L/exp(3w^.98)), exp(L/exp(.5w^.98))]`, and for any 1-bounded F that depends arbitrarily on (m,m′,a,b) and on the
mark records C, C′ of t=mk, t′=m′k′ and W (shared hits t ≡ −ν, i.e. r | h, since r∤ab), let F₀ be the mean of F under the law with
C, C′, W independent. Then the raw Cauchy-square sum with arbitrary Z-rough 1-bounded β, β′ satisfies
`Σ ββ′(F−F₀) ≪ xY L^−1000`. The error is **absolute**. There is no twist at p and no comparison (major-arc) term.

The proof architecture is new. It does **not** use Hughes's spectral machinery: no Lemma 25 register isometry, no sector or dirty
bounds, no Theorem 24. It uses the following:
- §7: n-th moment star bounds on the *arithmetic* graph. These are computed in the line model and transferred with Lemma 35 at
  scale M. Absolute degree is at most L, and the degree through any single affine filter mod r is at most `L^−10⁸`.
- §8: the vertical shear `P₂ ↦ P₂ + l_r P₁` with independent residues `l_r`. It turns the mask into a function of independent
  variables, and the mask is centered by subtracting its shear mean.
- §9: a one-coordinate (Efron–Stein-type) bound `‖ΠAΠ‖ ≪ L^−10000` on degree ≤ B. A path argument handles high degree.
- §10: averaging over integral shears 1≤l≤x^.2 links the l=0 arithmetic trace to the independent-shear trace, followed by Hughes
  (8.10)–(8.12).

## 2. Line-by-line checks (all passed unless noted)

**§6 statement.**
- W is exactly {r∈𝓛: r|h}. When r ∈ 𝓛, r∤ab, so t ≡ −ν ⟺ r | ah ⟺ t′ ≡ −ν. ✓
- F₀ is a product law. ✓

**§7 (star bounds).**
- Positions. Source Q=(u,v), root g=(u c; v d), neighbor P=gE(h,j)ᵀ. Then `P₁=uh−νcj`, `Db=∏G′−j`, and τ(z)=h−ν(c/u)j ∈ [1/16,16].
  This matches Hughes Lemma 31(ii) and the definitions on pp. 31–32. ✓
- Shear invariance. S=[[1,0],[l,1]] maps root g ↦ Sg with the same c (c ≡ −v⁻¹ mod u), so the z-coordinates are unchanged. The
  determinants, lists ((gEz)₁ is unchanged), the goodness tests (which depend only on r=c/u), primitivity and the enlarged degree
  tests (any second coordinate) are all invariant. The set of filters is mapped to itself, because filters live on z. ✓
- Filter reduction. On the box |h|,|j| ≪ Ld₀Y, the three-point determinant argument puts all points of a congruence mod a large
  prime on one rational line. That line's reduction modulo one prime r′ just above C(Ld₀Y)² dominates. Since Y ≥ exp(Σw_i) > exp(w_K),
  r′ > Y² exceeds every band prime ≤ exp(2w_K). The count is `(Ld₀Y)^{O(1)} = exp(o(R))`. ✓
- Fresh step with a filter: `2^K(1/r + Y^−.1)`. This follows from (6.1) at the good source, exactly as in Hughes's
  comparison-term argument in the proof of Lemma 27 (p. 28), and as in INTERSECT (5). ✓
- **Dirty repeated choices** (arriving primes already specified by earlier neighbors, including an exact repeat of a neighbor).
  Hughes's test (4.3) quantifies over **all** products Z of band primes (p. 24), not over E′. So Lemma 27's raw I≠∅ bound applies
  with E′ = the at most nK specified primes. For I = {1..K} we get T_f = 1, and (4.3) must then hold for the empty tuple. The cost
  per step is `exp(O(K))(nK(J+1)^−K + (nK)^K f^−1/4)`, where `log((J+1)^K) ∼ w^1.1 ≫ log n = w^.9`. This is smaller than every
  fixed power of L. ✓ The b-primes never lie in G′, by the joined-list definition. ✓
- Markov. The bound is `exp(o(R))·L^{−4·10⁸n}` with n = exp(w^.9) ≫ R. The Lemma 35 error is `ABS² min(A,B)^−1/100` with
  min(A,B) ≥ M, which is why the floor on M is needed. The condition `L^{10⁸n} ≪ M^{1/1000}` holds asymptotically. ✓
- Deleted sources: f^−1/3 for bad sources, and `2^K Y·L^{−10⁵R}` for sources that fail a degree test. Both are negligible. ✓
- The ratio-class version uses `b/a = 1 − j/∏G′`. ✓

**§8 (upper zeros and shear law).**
- Slopes. Under shear t ↦ t + l·P₁Q₁/(Db) and t′ ↦ t′ + l·P₁Q₁/(Da), so (t+ν)/a = (t′+ν)/b = h + l·Dmm′. The shear maps raw pairs to
  raw pairs (h_new = h + lDmm′). ✓
- If r | P₁ then t ≡ 0, and t′ is fixed (its slope is 0), so deleting on a t′-hit is a ratio-class filter. The number of such r
  is O(L). ✓
- **Fixed-coordinate degree.** I checked nontriviality by hand.
  - For t the congruence is `(uh−νcj)(v+lu) ≡ C(∏G′−j)`. The coefficient of h is u(v+lu). If it is ≡0 with r∤u, then t ≡ 0
    identically, which is a constant-false filter.
  - For t′ the congruence is `u[(v+lu)h − ν(d+lc)j] ≡ C′∏G′`. Both coefficients cannot vanish, because det(Sg) = 1.
  - W is the case C = −ν ≠ 0.
  - Total: at most 7 filters, so the bound is 7L^−10⁸, independent of the omission. ✓
- **Shear law versus F₀** (replayed numerically, §4): non-exceptional TV = O(1/r²), exceptional classes O(1/r), P(nonblank) ≤ 7/r.
  The row sums are `≪ L·Σ1/r² + w·L^−10⁸ + L·L^{1−10⁹}`. The bound is absolute, and **no division by a rare measure** occurs. ✓

**§9 (centered operator).**
- E_y H(y) = 0 holds exactly, edge by edge, because the subtracted mean is the shear mean.
- The hybrid differences are antisymmetric under l_r ↔ y_r, and |D_r| ≤ 2Z_r because the observation at r depends only on that
  coordinate.
- Product rule, then Cauchy with (11) in each direction, using the reverse degree bounds for w.
- The sector identity Σ_r‖v−E_r v‖² = Σ_S|S|‖v_S‖² ≤ B‖v‖².
- In the first line of (11), the y_r part is fine either way: by the pointwise bound, or by `7L/r ≤ 7L^{1−10⁹}`.
- Result: ‖ΠAΠ‖ ≪ (LwB)^{1/2}L^−5·10⁷. ✓
- High degree. Subset inversion with |f| ≤ 1 after dividing by 2^j. The binomial inequality `binom(n,j) ≤ binom(n,T)binom(T,j)` holds
  for j ≤ T ≤ n. The majorant's L² norm is `≤ L^−5·10⁶R`.
- Telescoped insertion of Π: Πv_R = (ΠAΠ)^R v + Σ_k (ΠAΠ)^{R−k−1}ΠA(1−Π)v_k, where v_k is the *unprojected* word. This is exactly
  what the path bound controls. ✓

**§10 (back to l=0).**
- I verified the exact identity `H(S_l e, 0) = H(e, (l mod r)_r)`, including the subtracted mean, which is translation-invariant.
- The lost paths touch positions within `16x^.2 d₀YM` of the k-boundary. The relative count is x^{−.8+o(1)} (the note uses
  x^−.6, which is conservative).
- CRT. The number of subsets and classes is `exp(O(B·L/exp(w^.98))) = x^{o(1)}`, with error x^{−.2+o(1)}.
- The trace is the trace of (A(0)A(0)*)^R, which is positive semidefinite, so Hughes's (8.11) Hölder argument applies. It allows
  different endpoint vectors (it uses only ‖h_j‖ and f_j's trace). The result is (L^{−8000R})^{1/2R} = L^−4000, and
  `log(d₀Y) = o(R)` makes `#_j^{1/2R} ≪ 1`. ✓

**Exponent budget** (replayed):
- (8): `B log(9/1000) + 192000Rw ≈ −4.71·10⁸ Rw ≤ −10⁷Rw`. ✓
- The §9 path probability `7j/r` gives exp(112000Rw), which is less than in (8). ✓
- CRT: `B log max𝓛 = 10⁸w·L·exp(w^.86−w^.98) = o(L)`, and also `o(log x/w²)` for §5. ✓
- Star transfer: `n log(d₀Y) = exp(w^.9+w^.8+w^.75) = o(log M)` with `log M ≥ exp(w−3w^.98)`. This holds **only asymptotically**:
  w^.02 > 3 needs w ≳ 10²⁴. This is consistent with "No effective onset". ✓
- `log(d₀Y)/R → 0` needs w^.86 > w^.8 + w^.75, also only asymptotically. ✓

**Dependence on m.** m and m′ are determined by the edge (m = P₁/(Db), m′ = Q₁/(Da)) and are shear-invariant. The upper-zero
primes r | mm′ cost `Σ_{r|mm′}1/r ≤ L^{1−10⁹}`. Single-prime correlation heuristics also give only a `Σ1/r²` bias. I tried to break
(9) with m-dependent F and residue-encoded β, e.g. `β = (−1)^{#{r: k≡c_r}}` and `F` reading `R(m) = {r: m ≡ C_r/c_r}`. Every attempt
pays 1/r for the class of m and gives only `Σ1/r²`, so I found no counterexample.

## 3. Interface check: (9) ⇒ SIDESTEP (FR) (`c8f7eced4` §6)

The note does not record this check; I did it.
- **Coefficients.** `F = α_m(C)ξ_a(C,W)·conj(α_{m′}(C′)ξ_b(C′,W))` is admissible. ✓
- **Mean.** SIDESTEP's synthetic law (shared W; C uniform off −ν, no C-hit on W) differs from INTERSECT's F₀ by
  `O(Σ_{r∈𝓛}1/r²) ≤ L^−10⁹` in total variation. Against the absolute raw mass xY L³ this is negligible. ✓
- **Marks.** The marks c≡0 and c²+4pg≡0 give t-classes that avoid 0 and −ν. They avoid 0 thanks to the 1+64pgs² exclusion, and −ν
  thanks to the 1+64pgu² exclusion. ✓
- **Prime set.** `𝓜 ⊂ M_g ⊂ [L^{10⁹}, exp(L^{1−w^−.02})] = [L^{10⁹}, exp(L/exp(w^.98))]`, and the bands are excluded. ✓
- **Weights β.** These are rough at Z = X^{1/w²} > exp((log x)^.95). ✓
- **Ranges.** m-dyads lie in `[exp(L/exp(2w^.98)), L·exp(O(wL/exp(w^.98)))]`, which is inside the range of (9). ν = u−s ≤ L. x ≍ Xsu
  lies in [p^.049, p^.051]. ✓
- **Error.** The error needed is absolute xY L^−1000, which is what (9) gives. ✓

The γ(h′) used in SIDESTEP §7 is removed by its Cauchy step. I did **not** re-verify SIDESTEP §5's unmasked bound (4), the §7
deduction or REACH.

## 4. Replay (scratch in a `mktemp -d` directory; uv, `ulimit -v 2000000`, under 2 s)
- **Local law.** For 300 random (r ∈ [101,149], ν ≤ 20, 3+3 marks with C(C+ν)≠0, and a, b), I computed exact rational TV between
  the shear law (h uniform; t = ah−ν, t′ = bh−ν, W = [h=0]) and the independent law.
  - Non-exceptional: max TV·r² = 29.8.
  - Exceptional: max TV·r = 3.97.
  - P(nonblank)·r ≤ 7.0 exactly.
  These are consistent with §8 and §3.
- **Exponents.** I evaluated the §1 checks above at w = 50, 100 and 200, and confirmed their asymptotic direction by hand.

## 5. Required fixes
1. **§0 (stale).** Result, Scope, Label and Triage describe only (1). Add (9) and its scope: absolute error, the M window, no twist,
   no major arcs, raw only. Add its relative inputs, which are fewer than in §§1–5: Lemma 27 (raw), 31, 35, (6.1), the §4 tests,
   (8.4)–(8.12) and p.30, with no Theorem 24 and no Lemma 25/26. State the consequence: "with SIDESTEP `c8f7eced4` §§5–7, discharges
   (FR); third strict move then rests on REACH/SIDESTEP inputs — not ES". Update "Review: none". Propose a triage, e.g. an input to
   a RECORD-candidate partial descent, owing a second review.
2. **§6, application sentence.** Replace "§1 of SIDESTEP `4a6e06976`" with SIDESTEP `c8f7eced4` §6 (FR). State "(9) ⇒ (FR)" with
   the hypothesis checks listed in §3 above, in particular the synthetic-law TV `O(Σ1/r²)`. The current wording, "can use the actual
   medium-prime lists … as coefficient data", is too vague for the key link. Note that SIDESTEP itself says "We do not infer (FR)
   from INTERSECT §1".
3. **§7.** Define "absolute degree", meaning row sums of |K_raw| in Hughes's normalization (∏(V_i(J+1))⁻¹, d₀/D). State explicitly
   that the exceptional set and the deletions include states that fail the **reverse** tests. Note that the onset is asymptotic only
   (w^.02 > 3).
4. **§10.** Display the identity `H(S_l e,0) = H(e,(l mod r)_r)` and the invariance of the subtracted mean, since this is the
   load-bearing step. Optionally give the boundary fraction as x^{−.8+o(1)}.
5. **§9 (cosmetic).** In the first line of (11), say how the `hit(y_r)` part of Z is handled.

## 6. Coverage and limits
- **Checked in full:** §§6–10 line by line, against Hughes's Lemma 27, Lemma 31, (4.3), (6.1), (8.2)–(8.12) and Lemma 35 as
  printed in h.txt.
- **Not re-checked:** INTERSECT §§1–5 (reviewed earlier); the internals of WIDE, CORREL and REGISTER; SIDESTEP §5 (4) and §7;
  REACH's (A)/(B) chain; the correctness of Hughes itself (unrefereed); the GRH and Lean input.
- **Not replayed:** any arithmetic-graph computation. A finite-size toy test of (9) is infeasible at meaningful parameters.
