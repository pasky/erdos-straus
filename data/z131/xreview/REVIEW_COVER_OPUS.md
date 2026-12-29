# Hostile cross-lab review: z131 COVER (Opus 5.5 on Astra work)

Reviewed: `notes/z131/COVER.md` at `d0f247406` (the diff `a0563abc2..d0f247406` touches only this note; there are no scripts or data).
Reviewer: Claude Opus 5.5 (side agent z131-rcover), independent and hostile. No changes were made to the work.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in §§1–3. All the fixes are about form or scope: one
theorem statement needs tightening, and several hypotheses and quantifiers are left implicit. Labels PROVED (§§1–3,
elementary plus [CHARGE] §3, which already has five ACCEPT reviews) are justified. **Triage NULL and STATUS delta "none" agreed.** No CLAIMED proof
of ES. Nothing here touches a master file.

## 1. Coverage

| part | how checked |
|---|---|
| §1 near-period bound (mean, subadditivity, symmetry, Kneser/Raikov-type covering, discrete Cauchy–Davenport proof, grid error) | line by line, by hand |
| §1 growth proof (phase-1 Markov bound, phase-2 near-period bound, success count, iterated conditioning, phase-3 translates, test grid → open arcs, order in which constants are chosen) | line by line, by hand, exponents recomputed |
| §2 (discarding b with large ω_M, the CRT model mod gF², uniformity and independence of `n/r mod r`, the CRT orientation identity (2) including j and v, the union bounds and Mertens sum, rounding errors) | line by line; identity (2) replayed numerically |
| §3 (integrality, `k≡3 mod 4`, `x=bsV`, `(V,c)=1`, `(u,x/g)=d`, the mapping onto CHARGE §3 (R, U, D, W, t), both inequalities in CHARGE (2), the `c≡v mod D` extension) | line by line; algebra replayed numerically; CHARGE §3 statement and proof reread at `d0f247406` |
| §0 screens F1–F4 | F1 proved by hand (below) and replayed; F2–F4 read |
| **not checked** | priority/novelty (random subset-sum covering is classical in spirit: Erdős–Rényi, Kneser/Raikov); asymptotic ranges are not numerically testable (no toy reaches `m=⌊ρ log log p⌋` with `r>L^19`); usefulness downstream; the FRONTIER cross-references |

**Replays** (`uv`, sympy, one process, under 90 s, `ulimit -v 2e6`, scratch `mktemp -d`; the scripts are not committed because they are throwaway toys):
* p = 1000002361 (≡1 mod 840), 300 random root-bearing triples (b ≤ 2000, s ≤ 5, random squarefree g | b):
  * **300/300**: the full root set of (1) contains the translate of the subset sums of (2) over the primes that divide n exactly once (j = 1), as predicted.
  * **§3 algebra passes for every root c ∈ (1,b)** in 281/300. In the other 19, `k ≥ p` only, because at toy scale `gu²` exceeds p, which is outside §3's range `gu² ≤ p^{.2+o(1)}`. There was no failure of integrality, the class mod 4, `x=bsV`, `(V,c)=1` or `(u,x/g)=d`.
* 20,000 random (b, s, g | b), up to b ≤ 10⁶: the Jacobi symbol `(g/n) = 1` every time (see F1 below).

## 2. §1 (random shifts): checked, correct

* **Near-period bound.** `d(y)=|(E+y)∖E|` has mean `∫∫1_E(x−y)(1−1_E(x)) = u(1−u)`. It is subadditive because
  `|(E+y+z)∖E| ≤ |(E+y+z)∖(E+z)| + |(E+z)∖E|`, and symmetric because the two sets have equal measure. If `|{d<ε}|>1/k`,
  the k-fold sumset covers T, so `max d < kε < δ(1−δ) ≤ u(1−u)` contradicts the mean.
  * The discrete proof holds. Contract to a margin ν; the grid count gives `> (r−1)/k + 1` points. Iterated
    Cauchy–Davenport gives `k|A|−(k−1) > r`, so `Z/r` is covered, and the margin `ν > 1/(2r)` fills T.
  * `|E∩(E+y)|` is a sum of `Q²` piecewise-linear pieces, so `{d<ε}` has `O(1+Q²)` components and the grid error is `O((1+Q²)/r)`.
  * Removing the zero grid point only helps.
