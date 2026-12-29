# Hostile cross-lab review: z128 WILD2 (Opus 5.5 on Astra research)

Object: `notes/z128/WILD2.md` at commit 02114f708. `git diff 752b47eba..02114f708` touches only this note (87 lines). There are no scripts or data.
Reviewer: Claude Opus (side agent z128-rwild2). This is an independent hostile review covering form and substance.

## Verdict

**ACCEPT-WITH-FIXES (minor).** I checked every main deduction of §§1–4 line by line and found it correct as scoped. I found no
mathematical error that changes the theorem. The label PROVED rel. Lean-checked Dirichlet GRH (unrefereed) with the
listed inputs is appropriate. **Triage NULL is confirmed. STATUS delta: none** (confirmed). The work gives a WAVES line only.
It gives nothing for STATUS or FRONTIER §3/§4. A FRONTIER §6 merge clause is optional (fix 3).

This is **not** a CLAIMED proof. The note says correctly that ordinary ES remains open. It also says correctly that
nothing is funded at p.

## What the result really is (debate)

The donor solutions at q are *manufactured*. The construction chooses q so that `x'=(q+k)/4` carries exactly the valuations
that p's `x` lacks. The least-failure hypothesis is never used: the same theorem holds for every large hard prime p, with no
induction premise. The construction therefore cannot be an induction step on its own. The note says as much ("Leastness alone gives a
solution at each q, not control of its period"). The real content is a *compression lemma*. Under GRH the squares modulo a
short prime level `k≈(log p)^{2.1}` are covered by **four** letters of `x`, with exponents `≤T=L^{.87}`. This is small
enough to fit into a prime `q<p`. A single generating letter would need exponents `≈K=L^{2.1}`. That forces
`log q ≫ L^{2.1}`, so q would exceed p. Three letters fail in this method: the deletion count allows `λ₁<K^{1/4}`, which only gives
`λ₃≤K^{1/2}=L^{1.05}>D`. "Four" is therefore the method's number, not an information-theoretic bound (`T^3≥K` would
allow `T≈L^{.7}`). The note claims no optimality, so this is fine.

The "where the lift stops" paragraph is a correct scoped negative. On these donors the literal lift to p needs all
`e_w=0`. That case requires `k|p+4GW²`, which holds for only `L^{1+o(1)}` levels, so it can be deleted outright. This is a METHOD-CX-sized
remark, and NULL triage suffices.

## Line-by-line checks (hand-verified)

**§1 boundary ★.** `a=1, b=(p+1)/r, C=(r+1)/4`: `4bC−1−b=b(4C−1)−1=br−1=p`. ✓ The excluded case is non-vacuous: `p≡1 (8)`
gives `(p+1)/2≡1 (4)`, which may be a product of primes ≡1 (4).

**§2 level supply.**
* `n=⌊.0005 log L/log log L⌋` is below the available count `~log L/(2 log log L)`, and `log A≤(.0005+o(1))log L`. ✓
* The letters are ≡3 (4), so by the standing assumption `w∤p+1`.
* `k≡4A−p (8A²)` gives `p+k≡4A (8A²)` and `x≡A (2A²)`. Hence x is odd and `v_w(x)=1` for all `w|A`. ✓
* The class is a unit: it is odd, and `−p≢0 (w)`. Also `k≡4−1≡3 (8)`. ✓
* `k≡−p≢1 (w)` because `w∤p+1`. This is exactly why the A-primes can be dropped from the sieve. ✓
* Since `p≡1 (4)`, `(p/k)=(k/p)=−1`. ✓
* Error terms:
  * Every p-twisted character is nonprincipal because `p∤8A²d`.
  * The smoothed GRH explicit formula gives `O(√K log(pKAd))=O(√K L)`. ✓
  * Summed over `d≤L^{.02}` this is `L^{.02+1.05+1}=L^{2.07}`. ✓
* Sieve main term:
  * The mass is `IK/(2φ(8A²)φ(d))`, with `φ(8A²)≤8A²=L^{.001+o(1)}`.
  * The density is `g(l)=1/(l−1)` with `g(3)=1/2<1`, and the dimension-one condition holds by Mertens.
  * `s=log(L^{.02})/log(L^{.005})=4`, and `f(4)=e^γ log 3/2>0`.
