# REVIEW_TWO_OPUS — hostile cross-model review of z127 TWO

Reviewer: Opus 5.5 (Claude), side agent z127-rtwo. Object: `notes/z127/TWO.md` and `scripts/z127_two.py` at
`1dd8894fa` (diff `446540a69..1dd8894fa`: these two files only, no data). Author: Astra. Upstream inputs (TILT, MIN,
EISEN, SWITCH, COST, STARS) taken as stated except where spot-checked below.

**Verdict: ACCEPT-WITH-FIXES.** Triage NULL and STATUS delta none: both agreed. No CLAIMED proof, no major flaw. Every
deduction I checked by hand holds. All numerical claims replay exactly with an independent engine. The fixes are about
attribution, scoping of two sentences, and notation. None changes a theorem.

## 1. What was checked by hand, line by line

**§1, inequality (1) and localization.** Correct.
* Orient an interior 2 to depth `4k+1`; since `4r≢2 (4)` the orientation is unique. The suffix from A is a T→T walk
  (A=T₁), red first since `4k+1≡1 (4)`, of winding `r−k`. Even k gives a cheaper odd return. So k is odd, `h≤k` and
  `j≤r−k`.
* Converse: concatenating an h-approach with a j-return keeps colours, because the depths shift by `4h`. It gives an odd
  return of winding `h+j` with A at `4h+1`. That depth is interior since `j≥1`.
* Equality forces `k=h`. Hence "every such 2 … has depth 4h+1" holds.
* `h≤r`: append blue `q=1` from the last state `T_u` to A. This is always an edge, since both selectors are 1.
  Equivalently, add the digit `x+2` at the final corner. Correct.
* The case analysis `p≢1 (32)` ⇒ `p≡9 (16)` or `17 (32)` is exhaustive under `p≡1 (24)`.
* `A∈S₅` together with `j=2` gives `r≤3`, hence `r=3=h+j`, hence an interior A. Correct.
* "j=2 and no interior A ⇒ h=r" is correct: h and r are odd, `r<h+2` and `h≤r`.
* The `p+1`/`p+16` route works. STARS §6 tip label 4 has neighbours `5 (8)`, giving `D=(2,5)` at depth 5 (ε=+1). Red
  `D—A` with straight `q=3` matches the selectors (−3≡5 mod 8, ≡1 mod 4). The resulting return `T…D—A` has winding 2.
  Reversing it gives `j=2`.

**§2, family (2)–(3).** Correct.
* `B_c` has selector ≡1 (4), and it is a unit since `4c+1≡2 (3)`. At `c=1` it is `(3,5)=E`.
* Red `T_u—U_{c+1}`: straight `3|u+c+1` and mates `−3≡p (4u)`, `−3` = mate of `U`.
* Blue `U_{c+1}—B_c`: straight `4c+1|(c+1)+3c` and mates.
* `p∤4c+1`: the only candidate is `c=(p−1)/4≡0 (3)`.
* Localization: depth `8m+5` → 5 holds by substituting an even saving. At depth `1 (8)`, `B_c` is not terminal (its
  selector is ≡2 mod 3). With `A∈S₅` the arm reaches `B_c∈S₉`, which forces depth 9 and an interior A. Correct.

**§3 Theorem.** Correct in both directions.
* The mate condition `G≡−4c−1 (12c)` is equivalent to `G≡7 (12)` with `c|H`. I checked both implications using
  `c≡1 (3)`.
* The selector choice becomes the mate choice under `G↦N/G`, since `GQ≡p (12c)`. The complement is also `3 (4)`.
* Straight case: the mates give `q≥8C−1>3(b+c)`. The selectors give `q≡1 (3)`, `q|b+c` and `c,b|(p+q)/4`, i.e. Type II
  at q. `p∤q` holds since `q<2p` and `q≢1 (4)`.
* Bounds:
  * `Y=HQ−9bc` and `d=KQ−9b≡2 (3)`, so `d≥2`.
  * `(8C−p)(8C−1)≤p+36C²` gives `28C≤8(p+1)`.
  * `(p+36C²)/(8C−1)≤(p+36C)/7` is equivalent to `0≤8p(C−1)+36C(C−1)`, so `Q<3p` and `Y<p`.
* Jacobi `(p/G)=−1`: `(−1/G)=−1`. For odd `ℓ|H`, `(ℓ/G)=1` because `G≡−1 (ℓ)` and `(G−1)/2` is odd. At 2,
  `G≡7 (8)` when `2|H`.
* The convexity bound `E₁₄≥3E₁₂−2E₁₁=6` holds, and `E₃₂=2m≥6`. These cover depth 5. Depth 7 follows by reversal.

