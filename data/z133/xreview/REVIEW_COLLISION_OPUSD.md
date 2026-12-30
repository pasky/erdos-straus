# REVIEW D — z133 COLLISION §§0, 4–7 (delta `9b6622aec..c94688a63`)

Reviewer: Claude Opus (Pi side agent z133-rcollisiond). This is an independent hostile cross-lab review of Astra work.

Object: `notes/z133/COLLISION.md` at `c94688a63`. Over `9b6622aec` the delta does three things:
* it adds two Result/Label pairs to §0;
* it adds §§4–7, which cover the supply of the multiplier-prime family, a retained third move, two distinct-shift hypotheses (11) and a four-arrow join;
* it makes the one-word `d6758f259` patch in §2.

The range adds no scripts or data. §§1–3 were reviewed earlier (A `737d04057`, B `7d754e3eb`, C `4ad7d7f5b`). Those reviews are not ancestors of `c94688a63`, so their fixes are not yet integrated. I re-checked §§1–3 only where §§4–7 use them.

**Verdict: ACCEPT-WITH-FIXES.**
* No CLAIMED proof or disproof of ES.
* No major flaw: no mathematical error at line or exponent level relative to the cited stack.
* All decimal margins replay. They are positive but razor thin, between .0006 and .0025 in the exponent.
* §§4–5 do **not** use (11), HUB (5) or TAIL (10).
* §§6–7 are a correct deduction **from** (11) plus the THREE/TAIL §3 stack.
* The required fixes concern the scope, the label honesty, the falsifier table and notation.

**Triage:** agree NULL for STATUS. In addition, propose a FRONTIER §7 TARGET edit (§6 below). **STATUS delta:** none.

## 1. Coverage

**Read line by line:** all of §0, §4 (4.1–4.3), §5, §6 (6.1–6.2) and §7. I re-checked them against the interfaces actually invoked:
* MANY §§1–6 (full text);
* HUB §1 (statement) and §6 (full);
* TAIL §0, §§1–3 (statement, (4)–(7), adaptation bullets and handoff);
* THREE §0 and its count line;
* the coefficient range of INTERSECT (1) (line 41: `g≤L^10`, class modulus `≤L^10`);
* FRONTIER §7's strict-moves bullets.

**Taken as inputs, not re-proved:**
* INTERSECT (1) and (9), SIDESTEP (4), and the Hughes internals they adapt;
* MESH §§1–5, including (4), and the arrival weight W;
* MANY's (H) separation and its §3 subset-inversion transfer;
* the spacing lemma of MANY §5, which I re-derived only for the changed bank (below);
* TAIL §3 (6) itself, including its claimed uniformity in `g≤L`;
* HUB §3 (3) and §1;
* the GRH prime-character estimates.

I did not test whether (11) holds or is false at any scale, nor any asymptotic onset. Nothing was checked for priority.

**Replays.** All were run in `mktemp -d` (`/tmp/tmp.7H1htjF0W2`) as one process each, under `ulimit -v` ≤2 GB and below 60 s:
1. **Exponent arithmetic (mpmath, 30 digits).** All numbers in §3 below.
2. **Transfer identities for `g=r d`, `r|s`, `d|b`, with g not dividing b.** These are 1,932 toy lifts. The 30 primes `p∈[10⁶,1.2·10⁶]` were taken in the six classes mod 840, with r a prime in 11…199, `d∈{1,3,…,105,11,33}`, b and s random, and up to three roots c of `c²≡−4pg mod n`. Every case satisfied:
   * `n|p+4gu²` with `u=(bs/g)c`, and `k≡3 mod 4`;
   * `x=bsV′`, `nV′=p+(bs/g)c²` and `(V′,c)=1`;
   * `gcd(u,x/g)=bs/g`, so the debt is exactly c;
   * the Jacobi symbol `(g/n)=1`;
   * `(n/p)=−1`. Note that `n|c²+4pg` already forces splitting at every prime of n, so this is just the identity `(−pg/n)=−(n/p)`.
3. **The cycle-partition inequality of §6.2.** This was checked numerically on 20,000 random real vectors with k∈{2,4,6}. The bound `k!e_k ≥ ½S₁^k − k!(2k!)^{k/2}U^k` held, with `U=max_{j≥2}|p_j|^{1/j}`. So did the strong-regime bound `k!e_k ≥ ½S₁^k` when `|S₁|≥√(2k!)U`. No violation.

