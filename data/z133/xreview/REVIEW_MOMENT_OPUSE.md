# Hostile cross-lab review: z133 MOMENT §§7–8 at `cf375fa2d` (Opus)

Reviewer: Claude Opus (side agent z133-rmomente). Author: Astra lane. Target: `git show cf375fa2d:notes/z133/MOMENT.md`,
diff `b5074d9cb..cf375fa2d` (new §§7, 7.1–7.3, 8, 8.1 and the §0 Result/Label changes; **the diff contains no scripts or data**).
Compared against CROWD `9ff965f4b` (§§0, 4, 6, 7), CROWD `f3b1a1c2e`→`9ff965f4b` diff, REFRESH `d1473cfc5` (§1 cut rule, §4),
SMOOTH `cf375fa2d` (σ_i range, (3), forward supply), QUADRATIC `cf375fa2d` §2 (grid lemma).

## Verdict

**ACCEPT-WITH-FIXES.** Triage **NULL** (conditional analytic reduction) agreed; STATUS delta none agreed. No CLAIMED proof,
no major flaw found. The main deductions of §7.1, §8 ("Why (PT) suffices") and §8.1 check line by line relative to their
stated inputs; the required fixes are about wording of §0, scope (constructor-chosen c), priority/dominance against CROWD §6,
and label completeness.

## What was checked, and how

