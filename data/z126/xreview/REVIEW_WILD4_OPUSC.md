# Hostile review C of z126 WILD4 R2 (§§8–11) at `cb492e8b4`

Reviewer: Opus 5.5 (Claude), independent cross-lab review of Astra-authored R2. Scope requested: R2 §§8–9 with arithmetic,
exact transfer to §7, interfaces (§§7→8→9→10–11) and examples. Read via `git show cb492e8b4:notes/z126/WILD4.md`;
the diff `9019e3b18..cb492e8b4` touches only the note (no scripts/data were added by R2).

**Verdict: ACCEPT-WITH-FIXES.** No flaw found in the mathematics of §8 (Theorem E, (12)–(17), the two marker rules,
the gap-eight lemma) or in the elementary arithmetic of §11 that proves Theorem F given the §10 lemma and the §5 block
lemma. Every §8 statement survived an exhaustive independent replay at all primes `p≡1 mod 4`, `p<4000`, and the §11
pins survived an end-to-end toy replay with ~195-digit primes. Fixes are about triage, labels, scope wording and the
absence of any R2 replay. No CLAIMED proof of ES; nothing here bears on ES at a prescribed prime.

Triage recommendation: **METHOD-CX** (F: constructed infinite family where one Type I target absorbs signed carries of
both signs from failed, negatively-signed windows) plus at most one FRONTIER §6 line for the §8 gap-eight constraint
(BARRIER-SCOPED). STATUS delta: none (agree).

## 1. Line-by-line checks (hand)

**§8 (12) and converse.** Forward: `n=dac`, `T=dc²`, `n²/T=da²`, `pn+T=dc(pa+c)=dc·fb`. Converse: `T|n² ⇒ T|H²`
prime-wise (`v(T)≤2v(n)` ⇒ `v(T)≤2min(v(T),v(n))`); `dac=n`, `dc²=T`; `(H,f)=1` and `(c,f)=1` since a common prime
would divide `4n−f=p` while `n<p`; `f(a+b)=c(4da²+1)` gives `e`, and `4dabc=p(a+b)+c` gives `4dab=pe+1`. Correct.
Also `m=(pn+T)/f` is injective in T, so T ↔ Type I triple through n is a bijection (used implicitly in "exactly one").

**(13).** From (10): `f²−16T=f²−4(k_if−k_i²−4U_iq_i)=(f−2k_i)²+16U_iq_i`. Correct.

**Theorem E.** (14)⇔square-relaxation: `t|X² ⇒ t|l²`, `C=l²/t` integral; `n=Cx(x+y)`, `(k,Cx)=1` since `Cx|X` and
`(k,X)|p`; so `k|n²⇔k|(x+y)²` and `k|n⇔k|x+y`. Matches MINWIND §6 (5) `p+k=4Cxy, k|(x+y)²` (checked in the source).
(16) `pn+kt=pX+t(p+k)=X(p+4t)`; `(k,t)=1`; `kt|n²`. So (12)⇔`f|XN`⇔(15) with `J=gcd(f,X)`. J=1 ⇒ II: `f|4(n+t)`, f odd,
`t|g²` for `g=(t,n)`, `u=t/g`, `v=n/g` coprime divisors of n with `f|u+v` (using `(f,n)=1`). Converse for square Δ:
`√Δ` odd, roots integral of opposite parity, even root `4t` (product `4T`), `k≡f≡3 mod 4`, `4t<f<4n` so `X=n−t>0`.
All correct.

**(17) and the rules.** `j_i=(k_ia−c)/q_i>0⇔k_in>T`; `D_i<k_in/q_i<n<p`; `U_i=D_i−B_ik_i` expands with
`4n=p+k+4t` to `(k_i−k)(4t−k_i)/(4q_i)`. Rule 1 (`q_i|X`): `4q_i|k−k_i`, `k≥k_i`. Rule 2 (`q_i|N`): `4t≢k_i mod 4`
excludes `4t=k_i`, so `v≥1`. Exhaustive for prime `q_i` since `b=XN/(Hf)`. Gap-eight: `+1` impossible under rule 1
mod 4 ⇒ `k_i=k+4`, `v=1`, `4t>k+4`; then `−1` under rule 1 forces `k=4t−1+4q_i>4t`, contradiction ⇒ `q_−=4t−k+4`.
Correct. Note `k_i` is the residue of `−p` mod `4q_i` (B_i integral), so `k_i≡3 mod 4` automatically; the hypothesis
"`0<k_i<q_i`" is a real restriction (my first replay mis-coded `k_i=−p mod q_i` and the B_i assertion caught it — worth
one clarifying clause in the note).

