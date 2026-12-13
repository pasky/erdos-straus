# Opus hostile supplement (final) — SEVENTEEN R2b (34ef0be4a..a6ecdc0ad)

Reviewer: Claude Opus (cross-lab; author Astra). Range: b713d7ef3 (§§14–16, `scripts/z98_seventeen_cancel.py`),
4d696e7f1 (§17), a6ecdc0ad (§§18–19, decision), read with `git show`. Prior Opus reviews: R1a, R1b, R1c, R2. STOP absent.
No ES claim; nothing to ALERT. SEVENTEEN is not quoted in any master file at a6ecdc0ad (`git grep`), so the downgrade below
concerns the note only.

## Verdict

| item | verdict |
|---|---|
| R2 O1–O3 | **Applied.** |
| §14 nonterminal cancellation at 2521 (Z=3) and 3361 (Z=9) | **Correct**; counts 0 and 2,18,2,28,18,47,24 reproduced by an independent (a,b)-first enumeration; all fail 2r \| e′²(u+v−2). |
| §15 supply (Dirichlet), state format (15), column matrix, invariant, T, lattice preservation | **Correct** (SymPy identities; supply instance at 2521: q=11, a=3, Z=9, b=18564). |
| §16 proposition (t=−2efe′, e′f′(a′+b′)=1+2erf², f\|z, f′≥3 odd) | **Gap in the sign step when v≤2efe′.** Correct under the hypothesis **v>2efe′ ⇔ 2f′b′>ef**, which is automatic when the source has e=f=1. **Required: scope (S1).** |
| §17 "no terminal exact cancellation from any canonical state" | **Correct given §16's conclusion** (f=1, t=−2ee′); the p-adic argument (P+d=pK, R+c=pJ, pmn=S(m+n+f′)) checks. **Inherits the §16 gap: "every canonical state" must be scoped to terminal moves with 2f′b′>ef (S1).** |
| §16 corollary "no two consecutive strict transitions end at denominator one" | **Only under the same hypothesis at the terminal move** (S1). |
| §18 noncanonical seeds | **Correct as stated** (seeds of §12 type have e=f=1, so the gap does not arise; proviso on gcd(X,U) and integrality of d,c are stated; e′=1 exclusion checks). |
| §19 contractions, one-factor transfer, 2521 Z=2 support obstruction | **Correct**; support test replayed with an independent Type II engine. |
| Decision (retire lane) | **Agree.** Triage NULL, STATUS none. |

## 1. The §16 gap (and why §17 inherits it)

After substituting the cancellation value of F, §16 reaches (SymPy-verified)

    2r t [(t+2efe′)v − 2efe′] = e e′² (u+v−2),        0 < RHS < 2r e e′ v.

The note asserts the left side is ≤0 on −2efe′<t≤0. For t=−2efe′+k (1≤k<2efe′) the bracket is kv−2efe′, which is
**negative whenever kv<2efe′**, and then t<0 makes the left side **positive**; the bound LHS≥2r·efe′·v is not available
there either (LHS=2r(2efe′−k)(2efe′−kv) can be as small as ≈4r·efe′). So the case

    v < 2efe′,   t = −2efe′+k,   1 ≤ k < 2efe′/v

is not excluded by the argument. In §13 (source e=f=1) this could not happen: v=4e′f′b′−1≥8e′−1>2e′. In §16 the source
state is arbitrary, and states of format (15) with large ef exist (e.g. a=1, 4eb−n=1, f=b+1≈n/(4e)), so the regime is not
vacuous a priori. Every later conclusion of §16 (t=−2efe′, f|h hence f|z, f′≥3, the growth bound) and §17's first line
("By §16 we have f=1, t=−2ee′") depends on excluding it.

> **Erratum (z98, director):** The parenthetical `4eb−n=1` is impossible for n=pZ² with p≡1 mod 4. For a large-ef source instead take p=2521, any positive Z≡3 mod 22, a=e=1, b=(pZ²+11)/4 and f=(b+1)/11. Here pZ²≡−4 mod 11 and 4b−n=11, giving (15) with unbounded f. This only tests the source, not the existence of a transition. The sign gap and scoped repair are unchanged.

**Scoped repair (assessed; correct).** Add to §§16–17 the hypothesis

    v > 2efe′    (equivalently 2f′b′ > ef, since v=4e′f′b′−1 is odd),

on the move considered. Then for −2efe′<t≤0 the bracket is ≥v−2efe′>0 and LHS≤0, the t≥1 and t<−2efe′ cases give LHS≥2r·efe′·v>RHS as written, and the rest of §16 and all of §17 go through unchanged (checked line by line below). Consequences:

