# RELAY — sharp almost-all scales for local ES triples and an exact-debt graph

## §0

Result: At almost all primes the first missed modulus for locally liftable triples of sorted ES denominators has log exponent 3/2, and the first missed height for mixed exact valuations and unit parts has log exponent 3, even requiring Type II.

Parameters: Fix `0<α<3`, `0<η<(3−α)/4`. In any H consecutive positive integers, `H≥H₀(α,η)`, the exception bounds below are **absolute counts** of primes in the indicated class, not proportions among the primes present. Write `E=O_{α,η}(H exp(−(log H)^((3−α)/4−η)))`. In §§4–7 the class is **all odd primes**; E indicates the same bound, not identical exceptional sets. Constants and onset are ineffective here. External priority unchecked; no priority claim.

Result (§§1–3): Off E exceptions at primes `p≡1 (4)` the direct debt graph contains every arrow `D→h` on `[1,(log H)^α]`: at some direct level k an **exhibited minimizer** has the entire incoming D in its actual gcd and the outgoing h as **unrestricted minimum**. On consecutive table arrows the previous credit can be released (§1).

Label (§§1–3): PROVED rel. Bombieri–Vinogradov (BV), Brun–Titchmarsh (BT), Mertens, the elementary divisor bound and [CHARGE §3](CHARGE.md) (`8c30c331b`, lock retained at `3f3df6fcf`; reciprocity for screen F1). Uses the private-prime and conditional moment methods of [z120 LIULIFT §§3,4,6](../z120/LIULIFT.md), including the interval transfer after Liu II §§6.3,9.5.

Scope: Almost all only. The graph permits **any** in-range itinerary online at the same p. A final arrow to 1 alone gives an ES solution. Each receiving level with debt >1 admits **no** ES completion. The table lifts give compact states, but we control the minimum debt, not a REMDESC path or decreasing floor remainder. An arrow need not preserve the donor's integer root u. No pointwise proof, improved ES exceptional exponent or named-conjecture implication.

Result (§4): The least missed height of an admissible finite specification of **all three exact sorted denominator valuations** is `(log p)^{3+o(1)}` in prime probability, even requiring Type II. The lower bound (supply) has exception **count** E among all odd primes, not the graph's particular exceptional set. The test height charges a marked prime to the maximum requested exponent or 1, whichever is greater.

Label (§4): PROVED rel. maximal-endpoint BV (ineffective via Siegel–Walfisz), BT, Mertens, the divisor bound, §2's elementary squarefree count and §3's Bernstein/Markov estimate for supply; Elsholtz–Tao Thm 1.1, [z128 SCARCITY §2](../z128/SCARCITY.md) including its z80 EXTREME moment, and PNT for sharpness. No dependence on CHARGE. Review C §4 found no earlier in-repo statement; external priority unchecked here.

Result (§5): Off E exceptions among **all odd primes**, every locally admissible **unit triple** of denominator residues is attained in sorted order by Type II, simultaneously for odd moduli `1<M≤(log H)^{α/2}` coprime to p. The least missed modulus for unit triples is `(log p)^{3/2+o(1)}` in prime probability even allowing both types.

Label (§5): PROVED rel. BV, BT, Mertens and the divisor bound for supply; Elsholtz–Tao Thm 1.1 and PNT for sharpness. Independent of CHARGE, ineffective, no priority claim. §§4 and 5 are companion tests; neither alone gives the other. The mixed and full versions below go further.

Result (§6): Off E exceptions, one may prescribe both the valuations of §4 and the stripped unit parts to `t_l` digits at each marked prime l, through total height `(log H)^α` with factor `l^{max(1,e_l+2t_l)}` for maximum valuation `e_l`. Only the normalized local equation is needed in addition to the valuation rule. This includes §4 at depth zero and §5 at valuation zero.

Label (§6): PROVED rel. BV, BT, Mertens, divisor bound and §§2–3 moment/transfer; sharpness by Elsholtz–Tao Thm 1.1 (prime average), Markov and PNT via §5. Ineffective; no CHARGE or SCARCITY input.

Result (§7): **All locally liftable triples modulo all `M≤(log H)^{α/2}` coprime to p**, including nonunits and zero coordinates, occur in sorted Type II solutions off E exceptions. Least missed modulus `(log p)^{3/2+o(1)}` in prime probability, unchanged allowing both types.

Label (§7): PROVED rel. §6's multiple-choice version for supply (BV, BT, Mertens, divisor bound, §§2–3 moment/transfer) and §5 for sharpness (Elsholtz–Tao Thm 1.1, Markov and PNT). Ineffective; no CHARGE or SCARCITY input.

Review: Cross-lab Opus (ACCEPT-WITH-FIXES at the listed pins; later wording, compact-state correction and other deltas not thereby audited). No numerical test of asymptotic ranges or independent verification of external inputs or priority.

* §§1–3 at `a25cbebb2`: [A](../../data/z129/xreview/REVIEW_RELAY_OPUS.md) `402ada67c` checked by hand including the weighted BV and V⁴ estimates, moment transfer and adaptive continuation; [B](../../data/z129/xreview/REVIEW_RELAY_OPUSB.md) `451326651` checked arithmetic, local factors, moment exponents, transfer and continuation, reading the BV error argument at exponent level. Both rederived CHARGE §3 at `8c30c331b`. Toy checks: A 300 table instances including 75 in the nontrivial lock regime and three chains; B 4,175 arrows, 70 lock checks, five compact states. B identified the incorrect earlier compactness disclaimer. These pins predate §§4–7.
* §4 at `f684a1d91`: [C](../../data/z129/xreview/REVIEW_RELAY_OPUSC.md) `c258fb857`, [D](../../data/z129/xreview/REVIEW_RELAY_OPUSD.md) `88d94a4a3`, [E](../../data/z129/xreview/REVIEW_RELAY_OPUSE.md) `1e96bb712` checked valuation arithmetic, local counts, sorting, disjointness and sharpness by hand. D rechecked §§2–3 as used here, including weighted BV, four-s moment and transfer; C and E spot-checked that machinery. C checked ET Thm 1.1 against the PDF, D and E used quoted inputs. None reaudited SCARCITY's second-moment input, the graph lock or adaptive continuation. Toy checks: C 37,260 local configurations and 398/400 bounded constructions (two search misses); D 497 triples and 195 constructions; E admissibility at 428 primes through 3,000, plus bounded searches near 10⁵. No numerical onset: C saw `F₂=3–6` at six primes in `(10⁵,2·10⁵]`, not an asymptotic test. These pins predate §§5–7.
* §5 at `adb193adb`: [F](../../data/z129/xreview/REVIEW_RELAY_OPUSF.md) `34d142977` and [G](../../data/z129/xreview/REVIEW_RELAY_OPUSG.md) `924ae4811` checked the unit construction, singular lifts, conditional mean, disjointness, period, order and sharpness by hand. F checked the §§2–3 interface changes, G spot-checked the analytic error and exponent bookkeeping; neither reaudited the whole core or §4 beyond the interface. Toy checks: F 19 general and 186 singular hits (five order failures **outside** the size regime); G 3,246 CRT instances including 2,686 singular. Neither reviewed §§6–7.