* Count: `≫L^{2.099−o(1)}≥L^{2.098}`. ✓ The relation `(k−1)/2` odd follows from `k≡3 (8)`. ✓

**§3 four letters.**
* Collision cost. A kernel vector gives a nonzero difference of coprime products, of size `≤exp(2sB log(2log L))`. Its number of prime
  factors `>K` is at most `O_s(B log log L/log L)`. The note's `O_s(B)` overcounts, which is harmless.
* `s=3000`, `B=L^{2.096/3000}`: the cost is `n^s(2B+1)^s·O(B)=L^{2.096·3001/3000+o(1)}=L^{2.0967+o(1)}=o(L^{2.098})`. ✓
* `n^s=L^{o(1)}` for fixed s. ✓
* Proper subgroups. `|H|<K` and every prime of `|H|` exceeds `z`, so a proper subgroup has size `<L^{2.095}<B^s`. A collision
  among the vectors in `[0,B]^s` then gives a kernel vector of sup norm `≤B`. ✓
* `s=4`, `B=L^{.415}`: the cost is `L^{5·.415+o(1)}=L^{2.075+o(1)}`. ✓ The remainder is `≥L^{2.097}`. ✓
* Prime factors of `|H|`: at most `2.1/.005=420` (the note says 421, which is harmless). Each maximal subgroup holds fewer than 3000 letter-squares
  (otherwise some 3000-set would not generate). Deleting `≤420·2999` letters leaves every `w²` a generator. ✓
* Minkowski II for `[−1,1]^4` (volume `2^4`): `λ₁λ₂λ₃λ₄≤det=|H|<K`. With `λ₁>L^{.415}`, `λ₄<L^{2.1−1.245}=L^{.855}`. ✓
* Rounding with four independent (not necessarily basis) kernel vectors gives residuals `≤4·½·λ₄`, so the cube is
  `[−2L^{.855},2L^{.855}]^4`. ✓ A common translate multiplies the image by a fixed unit, which preserves surjectivity. ✓
* `4L^{.855}+1≤T` holds eventually. ✓ `log u≤log F+8T log(2log L)=o(L^{.9})`. ✓

**§4 donor.**
* Compatibility at `w∈S`: `p≡−k (w)` because `w|x`. ✓ Then `4x'≡4w^{2T+1} (w^{2T+2})`, so `v_w(x')=2T+1` exactly. ✓
* For `w∈J∖S`: `w²≤4log²L≤D`, so `q≡p (w²)` and `v_w(x')=1`. ✓
* `840|lcm(1..D)`, and the S-letters exceed 7, so `q≡p (840)`. ✓ `2^3|M`, so `x'` is an odd integer. ✓
* `log` of the modulus `=ψ(D)+log k+O(T log log L)=(1+o(1))D`.
* GRH PNT at `X=e^{4D}`: main term `≥e^{(3−o(1))D}` against an error of `e^{2D}D²`. ✓ `4L^{.9}<L` gives `q<p`. ✓
* Root:
  * `(−p/(4G) / k)=(−1/k)(p/k)(G/k)=(G/k)=+1`. ✓
  * `−1` is a nonresidue, so exactly one of `±r/W` is a square. ✓
  * `Gu|x'` because G and W are disjoint squarefree subsets and the S-exponents are `≤1+2T`. ✓
  * `u²≡−x'/G (k)` and `u` is a unit, so `k|u+v`. ✓
  * The identity `1/x'+(u+v)/(qGjuv)=4/q`. ✓
* Injectivity: `x'` is the unique q-free entry, and `u<v` orders the q-multiples. The squarefree part of `Gu²` is G, and the
  odd-exponent part of u is W. ✓
* Count: summing `(1+(G/k))/2` over disjoint pairs gives `(3^{|J|}+∏(2+(w/k)))/2`. ✓
* Lift paragraph:
  * `Gu|x` iff all `e_w=0`. ✓
  * `F²≤A²<k`, so `k|p+4GW²` follows. ✓
  * Over the `3^n=L^{o(1)}` pairs, each `p+4GW²` has `≤L/log K` prime factors `>K`, giving `L^{1+o(1)}` levels in total. ✓
* ET letters:
  * Type II derivation (`X=dab`, `d|g` since `q∤X`, `e=4dab−q`). ✓
  * Type I derivation (`gcd(4gab−q(a+b),ab)=1` since `q∤ga,gb`). ✓
  * Lifts: `d'=d+(p−q)/(4ab)` retains the type. With `4ab|pq−1`, II at q gives I at p (`pe+1≡0 (4ab)`), and I at q gives II at p. ✓

