# Hostile review (Opus L): z131 WIDE §§10–12 at `a772426e7`

Reviewer: Claude Opus (other lab from the Astra author). Object: `git show a772426e7:notes/z131/WIDE.md`. The diff `643c46606..a772426e7` touches only that note (+125/−2: new §0 Result/Label for §§10–12, new §§10–12). No scripts or data changed.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in the deductions of §§10–12, taken relative to the cited inputs. Every numerical inequality I could replay holds (§B). The required fixes concern the label and dependencies, one false numerical sentence, explicit scale adaptations and the framing of the headline (§D). No CLAIMED proof, and no ES consequence.

Triage (proposed): **NULL**, a WAVES line only. STATUS delta: none. The result concerns a path among level minima, not ES or a listed relaxation. Its "net fall" is weaker than the first single drop (§C1).

---

## A. Coverage

**Checked line by line:**
* §0 Result, Label and Scope for §§10–12.
* §10: the statement, the four ratio claims and §10.1.
* §11: launch counts, COVER application, (11) preimage count, (12)–(13).
* §12: (14)–(16), the CORREL/COVER interfaces, and the final two lock identities.

**Sources opened at the cited commits, interface level:**
* CORREL §§1, 4–5 including (4b), `48288297a`;
* COUNT §§1–4, `1aff9c7d1`;
* FLIP §3.1 including the uniform variant, `5adf09fca`;
* COVER §§1–3, `34d59edc1`;
* COSINE §§3–4, `51ae2e9cb`;
* DENSE §4, `265005188`;
* DUAL §§1, 3, `08b2b42d6`;
* CHARGE §3 (2), `a0563abc2`.

**Replayed:** all constants of §§10–12, with mpmath at 30–40 digits, in one process (<1 s, ulimit 2 GB, mktemp scratch). The scripts are summarised in §B. Hand-checked:
* the lock algebra at all four levels;
* the reductions behind (14) and (15).

**Not checked:**
* §§1–9 themselves: the Hughes determinant uniformity, the §7 variant and the §8 all-split theorem. §8(i) is used only at its interface.
* The Hughes paper itself.
* A re-derivation of DENSE §4 / FLIP §3.1 at α<.5. I only read FLIP's proof for any use of α≥.5 (§C3).
* Full proofs of the CORREL/COVER/COUNT adaptations to input scale Y. These are asserted in the note (§C4).
* COSINE (6) beyond structure.
* Effective onset.

## B. Replayed numerics (all PASS unless marked)

| claim | value found | status |
|---|---|---|
| ∑ l_i = 1 | 1.000000 | ✓ |
| A = η+τ∑l_iD(α_i) < .130890 | .13088955 | ✓ (margin 4.5e-7) |
| ℓτ∑l_iα_i > .39032 (DENSE §4 needs > .390) | .3903256 | ✓ |
| 21 tangent points of D(α_i)+D(t−α_i)−q_kD(t) | all agree to 1e-6; \|f′\| at listed points ≤ 4.8e-7 | ✓ |
| minima ≥ c_{ki}, incl. c_{kk}=0 | all positive margins | ✓ |
| "values exceed listed bounds by >10⁻⁸" | **(k,i)=(6,4): margin 6.2·10⁻⁹** | ✗ wording (harmless) |
| .144q_k+τ∑_{i<k}l_ic_{ki} > A+.000014 | row margins 9.0e-4, 7.2e-4, 4.6e-4, 2.2e-4, 7.2e-5, **1.5e-6** | ✓ (row 6 tight) |
| a=η+τ(D(.643)+.643ℓ) < .518739 | .5187381; σ−a = .1444619 | ✓ |
| τρ > .64299, .44545 < .64299ℓ | .64299994; .4456867 | ✓ |
| min_{t≥ρ} D(ρ)+D(t−ρ)−D(t)/3.1 > .00011, tangent 1.865873 | .00011192 at 1.8658729 | ✓ |
| 1.1(1−2^{−1/1.1}) > .514 | .514227 | ✓ |
| second-interval endpoint (μ=.218) < −.5125 | −.51253 | ✓ |
| scan μ∈[0,.218] (4001 pts), r by the stated rounding: r_min | .4066 | ✓ (>.406) |
| (15) line 1 margin min over μ and admissible v | .0001386 ≥ .00013 | ✓ |
| (15) line 2 max, with worst Δ = 2.1(.218−μ) | .163726 < .1645 | ✓ |
| CORREL exceptions vs profile mass, slack .166−(.2177+Δ+D(r)−rℓ) | ≥ .00257 | ✓ |
| I ≤ .676, Δ ≤ .458 | .6758, .4578 | ✓ |
| max j exponent .166+.9998ℓ ≤ .86 | .85901 | ✓ |

