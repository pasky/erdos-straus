## §0

Result A: At every fixed prime p≥7 one can synchronize actual two-pole rows at 1+M, 1+2M, 1+4M, with bounded height multipliers and all three ratio determinants of absolute value **one**, including at 8/131 and 8/241.  Label: CONDITIONAL on Dickson's conjecture for twelve affine forms in one variable; the finite examples in §5 are elementary.
Result B–C: At **every prime p≥5**, h=4 or 8, including all four failures 8/11, 8/17, 8/131, 8/241, one can synchronize every `1+iM` for an unbounded initial range of i at **any** prescribed loss `p^{−(1+iM)/b(M)}`, `b(M)→∞`, to any one of a dense set of rational open-edge points. Label: PROVED rel. Dirichlet and the three-prime pattern in §6 (Green–Tao–Ziegler suffices). The extra prime-target variant of §8 at general p≥7 is CONDITIONAL.
Scope: A and B are separate constructions. Not the fixed exponential rate of `notes/z109/INVERT.md` §1, not existence of equal ratios and not ES.
Review: cross-model report `data/z110/xreview/REVIEW_CONTACT.md` (coverage per report; pending).
Triage: METHOD-CX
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

**Theorem C (PROVED rel. the classical prime inputs of §6).** Fix a prime `p≥5`, `h∈{4,8}`. Choose **any** two distinct primes `r₁,r₂>p+1` with `χ(r₁)=−1`. There is a prime ℓ and there are two progressions of positive integers U,V, each of positive step, such that (7) holds with target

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
