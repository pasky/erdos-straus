## §0
Result: At fixed p quaternion differences can recover all divisors; product conservation and transfers between two factored endpoints can force individual Type I solutions but do not establish the needed input at every p. Label: PROVED (rel. two squares and Dirichlet; §3 quantitative corollary also Gauss and Siegel; §§6–7 elementary except Dirichlet supply; §§9–10 simultaneous negative-digit count rel. Burgess, Mertens and Hall–Tenenbaum/Granville–Soundararajan; §§11–15 algebra elementary including reciprocity); EVIDENCE §§5,8,10,13,15
Scope: Ordinary positive denominators, fixed hard prime p; §§6–8 give a sufficient sign-selective Type I criterion at variable prime windows; §§9–10 supply Θ(H) actual negative divisors within relative H/(p+H) of Type I moduli but not the final payment. §§11–12 extract balanced solutions from two exact tests on the supplied data, with a gap to remaining lifts. §§14–15 switch sides of an OVERLAP chain. No lower bound for ES or a fixed line at all p.
Review: cross-model R1 (`data/z88/xreview/REVIEW_EXTRACT_OPUS.md`, f7999a0af; §5 evidence clarified); cross-model R1b (`data/z88/xreview/REVIEW_EXTRACT_R1B_OPUS.md`, d2352dd90, W1 clarified); cross-model R2a (`data/z88/xreview/REVIEW_EXTRACT_R2_OPUS.md`, aaad83ff1); cross-model R2b (`data/z88/xreview/REVIEW_EXTRACT_R2B_OPUS.md`, c1cbb963c, §§11–13; optional V>0 clarification added); cross-model R3 (`data/z88/xreview/REVIEW_EXTRACT_R3_OPUS.md`, a08681078) for §§14–15. See §15 for replay scope.
Triage: NULL
STATUS delta: none

# Extracting a factor by rotating one quaternion

## 1. Initial screen

Keep p in the six Mordell classes. The exact gap transcript of `notes/z83/ES_JUGULAR.md` §6 has
`H=p−1−(p−r(r+1))²` with `r=⌊√p⌋`. So even after varying the four-square answer the resulting six-square representations have **two fixed coordinates**. There is no reason to carry them both. I tried replacing this with the entire three-square orbit of `P=ep`, e a positive level, and the nonlinear operation gcd of norms of differences. This needs actual integer representations, not an arbitrary selection oracle for Lagrange in a scalar PID. It is not the supersingular algebra of `QUATERNION_ES.md` §§2–3. It attacks K5 of `notes/z84/GEOM_LATTICE.md` §8 by free rotation of the pure quaternion, rather than factoring one norm by advice.

B1: use an unbounded set of representations and levels. B2: seek a gcd `G≡−1 mod 4ef` of `M=1+4f²P` (positive e,f). B3–4: bound multiplicity, including the losses from repeated gcd's, not just the number of representations. No signed collision or universal coset cover suffices. B5: Jacobi sign must be negative; the sphere alone is blind to squares. B6: no average over p. Also no pooling across shifts, relaxation transport or genus-to-class inference.

## 2. A collision with a built-in upper cutoff (elementary)

Write `S={u∈ℤ³: u·u=P}`, `R=|S|`. For distinct u,v put

    D=(P−u·v)/2=|u−v|²/4,    G=gcd(M,4D).

D can be a half-integer. In particular `1≤G≤2P<M`, since M is odd and `2D≤2P`. This avoids the ubiquitous fake collision at the full modulus. If `G≡−1 mod 4ef`, so also `M/G≡−1`, put

    b=(G+1)/(4ef), d=(M/G+1)/(4ef).

Then `pf+b+d=4efbd` and the three positive integers `ebd, pefb, pefd` give ES by multiplication (`GEOM_LATTICE` Thm 1). In particular there is no condition on how the **other** factors of M split. The single-line issue remains: this is Type II only.

**Pair lemma.** For any A dividing M the number of ordered distinct pairs with `A|G` is at least

    R²/ψ(A) − R,      ψ(A)=A∏_{ℓ|A}(1+1/ℓ).

Indeed at each `ℓ^a∥A`, represent Hamilton's i,j by `[0,1;−1,0]`, `[x,y;y,−x]` respectively with `x²+y²=−1`. A solution mod ℓ exists by intersection of the two sets of `(ℓ+1)/2` residues, and lifts at a nonzero coordinate. These matrices anticommute and square to −1, so determinant on their quaternion span is norm (verify by multiplication). For pure u the matrix `1+2fu` has determinant M and trace 2; some entry is a unit. Thus its image is a direct summand line over `ℤ/ℓ^a` by elementary operations. There are `ℓ^a+ℓ^{a−1}` such lines by counting primitive vectors modulo unit scaling. Equal images imply determinant zero for `2f(u−v)`, hence `A|G` on agreeing at every component. Cauchy on the product of the line sets, deleting the R diagonals, proves the bound. The converse is not needed (a collision need not have the same handedness at each prime).

In particular if `ψ(A)<R` and `Aℓ>2P` for every prime `ℓ|M/A`, there is an actual pair with `G=A`. This applies in particular to a prime cofactor. This is only an extraction statement; the hypothesis does **not** give the residue of A.

A first crude upper bound per ordered output `(e,f,b,d)` is `R²`, at most `P^{1+o(1)}` by slicing at one coordinate and the two-square divisor bound. This already shows what a large representation count can hide. The remaining step would need to control which **exact** gcd's occur, not just divisibility. Without the class condition the pair lemma is true at squares and for numerator eight as well.

## 3. Multiplicity by gluing, and an attempted descent

For §§3–4 take `e=1`, `p≡1 (4)` prime. Set `x=p−u·v`, so `G=gcd(M,x)`. For `0<x<2p`, `x≠p`, the number of ordered pairs at x is exactly

    24 r(x) r(2p−x),     r(n)=∑_{d|n} χ_{−4p}(d).                 (1)

In particular **at any exact gcd A>1 there are at most `p^{1+o(1)}/A` ordered pairs**. This uses the ordinary divisor bound, and the two omitted values x=p,2p only have gcd 1. Together with §2 this gives a useful quantitative extraction: for any fixed ε>0 and sufficiently large p, if `1<A|M`, `A≤p^{1/2−ε}` and `M/A` has no prime divisor below `p^ε`, then at least `p^{1−o(1)}/A` pairs give *exactly* A. Indeed `R=p^{1/2+o(1)}` by Gauss's three-square class number formula and Siegel's lower bound, `ψ(A)=A p^{o(1)}`, and the pairs with `Aℓ|G` for any such ℓ cost `≪p^{1+o(1)}/(Aℓ)` by the same count. Only `O(1/ε)` primes with `Aℓ≤2p` matter (use `M≤p^{O(1)}` here, e.g. `f≤p`; this range is imposed for the quantitative extraction). Ineffective and not a supply of A. The pair height cutoff, in contrast to §2's elementary version, need not exclude all multiples.

