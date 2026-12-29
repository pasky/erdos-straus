# Hostile cross-lab review (Opus C) of z132 PUSH at `f4b35986b`

Reviewer: Claude Opus (Pi side agent z132-rpushc), reviewing Astra-authored `notes/z132/PUSH.md` as of `f4b35986b`
(diff `471e59584..f4b35986b`: this one note, 119 lines; no scripts or data).

**Verdict: ACCEPT-WITH-FIXES.** Triage NULL agrees; STATUS delta none agrees. No CLAIMED proof, no major flaw.
The mathematics I could check holds: the §1 lemma (its statement), the §2 locks, the §2 root and t selection, the
§3 interface argument, and the §4 density count. What needs fixing is **scope**. The §0 headline, "positive relative
proportion in each hard class", is technically true but misleading. Half of the hard classes are ES-solved outright on
the branch. In the other half, the part not already paid by known elementary exits very likely has relative density
zero. There is also one proof-presentation gap in §1.

## 1. Required fixes

**F1 (scope; §0 Result and §4 "Earlier exits").** The branch is mostly inside known ES solutions.
* (a) *p≡4 mod 5, i.e. the classes 169, 289 and 529 mod 840.* Here p≡9 mod 20 and m≡11 mod 20, so `20 | p+m`. The
  defining divisor m itself gives the explicit solution

      4/p = 1/x + 1/y + 1/z,    x=(p+m)/4,    y=(p+m)(5p+1)/(20m),    z=5p·y.

  This is WILD z127 §2.1's NF1 Type I with `q=m, X=5, Y=1`, and it holds for composite m too: `4/p−1/x=m/(px)`, and
  `A=5p, B=1` are divisors of `px` with `m | A+B`. I checked it exactly on 53/53 toy primes (§3 below). So on three of
  the six hard classes **every** branch prime is ES-solved, and the four-drop chain is moot for ES there.
* (b) *p≡1 mod 5 (classes 1, 121 and 361).* By WILD §2 the branch pays unless every prime factor of `(5p+1)/6` is ≡1
  mod 5. A standard upper-bound sieve should give this residual relative density `O((log p)^{−3/4})`. The sieve uses
  primes ≢1 mod 5, of dimension 3/4, at BV level. I have not written that proof out: it is the reviewer's Assessment,
  not PROVED. The decay is slow. Among hard p≡1 mod 5, I counted the residual (any m, no window) at 27.4% for p≤10⁵,
  23.2% for p≤10⁶ and 18.6% for p≤10⁷ (EVIDENCE).
* *Required change.* §0 should say that the branch has positive relative density, but that on p≡4 mod 5 the branch is
  already ES-paid, and on p≡1 mod 5 the residual not covered by WILD §2 has expected relative density zero (or proved,
  if the sieve bound is written out). Replace "not necessarily on a positive proportion without the easier exits" and
  §4's "We claim no density in this residual case" with that statement. Otherwise a reader of §0 infers positive-density
  reach beyond the known exits, which is the opposite of the truth.

**F2 (§1 proof, large-v case).** As written, the proof merges I and II into "either `v≥k/(2y²)` or `a≥k/(4GW²)`". In II
it then bounds `Fa²≤4C²y⁴`. This gives `Fa²z²y² ≤ 4C²W²y⁶`, and (2) does **not** control that bound when `W<y`: the
factor `y⁶W²` against `G²W⁴y⁴` needs `y≤2GW`. The statement is still true. In II, `v+az²≥k` gives the sharper `v≥k/2`
(else `a≥k/(2W²)`). Then `Fa≤2C`, so `Fa²z²y²≤4C²W²y²<k` by (2). In I keep `v≥k/y²`. Split the two types in that
sentence. This is harmless for the application, where `W=y=H`, but §1 is labelled PROVED in general.

**F3 (§0 scope and comparison).**
* Say explicitly that the new decrease is prepended at the **top**: `G≍m/20` up to `p^{.124}`, falling to
  `H≍p^{.05}`. The terminal debt `z≍X L^{−.005}` and all counts are THREE's, unchanged.
