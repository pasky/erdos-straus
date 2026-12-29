# Hostile cross-lab review — z126 TWINS (Opus 5.5 on Astra)

Reviewed object: `notes/z126/TWINS.md` at `f5a4d1fe7` (the commit `c284767f2..f5a4d1fe7` changes this one note only; no scripts or data were committed).
Interfaces read: OFFAXIS §§1–4 (`notes/z124/OFFAXIS.md`), CORNERS §4 (`notes/z125/CORNERS.md`), GEOM_LATTICE §2 Thm 1 (`notes/z84/GEOM_LATTICE.md`), all at `f5a4d1fe7`.

**Verdict: ACCEPT-WITH-FIXES** for §§0–3 and §7 (the parts in my scope). I found no mathematical error in §1, in the compression lemma (§2) or in the tail lemma (§3). The fixes below are about exposition, one missing step (the "different trace" claim in §0 is asserted but not argued in §1), quantifiers and notation. No CLAIMED proof of ES; no major flaw; no alert was raised.
**The §0 combined claim** (exclusion outside `O(T^{1−10⁻⁶})` primes) is PROVED only if §§4–6 hold. I checked only their interfaces with §§2–3 and §7 (see §3 below); they are being reviewed separately.
**Triage:** I agree with BARRIER-SCOPED / METHOD-CX and STATUS delta none. Suggested placement: one FRONTIER §6 line, merged with the OFFAXIS same-trace line ("retaining an old inverse-packet slot, or switching to a second mark, pays only at a power-sparse set of p; the CORNERS generator family is identically Type I soluble").

## 1. Line-by-line findings, §§0–3 and §7

### §1 (payment in the CORNERS family): correct, checked by hand and by machine
* Integrality: mod 3 the defining equation reads `−Kb²−1≡0`, so `K≡2 (3)` and `3∤b`. ✓
* `3p+1=4K[(36K−1)b(b+3)−9]`, so `m=(36K−1)b(b+3)−9>0` is an integer. ✓
* First reading `(mu, muK, pmK)`: `1/(mu)+1/(muK)=3/(mK)`, and `3/(mK)+1/(pmK)=(3p+1)/(pmK)=4/p`. ✓ Primality is not used.
* Identity (1): `1/(gAC)+1/(gBC)=v/D`, and `v/D+1/(pD)=4/p` because `4D=pv+1`. ✓ Second reading `v=3, A=1, B=m, g=K`: `m≡−b²≡2 (3)`. ✓ This is GEOM_LATTICE (I) with `e=K, b=1, d=C, t=m`: `C(4Km−1)=3pC=p(1+m)`. ✓ "−p≡(4K+1)/3 (mod 4K)" holds because `3·(4K+1)/3≡1` and `3p≡−1`. ✓
* Numbers at 753001: `4·11·395·130−397=2259003=3p`; `m=51341`; `u=4`; `C=17114`. The third denominator `p·11·51341` is odd. 241: `(3·241+1)/4=181`, whose divisors are `≡1 (3)`. ✓ All six of these facts were replayed, and both readings were verified with exact fractions for `K∈{2,5,8,11,14,17}`, `b<40`, `3∤b` (no primality filter).
* **Gap (F1).** §0 says the family "pays **at a different trace**", but §1 never computes a trace. The traces are `N₁=m(K+1)²` (first reading, `g=m, A=1, B=K`) and `N₂=K(m+1)²`. The packet trace is `K·(3(36K+1))²`. `N₂` differs because `m+1≥4(36K−1)−8>108K+3`. For `N₁` the cleanest argument is OFFAXIS §§3–4: whenever the CORNERS filters pass, the trace already has two reduced orbits, both with `r>1`, so there is no room for an `r=1` (Type I) packet. Otherwise compare directly. This needs a sentence.
* **Wording.** "The readings need not in general be distinct" is misleading. They coincide only when `m=K`, which never happens in this family (`m>K`). Say they are always distinct here.
* §1's closing paragraph (no all-branches inference at 753001 from an asymptotic) is correctly scoped. As an independent spot check, the CORNERS slots `Knxr=188870, 188617` are not among the denominators of either reading. That is consistent with the note, not a test of it.
* Context, not a defect: CORNERS §4 already observed that 753001 is soluble at another window. TWINS upgrades this to *every* member of the CORNERS generator, by an identity. CORNERS's "how to make more tests" recipe therefore cannot produce an ES-hard prime. A pointer from CORNERS §4 (or a FRONTIER §6 note) is advisable; this is an orchestrator decision.

