# REVIEW_SKEW_OPUSB — hostile cross-lab review of z126 SKEW

Reviewer: Opus 5.5 (Claude). The author is Astra (GPT). Reviewed: `notes/z126/SKEW.md` and `scripts/z126_skew.py` at `2c500940c`
(the whole diff `c284767f2..2c500940c`; no data files). This is an internal review, not an external referee report.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in the deductions I checked, and every finite claim I replayed
reproduced exactly. The required fixes concern scope and wording: one of them prevents a real misreading of §5. There is no
CLAIMED proof. **Triage:** METHOD-CX / BARRIER-SCOPED (§§2,5; FRONTIER §6, one line). §3 is a supply lemma for ambient
periods only, and §§7–8 are a method (exact elimination). For STATUS this is NULL: the STATUS delta is "none", as proposed.

## 1. What I checked, and how

All runs were in a fresh `mktemp -d` scratch directory, with `ulimit -v` ≤ 2.5 GB, one process and a timeout of at most
300 s. The independent code is reproduced in the Appendix. Everything is exact integer or `Fraction` arithmetic.

| claim | method | result |
|---|---|---|
| Lane script, §5 table and §§7–8 controls | ran `scripts/z126_skew.py` as is (1.3 s) | reproduces `36/3262/3248/14`, `252/75886/75674/196`; peel sizes `50,120,236,426,616` / `0,0,16,118,228`; 3361 `68,162` / `0,2`; positions `(3,3)×8,(2,4)×4,(4,2)×4` and `(1,1),(3,3)` |
| §1 free basis, χ(C_u)=χ(u) | by hand | rank `p+2 = 4+(p−2)` matches index `p+1` in rank-2 F; the K_U graph is folded and core, with rank `|U|+3`; the bottom-row argument for `χ((C_u)₂₂)` holds |
| `ΔQ=(B^{−h}A)Δ′`; §4 pair `(1,290,29),(841,10,29)` and silent `(1,280,−841)`; equal prefix matrices `(−3,58,−58,1)`, which is a genuine cell; §5 pairs at 193 and 2521, the silent `(4,22,−158)`, and the two D-pairs | `chk1.py`, exact matrices | all true |
| §2 algebra (2), moving class and silence criterion | by hand; at 193, brute force over all `A^uB^vA^l` with `|u|,|l|≤p`, `|v|≤2p`, whose g-word has three A-led runs (`chk4.py`) | brute-force set = formula set (412 silent, 16 nonsilent). Every formula pair at 193 and 2521 is matrix-verified, with `(s,t,z)` exactly as stated and silence ⇔ `χ(X₂₂)=1` ⇔ ¬(e>0 ∧ opposite signs) |
| §2 count `p^{2/5+ε}` | by hand | the four divisor bounds check: `e∣p+4D₀δηa²`, `b∣pd+δa`, `(4D₀da−η)(4D₀db−δ)=4D₀d²p+δη` (all nonzero), and `E²T²a²d²≪p²` |
| §2 quotient theorem (relations `C_uC_w⁻¹`, portal relation, the Δ′ relation `C_{−1/(4u)}⁻¹C_{−1/(4w)}`, `P⊆N` via `(1,h)`,`(h,1)`) | by hand, given TWIST/PERIOD generation | correct |
| §5 certificate (5) and (4) | **independent re-implementation** (`chk3.py`, `chk4.py`): U from my matrix-checked enumeration; Schreier points from bottom rows mod p, not from the `u±1` formula; explicit matrix products for `o(g)⁻¹Mf`; a `Fraction` overlap test | `|U|=36/252`, states `3262/75886`, `|V|=14/196` on **both** tapes, `{±r,±s}∩(U∪V)=∅`. Type II multiplier sets are `{2,5}` at 193 and `{1,2,11}` at 2521 (independent search), so 5 and 11 are the only paying tilts ≥3. Hand check of the L-homomorphism on all four nonsilent f-words per prime |
| §7 "elimination = exact S-growth" | independent two-hull BFS `S(K_U)` per round versus my own elimination, using lists `W_u` from my own greedy Γ(2) decomposition of `J(ΔQ_uΔ′⁻¹)J` | **identical at every round on both tapes, for all primes p≡1 (4), 13≤p≤241** (a full run to Θ) |
| §7 no stall; first-layer description; first layer χ-positive; pairing `add[y]=x` | `chk2.py` | all hold for every prime p≡1 (4) with 13≤p<1500 |
| (3) from P itself | BFS with `U_f={1}`, `U_g={h}` (τP=K_{h}, checked by hand) | strict growth to all of `𝔽_p^×` at all p≡1 (4), 13≤p≤113 |
| §7 length-two ⇔ nonsilent three-run pairs; centered `v=b(u)−b(w)` | `chk5.py` | the length-two set equals the nonsilent pair set exactly, at all p<700; v is always the centered difference |
| §8 theorem and tests 1, 2 | `chk5.py`, `chk2.py` | over 1642 pairs at p<700 (and p<1500 for the shape claim), every length-two pair has its new endpoint at `(1,1)` or `(2,2)`. Test 1 is complete and sound; for test 2, the partner is `b=W_y[1]` and `χ(x)≠χ(b)` ⇒ length two |
| §7 early exit | `chk6.py` | holds at all 932 cases with p<1200, **but 108 of them are prefix (Δ′-based) matches only**, invisible to a suffix test (fix F5) |
| 2521/3361 gap, including Δ′-based matches | `chk7.py` | through round 4 at 2521 there are no suffix **and no prefix** matches; round 5 has prefix matches `(±487,±488),(±326,±315)` besides the stated suffix pairs |

