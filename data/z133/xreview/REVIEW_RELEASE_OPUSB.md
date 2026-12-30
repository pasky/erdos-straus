# Independent hostile review — z133 RELEASE (`notes/z133/RELEASE.md` at `109214b5c`)

Reviewer: Claude Opus (cross-lab, reviewing Astra work), session z133-rreleaseb. Base for cited notes: `64dabdfcc`
(EIGHTH §5, HINGE §§1–2, §6, HUB §§1,5, TAIL §§1–2, ISLAND (1), FRONTIER §2.1).

**Verdict: ACCEPT-WITH-FIXES.** No CLAIMED proof; no major flaw. All main deductions in §§1–4 check line by line;
one small missing step in the §3 lock (fix 1), and one scope gap that matters for how §4 is read against HUB
(swapped orientation, fix 2). Triage BARRIER-SCOPED (merge with HINGE/EIGHTH) and STATUS delta none: **agreed**.

## 1. What was checked by hand (line by line)

**§1 orientation algebra.** Two-unit split of `n/(pC)`: `(n,pC)=1` (as `p∤n`, `(4C−1,C)=1`), so Rav's divisor
criterion may be taken with coprime factors; both factors dividing C is impossible since `C+1<n`. Verified
`nk′=p+4R′` from `nb=pt+a`; `t|a+b` from `(t,n)=1`; `x′=Ck′−R′=Fab`; third denominator `pCx′/R′=pFbt`;
`R′|C², n|p+4R′ ⇒ at|C, n|pt+a` (reduce `R′/C=a/t`; `a|Ct ⇒ a|C`, `t|C`). `(a,b)=1` as stated. Original orientation is
the Type II lift `G=F,d=a,v=b,h=t`; swapped is `G=F,d=b,v=a,h=t` with `pC` moving to the third slot. Loss
`(C/h)/gcd(C/h,C/t)=lcm(h,t)/h=t/(h,t)` ✓ (3).

