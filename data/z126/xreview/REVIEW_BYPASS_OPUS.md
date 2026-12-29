# REVIEW — z126 BYPASS (§§1–3, fan attachment, cost claims), hostile cross-model

Reviewer: Claude Opus (side agent z126-rbypass). Object: `notes/z126/BYPASS.md` at `6c2e0db8c`. The diff
`c284767f2..6c2e0db8c` touches only that note: no scripts or data were shipped, so every computation below is an
independent replay. The complement (§§4–6 arithmetic, §5.3 counts, §6 Assing–Blomer–Li realization) is reviewed
separately. I checked only §4's cost statements (Thm items 1–2), the §5.2 table and the F3 claim at 4545.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in §§1–3. All of the identities and inequalities in §§1–2
are confirmed exactly, with zero failures, on 151,460 actual returns. The §5.2 cost-3 refits and the 4545 control replay.
The §3 proposition is a faithful, correctly re-parametrized adaptation of GRADE §3. Its upper half is only as strong as
GRADE §3 and FREEFORM (14), as the label already says. The fixes concern stated hypotheses, terse steps and form, not the
theorems. **No CLAIMED proof of ES and no major flaw.** Triage METHOD-CX / BARRIER-SCOPED is agreed, with §§1–2
effectively a structural lemma (NULL). STATUS delta "none" is agreed.

## 1. Coverage

Hand checks, line by line:
* §1: definitions (1), the integrality and positivity of λ, the identity `(dA₁−x)(dA₂−y)=p`, the derivation of (3)
  including `(λξ−V)(λη−U)=p`, the effective-length bounds `ξ≤L` and `ξ<i+1/2`, the two-ended bound (2), the outside
  variants `B_L<h+k−1/2` and `B_L≤h+k+1`, and the one-tape exception.
* §2: (4), (5) against EXIT (6); the slope bounds; the global screen; the balanced dichotomy to (6), including the
  slope forcing `V=U′`; and the `(4√p−O(1))/7` corollary.
* §3:
  * the band arithmetic: `L≍√p`, `λ_a≍√p/K`, `B_a≍K`, `B_a−B_{a+2}≍K²p^(−1/4)≥p^(2δ)`;
  * the one-exponent forcing;
  * both lower bounds, including the exceptional-tape analysis and the claim that the exception is exactly `2t/λ_a`;
  * the chart change (8), checked symbolically by hand;
  * the strip and side identifications and the letters of the first two fan steps on both tapes;
  * the recentering `Y=X−1−frac(x+y)`;
  * the derivative and second-derivative limits;
  * the comparison with GRADE §3 step by step.
* §4 Thm items 1–2 (cost claims): (10), `B_L>4R−1/10`, the `Δhk=λj²+2bj` elimination, and the forcing of all four
  exterior coordinates near `√p` in item 2 (one marked start forces both starts by the slope test).

Exact computations (Python `fractions`, one process, `ulimit -v 1.5 GB`, each run under 5 min, scratch `mktemp -d`;
scripts in the appendix):

