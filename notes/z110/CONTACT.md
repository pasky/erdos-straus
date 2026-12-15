## §0

Result: At every fixed prime p≥7 one can synchronize actual two-pole rows at 1+M, 1+2M, 1+4M, with bounded height multipliers and all three ratio determinants of absolute value **one**, including at 8/131 and 8/241.  Label: CONDITIONAL on Dickson's conjecture for twelve affine forms in one variable; the finite examples in §5 are elementary.
Scope: Exact synchronization of orders, minimum **nonzero** area in the ratio lattice. Not the exponential real contact of `notes/z109/INVERT.md` §1, not existence of equal ratios and not ES.
Review: cross-model report `data/z110/xreview/REVIEW_CONTACT.md` (coverage per report; pending).
Triage: METHOD-CX
STATUS delta: none

# CONTACT — three prescribed orders, a Farey triangle, and the missing zero

## 1. Statement

Fix `h=4 or 8`, `p≥7` prime. Use `notes/z108/GEOM.md` §§1–2. At order j, put `P=p^j`. For positive integral A,B,k require

    (A,B)=1,   p∤ABk(A+B),   k|A+B,   hAB|1+kP.                    (1)

These give actual positive `u∈ℤ[1/p]³` with shares `t_i=1/u_i` summing to h. Indeed put `e=(1+kP)/(hAB)`, `d=(A+B)/k`; take

    u=(edB/P, edA/P, eAB).

The valuations of the shares are j,j,0; their first sum has valuation exactly j. Their ratio is `t₁/t₂=A/B`, and `t₃=h/(1+kP)`.

**Theorem A (conditional on Dickson).** There exist three **fixed distinct primes** `k_i`, i=1,2,3, and infinitely many `M→∞` with `M→0` in `ℤ̂`, such that (1) holds at each of

    j_i=1+2^{i−1}M,    (A,B,k)=(A_i,B_i,k_i),

and the three primitive vectors form a Farey triangle:

    (A₃,B₃)=(A₁,B₁)+(A₂,B₂),       |A_i B_l−A_l B_i|=1   (i≠l).    (2)

All six labels are comparable, tending to infinity. In fact with `H=max(A_i,B_i)` over the three rows:

* `M=H^{6+o(1)}`. Every `max u_i=O(P)` at its own order, and all rows tend to the **same fixed rational open-edge point** at distance `Θ(1/H)`.
* Every pair of share vectors is at distance `Θ(H^{-2})=M^{-1/3+o(1)}`; the ratio distances are **exactly** `1/(B_i B_l)`.
* One can demand `2hA_i B_i ∤ 1+k_i p^{j_i}` on **each** row. In particular at h=4 these are not the same rows funded at h=8.

Here Dickson means that twelve pairwise nonproportional integral affine forms of positive slope in one variable, with no fixed prime divisor of their product, are simultaneously prime infinitely often. Only **one tuple per (p,h)** is needed. The other number theoretic inputs are Dirichlet's theorem in reduced progressions, quadratic reciprocity with supplements, and elementary arithmetic. In particular no Artin primitive-root conjecture, field GRH or Vojta inequality is used in producing the rows.

**Why these quantifiers.** In `INVERT` §2 the arithmetic input to the synchronized triple is a **common** ratio. Even replacing equality by the closest possible distinct ratios, keeping bounded k, phases, the exact orders and even imposing one rational limit, would give false positives at numerator 8. This differs from building long blocks with a variable delay (`GEOM` §11): the M,2M,4M are measured from **1**, not a free start. The hypothesis in `INVERT` that uses `RETURN` is safe: the distances here are nowhere near `p^{-δj₁}` for any fixed δ>0. The construction also exhibits a reason not to infer integrality at the limit from a unimodular triangle: its six large prime factors are made **different** so their six exponent conditions can be imposed independently.

## 2. A local triangle and a pencil

Write χ for the Legendre symbol mod p. First obtain vectors `w₁,w₂,w₃=w₁+w₂` over `𝔽_p` with `det(w₂,w₁)=1`. For each vector `(x,y)` require

    xy(x+y)≠0,      χ(xy)=−χ(−1).                                (3)

Choose three distinct ratios `r,s,t` of character `−χ(−1)`. None is −1. To take `w₁=λ(r,1), w₂=μ(s,1)` with sum of ratio t requires `μ/λ=(r−t)/(t−s)`; the determinant condition is solvable if

    χ((s−r)(r−t)(t−s))=1.

