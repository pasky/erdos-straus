# Hostile cross-lab review of `notes/z126/MIN.md` §§1–3 and §7 (Opus 5.5)

Object: `git show 6e991fc9f:notes/z126/MIN.md` (Astra), with `scripts/z126_min.py` read for context.
Scope of this review: §0 as far as it concerns §§1–3 and 7, §1 (simultaneous minimization), §2 (exchange graph and
joint optimizer rule), §3 (price pressure, (3), (4), (4a) and its consequences) and §7 (remaining gap). §§4–6 (the 4545
formal control and the Dickson/Schinzel constructions) are audited separately and were **not** checked here, except
where §7 quotes them.

## Verdict

**ACCEPT-WITH-FIXES** for §§1–3 and §7. Triage as proposed: structural lemmas (it should say NULL, see F7). No CLAIMED
proof or disproof of ES. Nothing in §§1–3 is overstated in substance. Every deduction I checked line by line holds. The
fixes concern an implicit parity convention that the proofs use, the scope of (3) in §0, unclear wording in two proof
steps, and labels in §7.

## 1. What I checked, and how

### §1 (pointwise minima on one shuffle): checked by hand, every step correct
* (1) follows from TILT (9) and the rise-persistence argument. The strictness at straight steps,
  `b² ≤ (a+c)²/4 < ac+p`, is right.
* One place to the right: `d·a_s − UV = p` is the adjacent determinant `E_{i,j}E_{i+1,j−1} − E_{i+1,j}E_{i,j−1} = p`.
  The claims that U is `d_{s+1}` or `a_{s+1}` and that V is `d_{s−1}` or `a_{s−1}` hold. The dependency claim holds too:
  a j-step from s to s+1 makes `a_s` depend on `a_{s+1}`, and an i-step makes `a_{s+1}` depend on `a_s`. So the
  dependency graph is an orientation of a path, hence acyclic, and the induction is well founded.
* The equality case gives `d² = p + d_{s−1}d_{s+1}`, so `2d > d_{s−1}+d_{s+1}`. That excludes a straight corner, and the
  row/column convexity through U or V excludes the wrong mixed orientation. So equality is a genuine flippable-corner tie.
  Right and left ties need opposite corner orientations, so there is at most one alternative.
* k places: from the closed form I get `E_{ij}E_{i',j'} − E_{i',j}E_{i,j'} = −p(α_iα'_{i'}−α'_iα_{i'})(β_jβ'_{j'}−β'_jβ_{j'})`.
  The continuant Wronskians give `L_k = K(a_{i+2..i+k})` and `R_k = K(b_{j−k+2..j})`, each a continuant of k−1 doubled
  digits and so at least k. The sign is fixed by the k=1 case. The bound `k[d(b+c)+k(bc+p)] > 0` is correct: the k=1
  bracket equals `p + d_{s−1}d_{s+1} − d² ≥ 0`, and `bc+p > 0` because `|b|,|c| < √p`. The positivity of
  `d+k(d_{s±1}−d)` uses `k√p < d`, which holds in that branch.
* "No ties at consecutive depths": flipping the first tie makes the second corner straight on another minimum-sum
  shuffle, which contradicts the equality case. This is correct.

