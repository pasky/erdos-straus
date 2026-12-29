# Hostile cross-lab review B of z128 CROSSPAY at `d9424cb82` (Opus)

Reviewer: Claude Opus (independent hostile review of Astra-authored work), 2026-12-29.
Object: `git show d9424cb82:notes/z128/CROSSPAY.md` (diff `9324823c6..d9424cb82`: only the note changed; no scripts or data in the lane).
Focus: §2 construction, §5 realization of primes and actual claims, scope/quantifiers; §§1, 3, 4, 6 also checked.

## Verdict

**ACCEPT-WITH-FIXES.** No CLAIMED proof, no major flaw. The mathematics of §§1–6 checks out line by line. §2–§5 is a
correct conditional-free (but ineffective) construction relative to the stated analytic inputs; §6 is a correct and
simple upper bound. Required fixes are one sign typo and scope/quantifier wording in §0 and §2; nothing changes a
statement's truth.

Triage agreed in substance: **BARRIER-SCOPED** (§6) with a positive constructed family (§2); STATUS delta none.
Suggested FRONTIER §6 line (orchestrator's call): *"Off-level Type I transfer from a rich II start (CROSSPAY §1) at
k≤P^.16164: only on P^{1−c/2+o(1)} primes (§6); a constructed family (§2) attains it on ≥P^{1−O(c)} primes with all
three old faces and all labels changed. Open only without richness."*

## Required fixes (by location)

1. **§1 Proof, line 1.** "`QR≡−1/(4n)≡−X mod k`" is a sign error: from `QR=(Qk−m)/n` and `m≡−1/4 mod k`,
   `QR≡+1/(4n)`, and `−X≡−p/4≡1/(4n)` from `pn≡−1`. Replace with `QR≡1/(4n)≡−X mod k`. (Example: `QR=−14`,
   `1/28≡−14 mod 131`; replay: all 187 transfers satisfy `+`, none `−`.) The conclusion `QR≡−X` is right.
2. **§0, Result (§6) sentence.** "rich starts giving this exit are confined to a power-saving exceptional set" lacks
   the quantifiers of the Proposition. State: *for fixed 0<c<1, at most `P^{1−c/2+o(1)}` primes in (P,2P] admit the §1
   transfer at any (possibly composite) `k≤P^.16164` with `ω(X)≥c log P/log log P`*. Without the k-range the sentence
   overstates.
3. **§0, Result (§2) sentence.** Define "hard primes" (here: `p≡1` mod every integer `≤c log p`) and "exponentially
   many … on the log p/log log p scale" (`≥exp(cL)`), and say "at a common prime `k∈(p^c,p^η)`, constructed with the
   family". As written a reader can take "hard primes" for a fixed population.
4. **§2 Theorem, bullet 2.** "give BANK §8 starts" → "give starts of the BANK §8 shape (the floor of REMDESC/BANK §8 at
   this constructed k)". The k is not BANK §8's level (`k≤p^{θ+ε}` prime or biprime from LEAST); the Scope line says
   so, the theorem should too.
5. **Cross-branch links.** `notes/z128/SCARCITY.md` is **not in the tree of `d9424cb82`** (it lives on the SCARCITY
   line, last at `35f2d156f`, which is not an ancestor). Either merge after SCARCITY or pin the commit. I checked the
   references against SCARCITY at `35f2d156f`: (9) = `k≤X^.16164, G≤X^.010, 0≤e<u<k/2, ω(x)≥c log X/log log X`,
   `p≡1 (8)`, labels `k,(p+4Gu²)/k,(p+4Gv²)/k`, mark dictionary `4gab=P+ct′, a+b=jt′`. CROSSPAY's uses match.
6. **Triage line.** "the power loss in §6 is necessary for this move under the richness hypothesis" reads oddly.
   Suggest: "§6: from rich starts at `k≤P^.16164` this move is available only on a power-saving exceptional set;
   §2 shows that set can have size `P^{1−O(c)}`, so the loss is linear in c up to constants."
