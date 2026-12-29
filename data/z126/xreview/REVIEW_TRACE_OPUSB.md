# REVIEW_TRACE_OPUSB: hostile cross-lab review of `notes/z126/TRACE.md` at `64098a08f`

Reviewer: Claude Opus (side agent z126-rtraceb). Author: Astra. This is an internal review, not an external referee report.
Object: `git show 64098a08f:notes/z126/TRACE.md`, `scripts/z126_trace.py` (diff `c284767f2..64098a08f`).
Assigned scope: §§4–6, §1 as used by them, an independent replay of the §5 controls, and the exact scopes of the orbit-coverage and signed-tilt claims. §§2–3 were reviewed separately, and **I did not re-prove them**. I use them only where §§5–6 quote them, and I add one scope finding about how §2 is interpreted (F1).

## Verdict: **ACCEPT-WITH-FIXES**

I found no mathematical error in §§1, 4 or 5. Every identity, the converse in §4, the K-invariance argument and every number in §5 checks out. Most §5 data was replayed with a second, independent engine (§2 below). Fix F1 is substantive. It does not falsify anything as stated, but it changes how the "timing" result should be read, and it applies to the 58921 control. F2–F7 are smaller fixes to scope, labels and form.

Triage: I agree with **BARRIER-SCOPED / METHOD-CX** and **STATUS delta: none**. A FRONTIER §6 line is at most this one: "index-ordered, label-capped factor search: the timing can be programmed for g≤T, but the dual label q=T^{O(1)} already pays at i=0 (F1); the §4 product switch never leaves the class (K, sqf n) (F3)." Merge it with the OFFAXIS same-trace line if that line has the same root cause. Nothing here touches ES, eventual ES or a listed relaxation. I found no CLAIMED proof and no major flaw that needed an immediate alert.

## 1. Line-by-line checks (by hand unless marked)

**§1.**
* (1), and the normalisation `k=Kj²` to the entries `K,jn,h,jx,jy,r`. With `s'=jnh` one gets `N=Ks'²=ks²` and the slots `K(jn)r(jx)=knrx` ✓.
* Recurrence (2) and its inverse: `r_{i−1}=4ksx_i−r_i` and `y_i=x_{i+1}` ✓. These are exactly the alternating OFFAXIS (3) involutions, so every orbit point is some `i` up to the end swap ✓.
* Support of OFFAXIS (7): Div(Kx²) and Div(Kn²r²) in each orientation, so the combined support is that of `W_i` ✓.
* `X_g,Y_g` are integral for p≡1 and g≡3 (4) ✓.
* Payments (3), by substitution. Type I needs `DAB=Y_g` and Type II needs `DAB=X_g` ✓. The A+pB face gives `(X_g, CpX_g/A, CX_g/B)` ✓. Note that this face has two p-unit denominators, so it is **Type I** (F6).
* "g is the least positive representative of −1/p (resp. −p) mod 4AB": true because g≤A+B<4AB ✓.
* Completeness of the faces. At the inverse row only A+B occurs. Slot pY_g leaves `g/Y_g`, which has only the A+B case. Slot Y_g has a different E. At the additive row the two faces are exactly the two cases of TRACE (7) at slot X_g. So the "generous" definition is complete for those slots ✓.

**§4.**
* `FG=p²+4Kn²r⁴` ✓, using `4Kxy=ph+r²` and `x+y=nhr`.
* The switch:
  * a and b are units mod t because `gcd(F,t)=gcd(p,t)=1`, so F′≡F≡−p (t) and X,Y are integral ✓.
  * `p(X+Y)=nr(4KXY−r²)`, which I re-derived from `t²XY=4Kn²r⁴+pt(X+Y)` ✓. With p∤nr this gives `H∈ℤ`.
  * d|Y and d²|H ✓. The (8) packet equations hold ✓.
  * `gcd(x′,r′)=1`, since for each prime one of X/d and r/d has valuation 0 ✓.
  * `(r′,h′)=1`. The note's sentence "would divide both ends" silently needs `gcd(r,K)=1` (OFFAXIS §1: a common prime of r and K divides ph). Given that, a common prime ℓ of r′ and h′ divides `x′y′` but not x′, and then `x′=s′r′−y′` gives a contradiction ✓ (F7).
  * H=h forces {X,Y}={x,y} and d=1 ✓.
