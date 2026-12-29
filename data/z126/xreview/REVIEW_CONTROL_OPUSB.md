# REVIEW_CONTROL_OPUSB — independent hostile review of `notes/z126/CONTROL.md` at `f6bf5b9ce`

Reviewer: Claude Opus (B), cross-lab to the Astra author. Object: `git show f6bf5b9ce:notes/z126/CONTROL.md` and
`scripts/z126_control.py` (the whole diff `c284767f2..f6bf5b9ce`; there is no data). Focus §§3–5 as requested
(geometric crossing, the use of FREEFORM, synchronization and common cost, graph parity and quantifiers). §3 overlaps
reviewer A. I also read every main deduction of §§1–2 and §§6–7.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in any main deduction. There is no CLAIMED proof of ES, and
the note claims none. Every sharp claim that can be checked finitely survived independent replay (§2 below). The fixes
concern form, scope and wording, plus two small imprecisions (F7, F8). None changes a result.
**Triage: BARRIER-SCOPED + METHOD-CX + DATA**, as specified in F1. STATUS delta: none (I agree).

## 1. Line-by-line findings

**§1 (conventions, join).** The recurrence (1), `xy−dz=n`, the parities, and the ratio-monotone positivity are all
correct. I checked them by hand and replayed them (below). The join statement is TILT §1 (3), and it held on every
replayed pair. The reversal rule (complementary neighbours `≡−x,−y mod 2d`) was checked as well.

**§2 (composite controls).**
* *Reduction to one integer per switch.* `E_ij≡K_i K^G_j (mod n)`, so `E_ij−E_{i−1,j}≡(K_i−K_{i−1})K^G_j`. Given unit
  labels, the edge differences reduce exactly to `K_i−K_{i−1}`, for `i=1..N` on each tape. This is correct.
* *Necessity at primes.* The proof is a three-sentence sketch: the ideal-end denominator `±(K_i−K_{i−1})` is asserted,
  not displayed. I did not re-derive the EISEN §8 common-slit step. Numerically it holds for **all 819** enumerated
  prime returns (below), with every edge difference computed directly. See F3.
* *Family `n=19e−4`.* I replayed t=0..39 (minus multiples of 17): every member is a turn-unit winding-one formal return
  and a multiple of 3. So turn-unit is not a primality test, as the note says.
* *Certificates and winding-one lists.* Replayed. The claim "4545 none" is consistent with FRONTIER's "no Type II at
  4545". It relies on EISEN (7) being exhaustive, and I did not brute-force it independently.
* *All-winding exclusion.* This is the strongest claim of §2 and I checked it carefully.
  * The same-tape triple condition holds for any shuffle; `b|ac+n` holds for any shuffle, with `2b` for even b because
    the opposite diamond corner has b's parity.
  * `b²≤ac+n` uses label-sum minimality. The other diamond corner is always inside the rectangle.
  * In the step bound, a rise `δ≥√n` propagates: `c≥b+δ+(δ²−n)/a`. Positivity of all labels at composites follows from
    `E_NM=1` plus ratio monotonicity, which is purely algebraic.
  * The script's layer filter is a superset, since it drops the inequalities and uses a disjunction. Its use of
    `R=⌊√(n−1)⌋` is right for non-squares.
  * My own implementation reproduces the layer sizes exactly: 141 `[2,2]`, 561 `[4,3,3,2,2]`, 4545
    `[10,12,8,4,1,1]`, then empty. With the inequalities enforced too, 561 gives `[4,3,3,2,1]`.
  * **Correct, at every winding, with no length bound.**

**§3 (exact extension test).**
* *Necessity (purely algebraic).* I verified each step:
  * (3): `Ly−z=(ey+p)/d`, so `s′=(e(d−y)−p)/d`, and the change of representative is harmless mod `2e`.
  * The trap invariance: `δ≥r`, `0<(es−p)/d<e`, and `δ(es−p)/d−p=e(δs−p)/d≥0`.
  * The reversed trap uses that the complementary neighbours are `−x,−y mod 2d`.
  * The forced step: for `r>d>s` the only non-trap option is `δ=r−2d`, since any `δ≥r` re-enters the trap.
  * "Only g moves" is impossible because the labels strictly increase.
  * The case split is exhaustive (`r=d` would force `d|p`). Termination holds because `d<√p` gives `μ≤d²<p`.
  * The worked example at 37 was checked by hand: digit 24, forced g digit 2, then `(11,2,24,1)`, `r=s=9`, `rs=81≥37`.
