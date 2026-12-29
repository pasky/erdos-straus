# MIX — the cheapest additive–inverse edges can be isolated

## §0

Result: The two unpaid parts of a mixed edge are coprime, have opposite signs absent a boundary ★, and give the sharp price test `H < B(p) q₀` below. At soluble hard primes the **globally** cheapest edge can attain equality with no payment on its entire component; even the first J edges can be separate singletons, with no payment on either least restart from **any divisor using any private prime** of the four endpoint inventories.

Label: PROVED (§§1–2, elementary and quadratic reciprocity); Theorem PROVED rel. fixed-AP PNT, Bombieri–Vinogradov, the fixed-dimensional fundamental lemma and upper-bound sieve, Mertens, the divisor bound and quadratic ideal factorization and units. Internal review only; the §5 product-measure argument and sieve constants are at standard-citation level.

Scope: A sufficient step and an obstruction to a selection rule for ordinary ES. The minimum is over [WILD](../z124/WILD.md) edges, **not** all ES trials, charges, negative seeds or windings. The construction varies p only to disprove a method. No proof or disproof of ordinary ES, no eventual ES claim or priority claim.

Review: Cross-lab Opus A, B and C; **HOLD on assertions 3 and 5 lifted**. [A](../../data/z126/xreview/REVIEW_MIX_OPUS.md) `b83f83e56` and [B](../../data/z126/xreview/REVIEW_MIX_OPUSB.md) `65b33c8c4` on `3e886e40e` found the false static deduction (18) (A F1 / B G1; see §8); B also found a nonuniform estimate in §9.4 (G2). [A recheck](../../data/z126/xreview/REVIEW_MIX_OPUS_RECHECK.md) `ff0917c8d` ACCEPT on the G1 repair `1f11db4f0`; [B recheck](../../data/z126/xreview/REVIEW_MIX_OPUSB_RECHECK.md) `d312858b4` ACCEPT on `8402ebb45`, including B's G2 divisor argument and the added §7 Bombieri–Vinogradov bookkeeping. [C](../../data/z126/xreview/REVIEW_MIX_OPUSC.md) `93b343a2b` ACCEPT-WITH-FIXES on `8402ebb45`, verifying both repairs; R1–4 addressed here.

Coverage: A checked §§1–2, the minimum and selected later steps; B focused on §§7–10. C checked the §4 price argument, §§6–10 including §7's written error terms, bands and order of choices (superseding the initial plausibility read), not the external sieve theorems themselves. **§5 was sampled:** A and C checked the large-label test; C checked the two shifted cases and mixed XY exclusions, not the static-mix paragraph or the full product-measure union bound beyond the counts. C also did not check §4's cross-index avoidance. The reports specify finite replays of identities and cases, not a numerical realization of the asymptotic construction or a priority audit.

Triage: BARRIER-SCOPED / METHOD-CX

STATUS delta: none

| Screen | Here |
|---|---|
| F1 odd squares | The determinant H is negative in the prime character. The Jacobi calculation in §2 forbids this incidence for a square on unit labels, without splitting the square input. |
| F2 numerator eight | The two companion labels multiply to `4H+1`; neither the identities nor the price test force the extra factor two. No implication at 8/241 or 8/131. |
| F3 composites | The full three-slot test uses p as a single prime. No assertion for mixtures at composites, or strict II at 4545. |
| F4 restricted | Either ordinary type pays. No ★, fixed gcd or fixed field is required in §2. At 3361 general II holds, not II₁; there is no assumption on a symmetric or specified-center minimum. The adverse primes have a separate ★ by design. |

**Screening.** The short test uses the *actual* valuations on both rows. It is not a class-from-sign inference. The two controls in [CORNERS §3](../z125/CORNERS.md) warn against dropping either the `p` slot or the exponent limits. We retain all three slots even on a quadratic label. Neither an isolated bad row nor the generation and quotient phenomena of [CAT4 §9](../z117/CAT4.md) would by themselves give the global minimum or the cofactor exclusions below. We use no coverage by fixed menus, reflection of signed denominators, relaxation transfer, or mean-to-pointwise inference. The unsolved step is still an actual divisor class at one prime.

## 1. What one is allowed to change

Fix a hard prime p, i.e. in the six classes of `STATUS.md`, and put `χ=(·/p)`. For a positive label `j≡3 (4)` write

    X_j=(p+j)/4,    S_j=(j+1)/4,    Y_j=(pj+1)/4.

For `p∤j`, **testing a label** means testing *every* two-term completion after any of `X_j,p S_j,p Y_j` as a denominator. The equivalent tests are opposite divisors modulo j within any one of

    p X_j,           p S_j,           Y_j.                           (1)

Indeed the remainder is `j/N` in lowest terms with the indicated N; the factorization `(jy−N)(jz−N)=N²` gives the ratio of two divisors of N equal to `−1 mod j`, and conversely. In particular at `X_j` use *both* `a+b` and `pa+b` for `ab|X_j`, not just the first (II) nor just the second (I). This is [ESCAPE §2](../z121/ESCAPE.md).

Use the following two kinds of **mixed** incidences. These are not presumed to pay.

* **XY** ([WILD §1](../z124/WILD.md)): `x|X_k, y|Y_k, x+y=kt`. With `b=Y_k/y`, put `c=4bt−p`. Equivalently take unordered endpoints `k,c≡3 (4)` and require

      H=(kc−1)/4 | X_k X_c.                                         (2)

  Indeed `H=xb, X_c=bt`; conversely split `H=xb, x|X_k, b|X_c` and use `k X_c=Y_k+H`. This recovers the record and reversal exchanges x,b. The third, **square** label q satisfies

      (q+1)/4=X_k X_c/H,      q(kc−1)=p²+p(k+c)+1.                  (3)

  The mixed square projection in WILD §1 is included. In particular `χ(q)=−1`: with `a=X_k/x` one has `q=4at−1`, `qx=pt+y`, `y|(p²+q)/4` (substitute `4by=pk+1`). Thus `p∤q` since `p∤y`. Every prime of `t y` has Jacobi +1 at q by reciprocity and the supplement at two; use `pt≡−y` and `q≡3 (4)`.
* **Static mixes** ([OBSTRUCT §§1–2](../z89/OBSTRUCT.md)): opposite divisors of X and S, or Y and S, at a label. Include all three labels of its incidence, with any role allowed. They are all `<p` for hard p: in that note's notation `p=qQ−4SB≥(5/9)qQ`, `h=4AT−1`, `p≥(4A−1)(4T−1)−4` (minimize at `S=B=1`); the last bound exceeds h except at `A=T=1`, where `h=3`.

One may walk by **any common label**, including changing roles, and apply (1) at *any* visited label. Only the XY edges are priced by H. For an extra restart, from any positive p-unit m use the least positive labels

    [−p]_{4m},   [−1/p]_{4m}.                                      (4)

These are the first X and Y labels with m in their inventories. Later lifts add multiples of `4m`.

## 2. A sharp small-price test at the given prime

Put `P₂=(p²−1)/4`, let `q₀` be the least nonresidue and define

    B(p)=min(q₀², min_{χ(l)=+1, l prime} l^(1+2 ord_l(P₂))).

