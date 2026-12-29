# REVIEW — z129 FLAT (`7e5ac0893`), independent hostile cross-lab review (Opus 5.5)

Reviewed: `git show 7e5ac0893:notes/z129/FLAT.md`, `scripts/z129_flat.py` (diff `99168bf2a..7e5ac0893`: only these two files).
Upstream read for the inputs actually used: z128 `ORBIT.md` §§1–3, z128 `CORNERS.md` §§1–3, z127 `MIDDLE.md` §§1–5,
z127 `TWO.md` §1, z126 `STARS.md` §6 (priority). No upstream re-audit beyond what is stated below.

## Verdict: **ACCEPT-WITH-FIXES**

No CLAIMED proof, no major flaw. The mathematics is correct as far as checked; fixes are scope/priority/form.
Triage **NULL** (necessary conditions at a putative obstruction) agreed; WAVES line only, no STATUS/FRONTIER delta.

## 1. What the note really proves (my restatement)

* **Gate (§1).** For `p≡1 mod 3360`, `z=p mod 37≠1`: an explicit admissible label list starting `1,2` (free depth 1)
  of 8 steps if `(z/37)=1`, 12 steps if `(z/37)=−1`, reaching either portal. Identities on classes mod 124320.
* **High price (§2).** Under MIDDLE (6) at r=3 (CORNERS: `p≡1 mod 3360`, `36p+1=qQ`, q,Q primes 7 mod 12):
  `37∤qQ` ⇒ `z≠1`; every O three is the flat pair, whose rectangle has no label 2 (in fact `E(1,0)=1+X≥4`); so the
  12-step case is impossible, i.e. **`(p/37)=+1` is forced**, and a cost-two donor from `1,2` exists at both portals.
* **r>3 branch.** Same at the unrestricted odd O minimum `r>3` on `1 mod 3360`, `p≢1 mod 124320`
  (any O three contradicts); outside `1 mod 3360` this is ORBIT §3 (prior).
* **Consequences.** No five-step arm 1→2 (substitute into the donor; junction at 2 free), no E one/K4 (concatenate
  with the E two), and the divisor family (1): no `k,l | B=p+4v` or `|v+1` with `4v | p+kl` (arm `1,2,k,2v,l,2`),
  equivalently no two divisors of B opposite mod `4v`, equivalently no divisor of `B²` ≡ −p mod 4v.

## 2. Line-by-line checks (by hand)

1. **Depth-one freedom** `1,2,c`, `c≡3 (4)`: S `4|1+c`, M `4|p+c` with `p≡1 (4)` ✓. Odd depth ⇒ either bit by ORBIT (2) ✓.
2. **Straight approaches.** `c=⌈a/b⌉b−a` with even ceiling gives `a+c=(even)·b`, i.e. S; S is symmetric in a,c so
   reversal is fine; parity alternation preserved (`c≡a mod 2`) ✓. Central M at `m=37t`: `m | p+xy` ⇔ `37|p+xy` and
   `t|1+xy` because `t|105|3360` ⇒ `p≡1 mod t` ✓. Script also asserts `m | 124320`, so each M is an identity on the class ✓.
3. **Residue table.** Squares mod 37 = {1,3,4,7,9,10,11,12,16,21,25,26,27,28,30,33,34,36}. The 8-row is exactly
   squares∖{1,12}; the 12-row is exactly the 18 nonsquares ✓. 12 is a square (`7²=49`) ✓.
4. **Extra path** `1,2,3,28,37,26,15,4,1`: depth 2 `6|30`; depth 3 M `56|p+111` (`p≡1 mod 56`, `112=2·56`); depth 4
   M `37|p+728` (`728≡25`, `12+25=37`); depths 5,6,7 `52|52`, `30|30`, `8|16`; one M at odd depth plus free depth 1 ✓.
   Labels ≤1295 < 3361 ≤ p ✓.
