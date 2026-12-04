Result: The single high-impact change since the z81 sweep (2026-11-19) is a verification event, not a new ES mechanism. GRH for all Dirichlet L-functions (Alpöge–Claude Lean proof, announced 2026-11-20; z76/z78 treated it as an unverified announcement) was certified on 2026-11-21 by the Lean FRO and Mathlib Initiative and kernel-checked independently by 2026-11-27. The campaign's "CONDITIONAL on Dirichlet GRH" items therefore become candidates for relabelling "PROVED rel. Dirichlet GRH (Lean-verified)". Nothing new gives a transferable mechanism for B2 or pointwise ES (Assessment). On the direct side there are a human exposition of the OpenAI O(log log b) Egyptian-fraction theorem (Bloom–van Doorn) and λ(N) ≤ (log N)^{o(1)} for the Erdős–Graham density problem (Li–Zhang).            Label: Assessment (literature screen). External theorems are quoted as stated, from opened abstracts, PDFs and web pages. No external proof was audited. No Lean build was run here: the GRH verification facts come from the Lean FRO blog and Sutherland's check page.
Scope: (a) The arXiv API over math.NT (468 entries), math.CO (771), math.LO (104) and math.AG (384), submitted 2026-11-20 00:00 … 2026-12-05 00:00 UTC. Coverage was checked: the oldest entry in each dump is dated 11-20 and all were under the result cap. Merged: 1562 unique (`data/z84/lit_scout/listing.tsv`). (b) arXiv-wide keyword sweeps (Erdős–Straus, Egyptian fraction(s), unit fractions) sorted by lastUpdatedDate. (c) A version check of the watch list via id_list. (d) A delta of the openai/math GitHub repository since 2026-10-29. (e) A web sweep on the RH/GRH verification. NT titles were screened one by one; CO, LO and AG were screened by keyword filter only. Negative findings mean "not found in these searches". ES remains open.
Review: cross-lab hostile review by GPT Astra (deep), `data/z84/xreview/REVIEW_LIT_SCOUT_R1_ASTRA.md` (fixes recorded there).
Triage: DATA, plus one label-upgrade proposal (the Dirichlet-GRH relabel, §2). An upgrade goes through the export after review (AGENTS.md §5).
STATUS delta (proposal; the orchestrator should check each row's GRH flavour against its source note before applying it): in STATUS §1, replace each "CONDITIONAL on Dirichlet GRH" (lines ≈52, 64, 112, and wherever else a note certifies that only Dirichlet-character zeros are used) with "PROVED rel. GRH for Dirichlet L-functions (Alpöge 2026, Lean proof kernel-verified per Lean FRO/Mathlib 2026-11-21 and Sutherland's checks; unrefereed; not rebuilt here)". Leave "Gallagher or GRH" (≈106, 115) and every Dedekind/Hecke/Kummer/Chebotarev use unchanged until the note is checked. Add one §4 line: "Dirichlet GRH is now a Lean-verified theorem (`notes/z84/LIT_SCOUT.md` §2); it does not touch B2 (`notes/z78/MASULLO_GRH_TRANSFER.md`, `notes/z76/ALPO_TRANSFER.md` §7)."

# z84 LIT_SCOUT — literature catch-up and indirect-inspiration scout, 2026-11-20 … 2026-12-04 (Round 1)

ES is OPEN. ✔ means the statement was re-read by the author in an opened source: an arXiv abstract from the API dump
(`data/z84/lit_scout/raw/*.xml (stored gzipped)`, parsed by `scripts/z84_lit_parse.py`) or a PDF/web text in
`data/z84/lit_scout/src/`. Every item is an unrefereed preprint unless stated otherwise. **All gradings are Assessment.**
Grades: **A** = worth a lane-hour now; **B** = a tool or idea, possibly useful in a scoped sub-step, no mechanism for B2;
**C** = blind to the problem or already priced in.

## 1. One-screen summary

1. **Dirichlet GRH is now Lean-verified (§2).** This changes labels, not mechanisms. It is the only item that should
   reach the master files this round.