**Not checked:**
* the EISEN §8 slit and tree geometry, or the acyclicity ordering of §3.2 with the reversed arrows (by hand);
* LOAN §2 open overlap;
* the TWIST/PERIOD generation theorems, which are taken as inputs;
* whether ν(C_x) is exactly 0 on the first layer (I checked parity only);
* the §7 groupoid and noncommon-section proof (checked numerically only);
* §8's proof line by line (I checked the test-2 identity derivation only);
* anything beyond the stated prime ranges.

The numerical agreement of an independent BFS with elimination at all rounds is strong evidence for §§3.1–3.2 and §7 jointly
in that range. It is not a proof.

## 2. Line-by-line notes on the main deductions

* **§2 theorem.** This is sound. The free quotient follows because each generator type of each tested H gives exactly an
  identification of two canonical letters modulo ⟨⟨P⟩⟩. The integer-lift issue is handled by the bound `|u|<p/2`. One
  subtlety deserves a sentence: Δ′ factors at tilts with portals are carried by an arbitrary change `X₀`, and
  `X₀Q⁻¹≡C_a` modulo peripherals. The note covers this under "another choice of carrier only conjugates".
* **§3.1.** The median, intersection-rule and "between two orbit cells" arguments are correct as written; I checked each by
  hand. The "connectivity in R" step is terse but correct: go from O to k₁O along a generic geodesic, then on to the cell.
* **§3.2, reset.** Correct: the conjugates `kA^pk⁻¹` are silent, and their axes contain `kO`.
* **§4.** Correct. The comparison is in `H_{1,29}`; D=29 passes TWIST (7) (`8·29²−11·29=6409≥3361`).
* **§5.** L=ν holds on all generators of N, so ν vanishes on J₁∩N. This needs, and the script asserts, four things: D is
  prime, `D∤h` (so there are no portal generators at D), no other D′≥3 pays, and only the displayed pair and its reversal
  occur in split `(1,D)`. Tested tilts with `D′∣h` contribute only silent Δ′ factors and arms with `a∣h∈U`. I re-derived
  all of this.
* **§6.** The equivalence is correct, by the telescoping argument at centered integer exponents.
* **§7 first layer.** `(4v+1)(1−4t)=p−4` follows from `x=1−4tv−t`, `p=4x+4v+1`, and the continuant bound
  `|a₁|≤(p+3)/8`. Both are correct.

## 3. Required fixes

* **F1 (§0 Result/Scope, §5 heading).** The obstruction is relative to the family of tilts for which **generation is
  currently proven** (TWIST head-pass ∪ PERIOD unlisted ≥11, plus 11 at 2521). §5 itself shows that `S(Σ)` already
  contains a positive winding-one pair, i.e. **a full Type II payment** in one round, at both primes: `(a,b,d,D₀)=(13,2,1,2)`
  at 193 from `(2,2,13),(26,1,4)`, and `(159,2,7,2)` at 2521. Both are at the untested tilt 2. If generation were ever
  proved at D=2, (4) would be false. §0 must say this explicitly. Otherwise "a single round … can miss all the tested
  periods" will be read as "one-round skew splicing fails to produce Type II at 193, 2521", which is false.
* **F2 (§2, first use; also §§3,5,6).** Define "ambient": the normal closure and conjugates are taken in Θ. `Θ/N` needs
  `N◁Θ`, and a normal closure in F would leave Θ.
* **F3 (§0 Label/Review).** Record this review and its coverage. The CERTIFIED items now have an independent replay
  (above); the geometric §§3.1–3.2 remain hand-unaudited against EISEN §8.
