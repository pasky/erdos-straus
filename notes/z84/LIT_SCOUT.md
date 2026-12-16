Result: No new mechanism for B2 or pointwise ES was found in 2026-11-20 … 12-04. Two literature changes matter: (1) GRH for all Dirichlet L-functions (Alpöge–Claude) is now Lean-checked (§2), which makes several CONDITIONAL rows candidates for relabelling; (2) Kovalyov 2611.32205 Thm 3.1 transfers the existing IOpen ⊬ ES to IOpen + (Exp) ⊬ ES (§4, Lane 3).            Label: Assessment (literature screen); the §4 Lane 3 corollary is PROVED rel. Kovalyov Thm 3.1, `Z64_UNPROV.md` and the PA⁻ witness bound of `notes/z83/IE1_DECIDER.md`.
Scope: Sources were opened and statements are quoted as stated; no external proof was audited and no Lean build was run here. The arXiv query window is 2026-11-20 … 12-05 by submission date; the latest entry retrieved was published on 12-03 (§6). ES in ℕ remains open.
Review: cross-lab hostile review by GPT Astra (deep), `data/z84/xreview/REVIEW_LIT_SCOUT_R1_ASTRA.md`, REQUEST CHANGES; all findings were applied in R1-fix, listed in §7.
Triage: DATA, plus a label-upgrade proposal (§2; upgrades go through the export after review, AGENTS.md §5) and one Lane 3 ledger item (METHOD/logic corollary: WAVES line, STATUS only if the gate is met).
STATUS delta: proposal, row by row in §2.2. Do not relabel whole rows; relabel only the GRH-range clauses of the vetted candidates, as "PROVED rel. GRH for Dirichlet L-functions (Alpöge 2026 Lean proof; statement and kernel checks of all five headline theorems by Sutherland, finished 2026-11-27; RH part also certified by the Lean FRO/Mathlib statement of 2026-11-21; unrefereed; the campaign's own deductions are not formalised)". Optional §4 line: "Dirichlet GRH is Lean-checked (`notes/z84/LIT_SCOUT.md` §2); no B2 transfer (`notes/z76/ALPO_TRANSFER.md` §7, `notes/z78/MASULLO_GRH_TRANSFER.md`)."

# z84 LIT_SCOUT — literature catch-up and indirect-inspiration scout, 2026-11-20 … 2026-12-04 (Round 1)

> **Erratum (z111):** The profinite covering hypothesis PC(F,η) of `Z68_PC2.md` §1 is false for every F,η (`notes/z111/BLIND.md` §§1–3, PROVED rel. ET and Mertens). This refutes the hypothesis, not the implication or ES; a version restricted by `y=(log p)^A`, A>1, is untouched.

ES is OPEN.

**Conventions.**
* ✔ means the statement was re-read by the author in an opened source. Sources are the arXiv API abstracts in
  `data/z84/lit_scout/raw/*.xml.gz` (the four category feeds are parsed by `scripts/z84_lit_parse.py` into
  `listing.tsv`) and the PDF and web texts in `data/z84/lit_scout/src/`.
* Everything is an unrefereed preprint unless stated otherwise.
* **All gradings are Assessment.** A = worth a lane-hour now; B = a tool or idea for a scoped sub-step, with no
  mechanism for B2; C = blind to the problem, or already priced in.
* "Item k" means FRONTIER §4 checklist line k. B2 is item 4. F1–F4 are the falsifier controls of `notes/z81/LIT.md` §1:
  * F1: odd squares, for strict/line witnesses;
  * F2: full 8/n failures versus C-even R₈ zeros;
  * F3: composite and strict-family controls such as 4545;
  * F4: the known (★)-zero primes 409 … 8 813 281 and 17 401 609.

## 1. One-screen summary

