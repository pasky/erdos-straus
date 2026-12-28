> Independent Opus 5.5 review of the z120 pin `4e3cc6b04` (2026-12-28 UTC). Line numbers and verdicts refer to that pin.

# Review: z120 `INVERSE.md` §§9–14 (cross-lab Opus review of Astra work)

**Pin:** `4e3cc6b047020fe0d9c099e9e07c006f458b6d96`, `notes/z120/INVERSE.md` lines 357–772 and `scripts/z120_inverse.py`.

**Scope:** §§9–14 (equations (27)–(46)), together with the parts of earlier sections they depend on: (17), (19), (20), the λ=1 constant in (18), the (26) normalisation and the §7.5 Cauchy comparison. §§1–8 were reviewed separately. I treat §2's (7)/§2.3 transfer and the bulk of the (18) proof as interfaces.

**Method:** I checked the derivations by hand, ran the lane script, and ran three independent small numerical controls of my own. Nothing was edited.

## Verdict summary

| Item | Verdict | Severity of issues |
|---|---|---|
| §9.1 (27) root identity, incl. h=0 / F(0)=0 caveat | ACCEPT | – |
| §9.2 (29)–(30) flat-top arc identity | ACCEPT | – |
| §9.3 Theorem (28) (aligned partial spectrum at every p) | ACCEPT | cosmetic |
| §9.4 (34)–(35) exact Möbius cancellation | ACCEPT | – |
| §9.5 large-kernel positive term on resolved arcs | ACCEPT | – |
| §10 shape-uniformity (positive half and both counterexamples) | ACCEPT (all-prime version only sketch-checked) | – |
| §11 smoothed-h positivity via CRT steering | ACCEPT | – |
| §12.1 (37) conditional mass formula | ACCEPT-WITH-FIXES | local, documentation |
| §12.2 per-t exact erasure | ACCEPT | – |
| §13.1 (38)–(39) linear interpolation | ACCEPT | – |
| §13.2 (40) joint erasure | ACCEPT | – |
| §14 (41)–(42) marked-prime minorant and sufficiency | ACCEPT-WITH-FIXES | cosmetic/framing |
| §14.1 (43) calibration (prime mean/probability) | ACCEPT (interface-level) | – |
| §14.2 (44)–(45) forced supply at every p | ACCEPT (sketch-level; constants astronomically small) | local, documentation |
| §14.3 (46) initial cofactor range at every p | ACCEPT | – |

**No fatal errors.** None of §§9–14 claims ES, eventual ES or a pointwise lower bound for the count, and the scope statements are accurate. Every pointwise-in-p claim I checked is really pointwise: the averaging is over the test variables t, b, n and r, never over p. The only averages over p are (43) and §10's positive half, and both are labelled.

## Detailed checks

### §9.1, identity (27)
- **Derivation.** I re-derived (27) from (19) by substituting n→nh². This uses χ(h²)=1 for h≠0, roots z→hz, and the n=0 axis folded into B(0).
- **The h=0 case.** The direct computation gives Σ_z B(z) = A(0) − √p·F(0)·Σ_{n≠0}χ(n)Ĝ(n). This uses Gauss sums with ε_p=1 and χ(−1)=1. So the origin caveat in the note is exactly right, and the support condition F(0)=0 is a genuine hypothesis, correctly flagged.
- **Script.** `root_checks` verifies this with an arbitrary F having F(0)≠0, at p=17, 41, 73, to 1e−10.

### §9.2, identities (29)–(30)
- **(30).** For |h|≤p^.493 we have 4th² ≪ p^.996, and de ≡ 1 mod 4 forces de = p+4th². The congruence d ≡ −1 mod 4t follows from e ≡ −p mod 4t. For the sign, χ(x) = (p/d) = (−t/d) = −1. I checked this separately for odd t′, using (t′/d) = (−1/t′)(−1)^{(t′−1)/2} = 1, and for even t, using 8|4t ⇒ (2/d)=1.
- **Window argument.** 1/(qd) ≫ p^−.485 > 1/H, so every nonzero frequency difference falls outside the support of ψ(H·). At the zero difference all derivatives vanish (ψ is flat there), so each Taylor monomial evaluates to 1. Restoring the k-tails is harmless: each h has only p^{o(1)}·X^.01 root rows.
- **Script.** It checks (30) at p=8813281 for t≤20, d<1000, |h|≤10.