* **§16 Proposition:** PROVED for transitions with 2f′b′>ef; in particular for **every first move from a §15 supply start (e=f=1)** and from any state with ef<2f′b′.
* **§17 Theorem:** PROVED for terminal (z=1) moves with 2f′b′>ef; in particular **no exact-cancellation move from a §15 start (e=f=1) can finish**. "From every canonical state" is not proved.
* **Chain corollary:** "no two consecutive exact-cancellation transitions end at Z=1" holds only if the **terminal** move satisfies 2f′b′>e·f with (e,f) the intermediate state; the intermediate state has f≥3 and its e is unconstrained, so this is a real restriction.
* **Residual open case:** terminal (or nonterminal) exact-cancellation moves from canonical states with ef≥2f′b′ in the window −2efe′<t<−2efe′+2efe′/v. Evidence only: a targeted solver for that window (writing m=2efe′−kv, solving e=2rm²/(N₀v−4rmfe′(v−1)) exactly over all r≥(4p−2)/3) at all even-b′ terminal rows of 2521, 3361 and 68209, with source f≤6 and m≤6, found **no** solution of the reduced equation at all (so no counterexample). Large source f or m was not searched, per instruction.

Suggested §0 wording: "§§16–17 PROVED (elementary) for moves with 2f′b′>ef (automatic from e=f=1 starts); the case ef≥2f′b′ is open."

## 2. Line checks of what does hold

* **§15.** s=(a+b)/f=4eab−n integral, r=(n−s)/2>0 (2eab>s unless a=b=e=f=1); LH=1+2erf², det M=pfZ², h=bt−pfZj, and 2eh²+4efrht−rt²=pF with F=Li²+2LHij+Hj² — all SymPy identities with n eliminated via (15). T has det 1 and preserves the form (SymPy); the lattice step uses 4erfb+2eb²−r=nL (SymPy), hence h′−bt′≡2ftnL≡0 mod pfZ ✓. Supply: (−p/q)=+1 for q≡3 (8), (p/q)=−1; a odd, Z odd ⇒ b even; instance at 2521 replayed ✓.
* **§16 under the hypothesis.** Identity F(1+4Ep)=… is pure algebra (SymPy); uv=1+4Ep from the new state; 2h+e′=e′u; reduced equation (SymPy). RHS<2ree′v uses v≥3e′f′b′, (a′+b′)/b′≤a′b′ (b′≥2), 3e′a′b′≤pz²+1 and 2r≥2(n−2)/3 with z<Z ✓. t=−2efe′ ⇒ u+v−2=8erf² ⇒ e′f′(a′+b′)=1+2erf² ✓; f′>1 from e′(a′+b′)≤(pz²+1)/2<2r+1 ✓; f|h ⇒ 2f|u−1, 2f|v−1 ⇒ 4f²|4pe′f′²z² ⇒ f|z (p-adic case v_p(z)≥k included) ✓.
* **§17 under the hypothesis.** dc=1+2er=e′f′S, PR=e′f′²(p+s′)≡dc (mod p); h=e′(P−1)≡−2ee′b gives P+d≡0; p∤P (all factors <p) ⇒ p∤d ⇒ R+c≡0; 2Bd=p(2BK−f′)−S, 2Ac=p(2AJ−f′)−S; (pm−S)(pn−S)=S(f′p+S) ⇒ pmn=S(m+n+f′) (SymPy); w(p−S)≤1+S contradicts S≤(p+4)/3, p>11 ✓.
* **§18.** For §12-type seeds (e=f=1) §13 already gives u+v−2=8r without the gap. The direction constraint F=−2e′³f′² at t=−2e′, M=LH=2r+1=e′f′²s′, the reflection x↦2Hy−x preserving Lx²−2Mxy+Hy², the convexity bound N≥(M−1)xy, s′≤2e′²+1/(e′f′²), and the e′=1 exclusion (s′≡3 mod 4 ⇒ s′=3 ⇒ f′=1, r=1) all check ✓. The integral-d,c case relies on §17 with f=1, e=1 — inside the repaired scope ✓.
* **§19.** Both contractions divide (15) exactly ✓; (4efa−1)(4efb−1)=1+4ef²n ✓; residue transfer gives a valid e′=f′=1 state ✓. 2521: 16p+1=11·19·193; labels (11,3667), (19,2123); every Type II label (47, 87, 111, 1275, 1931, 8903; invariant under scaling) is coprime to 16p+1 and matches no old label up to sign mod p (inverses covered since uv≡1 mod p) ✓.

## 3. Required / optional

