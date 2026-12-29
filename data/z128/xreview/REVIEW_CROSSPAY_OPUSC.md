# Hostile cross-lab review of z128 CROSSPAY (Opus C)

Reviewed: `notes/z128/CROSSPAY.md` at commit d9424cb82 (branch side-agent/z128-crosspay); diff 9324823c6..d9424cb82, which
touches only the note (§0 rewrite and new §§2–6; no scripts or data in the diff). Author: Astra. Reviewer: Opus (Claude), other lab.

**Verdict: ACCEPT-WITH-FIXES.** No CLAIMED proof of ES or of ES for large primes; none is asserted, and the scope is stated
correctly. I found no mathematical error in §§1–6. The fixes needed are one sign typo in the §1 proof, broken cross-branch
links, the §0 Review/Triage form, and some wording.
**Triage:** BARRIER-SCOPED (the §6 proposition), with §2 as the matching sharpness family. One FRONTIER line, best merged
into the existing "Move off a rich level" bullet (FRONTIER §7, which quotes SCARCITY). **STATUS delta: none** (agree).

## 1. Coverage

| item | how checked | result |
|---|---|---|
| §1 algebra: R integral, f=(4kQ+1)/n, QR≡−X, k\|N, kGa\|N, D\|N², 4dab=pn+1, triple, Type I, \|R\|<k, R≠0, converse, R<0 ⇒ 4Q<n, uniqueness of Q | line-by-line by hand; replayed on 172 random transfers (p∈[10⁵,10⁷], k<200, both signs of R, 107 with R<0); every assertion passed | correct, **except a sign typo** (fix 1) |
| §1 worked example p=15121 | replayed: X=3813, m=229, R=−14≡36², f=75, N=3799, triple (3799,767398,400131902) sums to 4/p | correct |
| (7) two-test dichotomy at a slot V=(p+h)/4, uniqueness per U | brute-force completion enumeration against II-ratios ∪ I-divisors for all primes p<700 and all admissible h: 9903 slots, all equal | correct |
| SCARCITY mark dictionary ↔ §5 output labels n, f, (1+4kGb²)/n; identity f·(1+4kGb²)/n=p²+4kGc² | by hand: (4da²+1)(4db²+1)=n²(p²+4dc²) using 4dab=pn+1 and a+b=nc; also numerically | correct |
| §2.1 construction: pigeonhole sizes, n≡−1 (120), B, A (the 2n–3n lift guarantees A>n+1), the classes (5), 4Q\|nk−1 and n\|4kQ+1, unit choices at 7≤q≤Y, the scale (6), f∈[k^.999,k^1.001] | by hand | correct (one vestigial condition, fix 6) |
| §2.2 table (valuations of X, Z, N at all primes of D₀); "actual starts"; reciprocity chain | by hand. **Toy replay** of the whole §2.1–2.2 recipe with Y=12, H=13·19, B=31, n=4079, A=133114117, k (34 digits), p (106 digits), rows Q=B² and A² (G=1 only): table rows X, Z, N exact; n is the least representative of −1/p mod k; (n/k)=(−p/k)=1 and (X/k)=−1; the start has 0<e<u<k/2<v; the B² row has f<k and the A² row f>k; both triples are valid and Type I; N is the least denominator; b>a; labels are disjoint and L₃ exceeds the old labels. The (G/k)=(G/n) chain was checked on 20000 random (n,G,k) | correct |
| §3 (8) and the case of a nonzero largest digit at N; §4 X, Z, N, the static face, the unpaid factor | line by line, including the exponents, the k^.6 size bound, the n-adic argument at X, parity at N, U=kQ being the only survivor, and the C thresholds (C>≈8.3 needed; C=C₁/η≥100C₁ given) | correct |
| static old face J=(k+1)/4 | replayed: 1425 instances (n≡3 (4) prime <200, 1<4B²<n, k≡−1/(4B²) mod n, 4n²+n<k prime) gave 0 hits; the control without the class condition gave hits | correct |
| §5 prime input (G0)/(G1), Siegel, primitive/induced correction, unweighting | checked at the interface level against the form of (G0)/(G1) quoted in H4_NOT_POLYLOG Lemma 7b | correct as used |
| §5 label separation and distinct triples | by hand plus the toy | correct |
| §6 proposition | line by line (Q≤k² in both signs, coprime moduli, k³F≤P^.99492, gcd sum, Mertens/Stirling) | correct |
| F1–F4 screens | F1 by hand (reciprocity, 2 via k≡7 (8)) | correct; F2–F4 are non-claims |

