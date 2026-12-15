# REVIEW_FREE — cross-lab hostile review of z110 programme FREE (`notes/z110/FREE.md`)

Reviewer: RFREE (Claude; the author lane FREE is Astra/GPT). Independent reviewer, not an author. Base `8167c131b`.
Scratch (untracked): `.pi/side-agents/campaign-z110/RFREE-scratch/`. Live feedback channel: `FREE.review` in the campaign directory.
**ES remains open. Nothing reviewed here proves or disproves ES or λ(p) ≤ 3 at a prescribed prime.**

## 0. Coverage table

| pin | author SHA | scope reviewed | verdict |
|---|---|---|---|
| R1 | `de465d5c6056a4a7fe170186f3ed919593096b3f` | `notes/z110/FREE.md` §§0–6 (full), `scripts/z110_free_profile.py`, `scripts/z110_free_screens.py` | **ACCEPT** as PROVED rel. the stated inputs; no MUST; SHOULD W1–W6 |
| R1b | `04a4378be15f268a7f4e018a1cbc4e1f4ddcebf4` | docs-only diff vs R1 (`notes/z110/FREE.md`, +10/−8; scripts unchanged) | **ACCEPT**; W1–W6 incorporated, no open item |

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
