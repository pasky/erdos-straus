# z112 RAW — cross-lab hostile review (Claude Opus 5.5, XREVA, wave z113)

**Overall verdict: ACCEPT** at the labels and scopes stated in the note's §0. No required fixes. I found no mathematical error, and I re-derived the doubled-valuation descent of §14 independently. Optional editorial points are listed at the end. This is the cross-lab review owed since z112: the author was GPT Astra, and the only earlier review was the same-model report `data/z112/xreview/REVIEW_RAW.md`. Nothing here is externally refereed. RAW proves no ES(p) at any prescribed prime. ES remains open.

## What was reviewed

* `notes/z112/RAW.md` at main `8d6d77ed1ccdd18a012cda43347bdfb4eca50356`, blob `2d217d454896b88a2059ea0ff3ff3401af6db5af`. This is identical to the author's final pin `82e1dd000f33f2c9f589c2142c81c35a82cee46c`.
* Cited inputs, checked as needed:
  * `notes/z84/GEOM_LATTICE.md` §2 (the Type II label);
  * `notes/z112/DRIFT.md` §9 (13), the conditional EMW input;
  * `notes/z81/CAP_ZERO.md` §2;
  * classical inputs (§2, §§5–7): the ray-class prime ideal theorem, Hasse–Minkowski, Witt, spinor norms, Hasse–Schilling–Maass, strong approximation for Spin, Borel–Harish-Chandra, and the Selberg 3/16 gap with Jacquet–Langlands. I checked how each is applied, not the theorems themselves.
* Master quotes:
  * `WAVES.md` z112 `+`3 and `−`1;
  * `FRONTIER.md`, where RAW is wave-only (consistent with Triage NULL);
  * `STATUS.md`, where RAW is not quoted.

**Method.** I hand-checked every PROVED claim before reading the Astra report. The replays used my own scripts in `.pi/side-agents/campaign-z113/XREVA-scratch/` (not committed):

| script | SHA256 prefix |
|---|---|
| `raw_checks.py` | c65d42febb29db0c |
| `pell.py` | ce8637ac91e087c8 |
| `desc.py` | 570bb0693bf0d047 |
| `atoms.py` | 1bec9096c6f22f81 |
| `p3.py` | 60f2db542043e897 |

All were run with `uv run --offline --no-project --with sympy python -B`, `ulimit -v ≤ 2·10⁶`. Each run took at most a few minutes.

## Section verdicts

| § | Claim / label | Verdict |
|---|---|---|
| 0, 4 | Results, labels, screens | ACCEPT. The labels match the proofs. Triage NULL and wave-only placement are appropriate. |
| 1 | Label identities, move tests, ray test (2), sign and cut | ACCEPT (optional F-R2) |
| 2 | Steering proposition (rel. prime ideal theorem in ray classes) | ACCEPT |
| 3 | 3361 trap and exit | ACCEPT (replayed) |
| 5 | Joining split labels in `Cl₂(K)`; `|G/G²| ≤ 2` | ACCEPT |
| 6 | Change to split level; local points; spinor-norm matching and strong approximation | ACCEPT |
| 7 | Primitive sieve by hyperbolic lattice counting with the congruence gap; large-prime tail | ACCEPT (optional F-R4) |
| 8 | Divisor test, four-way exit, return identities, ceiling obstruction | ACCEPT (replayed) |
| 9–10 | Paired Pell descent (8)–(12), criterion (11), examples | ACCEPT (587 random walks replayed) |
| 11 | Atoms (13), two payment hypotheses, nonbasic exit (14) and its converse | ACCEPT (optional F-R3; atom list replayed) |
| 12 | Scalar gap criterion (15), converse, exact split price | ACCEPT (replayed) |
| 13 | Simple-prime illustration | ACCEPT as **CONDITIONAL** on the unverified EMW inputs to DRIFT §9. The quoted form agrees with DRIFT (13): it allows negative `b₀` and `c = 1`. |
| 14 | Doubled-budget descent (elementary) and rational form (17); the conditional growth remark | ACCEPT (independent re-derivation; optional F-R1) |

## Hostile derivations (independent)

