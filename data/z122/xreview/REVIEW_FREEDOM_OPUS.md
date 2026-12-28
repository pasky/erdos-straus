# Cross-lab hostile review: z122 FREEDOM (`notes/z122/FREEDOM.md` at `f658207fc`)

Reviewer: Opus (Claude), independent of the Astra author. Base: `git show f658207fc:notes/z122/FREEDOM.md`. The diff
`b417d43b5..f658207fc` touches only the note (192 lines): there are no lane scripts or data to audit. I used
REM (`notes/z121/REM.md`) §§1–7.1 as the reference for notation, (1), (3), (12) and (15).

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in the deductions I checked. The arithmetic example replays
exactly. The required fixes concern labels, the internal consistency of §0, and above all the *meaning* of the results:
the note undersells §2 and oversells §3. No CLAIMED proof or disproof of ES, and no major flaw.

## 1. What was checked, and how

| item | how | result |
|---|---|---|
| §1 site identity `r=4vw−q=qQ−4cp`; dividend congruences (2) | by hand | ✓ (second congruence by multiplying by z*, no cancellation) |
| §1 identities `Δ(m+1)=(i−r)(cR−J)`, `Δ(m+R)=(Ri−r)(c−J)` and their equivalence to `cr(m+1)(m+R)=(r+im)(cR+Jm)` | sympy (`b.py`) | ✓ |
| §1 row dictionary: `J=0`→row 3, `Δ=0`→`i=r` (row 1) or `J=cR, Ri=r` (row 2); opposite signs of i,J exclude all three | by hand (case split incl. `c=J⇒R=1⇒i=r`) | ✓ |
| §1 sign at R=1 (`(ℓ/m)=+1` for `ℓ|U`, incl. ℓ=2, so `χ(m)=−1`) | by hand | ✓ |
| §1 short packet: `0<R<4W`, `R≡1 (4)`, at the REM (3) floor (`J₀=W`) | by hand | ✓ |
| §2 bridge theorem: both l, `D∈((4m−1)q,12mq)`, `i>0>J` at step 1, `J>0` at step 2, row 1 impossible, row 2 for at most one D, `l≥2m ⇒ i<0<J` when `q≥m`, both activation bounds from (3) | by hand, plus a randomized test (`c.py`) | ✓ |
| §2 hub: `χ(3)=+1` on the Mordell classes, choice ℓ or 3ℓ, four-step communication, Burgess places the hub in range | by hand | ✓ |
| §2 REM §7/§7.1 plants: `p≡−1 (L)` gives the short packet `W=1, B=(L+1)/4, R=1`; (3) holds (q polylog, L≪log log); start `r=5<4q` signed | by hand against REM §§7–7.1 | ✓ |
| §2 small check at `p=10002045481` | exact replay (`a.py`) | ✓ every number (details in §1.1 below) |
| §3 factorization (4), step formula (6), `tv` increasing, `(q',q)|j`, `q'∤qQ`, row tests | by hand; (6) by sympy; numerical replay (`d.py`) | ✓ |
| §3 exits: `m|M|Q`, `z*≤UV≪M²`, `i>0>J`, `R<r` | by hand; all 76 sites × 2 signed `m|15` at p≈10²⁰ | ✓ |
| §3 supply: reduction to `{F(t)}∈(1/(24M),1/(12M))`, `|F''|≍1/(M√p)`, vdC second-derivative bound, Taylor error, Burgess shift with quadratic phase, `ΣV²≪AN log p`, `Σ L^{2d}` via Weil, Hölder, the exponent `3/d−3η/2`, and the final saving `≈p^{−9η²/128}≫p^{−2δ}` | at the level of exponents only | ✓ (constants and the implied Erdős–Turán bookkeeping not rechecked) |
| §4 same-line limit: `(Y−kw)²=h²−k(p+3)≪p^{1/2+2η}` ⇒ `O(X^{3/4+η})` primes; the concave-quadratic spacing | by hand | ✓ |
| §4 simultaneous choices: `M=3ℓD≤p^δ`, `2^{ω(D)}` distinct signed 3 mod 4 exits; the unpaid variant via REM §3 (no Type II at any diagonal ≤H) | by hand | ✓, with label caveat F1 |
| §5 (7): range `m≤P√X`; (8); (9) and `dm=j(H−1)²+d(H−2)`, `d|(Y−j)²`; the case `j=0` or `H=1` via `Y=ab²`, `ab|m+1` | by hand; (9) and the dm identity by sympy | ✓ |
| §5 (10), q-part: `Dm=ti+wj−2tw`, `D≥0` (AM–GM), the D=0 case `m+1=4twF`, `n≡1 (t)`; (12) divisibilities; (13) in both regimes (square roots mod e, `l^⌈a/3⌉` classes, `Σ1/C(D)≪log³`) | by hand; identities by sympy | ✓ |
| §5 mixed range (11): pair counts, the `O(√X)` p-interval when both t,Y are fixed, the three subcases giving `XP/L+P√X+√(XZ)` | by hand | ✓ (note that the `Σ_m 1=Z` term is absorbed by `√(XZ)` only because `Z≤X`, which the theorem assumes) |
| §0 density statement (thresholds `p^{1/4+η+ε}` and `p^{1−ε}`) from (7) and (10) | by hand | ✓ |

