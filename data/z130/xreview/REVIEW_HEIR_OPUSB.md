# REVIEW_HEIR_OPUSB: independent hostile cross-lab review of z130 HEIR

Reviewer: Claude Opus (side agent z130-rheirb). Author: Astra. Object: `notes/z130/HEIR.md` at `bdaa9c043`. The diff
`17a4f6ec8..bdaa9c043` contains only that note: no lane scripts or data exist to replay. Inputs read at `17a4f6ec8`:
`notes/z129/SIGN.md` §§1–4, `notes/z129/BIT.md` §§1–2, `notes/z129/CHARGE.md` §3. Their own reviews are assumed, as the
task allows. I did not re-audit them.

**Verdict: ACCEPT-WITH-FIXES.** No CLAIMED proof of ES and no major flaw. One required fix: the §1 Theorem's stage-1
count is overstated by a power of p. Everything else is wording. Triage **NULL** (partial descent) and STATUS delta
**none**: I agree with both.

## 1. What is claimed, restated

At fixed large hard p, a CRT tower of progressions `b≡v_i mod M_i` sits inside `(X_i,2X_i)`, for `i≤R≍log₂p/log₃p`.
At every stage-i b and every `s≤S=⌊w²⌋`, put `n=4bs−1`. The F₂ duality test (1) holds iff some Type II lift with
complementary label n exists. When it holds, `≥exp(.5J_i)` stage-(i+1) integers c are exact unrestricted minimum debts,
each with credit bs. At launch, a subset of BIT's Ω survives a rank deletion; on it, (1) collapses to `(n/p)=−1`. The
note proves no favourable sign anywhere and no route to debt 1.

## 2. Line-by-line checks (by hand)

**§3 converse/equivalence: correct.** Take a II lift at n. From `x=Gdv` we get `k≡−p mod 4Gd`, and `nk=p+4Gd²h²`, so
`n≡−1 mod 4Gd`. Hence `G|bs`. Also `(2Gu)²≡−pG`, a unit square because `(G,n)=1` and `p∤n`. Reducing G to its
squarefree kernel gives g. The F₂ duality has rows = primes l|n and columns = primes r|bs. Its annihilators are the
squarefree f|n with `(r/f)=1` for all r, and orthogonality to the `−p` vector is `(−p/f)=1`. This is exactly (1).
Hensel's lemma works at every prime power because n is odd. A side remark: for any u with `n|p+4Gu²` and G|bs, the
condition `G|x` is automatic, since `x=(Fp+Gu²)/n`. So existence really is the bare local test.

**§3 construction: correct.** Write `G=ga²`. Then `v_r(G)≤3≤v_r(b)` for every r|D_i, because D_i³|b. This is the
"cube" remark, and it holds. Integrality: `4Gd²c²≡−16pF²≡−p`. Then `x=FV` with `nV=p+dc²`, `(c,V)|p` gives
`(c,V)=1`, debt is `dc/(dc,dV)=c`, and credit is Gd=F. The squarefree reduction `(g,au)` has gcd `ad(c,aV)=ad`, which
uses `(a,c)=1`. The CHARGE §3 (2) inputs are `R≤F²c²≤p^{.2+o(1)}`, `x/k≈n/4`, `W=c`, `k≥p/n`. These give left sides
`≤p^{.2}` and `≤p^{.7}` against `k≥p^{.95−o(1)}`. Correct.

