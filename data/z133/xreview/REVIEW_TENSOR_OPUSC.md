# REVIEW_TENSOR_OPUSC — hostile cross-lab review of z133 TENSOR at `4fa180a40`

Reviewer: Claude (Opus, side agent z133-rtensorc). Author lane: Astra. Read via `git show 4fa180a40:notes/z133/TENSOR.md`
and `git diff 2d8dfd6de..4fa180a40`. The diff touches only `notes/z133/TENSOR.md` (§0 Result §9 and Label, new §9). No
scripts or data changed.

**Verdict: ACCEPT-WITH-FIXES.** I found no substantive error in §9, the new n^{−1+o(1)} reduction. Every deduction in
the fibre, Kneser-stabilizer, prime-test, composite-conductor, duality and recursion steps checks out line by line at the
note's level of rigour. The fixes below are constant-level slips, scope and §0 wording, and one recommended statement of
the residual target. **No CLAIMED proof of ES, and no claim of one.** Triage **NULL** (a conditional reduction) is
correct, and STATUS delta none is correct. §§7–8 (`2d8dfd6de`, not previously cross-reviewed; the earlier
[REVIEW_TENSOR_OPUS](REVIEW_TENSOR_OPUS.md) covers §§1–6 at `cfc8d4267`) were spot-checked as inputs to §9 and also hold
up, with one more constant-level omission (F2).

## 1. What §9 claims, restated precisely

Fix one bank A (n primes), a reserve R (⌊n/3⌋ primes), and ⌈4V⌉ reservoirs. Each reservoir has J=⌊n/(100V²)⌋ blocks of
h=⌈10V⌉ primes, and the whole partition is fixed before B. Then, for all Z-rough B∈(Y,2Y] outside a set of size
Y n^{−1+o(1)}, there are d_*|B with d_*≤n^55 and a unit c (depending on B, not on the target) such that every target t
with t·c^{−1} mod d_* in the image of R's odd products mod d_* is an odd A-product mod B. In §8's law, the mass with
I(B)≤n^{.9} that is exceptional here is ≤n^{−.1+o(1)}. Coverage mod d_* is **not** proved and is left as a hypothesis.

## 2. Line-by-line check of §9

**Budget of reservations.** The reservoirs use 4V·J·h ≈ 4V·n/(100V²)·10V = 0.4n primes, plus n/3 for the reserve, so
about 0.733n ≤ n. ✓ The recursion needs at most ω(B) ≤ log 2Y/log Z < V steps, below the 4V reservoirs. ✓ All unions
over reservoirs, u and dyads cost V^{O(1)}=n^{o(1)}, since log V≈w and log n=w^{1.2}. ✓

**Setup exceptions.**
* B sharing a prime with the bank: n(Y/X^{.9}+1), which is ≪Y n^{−1}. ✓
* Squarefull part >n^5: Σ_{m sqfull>n^5} 2Y/m ≤ 2Y n^{−5/3} Σ m^{−2/3}, and the last sum converges (Euler factor
  r^{−4/3}/(1−r^{−2/3})). ✓
* Heredity to divisors: for p^a∥d with a≥2 we have p^b∥B with b≥a. ✓
* A prime z>n^6 dividing d has exponent 1 (z²>n^5). ✓
* In the composite case, the primes of exponent 1 in d have product >n^{55}/n^5. Since every prime is ≤n^6, greedy
  multiplication stops in (n^50,n^56]. ✓

**Fibre and block sizes.**
* M ≥ 2^{h−1}/φ(u) ≥ Y^{10 ln 2}/(4Y) ≈ Y^{5.93}/4 ≥ Y^5. ✓
* Each W_j depends only on (u, block). ✓
* Collisions: a bad v has ≥ M²/|C_j| > M²J/(16U) collisions. Summed over v, the total is ≤ UM + M²·#{admissible v | a−b}.
* Divisor count: a−b has O(V²/log Z) prime factors >Z, and a composite v uses at most 56 log n/log Z = 56w^{.1} of them.
  So the count is exp(O(w^{.1}·w)) = exp(O(w^{1.1})) = n^{o(1)}. ✓
* Result: #bad ≤ 16U²/(MJ) + U n^{o(1)}/J = U n^{−1+o(1)}. Averaging over j gives the "half the blocks" statement. ✓

**Kneser and the stabilizer.**
* Multi-set Kneser: |∏C_j| ≥ Σ|C_jH| − (J−1)|H|.
* If |H| ≤ 4v/J, the J/2 good blocks give ≥ (J/2)(4v/J) = 2v > φ(v). Contradiction, so the index is <φ(v)J/(4v) < J/4. ✓
* The number of j with |C_jH| ≥ 2|H| is at most index−1 < J/4. So ≥3J/4 blocks lie in one H-coset, and every χ∈H^⊥ is
  constant on them. ✓
* Replayed on random toy instances (§4). ✓

