# REVIEW_HARMONIC_OPUSD — hostile cross-lab review of HARMONIC at `e42962d7c` (new §6 + §3 cap)

Reviewer: Claude Opus (review D), for Astra-authored work. Scope: `git show e42962d7c:notes/z131/HARMONIC.md`
and `git diff 0f176804f..e42962d7c` (note only: no scripts or data in the diff), read against
`git show daab2c924:notes/z131/COSINE.md`.

**Verdict: ACCEPT-WITH-FIXES** for §6 and the new §3 retention line. No CLAIMED proof, no major flaw, nothing
that changes a master file. Triage BARRIER-SCOPED (§6) and NULL (rest) agreed. Every fix below is about wording,
labels or scope. None changes a stated number.

## 1. Coverage

| item | depth |
|---|---|
| §6 statement, quantifiers over Γ, union bound, adaptivity | line by line |
| §6 count at fixed g: lists, GRH halving, avoidance factor, Bonferroni/rounding | line by line, against COSINE (2),(6) |
| §6 Mertens/cardinality split, j-convolution, Stirling → (8) | line by line, re-derived by hand |
| §6 savings: rounding of ρ, `e≤A₀−d`, `D_τ(ρ)≥D(v)−η`, both minimizations and decimals | hand + mpmath replay |
| §3 new cap `⌊L^{σ−D_τ(ρ)−.0001}⌋` and the distinct-b count in §6 bullet 2 | checked |
| §2 three-divisor `g^{−4/3}` bound | checked: layer decomposition, coprimality, determinant spacing, area product, truncation |
| §3 thinning (4),(5), Q- and s-multiplicities | checked by hand, constants not re-optimized |
| §4 gcd, coprimality of Q's, Cauchy–Schwarz to the third move under (6) | checked |
| §5 averaged-p calibration | **spot-checked only** (endpoint freezing, (7), large-gcd bullet, final exponent, Markov). The two-discard bullet and Bonferroni union-mass paragraph were not re-derived. |
| COSINE inputs (§§2–3,5), CORREL, Hughes adaptation, GRH | taken as given (reviewed elsewhere) |

Replay: `uv run --with mpmath` script in a `mktemp -d` scratch directory, 40-digit precision, run in under 5 s.

## 2. §6: the main deduction, re-derived

**Population and relaxation.** The actual condition is `n | c²+4pg`. Since `n<p`, `(n,4pg)=1`, this forces `−pg` to be a
nonzero square at every prime of n, in particular at its M-primes. So the §6 predicate is a genuine *necessary*
condition for any notion of "g serves (b,s)" in §§1,3,4, including arrival, the root-size test and non-M primes. The
§6 population (selected b-profile in M′, F block profile, `⌊ρw⌋` M-primes of n disjoint from F, s in the dyad)
contains the §3 pairs and the §4 representatives. Simplicity of n's M-primes is dropped, which only enlarges the set. ✓

**Quantifiers.** The bound is `#{(b,s): ∃g∈Γ} ≤ ∑_{g∈Γ} #{(b,s): g works}`. Each summand is a deterministic count, and
the total depends on Γ only through `|Γ|` and the support of each `g∈Γ`. So Γ may be chosen arbitrarily and after
seeing the population, as stated. "Choosing the correction anew" is covered because the predicate quantifies over all
`g∈Γ` that divide b. ✓

**Fixed-g count.** Line by line:
- `g|b` costs `1/g`. The `g`-primes `≥L²⁰` have reciprocal mass `≤ w L^{−20}`, so omitting them from the avoidance costs nothing.
- The avoidance mass is `tw` (b in M′) + `τw` (n in M) + `τw` (F in M). The classes are disjoint: `r|b` excludes `r|n`
  and `r|F` at odd `r≠p`, and n–F coincidences force `r|1+64ps²`, which has `O(L)` primes. This gives `L^{−t−2τ}`.
- n-list mass `τw/2+o(w)`: `(−pg/·)` is a character mod `4pg`, nonprincipal because `p‖` its modulus. Under GRH,
  `∑_{r≥L²⁰}χ(r)/r ≪ log²(4pG_*)/L^{10} = o(1)`, which is better than the `o(w)` claimed. F-list masses as in COSINE.
- Stirling:
  - `L^{−t}((t+u)w)^{vw}/(vw)! = L^{−d+v log(1+u/t)}`;
  - `L^{−τ}(τw/2)^m/m! = L^{−D_τ(ρ)−ρℓ}`;
  - `L^{−τ}∏(h_iw)^{m_i}/m_i! = L^{−I}`.

  Summing over the dyad of s gives (8). ✓
- Sanity check: with `u=t` (no restriction on g) the same computation gives `2^{vw}·2^{−m}` times the base count. That
  is exactly the expected number of (pair, admissible g) incidences from COSINE's rank-nullity count. ✓

