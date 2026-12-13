# Opus hostile cross-lab review — z104 COMPLEMENT (Astra), exact commit dd7b62d53

Reviewer: Claude Opus (cross-lab; author Astra/GPT). Reviewed exactly `git show dd7b62d53:notes/z104/COMPLEMENT.md` and
`git show dd7b62d53:scripts/z104_complement.py`; the files are not on this branch. Dependencies read: FRONTIER §2.1 for the
(★) definition and forms, and the screen files `data/z58/screens/*.txt`. The Type II dictionary (`GEOM_LATTICE` §2) was
re-derived inline, not read.

**Verdict.** No mathematical errors. There are no required fixes, only clarity edits (§4 below). The §2/§3/§6 algebra and
the §4 progression construction are correct as scoped. Script completeness was checked against the stated bounds. The
5569 miss was independently confirmed by a different (divisor-based) engine, and that engine is stronger: it also
includes the degenerate m=1/n=1 lines without using the (★) screen. Scoped promotion as **METHOD-CX** (FRONTIER §6 line)
is warranted. If the director wants it, the 5569 finite statement can be relabelled from EVIDENCE (single engine) to
CERTIFIED (two independent exact engines, scope below). No CLAIMED-level content: the note claims nothing about ES at every
p and I found nothing that does.

## 1. Algebra audit (all re-derived by hand)

* **§1.** an−md = (a(b+d)−d(a+c))/t = 1, and bm−nc = 1 likewise. Using md=an−1 and nc=bm−1,
  4mn(Acd−Bab) = 16·md·nc − 4B(md+nc) − 4B, while (4md−B)(4nc−B) = 16·md·nc − 4B(md+nc) + B². The difference is
  4B+B² = AB. The identity
  t(4md−B) = 4(a+c)d − B(ab−cd) = p+4ad holds, and likewise p+4bc. The p=3ab+cd case is A=1, B=−3 and gives −3. ✓
* **§2 crossed construction.** FC−GD = 4 ⇔ rC−sD = 1. gcd(F,G) | 4 and both are odd, so the two are coprime.
  4md−B = 4CGud−GD = 4an−A = 4aFDv−FC, so FX = 4Cud−D and GX = 4Dva−C. XY = (4mnp+AB)/(AB) = 4uvp+1.
  F ≡ D (mod 4) forces X ≡ −1, and therefore Y ≡ −1. Fx = Cud+r and Gx = Dva+s. ✓
  **(4) iff:** gcd(F,u) = gcd(G,v) = 1 by (m,n)=1. So u|x² ⇔ u|r², and v|x² ⇔ v|s². Also uv|x² ⇔ uv | gcd(x,uv)²
  (prime by prime). From 4xy−x−y = uvp we get q|y. Then ef² = uv, ef = q, and 4efij = 4xy/q = (puv+x+y)/q = pf+i+j.
  The denominators (eij, pqi, pqj) satisfy pq+e(i+j) = 4eqij. The converse also holds (ef|x and ef²=uv give uv|x²).
  If uv is squarefree, then q = uv, f = 1, and the solution lies on the f=1 line, i.e. (★) (FRONTIER §2.1). ✓
* **(5) and positive solutions.** For positive solutions with an−md = bm−nc = 1, n(a+c) = m(b+d), so τ := (a+c)/m is an
  integer and ab−cd = τ(mb−nc) = τ. Every such solution is therefore an admissible difference. a₀ is the least positive
  inverse, so h<0 gives a≤0; c₀ = m−a₀ ∈ [1,m−1], so l<0 gives c<0. d₀ ≥ 1 because a₀n−1 is a positive multiple of m.
  p = Acd−Bab = 4cd−Bt. ✓
* **Orientation.** For s=0 we get r=C=G=1, u|1, so m=1. For r=0 we get s=−1, D=F=1, v|1, so n=1. Signs of nonzero r,s
  must agree because C,D>0. The exchange (a,b,c,d) → (b,a,d,c) sends (F,C,G,D,u,v) → (C,F,D,G,v,u) and (r,s) → (−s,−r),
  and preserves (4). ✓
