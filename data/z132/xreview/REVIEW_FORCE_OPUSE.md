# Hostile review E of z132 FORCE at 967658814 (focus: new §4, sign lemma, one-stage Dickson, PUSH)

Reviewer: Claude Opus (Anthropic). The author is Astra (OpenAI), so this is a cross-lab review. Read from
`git show 967658814:notes/z132/FORCE.md`. The diff `56c7c4578..967658814` touches only that note: there are no scripts and
no data.

## Verdict: ACCEPT-WITH-FIXES (scope and form; no mathematical gap found)

* **No CLAIMED proof and no major flaw.**
* **§4 label.** PROVED relative to Dirichlet, reciprocity, CRT, fixed-AP PNT, Mertens and Bombieri–Vinogradov. The label
  is **correct**, and so is the pre-sieve progression version.
* **§§1–3.** CONDITIONAL on Dickson. The label is correct, but it overstates the requirement: one Dickson use suffices for
  §1's statement (§2 below).
* **Triage and STATUS.** Triage BARRIER-SCOPED is agreed. STATUS delta none is agreed. The result should become one
  FRONTIER §6 line, merged into the least-nonresidue/inverse-shift trap cluster, as reviews B and C of 56c7c4578 also
  recommend.

## 1. Line-by-line check (by hand)

**Sign lemma (§1), including the powers of 2.**
* `(m,ab)=1` follows from `m|ap+b`, `(a,b)=1` and `b<p` alone. The congruence then gives `r∤y` for `r|ab`. ✓
* We have `χ(m)=(p/M)=(−ab/M)`, by `p≡1 (8)`, reciprocity and `p≡−b/a (M)`. ✓
* **y odd.** Then `m≡3 (4)`. For odd `r|ab`, `(r/m)=(m/r)(−1/r)=(−m/r)=(α/r)`. When `2|ab`, `8|4ab` and `m≡−α≡−1 (8)`,
  so `(2/m)=1`. ✓
* **y even.** Then 4|m, so a and b are odd. Also `4|a+b`, which gives `ab≡3 (4)`. Hence `(−ab/M)=(M/ab)`. If e is odd
  then `e≥3`, so `8|a+b` and `ab≡7 (8)`. ✓
* (2) is correct for both α. Note that `y≡0` cannot occur: it would need `ab=1` and `4|p+1`.

**Common factors (§1).**
* `s²|m` holds. So does `N≡−α(y/s)² mod 4(g/s)²AB`.
* `(N,g/s)=1`: a common prime would give `rs|(g,y)`.
* `s²N|g(Ap+B)` gives `N|(g/s)(Ap+B)`, hence `N|Ap+B`. ✓
* The new complement `ds²/g` adds only primes of `s≤Jℓ`. So the reduction preserves small support on either side, as
  §4.1 says. ✓

**Transfers.**
* Type I at full credit gives `ka=1+pdy²`, so `k<p` forces `d<a`. ✓
* The quotient-h Type II case is (1) at `(h,1)` with α=1. This is exactly PUSH (3) (`4hG=m+y²`, any y). PUSH (4) is the
  case `h=5`, `m≡11 (20)`. ✓

**§4.1, the three cases (coprime pairs, `ab≤Jℓ`).**
* **Least nonresidue ℓ.**
  * `p≡1` modulo every `q≤B₀`, and p is a square unit at every other `q≤B₁`, `q≠ℓ`. Together with `B₁>2Jℓ`, all primes
    below ℓ (and up to B₁) are residues.
  * `χ(ℓ)=(C/ℓ)=(ℓ/C)=(2/C)=−1`. ✓
* **Case A** (`ℓ∤ab(a+Cb)`).
  * `ap+b≡(a+Cb)/C≢0 (ℓ)`.
  * Small-supported divisors use primes `≤B₁` other than ℓ, so they are χ-positive. Also `χ(ap+b)=χ(b)=1`.
  * So `χ(m)=1` against (2), on either side. ✓
