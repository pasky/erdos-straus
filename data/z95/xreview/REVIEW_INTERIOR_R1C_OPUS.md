# Cross-lab hostile review (Opus), R1c supplement: z95 INTERIOR §§8–9, range f1ea68a6e..6ef10006f

Reviewed: commit `6ef10006f`, consisting of the §0/§7 edits, new §8 (comparison and early kill), new §9 (signed crossings)
and `scripts/z95_interior_support.py`.

Dependencies read:
* `notes/z86/CARRY.md` §1;
* `notes/z85/FACTORS.md` §1;
* ET §2 (`sources/lit2026/audit-elsholtz-tao-1107.1010.txt`, Props 2.6–2.7);
* `data/z58/screens/star_prime_zeros.txt`;
* my earlier reports `REVIEW_INTERIOR_OPUS.md` and `REVIEW_INTERIOR_R1B_OPUS.md`.

Nothing here amounts to an ES claim, so there is no ALERT.

## Verdict summary

| item | verdict | label I support |
|---|---|---|
| §0/§7 edits (labels, Cassini step, CARRY/Z68 credit, review pointers) | correct; R1b nits fixed | — |
| §8 comparison with CARRY §1 and FACTORS §1 | accurate | — |
| §8 early kill at p=29761: no Type II solution has a label D with gcd(D,p²−4)>1 | **confirmed by an independent engine**, with no divisor lists and the X range widened to all of (p/4,p) | CERTIFIED (two engines) |
| §9 crossing identity pδ=4Cab−a−b, its converse, sign δ>0 | correct | PROVED (elementary) |
| §9 supply (least nonresidue q, F=q or 3q, δ<3q) | correct | PROVED (elementary) |
| §9 payment at δ≤3; general e\|h and 4nh/e lifts; Jacobi steps | correct; the implicit hypothesis p∤C is automatic for every negative crossing (F1, amended) | PROVED |
| §9 δ≤3 ⇔ Type II with ET c≤3 | correct in both directions; all coprimality steps checked | PROVED (elementary; a known restriction, as the note says) |
| 14 (★) zeros: crossing certificates; F=11/111 price table at 29761 | replayed, and each certificate turned into an exact ES triple | CERTIFIED (two engines) |
| §0 Triage NULL, STATUS none | agree; optionally one FRONTIER §6 METHOD-CX line for §8 | — |

**No required mathematical fixes.** The recommended edits are listed in §6.

## 1. Previous edits

* §0 now records the §7 classification as elementary.
* The Cassini step now has the identity (y²−x²)(z²−y²)=y²(z−x)²−(y²−xz)² with y²−xz=(−1)^n, which I checked by expansion.
* The degenerate exit credits `Z68_U7O` §4 and `CARRY` §1.
* The jump example and 3361 carry CERTIFIED labels with pointers to R1b §4, and the pointer to "review §6" is fixed.

All of these are correct and match what R1b asked for.

## 2. §8 — comparison with prior work

* **CARRY §1.** Its type II product is kb=p+d with d=4wu² and label b=4wum−1. This matches §1 here under k=Q, b=D, d=4h, as I noted in R1b.
  * CARRY measures moves away from an arbitrary AB=p+2 by slope.
  * A nondegenerate chain label has the factor W+U>1 dividing p−2. Since gcd(p−2,p+2)=1, it differs from every divisor of p+2.
  * The note does not claim low slope or k≠A. ✓
* **FACTORS §1.** It uses n+2=(m−a)(m+a) and n+r=(m+1)(m−1) below a square, with a parity carry choosing a Type I window (1).
  * The note's summary is accurate.
  * The mechanism is a different one: a Type I carry between two windows, not a Type II label equal to a product of factors from p+2 and p−2.

The note claims no external priority, and none is needed.

## 3. §8 — the 29761 early kill (independent engine)

* **Range.** For a Type II solution, 1/X ≥ 4/p − 2/p, so p/4 < X ≤ p/2. ✓
* **Completeness of the author's sweep.** By the R1a converse, every ordered Type II solution has the form (X,u) with u|X² and Q|X+u, where Q=4X−p. So the author's sweep over all h|X² is complete for both orderings.
* **My engine, which shares no code with the author's.**
  * Sweep every X in (p/4, p). This is deliberately wider than the claimed range, so the range claim is tested too.
  * Set Q=4X−p and sweep Y′ over (X/Q, 2X/Q].
  * Test whether Z′=XY′/(QY′−X) is an integer.
  * Verify every solution by exact Fractions.
  * Take both labels u∈{QY′−X, QZ′−X}, with D=(p+4u)/Q.