**§2 theorem (pointwise, `20Z¹¹<p`).** `p∤Cn` ✓. `R′=R ⇒ Y|h²G ⇒ Y|G` (paid) ✓. `R′>R`: `ha−dYt=in` with `i>0`
(from `h(pt+a)≡ha−dYt`), `(h−4if)C=f(dYt−i)`, `if<h`, `d|if`, non-vanishing coefficient ✓; then
`C≤fdYt≤h³Y` (positive coefficient) or `C<h²` (negative), so `p<nv/h<4vC/h≤8Z⁴` — the note's `8Z⁵` is a valid
(looser) bound. `R′<R, M>0`: from EIGHTH's `L>0` and `J(hGL−YB)=(2MB)²`: `M,B<hY/4`, `J, hGL−YB≤h²Y²/4`,
`d=(J+hM)/L≤h²Y²/2`, `G≤hY²/2`, `p<4Gdv≤h³Y⁴v≤Z¹¹` ✓ (`h³v≤Z³`, `Y⁴≤Z⁸`). `N≥0`: identity
`4hR′=d(Y−4hGN)+N` re-derived from `hk′=v−N`, `nv=hp+dY` ✓; `R′>0 ⇒ G≤(Y+N)/(4hN)≤Z²` ✓;
`R′|h²G²N²` by multiplying `R′|C²` by `(Y−4hGN)²` ✓; both signs of `Y−4hGN` give `d≤4h³G²N²+N` ✓;
`p<20Z⁹` ✓; `Y=4hGN ⇒ h=1` ✓. `k′<p` in both rows ✓.
Strict-row remarks: `m=t=C/(C,R′)>(p/4v)/(v/4)=p/v²≥p/Z²` ✓; `R′=Y/(16G)`, so coverage ⟺ `y|C ∧ 16G|y` ✓; converse
(`Y=4GN, N<v, y|C, 16G|y, h=1`) ✓ (`R′=y·(y/16G)|C²`, `nk′=p+4R′` from the identity, `k′≡3 mod 4` automatic).
Extra check (not in the note, supports §0's "loses almost the entire old credit"): in the strict row the **swapped**
loss is `C/gcd(C,Fb)=at` since `(t,b)=(t,a)=1`; so the loss `>p/Z²` holds in **both** orientations.

**§3 (4)–(5).** Normalisation `w=v/h, E=h²G, D=d/h` preserves `x,k`, debt and triple ✓ (`h|d` from `kh=v+dY`,
`(h,y)=1`). `a/t=Y/(4E)` ✓. Valuation argument for `2αr/δ|y` checked at 2 in all three cases (a even; a odd with
`4|t`; a odd with `4∤t`) ✓. Reduction `(y,E,D)→(y/λ,E/λ²,Dλ²)` keeps `x,k` and gives a valid lift of smaller debt
(integrality of `E/λ²=αt/δ²` uses `δ=2⇒4|t`) ✓. `h²|t` incl. at 2 (if `2|h` then y odd forces `δ=2`, and
`v₂(t)≥2v₂(h)+2`) ✓; `m=t/h`, `h|m`; `m=1⇒t=1`; `m=2⇒t=2,h=1` ✓.
Criterion (6): necessity (strict row excluded since its loss `>p^.88>p^.02`; `a<b` from `k<p`) ✓. Coverage
`y|Fa ⟺ 2|δFr` ✓. `m=1` matches HINGE (15) with `(A,B,t,g,b)=(a,b,F,α,r)` ✓; `m=2` reading ✓.
Sufficiency: `D=Fr²δ²`, `kh=v+dY`, `x=Cw`, `(y,v)=1`, directness (`Fa>p/(4tw)≥p^.92/4>w/2`), unpaid (`Y|E ⇒ 4a|t`)
✓; payment (2) with `nb=pt+a` ✓. Lock: `k>pY/(4Ew)`, `x/k<Ew/Y`, `pY≡−4Ew²`, `xY≡−Ew² (mod k)`; tests I/II match
ISLAND (1) multiplied by the unit Y (`(k,y)=(w,y)=1`) ✓; case bounds `Jl≤2Ew`, `JV≤8E²w³` ✓; dividend ratios
`O(E⁵w⁷Y/p)` and `Ew≤p^.14` ✓; final `Y|Ez² ⇒ y|z` using `v_ℓ(E)≤1` for `ℓ|y` — verified by cases (odd ℓ: `ℓ|a`,
`(a,t)=1`; ℓ=2: forces `δ=1` and `v₂(t)≤1` or `t` odd) ✓. **Gap (fix 1):** "vanishing in I forces `w²|V`, and so
`w|D`" needs `(w,E)=1`; it holds (a prime dividing E and w divides `p=(4Ew−Y)D−w`) but is not stated.
Separation (B fixed): all congruences, the unit class for b, `(8Mab,w)=1`, `u` avoiding ≤2 classes at primes
`11≤ℓ≤w`, `ij|2Ma` (b prime `>w`; u free of primes ≤w), `ij≥w−1>2Ma`, and `4ij∤1+i+j` ✓.

**§4.** `n|Y+4pe` ✓; `t|u` ✓; `n|tY−4ea ⟺ n|t−64eau²` (unit `16u²`) ✓; `l≤16eu²` from `n>16eu³` ✓;
`tl=16eu²`, `a=y/(16es)` with `u=ts` ⇒ `16e|y` ✓; converse with `t=u, a=y/(16e)`: `t−64eau²=−un` ✓; `k′<p` ✓.
Under `n>16eu³` only the strict-type payment `R′=y²/(16e)` covers y (equal-row coverage would need `y≤4eu`) —
consistent with §2. HUB application: `u=bs/c≤2L^{σ+θ}=O(L^.37)` in both HUB §5 rows ✓; e has ≤100w prime factors
in `[L²⁰,exp(L^τ)]` (HUB's `z≤100` deletion), so `e≤exp(100L^τ log L)=p^{o(1)}` and the number of possible e is
`p^{o(1)}` ✓ (note: this genuinely needs the HUB profile bound — `e|b<2X` alone would cost `p^.05`); `(e,u)=1`
so `c|bs ⇒ e|c` and (7) reduces as stated ✓; (8) by multiplying by `16u²` ✓; divisor bound and `s≤L^σ` give
`p^{o(1)}` candidate b ✓. TAIL: `M_g` omits divisors of `1+64pgj²`, `j≤L`, and profiled `n₀` must have a prime in
`M_g`, so (8) is forbidden when `e=g, u≤L` ✓; in TAIL (1) `u=bs/c<8L`, so the `u≤L` caveat is real ✓.

## 2. Independent replays (uv/sympy, `ulimit -v 2000000`, one process, each <30 s except the separation run)

Scratch `mktemp -d` → `/tmp/relB.Kukw`; scripts in the appendix.
* **S1 (§§1–2):** starts generated from `(h,v,G,d,y)` via `p=(nv−dY)/h` prime `≡1 (4)`, `0<k<p`, unpaid. All payments
  retaining pC by enumerating `R′|C²`, `n|p+4R′`. Run A `h≤4,hv≤24,G≤12,2≤y≤8,d≤400`: 42,164 starts, 16,026 payments
  (14,655 equal, 1,138 strict, 233 other). Run B `h≤6,hv≤40,G≤30,y≤14,d≤1500`: 1,021,716 starts, 247,314 payments
  (234,918 equal, 10,626 strict, 1,770 other: 587 with `M>0`, 1,183 with `N>0` non-strict; **zero** with `R′≥R`).
  Every "other" payment satisfies the proof's case bounds and violates `20Z¹¹<p`; split identities, `m=t/(h,t)`,
  strict-row coverage ⟺ `y|C ∧ 16G|y`, and `t>p/v²` asserted at every payment. 0 failures. The `R′>R` branch was
  never exercised (hand-checked only).
* **S2 (§3 necessity):** equal-row payments at starts (`h≤4,hv≤30,G≤20,y≤12,d≤600`); minimality by brute force over
  both types, all `G|x`, `d|x/G`, debts `z<y`. 45,933 equal-row payments, 26,451 at minimal starts: (5), `h²|t`,
  `m=t/h` hold at all 26,451.
* **S3 (§3 sufficiency):** (6)-type data without size limits, `m∈{1,2,3,4,6}`, all `h|m`, `a<60`, `F<25`: 11,143 starts
  built; (1), unpaid, `(v,y)=1`, directness, payment, loss m and coverage asserted at all. Brute-force minimality
  held at 7,644; the 3,499 non-minimal ones all have `E⁵w⁷Y/p≥143` (the lock needs `256E⁵w⁷Y/p<1`), i.e. outside the
  proved regime — no counterexample inside it. No `m=2,h=2` instance arises, as claimed.
* **S4/S5 (§4):** h=1 starts, all retaining payments. S4 (`v<60,y<40,G<12,d<1200`): 502,147 starts, 73,100
  original-orientation coverings, `y|C` at all, `n|Y+4pe` at all (no `n>16eu³` cases there). S5 targeted `y|C`
  (`G≤8,y<500,u≤7,v<400`): 18,976 starts; (7) ⟹ coverage at all 180; at all 1,357 starts with `n>16eu³`, coverage ⟺ (7)
  exactly (31 yes, 1,326 no). 0 failures.
* **S6 (separation):** B=3, M=840, a=3359, b=11,304,719, w=5,654,039; two primes p≈1.44·10²¹ (u=5,654,179 and
  5,654,219). No ★ with sum w (exhaustive over i), none with sum ≤3. **But** ★ hits at sums 47, 55, 95, … and 111, 335, …
  — consistent with the note's own caveat; the separation is only from the same sum.
* **S9 (orientation, not in the note):** in S4's family (`d<500`) **8,171 payments cover y in the swapped orientation
  but not the original one**, including cases with `y>C` (e.g. p=229, v=50, G=2, d=1, y=11). In the `y|C` family of
  S5 swapped coverage never occurred without original coverage (1,319 swapped coverings).

## 3. Challenges and required fixes (by location)

1. **§3 lock, "Vanishing in I forces `w²|V` … and so `w|D`"** — insert "`(w,E)=1` (a common prime would divide
   `p=(4Ew−Y)D−w`)". Proof gap, trivially closable.
2. **§0 third sentence and §4 last paragraph — orientation scope.** The `p^{o(1)}` bound and the TAIL remark concern
   only **original-orientation** coverage (`y|C`). Swapped coverage (`y|Fb`) retains pC too and is not bounded;
   toy data show it occurs where original coverage cannot (even `y>C`). State explicitly: "swapped orientation not
   treated; it does not require `y|C`." Without this a reader of §0 ("the small-credit geometry of HUB instead has the
   explicit test") may take §4 as closing HUB pC-retention altogether.
3. **§0 Result** — state the pointwise threshold (`hv,y≤Z`, `20Z¹¹<p`, i.e. `Z<p^{1/11}`, vs. HINGE §1's
   almost-all at `Z≤P^.06` with y unbounded).
4. **§2, "The point of the two heights is that neither row suffices …"** — unclear; rewrite e.g. "Bounding y as well as
   hv is what removes EIGHTH's exceptional set; with hv alone no pointwise classification is claimed."
5. **Notation (§§3–4):** u is the root (§1), `C/y` (§4) and the Dirichlet variable (§3 separation); a,b are split
   parameters and also the separation primes/HUB's b; B is EIGHTH's quantity and the separation bound; t is the
   split denominator and TAIL's prime. Rename at least HUB's `b,s` in §4 (e.g. `β,σ`) and the separation bound.
6. **§3 "valuation at most one by (5)"** — add the one-line case check (odd ℓ: `ℓ|a`, `(a,t)=1`; ℓ=2: `δ=1`).
7. **Review line** — update after fixes.

Recommended (not required): (a) note that (6) is the ★-shaped identity `tp=4ab·(tF)−a−b` (multiply
`p=4Fab−w` by t), i.e. the quotient-t line of the Type II family whose t=1 line is ★ (FRONTIER §2.1); the "different short
test" at m=2 is `2p=4ab·2F−a−b` with F even, a,b odd. This makes the separation's content transparent (c=2 vs c=1
lines at one sum). (b) §2 `8Z⁵` can be `8Z⁴` (harmless).

