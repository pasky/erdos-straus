Result: ES(p) at a prime p is exactly "some positive definite binary form [A,B,C] with 4e | B, e | C has (disc = −4ep and B | A+1) or (disc = −4e and B | A+p)"; this dictionary locates F1/F2 exactly, gives a continued-fraction shape theorem and a hypercycle ("Heegner tube") picture with an empirical main-term law, and yields censuses of the two canonical single-lattice lines II₁ (disc −4p) and I_q (disc −4q, q = least non-residue), including a new 𝔐-zero 11 119 687 681 of II₁; no forcing mechanism was found — every geometry-of-numbers route tested ends at the tied-modulus barrier B2.            Label: PROVED (Thms 1–5, Props 4, 6; elementary) + CERTIFIED (censuses §7) + EVIDENCE (tube law §6) + Assessment (§8–9). **Not a proof of ES; nothing here is CLAIMED.**
Scope: Claimed: the equivalences of §2–§5 for primes p ≥ 5 (Thm 3 for p ≡ 1 (4)); the finite censuses of §7 with the stated engines and ranges; the fitted law of §6 as EVIDENCE only. Not claimed: ES(p) for any new p; eventual positivity of II₁, I_q or II₁ ∪ I_q; any statement at composite n beyond the listed spot checks; novelty against earlier campaign notes (this lane was lightly primed — the Type I/II parametrisation is Elsholtz–Tao's, II₁ coincides numerically with the family called S₁ in FRONTIER §4 item 14, and Thm 2(II) is the norm form of `Z60_RAYCLASS.md` Lemma 1 / `Z60_TRACE.md` Lemma 1 as quoted there).
Review: cross-model (data/z84/xreview/REVIEW_GEOM_LATTICE_R1_ASTRA.md)
Triage: NULL (mechanism) / DATA (§7.2: new 𝔐-zero 11 119 687 681 of the single-field line II₁ = S₁)
STATUS delta: none for §1; datum offered to the orchestrator for wherever the S₁ census is quoted (FRONTIER §4 item 14): "S₁ (= II₁, identified by matching census figures only) on 𝔐: 27 zero primes ≤ 10¹¹, last 11 119 687 681 (`notes/z84/GEOM_LATTICE.md` §7.2; two engines to 10⁹, one table-free engine on (10⁹, 10¹¹], the new zero re-verified independently); a threshold for eventual S₁ positivity on 𝔐 must exceed it."

# GEOM_LATTICE — binary forms, Z[√−ep], Z[√−q] and continued fractions at one prime (z84, lane 7)

Notation. p ≥ 5 is prime; a *solution* is (x,y,z) ∈ ℕ³ with 4/p = 1/x + 1/y + 1/z. Exactly one or exactly two of
x, y, z are divisible by p (none: 4xyz = p(xy+yz+zx) forces p | xyz; three: 4 = sum of three unit fractions ≤ 3).
**Type I** = exactly one, **Type II** = exactly two. [A,B,C] is the form AX² + BXY + CY², disc = B² − 4AC.
𝔐 = {1,121,169,289,361,529} mod 840. q = q(p) is the least prime quadratic non-residue of p.

## 1. What was done, in one screen

* **Dictionary (PROVED, §2).** Both solution types are one statement about a binary lattice:
  a form [A,B,C] with 4e | B > 0, e | C, and **B | A + 1** (disc −4ep, Type II) or **B | A + p** (disc −4e, Type I).
  Elementary shell form: ES(p) ⟺ ∃ e,b,d ≥ 1: m = 4ebd − p > 0 and (m | b + d or m | 4eb² + 1).
* **F1 located (PROVED, §3).** Both divisor criteria die at odd squares by one mechanism, the odd character χ₋₄ₑ at −1.
  At a prime it becomes: Type II moduli A have χ₋₄(A) = χ_p(A) = −1; Type I levels e have (e/p) = −1.
  Corollary (splitting no-go): ℤ[i], every representation p = u² + Dv², and the whole Pell/CF cycle of ℚ(√p) live in
  the χ = +1 world and can only certify *emptiness* of a line, never a solution.
* **F2 located (PROVED, §4).** 8/p ⟺ a 4/p solution with **even e** (even-determinant lattices). The two canonical
  lines below have odd e on 𝔐, so they cannot prove 8/p.
* **CF shape (PROVED, §5).** At a fixed modulus A the Type II solutions are exactly the even Euclid steps of (A, −p mod A)
  with next partial quotient ≡ 3 (mod 4) and a unimodular identity. Minkowski/short-vector arguments see the first
  condition (size) and are blind to the second (divisibility).
* **Hypercycle picture, tube law (PROVED / EVIDENCE, §6).** A Type II solution is a CM point of disc −4ep at hyperbolic
  distance exactly arcsinh(1/(2f√(ep))) from the geodesic (−1/(2f), ∞). Empirically
  N₁(p) ≈ 0.089·L(1,χ₋₄ₚ)·(log p)² (correlation 0.86–0.89, κ stable over three decades).
* **Censuses (CERTIFIED, §7).** II₁: 231 zero primes p ≡ 1 (4) up to 10⁹, 26 of them in 𝔐 (last 18 133 369); on 𝔐
  up to 10¹¹ there is exactly one more, the **new zero 11 119 687 681** (≡ 361 mod 840; rescued by I₁₃). II₁ ∪ I_q:
  the only zero p ≡ 1 (4) up to 10⁹ is **3361**. All F4 primes except 3361 (including 3 153 419 441 929 and
  3 189 177 846 574 333 650 961) lie on II₁.
* **Assessment (§8–9).** No pointwise forcing mechanism. Every route reduces to "one CM point in a region of area
  ≍ (log p)²/√p", i.e. a hole problem at the scale of a single Voronoi cell — B2/B3 in geometric clothes.

## 2. The dictionary

**Theorem 1 (PROVED).** Let p ≥ 5 be prime.

*(II)* The Type II solutions are exactly the triples (ebd, p·ebf, p·edf) with e,f,b,d ≥ 1 and
pf + b + d = 4efbd (unique if gcd(b,d) = 1 is imposed). The following are equivalent:
 (II.a) p has a Type II solution;
 (II.b) ∃ e,b ≥ 1 and a divisor A of p + 4eb² with A ≡ −1 (mod 4eb);
 (II.c) ∃ e ≥ 1 and a positive definite form [A,B,C] of discriminant −4ep with 4e | B > 0, e | C and B | A + 1;
 (II.d) ∃ e,f ≥ 1 and a divisor A of 1 + 4ef²p with A ≡ −1 (mod 4ef).

*(I)* The Type I solutions are exactly the triples (ebd, edt, p·ebt) with e,b,t,d ≥ 1 and d(4ebt − 1) = p(b + t)
(unique up to b ↔ t if gcd(b,t) = 1 is imposed). The following are equivalent:
 (I.a) p has a Type I solution;
 (I.b) ∃ e,b ≥ 1 and a divisor m > 0 of 4eb² + 1 with m ≡ −p (mod 4eb);
 (I.c) ∃ e ≥ 1 and a positive definite form [A,B,C] of discriminant −4e with 4e | B > 0, e | C and B | A + p;
 (I.d) ∃ e, j ≥ 1 with p ∤ ej, and a divisor m > 0 of p² + 4ej² with m ≡ −p (mod 4ej).

*(Shell form.)* ES(p) ⟺ ∃ e,b,d ≥ 1 with m := 4ebd − p > 0 and (m | b + d or m | 4eb² + 1).

*Proof.* (II) Write a Type II solution as 4/p = 1/x + 1/(pY) + 1/(pZ), p ∤ x. Then 4xYZ = pYZ + x(Y + Z). Put
g = gcd(Y,Z), Y = gb, Z = gd: 4xgbd = pgbd + x(b + d), so bd | x(b + d) and, as gcd(bd, b + d) = 1, bd | x; write
x = bde′. Then 4e′gbd = pg + e′(b + d), so e′ | pg and (p ∤ x) e′ | g; write g = e′f, e = e′: 4efbd = pf + b + d.
Conversely such (e,f,b,d) give 1/(ebd) + (b + d)/(p·efbd) = (pf + b + d)/(p·efbd) = 4/p, and p ∤ ebd (else all three
denominators are divisible by p). (II.a ⇒ II.d): (4efb − 1)(4efd − 1) = 4ef(4efbd − b − d) + 1 = 4ef²p + 1, so
A := 4efb − 1 works. (II.a ⇒ II.b): the equation reads (4efb − 1)d = pf + b, and
4eb(pf + b) − p(4efb − 1) = p + 4eb², so A = 4efb − 1 (prime to 4eb) divides p + 4eb². (II.b ⇒ II.a): let As = p + 4eb², A = 4ebf − 1 (f ≥ 1). Then p + s = 4eb(fs − b), so
d := fs − b ≥ 1, p + s = 4ebd, b + d = fs, hence pf + b + d = f(p + s) = 4efbd. (II.d ⇒ II.a): A = 4efb − 1, and the
cofactor A′ is positive and ≡ −1 (mod 4ef) because AA′ ≡ 1 and A is a unit; write A′ = 4efd − 1 and reverse the
identity. (II.b ⇔ II.c): take B = 4eb, C = es; disc = 16e²b² − 4eAs = −4e(As − 4eb²).

(I) Write 4/p = 1/X + 1/Y + 1/(pZ), p ∤ XY: 4XYZ = pZ(X + Y) + XY. Put g = gcd(X,Y), X = gb, Y = gt:
4gbtZ = pZ(b + t) + gbt, so bt | pZ(b + t), hence bt | Z; Z = bte gives g(4ebt − 1) = pe(b + t), so e | g; g = ed gives
d(4ebt − 1) = p(b + t). Conversely such (e,b,t,d) give a solution; p ∤ ebdt (if p | b then p | d(4ebt − 1) forces
p | d and all three denominators are multiples of p; similarly for t, d, e), so it is Type I. Since p ∤ d, p | 4ebt − 1;
write 4ebt − 1 = pk, so dk = b + t. (I.a ⇒ I.b): k(4ebd − p) = 4eb(b + t) − pk = 4eb² + 1, so m := 4ebd − p works.
(I.b ⇒ I.a): mk = 4eb² + 1, m = 4ebd − p (d ≥ 1) give pk + 1 = 4eb(kd − b), so t := kd − b ≥ 1 and dk = b + t.
(I.b ⇔ I.c): B = 4eb, C = ek, A = m. (I.a ⇒ I.d): (4ebd − p)(4etd − p) = 4ed[4ebtd − p(b + t)] + p² = p² + 4ed²,
j = d (and p ∤ ed). (I.d ⇒ I.a): m = 4ejb − p with b ≥ 1; as gcd(p, 4ej) = 1, m is a unit mod 4ej and the cofactor
m′ ≡ p²/m ≡ −p, so m′ = 4ejt − p with t ≥ 1; mm′ = p² + 4ej² gives 4ejbt − p(b + t) = j, so j | b + t, and with
b + t = jk, 4ebt − pk = 1, d := j. (If p | e, (I.d) degenerates to (II.b) at level e/p and is excluded.)

(Shell.) In (II), s = (b + d)/f = 4ebd − p; in (I), m = 4ebd − p. ∎

**Theorem 2 (norm identities, PROVED).** For a Type II solution 4/p = 1/x + 1/(pY) + 1/(pZ):
(4Y − 1)(4Z − 1) = 1 + 4p·YZ/x = N(1 + 2f√−ep), YZ/x = ef². For a Type I solution 4/p = 1/X + 1/Y + 1/(pZ):
(4X − p)(4Y − p) = p² + 4XY/Z = N(p + 2d√−e), XY/Z = ed². (Direct from 4xYZ = pYZ + x(Y + Z), resp.
4XYZ = pZ(X + Y) + XY.) So Type II is an ideal divisor of 1 + 2f√−ep of norm ≡ −1 (mod 4ef) (compare the form quoted
from `Z60_RAYCLASS.md` Lemma 1 in FRONTIER §4 item 4), and Type I is an ideal divisor of p + 2d√−e — a point on the
line Re = p of the *p-independent* lattice ℤ[√−e] — of norm ≡ −p (mod 4ed).

**Remarks.** (i) Type I has a universal table: the pairs (b, m) with m | 4eb² + 1 do not depend on p; Type I at level e
holds iff p lies in one of the progressions −m (mod 4eb). (ii) Non-primitive parameters: in a hit of (II.b) with
γ := gcd(b,d) (= gcd(f,b), since pf = 4efbd − b − d), the same solution has normalised parameters (eγ², f/γ, b/γ, d/γ);
similarly γ = gcd(b,t) in (I.b). So the line "II_e as a divisor criterion" contains the
normalised levels eγ²; in particular II₁ = {Type II solutions whose normalised e is a perfect square}.
(iii) Verification: `scripts/z84_geom_lattice_dict.py 450` — all solutions of 4/p for the 85 primes 5 ≤ p < 450 were
enumerated by divisor search; Type I/II existence agrees with (I.b)/(II.b) at every prime, both identities of Thm 2
hold on every solution (0 mismatches).

## 3. F1: the genus obstruction, and what ℤ[i] and ℚ(√p) can and cannot do

**Theorem 3 (PROVED).** Let p ≡ 1 (mod 4) be prime.
 (a) In (II.b)/(II.d): A ≡ 3 (mod 4) and the Jacobi symbol (A/p) = −1. Equivalently χ₋₄(A) = χ_p(A) = −1: A is a norm
     from ℚ(√−ep)-forms but from neither ℤ[i] nor ℚ(√p).
 (b) In (I.b): the Jacobi symbol (e/p) = −1; in particular e ≥ q(p).
 (c) (F1.) For an odd square n = N², neither "n + 4eb² has a divisor ≡ −1 (mod 4eb)" nor "4eb² + 1 has a divisor
     ≡ −n (mod 4eb)" ever holds.

*Proof.* Let χ = (−e/·) on positive odd integers prime to e; it is the Kronecker character of discriminant −4e·□,
periodic mod 4e, with χ(−1) = −1 in the sense χ(4ek − 1) = −1: writing e = 2^a e′ (e′ odd), for u ≡ −1 (mod 4e) one
has (−1/u) = −1, (2/u)^a = 1 (u ≡ −1 mod 8 if a ≥ 1), (e′/u) = (u/e′)(−1)^{(e′−1)/2} = (−1/e′)(−1)^{(e′−1)/2} = 1.
(a) A ≡ −1 (mod 4eb) is prime to 2eb, and prime to p (p | A | p + 4eb² would give p | eb, but then A ≡ −1 (mod p)).
For each prime ℓ | A,
−ep ≡ (2eb)² (mod ℓ), so (−ep/A) = 1. As χ(A) = −1, (p/A) = −1, and (A/p) = (p/A) since p ≡ 1 (4).
(b) m is prime to 2eb, hence p ∤ eb (else p | m), and for ℓ | m, −e ≡ (2b)^{−2}, so (−e/m) = 1. Since
m ≡ −p (mod 4eb), the same computation with
u = m gives (−1/m) = −1, (2/m)^a = (2/p)^a, (e′/m) = (m/e′)(−1)^{(e′−1)/2} = (−p/e′)(−1)^{(e′−1)/2} = (p/e′) = (e′/p).
So 1 = (−e/m) = −(e/p).
(c) Second criterion: every divisor m of 4eb² + 1 is prime to 2e and has (−e/m) = 1. If also m ≡ −N² (mod 4eb), then
gcd(N, e) = 1 (a common prime would divide m), and the computation of (b) with p replaced by N² gives
(−1/m) = −1, (2/m)^a = 1, (e′/m) = (−N²/e′)(−1)^{(e′−1)/2} = (N/e′)² = 1, so (−e/m) = −1, a contradiction.
First criterion: if A | N² + 4eb² and A ≡ −1 (mod 4eb), a prime ℓ | gcd(A, N) would divide 4eb², impossible; so for
ℓ | A, −e ≡ (N/2b)² (mod ℓ) and (−e/A) = 1, contradicting χ(A) = −1. ∎

**Corollary 3.1 (splitting no-go, PROVED).** If (e/p) = +1 — e.g. if p = u² + ev² — the level-e Type I line is empty.
Hence: (i) ℤ[i] (e = 1) never carries a Type I solution for p ≡ 1 (4); (ii) for p ∈ 𝔐 every 7-smooth level e is empty,
so all simultaneous representations p = u² + Dv² with D | 210 idoneal certify only emptiness; (iii) Gaussian norms
attached to π = a + ci, such as N(1 + 2fπ) = 4f²p + 4fa + 1, have all prime factors ≡ 1 (4) and can never be a
Type II modulus A; (iv) every denominator Q_i of the continued fraction of √p (and every value of a form of
discriminant p or 4p prime to 2p) has (Q_i/p) ≠ −1, so the whole cycle structure of ℚ(√p), including the forced
negative Pell solution, cannot supply A or e. The χ_p = −1 ingredient must come from outside both fields
(this is Lemma CT of FRONTIER §4 item 1, seen as a genus statement in ℚ(i, √p)).

Verified on all criterion hits for p ≡ 1 (4), p < 700 (473 Type II hits, 1158 Type I hits, 777 CF denominators):
`scripts/z84_geom_lattice_probe.py genus 700`.

## 4. F2: numerator 8 is the even-determinant half

**Proposition 4 (PROVED).** For an odd prime p, (X,Y,Z) ↦ (2X,2Y,2Z) is a bijection from the solutions of 8/p onto
the solutions of 4/p with all denominators even, and in the normal forms of Thm 1 (gcd(b,d) = 1, resp. gcd(b,t) = 1)
all denominators are even iff e is even. Hence 8/p is soluble iff (I.b) or (II.b) holds with an even e.

*Proof.* If e is odd and ebd, ebf, edf are all even, two of b, d, f are even; gcd(b,d) = 1 forces f even and exactly
one of b, d even, so pf + b + d is odd but 4efbd is even. If e is odd and ebd, edt, ebt are all even, gcd(b,t) = 1
forces d even and exactly one of b, t even, so d(4ebt − 1) is even but p(b + t) is odd. Finally, a hit of (II.b) or
(I.b) with parameter e is a solution of normalised level eγ² (γ = gcd(b,d), resp. gcd(b,t); Remark (ii) of §2), which
is even if e is; conversely a normalised level is itself an admissible parameter. ∎

So numerator 4 enters exactly as "**4e | B with e allowed odd**": the 4-specific solutions are those on odd-determinant
lattices. Verified: 8/p solubility agrees with the even-e criterion at all 85 primes < 450; at p = 11, 17, 131, 241
(no solution of 8/p) the levels that occur are II: {1,3}, {1}, {1,3,11,33}, {1,3} and I: {1,3}, {3,5},
{1,3,5,11,33,41}, {7,11,31,33,63} — all odd (`scripts/z84_geom_lattice_dict.py`).

## 5. The continued-fraction shape of a Type II solution

Fix A ≡ 3 (mod 4), p ∤ A, ρ := (−p) mod A. Euclid: r₋₁ = A, r₀ = ρ, r_{i−1} = a_{i+1}r_i + r_{i+1};
f₋₁ = 0, f₀ = 1, f_{i+1} = a_{i+1}f_i + f_{i−1}. Then ρ/A = [0; a₁, a₂, …, a_n], ρf_i ≡ (−1)^i r_i (mod A) and
f_i r_{i−1} + f_{i−1} r_i = A.

**Theorem 5 (PROVED).** The triples (e,f,b) with gcd(f,b) = 1, 4efb = A + 1 and pf + b ≡ 0 (mod A) — i.e. the Type II
solutions with modulus A = 4Y − 1 — are exactly (e,f,b) = ((a_{i+1} + 1)/4, f_i, r_i) for the even indices i ≥ 0 with

  a_{i+1} ≡ 3 (mod 4)  and  f_i r_i − f_i r_{i+1} − f_{i−1} r_i = 1.

Equivalently (for i ≥ 2) the two tails are complementary Farey neighbours:
[0; a_i, …, a₁] + [0; a_{i+2}, …, a_n] = 1 − 1/(f_i r_i). In particular there are at most
#{even i : a_{i+1} ≡ 3 (4)} solutions with a given A, and for numerator 8 the central quotient must be ≡ 7 (mod 8).

*Proof.* (⇐) A = f_i r_{i−1} + f_{i−1} r_i = a_{i+1} f_i r_i + f_i r_{i+1} + f_{i−1} r_i = (a_{i+1} + 1) f_i r_i − 1, and
ρ f_i ≡ r_i for even i. (⇒) ρf − b = At with fb = (A + 1)/(4e) < A/2, so |ρ/A − t/f| = b/(Af) < 1/(2f²); gcd(t,f)
divides b and f, so it is 1, and by Legendre's theorem t/f is a convergent, below ρ/A, hence of even index i, f = f_i,
b = r_i. Then (4e − a_{i+1}) f_i r_i = f_i r_{i+1} + f_{i−1} r_i + 1 ∈ [1, 2f_i r_i − 1] (using r_{i+1} ≤ r_i − 1,
f_{i−1} ≤ f_i − 1 for even i, and f_i + r_i ≥ 2), so 4e − a_{i+1} = 1 and the identity follows. ∎

Verified exhaustively for all primes p < 120 and all A ≡ 3 (4), A < 4p (1560 moduli, 215 triples, 0 mismatches):
`scripts/z84_geom_lattice_probe.py cf 120`. Examples (`data/z84/geom_lattice/hard_primes.txt`): p = 409, A = 7:
4/7 = [0;1,1,**3**]; p = 3 153 419 441 929, A = 289 343: [0;4520,1,**63**] (normalised e = 16, f = 4521, b = 1).

**What this says about Minkowski.** The lattice Λ_A(p) = {(f,b) : pf + b ≡ 0 (A)} has determinant A, and a solution is a
vector in the open positive quadrant with fb | (A + 1)/4. Geometry of numbers controls fb *as a size* (it finds the
Euclid steps, and a_{i+1} ≥ 3 is a size statement); the solution condition is the exact unimodular identity above, a
codimension-one arithmetic condition on the two tails of the expansion. Λ_A(n) is defined verbatim for every n, so any
size-only argument is square-blind and numerator-blind (F1, F2) — it must be supplemented exactly by Thm 3 and by the
identity, which is the lottery.

**Type I analogue (immediate from (I.b)).** Fix g ≡ 0 (mod 4) and m > 0 with m ≡ −p (mod g), gcd(m, g) = 1, and let
b₀ ∈ [1, m] solve g·b₀ ≡ −1 (mod m) (the Bézout cofactor of the pair (g, m), read off the penultimate convergent of
g/m). Then (I.b) holds with 4eb = g and this m iff some b ≡ b₀ (mod m) with b ≥ 1 satisfies 4b | g.

## 6. Hypercycles, and the tube law

**Proposition 6 (PROVED).** Attach to a form [A,B,C] of discriminant −Δ the CM point z = (−B + i√Δ)/(2A) ∈ ℍ.
 (II) With Δ = 4ep, B = 4eb, A = fB − 1: (Re z + 1/(2f))/Im z = −1/(2f√(ep)). So z lies on the hypercycle at signed
      hyperbolic distance arcsinh(1/(2f√(ep))) from the geodesic from −1/(2f) to ∞.
 (I) With Δ = 4e, B = 4eb, A = dB − p: (Re z + 1/(2d))/Im z = −p/(2d√e): z, a translate of one of the h(−4e) *fixed*
      CM points of discriminant −4e, lies on the hypercycle at distance arcsinh(p/(2d√e)) from the geodesic from
      −1/(2d) to ∞.
(Compute Re z + 1/(2f) = (A − fB)/(2fA) = −1/(2fA) and Im z = √(ep)/A; similarly for (I).)

So Type II at level e asks for a CM point of discriminant −4ep *almost on* a cusp-to-cusp geodesic, off it by
≈ 1/(2f√(ep)); integrality (A − fB ∈ ℤ) makes the admissible region a tube {−3/2 < (1 + 2f Re z)√(ep)/Im z < −1/2} of
hyperbolic area (1/(2f√(ep)))·log(y_max/y_min). Summing over f and multiplying by the density ≍ h(−4ep) ≍ √(ep)·L(1,χ)
of CM points gives an expected count ≍ L(1,χ₋₄ₑₚ)·(log p)².

**Tube law (EVIDENCE).** Let N₁(p) = #{(b,A) : b(4b − 2) ≤ p, A | p + 4b², A ≡ −1 (mod 4b)} (II₁ solutions, one
representative of b ↔ d). On random primes p ≡ 1 (4) (`scripts/z84_geom_lattice_tube.py`,
`data/z84/geom_lattice/tube_calibration.txt`; L(1,χ₋₄ₚ) by Euler product over primes < 20 000):

