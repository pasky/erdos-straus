# REVIEW_HALF_OPUSC — independent hostile review of z123 HALF, second round (§5) and update (§6)

Reviewer: Claude Opus (Pi side agent z123-rhalfc), cross-lab review of Astra-authored work.
Commits reviewed: **88ce59e2f** (adds §5; diff `2a56a0ba0..88ce59e2f`) and **62fd522f1** (adds §6, edits §0/F4; diff
`88ce59e2f..62fd522f1`). Final verdict is on **62fd522f1**. §§1–4 are taken as stated (separate reports); only their
interface to §§5–6 is checked. No §7 exists at 62fd522f1; nothing beyond 62fd522f1 is covered.

## Verdict

**ACCEPT-WITH-FIXES** (on 62fd522f1). No CLAIMED proof of ES, no major flaw. One genuine (typo-level) error in a displayed
formula of §6 (R1, fails for d>1, harmless at d=1), plus scope/interface tightenings. Triage **NULL** and STATUS delta
**none** agreed. Label PROVED rel. the cited sections is acceptable for §5 and §6 after R1–R3.

## Required fixes (by location)

* **R1 (§6 "Where the circle closes", sufficiency of (13)) — error.** The printed `v=st/d+(K−1)/4` must be
  `v=st/d+(K−1)/(4d)`. As printed, `4vd−4st+1=d(K−1)+1≠K` for d>1. Counterexample (replayed): p=409, d=2, center
  (U,K)=(17,25), (u,s,t,e)=(26,4,4,7) satisfies (13); printed v=14 gives F=(26,14,3,4,4) whose split matrix is
  `[17,−106;−4,49]` (not even symmetric). Corrected v=11 gives F=(26,11,3,4,4) with split matrix exactly
  `[17,−4;−4,25]`. The note's next identity `4d(ve−s+d)=4ste−4ds+e(K−1)+4d²` already uses the corrected v, so only the
  display is wrong; integrality is by (9a). Nothing at d=1 (López line, 3361 example) is affected.
* **R2 (§5 "Geometric deletion", use of (8)).** (8)/§4 was stated for a packet with the splitting *chosen* in
  {1,D₀} so that `xr,ys≡1 mod 4`. §5 applies it with the *forced* splitting `x=gcd(a′,U)` and, at even n, to the
  hatted matrices whose 1-mod-4 normalisation is the opposite one (actual cells are `σM̂`). The note justifies the sign
  (projective half-turns), but should state in one sentence that §4's construction never uses the particular
  splitting nor the lift sign — only the identity `M̂=B^i M̂′ B^j`, the projective half-turns and the positive cyclic word
  `B^jA^i`. Also say that only the inequality `L(old)≤L(new)+1` (arm new→old appended to a shortest path to the new
  center) plus the upper bound from F′ is needed; and mark the sentence "Starting at the minimum … realizes the
  minimum through its own center" in "Whole-triple test" as proved in the geometric paragraph.
* **R3 (§5 "Why negative quotients…", exterior zero case).** "impossible by the based geometry" needs a precise
  reference, or replace it by the arithmetic one-liner: for a positive word from A to B (or B to A) the off-diagonal
  entries have opposite signs (sign rule of the same paragraph, with dominance), so `pF₁₂=F₂₁` is impossible. (Replayed
  on 20 000 random positive A…B words: always opposite signs.)
* **R4 (§0 Result and F4 row, scope of the 3361 claim).** The 3361 two-stage example has d=1 and is exactly on the
  López b=1 line (`e=3,t=10,u=29`, `et=u+1`). "§6 reaches full Type II there by breaking symmetry" and "in particular
  from a shortest path through (55,18,67) at 3361" should say explicitly that this *recovers López's b=1 solution* and
  supplies no Type II beyond that line at 3361 (the example paragraph already says "rediscovery"; §0/F4 should not read
  stronger than it).
* **R5 (§0 Review line).** Replace "none" by a pointer to this and the other-lab reports.

