# Hostile cross-lab review — z131 COSINE (Opus, reviewer B)

Target: `git show 51ae2e9cb:notes/z131/COSINE.md` (131 lines; the only file changed in `a0563abc2..51ae2e9cb`
restricted to notes/scripts/data — the diff has no scripts and no data).
Author lab: Astra (GPT). Reviewer: Claude Opus. Repository state: internal only, not refereed.

**Verdict: ACCEPT-WITH-FIXES.** The fixes are about form and exposition. I found no gap in the deductions and no
failure of the exponent margins. Label PROVED-relative is appropriate **as a relative statement**, since every
internal input is itself `Review: none` (see F1). Triage NULL / STATUS delta none: agree. No CLAIMED proof of ES.
Nothing here gives debt 1.

## 1. What I checked, and how

Inputs I read at the pinned commits, checking **statements and interfaces** (proofs were not re-derived unless
said so): DENSE §4 `c86bc08d7`; FLIP §3.1 "uniform variant (F only)" `56f6ae5e3`; COUNT §§2–3 `e3bf33684`; DUAL §§1–3
`43e4c4382` and §5 (esp. §5.4) `08b2b42d6`; CORREL §1, §4, §5 incl. (4b) `032665d07`; COVER §§1–3 `d0f247406`
(the §2 proof was read in full, the §1 probability lemma only skimmed).

**Not checked:** the Hughes adaptation (CORREL §2–3), COVER §1's random-shift lemma, the DENSE §§2–4 proofs, CHARGE
§3, BIT §2 locks, the FLIP §3.1 moment proof, the GRH input, and the Bonferroni/CRT error bookkeeping beyond order of
magnitude.

Replays (`uv`, mpmath/sympy, one process, under 10 s each, `mktemp -d` scratch):
* **Numerics in §§2–3** (mpmath, 30 digits). Results:
  * `D(.81)=.0193160`, so `η+τD(a)=.01931606<.01932`.
  * Entropy function `f(z)=(1−r)D(z)−D(a)−D(z−a)`: `f′(1.853)=+8.9e−4`, `f′(1.854)=−3.05e−5`, `f(1.854)=−1.814e−5`. The
    true maximum is `−1.8144e−5` at `z=1.85397`, and a grid on `[a,50]` gives max `−1.857e−5`. So (3) holds.
  * `Φ(.543)=.0097099`, `Φ′(.543)=−.00627`, `Φ′(.544)=+.0165`. The true minimum is `.0097091`, above `.00969`.
  * `A/(1−r)=.27733`, `q=13.347`, `D_t(.45)=.02029>A` and `D_t(.77)=.02237>A`, so `.45<v<.77` follows.
  * Brute force of (5) over `v∈[.45,.77]` (step `1e−4`) × `e∈[0,A−d]` (41 points), with the actual rounding rule and
    the worst admissible `β=A/(1−r)−q(d+e)`. Minimum of `σ−D(ρ)−β−.005` is `+.00167` (at `v=.5432, e=0`). The asserts
    `(v−ρ)ℓ≥e+.0005` and `ρ>.42` held throughout.
  * `D_τ(ρ)−D(ρ)<0` at both ends (≈`−6e−8`), and `(ℓ+.9)` cost constant `2.298e+.00131 ≤ 2.31e+.0014`.
* **Identity (1) / the exit lift** (sympy): 3176 toy cases. Primes `p∈{1009,1801,2689,3361,10009}`, all `≡1 mod 8`;
  `b<40`; `s≤5`; every squarefree `g|b`; every root `c` of `c²≡−4pg mod n`. Checked: `n|p+4gu²`, `k≡3 mod 4`, `x=bsV`,
  `nV=p+(bs/g)c²`, `(u,x/g)=bs/g`. There were 0 failures. This is algebra only. Sizes like `0<k<p` and the CHARGE lock
  are not tested at toy scale.

## 2. Line-by-line on the main deductions

**§1 statement.** This is consistent with COVER §3 (`d=bs/g, u=dc, x=bsV, (V,c)=1` because `c<p`) and with DENSE
§4 at `B=Z=1` (giving `H>4b`). `ω(g)≤vw<.77w≤w` holds, and g's support in `M′⊂M` makes COVER's "every g supported on the
M-primes of b" applicable.

**§2.**
* W-mass `≥L^{−.019323}` after the tail deletions and pigeonhole over `L^{o(1)}` profiles. N is fixed (≈10⁷ blocks),
  so the profile count is `O(w)^N=L^{o(1)}`. Correct.
