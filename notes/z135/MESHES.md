# MESHES — the largest prime needed in a successful period

## §0

Result A: For `0<κ<1/4`, `0<λ<1/3`, `ε>0`, `s=max(3κ,2λ)`, on unbounded scales X, for every prime pair f,g in §1’s scale-dependent classes and dyads, at least `X exp(−(log X)^{s+ε})` primes `X<p<2X`, `p≡1 (840)` with ★ have minimum **largest prime factor** among successful seven-chart periods `m≤p` equal to the first period `f>exp((log p)^κ)`, jointly with `J=A_min=g>exp((log p)^λ)` for short negative HJ words.

Result B: For `0<κ<1/5`, `y=exp((log p)^κ)`, at selected soluble primes, no y-smooth tag product F **and one unsplit remaining factor** pay on Y at any shift, or on X at `R≤y F^B` (fixed `B≥1`), y-smooth R, or any R with `j+h=0` in (7). No S payment at y-smooth R; no X payment even with arbitrary splitting if `F≥exp((log p)^.8)`. On X and S require `R<p` (§4).

Label: PROVED relative to [z133 BYPASS](../z133/BYPASS.md) §§6–8 (including its §0 energy inputs, no §§1–5 sketch), [z78 WILD_ES](../z78/WILD_ES.md) §§6–6.2 (ET charts, square exclusion and moments including ET, Shiu and Pólya–Vinogradov), [z110 FREE](../z110/FREE.md) §1, [z111 BLIND](../z111/BLIND.md) §§1–3 and [STEER](../z111/STEER.md) §§2–3 (random safe path and projections), [z79 WILD_ES](../z79/WILD_ES.md) §§8,9.2–3 (digit energy, ordered squares, Landau–Page clean scales, zero-free region, Montgomery density and smoothed explicit formula), fixed-progression PNT, Mertens, reciprocity, Rankin’s trick and elementary divisor bounds. The deletion and square majorant of [z120 SHORTCORE §9.3](../z120/SHORTCORE.md) and [z133 FALL §4](../z133/FALL.md) are adapted in §3 with proofs. B additionally uses [z128 SCARCITY](../z128/SCARCITY.md) §§1–2 (including z80 EXTREME §1 second moment); [VEER](../z134/VEER.md) §§1,6 for the interpretation. No GRH, Gallagher (G) or Dickson input for A or B. Internal only, no priority or effective onset claim.

Scope: Ordinary primes on selected dyads. Not a theorem on every pair of endpoints, every period above p, or every prescribed prime. No exclusion when the remaining factor is split in the final ratio (except the large X reserve in §4). No proof or disproof of ES.

Review: Internal hostile cross-lab Opus, both ACCEPT-WITH-FIXES. [A](../../data/z135/xreview/REVIEW_MESHES_OPUS.md) `da05f6dc7` on `876518ae2`: §0 for A and §§1–3, including probe deletion/majorization, transfer interface and tail, 200 endpoint replays, 200,000 exponent samples and one illustration through period 3000; not B or Exit tested. [B](../../data/z135/xreview/REVIEW_MESHES_OPUSB.md) `1edb8d3c3` on `64ecc5467`: §§4–6 line by line, 23,782 X table hits (8,404 X payments), 10,332 Y and 674 S hits, 1,745 root-count tests; second check of A’s statement, comparison, probe interface and (6), not A’s fibre details, energy constants, transfer or endpoint proof. Imported results checked at interfaces only, not re-derived. No priority check or asymptotic-scale numerics. Review fixes not separately audited.

Triage: A RECORD refinement (internal); B BARRIER-SCOPED (merge with B4 / FRONTIER §4 item 17, [LONGSHOT_PIGEONHOLE Thm 2.2](../../LONGSHOT_PIGEONHOLE.md)).

STATUS delta: At most one clause in the existing §1D BYPASS row, combined with EVERY if promoted: “even with `min_{ET hit m≤p} P⁺(m)=H_ES(p)=f` (z135 MESHES §§0–3, PROVED rel. §0, Opus-reviewed; signs only through `(log p)^{max(3κ,2λ)}` instead of BYPASS’s `c log p`).”

