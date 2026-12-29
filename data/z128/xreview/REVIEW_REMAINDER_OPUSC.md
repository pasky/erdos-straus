# Hostile cross-lab review C: z128 REMAINDER at d4f97ec32 (Opus, of Astra work)

Object: `git show d4f97ec32:notes/z128/REMAINDER.md` (106 lines, the only file in `752b47eba..d4f97ec32`; no scripts or
data were committed). Compared with z116 `REMDESC.md` §§17–20, z127 `LEAST.md` §§1–3, z115 `CRTWIND.md` Lemma 4,
`STATUS.md` l.129 and `FRONTIER.md` l.1159.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in §§1–4. The ℓ-form improvement
`K_gen ≪_ε ℓ^{1+(47/32)θ+ε}` (from `53/36`) holds as stated, with the listed inputs. The fixes concern wording, scope and
export. There is **no claimed proof of ES**: nothing here is a mark, a bound on g, or a cap.

## 1. What changes, and how much

* The new step is real. REMDESC §19.1 needed `|S_h|` small **for each** h. It summed the interval's Fourier ℓ¹ norm
  (`O(log b)`) against a pointwise saving from `T₄(X)T₄(Y)` and got `B^{−1/36}`. REMAINDER smooths the interval, so only
  `|h| ≤ H ≈ B^{1/32}` matter. It then treats h as a coefficient of the radical (`U = {h√m}`), so only an **average**
  saving over `h≤H` is needed. That average comes from the cheaper `T₂(U)` instead of `T₄(X)`. Balancing
  `(HM)²≤B`, `N⁴≤B`, `H·B^{−1/32}<1` and `ρH ≥ B^{Ω(η)}` gives `HM=B^{1/4}`, `N=B^{1/4}`, `M=B^{7/32}`, `R=B^{31/32}`,
  `D=B^{15/32}`. Then `R²/D = bD = B^{47/32}`: both sides balance exactly. I re-derived this, and the arithmetic replays.
* Size of the gain. The ℓ-exponent goes from `1.2232370` to `1.2227105` (Δ≈5.3·10⁻⁴). The induced p-exponent goes from
  `θ+(53/36)θ²=0.1854827` to `θ+(47/32)θ²=0.1854028`. That p-form is already superseded by z127 LEAST (`p^{θ+ε}`), and the
  note says so correctly. The ℓ-form beats z127 only when `ℓ < p^{≈0.124}`, which is the typical case, so the row is
  meaningful. In the general shape `s ≈ b^{3/2−σ}` the saving improves only from `σ=1/36` to `σ=1/32`.
* Priority within the repo. `git grep` finds no other ℓ-form genus bound better than `53/36` in z117–z127. z127
  LEAST/BANK give p-forms or many G at one x, and z127's small-ℓ branch pays Linnik `ℓ^L`, which is worse in ℓ.
  REMDESC §17's `ℓ^{3/2}` (z81 Lemma A) is the `σ=0` analogue. External priority was not checked.

## 2. Line-by-line checks (by hand)

**§2.1 list sizes.**
* The second moment over `t∈(B,2B]` is `BJ+J²Z²`, using a period of at most `4Z²` for `(·/ll′)`. At `Z=N=B^{1/4}` the BJ
  term dominates. Chebyshev then leaves `≪B/J+Z² = B^{1−c}` exceptional t. ✓
* Sign checks for `(m/b)=1` and `(n/b)=−(−1/b)`, in both residues of b mod 4. ✓
* The lists are disjoint: `N/M=B^{1/32}`. ✓

**§2.1 energies.**
* `T₂(U)`, balanced tuples:
  * paired radicals, including opposite-root pairs with `h₁=h₂`: `O(M²H²)`;
  * one radical: `O(MH³) ≤ O(M²H²)`;
  * three radicals plus one: never balanced. ✓
* The product over signs is an integer, symmetric in each `√m_i`, and of size `B^{O(1)}`. So each non-balanced tuple
  costs `O(1)` primes `b>B`. ✓
* Totals: `Σ_b T₂ ≪ B(HM)²+(HM)⁴` with `(HM)²=B^{1/2−η}<B`, and `Σ_b T₄ ≪ BN⁴+N⁸ = O(BN⁴)`. Markov then gives exceptions
  `B^{1−η/10}`. ✓
* The Y-scale `√(w/4)` cancels from the homogeneous relation, so there is no union bound over w. The energies are
  monotone under passing to sublists (classes mod d, split restriction), and invariant under λ. ✓

**§2.2 (4).**
* The Hölder chain gives
  `A⁸ ≤ |U|⁶|Y|⁴ Σ_a μ_U(a) Σ_z ν_Y(z) e(az) ≤ |U|⁶|Y|⁴ √(b T₂(U) T₄(Y))`. This yields exactly
  `(bT₂T₄/(|U|⁴|Y|⁸))^{1/16}`. The step "absorb phases" is just the triangle inequality. ✓
