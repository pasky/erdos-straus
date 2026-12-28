# Hostile cross-lab review: z124 WILD (`notes/z124/WILD.md` at `d77e9eb25`)

Reviewer: Claude Opus (author lane: Astra). Diff `903e8d724..d77e9eb25` touches only the note (106 lines); there are no
scripts or data to review.

**Verdict: ACCEPT-WITH-FIXES.** Triage **NULL** (agreed). STATUS delta: none (agreed). No CLAIMED proof. One false side
claim (Fix 1) does not propagate. The algebra of §1 is correct and was replayed. However, §§2–3 as consequences for ES
are restatements of pivot failure at k and c, and the example's "triangle" is redundant. The scope and wording oversell
this (Fixes 2–3).

## 1. What was checked, and how

Hand checks, line by line:
* **Pivots (§1, opening).** 4/p − 1/X_j = j/(pX_j), 4/p − 1/(pY_j) = j/Y_j and 4/p − 1/(pS_j) = j/(pS_j). Opposite
  u, v | N with u+v = hj give hN/u, hN/v. This is correct and matches ESCAPE §2 (3).
* **Table (2).** I derived every entry: qx = (p+k)t − x = pt + y; cy = (pk+1)t − py = px + t; d = 4abt − ap − b = ca − b;
  kc − 1 = 4b(x+y) − pk = 4bx + 1, so H = xb; 4dx = c(p+k) − 4bx = pc + 1; 4dy = 4a(px+t) − pk − 1 = p² + q. Also
  p∤q, because p | q would give p | y | Y_k, and 4Y_k ≡ 1 (p). All correct.
* **Edge projection (3).** The converse uses kX_c = Y_k + H. The involution (k,c,x,y,t,a,b,d) ↦ (c,k,b,d,a,t,x,y)
  checks entry by entry (c′ = 4xa − p = k, q′ = q, d′ = kt − x = y). S_qH = X_kX_c gives
  (kc−1)(q+1) = (p+k)(p+c), which is the stated label identity. The finiteness bounds are correct; q ≥ 3 always, and q
  is bounded too.
* **Square projection (4).** (p+4td)y = q(px+t). Integrality holds because y is a unit mod q: a common prime would
  divide p², and gcd(p,q)=1. Also c ≡ −p (4t) and 4by = pk+1. This is a bijection.
* **Jacobi sign.** For t | S_q and y | Z_q, every prime factor l (including l = 2, which forces q ≡ 7 (8)) has
  (l/q) = 1. With pt ≡ −y (q) and q ≡ 3 (4), this gives (p/q) = −1. Correct. F1 follows: if n = m² then (n/q) = 1, so
  no mixed record exists at all. The coprimality to q is automatic, by the same argument as p∤q.
* **(7).** The four exclusions are correct. x is a unit mod k by 4xb ≡ −1. Then 4x·pb ≡ −p ≡ −4ax gives pb ≡ −a, and
  each match yields opposite divisors of X_k, pX_k or Y_k.
* **(6), (5), majority primes.** I checked these prime-wise with h = v_l(H), α = v_l(X_k), β = v_l(X_c), h ≤ α+β:
  * v_l(x) ranges over [max(0,h−β), min(α,h)], which is exactly s·D(L). So (6) holds.
  * r | X_k ⇔ h ≤ 2α ⇔ H | X_k².
  * gcd(H,X_c) = gcd(H,Y_k), since gcd(H,k) = 1. Hence H∤Y_k² ⇔ H∤X_c².
  * The primes l, m are distinct because h > 2α and h > 2β would give h > α+β.
  * The strict majority holds: v_l(x) ≤ α < h/2.
* **(8).** x₊ ≡ (−1)^{n₊}y₊ and x₋ ≡ (−1)^{n₋}y₋, so y₊ ≡ y₋ with opposite parity gives x₊ + x₋ ≡ 0 (k). Correct.
* **Motivation line.** p = (4uv−1)k − 4ut follows from 4ux = p + k and x = vk − t. This is correct. The MINWIND K4
  claim itself was not checked.

Replay (sympy, `uv run --offline --no-project --with sympy`, `ulimit -v 2000000`, under 90 s, one process):
* **Sweep.** I enumerated every mixed record (k < 3p, x | X_k, y | Y_k, x+y ≡ 0 (k)) for all primes p ≡ 1 (4) with
  p < 1200: **7614 records**. On every record, all identities of (2), the converse (3), the label identity, p∤q, the
  reconstruction (4), (p/q) = −1 and gcd(H,X_c) = gcd(H,Y_k) hold.
