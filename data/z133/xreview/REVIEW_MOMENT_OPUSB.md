# REVIEW — z133 MOMENT at `c35893769` (Opus B, independent hostile cross-lab)

Reviewer: Claude Opus (Anthropic). Author lab: GPT/Astra. Object: `notes/z133/MOMENT.md` at `c35893769`.
The diff `64dabdfcc..c35893769` adds **only** this note: no scripts, no data, no master-file edits.

**Verdict: ACCEPT-WITH-FIXES** as a **NULL conditional analytic reduction**. I found no mathematical flaw in
§§1–5 at sketch level. The note makes no claim of ES, of ES for large primes, or of an unconditional iteration.
The fixes concern the scope of the hypotheses, a dependency on an unmerged and unreviewed note, positioning
against the older hypotheses, and an honest statement of what (S) still asks for. Triage NULL and
STATUS delta none are correct. At most a WAVES line, no FRONTIER §3 or §4 change.

## 1. What I checked (coverage)

Read in full at `c35893769`: MOMENT, SMOOTH (§§1–8), QUADRATIC (§§0–6) and MESH (§§1–5). REFRESH at `d1473cfc5`
(§§0–4) was read from the `side-agent/z133-refresh` branch. I did **not** re-derive the inherited inputs: SMOOTH §3's
matrix and pivot count, the §4 signed forward supply (INTERSECT (9), SIDESTEP (4), Hughes internals, GRH), the
CHARGE lock or QUADRATIC §3's positive q-mark expansion. I took them at their interfaces. There is no priority or
literature check and no asymptotic numerics: the statement is numerically vacuous, as in its sources.

What I checked line by line:
* **§1 arithmetic.** Integrality of k (×4g mod n₀, with `(g,n₀)=1` from `g|D|b`); `k≡3 mod 4` (`kn₀≡p≡1`);
  `x=AV` from `4xn₀=4A(p+(A/g)c²)` and `(A,n₀)=1`; `(V,c)=1` since `c<p`; `d=A/g`; credit A, debt c.
* **Every schedule comparison in §1**, for both SMOOTH (`T_*=w^{α_i}`, `wδ≥w^.9925`, `log D≲w^.991 log w`) and
  REFRESH (`T_i=w^.98τ^{2(i−1)}`, `σ_i=T_i/τ`, `(i−1)w^.98=o(σ_i)`, `log D≪w^.9898 log w=o(wδ_i)`). All hold.
  `B=m𝒟(a)≈wδ²/2≤T_*`.
* **The identity `H_a(z)−1=𝒟(z)−𝒟(a)−𝒟(z−a)`.** Hence `Δ≤I`. Also the coordinatewise monotonicity of Δ and Z
  (`∂H_a/∂z=log(z/(z−a))>0`) and `Δ≤100 log 2`.
* **§2, (S) ⇒ (S−).** `m(e^{−λ}−1)+λm−λwδ/2 ≤ mλ²/2−wδ²/8 ≤ −(3/32)T_*`, so `κ=1/16` has room. The
  blacklist reading is an exact identity of nonnegative weights.
* **§3, line by line.**
  * The unretained tail: `(2w)^k/k!` at `k=100w`.
  * The Cauchy deletion: second moment `L^{6+o(1)}`, `O(L)` multipliers, `O(1)` giant primes.
  * Why the bank class is forced: `Pq≡−1 mod D` from `D|b`, with no coprimality to s needed.
  * The dyad count and the band choices `(100w)^{⌈w^.3⌉}`.
  * The divisor count for s: `≤w^.7` of `≤w²` small primes, with exponents `O(w)`.
  * The exceptional `n₀`, uniqueness of the `Pq` split (q is the only prime factor above `X^{1/w²}`) and the
    `2^{J+K₀+1}` roots with `c<n₀`.
  * The "half the tags" device.
  * The contradiction itself: `Δ<(log D)/w` ⇒ `K≤exp(O(w^.9))·D/φ(D)<R_*`, using `D/φ(D)=1+o(1)`.
