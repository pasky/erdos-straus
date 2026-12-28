# FUSION — what a two-ended product must cancel

## §0

Result: Exact pole collisions at each sufficiently large hard prime generate **every** polynomial-height determinant-one bracket matrix in bounded length from signed activated starts which individually fail [PIVOT](../z121/PIVOT.md)'s full binary test and share neither diagonal with any terminal. In contrast no reduced product of length ≥2 within a PIVOT §7 planted chain gives a terminal, even allowing inverses, bracket transposes, simultaneous slot sign changes, scalar normalization and repetitions; this persists for a whole union of chains.
Round two: The unscaled §7 bridge in (6) must be a diagonal cancellation even to reach a one-sided contact. In the larger (14), **all** transverse projective three-letter products equal to a positive terminal or a (15) target together occur at only `O(X^.981)` inputs in `(X,2X]`; no transversality restriction for the raw starts of the bounded-generation construction. This count does not cover general (7) contacts or partial cancellations outside (6) with some defect below `p^.48`.
Label: Theorems of §§1,7–9 PROVED (elementary identities and divisor bounds; interpretation about hard primes also fixed-AP PNT). The manufacturing remark after (10) and the existence of the §4.2 alphabet in §9 bullet 2 are relative to the §4.2 supply inputs listed below for §§4–6. §§2–3 PROVED relative to PIVOT §7, including its discrepancy inputs with the refined-window exponent adaptation in §3. §§4–6 PROVED relative to PIVOT §§3–4 including z79's uniform upper bound, [UNWIND §12](../z120/UNWIND.md)'s twisted discrepancy and REM §4 activation. For signs throughout §§2–3 and for §6 use Lean-checked Dirichlet GRH as in [z84 LIT_SCOUT §2](../z84/LIT_SCOUT.md), unrefereed.
Scope: Products on the matrices below, not arbitrary resets or Type I. The asymptotic constructions are numerically vacuous at testable p. §§1–3 give a metric (ping-pong) obstruction, using no arithmetic of r; no general exclusion for defects comparable to the centers or near cancellation. In §§4–6 an exact unit determinant and any *supplied* target are attainable; no guarantee of finding the positive tied target. §7 is an elementary proposed test for an **unscaled** collision, without a supply claim. §§8–9 treat three letters in specified bands, not the longer words of §6 or general paths. The count over inputs excludes a universal method; it gives no lower bound for solutions at a prescribed input. No ES proof or disproof.
Review: Cross-model [Opus](../../data/z122/xreview/REVIEW_FUSION_OPUS.md) §§1–3 at `58784ef77`, ACCEPT-WITH-FIXES (F1–5 applied; discrepancy adaptation at exponent level, earlier inputs as cited). Same report S1–S3 on §§4–7 at `82d6b2d8e` and `9ece76780`, ACCEPT-WITH-FIXES (G1–3, H1–2 applied, supply at exponent level). Round two: cross-model [Opus](../../data/z122/xreview/REVIEW_FUSION_OPUSC.md) at `23036d57e` (diff from `ba4a99d0c`), ACCEPT-WITH-FIXES (F1–8 addressed). Covers §0 update, §§8–9 including extraction, counting and remaining direction; §§1–7 taken from prior review except interfaces, THREE at `3c0957305` only for inclusion, supply inputs not rechecked.
Triage: BARRIER-SCOPED (separated products and three-letter products); NULL for ES forcing despite the universality of the resonant products.
STATUS delta: none

| Screen | Check |
|---|---|
| F1 odd squares | The signed population requires negative χ; the unit-determinant *positive tied* target itself has negative diagonal character by [REM §1](../z121/REM.md). The separation test and §§8–9 upper bounds need no sign. |
| F2 8/131, 8/241 | The decoder uses all integral multipliers, not just even ones. Group generation does not enforce the extra parity or a positive tied target at all. The extraction (10) does not impose that parity either. |
| F3 composites | The supply is at prime p. The algebra by itself cannot imply Type II, e.g. at 4545. The count over integers in §9 is an upper bound only. |
| F4 restricted zeros | §§2–3 exclude full Type II within the indicated products. §§4–6 neither fix a line nor produce any absent ★ triple at the controls; the generation theorem is surjective onto an ambient group, not a lower bound for any subfamily. §9 includes all positive Type II targets, not a restriction to ★ or to one multiplier. |

## 1. A two-ended test, with no bound on length

Use [PIVOT §§1–2](../z121/PIVOT.md)'s brackets `[a,t;v,b]`, i.e. rows `(a,2t),(2pv,b)`, determinant `r=ab−4ptv`. A **terminal** is a positive row atom of determinant one: positive letters, `4t|a+1, 4v|b+1`. Then `4v|a+1,4t|b+1` too, by the determinant. Thus both diagonal entries divided by `4v` belong to

    E = { n−1/(4V) : n,V positive integers }.

This is the actual full Type II target; for its decoder and all splittings see PIVOT §1. The input letters have positive **odd** diagonals and positive determinant, both slots nonzero and of the same sign. From positive row atoms allow **all** variants generated by swapping diagonals, interchanging t,v and negating t,v together. In particular inverses are present projectively. Remove adjacent inverse letters up to scalars. A fusion of two products compared up to scalar, with either product on either side, is still just such a word. We never infer payment from unimodularity alone.