**Theorem F / §11 arithmetic** (checked by hand; §10 read for interface/uniformity only):
* Levels: `k_i≡K_c≡3 mod 16` (since `16|2H₀`), pairwise coprime (differences `4(i−j)H₀`, `2(2c−2i)H₀`, primes `<P`
  divide H₀). (20) integers are K₀-free mod `k_i`; forbidding their primes for all levels makes (20) hold. `h_i=(i−c)H₀`
  is an integer (H₀ even), primes in H₀, `(h_i,k_i)=1`.
* t pins: `q_i≡2−k_i` unit mod `k_j` by (20); `q_i≡1 mod 16`; unit at J_c and K_c primes; Maynard admissibility
  (all primes ≤R pinned, R>P>10M). Cut chosen after t but among `M−1` cuts fixed before t: uniformity OK.
* p pins: at 2 (`f≡7 mod 16`, `2∥n`, `X_i≡1 mod 4`), odd H₀ (`f≡0`, `−4t≡1≡p` consistent), `k_i`, primes of k
  (exact valuations of `k/r`, `k∤n`, `k|n²`), t (exact valuation, `t|X`), `f/J`, J, `q_i²` (`q_i∥X_i`, `q_i|N`).
  `V_i≡1/8 mod k_i`, `G≡−1/L mod f/J`, `G≡1/L mod J`. Hypotheses of the §10 lemma (offsets `k_i,f`, differences
  `f−k_i=k+q_i` pinned) are met.
* Markers: `q_i|N`, `q_i∤Hf`, `k_in>T` ⇒ rule 2 with `v=1`, `U_i=(k_i−k)/4=h_i`. Sign chain `(q_i/p)=…=(2/k_i)=−1`
  is right but silently uses `q_i≡1 mod 4` (for `(−1/q_i)=1` and Jacobi reciprocity) — state it.
* Source failure: `(k_i,pX_i)=1`; trivial V-part ⇒ ratio `2^e`, `|e|≤4`, `k_i>17`; else ≤3 (note: 9) classes, charged
  by (18). Correct.
* Target: inversion fixes `α∈{0,1}`; proper `a,b≤t/R` and `R>10J_ckL²` give rational equality (21); `a=b=1`, `e=±1`;
  α=0 ⇒ `(n/t)^{±1}`, passes iff J=1 (≡+1 mod J); α=1 ⇒ only `u/v=2/r`, ratio `pn/(kt)`; the `a` or `b=t` cases die at
  `v_r` (`r²∥k`, `r∥L`) or `v_2` (`2∥L`). Ratio↔unordered completion is a bijection (coprime divisor ratios of `pn`).
  So exactly one Type I and 0/1 Type II completions through n, as claimed.
* Deletions: sources ≤1/4 via K₀ before t; target `≪_m τ(tL)²2^{ω(f)}/φ(f)<1/4` via t large; uniform in pins as §10
  asserts (its upper/lower sieve constants depend only on m; W/φ(W) factors match between (19) and part 1). I found no
  uniformity leak, but did not re-derive the §10 sieve bounds in detail.

## 2. Independent replays (single engine, Python via `uv`, `ulimit -v ≤1.5 GB`, one process each, all <50 s)

Scratch `mktemp -d` (`/tmp/wild4c.*`). Scripts reproduced in the appendix.

1. **`e.py 4000`** (48.8 s). For every prime `p≡1 mod 4`, `p<4000` (269 primes): enumerate **all** ES triples
   independently (least denominator x, divisors of `(px)²`), classify Type I/II. For every Type I triple and every
   p-free denominator `n<p` (8988 slots): (12) holds; on square Δ (225 slots) the root decomposition satisfies (14),
   `T=kt`, `f|XN`; J=1 ⇒ a Type II triple through n exists (96/96); mixed splits 129, of which 61 have **no** Type II
   through n (e.g. `p=29,n=11,k=11,t=1,J=5`), confirming "need not hold". Converse: brute force over all `n<p` and all
   `(k,t)` with `k+4t=f` satisfying (14)–(15) (225 hits) — each is an actual Type I triple. Markers (173 prime
   `q|b`, `0<k_i<q`, `k_in>T`): (17), (10), (13), `T|D_i²`, `f|E_i`, `0<D_i<p`, and the two rules all asserted; 3 unit
   `+1` carries, all with `k_i=k+4`, `q=4t−k−4`. No triple carried both unit signs (gap-eight case vacuous here).
