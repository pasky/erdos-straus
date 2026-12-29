# Hostile review D (Opus) — z131 REGISTER at `9954448e2`

Reviewed object: `git show 9954448e2:notes/z131/REGISTER.md`, mainly the new §5 (the `bb6b9af85..9954448e2` diff
touches only this note: +63 lines, §5–§5.3; no scripts or data). Context read: INTERSECT `23d29bcd8` §§1–5, WIDE
`a772426e7` §2, SIDESTEP `4a6e06976` §4, Hughes `h.txt` pp. 30–36 (Cauchy square, (8.1)–(8.12), Lemmas 31, 32) and
Lemma 35. Independent: I did not read the other REGISTER reviews before writing this.

**Verdict: ACCEPT-WITH-FIXES.** No CLAIMED proof, and no major flaw. §5's comparison (3) holds at the level of detail
given. The fixes are about form and scope, plus a few clarifications. **Triage: NULL** (a partial transfer input), as
proposed. STATUS delta: none.

## 1. What §5 claims, restated

Use INTERSECT's parameters, but with a short `M`: `H₀ = L e^{−w^.94}`, `log M ∈ [H₀/2, 4H₀]`, and β rough to
`exp((log x)^.95)`. α and β are arbitrary 1-bounded. `F` is a bounded function of `a`, of the small-prime observations
(including the new `r|m` mark) and of `W(h) = {q ∈ 𝒬 : q|h}`, where `𝒬 ⊂ (e^{H₀}, e^{2H₀}]`. Then the Cauchy
square with `F` inside equals its average over an independent Bernoulli(1/q) list, frozen and common to both copies, up
to `xY L^{−1000}`. This is a **comparison** of squares. It is not a smallness statement, and it needs no twist and no
major arcs. The note says all of this in §5's opening paragraph, and correctly.

## 2. Line-by-line checks of the main deductions

**§5.2 root parametrisation.** Correct.
* Freezing the coprime first row `(u,c)` of `g = (u c; v d)` and putting `v = v₀ + nu`, with `v₀ ≡ −c⁻¹ (mod u)` in
  `[0,u)`, is a bijection onto coprime roots `(u,v)`.
* `(gEz)₁ = U_z` depends only on the first row, and `(gEz)₂ = V_z + nU_z`.
* Band-line conditions `ℓ_p(g) = ker(u, −νc)`, lists dividing `P₁`, and goodness at `ρ_j(c/u)` all depend only on
  `(u,c)`. The position constraints in `n` are an intersection of intervals.

**h-divisibility on an edge.** `q|h ⟺ q|(mk+ν) ⟺ U_z(V_{z′}+nU_{z′}) + Dbν ≡ 0`. With the reversed form
`U_{z′}(V_z+nU_z) + Daν ≡ 0`, a zero upper coordinate excludes a hit, because `q > Dabν`. The root is (4), and
`λ_z − λ_{z′} = Dν(b−a)/(U_zU_{z′})` follows from `det(P,Q) = Dν(a−b)`. (4) is invariant under reversal of the edge
(`a↔b`, `z↔z′`), so it is a function of the unordered edge. I hand-derived and **replayed** all of this:
* exact rationals, 636 random edges (`u ~ 10⁶–10⁷`, `ν ∈ {±1, 2, −3, 5}`);
* checked (4), the reversed-form root, the λ-difference identity, `u²(λ_z−λ_{e₁}) = 1/(y − z₁/(νz₂))`, and
  `u²(n_e+λ_{e₁}) = (a/(b−a))f_{z′} − (b/(b−a))f_z`;
* 0 failures.

**Injectivity of root functions ("near-equal roots").** Correct.
* The residues are exactly `a/(b−a)` and `−b/(b−a)`. Both are nonzero, and they sum to `−1`.
* Poles `ζ_z = z₁/(νz₂)` identify primitive `z` up to sign, and the sign is fixed by `τ(z) > 0` at the actual `y`. The
  coprime `a,b` come from the residue ratio, `D = −det(z,z′)/(a−b)`, and the lists come by unique factorisation. The
  role-swapped coincidence `a/(b−a) = −b′/(b′−a′)` forces `aa′ = bb′`, hence the reversal. So different unordered
  edges have different rational functions.
* Rational root theorem: the cleared numerator has degree ≤ 3 and integer coefficients of log size
  `O(log(LRd₀Y)) = o(H₀)`. `y = c/u` is reduced and `u ≥ d₀YM ≥ e^{H₀/2}`, so `y` cannot be a root.
