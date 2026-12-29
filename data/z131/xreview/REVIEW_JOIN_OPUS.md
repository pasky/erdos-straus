# Hostile review: z131 JOIN at `18a45b6a2` (Opus, cross-lab)

Reviewed: `git show 18a45b6a2:notes/z131/JOIN.md` (133 lines, all §§0–5). The diff `a0563abc2..18a45b6a2` adds no JOIN
scripts or data. Inputs consulted at the hypothesis level: CHARGE §§1,3 (z129), TWO §1 (z131), SMALL §1 (z131), PIVOTS §4
(z129), FRESH §1.1 (z127), LIT_SCOUT §2 (z84). Reviewer: Claude Opus. No author contact.

**Verdict: ACCEPT-WITH-FIXES.** The fixes are about form and precision. I found no mathematical error. **No CLAIMED proof** and
no major flaw. Triage **NULL** agreed, STATUS delta none.

## 1. Line-by-line checks of the main deductions

**§1, the identity (all hand-checked).** From `r|m|b²+4p` and `r|vb²−4a` we get `−4pv≡4a`, so `r|pv+a`. At s we get
`g(pv+a)≡0`, and `(g,s)=1` because `g|b` and `n=4b−1`. Then `4aBD=(pv+a)(F+1)/(Fv)=p+(a+B)/v`, and multiplying by `pv`
gives `4/p=1/(aBD)+1/(pavD)+1/(pBvD)`. The example classes: `41·7=287≡−1 mod 72`, `(2/s)=1` for `s≡7 mod 8`, and for
`p≡1 mod 24` we have `p mod 36∈{1,13,25}`. So `−p∈{35,23,11}`, and neither 5 (=r) nor 7 (=s) is in it. ✓.
The "Type I" side remark is **verified numerically**: if `f|9p+1` and `f≡−p mod 36`, then with `B=(9p+1)/f` and
`D=(f+p)/36`, a monomial search found `4/p=1/(BD)+1/(9D)+1/(9pBD)`. It holds at all 6 test pairs of the 213 found for
`p<3·10⁵`.

**New observation, which sharpens the "join".** The middle payment denominator is
`9pD=p(F+1)/4`. That is exactly the **face `p(z+1)/4` of the composite label `z=F=rs≡3 mod 4`**, and `F|mn`. So the
precise content is: the 3 mod 4 divisors of t, m and n individually are face-sterile, while the cross product `rs` pays on
its middle face. The note never says this. It should (fix 1).

**§2/§5, the levels and lifts (hand-checked, and also replayed).**
* `tx₀=pC+H²`, `x₁=HI` with `mI=p+Hb²` (equivalent to `m|4p+b²` because `4H≡1`), and `x₂=bV` with `nV=p+(b/2)c²`
  (equivalent to `n|c²+8p`).
* The r- and s-parts follow from `9p≡−1`, `3b≡2` and `9c²≡8`.
* All k are `≡3 mod 4`, using that b is even (`sl≡7 mod 8`).
* Credits and debts are (1,H), (H,b) and (b,c), using `(H,C)=1`, `(b,I)=1` and `(c,V)=1`.
* The CHARGE §3 lock hypotheses hold. At level 2, `g=2` is squarefree and divides x₂, `R=b²c²/2`, `U=bc/2` and
  `D_lock=b/2`. The orders of (2) are `P^.4`, `P^.7` and `P^.7` against `k≥P^.95`. The debts are strictly decreasing:
  `H>8X>7X/4≥b>X>X/3>c`.
* The three old identities `4/p=1/x_i+1/(pC_i)+h_i²/(pZ_i)` reduce exactly to (6).

**§3, the faces of s.**
* The prime-numerator criterion (coprime y₁,z₁ with `y₁z₁|denominator` and `s|y₁+z₁`) was re-derived. It needs
  `s∤(s+1)/4`, which holds.
* The `p(s+1)/4` face: `9b′≡a`; equality forces `9|(s+1)/4`, which is false since `(s+1)/4≡2 mod 18`. Otherwise `aw≤2`,
  so `s|4a²w−9∈{−5,−1,7}`. **This is exact for s≥79**, and the note's "large s" can be made that precise.
* The X/Y faces: the monomial exponents, the sign argument, the 3-adic argument (`3∤X_s` because `p≡s≡1 mod 3`) and
  `Y_s≡1/4>0` are all ✓.
* The counting is `≪P L P^(−.1α)`, so the note's L² is generous. `suv=o(P)` absorbs the +1 term. ✓.

**§4, supply and moments (checked at exponent level).**
* μ is `log(.001/α)/24` and Chebyshev applies.
* The q-class modulo `4t rad C` exists (C is odd, `j≥3` leaves `m∉{0,−1}`, and `r>C`).
* `Q`, `J`, `K` and `M≥P^(.048−o(1))` are as stated.
* The discards are justified. `q|b` or `l|c` makes (5) impossible. `q|9b²−4` and `l|9c²−8` are exactly what is needed
  for `(ql,9p+1)=1`. Each costs `O(1/Q)` or `O(1/J)` relative.
* Second moment:
  * Shared q: at most 2 b, because b lies in one class mod r on a length below rq. That leaves O(1) l′, each carrying
    c-mass `K/l′=O(1)`.
  * Shared l: at most 2 c, because `X/12<sl`. The other q′ carry mass `Qr/X=o(1)`.
  * Both shared: O(1).
  * So the variance is O(M), with no gap.