**Hand checks.**
* The (14) reductions are exact. In case 1, r₀ = v₋, the smaller root of D=μ. In case 2, min(vℓ+D(v)) = .5 at v=.5.
* The convexity claims are correct.
* (15) line 2 follows: .218+Δ+D(r₀)−r₀ℓ ≤ .1638+3.1Δ−2.1I ≤ .1638, plus a rounding loss ≤ .0003·|log(r/2)| < .00048.
* The rank step has margin .0004. The c without a compatible j have mass at most `L^{−.218−Δ−.00013+3η+.00001}`, against an actual-c count of `L^{−.2177−Δ}`.

**Lock identities (hand).**
* Level 3: `x = bs(p+bs c²)/n`, integral by 4bs≡1 and n | c²+4p. `(c,V′)=1` since c<p, so the credit is bs and the debt c.
* Level 4: `x = cj(p+(cj/g)d²)/N`, with `G=g | x` since g | c and (g,N)=1. The credit is cj and the debt d.
* CHARGE §3 (2): the left sides are ≤ p^{.7+o(1)} at all four levels (R ≤ p^{.2+o(1)}, W ≤ p^{.05+o(1)}, x/k ≤ p^{.05+o(1)}, k ≥ p^{.95−o(1)}). W>1 holds.
* Distinct debt sizes force distinct levels: H > 8XL^{.39} > 2Z, and 2X < Y < 2Y < Z.
* The ratios H/b>4L^{.39}, c/b>L^{.218}/2, d/c>L^{.167}/2 and H/d>4L^{.005} are correct.

## C. Substantive critique and stress points

**C1. The headline is cosmetic as a descent statement, though correctly scoped in the body.**
* The minimum debt on the path is b, reached after the first transfer. Debts then rise by L^{.218} and by L^{.167}.
* "Net fall H/d > 4L^{.005}" holds only because H was prepared with growth L^{.390}, essentially at DENSE's orientation ceiling .39033.
* The honest content: two further whole-debt transfers, with exact unrestricted minima and the full preceding debt credited, cost only L^{.385+o(1)} in total, which is below one prepared drop.
* §10 says this ("not a mechanism for lowering the smallest encountered debt"). The §0 Result line leads with "net fall by (log p)^{.005}" and should carry this comparison.
* All margins are tiny absolute constants, e.g. L^{.00025}>8 is needed in §11. "Sufficiently large" is therefore astronomically large: log p > e^{8000} already at that step, and far more for the η=10⁻⁷ conditions.

**C2. The §12 interpolation (γ=2.1) is sound, and the design is the right one.**
* Keeping I and Δ separate (μ=.218−I+Δ) and using Δ ≤ (2.1/3.1)I is what makes both (15) lines hold at once.
* The worst case Δ=2.1(.218−μ) is attainable within the stated constraints, and still leaves .1637 < .1645.
* The note's remark is right: a global worst-case exponent for W would lose the margin.
* Robustness check: every exceptional set used in §12 is an absolute-count bound over all c in (Y,2Y). These sets are CORREL's, COVER's, the squares and common primes, and the (16) obstruction mass. Each is below the actual-c count of the selected profile. Adversarial placement of the "actual" c (one per pair, chosen arbitrarily) therefore cannot break the argument.
* My initial concern was whether g varies with c in COVER. COVER §2 is uniform over every squarefree g supported on the M-primes of the input, with the union over g internal (∑1/(gF) ≪ L²). So this is resolved.

**C3. α < .5 in §10.1 (α₁=.36, α₂=.468) is an extension beyond the stated hypotheses of two inputs.**
* DENSE §4 assumes a_i∈[.5,1]. It says .5 "is not a threshold for the root argument" and was kept only to match FLIP.
* FLIP §3.1's uniform variant is stated for α∈[.5,1].
* I read FLIP's proof. The matrix count binom(m_i,⌊αhw⌋) ≤ L^{hH_α(t)}, the summation by parts (using Δ≥0 via the empty prefix) and the pivot saving do not use α≥.5.
* So the extension is plausible, but it is an unreviewed modification of two inputs. It must be listed as such in the Label (fix F1).

**C4. Scale adaptations are asserted, not shown.**
* §12 applies three inputs at input variable c∈(Y,2Y), Y=XL^{.218}, with multipliers j ≤ L^{.86}:
  * CORREL §§1,4–5 (stated at b∈(X,2X), X=p^{.05});
  * COVER §2 (stated at b∈(X,2X));
  * COUNT §2 (stated at X).
