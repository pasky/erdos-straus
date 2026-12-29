# WILD — an asymmetric sign and two genuinely short lists

## §0

Result: At primes `p≡1 (4)`, for **any odd prime nonresidue q**, uniformly as `q→∞`, the least negative HJ length is at most `(40/π²) log q log log q`. More precisely, the proof gives a limsup at most `6·6.659/π²`. The input of GRH is used on **auxiliary characters of conductor polynomial in q**, not to bound q. **Without GRH** the same result holds for `q≥(log p)^17` (§5). A separate short-list concentration lemma (§2) is unconditional.

Label: PROVED relative to Dirichlet GRH (Lean-checked, unrefereed status as reported in [z84 LIT_SCOUT §2](../z84/LIT_SCOUT.md)), the classical GRH explicit formula, Mertens, Weil–Estermann, rational-function Weil over prime fields, the divisor bound, Erdős–Turán discrepancy, quadratic reciprocity and the classical metrical continued fraction facts specified in §2, Aistleitner–Borda–Hauke (ABH) Thms 1,6 and Barkan–Hickerson as cited in [ZAREMBA_TRANSFER](../../ZAREMBA_TRANSFER.md), and the elementary arguments of [z93 GLUE §§9–10](../z93/GLUE.md) and [z86 WILD §2](../z86/WILD.md). No use of either pointwise Zaremba preprint.

Scope: Comparison only to `165/(4π²)` without GRH in GLUE §11. No improvement of its p-only bounds, no unconditional improvement claimed over the entire q range, no external priority claim. No proof of length three or ordinary ES.

Review: none

Triage: RECORD (review owed)

STATUS delta: In §1B negative CF length, after the `165/(4π²)` clause: “`40/π²` for `q≥(log p)^17`, also for arbitrary q rel. to Dirichlet GRH for auxiliary characters (z128 WILD §§1–5, using ABH, Weil, metrical CF and z93 §9 instead of Katz–Deligne).”

|Screen|Check|
|---|---|
|F1 odd squares|The input q carries a negative quadratic sign. The sign of a unit at an odd square cannot do so.|
|F2 numerator eight|The five-slot decoder at length ≤3 uses **4**, not 8. No claim for 8/11, 8/17, 8/131, 8/241 or the C-even zeros.|
|F3 composite zeros|The signs and coprimality are at prime p. No Type II or U₇ consequence at 4545 or on the composite lists.|
|F4 restricted primes|No assertion of ★, López or a fixed-gcd solution, e.g. at 409, 2521 or 3361.|

**Screen and strategy.** Keep p fixed. In the hard progressions an ES failure excludes every negative label of length ≤3, not just a preferred label. Try to exploit the simultaneous exclusions to force two cheap continued fractions on the *same* pair. The two parts in [GLUE §11](../z93/GLUE.md) cost about `3.9375+2.9375` log-q units (the common conversion is `6/π²` times `log log q`). There one numerator list ranges over essentially the entire modulus, so ABH applies directly. Here the two parts cost `3.77+2.889`, with **both lists shorter than their moduli by powers**, and the second list must work on an already selected positive fraction, not merely give another positive fraction. We prove a version of the local-block proposal in GLUE §12, including the small-denominator resonance case. Then we screen resonances by *one* auxiliary prime simultaneously for almost all the second moduli, without losing its full price twice. No lower bound by averaging over p; no assertion that a large supply of long words, a generated subgroup, or an unpaid root gives a divisor in the moving target of `FRONTIER.md` §2.

## 1. Notation and short-list first moment

Write `L(m/a)` for negative continued fraction (Hirzebruch–Jung, HJ) length with digits ≥2; the argument a is the least positive representative of a unit. Put `C=6/π²`, `W(m)=log m log log m`, `χ=(·/p)` and `λ(p)=min_{χ(a)=−1, 1≤a<p} L(p/a)`. We use the facts that inversion preserves L, and L differs by at most one from the even-index digit sum for `a/m=[0;c₁,…,c_s]` in the canonical regular convention. Both parity sums are `(C+o(1)) W(m)` in probability on uniform units by ABH and Barkan–Hickerson.