|Screen|Check|
|---|---|
|F1 odd squares|The local start uses unit-square exclusion. Negative signs are forced at both endpoint primes and can be prescribed throughout a further band.|
|F2 numerator eight|The receiving shifts use division by four; the ★ at g need not have an even coefficient. No assertion about 8 at 131 or 241.|
|F3 composite zeros|The p-letter is indivisible, and the direct denominator transfer is at primes. No claim at 105 or 4545.|
|F4 restricted primes|No universal positivity or particular height at 409, 2521 or 3361. Both types are included.|

**Exit tested.** At the prescribed prime we need just one positive ratio `w≡−1 mod R` with the product of its reduced numerator and denominator dividing the actual budget. [VEER §6](../z134/VEER.md) gives both the decoder and sufficient root lists. Forcing a factor F coprime to p by CRT allows `R≪F` for an integer shift (or `R≪F^C` by Linnik for a prime shift), subject separately to any upper cutoff on R. With F exposed, one can try every tag allocation and spend the remaining number as a whole; no assumption on where the roots came from. For each R this offers at most `9 τ(F²)` signed choices, not a lower bound. At the selected primes B obstructs even **one** targeted hit after adapting y-smooth F and R, with the remaining cofactor as one block, for all Y and on X at `R<p` with `R≤yF^B` or y-smooth R. Compare [LONGSHOT_PIGEONHOLE Thm 2.2](../../LONGSHOT_PIGEONHOLE.md) (FRONTIER B4): that excludes coset covers, not individual hits, but on a positive proportion and allowing all primes below R. For `R>y`, tags with a prime in `(y,R)` are transparent there but not allowed here. A measures how large an individual prime the classical searches can be forced to touch. No pooled factors, class-from-sign deduction or mean-to-pointwise inference is used.

## 1. The joint record (A)

Use the seven reduced residue tests with *actual* period m of [z78 WILD_ES §6](../z78/WILD_ES.md), splitting roots and allowing both orientations. Write `H_ES(p)` for the least successful period and

    P_ET(p) = min { P⁺(m) : a test of period m≤p succeeds },

where `P⁺` is the largest prime factor. Empty minima are infinite. A test here is membership in the indicated unit atom. Up to p these hits reconstruct solutions by the defining table; `m=p` cannot give a unit hit. Use J as in [z133 BYPASS §7](../z133/BYPASS.md): the least `max(U,V)` over positive fractions giving `a≡U/V mod p`, `1≤a<p`, `(a/p)=−1`, with `p/a` of Hirzebruch–Jung length at most three (ceiling Euclidean algorithm). `A_min` is the least such integer a of length exactly three.

**Theorem A.** Fix the positive κ, λ above, `s=max(3κ,2λ)` and any `ε>0`. For arbitrarily large X, put `L=log X`. There are primes `f≡−1 (24), g≡7 (8)` such that at least

    X exp(−L^{s+ε})

primes `X<p<2X`, `p≡1 (840)`, have a ★ solution and

    P_ET(p)=H_ES(p)=f>exp((log p)^κ),      J(p)=A_min(p)=g>exp((log p)^λ).      (1)

At primes q through a sufficiently large absolute b require `(q/p)=+1`. The signs for `b<q≤(log p)^s` may be prescribed arbitrarily (one prescription through `(log(2X))^s`, the count **per** prescription). In particular one may fix any sufficiently large prime as least nonresidue.

More precisely choose exponents

    κ<a<c<1/4,    max(c,λ)<d<min(1/3,2a),    s₁=max(3c,2d)<s+ε.        (2)

These exist by taking d just above `max(λ,κ)`, a just above `max(κ,d/2)` and c just above a, with `c<d`. We retain `d<2a` to stay within BYPASS’s `log g≤(log f)²` interface; this is not claimed necessary. On the clean scales of §2 any such f and g in the respective dyads starting at `exp(L^a)` and `exp(L^d)` work. They exist by fixed-progression PNT. All estimates with exponents have strict margins. We can replace the cutoff p in `P_ET` by any fixed multiple of p, counting unit hits there as well.