**Screens F1–F4.**
* F1 is correct: at `p=m²` the projector `(1−(k/m²))/2` vanishes on units, so the construction is empty.
* F2: `p+k≡4 (8)`. ✓
* F3 and F4 are adequate. The claims are about constructed q, not p.

## Uniformity, bounded exponents, four-letter assertion

* **Uniformity.**
  * All constants are absolute: the GRH explicit formula, the linear sieve and Minkowski.
  * k and J do not depend on S. One q serves all `(G,W)` for a fixed S, but **q depends on S**.
  * T and D are uniform in S and p.
* **Bounded exponents.** The exponents are bounded by `T=⌊L^{.87}⌋`, which grows with p. The S-valuations of `x'` are
  `2T+1`, which is unbounded. Nothing in the note claims an absolute bound. The title's "changing four valuations" is
  accurate. All other valuations of `x'` (outside J and outside `lcm(1..D)`) differ arbitrarily from x, as Scope says.
* **Onset (not stated in the note).** `|J|≥4` needs `n>420·2999+3≈1.26·10⁶`, that is `log L/log log L≳2.5·10⁹`. So
  "sufficiently large" means at least `log log p≈6·10¹⁰`, which is triple-exponential. This is consistent with "no numerical
  onset" but worth one sentence.

## Required fixes (by location)

1. **§4 "A concrete different-slot test", last paragraph (substance or scope).** The proposed "less redundant next test" is to seek
   a q-solution with `4ab∤M` but `4ab|pq−1`. By `AMPLIFY_EXCEPTION.md` Thm 2.2(a) this transport is *symmetric with the
   slice fixed*: such a q-solution exists iff a p-solution on that slice exists with the same divisibility. So the test
   is ES(p) on that slice relocated: it is the B2 divisor event (FRONTIER §6, "Amplifying one exception … collapse to B2",
   (J)86/(J)88). The note cites AMPLIFY_EXCEPTION §2 only for the letters. It must state this equivalence and must not present
   the test as a new route.
2. **§4 injectivity sentence.** "W as the squarefree kernel of u" should read "the squarefree (odd-exponent) part of u". The
   radical would also pick up S-letters with `e_w>0`.
3. **§0 Scope (optional but recommended).**
   * Add that q depends on S and that the least-failure premise is not used.
   * Add the triple-exponential onset implied by `|J|≥4`.
   * Optionally merge one clause into the FRONTIER §6 line on z126 WILD3 or the amplification line. Constructed donors with four funded
     valuations fail the literal lift except at `L^{1+o(1)}` levels.
4. **Cosmetic.**
   * In §3, 421 should be 420. This is harmless.
   * In §4 Type I, add the one-line reason `q∤c` (`4dab−1>a+b`), which `c|a+b` needs.
   * F3's "4545" should point to FRONTIER CONV-II / `Z58_STRUCT2.md`.
   * In the label, GRH is essential only in §2. §4's prime q would also follow from effective Linnik, with a larger dyad
     that is still `<p`.

## Independent replay (coverage)

The scratch directory was `mktemp -d` (`/tmp/wild2rev.X7TY0V`). The run used `ulimit -v 4000000` and `timeout`, one process, about 96 s. The script is in the appendix.

* **Toy instance.** `p=10000849` (≡1 (8), `p+1` free of primes ≡3 (4)), `J={3,7,11,19,23}`, `S={3,7,11,19}`,
  `k=2853273509459≡4A−p (8A²)`, `(k/p)=−1`, `(k−1)/2` prime. The valuations of x on J were all 1.
* **Lattice step.** I used BSGS discrete logs and LLL on the kernel lattice:
  * sup norms of the reduced basis: `[786,1043,693,1177]`, against `m^{1/4}≈1093`;
  * cover radius 1849.5, so `T=3700`;
  * 200 random squares were represented in `[0,T]^4` by the §3 rounding-and-translate procedure.
