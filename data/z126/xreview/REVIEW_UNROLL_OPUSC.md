# REVIEW_UNROLL_OPUSC — hostile cross-lab review of UNROLL R2 (`fdc4e0cea`)

Reviewer: Opus 5.5 (Claude), side session `z126-runrollc`. Author: Astra (GPT). Object: `git show fdc4e0cea:notes/z126/UNROLL.md`, `git diff efe487c08..fdc4e0cea -- notes/z126/UNROLL.md scripts/z126_unroll.py`; focus R2 §§7–8, 11 (tying, scheduling), overlap with TRACE R2 `047a33e53` §§7–9.

**Verdict: ACCEPT-WITH-FIXES.** No CLAIMED proof, no major flaw. Every elementary deduction in §§7–7.3 and §8 that I checked by hand is correct, and the finite claims replay, two of them independently. The analytic §§9–12 hold up on structure and exponent bookkeeping, but I did not referee them line by line. The required fixes concern attribution (TRACE overlap), one overstatement (the factor 2), one over-conditional label (§7.3 infinitude) and the scope of §12. Triage: **METHOD-CX / BARRIER-SCOPED** (agree with note). STATUS delta: **none** (agree).

## 1. Coverage (what was and was not done)

Replays, each in a fresh `mktemp -d` dir, `ulimit -v ≤1000000`, one process, `uv run --offline --no-project`:
* **Author engine** `scripts/z126_unroll.py` at `fdc4e0cea`: passes all asserts in 34 s, 34 MB RSS; prints `2521: last separating modulus 1189` plus the R1 outputs (1330 walks, 421/475 moduli, etc.).
* **Independent `rev.py`** (2 s; code in Appendix A). It checks:
  * the t-start `(1,2,1)`, the tie (9) and the `(9,2,1)` ray as exact slots via (2);
  * that interpretation I gives the same **rational** (denominator 2) Z=`p(1+p)/4` at both the t-walk and the tie, with 1/X+1/Y+1/Z=4/p exactly;
  * the radicand p-valuations;
  * the closed form (10) `2X_i=D·C_i·C_{i−1}` and `X_i+X_{i+1}=D C_i²`, i<40, exactly in integers, at 14 hard primes (2521, 753001 and 12 more);
  * (11)-scheduling on the tie mod ℓ and ℓ² (46 cases), plus joint odd-lcm triples;
  * the §7.2 one-class/parity claim, i.e. that `ℓ|u_j` holds on exactly one class mod (ℓ+1)/2 with parity equal to (12)'s Legendre test, for both signs of c. All 78 full-order cases pass at 11 hard primes, ℓ<700;
  * the identity `X_{2j},X_{2j+1}=u_j(2u_j∓v_j)` for the N=2 recurrence, |j|≤6, with positivity;
  * the 753001 data: `3p+2=19·118895`, `p+7=8·19·4954`, λ of order 20 mod 19, `19|gcd(X_{−2},X_{−1})` (and at no other i∈[−5,4]), tie pair first at index 9, and the triple;
  * the 2521 data: the three 159-pairs with the stated *first* indices, the triple `(636,2·2·7p,2·159·7p)` and the 638 route;
  * the §7.3 reciprocity claim for h=b²+2 (75 (h,ℓ) cases, plus e≡7 mod 8);
  * the §8 Jacobi sign `(−2AB/F)=+1` on 292 random toy instances (odd count of AB primes ≡3 mod 4 with `(p/ℓ)=−1`, F≡7 mod 8).
* **Independent `joint.py`** (Appendix B). At 753001, 2521 and 3361 (both parities at 3361) it finds same-parity triples with coprime odd parts, solves the CRT on the norm walk and the odd lcm on the tie, and verifies `H|X,X′` and `(2H)²|X+X′` on both walks. It also verifies that **all X on both walks are odd**, which is the basis of F2.
* **Independent `cut2521.py`** (Appendix C), my own enumerator of the §3 graph at 2521:
  * it finds 107 walks, only one of them with N=2;
  * an independently coded modular cut (5 comparisons plus mod-p ratios) closes with last modulus **1189**, matching the note;
  * (5) fails at all 11 X≤2p² of `(2173,3445,2)`.
  * With these, §7's 2521 "N=2 component is a single walk, unpaid by (5)" is independently CERTIFIED. The direct-trace (Type II with N as trace) half of "no payment" was **not** reimplemented; there I rely on the author engine.