* **S1 (required, downgrade of scope).** Add the hypothesis 2f′b′>ef (v>2efe′) to §16's Proposition, its "two consecutive" corollary and §17's Theorem; state that it holds automatically from e=f=1 starts (§15) and that the case ef≥2f′b′ is open. Adjust §0 ("exact cancellation cannot finish from a canonical state") and the §19 decision sentence ("cannot do this from *any* canonical state") accordingly.
* O1. §16: say explicitly that b′ even ⇒ b′≥2 is used in RHS<2ree′v.
* O2. Decision paragraph remains sound with S1: the lane's missing input (a rule changing both labels with forced exact divisibility) is unaffected.

## 4. Not checked

Large-f / large-m searches in the residual window (deliberately not run); §15 Dirichlet existence beyond the instance; no Lean.

## 5. Replay

Author script `scripts.z98_seventeen_cancel` at a6ecdc0ad (0.21 s): `nonterminal 2521 1237 3 [0]`, `nonterminal 3361 1453 9 [2, 18, 2, 28, 18, 47, 24]`, labels `[47, 87, 111, 1275, 1931, 8903]` — matches the note.

Independent: `(ulimit -v 3000000; timeout 89 uv run --offline --no-project --with sympy python -B rep17r2b.py)` (0.7 s):

```
S symbolic identities ok 0.2s
1 2521 1237 3 receiver counts z=2.. [0] all fail 2r | e'^2(u+v-2) 0.2s
1 3361 1453 9 receiver counts z=2.. [2, 18, 2, 28, 18, 47, 24] all fail 2r | e'^2(u+v-2) 0.3s
2 supply at 2521: q = 11 a = 3 Z = 9 b = 18564
3 2521 labels [47, 87, 111, 1275, 1931, 8903] coprime to 16p+1 and no +-match mod p: True 0.3s
```

Residual-window solver (evidence only; 77 s; uses the helper engine of the R1c replay):

```
2521 rows [(29, 2, 11, 1), (159, 2, 2, 7), (161, 4, 1, 3)] (R)-solutions 0 old states 0 found []
3361 rows [(5, 34, 5, 1)] (R)-solutions 0 old states 0 found []
68209 rows [42 even-b' terminal rows] (R)-solutions 0 old states 0 found []
```

Method: for each even-b′ terminal row (u,v,e′,f′), source f≤6 and m=2efe′−kv≤6, the reduced equation becomes
e[N₀v−4rmfe′(v−1)]=2rm² with N₀=e′²(u+v−2); loop all r from (4p−2)/3 until the bracket is nonpositive, require e integral,
k=(2efe′−m)/v integral ≥1, then reconstruct the source (Z, a, b) from s=pZ²−2r and test h≡bt mod pfZ.

