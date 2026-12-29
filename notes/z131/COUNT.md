# COUNT — distinct arrivals from a local-divisor weight

## §0

Result: At each sufficiently large hard prime (`0<η≤.000005`, block widths `≤.00001`), a set of relative size `≤L^−.233` costs `≪L^−.0980` in the `.60` DENSE weight for `B≤L`; for `B≤L^.15` there are at least `X/(B L^.2222)` distinct actual arrivals with `B|b`, `ω_M(b)>.599w` (§1). The three-band arrival notion of §4 gives `X/(B L^.16)` with `ω_M(b)>.575w` in any class mod B, `BZ≤L^.414`, `Z≥1`; this improves the worst-case exponent, not the guarantee near `v=.60` in (3).

Label: PROVED relative to [DENSE](DENSE.md) §§1–3 at `76f61b8d4` (not its later optional calibration) and [FLIP](FLIP.md) §§2.2, 3.1 (uniform F-only variant) at `56f6ae5e3` and their applicable inputs, including Dirichlet GRH (external Lean check reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed; deductions not formalized), GRH prime-character bounds, PNT, Mertens, Stirling, CRT, Bonferroni and Cauchy–Schwarz. Only the FLIP-good corollary additionally uses FLIP §1's weighted rank theorem. These sibling-lane pins had `Review: none`; links resolve upon integration, and later input reviews are internal only. No effective onset: even `⌊.60 h w⌋≥1` needs `w>166666`.

Additional input for §4: [DENSE](DENSE.md) §4 at `c86bc08d7` including its elementary random-translation argument (uniformity clarified in `265005188`, same (4)). In §4 we extend FLIP §3.1 to per-block parameters and both its F-only variant and our §2 to arbitrary classes mod B with `BZ≤L^.414`.

Scope: Strict first drop between selected unrestricted minima. No unweighted exponent `.10`, no favorable bit, no second drop by itself, no minimum over levels or ES conclusion.

Review: Cross-lab Opus, all ACCEPT-WITH-FIXES. [A](../../data/z131/xreview/REVIEW_COUNT_OPUS.md) `c57bca160` and [B](../../data/z131/xreview/REVIEW_COUNT_OPUSB.md) `71c12f81c` checked §§0–3 at `e3bf33684`, including the CRT/profile and deletion arguments, the stated input interfaces and all numerical inequalities (A with exact rational log series and high precision, B with 60-digit decimals). B also checked the structure of FLIP's F-only moment and DENSE's discrepancy and exponent bookkeeping. [C](../../data/z131/xreview/REVIEW_COUNT_OPUSC.md) `ad7cf93f1` checked §4 and its §0 additions at `bf8094408`, including the per-block and progression extensions, DENSE §4 hypotheses and all §4 numerics (floating point, not interval certification); earlier sections only where reused. No full re-audit of the input proofs, locks, GRH or downstream uses. Post-review edits and comments below not separately reviewed.

Triage: NULL (partial descent input).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No split auxiliary t of class 3 mod 4 in DENSE at an odd unit square.|
|F2 numerator eight|The square coefficient 4 and label `4H−1` at launch, no added even-factor constraint or prediction at 131,241.|
|F3 composites|Prime p used in the DENSE sign projections and gcds. No prediction at 4545.|
|F4 restricted|Not an integral triple, much less ★, López or II₁. No restricted prediction at 409,2521,3361.|

All sampling is auxiliary at **fixed p**. The powers in the counts concern partial payments, not solutions. Even near squares a final divisor tied to the level would still be needed.

## 1. Statement

Use [DENSE](DENSE.md) §1 with p prime in the six Mordell classes and

    L=log p,   w=log L,   X=p^.05,   S=1−η,   M=[L²⁰,exp(L^S)],
    0<η≤.000005,    h=S/N≤.00001,    a=.60

for fixed η and fixed integer N. The blocks divide `[0,S]` equally according to `(log log r)/w`. Write `F=b²+4p`. The weight W is the largest count in any `(y,2y]` of squarefree divisors P of F supported on M with exactly `⌊a h w⌋` primes in each block. Let `ω_M` count distinct prime factors in M. Normalize both counts μ and W-sums ν by `X/B` on `X<b<2X, B|b`.