## 2. Is §§4–5 unconditional relative to the cited stack? Yes, with the caveats below

**§4.1 (the subfamily lower bound (8)).** Correct.
* The j-interval has length `S/(2r) ≥ S^{.3364−o(1)}` at α=.46 (replayed), which is above `S^.32`.
* The linear sieve parameter is `.15/.02=7.5`.
* By Mertens there are `≫S/(rw)` surviving j per r. Summing `1/r` over the r-dyad gives `≍1/(αw)`, hence `≫S/w²`. Since `s≤L^.7` and `r>L^.1`, each s has at most 6 such r, so passing to distinct s costs only O(1).
* Survival is a property of s, not of r, so choosing the least r(s) is harmless.
* The bounded-differences squares sum to `O(S^{1.98})`, giving failure `exp(−cS^.02/w⁴)`.
* The period is `exp(O(S))=X^{o(1)}`.
* The product option's `w^{2C+5}` checks: `(S/w^{C+1})²/(S w³)`.

**§4.2 (MANY adapted to g=r(s)d).** I looked for every place where MANY uses `g|D` or `g|b`. There are four:
* **Reciprocity for the negative bit.** It needs only `g|bs` with g odd (replay 2).
* **The coefficient of the λ-twist in (H).** INTERSECT (1) allows `g≤L^10`, and here `g≤2L^{.46+o(1)}`.
* **Nonsquareness in the double-split mean `m_{gg′}`.** At a fixed s the product `r²dd′` has nonsquare part `dd′`, so this holds.
* **The 4suB class.** It is unchanged.

Nothing in MANY §§2–5 uses the size `D≤L^.007` beyond `suB≤L^{1.41}`. MANY's mean m becomes the per-s mean a_s, which varies with r(s). The note handles this correctly: it centers at `I_s a_s`, and since all errors in log m_g are `O(w^.3+w^.1 log w)=o(m)`, we get `max a_s/min a_s=2^{o(m)}`. Chebyshev then gives exception mass `π w^{O(1)}/(S a)=π2^{−2m/3+o(m)}`. The note asks only for **one** split pair, not MANY's `T_*` count, so MANY §4's cofactor truncation is legitimately skipped.

**The altered bank `m=⌊w/(log w)²⌋`.** I re-derived every growing-parameter condition:
* `w^.98, w^.9, w^.4=o(m)`;
* `δ/ξ=100w^.9/m=100(log w)²w^{−.1}=o(w^{−.04})`;
* the initial successes needed number `≤(w−m/6)(1+ξ/(2ln2)+…)≈w−.159m≤w−m/8`;
* `log(m′/l)=O(log log w)`, so failure is `exp(−Ω(m log w))`;
* the union over `S2^m` pairs, **with** split mass, is `π2^{2m/3}exp(−Ω(m log w))`;
* `nλ≤8X2^{−m/6}`;
* the optional `E|c`: with `E≤2^{m/7}`, the c/E arc has normalized length `≥2^{−w+4m/21−5}>2^{−w+m/6}`.

The MESH transfer has error `exp(O(w^.9))·exp(O(w^.4))=exp(o(m))`, so the normalized W-loss is `exp(−Ω(m))`. MESH (4) then applies as in TAIL §2's bullet. `log D≈2w/log w=o(w)`, so (7) has no `.004`-type loss. The bank change is the reason it was made.

**The profile.** §1's `j₀=⌊hw⌋` per block equals MANY's `j`. The medium set `[L^{10⁹}, exp(L/exp(w^.98))]` is MANY's 𝓜* with `η=w^−.02`. The bands match. The deletion of `1+64pgj²` for all `g,j≤L` has reciprocal mass `O(L^{3−10⁹})`.

**§4.3.** This is (6) at θ=θ₀ (`y_θ=2`), α=.455 (allowed in [.10,.46]) and unit weights. It is valid as an application of §3.

**§5.** (9) is TAIL (6) at t=1, δ=.0001, summed over v. Its key point is `min_v D(v)+min(v,.9)log2 = .5`, attained at v=1/2 (replayed). The sum over g is checked as follows:
* the light part is `L^{α}·XL^{−I−.4999}`, which is at most `XL^{α−.4999}`;
* the heavy part is `L^{α}·XL^{−I−.4999}·L^{Δ−α}`, which is at most `XL^{−.4999}`.

