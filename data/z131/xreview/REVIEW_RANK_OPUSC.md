# REVIEW_RANK_OPUSC — independent hostile cross-lab review of `notes/z131/RANK.md` at `2c4f6acb9`

Reviewer: Claude (Opus), side-agent z131-rrankc. Author lab: GPT (Astra). Read via `git show 2c4f6acb9:notes/z131/RANK.md`;
the diff `3545f7d20..2c4f6acb9` touches only that note (adds §§4–7 and the §0 lines for them; no scripts or data).
Auxiliary sources read: CHARGE §§1,3 (`notes/z129/CHARGE.md`), SIGN §0 and §5 (`notes/z129/SIGN.md`), and Bourgain–Garaev
Theorem 8 (rendered page 7 of `sources/lit2026/arxiv-1211.4184-bour-gar-reciprocals.pdf`).

## Verdict

**ACCEPT-WITH-FIXES.** Triage NULL agreed. STATUS delta none agreed. No CLAIMED proof, no ES consequence.

One real error, found by hand and confirmed by a numerical counterexample. It is local and has a one-line fix: §4's
"`k≡3 mod 8`" is false for half of the allowed t (§A1 below). As written, §§4–7 do not prove the stated `(H,b₀)` pair
or the roughness of V when `t≡7 mod 8`. Requiring `t≡3 mod 8` fixes this without changing any exponent or claim.
Everything else I checked in §§4–7 holds line by line at the stated level of detail.

## A. Required fixes

**A1 (§4 after (6), §6 before (9), §6 eligibility; substantive but local).** `b=b₀` is even, since `n₀≡7 mod 8`. Then
`4Hb²≡0 mod 16`, so `kt=1+4Hb²≡1 mod 16` and **`k≡t⁻¹≡t mod 8`**. The t-band only asks for `t≡3 mod 4`. If `t≡7 mod 8`,
then `k≡7 mod 8`, `p+k≡0 mod 8` for `p≡1 mod 8`, and x is even. Thus `2|V`, so the even b gives `(b,V)≥2`. The Type I lift
`G=H,u=b` then has credit `≥2H` and debt `≤b/2`, not `(H,b₀)`. Moreover the sieve (9) runs over odd primes only, so a
positive F does **not** certify that V is Z-rough, and §5's hypothesis fails. Counterexample (toy, `toy2.py`):
`p=97≡1 mod 8, t=7, b=2, H=17`. Here `H≡−(4b²)⁻¹ mod 7` and `p≡−t⁻¹ mod 17`, so (5) holds. This gives `k=39≡7 mod 8`,
`x=34`, `V=2` and `(b,V)=2`, and the displayed lift actually has credit 34 and debt 1. A brute-force check of 2,000+
`(t,b,H)` triples with `t≤199` confirms `k≡t mod 8` throughout.
*Fix:* take `t≡3 mod 8` in §4's t-band and in §6's eligibility count ("in the progression 3 mod 4" → "3 mod 8"). This
changes the eligible count by a factor of 1/2. The sentence "At an actual p with `p≡1 mod 8` and (5), the factor 2 is
absent from V" then becomes true. Alternatively state the parity rule `t≡3 mod 8` iff b is even.

**A2 (§0 Review line).** Record the reviews. Note that §§1–3 and §§4–7 are separate experiments with different inputs,
which §0 already does.

## B. Recommended (clarity; not errors)

* B1 (§7, first line). The transfer is to "p uniform on the primes in `(X,2X]`", but the theorem is about `p≡1 mod 8`.
  This is harmless, because W and E test only odd digits, so the bad set among all primes contains the bad set among
  `p≡1 mod 8`. The 2-adic condition is used only to interpret (9) as a lower bound. Say so in one clause.
* B2 (§2, Bourgain–Garaev). Theorem 8 bounds the sum by a **product** of two factors, each raised to the power
  `1/(2k₁k₂)=1/200`. With `N₁=N₂=⌊p^{1/19}⌋`, the note's "`(N⁹/√p+√p/N¹⁰)^{1/100}`" is the product of two equal factors.
  So the saving `1/3800>.00025` is correct, as is the log factor `(log p)^4`. A clause such as "the two equal factors
  multiply" would save the next reader the check I made. The weights `α_i`, supported on primes in `(N/2,N]` and on the
  residue restrictions, are admissible.
* B3 (§6, after (9)). The "universal combinatorial lower weights" parenthetical is unnecessary. The standard property
  `Σ_{a|m}λ_a⁻≤1[m=1]` for every `m|P(Z)` applied to `m=gcd(p+k, ∏_{2<q≤Z, q∤tt₀} q)` already gives the restriction
  `(a,tt₀)=1`. Primes with density zero only enter the main term.
* B4 (§4). Say explicitly that b₀ is even, and why `n₀≡7 mod 8` was chosen. As written, its only role is the parity in A1.

## C. What I checked, and how

