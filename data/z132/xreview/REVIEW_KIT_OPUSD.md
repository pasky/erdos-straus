# Cross-lab hostile review: z132 KIT (Opus D) at `d08def5d9`

Reviewer: Claude Opus (side agent z132-rkitd). Author lane: Astra. Object: `notes/z132/KIT.md` at `d08def5d9`. The diff
`99b57a0c9..d08def5d9` touches only this note (+60 lines: §0 Result §§5–6, Triage, new §§5–6). No scripts or data were
committed. Dependencies read: `notes/z132/CUT.md` at `31da71e96` (§§1–4) and KIT §§1–4 at `d08def5d9`. **Focus:** §§5–6
and their interfaces (§2 supply and (2), §3 (3), §4 coverage, the bridge).

**Verdict: ACCEPT-WITH-FIXES.** The fixes concern form, scope and precision. I found **no mathematical error** in §§5–6.
There is no CLAIMED proof of ES and no major flaw. I agree with **Triage NULL** and **STATUS delta none**.

## 1. §5 tensor lemma, line by line

* **Jensen.** Write `f(i)=Pr_B[some listed χ fails (8) | i]`. Then `E_i f^r ≥ (E_i f)^r > w^{−3r}`. Correct.
* **Coprimality deletion.** `Pr[B_s,B_t share a prime] ≤ max_z β{z|B}·E ω(B) ≤ 2·10⁶w·e^{−cl/w}`. Multiplied by `r²` this
  is `o(w^{−3r})` because `r=O(w)` and `l/w ≫ w log w`. Correct. Pigeonhole over the `≤J^r` position tuples is correct.
* **Product character.** A product of primitive characters with pairwise coprime conductors is primitive, and its
  conductor is the product. This is CRT; I replayed it in §5(B). The product is nonprincipal, and its conductor is
  `≤(2X⁴)^r ≤ e^{l³}`.
* **Atom count.** Given ψ of conductor f, the tuple `(χ_s)` is fixed by assigning the prime powers of f to the r slots.
  There are `≤ r^{ω(f)}` such assignments, with `ω(f) ≤ 2·10⁶rw`, and each tuple has probability `≤e^{−rh}` by
  independence. Since `rh ≥ 10l` and `2·10⁶rw log r = O(w² log w) = o(l)`, every atom is `≤X^{−9}`. Correct.
* **`|avg_{A_i} ψ| ≥ 1/2` on joint failure.**
  * For each failing χ_j, `avg|χ_j−e_j|² = 2−2|avg χ_j| < 2w^{−4}` on `A_i∖{q|B_j}`.
  * By telescoping, `|∏x_j−∏y_j| ≤ ∑|x_j−y_j|` on the unit circle. Cauchy then gives a total deviation of at most `r√2/w²`.
  * At most `4` bank primes `>X^{.9}` divide any `B≤2X⁴`. This makes the removal cost `O(r/n)`; the note's `O(rw/n)` is
    looser but valid.
  * I replayed the deviation inequality on random data in §5(E).
  * **This is the binding small-parameter point.** `r√2/w² = o(1)` needs `r = O(w)`, that is, the hypothesis
    `h ≥ c′l/w` with **absolute** `c′`. In case 2 (`r=⌈10⁷w⌉`) it holds only for `w ≳ 6·10⁷` (§4). It is correct, but it
    should be flagged (Fix 4).
* **(3) and Markov.** i is independent of the B's, so `Pr ≤ 4·LHS(3) ≪ l^{10}/(ρ√n)+…`. With `ρ≫1/l`, `Nδ ≤ 2X⁴·X^{−9}`,
  and (7), the bound `l^{11}/√n < w^{−3r}/(2J^r)` holds as soon as `(3/8)log n ≫ 3r log w + 11w`. Correct.
