# Review B of z133 MATCH (`notes/z133/MATCH.md` at `b93aa04de`)

Reviewer: Opus 5.5 (Claude), independent hostile cross-lab review of Astra work. Base `64dabdfcc`; the diff
`64dabdfcc..b93aa04de` touches only `notes/z133/MATCH.md` (109 lines, no scripts or data).

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error and no CLAIMED proof. The fixes concern the order of
quantifiers in §0, label completeness, presentation of the Type II injection, one missing citation in the orientation
paragraph, and a sentence on non-sharpness. **Triage:** BARRIER-SCOPED is right. Give it one FRONTIER §6 line, merged
with the HINGE §6 / RELEASE next-credit line, root cause "fixed-p supply rarity of cheap next lifts". STATUS delta none.

## 1. What I checked and how

| item | coverage |
|---|---|
| §1 setup, identity (1) and its Type I analogue, `kh=v+dz²` / `v+pdz²` | by hand, and replayed |
| §1 II: `nk=p+4Fd²z²`, `nv=ph+dz²`, `n∣4pFh²+z²`, three-product injection, (2) | line by line, and replayed |
| relabelling of the two p-slots at z=1 | by hand: the swap `d↔v` keeps h and gives `A′=Fv` |
| §1 I: `kl=1+4Fd²z²`, `A∣N(r)`, split condition on r, R-range, F-sum, `F>L²` branch | line by line, and replayed |
| §2 inert mass `s≥w/2−O(log w)` | by hand (nonprincipal since odd, upper bound on `L(σ,χ)` only); numerical sanity |
| §2 (5), deletions, profile probability, W-moment, `Δ≤I` | line by line at the level of exponents and error magnitudes; W-moment compared with FLIP §3.1 |
| §3 application to HUB §5, the old slot `pH`, `v=p^{.95+o(1)}`, the row-2 c-count | against HUB §§1,2,5 |
| orientation paragraph `4jy−1∣1+64pej²` | by hand, and replayed |
| comparisons: FORCE §1, HINGE §6, FREE §0, RELEASE §0 | against the sources (§0s and the cited sections only) |

**Replays.** All in a `mktemp -d` scratch directory, uv, `ulimit -v` ≤ 2 GB, one process, each under 90 s; the
scripts are not committed.
* **Lifts.** I brute-forced every direct `k≡3 mod 4` below p, every `F∣x`, every `d∣x/F`, and `z≤6` (primes
  10009, 30089, 50021) or `z≤4` (six Mordell-class primes 20161…21529).
  * Type II: all 2,108 lifts satisfy the identities, the reconstruction of `(C,A)` from the minimal pair, and the bound
    `pair product³≤C²`.
  * Type I: all 1,974 lifts satisfy (1-I), `A∣N(r)` with `r=min(k,l)` and `r≤2Az/√F+1`, and `(−F/t)=1` at every odd
    `t∣r`.
  * Zero failures in both.
* **Injection.** For `Y=6,12,20` on the first three primes, the set of `(C,z,A)` from brute force with `C²z³≤Y³` is a
  subset of the candidates enumerated from the three divisibility tests.
* **Orientation algebra.** 171,334 random instances of `4jy−1∣y²+4pe ⇒ 4jy−1∣1+64pej²`, all true.
* **Character sum.** For `F≤400`, `∑_{t≤10⁶} (−4F/t)/t − log(1+log 4F) ≤ −1.13`, consistent with the claimed upper bound.
* An early crash came from my own choice `p=30011≡3 mod 4`, not from the note.

**Not checked:**
* HUB's inputs (GRH, Hughes adaptations) or its review chain;
* a from-scratch reproof of FLIP §3.1. I checked the adaptation, not the base;
* any asymptotic-scale numerics: §2's L-power savings are untestable at toy scale;
* the full texts of FREE §§1–5 and RELEASE §§4–6 beyond their statements;
* priority beyond the remark in §4 below.

The request mentioned an "ARC comparison". MATCH contains no arc argument, so I read it as the comparison paragraph in §3.

## 2. Substance, section by section

**§1 setup.** Correct. `x=Fdv`, `u=dz`, `(v,z)=1` give `d=(u,x/F)`. Since `(k,4x)=(k,p)=1`, `k∣p+4Fd²z²` is equivalent to
`k∣v+dz²`, and `k∣1+4Fd²z²` is equivalent to `k∣v+pdz²`. Both unit-fraction identities check exactly.

**§1 II, bound (2).** Correct and elementary. The three tests are:
* `nk=p+4Fd²z²`, which uses the pair `Fd`;
* `nv=ph+dz²`, which uses `dh`;
* `4Fh·nv ≡ 4pFh²+z² (mod n)`, which uses `Fh`.