5. **`37∤qQ`**: `p≡1 (37)` ⇒ `36p+1≡0 (37)`, but `37≡1 mod 12` cannot be q or Q ✓.
6. **Flat rectangle.** MIDDLE (7) `E=1+iX+jY−ijL` with `X+Y=2rL=6L` gives FLAT's
   `1+i(1−j/6)X+j(1−i/6)Y` ✓; `q=1+6Y, Q=1+6X` ✓. Coefficient sum `i+j−ij/3≥1` on `[0,6]²` except `(0,0),(6,6)`
   (slope `1−i/3` in j) ✓. `min(X,Y)≥3` needs **X,Y odd** (corners ≡7 mod 12) and corner ≠7 (`36p+1≡2 mod 7`) ✓;
   oddness is implicit in the note. Hence every interior entry ≥4 ✓. All shuffles of an O three are paths in this
   rectangle (TILT/ORBIT §1 same `D(i,j)`), and `m=0` is impossible by boundary growth, so MIDDLE's `n,m≥2` covers all O threes ✓.
7. **r>3 branch.** Gate case 1 is an O three ⇒ contradiction ✓; ORBIT §3's donors read from the `3,2,1` end start
   `1,2` ✓; `r−2≤s≤r+2` by ORBIT §3 concatenation with both donors ✓.
8. **Five-step obstruction.** Odd labels alternate mod 4 (ORBIT §3), so `d₄≡1 (4)`; junction `(d₄,2,c)` with `c≡3`:
   S `4|d₄+c`, M `4|p+d₄c` ✓, odd depth 5 ⇒ free ✓. 12 steps, label 2 ⇒ contradiction in both branches ✓.
9. **No E one.** E one + E two (bits add, junction 1 S-free) = O three with label 2 at depth 5 ✓. In the r>3 branch this
   is already implied by `s≥r−2≥3` (content only in the high-price branch). "Odd E minimum 3 or 5" at high price uses
   `r=3` (MIDDLE (6) excludes Type II) ✓.
10. **(1) arm.** `1,2,k,2v,l,2`: depth 2 S ⇔ `k|v+1`, M ⇔ `k|B` (k odd); depth 3 M ⇔ `4v|p+kl`; depth 4 likewise for l;
    `kl≡−p≡3 (4)` forces the orientation ✓. Units: `p∤B` since `p∤v` ✓; labels may exceed p (e.g. `l=B`) which ORBIT §1
    allows ✓. `l=1` gives the 4-step O/E list `1,2,k,2v,1` directly (Type II-level), harmless ✓.
11. **Equivalences.** Each `d|B²` is `kl` with `k=gcd(d,B)`, `l=d/k | B` (valuations) ✓; `gcd(B,4v)=1` ⇒ `a·B/b≡−p`
    ⇔ `a≡−b mod 4v` ✓.
12. **Gap.** `v=(cD+1)/144` integral iff `c≡−D⁻¹ mod 144` (`gcd(D,6)=1`) and `36B=qQ+cD` ⇒ `D|B` ✓.

## 3. Independent replays (Python, `uv`, `ulimit -v 900000`, `timeout ≤85 s`, one process, scratch `mktemp -d`)

* **Author script** `z129_flat.py`: reproduces both rows and "extra path OK" (0.1 s).
* **Matrix-level realization engine** (own code, appendix `rep.py`): from a label list and every instruction choice
  allowed by ORBIT (1), recompute digits by the `(d,x,y,z)` recurrence, assert positive even digits, determinant p,
  append the terminal digits, build F,G from `A=[1,0;2,1]`, `B=[1,−2;0,1]`, test `HF=±GH` (O) vs `HF=±GH′` (E) and
  assert agreement with the bit formula (2). Calibration `cal.py`: all 2,801 admissible lists of 4 steps (`p<60`) and 8
  steps (`p<30`) from 1 to 1 with labels `<3p` at 13 small primes: 4,645 realizations, zero failures.
* **Independent gate search** `gate.py`: forward S-only chains from 1 (labels ≤1295, ≤10 steps) ending at `37t | 124320`,
  joined by one M. Result identical to the note: 8 steps covers exactly squares∖{1,12} (never a nonsquare), 12 steps
  covers all 18 nonsquares; with the extra path at 12, every z≠1 covered. Each word realized at **both** portals for
  every allowed instruction choice at 3 actual primes per residue: **105 primes**, max label 1295.
* **(1) and substitutions** `arm.py`: first 40 primes `p≡1 mod 3360` with z a nonzero square ≠1: 200 hits of (1)
  (`v<120`, ≤5 per prime; every one of the 40 primes has a hit), each built into the 13-label list and realized at O.
  E-one (labels `<200/800/800`) + E-two donor → O three: 921 realized at 15 primes. Confirms the algebra; consistent
  with no known prime having `r>1`.