Here is the form of GLUE §9.1 used below. Let `m^{.75+η} ≤ U ≤ m`, η fixed positive, and g any unit modulo m with

    c ≡ g l mod m,   c l ≠ 0    ⇒    |c l| ≥ (m/U)m^ξ                  (1)

for some fixed `ξ>0`. Take `1≤u≤U`, `(u,m)=1`, `a≡−u/g mod m`. Let `T₀=⌈W(m)⌉` and sum the even-index regular digits truncated individually at `T₀`. Their mean over this list is at most `(C+o(1))W(m)` and the proportion with a larger even digit is `o(1)`. The same holds on `[U/2,U]` and, on either interval, with the additional restriction `(u,F)=1` for any fixed F. With no truncation the conclusion used here is that, for each fixed ε>0, a positive fraction depending only on ε have `L(m/a)≤(C+ε)W(m)`.

**Justification of the variants.** The proof of (15)–(16) there uses `k u≡g l mod m` for an upper convergent `n/k`, `l=mn−ak`, with `kl≤m/T` for the digit ≥T. For the other side replace g by −g. The small-k lattice proof works up to any fixed exponent less than `log_m U` by a fixed margin: the bound for the number J of multiples on an image line is now `J≪√(U m/((m/U)m^ξ))=U m^{−ξ/2}`. All other arguments use only that g is a unit. We will also use this part in isolation: for `K≤m^{.9}` and `U≥m^{.955}`, in any subset of `K≤k<2K` the count of `(k,u,l)` with `1≤l≤m/(Tk)` and either specified sign in the congruence, **without primitivity**, is

    (φ(m)/m) (U/T) ∑_k 1/k + O(U m^{−γ})                          (2)

for some fixed `γ>0`, uniformly for `1≤T≤(log m)²`. Indeed the small-k error is summed absolutely in k; the line count and axis bounds apply to every dyad, using a long-line threshold `m^.01` or a smaller fixed power. The remaining large-k argument for (16) splits at `m^.75` as there. Restrictions to `[U/2,U]` use subtraction of the counts *before* estimating the digit indicator. For the F restriction use inclusion-exclusion over divisors d of F coprime to m (other terms empty), writing `u=dv` and using `g/d` with cutoff `U/d`: separation loses only a fixed factor in (1). Thus the same leading factor occurs in the numerator and list cardinality. As in GLUE, impose primitivity up to a fixed prime bound before these subtractions, then let that bound tend to infinity for the limsup. Summation over T and the single estimate at `T₀` prove the assertions by Markov. These first-moment statements do not by themselves give concentration.

## 2. A nearly full short list

**Lemma.** Given `ε>0` and `ξ>0`, there is `κ>0` such that for every sufficiently large **squarefree** m with `∑_{r|m, r prime} 1/r ≤κ`, every `m^.955≤U≤m`, and every g satisfying (1), all but `≤ε U` integers `1≤u≤U` coprime to m satisfy

    L(m/(−u/g mod m)) ≤ (C+ε) W(m).                                (3)

Only this one side needs concentration. All limits below are uniform by taking arbitrary sequences of parameters and subsequences if necessary. We prove the assertion with prime reciprocal sum tending to zero, which suffices by contradiction, taking `κ→0`.

### 2.1. Metrical facts and endpoints