**Small sets.** Uniformly for integers `1≤B≤L` and **any** subset E of these b,

    μ(E) ≤ L^−.233   ⇒   ν(E) ≪ L^−.0980.                           (1)

More generally put `D(v)=1−v+v log v` (zero times log zero is zero). Uniformly for `E⊆{b : ω_M(b)=vw}` in this population and real β (both v and β may depend on p), `μ(E)≤L^−β` implies, with the additive term covering §2's tail and §3's exceptional set,

    ν(E) ≪ L^−1 + L^{.00003 − max{D(v), .421β+.579D(v)}}.           (2)

**Actual arrivals.** For `1≤B≤L^.15` let A be DENSE's arrivals, i.e. b with its two displayed Type II lifts attaining the unrestricted direct minima, of (credit, debt) `(1,H) → (H,b)` with `H>4b`. In particular `m=4H−1=Pq` is in the indicated dyad `32X<m≤64X` and divides F. We have `ν(A)≥L^−.09351`. Even after deleting **any** set of ν-mass `O(L^−.09355)`, there is some single v, depending on p, B and the deletion, for which

    D(v)≤.09355,   .599<v<1.49,
    μ(remaining arrivals of profile v) ≥ L^{−.2222+1.375D(v)}.        (3)

For example if the selected `v≤.61`, the right side is at least `L^−.101`; the availability of such a low v is **not** asserted. One can charge a bad set by (1) **before** choosing the profile, but its count threshold is smaller than the worst-case arrival guarantee by `L^−.0108`. A direct ν-bound needs no such count comparison. In particular, under FLIP §1's further parameter restrictions, its non-good set has ν-mass `≪L^−.13`, leaving `≥X/(B L^.2222)` distinct FLIP-good arrivals even at its `B=lcm(1,…,⌊.05w⌋)²`.

**Calibration.** Summing (2) at `β=0` over the `O(w)` retained v (allowing a bounded split if μ exceeds 1) and including the tail gives `ν(all)≤L^{.00003+o(1)}`. Thus the guaranteed share of the total W-mass is `≥L^{−.09354−o(1)}`, using DENSE's precise exponent, not merely its rounded `.10`. This share is not an unweighted density.

## 2. A joint profile bound

For each block i let `t_i` be its number of prime factors of F divided by `h w`, counting distinct primes. With normalized W-cost `O(L^−1)` we may discard b with

    ω_M(F)+ω_M(b)>100w.

Indeed the hit sets are disjoint at each M-prime r, with probabilities `(1+(−p/r))/r` and `1/r` respectively under uniform residues; r divides neither B nor `4p`. The total union mass is at most `3w+o(w)` by Mertens. Summing unordered choices of `d=⌊100w⌋` hits gives normalized count at most `(3w+o(w))^d/d!` plus power-small error. Every list here uses `O(w)` primes `≤exp(L^S)`, so its product is `p^{o(1)}` and the total number of lists and residues is `p^{o(1)}`. Thus the CRT errors `O(B/X)` per residue are negligible. Also the normalized second moment of W is `≤L^{6+o(1)}` by expanding pairs of profiled divisors and then bounding the main terms by `∏_{r∈M}(1+6/r)` (three membership choices at a used prime). Cauchy–Schwarz proves the deletion claim.

For each retained profile `(v,t)` the normalized count is at most

    L^{−D_S(v)−I(t)+o(1)},   D_S(v)=S−v+v log(v/S),
    I(t)=∑_i h D(t_i).                                               (4)

In fact the hit mass is `S w+o(w)` for b and `h w+o(w)` for F in each block by Mertens and GRH as in DENSE §3. Require the exact hit lists and no unlisted hits. For the latter apply upper Bonferroni through the next even order after `10⁴ w`. In the independent model the first omitted absolute sum is `≤(4w)^j/j!` at that order j, negligible against the no-hit factor `exp(−2S w+o(w))`; removing listed primes costs `o(1)` reciprocal mass. The same list-size estimate as above transfers the truncated bound with summable power-small errors. Sum over ordered lists, dropping disjointness only in the main upper bound, and divide by each list factorial. This gives `(S w+o(w))^{vw}/(vw)!` for b and `(h w+o(w))^{t_i h w}/(t_i h w)!` per F block, times the common no-hit factor. Stirling gives (4), uniformly in retained profiles, including zero counts. There are only `L^{o(1)}` profiles since N is fixed.

