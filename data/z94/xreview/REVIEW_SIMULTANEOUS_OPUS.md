# Cross-lab hostile review (Opus) of z94 SIMULTANEOUS (Astra) at exact commit 8e1dcb128

Audited: `git show 8e1dcb128:notes/z94/SIMULTANEOUS.md`, `git show 8e1dcb128:scripts/z94_simultaneous.py`, and
`data/z58/screens/{star_prime_zeros,gstar_zeros,r8_zeros_1e10,composite_zeros_le8e6}.txt` at that commit. Dependencies
read at that commit: `notes/z84/GEOM_LATTICE.md` Thm 1 (II.b, II.d, shell form), `notes/z91/HEIGHT.md` §10 (Five,
Eleven, Cascade) and §11, `notes/z91/AMPLIFY.md` §5, `AMPLIFY_EXCEPTION.md` Thm 2.2, `notes/z92/ADVERSE.md` §16 (for the
novelty comparison).

**Verdict.** ACCEPT as **NULL / no STATUS delta**, with no mathematical errors found. Three small required
clarifications (R1 to R3) and some optional changes. Nothing here is, or approaches, a proof of ES; no CLAIMED.

## 1. What I verified by hand

**§1 split identities (correct).** With B=4eb, k=uv, u|b+d, v|4eb²+1:
`p+4eb² = B(b+d) − uv` gives u|p+4eb², so r is integral and `v + r = Bf`. Then `rz = Bfz − (Bb+1) = B(fz−b) − 1`, so
`Bc = rz+1` with c=fz−b>0. Next, `r(uc−bz) = (p+4eb²)c − b(Bc−1) = pc+b`, so t=uc−bz>0, and d=uf−b. The
gcd(u,B) divides p, which justifies "unit mod B unless p|B". p∤B for any actual ES solution (GEOM_LATTICE Thm 1 proof),
so excluding p|B costs nothing. **Converse:** `c ≡ −b (z)` and `4ebc ≡ 1 (z)` give z|4eb²+1. Also
`B(pc+b) = p(rz+1)+4eb² ≡ p+4eb² (r)`, and `z(v+r) = 4eb²+1+4ebc−1 = Bfz`. These give `B(uf−b) = u(v+r) − Bb = uv+p`.
All of these are correct.
**Type I witness at r:** `1/(ebf)+1/(ecf) = z/(ebc)`, and adding `1/(rebc)` gives `(rz+1)/(rebc) = 4/r`. This is correct.
For prime r we have r∤ebc (from `rz ≡ −1`). If r divided f, all three denominators would be multiples of r, which is
impossible. So the witness is Type I for prime r. For composite r it is only "a decomposition of 4/r" (see R3).

**Simultaneous exits (correct).** I checked x and w integrality (the second uses `c ≡ (4eb)⁻¹ (r)` and (r,4eb)=1).
I checked `vx·z² = (rz)² + 4e(b+c)²` and `uw·r² = (p+4eb²)(1+4epc²) = p(rz)² + 4e(rt)²`. I checked
`r(4ebt−pz) = ru` and `r(4ect−z) = 1+4epc²`. Each failure condition is a genuine Type II payment:
* z|t ⇒ `(4ebc−1)·(t/z) = pc+b`. This is Type II at (e, f=c, b, d=t/z).
* (r,z)=1 and z|p−1 ⇒ z | pc+b (via z|b+c) ⇒ rz | pc+b. This is the same case.
* z≡1 (4eb) ⇒ r≡−1 (4eb) with r | p+4eb², i.e. II.b. z≡1 (4ec) ⇒ r≡−1 (4ec) with r | 1+4epc², i.e. II.d at f=c.
* Taking j|u with j≡pz (4eb) gives `u/j ≡ −1` (u≡−pz, and pz is a unit mod 4eb): II.b. The w case is analogous: II.d.

**Size.** `4emM−1 = rz ≤ r(m+M) ≤ 2rM` gives 4em ≤ 2r+1/M. The step to `2em ≤ r` needs M≥2, or a parity argument at
M=m=1 (4e is even and 2r+1 is odd). The note leaves this implicit, but it holds. With v,x>1 the odd complementary
factor is ≥3, which gives `z ≤ (r²/e+1)/3`. **gcd reduction:** g is coprime to z (z | 4eb²+1) and to r
(rz = 4ebc−1), so g|f and g|t. Also d becomes d/g. Correct.