**Proof of (1)** (classical binary-by-ternary representation formula type; no priority claim). Give an abstract rank-two lattice L the Gram matrix with diagonals p and off-diagonal `p−x`. Its determinant `Δ=x(2p−x)` is coprime to p. Its dual quotient is cyclic of order Δ, generated by the first dual vector whose norm is `p/Δ`. An embedding into the standard integer lattice of rank three has a saturation of index m over L. The latter is determined by the unique subgroup of order m, integral exactly when `m²|Δ`, by pairing the generator times `Δ/m` with itself. Put `D=Δ/m²`. The saturated lattice has cyclic dual quotient of order D with generator of norm `p/D` (multiply the initial dual generator by m).

Its primitive perpendicular in the ambient unimodular lattice has rank one. The ambient lattice between the orthogonal sum and its dual corresponds to a subgroup of the product of the dual quotients. It injects into each quotient, by primitivity of both summands. Its order squared equals the product of their orders, by determinant, so both orders are D and the subgroup is the graph of an isomorphism reversing the pairings modulo 1. Conversely every such graph gives an integral unimodular positive lattice. In rank three it is standard: Minkowski on the ball of radius just below √2 gives a unit vector, then repeat in the orthogonal complement. With perpendicular generator of norm D the graph choices are exactly `z²≡−p mod D`; the root is automatically a unit. Each graph gives 48 isometries to the standard lattice, counting an embedded ordered pair with *both* choices of sign on the primitive perpendicular generator, hence multiplier 24.

Summing the root count over `m²|Δ` is multiplicative in Δ. For odd primes ℓ it contributes one plus the exponent at split primes, and the indicator of even exponent at inert primes (Hensel lifting). At 2 it contributes 1, since `−p≡3 mod 4`. This gives `r(Δ)=r(x)r(2p−x)` since their gcd has no odd prime factor. This is a fixed-p identity, not an independence assumption.

**First failed descent.** I tried to use the whole collection of rotations to force smaller missing gcd's: if `A|G` rather than `G=A`, pass to another representation with the same A-line but a different ancillary line. Consider the actual Mordell prime `p=55609`, `f=732`, `A=2927`, `M/A=40719695`. It has the positive triple

    (13907, 40705788, 566095393716).

Every nondiagonal difference with `A|G` gives **14635=5A**, not A. The cofactor of A is above the difference cutoff. However at sphere `|u|²=|v|²=9p`, keeping M unchanged, **10848** ordered pairs have this exact gcd A. This led to the next test.

## 4. Can bounded square dilations recover the class?

At dilation h use `|u|²=|v|²=h²p` and still `G=gcd(M,|u−v|²)`. For an extraction keep only proper divisors. No factor of h has been added to the denominators. In fact one can make **any finite number of distinct genuine marked outputs invisible simultaneously to all bounded dilations**, on an infinite prime progression, but variable dilation can extract every divisor. Neither statement is an ES no-go.

**Loss (relative to Dirichlet).** Fix H and any finite list of distinct primes `k≡3 mod 4`, `k>7`. In any prescribed Mordell class impose `p≡−4 mod k` for all of them. Then

    A=(p+4)/k=4f−1,  b=1,  d=(p+k)/4,  f=(d+1)/k,
    M=4f²p+1=A(4fd−1).

These are actual Type II triples `d,pf,pfd`, distinct for sufficiently large p by the first coordinate. For every k, `h≤H` and `1≤j<2h²k` choose a fresh large prime ℓ with `−j(2h²k−j)` nonsquare modulo ℓ; e.g. use Dirichlet at `−1 mod 4j(2h²k−j)` and quadratic reciprocity. Impose

    ℓ ∥ (2h²k−j)A−8h² = 2h²p−jA.

This selects a nonempty residue choice mod ℓ² with `p≡4j/(2h²k−j)` nonzero mod ℓ and `A≠0 mod ℓ`. All restrictions thus admit infinitely many primes by CRT and Dirichlet. A nondiagonal collision divisible by A must have `h²p−u·v=jA` in the indicated range. But over the field mod ℓ, `u+v` is isotropic and perpendicular to `u−v`, whose norm squared is `2jA≡4h²p`. The binary complement is anisotropic since `−p` is nonsquare mod ℓ (determinant square class p). Thus `u+v≡0 mod ℓ`, contradicting the exact valuation of `|u+v|²=2(2h²p−jA)`. The other factor `4fd−1` exceeds `2H²p` for sufficiently large p. This even kills divisibility rather than just exactness for the indicated outputs; it does not kill other solutions at the same p.

**Recovery (elementary, relative to Fermat two squares for the initial vector).** For every `1<A<M`, `A|M`, some `h≤A² M^{o(1)}`, `(h,M)=1`, gives exact G=A. (The unmarked divisor 1 is also possible by the same construction with `q₀=0`, A=1.) In particular listing these differences can actually extract the entire divisor set without an oracle for its prime factorization. The proof uses A in establishing coverage; the enumeration need not know A.

Fix a pure integral quaternion y of norm p. For a pure q write `Q(q)=|q×y|²=p|q|²−(q·y)²`. Take integer t and `h=t²+|q|²`, `u=h y`, `v=(t+q)y(t−q)`. Both have squared length `h²p`, and `|u−v|²=4h Q(q)` by quaternion multiplication. At each prime ℓ dividing M, y is nonisotropic and the form on its perpendicular plane splits since `−p` is a square (`4f²p≡−1`). Thus Q has a nonsingular zero mod ℓ. For primes dividing A lift one such zero to its exact prime-power component of A by the nonsingular derivative, and combine to `q₀ mod A`, coordinates bounded by A. In `q=q₀+A n`, the polynomial `Q(q)/A` on three integer arguments n is integral and nonzero mod every ℓ dividing M: linear with nonzero derivative for `ℓ|A`, otherwise a translated quadratic of rank two. Choose n of size `M^{o(1)}` avoiding all zeros, and choose t of size `M^{o(1)}` avoiding `t²+|q|²≡0` at those primes. This proves the claim.

Here the avoidance uses no prime distribution theorem: specialize the variables one by one preserving a nonzero polynomial mod each prime, by retaining a nonzero coefficient in the remaining variables. This forbids at most two values at each ℓ, all odd. In an interval of length L inclusion-exclusion leaves at least `L·3^{−ω(M)}−3^{ω(M)}` choices, so `L=2·9^{ω(M)}=M^{o(1)}` suffices.

