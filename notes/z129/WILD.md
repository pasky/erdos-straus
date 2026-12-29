# WILD — an obstruction to descending by the static ratios

## §0

Result (§§1–3): For 0<ε<1/3 and every prime ℓ≥ℓ₀(ε), there are soluble primes p≡1 mod 840 of least nonresidue ℓ at which neither congruence (1) has a solution with h≤ℓ^(1/3−ε) at any signed static trial in an arbitrarily long prescribed prefix. The exponent is not claimed sharp; the global minimum is trivially <3ℓ.
Label: PROVED (elementary, quadratic reciprocity, divisor bound and Dirichlet; ℓ₀ effective but not computed).
Result (§4): Separately, take p≡1 mod 3360, p≡8 mod 11, p≡−1 mod 19, with every prime factor of m=(p+55)/8 positive for λ=(−20/·). With p≡−55 mod W as in §4, all 2^J signed levels m/t (t|W) have exact minimum 55 for sufficiently large p, yet every NF1 Type I/II label r has overlap gcd(r,m) ≪ (r+L)^(2/3).
Label: PROVED rel. [z113 TRYHARD §2 NF1](../z113/TRYHARD.md), quadratic reciprocity and Dirichlet; infinite supply also rel. Mertens in fixed progressions, Bombieri–Vinogradov, Iwaniec's semilinear lower sieve and a dimension-two upper-bound sieve.
Result (§5): At p=3049 no positive label r of either type retains even one prime factor of the cofactor of the unique minimizing trial at the first signed level. Label: CERTIFIED (exhaustive Python integer check below and independent Opus D enumeration).
Scope: A prefix of the levels in §§1–3; selected levels and their overlap neighborhood in §4 (J fixed before p). In §4 the global price minimum is **one** at level 19 (★), not 55. No disproof or proof of ordinary ES.
Review: Cross-lab hostile Opus A–D, all ACCEPT-WITH-FIXES; fixes below not re-reviewed. No numerical certification of asymptotic thresholds or reproof of the classical sieve inputs.

* [A](../../data/z129/xreview/REVIEW_WILD_OPUS.md) `ebe4c02d7` on `f60bb55fe`: §§0–3 by hand; all-f enumeration at six N including prime powers against truncated brute force, profile checks at ℓ=103,211,1009 for k=1 only (virtual digits, no prime realization).
* [B](../../data/z129/xreview/REVIEW_WILD_OPUSB.md) `4be534711` on `bb68117c0`: §§0–4 by hand, symbolic identities and five small tuple checks, 743 progression-prime price checks, 25 multiplicity examples and bounded alignment and gcd replays (report §2; no r≫p test).
* [C](../../data/z129/xreview/REVIEW_WILD_OPUSC.md) `e744c8132` on `bb68117c0`: §4 and its §0 additions by hand, 50 prices, divisor labels on 25 supported primes and a control, all r<2000 at one prime and J=1,2 examples; not §§1–3.
* [D](../../data/z129/xreview/REVIEW_WILD_OPUSD.md) `8d40a5c85` on `7c1edaca6`: §5 and its §0 addition only, hand check, verbatim replay and independent trial-division enumeration at 3049 without a 139 filter (58 tuples before coprimality, 50 after, both types); not the upstream NF1 equivalence or the open test.

Triage: BARRIER-SCOPED (§§1–4, same one-prime-profile root for §§1–3); METHOD-CX (§5)
STATUS delta: none

|Screen|Check (including §4)|
|---|---|
|F1 odd squares|No negative unit Jacobi symbol; the starting set is empty.|
|F2 numerator eight|The denominator here is p(m+1)/4. The /8 in §4 selects a level, not a numerator; there is no requirement that 8 divide m+1, or any inference for 8/131 or 8/241.|
|F3 composite zeros|The ℓ or 3ℓ launch (§1), §4 supply and interpretation are for prime p, not strict Type II at 4545.|
|F4 restricted primes|At price one the whole Type II family is available, not only ★ or one López line. No restricted hit is predicted at 409, 2521 or 3361.|

## 1. Extremum

For p prime in the six Mordell classes and χ the quadratic character modulo p, a **signed static level** is a positive m≡3 mod 4 with χ(m)=−1. Set C=(m+1)/4. A trial takes any such m and positive a,c with ac|C, not necessarily coprime. Its two oriented prices are the least positive h satisfying the respective congruences:

    pc + ha ≡ 0 mod m,         hpc + a ≡ 0 mod m.                 (1)

