# Hostile cross-lab review: z128 REVERSE (`notes/z128/REVERSE.md` at `0d5d15017`)

Reviewer: Claude Opus (side agent z128-rreverse), for an Astra-authored note. Scope: the whole note §§0–5. Diff
`752b47eba..0d5d15017` touches only `notes/z128/REVERSE.md` (110 lines). It adds no scripts or data, so there is no
author computation to replay.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in §§1–4. Every algebraic identity, exponent and sieve
bookkeeping step that I checked holds. The fixes are about the statement in §0, citations, and the value assessment in
§5. **Triage NULL / STATUS delta none is correct.** The last step is exactly a B2 tied-modulus divisor event. No proof of
ES is claimed, and none is implicit.

## A. What was checked, and how

**By hand, line by line:**
* **§1, identity (3).** `4/p−1/x=k/(pFV)` gives `kJ=V+a d r²`. Integrality of J: (2) together with `4FV≡p (k)` gives
  `d r²≡−V` (II) and `p d r²≡−V` (I) mod k. This uses `(k,4F)=1`, which holds because `gcd(k,4BQz)|p`.
* **"Integral iff `r|V`".** The valuation argument is correct: `v_l(J)=j`, `2j+v_l(G)≤2j+1<2v_l(r)`, and `l≠p` (and
  even for `l=p` the inequality still fails, since `j=0`). The converse holds because `(r,k)=1`.
* **Reverse form.** `4Gu=4Fr`, so `k≡−p mod 4Gu` is equivalent to `r|V`, and `k|T+4Gu²` is equivalent to (2).
* **REMDESC §1 chamber.** In II, `uv+te=kdJ−u²=dV`, so `4G(uv+te)=4FV=p+t`. In I, `uv+te=tdV−u²`, so the sum is `1+pt`.
  The remaining conditions also check: `t≡3 (4)`, `j=(u+v)/t`, `d|e`, `e<u`, and `u<v` (from `p≫F²k²`).
* **Size bookkeeping.**
  * `F²k²≤16U⁴B²p^{−8ρ}=p^{4θ+2ε−8ρ+o(1)}=o(p)`, using `4θ≈.6065`.
  * `F>kp^{3ρ}`, `QB<k` because `K/Y=p^{ε/4−4ρ}`, `d≥z>Z≥p^{ε/4}`, and in the small-ℓ case `d>U/ℓ≥Kp^{3ρ}`.
  * `k≡3 (4)`.
  * `2^n≥L^{(3/2)log2}=L^{1.0397}>L^{1.03}`.
* **§2, discrepancy fact.**
  * The derivatives of `hX/(b+mj)` are of size `≍_q HN^{−q}` with constant sign.
  * Ranges: `H∈[p^{.8},p^{.9}]` for `h≤p^{20ρ}`, `t≤p^ρ`, `ρ<ε/100`; `N∈[p^{ε/5},p^{θ+ε/2}]`; hence
    `w∈[≈5.1, 4.5/ε]`, which is compact.
  * With `q=l+2` and `l=round(w−1)`, `λ_q=N^{−a}` with `a∈[1/2,3/2]`. The standard q-th derivative test (Titchmarsh
    Thm 5.13 / Graham–Kolesnik Thm 2.8) then saves `N^{−σ(ε)}`, because `a<4−4/2^{q−1}`.
  * There is no circularity: σ depends on ε only, and then `ρ<σε/55` makes Erdős–Turán give `O(p^{−10ρ})`.
  * The sawtooth sums use Koksma (the variation of ψ is bounded), and the constant shifts `y₀/t` are harmless as
    stated.
* **§2, main term and sieve.**
  * `M φ(t)/(st²)`, with harmonic error `O(φ(t)/Z)·K/(4BQt)≤O(M/Z)`.
  * Local density `1/l+(l−1)/l²=2/l−1/l²` off `4BQ`, and `1/l` on it; `g(l)<1` everywhere (`g(2)=1/2`).
  * Remainder `≤p^{ρ+o(1)}Zp^{−10ρ}`, against the main term `≍Zp^{−4ρ}/(BL²)`. The dimension-2 fundamental lemma applies.
