# REVIEW_FREE — cross-lab hostile review of z110 programme FREE (`notes/z110/FREE.md`)

Reviewer: RFREE (Claude; the author lane FREE is Astra/GPT). Independent reviewer, not an author. Base `8167c131b`.
Scratch (untracked): `.pi/side-agents/campaign-z110/RFREE-scratch/`. Live feedback channel: `FREE.review` in the campaign directory.
**ES remains open. Nothing reviewed here proves or disproves ES or λ(p) ≤ 3 at a prescribed prime.**

## 0. Coverage table

| pin | author SHA | scope reviewed | verdict |
|---|---|---|---|
| R1 | `de465d5c6056a4a7fe170186f3ed919593096b3f` | `notes/z110/FREE.md` §§0–6 (full), `scripts/z110_free_profile.py`, `scripts/z110_free_screens.py` | **ACCEPT** as PROVED rel. the stated inputs; no MUST; SHOULD W1–W6 |
| R1b | `04a4378be15f268a7f4e018a1cbc4e1f4ddcebf4` | docs-only diff vs R1 (`notes/z110/FREE.md`, +10/−8; scripts unchanged) | **ACCEPT**; W1–W6 incorporated, no open item |
| R2b | `6b9377994e72cdbc28d5ef93a518047a1e68ae1e` | docs-only diff vs R2 (`notes/z110/FREE.md`, +6/−6; scripts unchanged) | **ACCEPT**; V1–V4 incorporated, no open item |
| R2 | `be7acf8b4220baf2cf709d22a2f0c999e385b285` | §0 change, new §§7–8 (full), `scripts/z110_free_cube.py`; §§1–6 and R1 scripts unchanged | **ACCEPT** (PROVED elementary; prime-carrier sharpness CONDITIONAL on Schinzel H); no MUST; SHOULD V1–V4; triage NULL/METHOD-CX agreed |

Ancestry `8167c131b → de465d5c6` verified (`git merge-base --is-ancestor`); scoped diff is exactly the three files above.

## 1. What is claimed at R1 (exact statement)

`J(p) = min max(U,V)` over positive `U,V` with `a ≡ U/V (p)`, `χ(a) = −1`, `r(p/a) ≤ 3` (HJ length). **Theorem.** For each fixed
prime `q ≥ 11` and each fixed `0 < κ < 1/3` there are infinitely many primes `p ≡ 1 (840)` with least quadratic nonresidue
exactly `q` and `exp((log p)^κ) < J(p) < ∞`. Label PROVED rel. `notes/z79/WILD_ES.md` §§9.2–9.3 (avoidance minorant and
clean-scale or (G) prime transfer, with their analytic inputs) and the finite §2 computation. §6: a corollary on
parallel "record splice" rounds started from positive height `≤ C exp((log p)^b)` (heights at most cube per round).
Not claimed: anything at a prescribed `p`; signed heights; uniformity in `q`; ES.

## 2. Pre-pin interaction (live claims 20:10–20:25 UTC)

* The first live plan (sign-preserving record splices / endpoint projection graph, "no closed component") was answered
  with a prime falsifier found by the reviewer: **`p = 311 ≡ 7 (8)` has `λ(311) = 4`** (no nonresidue of HJ length ≤ 3;
  C++ and separate Python agree), so the projection graph there is a sink-free closed component with no hit. Composite
  Jacobi falsifiers with least prime factor ≥ 11 up to `2·10⁵`: `551, 34751, 48191, 146471, 171071` (all `≡ 7 (8)`).
  Any reachability lemma must use `p ≡ 1 (4)`/`(8)` in a named step. The author accepted this and makes no graph
  existence claim (note §6 records it).
* Reviewer replay of the author's EVIDENCE line: all 556 primes `p ≡ 1 (8)`, `p ≤ 20000`: every negative slope reaches
  length ≤ 3 by projection edges (independent engine). Null control: the same holds for semiprimes `n = pq` (factors ≥ 29,
  `n ≤ 14000`, three quadratic characters, 1902 instances, 0 failures), so reachability is generic connectivity and is
  not evidence beyond `λ ≤ 3` itself. EVIDENCE only.