2. **`toy.py 1200000 240`** (24 s, NULL/DATA). Square-Δ data (14)–(15) with `k<240`, `p<1.2·10⁶`: 42337 targets, 8429
   markers. Targets with both carry signs: 41; both signs from windows failing in all triples: 1 (`p=109873, k=7,
   t=82`, markers 13 (U=−25, **positive** sign) and 173 (U=37)); both signs from failed **negative** windows: **0**.
   So the F phenomenon is invisible at small heights; F's existence is purely the construction.
3. **`f11.py`** (0.13 s). End-to-end toy of §11 with s=1, M=2, toy `H₀=8·840`, cut c=3/2, `r=11`
   (`K₀=28771`, `k_1,k_2,K_c=55651,82531,69091`, `h=∓3360`), **t prime** `2959669947351350831351381` with both
   `q_i=4t−k_i` prime, J ∈ {1, 53} (53 a fresh prime with `53∥f`). CRT-built p prime (195/194 digits). Asserted: all pins
   compatible, (14), `k∤n`, the Type I triple valid, `q_i|b`, `U_i=h_i`, `(q_i/p)=−1`, `q_i∥X_i`, `V_i≡1/8`, none of the
   27 trivial source ratios ≡−1 mod `k_i`, the G residues, and the **complete** list of target ratios
   `p^α(a/b)(u/v)G^e` (a,b|t, u,v|L, |α|,|e|≤1) ≡−1 mod f: exactly `{pn/(kt)}^{±1}` plus `{n/t}^{±1}` iff J=1.

## 3. What was not checked
* §10 sieve lemma: read for hypotheses, interface and uniformity in the pins; not re-derived (BV/Cauchy step, fundamental
  lemma parameters, harmonic mass bounds). §5 block lemma: not re-audited (R1 reviews A/B).
* Non-elementary ratios (V_i- or G-parts other than `1,V,V⁻¹`): handled in the note only by the §10 deletion; the toy
  never factors V_i or G, so source failure and target uniqueness at the toy p are verified **only on elementary
  ratios**. The toy uses t prime (bypassing the R-rough mechanism and the (21) size bound) and a small J, not `J_c`
  pinned on t; toy H₀ omits `∏_{ℓ≤P}ℓ`.
* R1 §§1–7 not re-reviewed beyond the §7 interface (Lemma D converse, used by (17)).

## 4. Required fixes (by location)
1. **§0 Triage** — "positive subfamily and transfer (R2)" is not an AGENTS.md class. Use `METHOD-CX` (R2), and if
   promoted, one FRONTIER §6 line for the §8 gap-eight constraint (BARRIER-SCOPED). STATUS delta none.
2. **§0 R2 Result and Theorem F, "bounded nonzero carries"** — say "bounded independently of p and t; `|U_i|≥H₀/2`
   (astronomically large, ≥ primorial of P)". As written a reader may take these for small/unit carries; R2 does **not**
   realize unit carries of both signs, and §8 shows that on one square-Δ triple that would need prime markers
   `4t−k∓4` (gap eight). Add this sentence to the R2 scope line.
3. **§0 Label** — split: §8 PROVED (elementary, rel. §7/z84 parametrization); §§9–11 PROVED rel. BV (name it — it is
   used directly in §10, not only via §5), fixed-dimensional upper/lower sieve with fundamental lemma, Mertens,
   divisor bound, quadratic reciprocity and the §5 block lemma; ineffective.
4. **R2 replay/examples** — R2 has none. Add a short replay for Theorem E/(17) (e.g. the `p=29` mixed split without II
   and one marker instance) and a toy §11 CRT instance; this review's `e.py`/`f11.py` may be cited, labelled
   single-engine EVIDENCE.
5. **§11 sign chain** — insert "`q_i≡1 mod 4` (as `t≡1 mod 4`, `k_i≡3 mod 16`)" before reciprocity.
6. **§8 "Moving the marker"** — add "here `k_i` is the residue of `−p` modulo `4q_i`, required to lie below `q_i`".