* **F4 (§0 Result).** AGENTS requires a one-sentence Result line; the present one has seven sentences. Compress it, and
  move the details to the body.
* **F5 (§7 "early exit" and "Control").** Say that the first-entry case yields a **Δ′-based (common-prefix)** match, which
  the script's common-suffix test does not detect (108/932 early exits at p<1200 are of this kind). Also state that the 2521
  gap through round 4 holds for both match types (verified here). Either extend the script or scope the control to
  suffix matches.

## 4. Optional

* **O1 (§4).** Write the prefixes as `(F₁,G₁)=(AB^290, A^841B^10)`, `(F₂,G₂)=(A^{−29},A^{−29})`, and say "conjugating
  by the inverse of the f-word of `(1,280,−841)`" instead of "its inverse first word".
* **O2 (§3.2 round bound).** Note that `τP=K_{h}≠P`, so at the start the g-hull uses junction h; the growth from {1}
  tracks the f-tape collisions. (Verified: from P itself, strict growth to full at p≤113.)
* **O3 (§5).** The certificate proves the stronger statement `S(K_U)⊆K_{U∪V}` for the enlarged `K_U` itself; stating it
  costs nothing.

## Appendix: independent replay code (`chk1.py`…`chk8.py`; run with `uv run --offline --no-project python -B`)


### chk1.py

```python
# Independent hand-style checks of SKEW identities (exact integers)
from math import gcd
def mul(*Ms):
    R=(1,0,0,1)
    for M in Ms:
        a,b,c,d=R; e,f,g,h=M
        R=(a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)
    return R
def pw(M,n):
    if n<0:
        a,b,c,d=M; M=(d,-b,-c,a); n=-n
    R=(1,0,0,1)
    for _ in range(n): R=mul(R,M)
    return R
A=(1,0,2,1); B=(1,-2,0,1); J=(0,1,1,0)
def o(G): return mul(J,G,J)
def word(*runs):  # runs alternate A,B starting with given letter
    letters=runs[0]; R=(1,0,0,1); L=[A,B] if letters=='A' else [B,A]
    for i,n in enumerate(runs[1:]): R=mul(R,pw(L[i%2],n))
    return R
def proj_eq(X,Y):
    return X==Y or X==tuple(-t for t in Y)
for p in (193,2521,3361):
    h=(p-1)//4; Dl=(p,0,0,1); Dp=(1,0,0,p)
    Q=word('A',1,-h)
    assert proj_eq(mul(Dl,Q), mul(word('B',-h,1),Dp)), p
print('Delta Q = (B^-h A) Delta\' ok')
# 3361 comparison
p=3361; Dl=(p,0,0,1)
X=word('A',1,290,29); G=word('A',841,10,29)
print('3361 pair', proj_eq(mul(Dl,X),mul(o(G),Dl)))
# silent pair
X=word('A',1,280,-841); G=word('A',841,-280,-1)
print('3361 silent', proj_eq(mul(Dl,X),mul(o(G),Dl)))
# relative matrix of prefixes
M1=mul(pw(o(word('A',841,10)),1) and (1,0,0,1),(1,0,0,1))
def inv(M): a,b,c,d=M; return (d,-b,-c,a)
F1=word('A',1,290); G1=word('A',841,10); F2=word('A',-29); G2=word('A',-29)
Ma=mul(inv(o(G1)),Dl,F1); Mb=mul(inv(o(G2)),Dl,F2)
print('prefix matrices equal', proj_eq(Ma,Mb), Mb)
for (p,f,g) in ((193,(2,2,13),(26,1,4)),(2521,(2,14,159),(318,7,4)),(2521,(4,22,-158),(158,-22,-4)),(193,(2,5,5),(25,1,10)),(2521,(2,11,29),(319,1,22))):
    Dl=(p,0,0,1)
    print(p,f,g,proj_eq(mul(Dl,word('A',*f)),mul(o(word('A',*g)),Dl)))
```

### chk2.py

