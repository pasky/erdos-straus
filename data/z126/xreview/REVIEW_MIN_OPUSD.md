# REVIEW_MIN_OPUSD — hostile cross-model review of z126 MIN round two (§§8–10)

Reviewer: Claude Opus (side agent z126-rmind), independent of the Astra author. Object: `notes/z126/MIN.md` and
`scripts/z126_min2.py` at `256011760` (diff `f4a824c28..256011760`; no data files changed). Review was read-only on the work.

**Verdict: ACCEPT-WITH-FIXES.** No CLAIMED proof, no major flaw. Every deduction in §§8–10 I checked holds, by hand and on an
independent finite replay. The fixes are about scope and significance, chiefly the K4 regime (F1, F2), one label pointer (F3),
notation (F4) and a script that only works at `m=1` (F5). Triage NULL for §§8–10 and STATUS delta none: **agreed.**

## 1. Coverage (exact)

**By hand, line by line:** (9); the y=1 ⇒ K4 step (`gcd(4N,B)=1`, `4vN=QB−1`, `p=4rN−Q=K(u,v,w,r)`); `x>p` there; the unit claim
"same K4 for all m coprime to p" (see §2.1); (10) and (11) in full (`m′=QT−pvh=L(QB−4vN)=L`, `y′=1+4Lw`, `x′=x`, `4NT+1=pBh`,
involutivity); `L≥0` from `T>0`, `B>v`; uniqueness (`0<sN−Y=mk<N/3`, `0<m<y`); the (1,4)/(5,0) identities, including
`P₄y=p+4mb` via the continuant identity `K(u,v,w)K(v,w,z)−P₄K(v,w)=1`; the abstract `x=p` ⇒ `p=K(s,t,k,(u+t)/h)` step; the
activation inequality only (odd R,S with `RS≤d²` by the smaller-sum choice; strict crossing ⇔ `RS<p`; integrality and parity of
`z₀`); §9 residual `D/(XY)`, the `D|Y²` reduction, the Type I claim; the whole Theorem proof (`N=ab²`, `C=abc`, (12), the
contradiction `ab≤kt<b`, and `m=t` ⇒ `N=4t²k`, `Y=tkq`); (13) including the valuation step and `g|(p−1)/4`; the static/inverse
K4 lemma (I expanded `(t₀j−v₀)(u₀j−w₀)=(pj+1)/4` to `16t₀u₀v₀w₀−4t₀u₀−4t₀w₀−4u₀v₀+1=K(u₀,v₀,w₀,t₀)`); the ord₂ window;
(14)–(16), the 2-part extension at A, the companion ⇒ K4 at A, the "no intermediate ratio" box `e<Q,f≤4v`, and the
equivalence `4v|kx² ⇔ 4v|kq²`.

**Independent replay** (my own engine, no author import; `uv`, `ulimit -v 1000000`, each run under 25 s, one process,
scratch `mktemp -d`). The scripts are in the appendix.
* **(3,2) mate lifts:** every positive unit (3,2) prefix with `x≡p`, `y≡1 mod 4m`. The box is `u≤p/2+2`, `v,w≤2√p+4`, all s
  with `0<y≤2N+4` and all t with `m<y`. That is complete in s and t for noncanonical lifts by the elementary bound `4m|y−1`.
  Canonical lifts are taken for `m≤6`. Primes: 13, 17, 29, 37, 41, 53, 61, 73, 89, 97, 193, 241, 313, 337, 409, 433, 577.
  This gives **1651 noncanonical lifts** (324 of them violate the old ESCAPE guard `v²(m−t)²<D`; 318 at A) and 636 canonical
  ones. Asserted on all of them:
  * the dichotomy, (9), (10) and all six identities of (10);
  * the involution image being a positive unit lift at `M_L` with the same x, and lying in the lift set whenever inside the box;
  * `4·min(m,L)²≤p−x<p` and uniqueness per `(u,v,w)` against `s=⌈Y/N⌉, t=⌈N/y⌉`;
  * canonical ⇒ K4 with `r=(s+v)/B`;
  * payment by direct `D|Y²` agreeing with the Theorem in every case. There are 12 noncanonical payments, all at `m=t`, and every
    paid case was checked as an exact triple with `Fraction`.
