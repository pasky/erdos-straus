# WILD — an obstruction to descending by the static ratios

## §0

Result: For every sufficiently large prime ℓ, an arbitrarily long initial search of all signed static levels can have both oriented prices above ℓ^(1/3−ε), even at soluble hard primes with least nonresidue ℓ.
Label: PROVED (elementary, quadratic reciprocity, divisor bound and Dirichlet).
Result (§4): Separately, arbitrarily many signed static levels of order p can have exact minimum 55 at one p, yet every actual Type I or II payment at label r must satisfy gcd(m,r) ≪ (p+r)^(2/3) with their common multiple m. This uses a common-factor rigidity test and a quadratic character different from χ.
Label: PROVED (elementary and quadratic reciprocity; infinite supply relative to Mertens in fixed progressions, Bombieri–Vinogradov, the lower semilinear and upper-bound sieves).
Scope: A prefix of the levels in §§1–3; selected levels and their overlap neighborhood in §4 (multiplicity fixed before p). Not the global price minimum. No disproof or proof of ordinary ES.
Result (§5): Retaining even one prime factor from the cofactor of a minimizing trial at the first signed level fails at 3049. Label: EVIDENCE (finite integer check, one engine).
Review: none
Triage: BARRIER-SCOPED
STATUS delta: none

|Screen|Check|
|---|---|
|F1 odd squares|No negative unit Jacobi symbol; the starting set is empty.|
|F2 numerator eight|The denominator here is p(m+1)/4. There is no requirement that 8 divide m+1, or any inference for 8/131 or 8/241.|
|F3 composite zeros|The launch and interpretation are for prime p, not strict Type II at 4545.|
|F4 restricted primes|At price one the whole Type II family is available, not only ★ or one López line. No restricted hit is predicted at 409, 2521 or 3361.|

## 1. Extremum

For p prime in the six Mordell classes and χ the quadratic character modulo p, take **every** m≡3 mod 4 with χ(m)=−1. Set C=(m+1)/4. Use every positive a,c with ac|C. Price these two tests by the least positive h satisfying them, separately:

    pc + ha ≡ 0 mod m,         hpc + a ≡ 0 mod m.                 (1)

Thus the two prices are reciprocal modulo m. This has the full divisor budget: a/c ranges over Z/C with Z|C², by prime valuations. At h=1 we get exactly the usual Type II test on pC ([z113 TRYHARD §2 NF1](../z113/TRYHARD.md)). Indeed write C=acd, b=(pc+a)/m. Then 4abcd=pc+a+b and the denominators are abd, pacd, pbcd. Conversely these equations supply (1); the negative sign follows since (t/m)=1 for each t|C by reciprocity and the supplement, and (p/m)=(−a/c | m)=−1. The minimum exists without a solution: take m=ℓ or 3ℓ, whichever is 3 mod 4, with ℓ the least nonresidue (χ(3)=1). It is <3ℓ.

The hope was to force a drop by comparing both directions and all subproducts near the first negative level. This does not work on **any** interval bounded solely in terms of ℓ. The obstruction uses the one-prime profile of [Z66_UCOVER §§2,4](../../Z66_UCOVER.md), but **growing multipliers in the target**. At a fixed p the two prices in (1) use ordinary residues; there is no estimate on average over p used to assert a drop.

**Theorem.** Fix 0<ε<1/3. For each sufficiently large prime ℓ and each T≥3ℓ, infinitely many primes p>T with p≡1 mod 840 and least nonresidue ℓ have *both* prices >H=⌊ℓ^(1/3−ε)⌋ at every trial with m≤T. One may require ★ elsewhere.

## 2. Counting the whole short interval of multipliers

Let N=ℓ^k, k≥1. Count positive integer tuples

    4acd=Nf+1,          a+h c=e f,          h≤H.                  (2)

Write J=4ade−Nh, J′=4cde−N. Direct multiplication gives

    J c=Na+e,      J′ a=Nh c+e,       JJ′=N²h+4de²,
    fJ=4a²d+h,     fJ′=4hc²d+1.

In particular both J and J′ are positive. All coordinates are polynomially bounded in N: for a≤hc we have ade≤Nh from 4acd=N(a+hc)/e+1 and 4acd−1≥3acd, then c≤Na+e. For a>hc we get cde≤N, then a≤Nhc+e.

I claim the count is

    ≪ N^(3/5+o(1)) H^(6/5),                                      (3)

uniformly as ℓ grows. This adapts the small-coordinate product in [Elsholtz–Tao §3](../../sources/lit2026/audit-elsholtz-tao-1107.1010.txt) for h=1. Merely summing their argument separately at each h loses here. Put B=N^(3/5) H^(6/5).

