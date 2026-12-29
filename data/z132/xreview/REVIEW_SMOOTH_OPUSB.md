# Hostile review B (Opus) — z132 SMOOTH at `54da75e07`

Reviewed: `git show 54da75e07:notes/z132/SMOOTH.md` (170 lines, §§0–4; the only file in `471e59584..54da75e07`, so there are no
scripts or data). Inputs read at `471e59584`: SIDESTEP (all), INTERSECT §0, §1 head and §6 (statement (9) and the (FR) corollary),
MANY §§3–5, MESH §§1–5.

## Verdict

* **§§2–4, the content at this pin: ACCEPT-WITH-FIXES**, as a lemma PROVED relative to the inputs listed in the note. I found no
  mathematical error in the forward supply (7)–(8), the exponent bookkeeping (3)–(5), the launch or §3's image-size step.
* **The §0/§1 "Conditional theorem" (any fixed number of drops from (Q)): HOLD.** Its proof (§§5–8: the backward multiplicity,
  the use of (Q), the tilt and the invariant (2) at i) is **absent** at `54da75e07`. §1 even points to a missing §8. As written,
  §0 states a result the file does not prove.
* No CLAIMED proof of ES. No major flaw found in the present text. Triage NULL agrees with the note. STATUS delta: none.

## 1. What I checked, line by line

**(a) Exponent bookkeeping in §2, (3)–(5) and (4).**
* `a=1+δ_i+O(w^{−.9})`, so `𝒟(a)∼δ_i²/2` and `B_i∼w^{α_i}/2`.
* `log S=λJ−σ_i−log D_i=λw(1+o(1))`, so `S=L^{λ+o(1)}<L`.
* `log D_{i−1}≈2d_{i−1}log w=o(w)`, so `D≤L^{.01}` and `g|D` satisfies `g≤L`. I first suspected that `g` could exceed `L`. It cannot.
* Every line of (4) holds asymptotically for fixed r. The margins are tiny powers:
  * `log D₁/(wδ₂)≍w^{−.0015}/log w`;
  * `σ_i/w^{α_i}=w^{−.005/2^{i−1}}`;
  * `w^{α_i}/d_{i−1}≤w^{−.001}(log w)^{2r}`.

  The result is therefore numerically vacuous (for example `w^{.0015}≥2` needs `w≥2^{667}`). That is consistent with "no effective onset", but it is worth saying in §0.
* (5): the bottom of the last 𝓜 block is `≥exp(L/exp(w^.98+w^.9))`. Hence `m=uP` lies in SIDESTEP §7's range, which is inside the M-window of INTERSECT (9) and SIDESTEP §5.

**(b) Launch (§2).** From MESH (2)–(3), a profile carrying ν-mass `≥e^{−O(w^.98)}` has `I−Δ≪w^{−.02}`. MESH §5's Cauchy step then gives
`I≤I₀+O(w^{−.01})=I₀+O(δ₁)`, and the count is `≥ν/max W≥(X/D₁)e^{−wI−O(w^.98)}`. This is (2) at i=1 with `α₁=.98`. B=D₁ is within
MESH's `B≤L^.01`.

**(c) §4 means (9).** I recomputed the Poisson/Stirling exponents per block:
* `(hw/2)^j/j!` gives `−λj+hw(a−a log a)`; adding the no-hit factor `−w` gives `m_g=exp(−λJ−B_i−ηw+…)`, which matches (9);
* `hw/4` gives `m_{gg′}` with `−2λJ`;
* the product twist `(gg′/·)` is nonprincipal because distinct squarefree `g,g′` have `gg′` nonsquare.

Then `Sm=2^{d}E^{−1}e^{−B_i−σ_i+O(w^.98)}` is correct, because `2^J e^{−λJ}=1`.

**(d) Positivity implication.** `g|b` is odd and `n≡3 (4)`, so `(g/n)=1`. Since `p≡1 (8)` in all six classes,
`(−pg/n)=−(n/p)`, and k splits by multiplicativity. Replayed (§3 below). `(E,n)=1` follows from `I_s`, because E's primes are `≤2w²<S`.