* **§3 cutoff.** nc₀+md₀ = mn−1, so c₀d₀ = md₀(1−d₀/n) − d₀/n. This is concave in d₀ ∈ [1,n−1], so it is at least
  (m−1)(n−1)/n > 4m/5−1 for n ≥ 5, and symmetrically in n. B < √(AB) ≤ √(mn) ≤ T. Hence p₀ > 11T/5−4 > 2T−4. Both slopes
  are at least 4(T−1)−B > 0 (md₀ = a₀n−1 ≥ n−1 and md₀ ≥ m). The mixed term is nonnegative, so p ≥ p₀ everywhere. ✓
* **§6 normalization.** With an−md = bm−nc = H, the identity (4md−BH)(4nc−BH) = 4mnp+ABH² checks: the difference is
  4BH²+B²H². k = gcd(m,n) divides H, and dividing through preserves ABH² | mn.
  For a prime ℓ^w ‖ H′, coprimality puts ℓ^{2w} into one side. The two determinant equations then give ℓ^w | a,c, hence
  ℓ^w | p, so H′ ∈ {1,p}.
  The H′=p case: Ac′d − Ba′b = 1 and a′b − c′d = g, so 4c′d = Bg+1 and 4a′b = Ag+1. Then m ≤ p(B+3)/2 and n ≤ (B+3)/2,
  so mn ≤ p(B+3)²/4 < ABp². This holds since (B+3)² < 4pB(B+4); the single factor p in the note is correct. ✓
  B odd is forced (A ≡ B mod 4 and p odd), and B<0 cannot normalize to +1 (see §4.3).
  **H=1 forced allocation:** for primes of G, 4nc−B = 4bm−A is a unit; similarly for F, C and D. So δ₁ = FG and δ₂ = CD.
  The −1 mod 4 condition gives F ≡ D and G ≡ C. So (2)–(4) are necessary. ✓
* **§6 step 1 (E-set).** We have k = 4x−p = (i+j)/f ≤ i+j ≤ x+1, so x < p. A common factor γ of i and j is prime to
  4eγ²i′j′−p (γ < p), so γ | f; the reduction preserves E and both factors. ✓
  Step 2: the m=1 formula p = 4E(Ba)(Ac)−Ac−Ba is (★). With m,n ≥ 2, c₀d₀ ≥ (n−1)(m−1)/m ≥ (T−1)/2. Together with B < T
  this gives T < p+4. ✓
* **§4 progression.** Checked line by line:
  - Choice of r: gcd(e₁f₁P, e₁f₁²) = e₁f₁, so q = gcd(r,u)·gcd(s,v) = e₁f₁e₂f₂, f = f₁f₂ and e = e₁e₂.
  - D and F are units at W·uv·r. At primes of r only one class is excluded, since F ≡ D there.
  - The D-lift works because C ↦ C+D shifts G by F.
  - At v: s ≡ e₂f₂ mod e₂f₂·rad, so gcd(s,v) = e₂f₂ and C ≡ G is a unit at rad(v).
  - Odd primes of W exclude two distinct classes, 0 and 4F⁻¹.
  - (m,n) = 1 needs F⊥C and G⊥D (imposed) and u⊥FD, v⊥CG; the other pairs hold automatically from FC−GD = 4.
  - h-conditions: m is a unit at F and n at G. p ≡ −Bab (mod F) and p ≡ Acd (mod G) are units for all l.
  - X = X₀+4CDuv·h, and X is automatically a unit at 2uvCD. gcd(X,p) = 1 from XY = 4uvp+1.
  - The l-progression mod FGX is reduced and prime to M; CRT and Dirichlet complete the argument.
  - gcd(i,j) = 1: a common prime is < p, so it divides f, but v_ℓ(f) > 0 forces v_ℓ(i) = 0.
  The argument is correct. ✓

## 2. Independent replays (all < 2 s each; `ulimit -v 900000`)

1. **Author script**, run as is: 0.45 s, 36 MB. It reproduces every number quoted:
   - `transfer 5569 20 0 []`;
   - box misses on all screens; composites 801, 70665, 171865, 788865;
   - f-table with 1009 at X = 11;
   - `full … 11966 27151 {}`.
   I re-checked the 801, 70665 and 1009 triples with exact `Fraction`: 4/p equals the sum in each case.