| check | coverage | result |
|---|---|---|
| generator sanity: TILT-closure DFS, all shuffles with labels ≤ 5√p+2, ≤ 12 switches, p ∈ {13,…,113} (13 primes) | 151,460 distinct pairs | all satisfy `DF=±JGJD` |
| §1 identity `(dA₁−x)(dA₂−y)=p`, both length choices; λ ∈ ℤ₊; `0<ξ≤len`; `ξ+η≥B_L`; `ξ<i+1/2` at the first break | 902,162 cuts with `U,V,d>0` | 0 failures |
| §2 global screen `d<(4r−s+1)√p/2` | the same cuts, with a switch left on each tape | 0 failures |
| (2) on **all** mark pairs (left cut, right cut) with breaks in both open intervals and `U,V>0` at both ends | 1,966,622 pairs | 0 failures |
| outside: `UV<p<(U+1)(V+1)` at both ends; (4) for break-free tapes; (5) when both tapes are break-free (60 cases); `B_L<h+k−½` with exactly one breaking tape (376); `B_L≤h+k+1` | all pairs | 0 failures |
| "at most two returns" with `h+k≤B_L+B_R−2`, grouped by the four outside exponents | 48 groups | max group size 1 |
| unit-interior pairs `(u,1^{2R−1},w)`/reverse, `U+V=2Rλ`, `p=UV+λ` prime ≡ 1 (4), R ∈ {1,3,5,7}, λ<400 | 29,858 | all genuine |
| §5.2 table: the continuant identities (12); the 16 listed `(q,Y)` values; the appended powers integral and positive; `DF=±JGJD`; diagonals `{q,Q+4p}`; 12 switches; original P genuine | 8 rows × j=0..3, 4 primes each (128) | 0 failures; all 16 `(q,Y)` match the note |
| F3 at 4545: `(1,3,7,1,1,10,1241)`/reverse is a winding-3 pair; every rectangle label is a unit mod 4545; no winding-one pair with labels ≤ 2√p+3, a complete enumeration by TILT (10) at L=4 | — | confirmed |

**Not checked:**
* FREEFORM (14), STRIP §2 and EISEN §§8,10 realization, which are taken as inputs;
* WINDSEMI §9 no-wrap, beyond reading its statement, which does support the §1 one-tape step;
* the ordinariness and hierarchy bookkeeping of the anchors, beyond the comparison with GRADE;
* the O(p^ε) term and any asymptotic instance of the §3 proposition (no feasible p);
* §4 item 3 and the equality case of item 2;
* §§5.1, 5.3, 6, and the §6 Type II payment identities as ES solutions (I checked only their arithmetic);
* the "no Type II at 4545" part of F3;
* priority.

## 2. Findings by section

**§1. Correct.** Writing `A₁=b−1+1/ξ` gives `dA₁−x=U+d/ξ`, so the identity is exactly
`(U+d/ξ)(V+d/η)=p`. That yields the displayed λ formula, `(λξ−V)(λη−U)=λd+UV=p` with positive factors, and AM–GM gives
(3). The tail recursion `1/(T′−1)=1/(T−1)+1` per digit 2 gives `ξ<i+½` at a first break with tail >3. Summing the left
and right first-break bounds gives (2), using `h≥i+i′`; this holds whether or not the two breaks coincide. The one-tape
step:
* `(AB)^j=(−1)^j(I+jN)` with N nilpotent, so the condition `F₂₁≡0` is linear in j.
* The non-singular case gives a unique `j mod p`. WINDSEMI §9 excludes p alternating copies.
* In the singular case, where all j are solutions, the row vector r satisfies `rN=0`, so it is fixed by the parabolic.
  That gives the common slit as stated.

**§2. Correct.**
* EXIT (6), with `2m=h`, gives (4) and (5) exactly.
* In the dichotomy, `|hUU′/p−h|≤4r·0.0201/r<0.09`, so the (4) quotient is h.
* The forcing `V=U′` is valid.
* The "reverse works by (5)" step, together with partner uniqueness, gives `h=k=2r` and hence (6).

**§3. Lower bounds correct. Upper bound correct relative to GRADE §3 and FREEFORM (14).**
* (8): `ζ=x/(1+Ux)` and `w+1=1/y`, so `y=(Ux+1)/((p−UV)x−V)`. Verified.
* Strips: z-quadrangle `{0,1,∞,−1}` → `{0,½,1,∞}` in x, and w → `{−1,−½,0,∞}` in −y. Re x=1 is the image of the B
  side `[−1,∞]`.
* Fan letters: the tile `1<Re x<2` is `BQ₀`, and its next side `[−2,−1]` is an A side. The g tile `(−2,−1)` is `A⁻¹Q₀`,
  which is normalized B. Fan letters are therefore positive and alternating, as claimed.