### §1
* **Identities.** `kf = b+th²`, `Ab = pf+th²` and `St = pf+b` follow from (1). Each of `kA`, `kS` and `AS` reduces to (1) after cancelling `bt`, `ft` or `pf`. The rational equation clears to (1).
* **Ray test.** At `h = 1`, `S = 4ej²ac−1` is prime to `j`. The converse with `j = 1` gives (1).
* **Sign.** I derived it without Kronecker periodicity. For an odd `ℓ | bt`, `k ≡ −p (ℓ)` gives `(p/ℓ) = (−1/ℓ)(k/ℓ)`. Reciprocity with `k ≡ 3 (4)` then gives `(ℓ/p) = (ℓ/k)`. At 2, `k ≡ −p (8)`. So `(bt/p) = (bt/k) = (−1/k) = −1`.
* **Paid labels have `p ∤ x`.** Otherwise `4 = 1/(x/p) + 1/Y + 1/(ebf) ≤ 3`.
* **Cut.** `k ≤ b+t ≤ bt+1 < 4bt`, so only the least window can pay.

### §2
* **Shears.** They preserve `det G = p` and the diagonal classes mod 4. If `h = 0`, then `kA = p` with `k, A ≥ 3`, which is impossible.
* **Γ(2) descent.** Nearest even multiple, with strict decrease because the parities differ. This ends at `(±1, 0)`, and the completion lies in `Γ(2)` after adding the first column if needed.
* **Local surjectivity.** At 2, `Q(u,v)` with `u` odd and `v ≡ 0, 2 (4)` is `≡ k` or `k+4 (8)`. Adding `2^{j−1}` to `u` flips the bit at `2^j`, since the `2^{2j−2}` term vanishes mod `2^{j+1}` for `j ≥ 3`.
* **The ideal `I`.** `I = (k, 2h+√−p)` has ℤ-basis `{k, 2h+√−p}` (closure checked via `kA = p + 4h²`). `N(ku + (2h+√−p)v) = k·Q(u,v)`. `O = ℤ[√−p]` is maximal because `−p ≡ 3 (4)`.
* **Ray class step.** `λα ∈ I` and `λα − α ∈ dI` locally at every prime. `Q`-value `k′` is prime, which gives primitivity and a root of `th² ≡ −b (k′)` after the sign computation.
* **Cutoff.** For `k′ > M+1`, none of the listed pairs can pay. Correct.

### §5 (the delicate genus step)
* **Conjugation inverts ray classes.** Odd rational norms are `≡ 1 mod 2O`.
* **Kernel of `G[2]`.** For `[I] ∈ G[2]`, `I/Ī = (η)` with `η ≡ 1 mod^× 2`. By Hilbert 90, `η = γ/γ̄`. Write `π = 1+√−p`. Then `π/π̄ = ((1−p)/2 + √−p)/((1+p)/2) ≡ √−p ≢ 1 (mod 2O)`, while conjugation is trivial on `O/2O = 𝔽₂[x]/(x+1)²`. So `v_{𝔭₂}(γ)` is even. Correcting by a power of 2 leaves an ambiguous ideal prime to 2, which is principal because `(√−p)` is principal. Hence `G[2] ⊂ ker(G → Cl)`, which has order `|(O/2O)^×| / |im(±1)| = 2`.
* **Sanity check at `p = 5`.** `G ≅ ℤ/4`: `𝔭₃² = (2+√−5)` and its generator `≡ √−5 ≢ 1 mod 2`. This is consistent with `Cl[2] = ⟨[𝔭₂]⟩` not lifting to `G[2]`. No contradiction with genus theory.
* **Norm character mod 4.** It is well defined and nontrivial, so `G/G² ≅ ℤ/2` and is detected by it.
* **The `(r, s)` construction.** `RS` and `RS̄` have classes `c₁` and `c₂` and the same squarefree norm. The generators are `≡ 1 mod 2`, which gives column parity `(1,0)` and primitivity.

### §6
* **Lemmas.** `kA′ = p + 4et²r²`. `(k, 2etp) = 1` from `p ∤ ebt`. `h` is a unit mod `k`.
* **Primitivity.** A primitive solution of (4) gives `X² − eZ² = −A′` with `Z` invertible mod `A′`. Also `gcd(A′, e) = 1`, because `kA′ ≡ p` mod any common prime.
* **Local points.** All cases of §6.1 check, including `ℓ | k` (where `8Dh` is a unit) and the 2-adic `Z = 2` case (where `e` is odd and `5 + 4e ≡ 1 (8)`).
* **Spinor-norm matching.** The binary complement has determinant `≡ p` modulo squares, so stabilizer spinor norms are `N(K^×)·□`. Multiplication by a split prime `q ≡ 3 (4)` with `(q/p) = −1` switches the local symbol at **both** `p` and `2`: `(q, −p)₂ = −1` since `q ≡ −p ≡ 3 (4)`. The subsequent `−1` switch at 2 (with `(−1,−p)_p = 1`) repairs 2 without touching `p` or the inert parities. Ordered as in the note (inert primes, then `p`, then 2), the corrections succeed. The residual condition at ∞ is absorbed by allowing either sheet. Every rational is a reduced norm of the indefinite even Clifford algebra (HSM). The right-multiplication by stabilizers and the enlargement of the place set to include denominators of `gv` are handled correctly.

