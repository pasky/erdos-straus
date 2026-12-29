# REVIEW_SEED_OPUSB — hostile cross-model review of z126 SEED (`notes/z126/SEED.md` at `6b43c64b7`)

Reviewer: Claude Opus (side agent z126-rseedb), reviewing work written by Astra. Diff `c284767f2..6b43c64b7` contains only the
note. No scripts or data were committed with it.
Replay: the script in the Appendix (save it as `seed_opusb_replay.py` and run
`uv run --offline --no-project --with sympy python seed_opusb_replay.py [types|single]`). It needs under 2 GB and runs in about
1 s per mode. It is embedded here because this review commits only this file.

## 1. Verdict

**ACCEPT-WITH-FIXES.** Triage **BARRIER-SCOPED / METHOD-CX** is right, and STATUS delta none is right.
* No CLAIMED proof of ES.
* No major flaw in §§5–6, or in the deductions of §0, §1 and §6 from Theorem D *as stated*.
* §5 is elementary and correct. I re-derived it line by line and replayed it numerically.
* Its "sufficiently large p" hypothesis is genuinely needed and should be made explicit (F1).
* The single-orbit property of the §5 orbits does not need the density theorem at all (F2).

## 2. What was checked (coverage)

**§5, line by line, by hand.**
* (8) gives `4q | ph+r²` (since `p≡1`, `h≡3 (4)` and r is odd), and `n≡2 (4)`.
* `(r,qk)=1`, and `q>h`.
* The packet identity `4k·1·q=ph+r²`, `1+q=nh·r`, and the Egyptian sum.
* Reducedness, with `p/4<knr<p`.
* Normalization `k=Kj²`: the coordinates and the trace `kn²h²=(ph+r²)(q+1)²/(4qr²)` are unchanged, and the trace is strictly
  increasing in q.

**Derivation of (9).**
* `(F,pW)=1`: `gcd(F,W) | p`, and `p∤W` since p divides none of `k,n,r,q`.
* The two cases, according to where p² sits in `(FY−pW)(FZ−pW)=(pW)²`. The first case is the classical Type II, where Y and Z
  are both divisible by p.
* First option: `c≤2W/F<(q+1)/(2b)`. The linear equation in k forces `a₁=Ck`, `a₂=D`, and then `4br | n` contradicts `n≡2 (4)`.
* Second option: the split `t_ℓ=max(0,v_ℓ(J)−2v_ℓ(k))` exists. The three congruences follow, the bound comes from
  `(u²v)(vw²)=k²`, and `4JD=Ck` contradicts `D=r²>1` with `(D,Ck)=1`.

**The size exclusion of unreduced representatives.**
* `W≤pM+M²≤(21/16)p²<2p²`.
* At the first exchange, `knr′b ≥ p²h/(4r²)−p > 2p²` when `h≥8r²+1` and `p>4r²`.
* The smaller end grows on subsequent exchanges: `x″=(As²−2)sr′−(As²−1)b>y′`.
* Every orbit coordinate is a p-unit (from `Q=ph` with `p∤h`).
* The third coordinate has denominator exactly `r²`.

**§6 and §§0–1, against Theorem D as stated.**
* Reciprocity gives `K>B` from `p≡1 (8)` and the square digits at odd `ℓ≤B`, using `(K/p)=−1` from OFFAXIS §1. That claim was
  read in OFFAXIS and checked numerically on every packet below.
* The six hard classes mod 840 (1, 121, 169, 289, 361, 529) are all `≡1 (8)` and are squares mod 3, 5 and 7, so they are compatible.
* The fixed-class density argument: CRT, divergence of `Σ1/(q−1)`, and blocks.
* In the growing prefix:
  * `L≤e^{θ(2B)}=U^{2c+o(1)}≤U≤X^{.001}`, which needs `A₀≥1000`;
  * `X^{.998}=o(X/(φ(L)log X))`;
  * `B^{−1/2}→0`.
* The text of STEER §4, read at `6b43c64b7`: clean scales, every primitive conductor `≤U`, summed error `<Ix/5` at `x=U^A`. SEED
  uses it as stated.

**Numerical replay (EVIDENCE).**
1. **The pointwise claim of §5.** I tested it exactly, with no use of (9): W is an ES denominator iff some divisor `d | (pW)²`
   has `d≡−pW (mod F)`.
   * Large-p check: `r∈{3,5,7}` with the least admissible h (79, 203, 395), the first 3 primes q of each progression, and
     3 primes p beyond each of `10⁷`, `10¹⁰` and `10¹³`. That is 81 cases, with both `b=1` and `b=q`.
   * The packet identity, reducedness, `(K/p)=−1`, `K≥2`, and the first exchange exceeding 2p² all hold in every case.
   * **No hits at `p>10¹⁰`, except one where q is large**: `p=10003526261`, `q=127189`.
