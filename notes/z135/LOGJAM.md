# LOGJAM — trying every rational shift up to a price, then pooling the factors

## §0

Result: Conditional on fixed-list Hardy–Littlewood for affine prime tuples, even at first active price **five**, no fixed bound on negative continued-fraction length suffices in the search of §1. One may start at **every** shift through an arbitrary fixed price, pool the prime factors of all learned labels and their proper prefix continuants with arbitrary reuse, and try all three full denominator tests even at fixed rational rescalings of the labels, **feeding all their prime factors back into the pool**. The constructed primes are ES-soluble through a planted ★ at the shift `p+u₀` of price `u₀>T`. This is a method barrier, not evidence against ES.

Label: CONDITIONAL on (HL) in §1, relative also to the classical upper-bound sieve in fixed dimension, quadratic reciprocity, the divisor bound, quadratic ideal factorization and unit theorem, Dirichlet, and the elementary continued-fraction results of [OPEN](../z132/OPEN.md) §§1–3, [Z68_SIGN](../../Z68_SIGN.md) §2 and [DEDEKIND_ES](../../DEDEKIND_ES.md) §4. The finiteness argument in §2 is unconditional. The Corollary in §7 uses only qualitative Dickson in place of (HL), for arbitrary fixed length with bounded exponents and without Y.

Result (§8, **different primes**): For any fixed finite polynomial menu without a negative rational root, the initial factor pool can miss **every** bounded-length negative label, even adjoining arbitrarily many preselected shifts `p−Q` with distinct large negative prime divisors. For affine menus even one such large prime in the level blocks both X and S with every other factor free. No Y exclusion there.

Label: PROVED §8, relative to Bombieri–Vinogradov, PNT in fixed progressions, the fixed-dimensional fundamental lemma and upper-bound sieve, Mertens, quadratic reciprocity and the divisor bound. Not a positive-density claim for the simultaneous large-prime conclusion.

Scope: Soluble primes chosen **after** the fixed bounds. Only labels of bounded length are admitted to trigger new factorizations; their rescalings need not meet that bound. The finiteness in §2 and the quadratic-divisor estimate in §7 are independent of (HL). No uniformity in the bounds, no obstruction to all inductions, and no proof or disproof of ordinary ES. Internal comparison only, no priority claim.

Review: One independent hostile cross-lab [Opus review](../../data/z135/xreview/REVIEW_LOGJAM_OPUS.md), `780e8bea8` on `74588319a`, **ACCEPT-WITH-FIXES**. Hand checks of §§1–8 including the Dickson corollary, feedback and sieve exponents; OPEN §§1–3 read. Independent replay of 3,198 pure words, initial lengths, 20,000 digit monotonicity checks and pure-level X/S tests (204 large-W tests with no hits; two small-W hits outside the threshold argument). The reviewer only spot-checked §5 item 2's gcd bounds and did not verify the exact `E_L`, the external payment and continuant inputs listed in the review, or (HL) frequencies; mixed levels and split S checked by hand only. Presentation fixes below not re-audited. §8 remains internal; a second review is owed before any upgrade beyond that.

Triage: BARRIER-SCOPED (merge the conditional result with z132 OPEN; §8 is a separate initial-pool test).

STATUS delta: none.

## 1. Exit and missing implication

A least ordinary failure would be prime by scaling, in the six Mordell classes. Any full argument must in particular handle `p≡1 mod 840`. At such a prime call an integer negative when `χ=(·/p)` is −1. Write ★ for `p=4u v d−u−v` with positive integers, which gives denominators `uvd,pud,pvd`. A shift `ap+b`, positive integral a,b, is active if it has a negative divisor, and has price ab. There is always an active shift below the least nonresidue ℓ: use `a=1`, `b=[−p]ℓ` (least positive residue). In fact the minimum price is also the two-deletion minimum of [z127 WILD](../z127/WILD.md) §1. Prices one through four pay by its §2. I tried to use simultaneous failure at **all** the activations, including both orientations of a shift and all reassignments of their factors. No extra hypothesis on the answers at smaller primes is used.

For `1<q<p` write `HJ(p/q)` for the negative continued fraction with digits ≥2 and `K` for the negative continuant, `K(∅)=1`. A negative label q of length ≤3 pays by [DEDEKIND_ES](../../DEDEKIND_ES.md) Cor. 4.6. At **any** integer `k≡3 mod 4`, `0<k<p`, test for positive integers x,y:

    X: 4xy | p+k,     k | x+y  or  k | px+y;
    S: 4xy | k+1,     k | px+y;
    Y: 4xy | pk+1,    k | x+y.                                        (1)

These are the whole reduced-numerator tests of [VEER](../z134/VEER.md) §6 with credit one. Indeed removing the denominator `(p+k)/4, p(k+1)/4, p(pk+1)/4`, respectively, leaves `k/N` with `N=p(p+k)/4, p(k+1)/4, (pk+1)/4`. A two-term split of this reduced fraction is equivalent to `uv|N, k|u+v` (reduce the ratio of denominators, or use the denominators `N(u+v)/(ku), N(u+v)/(kv)`). In S the p-letter is necessary by size. Thus any one hit suffices. No comparison of subgroup sizes or of signed generators with actual divisors is needed.

**Search.** Fix arbitrary integers `T≥5, B≥1, L≥36T`. Give the pool the primes ≤B and every prime factor of every `ap+b` with `ab≤T`. Admit **any** negative `q<p` supported on the pool, with length ≤L. On admission add to the pool all prime factors of the nonempty proper prefix continuants of `HJ(p/q)`. Iterate without a limit on the number of moves. At every admission try length ≤3 and (1) at every integral `k=q u/v` with `1≤u,v≤B` in range. No need to impose the length bound on k. Also add to the pool **all prime factors** of `p+k, k+1, pk+1` at these tests. The pool remembers all earlier additions and has unlimited exponents. This includes reversal (the last proper prefix is the inverse label), and [OPEN](../z132/OPEN.md) (1) at any cut: its entire shift factors as q times a proper prefix. The question is whether bounded detours or these unrestricted factorizations at the visited levels force a payment, already in the first case not covered by the price-four theorem.