**Proposition.** An edge (2) with `H<B(p) q₀` gives ES: either `p+1` already supplies a boundary ★, or the edge itself pays by (6) in one of the two orientations. In particular one may use `7 q₀` on all hard classes and `11 q₀` on `p≡1 (840)`. More precisely put

    α=H/gcd(H,X_k²),     β=H/gcd(H,X_c²).

Then

    gcd(α,β)=1,      α β = H/gcd(H,P₂²),      χ(H)=−1.              (5)

Unless `p+1` already supplies a boundary ★, exactly one of α,β is negative in χ. If either is 1 there is an actual completion. The other cases need no implicit bound on k or c.

**Proof.** The numerators α,β are the remaining debts in the two identities

    4/p = 1/X_k + 1/(p Y_c) + H/(X_k Y_c)                           (6)

and its reversal: `Y_c=cX_k−H`, `(c,H)=1`. In particular `α=1` pays exactly as stated, and likewise for β. Also `p∤H`, since `p|H` would require `p|X_k X_c` while `kc≡1 (p)`. At any prime l of H, `X_k` or `X_c` vanishes mod l. Hence `(l/k)=χ(l)` by reciprocity: if `l|X_c` use `kc≡1 mod l`, so `−k` and `−c` have the same symbol. For `l=2` both labels are 7 mod 8. Thus `χ(H)=(H/k)=(−1/k)=−1`.

At l write `h=ord_l H`, `a=ord_l X_k`, `b=ord_l Y_k`, `m=ord_l P₂`. Since `k X_c=Y_k+H`, b truncated at h equals the corresponding truncated valuation of `X_c`. Thus `a+b≥h`. The two debts have exponents `(h−2a)₊,(h−2b)₊`, at most one nonzero. From `Y_k=p X_k−P₂`, if `a≠b` then `min(a,b)=m`; if `a=b` then `m≥a`. In both cases the sum is `(h−2m)₊`. This proves (5).

A negative prime factor of `P₂` would have to be `l≡3 (4)` dividing `p+1`. Then `p=(4C−1)u−1` with `C=(l+1)/4, u=(p+1)/l` is ★. Otherwise every factor removed in (5) is positive in χ. If both debts exceed one, the negative debt costs at least `q₀` in H. In the positive debt, a positive prime l costs at least `l^(1+2 ord_l(P₂))` in H by (5); if all its primes are negative there must be at least two occurrences and it costs at least `q₀²`. These costs multiply by coprimality. Thus (5) proves the test. The displayed absolute cutoffs use `q₀≥11`, `ord₂(P₂)≥2`, and `3,5|P₂` in the hard classes, also `7|P₂` in class 1. ∎

The point of the price is that even a large common piece of the two failed slots has a **known exact** cost, not one paid independently in both directions. The construction below attains the cutoff with two different single primes left unpaid. Sharpness means that both raw debts and even the entire component can be unpaid at equality. It does not refute ES at equality, or require that `p+1` itself be sterile.

## 3. What fails at the global minimum

**Theorem.** Fix integers `J,L≥1` and a prime `r≥7`. There are arbitrarily large hard primes p with `B(p)=r`, in `1 mod 840` if `r>7` and `121 mod 840` if `r=7`. Their first J prime nonresidues `s₁<…<s_J` can be arbitrarily large. At such p:

1. The **entire** list of XY edges through `H≤L r s_J` consists of J edges, one split each up to reversal, with

       H_i=r s_i,     k_i c_i=4 r s_i+1,     (α_i,β_i)=(r,s_i).

   The labels `k_i,c_i` are exactly the least X,Y launches (4) from `s_i`. The global minimum is therefore `B(p) q₀`. Here and below globally cheapest refers only to the nonempty list of XY edges.
2. Each of the J triples `k_i,c_i,q_i` is an isolated component of §1, even **without** the price cap. All three tests (1) miss at all three labels. In particular unlimited role changes through those incidences do not help.
3. For each triple, (1) still misses at **both** launches (4) of each of the four complementary cofactors

       X_k/s,      Y_c/s,      X_c/r,      Y_k/r                     (7)

   (drop i). These are actual factors of size `≍p` for fixed initial data; even factors larger than p are admitted. The test allows a completely new split at the destination.
4. If r is sufficiently large in terms of `J,L`, one may also make (1) miss on the **first L lifts of both classes** in (4) at every nontrivial divisor of every `H_i`, including `H_i` itself.
5. Simultaneously, for some `η>0` depending only on `J,L`, each of `X_k,Y_k,X_c,Y_c` has at least L distinct **private primes** (here meaning primes `≥P^η` in a dyad `P<p≤2P`, each confined to that inventory among the four). For **every divisor m of any of these inventories containing a private prime**, both least launches (4) miss all of (1). Even the first L lifts on the **other** side (Y if m came from X, X if from Y) all miss. This includes arbitrary composite mixtures with any smaller factors of the same inventory. It implies assertion 3. In the case of assertion 4 one may include in this restart conclusion every negative divisor (`χ(m)=−1`) of these inventories, even with no private prime.
6. At every such opposite launch l from a private-prime-using m, an immediate switch back to a **different label from the starting one** on *any divisor of the destination inventory*, even mixing the new factorization with m, costs `>P^(η/4)` in the raw multiplier of (20). This allows unrestricted new lifts (§10). It is a lower bound on that multiplier, not on its unpaid part.

There is a separate ★ at each p. The theorem does not exclude iterating (4) from newly reached labels, later same-side lifts of a private marker, or a distant new choice of edge. Compare [MINIMUM §1](../z122/MINIMUM.md) (different donor height), [ESCAPE §§2–6](../z121/ESCAPE.md) (restricted diagonal range), [FREE §§2–5](../z121/FREE.md) (many charges at one level) and [SHEETS §§1–3](../z122/SHEETS.md) (recursion on negative factors). The global price, closure under the two incidence maps, and the large-cofactor tests are simultaneous here.

## 4. Initial data and the three scales

Choose `r,J,L` first. Use the extra labels for assertion 4 only when r is sufficiently large. Constants in the **number** of labels and linear forms depend only on `J,L`. Take K sufficiently large after r, and J distinct primes

    K<k_i<2K,     k_i≡3 mod 16,      k_i≡−4 mod r²,    k_i≡2 mod 9.

Take U sufficiently large after K, and J distinct primes `U<s_i<2U` with

    s_i≡r mod 4,    s_i≡1 mod r,    4r s_i≡−1 mod k_i,     c_i=(4r s_i+1)/k_i.

Use fixed-AP PNT. Fix `B_*` sufficiently large in terms of `J,L,r` **before** K. We may take the part of `S_k,S_c` supported on primes `≤B_*` to be exactly 3,2 respectively. Indeed at each odd prime through `B_*` other than 3,r first choose k a unit not −1, then choose s a unit avoiding `4r s+1≡−k`; at 3 the latter avoidance is automatic, at r neither label is −1. The 2-parts follow from the choices modulo 16. Extra finite choices below can be made before ordering the `s_i`; relabel together afterwards. Thus `c_i≡7 mod 16`, `c_i≡−1/4 mod r`; `k_i<c_i<U` since `4rU/(2K)<c_i<(8rU+1)/K` and we take `K>9r, U>K²/r`. We will impose

    p≡1 mod 8,      p≡1/4 mod r,      p≡−k_i mod s_i.              (8)