2. **Direct ES or Egyptian-fraction items (§3).** No paper on 4/n = 1/x+1/y+1/z itself appeared in the window. There are
   no new versions of Trybushnyi 2611.14167 (v1), Dahan 2611.08717 (v1) or Jiang–Lau–Lü 2611.12467 (v2 of 11-11, already
   before the cutoff). Dahan 2608.24035 v2 is dated 11-05, also before the cutoff. Gao–Geroldinger–Wang–Zeng
   2611.24775 is now at **v5** (updated 12-03) with a broadened abstract. New items: Bloom–van Doorn 2611.33241, Li–Zhang
   2612.04037, Campbell 2612.01830 and Gaiser–Zavhorodko 2612.02949.
3. **Indirect items (§4).** No lane gets an A. B-tools by lane:
   * Lanes 1 and 7: an unconditional, effective least quadratic non-residue ≤ 2 log²p, and pointwise effective
     least-prime-in-class bounds, both rel. Lean GRH.
   * Lane 3: Kovalyov 2611.32205 (IOpen + exp is Π₁-conservative over IOpen).
   * Lane 5: Pascadi 2611.34917 (Kloosterman fractions, beyond Bettin–Chandee).
   * Lane 6: Harper–Matthiesen–Shparlinski 2612.05935 (additive energy of smooth numbers) and Cochrane–Cochrane–Spencer
     2611.28533 (Stepanov sumsets for subgroups).
   * Lanes 2 and 8: Han–Zhong 2612.03591 (Olson / zero-sum-free subset sums).
4. **Off-lane frontier claims (§5), logged for context only:**
   * openai/math added on 11-23/24 claims of VP ≠ VNP, ω = 9/4, an exponential sunflower bound, strongly polynomial LP,
     and a superpolynomial diameter for simple polytopes.
   * Bounded prime gaps ≤ 176 (Song–Yue).
   * A claimed proof of the inverse and strong Littlewood conjectures.
   * Counterexamples to Beurling's conjecture.
   * Baiying Liu's claimed ERH for totally real and CM fields (not Lean-verified).

## 2. HEADLINE (label-level): GRH for Dirichlet L-functions is a Lean-verified theorem

**What is claimed and verified** ✔ (`src/drew_grh.md`, `src/lean_blog_rh.md`, `src/alpoge_remark.txt`).
* Alpöge announced on 2026-11-20 (alpo.ge/remark.pdf, 4 pp., PDF dated 2026-11-20): "working with Claude", a proof of
  RH that extends to GRH, formalised in Lean. He *expects* ERH "with more time". ERH is not claimed as done.
* **Lean FRO + Mathlib Initiative joint statement (2026-11-21).** They "certify that both the statement and the proof of
  the Riemann Hypothesis are correct", under four criteria:
  * the statement is Mathlib's `RiemannHypothesis`;
  * the library compiles;
  * the statement was matched by `comparator` and `con-leche --compare`;
  * the export was accepted by several independent kernels, including con-leche and con-ron, which carry formal
    soundness proofs relative to set theory.
* **Sutherland's verification page** (MIT, last updated 2026-11-27, "All checks have finished"):
  * 175 187 files and 17.4 M lines;
  * the five headline theorems use only `propext`, `Classical.choice` and `Quot.sound`;
  * nanoda, con-leche, the Lean default kernel and the Lean paranoid kernel accept the full export;
  * a sandboxed rebuild reproduces the export byte for byte.
* **The five theorems, in Mathlib terms:**
  1. `RiemannHypothesis`;
  2. `riemannZeta_eq_zero_re`;
  3. `LFunction_ne_zero_of_half_lt_re`: for every N ≥ 1 and every Dirichlet character χ mod N, primitive or not,
     L(χ, s) ≠ 0 for Re s > 1/2, except χ = 1 at s = 1;
  4. `LFunction_eq_zero_re`: zeros in 0 < Re s < 1 have Re s = 1/2;
  5. the same as 4 for primitive χ.
* **The page's own scope line:** "'GRH' here means Dirichlet L-functions: all moduli and all characters. Dedekind
  zeta functions, Hecke L-functions and automorphic L-functions in general are not among the statements that were
  checked." A shorter Lean proof (Sernau) was published on 2026-11-25 and has a separate check page (not opened).
