# Cross-lab hostile review (Opus) of z97 RECIPROCITY

* **Commit under review:** `9d89beb1d718532c62d83f4787aa4cb0c783d92f` (Astra), files `notes/z97/RECIPROCITY.md` and
  `scripts/z97_reciprocity.py`, read with `git show 9d89beb1d:<path>`. The commit is not an ancestor of this worktree's
  HEAD (`ac23519d4`).
* **Dependencies checked:**
  * FRONTIER §1, the e-slice/Type II form (`N=(p+e)/4`, `−1 ∈ {ab⁻¹ mod e : ab | N}`), against `Z62_INVERSEF.md` §3 and
    `notes/z84/GEOM_LATTICE.md` §2 Thm 1(II);
  * STATUS §1B, the Lean-checked Dirichlet GRH clause (unrefereed);
  * `data/z58/screens/*`;
  * FRONTIER §4 items 1–3 (F1–F3).
* **Reviewer:** Claude Opus (other lab than the author).
* **Independent engine:** this review wrote its own small sympy code and reused nothing from z97. It does direct
  opposite-pair enumeration, computes `N_k` over G-classes, and uses genuine characters of `(ℤ/t)^×/{±1}` built by CRT and
  primitive roots for odd composite t. Floating-point zero tests use tolerance 1e-7 or 1e-9. All runs used
  `ulimit -v ≤ 3e6` and took under 11 s each.

## 0. Verdict

| item | verdict |
|---|---|
| §2 Lemma: orthogonality identity, positivity test, parity test, trace over all orders r\|m including imprimitive ones | **Correct.** Replayed (§2 below). |
| §2 circular-unit and AM–GM bound `N ≥ (τ(D)+m−1)/(2m)` | **Correct.** Replayed on 547 totally positive cases with m prime. |
| §3 Theorem (relative trace and discrete Sturm–Hurwitz, signed reserve, generalized `a_i d_i` payment) | **Correct.** The proof is complete. Replayed on 60 001 instances (prime and composite t) and 926 genuine-character relative-trace evaluations. |
| §3 worked examples (1201/23, 2377/31, 3361/39) | **Correct,** including the 4/3361 identity. |
| §4 Proposition (GRH supply of `r=2`, `D=X/2^b`, `h>p^{.18}`) | **Correct as a conditional statement.** The §0 label omits the GRH condition (fix R2). |
| §2/§3 "falsifiers" (1201, 2377) and the 3361 motivation | **Literally true but misleading.** The (p/t)=−1 restriction is not part of the Type II criterion (fix R1). |
| §5 panel counts (F2–F4) | **Reproduced exactly** by an independent engine. The F1 wording is too weak (fix R3). The F2 reasoning does not cover §4 (O3). |
| Triage NULL, STATUS delta none | **Agreed.** Scoped promotion is not warranted beyond at most one FRONTIER §6 line (O1). |

There is no ES claim, and nothing here is CLAIMED. No mathematical error was found in the proved statements. The
required fixes concern scope and labels.

## 1. Mathematical checks

**Decoder.** With `h=X/(uv)` and `c=(u+v)/t`:

    1/(phcu) + 1/(phcv) = t/(pX),   and   1/X + t/(pX) = 4/p.

No Jacobi condition on p is used anywhere in the decoder.

**§2 Lemma.**
* For t prime, `G` is cyclic of order `m=(t−1)/2` (odd). `P(ζ^j)` equals `Σ_{uv=D} ζ^{j·log[u/v]}`.
* Summing over all j gives `m·#{ordered pairs with u/v ≡ ±1}`.
* `(u/v | t)=−1`, so the ratio is ≡ −1 and the diagonal is empty, because D is not a square.
* Together this gives `τ(D)/2 + Σ_{j=1}^{(m−1)/2} P(ζ^j) = m·N`, where N is the number of unordered pairs. Both
  implications (nonnegativity, and an odd sum) follow.
* The split of `Σ_{j=1}^{m−1}` by the order `r=m/gcd(j,m)` into real-subfield traces is correct, including imprimitive
  orders.
