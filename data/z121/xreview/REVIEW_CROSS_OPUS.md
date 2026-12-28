# Hostile cross-lab review of z121 CROSS (Opus 5.5 audit of Astra work)

Target: `notes/z121/CROSS.md` at author pin `4753c238e` (2026-12-28 02:35 +0100), diff `11bdbc0f9..4753c238e`
(that note only; the lane has no scripts or data). Reviewer: Opus side-agent `z121-rcross`, 2026-12-28. Ordinary ES.

## Verdict: ACCEPT-WITH-FIXES (minor; no mathematical error found)

The theorem holds as scoped (PROVED, elementary + Dirichlet + Siegel–Walfisz + divisor bound). It is a **METHOD-CX**:
from MIRROR §18's odd-Z determinant-two trial alone, ignoring minimality, transport to H-windows at the six labels
r,s,Z,q,v,u fails for density-one sets of primes in explicit progressions, and the inverse label u exits exactly when
s | p−2. No claim about ES, about minimal trials, or about a prescribed prime. Every adverse prime has a Type II solution at k=f.
Triage METHOD-CX and STATUS delta none are right; no major claim, nothing to flag.

## What I checked by hand (every deduction in §§1–4)

* **§1 transfer.** u=sv−D follows from rs=Dq+1. At D=2, u≡3 (4) and s|p−2 give 4s | p+u (s is odd).
  The identity 4Lsq=pq+uq=p(q+s)+1 holds, and 1/(Ls)+1/(Lq)+1/(pLsq)=4/p is Type I at Ls=X_u.
* **§2 family.** With r=8m+5, Z=16m²+28m+11≡3 (4), q≡6 (8) and rs=2q+1, so D=2. (r,Z)=1, and (r,Z+1),(s,Z+1) divide 3,
  with 3∤s. Z is prime to Mf because 4Z≡−1 mod r. The CRT system is compatible mod 2, so (2) is one reduced class mod MfZ.
  Reciprocity chain: (q/p)=(Z/p)=(p/Z)=(−r/Z)=−(r/Z)=−(Z/r)=−(−1/r)=−1. The residues are least.
  v≡1, u≡3 (4). f | X_f+1 gives the Type II solution. The p≡9 (16) refinement: q≡r+1 (16), v≡5, u≡3 (8), L odd.
* **Face criteria.** The faces match z86 PAYMENT §2. k is prime to each budget because k<p.
  The opposite-divisor test with general divisors is equivalent to the coprime test with product dividing (divide by the gcd; lcm divides the budget).
  A+pB≡0 on the additive face is equivalent to 4B²D≡−1 because p≡4X mod k.
* **§3 short labels.** The gcd bounds use the reductions 4Z≡h(h±4)−1, and k≠r,s,q by residue mod 4. Estimate (3): the larger variable is
  at least T^{1/3} in T^{o(1)} classes, then the harmonic sum. The relations at k=Z use −r²≡4r−1 mod Z.
  Y_k is fixed mod kZ with g_Y=(k−s,Z) because rs≡1 mod Z. Static face at k=Z: rB=A+jZ, 4A<r, 4A−j=r(4B−js), so B=As and
  s | Z+1, impossible. Totals: O(H)·(N/Z)H⁴T^{−1/3+o(1)}log²N = o(N/(Z log N)), since log N=H=T^{1/100}.
  CRT with mod-k classes loses at most (k,MfZ) ≤ Mf·g, absorbed in ≪_{M,f}.
* **§4 long labels.**
  * Additive II: comparing p-coefficients forces q=α(4DeA−1), which is impossible by parity.
  * Additive I: (A,B)=1, 4DAB=pe+1, CB=pt+qc and e | 4Dt²+(q+α)². So t=0, (A,B)=(α,q), c=C | α+q, and only k=u, c=1, s | X_u ⇔ p≡2 (s) survive.
  * Static: the non-equality cases give parity contradictions. In the equality case A=C/g₀ ≫ q/H, so the cost is O((N/Z)H²/q) per h.
  * Inverse: I verified j=4DeB−p, identity (4), non-vanishing of its RHS (the q/j≡1 mod j contradiction), De² ≪ p²/(kj) and
    g(A−B)²=lk²+Ck−α. With U²−4glV²=J, there are O(1+J) points per (D,e).
  * The stated N^{5/6+o(1)} is valid but loose: the honest total is N^{2/3+o(1)}, because l=0 occurs for only τ(q) pairs (D,e).
