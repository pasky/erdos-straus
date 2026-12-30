# REVIEW — STABLE §§10–12 ("Join") at `6a5185798` (hostile, Opus, reviewer G)

Target: `notes/z133/STABLE.md` at `6a5185798`. The diff `88a5d4474..6a5185798` is +85/−1 lines and touches the note only;
it adds no scripts and no data. **Scope of this review:**
* the new §0 "Join" Result and its label;
* the edited "Cost to payment" sentence at the end of §9;
* §§10–12 in full;
* the parts of §§4, 6, 7 and 9 that §§10–12 reuse.

§§1–3 and §8, the Vinogradov mean value, were not re-reviewed. §§5–7 were reviewed earlier by REVIEW_STABLE_OPUSD.

**Verdict: ACCEPT-WITH-FIXES.**
* I found no proof gap in §§10–12.
* There is no CLAIMED proof of ES, and nothing here implies one.
* All fixes concern **scope and form**:
  * the §0 Join sentence overstates how broad the guard is;
  * it does not state the narrow parameter regime;
  * the label says "those inputs" without listing them;
  * one displayed loss bound omits a term;
  * there are notation clashes;
  * the §§5–7 fixes from review D are still unapplied.

**Triage:** NULL agreed (a pointwise partial transfer with a restricted guard). **STATUS delta:** none, agreed.

## 1. Line-by-line checks of §§10–12 (all pass unless flagged)

**Regime (§10).**
* From (15), `log(1/e_{i+1})=12·log(1/e_i)+log(2·10¹²)`. So for the example `R=⌊log log w/(2log12)⌋`, `a=w^{−.01/12^R}` we get `log(1/e_R)=.01 log w+O(12^R)`, with `12^R≤√log w`. ✓
* (15) also holds there, since `e_{R−1}≥L^{−.005}`. ✓
* `a→0`, because `.01 log w/12^R≥.01√log w`. ✓
* `a_R>.99a≥e_R≥w^{−.1}`. ✓

**Flag (scope).** The condition `e_R≥w^{−.1}` excludes **both** §9 Examples:
* the fixed-R example `a=L^{−.001/12^{R−1}}` has `e_R=L^{−.012+o(1)}`;
* the `R≍log w` example also fails it.

So the join does not reach the `exp(L^{1−c_R})` debts or the `log log log p` length that §0 advertises for §§8–9. In the join regime:
* `R≤(1+o(1))log log w/log 12`, i.e. `≍log log log log p`;
* every debt is at least `p^{a_R}≥exp(L/w^{.1})`;
* the join itself drops the debt only by a factor `≍exp(.002⌈L^{.35}⌉)`.

§0 says only "shorter adaptive length (still growing)". See fix G1.

**§10.1, the shifts.** With `M=8Q²` and `A=−p+4Qt` (t odd, prime to Q), `l≡CA⁻¹ mod M` gives `l≡−C/p mod 4Q`.
* The odd character `(−Q/·)` gives `(−1)(+1)(−1)=+1`. ✓
* `jp+1≡Q(p+4t)/A mod Q²`. So `Q∥jp+1` iff `t≢−p/4 mod Q`, which is the note's `4tj≢1` with `j≡−p⁻¹ mod Q`. ✓
* j is even, so m is odd. ✓ `Qm_j≡1 mod p` gives `χ(m_j)=−1`. ✓
* The l-sieve count is `≫Y/(φ(M)log²Y)`. Per interval of length `Y^σ` the average is `≫Y^σ/(Q²log²Y)≥L^{20−4−.32}≫n=L^{.35}`. ✓
* Pairwise coprimality: a common prime divides `Q(m_j−m_{j′})=2^e(l−l′)p`. It is not 2, p or Q, so it divides `l−l′<Y^σ`, which contradicts the roughness of the m's. ✓
* Since each `m_j` has an odd-valuation prime, every nonempty product of the `−m_j` is a nonsquare. The `2^n−1` nontrivial products of the Kronecker characters are therefore nonprincipal. ✓
* The bank P: the main term `U/2^n` with `U=e^{100n}` dominates the GRH error `√U(nL)²`. ✓ `log P≤101n²=O(L^{.7})=o(e_R L)`. ✓

