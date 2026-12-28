# REVIEW_PIVOT_OPUS2 — independent hostile Opus audit of PIVOT §7

Reviewer: Opus (Claude), side-agent `z121-rpivot2`, 2026-12-28. Author: Astra (z121 PIVOT lane).
Pins reviewed: **`36dc5f186`** (2026-12-28 02:55 +0100, §7 added; `git diff de676b621..36dc5f186`) and
**`51f0a3fb9`** (2026-12-28 02:58 +0100, §0 rewrite + "Order upper bound"; `git diff 36dc5f186..51f0a3fb9`).
Inputs inspected: `b774e1d91:notes/z121/REM.md` §§1,4,5,6 and `51f0a3fb9:notes/z120/UNWIND.md` §12.2 (interface only).
PIVOT §§1–6 are treated as named inputs (separate Opus review `REVIEW_PIVOT_OPUS.md`); they are not used by §7.

## Verdict: **ACCEPT-WITH-FIXES** (both pins)

I find no mathematical error in §7 or its order upper bound. Every algebraic identity, the congruence/CRT construction,
the λ sign-scaling, the size separations, the second-derivative and Erdős–Turán exponents and the elementary order bound
check out. They were checked by hand and, where finite, by an independent exact replay (§3). The required fixes concern
scope and form: GRH conditionality is missing from the §0 Result sentence, a dependency is missing from the label, and
the triage is wrong for §7. None is a major claim about ES. No service errors.

**Exact scope I accept.**
* (GRH) Conditional on Dirichlet GRH (characters mod `pL`, used only to produce the sign-fixers `h_i`), at every
  sufficiently large prime `p≡1 (4)` there is a chain of `J ≍ log log p` consecutive sites, each obtained from the
  previous by the reset (7) (= the first row of REM (12), legal as a REM (1) move). At every site `χ(q)=−1`, all letters are
  positive, `v=⌈q/(4w)⌉`, `p>16max(w,r)²` and `h<J₀`. Defects strictly decrease from `≤p^.5` to `≪p^.4`. Activation and
  compulsion hold relative to REM §4. Hardness of `p` is not used.
* (Unconditional) The same holds with `h_i=1`, with the sign imposed only at the last site and last defect
  `≪p^(.5−.00005)`. This is relative to UNWIND §12.2's short quadratic twist (Burgess shift plus Weil).
* (Elementary) Under the stated site conditions, any run of transitions (7) has length `≤ log₂log p+O(1)`.
* Not given: any payment, a step after the last site, `r=1`, or any statement about ES or other resets.

## 1. Checks of the core deductions (`36dc5f186` §7)

**Reset (7).** `q'u' = Qq/v = (4vtp+r)/v = pt'+w'` with `w'=r/v=4w−q/v`. This needs `v|q` (then `v|r`), and
`s'=(δQ+1)/(16t)` is integral iff `δQ≡−1 (16t)`. Also `z'=s'w'=rU/(4vt)=rU/b` and `z*=bV/r=4tv'` is integral. So this is
the first row of REM (12), whose sufficiency direction ("both entries integral and `m|4z+p`") is all that is used.
Directly, `4s'w'≡−p mod q'` because `4s't'≡1`. `S=s'|U`, `W=w'|V=v'w'` and `I=(pT+W)/m=u'`, so it is a legal REM (1)
reset, and `m=λ_{i+1}δ_iQ_i | q_iQ_i`. If `v'` is least then `r'<4w'=4r/v<r` for `v>4`, and `r'≡1 (4)` rules out
equality. ✓

**Dyadic correction.** `δ_i≡(1−4u_iv_i)^{−1} mod 4t_{i+1}`, and the target is `≡1 (4)`. A prime `≡5 (8)` generates the
units `≡1 (4)` modulo `2^k` (cyclic of order `2^{k−2}`), so `a<t_{i+1}` suffices. `δ_i≤H^{4^{i+2}}≤H^{20·20^i}=H^{E_i/5}`. ✓