The recovery is not a class selector. In fact starting from a chosen class of q to force `A≡−1 mod 4f` before the gcd is taken would require controlling the class **after removing the coprime cofactor** of `Q(q)`. I have no such control. The scale of the lifting search should not be confused with the number of different witnesses: for each h the trivial pair bound is `(h²p)^{1+o(1)}` per marked output; at h=1 the sharper count (1) applies.

## 5. Checks and remaining question

`ulimit -v 1000000; timeout 60 uv run --offline --no-project python scripts/z88_extract.py` (single-lane evidence). Direct sphere pairs vs (1) at 13 small primes including 409, 577, 3361, 5569, omitting only the diagonal, antipodal and orthogonal bins. Direct pair enumeration for the 55609 loss and rescue. Every reported denominator row checked by exact fractions. The panel test in `data/z58/screens` is **only** the decoded divisor test at `e=1,1≤f≤8`, not a census of G.

| screen | result |
|---|---|
| F1 odd squares | For a hit `A≡−1 mod 4ef`, `−ep` is a square mod A, whereas `(−e/A)=−1` by reciprocity. Thus `(p/A)=−1`; impossible at squares. This sign does not come from abundance of representations. |
| F2 numerator 8 | At `e=1` the normalized level is `gcd(b,d)²`, not necessarily odd. The decoder allows odd normalized level rather than imposing even level as required for 8 (`GEOM_LATTICE` §4); at 11,17,131,241 no all-even triple can occur. The 12 R₈ zeros all pass the bounded e=1 divisor test, not a result about 8/p. |
| F3 composites | 232/285 pass that bounded test. No representation count at composite p inferred from (1), and 4545 lacks strict Type II. |
| F4 primes | 11/14 star zeros and 32/38 G-star zeros pass that bounded test. 3361 already defeats the whole e=1 line. At `p=37=6²+1` the same line fails. For these two claims only the updated script additionally scans through f=p: `p=4bd−(b+d)/f≥2bd≥b+d≥f`. Independent full check in R1 review §4. No lower bound for near squares follows. |

**Gap and next attack.** A way to change the class *inside* the gcd, not just realize known marked levels, is missing. In the next attack try an independent nonpolynomial primitive on the complementary Type I side, where e itself rather than a factor of M has to be a nonresidue. The two sides need not have the same least level.

## 6. R1b: conserving the product while stripping negative factors

Here the input is the **actual prime factorization** of `X=(ps+1)/4`, with `s≡3 mod 4` prime, `p≡1 mod 8` prime. The modulus s can vary with p. This uses the opposite face from §2. No pair of lifts of `−p,−1/p` and no minimal unpaid cofactor (`notes/z86/CARRY.md` §5) are involved. Instead use the neutral total product on this face to force **one** class even when unconstrained adverse negative letters would fail, including at the same seed. Compare the signed-letter machinery in `notes/z84/BUDGET_MULTI.md` §2 and the three-mark argument of `notes/z83/ES_JUGULAR.md` §2. Nothing depends on a search depth under GRH or a theorem on prescribed c kernels; no priority claim.

For every prime factor r of X, `(r/s)=(r/p)` by `ps≡−1 mod r` and reciprocity, also for 2 since `2|X` requires `s≡7 mod 8`. The total is positive since `X≡1/4 mod s`. Choose a positive seed P dividing X made of any number of positive-character prime occurrences. In `H=(𝔽_s^×)²`, of odd order h, form

    D={u/v : uv | P},    T=H∖D,    w=1/(4P),    B=T ∩ (w/T).

All products and divisions of sets in H here are modulo s; in `uv|P` the two inputs are actual positive integers. D is symmetric, with no sign ambiguity. Write m for the number of negative prime occurrences in X, counted with multiplicity (necessarily even).

**Conservation test (elementary).** If `m≥2|B|+2`, then ES holds, by a Type I solution. In particular with `|B|=1`, even when the single-letter test and the unrestricted four-letter guarantee both fail, detecting **three** negative prime occurrences guarantees at least four. With `B=∅`, detecting one guarantees at least two.

*Proof and extraction.* Group `X/P` into m negative integers, putting leftover positives into one of them. Write their residue classes as `−a_i`, with `a_i∈H`, so `∏a_i=w`. If an odd subset product of the a's lies in D, correct it by the inverse paid ratio. Removing the minus signs in the notation (that is, taking the original positive integers corresponding to the chosen negative letters) gives actual `bt|X`, `b/t≡−1 mod s`. If two ordinary subset products of opposite parities coincide in H, cancel their common indices and take the ratio of the two remaining integer products; this gives the same conclusion without P. With `d=(b+t)/s`, `e=X/(bt)`, use

    ebd,  etd,  pX.

They are positive integers and their reciprocal sum is `(ps+1)/(pX)=4/p`. Only the last is a multiple of p: `p∤X` and `b+t≤bt+1≤X+1<ps`.

Suppose neither extraction ever works. Then every odd subset product lies in T, as does its complementary product (m is even). Hence all lie in B, **not merely in T**. After the first j entries let `E_j,O_j` be the sets of even and odd subset products in H. They are disjoint, and the next step adjoins `a O_j` to `E_j`, `a E_j` to `O_j`. At least one set grows: otherwise both are invariant under `a²`, hence under a since h is odd, contradicting disjointness. Thus `|E_{m−1}|+|O_{m−1}|≥m` and `|O_m|≥max(|E_{m−1}|,|O_{m−1}|)≥m/2`. This contradicts the hypothesis. Retaining one subset per residue and parity in these updates recovers an actual split. No count of representations as distinct ES solutions is needed.

**Adaptive pairing.** One can first spend any disjoint pairs of negative occurrences as positive seeds. P includes these pairs; m must then count only the *remaining* negatives, and D can use each pair as an indivisible positive axis, not its individual negative members. The proof uses only the product constraint on the remaining letters. In particular with `m₀` initial negatives and any candidate seed, test a new pair of normalized classes `a,b` by replacing `D` by `D·{1,ab,(ab)⁻¹}`, `w` by `w/(ab)`, subtracting 2 from the current count, and recomputing B. This is a genuine gain in the test margin precisely when B loses at least two elements. It is not a descent theorem: if all pairs have product 1, for example, no such gain is possible.

## 7. A family of half-size seeds for every large prime `3 mod 8` (elementary)

For every prime `s=8j+3≥19`, `h=4j+1`, there is an explicit list of at most `⌈log₃(2j+1)⌉+1` positive residue letters for P with

    |D|=2j+1,  |B|≤1,

while **four arbitrary negative letters** do *not* guarantee a hit on this seed. This uses the class of `∏a_i`, not just parity. It does not assert that every p has a row carrying the list. The logarithm is within one letter of optimal for the small-hole condition: `|B|≤1` implies `|D|≥(h−1)/2=2j` and D is symmetric of odd cardinality, while n occurrences give at most `3^n` ratios.

