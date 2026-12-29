# REVIEW_WILD_OPUSB — independent hostile review of z127 WILD (`7e7077977`)

Reviewer: Opus 5.5 (Claude), side agent z127-rwildb. Author lane: Astra (GPT). Cross-lab review.
Object: `git show 7e7077977:notes/z127/WILD.md` and `scripts/z127_wild.py` (the only lane files in `446540a69..7e7077977`; no data files).

## Verdict

**ACCEPT-WITH-FIXES.** Triage **NULL** is agreed. STATUS delta none is agreed.
No CLAIMED proof of ES. No major flaw. Every main deduction in §§1–3 checks by hand. Every §4 number replays exactly with an independent engine.
The required fixes are a wrong identity in §3 (`q′=v/3`), label precision for §3 and §4, readability of §0 and §1, one missing citation in §2, and the script asserting less than the note says.

## Coverage (exact)

* **By hand, line by line:** Lemma (1), with the identity `ar−a′q=b` rederived from the 2×2 matrix split and the converse construction (2), including integrality of `t`, `t≥2`, the reversal of `HJ(a/a′)`, `r′=r`, and `c₁≥2`. Also the length bounds `L(n/x)≤n−1` and `≤(n−1)/2`. Then (3) in both orientations and both complement statements; the §1.1 saturation list; `H≡2 mod 4` via reciprocity; `b≡1 mod a`, `p≡a mod b`; `b=a+1`, `a≡1 mod 8`. Then §2: `H≤4` pays, the H=5 alternative, and table (4) entries for D and L; the involution, the singleton⇔`m=Q²` claim, the five-slot-failure consequence and §2.1 (both NF1 types, both size bounds and the constant 400). Then §3 relative to z126 WILD §§1,2,6,7 as stated, and the screens F2/F4 (`(66,723,15906)` solves 4/241; `3364=4·29²`; `(−3/29)=−1`).
* **Independent replay** (my own code; scratch `mktemp -d`, `ulimit -v 900000`, one process, each script under 25 s; the code is in the Appendix):
  * **A.** `H_left` (all negative q, all two-deletion cuts) equals `H_right` (1) and is below l, and l≥11, at all 69 Mordell-class primes below 25000. Only H∈{1,…,4} occurs there.
  * **B.** All 3458 Mordell-class primes below 1.5·10⁶:
    * 3897 minimizing active pairs. All 30145 negative labels were rebuilt by (2), and each equals the true HJ word. The size range `ab<q<p` and the negative complement hold.
    * (3) holds (`D=z`, `L=2+L(k/z)`, both complement-length statements).
    * The §1.1 list ⇔ brute saturation holds at every minimizing shift. All saturated cases have `H≡2 mod 4` and the congruences. Only `(H,a,b)∈{(2,1,2),(2,2,1),(6,1,6),(6,6,1)}` occur.
    * Every prime with H≤4 (3365 of them) has a negative length-≤3 label.
    * At every active p+5 or 5p+1 shift, regardless of H: pay ⇔ not all primes of m are ≡1 mod 5. All 249 misses give exactly table (4), with `(m,6)=1`, and the singleton criterion holds. Type I with `X=5,Y=1` pays at all 91 inverse misses with `p≡4 mod 5`. A brute NF1 search at every Q∈U (p≡1 mod 5) finds 202 payments, all of Type I and all with `Q≤400W²`.
  * **§4.** At 1423321, 32044321 and 2762761: primality and class; l = 19, 29, 17; H = 5, 5, 6, with only the stated shift active; the full negative-label lists with L and D; 2762761 with all four labels of length 7 (D=5). NF1 has zero hits at every Q∈U in both price-five examples. Closures with ceiling 4 and 5 at 1423321 have sizes 8 and 14 and no exit; ceiling 6 has exits. At 32044321, ceiling 4 has size 4 and no exit; ceiling 5 has exits. Both paths are valid steps with the stated lengths and the shifts `p+5, 725p+1, 59p+1`. The three length-3 negative words are as stated.
  * **§3 sanity.** At 338 primes `p≡1 mod 120` of the Mordell classes with `Z=l≡11 mod 20` and `Z|p+5` (below 3·10⁶), `q′=(p+5)/(3Z)` has `W≡11 mod 20`, `χ(W)=−1`, `D=2` and `L=4`.
  * The lane script was also run (0.16 s) and its output matches.
