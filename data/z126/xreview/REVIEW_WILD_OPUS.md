# REVIEW_WILD_OPUS — independent hostile review of `notes/z126/WILD.md` at 6436b8f1d

Reviewer: Claude Opus (side agent z126-rwild). Author: Astra. This is a cross-lab review, focused on §§1–5 and on
§6 ("exact avoidance" / two-list description). The note was read via `git show 6436b8f1d:notes/z126/WILD.md`.
The lane commit contains **only** the note, with no scripts and no data (`git diff --stat c284767f2..6436b8f1d`). So
every computation below is my own replay, made in a `mktemp -d` scratch directory. The scripts are reproduced in the
appendix.

## Verdict

**ACCEPT-WITH-FIXES.** I found no mathematical error in §§1–6. Every deduction I checked holds, and so does the
exceptional slope 221. The fixes I require concern wording and notation only. Triage **METHOD-CX / BARRIER-SCOPED**
is confirmed, with **STATUS delta: none**. At most one FRONTIER §6 line is warranted, merged with the MIRROR / z121
CROSS line.

There is no CLAIMED proof or disproof of ES here. The scope is honest: this is a counterexample to one method, a
prefix-minimum descent, and not a statement about ES.

## What I checked line by line (hand-checks, with replays where noted)

**§1 and §6: the prefix description.**
* At q = 2Z with r = R and s = S = (4Z+1)/R: D = 2. At q = Z: D = 4. On transfer, v = (p+R)/(2Z) is odd and
  r ≡ s ≡ 1 (mod 4).
* Least nonresidue = Z. The Jacobi computation is (−R/Z) = −(Z/R) = −(−1/R) = −1, valid for composite R too.
* Negative labels are exactly Z^k·h with k odd.
* k = 1 classification:
  * the substitutions r = R+iZ and Rs = 1+jZ with j ≡ 4 (mod R);
  * the identity RDh = i + Rj + ijZ and the divisibility h | i−j;
  * the step h > ij, which forces i = j;
  * the two lists, and their converse.
* Consequences of the lists:
  * D = 1 is impossible, because h | R+1 and h ≡ 4 (mod R) give h = 4, which fails since R+1 ≡ 2 (mod 4);
  * D = 2 forces h = 2;
  * D = 3 forces h | 4−m, hence R ≤ 5;
  * list 2 has D ≥ i ≥ 4.
* Removal of k ≥ 3:
  * hab ≤ 6DZ^k (via 1/(ha) + 1/(hb) ≤ 5/6);
  * min pair ≤ C·Z^{2(k+1)/3};
  * the three counting cases, with D fixed modulo ha−1, hb−1 or ab respectively (Z is coprime to each);
  * total ≪ L^ε(L/Z + √L + Z). Times Z^{1−k}, this gives exponent (2−k)/3 + O(ε), i.e. −1/3 + 8ε/3 at k = 3, and
    the sum over k is geometric.
* Correct.

**§2: the reduction to Z66 Lemma 1.** I re-derived the dictionary between WILD's (4) and Z66's generators:
* E/D: (a,b,c,d) = (a′, c_Z66, b′, D);
* A: (a,b,c,d) = (C, w, a′, d′), so F = 4a′d′C − 1 = f and N = Z^{k+k₁}.

Allowing both −F and −E only enlarges the catch set, which is safe for an exclusion. The FE = 4Nc²d + 1 identity
was checked symbolically.

Level bookkeeping:
* F and E/D occur only at odd k = j. A occurs at j = k + k₁ with k − k₁ odd, so j ∈ {3} at k = 2 and j ∈ {3, 5} at
  k = 3.
* With the conditional cost Z^{1−k}:
  * k ≥ 4 gives at worst Z^{(3−k)/5 + o(k)};
  * k = 3 gives F ≈ Z^{−1/5} and E/D, A(3,3) ≈ Z^{−4/5};
  * the two residual terms are A(2,3) at Z^{1/5} and A(3,5) at Z^{0}.
* This is exactly the note's accounting.

**§3: level one.**
* A and E/D:
  * F = (Zc+a)/b ≤ 2Z+1 (using c ≤ a+b, a ≤ b);
  * F ≡ 3 (mod 4), while R ≡ S ≡ 1 (mod 4);
  * so F − R or F − S is mZ with m ≡ 2 (mod 4), m ≥ 2, giving F > 2Z+1. Correct.
