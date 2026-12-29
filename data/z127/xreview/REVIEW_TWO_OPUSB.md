# REVIEW_TWO_OPUSB — hostile cross-model review of z127 TWO at `1dd8894fa`

Reviewer: Claude Opus (side agent z127-rtwob), independent of the Astra author.
Object: `notes/z127/TWO.md` and `scripts/z127_two.py` as of `1dd8894fa` (diff `446540a69..1dd8894fa` touches only these two files).
**Verdict: ACCEPT-WITH-FIXES.** No CLAIMED proof or disproof of ES, and no major flaw. All main deductions hold.
Triage **NULL** (structural, conditional on the hypothetical `r>1`) and STATUS delta **none** are both endorsed.

## 1. Coverage
**Checked by hand, line by line:** §1 (1) in both directions, the equality/localization clause, `h≤r`, `j=2` for `p≢1 (32)`
(checked against COST (5) and COST (8) as written in `notes/z123/COST.md` §§2,4), the `h=r` corollary, and the STARS §6/A—D route.
§2: validity of the states `B_c` and `U_a` (units, `1 mod 4`, `p∤4c+1`), both edges of (3) under MIN (2), the depth-5/9
displacement arguments, and the "not terminal" remark. §3: the theorem in both directions (straight/mate impossible,
straight/selector gives Type II, crossed edge ⟺ (4) via complement), `Y=HQ−9bc`, `d,d′≡2 (3)`, `C≤2(p+1)/7`, `Q<3p`, `Y<p`,
the Jacobi computation `(p/G)=−1`, `p∤GQH`, and the depth-3/5/7/9 label bounds (the `E₂₃` identity checked numerically,
not re-derived symbolically). §4: (6) ⇒ crossed one or (4); (7) sufficiency and necessity, including the valuation claims
`m | 4 lcm(b,c)` and "every product-`9w` crossed one needs modulus divisible by `3m`"; the decomposition `e=Gl/h`; (8) ⇔
`4kΔ≡−p (mod j)`, the reduction `Δ=Za/f`, and the Egyptian-fraction exactness for Type II at `pH`, II at `Y` and I at `Y`
(including "A,B|H impossible since 2H<G" and the p-unit argument for n). §5: the gap paragraph, including the `a=w/w′`
non-shrinking argument (`a≡1 (G)`, `a≥4H`, `16l≡1`, `l=H/4`, the mod-3 contradiction).