## 3. Entropy cost and the transfer

Write

    H_a(z)=z log z−a log a−(z−a)log(z−a),     z≥a.

For `W>0` we have `t_i≥a−1/(hw)`; put `z_i=max(a,t_i)`. By FLIP §3.1 with `ε=.00002`, `A₀=100`, we have outside normalized mass `O(L^−100)`

    W ≤ L^{ε+Δ},     Δ=max_{0≤s≤N} ∑_{i≤s} h [H_a(z_i)−1].           (5)

The exceptional W-cost is negligible by the second moment above. Here **all prefixes**, not just the full interval, enter the maximum.

For `a=.60`,

    H_a(z)−1 ≤ .579 D(z)      (z≥a).                                 (6)

Indeed the difference is strictly concave with derivative `log(z/(z−a))−.579 log z`. The derivative at `1.91434` is positive, at `1.91454` negative, and at `1.91444` of absolute value `<.000004` with function value `<−.000002`. Thus the maximizer lies in `[1.91434,1.91454]`, where the tangent at the middle point adds at most `.000004·.0001` to its value. This constant is tight to about `.0000081`: the best coefficient lies between `.5789918` and `.5789920` (the former fails at the midpoint, the latter gives value `<−.00000003`, the same derivative bracket and midpoint derivative bound). All decimal log bounds in this note can be checked with `log y=2∑_{j≥0} u^{2j+1}/(2j+1)`, `u=(y−1)/(y+1)`, using 40 terms and bounding the tail by `2|u|^81/(81(1−u²))`.

Thus `Δ≤.579 I(t)+o(1)` by nonnegativity and continuity (rounding), regardless of the maximizing prefix. On a given profile use the smaller of `L^−β` and (4) to bound the mass in E, then multiply by (5). The saving before ε and `o(1)` is at least

    max{β, D_S(v)+I(t)}−.579 I(t)
       ≥ max{D_S(v), .421β+.579 D_S(v)}.                            (7)

This follows by using the second entry alone, or the convex combination with weights `.421,.579`. Use `D_S(v)≥D(v)−η` and sum the `L^{o(1)}` profiles to obtain (2). For (1), use `D_S(v)≥0` directly and `.421·.233=.098093`. This is a bound for unrestricted E, not an independence assumption about actual arrivals.

Finally DENSE gives `ν(A)≥L^{−η−S D(.60)+o(1)}≥L^−.09351` since `D(.60)<.093505`. After the allowed deletion and §2's tail deletion, some v retains ν-mass `≥L^{−.09351−o(1)}` by pigeonhole. By (2) we must have `D(v)≤.09355`, giving the stated range by monotonicity on either side of 1. If (3) fails, use (2) with `β=.2222−1.375D(v)`; the saving after `.00003` loss is at least

    .421·.2222−.00003+(.579−.421·1.375)D(v) ≥ .0935162.

This is impossible for large p. The same argument applies uniformly for all indicated B. The margins are small: `η+S D(.60)≤.0935092`, only about `.0000008` below `.09351` at the endpoint and `.000007` below `.0935162`. ∎

**Assessment.** The `.2222` is a worst-case guarantee from W, not an estimate of the actual density: the ledger allows `t_i≈1.91444` on a prefix of cost `I≈.2221` and `t_i≈1` afterwards, making (6) nearly tight on that prefix. An incidence heuristic closer to `L^−.10` is discussed in review A §2 D2, not used here.

## 4. A lighter unweighted loss by varying the profile

The single multiplier `.579` in (6) does not exploit that the maximizing set of blocks is a **prefix**. Use smaller profile counts early; when a long prefix maximizes, the early blocks then contribute a strictly negative correction. The weight and arrival definition in this section are different from §§1–3.

Use DENSE §4 with the same η restriction. Divide `[0,S]` into three successive bands of lengths `S d_j` and subdivide each into any fixed positive block widths `h_i≤.00001`. For each of these fine blocks take the indicated band parameter:

    d=(.5436, .3574, .099),       a=(.50, .67, .87).

