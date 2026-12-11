# Hostile cross-lab review: `notes/z85/FACTORS.md` + `scripts/z85_factors.py` (commit 9172231d0, Astra)

Reviewer: Claude Opus (other lab than author). Role: reviewer only (I made no master-file edits). Date: z85.

## Verdict
**ACCEPT-WITH-FIXES on the mathematics.** I found no FATAL error. Theorems A, B, C and D (H-conditional), the §4 Lemma
and the counterexample to the literal Conjecture Y10-S all check line by line.
**REJECT the HEADLINE triage.** Theorem B is a new instance of a result type that is already proved and listed in STATUS §1C:
ES on an infinite thin family, including a quadratic one, whose closure contains profinite unit squares. Its own §0 priority
line ("No external priority check") also misses the internal precedent. Recommend RECORD-minor at most: one clause in the
existing §1C bullet, or a WAVES line only. Under the AGENTS §3 test, a number theorist who reads only STATUS would miss nothing
essential without `m²−11`.

## What I checked (rigor)
* **Theorem A, by hand and with sympy.** `n+2=(m−a)(m+a)`, `n+r=m²−1`, and `(1)` gives `4/n` exactly for both rows
  (symbolic, `simplify`=0). The congruences hold: `a≡3 (8)` gives `a²≡9 (16)`, `r≡10 (16)` with `r/2` odd, and `m≡2 (4)`
  gives `n≡9 (16)`. Both `k≡3 (4)`. `x_{k2}−x_{k1}=(a+1)/4` is odd, so exactly one `x` is even. `r | n+m+1=m²+m−r` and
  `r/2 | x_{m+1}`. Row choice: `k≡7 (8)` wins, which reproduces the table. Positivity: `m≥r>|a|`. The coprimality claims
  are correct. The bound "larger `k ≤ m+√(m−1)`" is correct for negative `a`.
* **Carry rule.** Correct. It is a trivial lemma: `s_i` odd divides `x_{k_i}`, and the `x` values differ by an odd number.
* **Theorem B.** All branches are correct: `m` odd (scale ES(2)), `5|n` (scale ES(5)), `4|m` (`x_3` even), `n≡3 (5)`
  (`k=(n+2)/5≡7 (8)`, `h=5`), and `5|m` (A at `a=3`). The small cases `m=4,5,6,10` are fine. The Mordell-prime reduction to
  the last case is correct: `n mod 5 ∈ {0,3,4}`, and 3 is a nonresidue.
* **§1 "no finite ET cover in n".** The profinite unit-square limit is correct at 2, at odd `ℓ|r` (`ℓ≡1 (4)`, `n≡−1`), and
  elsewhere via `m=(w+c/w)/2`. Since `3∤r`, the choice `w=1` works at 3. Compactness/clopen argument: fine.
* **Theorem C.** Correct. Checks:
  * `m_*` makes `n` a unit square everywhere: 25 away from 5, and 4 mod 5.
  * Jacobi transfer: for odd `ℓ|x_k`, `(ℓ/k)=(−k/ℓ)=(n/ℓ)=+1` by reciprocity with `k≡3 (4)`. For 2, `k≡7 (8)`.
  * Split cases: only `k=7` and `k=11` (`11−k` must be a nonnegative square; `k=3` gives 8). At the 7- and 11-components
    the values are QRs: 2 and 4 mod 7, 3 mod 11.
  * The rational constant `c` in `ky−nx=c∏P_i^{e_i}` has only `+1` primes, so `ε(ky−nx)=+1`, but `ky−nx≡−nx` gives −1.
  * A nonconstant positive polynomial gap is `≥cm`.
* **Theorem D (Schinzel H).** Correct. Checks:
  * S contains every prime of every `k≤K`.
  * Stripping S-parts fixes valuations. For ℓ∉S the product has no fixed prime divisor: degree < ℓ and the leading
    coefficient is an S-unit.
  * After H, each `x_k` is an S-part times one prime (two primes for `k=7`, a prime square for `k=11`), all with `ε=+1`.
    `p` itself has `ε=+1`. So no two divisors of `p x_k` are opposite mod `k`.
  * CRT at 2, 3, 5, 7 gives `p≡529 (840)`.
* **§4 Lemma, by hand.** Correct. Checks:
  * `Nγ` positive with all valuations even, so it is a rational square. The step `(γ+z)²=γ(Trγ+2z)` reduces γ to a positive
    rational.
  * The `w`-parametrisation is right in both directions.
  * Odd ℓ: valuations `{0,e_ℓ}`. The coset-count argument gives `ℓ≥7` free, and the `d²` test at 3 and 5.
  * At 2: odd `j` forces `j≡3 (4)`. Even `j` forces `e_2≥3` and `v(w)∈{1,e_2−1}`.
  * Brute-force residue check at ℓ=3,5,7 for `j=11,23` agrees: `j=11` fails at 5 for `d=1,11`, and `j=23`, `d=1` passes.
* **Y10-S counterexample (j=23).** Correct. `2(12−√23)=(1−√23)²` is a *global* square. At 11, `w=4` gives
  `m=39/8`, `n=49/64`. At 2, `n=121≡1 (8)`. γ=2 is totally positive, so `m_*∈Ster(m²−23)` and is sterile by
  MENU_STERILITY Thm A. The point is not an integer. It is not in `Z_K⁺`, because the `√23`-coefficient of any square in
  `ℤ₂[√23]` is even. I checked that Y10-S is not quoted in any master file (`git grep`): true.