```python
# Independent: words W_u, elimination, first layer, §8 tests, BFS-exact S growth comparison.
import sys
from collections import deque
def isprime(n): return n>1 and all(n%q for q in range(2,int(n**.5)+1))
def mul(X,Y):
    a,b,c,d=X; e,f,g,h=Y
    return (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)
A=(1,0,2,1); Ai=(1,0,-2,1); B=(1,-2,0,1); Bi=(1,2,0,1); J=(0,1,1,0)
LET={1:A,-1:Ai,2:B,-2:Bi}
INV={1:Ai,-1:A,2:Bi,-2:B}
def cen(x,p): x%=p; return x-p if x>p//2 else x
def chi(x,p): return 1 if pow(x%p,(p-1)//2,p)==1 else -1
def decompose(M):
    """reduced word of +-M in <A,B> by left-peeling the letter that reduces size"""
    word=[]
    size=lambda X: max(abs(t) for t in X)
    while not (M==(1,0,0,1) or M==(-1,0,0,-1)):
        best=None
        for l in (1,-1,2,-2):
            N=mul(INV[l],M)
            if size(N)<size(M) and (best is None or size(N)<size(best[1])): best=(l,N)
        assert best, M
        word.append(best[0]); M=best[1]
    return word
def vertex(row,p):
    c,d=row[0]%p,row[1]%p
    return None if d==0 else c*pow(2*d,-1,p)%p   # None = infinity
def Wlist(u,p):
    b=cen(pow(4*u,-1,p),p)
    Qu=mul(LET[1] if u>0 else LET[-1],(1,0,0,1))
    Qu=(1,0,0,1)
    for _ in range(abs(u)): Qu=mul(Qu,LET[1 if u>0 else -1])
    for _ in range(abs(b)): Qu=mul(Qu,LET[2 if b>0 else -2])
    Dl=(p,0,0,1); Dpi_num=(p,0,0,1)  # Delta'^{-1} = diag(1,1/p) ~ diag(p,1)/p
    X=mul(mul((p,0,0,1),Qu),(p,0,0,1))  # Delta Q Delta'^{-1} * p
    X=tuple(t//p for t in X); assert all(t%1==0 for t in X)
    G=mul(mul(J,X),J)
    w=decompose(G)
    # compute switch indices from prefix bottom rows
    R=(1,0,0,1); idx=[]; orient=[]
    for i,l in enumerate(w):
        R=mul(R,LET[l])
        if i+1<len(w) and abs(w[i+1])!=abs(l):
            x=vertex((R[2],R[3]),p); assert x is not None and x!=0
            idx.append(cen(x,p)); orient.append(1 if abs(l)==1 else -1)
    assert w and abs(w[0])==1 and abs(w[-1])==2
    return tuple(idx),tuple(orient),G
def eliminate(p,W,rounds=10**9):
    h=(p-1)//4; cur={1,h}; hist=[set(cur)]; born={1:0,h:0}; piv={}
    r=0
    while len(cur)<p-1 and r<rounds:
        r+=1
        add={}
        for x,w in W.items():
            if x in cur: continue
            out=[z for z in w if z not in cur]
            if len(out)==1: add[x]=out[0]
        if not add: return hist,born,piv,'STALL'
        for x,y in add.items():
            assert add.get(y)==x,(p,x,y)
            piv[x]=(y,W[x].index(y)+1,W[y].index(x)+1)
            born[x]=r
        cur|=set(add); hist.append(set(cur))
    return hist,born,piv,'done'
def lt2(W,x,y):
    i,j=W[x],W[y]; r=0
    while r<min(len(i),len(j)) and i[-1-r]==j[-1-r]: r+=1
    return len(i)+len(j)-2*r==2
def first_layer(p):
    h=(p-1)//4; S=set()
    for a in range(1,h+1):
        if h%a==0: S|={a,-a}
    for A1 in range(-4*p,4*p+1):
        if A1%4==1 and A1 and (p-4)%A1==0:
            B1=(p-4)//A1
            if (1-B1)%4==0:
                v=(A1-1)//4; t=(1-B1)//4
                if v and t: S.add(h-v)
    return {cen(x,p) for x in S}
def typeII(p):
    out=set()
    for D0 in range(1,(p+2)//4+1):
        a=1
        while (4*D0*a-1)*a<=p+a:
            for b in range(max(1,p//(4*D0*a)+1),(p+a)//(4*D0*a-1)+1):
                e=4*D0*a*b-p
                if e>0 and (a+b)%e==0: out.add((a,b,(a+b)//e,D0))
            a+=1
    return out
if __name__=='__main__':
    lo,hi=int(sys.argv[1]),int(sys.argv[2])
    bad=[]
    for p in range(lo,hi):
        if p%4!=1 or not isprime(p): continue
        W={}; ok=True
        for u in range(-(p//2),p//2+1):
            if u==0: continue
            idx,orient,G=Wlist(u,p)
            assert all(orient[i]==(1 if i%2==0 else -1) for i in range(len(orient)))
            assert len(idx)%2==1
            W[u]=idx
        hist,born,piv,st=eliminate(p,W)
        fl=hist[1]-hist[0] if len(hist)>1 else set()
        flc=first_layer(p)-hist[0]
        neg=lambda S:{x for x in S if chi(x,p)<0}
        # first-layer description and chars
        if fl!=flc: bad.append((p,'firstlayer',sorted(fl^flc)))
        if neg(hist[1]) if len(hist)>1 else False: bad.append((p,'neg in layer1'))
        # §8: for every round, every opposite-char length-2 pair with latest endpoint x new
        T2=typeII(p)
        found=False
        for r in range(1,len(hist)):
            new=hist[r]-hist[r-1]
            for x in new:
                for z in hist[r]:
                    if z==x or chi(x,p)==chi(z,p): continue
                    if born[z]>r: continue
                    if born[z]==r and z<x and z in new: pass
                    if lt2(W,x,z):
                        found=True
                        y,px,py=piv[x]
                        if (px,py) not in ((1,1),(2,2)): bad.append((p,'pos',x,z,px,py))
            # converse tests at pivots
            for x in new:
                y,px,py=piv[x]
                if chi(x,p)<0 or True:
                    if (px,py)==(1,1):
                        N=abs(x*y); e=4*N-p
                        t1= e>0 and any(N%w==0 and (w+abs(x))%e==0 for w in range(1,N+1))
                        # does x pair (len2, opposite char) with some earlier/simultaneous marked z?
                        act=any(lt2(W,x,z) and chi(x,p)!=chi(z,p) for z in hist[r] if z!=x)
                        if t1 and not act: bad.append((p,'t1 no pair',x))
                    if (px,py)==(2,2):
                        bvar=W[y][0]
                        t2= chi(x,p)!=chi(bvar,p)
                        if t2 and not lt2(W,x,bvar): bad.append((p,'t2 not len2',x,bvar))
        print(p,st,len(hist)-1,'rounds', 'typeII' if T2 else 'noII', 'lt2found' if found else '-', flush=True)
        if bool(T2)!=found: bad.append((p,'II vs found',bool(T2),found))
    print('BAD',bad)
```

