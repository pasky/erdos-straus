# Hostile cross-lab review: z131 WILD (pooled completion, 36/π² arbitrary-q HJ bound)

Reviewer: Claude Opus (side agent z131-rwild). Author: Astra. Object: `notes/z131/WILD.md` at `41333c8d9`
(`git diff a0563abc2..41333c8d9` touches only that note; no lane scripts or data exist to audit).
Sources checked against: `notes/z93/GLUE.md` §§9.1–9.3, 10, 11 (incl. the "why this does not propagate" budget),
`notes/z86/WILD.md` §2 (ABH constant 6/π² per `log p log₂p`), `notes/z128/WILD.md` §0, `STATUS.md` §1B at the pin.

## Verdict: **ACCEPT-WITH-FIXES**. Triage RECORD (repository q-coefficient only) is confirmed

I found no mathematical gap in §§1–4. The bilinear estimate (1), the correlation bound (2), the large-k
approximation, every exponent in (8), the axis terms, the separated supply in §3 and the join in §4 all
check line by line. Several independent replays agree (below). The required fixes are about form and scope,
mainly the STATUS delta wording. **Not a CLAIMED ES proof.** The note claims no ES or λ≤3 consequence, and none follows.

## 1. Main deduction, reconstructed

* Target: 6(1+2b)/π² with b=2.5+δ gives (36+12δ)/π² → 36/π². GLUE (21) has b>47/16, which gives 165/4=41.25 (replayed exactly).
  The only new ingredient is the large-k error term at α=b/(1+b)≈5/7.
* **Consistency with GLUE's own obstruction (GLUE §11 last paragraph).** GLUE says the large-k step needs a saving
  `J^s`, `s>(3−4α)/(2(1−α))`. At α=5/7 this gives s>1/4. GLUE notes that its bound only limits *fixed-l*
  cancellation on j, and "does not rule out more cancellation in the bilinear sum". WILD gets cancellation by pooling z=hl.
  This makes a bilinear sum of length Z≈q², J≈q at modulus X≈q^3.5. The saving in (1) is exactly
  `(R/J)^{1/2}=M^{1/4}Z^{-1/2}=q^{-1/4}`, plus `q^{-δ/2}` from the X growth. That is precisely the budget, so the
  mechanism is consistent with GLUE's limit analysis rather than contradicting it.

## 2. §1 estimate (1)–(2): line-by-line

* **CRT.** With A_R=A·M̄², A_M=A·R̄² the trace factorises (put t=M̄s in the R-part). I replayed this at
  X=7·31·67 for 60 random (A,z,j): maximum error 8e-15.
* **Cauchy over (a,z).** First factor: `|K_r(x,y)|≤2` unless r|x and r|y, where it is ≤√r. So
  `|K_R(·,a)|≤2^ω(R)(z,R)^{1/2}` uniformly in a, and `∑_z(z,R)≤Zτ(R)`. That gives ≤X^o(1)RZ. Second factor:
  the diagonal is X^o(1)JZ. The off-diagonal has ≤4J²/R pairs (needs R≤J, which holds since R≤q^.5+τ<J), and
  `(Rn,M)=(n,M)` because (R,M)=1. The square root gives `√(RJ)Z + JZ^{1/2}M^{1/4}(1+Z/M)^{1/2}`, which is ≤ (1)'s bracket.
  I checked this by hand.
