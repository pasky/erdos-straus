Result: ES(p) at a prime p is exactly "some positive definite binary form [A,B,C] with 4e | B, e | C has (disc = −4ep and B | A+1) or (disc = −4e and B | A+p)"; this dictionary locates F1/F2 exactly and gives a continued-fraction shape theorem and a marked-CM-point ("hypercycle") picture; censuses of the two single-lattice lines II₁ (disc −4p; this is S₁ of `Z60_RAYCLASS.md`) and I_q (disc −4q, q = least non-residue) find a new 𝔐-zero 11 119 687 681 of II₁; no forcing mechanism was found — every geometry-of-numbers route tested ends at the tied-modulus barrier B2.            Label: PROVED (Thms 1–3, 5; Props 4, 6; elementary) + CERTIFIED (censuses §7) + EVIDENCE (§6) + Assessment (§8–9). **Not a proof of ES; nothing here is CLAIMED.**
Scope: Claimed: the equivalences of §2–§5 for primes p ≥ 5 (Thm 3 and Cor 3.1 for p ≡ 1 (4) only); the finite censuses of §7 with the stated engines and ranges; §6 as EVIDENCE only. Not claimed: ES(p) for any new p; eventual positivity of II₁, I_q or II₁ ∪ I_q; anything at composite n beyond the listed spot checks; novelty of the ingredients — the Type I/II parametrisation is Elsholtz–Tao's, II₁(p) ≠ ∅ ⟺ S₁(p) > 0 exactly (S₁ = #{4abc = a + b + pc}, `Z60_RAYCLASS.md` l. 10, with (a,b,c) = (b,d,f)), the L(1,χ)(log p)² law for S₁ and the low L-values at its zeros are already in `Z60_RAYCLASS.md` §5 (§6 below is a replication on another sample), and Thm 2(II) is the norm form quoted in FRONTIER §4 item 4. The lane was lightly primed; other overlaps are possible.
Review: cross-model (data/z84/xreview/REVIEW_GEOM_LATTICE_R1_ASTRA.md) — request-changes; all findings addressed in this revision (§11)
Triage: NULL (mechanism) / DATA (§7.2: new 𝔐-zero 11 119 687 681 of the single-field line II₁ = S₁)
STATUS delta: none for §1; datum offered to the orchestrator for wherever the S₁ census is quoted (FRONTIER §4 item 14): "S₁ on 𝔐: 27 zero primes ≤ 10¹¹, last 11 119 687 681 (`notes/z84/GEOM_LATTICE.md` §7.2; CERTIFIED: two engines to 10⁹, one table-free engine on (10⁹, 10¹¹], the new zero re-verified by two further independent checks); a claim 'S₁(p) > 0 for p > P in 𝔐' needs P ≥ 11 119 687 681."

# GEOM_LATTICE — binary forms, ℤ[√−ep], ℤ[√−q] and continued fractions at one prime (z84, lane 7)

Notation. p ≥ 5 is prime; a *solution* is (x,y,z) ∈ ℕ³ with 4/p = 1/x + 1/y + 1/z. Exactly one or exactly two of
x, y, z are divisible by p (none: 4xyz = p(xy+yz+zx) forces p | xyz; three: 4 = sum of three unit fractions ≤ 3).
**Type I** = exactly one, **Type II** = exactly two. [A,B,C] is the form AX² + BXY + CY², disc = B² − 4AC.
𝔐 = {1,121,169,289,361,529} mod 840. q = q(p) is the least prime quadratic non-residue of p.

## 1. What was done, in one screen

* **Dictionary (PROVED, §2).** Both solution types are one statement about a binary lattice:
  a form [A,B,C] with 4e | B > 0, e | C, and **B | A + 1** (disc −4ep, Type II) or **B | A + p** (disc −4e, Type I).
  Elementary shell form: ES(p) ⟺ ∃ e,b,d ≥ 1: m = 4ebd − p > 0 and (m | b + d or m | 4eb² + 1).
* **F1 located (PROVED, §3).** Both divisor criteria die at odd squares by one mechanism, the odd character χ₋₄ₑ at −1.
  At a prime p ≡ 1 (4) it becomes: Type II moduli A satisfy A ≡ 3 (4) and (A/p) = −1; Type I levels e satisfy
  (e/p) = −1. Consequently (Cor 3.1) a representation p = u² + Dv² kills Type I level D, odd Gaussian norms are never
  a modulus A, and the complete-quotient denominators of √p are neither a modulus A nor a level e. These exclude
  specific numbers in specific roles, not every use of ℤ[i] or ℚ(√p).
* **F2 located (PROVED, §4).** 8/p ⟺ a 4/p solution of **even normalised level** e. A hit with odd *parameter* e can
  have even normalised level eγ² (II₁ at 1801, I₁₁ at 1009), so neither line below is 4-specific as a whole.
* **CF shape (PROVED, §5).** At a fixed modulus A the Type II solutions are exactly the even Euclid steps of (A, −p mod A)
  with next partial quotient ≡ 3 (mod 4) and a unimodular identity. Size arguments see the first condition and are
  blind to the second.
* **Hypercycle picture (PROVED, §6).** A Type II solution is a *congruence-marked* CM point of disc −4ep (4e | B, e | C)
  at hyperbolic distance arcsinh(1/(2f√(ep))) from the geodesic (−1/(2f), ∞). EVIDENCE (replicating
  `Z60_RAYCLASS.md` §5): N₁(p) ≈ 0.089·L(1,χ₋₄ₚ)(log p)² in the mean; the zeros are far commoner than this mean suggests.
* **Censuses (CERTIFIED, §7).** II₁: 231 zero primes p ≡ 1 (4) up to 10⁹, 26 of them in 𝔐 (last 18 133 369); on 𝔐
  up to 10¹¹ there is exactly one more, the **new zero 11 119 687 681** (≡ 361 mod 840; rescued by I₁₃). II₁ ∪ I_q:
  the only zero p ≡ 1 (4) up to 10⁹ is **3361**. II₁ holds at all 14 (★)-zero primes and at the listed large hard
  primes (including 3 153 419 441 929 and 3 189 177 846 574 333 650 961); it fails at 37, 193, 1621 and 3361.