Recommended (non-blocking): notation collisions (H = `gcd(k,q+1)` / `(T,n)`; F = `k+4B` / weight; L, M, N, J, A, C
each reused in §§5, 8, 10, 11) — rename in R2; "interval of length 8A" can be "4A"; in F say "completions through n"
for "completions at n"; §1's "`k|u+v`" should read "after scaling by `k/gcd(k,u+v)`" (conclusion unaffected, used again
in §11).

## Appendix: replay scripts

### `e.py` (run: `ulimit -v 900000; timeout 88 uv run --offline --no-project python e.py 4000`)
```python
# Independent check of WILD4 §8 (Theorem E, (13), (17), marker rules) by full triple enumeration.
from math import isqrt, gcd
import sys
def isprime(v):
    if v<2: return False
    if v%2==0: return v==2
    r=isqrt(v); i=3
    while i<=r:
        if v%i==0: return False
        i+=2
    return True
def factor(n):
    F={};d=2
    while d*d<=n:
        while n%d==0: F[d]=F.get(d,0)+1; n//=d
        d+=1
    if n>1: F[n]=F.get(n,0)+1
    return F
def divs_from(F):
    D=[1]
    for q,e in F.items():
        D=[x*q**i for x in D for i in range(e+1)]
    return D
def triples(p):
    out=set()
    for x in range(p//4+1, 3*p//4+1):
        A=4*x-p
        if A<=0: continue
        M=p*x
        F=factor(x); F[p]=F.get(p,0)+1
        F2={q:2*e for q,e in F.items()}
        for dl in divs_from(F2):
            if dl> M: continue
            if (M+dl)%A: continue
            y=(M+dl)//A; z0=M+M*M//dl
            if z0%A: continue
            z=z0//A
            if y<x: continue
            out.add(tuple(sorted((x,y,z))))
    return out
P=int(sys.argv[1])
stats=dict(primes=0,typeI_slots=0,sq=0,E_ok=0,J1=0,J1_II=0,mixed=0,mixed_noII=0,markers=0,first=0,second=0,plus=0,minus=0,both=0,conv=0)
ex_mixed=[];ex_both=[]
for p in range(5,P,4):
    if not isprime(p): continue
    stats['primes']+=1
    tr=triples(p)
    for t3 in tr:
        assert 4*t3[0]*t3[1]*t3[2]==p*(t3[0]*t3[1]+t3[1]*t3[2]+t3[0]*t3[2])
    S=set(tr)
    slotsII={}
    for tt in S:
        for n in set(tt):
            if n<p and n%p:
                rest=list(tt); rest.remove(n)
                if all(r%p==0 for r in rest): slotsII[n]=True
    found=set()
    for tt in S:
        pf=[v for v in tt if v%p]
        if sum(1 for v in tt if v%p==0)!=1: continue
        for idx in range(len(pf)):
            n=pf[idx]; m=pf[1-idx] if len(pf)==2 else None
            if m is None or n>=p: continue
            stats['typeI_slots']+=1
            f=4*n-p; T=f*m-p*n
            assert T>0 and (n*n)%T==0 and (p*n+T)%f==0
            Dl=f*f-16*T
            if Dl<0 or isqrt(Dl)**2!=Dl: continue
            stats['sq']+=1
            r=isqrt(Dl); z1=(f+r)//2; z2=(f-r)//2
            k=z1 if z1%2 else z2; t4=f-k; assert t4%4==0; t=t4//4
            X=n-t; N=p+4*t
            assert k%4==3 and k*t==T and 4*X==p+k and (X*X)%t==0 and (n*n)%k==0 and (X*N)%f==0
            stats['E_ok']+=1
            found.add((n,T))
            J=gcd(f,X)
            if J==1:
                stats['J1']+=1
                if n in slotsII: stats['J1_II']+=1
            else:
                stats['mixed']+=1
                if n not in slotsII:
                    stats['mixed_noII']+=1
                    if len(ex_mixed)<3: ex_mixed.append((p,n,k,t,J))
            # markers
            H=gcd(T,n); b=(p*n+T)//(H*f); assert b*H==m
            Us=[]
            for q in factor(b):
                ki=(-p)%(4*q)
                if not(0<ki<q and ki*n>T): continue
                stats['markers']+=1
                Bi=(p+ki)//(4*q); assert 4*Bi*q-ki==p
                Di=(ki*n-T)//q; assert (ki*n-T)%q==0 and 0<Di<p
                Ui=Di-Bi*ki
                assert 4*q*Ui==(ki-k)*(4*t-ki)
                assert ki*f-4*T==ki*ki+4*Ui*q
                Ei=Bi*p-Di; assert (Di*Di)%T==0 and Ei%f==0
                assert Dl==(2*ki-f)**2+16*Ui*q
                if X%q==0:
                    stats['first']+=1; v=(k-ki)//(4*q); assert (k-ki)%(4*q)==0 and v>=0 and Ui==v*(ki-4*t)
                if N%q==0:
                    stats['second']+=1; v=(4*t-ki)//q; assert (4*t-ki)%q==0 and v>=1 and 4*Ui==v*(ki-k)
                Us.append((Ui,q,ki))
                if Ui==1: stats['plus']+=1; assert ki==k+4 and q==4*t-k-4
                if Ui==-1: stats['minus']+=1
            us=[u for u,_,_ in Us]
            if 1 in us and -1 in us:
                stats['both']+=1
                qm=[q for u,q,_ in Us if u==-1]; assert qm==[4*t-k+4]
                if len(ex_both)<3: ex_both.append((p,n,k,t,Us))
    # converse: enumerate all (k,t) data (14)-(15) at every n<p
    for n in range(p//4+1,p):
        f=4*n-p
        for t in range(1,(f-3)//4+1):
            k=f-4*t; X=n-t; N=p+4*t
            if (X*X)%t or (n*n)%k or (X*N)%f: continue
            stats['conv']+=1
            assert (n,k*t) in found, (p,n,k,t)
print(stats); print('mixed_noII ex',ex_mixed); print('both ex',ex_both)
```

