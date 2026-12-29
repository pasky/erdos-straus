# REVIEW_PIVOTS_OPUSB — independent hostile cross-lab review of z129 `notes/z129/PIVOTS.md`

Reviewer: Opus-class (Claude), cross-lab relative to the Astra author. Target: `f1bceddb6:notes/z129/PIVOTS.md`
(the only file in `git diff 99168bf2a..f1bceddb6`; no scripts or data accompany it).

**Verdict: ACCEPT-WITH-FIXES.** The theorem (1) checks out as a CONDITIONAL-on-GRH statement in the repository's
"PROVED rel. Lean-checked Dirichlet GRH" convention. I checked every congruence by hand and replayed it on toy chains.
I checked every exponent and the uniformity of each successive choice. I found no gap that breaks it. Its content is
modest. The supplied-M payment is cosmetic. The first "strict decrease" saves only `p^{−o(1)}`. The last remainder
`U=p^{.16+o(1)}` has no way out. The proposed triage **NULL** and **STATUS delta: none** are right. No CLAIMED proof, no
ES consequence, no major flaw.

## 1. Coverage

**Hand-checked line by line:**
* §1: the Type I dictionary (`W≡4Ga² mod k`, the D formula, the `D=1` exit triple, the sign equivalence, and
  `gcd(x,k)=1` from `k<p`).
* §1: the "tie" identities (A-row ⟺ `A|P+B²`, B-row ⟺ `U≡−Rp mod 4GB`, `U=1` ⟺ `B|P`).
* §1: the exact remainders `D₀=Q/gcd(Q,F₀)`, `D₁=T`, `D₂=U`, the residues `k_i≡3 (4)`, and all the size claims in (1).
* §2: launch parities, the a₀ selection, and the ρ-draw character bounds.
* §2: the conditioning estimate, the repeat cost, the CRT cosine product, the Markov/union/Erdős–Turán chain, and the
  interval length.
* §3: `C_B`, the Gauss→Kloosterman completion, the completion of box weights, the Möbius main term, the two
  large-gcd ranges and the sign of U.
* The screens F1–F4.

