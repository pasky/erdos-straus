# REVIEW — z127 LIFT (Opus 5.5, hostile cross-lab, reviewer B)

Target: `ef519cb0d:notes/z127/LIFT.md` (the only file in `446540a69..ef519cb0d`; no lane scripts or data were added).
Author: Astra. Reviewer: Opus 5.5 (Claude), independent. Scratch: `mktemp -d` → `/tmp/liftrev.lyu5`; every run single
process, `timeout ≤ 88 s`, peak memory well under 1 GB (`ulimit -v 2000000` on the longest run).

**Verdict: ACCEPT-WITH-FIXES.** There is no CLAIMED proof and no major flaw. Every main deduction I checked by hand holds,
and every finite assertion I replayed holds. The fixes concern scope, labels and wording; none changes a theorem.
**Triage:** I agree with NULL (positive structural transfer, no supply). **STATUS delta:** I agree with none.

## 1. What the note claims, in plain terms

1. §1. At a depth-four prefix `(u,v,w;s)` with `0<y<p`, the terminal refits of shapes `(3,2)` and `(1,4)` are in bijection
   with the factorizations `mL=D=(p−y)/4` subject to one congruence. Each such pair has `(p/P)=−1`.
2. §2. Under `y|s` the same D controls two Type I charges: `w|uD`, which is CORE (11), and `v|bD`, the "second payment".
   §2.1 gives an exact classification (5a) of which supplied oriented Type I triples arise from each charge.
3. §3. On the rigid D state `(4;x,y,4)`, `p+16=xy`, all `(3,2)` refits with `y|s` are given by (6). The second-charge
   refits are given by the divisor search (7) and pay (8). For `h≥1`, (8) is unreachable by literal CORE (11) on any
   `(3,2)` arm, and by literal MIN §9 on any mate arm.
4. §4. For every J there is a CRT progression in which J such refits share one D arm and `e=291`. Each fails the first
   charge and pays the second, with distinct inverse labels, and all join the same noncanonical A arm at exact winding
   three. There is a CONDITIONAL (Dickson) variant. Every such prime has Type II, so its global minimum is one; the note
   states this.
5. §5. A single prime (5867929) where the paid triple's three conventional labels occur on no K4.

## 2. Hand checks, line by line

* **§1 setup.** I derived the E entries from TILT (1) and confirmed them symbolically (§3.1 below):
  * label `2m=2(ty−N)`, neighbours `(4bt−Q, y)` for `(u,v,w;s,t)`;
  * label `2L=2(ly−b)`, neighbours `(P,y)` for `(s;u,v,w,l)`;
  * `y=E₃₁=E₁₃` is common to both lists after the tape exchange.

  The remark about `(5,0)` is correct but vacuous: `(5,0)` does not pass through this cut anyway.
* **Exchange (2).** This follows from the identities `y(x−1)/4=bm+D` and `y(P−1)/4=NL+D` (both verified symbolically). For
  the forward direction, `x>1` gives `l≥1`, hence `P>1` and `t>0`, hence `L>0`, `D>0` and `y<p`. The converse uses
  `st=vw+Cm` with `C>vw`, giving `m≥0`.
  *Precision point (F3):* in the converse, `m=0` holds iff `D=0` iff `y=p`. That is a wrapped, non-unit cut, so this
  branch never arises on an actual return. In the forward direction, `x=1` with `m>0` forces `y>p`. Brute force confirms
  both: 2018 out of 2018 forward cases with `x=1` have `y>p`, and 148 out of 148 converse cases with `m=0` have `y=p`.
* **Unit rectangle for `0<y<p`.**
  * `N≥2uvw` because `2uw≥u+w`;
  * then `2us<p`, `e<p` and `b<p`;
  * `b=Qs−pv` gives `p∤Q`;
  * `p∤y` gives `p∤sN`.

  These are all the axis entries, which suffices modulo p. Correct.
* **(3).** The equivalence of the two congruences needs `gcd(N,y)=gcd(b,y)=1`. I derived both:
  * `gcd(N,B)=gcd(w,B)=1`;
  * `gcd(b,y) | e`, `gcd(b,e) | s` and `gcd(s,e) | p`.

  The note cites only `p∤y`; the argument is complete but terse.
* **Jacobi sign.** The reciprocity argument is correct: `(t/P)=1` from `4t|P−1`, then `pt≡N mod P`, and
  `(N/P)=(−u/Q)=−1`. Confirmed on 855 out of 855 exchange pairs.
* **(4)–(5).**
  * `X_{Qy}=bN` uses `4vN=QB−1` and needs no division hypothesis.
  * Payment iff `Δ|X²` uses `gcd(n,Δ)=1` from `4Δ=jn−1`.
  * The charge equivalences use `D≡uyH (w)` and `D≡bN (v)`.
  * Type I follows from `p∤j`.

  All correct.
* **OBSTRUCT dictionary.** `(R,E,H,m,n,c,d,W)↦(H,N,n,uy,b,w,v,y)` maps every OBSTRUCT §9 line onto (4), including
  `4RE=pH+1`, `k=e`, `l=Qy`, `c=w`, `d=v`, `W=y`. So (5) is exactly OBSTRUCT §9's pair `c|m²R`, `d|n²E` in four-power
  coordinates. The note says so ("not new in isolation"). What is new is the rigid-D placement and the inaccessibility.