* **Assessment (§8–9).** No pointwise forcing mechanism. Every route reduces to "a marked CM point in a region of
  area ≍ (log p)²/√p" — polylogarithmically many Voronoi cells, the same power scale as one cell — i.e. a hole
  problem: B2/B3 in geometric clothes.

## 2. The dictionary

**Theorem 1 (PROVED).** Let p ≥ 5 be prime.

*(II)* The Type II solutions are exactly the triples (ebd, p·ebf, p·edf) with e,f,b,d ≥ 1 and
pf + b + d = 4efbd (unique up to b ↔ d if gcd(b,d) = 1 is imposed). The following are equivalent:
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
4eb(pf + b) − p(4efb − 1) = p + 4eb², so A = 4efb − 1 (prime to 4eb) divides p + 4eb². (II.b ⇒ II.a): let
As = p + 4eb², A = 4ebf − 1 (f ≥ 1). Then p + s = 4eb(fs − b), so d := fs − b ≥ 1, p + s = 4ebd, b + d = fs, hence
pf + b + d = f(p + s) = 4efbd. (II.d ⇒ II.a): A = 4efb − 1, and the cofactor A′ is positive and ≡ −1 (mod 4ef) because
AA′ ≡ 1 and A is a unit; write A′ = 4efd − 1 and reverse the identity (so (II.d) and (II.b) hold with the same A,
b = (A + 1)/(4ef)). (II.b ⇔ II.c): take B = 4eb, C = es; disc = 16e²b² − 4eAs = −4e(As − 4eb²).

(I) Write 4/p = 1/X + 1/Y + 1/(pZ), p ∤ XY: 4XYZ = pZ(X + Y) + XY. Put g = gcd(X,Y), X = gb, Y = gt:
4gbtZ = pZ(b + t) + gbt, so bt | pZ(b + t), hence (p ∤ bt) bt | Z; Z = bte gives g(4ebt − 1) = pe(b + t), so e | g;
g = ed gives d(4ebt − 1) = p(b + t). Conversely such (e,b,t,d) give a solution, and p ∤ ebdt: if p | bte then
gcd(p, 4ebt − 1) = 1 forces p | d, and p | d makes all three denominators multiples of p, which is impossible; so it is
Type I. Since p ∤ d, p | 4ebt − 1; write 4ebt − 1 = pk, so dk = b + t. (I.a ⇒ I.b): k(4ebd − p) = 4eb(b + t) − pk =
4eb² + 1, so m := 4ebd − p works. (I.b ⇒ I.a): mk = 4eb² + 1, m = 4ebd − p (d ≥ 1) give pk + 1 = 4eb(kd − b), so
t := kd − b ≥ 1 and dk = b + t. (I.b ⇔ I.c): B = 4eb, C = ek, A = m. (I.a ⇒ I.d): (4ebd − p)(4etd − p) =
4ed[4ebtd − p(b + t)] + p² = p² + 4ed², j = d (and p ∤ ed). (I.d ⇒ I.a): m = 4ejb − p with b ≥ 1; as gcd(p, 4ej) = 1,
m is a unit mod 4ej and the cofactor m′ ≡ p²/m ≡ −p, so m′ = 4ejt − p with t ≥ 1; mm′ = p² + 4ej² gives
4ejbt − p(b + t) = j, so j | p(b + t) and, as gcd(p, j) = 1, j | b + t; with b + t = jk, 4ebt − pk = 1, d := j.
(If p | e, (I.d) degenerates to (II.b) at level e/p and is excluded.)

(Shell.) In (II), s = (b + d)/f = 4ebd − p; in (I), m = 4ebd − p. ∎

**Theorem 2 (norm identities, PROVED).** For a Type II solution 4/p = 1/x + 1/(pY) + 1/(pZ):
(4Y − 1)(4Z − 1) = 1 + 4p·YZ/x = N(1 + 2f√−ep), YZ/x = ef². For a Type I solution 4/p = 1/X + 1/Y + 1/(pZ):
(4X − p)(4Y − p) = p² + 4XY/Z = N(p + 2d√−e), XY/Z = ed². (Direct from 4xYZ = pYZ + x(Y + Z), resp.
4XYZ = pZ(X + Y) + XY.) In ideal terms: for Type II the ideal (A, 1 + 2f√−ep) of the order ℤ[√−ep] has index
A ≡ −1 (mod 4ef) (the quotient is ℤ/A via √−ep ↦ −1/(2f), consistent because A | 1 + 4ef²p; compare the form quoted
from `Z60_RAYCLASS.md` Lemma 1 in FRONTIER §4 item 4); for Type I (with p ∤ ed) the ideal (m, p + 2d√−e) of the
*p-independent* order ℤ[√−e] has index m ≡ −p (mod 4ed). These are ideal norms; no principal generator is implied.

**Remarks.** (i) Type I has a universal table: the pairs (b, m) with m | 4eb² + 1 do not depend on p; Type I at level e
holds iff p lies in one of the progressions −m (mod 4eb). (ii) *Normalised level.* In a hit of (II.b) put
γ := gcd(b,d) (= gcd(f,b), since pf = 4efbd − b − d); the same solution has normalised parameters
(eγ², f/γ, b/γ, d/γ); similarly γ = gcd(b,t) in (I.b). So the line "II_e as a divisor criterion" consists of the
solutions whose normalised level is e times a square; II₁ = {Type II solutions whose normalised level is a perfect
square}, and II₁(p) ≠ ∅ ⟺ S₁(p) > 0. (iii) Verification: `scripts/z84_geom_lattice_dict.py 450` — for the 85 primes
5 ≤ p < 450 all solutions of 4/p were enumerated by divisor search; the triples reconstructed from all 3747 criterion
rows (890 of (II.b), 2857 of (I.b)) are exactly the 2638 brute-force solutions, prime by prime, and both identities of
Thm 2 hold on every solution (the script exits non-zero on any mismatch).

## 3. F1: the genus obstruction, and what it does and does not exclude

**Theorem 3 (PROVED).** Let p ≡ 1 (mod 4) be prime.
 (a) In (II.b)/(II.d): A ≡ 3 (mod 4) and the Jacobi symbol (A/p) = −1. For e = 1 moreover every prime ℓ | A has
     (−p/ℓ) = +1, so A is the norm of an ideal of ℤ[√−p] and contains, to odd total multiplicity, primes ℓ ≡ 3 (4)
     with (p/ℓ) = −1.
 (b) In (I.b): the Jacobi symbol (e/p) = −1; in particular e ≥ q(p).
 (c) (F1.) For an odd square n = N², neither "n + 4eb² has a divisor ≡ −1 (mod 4eb)" nor "4eb² + 1 has a divisor
     ≡ −n (mod 4eb)" ever holds.

