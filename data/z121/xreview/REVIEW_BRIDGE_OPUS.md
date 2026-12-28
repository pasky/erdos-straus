# Opus cross-review of z121 BRIDGE (hostile, independent)

Reviewer: Claude Opus 5.5 (session z121-rbridge), 2026-12-28. Author: Astra (GPT lane).
Pins reviewed: **d18a3307c** (`11bdbc0f9..d18a3307c`, §§0–3) and **8014e3e42** (`d18a3307c..8014e3e42`: new §0 and §4,
"sharp 3/5"). **The final verdict is for 8014e3e42.** `sha256(git show 8014e3e42:notes/z121/BRIDGE.md)=75df9434…f74d5`.
I did not modify the note.

## Verdict: **ACCEPT-WITH-FIXES** at 8014e3e42 (minor; no change to any claim's truth or scope) → **ACCEPT at 2eb5cd614** (see Addendum)

Every finite and arithmetic claim I could replay is correct (§3 below). I found no counterexample to any stated theorem.
The proofs I read line by line (§1 boundary orders and exterior wall, §2 uniform long case, §3 identities and converse,
all of §4 including sharpness) are correct, apart from one missing implication in §2 and two under-justified steps in §4.
None of these is a counterexample, and each can be repaired locally. Nothing here is an ES claim, and the note does not
claim one. Its scope line ("One prescribed prime p≡1 (4) … forces the missing part at a candidate, not the occurrence …
No ES or eventual ES claim") is accurate.

**Exact scope accepted.** At a fixed prime `p≡1 (4)`:
1. (§1) The ordered bridge lemma holds, and a short exterior-cut bridge never has winding one. In fact any winding-one output that uses
   a strict exterior L–M cut has `e>4s`, so it cannot use two such cuts, one at each end. These rest on the SPLICE
   §§12,14 tree/Helly machinery.
2. (§2) Under `p>4w²(2v+3)(2v+4)`, winding one at the candidate holds iff `m(u,v+1)≤4`, iff a long bridge exists at `k=−2, h=v+1`
   with total price ≤3. See fix F1.
3. (§3) The order test (5) is an **exact reformulation** of the winding-one (Type II-shaped) set: it holds iff (1) holds,
   with `v=r_u+r_w`. At every winding-one triple both through-A prices are ≤1.
4. (§4) Two one-switch approaches of length `⌈3v/5+1/2⌉` (equivalently `Y_u,Y_w≥6v/5`) at a candidate force winding one.
   If `Y_u,Y_w>v` and the winding is not one, there is no positive partner and `J(u),J(w)` have opposite parities.
   The leading constant 3/5 cannot be lowered, even in `p≡1 (840)` with negative sign (Dirichlet + reciprocity).

None of these produces a hit at a prescribed prime. The note's residual gap paragraph says exactly that.

## 1. What was independently checked (replayable)

The scripts are in the Appendix (`/tmp/bridge_rv/*.py` on the review box; they import only `scripts/z120_splice*.py`
from the repo). They were run as `ulimit -v 1000000; timeout 1500 uv run --offline --no-project python -B …`, one process,
in under 2 minutes in total. Ground truth for winding one is the integer system (1): `t=(4uvw−u−w)/p` is a positive integer
dividing both `vw` and `vu`. I cross-checked it against the repo's `all_ii` (for p≤400, by an O(p²) enumeration) and against
`direct()==2`, the stripping of `HPH⁻¹` (for p≤120).

| claim (location) | replay | result |
|---|---|---|
| §3 (5) ⇔ winding one, `v=r_u+r_w` | exact set equality on all 95 primes `p≡1 (4)` in 5..1200 (3,736 triples) and at 3361, 4001, 8017 | **equal** |
| §3 identities `Y_u=(2SJ−1)/C`, `Y_u−1/(2u)=2pD_u`, `C,E>0` | exact rationals, every u at those primes | ok |
| §3 `a_u` = largest ≤1-switch vertex below `2u/p` | brute-force vertex enumeration, p≤120 | ok |
| §3 "both through-A prices ≤1" at winding one | `price()` (SPLICE §13 recursion) at every winding-one triple, p≤1200 | ok (sharper than SPLICE §13.2's 2; consistent with it) |
| §2 uniform long case: winding one ⇔ `m(u,v+1)≤4` under (4); `m(w,v+2)=0`; `e>4s`; `0<j<j+1<u` | all candidates satisfying (4), all p≡1 (4) below 30,000: 49,387 candidates, 12,810 of winding one | ok |
| §2 terminal chart: `y(Q(−1/n))=2v+1/(p/n−2w)∈(2v+1,2v+2)`, `n<2z` | exact Möbius at every winding-one candidate above | ok |
| §2 (4) is needed | without (4) the equivalence already fails at p=5, (2,1,1): winding one but `m(2,2)=∞` | (4) is substantive |
| §2 example at 409 (`(117,2,1)`, `(s,t,z)=(1,2,117)`, and the four vertex/interval memberships) | exact | ok |
| §2 241 comparison `(62,9,1)`; §1 3361 return `(841,10,29),(1,290,29)` with `e=3≤4s,4z` | exact | ok |
| §4 (7): a length-l approach exists ⇔ `Y_u>2l−1` | approach length computed **without Y**, by the SPLICE §13 recursion on the shadow `((2u−1/(2l−1))/p,2u/p)` with a common-slit stop; every u, p≤400 | ok |
| §4 3/5 theorem, approach form | every candidate (u,w) at p≤400 (714 candidates satisfy the antecedent) | all have winding one |
| §4 `Y_u,Y_w≥6v/5` ⇒ winding one | every candidate at all p≡1 (4) up to 2600 (~92.6M candidates) | ok |
| §4 alternative (both `Y>v`, not winding one ⇒ `direct()<0`, opposite J parity, failing side has J odd ≥3, `Y<2Jv/(2J−1)`, exactly one side fails) | 30 such candidates among 10,186 with both `Y>v`, p≤2600 | ok; largest `min(Y)/v` over the alternatives is 1.096 < 6/5 |
| §4 sharpness family `f=840m−5`, `u=f+5`, `w=(p+f)/4` | m=1,2, the first three prime p each (e.g. 5,049,241; 13,505,521): `p≡1 (840)`, congruence, `f(4uv−1)=5p+4u`, `χ_p(4uv−1)=−1`, `J=3`, exact `Y_u,Y_w`, `Y_u<2v−1/(2w)`, **no positive partner** (`direct()<0`), both length-`⌈11v/20⌉` approaches present by the recursion | ok |

By hand I re-derived the following. In §1: the six boundary positions L₀…R₁ in y, both displayed cyclic orders, the alternation of L/M
and M/R, the two-sided alternation used to exclude α>β, and the exterior-wall chain `2j+1>x₋ ⇒ 2i>x₀ ⇒ e>4s`
(including the witnesses showing that O and P·O are outside the disks). In §1 I also checked the double-cut contradiction `2e>4(s+z)≥4e`
and the reduction of the short case to SPLICE (16) with `s/e<1/4`. In §2 I checked every inequality in 1⇒3. In §3 I checked (6) ⇔ (5), the equality
case, the converse and the no-wrap bound. In §4 I checked each displayed identity and inequality, the parity chain, (9), and the sharpness
computations (S, E, J, C, R, K, D and the sign, where `χ_p(m)=1` uses `p≡1 mod u`).

## 2. Not independently checked

* The **geometric** halves: the §1 ordered-bridge lemma (the tree-interval and Helly argument, and realising ordered cuts), and
  the strict-inequality splice in §3. I read them and checked the boundary orders, but I did not build a piece/M-path engine. §3's
  conclusion is confirmed indirectly by exact set equality. The §1 short-case impossibility and the existence of
  the M pieces are not confirmed by any computation.
* The upstream inputs (SPLICE §§1–2,12–14; EISEN §§5,6,8,10; MINWIND §5). I took them as their reviewed statements. I did not re-audit them.
* Priority and novelty. §3 is an internal reformulation of Type II solvability. I did not search the literature for
  equivalent interval criteria.

## 3. Attempts to break the strongest claims

* **§3 "exact".** I looked for wrap (`v=r_u+r_w+p`), boundary equality and pole cases. Set equality held at every prime tested,
  including the large-v solutions at 4001 and 8017. The equality case `J=2t` is purely arithmetic, and I checked it.
* **§4 the 3/5 theorem.** It is stated for an arbitrary candidate v, which is not a priori `r_u+r_w`. I tested it on every candidate
  (all ~92.6M (u,w) pairs, p≤2600), not only on those with `v=r_u+r_w`. There were no failures, but see F2. The near-misses are as predicted:
  every alternative has `J=3` on the failing side and `Y/v<6/5`. The smallest alternative found is p=701, `(20,3,179)`
  with `Y_u/v=1.039`.
* **§4 sharpness.** I instantiated the family at concrete primes and confirmed that there is **no** positive partner at all, not
  just no winding-one partner. The sign is negative and both subcritical approaches exist.
* **§2 equivalence.** I removed (4): it fails at once. With (4) there were no failures in 49k candidates.

## 4. Required fixes (by location)

* **F1 (§2, "Uniform long case", the 1⇔2⇔3 proof).** The text proves 2⇒1, 1⇒3 and 3⇒1, but never 1⇒2 or 3⇒2.
  Add the following: under 3, the L–M exterior cut alone (L₀M₀L₁M₁ alternate) splices to an outgoing arm through
  `A^u B^(v+1) A`, so `m(u,v+1)≤p_L+p_M+1≤4`. (The replay confirms 1⇔2.)
* **F2 (§4, proof of the short-approach theorem, "proving the sufficient threshold by §3").** §3 is stated for `v=r_u+r_w`,
  but §4 applies it to an arbitrary candidate v. Add one sentence: (6) at the candidate v already rules out `v=r_u+r_w+p`.
  This holds either because §3's strict-case splice uses only (6) and the congruence, or because a ≤1-switch vertex cannot lie beyond the
  common B slit at `r_u+(p+1)/2` (the opposite-sign crossing of SPLICE §13). Numerically it is fine.
* **F3 (§4, the "alternative" paragraph).** Two points are asserted without justification: "the compulsory g image of 0,
  `x=2t/q`", and "a positive partner would have initial A exponent S". Both are needed for a partner of arbitrary winding, not
  just winding one. Cite or prove them in 2–3 sentences: where x comes from for a general positive partner, and why its
  first run is forced to be `A^S` before the even-gap step of SPLICE §13. Also note explicitly that (6) cannot fail on both sides (the parities
  would contradict). The conclusion is confirmed on 36 instances (30 small, 6 sharpness).
* **F4 (§4, notation).** The section reuses `f, C, D, L, M, H, F, B` as integers, while the same letters mean the first tape and f slits,
  the quadrangle, half-disks, the §1 pieces L and M, the intertwiner H, F-type cusps, and the letter B. "f exit" and "f=840m−5" occur a few lines
  apart. Rename the §4 integers (e.g. `E′,C′,…`, `φ=840m−5`, and a constant other than B). This is editorial but needed for
  hostile readability.
* **F5 (§0 Triage).** BARRIER-SCOPED fits §1 (the short exterior bridge cannot pay) and the §4 sharpness (a method
  counterexample for the subcritical approach test). §§2–3 and the §4 theorem are **exact reformulations or forcing criteria at a
  candidate**, not barriers. Suggested Triage: `BARRIER-SCOPED (§1; §4 sharpness as METHOD-CX)` with a WAVES line only.
  In §0 and §4, say "sharp in the leading constant λ (fixed additive B)" rather than an unqualified "sharp". STATUS delta: none. I agree.
* **F6 (finite checks).** The note quotes concrete instances at 409, 241 and 3361 and an exact criterion, but it ships no script.
  Add a replay script, which may be adapted from the Appendix, or cite this review's replay. Then set the §0 `Review:` line to point here.

Optional: in §2, say what the 241 comparison `(62,9,1),(1,9,62)` is meant to illustrate. The F2 screen refers to it
obliquely.

## Addendum (2026-12-28): recheck of fixes at final pin 2eb5cd614 — verdict **ACCEPT**

Pins: the review above is at **8014e3e42**; this rapid recheck covers `git diff 8014e3e42..2eb5cd614` (single commit
**2eb5cd614**, "Address BRIDGE Opus audit F1–F6"; `sha256(git show 2eb5cd614:notes/z121/BRIDGE.md)=fd6af622…6dede3`).
**Final verdict on 2eb5cd614: ACCEPT** at the scope stated in §0 of this review (unchanged). Only the fixes were rechecked;
no other text changed in substance.

* **F1 — fixed.** §2 now proves 3⇒2: splice only L to M at the §1 exterior cut, giving an arm through `A^u B^(v+1) A`
  with `m(u,v+1)≤price(L)+price(M)+1≤4`. This is correct (L₀M₀L₁M₁ alternate; total ≤3 bounds `price(L)+price(M)≤3`). The cycle 1⇒3⇒2⇒1 is now complete.
* **F2 — fixed.** §4's proof now states that (6) at an arbitrary candidate v gives winding one, because §3's equality case and
  strict splice use only (6) and the congruence. The §3 no-wrap bound then forces `v=r_u+r_w`. I agree; the replay already
  tested all candidates.
* **F3 — fixed, logic checked.** For any positive partner, `Q=HPH⁻¹` has second column `(−2t,−q)`, so `x=Q(0)=2t/q`. I replayed
  this on all 202,340 candidates with p≤300 (`replay4.py` below). Failure of (6) on the u side gives `a_u<x<2u/p`. Then
  `1/J<2S−1/x<E/(2u)<1/(J−1)`: the left inequality by `x>J/(2SJ−1)`, the middle by `x<2u/p`, and the right by `(J−1)E<2u`, which is strict because `E∤2u`. A positive `Q=A^s B^t…` has
  `1/x=2s+1/z` with residual `2s−1/x=−1/z∈(0,1)`. Since the residual is in `(1/J,1/(J−1))⊂(0,1)`, `s=S`. The next residual
  `1/(2t−w′)` with `w′∈[0,1)` lies in `(1/(2t),1/(2t−1)]`, which misses the open gap `(1/(2k+1),1/(2k))` for `J−1=2k`. A pure A-power Q is
  excluded because `x>0`. The impossibility of both sides failing is now stated explicitly.
* **F4 — fixed.** The §4 integers are renamed (`c,c′,E′,S′,J′,κ,η,μ,W,φ,β`), and the collisions are gone.
* **F5 — fixed.** Triage is now `BARRIER-SCOPED (§1; §4 sharpness as METHOD-CX)`, with WAVES only, and "sharp in the leading coefficient
  (fixed additive constant)" is used throughout. STATUS delta: none.
* **F6 — fixed.** The `Review:` line cites this file and its replay appendix, and states accurately what was and was not independently verified.
* Re-ran `replay2.py` at the final pin: identical output (the renaming does not affect it; the sharpness family is unchanged).

Still not independently verified: §1's geometric retiming, §3's strict splice beyond the exact set equality, the upstream inputs,
and priority, as in §2 of this review.

```python
# replay4.py — Q=HPH^-1 second column equals (-2t,-q) for every candidate
import sys; sys.path.insert(0,'scripts'); sys.path.insert(0,'/tmp/bridge_rv')
from z120_splice import mat
from replay import primes1mod4
n=0
for p in primes1mod4(5,300):
    for u in range(1,(p+1)//2):
        for w in range(1,(p+1)//2):
            v=(pow(4*u,-1,p)+pow(4*w,-1,p))%p
            if not v: continue
            e,f,g,h=mat((u,v,w)); t=(4*u*v*w-u-w)//p; q=4*v*w-1
            Q=(h,g//p,p*f,e)  # H P H^-1 as in z120_splice_active.direct
            assert (Q[1],Q[3])==(-2*t,-q), (p,u,v,w,Q)
            n+=1
print('Q second column == (-2t,-q) on',n,'candidates p<=300')
```

## Appendix: replay scripts (verbatim, as run)


### `replay.py`

```python
"""Independent replay for the Opus review of notes/z121/BRIDGE.md (pin d18a3307c).

Ground truth for winding one is the integer system (1): t=(4uvw-u-w)/p a positive
integer dividing vw and vu.  Cross-checked against repo all_ii and direct().
"""
import sys
from fractions import Fraction as F
from math import gcd
sys.path.insert(0, 'scripts')
from z120_splice import all_ii, mat
from z120_splice_active import price, direct


def primes1mod4(lo, hi):
    out = []
    for n in range(max(lo, 5), hi + 1):
        if n % 4 == 1 and all(n % q for q in range(2, int(n**.5) + 1)):
            out.append(n)
    return out


def gt_arith(p):
    """All winding-one first tapes (u,v,w), O(p^2) by direct integer system."""
    res = set()
    h = (p - 1) // 2
    inv4 = [0] + [pow(4 * u, -1, p) for u in range(1, h + 1)]
    for u in range(1, h + 1):
        for w in range(1, h + 1):
            v = (inv4[u] + inv4[w]) % p
            if v == 0:
                continue
            num = 4 * u * v * w - u - w
            assert num % p == 0
            t = num // p
            if t > 0 and (v * w) % t == 0 and (v * u) % t == 0:
                res.add((u, v, w))
    return res


def centered(x, p):
    x %= p
    return x - p if 2 * x > p else x


def order_set(p):
    """Pairs (u,w) satisfying (5); returns {(u, r_u+r_w, w)} plus data."""
    h = (p - 1) // 2
    dat = {}
    for u in range(1, h + 1):
        r = centered(pow(4 * u, -1, p), p)
        S = p // (4 * u) + 1
        E = 4 * u * S - p
        J = (2 * u) // E + 1
        C = E * J - 2 * u
        assert E > 0 and C > 0
        x = (F(r) - F(1, 4 * u)) / p
        D = F(J, 4 * u * C)
        a = F(J, 2 * S * J - 1)
        Y = 1 / (2 * u - p * a)
        assert Y == F(2 * S * J - 1, C) and Y - F(1, 2 * u) == 2 * p * D
        dat[u] = (r, x, D, a)
    out = set()
    for u in dat:
        ru, xu, Du, _ = dat[u]
        for w in dat:
            rw, xw, Dw, _ = dat[w]
            if xu - Du <= -xw < xu <= -xw + Dw:
                out.add((u, ru + rw, w))
    return out, dat


def brute_a(p, u):
    """Largest vertex < 2u/p in (0,1) of tiles A^s, A^s B^j (s,j>=1)."""
    lim = F(2 * u, p)
    best = F(0)
    for s in range(1, p):
        if F(1, 2 * s - 1) < best:
            break
        for n in range(1, 4 * p):
            val = F(n, 2 * s * n - 1)
            if val < lim and val > best:
                best = val
        for val in (F(1, 2 * s), F(1, 2 * s + 1)):
            if best < val < lim:
                best = val
    return best


def check_order(p, deep):
    gt = {f for f, g in all_ii(p)}
    if deep:
        ga = gt_arith(p)
        assert ga == gt, (p, ga ^ gt)
    od, dat = order_set(p)
    assert all(1 <= v < p for _, v, _ in od)
    assert od == gt, (p, sorted(od ^ gt)[:5])
    # prices at winding one are <= 1 on both sides (§3 "in particular")
    for u, v, w in gt:
        assert 0 <= price(p, u, v) <= 1 and 0 <= price(p, w, v) <= 1, (p, u, v, w)
    if p <= 120:
        for u in dat:
            assert brute_a(p, u) == dat[u][3], (p, u)
        for u, v, w in gt:
            assert direct(p, u, v, w) == 2
    return len(gt)


def long_case(p, use_cut=True):
    """Uniform long case (4): winding one <=> m(u,v+1)<=4; m(w,v+2)=0; e>4s."""
    n_cand = n_one = 0
    w = 1
    while True:
        if 4 * w * w * 5 * 6 >= p and use_cut:
            break
        if w > (p - 1) // 2:
            break
        v = 1
        while v < p - 2:
            if use_cut and not p > 4 * w * w * (2 * v + 3) * (2 * v + 4):
                break
            hq = (4 * v * w - 1) % p
            if hq:
                u = w * pow(hq, -1, p) % p
                if 1 <= u <= (p - 1) // 2:
                    n_cand += 1
                    t, rem = divmod(4 * u * v * w - u - w, p)
                    assert rem == 0
                    one = t > 0 and (v * w) % t == 0 and (v * u) % t == 0
                    m1 = price(p, u, v + 1)
                    crit = 0 <= m1 <= 4
                    if use_cut:
                        assert price(p, w, v + 2) == 0, (p, u, v, w)
                        assert one == crit, (p, u, v, w, one, m1)
                    elif one != crit:
                        return ('fails-without-(4)', p, u, v, w, one, m1)
                    if one:
                        n_one += 1
                        s, z = v * w // t, v * u // t
                        e = 4 * u * s - p
                        assert e == 4 * w * z - p == (s + z) // v and e > 4 * s
                        j = p // (4 * s)
                        assert 0 < j < j + 1 < u
                        # terminal chart: Q(-1/n) has y = 2v + 1/(p/n - 2w)
                        a, b, c, d = mat((s, t, z))
                        for nn in range(p // (2 * w + 1) + 1, -(-2 * p // (4 * w + 1))):
                            X = F(-a, nn) + b
                            X /= F(-c, nn) + d  # Möbius Q(-1/nn), normalized g coordinate
                            y = 1 / (2 * u - p * X)
                            assert y == 2 * v + 1 / (F(p, nn) - 2 * w), (p, nn)
                            assert 2 * v + 1 < y < 2 * v + 2 and nn < 2 * z
            v += 1
        w += 1
    return n_cand, n_one


def examples():
    # §2, p=409
    p, (u, v, w) = 409, (117, 2, 1)
    t = (4 * u * v * w - u - w) // p
    assert (4 * u * v * w - u - w) % p == 0 and (t, v * w // t, v * u // t) == (2, 1, 117)
    assert direct(p, u, v, w) == 2

    def verts(digs):
        a, b, c, d = mat(digs)
        return {F(a, c) if c else None, F(b, d) if d else None,
                F(a + b, c + d) if c + d else None, F(a - b, c - d) if c - d else None}
    assert F(69, 137) in verts((1, 34)) and 205 < F(409 * 69, 137) < 206
    assert F(1, 2) in verts((1, 1)) and 204 < F(409, 2) < 205
    assert F(283, 495) in verts((1, 2, 35)) and 234 - F(1, 5) < F(409 * 283, 495) < 234 - F(1, 6)
    assert F(1, 220) in verts((110,)) and 2 - F(1, 7) < F(409, 220) < 2 - F(1, 8)
    # comparison at 241
    p = 241
    assert direct(p, 62, 9, 1) == 2 and (62, 9, 1) in {f for f, g in all_ii(p)}
    # §1, p=3361 example with e=3
    p, (u, v, w), (s, t, z) = 3361, (841, 10, 29), (1, 290, 29)
    assert p * t == 4 * u * v * w - u - w and s * t == v * w and t * z == v * u
    e = 4 * u * s - p
    assert e == 3 == 4 * w * z - p and not e > 4 * s and not e > 4 * z
    print('examples ok')


if __name__ == '__main__':
    examples()
    tot = 0
    ps = primes1mod4(5, 1200)
    for p in ps:
        tot += check_order(p, deep=p <= 400)
    print('order test (5) == winding-one set on', len(ps), 'primes 5..1200, triples', tot)
    for p in (3361, 4001, 8017):
        print('order', p, check_order(p, deep=False))
    nc = no = 0
    for p in primes1mod4(5, 30000):
        a, b = long_case(p)
        nc += a; no += b
    print('long case (4) equivalence: candidates', nc, 'winding one', no)
    for p in primes1mod4(5, 400):
        r = long_case(p, use_cut=False)
        if isinstance(r[0], str):
            print('without (4) first failure', r)
            break
```

### `replay2.py`

```python
"""Replay of BRIDGE §4 (pin 8014e3e42): (7), the 3/5 theorem, the alternative, sharpness."""
import sys
from fractions import Fraction as F
from math import ceil
sys.path.insert(0, 'scripts')
sys.path.insert(0, '/tmp/bridge_rv')
from z120_splice_active import direct
from replay import primes1mod4, gt_arith, centered


def switches_in(a, b, c, d):
    """SPLICE §13 recursion on an open interval (a/b, c/d) in (0,1]: least number of
    switches of a positive tile word starting in A having a vertex strictly inside;
    -1 if none.  Generalised from z120_splice_active.price (same stripping rule)."""
    s = 0
    while a:
        k = d // c
        if (k + 1) * a < b:
            return s
        if k % 2 == 0:
            return -1
        a, b, c, d = (k + 1) * a - b, a, (k + 1) * c - d, c
        s += 1
    return s


def approach_len(p, u):
    """Largest l with a length-l approach (<=1 g switch through the l-th B), by the
    recursion on the shadow ((2u-1/(2l-1))/p, 2u/p); no use of Y_u."""
    best = 0
    l = 1
    while l < p:
        if (2 * u * (2 * l - 1) - 1) % p == 0:
            break  # common slit: cannot be crossed
        r = switches_in(2 * u * (2 * l - 1) - 1, p * (2 * l - 1), 2 * u, p)
        if 0 <= r <= 1:
            best = l
        else:
            break  # shadows are nested, monotone in l
        l += 1
    return best


def Ydat(p, u):
    S = p // (4 * u) + 1
    E = 4 * u * S - p
    J = (2 * u) // E + 1
    C = E * J - 2 * u
    return F(2 * S * J - 1, C), J


def check(p, full_approach):
    one = gt_arith(p)
    h = (p - 1) // 2
    Y = {u: Ydat(p, u) for u in range(1, h + 1)}
    ap = {u: approach_len(p, u) for u in range(1, h + 1)} if full_approach else None
    stats = dict(cand=0, thm=0, alt=0, both_gt_v=0)
    for u in range(1, h + 1):
        if full_approach:
            yu = Y[u][0]
            # (7): length-l approach iff Y_u > 2l-1, i.e. max l = ceil(Y_u/2 + 1/2) - 1... check both ways
            L = ap[u]
            assert yu > 2 * L - 1 and not yu > 2 * (L + 1) - 1, (p, u, yu, L)
        for w in range(1, h + 1):
            v = (pow(4 * u, -1, p) + pow(4 * w, -1, p)) % p
            if v == 0:
                continue
            stats['cand'] += 1
            (yu, J), (yw, K) = Y[u], Y[w]
            ok = (u, v, w) in one
            need = ceil(F(3 * v, 5) + F(1, 2))
            if full_approach and ap[u] >= need and ap[w] >= need:
                stats['thm'] += 1
                assert ok, ('3/5 theorem fails', p, u, v, w)
            if yu >= F(6 * v, 5) and yw >= F(6 * v, 5):
                assert ok, ('6v/5 fails', p, u, v, w)
            if yu > v and yw > v:
                stats['both_gt_v'] += 1
                if not ok:
                    stats['alt'] += 1
                    assert direct(p, u, v, w) < 0, ('alternative has partner', p, u, v, w)
                    assert (J - K) % 2 == 1, ('parity', p, u, v, w)
                    bad_u = yu < 2 * v - F(1, 2 * w)
                    bad_w = yw < 2 * v - F(1, 2 * u)
                    assert bad_u != bad_w
                    Jb = J if bad_u else K
                    assert Jb % 2 == 1 and Jb >= 3
                    assert (yu if bad_u else yw) < F(2 * Jb * v, 2 * Jb - 1)
    return stats


def sharp(m, lam=F(11, 20), B=0, vmax=4000, want=3):
    f = 840 * m - 5
    u = f + 5
    found = []
    for v in range(5, vmax, 5 if False else 1):
        p = 4 * v * u * f // 5 - f - 4
        assert 4 * v * u * f % 5 == 0
        if not all(p % q for q in range(2, int(p**.5) + 1)):
            continue
        w = (p + f) // 4
        assert p % 840 == 1 and (p + f) % 4 == 0 and 1 <= w <= (p - 1) // 2
        assert (4 * u * v * w - u - w) % p == 0 and f * (4 * u * v - 1) == 5 * p + 4 * u
        assert pow(4 * u * v - 1, (p - 1) // 2, p) == p - 1
        yu, J = Ydat(p, u)
        yw, K = Ydat(p, w)
        assert J == 3 and yu == F(6 * v * f // 5 - 1, f + 2) and yw == F(4 * v * u // 5 - 1, 2)
        assert yu > v and yw > v and yu < 2 * v - F(1, 2 * w)
        l = ceil(lam * v + B)
        hit = yu > 2 * l - 1 and yw > 2 * l - 1
        assert direct(p, u, v, w) < 0  # no positive partner at all
        found.append((p, v, hit, approach_len(p, u) >= l))
        if len(found) >= want:
            break
    return f, u, found


if __name__ == '__main__':
    agg = {}
    for p in primes1mod4(5, 700):
        st = check(p, full_approach=p <= 400)
        for k, x in st.items():
            agg[k] = agg.get(k, 0) + x
    print('§4 checks on primes 5..700 (approach recursion <=400):', agg)
    for m in (1, 2):
        print('sharpness family m=%d' % m, sharp(m))
```

### `replay3.py`

```python
import sys
sys.path.insert(0, 'scripts'); sys.path.insert(0, '/tmp/bridge_rv')
from fractions import Fraction as F
from replay import primes1mod4, centered
from replay2 import Ydat
from z120_splice_active import direct
# Larger primes: winding one from the integer system (1) per candidate, no O(p^2) set.
agg = dict(cand=0, gtv=0, alt=0); worst = F(0); ex = []
for p in primes1mod4(700, 2600):
    h = (p - 1) // 2
    Y = [None] + [Ydat(p, u) for u in range(1, h + 1)]
    inv = [0] + [pow(4 * u, -1, p) for u in range(1, h + 1)]
    for u in range(1, h + 1):
        yu, J = Y[u]
        for w in range(1, h + 1):
            v = (inv[u] + inv[w]) % p
            if not v: continue
            agg['cand'] += 1
            yw, K = Y[w]
            if yu > v and yw > v:
                agg['gtv'] += 1
                t = (4*u*v*w - u - w) // p
                one = t > 0 and (v*w) % t == 0 and (v*u) % t == 0
                if yu >= F(6*v, 5) and yw >= F(6*v, 5): assert one, (p, u, v, w)
                if not one:
                    agg['alt'] += 1
                    assert direct(p, u, v, w) < 0 and (J - K) % 2 == 1, (p, u, v, w)
                    r = min(yu, yw) / v; worst = max(worst, r)
                    if len(ex) < 4: ex.append((p, u, v, w, float(yu / v), float(yw / v), J, K))
print(agg, 'max min(Y)/v over alternatives', float(worst), ex)
```