**Not checked:**
* the Montgomery–Vaughan/Gallagher source behind (G) (I relied on the H4 Lemma 7b statement and its own reviews);
* that the §2 family lies inside or outside SCARCITY's exceptional set (not claimed, and irrelevant because no label is shared);
* an end-to-end numerical instance of the emptiness and uniqueness claims, which is impossible because the regime needs
  log k>10000Y. The toy violates (6), so it tests only the algebra and the valuations, not the exclusion estimates;
* rows with G≠1 at toy scale, because no two divisors of a small H collide mod n². Their reciprocity was checked separately.

Scratch: `/tmp/xrev_crosspay_1Bij` (s1.py §1 random, s7.py (7) brute force, sj.py static face, rec.py reciprocity, toy.py §2 recipe). All ran
under ulimit -v 2 GB, timeout 90 s, one process. toy.py is reproduced in the appendix.

## 2. Line-by-line findings

**§1.**
* The proof's "QR≡−1/(4n)≡−X mod k" has the wrong sign. From QR=(kQ−m)/n and m≡−1/4 (mod k) we get QR≡**+**1/(4n), which
  is ≡−p/4≡−X because 1/n≡−p. In the example, QR≡117≡1/28 (mod 131)=−X, whereas −1/28≡14=X. The conclusion stands.
* Everything else is verified:
  * "Q\|X² ⇔ Ga\|X": checked prime by prime;
  * "|R|<k": R=k/n−k/(4Q)+1/(4Qn);
  * R>0 forces n<k, via m=Q(k−nR)>0;
  * "p∤c": a sum of three 1/(px_i) cannot be 4/p;
  * the multiple p(pn+1)/4.
* "This is still a tied class condition" is jargon without a definition; rephrase.

**§2 Theorem and §2.1.**
* The 2n–3n lift for A is what makes A>n+1 automatic, but this is not said. Say it, because otherwise "n+1<A" plus Linnik
  looks unjustified.
* The A choices agreeing mod n² are what give "at most four forbidden classes" at n (the A-type f coincide mod n). Say so.
* The conditions **q≡1 (3)** on the H primes and **A,B≡1 (3)** play no visible role: the f exclusions at 3 and 5 need only
  that Q is a unit there. Either state what they are for or drop them. They are harmless.
* "(even summing over integers suffices)" is unclear.
* The counting of the retained t is correct: the expected number is ≥|S|·Y^(−O(1)), and Y^(O(1))=exp(o(w)).
* The sizes check out: log n≍ηL/C₁ and #G=exp(Ω(Y/log Y))=exp(Ω(ηL)), so c=c₀η with c₀≲1/(C₁·Linnik constant). This also
  gives p≡1 mod every integer up to c log p.

**§2.2.**
* The table is right. The key point is nN=nX+kQ−m=(pn+1)/4+kQ, with v_H(X)=3≤v_H(m) and v_A(X)=v_B(X)=1<v_{A,B}(m).
* Z is a unit at HAB because n²≢1 there (A>n+1). The reciprocity chain and the starts were replayed.

