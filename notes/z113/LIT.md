# LIT (z113) — OpenAI family 386 (weak BSD, finite Sha, elliptic RH), an upgrade audit, transfer to B2, the Dec 15–20 screen and the z111 priority checks owed

## 0. Summary block

Result:
* OpenAI's family 386 is Lean-checked by Sutherland: 6 challenges × 8 checks = 48. That is five supplied challenges plus one RH challenge he extracted, which reuses the BSD solution export. It covers weak BSD over ℚ, finite Sha for abelian varieties over number fields, function-field BSD and Tate for divisors, and the elliptic RH.
* No B2 transfer was found (Assessment).
* It removes "finite Sha" or "BSD converse" hypotheses from several repository clauses (§3 rows 1–6, with the exact scopes stated there).
* Three Dedekind-GRH clauses are also upgradable via the family-384 ERH that the repository has already adopted (rows 7–9).
* Externally, an August-2026 census directly overlaps and extends our §1D record for g(p) (§5).

Label: Assessment (literature). The §3 relabels are PROVED relative to the cited Lean-checked statements (as interpreted in §1), classical inputs and the original notes. They are unrefereed, and I did no local kernel replay. Nothing downstream is proved in Lean.

Scope:
* openai/math at `25d68c071b48` and Sutherland's pages as of 2026-12-20 ~15:20 UTC;
* arXiv, Hexagon, GitHub and DataCite metadata for 2026-12-15…20 (z108 `NEWS.md` covered Dec 13–15), plus one older repository found through Bushko;
* priority checks for z111 `PARITY.md` §§9–10 and for the z110/z111 answers to Smith 1993 Q5.3–5.6.

This is not ES and not B2, and it makes no claim about the correctness of the OpenAI manuscripts beyond the kernel-checked statements.

Review:
* Cross-lab RLIT (Astra): REVISE at `a2dd56f49`, report at `fdef04612:data/z113/xreview/REVIEW_LIT.md`.
* All required fixes were applied in this revision; see §9.
* Reviewer-originated mathematics is marked as such (§4.2).

Triage: DATA, plus label upgrades (§3) for orchestrator export, plus a PRIORITY flag against STATUS §1D (§5). No HEADLINE or RECORD.

STATUS delta:
* §0, add after the GRH "Verification event" bullet: "**Verification event 2 (`notes/z113/LIT.md` §1):** weak BSD over ℚ, finiteness of Sha for every abelian variety over a number field, and the elliptic-curve RH are Lean-checked (openai/math 386; Sutherland, 48/48 checks over 6 challenges, 2026-12-20; unrefereed). It removes the finite-Sha / BSD-converse hypotheses listed in §3 there and gives no B2 transfer (§4 there)."
* §1D l.123: after "CERTIFIED: max g=127 on 𝔐-primes ≤5·10¹² …" add "(external, unverified: an anonymous Aug-2026 census, `Attitude-Adjuster/erdos-strauss` es_paper v9, reports max 131 below 10¹³ and 155 below 10¹⁵; `notes/z113/LIT.md` §5)".

**F1–F4 screen (literature note).** None of the imported theorems yields a mechanism. The screens apply only to the §4 transfer question.

| Screen | Application |
|---|---|
| F1 odd squares | The *naive* route "positive rank of a fibre ⟹ an integral ES point" is blind to whether n is a square: the pencils of §4 exist at n=m². RLIT's computation (§4.2) shows positive rank on every smooth integral fibre for every odd n>1, square or not. A specially chosen family whose rank or sign distinguishes primes from squares is **not** excluded by this screen. It would still need a rank → integral-point mechanism. |
| F2 numerator 8 | Same remark: the naive route works identically for 8/p (positive-rank fibres exist; RLIT checked n=131, 241), and 8/p fails there. Sign-sensitive families are not excluded a priori. |
| F3 composite zeros | Same: weak BSD holds for curves attached to composite n. RLIT's examples include n=1969 and n=9. |
| F4 restricted zeros | Used in §3 row 6: weak BSD turns six central L-values at in-𝔐 (★)-zero twists from BSD-dependent into PROVED. The line coefficients still depend on the EVIDENCE-level identification. |

## 1. Family 386: what is proved and what was checked (Priority 1a)

**Release.** openai/math commit `da599f2ce` (2026-12-20 00:51 UTC; merge `25d68c071b4859f800ddbe07a3d51f37830104d2`), `history.md` "December 19, 2026", `lean/docs/386.md`. Four preprints:
* *On the BSD Conjecture for elliptic curves over ℚ* (`main.tex` 62,370 lines), which "proves both inequalities separately";
* *Finiteness of Tate–Shafarevich groups of abelian varieties over number fields*, which uses ERH (family 384) and the "arithmetic lattice estimates" of the symmetric-power paper;
* *The RH for elliptic curves over ℚ and their symmetric powers*;
* *The Tate conjecture for divisors in positive characteristic*.

**Lean scope (my summary of 386.md; not verbatim).**
1. For every E/ℚ, rank E(ℚ) = ord_{s=1} L(E,s).
2. Sha is finite for every abelian variety over every number field. The scope document adds that for each prime p the p-primary Selmer corank equals the MW rank; this is **not a separate comparator target** and follows classically from finite Sha.
3. Every zero of the completed L-function of E/ℚ has real part 1 ("as part of the rank argument").
4. Over global function fields: finite Sha, rank equality and the full BSD leading term (nonzero leading limit with the specified regulator, volume, component and torsion terms; `FunctionFieldBSD.lean`:721–748).
5. Tate for divisors: on smooth **projective** schemes of dimension ≤2 over a finite field, the image of the cycle map equals the geometric-Frobenius fixed subspace/submodule. This holds with ℚ_ℓ and ℤ_ℓ coefficients, for **ℓ different from the characteristic** (`TateDivisorsSurface.lean`:327–346).

I did not audit every auxiliary structure in items 4–5 (for example the existential Picard/cohomology data).

**Explicitly not formalized:**
* RH for Sym^m, m≥2;
* the Tate conjecture in higher dimension or over finitely generated fields;
* the full BSD leading-term formula over ℚ, which `history.md` says "leaves the leading coefficient undetermined in general".

The October paper *Exact BSD Formula from Low Selmer Corank* (family 002) claims the full formula in Selmer corank 0/1. It has **no** Lean scope document and is not part of this check. Combined with 386 it would give the full formula for every E/ℚ of rank ≤1, but only CONDITIONAL on that unverified manuscript.

