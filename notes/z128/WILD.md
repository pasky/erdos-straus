# WILD — an asymmetric sign and two genuinely short lists

## §0

Result: At primes `p≡1 (4)`, uniformly as an odd prime nonresidue q tends to infinity, `λ(p)≤(39.954/π²+o(1)) log q log log q` **without GRH for `q≥(log p)^17`** and **relative to Dirichlet GRH for arbitrary q**. The coefficient can thus be rounded up to `40/π²` for sufficiently large q.

Label:
* **(a) PROVED without GRH** in the stated large-q range (§5), relative to Mertens, Weil–Estermann, rational-function Weil over prime fields, the divisor bound, Erdős–Turán discrepancy, Dirichlet approximation, Aistleitner–Borda–Hauke (ABH) Thms 1,6 and Barkan–Hickerson as cited in [ZAREMBA_TRANSFER §2](../../ZAREMBA_TRANSFER.md), [z93 GLUE §§9.1,9.3,10](../z93/GLUE.md), [z86 WILD §2](../z86/WILD.md) and [Z68_SIGN Lemma 1](../../Z68_SIGN.md). The needed metrical continued fraction facts (including the mixing and Lévy estimates) are proved in §2.1 below. The §2 short-list concentration lemma is unconditional.
* **(b) PROVED for arbitrary q** relative additionally to quadratic reciprocity and the classical explicit formula under Dirichlet GRH (Lean-checked, unrefereed status as reported in [z84 LIT_SCOUT §2](../z84/LIT_SCOUT.md); deduction not formalized). The extra input is used on real auxiliary characters of conductor polynomial in q, not to bound q. Neither version uses a pointwise Zaremba preprint.

Scope: Repository coefficient only, `41.25→39.954` in units of `1/π²` vs GLUE (21); no change of order, p-only improvement, effective threshold or external priority claim. Compare **leading bounds** rather than λ itself. At `q=p^{θ+o(1)}` (θ fixed positive), the unconditional GLUE (11) already wins for `θ>21/(8√e·39.954)≈.0398494`; below this crossover (a) improves on both (11) and (21) where (a) applies. Under GRH, at `q=(log p)^{θ+o(1)}`, (b) improves on the GRH p-only GLUE (12) for `θ<21/39.954≈.525604` and loses for larger θ. No comparison at equality. No implication of length three or ordinary ES.

Review: Cross-model hostile Claude Opus reviews, all ACCEPT-WITH-FIXES on `7c91ca0e9` (pure proof note; no lane scripts or data). Coverage at that pin:
* [A](../../data/z128/xreview/REVIEW_WILD_OPUS.md) `07ffe3a95`: §§0–1,2.2–2.3,3–5 line by line; §2.1 outline and main inequalities, not every probability transfer. Replayed 181 joins, 3000 HJ comparisons, exponents and finite list samples.
* [B](../../data/z128/xreview/REVIEW_WILD_OPUSB.md) `255e819ca`: §1 variants, §§2.2–5 in full, §2.1 displayed inequalities and flow, not every uniformity detail. Replayed 1667 angles, 626 joins, 2000 lengths, 400 planted resonances, exponents and list samples.
* [C](../../data/z128/xreview/REVIEW_WILD_OPUSC.md) `d94feb784`: §§3–5 line by line, §1 variants, §2.2 exponents and identities, §2.3 bookkeeping; §2.1 sketch, not the small-c continuation or reversal bracketing in detail. Replayed signs, light-weight inequality, slope uniqueness, 17458 angles, reciprocity, two-pole samples and exponents.
* [D](../../data/z128/xreview/REVIEW_WILD_OPUSD.md) `b1da153eb`: §1 variants, §§2.2–2.3 and 3–5 line by line, §2.1 outline. Replayed lengths, inversion, 19338 angles, reciprocity, gcd sums, screening, exponents and list samples.
* [E](../../data/z128/xreview/REVIEW_WILD_OPUSE.md) `5fc77de63`: §§0–1,3–5, all exponents; §§2.2–2.3 spot checks, not §2.1 details. Replayed 3000 joins, 20000 length/inversion cases, 16892 angles, reciprocity and screening signs.

* [F](../../data/z128/xreview/REVIEW_WILD_OPUSF.md) `405d21fc7`: at `ad764150c` checked the expanded §2.1 proof line by line, §1 as used there and the assembly in §2.3. Replayed 206,707 reversal and continuant checks, not the asymptotics. Editorial clarifications below. No recheck of §2.2, early §2.3 or §§3–5 at that pin.

No complete re-audit of the upstream inputs, asymptotic numerical verification or external priority check. For D F2 we detail the per-k proof of (2) rather than invoking completion on a subset. For C F6 the five-way decoder, not just its first slot, is the one used.

Triage: RECORD (repository q-coefficient only)

STATUS delta: Replace the arbitrary-q coefficient clause in §1B by “Uniformly as q→∞ the coefficient on `log q log₂ q` is at most `165/(4π²)+o(1)` without GRH (z93 GLUE §11); `39.954/π²+o(1)` (thus `40/π²` for large q) without GRH for `q≥(log p)^17` and for arbitrary q rel. Lean-checked Dirichlet GRH (unrefereed; deduction not formalized), `notes/z128/WILD.md` §§1–5, ABH, Weil, Mertens, metrical CF and z93 §9. Coefficient only; no p-only gain (GRH p-bound wins above the .525604… crossover in §0).”