**§4 arithmetic (by hand).** The integrality of (6) from the first two congruences of (5), and `H|p+k` from the third.
`0<k<p` and `k≡3 mod 4`. The mod-8 claim fails as in A1. `(b,V)=1` from roughness and `b<Z` (`β=ρ/4`). The tail
identities `x_i=b_iV_i` and `n_iV_i=p+b_ib_{i+1}²` (via `4b_i≡1 mod n_i`). Also `D=(b_ib_{i+1},b_iV_i)=b_i`,
`(V_i,b_{i+1})=1` and `W=b_{i+1}>1`. CHARGE §3 (2) at the tail holds: the larger side is `≤X^{10β+o(1)}`, against
`k≥X^{1−β−o(1)}`. At the initial level, `t₀x₀=p(t₀+1)/4+H²` and `H>(t₀+1)/4` give `D=1`. The larger side of (2) is
`64(t₀/4)²H⁸=X^{.48+o(1)}<k₀`. The labels are negative: `(n_i/p)=(p/n_i)=(−1/n_i)(−p/n_i)=−1`. The bands for H, t,
`n_i` and `t₀` are pairwise disjoint for large X. The `n_i` exponents are `β, β/2, β/4, …`, and `θ=β/3` is none of them;
it lies strictly between `β/2` and `β/4`.

**§5 (line by line).** The factorization `x=G′d′v′` with the single copy of H distributed is exhaustive. Congruence (7)
II follows from `p≡4x mod k` and `(x,k)=1`, and (7) I from the definition. The case `a=j=1` in I: `g≠H` would make −1 a
square mod `k≡3 mod 4`, so `g=H`. Then the quotient `≤t<H` is `≡t mod H`, which forces `z=b` and the displayed lift; this
gives uniqueness. The case `j=l=1` in II: `1+z²` and `H+z²` are `<k`, and the quotient of `1+Hz²` is
`≤t(1+Hb²)/(1+4Hb²)<t` and `≡t mod H`, which is impossible. In the remaining cases one slot is `>Z`. The class count for
that slot is `X^{o(1)}` (linear, or `≤2^{ω(k)+1}` square roots). The count of V per `(H,t,b,z)` is
`X^{o(1)}(X/H)(1/k+1/Z)`, with the `+1` rounding absorbed via `q≤X/(HZ)`. Summing gives `X^{1−ρ+θ+2β+o(1)}=X^{1−5β/3+o(1)}`.
The bound needs only `k>Z` (`k≈X^{.06+2β−θ}`), and the count is over inputs p with no cancellation. Correct.
*Replay:* `toy2.py` (below) built 3,601 toy instances of (5)–(6) with `t≡3 mod 8`, `t<H`, `k>H+b²` and `H²∤x`. It
brute-forced all 689 competing lifts of debt `≤b` over both types and all `G|x`. **None** lies in the two deterministic
cases: every competitor uses a nontrivial factor of V in the counted slot. This matches §5's claim that only V-factor
competitors survive, which roughness plus counting then excludes. The toys are far from the asymptotic sizes, so they test
only the deterministic case analysis.

**§6 (line by line).**
* Successors: `b_{i+1}<n_i/2` with distinct squares, so each vertex has at most one successor. The layer recursion with
  Bernoulli sums of mean `W_{i+1}Σ1/(n_i−1)` gives `μ≍_r X^γ/L^r`. The induction `Var W_i≤EW_i+s_i²Var W_{i+1}` gives
  `Var W≪_r μ`.
* Eligibility depends only on digits below Z, since the primes of b are `≤X^β<Z`. The count `≫T/L²` follows from the
  product `Π_{q|b}(1−1/(q−1))≫1/log log X`, with inclusion–exclusion error `2^{ω(b)}√T L²`.
* (8) is equivalent to `t₀∤p+k`.
* (9): F is at most the roughness indicator once A1 is fixed. If `F>0` then V is Z-rough.
* (10):
  * `q|p+k ⇔ pt+1+4Hb²≡0 mod q`, which is linear in H. The class has density 0 if `q|b` (by eligibility) or if the class
    is 0.
  * The condition `t∤p+k` removes exactly one of the t lifts of the H-class to `t²`, because `t∤b`.
  * The moduli are `≤t₀t²D₀`, and the GRH error is `D₀Y^{−1/2}L²≪X^{−θ}`.
  * The fundamental lemma at `s=.001/ρ>10` gives the main term `≫1/(Tt₀L²)`.
* The lower bound `S≥c₁W/(t₀L⁴)` holds pointwise in the digits.
* (12): conditional independence across H. Distinct t give distinct classes `−t⁻¹ mod H`. For a single uniform unit digit,
  `Var f≤E f²=Σ_t c_{H,t}²/(H−1)`.
* The pair bound `Π(1+3/(q−1))·4^{2r}≪_r L³` is correct, using the absolute value of the divisor sums and
  `Pr[q|p+k]≤1/(q−1)`.