* §§6–7 at `397dfcfb6`: [H](../../data/z129/xreview/REVIEW_RELAY_OPUSH.md) `b5afe5374`, [I](../../data/z129/xreview/REVIEW_RELAY_OPUSI.md) `8a8bf8368`, [J](../../data/z129/xreview/REVIEW_RELAY_OPUSJ.md) `e19a0ac39`, [K](../../data/z129/xreview/REVIEW_RELAY_OPUSK.md) `1b0d5a295` checked the local algebra, singular lifts, mass and disjointness across alternatives, liftability criterion, extension cost and sharpness. I and K also checked §§4–5; H and J used the relevant interfaces. I checked §§2–3 as used, H the exponent bookkeeping, J spot-checked that engine and K checked its ranges and multiplicities; J confirmed ET's statement against the local text. No re-audit of CHARGE, adaptive continuation or SCARCITY. Earlier B fixes requested again by I and K were applied at `d6e13cdad`.
* Toy coverage at that pin: H 2,865 consistency and 3,025 sufficiency trials (latter without squarefreeness), 12,960 constructive local lifts and 8,148 non-all-zero K counts; I reports 3,000 single-prime trials including forced singular cases (its first-run subtotals account for 1,418 of 1,500), 108 lift-set comparisons and K checks; J 56,007 general and 60,000 B-owner trials, 28 lift-set comparisons and 6,925 K checks; K 6,422 mixed and 1,147 unit trials and 114 mixed / 18 residue-set comparisons. Details and limits in the reports, not tests of the asymptotics.

Triage: RECORD (§§4–7 combined, merge into §1D local statistics); NULL for STATUS (graph alone).

STATUS delta: proposed §1D, `notes/z129/RELAY.md` §§4–7. PROVED rel. §0 inputs incl. BV, BT, Mertens and ET, plus SCARCITY for §4 sharpness; Opus-reviewed, ineffective. In probability over primes in `(X,2X]`, sorted slots, unchanged requiring Type II:
* The least modulus coprime to p missing a triple lifted from nonzero integral l-adic solutions at every prime l of the modulus is `(log p)^{3/2+o(1)}`, also for units alone.
* The least missed exact valuation height away from p is `(log p)^{3+o(1)}` (multiply marked primes to `max(1,column maximum)`; maximum attained at least twice, exactly twice at 2). The mixed rule §6 yields both supplies through `(log H)^{α/2}` and `(log H)^α` respectively off E exceptions per H consecutive integers, not pointwise; upper sides only off `o(π(X))` exceptions on dyads.

|Screen|Where|
|---|---|
|F1 odd squares|At the private prime r, `p≡−4Gd²h² (r)`; globally `m≡−1 (4G)` and `(−p/m)=1` in Jacobi notation by the square congruence and reciprocity. Impossible at a unit square.|
|F2 numerator eight|The coefficient 4 is square; the construction enforces no extra even divisor. No assertion at 131 or 241.|
|F3 composites|Counted over integers but asserted only at primes. No Type II conclusion at 4545.|
|F4 restricted|G, the extra gcd factor a and the third parameter j can all vary, with no ★, López, `II₁` or other fixed-family assertion at 409, 2521 or 3361.|

**Comparison.** For ES existence alone, throughout the note E is weaker than the known `O(H exp(−c(log H)^{3/4}))` interval bound ([internal m/n note](../../paper/es-mn-short-note.tex), [STATUS §1A](../../STATUS.md) for prior results). Here s supplies a third harmonic variable beside a and G, versus the two logarithms and exponent `(2−α)/3−η` for the different Type I gcd problem of LIULIFT §6. CHARGE §§2,4 are pointwise, GRH-relative, jointly chosen pairs; this graph is unconditional, online, and only almost everywhere.

**Screen.** F1–F4 include §§4–7: use the `h=1` identity with numerator 4 and variable parameters at all odd primes, with Type II required only for supply. This uses growing periods and actual divisibility. It solves the tied test for the last arrow only off the exceptional set. Sampling p in an interval (not averaging labels at the given p) is essential. There is no near-square guarantee, no reflection or inference from a generated subgroup. No power-count of solutions.

## 1. Statement and arithmetic

Take §0's α,η. Put `U=log H`, `Y=U^α`, `L=U^((1+α)/4)`, `Z=exp L`. Discard `p≤Z^100` as well, at negligible cost. In §§1–3 take `p≡1 (4)` prime. At a direct level `k≡3 (4)`, `0<k<p`, put `x=(p+k)/4`. We compare all positive lifts

    G|x,   k|T+4Gu²,   T=p (II) or 1 (I),   d=(u,x/G),   credit=Gd,   debt=u/d.

The **direct debt graph** at p has positive integer vertices. An arrow `D→h` means that at some direct level k the least debt over both types, all lifts and **all credits** is h, and some minimizing lift there has `D|d`. Only that exhibited minimizer need carry D. At every nonexceptional prime as above, **simultaneously** for every `1≤D,h≤Y` there is such an arrow with the following Type II data:

    d=D a,   u=d h,   G squarefree,   m=s r=4Gd j−1,   p≡−4Gd² h² mod m,
    k=(p+4Gd² h²)/m,   x=Gd C,   C=(p j+d h²)/m,   (h,G a C)=1,         (1)
    Z^.01≤a,G≤Z^.02,   s≤Z^.002,   Z<r≤Z² prime,   (G,a)=1.

For continuation take the **enlarged table** of §3: (1) with a,G,s pairwise coprime and each coprime to `2D·rad(h)`, i.e. successful indices from §2 with `M=1`. From **each** such arrow one can take any next request `h→h′`, `1≤h′≤Y`, on the enlarged table, with different private primes `r′≠r` between consecutive arrows only and with previous credit **released** in the sense

    (Gd,x′/h)=1.                                                       (2R)

