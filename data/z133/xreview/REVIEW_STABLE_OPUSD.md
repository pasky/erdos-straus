# REVIEW — STABLE §§5–7 at `0a59f1d55` (hostile, Opus, reviewer D)

Target: `notes/z133/STABLE.md` at `0a59f1d55` (diff `85b81ec76..0a59f1d55`: +82 lines, note only; **no scripts or data in the diff**). Scope of this review: the new §0 "Result (§§5–7, separate)" + label, and §§5–7 (boundary activation, guard on smooth `dv`, numerical claims). §§1–4 not re-reviewed.

**Verdict: ACCEPT-WITH-FIXES.** No proof gap found in the §§5–7 deductions. No CLAIMED proof of ES; nothing here implies one. The fixes concern the label, the quantifiers in the §0 Result, one non-reduced-class slip in the optional transfer, and notation. Triage **NULL** (pointwise partial transfer with a restricted guard) agreed. STATUS delta: none, agreed.

## 1. Line-by-line hand checks (all pass unless flagged)

**(8).** `q≡−p mod 4Q` ⇒ `q≡3 mod 4`, `Q|x_q`. By reciprocity `(Q/q)=(−q/Q)=(p/Q)=(Q/p)=−1`, hence `(−Q/q)=+1`, so the root r exists. The note writes only `(Q/q)=−1`. The step `q≡3 mod 4 ⇒ (−1/q)=−1` is left implicit (fix F4). Orientation: if both `±r` gave `A_q≡0`, then `8Br≡0`, impossible. ✓

**(12) and the shift (9).** `A=−p+4Bt` is a unit mod `M=2^{e+3}Q²`. `lA≡C` gives `jp+1≡−Q+4Btj mod Q²`, with `j mod Q≡2^eC/(−p)` independent of t. So at most one unit `t mod Q` is excluded, and `Q≥11` since p is a square mod 840. Hence `Q∥jp+1`. `(−Q/l)=χ(−1)χ(C)χ(p)^{-1}=(−1)(+1)(−1)=+1`. The value at C holds as a Jacobi symbol because `−Q≡1 mod C`, and it also holds for `C=1`. At q, `jp+1≡4Br/A_q≢0`. Since j is even, m is odd. `Qm≡1 mod p` ⇒ `χ(m)=χ(Q)=−1`. Sieve: `s|m` ⇔ l lies in the one unit class `−(2^e p)^{−1} mod s`. This is a dimension-one sieve on primes in a reduced class mod `Mq≤Y^{.02}`, at level `Y^{.1}`. The GRH error is `Y^{.6}L^{O(1)}` against the main term `Y^{.98}/log Y`. ✓ "Active" matches FORCE §1 (a divisor with χ negative). ✓

**(13) and (10).** `c≡1 mod 2^eM ⇒ c≡1 mod 2^{2e+3}`, so `1+Qc²≡1+Q mod 2^{2e+4}`. Hence `ν₂(1+Qc²)=e` exactly, `j|1+Qc²`, k is odd, and `lk≡C mod M`, i.e. `k≡A`. Then `p+k≡4Bt mod M` gives `ν₂=e+2` and `ν_Q=1`, so `W` is a unit at 2 and Q and `k≡3 mod 4`. `c≡0 mod q` gives `jk≡1`, hence `k≡A_q` and `W≡r`. I re-derived the identity `4·2^e jW=m+c²` from `pj+kj=Qm+Qc²`. W is a unit at f (`f|k`, `f∤p`), at the D-primes (from `(m+a²,D)=1` and `D<l`) and at the s-primes (by the exclusion). At l, W is linear in the progression index with slope `2c₀(P/l)/(4·2^{2e})`, a unit, so its density is 1/l and `l≤k^γ` is sieved correctly. ✓

**(11).** Level q: `G=x_q/Q`, `u=QW`, `p+4Gu²≡pQ(…)` gives `q|p(1+QW²)`, and the gcd is `(QW,Q)=Q`. Level k: the same with c. The unpaid identity `4/p=1/x+1/(pjx)+c²/(pGj)` was re-derived. For the first row: `(W,p)=1` and `(W,j_q)=1` (trivial), so a unit last term would force `W²|G<x_q<W²`. ✓