* **Prior art and scope.** This is consistent with MIRROR §18: that branch and example p=193, q=22, r=5, s=9 are r=5 of this family.
  DRIFT §7 explicitly left this D=2 transfer open, and CROSS does not contradict DRIFT §§7–8. The CUTS §11.1 debt is acknowledged.
  F1–F4 are adequate: the construction uses a nontrivial character, pays for 4 only, uses primes only, and asserts no restricted hit.

## Independently replayed (uv, sympy, `ulimit -v 1000000`, one process; all passed)

1. Family identities and gcd claims for all r≡5 (8), r<4000. Short-label gcd bounds for r<20000, |h|≤40.
2. Static face at k=Z never hits, by exhaustive divisor-pair check, for 375 values of r (r<3000).
3. The real family M=840, f=11, r∈{8085,17325,26565}: 20 primes each in (2). Checked the trial, D=2, (q/p)=−1, least residues,
   v,u mod 4, the Type II hit at k=f, and the p≡9 (16) claims. Under extra CRT p≡2 (s): the §1 identity, the Fraction check
   4/p=…, and an actual additive hit at X_u.
4. Long labels, all three faces by full factorisation, at r=5,13,21,29, p~10⁹–10¹¹ (750 primes, |h|≤24).
   * The additive face hit **iff** k=u and s|p−2: 86/86 hits, 0 exceptions.
   * The inverse face had 0 hits.
   * The static face had 16 hits, **all** in the equality case αA=CB (B=1, A=C=r+qh, h>0) that §4 counts. None contradicted the note.

Script (replay of item 4, core):
```
from math import gcd; from sympy import factorint, isprime
def divs(n):
    ds=[1]
    for pr,e in factorint(n).items(): ds=[d*pr**i for d in ds for i in range(e+1)]
    return ds
def hit(k,N):  # k/N = 1/a+1/b  iff  d1+d2 ≡ 0 (k) for some d1,d2 | N
    R={d%k for d in divs(N)}; return any((-d)%k in R for d in R)
for r,n,H,st in [(5,300,24,10**9),(13,200,24,10**10)]:
    s=r+4; Z=(r*s-1)//4; q=2*Z; m=8*Z
    p=st-st%m+next(x for x in range(1,8*q) if x%8==1 and x%q==(-r)%q); c=0
    while c<n:
        p+=m
        if not isprime(p): continue
        c+=1; v=(p+r)//q; u=(p*s+1)//q
        for b,hm in ((v,2),(u,0)):
            for h in range(-H,H+1):
                if h%4!=hm: continue
                k=b+h; X=(p+k)//4
                assert hit(k,p*X)==(k==u and (p-2)%s==0)
```

**Not checked independently:** the asymptotic short-label regime. It is unreachable numerically, since N=exp(T^{1/100}),
so §3 rests on the hand audit above. I did not check Siegel–Walfisz, which is classical, or an exhaustive global ES search
for the constructed primes, which is not needed because the claim is about windows only.

## Required fixes (all minor, form)

1. **§2 Theorem, quantifiers.** "sufficiently large … a proportion tending to one" mixes quantifiers. State it as:
   for fixed M,f, as r→∞ through admissible r, the proportion of primes in (2) in (N,2N] with a hit tends to 0.
   Equivalently: for every ε>0 and r≥r₀(ε,M,f), at most ε. Also note that the constant is ineffective (SW).
2. **§4 Inverse.** Either say that N^{5/6+o(1)} is a generous bound, or give N^{2/3+o(1)}: l=0 needs αDe²=q, which has τ(q)
   pairs. As written the 5/6 is unexplained.
3. **§0 / §5, replayability.** The lane ships no script. Add the minimal instance (r=5, p=193 from MIRROR §18) and a short
   replay of the deterministic §4 claims, for example the script above. Otherwise say explicitly that the note contains no finite claim.
4. **Name clash.** `notes/z85/CROSS.md` already exists, and FRONTIER/WAVES cite it as "CROSS". At export, always cite
   `notes/z121/CROSS.md` by full path.

Optional wording: in §1, "In the scale separation of §2 …" could say "for p ≫ T^{O(1)}, as in §2"; there the divisibility
is necessary **and** sufficient for a solution with denominator X_u. In §3, "at r=±h or s=±h" means the residue of r (resp. s)
modulo the gcd candidate. Say so.

## Proposed export

FRONTIER §6, one line (METHOD-CX): "MIRROR §18 odd-Z D=2 trial: transport to H-windows at r,s,Z,q,v,u fails on density-one
subsets of explicit progressions (all three faces, every factorization). The only exact exit is Type I at X_u iff s|p−2. The
adverse primes are ES-soluble (Type II at k=f). Minimality is unused, and a descent must exploit it (`notes/z121/CROSS.md`, PROVED,
Opus xreview)." STATUS: none. WAVES: one line.