* Replay over 23 126 instances (p ∈ (1000, 8000), p ≡ 1 (4), signed prime t < 200, every D | X with (D/t)=−1):
  * the identity holds to 1e-6 everywhere;
  * the trace decomposition matches;
  * positivity always gives a pair;
  * in the 547 totally positive circular-unit cases (m prime, all `a_q` and `(e+1)a_q` ≢ 0), the AM–GM lower bound
    holds.

**§3 Theorem.**
* Mean over the coset `{ψ : ψ([r])=η^j}`: summing the characters that are trivial on ⟨[r]⟩ kills the classes outside
  ⟨[r]⟩. This gives `H_j = Σ_k N_k η^{jk}`, which is real because `N_k=N_{−k}`.
* `H_0 = Σ N_k ≥ 0`, so `H_0>0` is *equivalent* to some pair projecting into ⟨[r]⟩.
* The interlacing polynomial L has the same sign as `H_j` at every nonzero sample, and the abscissae
  `cos(2πj/h)`, `0≤j≤⌊h/2⌋`, are strictly decreasing. Hence `Σ_j L(cos 2πj/h) H_j > 0`.
* Chebyshev expansion and orthogonality then force `N_{±i}>0` for some `|i|≤c`. Wraparound is harmless.
* Sign: `(u·(v r^i)^{-1} | t) = −1` excludes `+1`, so `u + v r^i ≡ 0 (t)`, and `u·v r^i = D r^i | X` because `i ≤ c ≤ b`.
* The generalized `a_i d_i` version is correct by the same Jacobi argument.

Independent replays:
* *(A) Discrete Sturm–Hurwitz.* 60 001 instances: the first 400 primes p ≡ 1 (4) above 1000; all t ≡ 3 (4) below 400
  with (p/t) = −1, **composite t included**; every D with (D/t)=−1; r among the prime factors of X and {2,3,5,7},
  squared when (r/t) = −1. Result: whenever N ≠ ∅, `min_k min(k,h−k) ≤ c`, and the decoded pair is opposite. 0
  violations.
* *(B) Relative trace.* 926 comparisons of `H_j` computed from genuine characters of `(ℤ/t)^×/{±1}` against
  `Σ N_k η^{jk}`, at t ∈ {39, 23, 31, 15, 35, 55, 27, 51}. Maximum error 1e-13.

**Worked examples** (independent arithmetic, and engine (B)):

| example | values | pair |
|---|---|---|
| 1201, t=23 | X=306, D=34, r=3, h=11. `N={1,4,7,10}` (classes ±1, ±4 in exponent of [3]). `H=[4, .373, .546, 1.398, −3.229, −1.088]`, so c=1. Logs 7 and 8 confirmed by hand (`3^7≡2`, `3^8≡−17`). | (17, 6) |
| 2377, t=31 | X=602, D=301. The ordered ratios are 24, 29, 15, 22. Only 29 = −2 and 15 = −16 lie in ±⟨2⟩. h=5, `H=[2, .618, −1.618]`. | (7, 86) |
| 3361, t=39 | Jacobi (3361/39) = −1, (34/39) = −1, (5/39) = +1, `ord_39 5 = 4`, −1 ∉ ⟨5⟩, h=4. The ratios are 31, 7, 28, 34. `H=[2, 0, −2]`. | (34, 5) |

For 3361, `4/3361 = 1/850 + 1/(3361·170) + 1/(3361·25)` was checked exactly.

**§4 Proposition (rel. Dirichlet GRH).** The steps check out:
* `t ≡ −p (2^{b+2})` with p ≡ 1 (8) gives t ≡ 7 (8), so (2/t)=+1, and `(D/t) = (X/t) = (p/t) = (t/p) = −1` by QR.
* Since 2 is a square and −1 is not, h equals `ord_t 2`.
* Main term: `√p/(2φ(2^{b+2}))` is of order `p^{3/8}` (log-weighted), i.e. `≍ p^{3/8}/log p` primes.
* Twisted characters are nonprincipal (coprime moduli). Under GRH the error is `O(p^{1/4} log²p)`.
* There are `O(p^{.36}/log p)` primes of order ≤ `p^{.18}`, which is smaller than the main count (0.36 < 0.375).
* GRH is genuinely used: the twists by χ_p are sums over primes of length about √p, where nothing nontrivial is known
  unconditionally. The scope matches STATUS §1B ("Lean-checked Dirichlet GRH, unrefereed").

