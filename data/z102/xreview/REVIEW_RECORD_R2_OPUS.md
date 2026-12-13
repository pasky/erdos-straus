# Opus hostile review (supplement R2a): z102 RECORD §§11–14 and coverage edits

Assigned range **84c3affe9..b06b31cb2** (single commit b06b31cb2, `notes/z102/RECORD.md` only: §0, §10 edits, new §§11–14).
Earlier Opus reviews: `REVIEW_RECORD_OPUS.md`, `REVIEW_RECORD_R1B_OPUS.md`, `REVIEW_RECORD_R1C_OPUS.md`. Reviewer: Claude Opus
(cross-lab).

**Verdict.** I found no mathematical error and no unhandled case.
* The §11 theorem is correct relative to its stated inputs: the §3 inputs (sterile π of z99/WILD §4, Linnik, fixed-progression
  PNT), the Weil bound and the upper-bound linear sieve. It gives consecutive unpaid then paid runs, in the ordinary gap-record
  path and in the fresh path, meeting at the first actual payment over all rows and ties.
* Without Weil and the sieve the weaker version holds (≫H/log²H runs).
* §12 and §13 (Type II endpoint exclusion) are correct. §13 needs only §3 inputs plus the divisor bound and Chebyshev.
* §14 (the inverse-digit criterion) is correct.
* Earlier coverage edits are accurate.

Triage **METHOD-CX, STATUS delta none** remains right. A FRONTIER §6 line noting the refutation of "a q-only bound on
consecutive n=4 misses before the first payment" is warranted. No required fixes; optional items are in §7.

## 1. §11 construction and Type I rows — PASS
* Residues at selected primes are units, because S≡partner (λ=1) or ≡2·partner mod u, both nonzero. U rows: S≡4 (16) and
  p≡1 (16), since 16|4M². So `(pS+4)/4≡2 (4)`, d≡2 (4), and with b=n=4 the row does not pay.
  `χ(ab)=(−1/a)(b/a)·(−1/b)(a/b)=1·(−1)·(+1)=−1`. P rows: S≡7 (8), `8cr|pS+1`, n=1, opposite signs via z99 §1 (g=1, e=S).
  d<p in both. ✓
* Modulus and hardness: selected primes are >H>√Y, so each occurs once in lcm(1..⌊Y⌋). lcm(1..H)|M gives log p≥(1−o(1))H.
  Linnik gives log p≪H. Primes <73 are residues, so q=73. ✓

## 2. No accidental payments (all rows, all d, ties) — PASS
Any payment with y≤Y reduces (z99 §1) to coprime A<B≤Y, e≡3 (4), e|A+B, 4AB|pe+1.
* Both endpoints free of selected primes: AB|M² (73-powers included), giving the sterile contradiction. ✓
* A U prime u: the endpoint equals u (2u>Y). e≡S/4 mod u and S/4≡1 (4) put e≡S/4+2u mod 4u. The least positive value is
  >0.915H+3.62H>4.02H≥A+B. ✓
* A P prime u: e≡S mod 4u. S∈(3.95H,3.97H) and 4u>4H force e=S=A+B. An endpoint r would need partner c+r>Y, so the endpoints
  are c and 2r. g=1, since doubling exceeds Y. E, and therefore d, is fixed, so the row is the prescribed one. ✓

Hence the payments with y≤Y are exactly the P rows, and the first P row is the first payment at any budget, over all rows and
ties.

## 3. No interfering maxima, consecutive in both paths — PASS
* Either threshold forces n≤4. Check: `4·2.01/1.81<5`, and `4·2.01²=16.16<16.75=5·1.81·1.85`.
* n≤3 would be a payment, hence a P row, hence n=1.
* n=4 with g>1 gives b≤2, a payment — impossible. So g=1, both coordinates are odd (since a+h≡0 mod 4), and both lie in
  (1.65H, 2.01H] (since 3.3485/2.01>1.665).
* No selected prime in the row: one coordinate avoids 73, so either x|y+4 (impossible in range) or y=x+4 (contradicts 4|x+y
  for odd x). ✓
* A U prime: the other endpoint is ≡ partner mod u, and the window 0.36H<u forces equality, which is the U row.
* P primes: r cannot be an odd endpoint in range; for c, the partner is ≡8r mod c, with 8r−3c∈(2.12H,2.19H) and
  8r−4c∈(0.16H,0.24H). Both lie outside the range. ✓
* U and P rows pass both thresholds. Every U row has smaller y than every P row; within and across the lists w increases and G
  decreases. Each listed row is therefore the unique threshold row at its budget, giving strict, consecutive records and fresh
  maxima. ✓

## 4. §12 Type II exclusion with endpoints ≤Y — PASS
* The endpoint form is re-derived: removing gcd(M′,N′) gives AB|X, and gcd(X,k)=1 gives k|A+B. The converse triple
  `(DAB,pDAf,pDBf)` checks.
* Both endpoints unselected: this is a Type II polynomial triple on the primitive progression P≡−k mod 4AB (k odd, coprime to
  AB) through π — excluded. ✓
* One endpoint A∈{u,2u}, the other B unselected: kS≡n (u), the partner is unique per k, and B₀|k+1. For k>√H, f≪√H and
  B₀|A+f give H^{1/2+o(1)} forbidden partners per u. This counts **all** B, including primes later discarded from the grids
  (p≡1 there), so it is a valid superset. ✓
