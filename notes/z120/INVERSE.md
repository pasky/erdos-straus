# z120 INVERSE — one-sided inverse tests for the Hardy exit

## §0

Result: At every large prime p≡1 (8) the signed branch-II test has a uniformly positive log²-scale contribution from square products of frequencies, but the omitted phases can pay for its complete cancellation on misaligned windows; all §18 exits can be erased on the true inverse graph within the moment and operator budgets below.
Label: PROVED relative to `notes/z116/WINDSEMI.md` §§5,18, `notes/z115/MINWIND.md` §2 and `DEDEKIND_ES.md` §4 (decoders); §2 to Burgess, `notes/z80/R_BELOW_619.md` §3 and fixed-AP PNT; §3 to `notes/z93/GLUE.md` §1 (BSG, Helfgott), §§5–6 to classical Weil bounds, §5 upgrades also to §3 and PNT; §7 to classical Gauss sums, Burgess, Pólya–Vinogradov, the additive large sieve, fixed-order van der Corput estimates, §§2,5. EVIDENCE for the script checks. No external priority claim.
Scope: Primes p≡1 (8), with p≡1 (24) for the enlarged decoder (4). The calibration is in prime probability and mean only. The erasure at every large p keeps the actual inverse equation but changes individual weights; a separate construction retains all individual marginal masses but changes the pairing. No impossibility claim for phase-sensitive estimates. No proof of ES or eventual ES.
Review: none
Triage: BARRIER-SCOPED (§§4–6,7.6), METHOD-CX (§§1.1,7.5); calibration only (§2)
STATUS delta: none

|Screen|Application|
|---|---|
|F1 odd squares|At a peak the unit index has negative Jacobi sign by `WINDSEMI` §5, unavailable at odd squares.|
|F2 numerator eight|The threshold uses 4-spaced lifts, not extra multiplier parity. 131 is outside the domain; the 241 peak at y=21 has II multiplier 3, not even.|
|F3 composite zeros|Neither the prime-field estimate nor a Type II conclusion from a Type I peak extends to 4545 (I at 41 and 97).|
|F4 restricted primes|Both peak branches retained in §§1–6. See §8 for all 14 (★) misses and 3361. §7 alone uses II, not promised at 193,2521,66529.|

**Map.** §1 removes the long-core obstruction from the *test*, not from the supply. In §2 the true frequency in each of two critical windows is typically `96 log 2/π²` times its sign-conditioned independent prediction. §§3–6 explain why even the signed, congruence-conditioned L² method cannot recover it at one prime by an operator error. The new pointwise phase calculation is (18), its falsifier and missing signed input are §7.5, and §7.6 checks the two approaches together. The proofs of §7.1–4 can be read using only §§1–2 through the rectangle definitions and `I(x)=(4x)⁻¹ mod p`.

## 1. Removing the long costs exactly

Let x,y be integers in [1,p), `4xy≡1 mod p`. In each coordinate use disjoint strips indexed by positive integers t,w:

    0 < e=4ty−p < 2y,      0 < d=4wx−p < 2x.                       (1)

In particular x,y<p/2. Define `k=(de−4tw)/p`. This is integral and `k≡1 mod 4`. The peak test `H_p(y)=−1, j=J_y(p)>0, R=1` in `WINDSEMI` §18 is equivalent to (1) and the union

    I:   dy<2p;              II:   w=1 and de<5p+4t.               (2)

Indeed, at k=1 the integers

    u=(dy−w)/p=(d+1)/(4t),     v=(ex−t)/p=(e+1)/(4w)

are positive. Thus `d=4tu−1, e=4vw−1, y=ue−w, x=vd−t, p=4ty−e`, precisely K4 in the order `(t,u,v,w)`. Conversely every such K4 has (1) since `e>2w, d>2t` and `y≥e−w, x≥d−t`. Its core is `(u,v,w)` by multiplication as in `WINDSEMI` §18, so it peaks iff u=1 or w=1; the inverse representative x is already in range. There are no missed peaks at y≥p by the same formulas. In I the integer `(dy−w)/p` is at most one, nonnegative since w<p, and cannot be zero since d would then divide w and p while d≡3 (4). Thus `dy=p+w`. Since `d<2x`, `(2w−1)d<p`, so `y>2w−1`; now `e=(4t−d)y+w` forces `4t−d=1` and k=1. Conversely u=1 gives I. In II, `4t<p+2` since y≥1, giving −3<k<5, hence k=1. Conversely w=1 in K4 gives II. The two branches can overlap.

### 1.1 Spend the sign, then the small digit (PROVED)

There is a larger one-sided test at p≡1 (24). Let `χ=(·/p)` and on (1) set

    h=(4xy−1)/p,    s=wh−y=(dy−w)/p,    r=th−x=(ex−t)/p.

Then

    4sr=kh+1,     0<k<2 min(s,r),     χ(x)=χ(y)=−(s/k)=−(r/k).   (3)

In fact s,r are positive by the argument for I and its reverse. Also `2s<h` follows from `dy<2xy=(ph+1)/2`, and similarly `2r<h`. Multiply out to get (3)'s first identity and the inequalities follow. For the sign use `h≡3 mod 4` and `−ph≡1 mod y`. Reciprocity gives `χ(y)=(y/h)` first for the odd part of y and then for y itself since even y forces h≡7 mod 8. Now `(y/h)=−(s/h)`; for odd primes of s use `−hk≡1 mod s` and reciprocity, and if s is even use `−hk≡1 mod 8` as well. This gives `(s/h)=(s/k)` since k≡1 mod 4; k=1 is allowed. The other reading is symmetric.

**Test.** On (1), require `χ(y)=−1` and

    min(dy,ex)<4p     OR     [min(t,w)≤3 and de<5p+4tw].         (4)

Exactly the K4 pairs with `min(t,u,v,w)≤3` pass. In the first alternative one of s,r is ≤3. Thus k=1 or 5; 5 requires the smaller digit to be 3, excluded by `(3/5)=−1`. In the second, k=1 directly. At k=1 we have `(s,r)=(u,v)` and either small middle digit indeed gives the first inequality. This contains the entire score ≥1/2 exit, by the longer-core exclusion and small-digit bound in `WINDSEMI` §18. Conversely it needs no lower bound for the score. At p≡1 (24) **every** such pair pays: the small digit divides `(p−1)/4=4tuvw−tu−tw−vw`. Thus respectively `t|vw, u|w(t+v), v|t(u+w)` or `w|tu`; apply `notes/z115/MINWIND.md` §2 in the indicated order or reverse. This also pays for arbitrary K4 with any one digit dividing `(p−1)/4`. It is not a decoder for unrestricted K4.

Without the sign, p=3529, `(x,y)=(193,32)` gives `s=r=3, k=5` at positive sign. Extending just the first inequality to `5p` fails to force k=1 even with the sign: p=1009, `(x,y)=(255,367)`, `t=w=1`, `h=371`, `s=4, r=116, k=5`, sign negative, `H_p(y)=−1` but **j=0**. Even restoring both Hardy conditions does not repair it: p=2689, `(x,y)=(241,53)`, `(t,w)=(13,3)`, `h=19`, `(s,r,k)=(4,6,5)`, `H_p(y)=−1, j=2`, score below half. At the latter pair none of the same three natural windows pays by the elementary split of `MINWIND` §2: `(N,level)=(13·53,67),(3·241,203),(241·53,19)` have no two positive factors with product dividing N and sum divisible by the level. Not failures of ES.