* Numerically, with `d^{12}log^{12}` losses, the saving is `B^{−1/32+0.083η} ≤ B^{−1/32+η/5}`. ✓
* Smoothing:
  * error `ρ·H·B^{−1/32+η/5} = ρB^{−3η/10}`;
  * tail `(ρH)^{1−j}`;
  * `ρH = B^{η/2}/d`.
  ✓
* Reduction to an interval: the even r with `r≡r_d (d)` form a progression of step 2d, so `x₀y₀/d` lies in a translate of
  length `R/(2d)`. ✓

**§2.3.**
* Class of s:
  * mod 4: r even, v odd, `D≡−b (4)`;
  * mod b: `r²≡wD`;
  * mod d: the conic digits, solvable with Hensel at a unit target. ✓
* Sieve:
  * at most two classes per `l≤B^{c₁}` (one class if `l|r`), none at primes of d, and `ω(3)≤2<3` (dimension two);
  * then `O(1/c₁)` large common primes of r and v are removed. ✓
* The splitting of every prime of s, including m and n themselves and lifting to prime powers. ✓
* Distinctness:
  * `g|s`, and `s′=sg₀/g²` divides s, using that D is squarefree;
  * the primitive slopes are roots of −b, at most `2^{ω(s′)}` of them;
  * determinant `≥√b s′` against `≤4MN s′/g₀`, which is impossible since `B^{1/2} ≫ B^{15/32}`. ✓
* Count: `B^{7/16+η}/(d³log²B)` pairs, hence `≥B^{.4}` distinct s. ✓

**§3.**
* Burgess and Mertens mass. Effective Burgess at prime ℓ, with `ξ<√e·η`. ✓ (But see F3.)
* b ≥ ℓ^τ:
  * `(p/b)=1` and `(ℓ/b)=(b/ℓ)=−1`, so `(w/b)=−(−1/b)` and `w≡3 (4)`;
  * `s<ℓ` gives `(p/q)=1` on the primes of s;
  * at ℓ: `(−1)(+1)(−1)(−1)=+1`;
  * the level bound;
  * `δ<τη/200 ⇒ d≤B^{η/100}`. ✓
* b < ℓ^τ: `(s/b)=−(−1/b)` and `s≡3 (4)` give `(b/s)=−1`, so `(−b/s)=1`. ✓
* Linnik size: `Q^{H₀}≤ℓ^{.02+H₀δ}`. ✓
* Roughness: omitting `s≤ℓ^{τ/2}` loses at most `ℓ^{τ/2}` of the `≍ℓ^τ` digit classes. ✓
* `ℓ≡3 (4)` with `G₀=1` and `ℓ≡5 (8)` with `G₀=2`. An odd ℓ forces `p≡1 (8)`, so `s≡3 (8)` and `(−2/s)=1`. ✓
* Bounded-ℓ fallback: `(ℓ/k)=−1` and `G∈{1,ℓ}`, with `ℓ|x`. For `ℓ=2`, `k=3` with x even. For bounded p, CRTWIND L4
  (the least prime `q≡3 (4)` with `(q/p)=−1` passes with G=1). ✓
* Kernel count: `≥2^{ω(d′)−ω(k)}`, and `ω(k)=O_ε(1)` by roughness. ✓
* Compact lift:
  * `x/G+u²≡0 (k)` from `4Gu²≡−p` and `4x≡p`;
  * `0≤e<u` by the floor; `A|e` since `A|x/G`, `A|u` and `(A,k)=1`;
  * `v≥x/(Gu)−k>u` using `k≤u` and `Gu²≤ℓ^{θ+2a+O(ε)}≈ℓ^{2.6}≤p^{0.40}`. ✓
  * Rough `r+ik` in dimension one: r is a unit mod k, so no classes are removed there. ✓

**§4 (5).**
* `e/A=(Y k⁻¹ mod U)`, with `(U,k)=(r,k)=1`. ✓
* The 2521 example by hand: `−p≡9 (11)`. The roots for G=1 are ±4, but the divisors of 633 are `≡1,3,2,6`. For G=3 the
  roots are ±3, against divisors of 211 `≡1,2`. For G=211 and G=633 the targets 8 and 10 are non-squares. No paid root,
  as claimed. ✓

**Screens F1–F4.** ✓ The F1 Jacobi argument rechecked, including the `k≡7 (8)` case for even x.

## 3. Replays (`mktemp -d`, `uv --offline --no-project`, `ulimit -v 2e6`, each run under 90 s, one process)

All instances passed: **0 failures**.

