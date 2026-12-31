# Hostile review M — SHELTER §9 (uncapped cubic-exponent bound), at `d48afbb31`

Reviewer: Claude Opus (Pi side agent z136-rshelterm), independent of the Astra author. Scope: **§9 only**, assuming
§§1–8 as previously reviewed (A–K). Read: `git show d48afbb31:notes/z136/SHELTER.md` §0, §§1–3, §§6–9; SWITCH §2
(`notes/z87/SWITCH.md`); STATUS row §1 (line 83) and WAVES z136 lines 22–24 at `d48afbb31`. The commit `d48afbb31` itself
touches only `notes/z136/SHELTER.md` (+28 lines: §9 and the §0 supplement); no scripts or data in it.

**Verdict: ACCEPT-WITH-FIXES** (fixes are wording or expository; I found no mathematical gap in §9 conditional on BP
Thm 1.3 and §§1–8). Triage: RECORD extension of the existing conditional row; no separate row. No CLAIMED ES proof.

## 1. Reduction and BP transfer (checked line by line)
* Y→1 and S-enlargement: as in §1 (S gets product ≤ H^{A+1}). §2's enlargement by primes with `|v_l(w)|>d v_l(a)` has
  product ≤ H^{1/d}: each such l divides a, and `l^d < l^{|v_l(w)|} ≤ B(w) ≤ H`. OK.
* Strata: the surface (threshold 0, THROAT §7), the points and the threshold-zero curves cost H^ε through the uniform
  covering of Thm 1.3 (as in §8: covering independent of P and of the heights of the equations, so the H^{o(1)} dilations and
  variable n are uniform). The positive-threshold curves are polynomial (BP Lemma 2.3), of bounded degree, so by §8's rigidity
  they lie on **one finite list on V_d**, independent of n and of the dilation; d=d(ε). The H^{1/d} enlargement factor is
  harmless even if it multiplies the curve count. OK.
* What is new: in §2 these curves were excluded by the Jacobi sign, which needs the root condition; §9 counts them instead.
  Points in the curve's smooth open stratum lift to rational parameters t (normalization, as §7). OK.

## 2. Denominator count (checked)
With `c·x(T)∈ℤ[T]` fixed per curve and `t=A/B` reduced, `c a B^K = b Σ c_i A^i B^{K−i}`, so mod B `B | b·c_K`. Here b is
supported on S (for l∉S the condition `l∤b` survives; only the root condition is dropped) and `b≤a≤H`. Rankin with
`|S| ≪ A log H/log log H` gives H^{o(1)} values of b and hence of B. In §3, b | n. OK.

## 3. Height uniformity (checked)
§8's homogeneous argument: `w = P_h(A,B)/(Q_h(A,B) B^{U−V})`; the resultant bounds `gcd(P_h,Q_h)`, and `gcd(P_h,B) | lc(P)`
because `(A,B)=1`. No real projective zeros give `|P_h Q_h| ≫ max(|A|,B)^{U+V}`. Hence `B(w) ≫ max(|A|,B)^{U+V}` with a
curve-dependent constant; the curves form a finite list, so it is uniform in odd n. With `U+V≥12`: `≪ H^{1/12}` pairs
for each B, times H^{o(1)} values of B, times the divisor count of `nx`. OK.

## 4. Degree lemma without the cap: a full case audit
Base facts, all rechecked: `P|x^d`, `Q|x^d`, coprime, so `PQ|x^d`. `Q(J+1) ≡ P+Q mod (x−1)` gives `x−1 | P+Q`. There is no
cancellation of leading terms, so `U≥K`. `xF−P = F+Q`, and `F+Q>0` on ℝ, so `deg D ≤ max(U−K,V)`. Lower bound `deg D≥2`:
U≥K≥2, so P is nonconstant; its roots are roots of x, none of which is real. **The note does not state this reason (fix F1).**
With U,V,K even, `U≥V`, `U+V≤10`, the possible (K,U,V) are:
* **K=2**, and irreducible x of any degree: P+Q is a nonzero constant mod x−1. OK.
* **K=4**: §7's quartic argument verbatim. With `f=g` use the representation `f^i`, `1≤|i|≤5`. A root z=0 of `x−1` would be
  where f=1, which is not a root of `f^k+α^k`. OK.
* **U=K, V=0**: `deg D≤0`, so this is excluded. (6,2) and (6,4) with deg D=2: `P=const·D³` is forced by U=6 without the cap,
  so §7 applies verbatim. (6,4), deg D=4: P/D is a real-rootless quadratic over ℚ with roots among those of D, hence
  irreducible and dividing D. **This irreducibility step is implicit (F2).** Then `Q=κ(c+P/D)²`, and mod P/D,
  `1+κc²≡0`, which is impossible. New (8,2): `1+Q=λf`; at a root of Q, `f=1/λ>0` while `1+f⁴=0`. OK.
* **U>K, deg D=4**: only (6,10,0). The new exponent split (4,1) gives `P/D∝f₁³`, so `h+c=νf₁`. At a zero of h,
  `f₁=c/ν>0`, so `P/D+c>0`. This contradicts `h | P/D+c = h(cD−1)`. OK, but the one-line justification should be written out
  **(F2)**. D irreducible gives 4|U, impossible. `D=f²`: §7's argument does not depend on the cap. OK.