* **Growth.**
  * Overlap: `|E∩(E+U)| = ∫_E 1_E(z−U)`. Its mean is `≤ u(u+O(Q/r))`, so Markov at `ξu` gives the stated bound, and failure means exactly "new measure < (2−ξ)u".
  * `Q ≤ 2^i` at step i, and `Q²/r ≤ L^{2ρlog2−C} → 0`. Only `C > 2ρ log 2` is actually needed; the stated C has spare room.
  * Success count: `N ≤ (γw + log 4δ)/log(2−ξ) + (1−2δ)/ε + 1 ≤ (ρ−3κ)w + O_ε(1)`. With `m−⌊κw⌋` steps there are at least `2κw − O(1)` failures.
    * Specifying `⌊κw⌋` failing positions (at most `2^m` choices) and conditioning step by step gives `2^m θ^{κw} = L^{ρlog2+κ log θ}`.
    * Phase 3: conditional on E\*, `P(x−U_i ∉ E*) ≤ δ + O(Q/r)`, independently over the last `⌊κw⌋` steps, and `E_m ⊇ E*+U_i`. The union over `O(L^γ)` test points gives `L^{γ+κ log 2δ}`.
  * Test grid → open arcs: a point x in `(a+ℓ/4, a+ℓ/2]` has a subset sum in `[x−ℓ/4, x] ⊂ (a, a+ℓ)`. Correct.
  * Order of constants: ξ, κ (from γ, ρ), then θ and δ (from A), then k ≥ 2/θ and ε < δ(1−δ)/k; none of them depends on L. Consistent.
* **The arbitrary-saving assertion is genuine.** The failure probability is `≤ L^{−A}` for every A, i.e.
  `e^{−ω(m)}`, which is superexponentially small in m. The intuition matches: failure needs roughly `(ρ−γ/log 2)w`
  "wasted" steps, each of which needs `U_i` to land in a set whose measure can be made arbitrarily small. I tried to
  falsify this with candidate e^{−O(m)} events (all U_i in a fixed short arc; all U_i near `{0, 1/2}`). Each of them
  either still covers, since mσ → ∞, or costs `(1/m)^{Θ(m)}`.
* **"Sharp" or "entropy threshold".** The only sharpness is the trivial converse: 2^m subset sums cannot meet L^γ
  disjoint arcs when γ > ρ log 2. That converse is sharp **for the F-orientation mechanism only**. The actual root set
  has `2^{ω(n)}` points, including primes of n outside M, so no converse for roots is proved or true as stated. The
  note does not assert one explicitly, but the commit title ("up to the entropy threshold") and the §0 headline should
  say "entropy of the m F-orientations" (fix 2).

## 3. §2 (transfer): checked, correct

* Discarding `ω_M(b) > C_A w`:
  * The count is `X(w+O(1))^u/u! ≈ X L^{−C_A log(C_A/e)}`.
  * The number of products is `exp(O(wL^{1−η})) = p^{o(1)}`, and the same holds at the endpoint `exp(L/w²)`.
* CRT model. `r|F` automatically avoids `gs`, since r divides 4bs−1. Given `n≡0 mod r`, the lifts of b mod r² put `n/r mod r` in bijection with `Z/r`, so "nonzero" is uniform. CRT gives independence, and `gF² = p^{o(1)} ≪ X`.
* Shifts. `U_r = 2jz_r (n/r)^{−1}/r`, where `z_r` depends only on (p, g, r) and `r ∤ 2jz_r` (j is a unit mod n). So `U_r` is uniform on nonzero fractions, which is exactly §1's input with `r > L^{20} > L^{19}`.
  * C = 19 works: the requirement is `2·2·log 2 + 2 log 2 + 2 ≈ 6.2`.
* Identity (2). Write `c = c'e' + Σ ±z_r e_r` with `e_r = (n/r)[(n/r)^{−1}]_r`. Switching an orientation shifts `c/n` by `∓2z_r[(n/r)^{−1}]_r/r` mod 1, and j and v act affinely. Correct, and replayed (300/300).
* Union over (g, F): `Σ 1/(gF) ≤ ∏(1+1/r)² ≪ L²`. Rounding is `O(F)` per pair over `p^{o(1)}` pairs, and the union over s and j costs `L^{2K}`. Taking D large finishes the proof.
  * Overcounting over F is harmless: one good F per g suffices.