* **(3) itself.** I re-derived it as follows:
  * `‖A‖ ≤ D` by Cauchy and the overlap bound, and `tr A² ≤ ‖A‖ tr A = DW/n ≤ ND²/n`.
  * The diagonal of `tr C²` is bounded by `∑ν(χ)² ≤ δ`.
  * Off the diagonal, GRH gives `≪ l^{6.5}/√N` for conductors `≤e^{2l³}` when `Q ≥ X^{.9}`.
  * The identity `LHS = N tr(AC)/W` holds.

  Correct.

## 2. §6 case analysis

**First attempt (A=1, Y=X², V=2l).**
* `Z₀=e^{2·10⁻⁶l/w}`, `Ω(B′) ≤ 10⁶w(1+o(1))`. I checked `log P′=.04l` and `(P′+8L³²)L²/√Q′ ≈ e^{−.469V}` at V=2l.
* The §2 cosine margin holds: `(ln2/2)/100 = .003466 > .003` (Z₀^{−3000}). The margin is thin, but it is a fixed
  constant.
* **(10) is correct.** Valid B′ lie in `D′` classes mod P′, so there are `≤D′(Y/(P′d)+1)` with `d|B′`. Each carries `<n_*`
  pairs, against `≫N′D′/l` pairs with `N′≍Y/(P′l)`. This gives `n_*l²(1/d+P′/Y)`. The key point holds: the loss is
  `n_*=e^{10⁻⁸l/w}`, not the `e^{l/1000}`-sized `L/V`.
* With `log n_*=.005 log Z₀` and `log(P′/Y)=−1.96l`, the per-list atoms are `≤e^{−h}` with `h=min(l,.4j log Z₀)`. Correct.
* **The list count is correct.** A conductor `<Z₀^{j+1}` with all primes `>Z₀` has `≤j` support primes. The local groups
  are cyclic, so for order dividing o there are `≤o` local characters; I replayed this in §5(C). Hence
  `J ≤ (1+2·10⁶w)^j K₁^{j+1}`.
* `max_j r log J = O(w^{1.1}) = o(w^{1.2})`, with `r≈1.25·10⁷w/j`, or `r=10` once `j ≥ 1.25·10⁶w`. Summing the
  `2·10⁶w` lists gives `O(w^{−2})`. Correct.
* **Why the split is needed (confirmed).** (2) alone floors the atoms at `lZ₀^{−900}`, so `h=O(l/w)` for all large j.
  Then `r log J ≈ w·w^{1.1} ≫ log n`. The `1/d` decay of (10) over all d is therefore essential.

**Second attempt (A=2).**
* The high-multiplicity X²-arrivals become destinations, in banks of size `n_*`. The retained mass is `≫N′D′/l` and the
  overlap is `≤2D′` (each q′ has at most 2D′ roots in a window shorter than m′), so `ρ≫1/l`. `Q′≈X^{1.96}`.
* Fresh §2 at `Y=X⁴`: `Z₀=e^{4·10⁻⁶l/w}`, and atoms `≤2l/Z₀ ≤ e^{−10⁻⁶l/w}`.
* With `r=⌈10⁷w⌉`: `r log J = 10^{−11}l/w ≤ (log n_*)/8 = 1.25·10^{−9}l/w`.
* `K₂^{1+2·10⁶w}`: the exponent is `≈2·10^{−20}l/w² ≤ 10^{−18}l/w²`.
* All of this is correct, with room to spare.

**Coverage, (6) and the bridge.**
* The odd-subset Fourier formula and the bound `2e^{−n′/(4w⁴)}` are correct. I replayed them exactly in §5(A).
* Coverage of quotients of order `≤K` follows, because quotient characters have order `≤K`.
* (6) is correct for `Y=X⁴`: `n_*/(4w⁴) ≫ log(8X⁴)`.
* **Bridge with odd b and g∈{1,2}.** `m≡−1 (4g)` gives `g|H`. `4g·num ≡ F (m)` gives integrality. `p≡1 (8)` gives
  `k₁≡3 (4)`. `(V,b)|p` gives credit H and debt b. I replayed this in §5(D).
