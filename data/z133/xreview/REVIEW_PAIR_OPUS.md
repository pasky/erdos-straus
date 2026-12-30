# Hostile cross-lab review: `notes/z133/PAIR.md` at `6f78c5f8f` (Opus)

Author: Astra. Reviewer: Claude Opus (side agent z133-rpair). I read the note via `git show 6f78c5f8f:notes/z133/PAIR.md`.
The diff `64dabdfcc..6f78c5f8f` touches only that note: it has no scripts or data. I also read the cited CHARGE §§3–4 and
HUB §2, plus the TAIL §7 and LIT_SCOUT §2 pointers.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error. All the fixes are about precision and form. Triage NULL
is endorsed and STATUS delta: none. The work claims nothing about ES and nothing about payment, and it contains no
CLAIMED proof.

## 1. What was checked, and how

### 1.1 Hand checks, line by line

**§1, setup and (1)–(3).**
* `n_tV_t = mTS = p+Dc²`.
* `n_t ≡ 3 mod 8` (`m ≡ 3 mod 8`, `t ≡ 1 mod 8`), so `B_t` is odd.
* `B_t ≡ D mod D²`, hence `e_t ≡ 1 mod D` (`m ≡ 4D−1 mod D²`, `t ≡ 1 mod D²`, and 4 is invertible).
* `λ | p+4B_t²` because `B_t ≡ b mod λ`.
* `(B_t,(λ+1)/4)=1` because `4B_t ≡ 2` at each such prime, and `(D,(λ+1)/4)=1` follows from `λ ≡ 1 mod D`.
* `e_t` is coprime to M at every prime of M (2, primes ≤1000, λ, `(λ+1)/4`, D).

**Old level.**
* `k₀ ≡ 5·3⁻¹ ≡ 7 mod 8`.
* `λx₀ = p(λ+1)/4 + B_t²` gives `(B_t,x₀)=1`, so the credit is 1 and the debt is `B_t`.

**New level.**
* `4x(t) = n_tV_t + V_t = p + k(t)`.
* `n_t k(t) = p + 4e_t(Dc)²`.
* `x/G = DV_t`. Since `(c, p+Dc²)=1` (c<p), `(Dc,DV_t)=D`, so the credit is `e_tD = B_t` and the debt is c.

**Lock (CHARGE §3).** The parameters are implicit in the note. I reconstructed them:

| level | form | g | U | D_lock | W |
|---|---|---|---|---|---|
| new | `p = n_t k − 4R`, `R = e_t(Dc)²` | `e_t` | `Dc` | `D` | `c` |
| old | `R = B_t²` | 1 | `B_t` | 1 | `B_t` |

* `g | x` holds at the new level because `e_t | B_t`. **The squarefreeness of e_t is used exactly here** (CHARGE §3 needs g squarefree). Nothing else needs it.
* Bounds for the new level: `x/k ≤ B_t`, `R ≤ p^{.15+o(1)}`, `k ≥ V_t ≥ p^{.95−o(1)}`. Both left sides of CHARGE (2) are `≤ p^{.6+o(1)}`, as the note says.
* For the old level, `x₀/k₀ ≈ λ/4` is polylogarithmic.
* `B_t/c > Z²/8 > Z`.
* The k's are distinct within each column.
* The rational identity checks: multiply by `pB_tV_t` to get `p + V_t + Dc² = 4x(t)`.

**§1, exclusive and shared factors, and (4).** Every line holds. `t/(t,u)` is coprime to u because T is squarefree.
`(m,T)=1`. `B_{rt} − rB_t = (1−r)/4` is integral since `r ≡ 1 mod 8`.

**§2.**
* Existence of λ: three independent conditions. One is `(λ/p) = −1`, since `(−p/λ) = −(λ/p)` for `λ ≡ 3 mod 4`.
* The CRT class of m mod M is consistent at primes shared between D, `(λ+1)/4` and the primes ≤1000.
* `M ≪_D L¹⁶`. The T primes give `≫ L⁸⁴/w` candidates.
* `h = ⌊.005J/(110w)⌋` gives `T ≤ Z` and `2^h ≥ exp(.0000315 J/w)`, so the claimed `exp(.00002J/w)` holds.
* `log P = .005L`.
* Squarefreeness:
  * Small primes: the main terms sum to at most `Σ_{j>1000} 1/(j(j−1)) = .001`. Every prime ≤1000 divides M, so only primes `ℓ > 1000` can contribute.
  * Errors: `p^{.001}φ(M)L³/√Y = o(1)`.
  * Large primes: `Yp^{−.001} + p^{.025+o(1)}` against a sample of size `Y/(φ(M)L)`.
  * Markov plus the union bound give total failure `≤ .012 + o(1) < .02`.