Only negative levels count, even for h≥2: this is a choice, not a consequence of (1), which gives (p/m)=−(h/m). The two prices are reciprocal modulo m. This has the full divisor budget: a/c ranges over Z/C with Z|C², by prime valuations. At h=1 we get exactly the usual Type II test on pC ([z113 TRYHARD §2 NF1](../z113/TRYHARD.md)). Indeed write C=acd, b=(pc+a)/m. Then 4abcd=pc+a+b and the denominators are abd, pacd, pbcd. Conversely these equations supply (1); the negative sign follows since (t/m)=1 for each t|C by reciprocity and the supplement, and (p/m)=(−a/c | m)=−1. The minimum exists without a solution: take m=ℓ or 3ℓ, whichever is 3 mod 4, with ℓ the least nonresidue (χ(3)=1). It is <3ℓ.

Comparing both directions and all subproducts cannot force a drop to the threshold below on **any** prefix bounded solely in terms of ℓ. At H=1 this is exactly the (F)/II-2 part of [Z66_UCOVER Theorem T, §§2,4](../../Z66_UCOVER.md), including the one-prime profile and inversion symmetry. The change is the uniform twist by growing h: summing the unweighted product bound in §2 separately at each h would cost N^(3/5+o(1)) H^(8/5), giving exponent 1/4 instead of 1/3. Neither is asserted sharp; the gap up to 3ℓ is open here. The theorem is pointwise at the constructed primes; §§1–3 use no averaging over p.

**Theorem.** Fix 0<ε<1/3. For each prime ℓ≥ℓ₀(ε) and each T≥3ℓ, infinitely many primes p>T with p≡1 mod 840 and least nonresidue ℓ have the following property: at every trial with m≤T neither congruence in (1) has a solution with h≤H=⌊ℓ^(1/3−ε)⌋. One may require ★ elsewhere.

## 2. Counting the whole short interval of multipliers

Let N=ℓ^k, k≥1. Count positive integer tuples

    4acd=Nf+1,          a+h c=e f,          h≤H.                  (2)

Write J=4ade−Nh, J′=4cde−N. Direct multiplication gives

    J c=Na+e,      J′ a=Nh c+e,       JJ′=N²h+4de²,
    fJ=4a²d+h,     fJ′=4hc²d+1.

In particular both J and J′ are positive. All coordinates are polynomially bounded in N: for a≤hc we have ade≤2Nh/3 from 4acd=N(a+hc)/e+1 and 4acd−1≥3acd, then c≤Na+e. For a>hc we get cde≤2N/3, then a≤Nhc+e.

I claim the count is

    ≪ N^(3/5+o(1)) H^(6/5),                                      (3)

uniformly as ℓ grows. This adapts the small-coordinate product in [Elsholtz–Tao §3](../../sources/lit2026/audit-elsholtz-tao-1107.1010.txt) for h=1. Merely summing their argument separately at each h loses here. Put B=N^(3/5) H^(6/5).

* For a≤hc, if a²d<h, fix a,d,h (at most O(H² log(2H)) choices), take f|4a²d+h and reconstruct c,e. Otherwise

      f · (HJ) · (Hde)² · (ae) ≪ H³(ade)³ ≤ H⁶ N³ = B⁵.

  A small HJ or Hde, meaning ≪B, costs ≪B N^o(1) tuples: fix h and either J (factor 4ade=Nh+J) or d,e (factor JJ′); then use the displayed equations. For f≪B, first factor Nf+1 and then count h in one residue modulo f since (c,f)=1, costing ≪(B+H) N^o(1) overall. For ae≪B take J|Na+e, fixing c. Then Nh≡−J mod 4ae, so at most 1+H(4ae,N)/(4ae) choices of h, each fixing d. This too costs ≪(B+H) N^o(1): sum the gcd term using ∑_{n≤B} (n,N)/n ≤ τ(N)(1+log B), allowing a constant multiple of B and the divisor bound for the splits. Logarithms of B are absorbed in N^o(1); H²≤B since H≤N^(3/4).
* For a>hc,

      f · J′ · (de)² · (ce) ≪ H (cde)³ ≤ H N³.

  Fix h. At least one of f,J′,de,ce is ≪(HN³)^(1/5). Use the same reconstructions: factor Nf+1, N+J′, N²h+4de² or Nhc+e respectively. Summing over h proves (3).

## 3. Imposing the profile

Prescribe p=1 away from ℓ at all prime powers ≤max(T,840), and take its ℓ-component g a nonsquare unit. By reciprocity a negative m≤T has m=ℓ^k f with k odd positive and ℓ∤f. Since p≡1 mod f, either test at price h gives (2) (exchange a,c on the first test). Each tuple fixes p mod N in each orientation, at most two classes −a/(hc), −hc/a since h<ℓ and ac is a unit. Take K with ℓ^K≤T<ℓ^(K+1). Nonsquares are half the units, so among nonsquare units modulo ℓ^K the excluded fraction is at most the sum of 4 times the count (3) divided by φ(ℓ^k) over the relevant k, hence

    ≪ H^(6/5) ∑_{1≤k≤K, k odd} (ℓ^k)^(−2/5+o(1)) = o(1).

