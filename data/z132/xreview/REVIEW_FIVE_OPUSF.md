# Hostile review F of z132 FIVE §5 at `df7bb0aa9` (Opus, cross-lab on Astra work)

Reviewed: `git show df7bb0aa9:notes/z132/FIVE.md` (whole note, focus on the new §5 and the §0 changes),
`git diff 19688fb61..df7bb0aa9` (touches only `notes/z132/FIVE.md`; no scripts or data in the diff), ISLAND at
`0cb4014ca`, PUSH §§1, 5–6 at `1a8d3708c`, TRYHARD §2 NF1. Reviewer: Opus, single pass, scratch in a `mktemp -d` dir.

**Verdict: ACCEPT-WITH-FIXES (minor: statement hygiene, scope and notation; no mathematical error found).**
**Triage: NULL agreed. STATUS delta none agreed.** No CLAIMED proof of ES, no major flaw. The ES content is a
*planted* exit: (4) is a parametric identity on the H-family (3). §5 says nothing about primes outside that family.

## 1. What §5 actually proves (restated so I could check it)

Take the §3 family (3) with `5p+1=6·Z·W₀·m`, `d=6ZW₀`, `U=3ZU₀`. Z is a fixed product of 2j primes `≡11 mod 20`,
and its largest prime h* satisfies `h*>(3Z/h*)²`. Conditional on H, for infinitely many a:
(i) the only active shift `bp+c`, `bc≤J`, is `5p+1`;
(ii) the big lock at k has minimum `y≍p^{1/6}`, and its denominator 5px is retained by the debt-one lift at
    `e=(M+1)/5`, which has gcd U;
(iii) for every `h|Z`, `h≡11 (20)`, and every `q|Z/h` with `3q<√h`, the ISLAND vertex `(G_h d_h, 5pG_h d_h, 5pG_h/9q²)`
    is isolated and has exact minimum 3q.
At h* all 2^{2j−1} debts 3q divide `d_h*`, and every 3q divides U. So the decreasing chain (all 3q at h*) → (4) is
a whole-debt credit chain. The links are credit divisibilities, not shared denominators. The note says this itself.

## 2. Line-by-line checks (hand unless marked)

**Shared d / transfers.** `d_h=(5p+1)/h=6(Z/h)W₀m`. Since `q|Z/h` we get `3q|d_h`. Then `U=3ZU₀` gives `3q|U`. The
(4) lift is `F=5s, A=U, V=(d−z)/5`, with `A+V=ed` (from `5U=Md+z`), `FAV=G(d−z)=x′` and `u=A`. Its gcd is
`(U,UV)=U` and its credit is 5sU, so every 3q is credited, and also divides the gcd. Second denominator
`pFAd=5px` ✓. There are 2^{2j−1} debts at h*, so there are 2^{2j−1}−1 moves among them plus one into (4). That
makes "2^{2j−1} strict moves" correct, counting the final move.

**Isolation vs ISLAND `0cb4014ca` §1 hypotheses.** For `m=h`, `y=3q`:
- `h≡11 (20)` holds, because h is an odd number of primes `≡11 (20)` and Z≡1 (20).
- `y²=9q²≡9 (20)`, since `q≡1,11 (20)`.
- `1<3q<√h` and `(3q,h)=1` hold.
- `p≡1 (8)` holds because 840|N.
- (2) at `U=p^{.24}` is `h⁵p^{.96}≤9q²p/10⁴`, true eventually for fixed h.
- ISLAND §3 needs `(m,5pG)=1`. It holds because `(h,3q)=1`. Composite h is allowed: ISLAND does not need m prime.
- `(G_h,3q)=1`, since a common prime would divide h.

Levels `k_h=(1+9q²d_h)/5` are distinct, since equal `q²/h` and squarefree h force `(h,q)=(h′,q′)` ✓. They are
`≍p`, above `k≍p^{2/3}` and `e≍p^{1/3}` ✓. The big-m vertex (debt `y≍p^{1/6}<p^{.24}`) lies in the same bounded
graph and is adjacent to (4) through 5px. This is consistent with ISLAND, since its (2) fails for `m≍p^{2/3}`.
ISLAND itself has two Opus reviews (`REVIEW_ISLAND_OPUS{,B}.md`, ACCEPT-WITH-FIXES, wording only). I did **not**
re-prove ISLAND §§2–3. I only matched the hypotheses.