* §11 applies COVER with c>b. COVER §3's exact exit asks for an interval inside (1,b); the note correctly bypasses §3, using the circle statement of §2 plus its own CHARGE lock.
* Each adaptation is believable, since only CRT rounding and fixed-slack conductor inequalities change. Only CORREL and COUNT get a sentence ("unchanged at Y"); COVER gets none.

**C5. (16) is a faithful transcription of COSINE §3 (6), with columns = all 𝓜-primes of c.**
* Reciprocity gives (l/N)=1 for l | c, since N≡−1 mod l and N≡3 mod 4. The parity uses (−p/N) = −χ(N) = 1.
* The obstruction f=min(d,N/d) is nonsquare by DUAL §3's argument; this also covers non-squarefree N off 𝓜.
* The costs are: half mass on the c-list by GRH for (·/f); the no-hit factor L^{−3τ}; the 2^{⌊rw⌋} convolution; and L^{η} for the off-𝓜 part of f.
* The 3η in (16) is conservative.
* r ≤ v is automatic, since r ≤ r₀ ≤ v+(D(v)−μ)/ℓ ≤ v. So the c-columns are at least as many as the ⌊rw⌋ 𝓜-rows, consistent.

**C6. (11) preimage count: correct.**
* n has no primes ≤ L^{20} or in (exp(L^τ),Z₀], and no square factors after the discards.
* F(c) has O(r) factors >Z₀ off a set saving every log power; that set is charged by Cauchy with COSINE (7) extended to 2Y.
* s has L^{o(1)} choices per n, by THIRD §3's argument as reproduced.
* Each band is assigned to one fine block, so the 𝓜-part of n is exactly a W-profiled divisor of F(c).

**C7. Pair supply (§11) is fine but tight.**
* §10.1 gives X L^{−.144} distinct b.
* §8(i)'s exceptional set is X L^{−.14446+o(1)}, an absolute count over all b, so it cannot swallow the supply.
* Hence the pairs number ≥ X L^{.00046−o(1)} ≥ X L^{.00043}.
* The W-mass then pigeonholes to L^{−.21757−o(1)} > L^{−.2176}.

## D. Required fixes (by location)

* **F1 (§0, Label for §§10–12).** Replace the dependency sentence with the inputs §§10–12 actually use:
  * DENSE **§4** (not §§1–3), *extended to α<.5*;
  * COUNT §§2–4;
  * FLIP §3.1 uniform variant *extended to α<.5*;
  * COVER §§1–2 at input scale Y;
  * COSINE §3 (6) and §4 (7);
  * **CORREL §§1, 4–5 (4b)** at scale Y with general r. These are currently absent from this label and enter only indirectly through the §§1–3 label.
  * CHARGE §3; DUAL §§1, 3; THIRD §3; and §8(i) with its §§1–3, 7 Hughes adaptations.

  Name explicitly "rel. Lean-checked Dirichlet GRH (unrefereed)" and Hughes (unrefereed), per the STATUS convention. Do not leave them inherited.
* **F2 (§0, Triage).** Give §§10–12 their own triage, NULL (WAVES only). The single "NULL (partial sign input)" line predates the new headline result.
* **F3 (§0 Result, §§10–12).** Add the C1 comparison:
  * the path's minimum is b;
  * the two later transfers rise by L^{.385} in total;
  * the "net fall" stems from a prepared H with growth L^{.390}, near DENSE's .39033 ceiling.
* **F4 (§10.1, "Values exceed the listed bounds by >10⁻⁸").** This is false at (k,i)=(6,4), where the margin is 6.2·10⁻⁹. Either say ">5·10⁻⁹" or lower c₆₄ to .053078. Row 6 then still has margin ≈1.4e-6 in the .144q_k inequality, since τ·l₄·10⁻⁶ ≈ 1.9e-7.
* **F5 (§§11–12, COVER use).** State that COVER §2 is applied at input c∈(Y,2Y) with the same proof (CRT moduli gF² = p^{o(1)}), and that COVER §3's interval-inside-(1,b) exit is **not** used. Also give one sentence for COUNT §2 / FLIP at Y; the current "changes only the power-small rounding" is acceptable.
* **F6 (minor, §12).** Note r ≤ v (C5) where (16) is introduced. It makes the column/row count transparent.

## E. Falsifier screens

* The F1–F4 table in §0 is unchanged and still pertinent.
* §§10–12 make no claim about an integral triple, a bounded cap, or the last tied divisor. The d obtained is ≫1, so the screens are not engaged.
* No counterexample risk: these are existence statements of one chain per large p, conditional on the inputs.