| range | n | mean N₁ | corr(N₁, L(1,χ)) | κ = ΣN₁ / Σ L(1,χ)(log p)² | rms residual | Poisson √mean |
|---|---|---|---|---|---|---|
| [10⁵, 2·10⁵] | 250 | 16.37 | 0.855 | 0.0895 | 5.32 | 4.05 |
| [10⁶, 2·10⁶] | 250 | 22.26 | 0.864 | 0.0894 | 6.51 | 4.72 |
| [10⁷, 2·10⁷] | 120 | 31.93 | 0.891 | 0.0879 | 8.15 | 5.65 |

A crude area count over the region 1 ≤ b ≤ √p/2, 1 ≤ f ≤ p/(4b) gives κ = (3/32)·c′ with an undetermined local
constant c′ ≍ 1 (not derived; 3/32 = 0.094). Consistently, the II₁ zeros sit at small L(1,χ₋₄ₚ): the 115 zeros in
(10⁵, 10⁷] have median L(1) = 0.495 (max 0.966), against median 1.141 for 2000 random primes, and 84 of the 115 lie
below the control 10 % quantile 0.604 (`scripts/z84_geom_lattice_probe.py lone`).

**The law gives the mean, not the zeros (EVIDENCE; a caution).** The new zero p = 11 119 687 681 has L(1) ≈ 0.55 and
model mean ≈ 26; 60 random 𝔐-primes near 1.1·10¹⁰ have mean N₁ = 34.4 and minimum 15
(`data/z84/geom_lattice/q3_stats.txt`). Two refinements were tested.
 * *Genus parameter.* By Thm 3(a), A needs a prime ℓ ≡ 3 (4) with (p/ℓ) = −1 to an odd power; let q₃(p) be the least
   such ℓ. At the 27 𝔐-zeros q₃ ∈ {11⁸, 19⁴, 23⁴, 31⁵, 43³, 47², 59} (59 at the new zero: p is a square modulo every
   prime ≡ 3 (4) below 59), against median 11, 90 % quantile 31, 99 % quantile 59 on 5000 random 𝔐-primes. Elevated,
   but the effect on the mean is mild (ratio N₁/model 0.88, 0.92, 0.81 for q₃ < 12, 12–24, ≥ 24). The 2-adic
   closeness 2¹¹ | p − 1 of the new zero has no effect (means 37.5, 35.7, 34.8 for 2³, 2⁷, 2¹¹ ‖ p − 1, n = 25 each).
 * *Conditional predictor.* E(p) := Σ over the admissible (b,f) of ∏_{ℓ | 4fb−1} [ℓ split in ℚ(√−p)]·2/(ℓ − 1)
   (squarefree A only) uses the full splitting pattern of p. On all 4194 primes p ≡ 1 (4) in [10⁵, 2·10⁵]
   (`scripts/z84_geom_lattice_cond.c`, `data/z84/geom_lattice/cond_1e5_2e5_summary.txt`): corr(N₁, E) = 0.835, means
   15.75 vs 13.59; but there are 16 zeros against Σ e^{−E} = 1.39, and e.g. 4 zeros among the 1282 primes with
   8 ≤ E < 12 (mean N₁ = 10.2, Poisson expectation 0.05–0.10).
 So zeros of II₁ are roughly an order of magnitude (and at 10¹⁰ far more) commoner than Poisson with the fitted mean:
 the lower tail is fat, presumably because solutions arrive in clusters (all divisors b of one (p + s)/4 in a class
 mod s; all factorizations of one (A + 1)/4). This was not analysed further. Any "expected number of zeros above X"
 computed from a mean law alone should not be trusted for these lines.