**§2 sign.** `(p/r) = (−e/r)` and `(−e/z) = 1`. For n = rz ≡ −1 (4e): (−1/n) = −1. For each odd ℓ|e, quadratic
reciprocity with n ≡ 3 (4) and n ≡ −1 (ℓ) gives (ℓ/n) = 1. For 2|e, n ≡ 7 (8). Hence (−e/r) = −1. Correct. The note's
phrase "by rz ≡ −1 mod ℓ" elides the reciprocity sign, but the conclusion is right.

**§3 (correct, given HEIGHT §10).** At p≡2 (11) the donor (e,b,c,r,z) = (1,4,9,11,13) has `4·4·9 = 144 = 11·13+1`,
`11 | 9p+4` and `13 | 13`. At p≡6 (11) the donor is (1,9,4,11,13). Hence p≢1 (13): if 13 | p−1, then `143 | 9p+4`
(respectively 4p+9), which is Type II at (1,9,4).
* **Row 2:** `55A = p+64 = 11u` and `55D = 324p+1 = 11w`. They are divisible by 5 because p≡1 (5) (HEIGHT Cascade).
  The relation is `D = 324A−377`, since 377·55 = 20735 = 324·64 − 1.
* **Row 6:** `55D = p+324` and `55A = 64p+1`, with `A = 64D−377`.
* **gcd(A,D) | 377 = 13·29:** 13 | A would force p ≡ −64 ≡ 1 (13), respectively p ≡ −324 ≡ 1 (13).
* **Forbidden sets.** {15,3,13,9} mod 16 and {35,7,13,17} mod 36 are the negated inverses of 1, 5, 11, 55.
* **Totals.** A ≡ 7p or 7 (16), which forces p≡1 (16) in row 2 and gives A≡7 in both rows. D ≡ 19 or 19p (36), which
  excludes p≡25 (36) in row 6.
* **Multiplicities and pair exclusions.** I hand-checked 5²=25, 5³≡17; 11²≡13; 23²≡25, 23³≡35; 25²≡13; 29²≡13; and
  31²≡25, 31³≡19, 31⁴≡13. I also hand-checked the pair products 5·23≡7, 5·25≡17, 23·25≡35, 31·11≡17 and 31·29≡35.
  The bound "at most two for A, at most four for D" is proved. Primes ≡1,7 (16) split in ℚ(√2), and primes ≡1 (9)
  (which covers 19 mod 36) split completely in ℚ(ζ₉). Correct.

## 2. Independent replay (my own engine, ≤3 s total)

The script is my own (source in the Appendix; run from a scratch tree holding the z58 panels). It uses sympy for divisors and factorisation.
Every "payment" is turned into an explicit triple and checked as `Σ1/x = 4/p` in `Fraction`.
Command: `ulimit -v 4000000; timeout 90 uv run --offline --no-project --with sympy python indep.py 3000000`.

