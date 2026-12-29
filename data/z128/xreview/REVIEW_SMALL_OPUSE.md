# REVIEW_SMALL_OPUSE — hostile cross-lab review of z128 SMALL §§8–9 and §0 delta at a6e9df6f2

Reviewer: Claude Opus (side agent z128-rsmalle), independent of the Astra author. Object: `git show a6e9df6f2:notes/z128/SMALL.md`; diff `78d9b4014..a6e9df6f2` touches only that note (no scripts/data added). Focus: new §§8–9, §0 Extension, Label and STATUS delta; §§1–7 only insofar as the all-n chain depends on them (they have separate audits).

**Verdict: ACCEPT-WITH-FIXES** (fixes are scope/wording of the STATUS delta and label; no mathematical gap found in §§8–9, conditional on §§1–7). No CLAIMED ES proof; nothing here bears on ES itself (capped relaxation, unbounded cap).

**Triage:** RECORD (cap-rate only, repository comparison). Not dominating: z85 A/B, z120 P and z127 LEAST keep their offset/support guarantees, which the delta must say explicitly (F1 below).

## 1. What was checked, line by line

### §8 (pivot change; unconditional at U=⌈log ℓ⌉)
1. **Sizes.** With (7) and C fixed after §2, every donor t<X, and r,s∈(X⁵,2X⁵], lies below ℓ, so it is a residue mod p (ℓ is the least nonresidue, prime, odd since p≡1 (8)). Retained donors: N/2 with constant (ℓ/t), then a quarter with (b/t)=−1 gives ≥U⁵⁵/8 ≥ U⁵⁰ = U⁴²·U⁸ ✓. Second moment over the reduced population N′: exceptional pairs ≪ B₁²/N′ + X⁴ = o((B₁/log B₁)²) because (log B₁)² ≪ Z² ≪ U⁵⁵ ✓. log m₀ ≤ log 8 + O(Z) + 2U + U ≤ 4U ✓ (uses ℓ≤e^U, M≤e^U).
2. **Preselection of a.** a depends only on T and m₀ (marginal law of the subset product, even size). Mass ≥ (1/2)/φ(m₀) ✓. Even size is encoded by A mod 4 since every t≡3 (4) and 8|m₀, so conditioning on A≡a (m₀) in (5) automatically keeps |S| even and a≡1 (4) ✓. Order of choices T→b→m₀→a→q→v's→A is non-circular: (4) concerns characters mod m₀D with m₀ fixed before the v's; (3) and coverage need q fixed before the v's ✓.
3. **Choice of q, (8).** Classes mod (bℓ)² are units (−p+bℓ ≢ 0 mod each prime of bℓ since p≠ℓ,r,s); mod l|M one excludes 0 and −p/a (one class if l=p); l≥p≥17 leaves room ✓. qa≡3 (8) with a≡1 (4) gives q≡3 (4) ✓. Linnik modulus ≤16ℓ·(bℓ)²M, log ≤5U+O(Z), so log q≪U ✓. "Two representatives" device: distinct classes mod 2^j, both >ℓ, so at most one Linnik prime equals p ✓ (wording is opaque; F7).
4. **§§4–5 at the new q.** q≡3 (4) makes the q-part of v↦χ(v²) of odd order >1, hence nonreal; moduli 4dq have log O(U)=o(√log V)=o(U^{3/2}); classical nonreal PNT applies with no Siegel term ✓ — this is exactly why the GRH needed for q≡1 (4) disappears. Coverage with n=⌈20(U+log q)⌉: q·(.51)^{n/2} ≤ exp(−5.7 log q −6.7U) ✓. §5.1: log(m₀D) = O(U⁴) still ≪ log binom(U⁸,U⁵) ≈ 3U⁵ log U ✓. §5.2 with ⌈100(n+U)⌉ test primes: φ(m₀)2ⁿ2^{−100(n+U)}·|P|^{-1}V ≤ exp(4U−65U)·U³log U, summed over O(U) steps and U⁴² blocks, o(1) ✓. q<V so q≠v_i, and v_i∤M ✓.
5. **Arithmetic of x.** p+qA ≡ 1+3 ≡ 4 (8): x odd ✓. p+k≡bℓ mod (bℓ)²: each of ℓ,r,s divides x exactly once ✓ (r,s≠ℓ by size). (x,M)=1 from (8) since A≡a mod l ✓. (k,px)=1 ✓.
6. **Sign algebra (the crux).** For odd prime l|x: k≡3 (4) and Jacobi reciprocity give (l/k)=(−k/l)=(p/l)=(l/p). Hence (ℓ/k)=−1, (b/k)=(r/p)(s/p)=+1. Because S has an even number of primes on which (ℓ/·) is constant and (b/·)=−1, the t-part multiplies to +1, so (ℓ/q)=−1 and (b/q)=+1 ✓. Starting from the kernel of x (q-sign (q/p), unknown; t-signs all +1), removing ℓ fixes the q-sign and moves all t-signs by the common constant c; removing b then flips all t-signs without touching q ✓. Both removed primes are exact, so the parity rule of §6 holds on every prime actually used ✓. F1-consistency: some prime of x must be a QNR mod p (needed for (G/k)=−1 when |S| is even) — supplied by ℓ∥x.
7. **§6 budgets "apply literally".** Funded: all v_i|x (D|x), exponents ±1 / 0,2 inside the box ✓. Capped: h=H odd, (t−1)/2|H with odd quotient ⇒ w≡−1 mod t; w≡−1 mod q since h odd; k squarefree ⇒ w≡−1 mod k; cap ≤3h/2, log(1+cap)≪log H≪Z ✓. log k ≤ log q + U⁵⁰·O(Z) ≪ U⁵¹ ✓.