* **§3's transfer of SMOOTH §3 (6) to actual integers.** Inside the pre-Markov expansion the only condition on c
  is divisibility by a fixed list of `≤100w` distinct medium primes. That is a CRT count with error
  `O(2^{100w}E/X_i)` per list. The dyad and class-mod-D constraints act on the primes, not on c. The matrix count
  then proceeds exactly as in the model, and MESH §4 already ran this for actual progressions at `D=1`. Markov at
  `exp(Cw^.9)` with `n=⌈w^.1⌉` gives `L^{−200}` per profile. I accept (3), and hence (2), as PROVED relative to
  the cited matrix argument. GRH is not needed in §3: only `2/l` weights, Mertens, Chebyshev and BT are used, so
  the §3 label is accurate.
* **§4, (B) ⇒ (C).** The monotonicity step `Z(u)≥Z(y)` with `a≤y≤u`.
  * First branch: `exp(O(w))·exp(−nwZ(y))≤exp(O(w))D^{−n}`, since `wZ≥log D`.
  * Second branch: `exp(nw(Δ+h)−nwZ)φ(D)^{−n}≤exp(O(w))D^{−n}`, since `Z≥Δ`, `nwh=O(w)` and
    `n log(D/φ(D))=o(w)`.
  * The new penalty is pointwise **weaker** than QUADRATIC's `max(.3,I(y))` (`Z≤max(.3,I)` because
    `(log D)/w=o(1)`). So this is a genuine relaxation that still closes.
  * Regularity enters QUADRATIC §5 only through that penalty, so dropping it is legitimate.
  * `O(nw^.96)=o(nT_*)` holds because `T_*≥w^.98`.
* **§5, the CRT-pressure contradiction.** This is the heart of the note, and I re-did it.
  * Sparse pairs with `N≥m−wδ/2`. The tangent line `𝒟(z)≥I₀+(z−2)log 2` gives
    `I(u)≥(1−η)I₀+log 2((1−η)δ−δ/2−O(n/w))=I₀+(log 2/2)δ−o(δ)≥I₀+.30δ`.
  * Hence the number of such c is at most `(X/E)exp(−wI₀−.30wδ+O(w^.6))`. Each such c has `O(1)` q and at most
    `R_*` tags, so the records there number at most `R_*(X/E)exp(−wI₀−.30wδ+…)`.
  * Against `M=X/(DE)exp(−wI−B−O(σ))` the ratio is `exp(−.30wδ(1−o(1)))`. This uses `log R_*,B,log D,σ=o(wδ)`
    and `w(I−I₀)≤C₀wδ_{i−1}=o(wδ)`. A smaller I only helps.
  * The low-N sparse records are `o(M)` by (S−), since `σ=o(T_*)`. The unretained and exceptional records are
    `O(XL^{−20})=o(M)`.
  * So at least `M/2` of the selected records lie on crowded pairs. **The argument is valid.** It is
    pigeonhole on records ≤ `O(1)·R_*·#c`, applied only to all records, and it uses no distributional
    assumption on the selected subset.
* **§5, Hölder.**
  * `K^n≤2^n(K)_n` for `K≥R_*≥2n`, and `K_sel≤K`.
  * The exponent algebra reproduces `(X/E)exp(−(n/(n−1))(wΔ+B+O(σ)+o(T_*)))` with `D^n` cancelling. Then
    `wΔ/(n−1)=O(w^.9)=o(T_*)` gives `≥(X_i/E)exp(−wΔ−3T_*)`.
  * Without (2) the reset would fail: with `Z=(log D)/w` one loses `log D≫T_*`. So §3 is genuinely load-bearing.
