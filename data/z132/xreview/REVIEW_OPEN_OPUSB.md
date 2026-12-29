# Hostile cross-lab review of z132 OPEN (`bf65f51ed:notes/z132/OPEN.md`), reviewer B (Opus 5.5)

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error. The fixes are about form, definitions and scope. The note
proves **no** ES result and claims none. It is a CONDITIONAL (Dickson) obstruction for one directed search: the
two-deletion plus reversal walk of z127 WILD §4, at height ≤6, on the `p+5` branch. Triage BARRIER-SCOPED and STATUS
delta "none" are both correct.

Object: `git diff 471e59584..bf65f51ed` touches only `notes/z132/OPEN.md` (156 lines). There are no scripts and no data.

## 1. What was checked, and how

### 1.1 By hand, line by line
* **§1 setup.**
  * Rule (1) is equivalent to `q·K(w₁..w_{i−1})`. It agrees with z127 WILD §1/§4 and with `scripts/z127_wild.py`, where
    the cut index j runs from 1 to len−1.
  * Start words: `HJ(p/hZ) = [6W/h] ++ HJ(hZ/5)` with remainder 5. Since `hZ≡h (5)`, the tails are `HJ(5/[−h]₅)` for
    `[−h]₅ = 4,3,2,4`, so the lengths are 6,4,4,6.
  * Signs: χ(Z)=χ(W)=−1 via `(p/Z)=(−5/Z)`, using Z≡3 (4) and Z≡1 (5). χ(ZW)=+1.
  * Profile (2) forces Z,W≡11 (20) and p≡1 (8·3·5·7).
* **§2 finiteness.** Every displayed step was rederived:
  * the identity `C p = K(P,A,M)·K(M,B,T) − UV`, also verified symbolically (§1.3);
  * the vanishing of the linear terms, which forces the factors `hZ, jW` with `hj=6C`, `UV=5C`;
  * the integrality of h and j;
  * the 5-adic count that gives `U=5a, V=b, C=ab`, and `a|h, b|j`;
  * (4) and (5), including `(a,b)=1`;
  * the C=1 length bound (`i≡−e (5)` excludes `P=[5]`);
  * case b=1 with its three subcases (`t|4`; `(5−nh₀)a=nt−1` with positive left side, so `a≤5t` and z bounded);
  * case b>1: `a|fWb+1` uses `t≡b (a)`, and `b|eZa+1` uses `z≡5a (b)` and `5∤b`;
  * the u/v sign arguments. In the `v=f²` branch, `t<a/f²` and `a|ft+1` force f=1 and `t=a−1`, which gives
    `b=5a²−5a−1`, odd, a contradiction.

  Every 2-adic nonvanishing used is a positive rational combination, so it holds for **both** 2-adic orientations
  (3,1/3) and (1/3,3).
* **§3 shapes.**
  * `UQ=Lp+jW` (det identity `Li−Ui′=1`).
  * The prefix formulas across M and across T. The sign of the parenthesis follows because HJ convergents decrease,
    strictly for proper T-prefixes.
  * Irreducibility. A bilinear form is reducible iff `ad=bc`; here `bc=0` and `ad≠0`.
  * No one-variable squares occur.
  * Constants are positive because p≡1 mod every prime of M and p≡1 (8). χ(ZW)=+1.
* **§3 item 1.** I checked:
  * D integral (`iL≡1 (U)`);
  * the formula for A, including the 5/(UjW) slack, which needs only W>5;
  * `R=(sW+5)/U` and `V=CR−tjW=5C/U`, which is automatically integral;
  * `D′=(jW+zV)/C` integral via tz≡1;
  * that the residues come from (2) on fixed moduli `Uj, CV`.

  The output word satisfies (3) identically, so it lies in the finite set.
* **§3 item 2.** I checked:
  * `R=ad−cp=aD₁+5c` and the three cases for `R≫W`, `gcd(g,R)=O(1)`;
  * the split `HJ(p/d)=HJ(a/c)++HJ(D/R)` (D integral, `gcd(D,R)|p`);
  * the counts `K≥∏w/2ⁿ` and `O(R^{5/6}log⁵R)`;
  * that D moves by g per L-step in Z.

  All the item 2 shapes reduce to these three cases: `cW+d₀` (C₁=0), `cZ+d₀`, and products with i₀>0 or i₀=0, m>0. Pure
  `ZW` is excluded by its sign.