## 3. R1 verification

### 3.1 By hand (every displayed step read and recomputed)

* §1: records = sail points; a reduced positive `(V,U)` with `UV < p` is a record; on a sail with ≤ 3 records it is
  `(1,a)`, `(a*,1)` or the middle record, giving D at `m = U` or `V` (incl. length 2, `u = 1`) and P at `m = UV`
  (`p + U + V = tUV`). Signs: `χ(m) = (p/m_odd)` at `p ≡ 1 (8)`. Height bound `< √T` makes every modulus `< T`. Correct.
* §2: at `π = 1` off `q` a match needs odd `a = v_q(m)`; D: `u = kM−1`, `(m+1)/u = lM−1`, `klM − k − l = Q`; P:
  `x = QA`, `y = B = kA−1`, `(QA+1)/B = lA−1`, `klA − k − l = Q`; class `π_q ≡ 1 − kD₀ (Q)`. Count
  `≤ 2Σ_{k ≤ 1+√(Q+1)} τ(Q+k)`; reviewer bound `2√Q ln Q + 8.35√Q + 4 ln Q + 12.7 ≤ 3√Q(ln Q + 4)` for `Q ≥ 121`; the
  geometric tail formula is exact; `q ≥ 10⁴`: tail-from-1 mass `≤ 0.3964 < 1/2`. Correct.
* §3: pin cost `≤ YL`; live-atom parametrizations; `F ≥ klM/6` (minimum ratio `1/4` for `M ≥ 2`, `1/6` at
  `(k,l,M) = (2,3,1)`); both residues prescribed mod `Q`. Correct.
* §3.1 (2): D case actually gives `d^{−1/4}`; P case first branch `d^{−0.4}` via (3), second branch (`j = (As+1)/B`,
  `t = (r+j)/A`, spacing `≥ j·d/h²`) gives `d^{−0.1}`. The hypothesis `(d,A) = 1` is automatic from `A | Br+1`, `d | r`.
  Correct.
* §3.2: `2^{ω(w)} ≤ 9^{2/3}·Σ_{v|w, v≤X} 8^{ω(v)}` (and `65^{1/3} > 4` for the Cauchy variant); content of `F` in `M`
  divides `(k,l)²`; smooth Euler products with `M^{2α}`; P weighted sum reduces to
  `Σ τ(z)²τ(z+1)[z_Y(z+1)_Y]^{2α}/z`. Tails `M > H`, `ω(n) > L^δ`, `Q > H` are super-polynomially small. Correct.
* §4: expected mass `≪_q L²W(H)`; the three deterministic load bullets are uniform for all primes `ℓ ∈ (Y, T)`
  (`L·(log ℓ)^C/√ℓ` and `(log ℓ)^C ℓ^{−0.09}` are decreasing beyond `Y`); the fourth bullet sums over all `ℓ` in
  expectation (`≤ O(log H)` incidences per tuple, `d = Q` saving `Y^{−0.001}` vs `η ≍ L^{−ε/100}`, `ε < 1/20`). Markov
  bookkeeping is consistent. Correct.
* §5: checked against the text of `notes/z79/WILD_ES.md` §§9.2–9.3: only primes `> Y` are free; absolute atom moduli
  `< T`; `x_E ≤ load ≤ η = (3/4) log β ≤ 1/4`; `n₀ < T²`; `log D ≪ L(L+S)`; the clean-scale estimate (4) there is a sum
  of absolute values over all primitive characters of conductor `≤ U`, so it is blind to the pinned residue values;
  terminal `p ≡ −2 (T)`, `T ≡ 7 (8)` prime gives the interior word `[[ (p+2)/T, (T+1)/2, 2 ]]` with `χ(T) = −1`; least
  nonresidue `q` by reciprocity from the pins (`q ≥ 11` is what keeps `p ≡ 1 (840)`). Correct relative to z79.