Optional: §6 proof uses `j` for a B-exponent in the (2,0) case and again for `st/d` in (11) — rename one. At 3361 the
shortestness of the start is simpler to cite as "there is no winding-one symmetric return at 3361 at all" (complete
enumeration below; also the F4 statement that II₁ fails at 3361). In every sampled (1,1) split the quantity `d=te−u`
was positive (362/362 orientations); if this is automatic it removes a hypothesis.

## §5 — line-by-line

* **(2) at both signs.** Correct: x and y are word invariants, and the ratio `x=(K−zy)/(z−Uy)` from the top row of
  `DX=(EYE)M` is homogeneous in M, so scaling by σ changes nothing; coprimality uses only the first column mod p. `a,c`
  odd since all of A,B,D are ≡I mod 2; `gcd(a,z)|p` from `ac−zt=p`. ✓ (and `a=2zh−U, c=2zb−K` re-derived from
  `N̂=B^{−h}M̂B^{−b}`.)
* **Whole-triple test / integrality.** `p+z²=ac−z(t−z)`, so `a|p+z² ⇔ 2a|t−z` (a odd, coprime to z, t−z even). ✓.
  Necessity is trivial (upper-right condition). `M̂′=[a,z;z,c′]` with a>0 positive definite, so the actual `M′=σM̂′` has
  sign σ=(−1)^{n−1}, the parity of winding n−1. ✓
* **Negative quotients.** Checked all branches. h-deletion: `Y₀=I ⇒ p|a ⇒ p|z²`, contradiction ✓; merged `B^{b′+l}` is
  always interior; interior negative ⇒ both diagonals `−σ` by the sign rule ✓; exterior negative (A-merge only) ⇒
  opposite diagonal signs ✓; pure power ⇒ identity ✓; internal zero ⇒ positive winding n−2, wrong sign ✓; exterior zero ⇒
  R3. The sign rule (bottom-left `(−1)^m∏`, bottom-right/top-left omit last/first, upper-right omits both) replayed on
  50 000 random signed alternating words, 0 failures.
* **(5) in hatted form.** Re-derived: `U=2iz−a′, K=2jz−c′, a′c′=UK`, `x=gcd(a′,U)`, `gcd(x,2z)=1 ⇒ r+s=2zk, i=xk,
  j=yk`, all positive independent of σ; hence `b′<b, h′<h` always. ✓ (9) `FF′⁻¹=X′B^jA^iX′⁻¹` is an identity. ✓
* **Iteration preserves shortestness.** Correct given (8) (interface R2). It is a statement about chains from an
  L-minimal start; nothing asserts a successful test exists — correctly scoped.
* **521 example.** Every matrix replayed (F, F′, rev F′, (134,9,1) all satisfy `DF` symmetric with the stated signs;
  `M=[−19,12;12,−35]`, `N̂=[5,2;12,109]`, `b′=−1`, `[5,12;12,133]→[5,2;2,105]`, step-2 `M̂=[−5,2;2,−105]`,
  `N̂=[15,2;2,35]`, both powers 0, terminal `[−15,−2;−2,−35]`; packets `(x,y,r,s,k)=(1,7,5,19,1)`, `(5,35,3,1,1)`,
  `ij=7,175`). **Shortestness independently certified**: the complete list of **symmetric** winding-one returns at 521
  (`p=4us−(u+s)/w`, 16 words) has 14 reduced midpoint cells, none equal to `(−19,±12,−35)`; `[5,2;2,105]≠O=[521,0;0,1]`.
  So costs 3,2,1 ✓.
* **Sweep (falsifier).** Winding 2–4 symmetric returns at 13 primes ≤113 (generated by solving the last exponent,
  bounded prefixes): 168 returns, 930 adjacent pairs, (2) held at all; 216 successful tests, 53 with a negative quotient
  (so §5 strictly extends §3); every output a positive symmetric word of winding n−1 and correct sign; (5) identities and
  `xy≡3 mod 4` at all. Cells are identified by the §1 reduction, which gave the same reduced form at **every** split of
  every word (empirical uniqueness). Using complete symmetric winding-0/1 cell sets: 14 winding-3 starts certified L=3 — all
  outputs avoid O as §5 predicts; 50 winding-2 starts at O — outputs at L=1 cells (trivially). At 3361: no **symmetric** winding-one
  return exists (ordinary asymmetric Type II does exist, e.g. the §6 output); 7 symmetric winding-2 returns found, 0 successful tests — consistent with F4.

