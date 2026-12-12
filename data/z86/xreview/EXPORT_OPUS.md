# EXPORT_OPUS — Opus consistency check of the z86 export (cross-lab; export written by Astra director)

* **Assigned commit:** `46cff3329` (this worktree HEAD). **Reviewed diff:** `MAIN/.pi/side-agents/campaign-z86/z86-export.diff`,
  sha256 `d5b0267228619b1696aa68cd4113c6b5b3c011097fa81a5109e6d8e33e48b04d` (verified). I did not apply it to the repository. I
  applied it only to a scratch copy in `/tmp` to count lines and caps. It applies cleanly with `git apply -p0`.
* **Files changed by the diff:** WAVES (z86 entry), STATUS (§0 campaign state, new §1B row), FRONTIER (header, §3 Zaremba
  paragraph, three §6 bullets), OPERATIONS (owed line, campaign status).
* **Sources compared:** `notes/z86/{WILD,CARRY,PAYMENT,ESCAPE}.md` at `46cff3329`, and all six reports in `data/z86/xreview/`.
  `DEDEKIND_ES.md` Cor. 4.6, `ZAREMBA_TRANSFER.md` §2 (ABH input) and `notes/z84/CAP_TO_ZERO.md` §8 were also read.

## 0. Verdict

**ACCEPT WITH TWO REQUIRED FIXES. Both are small text edits to master files and change no labels.** All labels, scopes,
inputs and pointers in the diff match the final notes. This includes the CARRY §3 Type II repair, which excludes
`(B,w,m)=(3,2,1)`, and the WILD §4B exclusion of `f(P)=P·D(P)` with `D(0)=1/4`. Caps hold. The only record proposed for
STATUS is the WILD λ row. I independently re-derived its proof (§2 below), and it is **SOUND**. Scoped promotion to STATUS
§1B as a RECORD by repository comparison is warranted. No ES proof or disproof is claimed or implied anywhere, so there is no
ALERT.

## 1. Required fixes

* **R1 (FRONTIER §6, missed supersession).** Line 1467 at `46cff3329` reads: "Zaremba / thin orbits / CF length → needs
  density; reaches only λ ≍ log p log log p → (J)95." The export rewrites the §3 Zaremba paragraph but leaves this
  dead-end line. "Reaches only" is now false for CF-length methods: WILD §2.2 gives `≪ log₂p log₃p` relative to Dirichlet
  GRH, and §3 gives `≪ log q log₂q` at `p≡1 (4)`. Under AGENTS §4 the base text must be rewritten. Suggested text:
  "Zaremba / thin orbits / CF length → needs density; ABH gives λ ≍ log p log log p ((J)95). z86 two-block gluing
  (`notes/z86/WILD.md` §§2–3) gives a smaller constant, `log₂p log₃p` rel. Dirichlet GRH and `log q log₂q` at `p≡1 (4)`,
  but no transfer to λ≤3 (WILD §4)."
* **R2 (WAVES z86 `R` line).** "Export consistency check pending." is now stale. Replace it with a pointer to this file
  and its verdict, for example: "Export consistency: `EXPORT_OPUS.md` (Opus, cross-lab), accept with 2 text fixes,
  applied; includes an independent re-derivation of WILD §§2–3." The recorded λ review `REVIEW_WILD_LAMBDA_OPUS2.md`
  says the gate closes "only if the other review also passes", and the first WILD reviewer produced no report. §2 below
  is a second independent Opus verification of exactly §§2–3, so the R line should say that this condition is now met.

## 2. Focused verification: WILD §§2–3 (re-derived independently before I read `REVIEW_WILD_LAMBDA_OPUS2.md`)

**§2 transfer.**
* **b is integral.** `p+X′Y+XY′ ≡ 0` modulo X and modulo Y, so b is integral by CRT.
* **b is the unique largest letter.** `b ≥ p/(XY) > N ≥` every wing letter, using `N³<p`. Hence distinct cuts give
  distinct words.
* **Continuant and sign.** The continuant of `rev HJ(X/X′), b, HJ(Y/Y′)` is `bXY−X′Y−XY′ = p`. Write
  `A = K(word minus first letter)`. The Euler continuant identity with k=2 gives `X·A − p·K(…) = Y`, so `XA ≡ +Y (mod p)`
  and `χ(A)=χ(XY)`, with no `χ(−1)` factor, at every p.
