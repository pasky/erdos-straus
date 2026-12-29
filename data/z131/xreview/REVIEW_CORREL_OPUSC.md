# Review C of z131 CORREL (Opus, hostile, cross-lab) — `notes/z131/CORREL.md` at `7cd06b59e`

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in §§1–5. All required fixes are about form, scope or labels.
Proposed triage: **NULL for STATUS** (agreed). Record it as a WAVES line and as a pointwise-sign tool for COVER/DENSE.
No CLAIMED proof of ES. No major flaw. The note does not claim more than it proves.

Reviewed: `git show 7cd06b59e:notes/z131/CORREL.md`. The diff `a0563abc2..7cd06b59e` contains only this note: no scripts or
data. Primary source: Hughes arXiv:2612.15815v1, `h.txt` lines 340–375 (bands, κ₀), 1430–1530 (kernel (4.1), model, Thm 24),
1700–1790 (Lemma 27, proof of Thm 24), 1780–2420 (all of §8 including the major arcs, through Lemma 34). I also verified
`h.pdf` against the SHA-256 quoted in the note: `a30be129…5bda`, a match.

## 1. Coverage

| part | depth | result |
|---|---|---|
| §2 lemma statement vs Thm 28 hypotheses | line by line | correct changes: arbitrary α, roughness only on β, ξ=χ, polylog ν, low start w₁ |
| §2.1 shift ledger | every occurrence of ν in Hughes §8 (pp. 30–36) checked against the ledger | complete; every ν-dependence is polynomial in \|ν\| or enters only an `exp(o(l))` factor on a power-saving error |
| §2.2 major arcs, incl. the GRH and transform bounds | line by line against pp. 36–37 | correct (details in §3 below) |
| §3 reduction to (2) | algebra by hand, plus a toy replay | correct |
| §4 model and moments | by hand; truncation inequality replayed | correct |
| §5 tilt and the COVER interface | by hand; numbers replayed | correct (one typo) |
| Hughes Thm 24 proof (§§5–7), Lemma 35, Lean deposit, Lean-GRH | **not checked** | treated as inputs |
| consumers DENSE §1 and COVER §2 | **not checked** | absent from the tree at `7cd06b59e` (F1) |

**Replays.** Scratch directory from `mktemp -d`, `ulimit -v 2e6`, one process, under 1 s.
* The identity `s·n_u = u·n_s + (u−s)` and the congruence `B|b ⇔ mk≡−u (mod 4suB)` with `u|m`: 2000 random cases each way.
* The §4 inclusion–exclusion truncation bound `|Σ_{|J|<r} g(J) − H| ≤ (1+3^r)C(T,r)` with `|g(J)|≤2^{|J|}`: 300 random
  set functions with T≤7.
* `D(.55)=.121190`, `D(.5505)=.120891`, cost `.120894<.121`, `.36−.121=.239>.233`, `δ+D(.5)=.3834<.39`.

All replays pass. No asymptotic quantity was simulated.

## 2. §2.1: the minor arcs and the uniformity in ν

The ledger needs only three properties of Hughes's minor-arc argument:
1. α enters only through its size and support;
2. ξ enters only as a unimodular σ;
3. every constant depends polynomially on ν.

I confirmed each against the text:
* **Admissibility of α is used only in the major arcs.** Lemmas 29 and 30 and the `µ(r(m))` structure appear only there. The
  following steps use only `|α|≤1`, the support of α and the Z-roughness of k and s:
  * the Cauchy step and the shared-prime removal (p. 30);
  * (8.1), (8.3)–(8.4) and primitivity (p. 32, "Only roughness of k and s has been used");
  * Lemma 32, (8.10)–(8.12).