7. **Review line.** Cite this file.

## Recommended (non-blocking)

* **§6 vs SCARCITY §2.** Add one sentence on why SCARCITY §2 (rich ES denominators `x≤Cp` occur on `X^{1−c+o(1)}`
  primes only) does not already give §6: the output slot `N` need not be rich (`Ga` can be 1). The saving in §6
  comes from `n|4kQ+1` with `Q≤k²` pinning `p mod k` to `P^{o(1)}` classes per Q, paid for by `Ga|X`.
* **Consistency remark for §2 (falsifier check I ran).** In the family, `N` for `Q=A²t²` has `ω(N)≥ω(t)`, which is
  `≍w` for many t, so these primes must lie in SCARCITY §2's exceptional set. They do: `ω(N)/L ≲ 0.5η/(C₁κ)` with
  `κ=log k/Y≥10⁴`, far below η, so `P^{1−η}` is compatible with `P^{1−ω(N)/L}`. Likewise `X` is rich but its face
  is empty. No contradiction; a sentence would preempt the question.
* **§2.2 "at most four forbidden classes".** Say why: the A-choices agree mod `n²`, so all `f` for A-choices agree mod
  n (`f=(4kQ+1)/n`); `B²` gives the other one. This is the only role of the `n²` lift besides `A>n+1`.
* **§4 "Unpaid factor".** Say explicitly that u is the same for every p of the progression (p mod k is fixed by
  `pn≡−1 mod k²`), which is why only `k^{o(1)}` values of u occur.
* **§3 wording.** "copies of primes" → "prime factors counted with multiplicity"; "(even summing over integers
  suffices)" is opaque and can go.
* **§5.** List the constraints on C in one place: `C≳9` for the pair counts in §3 (`(Pk)^{2/3}≪P k^{−2.2}`), `C≥18c_G`
  for `U^{6c}≤x` in (G0), and C large for the (G0)/(G1) smallness; all hold for `C=C₁/η`, `η<.01`.

## Line-by-line checks (hand)

**§1.** `QR≡Gu²≡−p/4≡−X`, `4N=p+f`, `kGa|N`, `D=kQ|N²` ✓. Integrality of R from `m≡kQ mod n` ✓; `f=(4kQ+1)/n` ✓;
`R=k/n−k/(4Q)+1/(4Qn)`, `0<|R|<k` ✓. Converse (`n≡3 (4)`, `pn≡−1`, `m=Q(k−nR)`, `R>0⇒n<k`) ✓. Triple:
`4dab=4nN−4kQ=pn+1`, sum = `(pn+1)/(pdab)=4/p` ✓, Type I ✓. Negative R with `n<k` forces `4Q<n`, unique Q ✓.
Extra identity used in §5: `f·(1+4kGb²)/n = p²+4kGc²` ✓ (symbolic and replay). Example ✓ (all numbers).
**F1 screen** (odd squares) ✓ including the prime 2 via `k≡7 (8)`.

**§2.1.** Counts `w∼Y/(2log Y)`, deletions `o(w)`, `|S|≥2^{w/2−o(w)}` ✓. All Q in (4) `≡B² mod n`, A-choices `≡A²l²
mod n²` ✓; distinct squarefree parts ✓. (5) gives `4Q|nk−1` (`nk≡5 mod 8`, `H³A²B²|nk−1`) and `n|4kQ+1` ✓. Random
residues at `7≤q≤Y`: 4 forbidden unit classes per t, product `≍(log Y)^{−4}`, first-moment choice ✓; 3, 5 automatic,
`f≡3 (8)` ✓. Linnik scale: `k>3^h>e^{10000Y}`, `log k≪Y`, `WH⁴A²B²n=e^{(3+o(1))Y}<k^.001` ✓. `f∈[k^.999,k^1.001]`, `f_B<k<f_A` ✓.

