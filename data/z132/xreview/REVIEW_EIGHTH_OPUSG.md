# REVIEW_EIGHTH_OPUSG — hostile cross-lab review of z132 EIGHTH §5 at `aaa59e166`

Reviewer: Claude Opus (side agent z132-reighthg), reviewing Astra-authored work. Internal review only, not refereed.
Object: `git show aaa59e166:notes/z132/EIGHTH.md`. The diff `e94b6bc05..aaa59e166` touches only `notes/z132/EIGHTH.md`
for this lane (new §5, a second §0 Result, a Label line, and Triage NULL→BARRIER-SCOPED). It adds no scripts or data.

**Verdict: ACCEPT-WITH-FIXES** (all fixes are form/precision; no mathematical gap found in §5).
**Triage:** BARRIER-SCOPED (retaining one denominator; exceptional set of density zero, not "all p"). STATUS delta: none — agreed.
No CLAIMED proof of ES; no major flaw.

## 1. Coverage
* **By hand, line by line:** all of §5: setup (8), shift-price identity, unpaid condition, the reduction (the two-unit-fraction
  criterion, the forced p-orientation, R′, k′, the actual denominator), R′=R, the larger-R′ identity and its count, all
  smaller-R′ identities ((h²G−B)J=4dMB², hGJ=B(dY−M), J(hGL−YB)=(2MB)², J|4d²B², J|[h(dY−M)]², h(dY−M)=J+4dMB),
  the three counts (10), the Rankin step, the DK<h branch, both min-combinations, the sum over pairs, and the exponents in (9).
* **§1 only as a consistency check:** §5 at (h,v)=(5,1) reproduces §1's L, J₀, V, the counts DHR, DK+R, R(K+H/D) and P^{5/6}.
  I did not re-audit §1 against FIVE (2) beyond reading FIVE (2) at `df7bb0aa9`; it matches. §§2–4 (unchanged in this diff)
  are **not** reviewed.
* **Replay** (scratch `mktemp -d`, uv + sympy, `ulimit -v 2000000`, 14 s, one process; script in §5 below): all primes
  13≤p<1200 with p≡1 mod 4, all k<p with k≡3 mod 4, all G|x, roots u≤2k of k|p+4Gu² (truncated, so not every lift), and
  hv≤400. Result: 41,655 starts, 40,081 unpaid, **4,577 retaining completions (all two-term splits of n/(pC))**; every
  identity, integrality, sign and divisibility asserted in §5 held (0 failures). R′=R never occurs on unpaid starts.
  The cases split as 29 with R′>R, 1,241 with R′<R and M>0, and 3,307 with M≤0 (k′≤v/h). So both exceptional branches
  are genuinely populated at small p and are not empty by accident.
  Hand-checked example of the larger branch: p=41, k=3, G=d=1, y=5, v=11, h=12, C=12, n=47, t=1, r=6, k′=7. Here
  4/41=1/12+1/82+1/492 retains pC=492 at k′=7>v/h, so the exceptional set is nonempty.
* **Not checked:** the asymptotic size of the exceptional set (no numerical test can do that); Type I; §§2–4; priority.

## 2. Rederivation of the reduction (agree)
* (8) is ISLAND (1) Type II with F=G, a=d, z=y, c=h. The identities 4/p−1/x=k/(pGdv)=(v+dY)/(pGdvh), hp+v=d(4hGv−Y)
  and (y,h)=1 (via (y,v)=1) are correct.
* We have **p∤C, p∤dY**: d≤x<p, h≤Z<p, and y<√(2hP)<p. n/(pC) is reduced: (n,C)=1, and p|n would force p|dY via
  nv=hp+dY. The criterion is: if 1/X+1/W=n/N is reduced, g=(X,W) and X=gX₁, W=gW₁, then X₁W₁|N, n|X₁+W₁ and
  X=N(X₁+W₁)/(nW₁). Exactly one of the coprime pair carries p, since otherwise X₁+W₁≤C+1<4C−1. This holds for **every**
  C≥1, both orientations (p in X₁ or in W₁) are covered by naming the p-part pt, and no unhandled denominator remains.
* n|p+4R′ via 4C≡1 and (t,n)=1. k′≡3 mod 4 uses p≡1 mod 4, which is implicit: k≡3 mod 4 with 4|p+k forces it.
  The actual denominator is X=(Cp+R′)/n=Ck′−R′=(p+k′)/4, which I checked.