**§3 Fourier/ET: correct.** I checked each of the following:
* `(m,n)=1` for `m=M_{i+1}` and `m=M_{i+1}r`, because both divide b.
* Each prime of P appears in n to exactly the first power, which gives the factorisation into cosines.
* The unit mean of cos² is `½−1/(2(l−1))`.
* At most `.02J/(30w)=O(J/w)` primes l|P divide `j≤e^{.02J}`.
* The transfer to divisors of D costs at most TV `≤e^{−.08N}`.
* Markov at `e^{−.1J}`: failure probability `e^{−.2J}`, against a union over `e^{.02J}(N+1)` pairs (j,m).
* Erdős–Turán gives discrepancy `O(e^{−.02J})`.
* Main length `X_{i+1}/(Mn)≥e^{−.001J}/(8SM)` with `log M_{i+1}=O(J_i/w²)=o(J_i)`, uniformly in i.
* Exclusion cost `Σ_{r|D}1/r≤N/L⁴⁰`.
* Count `≥2^J e^{−.002J}/2>e^{.5J}`. Distinct roots give distinct c because `c<2X_{i+1}<n`.

The translation-by-v phase claim is also right; see the replay in §3.

**§2 bank: correct.** Two estimates:
* Property 1: `e^{.01N}(.51)^N→0`. The relative GRH error on primes in `(L⁴⁰,2L⁴⁰]` with `log(modulus)=o(L)` is about
  `L^{2−20}`.
* Property 2: by Cauchy–Schwarz per independent draw, `E|(1+ξ(r))/2|≤√((1+o(1))/2)<.72`. Then
  `TV≤½Σ_{ξ≠1}|Eξ(a)|`, and Markov gives `e^{.08N}φ(P)(.72)^N→0`, with `log φ(P)=O(Jw)=o(N)`.

Conditioning on no collisions is harmless, because collisions have probability o(1) while failure is exponentially
small. The parameter arithmetic also holds:
* `J_R≥L^{.8−.24}=L^{.56}`, which uses `w^{6R}≤e^{.24w}`.
* `log M_i≈120J_iw⁴`, coming from D³, plus `60J_iw³`, coming from the P².
* `ΣJ_i·.001≈.001L^.8`, so all `X_i=p^{.05−o(1)}`.
* Gain per step `>e^{.001J_i}/2`.
* (2) is a single CRT class, because all bank primes exceed S and the banks are disjoint.

**§4 launch adaptation: correct.** BIT's pooled lock selection depends on q only, and `(M₁,m)=1` holds because
`m=P₀q` has primes `>L²⁰` that are not in M₁, while q is huge. Under the substitution `b=v₁+M₁z`, the CRT cosine
argument becomes `β_l M₁^{−1}((P₀/l)q)^{−1}`, which is still uniform as q varies. The v₁ term is a phase. The
normalized length is `X/(M₁m)≥e^{−.001J₀}/(32M₁)` with `log M₁=O(L^.8w⁴)=o(J₀)`. The SIGN §4 verification of the
pair `(1,H),(H,b)` does not use `B|b`. All of this holds.

**§4 rank deletion (stressed): correct.** Checks in order:
* Reciprocity gives `(r/n)=1` for r|bs, including r=2 via `n≡7 mod 8`. So `n₀` (the squarefree part of n) is always
  an annihilator.
* `n₀≡3 mod 4` gives `(−p/n₀)=−(n/p)`.
* Take any other annihilator h. Then n/h is also an annihilator, because the Jacobi symbol is multiplicative in its
  denominator. Neither h nor n/h is a square, so `f=min(h,n/h)≤√n`. The squarefree part `f₀` of f exceeds `e^{.01N₁}`
  by property 1, since f₀ is odd, coprime to D₁, and has `(r/f₀)=1`.
* Write `f=et` with `e=(f,P_{1,s})`, which is squarefree because P_{1,s} divides n exactly once. Then t is coprime to
  `M₁P₀`:
  * at `P_{1,u}` with u≠s, a common prime l would give `l|4b(u−s)`, which is impossible since l>S;
  * at P₀, a common prime would divide `1+64ps²`, which is excluded.
* `t≥f₀/e>e^{.009N₁}`, because `e≤P=e^{O(Jw)}`.
* Given e, each of the `⌊Jw⌋` tested r forces `(r/t)=(r/e)`. With t mod 4 fixed, reciprocity turns this into a
  condition on half the units mod r. The period `e^{O(Jw²)}` is less than the dyad length `e^{.009Jw³}`.
