# z120 INVERSE — one-sided inverse tests for the Hardy exit

## §0

Result: At every large prime p≡1 (8) the matched II test has its full aligned prime-average coefficient as a **partial** root spectrum, including a positive term from large squarefree kernels; a separate **minorant** has forced prime markings and a positive initial cofactor correction, but an uncontrolled cofactor tail.
Label: PROVED relative to `notes/z116/WINDSEMI.md` §§5,18, `notes/z115/MINWIND.md` §2 and `DEDEKIND_ES.md` §4 (decoders); §2 to Burgess, `notes/z80/R_BELOW_619.md` §3 and fixed-AP PNT; §3 to `notes/z93/GLUE.md` §1 (BSG, Helfgott), §§5–6 to classical Weil bounds, §5 upgrades also to §3 and PNT; §7 to classical Gauss sums, Burgess, Pólya–Vinogradov, the additive large sieve, fixed-order van der Corput estimates, §§2,5; §§9–14 also to Heath-Brown's quadratic large sieve (as in `Z56_FAMDESIGN.md` §3.1), quadratic ideal factorization, Erdős–Turán and PNT, §§12–13 also to Siegel (ineffective) for the conditional mass and erasure results. EVIDENCE for the script checks. No external priority claim.
Scope: Primes p≡1 (8), with p≡1 (24) for the enlarged decoder (4). Positive size of the full matched count and the minorant only in prime probability and mean. The true-inverse erasures change weights, §6 changes the pairing, §10 changes the matched shape adaptively. No falsifier for a single fixed bump at all primes. No proof of ES or eventual ES.
Review: cross-model (Opus 5.5, scoped to the sections audited at `4e3cc6b04`: [INVERSE](../../data/z120/xreview/REVIEW_INVERSE_OPUS.md), [INVERSEB](../../data/z120/xreview/REVIEW_INVERSEB_OPUS.md)).

> **Erratum (z120, Dec 28):**
>
> * §6: “no displayed test hits” refers to (4) and its reverse, the digit divisibility test and the distance version of (12), not the bare strip condition (1). §3's GLUE coset estimate extends by the same argument (only differences enter, with mass bounded by a constant over the smaller length), not literally verbatim. §2.2 small-a completion uses lengths ≫X^.006 relative to periods ≤X^.002, deleting the pin itself.
> * In §7.2 the positive a,b sums cost O(√(pt)/R) even when R>Dt by retaining Schwartz decay in Rb²/(Dt): for B=√(Dt/R)<1, the b-sum of (1+(b/B)²)^(−2) is O(B⁴) and hence O(B).
> * Second pass: Burgess in §§9.3,11.2,12.1,13.1; implicit function theorem in §10; Siegel (ineffective) in §§12–13; Vaughan’s identity, fixed-order van der Corput and Erdős–Turán in §14.2–3.
> * In §12.1 the respective power margins are .251/400−401/640000=9.375·10^(−7), .00261−1.01·.002525=5.975·10^(−5) and .001 for rounding. The resulting scales are not numerically useful.
> * R,R′ are marked **subcounts** of hits; only (41) lives entirely at large denominators, not (44)–(46)’s initial correction.

Triage: BARRIER-SCOPED (§§4–6,7.6,10,12–13), METHOD-CX (§§1.1,7.5); partial spectra and calibration (§§2,7,9,11,14); no STATUS promotion proposed
STATUS delta: none

|Screen|Application|
|---|---|
|F1 odd squares|At a peak the unit index has negative Jacobi sign by `WINDSEMI` §5, unavailable at odd squares.|
|F2 numerator eight|The threshold uses 4-spaced lifts, not extra multiplier parity. 131 is outside the domain; the 241 peak at y=21 has II multiplier 3, not even.|
|F3 composite zeros|Neither the prime-field estimate nor a Type II conclusion from a Type I peak extends to 4545 (I at 41 and 97).|
|F4 restricted primes|Both peak branches retained in §§1–6. See §8 for all 14 (★) misses and 3361. The phase analysis from §7 uses II alone, not promised at 193,2521,66529.|

**Map.** §1 removes the long-core obstruction from the *test*, not from the supply. In §2 the true frequency in each of two critical windows is typically `96 log 2/π²` times its sign-conditioned independent prediction. §§3–6 explain why even the signed, congruence-conditioned L² method cannot recover it at one prime by an operator error. The new pointwise phase calculation is (18), its falsifier and missing signed input are §7.5, and §7.6 checks the two approaches together. The proofs of §7.1–4 can be read using only §§1–2 through the rectangle definitions and `I(x)=(4x)⁻¹ mod p`.

**Second pass: read §9.1, §§9.4–5 and §14 first.** The matched partial spectrum (28) has the right alignment, not just the right size; (34) states exactly what is missing. §10 tests shape uniformity, §11 proves positivity with the label h=1 smoothed but not at 1, §§12–13 test conditional amplification by preserving the arithmetic projections even with all hits erased. The large-prime projector (41) finally gives a genuine minorant, but the two comparisons (42) are proved only on the calibration population. With smaller prime markings (44)–(46) force the supply and evaluate an initial range of the correction at every p.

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

**Second-pass self-check of §7.** Rechecked the (19) normalization against the inverse `1/(4x)`, including both signs of `m,n` and both roots in (21). The half-line Fresnel integral gives `(1−i)/2` per bump; the nonprimitive t mean in §7.3 is essential to the resulting `1/16`. The tight margins in (22) and the two residue approximations are `.327/6−7/144>.0056>.005` and `.01+(.337−.36)/2<0`; a Burgess bound without the period cost would not be the calculation here. In §7.4 the geometric bound can be summed only **after** grouping by `hb` (including its multiplicity), and (24) can be kept because the dyadic frequency cut does not vary with t. The extremely small derivative-test saving is not used quantitatively. The axes were rechecked separately, and the extension to h=0 needs the support caveat of §9.1. No change to (18) found in this self-check; no independent review.

The extended script tests (27) at all h at primes 17,41,73, including the origin correction on arbitrary test vectors, with maximum floating error below `10^−10`. At `p=8813281`, `1≤t≤20`, `d<1000`, `d≡−1 mod 4t`, it checks small h lifts and 3,506 divisor projections including (35) against direct modular roots, two hit rows, and the analogous linear inversion and (41) at 160 single-prime markings (three positive; arbitrary primes occurring to the first power, not the asymptotic range). The coefficient in (45) is also checked with 46 further markings of higher valuation in d. These test identities only.

**What is still open.** No positive lower bound for the maximum Hardy score follows here at a prescribed prime. This is a growing-index, numerator-four test. In the exact decoder the arithmetic tie is visible in particular in `d|p+4t, d≡−1 mod 4t` in II, not merely in χ, and in the two simultaneous residues mod w and d in I. No small-factor coset argument, bounded profile or signed reflection gives a solution. The calibrations (6), (26), §10's population statements and (43) average over the input prime. The positive terms (18) and (28) are pointwise, but **neither they nor the operator estimates force a payment**. The weight construction is an obstruction to those data, not a prime counterexample or an obstruction to other uses of the arithmetic.

**First-pass lead (Assessment; pursued in §§9–14).** Work with the matched packet `g(z)=f(1/z)` in (25). Try bounding only the negative part of the *aggregate* of the remaining modular-root phases, using the identities in (19) for many different large signed squarefree kernels simultaneously. In §7.4 the isolated resonant roots are separated by the elementary norm comparison only while `|λ|(hb)²≪p`; outside that range the integers `(R²−16λ(hb)²)/p` need not vanish or have a square gap of order p. Their signs and the two real support cuts are still available. A bound that treats the two bumps independently has the misaligned falsifier of §7.5; one using just low-area moments, sign, progression data and the operator budget has the stronger true-graph erasure of §§5,7.6. Even (25) would concern eventual positivity on a particular II patch and would still require an onset and a finite check for ordinary ES.

## 9. Matched second pass: rational arcs in the **root**, not the product

The starting pin is `0fe80f33b0eb1071173b430b10d0cd1ae2e40c71`. Here is a different decomposition of exactly (17), not a change to an averaged input p. It recovers **the entire aligned coefficient in (26), at every large p≡1 (8), as a partial spectrum**. In particular it goes beyond the small signed squarefree parts from §7, which see the wrong functional of the two test shapes. It still leaves a signed tail.

### 9.1 Convention and result