### §9 (all integers)
8. **Scaling.** For a prime packet with (r,R)=1, multiplying x,y,z by n/p keeps den(z)=r², (r,n)=1, rad r|y ✓ (this is why M=R is used rather than §8 at U=log ℓ with M=1).
9. **Branches at U=⌈log R⌉.** p≢1 (8): Mordell, e*=0 ✓ (Mordell should be in the label, F2). ℓ>e^{CZ}: §8 with M=R (all primes ≥ smallest prime p, squarefree, ≤e^U, and ℓ<p≤R gives ℓ≤e^U) ✓; root supported on x, coprime to R ✓. ℓ≤e^{CZ}: z81 Cor. P gives cap ≤13(q₁−1)/4 with q₁≪ℓ^L, so log(1+cap)≪Z ✓. **Its root is a power of ℓ<p, hence automatically coprime to R**; the p>2e^{C₁Z} / q₀ split in the text is unnecessary (correct but redundant, and the stated reason "supported there" is the wrong reason; F3).
10. **GRH branch at U=⌈log₂R⌉.** LLS gives log ℓ≤2log₂p+O(1)=O(U); §8 at M=1, U′=⌈log ℓ⌉; offset log k≪U′⁵¹=o(log p), so x<p for p≥p₀ and all primes of x (hence of r) are <p, coprime to R ✓. Bounded ℓ: z81 P ✓. p<p₀: any packet with x<p (q₀ via §7) ✓. GRH enters only through LLS; §8 itself is unconditional ✓.

## 2. Independent replays (toy, algebra only — no analytic sizes)
Scratch `mktemp -d` (`/tmp/z128small_opuse.4GDZyG`), `ulimit -v 2000000; timeout 90 uv run --offline --no-project python -B`, one process each, scripts in the Appendix.
* `replay.py`: 12 primes p≡1 (8), p<1.2·10⁶, with ℓ∈{31,37,41}; M=p·(next prime), n=p²·M. Built the §8 recipe with real CRT: b=rs, donors with constant (ℓ/t) and (b/t)=−1, |S|∈{0,2}, q prime from (8) (q>ℓ, q≠p). **405 instances**: x odd, ℓ,r,s exact, (x,M)=1, (k,px)=1; **(ℓ/q)=−1 and (b/q)=+1 in all 405**; (l/k)=(p/l) at all 2064 primes l|x; G from the ℓ-then-b removal rule had (G/q)=−1 and (G/t)=−1 in all cases. W₊≡−1 mod q via squares of x-primes was not found in these toys (q≈10⁷, few x-primes) — the coverage step is analytic and was not replayed.
* `packet.py`: generic §6 capped-packet algebra at p<1500, k≤400 squarefree with all primes 3 (4): 8422 candidate W, **295 packets** verified exactly (Fraction): 4/p identity, den z=r² odd coprime to p, rad r|y, cap ≤3h/2 (max 12), and scaled packet at n=p·p′ (p′∤x) with den preserved and coprime to n.

## 3. Not checked
§2 (BANK §3/Gallagher with Landau–Page omission) beyond the parameter bookkeeping; the §4 Bonferroni/BV/linear-sieve details beyond orders of magnitude; z81 Cor. P and §7 q₀ packet (taken from their audits); LLS Cor. 1.1 and the Lean-GRH provenance; no priority search. The RECORD stands on the §§1–7 audits.

