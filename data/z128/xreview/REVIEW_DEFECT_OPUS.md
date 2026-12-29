# Hostile cross-lab review: z128 DEFECT (`0d875105d:notes/z128/DEFECT.md`)

Reviewer: Claude Opus (side agent z128-rdefect), reviewing Astra-authored work. Scope of review: the whole note (§0, §§1–3, Limit),
read line by line; diff `752b47eba..0d875105d` touches only `notes/z128/DEFECT.md` (95 lines added; no scripts, no data).

**Verdict: ACCEPT-WITH-FIXES.** No mathematical error found in §§1–3. Every exact identity was checked by hand and replayed on
150 toy instances; the analytic §3 checks out at the level of the exponent bookkeeping. The fixes concern scope and wording:
both advertised "decreases" (cost h→b and REM defect r→r′) are measured against lifts chosen by design, and one cited
dependency, RETUNE, is missing from the tree at this commit. **Triage: NULL** (agree). STATUS delta: none (agree). This is not
a CLAIMED proof of anything about ES. There is no flaw that needs an alert.

## 1. What the note actually proves (restated)

Data (1): `p≡1 (8)` prime, `k≡3 (4)`, `k≤p^.01`, `χ(k)=−1`, `X=(p+k)/4`, G odd squarefree with `χ(G)=1`, `Gd|X`,
`Gd≤e^{.0001J}`, `4Gd²h₀²≡−p (k)`, `(4Gdh₀−1,k)=1`. Output: `m=4Gdh−1` is a product of J primes of size `L^20`, each split for
`−Gp`, and `m≡4Gdh₀−1 mod 4Gdk`. Then `h=(m+1)/(4Gd)` satisfies `h≡h₀ (k)` and `(h,X)=1`, and the root `b≡1 (Gd)` of
`b²≡−4Gp (m)` lies in the short window `(m e^{−.001J}, 2m e^{−.001J})`. The new row (4) has credit `Gdh` and cost b.