This is uniform in T by the ordinary divisor bound in §2. Choose a remaining component modulo ℓ^K. At a fresh prime r>max(T,840), r≡3 mod 4, prescribe p≡−1 mod r. Dirichlet and CRT give infinitely many p as claimed; ★ uses u=1, B=(p+1)/r and C=(r+1)/4 in the notation of FRONTIER §2.1. Thus the price *does* drop to one later. This does not rule out a comparison using genuinely large labels, e.g. factors of pc+ha outside the prescribed prefix, or new digit information.

## 4. A large label with an unpaid local minimum

A different attempt: keep just a **large common divisor** of a cheap label, not its size or any of its three slots. Allow a new label r on **either** type in NF1:

    r | p y + x,      4dxy = r+L,      (x,y)=1,
    L=1 (II) or p (I),       r,x,y,d positive.                       (4)

**Theorem.** Fix J≥0, and let W be the product of the first J primes 1 mod 220 above 19 (empty product 1). Put m=(p+55)/8 and let λ=(−20/·) be the quadratic character modulo 20. Require

    p≡1 mod 3360,   p≡8 mod 11,   p≡−1 mod 19,   p≡−55 mod W,
    λ(q)=+1 for every prime q dividing m.

For all sufficiently large X there are ≫_J X/(log X)^(3/2) such primes X<p≤2X. At each, m is signed in the sense of §1 (m≡3 mod 4, χ(m)=−1), and its minimum over both directions and *all* splits is exactly 55. Every (4) has

    gcd(r,m) ≪ (r+L)^(2/3).                                          (5)

Thus, for instance, all r≤p^(3/2−δ) miss if required to retain m up to a lost factor <p^(δ/2), for fixed 0<δ<1/2 and sufficiently large p. The 2^J distinct divisors m/t (t|W), each ≍_J p, are also signed and have exact minimum 55. NF1 labels can extend to order p² ([TRYHARD §2](../z113/TRYHARD.md)); (5) is vacuous for r≥p^(3/2). The selected levels are not global minimizers: 19 has price one via ★. Compare [z122 MINIMUM §4](../z122/MINIMUM.md) on large affine companions of a different variational problem.

### 4.1 The test

The progression gives ★ by 19 as in §3. Also m≡3 mod 4, m≡2 mod 5 and m≡1 mod 11; the last two congruences give (m+1,55)=1. Hence λ(m)=+1 and χ(m)=(−55/m)=−1 by reciprocity.

Here is the common-factor calculation. Suppose D|m and

    D | A x − B y,     D | 4dxy − L₀

where A,B>0 and L₀≠0 are bounded constants. If Ax≠By, either x or y is ≫D. In the first case D divides 4dB y²−A L₀; in the second it divides 4dA x²−B L₀. If the respective integer is nonzero, then D≪d min(x,y)² when choosing the larger coordinate (it too is ≫D), so D³≪(4dxy)². This works also at composite D.

Apply this at D=m to (1) with x=a,y=c, 4dxy=m+1, L₀=1. For h≤55 the pairs (A,B) are (h,55) and (1,55h). In the first case 220d y²−h and 4dh x²−55 are nonzero by size and parity. In the second, 220dh y²−1 is odd and 4d x²=55h is impossible because d,x divide m+1, which is coprime to 55. Thus only Ax=By is possible at large m. The second direction requires 55|x, impossible; the first requires 55|h, so the minimizers are exactly h=55 in the first direction with x=y and x²|C, including x=y=1.

For (4) use D=gcd(m,r), (A,B)=(1,55) and L₀=1 or −55 since p≡−55 at D. The two integers are again nonzero, by parity for 1 and positivity for −55. It remains to rule out exact alignment x=55y. Then y=1, r|p+55, and r≡−L mod 220. In particular r is odd, so r|m. But λ(−L)=−1 for **both** L, contradicting the stipulated support. This proves (5). The character on the whole product m would not suffice. Without the support condition, alignment occurs e.g. at p=3279361 via r=1099, (x,y,d)=(55,1,5), L=1 ([Opus C, A2](../../data/z129/xreview/REVIEW_WILD_OPUSC.md)). Indeed (5) then fails uniformly: take d an arbitrarily large multiple of the progression modulus, r=220d−1 and impose p≡−55 mod r as well. This is compatible and reduced, so Dirichlet supplies primes; r|m and gcd(r,m)³/(r+1)² grows unboundedly.