## 4. Required fixes (by location)
* **F1 (§0 STATUS delta — required).** State the trade explicitly, else a STATUS reader is misled: the new rows improve only the cap rate (log U·log₂U versus unspecified absolute (log U)^C). z85 A keeps prime-power root **and** log m≪U; z85 B keeps log(4x−p)≪U²/log U at U=log ℓ unconditionally (new: U⁵¹); z120 P keeps ≪U with ≤3 root primes; z127 LEAST keeps shift ≤p^{θ+ε}. Make "(same prime packet log(4x−p)≪U⁵¹)" attach only to the prime U=log ℓ statement: at composite n, and in the z81 P fallback (offset e^{O(Z)}), no offset assertion.
* **F2 (§0 Extension label — required, minor).** Add Mordell (p≢1 (8)), Linnik for q in (8), CRTWIND L4/§7 for q₀, and LLS Cor. 1.1 for the log₂R scale; update "Review:" to cite this file.
* **F3 (§9 ¶3 — recommended).** z81 P's root is a power of ℓ<p, coprime to R automatically; drop or relabel the p>2e^{C₁Z}/q₀ split.
* **F4 (§9 Theorem — recommended).** "Improves the rate of z85 A": phrase as replacing an unspecified absolute C (a strict gain only if C>1).
* **F5 (§0 Result/§7 — recommended).** Note that the GRH alternative's q=ℓ≡1 (4) cap-rate claim is superseded unconditionally by §8; GRH is now needed only for the log₂ scale.
* **F6 (F1 screen row — recommended).** Add §8's mechanism: the negative sign is carried by ℓ∥x, not by a nonresidue pivot; the sign rule is (l/k)=(p/l) for l|x.
* **F7 (§8 lift sentence — cosmetic).** Spell out: two distinct classes mod 2^j∈(8ℓ,16ℓ], both ≡ the required class mod 8 with least representatives in (ℓ,2^j); one Linnik prime in each; at most one equals p. Note q|M is harmless.

