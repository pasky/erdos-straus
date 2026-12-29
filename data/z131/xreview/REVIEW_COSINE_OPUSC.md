# Hostile review C of COSINE at `daab2c924` (focus: the new §5 conditional third transfer)

Reviewer: Claude Opus (cross-lab review of Astra work), side-agent `z131-rcosinec`. Read-only on the lane: the note was read
via `git show daab2c924:notes/z131/COSINE.md` and the diff `51ae2e9cb..daab2c924`. That diff touches only `notes/z131/COSINE.md`:
the §0 Label and Scope, plus a new §5. There are no lane scripts or data.

**Verdict: ACCEPT-WITH-FIXES (§5 as CONDITIONAL).** Relative to the pinned inputs I found no mathematical error in the
sufficiency deduction, the collision thresholds, the rank and sign savings, or the calibration bound. All numerics replay.
The fixes concern the *statement* of what is conditionally proved, quantifiers and labels, and the honesty of the heuristic
support. No CLAIMED proof of ES; nothing to escalate. Triage stays **NULL** for STATUS. Fixes from reviews A and B at `51ae2e9cb`
(§§0–4) are still unapplied at `daab2c924` (see C10).

## 1. What §5 claims, restated

The objects are as follows.
* The (b,s) pairs of §3 restricted to the dyad `s∈(L^σ/2,L^σ]` supply `≥X L^{κ−.0002}` selected triples `(b,s,g)` with an
  endpoint `c∈V=(Y,2Y)`, where `κ=σ−D_τ(ρ)−β>.005`.
* `μ(c)` counts all triples with these arithmetic properties: profile, the n-profile, full rank and `n|c²+4pg`. No W or
  arrival condition is imposed.
* An intrinsic exceptional set `E⊂V` consists of the c from which the next DUAL/CORREL/COVER step at scale Y fails.

The proof uses three facts.
* The selected triples landing in E number at most `∑_E μ ≤ |E|+√(|E|N₂(E₀))` for any `E⊆E₀`.
* The exception sizes are proved (relative to the inputs).
* The collision sizes `N₂` are **hypotheses** (8), or (8) at `.26` together with (9), or `N₃`.

If the loss is `o(X L^{κ−.0002})`, some (indeed most) selected c admit a fourth Type II lift `(cj,c′)` with `c′∈(Y/4,Y/2)`
at an unrestricted minimum. This is a sound pigeonhole shape. The exceptional sets are defined independently of the selection.
One c is chosen per pair, so the multiplicities are exactly what μ bounds.

## 2. Line-by-line checks (all passed unless flagged)

**Inequality `∑_E μ ≤ |E|+√(|E|N₂(E₀))`.** For integers `μ≥1`, `μ−1≤√(μ(μ−1))`. Apply Cauchy–Schwarz over E, and note that N₂
is monotone in the set because `μ(μ−1)≥0`. ✓

**Subcount.** The selected triples satisfy every condition in μ:
* the b and F profile;
* s in the dyad;
* exactly `⌊ρw⌋` simple M-primes, none dividing F (§3 deletion);
* full rank;
* g a squarefree product of `M′` columns;
* `n|c²+4pg` by (1).

Distinct pairs give distinct triples. ✓

**Supply.** `X L^{−β}` b times `≥J L^{−D_τ(ρ)−.00005}` s with `J≍L^σ/2` gives `≥X L^{κ−.00005}/2`, which is `≥X L^{κ−.0002}`. ✓

**Collision thresholds.** For each budget the exponent of √ relative to `κ` must be `<−.0002`.

|test|exceptions|surcharge|√ exponent|
|---|---|---|---|
|(8), `E₀=V`|`.163`|`.16`|`−.0015` ✓|
|(9), rank, `E₀=B`|`.134`|`.126`|`−.0040` ✓|
|(9), low, `E₀=V_lo`|`.225`|`.21`|`−.0075` ✓|
|(9), high, `E₀=V`|`.277`|`.26`|`−.0085` ✓|
|`N₃`, Hölder, `μ(μ−1)(μ−2)≥(2/9)μ³` for `μ≥3`|`.163`|`.30/3`|`−.0087` ✓|

The claim that the unstratified `.26` fails is correct. The best single-r balance of the sign saving `rℓ−.001−D(r)` against
the rank saving `τ/2−rℓ` is about `.164` (near `r=.48`). So `|E|` cannot go below `≈XL^{−.164}` without stratifying.

**Exception sizes at scale Y.** These are mpmath replays at 40 digits, with `τ=1−10⁻⁷`.