* The cost per class is `X/(M₁P₀t)+1`. The +1 is absorbed because `M₁P₀√(8XS)=p^{.03+o(1)}<X`.
* Total: `|Ω|SL2^{J−⌊Jw⌋}`, which is `o(|Ω|/w)`, against the `≫|Ω|/w` arrivals. The count uses only `t|n` and drops
  `e|n`. That is a valid upper bound.

No gap found. The deletion also covers non-squarefree t, because the dyad count is over all integers.

## 3. Independent replays (toy scale; certify identities, not asymptotics)

The scripts are below. Setup: a unique `mktemp -d` directory, `uv run --offline --no-project`, `ulimit -v 2000000`,
one process, each run under 90 s. I used hard primes p (`p mod 840` in the six classes).

| check | instances | failures |
|---|---|---|
| (1) ⇔ brute existence of any II lift at `n=4bs−1` (G\|bs, u<n, level conditions), p∈[10⁷,10⁹], b<60, s≤4 | 600 | 0 |
| `(r/n)=1` for all r\|bs (incl. 2), and `(−p/n₀)=−(n/p)` | 1,820 | 0 |
| §3 construction, all admissible (g,a≤F) and all roots c: integrality, `k≡3 (4)`, `0<k<p`, `x=FV`, `(c,V)=1`, debt c, credit F, reduced debt c | 3,155 | 0 |
| constructed levels with CHARGE (2) checked numerically, brute force over all `G\|x`, `d\|x/G`, `h<c`, T∈{1,p} for a smaller debt (p∈[10¹⁰,10¹¹], c≤4) | 60 | 0 |
| same brute force at constructed levels **failing** (2) (control) | 10 | 0 smaller found |
| CRT cosine identity `|mean e(jz/n)|=∏|cos|` for `z=(c−v)m^{−1}`, squarefree n of 3 primes, j<30 | 5,800 | max err 4·10⁻¹⁴ |

Not checked: the GRH sampling in §2 and BIT, the Erdős–Turán constants, any realized tower (M_i is astronomically
large), the onset, priority, or Lean. Toys cannot reach the asymptotic regime: R≥1 already needs `log log p≳120`.

## 4. Required fixes

1. **§1 Theorem, first bullet: "There are `p^{.05−o(1)}` distinct stage-1 b" is false as proved.** §4 itself gives
   `|Ω|∼X2^{J₀}/(M₁P₀)` with `log P₀=20wJ₀=L/200`, so `P₀=p^{.005+o(1)}` (BIT §1 says this explicitly), and therefore
   `|Ω|=p^{.045+o(1)}`. What is proved is `≫|Ω|/log L=p^{.045+o(1)}`. Replace the count with that.

## 5. Recommended (non-blocking)

2. **§0 Result:** "Legendre signs equivalent to existence…" should read "the Jacobi conditions (1) (products of
   Legendre signs `(−p/l)`), equivalent to…". After launch these are generally several signs, as the Scope already
   says.
3. **§0 / §1:** add a numerics sentence like BIT's ("numerically vacuous"): R≥1 needs `w/log w≥25`, i.e.
   `log log p≳120`.
4. **§3:** say explicitly that the duality is over F₂, with rows = distinct primes of n and columns = distinct primes
   of bs. Also note that `G|x` is automatic once `G|bs`. This makes "equivalent to any II lift" visibly elementary.
5. **§2:** "by the second moment per draw" should read "by Cauchy–Schwarz for each independent draw". The union over
   f is `e^{.01N}(.51)^N`. Worth one clause.
6. **Label:** the list could add Fourier inversion/Markov (trivial). The fixes made after BIT's and SIGN's reviews,
   which HEIR inherits, are recorded as "not re-reviewed" in those notes. HEIR's label inherits that caveat.

## 6. Substance and debate