* Recentering: `x+y=B_a+h₀²/(T+h₀)` and `Y=X−1−frac(x+y)` hold exactly on the real axis. `dY/dX=p/(√p+λh₀)²→1`, and
  the second derivative is `O(1/T)`. So `X=½+2i` is uniformly interior in both tiles.
* Switch count: `n+m=⌊x+y⌋−1=B_a+O(1)`.
* Exceptional tape: `h(UU′−p)/p≪Kp^(−1/4)=o(1)`, and `|U−U′|≪p^(1/4)≪(U+U′)/h`. Hence the exception occurs iff b=a,
  with opposite finish order and `h=4t/λ_a`.
* The odd-drop margin `p^(2δ)` beats `O(p^ε)`, and an exceptional *new* pair only helps.
* The δ range `<1/16` is exactly what keeps the K-range nonempty.

**Cost claims elsewhere.** §4 item 1 is verified by hand: `|Δhk|<λ/10` against `|λj²+2bj|≥λ−4a>λ/2`. The pair P is
genuine (29,858 replays). The §5.2 price 3 is exact (128 replays). 4545 is as stated.

## 3. Required fixes (by location)

1. **§1 "at most two possible returns":** state the hypotheses in the sentence itself:
   * `d>0` and `U,V>0` at both cuts, so that `λ_L,λ_R>0`;
   * the result is relative to WINDSEMI §9 no-wrap and the EISEN §8 common-slit rule;
   * there is one candidate per break-free tape (f-free or g-free), and each "partner check" may fail.

   The present wording, "among all lengths and costs", reads as if it were unconditional.
2. **§1, the definitions of s, s′ and `B_R`:** say that s and s′ count runs on **both** tapes together, so that they
   equal the switch counts outside the marks. Write out `B_R` explicitly: the reversed rectangle `E_{n−i,m−j}` at the
   right cut, with marked digits `b′,c′` and `U_R=(b′−1)d′−x′`, etc. "Use the reverse calculation" is too terse for the
   main inequality.
3. **§1, the price proof:** note that the `(N+1,M)` choice needs `M≥1`, and the alternative needs `N≥1`. This is
   automatic when `h,k≥1`, but the one-sided use "at just one side" needs it stated.
4. **§2, slope forcing:** the exclusion of `V≥U′+2` uses `2U>(U+U′)/h`. This fails at `h=1` when `U′>U`, so say "h is
   even, hence ≥2". Also say that the global-minimum hypothesis enters only through `r=p^(o(1))`. The dichotomy holds for
   any return with `r≤p^(o(1))` and these balanced ends.
5. **§3, fan attachment:**
   * FREEFORM (14) is stated for *stage-zero ordinary **compact*** cells. Say explicitly that the fan-end cells are
     compact: the limiting relative map `Y=X−1−β` has irrational shift, so the overlapping tiles share no ideal vertex,
     as GRADE §3 notes at M.
   * Say that `O_ε(p^ε)` is (14)'s `≪p^(4ξ)log p` with `4ξ<ε`.
   * Say that the hierarchy is fixed once, uniformly over all a, b and K in the band. T≍K→∞ uniformly, and β is fixed.
6. **§0 Result/Scope:**
   * Quantify "long chains" as `≫p^(1/4)/K≤p^(1/8−δ)` consecutive drops, all at prices `≍K≥p^(1/8+δ)`.
   * Add here, not only at the end of §3, that these prices are far above any global odd minimum (FREEFORM).
   * Label: note that the §3 upper bound inherits FREEFORM (14)'s *internal-review-only* status, and that the GRADE
     reviews did not replay that geometry.
