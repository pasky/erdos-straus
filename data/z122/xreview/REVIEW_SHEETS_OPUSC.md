# Hostile cross-model review C: SHEETS round two (§§6–8) at `8325d6b1c`

Reviewer: Claude Opus (side agent z122-rsheetsc). Author: Astra. Scope: **only** the round-two additions in
`git diff fdab88c5c..8325d6b1c` (only `notes/z122/SHEETS.md` changed; no new scripts or data). These are the §0 "Result (R2)"
line, the Screening edit (§§3–8) and the new §§6–8. §§1–5 were taken as stated, per [REVIEW_SHEETS_OPUS](REVIEW_SHEETS_OPUS.md).
I checked the interface with MINIMUM §9 at `3c564d073` and RIGID §§8–9 at `3d0b8e824`. I did not re-audit those notes,
except for the facts SHEETS rederives.

**Verdict: ACCEPT-WITH-FIXES (minor; all fixes are wording or scope).** The theorem of §6 is **correct as stated**,
provided "hard" includes `p≡1 mod 8`. I checked every identity, inequality, parity and sign step by hand (§1 below). An
independent exhaustive replay found zero violations in about 5.4M pairs (§2). The substantive critique is about reach, not
validity (§3): at `p≡1 mod 8` every hypothesis-satisfying pair I observed lies on the equal-layout line `E=K, W=H`, which
MINIMUM §8 already pays. The new closure is therefore real but unwitnessed beyond known payments. No CLAIMED ES proof and no
major flaw were found.

## 1. Line-by-line audit of §§6–8

Here `n=4S−2` and `M=[2S−1,2S;2S−2,2S−1]`. All of the following were checked by hand, and all were also asserted in the replay.

**§6 setup.**
* `R+V=p`: `4u(R+V)≡1−1≡0`, `0<R+V<2p`. ✓
* `A=1−3S` and `B=SKH−RH−VK`: ✓ (replay).
* `det M=+1` and `det[p z; t j]=pj−tz=−1`, so every column pair has determinant −1. ✓
* Parities: `p,t,z` are odd; `j=(tz−1)/p` is even; `M≡I mod 2`. ✓
* `Q` is invariant: I verified `MᵀdiagQ M=diagQ` directly. The columns give `S−1` and `−S`, and the cross term is 0. ✓
* (4) `C=B+2S−1`: matches RIGID's `D` and MINIMUM's `C`. ✓
* `xV*−yU=TZ−PJ=1`, hence `ad−bc=4`. ✓
* Initial quadruple `(c,b,a,d)=(K,H,4u−K,4w−H)`, from `x₀=u, y₀=w`. ✓
* Update: `(x,y)→(nx−y,x)` and `(U,V*)→(nU−V*,U)`, which gives `(na−b,a,nc−d,c)`. ✓
* Residues mod 4: `a≡d`, `b≡c≡−a`. The pattern is preserved because `n≡2 mod 4`. Hence `L=bc+2≡3 mod 4`. ✓
* (5):
  * `L=4xy−UV*` ✓
  * `XY=(ad)(bc)=L²−4` ✓
  * `X+Y=nL−4C`, from `4Q(P,T)=−4(x²+y²)+4nxy` and `4Q(Z,J)=−(U²+V*²)+nUV*` ✓
  * `L_{i+1}=nX−L` and `L_{i−1}=nY−L` ✓
  * `Y_{i+1}=X_i` ✓

**§7.**
* Entries: `P,T,Z,J=(±a±b±c±d)/4`, and `|a|+|d|≤|ad|+1` with `ad=L+2`, `bc=L−2` (both ≠0 since `L≢2`). This gives `⌊(|L|+1)/2⌋`, and 1 at `|L|=1` by integrality. ✓
* Positivity of `X,Y` when `min|L|≥3`: by induction both ways from `X₀,Y₀>0`. ✓
* `L<0`: `X+Y>0` gives `|L|<2|C|/(2S−1)`. This implies (6) because `2S(S−1)≤(2S−1)²`. The note leaves that last step implicit.
* `L>0`: optimality at both neighbours gives `X,Y≥2L/n`. The other branch (`nX≤0`) is impossible. Convexity gives `X+Y≤(n/2+2/n)L`, and with `n²−4=16S(S−1)` this yields `L≤(2S−1)C/(S(S−1))`. ✓
* Index agreement:
  * `|U|≤2|x|−1` and `|V*|≤2|y|−1` follow from `X,Y>0`. Hence `|L|≥2|x|+2|y|−1` and `sign L=sign xy`. ✓
  * `yX=xL+U` and `xY=yL−V*`. ✓
  * The contradiction "then `L>4S|x|`" is terse. Its two sides are: `L≥2|x|+2((2S−1)|x|+1)−1>4S|x|` and `L≤(2S−1)|U|<4S|x|`. ✓
  * Equality is excluded by `x+y=P` odd. ✓
  * Neighbours: `P_{m±1}=(4S−1)x−y` or `(4S−1)y−x`, both with `|·|>|P|`. ✓
  * Outward growth holds because `n≥6`. ✓
  * `m≥1` because `P₁=E<p`. ✓