**§4.**
* (6): `G≡−1 (3)` gives `G≡−1 mod 4·lcm(3b,3c)`, i.e. crossed red `T_{3b}—T_{3c}` (Type II). `G≡1 (3)` gives (4).
  `3∤N`. Correct.
* (7) exactness: the minimum over `xy=9w` of `4·lcm(x,y)` is `4·3·∏ℓ^{⌈e/2⌉}=3m`, attained at
  `(3t₀,3w/t₀)`.
* Every divisor of `N` has the form `G·l/h`. The condition `≡−1 (3m)` is equivalent to `h≡l (m)` with `h≢l (3)`. All
  factors are units, since `gcd(G,bc)=1` and a common prime of `Q` and `w` would divide p.
* `m|4·lcm(b,c)` holds by valuations. Correct.
* (8):
  * kt≡9s is equivalent to `4kΔ≡−p (j)`, with Δ running over all divisors of `Z²`, because `w|Z²`.
  * With `Δ=Za/f`, `4H≡1 (G)` and `4Y≡p (Q)`, the tests become exactly the three stated ones.
  * The split lemma `(jX−pZ)(jY−pZ)=(pZ)²` holds, with `gcd(j,pZ)=1`. At G both `A,B|H` is impossible (`2H<G`). Mixed
    p-placement gives Type II at `x=pH`. At Q, both `|Y` gives Type II and mixed gives Type I, with `p∤n` when the
    p-factors are unmatched. Correct.
* Gap lemma ("keeping G cannot shrink w"):
  * `a≡1 (G)`, so `a≥4H`.
  * `l=H²/a` is integral, `16l≡1 (G)` and `16l≤G+1`, so `a=4H`.
  * This contradicts `a≡1`, `H≡2 (3)`. Correct, given `w′≡1 (3)` as in (6).

## 2. Independent computation (own engine)

Everything ran in one process, `ulimit -v 1000000`, under 1 s each, in `mktemp -d` scratch (`/tmp/rtwo.*`).
* **Engine:**
  * explicit products `A^t, B^t`, with the check `H F=G H`, `H=[0,1;p,0]`;
  * the rectangle from MIN §1's continuant formula;
  * my own divisor, Jacobi and ES-split routines.
* **Author script:** replayed. It reproduces the table output.
* **Table rows (all five):**
  * p is prime and ≡1 (24), and all divisors of `M` are ≡1 (3);
  * (4) holds, with all §3 bounds and Jacobi;
  * **all 152 ordered lifts (5)** (64,4,16,64,4 = τ(M)²) close exactly. Every rectangle entry is positive and prime to
    p. Depth 5/7 entries are ≥6 and depth 3/9 entries ≥4. Odd-depth labels are even;
  * the named values `E₁₀,E₀₁,E₁₁,E₂₁,E₃₁=4c+1,E₄₁=6c,E₅₁=G,E₄₂=Q,E₁₂=2d,E₂₂=R,E₃₂=2m,E₂₃` match, as does the
    `9Q(k′R−c−1)` identity;
  * the reversed rectangle equals `E_{6−i,6−j}`, and its far end gives `6b,G,Q`.
* **(7)/(8):**
  * The (7) pair list is non-empty iff N has a divisor ≡−1 (3m).
  * Each (8) test is non-empty iff a direct enumeration of **all** splits `j/(pZ)=1/y+1/z` (every divisor of `(pZ)²`)
    finds the stated type.
  * There are no Type I splits at `x=pH`. Table pairs `(179,19)`, `(11,50)`, `(2,49)`, `(1675,1)` and the empty row at
    14281 are confirmed.
  * The "II offset" column equals the **least** Type II offset q in each row (15,7,7,11,7).
  * The 37321 exit is an exact Type I identity (only `z` is a p-multiple). The 218761 remark holds: `95 | N`,
    `95≡−1 (96)`, not `(192)`.
* **Theorem brute force:**
  * Scope: 88 primes `p≡1 (24)`, `97≤p<6000`, and all `b≤c≤40`, `b,c≡1 (3)`.
  * For each of 9720 divisors `q≡3 (4)` of `p+36bc`, the MIN (2) crossed-red condition holds iff (4) holds for q or
    `N/q`. That gave 268 crossed edges, each satisfying all §3 bounds and Jacobi.
  * Straight case: the mate choice never occurs. In all 41 selector cases, Type II holds at q with `b,c|(p+q)/4`.
* **(3) edges:** 4480 direct MIN (2) checks, with u|M and u≡1 (3), and c≤58.
* **Broad (5):**
  * 150 further primes `p≡1 (24)` from 100009 to 117889, using the first (4) hit with `b,c≤30`;
  * 600 lifts, with all rectangle, bound and identity checks above. Here `u≡1 (3)` was used rather than a failed 3,
    since the algebra needs only that.
