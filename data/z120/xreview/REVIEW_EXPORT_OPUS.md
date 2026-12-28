> Independent Opus 5.5 review of the z120 pin `4e3cc6b04` (2026-12-28 UTC). Line numbers and verdicts refer to that pin.

# Review of the z120 export summary (`WAVES.md` z120 entry and `OPERATIONS.md` z120 block)

**Pin:** `4e3cc6b047020fe0d9c099e9e07c006f458b6d96`, fresh worktree, clean apart from untracked `.pi/`.
**Scope:** `WAVES.md:14–26` and `OPERATIONS.md:54–59`. I checked every quantitative statement, label, scope, section pointer and dependency in them against the 16 notes in `notes/z120/`, the inherited STATUS rows, the campaign board and Liu II.
**Not covered:** I did not review the full proofs. Inherited theorems (EISEN, MINWIND, WINDSEMI, z85 CAP, Liu II, the 387 manuscripts) are treated as interfaces and not independently verified.

## Overall verdict: ACCEPT-WITH-FIXES (summary fidelity)

Nothing is fatal. The summary never claims ES, it never turns an almost-all or selected-prime result into a pointwise one, and it labels everything as provisional with cross-review owed. The problems are local: one label leak, one missing priority caveat, one missing scope caveat, an inconsistent way of showing which lanes propose promotion, and dependencies between lanes of the same wave that it doesn't mention. Fixes are listed at the end.

## Verdict by summary item

| WAVES line | Item | Verdict | Severity of issues |
|---|---|---|---|
| 16 | UNWIND/FLOW odd winding `≪p^{1/23}`, `≫p^{18/23}` words | ACCEPT | cosmetic |
| 17 | RARETAIL / SHORTCORE / INVERSE / RECIPROCITY (Hardy) | ACCEPT-WITH-FIXES | local (label leak) |
| 18 | SPLICE arms; CUTS (23/22) gap and rational rays | ACCEPT-WITH-FIXES | cosmetic |
| 19 | LIULIFT §6, ARTIN §7 "HEADLINE candidates" | LIULIFT ACCEPT-WITH-FIXES (priority); ARTIN ACCEPT | local |
| 20 | SYNTHETIC capped packet | ACCEPT-WITH-FIXES | local (missing scope caveat) |
| 21 | REGULATOR / EQUIVAR | ACCEPT-WITH-FIXES | cosmetic/local |
| 22 | MULTIPLIER Theorem F / §10.3 | ACCEPT | cosmetic |
| 23–24 | `−` barrier lines | ACCEPT-WITH-FIXES | local (dependencies within the wave) |
| 25–26, OPS | open, R status, process | ACCEPT | cosmetic |

## Detailed findings

### 1. Winding record (WAVES:16): ACCEPT

The exponents are consistent with the sources:
- **UNWIND §4, (7):** `ν ≪ p^ε (p/A)^{1/4}` with `A=p^δ` and `δ>19/23` gives `(1−δ)/4 < 1/23`.
- **UNWIND §5:** `≫p^{19/23}` paths, pigeonholed over `O(p^{1/23})` winding values, gives `≫p^{18/23}` words.
- **FLOW §§2,7–8:** the cut exponent `(1−δ)/3` gives `2/33`, and `(1−δ)/4` with δ=9/11 gives `1/22` and `17/22`. FLOW §13 then gives `1/23` and `18/23` with δ>19/23.
- So OPERATIONS' description "separate geometric proofs; shared pressure upgrade" is accurate. Both notes have the same `1/4` geometric exponent proved independently, and the gain from 1/22 to 1/23 is just the shared pressure input δ: 9/11 → 19/23.
- FLOW §§2–8,13 are textually unchanged between the SPLICE pin `5c803b534` and HEAD (only the §0 header changed).

