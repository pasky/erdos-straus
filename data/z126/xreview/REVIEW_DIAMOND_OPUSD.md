# REVIEW — DIAMOND R2 (§§7–10), independent hostile review (Opus 5.5, "OPUS D")

Target: `a85c0a915:notes/z126/DIAMOND.md` (Astra). Diff `4f144c3fd..a85c0a915` touches only the note (+120/−9):
the new §§7–10, §0 Result/Scope/Review/Triage/screens, and §6 renamed "R1 gap". No scripts or data changed. R1 (§§1–5)
was not re-reviewed; it was already reviewed (Opus A, B).

**Verdict: ACCEPT-WITH-FIXES.** Fixes are about form and precision only. I found no mathematical error in §§7–9.
**No CLAIMED proof** of ES or Type II. Triage **NULL** (structural descent lemmas, no ES supply) is agreed. STATUS
delta: none (agreed).

## 1. What I checked, line by line

### §7 (fixed J cannot fill a genuine crossing) — correct
* Positive lifts, ≡ I mod 2: confirmed numerically on 57,728 returns (below). The diagonal product is `F₁₁F₂₂=E(n,0)E(0,m)`.
  The reason is that the paired equation gives `F₁₁=G₂₂`, `F₂₂=G₁₁`, and `F₂₂=±K(a₁…a_n)`. Also `N=1+4pJ`.
  Hand-checked and confirmed on every enumerated return.
* `m(Y)=ab` determines Y: `a=gcd(m,N)` because `gcd(b,N)=1`. ✓
* Expanding `(ua+vc)(wb+zd)=ad` with `uz−vw=1`, `ad+bc=2N−1` and `cd=N(N−1)/m` gives the displayed quadratic. ✓
  The case `u=0` makes it linear with nonzero slope, so it has at most one root. ✓ Vieta gives the sum. ✓
* `(LU)₁₁B=−af` and `(LU)₁₂A=−be`: re-derived by hand. ✓ The sign forces `LU=−Q`. The N | N−1 coprimality then gives
  `Q=X` and `U=T`, so `L²=−I`, which is impossible mod 4 because L ≡ I mod 2. ✓
* **The parity step is necessary and not decorative.** I brute-forced all positive det-1 matrices with diagonal product N
  and off-diagonal product N−1, for `N<160`.
  * *Without* the parity condition there are 116 hits `X,T,U,Q∈S_N` with `TX⁻¹=±QU⁻¹`, `X≠T`, `X≠U`, e.g.
    `N=4: X=[[1,1],[3,4]], T=U=[[2,3],[1,2]], Q=X`. All of these are exactly the `U=T, Q=X, L²=−I` case.
  * *With* even off-diagonals there are zero hits, over all `N≡1 mod 4`, `N<1200` (15.4M triples).
  * The parity step is also what covers a self-meeting `IV=KW` with `I≠K` (a shifted cut on one word). That case is real
    and worth one sentence in the note.
* Not checked: the SPLICE §1 sheet test, i.e. that a same-sheet meeting of two minimizers makes both recombinations
  positive returns at the same odd minimum. This is taken rel. SPLICE.

### §8 (exchangeable cuts, (5), opposite portal) — correct
* I hand-derived `Ax−A₋d=pV`, `Ux−U₋d=B` and `Vy−V₋d=A` from `A₋U−AU₋=1`. ✓
* I hand-derived the corner-product subtraction giving (5) from the two corner formulas. ✓
* The proof that a factor vanishes only for identical lists checks out, including the edge `i=1` (`U=1`, `U₋=0`). ✓
* Opposite portal: at `i,j` odd, A is even and U is odd, so `A²−pU²≡3 mod 4`. ✓ Interiority is automatic since n,m are
  even. ✓
* The equal total length of both orientations follows from the seam-digit sum. ✓
* **Numerics** (13 primes 13…113, all returns with labels ≤`3√p+6`, ≤12 switches: 57,728 returns):
  * The corner formulas `E(n,0)d=AD+pVR` and `E(0,m)d=BC+pUS` hold at **all 672,536** interior even-depth cuts.
  * All **94,676** exchangeable cuts give actual returns (paired matrix equation), with even seams. (5) holds exactly,
    both factors are integral, and the total length is unchanged.
  * All **57,552** interior d=1 odd/odd cuts have `J≠J′`.
  * Ties occur (3,740) exactly when one side has identical lists (checked as an iff, 15,616 cuts at 6 primes).