* **Result.** 29761 is prime and ≡361 mod 840.
  * There are 11 unordered solutions, all with X≤7764<p/2, giving 22 ordered (X,h).
  * Their labels are {23, 83, 251, 263, 359, 647, 1295, 1495, 1751, 2735, 4391, 4963, 9635, 16295, 29807, 31055, 69719, 70279, 133955, 251407, 298439, 1608335}.
  * None shares a factor with p²−4=885717117.
  * These are exactly the author's 22 labels.
* **Scope.** This is Type II only, at one prime. It refutes "keep one prime base of p²−4 on the label" as a *universal* forcing rule, as the note states. It says nothing about Type I or about eventual statements.

## 4. §9 — crossings (checked line by line)

**Identity and converse.**
* pδ = a(py) − b(px) = a((k+4C)b−1) − b(ka+1) = 4Cab − a − b. ✓
* Converse: k ≡ −1/a mod p makes x an integer. Then (k+4C)b − 1 ≡ (4Cab − a − b)/a ≡ 0 mod p.
* δ>0 automatically, since 4Cab−a−b ≥ 2.
* bF = pδ + a, where F = 4Ca−1. ✓

**Supply.**
* For hard p, 3 is a residue, since p≡1 mod 3. So F=q or F=3q (whichever is 3 mod 4) is negative.
* With C=1 and a=(F+1)/4: δ = [−a/p]_F lies in [1, F−1], b=(pδ+a)/F, and p∤a,b.
* Checked by hand. Also checked numerically on all 1005 hard primes below 4·10⁵, with 0 failures.

**Payment.** Here n=(F+1)/4=Ca.
* **Odd primes of n are Jacobi squares mod F.** For an odd ℓ|n, F≡−1 mod ℓ and F≡3 mod 4. Reciprocity gives (ℓ/F)=(−1/ℓ)(−1)^{(ℓ−1)/2}=1. For ℓ=2, 2|n forces F≡7 mod 8.
* **So (e/F)=1.** Hence (h/F)=1 for h|n². With F negative and p≡1 mod 4, (p/F)=−1. Then F|pe+4h gives (e/F)=1.
* **Lift when e|h.** gcd(e,F)=1 because gcd(h,F)=1, so F|p+4(h/e). And h/e | n² gives 4b(h/e) | F+1. ✓
* **Lift when e|4nh and 4h|en.** h″=4nh/e divides n². Then e(p+4h″) ≡ pe+4h ≡ 0 mod F, using 4n≡1 and gcd(e,F)=1. ✓
* **The actual crossing.** h=Ca², since 4Ca² = a(F+1) ≡ a. For δ=2, (2/F)=1 forces F≡7 mod 8, so 2|n=Ca, so 2|Ca². For δ=3, (3/F)=−(F/3)=1 forces F≡2 mod 3, so 3|n, so 3|Ca². ✓

**F1 (optional wording; not a gap).** §1 needs the parameter h/δ, and in general every h|n², to be prime to p. That means p∤C as well as p∤a.

> **Amended (R1c-a).** The first version of this item said p∤C was automatic only for δ≤3 and had to be stated for
> larger δ. That was too weak.

* **p∤C holds for every negative crossing, whatever δ is.** If p|C, then F=4Ca−1≡−1 mod p. Because p≡1 mod 4 (a
  standing hypothesis), −1 is a square mod p, so (F/p)=+1. That contradicts the requirement (F/p)=−1.
* **Consequence.** n=Ca is a p-unit, so every h|n² is prime to p. This covers h/e and 4nh/e in the general lifts, and
  h=Ca²/δ in the actual crossing. The same fact gives p∤w in the c≤3 forward direction.
* **Nuances checked.**
  * The argument uses p≡1 mod 4, which holds for all hard inputs.
  * It applies only to *negative* crossings. Sign-blind crossings with p|C do exist: p=5, C=5, a=1, b=4 gives
    pδ=75, δ=15, with F=19≡−1 mod 5 a square. But §9 keeps only negative crossings.
  * My earlier size argument for δ≤3 (19ab≤16) is still correct but is now unnecessary.