**Activation residual / (8).**
- `b+c≤J+1≤2J` divides N, so `(bp+c)/(b+c)` is integral.
- Every prime `ℓ≤2J` is positive: `4ℓ|N` (ℓ odd) and 8|N.
- The cofactor prime is positive by multiplicativity of `(·/p)`.
- Nonprimitive multiples use `t≤√J`.

NF1 exclusion: `p≡1 (4bc)`, so the Type I class `−p` coincides with −1. For `f≡−1 (4bc)`, Jacobi reciprocity gives
`(ℓ/f)=+1` for odd `ℓ|bc`, and `(2/f)=1` because `f≡7 (8)`. So `(p/f)=(−bc/f)=−1`, which needs a negative prime
factor. That is impossible except at (5,1). There, `f≡−1 (20)` is 4 mod 5, but `5p+1=6·(1 mod 5 primes)` has
divisors only in 1,2,3 mod 5 ✓. The multiple-of-(5,1) argument is right but unnecessary, since NF1 is coprime
by definition.

**Irreducibility of (8).**
- The cubic constant is `c′=5c/b−1`: checked symbolically (sympy).
- `c′≠0` iff `(b,c)≠(5,1)`, and `|c′|≤5J`.
- Endpoint bounds at radius 1/(2J) need roughly `Q>10J²`, while `Q=4sz²>4000J³` ✓. Sign changes hold at all three
  centres.
- Rational roots have denominator dividing `b≤J`. Any non-integer such rational is ≥1/J from the integers, so only
  the centres are candidates.
- The centre values are `c′RQ`, `Q+1+c′RQ` (nonzero since `RQ/J>Q+1`) and `(5c/b)RQ−1` ✓.
- The field is totally real with a negative root, so `f(y²)` is irreducible ✓.

W₀ (`y²+P`) and U₀ (both roots negative, ±1 not roots) ✓. The listed polynomials are pairwise distinct (degrees,
and the ratio b:c) ✓, but the note does not say so.

**Local preparation (one change at 3; Z primes).**
- At 3 the bracket is ≡−1 mod 3. Symbolically, bracket+1 = `144v²−936v+444` ✓.
- `F′≡−1`, so the root is simple ✓.
- `v₃(M)=v₃(d)=1`, `5U≡3 mod 9` ✓.
- At `r|Z`, precision r² gives `d≡5U≡r (r²)`, `y≡1 (r²)`, `m≡−1`, `p≡−1/5`, and the (8) values
  `(5c−b)/(5(b+c))` are units for `r>5J` ✓.
- Z≡1 (20), so `W₀≡W (20)` ✓.

**Modified direct-min proof (the "3Z in coefficients").**
- `x=sUd=18sZ²W₀U₀`.
- The constant of (7) becomes `(6Z)^{b−f}(3Z)^{c−g}`, and the variable exponents are unchanged ✓.
- In `Q[D]/(DH+1)`, only `D⁰U⁰` is rational and only `D^{−1}=−H` is a rational multiple of H. Exhaustive check
  over `i∈[−3,2], j∈[−2,2]` at four (s,z) ✓.
- The constant case is always negative ✓.
- H-cases are exactly II `b=1` (multiplier `6Zv₀/a₀`, valuations ≥−1, hence no square <1) and I `g=1` (multiplier
  `v₀/(12sZa₀)`, `v₂<0`). I enumerated all `a₀v₀|18sZ²` with stand-in primes: no positive constant, the H-cases
  are exactly those two, and no admissible `h<y` ✓.
- `(G,y)=1` holds by `y≡1 (3Z)`, `s|y−1`, and also `U₀>y`. The note omits that last point.

## 3. Independent replays (scratch dir, `uv`, `ulimit -v 2000000`, each <90 s, 1 process)

1. **sympy identities:**
   - (4);
   - `4G(d−z)−p=e`;
   - A+V=ed, FAV=x′, pFAd=5px;
   - `k=(1+dY)/5` and `k|p+4G(dy)²` as an integral quotient;
   - Rd, 5R²U, Qm, 5RQp;
   - the (8) cubic constant;
   - §1 (2) at `L=5,B=5sz,J=20sz²`, with `d(25G−B)/M=5sd²` and the factorization identity.

   All true.