Conjugate to the projective coordinate in which a letter acts by

    F(z)=x−r/[16v²(z+y)],    x=a/(4v),   y=b/(4v).                  (1)

Its homogeneous matrix has rows `(a,pt),(4v,b)`. In (1), (2) and the discrepancy bound, v is the bottom slot **as written**, hence up to sign the original t for the S/C variants of §2 (the slots exchange under (3)). For a word `F₁…F_k` with `k≥2` consider the internal gaps `|y_i+x_{i+1}|`. The following two conditions **preclude** a terminal up to scalar:

    |y_i+x_{i+1}| > 1 + r_i/v_i²       (all i<k),
    |y₁+x₂| > 1 + r₁.                                               (2)

Indeed, starting with `F_k(∞)=x_k`, every suffix at ∞ lies within `1/16` of its first center by backwards induction. At the outermost letter the nonzero discrepancy is `<1/(16v₁²)`. Yet a positive member of E differs from `a/(4v)` for **odd** a by either zero or at least `1/(8v²)` for `v>0`: for `V≤2v` clear denominators, and for `V>2v` use `|a/(4v)−n|≥1/(4v)`. The bound can fail if `4v|a` (take `a=4,v=1,n=1,V=3`). Negative centers cannot work either. The discrepancy cannot vanish because the tail value is finite. This proves (2).

One may apply (2) also after the same-order conjugation

    [a,t;v,b] ↦ [b,v;t,a]                                           (3)

(by the matrix with rows `(0,p),(4,0)` in (1)), which preserves terminality, and/or after bracket transposition with word reversal. In particular the stronger first-gap test need only hold at **one** of four readings. The estimates use the real projective actions of the *whole* products, not a local condition on a matrix between two arbitrary cuts.

## 2. All levels of the programmed descent

Use the exact data in PIVOT §7, including the final `λ` changes. Denote `H=log p`, `E_i=100·20^i` and the four absolute centers at site i by

    L_i=q_i/(4v_i),   U_i=Q_i/(4v_i),   S_i=q_i/(4t_i),   C_i=Q_i/(4t_i).

For **any single chain** from that construction, every pair of different centers in this list (including all indices `0…J`) has distance at least an absolute positive constant times the larger. Here and below this is for sufficiently large p. The assertion holds in both the all-sign and the final-sign-only construction.

**Check.** At i=0, `S₀=λ₀ q₀^{old}/16`, `U₀∼4p/(λ₀ q₀^{old})`, with `√p≤q₀^{old}≤2√p`; thus they are separated whether `λ₀=1` or `λ₀≍H^10`. At `i<J` group the remaining centers in pairs

    (L_i,U_{i+1}),      (C_i,S_{i+1}).

The respective second/first ratios are `(1+o(1))·4/δ_i` and `δ_i/4`, with the **changed** `δ_i` in (7) of PIVOT. This uses `U_{i+1}=u_{i+1}−1/(4v_{i+1})`. The changed δ is `1 mod 4`, so `|4/δ−1|≥1/5` and in either pair the gap is at least `1/5−o(1)` times the larger center. In units of `√p`, the first pair lies between `H^(−1.7E_i)` and `H^(−.6E_i)`, the second between `H^(.6E_i)` and `H^(1.7E_i)`. Indeed before scaling `q_i,u_i` are within factors `H^(E_i/4)` of `√p`, `v_i≍H^E_i`, `t_i≤H`, and the changed δ is `≤2H^(E_i/5+10)`. Scaling leaves `L_i,C_i` fixed. The bands are disjoint since `E_{i+1}=20E_i`. Finally `L_J≍p^(.5−σ)` and `C_J≍p^(.5+σ)` with the respective σ of PIVOT; all the previous centers are `p^(.5+o(1))`.

In any reduced word an exact cancellation `y_i=−x_{i+1}` is impossible: each absolute center determines the site, diagonal and choice of denominator, and the sign fixes the variant with that pole or image; matching gives precisely the inverse. For each nonfinal site j,

    r_j=λ_j v_j^{old} w_{j+1} ≪ √p H^(−8E_j),

by PIVOT §7's backward bound. It is smaller than **each** center at that site by a factor `≫H^600`. At J, `r_J<4w_J≍L_J` and `v_J=p^(σ+o(1))`. The only possible weak reading in the *stronger* first test (2) is therefore `|y|=L_J`, where the first, weaker condition still holds with room due to division by `v_J²`. In that reading apply (3): the new absolute y is `C_J`. This proves (2) for some reading of **every** reduced word of length at least two. A one-letter terminal is possible only at an already paying last site: a row or column atom is primitive (use the diagonal tied to the top slot), so proportionality to a primitive terminal forces determinant one.

## 3. Planting a whole alphabet at one p

In fact at every sufficiently large hard prime one can use **at least `(log p)^100` distinct chains together**, with the same conclusion for words mixing them arbitrarily, and ensure **no** one-letter payment. Each chain still has `Θ(log log p)` strict drops, activation, compulsion and signs as in PIVOT §7. This is a joint obstruction, not the assertion that each chain separately misses.

Use the same progression data for all branches and take `θ=H^(−110)`. Add the two pins, before scaling,

    q_J≡1,    u_J≡pt_J  (mod 3).