|Screen|Check|
|---|---|
|F1 odd squares|The input q carries a negative quadratic sign. The sign of a unit at an odd square cannot do so.|
|F2 numerator eight|The [DEDEKIND_ES Thm 4.5 / Cor. 4.6](../../DEDEKIND_ES.md) five-slot decoder at length ≤3 uses **4**, not 8. No claim for 8/11, 8/17, 8/131, 8/241 or the C-even zeros.|
|F3 composite zeros|The signs and coprimality are at prime p. No Type II or U₇ consequence at 4545 or on the composite lists.|
|F4 restricted primes|No assertion of ★, López or a fixed-gcd solution, e.g. at 409, 2521 or 3361.|

**Screen and strategy.** Keep p fixed. In the hard progressions an ES failure excludes every negative label of length ≤3, not just a preferred label. Try to exploit the simultaneous exclusions to force two cheap continued fractions on the *same* pair. The two parts in [GLUE §11](../z93/GLUE.md) cost about `3.9375+2.9375` log-q units (the common conversion is `6/π²` times `log log q`). There one numerator list ranges over essentially the entire modulus, so ABH applies directly. Here the two parts cost `3.77+2.889`, with **both lists shorter than their moduli by powers**, and the second list must work on an already selected positive fraction, not merely give another positive fraction. For these parameters the local-block proposal in GLUE §12 works: §2 handles the endpoints, composite moduli and convergent inequalities, §3 the second separation and §4 the intersection. Then we screen resonances by *one* auxiliary prime simultaneously for almost all the second moduli, without losing its full price twice. No lower bound by averaging over p; no assertion that a large supply of long words, a generated subgroup, or an unpaid root gives a divisor in the moving target of `FRONTIER.md` §2.

## 1. Notation and short-list first moment

Write `L(m/a)` for negative continued fraction (Hirzebruch–Jung, HJ) length with digits ≥2; the argument a is the least positive representative of a unit. Put `C=6/π²`, `W(m)=log m log log m`, `χ=(·/p)` and `λ(p)=min_{χ(a)=−1, 1≤a<p} L(p/a)`. We use the facts that inversion preserves L, and L differs by at most one from the even-index digit sum for `a/m=[0;c₁,…,c_s]` in the canonical regular convention. Both parity sums are `(C+o(1)) W(m)` in probability on uniform units by ABH and Barkan–Hickerson.

**Theorem.** For every ε>0 there exists `Q(ε)` such that for every prime `p≡1 (4)` and odd prime `q≥Q(ε)` with `(q/p)=−1`,

    λ(p) ≤ (39.954/π² + ε) W(q)

(a) without GRH if `q≥(log p)^17`, and (b) for every such q relative to Dirichlet GRH, with the respective other inputs in §0.

**Local notation.** U is a generic list length through §2, specialized to V or U of (5) according to the modulus in §4. In §§1–2 letters denoting prime divisors or dyadic parameters are local, not the screening prime r or auxiliary prime D of §§3–4.

Here is the form of GLUE §9.1 used below. Let `m^{.75+η} ≤ U ≤ m`, η fixed positive, and g any unit modulo m with

    c ≡ g l mod m,   c l ≠ 0    ⇒    |c l| ≥ (m/U)m^ξ                  (1)

for some fixed `ξ>0`. Take `1≤u≤U`, `(u,m)=1`, `a≡−u/g mod m`. Let `T₀=⌈W(m)⌉` and sum the even-index regular digits truncated individually at `T₀`. Their mean over this list is at most `(C+o(1))W(m)` and the proportion with a larger even digit is `o(1)`. The same holds on `[U/2,U]` and, on either interval, with the additional restriction `(u,F)=1` for any fixed F. With no truncation the conclusion used here is that, for each fixed ε>0, a positive fraction depending only on ε have `L(m/a)≤(C+ε)W(m)`.

**Per-k estimate.** As in GLUE §9.1 (15), an upper convergent `n/k`, `l=mn−ak`, just before a digit ≥T gives `ku≡g l mod m`, `kl≤m/T`; replace g by −g for the lower side. For `1≤K≤m^.9`, `U≥m^.955`, any subset I of the integers in `[K,2K)` and either fixed sign, the number of triples with `k∈I, 1≤u≤U, (u,m)=1, 1≤l≤m/(Tk), ku≡±g l mod m` **without primitivity** is

    (φ(m)/m) (U/T) ∑_{k∈I} 1/k + O(U m^{−γ})                          (2)

for some fixed `γ>0`, uniformly for `1/4≤T≤(log m)²`. This includes the subintervals and nonunit k of §2.3 and the `T=1/4` of §2.2. It uses **only** the per-k lattice calculation of GLUE §9.1, extending its small-k argument to the longer range because here U is larger. There is no completion over I.

Indeed for each k, the lattice in `(u,l)` has determinant m, even at nonunit k, since g is a unit. The per-k count from GLUE is `(φ(m)/m)U/(Tk)+O(τ(m)(1+J_k))`, where `J_k` is the maximum number of positive multiples of a nonzero lattice vector fitting the symmetrized box. Sum the errors **absolutely over the entire dyad**. Axis contributions to `∑ J_k` cost `O(K+UKτ(m)/m)`. Short lines with `J_k≤m^.01` cost `O(m^.91)`. The other nonaxis lines project under `(u,l)↦(ku,l)` to lines in the common lattice `c≡±g l mod m`, `|c|≤2KU, |l|≤m/(KT)`. For dyadic multiplicity J in this box, the GLUE area argument gives `O(U/J+J)` lattice points on such lines, each counted for at most `τ(|c|)=m^{o(1)}` k's. By (1), `J≪√(U m/((m/U)m^ξ))=U m^{−ξ/2}`, giving the required power margin. The fixed lower cutoff `1/4` affects only constants.