**Why h is "completely paid", and why that is definitional.** `C′=(m+1)/4=Gdh` and `X′=GdhI′` hold for *any*
`m≡−1 (mod 4Gdh)` dividing `p+4G(dh·w)²` (that is RETUNE §4's test with `w=b`). Full payment of h is therefore built into
the choice `m:=4Gdh−1`. All the content is in (a) making the class of m mod k and `(h,X)=1` compatible, and (b) the short root
b. Part (b) is the JOINT §18 short-root machinery carried over almost verbatim: J draws at `L^20`, GRH means `O(L^−9)`, random
root signs, |cos| products, Markov, and Erdős–Turán. Answer to the question asked: **yes**, the old unpaid part h is paid in
full in the exact RETUNE sense. `gcd(u′,X′/G)=dh·gcd(b,I′)=dh`, with `(b,I′)=1` because `b<p`. The old credit Gd is kept too.
This is a consequence of the construction, not something gained by descent.

## 2. Line-by-line arithmetic (§§1–2): all verified by hand

* `q=(p+4Gd²h²)/k` is integral (root congruence). `q≡3 (4)` because `kq≡p≡1 (4)` and `k≡3`. `kC=X+Gd²h²`.
  `(k,Gd)=1`, since a common prime would divide `p+k` and k, hence p. So `Gd|C`, `t∈ℤ` and `kt=I+dh²`.
* (3): `4/p−1/X=k/(pX)`, `−1/(pC)` gives `Gd²h²/(pXC)=h²/(pGIt)`. ✓. Reducedness: `(h,GI)=1` from `(h,X)=1`; a common prime
  of h and t would divide I. ✓. Old credit: `gcd(dh,dI)=d`. ✓.
* `I′=(p+dhb²)/m` is integral: `dh(4Gp+b²)≡p+dhb² (m)` since `4Gdh≡1`. ✓. `k′=4GdhI′−p=(p+4G(dhb)²)/m`, expanded. ✓.
  `X′=(p+k′)/4=GdhI′`, `k′≡3 (4)`. ✓. `k′C′=X′+Gu′²`, and (4) follows by the same telescoping. ✓. The reduced numerator is b²,
  using `(b,G)=1` from `b≡1 (N)` and `(b,I′)=1`. ✓.
* `k′=p^{.9+o(1)}`: `p/m≈p^.9` dominates `4Gu′²/m≈p^{.3}`. ✓. `b/h<8Gd e^{−.001J}≤e^{−.0008J}` for `J≥2.1·10⁴`. ✓.
* REM link, site 1 (`s=Gd`): `4st−1=4C−1=q`. ✓. `w=qI−pt`: multiplying by k gives `dh²(4GdI−p)=dh²k`, so `w=dh²`. ✓.
  `4Iv≡1 (m)` is solvable since `(I,m)=1`. A window of length m contains the class. `r∈(4mw,8mw]`. ✓. `Q≡0 (m)`. ✓.
* Site 2 (`q′=m=4s′t′−1`, `s′=Gdh`, `t′=v′=1`): `w′=mI′−p=dhb²`, `r′=4dhb²−m>0` (`b²≫G`), `r′≡1 (4)`. ✓. As a REM
  §1/§5 reset: `U=Gdh=S`, `T=1`, `V=W=dhb²`, `B=1`, `z=UV`, `4z≡−p (m)`, `I=(p+W)/m=I′`, `R=r′`, `m|Q`. ✓, so it is a
  legal product-divisor reset. REM (3) floor: `J₀=w′`, `r′<4w′`. ✓.
* Signs: `χ(q)χ(k)=χ(G)` gives `χ(q)=−1`. ✓. For `χ(m)`: no prime of m divides b. Jacobi `(−Gp/m)=1`, `(−1/m)=−1`.
  `(G/m)=(−1/G)(m/G)=(−1/G)²=1` since `m≡−1 (4G)` and `(m−1)/2` is odd. So `(p/m)=−1=χ(m)`. ✓.
* Sizes: site 1 has `w≤p^{.2}`, `r≤p^{.3+o(1)}`; site 2 has `w′=p^{.3+o(1)}`. So `p>16max(w,r)²` at both. REM §4 (11)
  holds (no sign hypothesis needed), and so does compulsion `p>16w²`. ✓. `r′/r<b²/(mh)<16Gd e^{−.002J}`. ✓.
* §1 supplies: `(−p/k)=−χ(k)=1`. For `k≡−p (4Gd)`: `(G/k)=(−1/G)(k/G)=(p/G)=χ(G)`. ✓. Orientation: `±h₀` cannot both
  give `4Gd(±h₀)≡1` mod an odd prime power. ✓. `F≤e^{(1+o(1)).00001J}`. ✓. "At least half the divisors" holds even if every
  small prime is a residue. ✓.
* "With d=1 this is RETUNE §4's test at Q″=m": `p+4Gh²b²≡p+hb²≡h(4Gp+b²) (m)`. ✓.

**Replay (EVIDENCE, toy sizes only).** Script in the appendix, run in `mktemp -d` scratch with `ulimit -v 2000000`, under 2 s.
It used 150 random instances with `p∈[10⁶,10⁸]`, `p≡1 (8)` prime, prime `k<120`, random G and d, and lifts h with squarefree
smooth m. **All** exact assertions above hold with `Fraction` arithmetic: (3), (4), both reducedness claims, both credits
exact, `w=dh²`, the v window, `m|Q`, `r=qQ−4vtp`, `w′=dhb²`, `r′=m(4I′−1)−4p`, and both signs. It does *not* use short b, so
`r′<r` held only in 103/150 cases. That is expected, since the asymptotic needs `b²/(mh)=o(1)`. A separate check confirmed the
§3 Fourier product formula `|E_signs e(jθ)|=∏|cos(2πj z_r (Nm/r)^{−1}/r)|` for `b=1+N[(z−1)/N]_m` exactly (116/116 cases,
4-prime m, `j<30`), including `b²≡−4Gp (m)` and `b≡1 (N)`. `max E_{x≠0}cos²(2πx/r)<1/2` was also confirmed.

## 3. §3 analytics: checked at exponent level, not as a fully written proof

* Single draw: mass `O(log L/Y)`. A nonprincipal ψ mod `A≤p²` with `p∤A`: ψ and `ψ·(−Gp/·)` are both nonprincipal (the
  second is ramified at p), so each sum is `O(√Y L)` and the relative error is `L^{−9}`. ✓.
* Digit uniformity: `φ(A)(CL^{−9})^J≤p^{.021−.045+o(1)}`, consistent with the stated `1+O(p^{−.02})`. ✓. `M=4Gdk` is a unit
  class because of the orientation hypothesis. ✓. Repeats: `O(J² log L/Y)`. ✓.
* `(h,X)=1`: the `δ_l` values are right (l versus l−1 lifts over the class mod 4Gdk; the case `2|X` iff `k≡7 (8)` has δ=1/2).
  The Bonferroni moduli are `exp(O(log²L))`, so `Ma≤p^{.021}`. The tail is `(e·O(log log L)/100 log L)^{100 log L}`. The
  medium range gives `O(L^{−4})`. For the large range, per-m mass is `J!(O(log L)/Y)^J=p^{−.095+o(1)}`, conditional mass is
  `≤k p^{−.095+o(1)}`, at most `O(100)` primes `l>p^{.01}` divide X, and the total is `O(p^{−.004})`. ✓.
* Short root: `a=⌊J/8⌋`, `P≤p^{.0125+o(1)}`, `PM≤p^{.0225}`, `(L^{−9})^{7J/8}=p^{−.039375}`. Uniformity is relative. Given the
  retained draws, the inverses `(N(P/r_i)m₂)^{−1} mod r_i` are independent uniform units by CRT. Then `E|cos|<1/√2`, and
  `(1/√2)^{J/8−o(J)}=e^{−.0433J+o(J)}≤e^{−.04J}`. For `j≤e^{.005J}`, at most `.005J/(20 log L)=o(J)` primes `≥L^20` divide j.
  Markov and the union bound give `e^{−.015J}=o(1/log L)`. Erdős–Turán gives `O(e^{−.005J})`, below the window
  `e^{−.001J}/N≥e^{−.0011J}`. ✓.
* Not checked: the GRH explicit-formula constant with this specific smooth weight (it is cited to SELLING §3 / ALPO_TRANSFER
  §6; I accept that the form `O(√Y log(conductor·Y))` is standard). I also did not re-derive the activation/compulsion proofs
  of REM §4 or UNWIND §9; I only checked that their stated hypotheses hold.

## 4. Critique: sharpest claims and failure points

**(A) The "strict decrease in r" is manufactured (required fix).** v is taken in the *second* window
`(q/(4w)+m, q/(4w)+2m]`, chosen precisely so that `r>4mw`. With the least admissible v in the class (first window), r can be
anything up to 4mw, and `r′<r` is no longer guaranteed. With the unconstrained least v (`r<4w=4dh²`) the defect
**increases**: `r′≈4dhb²≥64G²d³h³e^{−.002J}`, which is `≫4dh²` by a factor `p^{.1−o(1)}`. Toy replay: `r′>r_min` in
148/150 cases. "The first v below is not least" is too oblique for the claim in §0 ("one strict … step") and §1. State plainly
that the r-decrease is relative to a designed v, and that `r′` exceeds the least defect at the first site's `(q,I)`.

**(B) The cost decrease h→b is against a designed inflation (required fix in §0).** `h=p^{.1+o(1)}` is chosen. The least lift
with credit exactly Gd at level k is `≤k e^{O(log²L)}≤p^{.01+o(1)}` (the note's own Limit). The endpoint b is `p^{.1−o(1)}`, so
**the debt after the step is far larger than the debt available at the original level without moving.** Scope gestures at
this ("no decrease below RETUNE's all-lift minimum"), but §0 Result should say it outright: "b≥p^{.1−o(1)}, which exceeds the
least cost with the same credit at level k". The note's honesty here is good, but it is located in the final paragraph.

**(C) Dangling dependency (required fix).** `RETUNE.md` (§1 notation, §3 Bonferroni, §4 test, μ_Z, "all-lift minimum") is
**not in the tree at `0d875105d`**. It exists only on the unmerged branch `side-agent/z128-retune` (latest `7fd677bff`, with
`Review: none`). Either pin the commit (`7fd677bff:notes/z128/RETUNE.md`) or land RETUNE first. Also note that the
comparisons are with an unreviewed note. Minor: RETUNE's μ_Z is defined for p in the six Mordell classes, while DEFECT uses
`p≡1 (8)`. The credit and cost definitions transfer, but the μ_Z comparison should be stated under RETUNE's hypotheses.

**(D) Novelty and priority (wording fix).** §3 is JOINT §18 with an extra M-digit and the `(h,X)` sieve. §2 is bookkeeping.
"§3 adapts JOINT §18" is correct. Add one sentence saying that the full payment of h is definitional (§1 of this review), so
the only new analytic input is the M-digit and gcd compatibility.

**(E) Minor.**
1. Only `p≡1 (4)` is used (for X integral, `(−p/k)=1` and `χ(m)` by reciprocity). Say that 1 (8) is for comparability, or
   drop it.
2. In Limit, "density sum ≤ log L+O(1)" is loose (`Σ_{l|X}1/l≪log log L`). That is harmless, but "the incoming lift also
   costs the entire product digit in §3" is unclear; rewrite it.
3. §0 Label: name UNWIND §9 explicitly as REM §4's input, as is done for the other inputs.
4. "Both costs exceed the original level k" is true (`h,b=p^{.1±o(1)}`, `k≤p^.01`); keep it.

**Falsifier screens (F1–F4).** These are fine and appropriately modest. F1: both diagonals have χ=−1. F3: prime p is used.
No restricted-family supply is claimed.

## 5. Required fixes by location
1. §0 Result and §1 "strict decrease in r": qualify per (A).
2. §0 Result or Scope: state `b≥p^{.1−o(1)}`, above the least same-credit cost at level k, per (B).
3. All RETUNE links: pin `7fd677bff` or merge RETUNE first, and flag it as unreviewed, per (C).
4. §2 or §3: say that the full payment is definitional, and give the exact JOINT §18 relation, per (D).
5. Optional: (E1–E3).

**Triage:** NULL; a WAVES line only. If FRONTIER §6 gets a RETUNE line, merge DEFECT into it under the root cause "payment by
designed lift leaves debt above the level minimum". Do not add a separate line.

## Appendix: replay script (`check.py`, md5 `578db800050b0f11040a940d9ae5906b`)
Run: `ulimit -v 2000000; timeout 90 uv run --offline --no-project python check.py` → `{'cases': 150, 'rp_lt_r': 103,
'rp_gt_rmin': 148}`, `fourier (116, 0)`, `max E cos^2 0.4995`.

```python
import random, math, cmath, itertools
from math import gcd
random.seed(12801)
def isprime(n):
    if n<2: return False
    for q in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n%q==0: return n==q
    d=n-1;s=0
    while d%2==0: d//=2;s+=1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        x=pow(a,d,n)
        if x in(1,n-1): continue
        for _ in range(s-1):
            x=x*x%n
            if x==n-1: break
        else: return False
    return True
def factor(n):
    f={};q=2
    while q*q<=n:
        while n%q==0: f[q]=f.get(q,0)+1; n//=q
        q+=1
    if n>1: f[n]=f.get(n,0)+1
    return f
def jac(a,n):
    a%=n;t=1
    while a:
        while a%2==0:
            a//=2
            if n%8 in(3,5): t=-t
        a,n=n,a
        if a%4==3 and n%4==3: t=-t
        a%=n
    return t if n==1 else 0
def sqrts_prime(a,r):
    a%=r
    return [x for x in range(r) if x*x%r==a] if r<5000 else None
def sqrts_mod(a,m):
    f=factor(m)
    if any(e>1 for e in f.values()): return None
    roots=[]
    for r in f:
        rs=sqrts_prime(a,r)
        if not rs: return []
        roots.append((r,rs))
    out=[]
    for combo in itertools.product(*[rs for _,rs in roots]):
        x=0
        for (r,_),z in zip(roots,combo):
            M=m//r; x+=z*M*pow(M,-1,r)
        out.append(x%m)
    return out
def chi(a,p): return jac(a,p)
stats=dict(cases=0,checks=0)
tries=0
while stats["cases"]<150 and tries<200000:
    tries+=1
    p=random.randrange(10**6,10**8)
    if p%8!=1 or not isprime(p): continue
    k=random.choice([x for x in range(7,120) if x%4==3 and isprime(x)])
    if chi(k,p)!=-1: continue
    X=(p+k)//4
    fx=factor(X)
    odd=[l for l in fx if l%2 and l<2000]
    # G odd squarefree with chi(G)=1, d with Gd|X
    G=1
    for l in odd:
        if random.random()<.5: G*=l
    if chi(G,p)!=1 or X%G: continue
    rest=X//G
    d=1
    for l,e in factor(rest).items():
        if l<50 and random.random()<.5: d*=l
    if d>10**4: continue
    assert X%(G*d)==0
    # root h0
    a=(-p*pow(4*G*d*d,-1,k))%k
    rs=[x for x in range(1,k) if x*x%k==a]
    assert rs, "root must exist"
    h0=[x for x in rs if gcd(4*G*d*x-1,k)==1]
    assert h0
    h0=h0[0]
    # lift h
    found=False
    for j in range(0,150):
        h=h0+k*random.randrange(1,300)
        if gcd(h,X)!=1: continue
        m=4*G*d*h-1
        if gcd(m,X)!=1: continue
        if max(factor(m).values())>1 or max(factor(m))>=5000: continue
        bs=sqrts_mod(-4*G*p,m)
        if not bs: continue
        bs=[b for b in bs if gcd(b,G*d)==1 and b>0]
        if not bs: continue
        b=min(bs); found=True; break
    if not found: continue
    u=d*h
    q=(p+4*G*u*u); assert q%k==0; q//=k
    assert q%4==3
    C=(q+1)//4; I=X//(G*d); assert C%(G*d)==0; t=C//(G*d)
    assert k*C==X+G*d*d*h*h and k*t==I+d*h*h
    from fractions import Fraction as Fr
    assert Fr(4,p)==Fr(1,X)+Fr(1,p*C)+Fr(h*h,p*G*I*t)
    assert gcd(h*h,p*G*I*t)==1
    assert gcd(u,X//G)==d  # old credit exact
    assert (p+d*h*b*b)%m==0
    Ip=(p+d*h*b*b)//m
    kp=(p+4*G*(d*h*b)**2); assert kp%m==0; kp//=m
    assert kp==4*G*d*h*Ip-p and kp%4==3
    Xp=G*d*h*Ip; assert 4*Xp==p+kp
    up=d*h*b; assert (4*G*up*up+p)%kp==0
    Cp=(m+1)//4; assert Cp==G*d*h and kp*Cp==Xp+G*up*up
    assert Fr(4,p)==Fr(1,Xp)+Fr(1,p*Cp)+Fr(b*b,p*G*Ip)
    assert gcd(b*b,p*G*Ip)==1
    assert gcd(up,Xp//G)==d*h  # new credit exact
    # REM link site1
    s=G*d; assert q==4*s*t-1
    w=q*I-p*t; assert w==d*h*h
    v0=pow(4*I,-1,m); base=q//(4*w)
    v=base+m+1+((v0-(base+m+1))%m)
    assert q/(4*w)+m < v <= q/(4*w)+2*m
    Q=4*I*v-1; assert Q%m==0
    r=4*v*w-q; assert r==q*Q-4*v*t*p and 4*m*w<r<=8*m*w
    wp=m*Ip-p; assert wp==d*h*b*b
    rp=4*wp-m; assert rp>0 and rp%4==1
    assert m*(4*Ip-1)-4*p==rp
    assert chi(q,p)==-1 and chi(m,p)==-1
    # strict r decrease and compare to minimal-v defect
    vmin=base+1; rmin=4*vmin*w-q
    stats['rp_lt_r']=stats.get('rp_lt_r',0)+(rp<r)
    stats['rp_gt_rmin']=stats.get('rp_gt_rmin',0)+(rp>rmin)
    stats['cases']+=1
print(stats,tries)
# Fourier formula check
def fourier_check(trials=200):
    bad=0;n=0
    for _ in range(trials):
        p=random.randrange(10**5,10**7)
        if p%8!=1 or not isprime(p): continue
        G=random.choice([1,3,5,7,11,13,15,21,35])
        if chi(G,p)!=1 and G>1: continue
        N=G*random.choice([1,1,3,5])
        prs=[r for r in range(30,400) if isprime(r) and jac(-G*p,r)==1 and gcd(r,2*p*N)==1]
        rs=random.sample(prs,4); m=math.prod(rs)
        zeta={r:[x for x in range(r) if (x*x+4*G*p)%r==0][0] for r in rs}
        Ninv=pow(N,-1,m)
        for j in range(1,30):
            tot=0
            for sg in itertools.product([1,-1],repeat=len(rs)):
                z=0
                for r,e in zip(rs,sg):
                    M=m//r; z+=(e*zeta[r]%r)*M*pow(M,-1,r)
                z%=m
                y=((z-1)*Ninv)%m
                b=1+N*y; assert (b*b+4*G*p)%m==0 and b%N==1%N
                tot+=cmath.exp(2j*math.pi*j*y/m)
            lhs=abs(tot)/2**len(rs)
            rhs=math.prod(abs(math.cos(2*math.pi*j*zeta[r]*pow(N*m//r,-1,r)/r)) for r in rs)
            n+=1
            if abs(lhs-rhs)>1e-9: bad+=1
    return n,bad
print('fourier',fourier_check())
# second moment bound
worst=max(sum(math.cos(2*math.pi*x/r)**2 for x in range(1,r))/(r-1) for r in [3,5,7,11,101,1009])
print('max E cos^2',worst)
```