*Proof.* Let χ = (−e/·) (Jacobi symbol) on positive odd integers prime to e. Writing e = 2^a e′ (e′ odd), for
u ≡ −1 (mod 4e) one has (−1/u) = −1, (2/u)^a = 1 (u ≡ −1 mod 8 if a ≥ 1) and
(e′/u) = (u/e′)(−1)^{(e′−1)/2} = (−1/e′)(−1)^{(e′−1)/2} = 1; so χ(u) = −1.
(a) A ≡ −1 (mod 4eb) is prime to 2eb, and prime to p (p | A | p + 4eb² would give p | eb, but then A ≡ −1 (mod p)).
For each prime ℓ | A, −ep ≡ (2eb)² (mod ℓ), so (−ep/A) = 1. As χ(A) = −1, (p/A) = −1, and (A/p) = (p/A) since
p ≡ 1 (4). For (II.d) use the same A in (II.b). For e = 1, −p ≡ (2b)² (mod ℓ) for each ℓ | A, the ideal is
(A, 2b + √−p), and A ≡ 3 (4) forces an odd number (with multiplicity) of prime factors ≡ 3 (4), each with
(p/ℓ) = (−1/ℓ)(−p/ℓ) = −1.
(b) m | 4eb² + 1 is prime to 2eb, hence p ∤ eb (else p | m), and for ℓ | m, −e ≡ (2b)^{−2}, so (−e/m) = 1. Since
m ≡ −p (mod 4eb): (−1/m) = −1, (2/m)^a = (2/p)^a, (e′/m) = (m/e′)(−1)^{(e′−1)/2} = (−p/e′)(−1)^{(e′−1)/2} = (p/e′) =
(e′/p). So 1 = (−e/m) = −(e/p).
(c) Second criterion: every divisor m of 4eb² + 1 is prime to 2e and has (−e/m) = 1. If also m ≡ −N² (mod 4eb), then
gcd(N, e) = 1 (a common prime would divide m), and the computation of (b) with p replaced by N² gives
(−1/m) = −1, (2/m)^a = 1, (e′/m) = (−N²/e′)(−1)^{(e′−1)/2} = (N/e′)² = 1, so (−e/m) = −1, a contradiction.
First criterion: if A | N² + 4eb² and A ≡ −1 (mod 4eb), a prime ℓ | gcd(A, N) would divide 4eb², impossible; so for
ℓ | A, −e ≡ (N/2b)² (mod ℓ) and (−e/A) = 1, contradicting χ(A) = −1. ∎

The obstruction (c) concerns the two strict divisor criteria. It is not an obstruction to ES at composite squares,
which have scaled solutions of other shapes. The hypothesis p ≡ 1 (4) in (a), (b) is needed: at p = 7, I₁ holds and
II₁ has A = 11 with (11/7) = +1.

**Corollary 3.1 (PROVED; p ≡ 1 (4)).** These numbers cannot occur in these roles:
 (i) If (e/p) = +1 the level-e Type I criterion is empty. In particular e = 1; and if p = u² + Dv² with p ∤ v then
     (D/p) = +1, so every level D·□ is empty. For p ∈ 𝔐 every 7-smooth level is empty.
 (ii) An odd norm of an element of ℤ[i] is ≡ 1 (mod 4), hence is never a Type II modulus A; e.g.
     N(1 + 2fπ) = 4f²p + 4fa + 1 for π = a + ci. (Its prime factors can be ≡ 3 (4) to even powers:
     N(1 + 2(1 + 6i)) = 153 = 3²·17.)
 (iii) The complete-quotient denominators Q_i of the continued fraction of √p satisfy h² − pk² = ±Q_i for a
     convergent h/k, so the Legendre symbol (Q_i/p) = +1: no Q_i is a Type II modulus A or a Type I level e.

*Scope of the corollary.* It excludes the listed numbers in the listed roles only. It does not exclude other uses of
Gaussian coordinates or of the period of √p: e.g. √29 = [5; 2,1,1,2,10], and the partial quotient 2 is the least
non-residue and an actual Type I level (b = 1, m = 3, d = 4); Gaussian norms can be Type I levels (5 at p = 17).
What Thm 3 does say is that any certificate contains a number A or e on the χ_p = −1 side (Lemma CT of FRONTIER §4
item 1), which the norm forms x² + y² (odd values) and h² − pk² do not produce directly.

Verified on all criterion hits for p ≡ 1 (4), p < 700 (473 Type II hits, 1158 Type I hits; 777 denominators Q_i,
260 of them even): `scripts/z84_geom_lattice_probe.py genus 700`.

## 4. F2: numerator 8 is the even-normalised-level half

**Proposition 4 (PROVED).** For an odd prime p, (X,Y,Z) ↦ (2X,2Y,2Z) is a bijection from the solutions of 8/p onto
the solutions of 4/p with all denominators even, and in the normal forms of Thm 1 (gcd(b,d) = 1, resp. gcd(b,t) = 1)
all denominators are even iff e is even. Hence 8/p is soluble iff (I.b) or (II.b) holds with some even parameter e.

*Proof.* If e is odd and ebd, ebf, edf are all even, two of b, d, f are even; gcd(b,d) = 1 forces f even and exactly
one of b, d even, so pf + b + d is odd but 4efbd is even. If e is odd and ebd, edt, ebt are all even, gcd(b,t) = 1
forces d even and exactly one of b, t even, so d(4ebt − 1) is even but p(b + t) is odd. Finally, a hit of (II.b) or
(I.b) with parameter e is a solution of normalised level eγ² (Remark (ii) of §2), which is even if e is; conversely a
normalised level is itself an admissible parameter. ∎

