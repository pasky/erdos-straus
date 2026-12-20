# Board memo: wild new mechanisms for Erdős–Straus (2026-12-20)

**Question (charter).** Is there a genuinely new mechanism that could force ES(p) at a prescribed large prime, beating the B2 atom? Which 1–3 ideas should get z114 lanes, and which cheap experiment should run first?

**Seats.** fable (anthropic/claude-fable-5-2:high), astra (openai-codex/gpt-6.3-astra:high), gemini (openrouter/google/gemini-4-neon:high). All three took part throughout.
- Format: phase 1, then five discussion rounds.
- One incident (`incidents.md`): gemini's first two phase-1 turns ran out of output during reasoning. Its third attempt worked. This was not an auth or quota error, and no model was substituted.

**Headline (unanimous; Assessment).** None of the 17 phase-1 items survived (16 mechanisms, plus fable-6, which gave verdicts on the 2026 tools). Every forcing idea failed its own decisive test, mostly cheap checks the seats ran during the board. **B2 did not move.** All three seats recommend **zero speculative forcing lanes for z114.** What survives is hygiene work: regression tests and one closure note.

All computations below are EVIDENCE: one engine each, throwaway scripts in the seats' worktrees and /tmp, nothing replayed independently. Paths are in `rounds/`.

---

## Bottom line: finalists (one compatible slate)

### 1. fable-8: four "generic-certificate" regression screens, in the wording patched in R5
- **Championed by:** fable (author), astra and gemini, unanimous since R4.
- **What it is:** four replayable, method-specific diagnostics with scripts, filed as FRONTIER §4/§6 regression cases. **Not barriers, and not a mechanism.**
  - **(a) Lattice sinks.** Explicit price-3 sinks in the det-p ternary genus:
    - fable's run: 2521, 3361, and nearly every price-3 lattice by 10⁵.
    - astra's singleton sinks: `[[2,0,−1],[0,37,−2],[−1,−2,1379]]` at 102001 and `[[38,−1,−2],[−1,56,0],[−2,0,335]]` at 712321.
    - The uniform-class rate (ℓ+1)·n₂/h is reported alongside as a benchmark only.
  - **(b) Eisenstein collisions.** Certificates collide with long loops in the (T₂,T₃) generalized Eisenstein space at level p (20/68 collide at Merel-degenerate levels). astra's pair at p=26881, ℓ=5: lengths 3 and 11 get the same vector. This applies to proposed *selectors* of short loops only.
  - **(c) Carry ranks.** The Witt-layer carry arrays (c/y, d/x) have full rank mod p for p ≤ 1201. This falsifies low-rank factorisation claims only.
  - **(d) Root numbers.** Root-number tables computed curve by curve (each Frey level C and each pencil fibre separately) at 409, 577, 5569, 8/131, 8/241 and 625. They come with astra's occupied-rank lemma. There is no blanket BSD/Selmer no-go: at 8/131 the Frey curve gives +1 at C=1 and −1 at C=2.