2. **Small-p failures are real.** For `r=3, h=79, q=7109`, 68 of the first 400 admissible primes (up to `9.5·10⁷`) have
   `W=knr` as an ES denominator. Example: `p=48953`, `k=136`, `n=30`, `W=12240`, `F=7`, and
   `4/48953 = 1/12240 + 1/85716703 + 1/61716026160` (classical Type II).
   * Across all `types`-mode runs (p from `10⁵` to `10¹²`), every hit had `b=1` and `k<h(q+1)²/4`, which is exactly the
     first-option threshold derived in F1.
   * The maximum of `log k/log q` over the hits was 1.63.
   * Both Type I and Type II hits occur.
3. **Singleness of the trace (`single` mode).** At 18 primes near `10¹²`, I enumerated every reduced packet (1) on the §5 trace
   `N=Ks²`. In each case it returns exactly the §5 packet: least root r, including normalizations with `j=2,6,11,16,64`.
4. **Control `r=1`, `h=11`.** Both coordinates are ES denominators, as they must be, since the packet is a Type I solution.

**Not checked:**
* the proofs of §§2–4 (the Lemma (4)–(5), the tree count, the boxes, the sieve, the Siegel step, Theorem D itself);
* OFFAXIS §§1,3 beyond reading §1;
* the z79 clean-scale and Landau–Page inputs behind STEER §4;
* the F1–F4 screen facts at 3361, 4545 and 2465;
* priority;
* any density of doubles (no enumeration of all traces at many primes).

## 3. Challenges and debate

* **"Anywhere in those orbits" (§0, bold) overstates the content.** Every unreduced coordinate exceeds 2p², and no p-unit
  ES denominator can be that large. So the orbit-wide exclusion is a one-line size remark. The arithmetic content is that
  the **two reduced coordinates** `k(q+1)/h` and `kq(q+1)/h` are not ES denominators. That is correct and non-trivial, but
  §0 should say this.