| check | method (independent of the author's) | result |
|---|---|---|
| §1 identities, converse, exits | every prime 5≤p<700, e≤5, b<25, d<60, k≤40p, and every split k=uv. All identities asserted, plus the converse from (e,b,c,r,z,f,t) alone and the Type I witness sum. Every violated failure condition was converted to an explicit Type II triple and verified. The size bound and the gcd reduction were asserted. | 4149 splits and 6700 explicit exit triples: all pass |
| §2 slopes, r∈{3,…,19}, all e | brute force over (e, m≤r/2e, M ≤ (r(4em²+1)+1)/4em) **without** divisor enumeration or gcd reduction, checking `r | 4emM−1` and `z | m+M`. Cross-check: an unbounded box e,b,c<3r confirms every donor obeys 2em≤r and lands in the list. All slopes are nonresidues. | identical to the note: no misses at 3,5,7,11,13. Misses are {5,7,10,12} at 17 and {2,3,10,13} at 19. The r=11 donors are exactly (4,9,13,1) at 2 and (9,4,13,1) at 6 |
| §3 residue lists | DFS over the subproduct set S←S∪aS of all units, with the actual 19/7 count (≤3) tracked rather than its parity | max exceptional occurrences: 2 (mod 16) and 4 (mod 36, attained by (5,5,11,29) and (11,23,23,29)). The key sets are identical to the author's 2 + 14 lists, and the parities agree |
| controls F2–F4 | own profile filter + full divisor tests + explicit triples | star: [5212561], paid by 223 (II.b, b=4). G-star: [963481 (17519), 5212561 (223)]. R8: none. Composites: 5161, 18361, 36841 are caught (95, 335, 671); 539281 passes. All match the note |
| pressure | 3361: ≡1 (120), ≡6 (11), ≡7 (13), ≡13 (36). It passes both tests (D≡31, gcd 1) | matches the note |
| wider stress (new) | all 1344 profile primes ≤ 3·10⁶ (p≡1 (120), p≡2,6 (11)) | **252 survive both tests and p≢1 (13).** Every survivor satisfies the proved structure: A≡7 (16), D∈{19,31} (36), ≤2 resp. ≤4 exceptional prime occurrences, gcd(A,D)∈{1,29}, and the row congruences. The maxima attained are 2 and 4 |

I also ran the author's script at the commit, from a scratch tree containing the panels. It finished in 0.13 s, and
its output equals the numbers quoted in §§2–4.

## 3. Findings

**R1 (required, label precision).** §3 imports `p≡1 (5)` and `p≡2,6 (11)` from HEIGHT §10 Cascade. That section is
PROVED *relative to the negative-word decoder* (`notes/z83/ES_JUGULAR.md` §5, `DEDEKIND_ES.md` Thm 4.5) and to
reciprocity. §0 should say "PROVED (elementary, rel. GEOM_LATTICE Thm 1; §3 also rel. HEIGHT §10, hence the
negative-word decoder)". §§1–2 do not depend on HEIGHT at all, and it helps the reader to know that.

**R2 (required, honest scope of "simultaneous").** The §3 restrictions are exactly two **single-slice** Type II tests
at e=1: II.b at b=4 (resp. 9) and II.d at f=9 (resp. 4). They hold at every failing p, whatever its residue mod 11.
The donor and HEIGHT contribute only the reserved factor 55 = 5·11 of both numerators. The "linear link" D=324A−377
is elimination of p; it is used only for the gcd remark, and no argument combines the two budgets. The headline phrase
"force near-total splitting on two linked budgets" should be accompanied by the quantitative fact from my replay:
**252/1344 (≈19%) of profile primes ≤3·10⁶ pass both tests.** So the restriction thins density (heuristically like
x/(log x)^{c} with c≈1.6) but is nowhere near a contradiction. The note does say "no contradiction" (3361), so this
asks for clarification, not a downgrade.

**R3 (required, wording).**
* "r itself has a **Type I** witness" holds for prime r. For composite r, say "a decomposition of 4/r".
* "The converse also works if r>p" is ambiguous. Presumably it means that the converse derivation nowhere uses r<p;
  state that.

**Optional changes.**
* (O1) **Novelty framing.** Given rz = 4ebc−1, we have `z | b+c ⟺ z | 4eb²+1 ⟺ z | 4ec²+1`. So an "aligned donor" is
  exactly a Type II candidate at slice (e, f=c, b) whose modulus 4ebc−1 is half-paid: its r-part divides pc+b, and the
  unpaid cofactor z satisfies z|b+c. The exit z|t is the completion of that same Type II. Stating this makes clear
  that §1 is an elementary repackaging, distinct from the witness transports of AMPLIFY_EXCEPTION Thm 2.2 (moduli
  dividing p−q or pq−1) and from AMPLIFY §5. I found no prior repository statement of the identities `vx = r²+4ef²`,
  `uw = pz²+4et²`. They are elementary, though, and I did no literature search.
* (O2) The finite lists of §§2–3 are exact, exhaustive computations, now replayed by a second, independent engine.
  They could be labelled CERTIFIED (author Python + Opus brute force/DFS) instead of EVIDENCE.
* (O3) Spell out the parity step for `2em ≤ r` at M=1, and the reciprocity sign in §2.
* (O4) The script's `stress()` steps by 840, so it samples only p≡1 (mod 840): an extra mod-7 restriction. Its output
  is not quoted except for 3361, so this is harmless; a comment would help.
* (O5) The mod-36 list records only the parity of the 19 count. My DFS confirms the note's caveat: for example,
  (5,11) admits 0 or 2 copies, and (5,29) admits 1 or 3.

## 4. Per-result verdict