* **(6).** The split set {(x,H/x)} equals {(se, rL/e)} on all 7614 records.
* **Contrapositive of (5).** On the 2223 records with H | X_k², the split b = r gives the explicit opposite pair
  (X_k/(sL), pr) of pX_k mod k in all 2223 cases.
* **Odd squares.** For n = m², m ≤ 79 odd, k < 3n: **0** mixed records, confirming F1.
* **No empty prime.** Every prime p ≡ 1 (4), p < 1200, has a mixed record with k < 3p, so the framework is not
  vacuous there.
* **Example.** p = 944329 is prime and ≡ 169 (840). X_47 = 236094 = 2·3·19²·109 and Y_47 = 11095866.
  * All three table rows are exact (t | S_q, y | Z_q, x, k, c, H, the cofactors 4142/2166/6213 and
    26983787/2822016756/341698, and the remainders (72390,4029), (13847796,14185854), (38,476)).
  * For each row, (p/q) = −1, x∤Y_k and y∤X_k.
  * 8262·79 = 652698, 57·109 = 6213, 6213 + 38 = 133·47.
  * 4/p = 1/236094 + 1/4772638766 + 1/780326438241 exactly (Fraction).

## 2. Required fixes

1. **§2, "Then gcd(r,s)=1 by (3)": FALSE.**
   * *Counterexample:* p = 5, k = 3, c = 11 gives H = 8, X_3 = 2, X_11 = 4, r = 4, s = 2. Of the 7614 sampled records,
     2738 have gcd(r,s) > 1. Prime-wise, both r and s are divisible by l whenever max(α,β) < h ≤ α+β.
   * *Impact:* nothing downstream uses the claim. (6), L ∈ ℤ and the distinctness of l, m all follow from h ≤ α+β alone.
   * *Fix:* delete the sentence, or replace it with "L = H/(rs) is integral by (3); r, s need not be coprime". Justify
     the distinctness of l ≠ m by h ≤ α+β.
2. **§3 example: the "triangle" is redundant, and "Yet …" misleads.**
   * *Finding:* each of the three records already violates (7) on its own. For all three, y ∈ D(pX_47). Rows 2 and 3
     also have b, pb ∈ D(X_47).
   * *Row 3:* row 3 alone has x₃ + a₃ = 38 + 6213 ≡ 0 (47). Its own cost and cofactor are the opposite pair, and
     x₁x₂ = a₃ exactly. So the product of rows 1 and 2 merely reproduces a₃.
   * *Context:* X_47 has 7 opposite pairs. The example therefore illustrates only the arithmetic of (8), not a case
     where (8) sees something the per-record test (7) misses.
   * *Fix:* say this explicitly, or choose an example in which no single record violates (7). Such an example cannot
     exist at a failing prime, but it could exist relative to (7).
3. **§0 Result/Scope, §3 and the Assessment paragraph: overstated novelty of the "joint/multi-edge test".**
   * *Pivot coverage:* every ES certificate that (5), (7) or (8) can produce is an opposite-divisor pair of X_k, pX_k
     or Y_k at k or c. These are pivots 1 and 3 of ESCAPE §2 (3).
   * *(8):* it uses only x_i ≡ −y_i (k) and x_i | X_k. Both y_i | Y_k and the square label q are idle, and "even
     across different q's" just means "across different mixed records at k". With x ≡ −y, (8) is equivalent to "no
     two products of record costs that divide X_k are opposite mod k". This is a special case of the hypothesis that
     pivot 1 fails at k.
   * *The proposed triangle target:* y₁y₂ = y₃ with x₁x₂ | X_k is exactly x₁x₂ + x₃ ≡ 0, i.e. a pivot-1 success at k.
     Forcing it is no easier than forcing pivot 1.
   * *Fix:* replace "multi-edge sufficient test" and "new joint test" with "necessary conditions restating
     pivot-1/pivot-3 failure at k and c on the divisors carried by mixed records; no coverage beyond those pivots".
     The genuinely new content is the parametrisation of §1 and the sign (p/q) = −1. Its priority was not checked.
