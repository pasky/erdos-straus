# REVIEW_BYPASS_OPUS — independent hostile review of `notes/z133/BYPASS.md` at 6b0d72e65

Reviewer: Claude Opus (cross-lab review of Astra-authored work). The diff `64dabdfcc..6b0d72e65` adds only the note
(144 lines). There are no scripts and no data, so nothing is replayable from the lane itself. Every replay below is the
reviewer's own work, done in a `mktemp -d` scratch directory with `uv`, `ulimit -v 2000000`, `timeout 45` and one process.

## Verdict

**ACCEPT-WITH-FIXES** (minor fixes; no substantive error found). Triage **BARRIER-SCOPED** agreed. STATUS delta: none,
agreed. The deductions I could check line by line (§§1, 2, the lift interface, the ★ plant, Dickson admissibility, §5) are
correct. Toy replays confirm §1(1), the cap support claim, the §2 reduction of X/Y completions to atoms (including the
tail and p-exponent bookkeeping) and the §5 construction. The §3 moment bound and the §4 a-tuple potential are
**plausible and structurally correct**. §3 is too compressed to certify at the level its PROVED label implies.

Nothing here is a CLAIMED proof of ES, and the note does not claim one. Its scope (existence of special p, prefix
obstruction, not ES) is honest.

## Coverage: what I checked and how

| item | method | result |
|---|---|---|
| §1 face table (r≡3 mod 4, X/S/Y forms, p∤KC) | hand + exhaustive over x for 10 primes p≡1 (8) | ✓ |
| §1 test (1): t²∣r, uv∣N, (hj,m)=1, h²v+j²u≡0 mod m | hand + brute force: 20,692 reduced two-square completions (h,j≤11, r<60, 15 primes, all 3 faces) | ✓ all satisfy (1) |
| S face: p divides exactly one of u,v (no i=0) | same brute force | ✓ |
| Jacobi consequence (uv/m)=−1 | same | ✓ |
| cap (2): my−N supported on N, W≡−1 mod m, digit bounds | hand + 397 capped completions | ✓ |
| §2 X/Y reduction to (2): tail ≡(p/4D)^w (X), (1/4D)^w (Y), i=i_p+w (X) / i=i_p=0 (Y), extra test mod 4D, (m,D)=1, \|z_s−wb\|≤Jb | brute force on 36,636 X/Y completions, M=30, 60 primes; 36,300 had a common tail digit and all reduced to valid atoms | ✓ |
| §2 "unit squares fail": i=0 ⇒ p is a nonresidue at some odd prime of D; i≠0 ⇒ at some prime of Dm | same data | ✓ |
| §2 reciprocity step (s/m)=1 from −m≡t⁻² mod 4s, including s=2 (m≡7 mod 8) | hand | ✓ |
| §1 direct-lift interface: k∣b+αdh² (α=1 II, p I), (h,b)=1, (h,k)=1; 4Gdλ=1+n / 1+pn; nb=pλ+dh² / λ+dh² | hand + exhaustive numeric check over (G,d,h,type) | ✓ |
| ★ plant: p=4·1·A·B−1−A with A=(p+1)/f, B=(f+1)/4 | hand + numeric (p=4201, f=11) | ✓. The ★ solution sits at S-label r=f>M and X-label r=1+A>T (third coordinate has r>p), so it is consistent with the prefix exclusion |
| §4 Dickson admissibility (units at s≤M by precision, at f since 3≤r<f, forms < s elsewhere, distinct roots −r, −1/r, 0) | hand | ✓ |
| §5 identity, reducedness, Dirichlet approximation, δ-parity, sieve over increments, hj≤q^{1+o(1)}, both roots growing | hand + the note's construction implemented exactly for 8 primes q∈[10³,1.6·10⁵], p>q² | ✓ every time; hj/q between 24 and 139 (the log-q start offset), 1–3 increment trials |
| §5 lift remark: q x=pC+h′², (x,h′)=1, k<p | hand | ✓ |
| §3 (5): τ(u)^a ≤ u^{η/(CJ²)}·exp(exp(O(J²))) | hand | ✓ |
| §3 S-case block argument, X/Y i=0 block argument with A x^{\|b\|}+B, unit-root counts, core Euler product | hand, sketch level | plausible; not expanded to a full proof |
| §3 → V^{o(1)} conversion needs exp(O(J²))≤(log V)^{1/4}; J²=O(c² log₂ℓ) | hand | ✓ (this is the source of E≍√log₂ℓ) |
| §4 start bound: AM-GM, free sums of other periods, (1+v)^{a−1}/φ(s^v) local cost, Cauchy with (3) at 2a | hand | ✓ ⇒ H^aV^{−(a−1)+1/5}; with H=ℓ^{1−ε}, V≍ℓ/2, a>4/ε the tail is ℓ^{6/5−aε+o(1)}=o(1) |
| §4 step: q-part of potential exactly (8w′)^a ⇒ w′≤1/8; later terms have expectation ⅛ ⇒ Markov ≤1/8; good set ≥1−¼, ∩ required Legendre class ≥¼ | hand, compared with BLIND §3 (a=2 version) | ✓ |

