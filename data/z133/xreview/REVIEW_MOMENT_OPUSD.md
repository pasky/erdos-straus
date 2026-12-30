# Independent hostile review — z133 MOMENT at `b5074d9cb` (reviewer D, Opus)

Target: `git show b5074d9cb:notes/z133/MOMENT.md` (208 lines). Delta `c35893769..b5074d9cb` touches **only** the note
(+77/−3: new §6, the §0 Result/Label join sentence, and in §2 `log R_*=O(T_*)` → `log R_*=o(wδ)`); no scripts or data in
the lane. Focus as requested: the §6 pressure-CRT / sparse positive-Laplace handoff and the claimed elimination of
all other inverse tests; the main deductions of §§2–5 were also re-derived.

**Verdict: ACCEPT-WITH-FIXES** (as a CONDITIONAL analytic reduction, careful-sketch level, at the pinned interfaces).
No claimed proof of ES or of any ES family; no major flaw found. Triage NULL is acceptable (see §5 below).

## 1. Coverage

Checked line by line (by hand, exponents to the stated orders):
* §1 interface algebra (`n₀=4A−1`, `x=AV`, credit/debt), parameter relations used later, `N(c)` as a function of c only.
* §2: identity `E_blacklist[…]=e^{−λN}`; (S)⇒(S−) constant; the role of `R_*` and the changed condition `log R_*=o(wδ)`.
* §3 proof of (2): tail deletion, Cauchy deletion of c-exceptions, the CRT transfer of SMOOTH §3 (6) from the
  independent model to actual c, dyad/unit-class reduction `Pq≡−1 mod D`, band and s counts, exceptional `n₀`.
* §4 at interface level only (the penalty substitution in QUADRATIC §5 (7)).
* §5 in full: Jensen tail, `o(M)` comparisons, Hölder with (C), `D^n` cancellation, reverse CRT comparison, maximizing-
  prefix reset.
* §6.1 in full: q-mark expansion with high marks dropped, `N≥N_low`, (5) from CROWD (7)+(RL₀) including the
  main-term identification, error bookkeeping, sign of the weighted Bonferroni truncation, BT step, SMOOTH (17) sum.
* §6.2 in full: the two cell-count bounds, small-cell argument vs `R_*`, low-prefix (3), the modified CROWD (5),
  Hölder on selected pairs, a-posteriori reset of `w I_high`, constants.
* Elimination claim: traced every use of (Q)/(MT), (A′), (B), the REFRESH grid bound `H(P)≪M(P)` and REFRESH (12)
  in SMOOTH `64dabdfcc` §§0–4 and REFRESH `d1473cfc5` §§0–4, and CROWD `c4ee8cc52` §§1–4.

Replayed numerically (scratch `mktemp -d`, one `uv` process, `ulimit -v 1e6`, <1 s):
* `H_a(z)−1=𝒟(z)−𝒟(a)−𝒟(z−a)` and `𝒟(z)−H_a(z)+1=𝒟(a)+𝒟(z−a)` (max error 9e−16); `H_a(z)−1≤𝒟(z)`; `H_a(z)≤z log 2`
  (gives `Δ≤100 log 2`).
* §5 Jensen constant: with avg `≥2+δ/2−o(δ)`, `((1−η)𝒟(avg)−I₀)/δ ≈ .325–.337` for `δ∈[10⁻³,.3]`, `η=δ/50`: `.30` holds.
* (S)⇒(S−): saving `3/32·T_*` (≥ the stated `κ=1/16`).
* Weighted upper Bonferroni `∑_{k≤2K}(−θ)^k C(N,k) ≥ (1−θ)^N`, all `N≤24`, `θ∈{.01,…,1}`, `K≤11` (also proved:
  Taylor remainder sign).
* §3 second moment of #P: per-unit-width exponent `min_x 2(2x+x²)−2log x = 3.742`, i.e. `L^{3.74+o(1)} ≤ L^{6+o(1)}`.

**Not checked:** QUADRATIC §§2–3,5 internals (so §4 is interface-only); the proof of CROWD §4 (6)–(7) and its RECIP §2
composite-modulus adaptation (load-bearing for §6, and CROWD itself has `Review: none`); the SMOOTH §3 / MESH §4 matrix
proof internals (only the model→integer transfer was checked); REFRESH/SMOOTH forward steps, launch, INTERSECT (9),
SIDESTEP (4), GRH/Hughes inputs; no attempt on (S), (C) or (RL₀) themselves; no priority check. No numerical test is
meaningful for the asymptotic statements.