By hand (§2 below): §7 (start, tie, re-entry, (p+11)/4 ray), §7.1 in full, §7.2 in full (norm-one group argument, (12) both directions, c-sign invariance, positivity), §7.3 in full, §8 items 1–3 and the 3-trap, the §11 counting warning, the §11 λ-order argument (central involution, degree, ranges), the §12 algebra and its numeric exponents (BT fraction, interval-length margin, Chebotarev error budget), and the §10 exponents (all-error p^{−.0375}, block saving p^{.0148}).

**Not checked:** a referee-level reading of §9.1's hybrid Hecke expansion and of the uniform linear-sieve application in §10 (structure only); the 753001 §3 cut beyond the author engine; R1 §§1–6 (reviewed in A/B); TRACE itself beyond the overlap comparison; priority outside the repository.

## 2. Line-by-line findings

**§7 start and re-entry: correct.** t-walk: F=3=a+b, J=N=2t², S=4t², T=2t². Tie: F=p+2=1+D, J=N=D, S=D², T=D, so T−X=X. Both have I-denominator `p(1+p)/4`, a half-integer. The re-entry therefore uses §3's "even a rational" denominator clause, and nothing stronger. Radicands: `N(N−1)≡(9/8)(1/8)` is a p-unit at the start, while `D·p` has v_p=1. The ray `(p+11)/4` is legal on all six hard classes (p≡1 mod 12). At 753001, (5) with d=3X uses `3p+1=11·205364` ✓.

**§7.1: correct.** `z^{-1}=√D−√p`, `z²+z^{−2}=4D−2`; the fixed point is `D/4=c` of §2. On (11) primes Frobenius gives z→−z, so `z^{ℓ−1}=−1`. The lift to ℓ^b holds, and odd i=(ℓ−1)/2 because ℓ≡3 (4). ℓ is unramified in `ℚ(√p,√D)` ✓. The divisibility transfers from the ring to ℤ since `C_i/√D∈ℤ` for odd i and √D is an ℓ-unit. This is **identical** to TRACE §8 with TRACE's λ=z² and TRACE (12)≡UNROLL (10); see F1.

**§7.2: correct, and the genuinely new piece.** These steps check:
* `πλ=(3v+4u)+(3u+2v)√2` ✓.
* `u_j=(π_j−π̄_j)/(2√2)>0` for **all** j since π_j>0>π̄_j, so the two-sided indexing is safe. The note does not say this; it would help to add it.
* `(−p/ℓ)=1` from (11); `Nα=1`; `ℓ|u_j ⇔ λ^jα=±1`.
* `−1=λ^{(ℓ+1)/2}` is a square in the norm-one group, since `(ℓ+1)/2` is even, so the class is mod (ℓ+1)/2 and its parity is the squareness of α, invariant under c→−c ✓.
* (12): `α+α^{−1}=2v/c`, `2+α+α^{−1}=N(1+α)=(1+α)²/α`; the converse uses `β=(1+α)/s`, with `Nβ=N(1+α)/s²=1` ✓.
* CRT with common parity and coprime odd parts ✓; `(2H)²|4u_j²` ✓. Replayed on 78 primes and 4 joint triples.

**§7.3: correct.** `e≡5·3≡7 (8)` ✓. Triple check: `1/(2gℓ)+1/(pgℓh)+1/(2pgh)=h(p+e)/(2pgℓh)=4/p` ✓. For h=b²+2: `(h/ℓ)=−(ℓ/h)=−(−2/h)=−1`, `(−2/ℓ)=+1` for ℓ≡3 (8), hence `(p/ℓ)=(D/ℓ)=−1` ✓. For fixed (h,ℓ), though, the paid set is **exactly the residue class `p≡−e mod 8ℓ`**: at 753001 that is `p≡−7 mod 152`, a classical Type II polynomial family. The walk is an interpretation, not a mechanism (the note half-says this). See F3.

**§8: correct as stated.**
* (17) ⇒ `8ABC≡p (d)` and `A+2B≡0 (d)`.
* (8) II with `(A,2B)`, g=C, e=F: `p+F=8ABC` ✓; size `(A+2B)/F≍p^{.0357}` ✓.
* Jacobi: (ℓ/F)=−1 at each ℓ; 345 primes in AB, odd; (−1/F)=−1, (2/F)=+1, so the product is +1. The d-part is `−2AB≡u²` ✓.
* The 3-trap holds: every ℓ≡1 (3) and p≡1 (3) give F≡0 (3) for odd M.