1. **Dirichlet GRH is Lean-checked (§2).** This changes labels, not mechanisms.
2. **Lane 3 gets a direct, if modest, transfer:** IOpen + (Exp) ⊬ ES (§4). It says nothing about IE₁ or ES in ℕ.
3. **Direct ES and Egyptian-fraction news (§3).**
   * No paper on 4/n = 1/x + 1/y + 1/z appeared in the window.
   * No new versions of Trybushnyi 2611.14167 (v1), Dahan 2611.08717 (v1) or Jiang–Lau–Lü 2611.12467. JLL's v2 is dated
     11-11, which is pre-cutoff, as is Dahan 2608.24035 v2 (11-05). These come from an id_list check of nine IDs only.
   * Gao–Geroldinger–Wang–Zeng 2611.24775 is now at **v5** (12-03).
   * New: Bloom–van Doorn 2611.33241, Li–Zhang 2612.04037, Campbell 2612.01830, Gaiser–Zavhorodko 2612.02949. All C.
4. **Indirect items (§4).** One A (Lane 3, above). B tools:
   * Lanes 1 and 7: the least-QNR and least-prime-in-AP bounds rel. Lean-GRH.
   * Lane 2: Han–Zhong 2612.03591.
   * Lane 5: Pascadi 2611.34917, for averaged records only.
   * Lane 6: Harper–Matthiesen–Shparlinski 2612.05935, and Cochrane–Cochrane–Spencer 2611.28533 (a subgroup tool with
     its generation hypothesis).
   * Lane 8: no B.
5. **Off-lane frontier claims (§5), for context only.**
   * openai/math releases of 11-23 and 11-24: VP ≠ VNP, ω = 9/4, an exponential sunflower bound, strongly polynomial LP,
     and polytope diameter.
   * Song–Yue: H₁ ≤ 176.
   * A claimed proof of the strong and inverse Littlewood conjectures.
   * Counterexamples to Beurling's conjecture.
   * Liu's ERH claim for totally real and CM fields.

## 2. HEADLINE (label-level): GRH for Dirichlet L-functions is Lean-checked

### 2.1 What is claimed, and who checked what ✔ (`src/alpoge_remark.txt`, `src/lean_blog_rh.md`, `src/drew_grh.md`)

* **The announcement.** Alpöge, alpo.ge/remark.pdf (4 pp., PDF dated 2026-11-20): "working with Claude", a proof of
  RH that "easily extends" to GRH, formalised in Lean. ERH is only *expected* "with more time".
* **The Lean FRO + Mathlib Initiative joint statement (2026-11-21)** certifies **RH**: Mathlib's `RiemannHypothesis`
  statement, compilation, a comparator match and several independent kernels. It does **not** speak to the Dirichlet
  statements.
* **Sutherland's verification page** (MIT, last updated 2026-11-27, "All checks have finished") covers **all five**
  headline theorems of `Main.lean`:
  * they use only `propext`, `Classical.choice` and `Quot.sound`;
  * con-leche and con-ron `--compare` report all five "justified by the solution";
  * nanoda, the Lean default kernel and the Lean paranoid kernel accept the full export;
  * a sandboxed rebuild reproduces the export byte for byte.
* **The five theorems:**
  1. `RiemannHypothesis`;
  2. `riemannZeta_eq_zero_re`;
  3. `LFunction_ne_zero_of_half_lt_re`: for every N ≥ 1 and every Dirichlet character χ mod N, primitive or not,
     L(χ, s) ≠ 0 for Re s > 1/2, except χ = 1 at s = 1;
  4. `LFunction_eq_zero_re`: for every N and every χ, zeros in 0 < Re s < 1 have Re s = 1/2;
  5. the same as 4 for primitive χ.
* **The page's scope line:** "'GRH' here means Dirichlet L-functions: all moduli and all characters. Dedekind zeta
  functions, Hecke L-functions and automorphic L-functions in general are not among the statements that were checked."
* A shorter Lean proof (Sernau, 2026-11-25) has a separate check page, which was not opened here.
* **Human write-ups** (arXiv, unrefereed): Baiying Liu 2611.38136 v2 (a claimed complete written proof of Dirichlet
  GRH); Holtz 2612.03144 ("the arithmetic bound … is not derived here"); Askianakis 2612.00887 (provenance of 58 steps);
  Dehaye–Fröhlich 2612.04205; Planat 2612.05457.