* *Sufficiency (crossing).*
  * (4) is correct: `(df+x₀)(dg−y₀)=−p`. The line `Re w=−R` meets the semicircle on `[0,−p/S₀]` iff `0<RS₀<p`, in both
    sign cases.
  * Undoing S gives `≡I mod 2` with equal diagonal classes mod 4 (I checked the case of i, j both even by hand).
  * The row-line realization (`Y=D_pX M⁻¹` integral because adj M kills the row line mod p, and `Γ(2)→SL₂(F_p)` is
    onto) is THREE §8 / FREEFORM §1 verbatim.
  * Removing trailing next-letter powers changes the relative matrix only by `B^k` on either side. That preserves `d`
    and the neighbours mod `2d`, and lift-independence holds because the relative matrix is a cell invariant. The join
    is TILT (3), with `X≡−x₀≡−x`.
  * This is sound relative to EISEN §8 (strong connectivity) and THREE §8. Two gaps are only gaps of citation (F4):
    existence of an odd return at every prime is THREE §8, and the quotient-lift remark is implicit.
* *Sanity check.* The author's 23,576-prescription comparison replays. I extended it (below) to 73, 89, 101, 109, 241
  and 401 with a larger word set: 0 disagreements in 386,766 prescriptions. These include 2,248 acceptances only after
  forcing, and at 241 and 401 there are 252 acceptances with `d>√p` and no forcing, i.e. the large-d crossing regime.
  The comparison graph comes from z123 VERIFY's engine, not from CONTROL's algebra.

**§4 (small-label completion via FREEFORM (14)).** This is a faithful transposition of FREEFORM §13, with
`(K/z,−U/z)` replaced by `(a,b)=(x/d,y/d)`, `T=p/d²`, and a reflected terminal arm.
* Checked: `g=b−T/(f+a)` from C, and `Im f=Tt/(h²+t²)≍L`.
* `2k=a+T/h+O(1)` uses that height `≥1/2` with `|Re|<1` lies in Q; `k,l≥1`.
* The geodesic reading of both reduced itineraries uses the tree property of the tile duals, and positivity of both
  words. A common slit is excluded by orientation incompatibility (FREEFORM §4), which is what "EISEN §§8,10" should
  point to (F8).
* I re-derived the row formula `V₂=(a−2k)V₁−v√T`, using `z=(xy−p)/d`. The no-vertical-row argument is uniform in
  unbounded a, b: only `b+h=2l−ω` and `a−2k=−T/h+O(1)` enter.
* The witness joint compact is uniform: the f height is in `[L/25,L/2]` after translation, and the g witness is compact
  by the bounded-digit descent at the quadratic irrational `ω=2−√3`.
* (14) is quoted with its exact hypotheses ("stage-zero ordinary cells in the signed cover", any lifts). Winding parity
  is chosen by the terminal lift. The cost is `O(log p)+O(p^{4ξ}log p)` letters, and switches ≤ letters.
* I accept §4 relative to FREEFORM §§12–13 (Opus H). I did not re-audit (14). The quantifier and constant order is only
  implicit, and the §0 theorem sentence reads "∀p ∃c_ε" (F6).

**§5 (synchronization and common cost).**
* (1): `E₁₁=4us−p`, `x=2s`, `y=2u`, `z=1` were checked. Every interior A run is `o(√p)`: the arms' long runs are B on
  both tapes (`i=j=1`), the descents are bounded, the connector is `≪p^{4ξ}log p`, and `ξ<1/16`.
* An internal O visit would put `4u′s′>p` on a merged interior A run. The merged run is never a prescribed run, because
  both pieces use B on both tapes. This holds as stated and is retiming-invariant (it uses tape words only).
* (2), the common odd winding: padding every donor by one representative of each other distinct winding gives a common
  `Σ≪p^{2ε/3}`. Then `X·Y·X*` with Y symmetric odd is symmetric, of odd winding `2Σ+w_Y`, and has first-word ends
  `(u,s)`. This is correct.
* It is **not** CORNERS's `S_j` if that set ranges over first returns: the padded words visit O. The note says "not
  about first returns", but it should rename the set (F5).
* The 231961 example replays: X=57997=59·983, p prime, the residues of the divisors are `{1,5,11}` mod 27, and
  `p≡4 mod 27`. No `(u,w)` passes `u+w≡0` or `u+pw≡0` mod 27.

