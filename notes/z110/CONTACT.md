## §0

Result: A — At every fixed prime p≥7 one can synchronize actual two-pole rows at 1+M, 1+2M, 1+4M, with bounded height multipliers and all three ratio determinants of absolute value **one**, including at 8/131 and 8/241.  Label: CONDITIONAL on Dickson's conjecture for twelve affine forms in one variable; the finite examples in §5 are elementary.
Result B: At the four failures 8/11, 8/17, 8/131, 8/241 one can synchronize every `1+iM` for an unbounded initial range of i to a fixed prime ratio with **any** prescribed loss `p^{−(1+iM)/b(M)}`, `b(M)→∞`. Label: PROVED rel. Dirichlet and the three-prime pattern in §6 (Green–Tao–Ziegler suffices); extra prime-target variant of §8 at general p≥7 CONDITIONAL.
Result C–D: At **every prime p≥5**, h=4 or 8, the same precision is possible to any one of a dense set of fixed rational ratios, in **both** pole types simultaneously. With a fixed positive exponent, 17 orders in **either** type chosen separately at each order, even with no target or ratio bounds, suffice for E(h,p). Label: supply PROVED rel. the §6 prime inputs; fixed-rate sufficiency CONDITIONAL on rational truncated Vojta, elementary for equal ratios.
Result E: A reflected pair in opposite charts at M−1 and M+1, with matching ratio and asymptotically matching multiplier, suffices with dyadic phase only (only μ=p can use non-ordinary deep pairs; it has shape and rate conditions). Label: PROVED; power-close variant CONDITIONAL on (V) with full phase.
Result F: Non-ordinary exact pairs in E require `2^{v₂(M)}≪log k=o(M)`; dyadic M alone cannot give new input. Label: PROVED (lower bound elementary with classical Pell theory, upper rel. the number-field Subspace and S-unit theorems).
Scope: A and B–D are separate constructions. Neither supplies a fixed exponential rate, E's reflected match, or ES. The simultaneous construction concerns the two different boundary directions of §10, not contact between an edge and a vertex in the real simplex.
Review: cross-model `data/z110/xreview/REVIEW_CONTACT.md` (coverage per report; A–E accepted through R5 in `7d7f5761c1251966eeff48084ee601499a3d20ee`).
Triage: METHOD-CX (A–D supply); E is an equivalent target, not a supply or a proposed STATUS item.
STATUS delta: none

# CONTACT — a Farey triangle and synchronized nearly exponential returns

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

**Why these quantifiers.** In `INVERT` §2 the arithmetic input to the synchronized triple is a **common** ratio. A weakened test replacing equality by (2) at the displayed polynomial precision, keeping bounded k, phases, the exact orders and even imposing one rational limit, would give false positives at numerator 8. This differs from building long blocks with a variable delay (`GEOM` §11): the M,2M,4M are measured from **1**, not a free start. The hypothesis in `INVERT` that uses `RETURN` is safe: the distances here are nowhere near `p^{-δj₁}` for any fixed δ>0. The construction also exhibits a reason not to infer integrality at the limit from a unimodular triangle: its six large prime factors are made **different** so their six exponent conditions can be imposed independently.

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

Let S consist of the primes ≤13, p and all prime divisors of `2ab(a+b)`. Take `n₀` a large positive multiple of p avoiding the six roots modulo L (all six slopes are L-units); all F are then positive. For each F let `C_F` be the S-part of `F(n₀)`; neither p nor L occurs in these parts by (3) and the root avoidance, though both are in S. Set `c_F=C_F ℓ_F` with distinct new large primes `ℓ_F∉S`. Choose `ℓ_F≡−F(n₀)/C_F` modulo every prime in S and also mod 4. Thus on a sufficiently fine residue class of `n₀` at S, `q_F≡−1` at all these primes and mod 4. This means in particular that every `r_F` is odd and neither form vanishes at any odd prime of S; at 3 the residues are 2 and 2. The actual residues of the labels at 2 or 3 may include zero; their valuations there have been removed **before** asking for primes.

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

Here `(ℓ/k)=χ(ℓ)` for each prime `ℓ|cd` by `k≡−1/p mod 4ℓ` and reciprocity (for 2 use mod 8). Multiply with multiplicities to evaluate `(cd/k)`. Also `χ(cd)=χ(A_i B_i)` since both q's are −1 mod p, so (3) applies. Thus `−1/k` lies in the group generated by p at both primes: the nontrivial square p has order exactly the prime `r_F` once `q_F>p`.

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

## 6. A different construction: any diverging loss, with exact timing

**Theorem B.** Fix `(h,p)=(8,11),(8,17),(8,131)` or `(8,241)`. There is a fixed prime q as in §8 such that for **any** function `b(M)→∞` there are arbitrarily large positive M, tending to zero profinitely along the chosen sequence, with the following simultaneous returns. At **all** orders

    j=1+iM,      i=1,…,N,      N→∞

there are rows (1) with

    k≤b(M),       ‖t−h(q,1,0)/(q+1)‖∞ ≤ p^{−j/b(M)},        max u_i ≤ p^{j+o(j)}.      (7)

The `o(j)` bound is uniform within each configuration. The same holds for any `p≥7`, `h∈{4,8}` with the fixed seed in §8 (general **prime q** supply conditional there). **§9 removes the prime restriction on the target and supplies a dense set at every p≥5, without a conjecture.** The exponents E below are fixed within a stage; j need not tend to 1 within that stage. The profinite limit is taken only as N increases. The proof uses Dirichlet's theorem and a ternary Vinogradov-type prime pattern below (we cite the more general Green–Tao–Ziegler theorem). N can be specified before M at each stage; there is no claimed lower bound on N in terms of M. One can also demand any fixed finite configuration of positive indices by including the intervening ones.

In particular no choice of a diverging loss, however slow, recovers sufficiency from such returns even on the exact dyadic triple. In contrast with `GEOM` §11 the limit here is rational, the timing is anchored at 1, and the rate is just short of a fixed power. In contrast with A, the height multipliers can grow, the ratios have much larger height, and we no longer have Farey adjacency. All the k's can be powers of the **same fixed prime**. They are not claimed to be comparable. The construction uses the balanced-factor possibility from `notes/z109/RETURN.md` §§5–6 and `PAIR.md` §7, but with all factors of the common exponent escaping to infinity, and uses the order at zero to engineer the divisibility by k, not just to bound it.