* **Signed tilt** `H−h=4Kij`. Put `u=F/a, v=G/b`. Then `F′+G′−F−G=(a−b)(v−u)=t²ij`, and j∈ℤ because `G/b≡−p/b≡−p/a≡F/a (t)` ✓. Both i and j may have either sign, and d>1 does not depend on the sign of ij. The sign of ij alone decides whether N rises or falls. The only d>1 switch at 261601 has i,j>0, so N rises, and no descent is claimed ✓.
* Converse ("all exact switches with r′|r"): equal product ⇒ `K′=K` and `n′r′²=nr²`; r′|r ⇒ F′≡−p (t); `a=F/g, b=F′/g` with `g=gcd(F,F′)`, so b|G and a≡b (t); `X=(r/r′)x′` gives `gcd(X,r)=r/r′` ✓.
* **Closed obstruction.** Exchanges and mark changes fix N, and the product rule fixes the squarefree kernel of `Kn²r⁴`. So K is invariant, and both slots `Knrx, Knry` always contain K ✓. Rigorous given the finite fact "617 divides no denominator", which I replayed independently. The invariant can be sharpened (F3).

**§5 numbers, by hand.**
* 58921:
  * `x+y=762=2·127·3` ✓; `4·617·4·758=7482976=127p+9` ✓; `N=617·254²=39806372` ✓; `F₀=311, G₀=11165543` ✓.
  * Y₃=44191=7·59·107. The 107 payment is C=36, D=413, giving `(14868,1590876,2603777911)` ✓.
  * Cross at −30: `p≡2909 (2948)`, so −p≡39 and 11+67=78=2·39. `X₃₉=14740=20·737` ✓.
* 261601:
  * `4·89·146·760=39501760=151p+9` ✓; `t=2136`, `F=50255=2185·23`, `G=1361759=49·27791` ✓.
  * a−b=t gives i=1, and `27791−23=13t` gives j=13 ✓. Then `(X,Y)=(123,28551)`, H=4779=531·9 ✓.
  * `4·89·41·9517=138910132=531p+1` ✓. The triple is `(65682,15246234,…)` ✓.
* 753001: `N=11·1191²=15603291` ✓, and 3|h=1191 ✓.
* F2 screen: p≡1 (8), so `(p+3)/4` and `(3p+1)/4` are odd ✓.
* F4 screen at 3361: `X₃=841=29²`, A=1, B=29, C=10, D=29, and the triple checks ✓.

## 2. Independent replay (second engine)

* Author script: `(ulimit -v 680000; timeout 65 uv run … scripts/z126_trace.py)` passes in 0.4 s. I replayed it from a `git show` copy in a mktemp dir.
* My engine is `rep.py` (appendix). It runs in under 1 s and under 1 GB, as one process. It differs from the author's script on every check:
  * **ES enumeration** splits by type: Type II `(EY−X)(EZ−X)=X²` and Type I `(EY−pX)(EZ−X)=pX²`, with an SPF sieve. The author uses a single `T∈{d,pd}` loop.
  * **Singleton test** loops over **x** (root `r=2Ksx−√disc`) and over **all h|s** with h≡3 (4). The author loops over r at a fixed h.
  * **Slot completions** enumerate the divisors of `(pU)²` directly. The author uses residue sets.
  * **All exact packets** at the same FG with r′|r are found by enumerating the divisors of FG. The author uses (a,b) pairs.