These imply `X_k,Y_c` divisible by s, `X_c,Y_k` by r. The reverse assignments are impossible: `k≠c mod s` and `−4≠−1/4 mod r`. Quadratic reciprocity gives `χ(r)=1` and `χ(s)=(-k/s)=(s/k)=−(r/k)=−1` since `(r/k)=(−k/r)=1`.

The **fixed labels** (as p varies) are k,c for every i. For assertion 4 also include the first L labels on each side at `r,s_i,r s_i` as specified by (8). At r these are `≫r` and `O_L(r)`: the two residues are `−1/4,−4 mod r` adjusted to `3 mod 4`, the latter being `3r−4` if `r≡1 (4)` and `r−4` if `r≡3 (4)`. At s or `r s` they are of the form

    k+4h s   or   c+4h s,            0≤h<r L.                       (9)

For assertion 4 also take both labels in (9) through `0≤h<3L`, covering the first L lifts for `2s,3s` on both sides. Only `O(L)` values of h per i are used. Take one copy of each fixed label. The data can be chosen to satisfy the following auxiliary conditions:

* At (9) no `s_j` other than the indicated s divides a label or divides either numerator `p+j′, p j′+1` at that label `j′`. Its own s divides just the X numerator on the first family and just the Y numerator on the second. No `s_i` divides any label or either numerator on the r list.
* For any fixed `B_*` chosen in terms of `J,L,r` before K, all labels (9) with c or `h>0` have their part supported on primes `≤B_*` bounded independently of U.

Indeed every possible form in (9) is a nonconstant affine function of s except k. For the second condition fix a progression for s by taking any one admissible prime and preserving one digit beyond all the valuations through `B_*` of all these nonconstant positive forms (clear the fixed denominator k). Include `s mod r` in these choices, so the list is fixed. For the first condition, after fixing `s_j`, the residues to avoid modulo `s_j` are `0,k_j,c_j`; among primes `s_i` in the interval this costs boundedly many choices per nonconstant form, by size and nonzero slope. The constant k is distinct from the other k's and much smaller than the c's. The same count over pairs of indices in the independent PNT lists excludes a vanishing fraction of tuples. The assertions at the label's own s and at the r list follow by size. This also ensures distinct endpoints across i.

We take p a unit square at every prime through a cutoff `T₀>L r max s_i` except the s's. Increase `T₀` arbitrarily to include all prime factors of the fixed labels, their successors, the fixed coefficients and pairwise nonzero resultants of the numerators in (1), and all small primes needed in §7. Here “unit square” means modulo that prime. At primes `≤B_*` other than r we take p sufficiently close to 1, in particular `1 mod 840` away from r, with valuations deep enough to give `B(p)=r` by §2 (take `B_*≥max(7,r)`). The primes s are exactly the first J nonresidues. For any edge of price at most `L r max s_i`, (5) forces some `s_i|H`. This applies even to paid edges (`α=1` or `β=1`), using `χ(H)=−1` directly, with no restriction on `p+1`. Hence one endpoint is k modulo `4s`, the other c modulo `4s` by (2),(8). Both are the least lifts. Every other lift raises H by at least `s k`, more than the entire cutoff for K large. This proves assertion 1 once the progression is realized; the splits and debts follow from the exclusive assignments in (8).

## 5. Payment and extra-edge exclusions using the whole remaining factors

Here are details of choosing the progression. At r and each s choose a further digit making their valuations in every X,Y at the fixed labels at most one. For s this avoids a bounded number of lifts. At r there are just the main endpoints if r is small: the congruence for `X_c` to have higher valuation depends on `c mod r²`, and that for `Y_k` on `k mod r²`. To keep these choices compatible even for large J and small r, take all k **in one common class mod `r²`** lifting `−4`, and all s **in one common nonzero class mod r**. These are allowed refinements of the PNT choices in §4. Thus there are at most two exclusions at r for the main list; for assertion 4 take r sufficiently large relative to the number of labels.

At all primes `B_*<l≤T₀` except the s's require p a nonzero square avoiding all X,Y zeros modulo l on the fixed list. Take `B_*` sufficiently large in terms of its length. At the small primes other than r we already required p close to 1, so X,Y have the same valuations there as `S_j`. Thus at a fixed label j put `S=S_j`, let D be the part of S supported on primes `≤B_*` other than r, and `w=S/D`. Write

    X_j=D λ R,       Y_j=D μ T,       R≡p w/λ,   T≡w/μ  mod j.        (10)

Here λ,μ contain only the special primes r and the s's according to their exact assignments, and R,T are separate remaining factors. In particular `(λ,μ)=(s,r)` at k and `(r,s)` at c. At `k+4h s` only λ contains s, at `c+4h s` only μ does. At the labels from r alone neither contains an s. Every fixed label has `χ(j)=+1`, since no s divides it. The Jacobi symbol at j of any factor of S is +1; for any divisor z of `X_j Y_j` it equals `χ(z)` by reciprocity and the supplement at two. In particular p has symbol +1, r (when used) has +1 and s has −1.

We can and do choose the free digits of p to avoid at **all labels (9)** the following equations modulo j whenever the total exponent of p after (10) is nonzero:

* a ratio `−1` on `p X_j` or `Y_j` using each remaining factor (R or T) wholly with exponent `0,1,−1`;
* at k and c, `4 p^e x b≡−1`, `x|X_j, b|Y_j, e=0,1`, using R,T wholly or not at all. These equations include any opposite pair between `p X_j,Y_j`, by writing the Y divisor as `Y_j/b`.

In particular the mixed equation to be excluded except at its intended pair is

    4 p^e x b ≡ −1 mod j,       x|X_j, b|Y_j, e=0,1.                (11)

Also impose the fixed exclusions (22) of §9 at k and c; the count justifying these choices is given there.

For clarity, λ, μ, D and w are fixed before these exclusions. For a label j the number of equations is `j^o(1)` by the divisor bound (r fixed). The nonzero exponents have magnitude at most two; (22) also excludes only `j^o(1)` unit classes. The part `j₀` of j supported on primes `>B_*` is j at k and `≫_{K,r,J,L} j` for the other growing labels by §4. On `j₀` the independent choices above, with arbitrary further lifts, give at least `j₀^(1−o(1))` classes (at least a fixed proportion at every prime). Each unit equation discards at most `2^ω(j₀)` of them. Use the uniform product measure on all these allowed prime-power digits, with enough precision to fix p modulo every j. Even when labels overlap, the union bound first at the large k's, then on the U scale, leaves positive measure. We need no such choices for the r-only list.

We check the remaining equations using only whole factors. The `p S_j` tests always miss by symbol. On the r-only list all factors used as wholes on either face have positive symbol, so there is no hit. At (9), in a ratio on `p X_j` or `Y_j` only the side containing s can hit, and the net exponent of s must be odd. Invert so it is 1. If g is the exponent of the remaining factor on this side, the exponent of s from its explicit copy is `1+g`; hence `g=0` or `−1`. The multiplier `w^g` can be included in the denominator of a ratio on S, since the original D divides S with complementary factor w. At total p exponent zero we therefore need

    s r^z a/b ≡ −1 mod j,       ab|S,      −1≤z≤2,                  (12)

