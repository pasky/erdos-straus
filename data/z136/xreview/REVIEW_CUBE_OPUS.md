# Hostile review: z136 CUBE (`notes/z136/CUBE.md` at 1746c2ec6)

Reviewer: Claude Opus (z136-rcube), independent cross-lab review of Astra work. Internal only.
Scope requested: §§0–3, 6; the algebra at a fixed C; the role of k and of repeated exchanges in the G₂ cycle. I also
read §§4–5 line by line, because §6 depends on them.

**Verdict: ACCEPT-WITH-FIXES** (all fixes are minor: wording, scope and citations). I found no mathematical error. There
is no CLAIMED proof of ES. Triage BARRIER-SCOPED and "STATUS delta: none" are appropriate.

## 1. What I checked, and how

**By hand, line by line.**
* §1: B, B′ ≡ 3 (4) and prime to p; K′ ≡ −p³ (C) by inversion; (3), (4); R integral and ≡ 3 (4).
* §1: the relations Y_iY_{i+2} = Y_{i−1}+Y_{i+1}+3 and Z_iZ_{i+1} = (1+Y_i)³, by full expansion.
* §1: Z = (16g, 4F, K′/p³, K/p³); Fg = N³; FK′ = 16x³; NT = xx′ and the 4/p-type identity (6); w = F/N. I checked the
  last against BILATERAL §1 (2), using x′ = (pT+k)/C.
* §2: the rank-one normalisation (rows are integer multiples of a primitive vector) and the coprimality (b+pa, ab) = 1.
* §2: (7), eh = 4λ, and the converse of (8). As a polynomial identity, BC − p³ = 4λb(ehbcd − p(d+pc)) = e²hb³.
* §2: the guard. k | T³ ⇔ 4 | λeb³ ⇔ 4 | λe, since b even forces h, c, d odd and hence 4 | e.
* §2: payment ⇔ F | N² ⇔ 4c | ea² ⇔ (9), using (c, ea) = 1. k | T² ⇔ d = 1 ∧ 4 | e. The three denominators, and the
  identity 4Dhab = b + pa + ph, which shows it is Type I.
* §2: both directions of the proof of (2). This includes the step p ∤ X: if p | X then p | d | T.
* §3: the reciprocity sign (q/C) = (−C/q) = 1 for q | T, the case of 2 included, hence (p/C) = −1; D ≥ ℓ.
* §3: (10), including a + h = bR. The bounds (11): b ≤ 2p/(4D−1) holds for **all** a, h ≥ 1, so the case B ≥ 7 is not
  even needed for it. The constant 15/44.
* §3: both attaining tuples, and (12).
* §4: (13), uniformly for C ≥ p^{27/14}. The one-state threshold u³ ≥ 12. (14), via R m = Q² + 3pQ + 3p² + C.
* §4: the cubic curve; its leading form; the line-component exclusion, including the H = 0 substitution
  L² + pL + p²R₁L = R₁L³; and the A = A³ contradiction.
* §4: Siegel. The leading form is squarefree, so there are three smooth points at infinity. Irreducibility over ℂ
  follows, since any reducible plane cubic contains a line.
* §5: (15) and (16), from R L = P + H. In case Q = B′ the sign argument forces (1+j)³ − s ≥ 1, and the comparison
  P ≫ u⁵ holds.
* §5: in case Q = B, 4Dh ≫ √(ℓpRu) ≫ s. Then m ≫ √(ℓp)/u⁷.
* §5, exceptional equality: S = b³ − ma³ and 4DS = m(2a+bR); (a, 2a+bR) = 1; (S, 2a+bR) | 8 + mR³, which gives
  S ≤ m(8+mR³). Then Roth or the cube gap, and finally p ≪ R¹⁰ against R ≪ p^{1/14}.
* §6 family 1, algebra: (p+4)(p²−4p+16) = p³+64; C ≡ 7 (8); T = (5p²−p+4)/19 is even.
* §6 family 2: (−C/q_i) = (q_i/C) = 1; k ≡ 1 (C) gives C | p³+4k; v_{q_i}(T) = 1 gives k ∤ T² exactly when some
  e_i = 3; the count 4^J − 3^J; the CRT moduli are coprime; the size bookkeeping.