The lemma is genuine but modest. Its real content is **inheritance**: a CRT-planted progression lets *any* existing
lift at the label be re-aimed, by mixing the square multiplier a over divisors of a bank D, so that it lands with an
exact minimum debt inside the next planted progression. The sign problem is untouched. The equivalence "(1) ⇔ some II
lift" is the classical local criterion. At stages ≥2 the produced c form a sparse, arbitrary set of size
`exp(.5J_i)`, so the launch deletion cannot be repeated there, and (1) may require several independent large-f signs.
§4's Gap paragraph says this honestly. The total gain is `O(L^.8)` in log against debt `p^{.05}`. This is far from
debt 1, and the drops are between selected levels, not a descent of a minimum over levels. NULL is right. I found no
falsifier issue: F1 holds because a unit-square p kills both the split t≡3 (4) and the negative bit, and F2–F4 assert
nothing.

## Appendix: replay scripts (verbatim, run from a `mktemp -d` dir)

### `replay.py`
```python
import random, math, itertools, sys
random.seed(130)
def isprime(n):
    if n<2: return False
    for q in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n%q==0: return n==q
    d=n-1;r=0
    while d%2==0: d//=2;r+=1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        x=pow(a,d,n)
        if x in(1,n-1): continue
        for _ in range(r-1):
            x=x*x%n
            if x==n-1: break
        else: return False
    return True
def fac(n):
    f={};d=2
    while d*d<=n:
        while n%d==0: f[d]=f.get(d,0)+1;n//=d
        d+=1
    if n>1: f[n]=f.get(n,0)+1
    return f
def jac(a,n):
    assert n>0 and n%2
    a%=n;t=1
    while a:
        while a%2==0:
            a//=2
            if n%8 in(3,5): t=-t
        a,n=n,a
        if a%4==3 and n%4==3: t=-t
        a%=n
    return t if n==1 else 0
def sqrtmod_all(A,n):
    return [c for c in range(n) if (c*c-A)%n==0]
HARD=(1,121,169,289,361,529)
def hardprime(lo,hi):
    while True:
        p=random.randrange(lo,hi)
        if p%840 in HARD and isprime(p): return p
def divisors(n):
    ds=[1]
    for q,e in fac(n).items(): ds=[d*q**i for d in ds for i in range(e+1)]
    return ds
def sqfree(n): return all(e==1 for e in fac(n).values())
stats=dict(eq=0,eqfail=0,cons=0,consfail=0,recip=0,recipfail=0,locks=0,lockfail=0,lockineq=0)
# (A) equivalence (1) <=> any II lift with label n ; reciprocity facts
for trial in range(600):
    p=hardprime(10**7,10**9)
    b=random.randrange(2,60); s=random.randrange(1,5); F=b*s; n=4*F-1
    if p%n==0: continue
    nf=fac(n); primes_n=list(nf); rs=list(fac(F))
    # test (1)
    t1=True
    for k in range(1,len(primes_n)+1):
        for sub in itertools.combinations(primes_n,k):
            f=math.prod(sub)
            if all(jac(r,f)==1 for r in rs) and jac(-p%f,f)!=1: t1=False
    # brute lift existence: G|F, u in [1,n) with n | p+4Gu^2 (k auto in range for these sizes)
    ex=False
    for G in divisors(F):
        for u in range(1,n):
            if (p+4*G*u*u)%n==0:
                k=(p+4*G*u*u)//n
                if 0<k<p and k%4==3 and ((p+k)//4)%G==0: ex=True;break
        if ex: break
    # also check lifts with G not dividing F never exist (G up to 4F)
    stats['eq']+=1; stats['eqfail']+= (t1!=ex)
    # reciprocity
    for r in rs:
        stats['recip']+=1; stats['recipfail']+= jac(r,n)!=1
    n0=math.prod(q for q,e in nf.items() if e%2)
    stats['recip']+=1; stats['recipfail']+= jac(-p%n0,n0)!=-jac(n,p)
    # (B) construction identities for every admissible g,a
    if not ex: continue
    for g in divisors(F):
        if not sqfree(g): continue
        if any(jac(-p*g%q,q)!=1 for q in primes_n): continue
        for a in range(1,F+1):
            G=g*a*a
            if F%G: continue
            d=F//G
            for c in sqrtmod_all(-4*p*G%n,n):
                if c<2 or math.gcd(a,c)!=1: continue
                stats['cons']+=1
                u=d*c; num=p+4*G*u*u; ok=num%n==0
                k=num//n; x=(p+k)//4; V=(p+d*c*c)//n
                ok&= k%4==3 and 0<k<p and (p+k)%4==0 and (p+d*c*c)%n==0 and x==F*V
                ok&= math.gcd(c,V)==1 and u//math.gcd(u,x//G)==c and G*math.gcd(u,x//G)==F
                U=a*u; ok&= x%g==0 and U//math.gcd(U,x//g)==c
                stats['consfail']+= not ok
print(stats)
```