Both statements are correct, and the remainders `XL^{−6}·L^{Δ}≤XL^{−3}` are correct. The extension property depends only on c; g only selects the cell. That is consistent, and "no arrival test" is accurate. The transfer `(c,j,e,z)` with `e|c` squarefree and `e≤p^{o(1)}` keeps `eu²≤p^{.2+o(1)}`.

**Answer to the brief.** §§4–5 use neither (11), HUB (5) nor TAIL (10). Relative to their stack they are a correct sketch-level adaptation. Their stack is not the "unconditional" kernel in FRONTIER's sense, for two reasons:
* §4 rests on MANY's (H), i.e. INTERSECT (1). MANY's own §0 says its signed estimate is "conditional on the correctness of (H)", and FRONTIER treats INTERSECT (1) as a "proposed estimate audited in parts".
* §5 additionally rests on TAIL §3. TAIL's §0 says its §3 adaptation is "not direct citations… Full independent review of the adaptations remains owed".

COLLISION §0's "§4 PROVED relative to …" is the house idiom, but see fix R2.

## 3. Replayed numbers (all ✓)

| claim | replay |
|---|---|
| θ₀=D(2)=2log2−1 | .3862944 |
| B(2)=3log3−2log2−1 < .90955 | .9095425 |
| §4.3: max(.455, B(2)−.455) | .455, so the exponent is θ₀+.455=.841294 < .842 (margin .0007) |
| §5: light exponent .113−.5+.0001 | −.3869 < −θ₀; α may go up to .1136056; margin .0006 |
| §5: θ₀+B(2)−.113 | 1.182837 < 1.183 |
| .58046 ≥ max(B−D) | .5804576, at y=φ |
| §1 at M=XL^−.134, α=.357 | ΣR² exponent .22346; distinct c exponent .49146 |
| γ₁=(k/2)log T/w in row 1 | .4 log 2=.27726 > β₁=.131 |
| γ₂ in row 2 | (4/3)log 2=.92420 > β₂=.494; min(.6,γ₂)=.6>.494 |
| log D₂ vs (m₁/7)log 2 | coefficients of w/log w: .00002 < .000198 |
| §7 row 1 | loss XL^{−.135} vs supply XL^{−.134}; margin .001 |
| §7 row 2 | loss XL^{−.494} vs supply XL^{−.49146}; margin .0025 |
| §7 final step | loss XL^{−.4999} vs XL^{−.49146}; arc `(X/2)L^{−.0000667}<(X/16)L^{−.00005}` iff `L^{.0000167}>8` |
| §6.2 | k² log k=O((log w)⁴ log log w)=o(w); `(2w²)^k=L^{o(1)}` in both rows |

## 4. §§6–7: line checks and challenges

**§6.1.**
* **`min a_s≥(1−o(1))max a_s`.** In row 2, a_s does not depend on s. In row 1, GRH gives each block's split harmonic sum as half the unfiltered sum `+O(L^{−100})`, because every medium and band prime exceeds `L^{10⁹}` (band floor `exp(exp(w^.7))`). The deletion set is common to all g and the hit weight is exactly 1/l. So the claim holds with ratio 1+o(1), not merely `2^{o(m)}`.
* **(13).** The SIDESTEP inversion error is `exp(−½w^{3/2}log w)`, which is `≪L^{−20k}` even in row 2. The `O(k²/S)=L^{−.69+o(1)}` comparison fits the `L^{−.6}`.
* **The defective-count factorial moment at `j=⌈(log w)²⌉`.** This is needed and correct. In row 2, `m₂log w=.00001w/log w`, so a fixed j would give only `L^{−o(1)}`.
* **Markov thresholds.** `T/w²` against `T/w⁸`, and `T≫w⁸`, hold asymptotically.

**§6.2.** The permutation/cycle inequality is correct (replay 3). `|E_s|≲2e^{−γ}w²` gives `Σ|E_s|^j≤U^j` for j≥2. The chain `E S₁^k ≤ 2E R + exp(o(w))U^k ≤ L^{−β+o(1)}T^k` uses γ_i>β_i. If there is no nondefective success, then `S₁≤−N+O(T/w⁶)`. Together with `N≫T/w²` this contradicts `|S₁|<T/w³`. The child is divisible by `D_{i+1}` through the `E|c` option of §4.2.

