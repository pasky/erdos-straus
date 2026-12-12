# z91 FRESH — independent direct attack on ordinary ES (Opus lane): NULL

```
Result: No proof or disproof of ES. Three pivots (cone/orbit, 4-specific levels, numerator spectrum) found no forcing input; elementary exact forms replayed.
Label: NULL (forms PROVED, elementary, known in substance; replays CERTIFIED as scoped; Lemma S PROVED)
Scope: prime p ≡ 1 (4). Nothing about ES, no barrier, no master-file change.
Review: Astra hostile cross-reviews through R1b, data/z91/xreview/REVIEW_FRESH_ASTRA.md (da98cc380), and through 368423daf, REVIEW_FRESH_FINAL_ASTRA.md (1741866ef). Required fixes including Lemma S and scopes applied here.
Triage: NULL
STATUS delta: none
```

Replay (repository root; each < 30 min, `ulimit -v 6000000`; any mismatch raises `AssertionError`):
`uv run --offline --no-project python -B scripts/z91_fresh_check.py 400 1500`, `scripts/z91_fresh_forms.py 300`,
`scripts/z91_fresh_unified.py 300`. The checks compare **unordered** solution sets {(m, min(u,v), max(u,v))}. The
reference is direct Type II enumeration: x in (p/4, 3p/4], then h = 4x−p and x/h < u ≤ 2x/h.

## 1. Exact forms (p prime, p ≡ 1 (4), all variables positive integers)
**R1a (Type II, level form).** Type II solutions 4/p = 1/x + 1/(pu) + 1/(pv), p ∤ x, correspond to triples (m,u,v):
- From a solution: x(4uv−u−v) = puv and p ∤ x make m := uv/x an integer, with u+v = (4x−p)m.
- Conversely, the triples are exactly those with **d := 4u−1 | 4pm+1, e := (4pm+1)/d ≡ 3 (4), v = (e+1)/4 and m | u²**.
- Why the converse holds: with v = (e+1)/4, (d+1)²e ≡ d+e+2 (mod 4m) and 16m | (d+1)² give m | u+v, and
  uv ≡ −u² ≡ 0 (mod m) gives integral x.
- With m = c²δ, δ squarefree, the condition m | u² is equivalent to d ≡ −1 (mod 4cδ). The case c = 1 is (★) at
  squarefree C = δ.

CERTIFIED (`z91_fresh_check.py`): equal to direct enumeration for the 36 primes p ≡ 1 (4), 5 < p < 400; there are 207
unordered solutions in total. Search range: if u ≤ v then u ≤ 2x/(4x−p) ≤ 2x/3 ≤ p/2. So u ≤ p+1 covers min(u,v),
but not every ordered pair (e.g. p = 41, (u,v) = (44,4)).

**R1b (Type I).** Type I solutions are (x,y,z) = (pabt, aH, bH) with gcd(a,b) = 1, 4abt = pw+1, w | a+b and
H = t(a+b)/w. No coprimality of t with a or b is required (e.g. p = 5, a = 2, b = 1, t = 2, w = 3). Not replayed here.

**R1c (form version of R1a).** Type II(p) holds iff there are δ ≥ 1 and an integral form [D, 2b, E] with **D > 0
(hypothesis)**, b² − DE = −δp, b > 0, 2δ | b and 2b | D+1.
- Map: k = b/(2δ), c = (D+1)/(2b), m = c²δ, u = (D+1)/4 = cδk. Since D = 4cδk−1, we have 4cδk ≡ +1 (mod D), and so
  D | b²+δp ⟺ D | 4pc²δ+1.
- Without D > 0 the criterion is vacuous: [−1,4,−(p+4)] with b = 2 gives c = 0, and p = 41, [−5,4,−9] gives c = −1.
- Because δ is unrestricted, this is a set projection, not unique form data.

CERTIFIED (`z91_fresh_forms.py`): equal unordered sets for the 28 primes p ≡ 1 (4), 5 < p < 300. The ordered sets
differ by design (31 ordered solutions with u > p+1 are not generated).