7. **Form:**
   * Review line: cite this review.
   * Notation overloads: h,k (switch intervals) vs §4's H,h,k; B (the shear) vs `B_L`, `B_a`; T (the tail fraction) vs
     `T=√p/λ`; D vs `D₀`, `D₁`; A vs `A₁`, `A₂` and §5.3's A,B. Disambiguate at least `T` in §3, and `B` and `A` at
     first use.
   * The phrase "an ensuing digit 2 adds 1 to the effective length of the list obtained by omitting the first digit" is
     hard to parse. Replace it with the recursion `1/(T′−1)=1/(T−1)+1`.

Fixes 1–5 are wording and hypothesis statements; none changes a theorem. A falsifier check against the §4 screens is
adequate: F1–F4 are correctly scoped, and the F3 control is verified.

## Appendix: replay scripts (run from a `mktemp -d` dir; `ulimit -v 1500000`; `uv run --offline --no-project python -B t1.py`, etc.)

`rep.py` (generator and matrix check):
```python
from fractions import Fraction as Fr
from math import isqrt, sqrt
import sys, itertools
def mm(X,Y): return [[X[0][0]*Y[0][0]+X[0][1]*Y[1][0],X[0][0]*Y[0][1]+X[0][1]*Y[1][1]],[X[1][0]*Y[0][0]+X[1][1]*Y[1][0],X[1][0]*Y[0][1]+X[1][1]*Y[1][1]]]
def Ap(k): return [[1,0],[2*k,1]]
def Bp(k): return [[1,-2*k],[0,1]]
def word(L):
    M=[[1,0],[0,1]]
    for i,k in enumerate(L): M=mm(M,Ap(k) if i%2==0 else Bp(k))
    return M
J=[[0,1],[1,0]]
def ok(p,f,g):
    if len(f)%2==0 or len(g)%2==0: return False
    D=[[p,0],[0,1]]
    L=mm(D,word(f)); R=mm(mm(mm(J,word(g)),J),D)
    return L==R or L==[[-a for a in r] for r in R]
def isprime(n):
    if n<2: return False
    i=2
    while i*i<=n:
        if n%i==0: return False
        i+=1
    return True
# DFS enumeration via TILT (2): state (d,x,y,z), f digits/g digits (doubled)
def enum(p,maxsw,Lmax):
    out=set()
    def rec(d,x,y,z,F,G):
        i,j=len(F),len(G)
        if d==1 and i%2==0 and j%2==0 and i+j>0 and i>0 and j>0:
            out.add((tuple(F)+(x,),tuple(G)+(y,)))
        if i+j>=maxsw: return
        # f digit b: new d = b d - x >0 , b even >=2
        for (side) in (0,1):
            if side==1 and j==0 and i==0: pass
            nb = x if side==0 else y
            b=2
            # smallest even b with b*d-nb>=1
            if b*d-nb<1:
                b=(nb//d)+1
                if b%2: b+=1
            while b*d-nb<=Lmax:
                if side==0: rec(b*d-x,d,b*y-z,y,F+[b],G)
                else: rec(b*d-y,b*x-z,d,x,F,G+[b])
                b+=2
    rec(1,0,0,-p,[],[])
    return out
if __name__=="__main__":
    tot=0;bad=0
    for p in [13,17,29,37,41,53,61,73,89,97,101,109,113]:
        R=enum(p,12,int(5*sqrt(p))+2)
        for f,g in R:
            fp=[b//2 for b in f]; gp=[b//2 for b in g]
            tot+=1
            if not ok(p,fp,gp): bad+=1
        print(p,len(R))
    print("total",tot,"bad",bad)
```

