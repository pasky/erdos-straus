# Opus hostile cross-lab supplement review: z104 COMPLEMENT R2b (2f48e90ca..5455c767f)

Reviewer: Claude Opus (author Astra). Scope: `git diff 2f48e90ca 5455c767f`, which covers:
- the §0 relabel;
- the R2a scope corrections in §§14–15;
- the new §17 (diagonal positive representation with an adaptive label) and §18 (forced central factors with a prepaid
  residue, the only-lift lemma, the complementary identities, the 709024801 example and the effort bound);
- `scripts/z104_complement_adapt.py`.

**Verdict.** No mathematical error found and no required fixes. All §17–18 identities were re-derived by hand. The GRH
input in §18 is correctly stated and genuinely needed. The single-candidate lemma, the necessary condition n | 4pu²+1
and the effort bound O(X^{1−δ/2+o(1)}) are correct.

The 709024801 hit and all §17 examples were verified independently. The §17 misses at 3361 and the 13441 control were
reproduced by an independent engine that uses a different enumeration.

Scope is correctly stated throughout: forcing centrality and the prepaid class is attainable, but payment is confined to
a power-sparse set, and "retire as universal candidate" follows. Proposed triage: §18's effort bound joins §§14–15 as
BARRIER-SCOPED (same root cause, the central-factor cone count). No CLAIMED content.

## 1. R2a scope corrections

* "log-power saving" ✓.
* "all primes W ≤ p^.02" ✓.
* The §0 Review line cites R2 ✓.
* My optional strengthening of the §16 small misses was not applied. That is fine (optional).

## 2. §17 audit

* **Products and divisibilities.** DE − p² = mn(bd−ac)² = mnh² ✓. p+D = md(a+d) + nc(b+c) = mnh·y ✓, and similarly
  p+E = mnh·x ✓.
* **Payment identity.** Multiplying: 16Q²h²xy = 4Qhp(x+y) + 4Qh², so 4Qhxy = p(x+y) + h ✓. Hence
  1/(Qhx) + 1/(Qhy) + 1/(pQxy) = 4/p ✓.
* **(19).** b(a+d) − a(b+c) = h gives bnv − amu = 1 ✓, and H = (p+E)/(mn) = hx ✓.
  Converse: with d = nhv − a and c = mhu − b we get bd − ac = h(bnv − amu) = h and
  mad + nbc = mnh(av+bu) − ma² − nb² = p ✓. So (19) with c,d > 0 is equivalent to (17)–(18).
* **Exhaustive bounds.** D/p lies strictly between c/b and d/a. The band (1/3, 1/2) therefore gives:
  - c < b/2, hence b ≥ 3;
  - ma²/3 < mad < p;
  - h ≤ a+d gives (b−1)d ≤ a(c+1), hence d ≤ a and b < 3c+4;
  - (b−4)² < b(b−4) < 3p/n;
  - m ≤ b+c < 3b/2 and n ≤ 2a ✓.

  The script's guards are supersets (3m ≤ 5b, mu < 3b, m < 2(5+√3p)) ✓. gcd(bn, am) = 1 and m ≢ 2 (mod 4) ✓.

## 3. §18 audit

* **(20).** bD = cp + 4d(bd−ac) and cE = bp − 4a(bd−ac) ✓. DE = p² + 4n ✓.
* **Parity.** bc ≡ −1 (mod 4) because b+c ≡ 0, so n ≡ 3 (mod 4) ✓. (n,a) = (n,d) = 1 because a common prime would
  divide p > n ✓.
* **(21).** p+D = 4d(a+d) + nc(b+c) with 4 | b+c ✓.
* **Analytic input.** A prime g ≡ 3 (mod 4) with (g/p) = −1 in [p^.01, 2p^.01] needs GRH for χ₄, χ_p and χ₄χ_p
  (error √x·log²(px) = p^{.005+o(1)} against main term p^{.01}).
  - It is correctly labelled "rel. Dirichlet GRH, unrefereed", as in §10.
  - Unconditionally the interval is far below Burgess, so GRH is genuinely needed.
  - (−p/g) = −(p/g) = −(g/p) = 1 ✓, so u with 4pu²+1 ≡ 0 (mod g) exists in (g, 2g) ✓.
* **Choice of c.** 6u/5 < c < 5u/4 gives c/b ∈ (.4286, .4545) ⊂ (3/7, 12/25) ✓. The interval has length u/20 < g, so
  each g-deletion removes ≤ 1 element ✓. gcd(b,c) = gcd(4u,c) = 1 ✓.