**The split of `∑1/g`.**
- Below `exp(L^u)`: every prime is in `[L²⁰,exp(L^u)]⊂M′`, with mass `≤uw` (it is `uw−log(20w)`), so the sum is
  `(uw)^j/j!` with no use of Γ.
- Above `exp(L^u)`: the sum is `≤|Γ|e^{−L^u}=exp(L^δ−L^u)`, smaller than every power of L. The other factors are `L^{O(1)}`, so this regime is negligible. ✓
- The convolution `∑_j (uw)^j(tw)^{vw−j}/(j!(vw−j)!) = ((t+u)w)^{vw}/(vw)!` is exact. ✓
- Rounding: moduli `≤G_*·exp(O(wL^τ))=p^{o(1)}`, and the number of (list, Bonferroni subset, residue) terms per g is
  `p^{o(1)}`. The number of g summed is at most `|Γ|` (above the threshold) or the number of candidates below
  `exp(L^u)`. Both are `p^{o(1)}`. ✓ (The note justifies this only by "`G_*=p^{o(1)}`": see fix F4.)

**Savings.**
- Exponent(8) − κ = `−ρℓ+e+v log(1+u/t)`.
- Rounding gives `ρ ≥ v−(e+.0005)/ℓ−.0001`, so `ρℓ ≥ vℓ−e−.000569`. ✓
- With `e ≤ A₀−D_t(v)+o(1)` the κ-saving is `≥ 2D_t(v)+v log(2t/(t+u))−2A₀−.00057`. This is minimized at
  `v=√(t(t+u)/2)≈.578`, which lies inside COSINE's `(.45,.77)` anyway, and the minimum is `2t−√(2t(t+u))`. ✓
- β-saving: exponent `−β−(8) = −e+.002+D_τ(ρ)−v log(1+u/t)`, using `σ=ρℓ−.002`.
  - `D_τ(ρ)−D(ρ) = −η(1−ρ) ≥ −η`, as replayed (worst case `−6·10⁻⁸` on `[.4,.8]`).
  - `D` is decreasing on (0,1) and `ρ≤v`, so `D_τ(ρ)≥D(v)−η`.
  - The minimum over v is at `v=√(t+u)`, giving `1+t−2√(t+u)`. ✓

Replayed decimals:

| claim | exact | needed | largest admissible u |
|---|---|---|---|
| κ-saving at u=.5151 `> .0034` | .0034814 | `>.003` for `XL^{κ−.003}` | u < .51603 |
| β-saving at u=.0241 `> .0029` | .0029362 | `>.002` for `XL^{−β−.002}` | u < .02484 |
| unminimized forms (grid in v) | agree with closed forms to 1e−9 | | |

Both thresholds are therefore valid, with honest but thin margins (~1.5×10⁻⁴ and ~3×10⁻⁵ in u-space). They rely on the
exact constants `A₀=.01933` and `.00057`. A later change to COSINE's A, rounding step or `σ` offset would need §6
re-run.

**Comparisons with the actual supply.**
- Bullet 1: `XL^{κ−.003} = o(XL^{κ−.0002})`, and also `o` of the `≥XL^{κ−.0003}` representatives. Representatives are
  distinct (b,s) because there is one (c,g) per (b,s). ✓
- Bullet 2: distinct b among the representatives number at least `XL^{κ−.0003}/L^{σ−D_τ(ρ)−.0001} = XL^{−β−.0002}`.
  This uses the new cap. Served b number at most the served pairs, `≪XL^{−β−.002}`. ✓
- The new §3 cap is compatible with COSINE: `J L^{−D_τ(ρ)−.00005} ≥ L^{σ−D_τ(ρ)−.0001}` eventually for the dyad `J≍L^σ`.
  It gives `XL^{κ−.0001}` pairs before HARMONIC's extra restriction and deletions, so §1's `XL^{κ−.0003}` still holds. ✓

## 3. Challenges and debate

**C1 (main, interpretive). What §6 actually blocks.**
- Bullet 1 bounds the served fraction by `L^{−.0028}`. That is "1−o(1) missed", but it is only a log-power loss.
- Every downstream use in this lane tolerates log-power losses. For example, §4's Cauchy–Schwarz against `O(XL^{−.163})`
  exceptions would just move the (6) budget by ≈.006.
- At `|Γ|=exp(L^{.515})` a Γ-restricted sub-supply of size `XL^{κ−.003}` is therefore *not* excluded, and it is not
  useless.
- Conversely, paying for g by cardinality is only affordable when `|Γ|≤L^{O(1)}`. In that regime the same proof, with
  any fixed small u, gives a much stronger bound. Replay: the κ-saving is `≥ 2t−√2·t−2A₀−.00057 = .3117` as `u→0`
  (.3046 at u=.01), and the β-saving is `≥ 1+t−2√t−A₀+.002−η = .0338`.