The product of the three pairs is `C²`, so the smallest is `≤C^{2/3}≤Y/z`. Choose z, then the pair (`O((Y/z)log 2Y)`
choices), then `n` among the `p^{o(1)}` divisors of an integer of polynomial size. Then `C`, `A` (`=Fd` or `C/h`) and
`b∣A` (`τ(A)` choices) follow. Summing over z gives `Y p^{o(1)}`.

The z=1 swap claim holds: `(F,d,v)→(F,v,d)` is again a lift with the same h. The application `Y=X^{1−ε}` gives
`X^{1−ε+o(1)}=o(XL^{−.13})`. The consequences in §3 are correctly derived:
* `C>X^{(3/2)(1−ε)}` at debt one;
* `z>X^{1/3−ε−o(1)}` at `C=X^{1+o(1)}`;
* consistency with HUB's own `(bs,c)` step.

**§1 I, bound (3), and its interface with §2.** Correct. `k≡−p` and `kl≡1 mod 4A` give `A∣p+k` or `A∣pl+1`. Every odd
`t∣r` divides `1+4Fd²z²`, so `−F` is a nonzero square mod t, and r has no inert M-prime. The bound
`r≤2Az/√F+1≤3XL^a/√F` holds. For `F≤L²`, R lies in `[X/L², XL²]`. §2 is uniform in `f≤L²` and in S, so the F-sum is
`∑F^{−3/2}`. The `F>L²` branch with `f=1, S=∅` is also right.

Why §2 is needed: summing over b first gives `R log 2 + X`, and the `+X` rounding term is fatal when `R<X`. §2 avoids
this by using only moduli `≤X^{.1}`.

The threshold `a<.37` is exactly the condition `a−1/2<−.13`.

**§2.** Sound as an adaptation.
* **Inert mass.** χ is odd, hence nonprincipal even for square F. Only an upper bound on `L(σ,χ)≪1+log 4F` is used, so
  there is no Siegel issue. The truncation and σ-smoothing costs are `O(1)`, and the primes below `L²⁰` cost `log w+O(1)`.
* **Divisors off M.** The choice `Z=exp(L/w²)` rather than FLIP's `exp(L^S)` is exactly what makes the non-M mass up to
  `X^{.1}` equal to `O(log w)`. This gives `𝔼τ(N_o)^B=L^{o(1)}` without FLIP §3.2's tiny-η device.
* **Deletion magnitudes.** I checked these:
  * `L^{−18}` for the nonsquarefree event and `≈L^{−360}` for `ω>100w`;
  * Hölder `2,4,4` gives `L^{1.5−4.5}`;
  * the Rankin tail is `L^{2−Tℓ}`;
  * the Bonferroni remainder at order `10⁴w` against the no-hit product `≥e^{−2w}`;
  * the rounding is `Z^{10⁴w}=X^{o(1)}` against `R/f≥X^{1−o(1)}`.
* **Profile cost.** The classes `t∣r` and `t∣N` are disjoint for both forms of N, which gives `exp(−s−wI+o(w))`.
* **W-moment.** It matches FLIP §3.1: single root weight `1/t`, so nonpivots cost `L^{1+o(1)}`; the matrix count is
  `≤L^{70}`; summation by parts gives `q(Δ+h)`.
* **`Δ≤I`.** It follows from `2−v+v log(v/2)≥0` (minimum 0 at v=2) and `D≥0`.

The final sum `∑_profiles e^{−s−wI}L^{Δ+2ε}≤e^{−s}L^{o(1)}` is correct. All exceptional sets are `O(L^{−2})`, below
`e^{−s}≥L^{−1−o(1)}`. W is needed: the bare `τ(N_M)` would lose `L^1` and destroy the `L^{−1/2}` saving.

**§3.**
* **Interface with HUB.** It is correct: `m=4H−1` forces `C=H` and `h=1`, so the slot is pH, and `V≈p/m` gives
  `v=p^{.95+o(1)}`. Because the deletions are absolute, HUB's `≥XL^{−.13}` b survive to `(1−o(1))XL^{−.13}`.
* **Row-2 c count.** It needs `e≤exp(100wL^τ)=X^{o(1)}`. HUB §5 retains `ω_{M′}(b)≤100w`, so this holds. The scope
  sentence that (3) does not transfer to c is correct and necessary: (3) removes `XL^{a−1/2}` points of (X,2X), while
  only `X^{1−o(1)}` distinct c are known.
* **Orientation.** `16j²(y²+4pe)≡1+64pej²` holds. With `j≤16L^{.47}` (b-row) or `≤2L^{.362}` (c-rows), the count of
  y is `p^{o(1)}` once e ranges over `X^{o(1)}` values.