`t1.py`:
```python
from rep import *
from fractions import Fraction as Fr
from math import sqrt
def cf(ds):  # negative CF of doubled digits
    v=None
    for b in reversed(ds):
        v=Fr(b) if v is None else b-1/v
    return v
def rect(f,g,p):
    # doubled digit lists f,g ; E[i][j] for -1<=i<=n,... use recurrences
    n=len(f)-1; m=len(g)-1
    def K(ds):
        a,b=1,0
        for x in ds: a,b=x*a-b,a
        return a
    def E(i,j):
        # E_ij=K(f1..fi)K(g1..gj)-pK(f2..fi)K(g2..gj); deleted-first empty ->0 ; i=-1 conventions
        def Kd(ds,i):
            if i<=0: return 0 if i==0 else None
            return K(ds[1:i])
        def Kf(ds,i):
            if i==-1: return 0
            return K(ds[:i])
        if i==-1 or j==-1:
            # E_{-1,j}=p K(b2..bj) for j>0
            if i==-1 and j==-1: return -p
            if i==-1: return p*(K(g[1:j]) if j>0 else 0) if j>0 else 0
            return p*(K(f[1:i]) if i>0 else 0) if i>0 else 0
        a=K(f[:i])*K(g[:j]); b=(K(f[1:i]) if i>0 else 0)*(K(g[1:j]) if j>0 else 0)
        return a-p*b
    return E
stats=dict(cuts=0,idfail=0,lamfail=0,Bfail=0,brkfail=0,lenfail=0,dfail=0,two=0,twofail=0,slopefail=0,eq4fail=0,eq5fail=0,eq5n=0)
def test(p,f,g):
    E=rect(f,g,p); n=len(f)-1; m=len(g)-1; Ltot=n+m
    sp=sqrt(p)
    st={}
    for i in range(n+1):
        for j in range(m+1):
            d=E(i,j);x=E(i-1,j);y=E(i,j-1);z=E(i-1,j-1)
            if i==0 and j==0: d,x,y,z=1,0,0,-p
            assert x*y-d*z==p,(i,j,d,x,y,z)
            b=f[i];c=g[j]
            U=(b-1)*d-x; V=(c-1)*d-y
            st[(i,j)]=(d,U,V)
            if not(U>0 and V>0 and d>0): continue
            if (p-U*V)%d: stats['lamfail']+=1; continue
            lam=(p-U*V)//d
            if lam<=0: stats['lamfail']+=1; continue
            BL=(U+V+2*sp)/lam
            stats['cuts']+=1
            for (F1,G1) in ((f[i:],g[j:-1]),(f[i:-1],g[j:])):
                if len(F1)==0 or len(G1)==0: continue
                A1=cf(F1);A2=cf(G1)
                if (d*A1-x)*(d*A2-y)!=p: stats['idfail']+=1;continue
                xi=1/(A1-(b-1)); eta=1/(A2-(c-1))
                if not(0<xi<=len(F1) and 0<eta<=len(G1)): stats['lenfail']+=1
                if float(xi+eta)<BL-1e-9: stats['Bfail']+=1
                # first break bound
                for ds,t in ((F1,xi),(G1,eta)):
                    br=[k for k in range(1,len(ds)) if ds[k]>2]
                    if br and not (t< br[0]+Fr(1,2)): stats['brkfail']+=1
            if i<n and j<m:
                if not d < (Ltot-(i+j)+1)*sp/2: stats['dfail']+=1
    # two-ended test (2) on all mark pairs
    fr=f[::-1]; gr=g[::-1]; Er=rect(fr,gr,p)
    def stR(i2,j2):
        ii=n-i2; jj=m-j2
        d=Er(ii,jj);x=Er(ii-1,jj);y=Er(ii,jj-1)
        if ii==0 and jj==0: d,x,y=1,0,0
        U=(fr[ii]-1)*d-x; V=(gr[jj]-1)*d-y
        return d,U,V
    for (i,j),(d,U,V) in st.items():
        if not(U>0 and V>0): continue
        lamL=(p-U*V)//d; BL=(U+V+2*sp)/lamL
        for i2 in range(i+2,n+1):
            if not any(t>2 for t in f[i+1:i2]): continue
            for j2 in range(j+2,m+1):
                if not any(t>2 for t in g[j+1:j2]): continue
                d2,U2,V2=stR(i2,j2)
                if not(U2>0 and V2>0): continue
                lamR=(p-U2*V2)//d2
                if lamR<=0: continue
                BR=(U2+V2+2*sp)/lamR
                stats['two']+=1
                if not (i2-i)+(j2-j) > BL+BR-2-1e-9: stats['twofail']+=1
    # outside slope bounds, (4),(5)
    for (a,b,a2,b2) in ((f[0],g[0],f[-1],g[-1]),):
        U,V,U2,V2=a-1,b-1,a2-1,b2-1
        if not(U*V<p<(U+1)*(V+1)): stats['slopefail']+=1
        if not(U2*V2<p<(U2+1)*(V2+1)): stats['slopefail']+=1
        fbf=all(t==2 for t in f[1:-1]); gbf=all(t==2 for t in g[1:-1])
        if fbf and (n*U*U2+U+U2)%p: stats['eq4fail']+=1
        if gbf and (m*V*V2+V+V2)%p: stats['eq4fail']+=1
        if fbf and gbf:
            stats['eq5n']+=1
            h,k=n,m
            if not(h*U2==k*V and h*U==k*V2 and Fr(p)==U*V+Fr(U,k)+Fr(V,h)): stats['eq5fail']+=1
if __name__=="__main__":
    import sys
    for p in [13,17,29,37,41,53,61,73,89,97,101,109,113]:
        R=enum(p,12,int(5*sqrt(p))+2)
        for f,g in R: test(p,list(f),list(g))
    print(stats)
```