### §7 (HL) deletion — sound, but dominated by CROWD (RL₁)
* §7.1 count, redone by hand: for fixed `B₀,s,d`, primes l in an interval of length `≍X₋S/(dB₀)` in a class mod `4Ds·K₀`,
  `log U₀≫L exp(−2w^.98)`, `K₀≤Z₀=exp(L exp(−8w^.98))` so BT applies; `∑_s 1/φ(4Ds)≪w^{O(1)}/D`;
  `∑1/B₀≤2^{−J+J_H}∑Λ(B₀)` (split ⇒ `Λ(B₀)=2^{ω(B₀)}/B₀`); with `S=2^J e^{−σ}/E` the L's cancel and one gets
  `X₋/(DE)exp(−wI−B−σ+O(T_{i−1}+w^.98))∑_{bad}1/d`. ✓ Against (4) `M=X/(DE)exp(−wI−B−O(σ))` this needs `σ=o(A_i)`. ✓
  Example `O(D₀L^{−1−ε})` per dyad: number of d-dyads is `≪wL e^{−w^.98}` (consistent with REFRESH's `log P` range), giving
  `A_i≥εw`, and `σ_i≤w^.99=o(w)`. ✓
* (Z vs Z₀) CROWD's Z is literally `exp(L exp(−8w^.98))` = MOMENT's Z₀. ✓
* **Dominance.** Since `T_{i−1}=o(σ_i)` and `σ_i=o(A_i)`, (HL) `∑_{bad}1/d≤e^{−A_i}` is a **strictly stronger requirement**
  than CROWD (RL₁) `≤e^{−C T_{i−1}}` (same bad-d definition: some actual root on the list). §7 intro admits CROWD's
  exponent is sharper, but §0 Result still advertises §7 as a replacement for (RL₀) without saying it is superseded.
  Priority: MOMENT `1caa8dd6e` (18:10:11) and CROWD `f3b1a1c2e` (18:10:17) are **simultaneous independent** derivations,
  six seconds apart; CROWD `9ff965f4b` §0 cross-cites. Only §7.3 (one good root, by the low grid) is additional, and CROWD §7
  already imports it.
* §7.3 grid arc: expected arc count at a fixed d-root and l-orientation `≍e^σ(X_i/X₋)2^{−J_H}`; with `J_H≈9(1+δ)w^.98`,
  `log(X₋/X_i)≤w^.98`, the claim `≥exp(.9σ)` needs `σ≳72w^.98`, true eventually because SMOOTH gives `w^.982≤σ_i` and
  REFRESH `w^.98=o(σ_i)` (asymptotic only). Fixing the d-root is a translation of the CRT grid, which QUADRATIC's lemma allows
  ("position arbitrary"), and J−J_H∼w low shifts keep its moment argument. ✓ q-dependence of the root is harmless. ✓

### §8 "Why (PT) suffices" — sound
* From `Π≤e^{T_*}`: `C(c,m₀)≤D^{−1}exp(w[Δ_low(u)−I]+T_*)`. Cells per c: O(1) q times `∏_high binom(hw u_l, hw a)
  ≤exp(wH_*(u))` (entropy bound, log(hw) terms cancel; replayed numerically). One c per label ⇒ labels at c ≤ product.
  Supply (CROWD (9)) `𝓝e^{−O(T_{i−1})}`, `𝓝=X₋/(DE)e^{−wI−B−σ}`: `D` and `e^{wI}` cancel exactly, `B≤T_*`, `σ=o(T_*)`,
  giving `(X_i/E)exp(−wΔ_low−wH_*−O(T_*))`. ✓ This route needs no Hölder, no §3 exceptional-n₀ deletion and no sparse/crowded
  split — the pointwise cap does it. Nice.
* Reset: identity `𝒟(z)−H_a(z)=𝒟(a)+𝒟(z−a)−1` (verified to 1e−15 on 2·10⁴ random points), so `I_high−H_*≥−(high width)`,
  and the CRT upper count on u forces both brackets `O(T_*/w)`. ✓ Population ≥ `exp(−wI(u)−O(T_*))` follows since
  `I_low≥Δ_low`. ✓
* Baseline `≤𝓝e^{O(T_{i−1})}`: `∑_q 1/q` on `[p^.049,p^.051]` bounded, `∑_{H′}1/H′≤exp(O(w^.98))`. ✓ Saving asked is
  `L^{−o(1)}`. ✓
* Heuristic sanity check of (PT) (mine, not a proof): at a typical output `u_l≈a+1`, `w(Δ_low−I(t))≈wδ log2−o(wδ)≫log D`,
  and the "−1" in `H_a−1` is exactly the one-dyad restriction on the low product, so the typical normalized cell count is
  `≈1` with slack `e^{T_*}`. A label fails only if **all** its `≈e^{σ}` outputs are sparse or crowded. (PT) is therefore not
  obviously false and is plausibly the weakest of the three formulations; it is still open and not numerically testable
  (w=log log p).
* Π=∞ for labels with no admissible retained c is correctly counted as failure; the grid lemma makes such labels `O(L^{−20})`.

### §8.1 (HC) ⇒ (PT) — sound relative to inputs
* Duality: compact hull of finitely many test vectors vs closed cube `[−ε,ε]^T`, strict separation ⇒ ℓ¹-normalized λ with
  `λ·G(z)>ε` at every root; converse by averaging. ✓ Point mass at an unlisted root is feasible if `C₂≥` the implied constant
  of CROWD (7). ✓ (HC) ⇐ (RL₁), including its all-roots version. ✓
* Weighted (5): μ_d is a probability on roots, so main term `ρ_g(l)` replaces `ρ_g(d)ρ_g(l)`, still U-independent;
  Bonferroni pointwise upper bounds survive nonnegative weights; error per (d,test) now `C₂U₀Z₀^{−110}` with total mass 1. ✓
* Charging failing labels: categories (i) unretained `O(XL^{−20})`, (ii) low N via weighted (S−) `𝓝e^{−Ω(T_*)}`,
  (iii) `C>max(2n,R)`: `C≤2^n(C)_n/R^{n−1}` ((C)_n≥(C/2)^n for C≥2n, replayed) giving
  `X/(DE)exp(−wI−(n−1)T_*+o(nT_*)+O(w))` — algebra redone ✓, negligible since `nT_*≥w^{1.08}`;
  (iv) `C≤max(2n,R)` plus failure ⇒ `C≤max(2n,e^{T_*})` (case split on `Z_low`) ✓, high-N tail by tangent+CRT ✓.
  Each failing label has weight ≥1 by the §7.3 grid. ✓
* (HC) vs CROWD §7 (RL∩): **incomparable** — obstruction forces every root into 𝔈_d, not into ℱ∩_d ⊂ 𝔈_d; RL∩'s one-root
  version marks d only if every root is in ℱ∩_d. A combined "convex measure over (root, decomposition V)" test would dominate
  both; not stated.

## Required fixes (by location)

1. **§0 Result and §8 first paragraph.** "No extra-hit tests in its statement" / "does not demand an estimate at even one
   extra c-prime" is misleading: Π depends on the actual output profile u(c), i.e. on all medium hits including extras, and on
   cell counts. Say instead that no *average/equidistribution* estimate of extra hits is assumed. Also "minimum … score over
   their actual roots" → "over their actual outputs c" (the minimum in (6) is over c).
2. **§0 Result and §7 intro.** State that (HL) is strictly stronger than CROWD (RL₁) (because `T_{i−1}=o(σ_i)=o(A_i)`), so
   §§7.1–7.2 are an independent, simultaneous (18:10:11 vs 18:10:17) but dominated derivation of CROWD `f3b1a1c2e` §6; the
   only addition is §7.3. Do not present §7 as a headline weakening.
3. **§0 Scope.** §§7.3, 8, 8.1 require the constructor to choose c after the cuts ("we choose c"). Add that these routes do not
   give REFRESH (1)'s conclusion under an arbitrary/adversarial choice of c, insofar as REFRESH asserts that.
4. **§0 Label.** For §8.1 list QUADRATIC §2's grid lemma, the CROWD §§2–4 list construction and (7) at the pinned commit,
   the §6.1–6.2 machinery, and the (unaudited here) CROWD `f3b1a1c2e` §6 (9) sharpened supply. Note that the (PT) route alone
   uses only (9), the binomial cell bound and the CRT count.
5. **Minor.** §1 says `w^.98=O(σ)`, §7.3 uses `o(σ)` (sources give o) — make consistent. `C₁` clashes with REFRESH's cut
   constant `C₁`. Relative links to CROWD/REFRESH/RECIP are dead on this lane branch (files live on other lanes) — export must
   bring them together.

Optional: (a) note that with uniform weight the §8.1 argument shows (S−) over all records plus (C) with `Z_low` also imply
(PT), positioning (PT) as the weakest of the formulations; (b) note (HC)/(RL∩) incomparability or merge them.

## Coverage and what was NOT checked
* Read in full: MOMENT at `cf375fa2d`; CROWD `9ff965f4b` §§0,4,6,7; relevant REFRESH/SMOOTH/QUADRATIC lines above.
* Replayed (one Python process, `ulimit -v 1e6`, <1 s, scratch `mktemp -d`): `H_a−1=𝒟(z)−𝒟(a)−𝒟(z−a)`; `H_a(z)≤z log2`;
  log-binomial ≤ entropy bound; `(C)_n≥(C/2)^n` for C≥2n; typical-profile values `Δ≈I` at `u=a+1`.
* **Not checked:** MOMENT §§1–6 (pre-diff) except where §§7–8 call them; SMOOTH (17); REFRESH supply and cut-loss
  bookkeeping; CROWD (9) derivation (keeping −σ); RECIP list lemma and CROWD (6)/(7) proofs; CROWD §3 moment/(B₀); the
  GRH/Hughes/INTERSECT/SIDESTEP inputs. No numerical falsification of (PT)/(HC)/(HL) is possible at computable p.
