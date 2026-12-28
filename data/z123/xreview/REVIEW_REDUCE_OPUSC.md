# REVIEW_REDUCE_OPUSC — hostile cross-model review of REDUCE R2 (§§7–10) at `e30616671`

Reviewer: Claude Opus (side agent z123-rreducec), reviewing Astra's work. Written in an isolated worktree. No edits to the work.

## 0. Verdict

**ACCEPT-WITH-FIXES** for the second-round text, i.e. `git diff a012ff221..e30616671 -- notes/z123/REDUCE.md`: the §0 R2 lines and screen row, and §§7–10.

* No major flaw, no CLAIMED proof. The stability theorem of §7 holds as a **qualitative, local** statement at rational centers C with a same-type match. I checked §§7–9 line by line, and numerical replays found no counterexample (§3 below). The §10 counterexample is correct, and it is sharp in exactly the way the note says.
* The fixes required are of form and scope (§2). One is an actual slip in §10: the prime-approximation recipe aims at the wrong matrix entry. It is harmless after correction.
* Interface for FREEFORM R2 (CLAIMED p^ε, which uses REDUCE §§7–9 at `e30616671`): the statement used there is what §§7–9 prove. The FREEFORM uses I spot-read are the h lower bound, port and pairing stability on the closed remaining bands, and compactness of the active points with the opposite point in the open quadrangle (§8). See §4 for what is **not** supplied.
* Triage: the lemma is a load-bearing **input** to a CLAIMED result, not a barrier. I propose "METHOD lemma (no STATUS row); §10 = METHOD-CX". STATUS delta: none. That agrees with the note.

Coverage: §§7–10 in full, the §0 R2 lines and the R2 screen row. Interfaces with UNWIND §2 (phase, horoball signs, arc (3), h≤1/(2√D)) and EISEN §8 (slits, colors, crossing directions) were checked by reading. **Not checked:** §§1–6 (separate reports; R1 is unchanged except the relabelled §0 line), FREEFORM itself (only its citations of REDUCE were read), and the prime-level realizability claim in §10 ("simultaneous chart construction … applies to these matrices too"). The Kloosterman count was checked only at the level of its main and error terms.

## 1. Line-by-line audit of §§7–9 (substance)

**§7 setup.**
* Each nonempty port is a single segment: a geodesic meets an open convex set in a connected set. OK.
* Along every displayed side, the side's own B equals `log t` exactly. The two endpoint horoballs cover the side, and no other vertex horoball meets it. Replayed to 4e-16.
* "Only four vertex heights can exceed 1": nonvertical Farey sides have height ≤1/2. OK.
* High ⇒ opposite signs and both heights >10. With the same sign, |b₀| = log(product) > log D > R. With opposite signs, each height is ≥ √D·e^{−R/2} > 10. OK.
* For ordered pairs, `product = sin²θ/h²`, so "high" already forces h<1/√D. The extra cutoff 1/(2√D) is UNWIND's, so it is consistent.

**Type check.** Correct, and in fact sharper than stated:
* Odd det: L mod 2 permutes the three colors. Each slit has exactly one color-1 end. So either every match keeps color 1 (opposite arrows) or every match moves it (aligned arrows).
* Even det: L mod 2 has rank 1. On a matched slit exactly one end has the kernel color, and the non-kernel end goes to the image-line color. I replayed both case splits (kernel = 1 and kernel ≠ 1) by hand.
* Hence every primitive rational C falls in exactly one of three classes: **all matches opposite**, **all matches aligned**, or **no match**. Census over 1681 random L with entries ≤4 and slits with entries ≤6: 655 / 963 / 63, never mixed.
* Example of "no match": L=diag(1,2). The kernel color is 0 and the image line is ∞, so no slit maps to a slit.
* The note's "no type preservation at arbitrary cusps" caveat is correct.