* **Prior repo handling.**
  * z76 (`notes/z76/ALPO_TRANSFER.md` §1) read the Alpöge announcement on its release day as unverified.
  * `notes/z78/MASULLO_GRH_TRANSFER.md` graded a *different* claim, Masullo's Hecke-GRH manuscript. It is evidence for
    the transfer ledger, not a second audit of Alpöge.
  * **The verification event is new.**

### 2.2 What changes (Assessment; the orchestrator vets each item against its note at export)

* **(i) Relabel candidates.** Relabel only the GRH-range clauses, keeping every other named input (e.g. Chowla, CTS or HC
  where present). The candidates, per the review's source check:
  * z76 `ALPO_TRANSFER` Thm G (Dirichlet twists, p ≡ 1 (4); asymptotic M_gen ∼ M₀ only);
  * `BM_LVALUE` Cor 3.2 (quadratic L(1, χ), same setting);
  * **z82** `BEYOND_34` §9.4 (`K_sub ≪ log²p`, via the biquadratic ℚ(i, √p), which is abelian, so its zeta factors into
    Dirichlet L-functions; a bound on K_sub, not on g);
  * z75 `ANALYTIC_BREAK` §4a (e* at large radical, capped);
  * z81 `CAP_ZERO` §1 (the smaller-U range, other inputs and the existing ineffectivity retained);
  * z79 `LOWER_TAIL` Thms B, E, G, J, K, L (their GRH ranges only, relative on fibres, not pointwise);
  * `LOWERTAIL_DEEP_ASTRA` Thm 5.4 (H_θ for nonprincipal primitive Dirichlet L-functions). The z53 unconditional genus
    lower bound already supersedes this as a record.
  * The "Gallagher or GRH" variant of `H4_NOT_POLYLOG` (STATUS l. 106) uses only a reduced-AP estimate (Lemma 7; z78
    ledger), so it is also a candidate. This is an alternative proof, not an improved rate.
* **(ii) Kept CONDITIONAL.**
  * `V_φ` over ℤ[φ] (Lenstra/Kummer GRH; `MASULLO_GRH_TRANSFER.md` §2.6).
  * The GRH proof of `CAP_INTERPOLATION.md` Thm 4.2 (radical extensions). Its *conclusions* might still be reachable by
    a Dirichlet route; that is not checked.
  * Hooley-type Artin results.
  * Bach-type class-group generation.
  * Class-group characters of order ≥ 3.
  * Non-abelian Chebotarev.
  * **A "Dedekind" citation is not by itself a veto.** Abelian fields over ℚ have Dedekind zeta equal to a product of
    Dirichlet L-functions. For a quadratic field K with fundamental discriminant D, ζ_K = ζ · L(·, χ_D) with χ_D = (D/·):
    * D = p for p ≡ 1 (4), giving ℚ(√p);
    * D = 4p for p ≡ 3 (4).

    So ζ_{ℚ(√p)} is covered in both cases. Note that the Legendre character mod p ≡ 3 (4) belongs to the *imaginary*
    field ℚ(√−p).
* **(iii) The (PC) bridge** (`notes/z76/ALPO_TRANSFER.md` §6, FRONTIER l. 2693).
  * The bridge reads: for fixed 0 < η < 1/2, PC(F, η) **together with** log F(y) ≤ c_η√y eventually implies ES for
    every sufficiently large prime. It was CONDITIONAL on GRH for quadratic Dirichlet L-functions. It becomes the same
    implication rel. Lean-GRH; both hypotheses on F stay.
  * Not an ES claim: (PC) is unproved and B2-type.
  * The orchestrator may weigh whether this GRH-free sufficient condition deserves TARGET wording (STATUS §2 cap 6).