In particular the gcd of the old spent credit with the next direct denominator is precisely `(Gd,h)`; an overlapping factor may be required back as debt. The **whole** previous debt divides `d′=h a′`, not just the portion on some preselected small primes. The first arrow can be taken from any supplied state of exact debt D; no coprimality with that external donor's credit is needed or guaranteed. One may also preassign a single forbidden integer `M≤Z^.05` in advance of the interval experiment, requiring `(M,x/D)=1` on that first arrow. Exceptions can depend on this M; the continuation claim (2R) is simultaneous without preassignment. All these assertions have the §0 exception bound.

Indeed `k≡3 (4)` lies strictly between 0 and p, and `4Gd j=m+1` gives the displayed formula for x, hence C is integral by `(m,4Gd)=1`. Then `d=(u,x/G)` literally and

    4/p = 1/x + 1/(pGd j) + h²/(p G C j).

The last numerator is reduced since `m C=p j+d h²` and `(m,h)=(h,C)=1` give `(h,j)=1`. At `h=1` this is the classical Type II identity; the slots x and `pGd j` share the divisor `D a G`.

**Unrestricted minimum.** In CHARGE §3 substitute `t=m`, `g=G`, `U_CHARGE=u=dh`, `D_CHARGE=d`, `W_CHARGE=h`. Its proof uses only primality, odd `0<k<p` with `(x,k)=1`, and the stated factor, size and `h>1` hypotheses, not the extra Mordell-class restriction. Here `R=Gu²≤Z^.06 Y⁴≤Z^.07`, `x/k≤(m+1)/4≤Z^2.002`, so for large H

    max{1+16(x/k)²h²+4R, 64(x/k)²R²h⁴+4R²h²} ≤ Z^6.2 < p/Z^2.002 ≤ k.

Thus CHARGE §3 (2) applies at `h>1`, giving exact minimum h and no ES completion at this x; minimality at 1 is automatic. We may prescribe arbitrary in-range itineraries, not just decreasing ones. Strictly decreasing minima cannot repeat k: for instance request `⌊Y⌋,⌊Y⌋−1,…,1` as successive minima. The old price `Gdh` is **not** carried cumulatively. The debt is prescribed, not a scale ratio between the levels.

**Compactness correction (review B).** Contrary to the earlier scope sentence, the exhibited lifts do give compact Type II states in the format of [REMDESC §1](../z116/REMDESC.md) (that note takes `p≡1 (8)`). Indeed `kj=C+dh²`, so the [SWAP §1](../z128/SWAP.md) floor is `j₀=⌊(x/G+u²)/(ku)⌋=⌊j/h⌋`. Set `v=j₀ k−u`, `e=(x/G−uv)/k=d(j−h j₀)`. Then `0≤e<u<v` since `j≥Z/(4Gd)≫h` and `k>2u`, and `4G(uv+ke)=p+k`. This does not start from the canonical REMDESC minimizers, preserve a common label, or force a decrease of e. Symbols are local: §2's W is a radical, its N a sieve modulus; §3 uses N for a count.

## 2. A lower bound uniform in the small digits

Use a current request D,h and forbid `M≤Z^.05` (`M=1` allowed); let `W=rad(Mh)`. Sample p first as a system of integer CRT digits, with all prime powers needed below at primes ≤Z exposed. For the lower bound assume these digits are units. The estimates are uniform in these digits; the upper bound needs no such assumption. Use a,G,s in (1), each coprime to `2D W`, pairwise coprime, G squarefree, s positive. Impose

    p≡−4Gd² h² mod s,   s r≡−1 mod 4Gd,   (p j+d h²,W)=1.            (3)

These tests don't use p mod r. They imply all the secondary requirements in (1) and `(x/D,M)=1` once the private event `p≡−4Gd²h² mod r` holds. The total conditional mean Λ sums `1/r` over the indices satisfying (3). We may exclude one prescribed private r throughout. For an absolute `K₀`,

    L³/(D (log L)^K₀) ≪ Λ ≪ L³ (log L)^K₀/D.                          (4)

For fixed s,a coprime to the required factors, the first test puts G in one unit class mod s (or is impossible in the upper bound). In its range the unrestricted harmonic sum is `≪L/s` by progression counting. **With** the restrictions on G it is `≫ L/(s log L)`: writing `N=2D W a`, retain squarefree G prime to N. On each dyad of size V, sieve by inclusion–exclusion over divisors of N and impose squarefreeness by Möbius inversion on `b²|G` with `(b,Ns)=1`. The main term is `≫ V φ(N)/(sN)`, with absolute error `O(√V τ(N))` including the tail. Here `s≤Z^.002`, `V≥Z^.01`, `N≤Z^.08`, so this suffices by Mertens and the divisor bound. The a harmonic sum with its coprimalities is `≫L/log L` by the same elementary count, and likewise for s (use just `Z^.001<s≤Z^.002`). Upper bounds `O(L)` suffice for the last two. This explains the three logarithms.

At fixed s,a,G discard the final coprimality in (3) for the upper bound. BT and partial summation over r give `≪1/φ(4Gd)≪(log L)/(Gd)`, proving the upper half of (4). For the lower bound the second test fixes a unit class modulo `b₀=4Gd`. At a prime `l|W`, if `l|b₀` then one of l lifts of this class modulo `b₀l` is forbidden by the last test: j varies with invertible slope s on these lifts. Otherwise `l≥3` and at most one unit class modulo l is forbidden. Thus the reciprocal prime main term after inclusion–exclusion is

    (log 2)/φ(b₀) · ∏_{l|W}(1−δ_l),   δ_l=1/l at l|b₀,   δ_l≤1/(l−1) otherwise.

The product is `≫(log L)^{−2}` by Mertens, splitting prime factors at L (there are `O(L)` with multiplicity). Combining with the previous harmonic lower bounds proves the desired scale for the main term.

Here are details on uniformity of the error. Moduli `q=b₀ c, c|W` are `≤Z^.11`; for fixed s each q has multiplicity at most `τ(q)^2`, since `q/(4D)=G a c`. There is at most one class per intersection. For reciprocal primes on `(Z,Z²]` the maximal unit-class error E(q) from `log 2/φ(q)` has `Σ_{q≤Z^.11} E(q)≪_A L^{−A}` for every fixed A by maximal-endpoint BV, dyadic decomposition and partial summation. Also `E(q)≪1/φ(q)` by BT. To absorb the sum over s, let V(G,a) count all eligible s passing the first test. If T(q) is the total multiplicity at q, Cauchy gives

    T(q)² ≤ τ(q)² Σ_{G a c=q/(4D), c|W} V(G,a)²

