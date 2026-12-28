> Independent Opus 5.5 review of the z120 pin `4e3cc6b04` (2026-12-28 UTC). Line numbers and verdicts refer to that pin.

**Review of `notes/z120/ARTIN.md` §§1–6 and 8–14 (positive interpolation, obstructions, reserve gain, spectral calibration, programmed arithmetic, parity kernel)**

**Pin:** `4e3cc6b047020fe0d9c099e9e07c006f458b6d96`. **Reviewer:** Opus, cross-lab, reviewing Astra work. Inspection only: I made no edits, commits or messages.

**Scope:** §§1–6 and 8–14 of `notes/z120/ARTIN.md`, plus `scripts/z120_artin.py`. §7 (Theorems P and Q) is assigned to another reviewer and is **not reviewed here**. Where I quote a §7 result, I take it as an interface only.

**Inherited inputs, used as interfaces and not checked by me:**
- Maynard, *Dense clusters* Thm 3.1, through `notes/z81/GEOM_COMB.md` §2.
- The clean-scale prime input: `notes/z79/WILD_ES.md` §8 and `notes/z111/STEER.md` §4 (7).
- The sieve and last-prime switch of `notes/z117/CAT4.md` §9 and `notes/z84/BUDGET_MULTI.md` §1.2.
- Lean-checked Dirichlet GRH (`notes/z84/LIT_SCOUT.md` §2, unrefereed).
- Linnik, Siegel–Walfisz, BV, the multiplicative large sieve and Chebotarev.
- The two-slot criterion (`notes/z84/SUMPROD_EXPAND.md` §§1–2). I re-derived its easy direction: the denominators `x, cpx/a, cpx/b` sum correctly.

## Overall verdict

**ACCEPT-WITH-FIXES (local and cosmetic only).**
- I found **no fatal and no substantive gap** in the assigned sections.
- I re-derived every exact identity and inequality I could reach. Each holds as stated, including the delicate ones: (5), (20), (22)/(25), (26)/(27), the Fejér bound in §10.2, the operator-norm bound in §10.2, the §10.3 replacement laws, (28), (30), the (33) root count, and (35)/(36).
- There is **no averaging leak**. Each of §§3–6 and 11–14 is explicitly a statement that *some* primes exist with given public data, not a claim at every p. The pointwise statements are deterministic or rel. GRH: §2 supply, §10.1 (28), §14.1.
- The scoping is accurate throughout. Nothing is presented as ES, and no row theorem is turned into an all-p claim.

| Part | Verdict | Severity of findings |
|---|---|---|
| §1 source reading / transfer (Assessment) | ACCEPT | cosmetic |
| §2 reserve lemma (3)–(5), (4) | ACCEPT | — |
| §2 prescribed-p supply (rel. Lean-checked Dirichlet GRH) | ACCEPT-WITH-FIXES | local (label and exponent margin should be stated explicitly) |
| §2 (★)-zero example | ACCEPT (independently replayed) | — |
| §3 exact interpolation missing one pair | ACCEPT-WITH-FIXES | cosmetic (statement vs proof on h mod 4) |
| §§4–6 quiet windows A/B, (9), shell, (5)-equality | ACCEPT rel. inherited sieve interfaces | local (density) |
| §8 controls (EVIDENCE) | ACCEPT (replayed) | cosmetic (F4 description) |
| §9 parity-guarded kernel (22)–(27b) | ACCEPT (exactly re-checked) | — |
| §10 supply/(28), pair-margin orders, inverse theorem | ACCEPT | — |
| §11 programmed reserve word | ACCEPT rel. §§5–6 | — |
| §12 diffuse-test obstruction (30), full hit | ACCEPT | — |
| §13 annihilation of `q^{1−o(1)}` modes | ACCEPT | — |
| §14 RIP-type overlap test and sharp scale | ACCEPT; the chaining constants were not rederived line by line | — |

## Replays and independent checks

1. **`scripts/z120_artin.py`**, run as `ulimit -v 1800000; timeout 300 …`, takes 0.5 s. All asserts pass.
   - The output matches every number in the §8 F1–F4 table.
   - The compressed diagnostic finds examples at exactly 10 of the 14 (★) misses, as claimed.
   - The §14.3 row reproduces: `γ=4/147`, `K(hit)=−4/147`, `K(overspend)=41/1029`, 3068 of 4282 modes retained.
   - I read the code before running it. It uses exact `Fraction` arithmetic for the kernel, and the (21) check is done by differences.