* Compare with `notes/z131/RANK.md` §§4–7, which has arbitrarily many fixed power drops between unrestricted minima at
  almost all p≡1 mod 8, with power-saving exceptions. Also compare with TWO, which has two drops at every hard prime.
  PUSH's distinctive content is "pointwise on a branch, five Type II levels".
* Chain length is not a progress measure here. A prefix at larger debts costs little, and only one divisor of 5p+1 was
  needed. Without the comparison and this caveat, "four strict decreases" invites a record reading that the triage
  rightly denies.

**Optional.**
* State the onsets. The window in (4) is nonempty only for `p^{.024}≥1024`, i.e. `p>2^{416}≈10^{125}`. §4's eventual
  inclusion needs roughly `Y>10^{301}`.
* State in §2 why `t≡1 mod 15` is imposed: it makes `(t+1)/4` prime to 30, so that every r is ≥7 and `20` is a unit
  mod r.
* In §3, "a fixed polynomial in w is harmless in the log errors" could cite the exact MESH (4) slack:
  `w^{−4}` against `exp(−w^{.98})`.

## 2. Line-by-line audit

**§1 setup and the full-credit II lift.** With `x=Gd`, `k|1+dy²` and `4x≡p (k)`:
* `p+4Gd²y² ≡ p(1+dy²) ≡ 0`, `a=(dy,d)=d`, the credit is x and the debt is y. ✓
* The W₂ lift (`F=G/s², u=dsy`) gives `a=ds²` because `s|y`, so the debt is `y/s` at full credit. ✓
* The W₁ lift: from `d/4=gt²`, `F=g, u=ty` is Type I, and `a=t(y,4Gt)`. Since y is odd, `W₁=y/(y,Gt)`, and
  `S(d/4)=t` since g is squarefree. ✓
* The even-y remark is ✓.

**§1 lower bound.**
* `py²≡−4G` and `xy²≡−G` follow from (1). ✓
* The I and II congruences after multiplying by v (using `(x,k)=1`, since `p∤k`) are ✓.
* The I equality case gives `dy²=4Fa²z²`, `F=ge²`, `eaz=ty`, `e²a|4Gt²`, hence `z≥W₁`. ✓
* In a nonzero case `|A−B|<max(A,B)` for positives, so `max≥k`. ✓
* Large a: `Fv²≤16C²G²W⁴` and the doubly multiplied congruences are exactly (2)'s two terms. II equality gives
  `(y/(y,z))²|G`, hence `z≥W₂`. ✓
* Large v: the gap is F2.

**(3) parametrization.** The identities `k=(py²+4G)/m` and `kh=1+dy²` hold. k is 3 mod 4 automatically and `k<p` from
`m>y²` and `4G<p`. The exponent condition `5α−2γ+2β<1`, via `C≤m/(2y²)` and `G≍m/h`, is ✓.

**§2 locks.**
* `m+H²≡0 mod 20` for `m≡11 (20)` and `H≡3 (10)`. `H≡3 (10)` is equivalent to `Pq≡11 (40)`. ✓
* `H<17X`, so `H²<289X²<m`. ✓
* `5p+1≡6 mod 8`, so `d≡2 mod 4`. ✓
* `(H,G)` divides `(H,m+H²)=(H,m)=1`. ✓
* k₀: `tx₀=p(t+1)/4+G²` with `(G,(t+1)/4)=1` gives `D=1`.
* k₀, CHARGE (2): the binding term is about `4t³G⁸<p`, with `G⁸≤p^{.992}`. The margin is `p^{.008}` against
  polylogs, which is asymptotically fine; the .124 cap is chosen for exactly this.
* k₁, lemma (2): about `m⁵H²<400p`, i.e. `p^{.72}`. ✓
* The k₂ lock is unchanged from MESH/CHARGE §4. ✓
* Credit chain: the debt G divides the credit Gd, and the debt H is the credit at k₂. ✓

**§2 supply.**
* `D=m²+100p≡5 mod 8`, `5∤D`, `p∤D`, and its squarefree part is not 1 or 3. So D has an odd-power prime ≥7, and the
  three characters are nonprincipal on the AP mod 120. ✓