* **Equivalence** `eqv.py`: the three forms of (1) agree on 1,770 `(p,v)` pairs (30 primes, `v<60`).

**Not checked:** MIDDLE §§3–4 rigidity, CORNERS §§1–3, ORBIT closure/portal dictionary beyond the numerical calibration
above, EISEN/MINWIND realization, existence of any high-price or `r>3` prime, priority beyond the notes cited here.

## 4. Critique, stress points and required fixes

**R1 (§0, priority/scope — required).** §0 says "the same absences hold at r>3 outside `1 mod 124320`" without
separating prior content: outside `1 mod 3360` the cost-two donors, `|s−r|≤2`, "no five-step A, no K4" are ORBIT §3 +
TWO §1. State that the new range is `1 mod 3360` minus `1 mod 124320`, plus the family (1) and the high-price branch.

**R2 (§3, priority — required).** The arm `1,2,k,2v,l,2` at `k=e∈{3,7}` is STARS §6 (10)–(11) with `u=1`
(`a=v`, `R=l`, `RL=p+4a`, `4a|p+eR`), and STARS §6 already proves "no depth-five label-2 arm at `r>3`" under its own
donor (t≡5 mod 8 dividing p+1 or p+16). Cite it; the novelty of (1) is arbitrary `k≡3 mod 4` and the mixed `v+1` budget.

**R3 (§0, sharpest statement — required).** The cleanest new necessary condition, `(p/37)=+1` (in both branches on the
gate's range), appears only implicitly as "the second case necessarily holds". Put it in the §0 Result.

**R4 (§2, missing step — required, one clause).** "Neither corner is 7, so `min(X,Y)≥3`" needs X,Y **odd** (corners
≡7 mod 12); add it. Also cite MIDDLE (7) with `L=(X+Y)/6` for the rewritten rectangle.

**R5 (§1, form).** The display rows "8" and "12" are step counts but collide with "the remaining square 12" (a residue).
Label them "8 steps (cost two)" / "12 steps (cost three)". "the script checks only the respective target signs" →
"searches only square z at 8 steps, nonsquare z at 12".

**R6 (label/review).** §1 table is a finite class identity: write "PROVED rel. …; §1 table CERTIFIED (author Python,
independent Opus replay `REVIEW_FLAT_OPUS.md`)", and update the Review line with this file and its coverage.

**R7 (§3, wording).** "These steps and the seven-step donor tail specify a **different** exact three" — different from
what? Say "an exact O three with label 2 at depths 1 and 5".

**Stress points examined, no defect found:** donor existence from `1,2` in the r>3 branch outside `1 mod 3360`
(ORBIT §3 rows read from the `3,2,1` end); bit freedom at the substitution join; units when labels exceed p; whether
MIDDLE's flatness covers every O three (any break or unequal counts contradicts (6) via (5)); `l=1` degenerate arms;
`p∤B`; class identities (all moduli divide 124320).

**Suggested follow-up (optional).** The gate is the only place 37 enters. Any prime ℓ for which O threes with a
label 2 exist on the nonsquare classes (with moduli dividing p−1 or prescribed classes) forces `(p/ℓ)=+1` at high
price as well; a finite scan over small ℓ would show whether this accumulates. The observed fact that the S-only,
one-M 8-step lists never reach nonsquare z suggests a genus obstruction worth stating (not claimed in the note).

## Appendix — replay code (run each with `uv run --offline --no-project python -B`, in one scratch dir)

