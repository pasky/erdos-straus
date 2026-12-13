# Opus hostile review (supplement R1c): z102 RECORD §10 and review updates

Assigned range **a25971a3a..84c3affe9** (single commit 84c3affe9: `notes/z102/RECORD.md` §0/§5/§8/§9 edits and new §10,
`scripts/z102_record_anchors.cpp`, `scripts/z102_record_path.py`). Earlier Opus reviews: `REVIEW_RECORD_OPUS.md` (§§1–6),
`REVIEW_RECORD_R1B_OPUS.md` (§§7–9). Reviewer: Claude Opus (cross-lab).

**Verdict.** No mathematical error found. The elementary content of §10 is correct: fresh maxima are strict and primitive
records, the inverse-slope cutoff, the threshold first-crossing method, the final-part dichotomy and the ≤2-per-shell bound, the
§8 avoidance argument and the pointwise protection test. The finite claims replay exactly. For the 506,923-prime panel I ran
two engines of my own, one of them brute force. Triage **METHOD-CX, STATUS delta none** remains right. No required fixes; the
optional items are in §6.

## 1. Fresh maxima: definition, strictness, primitivity — PASS
* Definitions: `w=1/(yG)=x/n=X/T`. Suppose a competitor has a smaller or equal budget and no larger gap. Then w′=1/(y′G′)>w,
  either strictly or at the same budget, so every fresh maximum is a strict gap record. Conversely, the largest w over budgets
  ≤Y is attained at the budget-y_R gap minimiser, which is a record. So filtering the records by the running maximum of w is
  exact. ✓
* Primitivity: if g>1, the row (x/g,y/g,dg) has the same X, Y, T and therefore the same w at a smaller budget. With g=1,
  gcd(x,n)=gcd(a,b)=1, so the denominator is n, and n≤3 pays by §1. If the row is unpaid, n≥4 gives x>4w_old. ✓
* **§8 avoidance:** the j₀ row (T=q, class r) has `w=(p+j₀)/(4q)`, larger than every marked w=(p+L)/(8q), at a budget of
  ≈p²/(4j₀)<p²/(40H). That budget is earlier than both the d=1 marked rows and their d=2 lifts (≈p²/(8L)). ✓ A simpler point
  also holds: the marked d=1 rows have X and Y both even, so they are not primitive and never fresh. The j₀ argument is what
  disposes of the d=2 lifts.

## 2. Cutoff, threshold method, dichotomy — PASS
* `(4X−p)²≤(4X−p)(4Y−p)=p²+4T` ⇒ `4Tw²≤2pw+1`. Also `X(4Y−p)=pY+T` ⇒ `w=(pY/T+1)/(4Y−p)`. Its Y-derivative has the sign of
  `−p²/T−4<0`, and it is decreasing in T. ✓ Hence w≥z forces `T≤p/(2z)+1/(4z²)`. The row attaining the first budget with w≥z (on
  its primitive lift, tie broken by maximal w) is fresh. If d′≥d then y′>y gives Y′>Y, and w′>w then forces T′<T. ✓
* The final part starts at the terminal row of §7, which has w=w₀. For w≥w₀:
  `T≤2pt₀/(p+3)+4t₀²/(p+3)²<2t₀`, which reduces to 4t₀<6(p+3). ✓ So T<4q, T=sr with s∈{1,2,3} (residues for p≡1 mod 24) and
  r≥q a negative prime (two such primes would give ≥q²>4q), and T is squarefree. If n|d then n²|T, so n=1. If the row is
  unpaid, n≥4 forces r|n, so d|s≤3, and G>0 forces y>p/(2d)≥p/6. ✓
* Per (T,d), a larger label j gives a larger w and an earlier budget, so the path holds at most one label per (T,d), and at
  most two unpaid lifts per T (d|s). Therefore the final part has length O(q). If the first crossing of w₀ comes at a budget
  ≤p/6, that row pays. ✓

**Replay (independent sweep plus my own Python, `fr10.py`).** I ran full record paths for all **95** primes p≡1 (24) in
[73, 6500), 648 fresh maxima in total:
* every fresh maximum is primitive with denominator n and satisfies the cutoff;
* all 119 transitions with weakly larger d strictly decrease T;
* the 141 final-part rows all have T<2t₀ and satisfy the dichotomy (62 paid with d=T, n=1; the unpaid ones have d≤3, n≥q,
  y>p/6), with ≤2 unpaid rows per T;