## 2. Errors and required fixes

**R1 (required, scope). The signed restriction (p/t) = −1 is not part of the Type II criterion, and it drives the
falsifier narrative.**
* The criterion uses only `uv | X` and `t | u+v`; the decoder never uses (p/t). The §2 Lemma and §3 Theorem need only
  (D/t)=−1 for the chosen subbudget D.
* Yet §1, the script (`probe` filters `negative(p,t)`) and every falsifier restrict to signed t.
* Independent check over all t ≡ 3 (4) below p with (p/t)=+1:
  * **2377** has unsigned hits at t=3 (X=595=5·7·17, D=5, pair (1,5)), at t=23 (D=60, (3,20)) and at t=63 (D=122,
    (2,61)). At t=3 we have m=1, so the plain b=0 positivity test passes vacuously.
  * The statement "Even testing all such D and primes, this misses p=2377" is therefore an artifact of signing.
* **3361** has the unsigned prime hit t=3: X=841=29², D=29, pair (1,29), so `4/3361 = 1/841 + 1/(3361·290) + 1/(3361·8410)`.
  * "3361 has no signed-prime hit through 999" is true as worded.
  * But the move to composite t=39 is not needed to get a Type II solution at 3361.
  * For reference: over **all** t < 3361 (prime or composite) with (p/t) = −1, t=39 is the *only* level with a hit.
* **1201 is robust.** It has no unsigned hit at any t < p. The §2 "first falsifier" (no total-positivity certificate at
  any signed prime level) stands, and it also stands with unsigned prime levels included.
* **Panel effect** (prime t ≤ 127, positivity test only):

  | panel | signed only | unsigned t allowed |
  |---|---|---|
  | star zeros | 12/14 | 14/14 |
  | G-star zeros | 31/38 | 37/38 |
  | composite zeros | 192/285 | 240/285 |

  The signed figures reproduce z97 exactly. Most of the gain comes through t=3, where the test is vacuous: it is the
  classical "X has a divisor ≡ 2 (3)" family.
* **Fix:** state explicitly that signing is a self-imposed restriction. Reword "misses 2377" as "misses 2377 among signed
  prime levels; the unsigned level t=3 succeeds". Note the t=3 hit at 3361.

**R2 (required, label).** §0 reads "PROVED (elementary test); EVIDENCE (finite tests)". The §4 Proposition is PROVED
only rel. the Lean-checked Dirichlet GRH (unrefereed, STATUS §1B), and §0 should say so. The finite examples are exact
replayable computations: they may stay EVIDENCE or be labelled CERTIFIED (script and this review).

**R3 (minor, required wording; the conclusion is true).** F1 says "No prime t has the required negative symbol at an odd
square". That covers only the signed choice D = X with prime t. The theorems allow composite t and arbitrary subbudgets
D, so the needed statement is stronger:
* For n = m² odd and *any* t ≡ 3 (4), every D | X has `(D/t) ≠ −1`.
* This is the FRONTIER §4 item 1 kernel form: every prime ℓ | X coprime to t has `(ℓ/t) = (−t/ℓ) = +1`, and 2 | X forces
  t ≡ 7 (8).
* Replayed: odd m ≤ 119, all t ≡ 3 (4) below m², all D | X, 652 456 cases, 0 negative symbols.
* Fix: rephrase F1 in terms of D and all t.

## 3. Optional changes and assessment

**O1 (assessment; candidate FRONTIER §6 line).** The contrapositive of the §3 Theorem gives `c ≥ d_min`, where `d_min`
is the least wrapped exponent `min(k, h−k)` with `N_k>0`. So the sign-change certificate is never stronger than checking
`d_min ≤ b` directly. A proof would have to bound sign variation without locating the support of `N_k`. That is the same
lower-tail statement in Fourier form (B2).

