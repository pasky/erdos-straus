# REVIEW — z132 PUSH at `da8854de0` (Opus 5.5, hostile, cross-lab)

Target: `notes/z132/PUSH.md` at `da8854de0`, focus on the change `cf719fe83..da8854de0` (new §6, edited §0 Result/Label/Scope/F4). Author lane: Astra. Reviewer: Opus 5.5 (Claude). No edits to the work.

**Verdict: ACCEPT-WITH-FIXES.** No mathematical error found in §6. Every displayed identity and congruence there checks by hand and by an independent replay (§4 below). The fixes are about scope and framing. As written, §0 and §6 let a reader believe the §5 towers and the reserved payment add to ES coverage, or that the residual floor applies to the long towers. They do neither. **Triage: NULL is correct**, STATUS delta none. At most one optional clause could be merged into the existing z127 WILD line in FRONTIER §6, with the same root cause (the 4 mod 5 test). No CLAIMED proof, no major flaw.

## 1. Line-by-line check of §6

**(8).** Full credit means `v=1`, `x=Fd`, `u=dz`. Then `a=(dz,d)=d` and the debt is z. From `4Fd≡p (k)`:
* I (`T=1`): `k | 1+4Fd²z² ≡ 1+pdz²`;
* II (`T=p`): `k | p(1+dz²)`, and `(k,p)=1` because `0<k<p`.

So `k | 1+αdz²` with `α=p` (I) and `α=1` (II). With `k=4Fd−p`, `hk=1+αdz²` gives `(4Fh−αz²)d=ph+1`. ✓ ("Multiplying by p/T" is a roundabout route to the same result.) The replay checks (8) on 35,997 random full-credit lifts.

**h=5 in (7).** From (3), `k_y·5=1+d y²`. ✓

**Reserved exit.**
* With `G′=(m′+1)/20` and `d′=(5p+1)/m′`: `4G′d′−p=(m′+5p+1)/(5m′)=(d′+1)/5`. This is `≡3 (4)` because `4|4G′d′` and `p≡1 (4)`, and it is `<p`.
* `k′ | p+4G′d′² = p+(p+k′)d′ ≡ p(1+d′) ≡ 0`. ✓ The displayed Egyptian identity ✓.
* `3 | d′` (`5p+1≡6 (24)`, `m′≠3`). Disjointness of m′ from m, `r_i` and B holds by the size windows `B≤Z₇<m′≤Z₆<r₀`. ✓
* The mean `(1/8)log w₀` and variance O(mean) give existence off a relative `o(1)`. This intersects the positive-proportion family of §5.2 and the density-one family of §5.3. ✓ (Checked at sketch level, like §5.3, which it copies.)

**Residual floor.**
* `5p+1≡2 (4)` forces z odd. ✓
* At z=1 the cofactor is `≡−α≡4 (5)` when `p≡1 (5)`. ✓
* Divisors of `6·N` with all primes of N `≡1 (5)` lie in {1,2,3} mod 5. This includes the case `9|5p+1` (`p≡7 (9)`), which the hypothesis excludes because `3∤N`. ✓
* Attainment at y=3: `3∤G₃=(m+9)/20` since m is a prime >3, and `4∤d`, so `W₁=∞` and `W=W₂=3`. ✓

**Quotient two.**
* `8G=M+1`, `d=(2p+1)/M` odd, `k=4Gd−p=(d+1)/2`, `3|d`, `k<p`. ✓
* The identity `4/p=1/(Gd)+1/(2pGd)+1/(2pG)` holds. ✓
* The failure pattern ("all primes of `(2p+1)/3` in {1,3} or all in {1,5} mod 8") is equivalent to having no divisor ≡7 (8). The replay asserts this on 15,408 primes. ✓

## 2. Substance: what §6 adds, in context of the tower and the z127 WILD residual

**(a) The reserved payment adds zero ES coverage.**
* It is exactly the classical divisor identity for a factor `≡−1 (20)` of `5p+1`. That factor is a negative divisor `≡4 (5)` of `6m` in [z127 WILD](../../../notes/z127/WILD.md) §2, first bullet, which already "pays at once".
* The note concedes in §6 that "it would work without any of the earlier levels". But the §0 Result line ("one can also reserve a classical payment to finish at one") does not say so.
* The linking (credit `x′` divisible by every y) is automatic because `d′` contains every prime of 5p+1 except m′. It carries no information.
* The number of primes paid through a linked chain that are not already paid by WILD §2 is **0**.
* "Almost all p satisfy ES" is classical in any case.