**Caution (parameter parity ≠ solution parity).** An odd parameter does not make a witness 4-specific: the
normalised level eγ² is even when γ is. On II₁, the 𝔐-prime 1801 has (e,b,d,f) = (1,2,228,10)
(1801·10 + 2 + 228 = 4·10·2·228), all three denominators even; on I_q, the 𝔐-prime 1009 (q = 11) has
(e,b,t,d) = (11,4,86,6) (6·(4·11·4·86 − 1) = 1009·90), all even. Both halve to solutions of 8/p. So the lines II₁ and
I_q are not 4-specific; the 4-specific witnesses are exactly those of **odd normalised level**. (The last output line
of `z84_geom_lattice_lines.c` counts primes with no odd-*parameter* hit; it is not a parity-of-solution statistic.)

Numerator 4 thus enters as "4e | B with the normalised level allowed to be odd". Verified at all 85 primes < 450:
the halved all-even triples reconstructed from the criterion rows are exactly the brute-force solution sets of 8/p.
At p = 11, 17, 131, 241 (8/p insoluble) the parameters that occur are II: {1,3}, {1}, {1,3,11,33}, {1,3} and
I: {1,3}, {3,5}, {1,3,5,11,33,41}, {7,11,31,33,63}, and — necessarily — every normalised level is odd.

## 5. The continued-fraction shape of a Type II solution

Fix A ≡ 3 (mod 4), p ∤ A, ρ := (−p) mod A. Euclid: r₋₁ = A, r₀ = ρ, r_{i−1} = a_{i+1}r_i + r_{i+1};
f₋₁ = 0, f₀ = 1, f_{i+1} = a_{i+1}f_i + f_{i−1}. Then ρ/A = [0; a₁, a₂, …, a_n], ρf_i ≡ (−1)^i r_i (mod A) and
f_i r_{i−1} + f_{i−1} r_i = A.

**Theorem 5 (PROVED).** The triples (e,f,b) with gcd(f,b) = 1, 4efb = A + 1 and pf + b ≡ 0 (mod A) — i.e. the Type II
solutions with modulus A = 4Y − 1, in normalised parameters — are exactly (e,f,b) = ((a_{i+1} + 1)/4, f_i, r_i) for the
even indices i ≥ 0 with r_i ≥ 1 and

  a_{i+1} ≡ 3 (mod 4)  and  f_i r_i − f_i r_{i+1} − f_{i−1} r_i = 1   (r_{i+1} := 0 after the last step).

Equivalently (for i ≥ 2) the two tails are complementary Farey neighbours:
[0; a_i, …, a₁] + [0; a_{i+2}, …, a_n] = 1 − 1/(f_i r_i) (empty tail = 0). In particular there are at most
#{even i : a_{i+1} ≡ 3 (4)} such solutions for a given A, found in O(log A) arithmetic steps, and for numerator 8 the
central quotient must be ≡ 7 (mod 8).

*Proof.* (⇐) A = f_i r_{i−1} + f_{i−1} r_i = a_{i+1} f_i r_i + f_i r_{i+1} + f_{i−1} r_i = (a_{i+1} + 1) f_i r_i − 1;
ρ f_i ≡ r_i for even i gives pf_i + r_i ≡ 0; and the identity gives gcd(f_i, r_i) = 1. (⇒) ρf − b = At with
fb = (A + 1)/(4e) < A/2, so |ρ/A − t/f| = b/(Af) < 1/(2f²); gcd(t,f) divides b and f, so it is 1, and by Legendre's
theorem t/f is a convergent, lying below ρ/A, hence of even index i (i = 0 included), f = f_i, b = r_i. Then
(4e − a_{i+1}) f_i r_i = f_i r_{i+1} + f_{i−1} r_i + 1 ∈ [1, 2f_i r_i − 1] (using r_{i+1} ≤ r_i − 1, f_{i−1} ≤ f_i − 1
for even i, and f_i + r_i ≥ 2), so 4e − a_{i+1} = 1 and the identity follows. ∎

Verified exhaustively for all primes p < 120 and all A ≡ 3 (4), A < 4p (1560 moduli, 215 triples, 0 mismatches):
`scripts/z84_geom_lattice_probe.py cf 120`. Examples (`data/z84/geom_lattice/hard_primes.txt`): p = 409, A = 7:
4/7 = [0;1,1,**3**]; p = 3 153 419 441 929, A = 289 343: [0;4520,1,**63**] (normalised e = 16, f = 4521, b = 1).

**What this says about size arguments.** The lattice Λ_A(p) = {(f,b) : pf + b ≡ 0 (A)} has determinant A, and a
solution is a vector in the open positive quadrant with fb | (A + 1)/4. The Euclidean algorithm (not Minkowski's
symmetric-body theorem by itself) lists the positive-quadrant vectors of small product, and a_{i+1} ≥ 3 is a size
statement; the solution condition is the exact unimodular identity above, an arithmetic condition on the two tails of
the expansion. Λ_A(n) is defined verbatim for every n, so a size-only argument is square-blind and numerator-blind
(F1, F2); it must be supplemented by Thm 3 and by the identity, which is the lottery.

**Type I analogue (immediate from (I.b)).** Fix g ≡ 0 (mod 4) and m > 1 with m ≡ −p (mod g), gcd(m, g) = 1, and let
b₀ ∈ [1, m − 1] solve g·b₀ ≡ −1 (mod m) (a Bézout cofactor of the pair (g, m)). Then (I.b) holds with 4eb = g and this m
iff some b ≡ b₀ (mod m) with b ≥ 1 satisfies 4b | g. (m = 1 cannot occur for p ≡ 1 (4).)

## 6. Marked CM points on hypercycles; the mean law and its limits

**Proposition 6 (PROVED).** Attach to a form [A,B,C] of discriminant −Δ the CM point z = (−B + i√Δ)/(2A) ∈ ℍ.
 (II) A Type II solution at level e is the same as a form of discriminant −4ep **with the marking 4e | B > 0, e | C**
      and an integer f ≥ 1 with A − fB = −1; for such a form (Re z + 1/(2f))/Im z = −1/(2f√(ep)), i.e. z lies to the
      left of the geodesic from −1/(2f) to ∞ at hyperbolic distance arcsinh(1/(2f√(ep))) from it.
 (I) A Type I solution at level e is the same as a form of discriminant −4e with the marking 4e | B > 0, e | C and an
      integer d ≥ 1 with A − dB = −p; then (Re z + 1/(2d))/Im z = −p/(2d√e): a translate of one of the h(−4e) fixed
      CM points of discriminant −4e lies at distance arcsinh(p/(2d√e)) from the geodesic from −1/(2d) to ∞.
