# Hostile cross-lab review F of z128 REMAINDER §5 (and §0 Extension) at `0dc963882`

Reviewer: Claude Opus (side agent `z128-rremainderf`). Author lane: Astra. Scope: the diff `d4f97ec32..0dc963882`, which adds only the §0 "Extension" paragraph and §5 (§§5.1–5.3) of `notes/z128/REMAINDER.md`. No scripts or data changed in that range. §§1–4 were reviewed at `d4f97ec32` by reviews A–C (`06924312b`, `f4548c9ec`, `58e608ddd`). Here I re-read them only where §5 uses them (the size bounds for (1) in the Application).

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in §5. The Theorem (6)–(7), the identities of §5.2 and the coprimality and nonminimal-lift construction of §5.3 hold as stated, relative to the listed inputs. This is at careful-sketch level for the analytic count in §5.1, and line by line for the rest. The fixes concern **scope and framing**. The main one: the "Application" and the §0 wording ("moves entire `kGu` prices", "the donor's price is paid") invite a descent reading that the mathematics does not support. The proved cost threshold is always **above** the donor's own cost, so the transfer can never certify a strict drop from its donor (§2.1 below). **No CLAIMED proof of ES and no major flaw.** No alert sent. Triage: §5 is NULL/DATA for promotion (WAVES line only). I agree with "No additional STATUS delta".

## 1. What was checked by hand

**Type I conventions.** These are from REMDESC §1, with `(P,c)=(1,p)`: `4G(uv+te)=1+pt`, `L_w=(1+4Gw²)/t=4G(jw+e)−p`. With `G=q` and `x′=(p+K)/4=q(ju+e)`, the identity `x′=qA·C` is exactly (6). ✓

**Necessity of the nonresidue.** For `K≡−p mod 4Q` with `p≡1 (8)`, reciprocity gives `(q/K)=(K/q)(−1)^{(q−1)/2}`, and `(K/q)=(−p/q)=−(−1/q)`. Hence `(q/K)=−1` and `(−q/K)=+1`. So split-supported K in the class are consistent exactly when `(q/p)=−1`. ✓

**§5.1, class supply.** Let m be an odd diagonal entry with `(−q/m)=1`. Then `(m/q)=(−1/m)(−1)^{(q−1)(m−1)/4}`, which is `−(−1/q)=(−p/q)` for `m≡3 (4)`, and also for `m≡1 (4)` when `q≡3 (4)`. So all classes work for `q≡3 (4)`, and the `m≡3 (4)` genus works for `q≡1 (4)`. This is as claimed, and as in REMDESC §17 and LIULIFT §10.1. Discarding the minima `<q^{1/2−ξ}` costs `q^{1/2−ξ+o(1)}` against `h≥q^{1/2−o(1)}` (Siegel), and this leaves `‖M‖≤q^{1/2+ξ}`. ✓

**The affine algebra.** `M·adj M=qI` gives `F(w+Bz)=F(w)+q(2wᵀz+zᵀBz)`, which proves the stated `H` and `K=q(z+θ₀)ᵀB(z+θ₀)`. With `w=Bθ₀`, w lies outside `B·Z²` mod q because `F(Bz₀)≡0 (q)`. The size check `L=A^{3/4}Q^{η/2+o(1)}` holds. The condition `H≡0 mod 4A` is equivalent to `K≡−p mod 4Q`, including the powers of 2 and q in A. This is the genuine extension over LIULIFT, which needed odd A prime to q. ✓

**The local sets V and the bound (9).**
* **Odd `l∤q`.** Completing the square leaves the unit target `−p/q`. ✓
* **`2^j`.** B is invertible, so V is the set `F(v)≡−p mod 2^j`. A primitive form of discriminant `−4q` has an odd diagonal entry, so it diagonalizes over Z₂ with odd m,n. "Represents 3 mod 4" forces one entry to be `≡3 (4)`, and then 7 mod 8 is represented and lifts. ✓
* **`q^j`.** B has rank one mod q, `H_y` is a unit, and `y(x)` is a Z_q-analytic function with a unit second derivative mod q. The stationary-phase sketch (no stationary class if `q|s`, exactly one otherwise, square-root cancellation, `q^i` copies for imprimitive frequencies) is standard and correct. ✓