* **(iv) Effectivity: candidates only, with a mandatory note-by-note re-audit.**
  * Results that are ineffective only through Siegel zeros may admit effective versions rel. Lean-GRH. Examples are the
    short-interval m^{−1/4} Thm A ("ineffective (BV)", `notes/z81/LIT.md` §0.3) and the z80–z82 "PROVED, ineffective"
    rows.
  * `notes/z80/BEYOND_34.md` Thm QB is ineffective *as written* through Maynard's use of Siegel–Walfisz. That input has
    to be replaced inside the downstream proof; crossing out a zero is not enough.
  * Every other source of ineffectivity must be checked, e.g. Stark/TZ in a non-abelian field.
  * No numerical onset is supplied.
  * Granville 2611.40179 ✔ (Thm 4) gives p ≤ Q^{138} in every reduced class mod Q, **for sufficiently large Q**. That is
    an exponent, not an effective cutoff and not a BV estimate. It is an unrefereed alternative for the matching
    Dirichlet-zero step only.
* **(v) What it does not do.**
  * GRH gives square-root error terms for individual AP counts, hence an averaged level of distribution up to 1/2 with
    log losses. It gives no EH and no z83 `D(0.9544)`.
  * `(J)98` / `SINGLE_P_COUNT` Prop 4.1 is a lower bound for the aggregate genus mass under GRH. It is not a ceiling on
    what GRH can give, as Thm G shows.
  * The N^{1/2−o(1)} figure is the loss of the termwise estimate (z78 Lemma 3), not a lower bound on the true error.
  * A nontrivial Jacobi character does distinguish non-squares from squares, but no Dirichlet-zero input selects a
    divisor of the one prescribed integer at its tied modulus (item 4).
  * Nothing explains away the F2–F4 controls.
  * **No ES claim, CLAIMED or otherwise, results.**

## 3. Direct ES and Egyptian-fraction news

| item | as stated ✔ | relation to ES (Assessment) | grade |
|---|---|---|---|
| **Bloom–van Doorn, arXiv:2611.33241** (math.GM, 11-24) | A human exposition and simplification of OpenAI family 025 ("Short Egyptian fractions", 2026-09-25; already in the repo, `OAI_DUMP_IMPACT.md`). Thm 1: every a/b ∈ (0,1) is a sum of O(log log b) distinct unit fractions. Thms 2–3: log log F(k) ≫ k and log log v(k) ≫ k. Erdős #304, #148, #293. | The new step is "semipractical" n: m = Σ u_i/w_i with u_i \| n (src l. 155–245). Lemma 5 applies Hart–Iosevich (AA + AA ⊇ F_p^× when **\|A mod p\| ≥ p^{3/4}**) to the squarefree y-smooth numbers with y ≍ log x log log x, for all but x^{3/4+o(1)} primes p ≤ x. Lemma 6 uses Vinogradov to choose three good primes and at most 10 auxiliary fractions. The final bound is O(log log b) terms, not three. For 4/p the argument averages over p (item 5), uses a power-size residue set (item 6), has no length-3 control, and holds at squares (F1). | C |
| **Li–Zhang, arXiv:2612.04037** (12-02) | λ(N) ≤ exp(√(log log N (log₃N − log₄N + C))), where λ(N) is the largest reciprocal mass in [1, N] with no subset summing to 1. This improves Bloom and Liu–Sawhney's (log N)^{4/5+ε}. Method: Croot Fourier selection, O(log log N) candidates, a recursive cofactor-grid decomposition (src l. 60–110). | The subset is free, of unrestricted length, with target 1. ES has length 3 and the fixed target 4/p. The lemma on divisors of a product of differences (Lemmas 3.3–3.4) is a uniform divisor-counting tool. | C |
| **Campbell, arXiv:2612.01830** (12-01) | Erdős (1983): f(n)/log log n → ∞ on practical n; proves f(n) ≥ (1/128) log log n log log log n for all sufficiently large practical n. | Sums of distinct divisors. No ES content. | C |
| **Gaiser–Zavhorodko, arXiv:2612.02949** (CO, 12-02) | f(U_k, U_ℓ) = kℓ² for k sufficiently large **relative to ℓ**, where U_ℓ: Σ_{i≤ℓ} 1/x_i = 1/x_{ℓ+1}. | A colouring result. | C |
| **Gao–Geroldinger–Wang–Zeng, arXiv:2611.24775 v5** (12-03) | Abstract: the van Emde Boas–Kruyswijk conjecture is disproved for every n > 1 that is not a prime power. For each fixed r ≥ 3, D(C_n^r) = r(n−1)+1 for all sufficiently large n. | It widens the z81 TRAP: for each non-prime-power n, *some* rank fails; this does not say every rank fails at that n. Fixed rank with large n is safe. | trap (Lane 2) |