* **(5a).**
  * Necessity: `r|w`, `y|a` in the first row; `r|v` in the second.
  * Sufficiency: the explicit prefixes.
  * Normalization to `w=r|D` follows from `4r | p−y`.

  All correct. The `p=173` example replays exactly: `D=42`, `w∤D`, `w|uD`, triple `(50,325,22490)`, `(a,r)=(5,2)`,
  `T₂` at `t=3`, `T₂₁` at `l=5`.
* **(6)–(8).**
  * `X_e=y(U+2h)`.
  * `H=cw−(v−h)`, which gives the first-charge reformulation.
  * `Z=vx−2c=QH` and `H≡2c−v (8v)`.
  * `c≡3 (8)`, hence `y<4v`, hence a unique y per v.
  * `U` odd, hence `H`, `u`, `v` odd.

  All verified.
* **Inaccessibility (§3, "genuinely different").** This is the sharpest claim, and I re-derived it independently.
  * For our triple `(2N, 2HN/v, pHN)` with p-multiple fixed, the two orientations give `(a,r)=(2,v)` and `(2,H)`.
  * The proof that `4v∤n+1` and `4H∤n+1` is correct: `y(n+1)=4vw−1+y` and `1<y<4v`, and `H>n` for `h≥1`.
  * CORE (11) on any `(3,2)` arm, with any label `2m′`, gives `X=u′y′H′` and `Δ=w′H′`. Here `gcd(w′,y′)=1` because
    `y′|B′`; it is not the label-2-specific `y′|w′−1`. Then `y′|a`. Since `y′≡1 (4)`, `y′=1`, so `r|w′` and
    `4r | n+1=4v′w′`, a contradiction. This covers `y′>p` as well.
  * MIN §9 canonical: `X=r₀N′`, `Δ=v′N′`, so `r|v′`, and the same contradiction follows.
  * MIN §9 noncanonical aligned: by MIN (14), `X=t′k′x′` and `Δ=4v′t′²k′`. Then `a=x′/gcd(x′,4v′t′)` is odd, so `a≠2`.

  **Correct.** By (5a) the same argument also shows that LIFT's own first row cannot reach (8). The restriction `h≥1` is
  conservative: at `h=0`, `y≥13`, `H<n` is possible.
* **§4.**
  * `w=37` and `e=8w−y=291`.
  * `H=(291v−2)/5` and `H≡989 mod M·11·41·283`.
  * `U+14=(p+291)/20`, so `u≥1` automatically, because `20H | p+291`.
  * `gcd(H,291)=1` (H ≡ 2 mod 3 and `H≡−2/5 mod 97`).
  * `37∤u` and `37∤H` (`p₀+291≡27`, `989≡27 mod 37`).
  * Dickson local conditions at the v and H primes: 5, 9, 13, 21 and −291, −287, −283, −275 are units because v and H
    are prime to `M·11·41·283`.
  * The exact-cost argument: a middle half-sum of 2 needs a red `A—A`, i.e. `q≡3 (4)` dividing 2 or the prime `p+4`.

  All correct.
* **§6.** The test identity `v=(yH+2)/(8w−y)` is verified. If `w|D`, then `w|uD`, so the first charge pays automatically.
  The phrase "buys the other charge" means this (wording, F6).

## 3. Independent computation (my own engines; none reuse author code)

Scripts are in the appendix and were run with `uv run --offline --no-project --with sympy`.

1. **Symbolic (sympy), `sym.py`:** 17 identities pass as polynomial identities in `u,v,w,s,t,l,p`. They include the three
   labels and four neighbours of both lists, `bN−uvy=D`, both `y(·−1)/4` identities, `ly−b=sP−pC`, `4NC=PB+1`,
   `C=K(v,w,l)/2`, `p+Qy=4bN` and `4vN=QB−1`.
2. **§1 exhaustive, `brute1.py`.** Scope: all four-power prefixes with `0<y<p`, at every prime `p≡1 (4)` with
   `5≤p<230`. That is 8642 prefixes.
   * Every prefix has a positive unit rectangle.
   * In every case, the terminal first lists, the terminal second lists and the divisor prediction (3) coincide.
   * All 855 exchange pairs satisfy (2), both rectangles are positive and unit, and `(p/P)=−1` in every case.
3. **§1 beyond `y<p`, `brute1b.py`.** Scope: `y≤3p`, at every prime `p≡1 (4)` with `p<120`.
   * 2387 forward terminal lists: every case with `x>1` has `y<p`, and all 2018 cases with `x=1` have `y>p`.
   * 517 converse terminal lists: `m≥0` in every case, and all 148 cases with `m=0` have `y=p` and `x=1`.
4. **(5a), `brute2.py`.** Scope: every prime `p≡1 (4)` with `13≤p<160`, and all prefixes with `y|s`.
   * The recorded first-row and second-row hits `(X,n,y,row)` number 146.
   * Independently, I enumerated all oriented Type I data `(X, Δ|X²)` with `X≤2·max recorded X` and applied (5a) for
     every `1≤y<p`. That gives 146 predictions.
   * The two sets are identical.
