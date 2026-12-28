# Hostile cross-model review: z123 VERIFY (Opus 5.5 reviewer of Astra work)

Reviewed: `notes/z123/VERIFY.md` and `scripts/z123_verify.py` at `735e21a4a` (diff `d9d8e4c6e..735e21a4a`, these two files only), then the superseding pin `20a4866e6` (diff `735e21a4a..20a4866e6`; see Supplement). **Final verdict on `20a4866e6`: ACCEPT-WITH-FIXES (F1–F7).**
Reviewer: Claude Opus (side agent z123-rverify). Internal review; not externally refereed.

## Verdict

**ACCEPT-WITH-FIXES** (minor; none of the fixes changes the substance). Triage **BARRIER-SCOPED**, merge into the existing
half-loan/THREE §12 line of FRONTIER §6 (same root cause); **STATUS delta: none** (agree). No CLAIMED proof of ES, no major flaw.

Every implication I checked holds: the survivor ⇔ tie + Type II theorem (both directions), the empty case C=∅, the
star (second-half) case, Claim (3), the a≠b lemma, the exact-gap formula (4), and the 3361 signed edge. Every finite
claim in §§3–4 reproduces, and for p≤3361 a second engine written by the reviewer also reproduces it.

## Coverage

**Checked line by line by hand:** §1 (definitions, (1), (2), both necessity cases, the star reduction); §2 (Claim incl.
the per-tape switch comparison, the derivation of (3) by explicit 2×2 multiplication, the case split ij>0 / i=0 / j=0, the a≠b
argument, run lists against EISEN §6 Thm 6.1, the survival of the first J₀ B, realizability via the first f-A step, the
net-exit count, formula (4) and its attainability); §3 (all arithmetic: R,q,p,t,u,w; x·B=y; the endpoint images 39/28 and
−49/51; run lists of J, H=VL, JJ*, HH*, the splice IW; the Type II tuple (D₀,a,b,d)=(5,34,5,1) with split m=1,k=5; the ET identity);
§4 (script logic: move matrices, the arc-bitmask entry test, g exits pulled back by N⁻¹, the star assertion, 0–1 BFS, the
formula `(s+[last letters differ])/2`, tight-predecessor DAG and acyclicity assert, hash-consed pair sets); hand checks that
(19,±18,19) are the only reduced negative forms at 37, and of the determinants of (103,48,55), (163,148,155), (79,6,43).

**Replayed (all `ulimit -v`, `timeout`, one process, <330 MB, each <35 s):**
1. Author script unchanged at 13,37,97,181,193,409,577 (0.3 s), 3361 (1.1 s) and 5569: every table row and the 3361
   demonstration asserts reproduce exactly.
2. **Reviewer engine** (`indep.py`, appendix): a different entry test (each open arc between the two endpoints must contain a
   vertex of the quadrangle, exact `Fraction`s), Dijkstra on (cell, last f, last g) and explicit string word-pair sets.
   It reproduces the cell counts, negative-cell counts and the full `(r,N)` multisets at **13, 37, 97, 181, 193, 409, 577, 3361**,
   giving two independent engines there. 5569 was replayed only with the author's engine.
3. On all the tie data at those primes (each ordered pair J≠H of shortest pairs at the same M) against every ordered Type II
   tuple and coprime split (enumerated independently; 20, 24 and 8 tuples at 409, 577 and 3361 match EISEN §6). Checked:
   * the §2 Claim (J₀ has a B on some tape): 9188 pairs at 3361, and every tie pair at the smaller primes;
   * formula (4) against direct free reduction of `H J⁻¹ C`, tape by tape: 147008 instances at 3361;
   * sufficiency, i.e. that for each unordered tuple at least one of its two orientations leaves a negative letter: 36752 instances at 3361.
   No failures.