**Sieve bookkeeping.** For a nonzero frequency divisible by f, the normalized box mass is `≪log²(1+L/N)/f`, and the sum `Σ_{f|N}f^{1/2}·f^{−1}` is `N^{o(1)}`. The error-to-main ratio `N^{3/2}/L²+N^{1/2}/L=Q^{−η}+A^{−1/4}Q^{−η/2}`, against `Σ_{j≤Q^{η/10}}j^{1+o(1)}≈Q^{η/5}`, still saves a power. Dimension ≤2 holds via `σ(l)≤2/l`. The multiplicity is `τ(K)` across all classes. The square removal `Y^{1/3}=Q^{1/2+η/3}≪Y/Q` holds. The count `q^{1/2}L²/N=Q^{1/2+η}/4=Y/(4Q)`. ✓ One ordering caveat is in fix 7.

**§5.2, line by line.**
* `uv+te=−A²U²+tAC` holds for **every** j, so `4q(uv+te)=−(Kt−1)+4QCt=pt+1`.
* `L_u=K` holds by both formulas.
* `t≡K^{−1}≡3 (4)`.
* `Kt≡1 mod Q`, so K and t are prime to Q.
* `e=A(C mod U)<u`.
* `jt≈u(p+K)/K>2u`, and `QK≤Q^{5/2+η}≤p^{1−2.1η−η²}`. ✓

**§5.3, line by line.**
* Primes of R above `Q^{c_η}` number at most `B/(c_ητ)`, using `Q≥p^τ`.
* At an odd `l|R` with `l∤qAK`, t is quadratic in i with a unit leading coefficient, so at most two classes are forbidden. At `l|qA` the numerator is ≡1, and at 2 it is odd.
* Inclusion–exclusion needs an interval of length `≈9^{ω(R)}=p^{O(B/log log p)}=p^{o(1)}`.
* `L_v=K−8qju+4qj²t` (rechecked from `L_v=(1+4qv²)/t`). Its constant term K is a unit at R, and `L_v≡K` mod q and mod 2.
* `e=A((C mod U)+hU)<(h+1)u`.
* The order of choices is consistent: i fixes t and leaves K unchanged, then h fixes `L_v` and leaves t and K unchanged. ✓

**Application exponents.** `θ=0.1516327` and `a=1.2227105`, so `θ(2a+θ+.03)=0.39835<.399`, and `η=.0005` fits under `2/5−η`. `G=G₀D≤ℓ^{θ+η+δ}≤ℓ^{θ+ε}` holds. ✓

**BANK §8.** In the large-ℓ branch, `(p/k)=−1` and `h<ℓ` give `(q/p)=−1`, and q is odd. In the small-ℓ branch, `p≡1 (8)` makes ℓ odd. Also `2θ+3ε+δ≤0.3343<.34`. ✓

**(8).** This follows from `p=4Guv+(4Ge−1)k`. It is the definition `C=(p+K)/(4Q)` rewritten. ✓

## 2. Critique

### 2.1 The transfer is never a drop from its own donor (main fix)
The receiving state's proved cost bound is `e′<u′<A·Q^{3/2+η}/2=Q^{5/2+η}/(2q)`. The donor's cost is `e_old<u_old≤Q/(kG)<Q`. So the threshold above which §5 certifies a strict drop always exceeds the donor's cost, by at least a factor `Q^{3/2+η}/q`.
* For (1): the receiving bound reaches `ℓ^{≈5.49}` (`(2a+θ)(5/2+η)−1=5.494`), against a donor cost `<ℓ^{1.223}`.
* For BANK §8: it reaches `p^{≈.836}/q`, against a donor cost `<p^{θ+ε}`.

The note does say "strict decrease only above a new cost threshold" and that §5.2 does not iterate. It does not say that **the threshold is above every donor it applies to**.

### 2.2 "Price" is undefined, and the donor plays no mathematical role
"Price" occurs nowhere in the cited sources (BANK, REMDESC, LIULIFT, LEAST). In §5 it just means the integer `T=kGu`. Installing `T|x′` does not touch the donor's own test (`u|x/G` at the **old** x). The receiving test `U|C` is new and unpaid. The Theorem holds for **any** `Q=qA` with an odd prime nonresidue `q|Q`, so the donor enters only through the number Q, and (8) is a tautology. The phrase "the donor's price is paid" should become "T divides the new x′". This is consistent with the note's own last sentence on common multiples.