They pull back to one class per initial variable since all affine slopes and denominators in (7) are units at 3 (in particular `b_i≡5 mod 8` is not 3). In the signed construction choose the `h_i` also 1 modulo 3 by using `3L` in the same GRH prime estimate. Then `3|w_J` and the changed `q_J` is 1 mod 3, so `r_J≡−1 mod 3`. Positivity excludes one.

Write `x=q₀^{old}/√p`. In `[1,1.01]` take `≫1/θ` intervals of length θ separated by gaps of at least θ. For each require x in that interval and refine (8) of PIVOT to

    5/4 < 4^J p^σ (u₀^{old}−F(q₀^{old})) < 5/4 + θ/100.

These refinements still work at the same p. Indeed the progression length and second-derivative scale are still `p^(.5+o(1))` and `p^(−.5+o(1))`; the normalized window is `p^(−σ+o(1))`. Thus PIVOT's discrepancies `O(p^−.13)` for `σ=.1`, respectively `O(p^−.00015 log p)` with the final sign for `σ=.00005`, still suffice (same block calculation and negligible end block). Take one chain per interval, keeping a single common pattern of sign changes `λ_i` by pigeonhole. There are only `2^(J+1)≤H` patterns for large p.

The bands in §2 remain disjoint across these chains. More precisely, every individual pre-final center and `S_J,U_J` is a fixed positive multiple of x or `1/x` up to relative `o(θ)`, uniformly. Indeed initially `u₀^{old}=4√p/x+O(p^o(1))`; expand the affine (7) with all products of coefficients, inverses and shifts `p^o(1)`, and use the common pattern. The extra `−1/(4v_J)` at `U_J` is negligible too. Also

    L_J=(5/4+e) x p^(.5−σ) (1+o(θ)),     0<e<θ/100,
    C_J=(1+o(θ)) p/(4L_J)

by (8), rounding v and `q_J u_J=pt_J+w_J`. Thus copies of the *same* center have relative separation `≫θ`; the factor at most 1.01 in x leaves relative gaps `≥1−.8·1.01−o(1)>.19` in the paired bands. The proof of §2 works unchanged with the weaker separation `≫θ`: the `H^600` margin still suffices and the margins involving `v_J²` or the other centers at J are power-sized. This proves the joint assertion.

## 4. Genuine pole matches: preparing the starts

Drop the PIVOT §7 programming. The following supply is **independent of a target**. In the rest of the note a good start is a positive row atom

    A=[q,t;v,Q],   q=4st−1, Q=4uv−1, w=qu−pt, r=qQ−4ptv,

where `p^.49≤q≤2p^.49`, `χ(q)=−1`, `1<r<4w`, `p>16 max(r,w)²`. In particular v is least. The two prefixes are jointly activated and `(s,t)` compulsory given `(u,v)` by REM §4. They cannot give winding one with these pairs since that would require `r=1`. Require the following **additional exclusions**:

* No positive Type II terminal at this p has diagonal q or Q, or shift `e=4su−p` or `e=r(4su−p)` (e as in PIVOT §1).
* No binary payment even using arbitrary signed row or column partners as in PIVOT (1), including its inverse versions.

All tests concern the original launches; the allowed algebraic variants in §1 are not asserted to be positive prefixes themselves.

### 4.1. Cost of the exclusions

Use `η=.00001, ρ=.0001`. In (2) of PIVOT at fixed `1≤t,v≤p^η` the exclusions together remove at most `O(p^.489)` launches. For binary payment this is PIVOT §4. For the other exclusions there are `≤p^(.4+o(1))` terminals there (the first population bound of that proof, counting all splittings). Fixing q or Q costs at most one launch by spacing. At fixed shift e use the divisor bound on `p+e=4su` or `4w(v(4su−p)−s)` respectively, by [ESCAPE (1)](../z121/ESCAPE.md). Fixing w then costs only divisors of `pt+w`. Thus these extra deletions cost `p^(.4+o(1))`.

We also need the same upper bound when **t,v are bounded**, `u=⌈pt/q⌉` and only `1<r=O(q)`. Here is the extension, using PIVOT §§3–4 in that note's letters `A=q, B=Q`. Spacing and the column-partner case are unchanged. In its (3), `|m|=O(A)=o(B)` forces `f>0` and `bf/T∼B`; then `Am+(bf/T)n=r−fh/(TV)` gives `n=O(A²/B+p^(2η))=o(A)`, forcing `h>0`. Thus `X≍A/h,Y≍B/f` as before. Charge `|m|≤p^.01` by spacing, `O(1)` per terminal. On the other dyads `L≤|m|<2L` we still have `|n|≍AL/B`, `|H|≪A/L=o(A)` and `|K|≪B/L=o(B)`. Hence the nonzero divisor tests (4) and the multiplier congruences still give exactly PIVOT (5). The population bound (6) and its summation now apply unchanged. This proves the extension; in particular this argument does **not** require a density-one hypothesis on p.

### 4.2. Two types of matched starts

Use projective equality throughout, and define

    D(d)=diag(1,d),   U(x)=[1,x;0,1],   L(x)=[1,0;x,1].

Thus `D(d)^−1 U(x) D(d)=U(dx)`, and transposition interchanges U,L. Constants in all word lengths below are absolute or depend only on a fixed height exponent, **not** on p.