### §9.3, Theorem (28)
- **(31).** Hensel lifting of simple roots holds because ℓ∤8tr. The non-q prime count 1+(−pt/ℓ) and Σ_t L_q(t) = μ²(q) (one t per unit r, then two Ramanujan sums) are both correct.
- **Margins.** (32): .30/10 − 11/400 = .0025 > .0018. Rounding: p^{.31+.01−.36}Q².
- **(33).** The HB bound gives (S+B)^{1/2}‖α‖‖β‖ = q p^{o(1)}(1/(j²√B) + 1/(j√T)), as stated. The structure t = 2^ε j² s with (s/b) is already in Jacobi form, so no reciprocity is actually needed.
- **Small b.** The CRT mean-zero argument is correct.
- **Constant.** Σ_{q odd} μ²/q² = (15/π²)/(5/4) = 12/π². I also checked that this equals the prime-average (26): the local factor (1−1/ℓ)(1+1/(ℓ(ℓ−1))) + 1/ℓ = 1+1/ℓ², obtained by averaging d/φ(d) over t.
- **The "≥40×" claim.** C_fC_g ≤ a·√(.1·.0641) ≤ (.1/1.2)a, and the ratio is (48/π²)/(1.32·.0833) ≈ 44.

### §9.4, cancellation (35)
The b|N local-solvability condition and the unique lift are right. Σ_{b|q|d} μ(q/b) = 0 for b<d, so only b=d survives and the total is d·[d|N]. The script checks (35) against direct roots on 3,506 projections, and checks the total.

### §9.5, large-kernel term
- **λ=1 roots.** They satisfy |z| ≪ p^.506 < p/(2H), so they lie on the flat part of the 0/1 window. That window therefore captures all of Z_D[1].
- **Other λ.** j≠0 because λ is a non-square, and also because p∤mn when |m|,|n| < p/2. Ideal counting gives τ(|jp|)² ideals, and units cost O(log p). The total p^{.49}Q³·p^{−1/2+o(1)} saves a power.
- **λ=1 constant in (18), spot-checked as a dependency.** The Fresnel integral ∫₀^∞ f̂(z²/4)dz = (1−i)C_f/2 holds. Q₁(r) = (1+(−i)^r)/2 holds. The P_t(r) identity is the Landsberg–Schaar identity (derived independently). The t-mean (1−i)/(2√r) uses #{z²≡0 mod r} = 1 for squarefree r. Together these give Re(·) = −1/(2√r) at r≡1 mod 4 and 0 at r≡3, hence C_fC_gB_p/16. Agreed.

### §10, shape uniformity
- **Positive half.** The binning argument (mean absolute error L√B against centre L², replacement error R/B per atom) is fine, given §2.3.
- **Counterexample.** The IFT step is correct: u^{−1/2}, u^{−3/2} and f/u are independent, because αu^{1/2}+βu^{−1/2} has at most one positive zero and so cannot vanish at both ends of a positive component.
- **All-prime version.** I followed its exponent bookkeeping only (.506+.02j+κ/2 pairs, p^{.006−.01j+κ/2} cost). I did not re-verify the (28) part in detail.

### §11, CRT steering
- **Covering lemma.** E cos² = (ℓ−2)/(2ℓ−2) for ℓ∤n, and the tent/Parseval bound is O(R·2^{−k+o(1)} + R^{−2}).
- **Reserved blocks.** The independence is legitimate *conditionally on S₀*, because the net property is translation invariant. The text's "restoring the common translation" is a bit compressed, but correct.
- **Root positions.** The coefficients a_ℓ = r_ℓ(nM/ℓ)^{−1} are independent uniform units.
- **(36).** The exact inverse-Euler-factor convolution has the right sign, (−1)^{Ω(j)} with χ₀(ℓ)=1. The j>1 cost is O(1/log L). The β window (.256, .354−σ) is consistent.

### §12.1, mass formula (37)
The structure is correct: π(q) = (1/q)∏2ℓ/(ℓ+1), and L_t = L(1,χ₀)/L(2,χ₀²) up to Euler factors, with a Siegel lower bound. The conductor is squarefree apart from 8, which is handled by Z56 Lemma 3.1. The margins are positive but extremely tight and not stated (Fix 2 below).