* Suggested clause, optional: "(p∤C is automatic: otherwise F≡−1 is a square mod p)".

**δ≤3 ⇔ ET c≤3.**
* **Forward.**
  * g=gcd(a,b) divides pδ and p∤g, so g|δ.
  * With A=a/g, B=b/g, c=δ/g, we get pc = 4CgAB − (A+B).
  * A prime dividing c and A would divide A+B, hence B. So (c,AB)=1.
  * δ|Ca² ⇔ c|CgA², which gives c|Cg. Put w=Cg/c, so 4wcAB = A+B+pc. This is exactly ET Prop 2.7's second bullet with (a,b,c,d)=(A,B,c,w).
  * p∤w follows from p∤C (automatic for negative F; F1) and p∤g.
* **Converse.**
  * Take δ=c, (a,b)=(A,B), C=wc. Then F=4wcA−1 ≡ −1 mod c, so F is coprime to c, and F|c(p+4wA²) gives F|p+4wA².
  * F is negative by the §1 reciprocity screen, since wA² divides (wcA)².
  * The hypothesis c|A+B is in fact implied by the equation, so it is harmless.

**Numerical check of the equivalence.**
* Over all 135 primes p≡1 mod 4 below 1800, I enumerated every negative crossing with δ≤3 and every Type II tuple with c≤3 and p∤ABw. These are two separate enumerators.
* Checked properties:
  * (1∈δ-set ⇔ 1∈c-set);
  * the c-set is contained in the δ-set;
  * every δ in the δ-set has a c|δ in the c-set.
* Result: **0 violations.** The case δ=1 is absent at several primes, so the check is not vacuous.

## 5. Replays (all <15 s, `ulimit -v 2000000`)

* **Author's `scripts/z95_interior_support.py` @ 6ef10006f.** Output reproduced: 22 hits; the F=11 list starts (3,1); the F=111 list starts (2,49); 14 certificates.
* **Own `r1c.py` (embedded below).**
  * The §3 sweep.
  * F=11 (n=3) and F=111 (n=28): the least (e,h) are (3,1) and (2,49). No h|n² gives e=1. Both F are negative mod 29761. The note's failure reasons check out:
    * at F=111, 2∤49 and 196∤56;
    * at F=11, 4∤9.
  * **14 (★) zeros.** For each certificate (δ,a,F) I rebuilt C and b and checked:
    * pδ = 4Cab−a−b, with p∤a, b, C;
    * F negative;
    * the ET tuple (A,B,c,w), with c∈{2,3};
    * an **exact ES triple**, via §1 with h=Ca²/δ.

    All 14 pass. The (★) zero list is the repository file and was not recomputed.
* **`r1c2.py`/`r1c3.py`.** The supply check on hard primes and the δ≤3 ⇔ c≤3 per-level check, as summarised in §4.

## 6. Labels, scope, recommended edits

* **Labels.** §8's 29761 kill and §9's F=11/111 table and 14 certificates can be upgraded from EVIDENCE to **CERTIFIED (author and Opus engines)**. §0's label line should mention §§8–9, and its Review line should cite this report.
* **Triage.** NULL with STATUS delta none is appropriate. §8 is a method counterexample, a "retain one p²−4 base" principle that fails at 29761; one FRONTIER §6 METHOD-CX line is optional. §9 ends, as the note says, at a known Type II parameter restriction (ET c≤3), with no supply.
* **Edits (all optional).** (F1, amended) Add one clause to the payment paragraph: "p∤C is automatic, since otherwise F≡−1 is a square mod p". Optionally note that c|A+B is implied by the equation.

## 7. Not checked

* The (★) zero list itself (z58 data; not recomputed).
* The B4 and principal-cycle sentences; these are Assessment.
* Lean; external literature.

<details><summary>r1c.py (independent Y′-sweep engine; F-price table; 14 certificates → ES triples)</summary>

