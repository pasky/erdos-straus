# REVIEW_MIN_OPUSE — hostile cross-model review of z126 MIN round two (§§8–10) at `256011760`

Reviewer: Claude Opus 5.5 (Anthropic), independent of the author (Astra). Object: `git show 256011760:notes/z126/MIN.md`
§§8–10 plus the §0 changes, and `scripts/z126_min2.py` (diff `f4a824c28..256011760`). §§1–7 were covered by reviews A–C and
are out of scope here, apart from the interfaces §§8–10 use.

**Verdict: ACCEPT-WITH-FIXES.** I re-derived every main deduction of §§8–10 by hand except the geometric activation
paragraph, and found **no mathematical error**. Independent finite replays (own code, own continuants, own search windows)
pass every assertion, with no counterexample to any claim. Nothing is a CLAIMED proof of ES, and there is no major flaw, so
nothing was escalated. The fixes concern the label of the activation step, the scope of the "absence of K4" branches (which
cannot be tested on any known prime), one overstated sentence, and notation. Triage NULL and STATUS delta none: agreed.

## 1. What I checked, and how

### 1.1 By hand (line by line)

* **§8, (9).** The labels `x=E₂₂=Qq−4pvt`, `y=E₃₁=4sN−pB`, `2m=E₃₂` with `m=qN−ptB=ty−N`. Orientation (i odd, `x=E_{i−1,j}`),
  `ε=+1` at depth 5, so the mate `M_m` really is `x≡p, y≡1 (4m)`. `4vN=QB−1`.
* **Canonical `y=1`.** `s≡−v (B)`, `r=(s+v)/B`, `p=4rN−Q=K(u,v,w,r)`; `x=p+2mE₂₁>p`. Converse `s=rB−v, t=N+m`.
* **Noncanonical, (10).** All six identities. To check the exchange I had to derive that **`T=sh−k=K(s,t,k)/2`**, i.e. T *is*
  the N of the new tape `(s,t,k)` (`sh−k=4stk−s−k=kq−s`). With that, the new y is `4uT−ph=1+4Lw`, the new half-label is
  `vy′−T=L`, and the new `k′=w`, which is involutivity. `L≥0` from `T>0`, `B>v`; `L≠0` from `p∤x`. `4NT+1=pBh` holds
  (`pBh=qh+4mTh=1+4T(t+mh)` using `qh−4tT=1`). Uniqueness of the noncanonical lift over all m: re-derived independently in a
  sharper form. For `y>1`, `y≥1+4m` forces `y≤(4N−1)/(4t−1)`, so s lies in a window of length `<1/3` and t in one of length
  `<1/4`.
* **(1,4)/(5,0).** `x=P₄`, `m=aP₄−pc`, `P₄y=p+4mb`, the `y=1` reduction to (4a), and `p=P₄+4mL` with `L=kP₄−b`,
  `K(u,v,w,z,k)=2L`.
* **Abstract graph, `x=p`.** `L=0`, `v=T`, `ph=Q`, `u≡−t (h)`, `p=4rT−q=K(s,t,k,r)`. Correct, so a mate vertex with `m≥p/4`
  forces K4 even with nonunit intervening labels.
* **Bound.** The smaller representative has label `2min(m,L)≤√(4mL)=√(p−x)<√p`.
* **§9.** The residual `D/(XY)` (`QY−X=pD`, `BX−Y=D`); payment ⟺ `D|Y²`; `p∤D` gives Type I.
  * The Theorem. `N|C²` ⇒ `N=ab², C=abc`; `m=t+ab(4tc−b)`. A negative bracket gives `m<0` (`b>4tc≥4t`, so `ab>t`). A
    positive one gives `m≥5t−1`. A zero bracket is exactly `b=4t, c=1`, giving `m=t`. In the mate case `C=mk`, a positive
    bracket gives `ab≤kt<b`, a contradiction.
  * At `m=t`: `N=4t²k`, `Y=ktq` (from `pB+1=4tkq`), so the budget is `4v|kq²`. This is equivalent to ESCAPE §8 (9)'s
    `4vt/g|Y`, as I checked prime by prime, consistent with "sufficiency not new". ESCAPE (8) maps over with e=m:
    `qD−4vtY=v(m−t)`. Correct.