* **ξ=χ is unimodular on band primes,** so Hughes's convexity step (random σ) is unnecessary, as the note says.
* **Every ν-occurrence in §8, as listed in the ledger:**
  * band primes exceed \|ν\|;
  * Lemma 31(i)–(v), where (8.2) is independent of ν;
  * `C_pos≍|ν|` at the real root;
  * boundary derivatives `≪|ν||z|`;
  * O(\|ν\|) interval interactions in "Moments to pairings";
  * O(\|ν\|) values of `rs` per `mk` in (8.1);
  * the number of arcs `O(|ν|L^{2A₀})`, `q≪|ν|L^{A₀}`, and the disjointness of arcs.

  Each is polynomial in \|ν\|≤l^C. The C_pos box costs `exp(O(R log l))=exp(o(l))` and multiplies only the `x^{−c₁}` transfer
  error. Theorem 24 is stated "uniformly in the bands, the scales, ϱ and Z" (h.txt 1511–1512), so `ϱ=νr∈[0,ν)` and the
  enlarged Z are covered. The averaging `r↦−νr` is measure-preserving, so (8.5) carries no ν loss. This matches p. 35.
* **Parameters.**
  * κ=.05 < κ₀=min(.2,(1−.4)/3)=.2, and 2ϑ+3κ=.55<1.
  * w₁≍l^{.05} far exceeds every C♭ log l, so every C♭ condition in Remark 39 holds automatically, and every `f^{−c}` term
    saves every log power.
  * Taking K larger than needed is harmless: in (4.5) the second term decreases with K, and the third stays tiny because f
    is super-polylogarithmic.
  * Thm 24 with C=1 needs R≤l (true, R≍l^{.3}) and f≥l^{4K+1} (true).
  * The thresholds E>2D+2C+20, A₀>E+2, K≥(2E+4)/κ cover the extra l^C losses of (8.11) and step 1.

**Caveat (scope, not error).** The minor arcs reuse Hughes's *proof*, not a stated theorem. Hughes's Lean deposit lists
Theorems 1, 2, 3, 5, 7, 12 and 36 and some corollaries. It does not list Thm 28, the formal proofs "in places take a
different route", and all of it is for fixed ν. The note says only "no assertion that this adaptation is formalized". See F2.

## 3. §2.2: the major arcs (priority item)

**Arcs.**
* `𝔐_ν` has centres `(−a+jq′)/(νq′)` with denominators dividing `νq′≤|ν|l^{A₀}`, and width `≤4l^{A₀}/(|ν|Y)`.
* Distinct centres are `≥l^{−2A₀−2C}` apart, which exceeds the widths because Y≫f. So the count and the disjointness are as
  stated.
* `q≤l^{A₀+C}<f` makes band primes and k, s units mod q, and `p∤q`.

**Character expansion.**
* Splitting m and r into their q-parts `s₀`, `s′₀` is exactly Hughes p. 36. It is needed here because α is arbitrary.
* The phase is a function on six unit groups, so its character mass is ≤q⁶.

**The B_λ bound (the new step).**
* Write b=r·d, with r the band-1 prime and d the product of the others; this factorisation is unique.
* For fixed d, r runs over `P₁∩[Y/d,4Y/d]`. The weight `ψ₀(dr/Y)e(νλdr/Y)` has total variation `≪1+|νλ|≤l^{O(1)}`.
* The range is nonempty only if `Y/d≥f/4`.
* `χψ` is a character mod pq and is nonprincipal because its p-part is the Legendre symbol, with `p∤q`.
* With `Σ_d 1/d≤∏_{i≥2}V_i≍1`, this gives `B_λ(t)≪l^{O(1)}f^{−1/4}` uniformly for \|t\|≤x². That saves every log power.

The point is legitimate: it only needs GRH-strength cancellation for prime sums of length `≥exp(l^{.05}/4)` at conductor
`p=exp(O(l))`. Plain GRH gives `y^{1/2}log²(qy)` there, so the claimed `y^{3/4}` is more than enough.

**The GRH sketch.**
* GRH puts all zeros of the possibly imprimitive L(s,χψ) in σ≤1/2, apart from Euler factors with zeros on σ=0, and there is
  no pole. So log L is analytic on the disc of radius 1.49 centred at 2+iτ, which reaches down to σ=.51.
