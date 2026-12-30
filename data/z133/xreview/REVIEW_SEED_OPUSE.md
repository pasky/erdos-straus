# REVIEW_SEED_OPUSE — independent hostile review of SEED §§7–10 (+ §0 additions) at `81b574fcf`

Reviewer: Opus (Claude), cross-lab hostile review of Astra work. I did **not** read the other SEED reviews (`REVIEW_SEED_OPUS*.md`) before writing this one.
Object: `git show 81b574fcf:notes/z133/SEED.md`, i.e. the diff `495db1976..81b574fcf`. That diff touches only `notes/z133/SEED.md` (+111 lines: the §0 "Separate result"/"Label (§§7–10)" lines and §§7–10). No scripts or data were added.
Interfaces read: BACKBANK §0, §§9–12 at `66e4948df` (diffed against the cited `d3012fea6`), SPLICE §§0–3, 7 at `c796700b4` (and its later diff to `bedad8ac1`), CUT §1, CHARGE §3 at `64dabdfcc`.

## Verdict

**ACCEPT-WITH-FIXES.** Triage **NULL** is correct; STATUS delta none.

I found no mathematical error in the §§7–10 deductions. The nested divisor construction, the A-adic lifting, the exact identities, the new §8 lock, the Kneser opening and the BACKBANK reparametrization all check out by hand, within the scope of the interfaces. Toy replays (below) agree on 2 + 18 exact unrestricted minima. The fixes concern labels, pins, the quantification of the hypothesis in §0, and the vacuity and scale statement. None is a major flaw, and nothing here is a CLAIMED proof.

## 1. What §§7–10 actually prove (the reviewer's restatement)

* **Hypothesis (the source).** Take F=4g′p+B² with B odd in (Y,2Y], Y=e^λ and 2000t≤λ≤exp(w^3.1). It must have I≥λ²⁰ distinct primes in (Y^.4,Y²], and the vector of −1 must lie in the 𝔽₂-span of the (mod 8, (·/r)_{r|B}) vectors of the prime factors of F through Y².
* **Conclusion.** There are s=⌊.01 log min(I,e^{t/2})⌋ strict whole transfers between exhibited unrestricted minima:
  * an opening level with debt W (via CHARGE §3);
  * then s nested levels with debts G₂>…>G_{s+1}=y, where y can be taken in a prescribed class mod M≤Y^s;
  * optionally, given a §1-use-2 bank, one more transfer y→b (via BACKBANK §§9–11, unsifted law).
* **What it does not do.** It gives no payment and no statement about supply. The final debt b is unpaid, and B2 is untouched.

## 2. Line-by-line checks (all PASS unless noted)

**§7 setup.**
* F is odd and prime to B, since r|B and r|F force r|4g′p.
* "−m a unit square mod 4a=16g′B² ⇔ vec(m)=vec(−1)" holds by Hensel. At 2, −m≡1 mod 8 suffices for modulus 16 or 32. At r|B the Legendre condition suffices.
* I≪L/λ by size. Since log I≤t, we get log I₀≥(log I)/2, so s≫log I.
* I₀≥λ²⁰ needs t/2≥20w^3.1, which holds eventually.
* SPLICE equivalence: no veto (8) gives an m (4) from tags and Q⊂(L^1900,L^2001)⊂(Y^.4,Y²] at Y=X². Hence vec(−1) is in the span, as claimed. The later SPLICE fix `bedad8ac1` concerns padding and length, not this equivalence.
* "Full rank by even tag products + one prime 7 mod 8": correct, since even tag products are 1 mod 8.

**§8 sizes (9).**
* 16^s≤I₀^{.0278} and λ≤I₀^{.05} give N₁≤I₀^{.08}.
* The counts ∑_{j≥i}(N_j+d)≤(16/15+o(1))N_i≤1.1N_i hold.
* m_{i+1}²≤Y^{4.4N_i/16}=Y^{.275N_i}=o(Y^{.4N_i}).
* Y^{4·10⁸s}=o(m_s) needs only s<λ.
* Y^{2I₀}=exp(L^{1/2+o(1)})=p^{o(1)}.
* The construction (basis, N_i outside, correction to −1 resp. to the identity, all fresh primes) is correct and squarefree.

**A-adic progression.** The forward congruence G_{i+1}²≡AG_i−m_i mod A^{i+1} is well defined from G_i mod A^i, and it is solvable by a unit at every prime of A. The backward integer reconstruction keeps the classes, positivity and the unit property. Moduli: k_*≤Y^{4s+3}≤Y^{7s}. Inductive sizes: G_{i+1}²=o(m_i) and G_{i+1}=o(G_i), checked.