### 2.3 Strength against earlier results
Here the cost is `A^{5/2+η}q^{3/2+η}`. REMDESC §17 gives `A³q^{3/2+o(1)}` for odd `(A,q)=1`, with the form prescribed. The gain is `A^{1/2−η}q^{−η}`. That is a real improvement only for `A` above about `q^{2η/(1/2−η)}`. For bounded or small A, REMDESC §17 is at least as good. The genuine extensions are the following:
* arbitrary 2- and q-parts of A (handled by the two extra local cases);
* `L≥N` allowed (the `1+L/N` factor);
* the range `Q≤p^{2/5−η}` rather than `A³q^{5/2}≪p`;
* the observation that a LIULIFT-type count plus the elementary floor of REMDESC §17 gives compactness once the height fits.

LIULIFT's disclaimer of compactness was a height failure: `tA` there exceeds p. That is consistent with this note. The level exponent 3/2 is the Weil–Kloosterman barrier (`L²/N≫N^{1/2}`), not the heuristic `Q^{1+o(1)}`. Overall a modest, correct technical lemma.

### 2.4 §5.3 states are not compact
For `h≥1` we have `e≥hu≥u`, and for `i≥1` we have `U>K`. The §5.3 text says so ("replacing the least lift and least remainder requirements"), but the §0 Extension sentence does not. §5.3 also needs `Q≥p^τ`, or else the replacement of Q by a multiple, which changes A.

### 2.5 Labels and hypotheses in §0
* The Extension paragraph omits `p≡1 (8)`, "Q sufficiently large" and the ineffectivity.
* The Theorem itself does not use Burgess or Linnik. The Application, however, inherits the §1 inputs (Burgess for `ℓ≤p^{θ+o(1)}`, effective Linnik, fixed-AP PNT, Mertens, reciprocity) and BANK §8's inputs (LEAST §§1–3, Linnik, PNT).
* LIULIFT §§10.1–2 has a cross-lab review (`data/z120/xreview/REVIEW_LIULATE_OPUS.md`: G ACCEPT-WITH-FIXES). Cite it.

### 2.6 Form
* **Heavy symbol overloading inside §5 and across the note:**
  * B: `adj M`, the exponent in `R≤p^B`, and the dyadic scale of §2;
  * j: the sieve modulus, the quotient and the local exponent;
  * η: §2 versus §5;
  * Y and U: §4 versus §5;
  * L: the box versus the labels `L_u`;
  * H: the polynomial versus §2's cutoff;
  * θ₀ versus θ.
* "Cost" is again used without definition, as already flagged by review B. Here it is e, bounded by u.
* The 2-adic bullet is very compressed. Numerics (below) show the ratio in (9) stays ≤4 with no `(j+1)` loss.
* The F-screen table does not mention §5. One line suffices: §5 asserts no mark, and primality enters only through `(q/p)` and reciprocity.

## 3. Required fixes, by location

1. **§0 Extension:** add `p≡1 (8)`, "Q sufficiently large (ineffective, Siegel)" and the cost bound `e′<AQ^{3/2+η}/2`. State that this bound always exceeds the donor's cost, so the move is **not** a descent from the donor. Say that the §5.3 variant is noncompact (`e<(h+1)u`) and needs `Q≥p^τ`.
2. **§0 Extension and §5 Application:** replace "the donor's price is paid" and "moves entire kGu prices" by "T=kGu divides the new x′". Add that this neither advances the donor's test `u|x/G` nor pays the receiving test `U|C`, and that the donor enters only through the integer Q. Mark (8) as a restatement of `C=(p+K)/(4Q)`.
3. **§5 Application:** add the explicit comparison: (1) gives `≤ℓ^{5.49}` against `<ℓ^{1.223}`; BANK gives `≤p^{.836}/q` against `<p^{θ+ε}`.
4. **§5 Theorem, comparison paragraph:** quantify the gain over REMDESC §17 (`A^{1/2−η}q^{−η}`, real only for large A). Note that for small A, REMDESC §17 is not superseded.
5. **§0 Label (§5):** split the Theorem's inputs (no Burgess or Linnik) from the Application's (§1 and BANK §8 inputs). Add the LIULATE review pointer for LIULIFT §§10.1–2.
6. **§5 throughout:** rename the overloaded symbols (at least `R≤p^{β}`, the sieve modulus `m` instead of j, and `η₅`), and define cost as e.
7. **§5.1, "take ξ arbitrarily small first":** say instead that ξ and the Siegel exponent are chosen **after** `c_η`, so that all `Q^{o(1)}` losses stay below `Q^{c_η}` in the square-removal step. As written, the order reads backwards.
8. **Screens:** add a §5 line to the F-table.
9. **Review line:** record this review.