4. §3 **actual realizability** (`s3.py`): grid DP over interleavings that uses only graph edges. I, V, W, L, J, H, C, JJ* and HH* are
   all genuine directed walks with the stated endpoints. The f-B edge x→y is a genuine directed edge. The 4/p identity is exact.
   There is no Type II tuple with D₀=1 at 3361 (an independent check of the GEOM_LATTICE input to "shortest").
   Also, (4) at §3 gives x=(26,35) and y=(27,35), so the §3 loan is exactly the **minimal** loan of §2 for this (J,H,C).
5. The 163/148/155 display: the pairs are, **row-wise**, (f,g) = ((29,10,30,3,1,1),(29,297,6,1,1)) and
   ((4,2,1,3,2,1),(218,6,1,1,1)). The 37 path (3,1,1,1),(4,1,1) is confirmed.

**Not checked:**
* Upstream inputs as stated: EISEN §§5,6,8,10 (sign formula, cone, realization of positive word pairs by geodesics,
  positivity of directed circuits), MINWIND §5 (matrix ↔ cell), SPLICE §1, LOAN §2 median/rectangle geometry, THREE §8
  (oddness, the midpoint, (16)).
* Completeness of the graph as an enumeration of the dual of EISEN §8: assumed. Both engines share the modelling choice
  "move allowed iff the crossed side enters the other open quadrangle", although the code is different.
* No brute-force enumeration of *all* one-half loans at a small prime, e.g. to confirm that 37 has none. Necessity was checked only by proof.
* 5569 with the reviewer engine; primes beyond the table.

## Substance: the main deductions

* **(1)/(2).** As 1-chains, `T = V−B₀+W = C + (HJ* − JJ*)`. The identity `ν(HJ*)=(ν(HH*)+ν(JJ*))/2` holds because
  `HH*+JJ* = HJ*+JH*` as chains and ν is star-invariant. Δ is an integer because both windings are odd. Since Δ≥0 (J is
  shortest) and ν(C)≥1 for a nonempty directed return, (2) splits as stated. ✓
* **C=∅.** Here I=W=∅, so B₀ starts at O and is J's only O-departure, because a shortest J has no internal O. Net exits ≥1
  forces at least two departures on V. Then `H=C′H′` gives `ν(C′)+Δ(H′,J)=1`, and `T=C′H′J⁻¹` as words. ✓ The remark
  "does not assume survival is invariant under rebasing" is true but moot: **no rebasing happens**, since `V B₀⁻¹` and
  `C′V′B₀⁻¹` are the same walk (fix F5).
* **Claim / (3).** The per-tape switch comparison is right: totals are equal by Δ=0 and EISEN (6), each tape satisfies
  H≥J, so equality holds per tape. This gives `H₀=(A^uB^v, A^sB^l)`. I recomputed `Y_H⁻¹DX_H = A^lB^sDA^uB^v` and its
  entries `(p−4us, ·; 2(u+lQ), ·)`, `−2(s+vQ)`. The monotonicity cases close, including "a tape cannot start B" for i=0 or j=0. ✓
* **Sufficiency.** Equal first-A lengths are impossible in the two orientations because a≠b. The proof that a≠b
  (e | a ⇒ e | p, e≡3 (4)) is ✓. The surviving B⁻¹ is reduced on both sides: on the right by LCP maximality, on the left by
  LCS maximality, using the fact that A and B⁻¹ never cancel. The first f-A step from O exists (D·[0,1]=[0,p]), so it can
  start retimings of both J and C. The walk `H·(J∖A)⁻¹·(C∖A)` has winding 1 by (2), reverses no O exit and has net exits ≥1. ✓
* **(4).** The reduced form is `H₀ · J(x,y]⁻¹ · C(x..)` when y>x. Otherwise J₀ is absorbed and two positive words remain,
  which cannot cancel each other. Attainability uses LOAN §2 verbatim. The cut min(x,y)≠(0,0) because x≥(1,1). ✓

## Required fixes (by location)