For `p≡3 (4)` swap r and s if needed. For `p≡1 (4)`, if all such triples gave −1, fixing t would give a set `S={1/(r−t): χ(r)=−1, r≠t}` with all nonzero differences nonsquare. Write `s₀=|S|`. On S the sum `∑_{y∈S}χ(x−y)` equals `1−|S|`, and its squared sum over all x is `p|S|−|S|²` (off-diagonal correlation −1 by the fractional linear substitution). This implies `s₀(s₀−1)+1≤p`, impossible for `s₀=(p−3)/2` and `p≥13`.

Lift `w₂−w₁` to coprime integers `a,b>2`, choosing a prime `L>13`, `L≠p`, with `L∥a+b` and `L∤ab`. For example take a positive lift of the first component that is 1 mod `L²`, then choose b in its class mod p, `L−1 mod L²` and nonzero mod every other prime dividing a. Lift `w₁` to `(u,v)` with `av−bu=1`: Bézout gives one solution and adding multiples of `(a,b)` reaches the prescribed residue. Put

    (m_i,z_i)=(1,0),(1,1),(2,1) respectively,
    A_i=a(m_i n+z_i)+m_i u,      B_i=b(m_i n+z_i)+m_i v.          (4)

This gives (2) identically, and (3) for `n=0 mod p`. Denote the six labels by F and put `S_i=A_i+B_i`. The nine rational roots are distinct: they are minus the sums of one of `u/a, v/b, (u+v)/(a+b)` and one of `0,1,1/2`. The first three are distinct in an interval of length `1/(ab)<1/2`.

## 3. Factoring the labels before imposing the three marks

For each F choose a fixed positive integer `c_F` prime to pL, and require

    q_F=F/c_F,        r_F=(q_F−1)/2                               (5)

to be primes, with `q_F≡−1 mod 4p`. Here are all the local preparations for Dickson.

Let S consist of the primes ≤13, p and all prime divisors of `2ab(a+b)`. Take `n₀` a large positive multiple of p avoiding the six roots modulo L (all six slopes are L-units); all F are then positive. For each F let `C_F` be the S-part of `F(n₀)`; neither p nor L occurs. Set `c_F=C_F ℓ_F` with distinct new large primes `ℓ_F∉S`. Choose `ℓ_F≡−F(n₀)/C_F` modulo every prime in S and also mod 4. Thus on a sufficiently fine residue class of `n₀` at S, `q_F≡−1` at all these primes and mod 4. This means in particular that every `r_F` is odd and neither form vanishes at any odd prime of S; at 3 the residues are 2 and 2. The actual residues of the labels at 2 or 3 may include zero; their valuations there have been removed **before** asking for primes.

At `ℓ_F` choose n at the root of F and lift modulo `ℓ_F²` so `q_F≡−1 mod ℓ_F`. For each other label E require `E(n)` to be neither 0 nor `c_E mod ℓ_F`. These requirements are compatible, as follows. Choose the new primes one at a time by Dirichlet:

* When choosing `ℓ_F`, exclude the finitely many primes making the root of F coincide with the root of any other label E, or with that of `E−c_E` for an earlier E. Require all twelve roots of `F,F−c_F` (over the six F) to be distinct over ℚ and different from the three roots of `S_i`: at each step avoid the finitely many values of `ℓ_F` making the new root coincide with an old one or any root of a label or sum.
* At each earlier `ℓ_E`, avoid the one nonzero class of `ℓ_F` making `c_F` equal to F at the root of E. This still leaves reduced classes.

This arranges that no prime used so far is a fixed divisor of the product in (5), and ensures pairwise nonproportionality, preserved on further progressions.

## 4. Three independent signs and the exponent CRT

Choose `k_i` as distinct large primes, say in index order. Abbreviate `c=c_{A_i}, d=c_{B_i}` for this paragraph. Require

    k_i≡−1/p mod hcd,       v₂(1+p k_i)=v₂(hcd),
    (m_i(a+b)c / k_i)=−1,                                         (6)

where the final notation is the Legendre symbol with lower entry `k_i`. There are reduced classes by CRT: lift the 2-part one more bit, fix mod 8 if needed, and prescribe the other odd prime residues of the numerator, leaving L last. It occurs to the first power, is absent from `hcd`, and either sign is available by reciprocity. This is a separate choice of class for each prime `k_i`. Avoid S, all `ℓ_F`, the earlier `k_j`, and the finitely many primes at which the root of `S_i` coincides with any root of F or `F−c_F`. For the last exclusion the rational roots are distinct: at the root of `S_i` the two labels of row i equal `∓m_i/(a+b)`; for other rows one can and does avoid the finitely many equalities with `c_F` when choosing `ℓ_F` in §3. Apply Dirichlet. Require `S_i(n)=0 mod k_i`. This adds independent conditions on n, leaving all twelve forms nonzero at these primes.

