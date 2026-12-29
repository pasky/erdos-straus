# Hostile cross-lab review: z131 COSINE (Opus 5.5)

Target: `git show 51ae2e9cb:notes/z131/COSINE.md`. The diff `a0563abc2..51ae2e9cb` touches only this note: no scripts and no data.
Author lane: Astra. Reviewer: Claude Opus 5.5, independent, hostile.

**Verdict: ACCEPT-WITH-FIXES.** Triage NULL is confirmed (WAVES line only; STATUS delta none). I found no mathematical error in
§§2–4 relative to the pinned inputs. All fixes concern form, scope and explicitness. No CLAIMED proof of ES; nothing to escalate.

## 1. What was checked, and how

### 1.1 Distinct terminal c count (§4): hand-checked in full; correct
* **Incidence map.** Each pair (b,s) gets exactly one (g,c) ("choose just one"). From (1), `n | c²+4pg = F_g(c)`. Given (g,c), the
  number of preimages is at most the number of divisors n of `F_g(c)` times the number of `s≤L` dividing `(n+1)/4=bs`, and s then
  fixes b. So the multiplicity is `≤ L τ₀(F_g(c))`. Correct, with no hidden dependence on g beyond the sum over g.
* **Count of g.** g is squarefree with `ω(g)≤vw<.77w` primes, each `≤exp(L^.599)`. So `g≤G_*=exp(wL^.599)`, and there are at most
  G_* values of g. Correct, if crude.
* **Divisor second moment (7).** `F_g(c)≤4X²+4pG_*≤X^22` since `G_*=p^{o(1)}`. Primes `>X^{1/4}`, counted with multiplicity, number
  at most 88, which contributes `τ≤2^88`. A greedy grouping of the rest gives products of successive blocks `>X^{1/2}`, hence at
  most 89 blocks. `τ` is submultiplicative over any factorization, also when a prime power is split across blocks. So
  `τ₀² ≤ 4^88 max_j τ(B_j)^{178} ≤ 4^88 ∑_{d|F, d≤X^{1/2}} τ(d)^{200}`. Root counts modulo d:
  * an odd prime r dividing g has `v_r(−4pg)=1`, since g is squarefree and `p∤g`, and `p∤d` because `d<p`. This gives
    `ρ(r)=1` and `ρ(r^e)=0` for `e≥2`;
  * any other odd prime gives at most 2 roots by Hensel;
  * at 2 (g is odd, since its primes are `≥L²⁰`) the count is at most 8.

  The bound `ρ_g(d)≤8·2^{ω(d_odd)}` is sharp: replay §2.2 attains the ratio 1.0. Since `d≤X^{1/2}`, each class costs `≤3X/d`. The
  Euler factor is `1+2·2^{200}/r+O(r^{−2})` uniformly, so (7) holds with `C≈2^{201}`, absolute and uniform in g. Correct.
* **Conclusion.** Cauchy–Schwarz over `c∈E⊂(Y,2Y)⊂[1,2X]` gives
  `L G_*|E|^{1/2}(XL^C)^{1/2} = X·exp(−L^.6/2 + L^.599 log L + O(log L)) = o(X)`, which is below the supply `>XL^.004`. A forbidden set
  of the same size can be added (its size doubles; still `o(X)`). Correct.
* **Pair supply.** The supply is `XL^{−β}·J L^{−D_τ(ρ)−.00005}` with `J≫L^{σ−.0002}`. Its exponent is
  `≥ σ−D(ρ)−β−.00025 > .00475` by (5) and `D_τ(ρ)<D(ρ)`. The last inequality holds because `D_τ(ρ)−D(ρ)=−η−ρlog(1−η)<0` for `ρ<1`.
  Correct.

### 1.2 The short profile (§§2–3): every numerical claim replayed in mpmath at 40 digits
Script in a mktemp scratch directory, under 1 s.

| claim | replay |
|---|---|
| `η+τD(.81) ≤ .01932` | .0193161 ✓ |
| (3): `(1−r)D(z)−D(a)−D(z−a)` with `r=.9303` | `f′(1.853)=+8.9e−4`, `f′(1.854)=−3.05e−5 ∈(−4e−5,0)`, `f(1.854)=−1.8144e−5<−1.8e−5`, global max `−1.81439e−5` at 1.85397 ✓. Critical r is .930238, so the margin in r is only 6e−5 |
| identity `H−1−rD(z)=(1−r)D(z)−D(a)−D(z−a)`, strict concavity (`f″=(1−r)/z−1/(z−a)<0`) | ✓ by hand |
| `D_t(v)≤A ⇒ .45<v<.77` | exact range (.45341, .75749) ✓ |
| Φ: convexity (`Φ″=(q−1)/v`), `Φ′(.543)=−.00627∈(−.007,0)`, `Φ′(.544)>0`, `Φ(.543)=.0097099>.00970` | ✓; `min Φ=.0097091` |
| `(ℓ+.9)(v−ρ) ≤ 2.31e+.0014` | `2.2985e+.00131` ✓ |
| (5) both parts, `.42<ρ<.77` | brute grid over `v∈(.4534,.7575)` and `e∈[0,A−d]` (401×41 points): `(v−ρ)ℓ≥e+.0005` always, and the minimum margin of `σ−D(ρ)−[A/(1−r)−q(d+e)]−.005` is `+.00164` (at e=0, v≈.543) ✓ |
| (4) from `e=β−d−I`, `Δ≤rI` | algebra ✓ |
| `e≥0`: `L^{−β+.000005}≤L^{−d−I+o(1)}` | ✓ |