* Root algebra: the product `(−m+10z)(−m−10z)≡m²+100p` is a nonresidue, so exactly one factor is a nonzero square.
  Then `H²≡−m±10z` gives `2G≡±z`, hence `t|p+4G²`. ✓
* The `4H−1` unit choice is ✓.
* Per-t probability: `1/(t−1)` times survival. At each r at most 2 of `r−1` unit classes are excluded. The coincidence
  `r|m, r|(t+1)/4` is handled.
* Bonferroni: there are `exp(O(w²))` terms, the moduli are `p^{o(1)}`, and the first omitted sum is
  `(O(log w))^j/j!`. ✓
* Second moment: `E N≫w^{−2}` and `E N²=O(1)` give a proportion `≫w^{−4}`. ✓
* Large prime divisors r of m: r cannot divide P, `r≠q`, and the losses are `O(L^{−1})`. ✓
* The survival bound `≫w^{−2}` is conservative: about `1/w` from the primes of m, `(log w)^{−2}` from the primes of t+1.

**§3 composition.**
* The discrepancy is taken over all conditioned q before imposing (5), followed by Markov. The failing fraction is
  `≤8L^{−.2}` even after the mod-40 restriction, which is `o(w^{−4})`. ✓
* MESH (5) holds for the new arrival set A′⊆ℬ up to `w^{−O(1)}`. MESH (2)–(4), MANY (A) and REACH's exceptional
  bounds are all ambient on ℬ, so they apply to A′ unchanged.
* I grepped MANY, REACH, SIDESTEP, INTERSECT and COVER for the old t-lock (`k₀`, `L⁸`, `(t+1)/4`, `t≡3 mod 8`). No
  downstream estimate uses it; MANY §6 only reports `(1,H)` as a label.
* "Five selected levels, four decreases" and the counts `XL^{−.391}` and `XL^{−1.80}` (w-polynomial losses are
  `L^{o(1)}`) are ✓.

**§4 density.**
* The class mod 840m is reduced, and m is coprime to 840 for prime `m>7`.
* BV at modulus `≤840Y^{.12}` is ✓.
* The reciprocal sum is `log(12/11)/φ(20)`, and each p has at most 9 such m. This gives positive lower relative density,
  with only prime m counted. ✓
* The WILD sign `(−5/m)=−1` holds by the Jacobi symbol for composite m. ✓

**Screens and labels.**
* F1: there is no t at an odd square, since `(−1/t)=−1`. F2–F4 are ✓.
* The labels are accurate. §1 is PROVED (after F2), §§2–3 are CONDITIONAL on the THREE stack, the two-drop part is
  PROVED rel. MESH inputs, and §4 is PROVED rel. BV.
* `Review: none` is correct.

## 3. Independent replays

All replays ran in `mktemp -d` scratch (`/tmp/pushrev.6UBlWD`), single process, `ulimit -v ≤3e6`, `timeout 85`, with
`uv run --offline --no-project` (sympy 1.14 and numpy 2.5). The code is in the appendix.

**`lemma.py`: §1 lemma by brute force.** The unrestricted minimum is taken over all F|x, a|x/F, z≤y and both types,
on (3)-built instances. I ran 400 instances with p up to about 10¹², over two seeds.
* Seed 2: 220 satisfied (2) and **220/220 matched W**. These include 25 cases with `W₁<W₂`, the Type I branch, and 20
  cases with `W₂<y`. All 195 cases with `W=W₂` had a full-credit minimizer.
* Seed 1, smaller p: 7/7 matched.
* Of the cases violating (2), 180+393 all still matched W, so (2) is conservative at toy scale.

**`chain.py`: the §2 prefix and k₂ lock.** p is in a hard class with `m|5p+1`, `m≡11 (20)` and `H≡3 (10)`, and t is
≡3 mod 8 with `t|p+4G²`. I ran 120 instances.
* The identity asserts all passed. In range: `tx₀`, `d≡2 (4)`, `(H,G)=1`, `5k₁=1+dH²`, `4x₁=p+k₁`, and `H|x₂`.
* Brute-force minima and credit divisibility matched (G, H, b) and (1, Gd, H) at all three levels: 120/120 each.
* On the subsets where the sufficient inequalities hold: k₀ 12/12, k₁ 72/72, k₂ 82/82.
* The F1(a) ES identity checked out on 53/53 primes p≡9 mod 20.
* The window exponents are of course not realized at toy scale.