**§2.2 table** ✓ at every prime of `D₀`: X (`v_q=3` on H, 1 at A,B), Z (`1−k²` unit since `n²≢1` at H,A,B; A>n+1
handles A), N (`nN=nX+kQ−m`; `v_k(nN)=1` from `nN=(pn+1)/4+kQ`). Reciprocity chain `(n/k)=(−k/n)=1`, `(−p/k)=1`,
`(X/k)=−1` (⇒ odd index), `(G/k)=(−k/G)=(−n/G)=(G/n)=1` ✓. Floor start `0≤e<u<k/2<v`, `k|u+v` ✓.

**§3.** (7) exhaustive for prime p, `V<p`, `(h,pV)=1` (all four slots satisfy this; `gcd(f,N)|p`) ✓. Residual reductions
for `p(k+1)/4` (`k/(pJ)`) and `pZ` (`k/Z`) ✓. Estimate (8): `zy≤T^{2/3}≪(Pk)^{2/3}≪P/D₀`, step `D₀/(4D)` (resp.
`kD₀/4`) prime to zy, ≤`2^{ω(h)}·2` root classes for exponents ±1,±2 at odd h ✓. N with nonzero largest digit:
`gcd(step,f)≤D₀/k²` since `k∤f`; pair count term needs `C≳9` ✓. The case split (largest digit; small/large z,y) is
complete. Row count `k^{o(1)}` ✓.

**§4.** Small-word equality over ℚ: numerators/denominators `<k^.41` vs moduli `≥k^.999` ✓. X: sign forces `i+j=±1`,
then `v_n=∓1≠0` since `n∤4Dzy` ✓. Z: all positive ✓. N-II: `ε=1` forces word `=4Q`, odd ✗ ✓. N-I: `ε=1`, `M=Q`,
`z=y=1`, `U=kQ` (needs `Q|D′²`: true for `D′=Q/A` as `A²|Q`, and `D′=B`) ✓. Static face `pJ`: all steps ✓
(`i≥1` since `a≤J<k`; `d<n`; `|4da−n|<4n²+n<k`). Unpaid factor: `4nGu²≡1 ⇒ u>√(k/(4nG))`; `k^{.5−.0005−.011}>k^.48` ✓; `e>0` ✓.

**§5.** Checked against the exact (G0)/(G1) text of `H4_NOT_POLYLOG.md` Lemma 7b at this commit: `U=k³`, `x=k^C`,
`log x/log U=C/3`; (G1)'s `exp(−log x/log U)=e^{−C/3}`; exceptional regime `u=(1−β)log x<C/(3κ_G)` bounded ✓;
lower main term `P−((2P)^β−P^β)/β ≥ P(1−P^{β−1})` since `(2^β−1)/β≤1` ✓; all characters mod `D₀<k^{2.001}` have
conductor `≤U` ✓; Siegel with ε=.001 ✓. Loss budget `(P/D₀)k^{−.01+o(1)}` vs `≫(P/D₀)k^{−.005}` ✓;
`P^{1−2.006η/C₁}≥P^{1−η}` ✓. Theorem sizes: `p^c<k<p^η`, `ω(X)≥w≍Y/log Y≥cL`, `exp(cL)≤2^{w/2−o(w)}`,
`log n≍ηL`, `c log p≤Y` — all need c₀ small depending only on the Linnik exponent ✓. Distinct triples (N least:
`b>a⇔nN>2kQ`) ✓. Labels: outputs `n,f,(1+4kGb²)/n` match SCARCITY's mark dictionary with `(P,c)=(1,p)`,
`g=kG`, `t′=n`, `j=c`; sizes `n<k`, `f≤k^1.001≪p/k`, third `≥p²/f>W` (ratio `≥k²/(nf)≥k^{.998}`) ✓.