### chk3.py

```python
# Independent BFS of the two-hull cell graph for K_U; compare S-growth with elimination (SKEW §7)
import sys
from collections import deque
from fractions import Fraction
from chk2 import isprime, mul, LET, J, cen, Wlist, eliminate
def inv(M): a,b,c,d=M; return (d,-b,-c,a)
OL={l:inv(mul(mul(J,LET[l]),J)) for l in LET}   # o(g)^{-1}
def overlap(M):
    a,b,c,d=M
    pts=[]
    for x,y in ((a,c),(b,d),(a+b,c+d),(a-b,c-d)):
        pts.append(None if y==0 else Fraction(x,y))
    arcs=[lambda t: t is None or t>=1, lambda t: t is None or t<=-1,
          lambda t: t is not None and 0<=t<=1, lambda t: t is not None and -1<=t<=0]
    return not any(all(f(t) for t in pts) for f in arcs)
def pt_of(row,p):
    c,d=row[0]%p,row[1]%p
    return 'inf' if d==0 else c*pow(2*d,-1,p)%p
def moves(v,U,p):
    """v=(row mod p, copy) ; copy in 'A','B','J'. yields (letter, newv)"""
    row,cp=v; x=pt_of(row,p)
    out=[]
    for l in (1,-1,2,-2):
        isA=abs(l)==1
        allowed = cp=='J' or (isA and (cp=='A' or x=='inf')) or ((not isA) and (cp=='B' or x==0))
        if not allowed: continue
        r=(row[0]*LET[l][0]+row[1]*LET[l][2])%p, (row[0]*LET[l][1]+row[1]*LET[l][3])%p
        y=pt_of(r,p)
        if y in U: ncp='J'
        elif y==0: ncp='A'
        elif y=='inf': ncp='B'
        elif x==y: ncp=cp     # loop
        else: ncp='A' if isA else 'B'
        out.append((l,(r,ncp)))
    return out
def norm_row(r,p):
    c,d=r
    if d%p: k=pow(d,-1,p)
    else: k=pow(c,-1,p)
    return ((c*k)%p,(d*k)%p)
def bfs(p,U):
    U=set(x%p for x in U)
    v0=((0,1),'A')
    start=((p,0,0,1),v0,v0)
    seen={start}; dq=deque([start]); at={}
    newf=set(); newg=set()
    while dq:
        M,fv,gv=dq.popleft()
        key=M if M[0]>0 or (M[0]==0 and M[1]>0) else tuple(-t for t in M)
        nf=(norm_row(fv[0],p),fv[1]); ng=(norm_row(gv[0],p),gv[1])
        if key in at:
            of,og=at[key]
            if of!=nf:
                assert of[0]==nf[0]; newf.add(pt_of(nf[0],p))
            if og!=ng:
                assert og[0]==ng[0]; newg.add(pt_of(ng[0],p))
        else: at[key]=(nf,ng)
        fm=[(0,fv)]+moves(fv,U,p); gm=[(0,gv)]+moves(gv,U,p)
        for lf,f2 in fm:
            for lg,g2 in gm:
                if lf==0 and lg==0: continue
                T=M
                if lf: T=mul(T,LET[lf])
                if lg: T=mul(OL[lg],T)
                st=(T,(norm_row(f2[0],p),f2[1]),(norm_row(g2[0],p),g2[1]))
                if st in seen or not overlap(T): continue
                seen.add(st); dq.append(st)
    return {cen(x,p) for x in newf},{cen(x,p) for x in newg},len(seen)
if __name__=='__main__':
    lo,hi=int(sys.argv[1]),int(sys.argv[2])
    for p in range(lo,hi):
        if p%4!=1 or not isprime(p): continue
        W={u:Wlist(u,p)[0] for u in range(-(p//2),p//2+1) if u}
        hist,born,piv,st=eliminate(p,W)
        res=[]
        for r in range(len(hist)-1):
            U=hist[r]
            nf,ng,ns=bfs(p,U)
            el=hist[r+1]-hist[r]
            res.append((r+1,len(el),nf==el,ng==el,ns))
            if nf!=el or ng!=el:
                print('MISMATCH',p,r+1,sorted(nf-el),sorted(el-nf),sorted(ng^el)); break
        print(p,st,[x[:4] for x in res][:3],'... all ok' if all(x[2] and x[3] for x in res) else 'FAIL', 'maxstates',max(x[4] for x in res),flush=True)
```