For uniform real `x∈(0,1)`, the sums on each parity through the last regular convergent of denominator ≤`m^t` are `(Ct+o(1))W(m)` in probability, t fixed positive. We may instead stop at the crossing or discard a fixed number of final terms. This uses Lévy's denominator growth theorem and exponential ψ-mixing of Gauss digits under Gauss measure (classical Gauss–Kuzmin mixing for separated cylinders, e.g. the continued-fraction mixing theorem of Iosifescu–Kraaikamp). Indeed the digit tail is `log(1+1/j)/log 2`; truncate at `T₀`. With `O(log m)` digits the chance of any truncation tends to zero, and the variance of either sum is `O(log m (T₀+log² T₀))=o(W(m)²)` by summing covariances. The number of digits through the cutoff divided by `log m` tends to `12 t log 2/π²`; sandwich between deterministic lengths and use bounded density of Lebesgue measure relative to Gauss measure. This reasoning also makes the log denominator overshoot `o(log m)` in probability. For a finite prefix cylinder, the continued fraction tail of a uniform real in it has density bounded by an absolute constant relative to Lebesgue, by the fractional-linear change of variables. Denominators after appending a block grow by the block continuant up to a factor two, by the continuant product identity.

Consequently when `a/d` is a uniform reduced fraction with fixed `d=m^{b+o(1)}`, `b>0`, both parity sums up to denominator `m^t`, `0<t<b`, are again `(Ct+o(1))W(m)` in probability. Here and below a cutoff can be taken on the denominator of the convergent **after** the digit. For `t<b/2` transfer the real estimate by counting cylinder endpoints: except with probability o(1) one can stop at first crossing with denominator `≤m^{t+η}` for any sufficiently small η. These cylinders have `O(m^{2t+2η})` endpoints (each final convergent has at most two finite expansions), and each interval has normalized discrepancy `O(τ(d)/φ(d))` on the reduced fractions. For `t>b/2` subtract the reversed suffix from the ABH full sums. The reversed regular digits represent a uniform reduced numerator up to sign over d (numerator congruent to `±a⁻¹`), with at most a terminal adjustment `…,j,1→…,j+1`. For the cutoff, if the original prefix ends at denominator D, the complementary reversed block has denominator between `d/(2D)` and `d/D`. Hence its length in digits is bracketed by the stopping lengths at exponents `b−t±η` up to one boundary digit: use the last D below the cutoff and the first above. Both parities have the same limits; bracket first then let η decrease. A possible boundary digit is harmless: the largest regular digit is `o(W(m))` in probability, as follows. Apply §1 with `U=d` and **choose** a separated unit g (the list then permutes all units). Such a g exists for large d: each signed pair `|cl|≤d^.1` rules out ≤`d^.1` choices of g, so the total excluded is `O(d^.2 log d)<φ(d)`. Use both signs and `T=⌈δ W(m)⌉` for each fixed δ>0; the count is `o(φ(d))`. At `t=b/2` use monotonicity. The estimates also apply to uniform unreduced grid numerators mod d after cancellation: the gcd exceeds `m^η` with probability `≤τ(d)m^{−η}` for any fixed η, and conditional on that gcd one has a uniform reduced fraction.

We need **lower** estimates through `m^.12` at both ends of `a/m`. For the reversed end, `a⁻¹≡−g/u mod m` is equidistributed on intervals up to normalized error `m^{.5+o(1)}/U` by interval completion and Weil–Estermann. Indeed sum over the two interval frequencies with normalized weights `O(1/(1+|h|))`, absorbing the gcd in the Weil bound by summing over divisors in a nonzero frequency. The sign choice in reversal costs at most a factor two. Thus the same cylinder comparison works to `.12`.

For the forward end put `β=(−1/g mod m)/m` and take a reduced approximant `b/c` with `1≤c≤U, |cβ−b|≤1/⌊U⌋` by Dirichlet. Write `l=m(cβ−b)`, `R=m/U`. If `c≥m^.26`, split the u-list into blocks of c consecutive integers, extending the last block and ignoring coprimality for upper bounds on exceptions. In each, `{uβ}` is within `O(1/c)` of a translate of the full grid of spacing `1/c`; cylinder comparison proves the result. If `c<m^.26` then `0<|l|≤2R` and `c|l|≥R m^ξ` by (1). Write

    w=|l|/(cR),       D=w^(−1/2),      x={uβ}={b u/c + l u/(cm)}.