2. **Local preparation at J=5, j=1.**
   - Parameters: N=5040, D_*=64, primes ≤100 prepared, Z=131·154571 (154571>(3·131)²), s a 135-digit prime,
     z by CRT.
   - On 300 consecutive a in the progression (p ≈ 1746 digits): p≡1 (5040), `5p+1=md`, `6Z|d`, `3Z|U`, m, W₀≡11
     (20), e integral ≡3 (4), `y≡1 (3Z)`, `s|y−1`, `(G,y)=1`.
   - Also: all of p, m, W₀, U₀ and (8) are integral and prime to every prepared prime and to Z; `(p/r)=−1` at r|Z.
   - The three ISLAND vertices (131,1), (h*,1), (h*,131) have distinct direct levels `<p`, `≡3 (4)`. Each II lift
     congruence holds, `3q|d_h` and `3q|U`. (4) holds exactly with its e-lift.
   - 0 failures.
3. **Field and lock enumeration**, as in §2.

**Not checked:**
- H itself, and any actual prime instance (sizes ≫ brute force).
- Brute-force minima or isolation at any family member.
- ISLAND §§2–3 proofs (taken from its two reviews).
- FIVE §§1–4 in full: only the parts §5 modifies, plus the (2)/(3)/(4) identities.
- The §4 ℓ/2+O(1) nonsquare-class count in detail (it is standard).

## 4. Required fixes (by location)

1. **§5 Theorem, Z hypothesis.** "all greater than max(J,11)" is weaker than what the proof uses. The proof needs
   r>5J, r not dividing N, r beyond the prepared primes (>max(100,D_*)), and the largest prime >(3·rest)². State
   these in the Theorem.
2. **§0 Extension, "for any fixed count".** The count is exactly 2^{2j−1}. Write "at least any prescribed number
   (namely 2^{2j−1})". Also say that only q=1 gives debt **three**; the other isolated starts at h* have debts 3q>3.
3. **§5 item 3, "2^(2j−1) strict moves".** Say that the count is 2^{2j−1}−1 moves among the 3q plus the move into
   (4).
4. **§0 Scope.** Add a §5 sentence covering four points:
   - isolation is ISLAND's unit-slot sense up to debt p^{.24};
   - the links are credit and gcd divisibilities planted by putting 3Z into U, not a mechanism;
   - the counts stay fixed as p→∞;
   - nothing is claimed off the H-family.
5. **§0 Label.** Mention that ISLAND has two Opus ACCEPT-WITH-FIXES reviews. Also update `Review:` after this
   pass.
6. **Notation.**
   - J (price ceiling) clashes with J of §1 (2).
   - U (here (Md+z)/5) clashes with ISLAND's debt bound U.
   - m is reused as h in item 3.
   - Rename or flag these.
7. **Changing §3.** State that the polynomials of the list are pairwise distinct (needed for H).
8. **Changing §4.** Add `U₀>y` to the `(G,y)=1` sentence. Optionally say why `a₀v₀|18sZ²` exhausts the
   factorizations (W₀, U₀, s, Z are distinct primes for large a).

Optional: ship a small replay script for the §5 local preparation. The diff adds none, and the integer checks
above are cheap.

## 5. Debate points (no fix required)

- Is §5 interesting beyond §§1–4? It shows that ISLAND isolation is no obstacle to a long credit chain ending in a
  payment. That is the converse caveat ISLAND §4 already records for PUSH's separate exit. The new ingredient is
  that the exit's gcd U absorbs all debts. This is engineered locally (`v_r(U)=1`, `3|U`), so NULL is right, not
  BARRIER or METHOD-CX.
- "Simultaneous debt links": credit divisibility for every (h,q) holds at once. Chains between different h are
  **not** claimed: `q|Z/h` need not divide `d_{h′}`. The note correctly restricts to h*.

## Appendix: replay scripts (verbatim, from the scratch dir)