### chk4.py

```python
# Independent replay of the SKEW §5 upper certificate (U by brute force at 193 / by matrix-checked divisor formula at 2521)
import sys
from chk2 import isprime, mul, LET, J, cen, chi, typeII
import chk3
def inv(M): a,b,c,d=M; return (d,-b,-c,a)
def runs(G,limit):
    """reduced word of G as run list [(letter,exp)], or None if more than `limit` runs"""
    size=lambda X: max(abs(t) for t in X)
    out=[]; M=G
    while not (M==(1,0,0,1) or M==(-1,0,0,-1)):
        best=None
        for l in (1,-1,2,-2):
            N=mul(chk3.inv(LET[l]),M)
            if size(N)<size(M) and (best is None or size(N)<size(best[1])): best=(l,N)
        l,M=best
        if out and out[-1][0]==abs(l): out[-1][1]+= (1 if l>0 else -1)
        else:
            out.append([abs(l),1 if l>0 else -1])
            if len(out)>limit: return None
    return out
def pw(L,n):
    R=(1,0,0,1)
    for _ in range(abs(n)): R=mul(R,LET[L if n>0 else -L])
    return R
def gword(X,p):
    Y=mul(mul((p,0,0,1),X),(1,0,0,p)); assert all(t%p==0 for t in Y)
    Y=tuple(t//p for t in Y)
    return mul(mul(J,Y),J)
def brute_turns(p):
    """all Delta-based f-words A^u B^v A^l (|u|,|l|<=p, |v|<=2p) in Theta whose g-word is 3-run starting A"""
    sil=set(); nons=set(); h=(p-1)//4
    for u in range(-p,p+1):
        if u==0 or u%p==0: continue
        Au=pw(1,u)
        for l in range(-p,p+1):
            if l==0 or l%p==0: continue
            w=-l
            v0=(cen(pow(4*u,-1,p),p)-cen(pow(4*w,-1,p),p))%p
            for v in range(v0-2*p,2*p+1,p):
                if v==0: continue
                X=mul(mul(Au,pw(2,v)),pw(1,l))
                assert X[2]%p==0
                r=runs(gword(X,p),3)
                if r and len(r)==3 and r[0][0]==1:
                    (sil if chi(X[3],p)==1 else nons).add((u,v,l))
    return sil,nons
def formula_turns(p):
    sil=set(); nons=set()
    for n in range((p-1)//5,(p+1)//3+1):
        e=4*n-p
        if e==0: continue
        ds=[d for d in range(1,n+1) if n%d==0]; ds=ds+[-d for d in ds]
        for u in ds:
            for w in ds:
                if u==w or (u-w)%e: continue
                v=(n//u-n//w)//e; assert (n//u-n//w)%e==0
                if v==0: continue
                X=mul(mul(pw(1,u),pw(2,v)),pw(1,-w))
                r=runs(gword(X,p),3)
                assert r and len(r)==3 and r[0][0]==1 and (r[0][1],r[1][1],r[2][1])==(n//u,(u-w)//e,-n//w),(p,u,w,r)
                silent = not (e>0 and u*w<0)
                assert silent == (chi(X[3],p)==1)
                (sil if silent else nons).add((u,v,-w))
    return sil,nons
def Uset(p,sil):
    h=(p-1)//4
    T=set()
    for (u,v,l) in sil: T|={u%p,(-l)%p}
    T|={a%p for a in range(1,h+1) if h%a==0}
    T|={pow(4*x,-1,p) for x in list(T)}
    T|={(-x)%p for x in T}
    return T
if __name__=='__main__':
    for p,D,r,s in ((193,5,5,25),(2521,11,29,319)):
        fs,fn=formula_turns(p)
        if p==193:
            bs,bn=brute_turns(p)
            print('brute==formula',bs==fs,bn==fn,len(bs),len(bn))
        U=Uset(p,fs)
        nf,ng,ns=chk3.bfs(p,U)
        V={x%p for x in nf}
        kept={r%p,(-r)%p,s%p,(-s)%p}
        # paying D>=3
        pay=sorted({D0 for (a,b,d,D0) in typeII(p)})
        print(p,'|U|',len(U),'states',ns,'|V|',len(V),'|Vg|',len(ng),'kept∩(U∪V)',kept&(U|V),'nonsilent 3-run pairs',sorted(fn),'Type II multipliers',pay, flush=True)
```