* FLIP §3.1's variant needs `h_i≤ε/2`. Here `ε=10⁻⁶` and `h_i≤10⁻⁷`. `α=.81∈[.5,1]`, and the unrounded
  `max(t_i,α)` entropy is explicitly allowed there. Correct.
* (2) is COUNT (4) with the b list restricted to M′ (hit mass `tw+o(w)`, no-hit factor `L^{−t−τ}`). There are no b
  constraints on `M∖M′`, which is legitimate for an upper bound. Correct.
* Unweighted mass `≥L^{−.019323−Δ−.000001}=L^{−β+.000006}`. Combined with (2) this gives `e≥.000005−o(1)`. Correct.
* `d+e=A+Δ−I≤A+(r−1)I≤A`. Then (4) follows from `β≤A+r(β−d−e)`. Correct.
* The identity `H−1−rD(z)=(1−r)D(z)−D(a)−D(z−a)` checks by hand. For `z<a` the term is `−1≤rD(z)`. Prefix sums
  are dominated by the full sum because `D≥0`. Correct. (Wording: see F3.)

**§3.**
* Rounding: `e≤A−d≤A` gives `ρ≥.45−(A+.0005)/ℓ−.0001>.4212`. This is used but not written (F4).
* The cost bound `(ℓ+.9)(v−ρ)` uses `−log(.42)=.8675<.9`. Correct.
* `ρℓ−D(ρ)−β ≥ Φ(v)+(q−2.31)e−.0014−o(1) ≥ .00829`, which exceeds the needed `.007`. The replayed minimum margin
  is `.00167` above the target.
* CORREL §1 at `A=B=1`: `S⊂[1,L]` since `σ<.534`. `μ=L^{−D_τ(ρ)+o(1)}≥L^{−1}`. `M⊂P₀=(L¹⁹,X^{1/w²}]` and the bands
  lie in M, so `ω_M(n)=⌊ρw⌋` exactly. The exceptional mass `D₀L^{−σ+D_τ(ρ)}≤L^{.0002−β−.005}` is `o(L^{−β})`.
  This is the same pattern as DUAL §5.4 and is correct.
* (6): the bookkeeping is reproduced by hand. The b factor is `e^{−tw}(tw/2)^{vw}/(vw)!→L^{−D_t(v)−vℓ}`. The n
  convolution is `e^{−τw}(2τw)^m/m!→L^{−D_τ(ρ)+ρℓ}`, F gives `L^{−I}`, and the outside-M harmonic term gives `L^η`.
  The total is the stated exponent.
  * The GRH input on the shortened range is fine: `∑_{r>L²⁰}χ_f(r)/r≪log²p·L^{−10}`.
  * The obstruction step (DUAL §3) needs only `(r/n)=1` at every column, which holds for any subset of primes of b.
    Deleting columns would cost, but restricting the column set does not invalidate the step.
* Markov: `−β−.0005+η+.00005<−β`. Correct.
* The pair supply exponent is `≥−β+σ−D(ρ)−.00025>.0047`, which supports "`>XL^{.004}`".
* COVER interface:
  * `ρ≤2`, `C=19` and `γ<ρℓ` are as required.
  * `s≤L^σ` with `σ<γ`, `K=2≥1+σ`, and the inverse multipliers for `D₀≤L²` all fit.
  * `(D₀,n)=1` because `D₀|s`.
  * The interval is `D₀nL^{−γ}≤8XL^{−.0008}<Y`, which needs `log L>3466`. That is fine non-effectively (F6).
  * `(Y,2Y)⊂(1,b)`.
* **Uniformity over g and labels (asked by the parent).**
  * COVER's exceptional set is independent of g and covers every squarefree g supported on `M`-primes of b,
    simultaneously for all `s≤L²`.
  * CORREL's S is fixed before b.
  * Only one `D₀` and one class are needed, so no union over `D₀` is required.
  * There are finitely many `(ρ,σ,γ)`.

  I found no point where a choice made after observing signs breaks an estimate.

**§4 (the sharpest new claim).**
* Fibre bound: n divides `c²+4pg`, n determines `bs`, and `s≤L` then determines b. So there are at most `Lτ₀(F_g(c))`
  pairs per `(g,c)`. Correct.
* (7):
  * `F_g≤4X²+4pG_*≤X²²`.
  * There are at most 88 large prime factors with multiplicity, and at most 89 greedy blocks.
  * τ₀ is submultiplicative, so splitting prime powers across blocks is harmless.
  * Root counts: 1 root at `r|g` for k=1 and none for k≥2 (valuation one, since p is not in M′); at most 2 roots for
    other odd r; at most 8 at powers of 2.
  * Euler product is `≪(log X)^{2^{201}+O(1)}`, with C absolute.

  Uniform in g. Correct.
