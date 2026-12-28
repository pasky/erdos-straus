# Cross-lab hostile review: z122 EVEN round two (`notes/z122/EVEN.md` §§6–9 at `24a322542`)

Reviewer: Opus (Claude), independent of the Astra author. Base: `git show 24a322542:notes/z122/EVEN.md`. Scope: the
second-round diff `c43a4a0ee..24a322542`, which touches only the note (§0 round-two block, F-screen rows, §§6–9). There are
no lane scripts or data in `b417d43b5..24a322542`. §§1–5 are taken as stated (first-round report `REVIEW_EVEN_OPUS.md`);
I checked only their interface with §§6–9.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in §§6–9. The §9 instance replays exactly, and so do the
identities on random data. The fixes are about **meaning and triage**: the paid object in round two is exactly an
Elsholtz–Tao Type I tuple with `a=4`. The missed fork, the factor `C=xy`, the multiplier signs `v±` and all of §7 play no
role in whether it pays. Round two is therefore a re-encoding that ends at B2. It is not a "positive construction". No
CLAIMED proof or disproof of ES, and no major flaw.

## 1. What was checked, and how

| item | how | result |
|---|---|---|
| (12) consequences `K≡−1/p (16)`, `K≡3 (4)`, `(h,K)=1`, `J_K` odd | by hand (`p²≡1 mod 16`) | ✓ |
| `R₀∈ℤ`, `R≡R₀≡−3p (16)`, (14), `16h∣R−R₀` | by hand; random replay | ✓ |
| θ formula `{−p/16−1/(16K)−(p+1/K)/(4m)}` | by hand | ✓ |
| old site: `u,w∈ℤ`, `qu−p=w`, `Q=m`, `r=vR`, `q≡3 (4)`, (1), signs `χ(q)=χ(m)=−1`, sizes, `p>16r²` | by hand; random replay | ✓ |
| `r'=R+4+K(R−R₀)`, `0<r'<4R`, `v'=(K+1)/4` least, (13) `≤16K²θ`, fork `e*=1+4hKj` | by hand; random replay | ✓ |
| (15) `j≡−4J_K/K mod b`, `b∣j⇔b∣J_K` | by hand; random replay | ✓ |
| (16), integrality ⇔ `b∣j`, `D_n≡−p (16)`, `R_n>4`, `r'_n=R_n+4`, `g=J_K/b` odd, (3) pays | by hand; 300 constructed hits | ✓ |
| §8 sign `(n/p)=−1` at a hit (two reciprocity steps) | by hand; asserted in all 300 hits | ✓ |
| §6 access: `q₀m<w<2q₀m`, `r` bounds, `p>16r²` from `q₀m<N^.492`, `m∣4u−1` | by hand | ✓ (but see F2) |
| §7 harmonic weight `≍L/h` per h, `≍L²` total, lower bound needs `v∤h`, `(h,K)=1` | by hand | ✓ |
| §7 (17): Cauchy, diagonal `M/X`, 18th-derivative range, 16 A-steps, second-derivative test, `.0005/2^17>100ε`, Erdős–Turán, count `≫N^.098` | exponents by hand | ✓. I get `U/P^18∈[N^−.096,N^−.026]` (within the stated range) and a normalised B-step bound `N^−.0019` (within `N^−.001`) |
| §8 fourth moment: independence across distinct b, bounded groups (`K<b` fixed by a hit, then `h<K`, `O_ε(1)` v-pairs), `O(μ+μ²)`, CRT transfer `N^.044·N^.044`, Markov, `O(1)` b per K | by hand | ✓ |
| §9 instance (all stated numbers, primality via factor list of `p−1` and order of 17, `j=4b`, `D_n,R_n,r'_n,g`, `4/p` identity) | exact replay (App. A) | ✓ every number |
| §§1–5 interface: (2)/(3) at `t=1`; the §6 paid label `D_n∼N^.99` lies outside the window of §3 (5) and the set (10) of §4 | by hand | ✓ no conflict |

**Replays.** Both were run with `uv run --offline --no-project --with sympy` under `ulimit -v 2000000` and well under 1 GB.
(i) The §9 instance is replayed exactly. (ii) A random test takes primes `p∈[10²²,10²⁴]`, `p≡1 (8)`, and random admissible
`(h,K,v±,b)`, with five random `(x,y)` per tuple: 1722 forks on 345 tuples. Every identity of §6 holds, and **`j mod b`
takes one value per tuple in 345/345 cases**. (iii) A constructed-hit test makes 300 tuples in which `p` is chosen in the
CRT class forcing `b∣J_K` and the v signs. In every case it confirms the (16) shrink, `r'_n=R_n+4`, `g=J_K/b` odd with
`(g/p)=−1`, the identity `4/p=1/X+1/(pY)+1/(ngR_n)`, `(n/p)=−1` and the ET relations `p=16R_ng−D_n`, `KD_n=64g+1`.
Scripts (i) and (iii) are inlined in App. A; (ii) is described here only.