* **Case B** (`ℓ|a+Cb`).
  * The enumeration onto (4) is correct: `max(a,b)≥cℓ/(C+1)` gives `min≤N`, and `c≤N` for large ℓ. The two kinds cannot
    coincide.
  * `r_i|L_i(ℓ)∈{a,b}`. The squares at `r_i` are as follows:
    * all `q≤B₀`, since `r_i≡−1 mod 8∏q` and `r_i≡3 (4)`;
    * ℓ, since `ℓ≡z_i` and `z_i` is a ratio of primes `≤N`;
    * p, which is a square unit by CRT;
    * `ap+b`, since it is `≡e_i` or `e_i p`.
  * The CRT avoidance at `(B₀,B₁]∖{ℓ}` removes every other small prime. So m is a square at `r_i`, but `−1` and `−p` are
    nonsquares there. ✓
  * The avoidance count `≤2N²+2J²<(q−1)/2` is fine for `q>B₀`.
  * When `q|b` there is also no condition, since `ap+b≡ap≢0`. The note only says this for `q|a`.
* **Case C** (`ℓ|ab`).
  * Only `(jℓ,e)` and `(e,jℓ)` occur, with `je≤J`.
  * `ℓ∤ap+b`.
  * `C∤ap+b`, since `2e+j≤3J<C`.
  * The remaining primes are `≤B₀` and `≠C`, so they are χ-positive and squares mod ℓ (`ℓ≡1 (8)`, `ℓ≡1 (q)`).
  * **ℓ|a:** χ(m)=+1 and m is a square mod ℓ. This is against α=1 (χ) and against α=p (`(−p/ℓ)=−1`).
  * **ℓ|b:** "χ(m) equals m's sign mod ℓ". This is against α=1 (`−1` is a square mod ℓ, but negative χ is required) and
    against α=p. ✓
  * All four subcases are correct.
* **Activation.**
  * `(ℓ−C)p+1≡0 (ℓ)`, and no smaller h has ℓ.
  * The least active price is `(2ℓ−1)/C`, from the ray `e=1,c=2`.
  * The rays `e=2,c=1` and `e=c=1` die by `C≥5`.
  * The noncoprime cases are cheaper-or-equal and inherit their activation from (A,B), since `g<ℓ`.
  * All of these are correct in the small-support sense the note states. The note honestly flags large negative primes. ✓
* **★.** `4R·((p+R)/f)·((f+1)/(4R))−R−(p+R)/f=p`. f divides no tested `ap+b`, because `0<aR−b<f`. ✓

**§4.2, sieve.**
* `ρ(q)≤K`, and the classes are reduced. `g(q)≤K/(B₁−1)<1/2`.
* **Bins.** `λ_i≤2K` and `P_i≥e^{−2λ_i}≥e^{−4K}`.
* **Truncations.** `n_i` is even, and `U_i−L_i=binom(#events,n_i)≥0`. The bound `E≤(eλ/n)^n` holds.
* **Telescoping.** The pointwise inequality is valid: write
  `∏U−∏I=Σ_i(U_i−I_i)∏_{j<i}I_j∏_{j>i}U_j`, with `0≤I_j≤U_j`.
* **Support.** `Σ2^{−i}n_i=200K+400≤600K`, and `Z^{600K}=(2X)^{.06}`. The coefficients are `O(#bins)=O(log log X)`.
* **Errors.** The BV plus Cauchy–Schwarz error is `X(log X)^{(K²−A)/2}·loglog X`, against a main term
  `≫_K X(log X)^{−K−1}`. ✓
* **Gap (gloss, F5).** The note passes from `ΣE(U_i−L_i)/P_i<1/2` to "expectation ≥½∏P_i" without bounding
  `∏_{j≠i}EU_j≤∏(P_j+δ_j)≤e^{1/2}∏P_j`. This is harmless, since the sum is about `e^{−286K}`, but one clause is owed.
  Citing the fundamental lemma would also do: the sieve has dimension `≤K` and `s=700K`.

