# Hostile review: z135 SPLIT (`notes/z135/SPLIT.md` at a4f02f9de)

Reviewer: Claude Opus (cross-lab; the author is Astra). This is an internal review, not an external referee report.
Diff reviewed: f5a0ead89..a4f02f9de. It touches only the note; there are no scripts or data.

## Verdict: ACCEPT-WITH-FIXES (minor; exposition only)

* **Triage:** BARRIER-SCOPED (same-label sharing). I agree with this, and with STATUS delta none.
* **No CLAIMED proof of ES.** Nothing in the note implies ES at any prime. The note scopes itself correctly: §2 is an
  almost-all statement with an exceptional set of size O(P^{1−ε/20}) per dyad, and §4 is CONDITIONAL on qualitative
  Dickson.
* **No substantive flaw found.** Every main deduction I checked holds.

## What I checked

### §1: setup, criterion, signs, exit and two-slot table
I checked all of §1 by hand.
* **Identities.** x=s+A and y=s+RA hold. So do Rx−y=(R²−1)/4 and px−y=(p²−1)/4, and (x,s)=(y,s)=(A,s).
* **Splitting criterion.** Necessity needs (R,N)=1. This holds on all three faces because R<p and p is prime: (R,x)|p,
  4y≡1 (R) and 4s≡1 (R). The note leaves this unstated.
* **p-letter on S.** The p-letter is compulsory on S because u+v≤s+1<R.
* **Signs (2).** λ(l)=(−R/l) holds because R≡3 (4). −R≡p, 1/p, 1 on the odd primes of x, y and s respectively. At 2,
  R≡7 (8) and p≡1 (8) give +1 on both sides.
* **Sign vetoes.** On Y, χ(ab)=χ(c)=−1. On X-II, χ(ab)=−1. On X-I, χ(c)=−1, via λ(ab)=−χ(R) and λ(x)=χ(R). On S,
  χ(R)=−1. On D, every prime is positive unless p+1 has a prime ≡3 (4), and that case pays S at r with a=b=1.
* **Paired exit (3).** k≡−1 (4gu) holds. Both labels are below p because 4gu²<p(4gu−2). The identity u+v=Rt holds, and
  the triple guv, pgut, pgvt checks exactly. (3) is equivalent to the X-II test with ac|(A,s) and to the S test.
* **Two-slot table.** H=Rs−x, pH=Ry−x and H=Ry−s are correct. The reductions H|s², H|x², H|s² use (H,R)=(H,p)=1. Row 3
  is impossible by size. In row 2, x is even, so R≡7 (8), and (R−1)/2≡3 (4) has a prime dividing p+1.
* **Fixed point.** The fixed point H=gu² is equivalent to k=R. The count of P^{1/2+o(1)} primes is correct, because
  R≪√p and H|s².

### §2: the unconditional theorem
I checked every subcase line by line, including the exponents.
* **Coverage.** The six (row, m) combinations for X-II, X-I and Y are covered by §§2.1–2.5. The three S cases are in §3.
  Exchange is legitimate only where the test is symmetric (X-II, Y), and the note uses it only there. X-I has separate
  treatments for ab (§2.5), ac (§2.2) and bc (§2.4).
* **Bounds g≤q and b/(b,d)≤q.** Both follow from lcm(·,d)|m.
* **§2.1.** a/g | t²−b² and t≪√(QA₁/B) hold. t=b is exactly the fold.
* **§2.2.** eR=4ma+1 is derived correctly on X-I (multiply by the unit b) and on Y. e≡R (d) and e≥√d hold. The
  Pell-type identity q²(e+R)²−(j²c²+16cq²)a²=4q² is verified. The j=0 split is correct: for c>√M, R=e≪M^{3/4}.
* **Spacing rule.** v+1/v ∈ (1/(2h²))ℤ, which gives v≥1+≍1/h, hence O(h log P) solutions. Square L is fine because
  (z−ℓw)(z+ℓw)=4h².
* **§2.3, large M.** t² must exceed b², since b²≪P^{.2} and a/g≫P^{.45}Q^{−1.5}. Then j≤q²/c and t|b(j−gb). The size
  contradiction P^{.225}Q^{−.75} vs P^{.2}Q² needs ε≤1/10; it is fine there. This forces a=b(R²−1), q≥4bc and R≪√P. No
  hidden exception.
* **§2.4.** e=R is forced when A₁<P^{ε/10}, because A₁²√(CQ)=o(C/Q).
* **§2.5.** The two pair bounds hold, using lcm(a²,d)≥a²b/(Q(a,b)) since (a²,d)|a(a,b). Splitting min(ΣX,ΣY) into
  constant and product terms plus a min of the linear terms is legitimate. The geometric-mean step gives Q√(PA₁). The
  large-M Pell identity is verified, and b is counted correctly afterwards.