## 2. Substance: what round two actually proves

**(a) The payment is ET Type I with `a=4`, independent of the fork.** At a hit, `n(KD_n−1)=4(pK+1)`. So `(n,D_n,R_n)` is
determined by `(K,n)` alone, with `n∣pK+1` and `n≡−4 mod K`. In ET notation it is the tuple `(a,c,d,f)=(4,R_n,g,D_n)`:
`p=16R_ng−D_n` and `D_n∣64g+1` with cofactor K, which is the §3 dictionary at `t=1`. None of `C=xy`, `m=nC`, D, R, θ,
`v±` enters this condition. The note itself says (§8, first sentence) that "the residue of j does not even depend on
x,y", and replay (ii) confirms it. Hence "shrink a missed fork at the same inverse slot" just discards the fork and picks
an ET `a=4` tuple directly. The §6 bullet "A single prime factor of their nonzero error pays Type I" is true, but it is a
relabelling: the "error factor" `b∣j` is literally `b∣(pK+1)/(16h)`.

**(b) The pointwise half (§7) is an approximate-to-exact non-step.** The bound (13) `(r'−R−4)/R≪N^(−2ε)` is relative. The
absolute miss is `16hKj`, and j is in a fixed residue class mod b that is nonzero unless `b∣J_K`. Exact alignment at m
itself (`θ=0`) would need `m=nC∣4(pK+1)`, i.e. a further `C∣J_K`. Shrinking θ by equidistribution in `(x,y)` therefore
gives no information about payment. The words "approach `R+4` strictly from above" also present a *chosen* open interval
`0<θ` as a feature. The case `θ=0` is not excluded by any theorem; it is simply a fork that would pay already at m. The
GRH and van der Corput machinery of §7 is correct as far as I checked, but nothing downstream uses it except the
cosmetic assertion that missed forks exist.

**(c) The almost-all half (§8) is a routine fourth moment for a sub-family of Type I.** `μ≍L²` is the expected number of
pairs `(K,n)` in the bands, and the conclusion `Z≫L²` outside `O(N/L⁴)` is what independence over the prime digit b gives.
The argument is correct, and the quantifiers are right: one exceptional set of integers P per dyad, uniform in h, with
GRH used only to make `μ≫L²` pointwise at each prime through the v-sign counts at scale `N^(5ε)`. **Antecedent
comparison:** Elsholtz–Tao (J. Aust. Math. Soc. 2013) give `∑_{p≤N} f_I(p)` of order `N log² N` (up to `log log N` above),
i.e. a mean of order `log³ p` Type I solutions per prime. Vaughan (1970) already gives ES outside `N exp(−c(log N)^{2/3})`.
So "`≫log²N` Type I solutions with `a=4` outside `O(N/log⁴N)`" is a sub-mean count with a weak exceptional set, not a
record. The note says "not a new general almost-all record", which is correct, but it should name these antecedents.
I did not check whether an almost-all lower bound of this exact shape appears in print; no priority is claimed.

**(d) The "access from a prescribed diagonal" is vacuous.** The device makes **every** odd `m≤N^.112` with `m≡−1 (16)` a
divisor of `q₀(4u−1)` from **every** signed start `q₀≤N^.38`, by choosing u. "Accessible simultaneously from all these
starts" therefore constrains nothing: any ET tuple with small n is "accessible".
Product-divisor resets with a free inverse label are unconstrained. The paragraph is also labelled rel. a
provisional note.