**§8 exceptional list and finiteness.**
* Cusp ratio: with transition `[a,b;0,d]` the height ratio is exactly d², so the value is ±log d² with the f sign. OK.
* A coincident side with opposite arrows has constant phase, since the two unit-speed B's cancel. OK.
* Side formula: in the other chart, the vertex height at `z=it` is `t/(c²t²+d²)`. On each piece the phase `log t ± log(t/(c²t²+d²))` has derivative `2d²/(t(c²t²+d²))` or `2c²t/(c²t²+d²)`. It is therefore strictly increasing unless d=0 or c=0, and those are exactly the shared-endpoint plateaus. OK.
* Product D cannot hold identically, and h cannot equal 1/(2√D): squares of normalized entries are rational and D is transcendental. OK.

**Escape calculation.** I re-derived it:
* `Re w = [(ax+b)(cx+d)+acY²]/((cx+d)²+c²Y²)`. If this is bounded, with |a| ≫ 1 and c→0, then c²Y² < 1 eventually and |c|Y² ≪ 1. Hence `|cz+d|² → d²`, and the phase tends to ±log d². The same-sign case would give ±∞.
* The vertex identification uses joint continuity of the action on the closed disk. The closure of P meets ∂ℍ only at its four vertices. This is implicit in the note and true.
* This one calculation also disposes of the "intermediate regime" worry. On a degenerating wedge between two nearly coincident sides of adjacent tiles, the overlap reaches only to heights Y ≪ |c|^{-1/2}, and there the phase is still log d² + o(1). For the sides of an opposite coincidence, log d² equals the plateau constant.

**Port stability.**
* Limits of active points lie in a compact set by the escape calculation. A limit point on the other quadrangle's boundary is a coincidence or a transverse crossing (two geodesics in ℍ), and both have excluded phases.
* Bracketing gives the converse direction.
* A plateau at M_i requires M_i·v = w exactly. Closedness then gives C·v = w, so the plateau value tends to an excluded cusp ratio.
* The in/out label depends only on the side. OK.
* Remark: the "if the limiting height equals 1 … piece boundary" sentence is not actually needed, because the plateau value is already a cusp ratio. However, §8 lists piece boundaries only as "one may include". Fix F2.

**§9 pairing.**
* Boundary trace: the phase is continuous at finite vertices and has equal limits at shared ideal vertices. Upcrossings correspond to out-ports and downcrossings to in-ports, with the cell on the left. In the replay, the per-side in/out labels follow from that orientation. **0 balance violations in 4140** (C, u) and (C+10⁻³, u) samples.
* High classification is stable because:
  * high points have both heights >10;
  * product = D and h = cutoff are excluded;
  * h_C = 0 on a bounded high point gives phase ≈ ±log d², which is excluded.
* For one ordered cusp pair, the high level set in the cell is the semicircle restricted to an intersection of three θ-intervals. The real parts in the two charts are monotone in opposite senses, and at height >10 only the verticals bound P. So the set is a single interval with at most two port ends. If both ends are high ports, they are paired, and this is determined by port data alone. OK.
* Observation: for centers with det L < 4D no positive cusp determinant is below the cutoff, because normalized h ∈ ℤ/√det L. Near such centers, band-phase high ports therefore do not occur at all. This is consistent with item 2's "or any positive constant".

**Degeneracies the director asked about.**
* *Exact cusp.* At C a shared opposite-sign cusp gives a **2-D** plateau, since the phase is ≡ ±log d² wherever both heights exceed 1. That value is excluded. Same-sign shared cusps push the phase to ±∞ and are harmless.
* Prime charts that themselves share a cusp, or a common slit (EISEN common slits), with c=0 exactly have their plateau or cusp ratio converge to C's. A coincidence at M forces the same coincidence at C, by closedness over the finite 4×4 side list. OK.
* *Stabilizers.* Take C=S: z↦−1/z, which maps P to itself. All four sides coincide with opposite arrows, the plateau constants are 0 and the cusp ratios are d²=1. At C there are no ports. In four perturbations of size 10⁻³, every active phase range lies within 0.002 of 0, exactly as the theorem predicts.
* Side remark: b₀ ≡ 0 on the 2-D region outside all horoballs in both charts, for every M. This is harmless for ports (no side is outside its own horoballs). However, the "level set" at u=0 is fat; FREEFORM's level-cycle language should only ever use ports.
* *Side-limit orientation.* For an opposite coincidence with both interiors on the same side, perturbation makes one of the two sides a port, but only near the excluded plateau or cusp-ratio phases. For an opposite coincidence of adjacent tiles, the cell at C is empty and stays inactive on the band. Both cases replayed (§3).

