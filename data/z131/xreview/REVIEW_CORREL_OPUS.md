# Hostile review: z131 CORREL (`notes/z131/CORREL.md` at `7cd06b59e`), Opus

Reviewer: Claude Opus (side agent z131-rcorrel); the author is GPT Astra, so this is a cross-lab review.
Object: `git show 7cd06b59e:notes/z131/CORREL.md`. The diff `a0563abc2..7cd06b59e` touches only this note, with no scripts
or data.
Primary source read: Hughes, arXiv:2612.15815v1, `h.txt` lines 352–372 (bands, κ₀), 1430–1540 (§4 model, (4.1)–(4.5),
Thm 24), 1640–1775 (Lemmas 26–27 and the proof of Thm 24), 1775–2380 (all of §8: Thm 28, Lemmas 29–32, moment,
pairings, restrictions, major arcs), 2445–2475 (Lemma 35), and Remarks 39 and 44. The PDF SHA-256 matches the note
(`a30be129…5bda`).

**Verdict: ACCEPT-WITH-FIXES.** I found no substantive error in §§1–5 within the coverage below. The fixes are about form,
statement hygiene and labels. No CLAIMED proof of ES is involved: the note is correctly scoped as a sign input.
**Triage:** I agree it does not go to STATUS; a WAVES line only. "NULL" is a misnomer for a positive lemma, but it is
harmless under the gate.

## 1. What §2 claims, and whether it is an honest delta on Hughes §8

Lemma (2) is Hughes's Thm 28 with three changes:
* (a) the shift ν is uniform for `|ν|≤l^C`, not fixed;
* (b) α is an arbitrary 1-bounded coefficient, not admissible (Möbius-type);
* (c) the band coefficient is ξ=χ=(·/p), and the major-arc saving comes from χ on band primes via GRH, not from α
  through Lemmas 29/30/34.

The note says correctly that Thm 28 does not apply as stated (h.txt 1777–1797, "Implied constants may depend on ν"), and
that Hughes explicitly did not attempt `|ν|≤L^C` (Remark 44). So the ν-tracking is the new content. I audited it
**occurrence by occurrence**: I grepped every ν in §8 (h.txt 1775–2380) and checked that §§4–7 contain no shift at all
(they see only ϱ and Z; Hughes, line 1489: "These are all the properties of ϱ and Z that we use").

| ν-occurrence in Hughes §8 | where in CORREL | cost claimed | my check |
|---|---|---|---|
| (d,ℓ)\|ν ⇒ (d,ℓ)=1 in the noncoprime-pair divisor bound (p. 30) | §2.1(1) | none (band primes > \|ν\|) | ✔ `f=exp(w₁)≥exp(l^κ/4)≫l^C` |
| comparison term: each k′ allows O(\|ν\|) values of ℓ′ (p. 31) | §2.1(1) | `l^C` on Σ\|D(a,b)\| | ✔ the factor is linear in \|ν\| and appears once, not raised to R |
| \|H_ν\|≤\|𝔐_ν\|=\|𝔐₁\| (×ν is measure preserving) | implicit | none | ✔ |
| primitivity: \|t\|≪\|ν\|Y=o(Z) | §2.1(2) | none | ✔ Y≤exp(O(l^ϑ)), Z=exp(l^{1−κ}) |
| t=0 comparison terms | §2.1(2) | none | ✔ ν-free (`\|H_ν\|≪l^{3A₀}/Y`) |
| Lemma 31(i)–(v), (8.2): diag(1,−ν), ϱ=νr, kernel ν-free in z-coords, (D,ν)=1, p∤ν | §2.1(3) | none | ✔ exact identities; list primes > \|ν\| |
| C_pos depends on ν (\|z₁\|≪\|ν\|Rd₀Y, p. 33) | §2.1(3) | `exp(O_C(R log l))` on the absolute path mass | ✔ the box-count term R·log(C_pos R d₀Y) of (U3) gains `R·C log l=o(l)` |
| Thm 24 uniform in ϱ and Z | §2.1(3) | none | ✔ stated at h.txt 1511–1513; the proof (Lemmas 26–27) uses only (4.2), the tests and τ-ratios |
| (8.5) averaged at the root by r↦−νr | §2.1(3) | none | ✔ pushforward of Haar under r↦−νr mod 1 is Haar for integral ν≠0 |
| boundary derivatives ≪\|ν\|\|z_j\|; ρ′_j=−ν/τ_j² | §2.1(3) | e^{o(l)} | ✔ recomputed `d/dr[τ(w)/τ(z)] = −ν det(z,w)/τ(z)²` |
| pairings: an edge meets O(\|ν\|) slope intervals | §2.1(4) | `Σ‖h_j‖²≪(1+\|ν\|)‖f‖²` | ✔ enters (8.11) as \|ν\|^{1/2}, not to the power R; `#_j` is ν-free |
| major arcs: O(\|ν\|L^{2A₀}) arcs, q≪\|ν\|L^{A₀}, disjointness | §2.2 | log powers | ✔ (widths are actually O(l^{A₀}/(\|ν\|Y)), which is better than claimed) |
| kernel K(z,ζ): "support in a fixed compact set" fails for growing ν | §2.2 | derivative/support bounds, H₀ | ✔ derivatives per order ≪ l^{A₀}(1+\|ν\|); support area ≪ 1+\|ν\|; the note's l^{(A₀+2C+2)j} is generous |