**What Dirichlet GRH adds (CONDITIONAL on Dirichlet GRH; Assessment).** Per the Round-1 steering note, GRH for
Dirichlet L-functions is available as a kernel-checked hypothesis-free input (rel. Lean-GRH; this lane did not inspect
that proof). It gives (i) q(p) < (log p)², so the I_q lattice ℤ[√−q] has determinant < (log p)²; (ii) Littlewood's
bound L(1,χ₋₄ₚ) ≥ (1 + o(1))·π²/(12e^γ log log p), so the *model* main term κ·L(1,χ)(log p)² of II₁ is
≫ (log p)²/log log p: the L(1)-starvation visible in the zeros cannot persist. It does **not** give a solution: the
count in a tube of area ≍ (log p)²/√p is governed by equidistribution of CM points at the scale of one Voronoi cell,
which involves twisted GL₂ central values and fluctuations, not L(1,χ). (Duke-type equidistribution works at scales
p^{−δ}; whether even Lindelöf-strength inputs reach area p^{−1/2+ε} is recalled from the literature, not verified
here — and that would still miss by p^ε, in a long thin tube rather than a disc.)

## 7. Censuses (CERTIFIED)

Lines: **II_e** = (II.b) at fixed e; **I_e** = (I.b) at fixed e; **I_q** = I_e at e = q(p).