* For a≤hc, if a²d<h, fix a,d,h (at most O(H² log(2H)) choices), take f|4a²d+h and reconstruct c,e. Otherwise

      f · (HJ) · (Hde)² · (ae) ≪ H³(ade)³ ≤ H⁶ N³ = B⁵.

  A small HJ or Hde, meaning ≪B, costs ≪B N^o(1) tuples: fix h and either J (factor 4ade=Nh+J) or d,e (factor JJ′); then use the displayed equations. For f≪B, first factor Nf+1 and then count h in one residue modulo f since (c,f)=1, costing ≪(B+H) N^o(1) overall. For ae≪B take J|Na+e, fixing c. Then Nh≡−J mod 4ae, so at most 1+H(4ae,N)/(4ae) choices of h, each fixing d. This too costs ≪(B+H) N^o(1): sum the gcd term using ∑_{n≤B} (n,N)/n ≤ τ(N)(1+log B), allowing a constant multiple of B and the divisor bound for the splits. The exceptional H² cost is within B.
* For a>hc,

      f · J′ · (de)² · (ce) ≪ H (cde)³ ≤ H N³.

  Fix h. At least one of f,J′,de,ce is ≪(HN³)^(1/5). Use the same reconstructions: factor Nf+1, N+J′, N²h+4de² or Nhc+e respectively. Summing over h proves (3).

## 3. Imposing the profile

Prescribe p=1 away from ℓ at all prime powers ≤max(T,840), and take its ℓ-component g a nonsquare unit. By reciprocity a negative m≤T has m=ℓ^k f with k odd positive and ℓ∤f. Either test at price h gives (2) (exchange a,c on the first test), and fixes g or its inverse modulo N since h<ℓ and ac is a unit. Thus among nonsquare units the fraction excluded through T is

    ≪ H^(6/5) ∑_{k≥1} (ℓ^k)^(−2/5+o(1)) = o(1).

This is uniform in T by the ordinary divisor bound in §2. Choose a remaining component to the required precision. At a fresh prime r>max(T,840), r≡3 mod 4, prescribe p≡−1 mod r. Dirichlet and CRT give infinitely many p as claimed; ★ uses u=1, B=(p+1)/r and C=(r+1)/4 in the notation of FRONTIER §2.1. Thus the price *does* drop to one later. This does not rule out a comparison using genuinely large labels, e.g. factors of pc+ha outside the prescribed prefix, or new digit information.

## 4. A large label with an unpaid local minimum

A different attempt: keep just a **large common divisor** of a cheap label, not its size or any of its three slots. Allow a new label r on **either** type in NF1:

    r | p y + x,      4dxy = r+L,      (x,y)=1,
    L=1 (II) or p (I),       x,y,d positive.                         (4)

**Theorem.** For ≫ X/(log X)^(3/2) primes X<p≤2X with p≡1 mod 840 and ★, the label m=(p+55)/8 is signed, in the range of §1, and its minimum over both directions and *all* splits is exactly 55. Every (4) has

    gcd(r,m) ≪ (r+L)^(2/3).                                          (5)

Thus, for instance, all r≤p^(3/2−δ) miss if required to retain m up to a lost factor <p^(δ/2), for fixed 0<δ<1/2 and sufficiently large p. For any fixed J one can also arrange that at least 2^J distinct divisors of m, each ≍_J p, are signed and have exact minimum 55 (the lower-bound constant for the population may depend on J). The bound is silent on r much larger than p^(3/2). No minimality among *different* m is asserted. Compare [z122 MINIMUM §4](../z122/MINIMUM.md) on large affine companions of a different variational problem.

### 4.1 The test

Prescribe p≡1 mod lcm(32,840), p≡8 mod 11 and p≡−1 mod 19, with the extra requirement that **every prime divisor of m** be positive for the quadratic character λ=(−5/·) mod 20. The progression gives ★ by 19 as in §3. Also m≡3 mod 4, m≡2 mod 5 and m≡1 mod 11. Hence λ(m)=+1 and χ(m)=(−55/m)=−1 by reciprocity. In particular (m+1,55)=1.

Here is the common-factor calculation. Suppose D|m and

    D | A x − B y,     D | 4dxy − L₀

where A,B>0 and L₀≠0 are bounded constants. If Ax≠By, either x or y is ≫D. In the first case D divides 4dB y²−A L₀; in the second it divides 4dA x²−B L₀. If the respective integer is nonzero, then D≪d min(x,y)² when choosing the larger coordinate (it too is ≫D), so D³≪(4dxy)². This works also at composite D.

Apply this at D=m to (1) with x=a,y=c, 4dxy=m+1, L₀=1. For h≤55 the pairs (A,B) are (h,55) and (1,55h). In the first case 220d y²−h and 4dh x²−55 are nonzero by size and parity. In the second, 220dh y²−1 and 4d x²−55h are nonzero by parity and (m+1,55)=1. Thus only Ax=By is possible at large m. The second direction requires 55|x, impossible; the first requires 55|h and works at h=55 with x=y=1.