`t2.py`:
```python
from rep import *
from t1 import cf
from fractions import Fraction as Fr
from math import sqrt
from collections import defaultdict
c=dict(one=0,onefail=0,allfail=0,groups=0,grpfail=0,maxgrp=0)
for p in [13,17,29,37,41,53,61,73,89,97,101,109,113]:
    R=enum(p,12,int(5*sqrt(p))+2); sp=sqrt(p)
    G=defaultdict(list)
    for f,g in R:
        n=len(f)-1;m=len(g)-1
        U,V=f[0]-1,g[0]-1; U2,V2=f[-1]-1,g[-1]-1
        lam=p-U*V; lam2=p-U2*V2
        BL=(U+V+2*sp)/lam; BR=(U2+V2+2*sp)/lam2
        fb=any(t>2 for t in f[1:-1]); gb=any(t>2 for t in g[1:-1])
        if not BL<=n+m+1+1e-9: c['allfail']+=1
        if fb!=gb:
            c['one']+=1
            if not BL < n+m-0.5: c['onefail']+=1
        if n+m <= BL+BR-2+1e-9:
            G[(f[0],g[0],f[-1],g[-1])].append((f,g))
    for k,v in G.items():
        c['groups']+=1; c['maxgrp']=max(c['maxgrp'],len(v))
        if len(v)>2: c['grpfail']+=1
print(c)
```

