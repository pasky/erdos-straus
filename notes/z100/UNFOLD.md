## §0
Result: Profinite compression of the full Type I+II failure table. ES(p) for a prime p holds iff p lies in the open set U ⊂ Ẑ formed by the ET classes. Its closed complement K contains every profinite square, but also explicit **non-square** points. For example x(ν) = (ν at ℓ, 1 at every other prime) lies in K for ν = 2 when (2/ℓ) = −1, and for ν = 3 when (3/ℓ) = −1, for all ℓ ≥ 11 (Lemmas U1–U2). So the would-be route "non-residue at ℓ ⇒ covered by a finite menu" (PC_ℓ) is false; the escape is archimedean (a carry/size constraint), not quadratic.
Label: PROVED (elementary, U1–U2); EVIDENCE (coverage tables); Assessment (§4)
Scope: Statements about the profinite failure set of the ET Type I/II congruence families, and about finite menus. Nothing is claimed for ES at any prime, family or density.
Review: none (round 1 checkpoint)
Triage: BARRIER-SCOPED (finite/profinite menus; merge with FRONTIER §4 item 8 / B1 root cause, unconditional version)
STATUS delta: none

# z100 UNFOLD — round 1 checkpoint (Opus, direct-ES lane)

## 1. Screen (before investing)
* **T1:** odd squares lie in K (every ET class is a non-square class), so a compression "K-membership ⇒ square" would have to fail exactly at squares. That is the target shape.
* **4 vs 8:** the families below are the numerator-4 ET families (k = 4x − p ≡ 3 (4)). The numerator-8 analogue needs its own class list; not run yet.
* **B1/B6:** profinite membership is local data at a fixed p. This lane tests whether local data alone can force membership. Answer (§3): no, even off squares. This is the unconditional form of B1 restricted to non-squares.
* **Prior traps:** Z62_INVERSE/F (slice-type inverse) and z91 AMPLIFY (Fermat-quotient tables and ranks) are not used. No density-to-pointwise step is used.

## 2. The compressed failure table (known form, ET Prop 1.6; restated)
Let p ≡ 1 (4) be prime. Then ES(p) holds iff there are a, b ≥ 1 with gcd(a,b) = 1 and e | a+b such that
`p ≡ −e (mod 4ab)` (Type II) or `p ≡ −e⁻¹ (mod 4ab)` (Type I).
Equivalently, for every window k ≡ 3 (4), neither A_k = (p+k)/4 nor B_k = (pk+1)/4 has divisors u, v with uv | N and k | u+v.
Both A_k and B_k are symmetric in (p, k). The size side-condition is automatic, since M | p+e forces p+e ≥ M.
Hence, with U := ∪ classes ⊂ Ẑ (open) and K := Ẑ∖U (closed): **ES(p) ⇔ p ∉ K**, exactly.
Compactness turns any "local" proof into a finite menu: if the non-residue set P_ℓ = {u ∈ Ẑ^× : u ≡ 1 (4), (u/ℓ) = −1} lay in U, finitely many classes would cover P_ℓ.
**(PC_ℓ) for all ℓ, with uniform control of the menu primes ⇒ ES** (every p ≡ 1 (4) is a non-residue modulo some ℓ < p). This was the bridge tested.

## 3. The test kills (PC_ℓ)
**EVIDENCE** (`z100_unfold_cover.py`). Finite menus with moduli 4ab | L cover Mordell-hard classes that are non-residues at 11.
* All such classes: the uncovered share falls 13% → 7.8% → 4.9% as 13 and 17 are added to L.
* Classes that are squares at every prime except 11: the uncovered share stays at about 8.6–8.9%.

**Lemma U1 (PROVED).** Let x(ν) ∈ Ẑ be ν (a unit at ℓ) at ℓ and 1 at every other prime. If some Type II or Type I class contains x(ν), then for some j ≥ 1 there are b, w, t, D ≥ 1 with
`4btw − D = ℓ^j`, `D | b+w`, and `b + νw ≡ 0` or `w + νb ≡ 0 (mod ℓ^j)`.
In words: the class yields an ES Type II datum of ℓ^j with a ratio condition, a self-similar "unfolding".
*Proof.*
1. If ℓ ∤ ab, then x ≡ 1 (mod 4ab) forces e ≡ −1 (mod 4ab) with e ≤ a+b. This is impossible.
2. So by the a↔b symmetry take ℓ^j ∥ a, a = ℓ^j a′, and put m = a′b. Then x ≡ −e (resp. −e⁻¹) (mod 4m) gives e ≡ −1 (mod 4m), i.e. e = 4a′bt − 1.
3. Since e | ℓ^j a′ + b, we get e | 4bt(ℓ^j a′ + b) − ℓ^j e = 4b²t + ℓ^j. Put D = (4b²t + ℓ^j)/e and w = Da′ − b.
4. Then 4btw = ℓ^j + D (so w ≥ 1), and b + w = Da′.
5. Finally e·w = (4b²t + ℓ^j)a′ − eb ≡ b(4a′bt − e) = b (mod ℓ^j). So ν ≡ −e gives b + νw ≡ 0, and ν ≡ −e⁻¹ gives w + νb ≡ 0. ∎

