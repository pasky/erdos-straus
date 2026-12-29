# REVIEW_CROSSPAY_OPUSD — independent hostile cross-lab review of z128 CROSSPAY at `d9424cb82`

Reviewer: Claude Opus (side agent z128-rcrosspayd). Author: Astra. Object: `git show d9424cb82:notes/z128/CROSSPAY.md`,
diff `9324823c6..d9424cb82`. The diff touches **only** the note: there are no lane scripts or data to replay, so all replays
below are mine (scratch `mktemp -d`, `uv`, `ulimit -v ≤3 GB`, `timeout`, one process, each well under 90 s).

## Verdict

**ACCEPT-WITH-FIXES.** No CLAIMED proof. I found no major flaw. §1, the §2.1–2.2 bookkeeping, the §3–4 exactness
arguments, the §5 label comparison and the §6 upper count all check line by line. The fixes are a sign typo and
scoping/framing: what the "transfer" is, which hypotheses §6 actually uses, and jargon in §0. Triage BARRIER-SCOPED with
STATUS delta none is right: at most a FRONTIER §6 line, merged with SCARCITY's root cause.

## Coverage

* **By hand, line by line:** §1 (all identities, converse, sign cases, example); §2.1 (congruences (4)–(6), sizes, the
  role of `n²`-pigeonholing); §2.2 (every row of the D-table, all Jacobi computations, the floor start); §3 (exhaustiveness
  of (7), the three-group elimination, (8) and the nonzero-largest-digit count); §4 (X, Z and N exactness, the static face,
  the unpaid factor); §5 counting and labels; §6 in full; screens F1–F4 lightly.
* **Checked against sources:** SCARCITY §4 statement of (9), its mark dictionary (labels `t′,(P+4ga²)/t′,(P+4gb²)/t′`) and
  its Limit paragraph; BANK §8's start shape; H4 Lemma 7b's (G0),(G1) as stated there.
* **Not checked:** the proof or provenance of (G0),(G1) or Siegel (I checked only that CROSSPAY §5 applies them with
  admissible parameters: conductor cutoff `U=k³≥D₀`, `x=k^C≥U^{6c}` for large C, exceptional-zero bracket); Linnik
  constants; REMDESC/LIFT/SIGNED dictionaries beyond what SCARCITY §4 quotes; any numerical onset. Emptiness of the old
  faces and uniqueness of the completion at N were not tested numerically on the toy (that needs factoring 170–560 digit
  numbers); they are covered by hand only.

## Replays (independent)

1. **§1 example.** `p=15121,k=131,X=3813,(G,u,v,e)=(1,36,95,3)`, `n=7,m=229,R=−14≡36²,f=75`, triple
   `(3799,767398,400131902)` sums to `4/p` exactly; `36∤3813`. Bonus: N=3799 has exactly one completion (the stated one).
2. **§1 at all small inputs (bounded).** Every prime `p<4000`, `p≡1 (4)`, every `k≡3 (4)<p`, every `n≡3 (4)` up to `8k` with
   `pn≡−1 (k)`, every `Q|gcd(X²,m)` (when that gcd is <5000) with `n|4kQ+1`: 728 instances (280 with `R>0`, 448 with `R<0`). In
   each, R is integral and nonzero, `|R|<k`, `f=k+4QR`, `QR≡−X (k)`, `R>0⇒n<k`, `R<0⇒4Q<n`, `kGa|N`, `4dab=pn+1`, the triple
   is Type I and solves `4/p`, `Q|X²⇔Ga|X`, and the label identity `f(1+4kGb²)=n(p²+4kGc²)` with `n|1+4kGb²`.
