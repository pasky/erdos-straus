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

**R1c (form version of R1a).** Type II(p) ⟺ ∃ δ ≥ 1 and an integral binary form [D, 2b, E] with b² − DE = −δp,
b > 0, 2δ | b and **2b | D+1**. (Map: k = b/(2δ), c = (D+1)/(2b), m = c²δ, u = (D+1)/4 = cδk; D | b²+δp ⟺
D | 4pc²δ+1 because 4cδk ≡ 1 (mod D).) Then D, E > 0 automatically. CERTIFIED: same triple sets as R1a for
primes p ≡ 1 (4), 5 < p < 300.

**R2 (residue-pair form of (★)).** For d ≥ 2 with gcd(d,p) = 1 let r_d, κ_d ∈ [1, d−1] be the least positive residues
of −p and −p⁻¹ mod d (d | p+1 gives r_d = κ_d = 1). Then r_dκ_d ≡ 1 (mod d), and **(★)(p) ⟺ [∃ d: r_dκ_d = d+1 and
4 | κ_d] or [p+1 has a divisor d ≡ 3 (mod 4)]**; the second clause is the degenerate u = 1 case, where
κ_d = 1 ≠ 4C. (Solution: u = r_d, 4C = κ_d, d = 4uC−1 | p+u.) CERTIFIED: agrees with direct (★) for primes
p ≡ 1 (4) below 1500, including the (★)-zeros 409 and 577.

**R3 (all numerators).** Coprime pairs (u,B) with u | p+B and B | p+u are exactly the c = 1 Type II lines of C/p for
all C, with C = (p+u+B)/(uB) and C/p = 1/(uB) + 1/(pu) + 1/(pB). (★) is the part with 4 | C.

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

## 3. Next: pivot specific to 4 (in progress)