## 4. Independent replay (scratch `mktemp -d`, one process each, `ulimit -v 2000000`, each run <90 s)

* **`local.py`.** Brute-force V and a 2-D FFT for the local bound (9), as the ratio `|V̂(h)|/(n^{1/2}·gcd(n,h)^{1/2})`.
  * `2^j`, `j=2..10`: 10 even-middle forms with odd determinant × 6 values `p≡1 (8)` (540 cases). All are nonempty. Density `|V|/2^j∈[1,2]`, max ratio **4.0**.
  * `q^j` for q ∈ {3,5,…,37}, up to `q^j≤1400`, with compatible reduced forms of determinant q, a w with `F(w)≡−p (q)`, and the actual H (357 cases). `|V|=q^j` **exactly** in every case, and the max ratio is **1.0**.
  * Odd `l∤q`, `l^j≤1400` (180 cases): density in `[.667,1.333]`, max ratio 2.0.
* **`e2e.py` / `e2e2.py`.** Exact end-to-end checks of (6), (7), §5.2 and §5.3.
  * Inputs: three primes `p≡1 (8)` near `10^{14}` and two near `10^{17}`; the first nonresidues q (3…397); `A∈{1,2,8,64,2^{15},q,3q,2q,2q²,30,194,2160,3570,4200,51051,…}`, including 2-powers and q-powers; `Q^{2.51}<p`, `η=.01`.
  * **Every** C in (6) was tested, by factoring K to check squarefree, split support, U and the state. In total 730 good C were found among 1806 interval points (135/275, 527/1422 and 68/109 in the three batches; per-run fractions mostly .2–.7, with three tiny-interval runs at 0). There were **0** failures of the state identity, `t≡3 (4)`, `u<v`, `0≤e<u`, `e=A(C mod U)`, `L_u=K` (both formulas), integrality of `L_v`, `gcd(K,Q)=gcd(t,Q)=1` or `Q|x′`. The maximum of `e/(AQ^{1.51}/2)` was 0.65.
  * §5.3 with R a product of 14 primes (up to about `10^7`), and in the donor runs R the product of the three old labels: every R-coprime K was completed with `i≤7` and `h≤26`. There were 0 failures (state identities, all three slots prime to R, `e<(h+1)u`).
  * (8): checked as an exact `Fraction` identity on 9 compact Type II donors with `ℓ|k` (generic, **not** the §3 construction).
* **Not checked:**
  * the asymptotic counts and constants (Siegel, the fundamental lemma), and roughness of K;
  * the LIULIFT §10.2 multiplicity argument beyond a sketch;
  * §§1–4 and BANK §8 themselves (reviewed elsewhere);
  * effectivity, onsets and priority.

  The numerics test the algebra and the local Fourier claim, not the asymptotics.

### Appendix: scripts (verbatim; run with `uv run --offline --no-project --with sympy --with numpy python <file>`)

<details><summary>local.py</summary>

