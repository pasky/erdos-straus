# REVIEW_ORBIT_OPUS — z108 specialist hostile audit of the two orbit (spectral-majorant) estimates

Reviewer: Claude Opus (cross-lab w.r.t. GPT/Astra authors), internal only. ES remains open; nothing here is a claim about ES.
Commits audited: `1f643312b:notes/z108/ADD.md` §6 Thm B(ii) (focus §6.3, (6.4)–(6.5)); `ac7cf598f:notes/z108/STANDARD.md` §§6–11 (focus §9 moving-center/local-shear variant of `notes/z104/COMPLEMENT.md` §14.1, and the log-saving bookkeeping §§7,10).
Replay: `ulimit -v 2000000; timeout 600 uv run --offline --no-project python data/z108/xreview/REVIEW_ORBIT_OPUS_local.py` (stdlib, brute force over SL₂(𝔽_ℓ), ℓ≤13, and SL₂(ℤ/m), m=4,8,12; independent of author scripts). All asserts pass.

## Verdicts

| claim | verdict |
|---|---|
| ADD (6.5) moving-center orbit majorant, error `X^{.85+o(1)}` | **ACCEPT** |
| ADD §6.3 large-f sieve (local densities, `1/(dB)`, r>y, final `X L^{-9/5+o(1)}`) | **ACCEPT** |
| ADD §6.3 small-f range (`ρ(f)≤Σχ`, `Σρ(f)/f≪L log 2d`) | **ACCEPT** |
| ADD Thm B(ii) total `X L^{-6/5+o(1)}` | **ACCEPT** for the audited orbit part; dominant term is §6.2 (6.2), checked (see coverage) |
| STANDARD §9 large-j: T-rescaled center, error `X^{3/4+2η+o(1)}` | **ACCEPT** |
| STANDARD §9 level-4s local shear (proportion ≤1/(4s), nonprimitive F₀ allowed) | **ACCEPT** (verified exhaustively at m=4,8,12) |
| STANDARD §9 local means at ℓ∤2sD, small-j branch, reduced-form count `√D L^{o(1)}` | **ACCEPT** |
| STANDARD part 1 saving δ (γ=0: .08607…), part 2 bookkeeping (β=3/2, γ=.05 ⇒ δ≈.058>.05) | **ACCEPT** (arithmetic rechecked); part 2/3 depend on unverified z80 input (below) |

No MUST fix. No issue found that changes a stated exponent, label or scope.

## What was checked (load-bearing steps)

**ADD §6.3.** From ET Type I (`x=acd, ce=a+b, 4abd=pe+1`) I re-derived `fe=4a²d+1` with `f=4x−p`; hence `H=[f,2ad;2ad,de]`, det d, positive definite. Scaled trace with `λ=X/(cU)`: `λf≤2X/c`, `de/λ≤16X/c` (uses `a≤2X/(cd)`), so `V_F≪X/(c√d)`. Spectral error: `(1+r)e^{3r/4}≪X^{3/4}log X` (Selberg 3/16, spherical bound as in z104 §14.1), L² norm at `R⁻¹i` is `d^{O(1)}=X^{o(1)}`, at `λi` the level-one overlap count is `O(1+λ+1/λ)` (only `±[1 n;0 1]`, `|n|≪λ`, for λ large); `λ≤2X^{.2}/c`, `1/λ≪c`, so `X^{.85+o(1)}` is right. Coset translates: overlap count invariant under conjugation by integral g₀ — correct. Smoothing majorizes by the triangle inequality; Bonferroni with weights in [0,1] times a nonnegative majorant is a valid pointwise upper bound.
Local conditions (brute-forced): at ℓ∤6A the three exclusions `a,4cda−f,3cda−f+1` each have between ℓ−1 and 2ℓ matrices, pairwise intersections ≤1 ⇒ deletion `3/ℓ−O(1/ℓ²)`; at ℓ|d (rank-one F) proportion exactly `1/(ℓ+1)`; at ℓ|B proportion `(ℓ−1)/(ℓ(ℓ+χ))≤1/ℓ`. Orbit map `g↦gᵀFg` uniform onto det-d symmetric matrices for ℓ∤2d (checked). Identity `f | 4(r−1)²+9c²d` checked symbolically and on 2000 random instances; with `f≥X^{.8}/2` it forces `r>y`. Main term `√d log(2d)·X/(c√d)·1/(dB)·L^{-3}`=`X log(2d)L^{-3}/A`, ×O(L) dyads, `log 2d≪L^{1/5}` ⇒ `X L^{-9/5}`. Small-f: f odd, coprime to dB (from `fe−4a²d=1`); `ρ(f)≤Σ_{j|f}χ(j)` prime-power check correct; forms in q pairwise nonproportional (`f≢1,4`).