### 7.1 All primes p ≡ 1 (mod 4)

`scripts/z84_geom_lattice_lines.c` (32-bit SPF table), `data/z84/geom_lattice/lines_1e7.txt`, `lines_1e8.txt`:

| line | zeros ≤ 10⁷ (of 332 180) | last | in 𝔐 (of 20 513) | last in 𝔐 | zeros ≤ 10⁸ (of 2 880 504) | in 𝔐 (of 179 468) |
|---|---|---|---|---|---|---|
| II₁ | 160 | 8 841 673 | 25 | 6 193 441 | 203 (last 85 047 253) | 26 (last 18 133 369) |
| II₂ | 2 380 | 9 933 437 | 148 | 9 451 009 | 5 637 | 268 |
| II₃ | 8 497 | 9 995 669 | 781 | 9 995 329 | – | – |
| II₄ … II₈ | 20 982; 30 172; 47 778; 63 321; 73 276 | – | 2 329; 891; 2 473; 8 342; 5 614 | – | – | – |
| I_q | 429 | 9 971 641 | 318 | 9 971 641 | 1 430 (last 99 756 409) | 1 234 |
| II₁ ∪ I_q | 1 | 3361 | 1 | 3361 | 1 (3361) | 1 |
| ⋃_{e ≤ 8} II_e | 0 | – | 0 | – | (e ≤ 2: 3 zeros, last 31 081) | – |