**Theorem under (HL).** There are infinitely many primes `p≡1 mod 840` with ★ and least active price five for which every initial negative divisor `<p` has length ≤L, yet the entire search misses. Only `p+5` and its multiples are active through price T. We can make p arbitrarily deep in the class 1 at each of any fixed finite list of primes. Any smaller ceiling, admitting initial labels only when they meet it, is then defeated by monotonicity.

(HL) is the usual asymptotic prime-tuples conjecture for any **fixed** finite list of primitive pairwise nonproportional affine integer forms with positive slopes and admissible product, on dyads, including after any fixed admissible progression restriction. In particular it gives the relative frequencies in §3. We use neither a uniform conjecture for growing tuples nor prime values of nonlinear polynomials.

This changes [OPEN](../z132/OPEN.md) from length six to **arbitrary fixed** length and from a one-edge choice to unrestricted multiplicative pooling, adding the full exits (1) with feedback. For pooling and all the exits we strengthen its qualitative Dickson hypothesis. Limits below are first in Z for fixed W, then with W arbitrarily large, all with the bounds fixed. We use the asymptotic input only to construct examples against this search, not to infer anything at a prescribed prime.

|Screen|Check|
|---|---|
|F1 odd squares|No negative unit Jacobi seed at a square. No assertion against scaled triples.|
|F2 numerator eight|The short-word decoder uses four, and (1) spends divisibility by four, not eight. No transfer to 8/131, 8/241 or to even-C ★.|
|F3 composites|Prime p throughout; no exact Type II claim on composites including 4545.|
|F4 restricted primes|The counterexamples have an independently planted ★, not a purported solution at the ★ zeros or a prediction of success in a fixed grammar at 409, 2521 or 3361.|

## 2. A finite dictionary at every fixed length

Use the two-variable profile of OPEN §§1–2:

    p = 6 Z W − 5,     (Z,W) = (1,1) at odd primes, (3,1/3) at 2.      (2)

The local pairs in (2) prescribe congruences, not values of the actual positive prime variables. Interchanging variables changes the dyadic pair to `(1/3,3)`. Write it `(ρ,1/ρ)` in the current order. A polynomial over the rationals is integral at the profile if its value at each pair belongs to the corresponding local integer ring.

Consider all words of length ≤L of the form `P,A,M,D,R` giving p by polynomial identity, with P,M,R constant digit blocks, A affine in Z and D affine in W, each of positive slope and integral at (2). Include both orders of the variables. All sufficiently large specializations matching the required congruences give digits ≥2. **There are only finitely many such words, all of length ≥4.**

Use the reduction at the start of OPEN §2, independent of its length cutoff. Write `U,C,V` for the continuants of P,M,R and `i,t,z,k` for those after deleting respectively the last of P, first of M, last of M, first of R (zero on deleting from the empty block). Then

    C p = (U C A − i C − U t)(V C D − k C − V z) − U V.

The factors must be `h Z, j W`, with `h j=6C`, `U V=5C`; h,j are integers by local integrality and the unit coordinates. Also `(h,C)=(U,C)` and `(j,C)=(V,C)` by the same formulas and coprimality of neighboring continuants. Both U,V cannot be multiples of 5 since then `5C|h j`. Reverse if necessary to put 5 in U. Thus as in OPEN, for positive integers a,b,e,f,

    U=5a, V=b, C=ab, h=e a, j=f b, e f=6,
    5C A=i b+5t+e Z,          C D=k a+z+f W.

At `C>1` both P and M are nonempty; at `C=1` a length-three word would have `i=1` and `e≡−1 mod 5`, impossible for `e|6`.

**Positivity step.** The same ordinary rational number

    3[5 f (i/U+t/C) + e ρ (k/V+z/C) + 6(1+ρ)/C]                   (3)

is 3 times `5 f A+e ρ D` at *every* place, since `Z+ρW=1+ρ` at both local pairs. It is an integer. In particular no need to split a,b according to their dyadic parts.

A reciprocal HJ fraction of length m is a sum of m positive unit fractions: successive reciprocal convergents, starting at zero, increase by `1/(K_i K_{i−1})`, with `K_i` the prefix continuants. All four ratios in (3) have this form, using reversal where needed. For a sum of ≤r positive terms `c_j/d_j`, integers `1≤c_j≤C_*`, belonging to `(1/n)ℤ`, **all** denominators are `≪_{r,C_*} n^{2^r}`. Indeed order them increasingly; the remaining positive sum at step j is at least `1/(n ∏_{i<j} d_i)` and at most `r C_*/d_j`. Induct. Apply this to (3) at `n=1`, keeping the last summand as one term, to bound C in terms of L. There are finitely many blocks for fixed continuant by the ceiling algorithm. This proves the assertion.

**Partial precision, for unbounded reuse.** Let `p=6ZW−5` actually be prime, and examine `d=sW<p`, s a positive integer. Put `g=(s,6), C=s/g, f=6/g`. If `W>5C` and `Z` is sufficiently large relative to s, its HJ word begins with

    A=ceil(p/d),    t=C A−f Z,    0≤t<C,    M=HJ(C/t),
    z=K(M without last),      D=ceil((gW+5z)/(5C)),
    k=5C D−gW−5z,             R=HJ(5C/k).

In fact the whole word is `A,M,D,R`: the first remainder is `g t W+5`, and the block M leaves consecutive values `gW+5z,5C` by the continuant determinant identity (the zero t case uses `C=1`, M empty). More explicitly `C(g t W+5)−t d=5C` and `C(gW+5z)−z·5C=d`. Use the empty word for `1/0`. The condition on Z just ensures the first digit is ≥2; the same calculation works whenever `d<p`, since `W>5C` gives the displayed range of t. Indeed `(C,f)=1`, and the positive consecutive values given above, with `gW+5z>5C`, reconstruct the HJ block uniquely. These formulas bound the length by `1+(C−1)+5C≤6s`. For fixed s, matching (2) sufficiently precisely fixes all constant digits and the two affine digits, giving a dictionary word if its length is ≤L. In particular this covers the starts in §1 with `s|6a, ab≤T`.