**Prime case (v=z>n^6).**
* U ≥ n^6/2 gives J ≤ 2U^{1/6} ≤ 2U^{.25}, so (4) applies for every s≤J.
* a≠b in W have a/b with exponent ±1 at a block prime q>X^{.9}>s. ✓
* Off-diagonal: Σ_{s≤J} √U s V^4 ≤ √U J²V^4 ≤ √U n²/10^4 ≤ U n^{−1}. ✓
* Diagonal: U²V/M is negligible. ✓
* z equal to a block prime cannot divide B. Deleting those degree-one terms costs O(s h l), as in §7. ✓
* Dividing by 3J/4 gives H=G. ✓

**Composite case.**
* Lemma (∏s_z)/ord θ ≤ R(v): per prime r, Σb−max b ≤ Σa−max a whenever b≤a, by anchoring at argmax a. R(f) ≤ R(v) for
  f|v, since adding a coordinate cannot decrease Σa−max a. ✓ Both were replayed (§4).
* Deleting R(v)>n^3: the bound f(m) ≤ Σ_{e|m} f(e) gives Σ_m f(m) ≤ ∏M_j·∏_r Σ_a r^{−(Σa+max a)/2}. Single-entry terms
  contribute k/r, so the log cost is O(k^5 + k log log Y + k²) with k=O(w^{.1}). That is O(w^{1.1}) = o(log n). Markov at
  n^3 with the half moment gives U n^{−3/2+o(1)}. ✓
* Hence ∏s_i ≤ J n^3 ≤ n^4. ✓
* Conductor test. Drop distinctness (termwise nonnegative |·|²) and expand, so the sum factors into ∏_i S_{s_i}(a/b;U_i).
  - Each factor is O(√U_i s_i V^4), because every block prime exceeds n^4 ≥ s_i and lies above the whole support (≤4n^6).
  - The extension to s_i>2U_i^{.25} is fine. For s≥4U there are no z≡1 mod s in the support. Otherwise the GRH error
    √U(log C+d) is uniform in d=φ(s), as derived in §3.
  - Per order tuple the cost is √F·n^{4+o(1)}. There are n^{4+o(1)} tuples (Rankin: n^{4+4/w}ζ(1+1/w)^k = n^{4+o(1)}).
  - Times 2U/F this is U n^{8+o(1)}/√F ≤ U n^{−2+o(1)}. The diagonal is negligible since M≥Y^5. ✓
* Duality step:
  - If z is active in H^⊥, the projection to the z-factor is onto a nontrivial group, so at least half of H^⊥ is
    nontrivial at z.
  - So E log f ≥ ½ Σ_active log z.
  - With every f<n^{20} this gives ∏active < n^{40} < n^{50} < v. So some z|v is inactive, G_z ⊆ (H^⊥)^⊥ = H, and the
    product set is G_z-invariant. ✓ Replayed (§4).

**Recursion and CRT.**
* The z_i are distinct and (z_i, d_i)=1, so B ≅ d_* × ∏z_i.
* s_i is fixed mod d_i, and z_j | d_{j−1} | d_i for j>i, so s_i is fixed mod every later z_j.
* Solving backwards (z_m first, then z_{m−1}, …) never disturbs the residues already fixed. The required reserve residue
  is t·(∏c_i)^{−1} mod d_*.
* The parity count is right: odd reserve × even reservoirs = odd.
* So "one fixed translate of the reserve image" is exactly right, and d_*=1 when B is squarefree with all primes >n^6. ✓

**Exceptional sum.** Σ_res Σ_u Σ_dyads U n^{−1+o(1)}·(Y/(uU)+1) = Y n^{−1+o(1)}. The μ-statement is
n^{.9}·Y n^{−1+o(1)}/(Y D₀/(P₀l²)) = n^{−.1+o(1)}, using P₀ = n^{o(1)}. ✓

## 3. Spot checks of §§7–8 (inputs to §9)

* **(7).** The witness event has probability ≥1/2: Markov at 4× the Cauchy mean gives 11.3h√(log/n) ≤ δ, and E costs
  4h/n. ✓
* **Parity removes ε, and ψ is constant on a fibre mod u.** ✓
* **Large-order arc count.** O((1+δs)(z−1)/s) classes. ✓
* **Small-order sum.** Σ_{s≤U^{1/6}} √U s V^4 = U^{5/6}V^4. ✓
* **Absolute consequence.** Y V^C(n^{−1/2}+Z^{−1/6}) per dyad. ✓
* **(8) and (9).**
  - The root Fourier factor is E|cos(2π·unit/r)| ≈ 2/π < 2^{−1/2}. ✓
  - Only ≤25w^{1.1}/log w = o(J′) primes r_j divide a frequency ≤Z^{1000}. ✓
  - The cases D≤Y/P₀, active z>n^4, and n^4-smooth D>Y/P₀ were checked. In the last case the Rankin exponent gives
    exp(−l/(2w^{1.2})). ✓
  - Final ratio Z^{.1−.12}l² → 0. ✓

## 4. Independent replays (mktemp -d, ulimit -v 2e6, timeout 45, one process, uv + sympy)