### chk5.py

```python
import sys
from chk2 import isprime, mul, LET, cen, chi, Wlist, eliminate, lt2, typeII
import chk3, chk4
bad=[]; stats={'t1':0,'t2':0,'early':0,'pairs':0}
lo,hi=int(sys.argv[1]),int(sys.argv[2])
for p in range(lo,hi):
    if p%4!=1 or not isprime(p): continue
    W={u:Wlist(u,p)[0] for u in range(-(p//2),p//2+1) if u}
    hist,born,piv,st=eliminate(p,W)
    allpairs=set()
    for r in range(1,len(hist)):
        new=hist[r]-hist[r-1]
        for x in new:
            y,px,py=piv[x]
            for z in hist[r]:
                if z==x or chi(x,p)==chi(z,p) or not lt2(W,x,z): continue
                allpairs.add(frozenset((x,z)))
                if (px,py)==(1,1):
                    N=abs(x*y); e=4*N-p
                    if not (e>0 and any(N%w==0 and (w+abs(x))%e==0 for w in range(1,N+1))): bad.append((p,'t1 incomplete',x,z))
                    stats['t1']+=1
                elif (px,py)==(2,2):
                    if z!=W[y][0] and born[z]<r: bad.append((p,'t2 z!=b',x,z,W[y][0]))
                    stats['t2']+=1
                else: bad.append((p,'pos',x,z,px,py))
        if r==2:
            for x in new:
                if chi(x,p)<0 and len(W[x])==3:
                    stats['early']+=1
                    if not any(lt2(W,x,z) and chi(z,p)>0 for z in hist[2]): bad.append((p,'early exit fails',x))
    # every length-2 pair == nonsilent 3-run pair, f word = Q_x Q_y^{-1} with centered b
    fs,fn=chk4.formula_turns(p)
    fpairs=set()
    for (u,v,l) in fn:
        w=-l
        bu=cen(pow(4*u,-1,p),p); bw=cen(pow(4*w,-1,p),p)
        if v!=bu-bw: bad.append((p,'v not centered',u,v,l))
        fpairs.add(frozenset((cen(u,p),cen(w,p))))
    stats['pairs']+=len(allpairs)
    if fpairs!=allpairs: bad.append((p,'pairs mismatch',len(fpairs),len(allpairs)))
print(stats,'BAD',bad[:20],len(bad))
```

### chk6.py