*Construction.* Let `g=h/ord_s(4)`, `u=(h−g)/2`. Choose a generator z of H with `z^u=4`; this is possible since `(h,u)=g` (units mod h surject onto units mod `h/g`). Choose `c∈{2j−1,2j}` so `b=c−u≡j mod 2`. Then `|b|≤j` since `1≤g≤h/3`. We realize the exponent interval `[−j,j]` for D and total seed exponent b. Put `R=(j+|b|)/2`. Starting with radius 0, at radius r append weight `min(2r+1,R−r)` until reaching R. Each update gives the full new signed interval without gaps. Its sign for the total is the sign of b (take + if zero). Append weight `j−R` of opposite sign if nonzero. This is at most R and fills the last interval. Use the corresponding powers of z as the seed. The untruncated growth is `r↦3r+1`, proving the length bound.

Now `w=z^{−c}`, T has exponent interval `[j+1,3j]` and is symmetric. Its intersection with its translate by `−c` has size `2j−c≤1`. On the other hand, four copies of the negative letter `−z^{2j}` with no constraint on their product miss: an odd signed selection leaves exponent `±2j` or `±6j`, all in T. One cannot silently use these as an adverse assignment on the arithmetic face.

**Arithmetic supply with moving supports, not an all-prime supply** (rel. Dirichlet). For any such s and any finite L, require `p≡1 mod 840L`. Choose distinct odd primes outside `840Ls` in the positive seed classes and three more in arbitrary negative classes mod s. Impose `p≡−1/s` modulo each by CRT. There are infinitely many such primes p, all with the required actual factors, hence the split. This can be done at arbitrarily large s and with all prescribed factors above any preassigned bound. For fixed prescribed factors this is just a congruence family; in particular this argument does **not** make a passage from thin families or from any p-average. At an arbitrary fixed p the subgroup and B tests use whatever positive factors are actually present.

## 8. Sharpness and pressure tests

At `s=19, P=23²`,

    D={1,4,5,6,16}, T={7,9,11,17}, w=11, B={7}.

Four unconstrained negatives in class `−9` miss, but the conservation test wins at m≥4. At `p=31486449409` (289 mod 840), `X=23²·31²·67·4391`. Every actual hit uses **three** negative occurrences after cancellation and at least one 23; in particular no single negative plus the full positive budget suffices. One split `b=2077, t=2322839` gives the positive triple `(7878650868,8811188013276,4709133357839074746437)`. In contrast `p=18080329` (169 mod 840) gives `X=23²·31·5237` with the two negatives both `−7`; all ratios miss. Thus the strict `>` at this seed is necessary. A near-square positive example is `p=2761152²+25=7623960367129`, `X=23²·13²·89·1931·2357`, where 2357 goes into the negative block as a positive correction. Near-square misses of the test do not imply any ES failure: already for `m²+1` the 23² seed cannot occur at 19 since `m²≡5 mod 23` would be required.

**Pairing without a positive prime.** At `p=25979661214249` (169 mod 840) the row at 19 has `X=13²·31⁴·67·11801`, eight negatives and no positives. Without pairing, `D={1}`, `B=H∖{1,1/4}` has size 7 and `8≤14`. Spend two pairs `13·31≡4`, recovering the 23² calculation, `4>2`. One split using these indivisible pairs has `b=2077, t=1916588609`. Not a claim that pairing is necessary to find a solution by other tests.

Replay: `ulimit -v 1000000; timeout 60 uv run --offline --no-project python -m scripts.z88_extract_strip`. Single-lane evidence: trial primality, actual factorizations, all signed ratios at the first three rows and all grouped ratios at the fourth, exact fractions for all hits, construction checks through s<10000. The general claims do not rely on that scan.

| R1b screen | outcome |
|---|---|
| F1 | At `p=n²` odd every factor of X is positive mod s by the same reciprocity, hence m=0. |
| F2 | `4X=ps+1` supplies the exact w and the denominator identity. For `s=19` at `p≡1 (8)`, X is odd, so this output cannot halve. No rule for 8/11, 8/17, 8/131, 8/241 or for R₈. |
| F3–4 | Prime scope, distinct from the (★), G-star and full Type II tests in §5. No positivity claim on these lines or on a prescribed row. Actual hit and miss in Mordell classes above. |

**Gap (B1–6).** The tie here is to actual ratios mod s at the exact X, not a class of a recovered norm. The test removes knowledge of the individual negative residues only by keeping their **whole complementary product**. This still spends an opaque cofactor and a substantial positive seed, not a refutation of B4. B3 and B6: no multiplicity-to-existence step, no averaged input in the criterion. I cannot force a positive seed with sufficiently small B and enough negatives for one of the moving s at an arbitrary prime. A next attack would have to exploit the individual classes to tolerate much larger holes, not postulate uniform supply of these seeds.

## 9. R2a: simultaneous supply of negative digits at fixed p

Context for §§9–10 (landing-page metadata relayed by the main GPT assistant, overlap not audited, no dependency, novelty or priority claim): Alderliefste `2612.00589v2` on prescribed-c kernel concentration; Murakami `2612.00768v1` on Type II search depth under GRH. Here the rows are Type I and the count concerns marked divisors, not solved inputs or a GRH search bound.

New target: supply an **actual divisor just below the modulus**, then strip its small deficit using the other factors. Use **all** `s≡3 mod 4` now, not just primes. Write `X_s=(ps+1)/4`. Call q negative if `(q/p)=−1`. For any negative `q|X_s` with `0<q<s≤p`, put `a=s−q` (digit), `B=(pa+1)/q` (cost). Then

    B≡3 mod 4,    (B/p)=−1,    Y=(p+B)/4,    X_s=qY,
    4aY=Bs−1,     a/s = B/(p+B) − 1/(s(p+B)).                  (2)

In particular the required *negative sign* is already on an explicitly factored side of the right size; q need not be prime. There is no positive seed assumption. The other factor Y is also negative. Under the all-miss hypothesis `a∤Y`, since otherwise `q+a=s` pays directly in the Type I decoder of §6.

**Supply, elementary.** For `1≤H`, `(H+1)³<p`, there are exactly

    #{B≤H: B≡3 mod 4, (B/p)=−1}

*distinct rows* with such a digit of cost ≤H, one digit each. Equivalently require `a/s≤H/(p+H)`. For every such B take the least positive `a≡−1/p mod B`, set `q=(pa+1)/B` and `s=q+a`. Then `s=(a(p+B)+1)/B≤p` by `a≤B−1`, and (2) holds. Conversely (2) and `s≤p` give `a<B`, forcing the construction. For different B the reduced fractions `a/B` are separated by at least `1/H²`, but `s=p(a/B)+a+1/B`, so no two rows coincide. Finally `a/s≤H/(p+H)` gives `q≥sp/(p+H)` and `B=(pa+1)/q≤H+(1+H/p)/s<H+1`, proving the relative cutoff claim.

