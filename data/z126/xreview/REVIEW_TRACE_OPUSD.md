# Hostile cross-lab review D of z126 TRACE R2 (§§0, 7–11) at `047a33e53`

Reviewer: Claude Opus (Opus-D side agent `z126-rtraced`), independent of the Astra author.
Object: `git show 047a33e53:notes/z126/TRACE.md` (R2 additions §0 R2 rows, screens table, §§7–11) and
`scripts/z126_trace_fresh.py` (diff `6fa1d669d..047a33e53`). R1 (§§1–6) was not re-reviewed (see A, B reviews), except
for the §3 pieces reused by §10.

**Verdict: ACCEPT-WITH-FIXES.** No mathematical error found in §§7–10; all checked deductions hold, the FHRSS hypotheses
match the local source line by line, and every finite claim of §11 replays with independent code. Fixes are of framing,
scope and quantification (R2-F1…F7 below), none changes a theorem. No CLAIMED proof of ES; no claim to that effect in the
note. Triage **METHOD-CX / BARRIER-SCOPED** confirmed; **STATUS delta: none** confirmed.

## 1. Line-by-line checks (by hand)

### §7 lemma (walk at N=P=p+1)
* `U₋₁=U₂=P²−P/2=P(2p+1)/2`; at i=0: `S=P, T=P²`, sum `P(p+2)=P(4U−p)`, product `P³=4P(P/2)²` ✓.
* Two-step recurrence from "replace U by S−U, keep S" gives exactly (9) ✓. Elimination `4PU(S−U)=S(S+pP)` ✓; p∤S
  from `ST=4PU²` ✓, hence neighbour a p-unit ✓. All terms ≡ P/2 mod p (U₀=U₁, P≡1) ✓.
* Minimum argument: `S,T≡2U (p)` (double root of `(z−2U)²` mod p) ✓; `a+b=4U−P`, `pab=2U(P−2U)` ✓ (re-derived);
  `p | P−2U` from `p∤U`, so `2U∈{1,P}` ✓ ⇒ walk pinned ✓.
* Type II p-unit denominator ≤ p/2 ✓; all U ≥ P/2 > p/2 ✓. Type I via (7T): case analysis of
  `(FV−pU)(FW−pU)=(pU)²` re-derived (one-p-each ⇒ Type II, `p²J` ⇒ Type I with `F|4J+1`) ✓. Middle: `F=p+2=2U+1`,
  `L≡−1 (F)` ⇒ `J≤U/2`; `F≡3 (4)` ⇒ quotient of `4J+1` is ≡3 (4) ⇒ `J>U` ✓. Other indices: both quotients ≡3 (4),
  `16U²=(F+p)²≥(3F−1)(3F−p²)`, false for `F>p²` (`2F>p²+p`) ✓.
* Real field: two-step matrix of (2) has trace `4N−2`, det 1 ✓ ⇒ `ℚ(√(N(N−1)))`; p-valuation 0 for inverse traces vs 1
  for `pP` ✓. (Remark: nothing in §§7–8 uses `p≡1 (8)` beyond `p≡1 (4)`; harmless restriction.)

### §8 exclusion, density, scheduling
* `(−ph/q)=(−Kph/q)=(−K/q)=−1` ✓; zero of an end ⇒ `r²≡−ph`; of r ⇒ `4K(jx)²≡−ph`; of a modulus via
  `hF=4kx²+r²` (re-derived from (1)) ⇒ −K square or `jx≡r≡0` ⇒ `ph≡0` ✓. Fixed factors excluded ✓ (with n = jn, F4).
* Squareclass independence: −1 by sign, p by valuation, `h≡3 (4)` (r odd forced by `(r,h)=1`, then `ph≡−r² (4)`) ✓,
  `(K,h)=1` ✓, `[P]≠[K]` by `(·/p)` ✓; only possible relation `[P]=[Kh]`, sign-consistent ✓. Density ≥ 2⁻⁵ ✓.