* §6: each record coordinate of a slope of height `h` (`h² < p`) is `≡ N/D` with `N ≤ h²`, `D ≤ h`; a ratio has height
  `≤ h³`; the round count follows. Correct; it is conditional ("if it is reached") and for positive coordinates only.

### 3.2 Independent computations (reviewer-coded; untracked scratch `RFREE-scratch/R1/`)

| check | engine | result |
|---|---|---|
| §2 margins, all primes `11 ≤ q < 10⁴` | `marginB.cpp`: ordered loop over `(k, D₀)` with `(kD₀−1) | (Q+k)`, natural-log tail in long double | 1225 primes, all positive; min margin `0.0444` at `q = 11`; level-1 survivor counts equal the author's for every `q < 60` |
| parametrization (1) | `directA.py`: bad `q`-classes from the D/P atom definitions directly, `h ≡ 1 (M)`, Jacobi filter; no use of (1) | equal to `profile.bad ∩ nonsquares` for 13 primes at level 1 (complete `M ≤ (Q+1)(Q+2)` range for `q ≤ 23`) and `q = 11, 13` at level 3 |
| §1 exclusion | `atomcheck.py`: all positive reduced reps, height² `< p/2`, of negative ≤3-words, primes `p ≡ 1 (8)`, `p < 6000` | 3908 reps (1018 + 1018 + 1872 middle), each caught by a signed D or P atom |
| §§2–3 pins at small scale | `pincheck.py`: `q = 11, 13`, `T ≤ 12000`, `π_q` sterile at levels 1, 3, `p ≡ 1` pinned at `ℓ ≤ Y` | no fully pinned live atom; `S ≈ 19–28 < L²` |
| (2) sanity | `box.py`, `Z = 400`, 45 prime powers `d` | both sums decay about like `1/d` (no counterexample to `d^{−1/10}`) |

Same-engine replay: both author scripts rerun at the pin; outputs identical to the note
(`primes 1225 depths [(1, 1217), (3, 6), (5, 2)] minimum bound, q (Fraction(166, 12167), 47)`; screens table).
Not independently re-derived: `notes/z79/WILD_ES.md` §§9.2–9.3 themselves (read, hypotheses matched; previously
Opus-reviewed, unrefereed) and their analytic inputs (Montgomery density, Landau–Page, or Gallagher (G)).

### 3.3 Screens F1–F4, novelty, §0

F1–F4 table replayed (diagnostics only, not theorem inputs). The theorem is a lower bound at *selected* primes, so T1,
numerator-8 and composite screens do not bind it; the note says so. §0 block present; label "PROVED rel." is accurate;
comparison with z79 HJ3 (one-sided `A_min`, no fixed `q`) and z86 §4A (qualitative, `q ≥ 83` or `73`) is accurate
(`J ≤ A_min`). No external priority claim is made; none was checked.

### 3.4 Required/requested fixes at R1

No MUST. SHOULD:
* **W1** STATUS delta quantifiers: write "for each fixed `κ < 1/3`, infinitely many `p`"; present it as a sharpening of the
  existing z79 `A_min` clause of the §1D row (z79 keeps exact `A_min = f` and every admissible `f` rel. (G)).
* **W2** §3.1: state that `(d,A) = 1` is automatic; **W3** §2: say that (1) is in `(k,l,D₀)` with `D₀ = A` in case P
  (so `M` reaches `(Q+1)(Q+2)`).
* **W4** §5: one sentence on why z79 (6) applies (absolute moduli `< T`; no free digit at `ℓ ≤ Y`).
* **W5** §0/§6: explicit limitations and next-step/retirement line; triage RECORD vs BARRIER-SCOPED is the
  orchestrator's decision (this is an obstruction to bounded or polylog positive-height selection, not progress on
  `λ ≤ 3`).