### `f11.py` (run: `ulimit -v 1500000; timeout 88 uv run --offline --no-project python f11.py`)
```python
# Toy end-to-end replay of the WILD4 §11 pins (s=1, M=2, toy H0=8*840, t prime instead of R-rough),
# checking every claim that does not need the §10 sieve: (14), the Type I triple, markers, U_i=h_i,
# signs, trivial source ratios, and ALL target ratios with G-part in {1,G,1/G}.
import random
from math import gcd
random.seed(1)
def mr(n):
    if n<2: return False
    for q in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n%q==0: return n==q
    d=n-1;s=0
    while d%2==0: d//=2;s+=1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37,41):
        x=pow(a,d,n)
        if x in (1,n-1): continue
        for _ in range(s-1):
            x=x*x%n
            if x==n-1: break
        else: return False
    return True
def crt(a1,m1,a2,m2):
    g=gcd(m1,m2); assert (a1-a2)%g==0,(m1,m2)
    l=m1//g*m2; x=(a1+(a2-a1)//g*pow(m1//g,-1,m2//g)*m1)%l
    return x,l
def facsmall(n):
    F={};d=2
    while d*d<=n:
        while n%d==0: F[d]=F.get(d,0)+1;n//=d
        d+=1
    if n>1: F[n]=F.get(n,0)+1
    return F
H0=8*840; r=11
for j in range(1,10**6):
    K0=211+1680*j
    k1,k2,Kc=K0+4*H0,K0+8*H0,K0+6*H0
    if Kc%121 or Kc%1331==0: continue
    ks=[k1,k2]
    if any(gcd(a,b)>1 for a,b in ((k1,k2),(k1,Kc),(k2,Kc))) or any(gcd(a,H0)>1 for a in ks+[Kc]): continue
    ok=all(gcd(ki,v)==1 for ki in ks for v in [2-k1,2-k2,1+k1,1+k2,2+Kc,3+Kc])
    if ok and min(ks)>17: break
k=Kc; L=2*k//r; hs=[k1-k for k1 in ks]; hs=[(ki-k)//4 for ki in ks]
print('K0',K0,'k1,k2,Kc',k1,k2,Kc,'h',hs, facsmall(Kc))
assert hs==[-H0//2,H0//2]
# t
a,m=crt(1,4,(-1*pow(4,-1,105))%105,105)
a,m=crt(a,m,2*pow(4,-1,k1*k2)%(k1*k2),k1*k2)
for l in facsmall(Kc):
    for w in range(1,l):
        if (4*w)%l and all((4*w-ki)%l for ki in ks): break
    a,m=crt(a,m,w,l)
base=a+m*random.randrange(10**8,10**9)
x=base
while True:
    if mr(x) and mr(4*x-k1) and mr(4*x-k2): break
    x+=m
t=x; qs=[4*t-ki for ki in ks]; f=k+4*t; N0=None
print('t',t,'q',qs)
assert all(q%ki==2 for q,ki in zip(qs,ks)) and all(gcd(q,k*t*f)==1 for q in qs)
# a small prime J || f, fresh
FJ=None
for l in range(11,10**6,2):
    if f%l==0 and all(l%d for d in range(3,int(l**.5)+1,2)):
        if f%(l*l) and gcd(l,k*k1*k2*t*qs[0]*qs[1]*H0)==1: FJ=l;break
print('J candidate',FJ)
def build(J):
    a,m=1,H0
    for ki in ks: a,m=crt(a,m,1,ki)
    for l,e in facsmall(k).items():
        v=e-1 if l==r else e  # valuation of k/r
        mod=l**(v+1); a,m=crt(a,m,(4*l**v-f)%mod,mod)
    a,m=crt(a,m,(-k)%(t*t),t*t)
    a,m=crt(a,m,(-4*t)%(f//J),f//J)
    if J>1: a,m=crt(a,m,(-k)%J,J)
    for q in qs: a,m=crt(a,m,(-4*t)%(q*q),q*q)
    return a,m
for J in (1,FJ):
    a,m=build(J)
    p=a
    while not mr(p): p+=m
    X=(p+k)//4; n=X+t; N=p+4*t; T=k*t
    assert 4*X==p+k and n<p and (X*X)%t==0 and (n*n)%k==0 and n%k and f%J==0 and X%J==0 and N%(f//J)==0
    H=gcd(T,n); c=T//H; aa=n//H; d=H*H//T; b=(p*n+T)//(H*f); assert (p*n+T)%(H*f)==0
    e=(aa+b)//c; assert (aa+b)%c==0 and 4*d*aa*b==p*e+1
    x1,y1,z1=d*aa*c,d*b*c,p*d*aa*b; assert x1==n and 4*x1*y1*z1==p*(x1*y1+y1*z1+z1*x1)
    for q,ki,h in zip(qs,ks,hs):
        assert b%q==0 and ki*n>T and (p+ki)%(4*q)==0
        Bi=(p+ki)//(4*q); Di=(ki*n-T)//q; assert (ki*n-T)%q==0 and Di-Bi*ki==h
        assert pow(q,(p-1)//2,p)==p-1
        Xi=(p+ki)//4; assert Xi%q==0 and Xi%(q*q); V=Xi//q
        assert V*8%ki==1 and gcd(V,ki)==1
        R=[pow(p,al,ki)*pow(q,be,ki)*pow(V,ga,ki)%ki for al in (-1,0,1) for be in (-1,0,1) for ga in (-1,0,1)]
        assert ki-1 not in R
    G=n//(t*L); assert n%(t*L)==0 and gcd(G,t*L*f)==1
    if J>1: assert G*L%J==1 and (G*L+1)%(f//J)==0
    else: assert (G*L+1)%f==0
    divL=[u for u in range(1,L+1) if L%u==0]
    hit=set()
    from fractions import Fraction as Fr
    for al in (-1,0,1):
      for ab in ((1,1),(t,1),(1,t)):
        for u in divL:
          for v in divL:
            for ee in (-1,0,1):
              num=pow(p,max(al,0))*ab[0]*u*pow(G,max(ee,0)); den=pow(p,max(-al,0))*ab[1]*v*pow(G,max(-ee,0))
              if (num-(-den))%f==0: hit.add(Fr(num,den))
    want={Fr(p*n,k*t),Fr(k*t,p*n)}|({Fr(n,t),Fr(t,n)} if J==1 else set())
    print('J',J,'p digits',len(str(p)),'hits',len(hit),'== expected',hit==want)
    assert hit==want
print('ALL OK')
```

`toy.py` (NULL search in §2 item 2) is the obvious enumeration over `k<240`, divisors t of `X²`, checking (14)–(15),
markers via (17), window failure by residues of divisors of `pX_i` mod `k_i`, and Euler's criterion; not reproduced.