## §6 — line-by-line (cost-two asymmetric forcing; 3361 example vs López b=1)

* **(2,0) exclusion.** `d=4uvw−u−w≥2uv>uv`, `K=4dj−4uv+1`, so (9a) ⇔ `d|uv`, impossible. ✓ (Replay: 56 mixed
  midpoints with (9a); all had one B-run on X.)
* **(10), `r=4vd−4st+1`, (9a) ⇔ `d|st`, the identity `a(4vwt−v−t)=…`.** Replayed at every (1,1) algebraic split
  of 362 oriented winding-2 returns (22 primes incl. 193, 2521, 3361): 0 failures; e>0 always.
* **(11).** `qu=pt+d`, `L=uj/t=us/d` integral (`u≡−d mod t`), `qL=pj+s`; these are EISEN (7) with
  `(u,v,w;u′,v′,w′)=(L,t,s;d,j,u)` ✓ (checked against EISEN §6 (7)). Explicit payment, which the note does not display:
  `4/p=1/(dL)+1/(pdj)+1/(ptL)`. All 146 cases with `d|st` gave a valid identity and `L<p`. **No midpoint feasibility
  needed** — confirmed (the 146 include non-midpoint splits).
* **Balanced forcing.** Re-derived: Y ending B ⇒ `y<−1` ⇒ `x∈(0,1)`, excluded (X ending B: x>1; ending A: x≤0); Y pure
  A excluded by opposite signs of X's lower row; X pure A by `y=K/2d>1`; (1,1) A/A: `−x≤2/3`, `y≤3/4` ⇒ `6K≤3U+d`. ✓
  Replay: 22 reduced negative-off-diagonal midpoints in the range `K≤U<2K−d/3`, all mixed `f:B,g:A`.
* **(12) on an odd half.** Lower-row shift `(2d₁,c)→(2d₁−2lc,c)` under `A^{−l}` ✓; so (10) sees `d=lc−d₁, K=c`.
* **3361 example.** Replayed: F=(29,291,2,2,189,10,29) symmetric, `M=[−55,18;18,−67]` reduced, `N=[6749,1688;18,5]`,
  `c=5|3685`, `d=1`, `h′=167`, F′=(29,291,169,10,29) symmetric with reduced midpoint `[673,−2;−2,5]≠O`; `e=3,j=290,
  L=841`; `4/3361=1/841+1/(3361·290)+1/(3361·8410)` exact. L(start)=3 holds since 3361 has **no symmetric** winding-one
  return (complete enumeration; L is defined via symmetric completions JJ*, and asymmetric winding-one returns such as
  the §6 output do exist). "No internal O": checked only under the assumed criterion lower-left ≡0 mod p on all letter
  prefixes of both tapes of F′ (no hit); the retiming-geometry part is not checked.
* **vs López b=1.** The example is d=1, i.e. on López's b=1 (Type A) line (R4). Independent census of the d=1 family
  `p=4s(et−1)−e`: failures among primes ≡1 mod 4 up to 70 000 are exactly **193, 2521, 66529**, matching the note and
  `B1_LINE.md`. So §6 at d=1 is López; at d>1 it is the divisor-form Type II reparametrised. "Where the circle closes"
  honestly states that (13) is Type II again (no supply) — agreed; with R1 the equivalence holds (4 constructed
  instances at d∈{1,2} replayed exactly).

## Coverage and what was not checked

Checked: all §5 and §6 algebra by hand; all displayed numerics; bounded sweeps above (single process, `ulimit -v 2e6`,
each <60 s). Not checked: §§1–4 themselves, the proof of (8), EISEN/MINWIND/THREE geometry (directedness of the axis arm,
cost additivity under insertion, "physical" realisation), uniqueness of the §1 reduction beyond the empirical
all-splits agreement, the retiming claim "no internal O in any retiming", literature priority beyond `B1_LINE.md`.