`t3.py`:
```python
from rep import *
from t1 import rect
# F3: 4545
f=[1,3,7,1,1,10,1241]; print("4545", ok(4545,f,f[::-1]), (len(f)-1)*2/4)
E=rect([2*a for a in f],[2*a for a in f[::-1]],4545)
labs=[E(i,j) for i in range(7) for j in range(7)]
from math import gcd
print(" min label",min(labs)," labels sharing factor with 4545:",sum(1 for l in labs if gcd(l,4545)>1))
# Sec4/(6): unit interior pair genuine: p=UV+lam, U+V=2R lam
def K(ms):
    a,b=1,0
    for m in ms: a,b=2*m*a-b,a
    return a
cnt=0;bad=0
for R in (1,3,5,7):
    for lam in range(2,400,2):
        for a in range(1,2*R*lam,2):
            if (R*lam-a)<=0: break
            U=R*lam+a;V=R*lam-a
            for (U_,V_) in ((U,V),):
                p=U_*V_+lam
                if p%4!=1 or not isprime(p): continue
                fl=[(U_+1)//2]+[1]*(2*R-1)+[(V_+1)//2]
                cnt+=1
                if not ok(p,fl,fl[::-1]): bad+=1
print("unit-interior pairs",cnt,"bad",bad)
# 5.2 table
rows=[(5,7,30,lambda j:[6+25*j,3],lambda j:{3:1+j,10:4}),
(5,3,40,lambda j:[2+25*j,4],lambda j:{2:1+4*j,10:2}),
(7,11,42,lambda j:[13+49*j,3],lambda j:{3:1+j,8:4}),
(7,41,112,lambda j:[18+49*j,8],lambda j:{1:2,2:2+4*j,7:2}),
(7,33,56,lambda j:[29+49*j,4],lambda j:{2:3+4*j,6:2}),
(9,55,144,lambda j:[31+81*j,8],lambda j:{1:2,2:2+4*j,5:3}),
(11,25,66,lambda j:[46+121*j,3],lambda j:{3:1+j,5:2,6:4}),
(13,29,78,lambda j:[63+169*j,3],lambda j:{3:1+j,5:2,8:4})]
def Kprev(ms): # last-deleted continuant K(drop last)
    return K(ms[:-1])
res=[]
tested=0;fails=[]
for (R,c0,dd,Lf,Mf) in rows:
    for j in range(0,4):
        U=c0+dd*j; q=1+2*R*U
        L=Lf(j); M=[1]*10
        for k,v in Mf(j).items(): M[k-1]=v
        KL=K(L);KM=K(M);X=K(L[1:]);Y=K(M[1:])
        okc=(KL==q and KM==q and X==2*L[1] and X*Y==4*(R*R+q))
        if j<2: res.append((R,j,q,Y))
        # all V with V≡-U mod 2R, V odd, lam=(U+V)/(2R), p=UV+lam prime 1 mod 4; take a few
        nV=0
        V=(-U)%(2*R)
        while nV<4 and V<40*U+2000:
            if V>0 and V%2==1:
                lam=(U+V)//(2*R); p=U*V+lam
                if lam>0 and p%4==1 and isprime(p):
                    # original pair
                    P0=[(U+1)//2]+[1]*(2*R-1)+[(V+1)//2]
                    o0=ok(p,P0,P0[::-1]) or ok(p,P0[::-1],P0)
                    # also other orientation: exterior U at other side
                    Xp=K(L[:-1])  # last-deleted continuant of L  (K of L without last)
                    Yp=K(M[:-1])
                    ok1=True
                    if (p*Y+Xp)%(2*q) or (p*X+Yp)%(2*q): ok1=False
                    else:
                        f=L+[(p*Y+Xp)//(2*q)]; g=(M+[(p*X+Yp)//(2*q)])[::-1]
                        ok1=ok(p,f,g) and min(f+g)>0
                        W=word(f); diag=sorted([abs(W[0][0]),abs(W[1][1])])
                        Q=1+2*R*V
                        ok1=ok1 and (q in diag) and (Q+4*p in diag) and (len(f)-1+len(g)-1)==12
                    tested+=1
                    if not(okc and ok1 and o0): fails.append((R,c0,j,U,V,p,okc,ok1,o0))
                    nV+=1
            V+=2*R
print("5.2 tested",tested,"fails",fails[:5],len(fails))
print(res)
```

`t4.py`:
```python
from rep import *
from math import sqrt
p=4545
R=enum(p,4,int(2*sqrt(p))+3)
print("4545 winding-one returns (labels<=2sqrt p+3):",len(R), list(R)[:3])
R3=[r for r in enum(p,12,int(2*sqrt(p))+3) if len(r[0])+len(r[1])-2==12]
print("some winding-3 returns found (label bound 2sqrt p):",len(R3), [ ([a//2 for a in f],[b//2 for b in g]) for f,g in R3[:4]])
```
