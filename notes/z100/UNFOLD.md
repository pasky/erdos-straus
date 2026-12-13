## §0
Result: R1b correction. Round 1 used only the (U) and (U⁻¹) boxes (= ET II1, I4) of the seven Elsholtz–Tao families. For that sub-menu, the ℓ-generic points x(2), x(3) are sterile (Lemmas U1–U2). For the **full** seven families this is false: x(2) is covered at level 1 by a (Q) box at ℓ=11 and at ℓ=13 (§3a). The round-1 "PC_ℓ refuted" consequence is withdrawn as a statement about ET. What remains is a sub-menu remark that is redundant with the z78–z80 R17 sterile-measure programme.
Label: PROVED (U1–U2, scoped to (U)/(U⁻¹) only); CERTIFIED-small (level-1 (P)/(Q) boxes, one script)
Scope: Sub-menu (U)∪(U⁻¹) boxes on the ℓ-generic line only. Nothing about the full ET failure set, about finite ET menus, or about ES at any n.
Review: director R1b correction applied; no cross-model review
Triage: NULL (sub-menu instance of the known R17 programme; nothing for FRONTIER)
STATUS delta: none

# z100 UNFOLD — round 1 checkpoint (Opus, direct-ES lane)

## 1. Screen (before investing)
* **T1:** odd squares lie in K (every ET class is a non-square class), so a compression "K-membership ⇒ square" would have to fail exactly at squares. That is the target shape.
* **4 vs 8:** the families below are the numerator-4 ET families (k = 4x − p ≡ 3 (4)). The numerator-8 analogue needs its own class list; not run yet.
* **B1/B6:** profinite membership is local data at a fixed p. This lane tests whether local data alone can force membership. Answer (§3): no, even off squares. This is the unconditional form of B1 restricted to non-squares.
* **Prior traps:** Z62_INVERSE/F (slice-type inverse) and z91 AMPLIFY (Fermat-quotient tables and ranks) are not used. No density-to-pointwise step is used.

## 2. The compressed failure table (known form, Elsholtz–Tao §2 parametrisations; restated)
Let p ≡ 1 (4) be prime. Then ES(p) holds iff there are a, b ≥ 1 with gcd(a,b) = 1 and e | a+b such that
`p ≡ −e (mod 4ab)` (Type II) or `p ≡ −e⁻¹ (mod 4ab)` (Type I).
Equivalently, ES(p) **fails** iff for every window k ≡ 3 (4) neither A_k = (p+k)/4 nor B_k = (pk+1)/4 has coprime divisors u, v with uv | N and k | u+v (necessity uses gcd(k,N)=1).
Both A_k and B_k are symmetric in (p, k). The size side-condition is automatic, since M | p+e forces p+e ≥ M.
Hence, with U_UU := ∪ of these (U)/(U⁻¹) classes ⊂ Ẑ (open) and K_UU := Ẑ∖U_UU (closed): **ES(p) ⇔ p ∉ K_UU for primes p**. *(R1b scope.)* The open set depends on the family list. The full seven-family set U_ET ⊋ U_UU agrees with it on primes but not on Ẑ. The primality step used is gcd(k,N)=1 together with the Type I/II dichotomy. For composite n, membership in U_UU is sufficient for ES(n) but not necessary. K_UU contains the closure of the **odd** squares (T1 for these classes); the points x(ν) below are units, not squares.
Compactness turns any "local" proof into a finite menu: if the non-residue set P_ℓ = {u ∈ Ẑ^× : u ≡ 1 (4), (u/ℓ) = −1} lay in U, finitely many classes would cover P_ℓ.
**(PC_ℓ) for all ℓ, with uniform control of the menu primes ⇒ ES** (every p ≡ 1 (4) is a non-residue modulo some ℓ < p). This was the bridge tested.

## 3. (Withdrawn as an ET statement) The test on the sub-menu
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