**§10.2, (19).**
* h has `r≤a_R/ρ≤s₀w^{.1}` prime factors with multiplicity. ✓
* Per box at scale `U≥p^ρ/2`, the TV distance from fair signs is at most `½·2^n·max_{S≠∅}|∑χ_S|/π_box≪2^n√U(nL)²L/U≤exp(−.3ρL)`. This holds because `ρL≥L/(s₀w^{.1})≫n`. ✓ (GRH is needed at conductors `exp(O(nL))=exp(O(L^{1.35}))`; still Dirichlet GRH, but name it, see G3.)
* Treating zeros as failures is a monotone coupling, and the product TV is at most `r·TV`. ✓
* Ideal bound: `(1−2^{−r})^n≤exp(−n2^{−r})=exp(−L^{.35−o(1)})`, since `2^{−r}=L^{−O(w^{−.9})}`. ✓
* Box count: `exp(O(w^{1.1}))`; product of upper endpoints `≤2^{r+1}X/P`. ✓
* This is a genuine upper count over tuples of independent primes; it is not a conditional independence claim. ✓
* Hensel at prime powers is valid, since h is odd and prime to `m_j`. ✓

**§11, congruences.** I re-derived the following with the new M.
* `c≡1 mod 2^eM` gives `1+Qc²≡2^eC mod 2^{e+3}Q³`. Hence `lk≡C mod 8Q²`, so `k≡A mod M`.
* Then `p+k≡4Qt mod 8Q²`. So `x=(p+k)/4` is **odd** and `Q∥x`, i.e. `W=x/Q` is odd and prime to Q. ✓
* `k≡3 mod 8`. ✓
* `4jW=m_j+c²` (from `jp+kj=Qm_j+Qc²`). ✓
* At l, `(m_j+c²)/l` is linear in the lift digit with unit slope `2c₀`, so exactly one class mod `l²` is bad. ✓
* `b|W` holds because `c²≡−m_j mod b` and `(b,4j)=1`. ✓

**Lift.** `k|p+4(x/Q)Q²c²≡p(1+Qc²)`, and `d=(Qc,Q)=Q`, so the credit is x. ✓

**Unpaid.** The identity `4/p=1/x+1/(pjx)+c²/(pGj)` holds with `G=W`. ✓ Since `(c,pj)=1`, payment forces `c²|W`, hence `c²|m_j`. The divisor-bound count `n·exp(O(L/w))` is `≪(X/P)exp(−L^{.34})`, because `a_R L≥L/w^{.1}`. ✓

**Guard (substantive scope point).** Competitors write `x=Fdv` with `dv=x/F`. Since `x=QbV` and `bV` is rough, "all primes of dv at most `exp(γ₁n)`" is **equivalent to** `dv|Q`, i.e. `G∈{x,x/Q}`. Only three shapes exist:
* `(d,v)=(1,1)`: Type II needs `k|1+z²`, which is impossible since `k≡3 mod 4`. Type I is excluded at f.
* `(Q,1)`: proportional `z=c`, the lift itself.
* `(1,Q)`: a root of `z²≡−Q≡c^{−2}`. The proportional root is `z=Qc>c`.

For Type I: `(−pdv/f)=(−1/f)(p/f)(Q/f)^{0/1}=−1`. Each a′ is bounded by `Qj≤Y³`. ✓

Markers in `(Y⁴,2Y⁴]`:
* Since `|a′|,|a′−vj|<Y⁴<s`, the leading and constant coefficients are automatically nonzero mod every marker, so there are in fact **no** bad markers.
* Union bound: `3Y³·(.6)^{100logY}<1`. ✓

Since x is now odd, the `(2Q,2)` tie of §6 disappears, and the minimizer is **unique** within the guard class.

**Consequence of the equivalence.** The guard is a statement about the roots of at most three quadratic congruences mod k. Heuristically it is already expected, since `c/k≈j/(Qc)→0`; the markers make it rigorous. §0's phrase "the least debt among lifts of both types with smooth dv" reads much broader than this. See fix G2.