Results:
* **58921.**
  * Reduced packets over all h|s: exactly `(h,x,y,r)=(127,4,758,3)` ✓.
  * There are **47** ES triples ✓, and none has a denominator divisible by 617 ✓.
  * The primes shared by `Z_{−1}Z₀Z₁` and the denominators are `{2,3,5,23}`, all residues mod p. So the shared set contains no nonresidue ✓.
  * gcd(W_i,Y₃) for i=−4…4: `1,59,59,1,1,1,1,107,1`. Also `F_i≡G_i≡0 (3)` exactly at odd i, and `3|F₃` ✓.
  * At i=−30, `(x,y) mod 737=(407,402)` ✓.
* **261601.**
  * Reduced packets: only `(151,146,760,3)` ✓.
  * Neither slot (77964, 405840) has **any** ES completion. This is stronger than the residue test, and ✓.
  * The only exact packets at this FG with r′∈{1,3} are `(41,9517,r′=1,n′=18,h′=531)` and the original. This confirms the uniqueness of the switch and the converse of §4 on this instance ✓.
* **753001.** All four reduced slots (188870, 38622725119, 188617, 22792420244) have **no ES completion**. gcd(W₀,Y₃)=11 on both packets ✓. The TRACE script does **not** replay "all four inventories miss" (it relies on CORNERS `trace_control()`). I checked the stronger statement directly.

**Not checked:**
* §§2–3: the Linnik/CRT construction, (6) and the sign recursion, the singleton argument for the constructed primes, and part 3.
* No constructed prime was built, because of Linnik sizes.
* No range census.
* The upstream proofs: OFFAXIS §§1,3 and CORNERS.

## 3. Findings and required fixes

**F1 (substantive scope: dual labels; §0 Result, §2 "Meaning"/part 4, §5 58921 bullet, §6).** Fix: required.
* Let `q` be a prime with `q|Y_g` and `q≡−1 (g)`, and let `p≡1 (g)`. Then `g|X_q=(p+q)/4` and `q|1+pg`. So the **additive row at label q is exposed with (A,B)=(1,g)** as soon as rad g lies in the bank.
* Symmetrically, an additive mark (q|X_g, q≡−1 (g)) is exposed as the **additive row at label q with (A,B)=(g,1)**, because `g+p≡0 (q)`.
* At the constructed primes, the prime-to-3 part of every marked g divides h, and 3 divides r₀=3. So rad g ⊂ Z₀, and **every planted payment is already exposed at i=0, at label q**. Here `q=T^{O(1)}=(\log p)^{O(1)}`.
* So the "arbitrarily long blank initial interval" and the "hard primes" of part 4 are artefacts of the label cap g≤T. A search ordered by label up to poly(T) pays at index 0.
* This also happens at 58921: labels 59 and 107 (the ±3 payments) are additive-exposed at **every** i, including 0, via the root prime 3. For example `(14745, 14725340, 2602895274420)` and `(14757, 8126188, 1436409369444)`, both verified. At i=0 the bank is also exposed at labels 47 and 83 (`rep2.py`).
* The theorem stays true as scoped (g≤T). Add this duality explicitly. Reword "hard primes" to "hard for the index-ordered g≤T search". In §6, qualify "the singleton … has a programmable table" by the label window.

**F2 (§5, 58921 bullet).** Fix: required.
* "Neither direction at smaller |i| passes … with the simultaneous label requirement" is true but misleading. The label requirement `3|hF_iG_i` is **not** part of §1's exposure definition, and (3) does not need it.
* Without it, the inverse g=3 row is already exposed at **i=−2**, because 59 | x₋₂=y₋₃. This gives `(14980, 883820, 2603777911)`, verified.
* With F1, the control shows a delay only for "inverse label 3 with the label factor present". State the |i|≤2 vs |i|≤3 windows precisely. Also say that the nonresidue statement covers only |i|≤1, since 59 is a nonresidue and divides Y₃.