5. **§3 exhaustive, `brute3.py`.** Scope: every prime `p≡1 (24)` below 100000 (1181 primes), and every split `p+16=xy`
   with `x≡y≡5 (8)` (1246 splits).
   * Brute force over all `(3,2)` lists with tip `b=2` and `y|s` finds 545 refits. Each was checked directly to have the
     state `(4;x,y,4)` and a positive unit rectangle. They match the parametrization (6) exactly.
   * Of these, 118 have `h≥1`. Among them the second charge pays 12 times and the first charge pays 9 times; one pays
     both.
   * The (7) divisor search reproduces the 12 second-charge refits exactly.
   * All 12 triples (8) satisfy the ES identity.
   * In all 24 orientations, `a=2`, `r∈{v,H}` and `4r∤n+1`.
6. **§4 at a genuine J=3 instance, `s4.py` and `s4b.py`.**
   * Checked: `M=1448483400`, `p₀=294344689≡289 (840)`, `gcd(p₀(p₀+4)((p₀+8)/3)((p₀+16)/5),M)=1`, and `37∤p₀+291`.
   * The v-values are `17`, `17+Mod` and `17+2·Mod`, with `Mod=5M·11·41·283`; the `vH` products are pairwise coprime. CRT
     then gives the first prime in the progression, which has 80 digits.
   * For all three refits, the direct E-computation gives `(E₃₂,E₂₂,E₃₁,E₂₁)=(4,x,5,4)` and a unit positive rectangle.
     Also `e=291`, `n=(148v−1)/5`, `37∤u²H` and `v|N`, the triple (8) satisfies the ES identity, and the three
     inverse labels are distinct.
   * The A arm `(1,(s₀+a₀)/3,148;s₀,1036)` has label 2, `x≡1 (4)` and `y_A>1`.
   * **Full closure check:** I built the complete 12-switch return. It consists of the A arm, the straight `q=3` join
     (digits `(3+x_A)/2` and 2), the central digits by TILT (3), and the reversed D arm. For each of the three refits,
     the two-tape matrix equation `DF=(JGJ)D` holds, the whole rectangle is positive and unit, and the corner is 1. So
     the paths really are exact winding three, with odd labels 2 and 4 at the join.
   * Local admissibility holds at every prime dividing the modulus and at every prime below 300.
   * `3107 | (p+63)/4` holds, which is the Type II flagged in the note.
   * The example `p=4648009` replays exactly, and its full return also closes:
     * `D=1162001`, `x=929605`, `e=291`, `N=590988`, `Q=15979`, `H=989`, `n=503`;
     * triple `(1181976, 68763192, 2716701449920188)`;
     * A arm with `a₀=374` and `y_A=221405`.
7. **§5.**
   * The author's script passes. I added a sentinel print to confirm that it really executes.
   * Independently, both arms close into a full winding-three return: the matrix equation holds and the rectangle is
     positive and unit.
   * Independent K4-label check, `k4.py`. Using `p+j=4T(Wj−U)` (outer position) and `pj+1=4(jU−W)(jT−V)` (inner, derived
     by hand), I solved directly for every K4 with label `j=299` or `171695` in either position. There are none.
     `200545103>p` is excluded by continuant growth.
   * Positive control: the same code finds K4s at small j. One is `(58,1,1,8480)`, so **K4 is present at 5867929** (see F4).

## 4. Required fixes (by location)

* **F1 (§0 Result/Scope; required, scope).** State in §0 that **every** prime produced in §§4–5 has Type II, i.e. global
  odd minimum one. In §4 this comes from 3107 | X₆₃; in §5 from 71 | p+8. The J-fold release is therefore a
  transfer-method statement at primes that are easy for ES, not evidence about hard primes. §0 currently says only "not
  global odd minimum three".
* **F2 (§0 Label; required, label).** The §5 check is an exact finite computation, so per AGENTS §3 it should be
  CERTIFIED, not EVIDENCE. Cover it as the single author engine plus this review's independent replay: the arms, the
  closure, the triple, the primality and the direct K4-label solve.
* **F3 (§1, "unless m=0"; minor).** Add that `m=0 ⇔ y=p`, a wrapped cut, so this branch never arises on actual returns.
  Also add that the forward branch `x=1` forces `y>p`.
