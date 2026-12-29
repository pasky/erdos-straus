# Hostile cross-lab review: RANK §§4–7 at 2c4f6acb9 (Opus, reviewer D)

Object: `git show 2c4f6acb9:notes/z131/RANK.md`; diff `3545f7d20..2c4f6acb9` touches only that note (§0 header/screens + new §§4–7; §§1–3 body unchanged). No scripts or data in the diff.

**Verdict: ACCEPT-WITH-FIXES.** One genuine proof gap (2-adic, §4/§6). It breaks the argument as written, but a one-line repair closes it. Everything else in §§4–7 checks line by line. Triage NULL agreed; STATUS delta none agreed. No CLAIMED proof, nothing about ES itself.

## 1. Major fix (substance): `t` must be `3 mod 8`, not just `3 mod 4`

§4 says "Indeed `k≡3 mod 8`" for `k=(1+4Hb²)/t`, and §6 says "At an actual p with `p≡1 mod 8` and (5), the factor 2 is absent from V". Both need `t≡3 mod 8`, which is never imposed: §4 takes "primes `t≡3 mod 4` in `(T,2T]`" and §6 counts eligible t "in the progression 3 mod 4".

Proof: `b=b₀=(n₀+1)/4` is even (`n₀≡7 mod 8`), so `4Hb²≡0 mod 16` and `tk≡1 mod 16`. Hence `k≡t⁻¹≡t mod 8`. If `t≡7 mod 8`, then `k≡7` and `p+k≡0 mod 8`, so `x=HV` is even and `2|V`. Then `(b,V)≥2`, so the lift `G=H,u=b` has credit `≥2H` and debt `≤b/2`. The I-arrow (credit exactly H) and §5's roughness hypothesis both fail. The weight F in (9) only sifts odd primes, so the positivity argument of §7 can perfectly well select a term with `t≡7 mod 8`. The theorem is therefore not proved as written.

Replay: a toy (`p≡1 mod 8` prime, H prime with (5), b even, `t≤200`; scratch script in a mktemp dir, not committed) found `k≡t mod 8` in all 400 instances. All 216 instances with `t≡7 mod 8` had x even, and the displayed lift was never the unique minimum. Of the 184 instances with `t≡3 mod 8`, all had x odd. Separately, 224 of 300 `t≡3 mod 8` instances had the displayed lift as unique minimum without any roughness sieve. Every failure had V with a small prime factor (≤23), which is exactly §5's "fresh factor" mechanism.

**Repair:** impose `t≡3 mod 8` in §4. In §6 count eligible t in the progression `3 mod 8`, with the same GRH and Mertens bounds; only the constants change. Alternatively, sieve 2 into F. Nothing else moves.

## 2. Line-by-line checks that passed (hand-verified)