For (4) use D=gcd(m,r), (A,B)=(1,55) and L₀=1 or −55 since p≡−55 at D. The two integers are again nonzero, by parity for 1 and positivity for −55. It remains to rule out exact alignment x=55y. Then y=1, r|p+55, and r≡−L mod 220. In particular r is odd, so r|m. But λ(−L)=−1 for **both** L, contradicting the stipulated support. This proves (5). The character on the whole product m would not suffice: the exact alignment test uses its individual prime factors.

### 4.2 Realization

Here are details of the parity-tail argument adapted from [z126 WILD §7](../z126/WILD.md). Let M be the fixed progression modulus above. No prime dividing M with λ=−1 divides m (3,7 have positive sign; m is a unit at 2,5,11,19). Sieve the progression primes in (X,2X] by removing l|m for primes l∤M of sign −1 through z=X^(1/2−η), for a small fixed η>0. This leaves ≫_M √η X/(log X)^(3/2) primes with constant independent of small η, once X is sufficiently large in terms of η. Indeed the dimension is 1/2 by Mertens in fixed progressions with densities 1/(l−1); each squarefree sieve divisor specifies a reduced class after CRT as all primes of 55 divide M. Bombieri–Vinogradov supplies level X^(1/2−η/2); the classical lower semilinear sieve coefficient there is ≫√η by its asinh formula at s=(1/2−η/2)/(1/2−η) as in the cited proof.

Any remaining unwanted prime factors are exactly two counting multiplicity, since λ(m)=1 and z³>m. Write m=wut with u,t such primes above z, w≤X^(2η) supported on λ-positive primes. For fixed w,u the standard upper-bound sieve on t and 8wut−55, dropping the progression restriction, costs

    ≪ X/(wu log²X) ∏_{l|110wu, l prime} (1+C/l)

for absolute C: the interval length scale X/(wu) exceeds z, there are two roots off 110wu, and one can sieve to X^.01 with integer remainders O(2^ω(d)) through level X^.1. The reciprocal cost for u in (z,X/z] is O(η) by Mertens. For w it is O(√(η log X)) even with the displayed weight, by the Euler product on the positive primes. This costs O(η^(3/2) X/(log X)^(3/2)) overall. Choose η sufficiently small and fixed. For the multiplicity version let W be the product of the first J primes 1 mod 220 above 19. Add p≡−55 mod W to the progression before sieving; all these primes are λ-positive, so the proof is unchanged. For each t|W the same proof at m/t of the sign and exact minimum applies: it used only the class mod 220, p≡−55 there (modulo m/t) and that the label is large. Bound (5) with m controls every one of them. This constructs *adverse* primes; it is not an averaged claim used to select a solution at one p.

## 5. Leaving the label for its actual cofactor

Start instead at the least signed level m, take all minimizing h,a,c there and form the actual cofactor b=(pc+ha)/m or (hpc+a)/m. Can a *prime factor* of one such b, not necessarily a factor of m, always be retained in some r satisfying (4) if h>1?

**No (single-engine finite check).** At the hard prime p=3049 the first level is 11 (3,7 are residues, p≡2 mod 11). The only minimizing trial is the first direction at (h,a,c)=(3,3,1), b=278=2·139. Every r is odd, and none contains 139. Indeed for any (4) put v=(py+x)/r. Then

    4dxv=p+(x+Lv)/y,       x(4d−1)≤2p,        r|4dx²+pL.

This proves the finite ranges below. The failed cofactor test is not a failure of retaining m: (4) itself holds for L=p,r=11,x=5,y=3,d=51 (since p≡2 mod 11).

Replay from a fresh scratch directory, Python integer arithmetic. The numbers of (d,x) and divisor trials respectively are (99,400) and (77,454).

```sh
ulimit -v 900000
timeout 12 uv run --offline --no-project python -B - <<'PY'
from math import isqrt
p=3049
for L in (1,p):
 c=t=0
 for d in range(1,p):
  for x in range(1,2*p//(4*d-1)+1):
   N=4*d*x*x+p*L
   if N%139:continue
   c+=1; q=N//139
   for j in range(1,isqrt(q)+1):
    if q%j:continue
    for s in {j,q//j}:
     t+=1;r=139*s
     if (r+L)%(4*d*x)==0:
      y=(r+L)//(4*d*x)
      assert (p*y+x)%r
 print(c,t)
PY
```

**Remaining question.** Test gcd(r,bm)>1 instead at the least signed level with local minimum >1, meaning that the *first* signed level already has minimum >1. One cannot charge a hit on m to the cofactor b or vice versa. A falsifier requires every minimizing trial and both types in (4), for which the same finite bounds apply. No mechanism forcing such a hit or settling the unrestricted minimum was found.