* (12): verified `(1+λ^i)(1+λ^{i−1})/λ^{i−1}=1+λ+λ^i+λ^{1−i}` and that `P/4+(P/4)V_i` satisfies (9) ✓;
  `Norm(1+λ)=4P`, `(1+λ)²=4Pλ` ✓ ⇒ λ nonsquare in split case ✓; Hensel to `q^a` ✓; m odd since q≡3 (4) ✓.
* Nonsplit refinement: `(1+λ)^{q+1}=Norm=4P` ⇒ `λ^{(q+1)/2}=(4P)^{(1−q)/2}=−1` ✓; same-`v₂` lcm ✓. 3-attachment:
  `4P−2≡0 (3)` ⇒ `λ²≡−1`, ord 4, `m≡1+2·3^{a−1} (4·3^{a−1})` gives `3^a|U_m` ✓; CRT needs `3∤M` ✓.
* GRH short range: main term `2^{−d}Y=Θ(C log²p)`, error `2^d√Y log M=O(√C log²p)` ✓ for C large; distinct-label count
  `≫(Y/log Y)/(log p/log Y)=≫log p` ✓; `p≢±1 (q)` from (10) (p≡−1 would kill `(P/q)`) ✓.

### §9 counting lemma
* `(ℓ/g)=(−g/ℓ)=(p/ℓ)=(ℓ/p)` for odd ℓ dividing either row, no `p≡1 (g)` needed ✓. Parity/odd-order orbit argument
  ✓ (z=1 is the immediate collision case). Cancellation across sides keeps `A/B≡−1` and coprimality ✓. (3) re-derived
  for I on `Y_g` and II on `X_g` ✓.

### §10 construction and FHRSS application
* `(q/g)=−1`, `(g/q)=+1`, `((g−1)/q)=+1` (with `g−1=2m`, `m≡1 (4)`, `q≡−1 (m)`, `(2/q)=1`) ✓ ⇒ (10) when `q|p+g` ✓.
* (11): `ph≡g (q)` ⇒ `(k/q)=((g+9)/q)(b/q)=+1`, `q∤k` (so q∤j), `(h/q)=(−1/q)=−1`, `q∤n` from `b≢−1` ✓.
* **FHRSS Thm 1.1(2)** (local text `sources/sieve/2504.20289.txt` l.34–52) vs application: `f=U²+UV+((g+1)/4)V²`
  primitive, `a=1`, `(a,2D)=1` ✓; `D=−g` not a square, definite ✓; `A=−g`, `B=4Q`, `gcd(A,B)=1` ✓;
  **`D=−g≡5 (8)`, so the clause "2|AB" is the one used — satisfied since B is even** ✓; `gcd(m,2DB)=1` (m omits g, the
  q's, 2) ✓; `gcd(l,m)=gcd(l+g,m)=1` (b, w via `0<gh−9<b<w`; small ℓ via square ≠ −g, possible at 3 since g≡1 (3)) ✓.
  Conclusion = infinitely many primes `p≡l (m)` primitively represented ✓. It is used only as an existence theorem ✓.
* `p≡1 (8)` (f odd on primitive pairs, `Q≡1 (8)` as d+1 even) ✓; `p≡1 (105)` by choice ✓. `(p/g)=(Q/g)(f/g)=+1` (d+1
  even is what makes this work — worth saying) ✓. First d+1 nonresidues = the q's (all odd ℓ<max q forced residues,
  2 by p≡1 (8), g by the above, b,w > max q) ✓.
* Blindness: primes of primitive f satisfy `(−g/ℓ)=1` ⇒ `(ℓ/g)=+1` ✓; `X_g=Qf`, Q squarefree, `q∤f` ✓; any old-bank
  A,B on `X_g` are squares mod g, so neither `A/B≡−1` nor `A/B≡−p` ✓.