* Reciprocity consistency, which the note does not mention but which is harmless: `(−pD/m)=1` with `m ≡ 3 mod 4` and
  `m ≡ −1 mod D` forces `(m/p) = −1`. This is absorbed by q mod p, which is free under the sign projection.

**§3.**
* The CRT decomposition of `e(iz/W)` gives the factor at `r | P` as `cos(2π i a_r q⁻¹/r)` with
  `a_r = s_r(R(P/r)A²T)⁻¹ mod r`, which does not depend on q.
* Second moment over the units: `(r−2)/(2(r−1))`.
* At most `.04J/(20w) = o(J)` primes of P divide i.
* Mean `≤ exp(−.3466J)`. Markov at `exp(−.1J)` plus a union over `exp(.04J)` frequencies gives a failure probability of `exp(−.2066J)`.
* Erdős–Turán gives `O(exp(−.04J))`. The window `Z⁻²/(RAT) ≥ Z⁻⁵ = exp(−.025J)` dominates.
* The GRH transfer is sound: the error is a per-class **relative** error `φ(MP)L³/√Y = p^{−.0175+o(1)}`, and the
  coefficient is nonnegative, so the mean transfers multiplicatively. The distinct sign vectors give distinct c < W.
* `(R,W)=1`: P avoids R, `q > Y > Z ≥ R`, and A and T are coprime to R.

**§4.**
* With a common c, `r | n₁, V₂` implies `r | d₁−d₂`. In the fixed-e case, `r | n₂` as well.
* In the D-case, `S ≡ 0 mod 4` because `p + Dc² ≡ 0 mod 4` and `mT` is odd.
* `2mT ≤ 2mZ < DZ⁻⁴m²` holds.

### 1.2 Replay

Appendix A of this file (sympy, under 10 s; save it as `toy.py` and run `ulimit -v 2000000; timeout 90 uv run --offline --no-project --with sympy python toy.py`). It is a reverse-CRT construction: λ, b, the M-class, T, A, P,
q and c in `(m/Z², 2m/Z²)` are chosen first, then p is a hard-class prime satisfying `p ≡ −Dc² mod W` and
`p ≡ −4b² mod λ`. There are two instances:
* `D=3`, `λ=43`, M=170280, a two-prime bank, `p ≈ 10²⁶⁰`: 4 branches;
* `D=1`, `λ=11`, a three-prime bank, `p ≈ 10³⁰⁰`: 8 branches.

All asserts pass for every t:
* every identity, gcd and congruence of §1, including the rational identity;
* `e_t ≡ 1 mod D` and `(e_t, M) = 1`;
* both CHARGE §3 (2) inequalities at both levels;
* the exclusive and shared table for all ordered pairs, and (4) for all nested pairs.

All `e_t` were squarefree. `B_t/c` ranged from 2.25 to 1.5·10¹⁰.

### 1.3 Not checked

* The §§2–3 sampling numerically. The toy p is reverse-engineered, and the root-density window `2^J/P` is unreachable at toy scale. The analytic part was checked at exponent level only.
* The GRH and Erdős–Turán inputs themselves, and the external Lean check. The GRH label follows the campaign convention.
* A brute-force minimum debt. The lock relies on CHARGE §3, which has had five prior reviews; at toy sizes (2) is unreachable by brute force.
* Priority.
* The HUB §5 and TAIL §7 comparisons beyond their statements.

## 2. Critique: substance and significance

1. **The "exclusive" factor is automatic.** Once a single `mT | p + Dc²` is in hand, every branch is a factorization of
   the one integer `N = p + Dc²`. Hence any factor of `n_t` that is absent from `n_u` lies in `V_u`. §4 concedes this
   ("why (4) works"), but §0 sells the exclusivity as the result. The genuine new content is the following:
   * one root c serves all `2^h` branches;
   * the root lies in a short window and in a prescribed progression mod R;
   * with the `M`-class and the squarefreeness of `e_t` it gives simultaneous CHARGE locks.

   This is a careful but routine adaptation of CHARGE §4 and DEFECT §3, sampling q uniformly instead of with smooth
   weights. NULL is the right triage.
2. **No descent value is shown.** The new debt `c ≈ m/Z²` is still `p^{.05−o(1)}`. The landing coefficient `e_t` is
   large (`p^{.05}`), so the small-coefficient HUB §5 and TAIL §7 regimes are excluded, as the Scope says. The branches
   do not iterate.