Suppose only that the variables match (2) modulo a fixed N divisible by 6 (it suffices that they match at its prime powers dividing a power of s). Write `C₀=(C,N), n=C/C₀`. For a word as above of length ≤L,

    3[g t + f ρ (k+5z) + 6(1+ρ)] / C   belongs to (1/n)ℤ,
    s ≪_L n^{E_L},                E_L=2^{3L+1}.                     (4)

Indeed `t≡−f Z, k+5z≡−g W mod C₀`, giving the first claim. For the second use the positive unit fractions of `t/C,z/C,k/(5C)` as in (3). The implied constant is independent of N. The statements also hold after interchanging Z,W. In particular imposing many profile digits cannot make the cost of infinitely many smooth multipliers disappear.

## 3. Two counting details for the construction

**Short words occupy few grid cells.** Let F consist of zero and the reciprocal HJ fractions of length at most L. On any circle grid of m equally spaced points the number in F is `O_L(m^{1−δ})`, `δ=2^{−L}`. Indeed F is covered by `O_L(m^{1−δ})` intervals of length `1/m`. Induct on L starting with one point. Digits `b>m^δ+1` in the first position give an interval next to zero of length `O(m^{−δ})`. For smaller b use that `x↦1/(b−x)` is 1-Lipschitz on `[0,1]`, and the preceding covering exponent is `1−2δ`.

**Summable exclusions.** We spell out how to take infinitely many grid tests without uniform prime tuples. Fix one admissible list of J forms in a progression parameter, restrict the parameter to a dyad of size X and count **relative to simultaneous prime values**. For a fixed modulus m, (HL) gives the uniform law on residues where every form is a unit modulo m: the local factors off m are unchanged and the factors on m are identical for the surviving residues. If a form takes a prime value dividing a fixed m this contributes nothing eventually.

Suppose a countable list of tests, indexed with multiplicities by positive integers d supported on a **fixed finite** prime set, uses `d≪X`, at most bounded multiplicity, and moduli m on that support with `d≪m≪d`. Here constants and the finite set can depend on everything fixed before X. Suppose each test loses `O(m^{−δ})` of the ordinary residues. The upper limiting relative loss is at most the sum of its individual limiting losses. To justify the tail:

* For `m≤√X` the relative count per residue is `O(1/m)` with a constant allowed to depend on this fixed list and support. Indeed on a progression of that residue, sieve out primes outside the support and a fixed finite set containing the coefficient and pairwise resultant primes. There are exactly J forbidden classes at every remaining sufficiently large prime. The classical fixed-dimensional upper-bound sieve on an interval of length `Y≈X/m` gives `≪ Y/(log Y)^J`: for instance use level `Y^{1/2}`, sifting limit `Y^{1/(2s)}` with s a sufficiently large constant, and remainder per squarefree h at most `J^{ω(h)}` (sum `≪ Y^{1/2} log^{O_J(1)}Y` by the divisor bound in mean). The product estimate is Mertens; the prime values are larger than the sifting limit. Divide by the (HL) lower bound. Now `∑ d^{−δ}<∞` on the fixed support.
* For larger m, ignoring primes costs a factor `O(log^J X)` and counting integers in the classes costs at most another constant factor since `m≪X`. There are only `log^{O(1)} X` tests, so the loss tends to zero.

Apply the finite union bound first, then let its cutoff tend to infinity. Thus we can use **exact fixed-test frequencies** when comparing the losses at different choices of the preceding parameters. For the summable exclusions in §5 all primes in m either give no forbidden class (already fixed to be units), or belong to a bounded list of primes tending to infinity. So in the limit the price of conditioning on prime values is at most twice the ordinary fraction, uniformly once these primes are sufficiently large. The constants for the tail argument itself need not be uniform. A test of bounded d occurring with a range restriction is simply overcounted by the whole residue test.

## 4. The primes and the alphabet

Throughout §§4–6 take `W≥W₀` and `Z≥Z₀(W)`, with W₀ depending on the dictionary, its rescalings, the fixed contents and all earlier fixed choices through N; in particular both primes must exceed the numerator and denominator bounds for the finitely many nonzero fixed rational comparisons in §6. We use the elementary polynomial shapes in OPEN §3, which require no length cutoff in their derivation. For each dictionary word its label Q has shape

    Q = α p + β W   or   α p + β Z,        α≥0, β>0,

with fixed rational coefficients. Indeed in the first orientation `U Q=L₀p+j W`, where `L₀` is the first-deleted neighbor of P. Proper prefix continuants are constants, affine `λ Z+c` with `λ>0,c≥0`, or `α p+β Z` with `α,β>0`, and their interchanges: between the two moving digits the intercept is a nonnegative difference of reciprocal convergents, and after the second it is a strictly positive such difference times Z (OPEN §3). Thus after taking primitive polynomial parts we need just Z,W, one-variable affine forms with positive intercept, and mixed forms `αp+βW` or `αp+βZ` with both coefficients positive.

Require simultaneous primality **after removing fixed contents** of these forms, p, and the following additional forms (an overall rational scalar never matters):

* `ap+b` for `ab≤T, b≠5a`;
* for every rational rescaling `k=Q u/v` of §1, `k+1, k+p`. In the mixed case `k=αp+βR`, `R=Z or W`, the only split is `α=1/5` for `k+1`; then use both factors `R, 6R′+5β`, with R′ the other variable;
* for pure `k=tW` also `pk+1`. A nonintegral rational t can be ignored in this last requirement since W will be a sufficiently large prime.

The first two bullets give the same kinds of forms, now allowing mixed `r₁ZW+r₂Z+r₃W+r₀` with `r₁r₀≠0, r₂ r₃=0` and either sign of the constant. The last is `6t Z W²−5tW+1`. All evaluations at (2) are nonzero. As in OPEN §4, for each primitive integer polynomial F remove the fixed positive integer `c_F` having at each prime exactly the valuation of F at that profile. These are finite since the odd-prime evaluation is a fixed nonzero integer. Match (2) to sufficient precision to give those valuations. In particular Z,W,p lose no factors. We may merge proportional forms. For fixed large W the Z-dependent forms after substitution are affine; if two are proportional, use them once (the primitive integral forms on the final progression then coincide).

For each **other** `pk+1` in the tests (mixed k, or pure `k=tZ`), likewise clear fixed denominators, record the fixed contents and later match their valuations, but do **not** require primality. These are quadratic in Z, and also have nonzero profile values. Call them the quadratic list.