**Comparison.** [BYPASS §§6–8](../z133/BYPASS.md) already gives the same two exponents for `H_ES,J` jointly, and signs through a constant times log p. It does not impose `P_ET=f`: periods larger than f but composed of smaller primes are genuine other tests. For example, at BYPASS’s `p=5806081` the first hit is 23, yet 539 succeeds with `P⁺(539)=11` (EVIDENCE: [Opus A §1.2](../../data/z135/xreview/REVIEW_MESHES_OPUS.md), BYPASS enumerator through period 3000 only). [BLIND §§1–3](../z111/BLIND.md) handles smooth periods of arbitrary size on *profiles*, not actual primes tied to this smoothness cutoff. For related rarity estimates see [z81 GEOM_COMB §7](../z81/GEOM_COMB.md) on smooth gaps and [z128 SCARCITY §2](../z128/SCARCITY.md) on planted alphabets. Here the new step is the deletion relative to δ for probes up to M, not the smooth-number estimate. See also the square preload in [z78 §6.2](../z78/WILD_ES.md), the intermediate-period probe count in [z120 RECIPROCITY §5](../z120/RECIPROCITY.md) and the thin shift list of [z133 FALL §2](../z133/FALL.md). I found no corresponding actual-prime result here for the largest factor of all seven successful periods through p. We do **not** improve either exponent individually or keep the longer sign range. The 1/4 power ceiling for a positive-Haar-minorant proof of the ET gap still applies: excluding all `P⁺(m)≤T` through p includes excluding all `m≤T<p`, hence II2 through T. Precisely, under the fibre, pointwise minorization and transfer hypotheses of [POINTWISE_OMEGA14 Thm 4.5 / Cor. 4.6](../../POINTWISE_OMEGA14.md) as applied in z78 §6.2, `log D≫(log T)^4/log log T` is required at `log Q≤T^.05`, relative also to (G), effective Page and the fundamental lemma. This is a method ceiling, **not** arithmetic optimality.

## 2. Selecting the small conditions and the large probes

Use the clean scales U of [z79 WILD_ES §8 (4)](../z79/WILD_ES.md), `X=exp(C log U log log U)` with C sufficiently large. Choose

    max(4c,3d)<ρ<1,     T=exp(L^c),     M=exp(L^ρ),     Y=f−1.

Start with the two pins and D,P lists of [BYPASS §§7–8](../z133/BYPASS.md):

    p≡−2/3 mod f,        p≡−2 mod g;
    D:   2≤n<g,           p≡−u mod n,   u|n+1;
    P:   n=xy≥2,          p≡−x−y mod n,   1≤x,y<g,  (x,y)=1.

Keep only unit atoms with negative Jacobi sign on the odd part of n in D,P. Forbid them and every ET atom with `m≤T`, `P⁺(m)<f`. These are the **small** conditions. All periods `<f` in ET are included, but neither pin touches any forbidden ET period. There is no g factor in D or P. From BYPASS §7 and [FREE §1](../z110/FREE.md), avoidance of D,P excludes `J<g`: a reduced small fraction with one coordinate 1 gives D and one with both coordinates larger gives P since its two coordinates multiply to less than p and give the unique internal record of the HJ recursion. Reciprocity gives the sign filter. The f pin supplies II2 with `a₀=2,c₀=3,d₀=(f+1)/24`. The **other** pin supplies ★: set `u=2, v=(p+2)/g, t=(g+1)/2`, so `4|t`, `p=tuv−u−v`, `p/g=[v,t,u]` in the negative convention, and `(g/p)=(−2/g)=−1`. Thus `J=A_min=g` and `H_ES=f`. These deductions require only `p>2g²`, automatic here.

Add **probes** C for ET hits with `T<m≤M`, `P⁺(m)<f`. We will use the argument also with additional probes in §4. In all cases a probe is a single reduced residue cylinder. In particular it need not be independent of the small conditions.