**STANDARD §9.** `(4)`: from `j|4Fu²R²+1`, `p≡4FuVR (mod j)` ⇒ `j|p²+4FV²` — verified. `H=[j,p;p,(p²+D)/j]`, det D; `T=diag(√(X/K),√(K/X))` gives scaled trace ≪X; `Ti=(X/K)i`, `X/K≤X^η`, so overlap `O(1+X^η)` (the note's `O(X^{4η})` is cruder but valid). Shear: right multiplication by `[1 n;0 1]` acts freely on classes, fixes A', shifts B' by nA' — gives exactly ≤1/(4s) with A' a unit; `gcd(j,4s)=1` holds since `p=4sR−j>4s` prime. Local counts at ℓ∤2sD (brute-forced): orbit size `ℓ(ℓ+χ)`, `B'=0` and `A'+B'=0` disjoint of size ℓ−1, norm set `(1+χ)(2ℓ−1)`, overlap ≤2 ⇒ mean `1−[2+2(1−t)(1+χ)]/ℓ+O(ℓ^{-2})`. Note the doubled norm density `2(1+χ)/ℓ` on the orbit (vs `(1+χ)/ℓ` for p alone) is exactly the z104 imbalance; per band `(X/s)L^{-2-2(1-t)}`, ×O(L) bands = (5). Small-j: `t^{ω₀(j)}` and the norm weight at ℓ∤j partition Z without double counting; Euler sum `≤L^{t+o(1)}` (primes in (Y,X] cost `exp(2 log λ)`); shortened sieve level `Y_W` loses only `L^{o(1)}` and dropping t-weights between `Y_W` and Y is an upper bound. Reduced-form count: root bound `2^{ω(a)}√gcd(a,D)` for `b²≡−D` checked by hand at prime powers; sum `√D τ(D)log D`. Branch completeness: all placements of R in FUV of (2) land in fixed-j, linear (3) or quadratic (4); the needed direction of (2) is just the ET dictionary (rederived above). Exponents: `I(1/log2)=J(1/log2)=.0861`, `I(2)=2log2−1`, `J(2)=0`, `I(1.5)−.05=.058`, `J(1.5)=.069`.

## Compatibility with z104 §14.1
Both notes replace z104's right center i by a moving center (λi, resp. (X/K)i) and pay only through the L² norm of the periodized bump; z104's operator-norm bound and constant-projection formula are used unchanged and are center-independent. ADD additionally uses determinant `d=exp(O(L^{1/5}))`, outside z104's stated "Q polylogarithmic" range; the z104 argument only uses `Q^{O(1)}` there, so this is fine — **optional:** ADD should say explicitly that it extends z104 §14.1 beyond polylogarithmic determinant (as STANDARD §9 item 1 does for nonsquarefree D).

## Optional precision items (not MUST)
1. STANDARD §9 item 2: the overlap at Ti is `O(1+X/K)≤O(X^η)`; `O(X^{4η})` is needlessly lossy (harmless).
2. ADD §6.3: "Each condition also costs O(ℓ)…at most two off-diagonal entries" — at f=0 the last entry is free, so up to 2ℓ; still O(ℓ). Wording only.
3. ADD Thm B label: add "Selberg 3/16" by name (it enters via z104 §14.1).

## Not covered / unverified dependencies
* ET dictionary itself (`notes/z78/WILD_ES.md` §6), z84 `GEOM_LATTICE` converse direction (not needed for upper bounds).
* `notes/z80/EXTREME.md` §1 sparse-set transfer (load-bearing for STANDARD parts 2–3 tail `s>L^A`) — not audited.
* ADD §6.1 (6.1) and §6.2: (6.2) geometric-mean/τ argument checked (blocks ≤9, `m(m+1)(2m+1)/6≥m^{9/4}`, root counts); "product linear in q" common-root case analysis only skimmed.
* STANDARD §8 (linear branches) read, not line-by-line verified; §10 part 3 composite-R weight read only.
* No priority check; Selberg 3/16 / spectral theorem / SW / BT taken as standard. Nothing else in either note reviewed.