* **W6** cite this report for the independent §2 engine.

## 4. Later pins

### R1b `04a4378be15f268a7f4e018a1cbc4e1f4ddcebf4` (supersedes R1 as integration pin; documentation only)

Ancestry `de465d5c6 → 04a4378be` verified; `git diff --check` clean; scripts byte-identical to R1, so §3.2 coverage carries
over. Recheck of fixes: W1 (quantifiers "for each fixed q ≥ 11 and fixed κ < 1/3, infinitely many p"; delta now
*sharpens* the z79 `A_min` clause and retains z79's prescribed-endpoint result) — done; W2 (automatic `(d,A) = 1`) — done;
W3 (`D₀ = A` in P, example `A = Q+2`, `B = Q+1`, both `k` and `l` counted) — done and correct (`k = l = 1`);
W4 (absolute moduli `< T` for P, no free digit at `ℓ ≤ Y`) — done; W5 (Decision paragraph: retire bounded-depth positive
splicing; silent on signed heights) — done, labelled Assessment; W6 — done. One new mathematical sentence:
"`√T ≤ J(p) ≤ T`; the least ordinary good denominator is `T` itself by the D exclusions" — correct (D atoms exclude
every signed `u | m+1` at every `m < T`, both orientations; `a = T` is an interior word). Verdict: **ACCEPT**.

### R2 `be7acf8b4220baf2cf709d22a2f0c999e385b285` (§§7–8: cubic shots, dual chart, weighted pentagon)

Ancestry `04a4378be → be7acf8b4` verified; `git diff --check` clean; diff = `notes/z110/FREE.md` (+70/−1) and the new
`scripts/z110_free_cube.py`. Pre-pin: the reviewer had already confirmed the then-prospective sign law numerically and
pointed out the identification with the Type I `c = 1` slice and the falsifier `p = 2521` (`FREE.review` 21:17).

**Claims.** (i) For `n ≡ 1 (4)`: bijection between cubic shots `(s,m)`: `s` odd, `m | s³+1`, `x = (n+m)/s ∈ 4ℕ`,
`(m,n) = 1`, and pairs `(y,d)`: `y` odd, `(n,y) = 1`, `d | n³+y³`, `d ≡ −n² (4y)`. (ii) `s ≪ n⁴`; at hard primes
`s ≤ p⁴/11 + O(p³)`; `p⁴/19 + O(p³)` for prime `s` at `p ≡ 1 (840)`; sharp on prime progressions for unrestricted odd `s`
(Dirichlet), for prime `s` CONDITIONAL on Schinzel H. (iii) Five-slot law: for `d·a·t = n(a+t)+1`, `x = dt−n`,
`y = da−n`, `n ≡ 1 (4)`: `(d/n) = −1` iff one of `a,t,x,y,d` is `≡ 0 (4)`. (iv) Only `4 | d` pays (Type I, `c = 1`);
at `p = 2521` there is no pentagon with `4 | d`. No ES claim.

**By hand.** `4/n = 1/K + 1/Y + s³/Y` and its integrality criterion `s² | x`; the unit condition at primes via
`(s/p) = (−m/s) = (s/m) = (−1/m) = −1` (which is also the T1 step: no shots at odd squares); every identity of §7.1 in
both directions including the two round trips; the height argument (`x ≥ y ⇒ y ≤ 4n`, else `c = 1`, `b = 2`, `y = n+1`;
formula (9); symmetric case `s ≤ 16n² + n³ + n`); `y = 1 ⇒ d ≡ 3 (4)`, `3, 7 ∤ p³+1` on 𝔐, so `d ≥ 11`; `d = 11`,
`p ≡ 1 (5) ⇒ 5 | s`; Schinzel admissibility (irreducibility through `X⁴+X+1` mod 2; unit values of `S` at `2,3,5,7,d` in
both progressions; degree-five product at the other primes); the reciprocity formula
`(d/n) = (−1)^{D+U+DU}(2/d₀)^ν[(2/n)(2/y₀)]^δ` and all parity cases of the five-slot law. All correct.

**Independent computations** (reviewer-coded, scratch `RFREE-scratch/R2/`):

| check | result |
|---|---|
| `shots.py`: brute force of all shots from the divisors of `s³+1`, `n = 5, 9, 13, 17, 21, 25, 29`, `s` up to at least twice the largest dual `s` for `n ≤ 21` (60000 at `n = 29`), against the dual enumeration through the two cases `y ≤ 4n` / `x ≤ 4n` | equal sets (5, 0, 7, 16, 3, 0 shots; 15 of 16 in range at 29); nothing beyond the dual list; none at the squares 9, 25 |
| `pent.py`, `pent2.py` (before the pin): all pentagons with `a ≤ t` | law exact on 18020 + 19627 pentagons at primes `≡ 1, 5 (8)` below 6000, exactly reversed at primes `≡ 3 (4)`; among the 556 primes `≡ 1 (8)` up to 20000 only 2521 has no pentagon with `4 | d`; counts (67, 13, 0) there agree with the author's |
| sharpness examples | `p = 33769, 135409, 440329` (`d = 11`) and `p = 300721, 1210441, 3636361` (`d = 19`): shot identities in exact rationals, `d·s/p⁴ = 1.000000`; `p = 4201 ≡ 1 (840)`: `5 | s` |

Same-engine: `scripts/z110_free_cube.py` replayed in a clean export of the pin; output identical to the note
(36 matches; (27953, 15800, 3675); 2521 → (67, 13, 0); 3361 → (78, 23, 8)).

**SHOULD.** V1: the proof of `s ≪ n⁴` does not use `4 | x`; with `d ≡ −n² (y)` the chart covers all shots and gives
`s ≤ n⁴ + O(n³)`, attained at `y = d = 1` (brute force without the 4-condition: max `s = 681` at `n = 5`, `28913` at
`n = 13`, both `(n²+1)² + n`). So the improvement over `notes/z81/CAP_ZERO.md` §6's `p⁶` is not tied to the
4-divisibility; reword the comparison, or state that the unrestricted statement is not claimed. V2: in the five-slot
proof "a, t ≡ 1 (4)" holds only in the subcase `x ≡ y ≡ 2 (4)` where it is used. V3: `notes/z85/CAP.md` §0 does not
define "linked cap-one packet"; cite the capped-relaxation definition and name the denominator carrying `rad r`.
V4: record the R2 triage and "STATUS delta: none" for §§7–8 in the §0 block.

### R2b `6b9377994e72cdbc28d5ef93a518047a1e68ae1e` (supersedes R2 as integration pin; documentation only)

Ancestry `be7acf8b4 → 6b9377994` verified; `git diff --check` clean; scripts byte-identical to R2. Recheck: V1 — the
note now states `s ≤ n⁴ + O(n³)` for all positive `n, s, m` with `m | s³+1`, `s | n+m` (no unit, parity or
4-condition), attained at `y = d = 1`, `x = n²+1`, `s = x²+n`, `m = xs−n`. Rechecked by hand: the forward algebra needs
only `(s,m) = (s,b) = 1`; in the height step `b | 2` gives `y = n + 2/b ≤ n+2` (resp. `x`), contradiction for every
`n ≥ 1`; `d ≤ n³+y³` from `m'd = y³+n³`; the extremal family satisfies `sc ≡ 1 (n)` because `x ≡ 1 (n)`. It agrees with
the reviewer's brute-force maxima 681 (`n = 5`) and 28913 (`n = 13`). V2 (wording of `a, t ≡ 1 (4)`), V3 (the
definition is in `notes/z85/CAP.md` "## 0. What is improved"; `s` divides `K` and `Y`), V4 (R2 triage METHOD-CX / WAVES
only, STATUS delta none for §§7–8 in the §0 block) — done. §0 Review line is accurate. Verdict: **ACCEPT**.