**Who checked what.** A. V. Sutherland (MIT, "with Claude Code"), <https://math.mit.edu/~drew/openai-bsd/>, last updated 2026-12-20 13:19 UTC: "All 48 checks passed".
* There are five OpenAI comparator challenges:
  * `BSD.lean`;
  * `ShaFiniteness.lean`;
  * `ShaAV.lean`;
  * `FunctionFieldBSD.lean`;
  * `TateDivisorsSurface.lean`, whose two theorems form one challenge.
* Sutherland extracted a sixth: `EllipticRH.lean`, i.e. `OAI.NumberTheory.EllipticRank.arithmetic` with `RankCircuits/Arithmetic.lean` verbatim. It is checked against the **BSD solution export**.
* Each challenge gets 8 checks:
  * the clean challenge export;
  * comparator;
  * con-leche and con-ron `--compare`;
  * the Lean paranoid kernel, nanoda, con-leche and con-ron kernels.

  These are 6×8 checks, not 48 independent kernels.
* Versions:
  * builds and exports used Lean v4.34.1 and Mathlib v4.34.1 (`d13f23b7`);
  * comparator and the extra kernels used Lean v4.36.0;
  * the two `--compare` runs used v4.37.0-rc2.
* Axioms are only `propext`, `Classical.choice` and `Quot.sound`.
* The checks ran on separate fresh AWS machines. The check machines never received proof sources, their network was cut, and challenges were rebuilt from Mathlib source without cache.
* Size: 19,775 modules and 2.27 M code lines.
* Nine BSD modules were precompiled to native code during the *build*. The exported declarations were rechecked by the kernels like any other.
* Comparator agreement with a challenge file does not verify every informal reading of it.

**Statement fidelity (my reading, corrected per RLIT).**
* **Weak BSD.** The statement is: ∃ L meromorphic on ℂ, equal to Mathlib's `WeierstrassCurve.LSeries` on Re s>3/2, with `meromorphicOrderAt L 1 = Module.finrank ℤ E(ℚ)`.
  * Mathlib's L-series is the Euler product over a **minimal model** with the standard bad factors. The statement matches Formal Conjectures' `Millennium/BSD.lean` word for word (Sutherland compared the sources).
  * `meromorphicOrderAt` is the order of the meromorphic **germ**. It is therefore independent of the representative and equals the order of the usual holomorphic continuation (modularity plus uniqueness). Statements about the *value* L(E,1) refer to that continuation, not to an arbitrary representative.
  * `finrank` caveat: `Module.finrank` is 0 by convention when the rank is **infinite**, as well as for actual rank 0 (Mathlib `Finrank.lean`:55–63). It is not 0 for every module that fails to be finitely generated: ℚ over ℤ has rank 1. Classical Mordell–Weil makes the rank finite, so the statement is faithful.
* **Elliptic RH** (`HW.EllipticRH`). Every zero of every Λ with `IsCompletion E L Λ` has Re s=1.
  * `IsCompletion` requires L entire and equal to the Euler product on Re s>3/2, and Λ **entire**.
  * The identity Λ(s)=N^{s/2}(2π)^{−s}Γ(s)L(s) is imposed only on Re s>0, so it is not evaluated at gamma poles. In addition Λ(2−s)=±Λ(s) for some N>0.
  * The universal implication is what was checked. The existence of a completion (by modularity) is also proved in the export (`XL.Modularity.completion`) but is not an independent challenge. With it, the theorem covers all zeros of the classical completion, centred at s=1.
* **Sha.** The local condition is imposed at **all** places. The cohomology is continuous cohomology **with coefficients in the ℤ-module of geometric points** (discrete topology).
  * `ShaAV.lean`:55–61,90–127 defines an abelian variety as a proper, geometrically integral group scheme over Spec k. In characteristic zero this covers the ordinary abelian varieties.
  * The finite-place condition is restriction to the decomposition group, keeping the coefficients A(K̄). That group is the absolute Galois group of the henselization K^h. The comparison H¹(K^h,A) ≅ H¹(K_v,A) is exactly Milne, *Arithmetic Duality Theorems* I, Remark 3.10(a)(ii), for abelian varieties. Alternatively, a smooth torsor with a K_v-point has a K^h-point by approximation.
  * Real places: real closure plus real-closed transfer of torsor solubility. Complex places are trivial.
  * Hence the Lean group is textbook Sha, and nothing is lost. Only the Sha-dependent rows in §3 use this comparison.

**Refereeing.** None. These are preprints plus kernel-checked Lean. Statement-to-paper correspondence is not settled by the checks.

**Local replay.** None. The exports are 0.3–1.2 GB compressed and 2.4–9.3 GB uncompressed, beyond the LANE limits.

**Label convention** (as in z84 `LIT_SCOUT.md` §2 and z99 `LIT_UPDATE.md` §1): "PROVED rel. Lean-checked ⟨theorem⟩ (openai/math 386, Sutherland 2026-12-20; unrefereed)".

## 2. Other drops since ~Dec 12 (Priority 1, context)