### sym.py
```python
from sympy import *
s,z,a,Yv=symbols('s z a Y')
M=a*(1+a*s*z); y=1+2*a*s*z; Y=y**2; d=M+4*s*z**2; U=(M*d+z)/5; G=s*U; m=20*G-Y; p=(m*d-1)/5
e=(M+1)/5; x=G*d
print("Y=1+4Msz:", expand(Y-(1+4*M*s*z))==0)
# (4)
print("(4):", simplify(4/p - (1/(G*(d-z)) + 1/(5*p*x) + 1/(p*s*d*(d-z))))==0)
print("4G(d-z)-p=e:", expand(4*G*(d-z)-p-e)==0)
F=5*s; A=U; V=(d-z)/5
print("A+V=ed:", expand(A+V-e*d)==0, " FAV=x':", expand(F*A*V-G*(d-z))==0, " pFAd=5px:", expand(p*F*A*d-5*p*x)==0)
# full-credit lift at k: k=4x-p=(1+dY)/5, II lift F=G,u=dy: k | p+4G d^2 y^2 ?
k=4*x-p
print("k=(1+dY)/5:", expand(k-(1+d*Y)/5)==0, " (p+4G(dy)^2)/k = 5d*..:", factor(expand(p+4*G*d**2*Y)) , )
print("  p+4G d^2 Y - k*(m*?):", simplify((p+4*G*d**2*Y)/k))
# Y-forms
R=4*s*z; Q=R*z; P=R*Q-1; T=(R-1)*Q-2
print("Rd=Y+P:", expand(R*d-(Y+P))==0)
print("5R^2U:", expand(5*R**2*U-(Y**2+(R*Q-2)*Y+1))==0)
print("Qm:", expand(Q*m-(Y**2+T*Y+1))==0)
print("5RQp:", expand(5*R*Q*p-((Y+P)*(Y**2+T*Y+1)-R*Q))==0)
b,c=symbols('b c')
cp=5*c/b-1
print("(bp+c) cubic const:", simplify(b*p+c - b/(5*R*Q)*((Y+P)*(Y**2+T*Y+1)+cp*R*Q))==0)
print("P-T=Q+1:", expand(P-T-(Q+1))==0)
# §1 criterion check with L=5,B=5sz,J=20sz^2
L=5; B=5*s*z; Jc=20*s*z**2
print("L=5Y-4MB:", expand(L-(5*Y-4*M*B))==0, " J=dL-5M:", expand(Jc-(d*L-5*M))==0,
      " 5GJ=B(dY-M):", expand(5*G*Jc-B*(d*Y-M))==0)
print(" M | d(25G-B): quotient", factor(simplify(d*(25*G-B)/M)))
print(" J(5GL-YB)=(2MB)^2:", expand(Jc*(5*G*L-Y*B)-(2*M*B)**2)==0)
# 3-adic local: s=1,z=3,d=6v
v=symbols('v')
br=4*1*((6*v-4*9)*(6*v-3)+3)-1
print("3-adic bracket mod 3:", Poly(expand(br+1),v).as_expr(), )
```