```python
"""Opus independent R1c replay: Type II enumeration by Y' sweep (no divisor lists)."""
from fractions import Fraction
from math import gcd, isqrt
import sys

def isprime(n): return n > 1 and all(n % d for d in range(2, isqrt(n)+1))

def typeII_all(p):
    """all ordered Type II (X, pY', pZ'): Q/X = 1/Y'+1/Z' with Q=4X-p>0. Sweep Y' (Y'<=Z')."""
    sols = []
    for X in range(p//4 + 1, p):          # deliberately wider than p/2; checks the range claim too
        Q = 4*X - p
        if Q <= 0 or X % p == 0: continue
        lo = X//Q + 1                      # Y' > X/Q
        hi = (2*X)//Q                      # Y' <= 2X/Q
        for Y in range(lo, hi+1):
            num, den = X*Y, Q*Y - X        # Z' = XY/(QY-X)
            if num % den == 0:
                Z = num // den
                assert Fraction(1, X) + Fraction(1, p*Y) + Fraction(1, p*Z) == Fraction(4, p)
                sols.append((X, Y, Z))
    return sols

def labels(p, sols):
    out = []
    for X, Y, Z in sols:
        Q = 4*X - p
        for u in {Q*Y - X, Q*Z - X}:       # both orderings
            assert (p + 4*u) % Q == 0
            D = (p + 4*u)//Q
            out.append((X, u, D))
    return out

if __name__ == '__main__':
    p = 29761
    assert isprime(p) and p % 840 == 361
    sols = typeII_all(p)
    print('Type II unordered (Y<=Z) solutions:', len(sols), ' max X:', max(s[0] for s in sols), ' p/2 =', p/2)
    L = labels(p, sols)
    print('ordered (X,h) labels:', len(set((x, u) for x, u, D in L)))
    print('labels D:', sorted(D for x, u, D in set(L)))
    print('any gcd(D,p^2-4)>1:', [t for t in set(L) if gcd(t[2], p*p-4) > 1])
    print('p^2-4 =', p*p-4, ' p-2, p+2 =', p-2, p+2)
    # small prices at F=11, 111
    for F in (11, 111):
        n = (F+1)//4
        assert pow(F, (p-1)//2, p) == p-1
        hs = [h for h in range(1, n*n+1) if (n*n) % h == 0]
        rows = sorted(((-4*h*pow(p, -1, F)) % F, h) for h in hs)
        print('F', F, 'n', n, 'least (e,h):', rows[:3])
        e1 = [h for h in hs if (p + 4*h) % F == 0]
        print('   e=1 at some h|n^2?', e1)
    # 14 star-zero controls: rebuild ES triples
    controls = ((2, 1, 7), (2, 1, 231), (2, 1, 47), (2, 1, 519), (2, 1, 7),
            (2, 3, 791), (3, 5, 1319), (2, 1, 131847), (2, 1, 23),
            (2, 1, 7), (2, 1, 265263), (2, 1, 5223), (2, 1, 359487), (3, 7, 1175))
    ps = [int(x) for x in open('star.txt').read().splitlines() if x.strip().isdigit()]
    assert len(ps) == 14
    ok = 0
    for q, (d, a, F) in zip(ps, controls):
        assert isprime(q) and q % 4 == 1
        assert (F+1) % (4*a) == 0; C = (F+1)//(4*a)
        assert (q*d + a) % F == 0; b = (q*d + a)//F
        assert q*d == 4*C*a*b - a - b and b > 0 and a % q and b % q and C % q
        assert pow(F % q, (q-1)//2, q) == q-1         # F negative
        g = gcd(a, b); A, B, c = a//g, b//g, d//g
        assert (C*g) % c == 0; w = C*g//c
        assert q*c == 4*w*c*A*B - A - B and (A+B) % c == 0 and w % q
        # Type II triple from ET form 4ABcw = A+B+qc: x=ABw? use Section-1 rule with h = C a^2 / d
        h = C*a*a//d; assert (C*a*a) % d == 0
        N = q + 4*h; assert N % F == 0; Qq = N//F; X = (q+Qq)//4
        assert (q+Qq) % 4 == 0 and (X+h) % Qq == 0 and (X*X) % h == 0
        Y = q*(X+h)//Qq; Z = q*(X*X+h*X)//(h*Qq); assert (q*(X*X+h*X)) % (h*Qq) == 0
        assert Fraction(1, X)+Fraction(1, Y)+Fraction(1, Z) == Fraction(4, q)
        ok += 1
    print('star zeros with exact ES triple from crossing:', ok, '/ 14; c values', [d//gcd(a, (q*d+a)//F) for q,(d,a,F) in zip(ps,controls)])
```
`star.txt` is `git show 6ef10006f:data/z58/screens/star_prime_zeros.txt`.
</details>