The II₁ row to 10⁷ equals the figures FRONTIER §4 item 14 quotes for S₁ (160 zeros, 25 in 𝔐, largest 8 841 673), so
II₁ is that family and is not new; the I_q line and the union are, to this lane's knowledge, new data.

`scripts/z84_geom_lattice_union.c` (independent odd-only 16-bit SPF table), `data/z84/geom_lattice/union_1e9.txt`:
among the 25 423 491 primes p ≡ 1 (4), p ≤ 10⁹ (1 587 581 in 𝔐), II₁ has **231** zeros (last 970 272 097), **26** in 𝔐
(last **18 133 369**); I_q holds at 230 of the 231 (explicit witnesses (x,b) in the file), the exception being **3361**.

Independent checks: (i) `scripts/z84_geom_lattice_verify.py` re-derives II₁ = 0 at all 231 listed primes with a
separate Python engine (Miller–Rabin + Pollard ρ) and verifies all 230 I_q witnesses with exact fractions;
(ii) the 26 𝔐-zeros and the prime count 179 468 are reproduced by the table-free engine of §7.2;
(iii) p = 3361: an exhaustive Python search (`z84_geom_lattice_dict.py` functions) gives Type II levels {5, 29} only
(the two solutions listed in FRONTIER §4 item 14) and Type I levels {13, 17, 26, 29, 51, 55, 79, 101, 113, 173}, so
neither e = 1 nor e = q = 11 occurs. *Completeness* of the zero lists outside 𝔐 rests on the two table engines
(lines.c to 10⁸, union.c to 10⁹), which share the divisor-test code; the I_q and II_e (e ≥ 2) zero *counts* rest on
lines.c alone.

