# Hostile cross-lab review B of `notes/z133/HECKE.md` (at `83693d2c6`), by Opus

Reviewer: Claude Opus (side agent z133-rheckeb), reviewing Astra-authored work. Reviewed object: `git show 83693d2c6:notes/z133/HECKE.md`. The diff `64dabdfcc..83693d2c6` contains only this note (113 lines): **no scripts and no data were committed**, so the note's only replayable item is the hand toy in §1.

**Verdict: ACCEPT-WITH-FIXES** as a **NULL** note. Triage NULL and `STATUS delta: none` are correct. Promotion beyond NULL would be wrong. I found no arithmetic error in §§1–4, no CLAIMED proof, and no major flaw in the conditional theorem as stated. However, the framing hides the real reason for the null. The payment test does not depend on anything that §§2–3 supply (F1 below). The §0 and §4 text must say so.

## 1. What was checked, and how

| item | method | result |
|---|---|---|
| (3): `X=kC−AB`, `4/p=1/X+1/(pC)+AB/(pXC)`, `H\|X,C` | hand algebra | correct (`X+AB=kC`) |
| (4): the three conditions are equivalent | hand proof, plus an exact brute-force check over 11 primes `p≡1 (8)` in [409,673], `m∈{3,7,11,19,23}`, `ℓ≤7`, `U<60`, `0≤a,b<12`: 2,992 matrices | correct. The proof needs `(4ℓ,F)=1` (from `4ℓU=F+1`), `(H,F)=1` (from `H\|U`), `(H,m)=1` and `F\|p+4AB`. "Cancels only m even if m²\|F" is right, since `F\|mQ ⟺ F/m\|Q` |
| `m\|p+4U²`, `m\|AB−U²`, `pℓ+U≡0 mod m` | hand | correct |
| (5): `X′=Ck′−U²=U(ℓk′−U)`, `k′≡3 (4)`, coefficient 1 / root U / credit U / debt 1 | hand, plus exact `Fraction` check on every passing case of the sweep | correct. `ℓk′>U` always holds, because `ℓ(p+4U²)>U(4ℓU−1)` |
| Toy `p=409,m=7,ℓ=2,U=15,a=1,b=14` | exact replay | all numbers match: `A=22,B=113,F=119,k=87,C=30,X=124`, `799=17·47`, `k′=11,X′=105`, denominators `105,12270,5726`, and `4/409` is exact. Also `(409/7)=−1` and `4·409·4≡−1 (7)` |
| §3 class mod N: it gives (2) and has determinant p | hand | correct. Note that `2A≡0 mod 4Hℓ` forces `2Hℓ\|A` (so `ℓ\|A,B` too), and `k≡−p mod 4Hℓ` is automatic. `k≡1 mod m` is an extra, harmless choice. The CRT needs `m∤4Hℓ`, which holds (`m∤ℓ` by (1)) |
| `Γ′=DΓ(N)D⁻¹`, `D=diag(1,N)`; `Δ′` stable under `Γ₀(N²)`; p+1 coset representatives; the χ-space gives `√p·` the normalized `T_p` with `χ(p)` on `f(pz)` | hand | correct. (The order of the conjugation direction is a convention.) `Γ′` is the kernel of `γ↦γ₂₂ mod N` on `Γ₀(N²)`, so it is normal |
| Operator bound `≤2√p` on the constants' complement | hand | correct under (R). The left translation `L_σ` is unitary and fixes constants, so `‖T₀L_σ‖≤‖T₀‖` holds without needing T normal. `T_p` is normal on each χ-space (`p∤N`). Constants are the only residual spectrum. The Eisenstein Satake roots are unit-modulus |
| (7): main `(p+1)vol(W)/V≫p^{1−.393−.08}=p^.527`, error `√p·w^{−3/2}·w=p^.52` | hand | correct, with a margin of only `p^.007` (asymptotic; the note itself says there is no numerical onset). `N≤16p^.131` |
| Chart → (6) | hand | `v−f/2 = 2(A−U)/√p + 1/(2ℓ√p)`, so `A−U∈(1.3,1.7)p^.46` before enlargement. A small c keeps it inside `(1,2)p^.46`. `u=ℓk/√p>0` gives `k≍√p/ℓ>0` |
| Injectivity of both supports | hand | correct: ratios have entries `O(ℓ)`, and nonidentity elements of `Γ(N)` differ from `I` by `≥N=4Hℓm≫ℓ` |
| Coset → matrix transfer, distinct `(X,C)` up to `τ(AB)` | hand | correct |
| §2 m-supply under Dirichlet GRH | hand | consistent: error `p^.01 log²p` against main `p^.02/log p`. Labelled per the campaign convention ("Lean-checked Dirichlet GRH, unrefereed"; see STATUS l.29 and l.69) |
| `k−k′=4(AB−U²)/F≍p^.46/ℓ>0`; `F/m≍p^.54`; `a+b+4ℓHm ab≪p^.98/(Hm)` | hand | correct |
| §4 divisor bound `≤p^{.04+o(1)}` H's per fixed m | hand | correct for `ℓ∈[L,2L]` as in (1) |
| HUB comparison `p^{.05−o(1)}` | `HUB.md` §1 (`X=p^.05`, count `X/(BL^.13)`) | consistent |
| "SMALL §1 (3)–(4) with `y=U,z=ℓ,w=t=1`" | read `SMALL.md` §1 | correct. SMALL (3) at t=1 is `F\|pℓ+U`, which is exactly the first form of (4) |