### rep.py
```python
# Independent replay (Opus reviewer). Matrix-level realization of label lists per ORBIT §1.
import itertools, sys
def isprime(n):
    if n<2: return False
    i=2
    while i*i<=n:
        if n%i==0: return False
        i+=1
    return True
def mul(X,Y):
    return [[X[0][0]*Y[0][0]+X[0][1]*Y[1][0], X[0][0]*Y[0][1]+X[0][1]*Y[1][1]],
            [X[1][0]*Y[0][0]+X[1][1]*Y[1][0], X[1][0]*Y[0][1]+X[1][1]*Y[1][1]]]
def tape(digits):
    M=[[1,0],[0,1]]
    for i,t in enumerate(digits):
        k=t//2
        L=[[1,0],[2*k,1]] if i%2==0 else [[1,-2*k],[0,1]]
        M=mul(M,L)
    return M
def eqpm(X,Y):
    return X==Y or X==[[-a for a in r] for r in Y]
def realize(p, labels, tapes):
    """tapes[s] in 'FG' for step s (labels[s]->labels[s+1]). Returns portal 'O'/'E' or raises."""
    d,x,y,z=1,0,0,-p
    Fd,Gd=[],[]
    assert labels[0]==1 and labels[-1]==1
    for s in range(len(labels)-1):
        n=labels[s+1]
        if tapes[s]=='F':
            assert (n+x)%d==0; t=(n+x)//d
            assert t>0 and t%2==0, (s,t)
            d,x,y,z=t*d-x,d,t*y-z,y; Fd.append(t)
        else:
            assert (n+y)%d==0; t=(n+y)//d
            assert t>0 and t%2==0, (s,t)
            d,x,y,z=t*d-y,t*x-z,d,x; Gd.append(t)
        assert d==n and x*y-d*z==p
    assert x>0 and y>0 and x%2==0 and y%2==0
    Fd.append(x); Gd.append(y)
    F,G=tape(Fd),tape(Gd)
    H=[[0,1],[p,0]]; Hp=[[0,p],[1,0]]
    o=eqpm(mul(H,F),mul(G,H)); e=eqpm(mul(H,F),mul(G,Hp))
    assert o!=e or not o, 'ambiguous'
    assert len(Fd)%2==len(Gd)%2
    if o: assert len(Fd)%2==1; return 'O'
    if e: assert len(Fd)%2==0; return 'E'
    raise AssertionError('no portal relation')
def instr_ok(p,a,b,c):
    S=(a+c)%(2*b)==0
    mod=2*b if b%2==0 else b
    M=(p+a*c)%mod==0
    return S,M
def all_realizations(p,labels):
    """enumerate tape sequences allowed by (1), realize each, return set of portals and bit-predictions"""
    L=len(labels)-1
    opts=[]
    for s in range(1,L):
        S,M=instr_ok(p,*labels[s-1:s+2])
        o=[]
        if S:o.append('S')
        if M:o.append('M')
        assert o, ('inadmissible at',s,labels)
        opts.append(o)
    out=set()
    for first in 'FG':
        for ch in itertools.product(*opts):
            tp=[first]
            for c in ch:
                tp.append(tp[-1] if c=='S' else ('G' if tp[-1]=='F' else 'F'))
            bit=sum(1 for s,c in enumerate(ch,1) if c=='M' and s%2==1)%2
            port=realize(p,labels,tp)
            assert port==('E' if bit else 'O'),(labels,ch,port)
            out.add(port)
    return out
```

### cal.py
```python
from rep import *
# calibration: random admissible lists of length 4,8 at small primes p=1 mod 4 via DFS small labels
import random
cnt={'O':0,'E':0}; n=0
for p in [13,17,29,37,41,53,61,73,89,97,101,109,113]:
    def dfs(lst,depthmax):
        global n
        if len(lst)-1==depthmax:
            if lst[-1]==1:
                r=all_realizations(p,lst)
                for x in r: cnt[x]+=1
                n+=1
            return
        a=lst[-2] if len(lst)>=2 else None
        b=lst[-1]
        for c in range(1,3*p):
            if (c+len(lst))%2==0: continue
            if c%p==0: continue
            if a is None:
                dfs(lst+[c],depthmax); continue
            S,M=instr_ok(p,a,b,c)
            if S or M: dfs(lst+[c],depthmax)
    if p<60: dfs([1],4)
    if p<30: dfs([1],8)
print(n,cnt)
```