* For a single path, `Σ_{t,H}1/(H−1)=O(1)`.
* Two different paths with the same b cannot both succeed, because a successful path is determined by n₀.
* For `b≠b′`, `t|b²−b′²≠0` with `t>X^{β/3}` and `|b±b′|<X^β` allows `≤6` values of t, each giving `O(1/T)`. Hence (13).

**§7 (exponent level).**
* Each monomial prescribes at most one class per prime. The moduli are `≤X^{.2}`, so GRH gives an error of
  `O(X^{−1/2}L³)` per monomial.
* The number of paths is `X^{β(2−2^{−r})}`.
* The mass is `X^{.061+θ+2β+o(1)}`, which squares to `X^{−.378+2θ+4β}≤X^{−.36}` after multiplying by the error. This is
  negligible against the Chebyshev threshold `≈μ²L^{−32}`.
* Chebyshev gives failure probability `L^{O(1)}(L^rX^{−γ}+X^{−θ})`. The union over `(t₀,h)` costs `L^{24}`.
* For each p we choose a split `t₀≡3 mod 4` and h with `p≡−4h² mod t₀`. Then `H≡h` gives `t₀|p+4H²`.
* Together with §5 this yields `σ_r=min(γ,θ)/2`.

The "uniformity over all `(t₀,h)` before fixing the p-class" step is legitimate. The bad set is a set of p, and only a
log-power of pairs is involved.

**"Actual unrestrictedness" (the main stress point).**
* At II (initial and tail), CHARGE §3 is an unrestricted lock over all G and both types, and its inequalities hold with a
  large margin. Toy replay `tail.py` (below):
  * 59 tail levels with CHARGE (2) satisfied (`p∈(2·10⁸,4·10⁸)`): the brute-force minimum debt equals `b′` in all 59.
  * 8 initial levels: minimum H with credit 1 in all 8.
* At I the unrestrictedness is genuine: §5 covers every `G′|x` and both types, conditional on V being Z-rough (all
  primes, including 2 after A1) and on p lying outside the §5 counted set.
* The note correctly says that a prescribed p is not recovered: the deletion is over inputs.

**§§1–3 (lighter: key deductions only).**
* The D=1 argument: `t₀≡1 mod Q` gives `t₀+1≡2 mod Q`, and B avoids `t₀+1`.
* (1) gives `t≡3 mod 4`, since Mordell-class primes are `≡1 mod 8`.
* Bourgain–Garaev Theorem 8 as in B2. Its error budget `p^{4η−.000263}` is below the main term `p^{−δ}/L²`, with
  `δ=.00004` and `η=δ/8`.
* Large primes dividing λ: `T₀=o(N²)` gives one t per `a_i`.
* Reciprocity `(r/t)=(−t/r)=(p/r)` for `t≡3 mod 4`. This was replayed for 862 `(p,r,t)` triples.
* The rank-failure count and the `2^{−m}≈L^{−69}` loss.
* The choice of f gives `f|k`, which kills Type II for every coefficient supported on H.
* Identity (2): `tx=H(λ+Db²)` with `GD=H`.
* The guard:
  * `C≫√H p^{δ/2−o(1)}>PN·p^{δ/2−o(1)}`, so both large primes divide C.
  * `t′<Gt+1`, and `Gt<4C`, so `t′=t`.
  * `G′(d′h)²=G(Db)²` with squarefree G and G′, which gives an identical lift.

I found no error in §§1–3 at this depth. The §0 restriction "credits supported on H or `≤p^c`" is stated honestly.

## D. Coverage pins: what was not checked

* No independent re-proof of Bourgain–Garaev Theorem 8. I checked only its statement and the exponent arithmetic.
* Not checked: the GRH prime-character and progression inputs, or the explicit constants of the fundamental lemma
  ("dimension ≤2, s>10 suffices" was taken as standard).
* No toy test at asymptotic sizes. The scales here (`ρ<10⁻⁴`) are numerically vacuous. The §5 and tail toys test the
  deterministic arithmetic only.
* No literature or priority audit of power-scale mixed chains, beyond the SIGN §5 comparison.
* §§1–3 were checked at key-step level, not every constant. In the §2 rank deletion, the count of s per class mod B was
  accepted at the level written.
* No Lean.

## E. Falsifier screens

The F1–F4 lines are accurate. F1 holds: at an odd square p, `(−p/n)=−1` for every `n≡3 mod 4`, so (4) never holds. There
are no predictions at 131, 241, 4545, 409, 2521 or 3361. The note claims no ES solution and no improvement to the ES
exceptional set. The label "PROVED rel. …" is appropriate for §§4–7 once A1 is fixed. The scope phrase "with a
power-saving exceptional count, at primes `p≡1 mod 8`" is precise.

## Replay scripts (scratch, not committed; reproduce by copying)

`toy2.py` checks the parity counterexample and the §5 brute-force case analysis. `tail.py` checks the CHARGE lock at the
tail and initial levels by brute force, and the reciprocity in §2. Each ran under `uv run --offline --no-project --with sympy`,
`ulimit -v 2000000` and `timeout 90`, in a single process using less than 1 GB, with runtime under 60 s.