### 4.2 Realization

Here are details of the parity-tail argument adapted from [z126 WILD §7](../z126/WILD.md). Let M=3360·11·19·W be the fixed progression modulus above. All prime factors of W are λ-positive. No prime dividing M with λ=−1 divides m (3,7 have positive sign; m is a unit at 2,5,11,19). Sieve the progression primes in (X,2X] by removing q|m for primes q∤M of sign −1 through z=X^(1/2−η), for a small fixed 0<η<.02. This leaves ≫_M √η X/(log X)^(3/2) primes with constant independent of small η, once X is sufficiently large in terms of η. Indeed the dimension is 1/2 by Mertens in fixed progressions with densities 1/(q−1); each squarefree sieve divisor specifies a reduced class after CRT as all primes of 55 divide M. Bombieri–Vinogradov supplies level X^(1/2−η/2); Iwaniec's lower semilinear sieve (κ=1/2; Friedlander–Iwaniec, *Opera de Cribro*, ch. 14) has coefficient 2√(exp(γ)/(πs)) asinh√(s−1) ≫ √η at s=(1/2−η/2)/(1/2−η).

Any remaining unwanted prime factors are exactly two counting multiplicity, since λ(m)=1 and z³>m. Write m=wut with z<u≤t such primes, w≤X^(2η) supported on λ-positive primes. The case u=t costs at most ∑_{u>z} X/u² ≪ X^(1/2+η). For fixed w,u admitting u<t the dimension-two Selberg upper-bound sieve on t and 8wut−55, dropping the progression restriction, costs

    ≪ X/(wu log²X) ∏_{q|110wu, q prime} (1+C/q)

for absolute C: the interval length scale X/(wu) exceeds z since u≤√(m/w) and t>z, there are two roots off 110wu, and one can sieve to X^.01 with integer remainders O(2^ω(d)) through level X^.1. The reciprocal cost for u in (z,X/z] is O(η) by Mertens. For w it is O(√(η log X)) even with the displayed weight, by the Euler product on the positive primes. This costs O(η^(3/2) X/(log X)^(3/2)) overall. Choose η sufficiently small in terms of M (hence J), since the tail constant is absolute and the main term depends on M. For each t|W the same proof at m/t of the sign and exact minimum applies: it used only m/t≡m mod 220, p≡−55 mod (m/t) and that the label is large. Bound (5) with m controls every one of them. This constructs *adverse* primes; it is not an averaged claim used to select a solution at one p.

## 5. Leaving the label for its actual cofactor

Start instead at the least signed level m, take all minimizing h,a,c there and form the actual cofactor b=(pc+ha)/m or (hpc+a)/m. Can a *prime factor* of one such b, not necessarily a factor of m, always be retained in some r satisfying (4) if h>1?

**No (CERTIFIED, two engines).** At p=3049≡529 mod 840 the least nonresidue ℓ and first signed level m are both 11 (2,3,5,7 are residues; p≡2 mod 11). Since C=3, the pairs (a,c)=(1,1),(1,3),(3,1) give first prices 9,5,3 and second prices 5,9,4. The unique joint minimizer is the first direction at (h,a,c)=(3,3,1), b=278=2·139. Every positive r in (4) is odd since r≡−L≡3 mod 4, and none contains 139. Indeed for either type put v=(py+x)/r. Then

    4dxv=p+(x+Lv)/y,       x(4d−1)≤2p,        r|4dx²+pL.

The equality follows by expanding rv=py+x. Divide by v to get 4dx=p/v+x/(yv)+L/y≤2p+x; multiplying py+x by 4dx gives the divisibility. Thus the finite ranges below suffice. With N=4dx²+pL, testing all r=139s with s|N/139 includes repeated powers; dropping (x,y)=1 only enlarges the search. The failed cofactor test is not a failure of retaining m: (4) itself holds for L=p,r=11,x=5,y=3,d=51 (since p≡2 mod 11). The restriction to minimizers matters: for example the non-minimizing first-direction trial (a,c)=(1,3) has b=832 divisible by 13, a retained prime in [Opus D §2](../../data/z129/xreview/REVIEW_WILD_OPUSD.md).

Replay from a fresh scratch directory, Python integer arithmetic. The numbers of (d,x) and divisor trials respectively are L=1: (99,400); L=p: (77,454).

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

**Remaining question.** Let m be the first signed level, without filtering by price. If its local minimum exceeds one, does some minimizing cofactor b admit a positive label r in (4) with gcd(r,bm)>1? At 3049, r=11 already passes; this prime is not a falsifier of the new question. A falsifier requires every minimizing trial and both types in (4), for which the same finite bounds apply. No mechanism forcing such a hit or settling the unrestricted minimum was found.