with `z=0` unless r also occurs in the same inventory.

**Large-label check for (12).** If for growing j, `ab|S` and `a/b≡U/V mod j` with fixed coprime positive U,V, then either `Va=Ub`, or `V=4U b² d` or `U=4V a² d` with `S=abd`. Indeed in a nonzero multiple one of a,b is `≫_{U,V}j`, so the other and d are bounded. Multiply by `4bd` or `4ad` and use `4S≡1`. In particular the odd part of `UV` divides `S²` in all cases. We apply this for fixed coefficients or for a finite set of them fixed before growing the relevant label.

At k,c equation (12) reads `a/b≡4r`, impossible since `r∤S`. For the extra labels with `h>0`, keep K fixed while U (the scale of §4) grows:

* At `j=k+4h s`, the required ratio is `4h/(k r^z)`. Its reduced denominator contains the prime k. But `k|j+1` requires `h≡r mod k`, hence `h=r`, since `4r s=kc−1` and `k>rL+r`. In this exception `j≡k mod r` so `z=0`, and r survives in the numerator but `r∤S`.
* At `j=c+4h s` put `N=r+hk`, so `k j=1+4sN`. The required ratio is `4N/r^z`. If `r|N` then `r|h`, hence `j≡c mod r` and `z=0` since the s side is Y. In all cases `4N` divides the reduced numerator U, and V is odd. Hence the large-label check gives `N|S²` including its 2-part: in the nonzero case only `U=4V a² d` is possible. Thus `N|(k+1)²` by the displayed identity and thus `N|(h−r)²`. This forces `h=r` by size. Then `r|N` but `r∤S`.

**Mixed edges at k,c.** With only whole factors, after excluding nonzero p exponents, the possible equations are

    4 E λ^a μ^b ≡ −1 mod j,      E|S²,    a∈{0,1},    b∈{−1,0,1}.

Indeed `e=0`, R is absent, and the w from T, if present, multiplies a product of two divisors of D, still dividing `S²`. For `i=0,1,2` the congruence `E≡r^i mod j` forces `E=1,i=0`. For `E≤S` this uses `r∤S`, `j>r²`. Otherwise `F=S²/E<S` satisfies `16 r^i F=1+n j`, with `1≤n≤4r²`. Thus `F|(n−1)²` since `F|(j+1)²`. As `F≫_r j`, necessarily `n=1`, impossible because `4∤S` at k,c.

At k the symbol forces `a=1`, so `E≡r^(1−b)`; at c it forces `b=±1`, giving `E≡r^(1−a)` for `b=1`, and `S²/E≡r^(1+a)` for `b=−1`. Thus in either case `a=b=1,E=1`. This uses exactly the two explicit primes, giving the original XY edge and no other contact. And there is no static mix at these labels: if an X or Y divisor is opposite an S divisor, the same opposite test on that respective inventory would follow if the S divisor were in D, but S need not equal D. To cover **all** S divisors we add to the exclusions above the equations `x/t≡−1` for `x|X_j` or `x|Y_j`, `t|S`, on k,c with a nonzero p exponent. This costs just `j^o(1)` more. For zero exponent, write `t` by complementing it in S, so `4 x (S/t)≡−1`. In X only k can contribute and R must be absent, hence `4 E s≡−1` with `E|S²`, impossible by `E≡r`. In Y only c can contribute: if T is absent the same test applies; if T is used and the explicit s is absent, use instead `Y_j/x` and `S/t` as the opposite pair (both total inventories reduce to `1/4`). This gives the absent-T case.

## 6. The square label is not a way around the component

Work with fixed `H=rs, k,c`, and p sufficiently large. `q=(p²+(k+c)p+1)/(4H)` has negative sign, so neither k nor c can play the role of a square label, by §1 and `χ(k)=χ(c)=1`. Any other edge with square label q has endpoints a,b satisfying `q(ab−1)=p²+p(a+b)+1`. Since `a+b≤ab` for `a,b≥3`, the product is bounded. Comparing coefficients for large p forces `{a,b}={k,c}`.

Nor can q be an XY endpoint. Otherwise let d be its partner and f the new square label. Then

    (fd−p)q=p²+p d+f+1.

Since each of f,d is at most `fd/3`, this gives `fd=p+O_H(1)`. Write `e=fd−p`. If `d=o(p)` along a sequence then `e=4H` eventually and `f=p(k+c−d)`, impossible since `0<f<p`. Otherwise on a subsequence `d≫p`, so e and f can be fixed. Substitution of `d=(p+e)/f` gives a polynomial identity whose quadratic and constant coefficients require `e/(4H)=1+1/f=f+1`, forcing `f=1`, impossible since `f≡3 mod 4`. The static mixes of §1 have all labels below p.

For (1) at q we include the details since a large label alone does not exclude a payment (compare [MINIMUM §3](../z122/MINIMUM.md)). At X, a pair with no p is impossible since `X_q+1<q`. Otherwise write `X_q=Dab`, `pa+b=q t`, `(a,b)=1`. Then `b|a+t` by reduction modulo b and `p∤b`. With `j=4Dtb−p` we have `q j=p²+4D b²` and `b²≤ab+bt`, whence `4D b²≤q+j+2p`. Thus `4H+o(1)≤j≤4H+1+o(1)` contradicts `j≡3 mod 4`.

At S write `S_q=Dab`, `a+p b=e q`, so `j=4D e a−p` gives `q j=p+4D a²` and `4D e a=O(p)` since `p b≥(3/4−o(1))e q`. At Y write `Y_q=Dab`, `a+b=e q`, `a≤b`, so `j=4D e a−p` gives `q j=1+4D a²` and again `4D e a=O(p)`. In both cases `j>0` and

    q j = (p+j)²/(4D e²) + p or 1,                                 (13)

respectively. Hence j and then `D e²` are bounded. A polynomial identity would require the same quadratic and constant coefficients, impossible as `j≥3`. Thus q supplies no exit.

## 7. The private factors, including two at once

This justifies the use of (10) without an assumption of prime tails. The one-inventory argument follows [ESCAPE §6](../z121/ESCAPE.md); we also have to prevent **additional** XY contacts, whose two divisors can both cut a tail.

Complete the congruences to one progression of modulus M. Include all primes through `T₀`, with exponents high enough to make each R,T in (10) an integer and a unit at every prime of M, and fix all residues and tests already imposed. Add a fresh prime `f≡15 (16)`, sufficiently large, and prescribe `p≡−4 mod f` (at −4 the numerators do not vanish). This gives ★ with `u=4, B=(p+4)/f, C=(f+1)/16`; f can be taken larger than all the fixed data. The affine forms R,T have distinct rational roots `−j,−1/j` and are counted once each. Off M the slopes are units and roots distinct, also from 0. Call their number n, bounded in terms of `J,L` alone.

For `P<p≤2P` take `z=P^η`, η sufficiently small in terms of n. The lower-bound sieve on primes in the progression with each of the n tails z-rough gives

    ≫ₙ η (P/M) V,       V=∏_{l<z, l prime, l∤M}(1−(n+1)/l).         (14)