* **Tail identities (§4, (4)).** `4b_i≡1 mod n_i` gives `p+4b_i²b_{i+1}²≡p+b_{i+1}²/4`, so (4) is equivalent to integrality. Also `n_i x=b_i(p+b_ib_{i+1}²)`, `(V_i,b_{i+1})|p`, `d=b_i`, and the debt is `b_{i+1}`. The levels satisfy `k_i≡3 mod 4` and lie in `(0,p)`. `(−p/n_i)=1` gives `(p/n_i)=−1`. The successor is unique because `b_{i+1}<n_i/2`.
* **CHARGE §3 lock (2), checked against the source.** Initial lift: `R=H², W=H, D=1` from `t₀x₀=p(t₀+1)/4+H²` with H prime `>t₀+1`. The larger side is `64(x₀/k₀)²H⁸+4H⁶=X^{.48+o(1)}<k₀=X^{1−o(1)}`. Tail: the larger side is `≤X^{10β+o(1)}<X^{1−β}`, and `W=b_{i+1}>1`.
* **Initial level.** With `t₀≡3 mod 4` and `p≡−4h²`, `H≡h mod t₀`: `k₀≡3 mod 4`, `4|p+k₀`, credit 1, debt H.
* **Type I level (6).** It is integral by `H≡−(4b²)⁻¹ mod t`. `p+k≡0 mod H` because `k≡t⁻¹ mod H`. `0<k<p`. Subject to §1, `(b,V)=1` follows from roughness.
* **§5.** The reductions (7) are correct: `p≡4x mod k`, `(x,k)=(p,k)=1`, `(H,k)=1`. In the case `a=j=1` (I), `g≠H` gives `k|1+(2dz)²`, which is impossible for `k≡3 mod 4`. With `g=H`, the quotient `(1+4Hz²)/k≤t` is `≡k⁻¹≡t mod H` and `t<H`, so `z=b`. In the case `j=l=1` (II), the dividends `1+z², H+z² < k`. For the dividend `1+Hz²`, the quotient is `<t` and `≡t mod H`, which is impossible.
* **§5 counting.** The large factor lies in `≤2^{ω(k)+1}` unit classes mod k. The `+1` rounding term is absorbed because `q≪X/(HZ)`, and the harmonic sum over two factors is `≪L²`. Total: `X^{1−ρ+θ+2β+o(1)}`, and `θ+2β=7ρ/12<ρ`. The distribution of one copy of H is valid because H is prime.
* **§6, `μ` and `Var W≪_r μ`.** By backward induction, each vertex has a continuation count of 0 or 1, so the layer counts really are Bernoulli sums. This gives `Var S_i≤μ_i+σ_i²Var S_{i+1}`.
* **§6, eligibility and (8).** (8) is equivalent to `t₀∤p+k` given `H≡h`. If `q|b` and `q|pt+1`, then `q|p+k` for every H, so excluding these q is needed and correct. The eligible-t count `≫T/L²` holds uniformly in the digits, with an inclusion–exclusion error `2^{ω(b)}√T L²`.
* **§6, (9) and (10).** For `a≤D₀<H`, `a|p+k` is equivalent to `a|V`. Rosser/β-sieve weights depend only on the primes of a, so the "universal" restriction claim is right. The densities are 0 or `1/(q−1)`. The lift to `t²` costs a factor `(1−1/t)`. Errors: `D₀Y^{−1/2}L²=X^{−.029}`, against a main term `X^{−θ−o(1)}`.
* **(11)–(13).** The H-digits are independent given the small digits, and distinct t give distinct H-classes. The single-digit variance bound is applied correctly. The `4^{2r}∏(1+3/(q−1))≪L³` majorant is correct. Pairs with the same b and different paths contribute zero. For `b≠b′`, the number of t is O(1) because `t>X^{β/3}`, `t|b²−b′²≤X^{2β}`.
* **§7 transfer.** Every tested prime is `<X`, and the moduli are `≤X^{0.2}`. The GRH error `O(√X log²)` holds per monomial. The E mass is `X^{.06+θ+2β+.001}`, so the squared error is `X^{−.378+}`, consistent with the claimed `≤X^{−.36}`. Chebyshev gives `L^{35}(L^rX^{−γ}+X^{−θ})` (using `t₀≤2L¹²`), and the union over `(t₀,h)` costs `L^{24}`. The split `t₀` exists under GRH. The choice of `σ_r=min(γ,θ)/2` also dominates §5's saving of `5ρ/12`.
* **Quantifiers.** The exceptional set is a union over all tuples, counted with multiplicity, and `(t₀,h)` is fixed before the moments and chosen after them. This is sound. The closing caveat ("recovery of a prescribed p is missing") is accurate and honest.
* **Falsifier sanity.** No primorial obstruction applies (cf. SIGN §5 scope): the bands are powers of X, and no modulus above `X^{0.2}` is ever needed.

## 3. Form fixes (minor)

1. **§4, first paragraph, is garbled.** "…and the direct level exhibiting debt b much smaller than the direct level exhibiting debt H" has no verb. "The levels of the middle Type I lifts have not been compared by the large Type II lock" is unclear: say what is meant (presumably that no Type II lock is used at the I level, and §5 replaces it).
2. **§0, add a "Scope (§§4–7)" line.** It should say: dyadic `(X,2X]`, almost all `p≡1 mod 8`, fixed r, `σ_r→0` as `r→∞`, terminal debt `≍X^γ` (not 1), no prescribed p, GRH. Most of this is already in the Result line, but the template wants Scope.
3. **§6.** State explicitly that the per-vertex tail count is 0 or 1 by backward induction (as SIGN §5 does). That is what justifies "Bernoulli".
4. **Review line.** Update it to cite the reviews.

## 4. Coverage and not checked

Checked: every deduction in §§4–7 by hand; CHARGE §3 (2) and its hypotheses against the source; the SIGN §5 comparison claims. Replayed: the toy parity and minimum check (§1).

Not checked:
* §§1–3, which are unchanged in this diff;
* the constants of the lower fundamental lemma;
* exact GRH log powers;
* any large-scale numerical test of §5's deletion or of the moment bounds (these are asymptotic, with no effective onset).

## 5. Triage

NULL (partial descent, average over p) is agreed. The result strengthens SIGN §5's chain with a Type I first arrow, unique and unrestricted, at power scales. That is not STATUS material. It merits a WAVES line, noting the 2-adic fix.