**Not checked:**
* the exact constants in the GRH prime count;
* Shimura's count `#Γ(N)\Δ=p+1` beyond the coset sketch in the note;
* the cited `constantterm/gln` Lean lines, or GLN's dictionary;
* HUB §5 internals beyond the size `X=p^.05`;
* any numerical instance of the spectral count (`p^.007` makes one infeasible).

The replay was one Python process, below 45 s and 2 GB, run in `mktemp -d` scratch (`/tmp/tmp.SHL5TQ9KB8`). It is not committed.

## 2. Substantive critique

**F1 (main point; this is the root cause of the null, and it is under-stated).** Condition (4) is equivalent to `F | 4pℓ²+1`, which is also `F | pℓ+U`. This depends **only on the pair (ℓ,F)**. It does not depend on A, B or k, nor on the class choice `A≡B≡U mod Hm`, nor on the real window (6).

* **Replay:** I sorted all 2,992 brute-force matrices into 349 classes by `(p,ℓ,F)`. Within every class, either all matrices pay or none do (0 mixed classes; 38 classes pay).
* **The repair needs no initial matrix.** Conversely, every `F | 4pℓ²+1` with `F ≡ −1 mod 4Hℓ` gives (5) directly, with no initial matrix (3) at all. I checked 588 such instances (primes `p≡1 (8)` below 3000, `ℓ≤5`), all exact.
* **Consequences:**
  * The "repair" is the classical II₁ divisor criterion (SMALL (3) at t=1, with H dividing the credit).
  * The ≫`p^.527` Hecke supply, which is the only part that uses (R) and GRH, never enters the payment.
  * "Funding m on both sides" is a CRT class choice.
  * Among the ≍`p^.5/(Hm)` admissible F values in the window, at most `τ(4pℓ²+1)=p^{o(1)}` can pay, and nothing in §§2–3 selects them.
* **Heuristic.** A per-matrix randomness heuristic (`p^.527` trials against a `p^−.54` divisibility class) is not just unproved. It is structurally wrong, because the trials are perfectly correlated within each F.
* **What the note already concedes.** It says "Full divisibility by F … is required" and calls (7) "a count before the repair".
* **What it still gets wrong.** The §0 Result leads with "can fund the same prescribed factor m … on both sides", which reads as partial progress. The §4 sentence about "a paid factor, a small real error and the actual available square divisor do not decide that tied class" suggests the class is undecided by the supplied data. In fact the class is decided deterministically by (ℓ,F), and the supplied data are irrelevant to it.