## 2. Critical rectangles: how many opportunities, and how many actual hits?

Fix `X<p≤2X`, p≡1 (8), write `L=log X`. Take all powers of two `X^.36≤D≤X^.365`, and the short parameter interval `J=(X^.006,X^.01]`. For each D use **Cartesian products** of the x and y lists in the table. The t and w are local strip variables, not joint labels.

|branch|x list|y list|
|---|---|---|
|I|w odd in J, `4D≤4wx−p<8D`|`D<t≤2D, 0<4ty−p<2y`|
|II|`D≤4x−p<2D` (w=1)|`t∈J, p/(2D)≤4ty−p<3p/(2D)`|

These satisfy (1) and (2) for large X, in I since `y<p/(4D+2)`, in II since `de<3p`. They are disjoint (the x lists suffice) and use only intervals of lengths `≫X^.27` or longer; both variations are `O(X^.365)`. Every inverse hit is a peak, hence automatically negative. We are testing an interior part of the peak set only. No claim these windows always hit.

**A matched void.** Reflect one coordinate. Equivalently keep the lists but use `4xy≡−1 mod p`. Every hit now has **positive** sign. In II, `de+4t` is a multiple of p, is 1 mod 4, and is below 5p, so equals p. In I, `dy+w` is a positive multiple of p below 2p (the gap in `8Dp/(4D+2)` is much bigger than w). Thus `dy=p−w` and `e=(4t−d)y−w` forces `4t−d=1` since `w=o(y)`; again `de+4tw=p`. Put `h=(4xy+1)/p, s=(dy+w)/p, r=(ex+t)/p`; then `h=4sr+1`, `y=wh−s`. As in (3), `χ(y)=(y/h)=(s/h)=+1` by reciprocity (even y gives `h≡1 mod 8`, as does even s). In particular with list indicators F,G, the *direct* number of hits equals `¼ Σ_{x≠0}(1−χ(x))(F(x)−F(−x))(G(I(x))−G(−I(x)))`. This eliminates both frequency axes by exact symmetry, but leaves no product term.

**Product scale.** Take the decorrelated sign model on the fixed p graph: y uniform, x independent given `χ(x)=χ(y)`; retain only the negative pairs. For each rectangle with lists A,B the predicted **number** `2|A₋||B₋|/(p−1)` is asymptotic to `|A||B|/(2p)` uniformly (Burgess for χ on intervals of length `≥p^{1/4+c}` for some c>0). The same halving works inside fixed progressions in each list by rescaling the character argument. The four list lengths, by interval lengths and rounding, are asymptotic to

    I:   (D/2) log(X^.004),      p/(16D),
    II:   D/4,                   (p/(4D)) log(X^.004).

For I on the right, sum `2p/(4t(4t−2))`. Thus with `V=.005·.004`, the predicted counts are

    M_I ∼ V L²/(64 log 2),       M_II ∼ V L²/(32 log 2).            (5)

The normalized joint scale is **log² p/p**, not the marginal scale of either list. Even allowing every strip of (2) does not give a power gain in the product model. On `D≤d<2D` in I there are `≪D p^{o(1)}` x by `4wx=p+d`, and `O(p/D)` y. In II use `O(D)` x and `≪(p/D)p^{o(1)}` y by `e≪p/D, 4ty=p+e`. Here d<p by (1). The same upper bound works for (4) and its reverse.

**Actual scale theorem (PROVED, average only).** For both rectangles summed over D, let `Z_i(p)` be the actual number of graph hits in branch i. On primes p≡1 (8) in `(X,2X]`,

    Z_I(p) ∼ (3/(2π²)) V L²,      Z_II(p) ∼ (3/π²) V L²             (6)

in probability and in mean. More precisely, for each fixed positive relative tolerance the exceptional proportion is `O_tol(L^−2)`. Thus **both ratios to (5) converge to `96 log 2/π²`**, about 6.74, in probability. Even using the unsigned product predictor, which is twice (5), the *absolute* error usually exceeds the prediction. The excess is in the harmless direction. The issue at a prescribed prime is one-sided. Below is a proof to specify the actual density rather than assume a model; this does not remove any prime from the fixed-p problem. It adapts the Haar calculation of `notes/z80/R_BELOW_619.md` §4.1 and uses its upper transfer §3, not any assertion about individual residue classes of primes beyond square-root level.

### 2.1 Arithmetic of the cells

In II take the atoms

    t∈J, u≥1, D≤d=4tu−1<2D;       f=d,       z=−4t.

In I take

    w odd in J, 4D≤d<8D, d≡3 mod 4, (w,d)=1;   f=wd,   z=−w−d.

In either chart count `p≡z mod f`. In II this follows from `de=p+4t`; conversely e is automatically 3 mod 4, lies in the displayed y range, and gives K4 with `v=(e+1)/4`. In I use `p=wd(4v−1)−w−d`; conversely `(p+w+d)/(wd)≡3 mod 4` since w odd. Thus `t=(d+1)/4` and the resulting v give the I rectangle, with both digits positive. The gcd restriction loses no prime by size. The reconstruction in §1 is unique in each chart. All f are odd; the counting statistics on general inputs n below are just sums of those unit class indicators.

### 2.2 Unit-law variance

Let the input be Haar on units at the common period in a **single** chart. Write `C=∏_{ℓ odd prime}(1+1/ℓ²)=12/π²`. Use centers m equal to C times harmonic area: in II sum `1/(4tu)` over the unrestricted displayed range, in I sum `1/(wd)` over the displayed ranges **with** the parity restrictions but **without** the gcd test. They are respectively `(C/4)V L²+O(L)` and `(C/8)V L²+O(L)` by harmonic summation. We prove

    E Z = m+O(X^−c),      E Z(Z−1) = m²+O(X^−c)                    (7)

for some c>0 (allowed to decrease). Here and below `X^{o(1)}` absorbs divisor bounds for polynomial-sized integers and fixed log powers.

Pin a previous atom `n=z₀ mod U` or take U=1. The probability of a new atom `(f,z)` is

    (1/f) Σ_{b|f, (b,U)=1} μ²(b)/φ(b) · Σ_{a|U, a|f} Σ_{k|a} μ(a/k) k [z≡z₀ mod k].             (8)

Indeed the last sum equals `g[z≡z₀ mod g]`, `g=(U,f)`, giving the elementary conditional probability `φ(g)/φ(f)` on compatibility. Delete the pinned atom when present. Put `R=X^.0005`.

**Large a.** For `a>R` bound the terms absolutely, including `X^{o(1)}` for the b sum. In a dyad of variables of sizes P,Q the bound per a,k on summing new atoms is

    X^{o(1)} (1/a + 1/P + 1/Q + k/(PQ)).                           (9)

For II, t is prescribed modulo k and u modulo a once t is chosen. For I split `a=a₁a₂` coprimely between w,d, and k accordingly. The two variables each lie in one class, respectively mod `a₁k₂,a₂k₁`, since w+d is prescribed mod k. This proves (9). All variable sizes are `≫X^.006`. In II, if t differs from the pinned one then `k≤X^.01`; otherwise `a|u−u₀≠0` so `k≪X^.359`, while `PQ≫X^.36`. In I, `PQ≫X^.366`; if sums differ then `k≪X^.365`. Even for equal sums only `a>X^.365` needs further treatment. Then `f/U` has reduced numerator and denominator `≪X^.01`. At each fixed ratio and w,w₀, equality `d+w=d₀+w₀` determines at most one pair d,d₀ by a linear equation (the identity case forces the identical atom). There are `O(X^.04)` such ordered pairs, each costing `≪X^{−.366+o(1)}` after multiplication by the old atom probability. This proves a power saving for the entire large-a contribution to (7), with the pin weighted by its probability. In particular no pointwise conditional estimate at an exceptional equal-sum pin is required.