Let S be a finite set of primes containing those ≤B and ≤6T, those of all fixed contents and all rational scalars and coefficients in the pool polynomials (including the quadratic list), and those of the constant prefix continuants and 840. This set is fixed **before** the next cutoff. At sufficiently precise agreement on S, all its primes have positive character at p by reciprocity. Take `s₀` a sufficiently large constant, depending on L and S, as specified by §5. Choose a fixed modulus N and classes of W,Z modulo N matching (2) so that:

1. All precision conditions above, all dictionary digits, the finite mixed-label and denominator precisions in §5 items 1–2, and the pure-word formulas in §2 for every `s≤s₀` in either orientation are settled. The latter requires just the residues fixing t and k in that calculation and hence A,D as affine polynomials. Include any additional fixed precision requested in §1.
2. All primes in S, all coefficient primes of the primitive forms (nonzero coefficients), and all primes through twice the number of forms plus 10 (including the quadratic list) are included. Use enough precision so all `F/c_F` are integral polynomials in the two progression parameters and units at every included prime.
3. For ★, choose a fixed integer `u₀>T+5` and a sufficiently large fresh prime `l≡−1 mod 4u₀` by Dirichlet. At this prime only, impose `p≡−u₀`, i.e. `ZW≡(5−u₀)/6`. We may avoid zeros of every listed form: none vanishes identically on this hyperbola by the displayed shapes and `b≠a u₀` for the extra shifts; `pk+1` there depends nontrivially on Z or W. Use the resulting residues in N. Then `V₀=(p+u₀)/l`, `C★=(l+1)/(4u₀)` give `p=4u₀ V₀ C★−u₀−V₀`. Only the precision at primes of S will be used in (4) for S-supported s, so the extra digit is harmless.

Choose W first on its progression with the W-only forms prime after content removal, then Z on its progression with the Z-dependent forms prime after content removal. Both lists are admissible, even before additional avoidance. At primes outside N the slopes of W-only forms are units. In a mixed Z-form either the intercept in Z is a fixed nonzero constant or the slope is a fixed multiple of W and the intercept reduces to a fixed nonzero constant at W. For `6t ZW²−5tW+1` use the same test with the slope proportional to W²; Z-only slopes are units. Thus no specialized form vanishes identically at a prime outside N; these primes exceed the number of forms. The local tests imply primitivity. In what follows we restrict these two (HL) choices by small relative losses, taking W arbitrarily large, then Z arbitrarily large depending on W.

At such a pair, `Z,W≡11 mod 20`, so `χ(Z)=χ(W)=−1` by `p≡−5` at both. Every additional shift `ap+b` with `b≠5a` has fixed part `a+b`, positive in χ, and a single residual prime, also positive since `χ(ap+b)=χ(b)=1`. For `b=5a` only the factors `sZ,sW` with `s|6a` are negative divisors; all are below p for sufficiently large variables. This verifies the active prices and initial lengths. Give the search an alphabet in advance: S, all the primes imposed in §4 (including Z,W), and all prime factors of every member of the quadratic list. It suffices that every short negative label supported on **this entire alphabet** be a dictionary label. Then every prime added by the search already belongs to it. We first treat the alphabet omitting the quadratic list (§5), exclude payments (§6), and add the remaining factors (§7).

For this purpose all the Z-step estimates on **relative losses** in §5 also allow the following fixed conditioning, for each selected W. Choose any finite cutoff H after W. At each prime `l≤H` outside N and distinct from W require no quadratic-list value to vanish modulo l. This loses at most `O(1/l)` of the surviving residue classes: the cleared polynomials are nonzero modulo l, since as polynomials of p they have constant 1 before clearing denominators (their other denominators divide a fixed integer times W), and p has unit slope in the progression parameter. The choice of primes included in N makes the total forbidden count less than l. Hence (HL) on fixed progressions and Mertens give relative proportion `≫ (log(3H))^{−O(1)}`. In the fixed-test laws of §3 this conditioning makes no change at primes in N or at W, and costs at most `1+O(1/l)` per new prime dividing the test modulus. For the summable tails the constants may depend freely on W and H. This conditioning does not apply to the W choice.

## 5. Closing the pool with arbitrary multiplicities

For now omit the quadratic list. We may ignore p itself, and the large residual primes of `pk+1` for `k=tW` since each exceeds p for large W. Other nonconstant primes have sizes comparable to W, Z or `WZ`, with fixed comparison constants. The W-size ones are W and values `λW+c, c>0`, up to the fixed normalization already absorbed into the coefficients. Likewise for Z. The last kind, apart from the residual primes of the initial shifts, has shape `αp+βR+c`, `R=W,Z`, `α,β>0, c≥0`: the positive c case comes from a nonsplit `k+1`. All products below are multiplied by an arbitrary S-supported positive integer s. We take W large and Z sufficiently large after W; S-supported integers alone have positive sign. A residual prime of an initial shift `ap+b` with `b≠5a` has positive sign too and size comparable to p, so cannot form part of a negative label in this alphabet.

**A single pure factor, `sZ` or `sW`.** These are the delicate cases: simply deleting residues uniformly modulo s after matching a long initial segment of the profile would be wrong. For `s≤s₀` use §2. For `s>s₀` put `g,C,f,n` as in (4). There is a fixed `η>0` depending only on L, for example `1/(2E_L)`, such that only `n≥s^η` need be considered, for large enough `s₀`. For `sZ`, use (4) in the interchanged order, since `s<6W` and Z can be arbitrarily large after W. For `sW`, if `n<s^η` then `s≤6N n` gives `s≤(6N)^{1/(1−η)}`. Taking W sufficiently large in terms of N gives `W>5C` throughout this range, so (4) applies and yields `s≤c_L n^{E_L}≤c_L√s` with `c_L` independent of N. Thus `s≤c_L²≤s₀`, a contradiction. The primes relevant to `C₀` in that argument belong to S.

* For `sZ`, in the **W choice**, the fraction `t/C`, `t=[−f W]_C` (zero allowed), must be in F by §2. In the progression parameter it runs through a grid of size `C/(C,f N)=n/(n,f)≥n/6`.
* For `sW`, in the **Z choice**, the first remainder `r=[−p]_{sW}` must have `r/(sW)∈F`, by deleting the first HJ digit. The grid has size `s/(s,6N)=n`, whether or not `W>5C`.