**Overstatement:** every X on both walks is odd (`u_j,v_j` stay odd; tie X_i odd, replayed). So the 2 of M can **never** come from the X's, and §0's "take all its prime factors simultaneously from the tie and … the N=2 walk" is false for the prime 2 (F2).

**§9: plausible, not refereed.**
* E is Galois: `(v+c)(v−c)=2u²`, so the product of radicands is `8u²/p` ✓.
* E is unramified outside 2,p: a prime above u divides only one of v±c and splits ✓.
* The disjointness by ramification ✓. c₀=1/32 is fine. If E/ℚ(ζ₈,√p) is trivial, the "single value" choice still works.

**§10: plausible.** The note itself flags the main risk, that a mixed block with one error saves only √P. It repairs this by grouping on characters first, which is sound: a nonprincipal d-character is constant across a whole block, so that block is all errors. The numbers hold:
* all-error term: `.31+.15−399/802=−.0375` ✓;
* a single error block: `P^{26}/d=p^{.0648−.05}` ✓;
* two error blocks: ≥`p^{.137−.1}`.

The exceptional quadratic character mod m′ and its 0/2 multiplier are handled correctly. I did not verify the hybrid Hecke-L expansion and the uniform fundamental-lemma bounds with fixed positions in detail.

**§11: correct in outline.**
* `λ^{(ℓ+1)/2}=N(1+√2)=−1` for ℓ≡3 (8) ✓.
* The bad Frobenius σ=(√2↦−√2, ζ↦ζ^{−1}, θ↦θ^{−1}). The root-of-unity factor k is independent of the root chosen, and σ is central (checked on the generators (ε,a,b)).
* Splitting in the fixed field excludes Frob=1 because ℓ is inert in ℚ(√2) ✓.
* The ranges and the norm tail sum check out.
* **Counting warning: correct and important.** There are ≍x/log^{401}x values of M, each with O(1) labels and O(1) rough divisors, and F fixes p. The frozen profile can succeed for only o(π(x)) primes p.

**§12: algebra and numbers correct.**
* `T=(24C−1)ℓ−(3p+2)` ✓.
* At most one C per ℓ (a step of 24ℓ>L) ✓.
* `log(H_C/(Vr))≥(1.5α−1.0035−.0005)log p≥.256 log p` at α=.84 ✓.
* BT loss `28.16·log(.4225/.4175)≈.335<.4` ✓.
* Chebotarev error `p^{.516}≪p^{.6785}` ✓.

**But see F4:** the theorem is informationally empty for payment.

## 3. Required fixes

* **F1 (attribution; §0 Result R2, §7 head, §7.1, Review line).** UNROLL R2 does not cite TRACE R2 (`047a33e53`, committed 11 min earlier), which independently has:
  * the same tie walk (TRACE (9), N=P=p+1, U₀=U₁=P/2);
  * the same prime set (TRACE (10) = UNROLL (11), with q≥7);
  * the same scheduling. TRACE's root λ is z², and its (12) is equivalent to (10)/§7.1.

  TRACE additionally proves that this is the **unique** walk at N=p+1 and that no term is a denominator. It also schedules the nonsplit primes `(P/q)=−1,(p/q)=+1` with equal v₂(d_q), which UNROLL (11) omits and could use. Cite this, mark §7.1 as a common independent rediscovery, and credit UNROLL with:
  * the §3-graph re-entry link (p+3)/4 → tie;
  * §7.2's tying with the N=2 norm walk;
  * §7.3 and §§8–12.

  At export the orchestrator should keep a single FRONTIER master for the tie scheduling, not two. The local notation clashes should be renamed or flagged: UNROLL λ=3+2√2 vs TRACE λ=z²; D vs P; d for three objects (§5 order, (5) divisor, §§8/12 prime).