**By computer** (uv + sympy, `ulimit -v 2000000`, one process; every run took under 1 s of compute; scratch in a
`mktemp -d`; the scripts are in the appendix).
1. *Symbolic.* The §4 claim "the polynomial changes sign on replacing L by L+M with 1↔2, M→−M" is an **identity**:
   `expand(f(L,R1,R2,M) + f(L+M,R2,R1,−M)) == 0`.
2. *The §3 example*, p = 3361, C = 588279, T = 2·5²·7·13·653. There are exactly two hits at this C: k = 875 (m = 3500,
   not paid, R = 1385859) and k = 16T³/7062848 (m = 7062848, paid, R = 687).
   * (2) holds via d = 175, z = 26 (D = 26, a = 34, b = 1, h = 653).
   * The Type I identity holds exactly.
   * ℓ(3361) = 11, and 3500 < 4ℓp = 147884, as (12) requires.
3. *Exhaustive check at small p.* For p ∈ {5, 13, 17, 29, 37, 41}, all C ≡ 3 (4) with (C,p) = 1 and C < p³/2 + p², and
   all k | T³: 381 hits, 40 paid C, 49 C with two or more states. Every hit satisfies all of:
   * the identities (3)–(8), positivity of Z, the Y/Z relations, w = F/N;
   * the rectangle normalisation, (7) with eh = 4λ, the guard, k = λhd³, F = λhc³;
   * payment ⇔ (9) ⇔ BILATERAL's UV | N; k | T² ⇔ d = 1 ∧ 4 | e;
   * a + h = bR, and the payment denominators sum to 4/p;
   * (C/p) = −1, and states differ by multiples of 4C.

   At each C, "some k pays" ⇔ (2), tested by direct divisor search. Every paid C satisfies the general-ℓ form of (11),
   3p + 4ℓ ≤ C ≤ p³/3 + (p+3)³/(12ℓ), and every paid hit satisfies (12). There were **0 failures**.
4. *§3 attainment* at p = 26881 and p = 45361 (both ≡ 1 (840) and ≡ 8 (11), with ℓ = 11). Both tuples give actual paid
   hits, at C = 3p+44 and C = p³/3 + (p+3)³/132 exactly.
5. *§6 family 1* at p = 5881, 21841, 101641. The only state at C = (p²−4p+16)/19 is m = 64 (two hits, i.e. both
   orientations). No k pays, and (2) fails by direct search. This is consistent with §5, though §5 itself is
   asymptotic.
6. *§6 family 2*, a toy instance with C = 23 and J = 2 (q = 967, 1013), built by CRT exactly as in the note. It gives
   the prime p = 195888154809731161 ≡ 1 (840), ≡ 8 (11). All 7 = 4² − 3² values of k are hits with k ∤ T². (2) fails,
   since C < 3p.

## 2. Substance: the main deductions

* **The closure in §1 is correct and formal.** Both orientation swaps are inside the cycle: K ↔ K′ is the reflection
  fixing Y₀ and Y₂. The reversed orientation is a hit iff 4 | k. In the example, k = 875 is odd, which is why exactly
  two hits appear rather than four. Every exchange stays at the same unordered {K, K′}, so the same R and C.
  Repeated exchanges therefore cannot change k beyond this one swap. A cyclic rotation cannot produce a new square
  shift either: the p-adic valuations (+1, −1, −2, −1) of (Y₀…Y₃) pin which entry is C/p², and pB or p³R is not prime
  to p. Changing k is thus genuinely outside the Y-cycle, which is why §§4–5 exist.
* **The payment test (2) and the dyadic guard are correct.** (2) is, in substance, the classical Type I
  parametrisation written at a fixed square shift; compare Elsholtz–Tao's Type I parametrisation. The note makes no
  priority claim, so this is acceptable, but a one-line pointer would help.
* **§3 is correct and sharp.** The bounds (11) are attained on the stated progression.
* **§4 is correct.** The only delicate step is the claim that the curve is the same after relabelling; it is now
  verified symbolically. The theorem is ineffective (Siegel), and it bounds **states**. Each state carries at most two
  k, so "at most two states" means at most four k.
* **§5 is correct**, and it really is Siegel-free as stated. The ineffective input is Roth, and only for non-cube m in
  the exceptional equality. For m a cube, as in §6 family 1 with m = 64, every step is effective in principle, though
  no threshold is computed.