**Replayed** (scratch `mktemp -d`, uv, `ulimit -v 4e6`, each run <90 s, scripts kept in this review's §6 summary only):
* **Chain algebra.** I built the toy chain at random `p≡1 (8)` of 130 digits. Parameters: `M∈{1,3,15,45,…}`, G prime with
  `G≡−1 (M)` and `(G/p)=−1`, c, R, a₀ as in §2, A a product of 4 primes with `(−P/ρ)=1` in the prescribed class mod a₀,
  B the least of the CRT root lifts, and U via a square root mod B plus CRT. The four D checks used the definition
  `D=k/gcd(k,4Ga²+1)` together with `4Ga|p+k`:
  * **8/8 chains** gave `D₀=Q/gcd(Q,F₀)`, `D₁=T`, `D₂=U` exactly, with M dividing the paid part;
  * signs `(−G/q)=1` held on all factors found by `factorint`.

  The ninth instance aborted because toy `k₂>p`.

  **Caveat:** the toy sizes do **not** reproduce `B<A` or `U<T`. With only 16 roots and `H=2GR` comparable to A, the
  short-root regime is not reached. The size relations are verified only asymptotically by hand (§3 below).
* **Complete sum of §3.** For B = 315, 1155, 225, 343 and 1105, the exact 2D DFT of `{X²+4Gy²≡c mod B}` gives
  `#S=C_B` exactly. The ratio `max_{(h,j)≠0}|Ŝ|/(τ(B)√(B·(h,j,B)))` came out at 0.39, 0.35, 0.41, 0.50 and 0.61.
  The claimed bound is consistent, including for the prime power 7³.
* **CRT cosine identity.** At `A=101·103·107·109·113`, `H=182`, `b₀=5`, the mean of `e(jt_z/A)` over all 32 roots equals
  `∏|cos(2πj z_ρ(HA/ρ)⁻¹/ρ)|` to 2·10⁻¹² for `j<200`. The mean of `|cos(2πu/ρ)|` over units is at most 0.637 < 1/√2.

**Not checked:**
* The validity of the Lean-checked GRH input (repository convention, `z84 LIT_SCOUT` §2).
* The GRH explicit-formula constants: I checked only that `√Y log²(conductor·Y)` gives the stated relative sizes.
* Effectivity.
* Priority or literature.
* The provenance in z116 REMDESC §17. I only skimmed z128 DEFECT §3, whose short-root argument PIVOTS §2 reuses almost
  verbatim (DEFECT says "smooth log weights"; PIVOTS doesn't).
* Any numerics at realistic scale, which are impossible: J is astronomically large before `E/log²p→∞`.

## 2. Main deductions — verified

1. **Dictionary.** `p=4x−k≡4Gab (k)`, so `pa/b≡4Ga²`. The condition `pa+b≡0 (k)` is equivalent to `k|N(a)`, since
   `(b,k)|(x,k)|(p,k)=1`. The exit triple `x, jGb, jpGa` sums correctly. ✓
2. **Tie (level 1).** `Q≡1 (4GA)` gives `p+QT≡p+T`. Then `R(p+T)=Rp+N(B)=4G(P+B²)`, and since `(R,4GA)=1`,
   `4GA|p+QT ⟺ A|P+B²`. ✓
   **Tie (level 2).** `RT=N(B)≡1 (4GB)` gives `4GB|p+TU ⟺ U≡−Rp (4GB)`. `U=1 ⟺ B|P`. ✓
3. **Level 0.** `d≡−p (4G)` and `Q≡1 (4G)` give `4G|p+dQ`. Modulo a₀ the condition is `A²≡−(p+d)/(4Gd)`, which is
   solvable iff `(−d(p+d)/(4G) / a₀)=1`. `N(a₀)≡0 (d)` follows from `a₀≡±h`, with Hensel lifting at prime powers of M
   (q odd, `q∤8Gh`). `gcd(dQ,dF₀)=d·gcd(Q,F₀)` ✓.
4. **Exact remainders.** `gcd(QT,Q)=Q` and `gcd(TU,RT)=T·gcd(U,R)=T`. So `D₁=T` and `D₂=U` hold exactly, with no
   condition on `gcd(Q,T)` and the like. ✓
5. **Signs and parities.**
   * `χ=(−G/·)` is the odd Kronecker character of conductor dividing 4G, so `χ(−p)=−(G/p)=1`. Hence `χ(d)=χ(R)=1`,
     `χ(M)=1` from `G≡−1 (M)`, and `χ(c)=1`.
   * `R≡−p⁻¹≡−1 (4)`, so `T≡−1 (4)`. `U≡1 (4G)`. Hence `k₀,k₁,k₂≡3 (4)`. ✓
   * Q, T and U split by construction: `q|U, q|y` ⇒ `q|X`; and `q≠G` since `X≡1 (G)`. ✓
6. **a₀ step.** `ψ=(−d(p+d)/(4G)/·)` has negative discriminant, so ψ is **odd**. If ψ is induced modulo d, then
   `ψ(h)=−ψ(−h)`, and the union of the classes `±h` gets exactly half its mass. Otherwise GRH applies. This is correct,
   but the note does not say *why* the contribution cancels (oddness). The scale check `√(E³⁵)=E^{17.5}≫d log²p` holds
   because `d≤2E^{13}`. ✓
7. **ρ-draws.**
   * `χψ_P` is nonprincipal for every χ of odd modulus coprime to 2P, since `ψ_P` is odd. The single-draw mean is
     `(log p)^{12}/(log p)^{20}=(log p)^{−8}`. ✓
   * Exponents: `(log p)^{−8J}=p^{−.04}` and `(log p)^{−8·7J/8}=p^{−.035}`. Also `Va₀≤(2Y)^{J/8}E^{35}=p^{.0125+o(1)}`.
     So the relative error is `p^{−.0225}`. ✓
   * The upper-bound use of "≤(1+o(1))/φ(Va₀) per unit class" is legitimate because the cosine products are
     nonnegative. Dividing by `Pr[A≡t (a₀)]=(1+o(1))/φ(a₀)` leaves `(1+o(1))` times the uniform-unit average, which
     factorizes by CRT. ✓
   * Repeats cost `O(J²logY/Y)=(log p)^{−18+o(1)}`. ✓
8. **Fourier chain.**
   * Mean `|cos|<1/√2` (C–S; the exact second moment is `½(1−1/(ρ−1))`).
   * `(1/√2)^{J/8−o(J)}=exp(−.0433J(1−o(1)))≤exp(−.04J)`.
   * At most `.005J/(20 log log p)=o(J)` of the ρ divide j.
   * Union over `j≤e^{.005J}` of Markov at `e^{−.02J}`: total `e^{−.015J}`.
   * Erdős–Turán gives discrepancy `≪e^{−.005J}`. This is far below the window `e^{−.001J}/H≥exp(−.00102J)`. ✓
9. **(1) sizes.**
   * `A∈[Y^J,(2Y)^J]=p^{.1}·p^{o(1)}`.
   * `T/D₀≤4e^{−.002J}E^{76}/R≤e^{−.001J}`, because `E^{63}=e^{.000063J}`.
   * `U≍G²B^{1.6}=p^{.16+o(1)}<T≍GB²/R`.
   * `k₁=p^{.4}`, `k₂=p^{.36}`, all `<p`. ✓
10. **§3 count.**
    * `C_B=B∏(1−(−G/l)/l)` holds by nonsingular lifting, since `−Rp` is a unit mod B and B is odd and prime to G.
    * Gauss sums: the Jacobi factors multiply to `(G/b)`, independent of t′. This leaves `K(−c,·;b)` with unit first
      coefficient, so Weil–Estermann gives `≪τ(b)b^{1/2}`. The b-sum is then `≪B^{1/2+o(1)}(h,j,B)^{1/2}`. ✓
    * The main term is `B^{.6}/R²·∏=B^{.6+o(1)}` and the error is `B^{.54+o(1)}`. ✓
    * Large gcd: `B^{.51}+B^{.56}` for the middle range. `B^{.58}` for `n>B^{.51}`, using `n≤y<B` and `≤2^{ω(B)}`
      square roots. ✓ The truncation step is legitimate because `|Σ_{n|g,n≤K}μ(n)−[g=1]|≤τ(g)` vanishes for `g≤K`.

**Uniformity of successive choices.** The order of choice is G → c → R (hence P) → d, h → a₀ (avoiding p+d and P) →
ρ-draws (conditioned on the a₀ class, avoiding 2GRPa₀) → B (depends on A, P, H) → U (depends on B, R, p, G). Each GRH
estimate is uniform in moduli and conductors up to `p^{O(1)}`. Each later step sees the earlier parameters only through
sizes that are `p^{o(1)}` (G, c, R, a₀, H) or that are explicitly budgeted (`Va₀≤p^{.0126}`; B's prime factors only
enter through `τ(B)` and `2^{ω(B)}`). I found no circular dependence and no hidden requirement that a later object avoid
an earlier one: `(B,a₀)`, `(A,d)` and `(U,Q)` are never needed.

## 3. Critique, failure points and scope

* **C1 (substance; minor error).** §3: "zero unless `(n,2GR)=1`" should be `(n,2GRB)=1`. If `l|n` and `l|B`, then
  `l²|U≡−Rp (B)`, which is impossible. For such n the displayed main term `(Y/(nR))²C_B/B²` is **false**: the count is
  0. The Möbius main term is then an Euler product over `l∤2GRB`. It is still positive, so the conclusion survives.
* **C2 (form; misleading emphasis).** The headline "any supplied odd M … can be paid" is content-free. M only enters
  through `G≡−1 (M)`. It is not tied to any earlier x, ratio or p-dependent object; the note concedes "does not
  preserve its ratio or x". The title "carrying the *entire unpaid modulus* into a different divisor box", and the
  "supply the z128 SMALL §8 level" remark, invite the misreading that a live remainder has been discharged. In fact the
  M=1 case contains all the mathematics.
* **C3 (form; size of the decrease).** "Decrease strictly" is true, but `D₁/D₀≤e^{−.001J}=p^{−o(1)}`. The only
  power saving is the terminal `U=p^{.16}`, which has no small root (§3's "Last refit" admits this). The Result
  sentence should state the exponents `.2, .2, .16` and say that `D₀≫M`.
* **C4 (screens).** F2's justification ("4 is a square") misses the real point. The construction is **numerator-uniform**:
  with 4G replaced by mG, `N=mGa²+1`, and G chosen with `(−mG/p)=−1`, every step goes through verbatim. In particular
  it goes through for m=8 at p≡1 (8). The screen passes only because nothing reaches D=1 and p is sufficiently large.
  Any future continuation of this chain to an exit must therefore break numerator uniformity or have a threshold.
  F3: "uses prime p" is overstated. Primality is used only for `gcd(x,k)=1` and the Legendre character, and both carry
  over with Jacobi symbols to non-square n coprime to the data. F1 is genuinely passed: at `n=m²`, `χ(−n)=−1` forces
  `χ(d)=−1`. ✓
* **C5 (scope).** `p≡1 (8)` is never used; `p≡1 (4)` suffices. This is harmless, but say so or justify it.
* **C6 (form).** Some jargon is opaque to a reader of STATUS-level notes: "uses the p-axis", "this is not the second
  divisibility", "the a₀ digit". The oddness of ψ, which is the actual reason for the cancellation in §2, is unstated.
  The weights are "log weights" here but smooth in the DEFECT source; either works for the stated `(log p)^{−8}`, but
  make it consistent.
* **Why the chain cannot continue (my assessment).** Level 2 worked because B was a free short root and T was *defined*
  as `N(B)/R`. Continuing would need a new short root C with `B|C²+P₂` and `R₂≡1 (4G)`, which is the same tie one level
  down. Equidistribution of roots mod B needs B to have the product-of-many-random-primes structure. But B is pinned as
  a short CRT lift modulo A. Making B simultaneously a structured product **and** a short root mod A is the real
  obstruction, which the note's "no supplied small root" remark only gestures at. Stating this would sharpen the
  barrier record (a candidate FRONTIER §6 one-liner, at the orchestrator's discretion).

## 4. Labels and triage

* The label "PROVED rel. Dirichlet GRH (Lean-checked …, unrefereed; deductions not formalized)" matches the repository
  convention (STATUS §1B; e.g. z106 PACKET, z108 POWER).
* The input list is adequate. Optionally add "Hensel lifting, CRT, Möbius inversion".
* Triage: **NULL (positive partial step)** — agree. STATUS delta: none — agree.
* Review line: update to cite this file.
* Falsifiers: no conflict with odd squares, 8/131, 8/241 or the composite/restricted zeros, since no D=1 conclusion
  is drawn.

## 5. Required fixes by location

1. **§3, second paragraph:** `(n,2GR)=1` → `(n,2GRB)=1`, with a one-line reason; Euler product over `l∤2GRB`. (C1)
2. **§0 Result and title:** state the sizes `D₀≍T=p^{.2+o(1)}` (`D₁/D₀≤e^{−.001J}`) and `U=p^{.16+o(1)}`. Say that the M
   payment is unconditional bookkeeping, with no link to any earlier x or ratio, and that `M=1` loses nothing. (C2, C3)
3. **§0 F2/F3 rows:** record numerator uniformity, and that the screen passes only because there is no exit and p is
   large. Weaken "uses prime p". (C4)
4. **§2, a₀ paragraph:** add "ψ is odd (negative discriminant), so `ψ(h)+ψ(−h)=0` when induced mod d". (C6)
5. **Optional:** say whether `p≡1 (8)` is needed (C5); clarify "p-axis" and "not the second divisibility"; add the
   continuation obstruction of §3 as a one-sentence remark.

## 6. Replay scripts (scratch only, not committed)

* `chain.py` (md5 e0d2fb21…): the toy chain construction and D-from-definition checks; 8 chains.
* `sums.py` (md5 b97f1091…): `C_B`, the 2D DFT bound, the cosine identity and the `|cos|` mean.
* Engine: Python 3 + sympy 1.14 + numpy 2.5.5 via `uv run --offline --no-project`. Each run took <90 s and <4 GB of
  virtual memory.