* The joint moduli are `≤P^(.2+o(1))`. The GRH relative error is `≤P^(−.28)`.
* Face multiplicities: at most 4 successes per q or m, and O(1) per l or n, because `q|4p+b²` has `≤20` prime factors
  `≥P^.049`.

**§5, the gcd bookkeeping (checked).**
* `(D,rstql)=1`, because `D=(rs+1)/36` and `q,l>P^.049>D`.
* The divisibility targets `9H²−C`, `9Hb²−1` and `9(b/2)c²−1` follow from `d|9p+1`. They are nonzero and `≤P^(.15)`.
* The moduli are `≤P^(.25+o(1))`. The union bounds over t and over the pairs (r,s) are o(1).
* (4) is at most `9·C²·P^(9η)≤P^ε`, by sub-multiplicativity.
* Minor point: D is **always even** (`72|rs+1`), so the "at 2" clause in §5 is always active. It is harmless, but should be
  said.

## 2. Replays (scratch `mktemp -d`, uv, `ulimit -v 2e6`, single process, <60 s each; not committed)

* **The s-faces, for hard p<4·10⁶ and primes s≡7 mod 72 dividing 9p+1, 79≤s≤20000 (411 (p,s) tests, exact
  two-unit-fraction criterion):**
  * the `p(s+1)/4` face has **0 hits**, as the exact proof predicts;
  * the `(p+s)/4` face has **89 hits**, e.g. (53281,79);
  * the `p(ps+1)/4` face has **41 hits**, e.g. (15121,439).

  The X/Y face sterility is therefore purely asymptotic, with saving `P^(−.1α)`, and it fails at roughly 20–30% of
  practical s. This does not contradict the note, but the note should say it (fix 3).
* **§1:** the ES identity was checked at all 13 (p,r,s) pairs with r≡41 and s≡7 mod 72 dividing 9p+1, p<4·10⁶, together
  with `9pD=p(F+1)/4`.
* **The §2 chain algebra:** I built 11 full toy chains (q, l, t, H, b and c from the note's congruences) and asserted
  integrality of (3) and (6), the factorisations of `x_i`, k≡3 mod 4, the exhibited credits and debts, and the ES
  identity. All pass. At toy scale none is direct (k<p fails), so the CHARGE minima were not tested numerically.
  Unavoidable.

## 3. Critique and debate

* **Novelty and framing.**
  * r and s are chosen *first*, as prime factors of 9p+1. The chain is then planted so that `r|m` and `s|n`.
  * The payment is the classical II2 divisor test, almost always available by the same moment argument with a single
    prime `≡35 mod 36`.
  * Scope says this honestly. The §0 *Result* sentence ("an ES payment joining proper factors of the two receiving
    labels") still reads as if the chain produced the payment.
  * Almost-all ES is classical (Vaughan), and the method gives no exceptional-set gain. NULL is correct.
* **"Sterile" is a weak notion.** It covers only the three faces of 3 mod 4 divisors. r (≡1 mod 4) is not tested at all,
  and r or s could pay through other (a,v). The note restricts its sterility claim correctly. Keep the wording precise.
* **What is genuinely there.** The construction is compatible with three exact CHARGE locks, face-sterile labels and
  P^ε-small denominator overlap. It is a clean worked example. It gives no route to pointwise ES: the residual
  obstruction (joint digit event (1) at a prescribed p) is stated correctly in the last paragraph.

## 4. Required fixes

1. **§0 Result / §1:**
   * State that r and s are prime factors of 9p+1 fixed before the chain.
   * Add that the payment denominator `9pD=p(F+1)/4` is the middle face of the composite label `F=rs|mn`, which makes
     "join" precise.
2. **§3, second paragraph:**
   * Replace "Otherwise splitting…" with "Indeed…".
   * State the prime-numerator criterion that is used (coprime pair, product dividing the denominator, `s∤(s+1)/4`).
   * Replace "large s" with `s≥79`. The face is then exact.
3. **§3 / §0 Scope:**
   * Say that the sterility of s at the `(p+s)/4` and `p(ps+1)/4` faces is asymptotic only, with saving `P^(−.1α)`, and
     numerically vacuous.
   * Optionally cite the toy counts of 89/411 and 41/411.
4. **§1:** Write out the Type I identity `4/p=1/(BD)+1/(9D)+1/(9pBD)`, `D=(f+p)/36`, for the "latter by Type I" remark.
5. **§5:** Note that D is always even, so the "at 2" clause always applies. §3's L² can be L (optional).
6. **§0 Review:** Record this review. Any later edits are unreviewed.

## 5. Coverage pinned

**Checked:**
* §§0–5 line by line.
* Every displayed identity by hand, and the CHARGE §3 hypotheses at all three levels.
* The §§4–5 probabilistic bookkeeping at exponent level, including second-moment overlaps, discards, the modulus budget
  and the union bounds.
* The screens F1–F2 (sign arguments).

**Not checked:**
* The proofs of CHARGE §3, Elsholtz–Tao Thm 1.1 (statement taken from memory: `Σ_{p≤N}f(p)≪N log²N log log N`) and the
  GRH progression estimates. I took these as inputs.
* WILD_ES §6, WILD2 §6, COVER and CROSSPAY §§3–4 (cited only for comparison).
* Priority beyond the classical II2/Vaughan observations.
* Any asymptotic-range numerics, which are impossible at this scale.