**Independent replay** (own engine, not derived from the author's code; appendix): `mktemp -d`, `ulimit -v 1000000`,
`uv run --offline --no-project`, one process, each run under 12 s.
* R1 (sweep): all 1690 primes `p≡1 (24)`, `97≤p≤150000`, all `b≤c≤100`, `b,c≡1 (3)`. There are 8567 hits of (6), of which 3271
  have `G≡2 (3)`; a crossed one exists at every one of them. 5296 hits of (4). At each hit every assertion of §3 holds: the
  bounds, the Jacobi symbol, `d=KQ−9b`, `d′=LQ−9c`, `Y=HQ−9w`. For up to 9 ordered start pairs `(u,u′)` with `u,M/u≡1 (3)`
  (32774 word pairs) the words (5) satisfy the following: `HF=GH` by explicit 2×2 products; every rectangle entry (computed by the
  TILT recurrence with boundary row `E_{−1,j}=pK(b₂..b_j)`, not by the author's continuant products) is positive and a p-unit; depth
  5,7 ≥6 and depth 3,9 ≥4; `(E₄₁,E₅₁,E₄₂,E₂₂,E₃₂,E₃₁,E₁₂,E₂₁)=(6c,G,Q,R,2m,4c+1,2d,2(c+1))`; the `E₂₃` identity holds. **The MIN §2
  states read off eight cells** (`(1,0),(0,1),(2,1),(4,1),(5,2),(5,4),(6,5),(5,6)`) equal `T_u,T_s,U_{c+1},B_c,B_b,U_{b+1},T_{u′},T_{s′}`
  exactly, and each of the 5 walk edges passes MIN (2) with the stated q and colour. This cross-validates (3)–(5) between the word
  and graph models.
* R1 (continued): (7)'s existence equals "N has a divisor ≡−1 mod 3m" at all 5296 hits (914 positive). That in turn equals a
  **brute-force** search over all ordered `(u,v)`, `uv=9w`, `p∤uv`, for a crossed red `T_u—T_v` (both selector choices) at
  all 8567 (6)-hits. (8) budgets non-empty ⟺ the corresponding exact Egyptian-fraction type exists, at all 5296 hits. The
  Egyptian side was obtained by enumerating every divisor of `(pH)²`, `(pY)²` and classifying p-divisibility. As claimed,
  `G/(pH)` never has a solution with 0 or 2 p-denominators.
* R2: every `p≡1 (24)` prime `<900` with `b,c≤2p` (no upper bound imposed): 33 hits of (4) and no violation of `C≤2(p+1)/7`.
  **The bound is sharp:** at `p=97, b=c=28, G=223=8C−1, Q=127=8C−p, Y=56=2C`.
* R3: the claim "b=c=1: a miss means every prime factor of p+36 is 1 mod 3" at every `p≡1 (24)` prime `<300000` that has a (4)
  hit at `b=c=1`: 564 agree and 0 disagree.
* R4: all five table rows are replayed exactly: `τ(M)²` ordered pairs, Q, m, the (7)/(8) witnesses and the "none" at 14281, a
  Type II at each listed offset, the 37321 exit `4/p=1/9380+1/1759152+1/2297865912720` as an exact `Fraction`
  (Type I: only the last denominator is divisible by p), and `895·19/179=95≡−1 (96)`, `≢−1 (192)`.
* R5 (upstream inputs to §1): the COST (5) words at 30 primes `≡9 (16)` and the COST (8) words at all 132 primes `≡17 (32)` below
  20000. In each case `HF=GH`, all entries are positive units, the winding is 2, and the last undoubled G power is 1.
* The author script replays as documented (0.08 s; output matches the table).

**Not checked:** the upstream inputs TILT §§1,3,4, MIN §§1–3 (graph dictionary, reversal, layer matching), EISEN/SWITCH
realization, and STARS §6, except as consumed above. Not checked either: the symbolic derivation of the `E₂₃` identity
(numerical only), any prime with `r>1` (none is known, so the §1–§3 forcing statements are untestable numerically), and
priority/novelty of the `p+36bc` family (no priority is claimed).

## 2. Substance: the main deductions
* **§1 (1).** Correct. An interior A at depth `4k+1` splits into an approach (so `k≥h`, and k is odd, else the suffix is a cheaper odd
  return) and an even return of winding `r−k≥j` that starts at A. The converse is concatenation at A. The colours match
  (depth `4h+1≡1 (4)`, red next) and the state is the same (`ε=+1`). Localization at equality follows from `k≥h`, `r−k≥j`. `h≤r`
  is the blue `q=1` edge `T_u—A`, which always exists. `j=2` for `p≢1 (32)` is correct from COST (5)/(8) (replayed in R5).
  `h=r` when `j=2` and there is no interior A: from `r<h+2`, `h≤r` and parity. Sound.
* **§2.** Correct. `B_c, U_a` are legitimate states, and (3) passes MIN (2) (replayed). Displacing by a multiple of 8 preserves odd
  parity. The depth-1 exclusion uses `z≡2 (3)`.
* **§3 Theorem.** Correct and sharp. The three-way case analysis is complete. Straight+mate needs `q≥8C−1>3(b+c)`.
  Straight+selector gives `q≡1 (3)`, `q|b+c`, `b,c|(p+q)/4`, which is Type II. Crossed+selector complements to crossed+mate,
  which is ⟺ (4). The size bounds, `(p/G)=−1` and the exact-cost lifts (5) are all confirmed (R1, R2). The Jacobi remark
  correctly places the family on the "needs a nonresidue factor" side of F1.
* **§4.** (6)'s dichotomy by `G mod 3` is correct. That (7) is exact for the existence of a product-`9w` crossed one is correct
  and confirmed by brute force. The (8) equivalences are correct and exact. The closing claim "H,Y≡2 (3) so 9 is not paid
  automatically" is correct.
* **§5 gap.** The non-shrinking argument is correct. The paragraph correctly asserts nothing forced.

## 3. Required fixes (by location)
1. **§4, "in every common class mod m, all the divisors of G and Q in that class have one and the same sign mod 3".** As
   written, this is false for classes containing divisors of only one of G, Q: (7) imposes nothing there. State it pairwise: *for all
   `h|G, l|Q` with `h≡l (m)`, `h≡l (3)`*. Equivalently: in every class mod m that meets **both** divisor sets, all of those
   divisors share one sign.
2. **Notation overload (form; it impedes line-by-line checking).** G is both a tape and the divisor in (4). H is both MIN's matrix
   `[0,1;p,0]` and `(G+1)/4`. h and j are §1 prices but also the divisor in (7) and the modulus in (8). k is an odd index (§1),
   `(K+1)/3` (5) and the multiplier in (8). m is `(d+Q)/3` and `4w/t₀`. L is `H/b`, while elsewhere it means `4ν`. t and s are
   reused in (8). At minimum, rename the divisor pair (e.g. `Γ, Q`) or consistently write "tape G". Rename the §1 prices (e.g.
   `h_A, j_A`) so (1) cannot be confused with (7)/(8).
3. **§0 Label/Review.** Replace "no independent replay yet" with a pointer to this review, scoped to the coverage in §1.
4. **§0 Result wording.** "no middle 4" should say "no label 4 (indeed every label ≥6) at depths 5 and 7". "all starts and finishes at 3"
   should say "all ordered start pairs `(u,M/u)`, `u|(p+3)/4`, at both ends".
5. **§4 b=c=1 sentence.** Add the precondition "at a hit of (4) with `b=c=1` (i.e. `p+36` has a divisor `7 mod 12`)". Without
   it the "exactly" fails: with no divisor `3 mod 4` there is a miss even if prime factors `5 mod 12` occur.
6. **F3 screen.** "3537" appears without explanation. Say what it is and cite where it comes from, or drop it.
7. **Recommended, not blocking.**
   * Record that `C≤2(p+1)/7` is attained (`p=97, b=c=28`).
   * In §1 note that COST §2 gives `j=2` directly from a `5 mod 8` divisor of `p+1` or `p+16`. The G tape of COST (4) ends with `U_L=(d,1,1,1)`, i.e. with power 1, so the STARS route is not needed.
   * Have `scripts/z127_two.py` also check the graph states and edges, not only the words. R1 shows this is cheap.

## 4. Scope, labels, falsifiers
The scope is accurate. The note is careful that nothing is supplied at every prime ("No unconditional supply of the matching
edge"; §5 "has not been forced"). The labels are appropriate: PROVED rel. the cited upstream inputs, and §5 is CERTIFIED, now
with an independent replay. The F1–F4 screens are fine. F1 in particular is substantive, since `(p/G)=−1` means no polynomial or square-class identity can
supply (4). Assessment: §§3–4 are a clean reformulation. Under `r>3` the obstruction is "no divisor `≡−1 mod 4 lcm(b,c)` of
`p+36bc` for any `b,c≡1 (3)`". This is the familiar Type II divisor-in-class problem (FRONTIER B1/B2 territory), with the
mod-3 sign now the only gap between winding three and winding one. Calling it **NULL** is right.

## Appendix: replay script (`replay.py`, R1; R2–R5 import it)
Run: `S=$(mktemp -d); (ulimit -v 1000000; timeout 88 uv run --offline --no-project python -B $S/replay.py 150000 100 9)`.
Expected output: `{'primes': 1690, 'hits': 5296, 'pairs': 32774, 'six': 8567, 'six_sixone': 3271, 'eq7': 914, 'egyII': 374, 'egyIIQ': 2523, 'egyIQ': 2720}`.

```python
# Independent replay for z127 TWO (Opus B). Own matrix/recurrence engine, graph-level edge tests,
# brute-force crossed-one and Egyptian-fraction checks.
import sys
from math import gcd, isqrt
from itertools import product
from fractions import Fraction as Fr

def isprime(n):
    if n<2: return False
    for q in range(2, isqrt(n)+1):
        if n%q==0: return False
    return True

def factor(n):
    f={}; q=2
    while q*q<=n:
        while n%q==0: f[q]=f.get(q,0)+1; n//=q
        q+=1
    if n>1: f[n]=f.get(n,0)+1
    return f

def divs_from(f):
    ds=[1]
    for q,e in f.items():
        ds=[d*q**k for d in ds for k in range(e+1)]
    return sorted(ds)

def divs(n): return divs_from(factor(n))

def jacobi(a,n):
    a%=n; r=1
    while a:
        while a%2==0:
            a//=2
            if n%8 in (3,5): r=-r
        a,n=n,a
        if a%4==3 and n%4==3: r=-r
        a%=n
    return r if n==1 else 0

def mat(word):  # undoubled powers, alternating A^t, B^t from A
    M=[[1,0],[0,1]]
    for i,t in enumerate(word):
        X=[[1,0],[2*t,1]] if i%2==0 else [[1,-2*t],[0,1]]
        M=[[sum(M[r][k]*X[k][c] for k in range(2)) for c in range(2)] for r in range(2)]
    return M

def mm(X,Y): return [[sum(X[r][k]*Y[k][c] for k in range(2)) for c in range(2)] for r in range(2)]

def rect(F,G,p):
    a=[2*x for x in F]; b=[2*x for x in G]
    n,m=len(a)-1,len(b)-1
    # K prefix along g, and deleted-first
    def Kseq(dig):
        K=[1]; prev=0
        for t in dig:
            K.append(t*K[-1]-(K[-2] if len(K)>1 else 0))
        return K  # K[j]=K(dig[:j])
    Kb=Kseq(b); Kb2=[0]+Kseq(b[1:])  # Kb2[j]=K(b[1:j]) for j>=1, 0 for j=0
    E={}
    for j in range(m+1):
        E[(-1,j)]=p*Kb2[j]; E[(0,j)]=Kb[j]
        for i in range(1,n+1):
            E[(i,j)]=a[i-1]*E[(i-1,j)]-E[(i-2,j)] if i>=2 else a[0]*E[(0,j)]-E[(-1,j)]
    Ka2=[0]+Kseq(a[1:])
    for i in range(-1,n+1):
        if i>=0: E[(i,-1)]=p*Ka2[i]
    return E,n,m

def state(E,i,j):
    s=i+j; d=E[(i,j)]; assert d%2==0; u=d//2
    if i%2==1: x,y=E[(i-1,j)],E[(i,j-1)]
    else: x,y=E[(i,j-1)],E[(i-1,j)]
    eps=(-1)**((s-1)//2)
    return (u,(eps*x)%(4*u),(eps*y)%(4*u))

def edge(p,S1,S2,q,color):
    (u,z,w),(v,Z,W)=S1,S2
    if color=='red' and q%4!=3: return False
    if color=='blue' and q%4!=1: return False
    b=-q if color=='red' else q
    div=((u+v)%q==0) or ((p+4*u*v)%q==0)
    sel=(b%(4*u),b%(4*v)) in ((z,Z),(w,W))
    return div and sel

def check_hit(p,b,c,G,maxpairs,stats):
    w=b*c; N=p+36*w; Q=N//G; H=(G+1)//4
    M=(p+3)//4; C=max(b,c)
    Y=(p+Q)//4
    assert (p+Q)%4==0 and Y%c==0 and Y%b==0
    d,dp=Y//c,Y//b; K,L=H//c,H//b
    assert d%3==2 and dp%3==2 and d>=2 and dp>=2 and Q%12==7
    assert 7*C<=2*(p+1) and Y<p and Q<3*p and G%p and Q%p and H%p
    assert jacobi(p,G)==-1
    assert d==K*Q-9*b and dp==L*Q-9*c and Y==H*Q-9*w
    us=[u for u in divs(M) if u%3==1 and (M//u)%3==1]
    pairs=list(product(us,repeat=2))[:maxpairs]
    for (u,up) in pairs:
        s,sp=M//u,M//up
        v=(s+c+1)//3; t=(u+d)//3; k=(K+1)//3
        vp=(sp+b+1)//3; tp=(up+dp)//3; kp=(L+1)//3
        for z in (s+c+1,u+d,K+1,sp+b+1,up+dp,L+1): assert z%3==0
        F=(u,v,1,1,k,tp,sp); Gt=(s,t,kp,1,1,vp,up)
        assert min(F+Gt)>0
        MF,MG=mat(F),mat(Gt); Hm=[[0,1],[p,0]]
        assert mm(Hm,MF)==mm(MG,Hm)
        E,n,m=rect(F,Gt,p)
        assert n==6 and m==6 and E[(6,6)]==1
        for i in range(7):
            for j in range(7):
                e=E[(i,j)]; assert e>0 and e%p
                if i+j in (5,7): assert e>=6
                if i+j in (3,9): assert e>=4
        R=(4*d+Q)//3; mm_=(d+Q)//3
        assert (E[(4,1)],E[(5,1)],E[(4,2)],E[(2,2)],E[(3,2)],E[(3,1)],E[(1,2)],E[(2,1)])==(6*c,G,Q,R,2*mm_,4*c+1,2*d,2*(c+1))
        assert 9*Q*(kp*R-c-1)==4*d*dp+36*Y+Q*(4*d+dp+Q-9) and E[(2,3)]==2*(kp*R-c-1)
        # states vs graph model
        Bc=(3*c,(p*pow(4*c+1,-1,12*c))%(12*c),(4*c+1)%(12*c))
        Bb=(3*b,(p*pow(4*b+1,-1,12*b))%(12*b),(4*b+1)%(12*b))
        Uc=(c+1,(-p*pow(3,-1,4*(c+1)))%(4*(c+1)),(-3)%(4*(c+1)))
        Ub=(b+1,(-p*pow(3,-1,4*(b+1)))%(4*(b+1)),(-3)%(4*(b+1)))
        Tu=(u,1%(4*u),p%(4*u)); Tup=(up,1%(4*up),p%(4*up))
        st={(1,0):Tu,(0,1):(s,1%(4*s),p%(4*s)),(2,1):Uc,(4,1):Bc,(5,2):Bb,(5,4):Ub,(6,5):Tup,(5,6):(sp,1%(4*sp),p%(4*sp))}
        for cell,S in st.items():
            got=state(E,*cell)
            assert got==S,(p,b,c,G,u,up,cell,got,S)
        # also mate*selector = p
        for S in st.values(): assert (S[1]*S[2]-p)%(4*S[0])==0 and S[1]%4==1
        walk=[Tu,Uc,Bc,Bb,Ub,Tup]; qs=[3,4*c+1,G,4*b+1,3]
        for e_,(S1,S2,q) in enumerate(zip(walk,walk[1:],qs)):
            assert edge(p,S1,S2,q,'red' if e_%2==0 else 'blue')
        stats['pairs']+=1
    return True

def crossed_one_brute(p,w):
    N=p+36*w; DN=divs(N); found=False
    for u in divs(9*w):
        v=9*w//u
        if u%p==0 or v%p==0: continue
        for q in DN:
            if q%4!=3: continue
            if ((-q)%(4*u),(-q)%(4*v)) in (((1)%(4*u),(1)%(4*v)),(p%(4*u),p%(4*v))):
                return True
    return False

def egypt(num,den,p):
    # all (x,y) with num/den=1/x+1/y: (num x-den)(num y-den)=den^2; classify p-divisibility counts
    types=set()
    fden=factor(den//p); fden[p]=fden.get(p,0)+1; f2={q:2*e for q,e in fden.items()}
    for dd in divs_from(f2):
        if (dd+den)%num==0 and (den*den//dd+den)%num==0:
            x=(dd+den)//num; y=(den*den//dd+den)//num
            assert Fr(1,x)+Fr(1,y)==Fr(num,den)
            types.add((x%p==0)+(y%p==0))
    return types

def budget(Z,j,k,w):
    return [(t,s) for t in divs(Z*Z//w) for s in divs(w) if (k*t-9*s)%j==0]

def main(P,CMAX,maxpairs):
    stats=dict(primes=0,hits=0,pairs=0,six=0,six_sixone=0,eq7=0,egyII=0,egyIIQ=0,egyIQ=0)
    for p in range(97,P+1,24):
        if not isprime(p): continue
        stats['primes']+=1
        for b in range(1,CMAX+1,3):
            for c in range(b,CMAX+1,3):
                w=b*c
                if w%p==0: continue
                N=p+36*w
                from math import lcm
                l4=4*lcm(b,c)
                for G in divs(N):
                    if (G+1)%l4: continue
                    # (6) hit
                    stats['six']+=1
                    t0=max(a for a in divs(w) if w%(a*a)==0); m=4*w//t0
                    direct=any((e+1)%(3*m)==0 for e in divs(N))
                    brute=crossed_one_brute(p,w)
                    assert direct==brute,(p,b,c,G)
                    if G%3==2:
                        stats['six_sixone']+=1
                        assert direct  # crossed one exists
                        continue
                    assert G%12==7
                    stats['hits']+=1
                    Q=N//G; H=(G+1)//4; Y=(p+Q)//4
                    sw=any((h-l)%m==0 and (h-l)%3 for h in divs(G) for l in divs(Q))
                    assert sw==direct,(p,b,c,G)
                    stats['eq7']+=sw
                    check_hit(p,b,c,G,maxpairs,stats)
                    # (8) vs exact Egyptian classification
                    tH=egypt(G,p*H,p); tY=egypt(Q,p*Y,p)
                    assert tH<= {1}, tH   # p | exactly one of x,y always (Type II with pH)
                    assert bool(budget(H,G,1,w))==(1 in tH)
                    assert bool(budget(Y,Q,1,w))==(2 in tY)
                    assert bool(budget(Y,Q,p,w))==(1 in tY)
                    stats['egyII']+=bool(tH); stats['egyIIQ']+=(2 in tY); stats['egyIQ']+=(1 in tY)
    print(stats)

if __name__=='__main__':
    main(int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]))
```
