# LIT (z113) — OpenAI family 386 (weak BSD, finite Sha, elliptic RH), an upgrade audit, transfer to B2, the Dec 15–20 screen and the z111 priority checks owed

## 0. Summary block

Result: OpenAI's family 386 is Lean-checked by Sutherland with 48/48 checks: weak BSD over ℚ, finite Sha for all abelian varieties over number fields, function-field BSD and Tate for divisors, and the elliptic RH. Nothing in it touches B2. It does turn six repository hypotheses on "finite Sha" or "BSD converse" into PROVED clauses relative to the Lean check. Three Dedekind-GRH clauses are also upgradable via the already adopted family-384 ERH.
Label: Assessment (literature). The §3 relabels are PROVED rel. Lean-checked 386 (resp. 384) theorems, as stated in each row (unrefereed, no local kernel replay).
Scope: openai/math at `25d68c071b48` and Sutherland's pages as of 2026-12-20 ~15:20 UTC; arXiv, Hexagon, GitHub and DataCite metadata for 2026-12-15…20 (z108 `NEWS.md` covered Dec 13–15); priority checks for z111 `PARITY.md` §§9–10 and the z110/z111 answers to Smith 1993 Questions 5.3–5.6. Not ES, not B2, no claim about the correctness of the OpenAI manuscripts beyond the kernel-checked statements.
Review: none yet (Claude-authored; cross-lab Astra review owed per AGENTS §3).
Triage: DATA, plus label upgrades (§3) for orchestrator export; no HEADLINE/RECORD.
STATUS delta: §0, add after the GRH "Verification event" bullet: "**Verification event 2 (`notes/z113/LIT.md` §1):** weak BSD over ℚ, finiteness of Sha for every abelian variety over a number field, and the elliptic-curve RH are Lean-checked (openai/math 386; Sutherland 48/48 checks, 2026-12-20; unrefereed). It upgrades the Sha/BSD-conditional clauses listed in §3 there and does not touch B2 (§4 there)." No §1 row changes.

**F1–F4 screen (literature note).** None of the imported theorems yields a mechanism, so the screens apply only to the §4 transfer question:

| Screen | Application |
|---|---|
| F1 odd squares | The BSD/Sha theorems are blind to whether p is a square or a prime. Any elliptic object attached to n (e.g. the figshare 35443753 pencil, §5) exists equally at n=m². So no 386-based sufficiency for the integral ES point can be p-specific in the needed way. |
| F2 numerator 8 | Rank and Sha statements for curves attached to 4/p have identical analogues for 8/p (same surface type, same pencils), and 8/p fails at 131 and 241. Any route "rank ≥1 ⟹ solution" would therefore prove false statements. |
| F3 composite zeros | Same: weak BSD holds for curves attached to composite n. |
| F4 restricted zeros | Directly used in §3 row 6: weak BSD converts the Z60_SIGNED §6.3 nonvanishing at the in-𝔐 (★)-zero primes from BSD-dependent EVIDENCE into PROVED rel. 386. That strengthens a *negative* (the proxy lines are not prime-valid). |

## 1. Family 386: what is proved and what was checked (Priority 1a)

**Release.** openai/math commit `da599f2ce` (2026-12-20 00:51 UTC; merge `25d68c071b4859f800ddbe07a3d51f37830104d2`), `history.md` "December 19, 2026", `lean/docs/386.md`. Four preprints:
* *On the BSD Conjecture for elliptic curves over ℚ* (`main.tex` 62,370 lines). It "proves both inequalities separately".
* *Finiteness of Tate–Shafarevich groups of abelian varieties over number fields*. It uses ERH (family 384) and the "arithmetic lattice estimates" of the symmetric-power paper.
* *The RH for elliptic curves over ℚ and their symmetric powers*.
* *The Tate conjecture for divisors in positive characteristic*.

**Lean scope (386.md, verbatim content).**
1. For every E/ℚ, rank E(ℚ) = ord_{s=1} L(E,s).
2. Sha is finite for every abelian variety over every number field, and for each prime p the p-primary Selmer corank equals the MW rank.
3. Every zero of the completed L-function of E/ℚ has real part 1 ("as part of the rank argument").
4. Over global function fields, the full BSD formula with leading term holds for every abelian variety, and Sha is finite, including its p-part in characteristic p.
5. The Tate conjecture for divisors holds on smooth projective schemes of dimension ≤2 over a finite field, with ℚ_ℓ and ℤ_ℓ coefficients.

**Explicitly not formalized:**
* RH for Sym^m, m≥2;
* the Tate conjecture in higher dimension or over finitely generated fields;
* the full BSD leading-term formula over ℚ, which `history.md` says "leaves the leading coefficient undetermined in general".

The October paper *Exact BSD Formula from Low Selmer Corank* (family 002) claims the full formula in Selmer corank 0/1. It has **no** Lean scope document. Combined with 386 it would give full BSD for every E/ℚ of rank ≤1, but that is CONDITIONAL on an unverified manuscript.

**Who checked what.** A. V. Sutherland (MIT, "with Claude Code"), <https://math.mit.edu/~drew/openai-bsd/>, last updated 2026-12-20 13:19 UTC, "All 48 checks passed".
* Five OpenAI comparator challenges plus one extracted by Sutherland:
  * `BSD.lean` (`WeierstrassCurve.Affine.Rat.weakBSD`);
  * `ShaFiniteness.lean`;
  * `ShaAV.lean` (`SAV.AbVar.finite_tateShafarevich`);
  * `FunctionFieldBSD.lean`;
  * `TateDivisorsSurface.lean` (two theorems);
  * `EllipticRH.lean`, extracted by Sutherland: `OAI.NumberTheory.EllipticRank.arithmetic` with its definitions file `RankCircuits/Arithmetic.lean` verbatim.
