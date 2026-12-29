# Hostile cross-lab review — z132 QUADRATIC checkpoint at `040e3d049` (§§0–2)

Reviewer: Claude Opus (side agent z132-rquadraticb), for Astra-authored work. Object: `git show 040e3d049:notes/z132/QUADRATIC.md`
(90 lines; `git diff 471e59584..040e3d049` touches only this note, so there are no scripts or data to audit). Context read:
`git show cc2067698:notes/z132/SMOOTH.md` in full (§§1–8). Not read: z131 INTERSECT/SIDESTEP/MANY/MESH internals (only as SMOOTH
quotes them). §§3+ of QUADRATIC do not exist at this commit; per the brief they are audited separately.

## Verdict

* **§2 mathematics (easy ranges of (B), the single-tag base, the grid lemma, the BT transfer): ACCEPT.** I checked every
  step by hand and found no gap that matters. The fixes below are about wording and labels.
* **§0 headline and §1 "The following suffice": HOLD.** This checkpoint contains no proof that (A) and (B) replace (Q).
  The sufficiency argument is deferred to §§3+, but §0 already states it as the Result and labels it CONDITIONAL on
  (A),(B).
* **Overall: ACCEPT-WITH-FIXES** for §§0–2 as a checkpoint, provided F1 is applied. Triage: **NULL** agreed, STATUS delta:
  none agreed. No proof of ES is claimed or implied.

## 1. What was checked, line by line

### §1 setup and "(Q) ⇒ (A),(B)"
* **The ω(s)≤w^.7 restriction.** The number of deleted s is ≤ `2^{−w^.7}∑_{s≤S}τ(s) ≪ 2^{−w^.7} S log S`. This is
  `o(S/log S)`, since `log S ∼ λw`. The bound `∑I_s ≫ S/log S` survives deterministically, and the SMOOTH §4 variance and
  §6 sums are monotone in deletion. ✓
* **Compatibility.** `P_a q ≡ −1 mod D` for all a forces all `P_a` to agree mod D. ✓
* **(K,P)=1 for one tag.** At `l|P`, (1) reduces to `1+64pfs²≡0`. SMOOTH §2 omits this (f≤L, s≤S<L). The primes of k₀
  lie below 𝓜. Extra q-primes are medium, never band primes, and give unit classes, because a root q≡0 would again need
  `1+64pfs²≡0`. ✓
* **Moduli.** `log K ≤ 100w^{1.1}·L/exp(w^.98) + O(w^{1.1}) = o(L/exp(.9w^.98))`, so `K, EW ≤ Z`. The q-range lies in
  (Q)'s window by SMOOTH (5). ✓
* **(Q) ⇒ (A).** Sum (Q) over the `ρ(W)=WΛ(W)` classes mod EW. This gives
  `H(W) = (2XΛ(W)/E)∑_q ρ_g(q)/q + O(M(W)L^{−999})`. The main terms of `H(PU)` and `Λ(U)H(P)` cancel exactly, by
  multiplicativity with `(U,P)=1`. The error is `L^{−999}M(PU) ≤ exp(−w^.99)M(PU)`. No q-asymptotic is needed, as
  claimed. ✓
* **(Q) ⇒ (B).** The main term is ≪ M(R) by BT, since `K ≤ Z = p^{o(1)} ≪ Q^{1−ε}`. ✓

### §2 easy ranges of (B)
* **c first.** There are `#{c≤2X: E|c, R|F_g(c)} = 2XΛ(R)/E + O(ρ(R))`, and `ρ(R) ≤ XΛ(R)/E` because `ER = p^{o(1)}`.
  Each c has ≤ `log(pL)/log Q ≈ 20` prime divisors q. Hence `H ≪ XΛ/E = M·Lφ(K) ≤ M·exp(w+.5w^{1.05}) ≤ exp(w^{1.05})M`. ✓
* **q first.** BT gives ≪ `Q/(φ(K)L)` primes. Per q, the CRT count is `2Xρ_g(q)Λ(R)/(Eq) + O(ρ_g(q)ρ(R))`, using q∤ER.
  The error-to-main ratio is `ρ(R)/(XΛ(R)/(EQ)) = ERQ/X`, so `H ≪ M(1+ERQ/X)`. ✓
* **These ranges are exactly the trivial bounds.** The open part of (B) is "K and RQ/X both > exp(.5w^{1.05})".
  Observation (F3): `log k₀ ≤ n log S + log 4D ≈ λw^{1.1}`, so for n distinct s the condition `K > exp(.5w^{1.05})`
  typically holds through k₀ alone. The K-easy range is then nearly vacuous, and only the R-range does real work. This is
  not an error.

