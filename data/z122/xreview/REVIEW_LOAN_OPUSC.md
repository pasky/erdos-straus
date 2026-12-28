# REVIEW_LOAN_OPUSC — hostile cross-lab review of z122 LOAN round two

Reviewer: Claude Opus (author lab: Astra). Object: `notes/z122/LOAN.md` at `4f38616bf`, scoped to the R2 diff
`0cc1444e7..4f38616bf`: the §0 edits, the §6 retitle and the new §§7–10. There are no new scripts or data in the diff.
§§1–5 and the R1 fixes are taken as stated (separate reports). Only their **interfaces** are checked: §1.2, §2 rectangle
and retiming, §3 sign formula and (4).

**Verdict: ACCEPT-WITH-FIXES.** No CLAIMED proof and no major flaw. The §§7–10 deductions check line by line, and an
independent exact replay found no counterexample. The fixes are for form, scope and labels. **Triage:** BARRIER-SCOPED
/ METHOD (a conditional contradiction engine: "opposite exceptional loans at a minimum odd return ⇒ contradiction").
The supply is open. **STATUS delta:** none.

## 1. What R2 actually proves (restated)

Take an odd return P of degree r₀>1 and two exceptional loans on opposite tapes. Each loan is a target of shape (3) with
`j=−1` satisfying (5) in its positive-d orientation, or the reflection or exchange of one. Each is admitted on **some**
retiming of P. Then, after moving the loans along the middle street, or at most one letter into the last A-run, there is
a single retiming carrying both forward loan edges. Splicing then gives three directed returns of total winding r₀+2,
hence a strictly cheaper odd return. At a minimum odd return this is a contradiction. Nothing supplies the loans (§10,
"Outstanding bridge"). §0's Scope says so correctly.

## 2. Line-by-line audit

**§7 / (5)–(7).** Checked by hand and replayed exactly (T1 below):
* (6) follows from (4).
* The reversal dictionary is right: `u↔w, S↔Z, n↔h, E↔W, R↔q, d→−d, i→v−i`.
* `m₀=(v−i)W−Z=S−iE+k`.
* N is the relative matrix at the tail: `N=(A^S B^n A⁻¹)⁻¹ H A^u B^i` (exact SL₂ equality).
* `x₀=N⁻¹(0)=k/(2d)` and `x₁=N⁻¹(1)=B₀/A₀`.
* `x₁=2i−Y`, or `Y−2(v−i)` after reflection. The second form uses `Y₀+Y_cur=2v`, which is equivalent to `q−R=4vd`.
* From Y>2v/3: `R+4S>2Z+4vd` and `R>2vd`, hence `k>2|d|`. Also `Y<2v`.
* The reflected bound `x₁>−1` holds because the loan slit must meet the open f quadrangle. This is valid because both
  the tail and the head cells are available.

**Orientation signs.** `det M=−p`, so the real boundary map is decreasing. My cyclic-order check: f slit (0,1) and g slit
`C⁻¹(0),C⁻¹(1)` cross transversally. A shared ideal endpoint would make one of the four cells empty. Under a decreasing
map, `C⁻¹(0)∈(0,1)` forces `C(0)∈(0,1)`, and likewise for 1. With an increasing map the types would swap. So §8's warning
is correct and its dichotomy is right. `C_f=pC⁻¹=−adj C` gives `C_f⁻¹∼C` projectively. Diagonals are exchanged up to
sign. The replay found **no** mixed crossing type in any configuration, relaxed classes included.

**§8 conflict and 0–0.**
* Case split: the conflicting cases are exactly (a) `k≤i, j≤l` and (b) `k≥i+1, l+1≤j`. (b) maps to (a) under reversal
  (indices checked). The class is closed under reflection.
* `(0,1)∪(−∞,−1)` is invariant under positive words, with the first letter selecting the piece. Checked.
* `|(NU)₁₁|=2|d|/|β|` with `|β|≥1`. Checked: the top row is `(2d/β)(1,−z)` by `det U=1`.
* Bottom row after `B^a`: `(−W, 2(S₀+(a−(v−i))W))`, and `a≥v−i+1` from `x₀<−2(v−i)−v`.
* The dominance growth is monotone, and the two-sided contradiction is `|d_f|>2|d_g|>4|d_f|`. Correct.
* The replay confirms the hypotheses carry weight. When **Y>2v/3 is dropped** (`RELAX=1`, p≤600), 0–0 rectangles appear
  (2 cases). Dropping only `W>2d` produced none in that range.