**Full first moment.** Only for the full count GLUE (16), with the weaker list hypothesis `U≥m^{.75+η}`, split at `m^.75`. Up to that cutoff use the per-k proof with long-line threshold `m^{η/3}`, not `m^.01`: the short-line cost is now `O(m^{.75+η/3})`. For the X application one can take `η=.0002<2.8285/3.77−.75`. Above the cutoff use GLUE's completion of **intervals** in k and u with l fixed, at total cost `m^{.75+o(1)}`. No restriction to arbitrary k-subsets is made there.

Restrict to `[U/2,U]` by subtraction of counts before estimating the digit indicator. For the F restriction use inclusion-exclusion over divisors d of F coprime to m (other terms empty), writing `u=dv` and using `g/d` with cutoff `U/d`: from `c≡(g/d)l` apply (1) to `dc,l`, losing at most a fixed factor `d²` relative to the new threshold. Fixed factors can be absorbed by decreasing η and ξ. Thus the same leading factor occurs in numerator and list cardinality. As in GLUE, impose primitivity up to a fixed prime bound before these subtractions, then let that bound tend to infinity for the limsup. Summation over T and the single estimate at `T₀` prove the mean and tail bounds, and Markov gives a limiting lower fraction at least `ε/(C+ε)`. These estimates alone do not give concentration.

## 2. A nearly full short list

**Lemma.** Given `ε>0` and `ξ>0`, there is `κ>0` such that for every sufficiently large **squarefree** m with `∑_{ℓ|m, ℓ prime} 1/ℓ ≤κ`, every `m^.955≤U≤m`, and every g satisfying (1), all but `≤ε U` integers `1≤u≤U` coprime to m satisfy

    L(m/(−u/g mod m)) ≤ (C+ε) W(m).                                (3)

Only this one side needs concentration. All limits below are uniform by taking arbitrary sequences of parameters and subsequences if necessary. We prove the assertion with prime reciprocal sum tending to zero, which suffices by contradiction, taking `κ→0`.

### 2.1. Metrical facts and endpoints

**Endpoint lemma.** Under the hypotheses of (3) along any sequence with prime reciprocal sum tending to zero, take u uniformly in the stated list of units. At the forward and reversed ends of `a/m`, on each parity, the regular digits through denominator `m^t` contribute at least `(Ct−o(1))W(m)` in probability, for each fixed `0<t≤.12`. The cutoff refers to the denominator **after** the digit. We first prove the metrical statements used in the transfers. Write `Q_j` for the jth regular denominator, `Q₀=1`; appending a finite block multiplies the preceding denominator by between the block continuant and twice that continuant.

**M1. Real inputs.** Here are direct proofs of the ψ-mixing and Lévy estimates needed, to make the covariance input explicit without relying on a version or numbering of the metrical theorems. Let `T(x)={1/x}`, and write ν for Gauss probability with Lebesgue density `h(x)=1/((1+x)log 2)`. Its invariance follows by telescoping in the transfer operator

    P f(y) = ∑_{n≥1} f(1/(n+y))/(n+y)².

For a positive probability density f with `|f′|≤4f`, the density `F=P²f` satisfies `|F′|≤3F`: each two-digit inverse branch has derivative of magnitude ≤1/4 and the logarithmic derivative of its Jacobian has magnitude ≤2, by the continuant formula. The same bounds hold for the sum by absolute convergence. Then `F≥e^{−3}` everywhere. Taking `δ=e^{−3}/10` gives `F=δh+(1−δ)f₁` with `|f₁′|≤4f₁` since `5δh≤F`. Iteration gives `P^j f/h=1+O((1−δ)^{⌊j/2⌋})` uniformly: all residual densities are ≤`e⁴`, and an extra application of P preserves a relative error bound by positivity. Conditional on any finite prefix under ν, the tail has density proportional to h composed with the corresponding inverse branch times its Jacobian; its logarithmic derivative is bounded by 3. Thus for an event A on an initial prefix and B depending on the digits after j intervening places,

    |ν(A∩B)−ν(A)ν(B)| ≤ C₁ ρ^j ν(A)ν(B)       (absolute C₁, ρ<1).

The same covariance bound with expectations holds for nonnegative functions by integration of superlevel events. Also under Lebesgue measure the conditional tail on any full prefix cylinder has density bounded by an absolute constant, by the same distortion estimate.

For clarity, `log Q_n = ∑_{i=0}^{n−1} (−log T^i x)+O(1)`, since the derivative of the inverse branch at the tail has magnitude `(Q_n+Q_{n−1} T^n x)^{−2}`. The average on the right tends in probability to `∫−log x dν=π²/(12 log 2)` (expand `1/(1+x)`). Indeed approximate `−log x` in L¹ by bounded functions of a fixed number of digits, by truncation and the shrinking cylinder diameters. Their averages converge by the displayed covariance estimate and Chebyshev, and the approximation error is uniform in n by stationarity. This proves the needed Lévy law in probability.

