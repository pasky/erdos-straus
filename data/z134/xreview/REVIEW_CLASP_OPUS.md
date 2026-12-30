# Hostile cross-lab review: z134 CLASP (Opus, reviewing Astra)

Target: `notes/z134/CLASP.md` and `scripts/z134_clasp.py` at `5ec693cb8` (diff `2585d112f..5ec693cb8`: these two files only).
Reviewer: Claude Opus (side agent z134-rclasp). Scope: whole note, form and substance.

**Verdict: ACCEPT-WITH-FIXES** (all fixes minor or presentational; no mathematical error found).
**Triage:** BARRIER-SCOPED agreed. STATUS delta none agreed. No CLAIMED proof/disproof of ES; nothing here bears on ES at any fixed p.

## 1. What was checked, and how

| part | method | result |
|---|---|---|
| §1 ET coordinates, (1), `ef=4da²+1`, `bf=pa+c`, sizes, lcm | by hand (II pairwise coprimality re-derived from scratch; I as in TRYHARD §2) | correct |
| §1 coincidence list (2), mod-4 elimination, (3) | by hand, each congruence re-derived | correct |
| §2.1 Type II counts | by hand, every case | correct, worst `X^(.991+o(1))` |
| §2.2 c, b (C≥X^.01), d cases incl. `4hvd₀a²=ht+vr+rtQ`, `min(r,t)` bound, `1−25/24` | by hand | correct |
| §2.3 (4), (5), `j≠0` (sum of squares), both resultant divisibilities, sign of r,t, all exponents (.607, .399, .374) | by hand | correct |
| §2.4 lcm case (.94, .10, .061, .038) | by hand | correct |
| §2.5 NF1 moduli: II/I residues, nonvanishing (parity; mod primes of h, needs h>1), large-modulus identity `rtQ+v(hc−va)r+(hc+va)t=vza²`, exponents (.561, .99, −.08) | by hand, identity expanded fully | correct |
| §3 signs, "no divisor ≡−1 (4hv)", odd d<hv−1, Y^1.996 bound | by hand | correct |
| §3.1 debt-three lift, II debt-two exclusion (all three cases incl. endpoint products 40,63,64), I offsets `C=−1,n,−n²` and positivity of i | by hand | correct |
| §4 admissibility: local choices, p=1 locally, P-adic ★ planting, bilinear irreducibility (`AD−BC=uL₁L₂w≠0`), nonproportionality, deletion orders | by hand | correct (CONDITIONAL label right) |
| §5 replay of the author's engine | ran `scripts/z134_clasp.py` from the commit in `mktemp -d`, `ulimit -v 850000`, 4.4 s, 36 MB | output identical to note |
| §5 independent replay | reviewer-written engine (Appendix), different algorithms where feasible, 1 process, ≤3.5 s/part, ≤37 MB | all zero-hit, see §3 |

Quantifiers. The Theorem is correctly ordered: per dyad one exceptional set `E_X`, `|E_X|≪X^(.992+o(1))` (note states the looser `.998`), and for p∉E_X **simultaneously** all shifts `hv≤X^.001` and all solutions. Q coprime to `hpv` is justified (Q|hp+v, (h,v)=1, v<p). §3's statement is an unconditional **upper** bound on bad pairs only (correctly said), §4 obtains infinitely many trap primes only from the assumed supply minus the almost-all deletion (supply exponent `2−η>1.996`), and §5 is a pure fixed-p exact computation independent of the asymptotics. No place converts an almost-all statement into a fixed-p one.

## 2. Line-by-line notes (substance)