**`roots.py`: §2 t and root selection.**
* 160 random (p, m) satisfy `D≡5 (8)`, are prime to `5p`, and have an odd-power prime ≥7.
* Of 1,749 primes t≡3 mod 8 with t≡1 mod 15, 422 (24.1%, matching the 1/4 predicted) passed both symbol tests.
* Every lifted H (844/844) gave `t|p+4G²`.

**`resid.py`:** the F1(b) residual fractions quoted above.

## 4. Coverage, and what was not checked

* **Checked:** §§0–4 by hand as above. The interface claims in §3 were checked against the MESH, MANY and REACH texts
  at HEAD `471e59584`, and against THREE's statement.
* **Not checked:**
  * any THREE, MESH, MANY, REACH, INTERSECT, SIDESTEP, COVER or CHARGE internals;
  * the Hughes adaptations or the GRH estimates;
  * the Bonferroni and second-moment constants beyond sanity;
  * asymptotic ranges, which are numerically vacuous;
  * priority;
  * a written proof of the F1(b) upper-bound sieve, which is the reviewer's Assessment;
  * whether the residual branch, intersected with the window, is infinite. PUSH does not claim it.

## Appendix: scripts (verbatim)

### lemma.py
```python
# Brute-force check of PUSH §1 Lemma (dual Type II lock) on toy instances built via (3).
import random, math, sys
from sympy import isprime, divisors, factorint
random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 1)
def S(n):
    s=1
    for q,e in factorint(n).items(): s*=q**(e//2)
    return s
def mindebt(p,k,zmax):
    x=(p+k)//4; best=None; mins=[]
    for F in divisors(x):
        for a in divisors(x//F):
            c=(4*F*a*a)%k
            for z in range(1,zmax+1):
                cz=(c*z*z)%k
                for T,name in ((1,'I'),(p%k,'II')):
                    if (cz+T)%k==0:
                        u=a*z; aa=math.gcd(u,x//F); deb=u//aa
                        if best is None or deb<best: best=deb; mins=[]
                        if deb==best: mins.append((name,F,aa,F*aa))
    return best, mins
stats=dict(tot=0,held=0,ok=0,bad=0,W1=0,W2lt=0,fullcred=0,viol=0,violdiff=0)
tries=0
while stats['tot']<400 and tries<200000:
    tries+=1
    y=random.choice([3,5,7,9,15])
    h=random.randint(1,12)
    m=random.randint(y*y+1, y*y+120)
    if (m+y*y)%(4*h): continue
    G=(m+y*y)//(4*h)
    if random.random()<0.5 and G%9: continue  # bias toward square factors
    if math.gcd(h,m)!=1: continue
    r=(-pow(h,-1,m))%m
    # p = 1 mod 8 and r mod m
    M=8*m//math.gcd(8,m)
    base=None
    for c in range(M):
        if c%8==1 and c%m==r: base=c;break
    if base is None: continue
    lo=random.choice([10**9,10**10,10**11,10**12])
    p=base+M*((lo//M)+random.randint(0,10**4))
    while not isprime(p): p+=M
    d=(p*h+1)//m; k=(p*y*y+4*G)//m
    assert k*m==p*y*y+4*G and k*h==1+d*y*y and 4*G*d-p==k
    if not (0<k<p): continue
    x=(p+k)//4; assert x==G*d and k%4==3
    C=x/k
    s=math.gcd(y,S(G)); W2=y//s
    W1=y//math.gcd(y,G*S(d//4)) if d%4==0 else 10**9
    W=min(W1,W2)
    cond=16*C*C*G*G*W**4*y**4+4*G*G*W*W<k
    best,mins=mindebt(p,k,y)
    stats['tot']+=1
    if cond:
        stats['held']+=1
        if best==W: stats['ok']+=1
        else: stats['bad']+=1; print('BAD',p,k,G,d,y,W1,W2,best,mins[:3])
        if W1<W2: stats['W1']+=1
        if W2<y: stats['W2lt']+=1
        if W==W2 and any(cr==x for (_,_,_,cr) in mins): stats['fullcred']+=1
    else:
        stats['viol']+=1
        if best!=W: stats['violdiff']+=1
print(stats)
```

