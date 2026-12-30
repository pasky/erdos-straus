# Hostile review C of z133 ONETAG at `400c6e87d` (Opus)

Result: ACCEPT-WITH-FIXES. The §§4,6 delta (B only for `(R,K)=1`) and the §7 high-degree strip reduction both check out line by line. The required fixes are about form and notation only; no gap in the mathematics was found.
Label: Assessment (internal cross-lab hostile review of Astra work).
Scope: `git diff 1f8b93247..400c6e87d`, which changes only `notes/z133/ONETAG.md` (no scripts or data): §0, the last part of §4, §6 (B) wording and the crowded paragraph, and new §7. Read against QUADRATIC §§1–6 at `400c6e87d`, SMOOTH §2 (scales, medium range) at `400c6e87d`, and REFRESH §§1–3 at `d1473cfc5`. §§2,3,5 and the rest of §6 were reviewed in A (`1d0163902`) and B (`75463f0da`). Here I re-checked §5 by hand only.
Review: this file.
Triage: agree with NULL (a logical weakening of an open conditional input, not progress on it).
STATUS delta: none (agree).

## 1. Coverage

| item | how | result |
|---|---|---|
| §4 crowded-term deletion, (B) only for `(R,K)=1` | line by line against QUADRATIC §§3,5,6 | correct, given 𝒦 defined on the (1)-population (fix F3) |
| §6 matching REFRESH change | against REFRESH §2 (B) and the §4 argument | correct by the same deletion |
| §7 Claim, scale check (6) | exponent algebra in both regimes | correct |
| §7.1 interpolation polynomial: `Δ^j f(0)>0`, `B(m)=1` for `m<b₀`, multilinear degrees `{0}∪[b₀,b₀+2k−1]`, `B≥0`, monotone | hand proof and **exact rational replay** | correct |
| §7.1 moments: `𝔼B≤T(μ)e^{o(k)}(Ck/μ)^k`, `𝔼B⁺≤T(μ)e^{O(k)}`, (8), (9) | hand proof and **mpmath binomial-model replay** | correct |
| §7.2 padding `W Z^{2k}`: degree strip, Cauchy, `B⁺`, Markov in both regimes | hand proof | correct |
| §5 simultaneous separation (re-check) | by hand: row distinctness, group structure, uniformity, Mertens sum | correct |
| not checked | grid lemma, SMOOTH/REFRESH/MESH inherited stack, QUADRATIC §4 centered-moment constant, REFRESH §3 exponential moment, §3 deletion cost (covered by A,B), the truth of (A),(A′),(B), priority | — |

**Replays.** Each ran as one process in a `mktemp -d` scratch directory under `ulimit -v ≤1.5 GB` and `timeout 45`, with `uv run --offline --no-project`.
1. Exact `Fraction` arithmetic at `(μ,k,b₀) = (40.3,3,6), (100.05,5,12), (300.7,8,25)`. All `Δ^j f(0)>0`. `B(m)=1` for `m<b₀`. `B≥0` and B nonincreasing on `0≤m≤⌊μ⌋`. The multilinear coefficient `Δ^dB(0)` vanishes for `1≤d≤b₀−1` and for `d>b₀−1+2k`, and is nonzero at `d=b₀` and `d=b₀−1+2k`. Coefficients of both signs occur, so `B⁺≠B` is genuinely needed.
2. Brute force over all `2^9` indicator vectors at `(μ,k,b₀)=(7.7,1,3)`: `∑_U Δ^{|U|}B(0) x_U = B(|x|)`.
3. Binomial model `m~Bin(n,μ/n)` at `(μ,k,b₀,n)=(300,8,25,3000)` and `(1000,10,40,10⁴)`:
   * `(𝔼B/T(μ)/(k/μ)^k)^{1/k} = 1.30` and `1.15`, consistent with `(Ck/μ)^k e^{o(k)}`;
   * `(𝔼[(1+m/μ)^{2k}T(m)]/T(μ))^{1/k} ≈ 4.8` and `4.5`, consistent with `e^{O(k)}`;
   * `B(m₀)/T(μ)` against `((μ−m₀)/μ)^{2k}` loses exactly about `(m₀/μ)^{b₀}`, i.e. `exp(−O(b₀δ))` as in (8).