* **§3, sign argument.**
  * `(b/k)=(−k/b)=(p/b)=(b/p)` for odd `b|BQ`, with `k≡3 (4)`.
  * The construction of `h`, `f=min(h,k/h)`, and the two sign prescriptions for f via Jacobi multiplicativity.
  * For f, a `2^{−n}` fraction of unit classes mod B (after fixing f mod 4).
  * Rough-in-progression upper sieve `O(H/(φ(m)L))`; its length condition `√K/(4BQ)≥p^{c/2}` holds.
  * `φ(4BA)≫BA` because `(1−L^{−3})^n→1`.
  * Loss ratio `L/2^n=L^{−0.04}→0`, in both the fixed and the pooled case.
  * Root count `2^{n+1−s}·2^{s−1}=2^n`, and injectivity of r and of u, using `QB<k`.
* **§4.**
  * The Vinogradov smooth-number trick: Burgess at `p^β`, `β<1/4+ε√e/4`, gives reciprocal mass `≥1/2−log u−o(1)` for
    negative primes `≤Y`.
  * The fixed/pooled dichotomy, with `O(L)` multiplicity in the fixed case and `O_c(1)` in the pooled case.
  * Harmonic mass of B: actually `≈L^{0.73}`, since `(0.9logL)^n/n!` with `n=1.5logL`. "≥L^{−O(1)}" is true but
    needlessly weak.
  * Divisor-moment proof: at most 10 large primes, at most 21 blocks, `τ(m)²≪τ(d)^{42}`, `|I|≥p^{.12}>p^{.1}`. The
    intervals have lengths `K/4` and `K/(4ℓ)`, both `≥p^{.12}`.
  * The final incidence division; `τ(x)≤2τ(x/ℓ)`; F determines k.
* **Comparisons checked against sources.**
  * BANK §8: one rich level, `u|x/G` as the last test. Matches.
  * SCARCITY §2: polylogarithmic τ(x) for almost all p, and the planted-F obstruction applies to a fixed F per dyad.
    REVERSE has polylog τ(x) and an F that varies with p and k, so it is not hit. I also checked that the REVERSE shape
    is not power-thin: having `≥n` prime factors in `[L³,exp(L^{.9})]` is a Poisson large deviation of cost only
    `≈L^{−0.17}`. So no SCARCITY-style reverse-incidence refutation applies.
  * REMDESC §1: the state equations match. REMDESC §17: prescribed d, `k≪(dℓ)^{2+ε}/B`, the same open "remaining factor
    divides" step. The §5 description is accurate.
  * LEAST §2: the cited argument without the lower cutoff is valid.
  * LIT_SCOUT §2: the GRH status as described.

**Replay** (unique `mktemp -d`, `uv`, `ulimit -v 2000000`, `timeout 300`, one process, each run under 60 s, sympy):
* **Run 1** checked all of §§1, 3 algebra on 400 random primes `p≡1 (8)` in `[10^11,10^12]`.
  * Setup: Q is the least negative prime, B a random product of 2–4 odd primes below 300, `z∈[10³,10⁴]`, and k is the
    least lift of `−p mod 4F`.
  * Results: `(b/k)=(b/p)` held in 400/400 cases. 281 levels had full sign rank and 119 were obstructed. On all 281,
    for both T, there were exactly `2^n` pairs, with distinct r and distinct u.
  * Over all 5,360 root tests: `k|T+4Gu²`, J integral, identity (3) exact in `Fraction`, "third denominator integral
    ⇔ `r|V`", and the chamber equation, `t≡3 (4)` and `d|e` all held.
