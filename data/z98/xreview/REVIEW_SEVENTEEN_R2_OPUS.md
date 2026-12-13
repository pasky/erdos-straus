# Opus hostile supplement — SEVENTEEN R2 (383bda638..34ef0be4a)

Reviewer: Claude Opus (cross-lab; author Astra). Range: b341b9f10 (R1c fixes, §12, `scripts/z98_seventeen_drop.py`) and
34ef0be4a (§13), read with `git show`. Prior: `REVIEW_SEVENTEEN_{OPUS,R1B_OPUS,R1C_OPUS}.md`. STOP absent throughout.
No ES claim; nothing to ALERT.

## Verdict

| item | verdict |
|---|---|
| R1c O1–O4 | **Applied** (m=1/m=3 data recorded; "p≡1 mod 3" dropped; no-norm-±p remark added; d,c>0 stated; labels). |
| §12 column rule (M, det M=pZ², parity, index ≤Z, receiver algebra, new level identities) | **Correct** (elementary; symbolic + integer replay). |
| §12 actual 89→1 at 3361 | **Genuine and replayed**: unique shortest direction (−4,1), h=245, receiver (e′,f′,a,z)=(5,1,5,1), Z=1, new form 563079−4·490·17²=−3361, guard r′=1661 (singleton). It lands on the known row (5,34,5,1); the note discloses it was developed knowing the target. **Not representative** — blind coverage below gives 0/140. |
| §12 nonterminal hit and pressure seeds | **Correct**: (5,5,1,79) fails the guard; the 3361 Z=9 seed first hits at length 122 (h=245); the 2521 Z=3 seed first hits at length 43265 (h=965). |
| §13 freedom remark, unit translates, T∈SL₂(ℤ), recurrence, xₙ≡x mod 2r, height cutoff, unit-orbit misses | **Correct**; T·M and the λ-orbit checked by direct translation of (X,Y) (not via the recurrence). |
| §13 invariant 2h²+4rht−rt²=pF and the cancellation identity | **Correct** (symbolic). |
| §13 terminal-cancellation kill (t=−2e′, u+v−2=8r) | **Correct**; one inequality step needs b≥2 stated (O2). At 3361 the even-b row has u+v−2=776, which would need r=97. |
| Scope / bridge | **Accurate.** No descent principle and no supply of starts are claimed. Triage NULL, STATUS none: **agree**. |

No required mathematical fixes. Label/scope hygiene in O1.

## 1. §12 column rule

* With e=f=1: D=2r(2r+1)=dc, d=rL, c=2H, LH=2r+1. (11) homogenized is rLX²+pZ²=8HY² ✓. U>0 ⇔ 16Y²>L²X² ⇔ 2pZ²>LX² ✓. H and L are odd, so U≡X mod 2 and C∈ℤ ✓.
* **Symbolic replay (SymPy, substituting p=(8HY²−rLX²)/Z² and r=(LH−1)/2):** det M=pZ² ✓.
* Index: per prime, min(v_q Z, v_q δ₁)+min(v_q Z, v_q δ₂) ≥ v_q Z when v_q(δ₁δ₂) ≥ 2v_q Z, so the index is ≤Z and pigeonhole gives a nonzero vector with |v|²≤2Z ✓.
* Receiver: u=2H′+1=4e′f′a−1; 2u | pf′z²+a with b=2Y′ gives pf′z²+a+b=4e′f′ab ✓. s=4e′ab−pz² is an integer and r₀=(pz²−s)/2>0, because 2ab>a+b≥s when a≥1, b≥2 ✓. The identities c′d′=B′(B′f′²+1) (via (2e′f′a−1)(2e′f′b−1)=2e′r₀f′²+1) and 4c′Y′²−d′=pz² are asserted for every receiver in my engine ✓.
* Guard at the original p (r′ | B′/2 in (p/3,p/2), prime or singleton root list) ✓. A z>1 receiver yields a rational point of denominator z<Z at a new level that generally does not have e=f=1, so the rule does not iterate. The note says this.

