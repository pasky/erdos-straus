# z91 FRESH — independent direct attack on ordinary ES (Opus lane)

```
Result: Turn-1 checkpoint. No proof/disproof. Re-derived unified forms of Type I/II at fixed p; all reduce to the (★)/B2 tie. Pivot planned.
Label: Assessment (re-derivations PROVED, elementary, known in substance)
Scope: prime p ≡ 1 (4); nothing about ES itself is claimed.
Review: none
Triage: NULL
STATUS delta: none
```

## 1. Exact forms used below (turn 1, pared and corrected in R1b)
All statements: p prime, p ≡ 1 (4), all variables positive integers. They are elementary and known in substance
(R1c is the form version of `POINTWISE_TYPEII_SPECTRAL.md` Prop 8.1); kept only because §2 uses them.
Replay: `uv run --offline --no-project python scripts/z91_fresh_check.py 1500` and `scripts/z91_fresh_forms.py`.

**R1a (Type II, level form).** The Type II solutions 4/p = 1/x + 1/(py) + 1/(pz), p ∤ x, are in bijection with triples
(m,u,v), u=y, v=z, satisfying (4u−1)(4v−1) = 4pm+1 and m | u+v and m | uv; equivalently
**d := 4u−1 divides 4pm+1, and m | u² = ((d+1)/4)².** (From m | u² and de ≡ 1 (4m): (d+1)²e ≡ d+e+2 (mod 4m) with
16m | (d+1)², so m | u+v, and uv ≡ −u² ≡ 0 (m).) Note m | uv is the integrality of x = uv/m; the weaker
4m | (d+1)² of my turn-1 text is wrong for even m. Writing m = c²δ (δ squarefree), m | u² ⟺ cδ | u ⟺
d ≡ −1 (mod 4cδ); δ = 1, m = c² gives d | 4pc²+1, d ≡ −1 (mod 4c) for every c (even or odd); c = 1 gives (★) at C = δ.
CERTIFIED (brute force): bijection with direct Type II enumeration for all primes p ≡ 1 (4), 5 < p < 400.

**R1b (Type I).** p | x: the Type I solutions are given by coprime a, b and t with 4abt = pw+1 and w | a+b
(w | t(a+b) and gcd(w,t) = 1).

**R1c (form version of R1a).** Type II(p) ⟺ ∃ δ ≥ 1 and an integral binary form [D, 2b, E] with **D > 0**,
b² − DE = −δp, b > 0, 2δ | b and **2b | D+1**. Then E > 0. Positivity of D must be imposed: D = −1 satisfies
2b | D+1 = 0 for every b, and Q₀ of §2 is such a point. Map: k = b/(2δ), c = (D+1)/(2b) ≥ 1, m = c²δ,
u = (D+1)/4 = cδk. Since D = 4cδk − 1, we have **4cδk ≡ +1 (mod D)**, and therefore D | b²+δp ⟺ D | 4δk²+p ⟺
D | 4pc²δ+1 (gcd(D, 4c²δ) = 1). CERTIFIED: same triple sets as R1a for primes p ≡ 1 (4), 5 < p < 300.

*Range lemma (PROVED, used by all checks).* In a Type II solution with u ≤ v, 4x−p ≥ 3 and
(4x−p)/(px) = 1/(pu) + 1/(pv) ≤ 2/(pu), so u ≤ 2x/(4x−p) ≤ 2x/3 ≤ p/2 (x ≤ 3p/4). Hence min(u,v) ≤ p/2 and
D = 4·min(u,v) − 1 ≤ 2p − 1. The scripts' cutoff u ≤ p+1 is therefore complete for unordered pairs.

**R2 (residue-pair form of (★)).** For d ≥ 2 with gcd(d,p) = 1 let r_d, κ_d ∈ [1, d−1] be the least positive residues
of −p and −p⁻¹ mod d (d | p+1 gives r_d = κ_d = 1). Then r_dκ_d ≡ 1 (mod d), and **(★)(p) ⟺ [∃ d: r_dκ_d = d+1 and
4 | κ_d] or [p+1 has a divisor d ≡ 3 (mod 4)]**; the second clause is the degenerate u = 1 case, where
κ_d = 1 ≠ 4C. (Solution: u = r_d, 4C = κ_d, d = 4uC−1 | p+u.) CERTIFIED: agrees with direct (★) for primes
p ≡ 1 (4) below 1500, including the (★)-zeros 409 and 577.