**§6.** `Q≤k²` in both signs ✓; `F≤P^{.51}` ✓; moduli coprime, product `≤k³F≤P^{.99492}` ✓;
`Σ_{b≤k²}τ(b)gcd(F,b)/b≤P^{o(1)}` ✓; `Σ1/F≤(Σ1/q)^h/h!=P^{−c/2+o(1)}` ✓. Linear-in-c sandwich with §2 ✓.

## Replays (bounded; `ulimit -v 2000000`, one process, scratch via `mktemp -d`, each <60 s)

* **s1 (§1).** All primes `p≡1 (4)`, `p<1500`, `k≡3 (4)`, `k<min(p,200)`, `n≡3 (4)`, `n≤3k`, `pn≡−1`, `Q|gcd(X²,m)`,
  `4kQ≡−1 (n)`: **187** transfers, all give valid Type I triples with the claimed R, f, N, `Ga|X`, label identity;
  sign of `QR` is `+1/(4n)` in all 187. Converse (all `Q=Ga²`, `Ga|X`, both R, `f|4kQ+1`): **194** hits, all satisfy
  (2)–(3). 62 checks of `R<0, n<k ⇒ 4Q<n`. Example of §1 reproduced exactly.
* **s2 (static face, §4).** 13 primes n ≤107, all B with `1<4B²<n`, 6 primes k each (`k≡3 (4)`, `k≡−1/(4B²) mod n`,
  `k>4n²+n`), 4 primes p each with `pn≡−1 mod k`: **1008** tests, **0** solutions containing `p(k+1)/4`; control
  (unconstrained p near k): 685 hits, so the test is not vacuous.
* **s3 (toy §2.1–2.2).** `n=359`, `B=7`, 14 H-primes, `|S|=3`, A by CRT/search, k (95 digits) and p (312 digits) by
  Miller–Rabin in the exact classes (5) and §2.2 (W replaced by 120; no 3^h, no randomisation at `q≤Y`, size
  conditions (6) not imposed). Verified: `4Q|nk−1`, `n|4kQ+1`, A-choices' f agree mod n, `f_B<k<f_A`, **the full §2.2
  table** (exact D-parts of X, Z and all six N), the Legendre claims, six starts with `0<e<u<k/2<v`, six §1
  payments, `R≡(u/a)²`, `b>a`, and disjoint old/new label sets.

## Coverage — what was not checked

* Gallagher/Montgomery–Vaughan Thm 28.19, Siegel and Linnik themselves (taken as stated in H4 Lemma 7b); the
  absolute constants c₀, C₁ are not computed. No numerical onset exists (`k>e^{10000Y}`).
* The emptiness of the faces X, Z and the uniqueness at N were checked only by hand (§§3–4); they are asymptotic and
  not replayable at feasible sizes (s3 does not factor its 300-digit numbers).
* BANK/REMDESC/SIGNED/LIFT dictionaries beyond SCARCITY §4's mark dictionary; SCARCITY's own proofs.
* The "Gap and next test" paragraph is a proposal, not a claim; not evaluated.

## Appendix: replay scripts (verbatim)