Thus each limiting loss is `O_L(s^{−ηδ})` by §3. For each fixed N these grid moduli are comparable to s, supported on S, and `s<6W` or `s<6Z` respectively. The summable-exclusions argument gives loss less than 1/10 in each choice by taking `s₀` sufficiently large **before** choosing N. All implied constants in the individual limiting losses are independent of N.

**Only W-sized primes, not the preceding case.** For W now fixed, use all products d of S-supported numbers and these primes, with `d<p`, except for S alone and `sW`. In the Z choice the first-remainder grid has size `m=d/(d,6WN)`. Uniformly for W large, `m≫d^{1/3}`: if `W∤d` then `d≫W` and `m≥d/(6N)`; otherwise `d≫W²`, and `m≥d/(6WN)`. Also `m≫_{W,N}d`. The variable primes in m outside S have size comparable to W and bounded cardinality, so §3 applies with individual limiting losses `O_L(d^{−δ/3})`. Their sum tends to zero as W grows, by finite geometric series products over S and the bounded number of primes of size comparable to W, requiring at least one of the latter. This argument allows the number of copies to tend to infinity with Z.

**At least one Z-dependent prime.** By size, at most one, taking `Z≫W` with sufficiently large implied constant. A prime of the mixed kind can occur only with a bounded s and no other nonconstant prime. A Z-sized prime can occur with `s≪W` and no other nonconstant prime, or with one W-sized prime and bounded s. The pure product `sZW` has positive sign since `6ZW≡5 mod p`. We treat the remaining shapes as follows.

1. For the finite list `d=αp+βW` or `αp+βZ`, `α,β>0`, use OPEN §3 item 1. Its calculation is independent of the ceiling: in the first case write `α=L₀/U` in lowest terms, `α<1`, `j=Uβ`. Then `U d=L₀p+jW` forces j integral. Use `P=HJ(U/L₀)`; the following ratio is `D₀/(jW)` with `D₀=(p+i jW)/U`, i the last-deleted neighbor. Its first digit is affine in Z after fixing residues modulo `U j`. The succeeding remainder is `(mW+5)/U`, `0≤m<Uj`. Reducing `m/(Uj)=t/C` gives the constant block `HJ(C/t)` followed by a ratio with numerator `(jW+zV)/C`, denominator `V=5C/U`, z the last-deleted neighbor; V is integral by the continuant determinant identity. The next digit is affine in W and the end block constant after fixing residues modulo `CV`. All required residues can be included at (2) in N, since there are finitely many choices **independent of N**. Interchange W and Z as necessary. This proves membership in the dictionary if the length is ≤L, not just integrality of one specialization.
2. The remaining shapes are `s(λZ+c)` with `c>0, s≪W` supported on S, a bounded multiple of `(λZ+c)(μW+c′)` with `c,c′≥0`, not both zero, **or** `αp+βR₀+c` with `R₀=W,Z` and `α,β,c>0` fixed. Here λ,μ are fixed positive rationals. For W fixed there are `log^{O(1)}W` choices. We recall the grid calculation of OPEN §3 item 2, checking the dependence on s. Write `d=(C₁ Z+D₁)/J` with integral coefficients depending on W and fixed positive denominator J. Take N divisible by these finitely many possible J. Set

       g=(6JW,C₁),   x=6JW/g,   y=C₁/g,    R=x d−y p=xD₁/J+5y.

   Discard nonintegral d or R, and `y≥x`. Here `R≫W` and `(g,R)=O(1)` uniformly. In the first shape `g=O(1)` since W is prime outside S and `D₁≥1`; likewise in the product shape if `c′>0` since the coefficient `C₁` has a fixed nonzero constant term as a function of W, and y grows. If `c′=0`, x,y are fixed, `c>0` and `R` is proportional to W plus `5y`. For the last shape at `R₀=W` we have `y/x=α` and `R=x(βW+c)` with x fixed, giving `R≫W` and `(g,R)=O(1)` since W is prime and c nonzero. At `R₀=Z`, `g=O(1)`, `x≈W`, `y/x=α+β/(6W)` and `R=x(c+5β/(6W))`. This gives both assertions.

   At large Z, `HJ(p/d)` starts with `HJ(x/y)` and the remaining ratio is `D/R`, `D=(p+x′R)/x`, with `x′` the last-deleted neighbor; this follows from `x d−y p=R`, `x′ y≡1 mod x` and `D>R`. Thus `[−D]_R/R` must lie in F. In the Z progression D steps by `g N/J`, giving grid size `≫_N W`. If d is nonintegral throughout the progression there is no test. Even allowing prime conditioning, all these tests together lose `o(1)` in the Z choice as W grows: for each fixed W use (HL) at these finitely many moduli, whose unit conditioning costs at most `O_N((log(3R))^{O(1)})` by Mertens since there are a bounded number of forms. Here `R≪W^{O(1)}`. This is beaten by the grid saving `W^{−δ}`.

All extra fixed precisions mentioned here can be imposed when selecting N in §4, before either variable grows: the bounds on the bounded multipliers are obtained from the positive leading coefficients of the alphabet forms divided by the fixed contents; for `s(λZ+c)` the denominator J is independent of s. The two choices therefore leave positive relative lower proportions for all large W-dyads and then for all large Z-dyads at each selected W. Every permitted label in the alphabet without the quadratic list is a dictionary label. This excludes the length exit by §2 for that alphabet, allowing the fixed conditioning at the end of §4.

## 6. Excluding actual payments at all visited labels

Use (1) at **every** indicated rational rescaling of the finite dictionary, not merely the labels used to get the starts. The auxiliary primality requirements in §4 already handle X,S and one branch of Y. In fact if the relevant dividend `p+k, k+1, pk+1` is one listed nonsplit form, its prime after content removal tends to infinity, while its cofactor is fixed. Each possible x or y in (1) is then a fixed positive rational constant or such a constant times the dividend, at most one using the latter option. For the split dividend each of the two indicated factors may be assigned to at most one of x,y, up to fixed positive rational constants. There are finitely many assignments (clear denominators and use the fixed contents).