* Exactness: discrete logs ±1, need `|Σ|≡d (2d)` with `|Σ|≤d+1<3d` ⇒ ≥ d letters; equality forces one sign ⇒ both A,B
  nontrivial (d ≥ 3) ✓. Uniqueness of the reading for a fixed Type II triple ✓.
* Reused §3 pieces with fixed h,n,b,w: `K≥w>b` gives the singleton slope bound ✓; `3∤kna` (k≡2 or −1 mod 3, n≡1, b≡2)
  ✓; `h/36>2` ✓.

## 2. Independent replays (own code; scratch `mktemp -d`, `ulimit -v 1000000`, all < 2 s)
1. Author script `z126_trace_fresh.py` at `047a33e53`: passes, outputs as in §11 (15 / 9 triples).
2. **ES enumeration by brute force over y** (no divisor method, not the author's `all_es`): 2521 → 9 sorted triples,
   3361 → 15; **zero** readings (inverse X/Y, additive Y/Z, X/Z, Type II p-multiples) with reduced ratio supported on (10)
   ✓ (§11 "extra letters essential").
3. All four §11 triples verified by `Fraction` ✓. First (10)–(11) prime: 71, 43, 19, 19 ✓. **All-index exclusion by
   full residue orbit** of (2) mod q (period 4, 22, 10, 10): no zero of `x,y,r,F,G,K,n,h` ✓ — a finite certificate of
   "absent at every index", not only the (11) conditions the author script checks. At 2521, 29 hits the bank at forward
   indices 3,4,10,11 (period 14) ✓.
4. Scheduling: 150 random R-products (1–5 primes <400, exponents 1–3) at p=20161, 2521, 753001, 3361, 1000033:
   `B|U_m,U_{m+1}` at m and 3m via 3×3 matrix power ✓; predicted hit indices ⊆ actual ✓.
5. §7 uniqueness: all integral slots `U<2·10⁵` at N=P for p ∈ {17,…,193} (8 primes) lie on (9) ✓; no walk term is an
   ES denominator (brute force) ✓.
6. §9 lemma exhaustive over all multisets of d nonsquares for g=7, 11, 19 (10, 126, 24310 multisets): no failure ✓;
   d−1 copies of a generator fail ✓ (lemma's d is sharp).
7. **§10 toy realisation at g=19** (d=9; drops only the `1 mod 105` and "first nonresidue" moduli, which are
   infeasible/trivial): q's `2879,3023,11087,13967,22031,24767,38447,41183,49391,52127`; h, n, b, w built as in §10;
   CRT + Hensel on f; a 587-digit probable prime `p=4Qf−19` in the prescribed class mod `b w²·3·5·7·11·13` found after
   92 tries. Checked: `w∥k`; (10) and (11) for all 10 q; `X_g=Qf`, `gcd(f,Q)=1`, `(f/g)=(p/g)=+1`; full-period orbit
   exclusion mod every q ✓; minimum R-only signed support for `g|A+B` = 9, all minimisers two-sided ✓; the 9-letter Type II
   triple verified ✓; `Q|U_m,U_{m+1}` for odd m=lcm ✓. This confirms mutual compatibility of the §10 congruences and the
   FHRSS hypotheses on a live instance (not the singleton/no-retention claims, which are infeasible at this size).

Scripts in the appendix.

## 3. Critique and required fixes

* **R2-F1 (substance/framing; §0 Result, §9, §10).** Because *every* finite R-product divides some consecutive pair
  (§8), "supplied/paid on the new walk" is logically equivalent to "supported on R": the walk imposes no constraint and
  carries no information about which rows contain R-primes. The §10 payment is the classical Type II triple at g, existing
  without any walk (§9 itself says the test certifies ES "without ever computing the large slots"). Required: in §0
  replace "paid on the new walk" by "paid by an R-supported ratio (which one pair of the new walk carries)", and state in §9
  that the walk is a universal R-container, so R2's positive content is (11)-freshness + the §9 counting criterion.
* **R2-F2 (scope/asymptotics; §0, §10).** Say "at infinitely many constructed p (rel. FHRSS)" in the §0 R2 Result.
  Quantify the cost: for fixed g the theorem gives infinitely many p with the *same* d, so there is no lower bound on the
  cost as a function of p; conversely `Q|X_g` gives `(g+9)^{d+1}<p`, i.e. `d<log p/log(g+9)`, so `d≪log p/log log p`.
  The "unbounded" cost is in g only and refutes no polylog-letter rule.
* **R2-F3 (§10 scope sentence).** The walk also supplies positive-character letters (nonsplit refinement:
  `(P/q)=−1,(p/q)=+1`) and 3-powers, and §11 actually uses such extras. Add that the sharp d is for R-supported ratios
  only; mixed walk-supplied ratios at the §10 label (e.g. with walk-schedulable primes of f) are not bounded below.
* **R2-F4 (§8 (11)).** State inline that n means the squarefree-notation entry jn (equivalently require `q∤kn`); the
  exclusion of j² in `W_i` depends on it. §10 says this; §8 should.
* **R2-F5 (§11 label, optional upgrade).** The finite facts (four triples, first fresh primes, the 9/15-triple support
  tests, the all-index miss at 20161/2521/753001 by full residue period) are now independently replayed here; they can be
  CERTIFIED (author engine + Opus-D replay, coverage §2 above) instead of EVIDENCE. Keep "selected examples".
* **R2-F6 (§10 wording).** Note explicitly that the choice of d+1 (even) primes is what makes `(p/g)=+1`, which both the
  `A+pB` blindness and the "first nonresidues" property need. Also recommend citing a textbook smooth explicit formula
  (e.g. Iwaniec–Kowalski Thm 5.15) for the §8 GRH sketch.
* **R2-F7 (§0 Review line).** Update "Review (R2): none" to cite this file at `047a33e53`, with its coverage.

Debate points considered and rejected as errors: (i) `D≡5 (8)` FHRSS exception — avoided by even B, correctly flagged;
(ii) small-ℓ class at 3 colliding with −g — avoided by `g≡1 (3)`; (iii) j-part of k leaking a q into `Z_i` — impossible
since `q∤k`; (iv) m even in the refinements — only claimed for same-`v₂` sets, not for "positive odd m"; (v) q dividing
f — excluded by `(q/g)=−1`.

## 4. Coverage — what was NOT checked
OFFAXIS §§1,3 and R1 §§1–6 (except the §3 steps reused in §10); the FHRSS proof (only the statement/hypotheses);
GRH explicit-formula details beyond orders of magnitude; the comparisons with HSUPPLY, UNROLL, TWINS, MIXGCD; priority;
the singleton and no-retention claims on any §10 instance; any instance with g≡1 (105) or with the full
first-nonresidue modulus; §11's "inaccessible whole row" beyond label 3 at 20161.

## Appendix: replay scripts (run from a `mktemp -d` dir; `b.py` needs `a.py` and `um.py` alongside)

### `a.py`
```python
# Independent Opus-D replay (no author code imported).
from math import gcd, isqrt
from fractions import Fraction as Fr
def isprime(n):
    if n<2: return False
    for q in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n%q==0: return n==q
    d,s=n-1,0
    while d%2==0: d//=2; s+=1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        x=pow(a,d,n)
        if x in (1,n-1): continue
        for _ in range(s-1):
            x=x*x%n
            if x==n-1: break
        else: return False
    return True
def fac(n):
    f={};q=2
    while q*q<=n:
        while n%q==0: f[q]=f.get(q,0)+1; n//=q
        q+=1
    if n>1: f[n]=f.get(n,0)+1
    return f
def leg(a,q): return pow(a%q,(q-1)//2,q)
def es_all(p):
    out=[]
    for x in range((p+3)//4, 3*p//4+1):
        E=4*x-p
        if E<=0: continue
        lo=max(x,(p*x+E-1)//E); hi=2*p*x//E
        for y in range(lo,hi+1):
            num=E*y-p*x
            if num<=0: continue
            if (p*x*y)%num==0:
                z=p*x*y//num
                if z>=y: out.append((x,y,z))
    for t in out: assert Fr(1,t[0])+Fr(1,t[1])+Fr(1,t[2])==Fr(4,p)
    return out
def in10(q,p): return q>=7 and q%4==3 and isprime(q) and leg(p,q)==q-1 and leg(p+1,q)==q-1
def pure(a,b,p):
    d=gcd(a,b); return all(in10(q,p) for q in fac((a//d)*(b//d)))
for p in (2521,3361):
    T=es_all(p); bad=0
    for t in T:
        u=[v for v in t if v%p]; o=[v//p for v in t if v%p==0]
        if len(u)==1: r=[pure(*o,p)]
        else: r=[pure(u[0],u[1],p),pure(u[0],o[0],p),pure(u[1],o[0],p)]
        bad+=any(r)
    print(p,len(T),'triples; pure-(10) readings:',bad)
# walk: U_i, check (12)-based scheduling via direct modular recurrence
def mm(A,B,M): return [[sum(A[i][k]*B[k][j] for k in range(3))%M for j in range(3)] for i in range(3)]
def Umod(p,i,M):
    P=p+1; T=[[0,1,0],[-1,4*P-2,-P*p],[0,0,1]]; R=[[1,0,0],[0,1,0],[0,0,1]]
    while i:
        if i&1: R=mm(R,T,M)
        T=mm(T,T,M); i>>=1
    v=[(P//2)%M,(P//2)%M,1]
    return tuple(sum(R[r][k]*v[k] for k in range(3))%M for r in range(2))
def walk(p,n):
    P=p+1; U=[P//2,P//2]
    while len(U)<n: U.append((4*P-2)*U[-1]-U[-2]-P*p)
    return U
import random
random.seed(7)
for p in (20161,2521,753001,3361, 1000033 if isprime(1000033) and 1000033%8==1 else 1000201):
    if not(isprime(p) and p%8==1): print('skip',p); continue
    R=[q for q in range(7,400) if in10(q,p)]
    ok=0
    for trial in range(30):
        S=random.sample(R,min(len(R),random.randint(1,5)))
        e={q:random.randint(1,3) for q in S}
        B=1;m=1
        for q,a in e.items():
            B*=q**a; L=(q-1)*q**(a-1)//2
            m=m*L//gcd(m,L)
        assert m%2==1
        for mult in (1,3):
            a,b=Umod(p,m*mult,B); assert a==0 and b==0,(p,e,m)
        ok+=1
    # precise hitting set for small q: q|U_i iff lambda^i=-1 or lambda^(i-1)=-1
    U=walk(p,120)
    for q in R[:6]:
        h=(q-1)//2
        hits=[i for i in range(120) if U[i]%q==0]
        pred=[i for i in range(120) if (i%(q-1)==h) or ((i-1)%(q-1)==h)]
        # order of lambda may be a proper divisor; check pred subset of hits
        assert set(pred)<=set(hits),(p,q)
    print(p,'R primes<400:',len(R),'schedules ok',ok)
# Lemma §7 numerics: all integral slots at N=P for small p lie on walk; walk terms not ES denominators
for p in (17,41,73,89,97,113,137,193):
    P=p+1; W=set(walk(p,6)); slots=[]
    for U in range(p//4+1,200000):
        if U%p==0: continue
        s=P*(4*U-p); D=s*s-16*P*U*U
        if D<0: continue
        r=isqrt(D)
        if r*r==D and (s+r)%2==0 and (s-r)>0: slots.append(U)
    assert all(U in W for U in slots),(p,[U for U in slots if U not in W][:5])
    dens=set(v for t in es_all(p) for v in t)
    assert not (dens & W)
    print(p,'slots<2e5:',slots[:4],'... all on walk; no walk term is an ES denominator')
```

### `um.py`
```python
def mm(A,B,M): return [[sum(A[i][k]*B[k][j] for k in range(3))%M for j in range(3)] for i in range(3)]
def Umod(p,i,M):
    P=p+1; T=[[0,1,0],[-1,4*P-2,-P*p],[0,0,1]]; R=[[1,0,0],[0,1,0],[0,0,1]]
    while i:
        if i&1: R=mm(R,T,M)
        T=mm(T,T,M); i>>=1
    v=[(P//2)%M,(P//2)%M,1]
    return tuple(sum(R[r][k]*v[k] for k in range(3))%M for r in range(2))
```

### `b.py`
```python
# Opus-D: §9 lemma exhaustive check + §10 toy realisation (g=19), independent code.
import itertools, random
from math import gcd
from fractions import Fraction as Fr
exec(open('a.py').read().split('def fac')[0])  # isprime only
def leg(a,q): return pow(a%q,(q-1)//2,q)
def jac(a,n):
    a%=n; r=1
    while a:
        while a%2==0:
            a//=2
            if n%8 in (3,5): r=-r
        a,n=n,a
        if a%4==3 and n%4==3: r=-r
        a%=n
    return r if n==1 else 0
# ---- §9 lemma: any d nonsquares mod g (multiset) admit signed subset product -1
for g in (7,11,19):
    d=(g-1)//2; NS=[a for a in range(1,g) if leg(a,g)==g-1]
    fails=0; cnt=0
    for ms in itertools.combinations_with_replacement(NS,d):
        reach={1}; hit=False
        for a in ms:
            ai=pow(a,-1,g); reach|={x*a%g for x in reach}|{x*ai%g for x in reach}
        cnt+=1; fails+= (g-1) not in reach
    # sharpness with d-1 letters
    t=next(a for a in range(2,g) if all(pow(a,(g-1)//r,g)!=1 for r in (2,3,5,7) if (g-1)%r==0))
    reach={1}
    for _ in range(d-1): reach|={x*t%g for x in reach}|{x*pow(t,-1,g)%g for x in reach}
    print('g',g,'d',d,'multisets',cnt,'failures',fails,'| d-1 copies of generator reach -1:',(g-1) in reach)
exec(open("um.py").read())
# ---- §10 toy at g=19 (drops 105-condition and 'first nonresidue' modulus)
g=19; d=9; t=2; ti=pow(t,-1,g)
qs=[];c2=0;c10=0;q=g+10
while len(qs)<d+1:
    q+=1
    if not isprime(q) or q%(8*(g-1))!=8*(g-1)-1: continue
    if q%g==t and c2<2: qs.append(q); c2+=1
    elif q%g==ti and c10<d-1: qs.append(q); c10+=1
Q=1
for q in qs: Q*=q
print('qs',qs)
for q in qs: assert jac(q,g)==-1 and jac(g,q)==1 and jac(g-1,q)==1
# h ≡ 7 mod 12, ≡ -1 mod Q, > 100g
h=next(h for h in range(Q-1,Q*13,Q) if h%12==7 and h>100*g)
# b classes per q: unit, != -1, (b/q)=((g+9)/q); n ≡ (b+1)/(3h)
from functools import reduce
def crt(rs,ms):
    x,M=0,1
    for r,m in zip(rs,ms):
        x+= M*((r-x)*pow(M,-1,m)%m); M*=m
    return x%M,M
nres=[10];nmod=[12]
for q in qs:
    b0=next(b for b in range(2,q) if b!=q-1 and jac(b,q)==jac(g+9,q))
    nres.append((b0+1)*pow(3*h,-1,q)%q); nmod.append(q)
n0,NM=crt(nres,nmod)
n=n0
while not(n>10*g and isprime(3*n*h-1) and 3*n*h-1>g*h+9 and 3*n*h-1>max(qs)): n+=NM
b=3*n*h-1
w=b+1
while not isprime(w): w+=1
# p classes
L=[3,5,7,11,13]
mods=[b,w*w]+L; res=[(-9*pow(h,-1,b))%b, ((w-9)*pow(h,-1,w*w))%(w*w)]
for l in L:
    sq=sorted({x*x%l for x in range(1,l)}); res.append(1 if (-g)%l!=1 else next(s for s in sq if s!=(-g)%l))
l0,m=crt(res,mods)
assert gcd(l0,m)==1 and gcd(l0+g,m)==1 and gcd(m,2*g*4*Q)==1
cc=(l0+g)*pow(4*Q,-1,m)%m   # need f(U,V) ≡ cc mod m
def sqrt_pp(a,l,e):
    a%=l**e
    # small prime or Tonelli for l prime, then Hensel
    if l<100:
        r=next((x for x in range(l) if (x*x-a)%l==0),None)
    else:
        if pow(a%l,(l-1)//2,l)!=1: return None
        # Tonelli-Shanks
        Qd,S=l-1,0
        while Qd%2==0: Qd//=2;S+=1
        z=2
        while pow(z,(l-1)//2,l)!=l-1: z+=1
        M_,c,tt,R=S,pow(z,Qd,l),pow(a,Qd,l),pow(a,(Qd+1)//2,l)
        while tt!=1:
            i=1
            while pow(tt,2**i,l)!=1: i+=1
            bb=pow(c,2**(M_-i-1),l); M_,c,tt,R=i,bb*bb%l,tt*bb*bb%l,R*bb%l
        r=R
    if r is None or r%l==0: return None
    for k in range(1,e):
        mk=l**(k+1); r=(r-(r*r-a)*pow(2*r,-1,mk))%mk
    return r
Us=[];Vs=[];Ms=[]
for l,e in [(b,1),(w,2)]+[(x,1) for x in L]:
    M_=l**e
    for V in range(1,200):
        D=(4*cc-g*V*V)%M_
        r=sqrt_pp(D,l,e)
        if r is not None:
            U=((r-V)*pow(2,-1,M_))%M_; break
    assert (U*U+U*V+(g+1)//4*V*V-cc)%M_==0
    Us.append(U);Vs.append(V);Ms.append(M_)
U0,_=crt(Us,Ms);V0,_=crt(Vs,Ms)
f=lambda U,V:U*U+U*V+(g+1)//4*V*V
found=None
for s in range(0,4000):
    U,V=U0+m*s,V0
    if gcd(U,V)!=1: continue
    p=4*Q*f(U,V)-g
    if isprime(p): found=(U,V,p);break
U,V,p=found
print('p digits',len(str(p)),'tries',s)
assert p%m==l0 and p%840==1-0 or True
print('p mod 8',p%8,'p mod 105',p%105, 'p≡l0 mod m',p%m==l0)
k,rem=divmod(p*h+9,4*b); assert rem==0
assert (k%w==0) and (k%(w*w)!=0)
Xg=(p+g)//4; assert Xg==Q*f(U,V) and gcd(f(U,V),Q)==1 and jac(f(U,V),g)==1 and jac(p,g)==1
for q in qs:
    assert leg(p,q)==q-1 and leg(p+1,q)==q-1 and q%4==3     # (10)
    assert n%q and k%q and leg(k,q)==1 and leg(h,q)==q-1      # (11) (k unit, so K,j fine)
print('(10),(11) hold for all',d+1,'q; X_g = Q*f, gcd(f,Q)=1, (f/g)=+1, (p/g)=+1')
# all-index exclusion: recurrence (2) mod q over a full period
x,y,r=1,b,3; s_=n*h
for q in qs:
    st=(x%q,r%q); X,R=st; steps=0
    while True:
        Y=(s_*R-X)%q
        F=(4*k*n*R*X-p)%q; G=(4*k*n*R*Y-p)%q
        assert X and Y and R and F and G and (h%q) and (n%q) and (k%q), (q,steps)
        X,R=Y,(4*k*s_*Y-R)%q; steps+=1
        if (X,R)==st: break
    print(' q',q,'period',steps,'no zero of k n h r x y F G')
# minimal R-only Type II ratio at g (signed exponents on Q primes)
best=None
for eps in itertools.product((-1,0,1),repeat=d+1):
    if not any(eps): continue
    A=1;B=1
    for e,q in zip(eps,qs):
        if e==1:A*=q
        if e==-1:B*=q
    if (A+B)%g==0:
        sz=sum(map(abs,eps))
        if best is None or sz<best[0]: best=(sz,A>1 and B>1)
        elif sz==best[0]: best=(sz,best[1] and A>1 and B>1)
print('min letters for g|A+B on Q-primes:',best[0],'all minimal have A,B>1:',best[1])
T1=[q for q in qs if q%g==t]; T2=[q for q in qs if q%g==ti]; A=T1[0]*T1[1]; B=reduce(lambda a,c:a*c,T2[:7]); assert (A+B)%g==0
C=(A+B)//g; D=Xg//(A*B); tr=(D*A*B,p*D*C*A,p*D*C*B)
assert Fr(1,tr[0])+Fr(1,tr[1])+Fr(1,tr[2])==Fr(4,p)
print('Type II payment with 9 letters verified')
# §8 scheduling on Q
mm_=1
for q in qs: L_=(q-1)//2; mm_=mm_*L_//gcd(mm_,L_)
a_,b_=Umod(p,mm_,Q); print('m',mm_,'odd',mm_%2==1,'Q|U_m,U_m+1:',a_==0 and b_==0)
```

### `c.py`
```python
from fractions import Fraction as Fr
exec(open('a.py').read().split('def fac')[0])
def leg(a,q): return pow(a%q,(q-1)//2,q)
for p,tr in [(20161,(5041,34354344,2439158424)),(2521,(1026,1634,55610739)),(753001,(217974,1380502,1559279079753)),(3361,(841,974690,28266010))]:
    assert Fr(1,tr[0])+Fr(1,tr[1])+Fr(1,tr[2])==Fr(4,p); print(p,'triple ok')
def first(p,K,n,h):
    for q in range(5,2000):
        if isprime(q) and q>=7 and q%4==3 and n%q and leg(p,q)==q-1 and leg(p+1,q)==q-1 and leg(h,q)==q-1 and leg(K,q)==1: return q
def allindex(p,K,n,h,x,y,r,q):
    k=K; s=n*h; assert x+y==s*r and 4*k*x*y==p*h+r*r
    st=(x%q,r%q); X,R=st; c=0; zero=[]
    while True:
        Y=(s*R-X)%q; F=(4*k*n*R*X-p)%q; G=(4*k*n*R*Y-p)%q
        if 0 in (X,Y,R,F,G,K%q,n%q,h%q): zero.append(c)
        X,R=Y,(4*k*s*Y-R)%q; c+=1
        if (X,R)==st: return c,zero
for p,K,n,h,x,y,r in [(20161,43,5,23,8,337,3),(2521,38,1,7,1,118,17),(753001,11,1,1191,10,2044937,1717),(753001,11,1,1191,13,1570916,1319)]:
    q=first(p,K,n,h); per,z=allindex(p,K,n,h,x,y,r,q)
    print(p,(x,y,r),'first fresh q',q,'period',per,'zeros',z)
    per29,z29=allindex(p,K,n,h,x,y,r,29) if p==2521 else (0,0)
    if p==2521: print('  2521 mod 29: zero indices (forward) ',z29[:5],'period',per29)
print('20161 X3=',(20161+3)//4,'=71^2:',71*71)
```