**Spacing (20).**
* For `c≡root mod b`, `c≡v₀ mod N`, `c∈I⊂(N,b)`, the count equals `#{roots: [(ρ−v₀)/N]_b/b ∈` an interval of length `|I|/(bN)}`. ✓
* CRT splits `y/b mod 1` into prime components. The two sign choices at s differ by `2z_s(N·b/s)^{−1}/s`, which gives exactly the displayed `∏|cos(2πt z_s(NhP/s)⁻¹/s)|`, independent of `v₀` and of the h-root. ✓ (verified numerically below)
* Averaging over full periods of units mod P, with `E|cos|≤(E cos²)^{1/2}=(½−1/(2(s−1)))^{1/2}` since `s∤2tz_s`. The partial period is negligible since `P²2^{n/2}=o(X)`. ✓
* Markov and union bound: the union over `t≤e^{.02n}`, `u≤e^{.002n}`, n shifts and `Y^{2σ}` values of `N₀` is `e^{.022n+o(n)}`. With threshold `θ=e^{−.2n}`, the exceptions number `≤(X/P)e^{−.1246n+o(n)}`. Erdős–Turán then gives `D≪e^{−.02n}+n e^{−.2n}`. ✓ (The note leaves θ implicit; state it.)

**Sieve on W.**
* `ρ(r)≤2`: one class if `r|m_j`. ✓
* The primes of `N₀` (2, Q, l, f, D, markers) are already units. ✓
* Main term: `2^n|I|/(bN₀)=e^{.69n−.002n−o(n)}`.
* Remainder: `≪2^n e^{−.018n}n`, which is negligible. ✓
* Dimension two, with sieving range `e^{γ₁n}` and level `e^{.002n}`. ✓
* Count: `>e^{.5n}`. ✓
* All primes of `N₀` (at most `2Y⁴`) are below `exp(100n)<p^ρ`, so `(N₀u,b)=1`. ✓

**§12.**
* `ρ=e_R/s₀≤η_{R−1}/s=ρ_{R−1}`. ✓
* P is a unit mod `k_{R−1}`. ✓
* The progression length is `X/(Pq)≥p^{e_R}/(2P)≥p^{e_R/2}`. ✓
* Dimension-one sieve at level `p^{e_R/4}`: `≫X/(PK_iL)`. ✓
* Failure charging: `#fail·X/(PK_iL)≪#bad·exp(L^{.04})`, where the preimage bound is §3/§9's (`k_i|1+αgb²`, rough-divisor count, states per k, g-count). After normalizing by `K_i/B_i`, the loss is `B_iL exp(L^{.04})·(bad fraction)`. The **B_i factor of the 85b81ec76 repair is present**, and the P denominators cancel. ✓
* `log B_i≤L^{.12}` and `n_{R−1}≤L^{.11}` give `o(e^{−n_{R−1}})`. This is absorbed by §9's induction `U_i≤e^{−.5n_i}`. ✓
* **Flag:** the display `O(B_iLexp(L^{.04}−L^{.34}))` quotes only (19). The bad set also contains the (20) exceptions at density `e^{−.1n}=e^{−.1L^{.35}}`. That term exceeds `e^{−L^{.34}}` only for `L<10^{100}`, so the bound is true eventually, but the display should carry it. See fix G4.

**Planting and replacement.** Replacing `B_{R−1}|b` with `P|b` at the last stage is harmless. The final debt feeds no later stage, and the §1 lift at `R−1` is valid for any c in the root class, since `d=(gc,g)=g`. ✓

**Edit in §9 "Cost to payment".** The appended sentence ("one last long lift and manufactures the anchor…") is accurate.

## 2. Independent replay (toy scale; the regime is not reachable)

Setup:
* scratch directory `mktemp -d` → `/tmp/rv_stableG_4HZh`;
* run as `uv run --offline --no-project --with sympy python toy.py SEED` under `ulimit -v 3000000` and `timeout 45`;
* seeds 1–14, each about 0.3–0.5 s and 55 MB.