**§9.**
* B-strip: `a>0` forces positive d, and `i+a≤v`. Moving the A⁻¹ across the B's is legitimate. The target's own tile
  paths are reduced, so they are tree geodesics, and §2's interval/retiming property applies to signed walks verbatim.
  Both new cells match P's rectangle cells, letter by letter (B's on the same tile).
* (10) is checked, including `i≥1` in the positive-d case.
* (11): every branch is checked:
  * `i≥2`: `B₀<(R+2S)/(2i−1)≤5L/9`.
  * Reflected with `t≥1`: same bound.
  * `t=0` gives `v=1`.
  * Positive d with `i=1<v`: forces `v=2`, then the `n≥2` and `n=1` sub-cases.
  * Terminal identities: `k=q`, `L=(q+R)/2` (odd), `A₀=L+S+Z`, `S+Z≤(L+1)/2`, `nS≥Z` in both signs, and
    `k+2L−2B₀=R−4Z≥−1`.
* (12): the row recursions `t=L+(2a−1)k`, `k′=2bt−k`, `L_new=(2b−1)t−k` are checked. So is the root-location argument
  for `B′≤B₀`, which is strict if any B occurs.
* Exclusions: ordinary sides give a ratio product > 1. Terminal non-`(AB)^s` gives `(28/15)(2/3)>1`. Mixed s fails via
  `K≥2B₀−1>2B′` against `K=k<2L=2B′`. All correct.
* Both-empty resolution is valid. The moved f target, one letter into `A^w`, is realizable in the replayed instances.
  Its backward position `u+v+1` lies in the target's own valid set.

**§10.**
* The four vertex images of the terminal `N_g` are all <1. The relevant fact is `W−2Z=L+A₀−B₀>L`.
* Hence `N_g(Q0)⊂{Re<1}`, which is disjoint from the B-predecessor tile `Q0+2`.
* Going up the left edge of the rectangle really produces that B entrance when `b≥1`. Correct.
* Replay: on every terminal loan found (v=i=1, m₀=−Z), all four images are <1 and `B·N` is unavailable.

**Odd descent.**
* `P₀V₁, U₁P₁V₂, U₂P₂` are nonempty directed O-returns.
* Winding is an integral edge cochain (EISEN §10). So the total is `r₀+2`, and the parity count gives a cheaper odd
  return.
* Rigorous, given two distinct occurrences on one retiming (opposite tapes).

## 3. Challenges and observations (none breaks the result)

* **O1 (simplification; partial redundancy).** At a *minimum* odd P, the §10 descent is not needed. A single-edge target
  is a single contiguous stretch, so §1.2 forces its edge to be the **unique** unmarked occurrence on that retiming. Two
  opposite single-edge loans on one retiming therefore contradict §1.2 at once, for every r>1 and not only r=3. The real
  new content of R2 is therefore the **synchronization** (§§8–9) plus the §10 non-physicality. The descent adds only the
  non-minimal odd case. The note should say so. It is also a good internal consistency check between §1 and §10.
* **O2 (vacuity risk).** The class is genuinely inhabited. Exceptional loan positions with available tail and head exist
  at, for example, p=89, 109, 149, 421, 809, … Targets are realizable as full walks (checked at 109 and 809). Conflict
  rectangles occur. But whether **any** odd return P, minimal or not, admits an opposite pair was not tested. At a
  minimum odd P the theorem says never. So the hypothesis may be rare or empty in exactly the situation of interest.
  Strategically the whole weight moves to supply (§10 bridge). §1.2 already tells you what supply must look like: each
  loan edge must be the unique unmarked edge of its retiming. A supply route has to explain why this unique unmarked
  edge would appear on **both** tapes on different retimings.
* **O3 (dependence).** §8 rests on §2's rectangle and "ordered visits" claims, applied to cells from **different**
  retimings and to signed targets. I accept §2 as stated per scope. The argument is only as strong as that R1 item.
* **O4.** In every one of the 9 exact conflicts found, the configuration is 1–1 and both words are empty after the strip.
  In each conflict seen, it is the same reflected terminal loan used on both tapes. So the s≥1 branch of §§9–10 is only
  tested through the §10 lemma itself, never by an actual configuration.

## 4. Required fixes (form and labels)