* **F1 sanity:** for p an odd square ≡1 (24) (`n<400`, 27720 `(b,c)` pairs), there are **zero** (4) hits, as Jacobi
  predicts.
* **COST donors:**
  * (5) at 73, 457, 601, 1129;
  * (8) at 241, 337, 433, 1201.
  * All close, with positive rectangles. Their G tapes end in A-power 1, supporting `j=2`.

**Not checked:**
* upstream realization, positivity and no-wrap (EISEN/SWITCH/TILT/MIN §2), taken as stated;
* any prime with `r>1` (none known), and actual values of h, j or minima at any prime;
* STARS §6 prefix identities;
* COST §4's `[D₀]` claim that the last doubled digit is 2 (used only for finiteness of j);
* external priority.

## 3. Critique and required fixes

These are all minor and do not change the verdict.

* **F1 (§0 Label/Review).** Replace "no independent replay yet" with this review's coverage (§2 above). Keep the
  "no prime with r>1" caveat prominent.
* **F2 (§1, attribution).** The `h=1` case of (1)'s localization is already STARS §6 "Global exchange": with a
  depth-five A-arm, every interior 2 is at depth 5 or `4r−5`. Cite it as the precedent. The new content is the
  equality/converse form with the second price j, and the forcing `A∈S₅ ∧ j=2 ⇒ r=3 + interior A`. Also say explicitly
  that `h≤r` uses the always-present blue `q=1` edge `T_u—A`.
* **F3 (§4, after (7)).**
  * "in every common class mod m, all the divisors of G and Q in that class have one and the same sign" must read: in
    every class mod m that contains **both** a divisor of G and a divisor of Q. Two divisors from the same bag in a class
    with no divisor of the other bag are unconstrained by (7).
  * The `b=c=1` sentence ("exactly every prime factor of p+36 is 1 mod 3") holds only **given** a (4) hit at `b=c=1`
    and the Type II miss. Without a factor `G≡7 (12)`, a prime `≡5 (12)` dividing `p+36` is not excluded by this
    argument. State the conditional.
* **F4 (notation).** The heavy symbol reuse makes the note hard to audit:
  * G is both the tape and the factor ("G_tape" appears once);
  * H is MIN's matrix `[0,1;p,0]` and also `(G+1)/4`;
  * K is the continuant and also `H/c`;
  * D is the state `(2,5)` and also TILT's diag;
  * h, j are the §1 prices and also the letters in (7)/(8);
  * k, t, s, m, a, d, l are redefined between (5), (7) and (8).

  At minimum, rename the §4 letters and the factor G. The reader should never have to infer from context.
* **F5 (§0/§3 wording).**
  * "no middle 4" should say "no label 4 at depths 5,7". Depths 3/9 can carry 4, e.g. `E₂₁=2(c+1)=4` at `c=1`.
  * Define "row 3" (the offset-3 Type II row, starts `u|M`) at first use in the Theorem.
* **F6 (§4 (8), framing).** Say plainly that the three tests are the classical first-denominator Type II/Type I tests at
  `x=pH` and `x=Y`, i.e. reformulations and not new inventories. The parameter k is used only at `k∈{1,p}`. The
  "two budgets" phrasing in §0 ("two actual inventories for removing the weight 9") reads as more than that.
* **F7 (§5, optional).** Label the column "least II offset", which is verified. Optionally extend the script with the
  `E₃₁,E₄₁`, reversal and direct-split equivalence checks used here.

## 4. Debate and challenge

* **Is anything here pressure on ES?** No, and the note says so. The conditional content is:
  * under no Type II, `p≡1 (24)` and `p≢1 (32)`, any depth-five A-arm forces `r=3` with an interior A;
  * any (6) hit forces either Type II or a winding-three minimum.

  Neither (6) nor a depth-five A-arm is supplied at every prime. NULL is the right triage.
* **Strongest point.** The exact crossed-edge classification (4), with the Jacobi constraint `(p/G)=−1`. It is a genuine
  nonsquare detector: (4) is impossible at odd squares, confirmed by computation. So the family passes the F1 screen
  for the right reason.
* **Weakest point.** §4 (7)/(8). (7) is just "N has a divisor ≡−1 (3m)", restated through a factorization `N=GQ`. (8) is
  standard pivots. The claimed "sign rigidity" is a necessary condition on a hypothetical counterexample with no
  mechanism to contradict it. The gap paragraph's shrink lemma only shows that one naive descent (keep G, divide w)
  is impossible.
* **A falsifier the author could add.** Search for primes `p≡1 (24)` where Type II misses at offset 3 and also every
  (6) with small w misses. This is an empirical measure of how often the §3 family is empty at small w. It is cheap,
  and it would show whether (6) is a plausible universal supply.
