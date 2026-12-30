# Hostile cross-lab review (Opus, reviewer C): z133 SEL at `afd6c82ad`

Object: `notes/z133/SEL.md` at `afd6c82ad`, focused on the diff `9777c4cd0..afd6c82ad`. Only that note changed; no
scripts and no data were added. The diff adds the §4 "Derivation from the scalar formula" (normalized χ-Parseval and
χ-scattering unitarity descended from the torsion-free cover H = image of Γ(3M)), reformats §0 and drops "the ordinary
Mathlib dictionary" from the Label's list of external inputs. It also adds a Mathlib locator in §1 step 3, gives an
explicit Mellin factor in §3 and relabels the screens paragraph as F1–F4.
Author lab: GPT (Astra). Reviewer: Claude Opus (other lab), independent of the author.

**Verdict: ACCEPT-WITH-FIXES** (form only; no mathematical defect found in the new §4). No CLAIMED proof of ES; nothing
here bears on ES at a fixed prime. I found no major flaw and no service issue.

## 1. Line-by-line check of the new §4 derivation (hand-checked)

Setting: Γ = Γ₀(M) projective, K = 3M, H = image of Γ(K), D = [Γ:H], χ even mod q | M with f(gz) = χ(d) f(z).

| claim in §4 | check | result |
|---|---|---|
| χ is trivial on H and well defined projectively | d ≡ 1 (K) ⇒ χ(d) = 1; χ is even, so χ(−I) = 1 | ✓ |
| `σ_α(z)=γ(w_α z)` is the width-normalized Γ scaling | σ_α⁻¹·γT^{wj}γ⁻¹·σ_α = T^j, with w = M/gcd(M,c²) from `γT^jγ⁻¹=[1−acj, a²j; −c²j, 1+acj]` | ✓ |
| the H-width is K at every cusp; ±T^j is not in H | γT^jγ⁻¹ ≡ I (K) ⇔ K \| j, because gcd(ac,a²,c²) = 1. The minus sign would need K \| 2 | ✓ |
| the image of Γ_α in Γ/H has order r_α = K/w_α, so α has D/r_α lifts | Γ_α ∩ H = H_α = γ⟨T^K⟩γ⁻¹ | ✓ by hand; ✓ by brute force (§3 below) |
| `E_α^χ = r_α^s Σ_δ χ(δ) E_{H,δα}` | double cosets Γ_α δ⁻¹ H; the fibres of h ↦ Γ_αδ⁻¹h are H_{δα}; χ̄(δ⁻¹h) = χ(δ); Im((δσ_α r)⁻¹hz) = Im(σ_α⁻¹δ⁻¹hz)/r. The terms are independent of the representative δ for singular α | ✓ |
| `E_{H,δα}(δz,s)=E_{H,α}(z,s)` and ⟨f,E_{H,δα}⟩_H = χ(δ)⟨f,E_{H,α}⟩_H | H is normal; substitute z = δz′ in a fundamental domain of H | ✓ |
| the pairings vanish for nonsingular α | for δ ∈ Γ_α, E_{H,δα} (scaling δσ_α(r·) = σ_α(r·)T^{j/r}) equals E_{H,α} literally, so ⟨·⟩ = χ(δ)⟨·⟩ with χ(δ) ≠ 1 | ✓ |
| `D⟨f,E_α^χ⟩_Γ = r^{s̄}(D/r)⟨f,E_{H,α}⟩_H` | ∫_{H\ℍ} = D∫_{Γ\ℍ} for Γ-invariant integrands; conjugating r^s gives r^{s̄} | ✓ |
| `Σ_δ\|⟨f,E_{H,δα}⟩_H\|² = D\|⟨f,E_α^χ⟩_Γ\|²` at Re s = ½ | ⟨f,E_{H,α}⟩_H = r^{1−s̄}⟨f,E^χ⟩_Γ, so the sum is (D/r)·r^{2−2σ}\|⟨f,E^χ⟩_Γ\|² = D r^{1−2σ}\|⟨f,E^χ⟩_Γ\|², which equals D\|⟨f,E^χ⟩_Γ\|² at σ = ½ | ✓ |
| the measure is unchanged | ‖f‖²_H = D‖f‖²_Γ. The discrete part: choose χ-isotypic orthonormal bases in each finite-dimensional eigenspace; with v′ = D^{1/2}v one gets \|⟨f,v⟩_H\|² = D\|⟨f,v′⟩_Γ\|². Then divide by D | ✓ |
| Södergren (4.6)–(4.7): dt/(2π) on t > 0 for raw pairings, so dt/(4π) on ℝ | **source read** (arXiv 1103.3444v1 pp. 15–17): g_ℓ = (2π)⁻¹∫fĒ_ℓ and ‖f‖² = Σ\|c_m\|² + 2πΣ∫₀^∞\|g_ℓ\|². Evenness in t follows from (4.2) and the unitarity (4.5) of Φ(½−it), also for complex f. The normalization \|C_k\| = 1 is on pp. 7–8 (for n = 1 the cell length is 1, and H is torsion free) | ✓ |
| constant terms at the lift δβ: `χ(δ) r^s c_β`, `χ(δ) r^{1−s} b_β` | F(δσ_β(rz)) = χ(δ)F(σ_β(rz)). The average over a period-1 window in z is an average over r unit periods of F∘σ_β at height ry. At nonsingular β, ξ^r = 1 because ξ^{M/w} = 1 and r = 3M/w, so the geometric sum vanishes | ✓ |
| Φ^χ is unitary, and the ∞-column/row has squared norm 1 | the lift formula gives an explicit H-Eisenstein combination, so B_H = Φ_H C_H by definition and no uniqueness lemma is needed. Both coefficient vectors scale by D in squared norm (D/r lifts × \|r^{s}\|² = r). Φ_H is unitary by (4.5), so c ↦ b is an isometry of a finite-dimensional space onto itself and Φ^χ is unitary. Both rows and columns then have norm 1, which covers TTL Step 7's `Σ_𝔠\|φ_{𝔠∞}\|²=1` whichever index convention is used | ✓ |
| `t=0` is immaterial | it is a null set for the dt integral; t_j = 0 stays in the discrete spectrum, consistent with TTL2 | ✓ |
| the constant projection for principal χ | the residual space is constants only (§3), the constant is orthogonal to cusp forms and its continuous transform is 0. TTL's P_χ is already compactly supported mod Γ (TTL Step 0), so no L² extension is even needed | ✓ |