**Not checked:** the activation theorem itself (REM §4 and UNWIND §9, taken as cited); REM §§3, 7 and 7.1 as theorems
(taken as cited, with their prior Opus reviews); the constants in §3's analytic supply; any numerical instance of §3's
asymptotic per-line count (impossible at testable sizes, see F4); §5 "Bridge for a different attack" (Assessment).

### 1.1 Replay of the §2 small check (`a.py`, sympy 1.14, < 1 min, < 2 GB)

* `p=10002045481` is prime, `p≡1 (840)`; Q=1791411131 is prime (both also by plain trial division up to the integer square root). `q=67, w=6, r=5`, and `r=qQ−4cp`. Both χ(q) and χ(Q) are −1.
* The divisors `1,q,Q,qQ` are `1,19,11,17 mod 48`, so REM (15) excludes every row path from `5/12`.
* Stall: the only diagonals 3 mod 4 dividing qQ are q and Q (qQ≡1 mod 4). I enumerated *all* divisors z of UV with
  `m|4z+p` for `R∈{1,5}`. At R=1 there are none at either diagonal. At R=5 there is exactly one at each (q: z=102; Q: one
  z), and both reproduce `b'=12` and the same product qQ, so they are stationary. ✓
* Bridge: `I₀=149284261, W₀=6`; l∈{20,31}. At l=31, `I=149284292, H=2083, D=8265`, and
  `4I−1=11·54285197`. The second factor is `53·1024249`, so it is composite; the note does not claim otherwise. The
  pairs (i,J) are `(25369,−370)` and `(−747,2254)`, as stated. The other choice l=20 also works: `D=5317`, pairs
  `(16393,−238)` and `(−479,1450)`. In both cases `p>16D²` and `p>16H²`, and `48·67·11≤√p`.
* Payment: `p≡−1 (11)`. The identity `4/p=1/(3n)+1/(3p)+1/(3np)` with `n=909276862` holds exactly, and χ(11)=−1.
* Note: this p is a toy, not a REM §7 trap prime. Because `11|p+1` it is trivially ★-soluble. The note does not claim
  otherwise; it shows only that the local stall is escaped.

### 1.2 Randomized bridge test (`c.py`, seed 7)

The test drew 400 random primes `p≡1 (4)` in `[10¹³,10¹⁷]`. For each it took a random signed source q<2000 at its short
packet and a random signed m with `48qm≤√p`. It then ran through every packet at m with `R<min(4m,41)`, over both l. It
recorded zero failures of: `i>0>J` at step 1; `i<0<J` at step 2 when `q≥m, l≥2m`; and all four activation inequalities.
No row-2 coincidence occurred, so the "at most one D" branch is verified by hand only.