with the original G,a ranges. Thus `Σ T(q)²/φ(q)≪ L^{O(1)}`: replace `1/φ(q)` by `O((log L)/q)`, open the sum, and apply Cauchy to separate the divisor weights from `V⁴` with measure `1/(G a c)`. The divisor moments are logarithmic by Euler products and submultiplicativity (`D≤Y≤L^3` for large H). For the V moment fix a and expand over four s's. Each tuple leaves at most one class for G modulo their lcm `l≤Z^.008` by the first test, so costs `O(L/l)` in harmonic mass. There are at most `τ(l)^4` tuples per l, giving another log power. This works even for arbitrarily large p. Hence `Σ T(q) E(q)≪_A L^{−A}` by Cauchy and BV. Deleting any one private prime costs `O(Z^{.042}/Z)` by the trivial index bound. This proves (4).

## 3. Simultaneous online transitions

At each private r the possible successful indices for one request are disjoint. Indeed the residue `−4Gd²h²` determines that positive magnitude by size, hence G by squarefreeness and a by d. Now s is fixed modulo `4Gd` and smaller than it. Thus conditionally on the small digits the number N of successful indices is a sum of independent Bernoulli variables of total mean Λ. With `J=J_mom=⌊U^((3−α)/4−η)⌋` in this section only, its centered moment of order `2J` is at most

    [C₀ (J Λ_max+J²)]^J,

where `Λ_max` is the upper bound in (4). This follows by integrating the two-sided tail `2 exp(−c min(t²/Λ_max,t))` from the centered exponential moment at argument `|v|≤1`, bounded by `exp(C v² Λ_max)`. Write b for the lower bound in (4). Then `J Λ_max/b²+J²/b²=o(1)` uniformly by the power slack η. Markov at b therefore costs at most `exp(−3J)` for large H.

This controls failure `N=0` at prime inputs even though Λ may vary with all the small digits: the centered variable uses **the actual function Λ**. Each centered factor is a sum over `Z^{O(1)}` indices of bounded functions of period dividing `sWr` (j is fixed per index). Transfer the expanded moment to the uniform integer interval of length H. Each product costs at most twice its period divided by H in expectation error, hence total error `Z^{O(J)}/H=H^{−1+o(1)}`. This proves the claimed exception bound for the first requests, taking the union over D,h. The CRT model uses a common multiple of the indicated periods, with uniform digits, not prime sampling.

For adaptive continuation consider **each** potential old index i on any one of these tables, including the tables with a previous M. Keep its event `A_i` with (3)'s last test weakened to W=rad(h) and with no exclusion of any r; the remaining eligibility conditions may also drop the old M. This enlarged list has polynomial-in-Z size even over all first requests. Its total probability for each request is bounded by the upper half of (4). For its successor take `M=Gd≤Z^.05` from i, exclude its private r, and request `h→h′`. Multiply the successor's centered moment by `1[A_i]`. Conditional independence of the successor private events from `A_i` after exposing the small digits bounds the model moment by the preceding bound **times** `Pr(A_i)`. The same interval transfer costs `H^{−1+o(1)}` even summed over all i and h′, since each event contributes just one more polynomial-size period and `log Z=o(log H)`. Markov and summation now lose only a power of U on the model term. Enlarging constants absorbs this into the §0 exception bound. Every actual successor belongs to the enlarged list for the following step. No predetermined path length or union over itineraries is needed. ∎

**Limit.** The private digit at r is an actual congruence of p, not forced by its sign. This proof shows existence of the individual arrows by averaging over inputs; deleting the rest of the graph does not spoil a last arrow to 1. It is not a reduction of pointwise ES to an easier average.

## 4. Every local allocation at once: the first missed height

Here the input can be **any odd prime**: the §2 mean and §3 first-request transfer use no restriction `p≡1 (4)`, and we do not use the graph. Let `S` be a finite set of primes other than p. At each `l∈S` prescribe the three nonnegative valuations of the three denominators of an ES solution. Label the denominators in nondecreasing order. The prescription is called admissible if at each l the largest exponent `e_l` occurs at least twice, **exactly** twice if `l=2`. This is necessary: multiply by `l^{e_l}` and reduce at l, observing that the left side vanishes when `e_l>0` and also at 2 when `e_l=0`. Define

    height = ∏_{l∈S} l^{max(1,e_l)}.

In particular absence at a marked odd prime costs that prime. Let F(p) be the least height of an admissible prescription not met by any ES solution, and F₂(p) the version requiring Type II. The empty prescription has height 1, so `F(p)=1` iff ES fails at p, and `F₂(p)=1` iff Type II fails. The solution set is finite (bound the successive smallest denominators by the remaining term count divided by the positive remainder). Hence `(1,1,0)` at a prime above p and all the denominators is missed, so the minima exist.

**Theorem.** Fix `0<α<3`, `0<η<(3−α)/4`. In any H consecutive positive integers `F₂(p)>(log H)^α` except at `O_{α,η}(H exp(−(log H)^((3−α)/4−η)))` odd primes. This ineffective count includes both the discarded `p≤Z^100` and the union of failures over all `U^{O(1)}` prescriptions of height through `U^α`. In probability over primes in `(X,2X]` as X grows,

    log F₂(p)/log log p → 3,         log F(p)/log log p → 3.

These are local columns of **one triple at a time**: the triple may change with the whole prescription. Mere divisibility of a common factor follows for example from the uniform `4A/p` exception theorem in `paper/es-mn-short-note.tex`; it need not give the requested exact exponents or different pairs at different primes. [z120 ARTIN §7](../z120/ARTIN.md) maximizes repeated-prime statistics in a single least denominator, and (16) there also gives a sharp upper test via one prescribed divisor. We give the upper argument below to avoid relying on that sharper transfer. The density upper test is not a pointwise upper bound on F. Throughout §§4–7 we vary the input prime and only prescribe places away from p. This is **not** strong approximation at a fixed input or a result about places dividing that input; compare the fixed-n Brauer–Manin setting of Bright–Loughran (arXiv:1908.02526).

**Proof of supply.** From here on J is an arithmetic factor; write `J_mom` for the moment parameter of §3. Encode the columns by A,D,B,J: the minimum exponent at l goes into A and the remaining difference, if any, into D for slots 12, B for 13, J for 23. Thus D,B,J are pairwise coprime; A can overlap them; `A D B J≤Y`. Let `P=∏_{l∈S}l≤Y`. Repeat the terminal case h=1 of (1), replacing G by `A g` with g squarefree in the original range for G. The identity does not require G itself to be squarefree. The denominators are

    x=Gd C,      y=p Gd j,      z=p G C j,      d=D a,      m=sr=4Gd j−1,
    C=(p j+d)/m,       p≡−4Gd² mod m.                                  (5)