2. **§2 example, independent exact replay** (my own code):
   - p=83449 and q=107 are prime, `(p/q)=−1`, and x=20889.
   - The labels of M=2321 are `1,11,104,74`, i.e. `1,11,−3,−33`.
   - The exact LHS of (5) is `1/12 = E/3`.
   - The x-hit `(3,211)` exists. So the claim "(3) at ρ=1/2" is valid, since the omitted part is ≥0.

3. **(25)/(22), exact coefficient-level check independent of any modulus.**
   - For d=1, 3 and 4, all partitions I, and all v in `[−2h,2h]^d`, I checked two things. On legal targets, `max K(−l^v) = −γ` exactly. On illegal words, `min K ≥ 0`, with equality attained.
   - The d=4 run covered 8.5M vectors, within the range where `p_v≠0`.
   - This extends the script's d=2 check and confirms the monotone ratio chain `a_{2h}(r)/a_h(r) ≥ λ^{−|r|}`. I also verified that chain algebraically: the factor equals `1+h(2j+1)/((2h+j+1)(h−j))`, it is increasing in j, and it equals `1/λ` at j=0.

4. **§9.1 majorant.** The quadratic Hermite interpolant satisfies `√(1+y) ≤ (1+u−2u²/9)/√2` on `[−1,1]`: the numerical minimum gap is ≈0, attained at the nodes. Its circle mean is `2√2/3`. I checked the sign of the Hermite remainder by hand.

5. **§10.2 operator norm.** `‖T₁−T₀‖ = 3/(2r)` for r=2, 3 and 4, checked numerically. It matches the eigenvalue formula `−(3j/r)(−1/2)^j`.

6. **Constants.**
   - `binom(64,32)/4^32 = .0993 < .103`.
   - `.6 ln5 = .9657`, `.57 ln5 + 4/64 = .9799 < .981`.
   - High- and low-order failure exponents: −.108 and −.287 at s=.6 log q; −.040 and −.272 at s=.57 log q.
   - `.57 ln(8/3) = .5591 < .560`.

7. **paper1.tex spot reading.** I read lines 120–300, 650–772, 1495–1670, 1862–1998 and 2132–2179.
   - The §1 paraphrases are accurate. The overlap enters the pair contribution as `P_{ji}/d²−C_{ji}/d` with a minus sign.
   - The recurrence cost ratio is as stated.
   - The character weight `k+Re(e^{−ivt}χ_τ)` depends on the trivial type at ordinate 0 being absent, because `ζ(1/2)≠0`.
   - The strictness `q(Y)≥0 ⇒ n>0` needs an already nonzero order.
   - The majorant is built from shift averages `±π/(2γ)`.
   - The Jensen argument is at lines 1912–1928.
   - Minor point: the note writes the interval length as `A+(M+5)log(2+|n|)`, but the source has `A+(M+5)log r_n` (l. 2179).

## Section-by-section comments

### §2
- **The reserve lemma is correct.**
  - Under a miss, every negative term `g h^{−1} l^v = −1` vanishes for every shift with digits in `[−2,2]`, because `a·l^{v+} | MR = N`. The positive side is bounded below by the diagonal.
  - Odd orthogonality gives `E = (1/m)Σ_odd|U|²` under a miss. So "(3)⇒(1)" follows: the total would be `< (1−ρ)E + ρE`.
  - Replacing E by `1/τ(M)` is valid for every probability on `D(M)`.
  - (4) needs only `2√R < k`, so `2R < k` is more than enough.
- **Supply.** The GRH error over the modulus `8Rap` is `O(√T log² p)`, which is fine even though `p ≫ T`.
  - The summed error `T^{.56+2/64} = T^{.591}` must be power-smaller than `T/R`, and `T/R ≥ T^{.6−o(1)}`.
  - This is true, but the margin is only 0.009 in the exponent. It relies on the o(1) in `log R ≤ (.4+o(1)) log T` being **nonpositive**. At `d = .2 log T/log log T`, `log ∏ l_i ≈ d(log d + log log d + O(1))` is below `.2 log T`.
  - **Fix (local):** state `R ≤ T^{.4}` for large T, with this one-line reason.
  - The quadratic-mode vanishing is correct: `(R/q)=1` because R is a square, `(x/q)=(p/q)=−1`, and complementary divisors cancel. The remaining odd characters have order `≥2T^{.02}`.