Scratch: `/tmp/tmp.xNVKeAbrtU/t.py` (not committed).
* **Kneser.** In (ℤ/15015)^× (v=3·5·7·11·13), 40 random families of J∈{3..6} sets were tried. The multi-set Kneser
  bound and the "#{j: |C_jH|≥2|H|}·|H| ≤ |G|−|H|" deduction gave 0 violations.
* **Duality.** For 25 random subgroups H (1–3 generators), the exact H^⊥ was enumerated over all 5760 characters.
  E_{χ∈H^⊥} log f(χ) ≥ ½ Σ_active log z gave 0 violations.
* **Valuation lemma.** For Σb−max b ≤ Σa−max a (b≤a) and the monotonicity of R under adding a coordinate, 20000 random
  vectors gave 0 violations.
* **Hand arithmetic.** The reservation budget (0.733n), M≥Y^5, J≤2U^{1/6}, √U J²V^4 ≤ U/n, and all n^{o(1)} exponent
  comparisons (w^{1.1}, w^{.1}log w and k log log Y against log n = w^{1.2}).

**Not checked:** the KIT §§1–2, 7.1 inputs; the full proof of (8), beyond the Fourier constant and the o(J′) count; the
§3 explicit formula (covered by the prior Opus review); CUT/CHARGE minimality; §§1–6 beyond the prior review. Nothing is
formalized.

## 5. Stress points and debate

* **D1. The residual d_* is the whole difficulty, and §9 should say exactly why.** Two parts of the argument fail on the
  residual. Primes ≤n^6 fail J≤2U^{1/6}, the prime test. Composite conductors <n^{20} fail √F≥n^{10}, because the
  order tuples cost n^8. A bank whose primes all lie in an index-2 subgroup mod some prime z∈(Z,n^6] kills every B with
  z|B. That is mass ≈1/z, which is not negligible a priori. §8's divisor equidistribution only reaches d≤Z^{100}, which
  is far below n^{55}, so neither §2's small-conductor test nor KIT's μ{d|B}≪l/d transfers to d_* as written. The note
  says the coverage is "not known" but does not name this barrier (F4).
* **D2. A possibly cheap extension (reviewer sketch, UNVERIFIED, not for promotion without a lane check).** The trivial
  bound μ{d|B, I≤n^c} ≤ n^{c+o(1)}/d holds for d≤n^{55}. So does §2's positive test summed over all characters at all
  Z-rough d≤n^{55}. There the divisor cost of N_a−M_a is n^{o(1)}, because d_*≤n^{55} has O(w^{.1}) prime factors;
  this is exactly what §9 buys.
  - Together they appear to exclude near characters mod d_* (on the reserve) of order >n^{c+δ}, for any cap c<1/2.
    Distinct powers are usable up to j≈n^{1/2−o(1)}, from 2hj²log(4Y)/(n/3)<1/2.
  - The residual would then be near characters mod d_* of order ≤n^{c+δ}, the "almost-torsion" case. If the lane
    agrees, the open target becomes sharper.
* **D3. The asymptotics are extreme.** n>Z^{100} needs w^{.1}>100, i.e. w>10^{20}. P₀=n^{o(1)} needs
  w^{.1}≫4·10^6 log w. These are harmless, since there is no effective claim, but "sufficiently large" here is beyond any
  computation. The note already disclaims an effective onset.
* **D4. Significance.** The n^{.9} cutoff is still far below the crude I≪L/l, and L/l ≫ n^{.9} because n = X^{o(1)}.
  So the low-multiplicity input remains the main gap. §0 is honest about this.

## 6. Required fixes, by location

* **F1 (§9 "Summing and recursing").** The number of multiples of uv in (Y,2Y] is ≤Y/(uv)+1 ≤ 3Y/(uU), not 2Y/(uU).
  The constant is harmless.
* **F2 (§8 proof, non-squarefree B).** The per-class "+1" terms for Z<z≤√(Y/P₀) add D₀√(Y/P₀). The stated
  O(D₀Y/(P₀Z)+√(YP₀)) omits it. It is negligible.
* **F3 (§0 Scope).** Mention §9's alternative input: the n^{.9} cutoff plus reserve coverage mod d_*. The Scope line
  currently names only §8's low-multiplicity input. Optionally add Rankin/Markov next to Kneser, and note that §9 uses
  (4) with ξ trivial, including its s>2U^{.25} extension.
* **F4 (§9, after the μ-paragraph).** Add one sentence naming the residual barrier (D1): primes ≤n^6 and conductors
  <n^{20} are where the per-block test cost exceeds F/J, and §8's equidistribution reaches only Z^{100}.
* **F5 (§9 Setup).** State explicitly that the reserve/reservoir/block partition is fixed before B, as the exceptional-set
  quantifier requires. This is implicit now.
* **F6 (§0 Review).** Update from "none" to cite this file and REVIEW_TENSOR_OPUS.

## 7. Triage

NULL (a conditional reduction, cross-reviewed). No STATUS delta. At most one WAVES line. If D2 is verified, it could
become a TARGET refinement ("almost-torsion characters mod d_*≤n^{55} under a multiplicity cap <n^{1/2}"), subject to the
FRONTIER §4 screens.