**§8.**
* Unimodality and positivity before the first `|P|`-minimum: ✓ (same argument as RIGID §8).
* (7): this equals RIGID (9). It holds because, for positive `x`, `(x|·)` is periodic mod `4x` and invariant under `N↦4x−N`. ✓ Replay checked it at every step.
* Unit exit:
  * `P_m=1` gives `m≡2 mod 4` and `P_{m/2}≡3 mod 4`, with `P_{m/2}∣p+1`, via `p+P_{2r}=2D_rP_r`.
  * `P_m=−1` gives `m≡3 mod 4`, via `P_{m−1}=4Sx_{m−1}+1`. Then `c_r=f_{r+1}+f_r≡2r+1≡3 mod 4` divides `p+1`.
  * The ★ identity `1/(hv)+1/(phv)+1/(ph)=4/p` holds for any divisor `4h−1` of `p+1`. ✓
  * `f_i≡i mod 4`, `D_i=f_{i+1}−(2S−1)f_i`, and the diagonal/off-diagonal form of `Mⁱ` (Cayley–Hamilton `M²=nM−I`). ✓
* Small joint end:
  * `L=−1, 3`: ✓
  * `L=−5`: `|P|=3` would need `|a+b+c+d|=12`, which forces equal signs, but `ad=−3<0`. ✓
  * `L=−9`: `ac,bd>0` with `ad,bc<0`, so `{|x|,|y|}={2,3}` with opposite signs, and `|P|=1`. ✓
  * `L=7`: `P_m>0` via `P_{m−1}>0` and the same-sign neighbours. Then `a,b,c,d>0`; the class `b≡−a` forces `a=d=3`, so `{x,y}={1,2}`. ✓ The sign law gives `mT≡−1 mod 4`. ✓
  * `D_m≡2S−1 mod 8` for odd `m`: `M²≡I+N` with `N≡0 mod 4`, `N²≡0 mod 8`, `(NM)₁₁≡0 mod 8`. ✓
  * `p≡3(2S−1)+2S≡5 mod 8`. ✓
* Final count:
  * `|C|≤5S−2` gives the bound `(2S−1)(5S−2)/(S(S−1))<11` iff `S²−2S−2>0`, i.e. for `S≥3`. At `S=2` the bound is 12. ✓
  * `L=11`: `ad=13`, `bc=9` force `b=c=3`, `P=5`, `m` even. Then `p≡5−4f_mT_m≡5 mod 8` because `2S=4` and `f_m` is even. ✓
* Closing sentence ("strictly larger secondary defect and `|L_m|≥11`"): correct, and not an overclaim. `|L_m|≤9` pays without using `B`. `L=11` is excluded only at even `S`. At odd `S` the parity argument gives `p≡1 mod 8` (no contradiction), and `L=11` really occurs (§2).

**Interface.**
* MINIMUM §9: SHEETS uses only `u<p/4`, `χ(u)=−1`, `w=p−u` (so `χ(w)=−1`, `Z=1`). This is a superset of MINIMUM's supplied unbalanced pairs, and optimality is never used. ✓
* RIGID §§8–9:
  * In the strict case SHEETS's `m` equals RIGID's `m`, the first minimiser of `|P|` on `i≥0`.
  * In the `|L|=1` case RIGID's unit exit is applied verbatim.
  * SHEETS (7) is RIGID (9), and SHEETS `D_i` is RIGID `a_i`.
  * RIGID's hypothesis `p≡1 (8)` is also what SHEETS needs (fix 1).
  * SHEETS's (6) improves RIGID (8), `|P_m|≤(5Γ/3+1)/√2`, by a factor of about `S`: `|P_m|≲|C|/S`.