**§7.** The arithmetic of the join checks:
* HUB §1 at `B=D₁` gives `X/(D₁L^{.13})=XL^{−.134−o(1)}`, and its "after deleting μ-mass `O(L^−κ)`" clause also absorbs `L^{−.131+o(1)}`.
* §1's pool gives `XL^{−.49146}`.
* The row-2 exceptional parents form a fixed set. This is the point of making (11) about a uniform parent, and it is used correctly.
* Inverting row 2 costs `L^{Δ}`, because the correction list is fixed (`e|D₂`).

All four arrows are strict once `L^{.00005}>8`. (14) is therefore a correct consequence of (11) rows 1–2 **and** TAIL §3's stack.

**Challenges and debate (no error found, but scope matters).**
1. **What actually changed.** §§6–7 swap FRONTIER's current fourth-move requirement, "HUB (5) **and** TAIL (10)", for "(11) row 1 **and** row 2". Row 1 is HUB (5) with its multipliers restricted to the r-subfamily and r(s)-twisted local tests. Row 2 is a new hypothesis of the same type and is markedly **stronger**:
   * it asks for saving `L^{−.494}` instead of `L^{−.131}`;
   * its order is `2⌈200000(log w)²⌉` instead of O(log w);
   * its bank is far smaller.

   So this is not a reduction in the number of open parity-sensitive inputs. It replaces a collision estimate with a second supply estimate. That may be the better trade, since a supply hypothesis is screened by F1 (it fails at squares, as the note shows) while TAIL (10) is not obviously screened. The note should state this trade explicitly (R5).
2. **Plausibility of (11).** In the independent random model the ordered distinct moment has mean ≈0 and fluctuation `≈L^{−γ_i}T^k`. Since `γ_i>β_i`, (11) is weaker than square-root cancellation in both rows. Bias checks:
   * the `log q·1_prime/c_Z` normalization has relative bias `O(1/L)`, by Buchstab with `u≈w²`, so `ω(u)→e^{−γ}`;
   * a per-factor bias ε in `1−(n/p)` would need only `ε^k≤L^{−β}`, i.e. `ε≤exp(−Θ(w/log w))` in row 1, or `exp(−Θ(w/(log w)²))` in row 2.

   I see no structural obstruction: `∏(4Bs_i−1)` is squarefree in B. Row 2's (11) implies that all but `L^{−.494}` of the parents c have, among `≍T/w²` multipliers, a fully profiled label with a **prime** cofactor and `(n_s/p)=−1`. This is a short-interval (`p^.05`) Legendre-plus-prime statement far beyond Burgess, GRH or sieves. Note that the note's (11) paragraph gives only one sentence of "Strength" (R5).
3. **Does it iterate?** The note claims no iteration ("No strict step to debt one follows"), correctly. Every extra row needs a larger β at a smaller bank and a higher order, and each pool roughly doubles the deficit exponent. Nothing here bears on unbounded length or debt one.
4. **Thin margins.** Each of .0006 (§5), .0007 (§4.3), .001 and .0025 (§7) is absorbed only by asymptotic o(1). They are exact against the stated constants (`κ=.13`, `.58046` is an upper bound, `δ=.0001`). A future change to any upstream constant (HUB's .13, TAIL's (6) exponent) must re-check them. This is purely asymptotic and numerically vacuous, like MANY's `log w≳800`. Here even `w^.98=o(w/(log w)²)` needs `log w` in the hundreds or more.

## 5. Required fixes (by location)

* **R1 (§0 Scope, required).** "upper bound for repeats of unfinished lifts" describes only §§1–3. §§4–7 assert lower counts or existence of strict chains (`≥XL^−.842`, `≥XL^−1.183` distinct c; (14) under (11)). Rewrite the Scope line to cover both kinds. Keep "not payment, a minimum across levels, debt one, or ES", and add "fixed length four at most; no iteration".
* **R2 (§0 Label for §§4–5, required).**
  * State, as MANY §0 does, that §4 assumes the correctness of MANY's (H), i.e. INTERSECT (1). That is a proposed adaptation of Hughes internals, audited in parts.
  * State that §§4.2 and 6.1 are sketch-level adaptations: change lists against MANY §§2–6 and HUB §6, not rederivations. "PROVED relative to … the adaptations in §4" is circular as worded. Use the TAIL §0 formula: "not direct citations at these parameters; full independent review of the adaptations owed".
  * For §5, add that TAIL §3 is itself an adaptation whose review is owed (TAIL §0).
  * Add §§1–2 (HUB §3, TAIL §§2,4, REACH §2 for rough q) to §4.3's dependency list, since §4.3 uses (6).