|Notation here|Translation to BYPASS §§6–8|
|---|---|
|`L=log X`, `M=exp(L^ρ)`|Our input log and probe limit; BYPASS’s L,M are `log f,log g`.|
|`Y₀=L^K`, `η`, `Y=f−1`|First two correspond to BYPASS’s Y,ρ (path cutoff, load bound); our Y is the smoothness bound.|
|`a,c,d` in (2)|Scale exponents, not ET coordinates or the mass exponent in BYPASS (10).|

**Fibre estimates.** Here are the adaptations of BYPASS §8; we need the costs *before* thickening the fixed modulus or appending its terminal auxiliary prime. Set `β=1+1/log L`, `η=(3/4)log β`, `Y₀=L^K` with K large fixed. The free digits on a uniform fibre are independent (first digit if free uniform on units).

1. Draw full coordinates through `Y₀` by the safe path of BYPASS §8 (11) for the union of ET and D,P, with the initial square block and `1 mod 840`, then good branches respecting the requested signs. Its proof uses [BLIND §§2–3](../z111/BLIND.md) with no unit square in the lists and polylogarithmic harmonic moments. These still hold: we truncated ET by a subset, with z78 §6.2's bounds through T; D,P are unchanged. Any prescription on a modulus n supported through `Y₀` has probability `≪8^{ω(n)}/φ(n)`. The pins are both above `Y₀`.
2. For every projection to initial digits of this same path, an atom E with j still constrained primes and conditional probability P has `β^j P≤Z_E`, where before applying pins

       Z_E = β^{ω(m)}/φ(m) · ∏_{q^v∥m, q≤Y₀} ∑_{i=0}^v φ(q^i) [path agrees with E mod q^i].

   Its expectation is at most

       C_b β^{ω(m)} ∏_{q^v∥m, q≤Y₀}(1+8v) / φ(m).                   (3)

   At each path prime the clipped fixed prefix length is one of the summands. This works also for probes. For each pin dividing m discard incompatible atoms and multiply the envelope for the rest by that prime minus one, fixing only its first digit.
3. For small ET and D,P atoms BYPASS (12) bounds the respective expected sums of envelopes times `1+log m_{Y₀}` by `L^{3c+o(1)}` and `L^{2d+o(1)}`, with `m_{Y₀}` the smooth part. Here and below `o(1)` in these projection costs can be read as an arbitrarily small fixed power, within the strict margins. Indeed use log sizes `L^c, 2 log g` in (10)–(12), comparable on a log-log scale; (3)'s multiplier of `1/m` with the extra log weight has each fixed harmonic moment through `exp t` at most `t^{1+o(1)}` for these two t by the same Euler products. The only f-multiples are in D,P. The compatible ones have unpinned harmonic mass `≪(log g)²/f²` by BYPASS §7: in D both divisors of `n+1` in its split occupy classes of least representatives `≫f`; in P one coordinate is divisible by f, the other `2/3 mod f`. Hence the pinned expected envelope sum over them is `≪ L^{O(1)}/√f` by (12)'s Hölder estimate, even with our log weight. For the other atoms the expected sum over `q>Y₀` of squared total envelope loads is `≪_K L^{C₀}/Y₀` as in BYPASS (13), with `C₀` independent of K: compatible prescriptions cost the overlap `gcd(m_{Y₀},n_{Y₀})`, and one sums over common large-prime multiples using the same harmonic moments. Choose `K>C₀+10`, also large enough for the signs.
4. For the ET probes the sum of (3) is `o(1)`. Indeed, for any `W>1` and `Y′→∞`,

       ∑_{m≤X³: ∃r|m, r≥W, P⁺(r)≤Y′} 1/m
            ≤ (1+3L) ∑_{r≥W, P⁺(r)≤Y′} 1/r
            ≪ L (log Y′)^{O(1)} exp(−log W/log Y′)                    (4-R)

   by Rankin at `1/log Y′` and Mertens. Use `W=T,Y′=Y`, giving an exponential saving since `c>a`. By z78 §6.2 the ET multiplicities have second harmonic moment `L^{O(1)}` uniformly through any fixed power of X: its cutoff is arbitrary, so take `X³` here, in (6) and in §4 fact 1. The multiplier of `1/m` in (3) is `≪_b τ(m)^{O(1)} log L` by Mertens. Apply Hölder with exponents `2,4,4` to the multiplicity, multiplier and indicator in (4-R). The pins do not divide these periods.
