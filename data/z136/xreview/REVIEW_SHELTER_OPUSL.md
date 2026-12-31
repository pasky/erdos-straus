# Review L (Opus, hostile): SHELTER §9 at d48afbb31

Verdict: **ACCEPT-WITH-FIXES** (minor, exposition only). No CLAIMED proof of ES, no major flaw found.
Scope: hand audit of §9 only (theorem, reduction, cap-free degree lemma, last curve), plus the proposed STATUS wording.
§§1–8, BP Thm 1.3 / Lemma 2.3, rigidity (§8) and the §2/THROAT §7 Gauss-disk local law were taken as reviewed. I did not
re-audit them or BP's proof.

## Reduction (OK)
* Y=1 via the §1 enlargement. With the root condition dropped, b is supported on S. Lemma 2.3 plus the rational-root
  argument of §8 applied to `b·x(t)=a` give `B | c·b` for the parameter denominator. b≤H is S-smooth, so there are
  H^{o(1)} choices (same Rankin estimate as §1/§2, uniform for ∏S≤H^A). §8's homogeneous gcd argument then gives
  `B(w)≫max(|A|,B)^{U+V}`, so U+V≥12 suffices.
* §3 transfer re-checked: 4|a, a≤H, l∤b off n. Also `v_l(w)≠0 ⇒ l|Z ⇒ l|X ⇒ l|a`, and `v_l(R)=v_l(a−b)` at l∤n
  (l|X and l|a−b would force l|b). Finally 4∥a forces Z odd, so v₂(w)=0. Uniform in odd n≤H with A=1.
* Sharpness: §6 words satisfy B(w)|Z³, so rad B(w)|Z and B(w)≤H. That gives the unconditional ≫_n H^{1/12} at fixed
  3|n. OK.

## Degree lemma: complete case enumeration (hand-checked)
Even K≥2, U≥K (since x−1|P+Q, which is positive of degree U), U≥V, U+V≤10. deg D≥2 because P is nonconstant, positive and
has all its roots among those of x. deg D≤max(U−K,V) because D|F+Q and F+Q≠0 (otherwise P=−xQ<0).
* K=2: x is irreducible. Constant reduction. OK.
* K=4: |k|≤(U+V)/2≤5 holds without the cap: P,Q are monomials in f,g with total absolute exponent (U+V)/2. Quartic
  argument verbatim. I re-derived b₁=b₂, c=1±h, b²=α/2, h²=5α²/16, α=8/11 and v₂(u²+44)≤4.
* U=K: V=0 is impossible (deg D≤0). (6,2) and (6,4): at deg D=2, P=f³ now follows from **degree** (D is an irreducible
  quadratic), not from the cap; the §7 arguments then go through. (6,4) at deg D=4: P/D has its roots in D, Q∝(c+P/D)²,
  contradiction mod P/D. OK. The new case (8,2): 1+Q∝f, and 1+f⁴=0 at the roots of Q. OK.
* U>K: the cases are (6,8,0), (6,8,2), (6,10,0) and (8,10,0).
  * deg D=4 occurs only at (6,10,0). D irreducible: 4∤10. D=f₁f₂ with exponents (3,2) as in §7 and (4,1) new: f|h+c
    and h|P/D+c give k(c/λ)³=−c<0. D=f²: P∝f⁵ again by degree, and the linear coefficient is −b≠0. OK.
  * deg D=2, V=0, U−K=2 ((6,8,0), (8,10,0)): F+1=λD. At a root of F, P=−1 but D=1/λ>0. OK.
  * deg D=2, (6,10,0): F+1=D·g′ and F|D⁵+α⁵ (k=5 is forced, matching the quartic conclusion). F=−1 at the roots of D
    supplies the ι-normalisation. **Replayed** (sympy, z=√11·T−b/2): `F=14641T⁴/64+605T²/16+5/4` divides `f⁵+α⁵` exactly,
    and x is a genuine degree-6 rational polynomial. Over 20000 random rationals, max v₂(x)=−3 and the local law was
    never violated. So the curve exists over ℚ and is excluded purely 2-adically, as claimed.
  * (6,8,2), the last curve: I re-derived the factor classification, h=1, a=|b|=1, `x=2g(g+1)(z²+z+1)`, `w=2g⁴/(z²+z+1)`.
    The identity `(x−1)(z²−z+1)=2g⁴+z²+z+1` checks by hand and by replay. v₂(x)=2 for 2-integral z, v₂(w)∈{1,5}, and
    rationality of z holds. OK.

## Falsifier worth recording (supports the note)
The (6,8,2) curve really occurs on V_d for d≥4: J=x^d w and L=x^d/w are polynomial there. At integer z it gives b=1
points that satisfy every local condition with S=∅, for example z=1: x=36, w=32/3, 35|w+1. Counting z≤H^{1/10} gives
≫H^{1/10} pairs. So the **dyadic clause of (1) is load-bearing**, already in §1's original H^ε theorem (where it is
present). §3 is unaffected because there 4∥a forces Z odd.

## Required fixes (all minor, §9)
1. Degree lemma, first paragraph: add one line each for deg D≥2 (P nonconstant and positive), U≥K, and F+Q≠0.
2. "U=K" paragraph: state that V=0 is excluded by deg D≤V, and that P=f³ at (6,·) with deg D=2 now comes from the degree
   of the irreducible quadratic D.
3. Last curve: justify `FQ|f³+c`. Q|x because Q is an irreducible quadratic, and (F,f)=1 because f|F would give Q∝f,
   against (P,Q)=1.
4. (6,10,0), deg D=2: spell out the transfer to the quartic argument (F+1=Dg′, F|D⁵+α⁵, F=−1 at the roots of D). Quote
   the exact local-law instance: §2's disk statement with (A₁,G,J)→(x−1,F,P), giving that x−1 2-integral implies F
   2-integral.
5. Add the falsifier remark above: the dyadic clause is essential, and the (6,8,2) and (6,10,0) curves exist over ℚ.

## STATUS / WAVES wording
The proposed wording is acceptable after tightening it to:
"CONDITIONAL on BP Thm 1.3 (same unrefereed empty-boundary Vojta input): for every odd n≤H, uniformly and ineffectively,
the supported-word count (4|m, n<mX≤H, w≡−1 mod R, B(w)≤H, rad B(w)|Z) is ≪_ε H^{1/12+ε}; the exponent is sharp for
each fixed 3|n by the unconditional lower bound ≫_n H^{1/12} (§6); the H^ε bound persists under the §3/§8 hypotheses on n
(§§6–9)."
Reasons: "same" must pin the cost condition rad B(w)|Z, and the lower half is unconditional. It must also stay clear that
the hard-prime H^ε row is not weakened. No ES consequence. Triage: RECORD extension of the existing conditional THROAT
row, with no new row.

## Coverage
Hand-checked: every §9 sentence, the full degree-case enumeration, the last-curve algebra, the 2-adic valuations and the
§3 transfer. Replay: one sympy script (<45 s, ulimit 2 GB, mktemp scratch) for the (6,8,2) identity and examples, and for
the (6,10,0) curve's existence and 2-adic non-integrality (sampled, not proved). Not checked: BP, rigidity, the §2 local
law in general, and §§1–8.