**Reading (honest size of the evidence).** Above 10⁸ every II₁ zero lies outside 𝔐 and is rescued by the classical
congruence identities (q ∈ {2, 5}, b = 1). On 𝔐 only the 26 II₁-zero primes test the union, and I_q fails at about
1.5 % of 𝔐-primes ≤ 10⁷ (more at small p), so "one common zero" is what independence predicts. The union statement is
a census, not evidence of a complementarity mechanism. (The 27th 𝔐-zero of II₁, §7.2, is also rescued by I_q.)

### 7.2 II₁ on 𝔐 beyond 10⁹

`scripts/z84_geom_lattice_m1.c` (no table: deterministic Miller–Rabin, trial division, Pollard ρ), files
`data/z84/geom_lattice/m1_*.txt`:

| range | 𝔐-primes tested | II₁ zeros |
|---|---|---|
| [2, 10⁸] (`m1_2_1e8.txt`) | 179 468 | 26, the list of §7.1 (last 18 133 369) |
| (10⁸, 3·10¹⁰] | 40 437 886 | 1: **11 119 687 681** |
| (3·10¹⁰, 6·10¹⁰] | 38 248 673 | 0 |
| (6·10¹⁰, 10¹¹] | 49 805 192 | 0 |

So II₁ has exactly **27** zeros among the 128 671 219 primes of 𝔐 up to 10¹¹ (as a check, π(10¹¹)/32 ≈ 128 689 213),
the last being 11 119 687 681 ≡ 361 (mod 840). Coverage: ≤ 10⁹ two independent engines (§7.1 and this one);
(10⁹, 10¹¹] this engine only. The new zero was re-verified by the Python engine (all b ≤ 52 725, no admissible
divisor); it has q = 13 and the I₁₃ witness b = 11, m = 899, d = 19 440 015, x = 2 779 922 145 (exact check), so it is
not a zero of II₁ ∪ I_q. The 27 zeros: 3361, 7681, 31081, 51361, 58321, 88729, 167521, 197521, 217681, 225289,
231961, 285121, 290761, 291481, 370801, 704449, 711649, 1 093 681, 1 312 921, 1 456 921, 2 084 041, 2 476 321,
3 622 081, 3 888 889, 6 193 441, 18 133 369, 11 119 687 681.