## 2. Required fixes (by location)

* **F1 (§10, second paragraph; actual slip).**
  * The target is `[1,ε;0,1]C = [−ε,1+ε;−1,1]`, so d should be taken near **√p**, not near (1+ε)√p. Then b = (ad−p)/c ≈ (1+ε)√p automatically.
  * The recipe as written lands near `[−ε,1+ε+ε²;−1,1+ε] = [1+ε²,ε;ε,1]·C`. That is at distance ≍|ε| from the intended perturbation, so it is *not* "in the indicated neighborhood by continuity".
  * Replay: at ε=−0.05 the miswritten matrix happens to give the same port set at u=0, but that is luck, not the stated argument.
* **F2 (§8 third bullet).** Make "one may include those values as well" definitive: piece-boundary phases (side points with the other height exactly 1) **are** in the exceptional set. §8 Port stability refers to them as "also excluded".
* **F3 (terminology).** "Aligned" is used in two senses:
  * The §7 title "rational limits of aligned slits" means coincident slits with opposite arrows.
  * §10 "aligned arrows" means the forbidden same-direction case.
  * FREEFORM's "aligned pair" means the good, opposite near-coincidence.
  
  Retitle §7 as "… of matched slits" and reserve "aligned" for same-direction arrows.
* **F4 (§7 hypothesis; scope sharpening, recommended).**
  * Record the trichotomy: all-opposite, all-aligned or no-match.
  * The proof needs only that **no displayed coincidence has aligned arrows**. So the theorem holds equally at rational C with no match at all.
  * Say explicitly that the hypothesis is invariant under *level-two* changes on both sides but **not** under general SL₂(ℤ) recentering, which permutes colors. FREEFORM's marked-lattice device exists for exactly this reason.
* **F5 (§7 "Only generic levels are used below").** State that for M near C every phase in the closed band is automatically generic for M. Item 1 gives the uniqueness of active points, and §9 shows that no port end, product-D side point or plateau has a band phase. Otherwise the theorem's "u in the remaining closed band" and this sentence look inconsistent.
* **F6 (§0 R2 label/triage).**
  * Add EISEN §8 (slits, colors, crossing directions) to the "rel." list.
  * Give FREEFORM a path, since it is credited for the type check.
  * Replace "BARRIER-SCOPED" with "METHOD lemma (input to FREEFORM R2, CLAIMED); §10 METHOD-CX".
  * "Review: none" can now point to this file.
* **F7 (§10, last sentences).** Either cite the claim that every integral det-p matrix with b,c even and a,d≡1 (4) is an actual relative chart (Hecke double coset for the level-two group, or THREE §8 for general rows), or label it a sketch. It is not needed for the real counterexample, only for "even along actual prime-level charts". I did not check it.

## 3. Independent replays (all ≤10 s, one process, `ulimit -v 2000000`, script in Appendix)

| check | result |
|---|---|
| own B = log t on the 8 sides (f arrows to color 1, g away) | max error 4.4e-16 |
| §10 C=[0,1;−1,1] at u=0 | no ports at C. ε<0: f(0→1) active, g(1→∞) not; ε>0: reversed. Identical at ε=±10⁻³ and ±10⁻⁵ |
| §10 persistence, 600 phases in [−3,3] | mismatches with C: 600/600 at δ=10⁻²…10⁻⁵, both signs |
| §10 recipe as written (ε=−0.05) | lands at `[1+ε²,ε;ε,1]C`, distance 0.05 from target (F1) |
| type trichotomy | 655 opp / 963 aligned / 63 none; never mixed |
| stability at rational centers with a displayed coincidence | opposite type: mismatches out of 600 phases over δ=10⁻²,10⁻³,10⁻⁴,10⁻⁵ were (3,0,0,0), (2,0,0,0), (9,0,0,0), (3,0,0,0), (3,0,0,0), (4,0,0,0), (5,1,0,0), (0,0,0,0). Aligned type: constant (600, 422, 351, 600) |
| C=S stabilizer | all active ranges within 0.002 of the excluded phase 0 |
| §9 in/out balance | 0 violations in 4140 samples |