**§6 (sharp cut prices).**
* (7)–(10) were checked by hand. For bilinear labels `L(i−1,j)L(i,j−1)−L(i,j)L(i−1,j−1)=UV+λd=p`, and the boundary
  values give back x, y, z.
* For the final label, `E∝(dP−X)(dQ−Y)−p` with P, Q negative continued fractions above 1. The three-case monotonicity
  argument is correct.
* The subtraction step is legal: `L′d=Ld−x+X>0`, and `X>0` because `d|x` would force `d|p`.
* AM–GM gives (8) strictly. In the upper bound, `F₁=r₊+θ` with `θ∈(0,λ]`, `p−F₁F₂=2θ√(S²/4−p)+θ²`, and `i,j≥1` follows
  from `U,V≥−λ`.
* Specialization (11): `λ=p−ab`, `U=a−λ`. The fact `ab<p` uses the full-list ratio (both full ratios exceed
  `2u−1, 2s−1`, and their product is below p).
* The examples `u=(p−h)/2` force `s=1`. I checked this.
* **Independent exact BFS on the VERIFY graph** gave the minimal switches for the starts `(u,s)=((p−h)/2,1)` (table
  below). (8) holds, and at 101, h=1, the exact minimum ν=15 equals the leading term 15.01.

**§7 (all cuts, sharpness, strict crossings).**
* Centered `λ>0` at every cut follows from the two traps. (12) is the sum of (8) forwards and backwards (`H′=4ν−H`).
  Both were replayed at every cut `d>1` of every enumerated prime return.
* The existence proof of (13) is correct: (3) transports residue agreement along any path of the abstract grid, and a
  second application of (9) runs from the far end. F7 is a small slip there.
* Strict crossings: each case was checked.
  * The bad state entered by an f rise has `r=a`; a g move would break mixed optimality, since
    `d²−(d−a)(d−b)=(rs+(2d−r)(2d−s))/2>p`; and the rise is self-propagating (`s<s′<2e`, both products increase).
  * In the `μ=p` endgame, `d≤(p+1)/2` comes from the strict mixed peak, and `λ=2` contradicts (12) when
    `ν+1≤√p/2`.
  * Replayed on the label-sum-minimal shuffles of all enumerated prime returns.

## 2. Independent replay (own code; `mktemp -d`, `ulimit -v ≤3 GB`, one process, each run <35 s)

* Author script `scripts/z126_control.py` at `f6bf5b9ce` (with `z123_verify.py` from the same commit): `ok`, 0.6 s. The
  output matches the note: the lists for 141 and 561, 4545 none, the layer sizes, and positives
  `57,108,115,161,145,161,206,204`.
* **Own enumerator** (Appendix A, `xcheck.py`). It enumerates bounded F, decodes G by even negative continued fractions,
  and checks `is_return` with independent matrix code.
  * Coverage at primes: 13 (139), 17 (91), 29 (64), 37 (96), 41 (50), 53 (67), 61 (100), 101 (201), 113 (11), for 819
    prime returns of lengths 3–7.
  * Composites: 129 (21) and 141 (6).
  * On every prime return and every cut (44,019 cuts), the following hold:
    * `E_NM=1` and positivity;
    * turn-unit (§2 necessity);
    * reverse and star are returns;
    * the §3 rule accepts every prefix, and its forced digits equal the actual next digits;
    * (8) raw and centered, centered `λ>0` even, and (12);
    * on the minimal shuffle, `|Δ|<√p` and `μ≤p`, with `μ<p` whenever `4(ν+1)²≤p`.
  * 46,633 TILT-(3) joins at equal states (pairs drawn from the first six occurrences of each state, self-pairs included): all are returns.
  * At 141, none of the 6 found returns is turn-unit (consistent with §2). At 129, 2 of 21 are turn-unit (the family).
* **§2 exclusion** with my own layer code (Appendix B), and the 4545 certificates (gcd lists `1,9,3,3,3,3; 3,3,3,3,9,1`;
  the five is unit with gcds `1,5; 15×16,5,1`): all reproduce.
* **§3 versus the graph**, extended:

  | p | prescriptions | accept | accept after forcing | disagree |
  |---|---|---|---|---|
  | 73 | 39,601 | 381 | 268 | 0 |
  | 89 | 42,849 | 446 | 308 | 0 |
  | 101 | 45,369 | 435 | 292 | 0 |
  | 109 | 47,089 | 469 | 306 | 0 |
  | 241 | 80,089 | 606 | 396 | 0 |
  | 401 | 131,769 | 977 | 678 | 0 |