Indeed `k=(p+4Gd²)/m≡−p mod 4` here (this is 3 mod 4 only for `p≡1 mod 4`); `x=(p+k)/4<p` is strictly least. Moreover `C=x/(Gd)>d` as `p>Z^100`, hence `y<z`. No restriction `k≡3 mod 4` enters the identity. Take a,g,s pairwise coprime and each coprime to `6P`, s in the same range as before. Require

    J|j,   B|C,   (j/J,P)=(C/B,P)=1.                                  (6)

Since `g,a,s` are prime to P and `r>Z`, m is a unit on S. At each marked l, writing `(λ,δ,β,ι)` for the valuations of `(A,D,B,J)`, (5)–(6) give the sorted-slot column `(λ+δ+β, λ+δ+ι, λ+β+ι)` exactly; `x<y<z` fixes the slots. These are **separate** terminal tables, not a simultaneous requirement of (2R) with arbitrary columns.

Use the first two small tests in (3) and replace its last test by (6), reading the C test on `p j+d` since m is a unit at P. As before we work conditionally on the small digits. We claim the same mean bounds (4), now with denominator `A D B J` instead of D, for a suitable absolute logarithmic loss. The upper bound holds even at nonunit digits if the tests require p a unit modulo P; impose this explicitly. That extra condition is automatic on the intended primes.

Here are the local counts. At fixed s,a the first test determines a unit class for g modulo s for unit digits. In addition:

* For `l|B` require `p+4Gd²≠0 mod l`. Automatic at `l|2A`; otherwise this omits one unit g-class at an odd prime.
* If `3∈S` and `3∤A D B J`, require `p+4Gd²≡0 mod 3`, one unit g-class. This case is disjoint from the previous one.

These restrictions cost at most powers of `log L` in the g harmonic lower bound: their surviving fraction among units is at least `1/2` times the product of `1−1/(l−1)` over odd primes dividing P. Split the §2 squarefree count into the permitted classes at the additional primes, of product at most `P≤L³`. The progression main term thereby acquires just that fraction (remove the corresponding coprimality factors from N in §2 when fixing unit classes), and the elementary error is still negligible. The harmonic arguments in a,s are unchanged.

Set `b₀=4Gd`. With `sr≡−1 mod b₀`, at powers of a marked prime l, j ranges uniformly over all classes if `l|b₀`, and otherwise over the classes with `b₀ j−1` a unit. More precisely among the unit lifts of r to modulus `b₀ l^v`, each such residue of j modulo `l^v` occurs once, since increasing r by `b₀` increases j by s. In the following, impose (6) at l:

* For excess exponent `b>0`, if `l^b∥J`, take `v=b+1` and require valuation b of j. Then `p j+d` is a unit since `(D,J)=(a,P)=1`. If `l^b∥B`, take the same v and prescribe valuation b of `p j+d`; then j is a unit. The nonvanishing requirement on g ensures `b₀ j−1` is a unit here. In either case the fraction is between `(1−1/l)/l^b` and `1/l^b`.
* Otherwise use `v=1` and require both j and `p j+d` units. For `l≥5` this keeps at least `1−3/l` of all classes, hence at least that fraction of available classes (at least `(l−3)/(l−1)` when `l∤b₀`). At 3, if `3|b₀` at most two of three classes are forbidden. If not, the imposed g digit makes `−d/p` coincide with the already excluded `1/b₀`, leaving the unique class `−1/b₀` among the two available classes. At 2 the equal-valuation column is inadmissible; here `2∤BJ` forces `2|D`, and odd j works.

Thus among the lifts to `q=b₀ B J P` the fraction lies between `1/(BJ (log L)^{O(1)})` and `1/(BJ)`. The lower-bound main term follows as in §2. For the upper bound apply BT to these same allowed unit classes (the restriction on g at 3 may simply be dropped for an upper bound). All errors are as in §2: `q≤Z^.11`, each base class has at most `B J P≤L^6` lifts to count, and at fixed q the product `g a=q/(4A D B J P)` is determined. The four-s moment works verbatim since s is coprime to `A D a`. Arbitrary log savings in BV absorb these polynomial-in-L costs. This proves the claimed mean bounds.

At each private r the successful indices are disjoint as before: dividing the recovered magnitude by `4A D²` gives `g a²` with squarefree part g (product of primes to odd exponents). The small test has period dividing `s B J P` in p. Section 3's centered moment of order `2J_mom` and transfer therefore apply with `A D B J≤Y`. There are only polynomially many prescriptions in U (use A,D,B,J and P). Taking their union proves supply.

**Sharpness.** On `X<p≤2X`, write `V=log X` and fix `ε>0`. Each prime has at most `V^{3+ε/4}` solutions outside `O(π(X)V^{−ε/4} log V)` exceptions by Elsholtz–Tao Thm 1.1, Markov and PNT. Moreover outside a further `O_A(X/V^A)` primes for any fixed `A>1`, every least denominator of every solution has `O_A(log V)` distinct prime factors by SCARCITY §2: the least x is at most `3p/4`, hence prime to p, and `2^{ω(x)}≤τ(x)`. There are `≫_ε V^{3+ε/2}/log V` primes `l∈(V^{3+ε/2},2V^{3+ε/2}]`. Thus at least one of the single columns `(1,1,0)` at such primes cannot be met, even allowing both types. Consequently `F(p)≤V^{3+ε}` almost everywhere. Combine `F₂≤F` with the interval supply for α arbitrarily close to 3, using PNT. ∎

## 5. All unit triples, even with nonunit auxiliary level m modulo M

For odd primes p and `(M,p)=1`, call `X₀,Y₀,Z₀∈(ℤ/M)^×` admissible if

    1/X₀+1/Y₀+1/Z₀=4/p mod M.

There are no such triples at even M. Define the least missed modulus here as the first M with some such triple unattained by the three denominators in **sorted order**. This may refer to all solutions or just Type II. This section alone only prescribes units: no prime of M occurs in any denominator. It gives no Type I-only or pointwise assertion, and does not by itself mix §4's other valuation columns with these residues (see §6). The auxiliary level m below can nevertheless be a nonunit: `4Y₀≡p` at some prime dividing M, which forces `Z₀≡−X₀` there.

**Theorem.** In any H consecutive positive integers, off the §0 exception bound for primes, every admissible triple at every `1<M≤U^{α/2}` is attained by Type II. For either version the least missed modulus is `(log p)^{3/2+o(1)}` in prime probability. The omission of M=1 in the supply is harmless by §4.

