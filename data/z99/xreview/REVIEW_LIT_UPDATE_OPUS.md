# Hostile cross-lab review: `notes/z99/LIT_UPDATE.md` at 482bd9607 (+ index/script 96ede3623)

Reviewer: Claude Opus 5.5 (side agent, worktree 0020). Review only; no master edits, nothing originated.
`ENDPOINT.md` was not re-reviewed, as instructed. Raw cache `/tmp/eslit99` was read-only. No downloaded code was executed.
The only code I ran was the repo script `scripts/z99_lit.py`, on an extracted copy of 482bd9607, plus my own checker for the §4 numbers. I wrote that checker myself; it uses sympy and numpy and was run under uv with ulimit and timeout.

## Verdict

**ACCEPT with minor wording fixes (none blocking).**
* I found no instance of "ES proved", whether claimed or implied. Every external result is scoped as stated, and the §0 label (Assessment + DATA) is appropriate.
* The one PROVED item (§4 rank inequality) is correct.
* The relabel proposals for downstream conditional results match the exact checked Lean statements.
* The test calculations reproduce.

## 1. Retrieval, index and script (verified exactly)

* **Script output.** `uv run --offline --no-project python scripts/z99_lit.py` on the 482bd9607 tree gives:
  * arXiv 1356 (NT 214, CO 472, AG 204, LO 65, DS 156, RT 96, GR 102, CA 84, FA 184);
  * arXiv-update-only 9; Hexagon 1581; AIM 50; MathDiscoveries 125; GitHub 93 (16 `ghrepo` + 77 `githubgold`).

  All of these match §7.
* **Hexagon.** Re-walking `hex0..37.json` gives 3712 distinct IDs (`has_more=false`, total 3712). Of these, 1581 have max(publishedAt, versionCreatedAt) ≥ 2026-12-03, and 17 of those are withdrawn. This matches §7.
* **arXiv.** The NT/CO/AG `totalResults` equal the entry counts. The latest arXiv `updated` date in the index is 2026-12-10, matching "latest returned submission Dec 10". All cited 2612.* arXiv IDs carry stamps of Dec 3–10, so they fall inside the window.
* **Digests.** All 108 SHA-256 rows of `sources.tsv` match a file in `/tmp/eslit99` (0 unmatched).
* **Script caveats.** These are already disclosed in the note: `--grep` is a title/description filter, and `--index` needs the uncommitted cache. Neither is a defect.

## 2. Verification reports and Lean challenges (primary text read)

* **Schanuel (MIT page, 22:01 UTC).**
  * Nine rows pass and 14/14 theorems use the standard axioms.
  * The whole-closure `leanchecker --fresh` row reads "running". The fresh lean4lean replay passes.
  * The bundled v4.36 lean4lean "cannot read exports of Lean v4.34".
  * `Schanuel.lean` l.40–41 is exactly the ℚ-linear-independence ⇒ trdeg ≥ n statement.

  The note is accurate on all points.
* **abc (21:39).**
  * `ClassicalABC` is ordinary coprime-positive-triple abc in three forms.
  * `EffectiveABC.explicit_abc_bound` gives `c ≤ cutoff(δ)·rad(abc)^{1+δ}` for coprime a+b=c. Here `cutoff = 3^(2^((2^((2^⌈64000/η⌉)^50))^3))` with η=δ/(1+2δ). This supports "explicit cutoff" and "enormous unchecked interval".
  * `SharpHigherABC` has `P=1` for n=2 (three terms). It allows a nonzero homogeneous exceptional P for n≥3, and it carries the ramification `charge` and base-field `cost` terms. The note is correct here.
  * `MinimalFourTermException` fails both comparators, as the note says.
* **ERH (21:00).**
  * There are 2 challenges and 5 statements: RH, primitive Dirichlet GRH, Dedekind ERH, and Hecke/Artin.
  * `ExtendedRiemannHypothesis` quantifies over every `Z` that is `DifferentiableOn ℂ Z {1}ᶜ` and agrees with the series on Re s>1. Its conclusion covers zeros with 0<Re s<1. As the note says, this is vacuous without the classical continuation, and that continuation is supplied classically.
  * In `HeckeArtin`, `RegularOffCriticalLine` forbids zeros and poles only off Re=1/2 in the strip. The Hecke statement additionally gives analyticity in the strip. The Artin statement has no analyticity clause, so Artin holomorphy is indeed not claimed, and poles on the line are allowed. The note is correct here.