For either parity the sum over the regular digits up to `Q_j≤m^t` is therefore `(Ct+o(1))W(m)` in probability, t fixed positive. In detail the single digit has ν-tail `log(1+1/j)/log 2` at threshold j. Truncate at `T₀`: the mean is `log(T₀+1)/log 2`, the second moment is `O(T₀)`, and among `O(log m)` digits the chance of any truncation is `O(log m/T₀)=o(1)`. The variance over either parity of a deterministic prefix of this size is `O(log m (T₀+log² T₀))=o(W(m)²)` by the covariance bound. Sandwich the random length between deterministic lengths `(12t log 2/π² ± η) log m` for arbitrary fixed η>0 using the denominator law. Both parity estimates transfer to uniform real inputs by bounded density relative to ν. They hold also at the first crossing of the cutoff: the maximum digit is `o(W(m))` in probability by the same tail bound at each fixed positive multiple of W, and the denominator at crossing is `m^{t+o(1)}` in probability.

**M2. Rational maximum.** For a uniform reduced numerator mod `d=m^{β₀+o(1)}`, `β₀>0`, the largest digit is `o(W(m))` in probability. In §1 take modulus d and list length d, and choose a separated multiplier g with local separation exponent `ξ₂=.1` (the list then permutes all units). Such a g exists for large d: each signed pair `0<|cl|≤d^.1` rules out ≤`d^.1` choices, so the total excluded is `O(d^.2 log d)<φ(d)`. Use the §1 digit count on both signs at `T=⌈δ W(m)⌉` for any fixed δ>0; the count is `o(φ(d))`.

**M3. Rational prefixes before the middle.** For these reduced fractions the parity sums through `m^t` have the M1 limits when `0<t<β₀/2`. Indeed choose η>0 with `2(t+η)<β₀`. Stop at first crossing, requiring denominator ≤`m^{t+η}` there, and retain only cylinders with the desired parity sums (within any fixed normalized tolerance). They have Lebesgue mass `1−o(1)` by M1. There are `O(m^{2t+2η})` endpoints, since each final convergent has at most two finite expansions. The transfer error is `O(m^{2t+2η}τ(d)/φ(d))=o(1)` by counting units on intervals. As in the cutoff convention above, the crossing digit itself is not counted.

**M4. Rational prefixes past the middle.** For `β₀/2<t<β₀` subtract the reversed suffix from the ABH full sums. The reversed regular digits represent a numerator congruent to `±a⁻¹ mod d` for original numerator a. Its distribution is bounded by twice uniform on units. The possible terminal adjustment `…,j,1→…,j+1` affects only the far end of this reversal. If `Q_i≤m^t<Q_{i+1}` and the whole length is n, the first `n−i` reversed digits have continuant between `d/(2Q_i)` and `d/Q_i`. The first `n−i−1` have continuant at most `d/Q_{i+1}`. Thus for sufficiently small fixed η>0, the first of these continuants exceeds `m^{β₀−t−η}`, and the second is below `m^{β₀−t+η}`. These cutoffs lie strictly below the square-root scale, so M3 brackets the suffix sums up to one boundary digit, negligible by M2. The terminal adjustment cannot affect the bracket with high probability since `i→∞` in probability by M2. Both parities have the same limits; let η decrease. At `t=β₀/2` use monotonicity. M2–M4 extend to a uniform unreduced grid numerator after cancellation: the gcd exceeds `m^η` with probability ≤`τ(d)m^{−η}` for any fixed η, and conditional on that gcd one has a uniform reduced fraction. The sequence formulation implies uniformity: at fixed β₀ and admissible cutoff, for each ε>0 there are η>0 and m₀ such that for every `m≥m₀` and `m^{β₀−η}≤d≤m^{β₀+η}`, the probability of normalized error exceeding ε in the respective reduced statements M2–M4 is at most ε. Otherwise take a contradicting sequence with η tending to zero. This permits averaging over the reduced denominators in the gcd mixture.

**E1. Reverse end.** On the unit list, `a⁻¹≡−g/u mod m` is equidistributed on intervals up to normalized error `m^{.5+o(1)}/U` by interval completion and Weil–Estermann. Indeed sum over the two interval frequencies with normalized weights `O(1/(1+|h|))`, absorbing the gcd in the Weil bound by divisor summation in a nonzero frequency. The sign choice in reversal costs at most a factor two for exceptions. Use M1 cylinders as in M3 with crossing denominator ≤`m^.125`; their total transfer cost is `m^{.75+o(1)}/U=o(1)`. Their denominators are far below m, so endpoint ambiguity is immaterial.

**E2. Forward end, large grid.** Put `β=(−1/g mod m)/m`, take a reduced approximant `b₁/c` with `1≤c≤U`, `|cβ−b₁|≤1/⌊U⌋` by Dirichlet, and write `l=m(cβ−b₁)`, `R=m/U`. If `c≥m^.26`, split the u-list into blocks of c consecutive integers, extending the last block and ignoring coprimality for upper bounds on exceptions. In each, `{uβ}` is within `O(1/c)` of a translate of the full grid of spacing `1/c`. Thus the M1 cylinders of E1 cost `O(m^.25/c)=o(1)` in normalized discrepancy; padding costs at most a factor two. Nonunits have vanishing proportion by the hypothesis on m.

**E3. Forward end, small grid.** Suppose `c<m^.26`. Then `0<|l|≤2R` (nonzero since β has reduced denominator `m>c`) and `c≡−gl mod m`, so `c|l|≥R m^ξ` by (1). Set

    w=|l|/(cR),       D₀=w^(−1/2),      x={uβ}={b₁ u/c + l u/(cm)}.