**CRT independence.** `q_i` (even `i`) is affine in `q_0`, and for odd `i` in `u_0`. In the progression parameter, the
coefficient at the condition for step `i` is a product of `4`, earlier `v_j`, `δ_j` and `h_j`, all prime to the fresh
modulus `v_iδ_ih_{i+1}`. The `δ_i` are fixed by residues mod `L` alone, since all divisors are odd. ✓ This was replayed
exactly at `J=2` and at `J=4` (§3), including the two-step compositions that `J=2` does not exercise. Moduli:
`log M ≲ 7H^{1/4}log H=o(log p)`. ✓

**Rounding.** `w_J=4^J w_0−Σ4^{J−1−i}q_i/v_i` is bilinear only through `4^J q_0u_0`. Hence
`w_J=4^J(q_0−γ)(u_0−F(q_0))`, and (8) gives `w_J∈((q_0−γ)p^{−σ},2(q_0−γ)p^{−σ})`. This identity was replayed exactly.
* The phase `F/M_u` in index coordinates has `f''=2(pt_0+αγ+β)M_q²/((q_0−γ)³M_u)=p^{−.5+o(1)}`, and `N=p^{.5−o(1)}`.
  For `h≤p^.13` the van der Corput terms are `(hλ)^{1/2}≤p^{−.185+o(1)}` and `(N(hλ)^{1/2})^{−1}≤p^{−.25+o(1)}`.
  Erdős–Turán then gives `O(p^{−.13})`, which beats the normalized window `p^{−.1−o(1)}`. ✓
* Unconditional variant: the third-derivative Taylor error is `|h|N_b³f'''=p^{.001+.87−1+o(1)}` ✓. `χ(q_J)` is a fixed
  sign times a translate of `χ` in the index (`J` even, rational slope prime to `p`), so UNWIND §12.2, which is uniform
  in the quadratic and in the interval, applies. The weighted discrepancy is `O(p^{−.001}+p^{−.00015}log p)`, which
  beats `p^{−.00005−o(1)}`. ✓ The interface is identical to REM §2's use.

**GRH sign-fixers.** The `(1−χ)/2` weight, the projection to `1 mod L`, and the twisted characters `χψ` mod `pL` are
nonprincipal. The main term is `H^{10}/(2φ(L))≥H^9/2` and the error is `O(H^5log²(pLH^{10}))`. ✓ (Unconditionally the
least nonresidue need not be `p^{o(1)}`, so some hypothesis is genuinely needed for all-site signs in this design.)

**λ-scaling.** `(λq,u/λ,λv)` keeps `qu`, `uv`, `w` and `Q`, and sends `r→λr`. `δ_i→λ_{i+1}δ_i` keeps `δQ≡−1 (16t)`
because `h≡1 (L)`, and keeps the divisibility because `h_{i+1}|q_i/(v_iδ_i)`. The choices are independent across `i`.
Least-ness after scaling needs `λ_iv_iw_{i+1}<4w_i`, which holds by the separation `w_{i+1}≤√pH^{−15E_i}` (for `i+1<J`;
at `J`, `p^{−σ}` beats `H^{O(E_{J−1})}`). ✓

**Sizes.** I rederived the bounds:
* `q_{i+1}≥u_iv_i≥√pH^{.75E_i}` and `q_{i+1}≤16√pH^{1.45E_i+10}≤√pH^{E_{i+1}/4}`;
* `u_{i+1}≥√pH^{−1.45E_i−10}/4`;
* `w_i∼q_i/(4v_i)` with `w_{i+1}/(q_i/v_i)≤H^{−8E_i}`;
* `p>16r_i²`, `p>16w_i²` (`16w_J²≤256p^{.8}`).

For the `z` window, `z_i≈λq_i²/(16t_iv_i)` lies in `[pH^{−2E_i},pH^{−.25E_i}]`, and `z_J=p^{1−σ+o(1)}<z_{J−1}`. ✓