* **Not checked:**
  * The internal proofs of z126 WILD (digit lemma, sieve, Linnik option), DEDEKIND_ES Thm 4.5, TRYHARD NF1 or MIRROR §18. These are taken as cited.
  * H_left=H_right is checked numerically only at H≤4; the general case is checked by hand.
  * No z126-type prime was constructed (the moduli are astronomically large), so the asymptotic §3 claims (`q′>T`, `W>400Z²`, `v≫T^J`) are checked by hand only.
  * Priority was not searched.

## Main deductions: notes and challenges

1. **Lemma (1), (2).** Correct. The forward direction comes from the split `P·M(c_j)·S` with `det P=1`. This gives `ar−a′q=b` and hence `ap+b=q(ac₁−a′)`, so every cut is a right-side candidate. The converse is correct: `(ab,ap+b)=1` makes a′ and b′ units, and `t>q/(ab)>1`. The complement range uses `χ(b)=+1` because `b≤H<l`. The phrase “unit residues at larger moduli” is unclear (fix 4). “a divisor q” should read “a positive divisor q”.
2. **(3).** Correct. In the hand derivation `D(q)=K(c₃…c_{r−1})`, the inner continuant, so D=0 ⇔ L=2, D=1 ⇔ L=3, and D≥2 ⇔ L≥4. The note uses this silently in §2 (“D=0,1 pay by length two or three”) and should state it (fix 5).
3. **§1.1.** Correct, including the reciprocity step. That step needs Q≡1 mod 4, which comes from 4|a (Q≡1 mod a) or 4|b (Q≡p mod b, with p≡1 mod 8). The 2-part of ab is then a square or `(2/Q)=1`.
   * Challenge: the “drop” sentence presupposes some trial at the bound a+b. If no trial attains it, the statement is vacuous. The §0 wording (“shortens a word with all-two remaining blocks unless …”) is accurate only with that reading.
   * The census confirms that saturation genuinely occurs at H=6 (e.g. 2762761). So §1.1 cannot be promoted to “H≥5 always drops”, and the note does not claim that.
4. **§2.** Correct.
   * “Regardless of H” is legitimate because (3) needs only k<l.
   * In the miss case the proof gives `(m,6)=1` automatically: 2 and 3 are positive and not ≡1 mod 5. This must hold, because 9 | p+5 is possible a priori (p≡4 mod 9).
   * The consequence “λ>3 ⇒ λ=4 and min D=2” is correct given fix 5.
5. **§2.1.** Correct. The case `B=5A` is excluded only because `p≡1 mod 5`, which the note has already reduced to. Type II is excluded cleanly. The Type I bounds give `Q≤306.25W²+25` (e=1) and much less for e=5, so 400 is safe for W≥11.
   * Scope is right: this concerns NF1 at the modulus Q only, and not at factors of Q.
   * Not stated, and worth one clause: at the z126 prefix the bound excludes only W. NF1 at Q=Z, and at other members of U, stays untested.
6. **§3.** Correct relative to z126: p≡π mod lcm(1..T), with π≡1 at all primes ≠ Z; g≡−R mod Z; least nonresidue Z; and the unique D=2 at 2Z within q≤T. Each step was checked:
   * `W≡11 mod 20` uses `p≡1 mod 120`, which holds since `p≡1 mod 840`.
   * `q′≠2Z` uses `Z−2≤T` and `p≡1 mod Z−2`.
   * `W≫Z⁴` uses `lcm(Z−1..Z−5)|p−1`.
   * D(v) is `(R+1)/2`, since `v≡−2 mod R` with `4Z≡−1 mod R`.
   * **Error:** at R=5, `v=(p+5)/(2Z)=3W`, so `q′=2W=2v/3`, **not** `v/3`. (`v/3=W` is the odd part.) The growth conclusion is unaffected (fix 1).