* **(13).** Correct, including `4v|kl²` by valuations. The ord₂ window follows: given `g|(p−1)/4`, `a=4tg|(p−1)/4` ⟺
  `ord₂g+2≤ord₂((p−1)/4)`.
  * The "static a + inverse b opposite mod j ⇒ K4" lemma. I expanded `(t₀j−v₀)(u₀j−w₀)=(pj+1)/4` and obtained exactly
    `16u₀v₀w₀t₀−4u₀v₀−4u₀t₀−4w₀t₀+1`, with all four entries positive.
* **§10.** (14) from `xN=t(Q+p)=4tX`.
  * (15): the derivation of exactly this ratio set, including the facts that `j≡3 (4)` is automatic and that
    `gcd(Q,t²k)=1`.
  * (16) both directions, and `j=w/u`.
  * The 2-part sufficiency at A.
  * `Y′=(k/u)(wx−1)` with `wx−1≡−1 (j)` ⇒ K4.
  * The first-rectangle dichotomy: `0<uf≤Q+1` forces `uf=e` or `uf=e+Q`, hence `(u,1)` or `(1,4v)`.

### 1.2 Independent finite replays

All runs used a unique `mktemp -d` scratch directory, `uv run --offline --no-project`, `ulimit -v ≤2 GB`, one process, and
under 20 s each. My code imports nothing from the author's scripts. The core of it is in the Appendix.

| test | coverage | result |
|---|---|---|
| R1 `(3,2)` mate lifts: every §8–10 assertion | all primes `p≡1 (4)` <400, plus 2521, 3361, 4801, 15289; `u,v,w≤40`, all `(s,t)` in the exact windows above; also `u,v,w≤32` at 401, 641, 881, 929, 1009 | 4678 + 1057 unit positive lifts (1350 canonical). **All pass:** canonical ⇒ explicit K4 = p, x>p, payment ⟺ `v|s²N`; noncanonical ⇒ (10), the exchange is a positive unit lift at `M_L` with the same x, `y′=1+4Lw`, involution; at most one noncanonical lift per (u,v,w); payment (by exact `Fraction` arithmetic of 4/p−1/X−1/(pY)) ⟺ `m=t ∧ 4v|kq²` (23 paid, 0 counterexamples) |
| R2 §10 on every aligned lift | the 411 aligned lifts from R1 | the complete inverse-label set (all divisors of X² with `Q|4D′+1`, each triple checked as an exact fraction) **equals** the (15) set; the first-rectangle claim holds; (16) ⟺ holds; companion ⇒ `j=w/u` pays (150 cases); at A, companion ⇒ explicit K4 = p |
| R3 (13) and the ord₂ step | all paid lifts at A from R1 | (13) identities hold. In the 5 cases with `a|(p−1)/4` (e.g. 401, 641, 881, 929) the constructed `(u₀,v₀,w₀,t₀)` gives `K=p` |
| R4 (12) on general prefixes (no mate condition) | p≡1 (4) <150, `u,v,w≤14`, `s,t≤40`, positive unit rectangles | 121449 paid prefixes with C>0, all `m=t` or `m≥5t−1`; **only 6 have m=t** |
| R5 canonical converse "one K4 serves all m" | p<700, K4 with `u,v,w<30`, m≤59 | 32049/32049 positive unit lifts |
| R6 2-part sufficiency at A | p<3000, aligned A lifts, u\|w | 387/387 |
| R7 (1,4)↔(5,0) | p<400, `u,v,w,z≤10` | 1428 canonical lifts ⇒ K4 = p; 139 noncanonical lifts exchange to a unit positive five/empty lift at half-label L with `p=P₄+4mL` and boundary `y=pK(v,w,z,k)≡1 (4L)` |
| R8 §8 **activation** (evidence only) | (3,2) noncanonical lifts, p<420, `u,v,w≤22` | exact forward residue BFS from the *actual* prefix (labels ≤2p), then exact reconstruction of the words, solving the last two digits and checking `HF=GH` and the full rectangle: **1467/1467 small-label representatives (`4m²<p`) complete to actual returns**. Only 59 of 653 large-label ones complete within the cap. The second number is not a claim (the cap may be too small), but it shows the restriction to the smaller representative is not cosmetic |
| R9 §§9–10 examples | 193, 3361, 15289 | all data and triples are exact. 15289: `HF=GH`, all 49 entries positive and p-units, winding 3, profile `1,56,111,58,5,2,3,4,5,4,3,2,1`. **Type II at X=3960 by direct search of `Q/X=1/a+1/b` (a≤14): none.** The complete Type I inverse-label set at that X is **{23} only**. 3361: j-set {7} |
| R10 composite and odd-square screens | 4545, 3537, 561, 1105, 2465, 13689=117², box 30 | the algebraic assertions of R1–R2 all hold at composites. No paid pair. Companion transfers exist at 3537 and 1105, which is harmless. At the odd square 13689: **zero** (3,2) mate lifts in the box, consistent with F1 |
| author script | `z126_min2.py` replay | passes, as in the note |