## 2. The 89→1 run (independent engine)

* M=(5774,1291,19,4615). My own disk enumeration up to |v|²≤2Z=178 finds 3 lattice vectors up to sign; the shortest, (−4,1), is unique, with quotients (−245,51) ✓.
* h=245: the admissible e′ are 1 and 5 ✓ (e′=1 gives no receiver). The receivers are (z,e′,f′,a,b)=(1,5,1,5,34), with B′=16610 and guard [1661], and (79,5,5,1,1059394), with B′=103820610, B′/2=3·5·41·84407 and guard empty ✓.
* The new coefficients 563079 and 490 coincide with the §11 circularity map of the 3361 row (5,34,5,1). The drop is **literal** (an integral point at a guarded level, hence the triple), but it reproduces the one even-b row that exists at 3361.
* §13's freedom remark applies: gcd(A,C)=gcd(5774,1291)=1, so every h, including 245, sits somewhere in the direction lattice. The only non-circular content is that the *shortest* vector happened to carry it.

## 3. Pressure seeds and unit orbit

* (3361,1453,51,61,778,9): shortest (1,2), h=186, no receiver; first hit by squared length at 122, (1,11), h=245, again the same row ✓. (2521,1237,3,1,2,3): shortest (1,1), h=689; first hit at squared length 43265, (208,1), h=965, (e′,f′,a,b)=(1,3,161,4), guard 1233 ✓.
* T-translate: symbolically, translating (X,Y) by λ gives M′=T·M with T=[[1+8r,−2r],[−4,1]] and det T=1, and the translate is again a point ✓. The recurrence follows from trace 2+8r ✓, and xₙ≡x mod 2r follows from T≡[[1,0],[−4,1]] mod 2r ✓.
* **Direct translation replay** (not the recurrence), n=−3…3. 2521: x = 667093889152489, 67396837337, 6809137, **689**, 10585, 104769641, … with bound p²(Z−1)⁴ = 101687056. 3361: x = …, 1319783334, 113520, **186**, 2048916, 23820697230, … with bound 46269730816. Every |xₙ| below the bound has no receiver ✓, and these match the note's lists.
* Height cutoff: h<2e′²f′a≤2e′²a(a+b)≤4(e′ab)², and 3e′ab≤pz²+1 ⇒ h<p²(Z−1)⁴ ✓.

## 4. Invariant and exact cancellation

* 2h²+4rht−rt²=pF with F=Li²+(4r+2)ij+Hj² holds as a SymPy identity under the source equation ✓. F(1+4Ep) expansion ✓ (pure algebra). 2h+e′=e′u, so cancellation plus (F,u)=1 ⇒ u | 1+4Ep ⇒ u | pf′z²+a (4e′f′ is a unit mod u) ✓.
* Terminal case z=1: uv=1+4Ep ✓; the reduced equation 2rt[(t+2e′)v−2e′]=e′²(u+v−2) is a SymPy identity ✓. Bound: RHS<2re′v uses v≥3e′f′b, (a+b)/b≤ab (**true because b≥2**; for a=1 this is (1+b)/b≤b), e′ab≤(p+1)/3 and 4(p+1)/9<2r ✓. LHS sign analysis on the three t-ranges ✓; the endpoint t=−2e′ gives u+v−2=8r ✓.
* At 3361, rows (1,29,29,10) (no even letter) and (5,34,5,1) (u=99, v=679, sum−2=776=8·97, 97∉(p/3,p/2)), and squarefree e means no rescaled rows ✓. F=−17533 is odd at the shortest 89→1 vector, so cancellation cannot explain that hit ✓.

## 5. Blind coverage of the shortest-column rule (new evidence; EVIDENCE only)