### s1.py
```python
# Replay CROSSPAY §1 (transfer + converse + example) on a bounded small range.
from math import gcd, isqrt
from fractions import Fraction as Fr
def isprime(n):
    if n<2: return False
    i=2
    while i*i<=n:
        if n%i==0: return False
        i+=1
    return True
def divisors(n):
    ds=[];i=1
    while i*i<=n:
        if n%i==0:
            ds.append(i)
            if i*i!=n: ds.append(n//i)
        i+=1
    return ds
# Example
p,k,n=15121,131,7
X=(p+k)//4; m=(n*k-1)//4; Q=1
R=Fr(k-Fr(m,Q),n); f=Fr(4*k*Q+1,n)
N=(p+int(f))//4; d=k; a=1; c=N//(d*a); b=n*c-a
assert X==3813 and m==229 and R==-14 and f==75 and (36*36-(-14))%131==0
assert (d*a*c,d*b*c,p*d*a*b)==(3799,767398,400131902)
assert Fr(4,p)==Fr(1,3799)+Fr(1,767398)+Fr(1,400131902)
assert isprime(p) and isprime(k) and isprime(n)
assert f*Fr(1+4*k*b*b,n)==p*p+4*k*c*c
print("example ok")
cnt=0;conv=0;negchk=0;typo=0
for p in range(5,1500,4):
    if not isprime(p): continue
    for k in range(3,min(p,200),4):
        X=(p+k)//4
        if gcd(X,k)!=1: continue
        X2=X*X
        # sign check: QR ≡ 1/(4n) mod k (not -1/(4n))
        for n in range(3,3*k+1,4):
            if (p*n+1)%k: continue
            m=(n*k-1)//4
            for Q in divisors(gcd(X2,m)):
                if (4*k*Q+1)%n: continue
                Rn=k-m//Q
                assert Rn%n==0
                R=Rn//n; f=(4*k*Q+1)//n
                assert f==k+4*Q*R and abs(R)<k and R!=0
                assert (Q*R*4*n-1)%k==0          # QR ≡ +1/(4n)
                if (Q*R*4*n+1)%k==0: typo+=1     # would be -1/(4n)
                assert (Q*R+X)%k==0
                N=X+Q*R; assert 4*N==p+f and N%k==0
                # Q=G a^2 with Ga|X
                G=1;a=1;qq=Q;pr=2
                while qq>1:
                    e=0
                    while qq%pr==0: qq//=pr;e+=1
                    if e: G*=pr**(e%2); a*=pr**(e//2)
                    pr+=1
                assert X%(G*a)==0
                d=k*G; assert N%(d*a)==0
                c=N//(d*a); b=n*c-a
                assert 4*d*a*b==p*n+1 and b>0
                assert Fr(4,p)==Fr(1,d*a*c)+Fr(1,d*b*c)+Fr(1,p*d*a*b)
                assert (d*a*b)%p and c%p
                assert f*(1+4*k*G*b*b)==n*(p*p+4*k*G*c*c)
                if R<0 and n<k: assert 4*Q<n; negchk+=1
                cnt+=1
        # converse: Q|X^2 via Ga|X, R in (-k,k), QR≡-X, f>0, f|4kQ+1
        for g in divisors(X):
            for a in divisors(X//g):
                # G squarefree
                if any(g%(q*q)==0 for q in range(2,isqrt(g)+1)): continue
                Q=g*a*a
                if gcd(Q,k)!=1: continue
                r0=(-X*pow(Q,-1,k))%k
                for R in (r0,r0-k):
                    if R==0: continue
                    f=k+4*Q*R
                    if f<=0 or (4*k*Q+1)%f: continue
                    n=(4*k*Q+1)//f
                    m=(n*k-1)//4
                    assert n%4==3 and (p*n+1)%k==0 and m%Q==0 and (4*k*Q+1)%n==0
                    assert R*n==k-m//Q
                    conv+=1
print("forward transfers",cnt,"converse",conv,"neg-R n<k checks",negchk,"hits for -1/(4n) sign",typo)
```