**Replays:**
- `scripts/z120_unwind_pressure.py` (ulimit 1.8 GB): output `100310654874 100347285029`, matching UNWIND §4 exactly.
- I checked the tangent algebra myself. With `f(t)=(6/(b+ct))^{38/23}` and `m=14b+c`, the tangent at t=1/14 has endpoint multipliers `1+38c/(23m)` at t=0 and `1−342c/(115m)` at t=1/5. Convexity holds since `b+ct>0` for `|c|<b`.
- An independent floating-point evaluation of `Σψ′(t)^s` over the full 2800×2799 alphabet gives values above 1 at t = 0, 1/28, 1/14, 0.1, 0.15 and 0.2. The minimum is near t=1/14, at about 1.0033.
- The margin is thin (about 0.3%), but the integer floors make it rigorous. The sum of per-letter minima is 0.913 < 1, so the blocking/distortion step of WINDSEMI §19.6 really is needed. That step is inherited and was not checked by me.

**Cosmetic:**
- Say "**based** … odd winding … (**ineffective**)", as the z116 WAVES line and STATUS:83 do. Both notes say ineffective.
- The note §0s say "repository comparison only". The `+` header covers priority, but repeating it here would help.

### 2. Hardy line (WAVES:17; OPERATIONS:57): ACCEPT-WITH-FIXES

**Local fix (label leak).** "`RARETAIL` §§3–6 (PROVED rel. §0 inputs)" puts §5 under PROVED, but §5 is Theorem C, CONDITIONAL on (S3). See RARETAIL §0 line 5 ("§§5,9 CONDITIONAL on (S3)") and :207. The range also leaves out §7, which Theorem D needs (:272, "the power-sum estimate proved in §7"). The quoted content sits in three theorems:
- Theorem A, §3: `R ≍ p^{−1+2η}` with η<1/32, which gives `p^{−15/16−ε}`.
- Theorem B, §4: the 57/121 threshold.
- Theorem D, §§6–7: the forced score.

Replace "§§3–6" with "§§3–4,6–7" in both WAVES:17 and OPERATIONS:57.

**Checks on the content:**
- **57/121 sharpness:** `(57T²−66T+9)/(121T²−66T+9)` is below 57/121 for T≥1, because the difference of cross-products is `−4224T+576<0`. So the supremum over longer cores is approached but never attained.
- **GRH form:** under GRH `q≪L²`, so `log T ≍ (L² log L)^{1/3}`, which gives the stated bound.
- **SHORTCORE §§11.3, 12:**
  - The 2/5 & 3/11 two-score exit and the 5/14 positive-core decoder are stated as quoted.
  - I checked identity (19b) algebraically: the reciprocals sum to `4/(p+E)·(1+S/(pD)) = 4/p` when `S=ED`.
- **RECIPROCITY:** "(19) fails in all hard classes; (32) open" matches §§13–15. Suggest adding "at soluble primes, ≫X/log⁵X per class (§14)" so nobody reads "fails" as a failure of ES.
- **INVERSE:** the wording matches (28), (41)–(42) and (46).

### 3. SPLICE / CUTS (WAVES:18): ACCEPT-WITH-FIXES (cosmetic)

**SPLICE.**
- (14) gives `≍_{h,v} √p (log p)^h`, which is `√p log²p` at h=2. It is pointwise ("no averaging over p"), uses Burgess only for the sign split, and gives `C₁(p)=R(p)`.
- "Möbius overlap" is a term the summary invented. The note calls it the inverse overlap `C_v(p)` under the involution `ι_v` (§13.2).
- The input list "EISEN and Burgess" leaves out BT/BV/PNT for the §13.2 mean check.
- §15 is replay/EVIDENCE, not PROVED.