### §12.2, per-t erasure
- The entrywise-relative error on a nonnegative Gram matrix gives an operator error ≤ p^{−δ}‖G‖ by monotonicity.
- The Schur sum is Σ_r (q,r)2^{ω(r)}/r = p^{o(1)}.
- The per-prime orthonormal system has off-diagonal transform entries √ρ/√(1−ρ) ≈ √(r/q).
- Sup cost ΔK = p^{−.35+.044} ≤ p^{−.30}. Correct.

### §13.1, linear interpolation (38)–(39)
- c_q(1+p(4t)^{−1}) = c_q(N). The windows are disjoint for q ≤ 2D at H = p^.8, since 1/(4D²) ≫ 2/H.
- The unsigned period mean is μ²(q)/q, so (38) unsigned reproduces (28).
- The sign in (39) is correct.

### §13.2, joint erasure (40)
- **Block structure.** E_μ V = 0 and c ∈ {−1, (ℓ−1)/(ℓ+1)}, so the lower-triangular form holds. 2K₁³ = 2p^{.087} < p^{.088}.
- **Collinearity step** for p^.40 < |λ| ≤ p^.47: the determinant is ≤ Q²p^{.998} = o(p), and the multiple is ≤ q p^.188. Correct.
- **Frequency-sector bookkeeping.** ΔF̂ ≤ p^{−.925}. The pair count is p^{.773}. The net is p^{−.012} at the extreme D, and still a power saving at smaller D.
- The barrier is real: every Z vanishes while (18), (28) and §9.5 are retained.

### §14, marked-prime minorant (41)–(46)
- **(41).** c_{ℓj}(N) = (ℓ−1)c_j(N) for ℓ∥d, ℓ|N, and ℓ² > 2D. So R is an exact sub-count, and the signed reading coincides because −χ(d)=+1 at hits.
- **(42) sufficiency arithmetic.** R ≥ ηaM/8 = .125ηaM against Z[1] ≤ (1.32/16)(η/1.2)aM ≈ .069ηaM, so E>0 follows. M* ≥ 1.39ηM.
- **(44).** The reduction of t∈(T,2T], ℓ|p+4t to {a/4 − p/(4ℓ)} is right. The Vaughan identity is the standard U=V form. The u-ranges are about 88–334 inside the claimed (10, 500). The bounded-order differencing does save a fixed power, of order N^{−1/(8l·2^{l−2})} with l up to ~500.
- **(45).** I verified the prime-power identity (1+[ℓ∤j]/(ℓ−1))·c_{ℓj}(N) = ℓ·c_j(N/ℓ) case by case (a=0; 1≤a≤v−1; a=v; a>v). The script also checks it. Each d has at most 60 < 64 marked primes.
- **(46).** The class condition bℓ ≡ p+4a mod 4j gives the fractional-part interval. Σ_a* c_j(p+4a) = μ²(j), and the error sum X^{κ₁−δ′/7} is a power saving. The result is (12/π²)B′.
- The claim that B′ and the j ≤ X^{κ₁} part of C′ survive the §13.2 erasure is correct, since ℓj ≤ p^.029 = K₁.

## Replays

**Lane script.** `ulimit -v 1800000; timeout 600 uv run --offline --no-project python -B scripts/z120_inverse.py` passes and matches every count in §8:
- 7160 / 149 / 26 / 214 rows;
- 3,506 divisor projections, 2 hits;
- 160 linear resonance projections, 3 positive, 46 prime-power tests;
- both 1e−10 phase checks.

**Script coverage.** The script tests **identities only**: (27) at all h, (30), the ρ formula, (35), the Σ_q(35) cancellation, the (41) and (45) coefficients, and Landsberg–Schaar. It has no numerical control of (28), the signed vanishing in §13.1, (37), (44), (46), §11 or the erasure constructions. §8 says as much.