* **(8)/(11) versus the exact minimum** (Appendix C: 0-1 BFS over cell × last letters × match position on the VERIFY
  graph, minimizing switches):

  | p | u,s | λ | exact min switches (ν) | (8): 4ν > | (11) leading term |
  |---|---|---|---|---|---|
  | 101 | 50,1 | 2 | 60 (15) | 58.05 | 15.01 |
  | 101 | 49,1 | 4 | 32 (8) | 27.52 | 7.38 |
  | 101 | 48,1 | 6 | 20 (5) | 17.35 | 4.84 |
  | 241 | 120,1 | 2 | 140 (35) | 133.52 | 33.88 |
  | 241 | 119,1 | 4 | 72 (18) | 65.26 | 16.82 |
  | 241 | 118,1 | 6 | 48 (12) | 42.51 | 11.13 |

**Not checked:**
* the geometric necessity proof of §2 (numerical only);
* EISEN §§8,10 connectivity and signs, and the THREE §8 realization (taken as inputs);
* FREEFORM (14) and the hierarchy (not re-audited);
* the §4 clearance and compactness, beyond the row computation and the parallel with FREEFORM §13;
* the asymptotic upper bounds in (9), (11) and (13), beyond algebra and the two BFS tables;
* exhaustiveness of EISEN (7) for "4545 none";
* the CORNERS and TILT §5 comparisons in "What remains".

## 3. Required fixes (by location)

* **F1 §0 Triage.** "METHOD-CX / NULL for one-turn forcing; positive constrained supply…" is not an AGENTS class, and
  no "one-turn forcing" statement is identified. Suggested:
  * BARRIER-SCOPED, one FRONTIER §6 line: the prescribed-extreme-head price (8)/(11), and "price-one needs
    `6λ>a+b+2√p`";
  * METHOD-CX: 231961 (full simultaneous symmetric pools do not give the CORNERS tests), and 4545 (a unit winding three
    with no formal winding one);
  * DATA, or a FRONTIER §4 F3 hint: turn-unit kills 141, 561 and 4545 at all windings, but not the `19e−4` family.
* **F2 §0 Label / CERTIFIED.** Replace "no independent replay of the extinction computation yet" with a pointer to
  this review's replay, keeping its exact coverage.
* **F3 §2 "Necessity at primes".** Display the denominator computation, i.e. the bottom rows and the ideal ends `∓1` in
  the original chart, or cite where TILT §1 or SWITCH §1 proves it. State that the claim is PROVED relative to EISEN §8,
  and that the numerics are corroboration only.
* **F4 §3.** Cite THREE §8 for "an odd return exists at every prime" (needed for the parity sentence), and TILT §1 (3)
  for the join. Add one sentence on why the cut found on a path in the finite quotient has relative matrix (4) up to
  `B^k`: the relative matrix is a cell invariant (FREEFORM §1).
* **F5 §5(2).** Name the set. It is `S_j` taken over all (padded, non-first) symmetric returns. Say explicitly that it
  does not populate a first-return `S_j` of CORNERS §2, if that is the intended reading there.
* **F6 §4 quantifiers.** Rephrase as "for each ε there are `c_ε>0` and `p₀(ε)` such that for all primes `p≥p₀`…".
  Make the order of constants explicit, as FREEFORM §13 does: ε → ξ → (ω, L) → `J_*` ⊇ witnesses → θ → `r₀` → `T₀`
  → `c_ε` → `p₀`.
* **F7 §7 existence of (13).** "The factors in (10) are at most `2√p`" should read "`<2√p+λ`", since `S<2√p+λ`.
  Positivity still holds because `λ(2√p+λ)<p` for small `b_ε`. Also say that i, j are chosen as in the upper-bound
  proof of §6.
* **F8 §4.** "No common slit traversed, by EISEN §§8,10" should cite the orientation-incompatibility argument of
  FREEFORM §4/§13 (both itineraries positive ⇒ no common slit), or give the determinant check as §13 does.
* **F9 (notation, form).** The symbols are overloaded across sections:
  * `e` has four meanings (§2 `(a+b)/c`, §3 new label, §5 `4us−p`, F-table);
  * `R` (§2 √-bound vs §3 representative), `s` (residue vs power), `a,b` (§2, §4, §6), `z₀` (§2 power vs §3 entry);
  * `S` vs `S₀`.

  Rename them locally. §0 "small terminal label" means the label at the prescribed cut. "Small complementary
  parameter" means small λ.