(Compute Re z + 1/(2f) = (A − fB)/(2fA) = −1/(2fA) and Im z = √(ep)/A; similarly for (I).)

**The marking is essential.** The hypercycle condition alone is A − fB = −1 and does not imply 4e | B, e | C. At
p = 3361, e = f = 1 the primitive form [5, 6, 674] has discriminant −13444 = −4·3361 and A − B = −1, so its CM point
lies exactly on the hypercycle, but 4 ∤ 6 and II₁(3361) = ∅. Any geometric count must be made on the marked forms
(a congruence condition modulo 4e, i.e. on a congruence cover), not on arbitrary CM points of the modular surface.

**Heuristic (Assessment).** Integrality of A − fB makes the admissible region a tube
{−3/2 < (1 + 2f Re z)√(ep)/Im z < −1/2} of hyperbolic area (1/(2f√(ep)))·log(y_max/y_min) for each f. Summing over f
(with multiplicity, truncations and the local density of marked forms left unspecified) and multiplying by the
density ≍ h(−4ep) ≍ √(ep)·L(1,χ₋₄ₑₚ) of CM points suggests a count ≍ L(1,χ₋₄ₑₚ)(log p)²: polylogarithmically many
Voronoi cells of area ≍ 1/h. No pointwise estimate is proved, on any cover.

**Mean law for II₁ (EVIDENCE; replication).** `Z60_RAYCLASS.md` §5 already proposes ≍ L(1,χ₋₄ₚ)(log p)² for S₁ and
measures Spearman +0.875 with L(1,χ₋₄ₚ) on 7254 primes in [10⁶, 1.2·10⁶], and low L at the S₁-zeros. The following
uses a different statistic and samples and agrees with it. Let
N₁(p) = #{(b,A) : b(4b − 2) ≤ p, A | p + 4b², A ≡ −1 (mod 4b)} (rows of (II.b) at e = 1 on the side b ≤ d). On random
primes p ≡ 1 (4) (`scripts/z84_geom_lattice_tube.py`, `data/z84/geom_lattice/tube_calibration.txt`; L(1,χ₋₄ₚ) by Euler
product over primes < 20 000):

| range | n | mean N₁ | Pearson corr(N₁, L(1,χ)) | κ = ΣN₁ / Σ L(1,χ)(log p)² | rms residual | √mean |
|---|---|---|---|---|---|---|
| [10⁵, 2·10⁵] | 250 | 16.37 | 0.855 | 0.0895 | 5.32 | 4.05 |
| [10⁶, 2·10⁶] | 250 | 22.26 | 0.864 | 0.0894 | 6.51 | 4.72 |
| [10⁷, 2·10⁷] | 120 | 31.93 | 0.891 | 0.0879 | 8.15 | 5.65 |

κ is a fitted constant (not derived). The 115 II₁ zeros in (10⁵, 10⁷] have median L(1) = 0.495 (max 0.966), against
median 1.141 for 2000 random primes; 84 of the 115 lie below the control 10 % quantile 0.604
(`scripts/z84_geom_lattice_probe.py lone`). All of this averages over p and says nothing about a given prime.

**The mean does not predict the zeros (EVIDENCE; a caution).**
 * *A score using the full splitting pattern.* Put E(p) := Σ over the same (b,f) region of
   ∏_{ℓ | 4fb−1} [(−p/ℓ) = +1]·2/(ℓ − 1) over squarefree A = 4fb − 1 (a heuristic score; it omits non-squarefree A,
   which N₁ counts). On all 4194 primes p ≡ 1 (4) in [10⁵, 2·10⁵] (`scripts/z84_geom_lattice_cond.c`,
   `data/z84/geom_lattice/cond_1e5_2e5_summary.txt`): Pearson corr(N₁, E) = 0.835, means 15.75 vs 13.59; there are 16
   zeros against Σ_p e^{−E(p)} = 1.39, and 4 zeros among the 1282 primes with 8 ≤ E < 12 (mean N₁ = 10.2;
   Σ e^{−E} = 0.10). Against this specific heuristic, zeros are about ten times too frequent in this window.
 * *The new zero.* p = 11 119 687 681 has L(1) ≈ 0.55 and fitted mean ≈ 26, while 60 random 𝔐-primes near 1.1·10¹⁰
   have mean N₁ = 34.4 and minimum 15 (`data/z84/geom_lattice/q3_stats.txt`). This is one zero found by exhaustive
   search of 1.3·10⁸ primes, not a measured zero frequency; a proper benchmark would sum e^{−μ_p} over the searched
   population with a calibrated μ_p, which was not done.
 * *Genus parameter (e = 1).* By Thm 3(a), A contains a prime ℓ ≡ 3 (4) with (p/ℓ) = −1; let q₃(p) be the least such
   ℓ. At the 27 𝔐-zeros q₃ takes the values 11 (8 times), 19 (4), 23 (4), 31 (5), 43 (3), 47 (2), 59 (the new zero: p
   is a square modulo every prime ≡ 3 (4) below 59), against median 11, 90 % quantile 31, 99 % quantile 59 on 5000
   random 𝔐-primes. Elevated at the zeros, but on the 60 controls the ratio N₁/fitted mean is 0.88, 0.92, 0.81 for
   q₃ < 12, 12–24, ≥ 24 (n = 30, 25, 5): a mild effect on the mean.
 * *2-adic closeness.* The new zero has 2¹¹ | p − 1. On 25 random 𝔐-primes near 1.1·10¹⁰ each with 2^k ‖ p − 1,
   k = 3, 7, 11, mean N₁ = 37.5, 35.7, 34.8 (s.e. 2.4, 2.0, 2.7): no effect detected at this sample size
   (`scripts/z84_geom_lattice_q3.py v2`, `data/z84/geom_lattice/v2_stats.txt`).
 The lower tail of N₁ is therefore fatter than Poisson with the tested means, plausibly because solutions arrive in
 clusters; this was not analysed. "Expected number of zeros above X" computed from a mean law alone should not be
 relied on for these lines.