Here `c≥m^ξ/2`, `D≤c m^{−ξ/2}`, `D≥√(c/2)`. Pass to a subsequence with `log_m D→s`, `log_m c→b₀`. For any `0<t<min(s,.12)`, the regular prefix through denominator `m^t` is typical for the grid `b u/c` by the rational assertion above, and is retained under the perturbation of size w with probability tending to one. Indeed choose a slightly larger exponent `t′<min(s,b₀)`; the first crossing of `m^t` is ≤`m^{t′}` with high probability (by the parity sum assertion at bracketing cutoffs, or determinant reversal and the maximum digit bound). More directly, take the last prefix below `m^t`: unless the next digit exceeds `m^{(s−t)/3}`, the point is at distance `≫m^{−2t} m^{−2(s−t)/3}` from either endpoint of this prefix cylinder, provided also the following digit is ≤`m^{(s−t)/3}`. This follows by the tail variable and bounded distortion, and the grid's reduced denominator is `m^{b₀+o(1)}` with `b₀>s`. Use the latter distance test, which also avoids any boundary convention at the crossing. Thus the retained digits give the required lower bound to `min(s,.12)` by taking limits from below.

If `s<.12` one must **add** the next segment. Conditional on the grid residue, x is uniformly spaced in a circular interval of length w, up to endpoint errors of `O(c/U)` in normalized counts per subinterval. Each interval can be replaced by continuous uniform measure for any union of prefix cylinders ending below `m^.13`, at cost `O(m^.26 c/U)=o(1)`. On any such interval the full cylinders stopping when the denominator first exceeds `m^{s+η}` cover all but `o(1)` relatively: at most two boundary cylinders of lengths `≤m^{−2s−2η}` are lost on a nonwrapping piece. For the possible overshoot, the first digits through `m^{s−η}` agree with the grid as above with high probability also for a continuous perturbation. To bound large jumps **at** the crossing, transfer the event of a jump taking the denominator from `≤m^{s+η}` to `>m^{s+2η}` to the actual list: it is a union of `O(m^{2s+2η})` intervals by the digit threshold in each preceding cylinder. Such jumps have probability o(1) on the list by §1 for both signs. The same holds for any ignored nonunits since `φ(m)/m→1`. Now within each full cylinder with controlled overshoot, take an appended block stopping at a block denominator `m^{.12−s−3η}`. By the real estimate this gives both parity sums at least `(C(.12−s−3η)−o(1))W(m)` with high probability and can be stopped before block denominator `m^{.12−s−(5/2)η}`. All resulting full prefix denominators are ≤`m^.12` and all events just used transfer by the interval comparison. This second block does not reuse any earlier retained digit. Take η arbitrarily small. This establishes the endpoint lower bounds.

### 2.2. The angular estimate in the middle

Here are details to handle squarefree rather than prime denominators in GLUE §12, and to keep a saving relative to U. Write `e(t)=exp(2πit)`. For `m^.119≤K≤m^.881`, `L=m/K`, allow arbitrary subintervals of `K≤k<2K` and `L m^{−.001}≤l≤2L`. Restrict to `(kl,m)=(k,l)=1`. Take either sign in `f(k,l)=[±g l/k mod m ∈ [1,U]]`. For `1≤|h|≤m^.0003` we have

    |∑_{k,l} f(k,l) e(h m l⁻¹/k)| ≪ m^.952,                     (4)

where the inverse is taken mod k. The zero-mode mass of the full rectangle is `O(U)` by (2), allowing `T=1/4` by the same proof since only constant factors change. For (4), expand f in frequencies j mod m with coefficients `O(1/(1+|j|))` in centered representatives.

* For `K≤m^.61`, fix k and complete the l interval mod k, as in GLUE (24). Remove `(l,m)=1` by inclusion-exclusion, writing `l=d w` for each `d|m`, `(d,k)=1`. The additive phase from j is linear and costs at most logarithms on each interval of length ≤k by Fourier completion, even if its frequency is real. By Weil–Estermann the resulting total is

      ≪ m^{o(1)} K (1+L/K) √(K|h|) ≪ m^.942.