### §7
* **Counting.** The main term `area/covol(Γ(ℓ))` comes from the constant eigenfunction. The radial transform is `O((1+R)e^{3R/4})` for `Re s ∈ [1/2, 3/4]`. I re-derived `φ_σ(u) ≍ e^{(σ−1)u}` for `σ > 1/2` by the `θ ~ e^{−u}` cutoff.
* **Spectral sum.** It is bounded by `sup|h|·‖ψ₁‖‖ψ₂‖` (Bessel), which also covers continuous spectrum in the isotropic case. The bump norms do not depend on the level.
* **Bad cosets.** At most `2/(ℓ(ℓ−1))` of them per prime. The total main fraction is `< 0.02·e^{4η}`, and the error is `O(T^{15/16})`.
* **Large-prime tail.** Per `r` there are `O(T^ε)` pairs `(X,Z)`, with `e` a nonsquare. For `ℓ ∈ (T^{1/64}, T^{2/3}]` the contribution is `O(T^{1−1/64} + T^{2/3})` values of `r`. Above `T^{2/3}`, the fixed-norm equation `(2Dr)² − Dmℓ² = −Dp` gives `O(T^{2/3} log T)` values.
* **Conclusion.** I found no gap. The heavy machinery is used only to obtain primitivity; it supplies no payment, as the note says.

### §8
* **Divisor test.** The test at `X = P+W`, `k = 4W−1`, uses `T = p²D` (I) or `pD` (II). Both residual denominators are integral, with `gcd(k, pX) = 1` because `p ∤ X`. The window bound gives `X < p`.
* **Rectangle.** `P = G(4Guvwz − uw − uz − vw)`.
* **Equivalences.** `u | P ⇔ u | Gw ⇔ M | W²` and `w | P ⇔ M | Z²`, with `X = kZ − M` at the window `P+W` (and symmetrically).
* **Type I side.** `ad = P+W`, `bn = P+Z` and `kj = 4dα+1` hold. `α | a²d ⇔ v | P`.
* **Return identities.** All checked: `j ≡ 3 (4)`, the ceilings `a = ⌈n/j⌉`, `s ≡ 1 (4)`, `k = 4bα − s` and `kℓ = ps + 4ab` (via `s = 4abj − 4ad − 4bn + p`). At `s = 1`, `M = L−P = ab` exactly. The character `(d/p) = (d/j) = −1` checks.
* **The `s = p` alternative.** It gives `(ad, bn, pdn)`, verified by fractions. The ceiling obstruction checks: `k, ℓ < 3p`; `kℓ > p²` forces one ceiling to be 1 and the other to be at most 3. Then `(−a/k) = −(a/p) = −1` for `a ≤ 3` at `p ≡ 1 (24)`.
* **Replays.**
  * 246241: prime, only `u = 8` divides `P`, `M = 128 | 176²`. It pays II at `X = P + 88 = 61648`, with the triple verified.
  * 33049: no Type I or II divisor at either window, using full divisor lists of `X²`.
  * 3361 (`d = 29`): `(n, j, a, b, α, β, s) = (1130, 39, 29, 1, 1, 10, 1)`.

### §§9–10
* **Hand checks.** Unnormalization; the two reflections, with `HH′ = (k+1)B` and `(A+p)F`; payment iff `h² | e`; and (10), via `h ≤ 2em·min(b,f)` and concavity of `C/h` with equal endpoint values `2Rr/m`. Criterion (11): `C ≡ −1 (4e)` forces `h₀² ≡ 1 (4e)` and `h₀ < 2e−1`, so `h₀ = 1` for an odd prime `e`.
* **Randomized replay (`pell.py`).** I took all primitive labels with `p ≡ 1 (4) < 400`, `1 ≤ e ≤ 5`, `2 ≤ m ≤ 5` and `h ≤ 24`, 587 labels in all. For each I ran 12 reflections in each direction. All of the following hold: (8) constant on each parity, `CC*g² = Δ` (9), and `g·h₀·h*₀ = min(k+1, A+p)`.
* **§10 rows.**
  * 3361: `C = 50444`, `C* = 1159`, `g = 1`, minima 4 and 1. `C*` satisfies (11), and the walk pays at `(841, 8410p, 290p)`.
  * 1129: `C = 503`, `C* = 308`, `g = 3`, minima 5 and 4, and nothing pays.

