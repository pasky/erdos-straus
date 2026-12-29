# Hostile cross-model review: z128 REMAINDER at d4f97ec32 (Claude Opus)

Object: `notes/z128/REMAINDER.md` at `d4f97ec32` (the only file changed in `752b47eba..d4f97ec32`; the lane has no scripts or data).
Reviewer: Claude Opus (other lab than the Astra author). Interfaces read: z116 `REMDESC.md` §0, §1 (state definition), §§19–19.2; z115 `CRTWIND.md` Lemma 4; z81 `CAP_ZERO.md` §3; STATUS §1D line 129.

**Verdict: ACCEPT-WITH-FIXES.** The fixes are about presentation and scope, not substance. I found no mathematical error in §§1–4. The claimed ℓ-form `K_gen ≪_ε ℓ^{1+(47/32)θ+ε}` holds as stated, rel. the listed inputs, and so do the compact rough-lift theorem and the identity (5). It is not ES, a mark, a `g(p)` bound or a cap bound, and the note says so correctly. No CLAIMED proof.

Triage: agree **RECORD** (ℓ-form of `K_gen`; exponent 1.2232370 → 1.2227105; p-form 0.1854827 → 0.1854028, which is still worse than z127's `p^{θ+ε}`). The compact, rough-lift and many-level assertions are partial moves (METHOD level), not records. STATUS delta: accept as proposed, with the review pointer of fix R4.

## 1. Priority items §§2.1–2.2: energy, heights, normalization, effective exponent

**List sizes (§2.1).** The off-diagonal of the second moment `Σ_{B<t≤2B}|Σ_l(−t/l)|²` is a sum of the nonprincipal Jacobi characters `(−t/ll′)` over an interval, so it is `≤ ll′ ≤ 4Z²`. At `Z=N=B^{1/4}` the moment is `≪ B^{5/4}`, so there are `≪ B^{3/4}log²B` exceptions. At `Z=M` there are `≪ B^{25/32}` exceptions. Both are power savings. The three lists (`m≡1`, `n≡1` or `3 mod 4` according to b) are correct. Pigeonholing one class mod d loses `φ(d) ≤ d`.

**Signs.** By hand: `m≡1 (4)` and `(−b/m)=1` give `(m/b)=1`. `n≡−b (4)` and `(−b/n)=1` give `(n/b)=−(−1/b)`, hence `(wn/b)=1`. Brute force over all prime pairs below 1500: 0 failures.

**Energy (3), T₂(U).** I re-derived the char-zero solutions of `h₁ε₁√m₁+h₂ε₂√m₂=h₃ε₃√m₃+h₄ε₄√m₄`:
* all four radicals equal: `O(MH³)`;
* two pairs: `O(M²H²)`;
* a 3+1 split: impossible, because `h≥1`.

`H≤M` holds (`B^{1/32}` against `B^{7/32}`). For an unbalanced (h,m)-tuple, the product over all 16 sign vectors is Galois-stable. It is therefore a rational integer, nonzero, of size `B^{O(1)}`. A prime 𝔟 above b maps each `√m_i` to `±x_i`, so any mod-b relation forces `b | norm`, and only `O(1)` primes `b>B` qualify. This gives `Σ_b T₂ ≪ B(HM)²+(HM)⁴`, where `(HM)⁴=B^{1−2η}` is the smaller term. Markov leaves `O(B^{1−η/10})` exceptions (the sum runs over at most B primes, so no log is lost). Energy is monotone in sublists and invariant under the scalings λ and √(w/4). The exceptional set therefore really is independent of w, d and λ.

**Energy (3), T₄(Y).** Each balanced eight-term ±1 tuple has at most four distinct n, so there are `O(N⁴)` of them. Dividing by √(w/4) works in `F_{b²}`, and the residue fields of a multiquadratic field have degree ≤2, so the norm argument still applies. `BN⁴+N⁸ = 2B²` balances exactly at `N=B^{1/4}`.

**Sanity replay of (3).** At toy sizes (12 random primes `b∈(2·10⁴,4·10⁴)`, all primes `m∈(100,400)`, `H=6`), the excess of the `F_b` energy over the char-zero count matched `|U|⁴/b` to within a few percent (e.g. 108,864 against 106,000; 563,048 against 588,000). This is the generic term the norm argument predicts, with no unforeseen family. This does not test the asymptotics.

**Bilinear inequality (4).** I re-derived it from scratch. Write `W=Σ_h|S_h|=Σ_{u∈U}α_u Σ_y e(λuy)` with `|α_u|=1`. The chain is:
1. Hölder: `|W|⁴≤|U|³Σ_u|Σ_y|⁴`.
2. Expand with signs `++−−`, then Cauchy over `Y⁴`: `|W|⁸≤|U|⁶|Y|⁴Σ_{a,c}N_U(a)N_Y(c)e(λac)`.
3. Cauchy and orthogonality over all a mod b: the last sum is `≤√(bT₂T₄)`.

This yields `(W/(|U||Y|))^{16} ≤ bT₂T₄/(|U|⁴|Y|⁸)`, exactly the first inequality of (4).

**Exponent bookkeeping.** With `|U|=H|X|` and `|X| ≫ M/(d log B)`, the ratio is `B^{−1/2+1.2η+0.12η}·log^{12}`. Its 16th root is `B^{−1/32+0.0825η+o(1)} ≤ B^{−1/32+η/5}`, so the claim holds with room (script, η=10⁻³ and 5·10⁻⁴).

**Smoothing.** `1/ρ = bd/R ≤ B^{1/32−0.99η} < H`. I got `ρH = B^{0.49η}`, matching the claimed `≫B^{.48η}`. The `0<|h|≤H` contribution is `ρ·2H·B^{−1/32+η/5} = ρB^{−0.3η} = o(ρ)`. The tail is `(ρH)^{1−j}=o(ρ)` once `j>1+1/(15.4η)`. On `Z/b` the bump's coefficients `≪ρ(1+ρ|h|)^{−j}` follow by Poisson. The middle-half support makes r unique in `[1,R]`. The reduction of "r even, `r≡r_d (d)`, `r≡2x₀y₀ (b)`, `r≤R`" to "`x₀y₀/d` lies in an arc of length `R/(2d)`" is correct.

**Optimality of the scheme.** I checked that 47/32 is not a typo but the optimum of this construction. With gain g, `R=B^{1−g}`, `D=R/√B`, `N=B^{1/4}` (forced by T₄) and `M=D/N`, the requirement `Hσ<1` reads `H^{14}B≤M²N⁴`, i.e. `16g≤1/2`. So `g=1/32` and `s≍B^{3/2−g}=B^{47/32}`. The same accounting for REMDESC §19 (`N=B^{17/72}`, per-h saving with an `O(log b)` ℓ¹ norm) gives `3/2−1/36=53/36`. The improvement is genuine and correctly attributed to the h-average inside the saving and to h as a radical coefficient.

## 2. §2.3, §3, §4: line-by-line deductions

**Completion (§2.3).** The congruences check:
* mod b: `sD ≡ r² ≡ wD`;
* mod 4: `r` even and `v` odd give `sD≡b`, with `D≡−b`, so `s≡3`;
* mod d: from the digits; Hensel applies at prime powers because the target is a unit.

Sizes: `R²/D` and `bv²/D` are both `≤B^{47/32+2.02η}`.

Sieve: for `l ≤ B^{c₁}` with `l∤d` the quadratic in the index i has leading coefficient `b(2Dd)²`, which is nonzero mod l. Primes of d and 2 never divide s. The dimension-2 lower fundamental lemma applies, and so does the large-common-factor removal (`O_η(1)` primes, each costing `O(B^{η−c₁}+1)`). After sieving, `(r,v)` has only primes of D, all split, so every prime power of s has `−b` a unit square.

Distinctness: `g|s`, `s′=sg₀/g²` is an integer dividing s, and the slope is a root of `−b` mod `s′`. The determinant bound `√b·s′ ≤ s′√(D₁D₂)/g₀ ≪ s′B^{15/32}` is impossible for large B. Recovering m and n from D is valid (the dyadic ranges are disjoint), with at most four index pairs per (m,n,r). The count is `≥B^{7/16−o(1)}≥B^{.4}` distinct s.

Toy replay of the algebra: 16 cases (b ∈ {101,103,1009,1019}, d ∈ {1,3,5,15}), about 16,000 constructed s. Every one satisfies `s≡w (4bd)`, and `−b` is a square at every prime of s.

**Return to p (§3).** By hand:
* The class `w=−p/ℓ ≡ 3 (4)`. `(w/b)=−(−1/b)` follows from `(p/b)=(b/p)=1` (since `b<ℓ`) and `(ℓ/b)=(b/ℓ)=−1` (since `ℓ≡1 (4)`).
* `4bd|p+ℓs`, so `bd|x`.
* `s<ℓ`, because `(θ+η)(47/32+4η) ≈ 0.223`. Hence `(p/q)=1` for every `q|s`, which lifts to prime powers.
* At ℓ: `(−1/ℓ)=1` and `(p/ℓ)=(b/ℓ)=−1`.

Small-b and other classes:
* Small b: `(−b/s)=(−1)(−1)=1` (checked).
* `ℓ≡3 (4)`: `s≡1 (4)`.
* `ℓ≡5 (8)`: `s≡3 (8)`, and `(−2p/ℓ)=1`.
* The Linnik modulus `≤16ℓ^{2τ+δ}`, and `H₀(2τ+δ)<.021`.
* The distinct digits mod `q∈(2ℓ^τ,4ℓ^τ]` give `≫ℓ^τ` distinct prime s.

Coefficients D: the parity map `D ↦ (D/q)_{q|k}` has `ω(k) ≤ (a+ε)/c` bits.

Fallbacks: for bounded odd ℓ, `(ℓ/k)=−1` for prime `k≡−p (4ℓ)` (checked). For ℓ=2, k=3 works for all `p≡5 (8)`, `p≥5`. For bounded p, `K_gen` exists by CRTWIND L4 (`k=q`, `(−p/q)=1`).

Compact lifts: `x/G+u²≡0 (k)` from the root, so `0≤e<u`. `A|e` because `A|x/G=AY` and `(A,k)=1`. `k|u+v`, and `4G(uv+ke)=p+k`. `u>k` because `i≥1`. `v>u` because `Gu²≤p^{θ(θ+2a+3ε+…)}≈p^{0.40}`.

(5): `e/A=(Y−Uv)/k`, so `e/A ≡ Yk^{−1} (U)` and lies in `[0,U)`, with `(U,k)=(r,k)=1`. Since U is rough and `≤ℓ^{a+ε}`, `Ω(U)=O_ε(1)`.

**End-to-end toy replay (§3).** Primes `p≤6·10⁶`, three per least nonresidue ℓ ∈ {5,…,47}, all three ℓ-classes, `d ∈ {1,3,5,7,15,21}`; 192 cases.
* `k≡3 (4)`, `G₀d|x` and `−pG₀` square at all prime powers of k: 0 failures.
* An independent F₂-span genus test (Legendre vectors over the primes of k) passes at every case with `k<p`. The 24 non-passes all have `k≥p`, which is a toy-size artefact.
* Brute-force `K_gen ≤ k` in all 192 cases.

These replays exercise only the algebra and the reciprocity of the recipe; in 81 cases s was searched beyond ℓ, with `(p/q)=1` imposed directly. In 852 compact lifts the identities (1), (5), `e<u`, `A|u,e` and `e=0 ⇔ U|Y` never failed. Every failure (763) is `v≤u` at toy p, where `Gu²` is not `o(p)`; there were none with `16Gu²<p`.

**F1.** At odd squares `m²` (m<120, k<400) the genus test passed 0 times, as the reciprocity argument of the screen predicts.

**§4 example.** At p=2521, k=11: `x=633` and `4·4²+2521=11·235`. A direct search finds no `e=0` state for any squarefree `G|633` (G ∈ {1,3,211,633}). This is consistent with CAP_ZERO §3.

**Interfaces.** The `K_gen` definition matches REMDESC §19 (one may include p, since `p≡4x (k)`). State (1) is REMDESC §1's Type II state with `t=k`, G squarefree and the compact condition `e<u`. The REMDESC §19.2 mass argument is the source used. CRTWIND L4 gives exactly the fallback stated. The STATUS line 129 quote ("ℓ-dependent bounds … `ℓ^{1+(53/36)θ+ε}`") is the right row. The delta is internally consistent: the `K_gen` bound needs neither the fundamental lemma (§2.3, "roughness can be omitted") nor PV or Weil.

## 3. Required fixes (by location)

* **R1 (§3, first paragraph; substantive wording).** "We may avoid all exceptional b … on dyads `B≥ℓ^τ/2`" is true only through a dichotomy the text does not state.
  * If some prime nonresidue mod ℓ is `<ℓ^τ`, take it (small-b branch).
  * Otherwise every negative prime `≤ℓ^{θ+η}` lies in `[ℓ^τ,ℓ^{θ+η}]`. The Burgess/Mertens mass `≫_η1` then sits in that range and beats the exceptional mass `≪ℓ^{−τc₁}`.

  The mass `≫1` "over b≤y" alone could otherwise sit below `ℓ^τ`. State the case split explicitly.
* **R2 (§1 "strict decrease"; §0).** Define the cost (the remainder e of a REMDESC §1 state) and "compact" (`0≤e<u`). The sentence "from any state costing more than `ℓ^{a+ε}`" then has a referent.
* **R3 (§2, constants).** `c₁` serves both as the exceptional-set exponent and as the roughness exponent `B^{c₁}`. Say that `c₁ ≤ min(c₂, η/10)` and is small enough for the sieve, or rename one of them.
* **R4 (§0 Review; STATUS delta).** Record this review. The STATUS row's review clause should change from "Opus §19 line by line" to cite this file for the new ℓ-form.
* **R5 (Label, optional).** List Burgess at both moduli (ℓ for the mass argument, p for `ℓ≤p^{θ+o(1)}`). List the linear independence of square roots of distinct primes (Besicovitch, elementary).
* **R6 (§2.2, optional).** State `|U|=H|X|` with `|X|≫M/(d log B)` and the resulting exponent `−1/32+0.0825η+o(1)`, so a reader can see that the `d^{12}log^{12}` losses fit.
* **R7 (§4, optional).** Replace "no root is paid by any G at this x" with "no `e=0` state for any squarefree `G|633` at k=11" (verified here).

## 4. Coverage and what was not checked

* **Checked by hand, line by line:** §§1, 2.1–2.3, 3 and 4, including the full re-derivation of (3) and (4), the exponent optimization, all reciprocity sign cases and the compact-lift identities.
* **Replayed** (sympy, one process, `ulimit -v 2000000`, under 90 s each; scratch `mktemp -d`; scripts not committed):
  * sign identities;
  * exponent arithmetic;
  * §2 algebra (16 toy cases);
  * toy energy excess;
  * §3 end-to-end (192 cases, 852 lifts);
  * F1;
  * the 2521 example.
* **Not checked:**
  * the asymptotic regime numerically (impossible at these sizes);
  * the explicit constants of the fundamental lemma, of effective Linnik and of effective Burgess;
  * onsets;
  * REMDESC §17, z120 LIULIFT §§10–12, z127 BANK §8 and LEAST beyond their §0/STATUS statements;
  * external priority (the bilinear modular-square-root sums are close to the Kerr–Shkredov–Shparlinski–Zaharescu and Dunn–Kerr–Shparlinski–Zaharescu literature; the note makes no priority claim, correctly);
  * any edits after d4f97ec32.