**R1d (unified Type II, numerator 4).** Type II(p) holds iff there are M ≡ 0 (4) and k | M/4 such that **p + kM has a
divisor d ≡ −1 (mod M)**. The correspondence is M = 4δk, c = (d+1)/M, m = c²δ, u = (d+1)/4.
- Proof: multiply p + 4δk² by 4c²δ modulo d.
- This is the Type II {a,d} row of `reviews/redteam-automorphic-2.md` Lemma 2.1, with (k,δ) here for (a,d) there.

CERTIFIED (`z91_fresh_unified.py`): equal unordered sets for the 28 primes p ≡ 1 (4), 5 < p < 300.

**R2 (residue-pair form of (★)).** For d ≥ 2 with gcd(d,p) = 1, let r_d and κ_d in [1, d−1] be the least positive
residues of −p and of −p⁻¹ mod d. Then r_dκ_d ≡ 1 (mod d), and
**(★)(p) ⟺ [∃ d: r_dκ_d = d+1 and 4 | κ_d] or [p+1 has a divisor d ≡ 3 (mod 4)]**.
- The second clause is the case u = 1, where r_d = κ_d = 1.
- In the first clause u = r_d and 4C = κ_d; in the second u = 1 and 4C = d+1. In both, d = 4uC−1 divides p+u and B = (p+u)/d.
- Search range: d ≤ p+u ≤ (4p+1)/3.

CERTIFIED (`z91_fresh_check.py`): agrees with direct (★) for the 115 primes p ≡ 1 (4), 5 < p < 1500. The only
(★)-zeros in this range are 409 and 577.

**R3 (unscaled all-numerator identity).** Let (u,B) be coprime pairs with u | p+B and B | p+u. Coprimality gives
p+u+B = C·uB, and then C/p = 1/(uB) + 1/(pu) + 1/(pB). Degenerate pairs are included, e.g. (1,1) with C = p+2.
(★) is exactly the part with 4 | C. For a fixed numerator N, the full c = 1 line uses C = Nt, with denominators
(tuB, tpu, tpB) (e.g. p = 13, u = 1, B = 2, C = 8, N = 4, t = 2); cf. `Z57_SYNTH.md` Lemma 2.1.

## 2. Pivots tried (scoped nulls)
* **Cone/orbit.** The degenerate form Q₀ of `POINTWISE_TYPEII_SPECTRAL.md` Prop 8.3 corresponds to the trivial negative
  factor. I found no sign-changing move that preserves the required level and divisibility. This is not a statement
  that positivity is "free"; Prop 8.2(iii) distinguishes the two sheets.
* **4-specific input.** No forcing input was found here.
* **Numerator spectrum.** Let Spec(p) = {N : N/p is a sum of three unit fractions} (N ≤ 3p). For a solution
  (N; x,y,z), let g = gcd(x,y,z), T = (a,b,c) = (x,y,z)/g and N(T) = p(1/a+1/b+1/c) = gN.
  **Lemma S (PROVED, elementary).**
  - (i) Spec(p) is closed under divisors.
  - (ii) If t divides every denominator of a solution for N, then tN ∈ Spec(p).
  - (iii) (x,y,z) ↦ (x,y,z)/gcd is a bijection from the solutions of 4/p onto the primitive triples T with
    N(T) ∈ 4ℕ, with inverse T ↦ (N(T)/4)T.

  Thus ES(p) iff Spec(p) contains a multiple of 4. The numerator alone does not determine the primitive triple.
  Divisor-closure alone forces nothing, since {N : 4 ∤ N} is itself divisor-closed.
* EVIDENCE only (one engine, not cross-checked; `scripts/z91_fresh_spec.py 420`, `data/z91/fresh/spec_420.json`):
  for primes p ≡ 1 (4), 13 ≤ p ≤ 409, the counts of (N; x ≤ y ≤ z) split by N mod 4 show no visible relation. The
  least missing numerator ranges from 8 (at 17 and 241) to 29 (at 373).

## 3. Outcome
NULL. Every route tried came back to the tied-modulus divisor event (FRONTIER §4 item 4). No master-file change is
proposed.