### §11
* **Order and cone.** `λ² − Tλ + 1 = 0` and `0 < ω₋ < 1`; `4em−1 < ω₊ < 4em` follows from `e(m−1) > 1/4`. Cone membership is `b/h ∈ (1/ω₊, 1/ω₋)`, and `1/ω₊ + 1/ω₋ = m`.
* **Factorization ⇔ label identity.** Checked.
* **Involution.** `−λ·conj` sends `h − bω` to `h − fω`.
* **Norm bounds.** The minimum atom norms are `4e(m−1)−1` and `8em−4e−4`. Superadditivity of `√|N|` holds on the cone.
* **Nonbasic branch.** `g | m`. The constant coefficient forces `i = 1` (constants of `λⁿ(1+pλ)` are `≤ 1`; for `i ≥ 2`, the λ-coefficient is `≤ −T−p`). This gives (14), `u+v = LQ` and `guv = p+Q`. The parity argument for halving when `4 ∤ g` checks, as does the converse with `a = v+L`. The 3361 example `(e, m, g, a, b) = (2, 10, 5, 70, 12)` reproduces `(850, 170p, 25p)`.
* **Atom replay (`atoms.py`).** For `1 ≤ e ≤ 4`, `2 ≤ m ≤ 6`, `h ≤ 60`: 143 444 cone elements. A brute-force additive-atom test agrees exactly with list (13) after λ-reduction: 0 mismatches.

### §12
* **Criterion.** `gcd(C, h) = d`, and the quotient is integral iff `D | pm`. Primality gives `D = pL`. Under the minimal translate, (15) holds. Even `D` forces `d` and `V` even, so `q` and `r` are odd and `A = 1` under the cutoff.
* **Payment and converse.** Any `A | J` pays via `(J/A, Vr²/2, dq²/2, L/2)`. The odd-gap variant checks. The converse `γ = 2B − ω` gives `D = 2pF < 4em < 6R/m`.
* **Price on the even branch.** `x ≤ 2p/3`, `(e/p) = (R/p) = −1`, and the residual denominators `pJF·aq/r`, `pJF·cr/q` are integral iff `A | J`.
* **Replays (`desc.py`).** Every primitive mixed divisor with `p ≡ 1 (4) < 200`, `e ≤ 7`, `m ≤ 8` in either gap was reduced to its minimal translate. All 96 instances give the stated paid label and a valid triple. The `p = 53` stress example checks.

### §14 (doubled-valuation descent), re-derived from scratch
Hypotheses: positive `x, u, v`; `gcd(u,v) = 1`; `0 < k = 4x−p` with `k | u+v`; `uv | x²`.

1. **Valuations.** At `ℓ | u`, with `s = v_ℓ(u) ≤ 2t`, `t = v_ℓ(x)`:
   * `v_ℓ(q) = max(0, s−t) ≤ t`, so `ρ = qr | x` and `H` is an integer;
   * `q² | u`;
   * `v_ℓ(H) = v_ℓ(a)` whenever `ℓ | q`, so `gcd(J, qr) = 1`;
   * `aq | u` and `cr | v` give `gcd(aq, cr) = 1`.
2. **Identity (16).** `pF = 4acJFqr − aq² − cr²` follows from `kF = u+v` and `x = acJqr`.
3. **Reflections.** `q ↦ 4cJFr − q` is the other root of a quadratic in `q` with positive root product `(cr² + pF)/a`, so it stays positive. It preserves `gcd(q′, cr) = gcd(q′, J) = 1`. The new launch `(Hq′r, aq′², cr²)` again satisfies all hypotheses with the same `(a, c, J, F, H)`. The symmetric statement holds for `r`.
4. **Stop.** If neither reflection decreases, then `1/(2aJF) ≤ q/r ≤ 2cJF`. By convexity, `p/(Hqr) ≥ 2 − 1/(2HJF²)`. If `qr ≥ 2`, this gives `4H ≤ p + 1/(JF²) ≤ p+1`. But `H > p/4` and `p ≡ 1 (4)` give `4H ≥ p+3`. So `qr = 1`.
5. **Output.** By (16) at `q = r = 1`, `(H, pJFa, pJFc)` is a solution of `4/p`. The invariants are those of the original launch, so no reflection needs to be executed.
6. **Necessity and converse.** Necessity within the orbit holds. A paid label gives a launch with `ρ = 1`.
7. **Rational form (17).** It needs `p ∤ x` to get `k | u+v`, and `gcd(x, y, z) = H` by valuation. The `p = 17` boundary example checks: `(4·306 − 17)/306² = 1/81 + 1/1836` with gcd 9, while the divisors `3^i 17^j` of `153²` reduce mod 19 to `{1,3,4,5,8,9,12,13,17}`, missing `−1`.