## Appendix: replay scripts (md5 replay.py 54bf7c16566bd9ae32278c82d36567e1, packet.py 5d66fd32731969db592632f1dcfb99fb)
```python
# Toy end-to-end replay of SMALL §8 sign algebra + §6 capped packet + §9 scaling (no analytic sizes).
from fractions import Fraction
from math import gcd
from itertools import combinations, product
import sys
def jac(a,n):
    assert n>0 and n%2
    a%=n; r=1
    while a:
        while a%2==0:
            a//=2
            if n%8 in (3,5): r=-r
        a,n=n,a
        if a%4==3 and n%4==3: r=-r
        a%=n
    return r if n==1 else 0
def isprime(n):
    if n<2: return False
    for d in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n%d==0: return n==d
    dd=n-1;s=0
    while dd%2==0: dd//=2;s+=1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        x=pow(a,dd,n)
        if x in (1,n-1): continue
        for _ in range(s-1):
            x=x*x%n
            if x==n-1: break
        else: return False
    return True
def factor(n):
    f={};d=2
    while d*d<=n:
        while n%d==0: f[d]=f.get(d,0)+1; n//=d
        d+=1 if d==2 else 2
    if n>1: f[n]=f.get(n,0)+1
    return f
smallp=[l for l in range(3,200) if isprime(l)]
def lnr(p):
    for l in [2]+smallp:
        if pow(l,(p-1)//2,p)==p-1: return l
stats=dict(inst=0,packets=0,scaled=0,lsign=0,recip=0)
ps=[]
p=17
while len(ps)<12 and p<5*10**7:
    if isprime(p):
        l=lnr(p)
        if l and l>=31: ps.append((p,l))
    p+=8
print("primes",ps)
for (p,ell) in ps:
    P3=[t for t in smallp if t<ell and t%4==3]
    M_primes=[p]; c=p+2
    while not isprime(c): c+=2
    M_primes.append(c); M=p*c; n=p*p*c
    for r,s in combinations(P3,2):
        b=r*s
        for cc in (1,-1):
            T=[t for t in P3 if t not in (r,s) and jac(ell,t)==cc and jac(b,t)==-1]
            for size in (0,2):
                for Ssub in combinations(T,size):
                    S=1
                    for t in Ssub: S*=t
                    mod=(b*ell)**2
                    found=0
                    Si=pow(S,-1,8*mod)
                    c8=(3*pow(S,-1,8))%8; cm=((-p+b*ell)*pow(S,-1,mod))%mod
                    q0=next(v for v in range(cm,cm+8*mod,mod) if v%8==c8)
                    for q in range(q0,q0+8*mod*400,8*mod):
                        if q<=ell or q%4!=3 or (q*S)%8!=3 or (q*S-(-p+b*ell))%mod or q==p: continue
                        if any((q*S+p)%l==0 for l in M_primes): continue
                        if not isprime(q): continue
                        found=1;break
                    if not found: continue
                    k=q*S; assert (p+k)%4==0; x=(p+k)//4
                    stats['inst']+=1
                    fx=factor(x)
                    assert x%2==1 and fx.get(ell)==1 and fx.get(r)==1 and fx.get(s)==1
                    assert gcd(x,M)==1 and gcd(k,p*x)==1
                    for l2 in fx:  # (l/k)=(p/l)
                        assert jac(l2,k)==jac(p,l2); stats['recip']+=1
                    assert jac(ell,q)==-1 and jac(b,q)==1; stats['lsign']+=1
                    G=1
                    for l2,e in fx.items():
                        if e%2: G*=l2
                    if jac(G,q)==1: G//=ell
                    if Ssub and jac(G,Ssub[0])==1: G//=b
                    assert jac(G,q)==-1 and all(jac(G,t)==-1 for t in Ssub)
                    opt=[l2 for l2 in fx if l2 not in (ell,r,s)]
                    W=None
                    for eps in product((0,1),repeat=min(len(opt),12)):
                        Wc=G
                        for l2,e in zip(opt,eps): Wc*=l2**(2*e)
                        if Wc%q==q-1: W=Wc;break
                    if W is None: continue
                    h=1
                    for t in Ssub:
                        u=(t-1)//2; h=h*u//gcd(h,u)
                    assert h%2==1
                    w=W**h
                    assert (w+1)%k==0
                    y=p*x*(1+w)//k; assert p*x*(1+w)%k==0
                    z=Fraction(y,w)
                    assert Fraction(4,p)==Fraction(1,x)+Fraction(1,y)+1/z
                    den=z.denominator; fr=factor(den); rr=1;cap=0
                    for l2,e in fr.items():
                        assert e%2==0 and l2!=2 and l2!=p and y%l2==0 and x%l2==0
                        rr*=l2**(e//2); cap=max(cap,e//2)
                    assert 2*cap<=3*h
                    stats['packets']+=1
                    X,Y,Z=x*n//p,y*n//p,z*Fraction(n,p)
                    assert Fraction(4,n)==Fraction(1,X)+Fraction(1,Y)+1/Z
                    assert Z.denominator==rr*rr and gcd(rr,n)==1 and all(Y%l2==0 for l2 in fr)
                    stats['scaled']+=1
print(stats)
```
```python
# Generic §6 capped-packet algebra replay on small instances (exponent parity rule, w=W^h, scaling by n/p).
from fractions import Fraction
from math import gcd
from itertools import product
exec(open('replay.py').read().split("smallp=")[0])
cnt=dict(tried=0,packets=0,maxcap=0)
for p in range(17,1500,8):
    if not isprime(p): continue
    for k in range(3,400,8):
        fk=factor(k)
        if any(e>1 or t%4!=3 for t,e in fk.items()) or k%p==0: continue
        x=(p+k)//4
        if x%2==0 or gcd(x,k)>1: continue
        fx=factor(x)
        h=1
        for t in fk:
            u=(t-1)//2; h=h*u//gcd(h,u)
        opts=[]
        for l,e in fx.items():
            opts.append([(l,c) for c in ((0,1,3) if e%2 else (0,2))])
        if len(opts)>6: continue
        for ch in product(*opts):
            W=1
            for l,c in ch: W*=l**c
            if W==1: continue
            cnt['tried']+=1
            if pow(W,h,k)!=k-1: continue
            w=W**h; y=p*x*(1+w)//k; z=Fraction(y,w)
            assert Fraction(4,p)==Fraction(1,x)+Fraction(1,y)+1/z
            den=z.denominator; fr=factor(den) if den<10**12 else None
            if fr is None: continue
            cap=0
            for l,e in fr.items():
                assert e%2==0 and l not in (2,p) and y%l==0
                cap=max(cap,e//2)
            assert 2*cap<=3*h
            pp=p+2
            while not(isprime(pp) and x%pp): pp+=2
            n=p*pp; X,Y,Z=x*pp,y*pp,z*pp
            assert Fraction(4,n)==Fraction(1,X)+Fraction(1,Y)+1/Z and Z.denominator==den and gcd(den,n)==1
            cnt['packets']+=1; cnt['maxcap']=max(cnt['maxcap'],cap)
print(cnt)
```