Use the smooth **II** test and D,J of §7. Write `a_D=∫f(v)g(1/v) dv/v` (independent of D). The matched choice `g(v)=f(1/v)` gives the strictly positive squared Mellin L² norm. For h in `F_p` define

    A(h) = − Σ_{x≠0} χ(x) F(x)G(h²I(x)) = Σ_{z mod p} B(z)e_p(hz),
    B(z) = −√p Σ_{n≠0 mod p} χ(n) F̂(z²/n) Ĝ(n)
           − [z=0] Ĝ(0) Σ_{x≠0} χ(x)F(x).                         (27)

Here hats are the finite normalized transforms. This is (19) with the root phase `e_p(hz)` in place of `e_p(z)`: complete the square in the proof of (19) with linear term hz. At h=0 the Fourier verification in (19) has an extra term at x=0: the root expression for `Σ_z B(z)e_p(hz)` would give `A(0)−√p F(0) Σ_{n≠0} χ(n) Ĝ(n)`. It vanishes here because **F(0)=0** by support; the origin must not be dropped for an arbitrary test. Thus (27) holds at all h, and `A(1)=Z_D`. The variable z runs over **all** squarefree sectors of (17).

Let ψ be real, smooth, even, between 0 and 1, equal to 1 on `[−1/2,1/2]` and supported in `(−1,1)`. Let `H=p^.49`, `Ψ_H(s)=Σ_{j∈ℤ}ψ(H(s−j))`. For reduced a/q mod 1 including `0/1`, form

    P(a/q) = Σ_{z mod p} B(z)e_p(z) Ψ_H(z/p−a/q),   P_q=Σ_{a mod q}* P(a/q).

All arcs through `q≤p^.12` are disjoint. The **root major arcs** below use just `q≤Q=p^.0001`.