* **F4 (§5; minor).** Say that K4 is present at this p (e.g. `(58,1,1,8480)`), so the paragraph distinguishes routes to
  one triple and is not a no-K4 instance (compare CORE §10's wording). Note in the script that j=200545103 is excluded
  by size, not tested.
* **F5 (§4 Dickson clause; minor).** The primality of `(p+8)/3` is imposed but never used in the stated proof. Either
  explain its role or drop it.
* **F6 (§6; wording).** Replace "buys the other charge" with "then pays the first charge automatically, since w|D ⇒
  w|uD".
* **F7 (notation; minor).** Several symbols are overloaded: `d` means 3107 in §4 but a gcd quotient in §2.1; `x` is both a
  neighbour and the cofactor of p+16; `c` and `h` clash with MIN and CORE. In §1, (3) should cite `gcd(N,y)=gcd(b,y)=1`
  rather than "p∤y".

## 5. Coverage, and what I did not check

**Checked:**
* §§1–6, every displayed identity, by hand.
* §1, §2.1 and §3, by exhaustive small-prime enumeration in the ranges stated.
* §4, by one J=3 instance with full closure.
* §5, by direct replay, with K4 solved independently.

**Not checked:**
* the TILT, SWITCH and EISEN realization inputs;
* the CONTROL §3 activation, which §2.1 uses at "unspecified cost";
* the Dickson clause beyond local admissibility;
* tests other than literal CORE (11) and MIN §9, such as MIN (15) with a changed inverse label (the note already excludes
  this from its claim);
* priority relative to the literature, and the OBSTRUCT/ESCAPE lineage beyond the dictionary in §2;
* any prime with global odd minimum >1 (none is known).

The exhaustive ranges are small (p<230, <160, <100000 by section), and §4 uses one 80-digit instance with J=3.

## Appendix: reviewer scripts (scratch `/tmp/liftrev.lyu5`, run via `uv run --offline --no-project --with sympy python …`)

#### `lib.py`
```python
import sys
from math import gcd
from sympy import isprime, divisors
sys.argv=[sys.argv[0]]+sys.argv[1:]
def K(a):
    if not a: return 1
    prev,cur=1,a[0]
    for x in a[1:]: prev,cur=cur,x*cur-prev
    return cur
def E(F,G,i,j,p):
    A=[2*x for x in F[:i]]; Bb=[2*x for x in G[:j]]
    sub=0 if i*j==0 else K(A[1:])*K(Bb[1:])
    return K(A)*K(Bb)-p*sub
def rect(F,G,p):
    return all(E(F,G,i,j,p)>0 and E(F,G,i,j,p)%p for i in range(len(F)+1) for j in range(len(G)+1) if i+j)
```

#### `sym.py`
```python
from sympy import symbols, expand, simplify
u,v,w,s,t,l,p=symbols('u v w s t l p')
def K(a):
    k0,k1=1,None
    if not a: return 1
    prev,cur=1,a[0]
    for x in a[1:]:
        prev,cur=cur,x*cur-prev
    return cur
def E(F,G,i,j):
    if i<0 or j<0: raise
    A=[2*x for x in F[:i]]; Bb=[2*x for x in G[:j]]
    sub=0 if i*j==0 else K(A[1:])*K(Bb[1:])
    return expand(K(A)*K(Bb)-p*sub)
Q=4*u*v-1; B=4*v*w-1; N=u*B-w; e=4*u*s-p; b=v*e-s; y=4*w*b-e; D=u*s-w*b
chk={}
chk['N=Qw-u']=expand(N-(Q*w-u))
chk['y=4sN-pB']=expand(y-(4*s*N-p*B))
chk['D=(p-y)/4']=expand(4*D-(p-y))
F1=[u,v,w];G1=[s,t]
m=t*y-N
chk['label1']=expand(E(F1,G1,3,2)-2*m)
chk['x1']=expand(E(F1,G1,2,2)-(4*b*t-Q))
chk['y1']=expand(E(F1,G1,3,1)-y)
F2=[s];G2=[u,v,w,l]
L=l*y-b; P=4*l*N-Q; C=l*B-v
chk['label2']=expand(E(F2,G2,1,4)-2*L)
chk['P2']=expand(E(F2,G2,0,4)-P)
chk['y2']=expand(E(F2,G2,1,3)-y)
chk['bN-uvy=D']=expand(b*N-u*v*y-D)
x=4*b*t-Q
chk['y(x-1)/4']=expand(y*(x-1)-4*(b*m+D))
chk['y(P-1)/4']=expand(y*(P-1)-4*(N*L+D))
chk['ly-b=sP-pC']=expand(L-(s*P-p*C))
chk['4NC=PB+1']=expand(4*N*C-(P*B+1))
chk['C=K(v,w,l)/2']=expand(2*C-K([2*v,2*w,2*l]))
# (4) identities
chk['XQy']=expand((p+Q*y)-4*b*N)
chk['4vN=QB-1']=expand(4*v*N-(Q*B-1))
for k,val in chk.items(): print(k, val==0)
# st = vw + C m under exchange: impose x=1+4ml, i.e. t determined? check with t=(N+m)/y generic: use relation from (2)
```

#### `brute1.py`
```python
import sys
from math import gcd
from sympy import jacobi_symbol, isprime, divisors
def K(a):
    if not a: return 1
    prev,cur=1,a[0]
    for x in a[1:]: prev,cur=cur,x*cur-prev
    return cur
def E(F,G,i,j,p):
    A=[2*x for x in F[:i]]; Bb=[2*x for x in G[:j]]
    sub=0 if i*j==0 else K(A[1:])*K(Bb[1:])
    return K(A)*K(Bb)-p*sub
def rect_ok(F,G,p):
    for i in range(len(F)+1):
        for j in range(len(G)+1):
            if i+j==0: continue
            d=E(F,G,i,j,p)
            if d<=0 or d%p==0: return False
    return True
def prefixes(p):
    for u in range(1,p):
        if 2*u*1>=p: break
        for s in range(p//(4*u)+1, (p-1)//(2*u)+1):
            e=4*u*s-p
            if e<=0 or 2*u*s>=p: continue
            v=(s//e)+1
            while True:
                b=v*e-s
                if 4*b-e>=p: break
                if b>0:
                    w=1
                    while True:
                        y=4*w*b-e
                        if y>=p: break
                        if y>0: yield (u,v,w,s,e,b,y)
                        w+=1
                v+=1
stats=dict(pref=0,term1=0,term2=0,pairs=0,jac=0,ones=0)
bad=[]
for p in [q for q in range(5,int(sys.argv[1])) if q%4==1 and isprime(q)]:
    for (u,v,w,s,e,b,y) in prefixes(p):
        stats['pref']+=1
        Q=4*u*v-1;B=4*v*w-1;N=u*B-w;D=(p-y)//4
        assert 4*D==p-y and D==u*s-w*b
        assert rect_ok([u,v,w],[s],p)
        # first-list terminals
        T1=set()
        for t in range(1,(D+N)//y+3):
            m=t*y-N; x=4*b*t-Q
            assert m==E([u,v,w],[s,t],3,2,p)//2
            if m<=0: 
                pass
                continue
            if x>0 and (x-1)%(4*m)==0:
                assert (y-p)%(4*m)==0
                if x==1: stats['ones']+=1; continue
                T1.add(m); stats['term1']+=1
                assert rect_ok([u,v,w],[s,t],p)
                l=(x-1)//(4*m); L=l*y-b; P=4*l*N-Q
                assert L>0 and m*L==D and P==1+4*t*L and p*t==N+m*P
                assert rect_ok([s],[u,v,w,l],p) and (P-1)%(4*L)==0 and (y-p)%(4*L)==0
                stats['pairs']+=1
                assert jacobi_symbol(p,P)==-1; stats['jac']+=1
        T2=set()
        for l in range(1,(D+b)//y+3):
            L=l*y-b; P=4*l*N-Q
            if L<=0: continue
            if P>0 and (P-1)%(4*L)==0:
                T2.add(D//L if D%L==0 else -1); stats['term2']+=1
                t=(P-1)//(4*L); m=D//L
                assert m*L==D and m>0 and t*y-N==m
        pred=set(m for m in divisors(D) if (m+N)%y==0)
        if not (T1==pred==T2): bad.append((p,u,v,w,s,T1,T2,pred))
print(stats, 'bad', len(bad), bad[:5])
```

#### `brute1b.py`
```python
import sys
from sympy import isprime
def gen(p,ymax):
    for u in range(1,p):
        for s in range(1,p):
            e=4*u*s-p
            if e<=0: continue
            if 4*u*s>2*p+ymax: break
            for v in range(1,3*p):
                b=v*e-s
                if b<=0: continue
                if 4*b-e>ymax: break
                for w in range(1,3*p):
                    y=4*w*b-e
                    if y>ymax: break
                    if y>0: yield u,v,w,s,e,b,y
c=dict(t1=0,x1=0,ybig=0,t2=0,m0=0)
for p in [q for q in range(5,int(sys.argv[1])) if q%4==1 and isprime(q)]:
    for u,v,w,s,e,b,y in gen(p,3*p):
        Q=4*u*v-1;B=4*v*w-1;N=u*B-w
        for t in range(1,4*p):
            m=t*y-N; x=4*b*t-Q
            if m>p: break
            if m>0 and x>0 and (x-1)%(4*m)==0:
                c['t1']+=1
                if x==1: c['x1']+=1
                else: assert y<p
                if y>p: c['ybig']+=1
        for l in range(1,4*p):
            L=l*y-b; P=4*l*N-Q
            if L>p: break
            if L>0 and P>0 and (P-1)%(4*L)==0:
                c['t2']+=1
                t=(P-1)//(4*L); m=t*y-N
                assert m>=0
                if m==0: c['m0']+=1; assert y==p and 4*b*t-Q==1
print(c)
```

#### `brute2.py`
```python
import sys
from math import gcd
from sympy import isprime, divisors, factorint
sys.path.insert(0,'.')
from brute1 import prefixes
rec=0; bad=[]; tot_typeI=0; tot_pred=0
for p in [q for q in range(13,int(sys.argv[1])) if q%4==1 and isprime(q)]:
    hits=set(); Xmax=0
    for (u,v,w,s,e,b,y) in prefixes(p):
        if s%y: continue
        Q=4*u*v-1;B=4*v*w-1;N=u*B-w; assert B%y==0
        n=B//y; H=s//y
        for row,j,X in (('first',e,(p+e)//4),('second',Q*y,(p+Q*y)//4)):
            assert 4*X==p+j
            Dl=(j*n-1)//4; assert 4*Dl==j*n-1
            Y=(p*n+1)//4
            if (X*X)%Dl==0:
                Z=X*Y//Dl; assert 4*X*p*Y*Z==p*(X*p*Y+X*Z+p*Y*Z) and Z%p and X%p
                hits.add((X,n,y,row)); Xmax=max(Xmax,X)
    rec+=len(hits)
    # independent: all oriented Type I data with X<=2*Xmax
    pred=set()
    for X in range((p+3)//4, 2*Xmax+1):
        j=4*X-p
        if j<=0 or j%p==0: continue
        f=factorint(X); 
        f2={q:2*k for q,k in f.items()}
        from sympy import divisors as dv
        # divisors of X^2
        ds=[1]
        for q,k in f2.items(): ds=[d*q**i for d in ds for i in range(k+1)]
        for Dl in ds:
            if (4*Dl+1)%j: continue
            n=(4*Dl+1)//j
            tot_typeI+=1
            g=gcd(X,Dl); a=X//g; r=Dl//g
            for y in range(1,p):
                if (y-p)%(4*r): continue
                if a%y==0: pred.add((X,n,y,'first'))
                if j%y==0: pred.add((X,n,y,'second'))
    tot_pred+=len(pred)
    if pred!=hits: bad.append((p,sorted(pred-hits)[:3],sorted(hits-pred)[:3]))
print('recorded',rec,'typeI data',tot_typeI,'pred',tot_pred,'bad',bad[:4])
```

#### `brute3.py`
```python
import sys
from math import gcd
from sympy import isprime, divisors
sys.argv=[sys.argv[0]]+sys.argv[1:]
def K(a):
    if not a: return 1
    prev,cur=1,a[0]
    for x in a[1:]: prev,cur=cur,x*cur-prev
    return cur
def E(F,G,i,j,p):
    A=[2*x for x in F[:i]]; Bb=[2*x for x in G[:j]]
    sub=0 if i*j==0 else K(A[1:])*K(Bb[1:])
    return K(A)*K(Bb)-p*sub
def rect(F,G,p):
    return all(E(F,G,i,j,p)>0 and E(F,G,i,j,p)%p for i in range(len(F)+1) for j in range(len(G)+1) if i+j)
P0,P1=int(sys.argv[1]),int(sys.argv[2])
cnt=dict(primes=0,splits=0,refits=0,h1=0,sec=0,first=0,both=0,core_dist=0)
bad=[]
for p in range(P0,P1,24):
    if not isprime(p): continue
    cnt['primes']+=1
    for y in divisors(p+16):
        if y%8!=5 or y==p+16: continue
        x=(p+16)//y
        if x%8!=5: continue
        cnt['splits']+=1
        U=(x-1)//4; D=(p-y)//4
        brute=set()
        for w in range(1,(p+y)//8+2):
            e=8*w-y
            if e<=0: continue
            if e>=p: break
            for v in range(1,(p+e)//(4*e)+3):
                s=v*e-2
                if s<=0: continue
                if (p+e)%(4*s): continue
                u=(p+e)//(4*s)
                Q=4*u*v-1;B=4*v*w-1;N=u*B-w
                if (N+2)%y: continue
                t=(N+2)//y
                if t<=0: continue
                if s%y: continue
                F,G=[u,v,w],[s,t]
                assert E(F,G,3,2,p)==4 and E(F,G,2,2,p)==x and E(F,G,3,1,p)==y and E(F,G,2,1,p)==4
                assert rect(F,G,p)
                brute.add((u,v,w,s,t))
        par=set()
        for h in range(0,(p+y)//(8*y)+2):
            w=2+h*y
            if 8*w-y>=p: break
            for c in range(1,8*p):
                if (1+c*y)%8: continue
                v=(1+c*y)//8
                if v*(8*w-y)-2>p: break
                n=4*v*h+c; H=(8*h-1)*v+2*c
                if H<=0 or (U+2*h)%H: continue
                u=(U+2*h)//H; s=y*H; t=u*n-h
                if t<=0: continue
                par.add((u,v,w,s,t))
        if brute!=par: bad.append(('6',p,y,brute^par))
        cnt['refits']+=len(brute)
        # second charge set via (7)
        sev=set()
        for v in divisors(D):
            if (8*v-1)%y: continue
            c=(8*v-1)//y
            if (v*p+2)%y: continue
            Z=(v*p+2)//y; assert Z==v*x-2*c
            for H in divisors(Z):
                if (H-(2*c-v))%(8*v) or H<=2*c-v: continue
                h=(H-(2*c-v))//(8*v)
                assert h>=1
                w=2+h*y; n=4*v*h+c; u=(U+2*h)//H; assert (U+2*h)%H==0
                sev.add((u,v,w,y*H,u*n-h))
        sec=set()
        for (u,v,w,s,t) in brute:
            h=(w-2)//y
            if h<1: continue
            cnt['h1']+=1
            B=4*v*w-1;N=u*B-w;H=s//y;n=B//y
            fc=(u*u*H)%w==0; sc=(4*N)%v==0
            if fc: cnt['first']+=1
            if sc:
                sec.add((u,v,w,s,t)); cnt['sec']+=1
                if fc: cnt['both']+=1
                X1,X2,Z3=2*N,2*H*N//v,p*H*N
                assert 4*X1*X2*Z3==p*(X1*X2+X1*Z3+X2*Z3) and (2*H*N)%v==0
                for X in (X1,X2):
                    j=4*X-p; Dl=(j*n-1)//4; g=gcd(X,Dl); a,r=X//g,Dl//g
                    assert a==2 and r in (v,H) and (n+1)%(4*r)!=0 and (p-1)%(4*r)!=0
                    cnt['core_dist']+=1
        if sec!=sev: bad.append(('7',p,y,sec^sev))
print(cnt,'bad',bad[:5])
```

#### `join.py`
```python
from lib import E, rect
from sympy import isprime
def mat(lst,start):
    M=[[1,0],[0,1]]
    for k,f in enumerate(lst):
        if (k%2==0)==(start=='A'): X=[[1,0],[2*f,1]]
        else: X=[[1,-2*f],[0,1]]
        M=[[sum(M[i][l]*X[l][j] for l in range(2)) for j in range(2)] for i in range(2)]
    return M
def mul(X,Y): return [[sum(X[i][l]*Y[l][j] for l in range(2)) for j in range(2)] for i in range(2)]
def check(p,F,G):
    Fm=mat(F,'A'); Gm=mat(G,'A')
    D=[[p,0],[0,1]]; J=[[0,1],[1,0]]
    L=mul(D,Fm); R=mul(mul(mul(J,Gm),J),D)
    return L==R or L==[[-a for a in r] for r in R]
def join(p,FA,GA,FD,GD):
    xa=E(FA,GA,2,2,p); ya=E(FA,GA,3,1,p); a=E(FA,GA,3,2,p)
    q=3; d1=(q+xa)//a; assert (q+xa)%a==0 and d1%2==0
    F=FA+[d1//2,1]; G=list(GA)
    c=E(F,G,5,2,p); x1=E(F,G,4,2,p); y1=E(F,G,5,1,p)
    X=E(FD,GD,2,2,p); Y=E(FD,GD,3,1,p); assert c==E(FD,GD,3,2,p)==4
    if (x1+X)%(2*c) or (y1+Y)%(2*c): return None
    cf=(x1+X)//c; cg=(y1+Y)//c; assert cf%2==0 and cg%2==0
    F2=F+[cf//2]+FD[::-1]; G2=G+[cg//2]+GD[::-1]
    return F2,G2,check(p,F2,G2),rect(F2,G2,p)
for p,FA,GA,FD,GD in [(4648009,None,None,[235,17,37],[4945,118198]),
                      (5867929,[1,489033,136],[1466983,4216],[505,17,22],[2905,150991])]:
    if FA is None:
        s0=(p+3)//4; a0=(p+63)//(4*3107); FA,GA=[1,(s0+a0)//3,148],[s0,1036]
    r=join(p,FA,GA,FD,GD); print(p,r)
    if r:
        F2,G2=r[0],r[1]
        prof=[min(E(F2,G2,i,s-i,p) for i in range(len(F2)+1) if 0<=s-i<=len(G2)) for s in range(1,len(F2)+len(G2)-1)]
        print('antidiag minima',prof)
print('--- full-rectangle check on 0<=i<len(F),0<=j<len(G)')
for p,F2,G2 in [(4648009,[1, 387459, 148, 6, 1, 116201, 37, 17, 235], [1162003, 1036, 636353, 118198, 4945]),(5867929,[1, 489033, 136, 24, 1, 146699, 22, 17, 505], [1466983, 4216, 749267, 150991, 2905])]:
    ent=[E(F2,G2,i,j,p) for i in range(len(F2)) for j in range(len(G2)) if i+j]
    print(p, all(d>0 and d%p for d in ent), E(F2,G2,len(F2)-1,len(G2)-1,p),
      [min(E(F2,G2,i,s-i,p) for i in range(len(F2)) if 0<=s-i<len(G2)) for s in range(1,len(F2)+len(G2)-1)])
```

#### `s4.py`
```python
import sys
from math import gcd, prod
from sympy import isprime, factorint
from sympy.ntheory.modular import crt
sys.path.insert(0,'.')
from lib import E, rect
M=3*5*840*3107*37
p0=4648009+M//5
print('M',M,'p0',p0,p0%840, isprime(p0), factorint(M))
print('gcd units', gcd(p0*(p0+4)*((p0+8)//3)*((p0+16)//5),M), (p0+8)%3,(p0+16)%5)
print('37 | p0+291?', (p0+291)%37, (p0+63)%(4*3107))
Mod=5*M*11*41*283
vs=[17]; Hs=[989]
k=1
while len(vs)<3:
    v=17+k*Mod; k+=1
    H=(291*v-2)//5; assert 5*H==291*v-2
    if gcd(v*H,prod(vs)*prod(Hs))==1 and gcd(v,H)==1: vs.append(v); Hs.append(H)
print('v',vs,'k used',k)
mods=[M]+vs+Hs; res=[p0]+[5]*3+[(-291)%H for H in Hs]
r,modulus=crt(mods,res)
r=int(r);modulus=int(modulus)
p=r
while not isprime(p): p+=modulus
print('p digits',len(str(p)),'steps',(p-r)//modulus)
y=5;x=(p+16)//5;w=37;h=7;U=(x-1)//4
assert (p+16)%5==0 and x%8==5 and p%24==1
s0=(p+3)//4; a0=(p+63)//(4*3107); assert (p+63)%(4*3107)==0 and (s0+a0)%3==0
FA,GA=[1,(s0+a0)//3,148],[s0,1036]
la=E(FA,GA,3,2,p); xa=E(FA,GA,2,2,p); ya=E(FA,GA,3,1,p)
print('A label',la,'xa mod4',xa%4,'ya>1',ya>1, 'rect',rect(FA,GA,p), 'K(FA)..', E(FA,GA,2,1,p))
ns=set()
for v,H in zip(vs,Hs):
    c=(8*v-1)//5; n=4*v*h+c; assert H==(8*h-1)*v+2*c and (U+2*h)%H==0
    u=(U+2*h)//H; s=y*H; t=u*n-h
    F,G=[u,v,w],[s,t]
    assert (E(F,G,3,2,p),E(F,G,2,2,p),E(F,G,3,1,p),E(F,G,2,1,p))==(4,x,5,4)
    assert rect(F,G,p)
    e=4*u*s-p; assert e==291
    B=4*v*w-1;N=u*B-w; assert B%5==0 and B//5==n and n==(148*v-1)//5
    assert (u*u*H)%w!=0 and N%v==0
    X1,X2,Z3=2*N,2*H*N//v,p*H*N
    assert 4*X1*X2*Z3==p*(X1*X2+X1*Z3+X2*Z3)
    ns.add(n)
    for X in (X1,X2):
        j=4*X-p; Dl=(j*n-1)//4; g=gcd(X,Dl); assert X//g==2 and (n+1)%(4*(Dl//g))
print('distinct n',len(ns))
# Type II split at X_63
assert ((p+63)//4)%3107==0 and (13+239)%63==0
# example p=4648009
p=4648009; print(isprime(p))
F,G=[235,17,37],[4945,118198]
print([E(F,G,i,j,p) for (i,j) in ((3,2),(2,2),(3,1),(2,1))], rect(F,G,p), (p-5)//4, 4*235*4945-p)
u,v,w,s=235,17,37,4945;B=4*v*w-1;N=u*B-w;Q=4*u*v-1;H=s//5;n=B//5
print(N,Q,H,n,(2*N,2*H*N//v,p*H*N))
s0=(p+3)//4; a0=(p+63)//(4*3107); FA,GA=[1,(s0+a0)//3,148],[s0,1036]
print('A',a0,E(FA,GA,3,2,p),E(FA,GA,2,2,p)%4,E(FA,GA,3,1,p),rect(FA,GA,p),(s0+a0)%3)
```

#### `s4b.py`
```python
from math import gcd, prod
from sympy import isprime, primerange
from sympy.ntheory.modular import crt
from lib import E, rect
import join
M=3*5*840*3107*37; p0=4648009+M//5; Mod=5*M*11*41*283
vs=[17,17+Mod,17+2*Mod]; Hs=[(291*v-2)//5 for v in vs]
r,mod=crt([M]+vs+Hs,[p0]+[5]*3+[(-291)%H for H in Hs]); r,mod=int(r),int(mod)
forms=lambda q:(q,q+4,(q+8)//3,(q+16)//5)
# local admissibility at each modulus prime: values constant mod l -> must be units
bad=[]
for l in list(primerange(2,300)):
    if mod%l==0:
        if any(f%l==0 for f in forms(r)): bad.append(l)
    else:
        ok=any(all(f%l for f in forms(r+k*mod)) for k in range(l*9*25))
        if not ok: bad.append(l)
for g in vs+Hs:
    if gcd(prod(forms(r)),g)!=1: bad.append(('big',g))
print('admissibility failures',bad)
p=r
while not isprime(p): p+=mod
y=5;x=(p+16)//5;U=(x-1)//4
s0=(p+3)//4; a0=(p+63)//(4*3107); FA,GA=[1,(s0+a0)//3,148],[s0,1036]
for v,H in zip(vs,Hs):
    c=(8*v-1)//5;n=28*v+c;u=(U+14)//H
    FD,GD=[u,v,37],[5*H,u*n-7]
    F2,G2,ok,_=join.join(p,FA,GA,FD,GD)
    ent=[E(F2,G2,i,j,p) for i in range(len(F2)) for j in range(len(G2)) if i+j]
    print('join closes',ok,'unit-positive',all(d>0 and d%p for d in ent),'corner',E(F2,G2,8,4,p),'odd labels on path 5,7:',E(F2,G2,3,2,p),E(F2,G2,5,2,p))
```

#### `k4.py`
```python
from sympy import divisors, isprime
p=5867929
def K(a):
    prev,cur=1,a[0]
    for x in a[1:]: prev,cur=cur,x*cur-prev
    return cur
found=[]
import sys
for j in eval(sys.argv[1]):
    S=(j+1)//4
    if j>=p: print(j,'>p, excluded by growth'); continue
    for U in divisors(S):
        V=S//U
        # outer: 4UV-1=j, p+j=4T(Wj-U)
        for dl in divisors((p+j)//4):
            if (dl+U)%j==0:
                W=(dl+U)//j; T=(p+j)//4//dl
                if W>0 and K([2*U,2*V,2*W,2*T])==p: found.append(('outer',j,U,V,W,T))
        # inner: 4VW-1=j with (V,W)=(U,V) here; Y_j=(jA-W)(jT-V)
        Vv,Ww=U,V
        for dl in divisors((p*j+1)//4):
            if (dl+Ww)%j==0:
                A=(dl+Ww)//j; rest=(p*j+1)//4//dl
                if (rest+Vv)%j==0:
                    T=(rest+Vv)//j
                    if A>0 and T>0 and K([2*A,2*Vv,2*Ww,2*T])==p: found.append(('inner',j,A,Vv,Ww,T))
print('K4 with these labels:',found)
# sanity: method finds known K4 at a p with K4, e.g. p=5867929 has K4 with v=1? test j=4*1*1-1=3
```