* **K4 example.** I hand-ran the state recurrence: `(1,0,0,−p)→(2,1,p,0)→(3,2,2p,p)→(4,3,3p,2p)`, then the label q with
  `y=p(3q+1)/4`, then label 4 with neighbors `(w,q)`, then labels 3, 2, 1. ✓ Numerics:
  * 780 primes `p≡1 mod 8`, 8,272 (K4 representation with digits ≤28, q) configurations.
  * Both joins, plain and exchanged, are positive returns of winding 3. Every rectangle entry is prime to p, all digits
    are even, and `J≠J′` in all 8,272.
  * The hypothesis `p≡1 mod 8` suffices (e.g. `p=257≡17 mod 24`), consistent with the "direct construction" claim
    relative to MIN §3, which assumed `1 mod 24`.

### §9 (simultaneous H,T forces a strict drop) — correct
* By hand I checked:
  * the integrality of k, ℓ, h;
  * `2z≥2q−2uv>q`, `E>2u` (including the `1−β≥1/D` step) and the gap identity for `2z<E+q−2u`;
  * `S=x+vh+ℓ`, `E=h+4uℓ`, the bound `h>(2ℓ−1)(q−2u)−2x≥2u(v−1)−1≥−1`, and `h≡3 mod 4`;
  * `U>u` (`U≡u mod E` with `E>2u`, so the H moves at this end are all in this orientation), `iu=js` and `v−i≥1`;
  * the three 4J formulas, both "neither lowers" inequalities, and the final contradiction through the sum bound
    `2(1−α)(1−β)>0` and `s+x>2u(v−i+ℓ−1)`.
* Numerics:
  * (6) holds exactly (Fractions) on **628,673** oriented returns (4 orientations each, 16 primes ≤157). Note that the
    convention "empty list → (1,0)" matters: using `K(∅)` for the deleted-first value fails exactly there.
  * `4J_in` holds on all of them. `4J_T` holds on 47,865 T moves and `4J_H` on 180,677 H moves; every one of those
    outputs is an actual return (paired equation) of the same winding.
  * The TIES example at 9627601 replays exactly: `E=3119, q=3135, z=2351, i=48, j=k=ℓ=1, s=768, x=784, h=3055`, with
    `J: 18980 → H 698, T 171`. Both outputs are returns.
* **Coverage limit.** No enumerated small-prime return, and none reachable by H/T-move closure (up to 4,000 returns per
  prime at 130 primes 163…1997), had both tests active simultaneously. Simultaneous activation was therefore tested only
  on the single TIES instance. The strict alternative rests on the hand-checked inequality chain plus the numerically
  confirmed ingredients.

### §10 / §0 scope — honest
No supply of crossings, exchanges or payments is claimed. §10 correctly notes that §8's K4 pair may have two *unpaid*
products. Screens F1–F4 are fine.

## 2. Required fixes (all form or precision)
1. **§7, hypothesis** ("entering/leaving word pairs differ"). State it as **`I≠K` and `V≠W`** (as word pairs). Under the
   other reading (the inputs differ and the outputs differ), `I=K` satisfies it, the recombinations are trivial, and the
   claim fails. Add one sentence that the case `IV=KW` with `I≠K` (self-meeting at shifted positions) is included, and
   that it is the parity step that excludes it. Mirror "genuine" in §0 Result.
2. **§7, last paragraph.** "among the full shortest words" → "among the minimum-odd-winding words". "Shortest" collides
   with R1's length minimum.
3. **§0 Label.** R2 additionally uses:
   * TIES §2 (`092b7292a`) for the definitions of H and T. The moves are re-verified in §9, but the tests are imported.
   * The freeness of ⟨A,B⟩ (Sanov) in §7.
   * EISEN §6 for lifts, already in the list.
   * SPLICE §1 (1) for winding parity of recombinations.

   Add TIES §2 explicitly, and attribute MIN §3 (`6e991fc9f`) for the K4 three, noting it is reproved here under
   `p≡1 mod 8`.
4. **§8 K4 example, notation.**
   * Write "f list (K(b,c,e)), g list (a,b,c)" and "f list (2,2,2,(q+3)/4,(w+3)/4,2,2), g list ((w+3p)/4)".
   * Say the second pair is reversed in the join, with seam digits `x+X, y+Y` (or `x+Y, y+X` exchanged) at `d=1`.