The finite-cover conversion is correct and self-contained relative to scalar spectral theory for one torsion-free
finite-covolume group. That theory is Södergren (4.1)–(4.7), citing Cohen–Sarnak; it is not GLN. It confirms exactly
the two normalizations used by TTL Prop. 5.1 Steps 1 and 7: the measure (4π)⁻¹Σ_{singular 𝔠}∫_ℝ dt with
width-normalized E_𝔠(·,s,χ) = Σ χ̄(γ) Im(σ_𝔠⁻¹γz)^s (the DI convention), and the unitarity of the scattering matrix.
UNIFORM §3, first bullet ("unitary scattering … squared norm of the scattering column is one") and its "Alternative"
route use exactly these two facts, and the conversion supplies them for every even χ, including the case where all
cusps are singular when q² | M.

**Reflection (Sign convention).** Write ũ(z) = u(−z̄). Then −\overline{gz} = g′(−z̄) with g′ = [a,−b;−c,d] ∈ Γ₀(M), so
ũ(gz) = χ(d)ũ(z). This is the **same** χ (✓). The Fourier coefficients satisfy ρ̃(n) = ρ(−n), and the map is unitary
and commutes with Δ. TTL Step 6's "χ̄" and the HN:1061 parenthesis are harmless, because the large sieve is applied
to all even χ. The note's correction, which is the TTL2:94 reading, is right. Complex conjugation, not reflection, is
what sends χ to χ̄.

## 2. Spot checks outside the diff (cursory, for consistency)

* §3: the bottom rows of γ⁻¹h are ≡ v (mod K). The ellipse Q_z ≤ X has area πX, because the form matrix
  [[|z|²,x],[x,1]]/y has determinant 1. The Möbius sum runs only over b coprime to K, the error is O(√X log X), and
  the only pole at Re s > ½ is at s = 1, with a z-independent residue. So the residual space is the constants (✓). The
  K-period integral equals 3 times the M-period integral because γT^Mγ⁻¹ ∈ Γ(M) ⊂ ker χ (✓).