3. **Scale.** `h ≥ 1` needs `J ≥ 22000w`. The note states this, which is good.

## 3. Required fixes, by location

1. **§0 Result.** Replace "many strict drops to a **single** unrestricted minimum" with "many strict drops, at pairwise
   distinct levels k(t), all to the same exact minimum debt c". "Single minimum" reads as one level. Also say that the
   exclusive and shared factors are automatic once one integer `p + Dc²` carries `mAT·A`, and that the content is the
   existence of such a c in the window with both locks.
2. **§1, "more than 90% … good t".** Define "good" explicitly: `e_t` is squarefree. All other assertions in (2)–(4)
   hold for **every** `t | T`. Squarefreeness is used only as CHARGE §3's `g` at the new level.
3. **§1, (2), "(credit, minimum debt) notation".** Say "credit of the exhibited minimizer", as CHARGE §4 does. By
   CHARGE §3, every new minimizer has credit `bB_t` with `b | D`, so it is unique only for `D = 1`. The old minimizer is
   unique.
4. **§1, the CHARGE §3 paragraph.** State the instantiation from the table in §1.1. "Gu²" there is R.
5. **§3, GRH transfer sentence.** Quantify the per-class relative error as `p^{−.0175+o(1)}`, and say that it is
   per-class relative, so the nonnegative mean transfers by a factor `1 + o(1)`.
6. **(Optional) §2.** Add a clause on the reciprocity constraint: `(m/p) = −1` is forced and is met by q mod p.
7. **§0 Review line.** Record this review and its Appendix A toy.

**Triage:** NULL (pointwise partial transfer), endorsed. **STATUS delta:** none. **FRONTIER:** at most a merge into the
existing CHARGE and HUB partial-transfer line in §6, with the root cause "factoring one integer `p + Dc²`; the
exclusivity is tautological; no descent".

## Appendix A: replay script