**One-stage Dickson alternative (end of §4.1).** Checked, and correct.
* Fix all valuations through B₁, keeping `v_ℓ=1` on the forced rays.
* Then `{p}∪{Q_{a,b}}` is admissible:
  * at `q≤B₁` all the forms are units;
  * at f, `ap₀+b≡b−aR≢0`;
  * at `q>B₁>2K+2`, which exceeds the number of forms, no slope vanishes.
* In each `md=F·Q`, one side omits the prime Q and is B₁-supported, and the B₁ version of the proof applies.
* It also retains the **full** activation profile over all divisors:
  * for `h<ℓ−C` and other inactive pairs, F is χ-positive and `χ(ap+b)=χ(b)=1`, so `χ(Q)=1`;
  * for active pairs, Q carries the sign as in (7).
* So §1's theorem as stated, including the profile `h=ℓ−C` and price `(2ℓ−1)/C`, needs **one** use of Dickson. The second
  use (§2, ℓ with prime R's) only buys the exact shape (7), with `p≡1` at all small primes.

## 2. Independent replays

These were run in the scratch directory `/tmp/force_rev.y0xodl` (created with `mktemp -d`), with `uv`, `ulimit -v 2e6`, one
process and runs under 15 s each.

1. **Sign lemma, (2), and `(m,ab)=1`.**
   * Scope: all primes `p≡1 (8)` below 2500, all coprime `ab≤40`, every divisor m of `ap+b`, both α, and y over a full
     period mod 4ab.
   * There were **22,568 solvable (m,α) instances, of which 10,958 had even-y solutions. 0 failures.**
   * **Common-factor reduction:** 24,494 noncoprime (m,y) instances. In every one, N divides `Ap+B` with the reduced
     congruence. **0 failures.**
2. **Elementary baseline** (not stated in the note). For every `p≡1 (8)` and quotient `a<ℓ(p)`, (1) at `(a,1)` with α=p
   and `d<a` is impossible. The reason is that χ(m)=−χ(a)=−1, while d and ap+1 are χ-positive.
   * Checked at all **54,071 primes `p≡1 (8)` below 3·10⁶: 0 violations.**
   * At `a=ℓ` the condition **is** met at every one of these p.
   * So §4's Type I statement is exactly a J-fold extension of a trivial bound. Without the constructed local digits, the
     bound is sharp for (1).
3. **(4) enumeration and prices** at actual primes ℓ (≡1 (8), ≡1/2 (C)):
   * `(J,C,ℓ)=(1,5,10193)`, `(2,11,10313)` and `(3,13,10433)`.
   * Every coprime pair with `ab≤Jℓ`, `ℓ|a+Cb` lies on (4) with `c,e≤N`.
   * The least price is exactly `(2ℓ−1)/C`, and the first inverse shift is exactly `ℓ−C`.
   * The `ℓ|ab` counts are 2, 6 and 10, all `≤2J²`. ✓
4. **Toy of §4.1's case logic on real primes.**
   * Setting: `p≡1 (8)` below 4·10⁶, J=1, least nonresidue `ℓ≥5`, and every prime `≤2ℓ+1` other than ℓ a residue. There
     are 7,222 such p.
   * **Case A:** 62,415 pairs, **0** (1)-hits with m or d `B₁`-supported. ✓
   * **Cases B and C without the construction's extra digits:** hits in 13,642 of 13,755 and 14,444 of 14,444 pairs. So the
     `r_i` and `ℓ≡1 mod q` prescriptions are genuinely needed.
   * **Case B with its hypotheses imposed** (prime `r|ab`, `r≡3 (4)`, with p, ap+b and all small primes squares at r):
     62 instances, **0 hits**. ✓
   * **Case C** could not be instantiated. At small ℓ, `χ(3)=1` forces `3|ℓp+1` whenever `ℓ≡2 (3)`, which is why the
     construction imposes `ℓ≡1 (q)`. It is covered by hand only.

**Not checked:**
* Any actual instance of the full construction. That is infeasible, since `p>M≈e^{B₁}` with `B₁>2Jℓ`.
* §§2–3's Dickson construction, beyond what overlaps with the above. Three earlier Opus reviews (OPUS, OPUSB, OPUSC) cover
  it.
* The sieve constants beyond the hand bounds above.

## 3. Hostile points and scope

* **H1 — PUSH (4).** The §4.3 phrase "It does not exclude a fixed power-sized m-window such as PUSH (4) simultaneously for
  all growing ℓ" wrongly suggests that it might for fixed ℓ. It never does:
  * PUSH (4) has `m≥p^{.1}` and `d≥p^{.876}`, both far above `Z_p=p^{1/(10000K)}`;
  * §4 is consistent with PUSH's branch at every ℓ;
  * only §§1–3 (Dickson) empty PUSH (3) or (4) on the trap primes.
* **H2 — Type II after the sieve.** Unconditionally, Type II is only constrained by `k<1+(p+1)y²/Z_p` and
  `m<(ap+1)/Z_p`. The note's scope sentence is honest, but the §0 Result line "(1) requires a prime on each side" invites
  an over-reading. Add "this does not exclude full-credit Type II at any price ≥ 1".
* **H3 — regime.** On every trap prime, `ℓ<(log p)/(2J)`. So the window `ab≤Jℓ` is `<(log p)/2`. Also:
  * `Z_p` is non-trivial only when `log p≫10⁴K≈10⁴Jℓlog(Jℓ)`;
  * the sieved set has relative density 0 (count `≍X/(log X)^{κ+1}`, κ = number of coprime pairs);
  * the pre-sieve progression has density `1/φ(M)`, which is about `e^{−2Jℓ}`.

  None of this is in §0. Review B's F1 requested it for §§1–3, and it applies equally to §4.
* **H4 — Dickson count.** §0 says "two successive uses" for §§1–3, but §4.1 shows one suffices for §1's statement (§1
  above). §0 currently undersells the conditional result and does not mention the variant.