### Fixed seed

Take distinct odd primes `ℓ,q`, different from p, with `ℓp≡−1 mod h`, `ℓ|q+1`, `p∤q+1`. Let

    d=ord_ℓ(p),    s=v_ℓ(p^d−1),      H=(q+1)/ℓ,       R=ord_q(ℓ).

Require `(R,2dℓ)=1` and

    ℓ^z p≡−1 mod q    for some (z,R)=1,
    p^w≡−H mod ℓ^{s+1}    for some (w,dℓ)=1.                    (8)

The first congruence controls an actual factor q; the second controls the sum of the legs at the prime in the multiplier.

### One choice of factors

Choose arbitrarily large distinct odd primes `a,b,c` with `c=a+b−1`. This uses the linear forms in primes theorem for `x,y,x+y−1` in `[Y,2Y]²`: the linear parts are pairwise independent, `(1,1)` avoids every prime locally, and equalities cost `O(Y)` pairs. Here b as a prime is unrelated to the loss function. Put

    F(X)=Φ_{2a}(X) Φ_{2b}(X),       G(X)=Φ_{2c}(X),
    F/G=(1+X^a)(1+X^b)/((1+X)(1+X^c)).                          (9)

These have equal degree. Let E be `abc` times a further large prime, and set

    E|j,     X=ℓ p^{j/E},     k=ℓ^E,      A=q F(X),    B=G(X).

We will arrange `j≡1 mod q−1`, `(E,q−1)=1`, `E≡z mod R`. Then `X^E≡−1 mod q`, so `X≡−1 mod q` by the invertible power. Also `X≡−1 mod h` since `j/E` is odd and `p²≡1 mod h`. Hence `hq|1+X`. The distinct cyclotomic factors `(1+X) F G` divide `1+X^E=1+k p^j` as polynomials. Thus `hAB|1+k p^j`. For two distinct primes among a,b,c the corresponding factors at X are coprime: a common prime forces `−X≡1` there and then divides both prime indices. Likewise q does not divide G as `c>q`. Mod p the entries A,B are q,1; `p∤ABk(A+B)` follows. It remains to enforce `k|qF+G`.

## 7. A single prime synchronizes the multipliers

Consider the integral polynomial

    W(V)=(q F(ℓV)+G(ℓV))/ℓ.

Modulo ℓ it is `H+V`, since `q≡−1 mod ℓ`. Thus there is a unique `v∈ℤ_ℓ` with `W(v)=0`. In fact

    v≡−H mod ℓ^{min(a,b)−1}:

multiply by `(1+ℓV)²` and use (9) at zero, where after division by ℓ the terms beyond `H+V` are divisible by `ℓ^{min(a,b)−1}`. Choose a,b larger than `s+2`. For every integer `t≥1` there is a class `θ_t mod dℓ^t` such that

    p^{θ_t}≡v mod ℓ^{s+t},     θ_t≡w mod dℓ.

Indeed `ord_{ℓ^{s+t}}(p)=dℓ^t` by the odd-prime binomial lifting formula; starting with (8), the ℓ lifts at each stage fill the ℓ lifts of the target. These classes are compatible and units modulo `dℓ^t`. In particular

    j≡ E θ_E mod E dℓ^E                                         (10)

makes `ℓ^E|q F(X)+G(X)`.

**Order of choices matters.** Fix `N≥4`. Start with `M≡0 mod L₀` where `L₀=N! (q−1)dℓ`. For indices i from 1 through N keep one progression `M≡M₀ mod L` contained in this initial class and satisfying all earlier requirements. Choose a,b,c **now** above `max(L,q,s+2)` and `i`, so that their product avoids every prime of `iL`. Let `t=v_ℓ(iL)≥1`. Choose the extra prime factor of E larger than all the preceding data if necessary, by Dirichlet, so that

    E θ_t ≡ 1+i M₀ mod dℓ^t,       E≡z mod R.

The classes required of that prime are reduced because `1+iM₀≡1 mod dℓ` and `abc` is coprime to both moduli (`R|q−1`); the moduli are coprime. Take `E>t`, `(E,iL)=1`. Now `gcd(iL, E dℓ^E)=dℓ^t`. Consequently (10) with `j=1+iM` holds on a subprogression of the current one. This is the whole compatibility problem, including the shared ℓ-adic conditions. In particular later E's can be much larger than the **full period** used for earlier ones. No common discrete logarithm of independently chosen powers is assumed.

After the finite configuration is built, choose an arbitrarily large M on the final progression. For fixed data (9) gives `F/G=1−1/X+O(1/X²)` at infinity. The first two shares have sum `h−h/(1+k p^j)` and ratio `q F/G`. Thus the error in (7) is `Θ_{p,h,q,ℓ}(p^{−j/E})` as M grows. Take M so large that `b(M)` exceeds every `2E` and `ℓ^E`, (7) holds, and `log k ≤ j/N` throughout. The height bound follows from (1) and the interior target. Taking N to infinity proves B. Each E tends to infinity, hence this does not secretly give any fixed positive power rate. The labels are also unbounded: the fixed q in the target is **not** a fixed leg of the actual rows.

## 8. Seed supply and checks

The four seeds below suffice without a prime conjecture. The columns give `p,ℓ,q,d,s,w`, for `h=8`. In each case `r=(q−1)/2` is prime and exceeds ℓ, `q≡−1 mod ℓ`, `q≡3 mod 4`, `(p/q)=−1`. Thus `(ℓ/q)=1`, ℓ generates the squares, and `−1/p` is a nonidentity square mod q, giving (8) with `R=r`.

```
ulimit -v 900000; timeout 12 uv run --offline --no-project python - <<'PY'
from math import gcd,isqrt
prime=lambda n:n>=2 and all(n%d for d in range(2,isqrt(n)+1))
for p,l,q,d,s,w in [(11,5,719,1,1,3),(17,7,503,6,1,41),(131,5,719,1,1,1),(241,7,503,6,1,29)]:
 r=(q-1)//2
 assert all(map(prime,(p,l,q,r))) and q%4==3 and r>l and q>p+1
 assert (l*p+1)%8==0 and (q+1)%l==0 and (q+1)%p
 assert pow(p,r,q)==q-1 and pow(l,r,q)==1 and gcd(r,2*d*l)==1
 assert next(a for a in range(1,l) if pow(p,a,l)==1)==d
 assert s==1 and pow(p,d,l*l)!=1 and gcd(w,d*l)==1
 assert (pow(p,w,l**(s+1))+(q+1)//l)%l**(s+1)==0
 print(p,'seed ok')
PY
```