Allow **any** class `b≡c mod B` with `B Z≤L^.414`, `Z≥1`, and replace the dyad by `32ZX<m≤64ZX`, so `H>4Zb`. With μ and ν in that class, normalized as before, uniform in these prescriptions,

    ν(A)≥L^−.10633,        μ(E)≤L^−.16 ⇒ ν(E)≪L^−.10634.             (8)

Even after deleting ν-mass `O(L^−.10634)`, for some `v=ω_M(b)/w>.575` we have

    μ(remaining arrivals of profile v) ≥ L^{−.16+.5D(v)}.            (9)

In this section §2's counting rule, tail deletion and second moment and the FLIP exceptional-set bound are all used in the indicated class with `B≤L^.414`.

**Proof.** Here `S∑ d_j a_j log 2>.41405` and `η+S∑ d_j D(a_j)<.106328`, so DENSE §4 supplies the first bound of (8). Rules (4) and (5) remain valid with the corresponding `h_i,a_j` in each block. Every prime factor of B is below `L²⁰`, so `b=c+Bz` is an invertible change at every M-prime. All CRT counts in §2 and the F-only moment therefore use the same local probabilities and the same rounding bound per residue. In FLIP §3.1 the matrix count in block i now uses `binom(m_i,⌊a_j h_i w⌋)` for `m_i` hits there; the projection bound uses only that every row has this same count **in that block**. The unchanged `∑ e_i≤100 log 2` and pivot saving up to `q max h_i` in its q-th moment give (5) with the same ε. As before all rounding costs are `o(1)` in exponents.

For a maximizing prefix ending in band k (use `k=1` for the empty prefix), take the following `q_k` as the **weight on β** in (7). For `j≤k`, `t≥a_j`, the listed numbers `c_{kj}` satisfy

    H_{a_j}(t)−1−(1−q_k)D(t) = q_k D(t)−D(a_j)−D(t−a_j) ≤ −c_{kj}.

       k    q_k       c_{kj}, j=1,...,k             tangent points
       1   .66482     0                              2.1776
       2   .26722     .117022   0                    1.6416  1.8484
       3   .02886     .150233   .056187   0          1.5120  1.6852  1.8885

Indeed these functions are strictly concave. At each listed point the value is below `−c_{kj}−.0000003`, the derivative `q_k log t−log(t−a_j)` has absolute value `<.00003` and is positive `.0001` to its left and negative `.0001` to its right (same series as §3). Thus the maximizer lies within `.0001` of the listed point, so the tangent adds at most `.00003·.0001` to the listed-point value.

Every earlier band is fully present. Hence `Δ≤(1−q_k)I(t)−S∑_{j<k} d_j c_{kj}+o(1)`. If the slice at v has μ-mass `≤L^{−β}` with `β=.16−.5D(v)`, its saving in (7) before ε and `o(1)` is at least

    q_k β+(1−q_k)D_S(v)+S∑_{j<k} d_j c_{kj}
       ≥ S(.16 q_k+∑_{j<k} d_j c_{kj})−.5q_k η  > .106362,

since `1−1.5q_k>0`, `D(v)≤D_S(v)+η`, and the parentheses exceed `.106365` in every row. Summing profiles proves the second bound of (8) even with this relaxed slice size. Also `Δ≤I(t)+o(1)`, so by (4) the total ν-cost of `v≤.575` is `≪L^{−D(.575)+.00003}≪L^−.1067`. Removing these and the allowed deletion from the first bound of (8) forces (9). ∎

**Further transfer (Assessment).** A fixed bank of `Θ(w)` primes in b could limit the choice of a correcting product to `L^{O(1)}` possibilities. But forcing that bank by divisibility alone costs at least `exp(Ω(w log w))` in density (even the product of the first primes is at least a factorial). With only `L^{O(1)}` exits per b this cannot yield a dense population of new debts at a comparable scale. Nor does controlling the local weight for a fixed correction g handle a varying g in `4bs−1 | c²+4pg` with `g|b`: one would need a multiplicity estimate retaining the restriction `4bs−1≡−1 mod g`.