**§3.** This is the most error-prone part, and it holds.
* The digit grouping covers partial prime powers.
* The eliminated digit makes the exponents ∈{±1,±2}.
* T mod k is known at X (p mod k is fixed) and at Z (T=Z≡1/4). T mod f is **not** known at N. The note correctly avoids
  substituting it, by splitting on whether the largest digit is zero.
* (8): zy≤T^(2/3)≤(Pk)^(2/3)≪P/D₀ absorbs the "+1" pointwise. Root counting gives 2^ω(h) classes, and the harmonic sums
  are fine.
* For a nonzero largest digit at N, gcd(step,f)≤D₀/k² because f is a unit mod k. The (Pk)^(2/3+o(1)) pair term is below
  (P/D₀)k^(−.1) once C>≈8.3.

**§4.**
* After substitution, numerator and denominator are <k^.6: z²y²<k^.4, and n², D², 16 and Q² are all <k^.01. So
  congruence ⇒ equality is valid.
* **X:** negativity forces i+j=±1, giving n-adic valuation ∓1≠0. Correct.
* **Z:** positivity. Correct.
* **N, II:** a k-exponent of 1 forces an odd ratio to equal 4Q. Correct.
* **N, I:** e=1 is forced, the T-part must be empty, and the D′-part must equal Q. This is attainable, because Q\|D′² in
  both row types. So U=kQ is the unique completion, and it is the §1 triple. Correct.
* **Static face:** the case analysis is correct (i≥1 since a≤J<k; d<n; |4da−n|<k; n odd). Replayed.
* **Unpaid factor:** u is fixed per G because p mod k is fixed, which is why "k^o(1) possible u" is right. The note should
  say this explicitly.

**§5.**
* (G0): x=k^C and U=k³ give log x/log U=C/3 and U^(6c)≤x. The (G0) error is ≤C_G P[e^(−C/(3κ_G))+…]/φ(D₀). The note's
  "less than P/10 per endpoint" is in the numerator, i.e. before dividing by φ(D₀). State that normalisation.
* (G1): the main term is ≥P(1−P^(β−1))≫P min(1,u). The bound u≤C/(3κ_G) is what makes e^(−C/3) win. Correct.
* Siegel at conductor ≤k^2.001 gives 1−β≫k^(−.003). The prime count ≫(P/D₀)k^(−.005) beats the losses
  (P/D₀)k^(−.01+o(1)).
* The final P^(1−η) needs only C≥2.006/η; C=C₁/η is ample.
* Label separation:
  * the old labels are k, ≍p/k and ≍p²/(4Gu²k);
  * the new labels n and f are <k^1.001;
  * L₃≥p²/f>p²/(4Gu²k)·(1+o(1)), because 4Gu²k≥k²/n.
* "Distinct shifts give distinct triples" holds via the least denominator N.

**§6.**
* Correct. Q≤k² holds in both signs. The moduli are coprime because p is prime. k³F≤P^(3·.16164+.51)=P^.99492.
  Σ_b gcd(F,b)/b≤τ(F)(1+2log k). Σ1/F≤(loglog P+O(1))^h/h!=P^(−c/2+o(1)).
* **Challenge to the framing.** This is a first-moment union bound. The transfer data (k, Q≤k², n\|4kQ+1, Ga\|X) have
  expected count P^(o(1)) per p, and the CRT is independent of F\|X, so the saving is simply the cost P^(−c/2) of the
  richness. The root cause is therefore generic: any one-step move whose data are k^(O(1))-bounded and impose CRT-independent
  congruences mod k and mod divisors of X is equally rare from rich levels.
  * §0's "despite changing all labels" is true, but invites overreading. Add one sentence naming this root cause, so that
    FRONTIER records it as a property of the richness hypothesis rather than of the move.
  * The linear-in-c sharpness (loss between c/2 and η=c/c₀) is correctly stated.
* **Gap paragraph.** It correctly says that the constructed family programs n and m, so it cannot support a universal
  argument. It also correctly says that no reduction from "every Type II fails" to the test has been proved. Good scoping.