- **The (★) exit** `u=1, C=(l+1)/4, B=(p+1)/l` is correct: `4BC = (p+1)(l+1)/l = p+1+B`.

### §3
- The arc and quotient algebra is correct.
  - Ratios of `π^{-1}{−L..L}` are exactly `G∖π^{-1}{h}`.
  - The odd part of `u` is `Re χ₀` everywhere, using that the antipodes partition G.
  - The time-node Gram argument works because the symmetric Γ with 0 excludes the phases 1 and −1.
  - The signed corrections can be dominated using `u ≥ sin(π/2h)` and strictly positive time weights.
- The construction in §3.2 is careful.
  - The identity `k_{ij} = k_{ia} + M_{ia}k_{aj}` drives both the distinct-roots and the coprimality claims.
  - `π(M_{ij}) = 0` holds: the ±1 classes cancel, and earlier factors are 1 at future designated primes.
  - It follows that `π(P_i) = π(P_j) = 0`, so P_i is a square at r, as required for the Jacobi sign.
  - Nonproportionality follows from `k>0`.
- **Cosmetic:** the theorem says "arbitrarily large prime h", but the proof takes `h≡1 (4)`. The argument also works for `h≡3 (4)`: the quadratic subfield `ℚ(√−h)` is not `ℚ(i)`, and `−1↦h` needs only `r≡3 (4)` and `h | (r−1)/2`. Either restrict the statement or add this remark.

### §§4–6
**Checked and correct:**
- The avoidance proof in §5.2:
  - projection to odd components;
  - the order-of-4 generator choice (at r=7, 4 forbidden generators out of 6);
  - the rational test in B with height `100R² ≤ T^{.8+o(1)} < q`;
  - the two-roots-per-random-class union bound against `q^{.966}`.
- The moment bounds in §5.3:
  - `|(4y²−1)/3| ≤ max(y,1/3)`;
  - exact constant terms for character orders above 32;
  - the bound sup ≤ (2D+1)·mean for nonnegative trigonometric polynomials;
  - the common angle θ, so there is no union over frequencies.
- The reduction of (9) to the coefficients of (12) after freezing the logs.
- The first-J-forced-window argument in A: every small prime other than the q's is a QR of p, and `3q > 2T`.
- The equality of (5) in B: the `+1` exclusions in (11) and (13) and in the unequal-exponent step remove every nonconstant reserve term.

**Other points:**
- The negative answer to `Z52D_FOURIER.md` §3.6 is correctly scoped. `c(χ)` there is exactly the ratio law in (9), so `|c(χ)| ≤ q^{−.003}` at constructed obstructed windows refutes "some χ≠1 has c≥0.2" *there*. §3.6 is itself an Assessment.
- **Local:** §5.4 and §6 are very compressed. The shell all-or-none bookkeeping and the `O(Zτ(B₀))` count are correct but hard to audit. I checked them only at the level of the stated inequalities.
- §6 inherits the CAT4 §9 sieve, which I did not rederive.

### §8
- **Cosmetic:** the F4 "compressed diagnostic" scans every `q≡3 (4)`. Five of its ten hits use `q≡7 (8)` with reserve prime **2**: 5569, 712321, 1726201, 8813281, 944329, 1915201 and 5410441 have axes (2,).
- That regime is excluded by (6) (`q≡3 (8)`, reserves of primes `3 mod 4`). Say so in the F4 cell, so the diagnostic is not read as evidence in the (6) regime.

### §9
I verified everything exactly:
- the identity `λa_{2h}(1) = a_h(1) = b₀`, hence equality on legal words and gap γ;
- the guard `λb ≥ p` on illegal words;
- the discard accounting: total ≤ρ, the shift to the principal changes entries by ≤2ρ, the final constant is `−γ+4ρ`;
- the bound `λ^{−d} < e^{1/6} < 2`;
- the Hoeffding union over `2^d|G|` entries;
- the cube-root Markov bound (27) with exact product means;
- (27a), using `2^s ≤ ∏(1+u_i)` and coordinate means ≥b₀;
- (27b), using `1−u/2 ≥ 2^{−u}` and the Laplace bound `(C/√r)`.

The principal weight of the sampled kernel (≈`γ/16`) is consistent with §12's lower bound (30). There is no hidden conflict.