3. **Toy version of §2.1–2.2 (algebra only, not the asymptotic sizes).** `n=239`; H the product of 22 primes `≡1 (3)` in
   `(31,400)` prime to `n²−1`; the largest class mod `n²` holds |S|=98 divisors; B=409; A the least admissible prime
   `≡r (n²)`, `r∈[2n,3n)`; W=lcm(1..30). Random unit residues of k at `7≤q≤30` avoid `−1` and the `B²` exclusion; 37 of
   98 values of t survive the A-row exclusions (cf. "retaining exp(Ω(w))"). Then a 170-digit prime k and a 559-digit
   prime p in the stated classes. Checked: `4Q|nk−1` and `n|4kQ+1` for all Q; all A rows agree mod `n²`, so exactly
   4 classes are forbidden at n (the reason for `n²` in the pigeonhole); `f≡3 (8)` and `f,k≢−1` at `3,5,7…29`; the
   D-table **exactly** (`X→ABH³`, `Z→1`, `N→kQ/A` or `kB`); `(n/k)=(−p/k)=(G/k)=1`, `(X/k)=−1`; every Q pays by (1)–(3)
   with a verified triple; every floor start has `0≤e<u<k/2<v`, `k|u+v`, `4nGu²≡1 (k)`; `n∤J`, `4n²+n<k`. The only
   duplicate is Q=`A²s²` occurring in both lists at t=s (harmless).

## Line-by-line findings

### §1 (PROVED, elementary) — correct
* (1): `4QR≡4Gu²≡−p`, so `QR≡−X` and `N=(p+f)/4`; `(k,X)=1` since `4X=p+k`, so `kGa|N` and `D=kQ|N²`. ✓
* Proof of (2)⇒(1): `m≡−1/4≡kQ (n)` gives integral R, `f=(4kQ+1)/n`. ✓ **Sign typo:** mod k, `QR=(kQ−m)/n≡−m/n≡+1/(4n)`,
  and `−X≡−p/4≡+1/(4n)`. The note writes `QR≡−1/(4n)≡−X`; the first congruence has the wrong sign (the conclusion
  `QR≡−X` is right).
* `|R|<k`, `R≠0`; converse (`n≡3 (4)`, `pn≡−1 (k)`, `m=Q(k−nR)`); `R>0⇒nR<k⇒n<k` (because `m>0`, not because `f>k`);
  `R<0⇔4Q<n−1/k`, so at most one Q below `n/4` in the class `−1/(4k) (n)`. ✓
* Payment: `4dab=n(p+f)−4kQ=pn+1` using `nf=4da²+1`; Type I; the p-multiple is always `p(pn+1)/4`. ✓
* **Framing (fix F2).** The transfer is exactly a sub-family of Type I triples: multiplier n with `k|d` (equivalently
  `k|(pn+1)/4`), owner `da²=kQ`, plus the two "funding" conditions `Ga|X` and `Q|N−X`. Its content is a **search recipe**
  (the old factorization of X and m certify `kGa|N` without factoring N), not a new solution class. Relative to a given
  start, *any* ES solution at p is trivially an "exit that changes all labels". So "transfer" and "move" should be read as
  this arithmetic relation, not as an edge of the REMDESC graph. The note half says this ("not shared-label moves"), but
  §0 and §6 do not.

### §2.1 — correct
* Congruences (5) give `4Q|nk−1` (`nk≡5 (8)`, Q odd, `Q|A²H²` or `B²`) and `n|4kQ+1` (all `Q≡B² (n)`, `k≡−1/(4B²)`). ✓
* Exclusions at `7≤q≤Y`: at most 4 forbidden unit classes per t (one for `−1`, one per Q, as `−(n+1)/(4Q)`); at 3 and 5,
  `f≡−(4kQ+1)≢−1` because Q is a unit; `f≡3 (8)`. ✓ The product `∏(1−4/(q−1))≫(log Y)^{−4}` against
  `|S|≥2^{w/2−o(w)}` gives `exp(Ω(w))` retained t. ✓
* Sizes: `log k∈(10000Y,O(Y))`, `log(WH⁴A²B²n)≈3Y+o(Y)<10Y`, `f∈[k^.999,k^1.001]`, `f<k` only for `B²` (`4B²<n`), and
  `f>k` for A rows (`A>n`). `log n≍Y/log Y≍ηL`, `ω(X)≥ω(H)≍ηL`, rows `≤2^w=k^{o(1)}`. ✓