## 2. Independent replay

I wrote the replay script independently of the author's script; it is in the appendix. Every run was a single process with
`ulimit -v 2000000` (actual usage well under 1 GB) and `timeout ≤1700`, using `uv run --offline --no-project python -B`.
* **Engine:** exact integer arithmetic. For each pair it builds the columns on a window `[−4, i*+3]` around the `|P|`
  descent, where `i*` is the first index of growth after decrease. On every column it asserts §6–(5). It checks (6), the
  entry bound, `|L|`-minimiser uniqueness, index agreement, the ratio bound, sign law (7) along the descent, both middle
  identities, `p=D_mP_m−2Sf_mT_m`, `f_m≡m (4)`, `D_m mod 8`, the unit-exit divisors and ★.
* **Edge checks:** at both window edges it checks that `|L|` is already growing. It does not prove this beyond the window,
  but the outward-growth argument of §7 covers it.

|run|pairs `(p,u)`|violations|`|B|≤|A|`|`|B|<|A|`|observed `min|L|`|
|---|---:|---:|---:|---:|---|
|all primes `p≡1 (8)`, `p<4·10⁴`|2,402,316|0|12 (all `B=A`)|0|1,5,9,11,13,…; never 3 or 7; `L=11` only at odd S (10 cases)|
|hard classes mod 840, `p<1.3·10⁵`|2,658,391|0|2 (all `B=A`)|0|`L=7`: 0; `S=2,L=11`: 0; 222 non-★ primes, none with `|B|≤|A|`|
|falsifier: `p≡5 (8)`, `p<1.5·10⁴`|376,883|by design|7|2|`L=7` occurs 443 times|

The `p≡5 mod 8` run is the falsifier for the hidden hypothesis. At `p=13, u=2` we have `S=2`, `B=3`, `|A|=5`, `min|L|=7`
and `|P_min|=3`; at `p=157, u=23`, `B=3`, `|A|=5`, `L=7`. Here the unit exit is **not** forced, exactly at the
configuration that §8 excludes by `p≡5 mod 8`. This shows the mod-8 step is load-bearing, and correctly applied.

## 3. Substance: what the R2 theorem actually adds

1. **Hypothesis met only on an already-paid line (EVIDENCE).** At `p≡1 mod 8`, all 14 observed pairs with `|B|≤|A|`
   have `B=A=1−3S`. They form the family `p=u²+u−1`, `u≡6 mod 8`, `S=(u+2)/4` (41, 929, 1481, …, 8929, 128521). In every
   case `E=K=u+1` and `W=H` (checked), so `p+1=u(u+1)`. This is MINIMUM §8's `Q=1` case, which pays ★ for every `D`.
   * I observed no strict `|B|<|A|` at `p≡1 mod 8`.
   * Off the equal line, the smallest ratio `|B|/|A|` among hard pairs was 2.34 (`p=55609, u=333`).
   * So the theorem closes a sub-branch that, in this range, contains nothing new. Its content beyond MINIMUM §8 is
     unwitnessed. I could not prove that `|B|≤|A|` forces `E=K, W=H`. It may hold at `p≡1 mod 8`, and it fails at
     `p≡5 mod 8` (`p=13, u=2`: `E=K=3`, `W=31≠H=27`).
2. **The more robust new content is (6) and the `|L_m|≤9` exit.** Both are independent of `B`. The exit fires on pairs
   with `|B|/|A|` well above 1; for example `min|L|=5` at `p=55609, u=333`. The headline should emphasise the joint bound
   `|P_m|,…≤⌊(|L_m|+1)/2⌋`, `|L_m|≲2|C|/S` as the improvement over RIGID (8), rather than the `|B|≤|A|` corollary.
3. **The remaining branch is essentially everything.** By the data, "the secondary defect is strictly larger and
   `|L_m|≥11`" is the generic unbalanced pair. The theorem does not shrink the open set in any measurable way. It is a
   correct, scoped sub-branch closure, not progress on supply. The note's own scope sentence says this, and that is the
   right call.

## 4. Required fixes (by location)

