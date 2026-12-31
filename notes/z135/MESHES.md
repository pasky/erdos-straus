# MESHES — the largest prime needed in a successful period

## §0

Result A: At the same soluble primes one can set the minimum **largest prime factor** among all successful seven-chart periods `m≤p` equal to the first period f, and `J=A_min=g` for short negative HJ words, with `f>exp((log p)^κ)`, `g>exp((log p)^λ)` for any `0<κ<1/4`, `0<λ<1/3`.

Result B: For `0<κ<1/5`, at selected soluble primes, no placement of `exp((log p)^κ)`-smooth factors **and one unsplit remaining factor** pays on Y at any shift, or on X at any shift up to a fixed power of the tag product times `exp((log p)^κ)` (§4).

Label: PROVED relative to [z133 BYPASS](../z133/BYPASS.md) §§6–8 (including its §0 energy inputs, no §§1–5 sketch), [z78 WILD_ES](../z78/WILD_ES.md) §§6–6.2 (ET charts, square exclusion and moments including ET, Shiu and Pólya–Vinogradov), [z110 FREE](../z110/FREE.md) §1, [z111 BLIND](../z111/BLIND.md) §§1–3 and [STEER](../z111/STEER.md) §§2–3 (random safe path and projections), [z79 WILD_ES](../z79/WILD_ES.md) §§8,9.2–3 (digit energy, ordered squares, Landau–Page clean scales, zero-free region, Montgomery density and smoothed explicit formula), fixed-progression PNT, Mertens, reciprocity and elementary divisor bounds. B additionally uses [z128 SCARCITY](../z128/SCARCITY.md) §§1–2 (including z80 EXTREME §1 second moment); [VEER](../z134/VEER.md) §§1,6 for the interpretation. No GRH, Gallagher (G) or Dickson input for A or B. Internal only, no priority or effective onset claim.

Scope: Ordinary primes on selected dyads. Not a theorem on every pair of endpoints, every period above p, or every prescribed prime. No exclusion when the remaining factor is split in the final ratio (except the large X reserve in §4). No proof or disproof of ES.

Review: none.

Triage: A RECORD candidate (internal, cross-review owed); B BARRIER-SCOPED.

STATUS delta: Proposed addition to §1D seven-period row: “At selected `p≡1 (840)` one can even set `min_{ET hit m≤p} P⁺(m)=H_ES(p)=f>exp((log p)^κ)` jointly with `J=A_min=g>exp((log p)^λ)`, `κ<1/4,λ<1/3` positive. Signs through `(log p)^{max(3κ,2λ)}` after a fixed square prefix (shorter range than BYPASS). PROVED rel. `notes/z135/MESHES.md` §§0–3.”

|Screen|Check|
|---|---|
|F1 odd squares|The local start uses unit-square exclusion. Negative signs are forced at both endpoint primes and can be prescribed throughout a further band.|
|F2 numerator eight|The receiving shifts use division by four; the ★ at g need not have an even coefficient. No assertion about 8 at 131 or 241.|
|F3 composite zeros|The p-letter is indivisible, and the direct denominator transfer is at primes. No claim at 105 or 4545.|
|F4 restricted primes|No universal positivity or particular height at 409, 2521 or 3361. Both types are included.|

**Exit tested.** At the prescribed prime we need just one positive ratio `w≡−1 mod R` with the product of its reduced numerator and denominator dividing the actual budget. [VEER §6](../z134/VEER.md) gives both the decoder and sufficient root lists. Forcing a factor F of a shift by CRT allows `R≪F` for an integer shift (or `R≪F^C` by Linnik for a prime shift). With F exposed, one can try every tag allocation and spend the remaining number as a whole; no assumption on where the roots came from. For each R this offers at most `9 τ(F²)` signed choices, not a lower bound. B obstructs even **one** targeted hit after adapting F and R, not just a transparent coset cover (FRONTIER B4). A measures how large an individual prime the classical searches can be forced to touch. No pooled factors, class-from-sign deduction or mean-to-pointwise inference is used.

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

These exist by taking d just above `max(λ,κ)`, a just above `max(κ,d/2)` and c just above a, with `c<d`. On the clean scales of §2 any such f and g in the respective dyads starting at `exp(L^a)` and `exp(L^d)` work. They exist by fixed-progression PNT. All estimates with exponents have strict margins. We can replace the cutoff p in `P_ET` by any fixed multiple of p, counting unit hits there as well.