### §10
- (28) is correct, including the cases where the small pair contains the unused group (`b ≡ p/(4Rac)`). The deletion total is `3^d L^{−δ}(log L)²·T/(R log²T) = o(·)`.
- §10.2:
  - The block-word realisation needs (21) only to make the representations unique.
  - The odd-only argument correctly forces `K=0` off ±cube by antisymmetry.
  - The Fejér smoothing then gives `η ≤ e·2^{−d}`.
- §10.3:
  - The two replacement laws are genuine probability laws (I checked `p_i+u_i² = 7/8+cos2θ/8` and `p_i cosθ`).
  - The ratios `7n/(4d)` and `1−n/(2d)` are correct.
  - The sign analysis (only even mass helps the first, only odd mass the second) is right.

### §§11–14
- **§11.**
  - The guard count `(28d+1)^d = T^{t/64+o(1)}` is right.
  - The forced coincidences are right: the factor 2 forces a=0, and unique factorization forces `v=jw`, `ε=σ^j`.
  - The budget `κ₀<.981` and the noise exponents are right.
  - Union bounds are taken per row, not over the J-fold product, which is correct.
- **§12.**
  - (30) follows from K being ≥0 off `O_J(3^d)` labels and the atom bound `|w_χ| ≤ |G|^{-1}Σ|K|`.
  - The primitive-root bijection `g ↦ g^{2^i}` holds because `−g` is not a primitive root.
  - The full-hit energy is at most `2/(q−1)`.
- **§13.**
  - The count `Σ_{n≤2K} gcd(n,q−1) ≤ 2Kτ(q−1)` is right.
  - The three-point annihilator weights `1, −2Re ω, 1` are nonnegative when `Re ω ≤ 0`.
  - Siegel–Walfisz on log intervals of length `L^{−A}` at scale `≥L^α` is valid.
  - The rank argument by the difference operators `f(s+h)−e^{ivh}f(s)` is correct.
- **§14.**
  - The identities `Q_g = E−J_g = ½‖μ−gμ‖²` are right, and the principal term is correctly absent from `Q̂_g`.
  - Soundness of (36) on misses needs only `Ĥ ≥ H/4`, and its detection threshold is fine.
  - The lower bound in §14.2 correctly applies to the weaker "payment on misses" requirement.
  - The switch bound `J_g ≥ ‖ν‖²/16 ≥ E/16` holds by Young's inequality.
  - The chaining for (35) is the standard Rudelson–Vershynin route. I checked its structure (Maurey net, symmetrization, increment scale), not every constant.

## Required fixes (all non-fatal)

1. **§0 Label (local).** Write "rel. Lean-checked Dirichlet GRH (unrefereed)" explicitly for the supply clauses of §2 and §10.1. §0's "elementary except for the prescribed-p row supply as in §2" leaves the GRH dependence implicit.
2. **§2 (local).** State `R ≤ T^{.4}` for large T, with the one-line reason above. The `T^{.591}` vs `T^{.6−o(1)}` comparison depends on it.
3. **§3 (cosmetic).** Reconcile "arbitrarily large prime h" with `h≡1 (4)`, or add the `h≡3 (4)` remark.
4. **§8 F4 (cosmetic).** Note that the diagnostic includes `q≡7 (8)` and reserve 2, outside (6).
5. **§1 (cosmetic).** Correct the paraphrase `log(2+|n|)` to `log r_n` (paper1 l. 2179).
6. **§0 Review line.** Record this review.
7. **Readability (optional).** §§5.4, 6 and 13.3 would benefit from one displayed inequality per step. Everything is checkable, but slowly.

## Residual uncertainty and skipped parts

**Skipped or interface-only:**
- §7, by assignment, including every use of its laws in §2 and §8.
- Maynard Thm 3.1 applicability.
- The clean-scale input.
- A line-by-line rederivation of the §6 CAT4 sieve.
- The §14.1 chaining constants.
- paper1.tex lines 773–1459 and 2065–2379 (not read).

**Not independently replayed:**
- Any asymptotic construction. These are existence proofs with no finite certificate.
- The F2/F3 data files beyond the script.

**Main residual risk:** the dense §§5–6 and 11 bookkeeping, where one exponent misread could change a union bound. The margins I recomputed hold with room: about 0.035 in the exponent in §5.2, `.981−.980` in §11, and about 0.04 in §5.3 at s=.57 log q. Only the GRH margin in §2 (0.009) is tight, and it is handled by fix 2.