Instance:
* p is a random prime `≡1 mod 840` near `1e55`, and Q is its least nonresidue (11–31, e=1–5);
* four shifts in the class `l≡CA⁻¹ mod 8Q²`, with `m_j` free of primes below 60;
* f is in `(40,320)`;
* P is the product of 3 primes that split `−m_j` for **all** j, and h is a prime where some j splits;
* c ranges over the `2^3` root lifts in the class mod `N₀=2^eM·l²·f`.

Asserted:
* `(−Q/l)=1`, `Q∥jp+1`, `χ(m_j)=−1`;
* `j|1+Qc²`, `k≡3 mod 4`, `k<p`, `k≡A mod M`, `f|k`;
* **x odd, `Q∥x`**, `4jW=m_j+c²`, `b|W`, `l∤W`, `(c,b)=(c,pj)=1`;
* the lift congruence and gcd;
* the unpaid identity, exactly in `Fraction`;
* the **§11 Fourier cos-product identity**, compared with the direct root sum at t=1,2,3,7 (agreement to 1e-9);
* a **brute-force guard**: all roots `z≤c` of `k|v+αdz²` for the three shapes `dv|Q` and both types, using `factorint(k)` with `k≈1e36–1e51` and `ω(k)` from 3 to 8.

Results:
* All 14 seeds pass.
* The only competitor is the lift itself, `(II,Q,1,z=c)`, and it is unique.
* There were no nonproportional competitors, even without markers.
* No instance was paid.

Toy artifacts: k<p failed at smaller p, and the W-sieve hit P's toy-size primes. Both were fixed by enlarging p and skipping primes of b; neither is relevant to the regime.

