# REVIEW_WIDE_OPUSF — hostile review of WIDE §§7–9 at `643c46606`

Reviewer: Claude Opus (independent, cross-lab against Astra authorship). Object: `git show 643c46606:notes/z131/WIDE.md`,
diff `0c563b8d6..643c46606`. The diff touches only the note: +105 lines, namely the §0 "Result/Label (§§7–9)" pair and the
new §§7–9. There are no scripts or data in the diff. Primary source: Hughes arXiv:2612.15815v1, local `h.txt`, in
particular §8 pp. 30–37 ((8.1)–(8.15), Lemmas 31, 32), Lemma 34 and Lemma 35. Secondary source: CORREL at `48288297a`
§§2, 6, the version WIDE cites.

## Verdict

**ACCEPT-WITH-FIXES.** Triage **NULL** (partial sign/split input) is endorsed, and so is STATUS delta **none**. There is no
CLAIMED proof of ES and no major flaw. I found no mathematical error in §§7–9 that I could not close at ledger level. The
required fixes concern labels and dependencies, notation collisions, unstated hypotheses (p mod 4, the range in which (i)
is nontrivial, the size regime in §9), and the carry-over fixes from the three earlier WIDE reviews, which have still not
been applied.

## 1. §7: small lengths, general ξ, and a prime-supported λ-twisted β

§7 claims (2) with three changes: (a) `M,N′≥x^{1/(2w²)}`; (b) arbitrary multiplicative `|ξ|≤1` on 𝒜; (c) β equal to
`λ(k)k^{−σ+iτ}` on primes in an interval and one class mod `d≤U⁴`. I attacked every place in Hughes §8 where
`min(M,N′)≥x^{1/6}` or a character on 𝒜 is used.

**Minor arcs.**
* *Roughness and primitivity* (p. 32). This needs only k to be Z-rough and `|t|≪|ν|Y=o(Z)`. Here `log N′≥l/(2w²)≫l^{.95}`. ✔
* *ξ in place of χ.* Hughes p. 31 already treats a general ξ by random unimodular σ with `Eσ_p=ξ(p)` on coprime pairs.
  Noncoprime pairs are removed absolutely beforehand. Theorem 24 does not see σ. ✔
* *Lemma 35* is the only place where the lengths enter. Its error is `AB·S²·min(A,B)^{−1/100}`, with `A=d₀YM≥M` and
  `B=N′`. So the relative error is `S²x^{−1/(200w²)}`, and after summing the ≤S² classes it is `S⁴x^{−1/(200w²)}`. The note
  writes only "power saving `x^{−1/(200w²)}`" (fix F6). The path primes give
  `log S≤2RK(J+1)l^{.07}≈l^{.42}√w=o(l/w²)`. ✔
* *Cubes.* With side `x^{−1/(2000w²)}` there are `x^{3/(2000w²)}` cubes. The interior error is
  `x^{(3−10)/(2000w²)+o(1/w²)}`. The boundary error is `x^{−1/(2000w²)+o(1/w²)}`, given that the boundary counts and the
  derivative bounds are `exp(o(l/w²))`. Those bounds follow from the explicit log-mass bound
  `O(RK(J+1)(l^{.07}+log J)+R log(URd₀Y))=O(l^{.43})`. The note's `x^{−1/(3000w²)}` is therefore conservative. It is
  negligible against `U^{−1900R}`, because `l/w² ≫ l^{.3}w^{5/4}`. The same holds for (8.7). ✔
* *Moments to pairings.* Each slope interval holds `O(d₀Y)` positions, and this count is independent of M versus N′.
  `(#_j)^{1/(2R)}≪1`. ✔
* No other use of `x^{1/6}` survives. Lemmas 30 and 34, which Hughes uses for M-side cancellation in (8.15), are **not**
  used by WIDE. This should be said explicitly (fix F6).

**Major arcs ("mean use").** The cancellation now comes from N_β alone.
* *(7), high moment.* I recomputed the bound
  `meas ≤ U^{2Hj}(x²+(4Y)^j)·(j!)^K(e^{O(K)}/Y)^j` from three inputs: the MVT with length `(4Y)^j≤x²`, the squared
  coefficient sum ≤ max·ℓ¹, and `Σ_b|c_b|/Y≤4·2^K` from `Σ_{b∈𝒜}1/b≤∏V_i≤1`. With `j≤2l/log Y≤8l^{.95}`, the log is
  `O(l^{.95}w^{3/2}+l^{.95}w^{5/4}+l^{.07})=o(l/w²)`. ✔ The claimed per-coefficient bound `e^{O(K)}/Y` uses
  `∏V_i^{−1}≤2^K`. ✔
* *Large-prime saving.* `(N′)^{−1/4}≤e^{−l/(8w²)}` beats `l^{O(1)}`, and so it gives `e^{−l/(10w²)}`. ✔ The characters are
  `λψ_dχ_q`, with conductor divisible by p since `4dq<p` (`d≤U⁴`, `q≤UT=U^{1001}`). GRH applies at height `≤2x⁵`. ✔