```python
# Local Fourier checks for REMAINDER §5.1 (9): |V^(h)| <= C N^{1/2} gcd(N,h)^{1/2}
import numpy as np, math, itertools, sys
from sympy import isprime, legendre_symbol as leg
def vset_poly(f, n):
    x = np.arange(n).reshape(-1,1); y = np.arange(n).reshape(1,-1)
    return (f(x,y) % n == 0).astype(float)
def ratio(Vm, n):
    F = np.fft.fft2(Vm); A = np.abs(F)
    h1 = np.arange(n).reshape(-1,1); h2 = np.arange(n).reshape(1,-1)
    g = np.gcd(np.gcd(h1, h2), n); g[0,0] = n
    R = A / np.sqrt(n * g)
    R[0,0] = 0
    return int(Vm.sum()), R.max()
out = []
# 2-adic: diagonal odd forms, target -p, p=1 mod 8 ; also nondiagonal even-middle forms
p = 1000000000000000009  # just a residue carrier; only p mod 2^j used
for p0 in [17, 41, 73, 89, 97, 113]:
  for (m,a,n) in [(1,0,3),(3,0,1),(1,0,7),(3,0,5),(7,0,5),(5,0,3),(3,1,4),(1,1,4),(5,2,3),(3,2,7)]:
    det = m*n - a*a
    if det % 2 == 0: continue
    for j in range(2, 11):
        nmod = 2**j
        Vm = vset_poly(lambda x,y: m*x*x + 2*a*x*y + n*y*y + p0, nmod)
        sz, r = ratio(Vm, nmod)
        if sz == 0: out.append(('2adic-empty', p0, (m,a,n), j)); break
        out.append(('2', p0, (m,a,n), j, sz/nmod, round(r,3)))
mx = max(o[5] for o in out if o[0]=='2'); mnd = min(o[4] for o in out if o[0]=='2'); mxd = max(o[4] for o in out if o[0]=='2')
emp = [o for o in out if o[0]=='2adic-empty']
print('2-adic cases', sum(1 for o in out if o[0]=='2'), 'max ratio', mx, 'density range', mnd, mxd, 'empty (incompatible) forms', sorted(set((o[1],o[2]) for o in emp)))
# max ratio divided by (j+1)
print('max ratio/(j+1)', max(o[5]/(o[3]+1) for o in out if o[0]=='2'))
# q-adic: reduced forms of det q, compatible, H(z)=z^T B z + 2 w^T z + (F(w)+p)/q mod q^j
def reduced_forms(q):
    res = []
    for B in range(1, int(2*math.sqrt(q/3))+2):
        for a in range(-B//2, B//2+1):
            if (q + a*a) % B == 0:
                C = (q + a*a)//B
                if C >= B and 2*abs(a) <= B and math.gcd(math.gcd(B,2*a),C)==1:
                    res.append((B,a,C))
    return res
qres = []
for q in [3,5,7,11,13,17,19,23,29,31,37]:
    for p0 in [17,41,73,89,97,113,137,193,233,241,257,281,313,337,353,401,409,433,449,457]:
        if not isprime(p0) or leg(q, p0) != -1: continue
        for (B,a,C) in reduced_forms(q):
            F = lambda x,y: B*x*x + 2*a*x*y + C*y*y
            # compatibility: represents -p mod q, and 3 mod 4
            ws = [(x,y) for x in range(q) for y in range(q) if (F(x,y)+p0) % q == 0]
            rep3 = any(F(x,y) % 4 == 3 for x in range(4) for y in range(4))
            if not ws or not rep3: continue
            w = ws[0]
            Bm = (C, -a, B)  # adj M entries (b11,b12,b22)
            cst = (F(*w)+p0)//q
            def Hf(x,y,w=w,Bm=Bm,cst=cst):
                return Bm[0]*x*x + 2*Bm[1]*x*y + Bm[2]*y*y + 2*(w[0]*x + w[1]*y) + cst
            j = 1
            while q**j <= 1400:
                n = q**j
                Vm = vset_poly(Hf, n); sz, r = ratio(Vm, n)
                qres.append((q,p0,(B,a,C),j,sz,n,r)); j += 1
            break
print('q-adic cases', len(qres), 'all |V|=q^j:', all(s==n for (_,_,_,_,s,n,_) in qres), 'max ratio', round(max(r for *_,r in qres),4))
print('q list', sorted(set(x[0] for x in qres)), 'max j per q', {q:max(x[3] for x in qres if x[0]==q) for q in set(x[0] for x in qres)})
# odd l not dividing q: nondegenerate, unit target
ores = []
for q,(B,a,C) in [(7,(1,0,7)),(11,(3,1,4)),(13,(2,1,7)),(5,(1,0,5))]:
    for l in [3,5,7,11,13]:
        if l == q: continue
        for p0 in [17,41,73]:
            if p0 % l == 0: continue
            j = 1
            while l**j <= 1400:
                n = l**j
                Vm = vset_poly(lambda x,y: (B*x*x + 2*a*x*y + C*y*y + p0), n)  # F(v)=-p, v=w+Bz bijective mod l^j
                sz, r = ratio(Vm, n); ores.append((q,l,j,sz/n,r)); j += 1
print('odd-l cases', len(ores), 'max ratio', round(max(o[4] for o in ores),4), 'density range', round(min(o[3] for o in ores),3), round(max(o[3] for o in ores),3))
```
</details>