Random e=f=1 starts: Mordell-class primes 2000<p<7000, random prime r∈(p/3,p/2), random divisor L of 2r+1. For each I took the minimal Z≤24 rational point with U>0, skipping levels with an integral point (13 skipped). I applied the rule (all shortest vectors, all receivers z<Z, guard at p). Results over **140 starts** (Z from 2 to 22):

* **0** terminal (z=1) payments;
* **0** guarded nonterminal receivers;
* 2 starts with only unguarded receivers;
* 138 with no receiver.

So the 3361 drop is not representative. The rule as stated has essentially no blind success at this scale, which supports the note's "not blind evidence for success elsewhere" and the decision not to append a hypothesis. Suggest recording one line of this (O1).

## 6. Optional

* O1. §0: add an R2 scope/label line covering §§12–13. Suggested labels: identities PROVED elementary; the 89→1 instance and unit-orbit misses CERTIFIED (author + Opus replay); "developed with known target; blind shortest-column rule 0/140 (Opus R2 §5)". Update `Review:`.
* O2. §13: state b≥2 (b=2Y′ is even) where (a+b)/b≤ab is used.
* O3. §12: note that 563079/490 is exactly the §11 circularity image of the unique even-b row at 3361 (both 3361 seeds land on h=245).

## 7. Not checked

No exploration of other projection rules (non-shortest, other reductions); nonterminal z>1 cancellations beyond the author's statement; no Lean.

## 8. Replay

Author script at 34ef0be4a (`scripts/z98_seventeen_drop.py`, 0.35 s): outputs match the note.

Independent replay: `(ulimit -v 3000000; timeout 89 uv run --offline --no-project --with sympy python -B rep17r2.py)`, 70 s. Of this, §5 is a 70 s time-boxed random sample with seed 17, so its counts depend on machine speed. Output:

```
S symbolic: det, T-translate, invariant, cancellation and terminal identities ok 0.2s
1 M = (5774, 1291, 19, 4615) shortest: [(17, -4, 1, -245, 51)] index check: vectors with len<=2Z: 3
  receivers at h=245: [(1, 5, 1, 5, 34, 16610, [1661]), (79, 5, 5, 1, 1059394, 103820610, [])]
  (5,5,1,79) hit: 2u=198 | 104880006 True B'/2 = 51910305 {3: 1, 5: 1, 41: 1, 84407: 1}
2 (3361, 1453, 51, 61, 778, 9) shortest (5, 1, 2, 186, 39) first hit ((122, 1, 11, 245, 214), [(1, 5, 1, 5, 34, 16610, [1661])]) 0.2s
2 (2521, 1237, 3, 1, 2, 3) shortest (2, 1, 1, 689, 2752) first hit ((43265, 208, 1, 965, 3097), [(1, 1, 3, 161, 4, 2466, [1233])]) 0.3s
3 unit orbit (2521, 1237) {-3: 667093889152489, -2: 67396837337, -1: 6809137, 0: 689, 1: 10585, 2: 104769641, 3: 1037009896033} bound 101687056
3 unit orbit (3361, 1453) {-3: 15343800927564, -2: 1319783334, -1: 113520, 0: 186, 1: 2048916, 2: 23820697230, 3: 276939423947064} bound 46269730816
4 3361 even-b rows: (a,b,e,f)=(5,34,5,1): u,v = 99 679 u+v-2 = 776 =8r needs r = 97.0
5 blind shortest-column coverage: {'starts': 140, 'terminal': 0, 'guarded_nonterminal': 0, 'unguarded_only': 2, 'none': 138, 'integral_level_skipped': 13} Z histogram [(2, 12), (3, 7), (5, 1), (6, 7), (7, 20), (9, 4), (10, 1), (11, 12), (13, 5), (14, 18), (15, 3), (18, 1), (19, 22), (21, 8), (22, 19)] examples [] 70.0s
```