Use the fixed-dimensional fundamental lemma at level `P^(1/3)`, Bombieri–Vinogradov for fixed M, and Mertens. Include all primes `≤2n+10` in M. On primes in the progression the dimension bound n holds uniformly: away from M at most n reduced unit classes are removed mod l, and the product of `(1−n/(l−1))⁻¹` over primes from y to x away from M is `≤(log x/log y)^n(1+O_n(1/log y))` by Mertens (omitting factors only decreases it). The prime sieve product is `∏(1−n/(l−1))` and the unsieved count has scale `P/(φ(M) log P)`, giving (14) since `∏_{l|M}(1−1/l)=φ(M)/M`, `log z=η log P`, and all primes of M are below z eventually. Take η small enough that the lower main factor is at least 1/2. Constants in (14) are independent of the later fixed arithmetic data, with onset allowed to depend on them.

For bookkeeping, write `E(q)` for the maximum absolute discrepancy over reduced classes in the dyad against `(li(2P)−li(P))/φ(q)`. A squarefree sieve divisor d coprime to M prescribes at most `n^ω(d)` classes mod `Md`. For fixed dimension take weights bounded by `C_n^ω(d)` including that multiplicity. For any fixed A the total error at this level is bounded by

    (∑ E(Md))^(1/2) (∑ C_n^(2ω(d)) E(Md))^(1/2)
      ≪_{A,n} (P/log^A P)^(1/2) (P log^O_n(1) P)^(1/2).

The first sum uses `M P^(1/3)≤P^(1/2)/log^{B(A)}P` eventually. In the second, the trivial dyadic bound gives `E(Md)≪P/d` in this range (use `q/φ(q)≪log q`), then the Euler product for the harmonic sum. Taking A sufficiently large in terms of n gives `o(η P V/M)` for each fixed M,η. This calculation also applies to the nonconstant number of excluded classes per prime in the band upper sieve below.

**Many private primes.** We can require at least L distinct primes in each tail at negligible fixed fractional cost. Choose θ sufficiently small in terms of n, then a small fixed `b∈(0,1)` and use the L disjoint prime bands `[P^(θ b^i),P^(θ b^(i−1)))`, `1≤i≤L`. Take η below `θ b^L`. To miss a band at one tail, in addition to the conditions at primes below z we can sieve out one more residue per prime in the band, all off M for P large. The **prime** upper-bound sieve at the same level `P^(1/3)` gives `≪ₙ b η (P/M) V` by Mertens: multiply the prime sieve product by `∏_{band}(1−1/(l−1))≍b`. The dimension is at most n, the same Bombieri–Vinogradov bound applies, and the level-to-largest-prime ratio in logarithms is at least `1/(3θ)`. Choose b small enough that the sum of these losses is below one tenth of (14). The choices are uniform for the bounded list lengths.

Here are useful uniform upper bounds. If a product D of z-rough divisors is assigned to specified tails (coprime between distinct tails), this fixes p in a single progression modulo `MD`. When `D≤P^(1−δ)` for fixed `δ>0`, the integer upper-bound sieve on p and all tails there costs

    ≪_{n,η,δ} P V/(M D).                                           (15)

Indeed sieve to `P^min(η,δ/C_n)` at level `P^(δ/2)` with `C_n` sufficiently large. The smaller sieve range costs just a constant by Mertens, and interval errors `O_n(P^(δ/2) log^{O_n(1)}P)` are absorbed. Distinct tails have no common z-rough prime by the resultant pins. Also z-rough integers in `[z,O_M(P)]` have harmonic mass `O_η(1)`, and in any given unit class modulo a fixed j this is `O_η(1/φ(j))` uniformly once P is sufficiently large relative to j,M. On a dyad of size Z use the one-dimensional upper sieve at `z^(1/10)` on the progression, giving `≪ Z/(φ(j) log z)` by Mertens. The harmonic mass with no congruence in `[P^(.5−δ),O_M(√P)]` is `O_η(δ)` for fixed `0<δ<.1` by the same dyads.

For a ratio at (1) using a **partial** tail, group its prime occurrences according to exponents `−1,0,1`. Remove the largest product using the known whole-tail residue. The remaining two groups A,B have `AB≤O_M(P^(2/3))`, and we can name them so that `A>1`. For fixed other choices the equation is `A^u B^v≡d mod j`, `1≤|u|≤2`. The same bound works for a single divisor in the extra static mix test. Apply (15), then sum with harmonic weights over B and at most `2^(ω(j)+1)` possible unit classes of A (indeed `2^ω(j)` suffices even for `|u|=2` since j is odd). The loss is at most

    O_{J,L,η}(τ(S_j)^2 2^ω(j)/φ(j)) · P V/M                         (16)

per label, including all choices of D-parts in (10), explicit prime slots and exponent allocations. This groups occurrences, not just distinct primes.

For an extra XY contact first discard any tail with a divisor in `[P^(.5−δ),O_M(√P)]`, the upper endpoint large enough to include the square root of that tail. By (15) with, say, exponent margin .3 and the harmonic bound, this costs `O_{n,η}(δ) P V/M` over all tails. Choose δ sufficiently small **after** η. Now represent each proper divisor used on either side by the smaller of it and its complement, recording the orientation. With one or both tails partial, the product of the retained smaller factors is `≤P^(1−2δ)`. Substitute the known whole residues for complements in `4p^e x b≡−1`; one nontrivial retained factor occurs with exponent `±1`. Apply (15) with margin δ and sum as above, giving (16) with a constant allowed to depend also on δ. No independence of the two tail divisors is assumed.

Since the coefficient in (16) is `j^(−1+o(1))` up to these constants, take r large enough first when requiring assertion 4, then K large enough, then U. Without assertion 4 all tested fixed labels tend to infinity with K or U even at r=7. All losses together can thus be made less than half of (14). This gives the simultaneous tests on all fixed labels. It remains to justify the extra *moving* labels in assertions 3 and 5.

## 8. Affine tests for moving labels

Let `p∤l`, `l≡3 mod 4` and

    A l=B p+N                                                        (17)

with A,B,N **fixed** positive integers, so `l≍p`. Here are two tests needed below; they follow the elimination of [ESCAPE §5](../z121/ESCAPE.md) and [MINIMUM §4](../z122/MINIMUM.md), with the exceptional integral root retained. The identities also hold with variable coefficients, but the exceptional count below is not asserted uniform in them.
* At `S_l` the p slot is necessary by size. Take `D D′=S_l²`, `4D≡−p mod l` by the ratio test. Then

      4B D=N+v l,     4N D′=B+v′ l.

  For large p, `v,v′≥0`. Zero gives `4B|N` or `4N|B` respectively. When both are positive, multiplication gives `(N+v l)(B+v′ l)=NB(l+1)²`. Thus v,v′ are bounded and for large p this is an identity; comparison of roots gives `v=N,v′=B`. In particular `N|B(l+1), B|N(l+1)`, requiring

      N|B(A+Bp),     B|N(A+N)                                      (18)

  by multiplying by A and substituting `A l=B p+N`. The first half `N|B(A+Bp)` is **not used downstream**. For the growing-n count §9.1 uses `N|B(l+1)` directly, and for bounded n on row one it uses `B|N(A+N)`. **Correction (Opus A, F1):** `N|B(A+B)` in the original pin does not follow. At `p=409, j=7, n=1, m=104, u=2, l=119`, the first row of §9 has `(A,B,N)=(7,2,15)`. Here `S_l=30, D=225, D′=4` give `4D+p=11l`, but `15∤18`. We neither assume `p≡1 mod N` nor attempt to impose it in the construction.