* **Donor.** I built the donor by CRT exactly as in §4 (with `D=40`). The resulting modulus has 89,641 bits.
  * The prime search was skipped, so q is **composite**. The Type II algebra does not need primality.
  * I checked `q≡p (k)`, `q≡p (840)`, `v_w(x')=7401=2T+1` on S and `v_23(x')=1`.
  * All 162 eligible `(G,W)` gave valid triples `4/q=1/x'+1/(qGju)+1/(qGjv)` (exact Fraction check), with `v>u` and pairwise distinct
    triples.
  * The count formula matched (162 = (243+81)/2).
  * `Gu|x ⇒ e=0` held.
* **Not replayed.**
  * The GRH sieve count and the deletion counts in the asymptotic regime.
  * Minkowski's bound at the actual exponents.
  * The existence of a prime q in the dyad.
  * The ET Type I/II classification beyond the hand derivation.
* **What the toy does not satisfy.** Its parameters violate the asymptotic relations (3 and 7 are letters, `q>p`, `T` is not `o(D)`), so it is
  an algebra replay only.

## Appendix: replay script (`toy.py`, as run)

```python
import random, math, time, itertools
from fractions import Fraction
random.seed(1)
def isp(n):
    if n<2: return False
    for q in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n%q==0: return n==q
    d=n-1;s=0
    while d%2==0: d//=2;s+=1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        x=pow(a,d,n)
        if x in (1,n-1): continue
        for _ in range(s-1):
            x=x*x%n
            if x==n-1: break
        else: return False
    return True
def leg(a,p): 
    r=pow(a%p,(p-1)//2,p); return -1 if r==p-1 else r
def fac(n):
    f={};d=2
    while d*d<=n:
        while n%d==0: f[d]=f.get(d,0)+1;n//=d
        d+=1
    if n>1: f[n]=f.get(n,0)+1
    return f
def v(n,w):
    c=0
    while n%w==0: n//=w;c+=1
    return c
J=[3,7,11,19,23]; S=[3,7,11,19]; A=math.prod(J)
# p ≡1 mod 8 prime, no prime r≡3 mod4 dividing p+1
p=10**7+1
while True:
    p+=8
    if isp(p) and all(r%4==1 or r==2 for r in fac(p+1)): break
print("p",p)
# k ≡ 4A-p mod 8A^2, (k/p)=-1, (k-1)/2 prime
k0=(4*A-p)%(8*A*A); k=k0
while True:
    if isp(k) and leg(k,p)==-1 and isp((k-1)//2): break
    k+=8*A*A
m=(k-1)//2; x=(p+k)//4
print("k",k,"k%8",k%8,"(p/k)",leg(p,k),"vals x",[v(x,w) for w in J])
# dlogs in H base h=3^2 via BSGS
h=pow(S[0],2,k)
_n=math.isqrt(m)+1; _tab={}
_e=1
for _j in range(_n): _tab.setdefault(_e,_j); _e=_e*h%k
def dlog(t):
    n=_n; tab=_tab
    f=pow(h,-n,k); g=t
    for i in range(n+1):
        if g in tab: return (i*n+tab[g])%m
        g=g*f%k
L=[dlog(pow(w,2,k)) for w in S]; assert L[0]==1
# LLL on kernel basis
B=[[m,0,0,0],[-L[1],1,0,0],[-L[2],0,1,0],[-L[3],0,0,1]]
def lll(b,delta=Fraction(3,4)):
    b=[r[:] for r in b]; n=len(b)
    def dot(a,c): return sum(i*j for i,j in zip(a,c))
    def gs():
        bs=[];mu=[[Fraction(0)]*n for _ in range(n)]
        for i in range(n):
            vv=[Fraction(t) for t in b[i]]
            for j in range(i):
                mu[i][j]=Fraction(dot(b[i],bs[j]))/dot(bs[j],bs[j])
                vv=[a-mu[i][j]*c for a,c in zip(vv,bs[j])]
            bs.append(vv)
        return bs,mu
    kk=1
    while kk<n:
        bs,mu=gs()
        for j in range(kk-1,-1,-1):
            q=round(mu[kk][j])
            if q: b[kk]=[a-q*c for a,c in zip(b[kk],b[j])]; bs,mu=gs()
        if dot(bs[kk],bs[kk])>=(delta-mu[kk][kk-1]**2)*dot(bs[kk-1],bs[kk-1]): kk+=1
        else: b[kk],b[kk-1]=b[kk-1],b[kk]; kk=max(kk-1,1)
    return b
R=lll(B)
for r in R: assert (sum(a*l for a,l in zip(r,L)))%m==0
sup=[max(map(abs,r)) for r in R]
print("m",m,"m^(1/4)",round(m**.25,1),"reduced sup norms",sup)
# brute first minimum (sup) check
lam1=min(sup)
rad=sum(sup)/2; Rr=math.ceil(rad); T=2*Rr
print("cover radius",rad,"T",T)
# rounding covering check on random targets
import numpy as np
Mi=np.linalg.inv(np.array(R,dtype=float).T)
def rep(t):  # e in [0,T]^4 with prod w^{2e} ≡ t (t square)
    y=[dlog(t)]+[0,0,0]
    # translate: want y - Rr*1 represented; compute target z=y - shift image
    z=[y[0]-Rr*sum(L)]+[0,0,0]  # coset of t * (prod w^2)^(-Rr)
    c=Mi@np.array(z,dtype=float); c=[int(round(ci)) for ci in c]
    e=[z[i]-sum(c[j]*R[j][i] for j in range(4)) for i in range(4)]
    assert all(abs(t_)<=rad+1e-9 for t_ in e)
    return [ei+Rr for ei in e]
for _ in range(200):
    t=pow(random.randrange(2,k),2,k); e=rep(t)
    assert all(0<=ei<=T for ei in e)
    assert math.prod(pow(w,2*ei,k) for w,ei in zip(S,e))%k==t
print("covering ok on 200 random squares")
# donor q: q≡p mod Mk (lcm(1..D), val at S lowered to 1), q ≡ -k+4w^(2T+1) mod w^(2T+2)
D=40
lc=1
for a in range(1,D+1): lc=lc*a//math.gcd(lc,a)
for w in S:
    while lc%(w*w)==0: lc//=w
Mod=k*lc; res=p%Mod
for w in S:
    mw=w**(2*T+2); rw=(-k+4*w**(2*T+1))%mw
    assert (res-rw)%w==0
    # CRT
    g=math.gcd(Mod,mw); assert g==w
    lcm_=Mod*mw//g
    t=((rw-res)//g*pow(Mod//g,-1,mw//g))%(mw//g)
    res=(res+Mod*t)%lcm_; Mod=lcm_
print("modulus bits",Mod.bit_length())
t0=time.time(); q=None
base=res+Mod*random.getrandbits(2*Mod.bit_length())
small=[l for l in range(2,5000) if isp(l)]
for i in range(0 if Mod.bit_length()>6000 else 200000):
    c=base+i*Mod
    if any(c%l==0 for l in small if Mod%l): continue
    if isp(c): q=c;break
    if time.time()-t0>60: break
print("prime q found",q is not None,"secs",round(time.time()-t0,1))
if q is None: q=base  # algebra check works for any integer q
assert q%k==p%k and q%840==p%840
xp=(q+k)//4; assert 4*xp==q+k
print("vals x'",[v(xp,w) for w in J],"expected S:",2*T+1)
# item 3 for all (G,W)
cnt=0;sols=set();pred=0
for assign in itertools.product((0,1,2),repeat=len(J)):
    G=math.prod(w for w,a in zip(J,assign) if a==1)
    W=math.prod(w for w,a in zip(J,assign) if a==2)
    if leg(G,k)!=1: continue
    pred+=1
    tgt=(-p*pow(4*G,-1,k))%k
    r=None
    for y in range(1,k):  # sqrt via exponent since k≡3 mod 4
        break
    r=pow(tgt,(k+1)//4,k); assert r*r%k==tgt
    if leg(r*pow(W,-1,k),k)!=1: r=k-r
    assert leg(r*pow(W,-1,k),k)==1 and leg((k-r)*pow(W,-1,k),k)==-1
    e=rep(r*pow(W,-1,k)%k)
    u=W*math.prod(w**(2*ei) for w,ei in zip(S,e))
    assert xp%(G*u)==0
    vv=xp//(G*u); assert vv>u and (u+vv)%k==0
    j=(u+vv)//k
    trip=(xp,q*G*j*u,q*G*j*vv)
    assert Fraction(4,q)==sum(Fraction(1,t) for t in trip)
    sols.add(tuple(sorted(trip))); cnt+=1
    # Gu | x ?
    if x%(G*u)==0: assert all(ei==0 for ei in e)
formula=(3**len(J)+math.prod(2+leg(w,k) for w in J))//2
print("pairs",pred,"formula",formula,"distinct sols",len(sols))
```