This checks the small inputs, not the astronomically large M's or a general prime census. The failures themselves are in `GEOM` §7, also §5 here for the two larger ones.

**General p≥7.** Choose an odd prime `ℓ>3`, `ℓ≠p`, `ℓp≡−1 mod h`. One can impose `ℓp≢−1 mod 2h`, by choosing the appropriate lift, though at h=8 this alone need not control higher 2-adic valuations after powering. Require q to satisfy

* `q≡−1 mod 4`, `q≡−1−ℓp mod ℓ^{s+2}`;
* `q mod p` nonzero, different from `±1`, with `(p/q)=−1` by reciprocity. For `p≥7` the required character class has at least three members before exclusions;
* `q≡−1 mod 3`.

This gives (8)'s second condition with `w=1`. **Conditional on Dickson** applied just to q and `(q−1)/2` in this progression, these can both be arbitrarily large primes (step divisible by 4, every step prime checked, two forbidden classes elsewhere). The safe-prime argument with `q>p+1` then gives the first condition.

**Alternative, relative to Kummer-field GRH** as in `GEOM` §11 (hypothesis here; also using the Chebotarev, GRH prime ideal theorem, Brun–Titchmarsh and Mertens inputs there). It suffices that p be primitive at q and ℓ generate the squares there, with `(q−1)/2` prime to `dℓ`. In the preceding progression further exclude `q≡1 mod r` for every odd prime `r≤T`, with T fixed large including all prime factors of `pℓd`. This is a union of classes of positive density. At 2 the indices of p and ℓ have exactly the required 2-parts by reciprocity and `q≡3 mod 4`. For each odd prime `r>T` and `b=p,ℓ` the prohibited index divisibility is complete splitting in `ℚ(ζ_r,b^{1/r})`. As in `GEOM` §11 its degree is `r(r−1)` and its maximal abelian subfield cyclotomic of conductor r, disjoint from the fixed progression field. For `T<r≤U` Chebotarev therefore costs a relative fraction at most `∑_{r>T}2/(r(r−1))<1/2` for large T. For `r>U` use exactly the §11 tail bound separately for p and ℓ: upper density `O_{p,ℓ}(1/U)` among **all** primes under the stated GRH. Send U to infinity with T fixed. The resulting `R=(q−1)/2` is coprime to `2dℓ`, and `−1/p` generates the squares as p is primitive and R odd. This proves seed supply with no uniformity in varying progressions required.

**Screens and decision for B.** F1 still uses a prime base and the q-nonresidue; the prime-power phase tends to 1. F2 is a direct falsifier even with the whole synchronized initial interval and the fixed rational target. In the h=4 general construction one can use `ℓp≢−1 mod 8`, giving `8∤1+k p^j` since j and E are odd. F3 and F4 have the same scope as in §5. This is a genuine prescribed-prime construction at a weakened rate, but the timing is obtained by letting the least prime of E escape. Keeping a bounded E>1 dividing j is incompatible with the profinite phase. No fixed-rate construction at arbitrary p follows.

## 9. Two-way lifting: dense rational targets at every prime

**Theorem C (PROVED rel. the classical prime inputs of §6).** Fix a prime `p≥5`, `h∈{4,8}`. Choose **any** two distinct primes `r₁,r₂>p+1` with `χ(r₁)=−1`. There is a prime ℓ and there are two progressions of positive integers U,V, each of positive step, such that (7) holds with the M,N and loss quantifiers of B, `q` replaced by `Q/B₀`, `k=λ^E`, with target

    h(Q,B₀,0)/(Q+B₀),          Q=r₁^U,    B₀=r₂^V,                (11)

for **every** U,V in their respective progressions. Here k's for all rows, configurations and targets are powers of the one prime ℓ. For h=4 we can moreover have `8∤1+k p^j` throughout. The targets are dense on the open edge: the logarithms `U log r₁−V log r₂` are dense on the line by irrationality of `log r₁/log r₂` and density of irrational rotations, even with both U and V arbitrarily large. This is a fixed-target assertion, not a simultaneous limit of the targets to an arbitrary real at the rate in (7).

The device replacing primitive roots is to pay with **powers on both sides**. First choose ℓ close to `−1/p` at the two target primes. Raising it to a fixed power will absorb any initial delay in lifting `r₁` at ℓ. Then the target exponents can be fixed. Only after that, lift the discrete logarithm of `−1/p` at the target primes to their now-known powers. We give the details to check the circularity risk in these choices.

### 9.1 The initial accuracies

Use

    C=lcm(r₁(r₁−1),r₂(r₂−1)),     a_i=v_{r_i}(p^C−1),    i=1,2.

Choose a sufficiently large prime `ℓ>max(r₁,r₂)` with `ℓp≡−1 mod h`, and

    ℓ≡−1/p mod r_i^{a_i+1}     (i=1,2).

These are reduced classes. For h=4 specify also `ℓp≡3 mod 8`. Set `d=ord_ℓ(p)`, `s=v_ℓ(p^d−1)` as before. Neither `r_i` divides d since `ℓ≢1 mod r_i` by the sizes of `r_i`. We have `(r₁/ℓ)=χ(r₁)=−1` by the same reciprocity calculation as (6), using `ℓ≡−1/p mod 4r₁`.

Take a positive integer `T≡1 mod C r₁r₂` at least `v_ℓ(r₁^{ℓ−1}−1)`, and put `λ=ℓ^T`. This T is **fixed**, odd. Choose the progressions for U,V so that

    U≡(ℓ−1)/2 mod ℓ−1,      r₁^U ≡ −1−λ p mod ℓ^{T+s+1},
    V≡0 mod (ℓ−1)ℓ^{T+s}.