**Comparison.** [BYPASS §§6–8](../z133/BYPASS.md) already gives the same two exponents for `H_ES,J` jointly, and signs through a constant times log p. It does not impose `P_ET=f`: periods larger than f but composed of smaller primes are genuine other tests. [BLIND §§1–3](../z111/BLIND.md) handles smooth periods of arbitrary size on *profiles*, not actual primes tied to this smoothness cutoff. See also the square preload in [z78 §6.2](../z78/WILD_ES.md), the intermediate-period probe count in [z120 RECIPROCITY §5](../z120/RECIPROCITY.md) and the thin shift list of [z133 FALL §2](../z133/FALL.md). I found no corresponding actual-prime result here for the largest factor of all seven successful periods through p. We do **not** improve either exponent individually or keep the longer sign range. The 1/4 power ceiling for a positive-Haar-minorant proof of the ET gap still applies: excluding all `P⁺(m)≤T` through p includes excluding all `m≤T<p`, hence II2 through T. Precisely, under the fibre, pointwise minorization and transfer hypotheses of [POINTWISE_OMEGA14 Thm 4.5 / Cor. 4.6](../../POINTWISE_OMEGA14.md) as applied in z78 §6.2, `log D≫(log T)^4/log log T` is required at `log Q≤T^.05`, relative also to (G), effective Page and the fundamental lemma. This is a method ceiling, **not** arithmetic optimality.

## 2. Selecting the small conditions and the large probes

Use the clean scales U of [z79 WILD_ES §8 (4)](../z79/WILD_ES.md), `X=exp(C log U log log U)` with C sufficiently large. Choose

    max(4c,3d)<ρ<1,     T=exp(L^c),     M=exp(L^ρ),     Y=f−1.

Start with the two pins and D,P lists of [BYPASS §§7–8](../z133/BYPASS.md):

    p≡−2/3 mod f,        p≡−2 mod g;
    D:   2≤n<g,           p≡−u mod n,   u|n+1;
    P:   n=xy≥2,          p≡−x−y mod n,   1≤x,y<g,  (x,y)=1.

Keep only unit atoms with negative Jacobi sign on the odd part of n in D,P. Forbid them and every ET atom with `m≤T`, `P⁺(m)<f`. These are the **small** conditions. All periods `<f` in ET are included, but neither pin touches any forbidden ET period. There is no g factor in D or P. From BYPASS §7 and [FREE §1](../z110/FREE.md), avoidance of D,P excludes `J<g`: a reduced small fraction with one coordinate 1 gives D and one with both coordinates larger gives P since its two coordinates multiply to less than p and give the unique internal record of the HJ recursion. Reciprocity gives the sign filter. The f pin supplies II2 with `a₀=2,c₀=3,d₀=(f+1)/24`. The **other** pin supplies ★: set `u=2, v=(p+2)/g, t=(g+1)/2`, so `4|t`, `p=tuv−u−v`, `p/g=[v,t,u]` in the negative convention, and `(g/p)=(−2/g)=−1`. Thus `J=A_min=g` and `H_ES=f`. These deductions require only `p>2g²`, automatic here.

Add **probes** C for ET hits with `T<m≤M`, `P⁺(m)<f`. We will use the argument also with additional probes in §4. In all cases a probe is a single reduced residue cylinder. In particular it need not be independent of the small conditions.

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
            ≪ L (log Y′)^{O(1)} exp(−log W/log Y′)                    (4)

   by Rankin at `1/log Y′` and Mertens. Use `W=T,Y′=Y`, giving an exponential saving since `c>a`. The multiplicities of ET atoms have second harmonic moment `L^{O(1)}` by z78 §6.2, and the multiplier of `1/m` in (3) is bounded by a fixed divisor power. Apply Hölder with exponents `2,4,4` to the multiplicity, multiplier and indicator in (4). The pins do not divide these periods.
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

This minorizes full avoidance, since `A₋≤0` off A, and on A every `V_C=1`. Each `V_C` is independent of its own probe on the uniform fibre. Total mean cost is therefore `≤1.01δ ∑ x_C=o(δ)` even for overlapping probes. Hence `𝔼B₋≥.98δ`, `𝔼|B₋|≤1.02δ` for large X. Since §2 gives `log Q=o(log U)` and `log M=L^ρ=o(log U)`, each cell after multiplying by the fixed-fibre indicator has modulus `≤QMD≤U`. There is **no factor log(number of probes)** multiplying their log period.

**Transfer.** On the full finite unit group of the lcm, (5) times the fibre indicator has principal coefficient `≫δ/φ(Q)` and every coefficient `≪δ/φ(Q)` by the absolute first moment. Each primitive character induces at most one character, and the conductor divides some individual combined modulus, so is `≤U`. All cell primes are below X. The clean-scale estimate (4) of z79 §8 gives a lower bound `≫Xδ/φ(Q)` for the smooth log-weighted prime sum of this minorant, hence `≥X exp(−L^{s₁+o(1)})` surviving primes in the interval.

**Large periods.** For `M<m≤C′X`, C′ fixed, each class costs `O_{C′}(X/m)` integers in the interval. Use (4) with `W=M,Y′=Y` and Cauchy with the ET second moment to bound the number of primes with any Y-smooth hit in this range by

    X L^{O(1)} exp(−(1/2+o(1)) L^{ρ−a}).                           (6)

This is negligible: `ρ−a>s₁` by (2) and `ρ>max(4c,3d)`. Therefore no ET period `m≤p` with `P⁺(m)<f` succeeds on the remaining primes. The period f is itself prime and succeeds, so (1) follows. ∎