**R3 (all numerators).** For p ≥ 3, coprime pairs (u,B) with u | p+B and B | p+u are exactly the c = 1 Type II lines of C/p for
all C, with C = (p+u+B)/(uB) and C/p = 1/(uB) + 1/(pu) + 1/(pB). This includes degenerate pairs such as (1,1), C = p+2,
whose representation has a denominator 1. (★) is exactly the part with 4 | C; its pairs have u, B < p.

(Turn-1 "R4" (window/Heegner remarks) withdrawn: it used undefined exponent-box conventions and proved nothing.)

## 2. Cone/orbit pivot (R1b): positivity and finiteness test — DEAD
*Hope.* `POINTWISE_TYPEII_SPECTRAL` Prop 8.3: Q₀ = [−1, 0, −δp] meets every condition except a sign. If ES were
"integral point of a quadric in an open cone, residue condition preserved by an infinite arithmetic group Γ", one
signed point plus Γ-orbit dynamics (orbits of an indefinite-form group accumulate in every open projective cone)
would force a positive point.

*Test 1 (where does the sign live?).* In R1c, Q₀ is the point b = 0: it satisfies 2δ | b and 2b | D+1 only because
0 | 0 (k = 0, c undefined). Its negative −Q₀ = [1, 0, δp] fails 2b | D+1 (0 ∤ 2). So the Prop 8.3 "sign" is the
degenerate value of the tied divisibility, not an open condition. The open conditions of R1c (D, E > 0;
0 < b ≤ (D+1)/2) are normalisations: for each class f of disc −4δp and each primitive (x,y), D = f(x,y) and b is the
centred root of b² ≡ −δp (mod D) attached to (x,y), up to sign. Hence the candidate set is
{(f, x, y)} with the open conditions automatically satisfiable, and the whole selection is the single event
2b | D+1 (with 2δ | b). The open conditions encode nothing; all the cost is the divisibility, probability ≍ τ(D+1)/D
per candidate, i.e. B2.

*Test 2 (finiteness).* Type II(p) is finite (D ≤ 4p+3). A Γ-invariant selection on V(ℤ) with finitely many selected
points must be a union of finitely many Γ-orbits with an orbit invariant; for forms of disc −4δp the orbits are
classes, and the selection 2b | D+1 is not class-invariant: by `Z60_RAYCLASS` Props 3.1–3.2 a class-determined
indicator of N𝔞 ≡ −1 (mod 4C) exists at most for C | 6. Definite forms cannot reach the positive sheet from Q₀ by SL₂(ℤ);
negation swaps sheets and sends D ≡ −1 to D ≡ +1 (FRONTIER §4 item 11).
Indefinite variants (signed denominators, disc +4δp) have the same tie, because the tie 2b | D+1 is not an equation
of the quadric.
*Verdict (Assessment, scoped to this pivot).* Dead: the positivity is free and the tie is the whole problem. This
is not a general barrier; it says only that Prop 8.3's sign gap is the degenerate tie solution.

## 3. Where 4 enters (R1b pivot search)
**R1d (unified Type II, CERTIFIED p<300 vs R1a, unordered (u,v)).** Type II(p) ⟺ ∃ M ≡ 0 (mod 4) and k | M/4 such that
**p + kM has a divisor d ≡ −1 (mod M)** (M = 4δk, c = (d+1)/M, m = c²δ, u = (d+1)/4). c = 1 is (★) (d = 4δk−1 | p+k).
Replay: `scripts/z91_fresh_unified.py`. For numerator N the same derivation gives M ≡ 0 (mod N), k | M/N.
So in this form the numerator enters only through "N | M".