```python
"""Independent Opus replay for SEVENTEEN R2b (34ef0be4a..a6ecdc0ad). Bounded."""
from math import gcd, isqrt
import time
import sympy as sp
t0 = time.time()

# (S) symbolic: §15 column, invariant, T, lattice step; §16 identity and reduced equation; §17 algebra
e, f, a, b, Z, i, j, E, e1, h, t, u, v = sp.symbols('e f a b Z i j E e1 h t u v', positive=True)
s = (a + b) / f
n = 4*e*a*b - s                      # so that n f + a + b = 4 e f a b
r = (n - s) / 2
L = 2*e*f*b - 1; H = 2*e*f*a - 1
assert sp.simplify(L*H - (1 + 2*e*r*f**2)) == 0
M = sp.Matrix([[b, a], [1, 4*e*f*a - 1]])
assert sp.simplify(M.det() - n*f) == 0                          # = p f Z^2
hh, tt = (M * sp.Matrix([i, j]))                                # h Z, t Z (p Z^2 = n)
form = lambda x, y: 2*e*x**2 + 4*e*f*r*x*y - r*y**2
F = L*i**2 + 2*L*H*i*j + H*j**2
assert sp.simplify(form(hh, tt) - n*F) == 0                     # 2eh^2+4efrht-rt^2 = pF after /Z^2
T = sp.Matrix([[1 + 8*e*r*f**2, -2*r*f], [-4*e*f, 1]])
assert sp.simplify(T.det() - 1) == 0
x, y = sp.symbols('x y')
w = T * sp.Matrix([x, y])
assert sp.simplify(form(w[0], w[1]) - form(x, y)) == 0          # T preserves the form
assert sp.simplify(4*e*r*f*b + 2*e*b**2 - r - n*L) == 0          # 4erfb+2eb^2-r = nL
# §16 identity and reduced equation (pure algebra, pF eliminated)
pp, FF, rr = sp.symbols('p F r')
lhs = FF*(1 + 4*E*pp)
rhs = FF + 2*E*(e*e1**2 - 4*e*f*rr*e1*t - 2*rr*t**2) + 2*E*(2*h + e1)*(e*(2*h - e1) + 4*e*f*rr*t)
assert sp.expand(lhs - rhs - 4*E*(pp*FF - (2*e*h**2 + 4*e*f*rr*h*t - rr*t**2))) == 0
Fc = -2*E*(e*e1**2 - 4*e*f*rr*e1*t - 2*rr*t**2)                 # exact cancellation value
eq = Fc*u*v - 2*E*e1*u*(e*(e1*(u - 1) - e1) + 4*e*f*rr*t)       # with 2h = e1(u-1), 1+4Ep = uv
target = 2*E*u*(2*rr*t*((t + 2*e*f*e1)*v - 2*e*f*e1) - e*e1**2*(u + v - 2))
assert sp.expand(eq - target) == 0
# §17: (pm - S)(pn - S) = f' S (p + s') => p m n = S(m+n+f')
m_, n_, S_, f1, P_ = sp.symbols('m n S f1 P')
assert sp.expand((P_*m_ - S_)*(P_*n_ - S_) - S_*(f1*P_ + S_) - P_*(P_*m_*n_ - S_*(m_ + n_ + f1))) == 0
print("S symbolic identities ok", f"{time.time()-t0:.1f}s")

def factor(N):
    fa = {}; d = 2
    while d * d <= N:
        while N % d == 0: fa[d] = fa.get(d, 0) + 1; N //= d
        d += 1 if d == 2 else 2
    if N > 1: fa[N] = fa.get(N, 0) + 1
    return fa
def isprime(N): return N > 1 and factor(N) == {N: 1}

# (1) §14 counts by an (a,b)-first enumeration: n f + a + b = 4 e f a b, b even
def recv(N):
    out = []
    a_ = 1
    while 4*a_*2 - a_ - 2 <= N:
        b_ = 2
        while 4*a_*b_ - a_ - b_ <= N:
            # need 4eab - N = m >= 1 with m | a+b, f = (a+b)/m
            e_ = N // (4*a_*b_) + 1
            while 4*e_*a_*b_ - N <= a_ + b_:
                m = 4*e_*a_*b_ - N
                if (a_ + b_) % m == 0: out.append((e_, (a_ + b_)//m, a_, b_))
                e_ += 1
            b_ += 2
        a_ += 1
    return out
for p, rr_, Zs in ((2521, 1237, 3), (3361, 1453, 9)):
    cnt = []
    for z in range(2, Zs):
        R = recv(p*z*z); cnt.append(len(R))
        for e_, f_, a_, b_ in R:
            assert p*z*z*f_ + a_ + b_ == 4*e_*f_*a_*b_
            u_, v_ = 4*e_*f_*a_ - 1, 4*e_*f_*b_ - 1
            assert (e_*e_*(u_ + v_ - 2)) % (2*rr_) != 0
    print("1", p, rr_, Zs, "receiver counts z=2..", cnt, "all fail 2r | e'^2(u+v-2)", f"{time.time()-t0:.1f}s")

# (2) §15 supply at 2521: q = 3 mod 8, (p/q) = -1, 4pZ^2 = -1 mod q, Z odd > 1
p = 2521
for q in range(3, 400, 8):
    if isprime(q) and pow(p, (q - 1)//2, q) == q - 1: break
a_ = (q + 1)//4
Zc = [z for z in range(2, 3*q) if (4*p*z*z + 1) % q == 0 and z % 2]
Z0 = Zc[0]; b_ = (p*Z0*Z0 + a_) // q
assert (p*Z0*Z0 + a_) % q == 0 and b_ % 2 == 0 and p*Z0*Z0 + a_ + b_ == 4*a_*b_
print("2 supply at 2521: q =", q, "a =", a_, "Z =", Z0, "b =", b_)

# (3) §19 support at 2521
old = 16*p + 1
assert old == 11*19*193
labels = set()
def typeII(P):
    out = set()
    for X in range(P//4 + 1, 3*P//4 + 1):
        m = 4*X - P; X2 = X*X
        ds = [1]
        for qq, k in factor(X).items(): ds = [d*qq**c for d in ds for c in range(2*k + 1)]
        for d in ds:
            if d*d > X2 or (d + X) % m or (X2//d + X) % m: continue
            Y, W = (d + X)//m, (X2//d + X)//m
            g = gcd(Y, W); bb, dd = Y//g, W//g
            ee = X//(bb*dd); ff = g//ee
            out.add((bb, dd, ee, ff))
    return out
for bb, dd, ee, ff in typeII(p):
    for le in (bb, dd): labels.add(4*ee*ff*le - 1)
oldl = {11, 19, 11*193, 19*193}
ok = all(gcd(l, old) == 1 and all((l - x) % p and (l + x) % p for x in oldl) for l in labels)
print("3 2521 labels", sorted(labels), "coprime to 16p+1 and no +-match mod p:", ok, f"{time.time()-t0:.1f}s")
```