* The F-generator:
  * the gcd reduction (f is coprime to γ because γ | 4acd = Zf+1);
  * the identities (5), checked symbolically;
  * adw ≪ Z;
  * the congruences (6);
  * the exclusion of Ac = Ba (forces f = 4 | R+1, impossible);
  * c ≥ Z/R, e ≪ a;
  * Z∤w via a+c ≡ c(A+B)/B ≢ 0, and (a,e) = 1.
* Exact coincidence:
  * e | A, then a | A;
  * A = 1 is impossible (R | 3);
  * for A = R: ae = R, w = 1;
  * 4e ≡ 1 (mod a), a ≡ 4 (mod e) (via Za ≡ −1 and 4Z ≡ −1 mod e), and e ≡ 1 (mod 4) (via e = 4ad − Z);
  * a = 4+te, quotient (4e−1)/a = 3, then e(4−3t) = 13, so (a,e) = (17,13) and R = 221.
* The converse family at 221: integrality mod 13 and mod 68, the identity 4acd − 1 = Zf with f = a+c, and
  a/c ≡ 221 (mod Z). Correct.
* Sparse bullets:
  * (i) Z | 4Ba²d − A, nonzero by parity;
  * (ii) a(Be − 4dwn) = Aw − ne, with an odd left factor;
  * (iii) Al − Be ≡ 0 (mod Z), the bound dw(1+|j|) ≪ X²/(ae) (using e ≪ X), and the identity
    (2Be+jZ)² − (j²+4AB)Z² = 16ABdw², checked symbolically.
  * The three cases are exhaustive.
* The norm bound: there are ≤ τ(M)² ideals of norm |M|, the units contribute O(log X) since a fundamental unit is
  ≥ the golden ratio, and the square-D case factors. Correct.

**§§4–5: the higher contacts.**
* Discards:
  * eF = N + 4a²d, bF = Nc + a and FE = 4Nc²d + 1 (all checked symbolically);
  * per-Z cost X^{k−1−η+o(1)} in each case;
  * the F-class discard.
* (8): since j = 2k−1 in both cases, F ≪ X^{k+η}, e ≪ X^{k−1+η} and a, c, d ≪ X^{1+2η}.
* (9) and K = (Ab − Ba)/Z.
* The spacing rule:
  * the divided-difference error is ≪ Δ/J^m, because spacing ≥ J gives |∏(z_i − z_j)| ≥ J^m·i!(m−i)!;
  * the Vandermonde-times-divided-difference integer determinant;
  * the O_m(1+J) point bound.
* k = 3:
  * φ‴ = 6AZ/(ad) + 6Ba/Z⁴ (sympy);
  * Δ = O(X^{−1+2η});
  * the conditions X^{−1.028} ≪ X^{−1.004} and X^{−1+η+0.24} = o(1);
  * X^{.97} values of Z per (a,d), for a total of X^{2.974+o(1)}.
* k = 2:
  * ad(1+|K|) ∈ [X^{2−2η}, X^{2+η}] and 1+|K| ≪ X^{1+3η};
  * M ∈ [X^{.65}, X^{1.004}];
  * K largest ⇒ K > 0 and ad ≍ X²/M;
  * the three error estimates, including the root-difference formula (a−φ)·4d(B(a+φ)+Kz) = Ae ≤ e/(4db);
  * the second-derivative formulas: K″ = A/(2ad) − 2Ba/z³; for d, zφ′/φ = 3−u and z²φ″/φ = 6−6u+2u², with
    discriminant < 0 and u ∈ [1−B/A, 1]; the a-formula (1+K/W)(1−(1−K²/W²)/4) was verified by sympy;
  * the K < 0 lower bound, via K²d ≤ (B/4A)(1+o(1))·ABZ;
  * the conditions Δ/J² = o(M/X²) and X^{1.12}/M² = o(1);
  * a total of X^{2+η−.03+o(1)} against the discards' X^{2−η}, so δ₀ = .0005 works.
* Correct.

**§7: brief check.**
* The II2 identity at (a,c,d) = (2, 3, (f+1)/24): checked by hand and by replay.
* Option (b): Linnik.
* Option (a):
  * the equivalence "no prime ≡ 3 (mod 4) in (p+1)/2" ⇔ "no D = 0";
  * the semilinear f(s) = 2√(e^γ/(πs))·asinh√(s−1) ≍ √ε;
  * the tail: exactly two primes ≡ 3 (mod 4) above z, for an ε·√(ε log Y) total.