**Floor and (13).** `w_i` is odd (`q,u` odd, `t` even) and `t_i` is dyadic, so `J₀=w` and `h=(r−1)/4<w`. `u` is odd, so
`4t∤u`. ✓ The theorem's "no further decrease at fixed `(q,z)`" means exactly this.

**Interface with REM §4.** (11) needs only `p>16r²`, `r>0` and positive letters. "`(u,v)` compels `(s,t)` if `p>16w²`" was
rechecked from REM §4's last display, using `r<4w` at least `v`: `8w²<p/2` and `2rw<p/2`. I did not re-derive REM §4's
Cantor-set activation (it is UNWIND §9-based) and take it as cited.

## 2. Order upper bound (`51f0a3fb9`)

* `q_i<4v_iw_i` because `r_i>0`.
* `q_{i+1}≥Q_i=4u_iv_i−1`, since `δ,λ≥1`.
* `4u_iv_i=4v_i(pt_i+w_i)/q_i>pt_i/w_i+1`, so `v_{i+1}>pt_i/(4w_iw_{i+1})`.
* Then `w_{i+2}<4w_{i+1}/v_{i+1}<16w_iw_{i+1}²/(pt_i)`, which is exactly `X_{i+2}>t_iX_iX_{i+1}²`.
* `X_2>X_0X_1²>1` and `X_3>t_1X_1X_2²>4` (only `t_1=4t_0≥4` is needed), then `X_{n+1}>X_n²`.
* `X_J≤√p/4` because `w_J≥1`. Hence `2^{J−3}<log_4(√p/4)` and `J≤log₂log p+O(1)`. ✓
* Replayed exactly on every chain in §3.

"Matching order" is fair as Θ: the construction has `J≈(ln2/(4ln20))·log₂log p≈.058·log₂log p`, so the constants differ
about 17×. The scoping sentence ("neither excludes earlier payment nor limits other resets") is correct. Doubly-exponential
growth of `X` does not by itself exclude reaching `r=1` within the window.

## 3. Independent replay (what was and wasn't checked)

Engine: own exact Python (big integers, `Fraction`; deterministic Miller–Rabin), written without the author's code. There
is no §7 script at either pin. Run under `ulimit -v 1000000`, one process, less than 15 s in total. Script in Appendix A.

1. **Note example `p=7905269689`.** Prime (deterministic MR; `isqrt p=88911` matches the note), `≡289 (840)`. All three
   rows reproduce. `δ=5,13`. All of the following pass:
   * (7), `δQ≡−1 (16t)`, legality as a REM (1)/(12) first-row reset;
   * `0<r<4w`, `v=⌈q/4w⌉`, `p>16max(w,r)²`, `χ(q)=−1` at all three sites (Euler);
   * `h<J₀`, `4t∤u`;
   * strict drops `21545→17061→461`, `q` and `v` increasing, `z` decreasing (`1928651184→557071829→211909323`);
   * the order inequality.

   This makes it a two-engine finite check.
2. **Faithful toy construction, `J=2`.** Five seeds. Exactly the note's recipe is followed: `t_i=4^{i+1}`, `L=4t_J`,
   `q_0≡−1`, `u_0≡1 (L)`, `δ_i=b_i^a` with `b=5,13`, `h_i` primes `≡1 (L)`, the CRT, and the λ-scaling. `p` is a prime
   in a hard class, chosen **last** with `χ(h_i)=−1`. All site, reset, sign, floor, monotonicity and order checks pass.
   The `w_J=4^J(q_0−γ)(u_0−F)` identity is verified exactly.
   * Toy deviation: with the first separation I tried (`v_{i+1}≈δ_iλv_i³`) the "`z` decreases" claim failed. That is a
     toy-size artifact: the claim needs `v_{i+1}≫δ_i²v_i³` and `w_J` small, which the note's `H^{E_i}` sizes give
     (`H^{40+300−2000}`). It passes with that separation. All other claims hold regardless.