1. **§3, ℓ≡1 (8).** The first 300 primes `p≡1 (8)` below `3·10⁷` with least nonresidue `ℓ≡1 (8)` (ℓ=17, 41, …). For
   `d∈{1,3,5,7,9,15,21}` and the three least odd negative b, brute-force `s<ℓ` with `s≡−p/ℓ (4bd)` and −b split.
   1331 instances. Each was checked for:
   * `w≡3 (4)` and `(w/b)=−(−1/b)`;
   * `bd|x`, `−bp` square at every prime of k;
   * the genus test (rank over F₂).
   On 203 lifts inside the asymptotic range (`2Gu(u+k)<x`) I also checked:
   * all of (1), `A|e` and (5).
   Outside that range the floor gives `v<0`, as expected: this is a toy, not an onset.
2. **§2 toy.** 60 primes `b∈[1000,4000)`, three classes w each, with m, n split primes in short ranges and the least s over
   all sign choices. 171 constructions satisfy `s≡w (4b)` with −b split on every prime of s. The toy `T₂(U)/|U|²` is 3.2
   at `b=100003`, `|U|=96`. This is a sanity check only, not a test of (3).
3. **Other branches** (primes `p≡1 (4)` below `4·10⁶`, d ∈ {1,3,15,105}, prime s):
   * `ℓ≡3 (4)`: 1443 instances;
   * `ℓ≡5 (8)`: 1361;
   * `ℓ≡1 (8)`, least b: 78;
   * bounded-ℓ fallback, including ℓ=2 at k=3: 8035.
   All pass the signs, `G₀d|x` and the genus test. The D-kernel count was checked at 2882 levels.

**Not checked:**
* the asymptotic energy bounds numerically (they are not testable at these sizes);
* the fundamental-lemma constants;
* the effective Linnik exponent;
* the internals of CRTWIND L4 and z81 CAP_ZERO §3 beyond the single hand-check at 2521;
* external priority;
* any edits after d4f97ec32.

## 4. Required fixes

* **F1 (§1 "These are independent restarts… strict decrease"; §0 Result "compact Type II drop").** "Cost" is never defined
  in this note. Say which cost: e as in REMDESC §19, u, or k. Then state that `e<u≤ℓ^{a+ε}` and `k≤ℓ^{a+ε}`, so the drop
  holds for each of them.
* **F2 (§0 STATUS delta).**
  1. Also list **`FRONTIER.md` l.1159**, which quotes the same `ℓ^{1+(53/36)θ+ε}`.
  2. Split the inputs per bound. The current master clause "rel. effective Burgess, fixed-AP PNT, PV, Weil, §20 also
     Linnik" covers both ℓ-bounds. The new `K_gen` bound should read "rel. effective Burgess, Mertens, fixed-AP PNT,
     effective Linnik, QR, CRTWIND L4/Dirichlet". The `K_sub` bound `ℓ^{1+(3/2)θ}` keeps PV and Weil.
  3. Replace "Opus §19 line by line" for this exponent by a pointer to this review.
* **F3 (§3 first paragraph).** "We may avoid all exceptional b … on dyads B≥ℓ^τ/2" reads as though Burgess put negative
  mass on `[ℓ^τ, ℓ^{θ+η}]`. **It does not.** "All primes below ℓ^τ negative, all primes in `[ℓ^τ,ℓ^{1/4+ξ}]` positive" has
  mean `≍x/(log ℓ^τ)²=o(x)` and is consistent with the stated Burgess input. The proof only needs the dichotomy:
  * either some negative prime `b<ℓ^τ` exists (the Linnik branch);
  * or the `≫_η1` negative mass lies on dyads `≥ℓ^τ`, where the exceptional mass is `o(1)`.
  The logic is correct, but write the dichotomy explicitly.
* **F4 (§2.1 "enlarge to the unrestricted dyadic prime lists").** For non-split primes the roots lie in `F_{b²}`. State
  that the energies are taken in `F̄_b` and are monotone under restriction. This is minor.
* **F5 (§0 Review).** Record this review.

Optional: give the induced p-exponent `0.18540` beside "not the p-exponent of z127". Note also that §§1–3 do not need
Linnik or the fundamental lemma for the bare `K_gen` exponent: REMDESC §19.2's bounded-b Dirichlet fallback, with d=1,
suffices.

## 5. Triage

* **RECORD (ℓ-form `K_gen`), replacement only.** Swap the number in STATUS §1D and in FRONTIER l.1159, with no new row or
  words. The gain is tiny and internal (Δ≈5·10⁻⁴), and the item is a repository-only comparison. This review satisfies
  the single other-lab gate, since no published record is involved.
* The d-prescription, the polynomially many rough levels and the compact rough lifts are **NULL/METHOD** (partial moves).
  They belong in the WAVES line only.
* §4's question is not yet a screened TARGET.
* **No CLAIMED proof, no major flaw.**
