# REVIEW_FORK_OPUSB — hostile cross-lab review of `notes/z126/FORK.md` §§4–5 at `c4f2f524b`

Reviewer: Claude Opus (side agent z126-rforkb). Author: Astra. Scope given: §§4–5 of FORK and their finite controls
(`scripts/z126_fork.py`, `peel()` / `two_marks()`). §§1–3 were reviewed separately and are not assessed here; I only
ran the whole lane script once to time it.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in §§4–5. Every displayed identity checks out by hand and
by randomized exact-rational replay. Every number in the §5 controls replays in an independent script (Appendix). The
fixes are about wording, scope and citations (F1–F7). The most important ones are F3 and F4: one sentence in the §0/§5
summary is literally false as written, and §5 understates a divisibility hypothesis that does real work.
No CLAIMED proof, no major flaw. **Triage:** METHOD-CX / NULL, agreed. **STATUS delta:** none, agreed.

## 1. What was checked (line by line)

**§4 norm division (9).** Hypotheses: `h=DH`, `H=j²+4Kl²>1`, `j≡1 (4K)`, `(j,H)=1`, `H|jx+lr`.
* u integral: `j(jr−4Klx) ≡ j²r+4Kl²r = Hr ≡ 0 (H)`, using `jx≡−lr`. Then cancel j since `(j,H)=1`. ✓
* `H²(4Kv²+u²) = 4K(jx+lr)²+(jr−4Klx)² = H(4Kx²+r²)`: the cross terms `±8Kjlxr` cancel. So `DF=4Kv²+u²`. ✓
* `pD+u² = D(p+F)−4Kv² = 4KDnrx−4Kv²`. ✓ `uH≡jr≡r (4K)` and `H≡1 (4K)` give `u≡r (4K)`. Hence u is odd and,
  since `H≡1 (4)`, `D≡3 (4)`. ✓
* Randomized exact check (2000 random integer tuples, Fractions, no integrality assumed): ✓.

**§4 twins ⇒ norm division.** I re-derived the shear bookkeeping independently.
* In the basis `f₁=e₁`, `f₂=Pe₂=(w,D)`, Z acts as an upper shear with entry `2KnD` and `R=PA^{−n}P⁻¹` as a lower
  shear with entry `−2nD`. I checked the latter via `e₁=D·Pe₁−γ f₂` when `det P=1`.
* Rescaling `g₁=√K f₁` gives `±t`, `t=2√KnD`.
* Under TWINS' sign rule `ε_{2k+1−i}=−ε_i`, the second half of the shear word is exactly the transpose of the first half,
  because `(R^ε)ᵀ=Z^{−ε}` and the parities of positions `i` and `2k+1−i` are opposite. So `Prod=VVᵀ`. ✓
* V has diagonal entries in `1+t²ℤ[t²]` and off-diagonal entries in `tℤ[t²]`. Hence `j≡1 (t²)`, which implies
  `j≡1 (4K)`. Also `(j,H)=1` from `cj−t²eb=1`, and `jL=b+eH`. ✓
* The second column of `VVᵀ` is `(tL,H)`, which is `(2KnDL,H)` before rescaling. Mod H, `2τ≡2KnDL` and
  `τ≡−Kx/r` give `H|x+nDLr`, hence `H|jx+nDbr`. ✓