### s2.py
```python
# Static old face (§4): with n odd, 1<4B^2<n, k≡-1/(4B^2) mod n, 4n^2+n<k, pn≡-1 mod k,
# no ES solution contains p(k+1)/4. Brute force via (ky-pJ)(kz-pJ)=(pJ)^2.
from math import gcd
def isprime(n):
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
def factor(n):
    fs={};q=2
    while q*q<=n:
        while n%q==0: fs[q]=fs.get(q,0)+1;n//=q
        q+=1
    if n>1: fs[n]=fs.get(n,0)+1
    return fs
def divs(fs):
    ds=[1]
    for q,e in fs.items(): ds=[d*q**i for d in ds for i in range(e+1)]
    return ds
tests=0;viol=0;ctrl_hits=0
for n in (11,19,23,31,43,47,59,67,71,79,83,103,107):
    for B in range(1,10):
        if not (1<4*B*B<n): continue
        r=(-pow(4*B*B,-1,n))%n
        found=0;k=4*n*n+n+1
        while found<6:
            k+=1
            if k%4!=3 or k%n!=r or not isprime(k): continue
            found+=1
            J=(k+1)//4
            fsJ=factor(J)
            pc=0;p=(-pow(n,-1,k))%k
            while pc<4:
                p+=k
                if p%4!=1 or not isprime(p): continue
                pc+=1
                fs=dict(fsJ); fs[p]=fs.get(p,0)+2
                for q in fsJ: fs[q]*=2
                pJ=p*J
                hit=any((d+pJ)%k==0 and d<=pJ for d in divs(fs))
                tests+=1; viol+=hit
            # control: a p with pn' ≡ -1 for other n' should sometimes hit
            for p in range(k+2,k+20000,4):
                if isprime(p):
                    fs=dict(fsJ); fs[p]=fs.get(p,0)+2
                    for q in fsJ: fs[q]*=2
                    if any((d+p*J)%k==0 and d<=p*J for d in divs(fs)): ctrl_hits+=1
print("static-face tests",tests,"violations",viol,"control hits (unconstrained p)",ctrl_hits)
```

