# REVIEW_SHELTER_OPUSF — hostile review of SHELTER §6 (+ §0 supplement)

Reviewer: Claude Opus (internal hostile, cross-lab to Astra author). Pin: `dd694e6d8:notes/z136/SHELTER.md`
(blob `5b7daf055`). The initial pin `0c5751906` does **not** contain §6 (its SHELTER ends at §5); the parent
corrected it to `dd694e6d8`, whose diff vs `0c5751906` touches only SHELTER (§0 supplement line + new §6).
Scope of review: §6 and the §0 "Supplement §6" line only; §§1–5 were read only for the definitions §6 negates
((1), the root condition on b, the §3 count). No scripts/data were added for §6.

**Verdict: ACCEPT-WITH-FIXES (minor, presentational).** The counterexample is correct, elementary and replayed.
No CLAIMED proof, no major flaw.

## 1. What is claimed
For every fixed n with 3|n (odd), m=4, there are ≫ H^{1/12} distinct first slots with a positive word w,
w≡−1 mod R, B(w)|Z³ (so rad B(w)|Z, B(w)≤H), x=4X/3 so b=3 — i.e. the §3 supported-word count (O(H^ε) under
the root hypothesis on b) fails without that hypothesis; uniformly for 3|n≤H^{1/3}, so also at H=n³.

## 2. Line-by-line checks (all by hand, then symbolically)
* a=13+507t², h=507t²+156t+25, E=507t²+78t+13. a=(E+6)−(78t+6), h=(E+6)+(78t+6), (78t+6)²+48=12(E−6) ⇒
  ah=E²+156, so ah−192=E²−36. ✓
* a+h=2(E+6); a²−ah+h²=(h−a)²+ah=(48E−480)+(E²+156)=(E−6)(E+54). ✓ Hence a³+h³=2(E²−36)(E+54)=128R(E+54)
  once 64R=ah−192, i.e. R=ah/64−3=4X−3. ✓ (polynomial identity in ℚ[t]).
* 2-adic: for t≡3 (64), t²≡9 (128); v₂(a)=5, v₂(h)=6 exactly (checked mod 256), so v₂(X)=3, 8|4X and the
  two-adic clause of (1) ("v₂(w) even if 4∥a") is vacuous; v₂(w)=−3. "Divisible by 16 (evaluate at 3)" is
  valid since a,h mod 16 depend only on t mod 16 (actually t≡3 (4) with t²≡9 (16), i.e. t≡3,11 (16), suffices
  for 16|a,h; mod 64 is a convenience pinning v₂).
* mod 3: a≡h≡1 ⇒ 3∤X; (4X−3,3X)=1 ⇒ R/Z=(4X−3)/(3X) reduced; x=4X/3, b=3=3¹ only, b₀=3≡3 (4): exactly outside
  §1's root hypothesis. ✓
* 16|gcd(a,h) ⇒ B(a/h)=ah/(a,h)² | ah/256=X; B(w)=B(a/h)³ | X³ | Z³. ✓
* w≡−1 mod R: gcd(ah,R)=gcd(256X,4X−3)=gcd(X,3)=1, so the common cube g³ is prime to R and R|u+v. ✓
* §1 local conditions with S={3}, Y=1: l∤b; primes of w divide X | 4X; primes of a−b=R get full congruence.
  So these points also violate (2) itself once the b-hypothesis is dropped (a slightly stronger statement than
  the §0 wording; fine). Exponent control |v_l(w)|≤3v_l(4X) at every l ⇒ "no valuation-unbounded loophole" ✓.
* Curve on V_3: J=x³w=(a²/192)³, L=x³/w=(h²/192)³, JL=x⁶ ✓; (ah−192) | a⁶+192³ in ℚ[t] since a⁶≡−(ah)³≡−192³
  mod (ah−192) — invertibility of h is not even needed. ✓ Positivity: min_ℝ E=10>6 ⇒ x>1 on all of ℝ; J>0 on ℝ
  (a has no real zero). deg J=12, deg(x−1)=4 ⇒ u/v=3, v=1, b=b₀=3: the curve escapes §2 precisely at the
  Jacobi step (b₀≡3 (4)), not at the real-sign step. Consistent with §2 and with BP (points on a curve are not
  what Cor. 1.4 counts). ✓
* Scaling n=3k (k odd): slot kX, remainder (4X−3)/(3kX) reduces to R'/Z' with R'|R, Z|Z'; w still works, x
  unchanged, b=3. 4kX≤H needs X≪t⁴≪c⁴H^{1/3}, k≤H^{1/3}: OK for small c, large H; n<4kX ✓; B(w)≪t¹²≤H ✓;
  X strictly increasing in t ⇒ distinct slots; #t≡3 (64) up to cH^{1/12} is ≫H^{1/12} for large H. At H=n³ this
  is ≫n^{1/4} vs the would-be n^{o(1)}. ✓  n≡1 (4) alone insufficient (n=9,21,45,…) ✓.

## 3. Independent replay (uv+sympy, ulimit −v 2 GB, timeout 45 s, one process, mktemp −d scratch)
Symbolic: all four identities, exact polynomial division (ah−192)|(a⁶+192³) with zero remainder, min_ℝ E=10.
Numeric, exact rationals: t∈{3,67,131} (≡3 mod 64) and t∈{11,19} (other classes) × n∈{3,9,21,45}: X integral,
3∤X, x has denominator 3, R|num(w)+den(w) for the reduced remainder, B(w)|Z³ and |X³, rad B(w)|Z — all pass.
Example t=3, n=9: X=90376=2³·11·13·79, R=361501, Z=813384, B(w)=11533984760584. v₂(X)=3 at all three t≡3 (64).
Not checked: THROAT §8 comparison; whether the curve is a positive-threshold curve in BP's exact sense (not
needed: the counterexample is a direct point count); §§1–5 (out of scope); priority.

## 4. Required / suggested fixes (by location)
1. §6 Construction, "Both a and h are divisible by 16 (evaluate at 3)": add one clause — v₂(a)=5, v₂(h)=6 for
   t≡3 (64), so 8|X and the two-adic condition of (1) is vacuous (the note's §1 stresses it is "never waived";
   say explicitly that it is satisfied).
2. §6, "This curve hits x>1,J>0": strengthen/clarify to "x>1, J>0 on all of ℝ (min E=10), deg J/deg(x−1)=3/1,
   b₀=b=3" — makes concrete that the only failing step of §2 is b₀≡3 (4). Optional: drop "h is invertible"
   (not needed).
3. §0 supplement: optionally note the points satisfy every §1 local condition with S=prime divisors of n, Y=1, so
   they also refute (2) without the b-hypothesis (already implied by "supported-word count").
4. WAVES clause: "cubic budget" is ambiguous (could read as a size bound ≤Z³). Proposed:
   "SHELTER §6: PROVED elementary — dropping the root condition on b in the supported-word bound fails at every
   3|n (incl. n=9≡1 mod 4), m=4: ≫H^{1/12} slots with B(w)|Z³ (also at H=n³); not a counterexample to (S)/BP."

## 5. Labels, scope, triage
PROVED (elementary) is correct: finite polynomial identities plus trivial counting; no BP, no GRH. Scope
disclaimers (not ES, not (S), not the conditional theorem, nothing at primes p≡1 (4), nothing at B(w)|Z²) are
accurate. Triage BARRIER-SCOPED / no STATUS delta agreed (METHOD-CX would also fit: counterexample to a
proposed extension). "cross-review owed" may be discharged by this review once fixes are applied.