1. **§0 Label:** list R2's real inputs. §§7–10 are PROVED relative to §2 (rectangle/retiming geometry), EISEN §§8,10
   (realization, edge cochain), SPLICE §1 (relative states, exchange, reversal) and MINWIND §5. They do *not* use ORDER
   or THREE, which are cited only for provenance. Say this explicitly.
2. **§7 links:** `[ORDER](ORDER.md)` and `[THREE](THREE.md)` do not exist at `4f38616bf` (the tree has only `LOAN.md` in
   `notes/z122/`). Keep the pins and note that the targets are on other lane branches, or fix the links at integration.
3. **Notation clashes:**
   * §8's local grid indices `i,j,k,l` collide with the loan position i and `k=R+4id`, which are both used again in §§9–10.
   * In §10, `(AB)^a,(AB)^b` reuses a, the strip length.
   * In §9, K (`|C₁₂|`) clashes with the "K=1 shape".

   Rename them, e.g. grid `(α,β),(γ,δ)` and `(AB)^{s_g},(AB)^{s_f}`.
4. **§10 / Theorem:** add O1. At a minimum odd P the contradiction already follows from §1.2 once the loans are
   synchronized, so the descent matters only for non-minimal P. Retitle §7 ("two retimings suffice" is unclear), e.g.
   "Opposite exceptional loans synchronize".
5. **§7 class definition:** state explicitly that the class is closed under reflection and exchange, and that "admits"
   needs only an available tail and head of the loan edge plus target realizability. This is all §§8–10 use.
6. **Review line** in §0: still "none". Update it to cite the R2 reviews.

## 5. Replay and coverage

Script (embedded below; not committed separately): exact integer SL₂ arithmetic in Python, run with `uv run --offline
--no-project`, `ulimit -v ≤4 GB`, timeout ≤1800 s, at most two processes, under 1 GB in practice.
* Sanity checks:
  * The overlap test reproduces all Type II tape pairs as grid-realizable at p=109, 113, 409.
  * Every reachable cell has entries ≤p.
* **T1:** enumerates all (3)-shapes with `j=−1` and verifies `HF=GH`, (4), (6), (7), the N formula, x₀/x₁ and
  `k>2|d|`. It also checks the §7.1 orientation facts on every loan position with an available tail and head, and the
  §10 lemma on terminal loans.
  * Bounds are `S,Z,nS,hZ≤p`, all primes `p≡1 (4)` up to 1777. They are `≤2p` up to 700; the two bounds agree there, and
    `≤4p` at 89, 109, 229, 233.
  * This bound is heuristic, justified by entries ≤p. It is **not** proved exhaustive.
* **T2:** for every pair (g-loan tail, exchanged f-loan tail) it finds every positive X, Z′ with `N_g X N_f Z′`-compatible
  `C` and a fully available rectangle. It then classifies crossing type, strip, terminal/ordinary and s.
  * Exact class: 9 conflicts (p=109, 149, 421, 809, 821, 1117, 1213, 1409, 1597). All are 1–1 with both words empty.
    There were no 0–0, mixed, ordinary or s≥1 cases, and no strip violation.
  * Relaxed: dropping Y>2v/3 gives 0–0 cases; dropping both hypotheses (p≤400) gives 20.

**Not checked:**
* §§1–6 proofs, including §2's rectangle lemma.
* Existence of actual returns P admitting opposite loans.
* Primes above 1777.
* Exhaustiveness of the shape bound.
* Priority.

<details><summary>scripts/review_loan_r2_opusc.py (as run)</summary>