* Correct. The tail bound drops the progression mod M, so ε must be ≪ (c_M)² with c_M ≈ 1/φ(M). The note says
  "small in terms of M", which is fine.

## Replays (CERTIFIED-style finite checks; engines named; not proof inputs)

| check | engine / range | result |
|---|---|---|
| (5), FE, bF, eF, bullet-3 identity, (10) derivative formulas, φ‴ | sympy 1.14 | all identically 0 / as stated |
| level-1 catch of the digit −R mod Z, all R \| 4Z+1 with R ≡ 1 (4), 5 ≤ R < Z, primes Z ≡ 3 (4), Z ≤ 40000 | `scripts/z66_ucover_levels.c` at K = 1 | R = 221: 9/9 caught, always by F with a = 17. All other R: sparse hits, every one an F-generator, never A/E/D (as §3 predicts). E.g. R = 5: 5/531; R = 13: 1/175; R = 17: 4/130 |
| 221 family formula | Python, first 47 primes Z ≡ 55 (884) | integrality, 4acd−1 = Zf, Z∤f, a/c ≡ 221 all hold |
| conditional survivor mass of the cylinder −R mod Z | Z66 engine | Z=31,R=5: 1, .710, .701 (k = 1, 2, 3). Z=71,R=5: 1, .972, .969. Z=151,R=5 (k ≤ 2): 1, .980. Level-2 losses are A-only, as §2 predicts |
| actual primes as in §7(b), Z=71,R=5,T∈{200,1000}; Z=151,R=5,T=1000; Z=131,R=25,T=600 (92–438 digits) | sympy isprime + `scripts/z78_wild_full.py` `hit`/`ref_atoms`/`verify` | least nonresidue = Z; unique minimum D = 2 at q = 2Z with v odd; the set of all trials with D < Z/R equals the two lists exactly; R = 5 shows the predicted D = 3 at q = 3Z; H_ES(p) = f (the II2 row, a=2, c=3) > T, with the two z78 engines in agreement at every period |

The Z = 131, R = 25 run sits at a level-1-caught Z, an "exceptional" Z for the digit lemma. It still has H_ES > T
because the catching II2 modulus is 4acd − 1 = 17423 > T. This is consistent with the note: the lemma excludes all
periods; a caught digit only matters once the period fits in the prefix.

A large share of the sparse non-221 hits come in pairs (R, S) with RS = 4Z+1 and S = R+4, i.e.
Z = (R²+4R−1)/4. This is a family in which R grows like 2√Z, so it is not a fixed-slope family. It confirms that
the order "R fixed first, then Z → ∞" in §1 is essential and correctly stated.

## Plausible failure points stressed; none broke

* Could a non-coincidence F-family be polynomial in Z for some fixed R ≠ 221? That would give ≫ X/log X such Z,
  contradicting bullets (i)–(iii). The census agrees: there is no fixed R ≠ 221 with a positive hit rate.
* Whether A/E/D at level 1 can hit: the parity argument is airtight, and no hit was observed.
* Uniformity of the ET sextuple bounds across levels: this is inherited from Z66 Theorem T, η(n) = O(1/log log n).
  It is a relative dependency and correctly labelled.
* Whether the k = 2 dyadic decomposition really covers K < 0: it does. K < 0 forces |K| ≪ X^{2η}, so K is never the
  largest variable, and the d- and a-cases handle it through u ≥ 1−B/A and K² ≪ X/d.
* Whether the "period" of z78 equals the ET class modulus, so that p ≡ π mod lcm(1..T) settles every period ≤ T:
  yes for all seven rows, which I checked against the z78 table.

## Required fixes (form; none changes a result)

1. **§3, A/E/D paragraph.** Replace "The multiple of Z added to either is 2 modulo 4" with an explicit statement:
   F = R + mZ or S + mZ with m ≡ 2 (mod 4), and m ≥ 2 by positivity, so F ≥ 2Z + 5.
2. **Notation collisions** (at minimum in §§2–5):
   * "F-generator" / "E/D" versus F = 4acd−1, E = 4bcd−1 and the MIRROR determinant D;
   * j as the exponent of N versus j in bullet (iii) (Al − Be = jZ) and versus §6 (Rs = 1+jZ);
   * M as the norm constant in §3, the dyadic scale in §5 and the modulus in §7;
   * f as the F cofactor, the §7 prime, and f ∈ ℚ(P) in §8;
   * l as a variable in (5) versus primes in §7.

   Rename the local ones, e.g. j → t in bullet (iii), and the norm constant M → m₀.