* **Replay of the algebra.** `/tmp/xr86/glue.py`, exact integers: 7 311 random cuts at four primes, including
  `998244353≡1 (4)` and `2⁶¹−1≡3 (4)`. Checked: `K=p`, `HJ(p,A)=word`, `XA≡Y`, `χ(A)=χ(XY)`, and reversal = inverse.
  0 failures.
* **Pair supply.** Pairs with a common prime `>B` cost `N²/B`, which is `o(δN²/log B)`.
* **ABH multiplicity.** For fixed X, `Y↦−p/Y mod X` hits each residue `≤N/X+1` times, so the loss is `O(N²/t)`. ABH Thm 1/6
  plus Barkan–Hickerson hold uniformly for every `D≥3` with `t≤(log D)^C`, as quoted in `ZAREMBA_TRANSFER.md` §2. ✓
* **Length.** `(12/π²) log N log₂N + O(log N)`. ✓

**§2.1 (unconditional, `3/(π²√e)`).**
* **First moment.** `Σ_{neg} w/n = Σ_{ℓ∈S}ℓ⁻¹ Σ_{m≤L/ℓ, χ(m)=+1} 1/m ≥ (κ−o(1))H log L`, because the positive mass up to
  `L^κ` is `log L^κ − o(log L)`.
* **Second moment and Cauchy.** The second moment is `≤ (1+log L)(H+H²)`. Cauchy then forces `H=o(1)`.
* **Burgess contradiction.** Every negative integer has a negative prime factor, so the negative density up to `p^β` is at
  most `H + log(β/((1−κ)θ)) + o(1) < 1/2`, which contradicts Burgess for `β>1/4`. Such β, κ exist exactly when
  `θ>1/(4√e)`.
* **Positive mass.** `1*χ ≥ 0` gives `Σχ(n)/n ≥ −1`, so the positive mass is `≥ (½−o(1))log L`.
* **Mixed prefix.** Partial summation gives a mixed prefix in `[L^η,L]`: if a sign had density `<δ` throughout, its mass
  would be `≤ (η+δ)log L + O(1)`. The intermediate-value step is valid.
* **Constant.** `(12/π²)·θ` tends to `3/(π²√e)` as θ↓1/(4√e), and `θ<1/3` keeps `N³<p`. ✓

**§2.2 (Dirichlet GRH, `24/π²`).**
* **Error term.** At `x=N/m ≥ (log p)^{2+ε/2}`, the error `√x log p` is `o(x)`.
* **Distinctness.** `ℓ ≥ N/(2(log p)^{ε/2}) > √N`, so each `mℓ` determines `(m,ℓ)`.
* **Count.** `Σ_m 1/m ≍ (ε/2) log₂p` against `log N ≍ (2+ε) log₂p`, giving `≫_ε N` of each sign.
* **Constant.** `(12/π²)(2+ε)` tends to `24/π²`. ✓

**§3 (`p≡1 (4)`, any odd prime nonresidue q).**
* **Case split.** Bounded q: `r(p/q)≤q`. `p≤q^{310}`: ABH at p. Otherwise the contradiction argument applies.
* **(3.1).** Line 1 follows from the transfer at `U=q^{100}` (`N³≤q^{300}<p`). Line 2 follows from the Cauchy step with
  `κ=7/10`, since `U^{.3}=q^{30}`. Burgess is not needed. ✓
* **Fact 1.** `(t/·)` on odd n is periodic mod `4|t|` and nonprincipal (it equals `−1` at q), so `ρ=φ(4|t|)/(8|t|)`. At
  `s = log q⁸ / log q² = 4`, the lower-sieve function is `f(4)>0`. The remainder is `O(q^{9.5}) ≪ V/log q` for `V≥q^{20}`.
  All primes dividing `2t` are `<q²`, so `ρ∏(1−1/ℓ) = ½∏_{ℓ≤q²}(1−1/ℓ)`, uniformly in t. ✓
* **Fact 2.** Mass `o(1)·O(1)` by (3.1) and Mertens on `(q²,q^{21}]`. ✓
* **Slope.** Short pairs mod `qz₁` have cross-determinants `≤2q³ < qz₁`, so there is one slope `a/b`. `q∤c,l` because
  `q²>q^{3/2}`, hence `(ab/q)=(p/q)=(q/p)=−1`. A short pair mod `qz₁z₂` would force `p≡a/b (z₂)`. Then Jacobi reciprocity
  gives `χ(z₂)=(p/z₂)=(t/z₂)=−1`, a contradiction. ✓
* **Replay of the separation step.** `/tmp/xr86/sep2.py` built 200 cases (p by CRT, `p≡1 (4)`, scaled thresholds) with a
  genuine short pair mod `qz₁`. In every case it found exactly one slope `a/b` with `(ab/q)=−1`, and the chosen `z₂`
  removed all short pairs mod `qz₁z₂`. 0 failures.