1. **§6 Theorem / Notation (correctness of statement).** State that `p≡1 mod 8` is used; it holds in all Mordell-hard
   classes. It enters only at the `L=7` and `S=2, L=11` parity exclusions in §8. Add the falsifier `p=13, u=2`
   (`|B|=3<|A|=5`, `L_min=7`, `|P_min|=3`) to show it is essential.
2. **§0 R2 triage.** R2 has no triage class of its own; the existing "METHOD-CX / BARRIER-SCOPED" refers to R1. R2 is a
   positive sub-branch closure, not a barrier. I propose **NULL** (a WAVES line only), or at most a one-clause refinement of
   the MINIMUM open sub-problem in FRONTIER §7: "unbalanced complementary branch reduced to `|B|>|A|`, `|L_m|≥11`". STATUS
   delta: none (agreed).
3. **§0 R2 result/scope.** Add the EVIDENCE caveat from §3.1: every observed `|B|≤|A|` instance at `p≡1 mod 8` is the
   already-paid `E=K, W=H` line. Alternatively, prove or disprove that `|B|≤|A|` forces it. Lead with the joint bound (6)
   and the `|L_m|≤9` exit.

Optional (clarity):
* (a) §7: add the implicit inequality `2/(2S−1)≤(2S−1)/(S(S−1))` for the `L<0` case.
* (b) §7: spell out both sides of the "`L>4S|x|`" contradiction.
* (c) Define "primary/secondary defect" as `A`/`B` at first use.
* (d) Many symbols in §§6–8 are reused from §§1–5: `R, W, H, V, P, A, D, f, h, v, S, X, Y`. §8's `p+1=(4h−1)v` clashes with
  `h` and `v` of §§2–3. Consider renaming.
* (e) The links `MINIMUM.md` and `RIGID.md` do not resolve in the lane commit, which contains only SHEETS. They are pinned
  by hash, which is fine, but check them after merge.
* (f) Optionally add the replay below as `scripts/z122_sheets_r2.py`.

**Label check.** "PROVED (elementary §§6–8)" is justified. Scope is correctly limited: supplied pairs, not the
secondary-dominant branch, not the small-primary-denominator alternative, not ES. No conditional input is hidden; the only
unstated input is `p≡1 mod 8` (fix 1).