3. **§4, the spacing rule.** State it with explicit small constants rather than o(·): Δ ≤ c_m λ J^m and
   λH^{m(m+1)/2} ≤ c_m. **§5, k = 3:** take λ := X/(ad) for each fixed (a,d), and say that the displayed
   X^{−1−4η}, X^{−1+η} are the worst cases over pairs. As written it reads as if λ were not single-valued.
4. **§2, digit lemma.** Say that o_R(1) means "as Z → ∞ through non-exceptional Z in (2)". Name the exceptional set
   as level-1 hits (≪ X^{.98+o(1)}) ∪ Markov exceptions of (7) (≪ X^{1−δ₀/2}), with δ = δ₀/2 = .00025 in §1.
5. **§0.**
   * Review: update to the cross-lab review(s) once filed. The line stays "cross-review owed" until a second
     review exists, if this is ever promoted beyond FRONTIER §6.
   * The Label's "§7 uses Linnik for the size option OR Bombieri–Vinogradov…": write "(b) uses Linnik; (a) uses
     Bombieri–Vinogradov, Mertens, the semilinear and upper-bound sieves" to remove the ambiguity.
6. **Replayability (recommended).** The note uses no computation as input, which is correct. A two-line pointer to
   a check of the 221 family and of a constructed prefix would still help future readers. The appendix below can be
   lifted into `scripts/` if the orchestrator wants it.

## Coverage and what was NOT checked

* Fully hand-checked: §§1–6. In §7, the II2 identity, option (b) and the option (a) structure were checked. The
  sieve constants were checked only at the level of exponents and ε-powers, not against a written semilinear sieve
  theorem with BV error terms.
* §8 (CONDITIONAL on quantitative HL) was read once only: the setup, the valuation bookkeeping and the
  (p+1)/2, (p+4)/5, (4p+1)/5 primality claims. The polynomial-output reduction, the exceptional affine A analysis
  and (13) were **not** verified line by line. The P^{1/2+o(1)} estimate and the norm-bound reuse are unchecked.
* Not re-verified: Z66 Lemma 1 itself, and the reading of ET §3 as counting all ℕ-points with uniform η. Both are
  taken as cited dependencies, consistent with the note's label.
* Numerics are finite and sanity-only:
  * levels ≤ 3 at Z ≤ 71 only;
  * no prefix with T ≥ Z², so the k ≥ 3 trials and the Z-adic refinement of g were never exercised numerically;
  * no option-(a) prime (sieve) was constructed;
  * the census is Z ≤ 40000.
* No priority search beyond the note's own pointers (z111 MIRROR/BLIND, z121 CROSS, Z66, z86 WILD).

## Appendix: replay scripts

Run in `S=$(mktemp -d)`, after `cc -O2 -o $S/zlev scripts/z66_ucover_levels.c`. All runs used
`ulimit -v ≤ 3000000`, `timeout ≤ 85`, a single process, and `uv run --offline --no-project --with sympy python …`.

### ident.py
```python
from sympy import *
a,b,c,d,N,Z,e,w,A,B,K,z,j,l = symbols('a b c d N Z e w A B K z j l', positive=True)
# (4): a+b=ce, 4abd=N+e ; F=4acd-1, E=4bcd-1
bb = c*e - a
NN = 4*a*bb*d - e
F = 4*a*c*d-1; E = 4*bb*c*d-1
print("FE-4Nc^2d-1:", expand(F*E - 4*NN*c**2*d - 1))
print("bF-(Nc+a):", expand(bb*F - (NN*c + a)))
print("eF-(N+4a^2d):", expand(e*F - (NN + 4*a**2*d)))
# (5): 4acdw = Z(a+c)+w
ZZ = (4*a*c*d*w - w)/(a+c)
ee = 4*a*d*w - ZZ; ll = 4*c*d*w - ZZ
print("(5) ec:", simplify(ee*c - (ZZ*a + w)), " la:", simplify(ll*a - (ZZ*c+w)), " el:", simplify(ee*ll - ZZ**2 - 4*d*w**2))
# bullet 3 identity: Al = Be + jZ, el = Z^2+4dw^2 => (2Be+jZ)^2-(j^2+4AB)Z^2 = 16ABdw^2
lj = (B*e + j*Z)/A
print("bullet3:", simplify(((2*B*e+j*Z)**2 - (j**2+4*A*B)*Z**2 - 4*A*B*e*lj + 4*A*B*Z**2)))
# (10) a-case second derivative
W = sqrt(K**2 + A*B*z/d)
phi = z*(W-K)/(2*B)
lhs = simplify(z**2*diff(phi,z,2)/phi)
rhs = (1+K/W)*(1-(1-K**2/W**2)/4)
print("a-case z^2phi''/phi - claim:", simplify(lhs-rhs))
# d-case
phid = A*z**3/(4*a*(K*z+B*a)); u = K*z/(K*z+B*a)
print("d-case:", simplify(z*diff(phid,z)/phid-(3-u)), simplify(z**2*diff(phid,z,2)/phid-(6-6*u+2*u**2)))
# K-case
phik = A*z**2/(4*a*d) - B*a/z
print("K'' :", simplify(diff(phik,z,2)))
# k=3 phi'''
phi3 = A*z**4/(4*a*d) - B*a/z
print("phi3''':", simplify(diff(phi3,z,3)))
# root difference for a: 4Bd a^2 + 4dKz a = A(z^3+e)
```