* **OpenAI history.** Twelve Dec-11 manuscripts, Dec 12 entry, and a back-reference to Alpöge's Dec 7 announcement: all correct.
* **Alpöge archive.** It contains 41 statement files (`sorry`-only), and Rubinstein's draft is dated 7 Dec. This supports "statements, not proofs".

## 3. Relabels: effect on the repository

I checked each downstream hypothesis against the exact checked statement.
* **`notes/z91/HEIGHT.md` §2 Lemma (Langevin/Elkies).** The marks are fixed rationals, the Belyi map has ℚ-coefficients, and the inequality is applied to integer values. So ordinary integer abc (`ClassicalABC`, non-effective constant) is the right input. No number-field or uniform Vojta input is needed. The relabel is **sound**.
* **ERH relabels.** These cover `UNIT_ORBIT_ES` Thm 5.2, `T1_TEMPLATE` Thm 3.1 (Lenstra Cor 4.8), `CAP_INTERPOLATION` Thm 4.2 (Hooley/Lenstra + Lagarias–Odlyzko) and `POWER_LADDER_ES` §5 (Lenstra). Each needs only the Dedekind zeta function of an explicit number field to have its strip zeros on 1/2, and `extended_riemann_hypothesis` covers every number field. The relabels are **sound**.
  * The retained EQ/S hypotheses (FRONTIER l.1346) are correctly flagged as not disappearing.
  * The note correctly declines Artin holomorphy, automorphic GRH and EH.
* **Label discipline.** "PROVED rel. Lean-checked … (Sutherland checks, unrefereed)" follows the z84 Dirichlet-GRH precedent. The note correctly routes these upgrades through the export (AGENTS §5: upgrades only after review).
* **Recommendation (non-blocking).** The STATUS delta names the upgrades only in general terms. For the export, enumerate the master lines that quote these hypotheses, so that none is missed:
  * STATUS l.194 (abc-conditional P exclusion, superseded per ENDPOINT);
  * FRONTIER l.482 and l.1254 ("V_φ … Lenstra/Kummer GRH");
  * FRONTIER l.594 ("Artin/Kummer GRH input");
  * FRONTIER l.1346–1347 ("Dedekind/Kummer GRH + EQ/S", where only the GRH half discharges);
  * FRONTIER l.2307 ("CONDITIONAL on abc").

## 4. Direct-ES claims, priority items and analytic sources (primary text spot-checked)

* **Balaji (Zenodo 24889961).** "3. Totality" is literally the infinite-key-space inference.
  * The note's identity is correct: 4/p−1/(mp)=(4m−1)/(mp), which gives `((4m−1)x−mp)((4m−1)y−mp)=(mp)²` and the divisor ≡ −mp (mod 4m−1).
  * The bounds X≤3p/4, Y≤2pX and Z≤pXY are correct, so each p has only finitely many compatible keys.
  * The gap analysis is **correct**. It refutes the argument, not ES, which is how the note scopes it.
* **Auro Zera.** `axiom good_divisor_exists` is at l.754 with the stated residual hypotheses. Correct.
* **Trybushnyi v2.** Thm 1.1 holds for 4≤K≤(log N)³/B with c=1/220 and B=272, and Thm E.1 is in Appendix E. Correct. It is not an exponent improvement, so the 3/4 priority line is unaffected.
* **kri (25137344).** The exponent is `c(log X)^{2/3}(log log X)^{1/3}`, as the note says.
* **Lijia Liu.** The (A) 3/4 bound and the (T1) `1−Φ(s)` statement are correct.
* **Kastoris.** `µ_q(C_q) ≪ q^{−2/5+ε}` and Thms 1.1–1.4 are correct.
* **Hughes (Math Discoveries v5).** The `N(log N)^{−1−|C|/2}` bound, 152 declarations and "Independent kernel replay: not run" (dossier l.33) are correct. Prop 4 uses `LinearSieveUnderEHHyp` and `SelbergDim52Hyp`, as the note says.
* **Alderliefste v2.**
  * The exponents 3/2, 7/4−ε and 11/6−ε are correct.
  * "Human understanding: no parts" is correct.
  * The PDF is dated 10 December, while Hexagon shows the publication date Dec 6 and v2 created Dec 11. "PDF Dec 10" is accurate.
  * Thm 1.4 is a theorem, not a corollary. "Cors 1.2–1.5" is a harmless miscount.