- **Verbatim pitch (fable, R5):** "Every forcing idea here died to a test that ran in minutes: explicit lattice sinks, full-rank carry arrays, Eisenstein collisions, root numbers at the (★)-zeros. Keep those four as replayable regression tests with scripts, so the next wave's lanes are checked in a day."
- **Downside (fable's own strongest objection):** "It forces nothing, and a counterexample library can harden into false vetoes — a new mechanism may succeed without beating average reachability, losing rank or separating every loop."
- **Premise audit (done by non-authors astra and gemini, R4, against FRONTIER §§3, 4 and 6):**
  - None of the four is already present at equal precision.
  - (a) is partly there: FRONTIER line 1440 (J)82 and lines 1141/1522 record traps qualitatively.
  - (b) is new: FRONTIER has no level-p Manin-symbol or Eisenstein test.
  - (c) is a new array with a precedent: the F₂/F₃ rank test at lines 1141/1522.
  - (d) is partly there: lines 931/961/1068 have the controls and line 1536 has a positive-rank slice without an integral point.
  - The audit does not establish that the underlying computations are correct; each is single-engine.
- **Tags:** [Single-engine EVIDENCE; second-engine replay owed]. Must be exported as method-specific diagnostics, never as universal proof requirements. All three seats made this framing a drop-condition.

### 2. fable-1 closure limb: BSD null note plus scoped removal of Sha hypotheses (1–2 days)
- **Championed by:** co-pick of all three seats.
- **Content:**
  - A barrier line recording that the Dec-20 weak-BSD/Sha package does not move B2. Unanimous root-number runs (3 seats) give w=−1 at the (★)-zeros 409, 577 and 5569, at 8/131 and 8/241, and at 625.
  - For the Frey curve y² = x(x−4p)(x+1), w = (−1)^#{ℓ | 4p+1 : ℓ ≡ 1 (4)} for every prime p ≡ 1 (8) below 6000 (fable, C2). gemini corrected this at C=2, where w₂ flips.
  - The plane pencil is dead because of astra's lemma: every positive integral hit forces rank ≥ 2, since P=(0,k) is not twice a rational point.
  - The finite-Sha hypothesis can be dropped from exactly this union, which all three seats accepted in R5:
    - `z111/FREY` §§2–3 (rank-zero ordinary D/ℚ; rank zero still required);
    - `z111/JETS` (rank exactly one stays);
    - `z111/CHAB`, rank-one clause only (higher-rank log-independence and localisation injectivity stay);
    - `z111/LANDING` §§0–2 (finiteness of E(ℚ) and A(ℚ) stays where it is required).
  - No upgrade applies to `FREY` §6 (FLT), `FIBRE`, `SECANT`, `z110/FIBRES` or higher-rank `CHAB`. FRONTIER lines 902–903 are affected.
- **Pitch:** no seat wrote a separate ≤80-word pitch for this co-pick. In gemini's R4 words: it "codifies the Dec-20 weak-BSD/Sha null for B2 … and applies Dec-20 finiteness of Sha to the exact audited clauses".
- **Downside:** it is a small by-product (one hypothesis removed in four notes), and it is valid only relative to an unrefereed result.
- **Premise audit:** astra opened Sutherland's check page and `ShaAV.lean:119–128` in openai/math. These confirm finiteness of Sha for abelian varieties over number fields, but as a challenge statement, not a local proof replay. astra and gemini both opened the z111 notes.
- **Tags:** [Conditional on the unrefereed, Lean-checked Dec-20 ShaAV].

### 3. fable-7: Eisenstein dictionary note (≤ 1 day, folded into screen (b))
- **Championed by:** co-pick of fable only.
- **Content:**
  - T1/(J)32 restated as C[2] = Σ[2] (Mazur II Prop. 11.11). Evidence: 0 mismatches in 9032 residues across the 13 primes p ≡ 1 (8) from 17 to 3361.
  - The rank jump predicted by Merel's criterion is reproduced in 23/23 (p,ℓ) pairs.
  - The matched-control null on the higher Eisenstein coordinates.
- **Downside:** fable withdrew the claim that this upgrades `TWO_POWER_LADDER` to general m, after astra showed there is no map from the two winding characters to the reciprocity inputs x_a. It is language, not a lane.
- **Premise audit:**
  - astra opened Mazur II.11.11 on Numdam, pp. 102–103.
  - fable and astra both opened Lecouturier, arXiv:1709.09114, for Merel **Théorème 2** (not Thm 1, as gemini's from-memory audit had it).
  - Nobody opened Merel 1996 itself.
- **Tags:** [Merel cited via Lecouturier].

---

## Cruxes for the user (values only)
- **Hygiene wave vs pause.** All three seats say nothing here earns a forcing lane.
  - If you value not re-spending lanes on dead ends, run the slate above as a short wave. It costs about 3–4 days in total and produces no ES progress.
  - If you value only movement on B2, the board's answer is that it found none. Keeping the campaign paused is consistent with the memo.
- **Boldness vs the board's kills.** Your stated preference is that false negatives are the costly error. The following items were killed **only in a scoped form**, which is factual scope, not a recommendation:
  - **fable-2 (Eisenstein ideal at level p):** killed by *linear* functionals on 8 Merel-degenerate pairs with p ≤ 3121. Nonlinear relations and non-abelian/iterated-integral cocycles are untested; all seats say they would still hit B3.
  - **astra-1 (Selling-price descent):** killed for bounded and cut-adapted ℓ-menus only. With unbounded ℓ it becomes RAW reachability.
  - **astra-3 (Witt carries):** only the low-rank/triangularisation route is dead. astra: "not every finite-log identity".
  - **gemini-3 (h⁺(p) parity involution):** never defined, so it was shelved as dormant rather than refuted.

  If you want one bold lane anyway, these are the only places the kills leave room. No seat champions any of them.

## Killed (item: fatal flaw, raised by)
| Item | Fatal flaw | Raised by |
|---|---|---|
| fable-1, as a mechanism | Root number −1 at the (★)-zeros, 8/131, 8/241 and 625; Selmer output is a group element, not a box element (L3) | fable (C1/C2), gemini, astra |
| fable-2, mechanism limb | Higher Eisenstein elements are relative homology classes; certificates span the same affine space as all non-residues; 20/68 full collisions; matched-control null on 8 pairs; 26881 collision | gemini, astra, fable (conceded R3–R4) |
| fable-3 | (★) words can live in imprimitive orders: (2,44,29) at 2521 has disc ((p−44)²−4)/9; letter-formula sign wrong; B3 | astra |
| fable-4, as a mechanism | Triality moves p; the five-slice decoder already separates 4 from 8; q→∞ has no descent. Survives only as an F2 screen | astra, gemini |
| fable-5 | s=24: the box mod 23 is the full order-11 subgroup though both orders are 11; s=4, e=2 passes at p=25 | astra |
| fable-6, B1 inference | Explicit-formula bounds don't compute exact rank; a growing prime list is not a fixed tree. Verdicts otherwise retained | astra |
| astra-1, bounded/cut-adapted descent | Explicit price-3 sinks at 2521, 3361, 102001, 712321; down-edge rate equals the random rate (49 vs 53; adapted 29 vs 29.3) | fable, astra (conceded R2) |
| astra-2 | At s=2 the test is an H⁻-type strengthening and tends to N₁>0; fails at s=1 at 7 of 11 primes; PSD says nothing about tr(JK) | fable, gemini |
| astra-3, low-rank route | Full rank mod p for p ≤ 1201 (both astra's and gemini's runs) | gemini, astra |
| astra-4 | Bridge only; both roundings create fresh B2 tests | gemini (accepted by astra) |
| astra-5 | tr(U²) = N₁ exactly and the Perron root is O(1) (a restatement); negative spectral mass exceeds Perron at 9601 and 21841 | fable, astra |
| gemini-1 | Every positive integral hit on the pencil forces rank ≥ 2, so weak BSD only recovers the occupied rank; Tamagawa numbers control E/E₀, not E₁ | astra, fable |
| gemini-2 | The χ_p-twisted first moment of Dedekind sums is ≡ 0; the rest is B3 | fable, astra |
| gemini-3 | No defined (𝒳_p, ι); balanced-triple transposition fixes (a,a,a⁻²); MS⁺ holds at composites where h⁺ is even. Dormant | astra, fable |
| gemini-4 | The matrix coefficient *is* the count (Mellin/B3); the parabolic branch breaks nuclearity | fable, astra |
| gemini-5 | HINGE2 lists can be made arbitrary via private exponents, so no codimension is imposed; works at 8/241 (F2) | astra, fable |
| gemini-6 | No runnable finite template (≈10¹⁶ states at p=193, not an LP); canyon penalties create isolated spurious minima; fixed G_p can't vary the lattice | fable, astra |

gemini's R3 claim that a smooth clock-free V has minima within O(1) of the boundary or the critical locus was itself refuted by astra: V=(x²−p−y)²+y² at p=m²+m+1. gemini conceded; do not export that claim.

## Dissent (strongest unresolved objection, in its author's words)
- **astra (R4–R5), against the finalist:** "The danger is turning useful counterexamples into false vetoes: a new mechanism may succeed without beating average reachability, losing rank or separating every short loop." fable conceded and patched the wording, but it remains a standing caution on how fable-8 is exported.
- **The unanswered charter question, as astra framed it in R3 and fable and gemini adopted it:** the missing object is "a *joint* certificate of budget and class". A supported square-class gives a divisor without its residue. An exact residue count would give a witness without an algebraic divisor. No item supplied both.

## Next step (cheapest experiment)
Replay astra's singleton price-3 sink at **p = 102001**, `M=[[2,0,−1],[0,37,−2],[−1,−2,1379]]`, with a second engine:
- independent Kneser ℓ-neighbour construction;
- PARI `qfisom` or `qfauto` canonicalisation;
- the menu ℓ ∈ {3,…,13} ∪ {odd primes dividing d±1 over conorm sums and cuts}.

Confirm 0 non-self down-edges out of 1084 neighbours. This is fable-8's drop-condition, and it takes minutes. After that, the 1–2 day fable-1 closure note.

## Side observations, not leads
- Even h in the inverse-height histogram is elementary 2-adic bookkeeping: density 1/12, with 2 | h ⇔ v₂(A+1) = v₂(B+1) ≥ 1 (gemini, PROVED).
- Over all A, the class Ψ/gcd(12,p−1) ≡ 0 (mod ℓ) is over-represented about 1.8× (fable, unexplained).