* **F2 (§0 Result R2; §8 item 1).** All X on both walks are odd. Replace "all its prime factors … from the tie and … from the N=2 walk" with "all its odd prime factors from consecutive X's on both walks, and 2 (only) from the adjacent sums". In §8 item 1, "may come from the sum" → "comes from the sums".
* **F3 (Label R2; §7.3 last paragraph).** The infinitude of hard p paid by §7.3 is **unconditional**: ℓ=19, h=3 (λ of order 20, checked) and Dirichlet already give infinitely many. It is the residue class `p≡−7 (152)` intersected with `p≡1 (840)`. ERH is needed only for the positive lower density of eligible ℓ. Say this, and state that each fixed (h,ℓ) is an ordinary Type II residue-class family. Transplanting "§11's order argument" to a global density over ℓ is a sketch; either cite the standard GRH Artin analogue in the nonsplit torus or mark it as a sketch.
* **F4 (§0 Result R2, §12 scope).** Exact success on the h=3 ray means `ℓ|3p+2` with ℓ≥p^.84. **At most one** such prime exists, since two would exceed 3p+2. The ≫Yp^{−.001}/d² near-misses therefore say nothing about whether the one exact test passes. State this in §12 and §0, so that "small nonnegative error, zero mod d" is not read as progress. The point parallels the §11 counting warning for §8.
* **F5 (labels/review).**
  * §§9–11 and §12 are "PROVED rel. ERH" with one internal check of exponents and structure (this review), not of every analytic lemma. The §0 Review line should say exactly that, e.g. "§9.1 hybrid expansion and the §10 sieve uniformity not independently refereed".
  * §7's 2521 finite addition can move from EVIDENCE to CERTIFIED (author engine plus independent cut2521 replay, §1), except for the direct-trace test (author only).
* **F6 (minor wording).**
  * "both adjacent sums" (§7.2, §8 item 1) → "the sum of the exhibited adjacent pair, on each walk".
  * §7.2: add `u_j>0` for all j (one line, given above).

## 4. Debate points / challenges (no fix required)

* **What R2 actually adds to ES-relevant knowledge.** The §§8–12 machinery proves that factors common to two universal walks can be poured into ordinary candidates with a prescribed residue on F. The note's own counting warning (§11) and F4 show that neither the frozen profile nor the h=3 ray can complete at almost all p. The take-away is a scoped no-go: "common-factor supply does not control the divisor test on R / on 3p+2". It is not a route. Agree with METHOD-CX / BARRIER-SCOPED; it should not reach STATUS.
* **Same root cause as recorded barriers.** The z99 LIT_UPDATE §1 finding applies: no ERH-type input controls which divisors one prescribed integer has. §8/§12 hit exactly this. The FRONTIER §6 line should be **merged** into that root cause, not added as a new barrier.
* **§7.3 vs pooling.** "Both universal starts supply a paying letter the CORNERS walks lack" is true, but the payment is the residue class. The walks contribute visibility only, as the note concedes.

## 5. Falsifier screens

* No ES claim: scope lines say so ✓.
* No averaging smuggled into a fixed-p claim: §§8, 12 are fixed-p supply statements with p-uniform constants. Auxiliary-prime averages are explicitly labelled ✓.
* Odd-square / F1-type screen: the (11) primes are nonresidues. The §8 Jacobi sign is correctly stated as a product, not per-prime squarehood ✓.
* The composite 159 at 2521 is used only as a common divisor (EVIDENCE), not as an (11)-prime ✓.