**Rigidity of the simultaneous misses (elementary).** On each supplied row, consider a split `bt|X_s`, `s|b+t`. If `a∤Y`, every divisor Q of q allocated entirely to one of b, t or the unused part `X_s/(bt)` has complementary factor `C=q/Q` satisfying

    s ≤ C² + C⁴ B²/4.                                            (3)

In particular a prime q permits no rescue in the row outside the direct payment `a|Y`. For a cost much smaller than `p^{1/3}`, (3) forces the use of a genuinely growing factor of the negative letter itself, not just some divisors of Y, to improve on the direct test.

*Proof.* If Q is unused, rename b as r, with `CY=e r t` and `t≤r` by interchange. Then `te≤2CY/s<CB/(2a)`, and `4aert=C(Bs−1)` with `r≡−t mod s` implies `s|4aet²−C`. This is nonzero: equality gives `a|C|q`, hence `a=1`, excluded. Its absolute value is at most `max(C,C² B²/a)`. If `C≥2` this is bounded by the right side of (3); if `C=1`, `4aet²−1≤B²<s` by the size of p, impossible.

If Q is used, interchange so `b=Qr`, `CY=ert`. Multiplying `Qr+t≡0` by C gives `ar≡Ct mod s`. Equality over the integers implies `a|t`, hence `a|Y` by coprimality with q, excluded. If `ar>Ct` then `et≤aCY/s<CB/4` and `s|4et²+1` by (2), using `(C,s)=1`. If `ar<Ct`, then `er≤C²Y/s<C² B/(4a)` and `s|4a²er²+C²`. Both give (3). Finally `s≥p/B>B²+1` rules out C=1.

## 10. Simultaneous size, pressure on an actual miss

**Theorem (relative to Burgess, Mertens and the Granville–Soundararajan spectrum theorem).** Fix `1/(4√exp(1))<α<1/3`, `H=⌊p^α⌋`. For every sufficiently large Mordell prime p, a set of `Θ_α(H)` different rows `s≤p` has a negative divisor at relative deficit at most `H/(p+H)`. This order of magnitude is sharp by the exact supply in §9, and holds for *every* such p, not in prime probability. Their digits a take `H p^{−o(1)}` distinct values since a given a permits only divisors of `pa+1` as B. The *relative* error is about `p^(α−1)` per row at the upper end; the absolute digit need **not** be 1.

If **all direct tests** `a|Y` miss on those rows, any remaining solution in them must break the following barrier on the known negative q: its occurrences must be distributed among `b,t,X_s/(bt)` so each bin's complementary product of q occurrences is `≫p^{(1−3α)/4}`. This is (3), since `s≥p/B`, `C≥1`. In fact on all but `o(H)` supplied rows the bound improves to **`C≥p^{(1−2α)/4−o(1)}`**: take `V=max_{n≤pH+1} τ(n)=p^{o(1)}` tending to infinity. At most `H/V` rows have `a≤H/V²` by the same multiplicity bound. Else `s≥p a/B≥p/V²`, giving the improvement. This applies to every allocation, even for primes shared with Y. In particular leaving one arbitrary large cofactor of q intact and using only smaller total corrections than this bound cannot rescue any of these simultaneous misses, even spending every prime power of Y. No claim is made that a small relative deficit actually implies ES.

*Proof of size.* Here are details to get a positive proportion rather than just the least nonresidue bound. Write `χ=(·/p)`, `Z=H/3`, choose `β` strictly between `1/(4√exp(1))` and α, and `γ>1/4` with `β<γ<β√exp(1)` and `γ<1`. By Burgess on integers up to `p^γ`, a fraction `1/2+o(1)` are negative. Each has a negative prime factor. By Mertens the sum of reciprocals of primes between `p^β` and `p^γ` is `log(γ/β)+o(1)<1/2−c` for some c>0. Hence `L=∑_{ℓ≤p^β, χ(ℓ)=−1}1/ℓ≥c`. By the Hall–Tenenbaum lower bound (1991, δ₁; also recovered by Granville–Soundararajan on the spectrum of multiplicative functions; real `[-1,1]`, lower endpoint greater than `−0.7`), at least a fixed proportion of integers through `Z/ℓ` are positive for χ, uniformly for these ℓ: these cutoffs tend uniformly to infinity and there are no zeros. Counting `n=ℓm≤Z` with `χ(m)=1`,

    ∑_{n≤Z, χ(n)=−1} ω₋(n) ≫ ZL,   ∑_{n≤Z} ω₋(n)² ≤ Z(L+L²),

where ω₋ counts distinct primes in this sum. The second bound is by expanding divisibility. Cauchy gives `≫_α Z` negative integers. Remove multiples of a sufficiently large **fixed** power of 2 at a loss of at most half, strip powers of 2 from the rest and multiply by 3 if necessary to get class 3 mod 4. Both 2 and 3 are positive, so this gives `≫_α H` admissible B by bounded multiplicity. Apply (2).

**A local version with requested factors, at fixed p.** For `1/4<α<1/3`, `0<ε<α−1/4`, and **any** integer `1≤D≤H/p^{1/4+ε}`, one can request `D|Y` in advance: impose `B≡−p mod 4D` and take `H/2<B≤H`. Burgess on the interval of progression indices gives `(1+o(1))H/(16D)` such negative B (factor out `χ(4D)` and shift by the residue times the modular inverse of `4D`), uniformly. This supplies prescribed prime factors **and** the actual negative digit at once without asking for a universal positive covering seed. With `D=lcm(1,…,w)` permitted, any simultaneous direct miss there forces `a∤D`, so at least one prime power of a is larger than w. This does not put all prime powers of a into the paid factors, the missing direction.

**Can the same Y fix a different row?** If `b t | Y` and `t≡ab mod B`, then `Y=e b t` and `z=(p t+b)/B` is integral. Put `s′=(4e t²+1)/B` (integral since `4Y≡p`, `(b,B)=1`). Then `b s′=z+t`, `X_{s′}=e t z`. Thus `z,t` split the new row. The original direct test is `b=1,t=a`. This explains why simultaneous Type I failure would require *all* Y-ratios to avoid the digit mod B, stronger than not dividing Y. The different-row observation is the usual Type I criterion, not a proof of supply of the final ratio. It is not affected by (3), which is at s only.

