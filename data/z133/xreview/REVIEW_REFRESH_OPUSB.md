# Hostile cross-lab review: z133 REFRESH (Opus, reviewer B)

Object: `notes/z133/REFRESH.md` at `d1473cfc5` (single-file diff `64dabdfcc..d1473cfc5`; no scripts or data in the diff).
Inputs read at `64dabdfcc`: `notes/z132/SMOOTH.md` (all), `notes/z132/QUADRATIC.md` (all), `notes/z129/CHARGE.md` §3,
`notes/z131/MANY.md` §5. Author: Astra (GPT). Reviewer: Opus.

**Verdict: ACCEPT-WITH-FIXES** as a CONDITIONAL, triage-NULL note. No CLAIMED proof of ES, no major flaw, no service issue.
The deductions are sound **relative to** SMOOTH/QUADRATIC/MESH/INTERSECT/SIDESTEP/CHARGE at the interfaces that REFRESH uses.
The fixes are about form, scope and numerical vacuity, not substance.

## 1. What the note claims (restated)

At one large prime p in the six Mordell classes, conditional on (Q) (or on (A′),(B) at the REFRESH parameters), there is a
chain of `r=⌊.009 log w/τ⌋` strict whole-debt drops (`w=log log p`, `τ=log log w`) between Type II lifts that attain the
unrestricted minimum at their levels. All drops after the first are by factors `>exp(w^.98)/2`. At every step, an adversary
may keep any fraction `≥exp(−T_i)` of the parents and of the offers. The total log decrease is `o(w)`. The note says plainly
that this is nowhere near payment. Relative to SMOOTH and QUADRATIC (which reach any **fixed** r), the new elements are:
(i) a cut-tolerant invariant (8) whose deficit constant is *reset* at each step; (ii) the schedule `δ_i=w^−.01 τ^{i−1}`,
`T_i=wδ_i²`, `σ_i=T_i/τ`, which makes all constants absolute; (iii) the §3 concentration test with log-likelihood weights
`z_v`, which replaces QUADRATIC's L1-regularity and its `(log w)²` threshold loss.

## 2. Line-by-line checks (all pass unless marked)

**Scales (§1–§2 display).** Hand-checked:
* `T_{i−1}=σ_i/τ` and `δ_{i−1}=δ_i/τ`.
* `T_r=w^{.98}τ^{2r−2}=w^{.98+.018 log τ/τ}`, which is `w^{.98+o(1)}`.
* `(100 log w)^r=w^{.009(1+log 100/τ)}`, so `d_{r−1}≥w^{.9808−o(1)}`.
* `log E≤d_i(2 log w+log 2)≤.021 d_{i−1}`.
* `B_i≤wδ_i²/2≤T_i`, via `𝒟(1+x)≤x²/2`.
* `S=L^{log2+o(1)}`: the exponent shifts `wδ_i`, `σ_i` and `log E` are all `o(w)`.
* `(i−1)w^.98=o(σ_i)` uniformly, with the worst ratio `1/τ` at i=2.
* `log D=o(wδ_i)`.
* `g|D⇒g≤(2w²)^{w^.9898}=L^{o(1)}≤L`, so (Q)'s `g≤L` and the `f,s≤L` omissions apply.

**Drop sizes.** `b_{i−1}/b_i>X_{i−1}/(2X_i)=exp(w^.98)/2`. `H/b₁>8X/2X=4`, from `m=4H−1∈(32X,64X]`.

**Launch identity.** `t x₀=p(t+1)/4+H²` gives `(H,x₀)=1`.

**Lift algebra (2) and the lock.** The congruence `4g·(p+4A²c²/g)≡F_g(c) mod n` and `(4g,n)=1` give integrality. We get
`x=AV` with `nV=p+(A/g)c²` and `(V,c)=1`, so the credit is A and the debt c. Since `n≡3 mod 4` and `p≡1 mod 8`, we get
`k≡3 mod 4`. I replayed this on 7467 toy instances (46 primes in the six classes near 10⁶, `A<60`, all squarefree
`g|A`, all roots c). Integrality, `G|x`, `D₀=A/g`, credit A and debt c held in every instance. `k<p` failed only when
`4gu²≥p(n−1)`, which the size regime of the note excludes. I re-derived the CHARGE §3 (2) sizes: `R=gU²≤p^{.2+o(1)}`,
`x/k≤p^{.05+o(1)}`, `W=c≤p^{.05+o(1)}` and `k≥p^{.95−o(1)}`. This gives left sides `≤p^{.7+o(1)}<k`. I read the CHARGE
§3 proof but did not re-audit it.