For existence in the first line write `J=v_ℓ(r₁^{ℓ−1}−1)`. Then `r₁^{(ℓ−1)/2}≡−1 mod ℓ^J` by the sign and factorization of the difference of squares. Powers of `r₁^{ℓ−1}` fill all principal units `1 mod ℓ^J` at every higher precision by the odd-prime binomial lifting formula. Thus the line holds in a progression since `T≥J`. In particular `χ(QB₀)=(−1)^U=−χ(−1)`, so `p∤(Q+B₀)`. Also

    H=(Q+B₀)/λ ∈ ℤ,            −H/B₀ ≡ p mod ℓ^{s+1}.           (12)

### 9.2 Lift back at the target primes

There is z such that

    λ^z p ≡ −1 mod QB₀,      z≡1 mod C.                          (13)

Indeed `λ≡−1/p mod r_i^{a_i+1}` since `C r_i|T−1` and `v_{r_i}(p^C−1)=a_i`. Consequently `v_{r_i}(λ^C−1)=a_i`. Solve

    (λ^C)^y≡−1/(pλ) mod r_i^{n_i},         n₁=U,   n₂=V,

independently by lifting: the right side is `1 mod r_i^{a_i+1}` and powers on the left fill the units `1 mod r_i^{a_i}` in that quotient. These impose classes on y modulo powers of the two distinct primes (possibly modulus 1). Combine by CRT and put `z=1+C y`. Thus with `R=ord_{QB₀}(λ)`, z is a unit mod R: every prime divisor of `φ(QB₀)` divides C. Moreover

    gcd(R,dℓ^t) | C   for every t≥1.                             (14)

In fact ℓ is larger than both primes, and d has no factor `r_i`; all other prime powers in R divide `lcm(r₁−1,r₂−1)` by taking the order in each prime-power factor separately. No assumption is made that one of the `r_i−1` is coprime to the other prime.

### 9.3 Use the synchronized construction

In §§6–7 replace `qF,G` by `QF,B₀G`, `ℓ` as the base of X and k by λ, and `q−1` in the initial modulus by `φ(QB₀)`. Explicitly `X=λ p^{j/E}`, `k=λ^E`, with all three prime indices of F,G larger than `QB₀`. By (13), `j≡1 mod φ(QB₀)` and `E≡z mod R` give `X^E≡−1 mod QB₀`. The power E is coprime to `φ(QB₀)` by construction, so `hQB₀|1+X`. Coprimality with the extra labels follows from evaluation at −1, where `F(−1)=ab, G(−1)=c`. Also `p∤(Q+B₀)` as required.

Use the polynomial `W(Y)=(Q F(λY)+B₀ G(λY))/λ`. It is `H+B₀Y mod ℓ`; its unique ℓ-adic root is `−H/B₀ mod λ^{min(a,b)−1}` by (9). Take the prime indices large enough for (12) to give `v≡p mod ℓ^{s+1}`. Hence all `θ_t` in §7 exist with `w=1`. In (10) use `θ_{TE}` and modulus `E dℓ^{TE}`, so `λ^E|Q F(X)+B₀G(X)`. At a step of the induction with `t=v_ℓ(iL)`, require `E>t` as before. The two conditions determining the extra prime factor of E are compatible by (14): modulo the overlap the required E is 1 on each side, since `M₀≡0 mod d`, `θ_t≡1 mod d`, `z≡1 mod C`. The overlap with `iL` in (10) is still exactly `dℓ^t`. This completes the construction; in the last choice of M allow `b(M)≥λ^E` for every row. At h=4 the chosen lift gives `k p^j≡3 mod 8` as T,E,j are odd. No varying-field GRH or Dickson input enters C.

**Scope.** The F1–F4 tests of §8 apply with (12)'s character sign at p in place of `(p/q)=−1`. The fixed input p is never averaged, and the targets can be generated without any initial ES solution. Even a nonresidue choice at an arbitrarily prescribed large first target prime and an exactly sharp dyadic valuation at four have not supplied a fixed exponential rate. Indeed simply requiring the multiplier `λ^E` itself to divide `Q+B₀` instead of using the low-order terms of the two cyclotomic products would lose the construction: `v_ℓ(Q+B₀)=T`. There is no claim of ES at any previously unresolved input.

## 10. Changing the boundary: the two vanishing shares

At a two-pole row we measured the ratio of the two shares bounded away from zero in §6. What if we measure the **direction at a vertex** instead, and even allow switches between the two measurements? Put `j=1+iM`, `P=p^j`, with `i,M` positive integers. The following two charts use positive integers with

    (A,B)=1,   p∤ABk(A+B),   k|A+B,   v=A/B,
    I:   hAB|1+kP,              II:   hAB|P+k.                    (15)

Chart I gives the two-pole rows of §1, with `v=t₁/t₂`. In chart II put `e=(P+k)/(hAB)`, `f=(A+B)/k`, and take

    u=(eAB/P,efB,efA),     t₂/t₃=v,    t₂+t₃=hk/(P+k).

These are one-pole rows with valuations `j,0,0` of the shares. At subpower k the first share tends to h, so v is the direction of approach to that vertex, not the limiting share itself. No relation between the two sets of u's at a common order is required.

**Theorem D.** Take `p≥5` prime and `h=4 or 8`.

* **Supply.** In C one can simultaneously demand rows from **both** charts at **each** order `1+iM` for `1≤i≤N`. For the same fixed target `v₀=Q/B₀` chosen from a dense set of the form (11),

      |v/v₀−1|≤P^{-1/b(M)},     k≤b(M),     max u_l ≤ P^{1+o(1)}

  in both charts, with B's order of quantifiers (§6). One fixed multiplier prime per chart suffices. For h=4 neither mark `1+kP` or `P+k` need be divisible by 8. This still works at the four failures with h=8.
* **Fixed-rate test (conditional on (V) below).** It suffices for E(h,p) that for infinitely many `M→∞` tending to 0 profinitely there be **one** row (15) at each `1+iM`, `1≤i≤17`, with either chart chosen separately at each i, `log k=o(M)`, and for some fixed `δ>0`

      |v_i/v_l−1| ≪ p^{−δM}           (1≤i,l≤17).                 (16)

  The phase holds for each of the 17 orders since M tends to 0 profinitely. A fixed power rate in M is equivalent here to some fixed power rate in each j because `1≤i≤17`. No bound on `v_i` or `1/v_i`, no common limit and no height assumption on u. With **exact equality** instead of (16), no Vojta input is needed. Conversely E(h,p) gives even exact equality by a single ordinary lift, as in `notes/z108/GEOM.md` §2: a prime solution yields (15) at `P=p` in one of the charts, so take `M` divisible by the period of p mod `hAB` and tending to zero profinitely.