## 2. Main deductions — what holds

**§2.** On `N<m−wδ/2`, `1<e^{λ(m−wδ/2)}e^{−λN}`; with `λ=δ/4`, `m(e^{−λ}−1)+λm ≤ mλ²/2 ≤ T_*/32` and `−λwδ/2=−T_*/8`,
so (S) gives (S−) with `κ=3/32`. Correct. The blacklist reformulation is an exact identity.

**§3.** Correct at the stated level. Points verified: (i) `Pq=4bs−1∈(2X_{i−1}S,8X_{i−1}S)` so the medium product lies in
two dyads once q and the band part are fixed, and in one unit class mod D; (ii) `S≤L^{.7}` so every prime of s is `<L`,
giving `exp(O(w^.7 log w))` s per non-exceptional `n₀`; (iii) the Cauchy deletion: `∑_exc K ≤ (X L^{−100}/E)^{1/2}
(L²·X L^{6+o(1)}/E)^{1/2}=O(XL^{−20})`, and `XL^{−20}=o(M)` since `M≥X L^{−.39−o(1)}`; (iv) the transfer replaces the
model weights `2/l` by actual CRT densities `ρ_g(l)/l≤2/l` plus `O(2^{100w}E/X_i)` over `p^{o(1)}` lists — legitimate
because the SMOOTH §3 count is a positive sum over prime lists with these weights. (v) Threshold:
`exp(O(w^.9))·w^{O(1)} < exp(w^.97)≤R_*`. One clarity point (F3 below): the per-list matrix count `exp(O(nw))` is used
only for rounding; the moment bound `exp(O(w))max(…)` is SMOOTH §3's total (there the tuple count **is** the matrix
sum `∏C(k_l,j)^n`, not an extra factor). If it were an extra factor, (3) would lose `L^{O(1)}=exp(O(w))≫R_*` and (2)
would fail; as written in SMOOTH it does not.

**§5.** Re-derived. Jensen tail: `I(u)≥I₀+.30δ`; cost `(X/E)e^{−wI₀−.3wδ+O(w^.6)}R_*` vs `M`: ratio
`D R_* exp(w(I−I₀)+B+O(σ)−.3wδ)` and every term is `o(wδ)` — this is exactly where the delta's `log R_*=o(wδ)`
is needed, and it suffices (both schedules: `wδ≥w^.99`). Hölder: `#c ≥ (X/E)exp(−(n/(n−1))(wΔ+B+O(σ)+o(T_*)))` with
`D^n` cancelling — I get the same; `wΔ/(n−1)=O(w^.9)=o(T_*)` since `T_*≫w^.98`. Reverse CRT gives
`w(I−Δ)≤3T_*+O(w^.6)`; the prefix/suffix identity is exact (replayed); Cauchy gives `I(u)≤I₀+O(δ)` with an absolute
constant. Sound given (S),(C).

**§6.1 (sparse estimate from (RL₀)).** This is the new load and it holds at the pinned CROWD interface:
* `N(c)−N_low(c) = #high hits − #primes of H ≥ 0`, so `e^{−λN}≤e^{−λN_low}` pointwise; the low avoidance weight is
  exactly `∏_{l low, l∤B₀}(1−θ1_{l|F_g(c)})`, `θ=1−e^{−λ}`.
* Even-order truncation is a pointwise **upper** bound for `θ∈[0,1]` (remainder `−θ^{2K+1}N!/(N−2K−1)!(1−ξ)^{…}/(2K+1)!≤0`),
  and the incoming q-mark expansion is nonnegative (REFRESH §4 "nonnegative q-mark expansion"), so combining a
  nonnegative class weight with a pointwise upper bound is legitimate; the signed terms then need an *asymptotic* for
  each `J(U)`, which (5) supplies.