Measured in the §4 regime (25 qualifying t at each of p ≈ 10⁹, 10¹⁰, 10¹¹, with b = 3, 4, 4):

| quantity | observed |
|---|---|
| `H_0 > 0` | 61 of 75 |
| `c ≤ b` | 0 of 75 |
| typical c | ≈ h/4 (e.g. 12 394 at h = 50 351) |
| `d_min` | in the hundreds to tens of thousands |

The note's "Gap" paragraph is honest. This adds that the gap is quantitative (logarithmic b against polynomial c), not a
missing lemma. Suggested one-liner: "Relative-trace sign variation (z97 RECIPROCITY): `c ≥ d_min` always; at `r=2`,
`D=X/2^b`, GRH-supplied levels give `c ≈ h/4 ≫ b`; ends at B2."

**O2.** The 3361/t=39 example is exactly the circular case the note warns about: D = u = 34, r = v = 5, b = 1. It should
be flagged as such, not only as "not a new family".

**O3 (F2).** The remark "t ≡ 3 (8) precludes numerator 8 at p ≡ 1 (8)" does not apply to §4, where t ≡ 7 (8). There
`X₈ = X/2` and the same r=2 construction runs with reserve b−1, so the §4 supply is numerator-blind. F2 currently passes
only because the certificates are sound. Checked: the numerator-8 analog (`8X=p+t`, t ≡ 3 (4), any sign, t < 8p) has no
opposite pair at 17 or 241, so no certificate can fire. Any future forcing step (`c ≤ b`) must still be screened against
8/17 and 8/241.

**O4.** F3 at 4545 holds for the same soundness reason: there is no opposite pair at any t < 4·4545, whatever the value
of gcd(t,n).

## 4. Replay coverage

| check | result |
|---|---|
| z97 script as committed (`timeout 90`, `ulimit -v 2e6`) | Runs in 0.75 s; all internal asserts pass. Output matches every §2–§5 number: the star panel gives odd 14, psd 12, turn 13; G-star 37 / 31 / 34; R₈ 12/12 psd; composite odd 247, psd 192, turn 218; 3361 gives `{}`; 1201 turn only `(23,34,3)`; 2377 odd/pair only, which terminates the loop. |
| Independent engine | It reproduces the 1201 and 2377 all-prime-t claims (no psd at any signed prime t; 1201 turn only at t=23, D=34, r=3; 2377 no single-prime generator reserve), the 3361 prime-t emptiness up to p, and all panel counts. |

## 5. Not checked

* Lean: no formalization exists, and none was attempted.
* The analytic constants in §4 beyond orders of magnitude.
* Whether "omitted Euler factors" are handled precisely, i.e. a written GRH-PNT citation with explicit dependence on the
  conductor. This is standard, and was checked only at that level.
* Literature priority of the discrete Sturm–Hurwitz/relative-trace formulation. It is a standard Fourier tool, and no
  earlier campaign note uses it for ES; the orthogonality identity itself is routine (compare the BM level-count
  expansions).
* Composite-p claims beyond the panel counts ("no strict Type II inference at composite inputs") were not analysed.

## Appendix: core of the independent engine (`/tmp`, not committed)

```python
def opp_pairs(D,t): return [(u,D//u) for u in divisors(D) if u*u<D and (u+D//u)%t==0]
def Gclass(x,t): x%=t; return min(x,t-x)
def Nk(D,r,t):  # ordered uv=D with [u/v]=[r]^k
    reps={}; y=1; k=0
    while Gclass(y,t) not in reps: reps[Gclass(y,t)]=k; y=y*r%t; k+=1
    N={}
    for u in divisors(D):
        c=Gclass(u*pow(D//u,-1,t),t)
        if c in reps: N[reps[c]]=N.get(reps[c],0)+1
    return N,k
H_j = sum(n*cos(2*pi*j*k/h) for k,n in N.items()), j=0..h//2;  c = sign changes ignoring |H|<1e-7
```