### §2.2 — correct
* D-table, row by row, including the subtle B-valuation in the A rows: `nN=nX+kQ−m` with `v_B(nX)=1`, `v_B(m)≥2`,
  `v_B(kQ)=0`, so N is a B-unit; and `v_k(N)=1` from `nN=(pn+1)/4+kQ`. Z is a unit at HAB because `k²≡n^{−2}≢1`. ✓
* Reciprocity: `(n/k)=(−k/n)=((2B)^{−2}/n)=1`, so `(−p/k)=1`, `(X/k)=(p/k)=−1` (odd index). For G | H:
  `(G/k)=(−k/G)=(−n/G)=(G/n)=1`, the last since `st≡l²` makes G a square mod n. ✓ Floor start as in BANK §8. ✓
* The starts satisfy SCARCITY (9): `p≡1 (8)` (8|W), `k<p^η≤X^.16164`, `G<k^.001≤X^.010`, `e<u<k/2`, richness for small
  c. ✓ (Consistent with SCARCITY's theorem, since no output shares a label with its start; §5.)

### §3 — correct
* (7) is exhaustive for a slot `V<p` with `(h,pV)=1` (both-negative factorizations are impossible); the same holds for the
  residuals `k/(pJ)` and `k/Z`. ✓ `(f,pN)=1` because `gcd(f,N)|p`. ✓
* (8): the three digit groups have distinct digits, so after eliminating `w′` all exponents are nonzero in `{±1,±2}`.
  `zy≤T^{2/3}≤(Pk)^{2/3}≪P/D₀` needs roughly C>8, which holds (`C>600`). One progression class mod zy; ≤`2^{ω(h)+1}`
  roots of the monomial; `Σ1/z≪k^{−.1}+log(Pk)/h`. ✓ The nonzero-largest-digit count at N uses that f and k are fixed in
  the family and `gcd(step,f)≤D₀/k²`. ✓

### §4 — correct
* Size bound before reduction `<k^.6<h`, so congruences to −1 are rational equalities. ✓
* X: `(−1)^{i+j}` and the leftover `n^{∓1}` cannot cancel (n is prime to `4Dzy`). Z: everything positive. N: II needs
  `word=4Q` (2-adic contradiction, N odd); I forces `U=kQ`, which is the funded owner. ✓
* Static face: no-p case `a+b≤2J<k`; p case: `n|J` would need `4B²≡1 (n)` with `1<4B²<n`; otherwise `d<n`,
  `|4da−n|<4n²+n<k`, so `4da=n` with n odd. ✓
* Unpaid factor: u depends only on G (p mod k² is fixed), `u≥√(k/(4nG))≥k^.499`, giving `k^.488>k^.48`; `e>0`. ✓

### §5 — correct as stated (analytic input relative to H4 Lemma 7b, not re-proved)
* The bracket `P−((2P)^β−P^β)/β≥P−P^β`; in the exceptional case `(1−β)log P<C/(3κ_G)`, so the (G1) error
  `≪(1−β)(log P)Pe^{−C/3}` is a small fraction of `P(1−P^{β−1})` for large C; Siegel at conductor `≤k³` with ε=.001.
  Ineffective, and it is labelled so. ✓
* Losses `(P/D₀)k^{−.01+o(1)}` against supply `(P/D₀)k^{−.005}`; `P^{1−2.006/C}≥P^{1−η}`. ✓
* Labels: the mark `4dab=1+pn`, `a+b=nc` (`g=kG` squarefree) has labels `n`, `(1+4kGa²)/n=f` and `(1+4kGb²)/n`. The
  identity `f(1+4kGb²)=n(p²+4kGc²)` holds (proved by hand: the difference is `8dab−2(pn+1)=0`, and replayed). Old labels
  `k`, `≍p/k`, `≤(1+o(1))p²n/k²`, new ones `n<k^.001`, `f∈[k^.999,k^1.001]∌k`, `≥p²k^{−1.001}`: pairwise distinct. ✓
  So "disjoint labels" is correct, and "many transfers" (`exp(cL)` distinct f at the **same** G=1 start, one f below k)
  is correct. Distinct f give distinct triples, since N is the least denominator (`nN>2kQ`). ✓

### §6 (upper count) — correct; scope wording should be sharpened
* `Q≤k²` in both signs (`R>0`: `Q≤m<k²/4`; `R<0`: `Q<k/4`). `F≤P^{1/2+o(1)}` by geometric means. The moduli k and
  `lcm(F,Ga)` are coprime, with product `≤k³F≤P^{.48492+.51}=P^{.99492}`. The Q-sum `Σgcd(F,b)τ(b)/b≤P^{o(1)}`,
  harmonic k-sum, `Σ1/F≤(loglogP+O(1))^h/h!=P^{−c/2+o(1)}`. ✓ (Stirling is used: add it to the label.)
* **What is used.** Only `pn≡−1 (k)` for some `n|4kQ+1`, `Ga|X` and `Q≤k²`. `Q|m`, the root, the start, the sign of R and
  primality of k are **not** used. I checked whether richness alone makes this trivial. It does not. Per fixed k, rich X
  are trivially `P^{1−c/2}`-rare, but over all `k≤P^{.16}` richness alone gives nothing: heuristically every p has a rich
  level when `c<.16`. The saving comes from p mod k being pinned by (Q,n), with up to `k^{2+o(1)}` classes paid for by
  the density `1/(Ga)` of `Ga|X`. This is SCARCITY (11) with an enlarged alphabet. So the proposition is genuine and
  not implied by SCARCITY §4, as claimed.
* Consistency with §2: `P^{1−η}≤P^{1−c/2}` needs `c₀≤2`, fine. The loss is Θ(c) on the constructed range. ✓
* "rich starts giving this exit are confined…" is accurate, given the arithmetic definition of "this exit" (F2).

## Required fixes (by location)

* **F1 (§1 Proof, line 2):** replace `QR≡−1/(4n)≡−X mod k` with `QR≡1/(4n)≡−X mod k`.
* **F2 (§0 Result, and §1 after the Proof):** one sentence saying that the transfer is the Type I sub-family with
  multiplier n, `k|d`, owner `kQ`, `Ga|X` and `Q|N−X`. It is a test computable from level-k data, not a REMDESC graph
  edge, and any ES solution is trivially an all-label exit. So §2/§5 show that **these** outputs share no label, and do
  not refine SCARCITY's Limit ("two or more incidence steps") as a graph statement.
* **F3 (§6, after the Proposition):** list the hypotheses actually used (`pn≡−1 (k)`, `n|4kQ+1`, `Ga|X`, `Q≤k²`). Say that
  `Q|m`, the root, the sign of R and the primality of k are not used, and that the k-uniformity is where the transfer
  hypothesis bites (richness alone over `k≤P^.16` is not rare). Add Stirling to the §6 label.
* **F4 (§0):** "infinitely many dyads" → "infinitely many dyadic ranges `(P,2P]`"; define "hard primes" (1 modulo every
  integer up to `c log p`) where first used; gloss "BANK floor" in §1's Example (the floor-lift start of BANK §8).
* **F5 (§2.1, after (4)):** note that `A²s·s=A²s²` occurs in both lists at t=s (counting unaffected).
* **F6 (§0 Review):** record this review and the analytic caveat: the (G0),(G1) application was checked for parameters
  only, not re-proved.

Optional: in §5, say that the `(1+o(1))` in the old large label uses `v≤X/(Gu)+u`, so the order comparison is fully
explicit.

## Triage

BARRIER-SCOPED (§6) with a positive construction (§2). STATUS delta none (agree). At most one FRONTIER §6 line, merged
with the SCARCITY entry, e.g. "label-disjoint Type I exits from rich failed II starts exist on a `P^{1−η}` family but
are confined to `P^{1−c/2+o(1)}` primes uniformly in `k≤P^.16164` (CROSSPAY §§2,6)". Falsifiers: an F1–F4 hit would need
the transfer to apply at a square or composite p, which the note excludes correctly (prime p is used in (7) and in §6's
`gcd(X,k)=1`).

## Appendix: replay scripts (scratch copies; run with `uv run --offline --no-project python`)

### replay1.py (§1)
```python
# Replay of CROSSPAY §1 algebra: example + exhaustive small-range checks
from fractions import Fraction as Fr
from math import gcd, isqrt
import random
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
def sqfree_split(Q):
    # Q = G a^2, G squarefree
    G=1;a=1;q=2;x=Q
    while q*q<=x:
        e=0
        while x%q==0: x//=q;e+=1
        a*=q**(e//2); G*=q**(e%2); q+=1
    G*=x
    return G,a
# example
p,k=15121,131
X=(p+k)//4; assert X==3813 and isprime(p) and isprime(k)
assert (4*36*36+p)%k==0 and 36*95+131*3==X and 3813%36!=0
n=7; m=(n*k-1)//4; assert m==229 and (p*n+1)%k==0 and (4*k+1)%n==0
R=(k-m)//n; f=(4*k+1)//n; assert R==-14 and (R-36*36)%k==0 and f==75
N=(p+f)//4; d=k; a=1; c=N//(d*a); b=n*c-a
tri=(d*a*c,d*b*c,p*d*a*b); assert tri==(3799,767398,400131902)
assert Fr(1,tri[0])+Fr(1,tri[1])+Fr(1,tri[2])==Fr(4,p)
assert f*(1+4*k*b*b)==n*(p*p+4*k*c*c)
# count completions of N with 4/p-1/N (all y<=z)
def completions(p,V):
    h=4*V-p; M=p*V; out=[]
    # (h y - M)(h z - M)=M^2, d1<=d2
    MM=M*M
    for d1 in range(1,M+1):
        if MM%d1: continue
        d2=MM//d1
        if (M+d1)%h==0 and (M+d2)%h==0: out.append(((M+d1)//h,(M+d2)//h))
    return out
print("example completions of N=3799:",completions(p,N))
# randomized/exhaustive check of §1: all (p,k,n,Q) in a small range
cnt=0;cntpos=0;cntneg=0;conv=0;convfail=0
primes=[q for q in range(5,4000) if isprime(q) and q%4==1]
for p in primes:
    for k in range(3,p,4):
        X=(p+k)//4
        for n in range(3,4*k+4,4):  # n<=4kQ+1 grows; restrict
            if (p*n+1)%k: continue
            m=(n*k-1)//4
            g=gcd(X*X,m)
            # divisors Q of g
            for Q in [q for q in range(1,isqrt(g)*0+g+1) if g%q==0] if g<5000 else []:
                if (4*k*Q+1)%n: continue
                G,a=sqfree_split(Q); assert (X%(G*a)==0)==(X*X%Q==0)
                R=(k-m//Q)//n; assert (k-m//Q)%n==0
                f=(4*k*Q+1)//n; assert f==k+4*Q*R and R!=0 and abs(R)<k and f>0
                assert (Q*R+X)%k==0
                if R>0: assert n<k; cntpos+=1
                else: assert 4*Q<n; cntneg+=1
                N=X+Q*R; assert 4*N==p+f and N%(k*G*a)==0
                d=k*G; c=N//(d*a); b=n*c-a; assert b>0 and 4*d*a*b==p*n+1
                assert Fr(1,d*a*c)+Fr(1,d*b*c)+Fr(1,p*d*a*b)==Fr(4,p)
                assert (d*a*c)%p and (d*b*c)%p
                assert f*(1+4*d*b*b)==n*(p*p+4*d*c*c) and (1+4*d*b*b)%n==0
                cnt+=1
            if n>k*8: break
print("§1 checks passed:",cnt,"(R>0:",cntpos,", R<0:",cntneg,")")
```

### replay2.py (toy §2.1–2.2; as patched: B>400, retained-t selection, P=max(k³,D₀·10⁸))
```python
# Toy-scale replay of CROSSPAY §2.1-2.2 algebra (not the asymptotic sizes).
import random, itertools
from math import gcd, prod
from fractions import Fraction as Fr
random.seed(12345)
def isprime(n):
    if n<2: return False
    for q in (2,3,5,7,11,13,17,19,23,29,31,37,41,43,47):
        if n%q==0: return n==q
    d=n-1;s=0
    while d%2==0: d//=2;s+=1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37,41):
        x=pow(a,d,n)
        if x in (1,n-1): continue
        for _ in range(s-1):
            x=x*x%n
            if x==n-1: break
        else: return False
    return True
def jacobi(a,n):
    a%=n;r=1
    while a:
        while a%2==0:
            a//=2
            if n%8 in (3,5): r=-r
        a,n=n,a
        if a%4==3 and n%4==3: r=-r
        a%=n
    return r if n==1 else 0
def crt(rs):
    x,M=0,1
    for r,m in rs:
        # solve x≡r mod m
        t=((r-x)*pow(M,-1,m))%m; x+=M*t; M*=m
    return x%M,M
def v(q,x):
    e=0
    while x%q==0: x//=q;e+=1
    return e
Yw=30; W=1
for i in range(1,Yw+1): W=W*i//gcd(W,i)
smallq=[q for q in range(7,Yw+1) if isprime(q)]
n=239; assert isprime(n) and n%120==119
Hp=[q for q in range(31,400) if isprime(q) and q%3==1 and (n*n-1)%q][:22]
H=prod(Hp)
# pigeonhole divisors of H mod n^2
cls={}
for mask in range(1<<len(Hp)):
    s=1
    for i,q in enumerate(Hp):
        if mask>>i&1: s*=q
    cls.setdefault(s%(n*n),[]).append(s)
l,S=max(cls.items(),key=lambda kv:len(kv[1]))
print("|S| =",len(S),"class",l)
B=next(b for b in range(401,5000) if isprime(b) and b%3==1 and (n*n-1)%b)
# A ≡ r mod n^2, r in [2n,3n) with r ≡ B/l mod n ; A≡1 mod 3, prime, A>n+1
r0=B*pow(l,-1,n)%n; r=next(x for x in range(2*n,3*n) if x%n==r0)
A=next(x for x in range(r,10**9,n*n) if x%3==1 and isprime(x))
assert A>n+1 and (A*l-B)%n==0
s=S[0]; T=S
Qs=[("B2",B*B,None)]+[("st",A*A*s*t,t) for t in T]+[("tt",A*A*t*t,t) for t in T]
for _,Q,_ in Qs: assert (Q-B*B)%n==0
assert len({Q%(n*n) for nm,Q,_ in Qs if nm!="B2"})==1
# choose k residues at small q avoiding -1 and f≡-1 for all Q (toy: require for all t)
res=[(3,8),(1,9*27),(1,5),((-pow(4*B*B,-1,n))%n,n),(pow(n,-1,H**3*A*A*B*B),H**3*A*A*B*B)]
kq={}
for q in smallq:
    bad={(-1)%q,(-(n+1)*pow(4*B*B,-1,q))%q}
    good=[x for x in range(1,q) if x not in bad]
    kq[q]=random.choice(good); res.append((kq[q],q))
def okt(t):
    return all((4*kq[q]*Q+1+n)%q for q in smallq for Q in (A*A*s*t,A*A*t*t))
T=[t for t in S if okt(t)]
print("retained t:",len(T),"of",len(S))
Qs=[("B2",B*B,None)]+[("st",A*A*s*t,t) for t in T]+[("tt",A*A*t*t,t) for t in T]
k0,Mk=crt(res)
k=next(k0+Mk*j for j in range(1,10**6) if isprime(k0+Mk*j))
print("k digits",len(str(k)))
assert k%8==3 and k%3==1 and k%5==1
for _,Q,_ in Qs:
    assert (n*k-1)%(4*Q)==0 and (4*k*Q+1)%n==0
fs={nm+str(t):(4*k*Q+1)//n for nm,Q,t in Qs}
for nm,Q,t in Qs:
    f=(4*k*Q+1)//n; assert f%8==3 and all((f+1)%q for q in [3,5]+smallq)
assert all((k+1)%q for q in [3,5]+smallq)
# p progression
D0=W*H**4*A*A*B*B*n*k*k
fl=sorted({f%n for f in fs.values()}); 
forbid={(-k)%n,(-pow(k,-1,n))%n}|{(-f)%n for f in fs.values()}
print("forbidden classes at n:",len(forbid))
pn=next(x for x in range(1,n) if x not in forbid)
pr=[(1,W),((-pow(n,-1,k*k))%(k*k),k*k),((-k+4*H**3)%H**4,H**4),((-k+4*A)%(A*A),A*A),((-k+4*B)%(B*B),B*B),(pn,n)]
p0,M=crt(pr); assert M==D0
P=max(k**3,M*10**8)
p=next(x for x in range((P//M+1)*M+p0,2*P,M) if isprime(x))
X=(p+k)//4; Z=(p*k+1)//4; J=(k+1)//4
Dprimes=[2,3,5]+smallq+Hp+[A,B,n,k]
def Dpart(x): return prod(q**v(q,x) for q in Dprimes)
assert Dpart(X)==A*B*H**3 and Dpart(Z)==1
for nm,Q,t in Qs:
    f=(4*k*Q+1)//n; N=(p+f)//4
    want=k*B if nm=="B2" else k*Q//A
    assert Dpart(N)==want,(nm,t)
    # §1 payment
    m=(n*k-1)//4; assert m%Q==0 and (X*X)%Q==0
    G=1;a=1
    for q in Dprimes:
        e=v(q,Q); G*=q**(e%2); a*=q**(e//2)
    assert X%(G*a)==0
    R=(k-m//Q)//n; assert f==k+4*Q*R and (Q*R+X)%k==0
    if G>1 or True:
        assert jacobi(G,k)==1
    d=k*G; c=N//(d*a); b=n*c-a; assert N%(d*a)==0 and 4*d*a*b==p*n+1
    assert Fr(1,d*a*c)+Fr(1,d*b*c)+Fr(1,p*d*a*b)==Fr(4,p)
assert jacobi(n,k)==1 and jacobi(-p,k)==1 and jacobi(X,k)==-1
# starts at G: u, v, e
for nm,Q,t in Qs:
    G=1
    for q in Dprimes:
        G*=q**(v(q,Q)%2)
    # sqrt of -p/(4G) mod k (k prime): use Tonelli via pow if k%4==3
    y=(-p*pow(4*G,-1,k))%k; u=pow(y,(k+1)//4,k); assert u*u%k==y
    u=min(u,k-u); XG=X//G
    j=(XG+u*u)//(k*u); vv=j*k-u; e=(XG-u*vv)//k
    assert (XG-u*vv)%k==0 and 0<=e<u<k/2<vv and (u+vv)%k==0
    assert (4*n*G*u*u)%k==1
# static face: no signed ratio on pJ
print("n|J?",J%n==0, " 4n^2+n<k:",4*n*n+n<k)
# §5 label identities and order
nmQ=Qs[1]; 
print("distinct f:",len(set(fs.values()))==len(fs), " #G distinct among st:",len({s*t//gcd(s,t)**2 for t in T}))
print("ALL TOY §2.2 CHECKS PASSED; p digits",len(str(p)))
from collections import Counter
cQ=Counter(Q for _,Q,_ in Qs); print("dup Q:",[(nm,t==s) for nm,Q,t in Qs if cQ[Q]>1], "s in T:", s in T)
print("len(fs) entries",len(fs),"distinct values",len(set(fs.values())),"distinct Q",len(cQ))
# check label size claims at toy scale: n < k, f vs k, m=(p+4Gu^2)/k and third labels
```