## Appendix A — `rev.py`
```python
from math import gcd, isqrt
from fractions import Fraction as Fr
import random
def isprime(n):
    if n<2: return False
    for q in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n%q==0: return n==q
    d,s=n-1,0
    while d%2==0: d//=2; s+=1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        x=pow(a,d,n)
        if x in (1,n-1): continue
        for _ in range(s-1):
            x=x*x%n
            if x==n-1: break
        else: return False
    return True
def leg(a,l): 
    a%=l
    return 0 if a==0 else (1 if pow(a,(l-1)//2,l)==1 else -1)
def jac(a,n):
    a%=n; r=1
    while a:
        while a%2==0:
            a//=2
            if n%8 in (3,5): r=-r
        a,n=n,a
        if a%4==3 and n%4==3: r=-r
        a%=n
    return r if n==1 else 0
def walk(x0,x1,N,p,lo,hi):
    # dict index->X, recurrence X_{i-1}+X_{i+1}=(4N-2)X_i-Np
    W={0:x0,1:x1}
    for i in range(1,hi): W[i+1]=(4*N-2)*W[i]-N*p-W[i-1]
    for i in range(0,lo,-1): W[i-1]=(4*N-2)*W[i]-N*p-W[i+1]
    return W
def walkmod(x0,x1,N,p,m,n):
    a,b=x0%m,x1%m; out=[a]
    for _ in range(n): a,b=b,((4*N-2)*b-N*p-a)%m; out.append(a)
    return out
def sqrtmod(a,l):
    a%=l
    for x in range(l):
        if x*x%l==a: return x
def norm_rep(p):
    # p=2u^2-v^2, normalize pi=v+u*sqrt2 >0 in [sqrt p, lam sqrt p)
    for u in range(1,isqrt(p)+2):
        v2=2*u*u-p
        if v2>0 and isqrt(v2)**2==v2: v=isqrt(v2); break
    import math
    s2=math.sqrt(2); lam=3+2*s2
    # choose sign so pi>0
    for (vv,uu) in ((v,u),(-v,u),(v,-u),(-v,-u)):
        if vv+uu*s2>0 and vv-uu*s2<0: v,u=vv,uu; break
    while v+u*s2>=lam*math.sqrt(p): v,u=3*v-4*u,3*u-2*v
    while v+u*s2<math.sqrt(p): v,u=3*v+4*u,3*u+2*v
    return u,v
hard=[1,121,169,289,361,529]
def ishard(p): return p%840 in hard and isprime(p)
res=[]
def ok(c,msg): 
    assert c,msg
# --- A: starts, tie, shared rational denominator
for p in [2521,753001]+[q for q in range(3000,200000) if ishard(q)][:12]:
    D=p+1; t=(p+3)//4
    # t-walk via (2): (a,b,h)=(1,2,1)
    X=t;F=4*X-p; ok(F==3,'F');J=4*X*X//2;N=J;S=J*2;T=J
    ok(S*T==4*N*X*X and S+T==N*F,'tslot')
    Y=T-X; Z=Fr(p*(T+p*N),4*T); ok(Fr(1,X)+Fr(1,Y)+1/Z==Fr(4,p),'I t')
    ok(Z==Fr(p*(1+p),4),'Zt')
    # tie
    X2=D//2;F2=4*X2-p;J2=4*X2*X2//D;N2=J2;S2=J2*D;T2=J2
    ok(F2==p+2 and N2==D and S2*T2==4*N2*X2*X2 and S2+T2==N2*F2 and T2-X2==X2,'tie')
    Z2=Fr(p*(T2+p*N2),4*T2); ok(Z2==Z,'shared'); ok(Fr(1,X2)+Fr(1,T2-X2)+1/Z2==Fr(4,p),'I tie')
    ok(Z.denominator==2,'rational')
    # (9,2,1) at (p+11)/4
    X3=(p+11)//4; ok(X3%3==0 and 4*X3-p==11 and (4*X3*X3)%18==0,'ray2')
    # radicand parity
    ok(N*(N-1)%p!=0 and (N2*(N2-1))%p==0 and (N2*(N2-1))%(p*p)!=0,'field')
    # C_i formula on tie: X_i = sqrt(D) C_{i-1} C_i/2, check via integer reps:
    # represent C_i: even i -> integer, odd i -> sqrt(D)*integer; compute from recurrence C_{i+1}=2sqrtD C_i - C_{i-1}
    Wt=walk(X2,X2,D,p,-3,40)
    c=[1,1]  # c[0]=C_0, c[1]=C_1/sqrtD
    for i in range(1,41):
        # C_{i+1}=2 sqrtD C_i - C_{i-1}
        if i%2==1: c.append(2*D*c[i]-c[i-1])   # C_i=sqrtD c_i -> 2D c_i (integer, even index i+1)
        else: c.append(2*c[i]-c[i-1])          # C_{i+1}/sqrtD = 2 C_i - C_{i-1}/sqrtD
    for i in range(1,40):
        Ci = c[i]; Cim=c[i-1]
        # X_i = sqrtD*C_{i-1}*C_i/2: exactly one of i-1,i odd -> product gives D*(int)*(int)/2
        ok(Wt[i]*2==D*Ci*Cim,'Xi formula %d'%i)
        ok(Wt[i]+Wt[i+1]==D*(D*c[i]**2 if i%2 else c[i]**2),'sum formula')
res.append('A ok')
# --- B: tie scheduling (11), powers
cnt=0
for p in [2521,753001,20521]:
    D=p+1
    for l in range(7,400):
        if not isprime(l) or l%4!=3 or leg(p,l)!=-1 or leg(D,l)!=-1: continue
        for b in (1,2) if l<60 else (1,):
            m=l**b; i=l**(b-1)*(l-1)//2
            w=walkmod(D//2,D//2,D,p,m,i+1)
            ok(w[i]==0 and w[i+1]==0,'tie sched %d %d %d'%(p,l,b)); cnt+=1
            # sum divisibility (2 l^b)^2 | X_i+X_{i+1}
    # joint odd multiple for set
    ls=[l for l in range(7,80) if isprime(l) and l%4==3 and leg(p,l)==-1 and leg(D,l)==-1][:3]
    from math import lcm
    L=1
    for l in ls: L=lcm(L,(l-1)//2)
    H=1
    for l in ls: H*=l
    w=walkmod(D//2,D//2,D,p,4*H*H,L+1)
    ok(w[L]%H==0 and w[L+1]%H==0 and (w[L]+w[L+1])%(4*H*H)==0,'joint tie')
res.append('B tie sched checks %d'%cnt)
# --- C: norm walk parity test (12)
def order_lam(l):
    # lambda=3+2sqrt2 in F_l[sqrt2], l=3 mod 8; return order
    def mul(a,b): return ((a[0]*b[0]+2*a[1]*b[1])%l,(a[0]*b[1]+a[1]*b[0])%l)
    x=(1,0); 
    for k in range(1,l+2):
        x=mul(x,(3,2))
        if x==(1,0): return k
cnt=0;fullcnt=0
plist=[2521,753001,20521]+[q for q in range(30000,400000) if ishard(q)][:8]
for p in plist:
    D=p+1; u,v=norm_rep(p); ok(v*v-2*u*u==-p and u>0,'norm')
    for l in range(11,700):
        if not isprime(l) or l%8!=3 or leg(p,l)!=-1 or leg(D,l)!=-1 or (2*u*p*D)%l==0: continue
        if order_lam(l)!=l+1: continue
        fullcnt+=1
        # u_j mod l for j in 0..l
        uu,vv=u%l,v%l; js=[]
        for j in range(0,l+1):
            if uu==0: js.append(j)
            vv,uu=(3*vv+4*uu)%l,(3*uu+2*vv)%l
        half=(l+1)//2
        ok(len(js)==2 and js[1]-js[0]==half,'one class')
        c=sqrtmod(-p,l)
        for cc in (c,l-c):
            r=2*(v+cc)*pow(cc,-1,l)%l
            sq=leg(r,l)
            ok(sq!=0,'nonzero')
            ok((js[0]%2==0)==(sq==1),'parity (12) %d %d'%(p,l))
        cnt+=1
res.append('C parity checks %d (full-order primes %d)'%(cnt,fullcnt))
# map to the actual walk: X_{2j}=u_j(2u_j-v_j), X_{2j+1}=u_j(2u_j+v_j) satisfy (3) with N=2
for p in plist[:3]:
    u,v=norm_rep(p); seq={}
    U,V=u,v
    for j in range(-6,7):
        pass
    def uvj(j):
        U,V=u,v
        if j>=0:
            for _ in range(j): V,U=3*V+4*U,3*U+2*V
        else:
            for _ in range(-j): V,U=3*V-4*U,3*U-2*V
        return U,V
    xs={}
    for j in range(-6,7):
        U,V=uvj(j); ok(U>0 and 2*U-V>0,'pos'); xs[2*j]=U*(2*U-V); xs[2*j+1]=U*(2*U+V)
    for i in range(-11,12): ok(xs[i-1]+xs[i+1]==6*xs[i]-2*p,'norm walk rec')
res.append('C walk formula ok')
# 753001 specifics
p=753001; D=p+1
ok(3*p+2==19*118895 and p+7==8*19*4954 and order_lam(19)==20,'7.3 numbers')
W=walk(648351,1036453,2,p,-5,5); ok(gcd(W[-2],W[-1])%19==0,'19 at -2,-1')
ok(all(gcd(W[i],W[i+1])%19 for i in range(-5,5) if i!=-2),'only -2 near')
Wt=walk(D//2,D//2,D,p,0,12); ok(gcd(Wt[9],Wt[10])%19==0 and all(gcd(Wt[i],Wt[i+1])%19 for i in range(0,9)),'tie 9')
g=4954; A,B,e,h=19,2,7,3
ok(Fr(1,g*A*B)+Fr(1,p*g*A*h)+Fr(1,p*g*B*h)==Fr(4,p),'7.3 triple')
ok(leg(p,19)==-1 and leg(D,19)==-1,'(11) at 19')
# 2521 specifics
p=2521
for (x0,x1,N),i in (((2173,3445,2),54),((631,795691,796322),30),((1261,1261,2522),26)):
    W=walk(x0,x1,N,p,0,i+2); ok(gcd(W[i],W[i+1])%159==0 and (W[i]+W[i+1])%318==0,'159')
    ok(all(gcd(W[k],W[k+1])%159 for k in range(0,i)),'first index %d'%i)
ok(Fr(1,636)+Fr(1,p*2*2*7)+Fr(1,p*2*159*7)==Fr(4,p),'2521 triple')
# 638 route
ok(4*638-p==31 and (2+29)%31==0 and 638==2*11*29,'638')
res.append('specifics ok')
# --- E: 7.3 reciprocity claim for h=b^2+2
cnt=0
for b in (1,3,5,7):
    h=b*b+2
    for l in range(h+1,3000):
        if not isprime(l) or l%8!=3 or (l+2)%h: continue
        pm=(-2*pow(h,-1,l))%l   # p mod l with l | hp+2
        ok(leg(pm,l)==-1 and leg(pm+1,l)==-1,'recip h=%d l=%d'%(h,l)); cnt+=1
        e=(l+2)//h; ok(e%8==7,'e mod 8')
res.append('E reciprocity cases %d'%cnt)
# hits of 7.3 at small hard primes: count
hits=0;tot=0
for p in [q for q in range(1000,200000) if ishard(q)]:
    tot+=1; D=p+1; found=False
    for b in (1,3,5):
        h=b*b+2; n=h*p+2
        for l in range(h+1,isqrt(n)+1 if False else 20000):
            if n%l==0 and isprime(l) and l%8==3 and (l+2)%h==0 and order_lam(l)==l+1:
                e=(l+2)//h; g=(p+e)//(8*l); ok((p+e)%(8*l)==0,'8l')
                ok(Fr(1,2*g*l)+Fr(1,p*g*l*h)+Fr(1,2*p*g*h)==Fr(4,p),'triple');found=True;break
        if found: break
    hits+=found
res.append('7.3 hits with h in {3,11,27}, l<20000: %d of %d hard primes <2e5'%(hits,tot))
# --- F: §8 Jacobi sign identity, toy sizes
random.seed(1); cnt=0
for trial in range(300):
    p=random.choice([q for q in range(10**5,2*10**5) if q%840==1 and isprime(q)][:30])
    D=p+1
    pr=[l for l in range(7,3000) if isprime(l) and l%4==3 and leg(p,l)==-1]
    k=random.choice([1,3,5]); A_=random.sample(pr,k+random.choice([0,2])); 
    nA=random.choice([1,3]); A=1;B=1;C=1
    for i,l in enumerate(A_):
        if i<nA: A*=l
        else: B*=l
    if (len(A_))%2==0: continue  # need odd number in AB
    C=random.choice(pr)
    if gcd(A*B,C)>1: continue
    F=8*A*B*C-p
    if F<=0: continue
    ok(F%8==7,'F mod 8'); ok(jac(-2*A*B,F)==1,'jacobi'); cnt+=1
res.append('F jacobi checks %d'%cnt)
print('\n'.join(res))
```