* the **threshold method**, run from the shells alone (my own label enumeration), reproduces the exact (budget, w) of the next
  fresh maximum at 579 thresholds z equal to a fresh w and at 518 midpoints, wherever the shell bound was ≤3000. 0 failures.

## 3. Pointwise protection test — PASS
The proof is correct: w≥(p+3)/(4q) restricts competitors to T<2q, i.e. T=q. A competing row with a paid label j′>j is impossible
by the choice of j. An unpaid label has gcd 1, so lift one only, at budget ≥(p+N/J)/4>(p+N/j)/(4q) when J≤qj. The same j
cannot have a larger lift, since gcd=q.

**Replay.** All Mordell primes p<400,000 that meet the hypotheses (q the only negative integer below 2q, some (R) label, J≤qj)
and whose tested budget is ≤3·10⁶: **19/19** have the primitive lift as the last fresh maximum at its own budget, swept
independently. 10 primes were skipped for budget above the cap. 12601: labels 3, 15, 27, 135; the row (287,133944,11,1) is fresh.

## 4. Examples and panel — PASS, replayed
* The author's `z102_record_path.py` reruns green in 2.6 s, and `z102_record_anchors.cpp` in 4 s, giving
  `count=506923 peak=137083 p=138726361`.
* **Panel, independent engine** (`fresh.cpp`, below). It differs from the author's in several ways: Mordell classes by p mod 840,
  Euler-criterion Legendre symbol, general payment test T|XY, a primitivity assertion, and no restriction y<p.
  - Ordered-set mode, all 3·10⁸: count 506,923, peak 137,083 at 138,726,361. The first paid-fresh budgets agree **prime by
    prime** with the author's engine (I patched it only to print them); the files are identical.
  - **Brute-force mode** (all x<y at every y, no predecessor structure): identical per-prime budgets for all 75,729 hard primes
    <4·10⁷, and the peak 137,083 at 138,726,361 directly (48 s).
* 51769: my own fresh-max filter on the author's 50 records gives 13 fresh maxima, minimum n=4, and only (89,169,222,6) is
  paid. My sweep independently reproduces records 1–48 (y≤3·10⁷).
* 4129129: no T common to paid and unpaid rows; 15 unpaid shells; brute-force Type II search over M finds only (556,191),
  r=25, the larger complementary root being the same solution; 11 fresh maxima, 7 paid. My sweep independently reproduces
  records 1–28.
* 138726361: the first paid fresh maximum is (30938,137083,1374,3), record 39.
* Panel scope: the panel tests a property strictly stronger than z99's paid record, because a fresh maximum is a record. It is
  correctly labelled EVIDENCE, with a loud-failure cutoff. The overflow argument (`4dxy≤p(x+y)+4xy`) is valid.

## 5. Earlier review updates — all applied
The stale replay sentence in §5 is fixed. §0 now names the constructed primes. §8 now mentions the d=2 lift. §9 now marks the
single-engine records 45–83 and the coverage. The §0 Review line is updated.

## 6. Required / optional
**Required:** none.
**Optional:**
* (i) §0 Result and Label still describe only §§1–9. Add the §10 dichotomy as PROVED (elementary) and the fresh-max panel as
  EVIDENCE, now with an independent replay.
* (ii) §10: the "no independent lab replay" sentence can now cite this file.
* (iii) §10 avoidance: add that the marked d=1 rows are non-primitive (X and Y even), so only their d=2 lifts need the j₀
  argument.
* (iv) The j₀ rows are themselves paid (class r), so the §8 primes do have paid rows on the fresh-path side. Stating this avoids
  a reader inferring that §8 defeats the fresh path.

## 7. Coverage and not checked
I independently replayed everything listed in §§2–4. Not checked: the full record lists at 51769 (records 49–50), 4129129
(records 29–50) and 138726361 beyond the author's engine; the §3 inputs; whether the "joint falsifier" hunt was complete (the
note claims no completeness). No numerical instance of §8. All runs took <90 s with `ulimit -v`≤5 GB.

## Appendix: `fresh.cpp` core (in `/tmp/opus_r1a`, not committed)
For each y=2..cap, the partner is the cyclic predecessor of `(4y−p mod 4y)/y` among the opposite-sign points `(p mod 4x)/x`
(mode 0), or a scan of all x<y for the minimal gap at minimal d (mode 1). If `x/n` strictly exceeds the running maximum: assert
gcd(x,y)=1, and stop when `T=dn` divides `(dx)(dy)`. Primes come from a sieve, with p mod 840 ∈ {1,121,169,289,361,529}.
Usage: `fresh MODE lo hi 300000 [x]`.