* **The 147 cases with `m=t`:** the set of all Type I inverse labels j at X, from the divisors of X², equals the (15)
  parametrisation; (16); companion ⇒ `w/u∈J`; `B∈J` ⇔ the criterion; the no-intermediate-ratio claim; (13) at every payment.
* **(1,4) → (5,0):** z≤13, all units, at the 12 primes 53–577. The y=1 case gives K4 `(u,v,w,z−m)`. In the y>1 case the image is
  checked as a positive unit mate lift with `2L`, `x=P₄`, `y=pK(v,w,z,k)`. The converse (5,0) → (1,4) was checked on a 1–8 digit
  box at 193, 241 and 337 (8 lifts).
* **Abstract graph:** 1,244 positive (possibly nonunit) mate prefixes with `x=p` at the 12 primes 53–577. Every one satisfies
  `p=K(s,t,k,(u+t)/h)`, and `x≤p` always.
* **(12) without the mate condition:** 2,829 paid positive (3,2) prefixes at 193, 241 and 409 (`u,v,w≤14`, `t≤41`). All satisfy
  (12). **All 2,829 are in the `m≥5t−1` branch** (e.g. `p=193, (2,1,1;30,1)`: unit, `m=16`, `t=1`, paid). So the mate condition is
  essential to "no size guard" (see F6).
* **Examples:** the author script replays (exit 0). Independently:
  * 15289 is prime and 1 mod 24; `HF=GH` holds and the full 7×7 rectangle is positive and unit. The odd-depth minimum profile is
    `56,58,2,4,4,2`: a winding-three return, not a minimal one. The cut is `(2,5,3169)`; Q, B, N, k, X and the triple are as stated.
    "No Type II at X" was confirmed by brute force on `Q/X=1/a+1/b` (no Rav lemma used).
  * At 3361 the cut is `(2,5,693)` and the triple is exact.
  * At 193 the cut is `(2,41,5)` and `D=116<400`.

**Not checked:**
* the geometry of the activation beyond the inequality: the tile-pair realisation, the private-slit and cell-invariance step,
  and EISEN §§8,10 extension (see F3);
* any prime without K4. None is known, so the no-K4 branches are numerically untested (F1);
* the ord₂ window and (13) at a no-K4 prime;
* (1,4) lifts with `z≥14` and (3,2) lifts with `v,w` above the box;
* R1 §§1–7, upstream notes, priority and Lean.

## 2. Substance

### 2.1 K4 (priority item)

* **The y=1 ⇒ K4 step is correct**, and so is the converse. The unit claim "the same K4 supplies all m coprime to p" is right
  for a reason worth one line in the note: in (3,2) the only new axis entry is q, and `q≡0 (p)` iff `p|m`, because `4sN=pB+1`
  gives `t≡N (p)`. The note's "terminal label is a unit, reduce mod p" is the same fact, stated tersely. Acceptable.