Caveat: these are float samplings of the 8 port intervals (bisection for the ends, log t ∈ [−30,30]) at small-entry centers. They test the lemma's statements; they do not prove them.

## 4. Interface: what the lemma does not supply

These limits are stated or implicit in the note. They matter for the CLAIMED p^ε use.

1. **Qualitative only.** The matrix neighborhood depends on the deleted phase holes, with no modulus. This suffices for FREEFORM as written, which fixes the holes, then L, then lets p→∞. It would **not** suffice if holes or radii were to shrink with p.
2. **Only the finite listed rational centers.** Nothing is claimed at irrational limits. For any real M carrying a displayed slit onto a slit *with aligned arrows*, the §10 mechanism works verbatim: compose C with the hyperbolic flow along that slit. The literal ports then jump on a fixed phase interval. These M form finitely many 1-parameter curves per displayed side pair.
3. **Prime charts do approach aligned configurations.** §10 shows this, and by equidistribution heuristics a fixed proportion of cells land in any fixed neighborhood. Port data near those curves is unstable on fixed phase intervals. Any downstream compactness argument must therefore enter "blocks" **only** near ℒ-type (matched, opposite) centers, and must treat everything else by other means. FREEFORM appears to do exactly this ("only the displayed matched C's … are inserted"), but auditing that is outside this review.
4. **The pairing is a combinatorial convention.** Outside the high arcs, pairing in "fixed label order" is not the geometric connection of the level curve. The lemma asserts stability of the convention only. That is all FREEFORM's permutation-of-active-edges construction needs, but it should not be read as following actual level curves.
5. **No dynamics.** There is no bound on how long nearby trajectories follow cycles; the note says so itself. That is FREEFORM's hyperbolic or parabolic analysis, which I did not audit.

## Appendix: replay script (`replay_reduce_r2_opusc.py`, run with `uv run --offline --no-project python`)