### 7.3 The F4 primes

`scripts/z84_geom_lattice_probe.py hard 3000 20000`, `data/z84/geom_lattice/hard_primes.txt` (every witness checked
with exact fractions). II₁ holds at all 14 (★)-zero primes and at 2521, 21841, 76441, 183 783 601, 2 238 327 841,
4 367 159 449, 113 035 442 521, 3 153 419 441 929 (b = 4, f = 18084; normalised e = 16) and
3 189 177 846 574 333 650 961 (b = 3, f = 9, A = 107; normalised e = 9); I_q holds at all of these except 102 001
(no witness with b ≤ 20 000; not certified empty). At 3361 neither line has a point.

## 8. Mechanisms tried, and the exact step where each fails

| # | idea | test | where it dies |
|---|---|---|---|
| K1 | Minkowski / short vectors in Λ_A(p) | Thm 5, exhaustive check | size finds the Euclid steps; the solution is the unimodular identity f_i r_i − f_i r_{i+1} − f_{i−1} r_i = 1, not a size condition. Square- and numerator-blind. |
| K2 | Gaussian coordinates, 4 = −(1+i)⁴, p = u² + Dv² | Thm 3, Cor 3.1 | χ₋₄(A) = −1 and (e/p) = −1: every such representation certifies an *empty* line. |
| K3 | ℚ(√p): full CF period, Pell, reduced forms of disc p, 4p | Cor 3.1(iv) | all cycle data are norms (χ_p = +1); the forced negative Pell solution is genus-level (FRONTIER §4 item 9). |
| K4 | CM-point equidistribution (Duke/Linnik) on the tubes of Prop 6 | §6 | tube area ≍ (log p)²/√p = one Voronoi cell; needs equidistribution at the optimal scale, i.e. a hole problem (B2/B3; FRONTIER §4 items 4, 6, 7). |
| K5 | Hurwitz quaternions: 1 + 4f²p = N(1 + 2f(ai + cj)) | derivation only | left divisors of 1 + 2fv are the ideal divisors of 1 + 2f√−p acting on integer points of the sphere (Venkov–Linnik); the congruence N ≡ −1 (4f) is the same condition, no new constraint. Not tested numerically. |
| K6 | class-group pigeonhole over Cl(−4ep) | §2 Remark, §6 | B | A + 1 is a property of a basis, not of a class (FRONTIER §4 item 9). |
| K7 | canonical pair II₁ ∪ I_q | §7 | one zero (3361) ≤ 10⁹ (and II₁ alone fails again at 11 119 687 681), but each line is a lottery with ≍ L(1)(log p)² expected points; for bounded b the I_q line is a fixed menu (fails under Dickson, FRONTIER §4 item 4). |
| K8 | Dirichlet GRH | §6 | bounds q and L(1,χ) (main term), not the class of a divisor of one integer. |

**Falsifier table.**
* **F1 (odd squares).** Thm 3(c): the step false at n = N² is "χ₋₄ₑ(−n″) can be +1 on a value of the form" — at a
  square both divisor criteria are empty for every (e,b). No statement here asserts a solution from a square-blind step.
* **F2 (numerator 8).** Prop 4: 8/p is the even-e half. II₁ (e = 1) and I_q on 𝔐 (q ≥ 11 odd) produce only solutions
  with an odd denominator. At 11, 17, 131, 241 every occurring level is odd. For the R₈ zeros quoted in FRONTIER §4
  item 2 (up to 6 955 940 568 721): no statement here asserts even-e positivity.