* **Final exponent.** The worst terms are about P^{1−ε/10} (§2.4, BC=P/A₁) and P^{1−ε/4+ε/100}. Both fit under
  P^{1−ε/20}, with room for the P^{o(1)} factors.

### §3: the S face
I checked each step by hand. j = q·bt − a(p−1)/(4d) in the ac case, and the ab analogue, give a | qu²+j and a | qcb+j.
The bounds j≪Q²v/d and t≫d/Q hold. In the bc case with M>P^{.9}, a≪Q and j≪Q, which forces b≥2d and contradicts
4daj−b≥d/q. All three counts are ≲Q⁴P/M or Q(P/M+M).

### §4: the conditional theorem
* **Exclusion.** I checked it entirely. If l|D then R=hl−1. Then 4x=(L+h)l, 4s=hl, 4y=l(hp−L) and LR≡−L−h (p), so
  every prime and R are positive and no payment exists. l'|D is impossible. So D|420.
* **Payments with q≤H.** m≤420H<J, so all of m's primes are positive. Y, X-II(ab) and X-I(ac,bc) are vetoed by signs.
  In every other case χ(R)=−1, but R divides a listed form: pa+b, p+4ma, 4map+1 or p+4mb. All coefficients are
  ≤4J².
* **Construction.** I checked the local conditions. ν₂(p−1)=3 gives p≡9 (16), which is a 2-adic unit square, and
  ν₂(p+1)=1. Choosing squares ≢±1 mod w for 11≤w≤B makes the strips of p−1 and p+1 exactly L and 2.
* **Dickson inputs.** Proportional forms strip identically. Slopes are nonzero mod w>B. The plant at f keeps every form
  a unit, and the residues are constant mod p, so the remaining primes are positive.
* **Consistency check (mine).** The planted (★) solution 1/(TVC)+1/(pVC)+1/(pTC) is itself an X-II payment at
  R=T+V<p, with pieces (T,V,C). It satisfies (5) because every pairwise product is ≥T>B>420H. So (5) is consistent
  with p being soluble.

## Replayed (mktemp -d scratch, uv+sympy, ulimit -v 2 GB, each run <45 s)
* **p=76441, R=279.** s=70, H=350, H|s² (4900/350=14). The denominators 19180, 5350870 and 293227676 sum exactly to
  4/p. Factorisations: p+1=2·37·1033, p+4=5·15289, 4p+1=5·61153; p is prime.
* **p=1009, g=1, u=3, R=11, k=95.** Rk=p+36 and u+v=Rt, and the X-II triple sums exactly to 4/p.
* **(x,y) formula.** It matches gcd(x,y) for all primes p≡1 (8) in [17,1200) and all R<p with R≡3 (4): 0 mismatches.
* **Splitting criterion** (uv|N, R|u+v) against brute-force two-term splitting of R/N. Faces X, Y and S, primes
  {17,…,257} (11 primes), all R: 0 mismatches.
* **Sign vetoes.** All payments on all faces for the same primes: 0 violations, 154 Y-payments tested.
* **Two-slot table** against direct computation of the third denominator. All primes p≡1 (8) below 3000 and all R:
  0 mismatches, 104 hits.
* **Fold example at p=17** (r=l=3, R=7). x=abc, R|a+b and ab|(x,y) all hold.

## Not checked
* **Dickson inputs.** I did not re-derive in full that the stripped system is admissible (I checked the outline), or
  that some H can be realised: that needs Dickson.
* **The §4 remark about Y at R≥p.** I only spot-checked the sign argument.
* **Cited notes.** I did not open WILD §8, VEER, PIVOTS, LAST, CONTRARY or BYPASS.
* **Priority.** Not checked.
* **Numerical tests of the §2 counts.** I did not test them; they are asymptotic, so I checked them by hand only.

## Required fixes (all minor)
1. **§2.5, branch A₁<M^{1/4}.** The bound F≪P/√M is used without proof, and the trivial F≪P is not enough. Add
   R ≤ eR/√a₀ ≪ √Q·P·A₁^{3/2}/M ≤ √Q·P·M^{−5/8}.
2. **§3, m=ac and m=ab.** State the identity behind a|quv−j: 4mbt−(p−1)a=4dj, hence j=q·bt−a(p−1)/(4d). Also state
   a|t+b (from a|m), then derive a|qu²+j (and a|qcb+j). The phrase "since qd=m" is not the reason.
3. **§1, splitting criterion.** Say that necessity uses (R,N)=1, which holds because R<p is coprime to px, y and ps.
4. **§0, first Result.** "Soluble hard primes" is undefined. Say instead "primes p≡1 (840) with (★) and least
   nonresidue >H". Optionally note that the planted (★) triple is itself an X-II payment at R=T+V that obeys (5).
5. **§0, Review line.** Point it to this file.