Optional: state in §6 that (8) needs both remaining lists to be nonempty. This is automatic from the definition of a
prescription.

## Appendix A — `xcheck.py` (enumerator and all-cut checks)
```python
"""Independent replay for REVIEW_CONTROL_OPUSB (Opus). Own matrix/continuant code.
Enumerate formal returns with bounded F, decode G by even negative CF, then test
CONTROL §§1-3,6-7 claims on every cut."""
import sys
from itertools import product
from math import gcd, isqrt

def mul(X, Y):
    return (X[0]*Y[0]+X[1]*Y[2], X[0]*Y[1]+X[1]*Y[3], X[2]*Y[0]+X[3]*Y[2], X[2]*Y[1]+X[3]*Y[3])

def word_matrix(ds):
    M = (1, 0, 0, 1)
    for i, t in enumerate(ds):
        k = t//2
        M = mul(M, (1, 0, 2*k, 1) if i % 2 == 0 else (1, -2*k, 0, 1))
    return M

def K(ds):
    a, b = 1, 0  # K(), K(_-1)
    for t in ds:
        a, b = t*a - b, a
    return a

def E(n, F, G, i, j):
    kf2 = K(F[1:i]) if i > 0 else 0
    kg2 = K(G[1:j]) if j > 0 else 0
    return K(F[:i])*K(G[:j]) - n*kf2*kg2

def is_return(n, F, G):
    if len(F) % 2 == 0 or len(G) % 2 == 0 or len(F) < 3 or len(G) < 3:
        return False
    if any(t < 2 or t % 2 for t in F+G):
        return False
    a, b, c, d = word_matrix(F)
    return c % n == 0 and word_matrix(G) == (d, c//n, n*b, a)

def decode(M, maxlen=41):
    """Find even digit list W (odd length) with word_matrix(W)==M, by peeling last letters."""
    # Bottom row of word matrix for digits t0..tN is +-(K(t0..tN), K(t0..t_{N-1})) up to order.
    # Simpler: try greedy peel from the right using the ratio of the bottom row.
    out = []
    cur = M
    for _ in range(4000):
        if cur == (1, 0, 0, 1):
            break
        a, b, c, d = cur
        # last run is A (if current length even index) or B; try both, pick the one making entries smaller
        best = None
        for letter in (0, 1):
            # peel full run: find k>0 with cur * X^-k smaller
            if letter == 0:  # right mult by A^-k: col0 -= 2k col1
                if d == 0: continue
                k = round(c/(2*d)) if True else 0
                if k <= 0: continue
                nxt = (a-2*k*b, b, c-2*k*d, d)
            else:  # right mult by B^-k: col1 += 2k col0
                if c == 0: continue
                k = round(-d/(2*c))
                if k <= 0: continue
                nxt = (a, b+2*k*a, c, d+2*k*c)
            size = sum(abs(v) for v in nxt)
            if size < sum(abs(v) for v in cur) and (best is None or size < best[0]):
                best = (size, letter, k, nxt)
        if best is None:
            return None
        _, letter, k, nxt = best
        out.append((letter, 2*k))
        cur = nxt
    else:
        return None
    out.reverse()
    # merge into alternating list starting with A
    ds = []
    expect = 0
    for letter, t in out:
        if ds and letter == last:
            ds[-1] += t
        else:
            if not ds and letter != 0:
                return None
            ds.append(t)
        last = letter
    if word_matrix(ds) != M:
        return None
    return tuple(ds)

def returns(n, maxd, lens):
    res = []
    for L in lens:
        for F in product(range(2, maxd+1, 2), repeat=L):
            a, b, c, d = word_matrix(F)
            if c % n:
                continue
            G = decode((d, c//n, n*b, a))
            if G and is_return(n, F, G):
                res.append((F, G))
    return res

def isprime(m):
    return m > 1 and all(m % q for q in range(2, isqrt(m)+1))

def state(n, F, G, i, j):
    st = (1, 0, 0, -n)
    for t in F[:i]:
        d, x, y, z = st; st = (t*d-x, d, t*y-z, y)
    for t in G[:j]:
        d, x, y, z = st; st = (t*d-y, t*x-z, d, x)
    if i >= 1 and j >= 1:
        assert st == (E(n,F,G,i,j), E(n,F,G,i-1,j), E(n,F,G,i,j-1), E(n,F,G,i-1,j-1))
    assert st[0] == E(n,F,G,i,j)
    return st

def extension(p, F, G):
    """§3 rule, own implementation with own state recurrences."""
    st = (1, 0, 0, -p)
    for t in F:
        d, x, y, z = st; st = (t*d-x, d, t*y-z, y)
    for t in G:
        d, x, y, z = st; st = (t*d-y, t*x-z, d, x)
    forced = []
    while True:
        d, x, y, z = st
        if d <= 0 or d % p == 0:
            return False, forced
        r, s = (d-x) % (2*d), (d-y) % (2*d)
        if min(r*s, (2*d-r)*(2*d-s)) < p:
            return True, forced
        if r > d > s:
            e = r-d; t = (e+x)//d
            st = (t*d-x, d, t*y-z, y); forced.append(('f', t))
        elif s > d > r:
            e = s-d; t = (e+y)//d
            st = (t*d-y, t*x-z, d, x); forced.append(('g', t))
        else:
            return False, forced

def main():
    stats = {}
    allret = {}
    for n, maxd, lens in [(13, 26, (3,)), (17, 34, (3,)), (29, 30, (3,)), (37, 38, (3,)), (37, 12, (5,)),
                          (41, 42, (3,)), (53, 54, (3,)), (61, 62, (3,)), (13, 12, (5,)), (17, 12, (5,)),
                          (29, 10, (5,)), (13, 6, (7,)), (17, 6, (7,)), (101, 102, (3,)), (113, 10, (5,)),
                          (141, 10, (5,)), (561, 8, (5,)), (141, 6, (7,)), (129, 70, (3,))]:
        R = returns(n, maxd, lens)
        allret.setdefault(n, set()).update(R)
    for n in sorted(allret):
        R = sorted(allret[n])
        prime = isprime(n)
        cnt = dict(ret=len(R), turnunit=0, unit=0, revok=0, starok=0, cuts=0, ext_ok=0, b8=0, mu_ok=0, joins=0, joinok=0)
        cutstates = {}
        for F, G in R:
            N, M = len(F)-1, len(G)-1
            nu = (N+M)//4
            lab = [[E(n, F, G, i, j) for j in range(M+1)] for i in range(N+1)]
            assert lab[N][M] == 1 and min(map(min, lab)) > 0
            unit = all(gcd(v, n) == 1 for row in lab for v in row)
            diffs = []
            for i in range(N+1):
                for j in range(M+1):
                    if i < N: diffs.append(lab[i+1][j]-lab[i][j])
                    if j < M: diffs.append(lab[i][j+1]-lab[i][j])
            tu = unit and all(gcd(v, n) == 1 for v in diffs)
            cnt['unit'] += unit; cnt['turnunit'] += tu
            if prime: assert tu, (n, F, G)
            cnt['revok'] += is_return(n, F[::-1], G[::-1])
            cnt['starok'] += is_return(n, G[::-1], F[::-1])
            if not prime:
                continue
            p = n
            # label-sum minimizing shuffle via DP
            INF = float('inf')
            best = [[INF]*(M+1) for _ in range(N+1)]; prv = {}
            best[0][0] = lab[0][0]
            for i in range(N+1):
                for j in range(M+1):
                    if i == j == 0: continue
                    for (a, b) in ((i-1, j), (i, j-1)):
                        if a >= 0 and b >= 0 and best[a][b] + lab[i][j] < best[i][j]:
                            best[i][j] = best[a][b] + lab[i][j]; prv[(i, j)] = (a, b)
            path = [(N, M)]
            while path[-1] != (0, 0): path.append(prv[path[-1]])
            path.reverse()
            for (i0, j0), (i1, j1) in zip(path, path[1:]):
                assert abs(lab[i1][j1]-lab[i0][j0])**2 < p
            for (i, j) in path:
                d, x, y, z = state(p, F, G, i, j)
                r, s = (d-x) % (2*d), (d-y) % (2*d)
                mu = min(r*s, (2*d-r)*(2*d-s))
                assert mu <= p
                if (nu+1)**2*4 <= p: assert mu < p
            cnt['mu_ok'] += 1
            for i in range(N+1):
                for j in range(M+1):
                    d, x, y, z = state(p, F, G, i, j)
                    assert x*y - d*z == p
                    cnt['cuts'] += 1
                    ok, forced = extension(p, F[:i], G[:j])
                    assert ok
                    fi = [t for a, t in forced if a == 'f']; gj = [t for a, t in forced if a == 'g']
                    assert tuple(fi) == F[i:i+len(fi)] and tuple(gj) == G[j:j+len(gj)]
                    cnt['ext_ok'] += 1
                    H = i+j
                    # raw (8): needs lambda>0
                    U, V = d-x, d-y; lam = x+y-d-z
                    if lam > 0:
                        assert (4*nu-H+2)*lam > U+V and ((4*nu-H+2)*lam-U-V)**2 > 4*p
                    if d > 1:
                        X, Y = x % (2*d), y % (2*d); U, V = d-X, d-Y
                        lam, rem = divmod(p-U*V, d)
                        assert rem == 0 and lam > 0 and lam % 2 == 0
                        A1 = (4*nu-H+2)*lam-U-V; A2 = (H+2)*lam+U+V
                        assert A1 > 0 and A2 > 0 and A1*A1 > 4*p and A2*A2 > 4*p
                        assert lam*lam*(nu+1)**2 > p
                        cnt['b8'] += 1
                    if 0 < i < N and 0 < j < M:
                        cutstates.setdefault((d, x % (2*d), y % (2*d), i % 2, j % 2), []).append((F, G, i, j))
        # joins: prefix of R1 at cut with state S joined to reversed suffix of R2 at cut with same state
        if prime:
            for key, lst in cutstates.items():
                for (F1, G1, i1, j1) in lst[:6]:
                    for (F2, G2, i2, j2) in lst[:6]:
                        d = key[0]
                        _, x, y, _ = state(n, F1, G1, i1, j1)
                        X = E(n, F2, G2, i2+1, j2); Y = E(n, F2, G2, i2, j2+1)
                        assert (x+X) % (2*d) == 0 and (y+Y) % (2*d) == 0
                        Fj = F1[:i1] + ((x+X)//d,) + F2[i2+1:]
                        Gj = G1[:j1] + ((y+Y)//d,) + G2[j2+1:]
                        cnt['joins'] += 1; cnt['joinok'] += is_return(n, Fj, Gj)
        print(n, 'prime' if prime else 'comp', cnt)
        stats[n] = cnt
    print('ok')

if __name__ == '__main__':
    main()
```