* **F3 (composites).** The theorems are claimed for primes only. Spot checks of the divisor criteria with p replaced by
  n: 4545 has **no** (II.b) hit (consistent with N_II(4545) = 0) and 15 (I.b) hits; 105 has 2 (II.b) hits and none of
  (I.b); 1465 and 3865 have hits of both kinds. Z₇ concerns U₇, on which nothing is claimed.
* **F4 (hard primes).** §7.3. The only candidate statement suggested by the data, "II₁ ∪ I_q ∌ p only for p = 3361",
  has that exception built in and is not claimed beyond 10⁹.
* **FRONTIER §4 screens.** Items 1, 2: located above. Item 4 (tied modulus): not broken — B | A + 1 has modulus B = 4eb
  tied to the form. Item 5: p is fixed throughout; the tube law averages nothing but is EVIDENCE. Items 6–7: the tube
  count is polylog and one-sided claims only. Item 8: I_q with bounded b is congruence + factorisation shape and is not
  claimed. Item 9: Cor 3.1 is the quadratic layer and is used only negatively. Item 12: no relaxation is transported.
  Item 13: no local-global step. Item 14: §7.3. Items 15–19: not engaged.

## 9. Assessment and what is left

1. The viewpoint produces a clean equivalent of ES at a prime (Thm 1) and a clean reason why the proposed global
   structures (ℤ[i], simultaneous u² + Dv², Pell cycles of ℚ(√p)) cannot carry a certificate: they are all on the
   wrong side of one genus character (Cor 3.1). The certificate lives in the non-principal genus of discriminant −4ep
   (Type II) or on a non-residue level e (Type I), and inside that genus the condition B | A + 1 is not class data.
2. The geometric form of the barrier: "a CM point within ≈ 1/(2f√(ep)) of a cusp geodesic", total admissible area
   ≍ (log p)²/√p. This is the tied modulus B2 again; no step in this note breaks it.
3. The single-field line II₁ (= S₁) is less robust than its mean suggests: a new 𝔐-zero at 1.1·10¹⁰ where the mean
   law predicts ≈ 26 points (§6). Eventual positivity of II₁ on 𝔐 is open, with threshold now > 11 119 687 681.
4. Possibly useful by-products (Assessment): (a) the tube law gives a one-line main term κ·L(1,χ₋₄ₑₚ)(log p)² per
   level with κ ≈ 0.089 at e = 1, and Dirichlet GRH bounds it below; a derivation of κ (and of the analogous constant
   for I_e, where the lattice ℤ[√−e] is fixed and only the hypercycle moves) was not attempted. (b) Type I at a fixed
   level is a *p-independent* table of progressions, with the least non-residue supplying the first admissible level;
   the I_q line had 1 234 zeros in 𝔐 up to 10⁸ and may be worth a census of its own. (c) The CF shape theorem gives an
   O(log A) per-modulus test and an upper bound #{even i : a_{i+1} ≡ 3 (4)} for Type II solutions at modulus A.
5. Not done: a second engine for the I_q and II_e (e ≥ 2) zero counts; an explanation of the fat lower tail of N₁; composite n; any use of the Type I hypercycle;
   comparison with the earlier S₁, RAYCLASS and TRACE notes beyond the figures quoted in FRONTIER §4.

## 10. Replay

```
uv run --offline --no-project python -B scripts/z84_geom_lattice_dict.py 450          # Thm 1, 2, Prop 4, squares, F3 (≈ 1 min)
uv run --offline --no-project python -B scripts/z84_geom_lattice_probe.py cf 120      # Thm 5
uv run --offline --no-project python -B scripts/z84_geom_lattice_probe.py genus 700   # Thm 3
uv run --offline --no-project python -B scripts/z84_geom_lattice_probe.py hard 3000 20000
uv run --offline --no-project python -B scripts/z84_geom_lattice_probe.py lone data/z84/geom_lattice/lines_1e7.txt
uv run --offline --no-project python -B scripts/z84_geom_lattice_tube.py
cc -O3 -std=c11 -Wall -Wextra -Werror -o /tmp/z84_lines scripts/z84_geom_lattice_lines.c && /tmp/z84_lines 10000000 8 dump
cc -O3 -std=c11 -Wall -Wextra -Werror -o /tmp/z84_union scripts/z84_geom_lattice_union.c && /tmp/z84_union 1000000000   # ≈ 11 s, 2 GB
uv run --offline --no-project python -B scripts/z84_geom_lattice_verify.py data/z84/geom_lattice/union_1e9.txt 1000000000
cc -O3 -std=c11 -Wall -Wextra -Werror -o /tmp/z84_m1 scripts/z84_geom_lattice_m1.c && /tmp/z84_m1 2 100000000          # ≈ 2 s
/tmp/z84_m1 100000001 30000000000    # ≈ 9 min; (3e10,6e10] ≈ 10 min; (6e10,1e11] ≈ 13 min
uv run --offline --no-project python -B scripts/z84_geom_lattice_q3.py 60                                  # ≈ 2 min
cc -O3 -std=c11 -Wall -Wextra -Werror -o /tmp/z84_cond scripts/z84_geom_lattice_cond.c   # stdin: primes; ≈ 1 min for [1e5,2e5]
uv run --offline --no-project python -B scripts/z84_geom_lattice_condsum.py data/z84/geom_lattice/cond_1e5_2e5.txt
```