## 3. Required fixes (by location)

1. **§0 Result.** "very few choices at C ≫ p²" is vague. Replace it with the actual statement: for all sufficiently
   large p (threshold ineffective, Siegel), C ≥ δp² carries at most two states (≤ 4 values of k), and
   C ≥ (1/(∛12−1)+ε)p² carries at most one.
2. **§4 statement.** "at every sufficiently large such prime" has no antecedent. Write "every prime p ≡ 1 (4) larger
   than an ineffective p₀(δ)".
3. **§5 proof, first line.** "paid C is bounded by (10)" should cite (11).
4. **§6 family 1.** Say "for all sufficiently large p in the progression" explicitly. Optionally note that m = 64 is a
   cube, so Roth is not used, and that small-p replay finds no (2) at p = 5881, 21841, 101641.
5. **§6 family 2.**
   * State that "no k pays" there follows from the trivial lower cutoff C < 3p+4ℓ of (11), not from §5. It shows that
     a large asymmetric hit count says nothing about payment; it is not a no-repair result inside the payment scale.
   * State that "soluble" comes from the §3 Type I identity, which pays at C = 3p+44 for p ≡ 1 (840), p ≡ 8 (11).
     Make the same point in family 1, where p ≡ 8 (11) is optional.
6. **(Optional) §1 terminology.** (5) is the coefficient-free rank-2 exchange recurrence with exponents (1, 3), whose
   period 8 is the classical G₂ periodicity (Fomin–Zelevinsky). Calling it a "Y-system" is loose but harmless. Cite
   the periodicity, or keep "no periodicity theorem is needed", which is true.
7. **(Optional) §2 guard sentence.** Rephrase as "k | T³ ⇔ 4 | λeb³ ⇔ 4 | λe (for b even, 4 | e is forced)". At
   present "this follows immediately" reads as if the guard were an extra hypothesis.

## 4. Falsifiers and scope

* The scope line is accurate: one prescribed C and all k at it; not a different C, not other words, not ES.
* The "Gap" paragraph is honest.
* F1: the sign (p/C) = −1 was replayed in all 381 small-p hits.
* F2–F4 were read only, not replayed.
* The no-repair results are asymptotic and ineffective, and the note says so.

## 5. What I did not check

* Priority and literature beyond the Type I remark.
* The JUNCTION and director provenance of the "4F+1, 16g+1 projections".
* FRONTIER §4 screens F2–F4, beyond reading them.
* Explicit thresholds in §§4–5.
* Hits with C > p³/2 in the brute-force check. Paid C are fully covered by (11); unpaid large C were not enumerated.
* Linnik and auxiliary-prime details beyond the J = 2 toy instance.
* §§4–5 sharpness, i.e. whether two states with C ≥ δp² occur infinitely often.

## Appendix: replay scripts (run from a `mktemp -d`)

`uv run --offline --no-project --with sympy python {chk,brute,fam}.py`. `brute.py` and `fam.py` reuse the functions in
`chk.py` via `exec` of its head.