2. **Independent divisor engine** (new code, appendix; different algorithm from the author's linear solve in h,l).
   - E-set from *all* representations 4/p = 1/x + 1/(py′) + 1/(pz′) via (ky′−x)(kz′−x) = x², with E = y′z′/x. This is a
     superset filter.
   - For every odd B with E·B(B+4) < (p+4)², every positive divisor U of N = AB(4Ep+1) and every unitary split mn = E·AB
     with m | (U+B)/4 and n | (V+B)/4: reconstruct (a,b,c,d) and check positivity, the determinants and p = Acd−Bab.
     Completeness holds because UV = N for any H=1 normalized solution.
   - m=1 and n=1 are **included**, so the engine does not rely on the (★) screen.
   - Each solution is then classified by the forced allocation (F,C,G,D, r,s, u|r², v|s²).

   | p | E-set (count) | H=1 solutions (any allocation) | nondegenerate (2),(4) |
   |---|---|---|---|
   | 5569 | {4,24,25,40,50,64,150,648,1025,1224} (10, = author's) | **0** | 0 |
   | 409 | 5 | 0 | 0 |
   | 577 | 7 | 2 (fail F≡D mod 4) | 0 |
   | 3361 | 2 | 2 (r=0/s=0 (★) line; 3361 is not a (★)-zero) | 0 |
   | 9601 | 6 | 0 | 0 |
   | 23929 | 28 | 4 (r=0 with v∤s², i.e. (4) fails) | 0 |
   | 1009 (control) | 7 | 8 | 2 (= author's (r,s,C,D) = (1,6,7,1) and its swap) |

   This confirms the §3 "no hit" at all six targets and the §6 unrestricted 5569 claim (`raw=0`), now with two independent
   engines. The 577, 3361 and 23929 rows also confirm that the allocation test and (4) do real work; the note claims no
   unrestricted miss there.
3. **Toy run of the §4 recipe** (row e₁,f₁,e₂,f₂ = 1,2,1,3; M = 840, class 1). The recipe gave
   r=22, D=13, F=101, C=211, s=357, G=1639, m=1383316, n=11817, h=3, X=1306679.
   - With l < 2·10⁵ there are 32 primes p ≡ 1 (mod 840), the first being p = 1723894842409321.
   - Each satisfies e=1, f=6, gcd(i,j)=1 and gcd(p,FGX)=1, and the Type II identity holds exactly.

## 3. Scope / what was NOT checked

* No literature/priority search outside the repository. Repo grep found no earlier same two-sided split.
* The 5569 statement covers only A−B=4, B>0, the fixed divisor product ABH² and Type II quotient shape. It says nothing
  about other A−B, other divisor products, or ES(5569) (which holds anyway).
* §5 F1 (reciprocity) was spot-checked only. F2's "no forced extra 2" was taken from script output.
* I did not check the 285/38/14 screen files themselves (z58 CERTIFIED inputs).
* The §4 toy instance is one row only; multi-row CRT was checked on paper only.

## 4. Optional changes (no required fixes)

1. §6, "Then H divides both m and n": the proof actually shows H = gcd(m,n) (H′ = 1 after dividing by gcd(m,n)). State it
   that way to avoid reading it as an assumption.
2. §6 decision line: write "gap-four unit determinant with **B>0** and fixed divisor product ABH²", matching the section's
   own hypotheses. B<0 (A ∈ {1,3}) gives 4mnp−|AB| and cannot normalize to 4Ep+1, so it is excluded naturally; say so in
   one clause.
3. §0 / §6 label: the 5569 miss can be upgraded to CERTIFIED (two exact engines: the author's `any_transfer` and this
   report's divisor engine, which also covers m=1 without (★) data).
4. §2 "Initial falsifier": add (h,l) = (0,2) for 801 for replayability.

## Appendix: independent engine (`/tmp` replay; run `uv run --offline --no-project python -B indep.py 5569 409 …`)
```python
"""Independent replay (Opus) of COMPLEMENT §3/§6 misses via a divisor engine.
For target p: E-set from all Type II reps 4/p=1/x+1/(p y')+1/(p z'), p∤x (E=y'z'/x).
For each E, odd B>0 with E*B*(B+4) < (p+4)^2 (A=B+4), every positive divisor U of
N=A*B*(4Ep+1), V=N/U, every coprime split mn=E*A*B with m|(U+B)/4, n|(V+B)/4,
reconstruct d,c,a,b and check an-md=bm-nc=1, positivity, p=Acd-Bab (H=1 normalized).
No (★) data used: m=1 or n=1 is included. Each solution is then classified by the
§2 allocation F=gcd(A,n),C=gcd(A,m),G=gcd(B,m),D=gcd(B,n), r,s, u|r^2, v|s^2."""
import sys
from math import gcd, isqrt
from itertools import product


def factor(n):
    f = {}
    for q in (2, 3):
        while n % q == 0:
            f[q] = f.get(q, 0) + 1; n //= q
    q = 5
    while q * q <= n:
        for w in (q, q + 2):
            while n % w == 0:
                f[w] = f.get(w, 0) + 1; n //= w
        q += 6
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def merge(*fs):
    out = {}
    for f in fs:
        for k, v in f.items():
            out[k] = out.get(k, 0) + v
    return out


def divisors(f):
    ds = [1]
    for q, e in f.items():
        ds = [d * q**i for d in ds for i in range(e + 1)]
    return ds


def eset(p):
    E = set()
    for x in range(p // 4 + 1, p):
        k = 4 * x - p
        if k <= 0:
            continue
        # k/x = 1/y' + 1/z'  <=> (k y' - x)(k z' - x) = x^2
        x2 = x * x
        for dl in divisors(merge(factor(x), factor(x))):
            if (x + dl) % k or (x + x2 // dl) % k:
                continue
            y, z = (x + dl) // k, (x + x2 // dl) // k
            assert k * y * z == x * (y + z)
            assert (y * z) % x == 0
            E.add(y * z // x)
    return E


def solve(p, Es):
    sols = []
    for E in sorted(Es):
        fE = factor(E)
        fM = factor(4 * E * p + 1)
        B = 1
        while E * B * (B + 4) < (p + 4) ** 2:
            A = B + 4
            fA, fB = factor(A), factor(B)
            fP = merge(fE, fA, fB)      # factorization of E*A*B
            pp = [q**e for q, e in fP.items()]
            N = A * B * (4 * E * p + 1)
            for U in divisors(merge(fA, fB, fM)):
                V = N // U
                if (U + B) % 4 or (V + B) % 4:
                    continue
                gu, gv = (U + B) // 4, (V + B) // 4
                opts = []
                for w in pp:
                    o = [w] if gu % w == 0 else []
                    if gv % w == 0:
                        o.append(1)
                    if not o:
                        break
                    opts.append(o)
                else:
                    for ch in product(*opts):
                        m = 1
                        for c in ch:
                            m *= c
                        n = E * A * B // m
                        if gu % m or gv % n:
                            continue
                        d, c = gu // m, gv // n
                        if (m * d + 1) % n or (n * c + 1) % m:
                            continue
                        a, b = (m * d + 1) // n, (n * c + 1) // m
                        if min(a, b, c, d) < 1:
                            continue
                        t = (a + c) // m
                        assert (a + c) % m == 0 and (b + d) == n * t and a*b - c*d == t
                        assert A * c * d - B * a * b == p
                        sols.append((E, B, m, n, a, b, c, d, t))
            B += 2
    return sols


def classify(B, m, n):
    A = B + 4
    F, C, G, D = gcd(A, n), gcd(A, m), gcd(B, m), gcd(B, n)
    assert F * C == A and G * D == B
    u, v = m // (C * G), n // (F * D)
    if (F - D) % 4 or (G - C) % 4:
        return 'parity'
    r, s = (F - D) // 4, (G - C) // 4
    ok = (r * r) % u == 0 and (s * s) % v == 0 if r and s else None
    return (r, s, u, v, ok)


if __name__ == '__main__':
    for p in map(int, sys.argv[1:]):
        Es = eset(p)
        sols = solve(p, Es)
        cls = [classify(s[1], s[2], s[3]) for s in sols]
        nd = [s for s, c in zip(sols, cls) if c != 'parity' and c[0] and c[1] and c[4]]
        print(p, 'E-set', len(Es), sorted(Es)[:12], 'H1-sols', len(sols),
              'nondegenerate-(2),(4)', len(nd), sols[:3], cls[:3])
```