* **Human write-ups** (arXiv, unrefereed): Baiying Liu 2611.38136 (v2 11-27, "complete written proof … without
  reference to … the Lean formalization"); Holtz 2612.03144 ("the arithmetic bound … is not derived here");
  Askianakis 2612.00887 (a provenance study of 58 steps); Dehaye–Fröhlich 2612.04205; Planat 2612.05457.
* **Prior repo handling.** z76 (`notes/z76/ALPO_TRANSFER.md` §1) and z78 (`MASULLO_GRH_TRANSFER.md`) read the
  announcement on its release day as unverified and used no zero claim as a theorem. **The verification event is new
  since then.** The z78 transfer grading still stands: the (★)/B2 count expands only into Dirichlet characters, and the
  termwise GRH bound loses N^{1/2−o(1)} at one integer.

**What changes for the campaign (Assessment; orchestrator to execute at export).**
* **(i) Labels.** Every result whose source note certifies that it uses only Dirichlet-L zero information becomes
  "PROVED rel. GRH for Dirichlet L-functions (Lean-verified, unrefereed)". The campaign already writes "PROVED rel.
  named published theorems". This input is machine-checked but not published. The orchestrator or user should decide
  whether "rel. Lean-verified Dirichlet GRH" is an acceptable PROVED basis, or a separate tag
  ("PROVED rel. Lean-GRH"). Candidate rows (from `git grep 'GRH' STATUS.md FRONTIER.md`; none audited here):
  * M_gen(p) ∼ M₀(p) at p ≡ 1 (4) (`ALPO_TRANSFER.md` Thm G);
  * M_BM = M₀ + O((log log p)²) (`BM_LVALUE.md`);
  * `K_sub(p) ≪ log²p` (`BEYOND_34` §9.4);
  * e*(n) ≤ exp(O(√(log₂R log₃R))) (`notes/z75/ANALYTIC_BREAK.md` §4a);
  * the z81 `CAP_ZERO` QR rates;
  * the z79 `LOWER_TAIL` power-fibre ranges;
  * `LOWERTAIL_DEEP_ASTRA` Thm 5.4 (any fixed zero-free strip; this also retires the OAI-003 dependence);
  * V_φ (FRONTIER l. 483), if Dirichlet-only.
* **(ii) Kept CONDITIONAL.** Anything that needs Dedekind, Hecke or Kummer GRH, or effective Chebotarev in non-abelian
  fields, stays CONDITIONAL. Examples:
  * Hooley-type Artin results (Kummer fields Q(ζ_k, a^{1/k}));
  * Bach-type class-group generation;
  * class-group characters of order ≥ 3;
  * `CAP_INTERPOLATION.md` Thm 4.2 (Dedekind/Kummer).

  Exception: **ζ_{ℚ(√p)} = ζ·L(·, χ_p) is covered**, because it is a product of Riemann zeta and one Dirichlet L-function.
* **(iii) The (PC) bridge.** `notes/z76/ALPO_TRANSFER.md` §6 has an endpoint bridge, CONDITIONAL on GRH for quadratic
  Dirichlet L-functions **and** on PC(F, η): log F(y) ≤ c_η√y eventually implies ES for every sufficiently large prime.
  This becomes "PC(F, η) ⟹ eventual ES", rel. Lean-GRH only.
  * This is **not** an ES claim: (PC) is unproved and is a B2-type statement.
  * It does upgrade (PC) to a GRH-free sufficient condition. The orchestrator may weigh it as TARGET wording
    (FRONTIER l. 2693; STATUS §2 cap 6).
  * The z68 checkpoint parked fable-3. That verdict is unaffected, because the parking was for method reasons.
* **(iv) Effectivity.**
  * Results that are ineffective only through Siegel zeros (Siegel–Walfisz inside BV, Landau–Page, Stark/TZ-type
    inputs) become candidates for effective versions rel. Lean-GRH.
  * Two examples: our short-interval m^{−1/4} Thm A ("ineffective (BV)", z81 LIT §0.3), and the z80–z82 "PROVED,
    ineffective" rows.
  * **Each note's ineffective inputs must be re-audited.** Some inputs, e.g. Maynard Thm 1.1 as used in `BEYOND_34`,
    may be ineffective for other reasons. Not checked here.
  * Granville 2611.40179 ✔ independently gives elementary consequences of "no Siegel zeros", including an explicit
    Linnik constant p ≤ Q^{138} via Pollack/MMT. That is a GRH-free route for some of these items.
* **(v) What it does not do** (FRONTIER §4 items 4–7).
  * GRH gives level of distribution 1/2 pointwise, not EH. So it does not reach the z83 `D(0.9544)` hypothesis or the
    B2 lower tail.
  * `(J)98`: GRH gives only M_gen(p) ≥ (1 − o(1)) log log p per character, and the termwise loss is N^{1/2−o(1)}.
  * F1: Dirichlet GRH is true at every n, including squares, so by itself it has no T1 content.
  * **No ES claim, CLAIMED or otherwise, results.**

## 3. Direct ES and Egyptian-fraction news

| item | statement as stated ✔ | relation to ES (Assessment) | grade |
|---|---|---|---|
| **Bloom–van Doorn, arXiv:2611.33241** (math.GM, 11-24) | A human exposition and simplification of OpenAI family 025 (`openai/math`, "Short Egyptian fractions", 2026-09-25; already in the repo, `OAI_DUMP_IMPACT.md`). Thm 1: every a/b ∈ (0,1) is a sum of O(log log b) distinct unit fractions. Thms 2–3: log log F(k) ≫ k and log log v(k) ≫ k. Erdős #304, #148, #293. | The key new step (src l. 155–245) is "semipractical" numbers: write m = Σ u_i/w_i with u_i | n. Vinogradov's three-primes theorem plus the Hart–Iosevich lemma AA + AA ⊇ F_p^× for \|A\| ≥ p^{3/4} is applied to the squarefree y-smooth numbers, y ≍ log x log log x, so \|A\| = 2^{π(y)} ≥ x^{3/4}. This holds for all but x^{3/4+o(1)} primes (Lemma 5). **Transfer to 3-term ES fails on scale and averaging:** it needs a power-size multiplicative set (B3, item 6), its exceptional set of primes is averaged (B6/T7, item 5), and its term count is O(1) per prime rather than 3. It is also true at squares (F1). | C (Lane 6 idea logged) |
| **Li–Zhang, arXiv:2612.04037** (math.NT, 12-02) | λ(N) ≤ exp(√(log log N (log₃N − log₄N + C))) for the largest reciprocal mass in [1, N] avoiding a subset with Σ1/n = 1. This improves Bloom and Liu–Sawhney's (log N)^{4/5+ε} to (log N)^{o(1)}. Method: Croot Fourier selection, O(log log N) candidates, a recursive cofactor-grid decomposition (src l. 60–110). | A density problem with a free choice of denominators inside A. ES has a fixed length of 3 and a fixed target 4/p. Their "divisors of a product of differences" lemma (Lemmas 3.3–3.4) is a uniform divisor-counting tool. Fails F1 and F2 (numerator-blind). | C |
| **Campbell, arXiv:2612.01830** (12-01) | Erdős (1983) question: f(n)/log log n → ∞ on practical n. Proves f(n) ≥ (1/128) log log n · log log log n. | It concerns sums of distinct divisors. It is the companion lower-bound side of the practical-number method behind O(log log b), with no ES content. | C |
| **Gaiser–Zavhorodko, arXiv:2612.02949** (CO, 12-02) | Off-diagonal Rado numbers: f(U_k, U_ℓ) = kℓ² for large k, where U_ℓ is Σ_{i≤ℓ} 1/x_i = 1/x_{ℓ+1}. | A colouring result. No transfer. | C |
| **Gao–Geroldinger–Wang–Zeng, arXiv:2611.24775 v5** (12-03) | Abstract now: the van Emde Boas–Kruyswijk conjecture D(C_n^r) = r(n−1)+1 is disproved **for all n > 1 that are not prime powers**. For each fixed r ≥ 3, equality holds for all large n. | This replaces the z81 TRAP wording ("n = 2k, k ≥ 3 odd"). The trap is wider. Any lane-2 bound that assumes D(C_n^r) = r(n−1)+1 for composite non-prime-power n with large r is false. Fixed-rank use with large n is safe. | trap (Lane 2) |

Not found in the window: new Erdős–Straus or Schinzel m/n papers, or new versions from Kandukoori–Ramesh–Kumar, Akaka,
Salez, Elsholtz, Tao or Mihnea-Bogdan (keyword and author sweeps, §1 Scope (b)–(c)). The K-R-K GitHub and Zenodo were
not re-checked this round.

## 4. Indirect inspiration by lane (Assessment; F-numbers refer to FRONTIER §4 items 1–4, B2 is item 4)

**Lane 1 (z84-word-sign): mp+1, reciprocity across coupled moduli.**
* **Rel. Lean-GRH (Dirichlet):**
  * Bach's least quadratic non-residue n(p) ≤ 2 log²p and an effective least prime in a class mod q ≪ (φ(q) log q)² (as
    classically stated under Dirichlet GRH; our recollection of the constants, not re-opened here) are now unconditional
    and effective, **pointwise at fixed p**.
  * This sharpens witness-size statements, e.g. "Type II witness moduli ≥ least QNR" (STATUS ≈ l. 109), into two-sided
    polylog windows for the *character* step.
  * FRONTIER §3 table row M2 already prices this in: the class event is at a tied modulus (F4/B2), so a fixed-modulus
    character fact cannot place a divisor.
  * Grade **B** (tool; check that each use is Dirichlet-only).