3. **`J=4`, algebra only.** `p` is an integer `≡1 (4)` chosen last and need not be prime, so the characters are skipped.
   All CRT units (including the two-step affine compositions), integrality, mod-`L` residues, the `w_J` expansion,
   resets, least-ness, drops, floor and the order bound pass.

**Not independently checked:**
* the fixed-`p` analytic step at true asymptotic sizes (the toy chooses `p` last; I checked the exponents by hand only);
* REM §4's activation proof and UNWIND §§9, 12.2 (taken as cited);
* GRH.

## 4. Required fixes (by location)

* **F1 (§0 Result, `51f0a3fb9`).** "Θ(log log p) consecutive signed … drops can be forced" omits that all-site signs are
  **conditional on Dirichlet GRH**. Add it and the unconditional variant, e.g. "(conditional on Dirichlet GRH;
  unconditionally with only the last sign and last defect `≪p^{.49995}`)". AGENTS §0 requires the conditional status in
  the Result sentence.
* **F2 (§7 theorem label).** Add **UNWIND §12.2** (Burgess shift + Weil short quadratic twist) as an input of the
  unconditional variant; it currently appears only in the body. Fixed-AP PNT is needed only for the `b_i` (mod 8). The
  `v_i` need only PNT/Bertrand. Replace "review pending" with this review.
* **F3 (§0 Triage).** `BARRIER-SCOPED / METHOD-CX` does not describe §7. I propose a separate §7 triage:
  * the construction is a scoped positive method result (WAVES line only, no STATUS row);
  * the `O(log log p)` length bound for rule (7) under the site conditions is a one-line FRONTIER §6 BARRIER-SCOPED item.

  STATUS delta: none. By the STATUS test it does not change what a number theorist should believe about ES: it ends at
  defect `p^.4` with no payment.
* **F4 (§0 Review line).** Replace "§7 review pending" with a pointer to this file (ACCEPT-WITH-FIXES on `36dc5f186` and
  `51f0a3fb9`).
* **F5 (§7 example).** No replay script or command is committed. Add one (e.g. to `scripts/z121_pivot.py`) or cite this
  review's Appendix A as the second engine. The label can then read "two engines (author, Opus review)".

**Recommended (non-blocking).**
* R1: "hard prime" is unused. The theorem holds at every sufficiently large `p≡1 (4)`, REM's standing hypothesis. Say
  so, or state that hardness is not used.