**Arithmetic.** I verified each of the following:
* hk=v+Dz² (from 4hvG=m+z² and mD=F);
* mk=pz²+4Gv²;
* 0<k<p, k≡3 (mod 4), k=p^{1−o(1)}, x/k≈m/(4z²);
* gcd (Dz,Dv)=D, credit GD, debt z;
* the Type II congruence after multiplying by 4GD.

**§8 lock (new, not via CHARGE).**
* Both reductions I: k|z²V−4Jcu′² and II: k|V+cu′² are verified.
* The zero case in I is impossible by parity (D and z are odd).
* The two ranges are handled by size.
* The key valuation step v_r(J)=v_r(G)≤1 for r|z follows correctly from m=AG−z² being squarefree. A coprimality (z,m)=1 is therefore indeed unnecessary, and this is a genuine improvement over SPLICE §2's middle lock, which used (y,J₁)=1.
* Conclusion: z|u′, so the minimum is exactly z.

Note: minimizers need **not** be unique, and they need not all have credit GD. Toys found alternatives with credit GD/7 and GD/3 when p²|G for some prime p (a G is non-squarefree). The chain uses the displayed minimizer, consistent with §1's convention. Fix F6 asks for one sentence on this.

**§9 opening (Kneser).**
* Prime count: density 1/8 from three independent classes (conductors 4, p, q_*>L^800). The sieve on (r−1)/2 to λ⁵ at level L is fine since t/log λ→∞. The GRH error O(L⁴²) per j≤L is fine.
* Collisions: the log of a subset-product difference is ≤2000tλ, so there are ≤25λ prime divisors above L⁸⁰. The bad-block fraction is L⁸⁰/(Nλ⁴)+O(t log λ/λ³)=o(1), where N=2^{⌈1000t⌉}≥L^{693}.
* Kneser: there are ≥λ⁵/2 good blocks, each with support ≥L⁸⁰/λ⁴. A stabilizer of index >2 has index >λ⁵ (the odd part of r−1 is λ⁵-rough), so |H|<2L⁸⁰/λ⁵. Then ∑(|A_j|−|H|)≥L⁸⁰(λ/2−1)>r−1, a contradiction. So the index is ≤2, and q_* covers the nonsquare coset.
* Lock: k₀≡3 (mod 4); D₀=(W,(r+1)/4)=1 since every prime of W is >r; CHARGE §3 (2) holds with g=1, R=W², x₀/k₀≈r/4.
* Transfer: W≥Y^{.1I₀}>G₁>G₂ and W|D₁.
* All choices are made in a valid order: Q, then the m's, then r and W, then the y class, then R, then H.

**§9 destination vs BACKBANK at `66e4948df` and SEED §1.**
* **The bank qualifies as a KIT §1 bank.** In §1 use 2, Y=X, R₀=4g₀D²E|b gives 4g₀|b, and q∈(32X/P,64X/P] gives q>X^.9. The P is odd and log P=O(w⁴(log w)²)=o(t). For n_*=⌈exp(w⁴)⌉ we have exp(w^1.15)≤n_*=exp(o(t)), and w=log log X=log t+O(1).
* **The reparametrization L_*=Y^s, t_*=sλ, C=10 is admissible.**
  * log t_*≤2w^3.1, so n_* dominates every fixed power of t_*, and n_*≥exp(w_*^1.15).
  * Bank primes have log≥900t≫10000 log t_* and log q=O(t)≤O(t_*).
  * Sample h=t_*¹²: union bound 2ht_*^{−400}. Fibre: 2^{h−1}/e^{O(t_*⁸)}>U_*². Differences: log O(t_*¹³).
  * (13): U_*^{−.5}t_*^{740}.
  * Coverage: 2R·exp(−n_*t_*^{−1000}/4)=o(1), since log R=O(t_*⁴).
  * k_* is even and divisible by the primes of B, so the **unsifted** law (Dedekind ERH plus KIT §7.2) is required. SEED says so, and the label includes it.
  * Character sum: k_*(2/t_*)^{m₁}≤e^{7t_*−12040t_*(1−o(1))}.
  * Principal factor: ω(k_*) among pool primes is O(t_*).