**Pure levels `k=tR`, `R=W,Z`.** Here t is a fixed positive integer since R is a large prime. Use `p≡−5 mod R`. For X and S the nonsplit dividends reduce to −5 and 1, respectively. If neither variable takes the large factor then `k|x+y` is impossible; `k|px+y` requires `y=5x`, by size modulo R. Hence `k|6ZW x` and `(x,k)=1` by (1). Thus `t|6` for large Z,W. Since `R≡k≡3 mod 4`, this forces `t=1`, but both `R+1` and `R+p` are nonzero modulo 5.

If one variable takes the large factor, let λ be its fixed positive rational coefficient of the entire dividend and c the other variable (a fixed positive integer). Modulo R, the only possible cancellation for `x+y` on X or `px+y` on X or S would be `c=5λ`: on X the two mixed expressions reduce to `25λ+c` or `−5(c+λ)`, and on S they are `−5λ+c` or `−5c+λ` (the latter would give `λ=5c`, impossible since `4λc≤1`). But `c=5λ` forces the integral remaining factor to be `1/(4λ c)=5/(4c²)`, impossible. These reductions are comparisons of fixed rational numbers at unbounded primes. Finally at `k=tW`, Y uses the listed `pk+1`, which is 1 modulo W; `x+y` again reduces to a fixed strictly positive rational, impossible. Pure `tZ` at Y is treated below.

**Mixed levels `k=αp+βR`, `R=W,Z`, `α,β>0`.** Test X and S first. For any one of the finite assignments above the required divisibility by k must hold polynomially in `ℚ[Z,W]` to survive for arbitrarily large W and then arbitrarily large Z. Indeed k is irreducible, linear and primitive in Z over `ℚ[W]` (also when `R=Z`). A nonzero remainder in `ℚ(W)` stays nonzero outside finitely many W. For fixed such W clear the denominators of the univariate quotient and remainder; the integer k at a hit would divide a fixed nonzero integer, impossible as Z grows.

Modulo k the variable R is free and `p=−βR/α`. For X the dividend reduces to p. Thus `x+y` is a nonzero polynomial in p with positive coefficients, and likewise `px+y`. For S with nonsplit `k+1`, `px+y` is again nonzero. For the only split S case write `k=(p+jR)/5`, `j=5β`, necessarily integral j since `5k−p=jR` and R is prime. Put `F=6R′+j`, so `k+1=RF/5` and `F=5/R` modulo k. The condition `y=jRx` in this quotient forces the exponents of R in the two monomials to differ by one. With at most one copy each of R and F across both sides, the only options are:

* x is constant, `y=jRx`. Then `20j x²|6R′+j`, so `j|6` and `5|6R′+j`. But `R′≡1 mod 5` and no divisor of 6 is 4 modulo 5.
* y is constant, `x=yF/(5j)`. Then `4y²|jR` by the budget, while `j|6y` since `5j|yF` and `gcd(j,F)=gcd(j,6R′)|6` for the large prime R′. The first requires `ν₂(j)≥2+2ν₂(y)`, the second `ν₂(j)≤1+ν₂(y)`.

**Remaining Y.** For fixed W all remaining levels (including `tZ`) have

    k=θp+γ,     θ,γ>0 rational constants,   γ²−4θ not a rational square.

Indeed with `R=W` in a mixed level, `θ=α, γ=βW` and the discriminant lies strictly between consecutive squares after clearing a fixed square denominator, for large W. With `R=Z`, `θ=α+β/(6W), γ=5β/(6W)` and the discriminant is negative, even at `α=0`.

Here is the affine-level sparsity argument (compare [z122 WILD2](../z122/WILD2.md) §4, allowing the negative discriminant). In `P<p≤2P` there are `O_{θ,γ,ε}(P^{1/2+ε})` possibilities even counting integer p. Order `x≤y`, put `4dxy=pk+1, x+y=h k` and

    e=4d x h−p=(4d x²+1)/k>0,     (θ h e−x)p=x e+h−γ h e.

Since `y≥hk/2`, `d x h≪P`, so `e≪x/h` and `h≪x`. The coefficient on the left cannot vanish since this would give `θe²−γe+1=0`. Thus `x≫√P` and `d h≪√P`. For each such pair put `E=θ d h²−1`. We have

    θd(x−y)²=E k²+γ k−θ.

Negative E is impossible eventually (fixed denominator); at zero, finitely many pairs cost `O(√P)` by choosing `x−y`. For positive E use

    (2E k+γ)²−4Eθd(x−y)² = γ²+4θE > 0.

This gives `P^{o(1)}` possibilities per pair. After clearing fixed denominators, in a square coefficient case factor over the integers. Otherwise the associated algebraic integer in the real quadratic maximal order generates an ideal dividing the nonzero right side, with divisor-power many possibilities by ideal factorization. Both conjugates have polynomial size and at least reciprocal polynomial absolute value, so each ideal gives `O(log P)` generators up to the two signs by the absolute lower bound on real quadratic fundamental units. This proves the estimate by harmonic summation over d,h.

For fixed W the Z dyad has p comparable to Z with fixed constants, so these finitely many deletions have zero relative cost in (HL), also under the fixed conditioning of §4.

## 7. Adding every prime factor from the quadratic tests

The point of the nonsquare discriminant in §6 is not only the affine-level count. At fixed W, each member of the quadratic list is, up to fixed scalar, `P_i(p)` with `P_i∈ℤ[X]` quadratic **without a rational root**. This gives a power saving for the entire adaptive supply from those polynomials, including repeated use of even a single prime.

**Short-ratio lemma (unconditional).** Fix a finite list of nonzero integer polynomials `P_i` with no **negative** rational roots, an integer `A>0` and a length ceiling L. The number of pairs of coprime integers `0<r<d`, `M<d≤2M`, satisfying

    length HJ(d/r) ≤ L,         rad d | A ∏ P_i(−r)                  (5)

is `≪ M^{1−1/L+o(1)}`.

Indeed the digit product is between d and `2^L d` by the continuant recurrence. Choose a position of a largest digit b, necessarily `≥M^{1/L}`. The other digits have product `O_L(M^{1−1/L})`, so there are at most `M^{1−1/L+o(1)}` choices by the ordinary divisor bound. For each, write

    d=u b+v,          r=w b+z,            u>0,