**F2 (labels).**
* "CONDITIONAL on … standard spectral decomposition" is wrong in kind. The congruence spectral decomposition (Selberg/Langlands) is a published theorem, so the label should read "rel.", not "CONDITIONAL on".
* (R) should be scoped precisely. For the holomorphic/discrete-series components it is a theorem (Deligne; Deligne–Serre for weight 1). It is open only for the principal and complementary series components: Maass forms of weight 0 and of weight 1 with odd χ. The best known exponent, 7/64, is insufficient, as §3 correctly notes.

**F3 (§3 GLN paragraph).**
* The characters χ mod N include odd characters, because 4|N. For odd χ, every vector in the χ-space has odd K-type. A Hecke intertwining stated for `Classical2.hecke (.maass 0)` (weight zero) therefore covers only even χ.
* This does not affect the conditional theorem, since (R) is assumed for all weights. It does make the "intended route" remark incomplete.
* Given "No adoption of GLN" and the z133 plan to drop GLN, reduce the paragraph to a one-line pointer to `notes/z132/GLN.md` that states the odd-χ / weight-1 gap. Otherwise delete it. Line-number pointers into an external repository are noise in a NULL note.

**F4 (§4 wording and scope).**
* "Allowing all m here gives only `p^(.06+o(1))`, which does not suffice for the same deletion" is ambiguous. Write instead: "the bound becomes `p^{.06+o(1)}>p^{.05}`, so this counting no longer rules out serving every H."
* Also state that the bound concerns `ℓ∈[L,2L]` only.

**F5 (form).**
* §1's toy cites "(★)" without defining it in the note. Add a pointer (the ★ family, `notes/z81/LIT.md` §1 F4).
* The toy has `H=1` and so never exercises `H|U`. Optionally add a toy with `H>1`. I found one by replay: `p=89, m=3, ℓ=2, H=2, U=2, F=15, A=B=8 (a=b=1), k=23, C=4, X=28`, then `k′=7, X′=24=U(ℓk′−U)`. This is exact for `4/89=1/24+1/356+1/2136` (third denominator `pℓX′/U`).
* `Review: none` should point to the review files once they are committed.

**Minor.**
* GRH for the m-supply may be avoidable, e.g. by taking m among the prime factors of `4pℓ²+1` after choosing ℓ. Since the supply is irrelevant to payment (F1), this is moot and needs no fix.
* The F1 screen is honest that the sign choice, not the operator, is what excludes squares. With `m≡1 (4)` and `(p/m)=1`, the same construction runs at squares.

## 3. Required fixes, by location

1. **§0 Result and §4, para 2:** state F1 explicitly, replacing the "tied class" sentence. Payment ⟺ `F|4pℓ²+1` ⟺ SMALL (3) at t=1. It depends on (ℓ,F) only. The §§2–3 supply never enters it. Any payable (ℓ,F) with `F≡−1 mod 4Hℓ` gives (5) without an initial matrix.
2. **§0 Label:** change "CONDITIONAL on standard spectral decomposition" to "rel." that decomposition. Scope (R) to the Maass components, since the discrete-series components are known (Deligne, Deligne–Serre).
3. **§3, last paragraph:** cut the GLN route to a pointer with the odd-χ / weight-1 caveat, or delete it.
4. **§4, para 1, last sentence:** rewrite the "does not suffice" sentence as in F4, and add the `ℓ∈[L,2L]` scope.
5. **§1 toy:** define or link (★). Optionally add the `H>1` toy above.
6. **§0 Review:** record this review.

**Triage:** NULL is confirmed. At most one FRONTIER §6 METHOD-CX line, merged with the existing root cause "large counts are of unpaid minima / before the repair" (HUB §0). Suggested wording: "Hecke/spectral supply of pre-repair states cannot select the payable divisor class, which is fixed by (ℓ,F)." There is no STATUS change.