### chain.py
```python
# Toy replay of PUSH §2 prefix (k0,k1) and MESH-type k2 lock, with brute-force unrestricted minima.
import random, math, sys
from sympy import isprime, divisors, factorint
from sympy.ntheory.modular import crt
random.seed(int(sys.argv[1]))
from lemma_core import mindebt, S
HARD=[1,121,169,289,361,529]
res=dict(n=0,k0_cond=0,k0_ok=0,k1_cond=0,k1_ok=0,k2_cond=0,k2_ok=0,k0_any=0,k1_any=0,k2_any=0,es9=0,es9ok=0,mism_uncond=[])
tries=0
while res['n']<120 and tries<20000:
    tries+=1
    m=random.randrange(31,700,20)          # m = 11 mod 20, m>=31
    Hs=[H for H in range(3,int(math.isqrt(m))+1,10) if H*H<m and math.gcd(H,m)==1]
    if not Hs: continue
    H=random.choice(Hs); G=(m+H*H)//20; assert 20*G==m+H*H
    n=4*H-1
    ts=[t for t in range(11,200) if isprime(t) and t%8==3 and math.gcd(G,(t+1)//4)==1 and math.gcd(t,m*n)==1]
    if not ts: continue
    t=random.choice(ts)
    if math.gcd(n,m)!=1 or math.gcd(n*m*t,840)!=1: continue
    b0=random.randint(2,n-1)
    if math.gcd(b0,n)!=1: continue
    a=random.choice(HARD)
    mods=[840,m,t,n]; rs=[a,(-pow(5,-1,m))%m,(-4*G*G)%t,(-b0*b0*pow(4,-1,n))%n]
    r,M=crt(mods,rs)
    lo=random.choice([10**8,10**9,10**10,10**11])
    p=int(r)+int(M)*(lo//int(M)+random.randint(0,1000))
    cnt=0
    while not isprime(p) and cnt<10**5: p+=int(M); cnt+=1
    if not isprime(p): continue
    assert p%8==1 and (5*p+1)%m==0
    # level k0
    k0=(p+4*G*G)//t; assert k0*t==p+4*G*G and k0%4==3 and 0<k0<p
    x0=(p+k0)//4; assert t*x0==p*(t+1)//4+G*G and math.gcd(G,x0)==1
    c0=(1+16*x0**2*G**2/k0**2+4*G**2<k0) and (64*x0**2*G**4*G**4/k0**2+4*G**4*G**2<k0)
    # level k1 (lemma with h=5,y=H)
    d=(5*p+1)//m; k1=(p*H*H+4*G)//m; assert k1*m==p*H*H+4*G and 5*k1==1+d*H*H and d%4==2
    x1=G*d; assert 4*x1==p+k1 and math.gcd(H,G)==1 and 0<k1<p
    C=x1/k1; c1=16*C*C*G*G*H**8+4*G*G*H*H<k1
    # level k2 (CHARGE §4 type): b root of b^2=-4p mod n, b<n
    b=min(bb for bb in range(1,n) if (bb*bb+4*p)%n==0)
    k2=(p+4*H*H*b*b)//n; assert k2*n==p+4*H*H*b*b and k2%4==3 and 0<k2<p
    x2=(p+k2)//4; assert x2%H==0
    Dg=math.gcd(H*b,x2); W2=H*b//Dg
    R=(H*b)**2
    c2=(1+16*x2**2*W2**2/k2**2+4*R<k2) and (64*x2**2*R**2*W2**4/k2**2+4*R**2*W2**2<k2) and W2>1
    res['n']+=1
    for lab,k,pred,cr,cond in (('k0',k0,G,1,c0),('k1',k1,H,x1,c1),('k2',k2,W2,Dg,c2)):
        best,mins=mindebt(p,k,pred)
        okv=(best==pred) and any(c%cr==0 for (*_,c) in mins)
        if okv: res[lab+'_any']+=1
        if cond:
            res[lab+'_cond']+=1
            if okv: res[lab+'_ok']+=1
            else: print('FAIL',lab,p,m,H,G,t,b,best,pred,mins[:3])
        elif not okv and len(res['mism_uncond'])<5: res['mism_uncond'].append((lab,p,best,pred))
    if p%20==9:
        res['es9']+=1
        e=(p+m)//20; x=5*e; y=e*(5*p+1)//m; z=5*p*y
        from fractions import Fraction as Fr
        if (p+m)%20==0 and Fr(1,x)+Fr(1,y)+Fr(1,z)==Fr(4,p): res['es9ok']+=1
print(res, 'tries',tries)
```

