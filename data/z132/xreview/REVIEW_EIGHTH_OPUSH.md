# Hostile cross-lab review: EIGHTH §5 (z132, `aaa59e166`)

Reviewer: Claude Opus (cross-lab, Astra-authored note). Read `git show aaa59e166:notes/z132/EIGHTH.md` and
`git diff e94b6bc05..aaa59e166`. In lane-note/scripts/data terms the diff only touches `notes/z132/EIGHTH.md`
(§0 Result/Label/Triage, new §5); there are no new scripts or data. Context checked: EIGHTH §1 (the template),
ISLAND (1) and §2 (split criterion), FORCE §1 (shift price).

**Verdict: ACCEPT-WITH-FIXES.** I re-derived the §5 theorem line by line and found no mathematical error. The proof is
complete up to omitted routine derivations, which I supply below. The fixes are about exposition and screens.
**Triage:** BARRIER-SCOPED (I agree). STATUS delta: none (I agree). This is not a CLAIMED proof of anything about ES.

## 1. What is claimed (§0, §5)
Take any prime `P<p≤2P` and any Type II start (8): `x=Gdv=(p+k)/4`, `kh=v+dY`, `Y=y²`, `(y,v)=1`, `0<k<p`,
`k≡3 (4)`, unpaid (`Y∤pGvh`), with price `1≤hv≤Z≤P^.06`. Outside at most (9) primes, every integral ES solution
containing `pC` (`C=hGd`) also contains `x′=(p+k′)/4` with `0<k′≤v/h`. So nothing exists when `v<3h`, for example at
full credit `v=1`. The bound is unconditional, uniform over all starts at once, and has no debt cutoff.

## 2. Line-by-line verification (by hand)
* **(8)**: `4/p−1/x=k/(pGdv)`, and multiplying by `pGdvh` gives `kh=v+dY`. Shift price: `hp=4hGdv−hk=4hGdv−v−dY`,
  so `hp+v=d(4hGv−Y)` ✓. Unpaid means `y>1` ✓. `(y,h)=1`: a common prime would divide v ✓.
* **Reduction.** `dY<kh<hp` ✓. `p∤C`: `G,d≤x<p` and `h≤Z<p` ✓. `p∤dY`: `p|y` would force `dY≥p²>hp` ✓.
  `nv=4Cv−v=h(p+k)−v=hp+dY` ✓, `nk=4Gd(v+dY)−k=p+4Gd²Y` ✓. Hence `p∤n` and `n/(pC)` is reduced ✓.
  Split criterion (standard: `X=ga, W=gb`, `(a,b)=1` ⇒ `ab|N`, `h|a+b`) ✓. If p is in neither factor, `r+t≤C+1<n`.
  This holds for every `C≥1`; the parenthetical "(C grows since C=hx/v)" is irrelevant. Then `rt|C` and
  `R′=Cr/t∈ℤ`; `C²/R′=t·(C/r)∈ℤ` ✓. `t(p+4R′)=pt+4Cr≡pt+r≡0 (n)` and `(t,n)=1` ✓. `k′≡3 (4)` because
  `p≡1 (4)`, which is implicit since starts exist only then. Denominator: `C(pt+r)/(tn)=(Cp+R′)/n=Ck′−R′`, and
  `4(Ck′−R′)=p+k′` ✓. `R′=R` ⇒ `hr=dYt` ⇒ `Yt²|h²G` (from `rt|hGd`) ⇒ `Y|G`, contradicting unpaid ✓.
* **Larger R′.** `h(pt+r)≡0` and `hp≡−dY (n)` give `hr−dYt=in`, with `i>0` ⇔ `R′>R` ✓. Multiplying by `f=C/r`
  gives `(h−4if)C=f(dYt−i)` ✓. `ifn<hrf=hC` ⇒ `if<h` ✓. `d|if` since `d|C` ✓. If `h=4if` then `i=dYt` and
  `h=4dYtf`, so `y|h`, contradicting `(y,h)=1`, `y>1` ✓. Count per `(h,v)`: `Σ_{m<h}τ(m)·P^{o(1)}` choices of
  `(i,f,t,d)` and `≤√(2hP)` choices of y, which fix C, `G=C/(hd)` and `p=4Gdv−(v+dY)/h` ✓. Summing
  `Σ_{hv≤Z}h^{3/2}√P≤√P·Z·Σ_{h≤Z}h^{1/2}≪√P Z^{5/2}` ✓.