* **Ranges.** U_*^{m₁}=Y^{1.204·10⁸s} and (2U_*)^{m₁}≤Y^{1.505·10⁸s}, both inside (Y^{3000s},Y^{2·10⁸s}]. Then y²=o(m_s), and the count is ≫Y^{3000s}/(sλ).
* **Final lift.** Odd |S₁| with exponent-2 unit groups gives m≡−1 (mod 4g). y|R|H. log m=O(n_* log X)=o(L) **in the original L**, as SEED correctly retains. H≥y>b≍X (Y≥X²). k₁ is direct, ≡3 (mod 4), and the minimum is b by CHARGE (2).
* **Pin difference.** `d3012fea6`→`66e4948df` changes only §10's sifted-case wording (unused here), §11's principal-factor justification (same content) and log R O(t⁵)→O(t⁴) (SEED's O(t_*⁵) remains a valid upper bound), and adds a "numerical scale" paragraph. No substantive impact, but the pin should move (F3).

**§10.**
* The no-reuse remark for m≥A² is correct.
* Example: 78791=400·197−9 is in fact **prime**, not merely squarefree. G(197)=294=2·3·7², G(3)=197, and both z²<m.
* The CRT class 4p≡−25 (mod m) with p≡1 (mod 840) is reduced.
* Replayed exactly (§4).

## 3. Challenges and debate

* **C1 (vacuity of the source; main substantive point).** The hypothesis needs ≥λ²⁰≥(2000 log log p)²⁰ distinct primes of one integer F≍p in (Y^.4,Y²]. Under the Kubilius/Poisson model the count is roughly Poisson(log 5). Summing over ≤4Y choices of (B,g′) and over λ, the expected number of sources is ≪∑_λ e^λ(e·1.61/λ²⁰)^{λ²⁰}→0, super-exponentially. So, heuristically, the source exists at essentially no large p. Unlike the §1-use-2 banks, it is **not** the alternative of any proven dichotomy. SEED does say "nor a proof that these hypotheses ever occur" and "not evidence that they do". The §0 "Separate result", however, reads as a usable tool ("Given one sufficiently repeated shift…") without quantifying it. It should state the quantitative hypothesis and its non-occurrence status (F2).
* **C2 (value of "≫log I drops").** The chain starts at W=p^{o(1)} and ends at the same KIT debt b that SPLICE reaches in two drops under a much weaker repetition hypothesis (I≥K+ω(B)+2 versus λ²⁰). The extra arrows add no size progress at the endpoint and no payment. NULL is right, and the arrow count should not be promoted as a record of any kind.
* **C3 (label vocabulary).** "PROVED given the source, relative to Dirichlet GRH" conflicts with AGENTS §3: PROVED is allowed only relative to *published theorems*, and GRH is not one. It also conflicts with the note's own main label ("CONDITIONAL on Dirichlet GRH"). BACKBANK uses the same phrasing as precedent, but the conflict remains. GRH enters only the opening prime count; the nested chain and lock (§8) are elementary given the source. The clean split is: §8 PROVED (elementary, given the source); §9 opening and assembly CONDITIONAL on Dirichlet GRH; transfer to b additionally CONDITIONAL on BACKBANK §§9–11 inputs.
* **C4 (numerical scale).** Coverage needs n_*t_*^{−1000}≫log R, i.e. w⁴>1005 log t_*~1005·w^{3.1}, so w=log log log p≳2·10³ before constants. The Kneser count needs λ≥6, and §7 needs I₀≥e¹⁰⁰. §§7–10 contain no vacuity sentence, while BACKBANK and SPLICE do. One should be added (F2).
* **C5 (stress: basis primes).** The §8 basis is drawn from **all** prime factors of F through Y², which may be ≤Y^.4, outside Q, or divide F to a higher power. This is harmless for squarefreeness and sizes, since m_i≥Y^{.4N_i} comes from the Q-primes alone. §9's "unused Q-primes" must, however, exclude the basis primes. That is implicit; make it explicit (F6).

## 4. Independent computations (uv, sympy 1.14, `ulimit -v 4000000`, `timeout`, scratch `mktemp -d` → `/tmp/seedrev.lGU7`, one process each, <1 GB, each <45 s)

**(a) §10 example, exact.**
* Setup: a prime p≈2^213 with p≡1 (mod 840) and 4p≡−25 (mod 78791). It was built as p=(78791·q₁q₂−25)/4, so the factorization of x is known.
* Method: exhaustive minimum over T₀∈{1,p}, every G|x, every d|x/G and u′≤z, with gcd(u′,x/(Gd))=1.
* Result: the minimum debt is 197 at the z=197 level and 3 at the z=3 level, attained by the displayed lifts.
* At z=197 there is a second minimizer, (II, G=6, d=49D), with the same credit 294D.

**(b) Random nested 3-level chains m₃|m₂|m₁|F.**
* Setup: (B,g′)∈{(3,1),(3,2),(7,1)}, m₁≈2^42…2^53, p≈2^438…2^513, x factored by construction.
* Two runs (sympy's randprime is unseeded, so the instances differ): 6 chains, 18 levels.
* Result: every level has exact minimum debt z, the displayed credit GD attains it, and the transfers are strict and whole.
* Some levels had extra minimizers with credit GD/7 or GD/3, from G with a square factor.

**(c) A-adic forward lift and backward reconstruction (§8).**
* Setup: (B,g′,s)∈{(15,2,4),(21,1,3),(5,1,5),(33,2,3)}, random nested m's with −m_i unit squares mod A.
* Result: in all 4 cases unit roots exist at every stage, and the backward integers are integral, are units at A, and match the targets mod A^i.

**Not replayed / not checked:**
* the asymptotic Kneser opening numerically;
* the CHARGE locks at k₀ and k₁ (they need factoring of x₀, x₁; the statement was hand-checked against CHARGE (2));
* BACKBANK's pool and Hecke/ERH estimates (interface only);
* §§1–6 (Hughes adaptations), RESONANCE §4 and PUSH §5 comparisons, KIT bank supply, external formalizations, priority.

The scripts are reproduced below.

## 5. Required fixes (by location)

* **F1 §0 Label (§§7–10):** relabel per C3. For example: "§8 chain and lock PROVED (elementary) given the source; with the opening and assembly CONDITIONAL on Dirichlet GRH (…); transfer to b CONDITIONAL additionally on …".
* **F2 §0 Separate result / Scope:**
  * Quantify the source: F=4g′p+B², B odd in (Y,2Y], 2000t≤λ≤exp(w^3.1), I≥λ²⁰ in (Y^.4,Y²], plus the span condition.
  * State M≤Y^s for the prescribed class.
  * Add: "the source is not known to occur at any p and is not the alternative of any proved dichotomy (heuristically absent at almost all p)".
  * Add: "numerically vacuous (needs log log log p ≳ 2·10³)".
* **F3 Pins (§0, §9):** BACKBANK `d3012fea6`→`66e4948df` (reviewed A–G fixes; no substantive change for the unsifted use). Optionally SPLICE `c796700b4`→`bedad8ac1`.
* **F4 §0:** "No Hughes for this implication from the two banks" → "from the source and the destination bank".
* **F5 §0:** "extends RESONANCE §4" is unsupported in §§7–10. Write "compare", or give the extension.

## 6. Recommended (non-blocking)

* **F6 §8–§9:**
  * State that the basis may use primes of F outside Q and that §9's "unused" excludes them.
  * Add one sentence that minimizers are not unique (credit GD/ℓ alternatives exist when ℓ²|G) and that the chain uses the displayed minimizer.
* **F7 §10:** 78791 is prime. Write "prime" rather than "squarefree (trial division through 280)".
* **F8 §0 Triage:** extend the parenthetical to "(…; §§7–10 conditional long chain)".
* **F9 §7 head:**
  * Add a notation-reset sentence: s, W, D, F, Q, J, N and I (count versus Type I) all clash with §§1–6 usage.
  * §7's first sentence ("uses the larger bank threshold") applies only to the optional destination; say so.

No master files were touched by `81b574fcf`. Lane caps do not apply, and no STATUS/FRONTIER/WAVES edits are owed.

## Appendix: replay scripts (as run)

```python
# Targeted replay of SEED §8 lock / §10 example: brute-force unrestricted minimum debt at a level.
import random, sys
from math import gcd, isqrt
from sympy import isprime, factorint, divisors, nextprime, randprime

def min_debt(p, k, x_fac, zmax):
    """Min debt u' <= zmax over T0 in {1,p}, G|x, d|x/G, gcd(u', x/(G d))=1, k | T0+4 G d^2 u'^2.
    Returns (min debt or None, list of minimizers (T0,G,d))."""
    assert (p + k) % 4 == 0
    x = (p + k) // 4
    from itertools import product as _pr
    ps=list(x_fac.items()); assert eval('*'.join(f'{a}**{b}' for a,b in ps))==x
    def dv(fac):
        res=[1]
        for q,e in fac.items():
            res=[r*q**i for r in res for i in range(e+1)]
        return res
    divs = dv(x_fac)
    best = None; mins = []
    for G in divs:
        xg = x // G
        for d in [dd for dd in divs if xg % dd == 0]:
            c = (4 * G * d * d) % k
            if gcd(c, k) != 1:
                continue
            ci = pow(c, -1, k)
            for T0 in (1, p):
                t = (-T0 * ci) % k
                r = isqrt(t)
                if r * r == t and 1 <= r <= zmax and gcd(r, xg // d) == 1:
                    if best is None or r < best:
                        best = r; mins = [(T0 == p and 'II' or 'I', G, d)]
                    elif r == best:
                        mins.append((T0 == p and 'II' or 'I', G, d))
    return best, mins

def find_p(m, h, v, target_bits, rng):
    """Find prime p = (m*D - v)/h, p = 1 mod 840, D = q1*q2 with q1,q2 primes (known factorization)."""
    for _ in range(200000):
        q1 = randprime(2**(target_bits//2 - 2), 2**(target_bits//2 - 1))
        # need m*q1*q2 = v + h*p with p = 1 mod 840  ->  m q1 q2 = v + h mod 840h
        mod = 840 * h
        if gcd(m * q1, mod) != 1:
            continue
        want = ((v + h) * pow(m * q1, -1, mod)) % mod
        base = 2**(target_bits//2 - 1)
        q2 = base - base % mod + want
        for _ in range(4000):
            q2 += mod
            if isprime(q2) and q2 != q1:
                num = m * q1 * q2 - v
                if num % h == 0:
                    p = num // h
                    if p % 840 == 1 and isprime(p):
                        return p, q1, q2
    raise RuntimeError('no p')

rng = random.Random(133)
out = []
# --- (a) the §10 example: g'=1, B=5, h=4, v=25, a=100, A=400, m=78791, debts 197 and 3
h, v, A, m = 4, 25, 400, 78791
assert A * 197 - 9 == m and (m + 197**2) % A == 0 and (m + 9) // A == 197 and (m + 197**2) // A == 294
p, q1, q2 = find_p(m, h, v, 200, rng)
F = h * p + v; D = F // m; assert D == q1 * q2
for (G, z) in [(294, 197), (197, 3)]:
    x = G * D * v; k = 4 * x - p
    assert 0 < k < p and k % 4 == 3 and h * k == v + D * z * z and m * k == p * z * z + 4 * G * v * v
    fac={}
    for part in (factorint(G), factorint(v), {q1:1,q2:1}):
        for a,b in part.items(): fac[a]=fac.get(a,0)+b
    best, mins = min_debt(p, k, fac, z)
    out.append(f"(a) p~2^{p.bit_length()} level z={z}: min debt {best}, minimizers {mins[:4]} (n={len(mins)}); expect {z}, credit GD={G*D==mins[0][1]*mins[0][2]}")
print('\n'.join(out)); sys.stdout.flush()

# --- (b) random nested 3-level chains m3 | m2 | m1 | F, debts W? (opening not replayed) G2 > G3 > y
def unit(z, A): return gcd(z, A) == 1
def sqfree_primes(*ps): return len(set(ps)) == len(ps)
def build(rng, B, gp):
    h = 4 * gp; v = B * B; a = h * v; A = 4 * a
    for _ in range(100000):
        r1, r2 = randprime(1000, 3000), randprime(1000, 3000)
        if r1 == r2 or not unit(r1 * r2, A): continue
        m3 = r1 * r2
        ys = [y for y in range(1, isqrt(m3)) if unit(y, A) and (y * y + m3) % A == 0]
        if not ys: continue
        y = rng.choice(ys[len(ys)//2:]); G3 = (m3 + y * y) // A
        if not unit(G3, A): continue
        cls = (-G3 * G3 * pow(m3, -1, A)) % A
        n2 = None
        for c0 in range(G3 * G3 // m3 + 1, G3 * G3 // m3 + 1 + 200 * A):
            if c0 % A == cls and isprime(c0) and c0 not in (r1, r2): n2 = c0; break
        if n2 is None: continue
        m2 = m3 * n2; G2 = (m2 + G3 * G3) // A
        assert (m2 + G3 * G3) % A == 0
        if not unit(G2, A) or G3 * G3 >= m2: continue
        cls = (-G2 * G2 * pow(m2, -1, A)) % A
        n1 = None
        for c0 in range(G2 * G2 // m2 + 1, G2 * G2 // m2 + 1 + 400 * A):
            if c0 % A == cls and isprime(c0) and c0 not in (r1, r2, n2): n1 = c0; break
        if n1 is None: continue
        m1 = m2 * n1; G1 = (m1 + G2 * G2) // A
        if G2 * G2 >= m1: continue
        return h, v, A, [(m1, G1, G2, n1 * n2 * 1, 1), (m2, G2, G3, n2, n1), (m3, G3, y, 1, n1 * n2)], (r1, r2, n2, n1)
    raise RuntimeError

for trial, (B, gp) in enumerate([(3, 1), (3, 2), (7, 1)]):
    h, v, A, levels, prs = build(rng, B, gp)
    m1 = levels[0][0]
    p, q1, q2 = find_p(m1, h, v, max(400, 8 * m1.bit_length() + 40), rng)
    F = h * p + v; D1 = F // m1; assert D1 == q1 * q2
    res = []
    prev_debt = None
    for (m, G, z, _, extra) in levels:
        D = D1 * extra; assert D * m == F
        x = G * D * v; k = 4 * x - p
        assert 0 < k < p and k % 4 == 3 and h * k == v + D * z * z and m * k == p * z * z + 4 * G * v * v
        assert gcd(z, v) == 1
        fac = {}
        for part in (factorint(G), factorint(v), factorint(extra) if extra > 1 else {}, {q1: 1, q2: 1}):
            for aa, bb in part.items(): fac[aa] = fac.get(aa, 0) + bb
        best, mins = min_debt(p, k, fac, z)
        credits = sorted(set(Gc * dc for _, Gc, dc in mins))
        print('   level z=%d credits/(GD):' % z, [c0 / (G * D) for c0 in credits], 'mins (type,G):', [(t0, Gc) for t0, Gc, dc in mins])
        ok = best == z and (G * D) in credits and (prev_debt is None or (G * D) % prev_debt == 0 and prev_debt > z)
        res.append((z, best, ok, len(mins)))
        prev_debt = z
    print(f"(b{trial}) B={B} g'={gp} A={A} m1~2^{m1.bit_length()} p~2^{p.bit_length()} primes={prs}: levels (z,min,ok,#minimizers)={res}")
```

```python
# SEED §8 "single progression of y": A-adic forward lift then backward integer reconstruction.
import random
from math import gcd
from sympy import sqrt_mod, randprime
rng = random.Random(7)
res = []
for B, gp, s in [(15, 2, 4), (21, 1, 3), (5, 1, 5), (33, 2, 3)]:
    h = 4 * gp; v = B * B; A = 4 * h * v
    # nested m_s | ... | m_1 with -m_i unit square mod A: build m_s with vector of -1, then multiply by identity-vector factors
    def is_negsq(m): return gcd(m, A) == 1 and sqrt_mod((-m) % A, A) is not None
    ms = [None] * (s + 2)
    while True:
        m = randprime(10**3, 10**5) * randprime(10**3, 10**5)
        if is_negsq(m): break
    ms[s] = m
    for i in range(s - 1, 0, -1):
        while True:
            n = randprime(10**3, 10**6)
            if gcd(n, ms[i + 1]) == 1 and is_negsq(ms[i + 1] * n): break
        ms[i] = ms[i + 1] * n
    # forward: unit target G1 mod A; G_{i+1}^2 = A G_i - m_i mod A^{i+1}
    G = [None] * (s + 2)
    while True:
        G[1] = rng.randrange(1, A)
        if gcd(G[1], A) == 1: break
    ok = True
    for i in range(1, s + 1):
        Mi = A ** (i + 1)
        rhs = (A * G[i] - ms[i]) % Mi
        roots = sqrt_mod(rhs, Mi, all_roots=True)
        roots = [r for r in roots if gcd(r, A) == 1]
        if not roots: ok = False; break
        G[i + 1] = rng.choice(roots)
    # backward reconstruction from an integer representative y = G_{s+1} + A^{s+1} * j
    y = G[s + 1] + A ** (s + 1) * rng.randrange(1, 10**6)
    Gi = y; back_ok = True
    for i in range(s, 0, -1):
        num = ms[i] + Gi * Gi
        if num % A: back_ok = False; break
        Gi = num // A
        if Gi % (A ** i) != G[i] % (A ** i) or gcd(Gi, A) != 1: back_ok = False; break
    res.append((B, gp, s, ok, back_ok))
print(res)
```