### §2 single-tag base and grid lemma
* **CRT structure.** For each l|P, the two roots differ by `2z_l E^{−1}(N/l)^{−1}/l` in `z/N mod 1`. The root set is
  therefore a translate of the 2^J subset sums of the stated shifts. **Replayed exactly:** 299/299 random toy instances
  (3 medium primes, q, U, E∈{3,5,7}, p≡1 mod 4 in 1000–5000), using rational arithmetic and brute-force roots. The
  inline script ran in a mktemp scratch directory, took <90 s and used 2 GB of ulimit.
* **Uniform shifts.** `x_l ∝ q^{−1}` mod l with `z_l ≠ 0` (l∤4pg), so a uniform unit digit gives a uniform punctured
  grid, independent across l by CRT. ✓
* **Scales.** We have `a ≍ 1/(ESU)` with `S = 2^J e^{−σ}/D_i` and `E = D_i`, so `2^J a ≍ e^σ/U` and `a<1`. ✓
* **Coupling and mesh.** The perturbation is ≤ `2J·L^{−10⁹}`, far below the mesh `L^{−3}`, which is ≪ `a e^{−c₀σ}`
  because `a ≥ L^{−λ−o(1)}`. Tested arcs satisfy `2^J a' ≥ e^{.7σ}`. There are O(L⁶) arcs. Because the statement is
  uniform in position and length, it covers the q-dependent translate (q-root, U-root, band orientation) and the
  q-dependent length. ✓
* **Moment.** We have m even and `m² = O(C²w^{.04}) = o(w)`.
  * A row outside the real span of the others is independent Haar: translate by a real null vector and use torus Haar
    invariance. ✓
  * k independent binary rows push Haar on T^J forward to Haar on T^k, so `E∏_{S} ≤ a^{rank S}`. This yields the bound
    `2^m a^k`. ✓
  * There are `≤(1+2^m)^m` column spaces, and each contains `≤2^k` binary columns. This gives `exp(O(m²))(2^Ja)^{−d}`.
    The case d=0 vanishes. ✓
  * **Case d ≥ 1000w/σ:** the term is ≤ e^{−700w}. ✓
  * **Case d < 1000w/σ:** each basis row has a nonzero coefficient in some dependent row (else it is outside the span of
    the others). Hence some dependent row has `t ≥ k/d > 2C/1000−1 > C/1000` coefficients. The coefficient vector depends
    only on the column space, so each column has probability ≤ `2·binom(t,⌊t/2⌋)/2^t ≤ 4/√t` (Erdős–Littlewood–Offord
    via Sperner). **Numerically checked:** the inequality holds for t=1…10⁴, and `log(4/√t) ≈ −245 < −200` at
    t=e^{500}/1000. The resulting gain is e^{−200J}. ✓
  * **Markov.** `m c₀σ ≤ 2w+2σ/C ≤ 3w`, so the failure probability is ≤ e^{−196w}. The union over L⁶ arcs gives ≤ L^{−190},
    well inside L^{−20}. ✓
* **BT transfer to actual primes.** The exceptional set depends only on q mod P_med; it is fixed once (P,U,E,g) are
  fixed. Here `(K,P_med)=1` and `KP_med = p^{o(1)} ≪ Q^{1−ε}`. BT per class gives `O(L^{−20}Q/(φ(K)L))` exceptional
  primes. At those q, all `ρ_g(q)ρ(PU)` residues are counted, each holding ≤1 integer since a<1. The cost is
  `L^{−20}a^{−1}M = L^{−19.3+o(1)}M`. Off the exceptions, the sum is `ρ_g(q)ρ(PU)a = 2XΛ(PU)ρ_g(q)/(Eq)`, which is exactly
  the main term of (2). ✓
* **Stronger than trivial?** Yes, but modestly. The trivial bounds are `H(P) ≪ M(P)(1+ES)` (q first) and
  `≪ M(P)·Lφ(K)` (c first). The lemma removes a factor of order `ES = L^{λ+o(1)}`: the loss that SMOOTH §8 "Scale
  barrier" attributes to per-root endpoint counting at a single label. Its only arithmetic inputs are equidistribution of
  q mod P_med among primes (a BT upper bound) and z_l≠0. Nothing is used about the root z_q, nor about p beyond l∤4pg. The
  note is honest that this is **not** (A): any medium prime in U gives `2^Ja ≍ e^σ/U < 1`, so the arc method has nothing
  to average over, and (A) faces the same incomplete-root-phase barrier as (Q).