* **H5 — fixes from earlier reviews not applied.** The fixes from the three reviews of 56c7c4578 were not applied at
  967658814:
  * "hard prime" and ★ are undefined;
  * the `min(a,b),c≤N` proof is missing in §2;
  * the `ℓ|b` price remark is missing;
  * Review says "none".

  These remain owed. They are listed here only as carried, not as new findings.

## 4. Required fixes, by location

1. **§0 Result (§4) and Scope:**
   * Add the regime (`ℓ<(log p)/2J`, `Z_p` nontrivial only at `log p≫10⁴K`).
   * Add the densities (sieved set: density 0; progression: `1/φ(M)`).
   * Add "direct levels `k<p`" to the Type I sentence.
   * Add "no exclusion of full-credit Type II at any price" (H2, H3).
2. **§0 Label:** state that §1's theorem, including the activation profile, holds under a **single** Dickson use via the
   §4.1 alternative. §§2–3's second use gives only the exact profile (7) (H4).
3. **§4.3:** replace the PUSH (4) sentence with "§4 never excludes PUSH (4)'s window: there both m and d exceed `Z_p`. Only
   §§1–3, under Dickson, empty it on these primes" (H1).
4. **§4.1:** add one sentence stating the baseline: full-credit Type I quotients are `≥ℓ(p)` at every `p≡1 (8)`, and the
   section extends this J-fold. Optional, but it clarifies the novelty.
5. **§4.2:** add the clause `∏_{j≠i}EU_j≤e^{1/2}∏_{j≠i}P_j` (or require the sum `<1/4`), or cite the fundamental lemma.
6. **Minor wording and notation:**
   * §4.1 should say "when `q|ab` there is no condition".
   * "f>max|aR−b| over all coprime `ab≤Jℓ`".
   * "B₀ sufficiently large for Mertens": it is B₁ that matters.
   * N is used both for `m/s²` (§1) and for `(C+1)J` (§2).
   * Z is the prime variable in §2 and the sieve cutoff in §4.2.
   * The "Alternative under Dickson" paragraph should be moved to its own subsection, or to §3's end.
7. **§0 Review:** list REVIEW_FORCE_OPUS, OPUSB, OPUSC and this file, and apply their carried fixes (H5).

**Triage:** BARRIER-SCOPED, one FRONTIER §6 line merged into the existing least-nonresidue trap cluster. STATUS delta none.