**§0 and form.**
* "hard primes" is undefined; replace it with the exact condition (p≡1 mod every integer ≤c log p).
* "Review: none" must become this file, with "cross-review owed" until accepted.
* "Triage: BARRIER-SCOPED with positive family" is not a single class.
* The SCARCITY links (`SCARCITY.md` §§2, 4.1 and §4 (9)) **do not exist in the reviewed tree**. CROSSPAY forked at
  752b47eba, before SCARCITY landed (10ae2ecab…35f2d156f). I checked the cited items against SCARCITY at 35f2d156f, and
  they match: (9) is k≤X^.16164, G≤X^.010, ω(x)≥c log X/loglog X, with p≡1 (8). The §2 family satisfies (9), with
  G<k^.001 and k<p^η. Recheck after rebasing.

## 3. Required fixes (by location)
1. **§1, proof, 2nd sentence:** change `QR≡−1/(4n)≡−X` to `QR≡1/(4n)≡−X mod k`.
2. **§0, Label/Scope and §§2, 6:** rebase onto SCARCITY 35f2d156f or later, and confirm that the cited §2, §4 (9) and §4.1
   still match.
3. **§0, Review:** cite this review, and mark the note "cross-review owed" until the author applies the fixes.
4. **§0, Triage:** use the single class BARRIER-SCOPED, naming §2 as the sharpness family. Proposed FRONTIER wording, to
   append to the "Move off a rich level" bullet: *"(z128 CROSSPAY, PROVED rel. Gallagher/Siegel) The off-level Type I
   transfer of a funded divisor Q\|gcd(X²,(nk−1)/4) occurs from such rich levels on only P^(1−c/2+o(1)) primes; on a thin
   constructed family (≥P^(1−O(c)) primes) it does occur, with all three old faces empty and no shared label."* STATUS:
   none.
5. **§0, Result (§2):** replace "hard primes" with the exact condition.
6. **§2.1:**
   * state that the 2n–3n lift forces A>n+1 and that agreement mod n² is what gives the four forbidden classes at n;
   * justify or drop the "≡1 (3)" conditions;
   * clarify "(even summing over integers suffices)".
7. **§4, unpaid factor:** say that u is determined by G, because p mod k is fixed.
8. **§5:** state that "P/10 per endpoint" is in the numerator (before dividing by φ(D₀)).
9. **§6:** add the root-cause sentence (a first-moment bound, generic for k^(O(1))-data moves from rich levels).

Fixes 1–5 are required for promotion. Fixes 6–9 are recommended wording.

