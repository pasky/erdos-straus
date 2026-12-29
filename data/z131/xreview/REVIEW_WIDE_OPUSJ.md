# REVIEW_WIDE_OPUSJ — hostile cross-lab review of WIDE §§10–12 (net fall over three transfers)

Reviewer: Claude Opus (Pi side agent z131-rwidej), independent of the Astra author.
Object: `notes/z131/WIDE.md` at `a772426e7` (diff `643c46606..a772426e7`: only WIDE.md changed: new §0 block, §§10–12).
Verdict: **ACCEPT-WITH-FIXES**. Proposed triage: **NULL (partial descent input)**. STATUS delta: none. Agreed.
No CLAIMED proof of ES. No major flaw found. The fixes below are about pins, labels and wording, plus one false numerical sentence that does not affect the proof.

## 1. What was checked (coverage)

| item | how | result |
|---|---|---|
| §0 new Result/Label/Scope | line by line against §§10–12 | scope honest; label pins incomplete (F1–F3) |
| §10 Net theorem: scales, ratios H/b, c/b, d/c, H/d, s and j bounds | by hand from X, Y=XL^.218, Z=XL^.385, m-range, COVER window | all correct |
| §10.1 6-band ledger: Σl, ℓτΣlα, A, all 21 table entries c_{ki}, 21 tangent points, derivatives, six row inequalities | mpmath, 50 digits, root finding of the convex minima (floating point, not interval) | all bounds hold; one sentence false (F4) |
| §10.1 logic: Δ bound from table, interpolation, contradiction giving X L^{−.144} | by hand | correct |
| α<.5 extension of DENSE §4 and FLIP §3.1 (F-only) | reread DENSE §4 and FLIP §3.1 at `5adf09fca` | no step uses α≥.5 (§3 below) |
| §11: a, σ−a, COVER parameters (.64299 vs τρ, .44545 vs .64299ℓ, window), pair count X L^.00043, preimage bound (11), (12) 1/3.1 tangent, (13) | mpmath plus hand | correct |
| §12: (14) both intervals, (15a), (15b) | analytic check, then grid over μ∈[0,.218] in steps of 10⁻⁴ with the actual rounding rule for r | correct; worst (15a) margin .0001386 ≥ .00013; worst (15b) value .16371 < .1645 |
| §12: CORREL (4b) at r, exceptional mass vs profile mass, sign-rank count (16), I≤.676, Δ≤.458, final lock | read CORREL §§1,5, COSINE §§3–4 at `51ae2e9cb`, DUAL §1 at `08b2b42d6`, COVER §§1–3; hand | correct, modulo the asserted X→Y rescaling (§4 R3) |
| level/credit/debt identities at locks 3 and 4 (with g\|c, d²≡−4pg mod N) | toy replay, 60 primes p≈10⁷, p≡1 mod 4; 693 lock-3 and 822 lock-4 instances, sympy `sqrt_mod`, gcd formulas only | all give (credit, debt) = (bs,c) and (cj,d) |

**Not checked:** the proofs of WIDE §§1–3, §7 and §8 (the all-split theorem §8(i) is **load-bearing** for §11 and has `Review: none`); Hughes, GRH, the CHARGE §3 lock, THIRD §3; minimality (as opposed to the identities) at the toy sizes, where the lock does not apply; effective onset (vacuous: L^.00025>8 and L^.0008>8 are needed at the COVER windows); priority. I checked DUAL §§2–3 only through COSINE §3's restatement. Scratch: one `mktemp -d` directory, three scripts each <90 s, <3 GB ulimit, one process.

## 2. §10.1 ledger: independent replay