* **Smaller R′, `M≤0`**: this is exactly `k′≤v/h` ✓. For `M>0`: `A=(k−k′)/4=(R−R′)/n>0` ✓,
  `M=hk′−v=dY−4hA` ✓, `R′=R−nA=GdM+A` ✓. `B=h²GA/R′=h²G−(M/d)(C²/R′)` (use `C²/d=h²G²d`) ✓. Integrality:
  `M≡−4hA≡−4hR′ (d)`, so `M·C²/R′≡−4hC²≡0 (d)` ✓. Moreover `d(h²G−B)=M·(C²/R′)` exactly.
  **Not written in the note:** eliminating A from `BR′=h²GA`, `R′=GdM+A`, `4hA=dY−M` gives
  `(dY−M)(h²G−B)=4hGdMB`. From this, `hGJ=B(dY−M)` ✓, `J(hGL−YB)=B[(dY−M)L−JY]=BM(hY−L)=(2MB)²` ✓, and
  `(h²G−B)J=4dMB²` ✓. Multiplying by d and cancelling M gives `(C²/R′)J=4d²B²`, so `J|4d²B²` ✓.
  `h(dY−M)=J+4dMB` with `J|(2MB)²` gives `J|[h(dY−M)]²` ✓. Positivity: `dY>M`, `B>0` ⇒ `J>0` ⇒ `L>0` ✓.
* **Counts (10).** Scales: `dY<hp` gives `DR₀²≪hP`, and `4MB<hY` gives `HK≪hR₀²` ✓.
  (i) Fix `d,M,y`. J is a divisor of a nonzero square of size poly(P). Then `B=(hdY−hM−J)/(4dM)`,
  `G=B(dY−M)/(hJ)` and p follow ✓.
  (ii) `J=hdY−(4b+h)M`, `b=dB` ✓. `(q,hdJ)=1`: a prime of q dividing d or J divides b (J|4b², q odd), and hence h,
  a contradiction ✓. Odd prime powers allow ≤2 roots, so `2^{ω(q)}` classes ✓. When `DK≥h`, `s|4b+h≪DK`, so
  `#{b: s|4b+h}≪DK/s` (incl. the `gcd(4,s)|h` case) ✓. s is determined by b, so grouping by s is legitimate. Rankin:
  `#{s≤X: s|(2h)^∞}≤X^η∏_{r|2h}(1−r^{−η})^{−1}`. The i-th prime is ≥i+1, so the log is
  `≪_η 1+ω^{1−η}≤1+(log P)^{1−η}` ✓. A crude `(log X)^{ω(2h)}` would **not** suffice, since ω(2h) can reach about
  `log h/log log h`, so Rankin is genuinely needed and correctly used. `Σ1/s≪log log h` ✓. When `DK<h`, the bound
  `hR₀·P^{o(1)}` is valid ✓.
  (iii) `Y<4hGv` comes from `hp+v>0` ✓, so `J<4vBd` and `L≪vK+hH/D` ✓. `hY−L=4MB>0`, `(2MB)²≠0`,
  `d=(J+hM)/L` ✓.
* **Combination.** `min(a,b+c)≤√(ab)+c` ✓. For `D≤R₀`: `√h·DR₀^{3/2}+R₀≤√h(hP)^{5/6}` ✓. For `D≥R₀`:
  `√(hv)√D R₀²+R₀hH/D`, with `H≪hR₀²` (K≥1) and `R₀³≤DR₀²≪hP`, giving `≪√(hv)(hP)^{5/6}+h²(hP)^{2/3}` ✓.
  The `DK<h` blocks give `hR₀≤h^{3/2}√P` ✓. There are polylog many blocks and `≪Z log Z` pairs. Per pair the maxima
  are `Z^{4/3}P^{5/6}`, `Z^{8/3}P^{2/3}` and `Z^{3/2}√P`, which gives (9) ✓. At `Z=P^.06` the exponents are
  `5/6+.14=73/75`, `.887` and `.65` ✓. All `P^{o(1)}` losses (divisor bound for poly(P) integers, CRT root counts,
  Rankin) are uniform in h, v and Z ✓.
* **Case logic** is exhaustive: `R′=R` is impossible, `R′>R` is counted, and `R′<R` splits into `M≤0` (the
  conclusion) and `M>0` (counted) ✓. No minimality and no debt cutoff are used. The only uses of `Z≤P^.06` are
  `h<p` and the final exponent ✓.