* **R′=R**: C²/R′=h²G/Y must be integral, so Y|G, i.e. paid. Correct.
* **R′>R**: hr−dYt=in with i>0. The identity (h−4if)C=f(dYt−i), if<h, d|if (reduce mod d using C=hGd) and h≠4if
  (otherwise r=4Gd²Yt divides hGd, so y|h) are all correct. The count is h·P^{o(1)} tuples, then y≤√(2hP), then C, G and p.
  Summing over hv≤Z gives Z^{5/2}√P. Correct. Note that for h=1 the branch is empty, and FIVE kills it outright at h=5.
* **R′<R, M>0**: A, M, R′=GdM+A and B=h²GA/R′ are integral via 4hR′≡−M (mod d) and d|C. All derived relations check.
  J>0 because dY−M=4hA>0, and L=(J+hM)/d>0.
* **Counts:** (1) d,M,y, then J|[h(dY−M)]², then B, G, p. (2) b=dB, d|b, J|4b², and hdy²≡J mod 4b+h.
  The coprimality (q,hdJ)=1 does follow from (q,2h)=1, since any common prime would divide b and hence h. The number of
  b per s is O(DK/s), at most gcd(4,s) classes. The 2h-supported s up to P^{O(1)} number P^{o(1)} by Rankin; the
  ω^{1−η}=o(log P) step is fine. The naive bound (log X)^{ω(2h)} would **not** suffice, so Rankin is needed here.
  DK<h gives hR₀≤h^{3/2}√P. (3) Y<4hGv⇒J<4vBd⇒L≪vK+hH/D, then factor hY−L and (2MB)².
* **Combinations:** for D≤R₀, √(h)DR₀^{3/2}+R₀ with DR₀^{3/2}=(DR₀²)^{5/6}(D/R₀)^{1/6}. For D≥R₀,
  √(hv)√D R₀²+hR₀H/D, with hR₀H/D≤hH≤h²R₀²≪h²(hP)^{2/3} (from R₀³≪hP). Per pair this is
  √(hv)h^{5/6}P^{5/6}+h^{8/3}P^{2/3}+h^{3/2}√P. Summing crudely over the Z·P^{o(1)} pairs gives (9). At Z=P^{.06} the
  exponents are 73/75, 133/150 and 13/20 (computed exactly). Dyadic boxes cost O(log⁴P). **(9) is correct.**
* The corollary "none if v<3h" holds since k′≥3. It is consistent with the replay: every M≤0 case had v≥3h.

## 3. Challenges considered and dismissed
* *Small quotient h:* nothing special. h=1 kills the larger branch; h even only adds 2-powers to s.
* *Composite d, non-squarefree y, G not prime:* none of these is used.
* *Does B≥1 and M≥1 hold in the boxes?* Yes. *Are the divisor bounds on numbers of size P^{O(1)}?* Yes, with Z<P.
* *Vacuity:* unpaid Type II starts with hv≤Z are plentiful (40k at p<1200), so the theorem is not vacuous. It asserts no
  existence, though.
* *Type I:* the same set-up gives nv=p(h+dY), so n/(pC) is not reduced. The argument does not transfer, and the note
  correctly excludes Type I.

## 4. Required fixes (by location)
1. **§0 Label / §1, FIVE link:** `notes/z132/FIVE.md` **does not exist in the tree at `aaa59e166`**. `df7bb0aa9` is
   on `side-agent/z132-five` and is not an ancestor, so the [FIVE](FIVE.md) links are dangling on this branch. Either
   merge FIVE first or say that the link is to another branch's commit. §5 is self-contained and unaffected.
2. **§5 setup:** state that p≡1 mod 4 (it is forced by k≡3 mod 4; for p≡3 mod 4 the theorem is vacuous). The claim k′≡3
   mod 4 in the reduction uses it.
3. **§5 Reduction:** replace "C grows since C=hx/v" with "C+1<4C−1 for every C≥1". The growth is irrelevant.
   Spell out "by size" as d≤x<p, h<p and y<√(2hP)<p.
4. **§0 screens:** the F1–F4 table covers only §1–4. Add a §5 line, at least F1/F3: primality of p is used to force
   exactly one p-carrying factor, there is no claim at odd squares or at 4545, and there is no claim about a prescribed p.