**Not found in the completed searches:** new Erdős–Straus or Schinzel m/n papers. Coverage was the four category feeds
by submission date, six keyword queries sorted by lastUpdatedDate, and an author query (Elsholtz, Salez, Trybushnyi,
Dahan, Kandukoori, Akaka, Bloom) filtered by date. Tao and Mihnea-Bogdan were not queried, and neither were the K-R-K
GitHub and Zenodo deposits.

## 4. Indirect inspiration by lane (Assessment)

**Lane 1 (z84-word-sign).**
* **The bounds, rel. Lean-GRH.** Lamzouri–Li–Soundararajan Cors 1.1–1.2 (in-tree:
  `data/z63/precedent/sources/lls_grh_least_qnr_and_least_prime_ap.txt` l. 45–46, 93–95) state, under Dirichlet GRH:
  * n_p < (log p)² for primes p ≥ 5;
  * P(a, q) ≤ (φ(q) log q)² for q > 3 and (a, q) = 1.

  Bach's 2(log p)² is the older, weaker form. Both become unconditional rel. Lean-GRH and are pointwise.
* **What does not follow.** From "witness modulus ≥ n_p" and n_p ≤ (log p)² one gets **no upper bound** on a Type II
  witness modulus, nor a non-residue among its factors.
* The bounds give a bounded *free* character witness. The class event sits at a tied modulus (item 4; FRONTIER §3
  row M2).
* Grade **B** (tool).

**Lane 2 (z84-budget-multi).**
* **Han–Zhong 2612.03591** ✔: over d-element zero-sum-free subsets of finite **abelian** groups, min \|Σ(A)\| = ⌊d²/2⌋ + 1
  for large d. So every subset of size ≥ √(2\|G\|) of a group of large order has a nonempty zero-sum subset.
  * A zero in a subset sum is not a prescribed nonzero target under a divisor budget.
  * Blind to (·/p) unless the group is built from the character.
  * Grade **B** (abstract tool), **C** for direct ES.
* Hao–Ning 2612.04436 (the DKSS conjecture) and Kuang–Wang 2612.02209 (Graham rearrangement): grade **C**.
* Gao et al. v5: the trap update in §3.

**Lane 3 (z84-ie1-algo).**
* **Kovalyov 2611.32205** ✔ (`src/2611.32205.txt` l. 124–125, 393–394): every model of IOpen has an **end-extension**
  to a model of IOpen + (Exp), where (Exp) is exp(1) = 2, exp(x + y) = exp(x)exp(y), exp(x) > x. Hence IOpen + (Exp) is
  Π₁-conservative over IOpen. Here Π₁ means ∀ followed by a Δ₀ matrix.
* **Corollary (PROVED rel. the cited inputs; found by the reviewer, checked by the author).**
  * PA⁻ bounds ES witnesses: sort a positive triple; then x ≤ 3n/4, y ≤ 2nx and z ≤ nxy, so all witnesses are
    ≤ 2(n+1)⁴ (`notes/z83/IE1_DECIDER.md`, as cited by the review). ES therefore has a Π₁ form.
  * With IOpen ⊬ ES (`Z64_UNPROV.md`), conservation gives **IOpen + (Exp) ⊬ ES**.
  * More directly: an end-extension of the Z64 model adds no elements below 2(P+1)⁴, so it preserves the failure at the
    nonstandard counterexample P.