* `Σl_i = 1.000000` (exact). `ℓτΣl_iα_i = .3903256 > .39032`. `A = .1308896 < .130890`.
* For every k and i≤k, the convex function `f(t)=D(α_i)+D(t−α_i)−q_kD(t)` (f″ = 1/(t−α_i) − q_k/t > 0) has its minimizer within 5·10⁻⁷ of the listed tangent point. Its derivative at the listed point is < 4.9·10⁻⁷ in absolute value (claimed <10⁻⁶). min f ≥ listed c_{ki} in all 21 cases. Diagonal entries (c_{kk}=0) have minima 1.3·10⁻⁵, 6.0·10⁻⁶, 1.9·10⁻⁶, 6.5·10⁻⁷, 8.6·10⁻⁷ and 2.5·10⁻⁸, all positive.
* Row inequalities `.144q_k+τΣ_{i<k}l_ic_{ki} − (A+.000014)`: +8.97e−4, +7.19e−4, +4.63e−4, +2.25e−4, +7.18e−5, **+1.51e−6** (row 6). They are valid. Row 6 is tight: the effective margin over the needed `A+.00001+10⁻⁶` is about 4.5·10⁻⁶.
* Logic. H_α(t)−1 = D(t)−D(α)−D(t−α) is verified symbolically. Blocks with t′<α contribute −1 ≤ (1−q_k)D(t′)−c_{ki}, since every c ≤ .2713. Prefix blocks in bands i<k are complete, which gives the −τΣl_ic_{ki} term. Then min(L^{−.144},L^{−I}) ≤ L^{−.144q_k−(1−q_k)I}, which gives the per-profile cost L^{−(.144q_k+τΣlc)+10⁻⁶}. Summing over the L^{o(1)} profiles, together with COUNT §2's tail (W-cost L^{−1}) and FLIP's O(L^{−100}) set (by Cauchy with the L^6 second moment), gives ≤ L^{−A−.00001}. This contradicts DENSE §4 (4) at B=1, Z=L^.390 (requires Cℓ>.390+ε: .39032 suffices with ε<3.2·10⁻⁴). Conclusion |arrivals| ≥ X L^{−.144}: **sound**.

## 3. The α<.5 extension (the main new hypothesis risk)

DENSE §0/§4 and FLIP §3.1 state their profile range as α∈[.5,1], and DUAL does the same. I reread both proofs:
* DENSE §4: the random-translation root argument needs only J=Cw, grid denominators ≥L²⁰ and BZ ≤ L^{Cℓ−ε}. The block sum (Σ2/r)^j/j! with Stirling gives `Σh_ia_i(1−log a_i)` for every a_i>0. DENSE itself says .5 "is not a threshold for the root argument". **OK.**
* FLIP §3.1 (F-only uniform variant): the bound `R_i=binom(m_i,⌊αh_iw⌋) ≤ L^{e_i}`, `e_i=h_iH_α(t_i)` is the generic entropy bound. `Σe_i≤Cℓ` holds because the entropy is at most t log 2. Pivot saving and summation by parts (`Σd_i(e_i−h)≤qΔ`, which needs only Δ≥0 and d_i nonincreasing) contain no α. Tolerance 10⁻⁶ needs widths ≤5·10⁻⁷, and h′≤10⁻⁷ satisfies this. **OK.**

So "no lower bound on α needed" is correct, but WIDE asserts it in one sentence. The input notes still advertise [.5,1], and their reviews covered only that range (F5).

## 4. §§11–12 stress points

* **R1 (11) preimages.** n squarefree: there are no primes ≤ z (from I), none in (z,Z₀] outside 𝓜 (from M), and 𝓜-squares and squares ≥L²⁰ were discarded. Then n = P_n·Q_n with Q_n | F(c), Q_n built from primes >Z₀, so 2^{O(r)} = L^{o(1)} choices off the exceptional set. P_n is a ρ-profiled divisor of F(c) in O(w) dyads. There are L^{o(1)} values of s per n off the set where n+1 has ≥r small primes, and b is determined. The exceptional c are paid by Cauchy with COSINE (7) extended to 2Y. **Sound.** Remark: the stated "reason for insisting on every prime splitting" is misplaced (F6).
* **R2 order of choices.** The profile and then r are chosen after the actual c-set is fixed by §11. Only the CORREL exceptional set at the *selected* r is charged, against that profile's mass L^{−.2177−Δ}, via (15b): .1645 < .166 + margin. CORREL's exceptional sets are not removed for all ~6000 grid r at once, and this is correct: at r≈.406 the CORREL exception has size L^{−.2196}, which could exceed a profile with Δ>0. COVER's L^{−30} sets are removed for all r. **No circularity.** Saying this ordering explicitly would help (F7).
* **R3 rescaling X→Y.** CORREL §§1,5 and COVER §2 are stated at X=p^.05 and used at c∈(Y,2Y), Y=XL^.218. The adaptation (band start (log Y)^.05/2, CRT at p^{o(1)} moduli, Q-range) is asserted, not written out. I find it plausible because all parameters are p^{.05+o(1)} with fixed slack. I have not checked Hughes-level uniformity.
* **R4 (16).** This matches COSINE §3 (6) with a c-list in place of a b-list, the full F profile retained, and an N-list with exact ⌊rw⌋ 𝓜-count. The exponent −D(v)−I−D(r)−(v−r)ℓ+3η is conservative (COSINE has +η). Squared non-𝓜 primes of N are handled by DUAL's valuation-vector formulation, and the f≤√N complement still works. The rank criterion (l/N)=1 for l|c holds because N≡−1 mod l and N≡3 mod 4. The target lies in the hyperplane because (−p/N)=−χ(N)=1 for p≡1 mod 4. **Sound.**
* **R5 locks.** c may exceed n when s is small (n≈4X<Y). The note's periodic lifting covers this, and the identities and k<p, k≡3 mod 4 hold. The toy replay confirms the identities. CHARGE bounds: Gu² ≤ p^{.2+o(1)} at all four levels. Distinct debt ranges force distinct levels. **Sound.**
* **R6 (13)/(14).** D(v) ≤ μ − .0003 + η + o(1), so μ ≥ 0 and μ ≤ .218 (the o(1) is absorbed as stated). (14) first interval: min 1.1(1−2^{−1/1.1}) = .514227. Second interval: −.512526 at μ=.218, which is tight but fine for the needed −.512. Shared endpoint: −.51534. Rounding: |log(r/2)| ≤ 1.5945. **Correct.**