with fixed integer coefficients of polynomial size in M (u is a product of the flanking continuants). Modulo d we have `−u r≡w v−u z`. Hence (5) forces

    rad d | A ∏ P_i^hom(w v−u z, u),

where `P_i^hom(X,Y)=Y^{deg P_i} P_i(X/Y)`. Here `w v−u z<0`: as b increases, the reciprocal HJ fraction `r/d` strictly decreases (at b itself and then through the strictly increasing reciprocal maps for preceding digits). Thus the dividend on the right is a fixed **nonzero** integer of polynomial size, including when some prime dividing d divides u. The number of `d≤2M` supported on its primes is `M^{o(1)}`: for every fixed `0<ε<1` the Rankin upper bound is `(2M)^ε ∏(1−l^{−ε})^{−1}` over `O(log M)` distinct primes l, and the logarithm of the product is `O_ε((log M)^{1−ε})` even using the first `O(log M)` integers ≥2. Each d determines b. This proves the lemma.

**Application at the Z choice.** Keep W fixed after §5. Let `S′` consist of S and all W-only primes from our alphabet (including W). Take H in §4 sufficiently large after W to exceed all these primes and the primes of N. In particular every prime fed back from the quadratic list outside `S′` exceeds H: at primes of N outside S this follows from the matched fixed contents and the ★ avoidance. Choose H also above a fixed bound for `p/l` for **each** Z-dependent affine prime l in the §5 alphabet, possible at large Z with W fixed.

An additional short label `d<p` now needs a prime `>H` from the quadratic list, and cannot use any of the Z-dependent affine primes. Therefore at `r=[−p]_d`, `0<r<d`, (5) holds with `A=∏_{l∈S′}l` (enlarge A by any fixed clearing factors if needed, independently of H). Indeed primes outside `S′` divide at least one `P_i(p)`, and `HJ(d/r)` is the tail at d. We have kept the radical, **not** supposed that a label divides the product of our polynomials.

For clarity we estimate the resulting tail relative to the (HL) Z population **before** the fixed conditioning by H. In a dyad of progression parameters of size X we have `d≪_{W,N}X`. Each pair in (5) costs at most one class modulo `m=d/(d,6WN)`, comparable to d with W,N fixed. For `m≤√X` the sieve argument of §3 costs `O_{W,N}((log(3m))^{O(1)}/m)` in relative count per class **even without fixed prime support**: omit also every prime dividing m, increasing the sifting product by at most `(log(3m))^{O(1)}` by Mertens. The dimension upper bound only improves on omitting primes, and the level and remainder estimates are unchanged. For `m>√X` integer counting gives `O_{W,N}(log^{O(1)}X/m)` in relative count. Thus by (5), summed dyadically, the upper limiting loss from `d>H` is `O_{W,N}(H^{−1/(2L)})`; the range `m>√X` contributes `o(1)`. This beats the polylogarithmic cost of the fixed conditioning as H grows with W,N fixed. Choose H once, so this deletion costs less than 1/10 **in** the conditioned population. The deletions in §§5–6 were valid there with the same small limiting losses. No uniformity of (HL) in H has been used.

Hence for each selected W there are arbitrarily large prime specializations surviving all tests. Every short label from the full alphabet is a dictionary label. All of its prefix primes and every prime obtained by factoring the three dividends in (1) at the allowed rescalings are in that same alphabet. Induction on the moves proves the theorem.

**Corollary under qualitative Dickson for fixed affine tuples.** The theorem with Y omitted (including its feedback) and a fixed cap E per prime exponent in **each admitted label** needs only this weaker hypothesis, for E sufficiently large to admit the starts. In particular OPEN's original moves fail at every fixed ceiling ≥6 already under its original hypothesis, even allowing X and S at the visited labels. For this last conclusion take the larger ceiling in §1 and restrict to the original starts (`s=1,2,3,6`, lengths `6,4,4,6` by OPEN §3) and lengths ≤ the requested ceiling. The cap can be chosen to allow every divisor of every product of a dictionary label with one of its proper prefix continuants, since the fixed contents and at most two nonconstant primes bound the exponents after §4. Thus the cap does not restrict those moves, by induction.

Indeed delete all `pk+1` requirements. In §5 take `s₀` beyond every S-supported s with exponents ≤E. No W-choice deletions are needed. At each W the remaining W-only products with these caps are bounded in number, and the other grid exclusions are still finite. Instead of (HL), use the uniform law on residues modulo the lcm of the grid sizes for the Z progression parameter, conditioned to avoid zeros of all the required affine forms at every prime in that lcm. Its individual grid losses have exactly the local factors used in §5 by CRT, hence total `o(1)` as W grows. Fix one surviving class. The refined tuple is still admissible, so Dickson suffices for arbitrarily large Z as well as for the earlier choice of W. The X,S proof in §6 uses only this primality, not its frequency.

**What failed.** The coincidence with the first unpaid price is real, not an arbitrary costly launch: `p+5=6ZW`, and (for example) `2Z` gives a negative word of length four by the calculation in [z127 WILD](../z127/WILD.md) §2. Nevertheless the large factor supply from all reached labels and prefix continuants can sustain neither a short-word exit nor a payment at their bounded rational multiples. The positive relation (3) and partial-precision bound (4) are what let this persist for every prescribed fixed length and with no cap on the exponents. A proof by such moves would need to use information absent from this model, for example admitting growing word lengths, feeding back other factors, or using the full least-failure assumption rather than just the shifts of p. Nothing here guarantees any such exit at a prescribed prime.

## 8. An unconditional test of a different initial pool

One way to break the premise of §1 is to feed in factors of `ap−b` instead. For example `χ(p−Q)=−1` at a negative prime Q, so a negative prime divisor is **guaranteed** and may be much larger than Q. There is a reason for the sign of the intercept in the original problem: for the other sign, or even a fairly general fixed menu, the short-ratio obstruction needs **no** prime-tuples conjecture. This section does not require the prime-factor model of §§2–6.