* §1 coprimality. The note asserts a,b,c pairwise coprime "in the usual ET coordinates". For II I re-derived it (x=αβg, y=pgcα, z=pgcβ with (α,β)=1, c|α+β); TRYHARD §2 states it for both types. Needed in §1 only to turn `ha=vc` into `(a,c)=(v,h)`. Fine; a pointer to TRYHARD §2 at that sentence would help.
* §2.2 Q|b uses `Q>X^(5/12)` but only `Q≥X^.01` is needed there; harmless.
* §2.3: the case split "min(|r|,|t|)≤X^.4" correctly sums over both r and t up to X^.4; r>0 always (|ve−h|<Q argument); t can be negative only when `W>Q`, and then `|t|<W/Q≪X^.19`, which is exactly why the second case has both positive. Verified.
* §2.3 bound on j: the term `h²vK/Q²` is dominated by `D X^.023 max(E,K)/Q²` since h²v≤X^.002; the `8dhgs/Q` absorption is right. `X^(.023+2−.399−1.25)=X^.374` checked.
* §2.5 II, `u=b`, C≥X^.01: nonvanishing "modulo any prime dividing h" requires h>1 — supplied by the standing `h>v≥1`. Say so.
* §2.5 sentence "Then (3) already holds on N for that solution" reads as an unconditional implication; it means "outside the enlarged exceptional set, (2) holds, hence (3)". Fix wording (F2).
* §3.1: correct. One notational clash: `D=6(m+9)/20` vs the §2 dyadic scale D; also W (scale of w in §2.5 vs `W=v²+4dg²` in §2.3) and B (scale vs §4 cutoff B, `B′`). Cosmetic.
* §4 hypothesis. Stated as a bivariate Bateman–Horn-type lower bound for a fixed admissible list; not known (correctly labelled). Admissibility verified, including at P and at primes >B (degree in each variable < ℓ, leading coefficients only involve primes ≤B and P). The weaker form `≫Y^(2−η)`, `η<.004`, suffices (the proved deletion actually allows `η<.016`).
* §4/§5 mismatch (F1). §4's proof of "no NF1 through J" uses `p≡1 mod 4ab`, arranged in §4 via `lcm(1..4J)`. §5 instantiates §4 with J=5 but its p has `p≡9 mod 16`, so `p≢1 mod 4ab` for `ab=4`. The conclusion still holds: for Z | pc+a with ac=4, Type II Z≡−1 (16) gives `(p/Z)=(−4/Z)=−1`; Type I Z≡−p≡7 (16) gives `(p/Z)=(−ac/Z)=(−1/Z)=−1`; so Z would be a negative divisor of an inactive shift. For ac∈{1,2,3,5} p≡1 mod 840 suffices. The script does not test NF1 on inactive shifts directly (it relies on inactivity + this sign fact), so §5 should state this one-line argument.
* §5 engine reductions (hand-checked): least slot `abd`/`acd` in `(p/4,2p/3]`; T|x² tests are necessary conditions; q|c in II forces `e≤p/q`; q|b in I forces `a≡5c (q)`; s=0 forces the impossible NF1 coincidence; the slot decomposition (least slot, II c, I b) covers every denominator; NF1 moduli tests `q|100dc²+1`, `q|20du²−1` are necessary conditions symmetric in the leg; the filtered-pair generator is complete (u≤√U or d≤√U split, q≡3 mod 4 square root). Debt enumeration `u=Ay`, `A|x/F`, `(y,x/(FA))=1` is exactly the set of debt-y roots.

## 3. Independent replay (reviewer engine, Appendix; sha256 `aa79aa83…`)

All at p=1354779721, both q∈{33391,33811}, each part one process, `ulimit -v 1000000`, `timeout ≤600` (actual ≤3.5 s, ≤37 MB). Scratch `mktemp -d /tmp/clasp_xr.XXXX`.