> **Erratum (3925e10b9 → this commit):** "no winding-one return" at 3361/521 always meant **symmetric** winding-one
> returns (`p=4us−(u+s)/w`, F=rev F); 3361 has ordinary asymmetric Type II solutions. Wording fixed above; no change to
> any verdict or fix.

## Appendix — replay scripts (save in /tmp/halfrev, `uv run --offline --no-project python …`)

### rep.py
```python
import itertools, random, sys
def mul(X,Y): return (X[0]*Y[0]+X[1]*Y[2], X[0]*Y[1]+X[1]*Y[3], X[2]*Y[0]+X[3]*Y[2], X[2]*Y[1]+X[3]*Y[3])
I=(1,0,0,1)
def Ap(n): return (1,0,2*n,1)
def Bp(n): return (1,-2*n,0,1)
def word(F):  # powers from A
    M=I
    for k,e in enumerate(F): M=mul(M, Ap(e) if k%2==0 else Bp(e))
    return M
def Dm(p,M): return (p*M[0],p*M[1],M[2],M[3])
def inv(M): return (M[3],-M[1],-M[2],M[0])  # det 1
def EXE(M): return (M[3],M[2],M[1],M[0])
def letters(F):
    L=[]
    for k,e in enumerate(F): L+= ['A' if k%2==0 else 'B']*e
    return L
def lw(L):
    M=I
    for c in L: M=mul(M,Ap(1) if c=='A' else Bp(1))
    return M
def splitM(p,L,m):
    X=lw(L[:m]); Y=lw(L[m:][::-1])
    return mul(inv(EXE(Y)), Dm(p,X))
def reduce(M):
    a,z,z2,b=M; assert z==z2
    while not (abs(z)<min(abs(a),abs(b))):
        if abs(a)<=abs(b):
            # B^i congruence: z -> z-2 i a
            i=round(z/(2*a)); 
            R=Bp(i)
        else:
            i=round(-z/(2*b)); R=Ap(i)
        T=(R[0],R[2],R[1],R[3]); M=mul(mul(T,M),R); a,z,z2,b=M; assert z==z2
    return (a,z,b)
def runs_to_F(L):
    F=[];prev=None
    for c in L:
        if c==prev: F[-1]+=1
        else: F.append(1); prev=c
    return F
def cells(p,F):
    L=letters(F); return {reduce(splitM(p,L,m)) for m in range(len(L)+1)}
def issym(p,F):
    M=Dm(p,word(F)); return M[1]==M[2], M
```

### ex521.py
```python
import sys; sys.path.insert(0,'/tmp/halfrev')
from rep import *
p=521
for F in [(1,9,5,6,1,36,134),(1,9,5,35,134),(134,35,5,9,1),(134,9,1)]:
    s,M=issym(p,F); print(F,'sym',s,'DF',M,'cells',cells(p,F))
# hatted at (6,1): X0=A B^9 A^5, Y0 = A^134 B^36
X0=word((1,9,5)); Y0=word((134,36))
N=mul(inv(EXE(Y0)),Dm(p,X0)); print('N (sigma=+1)',N)
X=word((1,9,5,6)); Y=word((134,36,1)); print('M',mul(inv(EXE(Y)),Dm(p,X)))
# step 2 on rev F' = (134,35,5,9,1); split (35,5): X0=A^134, Y0 = A^1 B^9
X0=word((134,)); Y0=word((1,9)); N=mul(inv(EXE(Y0)),Dm(p,X0)); print('N step2 (unhatted)',N,'hat',tuple(-v for v in N))
X=word((134,35)); Y=word((1,9,5)); print('M step2',mul(inv(EXE(Y)),Dm(p,X)))
# winding-1 enumeration p=4us-(u+s)/w
W1=[]
for u in range(1,p+2):
    for s in range(1,p+2):
        if 4*u*s-(u+s)>p and 4*u*s-u-s>p: pass
        q=4*u*s-p
        if q<=0: continue
        if (u+s)%q==0: W1.append((u,(u+s)//q,s))
        if 4*u*s - (u+s) > p and 4*u*s > p+ (u+s): 
            if 4*u*s-p>u+s: break
print('winding-1 words',W1)
C1=set()
for F in W1:
    s,_=issym(p,F); assert s
    c=cells(p,F); assert len(c)==1, c; C1|=c
print('W1 cells',C1)
init=(-19,12,-35)
def variants(c): a,z,b=c; return {(a,z,b),(a,-z,b),(b,z,a),(b,-z,a)}
print('initial in W1 cells?', bool(variants(init)&{v for c in C1 for v in variants(c)}))
print('O cell',cells(p,()), ' [5,2,105] is O?', (5,2,105) in variants(list(cells(p,()))[0]))
```