In particular the contact test is about **relative** distance on a direction line. Merely requiring exponentially small distances in the share simplex among the one-pole rows would lose the test: D's supplied rows in II are all at distance `P^{−1+o(1)}` from the very same vertex. This pair of results extends the sector of `notes/z109/INVERT.md` §1; we do not claim a reduction in its required number of interior observations.

### 10.1 Simultaneous construction

Run §9 twice with the same `r₁,r₂,C,a_i` of §9.1. Use one multiplier prime `ℓ₊` for I and another `ℓ₋` for II. In the choice of `ℓ₋` replace `−1/p` at the two `r_i` by `−p`, and require `ℓ₋≡−p mod h`. Choose both in the same class mod 8, using `ℓ₊p≡3 mod 8` at h=4. Choose `ℓ₋>ℓ₊` not 1 mod `ℓ₊`, also imposing `ℓ₋≡ℓ₊ mod 2^{1+v₂(ℓ₊−1)}` by Dirichlet. This extra condition is compatible with their common mod-8 class and ensures the periods `ℓ₊−1,ℓ₋−1` have the same 2-adic valuation even in the class 1 mod 8. Both satisfy the same reciprocity sign at `r₁`, since p and its inverse have the same character. Neither `r_i` divides either `ℓ_±−1`. Use separate T, λ, d, s for the two primes.

For II make (12) read `−H/B₀≡1/p mod ℓ₋^{s+1}` by prescribing `r₁^U≡−1−λ/p mod ℓ₋^{T+s+1}`. This is possible by §9.1. The two sets of U conditions are compatible: each requires the residue `(ℓ−1)/2 mod ℓ−1` and a further condition modulo a power of its own ℓ. The two halves agree modulo the gcd of the periods `ℓ₊−1,ℓ₋−1` because the periods have the same 2-adic valuation. Neither prime divides the other's period. Both V conditions are divisibility requirements. This retains progressions and density in (11). The reverse lifts in II use `λ^z≡−p mod QB₀`, `z≡1 mod C`, by the same argument as (13), now with `v_{r_i}(λ^C−1)=v_{r_i}((−p)^C−1)=a_i`.

Apply the progression induction of §7 to all **2N** requirements, including both `dℓ` periods in the initial modulus, the common `φ(QB₀)` and `N!`. For II form `k=λ^E`, `Z=p^{j/E}`, so `P+k=Z^E+λ^E`. Use the integer labels

    A=Q Z^n F(λ/Z),      B=B₀ Z^n G(λ/Z),       n=deg F=deg G.

The exponent conditions give `Z≡−λ mod hQB₀` (use Euler at the odd target and odd exponents at h). Hence the factor `Z+λ` pays for `hQB₀`; the homogeneous factors in A and B divide the remaining product. The coprimality check of §6 works since `Z,λ` are coprime and both homogeneous factors are prime to `Zλ`. Mod p the labels are `Qλ^n,B₀λ^n`. Hensel at `ℓ₋` uses `Y=p^{−j/E}` in §9.3, a unit there: lift the powers of `1/p` instead of p to get `θ_t≡1 mod dℓ₋`. Equation (10) with the §9.3 changes now makes `λ^E|A+B`; `Z^n` is a unit at that prime. The CRT with the current progression works just as before: at the new prime ℓ of either chart, (14) and `θ_t≡1 mod d` are all that was used about the overlap with R. The variable i can occur twice with different E.

In II, `F(λ/Z)/G(λ/Z)=1−λ/Z+O(1/Z²)` as M grows after all these choices. Hence the final choice of M works for both charts. The u bounds in II follow from `v→v₀` and `t₂+t₃=hk/(P+k)`; in I they are as before. For h=4 the sharp bit follows in II from `P+k≡p+ℓ₋≡4 mod 8`. This proves the supply assertion.

### 10.2 Separation on a single axis

Use (V) of `notes/z109/RETURN.md` §2, exactly `GEOM` §3 (4): on smooth projective geometrically integral varieties over ℚ with a reduced SNC divisor D and a big bundle H, off a proper closed subset, `h_{K+D}≤N^{(1)}(D)+ε h_H+O(1)` for every rational ε>0. We use `RETURN` §§2–3's **one-axis** argument, including the classical geometric dependencies there, not the two-axis or Laurent extensions. We spell out the specialization because the directions in (16) can escape every compact subinterval.

For two distinct indices i,l let `W=p^M`, and let `N_i` be the mark `1+p k_i W^i` or `k_i+p W^i` in (15), and similarly at l. Pass to any subsequence with the two charts fixed. The coefficients have log height `o(M)`. At every prime the absolute order of `v_i/v_l` is bounded by the order of `N_i N_l`. Thus the one-axis proof of `RETURN` §3 applies with `W` as axis and `v_i/v_l` as R. Indeed divide each mark by its constant term to put it in `1+cW^i` form, retaining the product of those constants as the base scalar in the integral z of that proof. This does not change horizontal zeros. The absolute heights of the ratios are `O(M)` by divisibility. The blowup at `(W=∞,R=1)` gains `≫M` by (16); no bound on either individual direction in the real embedding is needed.

On an infinite subsequence that proof gives the one-axis cover `W=αT^D` with fixed positive D and `α` of log height `o(M)`. R has divisor supported on the two marks and `T=0,∞` up to scalar on the generic curve. As in `RETURN` §5, normalize the factors to constant 1 and substitute the actual T times a variable X. The normalized marks then read

    1+p^{1+iM} k_i^{±1} X^{iD},           1+p^{1+lM} k_l^{±1} X^{lD}.

Each is irreducible over ℚ eventually: `D|M`, so `1+iM≡1 mod iD` and similarly for l, and the k's are p-units. The p-valuation of any root thus has reduced denominator the full degree. A possible monomial power of T is absent because `ord_p T=M/D+o(M)` but R and the marks are p-units. Absorbing the small scalars, this gives

    v_i/v_l = γ N_i^b N_l^c,     ht(γ)=o(M),