Here `c≥m^ξ/2`, `D₀≤c m^{−ξ/2}`, `D₀≥√(c/2)`. Along a subsequence take `log_m D₀→s`, `log_m c→β₀`, so `0<s≤β₀−ξ/2`. Fix an endpoint exponent `0<t≤.12`. We use three steps:

1. **Retain a grid prefix.** For any `0<t₁<min(s,t)`, the digits through denominator `m^{t₁}` of the unperturbed grid point `{b₁u/c}` give both sums `(Ct₁+o(1))W(m)` with high probability by M3–M4 (the grid has total variation error `O(c/U)` before excluding nonunits). We check that this prefix survives every displacement of size ≤w. If the prefix occupies N places, we preserve only its rank-N cylinder: x's own prefix through the same denominator cutoff contains at least these N digits, enough for a lower bound. By M2, except on a set of probability o(1), every grid digit is ≤`M=m^{(s−t₁)/3}`. The reduced grid denominator is `m^{β₀+o(1)}` with high probability, so at least two digits remain after the last prefix below the cutoff, since one digit multiplies the denominator by at most `M+1`. Its tail variable has distance `≫M^{−2}` from both 0 and 1 by the two next digits. By bounded distortion the grid point is therefore at distance `≫m^{−2t₁}M^{−2}≫w` from the prefix cylinder endpoints, with the ratio tending to infinity. In particular for `t₁>β₀/2` this uses the maximum-digit estimate, not the pre-middle discrepancy bound. If `s≥t`, let `t₁↑t` and stop here.
2. **Control the crossing when `s<t`.** Fix `0<η<min(s,(t−s)/4)`, and take `t₁=s−η`. For each grid residue, compare the actual conditional list (before deleting nonunits) to uniform measure on the circular interval of length w from that grid point in the direction of l. Indeed the u's are spaced by c and x has mesh `|l|/m`, giving conditional error `O(c/U)` per interval. Thus for events on `O(m^.26)` intervals the two laws, with the same mixture weights, differ by `O(m^.26 c/U)=o(1)`; deleting nonunits costs o(1). In the continuous model take the first crossing of denominator `m^{s+η}`. Boundary cylinders occupy at most `O(m^{−2s−2η}/w)=o(1)` relatively, since only the cylinders at the two endpoints of the circular interval can be cut. The event that the crossing denominator exceeds `m^{s+2η}` is a union of `O(m^{2s+2η})` intervals: in each preceding prefix of denominator ≤`m^{s+η}` require the next digit to exceed the corresponding threshold. Endpoint choices at rationals can be counted separately within the same bound. Such a jump requires a digit ≥`m^η/2`; it has probability o(1) **on the list** by §1 for both signs. The interval comparison transfers this upper bound **from the list to the continuous model**.
3. **Append digits.** In each remaining full crossing cylinder under the continuous law, the tail density is bounded absolutely. By M1, with probability `1−o(1)` uniformly in the cylinder, one can append a block stopping at a block denominator crossing `m^{t−s−3η}`, not exceeding `m^{t−s−(5/2)η}` there, with both parity sums ≥`(C(t−s−3η)−o(1))W(m)`. The full denominator is ≤`2 m^{s+2η}m^{t−s−(5/2)η}≤m^t`. These successful prefixes form a union of `O(m^{2t})` cylinders (the two stopping rules are determined by the digits); use the event of success without requiring containment in the conditioning interval. The comparison in step 2 transfers this lower bound back to the list. The appended digits start after the crossing of `m^{s+η}`, so never reuse those counted in step 1. Adding and letting η decrease proves the endpoint lemma. ∎

### 2.2. The angular estimate in the middle

Here are details to handle squarefree rather than prime denominators in GLUE §12, and to keep a saving relative to U. Write `e(t)=exp(2πit)`. For `m^.119≤K≤m^.881`, `L₀=m/K`, allow arbitrary subintervals of `K≤k<2K` and `L₀ m^{−.001}≤l≤2L₀`. Restrict to `(kl,m)=(k,l)=1`. Take either sign in `f(k,l)=[±g l/k mod m ∈ [1,U]]`. For `1≤|h|≤m^.0003` we have

    |∑_{k,l} f(k,l) e(h m l⁻¹/k)| ≪ m^.952,                     (4)

where the inverse is taken mod k. The zero-mode mass of the full rectangle is `O(U)` by (2) with `T=1/4`. For (4), expand f in frequencies j mod m with coefficients `c_j≪1/(1+|j|)` in centered representatives, by the geometric series.

* For `K≤m^.61`, fix k and complete the l interval mod k, as in GLUE (24). Remove `(l,m)=1` by inclusion-exclusion, writing `l=d w` for each `d|m`, `(d,k)=1`. The additive phase from j is linear and costs at most logarithms on each interval of length ≤k by Fourier completion, even if its frequency is real. By Weil–Estermann the resulting bound, uniform in j including j=0, is

      ≪ m^{o(1)} K (1+L₀/K) √(K|h|) ≪ m^.942.