### 1.3 §3 at p≈10²⁰ (`d.py`)

I took `p=100000000000000012349`, `M=15` and `P=⌊p^{0.26}⌋` (so η=0.01). This gives 52 830 values of t and **76** sites
satisfying (5) with χ(w)=−1. All of them pass (4), `w/6<r<w/3`, `p>16max(r,w)²`, `(w,t)=1` and `15|Q`, and both signed
exits `m∈{3,15}` give `i>0>J` with `R<r`. The 76 sites lie on **76 distinct lines** h, at most one per line. The h-range
`2ka+[329,1280]` matches `k(w−a)²/w∈(16P²/w,64P²/w)`.

## 2. Substantive critique

### 2.1 §2 is the real result, and it is stronger than the note says (needs a stated corollary)

The bridge theorem is correct. Its consequence is structural: **reachability is never the obstruction for small
diagonals under product-divisor resets.** From any signed site with `r<4q` there is a two-step product-divisor path (one
step up, one down, both outside REM (12), activation kept) to *any* packet at any signed `m≤√p/(48q)`. At hard p, via the
hub, this extends to any `q,m≤√p/(144ℓ)`. Hence:

> *Defect descent to 1 by product-divisor resets from a small signed start succeeds if (and, trivially, only if some
> Type II packet exists, so) there is a Type II packet (R=1) at some signed m in the reachable range.*

So the z120–z122 "descent at fixed p" programme, restricted to small diagonals, is **equivalent to existence of a Type II
solution with a small signed diagonal**. Paths, traps, monotonicity and budgets drop out. This is the classical core
problem with nothing gained. The note's "This is connectivity, not a way to make the hub pay" is accurate but buried. It
should be stated as a corollary in §2 and in §0.

It also defuses the REM §7/§7.1 traps *as obstructions*. They were correctly scoped (nonincreasing paths, budget
H∼log log p), so this is not an erratum. But FRONTIER §6 (the z121 "Defect resets" line) and the FRONTIER §7 open
problem "Finish a defect descent at fixed p" both present them as live structure, and both should be updated at export.

### 2.2 §3's "strict drops" carry no reachability content (form and scope)

Tangent steps are, by the note's own scope, fresh diagonals not dividing the preceding product. In the REM framework,
fresh resets are unconstrained ("fresh sites at p, not continuations of a word"). Under that move class *any* site can
be followed by *any* site with smaller r. The "≫p^{1/4−η}/M strict drops on one line" is therefore a statement about how
the site set (4)–(5) is arranged along the lines `Y+kw=h`. It says nothing about legality or accessibility. Once fresh
resets are allowed, the "direct non-row exits" add nothing either: one could reset straight to any packet anywhere. The
mathematical content of §3 is the **supply** of `≫P/M` signed sites with `M|Q` in a short window at fixed p. That is a
correct and mildly useful equidistribution statement (Burgess with quadratic phase), but it is not a descent.

The "tangent" framing, the title and the §0 Result's emphasis on drop counts suggest otherwise. §4's same-line limit is
a correct barrier for a move class that nobody imposes. Its own sentence, "not a restriction on other moves", concedes
this.

### 2.3 §5 is a clean scoped barrier

The counts are correct as far as I checked them, including the delicate `m>P√X` regimes. The conclusion: off a set of
primes of density zero, a direct Type II payment at a divisor of qQ from a tangent site with `m>p^{1/4+η+ε}` must split
across q and Q and satisfy `m>p^{1−ε}`. This is a genuine BARRIER-SCOPED statement about this site family. It is not
about Type II existence in general. The note scopes it correctly ("This concerns a single diagonal factor Q" for (7),
then extends).

### 2.4 Analytic input and prior art

§3 re-derives a Burgess bound for `Σχ(3t−1)e(αt+βt²)` at length `p^{1/4+η}`. The mechanism is standard and the exponents
check out. Mixed Burgess sums with polynomial phase are in the literature: Heath-Brown and Pierce, "Burgess bounds for
short mixed character sums", J. London Math. Soc. (2) 91 (2015). The note should cite them, or UNWIND §12.2 as the
campaign's reviewed instance, and present its sketch as a verification rather than as new. The GRH least-nonresidue
input in §4 is classical (Ankeny 1952; Bach 1990, `ℓ<2log²p`); the note says "classical", which is fine.