* At k=1 this reduces to TWINS (4) (`c=1,e=0,b=−ε₁,j=1`). ✓
* On the example: `4+3·5689=17071=397·43` (so `v=w=43`, `u=13`) and `43+3·515=1588=397·4` (so `u=−13`, "allowing
  signs"). ✓

**§4 pressure.**
* `t₀²≡u²≡r² (4K)` forces t₀ odd, so `4K | pD+t₀²`. ✓
* A pair `ab|T`, `Dt₀|a+b` with multiplier `T/(ab)` is an OFFAXIS (1) packet after squarefree normalization. It needs
  `(t₀,D)=1`, which the note assumes. ✓
* The lexicographic argument on `(r,h)` (a well-order on ℕ²) is correct. ✓
* See F5: this pressure uses only `h/D≡1 (4K)`, not the norm identity.

**§5 (10).** Exact-rational check of both packet equations and `pD+2u²=Q(4Kbw−u²)` on 2000 random tuples. ✓
I also proved that `p>0` forces `u<4KnDb`. At `u=4KnDb` one has `4KQbw−Hu² = −4KHb² < 0`, and the expression
decreases in u beyond that. So the second root is automatically positive. ✓

**§5 (11).**
* `4k(mDu−1) = D(p+f)−(Df−u²) = pD+u²`. ✓
* `f|Q`, so `pD≡−2u² (f)`; with `D≡−1/(2u)` this gives `p≡4u³ (f)`. Also `4k≡−u²` and `4kum≡p`, hence `m≡−4 (f)`.
  u is a unit mod f because `f|2Du+1`. ✓
* `X=kmu=(p+f)/4`, so `4X−p=f`. ✓
* The payments check out by summing the reciprocals: `2+m/2≡0`, `4+m≡0`, `16ku+p≡−4u³+p≡0`, `1+2D³p≡1+8(Du)³≡0`. ✓
* `f|Kn²−u²` and `u≤2D²`. ✓
* Integer search over `K∈{2,3,5,6,7,10,11,13}`, `n≤2`, `D∈{3,7,11}`, odd `u<60` with `(u,D)=1`, `b<400`, prime
  `p≡1 (4)`, `p≤10⁹`: 27 instances of (11) with m integral. `m≡−4 (f)` and `p≡4u³ (f)` held in all of them, and all 4
  even-m Type II payments verified exactly.

**§5 controls (independent replay, Appendix):**
* `p=974089` is prime, `p≡529 (840)`, `Q=395`, `h=1191`, `w=43`, `N=15603291`.
* **Independent enumeration of all reduced inverse packets at N.** I tried every `h|s`, `h≡3 (4)` (that is `h∈{3,1191}`)
  and every `x≤p/(Kn)`, solving the root quadratic exactly. It finds exactly `(h,x,r)=(1191,4,5689),(1191,43,515)` and
  nothing at `h=3`. This confirms "two distinct reduced orbits, exhausting" without relying on OFFAXIS §3.
* All four F values replay: 27175, 1696038863931, 291, 13896902431.
* Faces at `e=3` (`M=730567`) and `e=1191` (`M=290035000`): no `ab|M` with `e|a+b`. ✓
* New packet: `f=79`, `k=17`, `m=1102=2·19·29`, `X=243542`, `y=42977`, `r=13`. New trace `N′=185803812>N`. ✓
* II triple `(243542, 830310541333, 3013831366)` and I triple `(243542, 42414278919747163, 3002931646)` both sum to
  `4/p` exactly. ✓
* Second example: `p=5164928370289` is prime by trial division, `≡289 (840)`, and equals `(4KQbw−Hu²)/3` at
  `b=29839`. `m=5842679152=2⁴·647·564401` and the `16|m` Type I triple is exact. ✓
* **Stronger than claimed:** I ran the *complete* ES test of each of the four old slots X. `F/(pX)` is a sum of two unit
  fractions iff some `d|(pX)²` has `F | pX+d`, using `gcd(F,pX)=1`. All four slots have zero hits. So **no ES
  solution whatsoever** uses an old integral slot at this trace, not just (7). See F4.

The lane script replays in 0.59 s at 36 MB, all assertions passing.

## 2. Critique and required fixes

**F1 (citations; §0 Label, §4, §5 (10)).**
* At `c4f2f524b` the tree has no `notes/z126/TWINS.md`: the branch forks from `c284767f2`, which predates TWINS. So
  every `[TWINS](TWINS.md)` link is dead on this commit. It resolves after merge, since TWINS is on main.
* The Label pins "TWINS §2 (`f5a4d1fe7`)". But §5 cites "TWINS (13)–(14)", which exist only from `62e5aaac6` (§8), and
  §4 cites "§§2,8 (`62e5aaac6`)". Pin one TWINS revision that contains §8, and list §8 in the Label, or say explicitly
  that (10) is used by direct expansion only.

**F2 ((10), "also suffice as direct hypotheses").** Coprimality `(r,h)=1` for the two packets is not automatic from (10)
with just `u,b>0`.
* A common prime of r and D divides u, so `(u,D)=1` is needed.
* A common prime q of r and H forces `q|b` and then `q|p`, so p prime with `p>b` (or `p∤H`) is needed.
* TWINS §8 itself states "we still require `(a,v)=1` and `p∤H`". Add these conditions to the sentence. (11) already
  assumes `(u,D)=1`.

**F3 ((11), "No new divisor class search is required once f is chosen").** This is misleading.
* Integrality of `m=(p+f)/(4ku)` is a genuine divisibility condition at p. Equivalently, `ku` must divide
  `X=(p+f)/4` with `ku` in the prescribed class `≡−u³/4 (f)`. That is exactly a tied-modulus divisor event (FRONTIER
  B2), and the parity of m is a further condition.
* Hostile reformulation, which the note should state: (11) is the classical Type II/I test at `X=(p+f)/4`. The twin
  supplies only the congruence `p≡4u³ (f)`, through `f | pD+2u²` and `f | 2Du+1`. The divisor `ku` is a prescribed
  candidate. Then `X/(ku)≡−4 (f)` is automatic.
* Consequence: `f|Q` can be replaced by `f | pD+2u² = Q·B` (so f may divide `B=4Kbw−u²` instead). Only the remark
  `f|Kn²−u²` uses `f|Q`.
* Heuristically `4ku | p+f` holds with probability about `1/(ku)` once `p≡1 (4)`. I did not measure the rate in my
  search. The two controls clearly satisfy it (`884 | p+79` at 974089). The note's "controls, not frequencies" disclaimer is correct; it should also
  name the divisibility cost.
* Replace the sentence with something like: "Once f is chosen, k and u are determined. The remaining condition is the
  single divisibility `4ku|p+f` (B2-type, a divisor in a prescribed class mod f), plus the parity of m for the forced pair."

**F4 (§0 and the §5 heading: "every inverse sublevel fail[s] their payment tests").** Literally false.
* The paying packet in §5 is itself an inverse packet at sublevel `D=3` (root 13).
* What was tested is the root-one Type I face `(pe+1)/4` at `e∈{3,1191}`. Say that.
* Likewise "both original marks fail" should name what was tested. The note's body says (7); I verified the complete
  slot test (above), so the note may upgrade to "no ES solution uses any of the four old integral slots (complete
  divisor test, CERTIFIED by two replays)".