### sweep.py
```python
import sys, itertools, math, random; sys.path.insert(0,'/tmp/halfrev')
from rep import *
def W1cells(p):
    C=set()
    for u in range(1,p+2):
        smax=(p+u)//(4*u-1)
        for s in range(1,smax+1):
            q=4*u*s-p
            if q>0 and (u+s)%q==0:
                F=(u,(u+s)//q,s); assert issym(p,F)[0]; C|=cells(p,F)
    return C
def var(c): a,z,b=c; return {(a,z,b),(a,-z,b)}
def canon(c): return min(var(c))
def gen(p,n,E):
    # prefixes A^e1 B^e2 ... B^e_{2n}, solve last A exponent
    for ex in itertools.product(range(1,E+1),repeat=2*n):
        W=word(ex)
        num=p*W[1]-W[2]; den=2*W[3]
        if den!=0 and num%den==0 and num//den>0:
            yield tuple(ex)+(num//den,)
stats=dict(F=0,pairs=0,del_=0,negq=0,bad=0,oldO=0,newO=0,trans=0,y0I=0)
primes=[13,17,29,37,41,53,61,73,89,97,101,109,113]
for p in primes:
    C1={canon(c) for c in W1cells(p)}; O=canon((p,0,1))
    for n,E in [(2,7),(3,4),(4,3)]:
        for F in gen(p,n,E):
            s,DF=issym(p,F); assert s
            sg=1 if DF[0]>0 else -1
            assert (DF[0]>0)==(DF[3]>0) and sg==(-1)**n
            stats['F']+=1
            for G in (F, F[::-1]):
                assert issym(p,G)[0]
                # pairs B^b A^h at positions k (B), k+1 (A), k odd
                for k in range(1,len(G)-1,2):
                    b,h=G[k],G[k+1]
                    X0=word(G[:k]); Y0=word(G[k+2:][::-1])
                    N=mul(inv(EXE(Y0)),Dm(p,X0)); sig=(-1)**(n+1)
                    a,t,z,c=[sig*v for v in N]
                    M=[sig*v for v in mul(mul(Bp(h),N),Bp(b))]
                    U,K=-M[0],-M[3]; assert M[1]==M[2]==z
                    stats['pairs']+=1
                    if not (z>0 and a>0 and c>0 and U>0 and K>0 and math.gcd(z,p)==1 and a==2*z*h-U and c==2*z*b-K and a*c==p+z*t):
                        stats['bad']+=1; print('(2) fail',p,G,k,(a,t,z,c,U,K)); continue
                    for mode in ('h','b'):
                        d=a if mode=='h' else c
                        if (p+z*z)%d: continue
                        if mode=='h': hp=0; bp=(t-z)//(2*a); assert (t-z)%(2*a)==0
                        else: bp=0; hp=(t-z)//(2*c); assert (t-z)%(2*c)==0
                        stats['del_']+=1
                        if bp<0 or hp<0: stats['negq']+=1
                        Gn=list(G); Gn[k]=bp; Gn[k+1]=hp
                        # merge zeros / build letters
                        L=[]
                        for kk,e in enumerate(Gn):
                            assert e>=0 or kk in (k,k+1)
                            L.append(('A' if kk%2==0 else 'B',e))
                        # collapse: combine signed exponents of like letters after removing zeros
                        out=[]
                        for ch,e in L:
                            if e==0: continue
                            if out and out[-1][0]==ch: out[-1][1]+=e
                            else: out.append([ch,e])
                        # iterative zero removal
                        changed=True
                        while changed:
                            changed=False; o2=[]
                            for ch,e in out:
                                if e==0: changed=True; continue
                                if o2 and o2[-1][0]==ch: o2[-1][1]+=e; changed=True
                                else: o2.append([ch,e])
                            out=o2
                        ok = all(e>0 for _,e in out) and (not out or (out[0][0]=='A' and out[-1][0]=='A'))
                        Fp=tuple(e for _,e in out)
                        Mp=word(Fp) if out else I
                        nB=sum(1 for ch,_ in out if ch=='B')
                        s2,DF2=issym(p,Fp)
                        # check product identity regardless
                        if not ok or not s2 or nB!=n-1 or (DF2[0]>0)!=((-1)**(n-1)>0):
                            stats['bad']+=1; print('deletion fail',p,G,k,mode,bp,hp,out); continue
                        # (5)
                        Mh=[a,z,z,c-2*z*bp] if mode=='h' else [a-2*hp*z,z,z,c]
                        ap,cp=Mh[0],Mh[3]; x=math.gcd(ap,U); r,s_=ap//x,U//x; y=K//r
                        assert K%r==0 and cp==y*s_ and (r+s_)%(2*z)==0
                        kk_=(r+s_)//(2*z); assert b-bp==y*kk_ and h-hp==x*kk_ and kk_>0 and (x*y)%4==3
                        # cells and (8) falsifier
                        co=cells(p,G); cn=cells(p,Fp)
                        assert len(co)==1 and len(cn)==1
                        co=canon(co.pop()); cn=canon(cn.pop())
                        stats['trans']+=1
                        if co==O:
                            stats['oldO']+=1
                            if cn not in C1: stats['bad']+=1; print('(8) fail oldO',p,G,Fp)
                        if cn==O:
                            stats['newO']+=1
                            if co not in C1: stats['bad']+=1; print('(8) fail newO',p,G,Fp)
                        if n-1==1 and cn not in C1: stats['bad']+=1; print('W1 cell missing',p,Fp)
print(stats)
# A..B positive words: off-diagonals opposite sign?
random.seed(1); bad=0
for _ in range(20000):
    m=random.randint(1,4); F=[random.randint(1,6) for _ in range(2*m)]
    W=word(F)
    if W[1]*W[2]>=0: bad+=1
    G=[random.randint(1,6) for _ in range(2*m+1)]
    # B..B : shift - prepend letter B: word starting with B = A^0 B ...
    W2=word([0]+G)
    for p in (13,101,521):
        if p*W2[1]==W2[2]: bad+=1; print('BB sym',G,p)
print('A..B same-sign count',bad)
```