|r|sign saving `rℓ−.001−D_τ(r)`|claimed|rank saving `min_z D_τ(z)+(z−r)ℓ−η−.0002`|claimed|
|---|---|---|---|---|
|.48|.16402|>.163 ✓|.16709 (at `z=τ/2`)|>.166 ✓|
|.525|.22619|>.225 ✓|.13590 (at `z=τ/2`, all z)|>.135 ✓|
|.565|.27820|>.277 ✓|.14370 (at `z=.70`, `z≥.70`)|>.143 ✓|

* `D_τ(.70)=.050328>.05`, so `|V_lo|≪XL^{−.05}` by the c-only CRT count. ✓ (The margin is only `3·10⁻⁴`.)
* The minimizer of `D_τ(z)+(z−r)ℓ` is `τ/2` and the function increases above it, so the `z≥.70` minimum is at `.70`. ✓
* For `z<r` the formula is weaker than the trivial bound `D_τ(z)`, so it remains valid (see C5).
* The B threshold `JΛ^{−D_τ(r)−.0002}` is half the sign threshold. So a c outside B and outside the sign exceptions keeps
  `≥JΛ^{−D_τ(r)−.0002}≥1` good labels. ✓

**The third exit.**
* COVER at `γ′=rℓ−.0005` with `j≤Λ^{rℓ−.001}` gives `α<γ′`.
* The interval length is `≤4·2Y·Λ^{rℓ−.001−γ′}=8YΛ^{−.0005}<Y/4`, so the interval `(Y/4,Y/2)⊂(1,c)`.
* The drop is strict: `c′<Y/2<c`.
* CHARGE: `(cj·c′)²≤p^{.2+o(1)}`.
* `M₀⊂P₀` eventually, since `exp(Λ^τ)<Y^{1/w′²}` once `ηw′>2log w′`.
* CORREL needs `μ≥Λ^{−1}` at `A=1`. ✓

**Calibration `∑_V μ≪XL^{κ+.043}`.** This is a proved upper bound (relative to the inputs), not a heuristic.
* (2) with the n-list gives `L^{−d−I−D_τ(ρ)}` per s. ✓
* Full rank gives exactly `2^{vw+1}` roots over all g: `2^{vw−ω(n)+1}` admissible g, each with `2^{ω(n)}` roots, and zero if
  `(n/p)=+1`. ✓ The toy replay below checks this.
* Interval fraction `O(L^{.001−σ})`. The moment lemma is right on three points.
  * Rank-h row matrices number `O_k(2^{hm₀})`: a basis of h rows, and at most `2^h` binary vectors in their span by pivot
    injectivity.
  * The h basis sums have Haar joint law under a nonsingular integer minor. Coupling to nonzero grid points costs `O(L^{−20})≪λ`.
  * `2^{m₀}λ≥10L^{.002}/2≥1`.

  The grid of `O(1/λ)` arcs makes the event independent of the outside orientations, so no union over them is needed. The g
  are specified in the CRT classes as in COVER §2 (`∑1/(gF)≪L²`). `Y/n<L^{−σ}/2<λ/2`. ✓
* Identity: `vℓ−d−I−D_τ(ρ)+.001=κ+e+(v−ρ)ℓ+.003`. ✓
* Bound: `(v−ρ)ℓ≤e+.0005+.0001ℓ` from rounding down, and `e≤A+o(1)`. Total `≤2A+.00357=.04223<.043`. ✓ (`e≤A−d` would be
  sharper.)
* Heuristic: `(XL^{κ+.0431})²/Y=XL^{2κ+.0864}`, quoted as `.087`. ✓

**§2 entropy proof (3) and the profile interval**, re-checked because the prompt asked for it.
* The identity `H−1−rD=(1−r)D(z)−D(a)−D(z−a)` holds by hand.
* `g′(1.853)=+8.9·10⁻⁴` and `g′(1.854)=−3.05·10⁻⁵∈(−4·10⁻⁵,0)`.
* `g(1.854)=−1.81445·10⁻⁵<−1.8·10⁻⁵`, which is tight (margin `1.4·10⁻⁷`). The true maximum is `−1.81439·10⁻⁵` at `1.85397`.
* The critical r is `.9302376`, so `r=.9303` has a margin of `6·10⁻⁵`.
* `η+τD(.81)=.01931606`. Pigeonhole at `.019323` leaves `7·10⁻⁶`, and `.01933−.019324=6·10⁻⁶≥5·10⁻⁶`. ✓
* `D_t(v)≤A` gives `v∈(.45341,.75749)⊂(.45,.77)`. ✓
* `ρ≥.42471>.42`. ✓
* `Φ` is strictly convex (`Φ″=(q−1)/v`). Its minimum is `.0097091` at `.54328`, with `Φ′(.543)=−.00627` and `Φ′(.544)>0`. ✓
* `q=13.347`. `(ℓ+.9)/ℓ=2.2984` and the constant term is `.0013085`, matching `2.31e+.0014`. ✓
* Hence `σ−D(ρ)−β≥.00969−.0034+(q−2.31)e>.005`. ✓