```python
import sys
from chk2 import isprime, mul, LET, J, cen, chi, Wlist, eliminate, lt2
import chk4
def lt2pre(W,x,z):
    i,j=W[x],W[z]; r=0
    while r<min(len(i),len(j)) and i[r]==j[r]: r+=1
    return len(i)+len(j)-2*r==2
def Q(u,p):
    b=cen(pow(4*u,-1,p),p); return mul(chk4.pw(1,u),chk4.pw(2,b))
def inv(M): a,b,c,d=M; return (d,-b,-c,a)
if __name__!="__main__": pass
if __name__=="__main__":
    bad=[];n=0;kinds={'suffix':0,'prefix':0}
    for p in range(int(sys.argv[1]),int(sys.argv[2])):
        if p%4!=1 or not isprime(p): continue
        W={u:Wlist(u,p)[0] for u in range(-(p//2),p//2+1) if u}
        hist,born,piv,st=eliminate(p,W,rounds=2)
        h=(p-1)//4
        for x in hist[2]-hist[1]:
            if chi(x,p)>0 or len(W[x])!=3: continue
            n+=1
            suf=[z for z in hist[2] if chi(z,p)>0 and lt2(W,x,z)]
            pre=[z for z in hist[2] if chi(z,p)>0 and lt2pre(W,x,z)]
            if suf: kinds['suffix']+=1; continue
            if not pre: bad.append((p,x,W[x])); continue
            kinds['prefix']+=1
            z=pre[0]
            Y=mul(inv(Q(z,p)),Q(x,p))       # loop at Delta' (infinity)
            # Delta' Y Delta'^{-1} must be integral; second tape word
            Z=mul(mul((1,0,0,p),Y),(p,0,0,1)); assert all(t%p==0 for t in Z)
            Z=tuple(t//p for t in Z); G=mul(mul(J,Z),J)
            rf=chk4.runs(Y,3); rg=chk4.runs(G,3)
            if not (rf and rg and len(rf)==3 and len(rg)==3): bad.append((p,x,z,'not 3-run',rf,rg))
    print('cases',n,kinds,'BAD',bad[:10],len(bad))
```

### chk7.py

```python
from chk2 import cen, chi, Wlist, eliminate, lt2
from chk6 import lt2pre
for p,R in ((2521,5),(3361,2)):
    W={u:Wlist(u,p)[0] for u in range(-(p//2),p//2+1) if u}
    hist,born,piv,st=eliminate(p,W,rounds=R)
    for r in range(1,R+1):
        cur=hist[r]; neg=[x for x in cur if chi(x,p)<0]; pos=[x for x in cur if chi(x,p)>0]
        s=sorted((x,y) for x in neg for y in pos if lt2(W,x,y))
        q=sorted((x,y) for x in neg for y in pos if lt2pre(W,x,y))
        print(p,r,len(cur),len(neg),'suffix',s,'prefix',q)
```

### chk8.py

```python
# S-iteration from P itself (U_f={1}, U_g={h} since tau P = K_{h}); check strict growth to full (SKEW (3))
import sys
from collections import deque
import chk3
from chk2 import isprime, mul, LET, cen
def bfs2(p,Uf,Ug):
    Uf=set(x%p for x in Uf); Ug=set(x%p for x in Ug)
    v0=((0,1),'A'); start=((p,0,0,1),v0,v0)
    seen={start}; dq=deque([start]); at={}; nf=set(); ng=set()
    while dq:
        M,fv,gv=dq.popleft()
        key=M if M[0]>0 or (M[0]==0 and M[1]>0) else tuple(-t for t in M)
        if key in at:
            of,og=at[key]
            if of!=fv: assert of[0]==fv[0]; nf.add(chk3.pt_of(fv[0],p))
            if og!=gv: assert og[0]==gv[0]; ng.add(chk3.pt_of(gv[0],p))
        else: at[key]=(fv,gv)
        for lf,f2 in [(0,fv)]+chk3.moves(fv,Uf,p):
            for lg,g2 in [(0,gv)]+chk3.moves(gv,Ug,p):
                if not lf and not lg: continue
                T=M
                if lf: T=mul(T,LET[lf])
                if lg: T=mul(chk3.OL[lg],T)
                st=(T,(chk3.norm_row(f2[0],p),f2[1]),(chk3.norm_row(g2[0],p),g2[1]))
                if st in seen or not chk3.overlap(T): continue
                seen.add(st); dq.append(st)
    return nf,ng
for p in range(int(sys.argv[1]),int(sys.argv[2])):
    if p%4!=1 or not isprime(p): continue
    h=(p-1)//4; Uf={1}; Ug={h}; r=0; sizes=[]
    while len(Uf)<p-1 or len(Ug)<p-1:
        nf,ng=bfs2(p,Uf,Ug); r+=1
        if not (nf-Uf) and not (ng-Ug): print(p,'STALL',r,len(Uf),len(Ug)); break
        Uf|=nf; Ug|=ng; sizes.append(len(Uf))
    print(p,'rounds',r,'final',len(Uf),len(Ug),sizes[:4],flush=True)
```