* Eight checks per challenge:
  * comparator;
  * con-leche and con-ron `--compare`;
  * the Lean paranoid kernel, nanoda, con-leche and con-ron kernels;
  * challenge-export sanity.
* Lean v4.34.1 and Mathlib v4.34.1 (`d13f23b7`). Axioms only `propext`, `Classical.choice`, `Quot.sound`.
* Setup: separate fresh AWS machines; the check machines never receive proof sources; the network was cut; challenges were rebuilt from Mathlib source without cache.
* Proof size: 19,775 modules and 2.27 M code lines (BSD closure 14,694 modules).
* Nine BSD modules were precompiled to native code during the *build*. The exported declarations were rechecked by the kernels like any other.

**Statement fidelity (my reading of the published statements).**
* **Weak BSD.** The statement is: ∃ L meromorphic on ℂ, equal to Mathlib's `WeierstrassCurve.LSeries` on Re s>3/2, with `meromorphicOrderAt L 1 = Module.finrank ℤ E(ℚ)`.
  * Mathlib's L-series is the Euler product over a **minimal model** with standard bad factors (1−T, 1+T, 1).
  * The statement is word for word that of Formal Conjectures' `Millennium/BSD.lean` (Sutherland compared the source texts).
  * Caveat: `finrank` is 0 for a module that is not finitely generated. The statement is still faithful, because E(ℚ) is finitely generated (classical Mordell–Weil). Independently, the extracted `RankBound` states cardinal rank ≤ ord < ∞.
* **Elliptic RH** (`HW.EllipticRH`). Every zero of every Λ with `IsCompletion E L Λ` has Re s=1. Here L is entire, matches the Euler product on Re s>3/2, and Λ(s)=N^{s/2}(2π)^{−s}Γ(s)L(s) with Λ(2−s)=±Λ(s) for some N>0.
  * The statement would be vacuous if no completion existed. Existence follows from modularity (BCDT) and is also proved in the export (`XL.Modularity.completion`), but not as a challenge.
  * Normalization: the centre is s=1, so "Re s=1" is the classical critical line.
* **Sha.** The ShaFiniteness statement is a Galois-cohomological H¹ kernel over all real and finite places, with ℤ-valued continuous cohomology of the discrete geometric points. This is standard Sha(E/ℚ).
  * `ShaAV.lean`'s abelian variety (namespace `SAV`, Mathlib-external but defined in the challenge file from Mathlib notions) is a proper, geometrically integral group object over Spec k. In characteristic 0 this is exactly an abelian variety.
  * Subtle point (mine): both Sha challenges impose the local condition in H¹(G_{K_v}, A(K̄)), with coefficients the *algebraic* points, not A(K̄_v). The Lean group is therefore a priori a subgroup of the textbook Sha.
    * The two agree because H¹(K^h, A) ≅ H¹(K_v, A) for the henselization K^h = K̄∩K_v and smooth commutative A (standard, cf. Milne, *Arithmetic Duality Theorems* I; real places by real-closed elimination).
    * So for the repository's uses, the Lean statement is the textbook statement *relative to that classical comparison*.
    * Sutherland does not discuss this point. Every §3 upgrade uses this reading.

**Refereeing.** None. These are preprints plus kernel-checked Lean, with no peer review. Statement-to-paper correspondence is not settled by the checks. Sutherland says so for 385, and the same applies here.

**Local replay.** None. The exports are 0.3–1.2 GB compressed and 2.4–9.3 GB uncompressed. The LANE limits (≤6 GB virtual, no Lean cache) preclude a kernel replay here.

**Label convention** (as in z84 `LIT_SCOUT.md` §2 for Dirichlet GRH and z99 `LIT_UPDATE.md` §1 for Dedekind ERH): write "PROVED rel. Lean-checked ⟨theorem⟩ (openai/math 386, Sutherland 2026-12-20; unrefereed)".

## 2. Other drops since ~Dec 12 (Priority 1, context)

* **openai/math, Dec 12 (families 382–384)** was already handled in z99 `LIT_UPDATE.md` §1. Sutherland verified ERH, abc, Schanuel/Leopoldt, Vojta and Zilber–Pink (Dec 12, updated Dec 14). Press: Reuters, Dec 12, reported the 12-manuscript drop (ERH, abc) with the caveat that the RH claim "should not be treated as an officially accepted proof" (seen via syndicated snippets only).
* **Family 385 (Dec 14): Beal ⟹ FLT.**
  * **Sutherland verified it** at <https://math.mit.edu/~drew/beal/> (updated 2026-12-15 15:21 UTC; commit `d8a83e95f`; "all pass"; the Beal statement matches Formal Conjectures). The Lean proof differs from the paper's and relies on large kernel computations.
  * Our WAVES z108 entry records only "limited independent finite replays". It should cite this check at export.
  * The Erdős–Mollin–Walsh/Gaps and spectral-height papers of 385 are **not** formalized, so `I:gap` (z108 `POWER.md`) stays CONDITIONAL on an unverified manuscript.
* **Other Lean verification events on Sutherland's news list.**
  * Sernau's shorter Lean proofs of the Alpöge–Anonymous–Claude results (`lsernau/abc-lean`, 287 theorems, Dec 18–20).
  * Anthropic's FLT (Sep, checked Dec 14).
* **No Navier–Stokes, Yang–Mills or Hodge-for-all-varieties** family exists in openai/math (CONTENTS/history grep). VP≠VNP is from Nov 23 and was subsumed Nov 24.
* **Context only (web search, headlines; nothing ES-relevant):**
  * OpenAI's Navier–Stokes blow-up (Quanta, 2026-09-08; there is a priority controversy);
  * OpenAI's Yang–Mills *existence* (Nov 2026; the mass gap is not claimed, per the nLab status note of 2026-11-30);
  * Alpöge–Claude RH/GRH (Nov 20);
  * Google DeepMind's `formal-papers` (~28k Lean formalizations, Dec 5);
  * Science's 2026 Breakthrough of the Year, "AI in mathematics" (Dec 17);
  * *Scientific American* (2026-12-20): "OpenAI's result doesn't fully prove that formula", attributing the tools to "arithmetic tensor geometry".