**Guard (14).** Multiplying the lift congruence by v and using `4x≡p mod k` gives `k|v+αdz²` ✓. With W rough, smooth `dv` gives `dv|B` ✓. Type I: `−pdv` is a nonsquare mod f. The case `f|z` would force `f|v|B`, which is impossible (not stated; fix F5). Type II: `a′≤jB(1+c²)/(1+Qc²)≤jB≤Y³` ✓, and (14) re-derived ✓. Proportional case: `ν₂(d)≤ν₂(v)`, so `d≤vQ` and `z≥c` ✓. **Ties exist:** `(d,v)=(2Q,2)` with `z=c` whenever `e≥2`. It is a legitimate lift: credit x/2, `d=(2Qc,4Q)=2Q` since c is odd. So "least" holds, but not uniquely (fix F2).

**§7 tests.** Nonproportional triples (at most `4(e+1)²Y³<Y⁴` of them) have `|a′Q(a′−vj)jd|≤Y^{10}`. This gives at most `5u₀/log u₀=o(u₀)` bad s in `(u₀²,2u₀²]`. The quadratic character sum `∑_c((A₁c²+A₀)/s)=−(A₁/s)` holds. Square-or-zero count ≤ `(s+3)/2` among ≥ `s−2` allowed values, so the per-test probability is ≤ .6 for s ≥ 27. The union bound `Y⁴·0.6^{100u₀(1−o(1))}=e^{4u₀−51u₀(1−o(1))}<1` holds ✓. s avoids 2, Q and l, so `jd` is invertible. The supply of s works (`π(2u₀²)−π(u₀²)≫u₀²/log u₀`). The tests depend only on `c mod s`, so the final c inherits them ✓.

**§7 sieve.** `P≤exp(~200u₀log u₀+O(u₀))<Z^{.1}` ✓. The dimension-two fundamental lemma applies with `ρ(s)≤2<s` (s=2 handled), remainder `∑_{d≤Z^{.2}}2^{ω(d)}≪Z^{.2}log Z` against main `Z^{.9}/log²Z` ✓. `γ=τ/3` and `k≤Z³` ✓. Removing `r′|c` for `r′|m` costs `O(L(Z/(PY^σ)+1))`, which is negligible ✓. `(c,pxj)=1` ✓.

**Numerics.** `√k<c<k^{.51}` holds since `c^{.04}≥e^{390u₀log u₀}≫Y` ✓. `log k≍u₀log u₀≪w log w` holds for `Y=L^{O(1)}` ✓. `k<p` needs `3·10⁴u₀log u₀<L`, which holds for `log Y≤L^{.8}` ✓. `C₀≥30000` is consistent with `q∈(L^{60},2L^{60}]≤Y^{.005}` (which needs `C₀≥12000`) ✓. `Y^σ≥L^{20}` follows from `C₀≥20/σ` ✓. f: the GRH error is `O(L⁶)` against `L⁸/8`, using characters of conductor ≤ `8Qp` ✓.

**Optional transfer.** `W₀=(p+q)/(2B)` is an integer because `4Q|2B` (e ≥ 1). `W₀≡s mod q₀` ✓, `W₀|x_q=2^{e−1}QW₀` ✓, and `W₀/W≈2` ✓. **Slip:** "These are reduced classes" is false for one orientation of s. If `2Bs≡p mod q₀`, which happens when `q₀|4B²+Qp²`, the class of q mod q₀ is 0. Choose the other root (fix F3).

## 2. Independent replay (toy scale, regime not reachable)

Script below, run as `uv run --offline --no-project --with sympy python toy.py SEED` under `ulimit -v 3000000`, `timeout 45`, in `mktemp -d` (`/tmp/rv_stable_cmqJ`). Seeds 1–12, each about 0.3 s and 52 MB.

Setup: p is a random prime `≡1 mod 840` near 1e45, Q its least nonresidue (11, 13 or 19; e = 1 or 2), q near 300, f near 600, and l in class (12) with m free of primes < 200. c is the first element of the (13) progression with W free of primes < 300 and `(c,xj)=1`.

Asserted at every step:
* the claims of §6 and §7: `(−Q/l)=1`, `Q∥jp+1`, `χ(m)=−1`, j divides `1+Qc²`, `k≡3 mod 4`, `k<p`, `k≡A mod M`, `k≡A_q mod q`, `f|k`, `(W,B)=1`, `W≡r mod q`, and the W identity;
* both lift congruences and gcds of (11).