5. Thus Markov permits one path satisfying the two small-list mass bounds up to constants, combined small load `≤η` at every prime above `Y₀` (use `η/2` for f-multiples and for the rest), and total probe envelope `o(1)`. Include in this step any additional probes of total expected pinned envelope `o(1)`. Fix the two pins, initial digits of 840, the squares and first digits for prescribed signs, costing `O(L^s+log g)` in log modulus. Whenever a prime through `Y₀` has current **small** live incident load `>η`, fix one further digit there along the path. Additional log cost is at most `η^{-1}` times the sum of pinned small envelopes weighted by `log m_{Y₀}`. This terminates as in BYPASS §8, with no small atom deterministic true by path safety and the f-multiple estimate. On the resulting uniform fibre of modulus Q write `x_E=β^{j(E)} Pr(E)` and let S,W be sums of `x_E, x_E log m_E` over small atoms only. Thus

       log Q + S ≤ L^{s₁+o(1)},      W ≤ L^{max(4c,3d)+o(1)},      ∑_{probes C} x_C=o(1).

   Every prime's incident small load is `≤η`. The heavy steps were charged uniformly over projections, not by resampling the chosen digits.

## 3. Paying for the extra exclusions at their own periods

Let A indicate avoidance of the small atoms on this fibre, `δ=𝔼A≥exp(−4S/3)` by the weighted local lemma in [BYPASS §6](../z133/BYPASS.md). Its ordered-square minorant `A₋≤A` has mean `≥.99δ` and cell moduli at most D with

    log D ≪ W + L_* log(2N+2) = o(log U),

where `L_*=O(L^d)` bounds the small log periods and `log(2N+2)=O(L^d)` for their count N by (10) there. We need also an upper estimate **relative to δ**, not just an absolute small exceptional fraction.

For **each** probe C drop every small atom sharing a free prime with C, as in the deletion device of [z120 SHORTCORE §9.3](../z120/SHORTCORE.md). Write `A_C` for the resulting avoidance indicator. Its mean `δ_C` is at most `δ β^{j(C)}`: deleting weight w costs `exp(4w/3)` by the local lemma, and `w≤η j(C)`. Use a separate square majorant `V_C` on these remaining primes, with

    V_C≥A_C,   𝔼V_C≤1.01δ_C,

at the same log level bound. Explicitly apply BYPASS §6 to the subfamily (all hypotheses still hold, and both W,N can only decrease). In its notation set `V_C=(1−∑ I_j u_j)²` as in [z133 FALL §4](../z133/FALL.md). On avoidance this equals one; elsewhere `∑ I_j G_j=1` for the exact previous-avoidance indicators. By the truncation following BYPASS (7), the mean excess is at most `N′∑ Pr(I_j=1) 𝔼[(G_j−u_j)²|I_j=1]≤.01δ_C`, with N′ the remaining count. An empty subfamily uses 1. The square uses at most two atom and two truncation cells. The multiscale estimate is important: replacing W by `L_* S` could exceed the level budget when `3c+d>1`.

Now use just

    B₋ = A₋ − ∑_{probes C} 1_C V_C.                                  (5)

This minorizes full avoidance, since `A₋≤0` off A, and on A every `V_C=1`. Each `V_C` is independent of its own probe on the uniform fibre. Total mean cost is therefore `≤1.01δ ∑ x_C=o(δ)` even for overlapping probes. Hence `𝔼B₋≥.98δ` for large X. Since `A₋≤A`, `𝔼|A₋|≤𝔼A+𝔼(A−A₋)≤1.01δ`; adding the probe cost gives `𝔼|B₋|≤1.02δ`. Since §2 gives `log Q=o(log U)` and `log M=L^ρ=o(log U)`, each cell after multiplying by the fixed-fibre indicator has modulus `≤QMD≤U`. There is **no factor log(number of probes)** multiplying their log period.