**Parameter chain** (§2.1(4)), checked:
* κ=.05 < κ₀=min(ϑ,(1−2ϑ)/3)=.2 at ϑ=.2; 2ϑ+3κ=.55<1.
* c=2 gives (U5) `w_{i+1}=16w_i=8c w_i`.
* Thm 24 with its C=1: R=l^{.3}≤l, and f≥l^{4K+1} trivially.
* The three terms of (4.5) are o(l^{−E}) for A₀>E+2 and K≥(2E+4)/κ: `√(R(J+1)^{−K}) ≤ l^{.15−E−2}`.
* Final `Q_Y−Q_maj ≪ xY l^{1+C−E} ≤ xY l^{−2D−C−19}`, against the target l^{−2D−6}.
* The (U1)–(U3) sizes hold at any start `l^κ/4≤w₁≤l^κ`, and every C♭ condition of Remark 39 is automatic because f
  beats every log power.

**Minor-arc α-independence.** I confirmed that Hughes's §8 minor-arc chain uses only the size, the support and the
Z-roughness of k,s (h.txt 2047 "Only roughness of k and s has been used"). The admissibility of α enters only in the
major arcs (Lemma 30 at h.txt 2362–2370). So (b) is legitimate exactly because (c) replaces the major arcs.

**Major arcs via χ (§2.2).**
* `χψ` (ψ mod q≤|ν|l^{A₀}<p) is nonprincipal.
* The GRH bound: Borel–Carathéodory on the disc of radius 1.49 at 2+iτ (which reaches σ=.51, zero- and pole-free
  under GRH and nonprincipality), Cauchy at σ≥3/4, and truncated Perron at height y. This gives
  `Σ_{r≤y}χψ(r)r^{it} ≪ y^{3/4}l^{O(1)}` uniformly for |t|≤x². I checked it line by line; it is fine, and even y^{1/2}
  is available.
* The weight `ψ₀(rd/Y)e(νλrd/Y)` has variation ≪1+|νλ|≪l^{A₀}.
* `r∈P₁` forces `4Y/d>f`, so the saving `(f/4)^{−1/4}=exp(−l^κ/16+O(1))` beats every log power.
* The pointwise sup bound on B_λ then replaces (8.15) and Lemma 34 by plain Cauchy with (8.14). This is valid and
  simpler than Hughes's route, since his ξ was arbitrary.

**Conclusion on §2:** this is a faithful, complete shift ledger for Hughes §8. Every ν-cost is polynomial in l and
enters additively or as a fixed power, never compounded over the 2R steps. Its correctness is **relative to Hughes
Thm 24, Lemmas 25, 31, 32 (proof structure) and 35 being correct** (unrefereed, not audited here; §5) and to Dirichlet
GRH.

## 2. §§3–5: application, moments, tilt (hand-checked)

**§3 (the identity behind (3)).**
* `mk=u n_s ⇒ mk+(u−s)=s n_u`, and `B|b ⇔ mk≡−u (4suB)`, which forces u|m because k>u is prime. Conversely each
  (m,k) returns b=Bj.
* Tested primes exceed L^A, so tests on n_s are tests on m.
* On the n_u side, `n_u=a·(h/s)` with h/s band-free gives exactly one a or none. So `χ(a)γ(h)` reproduces
  `χ(n_u)W(n_u)/6`.
* Sizes: N′≈X^{.18}≥x^{1/6}; primes in Q exceed Z.
* Perron: the error x^{−3} per pair at half-integer endpoints, and mass O(log x) on line 1/log x, uniform via (2).
* Losses: L^{O(A)}, covered by D=D₁+10A+20, C=A+2 (`L^A≤l^{A+1}`).

**§4.**
* Disjointness of the classes mod q for q>|s−u| holds, including the q|b exclusion. TV O(1/q²).
* The truncated subset-inversion bound `binom(T,j)≤binom(T,r)binom(r,j)` is correct, and the majorant transfers
  termwise. The CRT moduli are ≤X^{.38+o(1)}.
* The second moments: `E(T₀−Mm₀)² = ΣE W_s² − M m₀² + O(M²L^{−D₁}) ≪ Mμ`, and the Chebyshev threshold Mm₀/4 gives
  the 1/(Mμ) exceptional fraction and ≥Mm₀/4 mass of each sign.
* m₀≍_Aμ: the band factor `→(log 2)/2` per band and the Q factor `log(.19/.18)=.0541` are constants of K(A).

**§5 (numerics replayed in a throwaway scratch directory under `uv`, <1 s).**