**(e) Variances and Chebyshev.**
* The diagonal over `g≠g′` is `πS4^de^{−2λJ−B}`, which is `2^{d−J}` times `πSm`. It is negligible since `d=o(w)`.
* The distinct-s avoidance ratio is `∏(1−1/(r−1)²)=1+O(1/S)`, so the off-diagonal is `≪πSm·m`.
* The failure mass is `≤πw^{O(1)}/(Sm)≤πe^{−λd_{i−1}(1−o(1))}`, which is below (7) because `d_{i−1}≫σ_i` (margin `w^{.001}/(log w)^{2r}`).
* The `O(L^{−40})` term fits because `I<1`.

**(f) The use of (10), i.e. INTERSECT (9) via SIDESTEP §§6–7.** I compared each change against SIDESTEP §7:
* Register: the classes of `b²+4pf` are two marks in t-coordinates. They avoid `t≡0` (`1+64pfs²`) and `t≡s−u` (`1+64pfu²`); I checked both congruences by hand. This is within INTERSECT's "≤3 marks avoiding 0,−ν".
* Modulus: `mk≡−u mod 4suD` forces both `u|m` and `D|b`. It is `≤L³≤L^{10}`, which is SIDESTEP (4)'s `d₀′` range, and k is a unit there.
* Fixed `g,g′`: the split tests become deterministic functions of `m` (s side) and of `W`/`h′` (u side), which is simpler than SIDESTEP's c-dependent indices.
* β: both choices are exactly SIDESTEP §5's, with `Z=Z₀`.
* Lengths: `x≍X_{i−1}su∈[p^.049,p^.051]` and `|ν|≤S≤L`.
* Summation: `S²4^{d}=L^{2+o(1)}` pairs at `L^{−100}` each is far below the needed `πSm`, since `π≥L^{−.4}` and `Sm≥1`. The normalization change `x/(X_{i−1}/D)≪L²D` fits SIDESTEP's `L^{30}` budget.

No new determinant or uniformity input is smuggled in, **provided Φ is a function of the 𝓜-record C alone** (see fix R2).

**(g) Spacing (MANY §5 with local slack `d:=⌊3σ_i⌋`).**
* Required initial successes are `≈(J−d/6)(1+.72ξ)≤J−.159d<J−d/8`.
* The first-stage failure bound is `δ/ξ=33w^{.9}/σ≤33w^{−.0825}≤w^{−.04}`.
* `binom(J,d/20)w^{−.04d/20}=exp(−Ω(σ log w))`, using `log(J/l)≤.0175 log w+O(1)`.
* The scaled shifts `2z_rE^{−1}(n/r)^{−1}` are uniform nonzero digits.
* The available arc is `X_i/(En)≥2^{−J}e^{σ_i}/32`, which exceeds the arc `2^{−J}e^{σ_i/2}` used and also MANY's `2^{−J+σ_i/2}`.
* The Markov ratio is `πe^{O(σ)−Ω(σ log w)}`, inside (7).

All correct.

**(h) Exact conditioning.** (7) bounds exceptions among **all** `b` of profile t with `D|b`, not among reached `b`. (2) gives at
least `e^{−O(w^{α_{i−1}})}` relative density of reached `b`, against an exception rate of `e^{−c₀σ_i}`, and
`w^{α_{i−1}}=o(σ_i)`. So the supply holds at all but a negligible share of reached `b`, with no assumption that reachedness is
independent of label behaviour. This is sound.

**(i) §3 (AP refinement).**
* Image size: if `rank_{F_ℓ}A≥k` for every `ℓ|φ(D)`, then each primary factor `ℤ/ℓ^e` has an image of size `≥ℓ^{ek}` (unit k-minor), so `|im|≥φ(D)^k`. I checked this by brute force (§3).
* Kernel-fraction times Brun–Titchmarsh per class: correct.
* The partial-summation bound `∑d_v(e_v−h)≤kΔ` holds since `Δ≥0` (empty prefix).
* The final `max(1,·)^k≤max(1,·)^n` step and Markov at `e^{Cw^{.9}}` (`nw^{.9}=w`): fine.
* Pivot confinement uses a real nonsingular k-minor, which a minor that is nonzero mod `l₀` gives. Correct.

## 2. Required fixes