**Pure scales.** Every `1<λ≤p^η`, `λ≡1 mod 4`, has `D(λ)=A^−1 B` with A,B good starts. Take `v=t=1` in A, `q≡−1 mod 4λ`, `u=⌈p/q⌉` and impose

    χ(q)=−1,    p^−ρ/λ < w/q−1/4 < 2p^−ρ/λ.

Then `B=A D(λ)=[q,λ;1,λQ]` is a row atom with upper parameter `s/λ`, lower parameter `λu−(λ−1)/4`, defect `λr`. The latter parameter is the ceiling at `pλ/q` since its error divided by q in the w convention is `1/4+λ(w/q−1/4)`. Both launches have `1<r_*≪q p^−ρ` and the required size guards. The number of choices before §4.1 deletions is `≫p^(.49−ρ)/λ²≥p^.48988`: apply the [UNWIND §12.2](../z120/UNWIND.md) calculation on steps `4λ` (the signed discrepancy `O(p^−.00015 log p)` is smaller than the interval width; this is its original calculation with progression multiplier λ but numerator 1). The difference from the cited estimate is only the test interval. The same q indexes both sides, so the two deletions do not exhaust them.

**Shears and a split at one determinant.** For `N=1,4` choose `q≡−1 mod 8N` and `u=⌈p/q⌉` with

    χ(q)=−1,     p^−ρ < (qu−p)/q − 1/(4N) < 2p^−ρ.

On the same q take all of

    M_i=[q,i;N/i,Q]   (i|N),     Q=4Nu−1,     r=qQ−4pN,
    B=[q,2N;1,2Q+1],                         r'=2r+q.                (4)

These are row atoms; the lower parameters are `iu` and `2Nu` respectively, still the ceilings since `2N(qu−p)<q`. The first family has `r≍q p^−ρ`, `r>1`; for B the second defect is large but `v=1` and `r'=O(q)`. All have v least, with the size guards. The same discrepancy at constant step gives `≫p^.4899` candidates per N; §4.1 including its extension allows choosing them all good simultaneously. Thus the margins are `p^.48988` (scales) and `p^.4899` (shears) versus `O(p^.489)` per excluded family. All the displayed pure scales and these two sets of starts can be chosen at **one prescribed sufficiently large** p, since no disjointness among the chosen q's is required.

## 5. Spending a collision without losing integrality at 2