* **Replay:** I enumerated all edges with `|z_i| ≤ 8`, `ν = 2`, `2 ≤ a,b ≤ 11` coprime and `D > 0` integral.
  * At `u = 10⁹+7` there were 101 424 oriented edges and exactly 50 712 distinct values: every reversal pair coincides,
    and there were **0 collisions** between distinct unordered edges.
  * Control at `u = 97`: 2 074 collisions. So the lower bound on `u` is doing real work.
* Only exact coincidences mod q matter for the coupling. Near-equal but distinct roots are therefore harmless: a
  difference with numerator of log size `O(L)` has `O(L/H₀)` prime factors in 𝒬. The note says `O(L)`, which is
  wasteful but valid.

**Independent W per unordered edge.** Justified.
* At a nonexceptional q, under a uniform n-digit, the ≤ 2R distinct edges hit disjoint classes of mass `1/q` each. The
  TV distance to independent Bernoulli(1/q) is `O(R²/q²)`.
* Exceptional q (dividing some cross-difference numerator or some `U_z`) number `O(R²L)` per path, at a cost of
  `O(R/q)` each. The total is `O(R³L e^{−H₀})`.
* On a revisit the arithmetic h is identical, which matches the model's shared `W_e`. Two different edges whose `h`
  values coincide at a particular `n` only create coincidences at exceptional q, so they are covered.
* The assignment `e ↦ W_e` depends only on the path, not on the root, because `z ↦ gEz` is injective. This is what
  the later termwise small transfer needs.

**§5.1 model moment.**
* `C_e` is centred in `W_e` pointwise in the small data, so the constants-to-constants block vanishes.
* Each step changes at most one edge factor, so words of length R from the vacuum have ≤ R active lists.
* Block Schur: when `e` is required active, there are ≤ R eligible edges, each fixing its neighbour, at weight
  `≪ 2^K/Y`; the opposite direction is `O(1)` by (4.2), (7.2). This gives a norm `≪ (R2^K/Y)^{1/2}`, far below any
  `L^{−A}`. The dirty sectors have absolute bounds, with blocks of norm ≤ 1.
* I checked that this survives Lemma 25's register lift. The clean block is a list-weighted sum of
  `K_e ⊗ M_{C_e}`, so the vanishing holds termwise, and "≤ R eligible edges" counts the edges of the active set that
  meet the input position. This is sound, but it is only implicit in the text (fix 4).

**§5.3 transfer.**
* Step 1 sets aside the small primes dividing some `U_z`, with log `O(RH₀)`.
* Erased-subset truncation at `B′ = R³` over all other primes, small and large: the hit mass is `O(R(w+1))`, so
  `E binom(N,B′) ≤ (O(Rw))^{B′}/B′!` and the majorant is `≤ e^{−R³}`.
* The CRT modulus has log `≤ 2B′H₀ + O(RH₀) = o(L)`, using `R³e^{−w^.94} = o(1)`. The rounding is `e^{o(L)}` per first
  row; summed over `O(A²)` rows and normalised by `AN′`, it is `e^{−Ω(L)}`, since `log N′ ≥ .049L − 4H₀`.
* Then the large lists are replaced (§5.2 TV), the averaging over small digits is undone by the same CRT, and the
  full-matrix INTERSECT §5 transfer runs at fixed `W_e`.
  * The small primes' log costs `B′L e^{−w^.98} = o(H₀)` fit Lemma 35 at `min(A,B) = A ≥ e^{H₀/2}`.
  * Cube side `e^{−H₀/2000}` gives `≪ e^{−H₀/3000}`.
  * The model `r|m` probability is `1/(r+1)`.
* All errors beat `L^{−8000R}·e^{o(R²)}`. I re-derived the `o(R²)` path-cost display: `K(J+1)e^{w^.75}` and
  `log d₀ ≪ e^{w^.8+w^.75}` are `o(R) = o(e^{w^.86})`.
* The motivation is right: Lemma 35 with S containing `q ~ e^{2H₀}` fails at `A ~ e^{H₀}`, so the frozen-row CRT is
  genuinely needed.

**Other Hughes dependencies on min(M,N′).** I looked for places other than Lemma 35 where a short `M` could bite:
* primitivity (only roughness of k and s, with `|t| ≪ νY = o(Z)`);
* (8.4);
* the (8.11) slope-interval count (`O(d₀Y)` positions per interval, independent of M);
* `(#_j)^{1/2R} ≪ 1`;
* the bad-state removal (8.7) (uses Lemma 35 with the new cube side);
* shared-prime and diagonal terms (absolute, `≪ xY L^{O(1)}/f`).

None of them breaks.