**Theorem.** Fix a finite list of nonzero integer polynomials without negative rational roots, and fixed positive integers B,L,J. For any J distinct sufficiently large primes `Q_j` add all `X−Q_j` to the list. Write `F` for the resulting product, `D=deg F`. The threshold for the `Q_j` may depend on the original menu and B,L,J. There are constants `δ>0, C=D+1` depending only on D and `≫ P/(log P)^C` primes `P<p≤2P` for all large P, `p≡1 mod 840`, with ★, satisfying all of the following. The implied constant and threshold for P may depend on the original menu, B,L,J, the chosen `Q_j` and the auxiliary ★ prime f below.

* Every `Q_j` is negative. All primes ≤B are positive in χ, and every negative prime divisor of `F(p)` exceeds `P^δ`. In particular each `p−Q_j` has such a divisor and these are different between shifts.
* No negative `1<d<p` supported on the primes ≤B and the prime factors of `F(p)` has `HJ(p/d)` of length ≤L. Arbitrary powers and arbitrary mixing are allowed.
* At **every** `k≡3 mod 4, 0<k<p` sharing even one prime `r>P^δ` with `F(p)`, S and the `k|x+y` part of X in (1) miss. The `k|px+y` part of X also misses provided `F` has no root `±2√(−m)` for a positive integer m (automatic for affine menus). In particular this covers all bounded rational rescalings as in §1 of the above negative d, regardless of length. There is no Y assertion.

**Supply.** Write D for the degree of F. Take the small primes through a sufficiently large fixed bound exceeding `B,840,4D+10` and the coefficient-content primes of the original polynomials. Set p equal to 1 modulo their product times 8. Choose the `Q_j` beyond this bound, imposing at each a nonsquare unit residue of p avoiding the ≤D roots of F. This gives the signs by reciprocity. Also choose a fresh large prime `f≡3 mod 4` and prescribe `p≡−1 mod f`; this avoids all roots since `F(−1)≠0` and gives ★ as in §4 with `u₀=1`. Keep these progression data fixed.

Among primes in this progression sieve `F(p)` off all other primes through `P^δ`. At l the loss is at most `D/(l−1)`, so the product has dimension at most D by Mertens and is `≫(log P)^{−D}`. Apply the fixed-dimensional lower fundamental lemma at level `P^{1/4}`, taking `δ<1/10` sufficiently small. For a squarefree sieve modulus h the ordinary prime-progression error occurs at most `D^{ω(h)}` times, using the fixed progression modulus times h. Bombieri–Vinogradov absorbs the sum: apply Cauchy with one copy of the maximum error in each squared norm, using the trivial `O(P/φ(h))` in the norm with squared divisor weights, costing `P log^{O_D(1)}P` there. This gives the claimed supply with `C=D+1`. The signs give the negative prime divisors; different shifts share no prime larger than their fixed difference.

**Deleting short words.** At any candidate d we have `d>P^δ` and (5) with `r=[−p]_d`, `A` the product of primes through B and `P_i` all the polynomials, including `X−Q_j`. In a dyad `d≈M`, each pair costs `O(P/M)` possible integers p. Thus the loss over all dyads is `O(P^{1−δ/L+o(1)})` by §7, less than the supply. For this bullet and the signs alone one even gets positive lower relative density with a **sufficiently large fixed** lower cutoff for the negative factors in place of `P^δ`: exclude primes through H outside the fixed modulus by CRT and PNT in fixed progressions, costing a factor at most `O((log H)^D)`, and use the relative prime-class upper bound in §7 with the one form p (only PNT in fixed progressions and the classical sieve are needed there) to delete `d>H` at cost `O(H^{−1/(2L)})` before conditioning. This positive-density version does not assert (1) misses.

**Deleting X and S.** These bounds concern the cost of the proposed exits, not the distribution of counterexamples. Fix `z=P^{δ/4}`. Whenever we say that r divides a fixed nonzero integer of polynomial size, this leaves `O_{δ,F}(1)` choices. We count positive x,y,h with `hxy≤P` in X and S, where `4hxy=p+k` or `k+1`, respectively. The actual r is prime to hxy. Use `F^hom` as in §7.

* X, `k|x+y`: order `x≤y`. Then `r|F(−4hx²)`, a nonzero integer, and `y≡−x mod r` with `y≥r/2`. For fixed h,x this costs `O(P/(hx P^δ))` choices of y. There are only `P^{o(1)}` divisors k of `x+y`, each fixing p.
* X, `k|px+y`: now `k|4hx²+1` by substitution. If `y≥z`, fix h,x. Choose r dividing `4hx²+1`, then y lies in ≤D classes by `r|F(4hxy)`. If `h≥z`, fix x,y instead. Choose r dividing `F^hom(−y,x)≠0`, then h is fixed modulo r. Otherwise `x≥z` for large P since `hxy>P/4`. Fix h,y: r divides the resultant in X of `4hX²+1` and `F^hom(−y,X)`, nonzero since at a common root `−y/X` would be `±2√(−hy²)`. Now x lies in at most two classes modulo r. In each case if the fixed variables have product b, the cost is `O(P/(bz))` since the interval reaches z and `r>z`. There are `P^{o(1)}` choices for k once the triple is fixed.
* S: `k=4hxy−1`, and at least one of h,x,y exceeds z. According as this large variable is h,x,y respectively, fix the other two and use

      r | F^hom(−y,x),       r | F(−4hy²),       r | F^hom(−1,4hx²),

  respectively, by `p≡−y/x` and `4hxy≡1 mod r`. All three dividends are nonzero. The large variable lies in one residue modulo r, so its harmonic sum is `O(1/z+(log P)/r)`. And p lies in one residue modulo k, costing `O(P/k)=O(P/(hxy))` since `k<p`.

Summing the two free harmonic variables gives loss `O(P^{1−δ/4+o(1)})` for the stated parts, including the mixed X case only under its extra hypothesis. This proves the theorem.

**Scope and gap.** The mere presence of active factors does not ensure a short HJ word, or even a direct or static exit using one of these primes in the level. This argument stops on `ap+b` precisely because the homogenized polynomial can vanish on the negative rational argument in §7 or in the X,S count. The conditional construction treats such shifts but needs its separate profile and finite dictionary. Neither result rules out the use of factors from outside the tested supplies, or a contradiction with leastness itself. Ordinary ES remains open.