**CUTS.**
- The (11) statement, its constant and the attainment match §12.
- **Independent check, my own script:** I enumerated every ES denominator x with `|p−2x| ≤ √(3(p+1))` using a divisor test for `(4x−p)/(px)` as a sum of two unit fractions. This covered every prime p≡1 (mod 4) below 4·10⁴ and every hard prime below 2·10⁵ (2488 primes). There were **no violations** of 23/22 (hard), 7/6 (1 mod 8) or 3/2 (1 mod 4). The largest ratios found were 47/46 (hard, below 23/22), 7/6 exactly (at p=41) and 3/2 exactly (at p=5).
- **Equality example:** p=3655849 is prime, ≡169 (mod 840), and x=1826990 completes with (y,z)=(76850084401068, 1828860). The ratio is exactly 23/22.
- **Rational rays:** "rational-ray sparsity off explicit affine families" matches §11.1 (`≪H^{1+o(1)}` primes and `p≪H²`).
- **"U₇ fan transfers under extra conditions":** this is vague. §16.3 is a separation result, holding for `≫N/(log N)^{3+ε}` primes, with the j=2 transfer succeeding and j=1 failing. The almost-all two-type fan payment is §14 and is not cited.
- **Triage:** CUTS §0 says "HEADLINE candidate (§§11–13)", which the WAVES line doesn't show (see §8 below).

### 4. HEADLINE line (WAVES:19)

**LIULIFT §6: ACCEPT-WITH-FIXES (local, priority).**
- Theorem D (:286–297) with α=1/2 gives exceptions `O_η(H exp(−U^{1/2−η}))`, `U=log H`, in **any** H consecutive integers. The quoted form is correct, and so is the reduction from least nonresidue to `q(p)≤√U`.
- **Missing caveat:** Liu II Theorem 6.2 (cache `25677214.md`:897, :1089) already claims, unrefereed, that "for almost every prime p≡1 (8) the least Type I gcd equals the least quadratic nonresidue". LIULIFT's own comparison (:304) mentions Liu §6.3 but not this.
- So the qualitative statement is not new. What is new is the stretched-exponential exceptional rate, the extension to p≡1 (4) and arbitrary short intervals, and an independent derivation. WAVES calls it a "HEADLINE candidate" without saying any of this.
- Fix: add "(rate/short-interval refinement of Liu II Thm 6.2, unrefereed; ineffective)".
- **Small control (EVIDENCE, my own script):**
  - I enumerated all solutions for the 1125 primes p≡1 (4) below 2·10⁴.
  - The gcd of every clean Type I triple is eligible, and none is below q(p).
  - The minimum equals q(p) at 1093 primes; the 32 exceptions include 41, 89, 241 and 2689.
  - These agree with the LIULIFT §7 table (241: g=14 row "no"; 2689: "no").
  - This is consistent with the claim but says nothing about the rate.

**ARTIN §7: ACCEPT.** "Distinct primes l with l^b|x, x the least sorted denominator, maximised over solutions, `D_b/H₀→3/b` in probability, H₀=log₂/log₃" matches Theorem P. "Not every p" is correct. The `P_b`, `B_b` and Theorem Q (3→2) parts are omitted, which is acceptable.

### 5. SYNTHETIC (WAVES:20): ACCEPT-WITH-FIXES (local, missing scope caveat)

- I checked the packet identity in §10 (`1/K + m/(pK) = 4/p`), the valuations `v_l(y)=1` for `l|s`, and that the denominator of z is `r² = s^{H−1}`. Here "cap" is the exponent normalisation of z85 (`log(1+e)`), not r itself (§10: `log log r ≪ (log log Q)^C`), so "log(1+cap) ≪ (log log Q)^C" is right.
- **Omission:** SYNTHETIC §0 says "the shift need not be ≤2p", and §14 (:421) says "m≤Q^M need not place x≤3p/4; Q was allowed to exceed p". WAVES says only "polynomial shift … Not cap zero". A reader can take "polynomial shift" to mean a near-ES window. Add "shift ≤Q^M, possibly >2p (Q may exceed p)".
- The z85 B comparison (STATUS:89: `log(4x−p)≪U²/log U` at U=log q) is apples-to-apples at the least nonresidue, so the proposed STATUS delta is coherent.
- SYNTHETIC's triage is "RECORD (proposed)", which WAVES doesn't show.

### 6. REGULATOR / EQUIVAR (WAVES:21): ACCEPT-WITH-FIXES (cosmetic/local)