* **A.** Deterministic Miller–Rabin for p,Q,m; `5p+1=6Qm`, p≡1 (840), Q,m≡11 (20), ★ identity; active primitive shifts with ab≤5 by full factorisation and a separate Jacobi routine: exactly `[(5,1)]`; χ(2)=χ(3)=1, χ(Q)=χ(m)=−1; p≡9 (16).
* **C (stronger than the note's least-slot test).** Every x≡0 (q) in `(p/4,3p/4]` (20286 resp. 20034 values): Egyptian-fraction criterion "k/(px)=1/y+1/z ⇔ ∃ coprime d₁,d₂, d₁d₂|px, k|d₁+d₂" (gcd(k,px)=1). **0 hits**: no solution of either type has *any* denominator ≤3p/4 divisible by q. Positive control: the ★ least denominator `12·5103·5531` is detected.
* **D (stronger than the II q|c test).** Every e≡3 (4), e≤p/q: no solution with denominator `(p+e)/4` and q in another denominator (test `qe|d₁+d₂`). **0 hits** over 10143/10017 values. Positive control: 76 Type II e<4000 detected unconditionally.
* **E (I, q|b).** Different loop order ((c,d) outer with a in progression for s>0; (a,d) outer with c in progression for s<0); s=0 via divisors of 5p+1. **0 hits**; iteration counts 2451322/2416811 coincide exactly with the author's, confirming the same enumeration set.
* **F (NF1 moduli).** Rewritten generator with a lookup table of square roots mod q; checks the actual divisibility of both moduli `4acd−p`,`4bcd−p` (I) and `4ucd−1` (II). **0 hits** (I: 3.6M/4.1M, II: 2.1M/2.0M iterations).
* **G (debts).** For every F|x and both T∈{1,p}, the full root set of `T+4Fu²≡0 (k)` by brute force over u mod k; then every `u=Ay`, A|x/F, y≤3. Only debt-3 hit: one Type II lift per orientation; no debt ≤2 of either type. Confirms "both minima three".

**Not checked:** the asymptotic counts numerically (hand only); any trap-supply (the Schinzel input); an independent derivation of the ET parametrisation for Type I (taken from TRYHARD/ET); E/F positive controls on a planted instance (none constructed); SKEW §§7–9 themselves (only their use here).

## 4. Form, labels, scope, falsifiers

* Labels are correct: §§1–3 PROVED (rel. ET, QR, divisor bound); §3.1 also uses SKEW §8's convention (credited); §4 CONDITIONAL; §5 EVIDENCE. With §3 above, §5 can become **CERTIFIED** ("author engine + independent reviewer engine, REVIEW_CLASP_OPUS §3; reductions hand-checked").
* Scope is honest: exceptional set may contain a prescribed prime; not a deletion on SKEW's fixed gap; the Gap paragraph states exactly why nothing follows at a hypothetical counterexample (no paid denominators to count). Good.
* §0 Result sentence "on balanced inverse-five residuals one can exclude even the last large Type I slot of SKEW §9 with a power saving over pairs Q,m" is correct but should say inline that this is an unconditional *upper bound* `O(Y^1.996)` on bad pairs `Q,m∈(Y,1.1Y]` with no lower bound for the pair family (that needs §4's hypothesis), so it does not close SKEW §9's (14) on SKEW's one-parameter locus.
* Falsifier screens F1–F4: adequate. F2's "the separately planted ★ need not have an even coefficient after dividing out four" is opaque; rewrite or drop.
* "Exit tested" paragraph is hard to parse; one plain sentence of what is ruled out would do.
* Exponent: §0/Theorem `X^.998` is loose vs proved `X^(.992+o(1))`; fine but say "≤".

## 5. Required fixes (by location)

* **F1 (§5, also §4 last paragraph).** Add the sign argument for `ab=4` at p≡9 (16) (or state §5 relies on χ(2)=χ(3)=χ(5)=1 and Z≡3 (4) rather than on p≡1 mod 4ab).
* **F2 (§2.5 first paragraph).** Replace "Then (3) already holds on N for that solution" by "Then outside the enlarged exceptional set the solution has a coincidence (2), hence (3)." Mention h>1 where nonvanishing mod primes of h is used.
* **F3 (§0 Result).** Add "(unconditional upper bound on bad pairs; no lower bound on the pair family; not on SKEW's fixed-gap locus)" to the SKEW §9 sentence.
* **F4 (§0 Label/Review).** Record this review; relabel §5 CERTIFIED with the coverage above, or keep EVIDENCE and cite this replay.
* Optional: notation clashes (D, W, B); F2 screen wording; Exit paragraph; pointer to TRYHARD §2 for pairwise coprimality.

For the orchestrator: FRONTIER §6's SKEW/CLASP line may merge (same root cause: reuse of inverse-shift factors), noting that the remaining Type I (14) slot is excluded on two-variable pair counts but remains open on the fixed-gap locus.

## Appendix: reviewer engine (`indep.py`, run as `python -B indep.py {A,C,D,E,F,G}`)

```python
# Independent replay of CLASP §5 (reviewer-written; different algorithms where feasible).
import sys
from math import gcd, isqrt
p, Q1, M1 = 1354779721, 33391, 33811

def mr(n):
    if n < 2: return False
    for sp in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n % sp == 0: return n == sp
    d, s = n-1, 0
    while d % 2 == 0: d//=2; s+=1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        x = pow(a,d,n)
        if x in (1,n-1): continue
        for _ in range(s-1):
            x = x*x % n
            if x == n-1: break
        else: return False
    return True

def jacobi(a, n):
    a %= n; r = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3,5): r = -r
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3: r = -r
        a %= n
    return r if n == 1 else 0

LIM = 40000
spf = list(range(LIM+1))
for i in range(2, isqrt(LIM)+1):
    if spf[i] == i:
        for j in range(i*i, LIM+1, i):
            if spf[j] == j: spf[j] = i
primes = [i for i in range(2, LIM+1) if spf[i] == i]

def fac(n):
    out = {}
    if n <= LIM:
        while n > 1:
            r = spf[n]; out[r] = out.get(r,0)+1; n//=r
        return out
    for r in primes:
        if r*r > n: break
        while n % r == 0:
            out[r] = out.get(r,0)+1; n//=r
    if n > 1:
        assert n < LIM*LIM or mr(n)
        out[n] = out.get(n,0)+1
    return out

def coprime_pairs_hit(fd, mod):
    # fd: factorization dict of B. Is there coprime d1,d2 with d1*d2 | B and mod | d1+d2 ?
    # enumerate residues: each prime power goes to d1 (r^i), d2 (r^j) or neither.
    pairs = [(1,1)]
    for r, e in fd.items():
        new = []
        pw = [pow(r,i,mod) for i in range(e+1)]
        for a, b in pairs:
            new.append((a,b))
            for i in range(1,e+1):
                new.append((a*pw[i] % mod, b)); new.append((a, b*pw[i] % mod))
        pairs = new
    return any((a+b) % mod == 0 for a,b in pairs)

def part(which):
    if which == 'A':
        assert mr(p) and mr(Q1) and mr(M1)
        assert 5*p+1 == 6*Q1*M1 and p % 840 == 1 and Q1 % 20 == 11 and M1 % 20 == 11
        assert 4*12*5531*5103-12-5531 == p
        act = []
        for a in range(1,6):
            for b in range(1,6):
                if a*b <= 5 and gcd(a,b)==1:
                    f = fac(a*p+b)
                    if any(jacobi(r,p) == -1 for r in f): act.append((a,b))
        print('active', act, 'p mod 16', p % 16, 'fac 5p+1', fac(5*p+1))
        # kappa primes positive
        print('chi(2),chi(3)', jacobi(2,p), jacobi(3,p), 'chi(Q),chi(m)', jacobi(Q1,p), jacobi(M1,p))
        return
    for q, m in ((Q1,M1),(M1,Q1)):
        if which == 'C':
            # every x = q n in (p/4, 3p/4]: any solution with denominator x?
            hits = 0; cnt = 0
            for n in range(p//(4*q)+1, (3*p)//(4*q)+1):
                x = q*n; k = 4*x-p
                fd = fac(n); fd[q] = fd.get(q,0)+1; fd[p] = 1
                cnt += 1
                if coprime_pairs_hit(fd, k): hits += 1
            print(q, 'C xcount', cnt, 'hits', hits)
        if which == 'D':
            hits = 0; cnt = 0
            for e in range(3, p//q+1, 4):
                x = (p+e)//4
                if x % q == 0: continue
                fd = fac(x); fd[p] = 1
                cnt += 1
                if coprime_pairs_hit(fd, q*e): hits += 1
            print(q, 'D ecount', cnt, 'hits', hits)
        if which == 'E':
            hits = 0; it = 0
            inv5 = pow(5,-1,q)
            U = 2*p//(3*q)
            # s>0: a = 5c + s q
            for c in range(1, U+1):
                for d in range(1, U//c+1):
                    lo, hi = p//(4*c*d)+1, 2*p//(3*c*d)
                    a0 = 5*c + q
                    st = max(lo, a0)
                    st += (5*c - st) % q
                    for a in range(st, hi+1, q):
                        it += 1
                        f = 4*a*c*d - p
                        if (4*d*a*a+1) % f == 0:
                            b = c*((4*d*a*a+1)//f) - a
                            if b > 0 and b % q == 0: hits += 1
            # s<0: a = 5c - s q, 0<a<5c, 5c-a>=q
            V = 10*p//(3*q)
            for a in range(1, V+1):
                for d in range(1, V//a+1):
                    if a*d*(a+q) > 10*p//3 + 5: break
                    lo, hi = p//(4*a*d)+1, 2*p//(3*a*d)
                    st = max(lo, (a+q+4)//5)
                    st += (a*inv5 - st) % q
                    for c in range(st, hi+1, q):
                        it += 1
                        f = 4*a*c*d - p
                        if (4*d*a*a+1) % f == 0:
                            b = c*((4*d*a*a+1)//f) - a
                            if b > 0 and b % q == 0: hits += 1
            # s=0 with coprime (a,c)=(5,1): f=20d-p divides 5p+1, f=3 mod 4
            ds = [1]
            for r,e in fac(5*p+1).items(): ds = [x*r**i for x in ds for i in range(e+1)]
            s0 = [f for f in ds if f % 4 == 3 and (f+p) % 20 == 0]
            print(q, 'E iters', it, 'hits', hits, 's0 divisors', s0)
        if which == 'F':
            # NF1 moduli. Square-root table mod q.
            roots = {}
            for z in range(1, q): roots.setdefault(z*z % q, []).append(z)
            def pairs(r, U):
                R = isqrt(U)
                for u in range(1, R+1):
                    if u % q == 0: continue
                    d0 = r*pow(u*u,-1,q) % q
                    for d in range(d0 if d0 else q, U//u+1, q): yield d, u
                for d in range(1, R+1):
                    if d % q == 0: continue
                    for z in roots.get(r*pow(d,-1,q) % q, []):
                        u = z + q*max(0, -(-(R+1-z)//q))
                        while u <= U//d:
                            if u > R: yield d, u
                            u += q
            hI = hII = itI = itII = 0
            for d, c in pairs((-pow(100,-1,q)) % q, 2*p//3):
                for a in range(p//(4*c*d)+1, 2*p//(3*c*d)+1):
                    itI += 1
                    f = 4*a*c*d - p
                    if (4*d*a*a+1) % f == 0:
                        b = c*((4*d*a*a+1)//f) - a
                        if b >= a and ((4*a*c*d-p) % q == 0 or (4*b*c*d-p) % q == 0): hI += 1
            for d, u in pairs(pow(20,-1,q), p//2):
                for w in range(p//(4*u*d)+1, p//(2*u*d)+1):
                    itII += 1
                    e = 4*u*w*d - p
                    if (u+w) % e == 0:
                        c = (u+w)//e
                        if (4*u*c*d-1) % q == 0: hII += 1
            print(q, 'F itI', itI, 'hitsI', hI, 'itII', itII, 'hitsII', hII)
        if which == 'G':
            g = (m+9)//20; x = 6*q*g; k = 4*x-p
            assert 5*k == 54*q+1
            ds = [1]
            for r,e in fac(x).items(): ds = [y*r**i for y in ds for i in range(e+1)]
            best = {}
            for T in (1, p):
                for F in ds:
                    c4 = 4*F % k
                    rootset = set(u for u in range(k) if (T + c4*u*u) % k == 0)
                    for A in ds:
                        if (x//F) % A: continue
                        for y in (1,2,3):
                            if (A*y) % k in rootset and gcd(y, x//(F*A)) == 1:
                                best[(T,y)] = best.get((T,y),0)+1
            print(q, 'G debt hits (type T, debt y): count', best)
part(sys.argv[1])
```