None of this is an error. But the §0 block as written ("For each large p … signed loose forks approach … A single prime
factor of their nonzero error pays Type I … `≫log²N` different paid labels") would lead a reader of the master files to
think that the PIVOT/fork machinery produced a new route to payment. It did not.

## 3. Required fixes (by location)

* **F1 (§0 round-two Result and Triage).** State that the paid object is the ET Type I tuple `(4,R_n,g,D_n)`, i.e.
  `n∣pK+1` with `n≡−4 mod K`, and that it is independent of `x,y,v±,m` (j mod b does not depend on them). Re-triage round
  two from "scoped positive construction" to **NULL (re-encoding; ends at B2: the ET divisor condition `b∣J_K`)**, as a
  WAVES line only. STATUS delta stays none.
* **F2 (§6 "Access from a prescribed diagonal").** Add one sentence that the device reaches every admissible m from
  every start, so "access" places no constraint. Either label this paragraph rel. provisional FREEDOM §2 or drop it.
* **F3 (§6 first bullet and (13)).** Say that (13) is a relative bound. The absolute miss `16hKj` lies in a fixed nonzero
  class mod b unless `b∣J_K`, so equidistribution in θ cannot produce alignment. Also say that `θ=0` is excluded by choice,
  not by a theorem (it would pay at m itself).
* **F4 (§0 or §8, antecedents).** Compare with Elsholtz–Tao 2013 (mean of order `log³p` Type I solutions per prime) and
  Vaughan's almost-all exceptional set, and say that §8 is a sub-mean count of the `a=4` subfamily.
* **F5 (§0 Label, round two).** Say that GRH enters only the pointwise lower bound `μ≫L²` (the v-sign counts at
  `N^(5ε)`) and §7. The §8 count over integers is itself elementary.
* **F6 (§0 Review line).** Replace "Review: none" with a pointer to this file.

Optional: the §0 round-two block runs Result, Label, Scope and Review into one paragraph. Splitting it into the
AGENTS §0 fields would make it easier to read.

## 4. Coverage and what was not checked

Checked as in the table in §1. **Not checked:**
* the GRH prime-count constants and the uniformity in M (taken as standard);
* the Erdős–Turán constants, and the van der Corput implied constants beyond exponents;
* the REM §4 activation criteria and PIVOT definitions (as cited);
* FREEDOM §2 beyond the statement used here;
* the first-round content of §§1–5 (separate report);
* a literature search for this exact almost-all shape.

The asymptotic bands (`ε=10^(−12)`) cannot be tested numerically. The §9 instance and my replays test only the
arithmetic, not the scales.

**Screens.** F1–F4 rows are accurate. At squares, the empty `v₋` band makes the candidate list empty, so nothing is
inferred there. The paid g is odd. Only primes are concluded. The exceptional set may contain any restricted test prime.

**Triage (proposed):** round two NULL / re-encoding (WAVES only); first round unchanged (BARRIER-SCOPED). STATUS delta:
none. Label of §§6–9 stays PROVED rel. GRH etc. as a *scoped* statement once F1–F5 are applied.

## Appendix A. Replay scripts (run from `/tmp`, not committed)

`ex.py` (§9 instance; every assertion printed True):
```python
from fractions import Fraction as F
from sympy import isprime, factorint, legendre_symbol as ls, n_order
p=386320151680837081; h=1;K=7;b=1039;vp=5;vm=13;x=73;y=1097
print("prime",isprime(p), sorted(factorint(p-1)), n_order(17,p)==p-1, p%840, p%8)
n=h*b; C=x*y; M=16*K*vp*vm
chk={}
chk['pK+1 = 16h mod 32h']=(p*K+1)%(32*h)==16*h
chk['v primes, 1mod4, signs']=(isprime(vp),isprime(vm),vp%4,vm%4,ls(vp,p),ls(vm,p))
chk['b prime, chi(n)']=(isprime(b),ls(n,p))
chk['n=-1 mod 16v+v-']=(n+1)%(16*vp*vm)==0
chk['n=-4 mod K']=(n+4)%K==0
chk['x,y prime,C=1 mod M,chi(C)']=(isprime(x),isprime(y),C%M,ls(C,p))
m=n*C; R0=(m+4)//K; assert (m+4)%K==0
lo=F(4*p+R0,m); D=-(-lo.numerator//lo.denominator)
while (D+p)%16: D+=1
R=m*D-4*p; theta=F(R-R0,16*m); j=F(R-R0,16*h)
print("C",C,"m",m,"D",D,"R",R,"R0",R0,"theta",float(theta),"j",j, j/b)
chk['(14)']=K*(R-R0)==m*(K*D-1)-4*(p*K+1)
v=vp if ls(v:=vp,p)*ls(D,p)==-1 else vm
v = vp if ls(vp*D,p)==-1 else vm
q=v*D; u=F(m+1,4*v); Q=m; w=F(D+R,4); r=v*R
chk['site']=(v,u.denominator==1,w.denominator==1,q*u-p==w,4*v*u-1==Q,4*v*w-q==r,ls(q,p),ls(m,p),p>16*r*r,q%4)
vprime=(K+1)//4; rp=4*vprime*R-m
chk["r'"]=(rp, rp==R+4+16*h*K*j, 0<rp<4*R, vprime==-(-m//(4*R)))
JK=F(p*K+1,16*h); chk['JK odd, b|JK']=(JK.denominator==1,JK%2,int(JK)%b==0)
Rn=F(n+4,K); Dn=F(4*p+Rn,n)
chk['(16)']=Dn==C*D-F(C-1,K)-16*j/b
chk['Dn']=(Dn,Rn,(Dn+p)%16==0)
# successor at n
Rn=int(Rn);Dn=int(Dn); rpn=4*(-(-n//(4*Rn)))*Rn-n
X=F(p+Dn,4); g=X/(4*Rn); Y=F(p*K+1,4)
chk['pay']=(rpn, g, g==JK/b, Y==n*X/Rn, F(1,X)+F(1,p*Y)+F(1,n*g*Rn)==F(4,p), ls(int(g),p))
for k,vv in chk.items(): print(k,vv)
```

`hit.py` (constructed hits; prints `hits 300 tries 810`):
```python
import random
from fractions import Fraction as F
from sympy import isprime, legendre_symbol as ls, nextprime
from sympy.ntheory.modular import crt
random.seed(7); hits=0; tries=0
def ceil(a,b): return -(-a//b)
while hits<300 and tries<20000:
    tries+=1
    h=random.choice([1,3,5,7,9,11,13,15,21]); K=random.choice([k for k in range(7,200,4)])  # K=3 mod 4
    if __import__('math').gcd(h,K)>1: continue
    vp,vm=random.sample([v for v in range(13,200) if isprime(v) and v%4==1 and K%v and h%v],2)
    Mn=16*vp*vm
    if __import__('math').gcd(Mn,K)>1: continue
    b0=int(crt([Mn,K],[(-pow(h,-1,Mn))%Mn,(-4*pow(h,-1,K))%K])[0]); Lm=Mn*K
    b=None
    for k in range(1,500):
        if isprime(b0+k*Lm) and b0+k*Lm>max(K,h): b=b0+k*Lm;break
    if b is None: continue
    n=h*b
    # p: pK=-1 mod b, pK+1=16h mod 32h, p=1 mod 8, residues mod vp (QR) / vm (QNR)
    qr=[a for a in range(1,vp) if ls(a,vp)==1]; qn=[a for a in range(1,vm) if ls(a,vm)==-1]
    r1=(-pow(K,-1,b))%b; r2=((16*h-1)*pow(K,-1,32*h))%(32*h)
    sol=crt([b,32*h,8,vp,vm],[r1,r2,1,random.choice(qr),random.choice(qn)])
    if sol is None: continue
    a0,mod=int(sol[0]),int(sol[1])
    p=None
    base=random.randrange(10**24,10**25)//mod*mod+a0
    for k in range(5000):
        if isprime(base+k*mod): p=base+k*mod;break
    if p is None: continue
    assert ls(vp,p)==1 and ls(vm,p)==-1
    assert ls(n,p)==-1   # the reciprocity claim in §8
    JK=(p*K+1)//(16*h); assert (p*K+1)%(32*h)==16*h and JK%2==1 and JK%b==0
    M=16*K*vp*vm
    while True:
        x=nextprime(random.randrange(10**2,10**3))
        if M%x==0: continue
        y=pow(x,-1,M)+M*random.randrange(1,50)
        if isprime(y) and ls(x*y,p)==1: break
    C=x*y; m=n*C
    R0=(m+4)//K; D=ceil(4*p+R0,m)
    while (D+p)%16: D+=1
    R=m*D-4*p; j=(R-R0)//(16*h); assert (R-R0)%(16*h)==0 and j%b==0
    Rn=(n+4)//K; Dn=F(4*p+Rn,n)
    assert Dn==C*D-F(C-1,K)-16*F(j,b) and Dn.denominator==1
    Dn=int(Dn); assert (Dn+p)%16==0 and Dn<p and Rn>4
    rpn=4*ceil(n,4*Rn)*Rn-n; assert rpn==Rn+4
    g=F(p+Dn,16*Rn); assert g==F(JK,b) and g.denominator==1 and ls(int(g),p)==-1
    X=F(p+Dn,4); Y=F(p*K+1,4)
    assert F(1,X)+F(1,p*Y)+F(1,n*g*Rn)==F(4,p)
    assert p==16*Rn*g-Dn and (64*g+1)==K*Dn
    hits+=1
print("hits",hits,"tries",tries)
```