**Ranges for (Q)⇒(A′),(B) (§2).** The bounds `log P∈[Le^{−2w^.98},2wLe^{−w^.98}]` hold: the last block has width `hw=w^.9`
in log log. Hence `X/Z≤Q≤XL^{−20000}`, even with `X_{i−1}=Xe^{−O(rw^.98)}`. For the moduli, `log K`, `log EPU` and
`log R≤O(w^{1.1})Le^{−w^.98}≪Le^{−.9w^.98}`. The class sum gives a relative error `C_Q L^{−999}`, which is `≪exp(−w^.985)`.
The main terms in (A′) cancel exactly. (A′) is strictly weaker than QUADRATIC's (A) form at equal parameters: U has at most
`2w^.985` primes instead of `2w^.99`, and the error is `exp(−w^.985)` instead of `exp(−w^.99)`.

**Grid lemma at the new scale.** `2^Jδ_arc≍e^{σ_i}X/X_{i−1}`, and `(i−2)w^.98≤.1σ_i`. With `m=2⌈Cw/σ_i⌉` we get
`m²=O(w^.04)=o(w)` and `mc_gridσ_i≈2w≤3w`. The arc stays `<1`, and `δ_arc⁻¹=L^{log2+o(1)}`. All of this passes.

**Forward step (9)–(10).**
* `Sm̄≥exp((.693−.021−o(1))d)≥e^{.65d}`, because `T_i,σ_i=o(d_{i−1})`.
* Spacing via MANY §5 with `d_sp=3σ_i≥3τw^.98`:
  * The stage failure probabilities are `δ/ξ=100w^.9/d_sp≪w^−.08/τ`, `1/k=w^−.1` and `2√δ=2w^−.05`, all `≤w^−.04`.
  * The initial successes needed are `≤J−d/6+d/138≤J−d/8`, so at least `d/20` failures are needed.
  * The binomial bound is `exp(l(1+.02 log w−.04 log w))`, which is `exp(−Ω(σ_i log w))`.
* The target arc: `X_i/(En)≈2^{−J}e^{σ_i−w^.98}/4>2^{−J+d_sp/6}=2^{−J}e^{.35σ_i}`.
* `E<S`, `S^{1/50}>D`, `exp(O(S))=X^{o(1)}`, `4suD≤L³`, and the summation over `S²4^d=L^{2+o(1)}` pairs all pass.
* (9) is a deterministic bound over all b in the profile class. The retained set is at least
  `exp(−(C₁+1)T_{i−1}−O(w^.4))` of that class, and `c₀σ_i≫(C₁+1)σ_i/τ`. So the adversarial parent cut cannot hide inside the
  exceptions.

**§3 Claim (6).** I checked each ingredient:
* `z(y−1)≥𝒟(y)` holds on both pieces. Numerically, the minimum of `z(y−1)−𝒟(y)` over `[0,200]` is 0, with equality at y=1.
* The ratio `z²e^{|z|/2}/𝒟(y)` is bounded. The numerical maximum is 2.09 on `[0,200]`, and the ratio tends to 0 as `y→∞`.
* The Bernoulli exponential bound `θ(e^t−1−t)≤θt²e^{|t|}/2` holds.
* The choice `s=√(k_*/G_*)≤√(1000/√τ)` is valid.
* The cosh step gives `𝔼Z^{2k}≤(C′kG)^k`, and Markov gives `(4C′k/G_*)^k≤(4000C′/√τ)^k`.
* For the unretained tail, there are at least `98w` hits off P against a mass of about w.
* The mass error is `O(w^.4 log w)≪.001T_i`.
* The absolute-coefficient bound is `θ^d+θ((1+θ)^d−θ^d)≤2^{d+1}θ`, checked numerically. Multiplied by `|z|^d≤(Clog w)^d`
  and `(2k)^{2k}` patterns, it gives `exp(O(k log w))=exp(w^{.98+o(1)})=o(e^{.5w^.985})`.
* `2k_*≤2w^.985` primes lie in the (A′) range.
* `k_*log τ=σ_i√τ log τ≫σ_i≫(C₁+2)T_{i−1}`. This holds at i=2 too.

The (5) constant from Jensen and the tangent at 2 is `log2(1−√.002)=.662>.55`.

**Inverse step and Hölder (12)–(13).**
* `.55δ_i−C₀δ_i/τ≥.5δ_i`, and `.5wδ_i≥.5w^.99τ≫log D≈2w^.9898 log w`.
* I redid the Hölder exponents: `D` cancels, and `wI′/(n−1)=O(w^.9)=o(T_i)`.
* In the case `K(c,q)<2n`, (12) absorbs D, and `B_i+o(T_i)≤3T_i`.
* The replacement of `I′` by `max(.3,I(y))` goes in the correct (upper-bound) direction.
* The `K(c,q)` used for retained tuples is at most the count over all tags, so the moment (13) bounds every adversarial
  subset.
* The reset of `C₁` is genuine. The new lower bound is derived from (11), where the old deficit enters only as
  `(C₁+2)T_{i−1}=o(σ_i)`, so no constant compounds over i.