```python
"""Independent Opus replay for SEVENTEEN R2 (383bda638..34ef0be4a). Own engines; bounded loops."""
from math import gcd, isqrt
import time, random
import sympy as sp
t0 = time.time()

# (S) symbolic identities. Parametrize by L,H,X,Y,Z with r=(LH-1)/2, p=(8HY^2-rLX^2)/Z^2.
L, H, X, Y, Z, i, j, e = sp.symbols('L H X Y Z i j e')
r = (L*H - 1) / 2
p = (8*H*Y**2 - r*L*X**2) / Z**2
U = 4*Y - L*X; A = 2*Y; C = (X + H*U) / 2; P = 4*C - X
M = sp.Matrix([[A, C], [U, P]])
assert sp.simplify(M.det() - p*Z**2) == 0
# unit translate: (X,Y) -> ((1+4r)X+8HY, rLX+(1+4r)Y) gives T*M
X1 = (1 + 4*r)*X + 8*H*Y; Y1 = r*L*X + (1 + 4*r)*Y
U1 = 4*Y1 - L*X1; C1 = (X1 + H*U1) / 2
M1 = sp.Matrix([[2*Y1, C1], [U1, 4*C1 - X1]])
T = sp.Matrix([[1 + 8*r, -2*r], [-4, 1]])
assert sp.simplify(M1 - T*M) == sp.zeros(2, 2) and sp.simplify(T.det() - 1) == 0
# translate is a solution again (norm form preserved)
assert sp.simplify((r*L*X1**2 + p*Z**2 - 8*H*Y1**2) - (r*L*X**2 + p*Z**2 - 8*H*Y**2)) == 0
# invariant: with (h,t) = M (i,j)/Z,  2h^2+4rht-rt^2 = p F
h, t = (M * sp.Matrix([i, j]) / Z)
F = L*i**2 + (4*r + 2)*i*j + H*j**2
assert sp.simplify(2*h**2 + 4*r*h*t - r*t**2 - p*F) == 0
# cancellation identity (pure algebra in h,t,e,E,F,p,r)
hh, tt, EE, FF, pp, rr = sp.symbols('h t E F p r')
lhs = FF*(1 + 4*EE*pp)
rhs = FF + 2*EE*((2*rr + 1)*e**2 - 2*rr*(tt + e)**2) + 2*EE*(2*hh + e)*(2*hh - e + 4*rr*tt)
assert sp.expand(lhs - rhs - 4*EE*(pp*FF - (2*hh**2 + 4*rr*hh*tt - rr*tt**2))) == 0
# terminal equation: with uv = 1+4Ep, 2h = e(u-1), cancellation F = -2E[(2r+1)e^2-2r(t+e)^2]
u, v = sp.symbols('u v')
Fc = -2*EE*((2*rr + 1)*e**2 - 2*rr*(tt + e)**2)
eq = Fc*u*v - 2*EE*e*u*(e*(u - 1) - e + 4*rr*tt)       # = F(1+4Ep) - 2E(2h+e)(2h-e+4rt) with 2h+e = e u
target = 2*EE*u*(2*rr*tt*((tt + 2*e)*v - 2*e) - e**2*(u + v - 2))
assert sp.expand(eq - target) == 0
print("S symbolic: det, T-translate, invariant, cancellation and terminal identities ok", f"{time.time()-t0:.1f}s")

# ---- integer engines ----
def factor(n):
    f = {}; d = 2
    while d * d <= n:
        while n % d == 0: f[d] = f.get(d, 0) + 1; n //= d
        d += 1 if d == 2 else 2
    if n > 1: f[n] = f.get(n, 0) + 1
    return f
def isprime(n): return n > 1 and factor(n) == {n: 1}
def divisors(n):
    ds = [1]
    for q, k in factor(n).items(): ds = [d * q**m for d in ds for m in range(k + 1)]
    return sorted(ds)

def mat(p, r, L, X, Y, Z):
    H = (2*r + 1) // L
    assert L * H == 2*r + 1 and r*L*X*X + p*Z*Z == 8*H*Y*Y
    U = 4*Y - L*X; A = 2*Y; C = (X + H*U) // 2; P = 4*C - X
    assert U > 0 and A*P - C*U == p*Z*Z
    return A, C, U, P, H

def lattice_vectors(M, Z, R2):
    A, C, U, P = M[:4]
    out = []
    for i in range(-isqrt(R2), isqrt(R2) + 1):
        for j in range(0, isqrt(R2 - i*i) + 1):
            if j == 0 and i <= 0: continue
            if (A*i + C*j) % Z == 0 and (U*i + P*j) % Z == 0:
                out.append((i*i + j*j, i, j, (A*i + C*j) // Z, (U*i + P*j) // Z))
    return sorted(out)

def guard_ok(p, B, f):
    if (B * (B*f*f + 1)) % p == 0: return []
    roots = [s for s in range(1, p, 2) if (p*p - s*s) % (4*B) == 0 and f*s <= (p*p - s*s) // (4*B) + 1]
    return [q for q in divisors(B // 2) if p < 3*q and 2*q < p and (isprime(q) or roots == [p - 2*q])]

def recv(p, Z, hv):
    """all (z,e',f',a,b) with h=e'(2e'f'a-1), z<Z, 2u | p f' z^2 + a; my own derivation."""
    res = []
    if hv <= 0: return res
    for e1 in divisors(hv):
        Hp = hv // e1
        if (Hp + 1) % (2*e1): continue
        fa = (Hp + 1) // (2*e1); u = 2*Hp + 1
        assert u == 4*e1*fa - 1
        for f1 in divisors(fa):
            a = fa // f1
            for z in range(1, Z):
                if (p*f1*z*z + a) % (2*u) == 0:
                    b = (p*f1*z*z + a) // u
                    assert p*f1*z*z + a + b == 4*e1*f1*a*b
                    s = (a + b) // f1; r0 = (p*z*z - s) // 2
                    B1 = 2*e1*r0; d1 = r0*(2*e1*f1*b - 1); c1 = 2*hv
                    assert (a + b) % f1 == 0 and r0 > 0 and c1*d1 == B1*(B1*f1*f1 + 1) and c1*b*b - d1 == p*z*z
                    res.append((z, e1, f1, a, b, B1, guard_ok(p, B1, f1)))
    return res

# (1) the 89 -> 1 run
seed = (3361, 1123, 21, 549, 2887, 89)
M = mat(*seed)
vecs = lattice_vectors(M, 89, 2*89)
short = [w for w in vecs if w[0] == vecs[0][0]]
print("1 M =", M[:4], "shortest:", short, "index check: vectors with len<=2Z:", len(vecs))
for w in short:
    print("  receivers at h=%d:" % abs(w[3]), recv(3361, 89, abs(w[3])))
x0 = 3361*5*79*79 + 1
print("  (5,5,1,79) hit: 2u=198 |", x0, x0 % 198 == 0, "B'/2 =", 103820610 // 2, factor(103820610 // 2))

# (2) pressure seeds: first hit by squared length
for seed, cap in (((3361, 1453, 51, 61, 778, 9), 130), ((2521, 1237, 3, 1, 2, 3), 43265)):
    M = mat(*seed); Zs = seed[5]
    vecs = lattice_vectors(M, Zs, cap)
    first = None
    for w in vecs:
        R = recv(seed[0], Zs, abs(w[3]))
        if R: first = (w, R); break
    print("2", seed, "shortest", vecs[0], "first hit", first, f"{time.time()-t0:.1f}s")

# (3) unit orbit computed by actually translating (X,Y) (not by the recurrence)
def translate(p, r, L, X, Y, Z, n):
    H = (2*r + 1) // L
    for _ in range(abs(n)):
        if n > 0: X, Y = (1 + 4*r)*X + 8*H*Y, r*L*X + (1 + 4*r)*Y
        else:     X, Y = (1 + 4*r)*X - 8*H*Y, -r*L*X + (1 + 4*r)*Y
    return X, Y
for seed in ((2521, 1237, 3, 1, 2, 3), (3361, 1453, 51, 61, 778, 9)):
    p_, r_, L_, X_, Y_, Z_ = seed
    M0 = mat(*seed); w = lattice_vectors(M0, Z_, 2*Z_)[0]; i_, j_ = w[1], w[2]
    H_ = (2*r_ + 1) // L_
    bound = p_*p_*(Z_ - 1)**4
    xs = {}
    for n in (0, -3, -2, -1, 1, 2, 3):
        Xn, Yn = translate(p_, r_, L_, X_, Y_, Z_, n)
        assert r_*L_*Xn*Xn + p_*Z_*Z_ == 8*H_*Yn*Yn
        Un = 4*Yn - L_*Xn; Cn = (Xn + H_*Un) // 2
        assert (Xn + H_*Un) % 2 == 0
        xn = (2*Yn*i_ + Cn*j_)
        assert xn % Z_ == 0
        xs[n] = xn // Z_
        assert (xs[n] - xs[0]) % (2*r_) == 0
        if abs(xs[n]) < bound: assert not recv(p_, Z_, abs(xs[n])), (seed, n)
    print("3 unit orbit", seed[:2], {n: xs[n] for n in sorted(xs)}, "bound", bound)

# (4) terminal-cancellation constraint u+v-2=8r over all even-b rows at 3361 (rows from R1c engine)
print("4 3361 even-b rows: (a,b,e,f)=(5,34,5,1): u,v =", 4*5*5-1, 4*5*34-1, "u+v-2 =", 99+679-2, "=8r needs r =", (99+679-2)/8)

# (5) BLIND coverage of the column rule: random e=f=1 levels without integral point, minimal Z<=Zmax
random.seed(17)
MORD = {1, 121, 169, 289, 361, 529}
primes = [q for q in range(2000, 7000) if q % 840 in MORD and isprime(q)]
stats = {"starts": 0, "terminal": 0, "guarded_nonterminal": 0, "unguarded_only": 0, "none": 0}
examples = []; zs = []
while time.time() - t0 < 70:
    p_ = random.choice(primes)
    r_ = random.choice([q for q in range(p_ // 3 + 1, (p_ + 1) // 2) if isprime(q)])
    if (2*r_*(2*r_ + 1)) % p_ == 0: continue
    Ls = [l for l in divisors(2*r_ + 1)]
    L_ = random.choice(Ls); H_ = (2*r_ + 1) // L_
    pt = None
    for Z_ in range(1, 25):
        for X_ in range(1, isqrt(2*p_*Z_*Z_ // L_) + 1):
            num = r_*L_*X_*X_ + p_*Z_*Z_
            if num % (8*H_) == 0:
                Y_ = isqrt(num // (8*H_))
                if Y_*Y_*8*H_ == num and L_*X_*X_ < 2*p_*Z_*Z_:
                    pt = (p_, r_, L_, X_, Y_, Z_); break
        if pt: break
        if time.time() - t0 > 75: break
    if not pt: continue
    if pt[5] == 1: stats['integral_level_skipped'] = stats.get('integral_level_skipped', 0) + 1; continue
    stats["starts"] += 1; zs.append(pt[5])
    M0 = mat(*pt); vecs = lattice_vectors(M0, pt[5], 2*pt[5])
    sh = [w for w in vecs if w[0] == vecs[0][0]]
    R = [x for w in sh for x in recv(p_, pt[5], abs(w[3]))]
    if any(x[0] == 1 for x in R): stats["terminal"] += 1; examples.append((pt, R[0]))
    elif any(x[6] for x in R): stats["guarded_nonterminal"] += 1
    elif R: stats["unguarded_only"] += 1
    else: stats["none"] += 1
print("5 blind shortest-column coverage:", stats, "Z histogram", sorted((z, zs.count(z)) for z in set(zs)), "examples", examples[:3], f"{time.time()-t0:.1f}s")
```