- The direction is right: by Theorem A (3), `μ≤A+c ⇒` an odd-C (★) word, so a small independent direction is sufficient (a selector), not something supplied.
- "§§2–6,10–14 (PROVED rel. standard height inputs)" is too broad:
  - §6 and §14 are conditional on the 387 leading-term formula / finite Sha (REGULATOR §0 line 5: "analytic substitutions in §§6,14 CONDITIONAL").
  - §8 uses PNT/BT.
  - §§10–13 use van der Corput, the lower linear sieve and Kummer theory.
  - The next clause partly fixes this. Better wording: "§§2–5,7–8,10–13 PROVED (height, PNT/BT, sieve inputs); §§6,14 and EQUIVAR §§9–13 CONDITIONAL on 387 strong-BSD inputs".
- OPERATIONS:57 lists "REGULATOR §§2–6,10–14" as a review target. That is fine as a target, but reviewers should be told §§6,14 are conditional.

### 7. MULTIPLIER (WAVES:22): ACCEPT

- κ<1/4, p≡1 (840) (which is inside 𝔐), least nonresidue ≍log p (§10.3), and `exp((ξ log 3−o(1)) log p/log log p)` per slot all match Theorem F and §10.3.
- **Cosmetic:** "of each type at one direct slot and at its inverse" can be read as both types at the inverse slot too. Theorem F guarantees both types only on the direct side, and many completions at pZ. Rephrase to the STATUS-delta wording.
- **OPERATIONS:57:** the review target "§§9–10" should be "§§6.3,8–10", because F uses the elementary Theorem D (§8) and the §6.3/§9.1 transfer.
- MULTIPLIER's triage is "HEADLINE candidate (§10)", which WAVES doesn't show.

### 8. Triage consistency across lanes (local)

Eight lanes propose a promotion in §0, but WAVES labels only four of them:

| Lane | Triage in the note's §0 | Shown in WAVES? |
|---|---|---|
| FLOW | RECORD | yes |
| UNWIND | RECORD | yes |
| RARETAIL | RECORD (proposed) | no |
| SYNTHETIC | RECORD (proposed) | no |
| LIULIFT | HEADLINE candidate | yes |
| ARTIN | HEADLINE proposed | yes |
| CUTS | HEADLINE candidate (§§11–13) | no |
| MULTIPLIER | HEADLINE candidate (§10) | no |

OPERATIONS' review list does cover all eight, so nothing is lost operationally. But someone reading only WAVES will undercount the pending promotions. Label all eight the same way, or add one sentence listing them.

### 9. `−` lines (WAVES:23–24): ACCEPT-WITH-FIXES (local)

- Line 23 opens with "Assessment:" but cites PROVED theorems (MIXGCD R2, TOWER §§14–15, MULTIPLIER §§4,8). Say "PROVED scoped descents; Assessment: …".
- "PROVED rel. cited inputs" hides dependencies on unreviewed results from the same wave:
  - SPLICE §§1,7.1,8,10,11 → FLOW §§2–8,13 at `5c803b534` (SPLICE §0).
  - UNWIND §10 → SPLICE §11 (UNWIND:387), and through it → FLOW and UNWIND's own pressure check.
  - CUTS §§11 (motivating (10)) and 14 → FLOW §9.2 at `b880ef9ed`. §9 is unchanged at HEAD; I checked.
  - EQUIVAR §§9–13 → REGULATOR at `08b16ed24`, which equals the integrated pin.
- These chains are not circular: the base is a finite pressure check. But a refutation of FLOW §§2–8 would spread into three other lanes.
- Add one sentence: "Intra-wave dependencies: FLOW→SPLICE→UNWIND §10; FLOW→CUTS §14; REGULATOR→EQUIVAR". The OPERATIONS sentence "check other dependencies at the explicit pins" is too generic.

### 10. R line and OPERATIONS facts: ACCEPT