* For `K>m^.61`, fix l. Replace the angle by `e(−h m k⁻¹/l)e(h m/(kl))` by inverse reciprocity. The second factor costs `O(m^.0013)` in partial summation, uniformly over l in the range. If `j=0`, inclusion-exclusion on `(k,m)=1` gives `≪m^{o(1)}((K/l)|h|+l)` per l before this loss, by Ramanujan sums and `(m,l)=1`. This is sufficient since `K≤m^.881` and `L₀≤m^.39`.
* Otherwise the first factor, extended by zero on nonunits mod l, is l-periodic. Shift out this factor by Cauchy with shifts `l b` for `1≤b≤J₁=⌊m^.106⌋` (pull the periodic factor out of the averaged translates before squaring). These shifts are `O(K)`. The diagonal costs `O(1/J₁)` in the squared sum normalized by K². For a difference `0<|b|<J₁` the resulting correlation on an interval of length `O(K)` is a sum of

      e((±j g l/m)((k+lb)⁻¹ − k⁻¹))

  on units at both arguments modulo m. Completing the interval and using CRT gives `≪m^{1/2+o(1)}(j b,m)^{1/2}`: at primes not dividing jb there are two distinct simple poles, even after addition of the linear completion phase, so apply rational-function Weil; at the others use the trivial bound. Squarefreeness is used here, and `(gl,m)=1` gives `(jgl·lb,m)≤(j,m)(b,m)`. Since `J₁⁻¹∑_{1≤b≤J₁}(b,m)^{1/2}≤τ(m)`, the normalized unsquared k-sum is at most

      m^{o(1)}(J₁^{−1/2} + (m^.5/K)^{1/2} (j,m)^{1/4}).

  The j-weights absorb the gcd by divisor summation over nonzero j. With the partial summation loss this gives `≪m^{1−.053+.0013+o(1)}` in total, as required.

### 2.3. From local angles to the whole sum

We show that the even digits have **at least** the typical leading sum in probability. No independence of blocks is necessary. For an interior convergent `n/k` to `a/m`, its preceding denominator divided by k has the reversed regular expansion through that digit. By the determinant and `mn−ak=±l`, it equals `±m l⁻¹/k mod 1` if `(k,m)=1`, with `l>0`; then `(k,l)=(l,m)=1`. Also `kl≤m`. We can forget the convergent inequalities in an upper bound for the number of bad angles, including either sign. Each actual occurrence maps to a pair and signs, with u determined by the congruence since `U≤m`; equal k at denominator one is irrelevant.

Fix any exponent `.12<t≤.88`, put `H=m^t`, and take the last convergent with `k≤H`. For every fixed `J₀≥4`, except on a set of upper limiting probability `O(1/J₀)` we have `H/J₀≤k≤H`. In fact on a miss `l<m/H` by the following denominator. For `k` on a dyad below `H/J₀` apply (2) with T comparable to `H/(2K)`. Summing the main terms gives `O(1/J₀)`; for `k<H/(2(log m)²)` the pooled cost is `o(1)` by §1's single large-digit test since the next digit then exceeds `(log m)²`. This covers also the initial denominator by the two signs. For fixed `J₀`, (2) excludes shared factors of k with m at a cost tending to zero: on each of the boundedly many dyads `∑_{(k,m)>1} 1/k≪∑_{ℓ|m}1/ℓ+τ(m)/K`, here ℓ prime. It also excludes `l<m^{−.001}m/K` by taking `T=(log m)²` up to a constant.

Apply (4) and Erdős–Turán to each remaining dyad, using `⌊m^.0003⌋` modes. On the enlarged rectangle the discrepancy for any single angle interval is `O(U m^{−.0002})` in number units. Thus any union of ≤`m^.0001` intervals of total length `o(1)` contains `o(U)` occurrences even before imposing that the convergent is the chosen one. Now partition `[.12,.88]` into a fixed number of blocks of equal width `b<.00002`. For a block ending at t, use the reversed prefix through k out to a crossing of denominator `m^{b−η}`, with `0<η<b/2`, and require the crossing by `m^{b−η/2}`. Except on a union as just bounded, both parity sums in this reversed prefix are at least `(C(b−η)−η) W(m)` by the metrical fact, since we used only `O(m^{2b})` cylinder endpoints. Rationals with too short an expansion are also excluded or have denominator too small to be the angle. Cylinder endpoints of these small denominators cannot equal the actual reduced angle of denominator k. Thus no ambiguous terminal digit is used. All the digits read belong to the block in original order: removing the prefix of this reverse expansion from the original end at k leaves denominator at least `k/(2m^{b−η/2})>m^{t−b}`. Both parities were tested so the unknown reversal parity is harmless. Taking the finite union, then `J₀→∞` and `η→0`, gives the middle lower bound `(.76 C−o(1)) W(m)` in probability. Equivalently, for a prescribed accuracy fix b, then η, then J₀ large enough for the union of misses, then κ sufficiently small for the shared-factor cost over all blocks and their `O(log J₀)` dyads. The sequential formulation takes the prime reciprocal sum to zero before sending J₀ to infinity.

Add the forward prefix and reverse suffix from §2.1, stopping just short of `.12` if necessary to avoid overlap: a reverse suffix of denominator `≤m^{.12−η}` leaves an original denominator `≥m^{.88+η}/2`. This yields the full lower bound in probability. By §1, with probability tending to one no digit exceeds `T₀`, and the truncated even sum has normalized mean ≤`C+o(1)`. A nonnegative variable with this mean upper bound and lower bound `C−o(1)` in probability tends to C in probability (bound the expected negative part first). Removing truncation proves (3). ∎

## 3. Paying for the second list by screening the prevalent slopes