**Theorem (PROVED rel. Gauss sums, Fourier inversion, Burgess and Heath-Brown's quadratic large sieve as in `Z56_FAMDESIGN.md` §3.1).** Uniformly in the prescribed p,D, for an absolute c>0,

    Σ_{q≤Q} P_q = (3/π²) a_D Σ_{t∈J} 1/t + O(p^−c).               (28)

In fact `P(0)=(a_D/4)Σ_{t∈J}1/t+O(p^−c)` and the remaining resolved part provides the odd-prime correction. The implied constants can depend on the fixed smooth functions. No positivity or cancellation assumption on complementary arcs is made. For example, on the matched bumps at the end of §7.5, (28) alone is more than 40 times the square-product term **pointwise**, not just on a density-one set. This partial sum is not a minorant.

### 9.2 A flat-top identity to arbitrary precision

Write `W_t(d)=f(d/D)g((1+4t/p)D/d)` and

    R(d,t) = {r mod d : 4t r²≡−p mod d}.

For **every** `q≤p^.12` and reduced a/q, one has

    P(a/q) = Σ_{t∈J} Σ_{d≡−1 (4t), q|d} W_t(d)/d
                           · Σ_{r∈R(d,t)} e(a(1−r)/q) + O_A(p^−A)   (29)

for each fixed A>0. Here and below d is positive. No claim is made for unsmoothed sharp arcs.

Indeed expand the smooth window in Fourier series. The result is

    H⁻¹ Σ_{k∈ℤ} ψ̂(k/H)e(−ak/q) A(1+k),

with the real Fourier transform of ψ. Restrict to `|1+k|≤p^.493` at arbitrary power cost. Throughout this range **each** nonzero summand in the physical test for h=1+k satisfies

    d=4x−p,   e=4ty−p,   de=p+4th²,    d≡−1 mod 4t.               (30)

In fact `4xy≡h² mod p`, `p/2<de<3p`, and `4th²≪p^.996`. Thus `(de−4th²)/p` is between zero and three and ≡1 mod 4; the last congruence in (30) follows from `e≡−p mod 4t`. Conversely at any such d with `h mod d∈R(d,t)` the forced `e=(p+4th²)/d` gives integral `y=(p+e)/(4t)` in range when the weights are nonzero. We have `(d,h)=1` and `χ(x)=(p/d)=(−t/d)=−1` by reciprocity and `d≡−1 mod 4t`. (For h=0 there is no such d.) Hence `A(h)` counts, with positive weights, precisely these roots with g evaluated at `(1+4th²/p)D/d`.

Expand that g about `D/d` to any fixed order. The remainder is uniformly `O_j(p^{−.004(j+1)})` at order j; the number of terms is polynomial. Restore the k tails in each Taylor term using rapid decay. On a given progression `k≡r−1 mod d`, impose the condition by additive characters mod d. For each frequency difference `b/d−a/q`, Fourier inversion evaluates the k sum on a monomial `(1+k)^{2i}` by Ψ_H and finitely many of its derivatives. Every nonzero difference mod one lies at distance `≥1/(qd)≫p^−.485` from zero. It gives **zero**, while at the zero difference all derivatives of positive order vanish. The value there is therefore the monomial evaluated at k=0, namely 1. This gives exactly the constraint `q|d` and phase in (29), and restores the Taylor expansion at h=1. The equivalence (30) is used only on the small h range.

### 9.3 Evaluating the rational modes at one prime

There is no even q contribution to (29). For odd q put, when `(q,t)=1`,

    L_q(t)=Σ_{r∈R(q,t)} c_q(1−r),     c_q(b)=Σ_{a mod q}* e(ab/q),

and set it to zero otherwise. Use `L₁=1`. This function of period q has sup `≤q·2^{ω(q)}`. Crucially its **sum** over t mod q is `μ²(q)`: each unit r supplies exactly one t, and `Σ_r* c_q(1−r)=μ²(q)` by the two Ramanujan sums. For `q|d`, each q-root lifts uniquely on primes already in q since it is a simple root. On the other odd primes the root count is `1+(−pt/ℓ)`. Thus

    P_q = Σ_{t∈J} L_q(t) Σ_{q|d, d≡−1 (4t)} W_t(d)/d
                        · Σ_{b|d, (b,q)=1} μ²(b)(−pt/b) + O_A(p^−A). (31)

All the odd unit restrictions used here hold because d is in `[D,2D]` and coprime to 4t. We may replace `W_t(d)` by `W(d/D)=f(d/D)g(D/d)` with negligible error, by smoothness, the divisor bound and `t/p≪p^−.99`.

**Large divisors.** For `b>p^.31` put `d=q b v`; for fixed v the allowed b are in one progression mod 4t, where `(−t/b)` is fixed (the quadratic character is induced from modulus 4t), and `(p/b)=χ(b)`. On any subinterval of a dyad `b≍B≥p^.31` the sum of `μ²(b)χ(b)[(b,q)=1]` in that progression is

    ≪ (B/t) p^−.0018.                                               (32)

To check the margin, expand squarefreeness by squares `j²|b` and coprimality by `i|q, i|b`. Write `m=[j²,i]`, coprime to 4t on a nonempty class. For `m≤B/t` apply Burgess parameter 10 in the rescaled progression, giving a total

    ≪ (B/t)^.9 p^{11/400+o(1)} Σ_{j} j^−1.8,

since `m≥j²` and there are `p^{o(1)}` divisors i. For `m>B/t` use `j>√(B/(tq))`, at most `O(1)` terms per progression and `j≪√B`. Thus (32) follows from `.30/10−11/400=.0025`. Partial summation costs `O(1/(qBv))` from the smooth weight including `1/d`. Sum over v harmonically, and then t with `|L_q(t)|≤q p^{o(1)}`. The total for all `q≤Q` here is power-small.

**Shorter divisors.** For `b≤p^.31` odd and coprime to q, summing `W(d/D)/d` gives `a_D/(4tqb)+O(1/D)` by ordinary completion (one class mod `4tqb` if `(b,t)=1`; otherwise its Jacobi symbol vanishes). The total rounding cost is `≪p^{.31+.01−.36+o(1)}Q²`. For `p^.001<b≤p^.31`, dyadically `b≍B,t≍T`, apply the quadratic large sieve to get

    |Σ_{t∼T} L_q(t)/t Σ_{b∼B, (b,2q)=1} μ²(b)(−pt/b)/b|
                    ≪ q p^{o(1)} (1/√B + 1/√T).                    (33)

For details write `t=2^ε j² s`, ε=0,1 and s odd squarefree. For a fixed j the b coefficients include `(−2^ε p/b)[(j,b)=1]`; the dependence `(s/b)` is the required symbol after reciprocity, splitting the two odd classes mod 4 on each side. Their squared norm is `O(1/B)`. Apply HB Theorem 1 and Cauchy with s length `O(T/j²)` and outer coefficients `≪q p^{o(1)}/T`. The resulting bound is `≪q p^{o(1)}(1/(j²√B)+1/(j√T))`; sum j. This costs a power after multiplying by `1/q` and summing through Q. No cancellation in p was used.

For the remaining odd squarefree `b≤p^.001` coprime to q, the product `L_q(t)(t/b)` averages to zero over a period unless b=1, by CRT. The error in the harmonic t sum after removing the mean is `≪q² b p^{−.006+o(1)}` by periodicity. This is again power-small after summing with `1/(qb)` through both cutoffs. Thus the main term for q is

    (a_D/4) μ²(q)/q² Σ_{t∈J}1/t,

with absolute errors summing to `O(p^−c)` for some c>0. Sum odd q and use `∏_{ℓ odd}(1+1/ℓ²)=12/π²` to prove (28). ∎

### 9.4 What the rest must do; a cancellation **on** alignment

Write `U_D` for the complementary part of (27) at h=1 (multiply by one minus the sum of the resolved ψ windows `q≤Q`). Thus at this prime

    Z_D = (3/π²) a_D Σ_{t∈J}1/t + U_D + O(p^−c).                  (34)

When `g(v)=f(1/v)`, the coefficient is strictly positive. Off alignment it correctly vanishes, unlike (18). A sufficient goal for (25) is that `Σ_D U_D` be bounded below by minus one half the aligned term summed over D, for a fixed matched bump inside `(1.2,1.3)` as in §7.5. The comparison uses `B_p<1.32` and the Cauchy bound there. The averaging in (26) now says `Σ_D U_D=o(log² p)` in probability; it gives no pointwise estimate.

One possible route was to combine harmonics by their **common positive divisors** and keep the sign after averaging. There is an exact cancellation that prevents this immediate use of positivity. Extend the *arithmetic right hand side* of (29) to every q, grouping over primitive a; this does not assert disjointness of any more arcs. The sum of all of them gives `Z_D` exactly by Fourier inversion mod d. At a row d,t write `N=p+4t`. Its q contribution for `q|d`, before the factor `W_t(d)/d`, is

    Σ_{b|q, b|N} b μ(q/b) ∏_{ℓ|d, ℓ∤b} (1+(−pt/ℓ)),             (35)

where products indexed by ℓ use primes. Indeed expand `c_q(1−r)`. Requiring the root r to equal 1 mod b is possible locally exactly if `b|N`; every prime of b then gives a unique lift at its full exponent in d. In particular **all** the positive main contribution (28) can be paired with exact negatives: for each `b≤Q` sum (35) over `q>Q` as well. Since `d>Q`, `Σ_{b|q|d} μ(q/b)=0`, independently of the shape, positivity, other rows, and whether or not d pays. The result remains true for Mellin-positive mixtures by linearity. Terms at `Q<b<d` also cancel; only `b=d` survives. Thus simply showing a positive aligned term and bounding the rest by discarding “already represented” b is invalid. The still-live possibility is a *joint* comparison across large q, retaining dependence on d,t, not positivity of the individual b contributions.

### 9.5 Where the aligned extra mass is in the tail of (25) (PROVED)

**Large squarefree parts are essential already on these arcs.** Insert the sum of the resolved ψ windows through Q in the rightmost expansion of (17) after (19). Within it the square-product term `λ=1` is unchanged up to arbitrary power error; all other terms with `|λ|≤p^.47`, **including the axes**, together cost `O(p^−c)` for some absolute c>0. Consequently the part of `E_D` on these arcs has a pointwise formula:

    Σ_{|λ|>p^.47} Z_D[λ; resolved arcs]
       = ((3/π²) a_D − C_f C_g B_p/16) Σ_{t∈J} 1/t + O(p^−c).

For matched f supported inside `(1.2,1.3)` this is positive of order log p, even before summing D. This is a genuine piece of the previously omitted phases. It is not to be added to (28): the two decompositions overlap.

**Proof.** The axes are at z=0. Use the cutoffs of §7.2 with `.001` in place of `.005`, so `|mn|≪p^1.012`. The two roots for λ=1 are then on the flat part at 0. For every other nonzero λ in range write `mn=λv²`, v positive. A root on a resolved arc has a lift `u=qz−ap`, `|u|≤qp^.51`, after choosing the representative of a. Then

    u²−λ(qv)²=j p,            0<|j|≪q²p^.02.

Equality to zero is impossible over the integers. For fixed λ,q,j the number of possibilities for `(u,qv)` is `p^{o(1)}` uniformly: in the full integers of the quadratic field, the principal ideal of `u+qv√λ` divides `(jp)`, giving at most `τ(|jp|)²` ideal choices by prime ideal factorization. The archimedean sizes are polynomially bounded above, and below by the norm and the other embedding's upper bound. Units cost `O(log p)` by discreteness with absolute separation of real quadratic unit logarithms (integer trace and norm ±1), or at most six in imaginary fields. Each pair fixes z mod p and the frequency product with only divisor-many splittings. Thus at most `p^{.47+.02+o(1)} Q³` terms occur, of size `p^{−1/2+o(1)}` by (19),(20). This saves a power and proves the assertion. ∎

## 10. Matched only: a sharp shape-uniformity test

In this section take `f≥0` supported in `(1.2,1.3)`, `g(v)=f(1/v)`. There is a major difference between a fixed test and allowing smooth adaptive tests with very slowly growing norms. We give both sides of the distinction. The identities (18),(28) are to be understood with the very same constants `C_f C_g` and `a_D` as for the fixed test in the counterexamples below.

**Theorem (PROVED rel. §§2,7,9).**

* For any `R=o(L²)`, in prime probability and in mean, (26) holds with absolute `o(1)` error **uniformly** over the indicated matched tests with `‖f‖∞≤1, ‖f′‖∞≤R`. These may depend even on the prime. In particular the full count has positive order `L²` on that population if `∫f² dz/z` is bounded below by a positive constant. With this positive lower bound and additionally higher derivative bounds `p^{o(1)}` with uniform envelopes at every fixed order, (25) holds in probability (allowing a decrease in κ).
* Conversely fix a nonzero such smooth f with `‖f‖∞<1`. Outside `O(1/L²)` relative exceptions among the primes in question there is a **single** smooth nonnegative `f_p` supported there, for all D together, with `‖f_p‖∞≤1, ‖f_p^{(j)}‖∞≪_{j,f} L^{2j}` for every fixed j. The three numbers `C_{f_p}, C_{g_p}, ∫f_p² dz/z` are exactly the originals, `g_p(v)=f_p(1/v)`, but **every `Z_D=0`**. Both (18) and the resolved rational-arc asymptotic (28) hold with power-small errors. The same counterexample works at **every sufficiently large p≡1 (8)** with `p^{.04j}` in place of `L^{2j}` (possibly reducing the power saving).

These are *matched* counterexamples to a uniform argument, not prime misses for any fixed f. In logarithmic coordinates the full dilation autocorrelation of each such matched shape is positive definite with Fourier transform a squared modulus; this does not require the bump itself to be positive definite. No claim concerns positivity of a full dilation integral at fixed d: the sample of D in (25) is dyadic.

**Positive assertion.** Partition the fixed range of `d/D` into `B=o(L²)` equal bins with `B→∞, R/B→0`. For each bin the proof of (7) for II applies uniformly with this extra interval cut, as its completion bounds depend only on bounded variation and the dyad sizes. The center is `O(L²/B)+O(X^{−c})` by summation in u; the total centers are `O(L²)`. Thus by §2.3 the sum of mean absolute errors of these counts is `O(L√B)+o(1)` by Cauchy, using the transfer with an arbitrarily high inverse log error. This bounds the mean **supremum** of the discretized weighted discrepancies. On actual hits, replacing `f(d/D) f((d/D)/(1+4t/p))` by f squared at a bin representative costs `O(R/B+Rp^−.99)` per atom. The unweighted mean is `O(L²)`. Bin-center summation gives the integral in (26) to the same scaled accuracy, as the total harmonic rounding error is power-small. Divide by the normalization there. Under the added derivative bounds (18) holds uniformly up to a possibly reduced power: each estimate uses finitely many fixed Schwartz seminorms at any stipulated accuracy. Apply the Cauchy comparison of §7.5 with a positive lower bound on the integral. No uniformity over a choice of exceptional primes is implied.

**Counterexamples.** List the hit coordinates `d/D` in the full II rectangles of §2. Their number K is `O(L²)` on the first population by (6) and `≤p^{.01+o(1)}` always since `d|p+4t` and t is in J. Use a smooth mask between 0 and 1 that vanishes on all these coordinates and equals 1 off a union of `O(K)` intervals of total length `O(Ks)`, with j-th derivative `O_j(s^−j)`. For instance convolve the complement of the union of radius-2s neighborhoods with a smooth probability bump of radius s. Use `s=c₀/L²` on the first population with c₀ sufficiently small, `s=p^−.04` in the all-prime version. The x list already kills all hits.

For exact moment matching work in `u=log z`, writing `F₀(u)=f(e^u)` here only. The three functionals are the integrals of `F₀ e^{u/2}, F₀ e^{−u/2}, F₀²`. Their first variations are independent on the positive set of the bump: a nonzero linear combination of the two exponentials cannot agree with F₀ there and vanish at both ends of a positive component. Choose three fixed smooth variations supported inside the positive set with invertible derivative matrix. Multiply the perturbed bump by the mask. The map from the three parameters to the integrals changes by `O_f(Ks)` in every coefficient (polynomials of degree ≤2). Hence by the implicit function theorem the parameters can be chosen `O_f(Ks)` to restore all three prescribed moments. For small enough c₀ or large p the bounds, support and nonnegativity persist. This gives the claimed derivative bounds. In the first case (18),(28) continue to hold since all fixed derivative losses are at most polylogarithmic.

**Checking the all-prime version.** Write Δ for a change from the original profile. Both profiles change by `O(p^{−.03+o(1)})` in L¹. This holds also on the corresponding rescaled grids, by the interval count and mesh (`≪p^−.36` for F, `≪p^−.625` on a component of G). Thus a changed factor in (20) costs `p^{−.03+o(1)}` relative to its prefactor as an absolute bound, and requires broadening its Fourier cutoff to `p^.041` times the natural length, rather than `p^.001` sufficient for an unchanged factor. These cutoffs follow by integration by parts of sufficiently high fixed order with the derivative estimates just proved, including the aliases. The axes change by at most `p^{−.03+o(1)}` from the physical sums. For `j=1,2` changed factors the product of frequency bounds is `≪p^{1.012+.04j}`. As in §7.6 the count of pairs in `0<|λ|≤p^κ` is at most `p^{.506+.02j+κ/2+o(1)}`. By (19) the total change costs at most `p^{.006−.01j+κ/2+o(1)}`. This preserves (18) on decreasing κ if necessary.

For (28) work directly in (27) with the h sum of §9.2, no Taylor approximation of the changed functions needed. Off the removed intervals (for both f and the reciprocal reading of g) the correction is `O(p^{−.03+o(1)})`, against at most `p^{.01+o(1)}` hits per h. For each d,t, among `|h|≤p^.493` the bad real h-set is given by `d/D` or `(d/D)/(1+4th²/p)` lying in those intervals; this takes `O(K+1)` intervals by monotonicity on each half. For each root progression mod d, the integer count is bounded by the real length divided by d plus `O(K+1)`. With the weight `O(1/H)` the total rounding cost is `≪p^{o(1)}D X^.01(K+1)/H`. For each real h and t, the number of bad d is `≤D p^{−.03+o(1)}+O(K+1)`; hence the length terms cost `≪p^{.003+.01−.03+o(1)}` per arc after integration. Here root multiplicities are subpower, and for K=0 one can just keep the old test. Summing over `O(Q²)` arcs still saves a power. This proves all assertions. ∎

## 11. How tightly can we localize the positive sum about h=1?

A different attempt at the last comparison in (34), still with the **fixed matched packet**. In the exact root Fourier expansion (27), the problem is to keep positivity as the window about the first harmonic h=1 narrows. A complete period of length about D in h is easy from the root count. One can beat that resolution by more than any log power, even **on individual rows chosen at this p**. The resolution needed is one. This is a relaxation, not a way of inferring the value at h=1 from values near it.

**Theorem (PROVED rel. §9 inputs and PNT).** Let `0<σ<.098`, `0<c<σ log 2`. Fix any smooth nonzero nonnegative f supported in `(1.2,1.3)`, `g(v)=f(1/v)`. At each sufficiently large p≡1 (8) and **each D** as in §2, put

    Y = D exp(−c L/log L).

There are `≥D p^{−σ−o(1)}` distinct rows `(t,d)` with `t∈J, d≡−1 mod 4t`, such that every interval of length Y in `[−2D,2D]` contains an integer h giving a summand of `A(h)` in that row of size `≫_f 1`. All other summands are nonnegative in this range. In particular with any nonnegative smooth window positive inside `(-1,1)` and zero outside, weighting `A(h)` by that window at `(h−1)/Y` and summing gives a positive result, using **all** the phases of (27) with the corresponding Fourier weights. This does not yield positivity without the smoothing; the rows need not admit h=1.

### 11.1 Steering the CRT signs

Take `k=⌊σ L/log L⌋` distinct primes ℓ in `[L,2L]`, with product M. For independent uniform `a_ℓ∈F_ℓ^×`, consider all the points of the circle

    Σ_{ℓ|M} ±a_ℓ/ℓ.

For fixed `0<γ<1/2` and `R=2^{(1−γ)k}`, except with probability `O_γ(exp(−c_γ k))` these points come within `1/R` of **every** point, with `c_γ>0`. Here and below entire signs are chosen, never fractional weights on the target.

Indeed reserve J₀ blocks of `⌈4k/log L⌉` primes each, J₀ a sufficiently large constant depending on γ. The other `k−o(k)` primes give a probability distribution ν over the sign sums with Fourier coefficients `∏ cos(2π n a_ℓ/ℓ)`. For `0<|n|≤R²` the expected squared modulus is `≤2^{−k+o(k)}` since each ℓ not dividing n gives expectation `(ℓ−2)/(2ℓ−2)` and there are only `O(k/log L)` dividing n. Convolve with a probability tent of radius `1/(4R)`. Its squared L² norm is `O(R)` and its Fourier coefficients are `O(min(1,R²/n²))`. By Parseval the expected squared distance of the convolution from 1 is `O(R·2^{−k+o(k)}+R^{−2})`. Outside probability `O_γ(exp(−c_γ k))`, the set missing the first sumset within `1/(4R)` has measure `≤2^{−γk/3}` by Markov; it has at most `O(2^k)` components.

In each reserved block take the all-plus sum `b_j`. After removing the common translation `Σ b_j` the available shifts include every `−2b_j` by reversing one block. These shifts are independent uniform unit fractions on the respective grids of denominator the block product P, by CRT. Here `P≥exp(4k)`, `φ(P)≥P/2`. For any specified target the probability that a given shift fails is at most twice the missed measure plus `O(2^k/P)`. Apply independence and a union bound over a grid of mesh at most `1/(4R)` of size `O(R)` (take e.g. `J₀>10/γ`). The resulting net property is unchanged by restoring the common translation. This proves the assertion.

### 11.2 Choosing the steering primes at this p

Put `T=X^.006` and use `T<t≤2T`. At all but `o(T)` such t at least k primes in `[L,2L]` have `(-pt/ℓ)=1`: by PNT the number of primes there is `∼L/log L`, each split indicator has mean `1/2+o(1)`, and pair averages have the product main term with errors `O(L²/T)` by full periods. For each eligible t take the first k split primes for `M=M_t`, giving `M=p^{σ+o(1)}`; the total number of possible M is `p^{o(1)}`. Let `[a,b]⊂(1.2,1.3)` be a fixed closed interval of positive length on which f is bounded below. Look for

    d=M n,    N_t=D/M,    aN_t≤n≤bN_t,    n≡−1/M mod 4t,    (n,M)=1.

Write `ρ_t(n)=#R(n,t)` and `U=p^.001`. We claim that over eligible t and these n,

    Σ_t Σ_n ρ_t(n)/n ≫_f 1.                                      (36)

Here it is important to allow **all** units n mod M at this stage, and to justify that choosing M from the actual symbols does not bias the small divisors destructively.

Expand `ρ_t(n)=Σ_{r|n} μ²(r)(−pt/r)`. Choose `β` strictly between `.256` and `.354−σ`. For `r>p^β` argue as in (32), with `d` there replaced by n, and `n=rv`, `(v,M)=1`, `r` restricted to one class mod 4t and `(r,M)=1`. In each dyad `r≍B` use Burgess with a sufficiently large fixed parameter j, giving a power saving over `B/t` because `β−.006>1/4+1/(4j)`; the Möbius expansion costs `τ(M)` choices and `Σ_l l^{−2+2/j}` for the squares with `j>2`. The terms with lcm above `B/t` cost `O(τ(M)√B)` as in (32). Sum with harmonic weights over v and t. The large-r part is power-small.

For `r≤p^β` coprime to `2tM`, sum over n by completing the progression and using inclusion-exclusion for `(n,M)=1`. Its harmonic mass is

    (log(b/a))/(4t r) · φ(M)/M + O(τ(M)/N_t).

The rounding sum is power-small since `.006+β+σ<.36`. For `U<r≤p^β` group by the `p^{o(1)}` possible M. In (33) use the bounded weights of the t subset for that M, `q` replaced by M in the coprimality test only. Its proof gives `p^{o(1)}(1/√U+1/√T)` even summed over M. It remains to evaluate the harmonic t average of

    S_{t,M}(U) = Σ_{r≤U, (r,2M)=1} μ²(r)(−pt/r)/r.

Write `S_t` for the same sum without `(r,M)=1`. On all t the weighted sum `Σ_{T<t≤2T} S_t(U)/t=log 2+o(1)` by complete periods. For each `V≤U`, `Σ_t |S_t(V)|²/t≪1`: only pairs of equal squarefree r survive full periods, and the total completion error is `O(U²/T)`. Thus ineligible t are negligible by Cauchy. On eligible t, removing the Euler factors for M gives the exact finite convolution

    S_{t,M}(U)=Σ_{j≤U, rad(j)|M} (−1)^{Ω(j)} S_t(U/j)/j,

since all the removed prime coefficients are +1. The terms `j>1` have total absolute cost `o(1)` in harmonic t average: apply the second moment bound separately for each j and enlarge to all j supported on primes in `[L,2L]`, whose reciprocal sum excluding 1 is `O(1/log L)` by PNT. The multiplier `φ(M)/M` is uniformly `1+o(1)` and absolute first moments are bounded. This proves (36).

### 11.3 Using the actual roots

For each t and unit n modulo M, the CRT roots of `4t h²≡−p mod d` above a given root mod n have normalized positions h/d equal, up to a common translation, to the sums in §11.1. Indeed, fixing a nonzero root `r_ℓ mod ℓ`, the coefficient is `a_ℓ=r_ℓ (n M/ℓ)⁻¹ mod ℓ`. With n uniform on units mod M these coefficients are independent uniform units. Thus at most `O_γ(exp(−c_γ k))` of the unit classes are bad. In the n progression the count of bad integers is `≪_γ (N_t/t)exp(−c′_γ k)` because `N_t/t≫M` by a power and the progression step is coprime to M.

This also costs `o(1)` in (36). In the progression `Σ_n τ(n)²≪(N_t/t)log³ p`: bound by the four-factor divisor function, designate one largest coordinate `≫N_t^{1/4}≫t`, and sum the other three harmonically, using the single reduced class for the last coordinate. Now use Cauchy and `ρ_t(n)≤τ(n)`. Each remaining nonzero summand in (36) is `≤p^{σ+o(1)}/D`, proving the specified row count. Take γ small enough that `(1−γ)σ log 2>c`; then `2d/R<Y` for large p. Every stated interval contains a root representative and (30) applies. The weights on these hits are bounded below: `4th²/p=o(1)` uniformly and the bump is matched. ∎

**Limit of this step.** At most `2^{ω(d)}=p^{o(1)}` roots are available in a single row. Even optimal use of their signs cannot give a one-point net. The actual first-harmonic condition is `1∈R(d,t)`, not membership somewhere in such a shrinking arc; the large loss in spatial resolution is real. For example, on any row one can always find an integer gap of length at least `d/2^{ω(d)}−1`. This is not a claim that the gap contains 1.

## 12. Can the aligned rational data be amplified to a point?

Return to h=1 and a **fixed** matched shape. Here the exact low-denominator data are rich: one can even take all primitive harmonics of denominator `≤p^.044` **separately for every t**, not just the sum through `p^.0001` evaluated in (28). The following shows both what positive combinations buy at each t and why their arithmetic projections still leave a gap. Use the same nonzero matched f as in §11.

### 12.1 A conditional mass formula (PROVED rel. Burgess, Siegel)

Write `K=p^.044`, fix t in J, and put

    m(d) = W_t(d) ρ_t(d)/d  on  d≡−1 mod 4t,       M(q)=Σ_{q|d} m(d).

Call q admissible if all its prime factors are odd and have `χ₀(ℓ)=(−pt/ℓ)=1`. For nonadmissible q in range the mass is zero. Uniformly for admissible `q≤K²`, for some absolute δ>0,

    M(q) = (a_D/(4t)) · L_t · π(q) · (1+O_f(p^−δ)),
    L_t = Σ_{b odd} μ²(b) χ₀(b)/b = p^{o(1)},
    π(q) = 1/q · ∏_{ℓ|q} 2ℓ/(ℓ+1).                               (37)

The `p^{o(1)}` notation for the positive `L_t` includes a subpower **lower** bound. Indeed extend the symbol by zero on even arguments. The series is `L(1,χ₀)/L(2,χ₀²)` by convolution; the primitive quadratic conductor is `≤4pt`, divisible by p. Use Siegel for its lower bound (ineffective) and the elementary log upper bound; removing factors at primes of `2t` costs only `p^{o(1)}`.

To verify (37), use (31)'s inner expansion with factor `ρ_t(q)=2^{ω(q)}` instead of `L_q(t)`, cutting b at `p^.261`. The small-b rounding error relative to `1/(tq)` is `O(p^{.261+.01+.088−.36+o(1)})`. For large b the argument for (32) applies with parameter 400, since `.261−.01>1/4+1/(4·400)`; this gives a power saving over `1/(tq)` after the harmonic v sum. We are left with the series in (37) restricted to `b≤p^.261,(b,q)=1`. Its tail saves a power by Burgess on χ₀: on a dyad B split squarefreeness by squares `j²`, and exclude the imprimitive and q factors by inclusion-exclusion. For lcm m of the divisibility constraints, `m≥j²`. With parameter 100 the unweighted character cost is

    ≪ p^{o(1)} (B^.99 (4pt)^{101/40000} Σ_j j^−1.98 + √B).

Use the primitive character after rescaling, dropping zero cases; the possible conductor factor 8 is handled by splitting into four odd classes (`Z56_FAMDESIGN.md` Lemma 3.1). Division by B and geometric summation save a power. The exclusions divide `L_t` by `∏_{ℓ|q}(1+1/ℓ)`. The weight replacing `W_t` by W is harmless as in §9. This proves (37).

For instance, summing the arithmetic harmonics over `q|P` for a squarefree admissible `P≤K²` gives the **positive** mass

    Σ_d m(d) (g/ρ_t(g)) [g|p+4t],      g=(d,P),

by orthogonality. By (37) this is asymptotic to `M(1) ∏_{ℓ|P} (ℓ−1+ℓ[ℓ|p+4t])/(ℓ+1)`, even for this one t. Expand the product of the local tests `1+1_{ℓ|d}(ℓ[ℓ|p+4t]/2−1)`; the sum of absolute product-model terms divided by the product of the actual local main factors is bounded by `O(1)^{ω(P)}=p^{o(1)}`. This is a result for a coherent sum in (29), not a root at the specified label.

### 12.2 Exact erasure after conditioning on t (PROVED rel. (37))

For each t there are nonnegative multipliers `v_t(d)` on these rows that are **zero at every hit**, differ from 1 by `O(p^−.30)` on nonhits, and keep `M(q)` **exactly** for every q≤K. This keeps the arithmetic right hand side of (29) exactly for every separate a/q through K: for `q|d` with positive mass the normalized distribution of roots modulo q is uniform on `R(q,t)` by CRT and simple lifting. It does not merely keep the magnitude of the arc, or pair a positive arc with an independently variable negative one. It includes all joint products of divisibility tests whose lcm is ≤K. It does not keep the unit weight on individual d. This perturbation depends on t and is different from the smooth matched counterexample in §10.

**Proof.** Normalize m by `M(1)`. Compare the Gram matrix of columns `X_q=[q|d]/√π(q)` for admissible q≤K with that of the independent prime valuations with tails `Pr(V_ℓ≥j)=π(ℓ^j)` on admissible primes. In that model the Gram entry is `π([q,r])/√(π(q)π(r))`. Its norm is `p^{o(1)}` by Schur with weights `√π(r)`, since

    Σ_{r≤K admissible} π([q,r])/π(q) ≤ p^{o(1)} Σ_{r≤K} (q,r)/r ≤ p^{o(1)}

by grouping divisors of q. Thus (37) bounds the operator error by `p^{−δ+o(1)}`. The model's least eigenvalue is `≥p^{−o(1)}`: orthonormalize at a prime by taking

    ([V_ℓ≥j]−(π_j/π_{j−1})[V_ℓ≥j−1])/√(π_j(1−π_j/π_{j−1})),

where `π_j=π(ℓ^j)` and `π₀=1`. Products over distinct primes are orthonormal; all needed divisors stay in range. The transformation from the X columns to these has entries supported on `r|q` of size `≤p^{o(1)}√(r/q)`, by multiplication. Its norm is `p^{o(1)}` by Cauchy over `r|q` with `τ(q)` terms, then harmonic summation over `q/r`. This proves the claimed eigenvalue bound also for the actual law.

Deleted mass `Δ≤p^{−.35+o(1)}` since at fixed t the hit d divide `p+4t`, each weighs `≤p^{o(1)}/D` and `M(1)≥p^{−o(1)}/t`. The column-value vector `X(d)` has squared length `≤K p^{o(1)}` by the divisor bound. Thus deletion changes the Gram by at most `ΔK p^{o(1)}`. If G is the remaining Gram (same normalization), b the removed vector mean, add `X(d)ᵀG⁻¹ b` to 1 on the remaining rows. This corrects the missing moments exactly, at sup cost `≤ΔK p^{o(1)}≤p^{−.30}`. ∎

In particular no signed combination of the resolved arithmetic harmonics, evaluated per t with those masses and minorizing the point condition on every admissible row, can give a positive total. The witnesses for this separation are measures on **the actual rows** of this p. A proof using their exact cardinalities or correlations across different t that rule out the changed masses would be outside the separation.

## 13. Linear versus quadratic labels: isolating the resonance

Here is a second interpolation **of exactly the same fixed-p, matched h=1 sum**, and a test of comparing the two. The positive rational spectrum in §9 is specific to the quadratic interpolation: its counterpart for the linear signed interpolation is power-small even up to denominators `p^.088`. In the latter we can resolve *all* denominators, and after the cancellations the obstacle becomes a large-denominator character sum with an explicit divisor resonance. Joint exact low-denominator data in **both** interpolations, with the Salié formula itself intact, still do not force the answer.

### 13.1 Resolving all the linear harmonics (PROVED rel. Burgess)

Use the signed sum `A_lin(h)` given by (27) with `h²` replaced by h in its physical expression. Define its B by Fourier inversion. At h=1 nothing changes. Take `H=p^.8` for this interpolation only. With the smooth ψ of §9 and now **all** `q≤2D`, (29) becomes

    P_lin(a/q) = Σ_{t∈J} e(a(1+p·(4t)⁻¹)/q) Σ_{d≡−1 (4t), q|d} −χ(d) W_t(d)/d
                 + O_A(p^−A),                                        (38)

omitting t not coprime to q, and using odd q (even q give just the error). The inverse in the exponent is mod q. Indeed in §9.2 use `|h|≤p^.81`, `de=p+4th` instead, and now the single root `−p/(4t)` mod d has no automatic sign. The same Taylor argument applies since `4t|h|/p≪p^−.18` and `qd≪p^.73`. The windows are disjoint, and the sum of their arithmetic terms is **exactly** `Z_D` by inversion on each d. Thus the complement contributes `O_A(p^−A)` in this linear model. For the unsigned version simply omit the factor `−χ(d)`.

In particular with `N=p+4t` the signed sum through `q≤p^.088` costs `O(p^−δ)` for some δ>0, even summing absolute values **after** the primitive numerator sum for each q,t. That sum supplies `c_q(N)`, bounded by `(q,N)`; the d sum is `≪p^−δ′/(tq)` by Burgess on a progression of length `≫p^.262` and partial summation. Use `Σ_{q≤2D}(q,N)/q≤p^{o(1)}`. In contrast the unsigned d sum is `a_D/(4tq)+O(1/D)` for `(q,4t)=1`, by completion, so through Q it gives precisely (28) up to power-small errors: for q odd the period mean of `[q⊥t] c_q(p+4t)` is `μ²(q)/q` by the Ramanujan sum over units, and the total completion error saves a power as in §9.3 (`q⊥t` means coprime).

Consequently at the point, in the **signed** interpolation,

    Z_D = −Σ_{t∈J} Σ_{q>p^.088, (q,4t)=1} χ(q) c_q(N)/q
              · Σ_{v≡−1/q mod 4t} χ(v) W_t(qv)/v + O(p^−δ).        (39)

Here v is positive and the support cuts off q. It is not legitimate to treat the Ramanujan coefficient like a centered fluctuation independently of v: the terms with `q|N` have `c_q(N)=φ(q)` and `χ(q)=(−4t/q)`; the divisors of q meeting N are essential even otherwise. In particular extending the sum to all q and expanding `c_q` immediately gives the cancellation of all proper common divisors as in (35). Equation (39) reduces the pointwise task to a tail without any ambiguous root lifts or unresolved overlaps; it is not an estimate of that tail.

### 13.2 Joint stress test on these actual arithmetic rows (PROVED rel. §§9,12)

Let `K₁=p^.029`. For **each** p,D,t as above (p sufficiently large), there are multipliers `v_t(d)≥0` zero at every hit, `1+O(p^−.29)` elsewhere, preserving simultaneously, **exactly**:

* the arithmetic terms for each separate a/q through `K₁` in (29), (38) and its unsigned version;
* indeed the divisibility masses `M(q)` and `Σ_{q|d} W_t(d)/d [χ(d)=±1]` separately through `K₁`, always on `d≡−1 mod 4t`.

The multiplier is attached to d,t, not to the frequency, root or h. It can be applied simply by changing F for each t in the physical sum (17) to `F_t(x)=F(x)v_t(4x−p)` and leaving the t component of G untouched. Thus the finite Salié identity (19) and its use in (27) hold **exactly**, the actual arcs in the assertions above are retained up to arbitrary power error by §9.2 and §13.1, and all Z vanish. The weights on x can now depend on t and are not smooth. The change to the signed sectors of (17) is power-small in absolute summation over individual frequency pairs with `0<|λ|≤p^.17`, even **without** arc restriction; on the resolved arcs of §9 this extends to `0<|λ|≤p^.47`. Both axes as sums are retained to power accuracy as well. In particular (18),(28) and the large-kernel positive term of §9.5 all survive, with their original main terms. These are simultaneous properties, not separate countermodels.

**Proof of exact arithmetic matching.** Only negative rows need to change, since these support both hits and all rows with `ρ_t(d)>0` by reciprocity. Write μ for the probability measure proportional to `[χ(d)=−1]W_t(d)/d` and ν for the law proportional to m in §12. By the unsigned and signed d estimates above, and (37), both have the respective multiplicative divisor laws `1/q` and `π(q)` up to relative `O(p^−δ)` through `p^.088`, including the exact structural zeros. Use columns `X_q=√q [q|d]` for `(q,4t)=1`, `Y_q=[q|d]/√π(q)` for admissible q, all through `K₁`. Write X,Y as column vectors. The model matrices `G₀=E_model,μ XXᵀ` and `G₁=E_model,ν YYᵀ` and their inverses have norm `p^{o(1)}` as in §12.2 (the geometric tails `1/ℓ^j` also satisfy that proof). The rectangular model matrix `C=E_model,ν YXᵀ` has the same upper bound since the inadmissible columns vanish and the rest have only a `p^{o(1)}` rescaling.

The needed separation uses **one new prime** `K₁<ℓ<2K₁`, thus `ℓ∤2t`. In the linear **model** law the factor `V=ℓ[ℓ|d]−1` is centered; in the root **model** law its mean `c` is either `−1` or `(ℓ−1)/(ℓ+1)`, always bounded away from zero. For a common adjustment `Xᵀa + V Yᵀb` to both densities the matrix taking `(a,b)` to the changes in the means of X under μ and Y under ν is

    [ G₀    0  ]
    [ C    cG₁ ]    + O_op(p^−δ′)                                    (40)

for some δ′>0. Indeed ℓ is outside every q,r in the two lists and `ℓ[q,r]≤2K₁³<p^.088`. The factor ℓ on each error is paid by `1/ℓ` or `π(ℓ)≪1/ℓ`. For the mixed upper-right block the entrywise error is bounded by the relative error times a submatrix of `G₀` with column factors `1/√(qπ(q))≤1`. Thus all operator errors follow by nonnegative matrix comparison as in §12.2. The triangular matrix has inverse norm `p^{o(1)}`.

Delete the hits in both laws (keep the denominators). Their mass in each is `≤p^{−.35+o(1)}` as in §12.2. The matrix changes by `O(p^{−.35+o(1)} K₁²)` since `‖X‖+‖Y‖≤p^{o(1)}√K₁` and `|V|≤2K₁`. Solve the remaining system with right hand side the deleted means (norm `≤p^{−.35+o(1)}√K₁`). The displayed adjustment then costs at most `p^{−.35+o(1)} K₁²` in sup norm on nonhits, as required. Use one on all rows not involved. This proves exact matching and positivity. The factor depending on d never enters the Taylor expansion in h, so no regularity of it is required for either arc formula.

**Proof for the frequency sectors.** The change to each normalized coefficient of F at fixed t is `≪p^−.925` since the changed support has length `O(D)`, there are only `p^{o(1)}` deleted hits and the other changes are `O(p^−.29)`. Allow **all** m. Still truncate n at `p^.001 Dt` by (20). After summing the `1/t` weights the cost per frequency pair including (19) is `≪p^{−.425+o(1)}/D`. With `|mn|≪p^1.376`, there are at most `p^{(.17+1.376)/2+o(1)}` pairs in the first assertion by divisor summation. The axes as sums are immediate from the physical change and the G means and support lengths, or (19) on the m=0 axis.

On the resolved arcs for `.17` through `.40` as exponents of `|λ|`, the norm argument of §9.5 counts at most `p^{.40+.376+o(1)} Q³` terms, still enough. For `p^.40<|λ|≤p^.47`, `v≤p^.488` in `mn=λv²` (up to an absolute constant). For each λ,q and choice of square root of λ mod p all candidate pairs `(u,qv)` in §9.5 are collinear over the integers: determinants vanish mod p and have size `O(Q²p^{.51+.488})=o(p)`. The primitive direction also satisfies the congruence since all coordinates are smaller than p. Its nonzero norm is divisible by p; thus the integer multiple along it is `O(Q p^.188)` by the norm bound. This costs at most `p^{.47+.188+o(1)} Q²` terms in all. Both bounds save a power after applying the prefactor. The axes are on the single central window. ∎

## 14. A one-sided resonator entirely in the large denominators

**Strongest remaining lead.** There is an actual nonnegative pointwise minorant from large denominators in §13.1. It singles out **a prime factor shared with N**, and the rest of the harmonic comparison can then be made on very short lists. The minorant is big enough for (25) on the prime calibration; it has two unsolved inputs at a prescribed prime. Neither the bare factor supply in this very short interval nor the precision of the cofactor test should be assumed.

Fix any `0<η<.01`, and a fixed nonzero matched f as before, now supported on an interval of length ≤η in `(1.2,1.3)`. For each D,t label the primes

    ℒ(D,t) = {ℓ : D/(t X^η) < ℓ ≤ D/(t X^{η/2})}.

They exceed `X^.34`, so `ℓ²>2D` and at most one divides a given d in the patch. In (38), **either signed or unsigned**, take the arithmetic terms at denominators q divisible by some `ℓ∈ℒ(D,t)` with `ℓ|N=p+4t`, multiplying by `ℓ/(ℓ−1)`. Sum over primitive numerators and D,t. Write R for the result, B for the **unsigned** part with `q=ℓ` alone, and C for the remaining **unsigned** part `q=ℓ j, j>1`. Then

    0 ≤ R = B+C ≤ Σ_D Z_D,
    B = Σ_{D,t} Σ_{ℓ∈ℒ(D,t), ℓ|N} Σ_{v≡−1/ℓ (4t)} W_t(ℓv)/v,
    C = the same sum with extra multiplier Σ_{j|v, j>1} c_j(N).      (41)

Indeed `c_{ℓ j}(N)=(ℓ−1)c_j(N)` and `Σ_{j|v} c_j(N)=v[v|N]`. Thus R is exactly the weighted count on the rows hit with the indicated prime factor; the sign there is automatic. This is a joint selection of large q, not a rowwise positivity assertion for one q. We kept the unsigned reading for B because the sign is automatic only **after** the cofactor projection. All the selected q exceed `p^.088`, and using actual smooth arcs instead costs only arbitrary power error.

A large prime ℓ pins **at most one t**. For this t the remaining `t X^{η/2}≪v≪t X^η` run through one class, hence `O(X^η)` candidates per D, even though we are keeping the exact label h=1. In particular every remaining harmonic j in C has `j≪X^{.01+η}`. On each such list B has mass `a_D/(4t)+O_f(X^{−η/2}/t)` by harmonic summation in v. In contrast the multiplier in C is −1 at a miss and v−1 at a hit; it is **not** a small-error statement per list.

Put `H_J=Σ_{t∈J}1/t`, `M=(#D) H_J`. Two sufficient inequalities for (25) at that p are

    Σ_{D,t} (1/t) # {ℓ∈ℒ(D,t): ℓ|p+4t} ≥ η M,       C ≥ −B/2.     (42)

Indeed then `R≥(1−o(1))η a_D M/8`, while `C_f C_g B_p/16 ≤ (1.32/16) (η/1.2) a_D` by the Cauchy argument of §7.5. This would give even a positive aggregate E. The first is a supply test without any inverse-class condition on the cofactor. The second keeps the residue `−1/ℓ mod 4t` and the divisibility by factors of the *same* N; replacing that joint law by independent marginals has no justification.

### 14.1 Are these scales realistic? (PROVED in prime mean and probability, rel. §2 and PNT)

With all ranges fixed from X let

    M* = Σ_{D,t} (1/t) Σ_{ℓ∈ℒ(D,t)} 1/ℓ.

The inner sum is `log((z−η/2)/(z−η))+o(1)` with `z=log(D/t)/L`, uniformly by the prime harmonic sum, so `M*≥(1.36η+o(1)) M`. In prime probability and mean,

    B ∼ (a_D/4) M*,          R ∼ (3/π²) a_D M*,        C/B → 12/π²−1 in probability.   (43)

Thus (42) has slack, and the typical cofactor correction is positive rather than zero. This also supplies an alignment check at just the large denominators, independent of the square-kernel asymptotic.

For the first sum of (42) apply the §2.3 transfer to the centered square with center `Σ_{D,t} t⁻¹ Σ_{ℓ∈ℒ(D,t)} 1/(ℓ−1) = M*+o(1)`. Its Haar variance is power-small: different primes are independent, and for each prime different t have disjoint classes. Repetitions for the same t cost at most an extra `#D` in the diagonal estimate, which contains `1/t²`. The number of terms is `≪X^{.375+o(1)}` with the same modulus and absolute-mass budgets as in §2.3. This proves the B assertion by the per-list estimate.

For R use (7) for II with weight `W(d/D)=f(d/D)²` and the extra indicator `Σ_{ℓ∈ℒ(D,t)}[ℓ|4tu−1]`. Replacing `W_t` by W is harmless as in (26). Here is why the extra weight, though **not** of bounded variation uniformly, is allowed. The large a, b tail and diagonal arguments in §2 use only boundedness for these costs. In the truncated small-a model use `R₀=X^r` for both cutoffs in place of `X^.0005`, `0<r<min(.0005,η/4)` fixed. The same proof saves some power for each fixed η. At fixed t, the u conditions in (8) are either impossible or one class modulo `[a,b]`; ℓ is coprime to this period and to t. Therefore imposing the prime factor multiplies the weighted harmonic sum by

    w_D(t)=Σ_{ℓ∈ℒ(D,t)} 1/ℓ

up to an error `O_f(#ℒ(D,t)/D)` per t,a,b,k, by completion in u (including the factor `1/t`). Even summing in t this costs `O_f(X^{−η/2} L)` before the coefficients, which cost at most `X^{r+o(1)}`. This calculation is also valid when ℓ divides the previous pin, since the *retained* a,b are below ℓ. For completion in t the multiplier w has bounded variation: it is the difference of two monotone prime harmonic sums whose variations are bounded in this polynomial range. Thus the original local-density proof applies by partial summation, giving the center `(3/π²) a_D M*` up to power-small errors. The diagonal is `O(L²)` and the transfer is unchanged. This proves (43). ∎

### 14.2 Forcing the supply beyond a full period, but with longer cofactors (PROVED rel. PNT and §7.4's derivative test)

There is an absolute `σ∈(0,.0001)` such that at **every** large p and for each full dyad `T<t≤2T` of J,

    Σ_{T<t≤2T} (1/t) # {prime ℓ : T X^σ < ℓ ≤ T X^{2σ}, ℓ|p+4t} ≫ σ.     (44)

Here the class of possible t at each such prime is sampled over **less** than one period by a power. This is short of the medium prime range in (42). It gives an alternative minorant with its B term unconditionally of sufficient size at this p, at the price of leaving the cofactor comparison on longer lists.

**Proof.** Uniformly in `X^.006≤U≤X^.011`, on any subinterval of `[U,2U]` and in either odd class mod 4, we have for `1≤k≤X^.001`

    |Σ_{ℓ prime} e(kp/(4ℓ))| ≪ U X^−δ

for some absolute δ>0. Here are details so that the very small saving needed is explicit in principle. Use von Mangoldt weights initially. For Dirichlet convolution use the identity

    Λ = μ_≤ * log + Λ_≤ − μ_≤ * Λ_≤ * 1 + μ_> * (Λ_> * 1),

where the cut is `U^.2`, by `Λ*1=log` and `μ*1` being the convolution unit. Split odd variables into residue classes mod 4. In the first and third terms the final variable n has scale `N₀≫U^.6`, with phase `α/n` of size `≍kp/U`; use partial summation for the log. The second term is absent. In the last term split the two sides into dyads and call the larger scale `N₀≫√U`, the other `A≫U^.2`. Use Cauchy in n on the larger side, then expand the square in `a,a′≍A`. The diagonal saves a factor `1/A` against the trivial squared scale up to subpower losses. Off the diagonal the n phase is `kp(1/a−1/a′)/(4n)` of size between constant multiples of `kp/(U A)` and `kp/U`; the interval cuts intersect in an interval and coefficients outside the n sum are `X^{o(1)}`.

All the indicated single-variable sums save a fixed power against `N₀`: writing the size as `N₀^u` gives `10<u<500` for large X, and the l-th derivatives of the reciprocal phase have one sign and magnitude comparable to `N₀^{u−l}` also on fixed progressions. Apply exactly the bounded-order differencing proof of (24). Cauchy and the dyad sums thus retain a power. Prime powers of exponent ≥2 cost `O(√U log² U)` and partial summation removes the logarithm on primes. This proves the estimate.

Consequently in each odd class the absolute interval-count discrepancy of `p/(4ℓ)` mod one is `O(U X^−δ′)` by Erdős–Turán with cutoff `X^.001`, for some absolute δ′>0. Take `2σ<δ′`. Pack `≫σ L` disjoint blocks `(U,1.25U]` in the prime range of (44). In a class let `a≡p/ℓ mod 4`. Require

    {a/4−p/(4ℓ)} ∈ (1.1 T/U, 1.4 T/U).

The braces denote fractional part; the interval is inside (0,1) for large X. Multiplying by ℓ gives an **integer** t in `(T,2T]` with `ℓ|p+4t`. The total over the two classes is `≫T/L` per block by the discrepancy bound and PNT; the counts need no prime asymptotic in a growing modulus. This proves (44). ∎

Use these markings in (41) over disjoint full t dyads (omit at most one end piece), adding with weight `1/64` per prime. There are fewer than 64 marked primes per d since `d≤2X^.365` and `ℓ>X^.006`. To include prime powers, at `q=ℓ j` use `1+[ℓ∤j]/(ℓ−1)` instead of `ℓ/(ℓ−1)`. For `ℓ|N` the new coefficient times `c_{ℓ j}(N)` equals `ℓ c_j(N/ℓ)` by the prime-power formula, even for `ℓ|j`. Thus (41) holds with `N/ℓ` in C, and the additional weight and new ranges throughout. Denote the resulting sums by `R′,B′,C′`. By (44) and the harmonic estimate in v (now with much smaller rounding error),

    0 ≤ R′ = B′+C′ ≤ Σ_D Z_D,         B′ ≫ σ a_D M                   (45)

with an absolute main lower constant for p sufficiently large depending on f. Therefore for a sufficiently narrow fixed f, `C′≥−B′/2` **alone** would suffice for (25) by Cauchy as above. The available cofactor list length per mark is now of order `D/(tℓ)` before any bump cuts, not `O(X^η)`. Even on this scale the estimate needed is about the negative part of the aggregate, not a per-mark discrepancy bound.

### 14.3 A pointwise cofactor range on the forced supply (PROVED)

In fact after fixing σ sufficiently small there is an absolute `κ₁>0` such that the portion of (45) through `j≤X^{κ₁}` is

    B′ + C′[1<j≤X^{κ₁}] = (12/π²) B′ + O(X^−c)                   (46)

for some c>0 at **every** p in range. The cofactor correction starts out positive even though the t for each marking ℓ is pinned, not independent. Here is the uniformity argument.

For odd `j≤X^{κ₁}` the discrepancy assertion in §14.2 applies to `p/(4ℓ j)` with primes restricted to any individual reduced class mod `4j`, with some fixed exponent δ′>0 independent of σ and κ₁ when both are sufficiently small. Indeed first allow `j≤X^.0001` inside the single-variable derivative tests: the sizes are divided by j, progression lengths by at most `4j`, still leaving `10<u<500` for the resulting scale, since even the larger bilinear side divided by `4j` is `≫X^.0029`. The derivative comparisons on a progression follow by rescaling its variable. The power saving against the progression length is uniform before summing over residue choices. There are at most `O(j²)` such choices per bilinear or convolution piece; choose κ₁ small enough to absorb this loss before Erdős–Turán. Now decrease σ and κ₁ further so `σ,κ₁<δ′/100`.

For fixed `a mod j`, in a prime class take `bℓ≡p+4a mod 4j`. The condition `T<t≤Y≤2T, ℓ|N, t≡a mod j` counts exactly the occurrence

    {b/(4j)−p/(4ℓj)} ∈ (T/(ℓj), Y/(ℓj)].

Thus with `S=Σ_{T X^σ<ℓ≤T X^{2σ}} 1/ℓ` over primes, the count is `(Y−T)S/j+O(T X^{−δ′/7})`. To check the moving endpoints, subdivide into blocks of ratio `1+X^{−δ′/5}` and sandwich by the extreme endpoints on each. The total volume error is `O(T X^{−δ′/5} S/j)` and all discrepancies cost `≪X^{δ′/5+o(1)} j T X^{2σ−δ′}`. Partial summation inserts `1/t`, giving `(log 2) S/j+O(X^{−δ′/7})`.

For this small j, `c_j(N/ℓ)=c_j(N)`. In the v progression the extra condition `j|v` requires `(4t,j)=1`, and then the harmonic sum becomes `a_D/(4tj)+O_f(ℓ/D+t/(ptj))` by ordinary completion and the weight approximation. These errors save a power even summed over all D,t, marked primes and j with `|c_j|≤j` (at most O(1) marks per t by size). In the main term sum over a coprime to j, using `Σ_a* c_j(p+4a)=μ²(j)` as in §13.1. The preceding partial summation errors still save a power. Thus including j=1, on each dyad and D the result is `a_D (log 2) S/(4·64)` times `Σ_{j≤X^{κ₁}, j odd} μ²(j)/j²` up to power-small error. This gives (46) by the same calculation at j=1 alone and absolute convergence. ∎

**Assessment.** These are pointwise minorants, not pointwise lower bounds of positive size for the count. One remaining task is to bound `C′[j>X^{κ₁}]` below by e.g. `−B′/2` in aggregate. In fact (46) and B′ are retained to arbitrary power accuracy in the erasure of §13.2: all their parent denominators `ℓ j` are `≤p^.029`, and the countermeasure keeps even the individual t projections. Thus the positive initial correction cannot by itself justify the comparison. A concrete next experiment is to push (44) toward the first inequality of (42) *alone*, even a positive constant fraction of its right hand side for one η (narrow the bump further if needed). It asks for medium prime factors of `p+4t` at a prescribed p, not just a lower bound for its largest prime factor. If that supply is available, the second comparison remains at critical density. In the **medium-prime** version (41), even small j are **not** the low denominators in §12: their parent denominator `ℓ j` is large. An estimate of those conditional cofactor harmonics could evade the joint erasure in §13.2. Neither (42) nor (25) is established at every sufficiently large prime. No claim for ES.