* For `K>m^.61`, fix l. Replace the angle by `e(−h m k⁻¹/l)e(h m/(kl))` by inverse reciprocity. The second factor costs `O(m^.0013)` in partial summation, uniformly over l in the range. If `j=0`, inclusion-exclusion on `(k,m)=1` gives `≪m^{o(1)}((K/l)|h|+l)` per l before this loss, by Ramanujan sums and `(m,l)=1`. This is sufficient since `K≤m^.881` and `L≤m^.39`.
* Otherwise the first factor, extended by zero on nonunits mod l, is l-periodic. Shift out this factor by Cauchy with shifts `l b` for `1≤b≤J=⌊m^.106⌋` (pull the periodic factor out of the averaged translates before squaring). These shifts are `O(K)`. The diagonal costs `O(1/J)` in the squared sum normalized by K². For a difference `0<|b|<J` the resulting correlation on an interval of length `O(K)` is a sum of

      e((±j g l/m)((k+lb)⁻¹ − k⁻¹))

  on units at both arguments modulo m. Completing the interval and using CRT gives `≪m^{1/2+o(1)}(j b,m)^{1/2}`: at primes not dividing jb there are two distinct simple poles, even after addition of the linear completion phase, so apply rational-function Weil; at the others use the trivial bound. Squarefreeness is used here. Since `J⁻¹∑_{1≤b≤J}(b,m)^{1/2}≤τ(m)`, the normalized unsquared k-sum is at most

      m^{o(1)}(J^{−1/2} + (m^.5/K)^{1/2} (j,m)^{1/4}).

  The j-weights absorb the gcd by divisor summation over nonzero j. With the partial summation loss this gives `≪m^{1−.053+.0013+o(1)}` in total, as required.

### 2.3. From local angles to the whole sum

We show that the even digits have **at least** the typical leading sum in probability. No independence of blocks is necessary. For an interior convergent `n/k` to `a/m`, its preceding denominator divided by k has the reversed regular expansion through that digit. By the determinant and `mn−ak=±l`, it equals `±m l⁻¹/k mod 1` if `(k,m)=1`, with `l>0`; then `(k,l)=(l,m)=1`. Also `kl≤m`. We can forget the convergent inequalities in an upper bound for the number of bad angles, including either sign. Each actual occurrence maps to a pair and signs, with u determined by the congruence since `U≤m`; equal k at denominator one is irrelevant.

Fix any exponent `.12<t≤.88`, put `H=m^t`, and take the last convergent with `k≤H`. For every fixed `J₀≥4`, except on a set of upper limiting probability `O(1/J₀)` we have `H/J₀≤k≤H`. In fact on a miss `l<m/H` by the following denominator. For `k` on a dyad below `H/J₀` apply (2) with T comparable to `H/(2K)`. Summing the main terms gives `O(1/J₀)`; for `k<H/(2(log m)²)` the pooled cost is `o(1)` by §1's single large-digit test since the next digit then exceeds `(log m)²`. This covers also the initial denominator by the two signs. For fixed `J₀`, (2) excludes shared factors of k with m at a cost tending to zero: on each of the boundedly many dyads `∑_{(k,m)>1} 1/k≪∑_{r|m}1/r+τ(m)/K`, here r prime. It also excludes `l<m^{−.001}m/K` by taking `T=(log m)²` up to a constant.