## Appendix B — §2 layers, 19e−4 family, 4545 certificates, 231961 (imports Appendix A)
```python
from math import gcd, isqrt
from xcheck import is_return, E, K
def layers(n, strict):
    R = isqrt(n-1)
    while R*R >= n: R -= 1
    cur = {(1,b) for b in range(2, R+2, 2) if gcd(b,n)==1 and (b-1)%3}
    sizes=[]; depth=0
    while cur:
        sizes.append(len(cur)); depth+=1
        assert all(b!=1 for _,b in cur) and depth < 50
        nxt=set()
        for a,b in cur:
            for c in range(max(1,b-R), b+R+1):
                if (c-b)%2==0 or (c-b)%3==0 or gcd(c,n)!=1: continue
                same = (a+c)%(2*b)==0 and (not strict or a+c>=2*b)
                m = b if b%2 else 2*b
                mixed = (a*c+n)%m==0 and (not strict or b*b<=a*c+n)
                if same or mixed: nxt.add((b,c))
        cur=nxt
    return sizes
for n in (141,561,4545):
    print(n, layers(n,False), layers(n,True))
# composite family
for t in range(0,40):
    e=7+12*t; n=19*e-4
    if n%17==0: continue
    W=5*e-1; F=(2,10,2*W)
    assert is_return(n,F,F[::-1]) and n%3==0
    N=2
    lab=[[E(n,F,F[::-1],i,j) for j in range(3)] for i in range(3)]
    assert all(gcd(v,n)==1 for r in lab for v in r)
    diffs=[lab[i+1][j]-lab[i][j] for i in range(2) for j in range(3)]+[lab[i][j+1]-lab[i][j] for i in range(3) for j in range(2)]
    assert all(gcd(v,n)==1 for v in diffs)
print('family ok')
# 4545 certificates
for F,G in [((2,6,14,2,2,20,2482),(2482,20,2,2,14,6,2)),((302,4,2606),(16,)+(2,)*15+(12,4,2))]:
    n=4545; assert is_return(n,F,G)
    N,M=len(F)-1,len(G)-1
    lab=[[E(n,F,G,i,j) for j in range(M+1)] for i in range(N+1)]
    print('4545 unit', all(gcd(v,n)==1 for r in lab for v in r), 'winding',(N+M)//4,
      [gcd(n,K(F[:i+1])-K(F[:i])) for i in range(N)], [gcd(n,K(G[:i+1])-K(G[:i])) for i in range(M)])
# 5 example
p=231961; e=27; X=(p+e)//4
print('p prime', all(p%q for q in range(2,isqrt(p)+1)), p%4, X, (p+e)%4, p%27)
divs=[u for u in range(1,X+1) if X%u==0]
print('divisors',divs, sorted({u%27 for u in divs}))
print('II-type u+w', [(u,w) for u in divs for w in divs if (u+w)%e==0], 'mixed', [(u,w) for u in divs for w in divs if (u+p*w)%e==0])
```