### roots.py
```python
import random, math
from sympy import isprime, sqrt_mod, legendre_symbol as leg, factorint, primerange
random.seed(5)
HARD=[1,121,169,289,361,529]
ok=bad=tcount=tgood=0; dchk=0
for trial in range(300):
    m=random.randrange(11,5000,20)
    # p hard, prime, m | 5p+1
    r=(-pow(5,-1,m))%m if math.gcd(m,5)==1 else None
    a=random.choice(HARD)
    if math.gcd(840,m)!=1: continue
    from sympy.ntheory.modular import crt
    rr,M=crt([840,m],[a,r]); rr=int(rr); M=int(M)
    if math.gcd(840,m)!=1: continue
    p=rr+M*random.randint(10**3,10**5)
    while not isprime(p): p+=M
    D=m*m+100*p
    f=factorint(D); sq=1
    for q,e in f.items():
        if e%2: sq*=q
    assert D%8==5 and D%5 and D%p and sq not in (1,3) and any(q>=7 and e%2 for q,e in f.items()); dchk+=1
    for t in primerange(10**3,3*10**3):
        if t%8!=3 or t%15!=1 or m%t==0: continue
        tcount+=1
        if leg((-p)%t,t)!=1 or leg(D%t,t)!=-1: continue
        tgood+=1
        z=sqrt_mod((-p)%t,t)
        f1=(-m+10*z)%t; f2=(-m-10*z)%t
        qr=[f for f in (f1,f2) if f and leg(f,t)==1]
        if len(qr)!=1: bad+=1; continue
        H0=sqrt_mod(qr[0],t)
        for Hm in (H0,(t-H0)%t):
            # lift to integer H = 3 mod 10, H = Hm mod t
            Hh,_=crt([t,10],[Hm,3]); Hh=int(Hh)
            G=(m+Hh*Hh)//20; assert 20*G==m+Hh*Hh
            if (p+4*G*G)%t==0: ok+=1
            else: bad+=1
print('Dchecks',dchk,'t tested',tcount,'t passing symbols',tgood,'ratio',tgood/tcount,'roots ok',ok,'bad',bad)
```

### resid.py
```python
import numpy as np
N=10**7
Mx=(5*N+1)//6+1
spf=np.zeros(Mx+1,dtype=np.int32)
for i in range(2,int(Mx**.5)+1):
    if spf[i]==0:
        s=spf[i*i::i]; s[s==0]=i
idx=np.nonzero(spf==0)[0]; spf[idx]=idx
isp=np.ones(N+1,dtype=bool); isp[:2]=False
for i in range(2,int(N**.5)+1):
    if isp[i]: isp[i*i::i]=False
HARD={1,121,169,289,361,529}
def allone(n):
    while n>1:
        q=int(spf[n])
        if q%5!=1: return False
        n//=q
    return True
marks=[10**5,10**6,10**7]; out=[]
tot1=res=0;tot=0
ps=np.nonzero(isp)[0]
j=0
for p in ps:
    p=int(p)
    if p%840 in HARD:
        tot+=1
        if p%5==1:
            tot1+=1
            if allone((5*p+1)//6): res+=1
    if j<len(marks) and p>marks[j]-200 and p==int(ps[np.searchsorted(ps,marks[j],side='right')-1]):
        out.append((marks[j],tot,tot1,res,res/tot1)); j+=1
print(out)
```

`chain.py` imports `lemma_core.py` = the `S` and `mindebt` definitions of `lemma.py`, extracted verbatim.