Apply (4) and Erdős–Turán to each remaining dyad, using `⌊m^.0003⌋` modes. On the enlarged rectangle the discrepancy for any single angle interval is `O(U m^{−.0002})` in number units. Thus any union of ≤`m^.0001` intervals of total length `o(1)` contains `o(U)` occurrences even before imposing that the convergent is the chosen one. Now partition `[.12,.88]` into a fixed number of blocks of equal width `b<.00002`. For a block ending at t, use the reversed prefix through k out to a crossing of denominator `m^{b−η}`, with `0<η<b/2`, and require the crossing by `m^{b−η/2}`. Except on a union as just bounded, both parity sums in this reversed prefix are at least `(C(b−η)−η) W(m)` by the metrical fact, since we used only `O(m^{2b})` cylinder endpoints. Rationals with too short an expansion are also excluded or have denominator too small to be the angle. Cylinder endpoints of these small denominators cannot equal the actual reduced angle of denominator k. Thus no ambiguous terminal digit is used. All the digits read belong to the block in original order: removing the prefix of this reverse expansion from the original end at k leaves denominator at least `k/(2m^{b−η/2})>m^{t−b}`. Both parities were tested so the unknown reversal parity is harmless. Taking the finite union, then `J₀→∞` and `η→0`, gives the middle lower bound `(.76 C−o(1)) W(m)` in probability.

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

indeed any common multiplier of A,B in such a pair has absolute value at most `√S<r`. All heavy slopes of weight `>τ` can be removed at once by asking `(qAB/r)=−1` (Legendre symbol) on them. These are consistent signs, since every `qAB` has odd valuation at q and no odd subproduct is a square. Thus choose among a set of primes r of positive reciprocal mass with these signs and `χ(r)=+1`. Then `(p/r)=+1` by reciprocity, contradicting (8) on each heavy slope (`A B` necessarily a unit in (8)).

Two distinct slopes can obey (8) simultaneously at only `O(1)` possible primes r, as r divides their nonzero cross determinant of size `≤2S²`. At any r where the total light weight satisfying (8) exceeds `2τ`, the sum of products of weights over ordered distinct such slopes exceeds `2τ²`, by subtracting the diagonal. Summing this bound over r costs only `O(1)` by the cross determinants and the total weight bound. Thus excluding `O_τ(1)` primes suffices, which leaves eligible r. The `r|v` exception is `o(1)` relatively. ∎

The square root in the common multiplier is crucial: the price of r can be **below** the log-size difference between Y and U. Merely shrinking the v-list by that whole difference would give no gain here.

## 4. Joining without conditioning away the first moment

Fix a small accuracy `ε>0` to be chosen in terms of the assumed excess. For **each** positive-sign r in (5) there are `≫U` integers u in (5) with `χ(u)=+1`, `(u,qr)=1`, `φ(X)/X≫1` and

    c ≡ (p/r) l mod X,  c l ≠ 0    ⇒    |c l| > q^.95.                (9)

All constants here are independent of r. Here is the construction, a variant of GLUE §10. Choose a prime z in `(q^.97,q^.99)`. Modulo qz all putative violations again have at most one reduced slope A/B, by `qz>2q^1.90`. In that case `(rAB/q)=−1` by negative sign of q at p and `p≡1 mod 4`: indeed `p B≡r A mod q` after cancellation since `q^.95<q`. Thus the real character `(rAB/·)` is nonprincipal of polynomial conductor. Choose a prime D in `(q^.51,q^.52)` with `(rAB/D)=−1` and `χ(D)=+1`, available with reciprocal mass `≫1` by §3. Since `D>q^.475`, cancellation of any common multiplier mod D is again valid, so (9) holds on all multiples of qzD. If there was no violation use any D in the same interval. Count multiples u of zD using the two reciprocal masses and the bounded multiplicity of these prime choices on an integer ≤U. Removing nonpositive signs and multiples of q or r costs `o(U)`. We may keep `φ(X)/X` bounded below by a fixed constant on `≫U` choices by the bounded mean of `u/φ(u)`, as in GLUE §9.2.