* At `Y_l`, use `Y_l=dab`, `a≥b`, `a+b=e l`. Then

      v=(4db²+1)/l,   4deb=p+v,   4db(Bve−A b)=Bv²−Nv+A.           (19)

  Outside `O(P^(2/3+o(1)))` inputs even among integers in the dyad, v must be a positive **integer** root of the last quadratic. To see this, for `v≤P^(2/3)` with nonzero right side, the divisor bound gives `P^o(1)` choices of d,b then determines e and p. Otherwise `4deb≤2p+O(1)` by `b≤2Y_l/(e l)`, giving `v≪P/(d e²)+1/l` and `d e²≪P^(1/3)` for the larger v. For each d,e put `D=Bd, W=D e²−A`. Then

      D(a−b)²=W l²+N l−B.

  Negative W is impossible and zero gives `O(√P)` possibilities over boundedly many d,e. For `W>0` write `U=2W l+N`, `V=a−b≥0`. The identity `U²−4DW V²=N²+4BW` places `V/U` within `O((1+W)/(WP)²)` of `1/√(4DW)`. Distinct ratios are separated by `≫(WP)^(−2)` and equal ratios give equal U. This costs `O(1+W)=O(P^(1/3))` per d,e and proves the estimate. Constants here may depend on all fixed data.

## 9. Splitting the cofactor: every divisor using a private prime

Here the coefficients of the affine tests can grow almost as fast as p. The scale P, the cutoff `z=P^η` and the discarded central band are those of §7; take `η<.01`. Fix an endpoint `j=k,c` and any `m|X_j` or `m|Y_j` containing a prime `≥z`. Thus m may be composite. On the corresponding side the first label is j since `j<4m`. At any of the first L opposite launches l there is a positive u with

    j l = 4 u m + 1,      u<L j,       (u,j)=1.                    (20)

Indeed `l≡j⁻¹ mod 4m`; equivalently u is the least positive `−1/(4m) mod j`, plus a multiple of j. In particular `l≍m`. Constants below can depend on all fixed data. Write n for the other factor on the source row. There are two possibilities:

| source | target inventory | affine form `A l=B p+N` |
|---|---|---|
| `X_j=m n` | `Y_l=m(n l−u)` | `A=j n, B=u, N=n+ju` |
| `Y_j=m n` | `X_l=m h, h=(n+u)/j` | `A=n, B=u, N=h` |

These follow by substitution; on the second row `j|n+u` by (20). Always `n≍P/m`. Also `p∤l` for sufficiently large P since `B p+N=A l` and `0<N=o(p)`. The following strict test holds on both rows:

    u ∤ m n².                                                      (21)

Otherwise `u m` divides the source inventory squared and `4u m≡−1 mod j`, a hit at j: in X use the p slot, in Y divide by `Y_j≡1/4 mod j` to get an opposite ratio. Again, no primality of m is needed. The impossibility of this **same pair** will discard several otherwise unsieved identities.

**Fixed exclusions (including the F1 repair).** On the first row, if `n<z`, then `n|m₀ S_j` with `m₀=s,r` at `j=k,c`, respectively, by (10) and roughness. For each `n|m₀ S_j` and `1≤u<Lj` with `(u,j)=1`, impose the following list in §5:

    Exclude p≡−n/u mod j if n+ju|n²(j²−1) or u|n²(j+1).              (22)

The congruence is necessary from `4mn=p+j` and `4um=jl−1`. We keep `u=1` in the list for simplicity, although (21) already rules it out at any actual launch. The first exclusion is for the independent identity in §9.3. The second is new and uses the **second** condition in (18) for §9.1. For each n, each divisor of `n²(j²−1)` gives at most one forbidden u in the first test, and each divisor of `n²(j+1)` gives one in the second. Every u tested forbids at most one unit class of p **modulo j**. In total the cost at j is at most

    τ(m₀ S_j) τ(m₀² S_j²) (τ(j²−1)+τ(j+1)) = j^o(1).

Even when `m₀=s≫k`, the extra prime multiplies the first two divisor bounds by at most 2 and 3. Thus §5 imposes both tests before the sieve by the same union bound, without any further pins modulo `N=n+ju`, regardless of its factors. In the example at 409 the new test excludes `u=2|1²(7+1)`.

We show that the extra bad inputs cost `O(P^(1−ε))` even counting integers, for some `ε>0`, **after** the fixed pins, roughness, (21), and the central discard in §7. This is negligible in (14). Use dyadic intervals `m≍M₁` with `M₁≫P^η`. No primality distribution estimate is needed for m. Set `γ=min(δ/8,η/8)` with δ from the central discard. We may assume

    m<P^(.5−δ)    or    m>P^(.5+δ/2).                               (23)

For this, use the central discard in §7 with width `2δ` instead of δ, choosing δ correspondingly small. The part of m in its tail differs from m by only a bounded factor. If (23) fails, this part and its complementary divisor in the same tail are both `≫P^(.5−δ)`, and the smaller is at most the square root of the tail. Constants here may depend on the progression. All applications of the divisor bound below are to nonzero integers of size polynomial in P.

### 9.1. Static slot on either row

For `m≤P^.99` fix m and u, hence l. A hit fixes p in `P^o(1)` possible classes mod l by the static ratios, and m already fixes p modulo m with `(m,l)=1`. Thus each dyad costs `≪P^o(1)(P/M₁+M₁)`. Otherwise `n≪P^.01`. The static computation of §8 still applies: for positive `v,v′` the relation

    (N+v l)(B+v′ l)=N B(l+1)²

has `vv′≪P^.01`; the coefficient of l in the difference is `O(P^.02)` and `l≫P^.99`, so it is an identity. Hence `v=N,v′=B`, and both (18) and the original divisibilities `N|B(l+1), B|N(l+1)` hold.

On both rows `4B|N` would give `u|n`, contradicting (21). On row one `4N|B` is impossible, and on row two it requires `4h|u`, so n is bounded in that case.

**Growing cofactor, both rows.** For `z≤n≪P^.01` with both v's positive, multiply `N|B(l+1)` by j and use (20):

    N | u(4u m+j+1),    N=n+ju on row one, N=h on row two.

For fixed n,u, this restricts m to at most `gcd(N,4u²)≤4u²` classes modulo `N≍_j n`, and `m≪_j P/n`. The sum of `O_{j,L}(P/n²+1)` over this range is `O_{j,L}(P/z+P^.01)`. Each m fixes p from the source formula. This saves a power without replacing p by 1 anywhere.

**Bounded cofactor, row one.** For `n<z` use `B|N(A+N)` in (18). It gives

    u | (n+ju)(jn+n+ju),     hence     u | n²(j+1).

This contradicts the second exclusion of (22). This completes the row-one static test.

**Bounded cofactor, row two.** For `n<z` we have `n|m₀ S_j` with `m₀=r,s` at `j=k,c`; this includes the case `4h|u` for large P.

For positive v's let `g=(u,h)`, `U=u/g`, `V=n/g`, `H=h/g`. Then

    U+V=j H,      (U,V)=1,      U|j+1,      V|m₀ S_j.