* **(2).** The completed z-correlation is `∑_{t,t+v units} e_M(j/t − j'/(t+v))` (normalisations cancel exactly).
  Locally at r∤j−j' there is always a simple pole (at 0 if r∤j, else at −v), and v≡0 gives a Ramanujan sum.
  At r|j−j' the trivial bound r applies. The interval completion gives (1+Z/M)·log M.
  Replay: local sums at r∈{101,211,307}, 900 random (c,j,j',v) with r∤j−j': max |S|/(2√r+2)=0.944.
  The full correlation at M=31·67, Z=900, J=70 (including (j−j',M)>1) has max ratio 0.101 to
  `(1+Z/M)√M(j−j',M)^{1/2}log M`.
* (1) uses only Weil's Kloosterman bound and rational-function Weil at primes. No Katz–Deligne or Pólya–Vinogradov is needed.
  The note's input list is correct in substance (see fix W2 on naming).

## 3. §2: approximation, Poisson and exponent transitions

* **Cells.** In the enlarged cell, `l≤P/k≤P/K` makes the count an upper bound. The shrunk minorants are
  disjoint, which gives the lower bound. The overcount per cell is ≈Pη²/2 over ≈log X/η cells, so the bracket gets O(η log X).
  The floor errors are geometric, O(ρUP/X). The first-cell overlap with k≤k₀ only overcounts in the upper bound, and the
  minorants vanish at k₀. This is two-sided, as the inclusion–exclusion with μ(d)<0 requires. ✓
* **(7).** `ŵ_K(h/X)=K·ŵ(h/H)`, and Y is Poissoned over units. The zero mode is `ρKU/X·(masses)`. The sign and inversion
  convention matches `K_X(ghl,j)` (t=1/Y). ✓
* **Truncation.** X/U≤q, so `|j|>2q^{1+τ}` means `|jU/X|≥2q^τ`, which beats the η-dependent decay. The h-transition
  is η²K, which gives `|h|>Hq^τ`. H≥Td²≥1 and |K_X|≤√X. ✓
* **Axes.** `|c_X(w)|≤(w,X)` and `(hl,X)≤(h,X)(l,X)`. The total is `(U/X)(Hq^τ+J)X^o(1)≈q^{2τ+o(1)}`, which is o(U) by
  a margin of q^2.5. (I first misread this as ≈U; it is not.) ✓
* **Pooling.** `|α_z|≤τ(|z|)·sup|F|`, with Z=H²q^τ≤q^{2+3τ}<M, so (1+Z/M)≍1. Error/U is exactly
  `X^{-1/2}Hq^τJ[…]`, with the third term independent of H. Since H≤X/k₀≤q^{1+τ} in every cell, the worst case is
  the first cell. The number of cells is O(η⁻¹log X). ✓
* **Exponents** (exact rationals over a 99-point grid δ∈(0,.01), τ=δ/100):
  e₁=−δ/2+3τ (max e₁/δ=−0.47), e₂=−1/2−3δ/4+13τ/4 (max −0.500 ≤ −.49), e₃=−δ/4+7τ/4 (max e₃/δ=−0.2325 ≤ −δ/4+2τ),
  axes negative. Also M∈[q^{3+δ−τ}/2,q^{3+δ+τ}], R≤J, H≤q^{1+τ}. ✓
* **Small k≤k₀=Uq^{-τ}.** This is verbatim GLUE §9.1/§11.2 (reviewed). Separation (3) at ξ=.01 gives
  J≪√(UX/q^{1.01})≤Uq^{-.005}. τ(X)k₀ and k₀q^{τ/3} are power-small. ✓
* **Finish.** The T-sum up to ⌈W(X)⌉≤(log X)² is within (6)'s uniformity. Σ(log T)/T=O((log₂X)²), and the O(η log X) term
  gives O(η)W. The order of choices (B, then η) is correct. Markov leaves a fraction ≥(2ε/3)/(6/π²+ε). ✓

## 4. §§3–4: supply and join

* **ABH branch.** p≤2qU²≈q^{6+2δ} gives (6/π²)(6+2δ)=(36+12δ)/π². This matches the z86 constant and GLUE §10's analogue
  (42+12δ at q^{7+2δ}). It covers q>p. It needs p→∞: the bounded-p case is trivial but not stated (W4).
  Mixed prefix: 12b/π²=(30+12δ)/π²<target. ✓ Harmonic Cauchy: U/s≥q^{1.2+δ}, a power of U. ✓
* **Slope uniqueness.** The cross determinant is <2q^{2.02} (each coordinate is ≤q^{1.01}). With qz≥q^{2.12−τ} this is fine.
  If q divides a coordinate it divides both, which forces |cl|≥q². The reduced pair satisfies the congruence mod q (q∤m).
  Then (t/q)=(p/q)=(q/p)=−1, using p≡1 (4). ✓
* **D detection.** Suppose s|a₀−pb₀. Then (a₀b₀/s)=(p/s)=(s/p)=χ(s)=1, which contradicts (t/s)=−1. So D|m, and
  |m|≤q^.505<q^.51<D. ✓ The sieve is verbatim GLUE §10 (level q^.08, remainder q^1.09 vs V≥q^1.2). R and z′ are excluded.
  The distinct-prime collision probability is ≤ max P(s)=o(1). ✓
* **Sizes.** z∈[q^{1.1199},q^{1.1401}]⊂[q^1.1,q^1.2]. zD≤q^{2.4401}≤q^2.45, so w≥q^{.05+δ}. X=qRz′Dw is squarefree and R|X.
  u has boundedly many prime factors >q^.01. Negative u are o(U), so χ(X)=−1. ρ comes from the mean of u/φ(u). p∤X since p>2qU². ✓
* **Join.** I replayed 242 random joins with p>2XY prime (my HJ/continuant code): continuant=p, XA≡Y (mod p),
  middle digit integral and ≥2, length additive, inversion preserves length. 0 failures.
  The Y-wing multiplicity is ≤1+1/(2c). W(X)+W(Y)≤(6+2δ+o(1))W(q). ✓

## 5. Required fixes (by location)

* **W1 (§0 STATUS delta, required).** "Replace only the arbitrary-q upper coefficient" is ambiguous. The STATUS §1B row at the pin
  carries both GLUE (21) 165/(4π²) and the z128 RECORD 39.954/π² (unconditional for q≥(log p)^17, GRH otherwise).
  Since 36<39.954 and WILD needs no GRH or range condition, **both** are superseded. Replace them by one clause, e.g.
  "uniformly as q→∞, λ(p)≤(36/π²+o(1)) log q log₂q (z131 RECORD, `notes/z131/WILD.md`, PROVED rel. ABH,
  Barkan–Hickerson, Weil (Kloosterman and rational-function, prime moduli), lower linear sieve, Mertens, reciprocity,
  GLUE §§9.1,10 and z86 WILD §2/Z68_SIGN gluing; supersedes GLUE (21) and z128 WILD)". Keep the z86 order statement and the
  p-only records. FRONTIER and WAVES must follow at export (`git grep -n 'z128/WILD\|165/(4π²)\|39.954'`).
* **W2 (§0 Label, required).** Name the inherited inputs explicitly instead of "the gluing, metrical, small-k lattice and sieve
  inputs below": z86 WILD §2 transfer, Z68_SIGN Lemma 1, GLUE §9.1 small-k lattice argument, GLUE §§9.3/10
  mixed-prefix/harmonic/sieve argument, Weil's Kloosterman bound. Also say that Katz–Deligne and Pólya–Vinogradov
  (needed by GLUE (21)) are **not** used.
* **W3 (§3, notation).** The slope "a/c" clashes with the label a of §2 and the coordinate c of (3), and t=ac then reads ambiguously.
  Write the reduced slope as a₀/b₀ with (c,l)=m(a₀,b₀), and state that the congruence holds mod q because q∤m.
* **W4 (§3 first sentence).** Add "if p stays bounded the claim is trivial". The ABH branch is used with p→∞ and also covers q>p.
* **W5 (§1 proof wording).** "Its mean square summed over z" should read "Σ_z|α_z|²|K_R(A_Rz,a)|²". In §2 state Z<M for
  (1+Z/M)≍1 and R≤J at the application (both hold, but both are used silently).
* **W6 (§0 Review).** Point to this review after the fixes.
* Optional: the "Screen and route" paragraph (three-letter target, inner residues) is hard to parse and is not used in the proof.
  Consider trimming it to one sentence.

## 6. Coverage and what was not checked

* **Checked by hand, line by line:** §0 claims and scope; §1 in full; §2 large-k in full, with the small-k
  modifications against GLUE §9.1/§11.2; §3 and §4 in full against GLUE §§9.3, 10 and 11.3.
* **Checked numerically:** the CRT identity; the local Weil correlation; the shape of (2), including common factors;
  all exponents of (8) and the axis terms as exact rationals; the coefficients 36 and 165/4; the z and zD exponent ranges;
  242 joins (sign, integrality, length).
* **Not checked:**
  * the ABH/Barkan–Hickerson inheritance, i.e. the z86 6/π² metrical constant;
  * the GLUE §9.1 digit-to-lattice injection and the "L ≤ 1+even sum" bound (DEDEKIND_ES §2);
  * the lower-linear-sieve details, which are verbatim from GLUE §10 and were reviewed twice there.
  
  No numerical test of (6) at scale was run, since power savings are invisible at feasible sizes. No priority search and
  no Lean. The large-k estimate is asymptotic with ineffective implied constants; no effective onset is claimed.
* **Gate.** This is a repository record (not published). The AGENTS gate needs one cross-lab review, which this is.
  Given the campaign norm of two reviews per λ record, a second independent Opus pass before STATUS promotion is recommended, not required.

## Appendix: replay script (ran as `uv run --offline --no-project --with numpy python replay.py` under
`ulimit -v 2000000; timeout 120`, in a `mktemp -d` scratch dir; ≈30 s, <300 MB)

```python
import numpy as np, math, random
from fractions import Fraction as Fr
random.seed(1)
def e(x): return np.exp(2j*np.pi*x)
def units(m): return np.array([t for t in range(1,m) if math.gcd(t,m)==1])
def Kn(x,y,m,U=None,inv=None):
    # normalized Kloosterman m^{-1/2} sum_t* e((x t + y/t)/m)
    if U is None: U=units(m); inv=np.array([pow(int(t),-1,m) for t in U])
    return (e(((x*U + y*inv)%m)/m)).sum()/math.sqrt(m)
out=[]
# (a) CRT factorisation K_X(Az,j)=K_R(A_R z,j)K_M(A_M z,j), A_R=A*Mbar^2, A_M=A*Rbar^2
R,M=7,31*67; X=R*M
UX=units(X); invX=np.array([pow(int(t),-1,X) for t in UX])
UR=units(R); invR=np.array([pow(int(t),-1,R) for t in UR])
UM=units(M); invM=np.array([pow(int(t),-1,M) for t in UM])
mx=0
for _ in range(60):
    A=random.choice([a for a in range(1,X) if math.gcd(a,X)==1]); z=random.randint(-500,500); j=random.randint(-60,60)
    lhs=Kn(A*z,j,X,UX,invX)
    AR=A*pow(M,-2,R)%R; AM=A*pow(R,-2,M)%M
    rhs=Kn(AR*z,j,R,UR,invR)*Kn(AM*z,j,M,UM,invM)
    mx=max(mx,abs(lhs-rhs))
out.append(f"(a) CRT factorisation max err over 60 samples: {mx:.2e}")
# (b) local complete correlation sum_{t,t+v units} e_r(c(j/t-j'/(t+v))) vs 2sqrt r +2 when r∤j-j'
worst=0
for r in [101,211,307]:
    inv=[0]+[pow(t,-1,r) for t in range(1,r)]
    for _ in range(300):
        c=random.randint(1,r-1); j=random.randint(0,r-1); jp=random.randint(0,r-1); v=random.randint(0,r-1)
        if (j-jp)%r==0: continue
        s=sum(np.exp(2j*np.pi*(c*(j*inv[t]-jp*inv[(t+v)%r])%r)/r) for t in range(1,r) if (t+v)%r)
        worst=max(worst,abs(s)/(2*math.sqrt(r)+2))
out.append(f"(b) local correlation |S|/(2sqrt r+2) max over 900 samples (r∤j-j'): {worst:.3f}")
# (c) correlation (2) on M=31*67 incl. (j-j',M)>1, sharp z interval 0<|z|<=Z
Z=900; A=12345%M
zs=np.array([z for z in range(-Z,Z+1) if z]); J=70
Kt=np.array([[ (e(((A*z*UM + j*invM)%M)/M)).sum()/math.sqrt(M) for j in range(-J,J+1)] for z in zs])
ratio=0
for a in range(2*J+1):
    for b in range(a+1,2*J+1):
        jj=(a-J)-(b-J); corr=abs((Kt[:,a]*np.conj(Kt[:,b])).sum())
        bound=(1+2*Z/M)*math.sqrt(M)*math.sqrt(math.gcd(jj,M))*math.log(M)
        ratio=max(ratio,corr/bound)
diag=max(abs((Kt[:,a]*np.conj(Kt[:,a])).sum())/(2*Z) for a in range(2*J+1))
out.append(f"(c) max corr/((1+Z/M)sqrtM (dj,M)^.5 logM) = {ratio:.3f}; diag/(2Z) max {diag:.2f} (τ-type factor)")
# (d) exponents of (8) exactly, δ grid
worst=[-9,-9,-9]
for k in range(1,100):
    d=Fr(k,10000); t=d/100
    sx=(Fr(7,2)+d)/2
    e1=(1+t)+t+((Fr(1,2)+t)+(1+t))/2-sx
    e2=(1+t)+t+(1+t)-(3+d-t)/4-sx
    e3=t/2+(1+t)+(3+d+t)/4-sx
    assert e1<=-d/2+3*t and e2<=Fr(-49,100) and e3<=-d/4+2*t and max(e1,e2,e3)<0
    # axes: (U/X)(Hq^t+J) exponent vs U
    ax=-(1)+(1+2*t)-(Fr(5,2)+d); assert ax<0
    worst=[max(worst[0],float(e1/d)),max(worst[1],float(e2)),max(worst[2],float(e3/d))]
out.append(f"(d) exponents OK on δ∈(0,.01) grid; max e1/δ={worst[0]:.3f}, max e2={worst[1]:.3f}, max e3/δ={worst[2]:.4f}")
# coefficient arithmetic
out.append(f"(d') 6(1+2*2.5)={6*(1+5)}, GLUE 6(1+2*47/16)={6*(1+2*Fr(47,16))}; zD<=q^{1.14+.0001+1.3}; z range [{.5-1e-4+.62},{.5+1e-4+.64}]")
# (f) gluing replay: HJ words
def hj(n,d):
    w=[]
    while d:
        b=-(-n//d); w.append(b); n,d=d,b*d-n
    return w
def cont(w):
    # value of [[w1,...]] as fraction num/den
    n,d=1,0
    for b in reversed(w): n,d=b*n-d,n
    return n,d
def isprime(n):
    if n<2: return False
    i=2
    while i*i<=n:
        if n%i==0: return False
        i+=1
    return True
bad=0;cnt=0
for _ in range(400):
    X=random.randint(20,300); Y=random.randint(20,300)
    if math.gcd(X,Y)!=1: continue
    p=random.randint(2*X*Y+1,20*X*Y)
    while not isprime(p): p+=1
    if X%p==0 or Y%p==0: continue
    Xp=(-p*pow(Y,-1,X))%X; Yp=(-p*pow(X,-1,Y))%Y
    if Xp==0 or Yp==0: continue
    a=pow(Xp,-1,X)  # should equal -Y/p mod X
    assert a==(-Y*pow(p,-1,X))%X
    assert len(hj(X,a))==len(hj(X,Xp))
    mid=(p+Xp*Y+X*Yp)
    assert mid%(X*Y)==0 and mid//(X*Y)>=2
    w=list(reversed(hj(X,Xp)))+[mid//(X*Y)]+hj(Y,Yp)
    n,dd=cont(w); cnt+=1
    if not(n==p and (X*dd-Y)%p==0 and len(w)==len(hj(X,Xp))+1+len(hj(Y,Yp))): bad+=1
out.append(f"(f) joins replayed {cnt}, failures {bad}")
print("\n".join(out))
```

Output:
```
(a) CRT factorisation max err over 60 samples: 7.93e-15
(b) local correlation |S|/(2sqrt r+2) max over 900 samples (r∤j-j'): 0.944
(c) max corr/((1+Z/M)sqrtM (dj,M)^.5 logM) = 0.101; diag/(2Z) max 1.01 (τ-type factor)
(d) exponents OK on δ∈(0,.01) grid; max e1/δ=-0.470, max e2=-0.500, max e3/δ=-0.2325
(d') 6(1+2*2.5)=36, GLUE 6(1+2*47/16)=165/4; zD<=q^2.4401; z range [1.1199,1.1401]
(f) joins replayed 242, failures 0
```