4. **Form.**
   * "Translated full divisor interval" (and the §2 heading "the entire interval"): it is a translated divisor
     *set* r·D(L), not an interval.
   * "This sign is not the prescribed divisor class in (4)" is opaque. Say "(p/q) = −1 is necessary, not sufficient,
     for (4)".
   * State q ≡ 3 (4) in (4).
   * Note in (5) that H∤Y_k² ⇔ H∤X_c². The four conditions are two.

## 3. Labels, scope, falsifiers

* **Labels.** "PROVED (elementary, §§1–3)" stands once Fix 1 is applied. "EVIDENCE" for the example is fine, and in
  fact it is exact arithmetic. "No ES / eventual ES claim" is correctly stated.
* **Falsifiers.**
  * F1 is correct and is a real non-square signature (replayed).
  * F2–F4 are disclaimers. I did not replay 8/241, 8/131, 4545 or 3361, because the note asserts nothing positive
    about them.
* **Transpositions and windows.**
  * The additive/inverse inventories (X_k vs Y_k) and the p² window are not confused. Z_q = (p²+q)/4 is the additive
    inventory of 4/p² at q, while the test (4) pairs it with S_q and a factor p, which is mixed. The note says so.
  * Double counts: each record corresponds to exactly one q. An edge's records at the two ends are paired by the
    involution. Loops exist without the failure hypothesis (e.g. p = 17, k = c = 7) and are excluded only under failure,
    as stated.

## 4. Not checked

* The novelty or priority of the §1 parametrisation, e.g. against the classical Type I/II families.
* The contents of MINWIND §§1–2 and SUMPROD_EXPAND §5, apart from the fact that 944329 is one of its four PC-failure
  primes (header line).
* The finiteness bound, which was checked by hand only.
* Records with k ≥ 3p in the sweep.

## S1. Supplement: author pin `2465835c1`, delta `d77e9eb25..2465835c1`

The delta touches only `notes/z124/WILD.md`: 23 lines added, 16 removed. I checked the delta only.

* **Fix 1 (false gcd claim): resolved.** The claim gcd(r,s) = 1 is gone. The note now gives my counterexample
  (p = 5, k = 3, c = 11, H = 8, r = 4, s = 2) and proves integrality of L and (6) prime by prime:
  ord(r) + ord(s) ≤ h, and the exponent of x ranges over [ord(s), ord(sL)] = [max(0,h−β), min(α,h)]. This matches
  my §1 derivation. The distinctness l ≠ m is now justified by h ≤ α+β. A grep of the new note finds no remaining
  coprimality claim for r, s.
* **Fix 2 (example): resolved.** The text now states that every row violates (7). I replayed the new congruences: the
  three y's are ≡ 327p, 361, 6213 (mod 47), and 327, 361 and 6213 all divide X_47. Row 3 alone gives
  38 + 6213 = 133·47 with the same denominators.
* **Fix 3 (scope): resolved.**
  * The §0 Result is reduced to the §1 correspondence plus the sign. The Scope says that §§2–3 restate pivot-1/pivot-3
    failure at k and c, with no coverage beyond those pivots and priority unchecked.
  * §2 ends with "all exits are opposite-divisor tests at pX or Y at k or c".
  * §3 is retitled. (8) is now stated as equivalent to pivot-1 failure on products, using neither y_i | Y_k nor q.
  * The Gap paragraph says the triangle target already *is* the pivot-1 hit.
  * The words "joint", "multi-edge" and "sufficient test" are gone.
* **Fix 4 (form): resolved.**
  * The word "interval" is replaced by "divisor set".
  * (4) now requires q ≡ 3 (4).
  * (5) is noted to be two conditions, using H∤Y_c² ⇔ H∤X_k², which holds by symmetry.
  * The sign sentence is reworded as "necessary, not sufficient". Its new example is checked: at p = 5, q = 43,
    (5/43) = −1, the residues −5t (t | 11) are 38 and 31, and Z_43 = 17 has divisors 1 and 17, so there is no contact.
* **§0 Review line.** It accurately describes my coverage and exclusions.

**Final verdict on `2465835c1`: ACCEPT.** Triage NULL; STATUS delta none; label PROVED (elementary, §§1–3) stands.
There is no CLAIMED proof. The exclusions of §4 above still apply: no priority check, no audit of MINWIND or
SUMPROD_EXPAND, and no k ≥ 3p in the replay.