* **Murakami.**
  * 2612.00768v1: GRH, 0<δ≤1, threshold `(log p)²(log log p)^{1−δ}`, and the witness is the divisor, not the shift. Correct.
  * 2612.00878v1: 0<α<1/4, ∃ε∈(0,1] with (4+ε)α<1. Correct.
  * v0.7.1: Thm 1.1 `(2+o(1))m` under locality, and Thm 8.3 with κ≤κ₀ and `X exp(−Θ((log X)^{3/4}))`. Correct.
  * The direction remark (a minorant proves many avoiders and cannot force a hit) is correct.
* **M. Liu Thm 1.2.** 8h points, height ≤h, lines ≤5h, two lines ≤7h ⇒ Σ_ℓ(S)=𝔽_ℓ². Correct.
* **Astronage.** Lemma 2.1 builds the `m+At²` and `m+wAt²` branches, and Thm L, Cor T and Cor M are as described. Correct.
* **Scott Hughes.** Cor 37 holds for one fixed b, outside an `O_{A,b}(H/log^A H)` exceptional set, with `p≤h(log h)^{C♯}`.
  * I re-derived the note's counting test: binom(π(z),v)≤(eπ(z)/v)^v = X^{c₀(1−1/C)+o(1)}, which is below X^{c₀+o(1)}/log^A. The conclusion "cannot intersect the lists" is **correct**.
* **Green–Peluse.** C depends on p, and P is a nonclassical degree-≤3 phase. Correct.
* **Ebadi.** H–1/H–2/H–3 and Audited Claims D/E exist as described.
* **Li–Liu.** Dirichlet GRH + Hypothesis S, as described.
* **Taylor.** Ω(N−p)=27. Correct.
* **Wang (minor fix).** The abstract says the result "build[s] on Alpöge's Lean-verified zero-line theorem for Dirichlet L-functions". So the exceptional-set exponent is rel. Lean-checked Dirichlet GRH. The note omits this dependency. Add "rel. Lean-checked Dirichlet GRH" to the Wang item, and "also" to the Zhou item.
* **Fix: Family 383 Vojta (§6).** Sutherland's abc page checks only four challenges (ClassicalABC, EffectiveABC, SharpHigherABC, MinimalFourTermException). TruncatedVojta, EffectiveVojta and EffectiveZilberPink do not appear. 383.md says "Lean proves Vojta's truncated height inequality", but that is OpenAI's own claim. Change "no independent check of those general results here" so that it also covers Thm A, e.g. "Thm A is OpenAI-Lean-claimed; no independent check at snapshot".
* **Fix: abc comparator wording (§1).** "even though Sutherland diagnoses a bound-variable name" is imprecise. Sutherland diagnoses a different *proof term* for an auxiliary instance lemma (`instIsPrimePolyIdeal`, a different instance-search route). The bound-variable filename remark is only about the statements agreeing. Suggested: "Sutherland attributes them to a differing proof term of an auxiliary instance; statements agree up to a bound-variable name".

## 5. Goldberg ambiguity

* Hexagon search "Goldberg" returns 3 works, none relevant: one is a logic paper using a "Goldberg subdivision".
* The arXiv `all:"Goldberg conjecture"` feed (updates2) has one item in the window or near it: 2611.30608v1 (Nov 23, math.DG, Fowdar, "quaternionic Kähler analogue"). The note's description matches the abstract.
* Gabriel Goldberg's page is about set theory.
* The note leaves the identification **unresolved** and treats "Goldbach" only as a plausible reading. That is the correct hedge.
* Optional: also name the Goldberg–Seymour (multigraph chromatic index) reading. updates2 shows only pre-window items for it, so it is not December news either.

## 6. §4 sign/rank and test calculations (recomputed)

* **Reciprocity transfer.** `(d/t)=(d/p)` holds for d|K in both rows. I proved it by hand and checked it numerically: 49,488 random (p≡1 (4), t≡3 (4), d|K) cases in both rows, 0 failures.
  * For odd d it follows from quadratic reciprocity, using t≡−p or pt≡−1 (mod 4d).
  * For even d, (2/·) is invariant under n↦−n mod 8.
  * gcd(K,t)=1 in both rows.