**Exhaustive guard check:** for every `dv|B` and both types, every root `z≤c` of `k|v+αdz²` with `(z,v)=1` was found via `factorint(k)` and `sqrt_mod`. In all 12 instances:
* there were no Type I competitors;
* every Type II competitor had `z=c`, i.e. was proportional: `(Q,1)`, plus `(2Q,2)` when e = 2, a tie;
* there was no nonproportional competitor, **even without** the §7 tests, consistent with the heuristic that a root below c is rare.

The replay therefore confirms the algebra. It does not test whether the s-tests are necessary.

The character-sum identity was also checked for s in {101, 103, 107, 109} and A₀, A₁ in 1..5.

```python
# Toy replay of STABLE §§5-7 algebra (no size regime): congruence bookkeeping + brute-force guard.
import random, sys
from math import gcd
from sympy import isprime, nextprime, factorint, legendre_symbol as L, jacobi_symbol as J
from sympy.ntheory import sqrt_mod
from sympy.ntheory.modular import crt
random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 1)
def v2(n):
    c=0
    while n%2==0: n//=2;c+=1
    return c
# p prime ≡1 mod 840, ~1e45
while True:
    p=840*random.randrange(10**42,10**43)+1
    if isprime(p): break
Q=next(a for a in range(2,1000) if isprime(a) and L(a,p)==-1)
e=v2(1+Q); B=2**e*Q; M=4*B*2*Q; C=(1+Q)//2**e
# q
q=nextprime(random.randrange(200,400))
while (q+p)%(4*Q): q=nextprime(q)
r=sqrt_mod((-pow(Q,-1,q))%q,q)
assert r is not None
Aq=(-p+4*B*r)%q
if Aq==0: r=q-r; Aq=(-p+4*B*r)%q
assert Aq and (1+Q*r*r)%q==0
# t, A, l
lQ=None
for t in range(1,2*Q):
    if gcd(t,2*Q)!=1: continue
    A=-p+4*B*t
    lM=(C*pow(A,-1,M))%M
    j_modQ=(2**e*lM)%Q
    if (4*(B//Q)*t*j_modQ-1)%Q: break
lq=(pow(Aq,-1,q)*pow(2**e,-1,q))%q
l0,mod=crt([M,q],[lM,lq]); l0=int(l0); mod=int(mod)
l=l0+mod*random.randrange(5,50)
while True:
    if isprime(l):
        j=2**e*l; m=(j*p+1)
        if m%Q==0 and m%(Q*Q):
            m//=Q
            if all(m%s for s in range(3,200,2)): break
    l+=mod
assert J(-Q,l)==1, "(-Q/l)"
assert L(m%p,p)==-1, "chi(m)"
# f
f=nextprime(random.randrange(400,800))
while not (f%8==1 and L(Q%f,f)==1 and L(p%f,f)==-1 and f not in (q,l)): f=nextprime(f)
# c classes
cl=sqrt_mod((-pow(Q,-1,l))%l,l); cf=sqrt_mod((-pow(Q,-1,f))%f,f)
c0,P=crt([2**e*M,q,l,f],[1,0,cl,cf]); c0=int(c0);P=int(P)
assert v2(P)>0
cnt=0
for n in range(1,5000):
    c=c0+P*n
    k=(1+Q*c*c)//j
    assert (1+Q*c*c)%j==0 and k%4==3 and 0<k<p
    assert (k-A)%M==0 and (k-Aq)%q==0 and k%f==0
    assert (p+k)%(4*B)==0
    x=(p+k)//4; W=x//B
    assert gcd(W,B)==1 and (W-r)%q==0 and W*4*2**e*j==m+c*c
    if any(W%s==0 for s in range(3,300,2)): continue
    if gcd(c,x*j)!=1: continue
    break
else: raise SystemExit("no c")
print(f"p~1e{len(str(p))-1} Q={Q} e={e} q={q} l={l} f={f} c={c} k={k} j={j}")
# Check level-q lift: II, G=x_q/Q, u=Q W
xq=(p+q)//4; G=xq//Q; u=Q*W
assert (p+4*G*u*u)%q==0 and gcd(u,xq//G)==Q
# level-k lift
G=x//Q;u=Q*c
assert (p+4*G*u*u)%k==0 and gcd(u,x//G)==Q
# brute force guard: all d,v with dv|B, both types, z<=c, gcd(z,v)=1
fk=factorint(k)
divs=[2**a*Q**b for a in range(e+1) for b in range(2)]
found=[]
for d in divs:
  for v in divs:
    if B%(d*v): continue
    for alpha,name in ((1,'II'),(p,'I')):
      target=(-v*pow(alpha*d,-1,k))%k
      roots=sqrt_mod(target,k,all_roots=True) if True else []
      for z in roots or []:
        if 1<=z<=c and gcd(z,v)==1:
          a=(v+alpha*d*z*z)//k
          found.append((name,d,v,z,a,a==v*j))
print("competitors z<=c:",[(n,d,v,z==c,a,prop) for n,d,v,z,a,prop in found][:20], len(found))
assert all(n=='II' for n,*_ in found)
assert all((not prop) or z>=c for n,d,v,z,a,prop in found)
# char sum identity
for s in (101,103,107,109):
  for A1 in range(1,6):
    for A0 in range(1,6):
      assert sum(L((A1*c*c+A0)%s,s) if (A1*c*c+A0)%s else 0 for c in range(s))==-L(A1,s)
print("OK")
```