* Partial summation with `|Σχψ|≤pq` gives a polynomial upper bound for Re log L. B–C on a radius-1.4 disc and Cauchy on a
  radius-.1 circle then give `L′/L≪log(Q′(2+|τ|))` on σ≥3/4.
* Perron with T=y, at a half-integral endpoint, has error `O(log²y)`. Shifting to Re w=3/4 crosses no pole, and the
  horizontal segments cost `O(l)`.
* Twisting by n^{it} inside the L-function avoids any `(1+|t|)` partial-summation loss, as claimed. Prime powers and the log
  weight are removed by partial summation in log n only.

All of this is correct and standard.

**Transform bound.**
* With ν growing, `ψ_ν(u)=ψ₁(−u/ν)` gives K the support `|ζ|≪|ν|`, so |F|≪l^C from the area.
* ∂_ζ costs `≪|λ|+1/|ν|`, and ∂_z costs `≪|λ||ν|≪l^{A₀+C}` because `X e^z(e^{ζ/X}−1)≈e^zζ`.
* So the stated `l^{(A₀+2C+2)j}`, with `H₀=A₀+2C+3`, is a safe overestimate, and the decay is in the right dual variables:
  v is dual to ζ, s to z.

**Assembly.**
* Tails: (8.14) holds for arbitrary 1-bounded α, since the coefficient is `≤τ(n/s₀)1_{s₀|n}/X`, and is applied with Cauchy
  and dyadic decay. This is identical to Hughes.
* Inside: `|t|≤Xl^{H₀+1}`, `|s−t|≤2Xl^{H₀+1}≤x²`. The bounds `sup|B_λ|≪l^{−H}`, `|B_{−λ}|≤1` and `|F|≪l^C`, with polylogarithmic
  lengths, give the saving. The factor `(s₀s′₀)^{−1/2}` comes from Cauchy, and `Σ_{s₀|q^∞}s₀^{−1/2}≤τ(q)²`.
* All sums over arcs, characters and λ are polylogarithmic.

**§2.2 is correct and is simpler than Hughes's own major arcs**, because Lemmas 29, 30 and 34 are not needed.

**Consistency checks.**
* With χ principal, ψ=1 and t≈0, B_λ is not small, so the argument correctly fails. This is consistent with F1.
* If the conductor of the twist divided q (a composite with small conductor), the argument would also fail. This is
  consistent with F3: the argument needs a large conductor, not primality as such.

**Strength.** (3) is a weighted pair correlation of the Legendre symbol at length `p^{.05}`, outside the Burgess and Weil
ranges. I know of no prior result of this kind. The only input on χ is GRH on band primes. All other strength comes from
Hughes's unrefereed minor-arc operator argument, so an error there would propagate here unchanged. This is the main residual
risk (F2).

## 4. §3 (the invocation)

Checked:
* `mk=u·n_s` gives `mk+ν=s·n_u` with ν=u−s (replayed).
* B\|b is equivalent to mk≡−u (mod 4suB) (replayed both ways). A k-class mod 4suB then fixes m's class and forces u\|m.
* The tested primes in P₀ and P_i exceed 4sBL^A and are below X^{.18}, so the profile at n_s is a function of m/u alone.
* On the h side, γ = `χ(h/s)·1_{s|h}·Qcount·F(h/s)·1[no band prime divides h/s]`. This makes a unique when it exists, and
  F(n_u)=F(h/s) because band primes are excluded from F's domain. The a,h sum reproduces `χ(n_u)W(n_u)` exactly.
* `n_s<8p^{.05}L^A<p`, so χ never vanishes. This is implicit in the note; it keeps `T₀=W₊+W₋`.
* The roughness k>X^{.18}≫Z=exp(l^{.95}) holds, and M,N′≥x^{1/6}.
* Perron: (2) holds for every 1-bounded α and β, so the twists `m^{−w}, k^{−w}` with Im w≤x⁴ are allowed. The O(x^{−3}) error
  per pair is fine because the a,h sum is bounded by uniqueness.
* The losses (4suB classes, dyadic boxes, log x, x/|U|≤L^{3A}) are covered by `D=D₁+10A+20`, with C=A+2 since L^A≤l^{A+1}.