## 5. Required fixes (by location)

* **F1 §0 Label (§§10–12):** the stated inputs are "DENSE, COUNT, FLIP, COVER, COSINE and CHARGE inputs of §§4–6". This omits what §§10–12 actually use: **DENSE §4** (variable profiles), **COUNT §4** (per-block extension) and **COSINE §3 (6)** (§§4–6 use only DENSE §§1–3, COUNT §§1–3, COSINE §4). It also omits **CORREL §§1,5 incl. (4b)** with its Hughes/GRH dependency. That input is used directly in §12, not via WIDE §1. Add these, with section and hash.
* **F2 §0:** state that §11 depends on the unreviewed §8(i) (and through it §7). As written the label reads as if only external inputs were open.
* **F3 §0 links:** FLIP, COSINE, CORREL, THIRD and DUAL do not exist at `notes/z131/` in the `a772426e7` tree. Add COUNT's sentence "links resolve upon integration" or equivalent.
* **F4 §10.1 numerics:** "Values exceed the listed bounds by >10⁻⁸" is **false for c₆₄**: min .0530790062, listed .053079, excess 6.2·10⁻⁹. Change it to ">5·10⁻⁹" or list c₆₄=.053078. The proof is unaffected.
* **F5 §10.1 "Extension and constants":** add one sentence explaining why FLIP §3.1's and DENSE §4's [.5,1] ranges are inessential (generic entropy bound for binomials; α-free pivot and summation by parts). Say that these extensions are new to WIDE and unreviewed in their source notes.
* **F6 §11 "Preimages":** the comparison (11) uses that n has no primes ≤Z₀ outside 𝓜 and is squarefree. Splitting is what permits g=1, and with it COVER without a bank. Reword "the reason for insisting on every prime splitting".
* **F7 §12:** "(fixed K bands in 𝓜)" can be confused with §1's growing K=⌊√w⌋. Write "CORREL's fixed K=K(1)". Also state explicitly that the CORREL exceptional set is charged only at the selected r, after the profile is chosen.
* **F8 §0 Triage/screens (optional):** use Triage "NULL (partial descent input)" for the §§10–12 result. Add one screen line for it, e.g. F1: all-split n with χ(n)=−1 is impossible at a square p.
* **F9 commit wording (no action in the note):** the commit says "two intervening rises", but the rises are the last two transfers.

## 6. Assessment

The new result is a correct bookkeeping consequence of its inputs. One drop by L^.39 prepares a small b, and the debt then rises by L^.218 and by L^.167, ending a factor 4L^.005 below H. The construction does not decrease a minimum over levels, and the note says so. The novelty is the use of the all-split theorem: g=1 at the second transfer removes the D-bank, and the c-side W-mass is paid through exact profiles (I, Δ) rather than a worst-case exponent. The numerical margins are thin but verified: row 6 of the ledger has 1.5·10⁻⁶ spare, (15a) has 8.6·10⁻⁶ spare and (14) has 2.6·10⁻⁵ spare. The real open risk lies in the unreviewed inputs (WIDE §§7–8, the Y-scale CORREL adaptation), not in §§10–12's deductions.