5. **§0 Result (§5) wording:** say "for all but P^{73/75+o(1)} primes per dyad (a density-zero exceptional set; nonempty,
   e.g. p=41)", so that it is not read as a statement at every p. Optionally, note that any Z≤P^θ with θ<1/14 gives a
   nontrivial bound. The choice .06 is arbitrary.
6. **Minor prose:** in the last §5 paragraph, "Indeed the DK<h cost…" should start "In the DK<h case the cost…". The
   title still advertises only the inverse-five problem; consider "…, and low-price Type II retention".

## 5. Replay script (verbatim; run `uv run --offline --no-project --with sympy python replay.py 1200 400`)
```python
import math,sys
from sympy import primerange, divisors
from math import gcd, isqrt
HV=int(sys.argv[2])
stats=dict(starts=0,unpaid=0,sols=0,eq=0,larger=0,smaller_M=0,smaller_ok=0,fail=0)
fails=[]
def chk(c,msg):
    if not c:
        stats['fail']+=1
        if len(fails)<20: fails.append(msg)
for p in primerange(13, int(sys.argv[1])):
    if p%4!=1: continue
    for k in range(3,p,4):
        x=(p+k)//4
        for G in divisors(x):
            for u in range(1,2*k+1):
                if (p+4*G*u*u)%k: continue
                d=gcd(u,x//G); y=u//d; v=x//(G*d); Y=y*y
                assert (v+d*Y)%k==0
                h=(v+d*Y)//k
                if h*v>HV: continue
                stats['starts']+=1
                if (p*G*v*h)%Y==0: continue
                stats['unpaid']+=1
                C=h*G*d; n=4*C-1; R=G*d*d*Y
                chk(gcd(y,h)==1 and n*v==h*p+d*Y and n*k==p+4*R,('base',p,k,G,u))
                # enumerate all two-term splits of n/(pC) with coprime e1 e2 | pC
                N=p*C
                for e1 in divisors(N):
                    for e2 in divisors(N//e1):
                        if e1>e2 or gcd(e1,e2)!=1 or (e1+e2)%n: continue
                        stats['sols']+=1
                        chk((e1%p==0)!=(e2%p==0),('nop',p,k))
                        pt,r=(e1,e2) if e1%p==0 else (e2,e1)
                        t=pt//p
                        Rp=C*r//t; chk(C*r%t==0 and C*C%Rp==0,('Rp',))
                        kp=(p+4*Rp)//n; chk((p+4*Rp)%n==0 and kp%4==3,('kp',))
                        X=C*(pt+r)//(t*n); chk(C*(pt+r)%(t*n)==0 and 4*X==p+kp,('X',))
                        if Rp==R: stats['eq']+=1; chk(False,('eq',p,k)); continue
                        if Rp>R:
                            stats['larger']+=1
                            if stats['larger']<=3: print('LARGER',dict(p=p,k=k,G=G,d=d,y=y,v=v,h=h,C=C,t=t,r=r,kp=kp))
                            i,rem=divmod(h*r-d*Y*t,n); f=C//r
                            chk(rem==0 and i>0 and f%t==0 and (h-4*i*f)*C==f*(d*Y*t-i) and i*f<h and (i*f)%d==0 and h!=4*i*f,('L',p,k,G,u,e1,e2))
                            continue
                        M=h*kp-v
                        if M<=0: stats['smaller_ok']+=1; continue
                        stats['smaller_M']+=1
                        if stats['smaller_M']<=2: print('SMALLER',dict(p=p,k=k,G=G,d=d,y=y,v=v,h=h,kp=kp))
                        A=(k-kp)//4
                        chk((k-kp)%4==0 and A*n==R-Rp and M==d*Y-4*h*A and Rp==G*d*M+A,('S1',))
                        chk((h*h*G*A)%Rp==0,('Bint',p,k,G,u))
                        B=h*h*G*A//Rp
                        chk(d*(h*h*G-B)%M==0,('Mdiv',))
                        L=h*Y-4*M*B; J=d*L-h*M
                        chk(L>0 and J>0 and h*G*J==B*(d*Y-M) and J*(h*G*L-Y*B)==(2*M*B)**2 and (4*d*d*B*B)%J==0 and (h*(d*Y-M))**2%J==0,('S2',p,k,G,u))
                        chk(Y<4*h*G*v and J<4*v*B*d and h*(d*Y-M)==J+4*d*M*B,('S3',))
print(stats); print(fails)
```