### lev1.py
```python
# Level-1 census: for primes Z=3 mod 4, all R|4Z+1 with R=1 mod 4, 5<=R<Z: is -R mod Z caught at level 1 (Z66 engine)?
import subprocess, sys
from sympy import isprime, divisors
ZMAX = int(sys.argv[1])
hits = {}; tested = {}; fams = {}
for Z in range(7, ZMAX+1, 4):
    if not isprime(Z): continue
    Rs = [R for R in divisors(4*Z+1) if R % 4 == 1 and 5 <= R < Z]
    if not Rs: continue
    out = subprocess.run(["./zlev", str(Z), "1"], capture_output=True, text=True, check=True).stdout
    caught = {}
    for line in out.splitlines():
        p = line.split(); caught.setdefault(int(p[1]), []).append(p[0] + " " + " ".join(p[2:]))
    for R in Rs:
        tested[R] = tested.get(R, 0) + 1
        rho = (-R) % Z
        if rho in caught:
            hits.setdefault(R, []).append(Z)
            fams[(R, Z)] = caught[rho]
            assert all(f.startswith("F") for f in caught[rho]), (R, Z, caught[rho])
print("Z<=", ZMAX)
print("R=221 tested", tested.get(221), "hit", len(hits.get(221, [])))
for R in sorted(hits):
    if R != 221: print("R", R, "tested", tested[R], "hits", hits[R][:12], "..." if len(hits[R])>12 else "")
tot = sum(v for R, v in tested.items() if R != 221); th = sum(len(v) for R, v in hits.items() if R != 221)
print("non-221 pairs tested", tot, "hit", th)
missed221 = [Z for Z in range(7, ZMAX+1, 4) if isprime(Z) and (4*Z+1) % 221 == 0 and Z > 221 and Z not in hits.get(221, [])]
print("221-class primes not hit:", missed221[:10])
for (R, Z), v in list(fams.items())[:6]: print(R, Z, v[:3])
```

### r221.py
```python
import subprocess
from sympy import isprime
Zs=[Z for Z in range(55, 200000, 884) if isprime(Z)]
print(len(Zs), Zs[:8])
for Z in Zs[:9]:
    out = subprocess.run(["./zlev", str(Z), "1"], capture_output=True, text=True, check=True).stdout
    rows=[l for l in out.splitlines() if int(l.split()[1])==(-221)%Z]
    a,c,d=17,(17*Z+1)//13,(Z+13)//68; f=a+c
    ok=(17*Z+1)%13==0 and (Z+13)%68==0 and 4*a*c*d-1==Z*f and f%Z!=0 and (a*pow(c,-1,Z)-221)%Z==0
    print(Z, ok, rows)
for Z in Zs:  # formula check further out (no engine)
    a,c,d=17,(17*Z+1)//13,(Z+13)//68; f=a+c
    assert (17*Z+1)%13==0 and (Z+13)%68==0 and 4*a*c*d-1==Z*f and f%Z!=0 and (a*pow(c,-1,Z)-221)%Z==0
print("formula ok for all", len(Zs))
```