```python
# Toy replay of STABLE §§10-12 (no size regime); see §2 of this review for what is asserted.
import random, sys, cmath, math
from math import gcd
from sympy import isprime, nextprime, factorint, legendre_symbol as Lg, jacobi_symbol as J
from sympy.ntheory import sqrt_mod
from sympy.ntheory.modular import crt
random.seed(int(sys.argv[1]))
def v2(n):
    c=0
    while n%2==0: n//=2;c+=1
    return c
while True:
    p=840*random.randrange(10**54,10**55)+1
    if isprime(p): break
Q=next(a for a in range(3,1000,2) if isprime(a) and Lg(a,p)==-1)
e=v2(1+Q); M=8*Q*Q; C=(1+Q)//2**e
# t odd, prime to Q, with p+4t !=0 mod Q
t=next(t for t in range(1,4*Q,2) if t%Q and (p+4*t)%Q)
A=-p+4*Q*t; lM=(C*pow(A,-1,M))%M
# list of shifts l in class lM mod M, m_j rough through 'Ys'
Ys=60; shifts=[]
l=lM+M*random.randrange(1,4)
while len(shifts)<4:
    if isprime(l):
        j=2**e*l; m=(j*p+1)
        assert m%Q==0 and m%(Q*Q)
        m//=Q
        if all(m%s for s in range(3,Ys,2)): shifts.append((l,j,m))
    l+=M
for (l,j,m) in shifts:
    assert J(-Q,l)==1 and Lg(m%p,p)==-1 and m%2==1
for a in range(len(shifts)):
    for b_ in range(a):
        g=gcd(shifts[a][2],shifts[b_][2]); assert g==1 or all(r for r in factorint(g) if 2**e*abs(shifts[a][0]-shifts[b_][0])%r==0)
# f
f=nextprime(40)
while not (f%8==1 and Lg(Q%f,f)==1 and Lg(p%f,f)==-1 and all(f!=s[0] for s in shifts)): f=nextprime(f)
# bank P: n primes splitting -m_j for all j (toy: n=3), and h: a prime where some j splits
n=3; Ps=[]; s=nextprime(20)
while len(Ps)<n:
    if all(Lg((-mm)%s,s)==1 for (_,_,mm) in shifts) and s not in (f,Q): Ps.append(s)
    s=nextprime(s)
P=math.prod(Ps)
h=nextprime(200+random.randrange(300))
while True:
    js=[i for i,(l,j,m) in enumerate(shifts) if Lg((-m)%h,h)==1]
    if js: break
    h=nextprime(h)
b=P*h; l,j,m=shifts[js[0]]
assert gcd(b,4*j)==1
# class at l mod l^2 with l not dividing W; class at f
cl=sqrt_mod((-pow(Q,-1,l))%l,l)
cl2=next(cl+l*y for y in range(l) if ((m+(cl+l*y)**2)//l)%l and (m+(cl+l*y)**2)%l==0)
cf=sqrt_mod((-pow(Q,-1,f))%f,f)
N0mods=[2**e*M,l*l,f]; N0res=[1,cl2,cf]
v0,N0=crt(N0mods,N0res); v0=int(v0); N0=int(N0)
# roots of -m mod b: 2^n sign choices at P, one root at h
zh=sqrt_mod((-m)%h,h); zs=[sqrt_mod((-m)%s,s) for s in Ps]
roots=[]
for signs in range(2**n):
    res=[zh]+[(zs[i] if (signs>>i)&1 else s-zs[i]) for i,s in enumerate(Ps)]
    r_,_=crt([h]+Ps,res); roots.append(int(r_))
assert len(set(roots))==2**n and all((m+r*r)%b==0 for r in roots)
# Fourier identity check of §11 at several t
for tt in (1,2,3,7):
    ys=[((r-v0)*pow(N0,-1,b))%b for r in roots]
    S=abs(sum(cmath.exp(2j*math.pi*tt*y/b) for y in ys))/2**n
    prod=1.0
    for i,s in enumerate(Ps):
        inv=pow(N0*h*(P//s),-1,s)
        prod*=abs(math.cos(2*math.pi*tt*zs[i]*inv/s))
    assert abs(S-prod)<1e-9,(S,prod)
# pick c: least c in CRT(root mod b, v0 mod N0) with W free of small primes (toy sieve to 50)
cands=sorted(int(crt([b,N0],[r,v0])[0]) for r in roots)
done=0
for base in cands:
  for kk in range(0,200):
    c=base+kk*b*N0
    assert c%2==1 and (1+Q*c*c)%j==0
    k=(1+Q*c*c)//j
    assert k%4==3 and k%f==0, (k%4,k%f); assert 0<k<p, (len(str(k)),len(str(p)))
    assert (k-A)%M==0
    x=(p+k)//4; assert (p+k)%4==0
    assert x%Q==0 and (x//Q)%Q and (x//Q)%2==1
    W=x//Q; assert 4*j*W==m+c*c and W%b==0 and W%l and gcd(c,b)==1 and gcd(c,p*j)==1
    if any(W%r==0 for r in range(3,50,2) if b%r): continue
    done=1; break
  if done: break
assert done
V=W//b
# lift: Type II, G=x/Q, u=Qc
G=x//Q; u=Q*c
assert (p+4*G*u*u)%k==0 and gcd(u,x//G)==Q
# unpaid identity 4/p = 1/x + 1/(pjx) + c^2/(pGj)
from fractions import Fraction as Fr
assert Fr(4,p)==Fr(1,x)+Fr(1,p*j*x)+Fr(c*c,p*G*j)
paid=(p*G*j)%(c*c)==0
# guard brute force: shapes dv|Q, both types, roots z<=c with gcd(z,v)=1
fk=factorint(k); comp=[]
for d,v in ((1,1),(Q,1),(1,Q)):
    for alpha,name in ((1,'II'),(p,'I')):
        tgt=(-v*pow(alpha*d,-1,k))%k
        rts=sqrt_mod(tgt,k,all_roots=True) or []
        for z in rts:
            if 1<=z<=c and gcd(z,v)==1: comp.append((name,d,v,z==c,(v+alpha*d*z*z)//k==v*j))
print(f"Q={Q} e={e} l={l} f={f} P={Ps} h={h} c~1e{len(str(c))-1} k~1e{len(str(k))-1} omega(k)={len(fk)} paid={paid} competitors={comp}")
assert all(nm=='II' for nm,*_ in comp) and all(eq for _,_,_,eq,_ in comp)
print("OK")
```

## 3. Required fixes (by location)