* **§4.**
  * Every mixed form in the list has Z-intercept a fixed integer, or Z-slope `AW` with intercept `≡D≠0 mod W`. So the
    contents are M-smooth and no form vanishes identically outside the modulus.
  * Prescribing `c_F` from the (nonzero, positive) profile values makes the forms coprime to M, so Dickson stays
    admissible. This is the point that a naive `Z, Z+2` example would break.
  * The second list depends on W. That is legitimate, since Dickson is applied to a finite list for each W.
  * The final class count: the fixed progression (M and f) has density independent of W. The forms-avoidance at the
    new primes of N costs `≫(log N)^{−O(1)}`, and the (6) losses total `O(W^{−1/6}log⁵W)`. This works even when R
    shares primes with M or f.
  * ★: `K(v,(f+1)/7,7)=fv−7=p`. The label is f, and `χ(f)=(−7/f)=(f/7)=−1` for f≡27 (56). Pinning `6ZW≡−2 (f)`
    avoids every form, since `k≤5` and `7k−1<f`.
  * Shifts through price five: each `p+k` (k≤4) and `kp+1` (k≤5) has profile value k+1, so it equals (k+1) times a
    positive prime. `2p+2` reduces to `p+1`.

### 1.2 Independent replays

All replays used fresh `mktemp -d /tmp/z132rev.*`, `ulimit -v 2000000`, `timeout 85`, one process each and
`uv run --offline --no-project`. The scripts were my own; I did not use the lane's code.

1. **Engine sanity against z127 §4.** Closure heights 4/5/6 from the length-four labels:
   * at 1423321: 8/14/2158 labels, first length-3 label at height 6;
   * at 32044321: 4/1488/5224 labels, first exit at height 5.

   This matches WILD §4.
2. **Explicit enumeration of the finite set (3).** Search space: both 2-adic orientations, all `a,b≤400` with
   `(a,b)=1` and `5∤b`, `e|6`, and all blocks of total length ≤4, with integrality tested at the profile.

   There are exactly **20 solutions** (10 per orientation), all with `a≤2, b≤24`:

   | a,b,e | P | M | T | length |
   |---|---|---|---|---|
   | 1,1,1 | 2,2,2,2 | – | – | 6 |
   | 1,1,2 | 3,2 | – | – | 4 |
   | 1,1,3 | 2,3 | – | – | 4 |
   | 1,1,6 | 2,2,2,2 | – | – | 6 |
   | 1,2,1 | 2,3 | 2 | 2 | 6 |
   | 1,2,3 | 5 | 2 | 2 | 5 |
   | 1,3,2 | 5 | 2,2 | 3 | 6 |
   | 1,4,1 | 5 | 4 | 4 | 5 |
   | 1,24,1 | 5 | 24 | 5,5 | 6 |
   | 2,1,2 | 2,2,4 | 2 | – | 6 |

   For example, the (1,24,1) word is `[5,(Z+29)/120,24,(W+1)/4,5,5]` with label `(p+144W)/5`. The (2,1,2) word has
   reversed label 4Z, which is not a price-five label.
   * The lengths are {4,5,6}, never ≤3. Every identity `K=6ZW−5` holds symbolically.
   * With reversals this gives **40 distinct labels**, which contain the 8 starts.
   * The odd-profile values of all labels and prefixes involve only the primes {2,3,5,7,29}. So a concrete M needs
     29, for instance because `(p+144W)/5` has c_F=29.

   This confirms the §2 theorem empirically, up to 400. It does not replace the proof, which I checked by hand.
3. **"Dickson-world" closure.** Method:
   * Choose Z, W, p prime, with Z,W matching profile (2) modulo `2¹²·∏_{3≤ℓ≤31} ℓ^{e}` (`ℓ^e≥300`). This gives
     W≈10³⁵ and Z≈10³⁶–10⁴².
   * Verify that all 40 polynomial words specialize to `HJ(p/label)`.
   * Run the full height-6 closure (every cut, every divisor, reversal). Trial division goes by primes ≤31, and the
     remaining cofactor of each label and each prefix continuant is treated as one prime. This is exactly what §4's
     Dickson step would supply.

   Results:
   * 23 faithful trials, including 8 with Z≈W rather than Z≫W.
   * Every trial: **36 of the 40 labels are reached, none of length ≤3**, zero escapes outside the 40, zero negative
     constants. About 230–275 negative arrivals each had length >6.
   * 38 cofactors occur, so the Dickson list for the reached part has about 38+11 forms. The 4 unreached labels are
     mixed labels of length 6.

   This checks the item-1 claim ("length-≤6 arrivals lie in the finite set") directly, without using §2's
   parametrisation.