5. **Notation overload (§§4, 8, 9).** A, B, D, d, E, U, V and J each carry two or three meanings (shear vs. corner vs.
   left continuant; `diag(p,1)` vs. continuant; label vs. deleted-first value; scalar J vs. matrix J/J₀). Add one line
   declaring the symbols local to §8 and §9.
6. **§0 Review.** Replace "R2 none" with a pointer to this review and its coverage (below).

Optional: §9 could say explicitly that simultaneous H,T activation is witnessed only by the TIES 9627601 example. My
closure search (above) found none at small p.

## 3. Coverage and what was not checked
* Hand: §§7, 8 and 9 fully, as listed in §1. Numerics: 7 scripts, Python only, `ulimit -v ≤1.5 GB`, each run ≤90 s,
  one process, run in a unique scratch directory (`mktemp -d`). The scripts are reproduced below.
* The returns came from TILT §1 closure, enumerated by DFS with bounded labels. They are formal returns, checked against
  the paired matrix equation, and need not be minimizers. Bounded labels and depth mean this is not exhaustive.
* Not checked:
  * SPLICE §1 sheet test, EISEN §10 realization, TIES §2 completeness, and the CURL/LOAN inputs;
  * whether the corollaries' "least-J representative" interacts with no-wrap at large p;
  * R1 §§1–6 (unchanged);
  * priority.
* No independent C engine was used; none is needed, since R2 contains no finite certificate.

## Appendix: replay scripts (run from one `mktemp -d` dir; `uv run --offline --no-project python -B tN.py`)