* Nothing new on shifted-divisor factorizations of mp + 1 in the window.

**Lane 2 (z84-budget-multi): zero-sum, Kneser, Olson, Davenport.**
* **Han–Zhong 2612.03591** ✔: min \|Σ(A)\| = ⌊d²/2⌋+1 over d-element zero-sum-free A, for large d, so every A with
  \|A\| ≥ √(2\|G\|) has a nonempty zero-sum subset.
  * It is a clean Olson-type input for signed-subsum budgets.
  * It is group-theoretic and blind to (·/p) unless the group is built from the character (z81 §3 row), and it holds
    equally at squares (F1).
  * Grade **B** (tool).
* **Hao–Ning 2612.04436** (proof of the DKSS conjecture: distinct sums a_i + b_{σ(i)} for k < p(Z)) and **Kuang–Wang
  2612.02209** (Graham rearrangement in finite groups): grade **C**.
* **Gao et al. v5:** a trap update (§3).

**Lane 3 (z84-ie1-algo): weak arithmetic.**
* **Kovalyov 2611.32205** ✔ (math.LO, 11-24): IOpen + {exp(1) = 2, exp(x+y) = exp(x)exp(y), exp(x) > x} is
  Π₁-conservative over IOpen and ∀-conservative over discretely ordered ℤ-semirings. This extends Wilkie and partly
  answers a question of Jeřábek.
  * Caveat: the ES sentence ∀n∃x,y,z(…) is ∀∃, not Π₁ in the open language. So the result does **not** by itself turn
    an IOpen ⊬ ES countermodel into an (IOpen + exp) ⊬ ES countermodel.
  * Its model construction (exp-closed DOR extensions) is a plausible template for the lane's countermodels: check
    whether the lane's nonstandard rings embed into exp-closed ones preserving "no ES solution" (FRONTIER §4 item 18
    constrains PID choices).
  * Grade **B** (method). Lane 3 should read §§2–4 of the source.