## 2. Required fixes (by location)

* **F1 (required) — §0 Result, §0 Label, §0 Scope, §1 "The following suffice".** The reduction "(A)+(B) ⇒ SMOOTH (1)" is
  not proved in this checkpoint. Mark it as "sufficiency claimed; proof in §§3+ pending", label it Assessment until then,
  and make Scope say that the conditional theorem is not yet established from (A),(B). As it stands, §0 reads as a
  completed conditional reduction.
* **F2 (required, wording) — §0 "Result (§2)" and §2 "With GRH one has more … (2)".** Display (2) keeps the explicit sum
  `∑ρ_g(q)/q`, and the proof uses only BT. So (2), including the U>1 version, is **unconditional**, with its error measured
  against M(PU). GRH enters only to evaluate that sum as `(1+o(1))φ(K)^{−1}∫dt/(t log t)`, i.e. to make the error relative
  to a main term ≍ M. The note's own last sentence says this, but the label line and the "With GRH … (2)" sentence say
  otherwise. Relabel to "(2) PROVED (elementary + BT); relative asymptotic CONDITIONAL on GRH".
* **F3 (recommended) — §1 (B) / §2 easy ranges.** Note that `log k₀ ≍ w^{1.1}` for n distinct s generally exceeds
  `.5w^{1.05}`, so the K-easy range rarely applies. Say which range is expected to carry the §3 usage.
* **F4 (recommended) — §0/§1.** State how (A)+(B) relate to SMOOTH §8's existing weaker variants: the one-sided upper
  bound, the averaged Err-sum, and the k=⌈w^.03⌉ positive-moment test. Is (A)+(B) weaker than, stronger than, or
  incomparable to that test? Without this, the reader cannot tell whether QUADRATIC weakens the open input beyond what
  SMOOTH §8 already offered.
* **F5 (minor) — §2.** c₀ in (2) and in the grid lemma (`=e^{−500}`) clashes with SMOOTH (7)'s absolute c₀. Rename one
  of them. "Uniformly in §1" should say "uniformly in P, s, K, v, U, g".

## 3. Falsifiers and stress points to carry into the §§3+ audit

1. **Absence transfer with relative precision exp(−w^.99).** SMOOTH §5 transfers exact profiles by Bonferroni at order
   ≈10⁴w, with absolute model mass up to `exp(30w)` relative to the main factor. If §3 pushes (A) through a signed
   expansion of that kind, the error `exp(30w−w^.99)` swamps the main term. §3 must transfer absences either with
   positive terms only, or with an expansion whose absolute mass is `exp(o(w^.99))`. This is the most likely failure
   point. SMOOTH §8 itself warns: "an upper bound with arbitrary constant does not transfer absences by this proof."
2. **(B)'s loss.** `exp(w^{1.05})` is affordable only through an n-th root, `exp(w^{.95})` per tag with n=w^.1. Check that
   §3's Hölder/moment step really takes that root, and that `w^{.95} = o(σ_i)` and `o(w^{.98})` are the budgets it is
   compared against.
3. **(A) on U with up to 2w^.99 medium primes.** Check that the number of U-lists times `exp(−w^.99)` fits, and that
   comparing to the empirical H(P), rather than the model, is enough for the tilt argument in SMOOTH §7. In particular,
   §7 needs the **two-label** off-diagonal bound (19). (A) is one-tag only, so (19) must come from (B) or elsewhere.
4. **Same-q n-tag conditioning and the purpose of ω(s)≤w^.7.** These are not used anywhere in §§1–2, so their necessity
   cannot be checked yet.

## 4. Coverage and what was not checked

* **Checked:** every displayed inequality and deduction of §§0–2, by hand. The CRT/subset-sum identity was replayed exactly
  (299/299). The Sperner/Littlewood–Offord numerics were checked. Scale bookkeeping was checked against SMOOTH (3)–(5).
* **Not checked:**
  * §§3+, which do not exist at 040e3d049;
  * the soundness of SMOOTH §§1–7 itself (taken as given);
  * the z131 INTERSECT/SIDESTEP/MESH/MANY internals;
  * whether (A) or (B) is true in its hard range. Both are open, as the note says, and I have no counterexample.
* **No Monte Carlo test of the grid lemma.** The proof is a complete moment argument and a toy simulation would add
  nothing.
* **F1–F4 screens.** They are inherited boilerplate from SMOOTH. They are accurate for a note that proves no integral
  triple.