* **Scope.** It says nothing about adding (Log), induction in the expanded language, IΔ₀ + exp, keeping all extra
  structure of the z83 models, IE₁, or ES in ℕ. Kovalyov notes that his construction does not add integer parts of
  logarithms (l. 524).
* Grade **A** for a short Lane 3 ledger entry. It is not a new IE₁ separation.
* Saitou 2611.39493 and Enayat 2611.41073 (a Lessan retrospective): grade **C**.

**Lane 4 (z84-cap-to).**
* **Browning–Zanoli 2611.33932** ✔: almost every cubic surface (ordered by height) satisfies the Hasse principle,
  which completes Poonen–Voloch for Fano hypersurfaces. It also bounds the least height of a rational point on almost
  all **everywhere locally soluble** cubic surfaces.
* For ES: on the all-solution surface U_n the integral BM **set is nonempty** at every n ≥ 2, so there is no
  obstruction. On the (★)/Type II positive-integral models it is empty exactly at squares (items 1 and 13).
  Rational-point results averaged over surface height give no positive integral point on the prescribed ES member.
* Grade **C**. BM for 0-cycles (2611.30562, 2611.39009): grade **C** (item 19).

**Lane 5 (z84-noncrt-pointwise).**
* **Pascadi 2611.34917** ✔: bilinear and trilinear bounds for Kloosterman fractions, building on
  Duke–Friedlander–Iwaniec and Bettin–Chandee. It saves N^{1/12}A^{1/3} **over the trivial bound when M = N and A is
  small**, which is not an unrestricted gain over Bettin–Chandee. It includes a large sieve averaged over levels in the
  exceptional spectrum.
  * It averages over moduli (item 5). z83 `THIN_DISP` found that fixed-residue beyond-BV theorems do not apply to the
    CRT residue.
  * Grade **B** only for averaged exceptional-set records; **C** pointwise.
* Song–Yue 2612.03693 (H₁ ≤ 176) and Dudek–Lee 2612.01218 (explicit primes in APs in short intervals, now rel.
  Lean-GRH): grade **C**.

**Lane 6 (z84-sumprod-expand).**
* **Harper–Matthiesen–Shparlinski 2612.05935** ✔: additive energy of y-smooth n ≤ x is ≪ Ψ(x,y)³ exp(−δ log x/log log x)
  for c log x ≤ y ≤ (log x)^K.
  * A relative saving. It gives no occupancy in one moving class.
  * Grade **B** (tool).
* **Cochrane–Cochrane–Spencer 2611.28533** ✔: \|A + A\| ≥ \|A\|^{3/2}/8 for a proper multiplicative subgroup A < F_q^×
  **that generates F_q over its prime field**, with \|A\| < q^{2/3}.
  * The hypothesis is essential. A = F_101^× inside F_{101²} fails the bound (review §6).
  * ES divisor sets are not subgroups. Passing to the generated subgroup enlarges the set, and a hit there need not
    lift to realisable divisor products, even in a prime field.
  * Grade **B** as a subgroup tool only. Use needs a bridge back to the actual divisor support, the CRT/composite
    modulus and the particular target.
* Garaev–Konyagin 2611.38975 (\|KA^N\| ≫ \|A\|^m): grade **C**.
* Bloom–van Doorn (§3) is an instructive negative example: the quoted Hart–Iosevich covering needs a power-size residue
  set. This describes that argument, not every possible sum-product argument.

**Lane 7 (z84-geom-lattice).**
* Kala–Kominers–Oller–Yatsyna 2611.37744 ✔ (Kitaoka: the only totally real fields with a universal classical ternary
  form are ℚ(√2), ℚ(√3), ℚ(√5)): grade **C**.
* Nagel–Pillichshammer 2611.27627: grade **C**.
* The Lane 1 bounds enter Q(√p) arguments only through L(s, χ_D). A prime in a rational AP is not a prime ideal in a
  specified non-genus ideal class. Grade **B**.