**Transfer.** On the full finite unit group of the lcm, (5) times the fibre indicator has principal coefficient `≫δ/φ(Q)` and every coefficient `≪δ/φ(Q)` by the absolute first moment. Each primitive character induces at most one character, and the conductor divides some individual combined modulus, so is `≤U`. All cell primes are below X. The clean-scale estimate (4) of z79 §8 gives a lower bound `≫Xδ/φ(Q)` for the smooth log-weighted prime sum of this minorant, hence `≥X exp(−L^{s₁+o(1)})` surviving primes in the interval.

**Large periods.** For `M<m≤C′X`, C′ fixed, each class costs `O_{C′}(X/m)` integers in the interval. Use (4-R) with `W=M,Y′=Y` and Cauchy with the ET second moment to bound the number of primes with any Y-smooth hit in this range by

    X L^{O(1)} exp(−(1/2+o(1)) L^{ρ−a}).                           (6)

This is negligible: `ρ−a>s₁` by (2) and `ρ>max(4c,3d)`. Therefore no ET period `m≤p` with `P⁺(m)<f` succeeds on the remaining primes. The period f is itself prime and succeeds, so (1) follows. ∎

## 4. All allocations of smooth tags and one remaining block (B)

**Theorem B.** Fix `B≥1`, `0<κ<1/5`, `ε>0`; set `y=exp((log p)^κ)`. We may choose the primes in A with `λ=κ` and (2) satisfying `c<1/5`, `d<.30` (hence `s₁<.60`). At least `X exp(−L^{3κ+ε})` of them, with the same sign prescription and endpoints, satisfy the following simultaneous exclusions. Use positive `R≡3 mod 4`. In X take `R<p`, `N=(p+R)/4`; in Y take **any R**, `N=(pR+1)/4`.

* At each such shift take **any y-smooth** `F|N` (1 allowed), and `D=N/F`. There is no hit

      p^j D^h u/v ≡ −1 mod R,     uv|F,    j,h∈{−1,0,1},              (7)

  on Y (`j=0`), or on X if `R≤y F^B` **or** R is y-smooth. On X the exclusion also holds at **all R** if `j+h=0`. On S there is no payment when `R<p` is y-smooth, without restricting the factors of `(R+1)/4`.
* On X at **all R**, if `F≥exp((log p)^.8)`, even splitting D arbitrarily cannot pay there.

All variables in (7) other than j,h are positive integers. D has just one digit, either sign or unused. No primitivity or coprimality with F is required of D. At `R≤y`, on both X and Y, one may take F to be the entire smooth part. A payment must then use at least two prime occurrences above y with different digits in `−1,0,1`, counting multiplicities. This includes payments by disjoint VEER lists whenever the final ratio has the stated one-block form, regardless of earlier labels, credit or orientation.

**Arithmetic resources.** Put `Z₀=exp(L^.8)` and write `Y_f=f−1` for the smoothness bound Y of §2. Here D is the cofactor in (7), not the minorant level. Three facts are needed on the same population:

1. We may exclude Y_f-smooth **ET periods** up to `X Z₀^5` in §3. Here `Y_f>y`. For `X<m≤XZ₀^5` the cost per atom is `O(Z₀^5 X/m)` and (4-R) with `W=X,Y′=Y_f` gives after Cauchy a saving `exp(−(1/2+o(1))L^{1−a})`. This absorbs `Z₀^5` and the population cost since `1−a>.8`.
2. No p-free denominator `x≤p` of any solution can have a Y_f-smooth divisor ≥Z₀. Indeed by (4-R) or the union over multiples with the same Rankin estimate, the set of such candidate x through `2X` has size `≪X L^{O(1)} exp(−log Z₀/log Y_f)`. [SCARCITY §§1–2](../z128/SCARCITY.md) counts possible primes per x by a function with second moment `≪X L^{O(1)}`. Cauchy costs at most `X exp(−Ω(L^{.8−a}))` primes, negligible as `.8−a>.60`. This proves the second exclusion: the X slot is `x=N<p` and a hit by arbitrary signed divisors of `pN` completes it. We may thus always take `F<Z₀` when treating a putative X hit, not when treating Y.
3. For the X cases with `j+h≠0` we need the extra probes below. Their use does not depend on first having selected a particular prime in §3: they are added **at** §2 step 5. All absolute deletions in §§3–6 are made after that joint selection.