These toy sizes do not test the asymptotic inequalities (6). Those I checked by exponent algebra only (§3 below).

## 2. §4 and §6 delta: (B) only for `(R,K)=1`

The argument, reconstructed:
* Fix a positive-expansion term. Suppose one of its chosen pairs `(a,r)` has `r|R`.
* The hit means `r | (P_a q+1)²+64pf s_a² = 16 s_a² F_f(b_a)`, and `r∤16s_a²` because `r>S`. Hence `r|F_f(b_a)`.
* `r|P_{a′}` for some a′. Since tag a′ is at the same `(c,q)`, `r | P_{a′}q | F_g(c)`.
* So tag a violates (1). On a population of (1)-satisfying tuples, this term's indicator product vanishes identically and may be deleted **before** (1) is dropped.
* For `a′=a` the term is impossible anyway: `r | 1+64pfs²` is omitted from 𝓜.
* `k₀=4D·lcm s` has primes `≤S<L`, which is below `L^{10⁹}` and the bands `exp(exp(w^.7))`. Marks are medium only, so band primes of R are never marks.

So every surviving term has `(K,R)=1`. Positivity makes the weighted coefficient sum (3) only smaller. Correct.

**Hidden premise.** The argument needs `𝒦(c,q)` in QUADRATIC §§5–6 to count only tags of tuples satisfying (1), i.e. the selected population. QUADRATIC §5 defines 𝒦 as counting "the tags of actual tuples in §4", the whole population, on which (1) can fail. The Hölder step in QUADRATIC §6 is valid with 𝒦 restricted to the retained, (1)-satisfying tuples: `|𝒯|^n ≤ supp^{n−1}∑𝒦^n` holds for any subpopulation. So the deduction is right, but ONETAG §4 should state this redefinition explicitly (F3). The REFRESH crowded calculation has the same premise; its cuts are arbitrary subsets, so restricting to (1) is again an upper-bound restriction.

## 3. §7 line by line

**Claim, ranges.** In the fixed case, `b₀=⌊w^.99⌋` and `k=⌊w^β⌋` with `β=(α_{i−1}+3α_i)/4 ≥ .98375`.
* `b₀+2k ≤ 2w^.99` ✓. This follows from `k=o(b₀)`. The note justifies it by "`k log w=o(b₀)`", which is true but is not the relevant reason (F4).
* `b₀δ_i = w^{.49+α_i/2}`. Its gap to `β` is `(α_{i−1}+α_i)/4−.49 ≥ .00125` at `i=2` ✓.
* `b₀²/μ ≍ w^.98 = o(k)` ✓.
* `k/(wδ_i²) = w^{−(α_i−α_{i−1})/4}`, so `k=o(wδ²)` ✓. The constant depends on i, which is allowed for fixed r, as the note says.
* `k log w = o(b₀)` ✓.

In REFRESH, `δ_i=w^{−.01}τ^{i−1}`, `T_i=w^.98τ^{2i−2}`, `k=T_i/√τ ≥ w^.98τ^{1.5}`.
* `b₀δ = w^.975τ^{i−1}` and `b₀δ/k = w^{−.005}τ^{−(i−1.5)} → 0` ✓.
* `k log w ≤ w^{.98+.018 log τ/τ} log w = o(w^.985)` ✓.
* (A′) has error `exp(−w^.985)=exp(−b₀)` up to `e`, and range `≤2w^.985` ✓.