**F3 (§4 closed obstruction).** Fix: optional sharpening. The invariant is the pair `(K, sqf n)`, not just K. Exchanges and mark changes fix n (same h by OFFAXIS §3), and a switch sends `n↦n(r/r′)²`. So any root-one descendant is a Type I solution with this K **and** `n′∈n·□`. As written the obstruction is correct but weaker than it could be. Also say explicitly that it holds at any p where K divides no denominator.

**F4 (§0 Label, §5).** Fix: required.
* The finite controls are exact computations, so they should be labelled **CERTIFIED**, not EVIDENCE (AGENTS §3).
* State the engine and coverage. The author's script covers the singletons, the 47-triple enumeration and the 261601 switch enumeration. This review is a second engine for all of those and for the 753001 four-slot miss.
* In §5, note that the TRACE script does not itself replay the 753001 "four inventories miss".

**F5 (form).** Fix: required (minor). TRACE's own equation (7) in §3 clashes with "OFFAXIS (7)", which §§1 and 4 cite. Rename one of them.

**F6 (§0/§1 terminology).** Fix: minor. "Additive exposure" is not the same as "Type II". The A+pB face yields a Type I triple. §0 says "Type I and Type II payments" while the table uses inverse/additive. Say that marks use (3), so additive marks pay Type II, but that additive exposures in general may be Type I.

**F7 (§4 proof).** Fix: minor. "Any common prime of r′,h′ would divide both ends": insert `gcd(r,K)=1` (OFFAXIS §1), which this step needs.

**F8 (§6 suggestion).** Fix: optional. The proposed "all indices" test is **decidable per label**. The map (2) is invertible mod each prime of the row, and every factor of Z_i is a polynomial in the state. So the set of indices where a given prime hits is purely periodic, and "missed forever at label g" is a check over one period. The open part is unbounded g, and F1 shows that the label order matters more than the index.

**Script (minor, no fix needed).** The assertion `p % 840 in (1,121,…)` in `reduced()` is an unexplained filter with no mathematical role. It is harmless.

## 4. Coverage summary

* **Orbit coverage, as claimed:** §2 part 1 covers |i|≤T and g≤T; part 3 covers all i (not checked by me); §4's obstruction covers all chains (proved by the invariant).
* **§5 windows:** 58921 is checked at i∈[−4,4]∪{−30}, with g=3 only for the label test and all g≤399 for my exposure scan at i∈[−3,3]. 261601 is checked at i=0 only. 753001 is checked at i=0 on both orbits. None of these is an all-orbit claim, and none should be read as one.
* **Signed tilts:** `H−h=4Kij` is valid for either sign; the sign of ij decides the direction of N, and d>1 does not depend on it.

## Appendix: replay scripts (run in `mktemp -d`, `ulimit -v 1000000`, `timeout 90`)