Let F be the product of primes through a sufficiently large **fixed** B. In the v interval restrict only to `(v,F)=1` initially; call this set V₀. Its size is asymptotic to `V φ(F)/(2F)`. At each of the selected u, apply §1 with modulus X, `g=p/r`, list variable v in V₀. Indeed `X≤q^3.77` and `2.8285>.75·3.77=2.8275`; (9) exceeds `X/V` by a power. A fixed positive fraction of V₀ are units modulo X since `φ(X)/X≫1`. Hence for some `c₀>0` there are at least `c₀ U |V₀|` pairs with

    (X,Y)=1,      L(X/(−Y/p mod X)) ≤ (C+ε)W(X).                      (10)

The constant `c₀` is independent of B and of r: the unit fraction is at least `φ(X)/X−o(1)` by inclusion-exclusion and the mean in §1 is normalized on the restricted list. The onset may depend on B. In particular this counts the pairs *before* imposing (7) or selecting for (3).

Apply the screening lemma to V₀ with `2τ<c₀/8`. For its choice of r discard failures of (7), the nonunits specified there and v with `χ(v)≠+1`; this loses fewer than `c₀|V₀|/4` rows eventually. For the concentration lemma fix a positive ξ small enough for (7), for example `.0001`, and choose its accuracy smaller than both ε and `c₀/8`. Take B so large that dropping also nonsquarefree v and those with `∑_{s|v prime} 1/s>κ/2` loses fewer than another `c₀ |V₀|/4` rows. Indeed the unrestricted count of `s²|v` for `s>B` and the unrestricted sum of the reciprocal tails over v are each `O(V/B)`; Mertens absorbs the fixed V₀ restriction. This choice of B is made **before** r is selected. Then Y is squarefree with prime reciprocal sum ≤κ and `U≥Y^.955`. Lemma (3) at `m=Y, g=p/q` removes fewer than `c₀ U/8` of the coprime u per retained row, so some pair in (10) satisfies as well

    L(Y/(−X/p mod Y)) ≤ (C+ε)W(Y).                                   (11)

There is no assertion that two unrelated positive fractions intersect.

For this pair take `X′=−p/Y mod X`, `Y′=−p/X mod Y`. By inversion these are the two costs just bounded. Join the reversed first HJ word, the integer digit `(p+X′Y+XY′)/(XY)≥2`, and the second HJ word, as in z86 WILD §2. The result is `p/A` with `X A≡Y mod p`, so A is negative. Its length is at most

    1+(C+ε)(W(X)+W(Y)) ≤ ((C+ε)·6.659+o(1)) W(q).

Taking ε small gives the contradiction and proves the result. ∎

**Gap to ordinary ES.** Even simultaneous low *total* costs need not make either residue in (10)–(11) equal to 1. At this cut, length three would require `X′=Y′=1`, exactly `X|p+Y` and `Y|p+X`. With the opposite signs that would give ES by [DEDEKIND_ES §4](../../DEDEKIND_ES.md) at the hard primes. The screening argument genuinely uses that all cheaper negative words would have to be absent in its contradiction, but the cheap prefixes it excludes cost order `W(q)`, not three. A next test is whether the separation-screen argument can be run on a much thinner family already satisfying **one** of these equalities; the angular estimate (4) does not give a saving relative to such a family. No transfer from the long words to an actual divisor-class hit is established.

## 5. Removing GRH when `q≥(log p)^17`

In this range `log p≤q^{1/17}`. In §3 simply exclude from r the prime divisors of `p B−q A` for the `≤1/τ` heavy slopes. Each difference is nonzero by the size of p, and these primes in (5) have total reciprocal mass `O_τ(q^{1/17−.060})=o(1)` by taking logs. In §4, for each z admitting a slope, likewise exclude from D the prime divisors of the nonzero `p B−r A`; this costs `O(q^{1/17−.51})=o(1)` uniformly. Mertens and (6) alone now supply the primes, and the same common-multiplier exclusions, light-slope bound and proof apply. No GRH or character distribution in an auxiliary progression is used here. On the other hand, when allowing GRH, GLUE §9's p-only `log₂ p log₃ p` estimate may already be better numerically than our q-bound; the point of retaining q as the scale is when q is especially small compared with `log p`.