**Proof.** Fix an odd M and three unit residues, and use (5) with `d=a` and G itself squarefree. Before sampling p list indices `(n,w,a,s₀,G,r)` with `n|M`, `w mod nM` satisfying `(w,nM)=n`, and a,G,s₀,r in the §2 ranges, a,G,s₀ pairwise coprime and prime to `2M`. Set `s=n s₀`. As small tests impose that p is a unit modulo M, the request is admissible and

    m₀=4Y₀/p−1 mod M,    n=gcd(m₀,M),    w≡m₀ mod M;    put k₀=4X₀−p.

For this n there are between `φ(n)` and n such w-classes: locally at `l^e∥M`, if `l^v∥n`, v<e, every lift works; if v=e then precisely a fraction `1−1/l` work. Require

    p+4Gd²≡w k₀ mod nM,         p+4Gd²≡0 mod s₀,
    s₀ r≡w/n mod M,              sr≡−1 mod 4Gd.                      (7)

These too are small tests (as functions of p), followed by the usual private event `p+4Gd²≡0 mod r`. Changing the representative of `X₀` leaves `w k₀ mod nM` unchanged since `n|w`. When successful, the level `m=s r` satisfies `m≡w mod nM`. Since n divides `p+4Gd²` and is coprime to `s₀r`, the level k is integral. With this m the first test of (7) is equivalent to `k≡k₀ mod M`: divide by n and use `(m/n,M)=1`. Thus `x≡X₀`; also `y=p(m+1)/4≡Y₀`. Finally `z(4xy−p(x+y))=pxy` and `4X₀Y₀−p(X₀+Y₀)=pX₀Y₀/Z₀` is a unit modulo M, so `z≡Z₀`. The size and order checks are as in §4.

For fixed a,s₀,w and unit digits the G-class in (7) modulo `s₀ nM` is a unit class: locally modulo M one has `m₀ k₀=p+4X₀Y₀/Z₀`, so `G≡X₀Y₀/(Z₀ d²)`. For arbitrary small digits there is at most one eligible class. The conditional reciprocal intensity is bounded above and below, up to powers of `log L`, by

    n · (L/(nM)) · L · L · 1/M = L³/M².

Indeed the harmonic G count of §2 now costs `1/(nM s₀)`; the last factor `1/M` comes from one unit class for r modulo `4Gd M` rather than `4Gd`. This is a joint count: the singular part n enters s but we do **not** pay twice for the same n digits. The BV error proof in §2 works with `q=4Gd M` and the four-s moment on `s₀`, ignoring the nM condition for the error. The extra multiplicity is at most n for the eligible divisor, at worst `M τ(M)=L^{O(1)}` even summing over divisors, absorbed by BV's arbitrary `L^{−A}` savings. The exponents in all the elementary length bounds are unchanged up to `o(1)` since `M²≤Y≤L³`. BT gives the uniform upper estimate, the lower one is for unit digits with the requested admissibility.

At fixed private r, a success determines G and d as in §3, then s from `sr≡−1 mod 4Gd` and `s<4Gd`, then `n=(s,M)`, `s₀=s/n` and `w=m mod nM`. Thus successes at the same r are disjoint. The small test is periodic in p of period dividing `s₀ M²`. Hence §3 applies with `D` in the mean replaced by `M²≤Y`. Union over at most polynomially many requests in U proves the claim.

For sharpness on a dyad use §4's solution-count bound from Elsholtz–Tao and a prime `l≍(log X)^{3/2+ε}`. At least `(l−1)(l−2)` admissible triples exist, since the first two residues determine the third unless its reciprocal would be zero. Every sorted solution contributes at most one. This proves sharpness and also shows that the least missed modulus exists at fixed p by taking l sufficiently large. ∎

## 6. Mixed local data: exact valuations and unit parts

**Notation in §§6–7.** Use §4's S, ownership factors `A,D,B,J`, product P of the marked primes and sorted denominators `x,y,z` from (5). `J_mom` denotes the moment index. `C=(pj+d)/m` is the cofactor. Here T is the depth modulus, not §1's type or §2's multiplicity `T(q)`; `X,Y₁,Z₁` are unit coordinates, not dyad or size bounds. In §7 M is the target modulus, not §2's forbidden product. At each `l∈S` take a depth `t_l≥0` (possibly different at different primes). In addition to the exact valuations, prescribe the three unit parts after removing these powers of l, modulo `l^{t_l}`. Equivalently, writing `T=∏ l^{t_l}`, prescribe the unit residues

    X=x/(A D B),     Y₁=y/(p A D J),     Z₁=z/(p A B J)  mod T.

Indeed the extra factors removed are known units at the relevant prime. Besides the valuation rule in §4 require

    4 A D B J = p J/X + B/Y₁ + D/Z₁    mod T.                         (8)

**Local criterion.** The §4 valuation rule together with (8) is necessary and sufficient for nonzero integral l-adic lifts at every marked prime. Necessity follows by multiplying the equation by `p A D B J`. At positive depth, choose a slot of maximum valuation: the coefficient of its unit reciprocal in (8) is a unit. Extend the other two unit parts arbitrarily, then solve for this slot; (8) ensures the solution has the prescribed unit residue. At depth zero with two strict top entries, the third term and left side vanish modulo l, so any other top unit works. With three equal entries l is odd: choose the first two inverse terms to sum to a residue different from the left side (use 1 and 1 if it vanishes, 1 and −1 otherwise), then solve for the third.

**Theorem.** In any H consecutive positive integers, for all odd primes outside an exceptional set obeying the bound in §4, every prescription satisfying the §4 valuation rule at each marked prime and (8) modulo T at the given p, of mixed height

    ∏ l^{max(1,e_l+2t_l)} ≤ U^α,

is realized by Type II. The least mixed height of a locally admissible prescription missed by sorted solutions is `(log p)^{3+o(1)}` in prime probability, for Type II or both types: the upper side follows from the unit misses at prime moduli l in §5, of mixed height `l²`. A unit specification is vacuous at depth 0.

**A version for several allowed extensions.** The proof also applies for any fixed `C₁>0` to a list of `≤U^{C₁}` requests with `P,A D B J,T≤U^{C₁}` separately. For each request allow a list of K distinct solutions of (8), rather than one, with `1≤K≤U^{C₁}` fixed in advance for that request and

    A D B J T² / K ≤ U^α.                                              (9)

The K choices and the active/inactive flag may be fixed functions of p modulo T; take the request inactive wherever K choices are unavailable. The supply is one triple in the list per active request. The list of requests is fixed before sampling p; no simultaneous guarantee over all functions is intended. Constants can now depend on `C₁`. To deduce the theorem take `K=1`: the height bound implies (9) since `A D B J=∏l^{e_l}`. Charging absence at a prime with `e_l=t_l=0` is a height convention; the proof just needs P and the list size polynomially bounded in U, as they are here by counting `P,A,D,B,J,T` and three unit parts. Any change of normalization by p depends only on p modulo T. For the proof it suffices to treat the mean **per** unit triple, then prove disjointness at a given r even across these K alternatives.