**(7).** (A) gives `|H(PU)−Λ(U)H(P)| ≤ e^{−w^.99}M(P)Λ(U)`, using `M(PU)=M(P)Λ(U)`. Also `𝔼x_U=Λ(U)` in the model, and `e^{−w^.99} ≤ e^{−b₀}`. So summing `|a_U|` gives `M(P)e^{−b₀}𝔼B⁺`, and the constant term cancels exactly ✓.

**§7.1.**
* **Newton identity.** For integer `0≤m<μ`, `f(m)=∑_{j≤m}binom(m,j)Δ^jf(0)`. For `m<b₀` this is `T(m)`, so `B(m)=1`.
* **Multilinear coefficients.** For a symmetric function of indicators, the coefficient on a set of size d is `Δ^dB(0)`. This vanishes on `[1,b₀−1]` and above the degree `b₀−1+2k` ✓.
* **Positivity.** `Δ^jf(0)>0` because f is absolutely monotone on `[0,μ)` and `j<b₀<μ` ✓.
* **Monotonicity.** Use the likelihood-ratio argument: the ratio `(m+1)/(m+1−j)` increases in j and new mass appears at `j=m+1`, so `P(j<b₀)` decreases ✓.
* **(8).** `1−m₀/μ ≥ .4wδ/μ ≥ .4δ`. Product comparison gives `binom(m₀,j)/binom(μ,j) ≥ (1−.4wδ/(μ−b₀))^{b₀}` ✓.
* **Z bounds.** For `m>μ` use `(m−i)/(μ−i) ≤ (m/μ)·μ/(μ−b₀)`. The second-moment bound follows from `(m/μ)^{2b₀} ≤ e^{2b₀(m−μ)/μ}` at `t=2b₀/μ≤1` ✓.
* **4k-th moment.** The cosh bound at `t=√(k/μ)` gives `𝔼|m−μ|^{4k} ≤ (Ckμ)^{2k}` ✓.
* **B⁺ majorant.** The majorant argument is valid: products of nonnegative-coefficient polynomials dominate after idempotent collection, and 𝔼 is unchanged by idempotence ✓.
* **(9).** First term: `T(μ)(Ck/μ)^k e^{o(k)}/((.3δ)^{2k}T(μ)e^{−O(b₀δ)})`. Second: `e^{−b₀+O(k log w)}` ✓.

**§7.2.** `W=e_{b₀}(x)/binom(μ,b₀)` is homogeneous of degree `b₀`. Each monomial of `Z^{2k}` has at most 2k distinct primes. Union sizes therefore lie in `[b₀,b₀+2k]` with no constant term ✓. `W` and `Z^{2k}` are both ≥0, so Markov is valid on `{m>m₀, Z≥T}`. Also `W(m)≥W(m₀)` there ✓.
* Fixed case: `T^{2k}=(wδ/(2(log w)²))^{2k}` reproduces `(C₃k(log w)^4/(wδ²))^k` ✓.
* REFRESH: `G_*>.001T_i` gives `(C k/G_*)^k ≤ (C′/√τ)^k` ✓.
* At order 4k the exponential parameter is `√(2k/G_*) ≤ √(2000/√τ)`, small ✓. The unretained tail (`z_v=1`, `G_*=90w`) also passes ✓.
* `𝔼B⁺ ≤ (C log w)^{2k}·e^{o(k)}·(O(μ))^{2k} = e^{O(k log w)}`. This is fine because `μ≍w` ✓.

**Exhaustiveness.** Nonregular (or nongood) c split as `{m≤m₀}` (§7.1) plus `{m>m₀}` with some `Z_ε≥T` (or `Z_c≥G_*/3`) (§7.2). The tests have the same count `exp(O(w^.1 log w))` ✓. Summing over all `H(P)` pairs instead of (1)-tuples is an upper bound, since both weights are ≥0 ✓.

**Is (A) used anywhere else?** QUADRATIC uses (A) only in §4 (5). REFRESH uses (A′) only in §3 (7), which ONETAG §6 reroutes. The grid lemma and `H(P)≪M(P)` do not use (A). So the strip suffices ✓.