**What Dirichlet GRH adds (CONDITIONAL; Assessment).** `notes/z84/LIT_SCOUT.md` §2 (on main) records GRH for Dirichlet
L-functions as Lean-checked (Alpöge 2026; statement and kernel checks by Sutherland; unrefereed; "PROVED rel. GRH for
Dirichlet L-functions" in the campaign's labels). This lane did not inspect that proof, and none of the deductions
below is formalised. Relative to it: (i) q(p) < (log p)² (Lamzouri–Li–Soundararajan, Cor 1.1), so the I_q lattice
ℤ[√−q] has determinant < (log p)²; (ii) L(1,χ₋₄ₚ) ≥ (1 + o(1))·π²/(12e^γ log log p) (Littlewood), so the *fitted model*
κ·L(1,χ)(log p)² is ≫ (log p)²/log log p. This bounds the model, not N₁(p); L(1) may still be small (of order
1/log log p); and by the previous paragraph the model does not control zeros. The count of marked CM points in the
tubes concerns the finest scale of their distribution and fluctuations, which L(1,χ) does not see. (Whether
conditional small-scale equidistribution results reach area p^{−1/2+ε} is recalled from the literature, not verified.)

## 7. Censuses (CERTIFIED)

Lines: **II_e** = (II.b) at fixed parameter e; **I_e** = (I.b) at fixed e; **I_q** = I_e at e = q(p).
Search ranges are complete: for II, b ≤ d gives p = 4ebd − (b + d)/f ≥ b(4eb − 2); for I, a solution has a
representative with b ≤ t, x = ebd ≤ 3p/4 (and then b ≤ (p + 1)/(2e)).

### 7.1 All primes p ≡ 1 (mod 4)

`scripts/z84_geom_lattice_lines.c` (32-bit SPF table), `data/z84/geom_lattice/lines_1e7.txt`, `lines_1e8.txt`:

| line | zeros ≤ 10⁷ (of 332 180) | last | in 𝔐 (of 20 513) | last in 𝔐 | zeros ≤ 10⁸ (of 2 880 504) | in 𝔐 (of 179 468) |
|---|---|---|---|---|---|---|
| II₁ (= S₁) | 160 | 8 841 673 | 25 | 6 193 441 | 203 (last 85 047 253) | 26 (last 18 133 369) |
| II₂ | 2 380 | 9 933 437 | 148 | 9 451 009 | 5 637 | 268 |
| II₃ | 8 497 | 9 995 669 | 781 | 9 995 329 | – | – |
| II₄ … II₈ | 20 982; 30 172; 47 778; 63 321; 73 276 | – | 2 329; 891; 2 473; 8 342; 5 614 | – | – | – |
| I_q | 429 | 9 971 641 | 318 | 9 971 641 | 1 430 (last 99 756 409) | 1 234 |
| II₁ ∪ I_q | 1 | 3361 | 1 | 3361 | 1 (3361) | 1 |
| ⋃_{e ≤ 8} II_e | 0 | – | 0 | – | (e ≤ 2: 3 zeros, last 31 081) | – |

The II₁ row to 10⁷ reproduces the S₁ figures quoted in FRONTIER §4 item 14 (160 zeros, 25 in 𝔐, largest 8 841 673;
zeros at 37 and 1621), as it must. The I_q line and the union are, to this lane's knowledge, new data.

`scripts/z84_geom_lattice_union.c` (independent odd-only 16-bit SPF table), `data/z84/geom_lattice/union_1e9.txt`:
among the 25 423 491 primes p ≡ 1 (4), p ≤ 10⁹ (1 587 581 in 𝔐), II₁ has **231** zeros (last 970 272 097), **26** in 𝔐
(last **18 133 369**); I_q holds at 230 of the 231 (explicit witnesses (x,b) in the file), the exception being **3361**.

Independent checks: (i) `scripts/z84_geom_lattice_verify.py` re-derives II₁ = 0 at all 231 listed primes with a
separate Python engine (Miller–Rabin + Pollard ρ) and verifies all 230 I_q witnesses with exact fractions (this checks
the listed entries, not the completeness of the list); (ii) the 26 𝔐-zeros and the prime count 179 468 are reproduced
by the table-free engine of §7.2; (iii) p = 3361: an exhaustive Python search gives Type II parameters {5, 29} only
(the two solutions listed in FRONTIER §4 item 14) and Type I parameters {13, 17, 26, 29, 51, 55, 79, 101, 113, 173}, so
neither e = 1 nor e = q = 11 occurs; (iv) the cross-review reproduced `lines_1e7`, `lines_1e8` (before the relabelling
of their last line), `union_1e9` and `m1_2_1e8` byte for byte. *Completeness* of the zero lists outside 𝔐 rests on the
two table engines (lines.c to 10⁸, union.c to 10⁹), which share the divisor-test code; the I_q and II_e (e ≥ 2) zero
*counts* rest on lines.c alone.

**Reading (honest size of the evidence).** In (10⁸, 10⁹] every II₁ zero lies outside 𝔐 and is rescued by the classical
congruence identities (q ∈ {2, 5}, b = 1). On 𝔐 only the II₁-zero primes test the union (27 up to 10¹¹, all but 3361
rescued by I_q), and I_q fails at about 1.5 % of 𝔐-primes ≤ 10⁷ (more at small p), so "one common zero" is what
independence predicts. The union statement is a census, not evidence of a complementarity mechanism.

### 7.2 II₁ (= S₁) on 𝔐 up to 10¹¹

`scripts/z84_geom_lattice_m1.c` (no table: deterministic Miller–Rabin, trial division, Pollard ρ), files
`data/z84/geom_lattice/m1_*.txt`:

| range | 𝔐-primes tested | II₁ zeros |
|---|---|---|
| [2, 10⁸] (`m1_2_1e8.txt`) | 179 468 | 26, the list below (last 18 133 369) |
| (10⁸, 3·10¹⁰] | 40 437 886 | 1: **11 119 687 681** |
| (3·10¹⁰, 6·10¹⁰] | 38 248 673 | 0 |
| (6·10¹⁰, 10¹¹] | 49 805 192 | 0 |

So II₁ has exactly **27** zeros among the 128 671 219 primes of 𝔐 up to 10¹¹ (as a check, π(10¹¹)/32 ≈ 128 689 213),
the last being 11 119 687 681 ≡ 361 (mod 840). Coverage: ≤ 10⁹ two independent engines (§7.1 and this one);
(10⁹, 10¹¹] this engine only (the cross-review replayed a window around the new zero, not the full ranges). The new
zero itself does not depend on completeness: it was re-verified by the Python engine (all b ≤ 52 725, no admissible
divisor) and again, independently, by the cross-review. It has q = 13 and the I₁₃ witness b = 11, m = 899,
d = 19 440 015, x = 2 779 922 145 (exact check), so it is not a zero of II₁ ∪ I_q. The 27 zeros: 3361, 7681, 31081,
51361, 58321, 88729, 167521, 197521, 217681, 225289, 231961, 285121, 290761, 291481, 370801, 704449, 711649,
1 093 681, 1 312 921, 1 456 921, 2 084 041, 2 476 321, 3 622 081, 3 888 889, 6 193 441, 18 133 369, 11 119 687 681.

### 7.3 The F4 primes

`scripts/z84_geom_lattice_probe.py hard 3000 20000`, `data/z84/geom_lattice/hard_primes.txt` (every witness checked
with exact fractions), plus exhaustive scans over the complete ranges of §7 for the entries marked ∅.

| prime(s) | II₁ | I_q |
|---|---|---|
| the 14 (★)-zero primes 409, …, 8 813 281 | all ≠ ∅ | ≠ ∅ except 102 001: I₂₃ = ∅ (all b ≤ 2217) |
| 2521, 21841, 76441, 66529, 5 101 441, 183 783 601, 2 238 327 841, 4 367 159 449, 113 035 442 521 | ≠ ∅ | ≠ ∅ |
| 3 153 419 441 929 | ≠ ∅ (b = 4, f = 18084; normalised e = 16) | ≠ ∅ (q = 41) |
| 3 189 177 846 574 333 650 961 | ≠ ∅ (b = 3, f = 9, A = 107; normalised e = 9) | ≠ ∅ (q = 13) |
| 37, 193, 1621 (named in FRONTIER §4 item 14) | ∅ | ≠ ∅: (q, x, b) = (2, 10, 1), (5, 50, 1), (2, 406, 1) |
| 3361 | ∅ | ∅ |
| 11 119 687 681 (new) | ∅ | ≠ ∅ (q = 13) |

The composite 17 401 609 and the U₇ composites are outside the scope of the prime theorems (F3 below).

## 8. Mechanisms tried, and the exact step where each fails

| # | idea | test | where it dies |
|---|---|---|---|
| K1 | short vectors in Λ_A(p) | Thm 5, exhaustive check | size finds the Euclid steps; the solution is the unimodular identity f_i r_i − f_i r_{i+1} − f_{i−1} r_i = 1, not a size condition. Square- and numerator-blind. |
| K2 | ℤ[i] as the lattice of the certificate; p = u² + Dv² | Thm 3, Cor 3.1(i),(ii) | Type I level D is empty when p = u² + Dv²; odd Gaussian norms are ≡ 1 (4) and cannot be A. Other uses of the coordinates (a, c) were not explored (fixed menus over them were already excluded by the lane brief). |
| K3 | ℚ(√p): complete quotients of the full CF period | Cor 3.1(iii) | every Q_i has (Q_i/p) = +1, so it is neither A nor e. Partial quotients and other functions of the period are not constrained by this (√29 example) and were not tested. |
| K4 | CM-point equidistribution on the tubes of Prop 6 | §6 | needs marked points on a congruence cover, in a region of ≍ L(1)(log p)² cells at power scale p^{−1/2}: a hole problem (B2/B3; FRONTIER §4 items 4, 6, 7). The fitted mean does not predict the zeros. |
| K5 | Hurwitz quaternions: 1 + 4f²p = N(1 + 2f(ai + cj)) | remark only | the norm condition N ≡ −1 (mod 4f) on a left divisor is the same congruence; whether the quaternion order adds a constraint was not worked out (no correspondence, handedness or unit bookkeeping was written down). |
| K6 | class-group pigeonhole over Cl(−4ep) | §2, §6 | the condition "B divides A + 1" is a property of a basis, not of a class (FRONTIER §4 item 9). |
| K7 | the pair II₁ ∪ I_q | §7 | one common zero (3361) ≤ 10⁹; II₁ alone fails again at 11 119 687 681. For fixed e and bounded b a line is a finite menu (FRONTIER §4 items 4, 8); at e = q(p) the level moves with p and nothing is proved either way. |
| K8 | Dirichlet GRH | §6 | bounds q and L(1,χ), i.e. the fitted mean; not the residue class of a divisor of one integer, and not the zeros. |

**Falsifier table.**
* **F1 (odd squares).** Thm 3(c): at n = N² the Jacobi symbol (−e/·) equals +1 on every divisor of N² + 4eb² and of
  4eb² + 1 that is prime to 2eb, and equals −1 on the required residue classes −1 and −N² modulo 4eb; so both strict
  criteria are empty for every (e,b). No statement here derives a solution from a square-blind step.
* **F2 (numerator 8).** Prop 4: 8/p is the even-normalised-level half. No statement here asserts positivity of a line,
  so nothing is proved about 8/p; note that nonemptiness of II₁ or I_q would *not* by itself be 4-specific (§4
  Caution). At 11, 17, 131, 241 every normalised level is odd. The R₈ zeros of FRONTIER §4 item 2 are zeros of one
  even line, not failures of 8/p, and are not engaged.
* **F3 (composites).** The theorems are claimed for primes only. Spot checks of the strict divisor criteria with p
  replaced by n (rows within the search cutoffs of `z84_geom_lattice_dict.py`, not orientation-normalised counts):
  4545 has no (II.b) row (consistent with N_II(4545) = 0) and has (I.b) rows; 105 has (II.b) rows and no (I.b) row;
  1465 and 3865 have rows of both kinds. These strict criteria are not the whole of ES at composites. Z₇ concerns
  U₇, on which nothing is claimed.
* **F4 (hard primes).** §7.3, including the misses 37, 193, 1621, 3361 of II₁ and their I_q status.
* **FRONTIER §4 screens.** 1: strict F1 above. 2: F2 in normalised form only. 3: halving is an exact bijection, not a
  numerator-uniform law. 4 (tied modulus): not broken — the modulus B = 4eb is tied to the form. 5: the exact
  criteria fix p; **all calibrations and correlations of §6 average over p** and recover no given prime. 6–7: a
  polylog *model*, no pointwise lower or two-sided bound. 8: see K7. 9: the quadratic characters of Thm 3 are
  necessary conditions, used only negatively. 10–13: no pooling across shifts, signed reflection, relaxation
  transport or local-global step. 14: §7.3. 15: the censuses are by residue class; no near-square statement
  (37 = 6² + 1 already misses II₁). 16–19: not engaged. None of this supplies an ES proof or a broad impossibility
  theorem.

## 9. Assessment and what is left

1. The viewpoint gives a clean equivalent of ES at a prime (Thm 1), the exact location of F1 (one odd character) and
   F2 (parity of the normalised level), and an exact per-modulus description (Thm 5). It gives no forcing: inside the
   admissible genus the condition B | A + 1 is not class data, and the geometric form of the problem is a hole
   problem for marked CM points at the scale of polylogarithmically many cells (B2).
2. The single-field line II₁ = S₁ is less robust than its mean suggests: a new 𝔐-zero at 1.1·10¹⁰ where the fitted
   mean is ≈ 26 (§6). Eventual positivity of S₁ on 𝔐 is open; a threshold P must satisfy P ≥ 11 119 687 681.
3. Possibly useful by-products (Assessment): (a) Type I at a fixed level is a p-independent table of progressions, with
   (e/p) = −1 as the only character condition; the I_q line (1 234 zeros in 𝔐 up to 10⁸, one engine) has no second
   census. (b) Thm 5 gives an O(log A)-step per-modulus test and the bound #{even i : a_{i+1} ≡ 3 (4)}. (c) The
   over-dispersion of N₁ (§6) is unexplained; an explanation would be needed before any zero-count heuristic for
   single-field lines is trusted.
4. Not done: a second engine for the I_q and II_e (e ≥ 2) zero counts; a full replay of (10⁹, 10¹¹] by a second
   engine; composite n; the Type I hypercycle; a derivation of κ; the quaternion correspondence of K5.

## 10. Replay

```
uv run --offline --no-project python -B scripts/z84_geom_lattice_dict.py 450          # Thm 1, 2, Prop 4, squares, F3 (≈ 1 min)
uv run --offline --no-project python -B scripts/z84_geom_lattice_probe.py cf 120      # Thm 5
uv run --offline --no-project python -B scripts/z84_geom_lattice_probe.py genus 700   # Thm 3, Cor 3.1(iii)
uv run --offline --no-project python -B scripts/z84_geom_lattice_probe.py hard 3000 20000
uv run --offline --no-project python -B scripts/z84_geom_lattice_probe.py lone data/z84/geom_lattice/lines_1e7.txt
uv run --offline --no-project python -B scripts/z84_geom_lattice_tube.py
cc -O3 -std=c11 -Wall -Wextra -Werror -o /tmp/z84_lines scripts/z84_geom_lattice_lines.c && /tmp/z84_lines 10000000 8 dump
cc -O3 -std=c11 -Wall -Wextra -Werror -o /tmp/z84_union scripts/z84_geom_lattice_union.c && /tmp/z84_union 1000000000   # ≈ 11 s, 2 GB
uv run --offline --no-project python -B scripts/z84_geom_lattice_verify.py data/z84/geom_lattice/union_1e9.txt 1000000000
cc -O3 -std=c11 -Wall -Wextra -Werror -o /tmp/z84_m1 scripts/z84_geom_lattice_m1.c && /tmp/z84_m1 2 100000000          # ≈ 2 s
/tmp/z84_m1 100000001 30000000000    # ≈ 9 min; (3e10,6e10] ≈ 10 min; (6e10,1e11] ≈ 13 min
uv run --offline --no-project python -B scripts/z84_geom_lattice_q3.py 60                                  # ≈ 2 min
uv run --offline --no-project python -B scripts/z84_geom_lattice_q3.py v2                                  # ≈ 2 min
cc -O3 -std=c11 -Wall -Wextra -Werror -o /tmp/z84_cond scripts/z84_geom_lattice_cond.c   # stdin: primes; ≈ 1 min for [1e5,2e5]
uv run --offline --no-project python -B scripts/z84_geom_lattice_condsum.py data/z84/geom_lattice/cond_1e5_2e5.txt
```

## 11. Round-1 cross-review and dispositions

`data/z84/xreview/REVIEW_GEOM_LATTICE_R1_ASTRA.md` (GPT-Astra, hostile, request-changes). It confirmed Thm 1, Thm 2,
Thm 3/F1, Prop 4 in normalised form, Thm 5 and the new zero, replayed the short checks and the censuses to 10⁹ byte for
byte, and found seven issues, all accepted:
1. *F2 misapplied to the lines* (odd parameter ≠ odd normalised level; 1801, 1009). Fixed: §1, §4 Caution, F2 bullet;
   the C output line is relabelled and the two `lines_*.txt` files regenerated.
2. *Splitting no-go overstated* (153 = 3²·17; partial quotient 2 at p = 29; element vs ideal norms; p ≡ 1 (4)).
   Fixed: Thm 3(a), Cor 3.1 restated with an explicit scope paragraph; K2, K3 reworded.
3. *Unmarked tube* ([5,6,674] at 3361). Fixed: Prop 6 restated for marked forms; heuristic and "one cell" wording
   corrected.
4. *F4 headline false at 37, 193, 1621; 102 001 certifiable; scope of "outside 𝔐"; P ≥ z.* Fixed: §1, §7.1, §7.3,
   §0 and §9.
5. *S₁ identification is exact and the L-law has a precedent in `Z60_RAYCLASS.md` §5.* Fixed: §0 Scope, §2 Remark (ii),
   §6 (now presented as a replication).
6. *Statistics over-read; v₂ experiment not reproducible; E is a score; GRH bounds the model only.* Fixed: §6
   rewritten, `q3.py v2` and `v2_stats.txt` added, attribution per `notes/z84/LIT_SCOUT.md` §2.
7. *F3 counts lack an orientation convention.* Fixed: reported as rows within cutoffs.
Script fixes: `dict.py` (vacuous assert removed; triples reconstructed from every criterion row and compared with the
brute-force sets for 4/p and, after halving, 8/p; non-zero exit on mismatch), `probe.py` (`cf` exits non-zero on
mismatch; `genus` tests all Q_i including even ones), `lines.c` (EMAX and LIM range check; relabelled last line),
`m1.c` (header: Pollard ρ with Floyd cycle detection; certified range stated).