### 6.1 Local choices at positive depth

Use (5) with `G=A g`, `d=D a`, `s=n s₀`. For each request list the indices **before sampling p**:

    (κ, (i_l), (w_l), a, g, s₀, r),     1≤κ≤K,     n=∏_{t_l>0}l^{i_l}.

Use the §4 ranges for a,g,s₀,r (the s range there applies to s₀), with a,g,s₀ pairwise coprime, prime to `6P`, g squarefree. At each prime of positive depth list `0≤i_l≤t_l`; if `i_l>0` also list `w_l mod l^{ord_l(B)+t_l+i_l}` of exact valuation `i_l`. There are polynomially many extra choices in U since `n|T` and the w moduli have product dividing `B T²`. As small tests require p a unit modulo P and the request active; read alternative κ from the fixed function of p modulo T. Test all index-dependent conditions below against that alternative, including the values of `i_l` and the w-lifts. Inactive digits give zero summands. Write locally

    c=C/B,   v=j/J,      g_* = X Y₁/(a² Z₁),    c_* = a Z₁/Y₁,   v_* = a Z₁/X.

Prescribing `g,c,v` to be these units gives exactly X,Y₁,Z₁, since `X=g a c`, `Y₁=g a v`, `Z₁=g c v`. In particular

    m_* = 4A D J Y₁−1 = 4 A g_* d J v_*−1,
    m_* B c_* = p J v_* + d     mod l^t,                              (10)

by (8), where `t=t_l>0`. Write `b=ord_l(B)`, `f=ord_l(J)` and require `i=i_l=min(t,ord_l(m_*))`, defined on the residue class. We always impose

    p+4Gd²≡0 mod s₀,      m=s r≡−1 mod b₀,     b₀=4Gd,

and finally test `p+4Gd²≡0 mod r`. Since `m_*=4A D J Y₁−1`, any `l|n` is prime to `2 A D J`, hence also to `b₀=4A g D a` by `(ga,P)=1`. In particular `(n,b₀)=1` and 2 is always regular. The remaining local prescriptions are as follows.

* **Regular, i=0.** Fix `g≡g_* mod l^t`. If `b=0`, prescribe `j≡J v_* mod l^{f+t}`. Then m is a unit at l, and (10) ensures `C≡B c_* mod l^t`. If `b>0` then `f=0`; prescribe instead

      j≡−(d+B c_*)/(p−4Gd B c_*) mod l^{b+t}.

  The denominator is a unit. By (10) this agrees with `J v_* mod l^t`, and enforces `p j+d≡m B c_* mod l^{b+t}`. Thus the desired units and exact valuations hold also in this case. In either case these prescriptions on j fix one unit lift of r from the base class mod `b₀` to modulus `b₀ l^{b+f+t}`: j varies with slope s, a unit, and m is a unit.
* **Singular, i>0.** Here `l∤2 A D J`, so `f=0`, but b need not vanish. Keep every `w=w_l` modulo `l^{b+t+i}` lifting `m_* mod l^t` with exact valuation i. Even if `i=t`, imposing this exact valuation is sufficient for our lower bound. There are `l^{b+i}` choices if `i<t`, and `(1−1/l)l^{b+i}` if `i=t`. Prescribe

      4 A g d (d−w B c_*) ≡ −(1+w)p   mod l^{b+t+i},
      (s/l^i) r ≡ w/l^i                  mod l^{b+t}.                  (11)

  Both specify one unit class, the first for g, the second for r. The chosen representative for `c_*` is immaterial because `l^{b+i}|wB`. The g-class agrees with `g_* mod l^t` since `d−m_* B c_*≡−pJv_*` by (10), and `4A g_* d J v_*=1+m_*` there. Now `m≡w mod l^{b+t+i}` so j has the required unit digits. The first congruence gives

      p+4Gd² ≡ m (4Gd B c_*−p) mod l^{b+t+i}.

  In particular the missing small divisibility at `l^i∥n` has already been imposed. After the private event, k is integral. Dividing by m locally loses exactly i digits and gives `k≡4Gd B c_*−p mod l^{b+t}`. Since `4Gd` is a unit this recovers `C≡B c_* mod l^{b+t}` as required. Even simultaneous singularity of k causes no problem.

At depth zero keep precisely the §4 local tests at those primes: `s=n s₀` is a unit there and `r>Z`, so m is also a unit. In particular at 3 the special restriction of §4 is only for a depth-zero marked prime; it must **not** additionally be imposed on (10) or (11). The reassembled (5) has the claimed valuations and units. The same size bounds give sorted order, since all fixed powers of U are `Z^{o(1)}`.

### 6.2 Mean and transfer

For one admissible unit triple the conditional mean lies between

    L³/(A D B J T²) · (log L)^{±O(1)},                               (12)

meaning upper and lower bounds with possibly different log losses; only the upper bound is needed away from unit small digits. Here is the full accounting. Let `B_+,J_+` be the parts supported at positive depths, and `B₀,J₀,P₀` the parts of B,J,P at depth zero. For each tuple of w's the g condition over the positive-depth primes is a single unit class modulo

    T n ∏_{i>0}l^b.

It combines freely with the `s₀` test and the depth-zero restrictions. The number of tuples is at most `n ∏_{i>0}l^b` and at least that number times `∏_{l|P}(1−1/l)`, by (11). Thus after summing tuples the g harmonic count changes, up to log powers, from `L/s₀` to `L/(s₀ T)`. This is the same squarefree progression count as in §4 with all added moduli polynomial in U. In particular we did not charge a second factor n: (11) already enforces divisibility by n. The r condition at the positive-depth primes costs `1/(T B_+ J_+)` up to log powers, by a single unit class lift from `b₀` to `b₀ T B_+ J_+`. Section 4 contributes a further fraction between `1/(B₀ J₀ (log L)^{O(1)})` and `1/(B₀ J₀)` among the remaining lifts. Thus the BV and BT modulus is

    q = 4 A g D a T B J P₀.

All extra multiplicities at fixed g,a,s₀ (w tuples and class lifts) cost only a polynomial in U in the BV error. The four-s moment of §2 uses just `s₀|p+4A g D² a²`; `s₀≤Z^.002`, prime to `2 A D a`. At fixed q the product `g a` is fixed. This proves (12) exactly as in §§2,4, including uniformity for polynomial-size auxiliary data.