**Verified:**
- Base `0b64484d9` is at 15:56 UTC.
- The first z120 commit is at 16:44 UTC.
- The last author/collection commit is at 18:24 UTC, consistent with "~18:23 UTC".
- There are 16 notes.
- Only `WAVES.md` and `OPERATIONS.md` among the master files changed in `0b64484d9..HEAD`, so "No STATUS/FRONTIER change" is true.
- Director replay logs exist for 15 lanes; REGULATOR's same-engine replay is recorded in BOARD:40.
- The "subalphabet check" text matches UNWIND §13.
- None of the z120 notes retracts anything quoted in a master file. ARTIN's "scoped negative answer" concerns `Z52D_FOURIER.md` §3.6 (Assessment), which is not quoted in the masters, so the duty to fix errors immediately is not triggered.

**Unverifiable:** "Codex week … 30% at export". The BOARD records only 4% at start and 17% at 17:29 UTC.

**Cosmetic:**
- UNWIND §13 calls the director's check "same-model". If the director was not Astra, that wording is wrong. Name the model.
- `STATUS.md:26` still reads "Paused after z117". OPERATIONS is the master for pause state, so this is a stale pointer, not a mathematical issue.

## Averaging and scope audit

I found no averaging leaks:
- **Pointwise in the notes, and summarised as pointwise:** UNWIND §4 ("all bounds are pointwise in p"), FLOW §7, SPLICE (14), RARETAIL Theorems A, B and D, INVERSE (46), SYNTHETIC (13), CUTS (11).
- **Almost-all or selected primes, and correctly flagged:** LIULIFT §6, ARTIN P, CUTS §11.1/§13, MULTIPLIER F ("Not every p", "Selected primes").

## Required fixes

1. **WAVES:17 and OPERATIONS:57:** change `RARETAIL` "§§3–6 (PROVED …)" to "§§3–4,6–7 (PROVED); §5 CONDITIONAL on (S3)".
2. **WAVES:19, LIULIFT:** add "refines the rate of Liu II Thm 6.2's (unrefereed) almost-all claim for p≡1 (8); extends to 1 mod 4 and short intervals; ineffective".
3. **WAVES:20, SYNTHETIC:** add "shift `m≤Q^M` may exceed 2p (Q may exceed p); cap in z85 exponent normalisation".
4. **WAVES:21, REGULATOR:** split "§§2–5,7–8,10–13 PROVED" from "§§6,14 CONDITIONAL"; list the PNT/BT and sieve inputs.
5. **WAVES:16–22:** show the triage of all eight promotion-proposing lanes the same way (add RARETAIL and SYNTHETIC as RECORD candidates, CUTS and MULTIPLIER as HEADLINE candidates).
6. **WAVES:23–24:** relabel "Assessment" and add the intra-wave dependency chain.
7. **OPERATIONS:57:** change the MULTIPLIER target to §§6.3,8–10 and LIULIFT to §§3–4,6.
8. **Cosmetic:**
   - Add "based" and "ineffective" on line 16.
   - Change "Möbius overlap" to "inverse overlap `C_v`".
   - Fix SPLICE's inputs (BT/BV/PNT for §13.2; §15 is EVIDENCE).
   - Make the CUTS "U₇" wording concrete (§16.3 separation; cite the §14 almost-all fan payment).
   - Name the model in UNWIND §13's "same-model".
   - Update the `STATUS.md:26` pause pointer.

## Remaining uncertainty and what I skipped

Not checked:
- Any geometric, sieve or moment proof. That includes the UNWIND §§1–4 and FLOW §§3–8 cut arguments, the extension of the EISEN/MINWIND anchor constructions to digits ≤2800, LIULIFT's transfer of the growing moment to an interval, and ARTIN P/Q.
- The Liu II and 387 inputs, beyond locating Thm 6.2.
- The other lanes' replays (only the UNWIND pressure replay was rerun).
- The Codex quota figures.

My two independent controls (CUTS (11), and least Type I gcd = least nonresidue) are small-range EVIDENCE only. None of this recommends promotion: the specialist proof reviews are still owed.

Scratch scripts are in `/tmp/rv120/` (`press.py`, `cuts.py`, `liu.py`). Nothing in the repository was edited.