**(b) The long towers of §§5.2–5.3 are disjoint from the WILD residual by construction.** The note does not say this, and it is the main context point.
* §5.2's B construction requires at least three prime factors `≡2 (5)` of 5p+1 (the reserved primes). §5.3 uses the same B, so it requires them too.
* The residual hypothesis forbids any prime factor `≢1 (5)` of `(5p+1)/6`, so it forbids these.
* So neither the `(log p)^{log 2−o(1)}` towers nor the reserved exit ever occurs at a residual prime.
* On the residual only the pointwise §5.1 tower is available. Its debts are `3a` with `a|d/6`, `3a<√m`. All such a are automatically `≡1 (5)` there. The tower's length is governed by the small divisors that happen to be present, not by `2^{w₀}`.
* So §5's distribution statements live, up to density zero, where WILD §2 already pays. Where they would matter, §6 shows the quotient-five tower stops at 3.

**(c) The floor is a mod-5 restatement of WILD's test, not a new obstruction.** One can give the exact classification on the residual (hand proof below; replay-verified):
* Every full-credit quotient-five lift is of Type II.
* The debts are exactly the z with `z≡±3 (10)` and `z²<e` for some divisor `e≡11 (20)` of `5p+1`.

Proof sketch:
* Type I: `k=(1+pdz²)/5<p` forces `dz²<5`. Since e is odd, d is even, so `z=1`, which is excluded.
* `5|z` would force `5|e`.
* `z²≡1 (5)` gives `e≡4 (5)`, which is excluded.
* So `z²≡4 (5)`, hence `e≡1 (5)` and `e≡3 (4)`.
* `k<p` is equivalent to `z²<e`, since `z²≡e−2 (20)`.

Consequences:
* On the residual, the minimum is 3 **iff the shift is active** (some `e≡11 (20)`).
* If the shift is inactive (all primes ≡1 (20)), there is **no** full-credit quotient-five lift at all.
* The assumption "criterion of §5.1" (a prime `11<m≤p^.124`) is needed only for the clause "minimizes without restrictions at its own level". Even there it is stronger than needed: the §1 lemma at y=3 needs only some divisor `e≡11 (20)` with `3∤e` and (2), roughly `0.36e⁵<p`. Primality of e is not needed, and neither is the exponent `.124`. In the replay range `p^.124<11`, so the §5.1 criterion literally never holds there, yet the conclusion holds at every active residual prime.

**(d) The power of the conditional conclusion is low, and the note mostly says so.**
* It restricts one quotient (h=5) and full credit only.
* Quotient two already pays 1,775 of the 5,222 residual primes up to 3·10⁷ (5,599 of 15,408 up to 10⁸), but not 2,404 of the 3,814 active residual primes up to 10⁸. "No contradiction" is the right wording.
* Other quotients h give the classical families (divisor of `ph+1` that is `≡−1` or `≡−p` mod `4h`), each of which can be excluded by congruences on its own.
* Calling the floor "sharp" is fine (it is attained), but "Thus even the freedom of all divisor choices … cannot close the last move" should be tied explicitly to WILD's 4 mod 5 test.

**(e) F4 context.** 2521 is itself an active residual prime:
* `5p+1=6·11·191`, both factors ≡11 (20). The §6 floor 3 is realized there. Concretely, at `e=11`: `G₃=1`, `d=1146`, `k₃=2063`, `x=1146`, and `F=1, u=3438` locks.
* Quotient two also fails there: `(2p+1)/3=41²`.

3361 is an inactive residual prime (`(5p+1)/6=2801≡1 (20)`), so it has no full-credit quotient-five lift at all. The F4 sentence "no prediction" is true. It would be more informative to say that two of the three restricted primes sit in exactly these residual classes, so the floor is consistent with the restricted misses and is no evidence against ES.

## 3. Required fixes, by location

