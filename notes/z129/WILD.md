# WILD — an obstruction to descending by the static ratios

## §0

Result: For every sufficiently large prime ℓ, an arbitrarily long initial search of all signed static levels can have both oriented prices above ℓ^(1/3−ε), even at soluble hard primes with least nonresidue ℓ.
Label: PROVED (elementary, quadratic reciprocity, divisor bound and Dirichlet).
Scope: A prefix of the levels, not the global price minimum. No disproof or proof of ordinary ES.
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