## 3. Independent replay
`uv run --offline --no-project python replay.py PMAX Z` (Appendix; 80 lines, pure Python, unique `mktemp -d`
scratch, `ulimit -v 2000000`, `timeout 90`, ≤11 s). It enumerates all primes `p≤PMAX`, all `k≡3 (4)`, all `h,v` with
`hv≤Z`, `v|x`, `d|(kh−v, x/v)` with square cofactor `y>1`, `(y,v)=1`, unpaid. For each start it lists **every**
split of `n/(pC)` and checks exact `4/p` equality, `x′=(p+k′)/4`, `k′≡3 (4)` and `R′≠R`. For `R′>R` it checks
`(h−4if)C=f(dYt−i)`, `if<h`, `d|if`, `h≠4if` and reconstruction of p. For `M>0` it checks A, M, `R′=GdM+A`, both
forms of B and their integrality, `hGJ=B(dY−M)`, `J,L>0`, `J(hGL−YB)=(2MB)²`, both J-divisibilities, `Y<4hGv`,
`J<4vBd`, the congruence form of M, and the reconstructions in counts (i) and (iii).
* `PMAX=2500, Z=60`: 58622 unpaid starts, 4454 retaining completions (3439 with `k′≤v/h`, 1014 with `M>0`,
  1 with `R′>R`), all assertions pass.
* `PMAX=1200, Z=12`: 7777 starts, 842 completions, pass.

The single `R′>R` instance, checked by hand: `p=1193, k=47, h=11, v=5, G=31, d=2, y=16`, `r=341, t=2`, `k′=171`,
giving `4/1193=1/341+1/2386+1/813626` with `pC=813626`. So the large-R′ branch is non-empty and correctly treated as
exceptional, not refuted.

**Not checked:** the asymptotic size of the exceptional set. The tiny p are far below the regime `Z≤P^.06`, so the
replay tests only identities and case logic, not (9). There are no Type I starts and no other denominators. I did not
check FIVE (2), which §5 does not use, or the earlier §§1–4.

## 4. Challenges and how they resolve
1. *Is the split forced to contain p?* Yes, for every C≥1, since `n=4C−1>C+1`.
2. *Could the theorem be empty, because the cheap alternative already implies payment?* The conclusion itself is
   substantive: unpaid low-price starts are almost never rescued while keeping `pC`, except through a classical
   small-level denominator `x′` with `hk′≤v`. When `v≥3h` such completions are common (3439 in the replay), which is
   consistent with the statement and not a falsifier.
3. *Uniformity across many pairs and the s-classes:* verified (§2). The 2h-smooth part s needed Rankin, and it gets
   Rankin.
4. *Is (9) nontrivial?* Only for `Z<P^{1/14}` (first term), and `Z=P^.06` lies inside that range. Worth stating.
5. *Primality:* it is used in `p∤C`, `p∤n`, and the single power of p in `pC`. For composite inputs (F3, 4545) the
   reduction fails and nothing is claimed. The screens table does not say this for §5.

## 5. Required fixes (by location)
1. **§5 "Smaller R′", line "As in §1 … These follow by clearing B…"**: write out the elimination
   `(dY−M)(h²G−B)=4hGdMB` and the identity `h(dY−M)=J+4dMB` (for the second J-divisibility). §1 does not contain these
   for general h; they come from FIVE (2) at h=5, so "self-contained" in the Label is otherwise not literally true.
2. **§5 Reduction**: drop or correct "(C grows since C=hx/v)", since `C+1<n` holds for all C≥1. Add one clause each
   for `R′|C²` (from `r|C`), for `k′≡3 mod 4` (from `p≡1 mod 4`, implicit in the existence of starts), and for
   `R′=R⇒Yt²|h²G`.
3. **§5 second count**: one clause justifying `(q,hdJ)=1` (a prime of q dividing d or J divides b, hence h), and the
   remark that s is determined by b, so `#{b}≪DK/s` per s is legitimate when `DK≥h`.
4. **§0 screens table**: add a §5 entry for F3 (primality used, nothing for composites) and F4 (an almost-all bound,
   no assertion at 409, 2521, 3361). Optionally note that (9) is nontrivial only for `Z<P^{1/14}`.
5. **§0 Review line**: update to cite this review (and any second review). Keep "No external verification".
6. Notation: §5's `C` collides with the constant C of §1's rigidity paragraph. "Notation here resets" covers this;
   optional rename.

None of these changes the theorem, the exponent 73/75 or the scope.

## 6. Labels, scope and triage
* Label "§5 PROVED elementary (divisor bound, Rankin, CRT)": correct once fix 1 is made.
* Scope sentence ("does not concern Type I starts, other denominators, or general credit transfers"): accurate. It
  also does not bound the number of primes with an unpaid low-price start, and does not exclude cheap `k′≤v/h` exits.
* Triage BARRIER-SCOPED: agreed. It belongs on one FRONTIER §6 line, merged with the existing ISLAND/EIGHTH "retaining
  one denominator" line. STATUS: none.