## 3. Required fixes (by location)

* **F1 — §0, label of §§5–7.** Name the inputs explicitly instead of "the same … inputs":
  * Dirichlet GRH: for `Q≪L²` (essential, since Burgess-size Q would break `M≤Y^{.02}`), for the existence of q, f and q₀, and for the primes l at level `Y^{.1}`;
  * PNT and Mertens;
  * the lower fundamental lemma in dimensions **one and two** (the first label says only "three").

  Add "no effective onset; numerically vacuous". `k<p` together with `Y≥L^{30000}` already needs `log p≳10^{11}`.
* **F2 — §0, Result of §§5–7.** Quantify each claim:
  * "no small primes on the negative complementary divisor" means none `≤Y^σ`. That is `≥L^{20}` but only `k^{o(1)}`, far below the `k^γ` roughness of W.
  * The prescribed classes are modulo `D≤Y^σ=c^{o(1)}`.
  * Add "**not an unrestricted minimum at k**" to the Result. It is currently only in the §5 Guard paragraph.
  * Add that the least debt is not unique: `(d,v)=(2Q,2)` ties when `4|1+Q`.
* **F3 — §5, optional transfer.** Pick the root s with `−p+2Bs≢0 mod q₀`, which is always possible since `4Bs≢0`. Otherwise "reduced classes" fails.
* **F4 — §5, after (8).** Write `(−Q/q)=(−1/q)(Q/q)=(−1)(−1)=+1`, not just `(Q/q)=−1`.
* **F5 — §6, Type I.** Add the one line: `f|z ⇒ f|v|B`, which is impossible.
* **F6 — notation (§§5–7).** s is used three times: the root mod q₀, a generic sieve prime in §6, and the auxiliary test primes in §7. Rename two of them. Also note the local reuse of P, N and C beside the global P, N (it is already declared local; acceptable).
* **F7 — §0 Review line.** Update it after the reviews.
* **Optional:** add a toy replay script, e.g. the one above, to `scripts/`. The diff carries no data or script for §§5–7.

## 4. Coverage and what was not checked

**Checked:**
* every displayed formula and deduction of §§5–7, by hand;
* the §0 second Result and label, against §§5–7;
* the FORCE §1 definition of "active";
* the toy replay above.

**Not checked:**
* the regime itself, which is numerically unreachable;
* the constants of the fundamental lemma and the uniformity of the GRH error, beyond orders of magnitude;
* §§1–4 of STABLE, and the first Result/label;
* the content of DILATE, SMOOTH, SEAM and CHARGE beyond the references used here;
* the "Boundary" sentence on payment classes (no claim is made there; it is an honest disclaimer);
* any priority question.

**Falsifier stress:** none triggered. The natural falsifier would be a smooth-`dv` competitor with `z<c` surviving after the tests. The exhaustive toy search found none, even before the tests.