* **§5, the reverse direction.**
  * The CRT upper bound gives `w(I−Δ)≤3T_*+O(w^.6)≤4T_*`.
  * On the maximizing prefix, `I−Δ=∑_pre h[𝒟(a)+𝒟(u−a)]+∑_suf h𝒟(u)`. Then
    `𝒟(a+y)≤I₀+C(|a−1|+√𝒟(y)+𝒟(y))` and Cauchy give `I(u)≤I₀+O(δ)` with an absolute constant. This matches
    REFRESH (8)'s fixed `C₀`, `C₁=3`.
  * `u_l≥a>1` restores the per-block lower bound.

Replays: `mktemp -d` scratch, `uv run --offline --no-project`, `ulimit -v 1000000`, one process, under 1 s.
* The identity: max error `5e−15` over 20k random `(a,z)`.
* The monotonicity of `H_a`, and no violations of `Δ≤I` or of the monotonicity of Δ in 5k random profiles.
* The κ exponent: worst normalized value `−0.09375≈−3/32` over `δ∈[10⁻⁴,.3]` and `η≤.01`. It needs `≤−1/16`.
* The Jensen constant: `(I−I₀)/δ=.343` at `δ=.01`, `η=10⁻⁴`, and `.329` at `δ=.05`, both above .30.
  (`.25` at the non-asymptotic `δ=.2`, `η=.04` is outside the regime and irrelevant.)
* `sup C=0.98` for `𝒟(a+y)−I₀≤C(|a−1|+√𝒟(y)+𝒟(y))` on `1≤a≤1.1`, `0≤y≤40`.
* The Poisson lower-tail rate for `N<m−wδ/2`: `≈.127–.129·wδ²`, i.e. the model gives `κ≈1/8`. So (S−) is
  model-consistent with room.

Not replayed: anything at actual roots. None is feasible at meaningful w.

## 2. Challenges and how they resolve

1. **"Sparse conditioning biases N downward. Is (S) even model-true?"**
   * Yes. Small K correlates with few extra hits, but (S) only bounds the sparse records **from above** by the
     *total* model mass times the tilt.
   * In the model, the records on profile u are at most `X/(DE)e^{−wI}·e^{−w(I(u)−Δ(u))}`. Low N forces
     `I−Δ≳δ²/8`, which matches the Poisson rate.
   * Moreover (Q) implies (S) for all records. Sum SMOOTH (13) over the `exp(O(w^.1 log w))` profiles with
     weights `e^{−λN(u)}`; the errors are `O(w^.6)+O(w^.4δ)=o(T_*)`.
   * So the hypothesis is not vacuous-false relative to the old one.
2. **"Is the record total really `X/(DE)e^{−wI−B}` to `o(T_*)`?"** Unconditionally it is at most that, up to
   `exp(O(w^.98))`. This follows from QUADRATIC §2's `H(P)≪M(P)`, §3 (3) and SMOOTH (17), and
   `w^.98=o(T_*)` in both schedules. (S) is therefore a genuine tilt requirement, not a normalisation artefact.
3. **"Does (A) imply the new hypothesis?"** Yes for the general-saving form of (S−), and the note should say so.
   * Low N forces `∑h|u_v−a−1|>δ/2>δ/(log w)²`, i.e. nonregularity. QUADRATIC (5) then gives the saving
     `exp(−Ω(k log w))` with `k=w^β`, `β=(α_{i−1}+3α_i)/4`, so `σ=o(k log w)`.
   * Similarly REFRESH (6) gives `k_*log τ=T_i log τ/√τ≫σ_i`.
   * (A) does **not** obviously give (S) itself. Truncating the blacklist expansion at `2w^.99` primes fails,
     because the typical blacklisted count is about `wδ/4≫2w^.99` eventually.
   * Thus the hierarchy is (Q) ⇒ (A)+(B) ⇒ (S−, general)+(C), and (Q) ⇒ (S). MOMENT is a genuine weakening of
     the QUADRATIC/REFRESH route, but the note never says so.