**Consequence (sub-menu only; WITHDRAWN for ET, see §3a).**
* No finite menu covers all p with (p/11) = −1. Infinitely many primes p ≡ 2 (mod 11) are missed by any given finite menu: take primes close to x(2) in the profinite topology.
* More generally, whenever a class covers a point that is 1 away from ℓ, that point's ℓ-adic component must agree with a rational −b/w with bw ≤ (ℓ^j + b + w)/4 to depth j. This is a **Diophantine-approximation (carry) condition**, and small-height ν fail it.

## 3a. R1b check against the full seven families (CERTIFIED-small, `scripts/z100_unfold_pq.py 11 300`, `… 13 300`)
On the ℓ-generic line the (P), (Q) and (Q⁻¹) boxes of `POINTWISE_MORDELL17.md` Lemma 1.1 cover, at level 1:
* **ℓ=11:** the classes {2, 6, 7, 8, 10}, i.e. every non-residue. Class 2 comes from (Q) (a,d,f) = (4,1,143), with g = 13 | 65, 16 | 144 and box −64 ≡ 2. Class 6 is its inverse.
* **ℓ=13:** every non-residue, consistent with "r = 13 fully covered at level 1" (FRONTIER lines 1286 and 2304; `notes/z79/R17_ALLDEPTH.md`).

So U2 is **false for ET** at 11 and 13; it is an artefact of dropping (P) and (Q). The correct full-family statement is the known one: sterile points of positive measure exist for r ≥ 83 and r = 73 (z80), and at r = 17 they are open beyond depth 16. Round 1 added nothing to it.

## 4. Bridge, missing step, falsifier (Assessment)
* **(i) Bridge.** ES for all primes ⇔ no prime lies in K. The local bridge (PC_ℓ) is now refuted, so any proof must use p's archimedean size: p ∉ K because p is an *integer of height p*. Its profinite position alone is not enough, since K has non-square points near which primes accumulate.
* **(ii) Decisive missing step.** Turn U1's mechanism around. For the actual p, unfold with p in the role of ℓ: a datum of p corresponds to covering y(ν) = (ν at p, 1 elsewhere) at depth 1. So ES-II(p) ⇔ the set {−b/w mod p} of data ratios is nonempty, which is circular as it stands. A non-circular version needs a reason why the *integer* p (all components equal to p) and the *points* y(ν) cannot all escape together. No such link is in hand.
* **(iii) Falsifier / pivot test (superseded by R1b: no height-clustering statistics; pivot in §7).** U2 shows that height controls escape. Next test (round 2): at the 14 (★)-zero primes and at 3361, compute for each window the height of the best ℓ-adic rational approximant forced by the failure table. Check whether simultaneous failure forces p to be ℓ-adically close, at many ℓ, to small-height rationals: the "pseudo-x(c)" structure. If failing windows show no such small-height clustering compared with controls, the archimedean route is dead too, and I pivot to a different direct mechanism.

## 5. F1–F4 (data/z58/screens)
| | status |
|---|---|
| F1 odd squares | lie in K (compatible). U2's escape points are non-squares, so they are not T1 artefacts. |
| F2 R₈ / numerator 8 | U1–U2 are profinite statements and do not see the numerator. The same unfolding with 8abt − D = ℓ^j gives the same escape algebra, so nothing here separates 4 from 8 (131, 241). Consistent with the withdrawal. |
| F3 composites | For composite n, U_UU-membership is sufficient but not necessary for ES(n). 4545 lies outside all Type II classes (FRONTIER §1F). No claim. |
| F4 known zeros | The 14 (★)-zeros and 3361 lie in U_UU (ES holds; certified censuses). No positive claim is made, so no conflict. |

## 6. Replay
```
uv run --offline --no-project python scripts/z100_unfold_cover.py 11 13 17      # coverage table, ~1 min
uv run --offline --no-project python scripts/z100_unfold_onepoint.py 11 3 3000  # x(nu) coverage
uv run --offline --no-project python scripts/z100_unfold_ratio.py 11 5          # -b/w mod 11 of data of 11^j
```
Raw outputs: `data/z100/unfold/round1_outputs.txt`.