Here `u|h(l+1)` gives `U|j+1` by (20) and `(u,j)=1`. If `j=k` or `s∤V` then `UV|r(j+1)` and one variable is at most `2r+1`. The other divides `r(j+1)`, hence divides r times the sum of H and the smaller variable. This is impossible for large j since `H≤r(j+1)/j+1`. If `j=c, V=s t`, then `t|S_j` and `Ut|j+1`. Now `4r U≡t mod j` by `4rs=kc−1`. Equality is impossible since `r∤S_j`. Otherwise `U≫_r j`, and multiplying by `(j+1)/U` gives `4r=t(j+1)/U` by boundedness, again impossible since `r∤j+1` and `t|j+1`.

For `v′=0` we have `4h|u`, `u/(4h)|S_l²`. Put `U=u/h, V=n/h`; then `U+V=j`, `(U,V)=1`, `U|4(j+1)²` by (20), and `V|r(j+1)` (at c, `s>j>V`). Hence `U V²|4r²(j+1)²`. If `V≥j/2` then U is bounded, impossible since `V|r(U+1)`. Otherwise `V≪_r√j`, and `a=4(V+1)²/U` is a bounded positive integer. Since `V/(V,r)|j+1`, reducing `a U=4(V+1)²` modulo `V/(V,r)` shows `V/(V,r)|a+4`. Now V is bounded too, impossible. This finishes the static slot.

### 9.2. The destination inventory containing m

**Row one.** Put `Z=n l−u`, so `Y_l=m Z`. Split the prime occurrences in any opposite ratio into those from m and those from Z, including unused occurrences. Use local letters

    m=a b c′,   Z=d R T,    a R+b T=e l,   a R≤b T.

No coprimality is needed in this allocation. From (20), `Z≡−u mod l` and `4Y_l≡1 mod l`, we get

    d a R e ≪ P/c′,       b|e−j a R,        l|d a R²−u b,
    l|4d a² c′ R²+1,                       l|4d b² c′ T²+1.         (24)

Indeed `e l≤2bT` and `Z≍P`. Equality `e=j a R` would give `bT=4u m a R`, hence `u|Z`; equality `d a R²=u b` gives `u|a Z²`. Both contradict (21) since `(u,l)=1` and `Z≡n l mod u`.

If `c′≥z`, enumerate `d,a,R,e` at cost `≪P^(1+o(1))/z`. Then b and l have divisor-many choices by (24), recovering m and p (`T` comes from the sum and n from Z). Otherwise `c′` is bounded: all divisors of the source inventory below z divide a fixed integer by (10).

* If also `b<z`, b is bounded. Eliminate a using (20): `l|R−4u b² c′ T`, with equality impossible by (21). For `t=min(R,T)` and the nonzero signed quotient f of that difference by l we have `d t |f|≪P/M₁`, since `Z≍P`. These three parameters give divisor-many l: use the last test in (24) for `t=T`, or `l|d R²+4u² b² c′` for `t=R` by squaring (20) modulo l in the penultimate test. This again determines p up to divisor-many choices.
* If `b≥z` and `e≥P^γ`, fix `d,a,R` with `d a R≪P^(1−γ)`. The penultimate test gives divisor-many l, hence b. Count e in its class mod b by `O(P/(d a R z)+1)`. This saves a power after summation.
* If `d≥P^γ`, take d on a dyad of size D and fix `a,R,e` with `a R e≪P/D`. Then b has divisor-many choices; `m=a b c′` is now known, fixing l by (20). The penultimate test leaves only `O(D/M₁+1)` choices for d since its coefficient is a unit. The total `≪P^o(1)(P/M₁+P/D)` saves a power.
* Otherwise `d,e<P^γ`. Since `R≤e l/a`, `T≤e l/b`, we have `P≪Z≪d e² m` with `c′` bounded, so `n≪P^(3γ)<z`. Hence n is bounded. Apply the fixed-coefficient (19) at `A=j n, B=u, N=n+ju`. The quadratic factors as `(v−j)(uv−n)`. An integer root `n/u` contradicts (21). At `v=j`, the definition of v would give `(jl−1)/4=u m|Y_l²`, hence `u|m Z²`, also impossible. The exceptional set in §8 is acceptable for the bounded list of n.

**Row two.** Here `X_l=m h`. In II write `m=a b c′`, take `R T|h` with `l|a R+b T`. In I write `D|X_l², 4D≡−1 mod l` as `D=a² c′ R`, `m=a b c′`, `R|h²` (allocate each occurrence in m with exponent 2,0,1 respectively). In each case fix `h≪P/M₁` and its indicated divisors, and dyadically sort the three parts of m. One part is `≫M₁^(1/3)`. Leave it free, fixing the other two. In the following table l divides the given expression, which is **independent of the free part**, by (20):

    free       II                         I
    a          4u b² c′ T−R               R+4u² b² c′
    b          4u a² c′ R−T               4a² c′ R+1
    c′         a R+b T                    a R−u b

Zero in any entry would require `u|m h²`, contradicting (21) by `j h=n+u`. Thus l, which recovers m and p, has only divisor-many choices. The total count is `≪P^(1+o(1))/M₁^(1/3)`.

### 9.3. The other X slot (row one)

In II write `X_l=dab`, `a≤b`, `a+b=e l`. Then `p=(4dae−1)l−4da²` and `dae≪P/M₁`. Since `m|p+j`,

    m | 4dae−1−4jda²+j².

If the right side is zero, `p+j=(4da²−j)(jl−1)` forces `u|n`, impossible. Thus fixing `d,a,e` determines m up to a divisor count, saving a power as before.

In I use `X_l=dab`, `l|4da²+1`. In the large-b subcase of I, `b≥P^γ`, fix d,a with `da≪P^(1−γ)`; there are divisor-many choices for l, giving m. Since `m|4jdab+j²−1`, b lies in `O_j(1)` residue classes modulo m (`gcd(4jda,m)|j²−1`). Summing `O(P/(da M₁)+1)` gives a power saving. In the remaining subcase of I, `b<P^γ` forces `da=X_l/b≫P^(1−γ)`. Dyadically sort d and a, and call the larger scale W, so `W≫P^(.5−γ/2)`. For `m<P^(.5−δ)`, fix m,b and the smaller variable. The larger one is in `P^o(1)` classes modulo `m l`: combine the last congruence (again at most `j²−1` classes modulo m) and `l|4da²+1` by CRT, using at most `2^ω(l)` unit square roots. The dyadic cost is

    ≪ P^o(1) M₁ (P/W) (W/M₁²+1),

which saves a power. For the other range of (23) fix b, n and the smaller variable, at cost `≪P^(2+o(1))/(W M₁)`, again saving a power. Use

    4u d a b = (jn+u)l − (n+ju).

If a is to be recovered then `l|(n+ju)²+4u² d b²`; if d is to be recovered then `l|u b−a(n+ju)` by `l|4da²+1`. In the latter case equality would give `(4da²+1)/l=(jn+u)/(n+ju)`, so `N|A+B` **from this exact equality, not (18)**. Subtracting `jN` gives `N|u(j²−1)`, hence n is bounded in terms of j,L and `n<z` for large P. Multiplying by j gives `N|n(j²−1)`, contrary to the first exclusion of (22). Thus in either case l, then p, have only divisor-many choices.