### extra.py
```python
import sys, random, math, itertools; sys.path.insert(0,'/tmp/halfrev')
from rep import *
random.seed(7); bad=0; N=0
sgn=lambda v:(v>0)-(v<0)
for _ in range(50000):
    m=random.randint(0,5)
    ex=[random.choice([-1,1])*random.randint(1,7) for _ in range(2*m+1)]
    W=word(ex); S=[sgn(e) for e in ex]; pr=lambda L: math.prod(L) if L else 1
    exp_bl=(-1)**m*pr(S); exp_br=(-1)**m*pr(S[:-1]); exp_tl=(-1)**m*pr(S[1:])
    ok = sgn(W[2])==exp_bl and (m==0 and W[0]>0 and W[3]>0 or m>0 and sgn(W[3])==exp_br and sgn(W[0])==exp_tl and sgn(W[1])==(-1)**m*pr(S[1:-1]))
    N+=1; bad+= not ok
print('sign rule tests',N,'fail',bad)
p=3361
w1=[(u,s) for u in range(1,p+2) for s in range(1,(p+u)//(4*u-1)+1) if 4*u*s-p>0 and (u+s)%(4*u*s-p)==0]
print('3361 winding-1 returns',w1)
cnt=0; succ=0
for ex in itertools.product(range(1,16),repeat=4):
    W=word(ex); num=p*W[1]-W[2]; den=2*W[3]
    if num%den or num//den<=0: continue
    F=ex+(num//den,); cnt+=1
    for G in (F,F[::-1]):
        for k in (1,3):
            X0=word(G[:k]); Y0=word(G[k+2:][::-1]); Nn=mul(inv(EXE(Y0)),Dm(p,X0))
            a,t,z,c=[-v for v in Nn]
            if (p+z*z)%a==0 or (p+z*z)%c==0: succ+=1; print('success!',G,k)
print('3361 winding-2 returns found',cnt,'successful tests',succ)
```