* **Saitou 2611.39493** (bounded arithmetic over first-order structures) and **Enayat 2611.41073** (a Lessan survey):
  grade **C** (background).

**Lane 4 (z84-cap-to): rational and integral points.**
* **Browning–Zanoli 2611.33932** ✔: almost all cubic surfaces (by height) satisfy
  the Hasse principle, which completes Poonen–Voloch for Fano hypersurfaces. Also an upper bound on the least height of
  a rational point for almost all surfaces.
  * It averages over surfaces and is about rational points. The ES surfaces are a thin special family needing
    positive integral points (items 5 and 13; BM is empty at every n ≥ 2).
  * Grade **C**.
* Connected-descent / BM for 0-cycles (2611.30562, 2611.39009): grade **C** (item 19).

**Lane 5 (z84-noncrt-pointwise): beyond-BV.**
* **Pascadi 2611.34917** ✔: improved bilinear and trilinear bounds for Kloosterman fractions, beyond
  Duke–Friedlander–Iwaniec and Bettin–Chandee. It saves N^{1/12}A^{1/3} at M = N, with a new large sieve averaged over
  levels in the exceptional spectrum.
  * Useful for averaged exceptional-set records (STATUS §1A type) if a dispersion step there runs into
    Bettin–Chandee-shaped sums.
  * It averages over moduli (item 5), and z83 (`THIN_DISP`) already found that fixed-residue beyond-BV theorems do not
    apply to the CRT residue.
  * Grade **B** for averaged records, **C** pointwise.