### §2 setup: correct
* (2): `4Kx(nhr−x)=ph+r²` rearranges to `h(4Knxr−p)=4Kx²+r²`. ✓ `(x,h)=1` from (2) and `(r,h)=1`. ✓ The facts imported from OFFAXIS §1 (`K>1`, `r` odd, `h≡3 (4)`, `p∤Knxr`, `(r,Kx)=1`, `X<p` from (4)) are all there. ✓
* Orientation and exchange negate `τ`: `y≡−x` and `r′≡−r (mod h)` because `h|s`. ✓ Conjugating by `J=diag(−1,1)` sends `A↦A⁻¹`, `B↦B⁻¹` letterwise and `(2τ,h)↦(−2τ,h)`. `JYJ` has exponents `+Kn,+n`; its inverse, rotated, is the reversed word `Z W′A^{−n}W′^{−1}`. Reversal maps marks to marks. ✓ The ambiguity in completing `W` (`W·A^c`) commutes with `A^{−n}`, and `τ↦τ+jh` is conjugation by a power of `B`. ✓

### §2 compression lemma: correct (proof checked step by step; machine checks in §2 below)
* Positions: `Y` has `2m` runs with `m` odd, and B-runs sit at even positions, so the second mark is at `2j`, `0<j<m`. Reflection in 0 and in `m` is the same involution `i↦−i`, so "intervening strings inverse" is the same as antisymmetry. ✓
* The composite of the two reflections is `i↦i+4j`, which generates `2l·ℤ/2m` because `m` is odd. The special positions `{0,m,−2j,−2j−m}` lie in the classes `0` and `l (mod 2l)`. So off multiples of `l` the list has period `2l`, and on multiples of `l` each step is `±` according to position. ✓ Reflection plus period gives `e_{2l−i}=−e_i`, so the strings alternate `P,P⁻¹`. ✓
* `W=R^{ε₁}Z^{ε₂}⋯Z^{ε_{2k}}P` with `ε_{2k+1−i}=−ε_i` follows from the run layout (position `m=(2k+1)l` is the central A-run). ✓
* In the ℚ-basis `(1,0),(u,v)`: `R` acts as `[1,0;−2nv,1]` and `Z` as `[1,2Knv;0,1]` (I derived this independently from `R=I−2n(u,v)ᵀ(v,−u)`). ✓ `W₂₂=v·Q₂₂`. ✓
* Transposition: position `2k+1−i` has the opposite letter type, and `(X_i^{ε})ᵀ` is the other shear with exponent `−ε`. So the second half is `Gᵀ`, `Q=GGᵀ` and `H=Q₂₂>0`; the diagonal rescaling does not change `Q₂₂`. ✓ The congruence `H≡1 (4Kn²v²)` holds because every nonconstant path uses both off-diagonal entries. ✓ The ping-pong growth `H≥(t−1)^{2k}`, ending in coordinate 2, and `t−1≥t/2` since `t≥2√2·3`. ✓ The bound `v≡3 (4)` comes from `h≡3`, `H≡1 (4)`, which also excludes `P=∅` (`v=1`). ✓
* "At most 2k H": this depends on the sign pattern being determined by `(k, j/l)`. If it were only constrained to `2^k` patterns, the `k≥2` tuple count in §3 would lose `T^{≈0.48}`. The note asserts the uniqueness ("fixed by k,j/l") with a one-clause reason. I confirmed it by exhaustive search for `k≤5`: for every admissible `J=j/l`, exactly one consistent `±1` pattern exists. The general reason is that the whole orbit is generated from `e₀=1` by the `4j` translation, with prescribed signs. **F2** asks to state this explicitly.
* (4): `Q=R^{ε}Z^{−ε}=[1,−2Knvε;−2nvε,1+4Kn²v²]`. ✓ Then `W₁₂r±2Kx≡0 (h)` from `τ`; reducing mod `H` and cancelling `2K` is legitimate since `H≡1 (4K)`. ✓
* Quantifier defect (F2): "With `k≥1`, `v≡3 (4)` positive, a twin must have …" reads as "for all k, v". It should say "for some `k≥1` and positive `v≡3 (4)`, determined by the word (`2k+1=m/gcd(j,m)`, `v=|P₂₂|`)".