**Adaptivity (stressed as requested).** The adversary chooses the parent cut, the offer cut, the per-offer c, the
post-cut bank `D_{i+1}`, the pigeonholed key and the profile. Every estimate that consumes these choices falls into one of
two groups:
* an upper bound over **all** tuples or tags of the profile class: (6), (9) and (13);
* a deterministic count over the chosen subset: (10), (11) and Hölder.

No modulus depends on the cut, and the bank choices form a finite set covered by the uniform hypothesis. I found no route by
which a hostile selection escapes. In particular, the nongood mass is a fraction `exp(−Ω(σ_i√τ log τ))` of all tuples, while
the retained tuples are at least a fraction `exp(−O(σ_i))` of them.

## 3. Numerical vacuity (form issue; the asymptotics are correct)

I evaluated the binding comparisons in log space, with `ℓ=log w` and `τ=log ℓ`. The ratio `d_{r−1}/T_r≈w^{.0008−(.0414+.018 log τ)/τ}` is
**<1 for all 20≲τ≲165**. It turns positive only at τ≈168, that is, `w≈exp(exp(168))`. The comparison `log D₁=o(wδ₂)` needs
`log w≳5·10⁵`. For `r≥2` alone, `log w≳1650` is needed. The constant `.009` sits close to the limit `.0098` set by
`d_{r−1}≫T_r`. This should be stated, in the way SMOOTH and QUADRATIC state their own numerical vacuity.

## 4. Required fixes (by location)

1. **§0 Review.** Replace "none" with "cross-review owed" plus pointers to this and any sibling review. State their scope:
   at interfaces, with no re-audit of the inherited stack.
2. **§0 Result.** "arbitrarily small specified fraction" overstates the result. Write "any fraction `≥exp(−T_i)`,
   `T_i=w^{.98}τ^{2i−2}≤w^{.98+o(1)}` (in particular any fixed fraction, eventually)". The same applies to offers per list.
3. **§0 Scope.** Add an explicit "numerically vacuous" sentence with the §3 crossover: `d_{r−1}≫T_r` needs `τ≳170`, plus
   the other two thresholds above. The phrase "positive useful r alone requires enormous w" is too vague.
4. **§2 / §4 launch.** State that MESH/SMOOTH's launch requirement `D₁≤L^{.01}` (and `D≤L` in SMOOTH §3) still holds
   eventually with the larger first bank `d₁=w^.9898`, since `log D₁≈2w^.9898 log w`.
5. **Notation.** The note reuses several letters:
   * `y` means `u−a` in §3 but the union profile in §4 (13).
   * `K` is both the q-modulus and the count `K(c,q)`; QUADRATIC used 𝒦 for the count.
   * `T` is both the type `T∈{1,p}` and the loss scale `T_i`.

   Rename to avoid misreading.
6. **§2 "Alternative assumptions".** Say explicitly that (A′) is weaker than QUADRATIC (A) *at the same parameters*. Also say
   that QUADRATIC's fixed-r (A),(B), whose parameters are `α_i` and `X/4^{i−1}`, do **not** literally imply the REFRESH
   versions. The current word "versions" leaves this implicit.
7. **§0 / §3 wording (optional).** "Regularity at individual output coordinates" does not describe QUADRATIC accurately: its
   test is an L1 bound with blockwise signs. The real gain is the log-likelihood weight, which removes the `(log w)²`
   threshold loss (the last sentence of §3 says so). Also optional: one Assessment sentence saying that r is capped twice at
   order `log w/log log w`, by the bank shrinkage `log E≤.021d` (primes of size `w²`) and by the tilt growth `τ²` per step
   against `d≫T`.

## 5. Coverage, and what I did not check

* **Checked:** everything in §2 above, line by line, at the REFRESH↔SMOOTH/QUADRATIC/MANY §5/CHARGE §3 interfaces.
* **Toy replays:** lift-algebra replay (7467 cases). Numerical checks of the §3 inequalities, the (5) constant and the
  coefficient bound. Log-space scale table for τ∈{8,…,400}. Script in a throwaway `mktemp -d` scratch directory (not
  committed), under 1 GB, each run <80 s.
* **Not checked:**
  * INTERSECT (9) and SIDESTEP (4) at `x∈[p^.049,p^.051]` with class modulus `4suD`. Taken at the interface, as REFRESH
    takes them.
  * The MESH launch internals.
  * The QUADRATIC §5 matrix bound, beyond its scale substitution.
  * The grid-lemma combinatorics, beyond the parameter changes.
  * The SMOOTH §4 second-digit transfer.
  * The truth of (Q), (A′) or (B).
  * GRH and Hughes inputs.
  * Priority.
  * No asymptotic verification of any kind.

## 6. Triage

I agree with **NULL** and `STATUS delta: none`. The result is conditional on open (Q) or (A′)+(B). Its total decrease is
`o(log log p)` against the `.05 log p` needed, so a strong number theorist reading only STATUS would miss nothing. The orchestrator
can add a WAVES line, and optionally one clause in FRONTIER §7: "growing r ≍ log w/log log w conditionally; cut-tolerant".