**Disjointness at a private prime.** Fix the small digits. At r the digit of a success determines `4Gd²<r`, hence the squarefree part g of `Gd²/(AD²)=g a²` and then a. Conversely, for a given pair g,a at most one index at this r can pass the small tests:

1. `sr≡−1 mod 4Gd` and `s<4Gd` determine s, hence `m=sr` and `j=(m+1)/(4Gd)`. Since `s₀` is prime to P, n is the entire part of s on positive-depth primes. This fixes every i and `s₀=s/n`; at a singular prime (11) fixes `w≡m mod l^{b+t+i}`.
2. At every positive-depth prime the small tests alone give an integral local quotient `C=(p j+d)/m`: in the singular case `l^i|p+4Gd²` and `4Gd j≡1 mod l^i` give `l^i|p j+d`. Division by m loses exactly `i≤t` digits, so p modulo `l^{b+2t}` suffices to read C modulo `l^{b+t}`. This determines `c=C/B` modulo `l^t`; `v=j/J` is also known. Therefore `g a c,g a v,g c v` determine the normalized triple **before** enforcing the private event. Since the K alternatives are distinct, this fixes κ.

Thus the successful events at r are disjoint across the whole list for one request. The small test has period dividing `s₀ P B J T²` in p, including the choice function modulo T. Conditional on the small digits the private tests are independent across distinct primes r. At active unit digits use both bounds (12) multiplied by K, and at other digits only the upper bound. By (9), `L³ K/(A D B J T²)≥U^{(3−α)/4}`, so §3's moment and interval transfer apply with the same power slack η; the extra choices and the union of requests cost only powers of U. This proves both versions. ∎

## 7. Full local triples modulo M

A triple modulo `M≥1`, `(M,p)=1`, is **locally liftable** if at each `l^u∥M` it is the reduction modulo `l^u` of some `x,y,z∈ℤ_l∖{0}` with `4/p=1/x+1/y+1/z`. There is no ordering at these local places; the target specifies the residues of the first, second and third sorted slots respectively. The zero residue in a slot does not require the lift itself to be zero. A solution of just the cleared equation modulo M need not qualify: `(0,3,3)` modulo 9 for `p≠3` is impossible by the maximum valuation rule.

**Explicit criterion (proved below).** At `l^u∥M`, any triple with at least two zero residues lifts, and none with just one does. With no zeros take any nonzero integer representatives `ρ₁,ρ₂,ρ₃`; write e for their maximum valuation. Require the §4 maximum rule and

    ord_l(4/p−Σ 1/ρ_i) ≥ u−2e.

This is independent of representatives, since replacing a lift by a congruent one changes its reciprocal by a number of valuation at least `u−2e`.

For Type II or for both types, the least missed modulus is the least positive M prime to p with a locally liftable triple unattained in the specified sorted solutions. Such an M exists: solutions are finite, while the liftable unit triples at prime moduli are unbounded in number by §5 (solve for the third unit over `ℤ_l`).

**Theorem.** For any `0<α<3`, `0<η<(3−α)/4`, in any H consecutive positive integers, apart from

    O_{α,η}(H exp(−(log H)^((3−α)/4−η)))

odd prime inputs, **every** locally liftable triple modulo **every** `M≤(log H)^{α/2}` prime to p occurs in sorted positive Type II solutions. In particular at primes in probability the least missed modulus is `(log p)^{3/2+o(1)}`; the same holds allowing both types. The last statement concerns log exponents, not an asymptotic constant.

**Proof.** For fixed M and three residues choose the columns of §6 as follows at each `l^u∥M`. A nonzero residue forces its valuation below u. A single zero is impossible because the maximum must be repeated. With no zeros take the indicated valuations, of maximum e and minimum γ, requiring the §4 rule. With exactly two zeros assign valuation `e=u` to those two, γ to the remaining slot as indicated. If all three are zero, take all three valuations u at an odd prime; at 2 give the first two valuation `u+1` and the last u. These latter all-zero cases need no digits; their cost `l^e` is at most `l^{2u}` since `u≥1` implies `u+1≤2u`. Write `S` for the primes of M, and form `A,D,B,J,P` as before. The case `M=1` is covered by §4.

In every other case, pick one slot of maximum valuation to solve for. The two slots of maximum valuation require unit precision `t′=u−e`, and the third requires `t=u−γ≥t′`. If all three valuations coincide then `t=t′` and the pairing is arbitrary. Convert the known parts to the normalization of (8), using p modulo `l^t`. In (8) the coefficient of the inverse at either maximum slot is a unit: the coefficient factors are `p J,B,D`, and the nontrivial pair factor, if present, only multiplies the **opposite** slot's reciprocal. Thus:

* When `t′>0` impose (8) modulo `l^{t′}` on the known digits. Since the scaling factor `p A D B J` has valuation e, this is precisely the criterion above: `t′−e=u−2e`. The **other** maximum slot has `l^{t−t′}` extensions to precision t; for each, (8) uniquely gives a unit at the solved slot, reducing to the prescribed value modulo `l^{t′}` by uniqueness there. When `t=t′` all digits are already given and this is just a test.
* When `t′=0<t` there are two zero slots, `e>γ`. The term on the right of (8) at the third slot and the left side are divisible by l. Every choice of the other maximum unit gives a unit at the solved slot. This gives `φ(l^t)` extensions.

Each extension therefore lifts by the §6 local criterion. In particular two zero slots lift for **every** residue of the third slot at every prime, using exact valuation u for the zeros when the third slot is nonzero. All-zero residues lift by the indicated depth-zero choices, with exact valuations `(u+1,u+1,u)` at 2. Allowing zero lifts in the cleared l-adic equation would give the same targets, since a zero lift forces at least two zero slots.

Use §6 with depth t at this prime and the indicated list of extensions. At all-zero primes take `t=0` and one trivial choice. CRT gives K equal to the product of the local choice counts, determined by the prescribed residues and M; deactivate the request if any test fails. The allowed list depends only on p modulo T. For a non-all-zero column the factor in `A D B J T²/K` is at most

    l^{e+2t−(t−t′)} (1−1/l)^{−1} = l^{2u−γ} (1−1/l)^{−1}.

Therefore `A D B J T²/K ≤ M² M/φ(M)`. All the data and the number of requests over all M here are polynomial in U, as required in §6. Apply that result with `α′` slightly larger than α, still below 3, absorbing `M/φ(M)≪log(2U)`; take `η′=η−(α′−α)/4>0` to keep exactly the stated exponent. This proves supply. Unit triples at odd prime moduli are locally liftable by solving for the third unit, so §5 gives the matching upper side for both versions. ∎