* So the note is right that `4g|b` is not needed for the second level. `B′` odd together with `m≡−1 (4g)` gives
  `B′|(m+1)/4`. P is a unit mod B′ by roughness.

## 3. Critique: overstatement, scope, exact limits

1. **"The same quotient conclusion" (§0) is looser than §6.**
   * In case 1 the law is `β = μ` conditioned on `I(B′)<n_*`, which carries at least half of μ's pair mass. The
     conclusion holds for `1−o(1)` of β⊗banks, **not** for μ-almost all arrivals as in §4.
   * In case 2 the destinations are a **different population**: the high-multiplicity §2 arrivals at X², not the §1 b's.
     They lack `4g|b` and `R=4gD²E|b`, so they do **not** carry CUT's third level (PRIMITIVE §5 needs `eD²|bs`). The
     A=2 chain is `H″→B″→b` with b at X²; it is disconnected from the §1 b at X.
   * §6 says "No assertion that the original b's have these larger banks". §0 should say this explicitly as well.
2. **Case 2 needs neither §1 nor Hughes.** It uses only §2 (twice), §3 and §5. The honest trichotomy is
   **diffuse (Hughes) ∨ (banks ∧ A=1) ∨ A=2 (Hughes-free, §1-free)**. The §6 opening, "In the banks outcome we obtain …
   with one of A=1,2", undersells A=2. It also hides that A=1 is the only branch that still depends on §1.
3. **Exact limit, unstated.** No union-bound route of this type can reach the full group G.
   * Bank sizes satisfy `n ≤ I(b) = O(L/V)`, so `log n ≤ (10^{−3}+o(1))l`.
   * But `log|Ĝ| ≥ log B′ ≥ 2l`.
   * (3) saves only `√n`, and §5 needs `r log J ≤ (log n)/8` with `r ≥ 10`. So J cannot approach `|Ĝ|`.
   * With the `Ω(B′) ≤ 2·10⁶w` character count, the reachable orders are at most `exp(O(l/w))`; K₂ is `exp(Θ(l/w³))`.
   * The remaining gap, from `K₂` up to the order of the obstructing χ in (6) (which may reach about `B′`), is
     structural, not a matter of constants. Any closure must charge characters chosen depending on `(i,B′)`, which (3)
     does not do. §4 already notes this.

   This sentence belongs in Scope, because it is the falsifier-level fact a reader needs.
4. **Numerical vacuity.** The note acknowledges it, and I can confirm it. Taking the implied constants as 1, my scale
   script gives internal onsets of `w ≳ 6·10⁷` for case 2 (the binding constraint is the tensor margin `r√2/w²`). For
   case 1 it gives `w ≳ 10^{83}` (from (7)), and the onset is dominated by §1's `4·10^{10}(log w^{1.2})² < w^{.05}`,
   which needs `w ≳ 10^{300+}`. This is not an effective-onset claim.
5. **Labels.** "PROVED rel." is appropriate. Two inputs are new in §§5–6: Jensen's inequality and CRT multiplicativity of
   primitive conductors. Add them to the input list. Also mark that §§5–6 rely on §2 and (3), but on §1 only for A=1.
6. **F1–F4 screens.** These still hold for §§5–6. The only use of primality of p (`−p` split launch t, nonprincipal
   twist) is inherited through §2. §§3 and 5 are character sums over bank primes and would apply equally to composite or
   square p, so nothing new predicts at squares or at 4545.

## 4. Required fixes (by location)