**Uniformity.**
* §5 uses finitely many fixed r. The exceptional sets in c are profile-independent, and the onsets come from the finite
  `(ρ,σ,γ)` grid. ✓
* The hypotheses carry a p-uniform constant. ✓ But the quantifier is defective (C2).

## 3. Stress points and challenges

1. **Is (8) plausible?** Heuristically yes, and it is not refuted by any structural collision I could find.
   * *Same n* (`bs=b′s′`, hence the same g columns and the same roots). The expected number of partners per pair is
     `≈σw·P(F′-profile)`, so these contribute `∑μ·L^{o(1)}≪XL^{κ+.044}`, far below `XL^{2κ}`.
   * *Different g with shared primes of n,n′*. These need `r|g−g′`, and are suppressed by `1/r`.
   * *Same g, `n≠n′` dividing one `c²+4pg`*. The per-N second-moment ratio is about `L^{.18}` (a binomial gcd tilt at `ρ≈.5`),
     but only the popular `g=1` and small g share across b. Their share is `2^{−vw}`, giving a relative contribution
     `L^{.18−2vℓ}`, which is negligible.
   * *Local factors from small primes `≤L²⁰` and from the M-primes of c* give only `w^{O(1)}`.

   So the Poisson heuristic `N₂≈(∑μ)²/|V|` looks right in form.
2. **But (8) is deep, and the note should say why.**
   * For coprime n,n′ one has `lcm(n,n′)≈X²L^{2σ}≫Y`. So the CRT main term per pair of triples is far below its `O(1)`
     error, and no CRT or second-moment expansion reaches (8).
   * It is a short-interval or shifted-divisor correlation problem `∑_c Z_g(c)Z_{g′}(c)`, with shifts `4pg≫c²`.
   * The only proved tool, §4 (7), is a stretched exponential away.
   * The conditional statement is therefore a precise target, not near-proved.
3. **How much room does (8) leave?** Cauchy–Schwarz and the supply give a forced lower bound
   `N₂(V)≥(XL^{κ−.0002})²/Y−∑μ≈XL^{2κ−.0002}`. The hypothesis tolerates a concentration factor of about `L^{.16}` above this
   minimum, and `L^{.073}` above the upper-bound heuristic. The note should display both numbers so that "budget" is calibrated
   (C6).
4. **The weight of the third step.** The drop `c→c′` is only by a factor in `(2,8)`, and `b→c` by about `L^{.0002}`. These are
   strict but not iterable at this cost. Each further step needs a new collision hypothesis on a growing tree, and reaching
   debt 1 would need about L steps. Scope should say this (C3).
5. **Falsifier F1.** At an odd square p one has `(−4pg/n)=−1` for `g|b`, so `μ≡0` and (8) holds *trivially*. The conditional
   conclusion still fails there, through CORREL's prime-p sign theorem. So the hypothesis carries no sign content and the
   screen is consistent; it is worth stating (C9).

## 4. Required fixes (by location)

* **C1 (§5, after (9)): state the conditional theorem.** Write it as a displayed statement:
  * "Assume (8), or (8) with `.26` and (9), or `N₃(V)≪XL^{3κ+.30}`, for every admissible profile (C2).
  * Then for all large p, at least `(1−o(1))X L^{κ−.0002}` of the §3 pairs `(b,s)` end at c with a fourth Type II lift
    `(cj,c′)`, `j≤Λ^{rℓ−.001}`, `c′∈(Y/4,Y/2)`, at an unrestricted minimum.
  * Hence chains `(1,H)→(H,b)→(bs,c)→(cj,c′)` exist."

  Say that nothing is claimed about distinct c′. At present the conclusion is only "proving the conditional third transfer".
* **C2 (§5, the hypothesis quantifier).** "For the chosen profile" refers to a non-unique, proof-internal pigeonhole choice, so
  the hypothesis is not a well-defined statement about p. Define the admissible profiles canonically, for example the retained
  W-positive `(v,(z_i))` with `e=A+Δ−d−I≥0`, for which (4)–(5) and `κ>.005` hold. Require (8) uniformly over them. The
  current "alternatively every possible such profile" is not enough: for an arbitrary profile, e can be negative and κ need
  not exceed `.005`.
* **C3 (§0).**
  * Label: add "§5 CONDITIONAL on (8) or (8′)+(9) or the `N₃` bound, relative additionally to CORREL §6 `5b03c1cca` and
    COVER §§2–3 rescaled to `(Y,Λ,w′)`". At present only Scope carries the word CONDITIONAL.
  * Scope: add "the third drop factor is only in `(2,8)`; no iteration; existence of chains, not distinct c′".