## 4. §3 (exact exit): checked, correct

* `4gu² = (4bs)·d c² ≡ dc² ≡ −4pgd = −4pbs ≡ −p mod n`, so k is integral.
* `kn = p+4gu²` with `n ≡ 3`, `p ≡ 1 mod 4` gives `k ≡ 3 mod 4`.
* `p+k = 4bs(p+dc²)/n`, so `x = bsV`.
* `(V,c)=1`, since a common prime would divide p while c < p.
* `(u,x/g) = (dc,dV) = d`.
* Map onto CHARGE §3 with `t=n`, `R=gu²`, `U=u`. Then `D=d` and `W=c≥2`, the credit is `gd=bs`, and `g|b|x`.
* CHARGE (2):
  * `16x²W²/k² ≤ p^{.2}`
  * `4R ≤ p^{.2+o(1)}`
  * `64x²R²W⁴/k² ≤ p^{.7+o(1)}`
  * `4R²W² ≤ p^{.5}`
  * `k ≥ p^{.95−o(1)}`

  All correct.
* `c ≍ bL^{α−γ}`: the interval length is `≈4bsL^{−γ} ≤ 4bL^{α−γ}`, so it fits in (1,b). Correct.
* `c ≡ v mod D`. Let `t = (c−v)/D` range over an interval of length nL^{−γ} and apply §2 with `j ≡ D^{−1}`, `v' = −D^{−1}v`. The integer `Dt+v ∈ (1,b)` is then the root. Correct, provided `j mod r` is fixed for each r, which it is.

**F1 verified (stronger than stated).** For every `g | b`, `(g/n) = 1`. For an odd prime q | g, reciprocity with
`n ≡ −1 mod q` and `n ≡ 3 mod 4` gives `(q/n) = (−1)^{(q−1)/2}·(−1)^{(q−1)/2} = 1`. If 2 | g, then 8 | 4bs, so
`n ≡ 7 mod 8`. Hence the Jacobi product `(−4pg/n) = (−p/n)` does not depend on g, and it equals −1 at an odd square.
The root hypothesis therefore fails at squares for **every** g. I replayed this on 20,000 random triples.

## 5. Required fixes (by location)

1. **§2 Theorem statement.** The multiplier set must formally include `j ≡ D^{−1} mod n` for `D ≤ L^K`, `(D,n)=1`.
   These are residues whose value mod each r is independent of n, not integers ≤ L^K. §3 currently patches this
   after the fact; state it in the theorem.
2. **§0 Result and the title.**
   * Define L (= log p), and write the hypothesis as `⌊ρ log log p⌋` M-primes.
   * Say "almost all b" and "divide n", rather than leaving "label" ambiguous between b and n.
   * State that the exponent threshold `ρ log 2` is the entropy of the m F-orientations, sharp only for that mechanism. No converse is proved for the root set, which has `2^{ω(n)}` points.
3. **Scope: prevalence caveat** (one sentence).
   * The theorem is conditional on `ω_M(n) ≥ ⌊ρw⌋`. Typically `ω_M(n) ≈ (1−η)w − log w`, so the hypothesis holds for most b only when `ρ < 1−η`. Even then, the set where it fails has only a fixed power saving (Sathe–Selberg), not an arbitrary one. The theorem's range `ρ ≤ 2` is mostly vacuous.
   * For a **fixed** g, labels n that have roots are composed of split primes, so their typical `ω_M(n)` is about `(1−η)w/2`. The operative γ is then `< (1−η)(log 2)/2` unless the sign supply varies g.
   * The arbitrary A is what makes the result usable under any such weighting. This matches the note's last §0 remark; make it explicit.
4. **§3 hypotheses.** Spell out "the root hypotheses" as: (i) `≥⌊ρw⌋` M-primes exactly dividing n; (ii) `−4pg` a unit square mod n. Either explain `K ≥ 1+α` or drop it, since it is unused as far as I can see.
5. **§1, cosmetic.** Note that only `C > 2ρ log 2` is used (for `Q²/r → 0`). Replace "clockwise" with an explicit inequality `σ ≤ x ≤ σ+L^{−γ}/4`.
6. **§0 F1.** Optionally strengthen to the g-independence `(−4pg/n) = (−p/n)` proved above.
7. **§0 Review line.** Cite this review once the fixes are applied.

None of these fixes changes a label or the triage.