## 7. Pivot (R1b): direct fixed-p mechanism. Status: no forcing proposition yet
Screened and discarded in this turn; each one reduces to a known barrier:
* **Gaussian or norm-form two-variable identities in p = s² + t².** These are congruence classes of (s,t) mod M. Pythagorean pairs reach most classes, so they meet T1/B1.
* **Small-window norm compression.** Failure at k = 3 gives 3A₃ − B₃ = 2, where A₃ and B₃ are built only from primes ≡ 1 (3), i.e. Eisenstein norms. That equation is Pell-like with infinitely many solutions, so nothing is forced (B1).
* **Unbounded windows x ≫ p.** The extra windows only recount the same solutions.

Next direct attempt (round 2): look for an **identity** (not a statistic) that uses a divisor of A_k = (p+k)/4 *together with* a divisor of B_k = (pk+1)/4 at the same modulus k. Here kA_k − B_k = (k²−1)/4. Such an identity would merge the two per-window sets. A sum-set (Kneser-type) argument could then apply to |S_II ∪ S_I|, which is still below φ(k)/2 at polylog k. Kill test: an explicit identity, or a proof that no such cross identity exists within the ET coordinates. Kill it immediately if the cross condition is just Type I or Type II in disguise.

## 8. R2a (director R2a): cross identity, then a T1-sensitive primality input
**Cross identity: killed by screen.** The proposed same-modulus merge of a divisor of A_k with a divisor of B_k is exactly `notes/z94/SIMULTANEOUS.md` §1. There, on the `GEOM_LATTICE` shell k = 4ebd − p, k = uv with u | b+d and v | 4eb²+1. §1 derives the exact donor identities and simultaneous exits, and §2 the slope falsifier (it misses 5, 7, 10, 12 at 17). No new rule follows. I drop the §7 plan.

**Pivot: negative Pell as the T1-sensitive input (partial math, no forcing yet).** For a prime p ≡ 1 (4), x² + 1 = py² is solvable (Legendre). It is unsolvable at odd squares, so T1 is built in, and it is a genuine primality consequence. `GAUSSIAN_PELL_MENU.md` bars fixed polynomial menus in (a, b, x, y). It explicitly leaves open divisor selection and growing (orbit) menus. Exact facts at fixed p (x even, x = 2x′, y odd):
* (P1) Window k = 3y² ≡ 3 (4) has B_k = (pk+1)/4 = 3x′² + 1 (elementary). So Type I at this window ⇔ there are coprime u, v with uv | 3x′² + 1 and 3y² | u+v.
* (P2) Since 4x′² ≡ −1 (mod y²), B_k ≡ −x′² (mod y²). A complementary pair u·v = B_k therefore needs u ≡ ±x′ (mod y²). It is excluded mod 3, because B_k ≡ 1 (mod 3) and −1 is a non-square mod 3. So any hit at this window needs a proper cofactor c > 1, as at every window (−1 is a non-square mod k).
* (P3) The same construction gives windows k = jy² for any j ≡ 3 (4), each with B_k = (j(x² + 1) + 1)/4. Along the unit orbit ε^{2n+1}, (x_n, y_n) runs over a growing family (E1).
**Decisive missing step:** a reason why some window k = j·y_n², or another orbit-built window, must contain a proper pair u + v ≡ 0 (mod k). This is once again a divisor-in-class event for the single integer (j(x_n² + 1) + 1)/4 (B2), now with height exp(O(√p log p)) instead of O(p). The Pell structure fixes B_k mod y_n² to −x_n′², but says nothing about how B_k factors.
**Pivot test (next):** look for an *algebraic* factorization of j(x² + 1) + 1, or of a Type II analogue, in ℤ[i] or ℤ[√p] that is forced by x² + 1 = py². For example, find j for which j(x² + 1) + 1 is a norm from a field where the norm form forces a factor ≡ −1 (mod k). Kill it if every such factorization is a fixed polynomial identity, which is already barred.
