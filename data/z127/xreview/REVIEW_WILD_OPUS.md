# Hostile cross-model review: z127 WILD (`7e7077977`), Opus

Object: `notes/z127/WILD.md` and `scripts/z127_wild.py` at `7e7077977` (diff `446540a69..7e7077977`, lane files only).
Author lab: Astra (GPT). Reviewer: Claude Opus. Inputs taken as given: z126 WILD §§1,6–7 (itself reviewed twice),
Z68_SIGN Lemma 1, DEDEKIND_ES Thm 4.5 / Cor 4.6, TRYHARD NF1.

**Verdict: ACCEPT-WITH-FIXES.** No CLAIMED proof, no major flaw. Every deduction in §§1–3 I checked by hand holds. One
genuine slip (§3, `q′=v/3`), one label-inheritance omission, and some form and credit fixes. Triage NULL is right. ES stays
open; the note does not suggest otherwise.

## 1. Coverage

* **By hand, line by line:** §1 Lemma (1) in both directions, the coprimality, sign and range claims, construction (2),
  the length formula and the `L(n/x)` bounds; (3) in both orientations, including the two reversal remarks; §1.1 Test
  (both directions of the equivalence, `H≡2 mod 4` via reciprocity, `b≡1 mod a`, `p≡a mod b`, the small-prime exclusion,
  and `b=a+1, a≡1 mod 8`); §2 for `H≤4`, the price-five alternative, table (4), the U involution and the singleton/square
  claim; §2.1 (only Q can work modulo 4, the Type I payment at `p≡4 mod 5`, the impossibility of Type II, and both Type I
  size inequalities); §3 (W and q′, `q′≠2Z`, the uniqueness consequence, `W>400Z²`, the general-R partner v with
  `D(v)=(R+1)/2`, and the lcm growth); the §0 screens F2 and F4.