**Small a.** Here keep the signs. The b tail above R costs `X^{−.0005+o(1)}` because the absolute row sum without it is `X^{o(1)}` by (9) including `a≤R` (`k≤a≤f`), and the omitted divisor multiplier is `≪τ(f)R^{−1+o(1)}`. Replacing `1/f` by `1/(4tu)` in II and restoring a deleted atom in this truncated sum cost power-small errors. In I expand the gcd condition by Möbius to `j≤X^.001`; the omitted mass before the `k≤R` multiplier is `≪X^{−.001+o(1)}` by counting multiples in both variables, and likewise in the complete residue model.

Replace the truncated sums by their complete local densities times the unrestricted harmonic sums. To see the power margin, each congruence uses period `≤4abj` (j=1 in II). On a dyad of sides P,Q, harmonic mass on any periodic subset differs from its proportion times the mass by `O(abj(1/P+1/Q))`: partition by full periods or sum separately per residue, with monotone boundary of the product cut `D≤4tu−1<2D`. For the latter the inner harmonic interval mass has bounded variation as a function of the outer variable. The period is `O(X^.002)` versus sides `≫X^.006`; even summing over j, paying k, the divisor choices of a,k and `Σ_{b≤R}1/φ(b)≤X^{o(1)}`, this saves a power. Parity restrictions just give the stated I harmonic density. Restore all gcd terms in the complete model. The complete expected mass from each a,k before the b factor, **including** k, is `≪τ(a)/a` by the same two congruence counts as (9), now without endpoint errors. The b factor is independent there since `(b,U)=1`, with tail `≪Σ_{b>R}τ(b)/(bφ(b))≪R^{−1+o(1)}`. Thus the deleted large a and b terms of the **complete model** cost power-small errors as well.

For clarity the resulting product is independent of the pin. At any odd prime ℓ dividing f, conditional on its positive valuation (and local coprimality in I), the target is uniformly distributed among units modulo the shared ℓ-power: in II t is uniform in units since the other variable is solved for; in I the other coordinate from the ℓ-divisible one is uniform in units. Thus the expected local multiplier in (8) is `ℓ/(ℓ−1)` whether or not ℓ divides U. In II `Pr(ℓ|f)=(ℓ−1)/ℓ²`. In I discard probability `1/ℓ²` for simultaneous divisibility and count `2(ℓ−1)/ℓ²` for exactly one divisible. Each computation gives `1+1/ℓ²`. This proves the claimed small-a row center m, both without a pin and with one. Weight by the first-atom probabilities, adding the large-a estimate already proved, to obtain (7).

### 2.3 Transfer and limitations

Apply `notes/z80/R_BELOW_619.md` §3 (4)–(5) to `(Z−m)²`. Each atom has modulus `≪X^.375` and there are `≪X^{.375+o(1)}` of them. The expansion after dropping incompatible pairs has total absolute coefficient mass `≪X^{.75+o(1)}` and absolute unit-law mass `≤E(Z+m)²≪L⁴`; every nonempty pair cell is reduced and has modulus below X. Thus the prime mean square is `O(L²)` by (7), also on the indicated fixed prime progression by nonnegativity and the fixed-AP PNT. This proves (6) by Chebyshev and Cauchy. None of the variance bounds is a pointwise discrepancy bound. In particular this is a calibration for the specific test, not a new almost-all ES record.

## 3. What is available inside Kim–Lee's proof?

**Source audit.** Kim–Lee, *Fixed denominator central limit theorems*, arXiv:2612.32020v1, §§2–3 (`32020.txt` in the z120 cache; unrefereed). Theorem D = 3.6 first passes through Fejér at degree `p^{(1+θ)/2}`, losing a normalized `p^{−(1−θ)/4+o(1)}` in the BV comparison. Theorem 3.5 expands the residue restriction on the second coordinate and truncates its nonintegral frequency shifts. Proposition 3.3, (3.8)–(3.10), instead reproduces the input *exactly* by smooth Fourier cutoffs, giving weighted translation intervals of lengths `≥p/H` at bandwidth H. It is an operator estimate with an L² factor on **each** side. The proof takes a `4k`-th root after bounding convolution powers by their unweighted majorants. Its displayed exponent after (3.10) and Step 4 is `c/(32k)` at `H≤p^{1−c}`. This is not a relative error against the product of means. No CLT or critical-window theorem is needed here.

For the prime problem one can keep the norm factors, the sign, **both** residue conditions, arbitrary frequency centers, and the original inverse, all at once. I use the following prime variant to avoid relying on Zhang or on an extension of Kim–Lee's composite-modulus representation theory. The twist itself is already in `notes/z93/GLUE.md` §1.

Let `I(x)=(4x)⁻¹ mod p`, and use counting ℓ² on all of `F_p`. Write `e_p(t)=exp(2πit/p)`. If F,G have additive Fourier supports in arbitrary intervals of cardinality `≤H≤p^{1−c}`, `0<c<1`, and `η=0,1`, then

    |Σ_{x≠0} χ(x)^η F(x)G(I(x)) − [η=0] (Σ F)(Σ G)/(p+1)|
              ≪_c p^{−δ(c)} ‖F‖₂ ‖G‖₂.                              (10)

Here δ(c)>0; decrease it if necessary to `≤c/32`. For fixed ordinary residue restrictions on either input an expansion costing at most log factors works (see below). The error bound also holds with the usual unit-product center, by a change of size `O(p^{−1/2})` times the norms.