```python
import sympy as sp
from math import gcd, isqrt
from sympy import factorint, divisors, isprime
# 1. symbolic: sign symmetry in §4
L,p,R1,R2,M=sp.symbols('L p R1 R2 M')
def f(L,R1,R2,M):
    H=R1*(L-p)-1; P=1+p*R1
    return (R1-R2)*L**3-M*R2*(L**2+p*L+p**2*P)+M*H*(2*L+p+M)
f1=f(L,R1,R2,M); f2=f(L+M,R2,R1,-M)
print("sign symmetry f2+f1 ==0:", sp.expand(f1+f2)==0)
# line L=A(p+1/R1) substitution check
A=sp.symbols('A')
g=sp.expand(f1.subs(L,A*(p+1/R1)))
print("coeffs in p for line:", [sp.factor(c) for c in sp.Poly(g,p).all_coeffs()][:2])
# (8),(10) symbolic from parametrization: given lam,a,b,c,d with (7)
lam,a,b,c,d,e,h=sp.symbols('lam a b c d e h',positive=True)
# solve p from b+pa=hcd: p=(hcd-b)/a ; and d+pc=eab constraint; lam=eh/4
from fractions import Fraction as Fr
def lnr(p):
    q=2
    while True:
        if isprime(q) and pow(q,(p-1)//2,p)==p-1: return q
        q+=1
def hit_data(p,C,k):
    T=(p*p+C)//4; K=4*k; Kp=16*T**3//k
    assert (16*T**3)%k==0
    B=(p**3+Kp)//C; Bp=(p**3+K)//C; assert (p**3+Kp)%C==0 and (p**3+K)%C==0
    Rn=B+Bp+3*p; assert Rn%C==0; R=Rn//C
    assert R%4==3 and B*Bp==p**3*R+C+3*p*p and C*C*R==K+Kp+2*p**3+3*C*p
    x=(p+B)//4; xp=(p+Bp)//4; N=(1+p*R)//4
    assert N*T==x*xp
    F=(B*R-1)//4; assert (B*R-1)%4==0; assert (Bp*R-1)%16==0; g=(Bp*R-1)//16
    assert F*g==N**3 and F*Kp==16*x**3
    # Y-system
    Y=[Fr(p*R),Fr(B,p),Fr(C,p*p),Fr(Bp,p)]
    Z=[Y[i-1]*Y[i]-1 for i in range(4)]
    for i in range(4):
        assert Y[i]*Y[(i+2)%4]==Y[i-1]+Y[(i+1)%4]+3
        assert Z[i]*Z[(i+1)%4]==(1+Y[i])**3 and Z[i]>0
    assert Z==[16*g,4*F,Fr(Kp,p**3),Fr(K,p**3)]
    # w = F/N vs BILATERAL
    assert Fr(R*C*T,p*T+k)-1==Fr(F,N)
    # rectangle
    a=N//gcd(N,x); bb=x//gcd(N,x); c=N//gcd(N,xp); dd=xp//gcd(N,xp)
    lam=N//(a*c); assert lam*a*c==N and lam*bb*c==x and lam*a*dd==xp and lam*bb*dd==T
    assert 4*lam*a*bb*c*dd==(bb+p*a)*(dd+p*c)
    assert (dd+p*c)%(a*bb)==0 and (bb+p*a)%(c*dd)==0
    e=(dd+p*c)//(a*bb); h=(bb+p*a)//(c*dd); assert e*h==4*lam and (4*lam*e)%1==0 and (lam*e)%4==0
    assert B*R-1==e*h*h*c**3 and Bp*R-1==e*e*h*a**3 and B*C-p**3==e*e*h*bb**3 and Bp*C-p**3==e*h*h*dd**3
    assert k==lam*h*dd**3 and 4*F==4*lam*h*c**3
    pays=(N*N)%F==0
    # BILATERAL pay: w=F/N reduced, U*V | N
    w=Fr(F,N); assert pays==((N % (w.numerator*w.denominator))==0)
    assert pays==(c==1 and e%4==0)
    assert ((T*T)%k==0)==(dd==1 and e%4==0)
    if pays:
        Dd=e//4; dens=(p*Dd*h*a,Dd*h*bb,Dd*a*bb)
        assert Fr(1,dens[0])+Fr(1,dens[1])+Fr(1,dens[2])==Fr(4,p)
        assert dens==(p*N,x,N*(1+Fr(1)/w)/R)
        assert a+h==bb*R
    return dict(R=R,m=min(K,Kp),pays=pays,B=B,Bp=Bp,K=K,Kp=Kp)
def cond2(p,C):
    T=(p*p+C)//4
    for d in divisors(T):
        if p*d>=C: break
        if (C-p*d)%4: continue
        z=(C-p*d)//4
        if z>0 and ((T//d)**2)%z==0: return True
    return False
def hits(p,C):
    T=(p*p+C)//4
    fac=factorint(T); out=[]
    # divisors of T^3
    ds=[1]
    for q,e in fac.items():
        ds=[x*q**i for x in ds for i in range(3*e+1)]
    for k in ds:
        if (p**3+4*k)%C==0: out.append(k)
    return out
# §3 example
p=3361;C=588279;T=(p*p+C)//4; print("T",T,factorint(T))
for k in [875,16*T**3//7062848]:
    print(k, hit_data(p,C,k))
print("cond2",cond2(p,C)," all hits:",[(k,hit_data(p,C,k)['m'],hit_data(p,C,k)['pays']) for k in hits(p,C)])
print("l(3361)",lnr(3361), "4l p",4*lnr(3361)*p)
```