* **Independent code** (my own HJ, continuant, factoring and Euler-criterion code, not the lane's). It ran in
  `mktemp -d` scratch under `ulimit -v 900000`, as one process. Results:
  * **Brute force over all negative labels and all cuts**, all 165 primes in the six Mordell classes below 60000
    (one run of about 260 s; the only overrun of the 90 s guideline). The word-side H equals the shift-side H, and
    `H<l`. Every minimizing pair is coprime. Every negative divisor of a minimizing shift lies in `(H,p)`, has a negative
    complement and realizes the pair. The length is `2+L(a/a′)+L(b/b′)`. The §1.1 saturation test agrees with direct
    lengths, and saturation implies `H≡2 mod 4`, `b≡1 mod a`, `p≡a mod b`. `H≤4` implies `λ≤3`. 0 failures.
  * **Shift-side run (Lemma (1) assumed)** over all 6628 Mordell-class primes below 3·10⁶, plus p=32044321.
    * §1.1 saturation test against direct lengths: 0 failures. Saturated cases with `H>2`: six, all at `H=6`, all with one
      block empty, all of length 7. They include 2762761 (only the shift 6p+1) and 940921 (both orientations).
    * Every active price-five shift, whatever H is (5938 shifts): either a `q≡4 mod 5` exit of length 3 exists, or every
      prime of m is `1 mod 5`. In the 466 misses, the full negative-label list of 6m, with MIRROR's D computed directly
      as `(rs−1)/q` and with L, equals table (4) exactly.
    * §2.1: exhaustive NF1 search at every Q in U, both types, all X,Y with `XY | (Q+1)/4` or `(Q+p)/4`. No Type II
      payment ever. 443 Type I payments with `p≡1 mod 5`, all with `Q ≤ 0.0024·W²`, so the 400W² bound holds and is very
      loose. In 163 cases with `p≡4 mod 5` on the 5p+1 branch, the Type I triple `(5d, bd, 5bdp)`, `d=(Q+p)/20`, was
      verified exactly in rationals.
  * **§4 directed closure**, re-implemented independently (BFS; neighbours are the inverse label plus every negative
    divisor `<p` of every two-deletion shift). At 1423321 the closures through heights 4 and 5 have 8 and 14 labels and no
    exit; height 6 has exits. At 32044321 the closure through height 4 has 4 labels and no exit; height 5 has exits. This
    matches the note's ceilings 6 and 5.
  * **Also checked:** H=5 and a miss at 32044321; `4/241=1/66+1/723+1/15906`; `3364=4·29²` with `χ(29)=−1` at 3361; the
    four negative divisors of `6·2762761+1`, all of length 7.
  * The lane script replays as stated (0.16 s).
* **Not checked:** z126's inputs (digit lemma, prefix theorem, sieve), which are used as black boxes; the "for large Z"
  assertions of §3 numerically (they were checked by hand only); saturation with both blocks nonempty, which never
  occurs in range (by the §1.1 congruences it first becomes possible at `H=14`, `(a,b)=(2,7)`); the brute force of
  Lemma (1) above 60000; any priority search beyond the repo notes cited.

## 2. Substance: line-by-line notes

**§1 Lemma.**
* **⇒ direction.** Z68 Lemma 1(ii) with cut letter `b_{j+1}` gives `Z·p+Y=X·q`. Here `a=Z=K(b₂..b_j)`, which is 1 for
  `j=1`, and `b=Y`. So the cost pair always comes from a shift. Correct.
* **The bound `H<l`** comes from `a=1`, `b=[−p]_l`.
* **Coprimality.** All primes of `gcd(a,b)<l` are residues, so a negative prime factor of q divides the reduced shift.
* **Range.** `χ(ap+b)=χ(b)=+1` gives the negative complement. Each of q and d is at least `l>ab`, and `ap+b<lp`, so both
  are below p.
* **Converse.**
  * **t is an integer.** The residues a′ and b′ make `q+a′b+ab′` divisible by a and by b, and `(a,b)=1`.
  * **`t≥2`.** This follows from `q>ab`, also when `a′=0` at `a=1`.
  * **The denominator is r.** Z68 Lemma 1(ii) gives `a·A≡b mod q`, and `a·r≡b` holds as well. With a invertible and
    `0<A,r<q`, we get `A=r`.
  * **The first letter** is `(p+r)/q=⌈p/q⌉≥2`.
* **Length bounds.** The bound `L(n/x)≤(n−1)/2` off the all-two word holds: raising letter i adds
  `K(left)K(right) ≥ i(j−i+1) ≥ j`.
* **(3).**
  * **Both shifts.** At `p+k`, `r=k` and `s≡k⁻¹`. At `kp+1`, `s=k` and `r≡k⁻¹`. Either way `D=(ks−1)/q` (respectively
    `(rk−1)/q`) lies in `(0,k)` and is `≡−1/q mod k`, so `D=z`.
  * **The block.** It is `HJ(k/[−q]_k)`, the reversal of `HJ(k/z)`, since reversal inverts the denominator.
  * **Reversal remarks.** `qd≡1 mod p` at `kp+1`, and `qd≡1 mod k` at `p+k` when `p≡1 mod k`. Both are correct.

**§1.1.**
* **Saturation as a congruence.** Saturation is exactly "every negative divisor is `≡x mod H`": an all-two block forces
  `a′=a−1`, i.e. `q≡b mod a`, and likewise `q≡a mod b`.
* **The list.** The three items follow from testing a negative prime alone, its products with one positive prime, and
  products of three negative occurrences, using that x is a unit. The converse holds because a negative divisor has an
  odd number of negative occurrences, and with exactly two occurrences that number is 1.
* **The congruences.** `n≡x²` gives `b≡1 mod a` and `p≡a mod b`.
* **Parity.** `2≢1 mod H`, so n is odd and a,b have opposite parity.
* **`4|H` is impossible.** Then `Q≡1 mod 4`, and `Q≡1 mod 8` if `8|H`. So
  `χ(Q)=(p/Q)=(−ab/Q)=(Q/a_odd)(Q/b_odd)=1·(p/b_odd)=χ(b_odd)=+1`, a contradiction.
* **`b=a+1` case.** `b≡1 mod a` forces `b≥a+1`. Then `b | a²−1`, and the quotient is `≡−1 mod a` and `≤a−1`, so `b=a+1`.
  This gives `b | p+1`. An odd prime P of b then has `(−1/P)=(P/p)=1`. So b is even, `≡2 mod 8`, and `a≡1 mod 8`.
* All correct.

**§2.**
* **`H≤4`.**
  * **Shape.** Only the shapes `(1,H),(H,1)` are coprime.
  * **Sign.** On either shift, `χ(Q)=(−H/Q)` for an odd negative prime Q.
  * **Congruence.** This gives `Q≡−1 mod 3` (H=3) or `Q≡3 mod 4` (H=4).
  * **Conclusion.** So `z=1`, the length is 3, and Thm 4.5 applies. Correct.
  * **Credit.** This is the length-3 dictionary applied to shifts `p+k`, `kp+1`; nothing beyond Cor 4.6 is claimed.
* **Price five.**
  * **Divisor shape.** Divisors of `6m` have the form `eQ` with `e|6`, `Q|m`. This also holds when `3|m`, and in a miss
    `3∤m` anyway, since `3≢1 mod 5`.
  * **The two shifts.** `p+5≡6 mod 24` and `5p+1≡6 mod 24`, so m is odd and `m≡1 mod 4`.
  * **The miss condition.** The exit `q≡4 mod 5` exists unless every prime of m is `1 mod 5`. Then `χ(Q)=(−1/Q)` on the
    primes of m. U is exactly the set of negative divisors of m, and `Q↦m/Q` preserves U.
  * **Table (4).** The `z` values 4,2,3,4 give the table, and L follows from `HJ(5/z)`.
  * **Singleton U.** It forces m to be the square of a prime: a composite Q has a proper `3 mod 4` prime factor in U.
  * **Under `λ>3`.** Then `min D=2` and `λ=4`, since D=0 and D=1 pay. Correct.
* **§2.1.**
  * **Mod-4 filter.** Only Q survives modulo 4.
  * **The case `p≡4 mod 5` (5p+1 branch)** pays by Type I `(X,Y)=(5,1)`, since `Q+p≡0 mod 20`. This was verified in
    rationals.
  * **Type II is impossible.**
    * `B=5A` would force `XY=5`, which fails since `5∤Q+1` and `5∤Q+p`.
    * `B>5A` overshoots the budget.
    * `5A>B` forces `B=1` and `5A−1=Q`, which contradicts `5∤Q+1`.
  * **Type I size.**
    * **Setup.** The identities `e(p+Q)=FQ−c` hold.
    * **Displayed equations.** With `p+Q=4DAB`, both displayed equations are right.
    * **The bound.** Positivity of the left coefficient gives `DA<F/(4e)`, respectively `DB<5F/(4e)`. This yields
      `Q<5F²/(4e)+c`, respectively `25F²/(4e)+5c`, and both are `≤400W²` for `W≥11`.
  * Correct.

**§3.**
* **W and q′.**
  * `6Z | p+5`, since `p≡−5 mod 2Z` and `Z∤6`.
  * `(p+5)/6≡1 mod 20`, from `p≡1 mod 120`.
  * `W≡11⁻¹=11 mod 20`.
  * `χ(W)=−1`.
  * `q′=2W` has `D=2`, `L=4`.
* **`q′≠2Z`.** Equality would mean `p=6Z²−5`. Then `Z−2 | 18`, because z126 §7 imposes `p≡π mod lcm(1..T)` with
  component 1 at every prime except Z, so `p≡1 mod Z−2`. Correct.
* **The rest of §3** holds as stated:
  * Uniqueness of the prefix minimum forces every other `2Q` with `Q∈U` beyond T.
  * `W≫Z⁴>400Z²`.
  * The general-R partner v has `v≡−2 mod R` and `D(v)=(R+1)/2`. Indeed `2Z≡−1/2 mod R`, and the block reversal holds
    because `p≡1 mod R`.
  * The lcm of J integers below T that are prime to Z divides `p−1`.
* **Slip:** "the exceptional partner `q′=v/3`" is wrong. Here `v=(p+5)/(2Z)=3W`, so `q′=2W=2v/3`, and `v/3=W`. The growth
  conclusion is unaffected.
* **Consistency with z126.** At `Q=Z`, table (4) reproduces z126 §1 list 1 (`h|6`, `r=R`): `D(Z)=4`, `D(2Z)=2`,
  `D(3Z)=3`, `D(6Z)=4`. This is a useful internal cross-check and could be stated.

**§4.** All numerical statements were reproduced by independent code (above). The closure is a directed graph with a
length ceiling. The note correctly declines to read the paths as a descent rule.

## 3. Challenges and debate

1. **Is there any descent here?** §1.1 only proves that some divisor of the same shift beats `a+b`. It does not beat 4, and
   it says nothing once a block has a digit above 2. The note says so twice; the §0 phrase "partial descent" is fair. In the
   one regime where the structure is complete (H=5, a miss, `p≡1 mod 5`), the outcome is a dead end at length 4 with an
   explicit pairing. That is a constraint on counterexamples, not progress toward λ≤3. NULL is the right class.
2. **What does H measure?** `λ ≤ a+b ≤ H+1 < l+1`, so H is a coarse proxy. The data show `H≤4` for about 98% of
   Mordell-class primes below 3·10⁶ (`H=5`: 88, `H=6`: 33, `H=7`: 1 out of 5623 in `[4·10⁵,3·10⁶]`). The proved range
   "`H≤4` ⇒ ES" is the easy bulk, as one would expect from classical small-shift families. Nothing extends to `H≥5`
   beyond the forced table.
3. **Is the §2.1 bound tight?** Observed Type I payments have `Q/W²≤0.0024`, so the true constraint is probably
   `Q≪W²/D`-type with a much smaller constant. The note uses the bound only qualitatively (`W≫Z⁴`), so this does not
   matter.
4. **Falsifiers.** F1–F4 are adequate. F2 is not engaged, since only four-divisibility is used. F3 is not engaged
   either: reciprocity uses that p is prime, and the composite analogue of `χ(Q)=(p/Q)` fails.

## 4. Required fixes (by location)

1. **§3, last paragraph:** replace "`q′=v/3`" by "`q′=2v/3` (and `W=v/3`)".
2. **§0 Label:** state that §3 is PROVED **relative to the full dependency list of z126 WILD §§1,6–7** (Elsholtz–Tao,
   `Z66_UCOVER`, fixed-AP PNT, and Linnik for option (b)). The current "take the inputs of …" is ambiguous about
   inherited hypotheses.
3. **§0 Result/Scope, form:**
   * Define "price" (= the cost `ab`, minimized as H) before its first use.
   * Define "active shift" (a price-five shift with a negative divisor) before its first use.
   * Move "In particular `l≥11`" so that it follows the scope (it holds because 2, 3, 5 and 7 are residues in the six
     classes).
4. **§1.1, first paragraph:** rephrase the drop as "if not saturated, some negative divisor q of n has
   `L(p/q) ≤ a+b−(j−1)/2` for some `j∈{a,b}`, `j>1`". The current "a trial attaining that upper bound can drop" reads as
   if such a trial must exist.
5. **Credit line:** add one. The ⇒ direction of (1) is Z68_SIGN Lemma 1(ii), and the converse is its (iv). §2's `H≤4`
   payments are length-3 instances of DEDEKIND_ES Cor 4.6 and Thm 4.5 on small shifts. No new ES family is claimed.
6. **Review field:** cite this file.

Optional: §4 could be relabelled CERTIFIED (exact, two independent engines: the lane script and this review's re-implementation,
with the coverage in §1 above). Optional: record the z126 list-1 consistency remark under §3.

## 5. Triage

NULL (partial descent; unpaid paired case). STATUS delta: none. No FRONTIER change is warranted. At most, a §6 one-liner
could merge this with the z126 prefix-minimum line: "the unique prefix D=2 at 2Z has an explicit remote D=2 partner
`2W=(p+5)/(3Z)`". That is the orchestrator's call.