* **Multiplicity.** `u` has `≤50` prime factors `>q²`, so the multiplicity is bounded. ✓
* **§3.2, large K.** Here `Y` is a unit, as required by (3.3). The main term is therefore `KU·φ(X)/X² ≤ KU/X`. If
  non-units were allowed, a `τ(gcd(l,X))` factor would appear; the note avoids it correctly.
* **§3.2, Estermann step.** `gcd(jl,h,X) ≤ |l|·gcd(j,h,X)`, the coefficients are `≪1/((1+|j|)(1+|h|))`, and the errors
  total `X^{1/2+o(1)}L^{3/2} ≤ U^{.82+o(1)}`. ✓
* **§3.2, small K.**
  * The box area is `8VX` and `det Λ_k = kX`.
  * The spanning case gives `≤2·area/det+2` points (Pick).
  * Heavy lines are counted once in Λ, with a threshold independent of k (`≥V/(6K) ≫ U^{.19}`).
  * Separation gives `J ≤ √(2KUL/q^{3/2}) ≤ √2·U q^{−1/4}`, so after the divisor factor the total is
    `U^{o(1)}(U^{.81}+U^{1−1/400}) = o(U/log²U)`. ✓
* **Digit map.** The possible repeat `k=1` comes with a different `l`, so no extra `+1` per Y is needed.
* **Markov step.** ✓
* **§3.3.** Same-sign separated pairs give `χ(XY)=χ(q)=−1`. ABH on the right block has multiplicity `≤2` because `Y>U/2`.
  `p>(qU)³` keeps the centre letter unique. ✓

**Comparison with `REVIEW_WILD_LAMBDA_OPUS2.md`:** full agreement (SOUND, no required fixes). My only extra observation is
the unit-Y point in the large-K main term. The note handles it correctly, so no fix is needed. I second that reviewer's
optional m2 and m5. m5 is partly done by the export (FRONTIER l.611) and partly missed (R1).

## 3. Line-by-line check of the diff against the notes