`rep.py`:
```python
# Independent replay for TRACE review (Opus B). Different engines from scripts/z126_trace.py.
from math import gcd, isqrt
def spf_sieve(M):
    s=list(range(M+1))
    for i in range(2,isqrt(M)+1):
        if s[i]==i:
            for j in range(i*i,M+1,i):
                if s[j]==j: s[j]=i
    return s
def fac_td(m):
    f={};d=2
    while d*d<=m:
        while m%d==0: f[d]=f.get(d,0)+1; m//=d
        d+=1
    if m>1: f[m]=f.get(m,0)+1
    return f
def divs_from(f):
    ds=[1]
    for q,e in f.items():
        ds=[d*q**i for d in ds for i in range(e+1)]
    return ds
def is_prime(n): return n>1 and fac_td(n)=={n:1}
def es_all(p):
    # Type-split engine: smallest denominator X is a p-unit in (p/4,3p/4].
    S=spf_sieve(3*p//4+1); out=set()
    for X in range(p//4+1,3*p//4+1):
        f={};m=X
        while m>1:
            q=S[m]; f[q]=f.get(q,0)+1; m//=q
        E=4*X-p
        f2={q:2*e for q,e in f.items()}
        # Type II: (X,pY,pZ): (EY-X)(EZ-X)=X^2
        for T in divs_from(f2):
            if T*T> X*X: continue
            if (X+T)%E==0 and (X+X*X//T)%E==0:
                Y=(X+T)//E; Z=(X+X*X//T)//E
                out.add(tuple(sorted((X,p*Y,p*Z))))
        # Type I: (X,Y,pZ): (EY-pX)(EZ-X)=pX^2
        fp=dict(f2); fp[p]=1
        for T in divs_from(fp):
            T2=p*X*X//T
            if (p*X+T)%E==0 and (X+T2)%E==0:
                Y=(p*X+T)//E; Z=(X+T2)//E
                if Y>=X: out.add(tuple(sorted((X,Y,p*Z))))
    for a,b,c in out: assert 4*a*b*c==p*(a*b+b*c+c*a)
    return out
def slot_completions(p,U):
    E=4*U-p; B=p*U; res=[]
    f=fac_td(U); f2={q:2*e for q,e in f.items()}; f2[p]=2
    for T in divs_from(f2):
        if T<=B and (B+T)%E==0 and (B+B*B//T)%E==0: res.append((U,(B+T)//E,(B+B*B//T)//E))
    return res
def orbit(k,n,h,x,y,r,i):
    s=n*h
    for _ in range(abs(i)):
        if i>0: x,r=y,4*k*s*y-r; y=s*r-x
        else: y,r=x,4*k*s*x-r; x=s*r-y
    assert x+y==s*r and 4*k*x*y==p*h+r*r
    return x,y,r
def reduced_by_x(p,K,N):
    # all reduced packets at trace N, all h|s with h=3 mod 4, loop over x
    s=isqrt(N//K); assert K*s*s==N; sol=[]
    for h in [d for d in divs_from(fac_td(s)) if d%4==3]:
        n=s//h
        for x in range(1,p//(K*n)+1):
            disc=(2*K*s*x)**2-(4*K*x*x+p*h)
            if disc<0: continue
            q=isqrt(disc)
            if q*q!=disc: continue
            r=2*K*s*x-q
            if r<=0: continue
            y=s*r-x
            if x<=y and gcd(r,h)==1 and 4*K*x*y==p*h+r*r: sol.append((h,x,y,r))
    return sol
# ---------- 58921
p=58921; K,n,h,x0,y0,r0=617,2,127,4,758,3
assert is_prime(p) and is_prime(K)
print('58921 reduced:',reduced_by_x(p,K,K*(n*h)**2))
sols=es_all(p); print('58921 #ES',len(sols))
dens=1
for t in sols:
    for v in t: dens=dens*v//gcd(dens,v)  # lcm
print('617 | some den?', any(v%617==0 for t in sols for v in t))
Y3=(3*p+1)//4; X3=(p+3)//4
near=1
for i in range(-31,32):
    x,y,r=orbit(K,n,h,x0,y0,r0,i)
    F=4*K*n*r*x-p; G=4*K*n*r*y-p; W=K*n*r*x*y; Z=W*h*F*G
    g=gcd(W,Y3)
    if abs(i)<=1: near*=Z
    if abs(i)<=4 or i in(-30,): print(i,'F%3',F%3,'G%3',G%3,'gcdW',g,'gcdZ',gcd(Z,Y3),'gcdZX3',gcd(Z,X3),(x%737,y%737) if i==-30 else '')
bad=[q for q in fac_td(gcd(near,dens)) if pow(q,(p-1)//2,p)!=1]
print('near nonres in dens:',bad, 'near∩dens primes',sorted(fac_td(gcd(near,dens))))
# ---------- 261601
p=261601; K,n,h,x0,y0,r0=89,2,151,146,760,3
print('261601 reduced:',reduced_by_x(p,K,K*(n*h)**2))
for U in (K*n*r0*x0,K*n*r0*y0): print('slot',U,'completions',slot_completions(p,U))
t=4*K*n*r0; F=t*x0-p; G=t*y0-p; P=F*G; assert P==p*p+4*K*n*n*r0**4
print('F,G',fac_td(F),fac_td(G))
# all exact packets with same K, n'r'^2=nr^2, r'|r, F'G'=P
for rp in (1,3):
    np_=n*(r0//rp)**2; tp=4*K*np_*rp
    fP={}
    for f in (fac_td(F),fac_td(G)):
        for q,e in f.items(): fP[q]=fP.get(q,0)+e
    outs=[]
    for Fp in divs_from(fP):
        Gp=P//Fp
        if (Fp+p)%tp or (Gp+p)%tp: continue
        X=(Fp+p)//tp; Y=(Gp+p)//tp
        if (X+Y)%(np_*rp): continue
        H=(X+Y)//(np_*rp)
        if 4*K*X*Y==p*H+rp*rp and gcd(rp,H)==1 and X<=Y: outs.append((X,Y,rp,np_,H))
    print("r'=",rp,outs)
# ---------- 753001 four slots
p=753001; K,n,h=11,1,1191
for x,y,r in [(10,2044937,1717),(13,1570916,1319)]:
    assert 4*K*x*y==p*h+r*r and x+y==h*r
    for a in (x,y):
        U=K*n*r*a
        if U<2*p*p: print('753001 slot',U,'completions',slot_completions(p,U))
        else: print('753001 slot',U,'> 2p^2, none')
    W=K*n*r*x*y; print(' gcd(W,Y3)=',gcd(W,(3*p+1)//4))
```