## 3. Required fixes (by location)

* **F1 (§0 Label).** "§4 as specified there" is not a label. Write it out: §4's simultaneous-choices claim is PROVED rel.
  Dirichlet GRH (Lean-checked, unrefereed per z84 `LIT_SCOUT` §2) and PNT, i.e. CONDITIONAL in the ordinary sense. The
  unpaid variant is PROVED rel. REM §3's inputs. The same-line limit is elementary. §5's last paragraph is Assessment.
* **F2 (§0 Result and Scope; §2 after the hub paragraph).** Add the corollary of §2.1 explicitly: under product-divisor
  resets, descent from a small signed start is equivalent to the existence of a Type II packet at a signed
  `m≤√p/(48q)` (or `≤√p/(144ℓ)` via the hub at hard p). The REM §7/§7.1 traps are escaped by a single uphill rebound and
  are therefore not obstructions to ES-type payment. Add one sentence: "No reachability obstruction for small diagonals
  survives; any obstruction must be to Type II existence itself."
* **F3 (§0 Scope, §3 opening).** State the move semantics. Tangent steps are fresh resets, which are unconstrained, so the
  drop counts and the same-line limit concern the arrangement of the site set, not accessibility. The content of §3 is
  the fixed-p supply of signed sites with `M|Q` in (5).