* **G1 — §0 Join, and §10 first paragraph (regime).** State the regime explicitly:
  * `e_R≥w^{−.1}`, hence `R≤(1+o(1))log log w/log 12` (`≍log⁽⁴⁾p`);
  * all debts are `≥p^{w^{−.1}}`;
  * the join's drop is only a factor `≍exp(.002⌈L^{.35}⌉)`.

  Add that the join does **not** apply to either §9 Example: neither the `exp(L^{1−c_R})` debts nor the `log log log p` length.
* **G2 — §0 Join, and the §10 bullet "In fact c is the minimum…" (guard scope).** Replace "least debt among lifts of both types with smooth dv" with the exact class: "least among the lifts with `G∈{x,x/Q}`, equivalently `dv|Q`, the three shapes `(d,v)=(1,1),(Q,1),(1,Q)`. Here 'smooth' means primes `≤exp(γ₁⌈L^{.35}⌉)=p^{o(1)}`, which is equivalent because bV is rough." Add that the minimizer is unique there, because x is odd and the `(2Q,2)` tie of §6 is absent. Keep "not an unrestricted minimum", which is already present.
* **G3 — §0 Join label.** "Relative to those inputs" must list them:
  * Dirichlet GRH, including characters of conductor `exp(O(L^{1.35}))` in §10.2 and the bank P in §10.1, besides Q, f, l;
  * the lower fundamental lemma in dimensions **one and two** (§§11–12), plus §9's dimension three;
  * Erdős–Turán (§11);
  * PNT, Mertens, reciprocity, CRT, Hensel;
  * the §8 Vinogradov argument (inherited);
  * the divisor bound.

  Add "no effective onset; numerically vacuous".
* **G4 — §12, loss display.** Write `O(B_iL e^{L^{.04}}(e^{−L^{.34}}+e^{−.1n}))`, or note that `.1n>L^{.34}` eventually. In §11, state the Markov threshold, e.g. `θ=e^{−.2n}`.
* **G5 — notation, §§10–11.**
  * `a′` denotes both the requested class mod D (§10 bullet) and `(v+dz²)/k` (§11, (14)). Rename the class.
  * `t` denotes both the unit in `A=−p+4Qt` and the Fourier frequency.
  * `r` denotes the number of prime positions (§10.2), the sieve prime (§11) and the root in (8).
  * `W` now means `x/Q`, while in §§5–7 it means `x/B`; say so.
  * `N` is redefined as `N₀u`; `v₀` sits next to the uncredited v.
* **G6 — carry-over (§§5–7), from REVIEW_STABLE_OPUSD F1–F5, still unapplied at 6a5185798.**
  * Line 139 still gives only `(Q/q)=−1` (D-F4).
  * Line 166, "These are reduced classes", still fails for one orientation of s (D-F3).
  * D-F5 (Type I with `f|z`) and the D-F1/F2 label and quantifier fixes are also still unapplied.
* **G7 — §0 Review line.** It still reads "none"; update it.
* **Optional.** Add the toy replay above to `scripts/`. The diff has no script or data.

## 4. Coverage and what was not checked

**Checked by hand:**
* every displayed formula and deduction of §§10–12;
* the §0 Join paragraph against them;
* the reused pieces: the §4 recursion and its B_i factor, the §9 uniformity constants (`ρ_i`, `n_i`, `B_i`, preimage cost), and the §§6–7 guard/marker algebra adapted to `dv|Q`;
* the example parameters of §10.

**Replayed:** the toy algebra, the guard, and the Fourier identity (§2 above).

**Not checked:**
* §§1–3 and §8 (the mean value, the Taylor separation);
* the explicit constants of the fundamental lemmas and of GRH beyond orders of magnitude;
* the content of FORCE, CHARGE, SEAM and DILATE beyond the uses cited;
* priority;
* any regime-scale computation, which is impossible.

**Falsifier stress, none triggered:**
* a smooth-dv competitor below c: none, and the class is provably only three shapes;
* concentration of bad h on actual progressions: handled by the §12 charging, not by a typicality assumption;
* character dependence among the shifts: excluded by pairwise coprimality and activation;
* the Fourier bound depending on the class or root: it does not;
* the B_i fee lost again at the last stage: it is present.