## 4. Labels, scope, falsifiers

PROVED (elementary rel. EIGHTH §5 algebra, HINGE §2/ISLAND (1) lock form; Dirichlet/CRT for separation; divisor bound
and HUB's profile deletions for §4): appropriate. §4's p^{o(1)} count additionally uses HUB §5's surviving-population
properties (`ω_{M′}(b)≤100w`, `b<2X`, `s≤L^σ`, `c>XL^{−θ}`) — name them in the Label (HUB's GRH-conditional supply is
not used for the upper bound, only its definitions). Scope sentences are accurate; the separation caveat is honest and
confirmed numerically. F1–F4 screens: fine (no claims at 4545, 409, 2521, 3361, 131, 241; squares via T1). Nothing here
implies ES for any new family or a lower bound; no CLAIMED status warranted.

## 5. Coverage pinned / not checked

Checked: every displayed deduction of §§1–4 by hand (EIGHTH §5 identities used as reviewed, re-derived only
`4hR′=d(Y−4hGN)+N`, the B-integrality and the bounds from `J(hGL−YB)=(2MB)²`); numerics as in §2 above (small
sizes; the asymptotic hypotheses `20Z¹¹<p`, `p^.06` cannot be met with y>1 at feasible p except trivially, so numerics
test the case bounds and exact algebra, not the asymptotic thresholds). Not checked: EIGHTH §5's `L,J>0` derivation
beyond its prior audits; ISLAND (1) test form (taken from HINGE §2's reviewed use); the `R′>R` branch numerically;
HUB §5 / TAIL §2 analytic inputs; swapped-orientation analogues of §§3–4; priority/literature beyond the ★/Type II
remark.

## Appendix: replay scripts (run with `uv run --offline --no-project --with sympy python …`)

### s1.py
```python
# Replay RELEASE §1-2: classify every payment retaining pC at generated unpaid Type II starts,
# and test the proof's per-case bounds for every non-row payment.
from sympy import isprime, factorint
from math import gcd
import itertools, sys
def divisors_sq(C):
    f=factorint(C); ds=[1]
    for q,e in f.items():
        ds=[x*q**i for x in ds for i in range(2*e+1)]
    return ds
stats=dict(starts=0,pay=0,equal=0,strict=0,other=0,bad=0)
other_cases={'R>R':0,'M>0':0,'N>0':0,'R=R':0}
Hmax,Vmax,Gmax,Ymax,Dmax=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5])
for h in range(1,Hmax+1):
 for v in range(1,Vmax//h+1):
  for y in range(2,Ymax+1):
   if gcd(v,y)!=1: continue
   Y=y*y
   for G in range(1,Gmax+1):
    for d in range(1,Dmax+1):
     n=4*h*G*d-1; num=n*v-d*Y
     if num<=0 or num%h: continue
     p=num//h
     if p%4!=1 or not isprime(p): continue
     x=G*d*v; k=4*x-p
     if not (0<k<p): continue
     if (p*G*v*h)%Y==0: continue
     C=h*G*d; R=G*d*d*Y
     assert n*k==p+4*R and k*h==v+d*Y
     stats['starts']+=1
     for Rp in divisors_sq(C):
      if (p+4*Rp)%n: continue
      kp=(p+4*Rp)//n
      stats['pay']+=1
      # split data
      g=gcd(Rp,C); a=Rp//g; t=C//g; F=C//(a*t)
      assert C%(a*t)==0 and (n*((a+kp*t-a)//1))>0
      b=kp*t-a; assert n*b==p*t+a and F*a*b*4-kp==p
      m=t//gcd(h,t); assert (G*d)//gcd(G*d,F*a)==m
      N=v-h*kp
      if N==0 and 4*h*Rp==d*Y: stats['equal']+=1; continue
      if h==1 and N>0 and Y==4*G*N and 4*Rp==N:
        stats['strict']+=1
        cov=(F*a)%y==0
        assert cov==((C%y==0) and (y%(16*G)==0)), (p,h,v,G,d,y)
        assert t> p/(v*v)
        continue
      stats['other']+=1
      Z=max(h*v,y)
      ok=True
      if Rp==R: other_cases['R=R']+=1; ok=False
      elif Rp>R:
        other_cases['R>R']+=1; ok = C<=h**3*Y+h and p<4*v*C/h
      elif -N>0:
        other_cases['M>0']+=1; ok = d<=h*h*Y*Y/2 and G<=h*Y*Y/2 and p<=v*h**3*Y**4
      else:
        assert N>0
        other_cases['N>0']+=1; ok = 4*h*G*N<Y+N/d and (h*h*G*G*N*N)%Rp==0 and (Y==4*h*G*N or d<=4*h**3*G*G*N*N+N)
      ok = ok and not (20*Z**11<p)
      if not ok: stats['bad']+=1; print('BAD',p,h,v,G,d,y,Rp,kp)
print(stats,other_cases)
```

### s2.py
```python
# Replay RELEASE §3: (a) necessity structure (5) at brute-force-minimal starts with equal-row payments;
# (b) sufficiency: build starts from (6)-type data, check (1), unpaid, payment, loss, coverage, minimality.
from sympy import isprime, factorint, divisors
from math import gcd, isqrt
import sys
def sqfree_part(a):
    f=factorint(a); al=1; r=1
    for q,e in f.items():
        if e%2: al*=q
        r*=q**(e//2)
    return al,r
def min_debt_below(p,k,y):
    x=(p+k)//4
    for G in divisors(x):
        for d in divisors(x//G):
            rest=x//(G*d)
            for z in range(1,y):
                if gcd(z,rest)!=1: continue
                q=4*G*d*d*z*z
                if (1+q)%k==0 or (p+q)%k==0: return z
    return None
# (a)
from collections import Counter
cnt=Counter()
Hmax,Vmax,Gmax,Ymax,Dmax=map(int,sys.argv[1:6])
for h in range(1,Hmax+1):
 for v in range(1,Vmax//h+1):
  for y in range(2,Ymax+1):
   if gcd(v,y)!=1: continue
   Y=y*y
   for G in range(1,Gmax+1):
    for d in range(1,Dmax+1):
     n=4*h*G*d-1; num=n*v-d*Y
     if num<=0 or num%h: continue
     p=num//h
     if p%4!=1 or not isprime(p): continue
     x=G*d*v; k=4*x-p
     if not (0<k<p) or (p*G*v*h)%Y==0: continue
     if v%h or (d*Y)%(4*h): continue
     kp=v//h; Rp=d*Y//(4*h); C=h*G*d
     if (C*C)%Rp or n*kp!=p+4*Rp: continue
     cnt['equal_pay']+=1
     if min_debt_below(p,k,y) is not None: cnt['nonmin']+=1; continue
     cnt['minimal']+=1
     E=h*h*G; g=gcd(Y,4*E); a=Y//g; t=4*E//g
     al,r=sqfree_part(a); delta=2 if t%4==0 else 1
     ok = y==2*al*r//delta and E*delta*delta==al*t and t%(h*h)==0 and (t//gcd(h,t))==t//h
     cnt['5ok' if ok else '5FAIL']+=1
     if not ok: print('FAIL5',p,h,v,G,d,y)
print(dict(cnt))
```

### s3.py
```python
# Replay RELEASE §3 sufficiency (6) -> start, payment, loss m, coverage; brute-force minimality.
from sympy import isprime, factorint, divisors
from math import gcd
import sys
exec(open('s2.py').read().split('# (a)')[0].split('import sys')[1])
from collections import Counter
cnt=Counter(); fails=[]
for m in (1,2,3,4,6):
 for h in [hh for hh in range(1,m+1) if m%hh==0]:
  t=h*m
  for a in range(1,60):
   if gcd(a,t)!=1: continue
   al,r=sqfree_part(a); delta=2 if t%4==0 else 1
   if (2*al*r)%delta: continue
   y=2*al*r//delta
   if (al*t)%(delta*delta): continue
   E=al*t//(delta*delta)
   if y<=1 or E%(h*h) or gcd(y,h)!=1: continue
   for F in range(1,25):
    if (F*a)%y: continue
    for b in range(a+1,a+60*t):
     if (a+b)%t: continue
     w=(a+b)//t; p=4*F*a*b-w
     if p%4!=1 or not isprime(p): continue
     C=F*a*t; D=C//E; assert C%E==0 and D==F*r*r*delta*delta
     G=E//(h*h); d=h*D; v=h*w; Y=y*y
     x=G*d*v; k=4*x-p; n=4*C-1
     assert C==h*G*d and k*h==v+d*Y and n*v==h*p+d*Y and k==w+4*F*a*a
     if not (0<k<p): cnt['notdirect']+=1; continue
     assert gcd(v,y)==1 and (p*G*v*h)%Y!=0
     # payment
     assert n*b==p*t+a and 4*F*a*b-w==p
     Rp=C*a//t; assert (C*C)%Rp==0 and n*w==p+4*Rp
     assert (G*d)//gcd(G*d,F*a)==m and (F*a)%y==0
     cnt[('built',m)]+=1
     z=min_debt_below(p,k,y)
     if z is None: cnt[('minimal',m)]+=1
     else:
       cnt[('nonmin',m)]+=1; fails.append((E**5*w**7*Y/p,p,m,h,a,b,F,z,y))
print(dict(cnt))
fails.sort(); print('smallest size-ratio among non-minimal:',fails[:3])
```

### s4.py
```python
# Replay RELEASE §4: h=1 starts, exact acceptance test (7), sufficiency without size, n|y^2+4pe.
from sympy import isprime, factorint
from math import gcd
from collections import Counter
def divisors_sq(C):
    f=factorint(C); ds=[1]
    for q,e in f.items(): ds=[x*q**i for x in ds for i in range(2*e+1)]
    return ds
cnt=Counter()
for v in range(1,60):
 for y in range(2,40):
  if gcd(v,y)!=1: continue
  Y=y*y
  for G in range(1,12):
   for d in range(1,1200):
    C=G*d; n=4*C-1; p=n*v-d*Y
    if p<=0 or p%4!=1 or not isprime(p): continue
    k=4*G*d*v-p
    if not (0<k<p) or (p*G*v)%Y==0 or not (1<C<p/4): continue
    assert (Y+4*p*G)%n==0
    cnt['starts']+=1
    cov=False
    for Rp in divisors_sq(C):
      if (p+4*Rp)%n: continue
      g=gcd(Rp,C); a=Rp//g; t=C//g; F=C//(a*t)
      if (F*a)%y==0: cov=True
    test7 = C%y==0 and y%(16*G)==0
    if test7: cnt['test7']+=1; assert cov, ('suff',p,v,G,d,y)
    if cov:
      cnt['cov']+=1; assert C%y==0
      u=C//y
      if n>16*G*u**3:
        cnt['cov_big_n']+=1; assert test7, ('nec',p,v,G,d,y)
      elif not test7: cnt['cov_without7_small_n']+=1
print(dict(cnt))
```

### s5.py
```python
from sympy import isprime, factorint
from math import gcd
from collections import Counter
exec(open('s4.py').read().split('cnt=Counter()')[0].split('from collections import Counter')[1])
cnt=Counter()
for G in range(1,9):
 for y in range(2,500):
  Y=y*y
  for u in range(1,8):
   C=y*u
   if C%G: continue
   d=C//G; n=4*C-1
   for v in range(1,400):
    if gcd(v,y)!=1: continue
    p=n*v-d*Y
    if p<=0 or p%4!=1 or not isprime(p): continue
    k=4*G*d*v-p
    if not (0<k<p) or (p*G*v)%Y==0 or not (1<C<p/4): continue
    cnt['starts']+=1
    cov=False
    for Rp in divisors_sq(C):
      if (p+4*Rp)%n: continue
      g=gcd(Rp,C); a=Rp//g; t=C//g; F=C//(a*t)
      if (F*a)%y==0: cov=True
    test7 = y%(16*G)==0
    big = n>16*G*u**3
    cnt[(('big' if big else 'small'),'cov' if cov else 'nocov','t7' if test7 else 'not7')]+=1
    if test7: assert cov
    if big: assert cov==test7, (p,G,y,u,v)
print(dict(cnt))
```

S1 args: `4 24 12 8 400` and `6 40 30 14 1500`; S2 args: `4 30 20 12 600`. S3 execs S2's helpers; S5 execs S4's. S9 = S4 with `d<500` and, per payment, `b=(pt+a)/n`, recording `y|Fb ∧ y∤Fa`. S6 (separation, ~4.5 min) constructs M,a,b,w as in §3 with B=3 and tests `(p+s) mod 4i(s−i)`.