| result | verdict |
|---|---|
| §1 split identities, converse, exits, size bound, gcd reduction | **PROVED, verified** (hand + exhaustive small replay). Elementary; NULL triage appropriate |
| §2 sign `(p/r)=−1`; slope lists to 19 incl. the misses at 17, 19 | **PROVED** (sign) and **exact finite, independently replayed** (lists) |
| §3 p≢1 (13); A, D restrictions; ≤2 / ≤4 exceptions; row congruences | **PROVED rel. HEIGHT §10** (see R1); independently replayed |
| §3 pressure and controls | **correct as stated**; no ES failure is implied |
| §4 screens F1–F4, Assessment | consistent; no B1–B6 violation found |

Scoped promotion: none warranted beyond the note's own `Triage: NULL`, `STATUS delta: none`. At most one WAVES line.
A FRONTIER §6 line is justified only if it records the dead direction ("donor slopes at 17, 19 miss four nonresidues;
the forced budgets at negative 11 leave ≈19% of profile primes ≤3·10⁶") and merges it with existing small-prime
cascade dead ends.

## 5. Not checked
* HEIGHT §10 itself (the Cascade's p≡1 (5) and p≡2,6 (11) under failure) was taken as reviewed input
  (`data/z91/xreview/REVIEW_HEIGHT_R2_OPUS.md`).
* The negative-word decoder was not re-derived.
* No literature or priority search beyond grepping the repository.
* §1 identities were replayed only for p<700 and a bounded parameter box; the algebra is checked by hand in full.
* Slope lists were not extended beyond r=19.
* I checked no claim that the survivors are ES-soluble by other means. For 3361 that is known from the censuses; I did
  not recheck it.

## Appendix: independent replay script (verbatim, for reproducibility)

```python
"""Independent Opus replay of z94 SIMULTANEOUS (8e1dcb128). Exact integers + Fractions."""
import sys
from fractions import Fraction as Fr
from math import gcd
from sympy import isprime, divisors, factorint, primerange

def sol_ok(p, tri):
    assert all(x > 0 for x in tri)
    return sum(Fr(1, x) for x in tri) == Fr(4, p)

def typeII_from_IIb(p, e, b, A):
    assert (p + 4*e*b*b) % A == 0 and (A + 1) % (4*e*b) == 0
    f = (A + 1)//(4*e*b); s = (p + 4*e*b*b)//A; d = f*s - b
    tri = (e*b*d, p*e*b*f, p*e*d*f); assert sol_ok(p, tri); return tri

def typeII_from_IId(p, e, f, A):
    assert (1 + 4*e*f*f*p) % A == 0 and (A + 1) % (4*e*f) == 0
    b = (A + 1)//(4*e*f); A2 = (1 + 4*e*f*f*p)//A
    assert (A2 + 1) % (4*e*f) == 0
    d = (A2 + 1)//(4*e*f)
    tri = (e*b*d, p*e*b*f, p*e*d*f); assert sol_ok(p, tri); return tri

# ---- Part A: §1 identities, converse, Type I witness, exit implications ----
def partA(P=700, K=40):
    nsplit = nexit = 0
    for p in primerange(5, P):
        for e in range(1, 6):
            for b in range(1, 25):
                for d in range(1, 60):
                    k = 4*e*b*d - p
                    if k <= 0 or k > K*p: continue
                    B = 4*e*b
                    for u in divisors(k):
                        v = k//u
                        if (b+d) % u or (B*b+1) % v: continue
                        nsplit += 1
                        z = (B*b+1)//v; f = (b+d)//u; r = (p+B*b)//u
                        assert (p+B*b) % u == 0
                        assert v + r == B*f
                        c = f*z - b; assert c > 0 and B*c == r*z+1
                        assert (p*c+b) % r == 0; t = (p*c+b)//r; assert t == u*c-b*z and t > 0
                        assert d == u*f - b and B*d == p + u*v
                        # Type I witness for r (sum identity)
                        assert Fr(1, e*b*f)+Fr(1, e*c*f)+Fr(1, r*e*b*c) == Fr(4, r)
                        assert (4*e*c*c+1) % z == 0 and (1+4*e*p*c*c) % r == 0
                        x = (4*e*c*c+1)//z; w = (1+4*e*p*c*c)//r
                        assert v*x == r*r+4*e*f*f and u*w == p*z*z+4*e*t*t
                        assert u == B*t-p*z and w == 4*e*c*t-z
                        # converse from (e,b,c,r,z,f,t) alone
                        assert (4*e*b*b+1) % z == 0 and (p+4*e*b*b) % r == 0
                        v2 = (4*e*b*b+1)//z; u2 = (p+4*e*b*b)//r
                        assert (v2, u2) == (v, u) and (p+u2*v2) % B == 0 and (p+u2*v2)//B == u2*f-b
                        # exits: each claimed failure condition, if violated, yields a verified Type II
                        if t % z == 0:
                            assert sol_ok(p, (e*b*(t//z), p*e*b*c, p*e*(t//z)*c)); nexit += 1
                        if gcd(r, z) == 1 and (p-1) % z == 0:
                            assert (p*c+b) % (r*z) == 0
                            dd = (p*c+b)//(r*z); assert sol_ok(p, (e*b*dd, p*e*b*c, p*e*dd*c)); nexit += 1
                        if (z-1) % (4*e*b) == 0: typeII_from_IIb(p, e, b, r); nexit += 1
                        if (z-1) % (4*e*c) == 0: typeII_from_IId(p, e, c, r); nexit += 1
                        assert (v == 1) <= ((z-1) % (4*e*b) == 0) and (x == 1) <= ((z-1) % (4*e*c) == 0)
                        for j in divisors(u):
                            if (j - p*z) % B == 0: typeII_from_IIb(p, e, b, u//j); nexit += 1
                        for j in divisors(w):
                            if (j - z) % (4*e*c) == 0: typeII_from_IId(p, e, c, w//j); nexit += 1
                        # size: if none of v,x is 1 and z>1 then z <= (r^2/e+1)/3
                        m = min(b, c)
                        assert 2*e*m <= r
                        if z > 1 and v > 1 and x > 1:
                            assert 3*z*e <= r*r + e
                        # coprime reduction
                        g = gcd(b, c)
                        if g > 1:
                            assert f % g == 0 and t % g == 0 and gcd(g, r*z) == 1
                            assert 4*e*g*g*(b//g)*(c//g) == r*z+1
    print('A: mixed splits checked', nsplit, 'explicit exits verified', nexit)

# ---- Part B: §2 slopes, brute force over (e,m,M) without divisor/gcd reduction ----
def partB():
    for r in (3, 5, 7, 11, 13, 17, 19):
        sl = {}
        for e in range(1, r+1):
            for m in range(1, r//(2*e)+1):
                Mmax = (r*(4*e*m*m+1)+1)//(4*e*m) + 1
                for M in range(m, Mmax+1):
                    n = 4*e*m*M - 1
                    if n % r: continue
                    z = n//r
                    if (m+M) % z: continue
                    for (b, c) in ((m, M), (M, m)):
                        a = (-b*pow(c, -1, r)) % r
                        sl.setdefault(a, set()).add((b, c, z, e))
        # also: unbounded sanity — any e,b,c up to a box with r | pc+b donor must lie in bound
        for e in range(1, 3*r):
            for b in range(1, 3*r):
                for c in range(1, 3*r):
                    n = 4*e*b*c-1
                    if n % r == 0 and (b+c) % (n//r) == 0:
                        assert 2*e*min(b, c) <= r
                        assert (-b*pow(c, -1, r)) % r in sl
        qr = {i*i % r for i in range(1, r)}
        assert all(a not in qr for a in sl)  # Jacobi sign: only nonresidues
        nq = sorted(set(range(1, r)) - qr)
        print('B: r', r, 'nonres', nq, 'missed', sorted(set(nq)-set(sl)), 'hit', len(sl))
        if r == 11:
            print('   r=11 donors at 2:', sorted(sl[2]), ' at 6:', sorted(sl[6]))

# ---- Part C: §3 residue structure by DFS over subproduct sets ----
def partC(mod, h, goals):
    units = [a for a in range(1, mod) if gcd(a, mod) == 1]
    bad = {(-pow(dd, -1, mod)) % mod for dd in (1, 5, 11, 55)}
    print('C: mod', mod, 'forbidden', sorted(bad))
    from functools import lru_cache
    # state: subproduct set S (frozenset), total; occurrences enumerated as nondecreasing sequences
    res = {}
    def dfs(i, S, tot, seq):
        key = (tot, tuple(x for x in seq if x not in (1, h)))
        if tot in goals:
            res.setdefault(key, set()).add(seq.count(h))
        for j in range(i, len(units)):
            a = units[j]
            if a == 1: continue
            if a == h and seq.count(h) >= 3: continue
            S2 = S | {a*s % mod for s in S}
            if S2 & bad: continue
            if len(seq) > 12: continue
            dfs(j, frozenset(S2), tot*a % mod, seq+(a,))
    dfs(0, frozenset({1}), 1, ())
    mx = max(len(k[1]) for k in res)
    print('   max exceptional occurrences', mx)
    for k in sorted(res): print('   ', k, 'h-counts', sorted(res[k]))
    return res

# ---- Part D: controls ----
def numerators(p):
    if p % 11 == 2: return p+64, 324*p+1
    if p % 11 == 6: return 324+p, 64*p+1   # (55D, 55A) in note; here (n16?, ...) see below
    return None

def tests(p):
    """Return list of explicit verified Type II payments (or 'p=1 mod 13') at e=1 for the two forced budgets."""
    pays = []
    if p % 11 == 2: b, c = 4, 9
    else: b, c = 9, 4
    # II.b at (1,b): divisors of p+4b^2 that are -1 mod 4b; II.d at (1,c): divisors of 1+4pc^2, -1 mod 4c
    nb, nd = p+4*b*b, 1+4*p*c*c
    assert nb % 55 == 0 and nd % 55 == 0
    for A in divisors(nb):
        if (A+1) % (4*b) == 0: typeII_from_IIb(p, 1, b, A); pays.append(('IIb', b, A)); break
    for A in divisors(nd):
        if (A+1) % (4*c) == 0: typeII_from_IId(p, 1, c, A); pays.append(('IId', c, A)); break
    if p % 13 == 1:
        dd = (p*c+b)//143; assert (p*c+b) % 143 == 0
        assert sol_ok(p, (b*dd, p*b*c, p*dd*c)); pays.append(('13',))
    return pays, nb//55, nd//55, b

def structure(p):
    _, X, Y, b = tests(p)
    A, D = (X, Y) if b == 4 else (Y, X)
    fa, fd = factorint(A), factorint(D)
    exA = sum(k for q, k in fa.items() if q % 16 not in (1, 7))
    exD = sum(k for q, k in fd.items() if q % 9 != 1)
    return A % 16, D % 36, exA, exD, gcd(A, D)

def partD():
    import os
    for name in ['star_prime_zeros', 'gstar_zeros', 'r8_zeros_1e10', 'composite_zeros_le8e6']:
        ns = [int(s.split()[0]) for s in open('data/z58/screens/'+name+'.txt') if s.strip() and not s.startswith('#')]
        prof = [n for n in ns if n % 120 == 1 and n % 11 in (2, 6)]
        out = []
        for n in prof:
            if isprime(n): pays = tests(n)[0]
            else:
                b, c = (4, 9) if n % 11 == 2 else (9, 4)
                nb, nd = n+4*b*b, 1+4*n*c*c
                pays = [A for A in divisors(nb) if (A+1) % (4*b) == 0][:1] + [A for A in divisors(nd) if (A+1) % (4*c) == 0][:1] + (['13'] if n % 13 == 1 else [])
            out.append((n, isprime(n), pays))
        print('D:', name, len(ns), out)
    for p in (5212561, 963481, 3361):
        print('D: pressure', p, isprime(p), p % 120, p % 11, p % 13, p % 16, p % 36, tests(p)[0])
    # wider stress: all profile primes <= N
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 3*10**6
    surv = []; cnt = 0
    for p in primerange(7, N):
        if p % 120 != 1 or p % 11 not in (2, 6): continue
        cnt += 1
        pays = tests(p)[0]
        if not pays:
            st = structure(p)
            A16, D36, exA, exD, g = st
            assert A16 == 7 and D36 in (19, 31) and exA <= 2 and exD <= 4 and g in (1, 29)
            if p % 11 == 2: assert p % 16 == 1
            else: assert p % 36 != 25
            surv.append((p, st))
    print('D: profile primes <=', N, cnt, 'survivors', len(surv), surv[:8])
    print('   max exA', max(s[1][2] for s in surv), 'max exD', max(s[1][3] for s in surv))

if __name__ == '__main__':
    partA()
    partB()
    partC(16, 7, {7})
    partC(36, 19, {19, 31})
    partD()
```