For each choice (4) there is the exact affine collision

    X=M_N^−1 B = [1,−N/r;0,r'/r].

Let `X⁻` denote its simultaneous sign flip, obtained by flipping both factors. Then `X^−1 X⁻=U(2N/r)`. This is not a diagonal rescaling. With `N=1` multiply the argument by r to get `U(2)`. With `N=4` retain `U(8/r)` and combine with `U(2)` by Bézout to obtain `U(2/r)` since r is odd.

**Length accounting.** Multiplication of any U argument by an integer of size `p^O(1)` costs only boundedly many uses of that word and the pure scales. Use base `b≡1 mod 4` just below `p^η`. Each digit `0<d<b` is a sum of at most four positive integers `≡1 mod 4`, each at most b (peel off at most three ones). Conjugate by the individual scales and powers of `D(b)` and add by multiplication; use inversion for a negative integer. This uses `O_C(1)` factors at height `p^C`. The same works for L. Thus the previous multiplications by r and the Bézout coefficients have bounded cost; the argument does not silently count arbitrary powers as one letter.

The obvious signed difference has left a factor **two**. To remove it use the `N=4` split

    G=M₁^−1 M₂ = [A/r,T/r;V/r,B₀/r],
    A=r+8p,   T=Q,   V=−2q,   B₀=r−16p.                             (5)

This matrix has determinant one, the upper slot odd over an odd denominator, the lower one even. We next clear the other column using only the already available even shears, so we can actually spend this oddness.

## 6. Bounded generation and its precise limitation

**Smooth representative lemma (relative to Dirichlet GRH).** For fixed C and any `4|m≤p^C`, every unit class `c≡1 mod 4` modulo m contains a positive product d of `O_C(1)` primes `≤p^η` congruent to 1 modulo 4. Thus `d≤p^O_C(1)` and `D(d)` is available in bounded length.

Indeed choose primes up to `p^η` coprime to m in that class modulo **4**, with logarithmic weights. On the subgroup of units 1 modulo 4 use the normalized probability measure. Each nontrivial character extends to the full group, with both that extension and its mod-4 twist nonprincipal. By the usual GRH von Mangoldt sum bound `O(√x log²(mx))` (including deletion of prime powers and the imprimitive-prime correction), its normalized transform is `≪p^(−η/2) log²p`, since the weight sum is `∼p^η/2`. After `k>3(C+1)/η` convolutions the sum of absolute nonconstant transforms is `<1`; invert on the finite group. This supplies d for the **actual modulus**, not by averaging over p.

**Finishing (5).** Take `d≡A/r mod 8p|V|` by the lemma. This class is 1 mod 4 and a unit: `r=qQ−16p` is coprime to `2pq`, and `A≡−8p mod q, A≡r mod p`. Then `x=(rd−A)/(4pV)` is an even integer. Left multiplication of G by `U(x)` gives first diagonal d and upper slot `T'/r` with `T'=T+x B₀` odd. Left multiply by `L(−V/(rd))`, available from `L(2/r)` by §5 and the scale d. The resulting upper triangular matrix has diagonals `d,1/d`. Left multiplication by `diag(1/d,d)` (projectively `D(d²)`) gives `U(T'/(rd))`. Multiply its argument by rd and subtract `T'−1` using `U(2)`. This gives **U(1)** and hence **L(1)** in bounded length; all multipliers used are polynomially bounded. In particular no assumption on finding a smooth r was necessary.

**Theorem.** For each fixed C and sufficiently large hard prime p, the good starts above and the §1 operations realize, up to scalar, **every** integral bracket matrix of determinant one with entries bounded by `p^C`, in length `O_{C,η}(1)` over an alphabet of `≍p^η` starts (one pair per λ and (4); the second starts in the scale pairs have distinct upper slots). We use inverses, simultaneous slot sign flips, and the bracket transpose for L. In particular this covers every possible terminal at p, not just one line. The proof uses the inputs of §0. All products have polynomial height at every cut (clear inverses by adjugates). There is no claim of small winding for a path obtained by following the donor prefixes in sequence.

*Proof.* Write the target as `W=[a,T;V,b]`. If `V=0`, use U directly up to overall sign. Otherwise change overall sign so `a≡1 mod 4`. The determinant gives `(a,4pV)=1`. Choose d as in the lemma with `d≡a mod 4p|V|`. Then `U((d−a)/(4pV)) W` has first diagonal d. As before clear the lower slot by `L(−V/d)` and remove the diagonal by `D(d²)` projectively. The remaining U argument is an integer divided by d, available by conjugation. This proves generation. All terminals have polynomial height by PIVOT §3, or directly from `Djk≤p/2` and `g≤j+k` there (their D is not our scale matrix). ∎

**Gain and gap.** The collision in (4) and the recombination in (5) really force exact determinant-one elements at the *same* p. They avoid every one of the tested binary payments, even using auxiliary starts unrelated to one another. For example one can force positive unimodular matrices with **both negative diagonal signs**: choose a negative q from §4, `T=1` and `q<V<2q` with `4pV≡−1 mod q`, and put `b=(4pV+1)/q`. Then `b≡q≡−1 mod 4` and `χ(b)=χ(q)`. But `4V∤q+1` by design. Generation does not force both ties. Precisely, with a chosen q and `4T|q+1` we still need **a divisor V of `(q+1)/4`** in the class `−(4pT)^−1 mod q`; that is B2, not a condition on which determinant-one matrices can be manufactured. Nothing above asserts that one of these targets exists, even eventually.

## 7. A shorter bridge to try (elementary test, no supply claim)

Rather than synthesize a known target, try the **unscaled** collision `W=A C^−1 B` with B good. Given two starts A,C before B, require `r=r_C/r_A` integral and

    K=A adj(C)/r_A=[c,x;y,d] integral.

These are necessary for the **exact equality**, since `r=det B` and `K=W adj(B)`. They need not be necessary up to scalar: then K is a multiple of the primitive part of `A adj(C)` and its determinant must be `det B`. K cannot be a signed row or column atom up to sign (the binary test on B). Neither x nor y can vanish: e.g. x zero makes the first rows of `W=KB/r` and B proportional, hence equal by positivity and primitivity, contrary to §4. Write `B=[q,t;v,Q]`, `W=[a,T;V,b]`. Then

    x=qT−ta,    y=QV−vb,
    (x−t)/T ≡ −1 mod 4t,        (y−v)/V ≡ −1 mod 4v.

The quotients are integers by the ties and neither can vanish. Thus for each intended t,v, branch on the positive divisors T,V of the **two cross differences** `|x−t|, |y−v|`, filtering by these quotient classes. This reconstructs the missing third site:

    Q=(rT−ct)/x,       q=(rV−dv)/y.

Check B integral and good of determinant r and `KB/r` integral with positive diagonals; given the row ties on B, the quotient tests already imply both terminal ties. This is exhaustive only in this unscaled orientation. The branch data are differences of two prior sites rather than divisors of `4ptv+r`; the issue is to steer both differences so the reconstructed site is legal. The pure affine seam of (4) alone cannot do this (one cross slot vanishes). A next test is to allow a near match at each end, using (2) to discard separated ends, and look specifically for **two nonzero cross slots** before trying to replay a long word. I have no mechanism forcing this last coupled match at every p.

## 8. Round two: the third site, or a forced cancellation

In the following theorem the *third* site can be sought last, with all its letters free within the displayed bounds. It is not assumed to be one of the prepared starts. Importantly the conclusion about cancellation does **not** require the three determinants to be in the narrow range of the §4 supply (where the product of two would already exceed the third in the unscaled test).

For §§8–9 reset H to the **slot bound** `H=p^.00001`, not the logarithm in §§2–3. Put `P=4p`, p sufficiently large. Use any positive row atoms with

    p^.49≤q≤2p^.49,   t,v≤H,   1<r≤p^(.49−.0001),                   (6)

and all §1 variants. No minimum, activation, sign or other goodness test is needed. Write `A,B,C` for three such letters, `A=[q_A,t_A;v_A,Q_A]` etc. in their **current** orientations. Thus either diagonal can be small; the slots can have either common sign. The large diagonal is `≍p^.51 |t_i v_i|`. A proposed output is

    W=[a,T;V,b] positive integral,   det W=1,   4V|a+1.             (7)

Then `4V|b+1` as well. This one-sided test includes the short signed targets of [THREE](THREE.md) §§1–2 (at `3c0957305`): `q=4vw−1,Q=4vu−1`, `qQ−4ptv=1` by `pt=4uvw−u−w`, so take `W=[q,t;v,Q]`. Nothing about existence or switching from that note is needed.

**Theorem (elementary).** Suppose

    μ C = B adj(W) A.                                               (8)

This includes every product projectively equal to W in the indicated order, since it is equivalent to `A C^−1 B=μ W`. Then `μ` is a nonzero integer dividing both `r_A,r_B`, with `μ² r_C=r_A r_B`. Unless `|μ|>p^.0099` (**`>p^.0199` for a terminal**), one of the following must hold with an integral positive diagonal matrix D:

    A=W D,     μ C=B D;                B=D W,     μ C=D A.          (9)

Conversely either equality pair suffices. Thus the product just divides columns of A or rows of B. In (9), `|μ|≤H²`. Outside (9) all three small diagonals are on the same side. These statements concern the **net** factorization (8), not arbitrary long products written with three subwords in place of letters.

**Unscaled extraction.** For three original positive row atoms in (6), without reorienting them and with `μ=1`, (7) holds exactly when

    4v_A|q_A+1,  r_A|t_A,  C=B diag(1,r_A).                         (10)

In that case W is already a positive terminal. Indeed in (9) the second alternative is impossible since both rows of B are primitive in the slot convention and `r_B>1`. The first diagonal entry of D is an odd positive integer `q_C/q_B≤2`, hence one. The second is `r_A`; conversely `r_A|t_A` gives `r_A|Q_A` by the determinant and `(q_A,t_A)=1`. Now `W=A diag(1,1/r_A)` is integral positive, `4(t_A/r_A)|q_A+1` and the other tie follows from (7). No nonterminal signed contact of the stated kind arises in this orientation, even by exact coincidence. For a supplied A meeting the first two conditions, B and C really can be manufactured at this p by the §4.2 scale pair at `λ=r_A≤H`. Here `λ≡1 mod 4` automatically since `r_A≡q_A Q_A≡1 mod 4` for a positive row atom. Reduce the upper and lower rounding excesses in §4.2 by a factor of 32 to meet (6) literally. The difficulty of forcing a useful A has not been solved.

### 8.1. Proof of the theorem

All letters are primitive even in bracket coordinates; the content is the gcd of their four displayed bracket entries. Integrality of `μ C` forces μ integral. Multiplying (8) by `adj(A)` on the right, or `adj(B)` on the left, proves `μ|r_A,r_B`: `B adj(W)` and `adj(W) A` are primitive because multiplication by W inverts the corresponding operation integrally. Take determinants for the product identity.

Keep both cross matrices, not just the first one as in §7:

    W adj(B)=[c,x;y,d],                 adj(W) A=[f,z;m,g].
    x=q_B T−t_B a,    y=Q_B V−v_B b,    z=b t_A−T Q_A,    m=a v_A−V q_A.

The crucial small-slot identities are

    m y=μ v_C V−v_A v_B,       z x=μ t_C T−t_A t_B.                 (11)

For instance expand the left product, use `ab=1+P TV`, and read the lower slot of (8); the upper one gives the other identity. Also `c v_A=q_A y+μ v_C`, `d t_A=Q_A x+μ t_C`, by `μ C=adj(W adj(B)) A`. Inserting into `cd−Pxy=r_B` gives the first of

    Q_A x v_C + q_A y t_C + (r_A/μ)xy = (r_B/μ)t_A v_A−μ t_C v_C,
    Q_B m t_C + q_B z v_C − (r_B/μ)mz = μ t_C v_C−(r_A/μ)t_B v_B.   (12)

For the second use `v_B f=μ v_C−Q_B m`, `t_B g=μ t_C−q_B z`. Each right hand side is `O(p^(.49−.0001)H²)=o(p^.49)`. Consequently a zero in either pair `(x,y)` or `(m,z)` forces its mate zero. The resulting diagonal matrix gives exactly (9): for example `m=z=0` gives `D=adj(W) A`, and `x=y=0` gives `D=adj(W adj(B))`. Positivity of its diagonals follows from the positive diagonals of W and the relevant letter. The entries of D are coprime by primitivity. In the first case `μ` divides both `t_B D₂₂,v_B D₁₁`, hence `μ|t_B v_B`; likewise `μ|t_A v_A` in the second.

Suppose now **all four are nonzero**. Write `M=|μ|`. By (7), `m` is an odd multiple of V minus `v_A` and y is `v_B` minus an odd multiple of V. Hence `V≤|m|+H, |y|+H` (both bounds). From (11),

    |m|,|y| ≤ 3M H²,       V≤4M H².                                 (13)

For example divide the bound `|my|≤M H V+H²` by `|m|≥1` using `V≤|m|+H`. This implies alignment because

    v_A Q_C−Q_A v_C=(r_A/μ)y,      q_B v_C−v_B q_C=(r_B/μ)m.

Both right sides are `o(p^.49)`, whereas any large/small mismatch gives magnitude `≫p^.51`. In particular `q_A Q_B≪p H²`.

If W is a terminal then `T≤|x|+H,|z|+H` by the other tie, giving `|x|,|z|≤3M H²` in the same way. Otherwise assume `M≤p^.0099`. By (13) and `a v_A=m+V q_A, b v_B=V Q_B−y`, we have `a≪V q_A, b≪V Q_B`. Thus `T≪V H²≪M H⁴`, and the second identity of (11) gives `|x|,|z|≪M² H⁵`.

In either case under the respective bound on M, `max(|x|,|y|)H=o(p^.02)`. In the first equation of (12) one of the first two terms has size `≫p^.51`, while the other is `o(p^.51)`. The third term cannot cancel the large term: it is at most `3r_A H² |x|` by (13), which is `o(p^.51)` even in the one-tie case (`.49−.0001+.0198+7·.00001<.51`). This contradiction proves the theorem. ∎

## 9. Round two: the large-content case at **all** triples simultaneously

The large common factor μ in (8) is a real possibility, not removable by primitivity. In fact for the raw starts in §4.2 any projected match would have `|μ|=p^(.245+O(.001))` by determinants alone. We now include this case.

**Theorem (elementary, no GRH).** Allow all the variants in §8 and **enlarge** (6) to

    p^.49≤q≤2p^.49,   t,v≤H,   1<r≤10H p^.49                         (14)

before reorientation, `H=p^.00001`. Seek any projective triple (8), allowing either sign and all contents, at any terminal or even at any target (7) satisfying

    T=4nh+n+h,   a≡−(4h+1),   b≡−(4n+1) mod 4T                     (15)

for some positive integers n,h. This includes THREE's signed exception by its (2), without requiring its inequality, its sign or its exit test. Call the product **transverse** if `x,y,m,z` of §8.1 are nonzero. A vanishing slot means an exact proportionality of a whole row of B or a whole column of A with the output, not merely a small gap.

* Only `O(X^.981)` integers `X<p≤2X` have **any** transverse hit of a positive terminal or a (15) target. Within (6), §8 shows every such product is either (9) or transverse. In (14) outside (6), partial (single-zero) cancellations with some defect `<p^.48` are not analysed. The estimate counts inputs, not the fraction of a supplied list that pays. In particular no choice of the third site after inspecting both earlier ones can force this product at every sufficiently large hard prime (using the fixed-progression PNT for this interpretation).
* For all starts in (14) with `r≥p^.48`, the same bound holds **without** transversality. This includes the raw alphabet enabling bounded generation in §§4–6. Consequently, allowing arbitrary ordering, repetitions, adjugates and scalar normalization, three raw starts in that alphabet (words of length **exactly three**) do not suffice at almost all primes. There is no exclusion for longer products, and this is not about absence of ES solutions.

**Content and gap estimates.** Use §8.1, with `H=(2X)^.00001` throughout the proof and `M=|μ|≪X^.49 H`. The equations up to (12) are identities, independent of the bound on r. First suppose all three defects are at least `p^.48`. Then `X^.23≤M≤X^.26` for large X. The right sides of (12) are `o(X^.49)`, so as before a zero forces a whole diagonal cancellation and `M≤H²`, impossible. Hence it suffices to count transverse products from now on.

Bound (13) still holds. The two alignment differences there are `O(X^.49 H³)=o(X^.51)`, so the small diagonals are still on the same side. We can suppose they are all at the top: otherwise reverse the word and swap the two diagonals of each letter, using the anti-involution `[a,T;V,b]↦[b,T;V,a]` (adjugate with slot sign change). This preserves (7), interchanges n,h in (15) and preserves transversality (in the cross matrices it exchanges x with z and y with m, up to signs).

For both kinds of targets

    T≪H|x|, H|z|    (each bound),       |x|, |z|≪M H².               (16)

For terminals this follows from §8.1. In (15), write `a=4S_* T−(4h+1)` with local integer `S_*`. Then `x=(q_B−4S_* t_B)T+t_B(4h+1)`. If `n≥2H` the second term is smaller in magnitude than `T/2` and the coefficient of T is odd. Otherwise multiply by `4n+1`: now `(4n+1)x` is an odd multiple of T plus `t_B`, since `(4n+1)(4h+1)=4T+1`. This gives the first bound, and the argument with b gives the other. Divide the second identity of (11) by each nonzero slot to finish (16).

With these larger defect limits the terms on the right of (12) are `O(X^.49 H³)`. The third terms on the left are respectively `O(X^.49 H³ |y|)` and `O(X^.49 H³ |z|)` by (13),(16). Since both large diagonals `Q_A,Q_B` are `≫X^.51`, we obtain

    |x|, |m| ≪ M X^−.02 H⁵,         T,V ≪ X^.47 H⁷.                 (17)

In particular `a≪X^.49 V`, `b≪X^.51 H² V` by `a v_A=m+V q_A` and `b v_B=V Q_B−y` (in the latter use (13)).

**The ratio test.** Fix the six signed slots of A,B,C. Here λ and δ denote a new ratio and tolerance, not the scalings of §§2–4:

    λ=t_A t_B v_C/(v_A v_B t_C),       δ=X^−.02 H⁸.

We must have `λ>0` and `|T/V−λ|≤δ λ`. Indeed

    t_A q_C−q_A t_C=(r_A/μ)x,     q_B v_C−v_B q_C=(r_B/μ)m,
    q_B T/t_B−q_A V/v_A=x/t_B+m/v_A.

Each right side is `≪X^.47 H⁶` by (17), whereas each individual term on the left has magnitude `≫X^.49/H`. Taking ratios gives the claim. The exact equality case will require a different argument: a thin angular interval about a small rational need not be thin on its own ray.

### 9.1. Off the ray

Write `T=e i,V=e l`, `(i,l)=1`, and locally `L=lcm(T,V)=e i l` (unrelated to `L_i` and `L(x)`). For fixed i, permissible l lie in an interval of length `O(δ i/λ)=O(δ H³ i)`. Off the ray, the denominator bound for λ gives `|i−λl|≥1/H³`, so `|l−i/λ|≥1/(H³ λ)`. The ratio test also gives `|i−λl|≤δ λl≤δ i/(1−δ)`. Thus if any such l exists then `δ H³ i≫1`, absorbing the extra 1 in the integer count. There are `O(δ H³ i)` choices.

For terminals `a=4L j−1`, `b=4L k−1`. Thus `j≪X^.49/i`, `k≪X^.51 H²/i`. Given `i,l,j,k`, one needs `p=4i l j k−(j+k)/e`, so the remaining e costs at most `X^o(1)` by divisors. Summing gives `≪X^(1+o(1)) H⁵ δ` inputs for these fixed six slots.

For (15), first choose n,h then `e|(n,h)`, since (7) imposes `a,b≡−1 mod 4V`. Given l, the classes mod `4T,4V` fix one class for each of a,b modulo `4L`, if compatible. Thus there are `O(X H²/i²)` choices for the pair, using `i≤T≪X^.47 H⁷` to absorb endpoint terms. The pair determines p. The same total bound follows since

    Σ_{n,h} Σ_{e|(n,h)} 1/i ≤ Σ_{n,h} Σ_{e|(n,h)} e/(4nh) ≪ log³ X

by writing `n=e n′, h=e h′`; all variables are polynomially bounded. This argument uses the two **actual congruences** of the signed target; a mere negative character would not do.

### 9.2. The exact ray: charge the content to a cross slot

At `T/V=λ`, i,l are fixed, but e is free. Fix T,V and target type. In (15) the choice of n,h costs `X^o(1)` by factoring `4T+1`. Sort `|m|, |z|, M` into dyads of sizes `R,S,N` respectively, each at least 1. Count in this order:

1. `m≡−v_A mod V` gives `O(H R/V)` choices by (13) and `V≤|m|+H`. For now allow every nonzero z on its dyad.
2. The target fixes a mod T, hence x mod T. From `zx=μ t_C T−t_A t_B`, **μ lies in one residue class modulo `|z|/(z,t_C)`** if possible at all: substitute a representative for x and divide the congruence by T. Thus there are `O(1+NH/S)=O(N H²/S)` choices including both signs, by (16). Fix `r_A/μ` at cost `O(X^.49 H/N)`.
3. Use a different determinant identity, from `q_A V=a v_A−m, Q_A T=b t_A−z`:

       r_A T V=t_A v_A + m z−a v_A z−b t_A m.                      (18)

   Write `a=4V w−1`, with `w≪X^.49`. Reducing (18) modulo `|m|` puts w in one class modulo `|m|/(m,4V v_A z)`, and `(m,4V v_A z)≤4H²(m,z)` since `(m,V)|(v_A)`. Thus w costs `O(X^.49 H²(m,z)/R)` including endpoints by (17). It then determines b by (18), hence p. No primality or independence assumption is used.

For fixed m sum `(m,z)` over the nonzero z on the dyad: `≪S τ(|m|)` by summing divisors and counting nonzero multiples. The total is `≪X^(.98+o(1)) H⁶/V` at each T,V. Sum harmonically over e, and sum over dyads. Including `O(H⁶)` choices of the signed slots, the two parts cost

    ≪ X^(1+o(1)) H^11 δ + X^(.98+o(1)) H^12 ≪ X^.981.

The exponents before `o(1)` are `.98019` off the ray and `.98012` on it. This proves the theorem. The `M` in the count cancels: a larger projective denominator gives more possible contents but proportionately fewer remaining choices for `r_A/μ`. It is important not to charge (15) to a hypothetical supply of positive terminals. ∎

**Remaining direction.** Trying to engineer `r_A r_B=μ² r_C` or a large common prime support alone does not address (11)–(12). A different test is to replace the single middle letter by a short *nontriangular* block whose two slots after clearing scalars are both large. For instance, for `W=A X B`, `B adj(W) A` is proportional to `X^−1`; its slots replace `μ t_C, μ v_C` in (11). A lone upper affine seam still imposes `m y=−v_A v_B` and a tiny V at nonzero m,y, independently of the size of its dilation. A pair `X=U(j) L(k)` from §6 with both j,k large escapes that particular argument. Its exact test would be to align `B adj(W) A` with `[1,−j;−k,1+4pjk]` up to scalar, choosing the two ends before the two shears. I do not have a way to force the remaining ties from those two free slots instead of programming a supplied answer.