* **Run 2** used 60 primes in `[10^20,10^21]` with `U=2·10⁴`, `K=U/10` and `B=5·7` or similar, inside `F²k²<p`.
  * Pair count for (4): 103 against M=127.5. The order is consistent, with no roughness imposed.
  * 4 rough levels, all spanning, and 32 root tests. `0≤e<u<v` always held.
  * Hits `r|V`: 0. The heuristic `Σ1/r` predicts 0.18.

**Not checked:**
* I did not re-derive the fundamental lemma constants or the precise q-th derivative test constants (cited as
  standard).
* No numerical test of any asymptotic statement: (5) and (6) at true scale are infeasible, because ρ and c are
  astronomically small.
* I did not re-audit BANK §8, SCARCITY §§1–3, EXTREME or REMDESC proofs; I only checked that the cited statements match.
* I did not check novelty against the external literature (the note makes no novelty claim).

## B. Substantive critique (debate)

1. **"Paying F" is a restriction of the final test, not a resource for it.** At any level k, ES via (k,G) is equivalent
   to this: `x/G` has *some* divisor `u≡±u₀ mod k`, where `4Gu₀²≡−T`. That is the SCARCITY §2 / BANK §8 formulation,
   which gives `v=x/(Gu)` and `k|u+v`. REVERSE tests only `u=d·r` with `d=F/G` and `r` the least representative in
   `(0,k/2)`. That is a subset of the divisors of `x/G` in the class: the planted split is fixed, and lifts `r′≡±r mod k`
   with `r′|V` are dropped, although (3) and the iff remain valid for them.
   * What F actually buys is chamber bookkeeping (`d|e`, a paid part of u beyond the level). It gives no new leverage on
     the divisor event.
   * The §1 headline "pay more than the level before asking for the last divisor" should say this plainly. §5 already
     gestures at it with "the next test … changes the residual integer".
2. **The proven supply is heuristically insufficient.** Per level the expected number of hits is
   `≈Σ_roots 1/r≈2^{n+1}·(2logK)/K` per type, since the roots are spread over `(0,k/2)`.
   * Over the `≫K/L^C` guaranteed levels this is `L^{2.04+O(1)−C}`. C is huge here (it is inherited from the
     `τ(m)²≪τ(d)^{42}` moment and from the multiplicity division), so it is `→0`.
   * Even all K levels in `(K,2K]` with all their B-splits give only polylog expected winners. That is the usual B2
     picture (FRONTIER one-paragraph summary).
   * §5 should state this count, so that "more than `log^{1.03}p` roots in each type" is not read as progress toward a
     hit. Run 2 illustrates it: 32 tests, 0.18 expected.
3. **Where the content really is.** The genuine content is a pointwise, unconditional supply of `≫K/L^C` levels
   `k≍p^{θ+ε/2−4ρ}` with:
   * k rough, so `ω(k)=O(1)`;
   * polylog τ(x);
   * full sign rank of the columns of a negative prime Q and an n-prime B, all dividing x.

   This is sound and reasonably clean: the near-product sieve (5), and the sign-obstruction upper count (6) with its
   `2^{−n}` saving. It is the polylog-τ and many-level complement to BANK §8. Its value is as a lemma, and it does not
   change any STATUS quantity.
4. **Plausible failure points, all cleared.**
   * (i) Uniformity of the discrepancy in Q up to `Y` (short `N≥p^{ε/5}`). Handled by the many-differencing test.
   * (ii) The `(3/2)log2>1` margin, only 0.04. Valid asymptotically; it implies an enormous onset, which is consistent
     with "no numerical onset".
   * (iii) Non-squarefree k in §3. The argument survives, because `k/rad(k)>1` makes `f` nontrivial; see fix F6.
   * (iv) `Q|z` is possible when `Q>p^c`. This is harmless: G is still squarefree, the root count is unaffected, and the
     rough-divisor count is still `O_c(1)`.
   * (v) The interaction between the pooled case and (6). The bad set `E_B` is independent of Q, so removing it is
     valid.