* **U>K, deg D=2, V=0**: U−K=2, i.e. (6,8,0) and (8,10,0). At a zero of F, `P=−1`, but `P=μD^{U/2}>0` there. OK.
  For U−K=4 (6,10,0) the translation is: x→F+1, x−1→F, f→normalized D, g→(F+1)/D (positive, over ℚ), k=5. `F(ι)=−1`
  at the roots of D (because `P=(x−1)F−1` and x=0 there). F has simple roots, being a divisor of `D⁵+α⁵`. So
  `F+1=(u²+44)/64` with rational u, and `v₂(u²+44)≤4` means it is never 2-integral. **SWITCH §2's lemma has exactly these
  hypotheses** (A=x−1, B=F nonconstant, every zero of U=P has A=B=−1), so `|x−1|₂≤1 ⇒ |F|₂≤1`, a contradiction because b is
  odd. OK. **The dictionary is left to the reader (F3).**
* **Last curve (6,8,2)**: `Q|x` because Q is an irreducible quadratic sharing a root with x. `gcd(F,f)=1` because otherwise
  f|Q; **this is unstated (F2)**. Together they give `FQ | f³+c`. The factor analysis of `g³+1` and `h=1`, `a=1`, `|b|=1`
  are right, and so are x and w. z is rational. 2-adics: for 2-integral z, `v₂(x)=2` and `v₂(w)∈{1,5}` is odd, which
  contradicts (1)'s dyadic clause. For `v₂(z)<0`, x is not 2-integral. OK.

## 5. Replay (sympy, one process, <1 s, `mktemp -d`, `ulimit -v 2e6`)
* The (6,8,2) curve is **genuine**: `xF=P+Q+F`, `x−1|P+Q`, and `P|x⁴`. So on V_d it is a real polynomial curve for every
  d≥4, and it is excluded **only** 2-adically.
* For every rational t=a/b with |a|≤40 and b≤16 that is 2-integral, `v₂(x)=2` and `v₂(w)` is odd: zero exceptions.
* `max v₂(u²+44)=4` on a small grid, consistent with the hand proof.
* Hand check: z=1 gives x=36, w=32/3, x−1=35 | 35, `w≡−1 mod 35`. With n=1, m=2, X=18 we get R/Z=35/18, rad B(w)=6 | 18,
  B(w)=96. Similarly z=2 gives x=420, w=1250/7, X=210. **So 4|m (via the dyadic clause) is essential to §9 as well:** with
  `m≡2 (4)` this curve gives `≫H^{1/10}` uncapped hits at n=1, and presumably at any fixed odd n with mX=nx
  (I did not check general n). This is not a flaw of the stated theorem, but the note should say it **(F4)**, in the way §7
  does for odd m.

## 6. Labels, scope, STATUS/WAVES wording
* The §0 supplement for §9 (CONDITIONAL on BP Thm 1.3; RECORD candidate; review owed) is accurate. It should also cite
  SWITCH §2 and §8's rigidity as inputs of §9 **(F5)**. The top Label lists SWITCH §2 already.
* Proposed STATUS wording: “CONDITIONAL on BP Thm 1.3 under the same Vojta input, uniformly for all odd n, the same
  supported-word count (4|m, B(w)≤H) is ≪_ε H^{1/12+ε}, sharp in exponent for fixed 3|n (§§6–9).” It is **correct**.
  Required tweaks **(F6)**:
  * make the count explicit, `(4|m, n<mX≤H, B(w)≤H, rad B(w)|Z, no valuation cap)`, so that it is not read as §7's
    `B(w)|Z³`;
  * add “ineffective”;
  * write “(§6, m=4)” for sharpness;
  * keep “at hard primes / n with primes 1 mod 4 (or 3 mod 4 > C(ε)) the H^ε bound stands”, so that 1/12 does not read as a
    weakening;
  * optionally add “4|m essential (odd m: H^{1/10}, §7)”.

  In WAVES, line 23 (§§7–8, `B(w)|Z³`) should be amended to state that §9 removes the cap, rather than adding a new line.
  Mind the STATUS 6-line cap on that row.
* Falsifiers screened: §6 (n=3,9) gives the lower bound and is consistent. The (6,8,2) and §7 odd-m families show that 4|m
  cannot be dropped. No conflict with the hard-prime H^ε results, since there b's root condition holds.

## 7. Required fixes
* **F1** (§9, degree lemma): justify `deg D≥2`.
* **F2** (§9): add the one-line justifications noted in §4 of this review.
* **F3** (§9, U−K=4): spell out the quartic dictionary and the SWITCH §2 hypotheses.
* **F4** (§9, end): add the remark that the (6,8,2) curve is genuine for d≥4 and gives `m≡2 (4)` hits.
* **F5** (§0).
* **F6** (STATUS/WAVES wording).

## 8. Not checked
* BP's proofs, including Thm 1.3's uniformity claims, Lemma 2.3, and the Vojta deduction.
* THROAT §7's threshold-zero computation.
* §8's rigidity proof, and §§1–8 generally (assumed).
* Whether the (6,8,2) curve has positive threshold in BP's sense (irrelevant to the upper bound).
* The m≡2 (4) family at general odd n.