## Appendix C — exact prescribed-start minimum (needs `scripts/z123_verify.py`); §3 graph comparison `t2.py`
```python
import sys
from collections import deque
from math import sqrt
from array import array
import z123_verify as verify
def minwind(p, out, u, s, parity=None):
    # prescribed: f = A^u then B ; g = A^s then B. Positions 0..u+1 (u+1 = done)
    U1, S1 = u+2, s+2
    ncell = len(out)//4
    size = ncell*4*U1*S1*2
    INF = 255*255
    dist = array('i', [INF])*size
    def idx(c, st, pf, pg, par): return ((((c*4+st)*U1+pf)*S1+pg)*2+par)
    def need(pos, n):  # letter required at position pos on tape with run n, or None
        if pos <= n-1: return 0
        if pos == n: return 1
        return None
    start = idx(0, 0, 0, 0, 0); dist[start] = 0
    dq = deque([(0, 0, 0, 0, 0)])
    best = None
    while dq:
        c, st, pf, pg, par = dq.popleft()
        dcur = dist[idx(c, st, pf, pg, par)]
        if best is not None and dcur >= best: continue
        for k in range(4):
            j = out[4*c+k]
            if j < 0: continue
            side, let = k >> 1, k & 1
            nf, ng = pf, pg
            if side == 0:
                r = need(pf, u)
                if r is not None:
                    if r != let: continue
                    nf = pf+1
            else:
                r = need(pg, s)
                if r is not None:
                    if r != let: continue
                    ng = pg+1
            b = 1 << side
            old = (st >> side) & 1
            nst = (st & ~b) | (let << side)
            sw = int(old != let)
            # winding parity tracked via switch count mod 8 is not enough; track total switches only
            nd = dcur + sw
            key = idx(j, nst, nf, ng, 0)
            if nd < dist[key]:
                dist[key] = nd
                if sw: dq.append((j, nst, nf, ng, 0))
                else: dq.appendleft((j, nst, nf, ng, 0))
                if j == 0 and nst == 0 and nf == u+1 and ng == s+1:
                    if best is None or nd < best: best = nd
    return best
for p in map(int, sys.argv[1:]):
    out = verify.graph(p)[1]
    print('p', p, 'cells', len(out)//4)
    for (u, s) in [((p-1)//2, 1), ((p-3)//2, 1), ((p-5)//2, 1)]:
        if 4*u*s <= p: continue
        sw = minwind(p, out, u, s)
        a, b = 2*u-1, 2*s-1; lam = p-a*b; U, V = a-lam, b-lam
        lb = (U+V+2*sqrt(p))/lam  # 4nu - 2 + 2 > lb
        print(' u,s', u, s, 'lambda', lam, 'min switches', sw, 'nu', sw/4, 'LB(8) 4nu >', round(lb, 2), 'pred (11)', round((a+b+2*sqrt(p))/(4*lam), 2))

# ---- t2.py ----
import sys, time
from itertools import product
import z123_verify as verify
from z126_control import physical
from xcheck import extension
for p in map(int, sys.argv[1:]):
    t=time.time()
    out = verify.graph(p)[1]
    words = {(2*u,) for u in range(1, (p+3)//2)}
    for i in range(4):
        words.update(product((2, 4, 6, 8), repeat=i))
    words.update(product((2,10,30),repeat=4))
    yes=bad=forcedacc=0
    for f, g in product(words, repeat=2):
        ok, fr = extension(p, f, g)
        ph = physical(out, f, g)
        if ok != ph: bad+=1
        yes += ok; forcedacc += ok and bool(fr)
    print(p, len(words)**2, 'accept', yes, 'accept-after-forcing', forcedacc, 'disagree', bad, round(time.time()-t,1))
```

Run each as `(ulimit -v 3000000; timeout 170 uv run --offline --no-project python -B FILE [primes])` in a scratch directory with `z123_verify.py`, `z126_control.py` from `f6bf5b9ce` and `xcheck.py`.