| quantity | value |
|---|---|
| D(.55) | .1211896 (the note writes .12118…, ✔) |
| D(.5505) | .1208910 |
| D(.5505) with the η=5·10⁻⁶ correction | .1208937 < .121 ✔ |
| .36−.121 | .239 > .233 ✔ |
| D(.5) | .15343 |
| δ+D(.5) at δ=.23 | .3834 < .39 ✔ |

Further checks on §5:
* μ=L^{−D(ρ)+o(1)}, since the reciprocal mass of P₀ is `w−3log w+O_A(1)`. The w^{−3ρ} and w³ factors are L^{o(1)}.
* Tails: small primes have mass log w+O(1). With r=w/√log w, the saving is `L^{−(1−o(1))√log w}`. The large-prime
  r-of-4r product is ≤n_s^{1/4}<X^{.3}.
* (4a): 𝓜⊂P₀∪bands for A=1. The q²-union bound is as stated.

## 3. Required fixes (by location)

1. **§2 Lemma statement.**
   * χ is never defined there: the section switches to "notation local to Hughes", where χ denotes characters mod q.
     State it explicitly as `χ=(·/p)`, p prime, `log p≍log x`. More generally, any character of modulus ≤x^{O(1)} all
     of whose twists by characters mod q≤l^{O(1)} are nonprincipal would do.
   * State in the Lemma itself that it is **rel. Dirichlet GRH**, because §2.2 is the only place GRH is used.
2. **§2 notation.** C is overloaded three ways:
   * the shift exponent in CORREL;
   * Hughes's `|β|≤L^C`, which is 0 here;
   * Thm 24's `R≤L^C`, which is 1.

   Rename the shift exponent (e.g. C_ν). Say once that every L^{2C} of Hughes (8.1), (8.4), (8.11) and (8.12) becomes 1,
   and that the l^{C_ν} factors are the new ones.
3. **§0 Label.**
   * Add Lemmas 25 and 32 and (4.2), (5.4) to the cited Hughes inputs. Lemma 32 is re-run in §2.1(3) with ν-uniformity
     and is the heart of the transfer.
   * Use the project wording "Lean-checked Dirichlet GRH (unrefereed; deduction not formalized)", in line with STATUS.
   * Update "Review: none" to point to this file.
4. **Dangling links.** `DENSE.md` (§1 Use) and `COVER.md` (§5) do not exist in the tree at `7cd06b59e`; they exist only
   on other z131 commits. Make sure they land together, or mark them as forthcoming.
5. **§5 typo.** "q>L^{10A+20}" should be the P₀ floor `L^{10A+9}` of §1. Either works for the collision bound, but the
   text is inconsistent.
6. **§2.2 (cosmetic).** The arc widths are `O(l^{A₀}/(|ν|Y))`. The weaker stated bound is harmless.
7. **F3 screen wording.**
   * "Primality in the conductor argument" is imprecise. The proof uses only that (·/p) is nonprincipal, with band and
     tested primes coprime to p.
   * For a non-square composite modulus (Jacobi symbol) the same statement would go through essentially verbatim, with
     ξ∈𝔻 via Hughes's σ-randomization if band primes divide the modulus.
   * So F3 does not discriminate here. Say so; it is not a problem, since no ES conclusion is drawn.

## 4. Stress points considered and dismissed

* **Is (2) "too good"?** With γ=χ, α=χ, β=χ·1_prime, (2) contains a weighted two-point Legendre correlation
  `Σχ(N)χ(N+ν)` at N≈p^{.05}. This is beyond Burgess and not given by GRH directly. Here it comes from the
  Helfgott–Radziwiłł/Hughes expander route, with nonpretentiousness on band primes supplied by GRH. That is the right
  structure, and I see no obstruction. But the **entire strength (arbitrary log-power saving, non-log-averaged) is
  inherited from Hughes Thm 24**, an unrefereed 2026 preprint. Anything downstream must carry that dependency
  visibly.
* **Compounding of ν-losses over R steps.** None of them compound. C_pos enters only the absolute mass, which faces
  x^{−c₁}. Thm 24's moment is uniform in Z and ϱ. The pairing loss is outside the R-th root.
* **Hidden ν in the model.** There is none: §§4–7 are shift-free.
* **Uniformity in p.** It enters only via log p≍l and the absolute GRH constants. The threshold is uniform.

## 5. Coverage and what was NOT checked

* **Checked:** all of CORREL §§0–5 line by line; Hughes §8 in full against §2.1–2.2; the Thm 24 statement and the
  final step of its proof; the statement of Lemma 35; Remarks 39 and 44; the numerics in §5 and §1 Use.
* **Not checked:**
  * the proofs of Hughes Thm 24 (§§5–7, Lemmas 25–27 beyond reading) and Lemma 35;
  * the (U3) path-mass computation itself (only the ν-increment);
  * the correctness of Hughes's [15]-imported tests (4.3);
  * the Lean-checked GRH status (project convention, z84);
  * the interfaces to BIT, SIGN, DENSE and COVER and the downstream use.

  No simulations were run.