**My controls** (scratch only, `/tmp/rev_inv`; not asymptotic; smooth bump on (1,2), D=2·10⁵, t∈[20,400]):
1. **(28) arithmetic partial spectrum.** I summed the RHS of (29) over q ≤ 15, using (35), which the script checks against direct roots. At p ≈ 10¹², 3·10¹² and 7·10¹² the ratio to (a/4)H·Σμ²/q² is **0.981, 0.992 and 0.957**. Over the same rows the actual weighted hit count, as a ratio to (3/π²)aH, is **3.6, 0.0 and 15.1**. This is a concrete illustration of §9.4: the partial spectrum is stable while the tail U_D is of full size.
2. **§13.1 at q ≤ 15.** The unsigned/prediction ratio is 0.987 and 1.013; the signed/prediction ratio is −0.003 at both primes. This matches (38).
3. **(44) analogue.** With T=2000 and ℓ ∈ (2·10⁴, 2·10⁵], the ratio Σ_t t^{−1}#{ℓ|p+4t} / (log 2·S) is 0.93–1.07 across four p, consistent with the §14.3 asymptotic at j=1. (The last of the four moduli was not checked for primality; the statistic does not need it.)

## Required fixes

1. **(local, documentation) §0 Label / dependencies.** List them per section:
   - Burgess: §§9.3, 11.2, 12.1, 13.1.
   - Vaughan's identity plus fixed-order van der Corput: §§14.2–14.3, in addition to Erdős–Turán.
   - Implicit function theorem: §10.
   - Siegel: §§12–13, and say that the constants there are ineffective.

   State that δ′ in §14.2 is astronomically small (differencing order ≈500). Consequently σ, κ₁ and the bump width η ≪ σ needed for "C′ ≥ −B′/2 suffices" are astronomically small too. "Explicit in principle" is true, but readers should not infer a usable scale.
2. **(local) §12.1, state the margins.** As §8 does for §7, write them out:
   - Large b, Burgess r=400: .251/400 − 401/640000 ≈ **9.4×10⁻⁷**.
   - Series tail, r=100: −.00261 + 1.01·.002525 ≈ **−6×10⁻⁵**.
   - Rounding: p^{−.001}.

   All three are correct but razor-thin. Any later change to J (t up to X^.01), the .261 cut or the K² = p^.088 range would break them.
3. **(cosmetic/framing) §14 and the second-pass Map.** "Genuine minorant" should say plainly that R and R′ are, by identity, **sub-counts of hits**: rows with a marked prime factor. So R > 0 at a prescribed p is a restricted form of the target, not a relaxation, and all the content is in the B/C split. The heading "entirely in the large denominators" describes (41) only. The (44)–(46) markings have parent denominators ≤ p^.029, which is why §14.3 correctly finds them retained by the erasure.
4. **(cosmetic) Notation collisions.**
   - K: |S|, hit count, p^.044.
   - M: modulus, prime product M_t, mass M(q), (#D)H_J.
   - B: B(z), B_p, the (41) sum, dyad sizes.
   - C: C_f, the (41) sum.
   - Also R, σ (§11 vs §14), and the subscript on a_D although it is independent of D.

   Renaming the (41) sums would remove most of the ambiguity.
5. **(optional, coverage)** Add small-scale, explicitly non-asymptotic controls like controls 1–2 above to `z120_inverse.py`. They demonstrate the §9.4 instability cheaply.

## Residual uncertainty and what I skipped

- **Interfaces, not independently verified:** §2's (7) and §2.3 transfer, which (26), §10's positive half and (43) rest on; the full (18) proof beyond the λ=1 constant (§7.2's large-r and residue errors, §7.3's large-sieve range, §7.4); Heath-Brown's theorem in the cited form; and Burgess for progressions, used as standard.
- **Checked only at sketch level:** §10's all-prime (28) bookkeeping; the (43) R-centre argument with non-bounded-variation weights; and the j-uniformity of the δ′ discrepancy in §14.3 (residue splitting mod 4j inside Vaughan). I found no flaw but did not write these out in full.
- **Priority:** (44) is close in spirit to classical results on the distribution of {x/ℓ} over primes (Vinogradov, Karatsuba). The note claims no priority, and I did no literature check.
- **Skipped:** §§1–8 (reviewed separately), Lean, external manuscripts (not needed), and bulk searches.

The verdicts fit the note's own scoping: (28), (46) and §9.5 are pointwise *partial-spectrum* evaluations, not minorants of the count. §§10, 12 and 13 show that they cannot force a hit by themselves.