**Replay (my own engine, not the author's script).** I enumerated all returns of windings 1, 2 and 3 by the half-and-join
method, at the prime p itself, with no unit filter (no-wrap is asserted, not assumed). On every rectangle I asserted:
* the matrix equation, positivity, `p∤E_ij` and terminal 1's;
* the k-place identity `d·E_{i+k,j−k} = U_kV_k + pL_kR_k` at **every** cell and every admissible k;
* at most two minima per antidiagonal, adjacent;
* no two consecutive tied depths;
* every choice of successive minimizers is monotone-adjacent.

Coverage, as the number of returns at windings 1/2/3:

| p | winding 1 | winding 2 | winding 3 |
|---|---:|---:|---:|
| 73 | 8 | 248 | 6628 |
| 97 | 12 | 452 | 17260 |
| 193 | 8 | 324 | not run |

All assertions passed.

### §2 (exchange graph): checked by hand and by an exact bijection replay
* State normalization. `x ≡ ε` and `y ≡ ε` mod 4, from even-length continuants `≡(−1)^t` mod 4 and odd-length ones
  even. This includes the boundaries `E_{i,−1} = pK(F[1:i])`.
* Color alternation. Red at `s ≡ 1 (4)` and blue at `s ≡ 3 (4)` both follow from the TILT selector `q ≡ −x mod 4u`
  together with `εx ≡ 1 (4)`.
* Reversal invariance of states. Reversed depth gives `ε̃ = −ε` and neighbors become `−x`, so `z̃ = z`. Colors are also
  preserved under reversal.
* Selectors and edge types. Starting on the odd tape gives (z,Z) and starting on the even tape gives (w,W). Repeating the
  tape is straight (`q|u+v`) and switching tapes is crossed (`q|p+4uv`). I derived this from TILT (2): after the crossed
  step and the tape swap, the new f-neighbor is q. All four combinations are independent.
* The terminal T at depth L−1 closes in one f step with even/even indices.

**Replay.** I compared two finite sets of keys of the form (sequence of states (u,z), sequence of even labels q,
selector/type per edge):
* S1, read off every shuffle of every return (all `C(12,n)` shuffles at winding 3) with all odd-depth labels ≤ 2B₀;
* S2, all T→T walks of 2j−1 alternating edges satisfying (2) with u ≤ B₀, generated from (2) alone.

**Equality holds exactly** in every case:

| p | windings, B₀ | keys at winding 3 |
|---|---|---:|
| 73 | j=1,2 with B₀=30; j=3 with B₀=12 | 286,790 |
| 97 | j=1,2 with B₀=30; j=3 with B₀=9 | 266,004 |
| 193 | j=1,2 with B₀=30 | – |

The S2⊆S1 direction independently confirms the converse ("every such walk gives a return") and the completeness of the
half enumeration within the box.

* Joint optimizer rule. The ⇒ direction is §1. For ⇐, splice prefix(W₁) + marked chain + suffix(W₂). This is valid
  because (2) is local and depth enters only through color by layer. Passing to the pointwise minimum shuffle cannot
  raise a price or violate the box. The rule is correct. Substantively it is a layered repackaging of TILT (3)/(7)
  (substitution at a shared oriented state). That is fine, but it should not be read as more than that.

### §3 (price pressure): every bullet checked by hand
* Small states. For u≤3 the states are A, T₂, D, T₃, E, and their mates coincide because `p ≡ 1 mod 8` and `mod 12`.
  This is correct; T₂—D and A—T₃ blue edges are impossible for residue reasons.
* Bullet 1. A red T—T edge is a one-edge walk, hence winding one, hence Type II. A blue T—T edge at `s ≡ 3 (4)` splits
  the return into windings `(s+1)/4` and `(4r−s−1)/4`. I checked the edge counts and colors of both pieces. This needs
  r **odd** (see F1).
* Blue A—D. Here q ≡ 5 mod 8 and q | p+8, and `3 | p+8`, so 3q or q/3 is ≡ 7 mod 8. That gives a red T₁—T₂ edge. Correct.
* D—D and A—E in both colors. Divide each factor by the gcd and multiply: the result divides the inventory and is ≡ −1
  mod 8 or mod 12, giving a red T₂—T₂ or T₁—T₃ edge. Correct. Edge existence is word-independent, so "even on different
  words" is right.
* (3). Three price-3 reds are impossible, whatever the blues, by the A/D chase. A sum ≤ 18 forces the red sum to be 10
  and both blues to be 4, so up to reversal the price lists are (3,4,4,4,3) and (3,4,3,4,4). The half-label lists are
  forced. If v₀=2, a label 0 appears. Both lists then force a pair in both colors. **(3) is correct.** Exclusion of blue
  A—A uses minimality of the word (F2).
* (4). In the ⇒ direction, the blue edge between two A—D reds must be D—D, and the straight option q | 4 fails.
  The ⇐ direction is correct with the orientation made explicit (F4). The reversal symmetry gives λ₇=λ₃ and λ₉=λ₁.
* E∈S₅ via A—D—E with q=3,5, both straight: checked.
* (4a). The identity `4ab − p(4vw−1) = 1` is the negative-continuant identity
  `K(x₁..x₃)K(x₂..x₄) − K(x₁..x₄)K(x₂,x₃) = 1`. The unit claims hold, and the g step to label 2m leaves g-neighbor 1, so
  the state is (m, p mod 4m) at depth 5.

  The structure is simpler than the text suggests. The depth-4 label is 1, which means the blue edge into (m, p mod 4m)
  is the straight edge q=1 from a depth-3 state whose **mate is 1**. So (4a) is precisely: K4 supplies a red edge from T
  to a full-mate state, and q=1 then reaches every full-mate state.
* Consequence (i). This holds with r=3 using odd r (F1). Consequence (ii) uses the mate selector (5,1) and the crossed
  inventory p+12m, and it is correct. "Every prime factor of p+12 is 1 mod 4 if r>3" also holds: residues 7 and 11
  mod 12 are handled, and 3 ∤ p+12. Both are correctly scoped under K4.

**Replay.**
* The divisor implications behind bullets 2–3 hold at all 3202 primes ≡ 1 (24) below 3·10⁵, with 0 failures. These are
  trivial consequences; the replay is only a sanity check.
* For (4a) I found K4 representations by search at 409 (1,2,2,8), 1129, 2089 and 3889. At each of these primes the
  constructed prefix has depth-5 state (m, p mod 4m) for all m < 40.
* End to end for consequence (i). At 409, 2089 and 3889 I built the walk A —red 3— D —blue q≡5 (8), crossed— D —red 3—
  A, followed by the reversed (4a) prefix. I realized it with my own TILT-step builder. Each output is a genuine winding-3
  formal return: the matrix equation, positivity and units all pass, and the profile starts 1,2,3,4,5,4,3,2,1. At 409
  the word is `(1,1,1,1,62,9,2,2,1),(164,1,1,116,118)`. So the "gives a three" mechanism is confirmed.

  These primes have r=1, so this does not test the hypothetical r>1 regime. Nothing can, because no prime without
  Type II is known.

### §7
I read §7 for consistency with §§1–3 and for labels. Its content beyond §§1–3 depends on §§4–6, which I did not audit.

## 2. Required fixes

* **F1 (§3, Scope line): make the odd-winding convention explicit.** Several steps silently use that r is the least
  **odd** winding, so r ∈ {1,3,5,…}:
  * bullet 1 ("one is a cheaper odd return" needs the two pieces to sum to an odd r);
  * consequence (i) ("either Type II already holds, or r=3" needs r>1 ⇒ r≥3);
  * (4)'s setting r=3.

  "Odd minimum" is also ambiguous next to "odd-depth labels". Add one sentence such as: "r is the least odd winding of a
  return; so r>1 means r≥3". Note also that general walks in §2 realize returns of both parities.
* **F2 (§0 Result; §3 before (3)): scope (3) to minimum words.** (3) uses minimality of the word to exclude blue T—T
  edges, so blue A—A. §0 should read "…every three consecutive red splits and their two intervening splits **on any
  shuffle of a minimum odd return** cost ≥19…". §3's "Consider any shuffle of any odd minimum word" is correct; the
  summary is not.
* **F3 (§0 Label): list the extra dependencies.**
  * (4a) and both consequences are under a supplied K4 representation. MINWIND §1 only gives evidence for K4 to 10⁸
    (with v=1), not a proof at all primes.
  * The side remark relies on COST §§1–2.
  * §3 uses the classical restriction of hard primes to 1 (24).

  Write e.g. "PROVED §§1–2 rel. …; §3 PROVED under r>1 (and, for (4a)ff., a given K4 word)".
* **F4 (§3, proof of (4) ⇐): fix the orientation sentence.** "The A end is attainable at depth 5 from T (reverse the
  return if necessary)" is confusing: in the constructed word the A end sits at depth **7** and the D end at depth 5.
  Rewrite it as: "Orient the optimizer W so that its layer-5 edge runs D (depth 5) → A (depth 7). Replace W's prefix up
  to D by A—D (red, q=3 straight) and the blue D—D loop, keeping W's suffix from A (§2)."