4. **"Does (S) evade the large-discriminant/scale barrier (SMOOTH §8, QUADRATIC Assessment)?"** Not as far as I
   can see.
   * Each blacklisted prime is an extra c-prime test above `L^{10⁹}`. By the blacklist identity, (S) is an
     averaged **one-sided sieve upper bound** with dimension about `λm≈wδ/4` on actual records.
   * Upper-bound sieves of that strength need level far beyond the root spacing.
   * Averaging over labels and the one-sidedness are the only new leverage, and whether they help is unexamined.
   * The §0 phrase "no … single extra c-prime estimate is needed" is literally true but suggests more than is
     delivered.
5. **"Is §3 a hidden independence assumption?"** No. It is a pointwise multiplicity bound on all actual c,
   obtained by the CRT moment. This is the reusable new piece, and QUADRATIC §0 had explicitly noted its absence.
6. **"Does dropping regularity break the diagonal reserve?"** The reserve is no longer needed.
   * The sparse branch is killed by (S−) plus CRT pressure, and the crowded branch cancels `D^n` in Hölder.
   * The tilt `δ_{i−1}=o(δ)` is still used in the CRT-pressure step, correctly.

## 3. Required fixes (by location)

* **F1 — §0 Label.** The proof uses only (S−), indeed only its general-saving form, plus (C). (S) is a
  sufficient strengthening. State the label as "CONDITIONAL on (S−) (any saving `exp(−Ω(A_*))`,
  `σ=o(A_*)`) and (C), or on (B) in place of (C)". Keep (S) as the natural sufficient form.
* **F2 — §0 Label / Scope, REFRESH dependency.**
  * `REFRESH.md` is **not in the tree at `c35893769`** (the link is broken). It sits at `d1473cfc5` on
    `side-agent/z133-refresh`, with "Review: none".
  * Say explicitly that the growing-length variant additionally rests on unmerged, unreviewed REFRESH. Otherwise
    restrict the claim to the SMOOTH fixed-length schedule until REFRESH is integrated.
* **F3 — §0 Result, positioning.**
  * "(MT) … can be replaced" is sufficiency only, and the note states no relation to (Q), (MT) or (A)/(B).
  * Add: (B) ⇒ (C) (§4); (A) (resp. REFRESH (A′)) ⇒ the general (S−) via QUADRATIC §4 (resp. REFRESH §3);
    (Q) ⇒ (S) via SMOOTH (13). No comparison with (MT) is checked.
* **F4 — §0 Result / §2, assessment of (S).**
  * Replace or qualify "no … single extra c-prime estimate is needed". (S) is still an averaged one-sided
    statement about extra c-prime hits at sieve dimension about `wδ/4` on actual roots.
  * Add one Assessment sentence saying that (S) is not shown to pass the SMOOTH §8 / QUADRATIC scale barrier.
* **F5 — §2, quantifier on `R_*`.** (S) gets stronger as `R_*` grows, and the proof needs only one admissible
  `R_*` exceeding §3's bound. State "for some `R_*`…". The weakest choice is `R_*=⌈exp(w^.97)⌉`.

Optional (minor):
* §3: say "normalized by `X_i/E`" for the n-th moment.
* Notation: `K(c,q)` clashes with QUADRATIC's progression modulus K; `n` serves as both block count and moment
  order (harmless, since both are `⌈w^.1⌉`); `m` clashes with SMOOTH's `m_g`.
* §5: note explicitly that only `M/2` crowded *selected* records and `K_sel≤K` enter Hölder.

## 4. Labels, scope, falsifiers

* Labels are accurate apart from F1 and F2. §3 is PROVED relative to the cited inputs; GRH is used in §5 via
  SMOOTH §2's profile bound, and the note says so. "Review: none" is correct.
* Scope: the note is correctly not a minimum over levels, not from arbitrary states, not payment, not ES, and has
  no effective onset. It is numerically vacuous, a point the note could repeat from its sources.
* The F1–F4 screens are appropriate and the note makes no predictions at the control primes.

**CLAIMED proof or major flaw: none.**