* **F1 (§0 Result and the §1 Theorem: sharpen what necessity proves).** The proof gives more than the "iff": **every** one-half
  loan on a shortest J yields Type II by direct splicing (`C=IW`, or `C′` when C=∅), surviving or not. Survival adds only the
  tie. Say this explicitly, together with its consequence: on a shortest path the half-loan test can never be a source of
  Type II beyond what splicing already shows. Note that the Type II half is THREE §12's descent combined with minimality at
  M; the new content is the tie characterization, sufficiency and (4). This is the actual barrier content, and it is
  currently buried.
* **F2 (§3 heading and first paragraph).** "A signed target first at 3361" reads as "the smallest prime". Write "built first
  (before any Type II search), at 3361". "Independent of a Type II search" should also note that the Type II return `IW`
  falls out automatically. By F1 it must, so §3 demonstrates the construction order, not a non-Type-II mechanism.
* **F3 (§3 last paragraph).** "§4 independently checks the costs": the engine is the author's own and is not independent.
  Write "the §4 engine also confirms", and cite this review for the second-engine replay.
* **F4 (§0 Label).** The §§3–4 finite claims are exact computations, so they should be CERTIFIED, not "EVIDENCE (exact, one
  engine)". Two engines (author's + this review's) agree at p ≤ 3361, and 5569 has one engine. §3 is PROVED by direct
  multiplication rel. the cited II₁ failure at 3361, which this review also replayed.
* **F5 (§1, end of necessity).** Replace the rebasing sentence with "no rebasing is needed: `T=C′H′J⁻¹` is the same walk."
* **F6 (§4, the 163/148/155 display).** Label each row as one (f-list, g-list) pair. The current layout also reads as
  columns, and both readings have winding 5, so the reader cannot tell which is meant.
* **Optional (§1, survival).** Add a remark that in the §2 construction the surviving letter is interior whenever H₀ is
  nonempty on that tape. It then also survives cyclic reduction (the word starts and ends in A).

## Labels, scope and falsifiers

The scope is accurate: a prime p≡1 (4), the undeleted graph, a fixed negative cell, shortest winding, and one contiguous
reversal within one half. The note makes no ES claim and correctly says "supplying ties is not a construction of the signed target".

Falsifier screens:
* **F2:** D₀=5 is odd; replayed.
* **F4:** the 3361 example has D₀=5, not II₁; replayed.
* **Failure cells:** 37 (Type II holds, unique pair) and 3361 (103,±48,55), (55,±48,103); replayed with both engines.

Triage **BARRIER-SCOPED**. The equivalence is a no-go for one method class (half loans on shortest Fricke paths) and adds
nothing about ES itself. It belongs as a merge into the existing THREE §12/LOAN line, not a new FRONTIER §3 entry.

## Supplement: author pin `20a4866e6` (diff `735e21a4a..20a4866e6`)