### s6.py
```python
import sys, itertools, math
from fractions import Fraction as Fr
sys.path.insert(0,'/tmp/halfrev')
from rep import *
p=3361
X=(29,291,2,2); Y=(29,10,189)
F=X+tuple(reversed(Y)); print('F',F,'sym',issym(p,F)[0])
Mx=mul(inv(EXE(word(Y))),Dm(p,word(X))); print('M',Mx, 'reduced', reduce(Mx), 'cells',cells(p,F))
X0=word((29,291,2)); Y0=word((29,10)); N=mul(inv(EXE(Y0)),Dm(p,X0)); print('N',N)
a,t,z,c=N; print('c|p+z^2',(p+z*z)%c==0,'hprime',(t-z)/(2*c), 'd',2*5-9)
Fp=(29,291,169,10,29); print('Fp sym',issym(p,Fp)[0],'cells',cells(p,Fp),'O',cells(p,()))
# lower-left of prefixes ≡0 mod p (assumed O-visit criterion)
for G in (Fp,Fp[::-1]):
    L=letters(G); hits=[m for m in range(1,len(L)) if lw(L[:m])[2]%p==0]
    print('internal prefixes with lower-left ≡0 mod p:',hits)
u,v,w,tt,s=Fp; e=4*u*s-p; d=tt*e-u; print('e,d',e,d,'d|st',(s*tt)%d==0)
j=s*tt//d; Lx=u*s//d; print('j,L',j,Lx)
f=(Lx,tt,s); g=(d,j,u)
print('EISEN(7)', tt*s==j*d, tt*Lx==j*u, p*j==4*Lx*tt*s-Lx-s)
print('ES', Fr(4,p)==Fr(1,d*Lx)+Fr(1,p*d*j)+Fr(1,p*tt*Lx), (d*Lx,p*d*j,p*tt*Lx))
print('Lopez d=1 line: e,t,u+1', e, tt, e*tt==u+1)
```