**Tests (EVIDENCE).** `ulimit -v 1000000; timeout 60 uv run --offline --no-project python -m scripts.z88_extract_digits` compares the construction to an independent direct scan of all s and short deficits for `(p,H)=(1801,11),(3049,12),(15241,21),(28921,29)`. Every resulting row is exhaustively split by assigning actual factor occurrences independently to three bins. The bound (3) and the literal fractions are checked. The m-even clarification requested in R1b W1 is in §6.

* At 3049, B=11 supplies `s=1391, q=1386, a=5, Y=765`: a direct payment. At 15241, B=19 supplies `s=4819, q=4813` prime and `a=6∤3815`; no rescue. At 28921 none of the three supplied rows pays directly, but at B=23 the negative letter `20119=11·31·59` really does split: `s=20135, a=16, Y=7236`, `b=236, t=19899`. Thus one must not equate the direct and the full tests.
* At the near-square `p=1140²+1=1299601, H=108`, **all seven rows miss even after full splitting**, costs `11,43,55,59,67,71,99`. So one cannot simply declare the supplied arc enough. This does not say all Type I rows miss. At the hard input 3153419441929 with H=14000, 1394 rows supply 1097 distinct digits, six directly paid (no full enumeration there).

**Screen.** For R2a F1 needs actual negatives and F2 uses `4X_s=ps+1` and the same decoder as §6, with no parity transport. F3–4 as in §8; these are neither star nor Type II claims. B1: growing Y and q factorizations. B2 remains exact modulo s or B. B3–4: each row comes once, the large count is for *near* digits only; even every Y factor can be insufficient, not a claim of universal mark payment beating `BUDGET_MULTI`. B6: only the B-variable and auxiliary integers at fixed p are averaged. A next attack would need to exploit a **balanced** split of q or transfer enough Y-ratios across the B's to force an actual payment.

## 11. R2b: extracting a balanced split from a second lift

At a row (2), put `g=(a,Y)`, `u=a/g`. In `OVERLAP.md` §§4,8–9 (read at 9db8749e3) the lifts are `(B,s)`, unpaid product `D=(Bs−1)/4=aY`, maximal paid part `gY`, rank u (the sign of this maximal payment need not be negative). I do not minimize u. Fix s, let the other endpoint move, and ask what a solution using the large factors of q must look like. Assume `u>1` throughout this section.

**Balanced square extraction.** Test the single square

    Δ=(aB)²+4Bq,   C=(√Δ+aB+2)/(2a).

If C is an integer `3 mod 4` greater than B, there is an actual Type I solution on s. In fact putting `X=aC−1`, the square equation says

    Bq=X(X−aB),      p+C=(C−B)X.                                (4)

Thus `B|X²`. With `G=gcd(B,X)` put

    k=B/G,     l=X/G,     e=B(C−B)/(4k²),     t=k s−l.

Here `k²|B`, so e is a positive integer; `4e k l=p+C`. Also `4e l²+1=s C`: substitute (4) and `s=q+a`. Hence `4e l t=ps+1`, proving positivity and the split. Use `e k l, e k t, p X_s` as denominators. In particular this can succeed by **dividing the moving q**, not solely by stripping factors of Y, and does not assume q squarefree. For squarefree B the same branch gives an easier Type II hit: `B|X`, `Y=(C−B)(X−1)/4` so the factor `X−1` is `−1 mod B` (use the two divisors `1,X−1` to split `B/(pY)`). Composite square support matters.

**A gap to the other lifts (elementary).** For any split `lt|X_s`, `l≤t`, let `k=(l+t)/s`, `e=X_s/(lt)`, `C=4e k l−p>0`. If

    p > 8 a² k³ B⁵,

then either the square test passes with this C, or

    C³ > 3 p²/(8 k a B).                                      (5)

Here k is the multiplier of the exact sum, **not** the unpaid rank u. In particular this statement has a growing-cost restriction and does not cover every supplied row from §10.

*Proof.* The split gives `4e l²+1=s C`; `e k l≤2p/3` by ordering the two p-free denominators and `pX_s≥p`. Thus `C≤5p/3`. Compare the two lifts with the integer

    h=a k C−B l,    4e l h=(C−B)(a C−1),    h(p+C)=k(C−B)(a C−1).

Indeed eliminate s and then multiply by k. In particular

    l | (h−akB)(h−k)                                           (6)

by multiplying the middle equality by `a k²` and reducing mod l. If C<B then `0<|h|<kaB²/p<1`, impossible. If C=B, `h=0`, `l=ak`, `Y=e k l` so u=1. Hence C>B and `0<h<kaC²/p`, `B l>3kaC/8` (use `h<kaC·C/(p+C)`). At `h=k` we get exactly (4). At `h=akB`, `B l=ak(C−B)` and `4e k²=(a C−1)/a²`, impossible since `a≥2`.

If `h<k`, (6) gives `l≤ak²B`, `C<8k B²/3`, whence `p<kaC²` contradicts the hypothesis. If `k<h<akB`, then `l≤akB h`, so `C<8B²h/3`, giving both `C<8akB³/3` and `p<8kaB²C/3`, again impossible. Otherwise `h>akB`, and `3kaC/(8B)<l<h²<(ka C²/p)²` gives (5).

## 12. A second extraction, reaching the cubic scale

**Cubic test.** On the same data try the unique possible integer `E>B/(2a)` satisfying

    V=4aE−2B,    M=1+aV,    B²Y=E V M.                          (7)

The right side increases strictly on this interval. If found, put

    W=V+B,   C=(W²+4E)/B,   l/k=W M/B² in lowest terms.

This also gives an actual balanced split `e=E/k², l, t=k s−l`. Specifically `B|E M`: for a prime power `r^m∥B`, if `0<v_r(E)<m`, then `v_r(V)=v_r(E)` by `(a,B)=1`, `r` is odd, and M is a unit, contradicting (7). Otherwise either `r^m|E` or `r^{2m}|M`. Hence `C−B=4E M/B` is integral and divisible by 4, and C>B. With `z=l/k` one has

    p+C=4E z,   a C−B z=1+aW,   a C−1=W(1+aW)/B.

These follow from (7), `p=4Y−B`. Thus `(p+C)(a C−B z)=(C−B)(a C−1)`, or `s C=4E z²+1` by (2). Since `s,C≡3 mod 4`, this implies `k²|E`. As in §11, `4elt=ps+1` and all denominators are positive integers.

**Completeness at bounded k through a growing range of C.** For `p>8a²k³B⁵` and any split as in §11, if neither the square nor the cubic test passes then both

    C³ > 3 p²/(8 k a B),
    C² ≤ 48 k a B⁴ p    OR    C⁴ > 3 p³/(1024 k a B²)           (8)

hold. In particular with a,B,k fixed and p sufficiently large, any solution at `C=o(p^{3/4})` forces a successful extraction on s. There is no uniform fixed-k hypothesis on real solutions. Neither this conclusion nor the first inequality of (8) alone says the supplied rows in §10 have to succeed.