```python
### chk.py
import sys, itertools, random
from math import gcd, isqrt
sys.setrecursionlimit(10000)
def K(L):
    a,b=1,0  # K(empty)=1, K(-1)=0
    for x in L: a,b=x*a-b,a
    return a
def mat(L):
    M=[[1,0],[0,1]]
    for idx,x in enumerate(L):
        k=x//2
        S=[[1,0],[2*k,1]] if idx%2==0 else [[1,-2*k],[0,1]]
        M=[[M[0][0]*S[0][0]+M[0][1]*S[1][0],M[0][0]*S[0][1]+M[0][1]*S[1][1]],[M[1][0]*S[0][0]+M[1][1]*S[1][0],M[1][0]*S[0][1]+M[1][1]*S[1][1]]]
    return M
def isreturn(p,a,b):
    F=mat(a);G=mat(b)
    # D F = J G J D
    lhs=[[p*F[0][0],p*F[0][1]],[F[1][0],F[1][1]]]
    rhs=[[p*G[1][1],G[1][0]],[p*G[0][1],G[0][0]]]
    return lhs==rhs or lhs==[[-x for x in r] for r in rhs]
def E(p,a,b,i,j):
    t=K(a[1:i]) if i>0 else 0
    s=K(b[1:j]) if j>0 else 0
    return K(a[:i])*K(b[:j])-p*t*s
def J(a,b):
    n=len(a)-1;m=len(b)-1
    x=K(a[1:n])*K(b[1:m]); assert x%4==0; return x//4
def winding(a,b): return (len(a)-1+len(b)-1)//4
# enumerate returns by DFS on states
def enum(p,Dmax,maxdepth):
    out=set()
    def rec(st,a,b):
        d,x,y,z=st
        i,j=len(a),len(b)
        if d==1 and i%2==0 and j%2==0 and i+j>0:
            out.add((tuple(a)+(x,),tuple(b)+(y,)))
            return
        if i+j>=maxdepth: return
        # f step digit bb: d'=bb*d-x>0, <=Dmax
        bb=2
        while True:
            nd=bb*d-x
            if nd>Dmax: break
            if nd>0: rec((nd,d,bb*y-z,y),a+[bb],b)
            bb+=2
        bb=2
        while True:
            nd=bb*d-y
            if nd>Dmax: break
            if nd>0: rec((nd,bb*x-z,d,x),a,b+[bb])
            bb+=2
    rec((1,0,0,-p),[],[])
    return out
### t1.py
exec(open('chk.py').read())
import collections
tot=collections.Counter()
for p in [13,17,29,37,41,53,61,73,89,97,101,109,113]:
    R=enum(p,3*isqrt(p)+6,12)
    for a,b in R:
        assert isreturn(p,list(a),list(b)),(p,a,b)
        F=mat(list(a)); sgn=1 if F[0][0]>0 else -1
        Fp=[[sgn*v for v in r] for r in F]
        assert all(v>0 for r in Fp for v in r),(p,a,b,F)
        assert all(v%2==(1 if r==c else 0) for r in range(2) for c in range(2) for v in [Fp[r][c]])
        n=len(a)-1;m=len(b)-1
        N=Fp[0][0]*Fp[1][1]
        assert N==E(p,a,b,n,0)*E(p,a,b,0,m)==1+4*p*J(a,b)
        tot['ret']+=1
        # section 8 checks
        for i in range(1,n):
            for j in range(1,m):
                if (i+j)%2: continue
                d=E(p,a,b,i,j); x=E(p,a,b,i-1,j); y=E(p,a,b,i,j-1)
                A=K(a[:i]);U=K(a[1:i]);B=K(b[:j]);V=K(b[1:j])
                ar=a[::-1];br=b[::-1]
                C=K(ar[:n-i]);R_=K(ar[1:n-i]);D=K(br[:m-j]);S_=K(br[1:m-j])
                assert d==A*B-p*U*V==C*D-p*R_*S_
                assert E(p,a,b,n,0)*d==A*D+p*V*R_, ('corner',p,a,b,i,j)
                assert E(p,a,b,0,m)*d==B*C+p*U*S_
                tot['cut']+=1
                if (x-y)%(2*d)==0:
                    X=E(p,a,b,i+1,j) ; Y=E(p,a,b,i,j+1)
                    # exchanged: f = a[:i] + [seam] + b-right ; g = b[:j]+[seam]+a-right
                    # rightlists: a[i+1:], b[j+1:]
                    na=list(a[:i])+[(x+Y)//d]+list(b[j+1:])
                    nb=list(b[:j])+[(y+X)//d]+list(a[i+1:])
                    assert (x+Y)%d==0 and ((x+Y)//d)%2==0 and (y+X)%d==0
                    ok=isreturn(p,na,nb)
                    tot['exch']+=1
                    if not ok: tot['exch_notreturn']+=1; continue
                    lhs=4*(J(a,b)-J(na,nb)); rhs=((A*U-B*V)//d)*((D*S_-C*R_)//d)
                    assert (A*U-B*V)%d==0 and (D*S_-C*R_)%d==0
                    assert lhs==rhs,(p,a,b,i,j,lhs,rhs)
                    assert sum(na)+sum(nb)==sum(a)+sum(b)
                    if d==1 and i%2==1:
                        tot['portal']+=1; assert lhs!=0
                    if lhs==0: tot['tie']+=1
print(tot)
### t2.py
exec(open('chk.py').read())
import collections
def mul(P,Q):return [[P[0][0]*Q[0][0]+P[0][1]*Q[1][0],P[0][0]*Q[0][1]+P[0][1]*Q[1][1]],[P[1][0]*Q[0][0]+P[1][1]*Q[1][0],P[1][0]*Q[0][1]+P[1][1]*Q[1][1]]]
def inv(P):return [[P[1][1],-P[0][1]],[-P[1][0],P[0][0]]]
def divs(n):return [k for k in range(1,n+1) if n%k==0]
cnt=collections.Counter()
for N in range(2,160):
    S=[]
    for a in divs(N):
        for b in divs(N-1):
            S.append(((a,b),(( N-1)//b,N//a)))
    S=[ [list(r) for r in M] for M in S]
    key=set(str(M) for M in S)
    for X in S:
        Xi=inv(X)
        for T in S:
            if T==X: continue
            L=mul(T,Xi)
            for Uu in S:
                if Uu==X: continue
                Q=mul(L,Uu)
                for s in (1,-1):
                    Qs=[[s*v for v in r] for r in Q]
                    if str(Qs) in key:
                        par=all((M[0][1]%2==0 and M[1][0]%2==0) for M in (X,T,Uu))
                        cnt['hit_par' if par else 'hit_nopar']+=1
                        if cnt['hit_nopar']<4 and not par: print(N,X,T,Uu,Qs)
print(cnt)
# tie check sec 8
tot=collections.Counter()
for p in [13,17,29,37,41,53]:
    for a,b in enum(p,3*isqrt(p)+6,12):
        n=len(a)-1;m=len(b)-1
        for i in range(1,n):
            for j in range(1,m):
                if (i+j)%2: continue
                d=E(p,a,b,i,j)
                A=K(a[:i]);U=K(a[1:i]);B=K(b[:j]);V=K(b[1:j])
                x=E(p,a,b,i-1,j); y=E(p,a,b,i,j-1)
                if (x-y)%(2*d): continue
                ar=a[::-1];br=b[::-1]
                C=K(ar[:n-i]);R_=K(ar[1:n-i]);D=K(br[:m-j]);S_=K(br[1:m-j])
                l=(A*U-B*V)==0; r=(D*S_-C*R_)==0
                assert l==(a[:i]==b[:j]); assert r==(a[i+1:]==b[j+1:])
                tot[(l,r)]+=1
print(tot)
### t3.py
exec(open('chk.py').read())
import collections
def isprime(n):
    if n<2: return False
    i=2
    while i*i<=n:
        if n%i==0: return False
        i+=1
    return True
def allpos(p,a,b):
    n=len(a)-1;m=len(b)-1
    return all(E(p,a,b,i,j)>0 for i in range(n+1) for j in range(m+1))
cnt=collections.Counter(); ex=None; PS=set()
for a_ in range(2,30,2):
 for b_ in range(2,30,2):
  for c_ in range(2,30,2):
   for e_ in range(2,30,2):
    p=K([a_,b_,c_,e_])
    if p<=0 or p%8!=1 or not isprime(p): continue
    for q in range(5,p+17,8):
        if (p+16)%q: continue
        w=(p+16)//q
        f1=[K([b_,c_,e_])]; g1=[a_,b_,c_]
        f2=[2,2,2,(q+3)//4,(w+3)//4,2,2]; g2=[(w+3*p)//4]
        assert E(p,f1,g1,1,3)==1 and E(p,f2,g2,7,1)==1
        x=E(p,f1,g1,0,3); y=E(p,f1,g1,1,2); X=E(p,f2,g2,6,1); Y=E(p,f2,g2,7,0)
        outs=[]
        for exch in (0,1):
            if not exch: fa=f1+[x+X]+f2[::-1]; gb=g1+[y+Y]+g2[::-1]
            else: fa=f1+[x+Y]+g2[::-1]; gb=g1+[y+X]+f2[::-1]
            ok=isreturn(p,fa,gb) and allpos(p,fa,gb) and all(E(p,fa,gb,i,j)%p for i in range(len(fa)) for j in range(len(gb))) and all(t>0 and t%2==0 for t in fa+gb)
            cnt['ok' if ok else 'bad']+=1
            outs.append((J(fa,gb),winding(fa,gb),fa,gb))
        assert outs[0][1]==outs[1][1]==3
        PS.add(p); cnt["Jdiff" if outs[0][0]!=outs[1][0] else "Jsame"]+=1
        if ex is None: ex=(p,(a_,b_,c_,e_),q,outs)
print(cnt, len(set(k for k in PS))); print(ex)
### t4.py
exec(open('chk.py').read())
import collections
def divs(n):
    r=[];i=1
    while i*i<=n:
        if n%i==0: r+=[i,n//i]
        i+=1
    return sorted(set(r))
def moves(p,F,G):
    # F,G undoubled powers
    u,v=F[0],F[1]; S=G[0]
    Ee=4*u*S-p; q=4*u*v-1; z=Ee*v-S
    out={}
    x=(p*v)%q
    if x>0 and (u*v)%x==0:
        k=u*v//x; l=(z+x)//q; h=(p-4*u*x)//q
        assert (z+x)%q==0 and (p-4*u*x)%q==0
        out['T']=( [u+k*h+F[2]]+F[3:], [x,k,l]+G[1:], dict(k=k,l=l,h=h,x=x))
    Hs=[]
    for U in divs(u*S):
        if U!=u and (U-u)%Ee==0:
            s=u*S//U
            if U<u: continue
            j=(U-u)//Ee; i=(S-s)//Ee
            assert (S-s)%Ee==0 and i*u==j*s and i>0 and j>0
            Hs.append(([U,F[1]-i]+F[2:], [s,G[1]+j]+G[2:], dict(i=i,j=j,s=s)))
    out['H']=Hs
    return out,(Ee,q,z)
dbl=lambda L:[2*t for t in L]
und=lambda L:[t//2 for t in L]
p=9627601
F=[16,49,1,1,133989];G=[150480,1,1,1,1,1,2,7,18]
assert isreturn(p,dbl(F),dbl(G))
o,eqz=moves(p,F,G); print(eqz, J(dbl(F),dbl(G)), o['T'][2], [h[2] for h in o['H']])
fT,gT,_=o['T']; print('T return',isreturn(p,dbl(fT),dbl(gT)),J(dbl(fT),dbl(gT)))
for fH,gH,_ in o['H']: print('H return',isreturn(p,dbl(fH),dbl(gH)),J(dbl(fH),dbl(gH)))
cnt=collections.Counter()
for p in [13,17,29,37,41,53,61,73,89,97,101,109,113,137,149,157]:
    R=enum(p,3*isqrt(p)+8,12)
    for a,b in R:
        a=list(a);b=list(b)
        for (f,g) in [(a,b),(b,a),(a[::-1],b[::-1]),(b[::-1],a[::-1])]:
            F=und(f);G=und(g)
            if len(F)<3 or len(G)<2: continue
            o,_=moves(p,F,G)
            j0=J(f,g)
            if 'T' in o:
                fT,gT,_=o['T']; assert isreturn(p,dbl(fT),dbl(gT)); jT=J(dbl(fT),dbl(gT)); cnt['T']+=1
                assert winding(dbl(fT),dbl(gT))==winding(f,g)
            for fH,gH,_ in o['H']:
                assert isreturn(p,dbl(fH),dbl(gH)); cnt['H']+=1
                assert len(fH)==len(F)
                if 'T' in o:
                    jH=J(dbl(fH),dbl(gH)); cnt['both']+=1
                    assert min(jH,jT)<j0,(p,F,G)
                    cnt[('Tlow' if jT<j0 else '')+('Hlow' if jH<j0 else '')]+=1
print(cnt)
### t6.py
exec(open('t4.py').read().split("cnt=collections.Counter()")[0])
from fractions import Fraction as Fr
import collections
cnt=collections.Counter()
def check(p,f,g):
    F=und(f);G=und(g)
    if len(F)<3 or len(G)<2: return
    o,(Ee,q,z)=moves(p,F,G)
    n=len(f)-1;m=len(g)-1
    assert E(p,f,g,1,1)==Ee and E(p,f,g,2,0)==q and E(p,f,g,2,1)==2*z
    remf=f[2:n]; remg=g[1:m]
    C=K(remf); c=K(remf[1:]) if remf else 0; D=K(remg); d=K(remg[1:]) if remg else 0
    al=Fr(c,C); be=Fr(d,D)
    assert 2*z==Ee*al+q*be-2*F[0]*al*be+Fr(1,C*D); cnt['6']+=1
    assert 4*J(f,g)==(2*F[1]*C-c)*D
    if 'T' in o:
        fT,gT,dd=o['T']; k,l=dd['k'],dd['l']
        assert 4*J(dbl(fT),dbl(gT))==c*((4*k*l-1)*D-2*k*d); cnt['JT']+=1
        assert Ee>2*F[0] and 2*z<Ee+q-2*F[0] and dd['h']>0
        assert G[0]==dd['x']+F[1]*dd['h']+l and Ee==dd['h']+4*F[0]*l
    for fH,gH,dd in o['H']:
        i,j=dd['i'],dd['j']
        assert 4*J(dbl(fH),dbl(gH))==(2*(F[1]-i)*C-c)*(D+2*j*d); cnt['JH']+=1
for p in [13,17,29,37,41,53,61,73,89,97,101,109,113,137,149,157]:
    for a,b in enum(p,3*isqrt(p)+8,12):
        a=list(a);b=list(b)
        for (f,g) in [(a,b),(b,a),(a[::-1],b[::-1]),(b[::-1],a[::-1])]:
            check(p,f,g)
check(9627601,dbl([16,49,1,1,133989]),dbl([150480,1,1,1,1,1,2,7,18]))
print(cnt)
### t7.py
exec(open('t2.py').read().split("cnt=collections.Counter()")[0])
import collections
cnt=collections.Counter()
for N in range(5,1200,4):
    S=[]
    for a in divs(N):
        for b in divs(N-1):
            M=[[a,b],[(N-1)//b,N//a]]
            if b%2==0 and M[1][0]%2==0: S.append(M)
    key=set(str(M) for M in S)
    for X in S:
        Xi=inv(X)
        for T in S:
            if T==X: continue
            L=mul(T,Xi)
            for Uu in S:
                if Uu==X: continue
                Q=mul(L,Uu)
                if str(Q) in key or str([[-v for v in r] for r in Q]) in key: cnt['hit']+=1
    cnt['N']+=1; cnt['quads']+=len(S)**3
print(cnt)
```