**Lemma U2 (PROVED).** Let ℓ ≥ 11. Then x(2) ∈ K if (2/ℓ) = −1, and x(3) ∈ K if (3/ℓ) = −1.
*Proof.*
* By U1 and the b↔w symmetry it suffices to treat b + cw ≡ 0 (mod ℓ^j). This forces b + cw ≥ ℓ^j, while 4bw ≤ ℓ^j + D ≤ ℓ^j + b + w ≤ 2b + (c+1)w.
* For c = 2 this gives (4b − 3)(4w − 2) ≤ 6, so ℓ^j ≤ 5.
* For c = 3 it gives b = 1 (or b = 2, w = 1). Then 1 + 3w = ℓ^j, t = 1 and D = (ℓ^j − 4)/3 must divide (ℓ^j + 2)/3, so D | 2 and ℓ^j = 7. ∎

Replay: at ℓ = 11 the depth-1 covered set is exactly {7, 8, 10}. The cylinders 2, 6 = 2⁻¹ are covered only on thin deeper sub-cylinders; for instance (b, w, t, D) = (1, 9, 37, 1) at 11³ covers one lift of 6. The points ν = 2 and 6 themselves are never covered.

**Consequence (PROVED, rel. Dirichlet).**
* No finite menu covers all p with (p/11) = −1. Infinitely many primes p ≡ 2 (mod 11) are missed by any given finite menu: take primes close to x(2) in the profinite topology.
* More generally, whenever a class covers a point that is 1 away from ℓ, that point's ℓ-adic component must agree with a rational −b/w with bw ≤ (ℓ^j + b + w)/4 to depth j. This is a **Diophantine-approximation (carry) condition**, and small-height ν fail it.

## 4. Bridge, missing step, falsifier (Assessment)
* **(i) Bridge.** ES for all primes ⇔ no prime lies in K. The local bridge (PC_ℓ) is now refuted, so any proof must use p's archimedean size: p ∉ K because p is an *integer of height p*. Its profinite position alone is not enough, since K has non-square points near which primes accumulate.
* **(ii) Decisive missing step.** Turn U1's mechanism around. For the actual p, unfold with p in the role of ℓ: a datum of p corresponds to covering y(ν) = (ν at p, 1 elsewhere) at depth 1. So ES-II(p) ⇔ the set {−b/w mod p} of data ratios is nonempty, which is circular as it stands. A non-circular version needs a reason why the *integer* p (all components equal to p) and the *points* y(ν) cannot all escape together. No such link is in hand.
* **(iii) Falsifier / pivot test.** U2 shows that height controls escape. Next test (round 2): at the 14 (★)-zero primes and at 3361, compute for each window the height of the best ℓ-adic rational approximant forced by the failure table. Check whether simultaneous failure forces p to be ℓ-adically close, at many ℓ, to small-height rationals: the "pseudo-x(c)" structure. If failing windows show no such small-height clustering compared with controls, the archimedean route is dead too, and I pivot to a different direct mechanism.

## 5. F1–F4 (data/z58/screens)
| | status |
|---|---|
| F1 odd squares | lie in K (compatible). U2's escape points are non-squares, so they are not T1 artefacts. |
| F2 R₈ / numerator 8 | not yet run on the numerator-8 class list (owed in round 2) |
| F3 composites | K is also the failure set of the families at composite n (e.g. 4545 for Type II); not yet analysed |
| F4 known zeros | the 14 (★)-zeros are covered by Type I or by other Type II classes (ES holds); no claim |

## 6. Replay
```
uv run --offline --no-project python scripts/z100_unfold_cover.py 11 13 17      # coverage table, ~1 min
uv run --offline --no-project python scripts/z100_unfold_onepoint.py 11 3 3000  # x(nu) coverage
uv run --offline --no-project python scripts/z100_unfold_ratio.py 11 5          # -b/w mod 11 of data of 11^j
```
Raw outputs: `data/z100/unfold/round1_outputs.txt`.