### cyl.py
```python
# survivor mass of the digit cylinder g = -R mod Z through levels 1..K (Z66 engine), conditional on the cylinder
import subprocess, sys
Z, R, K = map(int, sys.argv[1:4])
def caught(k):
    out = subprocess.run(["./zlev", str(Z), str(k)], capture_output=True, text=True, check=True).stdout
    E = {}
    for line in out.splitlines():
        p = line.split(); E.setdefault(int(p[1]), set()).add(p[0])
    return E
S = [(-R) % Z]; Q = Z
for k in range(1, K+1):
    if k > 1:
        S = [g + Q*t for g in S for t in range(Z)]; Q *= Z
    E = caught(k)
    lost = [g for g in S if g in E]
    fam = {}
    for g in lost:
        for f in E[g]: fam[f] = fam.get(f, 0) + 1
    S = [g for g in S if g not in E]
    print(f"Z={Z} R={R} k={k}: surviving conditional mass {len(S)*Z/Q:.5f}, lost at this level {len(lost)*Z/Q:.5f} by {fam}", flush=True)
    if not S: break
```

### prefix.py
```python
# Build an actual prime p as in WILD §7 (option b) for small parameters and replay §1/§6 claims plus H_ES via z78 engine.
import sys, math
sys.path.insert(0, "<REPO>/scripts")
import importlib.util
spec = importlib.util.spec_from_file_location("z78", "<REPO>/scripts/z78_wild_full.py")
z78 = importlib.util.module_from_spec(spec); spec.loader.exec_module(z78)
from sympy import isprime, jacobi_symbol, nextprime
from sympy.ntheory.modular import crt
Z, R, T = map(int, sys.argv[1:4])
assert Z % 4 == 3 and (4*Z+1) % R == 0 and R % 4 == 1
L = 1
for q in range(2, T+1): L = L*q//math.gcd(L, q)
vz = 0; t = L
while t % Z == 0: t //= Z; vz += 1
Lz, Lrest = Z**vz, L // Z**vz
assert vz == 1  # only the first Z-digit matters when T < Z^2 (no g refinement needed)
f = T+1
while not (isprime(f) and f % 48 == 23): f += 1
assert f <= 2*T
mods = [Lrest, Lz, f]; res = [1, (-R) % Lz, (-2*pow(3, -1, f)) % f]
r0, M = crt(mods, res); r0, M = int(r0), int(M)
k = 0
while not isprime(r0 + k*M): k += 1
p = r0 + k*M
print("p digits", len(str(p)), "p%840", p % 840, "f", f)
# least nonresidue
lnr = next(q for q in range(2, 10**6) if jacobi_symbol(q, p) == -1); print("least nonresidue", lnr)
trials = []
for q in range(2, T+1):
    if jacobi_symbol(q, p) != -1: continue
    r = (-p) % q; s = (-pow(p, -1, q)) % q
    assert (r*s - 1) % q == 0
    D = (r*s-1)//q; v = (p + r)//q; assert (p+r) % q == 0
    trials.append((D, q, r, s, v))
trials.sort()
print("lowest trials (D,q,r,s,v%2):", [(D,q,r,s,v%2) for D,q,r,s,v in trials[:6]])
Ds = [t[0] for t in trials]; assert Ds[0] == 2 and Ds[1] > 2 and trials[0][1] == 2*Z
# predicted lists for 0<D<Z/R
pred = set()
for h in range(1, T//Z+1):
    q = Z*h
    if math.gcd(h, Z) != 1: continue
    if (R+1) % h == 0:
        for D in range(1, -(-Z//R)):
            if D*R >= Z: break
            if (1+h*D*Z) % R == 0:
                s = (1+h*D*Z)//R
                if R < q and s < q: pred.add((D, q, R, s))
    for i in range(1, Z):
        if i*R >= Z*R: break
        if i % R != 4 % R or (1+i*Z) % R: continue
        s = (1+i*Z)//R
        if (s+1) % h: continue
        D = i*(s+1)//h; r = R+i*Z
        if D*R < Z and r < q and s < q: pred.add((D, q, r, s))
got = {(D,q,r,s) for D,q,r,s,v in trials if 0 < D and D*R < Z}
print("low-D trials (D<Z/R):", sorted(got)); print("lists match:", got == pred, sorted(pred ^ got))
# H_ES via z78 engine, scanning periods upward; cross-check with independent atom sets
H = None
for m in range(3, 2*T+1):
    if m % 4 not in (0, 3): continue
    row = z78.hit(p, m); inA = (p % m) in z78.ref_atoms(m)
    assert bool(row) == inA, (m, row, inA)
    if row: z78.verify(p, m, row); H = (m, row); break
print("H_ES(p) =", H, " > T:", H[0] > T)
```