* **F5 (§2): fix or delete the rescaled-prefixes sentence.** "We retain all choices including the rescaled prefixes TILT
  permits" reads as if the graph had extra moves beyond (2). It has none: TILT (6) rescalings are themselves positive
  formal prefixes, so they appear as ordinary walks. Say so, or delete the sentence.
* **F6 (§7): label each statement.**
  * The first sentence ("cannot be recovered … in the box") is CONDITIONAL on Dickson (§5) and should say so.
  * "The prime input needed … is stronger than unithood of every cut" is an Assessment. Its only support is the
    composite 4545 (§4) plus the conditional §5; no prime-level implication is shown.
  * "(5) shows that even a common optimizer need not pay locally" is conditional (§5), and "locally" should be defined
    (as no hit at the box's bridge windows).
* **F7 (§0 Triage):** "structural lemmas §§1–3" has no class. Use NULL (structural lemmas for descent), matching TILT.

### Optional
* State the simplification of (4a) from §1 of this review: a red edge from T to a mate-1 state, then the straight q=1
  blue edge. This makes "algebraic use of the opposite portal" concrete.
* j is used both as a grid index and as the winding. The note flags this, but renaming the winding (e.g. ν, as in §1)
  would be cleaner.
* (3) improves the trivial floor 17 to 19 only at the very bottom of the price range. It would be fair to say so in §3,
  to avoid it being read as a growing price lower bound.

## 3. Falsifier screens (for §§1–3)
* F1 and F2: adequate.
* F3: correct. 4545 ≡ 9 (24), so §3's congruence fails there, and §§1–2 are formal.
* F4: correct. A red T—T edge is full Type II.

No average over p, generated-subgroup or fixed-shift inference appears in §§1–3.

## 4. Not checked
* §§4–6: the 4545 tables, the Dickson/Schinzel admissibility, and the §§5.2/6 projection arguments.
* The inputs EISEN §§5,6,8,10, SWITCH §1 no-wrap, and TILT §§1,3,4 beyond the steps re-derived above.
* COST §§1–2.
* Priority.

The r>1 hypothesis of §3 cannot be tested numerically, since no prime without Type II is known. My replays test only
§1, the §2 bijection, the arithmetic of §3 and the (4a)/(i) constructions at primes with r=1.

Scratch: `/tmp/minrev.gn0i` (`replay.py`, `s3.py`). Scripts reproduced below. Limits used: `ulimit -v 1500000`,
`timeout ≤ 90`, one process.

```sh
(ulimit -v 1500000; timeout 85 uv run --offline --no-project python -B replay.py 12 30 73 97 193)
(ulimit -v 1500000; timeout 85 uv run --offline --no-project python -B replay.py 3 12 73)   # ~20 s
(ulimit -v 1500000; timeout 88 uv run --offline --no-project python -B replay.py 3 9 97)    # ~60 s
(ulimit -v 1500000; timeout 85 uv run --offline --no-project python -B s3.py)
```

## Appendix: replay scripts

### replay.py

```python
import sys
from math import gcd, isqrt
from itertools import product
from collections import defaultdict

def K(word):  # doubled negative continuant of undoubled list
    a, b = 1, 0
    for w in word:
        a, b = 2*w*a - b, a
    return a

def matrix(word):
    a, b, c, d = 1, 0, 0, 1
    for i, t in enumerate(word):
        if i % 2: b, d = b - 2*t*a, d - 2*t*c
        else: a, c = a + 2*t*b, c + 2*t*d
    return a, b, c, d

def returns(p, half):
    delta = isqrt(p)  # p nonsquare
    rows = defaultdict(set)
    def visit(d, x, y, z, f, g):
        if len(f)+len(g) == half:
            rows[d, x % (2*d), y % (2*d), len(f) % 2].add((x, y, f, g)); return
        for i in range(x//(2*d)+1, (d+delta+x)//(2*d)+1):
            t = 2*i*d - x
            if t >= d-delta: visit(t, d, 2*i*y - z, y, f+(i,), g)
        for j in range(y//(2*d)+1, (d+delta+y)//(2*d)+1):
            t = 2*j*d - y
            if t >= d-delta: visit(t, 2*j*x - z, d, x, f, g+(j,))
    visit(1, 0, 0, -p, (), ())
    out = set()
    for (d, x, y, par), left in rows.items():
        for (u, v, f, g), (w, z, F, G) in product(left, rows.get((d, -x % (2*d), -y % (2*d), par), ())):
            out.add((f+((u+w)//(2*d),)+F[::-1], g+((v+z)//(2*d),)+G[::-1]))
    return out

def rect(p, F, G):
    n, m = len(F), len(G)
    E = [[K(F[:i])*K(G[:j]) - (p*K(F[1:i])*K(G[1:j]) if i and j else 0) for j in range(m)] for i in range(n)]
    return E

def check_pair(p, F, G):
    a,b,c,d = matrix(F); A,B,C,D = matrix(G)
    assert (a, p*b, c, d) == (D, C, p*B, A), (F,G)
    E = rect(p, F, G); n, m = len(F), len(G); L = n+m-2
    assert all(E[i][j] > 0 and E[i][j] % p for i in range(n) for j in range(m))
    assert E[0][0] == 1 and E[n-1][m-1] == 1
    # k-place identity: d*E[i+k][j-k] = E[i+k][j]*E[i][j-k] + p*Lk*Rk
    for i in range(n):
        for j in range(m):
            for k in range(1, min(n-1-i, j)+1):
                Lk = K(F[i+1:i+k]); Rk = K(G[j-k+1:j])
                assert E[i][j]*E[i+k][j-k] == E[i+k][j]*E[i][j-k] + p*Lk*Rk, (F,G,i,j,k)
    # pointwise minima
    lev = defaultdict(list)
    for i in range(n):
        for j in range(m): lev[i+j].append((E[i][j], i, j))
    h = []; opts = []
    for s in range(L+1):
        mn = min(v for v,_,_ in lev[s]); h.append(mn)
        o = sorted((i,j) for v,i,j in lev[s] if v == mn); opts.append(o)
        assert len(o) <= 2 and (len(o) == 1 or o[1][0]-o[0][0] == 1), (F,G,s,o)
    for s in range(L):
        assert not (len(opts[s]) == 2 and len(opts[s+1]) == 2)
        for (i,j),(I,J) in product(opts[s], opts[s+1]): assert I-i+J-j == 1 and I>=i and J>=j
    return E, h

def shuffles(n, m):
    # all monotone paths from (0,0) to (n-1,m-1)
    def rec(i, j, path):
        if (i, j) == (n-1, m-1): yield path; return
        if i < n-1: yield from rec(i+1, j, path+[(i+1, j)])
        if j < m-1: yield from rec(i, j+1, path+[(i, j+1)])
    yield from rec(0, 0, [(0, 0)])

def state(p, F, G, E, i, j, s):
    d = E[i][j]; assert d % 2 == 0; u = d//2
    if i % 2 == 1:
        x = E[i-1][j]; y = E[i][j-1] if j else p*K(F[1:i])
    else:
        x = E[i][j-1]; y = E[i-1][j] if i else p*K(G[1:j])
    eps = 1 if ((s-1)//2) % 2 == 0 else -1
    z, w = (eps*x) % (4*u), (eps*y) % (4*u)
    assert z % 4 == 1 and w % 4 == 1 and (z*w - p) % (4*u) == 0, (F,G,i,j)
    return (u, z), w

def S1(p, rets):
    keys = set()
    for F, G in rets:
        E, h = check_pair(p, F, G)
        n, m = len(F), len(G); L = n+m-2
        for path in shuffles(n, m):
            st = []; ed = []
            for s in range(1, L, 2):
                i, j = path[s]
                (u, z), w = state(p, F, G, E, i, j, s)
                st.append((u, z))
                if s+2 < L:
                    # step types
                    oddtape = 0 if i % 2 == 1 else 1
                    st1 = 0 if path[s+1][0] > i else 1
                    i2, j2 = path[s+2]
                    st2 = 0 if path[s+2][0] > path[s+1][0] else 1
                    sel = 'x' if st1 == oddtape else 'y'
                    typ = 'S' if st1 == st2 else 'C'
                    q = E[path[s+1][0]][path[s+1][1]]
                    ed.append((q, sel, typ))
            assert st[0][1] == 1 and st[-1][1] == 1
            if max(u for u,_ in st) <= B0: keys.add((tuple(st), tuple(ed)))
    return keys

from functools import lru_cache
@lru_cache(maxsize=None)
def divisors(n):
    ds = [1]; m = n; f = 2
    while f*f <= m:
        e = 0
        while m % f == 0: m //= f; e += 1
        if e: ds = [d*f**k for d in ds for k in range(e+1)]
        f += 1 if f == 2 else 2
    if m > 1: ds = [d*k for d in ds for k in (1, m)]
    return ds

@lru_cache(maxsize=None)
def edges(p, st, layer, B):
    return _edges(p, st, ((layer-1)//2) % 2 == 0, B)
@lru_cache(maxsize=None)
def _edges(p, st, red, B):
    (u, z) = st; w = (p*pow(z, -1, 4*u)) % (4*u)
    out = []
    for v in range(1, B+1):
        if v % p == 0: continue
        for typ, nval in (('S', u+v), ('C', p+4*u*v)):
            for q in divisors(nval):
                if q % 4 != (3 if red else 1): continue
                b = -q if red else q
                for sel, r in (('x', z), ('y', w)):
                    if b % (4*u) != r: continue
                    bv = b % (4*v)
                    Z = bv if sel == 'x' else (p*pow(bv, -1, 4*v)) % (4*v)
                    out.append(((v, Z), (q, sel, typ)))
    return out

def S2(p, j, B):
    L = 4*j
    starts = [(u, 1 % (4*u)) for u in range(1, B+1) if u % p]
    # forward reachable sets by layer index
    fw = [set(starts)]
    for t in range(2*j-1):
        layer = 1+2*t
        nxt = set()
        for st in fw[-1]:
            for nst, _ in edges(p, st, layer, B): nxt.add(nst)
        fw.append(nxt)
    nverts = 2*j
    allowed = [fw[t] & fw[nverts-1-t] for t in range(nverts)]  # reversal invariance
    keys = set()
    def dfs(t, path, ed):
        if t == nverts-1:
            if path[-1][1] == 1 % (4*path[-1][0]): keys.add((tuple(path), tuple(ed)))
            return
        for nst, e in edges(p, path[-1], 1+2*t, B):
            if nst in allowed[t+1]: dfs(t+1, path+[nst], ed+[e])
    for s0 in allowed[0]:
        if s0[1] == 1 % (4*s0[0]): dfs(0, [s0], [])
    return keys

if __name__ != '__main__': sys.argv = ['x', '0', '0']
J = [int(c) for c in sys.argv[1]]
B0 = int(sys.argv[2]); sys.argv.pop(2)
for p in map(int, sys.argv[2:]):
    for j in J:
        rets = returns(p, 2*j)
        import time; t0=time.time(); k1 = S1(p, rets); print("S1 time", time.time()-t0, flush=True)
        B = B0
        t0=time.time(); k2 = S2(p, j, B); print('S2 time', time.time()-t0, flush=True)
        print(p, j, 'returns', len(rets), 'walk-keys S1', len(k1), 'B', B, 'S2(B)', len(k2), 'equal', k1 == k2,
              'S1-S2', len(k1-k2), 'S2-S1', len(k2-k1))
```

### s3.py

```python
from math import gcd, isqrt
import sys
sys.setrecursionlimit(10000)
from replay import K, matrix, rect, check_pair, state, divisors

def isprime(n):
    return n > 1 and all(n % d for d in range(2, isqrt(n)+1))

# (a) arithmetic implications behind bullets 2-3 for p = 1 mod 24
bad = 0; cnt = 0
for p in range(25, 300000, 24):
    if not isprime(p): continue
    cnt += 1
    d8 = {q % 8 for q in divisors(p+8)}
    if 5 in d8 and 7 not in d8: bad += 1
    d16 = {q % 8 for q in divisors(p+16)}
    if 3 in d16 and 5 in d16 and 7 not in d16: bad += 1
    d12 = {q % 12 for q in divisors(p+12)}
    if 7 in d12 and 5 in d12 and 11 not in d12: bad += 1
    if 3 in {q % 3 for q in divisors(p+12) if q % 3 == 0}: bad += 1
print('primes 1 mod 24 <3e5:', cnt, 'implication failures:', bad)

class Word:
    def __init__(s, p):
        s.p = p; s.d, s.x, s.y, s.z = 1, 0, 0, -p; s.f = []; s.g = []
    def stepf(s, b):
        assert b > 0 and b % 2 == 0
        s.d, s.x, s.y, s.z = b*s.d - s.x, s.d, b*s.y - s.z, s.y; s.f.append(b//2)
    def stepg(s, b):
        assert b > 0 and b % 2 == 0
        s.d, s.x, s.y, s.z = b*s.d - s.y, b*s.x - s.z, s.d, s.x; s.g.append(b//2)
    def step(s, tape, newd):
        nb = s.x if tape == 0 else s.y
        b, r = divmod(newd + nb, s.d); assert r == 0, (newd, nb, s.d)
        (s.stepf if tape == 0 else s.stepg)(b)
    def edge(s, q, sel, typ, newd):
        odd = 0 if len(s.f) % 2 == 1 else 1
        t1 = odd if sel == 'x' else 1-odd
        t2 = t1 if typ == 'S' else 1-t1
        s.step(t1, q); s.step(t2, newd)
    def close(s):
        odd = 0 if len(s.f) % 2 == 1 else 1
        s.step(odd, 1)
        assert len(s.f) % 2 == 0 and len(s.g) % 2 == 0
        assert s.x % 2 == 0 and s.y % 2 == 0 and s.x > 0 and s.y > 0
        s.f.append(s.x//2); s.g.append(s.y//2)
        return tuple(s.f), tuple(s.g)

def K4(p, lim=60):
    for u in range(1, lim):
        for v in range(1, lim):
            for w in range(1, lim):
                k3 = K((u, v, w)); k2 = K((v, w))
                # K(u,v,w,t) = 2t*K(u,v,w) - K(u,v)
                num = p + K((u, v))
                if num % (2*k3) == 0 and num // (2*k3) >= 1:
                    t = num // (2*k3); assert K((u, v, w, t)) == p
                    return u, v, w, t

def prefix4a(p, uvwt, m):
    u, v, w, t = uvwt
    a = K((v, w, t))//2; b = K((u, v, w))//2
    assert 4*a*b - p*(4*v*w - 1) == 1
    F = (a,); G0 = (u, v, w)
    # y = E_{1,3}'s g-neighbour E_{1,2}
    E = rect(p, F + (1,), G0 + (1,))  # dummy final digits for size
    y = E[1][2]; assert y % 2 == 0 and E[1][3] == 1
    G = G0 + (m + y//2,)
    E = rect(p, F + (1,), G + (1,))
    assert E[1][4] == 2*m
    st, wmate = state(p, F, G, E, 1, 4, 5)
    return st, wmate, F, G, E

out = []
for p in (409, 1129, 2089, 409*0+3889):
    if not isprime(p) or p % 24 != 1: continue
    k4 = K4(p)
    if not k4: out.append((p, 'noK4found')); continue
    okm = all(prefix4a(p, k4, m)[0] == (m, p % (4*m)) for m in range(1, 40) if m % p)
    out.append((p, k4, 'state(m,p mod 4m) ok m<40:', okm))
print(out)

# (i) end-to-end
from replay import _edges
def realize(p, verts, qs):
    W = Word(p); W.step(0, 2*verts[0][0])
    for t, (a, b) in enumerate(zip(verts, verts[1:])):
        red = (t % 2 == 0)
        opts = [e for nst, e in _edges(p, a, red, b[0]) if nst == b and e[0] == qs[t]]
        assert opts, (t, a, b, qs[t])
        W.edge(qs[t], opts[0][1], opts[0][2], 2*b[0])
        assert len(W.f) % 2 == 1 or len(W.g) % 2 == 1
    return W.close()
for p in (409, 2089, 3889):
    k4 = K4(p)
    st, wm, F, G, E = prefix4a(p, k4, 1)
    path = [(0,0),(1,0),(1,1),(1,2),(1,3),(1,4)]
    lab = [E[i][j] for i, j in path]
    X, _ = state(p, F, G, E, 1, 2, 3)
    T0, _ = state(p, F, G, E, 1, 0, 1)
    assert st == (1, 1) and T0[1] == 1
    qD = next(q for q in divisors(p+16) if q % 8 == 5)
    A = (1, 1); Dst = (2, 5)
    verts = [A, Dst, Dst, A, X, T0]
    qs = [3, qD, 3, lab[4], lab[2]]
    FG = realize(p, verts, qs)
    E2, h = check_pair(p, *FG)
    print(p, 'K4', k4, 'walk', verts, qs, 'word', FG, 'winding', (len(FG[0])+len(FG[1])-2)//4, 'h', h)
```