### s6sweep2.py
```python
import sys, itertools, math
from fractions import Fraction as Fr
sys.path.insert(0,'/tmp/halfrev')
from rep import *
def gen(p,n,E):
    for ex in itertools.product(range(1,E+1),repeat=2*n):
        W=word(ex); num=p*W[1]-W[2]; den=2*W[3]
        if den and num%den==0 and num//den>0: yield tuple(ex)+(num//den,)
st=dict(F=0,ten_bad=0,eneg=0,dpos=0,typeII=0,es_bad=0,aid_bad=0,bal=0,bal_bad=0,mixed=0,red_multi=0,c9a=0,c9a_bad=0)
primes=[13,17,29,37,41,53,61,73,89,97,101,109,113,137,149,157,173,181,193,197,2521,3361]
for p in primes:
    for F in gen(p,2,10 if p<1000 else 14):
        for G in (F,F[::-1]):
            st['F']+=1
            u,v,w,t,s=G; e=4*u*s-p; a=v*e-s; d=t*e-u; r=4*t*a-4*u*v+1
            if e<=0: st['eneg']+=1
            Xm=word((u,v)); Ym=word((s,t,w)); M=mul(inv(EXE(Ym)),Dm(p,Xm))
            if M!=(-e+4*w*d,2*a-2*w*r,-2*d,r) or w*r!=a+d or r!=4*v*d-4*s*t+1: st['ten_bad']+=1
            if a*(4*v*w*t-v-t)!=4*u*v*v*w-u*v-v*w+s*t or a<=0: st['aid_bad']+=1
            if d>0:
                st['dpos']+=1
                # (9a) at algebraic split <=> d|st
                if ((r-1)%(4*d)==0)!=((s*t)%d==0): st['c9a_bad']+=1
                if (s*t)%d==0:
                    st['typeII']+=1; j=s*t//d; L=u*s//d
                    ok = (u*s)%d==0 and t*s==j*d and t*L==j*u and p*j==4*L*t*s-L-s and Fr(4,p)==Fr(1,d*L)+Fr(1,p*d*j)+Fr(1,p*t*L) and L<p
                    if not ok: st['es_bad']+=1; print('ES bad',p,G)
            # balanced forcing at actual reduced midpoint split with negative offdiag
            Ls=letters(G); reds=[m for m in range(len(Ls)+1) if (lambda M: abs(M[1])<min(abs(M[0]),abs(M[3])))(splitM(p,Ls,m))]
            if len(reds)>1: st['red_multi']+=1
            for m in reds:
                P=splitM(p,Ls,m); U,zz,K=P[0],P[1],P[3]
                if zz>=0: continue
                dd=-zz//2
                mixed = Ls[m-1]=='B' and Ls[m]=='A'
                st['mixed']+=mixed; st['negmid']=st.get('negmid',0)+1
                if mixed and (K-1)%(4*dd)==0:
                    nbX=sum(1 for i in range(1,m) if Ls[i]=='B' and Ls[i-1]!='B')+(Ls[0]=='B')
                    st['mix9a']=st.get('mix9a',0)+1
                    if nbX!=1: st['mix9a_bad']=st.get('mix9a_bad',0)+1; print('2,0 case',p,G)
                if K<=U and 3*U<6*K-dd:
                    st['bal']+=1
                    if not mixed: st['bal_bad']+=1; print('balanced not mixed',p,G,P)
print(st)
# (13) sufficiency sweep
bad=0; built=0
for p in [3361,2521,193,1009,4513,66529,409,577,5569]:
    for dd in (1,2,3,5):
        cent=[(U,(p+4*dd*dd)//U) for U in range(1,p+4*dd*dd+1) if (p+4*dd*dd)%U==0]
        cent=[(U,K) for U,K in cent if (K-1)%(4*dd)==0 and 2*dd<min(U,K)]
        for e in range(1,p):
          for t in range(1,p):
            u=e*t-dd
            if u<=0: continue
            if 4*u-e>p: break
            if (p+e)%(4*u): continue
            s=(p+e)//(4*u)
            if True:
                if (s*t)%dd: continue
                for U,K in cent:
                    if (U+e)%(4*dd): bad+=1; continue
                    w=(U+e)//(4*dd); v=s*t//dd+(K-1)//(4*dd)
                    G=(u,v,w,t,s); built+=1
                    Mm=mul(inv(EXE(word((s,t,w)))),Dm(p,word((u,v))))
                    if not issym(p,G)[0] or Mm!=(U,-2*dd,-2*dd,K): bad+=1; print('13 bad',p,dd,G,Mm)
print('(13) built',built,'bad',bad)
```

### lopez.py
```python
B=70000
# Lopez b=1 (d=1) failures among primes 1 mod 4 up to 70000
B=70000; rep=bytearray(B+1)
for e in range(3,B,4):
    for t in range(1,B):
        u=e*t-1
        if 4*u-e>B: break
        s=1
        while True:
            q=4*u*s-e
            if q>B: break
            rep[q]=1; s+=1
sieve=bytearray([1])*(B+1); sieve[0]=sieve[1]=0
for i in range(2,int(B**.5)+1):
    if sieve[i]: sieve[i*i::i]=bytearray(len(sieve[i*i::i]))
print('d=1 failures p≡1(4) ≤70000:',[q for q in range(5,B+1,4) if sieve[q] and not rep[q]])
```