**Justification (PROVED rel. z93 GLUE §1's BSG and Helfgott inputs).** For `S:x↦−1/x` use the translation proof of (3.8)–(3.10), centering the smooth cutoff kernel separately on the two frequency intervals. The Poisson bound `≪H(1+H|s|_p/p)^{−3}` for each kernel is independent of the center; divide by p for convolution. Hence these are bounded ℓ¹ combinations of weighted interval averages with weights bounded by one and intervals of length at least `p/H` (round, pad by zeros and split as in (3.9)). For the sign use functions on nonzero vectors homogeneous of degree χ as in GLUE; translations do not twist affine representatives, while S on `(x,1)` contributes χ(x) and sends zero outside the chart. Extend by zero at infinity. This representation has no invariants by transitivity on nonzero vectors. For the untwisted representation remove the invariant constant, giving exactly the `p+1` term (each reproducing kernel has total mass one if its band includes zero; otherwise the relevant sum vanishes).

For each pair of translation intervals, the probability μ of `U_j S U_l`, `U_j:x↦x+j`, has the coset bound `O(p^{−c})` of GLUE, verbatim with unequal lengths, arbitrary starts and bounded repetitions modulo p. Thus its proof gives `‖(μ*μ̌)^{*m}‖₂≤p^{−5/4}` for m bounded in terms of c (check means inverse image). If σ is the weighted average, the absolute value of the corresponding convolution power is bounded by the unweighted one. Every nontrivial irreducible has dimension `≥(p−1)/2`, so Schur orthogonality bounds the operator of that power by `O(p^{−1/4})`. Taking `2m`-th roots proves (10) for S. For I change variables to `2x,−2y`, splitting each halved frequency interval into at most two intervals according to parity. To multiply by `e^{2πijx/N}` using the standard representative, use its discrete Fourier expansion on `F_p`; the coefficient at n has size `≪min(1,1/|jp/N−n|_p)` by the geometric series, so ℓ¹ cost `O(log p)`, no truncation. Apply on both sides and use fixed-N character orthogonality. This step uses arbitrary centers, not just one zero-centered input.

For **interval lists** such as §2 one may alternatively smooth by translations of size `p^.13` in the original coordinates and use the same representation estimate directly. Since every component length is `≫p^.27`, the ℓ² norm of the change is `O(p^−.07)` times the old norm by the interval endpoints. For fixed congruences use translations by multiples of N, giving the same coset proof. Therefore even without Fejér loss the output in *number* units per D has a budget

    O(p^{−δ} √(p log p)),          versus a center ≍ log p.         (11)

Here one may take `0<δ≤.01`; summing the bounds costs another `O(log p)`. The now known direction and size of the **typical** arithmetic bias in §2 do not supply a pointwise error. There is a stronger difficulty than the small exponent in (11).

## 4. Local concentration of the entire exit graph

This section introduces a second detector only to make the stress test stronger. All subsequent obstructions work without it. With `A=2x mod p, B=2y mod p` in `[1,p)` we have `AB≡1`. Require the negative sign and put `v=⌈p/A⌉, a=vA−p`. Then the negative Hirzebruch–Jung length ≤3 test of `DEDEKIND_ES.md` Cor. 4.6 is exactly

    aB<2p,     or equivalently    dist(aB−v,{0,p})<p/1000.        (12)

Here a positive integer A≥2 is automatic, as is B≥2. Indeed `aB−v` is a multiple of p and `1≤a<A, v<p`. At zero `a|v,p`, hence a=1 and `AB=p+1` (length two). At p, writing `q=(AB−1)/p` gives `qv=B+1, qa=A+1`, and `p=qav−a−v`. All three digits v,q,a are ≥2: q=1 would give the length-two case, and a=1 would require `B=p+v`. Conversely multiplication of length-two and length-three continuants gives the stated formulas. The second version of (12) is chosen for the extension off the graph in §6; the two versions agree on **every actual pair**. No implication from bounded digit sets to short length is being used.

Let S be the union on the *true* graph of all pairs passing (4), all K4 pairs with **any digit dividing `(p−1)/4`**, all pairs passing (12), and their images by swapping coordinates and/or negating both modulo p. All have negative sign by (3) and (12); S is a partial matching. This includes every §18 exit. Use the same letter for its set of first coordinates.

**Spacing theorem (PROVED).** `|S|≤p^{1/3+o(1)}`. For arbitrary intervals of H consecutive frequencies on the two sides, `1≤H≤p`, and arbitrary coefficients `|c_x|≤1`,

    |Σ_{x∈S} c_x F(x)G(I(x))| ≤ p^{o(1)} √(H/p) ‖F‖₂ ‖G‖₂.        (13)

The local gain here matters: the cardinality bound and point evaluation alone would cost `p^{1/3+o(1)} H/p`, ineffective at the long bands of Theorem D. The proof uses the structure of the **paying words**, not a random model or a conjectural subpower bound for ES.

**Proof.** Split by which K4 digit is pinned and its value in `{1,2,3}∪{b:b|(p−1)/4}` (subpower many), then dyadically in the other digits. In fact (13) works for any prescribed subpower list of values, even p-dependent. By reversal exchanging x,y it suffices to fix w or u. In each piece we will bound the product of the two maximum numbers `n_x,n_y` of endpoints in intervals of length `B₀=p/H` by `p^{o(1)}B₀`. Rounding up lengths and using cyclic intervals costs constants. Uniformly `p≍tuvw` since `p=(4tu−1)(4vw−1)−4tw`; also `y≍uvw, x≍tuv, d≍tu, e≍vw`.

* **w fixed.** Let `u≍U` and write `d≍D, y≍Y`, so `DY≍pU`. Fixing u leaves `p^{o(1)}` possibilities by `dy=pu+w`; fixing t does likewise by `de=p+4tw`, and fixing v by `4ty=p+e`. Thus the count is `≪p^{o(1)}min(U,T,V₀)≤p^{1/3+o(1)}` for t,v scales `T,V₀`. On a y interval the number of t is `O(1+B₀p/Y²)` by (1). On an x interval d varies by `O(wB₀)` and `e=p/d+O(w)` since `d=4tu−1`; dividing by 4w gives `O(1+B₀p/D²)` choices for v, **uniformly** in the pinned value w.
* **u fixed.** Let `v≍U`, `x≍D,y≍Y`, so `DY≍puU≥pU` up to absolute factors. Here fixing v leaves `p^{o(1)}` possibilities by `4xy=p(4uv−1)+1`, fixing t by `4wx=p+d`, and fixing w by `dy=pu+w`. The same minimum bound follows. Now (1) on an x interval gives `O(1+B₀p/D²)` choices for w and the same y bound as before for t.
* **Length three.** For `A=qa−1, B=qv−1` take `q≍U,A≍D,B≍Y`, so `DY≍pU`. Fix q and use `AB=pq+1`, fix v and use `aB=p+v`, or fix a and use `vA=p+a`. Thus each one-digit pin costs `p^{o(1)}`. The two interval bounds follow from the ceilings for v and a. Pulling back to x,y changes lengths by at most a constant factor. Length two has only `p^{o(1)}` pairs by `AB=p+1`.

If `U≤√B₀` use the pin of size U on both sides. Otherwise, when both `B₀p/D²` and `B₀p/Y²` exceed one, the product bound is `≪p^{o(1)}B₀²/U²`. When one is ≤1 use the corresponding `p^{o(1)}` bound and the trivial interval length on the other side. This proves the claimed product bound in all cases.

Finally for any multiset E with at most n points per interval of length B₀ and F as in the theorem,

    Σ_{x∈E}|F(x)|² ≪ (n/B₀) ‖F‖₂².

Demodulate the band to start at zero and partition into intervals of comparable length B₀. On each, bound the squared maximum by twice the average square plus `O(B₀)` times the sum of squared first differences. By Parseval the global difference sum is `O(B₀^−2)‖F‖₂²`. Apply this estimate on the two projections and Cauchy, then add the pieces (breaking ties or assigning zero weights to repetitions). This proves (13).

## 5. Erasure on the actual modular hyperbola (PROVED)

There is a positive probability law supported on **true** inverse pairs, with **no** pair in S, which keeps exact low-frequency and congruence averages and satisfies (10) at the same exponents. Thus using the equation `4xy≡1` to certify a pointwise minorant on the graph does not by itself resolve the error issue. The law is not uniform on individual vertices; §6 gives a separate result with exact individual marginals.

**Statement.** For any `M=p^{o(1)}` a positive integer (for instance the lcm of all integers through `⌊√log p⌋`), one may replace counting mass on the graph by weights `w_x≥0`, `w_x=0` for `x∈S`, total `p−1`. The measure is symmetric under swap and simultaneous negation. The following two conclusions hold together:

1. Uniform averages are retained **exactly** for every test

       χ(x)^η e_p(mx+ny) [x≡r mod M][y≡s mod M],
       (1+|m|_p)(1+|n|_p) ≤ p^{1/3},      η=0,1.                   (14)

   Absolute value with subscript p means the least distance to `pℤ`; residues for M use the ordinary representatives in `[1,p)`. In particular this retains the joint table, separately for both signs.
2. For F,G as in (13) with **any** two frequency intervals and **any** `|c_x|≤1`,

       |Σ_{x≠0} (w_x−1)c_x F(x)G(I(x))|
                          ≤ p^{o(1)} √(H/p) ‖F‖₂ ‖G‖₂.            (15)

   This covers modulation, signs and progression restrictions without paying for their Fourier expansions. In particular with `H≤p^{1−c}` the change is power-smaller than the budget in (10). For bounded tests of any variation the absolute change in normalized expectation is `≤p^{−2/3+o(1)}+p^{−1/2+o(1)}` by the mass bound below. It is not necessary to invoke Theorem D for such a change.

**Proof.** Expand the two ordinary residue indicators by additive characters mod M, and take as columns all functions `χ(x)^η e_p(mx+ny) exp(2πi(jx+ly)/M)` from (14), `0≤j,l<M`, on the true graph. Let N be their number, `N≤p^{1/3+o(1)}` by divisor summation. Their Gram matrix divided by `p−1` is identity plus `o(1)` in operator norm. In fact each off-diagonal entry is `≪p^{−1/2} log²p`: expand the two fractional modulations over `F_p` as in §3, and apply the classical Weil bounds for complete Kloosterman and quadratic-twisted Kloosterman sums (including Gauss sums on axes). The only possible large term has trivial sign and zero frequency on both axes. If a fractional modulation differs, its coefficient there is `O(M/p)` because `p/M≫p^{1/3}`; otherwise a differing ordinary frequency kills that term. Absolute row sums suffice.

Delete the K=`|S|≤p^{1/3+o(1)}` rows in S, denoting the remaining matrix by A. The normalized Gram changes by `O(KN/p)=o(1)`. Let b be the column of conjugated sums of the removed entries and put `v=A(A* A)⁻¹ b`. Then `A* v=b`, giving exactly the missing moments; take the real part, since the columns are closed under conjugation. With counting norms,

    ‖v‖₂ ≪ K √(N/p) ≤ p^{o(1)},      ‖v‖∞ ≪ KN/p ≤ p^{−1/3+o(1)}.

Set `w=1+Re v` on the complement. This gives nonnegative weights for large p. Average over the two symmetries; the test space is stable since negation of representatives changes each ordinary residue r into `p−r mod M`, and χ(−1)=1. The bounds persist. On S apply (13); off S use `‖v‖₂ ‖F‖∞ ‖G‖₂` and `‖F‖∞≤√(H/p)‖F‖₂`. This proves (15), as well as the claimed normalized mass bound by Cauchy. ∎

**Two upgrades, separately.** First, the area cutoff in (14) can be `p^{1/2−ε}` for any fixed `0<ε<1/6` if (15) is weakened by adding `p^{−1/6−ε+o(1)}` to its coefficient. The same proof gives a stable Gram and this last error by the sup bound for v. Still (10) survives. Alternatively one can prescribe an arbitrary negation- and swap-stable set of at most `p^{1/2−ε}` frequency pairs with the sign, without the mod-M tests (M=1); here no restriction on the centers is needed.

Second, for a relative density-one set of primes `p≡1 (8)` and fixed `0<ε<1/3`, retain (15), (14) with area `p^{ε/2}` instead of `p^{1/3}`, **and every unconditioned marginal Fourier coefficient through `p^{1−ε}`**. Indeed `K=p^{o(1)}` there: the K4 triples with one digit in `{1,2,3}` and HJ triples count `O(X log² X)` altogether for `p≤X` by the product bounds, including composites in this upper estimate, and length two costs less. For a K4 digit dividing `(p−1)/4`, fix the other three of product `O(X)` and use the divisibilities following (4); at most `X^{o(1)}` choices remain. Markov (or the same sum with one more divisor-function bound) and fixed-AP PNT give the claim by taking an `X^{o(1)}` threshold larger than the mean upper bound by a log factor. Add the two sets of univariate columns to the small list, omitting duplicates, and group the entire unmodulated univariate subspaces first (constant once). Within an axis the normalized Gram is identity up to `O(p^{−ε})` by orthogonality on the full field. Between the nonconstant axes use (10) to get `o(1)` in operator norm. Between these axes and the remaining `≤p^{ε/2+o(1)}` columns use the previous entrywise bound (still `2p^{1−ε}≪p/M`), giving `o(1)` even in Hilbert–Schmidt norm. Deletion and correction now work with `N≪p^{1−ε}` and `K=p^{o(1)}`. This density-one assertion is **about the freedom to erase**, not a selection mechanism.

### 5.1 Consequence for one-sided bounds

The exponent in (15) is already a **lower limit for center-uniform operator bounds**, not the price of a currently weak flattening result. More precisely, a bound uniform over two arbitrary H-frequency intervals for the centered pairing in (10) must have coefficient `≫√(H/p)`, `H≤p/2`. Fix a nonconstant unit-norm Fourier character on the first side. Its transported, possibly χ-weighted values on the second side have squared norm `(p−1)/p` when extended by zero, and mean adjustment vanishes. Averaging the squared norm of the projection to an H-block over all translates of that block gives H/p times this quantity. Choose the maximizing translate and dual vector. This is a lower bound for a uniform budget, not an upper bound asserted for all blocks.

For example, let a real test W on the **actual** graph be nonpositive outside S, with any exact contribution from the span (14) and any sum of terms `c_j(x)F_j(x)G_j(I(x))`, `|c_j|≤1`, of widths `H_j`. Then unconditionally

    Σ_{x≠0} W(x) ≤ p^{o(1)} Σ_j √(H_j/p) ‖F_j‖₂ ‖G_j‖₂.           (16)

Indeed its weighted sum is nonpositive, the exact part cancels in the difference, and (15) bounds the rest. In particular, for terms covered by (10) (not arbitrary weights `c_j`), a positive main term beating the Kim–Lee norm budget with power slack is impossible even with arbitrary signed combinations and exact evaluation of (14): the **same lower estimate** using just those moments and (10) holds for the weighted measure, after a power-smaller change in the error. This remains true with sharp center-uniform exponents up to `p^{o(1)}` slack, not necessarily with sharp constants. One cannot infer this merely from a CLT's error, nor by citing a power upper bound on the number of solutions. The statement does not concern a proof using special phases of these particular blocks, exact masses of all individual labels, or a method that uses nonuniform counting identities beyond the indicated inputs.

## 6. Exact unweighted marginals, but no longer the true graph (PROVED)

For the explicit two-coordinate tests (1),(4) and the distance version of (12), one can instead keep the *unweighted* permutation, sign, symmetry and every output residue at the fixed M, losing the exact inverse equation only at `O(p^{1/3+o(1)})` labels. There exists an involution J of the units with

    J(−x)=−J(x),   χ(J(x))=χ(x),    J(x)≡I(x) mod M

in ordinary representatives. It has the same fixed points as I, no displayed test hits, and the analogue of (15) for the change `G(I(x))→G(J(x))`. This last assertion allows bounded weights evaluated separately on the old and new **changed** pairs. This is **not** a permutation of modular inverses: exact marginals and the exact equation together would of course specify the law uniquely.

To construct it work on the four-element orbits of S under the two symmetries. There are no negative fixed or opposite-fixed points since `4x²=±1` implies χ(x)=+1 at p≡1 mod 8. For one pair `(x,y)` from each orbit choose an unused auxiliary inverse pair `(z,b)` of negative sign, z in the same half and same class mod M as x, b similarly matching y. Take z/p and b/p each within `10^−5` of .197 or .803 according to that half. Both representatives and their negatives miss (1). Such choices exist even sequentially: the signed box count with two fixed progression restrictions is `≫p/M²` by Fourier completion, Weil and the twist as in §5 (an interval progression has Fourier ℓ¹ cost `O(log p)` by the geometric series). Require every new auxiliary endpoint, including its negative, to stay at cyclic distance `≥√p` from all earlier auxiliary endpoints and their negatives. Eliminations cost `O(K√p)=o(p/M²)` by bijectivity. We need separation between different orbits only.

Replace `(x,y),(z,b)` by `(x,b),(z,y)` and make the same changes under the two symmetries. This preserves the asserted congruences, even those for the doubled representatives since the halves match. Neither new pair can meet (1). For (12), one of `A/p,B/p` is within `2·10^−5` of .394 or .606. If A is that coordinate, then `a/p` is within `.00006` of .182 or .212 and `v≤3`; no positive integer B gives the distance test (check B≤6, larger B overshoot). If B is that coordinate, `v/p=1/A+O(1/p)` with `A≥2`. For `a≥4` even the smaller product exceeds `1+1/2+.001`; for `a≤3` none of `a·.394` or `a·.606` is within .002 of `1/A` or `1+1/A` for any integer `A≥2` (the two close residuals are .182 and .212). This also shows auxiliary orbits were disjoint from S. Finally the removed S pairs satisfy (13). On each other changed matching one projection has auxiliary spacing, hence `O(1+B₀/√p)` points locally, and the other has `O(min(B₀,K))`; the product is `O(B₀)` since `K<√p`. The proof of (13) applies. ∎

## 7. A phase-sensitive pivot: the full small-squarefree sector at one prime

The norm obstruction suggests keeping **phases** in the negative-character term instead. In particular Salié completion knows the roots of the product of the two frequencies. This section no longer uses (10). The conclusion is a **positive term of the right size at every prime**, not a lower bound for the count. Even the sign of the necessary comparison with the omitted frequencies depends on alignment, as the falsifier in §7.5 shows.

### 7.1 Statement and convention

Take branch II and the D,J of §2. Let f,g be fixed smooth real functions with compact support in `(1,2)` and `(1/2,3/2)` respectively, nonnegative and not identically zero. Put

    F(x)=f((4x−p)/D),          G(y)=Σ_{t∈J} g(D(4ty−p)/p),
    Z_D = Σ_{x≠0} F(x)G(I(x)) = −Σ_{x≠0} χ(x)F(x)G(I(x)).         (17)

The second equality is exact by §2. Use the Fourier expansion of the **rightmost** expression with centered integer frequencies m,n in `[−(p−1)/2,(p−1)/2]`. For `mn≠0` call `λ=sgn(mn)·sf(|mn|)` the signed squarefree part (`sf` removes all even valuations, retaining odd valuations once). Let `Z_D[λ]` denote that part of the expansion and let `Z_D[0]` collect the axes. Write `C_f=∫f(u)du/√u` and likewise for g.

**Theorem (PROVED rel. classical Gauss sums, Burgess, Pólya–Vinogradov, the additive large sieve and fixed-order van der Corput derivative estimates).** There is an absolute `κ>0` such that, uniformly for the indicated p and D,

    Z_D[1] = (C_f C_g/16) (Σ_{t∈J} 1/t) · B_p + O_{f,g}(p^−κ),
    B_p = Σ_{r≥1 squarefree, r≡1 (4)} χ(r)/r^{3/2} > 0.68,
    |Z_D[0]| + Σ_{0<|λ|≤p^κ, λ≠1} |Z_D[λ]| ≪_{f,g} p^−κ.          (18)

Indeed `Σ_{j≥1}(4j+1)^{−3/2} ≤ 5^{−3/2}+1/(2√5) < .32`. This estimates **all** frequency pairs in these sectors, not just small frequencies or the diagonal m=n. Tiny fixed exponents are sufficient. In this section all integrals are over the positive real axis unless indicated, `e(z)=exp(2πiz)` and a hat on a real bump uses the real Fourier transform with minus sign.

### 7.2 Completion and the λ=1 calculation

For `n≠0` the complete sum is

    Σ_{x≠0} χ(x)e_p(mx+n I(x)) = √p χ(n) Σ_{z²=mn mod p} e_p(z).  (19)

For instance Fourier transform in m: at nonzero x the right-hand transform is `√p χ(n) Σ_z e_p(z−xz²/n)=pχ(x)e_p(n/(4x))` by the quadratic Gauss sum, and both vanish at zero. With discrete Fourier normalization `1/p`, the coefficients of F and of a summand of G are

    D/(4p) e(−m/4) f̂(mD/(4p)),
    1/(4Dt) e(−n/(4t)) ĝ(n/(4Dt)),                                (20)

up to `O_A(p^−A)` for every fixed A by Poisson summation and the power-long support scales. One can truncate at `|m|≤p^.005 p/D`, `|n|≤p^.005 Dt` with the same arbitrary power savings by rapid decay; on dyads `T<t≤2T` use `2T` for t in the latter cutoff. The axes together cost `O(p^−c)` for some c>0: e.g. the n=0 contribution is minus the mean of G times `Σ χ(x)F(x)`, and similarly on the other side. Apply Burgess and partial summation on the individual component intervals; the product of the two total lengths is `O(p log p)`.

At λ=1 write `m=±ra², n=±rb²` with the same sign, r positive squarefree and a,b positive. The two modular roots are `±rab`, with `rab≪p^.005√(pt)` within the cutoffs. Replace their exponential sum by 2. The error is power-small: the relative Taylor cost against the absolute sum is `O(p^.01 t/p)` and the latter sum for a dyad T is `O(√T log p)` by summing the two Schwartz majorants (lengths `√(p/(Dr)), √(Dt/r)`), including the factor `1/(√p t)`. Restore the tails of the rapidly decreasing weights. Thus, with a power-small error,

    Z_D[1] = − Σ_{t∈J} 1/(4√p t) Σ_{r sf} χ(r) Re(A_r B_{r,t}),
    A_r = Σ_{a≥1} e(−ra²/4) f̂(ra²D/(4p)),
    B_{r,t}=Σ_{b≥1} e(−rb²/(4t)) ĝ(rb²/(4Dt)).                   (21)

The factor here includes the two signs of the frequencies as well as both roots. In (21) the r sum can be taken over all squarefree r by decay.

**Large r.** Dyadically write `r≍R`, first `R≥p^.337` (split at that exact real cutoff). For fixed a,b,t sum over squarefree r with the phase of period `4t`. Uniformly on subintervals of the dyad, for `R≤p^.39`,

    |Σ_{r sf} χ(r) e(−r(ta²+b²)/(4t))| ≪ R p^−.0056.             (22)

Expand `μ²(r)=Σ_{j²|r} μ(j)`. For `j²≤R/(4t)` split `r/j²` mod `4t`. Burgess with parameter 6 on each progression costs in total

    ≪ (4t)^{1/6} R^{5/6} p^{7/144+o(1)} Σ_j j^{−5/3},

and the remaining j cost `O(√(Rt))` trivially. Here `.327/6−7/144>.0056`. The part `r>p^.39` is negligible by the b cutoff. Partial summation in r retains arbitrarily high power decay in `R a²D/p` and `R b²/(Dt)` since the bumps are smooth. Summing a,b then costs at most `O(√(pt)/R)`. Hence each pair of dyads R,T costs `≪p^−.0056√T`, power-small since `T≤X^.01`.

**Remaining r.** For `r≤p^.337` put

    Q_t(r)=(4t)⁻¹ Σ_{b mod 4t} e(−rb²/(4t)).

In (21) replace A and B respectively by

    Q_1(r) √(p/(rD)) (1−i) C_f/2,     Q_t(r) √(Dt/r) (1−i) C_g/2.

The respective errors are `O_f(1)` and `O_g(t)`, by summation on residue classes and comparison to the integral by bounded variation. Here `∫ f̂(z²/4) dz=(1−i)C_f/2` by the Fresnel integral (insert a Gaussian damping factor and pass to the limit; the support stays away from zero). Using the trivial Schwartz bound for B against the first error, the total errors per R,T are

    ≪ √(DTR/p) + T √(R/D),

both power-small (`.01+(.337−.36)/2<0`). This is one reason for the scale choice. Even squarefree r have `Q_1(r)=0`. For odd r it equals `(1−i·(−1/r))/2`. Write `P_t(r)=√t Q_t(r)`. We are left with

    −(C_f C_g/8) Σ_{r≤p^.337 odd sf} χ(r)/r · Re(−i Q_1(r) Σ_{t∈J} P_t(r)/t).    (23)

### 7.3 Keeping the congruence phase, including nonprimitive t

Finite Gauss reciprocity gives

    P_t(r) = (1−i)/(2√r) Σ_{z mod r} e(tz²/r).

For example apply Poisson to `exp(−π(Y⁻²+i r/(2t))n²)`, divide the sum by Y and send Y to infinity. The original limit is `Q_t(r)` by periodicity; on the dual side the Gaussian scale is `Yr/(2t)` and the phase is `e(tz²/r)` in the limit, giving the formula. More explicitly the reciprocal parameter has real part `(2t/r)²Y^−2+O_{r,t}(Y^−6)` and imaginary part `−2t/r+O_{r,t}(Y^−4)`; the errors vanish by a Gaussian second-moment bound. This identity is exact without coprimality.

For odd squarefree r the mean of `P_t(r)` over t mod r is `(1−i)/(2√r)`. For any t interval the sum differs from its length times this mean by `O(τ(r)√r log(2r))`. Indeed the number of roots of z²=v modulo r is `Σ_{j|r}(v/j)` by CRT, with the symbol at 1 equal to 1. In the t-Fourier sum the j term requires `r/j|t` and then gives `r/j` times a Gauss sum mod j twisted by the character at `t/(r/j)`. For `j>1` use primitivity and Pólya–Vinogradov on this last variable, and restore the `1/√r` factor. Thus on each T dyad (possibly cut at the ends), for `r≤T^{3/2}` we may replace `P_t(r)` in (23) by its complete mean, at total cost `≪T^{−1/4+o(1)}` after partial summation. The mean is **not zero**: dropping terms with `(t,r)>1` would lose it.

For `R≥T^{3/2}` the weighted sum itself is small in mean square over r, with no averaging of p. Write `Σ_{t∼T}P_t(r)/t` from the definition of Q as a trigonometric sum in r of frequencies `−b²/(4t)` with weight `1/(4t^{3/2})`. The multiplicity of a reduced fraction of denominator q is `≪T^{1+o(1)}/q` for `q≤8T`. In fact `4t=qk` and b solves `b²≡a k mod qk` for a numerator a prime to q, up to a sign. At primes dividing q, if the valuation of k is odd there is no solution; otherwise there are at most four times the square root of that prime-power part of k. At primes not dividing q, b² must vanish to the full required order. Thus the number is at most `4^{ω(q)}∏_{ℓ^j∥k}ℓ^{⌊j/2⌋}`. The last product sums to `O(Y log(2Y))` over `k≤Y` by writing k as a square times a squarefree integer. This proves the multiplicity bound including q=1. Summing squared multiplicities over these fractions gives `T^{2+o(1)}`. Distinct frequencies are `≫T^−2` apart. The additive large sieve and Cauchy therefore give

    Σ_{r∼R} 1/r |Σ_{t∼T} P_t(r)/t| ≪ T^{o(1)} ((R+T²)/(RT))^{1/2}.

This suffices even after dropping squarefreeness and signs. The omitted complete means also have power-small tail by absolute convergence. Finally `Re(−i Q_1(r)(1−i)/(2√r))` is `−1/(2√r)` at r≡1 mod 4, zero at r≡3 mod 4. Substitution in (23) proves the first formula in (18).

### 7.4 All other sufficiently small signed squarefree parts

Take `0<|λ|≤p^.01`, λ≠1. If λ is a nonresidue the sum is zero by (19); otherwise fix a root ζ of λ mod p. For each of the two allowed sign pairs write

    |m|=h c a²,     |n|=h d b²,      cd=|λ|,

where c,d are coprime and h is squarefree prime to cd. There are `p^{o(1)}` splittings c,d. Here h,c,d are local notation, unrelated to the strip offsets. The phase from (19) is `e_p(±ζhab)` and `χ(n)=χ(hd)` is independent of a,b. The point is to use the **ordinary** smallness of λ without assuming anything about the least quadratic nonresidue.

Work in a t dyad T and truncate as in (20). The prefactor of each term apart from the `1/t` weight is `O(p^{−1/2})`. For `|n|≤T p^.2` bound the t sum trivially. Summing a by Schwartz decay and b up to `√(T p^.2/(hd))` costs after h summation

    ≪ p^{o(1)} √(T p^.2/D),

power-small. Otherwise there is a uniform `δ>0` such that

    |Σ_{t∼T, t∈J} t⁻¹ e(−n/(4t)) ĝ(n/(4Dt))| ≪_g p^−δ.          (24)

In fact if `|n|/T=T^u`, then `19≤u≤65` for sufficiently large p. Choose an integer l with `1/2≤l−u≤3/2`. The absolute l-th derivative of `−n/(4t)` is comparable to `T^{u−l}` on the dyad with constants depending only on l. The fixed-order van der Corput derivative test gives `≪T^{1−δ₀}` uniformly for subintervals, for some absolute δ₀. To see the power margins directly, use l−2 differencings with positive shifts at most `T^{1/(8l)}`; the second derivative of each resulting phase has one sign and size comparable to `T^{u−l}` times the product of the shifts, between constant multiples of `T^−1.5` and `T^−.375`. The second derivative test `O(T√λ₀+1/√λ₀)` at that size λ₀ saves a fixed power, as does each reverse van der Corput inequality (with interval padded by zeros to length O(T)). There are boundedly many orders l. The smooth amplitude in (24) has sup and total variation `O_g(1/T)`, so partial summation proves (24), with no claim of a useful numerical δ.

Independently sum a in its four residue classes to freeze `e(−m/4)`, by first differences of the remaining smooth weight and the geometric sum. This costs

    ≪_f 1 / ‖4ζhb/p‖,

where `‖·‖` denotes distance to the nearest integer. The two separate sums really factor for fixed h,b because the cutoffs used in (20) in this dyad are independent of t, and the roots depend only on a,h,b. Put `z=hb`. The n cutoff gives `z≪p^.005 DT≪p^.38`. For any nonzero z or nonzero difference z′ of two such z, the least absolute representative R of `4ζz′` satisfies `R²≡16λ(z′)² mod p`. Equality over the integers is impossible, including for λ=−1, and `16|λ|(z′)²=o(p)`. Thus `|R|≫√p`. The points `4ζz/p` are separated modulo one from each other and zero by `≫p^{−1/2}`. Each z costs at most `τ(z)=p^{o(1)}` choices of h,b. Hence the sum of the geometric costs is `≤p^{1/2+o(1)}`. This cancels the prefactor **without consuming (24)**. Each λ contributes `≪p^{−δ+o(1)}` after decreasing δ for the small n range. Taking κ sufficiently small gives the second assertion of (18). ∎

### 7.5 Falsifier for a norm bound, and exact open comparison

The missing object is the **signed remainder** `E_D=Σ_{|λ|>p^κ} Z_D[λ]`. For the positive test it would suffice, for one matched choice of f,g, to have

    Σ_D E_D > −(1−ε) (C_f C_g/16) B_p (#D) Σ_{t∈J} 1/t             (25)

for some fixed ε>0 at each large prescribed prime. No such inequality is proved. In particular (18) is **not** evidence that E is small. Take f supported in `(1.2,1.3)` and g in `(1.1,1.2)`. There is no hit for large p: a hit requires `(d/D)(De/p)=1+4t/p`. Yet the positive term in (18) is unchanged if g is subsequently replaced by a matched nonnegative bump near 0.8 of the same `C_g`. Thus for the first choice E cancels that term up to power-small errors. A proof uniform over shapes from positivity of the real square contribution, even assisted by all small signed squarefree parts, would be false.

For comparison, for any fixed f,g as in (17), the weighted count summed over D, divided by `(#D) Σ_{t∈J}1/t`, converges in prime probability and mean to

    (3/π²) ∫ f(z) g(1/z) dz/z.                                    (26)

Indeed on a hit `De/p=(1+4t/p)D/d`, so replacing g by `g(D/d)` costs `O_g(X^{−.99})` per atom. Apply the II proof of (7) with bounded atom weights `f(d/D)g(D/d)` (bounded variation in either variable on each dyad, so the same completion errors by partial summation; the diagonal in the square now costs `O(L²)` since the weights are bounded). The harmonic sum over u at fixed t,D gives `1/(4t)` times the displayed integral with rounding error `O(1/D)`. This confirms **alignment**, not merely the two individual Mellin integrals, in the actual prime-average term. For instance let f be a fixed nonzero bump in `(1.2,1.3)` and `g(z)=f(1/z)` on the positive axis. Now `C_f C_g ≤ (.1/1.2) ∫f(z)² dz/z` by Cauchy twice, and `B_p<1.32`. Thus for these **matched** shapes the omitted sum exceeds **40 times** the retained positive term with probability tending to one. In particular a small absolute tail estimate is refuted on both calibrations. This is not a proof of (25) at one prime.

### 7.6 How much of this phase calculation survives erasure? (PROVED)

The very same **true-inverse** law of §5 still exhibits (18), possibly decreasing its power saving. In fact in the expansion (17)–(20) the change in all sectors `|λ|≤p^{1/4}` **including the axes**, summed in absolute value over individual frequency pairs after multiplication by the two Fourier coefficients, is `O(p^−.01)` per D. This is a comparison of the two measures, *not* an evaluation of those extra sectors.

Indeed keep the cutoffs of §7.2, using the largest t, and write `M₁=p^.005 p/D, M₂=2p^.005 D X^.01`. Then `M₁M₂≪p^1.02`. The number N of frequency pairs in these sectors is at most

    O(M₁+M₂) + Σ_{l≤p^{1/4}} (M₁M₂/l)^{1/2} p^{o(1)} ≤ p^{.645+o(1)},

by fixing the product up to sign and using the divisor bound. Each Fourier coefficient product is `O(L/p)` by (20). The removed K rows thus cost `O(KNL/p)`. For the correction v off S, take any phases of modulus one on the N terms. On the full graph the matrix of the N characters `χ(x)e_p(mx+ny)` has Gram operator norm `≪p+N√p` by Weil and the absolute row sums; restriction to a subset can only lower its operator norm. By Cauchy the total cost is `≪‖v‖₂ (p+N√p)^{1/2} √N L/p`, giving the assertion with room. The Schwartz tails are negligible. Thus the obstruction persists even with these particular phase-sensitive data supplied to small power error. It does **not** retain the exact Salié formula term by term. A direct estimate using its identities in the large-squarefree region would go beyond this test.

## 8. Checks, scope and next lead

**Replay (EVIDENCE, single lane implementation).** From repository root:

```sh
ulimit -v 900000
timeout 30 uv run --offline --no-project python -B scripts/z120_inverse.py
```

All 7,160 unit rows at primes 1 mod 8 through 600: 149 peaks by direct Hardy sums, 26 more at score ≥1/2, 214 rows in (4), with the conditional decoder divisibilities checked where p≡1 (24). Also checks (12) numerically by Euclidean length. Through y=649 or p−1, whichever is smaller, each of the 14 (★) prime zeros and 3361 has a peak, the latter at 34 (I), 29 (II); 193,2521,66529 use I. Direct divisibilities for `1<y<p` and unit y give no peak at 9,25,49,121,625,105 and only the stated I hits at 4545. The script also checks the two `s=4` examples and the three failed splits at 2689, compares the rectangle and atom tests (10 direct hits and 12 reflected, **artificial** J,D for small-scale testing, not the asymptotic exponents), and checks the finite complex identities (19) and Gauss reciprocity at small indices within `10^−10`. No numerical extrapolation of (18) or (25).

**What is still open.** No lower bound for the maximum Hardy score follows at a prescribed prime. This is a growing-index, numerator-four test. In the exact decoder the arithmetic tie is visible in particular in `d|p+4t, d≡−1 mod 4t` in II, not merely in χ, and in the two simultaneous residues mod w and d in I. No small-factor coset argument, bounded profile or signed reflection gives a solution. Only §2 and the calibration (26) average over the input prime. The positive term (18) is pointwise and does use the prime character, but **neither it nor the operator estimates force a payment**. The weight construction is an obstruction to those data, not a prime counterexample or an obstruction to other uses of the arithmetic.

**Next lead (Assessment).** Work with the matched packet `g(z)=f(1/z)` in (25). Try bounding only the negative part of the *aggregate* of the remaining modular-root phases, using the identities in (19) for many different large signed squarefree kernels simultaneously. In §7.4 the isolated resonant roots are separated by the elementary norm comparison only while `|λ|(hb)²≪p`; outside that range the integers `(R²−16λ(hb)²)/p` need not vanish or have a square gap of order p. Their signs and the two real support cuts are still available. A bound that treats the two bumps independently has the misaligned falsifier of §7.5; one using just low-area moments, sign, progression data and the operator budget has the stronger true-graph erasure of §§5,7.6. Even (25) would concern eventual positivity on a particular II patch and would still require an onset and a finite check for ordinary ES.