* **C4 (§5, the COVER rescaling).** CORREL §6 explicitly says COVER at a smaller scale "requires a separate check". Replace the
  one-line assertion with the explicit list: CRT moduli `p^{o(1)}` against `Y=p^{.05−o(1)}`, Mertens on `M₀`,
  COVER §1 `C=19` below the `M₀` floor exponent 20, `α<γ′`, CHARGE `(cjc′)²≤p^{.2+o(1)}`, and `M₀⊂P₀` eventually.
* **C5 (§5, the rank saving).** Note that the formula is used only as a lower bound and that for `z<r` the trivial `D_τ(z)` is
  larger. Also note that (6) is applied with column range `M₀` (t replaced by τ, so no shortening at this step), which is
  harmless because no backward count is needed after the third step.
* **C6 (§5, calibration).**
  * Display `(v−ρ)ℓ≤e+.0005+.0001ℓ` explicitly.
  * Separate the PROVED upper bound from the heuristic.
  * Add the forced lower bound `N₂(V)≳XL^{2κ−.0002}` and say that (8) allows `L^{.16}` concentration above it.
  * Add the remark from §3.2 above: per-pair CRT cannot prove (8) because `lcm≫Y`, so it is a short-interval correlation
    problem.
* **C7 (§5, notation).** §5 introduces a third meaning of r (the exit profile `.48/.525/.565`), alongside the entropy `r=.9303`
  and the primes r. It reuses J (`|S|` in §3, `⌊Λ^{rℓ−.001}⌋` in §5) and B (COUNT's modulus, now an exceptional set). Review B
  proposed `r→κ`, but κ is now taken by §5. Rename, for example, `r_ent`, `ϱ`, `J₃`, `𝔅`.
* **C8 (§4, "What is missing").** End it with a cross-reference: "§5 gives a conditional third move".
* **C9 (§0, F1 row).** Add: "(8) holds trivially at odd squares (μ≡0); primality enters the sufficiency proof via CORREL".
* **C10 (carry-over, §§0–4).** The diff applies none of the fixes from review A `df6b43420` or review B `5e27048f9`, which
  were both at `51ae2e9cb`. In particular, apply:
  * the FLIP ε (`ε=10⁻⁶` is admissible with `h_i≤ε/2`);
  * the bracketing and tangent wording for (3) and Φ;
  * the remark that `r=.9303` sits at the threshold `.93024`;
  * the CHARGE §3 pin;
  * the notation collisions;
  * `e≤A−d`;
  * the simultaneous E for the forbidden set;
  * the baseline comparison with DUAL §5.

## 5. Coverage and what was not checked

**Checked:**
* §5 line by line: the definitions, the sufficiency inequality, all thresholds and savings, the claims about stratified versus
  unstratified tests, the `N₃`/Hölder alternative, the moment lemma, the root count and the calibration identity;
* §§2–3 numerics and the entropy inequality (40-digit mpmath);
* the main lines of §§2–4, against COUNT §§2–4, DUAL §§1–3 and §5, CORREL §§0,1,4–6, COVER §§0–3, DENSE §4 and FLIP §3.1 at
  their pins.

**Replays.** All ran in a `mktemp -d` scratch directory, as single processes under 2 GB of virtual memory, each under 60 s:
* `num.py`: all the constants above.
* `toy.py`, part 1: the rank-nullity root count `∑_g #{c mod n: c²≡−4pg} = 2^{k+1}` if `(n/p)=−1` and `0` otherwise. This held
  on 255 random full-rank toy instances, with `p≡1 mod 24`, k≤5 column primes and n not necessarily squarefree, with 0
  mismatches.
* `toy.py`, part 2: Monte Carlo of the subset-sum moment lemma, with `m=10,12` and nonzero grid shifts at primes in
  `[10³,5·10³]`. The ratios `EZ^k/(2^mλ)^k` were 1.00–1.90 for k=1,2,3, consistent with `O_k(1)`.

**Not checked (taken as inputs):** the internal proofs of CORREL §§2–3 and §6 (Hughes adaptation, GRH major arcs), COVER §1,
DUAL §1/§3, DENSE §4, FLIP §3.1 moment (6), CHARGE §3, and GRH itself. No priority check. No numerical test of (8) or (9) was
attempted. At accessible p the profile asymptotics (w≈3, `⌊ah_iw⌋=0`) are meaningless, so any census would be uninformative.

## 6. Triage

**NULL** for STATUS (pointwise conditional partial descent at fixed p); STATUS delta none. Optionally add one FRONTIER §7 line
that merges (8) with review B's open sub-problem (a divisor count of `c²+4pg` in the moving progression) as the precise
collision hypothesis for a third whole-debt move. This is the director's call.