### 1.3 Adaptations of the inputs: checked against the pinned sources
* **(2) vs COUNT §2 (4) at `e3bf33684`.** COUNT already allows a b-range `exp(L^S)`. Taking S=t for b while the F blocks keep M
  gives the no-hit factor `L^{−t−τ}`, and the b list `(tw)^{vw}/(vw)!` yields `L^{−D_t(v)}`. Correct.
* **(6) vs DUAL §3 (5) at `43e4c4382`.**
  * The rows are still all primes of n, and the columns are only the `M′`-primes of b.
  * The b-positive mass is `tw/2` on `M′` by GRH for `(·/f)` from `L²⁰`. There is no b list outside M′.
  * The no-hit factor is `L^{−t−2τ}`.
  * Stirling gives `−D_t(v)−vℓ` for b and `−D_τ(ρ)+ρℓ` for n after the `2^{ρw}` convolution.
  * The `L^η` outside-M harmonic cost and `1/f` are unchanged.

  The exponent in (6) is reproduced exactly. Dropping the deletion allowance only removes DUAL's `L^{.0001}`. Correct.
* **CORREL §1 at `032665d07`, A=B=1.**
  * `S⊂[1,L]` because `σ<.54`.
  * `μ=L^{−D_τ(ρ)+o(1)}≥L^{−1}` because `D(.42)<.22`.
  * `M=[L²⁰,exp(L^τ)]⊂P₀=(L¹⁹,X^{1/w²}]` eventually.
  * The bands sit at `exp(≍L^.05)`, inside M.
  * The exceptional mass `≪J^{−1}L^{D_τ(ρ)}≤L^{.0002−σ+D(ρ)}=o(L^{−β})`.

  Correct.