with fixed integers b,c on a further subsequence and absolute log height ht. Also `log gcd(N_i,N_l)=o(M)`: the two polynomials in W have no common root since the two normalized coefficients have p-order 1 but the degrees differ, and their nonzero integral resultant has log size `o(M)`.

It follows that `ht(v_i/N_i^b), ht(v_l N_l^c)=o(M)`. For instance at each prime the absolute order of the first quotient is bounded both by `(1+|b|)ord N_i` and by `|ord γ|+(1+|c|)ord N_l`; sum the minima with logarithmic weights. Since `ht(v_i)≤log N_i`, etc., `|b|,|c|≤1`. Taking real logs gives `ib+lc=0`, hence both exponents vanish because the indices are distinct. A rational of height `o(M)` that close to 1 must equal 1. Applying the argument to any subsequence of unequal pairs proves eventual equality throughout the fixed finite list.

### 10.3 Arithmetic without comparability

Every two-colouring of `1,…,17` has `a,b,a+b,2a+b` in one colour (allow `a=b`). A complete small check is given below. Colour by chart and pass to fixed indices and colour. Orient the common reduced ratio as `A/B`, `A≥B`, write `N=A+B`, and let `x,y,z,w` be the multipliers k at these four indices. All divide N. With `(α,β)=(p,1)` for I and `(1,p)` for II, (15) gives positive integers C,D with

    hAB C=αxy+βz,          hAB D=αxz+βw.                         (17)

For I this follows by multiplying the marks' congruences at a,b and using `P_a P_b=p P_{a+b}` and similarly for a,a+b; for II substitute `P_a≡−x` etc. The next bounds depend only on p,h. We use `(AB,N)=1`. They also apply when `a=b` and `x=y`: no distinctness of these inputs enters (17) or the descent.

**Size observation.** For any relation `hAB C=αxy+βz` with these divisor conditions and `A→∞`, we have `xy≫AB`, `z≪B`. In fact if `xy=o(AB)` on a subsequence, then `z≤N` forces bounded B and C, and `d_z=N/z` bounded as well. On fixing these integers and dividing by A we would get `hBC d_z=β`, impossible by parity. Thus `xy≫AB` by the subsequence criterion.

Write `d_x=N/x`, etc. Reducing the relation after clearing these denominators gives

    A | α B d_z+β d_x d_y,       d_x d_y ≪ A/B.

Indeed multiply by `d_x d_y d_z` and cancel N modulo A. Suppose `z/B→∞`; the first summand is `o(A)`, so `d_x d_y≫A`. Thus B is bounded, `xy≍A`, C bounded. Since `(x,z)` divides `hC` by (17), `z≤hC d_x`; similarly `z≤hC d_y`. Hence `z=O(√A)`. Fix B,C and the bounded positive integer `T=(α B d_z+β d_x d_y)/A`. We have `d_x d_y/A→T/β` as well as `d_x d_y/A→α/(hBC)` from (17). But `hBCT=αβ=p` is impossible. This proves the observation.

Suppose A is unbounded, passing to a subsequence with `A→∞`. Applying the observation twice gives `xz≫AB`, `z≍B`, `x≍A`; thus `d_x` and D are bounded. Also `w≤hD d_x` by `(x,w)|hD`. If B is bounded, fix all of `B,z,w,d_x,D`. The identity `hAB D d_x=α(A+B)z+β d_x w` cannot persist since its constant term on the right is positive. We may therefore take `B→∞`.

Now `z≤hC d_x` gives `C≫B`. But `C d_x d_y≪A/B` by (17) and `xy≫AB`, so `d_y≪A/B²`. Reducing the first identity times `d_x d_y` and the second times `d_x` modulo A gives positive integers

    T₁=(α B²+β z d_x d_y)/A,       T₂=(α B z+β d_x w)/A=hB D d_x−αz.

Thus `A≪B²+A/B`, so `A≍B²` and `d_y,T₁,T₂` are bounded. Fix all of `T₁,T₂,d_x,d_y,D,w`. Then `T₂/T₁=lim z/B=hD d_x/α`. This is impossible since

    0=A(hD d_x T₁−α T₂)=α B T₂+β d_x(hD d_x d_y z−αw)>0

for sufficiently large B. Hence A is bounded without any comparability hypothesis. With the arithmetic data fixed on a subsequence, `M→0` profinitely makes each `P_i≡p mod hAB` eventually. Specialization of (15) at p now gives E(h,p), completing D.

The elementary finite check extends every avoiding binary string by both bits, discarding the newly completed patterns (fix the first bit by colour symmetry):

```
ulimit -v 900000; timeout 12 uv run --offline --no-project python - <<'PY'
L=['0']
for n in range(2,18):
 L=[x+c for x in L for c in '01' if not any((x+c)[a-1]==(x+c)[n-2*a-1]==(x+c)[n-a-1]==c for a in range(1,(n+1)//2))]
assert not L
print('17 ok')
PY
```

**Decision and screens.** The F1–F4 table of §5 still applies to D. F2 is now a simultaneous test of **both** orientations, at identical times and towards the same rational direction. None of A–D is evidence for E(4,p). Switching from an edge to a vertex has not bought a nonzero fixed rate in (16); the construction lets the exponents E in (10) diverge. For a route to existence it would be enough to supply even one direction per index in (16), or to make the two successive additive relations in (17) hold on common labels without an assumed approximation. There is no such supply here.

## 11. Reflecting across a large order — two observations suffice

The next test changes **both** the phase and the charts. Keep `p≥5` prime, `h=4 or 8`. Use (15) at `M+1` in either chart, and at `M−1` in the **other** chart. Thus even when M tends to zero profinitely the second order tends to **−1**, not 1. Put

    (μ,ν)=(1,p) if the first chart (M+1) is II,   (μ,ν)=(p,1) if I.

**Theorem E.** Suppose `L=2^{v₂(M)}→∞` along such pairs. Require **equal** reduced ratios `A/B` within each pair, and `k/l→1` for the two multipliers (at M+1 and M−1 respectively). In orientation `μ=p` assume additionally

    (A+B)²/(AB) = o(L),       |k/l−1|·(A+B)/√(AB) → 0.             (18)

