# REVIEW_HARMONIC_OPUSC — hostile cross-lab review of HARMONIC §5 (p-averaged different-g collisions)

Reviewer: Claude Opus (cross-lab; the author is Astra/GPT). Target: `notes/z131/HARMONIC.md` at `0f176804f`, diff `52c05848a..0f176804f`
(the §0 label/sampling edits plus the new §5). Inputs checked against COSINE at `daab2c924` (§§2, 3, 5) and DENSE §1 (block support).

**Verdict: ACCEPT-WITH-FIXES.** The mathematics of §5 is correct as far as I can check it by hand. The fixes concern scope and wording:
the §0 Scope line now contradicts §5, the use of primality of p is implicit, the two "crude" justifications are misworded, and the
evident corollary (§4 + §5) together with its per-interval nontriviality caveat is missing. No CLAIMED proof, no major flaw.

**Triage:** NULL/DATA (a calibration that confirms the COSINE §5 heuristic budget on average over p). WAVES line only. No STATUS delta.
The closing observation, that p-averaging does not transfer to fixed p because of the rounding error in (7), could be merged into an existing
FRONTIER §6 line on averaging over p, if one exists. It is not a new barrier.

## 1. What §5 claims

On every interval of length `T=P^.11` in `[P,2P]`, the number of primes p at which `N₂^{≠g}(V)` (ordered pairs of μ-triples at a common c
with different corrections) exceeds `X L^{2κ+.16}` is `O(T/L^{1.07})`. This holds simultaneously for all profiles. Hence, at the
remaining primes, (6) holds for any choice of representatives.

## 2. Line-by-line check of the proof

| step | check | result |
|---|---|---|
| Freezing | The block endpoints are `exp(L^θ)`, `θ≤τ`, so they are `P^{o(1)}`. Their derivative in p times T is `P^{−.89+o(1)}<1`, so each endpoint crosses at most one integer. `L^20` moves by even less. The profile count is `(Cw)^{O(1)}=L^{o(1)}`, and an O(1) change in a Θ(w) count costs a factor `L^{o(1)}`. | OK |
| Enlargement | `X(p)` changes by a factor `1+O(P^{−.89})`, so `b<2X(p)≤3X(P)` and `V⊂(0,3X]`. The s-range and `G_*≤G` are enlarged consistently. | OK |
| `a|g₁−g₂` | Subtracting the congruences gives `4p(g₁−g₂)≡0 mod a`, where `(a,4)=1` because n is odd. This needs **p prime with p∤a** (true since `a≤n<p`). Toy replay: among 68 integer solutions with `a∤g₁−g₂`, every one had composite p and none had prime p. The statement concerns primes, so this is valid, but it is not said. | OK, implicit (fix F3) |
| (7) | There is at most one class mod `N=n₁n₂/a`. Here `N≤576X²L^{2σ}=P^{.1+o(1)}`, so `T/N≥P^{.01−o(1)}` absorbs the +1. Also `n_i≥(4/3)XL^σ` gives `≍`. | OK |
| Bullet 1 (large-prime gcd) | b has `X/(ag)+O(1)` choices, using `(g,a)=1` since `g|b` and `a|4bs−1`, and `ag≤G²=P^{o(1)}`. The product with `s,c` and (7) gives `TX/(ag₁g₂)`. Over `a|g₁−g₂`, `∑1/a ≪ (m/φ(m))·#\{large r|m\}·L^{−20} ≪ w·L^{.6}·L^{−20}`. Then `∑1/g ≪ log G ≪ L`, for a total of `TXL^{−17}`. | OK |
| Bullet 2 discards | (i) From `r|n_i, r|F_j` we get `c²≡g_i b_j² (r)`, which leaves 2 classes of c. There are `O(L)` such r per pair, each `≥L^{20}`, so the cost is `≤L^{−19}`; it is **not** the `∑r^{−2}` the text cites. (ii) A common `F`-prime outside N gives `b₁≡±b₂ (r)` and a p class mod r, with `Nr≤P^{.1+o(1)}`, so the cost is `O(r^{−2})` and the sum is `≪L^{−20}`. The crude pair mass is `∑_g X/(ga)≤XL/a` per `(s,a)`: an **average** of L corrections per b, not a per-b bound. With `∑1/a≪w` the total is `TXL^{2+o(1)}·L^{−19}≪TXL^{−15}`. | OK, misworded (fix F4) |
| b,n profile | b-hits (`b≡0`) and n-hits (`b≡(4s)^{−1}`) are disjoint mod r because `s<L^{20}`. The mass is `tw` on M′ and `τw` on M. a has only primes `<L^{20}/2` and `(a,b)=1`, so it is independent. Poisson/Stirling gives `L^{−D_t(v)−D_τ(ρ)}`. g is chosen from the vw M′-primes of b, `2^{vw}=L^{vℓ}`. The rank (span) condition is dropped, which is valid for an upper bound. | OK |
| p profile | At unlisted M-primes, 3 classes are excluded (`0,−b₁²/4,−b₂²/4`), distinct off `b₁b₂(b₁²−b₂²)N`, whose M-prime mass is `O(L/L^{20})=o(1)`. The list factors are `L^{τ−I}` each. The total `L^{−3τ+2(τ−I)}=L^{−2I−τ}` is correct. The `L^{−τ}` from "no M-prime divides p" is a genuine sieve saving (a prime p has none), and it is what normalises the bound per prime. `b₁=b₂` is excluded: every F-hit in M is then either discarded or impossible, and the μ profile has `z_i≥a>0` (DENSE profiles are supported on M, so there are no small-prime list issues). `n₁=n₂` would need `n₁|g₁−g₂` with `n>G`, so it contributes zero. | OK |
| Bonferroni | Order `10⁴w`, moduli up to `exp(10⁴wL^τ)=P^{o(1)}`, so the term count is `P^{o(1)}`. The progression lengths are `≥P^{.05−o(1)}` for b and `≥P^{.01−o(1)}` for p, so the rounding is negligible. | OK |
| Assembly | `(X/a)²L^{2σ+2vℓ−2d−2D_τ(ρ)}·3X·(Ta/X²L^{2σ})·L^{−2I−τ}`, then `∑1/a≪w`. This gives `TXL^{−τ+2(vℓ−d−I−D_τ(ρ))+o(1)}`. | OK |
| Identity and bound | `vℓ−d−I−D_τ(ρ)=κ+e+(v−ρ)ℓ+.002`, checked algebraically from `κ=σ−D_τ(ρ)−β`, `σ=ρℓ−.002`, `e=β−d−I`. `e≤A−d−(1−r)I≤A` by COSINE (3). `(v−ρ)ℓ≤e+.0005+.0001ℓ` by the rounding rule. Replayed: excess `≤.041229<.043`. | OK |
| Markov | `TXL^{2κ+.08246−τ}/(XL^{2κ+.16})=TL^{−1.07754+10^{−7}}`. Replayed `≤TL^{−1.07}`, uniformly over `L^{o(1)}` profiles. The `L^{−15}` term is negligible. | OK |