<details><summary>e2e.py</summary>

```python
# End-to-end replay of REMAINDER §5 (Theorem (6)-(7), §5.2 identities, (8), §5.3) on toy inputs
from sympy import isprime, factorint, legendre_symbol as leg, sqrt_mod, nextprime, primerange
from fractions import Fraction as Fr
from math import gcd, isqrt, floor
import random, time
t0=time.time()
def least_nr(p):
    for l in primerange(2, p):
        if leg(l,p) == -1: return l
def sqfree_split(K, q):
    f = factorint(K)
    return all(e == 1 for e in f.values()) and all(l % 2 == 1 and l != q and leg((-q) % l, l) == 1 for l in f)
def state_I(p, q, A, C, U, K, h=0):
    # §5.2 / §5.3 construction; returns (t,u,v,e,j)
    u = A*U; assert (1 + 4*q*u*u) % K == 0
    t = (1 + 4*q*u*u)//K; j = C//U - h; v = j*t - u; e = A*(C - j*U)
    return t,u,v,e,j
def check_state(p, q, t, u, v, e, j, K):
    ok = (t % 4 == 3) and (u < v) and (e >= 0) and ((u+v) % t == 0) and ((u+v)//t == j)
    ok &= 4*q*(u*v + t*e) == p*t + 1
    ok &= (1 + 4*q*u*u) == K*t and K == 4*q*(j*u + e) - p
    Lv = (1 + 4*q*v*v); ok &= Lv % t == 0
    Lv //= t; ok &= Lv == 4*q*(j*v + e) - p
    return ok, Lv
def run(p, q, A, eta=0.01, R=None, label=''):
    Q = q*A; Y = int(Q**(1.5+eta))
    assert leg(q,p) == -1 and p % 8 == 1 and Q**(2.5+eta) < p
    Cmin = p//(4*Q) + 1; Cmax = (p + Y)//(4*Q)
    stats = dict(label=label, p=p, q=q, A=A, Q=Q, interval=Cmax-Cmin+1, good=0, bad_state=0, compact_fail=0, coprime_fail=0, s53=0, s53_fail=0, s53_maxih=(0,0), maxcost_ratio=0.0)
    for C in range(Cmin, Cmax+1):
        K = 4*Q*C - p
        if K < 3 or not sqfree_split(K, q): continue
        stats['good'] += 1
        rt = sqrt_mod((-pow(4*q*A*A, -1, K)) % K, K, all_roots=True)
        U = min(r for r in rt if 0 < r < K/2)
        t,u,v,e,j = state_I(p,q,A,C,U,K)
        ok, Lv = check_state(p,q,t,u,v,e,j,K)
        if not ok: stats['bad_state'] += 1
        if not (0 <= e < u and e == A*(C % U) and 1 <= U < K/2): stats['compact_fail'] += 1
        if gcd(K,Q) != 1 or gcd(t,Q) != 1 or ((p+K)//4) % Q != 0: stats['coprime_fail'] += 1
        stats['maxcost_ratio'] = max(stats['maxcost_ratio'], e / (A*Q**(1.5+eta)/2))
        if R is not None and gcd(K, R) == 1:
            # §5.3: U=r+iK making t coprime to R, then h making L_v coprime to R
            found = False
            for i in range(0, 200):
                Ui = U + i*K; ti = (1 + 4*q*(A*Ui)**2)//K
                if gcd(ti, R) != 1: continue
                for h in range(0, 200):
                    if C//Ui - h < 1: break
                    t2,u2,v2,e2,j2 = state_I(p,q,A,C,Ui,K,h)
                    ok2, Lv2 = check_state(p,q,t2,u2,v2,e2,j2,K)
                    if ok2 and gcd(Lv2,R) == 1 and gcd(t2,R)==1 and e2 < (h+1)*u2:
                        stats['s53'] += 1; found = True
                        stats['s53_maxih'] = (max(stats['s53_maxih'][0], i), max(stats['s53_maxih'][1], h)); break
                if found: break
            if not found: stats['s53_fail'] += 1
    return stats
random.seed(12345)
res = []
# pick primes p = 1 mod 8 near 1e14
ps = []
x = 10**14 + random.randrange(10**12)
while len(ps) < 3:
    x = nextprime(x)
    if x % 8 == 1: ps.append(x)
for p in ps:
    l = least_nr(p)
    nrs = [r for r in primerange(3, 200) if leg(r,p) == -1][:3]
    for q in nrs:
        for A in [1, 2, 8, q, 2*q*q, 3*q, 64, 30, 97*2]:
            Q = q*A
            if Q < 30 or Q**2.51 >= p: continue
            res.append(run(p, q, A, R=None, label='plain'))
print('time', round(time.time()-t0,1))
tot = {k: sum(r[k] for r in res) for k in ['interval','good','bad_state','compact_fail','coprime_fail']}
print('runs', len(res), tot, 'max e/(AQ^{3/2+eta}/2)', round(max(r['maxcost_ratio'] for r in res),3))
print('min good/interval', round(min(r['good']/r['interval'] for r in res),3), 'runs with zero good', [ (r['q'],r['A']) for r in res if r['good']==0])
# donor (1)-type Type II state with ell | k, then Q=kGu, (8), and §5.3 with R = product of 3 old labels
dres = []
for p in ps:
    l = least_nr(p)
    done = 0
    for s in range(1, 400):
        k = l*s
        if k % 4 != 3 or gcd(k, p) != 1: continue
        x = (p+k)//4
        for G in range(1, 60):
            if x % G or any(G % (r*r) == 0 for r in range(2, 8)): continue
            val = (-p * pow(4*G, -1, k)) % k
            try: rts = sqrt_mod(val, k, all_roots=True)
            except Exception: rts = []
            rts = [r for r in rts if 0 < r < k and (4*G*r*r + p) % k == 0 and gcd(r,k)==1]
            if not rts: continue
            u = min(rts)
            j0 = (x//G + u*u)//(k*u); v = j0*k - u; eo = (x//G - u*v)
            if eo % k: continue
            eo //= k
            if not (0 <= eo < u < v): continue
            assert 4*G*(u*v + k*eo) == p + k
            Q = k*G*u
            if Q**2.51 >= p or Q < 30: continue
            Lu = (p + 4*G*u*u)//k; Lv = (p + 4*G*v*v)//k
            assert (p+4*G*u*u) % k == 0 and (p+4*G*v*v) % k == 0
            R = k*Lu*Lv
            A = Q//l
            st = run(p, l, A, R=R, label='donor')
            # (8) exact check on all good C
            Cmin = p//(4*Q)+1; Cmax = (p+int(Q**1.51))//(4*Q); c8 = True
            for C in range(Cmin, Cmax+1):
                K = 4*Q*C - p
                c8 &= Fr(C) == Fr(j0) - Fr(u,k) + Fr(eo,u) - Fr(1,4*G*u) + Fr(K,4*Q)
            st['eq8'] = c8; st['donor'] = (k,G,u,v,eo); dres.append(st); done += 1
            if done >= 3: break
        if done >= 3: break
for d in dres: print({k: d[k] for k in ['p','q','A','Q','interval','good','bad_state','compact_fail','coprime_fail','s53','s53_fail','s53_maxih','eq8','donor']})
print('time', round(time.time()-t0,1))
```
</details>

<details><summary>e2e2.py</summary>

```python
exec(open('e2e.py').read().split('random.seed(12345)')[0])
import random
random.seed(7)
ps=[]; x = 10**17 + random.randrange(10**15)
while len(ps) < 2:
    x = nextprime(x)
    if x % 8 == 1: ps.append(x)
out=[]
for p in ps:
    nrs = [r for r in primerange(3, 400) if leg(r,p) == -1]
    for q,A in [(nrs[0], 2**15), (nrs[0], nrs[0]**3*2**4*5), (nrs[1], 3*7*11*13*17), (nrs[2], nrs[2]*2*1000), (nrs[-1], 1), (nrs[-1], 2*nrs[-1])]:
        Q=q*A
        if Q**2.51 >= p: continue
        R = 3*5*7*11*13*17*19*23*101*103*nextprime(10**6)*nextprime(10**7)
        st = run(p,q,A,R=R)
        out.append(st)
        print({k: st[k] for k in ['q','A','Q','interval','good','bad_state','compact_fail','coprime_fail','s53','s53_fail','s53_maxih','maxcost_ratio']})
```
</details>