* **R1 (§0 Result/Label/Scope, §1 "Conditional theorem", §1 "discussed in §8").** Add a checkpoint banner. At this pin only §§1–4
  exist, and the theorem, (1) beyond the forward supply, the "distinct values" count and every use of (Q) are **unproved here**.
  Either relabel the theorem as announced/pending, or keep §0's Result limited to §3 and §4 until §§5–8 land. Cross-review owed.
* **R2 (§2 "Band hits are always counted separately", §4 Φ).** State explicitly that Φ, the incoming profile test, depends only on
  the hits of `F_f(b)` at 𝓜-primes. It must not depend on band hits of F, on b's own hits or on reachedness. Otherwise it cannot be
  put into `α_m(C)` of INTERSECT (9), because the bands carry `a,b` there. If later sections need band counts of F, they need a
  separate argument.
* **R3 (§4 (10) paragraph).** Write out the summation: `S²·4^{d_{i−1}}=L^{2+o(1)}` index pairs, the normalization
  `x/(X_{i−1}/D)≪L²D`, and the fact that the class `mk≡−u mod 4suD` encodes both `u|m` and `D|b`.
* **R4 (§4 spacing).**
  * Say that MANY's slack symbol is set to `⌊3σ_i⌋` throughout, including in "tolerance d/(100w)"; the text clashes with `d_{i−1}`.
  * State the arc margin `X_i/(En)≥2^{−J}e^{σ_i}/32`.
  * In the last display, `X` should be `X_i`.
* **R5 (notation).** These symbols carry several meanings and should be renamed:
  * `k`: the level, `n/P` and a rank (§3);
  * the giant prime: `q` in the §4 claim but `k` in the proof;
  * `m`: `m_g`, `m=uP` and `m=∑m_g`;
  * `a`: the quota ratio, the residue in (Q) and the band product;
  * `d`: the gcd, `d_i`, MANY's slack and the dimensions `d_v`.
* **R6 (§0 Label).** Mark "§3 PROVED relative to …" as internal and unreviewed. Add the numeric-vacuity remark from (a).

## 3. Suggestions (non-blocking)

* Take `D_i` pairwise coprime, or remark why shared bank primes between `b` and `c` are harmless. MESH handles common primes of
  H and b, but §3's unit-class constraint and the next step's `g′|E` with `E|c` deserve one sentence.
* **(Q) strength.** For `M` larger than about `L^{19000}` the trivial rounding bound `∑_qρ_g(q)` exceeds the target
  `XL^{−1000}/(Mφ(K))`. (Q) then demands cancellation in root-location indicators where each q's expected count is `o(1)`. That
  means equidistribution of the roots of `x²≡−4pg` at scale `1/M`, with discriminant about `q^{20}`, which is far beyond Duke-type
  CM-point results high in the cusp. (Q) looks plausible but very strong. If §§5–8 allow it, restrict `M,K` to `L^{O(1)}`, or say
  why the full `Z` range is needed. I did not look for a falsifier of (Q); it is not used in §§1–4.

## 4. Replays

Scratch directory from `mktemp -d`; one process, `ulimit -v 2000000`, `timeout 90`, uv with sympy. Results:
* the identity `H_a(z)−1=𝒟(z)−𝒟(a)−𝒟(z−a)` at 10⁴ random points: max error `1.8e−15`;
* `(−pg/n)=−(n/p)` for `p≡1 (8)` prime, odd squarefree `g|b`, `n=4bs−1`: 20000 random cases, 0 failures;
* the §3 image-size lemma `|im|≥φ(D)^{min_ℓ rank_ℓ A}` for `D∈{15,21,35,39,45}`, 125 random binary matrices with `n≤4` rows and `≤3` columns, exhaustive over `((ℤ/D)^×)^c`: 0 failures.

Everything else was done by hand: the exponent comparisons in (a), (e) and (g), the register-avoidance congruences and the arc margin.

## 5. Not checked

* The proofs of INTERSECT §§2–5 and §§7–10, SIDESTEP §5 (4) beyond reading its statement and §7, MANY's transfer and subset
  inversion beyond structure, MESH §4's pivot/n! accounting beyond reading, and the absent §§5–8.
* Hughes's internals, WIDE, CORREL and REGISTER.
* The plausibility of (Q), beyond the heuristic remark above.
* Any computation at asymptotic scale; none is possible.