Randomized replay (`desc.py`): every launch with `p ≡ 1 (4) < 260` and `p/4 < x < 3p`. There are 1 174 launches. For all of them the integrality and (16) hold. All 278 with `H > p/4` produce a valid triple `(H, pJFa, pJFc)`. The 3361 and 97 examples give `(ρ, H) = (99, 850)` and `(3, 10)`, as stated.

Boundary test (`p3.py`), my own. For odd `n ≡ 3 (4)` the explicit triple can fail, e.g. `n = 7`, `(x, u, v) = (4, 1, 8)`, `H = 2`: `(2, 7, 14)` sums to `5/7`. Then necessarily `4H = n+1` (all 98 failures for odd `n < 200` have `4H = n+1`), and `(H, 2nH, 2nH)` is a solution. The theorem's hypothesis `p ≡ 1 (4)` is therefore needed for the displayed formula and is stated in the note. See F-R1.

### §13 and the §14 growth remark
These are CONDITIONAL. The input as quoted matches `notes/z112/DRIFT.md` §9 (13): the constant `(5−√10)/9`, `an² + b₀ = cW²` with `log|ab₀c| = o(log n)`, any nonzero `b₀`.
* **§13 identities.** `Rh² − C = e(f−b)²` and `4eRb² − C = (h − 2emb)²` (and likewise for `f`) were checked symbolically.
* **§14 remark.** It needs `log p = o(log x)` and uses `H ≤ x_stop ≤ 2p/3` and `F ≤ x_stop² + 1`, both of which follow from the stopping inequality without `H > p/4`. It draws no payment conclusion, correctly.

## Comparison with the same-model Astra report
I agree with every verdict in `REVIEW_RAW.md`. My replays do not overlap with its replays in method:
* 587 random Pell walks versus its 5 316-label box;
* a brute-force atom test with a different implementation;
* the §12 minimal-translate replay;
* the §14 random launches;
* the explicit `n ≡ 3 (4)` boundary test.

The Astra report correctly marks its own stress cases (3361 trap, 33049, 1129, 53) as reviewer-originated.

## Optional editorial points (non-blocking)
* **F-R1 (§14).** Add one line saying that the explicit triple uses `p ≡ 1 (4)`. For `n ≡ 3 (4)` the stop can occur at `4H = n+1` (example above), where `(H, 2nH, 2nH)` is the solution instead. The theorem's statement already assumes `p ≡ 1 (4)`, so this is clarification only.
* **F-R2 (§1).** The Kronecker step `(−bt/k) = (−bt/−p)` is correct but relies on the sign-extended periodicity of the Kronecker symbol. The direct Jacobi derivation above is shorter and avoids that convention.
* **F-R3 (§11).** Hypothesis 2 is stated before "nonbasic" is defined. Suggested wording: "if either atom is basic, payment follows; the nonbasic case is (14)".
* **F-R4 (§7).** Mention explicitly that the Bessel-inequality bound covers the continuous spectrum when `F` is isotropic over ℚ.

## Consistency of master-file quotes
* **`WAVES.md` z112 `+`3.** "PROVED (§§1–7, rel. stated ray-class, spin and spectral inputs): all p-unit Type II root labels at primes `p≡1 (4)` are connected … allowing unrestricted intermediates. PROVED (elementary, §§8–12,14) … Type II solution at first denominator `H` … if `H>p/4`." This matches the note.
  * The descent clause does not restate `p ≡ 1 (4)`; it inherits it from the sentence before. As a statement about solutions *at H* it is in fact true for every odd prime, by the boundary analysis above.
  * No correction is needed. At the next export, the director may optionally write "(at `p≡1 (4)`)" in the descent clause.
* **`WAVES.md` z112 `−`1.** "Connectivity gives no existence argument, and growth along an orbit need not improve the minimum (RAW §§10,13–14)." This matches.
* **`FRONTIER.md`.** RAW is wave-only, consistent with Triage NULL.
* **`STATUS.md`.** RAW is not quoted there, which is consistent.

No downgrade or correction is needed, and no `ISSUE` was filed. The "cross-lab review owed" tag for RAW can be discharged at the next export by citing this file.
