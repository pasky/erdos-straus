# REVIEW_RETUNE_OPUSC — independent hostile cross-lab review of z128 RETUNE

Reviewer: Claude Opus 5.5 (side agent z128-rretunec), independent of the other RETUNE reviews; reviewed object
`75851eccb:notes/z128/RETUNE.md` (the only file in `752b47eba..75851eccb`; **no scripts or data** in the diff, so nothing to
replay from the lane). Author lab: Astra (GPT). Compared against z121 PIVOT §§0,7, z116 REMDESC §§0,17–18, z127 BANK §8,
z127 LEAST §2.

**Verdict: ACCEPT-WITH-FIXES** (mathematics correct at careful-sketch level; framing of §0 overstates the "descent").
**Triage: NULL** (WAVES line only). STATUS delta: none — agree. FRONTIER: at most a merge into an existing §6 line on
non-local partial descents (REMDESC §17 root cause), no new line.

No CLAIMED proof, no major flaw. ES remains open; RETUNE does not claim otherwise.

## 1. What is actually proved (reviewer's restatement)

Stripped of the stage narrative, the theorem is the following **single-level lemma applied at n+1 decreasing scales**:

> (L) For large p, W in the stated range, B=e^W, there are fixed F (≤B^{C₀}, three primes) and a prime q>B such that for
> every scale `B^R≤T≤p^{ε/2}`, every integer `D≤B` and every odd `m≤B` prime to FD there is a level `k≍qT·B^{O(1)}`,
> `q|k`, `FD|x`, a `G|F` with a root of (1), and a lift `u=Dmv` with `d=D` exactly, `h=mv`, `(h,x)=1`,
> `v` free of primes `≤2W`, `u≤qTB^{2C₀}`, and `μ_Z(k)≥qT/B^{3C₀}`.

Every "online" feature follows from (L) because (L) holds for **arbitrary** D. The rule "choose r_i | h_i" is never used:
the next stage works for any D_{i+1}≤B whatsoever (the note says so itself in §4, first sentence). The only link between
consecutive levels is `k_{i+1}≡k_i mod 4qFD_i`, which holds for *any* two levels of the family (both are ≡0 mod q and
≡−p mod 4FD_i). The "guard" (3) holds because the level itself shrinks by `≥B^{R−C₀}` while at every selected level
`k/B^{4C₀} ≤ μ_Z(k) ≤ h ≤ k·B^{O(1)}`: the cost tracks the level. Nothing is reduced relative to the level.

## 2. Line-by-line checks (all by hand unless noted)

* **(1)–(2) algebra.** `Q′≡3 mod 4` (p≡1 mod 8 in the Mordell classes, k≡3 mod 4); `kC=x+Gu²`; `(k,x)=gcd(k,p)=1` so
  `(k,Gd)=1`, hence `Gd|C`; `kb=a+dh²`; `4/p−1/x−1/(pC)=Gu²/(pxC)=h²/(pGab)`. Correct. `(h,x)=1`, `h<p` ⇒
  `gcd(h²,pGab)=1` (a prime of h and b would divide a|x). Correct. Replayed exactly (§5 (i)).
* **(5) reduced class.** Mod 8: odd; mod primes of FD: ≡−p≠0 (D≤B<p); mod primes of m: c avoids 0 and `p/(4FD)`. Gives
  `FD|x`, `x/(FD)≡c mod 2m`, so `(x/(FD),2m)=1`. Correct also for even D and for D sharing primes with F (then
  `gcd(Dmv,(F/G)D·x′)=D·gcd(mv,(F/G)x′)=D`). The note only asserts this for "any integer D"; it holds.