## Appendix: toy.py (the §2 recipe at toy scale; G=1 rows)
```python
import math, random
from fractions import Fraction as F
def isprime(n):
    if n<2: return False
    for q in [2,3,5,7,11,13,17,19,23,29,31,37]:
        if n%q==0: return n==q
    d=n-1;s=0
    while d%2==0: d//=2;s+=1
    for a in [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47]:
        x=pow(a,d,n)
        if x in(1,n-1): continue
        for _ in range(s-1):
            x=x*x%n
            if x==n-1: break
        else: return False
    return True
def crt(rs):
    x,M=0,1
    for r,m in rs:
        g=math.gcd(M,m); assert g==1
        x=x+M*((r-x)*pow(M,-1,m)%m); M*=m
    return x%M,M
def v(x,q):
    e=0
    while x%q==0: x//=q;e+=1
    return e
def jac(a,n):
    a%=n;r=1
    while a:
        while a%2==0:
            a//=2
            if n%8 in(3,5): r=-r
        a,n=n,a
        if a%4==3 and n%4==3: r=-r
        a%=n
    return r if n==1 else 0
Y=12; W=27720; Hp=[13,19]; H=247; B=31
n=next(x for x in range(3845,10**6) if x%120==119 and isprime(x) and all((x*x-1)%q for q in Hp+[B]))
lam=B+2*n  # l=1 (s=t=1)
A=next(a for a in range(lam,10**15,n*n) if a%3==1 and isprime(a))
Qs={'B2':B*B,'A2':A*A}
base,M=crt([(3,8),(1,9),(1,5),((-pow(4*B*B,-1,n))%n,n),(pow(n,-1,H**3*A*A*B*B),H**3*A*A*B*B)])
k=base
while True:
    k+=M
    if not isprime(k): continue
    fs={key:(4*k*Q+1)//n for key,Q in Qs.items()}
    if all(k%q!=q-1 and all(f%q!=q-1 for f in fs.values()) for q in [7,11]): break
print("n",n,"A",A,"k digits",len(str(k)))
for key,Q in Qs.items():
    m=(n*k-1)//4; assert m%Q==0 and (4*k*Q+1)%n==0
fs={key:(4*k*Q+1)//n for key,Q in Qs.items()}
print("f<k for B2:",fs['B2']<k,"f>k for A2:",fs['A2']>k)
forb={(-k)%n,(-pow(k,-1,n))%n}|{(-f)%n for f in fs.values()}
pn=next(r for r in range(1,n) if r not in forb)
base,D0=crt([(1,W),((-pow(n,-1,k*k))%(k*k),k*k),((-k+4*H**3)%H**4,H**4),((-k+4*A)%(A*A),A*A),((-k+4*B)%(B*B),B*B),(pn,n)])
p=base; tries=0
while True:
    p+=D0; tries+=1
    if isprime(p): break
print("p digits",len(str(p)),"tries",tries)
primes=[2,3,5,7,11]+Hp+[A,B,n,k]
def Dpart(x): return math.prod(q**v(x,q) for q in primes)
X=(p+k)//4; Z=(p*k+1)//4
print("table X",Dpart(X)==A*B*H**3,"Z",Dpart(Z)==1)
nmin=(-pow(p,-1,k))%k; print("n is least rep of -1/p mod k:",nmin==n)
print("(n/k)",jac(n,k),"(-p/k)",jac(-p,k),"(X/k)",jac(X,k))
u=next(u for u in range(1,k//2) if (4*u*u+p)%k==0) if False else None
# root via sqrt: k prime, k%4==3
r=pow((-p*pow(4,-1,k))%k,(k+1)//4,k); assert (4*r*r+p)%k==0
u=min(r,k-r); G=1
j=(X//G+u*u)//(k*u); vv=j*k-u; e=(X//G-u*vv)//k
print("start ok", X//G==u*vv+k*e, 0<=e<u<k/2<vv, (u+vv)%k==0, "e>0",e>0, "u|X?",X%u==0)
for key,Q in Qs.items():
    a=B if key=='B2' else A
    m=(n*k-1)//4; R=(k-m//Q)//n; f=(4*k*Q+1)//n; N=X+Q*R
    assert (k-m//Q)%n==0 and f==k+4*Q*R and (p+f)==4*N
    Dexp=k*B if key=='B2' else k*Q//A
    print(key,"R sign",R>0,"R==(u/a)^2 mod k",(R-pow(u*pow(a,-1,k),2,k))%k==0,"table N",Dpart(N)==Dexp)
    d=k*G; c=N//(d*a); assert N%(d*a)==0; b=n*c-a
    tri=(d*a*c,d*b*c,p*d*a*b)
    print("  triple valid",sum(F(1,x) for x in tri)==F(4,p),"typeI",(d*a*b)%p!=0 and c%p!=0,"N least",N==min(tri),"b>a",b>a)
    L3=(1+4*d*b*b)//n; assert (1+4*d*b*b)%n==0 and f*L3==p*p+4*d*c*c
    old=[k,(p+4*G*u*u)//k,(p+4*G*vv*vv)//k]
    print("  labels disjoint",not ({n,f,L3}&set(old)), "L3>max old",L3>max(old))
```