### local.py
```python
# Replay FIVE §5 local preparation at J=5, j=1 and check the integer consequences on a progression.
from sympy import isprime, primerange, nextprime
from sympy.ntheory.modular import crt
from math import gcd, isqrt
import itertools, sys
J=5
pairs=[(b,c) for b in range(1,J+1) for c in range(1,J+1) if b*c<=J and gcd(b,c)==1 and (b,c)!=(5,1)]
from math import lcm
N=lcm(840,*range(1,2*J+1),*[4*b*c for b in range(1,J+1) for c in range(1,J+1) if b*c<=J])
Dstar=6+4+2+4+6*len(pairs)
print("N",N,"pairs",len(pairs),"D*",Dstar)
prep=list(primerange(2,max(100,Dstar)+1))
# Z: r1 smallest prime 11 mod 20 >max(100,D*,5J), r2 > (3 r1)^2
r1=next(q for q in primerange(max(101,Dstar+1,5*J+1),10**4) if q%20==11)
r2=next(q for q in primerange((3*r1)**2+1,10**7) if q%20==11)
Z=r1*r2; print("Z",r1,r2,Z, Z%20)
E={2:14,3:9,5:7}
def inv(x,mod): return pow(x,-1,mod)
smod={};zmod={}
for l in prep:
    e=E.get(l,3); mod=l**e
    if l==2:
        # s(3-4s)=1, odd root
        ss=[t for t in range(1,mod,2) if (t*(3-4*t)-1)%mod==0]; smod[l]=(ss[0],mod); zmod[l]=(1,mod)
    elif l==3:
        smod[l]=(1,mod); zmod[l]=(3,mod)
    elif l==5:
        ss=[t for t in range(mod) if (2*t*(31-20*t)-1)%mod==0 and t%5==3]; smod[l]=(ss[0],mod); zmod[l]=(1,mod)
    else:
        smod[l]=(inv(72,mod),mod); zmod[l]=(0,mod)
for r in (r1,r2):
    smod[r]=(1,r*r); zmod[r]=(r,r*r)
mods=[v[1] for v in smod.values()]; S=1
for q in mods: S*=q
s0=int(crt(mods,[v[0] for v in smod.values()])[0]); z0=int(crt(mods,[v[0] for v in zmod.values()])[0])
s=s0
while not (isprime(s) and s>max(r2,1000*J**3)): s+=S
z=z0 if z0>0 else z0+S
print("s digits",len(str(s)),"z digits",len(str(z)))
# local a
amod={}
for l in prep:
    e=E.get(l,3); mod=l**e
    if l in (2,3,5):
        # y^2 = 1+4 s z M with d target: 2: d=2 ; 3: d=6v solving v*m=1 ; 5: d=6
        big=l**(e+4)
        if l==3:
            # Hensel v
            vv=[t for t in range(big) if t%3 and (t*(4*s*((6*t-4*s*z*z)*(6*t-z)+z)-1)-1)%big==0]
            dt=6*vv[0]
        else: dt={2:2,5:6}[l]
        Mt=dt-4*s*z*z
        Yt=(1+4*s*z*Mt)%big
        cls={2:lambda t:t%2==1, 3:lambda t:t%3==1, 5:lambda t:True}[l]
        ys=[t for t in range(big) if (t*t-Yt)%big==0 and cls(t)]
        # a=(y-1)/(2sz) ; need divisibility
        ok=None
        for yy in ys:
            num=yy-1; den=2*s*z
            g=0
            while num%l==0 and den%l==0: num//=l; den//=l
            if den%l: ok=(num*inv(den,mod))%mod; break
        amod[l]=(ok,mod)
    else:
        amod[l]=(6,mod)
for r in (r1,r2): amod[r]=(r,r*r)
am=[v[1] for v in amod.values()]; A=1
for q in am: A*=q
a0=int(crt(am,[v[0] for v in amod.values()])[0])
bad=0; checked=0
for t in range(1,301):
    a=a0+t*A
    M=a*(1+a*s*z); y=1+2*a*s*z; Y=y*y; d=M+4*s*z*z
    assert (M*d+z)%5==0; U=(M*d+z)//5; G=s*U; m=20*G-Y; assert (m*d-1)%5==0; p=(m*d-1)//5
    conds=[]
    conds.append(p%N==1)
    conds.append(5*p+1==m*d)
    conds.append(d%(6*Z)==0); W0=d//(6*Z)
    conds.append(U%(3*Z)==0); U0=U//(3*Z)
    conds.append(m%20==11 and W0%20==11)
    conds.append((M+1)%5==0 and ((M+1)//5)%4==3)
    conds.append(y%(3*Z)==1 and (y-1)%s==0 and gcd(G,y)==1)
    vals=[p,m,W0,U0]
    for (b,c) in pairs:
        conds.append((b*p+c)%(b+c)==0); vals.append((b*p+c)//(b+c))
    P0=1
    for l in prep+[r1,r2]: P0*=l
    conds.append(all(gcd(v,P0)==1 for v in vals))
    # residual branch: prime factors of (5p+1)/6 are Z,W0,m — check symbols claims cheaply: p mod r
    conds.append(all((5*p+1)%r==0 and pow(p%r,(r-1)//2,r)==r-1 for r in (r1,r2)))
    # h-levels and links
    hs=[r1,r2,Z//1] # odd-count divisors of Z: r1, r2 (Z has 2 primes) ; Z itself has even count -> excluded
    hs=[r1,r2]
    links=[]
    for h in hs:
        for q in [1,Z//h]:
            if 3*q*3*q>=h: continue
            yh=3*q; dh=(5*p+1)//h; Gh=(h+yh*yh)//20; assert (h+yh*yh)%20==0
            kh=(1+dh*yh*yh); assert kh%5==0; kh//=5
            xh=Gh*dh
            conds.append(kh==4*xh-p and kh%4==3 and 0<kh<p)
            conds.append((p+4*Gh*(dh*yh)**2)%kh==0)   # II lift F=G,u=d y
            conds.append(dh%yh==0 and U%yh==0)
            links.append((h,q,kh))
    conds.append(len(set(k for _,_,k in links))==len(links))
    # (4) and the e-lift
    e=(M+1)//5; xp=G*(d-z)
    conds.append(4*xp-p==e and (p+4*5*s*U*U)%e==0 and gcd(U,xp//(5*s))==U)
    from fractions import Fraction as Fr
    conds.append(Fr(4,p)==Fr(1,xp)+Fr(1,5*p*G*d)+Fr(1,p*s*d*(d-z)))
    checked+=1
    if not all(conds): bad+=1; print("FAIL t",t,[i for i,c in enumerate(conds) if not c]); break
print("checked",checked,"bad",bad,"links",[(h,q) for h,q,_ in links],"p digits",len(str(p)))
```