**Not checked.**
* The geometric activation paragraph of §8 (charts, strict crossing, row line, extension by EISEN §§8,10). Read only;
  R8 is evidence.
* The converse (5,0)→(1,4) in the box, and nonunit (abstract) S₅ reachability, beyond the hand algebra.
* Activation for the (1,4)/(5,0) representatives.
* Priority beyond ESCAPE §8.
* Upstream TILT/EISEN/CONTROL/THREE.
* §§1–7.

## 2. Findings and required fixes

**F1 (label/citation, §0 Label and §8 "Activation"). Required.**
* At `256011760` the link `[CONTROL §3](CONTROL.md)` is dangling: `f6bf5b9ce` is not an ancestor, and `notes/z126/CONTROL.md`
  is absent from that tree. Cite the reviewed CONTROL (its three Opus reviews are ACCEPT-WITH-FIXES) by commit, and fix the
  merge order.
* State the inherited dependencies. CONTROL §3's crossing supply rests on THREE §8 row-line realization and EISEN §8
  extension, and CONTROL review A explicitly did not check the realization half. The label should read: "activation PROVED
  rel. CONTROL §3 (rel. THREE §8, EISEN §§8,10)".
* The half-restatement in §8 cannot be checked as written ("They cross strictly", "It represents a tile pair…", "its sign
  can make both diagonals 1 mod 4"). Either reduce it to a precise citation and state exactly which hypothesis of CONTROL §3
  is met (`d<√p` at an oriented mate cut), or expand it.
* "Appending another return if necessary gives odd winding" needs a cited input giving an odd return at every prime
  `p≡1 (4)` (EISEN (5)/THREE §8/MINWIND), and the concatenation convention. R8 found the 15289 prefix completing at
  winding 2, so the appending step is actually used.
* Optionally add R8 as EVIDENCE.

**F2 (scope, §0 Scope, §8 dichotomy, §9 ord₂ window, §10 "At A … K4"). Required.**
* Every "in the absence of K4" conclusion concerns hypothetical primes. K4 is EVIDENCE-universal for `p≡1 (4)` up to 10⁸
  (MINWIND §0, RMINWIND #3) and automatic at `5 (8)`. These branches therefore have **no testable instance**, and their
  finite checks (R3, R6) only exercise the contrapositive, i.e. that they produce K4.
* Conversely, at every tested prime canonical lifts exist at **every** m (R5), so the mate family is never purely
  noncanonical there. Say this in Scope, next to "constructed primes have minimum one".

**F3 (§10 final paragraph). Required (wording).**
* "a proof of universal A supply **plus** one paid test from that fiber would directly solve ordinary ES there" overstates
  the situation. Any paid test is by itself a Type I solution, and A supply adds nothing to solving; it only locates the
  solution at winding three.
* Replace this with a sentence that says the open input is a *paid* test (alignment `m=t` plus a budget (15)) at a
  prescribed prime, and that nothing here supplies one.
* Keep the honest "I have no cost-decreasing substitution".

**F4 (notation, §§8–10). Required, minor.**
* The worst clash is **D**: the §3 state `D=(2,5)` against the §9 minor `D=(QB−1)/4`. They meet in the last paragraph of §10
  ("A—D—D" a few lines after D′).
* Next is **T**: the terminal states against `T=sh−k`, with "Since T>0" in the same section.
* Further clashes: L (the switch count in §5.2 against the half-label), Q (the §5 large prime against `4uv−1`), B (already
  flagged by the author), k (the function in the scripts against the quotient), h (the `h_s` minima against `4tk−1`), and
  a,b,c,d, which are reused in §8 (other shapes), in the §9 proof and in (13), alongside the label d=2m.
* At minimum, rename the minor (e.g. Δ) and `T=sh−k`. State explicitly that `T=K(s,t,k)/2` is the new N, because the check
  of (11) needs it and the note never says so.

**F5 (§9, small).** "In particular `g|(p−1)/4` since `Q≡−1 mod 4v`": the operative facts are `g|v` and `g|X`, so that
`g|X−uv=(p−1)/4`. Say so.

**F6 (§0 Review line).** Replace "Round two §§8–10: none yet" with this review: hand checks, R1–R10 coverage, and the
activation paragraph read only. `z126_min2.py` is example arithmetic (one engine), as the label already says; the
independent box replay is here.

**F7 (optional, informative).**
* §9: (12) is far from alignment for general prefixes. Only 6 of 121449 paid general prefixes have `m=t` (R4), so it is the
  mate congruence `y≡1 (4m)` that forces alignment, not the payment. This sharpens the "no size guard" message.
* §10 15289 example: say that j=23 is the **only** Type I inverse label at that X (R9). This strengthens "replacing the
  two-label test by its companion alone … loses information".

## 3. Debate and challenge: the sharpest claims

* "pays … **only at exact alignment**" (§0, §9). Correct, and correctly confined to the mate family. Outside it, (12)
  allows `m≥5t−1`, and R4 shows that this is the generic case. The §0 phrasing is fine.
* "large depth-five mates force K4". Correct, including at nonunit intervening labels. It is a weak lever, because K4 is
  expected to be universal (F2).
* "every lift has a representative with `2m<√p` … always occurs on some actual odd return". Plausible and strongly
  supported (R8), but it is the only non-elementary step and it is cited to a non-ancestor commit (F1). It has no winding
  bound, so it cannot feed any cost argument; the note already says "no bound asserted".
* Companion transfer. Exact, but at A it **always** entails K4. Its only non-K4 content is therefore away from A, where
  §3's winding-three test does not apply. The note says this, but the Result line could add "(at A it entails K4)".
* Falsifier screens. The F1–F4 rows for §§8–10 are accurate. F3: all of §§9–10 is algebra that remains valid at composites
  (R10), and nothing descends. F1: there are no mate lifts at an odd square in the box (R10).

## 4. Triage

NULL for §§8–10, agreed. If anything is promoted, at most one FRONTIER §6 line merged with ESCAPE §8: "two-label (3,2)
payment on depth-five mate lifts ⟺ exact alignment `m=t` plus budget, no size guard; the companion inverse label at A
entails K4". STATUS delta: none.

## Appendix — independent replay core (scratch, not committed as a script)

```python
"""Independent replay for MIN R2 §§8-10 (Opus E). Own continuants/labels."""
import sys
from fractions import Fraction as Fr
from math import gcd, isqrt

def K(w):  # negative continuant of doubled digits
    a, b = 1, 0
    for d in w:
        a, b = 2*d*a - b, a
    return a

def E(p, F, G, i, j):
    v = K(F[:i])*K(G[:j])
    if i and j:
        v -= p*K(F[1:i])*K(G[1:j])
    return v

def isprime(n):
    if n < 2: return False
    i = 2
    while i*i <= n:
        if n % i == 0: return False
        i += 1
    return True

def divisors(n):
    out = []
    i = 1
    while i*i <= n:
        if n % i == 0:
            out.append(i)
            if i*i != n: out.append(n//i)
        i += 1
    return sorted(out)

def rect_ok(p, F, G):
    for i in range(len(F)+1):
        for j in range(len(G)+1):
            if (i, j) == (len(F), len(G)):
                continue
            e = E(p, F, G, i, j)
            if e <= 0 or e % p == 0:
                return False
    e = E(p, F, G, len(F), len(G))
    return e > 0 and e % p != 0

def pays(p, X, Y):  # 4/p = 1/X + 1/(pY) + 1/Z ?
    r = Fr(4, p) - Fr(1, X) - Fr(1, p*Y)
    return r > 0 and r.numerator == 1, r

def k4_rep(p, lim):
    # search p = K(u,v,w,r) with digits <= lim (only small)
    for u in range(1, lim):
        for v in range(1, lim):
            for w in range(1, lim):
                b = K((u, v, w))//2   # K(u,v,w,r)=4 r b - K(u,v)
                Q = K((u, v))
                if (p + Q) % (4*b) == 0 and (p+Q)//(4*b) >= 1:
                    return (u, v, w, (p+Q)//(4*b))
    return None

def scan(p, U):
    stats = dict(lifts=0, canon=0, paid=0, aligned=0, jtests=0, comp=0)
    seen = {}
    for u in range(1, U+1):
        for v in range(1, U+1):
            Q = 4*u*v - 1
            for w in range(1, U+1):
                B = 4*v*w - 1
                N = K((u, v, w))//2
                assert N == Q*w - u == u*B - w and 4*v*N == Q*B - 1
                found = []
                # all s with 0 < y <= (4N-1)/3 or y == 1 ; brute in a window
                s0 = (p*B)//(4*N) + 1
                for s in range(max(1, s0-1), s0+2):
                    y = 4*s*N - p*B
                    if y <= 0: continue
                    # t window: m = t*y - N in [1, (y-1)/4] (or any m if y==1)
                    tmin = N//y + 1
                    tmax = tmin + 2 if y > 1 else tmin + 3
                    for t in range(max(1, tmin-1), tmax):
                        m = t*y - N
                        if m <= 0 or m % p == 0: continue
                        F, G = (u, v, w), (s, t)
                        assert E(p, F, G, 3, 2) == 2*m and E(p, F, G, 3, 1) == y
                        x = E(p, F, G, 2, 2)
                        if (x - p) % (4*m) or (y - 1) % (4*m): continue
                        if not rect_ok(p, F, G): continue
                        found.append((s, t, m, x, y))
                nonc = [f for f in found if f[4] > 1]
                assert len(nonc) <= 1, (p, u, v, w, nonc)  # uniqueness over all m
                X, Y, D = (p+Q)//4, (p*B+1)//4, (Q*B-1)//4
                pd, _ = pays(p, X, Y)
                assert pd == (Y*Y % D == 0)
                for (s, t, m, x, y) in found:
                    stats['lifts'] += 1
                    if y == 1:
                        stats['canon'] += 1
                        assert x > p
                        r = (s+v)//B
                        assert (s+v) % B == 0 and r > 0 and K((u, v, w, r)) == p
                        if pd: assert v and (s*s*N) % v == 0
                        else: assert (s*s*N) % v != 0
                        continue
                    k = (y-1)//(4*m); L = (p-x)//(4*m)
                    assert x < p and (p-x) % (4*m) == 0 and L > 0
                    q = 4*s*t - 1; h = 4*t*k - 1; T = s*h - k
                    assert N == t + m*h and p*B == q + 4*m*T and x*B == q + 4*m*v
                    assert T == v + B*L and x*h == Q + 4*L*t and p*h == Q + 4*L*N
                    F2, G2 = (s, t, k), (u, v)
                    assert rect_ok(p, F2, G2), ('exch not unit/pos', p, u, v, w, s, t)
                    assert E(p, F2, G2, 3, 2) == 2*L and E(p, F2, G2, 2, 2) == x
                    y2 = E(p, F2, G2, 3, 1)
                    assert y2 == 1 + 4*L*w
                    assert (x-p) % (4*L) == 0 and (y2-1) % (4*L) == 0
                    # back-exchange: k' = w
                    assert (y2-1)//(4*L) == w
                    assert 2*min(m, L) < isqrt(p) + 1 and 4*min(m, L)**2 <= p - x
                    # §9 theorem: noncanonical payment iff m==t and 4v | k q^2
                    crit = (m == t and (k*q*q) % (4*v) == 0)
                    assert pd == crit, (p, u, v, w, s, t, pd, crit)
                    if pd: stats['paid'] += 1
                    if m == t:
                        stats['aligned'] += 1
                        assert N == 4*t*t*k and X == t*k*x
                        # §10: all j for Type I at X
                        J = set()
                        for Dp in divisors(X*X):
                            if (4*Dp+1) % Q == 0:
                                J.add((4*Dp+1)//Q)
                        # direct check of a few
                        for j in J:
                            Yp = (p*j+1)//4; Dp = (Q*j-1)//4
                            ok, r = pays(p, X, Yp)
                            assert ok and Fr(Dp, X*Yp) == r
                        # (15)
                        J15 = set(); EF = set()
                        for e in divisors(t*t*k):
                            for f in divisors(k*x*x):
                                if gcd(e, f) == 1 and (e - u*f) % Q == 0:
                                    J15.add((4*t*t*k*f//e + 1)//Q) if (4*t*t*k*f) % e == 0 else None
                                    EF.add((e, f))
                        assert J == J15, (p, u, v, w, J, J15)
                        # first-rectangle: e<Q, f<=4v only (u,1),(1,4v)
                        for (e, f) in EF:
                            if e < Q and f <= 4*v:
                                assert (e, f) in ((u, 1), (1, 4*v))
                        comp = ((t*t*k) % u == 0)
                        assert comp == (w % u == 0 and (w//u) % 4 == 3)
                        if comp:
                            stats['comp'] += 1
                            assert w//u in J
                        stats['jtests'] += 1
                        if m == 1 and comp:  # at A: K4 from wx-1
                            j = w//u
                            Yp = (p*j+1)//4
                            b = w*x - 1
                            assert Yp % b == 0 and (b + 1) % j == 0
                            v0, w0 = 1, (j+1)//4
                            t0 = (b + v0)//j
                            c2 = Yp//b; u0 = (c2 + w0)//j
                            assert (c2 + w0) % j == 0
                            assert K((u0, v0, w0, t0)) == p
                    if pd and m == 1:
                        # (13)
                        l = gcd(q, v); g = v//l
                        a, b, c, d = 4*t*g, q//l, x//l, Fr(k*l*l, 4*v)
                        assert d.denominator == 1
                        d = int(d)
                        assert p*B+1 == 4*a*b*d and a+b == B*c and X == a*c*d
                        assert ((p-1)//4) % g == 0
                        if ((p-1)//4) % a == 0:
                            assert ((B+1)//4) % a == 0
                            # K4 from static a, inverse b
                            v0, w0 = a, (B+1)//(4*a)
                            t0 = (b + v0)//B; assert (b+v0) % B == 0
                            c2 = ((p*B+1)//4)//b; u0 = (c2 + w0)//B
                            assert (c2+w0) % B == 0 and K((u0, v0, w0, t0)) == p
                            stats.setdefault('k4_13', 0); stats['k4_13'] += 1
    return stats

def check12(p, U, S):
    """(12) on general positive (3,2) prefixes (no mate condition): C>0 & paid => m==t or m>=5t-1"""
    cnt = 0; hit = 0
    for u in range(1, U+1):
        for v in range(1, U+1):
            Q = 4*u*v-1
            for w in range(1, U+1):
                B = 4*v*w-1; N = Q*w-u
                X, Y, D = (p+Q)//4, (p*B+1)//4, (Q*B-1)//4
                if Q % p == 0 or (Y*Y) % D: continue
                for s in range(1, S+1):
                    y = 4*s*N - p*B
                    if y <= 1: continue
                    C = (y-1)//4; assert (y-1) % 4 == 0
                    for t in range(1, S+1):
                        m = t*y - N
                        if m <= 0: continue
                        F, G = (u, v, w), (s, t)
                        if not rect_ok(p, F, G): continue
                        cnt += 1
                        assert m == t or m >= 5*t-1, (p, F, G, m)
                        if m == t: hit += 1
    return cnt, hit

if __name__ == '__main__':
    U = int(sys.argv[1])
    ps = [p for p in range(5, int(sys.argv[2])) if p % 4 == 1 and isprime(p)] + [int(a) for a in sys.argv[3:]]
    tot = {}
    for p in ps:
        st = scan(p, U)
        for kk, vv in st.items(): tot[kk] = tot.get(kk, 0) + vv
    print('primes', len(ps), 'U', U, tot)
```

Activation BFS (R8):

```python
"""Forward completion of a prefix (F,G) at prime p to an actual return (residue BFS + exact reconstruction)."""
import sys
from collections import deque
from indep import K, E, isprime, rect_ok, scan
from math import isqrt

def matrix(word):
    a, b, c, d = 1, 0, 0, 1
    for i, t in enumerate(word):
        if i % 2: b, d = b - 2*t*a, d - 2*t*c
        else: a, c = a + 2*t*b, c + 2*t*d
    return a, b, c, d

def complete(p, F, G, cap):
    i0, j0 = len(F), len(G)
    d = E(p, F, G, i0, j0); x = E(p, F, G, i0-1, j0); y = E(p, F, G, i0, j0-1)
    assert (x*y - p) % d == 0
    key0 = (d, x % (2*d), y % (2*d), i0 % 2, j0 % 2, (i0+j0) % 4)
    par = {key0: None}
    dq = deque([key0])
    goal = None
    while dq:
        key = dq.popleft()
        dd, xr, yr, ip, jp, sp = key
        if dd == 1 and ip == 0 and jp == 0 and sp == 0 and key != key0:
            goal = key; break
        # f step: d' = 2a dd - x, d' ≡ -x mod 2dd
        for side in (0, 1):
            r = (-(xr if side == 0 else yr)) % (2*dd)
            dn = r if r else 2*dd
            while dn <= cap:
                if dn % p:
                    if side == 0:
                        xn = dd % (2*dn); yn = ((p + dn*yr)//dd) % (2*dn) if (p+dn*yr) % dd == 0 else None
                        nk = (dn, xn, yn, 1-ip, jp, (sp+1) % 4)
                    else:
                        yn = dd % (2*dn); xn = ((p + dn*xr)//dd) % (2*dn) if (p+dn*xr) % dd == 0 else None
                        nk = (dn, xn, yn, ip, 1-jp, (sp+1) % 4)
                    assert None not in nk
                    if nk not in par:
                        par[nk] = (key, side); dq.append(nk)
                dn += 2*dd
    if goal is None:
        return None, len(par)
    path = []
    k_ = goal
    while par[k_] is not None:
        k_, side = par[k_][0], par[k_][1]
        path.append(side)
    path.reverse()
    # replay with actual values; record target labels
    keys = []
    k_ = goal
    while k_ is not None:
        keys.append(k_); k_ = par[k_][0] if par[k_] else None
    keys.reverse()
    Fw, Gw = list(F), list(G)
    for st, side in zip(keys[1:], path):
        dn = st[0]
        if side == 0:
            a = (dn + x) // (2*d); assert (dn + x) % (2*d) == 0 and a >= 1
            Fw.append(a); d, x, y = dn, d, (p + dn*y)//d
        else:
            a = (dn + y) // (2*d); assert (dn + y) % (2*d) == 0 and a >= 1
            Gw.append(a); d, x, y = dn, (p + dn*x)//d, d
    assert d == 1
    # solve last digits
    a0, b0, c0, d0 = matrix(Fw + [0]); A0, B0, C0, D0 = matrix(Gw + [0])
    # F last at even index => a=a0+2t b0, c=c0+2t d0 ; same for G
    assert len(Fw) % 2 == 0 and len(Gw) % 2 == 0
    t2 = (D0 - a0) // (2*b0) if b0 else None
    for t in range(1, 1):
        pass
    # brute-solve via linear equations
    sol = None
    for (bf, df_) in [(b0, d0)]:
        pass
    # equations: a0+2t b0 = D0+2T B0 ; p b0 = C0 + 2T D0' ... use direct search over the linear relations
    # a = a0+2t*b0, b=b0, c=c0+2t*d0, d=d0; A = A0+2T*B0, B=B0, C=C0+2T*D0, D=D0
    # need a==D, p*b==C, c==p*B, d==A
    if (D0 - a0) % (2*b0) or (A0 - d0) and (d0 - A0) % (2*B0): return 'nosolve', None
    t = (D0 - a0)//(2*b0); T = (d0 - A0)//(2*B0)
    Ff, Gf = Fw + [t], Gw + [T]
    a, b, c, dm = matrix(Ff); A, B, C, D = matrix(Gf)
    ok = (a, p*b, c, dm) == (D, C, p*B, A) and t >= 1 and T >= 1
    allpos = all(E(p, Ff, Gf, i, j) > 0 and E(p, Ff, Gf, i, j) % p for i in range(len(Ff)) for j in range(len(Gf)))
    return (ok, allpos, (len(Ff)+len(Gf)-2)//4, tuple(Ff), tuple(Gf)), len(par)

if __name__ == '__main__':
    print(complete(15289, (138, 1, 6), (28, 1), 15289)[0])
```

Drivers:
* R1/R2/R3: `python indep.py 40 400 3361 15289 2521 4801` and `python indep.py 32 5 401 641 881 929 1009 15289 3361`.
* R4 (`check12(p,14,40)`) and R5–R10: short loops over the functions above, as described in the table.
* R8: `act2.py 22 420`, which applies `complete(p,F,G,2p)` to every noncanonical (3,2) lift.