* The number of g is at most `G_*=exp(wL^{.599})`. Cauchy–Schwarz then gives `XL^{1+C/2}exp(wL^{.599}−L^{.6}/2)=o(X)`,
  while the pair supply is `>XL^{.004}`. So more than `Xexp(−L^{.6})` distinct c. Correct. The onset is astronomically
  large because C is about `2^{201}` and N about 10⁷, but no effective onset is claimed.

**Scope and labels.** "Distinct debts at fixed p, not histories; no third strict transfer; no minimum over levels"
is accurate. "What is missing" is candid. It correctly says why the `n≡−1 mod 4g` condition is not exploited and why
the cardinality charge over g loses a stretched exponential. The F1–F4 screens are present and fit.

## 3. Required fixes (by location)

* **F1 (§0 Label).**
  * Add a pin for [CHARGE](../z129/CHARGE.md) §3. It is used in §3, and DENSE pins it at `a0563abc2`.
  * Say explicitly that all seven cited z131 inputs are themselves `Review: none`. So this is PROVED relative to an
    unreviewed internal chain plus Hughes-as-adapted and GRH.
* **F2 (§2–§3 notation).** Several symbols collide:
  * `A=.01933` against CORREL's `A=1` and COVER's `A=30`;
  * `d=D_t(v)` against `d=(u,x/G)` of §1;
  * `D₀` against `D(·)`, `D_t`;
  * `F=b²+4p` against CORREL's Boolean F;
  * `r=.9303` against primes r;
  * M against CORREL's multiplier count.

  Rename, for example, `A→A_W`, `d→d_b`, `r→κ`.
* **F3 (§2, after (3)).** The sentence "Its tangent there bounds the maximum" is incomplete as written. The tangent
  at 1.854 alone gives about `+2.4e−5` near `z=a`, because `f′(1.854)<0`.
  * Add: the maximum lies in `(1.853,1.854)` by `f′(1.853)>0` and concavity. On that interval the tangent gives
    `<−.000018+.00004·.001<0`.
  * Likewise for Φ in §3: the minimum lies in `(.543,.544)`.
* **F4 (§3, first paragraph).** State `e≤A−d≤A` (from `Δ≤rI≤I`), which is what yields `ρ>.42`. Also state where
  `.42<ρ` is used (the derivative bound and `ρ>0` for COVER).
* **F5 (§4, last paragraph).** For the simultaneous "prescribed class and forbidden set" clause, apply the bound to
  `E=forbidden ∪ attained` with `|E|<2Xexp(−L^{.6})`. This is trivial, but the proof as written handles one E.
* **F6 (§3).** Note that `8XL^{−.0008}<Y` and `h_i≤10⁻⁷` (meaning `⌊ah_iw⌋>0` needs `w≫10⁷`) push the onset
  astronomically far. This is consistent with "No effective onset", but say it, because the theorem is purely
  asymptotic.

Optional: one sentence comparing with DUAL §5's polylog many c per b would make the novelty explicit. The novelty is
that distinct c, and not pairs, now number `Xe^{−L^{.6}}`, only because the shortened columns cap `#g`.

## 4. Falsifier and stress points tried (all survived)

* `Δ≤rI` at `z<a` and the rounded `a_i<a`: continuity, using FLIP's unrounded variant.
* `D_τ(ρ)≤D(ρ)`: true for `ρ<1−η/2`.
* p modulo 4 in `(−p/n)=−(n/p)`: all six Mordell classes are `≡1 mod 8`.
* Rows from primes of n outside M are covered by the f-enumeration, not by a rank count.
* r dividing f is an n-hit with `o(1)` mass.
* Common primes of n and F: `r|1+64ps²`, total cost `O(L^{−18})`.
* Bonferroni/CRT aggregate over `f≤√n`: `p^{−.025+o(1)}`.
* G_* counts all g, not just g dividing some b. This is an upper bound, so fine.
* `c<2Y<X<b`, so the drop is strict.

## 5. Triage

NULL for STATUS (pointwise partial descent, fixed p). FRONTIER: at most a one-line §6/§7 mention that the
backward-count route is capped at stretched-exponential loss by `#g`, together with the stated open sub-problem
(divisor count of `c²+4pg` in the moving progression `n≡−1 mod 4g`). This is the director's call.