## Appendix: replay script (`replay.py`, exact version run)
```python
import sys, math
from math import gcd, isqrt
def factor(n):
    f={};d=2
    while d*d<=n:
        while n%d==0: f[d]=f.get(d,0)+1; n//=d
        d+=1 if d==2 else 2
    if n>1: f[n]=f.get(n,0)+1
    return f
def divisors(n):
    ds=[1]
    for q,e in factor(n).items():
        ds=[a*q**i for a in ds for i in range(e+1)]
    return ds
def isprime(n): return n>1 and all(n%q for q in range(2,isqrt(n)+1))
PMAX=int(sys.argv[1]); Z=int(sys.argv[2])
stats=dict(starts=0,splits=0,small=0,big=0,midM=0)
viol=[]
for p in range(5,PMAX+1,4):
    if not isprime(p): continue
    for k in range(3,p,4):
        x=(p+k)//4
        for h in range(1,Z+1):
            for v in divisors(x):
                if h*v>Z: continue
                N=k*h-v
                if N<=0: continue
                for d in divisors(math.gcd(N,x//v)):
                    Y=N//d; y=isqrt(Y)
                    if y*y!=Y or y<=1 or gcd(y,v)!=1: continue
                    G=x//(v*d)
                    if (p*G*v*h)%Y==0: continue
                    stats['starts']+=1
                    assert h*p+v==(4*h*G*v-Y)*d
                    C=h*G*d; n=4*C-1; R=G*d*d*Y
                    assert n*v==h*p+d*Y and n*k==p+4*R and gcd(y,h)==1
                    # all splits of n/(pC): coprime a,b with ab|pC, n|a+b, a contains p
                    for a in divisors(C):
                        for t in [a]:
                            for r in divisors(C//t):
                                if gcd(r,t)!=1: continue
                                if (p*t+r)%n: continue
                                stats['splits']+=1
                                X1=C*(p*t+r)//(t*n); X2=p*C*(p*t+r)//(r*n)
                                assert C*(p*t+r)%(t*n)==0 and (p*C*(p*t+r))%(r*n)==0
                                # check ES identity
                                from fractions import Fraction as F
                                assert F(1,X1)+F(1,X2)+F(1,p*C)==F(4,p)
                                Rp=C*r//t; assert (p+4*Rp)%n==0
                                kp=(p+4*Rp)//n; assert kp%4==3 and 4*X1==p+kp
                                assert Rp!=R
                                if h*kp<=v: stats['small']+=1; continue
                                if Rp>R:
                                    stats['big']+=1
                                    i=(h*r-d*Y*t)//n; assert (h*r-d*Y*t)%n==0 and i>0
                                    f=C//r; assert f%t==0
                                    assert (h-4*i*f)*C==f*(d*Y*t-i) and i*f<h and (i*f)%d==0 and h!=4*i*f
                                    Cc=f*(d*Y*t-i)//(h-4*i*f); assert Cc==C; Gg=Cc//(h*d); assert 4*Gg*d*v-(v+d*Y)//h==p
                                    viol.append(('big',p,k,h,v,G,d,y,r,t,kp))
                                else:
                                    stats['midM']+=1
                                    A=(k-kp)//4; M=h*kp-v
                                    assert M==d*Y-4*h*A and Rp==G*d*M+A and (A*(R-Rp)>=0)
                                    assert (h*h*G*A)%Rp==0
                                    B=h*h*G*A//Rp
                                    assert B==h*h*G-(M*(C*C//Rp))//d and (M*(C*C//Rp))%d==0
                                    L=h*Y-4*M*B; J=d*L-h*M
                                    assert h*G*J==B*(d*Y-M) and J>0 and L>0
                                    assert J*(h*G*L-Y*B)==(2*M*B)**2
                                    assert (4*d*d*B*B)%J==0 and (h*(d*Y-M))**2%J==0
                                    assert Y<4*h*G*v and J<4*v*B*d
                                    assert (h*d*Y-J)%(4*d*B+h)==0 and (h*d*Y-J)//(4*d*B+h)==M
                                    Bb=(h*d*Y-h*M-J)//(4*d*M); assert Bb==B; Gg=Bb*(d*Y-M)//(h*J); assert Gg==G and 4*Gg*d*v-(v+d*Y)//h==p
                                    assert (J+h*M)%L==0 and (J+h*M)//L==d and L<4*v*B+h*M/d
                                    viol.append(('mid',p,k,h,v,G,d,y,r,t,kp,M,B,J))
print(stats)
for w in viol[:15]: print(w)
for w in viol:
    if w[0]=="big": print(w)
print('n_exc_primes',len({w[1] for w in viol}), 'total', len(viol))
```