`rep2.py` (bank exposure scan, g≤399, i∈[−3,3], at 58921):
```python
from math import gcd
from fractions import Fraction as Fr
p=58921; K,n,h=617,2,127
def fac(m):
    f={};d=2
    while d*d<=m:
        while m%d==0: f[d]=f.get(d,0)+1; m//=d
        d+=1
    if m>1: f[m]=1
    return f
def orbit(x,y,r,i):
    s=n*h
    for _ in range(abs(i)):
        if i>0: x,r=y,4*K*s*y-r; y=s*r-x
        else: y,r=x,4*K*s*x-r; x=s*r-y
    return x,y,r
# triple from 59 at i=-2
Y3=(3*p+1)//4; D=Y3//59; C=60//3
assert Fr(1,D*C)+Fr(1,D*C*59)+Fr(1,p*D*59)==Fr(4,p); print('59 triple',(D*C,D*C*59,p*D*59))
def exposed(row,Z,g,additive):
    m=1; 
    for q,e in fac(row).items():
        if Z%q==0: m*=q**e
    f=fac(m); qs=list(f)
    # coprime A,B with AB|m: assign each prime to A,B or neither with exponent
    from itertools import product
    opts=[[(0,0)]+[(e,0) for e in range(1,f[q]+1)]+[(0,e) for e in range(1,f[q]+1)] for q in qs]
    for ch in product(*opts):
        A=B=1
        for q,(a,b) in zip(qs,ch): A*=q**a; B*=q**b
        if (A+B)%g==0 or (additive and ((A+p*B)%g==0 or (B+p*A)%g==0)): return (A,B)
    return None
for i in range(-3,4):
    x,y,r=orbit(4,758,3,i)
    F=4*K*n*r*x-p; G=4*K*n*r*y-p; Z=K*n*r*x*y*h*F*G
    hits=[]
    for g in range(3,400,4):
        for add,row in ((False,(p*g+1)//4),(True,(p+g)//4)):
            e=exposed(row,Z,g,add)
            if e: hits.append((g,'add' if add else 'inv',e))
    print(i,hits[:6])
```