* **(22).** a is a unit mod b and the d-step c is a unit mod b; symmetrically mod c; and 4u is a unit mod g since
  g < u < 2g ✓.
  - In the g-class, −a(b+c) = 1, so a ≡ −1/(4u) and d ≡ 1/(4u), giving 4ad ≡ −1/(4u²) ≡ p ✓. Since g ∤ bc, g | n ✓.
  - The root t* ≍ √p/u is ≫ the step u²g ≪ p^{.03}, so a,d > 0 and both are ≍ √p ✓.
  - n ≪ u·g·√p ✓. D/p lies between c/b and d/a = c/b + 1/(ab) ✓.
* **Only-lift lemma.** n′ − n = 4g(a′c + bd) ≥ 4g·max(ac,bd) ≥ 2g(a+d) > a+d ✓. The same holds with step bc and no
  prepaid g ✓. So for each (b,c) the chosen t is the only possible payer ✓.
* **Complementary identities.**
  - pbc + 1 = T² + n(bc)², using T² = 1 + 4abcd ✓.
  - 2bc(a+d) − (b+c)T = (b−c)(ac−bd) = c − b ✓.
  - (b+c)²(pbc+1) − (b−c)² = 4bc(4pu²+1) ✓. So n | 4pu²+1 is necessary when (n,bc) = 1 ✓.
  - 4pu² + 1 = (a+d)(b²d+c²a) + 4u²nbc: the difference reduces to (bd−ac)² − 1 = 0 ✓.

  The note correctly states that no reverse implication is used.
* **Effort bound.** In the band:
  - a² < 3p/m and c² < p/(2n), so ac < √3·p/√(mn) ≤ √3·p·X^{−δ/2} when max(m,n) ≥ X^δ ✓;
  - bd = ac + 1, m | b+c and n | a+d, each with X^{o(1)} choices, and then p is determined ✓;
  - so the count is X^{1−δ/2+o(1)}. With h ≤ X^κ it becomes X^{1−δ/2+κ} ✓;
  - the forced step has n ≥ g ≥ p^.01, giving O(X^{.995+o(1)}) paid inputs ✓.

  This scope is diagonal h=1 (or small h) only, not arbitrary adaptive Q. Stated correctly.

## 4. Replays (total ≈ 3 s)

* **Author script** (1.6 s) reproduces the prepaid hits at 13441 (g=11, n=11) and 709024801, and the probe counts and
  hits:
  - 13441: (38,47,21,17), (m,n) = (4,11);
  - 38329: h=3, Q=69;
  - 56809: Q=94;
  - misses at 3361, 5569, 9601, 35809 and 169369.
* **Independent §18 forward engine** at 709024801 (sympy; prime and hard class confirmed).
  - It enumerates all primes g ≡ 3 (mod 4) below 100 with (g/p) = −1, all u, and all admissible c. It brute-forces t
    along the whole Bezout line with no CRT shortcut, keeping the largest t satisfying (22) below the root.
  - Exactly one payment: g=19, u=33, b=91, c=41, a=19818, d=8929, n=323 = 17·19, (a+d)/n = 89. The triple
    (570678015, 257118982, 322095150597722907240510) is exact (Fraction).
  - All three complementary identities and n ≡ 3 (mod 4) were asserted on every candidate.
  - As the note says, g=19 lies outside the asymptotic interval (p^.01 ≈ 1.23).
* **§17 examples**: algebra, band and exact 4/p identity verified for 56809, 13441 and 38329 ✓.
* **Independent §17 exhaustive engine.** Loop over m, a, d with mad < p, d > a/3 and a² < 3p/m; factor p − mad = nbc
  completely; test h > 0, 2c < b, (18), 4 | mn and the band.
  - 3361: no hit ✓.
  - 13441 (control): exactly the note's (38,47,21,17,4,11,h=1) ✓.
  - 5569, 9601, 35809 and 169369 were not independently re-run, to keep within budget.

## 5. Optional edits

1. §0/triage: list the §18 effort bound with §§14–15 as BARRIER-SCOPED (one FRONTIER §6 line: "central-factor exits
   with small Q or power-sized diagonal labels pay only density-zero / power-sparse sets").
2. §17 replay text: the loop guards are deliberately looser than the proved bounds (3m ≤ 5b, mu < 3b). Say "superset of
   the proved range" so a reader does not think the bounds are tight.
3. §18: state explicitly that the effort bound uses the band 3/7 < D/p < 12/25, which the cone inequalities need.

## 6. Not checked

* No literature/priority search.
* No independent re-run of the §17 misses beyond 3361.
* The GRH prime count in short intervals with two characters was taken as standard.