We prove the stated limsup by contradiction along a sequence of primes `p≡1 (4)`, odd prime nonresidues q tending to infinity. Suppose `λ(p)/W(q)` exceeds `6.659 C` by a fixed positive margin. By ABH at p (half the numerators are negative) we may assume `p≥q^{6.659+δ}` for a fixed sufficiently small `δ>0`. We set

    U=⌊q^2.77⌋,    V=⌊q^2.8285⌋,
    X=q u,          Y=r v,         U/2<u≤U,   V/2<v≤V,
    q^.060 < r < q^.0605,          r prime.                           (5)

Our eventual sign will be negative on X, positive on Y. At every growing prefix up to `q^3` almost all integers have positive sign by GLUE §9.3's mixed-prefix argument: otherwise a prefix of comparable or smaller scale has both signs in proportions bounded below by the harmonic positivity of `1*χ`, and [z86 WILD §2](../z86/WILD.md) gives limsup coefficient `≤6 C`, since `p>2(q^3)²` suffices to glue without counting distinct words. In particular

    ∑_{s≤q^1.5 prime, χ(s)=−1} 1/s = o(1).                         (6)

This follows also directly by the second-moment argument for `w(n)` in GLUE §9.3 with prefix `q^3`.

We use Dirichlet GRH only in the following elementary form. For a fixed number of real Dirichlet characters of joint modulus `q^{O(1)}`, on any fixed power band `q^a<s<q^b`, `0<a<b`, a consistent tuple of signs occurs at primes s with reciprocal sum bounded below by a positive constant. Consistency means that products giving the principal character have prescribed sign +. Expand the sign indicators: the main term is the reciprocal of the size of the generated character group times the unrestricted sum. The nonprincipal terms are `o(1)` by partial summation from the standard GRH bound `O(√x log²(q^A x))` for the Λ-twist, with A fixed large enough for the modulus. The constants may depend on the fixed number of characters. By (6) we may additionally demand `χ(s)=+1` in the bands used below. This extra condition is **not** included in the polynomial conductor assertion.

**Screening lemma.** For any fixed `τ>0` and any prescribed subset of the v-interval of (5) with positive fixed lower relative size, one can take r of positive sign in (5) such that, except for at most a fraction `2τ+o(1)` of that subset, `r∤v` and

    c ≡ (p/q) l mod r v,   c l ≠ 0    ⇒    |c l| > S=q^.1195.          (7)

Here division is modular; discard `q|v` as well, at negligible cost. This is stronger than (1) at `m=Y` with list length U, since `Y/U≤(1+o(1))q^.119`.

**Proof.** For each v, all pairs violating (7) already modulo v have just one rational slope A/B, reduced with B positive, since any cross determinant has size `≤2S²<v`. Assign weight to that slope equal to the fraction of the given subset producing it. Total weight is ≤1. For a violation modulo rv the slope must satisfy

    p B ≡ q A mod r:                                                 (8)

indeed any common multiplier of A,B in such a pair has absolute value at most `√S<r`. All heavy slopes of weight `>τ` can be removed at once by asking `(qAB/r)=−1` (Legendre symbol) on them. Indeed `0<|AB|≤S<q`, so `q∤AB`. Thus every `qAB` has odd valuation at q and no odd subproduct is a square: these signs are consistent. Thus choose among a set of primes r of positive reciprocal mass with these signs and `χ(r)=+1`. Then `(p/r)=+1` by reciprocity, contradicting (8) on each heavy slope (`A B` necessarily a unit in (8)).

Two distinct slopes can obey (8) simultaneously at only `O(1)` possible primes r, as r divides their nonzero cross determinant of size `≤2S²`. At any r where the total light weight satisfying (8) exceeds `2τ`, the sum of products of weights over ordered distinct such slopes exceeds `2τ²`, by subtracting the diagonal. Summing this bound over r costs only `O(1)` by the cross determinants and the total weight bound. Thus excluding `O_τ(1)` primes suffices, which leaves eligible r. The `r|v` exception is `o(1)` relatively. ∎

The square root in the common multiplier is crucial: the price of r can be **below** the log-size difference between Y and U. Merely shrinking the v-list by that whole difference would give no gain here.

## 4. Joining without conditioning away the first moment

Fix a small accuracy `ε>0` to be chosen in terms of the assumed excess. For **each** positive-sign r in (5) there are `≫U` integers u in (5) with `χ(u)=+1`, `(u,qr)=1`, `φ(X)/X≫1` and

    c ≡ (p/r) l mod X,  c l ≠ 0    ⇒    |c l| > q^.95.                (9)

All constants here are independent of r. Here is the construction, a variant of GLUE §10. Choose a prime z in `(q^.97,q^.99)`. Modulo qz all putative violations again have at most one reduced slope A/B, by `qz>2q^1.90`. In that case `(rAB/q)=−1` by negative sign of q at p and `p≡1 mod 4`: indeed `p B≡r A mod q` after cancellation since `q^.95<q`. Thus the real character `(rAB/·)` is nonprincipal of polynomial conductor. Choose a prime D in `(q^.51,q^.52)` with `(rAB/D)=−1` and `χ(D)=+1`, available with reciprocal mass `≫1` by §3. The sign gives `D∤AB`. Since `D>q^.475`, cancellation of any common multiplier mod D would give `pB≡rA mod D`, contradicting `(p/D)=χ(D)=+1` and `(rAB/D)=−1`. Thus (9) holds on all multiples of qzD (with modulus coprime to r). If there was no violation use any D in the same interval. Count multiples u of zD using the two reciprocal masses and the bounded multiplicity of these prime choices on an integer ≤U. No sign was prescribed on z. Negative z have reciprocal mass `o(1)` by (6), and for `u=zDw` the prefix assertion applies uniformly to w on `(U/(2zD),U/(zD)]` since `U/(zD)≫q^1.26`. More directly, deleting all negative u even from `[1,U]` costs `o(U)`, and deleting multiples of q or r costs `o(U)` as well. We may keep `φ(X)/X` bounded below by a fixed constant on `≫U` choices by the bounded mean of `u/φ(u)`, as in GLUE §9.2.