**Sanity check against COSINE.** The per-prime average (total divided by about `T/L` primes) is `XL^{2(κ+.0412)+10^{−7}}`. This matches the
COSINE §5 heuristic `N₂≈(∑_Vμ)²/|V|≈XL^{2κ+.087}`, which is slightly larger because of the `.001` interval fraction in V. So §5 proves that
the different-g part of the heuristic holds *on average over p*, with margin `L^{.0775}` below the `.16` budget of (6)/(8). The saving is
thin but positive, and it is the right size. Same-g pairs are rightly excluded: for them `a|0` places no constraint, and a large a would
inflate `T/N`. That is why §§2–3 are needed at fixed p.

## 3. Required fixes (by location)

* **F1 (§0 Scope).** The line still reads "At fixed p … Not an estimate on every collision in the unthinned population of COSINE §5". §5 is
  now exactly such an estimate for different g, on average over p. Add a §5 scope clause, as SIGN §5 does: averaged over p; the exceptional
  count is **absolute relative to T, not to the prime population of the interval**; same-g pairs are not covered; no pointwise assertion.
* **F2 (§0 Result / §5 first paragraph).** Add a "Result (§5)" sentence. Also add the per-interval nontriviality caveat: for
  `T=P^.11` it is not known (even on RH) that every such interval contains `≫T/L^{1.07−ε}` primes, so the statement may be vacuous on
  individual intervals. State the clean consequence: summing over a partition of `[P,2P]`, (6) holds for all but `O(P/L^{1.07})` primes,
  which is a fraction `O(L^{−.07})` by the PNT.
* **F3 (§5 "Necessarily a|g₁−g₂").** Say that this uses that p is prime and `p∤a`. (7) then bounds the primes by the integers of the
  class, and "no M-prime divides p" is likewise a property of primes.
* **F4 (§5 bullet 2).** "the crude bound L on the correction count per b" should say that `∑_g X/(ga)≤XL/a`; it is an average, not a per-b
  bound. Discard (i) costs `∑_{r|n_i, r∈M}2/r≤L^{−19}`; it is not covered by `∑r^{−2}`. The conclusion `≪TXL^{−15}` is unaffected.
* **F5 (§4/§5 corollary).** State explicitly that §4 + §5 give the third whole-debt move at all non-exceptional primes. This is relative to
  COSINE's analytic inputs for §§1–4, not only to Mertens. Keep the existing "not a chain record (SIGN §5)" disclaimer next to it. As it
  stands, a reader has to assemble this alone.
* **F6 (§0 Label, minor).** "§5 … PROVED relative to Mertens and elementary CRT/profile estimates": add "and COSINE §§2–3 parameter
  definitions and numerics ((3), (5), `e≤A`)". These are elementary, but they are imported.
* Optional: define "eligible joint profiles", meaning the finitely many `(v,(z_i),ρ)` with COSINE's parameters, using each p's own ρ.

## 4. Coverage

* **Hand-checked:** every sentence of the §5 proof and the §0/sampling diff. The COSINE `daab2c924` §§2, 3, 5 definitions of κ, e, ρ, σ, A,
  (3) and the rounding rule, and the μ definition, were checked against their use. Also checked: DENSE §1 (profiled P supported on M), and
  §4's Cauchy–Schwarz (`√(XL^{−.163}·XL^{2κ+.16})=XL^{κ−.0015}`).
* **Replayed** (uv, `ulimit -v 1e6`, timeout 80 s, mktemp scratch, under 1 s): the exponent arithmetic (.041229, −1.07754, margin .0775), and
  a toy CRT check that `a∤g₁−g₂` solutions occur only for composite p (68 of 68).
* **Not checked:** HARMONIC §§1–3 (§2's `g^{−4/3}` bound and §3's thinning were outside this review), COSINE's own inputs (CORREL, Hughes
  adaptation, GRH, COVER), and the Bonferroni machinery of COSINE (2) beyond its reuse here. No numerical census of N₂ at actual primes.