**Not checked:**
* The comparative claims in "Approach and gap" about PAYMENT A/B exponents (1/9, 1/3) and REMDESC §22. I checked only that
  PAYMENT A's statement (prefix through exp(q^δ) at cap ≤c√log₂q) agrees with the note's description.
* PAYMENT §2's core split and BLIND §3 beyond what is quoted. BYPASS relies on their *methods*. I re-derived the a-tuple
  version myself; I did not re-audit BLIND.
* A full ε–δ expansion of §3, in particular the X/Y i=0 tail, uniformly in R and V. See the priorities below.
* Any asymptotic statement numerically: ℓ must be huge, so no toy can test the theorem itself, only its algebraic
  reductions.

## Focus 1: simultaneous application across faces

Terminology first: BYPASS has **three** faces (X, S, Y) plus the CHARGE direct-lift interface. BLIND's "seven families"
are not used here. If the brief's "7-face" meant BLIND's families, BYPASS makes no such claim.

The simultaneous application is sound:
* One menu contains the S, X and Y rows for **all** m, t, D, digits and both completion types. Cap (2) enters through
  the digit range J=4+4E.
* (3) bounds the union. The Minkowski step over the O(J²H log H) index choices costs only (J² log H)^a=V^{o(1)}.
* One profinite P avoids every atom. The X/Y atoms are indexed by an arbitrary D with (m,D)=1, so the menu does not need
  to know which D is the actual M-smooth part of K_r for each r. A hit for an actual r≤T yields a menu atom whose period
  divides 4Dm or m (all primes ≤M), so it is fixed by the finite precision.
* The Dickson tuple has 2·#{r≤T} + 1 forms with pairwise distinct roots, so it is simultaneous for all r at once.
* The lift interface reuses the same menu (j=t=1). Its complementary branch lands on S (type II, word d/(pλ), C=Gdλ
  smooth, **unconditional**) or on Y (type I, word d/λ, tail of K, which **needs Dickson or a common digit**). Fix 3.

## Focus 2: largest-prime distortion (§4)

This is the heart of the note and I find it correct. Why it works: atoms whose period has largest prime q carry total
Haar weight ≈ H·q^{o(1)}/q. That is below 1/8 exactly when H < q^{1−o(1)}, and q > ℓ/2 > H = ℓ^{1−ε}. The a-th moment
potential turns this per-prime bound into a controllable invariant: copies after the first each save a factor V. The
exponent 1−ε is therefore natural, and §5 shows that it is sharp at label ℓ≡3 (4). Specific checks:
* "Exactly (8w′)^a": correct, because ordered tuples with repetition are included and compatibility at q is not tested.
  Terms ending at q have no unrevealed cofactor primes.
* The expectation of a later term is exactly ⅛ of its current q-factor under Haar on Z_q^*. This is correct beyond b. In
  the square-conditioned start the expectation is ≤ c_s/φ(s^v) with c_s ≤ 6 < 8, so the potential cannot increase in
  expectation.
* Legendre requirements beyond b (squares on (b,ℓ), a nonsquare at ℓ, free afterwards) fit inside the ≥¾ good set:
  ½−¼ = ¼ > 0. Avoiding exact zeros of P+mt² and Pmt²+1 costs measure zero.
* Only finitely many steps (through M) are actually needed, so "persists forever" is more than required.
* Why the note needs it: if P were simply square everywhere except at ℓ, the S atoms at m=ℓu would carry weight
  ≈ H·log T/ℓ, which is unbounded in T. Adaptive choice at the largest prime is what makes T arbitrary. The note's "use of
  a profile avoiding every period is material" is correct.

## Errors and required fixes (by location)

1. **§4, "a local square subgroup has index at most four"**: false at s=7. Conditioning on 1 mod 840 gives the subgroup
   1+7Z₇, which has index 6. At 5 the index is 4 and at 3 it is 2. The stated bound 8^{ω(D)}/φ(D) still holds because
   6 ≤ 8. Fix the justification ("index ≤ 6 at 7, ≤ 4 elsewhere").