4. **Real instances (unconditional).**
   * 183 pairs with Z,W≤2000, plus 49283 random pairs with W≤300 and Z∈[10⁵,10⁷], p prime (the inactivity condition
     dropped): **all escape** to length ≤3 within height 6.
   * Of 3 fully admissible pairs below 5000 (p≡1 mod 840, only p+5 active), all escape.
   * I inspected six escape paths. Each went in one step from a start, through a small **negative** prime (7, 17 or 29)
     dividing a prefix continuant. These are exactly the constants that profile (2) makes positive.

   So the trap is not a typical phenomenon. It needs the conditional prime constellation. This is consistent with the
   CONDITIONAL label and gives no realised example.

### 1.3 Not checked
* Dickson itself.
* Completeness of the finite set by computer beyond `a,b≤400` (the proof covers it).
* Item 2's residue avoidance at faithful sizes. The bad density is about `R^{−1}polylog`, far below observability.
  The Dickson-world runs simply never hit it.
* A genuine trapped prime. None is expected: it needs about 50 simultaneous primes.
* Priority.
* Larger heights.
* The `5p+1` branch.
* The z126 prefix setting.

## 2. Challenges considered and dismissed
* **"Growing resultants / nonpolynomial arrivals escape."** Every divisor of `Q·D` is `n·{1,P_Q,P_D,P_QP_D}` with n|a
  fixed integer. Nonpolynomial HJ tails arise only for the item 2 shapes. There each tail is governed by `r=[−D]_R`
  with `R≫W`, and Z is steered off the `O(R^{5/6}log⁵R)` bad residues. The argument is sound and the counting is
  generous.
* **Valuation/CRT conflicts.** These were dismissed by the `c_F` device (§1.1, §4). All profile values are positive,
  hence finite valuations.
* **Order of quantifiers.** The finite set, the candidate lists, `c_F` and M are fixed first. Then f, then W. Then N,
  which depends on W, and finally Z. No circularity.
* **Z≫W assumption.** It is harmless. The simulation traps for Z≈W too.

## 3. Required fixes (by location)
1. **§0 Result: "infinitely many hard primes".** "Hard" is undefined. Replace it with the precise condition: p≡1 mod
   840, H=5, the only active price-≤5 shift is `p+5`, and the first z127 §2 exit misses (all prime factors of m are
   1 mod 5).
2. **§0 Review.** Cite this review (and any companion review); mark "fixes not re-reviewed".
3. **Notation collisions (§§2–4).** The following symbols are reused with different meanings: L (α-numerator, then
   common denominator), M (block, then modulus), C/B/D (block continuant/digit, then coefficients of
   `AZW+BZ+CW+D`), h (multiplier, then `(lZ+m)(hW+i₀)`), and a,c (§2 blocks, then item 2). Rename them in item 2 and §4.
4. **§1 profile.** State that (2) is a target point in ∏ℤ_ℓ, matched only at the primes of the modulus. State that
   "interchanging" means the renamed word is tested at the swapped 2-adic pair (1/3,3). Taken literally,
   "(Z,W)=(1,1) at all odd primes" is impossible for an actual prime Z.
5. **§0 Scope.**
   * Say that the construction is **not** the z126 R=5 prefix setting that WILD §4 suggested testing first. Z is not
     shown to be the least nonresidue.
   * Say that the inverse `5p+1` branch (p≡1 mod 5) is untreated.
   * Say that no unconditional instance is known: the real searches in §1.2(4) all escape.

## 4. Recommended (non-blocking)
* Insert the explicit finite set (the table in §1.2(2), 20 words and 40 labels) and the concrete M-primes {2,3,5,7,29}
  into §2 and §4, with a replay script. This turns "finite list" into a checkable ~50-form Dickson hypothesis.
* Add Dirichlet, CRT/Mertens and reciprocity to the Label line.

## 5. Triage
BARRIER-SCOPED. A FRONTIER §6 one-liner should be merged with the z127 WILD line (same root cause: shortening walks
need unforced divisor selection). No STATUS change; nothing about ES.