5. **Nonconditionality.** The main theorem uses only Burgess (prime modulus), Mertens, reciprocity, vdC/Erdős–Turán,
   Koksma and fixed-dimension sieve bounds. It is unconditional and pointwise in p, with no averaging over p.
   * The small-ℓ clause is unconditional *as a conditional statement* ("if `ℓ≤p^ρ`").
   * Applying it to all large p needs `ℓ≪log²p`. That follows from Dirichlet GRH via Ankeny/Bach, with GRH itself
     reported Lean-checked (LIT_SCOUT §2, unrefereed).
   * The labelling is correct but should cite the implication (Ankeny 1952, Bach 1990), not only the GRH status.
6. **Screens F1–F4.** These are adequate and essentially vacuous, because nothing is solved.
   * F1 is genuinely satisfied: at an odd square there is no Q with `(Q/n²)=−1`. The all-ones vector is then orthogonal
     to every column, so rank fails, and the theorem correctly does not transfer.

## C. Required fixes (by location)

* **F1 (§0 Result).** State K exactly: `K=p^{θ+ε/2−4ρ}`. The current text, "levels in (K,2K], `p^θ<K<2K<p^{θ+ε}`", reads
  as if every K in the range is allowed. Also replace "fixed small ε" with `0<ε<.01`, quantify "if ℓ is small" as
  `ℓ≤p^ρ`, and say `η=ρ(ε)`, which is astronomically small (`ρ<σ(ε)ε/55` with `σ≈2^{−O(1/ε)}`).
* **F2 (§0 Label).** Add Koksma's inequality and the standard q-th derivative test (Titchmarsh 5.13 or Graham–Kolesnik
  2.8) in place of the ad hoc iteration sketch in §2. Add Ankeny/Bach for GRH ⇒ `ℓ≪log²p`.
* **F3 (§2 discrepancy).** Replace the "positive shifts `a_i≤N^δ` … repeated integration" paragraph by a citation of the
  q-th derivative test with `q=l+2` and `λ_q=N^{w−l−2}`, and record the resulting σ(ε). The present sketch is correct
  but harder to audit than the standard theorem.
* **F4 (§0 or §5, value).** State explicitly that the final test `r|V` is a B2 tied-modulus divisor event. State that
  the planted split (`d|u`, least r) tests a *subset* of the divisors of `x/G` in the root class, so F is not leverage on
  that event. Give the heuristic expected-hit count `≈L^{O(1)−C}` for the proven family (B2–B3 above).
* **F5 (§1 "exactly 2^n pairs").** Add "least representatives `0<r<k/2`": larger lifts `r′≡±r (k)` dividing V also give
  (3), and the iff holds for them too. §5 "even allowing all lifts" should point back here.
* **F6 (§3, "total Jacobi sign −1 … also for nonsquarefree k").** The F₂ column sum is `∏_{l|k}(Q/l)`, not `(Q/k)`, when
  k is not squarefree. Say that `h≠k` is automatic there, since h is squarefree, and that `k/h>1` keeps f nontrivial.
* **F7 (§1 Theorem, minor).** Note that `Q|z` (so `Q²|F`) is possible when `Q>p^c`, and that this is harmless.
* **F8 (§4, minor).** "Harmonic sum at least `L^{−O(1)}`" can be stated as `≫L^{0.7}`. This is optional.

None of these changes the theorem. Fixes F1, F4 and F6 are the ones needed for an accurate reading.

## D. Triage

**NULL** (positive lemma ending at B2). STATUS delta: none. FRONTIER: at most a one-line §6 or §7 pointer, if the director
wants the many-level, polylog-τ, full-sign-rank supply to be findable next to BANK §8 and SCARCITY. WAVES: one line.
No CLAIMED proof, and no major flaw found.