* **R3 (§0 Result/Label for §§6–7, required).** Say explicitly that (14) is CONDITIONAL on (11) rows 1–2 **and** on TAIL §3's inputs: INTERSECT (9), SIDESTEP (4), Hughes internals as adapted, and Dirichlet GRH. List also HUB §1, COLLISION §1 and MANY §5's spacing. "relative to HUB §§1–4, TAIL §3 … inputs as above" understates that TAIL §3 is itself CONDITIONAL. Mention that row 2 is stronger than HUB (5) (β=.494, order Θ((log w)²)).
* **R4 (§0 screen table, required).** The F1 row speaks only of the inverse bound. Add two cases:
  * §4's supply fails at odd squares via MANY's ramified twist and negative bit;
  * (11) fails at squares, where `E_s=−Y_s` and the falling factorial of N is `≥L^{−o(1)}T^k` (already stated inside §6; move it to the table).

  F3 should also note that (11) uses the Legendre symbol at prime p.

## 6. Recommended fixes

* **R5 (§6).** Add a short **Strength (Assessment)** paragraph for (11), analogous to HUB §6. It should cover:
  * the random-model fluctuation `L^{−γ_i}T^k`, against the asked `L^{−β_i}`;
  * the short-interval Legendre-plus-prime content;
  * that row 2 is strictly more demanding than HUB (5);
  * the trade against TAIL (10) (challenge 1).
* **R6 (§6, notation).** In (12)'s paragraph, k denotes the lift level while `k_i` is the moment order. Further clashes:
  * T is the mean scale here but the Type I/II lift tag `T=1,p` in §1;
  * N is ΣY_s here but the block count in §1;
  * U, M and M₁ clash with the lift U and the §1 mass M;
  * I_s clashes with the profile rate I;
  * `E|c` in §4.2 clashes with E_s.

  Add a one-line notation reset at the head of §6, as HUB §1 does, or rename.
* **R7 (§0).** Pin the source commits for §§4–7's interfaces (MANY, MESH, HUB §6, TAIL §3, INTERSECT), as was done for §1 (`64dabdfcc`).
* **R8 (§5, wording).** "We show that (7) still holds" should say "(7) still holds **on the separate α=.113 population**". Also note that the bad-c event depends only on c, while g selects the cell.
* **R9 (integration).** Integrate the pending fixes from reviews A–C (`737d04057`, `7d754e3eb`, `4ad7d7f5b`). In particular C's F2: (6) ≤ (2) for all θ, not only at "high input cost". Then record the reviews in "Review:".

## 7. Triage and proposed export

* NULL for STATUS. Agreed: these are conditional or relative fixed-length partial transfers. No STATUS row would mislead without them.
* WAVES line. §§4–5: two-drop distinct-c count `XL^−.842` and three-drop-available distinct-c count `XL^−1.183` (cf. THREE's `XL^−1.80`, the same quantity on another population), both rel. MANY/INTERSECT (1) (+TAIL §3 for the latter). §§6–7: four strict drops CONDITIONAL on (11) rows 1–2 + THREE/TAIL §3 stack, bypassing TAIL (10).
* FRONTIER §7 TARGET edit for the "Three strict moves … fourth move at the end" bullet: add the alternative route "or (11) rows 1–2 of `notes/z133/COLLISION.md` §6 (no TAIL (10)), row 2 stronger than HUB (5)", labelled CONDITIONAL. Do not label it as a reduction in open inputs.

## 8. Not checked

* INTERSECT (1) and (9), SIDESTEP (4), Hughes internals, and MESH §§1–5.
* MANY §§2–3 separation, inversion and transfer, beyond the g- and m-dependence audit above.
* TAIL (6)'s uniformity for g up to `2L^{.113+o(1)}`. I accept the note's "g≤L fixed per application" by INTERSECT's `g≤L^10` range, but did not re-derive SIDESTEP §§6–7.
* HUB §3 (3) and its j-fold profile bound.
* The GRH and Mertens error terms.
* Any evidence for or against (11).
* Asymptotic onset and priority.