### `lock.py`
```python
import random, math, sys
sys.path.insert(0,'.')
exec(open('replay.py').read().split('stats=dict')[0])
random.seed(7)
L=dict(cons=0,ineq=0,brute=0,fail=0,smaller_noineq=0,brute_noineq=0)
tries=0
while L['brute']<60 and tries<4000:
    tries+=1
    p=hardprime(10**10,10**11)
    b=random.randrange(2,8); s=random.randrange(1,3); F=b*s; n=4*F-1
    pn=list(fac(n))
    for g in divisors(F):
        if not sqfree(g) or any(jac(-p*g%q,q)!=1 for q in pn): continue
        for a in (1,2,3):
            G=g*a*a
            if F%G: continue
            d=F//G
            for c in sqrtmod_all(-4*p*G%n,n):
                if c<2 or c>4 or math.gcd(a,c)!=1: continue
                u=d*c; k=(p+4*G*u*u)//n; x=(p+k)//4
                R=G*u*u; W=c
                ineq = 1+16*x*x*W*W/k/k+4*R<k and 64*x*x*R*R*W**4/k/k+4*R*R*W*W<k
                L['cons']+=1; L['ineq']+=ineq
                if not ineq and L['brute_noineq']>=10: continue
                # brute: any lift (T in {1,p}) with debt < c ?
                xs=divisors(x); found=False
                for G2 in xs:
                    for d2 in divisors(x//G2):
                        for h in range(1,c):
                            for T in (1,p):
                                if (T+4*G2*d2*d2*h*h)%k==0: found=True
                if ineq: L['brute']+=1; L['fail']+=found
                else: L['brute_noineq']+=1; L['smaller_noineq']+=found
print(tries,L)
```

### `fourier.py`
```python
import random, math, cmath, itertools
exec(open('replay.py').read().split('stats=dict')[0])
random.seed(3); mx=0; cnt=0
for trial in range(200):
    ls=random.sample([q for q in range(5,80) if isprime(q)],3); n=math.prod(ls)
    # choose A a unit square at each l
    rho={l:random.randrange(1,l) for l in ls}
    A=0
    for l in ls: A=(A+ rho[l]**2 * (n//l)*pow(n//l,-1,l))%n
    roots=sqrtmod_all(A,n); assert len(roots)==8
    m=random.choice([q for q in range(2,200) if math.gcd(q,n)==1]); v=random.randrange(m)
    mi=pow(m,-1,n)
    for j in range(1,30):
        S=sum(cmath.exp(2j*math.pi*j*((c-v)*mi%n)/n) for c in roots)/len(roots)
        B=math.prod(abs(math.cos(2*math.pi*j*(rho[l]*pow(n//l,-1,l)*pow(m,-1,l)%l)/l)) for l in ls)
        mx=max(mx,abs(abs(S)-B)); cnt+=1
print(cnt,mx)
```