* **COVER §§2–3 at `d0f247406`.**
  * `γ<ρℓ` and `ρ≤2` hold.
  * `s≤L^σ` with `σ=γ−.001<γ` (COVER's α), and `K=2≥1+α`.
  * `D₀≤L^K`, and `(D₀,n)=1` because `D₀|s` gives `n≡−1 mod D₀`.
  * The interval length is `D₀nL^{−γ}≤8XL^{.0002+σ−γ}=8XL^{−.0008}<Y`, and `(Y,2Y)⊂(1,b)`.
  * The squarefree M-part of n comes from the square deletion.
  * g is supported on M-primes of b.
  * The exception `O(XL^{−30})` is `o(XL^{−β})`.

  Correct.
* **Exit algebra (1).**
  * `gd=bs` and `4bs≡1 mod n` give `n|p+dc²`.
  * `p+k=4bsV`.
  * `k≡3p≡3 mod 4`.
  * `(dc,dV)=d` because `(c,V)|p` and `c<p`.
  * The debt is c, and `c<2Y<X<b` is a strict drop.

  Checked by hand.
* **DENSE §4 at `c86bc08d7`.**
  * `a=.81∈[.5,1]`.
  * `B=Z=1` gives `BZ≤L^{.81τℓ−ε}`.
  * `E=η+τD(a)`.
  * `H/b>4Z=4`.

  Correct.

### 1.4 Deletions
* Square deletion: `∑_{s≤L}∑_{r≥L²⁰}r^{−2}≪L^{−19}`.
* Common primes of n and F: they divide `1+64ps²`; there are `O(L)` of them per s, each costing `≤L^{−20}`, so `O(L^{−18})`.
* The tails and the W-tail via the second moment `L^6` cost at most `L^{−47}` in W-mass.

All are `o(L^{−β})` in unweighted mass. ✓

## 2. Challenges and debate

**(a) Significance against the unshortened baseline. This is the main substantive critique.** The §4 reversal works for any
exponent t: the only input it needs is `G_*`. Applied directly to DUAL §5 at `08b2b42d6` (`XL^{−.30}` b, `≥L^{.21}` s each), with g
supported on all of M and `ω(g)≪w`, it already gives `≥X exp(−O(wL^{1−η}))` distinct debts. That is `X·p^{−o(1)}` as well. COSINE's
whole §§2–3 apparatus buys the following, and nothing else:
* the stretched exponent `.60` in place of `1−η`;
* exits near the top, with `Y=XL^{−.0002}` instead of `XL^{−.35}`.

Neither result is a positive-density or inverse-log statement. Both are equally far from forcing debt 1. The note never states this
baseline. A reader could take "the shortening" to be what makes a distinct-c count possible at all.

**(b) The tiny entropy margin in (3).** r=.9303 is 6e−5 above the critical value .930238. The proof is still valid: it is an exact
strict inequality with an explicitly verified tangent, and rounding is `o(1)`. But it should say that r is chosen at the threshold,
so that nobody "simplifies" r to .93, which fails.

**(c) Tangent wording.** In (3) and for Φ, the tangent at 1.854 (resp. .543) alone does not bound a concave (resp. convex) function
on the whole half-line. That would need a slope of the right sign everywhere. What the argument actually uses is the bracketing:
the sign change of the derivative on `[1.853,1.854]` (resp. `[.543,.544]`) localizes the extremum, and the tangent controls the
function there, with error `≤4e−5·10^{−3}`. All the needed facts are stated, but the sentence "Its tangent there bounds the maximum"
should say so.

**(d) The FLIP slack.** `W>L^{Δ+.000001}` needs FLIP (6) with `h+ε≤10^{−6}`. The block widths `h≤10^{−7}` are fine, but ε (and the
moment order q giving an `O(L^{−100})` tail) is not stated. DUAL used `ε=.001`, which would be fatal here, because `A=.01933`
has only `7e−6` of slack. Required: state, for example, `ε=5·10^{−7}` and q large.

**(e) Uniform onset.** ρ (and so σ,γ) is chosen per p from the profile. Uniformity comes only from the finite grid of
`(ρ,σ,γ)` values, over which COVER and CORREL constants and onsets are taken. DUAL §5.4 says this explicitly; COSINE says "Only
finitely many triples occur" but never connects it to the COVER/CORREL onsets.

**(f) What I tried to break and could not.**
* Whether the `M∖M′` primes of b can be dropped from the rank columns without affecting the GRH masses: yes, since it is only
  an upper bound.
* Whether `f` can contain `M′`-primes of b: no, since `f|n` and `(n,b)=1`.
* Whether the CORREL count of s and the rank-failure count are compared on the same unweighted base: yes, both are compared with
  `L^{−β}` on the fixed profile, with W used only to select the profile.
* Whether the Cauchy–Schwarz range covers `(Y,2Y)`: yes.
* Whether the "each s fixes b" multiplicity misses distinct g at the same c: no, the sum is over g explicitly.

## 3. Required fixes (by location)
1. **§1 or end of §4, scope.** Add the baseline from (a): the same §4 argument applied to DUAL §5 already yields
   `X exp(−L^{1−η+o(1)})` distinct debts at `Y=XL^{−.35}`. COSINE's gain is the exponent .60 and exits at `Y=XL^{−.0002}`; both
   results are `X p^{−o(1)}`.
2. **§2, after the discard of `W>L^{Δ+.000001}`.** State FLIP §3.1 (6)'s ε and moment order q, including the `+h` term, so that
   the `10^{−6}` slack is justified.
3. **§2 (3) and §3 Φ.** Reword the extremum argument as bracketing plus local tangent. Note that r=.9303 is at threshold (critical
   value .93024).
4. **§3, at the COVER/CORREL invocations.** Add: "at each of the finitely many `(ρ,σ,γ)`, so the onsets are uniform".
5. **§0 Label.** List [CHARGE](../z129/CHARGE.md) §3 with a pin (it is invoked directly in §3; for example `3f3df6fcf`). Note that
   the relative links do not resolve in the lane tree at `51ae2e9cb`, where only COSINE.md exists under notes/z131; the commit pins
   are authoritative.
6. **§4 (7), optional.** Remark that C is absolute but huge (`≈2^{201}`), which is harmless because only `L^{O(1)}` is used.

## 4. Coverage and what was not checked
* **Checked in full:** §4 including (7); every numerical inequality in §§2–3 (replayed); the exit algebra; the adaptation points of
  COUNT §2 (4), DUAL §3 (5), CORREL §1, COVER §§2–3, and DENSE §4 parameter admissibility against their pinned texts.
* **Not re-verified (taken as inputs):**
  * the internal proofs of DENSE §4 (random-translation root count);
  * FLIP §3.1 moment (6), including the meaning of the prefix-max/"−1" Δ, which was accepted as quoted in DUAL §2;
  * CORREL §§1–5 and the Hughes adaptation;
  * COVER §1;
  * DUAL §1 span ⇒ g;
  * CHARGE §3 minimality;
  * GRH inputs.

  These have their own reviews in `data/z131/xreview/` (not re-audited here).
* No large computation was run. The replays were two mpmath scripts in a mktemp scratch directory, each under 1 s and under 100 MB:
  the numerics, plus a toy check of `ρ_g(d)≤8·2^{ω(d_odd)}` for `d<600` over 300 random (p,g).

## 5. Labels, scope, falsifiers
* The label "PROVED relative to …" is appropriate once fix 5 is made.
* The scope correctly disclaims inverse-log density, a third transfer, a minimum over levels, and ES. Fix 1 should be added for
  honesty.
* The F1–F4 screens are adequate: the note makes no prediction at the falsifier integers.
* **Triage: NULL. STATUS delta: none.**