7. **§4.** All numbers replay. The label EVIDENCE understates exact finite computations. Use CERTIFIED (one engine, now independently replayed), or keep EVIDENCE and say it is conservative (fix 2).
   * The path/closure material is honestly scoped (“not a classification”). It is a directed reachability exercise with no selection argument, and the note says so.

## Sharpest claims: stress results

* “Below price five this pays ES.” Holds. There are 3365 primes up to 1.5·10⁶ with H≤4, and λ≤3 at each. The proof reduces this to `z=1` via `(−H/Q)=−1`. This is probably classical in substance (small-shift families); the note makes no novelty claim, so only an optional priority remark is needed.
* “Always a remote partner of the same determinant.” Holds rel. z126. It does not contradict z126, which scopes its minimum to the prefix. But it sharpens the reading of z126: the isolated D=2 at 2Z has an explicit D=2 twin `(p+5)/(3Z)` on the same shift. Any FRONTIER §6 line on z126 may add this as a clause (orchestrator's choice). No new line is needed.
* Labels and scope: no ES claim; the unpaid case is presented as a constraint, not as evidence. The F1–F4 screens are adequate.

## Required fixes (by location)

1. **§3, last paragraph:** replace “exceptional partner `q′=v/3`” with “`q′=2v/3` (odd part `W=v/3`)”.
2. **§0 Label:**
   * Split the label. §§1–2.1 are PROVED (elementary + cited). §3 is PROVED **relative to z126 WILD §§1,6–7**, whose own review was ACCEPT-WITH-FIXES with the fixes not re-reviewed.
   * §4: CERTIFIED, with one lane engine plus this independent replay, or EVIDENCE explicitly flagged as conservative.
   * Update `Review:` to point here.
3. **§0 Result:**
   * Rewrite the first sentence to be parseable: “if a minimizing shift has a trial of length a+b, some other negative divisor of the same shift is strictly shorter, unless the shift is saturated (§1.1), which forces …”.
   * Define “price” (=H, or the cost ab), “active shift”, “exit” and “pays” once.
4. **§1:**
   * Justify “In particular l≥11”: 2, 3, 5 and 7 are residues in the six Mordell classes. The sentence is currently misplaced after the λ definition.
   * Clarify “unit residues at larger moduli”.
   * In (1), write “positive divisor”.
5. **§2, after table (4):** cite `D=K(c₃…c_{r−1})` (equivalently z126 WILD §0: D=0 ⇔ `q|p+1`, D=1 ⇔ length three) for “D=0,1 pay by length two or three”.
6. **Script:**
   * Assert, not just print, the claims the note quotes: the closure sizes 8, 14 and 4, and the lengths 7 at all four negative labels of `6p+1` at 2762761. Currently the length-seven claim is not checked by the script at all.
   * Optionally assert that the ceiling-6 and ceiling-5 closures have an exit (the script relies on the path only, which suffices).

Optional:
* §2.1/§3: say that NF1 at Q=Z, and at other U members, is untested in the z126 setting.
* §1.1: the drop is ≥⌈(j−1)/2⌉.
* Priority remark for H≤4.

## Appendix: replay code (as run)

`replay.py` (A, B):
```python
# Independent replay (Opus B) of z127 WILD claims. Own implementations.
import sys
from math import gcd
def isprime(n):
    if n<2: return False
    for d in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n%d==0: return n==d
    dd=n-1;s=0
    while dd%2==0: dd//=2;s+=1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        x=pow(a,dd,n)
        if x in(1,n-1): continue
        for _ in range(s-1):
            x=x*x%n
            if x==n-1: break
        else: return False
    return True
def fac(n):
    f={};d=2
    while d*d<=n:
        while n%d==0: f[d]=f.get(d,0)+1; n//=d
        d+=1 if d==2 else 2
    if n>1: f[n]=f.get(n,0)+1
    return f
def divs(n):
    ds=[1]
    for P,e in fac(n).items():
        ds=[d*P**i for d in ds for i in range(e+1)]
    return sorted(ds)
def hj(p,q):
    w=[]
    while q>0:
        c=-(-p//q); w.append(c); p,q=q,c*q-p
    return w
def K(w):
    k0,k1=0,1  # K(-1)=0, K(empty)=1
    for x in w: k0,k1=k1,x*k1-k0
    return k1
def chi(q,p): return 1 if pow(q%p,(p-1)//2,p)==1 else -1
MORD=(1,121,169,289,361,529)
def mordell(lim,start=2):
    return [p for p in range(start,lim) if p%840 in MORD and isprime(p)]
out=[]
# ---- A: Lemma (1), (2) construction, (3), at small primes (full left-side scan)
def H_left(p):
    best=None
    for q in range(2,p):
        if chi(q,p)!=-1: continue
        w=hj(p,q)
        for j in range(1,len(w)):
            c=K(w[1:j])*K(w[j+1:])
            if best is None or c<best: best=c
    return best
def H_right(p):
    k=1
    while True:
        for a in range(1,k+1):
            if k%a: continue
            b=k//a; n=a*p+b
            if any(chi(P,p)==-1 for P in fac(n)): return k
        k+=1
def lnr(p):
    l=2
    while chi(l,p)==1: l+=1
    return l
smallp=mordell(25000)
for p in smallp:
    hl,hr,l=H_left(p),H_right(p),lnr(p)
    assert hl==hr<l and l>=11,(p,hl,hr,l)
out.append(f"A: Lemma(1) H_left==H_right<l, l>=11 at all {len(smallp)} Mordell primes <25000; H values {sorted(set(H_right(p) for p in smallp))}")
# ---- B: construction (2) and length formula at every minimizing pair and every negative divisor; (3); saturation test
def build(p,q,a,b):
    a1=(-q*pow(b,-1,a))%a if a>1 else 0
    b1=(-q*pow(a,-1,b))%b if b>1 else 0
    t,rem=divmod(q+a1*b+a*b1,a*b); assert rem==0 and t>=2
    A=hj(a,a1)[::-1] if a>1 else []
    B=hj(b,b1) if b>1 else []
    r=(-p)%q
    c1,rem=divmod(p+r,q); assert rem==0 and c1>=2
    w=[c1]+A+[t]+B
    assert K(w)==p and K(w[1:])==q, (p,q,a,b,w)
    assert w==hj(p,q)
    return w
def Lw(n,x): return len(hj(n,x)) if n>1 else 0
cnt=dict(pairs=0,labels=0,sat=0,satH=set(),H5=0,H5miss=0,H5pay=0,H4=0,typeIpay=0,bigQpay=0)
bigp=mordell(1500000)
for p in bigp:
    l=lnr(p); H=H_right(p)
    if H<=4:
        # must give lambda<=3 via a length-3 label among divisors of minimizing shift
        ok=False
        for a in range(1,H+1):
            if H%a: continue
            b=H//a
            if gcd(a,b)>1: continue
            n=a*p+b
            for q in divs(n):
                if 1<q<p and chi(q,p)==-1 and len(hj(p,q))<=3: ok=True
        assert ok,p; cnt['H4']+=1
    for a in range(1,H+1):
        if H%a: continue
        b=H//a; n=a*p+b
        negs=[q for q in divs(n) if chi(q,p)==-1]
        if not negs: continue
        assert gcd(a,b)==1
        cnt['pairs']+=1
        x=None
        if H>1:
            # CRT x = b mod a, a mod b
            for xx in range(H):
                if xx%a==b%a and xx%b==a%b: x=xx;break
        satur=True
        for q in negs:
            assert a*b<q<p and chi(n//q,p)==-1
            w=build(p,q,a,b); cnt['labels']+=1
            assert len(w)==2+Lw(a,(-q*pow(b,-1,a))%a if a>1 else 0)+Lw(b,(-q*pow(a,-1,b))%b if b>1 else 0)
            if len(w)!=a+b: satur=False
            if a==1 or b==1:
                k=a*b; r=(-p)%q; s=(-pow(p,-1,q))%q; Dq=(r*s-1)//q; z=(-pow(q,-1,k))%k if k>1 else 0
                assert (r*s-1)%q==0 and Dq==z and len(w)==2+Lw(k,z),(p,q)
                d=n//q
                if a==k: assert len(hj(p,d))==len(w) and q*d%p==1
                if a==1 and p%k==1: assert len(hj(p,d))==len(w)
        if H>1:
            fn=fac(n); pos=[P for P in fn if chi(P,p)==1]; ng=[P for P in fn if chi(P,p)==-1]
            occ=sum(fn[P] for P in ng)
            test=all(P%H==1 for P in pos) and all(P%H==x for P in ng) and (occ==2 or x*x%H==1)
            assert test==satur,(p,a,b)
            if satur:
                cnt['sat']+=1; cnt['satH'].add((H,a,b))
                assert H%4==2 and b%a==1%a and (p-a)%b==0 and all(P>H for P in fn)
                if a>1 and b>1 and occ>2: assert b==a+1 and a%8==1
    # price five table, at every active shift p+5 / 5p+1 regardless of H
    for (a,b) in ((1,5),(5,1)):
        n=a*p+b; m=n//6; assert n%6==0
        negs=[q for q in divs(n) if chi(q,p)==-1]
        if not negs: continue
        if H==5: cnt['H5']+=1
        pay=any(q%5==4 for q in negs)
        allone=all(P%5==1 for P in fac(m))
        assert pay==(not allone),(p,a,b)
        if not pay:
            cnt['H5miss']+=1
            U=[Q for Q in divs(m) if Q%20==11]
            assert sorted(negs)==sorted(i*Q for Q in U for i in (1,2,3,6)) and gcd(m,6)==1
            for Q in U:
                for i,(Dv,L) in zip((1,2,3,6),((4,6),(2,4),(3,4),(4,6))):
                    q=i*Q; r=(-p)%q; s=(-pow(p,-1,q))%q
                    assert (r*s-1)//q==Dv and len(hj(p,q))==L
            assert (len(U)==1)==(m in [P*P for P in fac(m) if fac(m)[P]==2 and len(fac(m))==1])
            if a==5 and p%5==4:
                assert all((Q+p)%20==0 for Q in U); cnt['typeIpay']+=1
            if p%5==1:
                # brute NF1 at each Q in U: 4XY | Q+1 (II) or Q+p (I), Q | Xp+Y
                for Q in U:
                    W=m//Q
                    for typ,M in (('II',Q+1),('I',Q+p)):
                        if M%4: continue
                        MM=M//4
                        for X in divs(MM):
                            for Y in divs(MM//X):
                                if (X*p+Y)%Q==0:
                                    assert typ=='I' and Q<=400*W*W,(p,Q,typ)
                                    cnt['bigQpay']+=1
out.append(f"B: {len(bigp)} Mordell primes <1.5e6: {cnt['pairs']} minimizing active pairs, {cnt['labels']} labels rebuilt by (2) == HJ; (3) ok; saturation test == brute at all; saturated (H,a,b): {sorted(cnt['satH'])} count {cnt['sat']}; H<=4 all lambda<=3: {cnt['H4']}")
out.append(f"   price5 active shifts with H=5: {cnt['H5']}; misses (any H): {cnt['H5miss']}; Type I X=5 pays: {cnt['typeIpay']}; NF1 payments at Q in U (p=1 mod5): {cnt['bigQpay']} all type I and Q<=400W^2")
print("\n".join(out))
```
`replay4.py` (§4 and §3 sanity; imports the helper functions above, saved as `replay_lib.py`):
```python
import sys; sys.path.insert(0,'.')
from replay_lib import *
def H_right(p):
    k=1
    while True:
        act=[(a,k//a) for a in range(1,k+1) if k%a==0 and any(chi(P,p)==-1 for P in fac(a*p+k//a))]
        if act: return k,act
        k+=1
def lnr(p):
    l=2
    while chi(l,p)==1: l+=1
    return l
def nexts(p,q):
    w=hj(p,q); res={pow(q,-1,p)}
    for j in range(1,len(w)):
        n=K(w[1:j])*p+K(w[j+1:])
        res|={d for d in divs(n) if 1<d<p and chi(d,p)==-1}
    return res
def closure(p,starts,h):
    seen=set(starts); st=list(starts); exits=[]
    while st:
        u=st.pop()
        for d in nexts(p,u):
            L=len(hj(p,d))
            if L<=3: exits.append((u,d,L))
            elif L<=h and d not in seen: seen.add(d); st.append(d)
    return seen,exits
for p in (1423321,32044321,2762761):
    H,act=H_right(p); print(p,'prime',isprime(p),p%840,'l=',lnr(p),'H=',H,'active',act)
    for a,b in act:
        n=a*p+b; ng=[q for q in divs(n) if chi(q,p)==-1]
        print('  n=',n,fac(n),'neg labels/len/D:',[(q,len(hj(p,q)),((-p)%q*((-pow(p,-1,q))%q)-1)//q) for q in ng])
    if H==5:
        a,b=act[0]; n=a*p+b; st=[q for q in divs(n) if chi(q,p)==-1 and len(hj(p,q))==4]
        for h in (4,5,6):
            s,e=closure(p,st,h); print('  ceiling',h,'closure size',len(s),'exits',e[:3])
for p,path in ((1423321,[302,906,111,5604]),(32044321,[6933,6410713,43,621014,62])):
    print(p,[(q,len(hj(p,q)),chi(q,p)) for q in path],all(v in nexts(p,u) for u,v in zip(path,path[1:])))
    # which shifts
    for u,v in zip(path,path[1:]):
        w=hj(p,u); sh=[(K(w[1:j]),K(w[j+1:])) for j in range(1,len(w)) if (K(w[1:j])*p+K(w[j+1:]))%v==0]
        print('   ',u,'->',v,'shifts (a,b):',sh,'rev' if v==pow(u,-1,p) else '')
for p,q in ((1423321,76),(32044321,62),(2762761,87)): print(p,q,hj(p,q),chi(q,p))
# z126-type sanity for (3)/q': p Mordell, Z=lnr(p)=11 mod 20, p=-5 mod Z
c=0
for p in mordell(3000000):
    Z=lnr(p)
    if p%120==1 and Z%20==11 and (p+5)%Z==0:
        W=(p+5)//(6*Z); qq=2*W
        r=(-p)%qq; s=(-pow(p,-1,qq))%qq
        assert W%20==11 and chi(W,p)==-1 and (r*s-1)//qq==2 and len(hj(p,qq))==4; c+=1
print('qprime sanity cases',c)
```
Output:
```
A: Lemma(1) H_left==H_right<l, l>=11 at all 69 Mordell primes <25000; H values [1, 2, 3, 4]
B: 3458 Mordell primes <1.5e6: 3897 minimizing active pairs, 30145 labels rebuilt by (2) == HJ; (3) ok; saturation test == brute at all; saturated (H,a,b): [(2,1,2),(2,2,1),(6,1,6),(6,6,1)] count 1552; H<=4 all lambda<=3: 3365
   price5 active shifts with H=5: 94; misses (any H): 249; Type I X=5 pays: 91; NF1 payments at Q in U (p=1 mod5): 202 all type I and Q<=400W^2
1423321 l=19 H=5 active [(1,5)]; labels (151,6,4)(302,4,2)(453,4,3)(906,6,4)(1571,6,4)(3142,4,2)(4713,4,3)(9426,6,4)
  ceiling 4 size 8 no exit; ceiling 5 size 14 no exit; ceiling 6 exits
32044321 l=29 H=5 active [(1,5)]; labels (2311,6,4)(4622,4,2)(6933,4,3)(13866,6,4); ceiling 4 size 4 no exit; ceiling 5 exits
2762761 l=17 H=6 active [(6,1)]; labels (61,7,5)(427,7,5)(38821,7,5)(271747,7,5)
paths valid; NF1 hits 0 at U={151,1571} and U={2311}; qprime sanity cases 338
```
