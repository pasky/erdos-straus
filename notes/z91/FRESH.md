# z91 FRESH — independent direct attack on ordinary ES (Opus lane)

```
Result: Turn-1 checkpoint. No proof/disproof. Re-derived unified forms of Type I/II at fixed p; all reduce to the (★)/B2 tie. Pivot planned.
Label: Assessment (re-derivations PROVED, elementary, known in substance)
Scope: prime p ≡ 1 (4); nothing about ES itself is claimed.
Review: none
Triage: NULL
STATUS delta: none
```

## 1. What turn 1 did (honest)
Started from 4/p = 1/x+1/y+1/z and looked for a forcing mechanism that uses the *joint* failure at a hypothetical bad p.
Every route below collapsed onto the known (★) divisor-in-tied-class event; they are recorded only as the
compact forms used for the pivot, not as results.

R1 (shifted form). With A=4x−p etc.: ES(p) ⟺ ∃ positive A,B,C ≡ −p (4) with **ABC = p²(A+B+C+2p)**.
 Type II (p∤A, B=pβ, C=pγ): A(βγ−1)=p(β+γ+2) ⟹ **(4u−1)(4v−1)=4pm+1, m | u+v**; equivalently
 **d | 4pm+1, d≡3 (4), 4m | (d+1)²** (multiply (d+1)² by e=(4pm+1)/d). Squarefree odd m gives exactly (★) at C=m;
 square levels m=s² give d | 4ps²+1, d≡−1 (4s) (= Z60_RAYCLASS Lemma 1).
 Type I: **4abt = pw+1, w | a+b, (a,b)=1.**
R2 (modular-hyperbola form). With r_d = (−p mod d), κ_d = (−p⁻¹ mod d): r_dκ_d ≡ 1 (d) always, and
 (★)(p) ⟺ ∃ d: **r_d·κ_d = d+1 with 4 | κ_d** (first branch of the modular hyperbola); κ_d≡3 (4) is the Type I a=1 line.
R3 (mutual divisibility). P(p) = {(u,B) coprime: u | p+B, B | p+u} = ⊔_C (c=1 line of C/p), C=(p+u+B)/(uB);
 (★) is exactly the 4|C part. All C mod 4 classes other than 0 are "wasted" numerators (numerator blindness, FRONTIER §4.2–3).
R4 (window form). x_k = (p+k)/4 are consecutive integers X+j with moduli 4j+3; N_k ≡ (p/2)² mod k, so a
 Type II hit needs a cofactor t | N_k with −t a square mod k (T1 in window coordinates). For Heegner k∈{3,7,11,19,43,67,163}
 failure forces (up to exponent-box exceptions) p+k = X²+kY².

Self-attack: R1–R4 are re-encodings; each one's existential step is a B2 lottery (FRONTIER §4 items 4, 9, 10). R4's
norm-form consequences are compatible (consecutive integers, privacy of large primes), so no contradiction.
A profinite formulation (failure set F ⊂ Ẑ, closed, Haar-null, ⊇ closure of odd squares) only restates ES: the
content is the Archimedean finiteness of s(p+u), not visible profinitely.

## 2. Strongest surviving idea → pivot (next turn)
**Cone/orbit pivot.** Positivity is the obstruction in POINTWISE_TYPEII_SPECTRAL Prop 8.3 (Q₀ solves every
condition except the sign, at every n incl. squares). Idea: realise Type I/II solutions as integral points of an
*indefinite* quadric with a residue condition preserved by a congruence subgroup Γ of its spin group, with ES =
"Γ-orbit point in an open cone". Then a signed point plus orbit dynamics would force a positive one.
**Kill test first (next action):** ES(p) has finitely many solutions, so the target region must be bounded on
the quadric; check whether the map quadric-points → ES-solutions can be infinite-to-one (fibres = Γ'-orbits) so
that an open *projective* cone condition survives. If the region is forced bounded, the idea is dead (it becomes
B2 again, cf. FRONTIER §4 item 11, reflection barrier) and I pivot to the alternative below.

Alternative pivot: a *2-adic switching* on P(p) (R3) — any map P(p)→P(p) changing C mod 4 must be p-specific
(numerator blindness forbids uniform laws); test on the 14 (★)-zero primes whether full-ES solutions arise from
P(p) elements by an explicit 2-adic transform (e.g. composite-level Type II m=2^j·C lifts).