2. **§2 table, row Y, "4Dm otherwise"**: on Y one always has i=0, because p∤N and 4K≡1 mod m, so no p-power is collected.
   The i≠0 Y atoms are a harmless superset, but the text should say so. The same applies to "On X,Y with i≠0" in §3. (My
   first replay wrongly gave Y an i=w and failed, which shows that the bookkeeping difference matters to readers.)
3. **§1, direct-lift interface, "Thus the same exclusion holds for every lift with complementary n≤T by (1) on S or Y"**:
   state that the S branch (type II) is unconditional, because C=Gdλ ≤ (T+1)/4 is M-smooth. The Y branch (type I)
   inherits the Dickson/common-digit hypothesis on the tail of K=(pn+1)/4.
4. **§0 Result sentence**: rewrite the quantifiers explicitly. Suggested: "For every ε>0, every sufficiently large prime
   ℓ and every T≥ℓ there are infinitely many primes p≡1 (840) with least nonresidue ℓ and ★ such that, at every r≤T, …".
   "For every large prime least nonresidue ℓ … can miss" reads as a universal statement about p.
5. **§0 Label**: PROVED is acceptable only as "PROVED (sketch-level in §3; cross-review owed)". The decisive estimate (3),
   above all its X/Y i=0 tail, is a compressed paragraph-level argument with several "absorb"/"suffices" steps. Also put
   in the label line that it depends on the *methods* of BLIND §3 and PAYMENT §2, as the scope line already says.
6. **§4 "Actual primes"**: add one sentence saying where the planted ★ solution lives (S-label r=f>M, X-label
   1+(p+1)/f>T, third coordinate with r>p). This pre-empts the obvious objection that the Dickson clause ("ordinary
   integral solutions excluded") contradicts ★.
7. **Notation collisions** (form): b means ⌊ℓ/2⌋ in §4, a valuation exponent in §§1–3 and CHARGE's cofactor in §1. D means
   the smooth part, §5's (h²+pj²)/q and CHARGE's D. T means the prefix bound and also CHARGE's T₀. Rename at least
   b=⌊ℓ/2⌋ (to B₀ or similar) and §5's D.
8. **§1 Theorem, M=10T²**: the factor and the square are unexplained. M≥T suffices for the arguments given. Either justify
   the choice or simplify it.
9. **Optional, §1 unconditional X/Y**: unlike PAYMENT A, BYPASS does not arrange a squarefree tail; Dirichlet alone does
   not give one. So "if the part of K above M is squarefree" is an unrealised hypothesis, and the unconditional X/Y
   content is only "every completion fails the common-digit test". Say so, or add the squarefree sieve if it is wanted.

## Challenges and debate points (no fix required)

* **How much content the unconditional part has.** On S it is a CRT-type avoidance of a finite union of classes, with the
  ℓ^{1−ε} root product as the new quantitative content. On X/Y it excludes only common-tail-digit completions. The full
  "every factor separately" statement is Dickson-conditional. The note scopes this correctly, and the triage
  BARRIER-SCOPED is right. It is not BARRIER-BROAD: it is an existence-of-bad-p statement for prefix tests and is silent
  on unrestricted low-debt solutions.
* **Sharpness** holds only on S at label ℓ≡3 (4). For ℓ≡1 (4) the lower bound has no matching upper bound. §0 states
  this correctly; §5's "even allowing arbitrary T" is fine.
* **Relation to PAYMENT A** (same cap scale E≍√log₂ℓ, prefix only through exp(q^δ)): BYPASS extends the prefix to an
  arbitrary T by replacing PAYMENT's selection with BLIND-style distortion, and adds two-square completions. This is
  consistent and a genuine extension of the z86 record line. It concerns methods only; nothing changes for ES.

## Hand-verification priority for the director

1. §3, X/Y i=0 tail: the block argument for τ(F)^{2a} with F=Ax^{|b|}+B, the count of roots modulo d, and summing over
   dyads of the maximal group. This is the only estimate where m is not part of the period. Highest risk.
2. §4 start bound (AM-GM plus the lcm local factor (1+v)^{a−1}/φ(s^v)), and the final exponent 6/5−aε.
3. §3's passage from (4) to smooth n (Rankin at 1/log 2V, starting at log R=(log V)^3): fine, but check the uniformity
   in V when H and J are fixed by ℓ.
4. Items already replayed (§§1–2, lift, ★, Dickson, §5) are low priority.

Replay scripts were scratch only (`/tmp/bypassrev.*`, not committed, per brief). They are reproducible from the
descriptions in the coverage table.