* **"Single" does not need Theorem D.** By the §2 height bound, any trace carrying two reduced orbits has
  `h ≥ H(1+4Kn²H²) > K`. All packets on a trace share h (OFFAXIS §3), and the §5 trace has fixed small h with `K ≫ h`. So every
  §5 orbit is the **unique** orbit on its trace, pointwise, at every admissible p with `K>h`. The replay confirms this. The
  density input is needed only for the stronger "no double trace at all at p". As written, §6 ("Intersect … with the
  nondoubles") suggests that the supplied orbits are single only on a density set.
* **"p→∞, q=p^{o(1)}" hides a polynomial threshold that matters.** The replay shows that the conclusion fails often when `k`
  is below roughly `hq²`. The §6 growing prefix is safe (q ≍ log p, k ≍ p/q). Still, "uniformly" in §6 rests on an implicit
  uniformity in q that the note never states. F1 gives an explicit sufficient bound.
* **What the METHOD-CX actually kills.** The barrier is real but narrow:
  * the double-trace density result rules out a strategy needing a second exact inverse orbit at **every** hard prime;
  * §5 rules out retaining a coordinate of **these** constructed higher-root orbits.

  It says nothing about higher-root orbits that are not of shape (8) at the same primes, nor about capped or `c>1` packets.
  The note's "What this does not exclude" paragraph is honest about this, and the §0 scope sentence matches. I agree with
  BARRIER-SCOPED. The result is not BARRIER-BROAD.
* **Effectivity.** Theorem D uses Siegel (§4: "This is ineffective"). So B in the fixed-class statement, and hence the
  positive-density set, is ineffective. §0 does not say so.
* **The label bundles a pointwise elementary result with an unreviewed analytic theorem.** §5 (the pointwise result) is
  elementary, and here replayed. The density statements of §§1 and 6 rest entirely on Theorem D, whose proof (§§2–4) is dense
  and so far unreviewed. That proof is not covered by this review.

## 4. Required fixes (by location)

**F1 (§5, opening and §6 "uniformly").** Replace `q=p^{o(1)}` and the `k^{o(1)}` estimates by an explicit threshold. My
derivation, which the author should check, with `t≤(nrb)²`, `C=4b²`, `D=r²` and `hF=Ck+D`:
* First option: `c≤(q+1)/(2b)` and `|tcD−hca₂| ≤ max((q+1)r²/(2b), h(q+1)²/(4b²))`. So `k>h(q+1)²/4` suffices.
* Second option: `w²≤4tk²/(F−1)` and `u²≤k²C²/(F−4tD²)`. So `F>max(Cw,4tDu)` holds once `k>2(q+1)²h`,
  `k>8(q+1)⁴b²r⁴/h`, and `F≥8tD²`.

A clean sufficient condition is `k>8(q+1)⁶r⁴`. Add the counterexample `p=48953` (§2.2 above) to show that the threshold is
not cosmetic.

**F2 (§§0, 6).** State that the §5 orbits are single pointwise, by `h≥H(1+4Kn²H²)>K>h`. Reserve the density step for "no
double trace at p".

**F3 (§0 Result).** Reword "anywhere in those orbits" to say that the two reduced coordinates are excluded arithmetically, and
that every other coordinate exceeds 2p² and is excluded by size.

**F4 (§5 details).** Add one line each for:
* `(F,pW)=1`;
* the valuation split `t_ℓ=max(0,v_ℓ(J)−2v_ℓ(k))`;
* the explicit first-exchange bound `knr′b ≥ p²h/(4r²)−p`, which needs `p>4r²`.

**F5 (§0 Label).** Split the label:
* §5: PROVED, elementary, numerically replayed;
* §§1 and 6 densities: PROVED rel. Theorem D, whose §§2–4 proof is **cross-review owed**, and **ineffective** (Siegel);
* §6 growing prefix: additionally rel. STEER §4 and the z79 clean scales.

**F6 (§0 Review / "no computation").** Cite this replay (Appendix). Optionally commit a lane replay of §5 alongside the note.

**F7 (§6, minor).** For the `r=1` list, say that `h≡3 (4)` is needed for `4q | ph+1`, while `h>8r²` is not.

None of F1–F7 changes the triage or the conclusions. F1 and F2 change how the statements read and how strongly they are
claimed.

## Appendix — replay script

```python
# Independent replay for REVIEW_SEED_OPUSB.md (z126 SEED §5 / §6 arithmetic).
# Direct ES test: W is a denominator of some ES triple for 4/p iff some positive divisor d of (pW)^2
# satisfies d ≡ -pW (mod F), F=4W-p, (F,pW)=1  (then Y=(pW+d)/F, Z=(pW+(pW)^2/d)/F).
import sys
from math import gcd, isqrt
from sympy import factorint, isprime, nextprime, jacobi_symbol, divisors

def divs_sq(fac):
    ds = [1]
    for q, e in fac.items():
        ds = [d * q**i for d in ds for i in range(2 * e + 1)]
    return ds

def es_hit(p, W):
    F = 4 * W - p
    if F <= 0:
        return None
    assert gcd(F, p * W) == 1
    fac = factorint(W); fac[p] = fac.get(p, 0) + 1
    t = (-p * W) % F
    for d in divs_sq(fac):
        if d % F == t:
            return d
    return False

def sqfree(k):
    K = 1; j = 1
    for q, e in factorint(k).items():
        if e % 2: K *= q
        j *= q ** (e // 2)
    return K, j

def h_for(r):
    h = 8 * r * r + 1
    while not (h % 4 == 3 and gcd(h, r) == 1):
        h += 1
    return h

def qs_for(r, h, cnt):
    m = 4 * h * r; a = 2 * h * r - 1; out = []; q = a
    while len(out) < cnt:
        if isprime(q): out.append(q)
        q += m
    return out

def primes_for(r, h, q, start, cnt):
    # p ≡ 1 mod 4, p*h ≡ -r^2 mod q
    c = (-r * r * pow(h, -1, q)) % q
    M = 4 * q
    # solve p ≡ 1 (4), p ≡ c (q)
    p0 = next(x for x in range(c, c + 4 * q, q) if x % 4 == 1)
    p = start - (start % M) + p0
    out = []
    while len(out) < cnt:
        if p > start and isprime(p): out.append(p)
        p += M
    return out

def check(p, r, h, q, verbose=False):
    assert (p * h + r * r) % (4 * q) == 0
    k = (p * h + r * r) // (4 * q); n = (q + 1) // (h * r)
    assert n * h * r == q + 1 and n % 4 == 2
    s = n * h; A = 4 * k
    # packet identity (unnormalized, x=1,y=q)
    assert A * 1 * q == p * h + r * r and 1 + q == s * r
    # 4/p = 1/(knr)+1/(knrq)+r^2/(pkq)
    from fractions import Fraction as Fr
    assert Fr(1, k*n*r) + Fr(1, k*n*r*q) + Fr(r*r, p*k*q) == Fr(4, p)
    assert 2 * r <= A * s and p/4 < k*n*r < p
    K, j = sqfree(k)
    assert jacobi_symbol(K, p) == -1 and K >= 2
    res = {}
    for b in (1, q):
        res[b] = es_hit(p, k * n * r * b)
    # first exchanges (keep b): r' = A s b - r; coords k n r' b, k n r' (s r' - b); need > 2p^2
    ex = min(k * n * (A * s * b - r) * b for b in (1, q))
    return res, ex > 2 * p * p, K

if __name__ == "__main__":
    tot = 0; bad = []
    for r in (3, 5, 7):
        h = h_for(r)
        for q in qs_for(r, h, 3):
            for start in (10**7, 10**10, 10**13):
                for p in primes_for(r, h, q, start, 3):
                    res, big, K = check(p, r, h, q)
                    tot += 1
                    if any(v for v in res.values()) or not big:
                        bad.append((r, h, q, p, res, big))
    print("large-p cases checked:", tot, "failures:", bad)
    # small-p threshold scan: where does the claim fail (r=3,h=79, smallest q)?
    r = 3; h = h_for(r); q = qs_for(r, h, 1)[0]
    fails = []; cnt = 0
    for p in primes_for(r, h, q, 1, 400):
        cnt += 1
        res, big, K = check(p, r, h, q)
        if any(v for v in res.values()) or not big:
            fails.append((p, {b: bool(v) for b, v in res.items()}, big))
    print("r,h,q =", r, h, q, "small primes scanned:", cnt, "largest:", p)
    print("small-p failures (p, hits, first-exchange>2p^2):", fails[:20], "count", len(fails))
    # r=1 control: paid orbit must give ES (Type I hit at W=kn via J=b^2 k ... direct test)
    r = 1; h = 11; q = qs_for(1, h, 1)[0]
    for p in primes_for(1, h, q, 10**9, 2):
        k = (p * h + 1) // (4 * q); n = (q + 1) // h
        print("r=1 control p=%d q=%d: hits" % (p, q), bool(es_hit(p, k * n)), bool(es_hit(p, k * n * q)))

def classify(p, W, d):
    # d = FY - pW; Type I iff p^2 | d or p^2 | (pW)^2/d
    e = (p * W) ** 2 // d
    return "I" if (d % (p * p) == 0 or e % (p * p) == 0) else "II"

if __name__ == "__main__" and "types" in sys.argv:
    from math import log
    rows = []
    for r in (3, 5, 7):
        h = h_for(r)
        for q in qs_for(r, h, 3):
            for start in (10**5, 10**6, 10**7, 10**8, 10**9, 10**10, 10**11, 10**12):
                for p in primes_for(r, h, q, start, 6):
                    k = (p * h + r * r) // (4 * q); n = (q + 1) // (h * r)
                    for b in (1, q):
                        W = k * n * r * b; d = es_hit(p, W)
                        if d:
                            rows.append((r, q, p, b, classify(p, W, d), round(log(k) / log(q), 2), k > h * (q + 1) ** 2 / 4))
    print("hits:", len(rows))
    for x in rows: print(x)
    print("max log_q k among hits:", max(x[5] for x in rows))

def reduced_orbits_at_trace(p, K, s):
    # all reduced inverse packets (1) at trace N=K s^2: h|s, n=s/h, p/4<Knxr<p, F=4Knxr-p, h=(4Kx^2+r^2)/F
    out = []
    for h in divisors(s):
        n = s // h; lim = (p - 1) // (K * n)
        for x in range(1, lim + 1):
            for r in range(1, lim // x + 1):
                F = 4 * K * n * x * r - p
                if F <= 0 or (4 * K * x * x + r * r) % F or (4 * K * x * x + r * r) // F != h: continue
                y = s * r - x
                if y >= x and gcd(h, r) == 1 and 2 * r <= 4 * K * s * x:
                    assert 4 * K * x * y == p * h + r * r
                    out.append((h, x, y, r))
    return out

if __name__ == "__main__" and "single" in sys.argv:
    for r in (3, 5, 7):
        h = h_for(r)
        for q in qs_for(r, h, 2):
            for p in primes_for(r, h, q, 10**12, 3):
                k = (p * h + r * r) // (4 * q); n = (q + 1) // (h * r)
                K, j = sqfree(k); s = n * j * h
                orbs = reduced_orbits_at_trace(p, K, s)
                print(r, q, p, "K=%d j=%d" % (K, j), "reduced packets at trace:", orbs)
```