**Not vacuous.** I checked that the strip hypothesis is not trivially false. In the top medium block, U with `b₀+2k` primes has `log U ≤ 2w^.99·L e^{−w^.98} = o(L)`. So `M(PU) ≥ p^{.05−o(1)}/φ(K) ≫ 1`, and the integer-count obstruction (`M(PU)<1` would falsify a relative bound) does not arise.

## 4. Debate and challenges

1. **Is the strip easier?** No, and §0 should say so. Every strip test carries at least `b₀=w^.99` extra medium primes, so `U≥L^{10⁹w^.99}`. That is the large-discriminant regime of QUADRATIC's Assessment a fortiori, at the same relative precision `exp(−w^.99)` (resp. `exp(−w^.985)`). §7's opening says "remove…, not to prove them", but §0's "only needs (A)… on a narrow strip" will read as progress. It is a logical weakening (fewer tests), not a step toward provability. Fix F1.
2. **Generality.** The interpolation device is generic. Any positive Markov argument whose model moments satisfy (6) can drop all tests of degree below `b₀`. This deserves a sentence, because it shows that the degree-1 "large discriminant" obstruction QUADRATIC §0 names ("already one extra medium prime presents the large-discriminant problem") is **not** the binding test for this route. That is a genuine clarification of where the difficulty lives, which justifies NULL with a WAVES mention.
3. **Converse.** No claim is made that strip-(A) implies low-degree (A), nor of comparability with (Q)/(MT) on pooled data. That is correct and stated.
4. **Falsifier screens** F1–F4 are unchanged and still apply. §7 is a pure fixed-p model and Markov argument and makes no prediction at 131, 241, 409, 2521, 3361 or 4545 ✓.

## 5. Required fixes

* **F1 (§0 Result).** Add: "The strip tests each contain ≥ `w^.99` (REFRESH: `w^.985`) extra medium primes; this is a logical weakening, not an easier or partially proved input; the large-discriminant problem persists."
* **F2 (§7 notation).** The polynomial `B` clashes with hypothesis (B), with `B_i`, and with §2's `B|P`. `T(x)` clashes with the threshold T. `Z(m)` clashes with `Z_ε`/`Z_c`. Equation tags (5)–(9) clash with QUADRATIC (5),(6), SMOOTH (7),(8) and REFRESH (6),(7),(9), which are cited elsewhere in the same note ("its (5)", "This fits (7)", "REFRESH (9)"). Rename: Φ for the polynomial, 𝒯 for the interpolant, ζ for `T(m)/T(μ)`, and tag the §7 equations (7.1)–(7.5).
* **F3 (§4 crowded sentence; §6 likewise).** State that `𝒦(c,q)` in QUADRATIC §§5–6 (and REFRESH's crowded count) is taken over the retained, (1)-satisfying tuples, and that Hölder is valid for that subpopulation.
* **F4 (§7 Claim).** "The bounds in (5) are within the original ranges since `k log w=o(b₀)`" → "since `k=o(b₀)`"; keep `k log w=o(b₀)` for the absolute-error step.
* **F5 (§7 (7)).** Say explicitly that `e^{−w^.99}≤e^{−b₀}` (fixed case) and that (A′)'s error is `e^{−w^.985}` with `b₀=⌊w^.985⌋` (REFRESH).
* **F6 (links, Review).** REFRESH.md is absent from the tree at `400c6e87d` (it exists at `d1473cfc5`/`4adc7a754`), so the relative link is dead on this branch. Note "links resolve on integration" or integrate. Fill the Review line with reviews A, B and C and their pins, and say that §7 has had a single cross-lab review.

**Verdict: ACCEPT-WITH-FIXES.** Triage NULL, STATUS delta none. A WAVES mention is optional: "(A) needed only for `(U,K)=1` on a high-degree strip, (B) only for `(R,K)=1`; still open."