### gate.py
```python
from rep import *
P=124320
sq={i*i%37 for i in range(1,37)}
# forward S-only chains from 1 (first step any even? we need left to start 1,2; right arbitrary start 1,2u)
BOUND=1295
def schains(maxsteps):
    res={}  # m -> list of chains ending at odd m (chain length in steps)
    stack=[[1,e] for e in range(2,BOUND+1,2)]
    while stack:
        c=stack.pop()
        if len(c)%2==1 and c[-1]%37==0:  # odd label at end
            res.setdefault(c[-1],[]).append(c)
        if len(c)-1>=maxsteps: continue
        a,b=c[-2],c[-1]
        start=(-a)%(2*b)
        if start==0: start=2*b
        for n in range(start,BOUND+1,2*b):
            stack.append(c+[n])
    return res
ch=schains(10)
print('chains ending at 37t:',{m:len(v) for m,v in ch.items()})
found={}
for m,lst in ch.items():
    t=m//37
    if P%m: continue
    for L in lst:
        if L[1]!=2: continue
        for R in lst:
            steps=len(L)-1+len(R)-1
            if steps not in (8,12): continue
            x,y=L[-2],R[-2]
            if (1+x*y)%t: continue
            z=(-x*y)%37
            key=(z,steps)
            if key in found: continue
            found[key]=L+R[-2::-1]
cov8={z for (z,s) in found if s==8}; cov12={z for (z,s) in found if s==12}
print('8-step covers squares minus:',sorted(sq-cov8),' nonsquares covered by 8:',sorted(cov8-sq))
print('12-step nonsquares missing:',sorted((set(range(2,37))-sq)-cov12))
words=dict(); 
for z in range(2,37):
    if z in sq and z in cov8: words[z]=found[(z,8)]
    elif z not in sq: words[z]=found[(z,12)]
words[12]=[1,2,3,28,37,26,15,4,1]
# real primes
tested=0
for z,w in sorted(words.items()):
    k=0; p=1
    while k<3:
        p+=3360
        if p%37!=z or not isprime(p): continue
        r=all_realizations(p,w); assert r=={'O','E'},(p,w,r)
        k+=1; tested+=1
print('realized both portals at',tested,'primes; max label',max(max(w) for w in words.values()))
```

### arm.py
```python
from rep import *
import gate  # reuses words (prints its summary)
words=gate.words; sq=gate.sq
def divisors(n):
    ds=[];i=1
    while i*i<=n:
        if n%i==0: ds.append(i); ds.append(n//i)
        i+=1
    return set(ds)
nprimes=0; hits=0; built=0; kfirst={}
p=1
while nprimes<40:
    p+=3360
    if p%37 in (1,) or (p%37) not in sq or not isprime(p): continue
    nprimes+=1
    donor=words[p%37]; assert len(donor)==9 and donor[:2]==[1,2]
    cnt=0
    for v in range(1,120):
        B=p+4*v; pool=divisors(B)|divisors(v+1)
        for k in pool:
            if k%4!=3: continue
            for l in pool:
                if l%4!=1 or (p+k*l)%(4*v): continue
                hits+=1; cnt+=1
                w=[1,2,k,2*v,l]+donor[1:]
                r=all_realizations(p,w); assert 'O' in r and len(w)==13
                built+=1
                if cnt>=5: break
            if cnt>=5: break
        if cnt>=5: break
    kfirst[p]=cnt
print('primes',nprimes,'hits built',built,'primes with zero hits at v<120:',[q for q,c in kfirst.items() if c==0])
# E one + E two donor -> O three
K4=0; p=1; seen=0
while seen<15:
    p+=3360
    if (p%37) not in sq or p%37==1 or not isprime(p): continue
    seen+=1
    donor=words[p%37]
    # search 4-step lists 1,2a,b,2c,1 with labels < 4p
    for a in range(2,200,2):
        for b in range(1,800,2):
            S,M=instr_ok(p,1,a,b)
            if not(S or M): continue
            for c in range(2,800,2):
                S2,M2=instr_ok(p,a,b,c); S3,M3=instr_ok(p,b,c,1)
                if not(S2 or M2) or not(S3 or M3): continue
                one=[1,a,b,c,1]
                r=all_realizations(p,one)
                if 'E' in r:
                    w=one+donor[1:]
                    rr=all_realizations(p,w); assert 'O' in rr; K4+=1
print('E-one+E-two -> O three checks:',K4)
```

### eqv.py
```python
from rep import isprime
def divs(n):
    return [d for d in range(1,int(n**.5)+1) if n%d==0 for d in {d,n//d}]
bad=0;tot=0
for p in [q for q in range(3361,400000,3360) if isprime(q)][:30]:
    for v in range(1,60):
        if v%p==0: continue
        B=p+4*v; D=divs(B); D2=divs(B*B)
        h1=any((d+p)%(4*v)==0 for d in D2)
        h2=any((a+b)%(4*v)==0 for a in D for b in D)
        h3=any((p+k*l)%(4*v)==0 for k in D for l in D)
        tot+=1; bad+= not(h1==h2==h3)
print(tot,bad)
```