| diff item | source | result |
|---|---|---|
| STATUS §1B λ row | WILD §0, §§2–3 | Statement, both constants, `p≡1 (4)` scope, "any odd prime nonresidue q", inputs (ABH/Burgess/Mertens; +PNT, GRH; ABH/Mertens/reciprocity/lower linear sieve/Weil–Estermann), "not λ≤3", Cor. 4.6 scope (`p≡1 (8)`), and no priority/effectivity claim are all correct. 2 lines (cap 6). STATUS becomes 235 lines (cap 250). Placed in §1B, which is correct: §2.1 holds even at `p≡3 (4)`. |
| STATUS §0 campaign state | OPERATIONS/BRIEF | Consistent with the December directive. Optional: write "at every large prime" instead of "at a prescribed prime". |
| FRONTIER §3 Zaremba paragraph | WILD, DEDEKIND_ES Cor. 4.6 | Correct rewrite in place. `ES₅ ⟺ λ≤3` is now correctly scoped to `p≡1 (8)`. "Expected certificates" is accurate, since only the BM main term is proved. The (J)95 pointer is dropped here but survives in §6 (see R1). |
| FRONTIER §6 PAYMENT (merged into the z84 CAP_TO_ZERO line) | PAYMENT §1 Thm A, §3 | `E≤c√log₂q`, `δ=exp(−A(E+1)²)`, `Y`, `H=4Y²`, static face plus common-digit moving faces, "Full-box CONDITIONAL on Dickson", inputs Mertens/BT/PNT, "no size bound for p": all ✓. |
| FRONTIER §6 ESCAPE (merged into the EGYPT/DESCENT line) | ESCAPE §0, §2 Thm, §§3–5 | `α<1/8`, `p⁷`/`p⁴` levels, rules 1–3, `≫_S R/log^{3/2}R` soluble primes `1 (840)`, inputs BV/semilinear/Selberg/Mertens/z79 D₂: all ✓. |
| FRONTIER §6 CARRY (merged into the z85 FACTORS line) | CARRY §0, §§2–3 and the Correction block | `p^{1/8−ε}` on `≫X/log^{3/2}X` inputs rel. FHRSS (preprint); `1000H²` (I); `1000H³` (II) **excluding (3,2,1)**; the extra prime `(8p+1)/9` removes the exception; Dickson only for infinitude. ✓ I replayed the counterexample 24685201: four auxiliary primes, `(8p+1)/9` composite, `8p+1=(8u−1)(8c−1)`, exact triple. ✓ |
| FRONTIER §6 WILD §4 | WILD §4 Thm A/B and Correction | A: unconditional rel. ET 1.9, Dirichlet, z80 sterile line; q≥83 or q=73; length ≤3. B: CONDITIONAL on Dickson, **excluding** `P·D(P), D(0)=1/4`. ✓ The exclusion matches the Opus supplement's fix (a). Checking it independently: for `δ=1` and `4D(0)≠1`, `p∤4D−1` for large p, so `(k,pD)=1`, and the large-D bound `4hW−p ≪ p²/D` holds. The note's `k | Aw−Bd` is correct as written (the supplement's suggested `C(Aw−Bd)` is weaker), so nothing needs fixing. |
| WAVES z86 entry | all four notes | 8 lines (cap 12). Signs, labels and certificate counts (1/101596, 0/156898, 50 controls, 12 independent rank checks, 1009/2521/3361) match the notes. Fix the R line (R2). |
| OPERATIONS | BRIEF.md | 48 h window to 2026-12-14 00:25 UTC, ≤4 ideas, no external actions: ✓. The old cadence is kept as clearly marked history. "Owed (z86): none for promoted math" is correct once R2 is done. |

**Gates.**
* **WILD λ.** RECORD with a cross-lab Opus review. This report adds a second independent check of §§2–3, so even the
  two-review standard would be met. The 6/π² bound was only "known in substance" (an internal ABH corollary), so the
  stricter rule arguably does not apply anyway. Repository priority was checked by the λ reviewer; external priority is
  unverified, as the row says.
* **Everything else.** BARRIER-SCOPED, so FRONTIER §6 only; nothing goes to STATUS. Correct per AGENTS §3.
* **No refutation of any existing master item.** Both corrections, CARRY II and WILD §4B, are internal to z86 notes, so
  STATUS §4 needs nothing.
* **References.** All file references in the added lines resolve.
* **Other quotes.** `paper/` and `README.md` contain no λ bound to update.

## 4. Optional (non-blocking)

* **O1.** FRONTIER §4 checklist item 12 (l.1043): "ES at CF length ≍ log p log log p are theorems" is still true. A
  "(z86: shorter, `notes/z86/WILD.md` §§2–3)" pointer would help.
* **O2.** The z84 CAP_TO_ZERO §8 clause 1 (static face through `exp(q^δ)`, fixed E, `q≡7 (16)`) is subsumed by PAYMENT A
  for all large q. Per AGENTS §4, the appended z86 sentence could say "extends clause 1 to all large q". The z84
  simultaneity with forced-level faces at cap `⌊q^γ⌋` is not subsumed.
* **O3.** PAYMENT Thm B (small root `θ<1/9` at every q, and `θ<1/3` for almost all q, rel. Z68 Lemma Q; reviewed ACCEPT)
  is absent from WAVES and FRONTIER. It could be added as one clause in the PAYMENT §6 text.
* **O4.** WAVES ESCAPE line: add "endpoint rank `>p/q⁵`, a lower bound, not rank one" so that the `+` is not over-read.
* **O5.** The STATUS λ row could cite this report next to `REVIEW_WILD_LAMBDA_OPUS2.md`.
* **O6.** FRONTIER l.223 "ES₅; λ(p) ≤ 3" is unscoped. This is pre-existing; Cor. 4.6 is for `p≡1 (8)`.

## 5. Coverage and what I did not check

* **Checked.**
  * Every changed line of the four master files against the final notes and reviews.
  * Caps (STATUS 235/250 lines, the row at 2/6, the WAVES entry at 8/12).
  * Reference resolution.
  * The supersession search: `git grep` for λ, CF length and `log p log log p` across the masters, `README`, `paper/`.
* **Independently re-derived.** WILD §§2–3 in full, at the level of standard inputs. My own replays: the glue algebra
  (7 311 cuts) and the §3.1 separation (200 constructed cases). Both scripts are in `/tmp/xr86/` and were not committed.
* **Not checked.**
  * Primary sources for ABH, Burgess, the linear sieve, Estermann and the GRH explicit formula (standard statements
    assumed; ABH via the repository quotation).
  * External priority.
  * The proofs in PAYMENT, ESCAPE and CARRY §2, and WILD §§1, 4A, 6–8. For these I relied on the recorded Opus reviews and
    only spot-checked statements and the CARRY counterexample.
  * The lane scripts (not rerun).
  * Lean (none).