* **Consequences.** The negative orientation gives an opposite pair. A positive link forces χ(x)χ(u)=χ(y)χ(v), which is equivalent to the note's χ(x)χ(y)=χ(u)χ(v). Both are correct.
* **Rank inequality (PROVED) is correct.**
  * Under failure, each link satisfies e=J(d,p). A negative orientation flips e because (−1/t)=−1 for t≡3 (4).
  * Hence N ≡ DU+UE off the bad cells.
  * Then rank₂N ≤ rank₂(DU)+rank₂(UE)+rank₂Δ ≤ 2rank₂U + #bad, where Δ is supported on the bad cells.
* **t=4095, p=4507496878081 (prime).**
  * All labels and v divide K.
  * Flattened rank₂U=1 and rank₂N=4. The diagonal i=j=k holds exactly 4 negatively oriented cells.
  * The bound gives ≥2, which is consistent, and 2047+2048=4095. Correct.
* **t=3, p=73.** K=19, and the divisors are {1,19}≡{1,1} mod 3. Σf(a)f(−a)=0=(4−4)/2. Correct. The orthogonality formula with χ(−1) is correct.
* **7257721 mixed example.** All five rows are valid (four direct, one reciprocal at 719). Each (a,b) is ≡±b mod t, with ab|K, and the product has squarefree part 37 = least QNR. Correct.
  * Note for the record: three of these five pairs are opposite (a+b≡0 mod t), i.e. they are already paid. That is harmless here, since the note claims nothing under failure for this example.
* **Shared-prime constraints.** For q|K_t and q|K_u: q|t−u within a row type, and q|ut−1 across types. Correct.

## 7. Coverage statement (exact)

* **Primary text read and checked:**
  * MIT Schanuel/abc/ERH pages;
  * Lean challenges Schanuel, ClassicalABC, EffectiveABC, SharpHigherABC, ExtendedRiemannHypothesis, HeckeArtin;
  * 382.md and 383.md scope lines; OpenAI history.md; Rubinstein inventory head and Alpöge tar listing;
  * Balaji (full), Auro l.745–765;
  * Trybushnyi v2 Thm 1.1; kri.tex main theorem; Kastoris 24733277 Thm 1.1; Liu 24885114 (A)/(T1);
  * Hughes paper and dossier; Alderliefste v2 abstract and theorem list; Murakami 00768 abstract, 00878 Thm 1, v0.7.1 Thms 1.1 and 8.3;
  * M. Liu Thm 1.2; Astronage Thm L, Cors T/M and Lemma 2.1;
  * S. Hughes Cor 13 and Cor 37; Green–Peluse Thm 1.1; Ebadi claim list; Li–Liu abstract; Wang abstract; Taylor title and abstract; 2612.01489 abstract;
  * cktang88 SharedLabel/AllColumns/ProjectiveTensor (cached).
* **Not independently checked (taken from the note):**
  * Kastoris 24695011; T. Z. Liu 01049; 00983; 01024; Zhou et al. 01454; 04863; 00985; 01296; MD Goldbach coverings; Lichtman; 01293; 07562;
  * Ding–Li–Zhang; Bachmann; 01708/01597/01196; 17112; 16339; 05087;
  * Elliptic/abelian Schanuel follow-ons, Goel, 01670/01690/01591/01616, 00881 (I confirmed only its withdrawn status in the index);
  * Bhargava–Burungale; DeepMind Cohen–Lenstra; Hertner; resolution of singularities; Anthropic ISP; family 381 and exotic 4-sphere; Di Vito/Adeel/Track A; Tao index;
  * the AIM headline content beyond counts.

  None of these carries a claim on which the note's conclusions depend.

## 8. Requested edits (all minor)

1. §1 abc bullet: correct the comparator diagnosis wording (§4 above).
2. §5 Wang (and Zhou): add the Lean-checked Dirichlet GRH dependency.
3. §6 Family 383: state that Thm A (Vojta) is outside Sutherland's checked set.
4. Export: enumerate the master lines in §3 above when applying the abc/ERH upgrades.

None of these changes a conclusion. ES remains open, and nothing here bears on a CLAIMED proof.