```python
# Independent numerical replay for REDUCE §§7-10 (z123 R2), Opus C review.
# Bounded: pure float sampling, no large arrays, < 60 s.
import math, random, itertools
from fractions import Fraction

V = {'0': (0, 1), '1': (1, 1), 'inf': (1, 0), '-1': (-1, 1)}
COL1 = {'1', '-1'}
# f arrows toward color 1; g arrows away from color 1. (source, target)
FS = [('0', '1'), ('inf', '1'), ('inf', '-1'), ('0', '-1')]
GS = [(b, a) for (a, b) in FS]

def height(v, z):
    x, y = V[v]
    return z.imag / abs(x - y * z) ** 2

def inP(z, eps=1e-10):
    return z.imag > 0 and abs(z.real) < 1 - eps and abs(z - 0.5) > 0.5 + eps and abs(z + 0.5) > 0.5 + eps

def B(z, chart):
    # only the four vertices matter inside closed P
    for v in V:
        Y = height(v, z)
        if Y > 1:
            sgn = (1 if v in COL1 else -1) * (1 if chart == 'f' else -1)
            return sgn * math.log(Y)
    return 0.0

def mob(M, z):
    a, b, c, d = M
    return (a * z + b) / (c * z + d)

def inv(M):
    a, b, c, d = M
    return (d, -b, -c, a)

def mul(A, Bm):
    a, b, c, d = A; e, f, g, h = Bm
    return (a * e + b * g, a * f + b * h, c * e + d * g, c * f + d * h)

def normalize(M):
    a, b, c, d = M
    s = math.sqrt(a * d - b * c)
    return (a / s, b / s, c / s, d / s)

def straighten(src, tgt):
    # integral unimodular-ish map phi with phi(src)=0, phi(tgt)=inf: z -> det-normalized
    (p, q), (r, s) = V[src], V[tgt]
    # phi(z) = (q z - p)/( -s z + r) up to sign; det = q r - p s = +-1
    a, b, c, d = q, -p, -s, r
    det = a * d - b * c
    if det < 0:
        a, b = -a, -b
    return (a, b, c, d)

def side_point(src, tgt, t):
    phi = straighten(src, tgt)
    return mob(inv(phi), 1j * t)

LOGT = [k / 200 for k in range(-6000, 6001)]  # log t in [-30,30]

def ports(M):
    """For each of 8 sides: (label, list of (logt, phase)) on the port portion."""
    out = {}
    Mi = inv(M)
    for chart, sides in (('f', FS), ('g', GS)):
        for (s, t_) in sides:
            pts = []
            for lt in LOGT:
                t = math.exp(lt)
                z = side_point(s, t_, t)
                if chart == 'f':
                    w = mob(M, z)
                    if not inP(w):
                        continue
                    ph = B(z, 'f') + B(w, 'g')
                else:
                    w = mob(Mi, z)
                    if not inP(w):
                        continue
                    ph = B(z, 'g') + B(w, 'f')
                pts.append((lt, ph))
            out[(chart, s, t_)] = pts
    return out

def check_own_B():
    worst = 0
    for chart, sides in (('f', FS), ('g', GS)):
        for (s, t_) in sides:
            for lt in LOGT[::50]:
                z = side_point(s, t_, math.exp(lt))
                worst = max(worst, abs(B(z, chart) - lt))
    return worst

def active(pts, u):
    if not pts:
        return False
    lo, hi = min(p for _, p in pts), max(p for _, p in pts)
    return lo < u < hi

def monotone(pts):
    return all(pts[i + 1][1] >= pts[i][1] - 1e-9 for i in range(len(pts) - 1))

def summary(M, us):
    P = ports(M)
    res = {}
    for k, pts in P.items():
        if pts:
            assert monotone(pts), (k, 'not monotone')
        res[k] = [active(pts, u) for u in us]
    return res

print('own B = log t on all 8 sides, max err:', check_own_B())

# §10 counterexample
C10 = (0, 1, -1, 1)
us = [-1.0, -0.5, 0.0, 0.5, 1.0]
def act_set(M, us):
    s = summary(M, us)
    return {u: sorted(k for k, v in s.items() if v[i]) for i, u in enumerate(us)}
print('§10 C:', act_set(C10, us)[0.0])
for eps in (-1e-3, 1e-3, -1e-5, 1e-5):
    M = mul((1, eps, 0, 1), C10)
    a = act_set(M, us)
    print('§10 eps', eps, {u: a[u] for u in (-1.0, 0.0, 1.0)})

# §10 prime approximation slip: target entries
eps = -0.05
target = mul((1, eps, 0, 1), C10)
print('target [a,b;c,d] =', target)
Mnote = (-eps, 1 + eps + eps * eps, -1, 1 + eps)  # a~-eps sqrt p, c~-sqrt p, d~(1+eps) sqrt p as in note §10
print('note recipe gives approx', Mnote, 'det', Mnote[0] * Mnote[3] - Mnote[1] * Mnote[2])
print('  recipe vs target distance', max(abs(x - y) for x, y in zip(Mnote, target)))
print('  recipe M C^-1 =', mul(Mnote, inv(C10)))
a1 = act_set(Mnote, us); print('  recipe ports at 0:', a1[0.0])
fixd = (-eps, 1 + eps, -1, 1)
print('fixed recipe (d~sqrt p) gives', fixd, '= target:', fixd == target)

# Stabilizer center S = z->-1/z, all four sides coincide (opposite arrows)
S = (0, -1, 1, 0)
for e in ((1e-3, 0, 0, 0), (0, 1e-3, 0, 0), (0, 0, 2e-3, 0), (0, 1e-3, -1e-3, 0)):
    M = normalize(tuple(x + y for x, y in zip(S, e)))
    P = ports(M)
    rng = {k: (round(min(p for _, p in v), 4), round(max(p for _, p in v), 4)) for k, v in P.items() if v}
    print('S perturbed', e, 'active phase ranges:', rng)


# ---------- exact-ish port intervals by bisection ----------
def side_eval(M, chart, s, t_, lt):
    z = side_point(s, t_, math.exp(lt))
    if chart == 'f':
        w = mob(M, z); ins = inP(w); ph = B(z, 'f') + B(w, 'g')
    else:
        w = mob(inv(M), z); ins = inP(w); ph = B(z, 'g') + B(w, 'f')
    return ins, ph

def port_interval(M, chart, s, t_):
    grid = LOGT[::10]
    ins = [side_eval(M, chart, s, t_, lt)[0] for lt in grid]
    idx = [i for i, x in enumerate(ins) if x]
    if not idx:
        return None
    i0, i1 = idx[0], idx[-1]
    def bis(a, b, want_in_at_b):
        for _ in range(60):
            m = (a + b) / 2
            if side_eval(M, chart, s, t_, m)[0] == want_in_at_b:
                b = m
            else:
                a = m
        return b
    lo = grid[i0] if i0 == 0 else bis(grid[i0 - 1], grid[i0], True)
    hi = grid[i1] if i1 == len(grid) - 1 else bis(grid[i1 + 1], grid[i1], True)
    return side_eval(M, chart, s, t_, lo)[1], side_eval(M, chart, s, t_, hi)[1]

def act(M, u):
    out = set()
    for chart, sides in (('f', FS), ('g', GS)):
        for (s, t_) in sides:
            iv = port_interval(M, chart, s, t_)
            if iv and iv[0] < u < iv[1]:
                out.add((chart, s, t_))
    return out

def expm_small(X, d):
    a, b, c = X  # sl2 element [[a,b],[c,-a]]
    return (1 + d * a, d * b, d * c, 1 - d * a)

# ---------- type dichotomy for rational C ----------
def prim(v):
    g = math.gcd(v[0], v[1]); x, y = v[0] // g, v[1] // g
    if y < 0 or (y == 0 and x < 0): x, y = -x, -y
    return (x, y)
def col(v):
    return (v[0] % 2, v[1] % 2)
def slits(N):
    out = []
    for q in range(0, N + 1):
        for pnum in range(-N, N + 1):
            if math.gcd(pnum, q) != 1: continue
            v = prim((pnum, q))
            for w in [prim((pnum + k * 0, q)) for k in ()]:
                pass
            # Farey neighbours of v with small entries
            for q2 in range(0, N + 1):
                for p2 in range(-N, N + 1):
                    if math.gcd(p2, q2) != 1: continue
                    w = prim((p2, q2))
                    if w <= v: continue
                    if abs(v[0] * w[1] - v[1] * w[0]) == 1 and ((col(v) == (1, 1)) != (col(w) == (1, 1))):
                        out.append((v, w))
    return out
SL = slits(6)
SLSET = set(SL)
def apply(L, v):
    a, b, c, d = L
    return prim((a * v[0] + b * v[1], c * v[0] + d * v[1]))
def match_types(L):
    types = set()
    for (v, w) in SL:
        iv, iw = apply(L, v), apply(L, w)
        key = (min(iv, iw), max(iv, iw))
        if key in SLSET:
            one = v if col(v) == (1, 1) else w
            types.add('opp' if col(apply(L, one)) == (1, 1) else 'aligned')
    return types

if __name__ == '__main__':
    random.seed(12345)
    print('\n§10 C at u=0 (corrected margin):', sorted(act(C10, 0.0)))
    cnt = {}
    for _ in range(4000):
        L = tuple(random.randint(-4, 4) for _ in range(4))
        det = L[0] * L[3] - L[1] * L[2]
        if det <= 0 or math.gcd(math.gcd(L[0], L[1]), math.gcd(L[2], L[3])) != 1: continue
        ty = frozenset(match_types(L))
        cnt[ty] = cnt.get(ty, 0) + 1
    print('type dichotomy census (match types over slits with entries<=6):', {tuple(sorted(k)): v for k, v in cnt.items()})

# ---------- stability test: mismatch measure of port sets vs delta ----------
def intervals(M):
    out = {}
    for chart, sides in (('f', FS), ('g', GS)):
        for (s, t_) in sides:
            out[(chart, s, t_)] = port_interval(M, chart, s, t_)
    return out
def actset(IV, u):
    return frozenset(k for k, iv in IV.items() if iv and iv[0] < u < iv[1])
UG = [-3 + 6 * k / 600 + 0.000737 for k in range(600)]
def mismatch_count(C, X, d):
    IC = intervals(C)
    M = mul(C, expm_small(X, d))
    IM = intervals(M)
    return sum(actset(IC, u) != actset(IM, u) for u in UG)
def shared_vertices(L):
    n = 0
    for v in V.values():
        w = apply(L, v)
        if w in [prim(x) for x in V.values()]:
            n += 1
    return n
def coincident_sides(L):
    n = 0
    Sides = set((min(prim(V[a]), prim(V[b])), max(prim(V[a]), prim(V[b]))) for a, b in FS)
    for a, b in FS:
        iv, iw = apply(L, V[a]), apply(L, V[b])
        if (min(iv, iw), max(iv, iw)) in Sides:
            n += 1
    return n

if __name__ == '__main__':
    random.seed(7)
    tested = {'opp': 0, 'aligned': 0}
    rows = []
    tries = 0
    while (tested['opp'] < 8 or tested['aligned'] < 4) and tries < 20000:
        tries += 1
        L = tuple(random.randint(-3, 3) for _ in range(4))
        det = L[0] * L[3] - L[1] * L[2]
        if det <= 0 or math.gcd(math.gcd(L[0], L[1]), math.gcd(L[2], L[3])) != 1: continue
        ty = match_types(L)
        if len(ty) != 1: continue
        ty = next(iter(ty))
        cs = coincident_sides(L)
        if cs == 0: continue
        if tested[ty] >= (8 if ty == 'opp' else 4): continue
        tested[ty] += 1
        C = normalize(L)
        X = tuple(random.uniform(-1, 1) for _ in range(3))
        counts = [mismatch_count(C, X, d) for d in (1e-2, 1e-3, 1e-4, 1e-5)]
        rows.append((ty, L, det, cs, shared_vertices(L), counts))
    for r in rows:
        print('type=%s L=%s det=%d coincident_displayed=%d shared_vertices=%d mismatches(of 600 u) at delta 1e-2..1e-5: %s' % r)
    print('§10 control:', [mismatch_count(normalize(C10), (0.0, 1.0, 0.0), d) for d in (1e-2, 1e-3, 1e-4, 1e-5)],
          [mismatch_count(normalize(C10), (0.0, -1.0, 0.0), d) for d in (1e-2, 1e-3, 1e-4, 1e-5)])

# ---------- §9 in/out count check ----------
def interior_left(s, t_):
    z = side_point(s, t_, 1.0)
    z2 = side_point(s, t_, 1.0001)
    tang = (z2 - z) / abs(z2 - z)
    left = z + 1e-4 * tang * 1j
    return inP(left, 0.0)
INOUT = {(ch, s, t_): ('out' if interior_left(s, t_) else 'in') for ch, sides in (('f', FS), ('g', GS)) for (s, t_) in sides}
if __name__ == '__main__':
    print('in/out labels:', INOUT)
    random.seed(99)
    bad = 0; tot = 0
    for _ in range(300):
        L = tuple(random.randint(-4, 4) for _ in range(4))
        det = L[0] * L[3] - L[1] * L[2]
        if det <= 0 or math.gcd(math.gcd(L[0], L[1]), math.gcd(L[2], L[3])) != 1: continue
        if match_types(L) == {'aligned'}: continue
        C = normalize(L)
        for M in (C, mul(C, expm_small(tuple(random.uniform(-1, 1) for _ in range(3)), 1e-3))):
            IV = intervals(M)
            for u in UG[::20]:
                A = actset(IV, u)
                tot += 1
                if sum(INOUT[k] == 'in' for k in A) != sum(INOUT[k] == 'out' for k in A):
                    bad += 1
    print('in/out balance violations: %d of %d (rational C without aligned matches and 1e-3 perturbations)' % (bad, tot))
```