| # | Location | Fix |
|---|---|---|
| 1 | §0 Result (§§5–6) | State the laws: A=1 under β (μ restricted to `I<n_*`, at least half of μ's mass); A=2 for a new destination population at X² lacking `4g|b`, `R|b` and the §1 b's. Replace "the same quotient conclusion". |
| 2 | §0 Label, §6 first paragraph | Record that A=2 uses only §§2,3,5 (no §1, no Hughes), and write the trichotomy. Add Jensen and CRT conductor multiplicativity to the inputs. |
| 3 | §0 Scope or end of §6 | Add the exact-limit sentence of §3.3 above (`log n ≤ 10^{−3}l < log|Ĝ|`; reach `exp(O(l/w))`; the obstruction in (6) is uncharged). |
| 4 | §5 proof | Note that `r√2w^{−2}=o(1)` is exactly where the absolute `c′` in `h≥c′l/w` is used. State `≤4` removed bank primes per B (instead of `O(w)`, here and in §6 "Class and size checks"). |
| 5 | §5 opening | Replace "The director suggested …" with a neutral, self-contained motivation. |
| 6 | §0 Review | Update with this and any parallel reviews. |

None of these affects the correctness of (8), (9) or (10).

## 5. Replays (one process each, `ulimit -v ≤2e6`, `timeout ≤90 s`, scratch `mktemp -d` = `/tmp/tmp.gAUTARpeo2`, uv + sympy; scripts not committed)

* **(A) Odd-subset Fourier identity, exact DP.**
  * Setup: 40 random toy groups `(ℤ/B)^×`, with B among 105, 495, 273, 135, 1001, 225; bank sizes 3–12; random unit P.
  * Over 7,536 characters, `max|empirical − [∏(1+z)/2 − ∏(1−z)/2]χ(P)| = 1.5·10^{−14}`.
  * The bound `e^{−∑(1−Re z)/4}+e^{−∑(1+Re z)/4}` had 0 violations.
* **(B) Conductor of a product equals the product of conductors** (coprime parts, brute-force conductor). Five pairs of
  moduli, 412 characters, 0 mismatches.
* **(C) Characters of order dividing o with a given support ≤ `o^{|supp|}`.** Four odd B, `o≤12`. The maximum ratio was
  exactly 1.0, so the bound is tight and never exceeded.
* **(D) CUT (2) second level with b odd or even and g∈{1,2}.**
  * Setup: 40 primes `p≡1 (8)` in `[10⁵,2·10⁵]`, 25 random `b<400` each, all divisors `m≡−1 (4g)` of `b²+4pg`.
  * 4,177 levels were checked for integrality, `k≡3 (4)`, `g|x`, `k|p+4gu²`, credit `=H` and debt `=b`: 0 failures.
  * `B′` odd with `4B′|m+1` always implied `B′|H`.
  * This checks only the identities, not minimality or the CHARGE lock.
* **(E) Telescoping and Cauchy step of §5.** Random unimodular near-constant rows (r≤8, n≤60), testing
  `|avg∏| ≥ 1−∑_j√(meansq_j)`: 2,000 trials, 0 violations.
* **Scale script.** Log-space checks of the §2 cosine margin and of every §5/§6 inequality listed in §§1–2, with implied
  constants 1. The onsets are those quoted in §3.4. Two float-overflow artefacts at `w≥10^{100}` were checked by hand and
  are fine.

## 6. Coverage: what was not checked

* **Checked:**
  * §§5–6 line by line.
  * The §2 numerics at V=2l and V=4l, and the (2) margin.
  * (3) re-derived.
  * The §4 coverage and (6).
  * The bridge algebra.
  * The A=1/A=2 parameter bookkeeping.
* **Not checked:**
  * CUT §§2–4 internals (the launch t test, the PRIMITIVE/WIDE/CORREL machinery, Hughes) and §1's discrepancy and
    multiplicity partition, beyond reading.
  * The lower linear sieve constants in §2.
  * The GRH prime-character estimate itself.
  * The CHARGE §3 lock or minimality.
  * Any external formalization.
  * Priority.
  * The §§1–4 text beyond its interfaces with §§5–6.
* No asymptotic-scale toy of the tensor lemma is possible.