* **Script.** I ran it under `ulimit -v 1e6`. It prints `OK`, matching the note's §1 hit/miss pairs. The rival-window check
  uses `{1,p}·D(x)=D(px)` for prime `p`, which is correct.

## Actionable corrections
1. **(MAJOR, priority/triage)** The §0 Result/Scope and the §1 preamble do not cite internal precedent:
   * `notes/z80/PROTH_CORE.md` Thm 5 is already in STATUS §1C. It proves ES (Lean-checked, `ProthQuadratic`) for the
     quadratic pencils `k(z²−1)+1` along `z=tu−1`, and those pencils have profinite unit-square limits in their closure.
   * MENU_STERILITY Thm B/C covers a thin family through a proved-sterile point.
   * NEAR_SQUARE §3 gives escaping polynomial-in-m families reaching `n≡1` mod every L.
   * FRONTIER §4 item 16 says thin-family wins do not transfer.

   State Theorem A/B as a new member of this known class, not a new mechanism. Change the triage from HEADLINE to RECORD-minor
   or WAVES-only. If STATUS is touched at all, append a ≤1-line clause to the existing §1C bullet; do not add a new item.
2. **(MAJOR, framing)** The "parity carry forces the row" / "no sieve, forcing the choice of row" language overstates a
   congruence split. In the hard case the row is fixed by `m mod 8`, i.e. `m≡10` or `30 (mod 40)`. Theorem B is literally a
   finite menu of polynomial identities in `m` on classes mod 40: scaled odd, scaled `5|n`, `4|m`, `m≡±2 (5)`, and the two A
   rows. Say this plainly in §0 and §1. The 8089/260089 rival-window demonstration shows only that one fixed polynomial row
   cannot serve both classes.
3. **(MODERATE, missed consequence and sharper §4)**
   * The same 2-adic coefficient argument shows `Z_K⁺=∅` for every nonsquare `j≡2,3 (mod 4)`, because `O_{K,2}=ℤ₂[√j]`.
     So the literal Y10-S predicts complete polynomial coverage for every such `j`, apart from T1 points with
     `m²=j+1`.
   * **Theorem B therefore proves Y10-S "⊆" at `j=11`.** No T1 point occurs, since 12 is not a square. This is consistent
     with `Ster(m²−11)=∅` from the Lemma, and §4 refutes Y10-S at `j=23`. State both.
   * Proposed repaired conjecture, offered as CONJECTURE: "Y10-S′: sterile set = closure(Ster(m²−j)) ∪ integer T1 points
     with `n=1`."
   * Sanity check that the old evidence survives: at `j=8` the Lemma allows `d∈{1,2}`. The twist γ=2 is trivial there
     (`2=(√2)²` in `ℚ(√2)`), so `Ster=Z_K⁺`, and the L=8064/4480 evidence in NEAR_SQUARE does not conflict with Thm A.
4. **(MINOR, Lemma §4)**
   * `d` is determined only modulo the squarefree part of `j`, since `ℚ^×∩F^{×2}=ℚ^{×2}∪jℚ^{×2}`. Say "some `d`".
   * In the converse, `γ/(2w)` may lie in `j·ℚ_ℓ^{×2}` rather than `ℚ_ℓ^{×2}`. This is absorbed by the swap `w↔j/w`, which
     preserves `m` and the unit condition. Add that line.
5. **(MINOR, Thm C)** The step "normalized factors are units at ℓ when ℓ∤nx" uses the fact that, in every case, the
   normalized factors multiply to exactly `n·x_k` with content 1: `n`, `x_k`, `m/2±1`, `(m/2)²`. State this. With a general
   normalization carrying a content, the step needs an extra line.
6. **(MINOR, Thm D)**
   * Define "misses at k": no ES solution with minimal denominator `(p+k)/4`, by the `D(p x_k)`-opposite-pair criterion of
     SUMPROD_EXPAND Lemma 2.
   * Note explicitly that the H-conclusion also needs the primes to exceed every element of S. This holds for large t.
7. **(MINOR, labels and errata)**
   * Label the §4 counterexample "PROVED rel. MENU_STERILITY Thm A (internal; R251/R252 repairs)". The file header of
     MENU_STERILITY still says "unreviewed".
   * The orchestrator should add `> **Erratum (z85):**` lines to `NEAR_SQUARE.md` §3 (Y10-S) and `NEAR_SQUARE_EXIST.md` §5,
     pointing to FACTORS §4. `BRAINSTORM/README.md:350` also lists Y10-S as "SHARP" but is not a master file.
   * This is a correction of an old-note conjecture, not a master-file refutation, so STATUS §4 is not needed.
8. **(MINOR, STATUS delta wording)** The proposed text is accurate. Prefix it "PROVED (elementary, Opus-reviewed)" and add
   "cf. z80 PROTH_CORE Thm 5".

## Coverage
* **Fully read and checked:**
  * the whole note: §§0–5;
  * the whole script, which was also run;
  * NEAR_SQUARE §§1–3: Lemma 1.1, Cor 1.2, Thm 2.2, Thm 3.4, Y10-S;
  * NEAR_SQUARE_EXIST §5;
  * MENU_STERILITY §1 (Def. Ster, Thm A) and Thm B/C;
  * the STATUS §1C row;
  * z80 PROTH_CORE Thm 5.
* **Not independently re-derived; taken as cited:**
  * SUMPROD_EXPAND Lemma 2, which I read as the standard Rav-type divisor criterion;
  * the proof of MENU_STERILITY Thm A beyond reading it.
* **Not done:** no external literature priority search, so ES for `m²−11` may well be folklore; no Lean.