*Proof.* After §11 only `h>akB` remains. By (6), `j=(h−akB)(h−k)/l` is a positive integer. Expanding the identity for `4e l h` in §11 gives

    4 a k² h e j = [B(h−akB)+j][B(h−k)+j].                   (9)

In particular `h|(j−akB²)(j−kB)`. First take the two zero-product cases.

* `j=kB` gives `4ak³ e=B(h−akB+k)` and `C=h²/(ak²)−Bh/k+B`. At any prime r dividing a, the first identity forces `v_r(h)=v_r(k)` (divide through by k, using `r∤B`); the second is then nonintegral. Such an r exists as `a>1`.
* `j=akB²` gives `4a²k³e=h−k+akB`. Taking `E=e k²`, `W=4aE−B`, we have `h=k(1+aW)` and `V=W−B≥0` since `h>akB`; equality will give `Y=0` in (7), impossible. From `j l=(h−akB)(h−k)` one gets `l/k=W(1+aV)/B²`. Substituting into `B l=akC−h` gives C of the cubic test. Finally `p+C=4E l/k` gives (7).

Otherwise `h≤(j+akB²)²`. Here `C²>pB` since `h>akB`, so `C>2B` by the size hypothesis. Thus

    ka C²/(12p) ≤ h,       j < 8kaB C³/(3p²)

by `h=k(C−B)(aC−1)/(p+C)` and the §11 bounds for h,l. Either `akB²≥√h/2` or `j≥√h/2`; these give the alternatives in (8).

**The two scales are real.** For fixed B,a, (4) has `C` of order `√p`; (7) has `C` of order `p^{2/3}`. These orders occur on unbounded *integer* examples by varying C in (4) by multiples of `4B` from the square example below, or E in (7) by multiples of `B²` from the cubic example, keeping `a` fixed and defining `p` by the respective identity. Then `B|pa+1` persists in (4); in (7) one can use multiples of `B³` to preserve `p mod B`. To keep the rank and Mordell progression as well, multiply both steps by `840a`. No primality along the pencils is asserted. They are consequences of the extraction, not a way to choose the necessary factors for an arbitrary p.

## 13. R2b controls and transfers

* **Same B, same digit, same unpaid rank; opposite outcomes.** At `p=1140²+1=1299601` and `p=4189609`, take B=99. Both have `a=u=53`, and neither has **any** two-term completion at Y. But the second has the square extraction `C=335, k=3, l=538, t=6728387`. It really transfers away from Y. At the first all seven §10 rows fail both tests and all actual splits. So u and the negative digit do not force even the existence of the requisite factorization in their own row.
* **Escaping the near-square.** The same bad input has the shared digit `a=25` at B=43 and B=71, rank 25 both times. Instead of trying to lower that rank on s, use the inverse orientation in §10: respectively `b=31,t=1` and `b=54,t=1` with `bt|Y`, `t≡ab mod B`. The new rows are `s′=975,339`. The former gives `(324911,9820110064,411684672880144)`. In contrast the rank-three start `B=11, a=9` here admits neither a full Y completion nor any split of s. This does not preclude escaping by changing both endpoints as in OVERLAP.
* **Cubic hit.** At `p=44908983961`, `B=55, a=u=9`, (7) passes at `E=55·26=1430`. The split is `k=1, C=48082479, l=7859627, t=7340883212`, `j=27225`. At `p=28921, B=23`, the §10 hit has `k=1, C=343, h=60, j=−77` and both tests miss; it is outside the size hypothesis, which must not be dropped.

Replay: `ulimit -v 1000000; timeout 60 uv run --offline --no-project python -m scripts.z88_extract_balanced` (single-lane evidence, trial division and exact fractions; §§9–10 replay for the seven-row exhaustive negative). To check a full Y miss, test every `d|Y²` for `B|d+Y` or `B|4d+1`: the two-term criterion is opposite ratios on the divisors of `pY` mod B. Using `p≡4Y mod B`, the p-free ratios give the first test, and the p-using ratios give the second after inversion if necessary. F1–4 scope as §§8,10: in particular negative B is absent at square units, neither lift imposes even normalized level, and the two examples are not prime-uniform positivity claims. No external priority claim.

**Remaining gap.** The tests spend the whole q rather than assuming a coset cover from its small factors. They can succeed when the Y support is useless. But nothing forces the square or cubic identities across moving B at prescribed p, nor rules out large k or a lift outside the explicit range (8). The supplies of §10 alone do not reach this. A prospective transfer would need, for example, to control `j` in (9) through the actual factors at both endpoints rather than merely its size.

## 14. R3: changing the row rather than paying a fourth pencil

Read `OVERLAP.md` §§10–11 at e5a3d63c8. On a descending chain put `z=B−a`, `Br=pz−1`. At a multiplier `L=2^i` the rank and negative letter are `U=B−Lz`, `V=p−Lr`. In this section lower-case i indexes that chain; j still means (9). The right endpoint and its norm are

    S=(U+V)/L,     (pS+1)/4=dV,     d=Y/L,     B S=4U d+1.

The cost B here is the original negative cost. Look first at the actual factors that would solve on S. The derivation to (9) works with the rational digit `A=U/L` in place of a, and the factorization `s−a=q` is replaced by `S−A=V/L`. For a prospective sum `l+t=kS` and a second lift C, the pre-cancellation form of (9) has an especially simple version:

    h t=(B l−k)(l−kA),     h=kA C−B l.

Indeed `l C` need not be known: `C=(4e l²+1)/S`, `4e l t=pS+1` give `C=(p l+k)/t`. The displayed identity follows from `B S=A(p+B)+1`. The two factors naturally belong to the two supports: `Bl−k≡−Bt mod d`, `Ll−kU≡−Lt mod V`, with B a unit mod d and, for i>0, L a unit mod V. Thus even after choosing `l|dV`, getting those factors to supply the whole t is a separate task, not implicit in (9).

I tried `k=L` so `kA=U` is the actual rank. If V is split into coprime parts `Q,R>1`, allocate Q to l and R to t. Let `l∈(0,V]` be the CRT solution of `l≡0 mod Q`, `l≡U mod R`, and set `t=V+U−l`. The exact remaining multiplier is

    m=l t/V=l+l(U−l)/V.

If `m|d` this is a balanced solution. But when `V>U²` and `(U,V)=1` this elementary CRT redistribution always has `m>U`: `l<U` contradicts integrality, and `l=U,V` are excluded. For `U<l<V` use `m−U=(l−U)(V−l)/V`. This is a pressure on this attempted descent only. It does not show `m/(m,d)` cannot be small. In particular neither the CRT freedom nor the pairwise coprimality of the V's across i provides a paid multiplier.

