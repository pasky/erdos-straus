# CHORD — an all-batch height, and payment off a `(4,4)` pivot

## §0

Result: The first χ-negative can be **later than batch 2** (§1); for least nonresidue q at primes `1 mod 8`, the first χ-negative is in batch `≤q−2`, also `≤4⌈2q^{3/4}⌉−1` when `q≥4200`. Every pivot has a two-ended arithmetic height. On one family of batch-3 `(4,4)` pivots a transfer of 3 pays Type II, including at 2521 and the late example 5829961; selecting the pivot still requires a divisor class.

Label: PROVED (matrix and routing results elementary; §3 quantitative bound relative to Weil's prime Kloosterman sum bound). Uses [SKEW](../z126/SKEW.md) §§1,7,9 for the switch convention, free substitution involution and batch symmetries; [EISEN](../z114/EISEN.md) §6 for identifying Type II with a based positive one-turn pair. CERTIFIED §§1,6 tables at the three displayed primes (Python engine in §1, independent C and Python replays below). Reviewer-only census figures are EVIDENCE.

Scope: Ordinary primes `p≡1 (4), p≥13`, unseeded batches numbered from 0. No descent of a global, symmetric or specified-center minimum. The guaranteed negative supply is **not** guaranteed to meet the routing test. No ES proof, disproof or eventual assertion.

Review: Cross-lab Opus [A](../../data/z127/xreview/REVIEW_CHORD_OPUS.md) `fc1f78e11` and [B](../../data/z127/xreview/REVIEW_CHORD_OPUSB.md) `6bfdc874d` at `3123390d1`, both ACCEPT-WITH-FIXES (A F1–7, B 1–7 addressed). Both replayed all three §1 rows through batch 3 and the §6 examples independently (A C, no reflection; B Python, reflection at 5829961). At primes `1 mod 4` from 13, A checked §2 through p<1300 (all balanced charts p<200), B through 3000; both checked §3's least-height and positive-k claims at `1 mod 8` in those ranges and the Weil argument by hand. §4's general side reading was checked numerically, not line by line: A R5/R5′ recursion p<1200 plus five larger spot levels with cutoffs there, adjacent births p<900; B recursion on 119704 qualifying rows through 3000. B checked 459 distinct §5 output charts below 1200. In §6's class A R6 checked 1363 positive-sector charts below 400000 (both positions below 150000, x only above; all payments), B 104 through 40000 (both); extensions A R7 below 60000, B through 40000 in the narrower §6 class. No upstream or priority re-audit.

Triage: METHOD-CX (first negative by batch 2); supply and constructive conditional exit, not a record for winding. BARRIER-SCOPED for §6's specific divisor tests only.

STATUS delta: none

| Screen | Check |
|---|---|
| F1 odd squares | The least mixed-parity height of a negative uses the least nonresidue. The unit Jacobi character at an odd square has no negative. The §6 K=8 arithmetic test needs a prime ℓ dividing `p+32` with `(p/ℓ)=−1`; this too fails at squares. |
| F2 numerator eight | Two width-two divisions give `4bc` in the determinant. The payment does not force an even multiplier: `8/241` is not inferred, and 131 is outside the prime class. |
| F3 composites | The full set of nonzero labels and the lattice basis argument use the prime field (e.g. all the nonzero entries of a reduced matrix are units). No extension to 4545. |
| F4 restricted | The general routing test gives full Type II, not necessarily ★ or II₁. Its special price-eight instance is sufficient only; at 3361 it is not asserted and SKEW's distinct payment applies. |

Everything is at fixed p. §3 varies a label at **one** modulus q to force actual negative pivots, not to infer anything about divisors at shifted moduli. §5 keeps the moving divisor target and §6 gets its divisor from the pivot with no further factor search. Selecting such a pivot uniformly is open.

## 1. The late case is real

Use `A=[1,0;2,1]`, `B=[1,−2;0,1]`, `Δ=diag(p,1)`, `Δ′=diag(1,p)`, `o` conjugation by `[0,1;1,0]`. All nonzero indices are centered mod p. Put `b(x)=1/(4x) mod p`. For

    Δ A^x B^b(x) = o(G_x) Δ′,

let `W_x` be the list of switch indices of `G_x` as in SKEW §7. Mark nothing initially. In each batch mark every unmarked x with exactly one **occurrence** in `W_x` outside the old set, pairing it with the index at that occurrence. Negative means `χ_p(x)=−1`, not `x<0`.

Here are `(size, negative count)` on each new batch. All three are in Mordell's hard classes: 2521 is 1 mod 840, the other two are 361 mod 840.

|p|0|1|2|3|
|--:|--:|--:|--:|--:|
|2521|48,0|68,0|108,8|176,96|
|20521|64,0|100,0|168,24|288,108|
|5829961|64,0|232,0|368,0|788,212|

This refutes the proposed universal **timing** in [z126 Opus D, Optional](../../data/z126/xreview/REVIEW_SKEW_OPUSD.md), not Type II. SKEW §§9–11 remain valid under their early-batch hypothesis. §6 pays in all three cases from a batch-3 input.

Discovery, not certification: a scratch search over primes `1 mod 4` from 13, with upper limit `15·10⁶`, filtered for likely misses using signed factorizations of `p−4sr` for `s,r | (p−1)/4` and SKEW's batch-2 shape and congruence tests. It flagged 5829961; only the direct replays below and in the reviews establish the timing, not completeness of the filter or minimality of the example. **EVIDENCE (reviewer-only, A R2):** of 6905 primes `1 mod 4`, `13≤p<150000`, A found the first negative in batch 1 at 6575 and batch 2 at 330. The bound by q is not a prediction of lateness: 5829961 has `q=13`, but even the 148 primes `1 mod 8` with `q≥13` below 120001 in B's late control were all early (B §2, EVIDENCE).

Replay [scripts/z127_chord.py](../../scripts/z127_chord.py):

```sh
(ulimit -v 680000; timeout 90 uv run --offline --no-project python -B scripts/z127_chord.py)
```

Trial division checks primality. Scan every positive centered x, using sign reflection for the rest. The two alternating nearest-even divisions below give the switches and exact chart; stop on the second outside occurrence. The engine does not use a length cutoff, SKEW's batch-2 classification or the height theorem to exclude any row. It checks the paired positions in §6 and independently of the position calculation verifies the three unit fractions as rationals.

## 2. A signed balanced chart reads the pivot directly

For an index x define the **mixed height**

    m(x) = min max(|v|,|u|)  over v≡2xu mod p, v,u of opposite parity.

Call `H=(a,b,c,d)` the chart `[a,2b;−2c,d]`, with `ad+4bc=p`, `a≡d≡1 mod 4`. Use only charts with all four entries nonzero. Call H balanced if either the two absolute diagonal entries are each strictly larger than both absolute off-diagonals, or conversely. Let `T(H)` be the larger of the two small absolute entries, counting the factors 2; let `m(H)` be the smaller of the two large ones. Compare the **positive**, width-one balanced split in EISEN §2; here the two possible dominant pairs and the parity restriction are important.

**Theorem.** Among all charts with index `x=−c/d mod p`, for each nonzero x there is exactly one balanced chart `H_x`. In particular this is the unique balanced switch chart of row x; the initial and final charts each have a zero entry. Its paired index is `y=−b/d mod p` and `H_y=(a,c,b,d)`. Put `T(x)=T(H_x)`. Then

    m(x)=m(H_x)=m(y)>T(x)=T(y).
    At every nonpivot occurrence z in W_x,  m(z)≤T(x).                (1)

Thus both `m` and `T` order **all** batches' dependencies strictly, not necessarily all births. In particular for the birth batch `L(x)`,

    L(x)≤T(x)−1≤m(x)−2.                                              (2)

**Proof.** Start with rows `(p,0),(2x,1)` of `Δ A^x`. Subtract a nearest even multiple of the second row from the first to reduce the first column, then reverse roles and repeat down to first-column entry zero. The first-column magnitudes in successive updated rows decrease strictly, the second-column magnitudes increase strictly, starting with the two initial rows in order. There is no tie by parity, and a new second entry dominates since the even multiplier has magnitude ≥2. The last matrix has first column `(1,0)` by coprimality and the diagonal lifts, hence is `Δ′ B^(−b(x))` by the row line mod p and the strict bound on the top right. This is exactly left stripping `o(G_x)`; after each nonfinal step one has the chart `o(P)⁻¹ Δ A^x` for a run prefix P of `G_x`. The index there is `−b/d`: for `P=[r,s;t,u]` the second column of the chart is `(−t,u)`, and the switch index is `t/(2u)`.

In the sequence of updated rows the dominant coordinate changes exactly once. It starts as the first on both initial rows and ends as the second on both final rows (the penultimate first entry is 1, the other entry even nonzero). The chart containing the two consecutive rows straddling this change is balanced by strict monotonicity. No other chart of the row is balanced.

Conversely every balanced chart occurs in this way. Its largest magnitude M is `<p`: with the other large magnitude m, `p≥M m−(m−1)²>M`. Thus the second column is primitive. Reduce this column backwards by nearest even division, subtracting from the row with the larger second coordinate in absolute value. Initially this changes the smaller first coordinate; the new first coordinate dominates strictly, so this remains true at each step. The endpoint with second column `(0,1)` is `[p,0;2x,1]` by the index and strict dominance. The steps backwards therefore undo the unique forward divisions. This proves existence and uniqueness and also applies to the chart with b,c exchanged.

The rows of `H_x` form a basis of the indicated index-p lattice, by the congruence and determinant. A mixed-parity vector has coefficients of opposite parity in this basis. If the coefficient on the first-coordinate-dominant row has larger absolute value, the absolute first coordinate of the vector is at least the dominant entry of that row in magnitude, by the unit gap in coefficients and strict column dominance. Otherwise use the second coordinate. One row realizes the smaller bound. This proves the mixed-height formula, also for the exchanged chart.

At any earlier switch the chart's second column has max norm ≤`T(x)` by monotonicity, and at any later switch its first column does. For the switch index z, these give mixed representatives `(v,u)=(−2b,d)` and `(a,2c)` respectively, the latter by the determinant. This proves (1). In particular there is a unique maximum-height occurrence y. The maxima pair involutively by the exchanged charts. They are exactly the unseeded pivots: inductively each earlier marked set is a union of pairs, so the maximum of an unmarked row is still outside. If an addition is possible its outside entry has to be that maximum. Equivalently one may use SKEW §9's forced perfect matching; to see directly that both members activate together, apply its free substitution `Ψ²=1` to `W_x=P e_y^{±1} T₀` when P and `T₀` are old. The old lists are closed under substitution, so `W_y` is made of old edges and just one x after reduction. Hence unmarked pairs of least height always activate, and induction using (1) gives (2). ∎

## 3. A guaranteed supply in the same sign sector as the transfer

Suppose `p≡1 (8)` and q is its least positive quadratic nonresidue. Thus q is an odd prime. The least `m(x)` over negative x is **exactly q**: both factors below q are residues, `χ_p(2)=χ_p(−1)=1`, and `(q,2)` gives equality. By (2) **the first negative is in batch ≤q−2** for every such p. More precisely, for *every* `1≤j≤(q−1)/2`, take the nonzero centered k satisfying `4jk≡−p mod q`. Choose

    a=±q≡1 mod 4,    b=j,    c=−k,    d=(p+4jk)/a.                    (3)

For **positive k**, this is balanced with `m=q`. Indeed `p>q(q−1)`: otherwise `s=ceil(p/q)≤q−1` and `0<qs−p<q` give opposite characters on two numbers below q. Thus `|d|≥q`, and the two small magnitudes are strictly below q. Both indices are negative, e.g. `x=a/(4b) mod p` by the determinant. They are born by batch `2 max(j,k)−1`. This uses a genuine ordered pair of labels, not just a period in a generated group.

The Weil improvement is asymptotic in q. For `q≥4200`, put `J=⌈2q^{3/4}⌉`. There are `≫√q` distinct such x with `j,k≤2J`, so the first negative is in batch `≤4J−1`. Indeed `4J≤8q^{3/4}+4≤q−1` since `q^{1/4}>8.04`. On `𝔽_q` take w to be `1/J` times the ordinary (sum) convolution of the indicator of `[1,J]` with itself. It is supported in `[2,2J]⊂[1,(q−1)/2]` and bounded by one. With `ŵ(ξ)=q⁻¹ Σ_t w(t) exp(−2πiξt/q)`, Parseval gives `Σ|ŵ|=1`, and `ŵ(0)=J/q`. On `4jk=−p` in the field, all nonconstant Fourier modes together cost `≤2√q` by Weil's prime Kloosterman bound (a single nonzero frequency costs 1). Thus

    Σ_{4jk=−p} w(j)w(k) ≥ (q−1)J²/q²−2√q ≥ (2−4/q)√q > 0.

Distinct j give distinct x. Nothing has yet supplied a divisor in a payment class.

## 4. The cost of the two ends

Here is a local birth rule, to distinguish a short arithmetic transfer from a comparison already available in the marked set. Write `r_m(u)` for the absolute least residue of u modulo `2m`. A primitive mixed pair of magnitudes `p>m>u>0` represents an index x as in §2. Sign and order do not affect its birth: reflection and `x↦1/(4x)` preserve the unseeded batches (SKEW §9). Denote this birth by `C(m,u)`.

For `2m²<p` the following recursion gives **exact** births. Take `0<v<m` of parity opposite m satisfying

    uv ≡ ±p mod m    (m odd),       uv ≡ ±p mod 2m    (m even).

There is exactly one such v: for m odd choose the even lift of the signed residue in `(−m,m)` up to sign, for m even use the centered odd residue. Put `C(1,0)=−1`. Then

    C(m,u) = 1 + max { C(u,r_u(m)), C(v,r_v(m)) }.                     (4)

**Proof.** The short vector is a row of the pivot, up to sign. Indeed by (1) there is a row of norm at most m and it must be parallel to this vector since their determinant is a multiple of p smaller in absolute value than p. Both are primitive. Write the four magnitudes in their rectangular arrangement with m opposite a large L, and u and v adjacent to m. Here `L>m` by `p>2m²`; the determinant reduced modulo m (modulo `2m` when m is even, since L then is even) gives precisely the displayed v rule. In particular swapping u,v leaves C unchanged by exchange of the pivot labels.

Starting from any pivot H, the nonpivot lists on its two sides are obtained by running nearest-even Euclid on its two **columns**, the second column backwards for earlier switches and the first forwards for later switches. A column with magnitudes `M>n` gives successive mixed representatives with absolute entries

    (n,r_n(M)), … , (2j,1)     for some j≥1,

stopping before `(1,0)` and giving the empty list for `n=1`. This is the division and the column reading in §2; the n's decrease strictly. If `2n²<p` the first such label has strictly later birth than every following label on that side. Indeed the pair `(n,r_n(M))` is a pivot row by the same small-determinant argument, hence a column in the exchanged pivot up to signs. Thus the remainder of this side occurs, up to sign and order of each representative, among that exchanged pivot's strict dependencies.

In (4) the two columns can be taken to have magnitudes `(m,v)` and `(L,u)` by choosing x or its partner. The second side's first birth is `C(u,r_u(L))=C(u,r_u(m))` for `u>1`, by the interchange just proved at height u: `mL≡±p mod u`, even modulo `2u` when u is even. This proves (4), including empty sides. The same side argument needs only `2T(H)²<p` to read the birth directly from the two first dependencies of H, even when the pivot itself is outside the small range. ∎

## 5. A product-preserving payment from a diagonal-dominant pivot

Suppose `bc<0` and write

    K=−bc,       N=ad=p+4K,      ρ=∏_{ℓ|K} ℓ^ceil(ord_ℓ(K)/2).

Thus `K | ρ²` and `ρ | K`. One may repartition both products, not just exchange the adjacent prefixes. Seek `R | N`, `R>0`, `R≡−1 mod 4ρ`. This is the classical Type II moving divisor class (equivalently the opposite divisors at window S below, SKEW §2), not a new payment class or new ES coverage. The point here is its location in the pivot structure, including the position of `H′` below; for a generic pivot I cannot force the divisor. But a route using a known factor is as follows:

* Use **absolute** diagonals, and let a prime F divide N. If both absolute diagonals are `−F mod 4ρ`, divide the one containing F by F to obtain R. If both are `−1/F mod 4ρ` (in either case assume F is a unit), multiply the other by F instead. No additional factorization of N is needed.

To check actual payment, put `S=N/R, k=(R+1)/(4ρ), w=K/ρ`. Then

    n=(p+S)/4=ρ(k S−w)>0,    w | ρ,     w+n/ρ=k S.

Thus the two opposite divisors at additive window S are w and `n/ρ`. The unit denominators are

    n,    p n k/w,    p ρ k.                                          (5)

Their reciprocal sum is `4/p`; `p∤n` since `p∤K`. This is a genuine Type II output. If `S>2ρ`, the new chart `H′=(−S,ρ,−w,−R)` is itself a balanced pivot with `T=2ρ`. Its two forward positions are 2, by reducing `R=4ρ k−1` against `2ρ` and `2w`. In particular when `|b|` divides `|c|` or conversely, `ρ≤max(|b|,|c|)`, so the transfer need not increase T. It can substantially **increase** the birth batch. The operation changes the pivot: SKEW §8 precludes a payment having a later endpoint outside its two shapes on the original comparison.

## 6. An automatic `(4,4)` exit, including 2521

**Payment.** Assume `p≡25 mod 48`. Take **any** balanced `H=(a,2,−4,d)` with `a,d>0` and negative x. Then §5 pays without any further divisor input. No first-negative assumption is needed.

In fact `ad=p+32` and `x=4/d mod p`. Thus

    χ_p(x) = (p/d) = (−32/d) = (2/d)

by reciprocity since `d≡1 mod 4`. Negativity implies `d≡5 mod 8`, and likewise a by the product. Since `p≡9 mod 16`, the two residues modulo 16 are equal, either both 5 or both 13. Now `3 | p+32` because `p≡1 mod 3`. Use `K=8, ρ=4, F=3` in §5: `5≡−1/3` and `13≡−3 mod 16`. This is why the sign suffices **in this sector**.

**Position.** Assume additionally `p>128, p≡±1 mod 5`. Then the two partners have forward and backward positions `(4,4)` and are both in **batch 3**. In the converse direction any divisor `5 mod 8` of `p+32` supplies such a chart: both factors are `5 mod 8`, neither can be 5 since `p≡±1 mod 5`, so both exceed 8.

The columns of H and its partner have magnitudes `(M,4)` or `(M,8)` for `M=a,d`. From the first one gets `(4,3),(3,2),(2,1)` and from the second `(8,u),(u,2),(2,1)` with `u=3 or 5`, by §4. Hence both lists have seven entries with the pivot fourth. In (4) the pairs `(2,1),(3,2),(5,2),(4,3),(8,u)` each have `v` equal to their own second entry by the residue hypotheses (`3²≡5²≡9 mod 16`, `2²≡−1 mod 5`). Thus the first two side labels `(4,3),(8,u)` have birth 2, giving birth 3 as claimed.

Here are inputs and the **new** pair `(R,S)` of §5. The ordered labels are the unseeded pivot and partner, not the output loop's ends.

|p|x,y|a,d|R,S|n|
|--:|--:|--:|--:|--:|
|2521|950,−475|37,69|111,23|636|
|20521|7697,6412|13,1581|527,39|5140|
|5829961|2186237,1821862|13,448461|149487,39|1457500|

At **2521** the original negative lists are

    (1,840,841,−475,−473,−629,−630),  (−1,504,505,950,945,631,630).

Their first entries differ and their last entries differ, so neither common-prefix nor common-suffix cancellation between these lists gives length two. The transfer yields the actual divisors `2,159 mod 23` of 636, and denominators `636,5611746,70588`. The output chart `(−23,4,−2,−111)` still has `T=8`, but is born in batch **7**: one column of its **exchanged** chart starts its dependencies with `(8,7)` and then `(7,6),…,(2,1)`, so (2) is tight. This is a constructive change of factors, **not** a claim of a loop internal to the old marked set, and not a claim for a tested tilt. At 5829961 the supplied pivot is itself in the first negative batch; at the two smaller primes the transfer uses a later one.

**Two extensions (payment, not position assertions).** For `p≡9 mod 16` alone, in the same `b=2,c=−4` chart with **negative** diagonals and `χ_p(x)=−1`, reciprocity gives `(−32/|d|)=−1`, so `|d|≡7 mod 8`; the two magnitudes must be 7 and 15 mod 16, paying directly. Also, for `p≡9 mod 16, p≡1 mod 5` and `b=4,c=−4`, negativity means `(−64/|d|)=−1`, i.e. both magnitudes are 3 mod 4. Here `K=16,ρ=4,5|N`. Their residues mod 16 are `7,15` in some order (direct), both 11 (`−5`) or both 3 (`−1/5`), so the analogous transfer of 5 always pays. At 2521 this even works **on** (3) at `j=k=4`, `q=11`: the magnitudes 11 and 235 give `R=235/5=47, S=55, n=644`.

**Arithmetic scope (B §2).** For `p≡25 mod 48`, the combined K=8 **divisor test**, i.e. a divisor `15 mod 16` of `p+32`, pays iff some prime `ℓ | p+32` is 5 or 7 mod 8, equivalently `(p/ℓ)=(−2/ℓ)=−1`. This is F1-limited: primes 1 or 3 mod 8 alone give only those two classes for every divisor. Conversely split off ℓ: for ℓ in class 5 transfer 3 as above, and for class 7 one of the two factors is already 15 mod 16. This arithmetic argument does not require the factors to exceed 8; small factors need not produce a balanced input. Thus no new factor search is needed **given** the indicated pivot, but finding it still entails a divisor input.

**EVIDENCE (reviewer-only).** A R6 found the positive-sector chart at 432 of 1023 primes in the position class below 400000. B §2 reports that among 2420 such primes through `10⁶` the combined K=8 arithmetic test missed 1325, first 601 (`633=3·211`); adding K=16 when `p≡1 mod 5` still missed 982, first 1129 (K=16 inapplicable) and first 1321 with both applicable. These are finite observations, not estimates of asymptotic proportions.

**What remains.** The negative frontier in §3 comes with `K=jk` and the forced split `p+4K=q·|d|`. It does not force the exchange or these K. Even using **every** positive-k label in (3) and allowing arbitrary repartition of N there is not enough at 3361: `q=11`, the possibilities are `K=4,15`; the inventories `3377=11·307` and `3421=11·311` have no divisor `−1 mod 8` and `−1 mod 60`, respectively. A next test is to vary not just j but also the odd diagonal away from q, retaining a **negative sign** and `T≤q` rather than `m=q`, and keeping the off-diagonal-dominant exits of SKEW §8 as well. This includes the successful height-8 input at 2521 and the height-3 exit at 3361. For a covering argument one would need to control the residue of an actual transferable factor as the diagonal varies; the modular hyperbola estimate does not do this.