### field.py
```python
# In Q[D]/(D*H(D)+1), H=1+R(D-Q): find all D^i U^j, |i|,|j|<=2, that are rational or rational multiples of H.
from fractions import Fraction as Fr
import random
def test(s,z):
    R=4*s*z; Q=R*z
    # D^2*R + D*(1-RQ) + 1 = 0  -> D^2 = -( (1-RQ) D + 1)/R
    c1=Fr(-(1-R*Q),R); c0=Fr(-1,R)   # D^2 = c1*D + c0
    def mul(x,y):
        a,b=x; c,d=y   # a+bD
        return (a*c+b*d*c0, a*d+b*c+b*d*c1)
    def inv(x):
        a,b=x  # conj via norm: (a+bD)(a+bD') ; D+D'=c1, DD'=-c0
        n=a*a+a*b*c1-b*b*c0
        return ((a+b*c1)/n, -b/n)
    def pw(x,k):
        r=(Fr(1),Fr(0))
        if k<0: x=inv(x); k=-k
        for _ in range(k): r=mul(r,x)
        return r
    Dv=(Fr(0),Fr(1)); Uv=(Fr(Q-1,5*R),Fr(-1,5*R)); H=(Fr(1-R*Q),Fr(R))
    out=[]
    for i in range(-3,3):
        for j in range(-2,3):
            a,b=mul(pw(Dv,i),pw(Uv,j))
            if b==0: out.append((i,j,'const'))
            elif a*H[1]==b*H[0]: out.append((i,j,'H*'+str(b/H[1])))
    return out
for s,z in [(101,1),(103,3),(1009,7),(10007,13)]:
    print(s,z,test(s,z))
```

### lockenum.py
```python
from fractions import Fraction as Fr
from itertools import product
from math import isqrt
# symbolic primes: use concrete stand-ins 2,3,s=1009,r1=131,r2=154571
s=1009; r1=131; r2=154571; Z=r1*r2
budget={2:1,3:2,s:1,r1:2,r2:2}
ps=list(budget)
def divs():
    for ex in product(*[range(budget[q]+1) for q in ps]):
        yield ex
res=[]
for ea in divs():
    for ev in divs():
        if any(ea[i]+ev[i]>budget[ps[i]] for i in range(len(ps))): continue
        a0=1; v0=1
        for i,q in enumerate(ps): a0*=q**ea[i]; v0*=q**ev[i]
        for b,c,f,g,dl in product((0,1),repeat=5):
            if b+f>1 or c+g>1: continue
            i=f-b-dl; j=g-c-dl
            const=-Fr(v0,a0)*Fr(6*Z)**(b-f)*Fr(3*Z)**(c-g)*Fr(4*s)**(-dl)
            if (i,j)==(0,0):
                if const>0: res.append(('posconst',ea,ev,b,c,f,g,dl))
            elif (i,j)==(-1,0):
                kappa=-const   # const*D^-1 = -const*H
                # need h^2 = kappa*y^2 with y odd, coprime to 3,Z,s  => kappa must be integer square, and <1
                if kappa>0 and kappa.denominator==1 and isqrt(kappa.numerator)**2==kappa.numerator and kappa<1:
                    res.append(('Hsq',ea,ev,b,c,f,g,dl,kappa))
                # also record which (b,c,f,g,dl) reach here
                res.append(('Hcase',b,c,f,g,dl)) if ('Hcase',b,c,f,g,dl) not in res else None
print(res)
```