**Lane 8 (z84-egypt-descent).**
* Li–Zhang's cofactor-grid recursion (§3) is a genuine descent idea, but it needs a large reciprocal mass in a free set.
* Hao–Ning (DKSS) and 2611.40501 (Alon–Tarsi).
* No Zagier-involution or parity paper of ES relevance appeared.
* Grade **C** throughout.

## 5. Off-lane frontier claims, for context only (no ES transfer; Assessment)

* **openai/math** ✔ (`src/oai_history_92b516ef8.md`, history.md at commit 92b516ef8):
  * Released on 11-23: "VP and VNP are different".
  * Released on 11-24: family 379, seven manuscripts including "Paths, trees and grids separate Valiant's hierarchy",
    "Circuit lower bounds for Hamiltonian cycle and the permanent" (both subsume the VP/VNP paper), "The matrix
    multiplication exponent is nine fourths" and "An exponential bound for sunflowers".
  * Also released on 11-24: family 380, "Strongly polynomial linear programming" (Smale's 9th problem) and
    "Superpolynomial graph diameter of simple polytopes".
  * The commit timestamps are 11-24/25 UTC. All are unrefereed. Nothing is on unit fractions.
* **Alsalem 2612.03970:** a claimed proof of the strong and inverse Littlewood conjectures.
* **Pavlenkov 2611.37453 / 2611.36417:** a counterexample to Beurling's conjecture; Cramér ⟹ ¬Beurling.
* **Baiying Liu 2612.00545 v2:** claims ERH for the Dedekind zeta of every totally real or CM field. It is not
  Lean-checked and unrefereed. **Do not** use it for §2.2(ii).

## 6. Coverage and not done

* **Query window.** The category counts (NT 468, CO 771, LO 104, AG 384; 1562 unique) equal the API totals for a
  submittedDate window 2026-11-20 … 12-05, fetched at about 23:00 UTC on 12-04. The latest entries are published 12-03.
  Submissions of 12-04 were not yet announced, so the next sweep should overlap from 12-03.
* **Screening depth.** NT titles were screened one by one. CO, LO and AG were screened by keyword filter only.
* **Unopened sources.** No full text beyond the three direct PDFs, Kovalyov, and the GRH pages. The Sernau check page
  and Rubinstein's page were not opened.
* **The Dirichlet-only audit** of each relabel candidate is the orchestrator's export task (§2.2(i)).

## 7. R1 review resolutions (`data/z84/xreview/REVIEW_LIT_SCOUT_R1_ASTRA.md`)

| # | finding | resolution |
|---|---|---|
| 1 | Lane 3 | Reversed: the corollary IOpen + (Exp) ⊬ ES is now graded A. Thm 3.1 and the Π₁ definition were re-read in the PDF. |
| 2 | Attribution | The FRONTIER statement is credited for RH; Sutherland is credited for all five theorems. z78 is identified as Masullo. |
| 3 | Ledger | V_φ and `CAP_INTERPOLATION` 4.2 are kept conditional. The χ_D factorisation and the abelian-field rule are added. The PC bridge keeps both hypotheses. The candidate list is replaced by the review's source-checked one. |
| 4 | Lane 4 | BM direction corrected. Everywhere-locally-soluble qualifier added. |
| 5 | Parser | Now reads only the four gzip category feeds and fails on empty input. It reproduces `listing.tsv` byte for byte. |
| 6 | Lane 6 | The generation hypothesis and the lifting caveat are added. |
| 7 | Lane 1 | The bounds now cite LLS. The witness-modulus inference is deleted, and so is the Lane 7 overreach. |
| — | Other | Fixed: the (J)98 wording, level-of-distribution wording, F-nomenclature, Bloom–van Doorn Lemma 5/6 detail, Gaiser–Zavhorodko range, Gao v5 reading, Han–Zhong and Pascadi qualifiers, the Lane 8 cross-listing, the coverage and author-query scope, the openai history source and dates, and §0 brevity. |