* **openai/math, Dec 12 (families 382–384)** was already handled in z99 `LIT_UPDATE.md` §1. Sutherland verified ERH, abc, Schanuel/Leopoldt, Vojta and Zilber–Pink (Dec 12, updated Dec 14). Press (Reuters, Dec 12) is seen only through syndicated snippets and is not used as evidence.
* **Family 385 (Dec 14): Beal ⟹ FLT.**
  * **Sutherland verified the Beal and FLT challenges** (<https://math.mit.edu/~drew/beal/>, updated 2026-12-15 15:21 UTC; commit `d8a83e95f`; "all pass"; the Beal statement matches Formal Conjectures). The Lean proof differs from the paper's and relies on large kernel computations.
  * The verification does **not** cover the EMW/Gaps or spectral-height papers of 385 (`lean/docs/385.md`). So `I:gap` (z108 `POWER.md`) stays CONDITIONAL on an unverified manuscript.
  * WAVES z108 records only "limited independent finite replays"; cite this check at export.
* **Other Lean verification events.**
  * Sernau's shorter Lean proofs of the Alpöge–Anonymous–Claude results (`lsernau/abc-lean`, Dec 18–20).
  * Anthropic's FLT (Sutherland's page <https://math.mit.edu/~drew/flt/>, separate from 385).
* **Navier–Stokes in openai/math.** `CONTENTS.md` family **376** is *Universal computation in forced Navier–Stokes flows*, not a Millennium solution. My earlier statement that no Navier–Stokes family exists was wrong; my grep output was truncated.
* **Other headlines (web, context only, not evidence):**
  * OpenAI's Navier–Stokes blow-up claim (Quanta, 2026-09-08; there is a priority controversy);
  * Yang–Mills *existence* (Nov 2026; no mass gap claimed, per the nLab status note of 2026-11-30);
  * Alpöge–Claude RH/GRH (Nov 20);
  * DeepMind's `formal-papers` (Dec 5);
  * Science's 2026 Breakthrough of the Year (Dec 17).
* **No Erdős–Straus manuscript found** in openai/math at `25d68c071`.
  * Search: `git grep -i -E 'Erd(o|ő)s.{0,3}Straus'` over preprints, CONTENTS and overview. The earlier printed regex lacked `-E`; the run itself used `-E`. The hits were only E. G. Straus in unrelated papers.
  * The nearest is family 025, *Short Egyptian fractions*: O(log log b) distinct unit fractions for every a/b with 1≤a<b.
* **arXiv 2612.28560** (B. Liu): "Two alternative proofs of Artin holomorphy and ERH". The Artin-holomorphy part is not Lean-checked (384's `HeckeArtin.lean` allows poles on the line).

## 3. Upgrade audit (Priority 1b)

**Method.**
* I ran `git grep -n -i -E '\bSha\b|Ш|Tate.Shaf|BSD|Birch|rank.zero|Selmer|Hasse.Weil|elliptic.*(GRH|RH)|Gross.Zagier|Kolyvagin|Tunnell|congruent'` over `notes/`, the root notes and the master files, and read every hit in context. I also swept for `Dedekind GRH|Kummer.*GRH`.
* Rows 1–6 come from 386; rows 7–9 are consistency items for the already adopted 384 ERH.
* Every row is PROVED relative to the external Lean statements as interpreted in §1, classical inputs and the original note. Nothing downstream is checked in Lean.
* The row scopes below follow RLIT's per-row audit (`REVIEW_LIT.md` §2), which I accept.

**Common step for rows 2–4** (per RLIT). Assume Sha[p^∞] is finite.
* Its Tate module then vanishes, so the Kummer inverse limit S = lim Sel_{p^r} is the pro-p completion of A(ℚ).
* The finite p-power torsion of A(ℚ) embeds locally. The local pro-p projection kills the prime-to-p torsion.
* After ⊗ℚ_p, the localization map is the matrix of p-adic logarithms.
* The local log is injective on a small open subgroup of finite index, so its kernel is torsion.
* Hence a non-torsion point has nonzero log, and localization is injective when the MW rank is ≤1.
* In higher rank, ℚ_p-independence of the logs is a genuine extra (Leopoldt-type) condition. Rank alone need not suffice: for a product, the rank can be concentrated on a low-dimensional factor. Family 382's Lean-checked p-adic Schanuel and four-exponentials results concern multiplicative logarithms of algebraic numbers, not abelian logarithms, so they do not supply it.

| # | Location | Current clause | Proposed label text (exact scope) |
|---|---|---|---|
| 1 | `notes/z111/FREY.md` §0, §§2–3 (eq. (1)); STATUS l.191 (last sentence); WAVES l.29 | (1) assumes "the q-primary part of Sha(D/ℚ) finite for some q" | For each fixed ordinary abelian variety D/ℚ, every q-primary part of Sha is finite (Lean-checked ShaAV, 386). Lowering a q^r Selmer class to q multiplies its Sha image by q^{r−1}, so (1) holds for **every** ordinary q. Rigidity "D(ℚ) finite ⟹ D(K)=D(ℚ) in every U-model" is then PROVED rel. FREY §§1–3 inputs and 386. It **still needs D(ℚ) finite**. Only for elliptic D does weak BSD rewrite that as L(D,1)≠0. STATUS l.191: "Fixed abelian varieties of rank zero gain no fraction-field points (finite Sha Lean-checked, 386)". |
| 1′ | FREY §4 and the FLT theorem | KL rank-zero input for A_f | **No label change.** Keep the rank-zero modular quotient input, in particular beyond elliptic dimension: Lean weak BSD covers only elliptic curves. Finite Sha of A_f now has two sources. |
| 2 | `notes/z111/CHAB.md` §0, §1; FRONTIER l.903; WAVES l.30 | Injective Selmer-limit localization ("finite p-primary Sha and log independence suffice") | Only the **localization hypothesis** becomes automatic in MW rank ≤1 (common step). The good-prime/model/embedding conditions and the transversality condition (1) at **every** candidate stay hypotheses of the transverse conclusion. Rationality of candidates is not supplied. In rank ≥2, ℚ_p-independence of the logs remains an extra hypothesis. Proposed FRONTIER l.903 parenthesis: "(localization holds in MW rank ≤1 rel. Lean-checked Sha finiteness, 386; transversality and, in higher rank, log independence remain hypotheses)". No blanket "unconditional CHAB". |
| 3 | `notes/z111/JETS.md` §§0,2; WAVES l.30 | "rank exactly one **and finite p-primary Sha** …" | Drop the Sha clause. What remains: a curve of genus ≥2 with a rational basepoint, Jacobian of rank exactly one, and a prime/embedding as in CHAB §1. The conclusion is ≤3 points per p-adic specialization fibre, not equality with the rational points. PROVED rel. CHAB/FREY inputs and 386. |
| 4 | `notes/z111/SECANT.md` §§0–2; FRONTIER l.902–904 | localization injective with image of dimension r<g; finite Sha plus log independence suffice | Keep p>(4g)^g, the same geometric data and r<g. Finite Sha is now PROVED (386). For 2≤r<g, log independence is retained as a hypothesis. Rank ≤1 removes only the localization issue. |
| 5 | `notes/z111/LANDING.md` §§0–1,3 | "when E(ℚ) **and Sha(E/ℚ)[2^∞]** are finite" | Drop Sha[2^∞] finiteness, also from the compatible landing statement under §1's Galois/sheet hypotheses. Keep k(b²−k)≠0, finite E(ℚ) in §3, and the all-squares context. §2's #Sel₂=4 is **not** automatic. For each fixed ordinary E, "E(ℚ) finite" is now effectively decidable (and equals L(E,1)≠0), but this is **not** a uniform statement about moving twists. |
| 6 | `Z60_SIGNED.md` §6.3, §7.3 F4 row; `Z59_WALDS.md` W4(a),(d); frozen `Z60_SUMMARY.md` l.216 (no edit) | nonvanishing at certified rank-0 twists "on numerical / BSD-dependent evidence" | **Six central L-values** become PROVED: L(G_φ⊗χ_p,1)≠0 in classical normalization. Explicitly, the twists are E₂₁₀⊗χ_{−84p} (χ₂₁ line) at p=102001, 1724209, 8813281 and E₁₀₅⊗χ_{−420p} (χ₁₀₅ line) at p=712321, 5212561, 8813281. Inputs: pari `ellrank` upper bound 0 (`data/z60/signed/zeros_rank_420.txt` l.7–18; RLIT reproduced all 18 intervals independently with PARI 2.17.2/cypari2, upper bound 0 at effort 0) and Lean-checked **weak BSD** (rank 0 ⟹ ord 0; the input is not finite Sha). This upgrades only the L-values. A nonzero coefficient of a specified eigencomponent additionally needs (W4(a)) a nonzero coefficient at a squarefree anchor in the same local square class. The identification of that component with the computed survivor line remains **EVIDENCE** (Z59_WALDS). So "neither L=420 line is prime-valid" stays EVIDENCE, now without BSD dependence. The `[0,2]` entries (χ₁₀₅ at 1724209, 1726201) are decidable in principle but unresolved. Old note: the orchestrator should add an erratum line. |
| 6′ | `Z60_SIGNED.md` §5 item 3 (l.319–333); FRONTIER l.797, 2514–2515 | (𝒟_N): ∀p∈𝒞₁(2N), p>P₀, ∃ exceptional φ with L(½,G_φ⊗χ_p)≠0 | Term by term, for **rational** weight-two newforms of trivial character and the indicated quadratic twists (via the modular elliptic curve; unitary ½ = classical 1), weak BSD gives L≠0 ⟺ MW rank 0. The whole disjunction may be rephrased as "∃ φ: rank 0" **only if every alternative φ is rational**; otherwise restrict it explicitly. Keep the quantifiers and the dictionary/full-span/W=0 hypotheses that relate (𝒟_N) to the proxy. This is a reformulation, not progress (§4 item 6). |
| 7 | `notes/z108/GEOM.md` §0, §11 (l.255, 270–274); FRONTIER l.1581; WAVES l.71 | "§11 supply … CONDITIONAL on Dedekind GRH for the Kummer fields" | Upgrade **only the diverging-delay supply** to PROVED rel. Lean-checked Dedekind ERH (384; z99 §1; unrefereed), classical continuation, Chebotarev, BT and Mertens. Not the truncated-Vojta fixed-delay assertion. Justification (RLIT-checked): the GRH prime ideal theorem with uniform error, each split prime contributing [K:ℚ] ideals, and normalized log discriminant ≪ log(br) for K=ℚ(ζ_r,b^{1/r}). The repository already uses this convention at FRONTIER l.484, 596, 605, 1269, 1361. |
| 8 | `notes/z111/MIRROR.md` Result E, §§14–17 (esp. l.409–413); FRONTIER l.1581; **WAVES l.36** | CONDITIONAL on Dedekind GRH for L_r | As row 7: only the complete-splitting tail needs ERH. Keep the two local conclusions separate. |
| 9 | `notes/z110/CONTACT.md` l.233 (alternative seed proof) | "relative to Kummer-field GRH as in GEOM §11" | As row 7, applied separately to both bases p and ℓ. This does not remove Dickson or Vojta elsewhere. |

**Export map.** Besides §7:
* STATUS l.191 (FREY);
* FRONTIER l.902–904 (z111 U-model items);
* WAVES l.29–30, 36, 71.

A dated z113 update line can separate the old wave dependencies from the current ones. Frozen summaries are unchanged.

**Checked and unchanged:**
* **"r=17 Mordell point programme"** (`notes/z76/PROOF_LIFT.md`, `z77/R17_F3.md`, `z78/R17_PUSH.md`, `z79/R17_ALLDEPTH.md`, `z80/R17_CRUSH.md`). These "sterile Mordell points" are points of Mordell's ES identities, not points on Mordell curves. There is no rank, Sha or BSD input.
* **z90 `BRIDGE.md` §§20–22, 27–29.** Root-number parity plus weak BSD extends the congruent triangles to every squarefree D≡5,6,7 (mod 8). It does **not** extend the marked branch, the rank-one control, or the pair in (27.1) for new q. The retirement in §29 stands.
* **z108 `ENERGY.md`.** The point on y²=x³−2 is explicit; no change.
* **"Elliptic windows"** (z78 `IE1_UNITS.md`). No BSD or Sha hypothesis.
* **`paper/` drafts.** No BSD, Sha or Selmer clauses, so 386 changes nothing there. The GRH mentions are **not** all barrier statements: `paper/espaper.tex`:4676, `paper/es-omega-note.tex`:198,1567 and `paper/sieve-limits-note.tex`:3444 contain GRH-conditional remarks. Whether those already reflect the z84 Dirichlet-GRH event is outside this note.

## 4. Transfer assessment: do the 386 theorems reach B2? (Priority 1c)

**Verdict: no transfer found (Assessment).** This is not an impossibility theorem. The root cause is the same as for the Dirichlet GRH (z84) and Dedekind ERH (z99) events: none of these inputs controls which divisors one prescribed integer has.

**1. Rational points are free; ES asks for integral positive points.**
* 4/n = 1/x+1/y+1/z is the plane u+v+w=4/n in reciprocal coordinates, so the ES surface is ℚ-rational and its rational points are dense.
* BSD, Sha and the elliptic RH control ranks of rational points on abelian varieties. They do not address integrality, positivity, or the divisors of a prescribed integer.
* Genus-one fibrations exist. Examples: plane sections through a line meeting the surface in three points, and the figshare 35443753 pencil `ab(a+b−t)=a+b+n`, which is a rational elliptic surface as claimed there.
* A positive-rank fibre adds rational points, which were never missing. Integral points on a fixed fibre are finite (Siegel) and are governed by Baker-type methods.
* This matches ES_CONNECTIONS_TODO Z0468, Z2574 and Z2089. 386 changes only their "under BSD/parity" clauses.

**2. Reviewer-originated check (RLIT, `REVIEW_LIT.md` §3.2; reproduced here as attributed, *not* reviewed or verified by me).** On that pencil with n in place of p:
* Put s=a+b, X+4=−4(n+t)/(s−t), Y=(X+4)(a−b). This gives Y²=X³+(t²+8)X²+(16−8nt)X+16n².
* For odd n>1, integral t and a nonsingular model, the point Q=(0,4n) has X(2Q)=4/n²−4t/n−8. That is nonintegral at an odd prime dividing n, so 2Q lies in the torsion-free formal group there, and Q has infinite order.
* So **every** smooth integral fibre has positive rank, fibre by fibre, even without 386.
* Yet an integral hit with s−t=hC needs (ab−1)hC=n+t, X=−4ab.
* For (n,t,h) = (9,7,4), (1969,7,4), (102001,7,4), (131,5,8) and (241,7,8), RLIT found nonzero discriminant and infinite order. It found no positive habC−a−b=n even without fixing t. Search: 1≤a≤n, 1≤b≤(n+a)/(ha−1), testing hab | n+a+b.
* These illustrate F1–F4 for the positive-rank route. They are not failures of unrestricted ES at 4.

**3. Weak BSD gives existence of rank, not points of controlled size.**
* For ord ≥2 we now know the rank but get no point and no height. I withdraw my earlier unsupported general Heegner-height statement.
* Finite Sha makes points and MW bases effectively *enumerable* (§4.5), which is a different matter.
* B2 needs one specific integer, determined by p and the slice, to have a divisor in a residue class whose modulus is part of the solution.
* **Selmer side, corrected.** My earlier claim that "finite Sha says these Selmer elements come from rational points" was **false**. There is an exact sequence 0→E(ℚ)/2→Sel₂→Sha[2]→0, and a finite Sha[2] need not be zero.
  * In the row 6 data itself, at every one of the six rank-0 twists, `ellrank`'s third output (dimension of Sha[2]/2Sha[4]) is 2 (first curve) or 4 (second), per RLIT.
  * Only Selmer classes compatible up the whole 2-power tower give MW-completion classes.
  * A full two-descent image is a tuple of squareclasses, which can be supported at other bad primes too, not literally single divisors of tn+1.
  * A representative may encode an actual divisor, but nothing here controls its residue class modulo a solution-dependent modulus.
  * RLIT's illustration of the sign/subgroup gap: at p=3153419441929, k=27, the divisor residues of px are exactly {1,2,7,14,17}. The residue 2 generates the units, but no two of these residues sum to 0 (`z81/GAP_ES`:131).
* I also withdraw the earlier "strongest possible import" phrasing.

**4. Elliptic RH.**
* By itself it gives explicit-formula control of the **first** trace sum Σ a_ℓ(E) and analytic-rank bounds (≪ log N/log log N).
* By itself it does **not** give the higher moments or RH for the higher symmetric-power lifts. RH for Sym^m, m≥2, is claimed only in the 386 paper and is not formalized. (Effective non-CM Sato–Tate already exists **unconditionally** via symmetric-power automorphy: Thorner, arXiv:2002.10450, Thm 1.1. It is independent of 386.)
* Nor does it give Murty–Murty–Saradha-type Lang–Trotter bounds. Those use Chebotarev in division fields, available rel. Dedekind ERH (384), not from elliptic RH.
* All of these are statements over many primes ℓ for a fixed E. B2 concerns the divisors of one integer.
* Function-field BSD/Tate gives no lift from finite characteristic to an integral positive point.

**5. Decidability.** Sha finiteness makes Manin's rank-and-generator algorithm terminate for every E/ℚ. Integral points on any given elliptic curve become effectively computable via elliptic logarithms. ES(p) is already decidable by a finite search, so this adds nothing for B2.

**6. Automorphic proxy route (Z59_WALDS / Z60_SIGNED).**
* For rational alternatives, weak BSD turns (𝒟_N) into a rank-zero disjunction (§3 row 6′).
* Even a theorem "∀ large p∈𝒞₁ ∃ exceptional twist of rank 0" would give ES only together with an independent **validity argument** for the proxy (Z60 §5 item 4). That need not be a certificate-sum identity, but none is known.
* Vanishing of the central value at the anchor does not by itself make all square coefficients vanish. One must use the actual T1 kernel, the good-square Hecke recurrences and the dictionary where applicable.
* I also withdraw my earlier claim that local sameness at ℓ|210 for p∈𝔐 bounds Selmer: the new local condition at p changes the global Selmer group.
* Empirically (Assessment), the Z60 §6.3 table shows proven rank 2 at 6/9 (χ₂₁) and 4/9 (χ₁₀₅) of the screened in-𝔐 (★)-zero primes.
* Neither the rank-zero disjunction nor validity is supplied. Lead retired.

**7. What might count (not exhaustive).** One candidate would be an elliptic or abelian object whose **integral** points over a ring depending on p correspond to ES solutions, with a mechanism from rank or sign to integral points. A specially chosen family whose sign distinguishes primes from squares (contrast §0 F1/F2) is not excluded by these screens. None is known, and 386 does not supply one.

## 5. Literature screen 2026-12-15 … 12-20 (Priority 2)

**Engine.** `scripts/z113_lit_news.py` writes `data/z113/lit/index.tsv` and `sources.tsv`.
* The index holds 3,269 distinct (catalog,id) pairs: arXiv 513, Hexagon 2,698, GitHub 34, DataCite 24. These are not 3,269 distinct papers.
* `sources.tsv` has 52 source entries with URLs and SHA-256 of the raw responses. The raw cache is in D/LIT-scratch/cache and is not committed.
* Queries:
  * arXiv: math.{NT,CO,AG,LO,GM,HO} submitted Dec 15–20, plus 13 keyword queries;
  * Hexagon: works API back to Dec 14;
  * GitHub: repo search;
  * DataCite: title search.
* `--fetch` is live, not a frozen replay, and not every path filters the upper date.
* The August repository below was found as a secondary lead through Bushko. `--grep` cannot reproduce it.

Everything below is as stated by the authors: unrefereed, and not audited unless marked.

**ES-specific; priority and novelty flags against STATUS §1.**
* **Bushko**: Zenodo concept 10.5281/zenodo.25268224, v1.1 paper 25268225 (Dec 18); README `tonal-architect/erdos-straus-1e19` at `01825367e`.
  * Theorem 1: ES for 2≤n≤10¹⁹.
  * Theorem 2: every prime p<10¹⁹ has a Type II solution, exactly p|y,z and p∤x (Prop. 9; p=2 handled separately). This is ET's Type II (FRONTIER l.55).
  * Checking: two machines fully agree on the all-types chunk counts and survivor sets. For Type II, both covered the range through 10¹⁸, with a stratified ≈10% cross-check above. These are not two independent full implementations.
  * **Comparison with our results (corrected).**
    * Internally, existence N_II(n)≥1 is CERTIFIED on all odd nonsquares to 2·10¹⁰ except 4545 (STATUS l.166–168), plus stronger tests on other ranges. FRONTIER l.50 is a separate count comparison for f_I and f_II.
    * The external report extends the *prime existence* range: (MS-II) at 𝔐-primes and CONV-II at primes are reported through 10¹⁹. It does not extend the composite census, the counts, or the restricted-window tests.
    * Bushko §6.2 reports least Type I/II shifts on p≡1 (24) below 10¹¹ (one program, one machine; maxima 151/179; cites P. Baudiš). §6.5 is heuristic. Both are relevant to the §1D first-window work but are not proved asymptotics.
  * **Flag for FRONTIER l.49–50:** add "Bushko (Zenodo 25268224, unrefereed) reports ES to 10¹⁹ and Type II at every prime <10¹⁹".
  * Bushko §6.2 repeats the wrong 111 "first holder" (see the next item).
* **`Attitude-Adjuster/erdos-strauss`** (anonymous): created 2026-08-08, last push 2026-08-29; README and es_paper.pdf v9 at `22dc4b3c2`; `data/c15/{MERGED,ANALYSIS}.txt`.
  * **(i) Verification sieve** over exactly [255,255, 18,446,744,065,119,614,976), with smaller ranges checked separately. It uses a certified wheel (2,308 classes mod 2,042,040), 3,745 covering-identity filters, deterministic Miller–Rabin, a rung search and a fallback.
  * **(ii) Census of all hard-class primes <10¹⁵** (932,642,160,749 primes). For each rung r<p, with A=(p+r)/4 and N=pA, the test asks for a divisor d|N² with d≡−N (mod r). Equivalently (ry−N)(rz−N)=N², the same opposite-divisor-pair test as z80 `EXTREME` §7.
    * So their r is our k=4x−p. It should not be identified with ET's e for both solution types.
    * **Their first-success depth D(p) is exactly our g(p) = 4x_min − p** (STATUS §1D l.123, z80 `EXTREME` §7), on the same six classes 𝔐.
  * **PRIORITY (direct overlap with STATUS §1D).**
    * Their Table 1 reports max g = **131 below 10¹³** and **155 below 10¹⁵** (at p=172,538,390,619,841).
    * This predates and extends our internal CERTIFIED **max g=127 on 𝔐-primes ≤5·10¹²** (at 3,153,419,441,929).
    * Cite it as **external, unverified priority**. Keep our CERTIFIED label and range as they are; this is not a new certification.
  * **Spot checks.** `scripts/z113_lit_rung.py` (SymPy; prints isprime and p mod 840) gives:
    * 3,153,419,441,929 → 127;
    * 6,367,024,012,441 → 131;
    * 172,538,390,619,841 → 155;
    * the tie pairs below.

    All are prime and in 𝔐, and each has an explicit triple checked by `Fraction`. RLIT independently confirmed the same values with PARI. This is not a full-range certification.
  * **External errors (do not copy).**
    * Table 1's "first record holder" is wrong at 59 and at 111, if it means the least prime: 118,801 < 806,521 both have g=59, and 119,945,383,009 < 654,730,707,409 both have g=111. Confirmed by my script and by RLIT; also OEIS A400619 and `EXTREME`:130–135.
    * The README's failed-rung total 557,964,077,963 differs from the paper and histogram value 557,964,077,974.
    * Neither error disproves their maximum.
  * **Certificate tiers.** J (Jacobi symbol), RC (other real character), S (outside the support subgroup), R (none of these certificates). These overlap our z81 genus/subgroup/budget work.
    * R does **not** mean that every possible local explanation is excluded.
    * Their Prop. 4.11 / Cor. 4.12 constrain the admissible S rungs below the cutoff; they are not a theorem that all S rungs equal 51.
    * They test one target, not the PC/FC windows, so nothing supersedes STATUS l.177–179.
    * The README makes `--emit-residual` optional and publishes 585,677 selected certificates, not a list of the ~4.59·10⁹ residual rungs.
  * **Recommendation:** add a STATUS §1D pointer as in §0 and a FRONTIER l.49–50 note on the sieve. Any novelty wording about failed-slice certificate classes, or about g records, must cite this repository.
* **Zenodo 25137343** (Dec 16): E(X) ≪ X exp(−c(log X)^{2/3}(log log X)^{1/3}). Weaker than our 3/4 (STATUS §1A), so no priority issue.
* **Zenodo 25431389/25431390** (taşarsu, Dec 19, AI-assisted): a conjecture on the least admissible parameter d with d|4b+1, b|x². It is not the same statistic as our log² count and is not a consequence of it.
  * Reviewer observation (RLIT, not reviewed): for p∤d and 4x≡p mod d, it matches Bushko's Type I shift test via b=x d₂/d₁ with d₁,d₂|x.
  * No priority conflict.
* **Zenodo 25270345** (Mohamed, Dec 16, Lean): a gap inequality in the parametrization A+B=CQ, 4ABD=pQ+1. Elementary. Not audited.
* **figshare 35443753 / `yuan100830-hue/Erdos-Straus-Elliptic-Surface-V15`** (Dec 20): the elliptic pencil of §4.1–4.2.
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
* **Hexagon 2612.02595**: a Tunnell-type criterion for y²=x³−16p, p≡23 (36). Its implication "rank ≥2" requires **p | a_{(5p−1)/6}** together with BSD, or finite Sha[ℓ^∞] for some ℓ≡1 (mod 3). Rel. Lean 386 this holds for those p satisfying that divisibility, not for all p≡23 (36). The paper itself remains an unverified input. Context only.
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

*Statement (corrected per RLIT; `z111/PARITY`:282–296, 369–407, 411–415).*
* Fix ε, δ, M₀, a real cap Ω and a modulus m **first**. Then there exist M₁ and p₀ such that the following holds for every prime p>p₀, p≡1 (8), satisfying the split-prime lower bound (12) **only in the finite range M₀≤M≤M₁** (counting split q≡1 (4)).
* The quantifiers run in this order: for each triple v₀ of norm p, and **for every** compatible residue pattern mod m of the **same type and odd position** (with compatible local points), **there exists** an integral quaternion B of norm ≤p^ε with NB≡1 (4) that conjugates v₀ into that pattern with v/√p∈Ω.
* The supply need not grow with p in this finite consequence.
* In the proof (§9.5), shearing yields an open unipotent orbit piece, and then (§9.6) a full orbit inside a closed set. It is not a claim that the measure or the whole set is unipotent-invariant at that step. The result is ineffective.

*CM language is an analogy only.* In EMV (Props. 2.3, 3.5) the raw triples are not a torsor. Even modulo SO₃(ℤ), the stabilizer at p≡1 (8) has order 2, generated by the prime over 2. The torsor is the double cover of their §3. Ideal actions modulo rotations do not literally preserve the extra data (type, odd position).

*Comparisons:*
* **Bourgain–Lindenstrauss–Michel–Venkatesh**, *Some effective results for ×a×b*, ETDS 29 (2009), doi:10.1017/S0143385708000898 (EPFL preprint read; RLIT checked the published pp.1706–07).
  * Thm 1.4 is a **one-sided** entropy bound for a test function after a multiplier is chosen.
  * Hypotheses throughout: a,b>1 multiplicatively independent integers, (N,ab)=1, N≥N₀(a,b).
  * Cor. 1.6: for any S ⊂ N⁻¹ℤ/ℤ with |S|>N^ρ (invariance not needed), **for each interval J** there is some m=aˢbᵗ<N with |mS∩J|/|S| ≥ ρ|J| − O(log log log N/log log N). The **union** {ms} is quantitatively (log N)^{−κ₂ρ/100}-dense, i.e. δ(N)-dense with δ(N)→0. A finite set cannot be dense in the topological sense. This is not equidistribution under one multiplier.
  * **Thm 1.10 already treats every single rational start** u/N, (u,N)=(ab,N)=1, with 0<k,l<3 log N for aᵏbˡ (same hypotheses on a,b,N), giving quantitative δ(N)-density. This is the closest statement-level predecessor and should be cited.
  * Differences from PARITY §10:
    * the multiplier budget is a fixed power of N, not an arbitrary ε. The start 1/N stays near 0 under multipliers ≤N^ε with ε<1;
    * the setting is the circle with two generators, versus integral sphere points with many split primes.
  * I withdraw my earlier claim that polylogarithmic orbit size rules out density.
* **Ellenberg–Michel–Venkatesh**, *Linnik's ergodic method …* (IAS preprint `gg.pdf`).
  * Thm 1.4 concerns **most residues** in H_d(q), with (q,30)=1 and q≤d^{1/4−ν}, under splitting of 5.
  * A "most starting points, fixed test" frequency for trajectories of the fixed split prime is a **proof-level** comparison, via Props. 2.12, 2.14 and (2.4)–(2.7). It is not that theorem's statement.
  * Their (1.1) uses Siegel, so the result is not effective as attributed. The real Hecke tree of §2.16 is not the legal integral trajectory.
* **Venkatesh**, *Sparse equidistribution problems…*, Annals 172 (2010), Thm 7.2 (pp.1042–43). It states convergence of projected **subgroup Haar** measures with m_i = o(min(N(d_i)^{δ₁(1/2−α)}, wt(E_i,δ₁)^{1/2})). A translated-coset variant needs the character argument, not the literal statement. It is not about all small-norm words.
* **Method-level precedents:**
  * Linnik's ergodic method;
  * EMV 2013;
  * Einsiedler–Lindenstrauss–Michel–Venkatesh, Annals 173 (2011);
  * Khayutin, Annals 189 (2019);
  * Aka–Einsiedler–Shapira (2016);
  * Lindenstrauss, Annals 163 (2006): Hecke recurrence plus positive entropy.
* **Heuristic only.** One Cauchy–Schwarz spectral bound with GRH-strength character sums loses about h^{1/2}, which suggests ε>1/2 for that argument. This is a heuristic loss for one bound, not a limit of spectral methods.

*Verdict.*
* A bounded search found **no exact predecessor** of the §10 statement: web, arXiv and OpenAlex checks of sparse-Heegner, Linnik-trajectory and rational-orbit literature, plus RLIT's independent OpenAlex checks.
* No novelty is inferred. Keep "no priority claim".
* Cite BLMV Thm 1.10 / Cor. 1.6, EMV and Venkatesh Thm 7.2 as the closest analogues.
* Ask an expert in homogeneous dynamics before any external use.

**6.2 Smith (1993) Questions 5.3–5.6** (S. T. Smith, *Quadratic residues and x³+y³=z³ in models of IE₁ and IE₂*, NDJFL 34 (1993) 420–438, §6).
* The questions are read from an **OCR** transcription, `data/z66/ie1/smith1993_NDJFL_quadres_fulltext.md`:556–568, not a verbatim text.
* Repository answers:
  * Keep z110 `QUAD`:75's caveat that the OCR of the general Q5.3 (2^r versus n−1) is garbled. QUAD answers the explicit **fourth-root** case for m≡5 (8), and the fixed-r case.
  * `ARTIN` §4 is a partial answer to Q5.4, for fixed n.
  * `UNITS` §§3–5 addresses exponent 3 (Q5.5).
  * `FREY` covers **each fixed** exponent n>2 (Q5.6, already in U), not one variable-exponent formula.
* **Citation search (OpenAlex, 2026-12-20).**
  * `W2134526948` (Smith 1993): two linked records, Lemmermeyer's *Reciprocity Laws* chapter and Jumelet, *Euler's φ-function in the context of IΔ₀* (AML 1995).
    * Jumelet's full text (RLIT: Utrecht repository) discusses n | φ(xⁿ−1) for small fixed n and cites Smith for n=2,3,4. It does not answer these questions.
  * Borrego-Díaz, *Algebraic combinatorics in bounded induction* (APAL 2020/21), also cites Smith 1993 (confirmed by RLIT via Crossref references, although absent from the OpenAlex graph).
  * `W1981902830` (Smith 1992, FLT in GCD domains): seven citing records, none answering Q5.5/5.6. They include Glivický–Kala (MLQ 2017, weak *exponential* arithmetics) and Preu (arXiv 2610.23799, unrelated).
  * `W2152324692` (Smith 1992, JSL): three citing records, none relevant.
  * Wilmers (1985): RLIT's post-2006 query returns 25 records including duplicates. I withdraw my earlier count of 11, which used a different filter and subset. I screened only titles from my own subset.
* **Verdict:** no prior answer to Q5.3–5.6 was located. The search is not exhaustive: Google Scholar and ScienceDirect were inaccessible. Jeřábek (MLQ 2010) concerns QR in other theories and was not reopened.
* **Recommendation:** at STATUS l.191, change "priority unchecked" to "no prior answer to Smith 1993 Q5.3–5.6 located in a limited citation search (`notes/z113/LIT.md` §6.2)". Limit this wording to those four questions, not to every theorem in that bullet. No priority claim.

## 7. Proposed master-file deltas (for the orchestrator; I did not edit master files)

* **STATUS §0:** add the "Verification event 2" bullet (§0).
* **STATUS §1D l.123:** add the external Attitude-Adjuster pointer (§0, §5). Retain the CERTIFIED 127.
* **STATUS l.191:**
  * last sentence as in row 1;
  * Smith wording as in §6.2.
* **FRONTIER l.49–50:** Bushko (10¹⁹, Type II at every prime <10¹⁹) and the Aug-2026 sieve over [255255, 1.8446744065·10¹⁹), both external and unrefereed.
* **FRONTIER l.902–904, l.903:** rows 2–4. Localization holds in rank ≤1; transversality and higher-rank log independence remain hypotheses.
* **FRONTIER l.1581:** rows 7–8. Upgrade only the diverging-delay supply and the complete-splitting tail.
* **FRONTIER l.797, 2514–2515:** optional row 6′ parenthesis, restricted to rational alternatives.
* **WAVES (z113 entry, dated update):**
  * the 386 event;
  * rows 1, 3, 5 (WAVES l.29–30), row 8 (l.36) and row 7 (l.71);
  * Z60 row 6 (six L-values);
  * Sutherland's 385 Beal/FLT check;
  * the §1D external-priority flag.
* **Errata lines** (old notes, by the orchestrator):
  * `Z60_SIGNED.md` §6.3: "> **Erratum (z113):** the six central L-values at the certified rank-0 twists are PROVED rel. Lean-checked weak BSD (openai/math 386); the line identification remains EVIDENCE (`notes/z113/LIT.md` §3 row 6)."
  * z111 FREY, JETS and LANDING: "> **Erratum (z113):** the finite-Sha hypothesis now holds rel. Lean-checked openai/math 386 (`notes/z113/LIT.md` §3)."

No refutation or downgrade of a campaign certificate was found. The §1D external overlap is a priority flag, raised by RLIT in D/ISSUE-RLIT.

## 8. Replay and limitations

* `uv run --offline --no-project --with sympy python -B scripts/z113_lit_rung.py 172538390619841` reproduces the §5 spot check (and accepts more primes, e.g. `118801 806521 119945383009 654730707409 3153419441929 6367024012441`), in about a minute. It prints isprime and p mod 840; the search itself assumes the input is prime.
* `uv run --offline --no-project python -B scripts/z113_lit_news.py` prints the catalog totals from the committed index. `--grep 'Straus|Egyptian'` reproduces the §5 ES list (the index has 3,269 distinct (catalog,id) pairs; secondary leads like the August repository are not in it). `--fetch DIR` refetches with network; the results will differ later because the sources are live.
* Family 386 facts: `git -C <clone of openai/math> show 25d68c071:lean/docs/386.md`, `…:history.md`, and `lean/ComparatorChallenges/{BSD,ShaFiniteness}.lean`. The Sutherland page is cited by URL (not archived here).
* Limitations:
  * no local Lean kernel replay;
  * no reading of the 386 proofs;
  * no full replay of any external census;
  * Hexagon and GitHub items were triaged by title, README or abstract only;
  * the priority searches are not exhaustive (§6).

## 9. Revision after RLIT (REVISE at `a2dd56f49`)

Every required fix in `REVIEW_LIT.md`, D/LIT.review and D/ISSUE-RLIT is applied.
* §0: corrected the check inventory and narrowed the F1/F2 wording. Added the §1D priority flag and its STATUS delta.
* §1: versions; check inventory (6×8, extracted RH on the BSD export); meromorphic germ; `finrank` = 0 for infinite rank (as well as for actual rank 0), not for every non-finitely-generated module; Λ entire with the product formula on Re s>0; Sha coefficients and the Milne ADT I Rem. 3.10(a)(ii) comparison; the corank claim is not a comparator target; Tate projective, ℓ ≠ char; "summary, not verbatim".
* §2: family 376 (forced Navier–Stokes) exists, and my earlier claim was wrong; `-E` regex; family 025 for 1≤a<b; 385 scope is Beal/FLT only.
* §3: exact per-row scopes:
  * CHAB transversality and log independence retained;
  * LANDING §2 #Sel₂ not automatic, no uniformity in moving twists;
  * row 6 limited to six central L-values (W4(a) anchor; identification EVIDENCE; input is weak BSD);
  * row 6′ restricted to rational alternatives;
  * rows 7–9 supply/tail only, with WAVES l.36 added;
  * export map STATUS:191, FRONTIER:902–904, WAVES:29–30, 36, 71;
  * BRIDGE scope;
  * `paper/` GRH remarks are not all barriers.
* §4: withdrew "finite Sha lifts every Sel₂ class" (Sha[2] ≠ 0 in the row 6 data) and "strongest possible". Deleted the Heegner-height claim. Corrected the elliptic-RH consequences (Sym^m RH and division-field Chebotarev are separate inputs). Validity argument, not identity. Withdrew the local-Selmer claim at ℓ|210. Included RLIT's pencil remark as attributed and unverified.
* §5: direct overlap D(p)=g(p) with STATUS §1D (external 131 <10¹³ and 155 <10¹⁵ versus our CERTIFIED 127 ≤5·10¹²), cited as external unverified priority. Recorded their first-holder errors at 59 and 111 (confirmed with my engine) and the README total discrepancy. Corrected the Bushko comparison with STATUS l.166–168. Fixed the Taşarsu and Hexagon 2612.02595 statements. Corrected the index counts.
* §6: PARITY §10 restated (finite supply range, type and odd position, NB≡1 (4), orbit piece). EMV: not a torsor, Thm 1.4 about residues, not effective. BLMV: Cor. 1.6 corrected, **Thm 1.10 (single rational start) cited**, my orbit-size claim withdrawn. Venkatesh: subgroup Haar measures. Smith: OCR caveat, per-question scope, corrected OpenAlex counts (Wilmers 25, not 11), Borrego-Díaz and Jumelet facts.

**Disagreements.** None of substance.

**Second RLIT pass (ACCEPT-WITH-FIXES at `ababf60f3`, report `600f4bfc8` §7).**
* Row 6 twist notation.
* Row 6′ cross-reference.
* Elliptic-RH wording, citing Thorner's unconditional effective Sato–Tate.
* finrank wording.
* PARITY quantifier order.
* BLMV hypotheses and quantitative density.