* **F4 (§3, after the theorem).** Add the size caveat. The per-line count is numerically vacuous at testable sizes, as
  REM §2 says for its own supply. The implied lower constant is about `p^{1/4−η}/(55 000·M)`: `P/(144M)` sites shared over
  about `384p^{2η}` lines. At p≈10²⁰, `M=15`, η=0.01 (this review's replay), 76 sites lie on 76 distinct lines.
* **F5 (§0 Result).** Make it match the theorems. §3 holds at every large `p≡1 (4)`, not just hard p. The "any two
  sufficiently small diagonals" claim of §2 needs "signed short packets" and its size condition (3), or, for the hub
  version, hard p and `q,m≤√p/(144ℓ)`.

## 4. Recommended (not blocking)

* **R1 (notation).** These letters collide with REM, often within a few lines: H (budget, W-value in §2, integer in §5),
  D (defect in §2, product of primes in §4, determinant in §5), L (auxiliary prime, size threshold), B (run exponent,
  Burgess block), A (Burgess range, split factor), P (tape, window), M (REM `4^J`, here an odd modulus). Rename locally
  or add a notation line per section, as REM §7 does.
* **R2 (§3).** Cite Heath-Brown–Pierce 2015 (or UNWIND §12.2) for the mixed Burgess bound (§2.4).
* **R3 (§2 small check).** Mention that l=20 also works, and that `54285197=53·1024249`. Say that this p is a toy with
  `11|p+1`, not a REM §7 trap prime.

## 5. Triage and STATUS

* STATUS delta **none**: agreed. No item would mislead a reader of STATUS alone.
* §§3–5: **BARRIER-SCOPED** as proposed. Merge into the z121 "Defect resets" line of FRONTIER §6.
* §2: I recommend upgrading the triage at export. Edit the FRONTIER §6 z121 "Defect resets" line (REM §7 traps "escaped
  by one uphill product-divisor rebound, FREEDOM §2"). Rewrite the FRONTIER §7 open problem "Finish a defect descent at
  fixed p" so that its small-diagonal part is the existence of a Type II packet at a small signed diagonal. Optionally add
  a FRONTIER §4 checklist line: "reset-path obstructions at small diagonals are void (FREEDOM §2); test the idea against
  direct small-diagonal Type II existence." The orchestrator decides whether this counts as BARRIER-BROAD. In my view it
  is a broad *methodological* collapse of the reset-descent frame, though not a new barrier to ES.
* No erratum to REM is needed: its §7 scope already excludes uphill rebounds beyond H.

## Appendix: replay scripts (run from `/tmp`, `ulimit -v 2000000`, `uv run --offline --no-project --with sympy`)

Outputs are summarized in §§1.1–1.3; `b.py` prints True on all eight identity checks.

### A. `a.py` (§2 small check)
```python
from sympy import isprime, factorint, divisors, jacobi_symbol as js
from math import isqrt, gcd
p=10002045481
print("p prime",isprime(p),"p%840",p%840, "p%8",p%8)
def trial(n):
    for d in range(2,isqrt(n)+1):
        if n%d==0: return False
    return True
s,t,u,v=17,1,149284261,3
q=4*s*t-1;Q=4*u*v-1;w=q*u-p*t;c=v*t;r=4*v*w-q
print("q,Q,w,r",q,Q,w,r, "r==qQ-4cp",r==q*Q-4*c*p,"trial p,Q",trial(p),trial(Q))
print("divisors qQ mod48",[d%48 for d in [1,q,Q,q*Q]])
print("chi(q),chi(Q)",js(q,p),js(Q,p))
# stall: all packets at m in {q,Q} (3 mod 4 divisors of qQ), R in {1,5}
def packets(m,R):
    U=(m+1)//4;V=(m+R)//4
    fU=factorint(U);fV=factorint(V)
    f=dict(fU)
    for k,e in fV.items(): f[k]=f.get(k,0)+e
    # enumerate divisors of UV with 4z = -p mod m
    ds=[1]
    for pr,e in f.items():
        ds=[d*pr**i for d in ds for i in range(e+1)]
    out=[]
    for z in ds:
        if (4*z+p)%m==0: out.append(z)
    return U,V,out
for m in [q,Q]:
    for R in [1,5]:
        U,V,zs=packets(m,R)
        res=[]
        for z in zs:
            zs_=U*V//z
            res.append((z,zs_,"b'=",4*zs_, "newprod==qQ?", (4*zs_*p+R)==q*Q))
        print("m",m,"R",R,"#z",len(zs),res[:6])
# bridge
I0=-(-p//q);W0=q*I0-p;print("I0,W0",I0,W0)
m=11
ls=[l for l in range(m,3*m) if (4*(I0+l))%m==1]
print("l choices",ls)
for l in ls:
    I=I0+l;H=W0+l*q;D=4*H-q;S=(q+1)//4
    z=S*H;zs=1
    i1=(16*c*z-r);J1=(r*zs-c*D)
    assert i1%q==0 and J1%q==0
    print(" l",l,"I,H,D",I,H,D,"4I-1 fac",factorint(4*I-1),"i,J",i1//q,J1//q,"p>16D^2",p>16*D*D,"p>16H^2",p>16*H*H)
    # second step to short packet at 11
    W=(-p)%m;B=-(-m//(4*W));R=4*B*W-m;U=(m+1)//4;Sm=U;T=1
    z2=Sm*W;zs2=T*B;cc=1
    i2=16*cc*z2-D;J2=D*zs2-cc*R
    print("   W,B,R",W,B,R,"i2,J2",i2/m,J2/m, "(4z+p)%m",(4*z2+p)%m)
n=(p+1)//11;cst=3
from fractions import Fraction as F
print("star", n, F(4,p)==F(1,cst*n)+F(1,cst*p)+F(1,cst*n*p), "chi(11)",js(11,p))
print("48qm<=sqrt p",48*q*11<=isqrt(p))
```
### B. `b.py` (symbolic identities)
```python
import random
from sympy import isprime, jacobi_symbol as js, divisors, symbols, expand, simplify
from math import isqrt, gcd
random.seed(122)
# symbolic identities
c,r,i,J,m,R,t,w,j,H,Y,e,Dd=symbols('c r i J m R t w j H Y e D')
Delta=c*r-i*J
# from 16cz=r+im, rz*=cR+Jm, zz*=(m+1)(m+R)/16 => cr(m+1)(m+R)=(r+im)(cR+Jm)
prod=expand(c*r*(m+1)*(m+R)-(r+i*m)*(c*R+J*m))
# Delta*m = rJ+icR-crR-cr  <=> prod==0 ; check identities given that
Dm=r*J+i*c*R-c*r*R-c*r
print("prod == m*(Delta*m - Dm)?", expand(prod - m*(Delta*m-Dm))==0)
print("id1",expand(Dm+Delta-(i-r)*(c*R-J))==0,"id2",expand(Dm+R*Delta-(R*i-r)*(c-J))==0)
# §3 (6)
k=symbols('k');p=symbols('p')
r_=lambda w,Y:(4*w*Y-p)/3
print("(6)",simplify(r_(w,Y)-r_(w+3*j,Y-3*k*j)-4*j*(k*w-Y+3*k*j))==0)
# §5 (9)
mm,z,zs=symbols('mm z zs')
# z=Y+j m, 16 Y zs = 1+H m ; 16 z zs=(m+1)^2  => (Y-jH)m = j+Y(H-2)
lhs=expand((Y+j*m)*(1+H*m)-Y*(m+1)**2)
print("(9)",expand(lhs - m*((j*H-Y)*m + j + Y*(H-2)))==0)
dd=Y-j*H
print("dm id",expand((j+Y*(H-2)) - (j*(H-1)**2+dd*(H-2)))==0)
# §5 q-part: 4tz=w+im, 4w zs=t+jm, 16 t w z zs = tw(m+1)^2
lhs=expand((w+i*m)*(t+j*m)-t*w*(m+1)**2)
print("Dm q",expand(lhs - m*(-(t*w-i*j)*m + t*i+w*j-2*t*w))==0)
D=t*w-i*j
print("D|t(i-w)^2:", expand(t*(i-w)**2 - (D*( (t*i+w*j-2*t*w)/D )*i + w*D)).equals(0) if False else expand(i*(t*i+w*j-2*t*w)-(t*(i-w)**2 - w*D))==0)
print("D|w(j-t)^2:", expand(j*(t*i+w*j-2*t*w)-(w*(j-t)**2 - t*D))==0)
```
### C. `c.py` (random bridge test)
```python
import random
from sympy import isprime, jacobi_symbol as js, divisors, nextprime
from math import isqrt, gcd
random.seed(7)
def packets_at(m,p,Rmax):
    out=[]
    U=(m+1)//4
    for R in range(1,Rmax,4):
        V=(m+R)//4
        for S in divisors(U):
            T=U//S
            for W in divisors(V):
                z=S*W
                if (4*z+p)%m==0:
                    B=V//W; out.append((S,T,W,B,R))
    return out
def rows(cc,rr,m,z,zs,R):
    i=(16*cc*z-rr);J=(rr*zs-cc*R)
    assert i%m==0 and J%m==0,(i,J,m)
    i//=m;J//=m
    Delta=cc*rr-i*J
    return i,J,(Delta==0 or J==0)
stats=dict(trials=0,fail=0,rowhits=0,bothrow=0,step1bad=0,act=0)
for trial in range(400):
    p=nextprime(random.randrange(10**13,10**17))
    while p%4!=1: p=nextprime(p)
    sp=isqrt(p)
    # signed source q, short packet there as start site
    while True:
        q=random.randrange(3,2000)|3
        if q%4==3 and gcd(q,p)==1 and js(q,p)==-1: break
    W0s=(-p)%q;Bs=-(-q//(4*W0s));rs=4*Bs*W0s-q;Us=(q+1)//4
    c0=1*Bs; r0=rs   # site (s,t,u,v)=(Us,1,I,Bs), c=vt=Bs
    assert 0<r0<4*q
    while True:
        m=random.randrange(3,max(4,sp//(48*q)))
        m|=3
        if m%4==3 and gcd(m,p)==1 and js(m,p)==-1 and 48*q*m<=sp: break
    stats['trials']+=1
    I0=-(-p//q);W0=q*I0-p
    ls=[l for l in range(m,3*m) if (4*(I0+l))%m==1]
    assert len(ls)==2
    pk=packets_at(m,p,min(4*m,41))
    for (S,T,W,B,R) in pk:
        hits=0
        for l in ls:
            I=I0+l;Hh=W0+l*q;D=4*Hh-q;S1=(q+1)//4
            i1,J1,row1=rows(c0,r0,q,S1*Hh,1,D)
            if not(i1>0>J1) or row1: stats['step1bad']+=1
            if not (p>16*D*D and p>16*Hh*Hh): stats['act']+=1
            assert (4*I-1)%m==0
            i2,J2,row2=rows(1,D,m,S*W,T*B,R)
            if row2: hits+=1
            if q>=m and l>=2*m and not(i2<0<J2): stats['fail']+=1
            if not(p>16*R*R and p>16*W*W): stats['act']+=1
        stats['rowhits']+=hits
        if hits==2: stats['bothrow']+=1
print(stats)
```
### D. `d.py` (§3 sites at p≈10²⁰)
```python
from sympy import nextprime, jacobi_symbol as js, divisors
from math import isqrt, gcd
from collections import defaultdict
import random
random.seed(3)
p=nextprime(10**20+12345)
while p%4!=1: p=nextprime(p)
M=15; k=16
a=isqrt(p)/8; P=int(p**0.26)
s=(p+3)//4
v0=next(x for x in range(M) if (4*x-1)%M==0)
sites=[]
tlo=int((a+P+1)//3)+1; thi=int((a+2*P+1)//3)+1
for t in range(tlo,thi):
    w=3*t-1
    if not(a+P<w<a+2*P): continue
    # need w/2 < 4wY-p < w, Y=3v-s, v = v0 mod M
    # Y in ((p+w/2)/(4w),(p+w)/(4w))
    Ylo=(2*p+w)//(8*w); 
    for Y in range(Ylo-2,Ylo+3):
        x=4*w*Y-p
        if 2*x>w and x<w and (Y+s)%3==0:
            v=(Y+s)//3
            if (4*v-1)%M==0 and js(w,p)==-1:
                sites.append((t,v,w,Y))
print("p",p,"P",P,"#t",thi-tlo,"#sites",len(sites))
bad=0
lines=defaultdict(list)
for (t,v,w,Y) in sites:
    q=4*s*t-1;Q=4*v-1;r=4*v*w-q;c=v*t
    assert q==p*t+w and 3*Q==p+4*Y and 3*r==4*w*Y-p and js(q,p)==js(w,p)==-1
    assert w/6<r<w/3 and p>16*max(r,w)**2 and gcd(w,t)==1 and Q%M==0
    for mm in [d for d in divisors(M) if d%4==3 and js(mm,p)==-1 if True] if False else [d for d in divisors(M) if d%4==3 and js(d,p)==-1]:
        U=(mm+1)//4
        W=(-p)%mm;B=-(-mm//(4*W));R=4*B*W-mm;z=U*W;zs=B
        i=16*c*z-r;J=r*zs-c*R
        assert i%mm==0 and J%mm==0
        if not(i>0>J and R<r): bad+=1
    lines[Y+k*w].append((t,v,w,Y,r,q,Q))
print("exit bad",bad,"signed m|M:",[d for d in divisors(M) if d%4==3 and js(d,p)==-1])
multi=[L for L in lines.values() if len(L)>1]
print("#lines",len(lines),"#lines with >=2",len(multi), "max per line",max(len(L) for L in lines.values()))
for L in multi:
    L.sort()
    for (A,Bq) in zip(L,L[1:]):
        t,v,w,Y,r,q,Q=A; t2,v2,w2,Y2,r2,q2,Q2=Bq; j=t2-t
        assert v2==v-k*j and w2==w+3*j and Y2==Y-3*k*j
        assert r-r2==4*j*(k*w-Y+3*k*j)>0 and t2*v2>t*v and (q*Q)%q2!=0
print("h range", min(lines), max(lines), "2ka",2*k*a)
```