```python
# Opus review toy for notes/z133/PAIR.md (6f78c5f8f). Reverse-CRT construction: choose lambda,b,M-class,T,A,P,q,c
# with c in (m/Zsq,2m/Zsq), then a hard prime p = -Dc^2 mod W, -4b^2 mod lambda. Checks every §1 identity, gcd,
# congruence, CHARGE §3 (2) at both levels, the exclusive/shared factor table and (4). Does NOT test §§2-3 sampling.
# Run: ulimit -v 2000000; timeout 90 uv run --offline --no-project --with sympy python data/z133/xreview/pair_opus_toy.py
import math, itertools, random
from fractions import Fraction as F
from sympy import isprime, nextprime, sqrt_mod, factorint, divisors, primerange, jacobi_symbol
from sympy.ntheory.modular import crt
random.seed(7)
HARD=(1,121,169,289,361,529)
def build(D,lam,small,Tn,Pstart,Pn,Astart,Zsq,psize,R=7,v=3):
    assert isprime(lam) and lam%8==3 and lam%D==1%D and math.gcd(D,(lam+1)//4)==1
    rad=math.prod(factorint((lam+1)//4))
    M=8*D*D*lam*rad
    for r in primerange(3,small+1):
        if M%r: M*=r
    b=random.choice([x for x in range(1,lam) if (4*x-1)%lam])
    mods=[8,D*D,lam];res=[3,(4*D-1)%(D*D),(4*b-1)%lam]
    for r in factorint(M):
        if r in (2,lam) or D%r==0: continue
        mods.append(r);res.append(1)
    mods,res=zip(*[(a,b_) for a,b_ in zip(mods,res) if a>1])
    mcls,MM=crt(list(mods),list(res)); assert MM==M; mcls=int(mcls)
    Tl=[];x=1
    while len(Tl)<Tn:
        x+=M
        if isprime(x) and x%R and (D==1 or x%D): Tl.append(x)
    T=math.prod(Tl)
    A=nextprime(Astart)
    while M%A==0 or T%A==0 or A==R: A=nextprime(A)
    Pl=[];x=nextprime(Pstart)
    while len(Pl)<Pn:
        if (M*A*T*R)%x: Pl.append(x)
        x=nextprime(x)
    P=math.prod(Pl)
    qcls=mcls*pow(P*A,-1,M)%M
    q=qcls+M*(max(Pstart,10**3)//M+1)
    while not isprime(q) or (A*T*P*R)%q==0: q+=M
    m=P*A*q; W=m*A*T
    # choose c in (m/Zsq,2m/Zsq), c≡v mod R, coprime to W, D, lam, 840
    for c in range(m//Zsq+1,2*m//Zsq):
        if c%R==v and math.gcd(c,W*D*lam*210)==1: break
    else: raise Exception("no c")
    # p ≡ -Dc^2 mod W, p ≡ -4b^2 mod lam, p ≡ hard mod 840
    for _ in range(10**6):
        h=random.choice(HARD)
        p0,mod=crt([W,lam,840],[(-D*c*c)%W,(-4*b*b)%lam,h]); p0=int(p0);mod=int(mod)
        p=p0+mod*random.randrange(psize//mod,2*psize//mod)
        if isprime(p): break
    return dict(p=p,D=D,lam=lam,M=M,b=b,T=T,Tl=Tl,A=A,P=Pl,q=q,m=m,c=c,Zsq=Zsq,R=R,v=v)
def check(s,brute=False):
    p,D,lam,M,T,A,m,c=(s[k] for k in "p D lam M T A m c".split())
    assert isprime(p) and p%840 in HARD and jacobi_symbol(-p%lam,lam)==1
    for r in factorint(m*A*T): assert jacobi_symbol((-p*D)%r,r)==1
    N=p+D*c*c; assert N%(m*T*A)==0; S=N//(m*T); assert S%A==0 and math.gcd(c,N)==1
    rows=[]
    for t in divisors(T):
        n=m*t; B=(n+1)//4; e=B//D
        assert n%4==3 and B%D==0 and B%2 and e%D==1%D and math.gcd(B,(lam+1)//4)==1 and (p+4*B*B)%lam==0 and math.gcd(e,M)==1
        sf=all(x==1 for x in factorint(e).values())
        V=(T//t)*S; k0=(p+4*B*B)//lam; x0=(p+k0)//4; k=V+D*c*c; x=B*V
        assert k0%4==3 and k%4==3 and 0<k0<p and 0<k<p and 4*x==p+k and 4*x0==p+k0
        assert lam*x0==p*(lam+1)//4+B*B and math.gcd(B,x0)==1 and n*k==p+4*e*(D*c)**2 and math.gcd(D*c,x//e)==D
        assert F(4,p)==F(1,B*V)+F(1,p*B)+F(c*c,p*e*V)
        def ch2(k,x,R,Wd): return (k*k+16*x*x*Wd*Wd+4*R*k*k<k**3) and (64*x*x*R*R*Wd**4+4*R*R*Wd*Wd*k*k<k**3)
        rows.append(dict(t=t,sf=sf,lock_old=ch2(k0,x0,B*B,B),lock_new=ch2(k,x,e*(D*c)**2,c),B_over_c=B/c))
        if brute and max(c,B)<=3000:
            for (kk,xx,Wd,lab) in ((k,x,c,'new'),(k0,x0,B,'old')):
                bad=None
                for G in divisors(xx):
                    for d in divisors(xx//G):
                        for h in range(1,Wd):
                            u=d*h
                            if (1+4*G*u*u)%kk==0 or (p+4*G*u*u)%kk==0: bad=(G,u);break
                        if bad:break
                    if bad:break
                # also confirm claimed lift attains Wd
                rows[-1]['brute_'+lab]=('smaller debt found',bad) if bad else 'min=%d confirmed'%Wd
    ds=divisors(T)
    for t in ds:
        for u in ds:
            ex=t//math.gcd(t,u); Vt=(T//t)*S; Vu=(T//u)*S
            assert math.gcd(m*t,Vu)%ex==0 and math.gcd(ex,m*u)==1 and math.gcd(math.gcd(m*t,m*u),math.gcd(Vt,Vu))%A==0 and (Vt-Vu)%S==0
            if u%t==0 and u!=t:
                r=u//t; Bt=(m*t+1)//4;Bu=(m*u+1)//4
                assert Vt==r*Vu and m*u==r*m*t and 4*(Bt*Vt-Bu*Vu)==(r-1)*Vu and Bu-r*Bt==(1-r)//4
    return rows
if __name__=="__main__":
    s=build(D=3,lam=43,small=5,Tn=2,Pstart=200,Pn=2,Astart=100,Zsq=100,psize=10**260)
    print({k:s[k] for k in s if k!='p'},"digits(p)",len(str(s['p'])))
    for r in check(s): print(r)
    s=build(D=1,lam=11,small=3,Tn=3,Pstart=50,Pn=2,Astart=30,Zsq=9,psize=10**300)
    print({k:s[k] for k in s if k!='p'},"digits(p)",len(str(s['p'])))
    for r in check(s): print(r)
```