The `κ<1/5` restriction comes from this proof, not an arithmetic ceiling. With `Z₀=exp(L^ζ)`, fact 1 asks for `ζ<1−a`, whereas fact 2 asks for `ζ−a>s₁>3κ`; together these require `5κ<1`.

## 5. Direct and static shifts

Invert (7) as needed so `h=0,1`, taking `j≥0` if `h=0`. Put `G=F/(uv)`. All factors of N are units mod R; in X p also is. Here are the X conditions after eliminating D by `4N≡p mod R`, in addition to `p≡−R mod 4F`. The last columns refer to the z78 table.

|`(h,j)`|R divides|row|ordinary period|
|---|---|---|---|
|`(0,0)`|`u+v`|II1|`4uv`|
|`(1,−1)`|`4Gv²+1`|I1|`4Gv`|
|`(0,1)`|`pu+v`|I2|`4uvR`|
|`(1,0)`|`p+4Gv²`|II3|`4GvR`|
|`(1,1)`|`p²+4Gv²`|I3|`4GvR`|

Indeed multiply by `4Gv` after clearing v when `h=1`, cancelling p when `j=−1`. For II3, `p+4Gv²+R=4Gv(Du+v)` is a multiple of `4GvR`. All required classes are reduced since `R<p`, `F|N<p` and `(R,4F)=1`. This gives the first two exclusions at any R by §4 fact 1. It also covers y-smooth R in all rows since `4FR≤8XZ₀`.

Now suppose `R≤y F^B`. Put `H=exp(L^{(κ+a)/2})`. If `F<H`, every period in the table is `<f` eventually, so it is already excluded. Otherwise enlarge y to `Y′=exp(2 L^κ)` in the remaining three rows. Use **all** `H≤F<Z₀` with `P⁺(F)≤Y′` and `R≤Y′ F^B`; the larger period `m=4FR` is `≤M` since `log(4FR)≤log 4+2L^κ+(B+1)L^.8<L^ρ` (choose `ρ>.8` in §2). Split the displayed restrictions and `p≡−R mod 4F` into unit classes at m, with `(4F,R)=1`. Their multiplicity at m is at most `τ(m)^{O(1)}`: all factor allocations are bounded by divisor powers and the last quadratic has at most `2^{ω(R)}` unit roots by oddness. These are the extra probes.

For clarity the pins could now divide R, though neither divides F. Overestimate the cost of the pins by `r=∏_{q∈{f,g}, q|m} q`. By (3), `m/φ(m)≤2^{ω(m)}≤τ(m)` and the multiplicity bound the total expected pinned envelope costs at most a constant times

    ∑_m r τ(m)^C / m

with the sum restricted as above and some fixed C. Partition by `r∈{1,f,g,fg}` and set `n=m/r`. Even with higher pin powers, `τ(m)≤4τ(n)` and n still has the smooth divisor F. Thus (4-R) with `W=H,Y′=exp(2L^κ)` and Cauchy against ordinary harmonic divisor moments give `o(1)`. This verifies fact 3 and deals with X. Finally on S write `(R+1)/4=Auv`, `R|u+pv` as in VEER §6 (without p the sum cannot reach R). Then `R=4Auv−1` and `R|p+4Au²`, so II2 at period R is excluded if R is y-smooth.

## 6. Inverse shifts with no upper bound on R

A Y hit of (7) gives positive ET data

    4abd=pR+1,          a+b=cR,

with **at least two of a,b,d y-smooth**. Indeed for `h=0` take arms `u,v`, multiplier `GD`, and for `h=1` take arms `Du,v`, multiplier G. Relabel local variables freely in this section, unrelated to the exponents and endpoint primes above. Divide both arms and c by the gcd of the arms (a unit mod R) and multiply d by its square. This preserves the two-smooth condition since at least one arm was smooth. Now take `a≤b`, `(a,b)=1`, so `(c,b)=1` too. Write

    x=acd,   k=4x−p,   kR=4da²+1,   kb=pa+c.                      (8)