### §3 tail lemma: correct
* `Kn²h≤Kn²(4Kx²+r²)≤5(Knxr)²≪T²`. This also covers `r=1`. ✓ (The note's "F≥1 gives" skips this one-line inequality; F3.) From it, `N=Kn²h²≪T⁴` and `k≪log T`. ✓
* `k≥2`: `h≥K²n⁴v⁵` gives `K³n⁶v⁵≪T²`. The sum of `T^{2/3}n^{−2}v^{−5/3}` converges, with an `O(log²T)` multiplicity. ✓
* `k=1`: the case `x=nvr` is excluded (`v|x`, `v|h`, `v≥3`), so `H≤x+nvr≤2T/(Kn)+2Tv/K`. The note omits this middle bound (F3). Hence `K²n²v≪T`. Together with `Kn²v^{3/2}≪T` (from `h≈4Kn²v³`), the minimum of the two bounds is at most their geometric mean `T^{3/4}n^{−3/2}v^{−1}`. The total is `T^{3/4+o(1)}`. ✓
* Roots: `−4K` is a unit mod the odd number `h`, so it has `≤2^{ω(h)}` roots. ✓ Slopes: the cross determinant `≡0 (h)` and is nonzero for distinct primitive pairs, giving `≪1+UV/h`. ✓ The weight identity `N^{1/6}/(Knh)=K^{−5/6}n^{−2/3}h^{−2/3}`, with `h≥Kn²v³`, is `≤K^{−3/2}n^{−2}v^{−2}`. ✓ Each tuple fixes `p`. ✓ Primality is not used. ✓
* §7 arithmetic: with `Y=T^{10⁻⁵}`, `TY^{−1/6}=T^{1−1/600000}`, and `1/600000>10⁻⁶` absorbs `T^{o(1)}`. ✓

### Interfaces with §§4–6 (taken as stated; the analytic estimates were not reviewed)
* The slot is a p-unit, by exactness in OFFAXIS §1 at every orbit point. A p-unit denominator of an ES triple is `≪T²` (Type II: `<p`; Type I: `F j=p²+4gC²` with `gC≤2T`). So "even unreduced" is meaningfully bounded by the `F≪T²` used in §6. ✓
* §4's `x,r≤U` follows from `h≤√N≤T^{ε/2}` and `F≤4X`. ✓
* (6): the Type II reduction `F/X=1/Y′+1/Z′` is standard. Type I uses GEOM_LATTICE. ✓
* The §7 combination (twin traces with `N>T^ε` handled by (5); `N≤T^ε` by §§4–6 with a `T^{3ε}` parameter cost) is logically sound.
* Consistency with ET: any Type I (`r=1`) packet has `N=k(a+b)²≥4kab>p`, so the small-trace exclusion never conflicts with abundant Type I solutions. This supports §7's last sentence.

### Labels, scope and form (§0)
* The Label "PROVED rel. …" is fine for §§1–3. For the combined §0 sentence it should read "PROVED rel. … subject to review of §§4–6" until that review lands (F6).
* Scope is accurate: it is an upper bound on a transfer method, with no supply statement and no forward words.
* F1 screen row: the text is garbled ("the Jacobi sign at odd K, or the even character … is essential"). Replace it with the concrete obstruction: an odd square `q²` in the class `3n≡−1 (4K)` would need `(3q)²≡−3 (mod 4K)`. That is impossible: for even `K`, `5` is not a square mod 8; for odd `K≡2 (3)`, some prime factor is `≡2 (3)`, where `(−3/ℓ)=−1` (F4).
* Notation clashes (F5): `m` is `(3p+1)/(4K)` in §1 but the half run count in §2; `Y` is a denominator (§§4–5), the word (§2) and the threshold (§3); `H` clashes in §2 and §5 (the note admits this). Rename the §3 threshold `N₀` and the §2 run count `μ`.
* "(also independently pointed out by the director)" is an informal attribution; acceptable but non-standard.
* Review line: replace "none (author self-check)" with a reference to this file.

## 2. Independent replay (exact coverage)
Scripts were run under `uv run --offline --no-project python`, `ulimit -v 2000000`, one process. Their full text is in the appendix; working copies are in `/tmp/twrev_opus_z126/`.
1. **Reduced-packet census plus the mark algorithm.** For all primes `p≡1 (4)` with `5≤p<6000`, I enumerated every reduced OFFAXIS (1) packet: all `X∈(p/4,p)`, all ordered factorizations `X=Knxr` with `K>1` squarefree, then `h=(4Kx²+r²)/F`, `(r,h)=1`, `x≤y`, `r≤2Ksx`. That is 21 166 packets. For each I built `M`, `Y=MXM⁻¹/p` and its reduced word in `⟨A,B⟩` by ping-pong, then found the marks by OFFAXIS's test.
   * Every packet has 1 or 2 marks.
   * There are 12 two-mark packets (397, 733, 2393, 3461, 3917, 5261; six traces). All of them are two-orbit traces; no two-mark one-orbit trace occurred.
   * All have `k=1`, `v=3`. Each satisfies (3) and (4) with `v` read independently as `|P₂₂|` from the run string, `H=h/v=1+4Kn²v²`.
   * No `k≥2` or `v>3` twin occurs in this range. The general case is checked only by the proof and by item 3.
   (This run took 200 s, over the 90 s guideline; it is a one-off.)
2. **Named twins.** For OFFAXIS §5 (`p=16101961`, `K=11, n=6, h=42771`, both orbits) and CORNERS §4 (`753001`, `K=11, n=1, h=1191`, both rows): 18 runs, two marks, `k=1`, `v=3`, `H=14257` and `397` respectively, both `=1+4Kn²v²`, and `x±nvr≡0 (H)` for each packet. The CORNERS generator is exactly the `k=1, v=3, n=1` shape (`h=3(36K+1)`, `H=36K+1`). This positive control should be stated in the note (F7).
3. **Synthetic check of the lemma's forward algebra.** 400 random cases: `K∈{2,3,5,6,7,10,11}`, `n≤3`, `k≤3`, admissible `J`, random `P` with 0, 2 or 4 runs. Building `W` from the unique sign pattern gives a word with exactly two marks in every case, `H>0`, `H≡1 (4Kn²v²)`, `H≥(Kn²v²)^k`, and `H=1+4Kn²v²` when `k=1`. 0 failures.
4. **Sign-pattern uniqueness.** Exhaustive search over `±1` lists for `k≤5` and every `J` coprime to `2k+1`: exactly one pattern each.

**Not checked:** §§4–6 analytic estimates (resultant nonvanishing, the Weil/PNT square test, Erdős–Turán/van der Corput constants and the exponent bookkeeping `.92/.982/.984`); any natural `k≥2` twin; OFFAXIS §3 itself (taken as reviewed); priority.

## 3. Required fixes, by location
* **F1 (§1, supports §0 Result):** compute both payment traces, `m(K+1)²` and `K(m+1)²`, and prove that they differ from `K(3(36K+1))²` (size, and OFFAXIS §§3–4 under the CORNERS filters). Replace "need not in general be distinct" with "distinct, since `m>K`".
* **F2 (§2 lemma statement and proof):** existential quantifiers for `k, v`, defined from the word. State that the sign pattern is unique given `(k, j/l)` (generated from `e₀` along the `4j` orbit), so there are `≤φ(2k+1)≤2k` values of `H`. Note that `((1,0),(u,v))` is a ℚ-basis with integral shear entries.
* **F3 (§3):** insert `Kn²(4Kx²+r²)≤5(Knxr)²`, and `x+nvr≤2T/(Kn)+2Tv/K` in the `k=1` bullet.
* **F4 (§0 F1 row):** replace it with the explicit `(3q)²≡−3 (mod 4K)` obstruction.
* **F5 (notation):** separate `m` (§1/§2), `Y` (§2/§3/§5) and `H` (§2/§5).
* **F6 (§0 Label/Review):** make the combined claim conditional on the §§4–6 review until it lands; cite this review.
* **F7 (§2 or §1):** add the positive control that the CORNERS family and the OFFAXIS §5 twin are exactly `k=1, v=3`, with (4) verified.
* Optional, for the orchestrator: a pointer in CORNERS §4 or FRONTIER §6 saying the CORNERS generator is identically Type I soluble.

## Appendix: replay scripts

### `t.py`
```python
import sys, math
from math import gcd
from collections import defaultdict
def isprime(n):
    if n<2: return False
    i=2
    while i*i<=n:
        if n%i==0: return False
        i+=1
    return True
def sqfree(n):
    i=2
    while i*i<=n:
        if n%(i*i)==0: return False
        i+=1
    return True
def divisors(n):
    ds=[];i=1
    while i*i<=n:
        if n%i==0:
            ds.append(i)
            if i*i!=n: ds.append(n//i)
        i+=1
    return ds
def mul(P,Q):
    return (P[0]*Q[0]+P[1]*Q[2],P[0]*Q[1]+P[1]*Q[3],P[2]*Q[0]+P[3]*Q[2],P[2]*Q[1]+P[3]*Q[3])
def mpow(P,e):
    R=(1,0,0,1)
    if e<0: P=(P[3],-P[1],-P[2],P[0]); e=-e
    for _ in range(e): R=mul(R,P)
    return R
A=(1,0,2,1); B=(1,-2,0,1)
def decompose(G):
    # word w (list of (letter,exp)) with G = ±prod w
    w=[]
    a,b,c,d=G
    guard=0
    while not (c==0 and abs(a)==1):
        guard+=1; assert guard<10000
        if abs(a)>abs(c):
            # left multiply by B^j: a -> a-2jc
            j=round(a/(2*c))
            G=mul(mpow(B,j),G); w.append(('B',-j))  # G_old = B^{-j} G_new
        else:
            j=round(c/(2*a))
            G=mul(mpow(A,-j),G); w.append(('A',j))
        a,b,c,d=G
    # now G=±[1,b;0,1] = ±B^{-b/2 * sign}
    a,b,c,d=G
    bb=b*a  # sign normalize
    assert bb%2==0
    if bb!=0: w.append(('B',-bb//2))
    # merge
    out=[]
    for L,e in w:
        if e==0: continue
        if out and out[-1][0]==L:
            e2=out[-1][1]+e; out.pop()
            if e2: out.append((L,e2))
        else: out.append((L,e))
    return out
def cyc(w):
    w=list(w)
    while len(w)>1 and w[0][0]==w[-1][0]:
        e=w[0][1]+w[-1][1]; L=w[0][0]
        w=w[1:-1]
        if e: w=[(L,e)]+w
        # else letters vanish; loop continues
    return w
def packets(p,Kfix=None,nfix=None):
    res=[]
    for X in range(p//4+1,p):
        F=4*X-p
        for K in divisors(X):
            if K<2 or (Kfix and K!=Kfix) or not sqfree(K): continue
            X1=X//K
            for n in divisors(X1):
                if nfix and n!=nfix: continue
                X2=X1//n
                for x in divisors(X2):
                    r=X2//x
                    q=4*K*x*x+r*r
                    if q%F: continue
                    h=q//F
                    if h<=1 or gcd(r,h)!=1: continue
                    s=n*h; y=s*r-x
                    if y<x or r>2*K*s*x: continue
                    assert 4*K*x*y==p*h+r*r
                    res.append((K,n,h,x,y,r))
    return res
def marks(p,K,n,h,x,y,r):
    s=n*h
    Xm=mul(mpow(A,s),mpow(B,K*s))
    tau=(-K*x*pow(r,-1,h))%h
    M=((r+4*tau*y)//h, -2*(K*x+tau*r)//h, 2*y, -r)
    assert (r+4*tau*y)%h==0 and (2*(K*x+tau*r))%h==0
    det=M[0]*M[3]-M[1]*M[2]; assert det==p
    adj=(M[3],-M[1],-M[2],M[0])
    Y=mul(mul(M,Xm),adj); assert all(e%p==0 for e in Y)
    Y=tuple(e//p for e in Y)
    w=cyc(decompose(Y))
    L=len(w); assert L%2==0
    m=L//2
    mk=[]
    for i in range(L):
        if w[i][0]!='B' or w[i][1]!=-K*n: continue
        if w[(i+m)%L]!=('A',-n): continue
        ok=all(w[(i+t)%L][1]==-w[(i-t)%L][1] for t in range(1,m))
        if ok: mk.append(i)
    return w,m,mk
```

### `run.py`
```python
import sys
sys.path.insert(0,'/tmp/twrev_opus_z126')
from t import *
P0,P1=int(sys.argv[1]),int(sys.argv[2])
stats=defaultdict(int); twins=[]
for p in range(P0,P1):
    if p%4!=1 or not isprime(p): continue
    pk=packets(p)
    bytr=defaultdict(list)
    for t in pk: bytr[(t[0],t[1],t[2])].append(t)
    for key,lst in bytr.items():
        K,n,h=key
        for t in lst:
            w,m,mk=marks(p,*t)
            stats['packets']+=1
            assert len(mk) in (1,2), (p,t,mk)
            assert 0 in mk or True
            if len(mk)==2:
                stats['twinpk']+=1
                i0,i1=mk
                # rotate so mark at 0 is the packet's own (should be position 0 of Z?)
                L=2*m
                d=(i1-i0)%L; j=d//2
                l=gcd(j,m); k=(m//l-1)//2
                # P = runs i0+1..i0+l-1
                Pm=(1,0,0,1)
                for q in range(1,l):
                    Lt,e=w[(i0+q)%L]; Pm=mul(Pm,mpow(A if Lt=='A' else B,e))
                v=abs(Pm[3]); H,rem=divmod(h,v)
                ok = rem==0 and v%4==3 and (H-1)%(4*K*n*n*v*v)==0 and H>=(K*n*n*v*v)**k
                x,r=t[3],t[5]
                if k==1:
                    ok = ok and H==1+4*K*n*n*v*v and ((x+n*v*r)%H==0 or (x-n*v*r)%H==0)
                stats['ok' if ok else 'BAD']+=1
                stats['k=%d'%k]+=1
                twins.append((p,K,n,h,len(lst),t[3],t[5],v,H,k,ok))
        if len(lst)>=2: stats['two_orbit_traces']+=1
print(dict(stats))
for tw in twins[:40]: print(tw)
```

### `ex.py`
```python
import sys
sys.path.insert(0,'/tmp/twrev_opus_z126')
from t import *
from fractions import Fraction as Fr
cases=[(16101961,11,6,42771,11,5545),(16101961,11,6,42771,99817,1),(753001,11,1,1191,10,1717),(753001,11,1,1191,13,1319)]
for p,K,n,h,x,r in cases:
    s=n*h; y=s*r-x
    assert 4*K*x*y==p*h+r*r and gcd(r,h)==1
    w,m,mk=marks(p,K,n,h,x,y,r)
    L=2*m; j=((mk[1]-mk[0])%L)//2 if len(mk)==2 else None
    l=gcd(j,m) if j else None
    for v in [3,7,11]:
        if h%v==0:
            H=h//v
            print(p,K,n,h,(x,r),'runs',L,'marks',mk,'k',(m//l-1)//2 if l else None,'v',v,'H',H,H==1+4*K*n*n*v*v,[(x+e*n*v*r)%H for e in(1,-1)])
# section 1
for K in [2,5,8,11,14,17]:
  for b in range(1,40):
    if b%3==0: continue
    t=4*K*(36*K-1)*b*(b+3)-(36*K+1)
    assert t%3==0; p=t//3
    m=(3*p+1)//(4*K); assert 4*K*m==3*p+1 and m==(36*K-1)*b*(b+3)-9 and m%3==2
    u=(K+1)//3; C=(1+m)//3
    for tr in [(m*u,m*u*K,p*m*K),(K*C,K*m*C,p*K*m)]:
        assert Fr(1,tr[0])+Fr(1,tr[1])+Fr(1,tr[2])==Fr(4,p)
p=753001; m=(3*p+1)//44; print('753001',m,m*4,m*44,(1+m)//3, isprime(p), p%840)
print('241:',(3*241+1)//4, [d%3 for d in divisors((3*241+1)//4)])
```

### `signs.py`
```python
import itertools
from math import gcd
for k in range(1,6):
    mp=2*k+1; L=2*mp
    for J in range(1,mp):
        if gcd(J,mp)!=1: continue
        sols=set()
        for bits in itertools.product([1,-1],repeat=L):
            e=list(bits)
            if e[0]!=1 or e[mp]!=1 or e[2*J%L]!=1 or e[(2*J+mp)%L]!=1: continue
            ok=True
            for c in (0,2*J%L):
                fixed={c,(c+mp)%L}
                for i in range(L):
                    if i in fixed: continue
                    if e[(2*c-i)%L]!=-e[i]: ok=False;break
                if not ok: break
            if ok: sols.add(tuple(e))
        eps=[tuple(s[i] for i in range(1,2*k+1)) for s in sols]
        print(k,J,len(sols),eps)
```

### `synth.py`
```python
import sys,random,itertools
sys.path.insert(0,'/tmp/twrev_opus_z126')
from t import *
exec(open('/tmp/twrev_opus_z126/signs.py').read().split('for k in')[0])
def pattern(k,J):
    mp=2*k+1; L=2*mp
    for bits in itertools.product([1,-1],repeat=L):
        e=list(bits)
        if e[0]!=1 or e[mp]!=1 or e[2*J%L]!=1 or e[(2*J+mp)%L]!=1: continue
        ok=True
        for c in (0,2*J%L):
            fixed={c,(c+mp)%L}
            for i in range(L):
                if i in fixed: continue
                if e[(2*c-i)%L]!=-e[i]: ok=False;break
            if not ok: break
        if ok: return e[1:2*k+1]
random.seed(1); bad=0; cnt=0
for trial in range(400):
    K=random.choice([2,3,5,6,7,10,11]); n=random.randint(1,3); k=random.randint(1,3)
    J=random.choice([j for j in range(1,2*k+1) if gcd(j,2*k+1)==1])
    eps=pattern(k,J)
    lp=random.choice([0,2,4])  # P has lp runs (l-1)
    Pw=[]
    for q in range(lp):
        Pw.append(('A' if q%2==0 else 'B', random.choice([-3,-2,-1,1,2,3])))
    Pm=(1,0,0,1)
    for Lt,e in Pw: Pm=mul(Pm,mpow(A if Lt=='A' else B,e))
    Rm=mul(mul(Pm,mpow(A,-n)),(Pm[3],-Pm[1],-Pm[2],Pm[0])); Zm=mpow(B,-K*n)
    Q=(1,0,0,1)
    for i,e in enumerate(eps): Q=mul(Q,mpow(Rm if i%2==0 else Zm,e))
    W=mul(Q,Pm)
    Winv=(W[3],-W[1],-W[2],W[0])
    Y=mul(mul(mul(Zm,W),mpow(A,-n)),Winv)
    w=cyc(decompose(Y)); L=len(w); m=L//2
    mk=[i for i in range(L) if w[i]==('B',-K*n) and w[(i+m)%L]==('A',-n) and all(w[(i+t)%L][1]==-w[(i-t)%L][1] for t in range(1,m))]
    v=abs(Pm[3]); h=abs(W[3]); H=h//v
    ok = len(mk)==2 and h%v==0 and (H-1)%(4*K*n*n*v*v)==0 and H>=(K*n*n*v*v)**k and (k>1 or H==1+4*K*n*n*v*v)
    cnt+=1
    if not ok: bad+=1; print('BAD',K,n,k,J,Pw,len(mk),v,h)
print(cnt,bad)
```