*Assessment (4 vs 8 on 𝔐).* In R1d the only numerator dependence is the restriction N | M on the moduli. Going from
N = 4 to N = 8 halves the admissible moduli and roughly halves the expected count (the leading means differ by the factor
1/2, `Z59_MSPLUS` Remark 2.3). The qualitative difference between 4/p and 8/p sits in the Mordell identity classes off 𝔐:
131 ≡ 3 (mod 4), and 241 is a nonresidue class mod 7. No 8/p failure is known in 𝔐. On 𝔐 I found no qualitative
4-specific input beyond the parity-only levels: the class −1 (mod M) is genus-determined only for M | 24, i.e. for the
nine levels m ∈ {1,2,3,4,6,9,12,18,36}, plus Type I w = 3. That is a fixed finite menu, which fails infinitely often under H
(FRONTIER §4 item 4). So "specific to 4" on 𝔐 reduces to a threshold p₀(N) (screen 2's alternative), not a new forcing source.
*Scope:* Assessment only; it does not exclude a 4-specific step that I did not find.

*Also examined:* the numerator spectrum Spec(p) = {N : N/p has a Type I/II solution} is closed under divisors. ES(p) holds iff
some N/p has a solution with all denominators ≡ 0 (mod 4). An upward 2-adic step would be a local move on solutions,
which is excluded by the steering, so I did not pursue it.

## 5. R1c: global structure of the numerator spectrum — collapses
Setup: Spec(p) = {N ≥ 1 : N/p = 1/x+1/y+1/z solvable}, so N ≤ 3p. Each solution (N; x, y, z) has a primitive part
T = (x,y,z)/g, g = gcd(x,y,z), with N(T) := p(xy+yz+zx)/(xyz) = gN.

**Lemma S (PROVED, elementary).** (i) Spec(p) is closed under divisors (N/p = Σ1/x_i ⟹ (N/t)/p = Σ1/(t x_i)).
(ii) Scaling: N ∈ Spec via a triple with t | gcd ⟹ tN ∈ Spec. (iii) **(x,y,z) ↦ (x,y,z)/gcd is a bijection from the
solutions of 4/p onto the primitive triples T with N(T) ≡ 0 (mod 4)** (gcd g ↔ N(T) = 4g). In particular
#{primitive T : 4 | N(T)} = f₄(p).
*Consequence (Assessment).* "Using all soluble numerators at once" contributes only two things.
- Multiples of 4: this is literally the ES solution set under the bijection (iii), so there are no extra tickets.
- Numerators N ≢ 0 (mod 4): these give no 4/p solution without a numerator-transport law. Uniform laws of this kind
  are refuted (FRONTIER §4 items 2–3), and I found no p-specific one.
A divisor-closed set avoiding 4ℤ is no contradiction ({N : 4 ∤ N} is itself divisor-closed). So size or density of
Spec(p) cannot force 4 ∈ Spec. Additive 4-specific splits (4 = 1+3: 4/p = 1/x + (4x−p)/(px)) are just the Type I/II windows.

*Data (CERTIFIED, `scripts/z91_fresh_spec.py 420`, `data/z91/fresh/spec_420.json`, one engine).* For primes p ≡ 1 (4),
13 ≤ p ≤ 409, I listed all (N; x ≤ y ≤ z) by N mod 4, total and primitive. Spec(p) has 18–103 numerators; the least
missing numerator lies between 8 (at 241, where 8/241 fails) and 29. The N ≡ 1 (mod 4) class dominates. There is no
visible exact relation between the class counts. This is not a systematic identity search: FRONTIER §6 already records
the exact-identity nulls.

*Equivalent forms found on the way (PROVED, elementary; equivalent to Elsholtz–Tao's parametrisations, not new).*
- Type II ⟺ ∃ coprime a, b and t ≥ 1 with (4abt−1) | (a+pb). Equivalently, a+pb has a divisor ≡ −1 (mod 4ab).
- Type I ⟺ ∃ t, j ≥ 1 such that p² + 4tj² has a divisor X ≡ −p (mod 4tj), with X = 4tja − p and
  (4tja−p)(4tjb−p) = p²+4tj².
- Together with R1d: ES(p) ⟺ ∃ δ, k such that p+4δk² has a divisor ≡ −1, or p²+4δk² has a divisor ≡ −p,
  (mod 4δk). These are not yet replay-checked; they are not used for any claim.

*Fixed-modulus-p (Weil) kill test for the next swing (Assessment).* The a = 1 Type II slice is "(4u−1)w ≡ 1 (mod p)
with branch index b = ((4u−1)w−1)/p dividing u". Forcing b = q exactly by congruences (q | b, q | u and box UW < pq/2)
leaves expected count UW/(pq²) < 1/(2q), against a Weil error of about √p. So the exactness constraint always pins the
expected count below 1. This is B3/B2 seen from the one genuinely pointwise tool at fixed p.

## 6. Status after R1c
No surviving forcing mechanism.
- Cone/orbit: dead (§2).
- 4-specificity: only quantitative on 𝔐 (§3, Assessment).
- Numerator spectrum: collapses by Lemma S(iii) (§5).
- Fixed-p Weil: the exactness constraint pins the expected count below 1 (§5).

Candidate next swing (not started): a source of *exact* equality other than "divisor of a specified integer".
The idea is to make the tied modulus a primitive-divisor rank: an inert primitive prime of a Lucas term U_n has
ℓ ≡ −1 (mod n). Its first screen fails at general p, because it needs p+4δk² to be an algebraic factor of U_{4δk},
i.e. a thin norm-form family (FRONTIER §4 item 16).