* Same pair:
  - U: the residue (b−a)²−4f lies in (0,ab).
  - P with A+B=S: (2r−c)²−f lies in (0,rc).
  - P with A+B=r+c: the ratio 3+c/r+2r/c lies in (5.96,5.99), and f/(rc)=O(1/H). ✓
* Different pairs:
  - The η-cut is counted as pairs (v,k) with kλv≡n mod u. The Kloosterman completion gives error O(√u log²u) per d. The
    remainder over d≤H^{1/8} is H^{5/8+o(1)}. The sieve main term at s=4 is ≍ηH/log H.
  - After the cut, f≤2Y/(ηH)=O(1) and B contains ≤1 selected prime, so the conflict graph has bounded degree.
  - A diagonal of the grid gives ≫H/log H pairs; a greedy small proportion is chosen on U first, then on P. ✓
  - Trivial variant (k≤cH/log H excluded): degree O(log H), ≫H/log²H pairs. ✓

## 5. §13 nearly quadratic exclusion — PASS
* Selected primes exceed √L. log p≍L and F≍H≍(log p)^{1/(2−ε)}.
* An endpoint cannot hold two selected primes (H²>L). `m₀b₀|k+1`, hence `m₀b₀fh=A+B+f≤4L`. This gives L^{1+o(1)} tuples, and
  each tuple fixes k. ✓
* Case analysis by what B holds:
  - Unselected: the tuple determines B, hence A and u, hence one partner.
  - Partner: `u|λfk²−nm′`, which is positive since fk²≥m′v>4m′≥nm′ and polynomially bounded. So u has O(1) choices and v is
    determined.
  - A different cell: (tuple, u) gives ≤1 edge, so H·L^{1+o(1)} edges in total.
  - Removed cells: L^{1+o(1)}+H^{2−ε/2+o(1)}=o(H²/log²H).
* Blocks: K=H^{1/3}. A Markov step plus a diagonal gives ≫K good block pairs. Per-step exclusions
  O(K·H^{1−ε/2})=o(H^{4/3}/log²H). ✓
* The conflicts depend only on cells and intervals, never on p, so nothing is averaged over p (as the note states).

## 6. §14 inverse digits — PASS
`nZ_y≡x+y (4y)` gives m,l integral and ≡1 (4), with 1≤m<4n. The identity `n(Z_y−mZ_x)=x(1−ml)` and Z≡3 (4) give
ml≡1 (4n), using (x,n)=1 at primitive rows. m=1⇔n|d. `Z_y/w=1+my/x`, so w≥Z_y/6, or Z_y≤6w_old, forces payment. On U,
`Z=S/4+2·coordinate` gives m=l=9; on P, m=l=1. ✓

## 7. Replays (bounded, all <90 s)
* **§14 on real paths** (my sweep, own Python): all 383 fresh maxima of the 65 primes p≡1 (24) in [73,4000). Checked: m,l
  integral, ≡1 (4), 1≤m<4n, ml≡1 (4n), m=1⇔paid, and both pay-forcing tests (146 and 20 instances). 0 failures.
* **§11 toy instantiation** (`toy11.cpp`, own C++).
  - Setup: p is fixed only modulo 4·lcm(1..Y)²·∏u, with p≡1 at every non-selected prime power (a degenerate sterile point;
    q≠73 and no 73-adic behaviour). Every row quantity with y≤Y depends only on these residues.
  - Runs: H=2·10⁴, 10⁵, 4·10⁵, with |U|/|P|=3/3, 11/20, 33/68 (diagonal lists).
  - All prescribed rows have the stated n, signs and payment status. The complete per-y sweep's gap records and fresh maxima at
    y≥1.85H are **exactly** U then P, with no early paid row. Payments over all rows and d (reduced enumeration) are **exactly**
    the P rows. Digits are 9/9 on U and 1/1 on P.
  - Even the unfiltered lists had 0 Type II tests with endpoints ≤Y (census confirmed by brute force over all k|A+B at H=2·10⁴).
    So these toys exercise §11 but not the necessity of the §12 selection.
* Not replayable: the 73-adic sterile input; the actual primes (log p≍H); the analytic steps of §§12–13 (checked by hand).

## 8. Earlier coverage edits
The §0 Review line, the §0 Label/Scope, the §10 avoidance remark (non-primitive d=1 rows, j₀ row paid) and the §10 panel
coverage sentence all match `REVIEW_RECORD_R1C_OPUS.md`. ✓

## 9. Optional
* (i) §0 Label: name Weil and the linear sieve explicitly next to "§12".
* (ii) §11: one sentence that "budget" means y≤Y=2.01H for both Type I and Type II statements.
* (iii) §12: say explicitly that the forbidden-partner and conflict sets are computed over **all** B (including later-discarded
  grid primes), which is what makes the final selection consistent.
* (iv) §13: give the run length in p, ≫(log p)^{1/(3(2−ε))}.

Not checked: the inputs of §3 (WILD §4, ET Prop 1.9, R17_WALK), the Linnik exponent, and the sieve constants beyond the
s=4 finiteness.