1. **§0 Result (2nd paragraph) and Scope.** Replace "one can also reserve a classical payment to finish at one" with wording that states:
   * the payment is the classical `5p+1` divisor identity ≡ WILD §2 first exit;
   * it is independent of the chain;
   * it adds no ES coverage.

   Drop "or proof of ES in general" in Scope: there is no ES proof "in particular" either. Suggested wording: "no ES conclusion beyond the classical identity of §6".
2. **§6, reserved exit, and §0.** State that §§5.2–5.3's B (three reserved primes `≡2 (5)`) and m′ (`≡4 (5)`) cannot exist on the WILD residual. So the long towers and the reserved exit are confined to non-residual primes, and the §6 floor concerns only §5.1-type pointwise towers.
3. **§6, residual statement.** Say explicitly that this is WILD §2's 4 mod 5 test in (8)'s coordinates. Either give the classification of §2(c), or at least note:
   * Type I quotient five is empty except at z=1;
   * the minimum 3 needs only activeness;
   * §5.1 is used only for the self-level minimizer clause.
4. **§0 Label.** Split §6: the residual floor and the quotient-two remark are PROVED, elementary (with §1's lemma). Only the reserved exit's distribution is relative to BV, fixed-AP PNT and moments. The current label lumps all of §6 under BV.
5. **§6, notation sentence** "h is the quotient, not the price `Fu` of CHARGE". In [CHARGE](../../../notes/z129/CHARGE.md) §3, h is the **debt** and the price is `Gu`. Write "not CHARGE's debt h (nor its price Gu)".

Recommended (optional):
* the F4 detail of §2(e);
* a cross-reference asking whether debt 3 here is the `3Q, D=3` entry of WILD table (4) in another coordinate. Not checked; if it is, say so to avoid presenting a re-encoding.

## 4. Independent replay (this review)

Scratch `mktemp -d`, `ulimit -v 3000000`, `timeout 120`, one process, about 8 s, well under 1 GB. Run with `uv run --offline --no-project --with numpy python replay.py 100000000`. Script sha256 `2618b36009273a1e0fe79260bae47c195c9b2c75972cc5901c37a87ba6395b02`, reproduced in the appendix. Results for hard primes `p≡1,121,361 (840)`, `p≤10⁸`:

| check | result |
|---|---|
| (8) on random full-credit lifts (300 hard primes in `[10⁵,3·10⁵]`, `k<400`, `z<8`, both types) | 35,997 lifts, all satisfy (8) |
| hard p≡1 (5) ≤10⁸ / residual (all primes of `(5p+1)/6` ≡1 (5)) | 89,789 / 15,408 (17%; 21% at 2·10⁶, 18% at 3·10⁷: slow decay, consistent with density zero, not proved) |
| residual active / inactive | 3,814 / 11,594 |
| full-credit quotient-five lifts at residual primes (all divisors e, both types, z<200) | z=1: 0 primes; even z: 0; Type I: 0 lifts; min=3 at all 3,814 active; no lift at any inactive prime; the debt set equals the §2(c) prediction at 15,408/15,408 |
| unrestricted minimum at `k₃` (smallest `e≡11 (20)`): any debt 1 or 2 over all `F|x`, `a|x/F`, both types | none at all 3,814 levels; (2) holds numerically at 2,271 of them (no violation of the lemma); none even where (2) fails |
| reserved-exit identity and level, over prime factors `≡19 (20)` of 5p+1 among 400 hard primes | 69 checked |
| quotient-two identity, level and failure-pattern equivalence | 19,045 identities; pattern equivalence asserted on all residual primes; quotient two pays 5,599/15,408 residual primes, and fails at 2,404/3,814 active residual primes |

Hand checks: §1 above; the 2521 lock (`(p+4u²) mod k₃ = 0`); the first residual prime with (2) true above 10⁶ is `1,055,881` (`(5p+1)/6=11·41·1951`, `k₃=863,903`).

## 5. Coverage and what was not checked

* Checked: §6 in full, line by line; the §0 Result, Label, Scope and F4 changes; the interfaces of §6 with §1's lemma, §5.1's list (7), and the constructions in §§5.2–5.3 (B, `r_i`, m), only as far as they concern disjointness and residual compatibility.
* Not checked:
  * §§2–4, and §5 beyond those interfaces. This includes the conditional THREE/MESH/Hughes stack, the GRH supply in §2, and the BV/moment arguments of §§4–5 beyond sketch level.
  * Any asymptotic range numerically: the §5.1 criterion `m≤p^.124` with `m>11` cannot hold below `p≈11^{8.06}≈2.5·10⁸`, so the replay used condition (2) directly.
  * The relation to WILD table (4), and priority or novelty against the literature (the reserved and quotient-two identities are classical; no novelty claimed by the note).
  * The census z bound (`z<200`) and `p≤10⁸`.

## Appendix: replay script (`replay.py`)

```python
# Independent replay for PUSH §6 (Opus review). Bounded: p <= LIMIT, numpy vector trial division.
import sys, math, random
from fractions import Fraction as Fr
import numpy as np

LIMIT = int(sys.argv[1]) if len(sys.argv) > 1 else 10**8

def isprime(n):
    if n < 2: return False
    for q in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n % q == 0: return n == q
    d, s = n-1, 0
    while d % 2 == 0: d//=2; s+=1
    for a in (2,3,5,7,11,13,17):
        x = pow(a,d,n)
        if x in (1,n-1): continue
        for _ in range(s-1):
            x = x*x % n
            if x == n-1: break
        else: return False
    return True

def factor(n):
    f = {}; q = 2
    while q*q <= n:
        while n % q == 0: f[q] = f.get(q,0)+1; n//=q
        q += 1 if q == 2 else 2
    if n > 1: f[n] = f.get(n,0)+1
    return f

def divisors(n):
    ds = [1]
    for q,e in factor(n).items():
        ds = [d*q**i for d in ds for i in range(e+1)]
    return sorted(ds)

def legendre(a,p): return pow(a % p,(p-1)//2,p)

# ---- (0) sanity of (8) on random full-credit lifts at random hard primes
random.seed(1)
hard = [n for n in range(10**5, 3*10**5) if n % 840 in (1,121,169,289,361,529) and isprime(n)]
chk8 = 0
for p in hard[:300]:
    for k in range(3, 400, 4):
        x = (p+k)//4
        for F in divisors(x):
            d = x//F
            for T,alpha in ((1,p),(p,1)):
                for z in range(1,8):
                    u = d*z
                    if (T + 4*F*u*u) % k == 0:
                        h = (1+alpha*d*z*z)
                        assert h % k == 0
                        h //= k
                        assert (4*F*h - alpha*z*z)*d == p*h+1
                        chk8 += 1
print("(8) identity checked on", chk8, "full-credit lifts")

# ---- (1) residual census p<=LIMIT, p in {1,121,361} mod 840
cands = []
for r in (1,121,361):
    cands.extend(range(r if r>1 else 841, LIMIT+1, 840))
cands = [n for n in cands if isprime(n)]
P = np.array(sorted(cands), dtype=np.int64)
N = (5*P+1)//6
assert np.all(6*N == 5*P+1)
ok = np.ones(len(N), dtype=bool)
rem = N.copy()
small = [q for q in range(2, 10**4) if all(q % s for s in range(2, int(q**.5)+1))]
for q in small:
    m = (rem % q == 0)
    if not m.any(): continue
    if q % 5 != 1:
        ok &= ~m
    while m.any():
        rem[m] //= q
        m = (rem % q == 0)
ok &= (rem % 5 == 1) | (rem == 1)
assert int((rem[ok] > 1).sum()) == 0 or all(isprime(int(c)) for c in rem[ok][rem[ok] > 1][:2000])
res = [int(p) for p in P[ok]]
print("hard p<=%d with p=1 mod 5: %d; residual (all primes of (5p+1)/6 are 1 mod 5): %d" % (LIMIT, len(P), len(res)))

# ---- (2) all full-credit quotient-five lifts at residual primes
stats = dict(active=0, inactive=0, min3=0, typeI=0, z1=0, zeven=0, pred_ok=0, nonempty_inactive=0)
small_e = []
for p in res:
    n5 = 5*p+1
    E = divisors(n5)
    neg = [e for e in E if e % 20 == 11]
    if neg: stats['active'] += 1
    else: stats['inactive'] += 1
    debts = set()
    for e in E:
        d = n5//e
        for alpha in (1,p):
            for z in range(1, 200):
                if alpha*z*z >= e: break  # forced by k<p: 4Fd<2p => alpha z^2 < e
                if (e + alpha*z*z) % 20: continue
                F = (e + alpha*z*z)//20
                k = 4*F*d - p
                if not (0 < k < p): continue
                assert k % 4 == 3 and 5*k == 1 + alpha*d*z*z
                if alpha == p: stats['typeI'] += 1
                debts.add(z)
    if 1 in debts: stats['z1'] += 1
    if any(z % 2 == 0 for z in debts): stats['zeven'] += 1
    pred = {z for z in range(1,200) if z % 10 in (3,7) and any(z*z < e for e in neg)}
    if debts == pred: stats['pred_ok'] += 1
    if debts and min(debts) == 3: stats['min3'] += 1
    if not neg and debts: stats['nonempty_inactive'] += 1
    if neg: small_e.append((p, min(neg)))
print("quotient-5 full credit census:", stats)

# ---- (3) unrestricted minimum at the y=3 level k_3 for the smallest e=11 (20)
def has_debt(p, k, z0):
    x = (p+k)//4
    for F in divisors(x):
        for a in divisors(x//F):
            if math.gcd(z0, x//(F*a)) != 1: continue
            for T in (1,p):
                if (T + 4*F*a*a*z0*z0) % k == 0: return True
    return False
lock_ok = lock_tot = cond2 = 0; viol = []
for p, e in small_e:
    G = (e+9)//20; d = (5*p+1)//e; k = (9*p+4*G)//e
    assert (9*p+4*G) % e == 0 and k == (1+9*d)//5 and 4*G*d - p == k
    C = Fr((p+k)//4, k); W = 3 if G % 9 else 1
    c2 = 16*C*C*G*G*W**4*81 + 4*G*G*W*W < k
    cond2 += c2
    mins = [z for z in (1,2) if has_debt(p, k, z)]
    lock_tot += 1
    if not mins: lock_ok += 1
    elif c2: viol.append((p,e,mins))
print("k_3 levels tested:", lock_tot, "with (2) true:", cond2, "no debt<3 found:", lock_ok, "violations under (2):", viol[:5])
fails = [(p,e) for (p,e) in small_e if has_debt(p,(1+9*((5*p+1)//e))//5,1) or has_debt(p,(1+9*((5*p+1)//e))//5,2)]
print("levels where debt<3 occurs (all without (2)):", len(fails), fails[:5])

# ---- (4) reserved exit and quotient-two identities, quotient-two census on residual primes
cnt = 0
for p in hard[:400]:
    for mp in factor(5*p+1):
        if mp % 20 == 19:
            G = (mp+1)//20; dd = (5*p+1)//mp; x = G*dd
            assert Fr(4,p) == Fr(1,x)+Fr(1,5*p*x)+Fr(1,5*p*G)
            k = (dd+1)//5; assert k == 4*G*dd - p and 0 < k < p and (p + 4*G*dd*dd) % k == 0
            cnt += 1
print("reserved-exit identities checked:", cnt)
cnt = 0; q2pay = 0
for p in hard[:400] + res:
    for M in divisors((2*p+1)//3):
        if M % 8 == 7:
            G = (M+1)//8; dd = (2*p+1)//M; x = G*dd; k = (1+dd)//2
            assert dd % 3 == 0 and k == 4*G*dd - p and 0 < k < p and (p + 4*G*dd*dd) % k == 0
            assert Fr(4,p) == Fr(1,x)+Fr(1,2*p*x)+Fr(1,2*p*G)
            cnt += 1
for p in res:
    f = factor((2*p+1)//3)
    has7 = any(M % 8 == 7 for M in divisors((2*p+1)//3))
    cls = {q % 8 for q in f}
    pred = (7 in cls) or (3 in cls and 5 in cls)
    assert has7 == pred
    q2pay += has7
print("quotient-two identities checked:", cnt, "; residual primes paid by quotient two:", q2pay, "of", len(res))
print("first residual primes:", res[:12])
both = 0; act = 0
for p, e in small_e:
    act += 1
    if not any(M % 8 == 7 for M in divisors((2*p+1)//3)): both += 1
print("active residual primes:", act, "; of these quotient-two exit also fails:", both)
```