**The final verdict on `20a4866e6` is ACCEPT-WITH-FIXES.** It consists of F1–F6 above, none of which the new pin
addresses, plus F7 below. The verdict on `735e21a4a` stands as given above. The diff adds one §4 paragraph group ("Length
control", the `ii_control` control and the per-cell minima) and the script functions `ii_control`, `cp` and `min_loan`.

**Proof check (by hand).**
* *Lower bound.* For a loan with C≠∅, the borrowed stretch contains every negative letter of the reduced `H J⁻¹ C`, and by
  (4) there are exactly Σ max(0,y_t−x_t) of them. Attainability is §2. ✓
* *Exceptional case I=W=∅.* L is a common suffix of J and H′, so |B₀_t| ≥ y_t. By sufficiency some orientation of the
  extracted C′ leaves a positive gap sum. Since x_t≥1 on both tapes, Σ max(0,y_t−x_t) ≤ Σ_{y_t>0}(y_t−1) < Σ y_t. ✓
* *Star loans.* Second-half loans have equal lengths by star. This is not stated, but it is trivial.
* *`ii_control`.* The bounds follow from 4uma=p+e and 1≤e≤a+b≤min(a+u, uma+1). The a-range a(4um−1)≤p+u is correct, and
  enumerating (u=kb, m, a, k|u, gcd(m,k)=1, exact d) is a bijection onto (oriented tuple, coprime split). ✓
* *The r=1 assertion.* It is a sound cross-check: symmetric II₁ returns ↔ r=1 shortest halves, through THREE §8's unique midpoint.
* *The 3361 witness.* At (163,148,155), C=(29,10,841),(29,290,1) is the tuple (D₀,a,b,d)=(29,29,1,10), and
  4·29·29−3=3361. By hand x=(69,319), y=(72,331), so the gaps are 3+12=15. ✓

**Replay (bounded; one process; ≤320 MB; each ≤15 s).**
* The new author script reproduces every stated minimum at 13, 37, 97, 181, 193, 409, 577, 3361 and 5569, and all its
  asserts pass. It reports 4, 8, 12, 16, 8, 20, 24, 8 and 50 oriented Type II pairs, matching EISEN §6 and the reviewer's
  enumeration at those primes.
* The reviewer's engine with **direct free reduction** (not via (4); `minl.py`, a few lines on top of `indep.py`) gives
  identical minima at every negative cell of 13–3361, both signs of z. In particular, at 3361: 15, 22, 4 at (67,18,55), 1 at all other
  tied cells, and none at the unique ones. At 577: 2 and 3. At 409 the r=3 cells give 1–3, plus an r=1 tied cell (7,±2,59) with minimum 2.
* 5569 (1, 1, 21, …) was replayed with the author's engine only.

**F7 (new; §4, "With positive z" parenthetical) — factual error.** Negative z does **not** exchange U and K. With the
reviewer's engine, the shortest pairs at (U,−z,K) are exactly the tape-swapped shortest pairs at (U,z,K), with U and K unchanged.
I checked every cell at 37, 181 and 409. At 3361 the minima are 15 at (163,−148,155) and 22 at (155,−148,163), not
exchanged. Replace the parenthetical with "(the cell (U,−z,K) has the tape-exchanged pairs of (U,z,K), hence the same counts and minima)".

**Minor (§4, length control).** Label the new minima as exact finite computations: two engines at p≤3361, one at 5569 (cf. F4).
The other claims hold as stated: "no one-edge conclusion at all tied cells, nor monotonicity in r_M" (e.g. 181 has minimum
1 at r=9; 3361 has 15 at r=5), and "two r=5 cells" at 5569 counts positive z only.

Triage and STATUS delta are unchanged: BARRIER-SCOPED (merge line) and none.

## Appendix: replay scripts (reviewer's, not committed separately)

Run with `ulimit -v 1500000; timeout 88 uv run --offline --no-project python -B indep.py 13 37 97 181 193 409 577 3361`.
This takes 7 s for the small primes and 30 s and 322 MB at 3361. For `s3.py`, put it in the same directory and run with the same limits.

<details><summary>indep.py</summary>

```python
#!/usr/bin/env python3
"""Independent replay for z123 VERIFY (reviewer's own engine; different adjacency test, Dijkstra, string pairs)."""
import sys, heapq
from fractions import Fraction
from collections import Counter

INF = None
VERT = [Fraction(-1), Fraction(0), Fraction(1), INF]  # ideal vertices on RP^1

def pt(x, y):
    return INF if y == 0 else Fraction(x, y)

def key(P):
    # cyclic position on RP^1 starting just after infinity: (-inf..inf), infinity last
    return (1, 0) if P is INF else (0, P)

def enters(P, Q):
    """Does the geodesic P--Q meet the open ideal quadrangle (-1,0,1,inf)?
    Criterion: each of the two open arcs between P and Q contains a vertex."""
    assert P != Q
    kp, kq = sorted([key(P), key(Q)])
    inside = sum(1 for V in VERT if kp < key(V) < kq)
    onend = sum(1 for V in VERT if key(V) in (kp, kq))
    outside = 4 - inside - onend
    return inside > 0 and outside > 0

def act(m, x, y):
    a, b, c, d = m
    return a*x + b*y, c*x + d*y

def mul(m, n):
    a, b, c, d = m; e, f, g, h = n
    return (a*e + b*g, a*f + b*h, c*e + d*g, c*f + d*h)

Am = (1, 0, 2, 1); Bm = (1, -2, 0, 1)
# moves: (tape, letter, new relative matrix)  N -> N A, N B (f);  B N, A N (g normalized A,B)
def succ(N):
    a, b, c, d = N
    Ninv = (d, -b, -c, a)
    out = []
    # f A: side [0,1] of f chart into g chart
    if enters(pt(*act(N, 0, 1)), pt(*act(N, 1, 1))): out.append((0, 'A', mul(N, Am)))
    # f B: side [inf,-1]
    if enters(pt(*act(N, 1, 0)), pt(*act(N, -1, 1))): out.append((0, 'B', mul(N, Bm)))
    # g normalized A = original B^-1, crosses original g side [1,inf]; pull back to f chart by N^-1
    if enters(pt(*act(Ninv, 1, 1)), pt(*act(Ninv, 1, 0))): out.append((1, 'A', mul(Bm, N)))
    # g normalized B = original A^-1, crosses [-1,0]
    if enters(pt(*act(Ninv, -1, 1)), pt(*act(Ninv, 0, 1))): out.append((1, 'B', mul(Am, N)))
    return out

def build(p):
    O = (p, 0, 0, 1)
    adj = {}; todo = [O]; seen = {O}
    while todo:
        N = todo.pop()
        adj[N] = succ(N)
        for _, _, M in adj[N]:
            if M not in seen: seen.add(M); todo.append(M)
    return O, adj

def shortest(p):
    O, adj = build(p)
    # Dijkstra over (cell, lastf, lastg); cost = switches (initial letters A)
    dist = {(O, 'A', 'A'): 0}; h = [(0, 0, O, 'A', 'A')]; cnt = 1
    while h:
        dd, _, N, lf, lg = heapq.heappop(h)
        if dist[(N, lf, lg)] < dd: continue
        for t, L, M in adj[N]:
            nl = (L, lg) if t == 0 else (lf, L)
            nd = dd + ((lf if t == 0 else lg) != L)
            k = (M,) + nl
            if k not in dist or dist[k] > nd:
                dist[k] = nd; cnt += 1; heapq.heappush(h, (nd, cnt, M, *nl))
    neg = [N for N in adj if N[0] < 0 and N[1] == N[2]]
    # reverse adjacency
    radj = {}
    for N, lst in adj.items():
        for t, L, M in lst: radj.setdefault(M, []).append((t, L, N))
    memo = {}
    def pairs(state):
        if state in memo: return memo[state]
        N, lf, lg = state; dd = dist[state]
        res = set()
        if state == (O, 'A', 'A') and dd == 0: res.add(('', ''))
        for t, L, P in radj.get(N, ()):
            if (lf if t == 0 else lg) != L: continue
            for prev in ('A', 'B'):
                ps = (P, prev, lg) if t == 0 else (P, lf, prev)
                if ps not in dist: continue
                if dist[ps] + (prev != L) != dd: continue
                for f, g in pairs(ps):
                    res.add((f + L, g) if t == 0 else (f, g + L))
        memo[state] = res
        return res
    sys.setrecursionlimit(100000)
    out = {}
    for M in neg:
        best = None; sts = []
        for lf in 'AB':
            for lg in 'AB':
                s = (M, lf, lg)
                if s in dist:
                    w = dist[s] + (lf != lg)
                    if best is None or w < best: best, sts = w, [s]
                    elif w == best: sts.append(s)
        assert best % 4 == 2, (M, best)
        ps = set().union(*(pairs(s) for s in sts))
        out[M] = (best // 2, sorted(ps))
    return O, adj, out

def runs(s):
    r = []; prev = None
    for ch in s:
        if ch == prev: r[-1] += 1
        else: r.append(1); prev = ch
    return tuple(r)

def word_from_runs(rl):
    return ''.join(('A' if i % 2 == 0 else 'B') * k for i, k in enumerate(rl))

def reduce_signed(seq):
    st = []
    for x in seq:
        if st and st[-1][0] == x[0] and st[-1][1] == -x[1]: st.pop()
        else: st.append(x)
    return st

def signed(w, sgn=1):
    return [(ch, sgn) for ch in w] if sgn == 1 else [(ch, -1) for ch in reversed(w)]

def lcp(x, y):
    n = 0
    while n < min(len(x), len(y)) and x[n] == y[n]: n += 1
    return n

def lcs(x, y):
    return lcp(x[::-1], y[::-1])

def theorem_checks(p, out):
    T = typeII(p)
    Cs = set((word_from_runs(f), word_from_runs(g)) for f, g, _ in T)
    nclaim = nsuff = nfour = 0
    for M, (r, ps) in out.items():
        for J in ps:
            for H in ps:
                if H == J: continue
                # Claim: after stripping per-tape LCS, J0 contains B on some tape
                J0 = [J[t][:len(J[t]) - lcs(J[t], H[t])] for t in (0, 1)]
                assert any('B' in w for w in J0), (p, M, J, H)
                nclaim += 1
                for f, g, tup in T:
                    C = (word_from_runs(f), word_from_runs(g))
                    # (4) vs direct reduction
                    for t in (0, 1):
                        red = reduce_signed(signed(H[t]) + signed(J[t], -1) + signed(C[t]))
                        negs = sum(1 for x in red if x[1] < 0)
                        x = lcp(J[t], C[t]); y = len(J[t]) - lcs(J[t], H[t])
                        assert negs == max(0, y - x), (p, M, J, H, C, t)
                        nfour += 1
                # sufficiency: every tuple, some orientation (a<->b) survives
                for f, g, (D0, a, b, d) in T:
                    if a > b: continue
                    ok = False
                    for C in ((word_from_runs(f), word_from_runs(g)),
                              (word_from_runs(f[::-1]), word_from_runs(g[::-1]))):
                        for t in (0, 1):
                            red = reduce_signed(signed(H[t]) + signed(J[t], -1) + signed(C[t]))
                            if any(x[1] < 0 for x in red): ok = True
                    assert ok
                    nsuff += 1
    return len(T), nclaim, nsuff, nfour

def typeII(p):
    from math import gcd
    out = []
    for D0 in range(1, (p + 2)//4 + 1):
        a = 1
        while 4*D0*a - 1 <= p + a:
            b = 1
            while True:
                e = 4*D0*a*b - p
                if e > a + b: break
                if e > 0 and (a + b) % e == 0:
                    d = (a + b)//e
                    for m in range(1, D0 + 1):
                        if D0 % m == 0 and gcd(m, D0//m) == 1:
                            k = D0//m
                            out.append(((k*b, d*m, k*a), (m*a, d*k, m*b), (D0, a, b, d)))
                b += 1
            a += 1
    return out

if __name__ == '__main__':
    for p in map(int, sys.argv[1:]):
        O, adj, out = shortest(p)
        c = Counter((r, len(ps)) for r, ps in out.values())
        print('p', p, 'cells', len(adj), 'neg', len(out), sorted(c.items()))
        print('  typeII/claim/suff/(4) checks', theorem_checks(p, out))
        if p == 37:
            for M, (r, ps) in out.items(): print('  ', M, r, [(runs(f), runs(g)) for f, g in ps])
        if p == 3361:
            for M, (r, ps) in out.items():
                if r == 5 and M[1] > 0: print('  ', M, r, [(runs(f), runs(g)) for f, g in ps])
```
</details>

<details><summary>s3.py</summary>

```python
import sys; sys.path.insert(0,'.')
from indep import succ, mul, Am, Bm, word_from_runs, typeII
p=3361; O=(p,0,0,1)
def gridwalk(N, F, G):
    """Is there a directed interleaving reading F on f and G on g from cell N?  Returns end cell or None."""
    nF,nG=len(F),len(G)
    cell={(0,0):N}; ok={(0,0)}
    for s in range(1,nF+nG+1):
        for i in range(max(0,s-nG),min(nF,s)+1):
            j=s-i
            # cell matrix
            if i>0 and (i-1,j) in cell: M=mul(cell[(i-1,j)], Am if F[i-1]=='A' else Bm)
            else: M=mul(Bm if G[j-1]=='A' else Am, cell[(i,j-1)])
            cell[(i,j)]=M
            for (pi,pj,t,L) in ((i-1,j,0,F[i-1] if i>0 else None),(i,j-1,1,G[j-1] if j>0 else None)):
                if L is None or (pi,pj) not in ok: continue
                if any(tt==t and LL==L and MM==M for tt,LL,MM in succ(cell[(pi,pj)])): ok.add((i,j)); break
    return cell[(nF,nG)] if (nF,nG) in ok else None
W=word_from_runs
def gw(N,F,G): return gridwalk(N,W(F) if isinstance(F,tuple) else F, W(G) if isinstance(G,tuple) else G)
x=gw(O,(25,1),(34,1)); print('I: O->',x)
y=gw(O,(439,),(2,3,2)); print('V: O->',y)
print('edge x->y f-B in graph:', any(t==0 and L=='B' and M==y for t,L,M in succ(x)))
print('W: x->', gridwalk(x,'A'*170,'B'*4+'A'*5))
Mc=gridwalk(y,'B'*24,'ABAAAAAAAA'); print('L: y->',Mc)
print('J: O->',gw(O,(25,26),(34,1,1,1,8)),' H: O->',gw(O,(439,24),(2,3,3,1,8)))
print('C: O->',gw(O,(25,1,170),(34,5,5)))
# JJ* as directed return: J* words = (rev g, rev f) tapes exchanged
Jf,Jg=W((25,26)),W((34,1,1,1,8))
print('JJ*: O->',gridwalk(O,Jf+Jg[::-1],Jg+Jf[::-1]))
Hf,Hg=W((439,24)),W((2,3,3,1,8))
print('HH*: O->',gridwalk(O,Hf+Hg[::-1],Hg+Hf[::-1]))
# x on J's grid at (26,35) and on C's grid at (26,35); y on H grid (439,7) -- covered by gridwalk prefix feasibility; check explicitly
print('x on J prefix:', gw(O,(25,1),(34,1))==x, ' 4/p identity:', __import__('fractions').Fraction(4,p)==__import__('fractions').Fraction(1,850)+__import__('fractions').Fraction(1,p*25)+__import__('fractions').Fraction(1,p*170))
print('II_1 at 3361:', [t for *_,t in typeII(p) if t[0]==1])
```
</details>

<details><summary>minl.py (supplement)</summary>

```python
import sys; sys.path.insert(0,'.')
from indep import shortest, typeII, word_from_runs, lcp, lcs, reduce_signed, signed
for p in map(int, sys.argv[1:]):
    O, adj, out = shortest(p)
    Cs = {(word_from_runs(f), word_from_runs(g)) for f, g, _ in typeII(p)}
    res = []
    for M, (r, ps) in sorted(out.items()):
        if M[1] <= 0: continue
        best = None
        for J in ps:
            for H in ps:
                if H == J: continue
                for C in Cs:
                    # direct count of negative letters after free reduction (not via (4))
                    n = sum(sum(1 for x in reduce_signed(signed(H[t]) + signed(J[t], -1) + signed(C[t])) if x[1] < 0) for t in (0, 1))
                    if n and (best is None or n < best): best = n
        res.append(((-M[0], M[1], -M[3]), r, len(ps), best))
    print(p, len(Cs), res)
```
</details>