* **No Erdős–Straus manuscript** exists in openai/math at `25d68c071` (`git grep -i 'Erd.s.{0,3}Straus'` over preprints/CONTENTS/overview: empty). The nearest is family 025, *Short Egyptian fractions* (Sep 25): O(log log b) distinct unit fractions for every a/b.
* **arXiv 2612.28560** (B. Liu, Dec 17–20): "Two alternative proofs of Artin holomorphy and ERH". Its Artin holomorphy part is **not** Lean-checked: family 384's `HeckeArtin.lean` allows poles on the line (z99 §1). Any Artin-holomorphy upgrade would be CONDITIONAL on this unrefereed manuscript.

## 3. Upgrade audit (Priority 1b)

Method. I ran `git grep -n -i -E '\bSha\b|Ш|Tate.Shaf|BSD|Birch|rank.zero|Selmer|Hasse.Weil|elliptic.*(GRH|RH)|Gross.Zagier|Kolyvagin|Tunnell|congruent'` over `notes/`, the root notes and the master files, then read every hit in context. I also ran a sweep for `Dedekind GRH|Kummer.*GRH`. Rows 1–6 are new (386). Rows 7–9 are consistency items for the already adopted 384 ERH.

| # | Location | Current clause | Proposed label text |
|---|---|---|---|
| 1 | `notes/z111/FREY.md` §0 Result, §§2–3 (eq. (1)), STATUS delta; WAVES l.29 "rank-zero rigidity given finite q-primary Sha" | "If `D(ℚ)` is finite **and the q-primary part of Sha(D/ℚ) is finite for some q**, then `D(K)=D(ℚ)` in every U-model" | The Sha hypothesis holds for **every** abelian variety D/ℚ and every prime q, PROVED rel. Lean-checked `ShaAV` (386). New statement: "for every fixed ordinary abelian variety D/ℚ with D(ℚ) finite, D(K)=D(ℚ) in every U-model (PROVED rel. FREY §§1–3 inputs and Lean-checked Sha finiteness, 386; unrefereed)". For elliptic D, "D(ℚ) finite" ⟺ L(D,1)≠0 (weak BSD, 386). Proposed WAVES/FRONTIER wording: "rank-zero rigidity (finite Sha now Lean-checked, 386)". |
| 1′ | FREY §4 (X₀(l), l≥17) and the FLT theorem | Inputs: KL rank-zero finiteness **and finite Sha** for A_f | **No label change.** Finite Sha of A_f now has two sources (Kolyvagin–Logachev; 386 ShaAV). The rank-zero part still needs KL for A_f of dimension >1. Lean weak BSD covers only elliptic curves over ℚ, and abelian-variety weak BSD is not in 386. |
| 2 | `notes/z111/CHAB.md` §0 Scope, §1; FRONTIER l.903 | Injective Selmer-limit localization, "in particular finite p-primary Sha and independence of the ordinary free generators' p-adic logarithms suffice" | The Sha half is PROVED rel. 386 (ShaAV), so the remaining hypothesis is **only** ℚ_p-linear independence of the logs of a MW basis. When the MW rank is ≤1 this is automatic: a non-torsion point has nonzero log, because the kernel of log is torsion. So CHAB is unconditional rel. 386 in rank ≤1. In higher rank it is still a Leopoldt-type hypothesis. It is **not** supplied by 382's Lean-checked p-adic Schanuel or four-exponentials results, which concern G_m (logs of algebraic numbers), not abelian logarithms. Proposed FRONTIER l.903 addition: "(for MW rank ≤1 the hypothesis holds rel. Lean-checked Sha finiteness, 386; in higher rank it is a p-adic log-independence hypothesis)". |
| 3 | `notes/z111/JETS.md` §0 | "if its ordinary Jacobian has rank exactly one **and finite p-primary Sha** for a fixed good p satisfying CHAB §1" | Drop the Sha clause: "…has rank exactly one, at a good p satisfying CHAB §1…", PROVED rel. CHAB/FREY inputs and Lean-checked ShaAV (386). |
| 4 | `notes/z111/SECANT.md` §0 | "localization … injective with image of dimension r<g. In particular finite p-primary Sha and independence of the logarithms of r<g free generators suffice" | The Sha part is PROVED rel. 386. The remaining hypothesis is log independence for 2≤r<g; it is automatic for r≤1. Not upgraded beyond that (row 2). |
| 5 | `notes/z111/LANDING.md` §0 and §3 (E: Y²=X(X²+4bX+4k)) | "when `E(ℚ)` **and `Sha(E/ℚ)[2^∞]`** are finite" | "when `E(ℚ)` is finite (equivalently L(E,1)≠0)", PROVED rel. Lean-checked Sha finiteness and weak BSD (386). For each ordinary (b,k) this is now a decidable, computable hypothesis. |
| 6 | `Z60_SIGNED.md` §6.3 and §7.3 F4 row; frozen `Z60_SUMMARY.md` l.216 (do not edit) | The χ₂₁ and χ₁₀₅ L=420 lines are nonzero at the certified rank-0 twists "on numerical / BSD-dependent evidence (… non-vanishing there needs BSD's converse direction)". The twists are χ₂₁ at 102001, 1724209, 8813281 and χ₁₀₅ at 712321, 5212561, 8813281. | "L(½, G_φ⊗χ_p)≠0 at these six (p, line) pairs, hence the corresponding line coefficient ≠0 by Waldspurger Cor. 2 with the W4(a) anchor": PROVED rel. pari `ellrank` upper bound 0 (CERTIFIED there; `data/z60/signed/zeros_rank_420.txt` l.7–18 shows `ellrank bounds [0,0]` at exactly these six pairs), Lean-checked weak BSD (386; rank 0 ⟹ ord 0), Waldspurger. The line↔eigensystem identification stays **EVIDENCE** (`Z59_WALDS.md`), so the end conclusion "neither L=420 line is prime-valid" remains EVIDENCE but is no longer BSD-dependent. The two `[0,2]` entries (χ₁₀₅ at 1724209, 1726201) are now *decidable* (Manin's algorithm terminates because Sha is finite) but not decided. Mechanism: an old note, so this needs an `> **Erratum (z113):** label upgrade …` line by the orchestrator. |
| 6′ | `Z60_SIGNED.md` §5 item 3, FRONTIER l.2514 (𝒟_N) | (𝒟_N): some exceptional G_φ has L(½, G_φ⊗χ_p)≠0 | For **rational** φ (elliptic G_φ), (𝒟_N) ⟺ "some exceptional twist G_φ⊗χ_p has MW rank 0" (rel. 386 weak BSD plus GZK). This is a reformulation, not progress. §5 item 4 ("no validity mechanism") is untouched. Optional FRONTIER parenthesis. |
| 7 | `notes/z108/GEOM.md` §0 Label ("§11 supply relative to Kummer-field GRH"), §11; FRONTIER l.1581 "(z108 GEOM §11) CONDITIONAL on Dedekind GRH for the §11 Kummer fields"; WAVES l.71 | CONDITIONAL on Dedekind GRH | The only GRH use (GEOM l.274) is the GRH prime ideal theorem π_K(X)=Li(X)+O(√X(log|d_K|+[K:ℚ]log X)), which needs zeros of ζ_K only. Proposed: PROVED rel. Lean-checked Dedekind ERH (384; z99 `LIT_UPDATE.md` §1; unrefereed), Chebotarev, BT, Mertens. This is the same convention FRONTIER already uses at l.484, 596, 605, 1269 and 1361, so the current text is inconsistent with it. |
| 8 | `notes/z111/MIRROR.md` Result E (§§16–17); FRONTIER l.1581 "(CONDITIONAL on the §16 Dedekind GRH input)" | CONDITIONAL on Dedekind GRH for `L_r=ℚ(ζ_r,p^{1/r})` | Same as row 7: §16 uses the split-completely count in L_r via ζ_{L_r} only (l.409). The note itself notes the Lean check but keeps CONDITIONAL; the orchestrator should choose one convention. |
| 9 | `notes/z110/CONTACT.md` l.233 "Alternative, relative to Kummer-field GRH as in GEOM §11" | hypothesis | Same as row 7. |

**Checked and unchanged (the brief's guesses):**
* **"r=17 Mordell point programme"** (`notes/z76/PROOF_LIFT.md`, `z77/R17_F3.md`, `z78/R17_PUSH.md`, `z79/R17_ALLDEPTH.md`, `z80/R17_CRUSH.md`). These "sterile Mordell points" are points of Mordell's polynomial ES identities on the r-generic line, **not** points on Mordell curves y²=x³+k. There is no rank, Sha or BSD input (grep: none), so nothing changes.
* **z90 `BRIDGE.md` §§20–26.** It is already unconditional via Tian. Weak BSD plus the root number now also gives odd rank ≥1 for every squarefree D≡5,6,7 (mod 8), e.g. pq for any q≡7 (8) regardless of (q/p). So the triangle supply extends. BRIDGE §29 retired the carrier because the rank statement does not force the matching pair (27.1), and a wider supply does not change that.
* **z108 `ENERGY.md`.** Positive rank of y²=x³−2 is witnessed by an explicit point; no change.
* **"Elliptic windows"** (z78 `IE1_UNITS.md`). These are logic countermodel constructions with no BSD or Sha hypothesis.
* **STATUS §0 "Verification event" (GRH).** Unchanged. The proposed second event bullet is in §0 above.
* **`paper/` drafts.** `git grep` finds no BSD, Sha or Selmer clauses; the GRH mentions there are barrier statements ("no standard conjecture …"), which are unaffected.

## 4. Transfer assessment: do the 386 theorems reach B2? (Priority 1c)

**Verdict: no (Assessment).** The root cause is the same as for the Dirichlet GRH (z84) and Dedekind ERH (z99) events.

1. **Rational points are free; ES is about integral positive points.** 4/n = 1/x+1/y+1/z is the plane u+v+w=4/n in reciprocal coordinates, so the ES surface is ℚ-rational and its rational points are dense. BSD, Sha and the elliptic RH control the *rank of rational points* on abelian varieties. They say nothing about integrality, positivity, or which divisors a prescribed integer has.
   * Genus-one fibrations of the surface exist: plane sections through a line meeting it in three points, and the figshare 35443753 pencil `ab(a+b−t)=a+b+p`, a rational elliptic surface with I₇+I₂+3I₁ fibres and MW rank 1 over ℚ̄(t), as claimed there (not checked).
   * But a positive-rank fibre only adds rational points, which were never missing. Integral points on a fixed fibre are finite (Siegel) and are governed by Baker-type bounds, not by BSD.
   * This is already recorded in ES_CONNECTIONS_TODO Z0468 ("z-fibres are genus 0 … a rational point of infinite order yields an ES point — fails"), Z2574 and Z2089. 386 changes only the "under BSD/parity" clause, not the failing step.
2. **Weak BSD is existential and gives no height bound.**
   * In analytic rank 1, Gross–Zagier already bounds the Heegner point, with height up to about N^{1/2+o(1)}, i.e. coordinates exp(N^{1/2+o(1)}). For ord ≥2 we now know the rank, but we get no point and no height.
   * B2 needs one specific integer, determined by p and the slice, to have a divisor in a residue class whose modulus is part of the solution. Nothing in 386 constrains the divisors of a prescribed integer.
   * Hostile check: could the *Selmer* side do it? 2-Selmer elements of congruent-number-type curves *are* divisors of tn+1 with local conditions (`BRAINSTORM/bsB_root_number_parity.md` item 3). A forced Selmer element is a squarefree divisor class with Hilbert-symbol conditions, not a divisor in a prescribed residue class modulo a solution-dependent modulus.
   * Sha finiteness says these Selmer elements come from rational points. A rational point of infinite order gives a squareclass divisor (the descent image), which is the "sign-blind" information. B2's residue condition is not a squareclass condition: it fails F2 and the tied-modulus screen.
   * So the strongest possible import is "some squarefree divisor class of N(p) with prescribed local symbols exists", which the parity screen in `bsB_root_number_parity` already identifies as insufficient.
3. **Elliptic RH has the same root cause as Dirichlet GRH.** It gives prime-distribution statements for a_ℓ(E) over ℓ (effective Sato–Tate-type error terms, Lang–Trotter upper bounds of Murty–Murty–Saradha type, analytic-rank bounds ≪ log N/log log N). These are statements about *many primes ℓ for a fixed E*. B2 is about the divisors of one integer. Note also that Lean-checked Dedekind ERH already gave effective Chebotarev (Lagarias–Odlyzko), and that changed nothing for B2.
4. **Decidability.** Sha finiteness makes Manin's rank-and-generator algorithm terminate for every E/ℚ. Hence integral points on any given elliptic curve become effectively computable, via elliptic logarithms and a now-computable MW basis. ES(p) is already decidable by a search over x ≤ 3p/4, so this adds nothing.
5. **Automorphic route (Z59_WALDS / Z60_SIGNED).** This is the only place where 386 meets an ES-adjacent criterion.
   * Weak BSD turns the analytic disjunction (𝒟_N) into an *algebraic* rank-zero disjunction (§3 row 6′).
   * Hostile reading: even a theorem "for every large p∈𝒞₁ some exceptional twist has rank 0" (e.g. forced by 2-descent in a residue class) would give ES only together with a **validity** identity g_K(n) = Σ(certificates). Z60 §5 item 4 shows no such identity is known and termwise recipes are excluded.
   * Moreover the computed L=420 lines are *provably invalid* modulo the identification EVIDENCE (row 6). (F1 is respected by construction: "exceptional" means L vanishes at the t=1 twist, so the lines vanish at squares.) A purely local 2-descent proof of rank 0 across a class in 𝔐 is also implausible. For p∈𝔐, p is a square in ℚ_ℓ for every ℓ|840, so the twist by χ_{−84p} looks locally at ℓ|210 like the fixed twist by χ_{−84}. Local conditions at the small primes therefore cannot shrink Selmer below what that fixed twist allows. The Z60 §6.3 table shows proven rank 2 at 6/9 (χ₂₁) and 4/9 (χ₁₀₅) of the screened in-𝔐 (★)-zero primes (Assessment).
   * So: no transfer.
6. **What would count?** A 386-type theorem would matter only through an *integral* analogue: e.g. an elliptic or abelian object whose **integral** points (not rational points) over a ring depending on p correspond to ES solutions, together with a rank → integral-point mechanism. Siegel/Baker make integral points on such curves finite and non-generic. No such mechanism is known, and 386 does not provide one.

## 5. Literature screen 2026-12-15 … 12-20 (Priority 2)

**Engine.** `scripts/z113_lit_news.py` writes `data/z113/lit/index.tsv` (3,269 records: arXiv 513, Hexagon 2,698, GitHub 34, DataCite 24) and `sources.tsv` (URLs and SHA-256 of the raw responses; the raw cache is in D/LIT-scratch/cache, not committed).
* arXiv: the categories math.{NT,CO,AG,LO,GM,HO} submitted Dec 15–20, plus 13 keyword queries.
* Hexagon: works API back to Dec 14.
* GitHub: repo search.
* DataCite (Zenodo/figshare): title search.

Everything below is as stated by the authors: unrefereed, not audited unless marked.

**ES-specific; priority and novelty flags against STATUS §1.**
* **Bushko, Zenodo 10.5281/zenodo.25268224** (Dec 18) with code at `tonal-architect/erdos-straus-1e19` (`01825367e`):
  * ES for all 2≤n≤10¹⁹;
  * **every prime p<10¹⁹ has a Type II solution** (p | y,z, p∤x). Two machines agree to 10¹⁸, with a 10% stratified sample above. The author says "previously published bound 10¹³".
  * The author also points to an anonymous Aug-2026 GPU check to 1.8446744065·10¹⁹ (`Attitude-Adjuster/erdos-strauss`).
  * **Flag (FRONTIER §1 l.49–50):** the verification line "ES holds for n ≤ 10¹⁷ (Salez); Mihnea–Bogdan report 10¹⁸" should add "Bushko (Zenodo 25268224, unrefereed) reports 10¹⁹ and Type II at every prime <10¹⁹".
  * Relevance: their Type II is exactly Elsholtz–Tao's (FRONTIER l.55: n | y,z, n coprime to x). At primes, existence is the same as N_II(p)≥1 via ET's parametrization (FRONTIER l.59, 287–288). So (MS-II) (FRONTIER l.290, primes >10¹⁷ in 𝔐) and CONV-II at primes are *externally reported* through 10¹⁹. Our internal f_II census is only ≤10⁸ (FRONTIER l.50). The computation itself was not audited.
  * No conflict with STATUS §1F: our censuses concern sub-families (II₁, PC/FC windows, (★)), for which zeros exist.
* **`Attitude-Adjuster/erdos-strauss`** (anonymous; created 2026-08-08, last push 2026-08-29; README at `22dc4b3c2`). Bushko cites it; it is not in z108 or in FRONTIER. It has two products.
  * (i) A **verification sieve** for all primes in [255,255, 1.8446744065·10¹⁹], built from:
    * a certified wheel of 2,308 classes mod 2,042,040;
    * 3,745 covering-identity filters `m=4acd−1`;
    * deterministic Miller–Rabin;
    * a rung search;
    * a fallback.
  * (ii) A **classified census of all hard-class primes <10¹⁵** (932,642,160,749 primes). For each failed "rung" r, i.e. A=(p+r)/4, so r is our slice parameter k=e=4x−p, it records the finest local certificate:
    * J: a Jacobi symbol blocks −pA mod r among the divisors of (pA)² (99.18%);
    * RC: some other real character blocks it (386,596 cases);
    * S: −pA lies outside the support subgroup (43,257 cases, all at rung 51, provably confined to r∈{51,119,123,…} because 4∈H);
    * R: residual, no local certificate (0.82%).
    * Maximum first-success depth: **155**, at p=172,538,390,619,841.
    * Spot check (mine): `scripts/z113_lit_rung.py` confirms that p=172,538,390,619,841 (prime) has least rung exactly 155, with A=43,134,597,654,999 and an exact triple checked by `Fraction`. This checks only that one claim, not the maximality below 10¹⁵.
  * **Priority/novelty flag.** This predates and overlaps conceptually with our z84 PC/FC census (`notes/z84/SUMPROD_EXPAND.md` §5: divisor-residue support S modulo k=4x−p, |S|>φ(k)/2 and S·S=(ℤ/k)^×, to 10¹¹/10¹²) and with our character and subgroup screens.
  * Our STATUS §1F items are different tests (PC/FC windows, (★), II₁), so there is no conflict of results. But any external wording claiming novelty for "character/subgroup classification of failed slices" or for census depth must cite it. Not audited.
* **Zenodo 25137343** (Dec 16): E(X) ≪ X exp(−c(log X)^{2/3}(log log X)^{1/3}) via BV plus the large sieve, citing Dahan's 5/7. This is **weaker** than our 3/4 (STATUS §1A), so no priority issue.
* **Zenodo 25431389** (taşarsu, Dec 19), AI-assisted: the conjecture D(p) ≤ (ln p)² for the least parameter of a family at p≡1 (24). This is a conjecture only. It is consistent in spirit with our log²p main term M₀(p) and HC(p) targets (FRONTIER Conj. 3.4). No priority conflict, since the campaign's statements are older (FRONTIER l.1828).
* **Zenodo 25270345** (Mohamed, Dec 16, Lean): a gap inequality A+B−kp ≥ 4kCD+3(C+k) in the parametrization A+B=CQ, 4ABD=pQ+1. Elementary; comparable to our window-size bounds (`notes/z100/UNFOLD.md` §window bounds). Not audited.
* **figshare 35443753 / GitHub `yuan100830-hue/Erdos-Straus-Elliptic-Surface-V15`** (Dec 20): the elliptic pencil described in §4.1, with a Weierstrass model and claimed Lean checks of five lemmas. Relevant only as confirmation of §4.1.
* GitHub, Dec 15–20, Lean or exploratory, none claiming ES:
  * `mathdiscoveries/erdos-straus-type-ii`: fixed-shift Type II sieve bound with a conditional EH reduction;
  * `Nano-AI/erdos-straus`: delayed Type II, 196 Lean modules;
  * `murcury6/erdos-straus-lean`: isolated least multipliers;
  * `Arksine06/erdos-straus`: short negative continued fractions;
  * `derekblair/math-proofs`: covering identity plus a "finite-identity barrier";
  * `r3ql/erdos-straus-9240`: a single residue class;
  * `JUANLOPEZ12-OSS` (Erdős #242): "constructive function" claim, not audited;
  * `lean4human/*`: two "ES prime factor coverage" items;
  * `whouxe82/es-lean-certification`.

  No priority conflict with STATUS §1 was visible from READMEs (scan only). `Algorandius/erdos-straus-weighted` and `cktang88` were seen in z108.
* "Proposed final proofs": Zenodo 25224725/25225475 (Emam, "assisted by Claude AI"), Zenodo 25232197 (Taylor), Zenodo 20737490/25417835 (RSA-360 solutions), Zenodo 21681838 ("googol" claim). These are proposals or announcements with no checkable argument in the metadata, and were not audited (as in z108 §3).

**Adjacent (arXiv/Hexagon), for B2 context.**
* **arXiv 2612.26799** (Radomskii): via a "joint radical inequality", m has O_ε(1) divisors in [x, x+xm^{−ε}] (Ruzsa's conjecture), and lattice points on arcs (Cilleruelo–Granville). This is an *upper* bound on divisors in short intervals, which B2 does not need (it needs existence). Possible use: it caps multiplicity in window censuses. It probably rests on the OpenAI abc/radical inequality, so it is CONDITIONAL on that if imported.
* **arXiv 2612.26864** (Wu): |D(N)+D(N)| ≫ 4^{ω(N)} for squarefree N, i.e. divisor sumsets are nearly Sidon. This is an additive-combinatorial fact about divisors of one N, not residue placement.
* **arXiv 2612.28145** (Zheng): uses OpenAI's "single-interval spectral height inequality" (385) for powerful neighbours and τ(N) mod 12. Context for the 385-dependent `I:gap`.
* **arXiv 2612.24994** (Wang): simultaneous nonvanishing of quadratic twists on a positive-density set of discriminants, at levels 2 and 6 and weight ≥4. A positive density is not pointwise, and the weight differs from Z60's weight 2. This is the kind of "simultaneous result" Z60 §8 item 8 sought, but density-only, so no transfer.
* **arXiv 2612.29402** (Richter–Teräväinen): long geometric progressions in shifted primes.
* **Hexagon 2612.02595**: a Tunnell-type criterion for y²=x³−16p, p≡23 (36). Its "rank ≥2 if BSD or finite Sha[ℓ^∞]" now holds rel. Lean 386. External; context only.
* **arXiv 2612.21460v2 / 2612.28560**: Liu's alternative ERH and Artin-holomorphy proofs; see §2.
* **Hexagon 2612.04742** (Pouly; "no human author claimed"): a *proposed* Bombieri–Vinogradov estimate with **each modulus's worst residue class**, up to level X^{0.5000085}, on a family of moduli of prescribed divisor sizes (>10% of (Y/2,Y]).
  * This could matter only for **averages**, e.g. the BV inputs of the STATUS §1A almost-all bounds.
  * B2 is pointwise, so there is no B2 transfer.
  * CONDITIONAL on an unrefereed AI manuscript if ever imported.
* **Hexagon 2612.04812** (Pouly): Liouville signs of P(n), plus the quadratic Ford–Qian count #{n≤X : P(n) has a divisor in (X/2,X]} ≍ X/((log X)^δ(log log X)^{3/2}). An average statement.
* **Hexagon 2612.03773** (Fan): a/b=(p+1)(q+1)/(r+1) with three shifted primes.
* **Hexagon 2612.03616** (Liu): a written reconstruction of the Alpöge–Anonymous–Claude abc proof with explicit C_ε.
* **Hexagon 2612.03859**: covering all small divisors in short intervals.
* None of these four gives a divisor of a *prescribed* integer in a *prescribed* class.
* **Hexagon 2612.02171** (Hu) and **2612.02249** (Allen) were already in z108 `NEWS.md`.

## 6. Priority checks owed from z111 (Priority 3)

**6.1 PARITY §§9–10 (short-orbit consequence).**

The ordinary consequence (§10) is an ineffective theorem. For fixed ε, cap Ω and modulus m, at every sufficiently large prime p≡1 (8) with many split auxiliary primes (12), consider any triple v₀ with |v₀|²=p. Conjugation by an integral quaternion of norm ≤p^ε moves it into any compatible fixed real cap and residue pattern of its type.

In CM language, the points of norm p are a torsor under the class group of ℤ[√−p] (rotations), and norm-q legal conjugations are the actions of the ideals above split q. So §10 says: **the images of v₀ under the ideals of norm ≤p^ε are dense at every fixed scale, uniformly in v₀**. The proof (§9) runs as follows:
* a positive-entropy argument from many split primes;
* Hecke-recurrence shearing, which yields unipotent invariance;
* one-factor minimality;
* ultraproduct compactness.

Comparisons found:
* **Statement-level analogues.**
  * Furstenberg's ×2×3 topological theorem and its effective versions on ℝ/ℤ: Bourgain–Lindenstrauss–Michel–Venkatesh, *Some effective results for ×a×b*, ETDS 29 (2009), doi:10.1017/S0143385708000898 (EPFL preprint PDF read).
    * Their Thm 1.4 is an effective Rudolph–Johnson theorem (entropy ⟹ the measure is close to Lebesgue).
    * Their Cor. 1.6: for (N,ab)=1 and a ×a,×b-invariant set S⊂N⁻¹ℤ/ℤ with |S|>N^ρ, some m=aˢbᵗ<N makes m·S equidistribute up to (log log log N/log log N), and {m·s} is (log N)^{−κρ}-dense.
    * This is the same entropy-to-equidistribution template, but for **invariant sets of polynomial size** and multipliers up to N with two fixed generators.
    * §10 is a CM-sphere analogue for a **single point**, multipliers of norm ≤p^ε, and a growing supply of split primes (12). It is ineffective.
    * With only two generators, a single orbit {aˢbᵗx : aˢbᵗ≤N^ε} has O((log N)²) points. So BLMV cannot contain the single-point form, and the §10 strength genuinely rests on (12).
  * Venkatesh, *Sparse equidistribution problems…*, Annals 172 (2010), Thm 7.2 (read in arXiv math/0506224v2 p.48): equidistribution of sparse **subgroup cosets** of Heegner points of index m_i, under a supply of split primes of norm ≈N(d)^{δ₁}. This is a different sparse set (subgroups, effective, a whole coset family), but its split-prime supply hypothesis is the closest precedent for (12).
* **Closest statement found: Ellenberg–Michel–Venkatesh**, *Linnik's ergodic method and the distribution of integer points on spheres* (2013; IAS preprint `gg.pdf` read, §§2, 4, 9).
  * Linnik's method follows the *trajectory* of a point under the class [𝔭]^ℤ of one fixed split prime (5 in their normalization). That is a chain of legal norm-5 conjugations.
  * It proves, via the basic lemma (Prop. 2.11: ≪ d^ε pairs with prescribed dot product), Prop. 2.12 and expander large deviations (§9), that trajectories of length ℓ ≍ log d (total norm d^{c}) from **most** starting points visit fixed-scale sets with the correct frequency. This yields Thm 1.4 (most points of H_d(q) lift correctly, q ≤ d^{1/4−ν}).
  * So EMV gives an *almost-every-start, one split prime, norm d^{c}* short-orbit statement, effective and with some fixed c.
  * PARITY §10 gives an *every-start, arbitrary ε, many split primes (12)* statement, ineffective, via rigidity.
  * EMV themselves call the "all solutions" analogue of Thm 1.4 "very difficult". That concerns lifting every residue point, which is a different uniformity, but it shows that "every point" statements are not routine there.
* **Method-level precedents.**
  * Linnik's ergodic method;
  * Ellenberg–Michel–Venkatesh (2013), with entropy and one split prime, for *all* points jointly or *most* trajectories;
  * Einsiedler–Lindenstrauss–Michel–Venkatesh, Annals 173 (2011);
  * Khayutin, Annals 189 (2019), with two split primes, joint;
  * Aka–Einsiedler–Shapira (2016);
  * Lindenstrauss, Annals 163 (2006): Hecke recurrence plus positive entropy forces Haar, which matches §§9.3–9.5.
* **A spectral route gives only ε>1/2 (my estimate, EVIDENCE-level reasoning).** With GRH-strength character bounds |λ_χ| ≪ y^{−1/2+o(1)} for words of total norm p^ε, the pointwise error is about h^{1/2}p^{−ε/2} = p^{1/4−ε/2}. Arbitrary fixed ε>0 therefore seems to need rigidity, as PARITY does.

**Verdict.** I found no prior statement of the uniform "every point, norm ≤p^ε, fixed-scale density" consequence. The searches were web, arXiv and OpenAlex: Venkatesh, EMV, ELMV, Khayutin, Wieser 1801.09012, and Humphries 2211.05890 (sparse subgroups, real quadratic). Coverage is incomplete. The likeliest overlap would be unpublished or folklore "topological rigidity for CM Hecke semigroups". Recommendation: keep "no priority claim" and cite BLMV 2009 and Venkatesh 2010 Thm 7.2 as the closest analogues. An expert in homogeneous dynamics should be asked before any external use.

**6.2 Smith (1993) Questions 5.3–5.6** (S. T. Smith, *Quadratic residues and x³+y³=z³ in models of IE₁ and IE₂*, NDJFL 34 (1993) 420–438, §6; questions verbatim in `data/z66/ie1/smith1993_NDJFL_quadres_fulltext.md` l.556–568).
* **Citation graph (OpenAlex, 2026-12-20).**
  * Smith 1993 (W2134526948) is cited by **2** works: Lemmermeyer's *Reciprocity Laws* (2000) and Jumelet, *Euler's φ-function in the context of IΔ₀* (AML 1995). Neither title addresses Q5.3–5.6. The Jumelet abstract was unavailable.
  * Borrego-Díaz, *Algebraic combinatorics in bounded induction* (APAL 2020/21) cites it (seen via web search) and concerns combinatorial principles.
  * Smith's FLT paper (JPAA 1992) is cited by 7 works, none of which answers 5.5/5.6. They include Glivický–Kala, MLQ 2017 (FLT/Catalan in weak *exponential* arithmetics, a different theory); Preu arXiv 2610.23799 (lcm splittings; irrelevant); and Smith's own papers.
  * Smith 1992 JSL (primes in IE₁) is cited by 3 works, none relevant.
  * Wilmers 1985, post-2005 citations (11): none on FLT or 4th roots.
* **Combined with z66 `data/z66/ie1/lit_ie1.md`** (Nov 8):
  * **No published answer found** to Q5.3 (fourth/2^r-th roots of −1; z110 `QUAD.md` §4);
  * none to Q5.4 (x²+ny²; z110 `ARTIN.md` §4, a fixed-n partial answer);
  * none to Q5.5 (FLT₃ in IE₁; z110 `UNITS.md`);
  * none to Q5.6 (other odd exponents in IE₂; z111 `FREY.md` gives each fixed n>2 already in U ⊂ IE₁, relative to modularity and KL inputs).
* **Caveats.**
  * Google Scholar and ScienceDirect full texts were not accessible (captcha, as in z66).
  * Jeřábek, *Abelian groups and quadratic residues in weak arithmetic* (MLQ 2010) concerns QR and Euler's criterion in bounded arithmetic with WPHP-type axioms, i.e. Q5.1/5.2 in other theories. Not reopened here.
  * The FREY answer's ordinary inputs are now doubly Lean-checked on the FLT side (Anthropic FLT; OpenAI 385 Beal ⟹ FLT), which does not matter for an "ordinary inputs" transfer.
* **Recommendation:** keep "no priority claim" wording. "Priority unchecked" in STATUS l.191 can become "no prior answer found in an OpenAlex citation search (z113 `LIT.md` §6.2); not exhaustive".

## 7. Proposed master-file deltas (for the orchestrator; I did not edit master files)

* **STATUS §0:** add the "Verification event 2" bullet (§0 above).
* **STATUS l.191:** change "priority unchecked" as in §6.2.
* **FRONTIER l.49–50:** add Bushko's 10¹⁹ / Type II report and the anonymous Aug-2026 sieve to 1.8446744065·10¹⁹ (§5; both unrefereed).
* **FRONTIER l.903:** apply row 2.
* **FRONTIER l.1581:** apply rows 7–8 (GEOM §11, MIRROR §16), choosing one convention for Lean-checked ERH.
* **FRONTIER l.2514:** optionally add the row 6′ parenthesis.
* **WAVES (z113 entry):**
  * the 386 event plus the row 1/3/5 upgrades;
  * the Z60 row 6 upgrade;
  * Sutherland's 385 Beal/FLT check (supplements the z108 line).
* **Errata lines** (old notes, by the orchestrator): `Z60_SIGNED.md` §6.3 (row 6) and z111 FREY/JETS/LANDING (rows 1, 3, 5): "> **Erratum (z113):** hypothesis "finite Sha …" now holds rel. Lean-checked openai/math 386 (`notes/z113/LIT.md` §3)."

No refutation or downgrade was found, so there is no D/ISSUE file.

## 8. Replay and limitations

* `uv run --offline --no-project --with sympy python -B scripts/z113_lit_rung.py 172538390619841` reproduces the §5 spot check, in under a minute.
* `uv run --offline --no-project python -B scripts/z113_lit_news.py` prints the catalog totals from the committed index. `--grep 'Straus|Egyptian'` reproduces the §5 ES list. `--fetch DIR` refetches with network; the results will differ later because the sources are live.
* Family 386 facts: `git -C <clone of openai/math> show 25d68c071:lean/docs/386.md`, `…:history.md`, and `lean/ComparatorChallenges/{BSD,ShaFiniteness}.lean`. The Sutherland page is cited by URL (not archived here).
* Limitations:
  * no local Lean kernel replay;
  * no reading of the 386 proofs;
  * Hexagon and GitHub items were triaged by title, README or abstract only;
  * the priority searches are not exhaustive (§6).