## 5. §4 and §5

**§4.**
* The two labels' classes are disjoint at q>\|s−u\|. The TV comparison sums to `≪L^{−10A−9}<L^{−D₁}`.
* Repeated band factors cost ≪1/f.
* The truncation majorant and `E C(T,r)≤(3w)^r/r!` hold, and r=C_A w saves `L^{−C_A log(C_A/9e)}`.
* The CRT moduli are `≤X^{.38+o(1)}` and the term counts are `X^{.38+o(1)}`.
* The second moment and Chebyshev give the exceptional fraction `O(1/(Mμ))`. The mass of each sign is ≥Mm₀/4, and W≤6.

All correct.

**§5.**
* `μ=L^{−D(ρ)+o(1)}`: the P₀ mass is w−3 log w+O(1) and the product over P₀ is L^{−1+o(1)}.
* The tail estimate for small and large primes is correct: the masses are log w+O_A(1) and 2 log w+O(1), with
  r=w/√log w.
* (4a) at A=B=1:
  * 𝓜⊂P₀∪bands because X^{1/w²}>exp(L^{1−η}).
  * The cost `.120894` gives exceptions `XL^{−.2391}` and `≫L^{.36−.12089}` signed s, more than `L^{.36−D(.55)}` (margin
    L^{.0003}).
  * The square-divisor union bound holds.

## 6. Required fixes

**F1 (§1 "Use", §5 "Interface").** The links [DENSE](DENSE.md) and [COVER](COVER.md) do not exist at `7cd06b59e`; they first
appear in later commits.
* Pin them to the consumer commits, or mark them as forward references.
* State that (4a) is proved only for A=B=1. A consumer that uses `B|b` with B>1 must rerun §5 with that B.
* Keep the existing warning that the weighted COVER/DENSE lower bounds are not the unweighted supply that "Use" requires.

**F2 (§0 Label/Scope).** State that the load-bearing input is Hughes's unrefereed §8 *proof route*, not a stated theorem:
* Hughes's Lean deposit does not list Thm 28 or the §8 text route, and it treats only fixed ν (cf. his Remark 44).
* The polylog-ν uniformity and the GRH major-arc substitution are new to this note.
* Lean-checked Dirichlet GRH is used only in §2.2, for B_λ. Write "Lean-checked Dirichlet GRH" as in the campaign standard.

**F3 (§5, first paragraph).** "q>L^{10A+20}" should be `q>L^{10A+9}` (the floor of P₀), or "q ∈ P₀".

**F4 (§2.2).** Make explicit:
* `p∤q`, because q≤l^{A₀+C}<p. This is what "ramification at p" relies on.
* The bound `|λ|≪l^{A₀}` (indeed ≪l^{A₀}/\|ν\|), so that the total variation `1+|νλ|` and the transform derivatives are
  visibly polylogarithmic.

**F5 (§2.1 item 3).** "Relative-to-box-volume error O(S₀⁴x^{−1/600}) per subbox": Hughes's error is relative to the *full*
box volume d₀YMN′ (p. 34). Reword. The subsequent cube count x^{1/1200} is consistent with that reading.

**F6 (optional).** In §3, W≤5 actually holds, since six Q-primes exceed n_u. Note in §4 that `p∤n_s` because `n_s<p`. In §0,
"Review: none" should be updated after the reviews.

## 7. Falsifier and label check

* F1–F4 are scoped correctly, with the refinement to F3 noted in §3 above.
* The label PROVED rel. (Hughes Thm 24 and §8, Lean-checked Dirichlet GRH, standard tools) is acceptable under the campaign
  conventions once F2 is applied.
* No effectivity is claimed. Siegel-type inputs (Hughes Lemma 29) are not used, which is consistent with that.

**Not checked:**
* the proofs of Thm 24 (§§5–7) and Lemma 35;
* the correctness of Hughes's §8 beyond the dependence on ν and α;
* the GRH formalisation;
* the downstream COVER and DENSE use.