* §2: "q² | M ⇒ every cusp is χ-singular". Since c²w = lcm(M,c²), q² | (cw)², so q | cw and ξ = 1 (✓).
* The F1–F4 labels match FRONTIER §4 lines 1–4 (✓).

## 3. Independent replay (computation)

The script ran in a fresh `mktemp -d` under `ulimit -v 2000000` with `timeout 85`, in a single process. It took
seconds and used well under 1 GB. It works with G = image of Γ₀(M) in SL₂(ℤ/K), K = 3M, modulo ±I, acting on
±-primitive vectors mod K (the cusps of H). For M ∈ {4, 8, 9, 12, 16, 18, 25} it checks that:
* the number of orbits equals the number of cusps of Γ₀(M): 3, 4, 4, 6, 6, 8, 6 (✓);
* every orbit size × r_α = D, with r_α = K/w_α and w_α = M/gcd(M,c²) computed from a coprime lift (✓, no failures).
  The projective D values are 96, 384, 729, 648, 1536, 1458, 6000.

This confirms the lift count D/r_α used in §4. The scattering matrix was **not** verified numerically; the unitarity
argument is algebraic and was hand-checked above.

## 4. Required fixes (form)

1. **§0, Result/Scope.** §4 now audits part of the density argument. It covers the χ-Parseval measure, scattering
   unitarity and the reflection convention for TTL Prop. 5.1 Steps 1, 6 and 7, and UNIFORM §3. Yet Scope still says
   "No audit here of the density argument past the spectral input". Add one sentence such as: "§4 additionally derives,
   for every even χ, the χ-Parseval measure dt/(4π) over singular cusps and the unitarity of Φ^χ, PROVED rel. scalar
   spectral theory on the torsion-free cover (Södergren (4.1)–(4.7)), and confirms the χ-preserving reflection. No
   other step of the density argument is audited."
2. **§4, the `Φ^χ_{α∞}` index.** State the convention: TTL's φ_{𝔠∞} is the y^{1−s} coefficient at ∞ of E_𝔠. Also add
   that unitarity makes both the row and the column sums equal to 1. UNIFORM says "column" and TTL sums over 𝔠, so the
   reader should not have to reconcile the two.

## 5. Optional

* Add that TTL's P_χ is compactly supported mod Γ (TTL Step 0), so the "L² extension" sentence is not needed for the
  application.
* The Label no longer lists "the ordinary Mathlib dictionary". That is acceptable, because §2 argues the dictionary
  and Scope already disclaims a formalization. It would still help to keep a word saying that the Lean-to-classical
  reading is a paper argument.

## 6. Coverage and what was NOT checked

* **Checked:** the whole new §4 derivation, by hand. Södergren's §§2.1 and 4.1, eqs. (4.1)–(4.7) and the |C_k| = 1
  normalization, by reading the arXiv v1 text. The reflection, by hand. The §3 lattice count and residual argument,
  cursorily. The §2 claim that every cusp is singular when q² | M. The lift counts, computationally (7 levels).
* **Not checked:**
  * the Young (§§3.1, 8.3, (8.6)–(8.7)), Humphries and DFI locators, including the claim that DFI §4 assumes a
    primitive conductor equal to the level;
  * the GLN projection of §1 and all Lean/Mathlib line locators, including the new `InfinitePlace/Basic.lean:549–569`;
  * Sutherland's report;
  * the Eisenstein-coefficient normalization inside Drappeau's or DI's large sieve; §4 fixes the Parseval measure but
    does not convert φ_𝔠(n,t) normalizations;
  * UNIFORM's own arithmetic;
  * everything in TTL Prop. 5.1 beyond Steps 1, 6 and 7.

## 7. Triage

The §4 addition is a supporting consistency lemma: TTL/UNIFORM normalizations confirmed from scalar theory. Class:
NULL/DATA-level confirmation inside an existing RECORD-candidate note. Keep the note's triage "RECORD candidate input
only (paired with UNIFORM)". STATUS delta: none from §4. This counts as one cross-lab review of the §4 addition and
of the reflection paragraph.