```python
#!/usr/bin/env python3
"""Independent replay for the Opus-C review of z122 LOAN R2 (§§7–10, pin 4f38616bf).

Conventions (SPLICE §1): A=[[1,0],[2,1]], B=[[1,-2],[0,1]], H=[[0,1],[p,0]], return HF=GH,
relative state M=Y^{-1} H X, f-advance M->M L, g-advance M->L^{-1} M, exchange M->pM^{-1}=-adj M.
A cell is available iff the open ideal quadrangles Q0 and M(Q0) overlap (Q0 vertices -1,0,1,oo).

Checks:
 T1  enumerate all (3)-shapes with j=-1 (both signs of d) at p, verify HF=GH, (4),(6),(7),
     N formula, x0,x1 formulas, k>2|d|, and §7.1 orientation facts on available loans.
 T2  local §8-§10 test: every conflict rectangle between a g-loan tail N_g and an exchanged
     f-loan tail N_f (C=N_g X, pC^{-1}=N_f Z', whole rectangle available) is classified;
     the note predicts 1-1 crossing only, and after the §9 B-strip both words empty.
"""
import sys
from fractions import Fraction as Fr
from math import gcd

def mul(X, Y):
    return ((X[0][0]*Y[0][0]+X[0][1]*Y[1][0], X[0][0]*Y[0][1]+X[0][1]*Y[1][1]),
            (X[1][0]*Y[0][0]+X[1][1]*Y[1][0], X[1][0]*Y[0][1]+X[1][1]*Y[1][1]))
def Apow(a): return ((1,0),(2*a,1))
def Bpow(b): return ((1,-2*b),(0,1))
I2 = ((1,0),(0,1))
def adj(M): return ((M[1][1],-M[0][1]),(-M[1][0],M[0][0]))
def exch(M): a=adj(M); return tuple(tuple(-x for x in r) for r in a)
def word(lst, start='A'):
    """list of exponents alternating starting with letter start"""
    M = I2; L = start
    for e in lst:
        M = mul(M, Apow(e) if L == 'A' else Bpow(e))
        L = 'B' if L == 'A' else 'A'
    return M

# projective points: (num, den) normalized; den=0 is oo
def img(M, pt):
    x, y = pt
    a = M[0][0]*x + M[0][1]*y; b = M[1][0]*x + M[1][1]*y
    if b < 0: a, b = -a, -b
    if b == 0: return (1, 0)
    g = gcd(a, b); return (a//g, b//g)
def key(pt):  # total order on RP^1 with oo last
    return (1, 0) if pt[1] == 0 else (0, Fr(pt[0], pt[1]))
Q0 = [(-1,1),(0,1),(1,1),(1,0)]
def in_closed_arc(x, a, b):
    """x in closed arc from a increasing (with wrap through oo) to b"""
    kx, ka, kb = key(x), key(a), key(b)
    if ka <= kb: return ka <= kx <= kb
    return kx >= ka or kx <= kb
def separated(P1, P2):
    s = sorted(P1, key=key)
    for t in range(len(s)):
        a, b = s[t], s[(t+1) % len(s)]
        if all(in_closed_arc(x, a, b) for x in P2): return True
    return False
_avail = {}
def avail(M):
    r = _avail.get(M)
    if r is None:
        P2 = list({img(M, v) for v in Q0})
        r = len(P2) == 4 and not separated(Q0, P2) and not separated(P2, Q0)
        _avail[M] = r
    return r

def shapes(p, cmax=3):
    """all (3) shapes j=-1: F=A^u B^v A^w, G=A^S B^n A^-1 B^h A^Z with HF=GH"""
    out = []
    H = ((0,1),(p,0))
    for S in range(1, cmax*p+1):
        for n in range(1, cmax*p//S + 1):
            R = 4*n*S - 1
            for Z in range(1, cmax*p+1):
                if (S+R) % p == 0: continue
                if Z % p == 0: continue
                q0 = (-R*Z * pow(S+R, -1, p)) % p
                h0 = ((q0+1) * pow(4*Z, -1, p)) % p
                h = h0 if h0 > 0 else p
                while h*Z <= cmax*p:
                    q = 4*h*Z - 1
                    num = R*Z + q*S + R*q
                    assert num % p == 0
                    v = num // p
                    t = n + h + 4*n*h
                    if (t*Z - n) % v == 0 and (t*S - h) % v == 0 and (h*Z - n*S) % v == 0:
                        u = (t*Z - n)//v; w = (t*S - h)//v; d = (h*Z - n*S)//v
                        if u > 0 and w > 0:
                            F = word([u, v, w]); G = word([S, n, -1, h, Z])
                            assert mul(H, F) == mul(G, H), (p, u, v, w, S, n, h, Z)
                            out.append(dict(u=u,v=v,w=w,S=S,n=n,h=h,Z=Z,d=d,R=R,q=q))
                    h += p
    return out

TERM = [0]
RELAX = 0   # 0: exact (5); 1: drop Y>2v/3; 2: drop W>2d; 3: drop both
def exceptional(s):
    """(5) on the positive-d orientation"""
    if s['d'] > 0:
        u,v,w,S,n,h,Z,d,R,q = (s[k] for k in 'u v w S n h Z d R q'.split())
    elif s['d'] < 0:
        u,w,S,Z,n,h,R,q = s['w'],s['u'],s['Z'],s['S'],s['h'],s['n'],s['q'],s['R']
        v = s['v']; d = -s['d']
    else:
        return False
    p_ = None
    W = 4*w*Z - s['p']
    c1 = W > 2*d or RELAX in (2, 3)
    c2 = 3*(R+2*S) > 2*v*(W+2*d) or RELAX in (1, 3)
    return c1 and c2

def T1(p, shp, log):
    H = ((0,1),(p,0))
    loans = []
    nexc = 0
    for s in shp:
        s['p'] = p
        u,v,w,S,n,h,Z,d,R,q = (s[k] for k in 'u v w S n h Z d R q'.split())
        E = 4*u*S - p; W = 4*w*Z - p
        # (4) and (6)
        assert v*p == R*Z + q*S + R*q and d == p*n - R*u == q*w - p*h and q - R == 4*v*d
        assert E == W + 4*d and u == n*E + d and w == h*W - d and v*W == R+S+Z and v*E == q+S+Z
        if not exceptional(s): continue
        nexc += 1
        # positive-orientation Y
        if d > 0: R0,S0,W0,d0 = R,S,W,d
        else: R0,S0,W0,d0 = q,Z,E,-d
        Y0 = Fr(R0+2*S0, W0+2*d0)
        if not RELAX: assert Y0 < 2*v and R0 > 2*v*d0
        for i in range(0, v+1):
            k = R + 4*i*d; m0 = (v-i)*W - Z
            assert m0 == S - i*E + k
            N = ((2*d, -k), (-W, -2*m0))
            Gp = mul(mul(Apow(S), Bpow(n)), Apow(-1))
            Nd = mul(adj_inv(Gp), mul(H, mul(Apow(u), Bpow(i))))
            assert Nd == N, (s, i, Nd, N)
            if not RELAX: assert k > 2*abs(d)
            A0 = W + 2*d; B0 = k - 2*m0
            x1 = Fr(B0, A0)
            if d > 0: assert x1 == 2*i - Y0
            else: assert x1 == Y0 - 2*(v-i)
            head = mul(Apow(-1), N)
            if avail(N) and avail(head):
                x0 = Fr(k, 2*d)
                if not RELAX:
                    if d < 0: assert x0 < -1 and x1 > -1, (s, i)
                    else: assert x0 > 1 and 2*i - 1 < Y0
                if s['v'] == 1 and i == 1:   # §9 terminal shape; §10 lemma: B-entrance cell never available
                    assert m0 == -Z
                    assert all(key(img(N, pt)) < key((1, 1)) for pt in Q0), (s, i)
                    assert not avail(mul(Bpow(1), N)), (s, i)
                    TERM[0] += 1
                loans.append(dict(s=s, i=i, N=N, k=k, m0=m0, A0=A0, B0=B0, W=W, E=E))
    log.append(f"p={p}: shapes={len(shp)} exceptional={nexc} available loan positions={len(loans)}")
    return loans

def adj_inv(M):  # inverse of SL2 integer matrix
    return ((M[1][1], -M[0][1]), (-M[1][0], M[0][0]))

def reach(N, maxlen=60):
    """all positive f-words X from tail N with cells N X' and A^-1 N X' available for all prefixes,
    and also the final A-step cells (column i+1). returns list of (Xletters, C)."""
    out = []
    Ai = Apow(-1); Am = Apow(1); Bm = Bpow(1)
    stack = [((), N)]
    while stack:
        X, C = stack.pop()
        CA = mul(C, Am)
        if avail(CA) and avail(mul(Ai, CA)):
            out.append((X, C))
        if len(X) >= maxlen: continue
        for L, Mm in (('A', Am), ('B', Bm)):
            C2 = mul(C, Mm)
            if avail(C2) and avail(mul(Ai, C2)):
                stack.append((X + (L,), C2))
    return out

def letters_mat(X):
    M = I2
    for L in X: M = mul(M, Apow(1) if L == 'A' else Bpow(1))
    return M

def rect_ok(Ng, X, Z):
    """full rectangle: columns 0..|X|+1 along X A, rows 0..|Z|+1 along Z A (g side via left mult).
    Cell (x,y) with y measured from row j: M(x,l)=Ng X_x ; M(x,y)= Zsuf(y..l) M(x,l)."""
    XA = list(X) + ['A']
    cols = [Ng]
    for L in XA: cols.append(mul(cols[-1], Apow(1) if L == 'A' else Bpow(1)))
    # rows below l: M(x,y) = Z[y:] * M(x,l)
    Zl = list(Z)
    for x, Mx in enumerate(cols):
        if not avail(mul(Apow(-1), Mx)): return False
        acc = Mx
        for L in reversed(Zl):
            acc = mul(Apow(1) if L == 'A' else Bpow(1), acc)
            if not avail(acc): return False
    return True

def side_info(loan, U):
    """§9 data on one side: returns dict with crossing type flags, strip a, terminal/ordinary, s"""
    N = loan['N']; C = mul(N, letters_mat(U))
    Ci = adj_inv_det(C)
    return C

def adj_inv_det(C): return adj(C)

def proj_in01(M, pt):
    x = img(M, pt)
    return x[1] != 0 and 0 < Fr(x[0], x[1]) < 1

def T2(p, loans, log, maxlen=60):
    H = ((0,1),(p,0))
    # index exchanged-frame f-loan reach by D = N_f Z'
    reachD = {}
    reaches = []
    for li, L in enumerate(loans):
        r = reach(L['N'], maxlen)
        reaches.append(r)
        for Zw, D in r:
            reachD.setdefault(D, []).append((li, Zw))
    stats = dict(conf=0, cross00=0, cross11=0, other=0, strip_bad=0, both_empty=0, s_pos=0, mixed=0,
                 nonAB=0)
    examples = []
    for gi, Lg in enumerate(loans):
        for X, C in reaches[gi]:
            D = exch(C)
            for fi, Zw in reachD.get(D, []):
                if not rect_ok(Lg['N'], X, Zw): continue
                stats['conf'] += 1
                Lf = loans[fi]
                Cinv = adj(C)  # projectively C^{-1}
                g0 = proj_in01(Cinv, (0,1)); g1 = proj_in01(Cinv, (1,1))
                f0 = proj_in01(C, (0,1)); f1 = proj_in01(C, (1,1))
                if g0 and f0 and not g1 and not f1: stats['cross00'] += 1; examples.append(('00', gi, fi, X, Zw)); continue
                if not (g1 and f1 and not g0 and not f0): stats['other'] += 1; examples.append(('??', gi, fi, X, Zw)); continue
                stats['cross11'] += 1
                res = []
                for Lx, U in ((Lg, X), (Lf, Zw)):
                    a = 0
                    while a < len(U) and U[a] == 'B': a += 1
                    s = Lx['s']; inew = Lx['i'] + a
                    if a > 0 and (s['d'] < 0 or inew > s['v']):
                        stats['strip_bad'] += 1; examples.append(('strip', gi, fi, X, Zw))
                    Ur = U[a:]
                    terminal = (s['v'] == 1 and inew == 1)
                    isAB = (len(Ur) % 2 == 0 and all(Ur[2*t] == 'A' and Ur[2*t+1] == 'B' for t in range(len(Ur)//2)))
                    res.append((terminal, isAB, len(Ur)//2 if isAB else None, len(Ur)))
                if not (res[0][0] and res[1][0]): stats['other'] += 1; examples.append(('ordinary', gi, fi, X, Zw, res)); continue
                if not (res[0][1] and res[1][1]): stats['nonAB'] += 1; examples.append(('nonAB', gi, fi, X, Zw, res)); continue
                if res[0][3] == 0 and res[1][3] == 0: stats['both_empty'] += 1
                elif res[0][3] > 0 and res[1][3] > 0: stats['s_pos'] += 1; examples.append(('spos', gi, fi, X, Zw, res))
                else: stats['mixed'] += 1; examples.append(('mixed', gi, fi, X, Zw, res))
    log.append(f"p={p}: T2 {stats}")
    for e in examples[:5]: log.append(f"   example {e}")
    return stats

if __name__ == '__main__':
    lo, hi = int(sys.argv[1]), int(sys.argv[2])
    cmax = int(sys.argv[3]) if len(sys.argv) > 3 else 2
    RELAX = int(sys.argv[4]) if len(sys.argv) > 4 else 0
    def isprime(n): return n > 1 and all(n % r for r in range(2, int(n**.5)+1))
    tot = {}
    for p in range(lo, hi+1):
        if p % 4 != 1 or not isprime(p): continue
        log = []
        _avail.clear()
        shp = shapes(p, cmax)
        loans = T1(p, shp, log)
        st = T2(p, loans, log)
        for k_, v_ in st.items(): tot[k_] = tot.get(k_, 0) + v_
        print("\n".join(log), flush=True)
    print("TOTAL", tot, "terminal loans checked for §10:", TERM[0])
```
</details>