Thus if `A/B` stays in a compact subinterval of `(0,∞)` both orientations need only `k/l→1`. There is **no** shape condition when `μ=1`. Then `E(h,p)` follows. There is no height restriction, no control on gaps between pairs and no odd-prime phase assumption. Conversely, an ordinary lift supplies such pairs with fixed labels, `k=l` and M arbitrarily divisible: take a row of (15) at p, use its chart at M+1, and take M divisible by the period of p mod `hAB`.

**Finite form.** A single pair with equal ratios and `k=l` suffices if `L>16(p+1)(p²+H)`, using H from (19) when positive and zero otherwise. For `μ=1` it is enough to take `L>(p+1)(p⁴+16p²)` independent of the labels.

**Power-close version.** Assuming (V) of §10.2, one may replace equal ratios by `|v₊/v₋−1|≪p^{−δM}` for some fixed `δ>0`, provided `M→0` profinitely and `log k=o(M)`; use the plus ratio in (18). Retain `k/l→1`. This uses neither a common limit nor two observations in the same chart. We impose the multiplier condition separately from directional contact.

### 11.1 The reflected conic and a descent

For equal ratios let `N=A+B, f=N/k, g=N/l`. In the congruence ring modulo `hAB` we have

    μ k ≡ −ν p^{σ M},      μ l ≡ −ν p^{−σ M},

with `σ=1` for `μ=1`, `σ=−1` for `μ=p`. Thus `μ²kl≡ν²`. Equality as integers is impossible by the p-units in (15). If `μ²kl<ν²` then `μ=1` and `hAB<p²`. Both multipliers are bounded, so eventually equal on this subsequence. Now `p^{2M}≡1` and the order is `<p²<L`, so `p^M≡1`. This already gives the ordinary mark.

In the positive case put

    E=(μ²kl−ν²)/(4AB),       H=Efg,
    μ²(A+B)²−ν²fg = 4HAB.                                          (19)

Here E is a positive integer. For `μ=p`, `H≤p²N²/(4AB)=o(L)` by (18); also `f≍g` so `f≪√H≪N/√(AB)` and `|g−f|=f|k/l−1|=o(1)`. Thus eventually `k=l`. For `μ=1` we have **uniform** `H≤p⁴/16`. Indeed `H=1` is immediate. Otherwise on the conic

    (A+B)²−4HAB=p²fg

order the two positive entries so `A≥B`. Replace A by the other root `(4H−2)B−A`. It is less than B, since at A=B the left side minus the right side is negative. The new sum is minus the old one modulo both f and g, so both still divide it. Iterate while positive. A zero entry is impossible: the gcd remains one by the replacement, but the square of the remaining entry would be `p²fg`. At the first opposite signs write the entries as `−r,s` with `r,s>0`. Thus

    (s−r)²+4Efg rs=p²fg,       f,g | s−r.

We have `s≠r` by parity after cancellation. Hence `f,g≤rs≤p²/(4E)`, proving the bound. In particular `k/l=g/f→1` forces equality here. This completes the reduction to `k=l` and `H=o(L)` in both orientations.

### 11.2 Splitting the signs and specializing at 1

Assume for now `k=l` and (19) positive. The argument works whenever

    L > 16(p+1)(p²+H).                                            (20)

Write `X=(μk−ν)/2`, `Y=(μk+ν)/2=X+ν`. Both are positive integers since k is odd. They are coprime by the p-unit condition; X is odd and Y even by the marks mod 4. We have `XY=EAB`. Split by the two coprime factors:

    A=a a',   B=b b',   X=eab,   Y=u a'b',   E=eu,    H=eu f²,

where `a,b` are supported on X and `a',b'` on Y. At every prime q dividing ab the two expressions for `μk mod q` give `p^M≡−1 mod q`. Its order divides `2M` but not M, so `2L | q−1`. Thus **`a,b≡1 mod L`**. This is the only use of odd primes in the phase argument. Also `Y≡e+ν mod L` with `0<e+ν<L`, hence `v₂(Y)<v₂(L)`. Since `p^{σ M}≡1 mod 2L` in the dyadic units, the first mark implies `v₂(hAB)≤v₂(2Y)`, i.e. `h/2|u`.

Use `μ(aa'+bb')=f(eab+u a'b')` and `(A,B)=1`. Then for integers d,c of either sign,

    fu a'=μ b+d a,       fu b'=μ a+c b,       dc=μ²−H.

For instance `a | b'(fu a'−μ b)` and `gcd(a,b')=1`; multiplication gives the last identity. Neither d nor c is zero: `H≥2` because `h/2|u`, and `p∤H` by (19) and `p∤fg`. As `Y−X=ν`,

    ν f²u = (μ b+d a)(μ a+c b)−H ab.

This also holds for `a=b=1`: the difference after substitution is divisible by L and its absolute value is at most `(2μ+2)|dc|+νH<L` by (20). Consequently

    (μ+d)(μ+c)=f²u(e+ν),       μ(2μ+d+c)=f²u(2e+ν).

Both factors on the left of the first identity are positive by their sum. Moreover `k₀=(2e+ν)/μ` is integral by `p∤H`. The positive rationals `(μ+d)/(fu),(μ+c)/(fu)` have sum `fk₀` and product `(e+ν)/u`. Write them as `R/t,S/t` with the **same reduced denominator** t, possible by the integral sum. Then `t²|u` by the product, and t is odd: both numerators before reduction are multiples of `gcd(fu,L)` by the formulas for `a',b'`, and `fu≤H<L`. Therefore

    k₀ | R+S,        μ k₀+ν=2(e+ν)=(2u/t²)RS,        h | 2u/t².

This pays the ordinary mark. No primitivity or p-unit check on the new labels is necessary: substituting them in the expressions for u-coordinates of §1 or §10 at `P=p`, then multiplying the three coordinates by p, gives positive integer denominators for `h/p`.

**Which orientation could give new input?** For `μ=1` the positive branch is actually impossible under (20): `dc=1−H<0` makes `(1+d)(1+c)≤0`, contradicting `f²u(e+p)>0`. Thus above the uniform cutoff in the finite form, the equal-multiplier `μ=1` pair already has `k<p`, `hAB<p²` and `hAB|p+k` on the **original labels**. Only `μ=p` leaves room for a different source of deep matches.

### 11.3 Power contact