* Add the context: by TWINS §§0,7 this failure is the *generic* behavior for two-mark traces outside a power-sparse set.
  So the example does not show a specially hard input; its content is the positive escape.

**F5 (§4 "Pressure at a root optimizer").** The argument uses only `D|h` with `h/D≡1 (4K)`, which makes `−pD` a square
class mod 4K matching `r²`. It does not use `j`, `l` or `H|jx+lr`. State this, so readers do not credit the norm
division with extra pressure. (The note's last sentence already concedes that the `a+b` condition does not follow from
the norm identity.)

**F6 (§0 Result wording).** "A separate norm division … can change both slots and lower the root." The new packet comes
from the joint cofactor test (11), not from (9). (9) only produces `DF=4Kv²+u²` and no factorization of
`K(Dnrx−v²)`. Reword to "norm division plus a cofactor divisor (11) can …".

**F7 (Label for controls).** "exact single-engine replay, no independent review yet": update to CERTIFIED with two
independent exact Python replays (lane script plus this review's Appendix script). Both use trial division, so neither is
an independent primality engine. This is fine at these sizes.

Non-issues I tried to break:
* Sign and orientation in the twin column.
* Positivity of the second root.
* Integrality of k (`Df≡1 (4)`).
* `(u,f)=1`.
* Reducedness of the new packet (`13 ≤ 2·17·3306`).
* p-freeness of the payment denominators.
* `m≡−4` when `u` shares a factor with k (it cannot share with f).

## 3. Exact coverage and what was not checked

* **Checked:** §4 entirely (identities by hand and randomized; the twin-to-norm-division derivation re-derived from the
  TWINS sign rule); §5 (10), (11) and all payment rules by hand plus a randomized/exhaustive small search; every number
  in the §5 controls by an independent script; the full enumeration of reduced packets at `N=15603291`; the complete
  old-slot ES test.
* **Not checked:**
  * §§1–3 (separate review).
  * The TWINS §2 compression lemma itself: I relied on it beyond re-checking the `VVᵀ` structure and the k=1 case.
  * OFFAXIS (5)–(7) and the §3 two-mark theorem: relied on, though the packet enumeration independently confirms the
    count at this one trace.
  * Any asymptotic or frequency claim (none is made).
  * External priority.
  * The second control's old levels (the note does not claim them).

## Appendix — independent replay (`indep.py`, run from `mktemp -d`, `ulimit -v 1000000`, 4.0 s, 36 MB)

```python
from fractions import Fraction as Fr
from math import gcd, isqrt
import random
random.seed(126)
def factor(n):
    f={};d=2
    while d*d<=n:
        while n%d==0: f[d]=f.get(d,0)+1; n//=d
        d+=1 if d==2 else 2
    if n>1: f[n]=f.get(n,0)+1
    return f
def divs_from(f):
    out=[1]
    for q,e in f.items(): out=[v*q**i for v in out for i in range(e+1)]
    return out
def isprime(n): return n>1 and factor(n)=={n:1}
# 1. (9) identities, random rationals
for _ in range(2000):
    K=random.randint(1,50); j=random.randint(-30,30); l=random.randint(-30,30)
    x=random.randint(1,999); r=random.randint(1,999); n=random.randint(1,9); D=random.randint(1,30)
    H=j*j+4*K*l*l
    if H==0: continue
    v=Fr(j*x+l*r,H); u=Fr(j*r-4*K*l*x,H); h=D*H
    F=Fr(4*K*x*x+r*r,h); p=4*K*n*r*x-F
    assert D*F==4*K*v*v+u*u and (p*D+u*u)/4==K*(D*n*r*x-v*v)
print('(9) identities ok')
# 2. (10) random rational
for _ in range(2000):
    K,n,D,b,u=[random.randint(1,40) for _ in range(5)]
    Q=4*K*n*n*D*D-1; H=Q+2; h=D*H; w=b+n*D*u
    p=Fr(4*K*Q*b*w-H*u*u,D)
    assert p*D+2*u*u==Q*(4*K*b*w-u*u)
    for x,r in ((b,4*K*n*D*w+u),(w,4*K*n*D*b-u)):
        y=n*h*r-x; assert 4*K*x*y==p*h+r*r
    if p>0: assert 4*K*n*D*b-u>0
print('(10) identities ok')
# 3. integer instances of (11): small search
cnt=0;pay=0
for K in (2,3,5,6,7,10,11,13):
  for n in (1,2):
    for D in (3,7,11):
      Q=4*K*n*n*D*D-1; H=Q+2
      for u in range(1,60,2):
        if gcd(u,D)>1: continue
        for b in range(1,400):
          w=b+n*D*u; num=4*K*Q*b*w-H*u*u
          if num<=0 or num%D: continue
          p=num//D
          if p%4!=1 or p>10**9 or not isprime(p): continue
          g=gcd(Q,2*D*u+1)
          for f in divs_from(factor(g)):
            if f%4!=3: continue
            k4=D*f-u*u
            if k4<=0: continue
            assert k4%4==0; k=k4//4
            if (p+f)%(4*k*u): continue
            m=(p+f)//(4*k*u); cnt+=1
            assert 4*k*(m*D*u-1)==p*D+u*u and (m+4)%f==0 and pow(p,1,f)==pow(4*u**3,1,f)
            X=k*m*u; assert 4*X-p==f
            if m%2==0:
                a,bb=2,m//2; c=(a+bb)//f; assert (a+bb)%f==0
                ds=(X,p*(X//a)*c,p*(X//bb)*c); assert sum(Fr(1,d) for d in ds)==Fr(4,p); pay+=1
print('(11) integer instances',cnt,'type II payments verified',pay)
# 4. example 1: all reduced inverse packets at N=11*1191^2 for each admissible h | s
p=974089; K=11; s=1191; N=K*s*s; assert isprime(p) and N==15603291
found=[]
for h in divs_from(factor(s)):
    if h%4!=3: continue
    n=s//h
    for x in range(1,p//(K*n)+1):
        disc=4*K*K*n*n*h*h*x*x-4*K*x*x-p*h
        if disc<0: continue
        t=isqrt(disc)
        if t*t!=disc: continue
        for r in (2*K*n*h*x-t,2*K*n*h*x+t):
            y=n*h*r-x
            if r>0 and y>=x and r<=2*K*s*x and gcd(r,h)==1:
                assert 4*K*x*y==p*h+r*r; found.append((h,x,r,y))
print('reduced packets at N',found)
# 5. complete ES test of each old slot X: F/(pX)=1/A+1/B iff some d|(pX)^2 with F | pX+d
def slot_pays(X):
    F=4*X-p; Bn=p*X; assert gcd(F,Bn)==1
    fx=factor(X); fx[p]=fx.get(p,0)+1
    f2={q:2*e for q,e in fx.items()}
    hits=[d for d in divs_from(f2) if (Bn+d)%F==0]
    return F,len(hits),hits[:3]
for h,x,r,y in found:
    n=s//h
    for z in (x,y):
        X=K*n*r*z; print('slot',X,'F,hits',slot_pays(X))
# 6. Type I faces at e|h, e=3 mod 4: exists ab | (pe+1)/4, e | a+b
for e in (3,1191):
    M=(p*e+1)//4; ds=divs_from(factor(M))
    hit=[(a,b) for a in ds for b in ds if M%(a*b)==0 and (a+b)%e==0]
    print('face',e,M,hit[:4])
# 7. new packet and payments
f=gcd(395,79); k=(3*f-169)//4; m=(p+f)//(4*k*13); X=k*m*13
print('f,k,m,X',f,k,m,X,factor(m))
for a,bb in ((2,m//2),):
    c=(a+bb)//f; assert (a+bb)%f==0 and X%(a*bb)==0
    print('II',(X,p*(X//a)*c,p*(X//bb)*c),sum(Fr(1,d) for d in (X,p*(X//a)*c,p*(X//bb)*c))==Fr(4,p))
a,bb=2,29; jj,rm=divmod(a+p*bb,f); ds=(X,p*(X//a)*jj,(X//bb)*jj); print('I',rm,ds,sum(Fr(1,d) for d in ds)==Fr(4,p))
# new trace N'
kf=factor(k*(m*3)**2); print("new trace", k*(m*3)**2)
# 8. second example
p2=5164928370289; b=29839; Q=395;H=397; w=b+39
assert 3*p2==4*11*Q*b*w-H*169; print('p2 prime',isprime(p2), p2%840)
m2=(p2+79)//(4*17*13); print('m2',m2,(p2+79)%(884),m2%16, factor(m2))
X2=17*m2*13; a=16*17*13; jj,rm=divmod(a+p2,79); ds=(X2,p2*(X2//a)*jj,X2*jj); print('I2',rm,sum(Fr(1,d) for d in ds)==Fr(4,p2))
print('p mod 840',p%840)
```

Output (complete):
```
(9) identities ok
(10) identities ok
(11) integer instances 27 type II payments verified 4
reduced packets at N [(1191, 4, 5689, 6775595), (1191, 43, 515, 613322)]
slot 250316 F,hits (27175, 0, [])
slot 424009959505 F,hits (1696038863931, 0, [])
slot 243595 F,hits (291, 0, [])
slot 3474469130 F,hits (13896902431, 0, [])
face 3 730567 []
face 1191 290035000 []
f,k,m,X 79 17 1102 243542 {2: 1, 19: 1, 29: 1}
II (243542, 830310541333, 3013831366) True
I 0 (243542, 42414278919747163, 3002931646) True
new trace 185803812
p2 prime True 289
m2 5842679152 0 0 {2: 4, 647: 1, 564401: 1}
I2 0 True
p mod 840 529
```