* (5): summing CROWD (7) over the `ρ_g(d)` actual roots z and the `ρ_g(B₀U)` classes y mod `A=EB₀U` gives
  `(2X/E)Λ(B₀U)ρ_g(dl)/(dl)`; with l the **largest** prime of H the decomposition `m₀=dl` is unique, so the main term is
  exactly `(2X/E)Λ(B₀)Λ(U)∑ρ_g(m₀)/m₀`, independent of U. Required side conditions hold: `(d,AK₀)=1` (d has only high
  primes and q; A, K₀ only bank, band, low primes and `s<L`), `A,K₀≤Z₀`, `dAU₀≥MA/4≫2X` on boxes meeting the range,
  the cut `l>max prime(H/l)` is a difference of two initial segments, and CROWD's lists are uniform in `A,K≤Z,y,v`
  (union over `Z^{265}` parameters), so one (RL₀) serves every U. Exceptional d: `≤D₀Z₀^{−120}` of them, each `O(U₀)`
  per root and class. Total error `XZ₀^{−99}`, negligible against `M≥XL^{−O(1)}`.
* Main term: Bonferroni tail `≤((2+o(1))w)^{100w}/(100w)! ≈ L^{−290}`; low mass `=m−O(w^.98)`; BT at `q≍M/H` gives
  `(Lφ(K₀))^{−1}∑_HΛ(H)`; with SMOOTH (17) and `∑_s1/φ(4Ds)≪w^{O(1)}/D` this is precisely the RHS of (S) with error
  `O(T_{i−1}+w^.98+w^.6)=o(T_*)`. The full `1/L` is indeed retained (BT on the prime q), which (B₀) alone would not give.

**§6.2 (crowded reset).** Holds. `#H per (c,q) ≤ C(100w,O(w^.98))=exp(O(w^.98 log w))`; small cells total
`exp(O(w^.98 log w)+w^.97)=o(R_*)` exactly because of the `(log w)²` in `R_*`, and `log R_*=w^.98(log w)²=o(wδ)`. The
low-prefix (3) is a literal restriction of the SMOOTH §3 argument (low blocks form an initial segment; H fixed in a
cell fixes the dyad and the class `B₀m₀≡−1 mod D`). If `wΔ_low<log D` the pair has `≤exp(O(w^.98 log w))<R_*` labels:
contradiction, so the penalty equals `e^{−nwΔ_low(u)}` on selected pairs; monotonicity passes it to the union y, and
`exp(O(w))max(1,e^{nw(Δ_low(y)+h)}φ(D)^{−n})·e^{−nw max(Δ_low(u),log D/w)} ≤ D^{−n}exp(O(w))`. Hölder over large cells of
selected pairs (`C≥exp(w^.97)≥2n`), cells→c by `exp(wH_*(u))` (binomial bound, `O(1)` q): I reproduce
`#c≥(X_i/E)exp(−wΔ_low−wH_*−O(T_*))`. With `𝒟−H_a=𝒟(a)+𝒟(u−a)−1` (replayed) the high width costs `O(w^.98)=o(T_*)`, so
both nonnegative pieces are `O(T_*)`; hence `wI_high(u)≪T_*` (via `𝒟(a+y)≪1+𝒟(y)`), `I(u)≤I₀+O(δ)`, and the population
`≥(X_i/E)e^{−wI(u)−O(T_*)}` because `Δ_low+H_*≤I(u)+O(w^{−.02})`. Constants: previous ones enter only through
`T_{i−1}=o(σ_i)` (true in both schedules: SMOOTH `w^{α_{i−1}}=o(σ_i)`, REFRESH `T_{i−1}=σ_i/τ`).

**Elimination claim — verified at the pinned interfaces.** (Q)/(MT) appear only in SMOOTH §§5–8 (inverse rule),
replaced. REFRESH (A′) is used only in §3 (good-profile concentration (6)) and through (12) in the `K<2n` branch of §4;
MOMENT replaces both by the sparse/crowded split (§5) and, in §6, by (5)+(RL₀). (B) is replaced by (C) (§4) or by
(B₀)⇐(RL₀) (§6.2). CROWD's own one-tag dependence (its (1) for u via REFRESH §3, and REFRESH (12) in its §3) is
removed by the a-posteriori high reset and the `R_*` small-cell argument. The REFRESH single-tag grid bound
`H(P)≪M(P)` is not used. Remaining inputs are exactly those listed in §0 (forward supply via INTERSECT (9)/SIDESTEP (4),
GRH, Hughes internals, launch via MESH). So "(RL₀) suffices for both jobs, no separate one-tag hypothesis" is correct
**as a statement about inverse tests**; it is not a reduction of the whole iteration to (RL₀) alone.

## 3. Challenges / debate