For the conditional version apply §10.2 with axis `p^M` and two linear marks. The normalized marks at specialization, after the substitution there, are `1+C₊ X^D,1+C₋ X^D`, where `C₊=p^{M+1}k^{±1}` and `C₋=p^{M−1}l^{∓1}`, with positive sign on k for chart I at M+1. Both are irreducible since `gcd(M±1,D)=1` eventually. They come from different linear polynomials on the axis since the normalized coefficients there have p-orders `1,−1`. Thus the same small-resultant and height argument, writing `N₊,N₋` for the actual marks (15), gives

    v₊/v₋=γ N₊^b N₋^c,    ht(γ)=o(M),    |b|,|c|≤1,    b+c=0.

Here the last equality is all the real log comparison gives because **the degrees coincide**. But `N₊/N₋=ρ(1+O(p^{−M+o(M)}))` where `ρ=p² k` for `μ=p` and `ρ=p²/l` for `μ=1`. So `γρ^b=1` exactly by relative contact and small rational height. Since γ is a p-unit and `ord_p ρ=2`, necessarily `b=0`. This gives the required equality.

**Scope.** The controls of §5 apply to E with the same prime and numerator restrictions. At F2 even exact matches with equal multipliers can occur without deep phases: at `h=8,p=241,M=24,A=357,B=11,k=l=23`, (15) holds in I at 25 and II at 23. Replay by `gcd(357,11)=1`, `357+11=16·23`, and reducing `1+23·241^25` and `241^23+23` mod `8·357·11` by repeated squaring; §5 checks the actual failure. The example repeats by adding any period modulo `8AB` to M, not with unbounded dyadic valuation. F1 supplies no prime-base conclusion for squares, F3 no composite-base one, F4 no restricted-line supply. The pair is an existence **target**, not supplied by §§6–10. We do not know how to force simultaneous multiplier and directional contact across such a reflection.

## 12. How tall a new reflection must be

**Theorem F.** In an exact sequence as in E, restrict to pairs where `hAB∤μk+ν` (the plus row does not specialize **on its own labels**). If infinitely many, eventually `μ=p`, `k=l` and

    L=2^{v₂(M)} ≪_{p,h} log k = o(M).                              (21)

In particular the odd part of M must tend to infinity. The screens in §11 apply unchanged. This is a restriction on where to seek a new source, not a way to rule out ordinary solutions or to construct such pairs.

**Freezing even for escaping shapes.** Use §§11.1–2. In the output put `j=tf`, `v=2u/(ht²)` and order `R≤S`. Then

    (hvjR−p)S=pR+j.

Thus `hvjR≤2p+j`, so `v,j,R` are bounded and S is determined. This bounds `k₀,e,t,f,u,H,c,d` as well. Hence we can fix them all on subsequences; no extra compactness assumption on `A/B` is needed. We have `ab|p^M+1` by the first mark and `pk≡1 mod ab`. If `a=b=1` then `1+pk=2uAB` is already paid, so this case is excluded.

**An actual unit, not just a bounded denominator.** Write `P=pd, Q=dc, J=pc`, `Δ=Q²−PJ=H(H−p²)≠0`. The conic identity and its specialization read

    P a²+2Q ab+J b²=P+2Q+J=f²u.

In the quadratic algebra with `z²=Δ` (including the split case), form the norm-one element

    U = (P a+(Q+z)b)/(P+Q+z)
      = ((P+Q)a+(J+Q)b+(b−a)z)/(f²u).

Its scalar part `b+d(p+c)(a−b)/(f²u)` is integral: `p+c,p+d` are multiples of `fu/t`, as is `b−a` by `p b+d a=fu a'` and `p∤fu`. Now use `t²|u`. Thus U is an algebraic integer unit, by its quadratic equation. Also `f²u(U−1)∈L ℤ[z]` by `a,b≡1 mod L`. Bounded U and conjugate would bound a,b, forcing `a=b=1` eventually. This already excludes the imaginary and split cases (in the split case both coordinates are rational integer units).

In the real quadratic case use the classical unit theorem: on subsequences `U=±ε^n`, with ε a fixed norm-one unit, choosing the embedding with `ε>1`, `n→+∞` (invert the generator or conjugate as necessary). Then `n≫L`: indeed `U²≡1 mod (L/2^w)` in the ring of integers for `w=v₂(f²u)` and large L. Take r the order of `ε²` modulo 4. We have `r|n`; if `ε^{2r}−1` is divisible by exactly `2^s` in that ring, `s≥2`, the exact power for `ε^{2n}−1` is `2^{s+v₂(n/r)}` by binomial expansion, proving the bound. Solving for a,b from U and its conjugate writes each as `λ ε^n+λ' ε^{−n}` with nonzero conjugate coefficients, fixed after selecting the sign (the two linear forms are independent since `P≠0`). Hence `log k≍n` by `pk=2eab+1`, proving the lower bound. Also `n≪M` by `ab|p^M+1`.

**Upper bound.** Here are details to avoid needing any uniform gcd conjecture. If `n≫M` on a subsequence, take `X=ε^n, Y=p^M`, and `W=(Y+1)/a` integral. At the chosen real place expand

    W = (Y+1) Σ_{i=0}^D λ^{−1}(−λ'/λ)^i X^{−1−2i} + O(p^{−3M})

with a sufficiently large **fixed** D, using the coefficients for a. Apply the number-field Subspace Theorem to the vector of W and the distinct monomials displayed after distributing `Y+1`, taking the two real places and places over p. Use coordinate forms except at this real place, where the W form is replaced by the difference above. The vector is S-integral, the monomials S-units, and its log height is `O(M)`. With product-formula normalization the product of all form values in absolute value is `O((p^{−3M}(Y+1))^{1/2})`: the other W factors cost at most `(Y+1)^{1/2}` by integrality. Thus an infinite subsequence lies in a fixed proper linear subspace.

A resulting nonzero linear relation would yield a **nonzero** Laurent polynomial vanishing at these `(X,Y)`, after clearing `λX+λ'/X` if W occurs: that factor does not divide `Y+1`. But by the S-unit theorem an infinite subsequence of such zeros has a fixed ratio between two distinct monomials (take a fixed minimal vanishing subsum and divide by one term). This is impossible: a nonzero Y exponent in the ratio has unbounded valuation at p, and a pure nonconstant X power is unbounded or tends to zero. This proves (21).