```python
# brute.py
exec(open('chk.py').read().split('# §3 example')[0])
import time
t0=time.time()
stats=dict(hits=0,paid=0,pairs=0)
bad=[]
for p in [5,13,17,29,37,41]:
    l=lnr(p)
    for C in range(3,p**3//2+p*p,4):
        if C%p==0: continue
        hs=hits(p,C)
        if not hs: continue
        assert pow(C,(p-1)//2,p)==p-1   # (C/p)=-1
        ds=[hit_data(p,C,k) for k in hs]
        stats['hits']+=len(ds)
        anypay=any(x['pays'] for x in ds)
        if anypay!=cond2(p,C): bad.append(('cond2',p,C))
        if anypay:
            stats['paid']+=1
            if not (3*p+4*l<=C<=Fr(p**3,3)+Fr((p+3)**3,12*l)): bad.append(('bd11',p,C))
            for x in ds:
                if x['pays'] and not (x['K']>=12*l*p*p and x['Kp']>4*l*p): bad.append(('12',p,C))
        states=sorted(set(x['m'] for x in ds))
        for i in range(len(states)-1):
            if (states[i+1]-states[i])%(4*C): bad.append(('mod4C',p,C))
        if len(states)>=2: stats['pairs']+=1
    print(p,l,stats,round(time.time()-t0,1),flush=True)
print("bad",bad[:10],len(bad))
```

```python
# fam.py
exec(open('chk.py').read().split('# §3 example')[0])
from sympy.ntheory.modular import crt
from sympy import sqrt_mod, nextprime
# §3 attainment
ps=[1+840*t for t in range(10,400,11) if isprime(1+840*t)][:2]
for p in ps:
    assert p%11==8 and lnr(p)==11
    v=(p+3)//44; assert v%3==2
    for (Dd,a,b,d,h) in [(11,v,1,3,(p*v+1)//3),(11,(p+v)//3,v,None,1)]:
        if d is None: d=4*Dd*a*b-p
        assert d+p==4*Dd*a*b and b+p*a==h*d and gcd(a,b)==1
        lam=Dd*h; e=4*Dd; T=lam*b*d; C=4*T-p*p; k=lam*h*d**3
        assert (p**3+4*k)%C==0 and (16*T**3)%k==0
        x=hit_data(p,C,k); 
        print(p, C==3*p+44, C==Fr(p**3,3)+Fr((p+3)**3,132), x['pays'])
# §6 family 1
cands=[1+840*t for t in range(7,2000,19) if isprime(1+840*t)][:3]
for p in cands:
    assert p%19==10
    C=(p*p-4*p+16)//19; T=(p*p+C)//4; k=T**3//4
    x=hit_data(p,C,k)
    hs=hits(p,C)
    print("fam1",p,p%11,C,x['m'],x['pays'],"cond2",cond2(p,C),"nhits",len(hs),"ms",sorted(set(hit_data(p,C,kk)['m'] for kk in hs))[:4], "3p+4l<=C",3*p+4*lnr(p)<=C)
# §6 family 2 tiny: C=23, J=2
C=23; assert C%12==11
qs=[]; q=840
while len(qs)<2:
    q=nextprime(q)
    if q%C==1: qs.append(q)
r3=[y for y in range(C) if (y**3+4)%C==0][0]
mods=[840,11,C]; res=[1,8,r3]
for q in qs:
    rt=sqrt_mod(-C,q); 
    # choose class mod q^2: p=rt+q*j with p^2+C not 0 mod q^2
    for j in range(q):
        pp=rt+q*j
        if (pp*pp+C)%(q*q): break
    mods.append(q*q); res.append(pp%(q*q))
p0,Mod=crt(mods,res); p0=int(p0); Mod=int(Mod)
p=p0
while not isprime(p): p+=Mod
T=(p*p+C)//4
ks=[qs[0]**e0*qs[1]**e1 for e0 in range(4) for e1 in range(4) if 3 in (e0,e1)]
ok=[(p**3+4*k)%C==0 and (T**3)%k==0 and (T*T)%k!=0 for k in ks]
print("fam2",p,qs,len(ks),all(ok),"cond2",cond2(p,C),"C<3p",C<3*p, "p%840",p%840,p%11)
```