* **Reciprocity `(b/k)=(−k/b)=(p/b)` for odd b|F.** Uses b|x and k≡3 mod 4. Correct.
* **Case ℓ≤B^A.** Columns of 5,7 at (q,s,t) are (1,0,1),(0,1,1) (even weight, since (5/k)=(7/k)=+1), ℓ odd weight;
  together they span 𝔽₂³, so some G|F matches (−p/·) at q,s,t. Sizes: `8FDm≤280B^{A+2}`, Linnik `t≪B^{H(A+2)}≤B^{C₀/2}`,
  `t<q<s`, q,s exceed the modulus. Correct.
* **Case ℓ>B^A.** Reciprocal-mass argument: needs only `(1/4+ξ)/(θ+ε/4)<√e`, valid for small ξ>0; all negative primes
  are ≥ℓ, so the LEAST §2 lower cutoff is not needed. BT: modulus `exp(O((log L)²))` < `(B^A)^{1/2}`; dyad sum
  `Σ1/log X ≪ log(log Y/log ℓ) ≤ log L`; `J≍(log L)²/log log L` makes `2^{−J}log L=o(1)`. Correct. Pools: three
  nonzero classes of 𝔽₂³/⟨col q⟩, majority sign, pigeonhole on two signs — correct; distinct classes in the 2-dim
  quotient are independent, so the 3×3 sign matrix is invertible and its rows (primes of F) span too. `(p/k)=−1`,
  `(−p/k)=+1`, `(G/k)=+1` for all G|F (primes <ℓ), so the match at q,s₁,s₂ propagates to t. Distinctness of q,s₁,s₂ by
  columns is a nice touch and is correct. Siegel–Walfisz at modulus ≪(log L)² and scale `√T≥e^{RW/2}`: valid but
  **ineffective** (see fix F5).
* **Guard/discard (§3).** For fixed `(G,d)` with `Gd≤Z` (≤`Z(1+log Z)` pairs, nonsquarefree G included), `q|p+4Gd²h²`
  leaves ≤2 classes of h mod q, so `O(T/B^{3C₀})` values of h; each nonzero `p+4Gd²h²` has `O(L⁴)` squarefree divisors
  with ≤4 primes. Discard `≪T·B^{−C₀}·W·L⁴=o(T/L²)` since `W≥√(L log L)`. Supply `≫T/log T` (case 1),
  `≫T/(log T)²` (case 2). Correct.
* **Sieve (6).** Root class mod k includes the preassigned residue at q (q|k). O(L) forbidden primes; crude
  `Σ1/r≤log L+O(1)`; Bonferroni at odd order `K≈100 log L` has tail `≤(eλ/K)^K=L^{−Ω(1)·100}`, error
  `≤N^K=exp(O((log L)²))`. Lower Bonferroni is valid at odd truncation. Correct; `v≤k·exp(O((log L)²))`,
  absorbed by `B≥exp(√(L log L))`.
* **(3) and scales.** `μ_Z(k_i)/B ≥ qT_{i+1}B^{R−3C₀−1} ≥ qT_{i+1}B^{2C₀}` needs `R≥5C₀+1`; `R=10C₀`. `T_0=B^{R(n+1)}≤p^{3ε/8}`.
  `μ_Z(k_n)≥qB^{R−3C₀}≥B`. Correct. Length `n=⌊εL/(4RW)⌋≍_ε√(L/log L)` at minimal W: matches §0.
* **Always-available path.** `2n log(2W)≤εL log L/(2RW)≤εW/(2R)<W/2` and `2n+3<π(2W)−π(W)` both follow from `W²≥L log L`.
  Correct. "No reappearance": `D|x`, `(h,x)=1`. Correct.