**Switching sides at the first descent.** Keep the left factor `B|pz−1`, but try to pay the positive `U=B−2z` from **the other integer** `pz+1`. If `U|pz+1` and `B−z≡3 mod 4`, then set `S′=B−z`. Both B and U divide `p S′+1`. They are odd and coprime since `(B,z)=1`. Consequently `BU|(p S′+1)/4`, and `B+U=2 S′`. This succeeds without any balanced factors of the old V: writing `e=(p S′+1)/(4BU)`, use the three positive denominators

    2eB,  2eU,  peBU.

This is a k=2 Type I witness in the new row. It is not necessary that B be a small cost or that the old direct test fail. In particular the argument also works at `B≡1 mod 4` where `(p+B)/4` was not even integral. It is specific to the two-sided shift: `U|pz+1` amounts to `U|rz+1` by `pz−1=Br` and odd U, not a condition on an arbitrary residue of one of V's divisors.

This hits with the **actual negative V** on the other side. Indeed `B V=pU+2`, so `p+V=8eU`. Thus the new p-free cost `4(2eU)−p` is exactly V. In particular with `2|Y`, `z≡0 mod 4` and positive U the transfer uses a real first chain step. It does not claim that V itself has a balanced split at the old endpoint S. There is also a companion at `L=1`: if `U=B−z>0`, `U|pz+1`, and `4U|p+V` with `V=p−r`, take `S′=B+U`, `e=(p+V)/(4U)`. Then `BV=pU+1`, so `4eBU=p S′+1`. The denominators are `eB,eU,peBU`. At L=1 the extra factor 4 cannot be dropped. More generally the same construction at L would need `L|B+U` in addition to `B−U=Lz`. Since `(B,L)=1` on the dyadic chain, this requires `L|2`: simply waiting for more steps is not a proof.

**Can we force the opposite factor?** For L=2 with B,U odd one can start at U and use actual divisor signs rather than generate B by a particular chain. The condition is a divisor `B>U` of `pU+2` with `U|pB+2` and `B+U≡6 mod 8`. Indeed `2z=B−U` then gives both required divisibilities, and conversely. This is precisely the odd-letter k=2 Type I test: `8eBU=p(B+U)+2`. Two small starts illustrate genuine forcing but not how to extend it to unbounded U:

* At U=1 a negative prime of `p+2` suffices. It is 5 or 7 mod 8 by reciprocity. Take it or its cofactor to get B of class 5 since `p+2≡3 mod 8`.
* At U=3 (`p≡1 mod 24`), B must be 19 mod 24. The test succeeds iff `3p+2` has a negative prime and a `3 mod 4` prime, not necessarily different. The negative primes are exactly classes `13,17,19,23 mod 24` by `(−6/·)`. A common prime has class 19 or 23. If there is no common one, take the product of the two indicated primes; it is again negative and 3 mod 4. Use this divisor or its cofactor to get 19 since `3p+2≡5 mod 24`. Necessity follows by factoring a 19-class divisor.

These are *specific* classes forced from actual factorizations. For general odd U, absence of these two sign defects does not fix a class modulo U. In particular there is no inference that fresh negative factors of the V's solve either test.

## 15. Final checks and hole

`ulimit -v 1000000; timeout 60 uv run --offline --no-project python -m scripts.z88_extract_chain` (R3, one engine, trial primality, literal fractions). Both mechanisms can give genuine exits; the examples use the chain algebra, not the narrow-band asymptotic bounds of OVERLAP.

**Actual paid CRT split.** At `p=19609`, `B=319`, `z=151`, `L=2`, the rank `U=17` does not divide `d=2491`. Instead use `V=1045=19·55`. The CRT gives `l=1007,t=55`, hence `m=53>17` but `53|2491`. This gives the split at `S=531`, `C=359023` and `(94658,5170,51044089855)`. At `p=14401, B=191` the allocation `377=13·29` changes 5 to `96|1824` with `l=208,t=174`. In both cases the larger nominal multiplier clears using the actual left factors. No inference that the global rank must decrease is made.

**Opposite-factor exit when the CRT route fails.** At `p=314329` use `B=47,z=20`, so `Y=78594`. The two levels give `(U,V,S)=(27,180572,180599),(7,46815,23411)`. Neither direct payment works. The Y completion test and both full old S boxes miss, by enumerating the divisors of `Y²` and all assignments on `dV` respectively. But `7|20p+1`. Switching sides gives `S′=27`, `e=6449` and the solution `(606206,90286,666918440209)`. At `1140²+1` the same opposite-product test works with `B=5603,z=2792,U=19`, giving `(96136274,326002,1186918579353403)`; this B is outside §10's arc and Y is odd, so here we use the test without claiming an integral dyadic step.

One cannot demand even unrestricted odd-letter k=2 on all hard primes: the script finds **none at 1201**. For completeness assume `B≥U`, both odd; equality forces `B=U=1` and fails the sum congruence. From `8eBU=p(B+U)+2` obtain `8eU≤2p+2`, so `U≤√p` or `e≤√p`. In the first range enumerate divisors of `pU+2`, in the second use `(8eU−p)(8eB−p)=p²+16e` (both factors positive). At this same prime the L=1 companion works from `B=155,z=151,U=4`. This does not show that either start is available in every chain. F1–4: strict Type I with actual positives as in §§6,8; no square-blind existence step or automatic halving (e.g. at 1201 one p-free coordinate is odd). The existence attempts keep p fixed; no moment argument, universal coverage, or use of a sample as a proof.

**Independent coverage through R2b.** The Opus reviews cited in §0 include: R1, pair counts at 98 primes and explicit recovery samples for 50 `(p,f)`; R1b, abstract parity stress tests and the seed construction at all 196 indicated primes in `[19,6000)`; R2a, direct short-deficit bijections at 25 hard primes and the factor-allocation check on 3745 rows; R2b, 7991 parametrized consistent splits and 1573 cubic instances, plus the §13 numerical examples. The R2b integer pencils were spot-checked, not an independent primality theorem. For the final examples see R3 review §2 (including an author-script check at 314329) and `data/z88/xreview/EXPORT_OPUS.md` §5 (independent fraction checks at 314329, 19609, 1299601).

**Remaining hole.** In the supplied chains we control `B|pz−1`, the sign and size of `B−2z` only insofar as the constructions actually impose them, and the factorizations can be queried. To force the new transfer at the first descent one would need a cost with `B−z≡3 mod 4` and the *same* `B−2z` dividing `pz+1`; neither its magnitude nor a quadratic symbol suffices. The exact product test from (9) instead requires a paid CRT allocation on the old side, not just integrality of m. The two mechanisms can work on different rows. I have no argument forcing their union, or an integral solution for every hard p.