* **The K4 regime decides what §§8–10 can say (F1).** MINWIND §1 records K4 as automatic at `p≡5 (8)`, and with `v=1` at every
  prime `≡1 (4)` up to 10⁸ (RMINWIND #3, EVIDENCE). My scan found K4 at every prime `≡1 (4)` below 3000, and a `v=1` K4 at all
  116 such primes below 1500. Hence every "in the absence of K4" conclusion is a hypothetical branch with **no instance in any
  tested range**:
  * the §8 bound `m<p/4` and its forcing;
  * the §9 ord₂ window;
  * the fact that the §10 companion is impossible at A.

  The note never says so. A reader of §8 could take "large depth-five mates force K4" for a lever, when K4 is already present.
* **The canonical branch is a K4 test, not a lift test (F2).** With `p=K(u,v,w,r)`, `s=rB−v≡−r` and `N≡−(u+w) (mod v)`, so
  `v|s²N ⇔ v|r²(u+w)`. This is **independent of m**, so canonical payment says nothing about which mate or lift is used. Every
  `v=1` K4 pays Type I at `X=(p+4u−1)/4`. I confirmed this on 8,274 canonical lifts at primes below 1500, with 8,274/8,274
  agreement. It refines, for this one pair, the `(AB,h)` sufficient condition `v|t(u+w)` of MINWIND §2.

  So at every tested prime the §9 theorem pays via the canonical branch. The new content of §§9–10 is the noncanonical branch,
  which matters only where K4 (or a K4 with `v|r²(u+w)`) is absent. The §10 "Remaining gap" should say this.

### 2.2 Guard removal

* **Correct.** The δ>0 branch of the proof is killed by the mate relation `C=mk` together with `N=t+mh`, not by any size
  bound. The 324 guard-violating lifts in the replay all obey the Theorem.
* **The removal is specific to the mate family.** Without the mate condition, (12) is sharp in kind: every paid prefix in my
  box has `m≥5t−1`, and none has `m=t`. The note scopes this correctly ("On the entire mate family"). Adding the witness
  `193, (2,1,1;30,1)` would prevent over-reading (F6).
* **Priority wording.** "Sufficiency … not new" (ESCAPE §8 (9)) is accurate. ESCAPE's guard is `v²(e−t)²<D`, as quoted.

### 2.3 Involution

* **Correct as stated**, including:
  * shape preservation;
  * the unit check for the new `2T`;
  * fixed points (`(u,v,w)=(s,t,k)`);
  * "at most one noncanonical lift per `(u,v,w)`". This is a per-`(u,v,w)` statement. There can be many per m, and the note does
    not say otherwise.
* **The (1,4)↔(5,0) exchange is also correct.** `P₄<2L` holds since `2b<P₄`, and integrality of a follows from
  `4bc≡1 (P₄)`.
* **Caveat (already in the note's "Remaining gap"):** the small representative lifts the *partner* state `M_L`, not `M_m`.

### 2.4 Hypotheses and activation

* **Hypotheses are stated where used:** `p≡1 (4)` prime (§8), `p∤Q` (§9), noncanonical `m=t` (§10).
* **The §8 activation sketch is not self-contained.** It omits two steps of CONTROL §3:
  * the "private" argument (a common slit cannot cross a side of its own tessellation transversely), which is needed to get an
    open overlap;
  * the cell-invariance of the relative chart (FREEFORM §1), which makes the label exactly d and the neighbors `x₀,y₀ mod 2d` at
    the complete-run cut.

  The claim is right, but its proof is CONTROL §3's acceptance rule ("every positive prescription with `d<√p` extends"). It
  should be cited as such, not re-derived in compressed form (F3).

## 3. Required fixes

* **F1 (§8 Dichotomy bullet 2, §9 the ord₂ paragraph, §10 the companion box and "Remaining gap"; scope):** add that K4 is
  EVIDENCE-universal with `v=1` for `p≡1 (4)` up to 10⁸ (MINWIND §1 / RMINWIND #3) and automatic at 5 (8). The "absence of
  K4" consequences are therefore conditional on a regime with no known instance, and have not been tested numerically.
* **F2 (§9 Theorem, canonical case):** add `v|s²N ⇔ v|r²(u+w)` for the K4 `(u,v,w,r)`: it is m-independent and pays at `v=1`.
  Cross-reference MINWIND §2 `(AB,h)`. State plainly that the new content is the noncanonical branch.
* **F3 (§0 Label, §8 Activation):** CONTROL is no longer provisional. It has three Opus reviews, all ACCEPT-WITH-FIXES
  (`900a65bc9`, `0db1d43e3`, `f0d349fca`), and was integrated at `fbb2b057f`. Update the pointer and label the activation
  "PROVED rel. CONTROL §3 (d<√p acceptance)". Either cut the sketch or add the private-slit and cell-invariance steps. Note that
  the link `CONTROL.md` does not resolve on the MIN branch tip `256011760`; it resolves on main.
* **F4 (§8 onward; form):** the symbols collide with earlier sections:
  * B: shear, label, box bound;
  * r: least odd winding (the Scope line), but the fourth K4 entry in §§8–9;
  * Q: the §5 prime and `4uv−1`;
  * D: the state `(2,5)`, `(QB−1)/4`, and d in (13);
  * T: the terminal state and `sh−k`;
  * L: the switch count and a half-label;
  * k: the window and the quotient;
  * A: the state and the shear.

  Add a local notation line at the head of §8, or rename (e.g. ρ for the K4 entry).
* **F5 (`scripts/z126_min2.py` `check`):** `h=(y−1)//4` and `L=(p−x)//4` are `mk` and `mL`. They coincide with the note's k
  and L only at `m=1`, as do the involution assertion and the payment line `(B in I) == (t==1 and …)`. Either assert `m==1` or
  use `k=C/m`, `L=(p−x)/(4m)`.
* **F6 (§9 after (12), minor):** add the non-mate witness `193, (2,1,1;30,1)` (paid, unit, `m=16`, `t=1`) to show that the
  second branch of (12) occurs and that the mate condition is what removes the guard.
* **F7 (§10, minor wording):**
  * "the actual three" → "an actual winding-three return (odd minima `56,58,2,4,4,2`, not claimed minimal)";
  * "in the first rectangle `e<Q, f≤4v`" → "in the box `e<Q, f≤4v`".

## 4. Labels, falsifiers, triage

* **Labels.** §§8–10 can be PROVED rel. TILT §§1,3 and EISEN, with the activation rel. CONTROL §3 (F3). The examples are
  CERTIFIED, one author engine plus this independent replay.
* **Falsifier screens.** F1–F4 in the note are adequate. F3 composites: §§8–10 use primality only in the activation and for
  `p∤` units, which is correct.
* **Triage.** NULL is right: these are structural lemmas and a conditional transfer, with no new theorem about ES. STATUS delta
  none: agreed. After F1 and F2 a FRONTIER §6 line is not warranted either. The barrier "alignment in the fiber is not forced"
  is already the note's own remaining gap, and it bites only in the no-K4 regime.

## Appendix: reviewer scripts (replay: `S=$(mktemp -d)`, save each block there, `cd $S`, `(ulimit -v 1000000; timeout 90 uv run --offline --no-project python -B more.py 193 241 313 337 409 433 577)` etc.)

### indep.py

```python
# Independent replay for z126 MIN R2 §§8-10 (reviewer-written; does not import author code)
import sys
from math import gcd, isqrt
from fractions import Fraction

def K(w):  # negative continuant of doubled entries
    a, b = 1, 0
    for x in w:
        a, b = 2*x*a - b, a
    return a

def E(p, F, G, i, j):
    if i == -1:  # boundary
        return p*K(G[1:j]) if j > 0 else None
    if j == -1:
        return p*K(F[1:i]) if i > 0 else None
    v = K(F[:i])*K(G[:j])
    if i and j:
        v -= p*K(F[1:i])*K(G[1:j])
    return v

def rect_ok(p, F, G):
    for i in range(len(F)+1):
        for j in range(len(G)+1):
            if i+j == 0: continue
            e = E(p, F, G, i, j)
            if e <= 0 or e % p == 0: return False
    return True

def isprime(n):
    return n > 1 and all(n % q for q in range(2, isqrt(n)+1))

def K4(p):
    # p = K(u,v,w,r) = 16uvwr-4uv-4ur-4wr+1 (positive ints)
    sols = []
    for u in range(1, p):
        for v in range(1, p):
            if 4*u*v-1 > p+4*u*v: break
            if 16*u*v - 4*u*v - 4*u - 4 + 1 > p: break
            for w in range(1, p):
                base = 16*u*v*w - 4*u - 4*w   # coefficient of r
                if base*1 - 4*u*v + 1 > p: break
                if base <= 0: continue
                num = p - 1 + 4*u*v
                if num % base == 0 and num//base >= 1:
                    sols.append((u, v, w, num//base))
    return sols

def state(p, F, G):
    i, j = len(F), len(G)
    d = E(p, F, G, i, j); x = E(p, F, G, i-1, j); y = E(p, F, G, i, j-1)
    return d, x, y

def divisors(n):
    ds = []
    for a in range(1, isqrt(n)+1):
        if n % a == 0:
            ds += [a] if a*a == n else [a, n//a]
    return ds

stats = {}
def bump(k, n=1): stats[k] = stats.get(k, 0)+n

def check_32(p, has_k4, U1, U2, Mcan):
    lifts = {}
    for u in range(1, U1+1):
        for v in range(1, U2+1):
            for w in range(1, U2+1):
                Q, B = 4*u*v-1, 4*v*w-1
                N = Q*w-u
                F = (u, v, w)
                # y = 4sN - pB > 0
                s0 = (p*B)//(4*N) + 1
                s = s0
                while True:
                    y = 4*s*N - p*B
                    if y > 2*N+4: break
                    if y == 1:
                        ts = [N+m for m in range(1, Mcan+1)]
                    else:
                        ts = range(1, (N+y)//y + 3)
                    for t in ts:
                        G = (s, t)
                        d, x, yy = state(p, F, G)
                        assert yy == y
                        if d <= 0 or d % 2: continue
                        m = d//2
                        if (x - p) % (4*m) or (y-1) % (4*m): continue
                        if not rect_ok(p, F, G): continue
                        lifts[(F, G)] = (m, x, y)
                    s += 1
    return lifts

def run(p, U1, U2, Mcan=6):
    k4 = K4(p)
    lifts = check_32(p, bool(k4), U1, U2, Mcan)
    per_uvw = {}
    for (F, G), (m, x, y) in lifts.items():
        u, v, w = F; s, t = G
        Q, B, N, q = 4*u*v-1, 4*v*w-1, (4*u*v-1)*w-u, 4*s*t-1
        assert x == Q*q-4*p*v*t and y == 4*s*N-p*B and m == q*N-p*t*B == t*y-N
        X, Y, D, C = (p+Q)//4, (p*B+1)//4, (Q*B-1)//4, (y-1)//4
        assert D == v*N and C == s*N-Y
        paid = (Y*Y) % D == 0
        assert paid == ((X*Y) % D == 0)
        # direct triple check
        if paid:
            Z = X*Y//D
            assert Fraction(1, X)+Fraction(1, p*Y)+Fraction(1, Z) == Fraction(4, p)
        if y == 1:
            bump('canon')
            r, rem = divmod(s+v, B)
            assert rem == 0 and r > 0 and p == K((u, v, w, r))
            assert x > p
            assert paid == ((s*s*N) % v == 0)
            bump('canon_paid', paid)
            continue
        bump('noncanon')
        per_uvw.setdefault(F, []).append(G)
        assert x < p and (p-x) % (4*m) == 0
        L = (p-x)//(4*m); k = C//m
        assert L > 0 and C == m*k and k >= 1
        h = 4*t*k-1; T = s*h-k
        assert N == t+m*h and p*B == q+4*m*T and x*B == q+4*m*v and T == v+B*L
        assert x*h == Q+4*L*t and p*h == Q+4*L*N and 4*N*T+1 == p*B*h
        F2, G2 = (s, t, k), (u, v)
        d2, x2, y2 = state(p, F2, G2)
        assert d2 == 2*L and x2 == x and y2 == 1+4*L*w
        assert rect_ok(p, F2, G2)
        assert (F2, G2) in lifts or not (s <= U1 and t <= U2 and k <= U2), (p, F, G, F2, G2)
        bump('image_in_box', (F2, G2) in lifts)
        assert min(2*m, 2*L)**2 < p and 4*min(m, L)**2 <= p-x
        assert 4*m < p or k4
        # payment criterion
        crit = (m == t and (k*q*q) % (4*v) == 0)
        assert paid == crit, (p, F, G)
        bump('nc_paid', paid)
        if m == t:
            bump('m_eq_t')
            assert N == 4*t*t*k and X == t*k*x
            # all Type I j at X: D' | X^2, D'=(Qj-1)/4
            J = sorted({(4*dd+1)//Q for dd in divisors(X*X) if (4*dd+1) % Q == 0})
            J2 = set()
            n0 = t*t*k
            for e in divisors(n0):
                for f in divisors(k*x*x):
                    if gcd(e, f) == 1 and (e-u*f) % Q == 0:
                        Dp = Fraction(n0*f, e)
                        assert Dp.denominator == 1
                        J2.add((4*Dp.numerator+1)//Q)
            assert set(J) == J2
            for j in J:
                Yp = (p*j+1)//4; Dp = (Q*j-1)//4
                assert Fraction(1, X)+Fraction(1, p*Yp)+Fraction(1, X*Yp//Dp) == Fraction(4, p)
            comp = (w % u == 0 and (w//u) % 4 == 3)
            assert ((n0 % u) == 0) == comp
            if comp:
                assert w//u in J; bump('companion')
                if m == 1: assert k4
            assert (B in J) == crit
            # intermediate-ratio claim: e<Q, f<=4v only (u,1) or (1,4v)
            for e in divisors(n0):
                for f in divisors(k*x*x):
                    if gcd(e, f) == 1 and (e-u*f) % Q == 0 and e < Q and f <= 4*v:
                        assert (e, f) in ((u, 1), (1, 4*v))
            if paid:
                l = gcd(q, v); g = v//l
                a_, b_, c_, d_ = 4*t*g, q//l, x//l, Fraction(k*l*l, 4*v)
                assert d_.denominator == 1 and x % l == 0
                d_ = int(d_)
                assert p*B+1 == 4*a_*b_*d_ and a_+b_ == B*c_ and X == a_*c_*d_
                assert ((p-1)//4) % g == 0
                if ((p-1)//4) % a_ == 0: assert k4
                if m == 1 and not k4:
                    o = lambda n: (n & -n).bit_length()-1
                    assert o((p-1)//4)-1 <= o(g) <= o((p-1)//4)
                    bump('A_paid_noK4')
    for F, Gs in per_uvw.items():
        assert len(Gs) == 1, (F, Gs)
        u, v, w = F; Q, B = 4*u*v-1, 4*v*w-1; N = Q*w-u; Y = (p*B+1)//4
        s = -(-Y//N); y = 4*s*N-p*B; t = -(-N//y)
        assert Gs[0] == (s, t)
    return len(lifts), bool(k4)

def check12(p, U):
    # (12) on arbitrary positive (3,2) prefixes (no mate condition, no unit condition)
    cnt = 0
    for u in range(1, U+1):
        for v in range(1, U+1):
            for w in range(1, U+1):
                Q, B = 4*u*v-1, 4*v*w-1; N = Q*w-u
                s0 = (p*B)//(4*N)+1
                for s in range(s0, s0+4):
                    y = 4*s*N-p*B
                    for t in range(1, 3*U):
                        F, G = (u, v, w), (s, t)
                        m2 = E(p, F, G, 3, 2)
                        if m2 <= 0 or m2 % 2: continue
                        if any(E(p, F, G, i, j) <= 0 for i in range(4) for j in range(3) if i+j): continue
                        m = m2//2; C = (y-1)//4
                        D, Y = v*N, (p*B+1)//4
                        if C > 0 and (Y*Y) % D == 0:
                            cnt += 1
                            assert m == t or m >= 5*t-1, (p, F, G, m)
    return cnt

if __name__ == '__main__':
    for p in [int(a) for a in sys.argv[1:]]:
        assert isprime(p) and p % 4 == 1
        n, k4 = run(p, U1=p//2+2, U2=int(2*isqrt(p))+4)
        print(p, 'K4' if k4 else 'noK4', 'lifts', n, dict(stats)); stats.clear()
    print('(12) paid prefixes checked:', sum(check12(p, 14) for p in [193, 241, 409]))
```

### more.py

```python
import sys, time
from indep import *
def extra(p, U1, U2):
    # non-unit positive (3,2) mate prefixes with x == p  -> K4 via (s,t,k,r)
    hits = 0
    for u in range(1, U1+1):
        for v in range(1, U2+1):
            for w in range(1, U2+1):
                Q, B = 4*u*v-1, 4*v*w-1; N = Q*w-u
                s = (p*B)//(4*N)+1
                while True:
                    y = 4*s*N-p*B
                    if y > 2*N+4: break
                    for t in range(1, (N+y)//y+3):
                        F, G = (u,v,w), (s,t)
                        d, x, yy = state(p, F, G)
                        if d <= 0 or d % 2 or y == 1: continue
                        m = d//2
                        if (x-p) % (4*m) or (y-1) % (4*m): continue
                        if any(E(p,F,G,i,j) <= 0 for i in range(4) for j in range(3) if i+j): continue
                        assert x <= p
                        if x == p:
                            k = (y-1)//(4*m); h = 4*t*k-1
                            r, rem = divmod(u+t, h)
                            assert rem == 0 and K((s,t,k,r)) == p
                            hits += 1
                    s += 1
    return hits
def shape14(p, Z):
    # (1,4): F=(a), G=(u,v,w,z); check dichotomy and exchange to (5,0)
    c1 = c2 = 0
    for u in range(1, Z):
        for v in range(1, Z):
            for w in range(1, Z):
                for z in range(1, Z):
                    G = (u,v,w,z); P4 = K(G)
                    if P4 <= 0: continue
                    b, c = K((u,v,w))//2, K((v,w,z))//2
                    a0 = (p*c)//P4 + 1
                    for a in range(a0, a0+4):
                        F = (a,)
                        d, x, y = state(p, F, G)
                        if d <= 0: continue
                        m = d//2
                        assert x == P4 and m == a*P4-p*c and P4*y == p+4*m*b
                        if y <= 0 or (x-p) % (4*m) or (y-1) % (4*m): continue
                        if not rect_ok(p, F, G): continue
                        if y == 1:
                            assert p == K((u,v,w,z-m)) and z > m; c1 += 1; continue
                        k = (y-1)//(4*m); L = k*P4-b
                        assert L > 0 and p == P4+4*m*L
                        F5 = (u,v,w,z,k)
                        d5, x5, y5 = state(p, F5, ())
                        assert d5 == 2*L and x5 == P4 and y5 == p*K((v,w,z,k))
                        assert (x5-p) % (4*L) == 0 and (y5-1) % (4*L) == 0
                        assert rect_ok(p, F5, ())
                        assert min(m, L)**2*4 < p
                        c2 += 1
    return c1, c2
for p in map(int, sys.argv[1:]):
    t0 = time.time()
    n, k4 = run(p, U1=p//2+2, U2=int(2*isqrt(p))+4)
    print(p, 'lifts', n, dict(stats), 'x=p nonunit', extra(p, p//2+2, int(2*isqrt(p))+4), '(1,4):', shape14(p, 14), round(time.time()-t0,1)); stats.clear()
```

### canon.py

```python
from indep import *
tot = agree = v1 = 0
for p in [q for q in range(5, 1500, 4) if isprime(q)]:
    ks = K4(p)
    assert ks
    has_v1 = False
    for (u, v, w, r) in ks:
        Q, B = 4*u*v-1, 4*v*w-1; N = Q*w-u; s = r*B-v
        for m in (1, 2, 3, 5, 7):
            if m % p == 0: continue
            t = N+m; F, G = (u, v, w), (s, t)
            if not rect_ok(p, F, G): continue
            d, x, y = state(p, F, G); assert d == 2*m and y == 1
            Y = (p*B+1)//4; paid = (Y*Y) % (v*N) == 0
            tot += 1; agree += paid == ((r*r*(u+w)) % v == 0)
        if v == 1: has_v1 = True
    v1 += has_v1
print('canonical tests', tot, 'agree with v|r^2(u+w):', agree, '; primes with v=1 K4:', v1)
```

### ex.py

```python
from indep import *
from fractions import Fraction
def mat(word):  # alternate A^a B^b with A=[1,0;2,1], B=[1,-2;0,1] (undoubled powers)
    M = [[1,0],[0,1]]
    for i, a in enumerate(word):
        S = [[1,0],[2*a,1]] if i % 2 == 0 else [[1,-2*a],[0,1]]
        M = [[sum(M[r][k]*S[k][c] for k in range(2)) for c in range(2)] for r in range(2)]
    return M
p = 15289; assert isprime(p) and p % 24 == 1
F = (138,1,6,2,1,1,6116); G = (28,1,3086,1,1,1,1)
H = [[0,1],[p,0]]
mul = lambda X, Y: [[sum(X[r][k]*Y[k][c] for k in range(2)) for c in range(2)] for r in range(2)]
assert mul(H, mat(F)) == mul(mat(G), H)
assert all(E(p,F,G,i,j) > 0 and E(p,F,G,i,j) % p for i in range(len(F)) for j in range(len(G)) if i+j)
prof = [min(E(p,F,G,i,s-i) for i in range(len(F)) if 0 <= s-i < len(G)) for s in range(len(F)+len(G)-1)]
print('profile', prof)
d, x, y = state(p, F[:3], G[:2]); print('cut(3,2)', d, x, y)
u,v,w = F[:3]; s,t = G[:2]; Q=4*u*v-1; B=4*v*w-1; N=Q*w-u; q=4*s*t-1
X = (p+Q)//4; Y=(p*B+1)//4; D=(Q*B-1)//4
print('Q B N k X', Q, B, N, (y-1)//4, X, 'paid', Y*Y % D == 0, 'triple', (X, p*Y, X*Y//D))
assert Fraction(1,X)+Fraction(1,p*Y)+Fraction(1,X*Y//D) == Fraction(4,p)
# Type II at X: 4/p-1/X = Q/(pX); Q/X = 1/a+1/b brute force (Rav-independent)
sols = [a for a in range(X//Q+1, 2*X//Q+2) if (Q*a-X) > 0 and (X*a) % (Q*a-X) == 0]
print('Q/X=1/a+1/b solutions:', sols)
# 3361 example
p = 3361; F=(1,25,7); G=(849,1)
assert rect_ok(p,F,G); print('3361 cut', state(p,F,G))
X=(p+99)//4; j=7; Yp=(p*j+1)//4; Dp=(99*j-1)//4
assert Fraction(1,X)+Fraction(1,p*Yp)+Fraction(1,X*Yp//Dp)==Fraction(4,p); print('3361 triple', X, p*Yp, X*Yp//Dp)
# 193 example
p=193; F=(2,4,1); G=(25,6); assert rect_ok(p,F,G); print('193 cut', state(p,F,G))
# (5,0) -> (1,4) converse on a box
cnt=0
for p in [193, 241, 337]:
    for F5 in __import__('itertools').product(range(1,9), repeat=5):
        K5 = K(F5)
        if K5 <= 0 or K5 % 2: continue
        L = K5//2
        if L % p == 0: continue
        d5, x5, y5 = state(p, F5, ())
        if (x5-p) % (4*L) or (y5-1) % (4*L) or not rect_ok(p, F5, ()): continue
        u,v,w,z,k = F5; P4 = K((u,v,w,z)); b=K((u,v,w))//2; c=K((v,w,z))//2
        assert P4 < 2*L and P4 < p and (p-P4) % (4*L) == 0
        m = (p-P4)//(4*L); assert (p*c+m) % P4 == 0
        a = (p*c+m)//P4; d,x,y = state(p,(a,),(u,v,w,z))
        assert d == 2*m and x == P4 and y == 1+4*m*k and rect_ok(p,(a,),(u,v,w,z)); cnt+=1
print('(5,0)->(1,4) converse checked', cnt)
```

### g12.py

```python
from indep import *
res = {'m=t':0, 'm>=5t-1':0}; ex = None
for p in [193, 241, 409]:
    for u in range(1,15):
        for v in range(1,15):
            for w in range(1,15):
                Q,B=4*u*v-1,4*v*w-1; N=Q*w-u; s0=(p*B)//(4*N)+1
                for s in range(s0,s0+4):
                    y=4*s*N-p*B
                    for t in range(1,42):
                        F,G=(u,v,w),(s,t); m2=E(p,F,G,3,2)
                        if m2<=0 or m2%2: continue
                        if any(E(p,F,G,i,j)<=0 for i in range(4) for j in range(3) if i+j): continue
                        m=m2//2; C=(y-1)//4; Y=(p*B+1)//4
                        if C>0 and (Y*Y)%(v*N)==0:
                            if m==t: res['m=t']+=1
                            else:
                                res['m>=5t-1']+=1
                                if ex is None: ex=(p,F,G,m,x:=E(p,F,G,2,2),y, rect_ok(p,F,G))
print(res, ex)
```

### guard.py

```python
from indep import *
tot = viol = A = paid = 0
for p in [13,17,29,37,41,53,61,73,89,97,193,241,313,337,409,433,577]:
    lifts = check_32(p, True, p//2+2, int(2*isqrt(p))+4, 6)
    for (F,G),(m,x,y) in lifts.items():
        if y == 1: continue
        u,v,w = F; s,t = G; N=(4*u*v-1)*w-u
        tot += 1; viol += v*v*(m-t)**2 >= v*N; A += m == 1
        Y=(p*(4*v*w-1)+1)//4; paid += (Y*Y) % (v*N) == 0
print('noncanonical lifts', tot, 'guard-violating', viol, 'at A (m=1)', A, 'paid', paid)
```