* **Compact start remark (§1 end).** `x/G−uv≡0 mod k` from `x≡−Gu² mod k`; floor gives `[0,u)`; `jk>2u` from `Gku=o(p)`.
  Correct (note `v` here clashes with (6)'s v).
* **Constant-G version.** Redoing (6) with `m_i=P/D_i | D_n/D_i` keeps `(x_i/(FD_i),2m_i)=1`; `u_i=Pv_i`,
  `v_i≡v_* mod q`, `gcd(P,x_i/G)=D_i`; pigeonhole over `τ(F)≤8`. (3) bounds survive because they depend only on sizes.
  "v_i decrease by ≥B" follows. Correct; but length is `≥(n+1)/8`, not "same length" (F4).
* **§4 test.** `k′Q″=p+4G′h²w²`, `Q″≡−1 mod 4G′h` ⇒ `k′≡−p mod 4G′h` (p unit), root `hw`, `d′≥h`. `k′<p` not needed
  for (2) (Type II still). Correct algebra. Hostile remark: at w=1 this **is** a Type II solution with the extra
  constraint `G′h | x′`; the test is ES-Type-II at a prescribed factor, at least as hard as Type II for that p. It is a
  restatement of the unmet step, not a reduction (F3).
* **Screens.** F1 correct (also for even G: x even forces k≡7 mod 8, (2/k)=+1); replayed (§5 (ii)). F2–F4 are
  honest non-claims; F4 is vacuous for a "large p" theorem, which is fine.

Quantifier order is right: p, ε, W → (F, q, scales, discards, root residues mod q) → adversarial D_i, m_i → level and lift.
F and q never depend on the D's; each stage's selection depends only on (T_i, D_i, m_i).

## 3. Hostile assessment: improvement or retargeting?

**Retargeting; no improvement on any listed quantity.**

1. *The "debt" paid is self-inserted.* On the always-available path the paid primes are the markers m_i requested at
   stage i; they were absent from h_{i−1} (v is free of primes ≤2W). "At least n distinct primes move from wholly unpaid
   to fully paid" = n markers inserted one step before being paid. The general rule "any r_i | h_i" is vacuous because
   (L) works for every D. The §0 Result phrase "funding another **actual factor of the current unpaid cofactor**" and the
   commit title "successive real divisor payments" invite the reading of a genuine debt-reduction chain. They are not
   false, but misleading.
2. *Cost decrease = level decrease.* `h_i ≥ μ_Z(k_i) ≥ k_i/B^{4C₀}` at every stage. The unpaid square denominator is never
   small relative to its level, and h=1 is never approached. The endpoint `μ_Z(k_n)≥B` is just where the scale range
   ends (case 2: `h_n ≥ q·B^{7C₀} ≥ ℓ`, a power of p when ℓ is). Any small level with a root has `h≤u<k`, so "descending"
   to cost `p^{o(1)}` (case 1 bottom `≈B^{C₀+R}`) is not news either.
3. *vs z121 PIVOT §7.* PIVOT forces `≫log log p` strict drops where each step is the **forced/least** move from the actual
   state at fixed `(q,z)` (no further decrease possible there), with future divisibilities imposed in advance; one sign
   rel. GRH. RETUNE's `≫√(log p/log log p)` is a much longer chain but of a strictly weaker move class: fresh
   re-selections with only the trivial congruence link. **The longer length must not be read as an improvement over
   PIVOT**; the note does not cite PIVOT at all (F2).
4. *vs z116 REMDESC §17–18.* §17 already pays a prescribed odd part d **up to `p^{1/3−5θ/6−δ}`** at one compact Type I
   state (nonlocal move, "gap is to iterate below the threshold"). RETUNE per stage pays only `D≤B=p^{o(1)}` at the
   length-maximising W (power-sized only at `W≍εL`, n=O(1)), but gains exactness `d=D`, `(h,x)=1`, Type II shape
   (G|x) and iteration. The iteration is of independent nonlocal moves; it does not touch the §§11–13 trap (level graph)
   — no conflict, but also no progress on "iterate to zero". Moves are outside the REMDESC §1 level graph, as are §17's.
5. *vs z127 BANK §8.* BANK gives many G at one level; RETUNE many levels with one designed lift each. Same supply
   mechanics (LEAST §2 two-case sign construction, adapted with a smaller ℓ cutoff and growing b-range). The adaptation
   is correct and mildly new as a supply lemma (common prime q in all levels, arbitrary FD|x), but NULL-level.

## 4. Required fixes (by location)

* **F1 (§0 Result, required).** Add that stages are independent applications of one single-level lemma valid for any
  D≤B; that the guaranteed paid factors are markers inserted by the previous lift; and that `h≥k/B^{4C₀}` at every stage
  so the decrease of cost is the decrease of level. E.g. "…successive *independent* changes of level … each new
  unpaid cofactor is fresh and of the size of its level up to `B^{O(1)}`; no debt is reduced relative to level."
* **F2 (§0 comparison paragraph, required).** Cite z121 PIVOT §7 and state that RETUNE's longer chain is not comparable
  (unlinked re-selection vs forced moves from the state). Cite REMDESC §17's larger prescribed-part bound
  `d≤p^{1/3−5θ/6−δ}` and say RETUNE does not improve it per stage.
* **F3 (§4, required).** State that the proposed test at w=1 is exactly a Type II solution with `G′h|x′` — a restatement
  of the unmet step at least as hard as Type II for that p, not a weaker sub-target; not a STATUS TARGET.
* **F4 (§0 and §3 "Constant G", form).** "same-length" → "length ≥(n+1)/8 (same order)", and say the redo of (6) is after
  the fact (as the heading says) so the constant-G chain is not online.
* **F5 (§0 Label, form).** Siegel–Walfisz (case ℓ>B^A, modulus ≪(log L)²) makes the result ineffective; say
  "ineffective (Siegel–Walfisz)" rather than only "no effective onset asserted". Also list Bonferroni/divisor bound as
  elementary inputs (optional).
* **F6 (notation, form).** b is used for `C=Gdb`, the prime of F and the primes b_i; v for (6)'s lift and the floor
  partner in §1; C and C₀; e (Euler) vs REMDESC's e. Rename at least the F-prime and the b_i.
* **F7 (§1 Theorem bullet 1, optional).** Note that D need not be odd or coprime to F (the proof works; x is then even
  for even D).

## 5. Independent replays (toy; `uv run --offline --no-project`, `ulimit -v 2000000`, <5 s each, scratch `mktemp -d`)

(i) Identity (2), integrality of `C,a,b`, `Q′≡3 mod 4`, `kb=a+dh²` and reduced numerator when `(h,x)=1`: 60 random
Mordell-class primes in `[10⁵,4·10⁵]`, 30 random levels each (`k<3000`), all `G|x` ≤200 coprime to k, two roots and three
lifts each: **19,080 lifts, 0 failures**; 13,213 had `(h,x)=1` and all had `gcd(h²,pGab)=1`; 108 had h=1.
(ii) F1: odd squares `N=m²`, `3≤m<120`, `k≡3 mod 4`, `k<800`, `(k,N)=1`, **all** divisors G of x (even included):
**67,254 tests, 0 roots**.
(iii) §2 sign/CRT mechanics and (5)+(6) exactness at primes `p∈[10¹⁵,10¹⁶]` in the Mordell classes, D∈{1,3,11,221,38,667},
m∈{1,31,1517,43}: case ℓ-small (F=35ℓ, q,s with prescribed (5,7) signs, t first prime in the AP mod 8FDm) **171/171**
gave a G|F with a root; case ℓ-large (F=35b, b∈[13,200) QR at p, q nonresidue with (b/q)=−1, s₁,s₂≡1 mod 4 from two
column pools with equal majority sign, t prime in the AP with **surrogate** `(t/p)=+1` for "t<ℓ") **179/179**. In all
350, the sieved lift (v coprime to m·x·∏_{l≤60}l) gave `d=D`, `h=mv`, `(h,x)=1` exactly. Negative control: forcing
`(t/p)=−1` in the ℓ-large case gave **0/163** roots, so the check has teeth.

**Not checked:** the analytic inputs (Burgess mass constant, BT constants, SW, Linnik exponent), the guard count
numerically, true `t<ℓ` regime (surrogate used), dyadic scale sizes, the constant-G pigeonhole numerically, any onset,
external priority. The LEAST §2 / BANK §8 inputs were checked only insofar as RETUNE re-derives them.

### Scripts (verbatim, for replay)
```python
# t.py
import random, math
from fractions import Fraction as Fr
random.seed(128)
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
def jac(a,n):
    a%=n;r=1
    while a:
        while a%2==0:
            a//=2
            if n%8 in(3,5): r=-r
        a,n=n,a
        if a%4==3 and n%4==3: r=-r
        a%=n
    return r if n==1 else 0
def factor(n):
    f={};d=2
    while d*d<=n:
        while n%d==0: f[d]=f.get(d,0)+1;n//=d
        d+=1
    if n>1: f[n]=f.get(n,0)+1
    return f
def divisors(n):
    ds=[1]
    for q,e in factor(n).items(): ds=[d*q**i for d in ds for i in range(e+1)]
    return ds
MORD={1,121,169,289,361,529}
# 1. identity (2) and reduced numerator
cnt=0;red=0;pay=0
ps=[p for p in range(10**5,4*10**5) if p%840 in MORD and isprime(p)]
for p in random.sample(ps,60):
    for _ in range(30):
        k=random.randrange(3,min(p,3000),4)
        if k%4!=3: continue
        x=(p+k)//4
        for G in divisors(x):
            if G>200: continue
            if math.gcd(G,k)!=1: continue
            roots=[u for u in range(1,k) if (4*G*u*u+p)%k==0]
            for u0 in roots[:2]:
                for u in (u0,u0+k,u0+2*k):
                    d=math.gcd(u,x//G); h=u//d
                    Qp=(p+4*G*u*u)//k; assert (p+4*G*u*u)%k==0 and Qp%4==3
                    C=(Qp+1)//4; assert k*C==x+G*u*u
                    assert x%(G*d)==0 and C%(G*d)==0, (p,k,G,u)
                    a=x//(G*d); b=C//(G*d); assert k*b==a+d*h*h
                    assert Fr(4,p)==Fr(1,x)+Fr(1,p*C)+Fr(h*h,p*G*a*b)
                    cnt+=1
                    if math.gcd(h,x)==1 and h<p:
                        assert math.gcd(h*h,p*G*a*b)==1; red+=1
                    if h==1: pay+=1
print("identity checks",cnt,"reduced",red,"h=1",pay)
# 2. F1 at odd squares (all G|x incl. even), k=3 mod 4 coprime
bad=0;tests=0
for m in range(3,120,2):
    N=m*m
    for k in range(3,800,4):
        if math.gcd(k,N)!=1: continue
        x=(N+k)//4
        for G in divisors(x):
            if math.gcd(G,k)!=1: continue
            tests+=1
            if any((4*G*u*u+N)%k==0 for u in range(1,k)): bad+=1
print("F1 tests",tests,"roots found",bad)
# t2.py  (t3.py = t2.py with jac(t,p)==1 -> ==-1 in the t loop: negative control)
import random, math, itertools
exec(open('t.py').read().split('MORD=')[0])
random.seed(7)
MORD={1,121,169,289,361,529}
def sqrtmod(a,r):
    a%=r
    for y in range(r):
        if y*y%r==a: return y
    return None
def crt(rs,ms):
    x,M=0,1
    for r,m in zip(rs,ms):
        t=((r-x)*pow(M,-1,m))%m; x+=M*t; M*=m
    return x%M,M
primes=[n for n in range(3,3000) if isprime(n)]
CC={};ok=0;fail=0;cases=0;exact=0
for trial in range(2000):
    while True:
        p=random.randrange(10**15,10**16)
        if p%840 in MORD and isprime(p): break
    ell=next(r for r in primes if jac(r,p)==-1)
    case=random.choice([1,2,2,2])
    D=random.choice([1,3,11,13*17,2*19,23*29])
    m=random.choice([1,31,37*41,43])
    if case==1:
        F=5*7*ell
        qs=[r for r in primes if r>50 and jac(5,r)==-1 and jac(7,r)==1 and r!=ell]
        ss=[r for r in primes if r>50 and jac(5,r)==1 and jac(7,r)==-1 and r!=ell]
        q=random.choice(qs); s=random.choice([r for r in ss if r!=q]); base=[q,s]
    else:
        bs=[r for r in primes if 13<=r<200 and jac(r,p)==1]
        found=False
        for _ in range(200):
            b=random.choice(bs)
            qs=[r for r in primes if r>200 and jac(r,p)==-1 and jac(b,r)==-1]
            if qs: q=random.choice(qs); found=True;break
        if not found: continue
        F=5*7*b
        col=lambda r:tuple((1-jac(z,r))//2 for z in (5,7,b))
        cq=col(q)
        def cls(c):  # class mod span(cq)
            c2=tuple(a^b_ for a,b_ in zip(c,cq)); return min(c,c2)
        pools={}
        for r in primes:
            if r>200 and r%4==1 and r!=q:
                c=col(r)
                if any(c) and c!=cq: pools.setdefault(cls(c),{}).setdefault(jac(r,p),[]).append(r)
        if len(pools)<3: continue
        # choose two pools with same majority sign
        maj={kk:max(v.items(),key=lambda it:len(it[1])) for kk,v in pools.items()}
        keys=list(maj)
        pair=next(((a,b_) for a,b_ in itertools.combinations(keys,2) if maj[a][0]==maj[b_][0]),None)
        s1=random.choice(maj[pair[0]][1]); s2=random.choice(maj[pair[1]][1]); base=[q,s1,s2]
    if math.gcd(m,F*D)!=1: continue
    M=8*F*D*m
    # c odd, nonzero mod primes of m, residue nonzero there
    for c in range(1,2*m+2,2):
        res=(-p+4*F*D*c)%M
        if all(c%r and res%r for r in factor(m)): break
    P0=math.prod(base)
    tcls=res*pow(P0,-1,M)%M
    # t prime in class; case 2 surrogate: t QR mod p (as t<ell would force), t not in base
    t=tcls if tcls>1 else tcls+M
    while not (isprime(t) and t not in base and (case==1 or jac(t,p)==1)): t+=M
    if t>10**6: continue
    k=P0*t
    if k>=p: continue
    x=(p+k)//4; assert (p+k)%4==0 and x%(F*D)==0 and math.gcd(x//(F*D),2*m)==1
    cases+=1; CC[case]=CC.get(case,0)+1
    fac=base+[t]
    goodG=[]
    for e in itertools.product((0,1),repeat=3):
        G=math.prod(z for z,ee in zip(factor(F),e) if ee) if len(factor(F))==3 else None
        if all(jac(G,r)==jac(-p,r) for r in fac): goodG.append(G)
    if not goodG: fail+=1; print("FAIL",case,p,F,fac); continue
    ok+=1
    G=goodG[0]
    # root class for v: 4G(Dm v)^2 = -p mod k
    rts=[]
    for r in fac:
        a=(-p)*pow(4*G*(D*m)**2,-1,r)%r; y=sqrtmod(a,r); assert y is not None; rts.append(y)
    v0,_=crt(rts,fac)
    forb=m*x*math.prod(l for l in primes if l<=60)
    v=v0
    while math.gcd(v,forb)!=1: v+=k
    u=D*m*v; d=math.gcd(u,x//G); h=u//d
    assert (4*G*u*u+p)%k==0
    if d==D and h==m*v and math.gcd(h,x)==1: exact+=1
print(CC,"cases",cases,"G found",ok,"fail",fail,"d==D exact",exact)
```