### 9.4. The other Y slot (row two)

Write `Y_l=dab`, `a≤b`, `a+b=e l`, `v=(4da²+1)/l`, so (19) applies with a in place of b and `A=n, B=u, N=h`. In particular `dae≪P`. If `e≥P^γ`, fix `da≪P^(1−γ)` and count l by `l|4da²+1`. The condition `m|4j² d a(e l−a)+1−j²` follows from `jp≡−1, j l≡1 mod m`; hence e occupies `O_j(1)` classes mod m since `(m,l)=1` and `(4j²da,m)|j²−1`, giving the same power saving as the large-b count in §9.3.

Now `e<P^γ`. For `m<P^(.5−δ)` fix m,e and `a≤e l`; d is in `O_j(1)` classes modulo `m l` by the two divisibilities just used. Summing `O(P/(a e M₁²)+1)` costs `≪P^o(1)(P/M₁+P^(2γ) M₁²)`, saving a power.

For `m>P^(.5+δ/2)`, `n≪P^(.5−δ/2)`. The exceptional root `u v²−h v+n=0` would give

    n(v−j)=u v(jv−1).

Thus `v>j`, `v−j|u j(j²−1)` and n is bounded. In particular `n|m₀ S_j` as in §9.1 and `n>u j²` by this formula. At k this contradicts `m₀=r`. At c it forces `n=s t`, `t|S_c`, and `u<s S_c/c²≪_r k`. But `u≡−n mod c`, so `4r u≡t mod c` gives equality by size (`c≫k` with `c/k→∞`), impossible since `r∤S_c`.

**Large d off the root (Opus B §3, G2 repair).** Suppose `d>P^(.5+δ/4)`. One cannot use `v≪a/e+1` here: `v b=a p+e` exactly, and `p/l` can grow with n. Instead set

    R(v)=u v²−h v+n,      w=u v e−n a.

By (19), `4d a w=R(v)≠0`. Reducing `u e² R(v)` modulo w, i.e. substituting `u e v≡n a`, gives

    w | Q,         Q=n(n a²−h e a+u e²).

In fact `Q≠0`: otherwise `e/a` is a root, so `R(v)=(v−e/a)(u v−n a/e)=(v−e/a)w/e`. Cancelling the nonzero w yields `p+v=4d a e=v−e/a`, impossible. Now `4d a e≤2p+2/l` by `a≤b` and `a+b=e l`. Thus `a e≪P^(.5−δ/4)`, and `n≪P^(.5−δ/2)` in this range. Enumerate `n,a,e`, at cost `≪P^(1−3δ/4+o(1))` by harmonic summation over e. These fix h via `j h=n+u`, and Q is polynomially bounded. There are `P^o(1)` signed divisors w of Q. Each gives at most one `v=(w+n a)/(u e)`, then `d=R(v)/(4a w)` and `p=4d a e−v`. This saves a power without uniformity in (17).

**Remaining d off the root.** For `d≤P^(.5+δ/4)` enumerate `n,d,e` in `≪P^(1−δ/4+γ)` choices. Use the norm equation in §8 with `D=u d`, `W=D e²−n`, `N=h`. At `W=0` one has `u|n`, impossible by (21). For positive W the norm `h²+4uW` is positive. For negative W the equation `D(a−b)²=W l²+h l−u` has no solution for large P since `h≪P^(.5−δ/2)` and `l≫P^(.5+δ/2)`. For a square `4DW` the difference of squares gives `P^o(1)` possibilities. Otherwise factor the positive norm in the maximal order of the real quadratic field of `√(4DW)`: there are at most divisor-many ideals of this norm, and generators of any one differ by units. Both embeddings have polynomial upper and reciprocal bounds; a real quadratic unit of absolute value greater than one has absolute value at least the golden ratio by integral trace. Hence there are `O(log P)` possibilities per ideal, uniformly also as the field varies. This proves the final power saving. Summing over dyads, fixed labels and the bounded u gives the required power saving. Every factor in (7) contains a private prime as in §7. Finally at `k,c`, D of (10) is exactly 3,2 respectively by §4, so the only negative divisors not involving private primes are among `s,3s,2s`. Their required lifts were included explicitly when requiring assertion 4. This proves assertions 3 and 5.

## 10. A second switch must spend a power

Keep (20). Write `Z=n l−u` on the first row of §9 and `Z=h` on the second. Take **any** divisor t of `m Z`. The label f of an inverse-to-additive or additive-to-inverse switch, respectively, satisfies

    l f=4 v t+1,          v>0.                                      (25)

Use the raw integer v, with no division by a paid gcd. We can exclude all `v≤P^(η/4)` simultaneously for `f≠j`. Fix `j,u,l,v`, hence m. Write `m=d c′, Z=e w, t=d e`, splitting prime occurrences. There are `P^o(1)` choices of d. Now `f≡j mod 4d` by (20),(25). If `4d>j` this gives `f≥4d` since `f≠j`; otherwise d is bounded and f is positive. Hence `e≫_j l/v` in either case. Also e is in one class modulo l by (25). Thus the sum of `1/e` over these possibilities up to `O(P)` is `≪(v+log P)/l`.

On row one, `w≡4u v d mod l`. Equality is impossible since `u|Z` contradicts (21). If `w<l`, then `4u v d>l`, so `c′=m/d≪_j v`. Also `c′ w≡−v mod l` by (20), hence `w≥(l−v)/c′≫l/v`. Thus in every case `w≫l/v`; the one residue and `w≪P/e` give `O(P v/(e l))` choices. On row two there are `O(P/(e m))` choices by size alone, also `O(P v/(e l))`. In either case the product determines n and p. Thus the loss over all l,v for each bounded j,u is

    ≪ P^o(1) ∑_{l≫P^η} ∑_{v≤P^(η/4)} P v(v+log P)/l² ≪ P^(1−η/4+o(1)).

This is negligible against (14) and proves assertion 6. ∎

**Nonvacuity.** `χ(X_k)=+1`, `χ(s)=−1`, all small prime factors of `X_k/s` are positive and `3|X_k/s`. Thus some negative private prime is a genuine proper factor. For **every** negative m on row one, `Y_l=m Z` gives `χ(Z)=−1` since `4Y_l≡1 mod p`. There really is a negative factor available for the second switch; a fresh destination cannot keep the raw multiplier small.

**Remaining gap.** The proposition does not give even one mixed edge at an arbitrary p. A more discriminating test than (25) is to minimize the **unpaid** part of v. On row one, let `t|Y_l` and try a fresh `f≠j` in (25). The direct payment criterion for that pair is `v|t (Y_l/t)²`, which would already pay l. But one could have `v/gcd(v,t (Y_l/t)²)` smaller than `u/gcd(u,m n²)` even with v very large. Can every such fresh step fail strict descent simultaneously on the constructed family? If not, test **new splits** at f (in particular `D|X_f²`, `4D≡−p mod f` for II) rather than the pair that led there. The raw comparison does not address this paid-gcd test; see also [WILD2 §§6–7](../z122/WILD2.md) for the distinction of costs. No general supply of a paid class or contradiction to simultaneous absence is proved.