## Appendix B — `joint.py` (imports the helpers of `rev.py` by `exec`)
```python
exec(open('rev.py').read().split('# --- A')[0])
from math import lcm
def order_lam(l):
    def mul(a,b): return ((a[0]*b[0]+2*a[1]*b[1])%l,(a[0]*b[1]+a[1]*b[0])%l)
    x=(1,0)
    for k in range(1,l+2):
        x=mul(x,(3,2))
        if x==(1,0): return k
def crt(rs):
    r,m=0,1
    for a,n in rs:
        g=gcd(m,n)
        if (a-r)%g: return None
        k=((a-r)//g*pow(m//g,-1,n//g))%(n//g); r+=m*k; m=lcm(m,n)
    return r%m,m
done=0
for p in [753001,2521,20521,1009*0+ 3361]:
    if not isprime(p): continue
    D=p+1; u,v=norm_rep(p)
    good=[]
    for l in range(11,400):
        if isprime(l) and l%8==3 and leg(p,l)==-1 and leg(D,l)==-1 and (2*u*p*D)%l and order_lam(l)==l+1:
            uu,vv=u%l,v%l
            for j in range(l+1):
                if uu==0: break
                vv,uu=(3*vv+4*uu)%l,(3*uu+2*vv)%l
            good.append((l,j%((l+1)//2)))
    # pick same parity, coprime odd parts, up to 3
    for par in (0,1):
        S=[];odd=1
        for l,j in good:
            if j%2==par and gcd(odd,(l+1)//4)==1: S.append((l,j)); odd*=(l+1)//4
            if len(S)==3: break
        if len(S)<2: continue
        H=1
        for l,_ in S: H*=l
        r,m=crt([(j,(l+1)//2) for l,j in S])
        # u_r mod H
        U,V=u,v
        for _ in range(r): V,U=(3*V+4*U)%(H*H*4),(3*U+2*V)%(H*H*4)
        assert U%H==0
        X0=U*(2*U-V); X1=U*(2*U+V)
        assert X0%H==0 and X1%H==0 and (X0+X1)%(4*H*H)==0
        L=1
        for l,_ in S: L=lcm(L,(l-1)//2)
        w=walkmod(D//2,D//2,D,p,4*H*H,L+1)
        assert w[L]%H==0 and w[L+1]%H==0 and (w[L]+w[L+1])%(4*H*H)==0
        print(p,'par',par,'set',[l for l,_ in S],'norm j',r,'tie i',L); done+=1
# oddness of X on both walks
for p in [2521,753001]:
    D=p+1;u,v=norm_rep(p)
    Wt=walk(D//2,D//2,D,p,-20,20); assert all(x%2 for x in Wt.values())
    U,V=u,v
    for _ in range(30):
        assert U%2 and V%2 and (U*(2*U-V))%2 and (U*(2*U+V))%2
        V,U=3*V+4*U,3*U+2*V
print('joint',done,'; all X odd on tie and norm walk')
```