* **Song–Yue 2612.03693** (H₁ ≤ 176) and Dudek–Lee 2612.01218 (explicit primes in APs in short intervals under GRH,
  now rel. Lean-GRH): grade **C**.

**Lane 6 (z84-sumprod-expand).**
* **Harper–Matthiesen–Shparlinski 2612.05935** ✔: E₊(S(x,y)) ≪ Ψ(x,y)³ exp(−δ log x/log log x) in the missing range
  c log x ≤ y ≤ (log x)^K.
  * Relevant if a lane step needs additive energy of smooth witnesses.
  * The saving is relative to Ψ³, not pointwise at one p (item 6 scale).
  * Grade **B** (tool).
* **Cochrane–Cochrane–Spencer 2611.28533** ✔: \|A + A\| ≥ \|A\|^{3/2}/8 for proper multiplicative subgroups A of
  F_q^× with \|A\| < q^{2/3}, uniformly in F_q, via "Stepanov in reverse".
  * ES divisor sets D(x) mod k are not subgroups.
  * Grade **B** only if the lane passes to the subgroup generated by small witnesses.
* **Garaev–Konyagin 2611.38975** (\|KA^N\| ≫ \|A\|^m): grade **C**.
* The Bloom–van Doorn use of Hart–Iosevich (§3) is the instructive negative example: sum-product closes the gap only for
  power-size sets.

**Lane 7 (z84-geom-lattice).**
* **Kala–Kominers–Oller–Yatsyna 2611.37744** ✔: the only totally real fields with a universal classical ternary form
  are Q(√2), Q(√3) and Q(√5) (Kitaoka's conjecture). Grade **C**: it is about universality, not representation at a
  tied modulus.
* Nagel–Pillichshammer 2611.27627 (Markov-type lattices): grade **C**.
* The Lean-GRH least-QNR and least-prime bounds (Lane 1) also apply to Q(√p) class and unit arguments **only** through
  the Dirichlet factor L(s, χ_p). Grade **B**.

**Lane 8 (z84-egypt-descent).**
* Li–Zhang's cofactor-grid recursion (§3) is a genuine descent idea for Egyptian representations, but it needs a large
  reciprocal mass in a free set. Grade **C** for fixed length 3.
* Hao–Ning (DKSS, a Combinatorial-Nullstellensatz lineage) and the Alon–Tarsi item 2611.40501: grade **C**.
* No Zagier-involution or parity fixed-point paper of ES relevance appeared in the window.

## 5. Off-lane frontier claims, for context only (no ES transfer; Assessment)

* **openai/math, commits e07100d36 (11-23) and 92b516ef8 (11-24)** ✔ (`history.md` diff):
  * family 379, seven manuscripts: Euclidean tensor geometry, "Paths, trees and grids separate Valiant's hierarchy"
    (subsuming "VP and VNP are different", 11-23), "The matrix multiplication exponent is nine fourths", "An
    exponential bound for sunflowers", and others;
  * family 380: "Strongly polynomial linear programming" (Smale's 9th problem) and a superpolynomial diameter for
    simple polytopes (disproving the polynomial Hirsch conjecture).
  * All are unrefereed. Lean formalisations exist for selected results. Nothing is on unit fractions.
* **Alsalem 2612.03970:** a claimed proof of Green's strong and inverse Littlewood conjectures.
* **Pavlenkov 2611.37453 / 2611.36417:** a counterexample to Beurling's generalised-prime conjecture; Cramér ⟹ ¬Beurling.
* **Baiying Liu 2612.00545 (v2):** a claimed ERH for Dedekind zeta of every totally real or CM field.
  * Not Lean-verified, unrefereed.
  * If correct, it would cover Q(ζ_k)⁺-type and CM fields but not general Kummer fields.
  * **Do not** use it to relabel the Dedekind/Kummer rows of §2(ii).

## 6. Not done (Round 1)

* No titles screened one by one outside math.NT.
* No full-text read beyond the three direct PDFs and the GRH pages.
* The Sernau short-proof check page, the Rubinstein expository page and the K-R-K and Zenodo deposits were not opened.
* No audit of which campaign notes use only Dirichlet characters; that is the orchestrator's export task, §2(i).
* Erdős Problems site and blog sweeps were limited to the web-search hits quoted above.