### s3.py
```python
# Toy replay of CROSSPAY §2.1-2.2 algebra (classes (4),(5), progression, table, starts, §1 payments, labels)
# at small parameters; size conditions (6) NOT imposed (W=120 instead of lcm(1..Y), no 3^h, no q<=Y randomisation).
from math import gcd, prod
from fractions import Fraction as Fr
from itertools import combinations
import random
random.seed(1)
def isprime(n):
    if n<2: return False
    for q in (2,3,5,7,11,13,17,19,23,29,31,37,41,43,47):
        if n%q==0: return n==q
    d=n-1;s=0
    while d%2==0: d//=2;s+=1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37,41,43,47):
        x=pow(a,d,n)
        if x in (1,n-1): continue
        for _ in range(s-1):
            x=x*x%n
            if x==n-1: break
        else: return False
    return True
def leg(a,p): return pow(a%p,(p-1)//2,p)
def crt(rs):
    x,M=0,1
    for r,m in rs:
        t=((r-x)*pow(M,-1,m))%m; x+=M*t; M*=m
    return x%M,M
n=359; assert isprime(n) and n%120==119
bad=[q for q in range(2,1000) if (n*n-1)%q==0 and isprime(q)]
B=7; assert 1<4*B*B<n and B%3==1 and B not in bad
Hp=[q for q in range(11,200) if isprime(q) and q%3==1 and q not in bad and q!=B][:14]
H=prod(Hp)
cls={}
for r in range(len(Hp)+1):
    for c in combinations(Hp,r):
        d=prod(c); cls.setdefault(d%(n*n),[]).append(d)
l,S=max(cls.items(),key=lambda kv:len(kv[1]))
print("H primes",Hp,"|S|=",len(S))
s=S[0]
lam=next(x for x in range(2*n+1,3*n) if (x*l-B)%n==0)
A=crt([(lam,n*n),(1,3)])[0]
while not isprime(A): A+=3*n*n
assert A>n+1 and (A*l-B)%n==0
Qs=[('B',B*B,1,B)]
for t in S:
    g=gcd(s,t); G=s*t//(g*g)
    Qs.append(('Ast',A*A*s*t,G,A*g)); 
    if t!=s or True: Qs.append(('Att',A*A*t*t,1,A*t))
# dedupe by Q
seen=set();Q2=[]
for q in Qs:
    if q[1] not in seen: seen.add(q[1]);Q2.append(q)
Qs=Q2
for _,Q,G,a in Qs: assert Q==G*a*a and (Q-B*B)%n==0
M1=H**3*A*A*B*B
r0,Mk=crt([(3,8),(1,3),(1,5),((-pow(4*B*B,-1,n))%n,n),(pow(n,-1,M1),M1)])
k=r0
while not isprime(k): k+=Mk
assert k%4==3
m=(n*k-1)//4
fs={}
for name,Q,G,a in Qs:
    assert m%Q==0 and (4*k*Q+1)%n==0 and (n*k-1)%(4*Q)==0
    fs[Q]=(4*k*Q+1)//n
assert len(set(fs.values()))==len(fs)
fB=fs[B*B]; assert fB<k and all(f>k for Q,f in fs.items() if Q!=B*B)
fA=[f%n for Q,f in fs.items() if Q!=B*B]; assert len(set(fA))==1   # A-choices agree mod n
forb={(-k)%n,(-pow(k,-1,n))%n,(-fB)%n,(-fA[0])%n}
pn=next(x for x in range(1,n) if x not in forb)
D0=120*H**4*A*A*B*B*n*k*k
cons=[(1,120),((-pow(n,-1,k*k))%(k*k),k*k),((-k+4*H**3)%H**4,H**4),((-k+4*A)%(A*A),A*A),((-k+4*B)%(B*B),B*B),(pn,n)]
pr,Mp=crt(cons); assert Mp==D0
p=pr+D0*random.randrange(1,10**6)
tries=0
while not isprime(p): p+=D0;tries+=1
print("log10 k",len(str(k)),"log10 p",len(str(p)),"tries",tries)
primes_D0=[2,3,5,n,A,B,k]+Hp
def Dpart(x):
    d=1
    for q in primes_D0:
        while x%q==0: x//=q;d*=q
    return d
X=(p+k)//4; Z=(p*k+1)//4
assert Dpart(X)==A*B*H**3 and Dpart(Z)==1
for name,Q,G,a in Qs:
    f=fs[Q]; N=(p+f)//4; assert 4*N==p+f
    exp=k*B if name=='B' else k*Q//A
    assert Dpart(N)==exp,(name,)
    assert X%(G*a)==0
# Legendre claims
assert leg(n,k)==1 and leg(-p,k)==1 and leg(X,k)==k-1
assert (n*p+1)%k==0 and n<k
cntstart=0
for name,Q,G,a in Qs:
    if name=='Att' and G!=1: raise
    if G>1 or name!='Ast':
        pass
    assert leg(G,k)==1 and leg(G,n)==1
    # start for G
    w=(-p*pow(4*G,-1,k))%k; u=pow(w,(k+1)//4,k); assert u*u%k==w
    u=min(u,k-u)
    XG=X//G; j=(XG+u*u)//(k*u); v=j*k-u; e=(XG-u*v)//k
    assert XG==u*v+k*e and 0<=e<u<k/2<v and (u+v)%k==0
    assert e>0 and XG%u!=0
    cntstart+=1
    # §1 payment with this Q
    R=Fr(k-Fr(m,Q),n); assert R.denominator==1; R=int(R); f=fs[Q]
    assert (R-pow(u*pow(a,-1,k),2,k))%k==0
    N=X+Q*R; d=k*G; c=N//(d*a); assert N==d*a*c
    b=n*c-a; assert 4*d*a*b==p*n+1 and b>a
    assert Fr(4,p)==Fr(1,d*a*c)+Fr(1,d*b*c)+Fr(1,p*d*a*b)
    lab_old={k,(p+4*G*u*u)//k,(p+4*G*v*v)//k}
    assert (p+4*G*u*u)%k==0 and (p+4*G*v*v)%k==0
    lab_new={n,f,(1+4*k*G*b*b)//n}; assert (1+4*k*G*b*b)%n==0
    assert not (lab_old & lab_new)
    assert f*((1+4*k*G*b*b)//n)==p*p+4*k*G*c*c
print("Q choices",len(Qs),"starts/payments verified",cntstart)
```