Here `k≡3 mod 4` is positive and `p/4<x≤p/2+1/(2R)<p` since `4x=(p+1/R)(a+b)/b`. The triple `acd,bcd,pabd` solves ES by substitution. Thus every y-smooth member of `a,c,d` is `<Z₀` by §4 fact 2. At either arm t we have period `4td` in I1 (`4tcd−p` divides `4dt²+1`), and `4ab` in I4. These are unit hits even for large periods, since `p∤abd` by `4abd=pR+1`.

If a,d are smooth then `4ad<4Z₀²`, impossible. If a,b are smooth then `b≤pa` by `k≥3` and `c≤2b`, so `4ab≤8XZ₀²`, again impossible by §4 fact 1. We are left with b,d smooth, `d<Z₀` and

    4bd>XZ₀^5.

This really is the unbounded slot: the I1 period at b may exceed p, so an argument only for `m≤p` would not finish.

**Switch to the small arm.** Since `acd≤2X`, we have `R≥b/c≫a Z₀^5`, hence `k≪a/Z₀^4` by (8). Take a divisor `Z₀≤q≤Z₀ Y′≤Z₀²` of b supported through `Y′=exp(2 L^κ)` by multiplying prime occurrences until crossing Z₀. In dyadic boxes of a,c,d,k with lower endpoints A,C,D,K, we have `ACD≍X`, `kq≤A` for large X. For each c,d,k and each q as above count a by

    kq | 4cd a²−ka+c,     Δ=k²−16dc²≠0.                              (9)

Indeed the expression equals kb, so this uses the **product**, not the lcm, even if k and q overlap. The discriminant is nonzero by odd k. We have `(c,q)=1` by `q|b` and primitivity, and `(cd,k)=1` since `p=4acd−k` is prime and `acd<p`. Consequently `(k,Δ)=1`. The number of roots in (9) is at most `2^{ω(kq)} √gcd(q,Δ)`: at an odd prime away from d complete the square and use the square-root count modulo prime powers (extract the common square power first); at primes dividing `2d` the linear coefficient is a unit and the simple root lifts uniquely. Count in the interval for a by `O(A/(kq))` per class.

Uniformly in c,d,k of polynomial size, with `θ=1/log Y′`,

    ∑_{q≥Z₀, P⁺(q)≤Y′} 2^{ω(q)} √gcd(q,Δ) / q
        ≪ exp(−θ log Z₀ + O(√L+log L)) ≪ exp(−Ω(L^{.8−κ})).             (10)

Indeed Rankin gives the first negative term, and the Euler factors at primes l through Y′ cost `1+O(1/l)` away from Δ, `1+O(1/√l)` on Δ by geometric series and `l^θ≤e`. Finitely many small l contribute a bounded factor since `θ→0` (take `θ≤1/4`). There are `O(L)` distinct bad primes, whose inverse square roots sum to `O(√L)` by comparison with the first integers. This proves (10). Summing k with weight `2^{ω(k)}/k` costs only log powers. Thus each box costs `≪ACD L^{O(1)} exp(−Ω(L^{.8−κ}))` possible primes; the data determine p. The `O(L⁴)` boxes do not matter as `.8−κ>.60>s₁`. This proves B. ∎

**Gap at prescribed p.** Even putting many actual negative-character primes into the tag set cannot make (7) universal. For example prescribe all signs negative above the fixed b through `L^{3κ}` and take F to be the product of those primes. Then `F=p^{o(1)}`, all its letters are y-smooth, and the least positive `R≡−p` or `−1/p mod 4F` on X or Y respectively really buys them all at `R<4F<p`. One must allow a non-smooth tag, a split of the remaining cofactor, or on X a sufficiently remote non-smooth shift with `j+h≠0`. A simple example of this last freedom is `F=1`, `R|p+1`, where (7) can hold using just p. Neither the selection of primes above nor the two-digit necessity forces a usable split at a given p. In particular these results do not contradict the availability of many lifts in [z127 BANK §8](../z127/BANK.md), or address all possible VEER dependencies.