## Appendix C — `cut2521.py`
```python
from math import gcd, isqrt
p=2521
def divisors_pairs(n):
    # coprime unordered (a,b) with ab | n : assign each prime power fully/partially to one side
    fac={};m=n;q=2
    while q*q<=m:
        while m%q==0: fac[q]=fac.get(q,0)+1; m//=q
        q+=1
    if m>1: fac[m]=fac.get(m,0)+1
    prs=[(1,1)]
    for q,e in fac.items():
        new=[]
        for a,b in prs:
            new.append((a,b))
            for k in range(1,e+1):
                new.append((a*q**k,b)); new.append((a,b*q**k))
        prs=new
    return set(tuple(sorted(x)) for x in prs)
walks=set()
for X in range(p//4+1,p):
    F=4*X-p
    for a,b in divisors_pairs(4*X*X):
        if (a+b)%F: continue
        h=(a+b)//F; J=4*X*X//(a*b); N=J*h*h; S,T=J*h*a,J*h*b
        assert S*T==4*N*X*X and S+T==N*F
        if S<2*X or T<2*X: continue    # minimum: both neighbours >= X
        y=min(S,T)-X
        walks.add((X,y,N))
walks=sorted(walks)
print('walks',len(walks),'N=2:',[w for w in walks if w[2]==2])
def nxt(N,x,y): return (4*N-2)*y-N*p-x
def classes(w,m):
    X,Y,N=w; a,b=X%m,Y%m; s=set(); xs=set(); st=(a,b)
    for _ in range(m*m+1):
        xs.add(a); s.add((a+b)%m)
        a,b=b,((4*N-2)*b-N*p-a)%m
        if (a,b)==st: return xs,s
    raise Exception
start=(2173,3445,2); others=[w for w in walks if w!=start]
# ratios mod p of slots at index 0
def ratios(w):
    X,Y,N=w; Z=nxt(N,Y,X)  # other neighbour: X_{-1}
    sl=[X,X+Y,X+Z]
    return {u*pow(v,-1,p)%p for i,u in enumerate(sl) for j,v in enumerate(sl) if i!=j}
rs=ratios(start)
assert all(not (rs & ratios(w)) for w in others), 'ratio clash'
assert all(w[2]!=2 for w in others)
pend={(w,k) for w in others for k in range(5)}; last=0
for m in range(2,1300):
    if not pend: break
    A=classes(start,m)
    done=set()
    for (w,k) in pend:
        B=classes(w,m)
        if k<4: sep= A[k//2].isdisjoint(B[k%2])
        else:
            sep = {s*w[2]%m for s in A[1]}.isdisjoint({s*2%m for s in B[1]})
        if sep: done.add((w,k)); last=m
    pend-=done
print('pending',len(pend),'last modulus',last)
# no payment on the N=2 walk: X terms <= 2p^2 test (5)
X,Y,N=start; xs=[X]; a,b=X,Y
while b<=2*p*p: xs.append(b); a,b=b,nxt(N,a,b)
a,b=Y,X; c=nxt(N,Y,X)
a,b=X,c
while b<=2*p*p: xs.append(b); a,b=b,nxt(N,a,b)
def pays(X):
    F=4*X-p
    if F<=0: return False
    n=X*X
    for d in range(1,isqrt(n)+1):
        if n%d==0 and ((4*d+1)%F==0 or (4*(n//d)+1)%F==0): return True
    for u,v in divisors_pairs(X):
        if (u+v)%F==0: return True
    return False
print('N=2 walk X<=2p^2:',sorted(xs),'any pays:',any(pays(x) for x in xs))
```