* **Comparisons.** I verified the following:
  * FORCE's price `ab` is `hv` in MATCH's notation (`a↔h`, `b↔v`), which is `≥p^{.95}` here.
  * HINGE §6 needs `hv,y≤p^{.16}` and nesting `Gd∣x′`; MATCH has neither.
  * FREE bounds gcds of the new k with old cofactors at COSINE landings; MATCH makes no such assumption.

  "No strengthening of those results on their full domains" is accurate.

## 3. Critique and challenges (form, scope, strength)

1. **The result is about supply only, and the thresholds are not sharp.** Bound (2) counts every b covered by cheap
   Type II lifts at fixed p, with no reference to HUB. The obstruction says that cheap next lifts are too rare to reach
   any population of size `≫X^{1−ε}`.
   * Heuristically it is very far from sharp. Average solution counts of ES are polylogarithmic (Elsholtz–Tao), so
     typically only `p^{o(1)}` b are ever covered by payments at any polynomial C.
   * The thresholds `X^{3/2}` and `XL^{.37}` are therefore artefacts of the proven count, not a price law.
   * The scope line "no lower bound on payment incidence" is present. But §0's headline "costs at the next credit" can
     be read as a sharp price frontier.
   * A strong reader would conclude only this: methods that average over HUB arrivals cannot obtain cheap payments on a
     non-negligible subset. Methods aimed at one b are untouched. The note says the second part; it should also say the
     first.
2. **Novelty is modest.** (2) is an Elsholtz–Tao-style divisor-bound count (their pointwise `f(p)` bounds use the same
   "smallest parameter product plus divisor bound" device). The genuinely new ingredient is §2, the inert-prime saving
   with a local divisor-concentration bound in short ranges of r. The note disclaims priority, but a pointer would help a
   number-theorist reader.
3. **Type I versus Type II asymmetry.** This is correctly explained. Type I gains only `L^{−1/2}`, from the inert
   primes, so a Type I payment of credit in `(XL^{.37},H)`, below the old credit, is not excluded. The final paragraph
   says "larger credits" are not precluded. It would be clearer to say explicitly that Type I payments with credit below
   the old credit H remain open.

## 4. Required fixes (by location)

* **F1 (§0 Result, §3 second paragraph): quantifiers.** The exceptional set depends on a (and on ε). Write "for each
  fixed `a<.37` and `ε>0`, outside a set of `o(XL^{−.13})` integers (depending on a, ε)". As written, "every Type I lift
  … `>XL^a` for any fixed `a<.37`" suggests one set for all a.
* **F2 (§0 Label): the tools list is incomplete.**
  * §2 also uses Bonferroni, Markov, Hölder/Cauchy, an Euler product with partial summation for `L(σ,χ)`, and
    elementary prime counts in short log-intervals.
  * Say that (2) uses only the divisor bound.
  * Say that the W-moment is an adaptation of FLIP §3.1 (reviewed at `c34429bf1`/`5adf09fca`), not re-reviewed with
    MATCH's single-root weights except here.
* **F3 (§1 II): display the injection.** Show all three tests with their pairs: `nk=p+4Fd²z²` for `Fd`, `n∣ph+dz²` for
  `dh`, and `n∣4pFh²+z²` for `Fh`. Also state the recovery `A=Fd` or `A=C/h`. Currently the first test appears only
  inside the prose, while "these three tests" displays two.
* **F4 (§3 orientation paragraph): cite the coefficient bound.** "the actual coefficient bound" should name it: `e≤2L^α`
  in the g row, and `e≤exp(100wL^τ)=X^{o(1)}` for HUB §5's e, from `ω_{M′}(b)≤100w`. Without it, `e` up to `b` would
  break the `p^{o(1)}` count.
* **F5 (§0 Scope or §3 final paragraph): add one sentence on non-sharpness.** State that the thresholds are not believed
  sharp and that the result constrains only averaging over arrivals (point 1 of §3 above), and add that Type I payments
  with credit in `(XL^{.37},H)` remain open.

## 5. Recommended (not required)

* Remove the notation clashes: `h` is the lift quotient in §1 and the block width in §2; `s` is HUB's multiplier in §3
  and the reciprocal mass in §2. Rename one of each.
* Add an Elsholtz–Tao pointer for the method of (2) (point 2 of §3).
* "Debt one pays" (§1) reads oddly; write "Debt one is a payment".

## 6. Falsifiers and screens

The F1–F4 screen table is adequate. The upper bounds involve no positivity, and HUB's `t≡3 mod 8` split for `−p` is
impossible at odd squares. No positive prediction is made at 131, 241, 409, 2521, 3361 or 4545. Nothing here is
falsifiable numerically at feasible scale beyond the identity and injection replays above, which pass.