* *Central box.* On the exceptional set of (7): `exp(o(l/w²))·s₀^{−2}·e^{−l/(5w²)}`. Off it: `U^{−2H}` times (8.14) over a
  length `xTU³`, which is `U^{−2H+O(1)}/s₀`. The second copy runs over `s−t∈[−2xTU³,2xTU³]⊂[−x²,x²]`, so (7) covers it. ✔
  Cauchy in t and the unchanged tail then finish. ✔

**Challenge.** Could the major arcs secretly need cancellation on the a-side, as in §2.3? No. B_λ enters only through the
trivial bound `|B_λ|≪1` and the measure bound (7). The kernel transform bound of §2.3 does not depend on ξ. §7 is sound
as stated. It is essentially CORREL §6 transplanted to `U`-scale parameters, with (5) strengthened from `x^{o(1)}` to
`exp(o(l/w²))`, which the small N′ now requires.

## 2. §8: the all-split theorem

* **Expansion of `R₀−1`.** I checked the identity `R₀−1=Σ_kλ(k)C(n/k)` exactly for random sign vectors with up to 7
  large primes. ✔ The large-square exception (`≪XJ′/Z₀`) and the U⁵ truncations (40 extra moments, `O(XU^{−30})`) are
  fine.
* **Divisor moments.** I checked `(e+1)^j≤binom(e+2^j−1,2^j−1)` for j≤6, e≤79. ✔ The deletion bound
  `(8XJ′)^{1−2^{−j}}<X` holds for fixed j, since `log J′=o(log X)`. ✔ The "nested chain" justification in the text is
  obscure; the inequality is standard (fix F8).
* **Reduction to §7.** The Q-pair test is the key device. It forces a Q-prime into `m/u` in both cases, k∈Q and k∉Q, so
  `M≥X^{.18}/2`, while `N′=k>Z₀≥x^{1/(2w²)}`. ✔ None of the I and M tests at `n_s` depend on k beyond k∈Q, because
  `k>Z₀` exceeds all tested small primes. The Q-count adjustment `binom(c+1,2)=binom(c,2)+c` is a function of m. ✔ On the
  h side, `(a,s)=1` and "no band prime in `h/s`" make the factorization exact. ✔ The shift and modulus need
  `|ν|≤J′≤U` and `4su≤U⁴`. In (ii) these hold only for `A w(log w)²<w^{5/4}` up to constants. With `A≈4·10⁷`, that
  means `log₁₀w≳45`. This is asymptotic only and should be stated as an onset remark (fix F5).
* **(9) model comparison.** I re-derived the joint-versus-independent ratios: no hit `1+O(q^{−2})`, single hit
  `(1−1/q)^{−1}`, and the deleted double hits weighted by the conditional selection probability `O(1/q)` (order ≤ 2·mass).
  The error is relative to `m₀²`, as claimed. ✔ I checked the inversion majorant `binom(H,r)≤Σ_{j≥r/2}^r3^jbinom(T,j)`
  exhaustively for T≤8 with arbitrary doublings. ✔ The leading term `(27ew/r)^r` with `r=w^{3/2}` beats `U^{−20}`
  asymptotically. ✔ In (ii), `z=(J′)^δ` exceeds log p, so the I-factors **must** go through the inversion and not the
  exact CRT. The note does say "including the I factors"; the moduli stay `X^{o(1)}`. ✔ In (i), z=J′ leaves no
  exceptional primes `>z`. ✔
* **Profile exponent.** `−a` equals `−1+Σρ_ih_i(1−log ρ_i−log 2)`. ✔ The minimum of `g(ρ)=1−ρ+ρlogρ+ρlog2` is `1/2` at
  `ρ=1/2`, so `a≥(1+η)/2`. **(i) is vacuous unless `σ>a>1/2`.** The note never says so (fix F3). At the natural ρ=½ the
  cost `L^{−1/2}` matches the heuristic density of integers with only split prime factors, a good sanity check.
* **Sieve lower bounds and bounded differences.** Dimension one, `s=1/(2δ)>2`. The period is `e^{(1+o(1))J′}=X^{o(1)}`
  in (i). ✔
* **Chebyshev.** In (i) the exceptions are `L^{o(1)}/(J′m₀)=L^{−σ+a+o(1)}`. ✔ In (ii) they are dominated by
  `(log J′)³/z=(J′)^{−δ+o(1)}`, which gives the stated `(J′)^{−δ/2}`. ✔ For distinct multipliers, `W₁≤10τ≤10(J′)^{1/4}`
  gives in fact `(J′)^{3/4−o(1)}`, more than the stated `(J′)^{1/2}`. That is harmless.
* **`χ(n_s)=−1`** needs `p≡1 mod 4`. It also needs `n_s≡3 mod 4` (true) and reciprocity. §8 opens with "use again
  `p^{.049}≤X≤p^{.051}`" and does not restate the class of p. It is only inherited through §4's "remaining sections"
  sentence (fix F2).

## 3. §9: one further exact Type II transfer