* R2: "defects fall from `p^(.5+o(1))`": in fact `r_0≤√p·H^{−1000}`, so write `≤p^{.5}`.
* R3: say that `J` even is used only in the unconditional variant.
* R4: note that `z_J<z_{J−1}` uses `p^σ≫H^{E_J/4+2E_{J−1}}`.
* ~~R5~~ **Retracted** (after the director's challenge, 2026-12-28). REM §5 gets the second congruence without
  cancelling anything: multiply `4bz≡r (m)` by `4z*` to get `4rz*≡16b zz*≡bR (m)`, using `16zz*≡R (m)`. No coprimality
  of `r` and `m` is needed. My original objection came from multiplying by `rb` instead, which does need a cancellation.
  There is no gap in REM (12)'s exhaustiveness on this point.

## 5. Debate and challenge: is this a "main positive advance"?

The arithmetic novelty over REM §6 is real but narrow. REM §6 did one opposite-diagonal reset with `δ∈{1,D}`. §7 plants
all future divisibilities and dyadic residues by CRT **before** choosing the site, and so iterates the reset
`Θ(log log p)` times. Its own upper bound shows that this exact rule cannot go further than `O(log log p)` under the site
conditions.

The construction degrades the defect only to `p^.4`. Its CRT and rounding costs grow doubly exponentially, which is why
`J` is capped at `log log p`. Nothing in it addresses the REM §3/§5 obstruction: producing a terminal divisor (`r=1`,
`J₀|h`) at an actual prime. So it is a scoped capability result for one descent rule, conditional on GRH for the signed
version. Its value is as a method datum, not as progress on ES or its large-prime case.

## Appendix A — replay scripts (reviewer engine)

`replay7.py`, run as `ulimit -v 1000000; timeout 600 uv run --offline --no-project python -B replay7.py`:

```python
# Independent replay of PIVOT §7 (Opus reviewer). Toy-size faithful instance of the
# congruence/CRT/rounding/scaling algebra with p chosen LAST; plus the note's example.
from fractions import Fraction as Fr
from math import gcd, isqrt
import random, sys
random.seed(121)

def is_prime(n):
    if n < 2: return False
    for sp in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n % sp == 0: return n == sp
    d, s = n-1, 0
    while d % 2 == 0: d//=2; s+=1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37,41):
        x = pow(a,d,n)
        if x in (1,n-1): continue
        for _ in range(s-1):
            x = x*x % n
            if x == n-1: break
        else: return False
    return True

def nextprime(n, cond=lambda x: True):
    while not (is_prime(n) and cond(n)): n += 1
    return n

def chi(a, p):
    a %= p
    e = pow(a, (p-1)//2, p)
    return 1 if e == 1 else (-1 if e == p-1 else 0)

def check_chain(p, rows, label, transitions=True, require_sign=True, full=True):
    """rows: list of dicts q,u,t,v (site letters). verifies site and reset claims."""
    out = []
    ok = True
    def req(c, msg):
        nonlocal ok
        if not c:
            ok = False; out.append("FAIL " + msg)
    for i, R in enumerate(rows):
        q,u,t,v = R['q'],R['u'],R['t'],R['v']
        w = q*u - p*t; r = 4*v*w - q; Q = 4*u*v - 1
        R['w'], R['r'], R['Q'] = w, r, Q
        req((q+1) % (4*t) == 0, f"{i} s integral")
        s = (q+1)//(4*t); R['s'] = s
        req(min(s,t,u,v) > 0, f"{i} positive letters")
        req(w > 0 and 0 < r < 4*w, f"{i} 0<r<4w (v least)")
        req(v == -(-q // (4*w)), f"{i} v = ceil(q/4w)")
        req(r % 4 == 1, f"{i} r=1 mod 4")
        req(p > 16*max(w,r)**2, f"{i} p>16max(w,r)^2")
        req(r == q*Q - 4*v*t*p, f"{i} r=qQ-4vtp")
        if require_sign or i == len(rows)-1:
            req(chi(q,p) == -1, f"{i} chi(q)=-1")
        J0 = w // gcd(w,t); h = (r-1)//4
        req(h < J0, f"{i} REM(3) floor h<J0")
        req(u % (4*t) != 0, f"{i} (13) fails: 4t does not divide u")
        R['z'] = s*w
    if transitions:
        for i in range(len(rows)-1):
            A, B = rows[i], rows[i+1]
            m = B['q']
            req(m % 4 == 3 and m % p != 0, f"{i} m=3 mod 4, prime to p")
            req((A['q']*A['Q']) % m == 0, f"{i} m | qQ")
            req((A['Q']*B['q']) and B['q'] % A['Q'] == 0, f"{i} Q | q'")
            delta = B['q'] // A['Q']
            req(A['q'] % (A['v']*delta) == 0 and B['u'] == A['q']//(A['v']*delta), f"{i} u'=q/(v delta)")
            req(B['t'] == 4*A['t'], f"{i} t'=4t")
            req(A['r'] % A['v'] == 0 and B['w'] == A['r']//A['v'] == 4*A['w'] - A['q']//A['v'], f"{i} w'=r/v=4w-q/v")
            req((delta*A['Q'] + 1) % (16*A['t']) == 0, f"{i} delta Q = -1 mod 16t")
            U = (m+1)//4; V = (m + B['r'])//4; b = 4*A['v']*A['t']
            z = B['s']*B['w']
            req(z*b == A['r']*U, f"{i} z'=rU/b (first row of REM (12))")
            req((b*V) % A['r'] == 0, f"{i} z*=bV/r integral")
            req((U*V) % z == 0 and (4*z + p) % m == 0, f"{i} REM(1): z|UV, 4z=-p mod m")
            req(U % B['s'] == 0 and V % B['w'] == 0 and U//B['s'] == B['t'] and V//B['w'] == B['v'], f"{i} REM(1) split S|U, W|V")
            req(B['u'] == (p*B['t'] + B['w'])//m and (p*B['t']+B['w']) % m == 0, f"{i} REM(1) I=(pT+W)/m")
            req(B['r'] < A['r'], f"{i} strict drop r")
            if full:
                req(B['q'] > A['q'], f"{i} q increases")
                req(B['v'] > A['v'], f"{i} v increases")
                req(B['z'] < A['z'], f"{i} z decreases")
    # order upper bound recursion
    X = [Fr(isqrt(16*p*10**40), 10**20)/(16*R['w']) for R in rows]  # sqrt(p)/(4w) approx (lower approx)
    for i in range(len(rows)-2):
        # exact form: X_{i+2} > t_i X_i X_{i+1}^2  <=>  64 w_i w_{i+1}^2 > p t_i w_{i+2} ... check exactly
        wi, w1, w2 = rows[i]['w'], rows[i+1]['w'], rows[i+2]['w']
        req(16*wi*w1*w1 > p*rows[i]['t']*w2, f"{i} order bound w_(i+2)<16 w_i w_(i+1)^2/(p t_i)")
    for R in rows:
        req(16*R['w']**2 < p, "X_i>1")
    print(label, "OK" if ok else "FAILED", *out, sep="\n  ")
    return ok

# ---------- 1. the note's example ----------
p = 7905269689
print("p prime:", is_prime(p), "p mod 840 =", p % 840)
ex = [dict(q=382175,u=20685,t=1,v=5), dict(q=2068495,u=15287,t=4,v=121), dict(q=96185791,u=1315,t=16,v=170543)]
check_chain(p, ex, "note example (7905269689)", full=True)
print("  rows:", [(R['q'],R['u'],R['t'],R['v'],R['w'],R['r']) for R in ex])
print("  deltas:", [ex[i+1]['q']//ex[i]['Q'] for i in range(2)], " z:", [R['z'] for R in ex])
# note claims trial division through 88911 = isqrt(p)
print("  isqrt(p) =", isqrt(p))

# ---------- 2. toy faithful construction, J=2, p chosen last ----------
def construct(J, v0, seed):
    random.seed(seed)
    t = [4**(i+1) for i in range(J+1)]
    L = 4*t[J]
    bs = [5,13,29,37,53,61][:J]
    hs = []; x = 3*L
    while len(hs) < J+1:
        x = nextprime(x+1, lambda n: n % L == 1)
        hs.append(x)
    # residues mod L
    qr, ur = [L-1], [1]
    deltas = []
    vs = []
    vcur = v0
    for i in range(J):
        vcur = nextprime(vcur, lambda n: n % 2 == 1)
        vs.append(vcur)
        mod = 4*t[i+1]
        target = pow((1 - 4*ur[i]*vs[i]) % mod, -1, mod)
        a = next(a for a in range(t[i+1]) if pow(bs[i], a, mod) == target)
        d = bs[i]**a; deltas.append(d)
        qr.append(d*(4*ur[i]*vs[i]-1) % L)
        ur.append(qr[i]*pow(vs[i]*d, -1, L) % L)
        # next v much bigger (toy scale separation)
        vcur = 10**3 * d*d * hs[0] * vcur**3 + random.randrange(10**6)
    return t, L, bs, hs, vs, deltas, qr, ur

def run(J=2, v0=1009, seed=1, Q0exp=None):
    t, L, bs, hs, vs, deltas, qr, ur = construct(J, v0, seed)
    # CRT progressions: q0 = Aq + Mq*k, u0 = Au + Mu*k
    Aq, Mq = L-1, L
    Au, Mu = 1, L
    def impose(A, M, a, c, m):
        # need c + a*(A + M k) = 0 mod m, a,c Fractions with denominators prime to m
        num_c = (c + a*A); num_a = a*M
        for f in (num_c, num_a): assert gcd(f.denominator, m) == 1
        ca = num_a.numerator * pow(num_a.denominator, -1, m) % m
        cc = num_c.numerator * pow(num_c.denominator, -1, m) % m
        assert gcd(ca, m) == 1, "coefficient not a unit"
        k0 = (-cc) * pow(ca, -1, m) % m
        return A + M*k0, M*m
    # h0 | u0
    Au, Mu = impose(Au, Mu, Fr(1), Fr(0), hs[0])
    # affine forms: q_i = a_i * X + c_i, X = q0 (i even) or u0 (i odd); u_i likewise opposite
    qa = [(Fr(1), Fr(0))]  # q_0 = 1*q0
    ua = [(Fr(1), Fr(0))]  # u_0 = 1*u0
    for i in range(J):
        m = vs[i]*deltas[i]*hs[i+1]
        a, c = qa[i]
        if i % 2 == 0: Aq, Mq = impose(Aq, Mq, a, c, m)
        else:          Au, Mu = impose(Au, Mu, a, c, m)
        # q_{i+1} = delta(4 u_i v_i - 1), u_{i+1} = q_i/(v_i delta)
        ua_i = ua[i]
        qa.append((deltas[i]*4*vs[i]*ua_i[0], deltas[i]*(4*vs[i]*ua_i[1]-1)))
        ua.append((a/(vs[i]*deltas[i]), c/(vs[i]*deltas[i])))
    print(f"J={J}: L={L} deltas={['%d^%d'%(bs[i], round(__import__('math').log(deltas[i],bs[i]))) for i in range(J)]} h={hs} v={vs}")
    print(f"  log10 Mq={len(str(Mq))} log10 Mu={len(str(Mu))}")
    # pick q0, u0 of size S
    S = 10**(max(len(str(Mq)),len(str(Mu))) + 25 + 2*len(str(vs[-1])))
    q0 = Aq + Mq*((2*S - Aq)//Mq)
    u0 = Au + Mu*((2*S - Au)//Mu)
    # integer chain (unscaled)
    q = [q0]; u = [u0]
    for i in range(J):
        assert q[i] % (vs[i]*deltas[i]*hs[i+1]) == 0
        q.append(deltas[i]*(4*u[i]*vs[i]-1)); u.append(q[i]//(vs[i]*deltas[i]))
    for i in range(J+1):
        a,c = qa[i]; X = q0 if i%2==0 else u0
        assert a*X + c == q[i]
        assert q[i] % L == qr[i] and u[i] % L == ur[i], "mod-L residues"
        assert (q[i]+1) % (4*t[i]) == 0
    assert u0 % hs[0] == 0
    for i in range(J): assert (q[i]//(vs[i]*deltas[i])) % hs[i+1] == 0
    Ssum = sum(4**(J-1-i)*(q[i]//vs[i]) for i in range(J))
    # w_J = 4^J (q0 u0 - 4p) - Ssum ; check rounding form with alpha,beta,gamma
    gam = sum(Fr(4)**(-1-i)*qa[i][0]/vs[i] for i in range(1,J,2))
    alp = sum(Fr(4)**(-1-i)*qa[i][0]/vs[i] for i in range(0,J,2))
    bet = sum(Fr(4)**(-1-i)*qa[i][1]/vs[i] for i in range(J))
    # target w_J range: need lam v_{J-1} w_J < 4 w_{J-1} ~ q_{J-1}/v_{J-1}
    Wmax = q[J-1] // (vs[J-1]**2 * hs[J-1] * 64 * deltas[J-1]**2 * 10**6)
    base = 4**J*q0*u0 - Ssum
    tries = 0
    WJ = Wmax - ((Wmax - base) % 4**(J+1))
    hard = {1,121,169,289,361,529}
    while True:
        tries += 1
        pp = (base - WJ)//4**(J+1)
        if pp % 840 in hard and all(pow(pp % h, (h-1)//2, h) == h-1 for h in hs) and is_prime(pp):
            break
        WJ -= 4**(J+1)
    p = pp
    print(f"  p found after {tries} tries: {len(str(p))} digits, p mod 840 = {p%840}")
    assert all(chi(h,p) == -1 for h in hs)
    wJ = 4**J*(q0*u0 - p*t[0]) - Ssum
    assert wJ == WJ
    F = (p*t[0] + alp*q0 + bet)/(q0 - gam)
    assert 4**J*((q0-gam)*u0 - p*t[0] - alp*q0 - bet) == wJ, "w_J expansion"
    assert Fr(wJ) == 4**J*(q0-gam)*(u0 - F)
    # scaling
    lam = [hs[i] if chi(q[i],p) == 1 else 1 for i in range(J+1)]
    rows = []
    for i in range(J+1):
        qi, ui = lam[i]*q[i], u[i]//lam[i]
        assert u[i] % lam[i] == 0
        if i < J: vi = lam[i]*vs[i]
        else:
            wj = qi*ui - p*t[J]; vi = -(-qi // (4*wj))
        rows.append(dict(q=qi,u=ui,t=t[i],v=vi))
    print("  lambdas:", lam)
    good = check_chain(p, rows, f"  toy J={J} chain (seed {seed})")
    print("  r:", ["%.3e" % R['r'] for R in rows], " w:", ["%.3e"%R['w'] for R in rows])
    print("  log_p r_J =", __import__('math').log(rows[-1]['r'])/__import__('math').log(p))
    return good

for seed in (1,2,3,4,5):
    run(J=2, v0=1009, seed=seed)
```

`j4.py` (`J=4` algebra-only variant, same directory; `ulimit -v 1500000`):

```python
import sys; sys.set_int_max_str_digits(0)
exec(open('replay7.py').read().split('# ---------- 1.')[0])
src = open('replay7.py').read()
defs = src.split('# ---------- 2. toy faithful construction, J=2, p chosen last ----------')[1].split('for seed in')[0]
# algebra-only variant: p need not be prime; skip characters and lambdas
defs = defs.replace("if pp % 840 in hard and all(pow(pp % h, (h-1)//2, h) == h-1 for h in hs) and is_prime(pp):", "if pp % 4 == 1:")
defs = defs.replace("assert all(chi(h,p) == -1 for h in hs)", "")
defs = defs.replace("lam = [hs[i] if chi(q[i],p) == 1 else 1 for i in range(J+1)]", "lam = [hs[i] if i % 2 == 0 else 1 for i in range(J+1)]  # arbitrary scaling pattern")
defs = defs.replace('good = check_chain(p, rows, f"  toy J={J} chain (seed {seed})")', 'good = check_chain(p, rows, f"  toy J={J} chain, p composite allowed, signs skipped (seed {seed})", require_sign=False)')
defs = defs.replace("len(str(Mq))", "Mq.bit_length()*3//10").replace("len(str(Mu))", "Mu.bit_length()*3//10").replace("len(str(vs[-1]))", "vs[-1].bit_length()*3//10").replace("len(str(p))","p.bit_length()*3//10")
exec(defs)
import builtins
_chi = chi
def chi(a,p): return -1
for seed in (1,2):
    run(J=4, v0=1009, seed=seed)
```