Let F be the product of primes through a sufficiently large **fixed** B. In the v interval restrict only to `(v,F)=1` initially; call this set V₀. Its size is asymptotic to `V φ(F)/(2F)`. At each of the selected u, apply §1 with modulus X, `g=p/r`, list variable v in V₀. Indeed `X≤q^3.77` and `2.8285>.75·3.77=2.8275`; (9) exceeds `X/V` by a power. A fixed positive fraction of V₀ are units modulo X since `φ(X)/X≫1`. Hence for some `c₀>0` there are at least `c₀ U |V₀|` pairs with

    (X,Y)=1,      L(X/(−Y/p mod X)) ≤ (C+ε)W(X).                      (10)

The constant `c₀` is independent of B and of r: the unit fraction is at least `φ(X)/X−o(1)` by inclusion-exclusion and the mean in §1 is normalized on the restricted list. The onset may depend on B. In particular this counts the pairs *before* imposing (7) or selecting for (3).

Apply the screening lemma to V₀ with `2τ<c₀/8`. For its choice of r discard failures of (7), the nonunits specified there and v with `χ(v)≠+1`; this loses fewer than `c₀|V₀|/4` rows eventually. For the concentration lemma fix a positive ξ small enough for (7), for example `.0001`, and choose its accuracy smaller than both ε and `c₀/8`. Take B so large that dropping also nonsquarefree v and those with `∑_{s|v prime} 1/s>κ/2` loses fewer than another `c₀ |V₀|/4` rows. Indeed the unrestricted count of `s²|v` for `s>B` and the unrestricted sum of the reciprocal tails over v are each `O(V/B)`; Mertens absorbs the fixed V₀ restriction. For clarity the choice order is

    excess margin → ε → c₀(ε) → τ<c₀/16, ε′<min(ε,c₀/8), ξ=.0001
                  → κ(ε′,ξ) → B → V₀ → r → selected u-set(r) → pairs.

Here ε′ is the concentration accuracy; r is chosen from V₀,p,q before the u-set. Then Y is squarefree with prime reciprocal sum ≤κ and `U≥Y^.955`. Lemma (3) at `m=Y, g=p/q` removes fewer than `c₀ U/8` of the coprime u per retained row, so some pair in (10) satisfies as well

    L(Y/(−X/p mod Y)) ≤ (C+ε)W(Y).                                   (11)

There is no assertion that two unrelated positive fractions intersect.

For this pair take `X′=−p/Y mod X`, `Y′=−p/X mod Y`. By inversion these are the two costs just bounded. Join the reversed first HJ word, the integer digit `(p+X′Y+XY′)/(XY)≥2`, and the second HJ word, as in z86 WILD §2. The result is `p/A` with `X A≡Y mod p`, so A is negative. Its length is at most

    1+(C+ε)(W(X)+W(Y)) ≤ ((C+ε)·6.659+o(1)) W(q).

Taking ε small gives the contradiction and proves the result. ∎

**Gap to ordinary ES.** Even simultaneous low *total* costs need not make either residue in (10)–(11) equal to 1. At this cut, length three would require `X′=Y′=1`, exactly `X|p+Y` and `Y|p+X`. Here `χ(X)=−1, χ(Y)=+1` give `χ(A)=−1`. For a length-three word `p/A=[[v,t,u]]` this would suffice at hard primes by [DEDEKIND_ES Thm 4.5, Cor. 4.6](../../DEDEKIND_ES.md): **one of** `tu−1=A, tv−1, t, u, v` is divisible by 4, not necessarily A. The screening argument genuinely uses that all cheaper negative words would have to be absent in its contradiction, but the cheap prefixes it excludes cost order `W(q)`, not three. A next test is whether the separation-screen argument can be run on a much thinner family already satisfying **one** of these equalities; the angular estimate (4) does not give a saving relative to such a family. No transfer from the long words to an actual divisor-class hit is established.

## 5. Removing GRH when `q≥(log p)^17`

In this range `log p≤q^{1/17}`. In §3 simply exclude from r the prime divisors of `p B−q A` for the `≤1/τ` heavy slopes. Each difference is nonzero by the size of p, and these primes in (5) have total reciprocal mass `O_τ(q^{1/17−.060})=o(1)` by taking logs. In §4, for each z admitting a slope, likewise exclude from D the prime divisors of the nonzero `p B−r A`; this costs `O(q^{1/17−.51})=o(1)` uniformly. Mertens and (6) alone now supply the primes, and the same common-multiplier exclusions, light-slope bound and proof apply. No GRH or character distribution in an auxiliary progression is used here. The p-only estimates remain unchanged; §0 gives the leading-coefficient crossovers with GLUE §9 for both versions.