I replayed the identities with an exact sympy script (p≈10⁷, p≡1 mod 4, 1824 all-split N=4cj−1): N | p+4u², k≡3 mod 4,
`x=cj·V`, credit `(u,x)=cj`, debt d<2cj, χ(N)=−1. **All passed. The single failure mode was `k<p`**, which fails when
`N³≳16p`. That is outside the note's regime (`N≤p^{.05+o(1)}`), so it is not an error, but §9 should state the size
inequality, just as it relies on the §5 lock sizes (`u²≤p^{.2+o(1)}`, `k≥p^{.95−o(1)}`, `x/k`, debt `≤p^{.05+o(1)}`).
These hold for `u=cjd≤p^{.1+o(1)}` (fix F7). The exception count is `Y(J′)^{−δ/2}=o(X e^{−10⁶w(log w)²})` for
`A>4·10⁶/δ`. ✔ Hensel and CRT give d. ✔ §9 is honest that `d/c<2j` "need not be a decrease". I agree that §9 does not
advance the debt and is correctly NULL.

## 4. Required fixes (by location)

* **F1 (§0, Label for §§7–9).** Add the dependence of §9 on §§4–6 and its inputs (DENSE, COUNT, FLIP, COVER, COSINE,
  CHARGE §3 lock). Say that GRH is now also used for `(−p/·)` twisted by characters mod `d·q`. Name Hughes Lemma 35 as
  the length-sensitive input.
* **F2 (§8 head).** State `p≡1 mod 4` (or point to §4) and `n_s<p`, and note that `χ(n_s)=−1` uses them.
* **F3 (§8 statement (i)).** Add "nontrivial only for `σ>a`, and `a≥(1+η)/2` with equality iff all `ρ_i=1/2`".
* **F4 (notation).** λ denotes both `(−p/·)` and Hughes's arc frequency in `B_λ`. Y denotes both the band product scale
  (§7) and the output scale (§8, §9). d denotes the modulus (§7), the debt (§9) and Hughes's d₀/D. a denotes both the
  exponent and `a∈𝒜`. z denotes both the sieve cutoff and Hughes's coordinates. M denotes both a length and the test
  M(n). Rename (e.g. `λ_p`, `a_exp`, `z_s`).
* **F5 (§8 / §0 Scope).** Onset: (ii) needs `J′²≤U⁴` and `|ν|≤U`, which is first true at roughly `log₁₀w≈45` for
  `δ∈[.1,.2]`. Add one sentence saying that this is asymptotic only.
* **F6 (§7 proof).** Write the Lemma 35 error as `S⁴·min(d₀YM,N′)^{−1/100}≤S⁴x^{−1/(200w²)}`. Say that Lemmas 30 and
  34 (the M-side major-arc inputs) are not used.
* **F7 (§9).** State the size checks for the lock explicitly (`u=cjd`, `4u²<p(N−1)`, `k≥p^{.95−o(1)}`), the condition
  `N<p`, and the source of "concentration".
* **F8 (§8.2, §8.3 expository).** Replace the "nested chain" justification with the standard `τ^j≤τ_{2^j}`. Delete the
  abandoned `2^r binom(T+r,r)` and `9^T` remarks, keeping only the majorant actually used.
* **F9 (§0 Result §§7–9).** Replace "at the appropriate profile cost" with the exponents: `L^{−σ+a}` in (i) and
  `(J′)^{−δ/2}` in (ii).
* **F10 (carry-over, outstanding since `2e93b544e`).** Pin CORREL `5b03c1cca` instead of `48288297a`. Add the "in
  conventional terms conditional on Dirichlet GRH" sentence. Define `log₂p`. Add the quantifier order. Fix the
  "superlogarithmic factor" sentence in §1. Add the F3 screen wording. These were required by REVIEW_WIDE_OPUS,
  REVIEW_WIDE_OPUSB and REVIEW_WIDE_OPUSC, and none is applied at `643c46606`.
* **F11 (screens).** Extend F1 so that it covers §7. The λ-twist nonprincipality uses p prime. At a square p,
  `(−p/·)·(−1/·)` would be principal and the class-mod-4 projection would kill the saving.

## 5. Coverage: checked and not checked

**Checked by hand against Hughes:** §8 pp. 30–37, Lemma 35's error term, Lemma 34's structure (to confirm it is
unused), and the CORREL §6 template. These cover all of §7 and §8.1–8.4 at ledger level, and the §9 arithmetic.

**Replayed** in one script (mktemp `/tmp/tmp.EQo1cJF46l`, `ulimit -v 2 GB`, under 90 s, sympy):
1. the τ-power inequality;
2. the R₀ expansion;
3. the min of g(ρ);
4. the inversion majorant;
5. the §9 identities;
6. the onset estimate.

**Not checked:**
* the growing-K Theorem 24 rerun of §2.1, for which I relied on the three earlier reviews;
* §§4–6 (outside this diff; only the count (4) is consumed);
* the internals of CHARGE §3, COVER, COSINE and DENSE;
* the GRH Lean check;
* the explicit fundamental-lemma constants;
* any numerical test of the analytic estimates, which is infeasible at scale.

There is no formalisation.