**Not checked.** I did not check:
* §§1–5 (covered by R1 review);
* MINIMUM §§7–10 beyond the definitions of `A, B, C` and the branch;
* RIGID §§8–9 beyond what SHEETS rederives (RIGID §9's paired-supply claim is not used);
* no Lean;
* the replay does not certify `|L|`-monotonicity outside its window, which is covered by the §7 proof;
* the ranges are `p<4·10⁴` (all `p≡1 (8)`) and `p<1.3·10⁵` (hard classes) only.

## Appendix: replay script (`/tmp/sheets_r2_replay.py`, md5 `ba5940e1…`)

Usage:

```
uv run --offline --no-project python -B sheets_r2_replay.py N MOD8 [hard]
```

Runs used: `40000 1`, `130000 1 hard`, `15000 5`.

```python
"""Independent replay of SHEETS §§6–8 (z122 R2), Opus reviewer C.
Exhaustive over primes p<N with p≡1 mod 8 (hard classes flagged), all u<p/4 with (u/p)=-1.
"""
import sys
from math import isqrt

def primes_upto(n):
    s = bytearray([1]) * (n + 1); s[0] = s[1] = 0
    for i in range(2, isqrt(n) + 1):
        if s[i]: s[i*i::i] = bytearray(len(s[i*i::i]))
    return [i for i in range(n + 1) if s[i]]

def jac(a, n):
    assert n > 0 and n % 2
    a %= n; r = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5): r = -r
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3: r = -r
        a %= n
    return r if n == 1 else 0

HARD = {1, 121, 169, 289, 361, 529}
N = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
mod8 = int(sys.argv[2]) if len(sys.argv) > 2 else 1
stats = dict(pairs=0, smallB=0, smallB_hard=0, Lmin={}, viol=[], star_fail_primes=0, star_fail_smallB=0, L7=0, L11S2=0, unit=0)

def mat_pow_entries(S, i):
    # f_i recurrence
    n = 4*S - 2
    f0, f1 = 0, 1
    for _ in range(i): f0, f1 = f1, n*f1 - f0
    return f0, f1  # f_i, f_{i+1}

for p in primes_upto(N):
    if p % 8 != mod8 or p < 13: continue
    hard = (p % 840) in HARD
    if len(sys.argv) > 3 and not hard: continue
    # star: p+1 has divisor 3 mod 4
    m_ = (p + 1) // 2 if mod8 == 1 else p + 1
    o = p + 1
    while o % 2 == 0: o //= 2
    star = False; d = 3; oo = o
    while d * d <= oo:
        while oo % d == 0:
            if d % 4 == 3: star = True
            oo //= d
        d += 2
    if oo > 1 and oo % 4 == 3: star = True
    if not star: stats['star_fail_primes'] += 1
    chi = [0] + [jac(u, p) for u in range(1, p)]
    for u in range(1, (p - 1)//4 + 1):
        if 4*u >= p or chi[u] != -1: continue
        w = p - u
        S = -(-p // (4*u)); assert S >= 2 and -(-p // (4*w)) == 1
        K = (-pow(p, -1, 4*u)) % (4*u); R = (p*K + 1)//(4*u); F = S*K - R; E = 4*S*u - p
        H = (-pow(p, -1, 4*w)) % (4*w); V = (p*H + 1)//(4*w); G = H - V; W = 4*w - p
        A = F*W + G*E - E*W; B = F*H + G*K - K*H
        assert R + V == p and A == 1 - 3*S and B == S*K*H - R*H - V*K
        t = 2*u - p; z = 2*R - p; assert (t*z - 1) % p == 0; j = (t*z - 1)//p
        Q = lambda P, T: (S-1)*P*P - S*T*T
        C = B + 2*S - 1; assert Q(p, t) - Q(z, j) == C
        n = 4*S - 2
        # iterate columns over a window i in [-4, imax]
        def step(P, T, Z, J):
            return ((2*S-1)*P + 2*S*T, (2*S-2)*P + (2*S-1)*T, (2*S-1)*Z + 2*S*J, (2*S-2)*Z + (2*S-1)*J)
        def back(P, T, Z, J):
            return ((2*S-1)*P - 2*S*T, -(2*S-2)*P + (2*S-1)*T, (2*S-1)*Z - 2*S*J, -(2*S-2)*Z + (2*S-1)*J)
        cols = {0: (p, t, z, j)}
        for i in range(-1, -5, -1): cols[i] = back(*cols[i+1])
        i = 0
        while True:
            cols[i+1] = step(*cols[i]); i += 1
            if abs(cols[i][0]) > abs(cols[i-1][0]) and i >= 2 and abs(cols[i-1][0]) > abs(cols[i-2][0]): break
            if i > 200: raise Exception('no growth')
        for _ in range(3): cols[i+1] = step(*cols[i]); i += 1
        imax = i
        data = {}
        for k in range(-4, imax + 1):
            P, T, Z, J = cols[k]
            assert P*J - T*Z == -1 and P % 2 and T % 2 and Z % 2 and J % 2 == 0
            x = (P+T)//2; y = (P-T)//2; U = Z + J; Vs = Z - J
            assert x*Vs - y*U == 1
            a = 2*x - U; b = 2*y - Vs; c = 2*x + U; dd = 2*y + Vs
            assert a*dd - b*c == 4
            L = (a*dd + b*c)//2; X = a*c; Y = b*dd
            assert L % 4 == 3 and L == 4*x*y - U*Vs and X*Y == L*L - 4 and X + Y == n*L - 4*C
            if k == 0: assert (c, b, a, dd) == (K, H, 4*u - K, 4*w - H)
            data[k] = (P, T, Z, J, x, y, L, X, Y)
        for k in range(-3, imax):
            assert data[k+1][6] == n*data[k][7] - data[k][6] and data[k-1][6] == n*data[k][8] - data[k][6]
        # |L| should grow at both edges of window (monotone outward check on last steps)
        Ls = {k: abs(data[k][6]) for k in data}
        Ps = {k: abs(data[k][0]) for k in data}
        mL = min(Ls.values()); mPv = min(Ps.values())
        argL = [k for k in Ls if Ls[k] == mL]
        assert Ls[-4] > Ls[-3] > mL or Ls[-4] > mL
        assert Ls[imax] > Ls[imax-1] or Ls[imax] > mL
        stats['Lmin'][mL] = stats['Lmin'].get(mL, 0) + 1
        for m in argL:
            P, T, Z, J, x, y, L, X, Y = data[m]
            bound = max(1, (2*S - 1)*abs(C)/(S*(S-1)))
            if not (abs(L) <= bound + 1e-9): stats['viol'].append(('L6', p, u, L, C, S))
            if max(abs(P), abs(T), abs(Z), abs(J)) > (abs(L) + 1)//2: stats['viol'].append(('entries', p, u))
            if abs(P) != mPv: stats['viol'].append(('index', p, u, m))
            if mL >= 3:
                assert all(data[k][7] > 0 and data[k][8] > 0 for k in data)
                if not (len(argL) == 1 and all(Ps[k] > mPv for k in Ps if k != m) and m >= 1):
                    stats['viol'].append(('uniq', p, u, argL))
                if L > 0:
                    # ratio
                    if not (abs(y) < (2*S-1)*abs(x) and abs(x) < (2*S-1)*abs(y)): stats['viol'].append(('ratio', p, u))
        # sign law (7) along positive P from 0 to first |P| min
        first = min(k for k in Ps if Ps[k] == mPv and k >= 0)
        for k in range(0, first + 1):
            P, T, Z, J, x, y, *_ = data[k]
            if P > 0:
                if k < first or True:
                    if x > 0 or P == 1:
                        if jac(x, P) != -(-1)**(k*(k+1)//2) and not (x == 0 and P == 1):
                            stats['viol'].append(('sign7', p, u, k))
            if k < first and P <= 0: stats['viol'].append(('pos', p, u, k))
            if k < first and x <= 0: stats['viol'].append(('xpos', p, u, k))
        # middle identities and D_i,f_i
        for r in range(0, imax//2):
            fr, fr1 = mat_pow_entries(S, r)
            Dr = fr1 - (2*S-1)*fr
            if 2*r in data: assert p + data[2*r][0] == 2*Dr*data[r][0]
            if 2*r + 1 in data: assert p - data[2*r+1][0] == (fr1 + fr)*(data[r][0] - data[r+1][0])
        for mm in range(0, imax + 1):
            fm, fm1 = mat_pow_entries(S, mm); Dm = fm1 - (2*S-1)*fm
            assert p == Dm*data[mm][0] - 2*S*fm*data[mm][1]
            assert fm % 4 == mm % 4 and Dm % 8 == (1 if mm % 2 == 0 else (2*S-1) % 8)
        # unit exit
        if mPv == 1:
            stats['unit'] += 1
            m = first; Pm = data[m][0]
            if Pm == 1:
                assert m % 4 == 2; dv = data[m//2][0]; assert dv % 4 == 3 and (p+1) % dv == 0
            else:
                assert m % 4 == 3; r = (m-1)//2; fr, fr1 = mat_pow_entries(S, r); cv = fr + fr1
                assert cv % 4 == 3 and (p+1) % cv == 0
            assert star
        smallB = abs(B) <= abs(A)
        if B != A:
            r_ = abs(B)/abs(A)
            if r_ < stats.get('minratio', (9e9,))[0]: stats['minratio'] = (r_, p, u, S, B, mL)
        if abs(B) < abs(A): stats['strict'] = stats.get('strict', 0) + 1
        if smallB:
            stats.setdefault('smallBlist', []).append((p, u, S, B, mL, data[first][0], first));
            stats['smallB'] += 1; stats['smallB_hard'] += hard
            if mPv != 1: stats['viol'].append(('THEOREM', p, u, S, B, mL))
            if not star: stats['star_fail_smallB'] += 1
        if mL == 7: stats['L7'] += 1
        if mL == 11 and S == 2: stats['L11S2'] += 1
        if mL == 11: stats.setdefault('L11', []).append((p, u, S, B, [data[k][0] for k in argL], argL))
        if mL >= 11 and abs(B) <= 2*abs(A): stats.setdefault('nearB', []).append((p,u,S,B,mL))
        if mL <= 9 and mPv != 1: stats['viol'].append(('le9', p, u, mL))
        stats['pairs'] += 1

stats['viol'] = stats['viol'][:20] + [len(stats['viol'])]
stats['Lmin'] = dict(sorted(stats['Lmin'].items())[:12])
stats.pop('L11', None); stats['smallBlist'] = stats.get('smallBlist', [])[:6]; print(N, mod8, stats)
```
