# Opus hostile review (supplement R2b): z102 RECORD §§15–17 and prior updates

Assigned range **b06b31cb2..5cd31548e** (single commit 5cd31548e: `notes/z102/RECORD.md` §0/§§11–13 edits and new §§15–17,
`scripts/z102_record_skip.py`). Earlier Opus reviews: `REVIEW_RECORD_OPUS.md`, `_R1B_`, `_R1C_`, `REVIEW_RECORD_R2_OPUS.md`.
Reviewer: Claude Opus (cross-lab).

**Verdict.** No mathematical error found.
* The §15 inverse-digit trigger rule (S) is exact, and so is the negative-E divisor window.
* The §16 universal skipped-budget theorem is correct relative to Burgess; the incidental Type II remark also holds.
* The §17 first-activation restriction and the overshoot statements are correct.
* The 29761 joint failure is exact. I replayed it independently, including the completeness of the fresh list and every band
  budget with no y bound.
* All four optional items from the R2 review were applied.

Triage **METHOD-CX, STATUS delta none** stays right. No required fixes; optional items in §6.

## 1. §15 inverse-digit triggers — PASS
* For **any** row at budget y, `nZ_y≡x+y mod 4y` gives `w=Z_y/(1+my/x)` with m≥1. So `w<z/2`, and z≤2W excludes a rise. ✓
* Rule (S):
  - **Forward.** In the band 2W<z≤6W, a rise has w>z/6, which forces m=1 (paid). That gives `x+y=nz` and `dx=nB`, and
    primitivity (n|d) gives x|B. The bound `w>W` is equivalent to `x(z−W)>Wy`.
  - **Converse.** Set `n=(x+y)/z`, `d=nB/x`. Then `4dxy−p(x+y)=n(4By−pz)=n`. Also `nz≤xy+1≤By+1` gives n<p, so p∤d, and
    z99 §1 gives opposite signs. ✓
* `4Exy=pz+1` gives χ(E)=χ(xy)=−1. So `E∈(B/y, 5B/y)`, and y≥5B/q leaves no admissible E. `x>y/5` gives j>p/5. ✓
* Type II at `U=(p+z)/4` in the form "uv|U, z|u+v": this is equivalent to the coprime-endpoint form of §12, since gcd(z,U)=1. ✓

## 2. §16 universal skipped budgets — PASS (relative to Burgess)
* **Acquire.** If χ(m−1)=χ(m+1) for every even m in a window of length p^{1/4+ε/2}, then χ is constant on the odd numbers there,
  i.e. on a translated interval of half length — excluded by Burgess. The row `(x,y,d)=((p+1−m)/2,(p+1+m)/2,1)` has
  `n=p+1−m²`, `χ(n)=χ(1−m²)=−1`, `n≪p^{3/4+ε/2}` and y<p. So W(p−1)≫p^{1/4−ε/2}≫8K. ✓
* **Type II remark** (verified as an identity): `X=CB′`, `k=1+B′`, endpoints (1,B′), and
  `1/(CB′)+1/(pC)+1/(pCB′)=(r+1)/(pC)=4/p`. Odd prime factors of p+1 that are 1 mod 4 are residues, as is 2, so payment of
  the pair needs a factor r≡3 (4). ✓
* **Last crossing.**
  - The progression step 4B≤4K puts some z in [4K,8K). It has y≥p, so z≤2W(p−1); hence h≥4K exists.
  - §10 gives `2W≤(p+√(p²+4q))/(2q)<p/q+1/p`.
  - For z∈(h,3h]: the lower bound in (S) holds because h is the last crossing, and z≤3h≤6W(y(h)−1)≤6W(y(z)−1) by monotonicity.
  - Z_y=z, since 4By=pz+1 and z<4y. y≥p>5B, so z is skipped.
  - y≤3p²/(4q)+1<p(p+3)/12 (q≥11), i.e. before the terminal record.
  - Counting gives ⌊2h/4B⌋≥2K/B budgets per B, and B=(4y)⁻¹ mod p separates the progressions, so the total is ≫K log K. ✓

## 3. §17 first activation and overshoots — PASS
* **First activation.** `W=u/N`, `z=(x+y)/n≤6u/N` and `u<y` give N<6ny/(x+y)<5n (y<5x). The predecessor is unpaid, so N≥4.
  `w/W≤6x/(x+y)<3`. For n=1: N=4, `u≥2(x+y)/3` gives u/v>4/5, y>2x, and w/W<2. ✓ The §11 first P row overshoots, since
  6W≈1.5a<S. ✓
* **Overshoot.** The §15 construction gives `w=xz/(x+y)>z/6>W` iff y<5x, so the rise pays by §14. Under no paid fresh
  maximum, the first crossing of z/6 lies at v<y with `Z_v>6w_v≥z`. The descent argument is finite. ✓

## 4. Replays (all <90 s, own code unless stated)
* **Author's `z102_record_skip.py`** with the §9 engine: green (1.1 s), output as in the note.
* **29761, independent.** My predecessor sweep to y=23000 gives the 9 listed fresh maxima exactly. My §10 shell cutoff (T≤14,
  all labels, primitive budgets) shows no later row beats w=11049/11, so the fresh list is **complete**. Over all z≡3 (4),
  z≤6026, and **all** y|(pz+1)/4 with 4y>z (no upper bound on y):
  - 1130 band levels, 8969 band budgets, **0** rises;
  - offers 29 / 20 / 0;
  - Type II, tested by the different criterion `r|U², r≡−U mod z` of §5: **0** of 1130 levels;
  - z=7 is not a band label, and U=7442=2·61² has a Type II hit;
  - example `(13,17,1010,10)`: Z_17=3, W(16)=11/103, paid. ✓
* **Small-prime structure**: complete fresh paths from my sweep for all 95 primes p≡1 (24) in [73,6500).
  - (a) Z_y>2W(y−1) at all 648 fresh maxima.
  - (b) Rule (S) predicts a rise exactly at the actual fresh budgets, over **103,337** band budgets (all y with Z_y≤6·max w).
    All 37 rises paid; every candidate E negative; no candidate with y≥5B.
  - (c) §16 last-crossing logic for every progression B≤30: all 3,709 z in (h,3h] are in the band at their y, and none with
    y≥5B is a rise.
  - (d) §17 inequalities at all 4 paid band maxima with an unpaid predecessor. The argument uses only an unpaid predecessor, so
    this tests a slightly more general statement.
  - (e) Overshoots: all 170 budgets with a balanced divisor x|B, z|x+y, `Z_y>6W` are paid fresh maxima.
  - 0 failures. The 1801 paid fresh rows are exactly (5,114),(44,587).
* Not replayable: §16 asymptotics (Burgess) for actual large p; checked by hand.

## 5. Prior updates
The four R2 optional items were applied: §0 now names Weil and the sieve; "budget" is defined in §11; §12 adds the all-B
superset sentence; §13 gives the run length in p. The §0 Review line, Scope and Label are consistent. ✓

## 6. Optional
* (i) §0 Label: add §§15,17 as PROVED (elementary). The 29761 joint failure could be relabelled CERTIFIED: author engine plus
  this independent replay, which establishes fresh-list completeness by sweep plus cutoff, and checks Type II by a different
  criterion.
* (ii) §16: name Burgess's exponent condition (intervals of length p^{1/4+δ}, prime modulus) in the theorem line.
* (iii) §17 first activation: the hypothesis can be weakened to "a paid band maximum whose predecessor is unpaid".

Not checked: Burgess constants; inputs of §3 for earlier sections; no census extension.