**§3 local law (pre-existing, spot check).** I brute-forced over `SL₂(𝔽₇)` for 4 edges, all nonzero C and `ν = 1`,
including an edge with `a ≡ b (mod 7)`. The probabilities `(r−1)²/[r(r²−1)]`, `(r−1)(2r−1)/[r(r²−1)]` (case
`b(C+ν) = aν`) and `1/(r+1)` match exactly.

## 3. Points challenged and how they resolved

1. *Adversarial α, β concentrated in progressions mod some q ∈ 𝒬, which would force `q|h` on every term.* This does not
   break (3). One-bounded coefficients of density `1/q` make the whole square `≪ xY/q²`, far below the error. Only
   dense configurations matter, and for those the independent-W model is the fundamental-lemma prediction: h is about
   `e^{.05L}`, far above `e^{2H₀}`. This is consistent.
2. *Does F reading W(h) smuggle in the eliminated variable (SIDESTEP §4 bullet 3)?* No. F already sees `a`, and W(h)
   is common to both copies, so the result is a statement about Gram matrices restricted to sieve classes of h. The
   proof is uniform in F via TV.
3. *Whether the comparison term or the major arcs are needed.* They are not. The difference of squares is a pure
   raw-kernel sum with a centred multiplier. `t = 0` arises only in the comparison term, which is never used.

## 4. Required fixes (by location)

1. **§0 Result, Scope, Label, Review.** §0 still describes only (1). Add one sentence on (3) and its exact scope:
   * a comparison of squares;
   * a short `M` window `log M ∈ [H₀/2, 4H₀]`, the 𝒬 band, β rough to `exp((log x)^.95)`, and arbitrary α, β;
   * not the smallness of the reference square, and no implication for the endpoint.

   Update `Review:` to cite the reviews.
2. **§0 F1 screen.** It says the twist must stay nonprincipal at p. §5 uses no twist and holds for any α, β (e.g.
   α = β = 1), so add "§5: no twist, no prediction for squares".
3. **Notation.** `W` currently means three things: Hughes's position box (p. 32), the §3 bits `W_r`, and the §5
   lists `W(h)`, `Wₑ`. Rename the §5 lists (e.g. `𝒲(h)`, `ω_e`).
4. **§5.1 clean block.** Add one sentence: after Lemma 25's lift the clean block is a list-weighted sum of
   `K_e ⊗ M_{C_e}`, the zero block is termwise, and the weight of a fully specified edge is `≤ 2^K/Y`.
5. **§5 (3) statement.** State explicitly:
   * F may depend **jointly** on `a`, the small observations and W(h);
   * `E_W Q_Y(F_W)` uses one frozen W common to both copies;
   * the error is uniform in F;
   * shared-prime and diagonal pairs are absorbed absolutely.
6. **§5.2.** Say "first row `(u,c)`, not the root column `P = (u,v)`", and give `v₀ ≡ −c⁻¹ (mod u)`. Say the
   function identity is in an indeterminate `y`, with the sign fixed by `τ > 0` at the actual `y`. Optionally sharpen
   `O(L)` to `O(L/H₀)` primes.
7. **Onset remark.** Several inequalities are asymptotic only, with an astronomically large onset:
   * `3w^.86 < w^.94` requires w ≳ 10⁶;
   * `H₀ > (log x)^.95`, which keeps β's roughness ceiling below 𝒬 and so makes SIDESTEP's "lower Z" remark
     consistent, requires w ≳ 10^{21.7}.

   "No effective onset" covers this, but the SIDESTEP sentence should be phrased relative to §5's own roughness
   hypothesis.

## 5. Coverage and what was not checked

* **Checked:** §5 in full, by hand, against the cited Hughes pages and INTERSECT §§2–5. Numerical replays (below): the
  §5.2 identities, root injectivity with the small-`u` control, and the §3 local law at `r = 7`.
* **Not checked line by line:**
  * the INTERSECT §§2, 4–5 and WIDE §2 internals that §5 inherits (only their uniformity claims, as quoted);
  * Hughes Lemma 25/(5.5)–(5.6) register-lift details beyond the block-structure argument;
  * REGISTER §§1–2 and §4 (pre-existing at `bb6b9af85`; §3 was only spot-checked);
  * the GRH input;
  * the downstream SIDESTEP use.
* No asymptotic replay is possible: the regime needs w > 10⁶.
* **Replays:** about 120 lines of Python in a mktemp scratch directory (`chk.py`, `inj.py`, `loc.py`), run with
  `uv run --offline --no-project`, `ulimit -v 1e6` and `timeout ≤ 80 s`, one process. Each run took under 60 s.
* The label *PROVED relative to Hughes internals plus INTERSECT/WIDE/CORREL* is appropriate. Those inputs have
  internal ACCEPT-WITH-FIXES reviews only (judged from the commit log), so the whole chain remains unrefereed.