The combined progression in n makes all twelve forms integral affine in the progression variable. Every prime dividing its step was checked explicitly; at any other prime the slopes are nonzero and there are at most twelve forbidden residues, fewer than the prime. Dickson now gives an unbounded sequence n. The six `r_F` are distinct eventually, by nonproportionality.

For a fixed row write `k=k_i`, `q=q_{A_i}`, `q'=q_{B_i}`. At each safe prime q or q', p has Legendre symbol +1 by `q≡−1 mod 4p` and reciprocity. We need the same for `−k`. Indeed `aB_i−bA_i=m_i` and `S_i≡0 mod k` give `q≡−m_i/((a+b)c) mod k`. Hence

    (−k/q)=−(m_i(a+b)c / k)=1.

For the product of the two signs we have

    (−k/q)(−k/q')=(qq'/k)=(−1/k)(cd/k)=−χ(−1)χ(cd)=1.

Here `(ℓ/k)=χ(ℓ)` for each prime `ℓ|cd` by `k≡−1/p mod 4ℓ` and reciprocity (for 2 use mod 8). Also `χ(cd)=χ(A_i B_i)` since both q's are −1 mod p, so (3) applies. Thus `−1/k` lies in the group generated by p at both primes: the nontrivial square p has order exactly the prime `r_F` once `q_F>p`.

For each F solve `k_i p^{1+2^{i−1}M}≡−1 mod q_F` by prescribing one class of M mod `r_F` (odd prime). Let R be the product of the six `r_F`. Also impose `D|M`, with D the product of a fixed common period of p modulo all `2h c_{A_i} c_{B_i}` and the largest factorial ≤`log n`. Then `(D,R)=1` eventually; take `DR≤M<2DR` by CRT. This gives `M=n^{6+o(1)}`, the desired phases, (1) and the exact 2-part by (6). In particular `p∤A_i+B_i` by (3). Finally the share sum of the first two is `h−O(p^{-j_i})`; the ratios in (4) differ from `a/b` by `m_i/(b B_i)` in absolute value. Together with (2) and the fixed k's this proves all size and contact assertions.

## 5. Checks and scope

Two finite instances at failures (elementary integer checks, not relying on the prime-tuples input) use the listed M and the three `(A_i,B_i,k_i)` in order. This also rechecks the failures by sorting the three denominators `x≤y≤z`, bounding x by `3p/8`, y by `2px/(8x−p)` and solving for z.

```
ulimit -v 900000; timeout 12 uv run --offline --no-project python - <<'PY'
from math import gcd
for p,M,L in [(241,33657708404,[(1523,1162,15),(135,103,119),(1388,1059,2447)]),(131,19854375236,[(1357,478,5),(423,149,13),(934,329,421)])]:
 for i,(a,b,k) in enumerate(L):
  assert (a+b)%k==0 and gcd(p,a*b*k*(a+b))==1
  assert (k*pow(p,1+2**i*M,8*a*b)+1)%(8*a*b)==0
  for x,y,_ in L[:i]:assert abs(a*y-b*x)==1
 for x in range(p//8+1,3*p//8+1):
  for y in range(x,2*p*x//(8*x-p)+1):
   d=(8*x-p)*y-p*x
   assert d<=0 or p*x*y%d or p*x*y//d<y
 print(p,'ok')
PY
```

In these two examples it is the first vector that is the sum of the other two. They test the absolute determinants and order pattern, not the particular order of the mediant or the extra prime conditions in the proof.

| `data/z58/screens` | Test |
|---|---|
| F1 odd squares | Fixed prime p, (3) uses a genuinely nontrivial character. For odd squares the negative sign is unavailable. |
| F2 numerator 8 | Theorem A applies **even at 11,17,131,241**; §5 tests 131,241. The h=4 construction has a sharp 2-part, but that does not prevent fresh h=8 constructions. No assertion about C-even (★) on the twelve `r8_zeros_1e10`. |
| F3 composite zeros | No composite base; neither the 285 (★) zeros nor 4545 are in scope. |
| F4 prime line zeros | No restriction to (★) or `gstar`; the theorem includes primes ≥7 from both panels, with no claim on the restricted lines. |

**Decision at this checkpoint.** Neither a congruence menu for p nor an average over p is used. The input supplies six new primes on a growing pencil at one fixed p. To synchronize even the ratio would require **reusing** the same factors: when the determinant vanishes the twelve-form argument loses nonproportionality and, more importantly, the CRT moduli for the powers are no longer independent. At exact equality `INVERT` §2 gives bounded labels, so the unbounded pencil cannot reach it. No proof of ES or priority claim.