- So the closing sentence ("cannot simply erase the cost of summing corrections while retaining this supply") is true
  but undersold where it matters and oversold where it doesn't. Fix F1.

**C2 (scope). Γ is global.**
- The theorem fixes one collection for all pairs at p. It says nothing about palettes `Γ_c` per terminal c, or `Γ_b` per
  b.
- A per-c palette is exactly what §4's collision problem would want, because it bounds `R(c)`. §6 gives no information
  about it.
- The last paragraph's "counting a different statistic" gestures at this. It should be explicit. Fix F2.

**C3 (label).**
- The upper bound (8) and both savings are PROVED relative to GRH (for one character per g, plus the F-lists), CRT,
  Mertens and Stirling, together with the *parameter relations* of COSINE §§2–3 (`d+e≤A+o(1)`, ρ-rounding, σ). They do
  not use Hughes, CORREL or COVER.
- The "misses 1−o(1) of the actual pairs/b" conclusions need the §1/§3 lower bounds, which rest on the full stack.
- "PROVED rel. the same profile and GRH inputs" blurs the two. Fix F3.

**C4 (not a flaw).** The predicate tests only M-primes and ignores arrival and root size. The true served set is
therefore smaller, and the bound is conservative.

**C5 (§§2–4, unchanged in this diff, spot-checked).**
- §2:
  - The layer decomposition gives `(x_i,y_i)=1`. A prime in both `x_1` and `y_1` would need both `e₁>e₂,e₃` and
    `e₂,e₃>e₁`.
  - Distinct A's give distinct fractions in one unit class.
  - The pairwise determinant gives `Z_iZ_j≫g`, and the ordered chain gives `Z₁Z₂Z₃≥(x₁y₂)(x₂y₃)≥g²`.
  - The two largest areas have product `≥(Z₁Z₂Z₃)^{2/3}`. Truncation at g is safe because the middle area is `≥g^{1/2}`.
  - The final exponent `7+6log2≈11.16<12` is correct. ✓
- §3:
  - The Markov bound `X^{.1a}=L^{100}` is correct.
  - The `exp(o(w))` multiplicities for Q and s hold since `t=w/√log w`.
  - Charging groups of ≥3 to triples needs a factor `L^{o(1)}` for repeated Q. It is included.
  - `∑g^{−4/3}≪H₀^{−1/3}=exp(−w^{3/2}/3)` beats every power of L. ✓
- §4:
  - `gcd(n₁,n₂) | 4p(g₁−g₂)`, and the gcd is prime to 4p. `Z>G_*` eventually.
  - The Cauchy–Schwarz surcharge `√(XL^{−.163}·XL^{2κ+.16})=XL^{κ−.0015}` is correct. ✓

## 4. Required fixes (by location)

- **F1 (§6 closing paragraph, and §0's §6 Result line).**
  - State the quantitative content: at `|Γ|≤exp(L^{.515})` the served share is `≤L^{−.0028}`, a log-power loss that
    does not by itself exclude a Γ-restricted sub-supply.
  - Add the small-palette corollary: for `|Γ|≤L^{O(1)}`, which is the regime where cardinality payment is affordable,
    served pairs number `≪XL^{κ−.30}` and served b number `≪XL^{−β−.03}`. The proof is the same with fixed small u.
    The replayed constants are .3046 at u=.01 and .0338 as u→0.
  - Alternatively, explicitly scope the barrier to "positive fraction" only.
- **F2 (§6 statement or closing).** Say that Γ is a single global collection at p. Palettes depending on c, b or s
  (in particular a bound on `R(c)`) are not addressed.
- **F3 (§0 §6 Result/Label).** Split the label:
  - bound (8): PROVED rel. GRH, CRT, Mertens, Stirling and COSINE §§2–3's parameter relations;
  - "misses 1−o(1) of the actual pairs/b": rel. the §1/§3 supply (full COSINE/CORREL/Hughes/GRH stack).
- **F4 (§6 proof, rounding sentence).** Justify the total rounding error by *both* the moduli size (`G_*=p^{o(1)}`)
  *and* the number of g summed (`≤|Γ|`, or the candidates `≤exp(L^u)`, both `p^{o(1)}`).
- **F5 (notation, minor).**
  - `t` means `⌊w/√log w⌋` in §3 but `.599` in §§5–6.
  - `A₀` is also COSINE's FLIP tail constant `A₀=100`.
  - Rename one of each, or flag the clash.
- **F6 (minor).** In §6, record the admissible-u thresholds (`u<.5160`, `u<.0248`) or the thinness of the margins, so
  that a future change to COSINE constants triggers a re-check.

## 5. Not checked
- §5's two-discard bullet and the Bonferroni union-mass paragraph, beyond the spot-checks above.
- All COSINE/CORREL/COVER/Hughes inputs.
- The DENSE lifts in (1).
- GRH's Lean check.
- No numerics beyond the §6 constants.