1. *Is a one-tag test really gone, or relocated?* Relocated, honestly. (5) is a one-tag statement with up to `100w+2`
   extra low primes U — strictly more U than REFRESH's (A′) (`≤2w^.985`). It is free here only because CROWD's lists
   are uniform in `A≤Z` and the moving anchor l is a high prime. The note's wording "no separate one-tag hypothesis"
   is accurate; FRONTIER-level summaries should say "the single list test (RL₀) carries both".
2. *Strength of (RL₀).* Heuristically it has enormous room: expected #d with an actual root in its list is
   `≈∑ρ_g(d)|𝔈_d|/d ≤ exp(O(L e^{−6w^.98}))=p^{o(1)}` against the allowance `D₀Z₀^{−120}=p^{.05−o(1)}`. But it is a
   fixed-discriminant root-distribution statement with moduli `d≈p^{.05}` far below the discriminant `16pg`, outside any
   DFI/Hooley-type range; it encodes divisors of `c²+4pg`, `c≤2X`, in a very short range. Not a falsifier, but the
   label "open" is right and no route is suggested. I found no structural obstruction: small actual roots (`d|F_g(c₀)`,
   `c₀≤2X`) produce fluctuations `≤ω(F_g(c₀))≤L`, far below CROWD's per-(d,z,y) error allowance `U Z^{−110}`.
3. *Could (S) fail while (A′) holds?* (S) is an average negative exponential moment of a nonnegative count, implied
   by the model up to `o(T_*)` — weaker than (A′) in the direction needed. No inconsistency.
4. *Uniformity under adversarial cuts.* REFRESH lets `D_{i+1}` (= next E) and the key g be chosen after cuts. (5) is
   uniform because CROWD's lists depend only on p, g, the dyad and parameters `≤Z`, not on histories — fine, but the
   note does not say so (F2).

## 4. Required fixes (by location)

* **F1 §1 (parameter list).** Add `w^.98≤T_{i−1}=o(σ)` (used in §6.1 for `T_{i−1}+w^.98=o(T_*)` and in §6.2 for the
  constants), and note that `R_*` is pinned to `exp(w^.98(log w)²)` in §6 for both schedules.
* **F2 §6 opening / §0 Label.** State the quantifiers of (RL₀): at the one p, for every step i, every squarefree key
  `g≤L` (all possible `g|D`), every base dyad, uniformly over post-cut bank choices; lists as constructed in CROWD §4
  (history-independent). Also list MOMENT §§3,5 among §6's ingredients and flag that CROWD (7) (RECIP §2 composite
  adaptation) is load-bearing and unreviewed (`Review: none` in CROWD).
* **F3 §3 (transfer paragraph).** Say explicitly that the `exp(O(nw))` matrix count is used only for the rounding
  error, and that the moment bound `exp(O(w))max(…)` is SMOOTH §3's total in which the matrix sum is the main term;
  otherwise a reader can read an `L^{O(1)}` loss into (3), which would break (2).
* **F4 §6.1 error display.** The factor `·A` should be the class count `ρ_g(B₀U)≤2^{O(w)}` (the display is a harmless
  overcount; say so or correct it).
* **F5 notation.** Rename clashes: `J=nj` vs `J(U)`; `M` population (4) vs dyad `(M,2M]`; `K(c,q)` vs `K₀`; `Z(v)` vs
  `Z₀`; `H` (high product) vs `H_a,H_*`; `U` here vs CROWD's l-dyad `U`; `B,B₀,(B),(B₀)` (partly flagged in text).
* **F6 §0 Review.** Update `Review: none` to cite this file; keep "cross-review owed" until a second review covers
  §4/QUADRATIC and the CROWD (7) input.

Recommended (not required): in §6.2 say once that `Δ_low≤Δ` and that the SMOOTH §3 pivot argument restricts literally
to an initial segment of blocks.

## 5. Labels, scope, triage

Label CONDITIONAL on (S),(C) — or (RL₀) via §6 — plus the listed inputs: correct; nothing is PROVED beyond §3 (rel.
cited inputs) and the implications. Scope (fixed p, individually selected levels, no ES, no payment, no B2) is stated
and respected; F1–F4 screens present and appropriate. **Triage NULL** is defensible; at most the orchestrator may
update the FRONTIER §7 iteration sub-problem to "bounded-length fixed-p iteration conditional on the single list test
(RL₀) of CROWD §4 plus forward inputs; (A′), (B), (Q)/(MT) not needed" after F2 and a second review. **STATUS delta:
none** — agree.
