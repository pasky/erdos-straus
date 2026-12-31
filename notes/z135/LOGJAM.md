# LOGJAM — trying every rational shift up to a price, then pooling the factors

## §0

Result: Conditional on fixed-list Hardy–Littlewood for affine prime tuples, even at first active price **five**, no fixed bound on negative continued-fraction length suffices in the search of §1. One may start at **every** active shift through an arbitrary fixed price, pool the prime factors of all learned labels and their proper prefix continuants with arbitrary reuse, and try all three full denominator tests even at fixed rational rescalings of the labels. The examples have ★ elsewhere.

Label: CONDITIONAL on (HL) in §1, relative also to the classical upper-bound sieve in fixed dimension, quadratic reciprocity, the divisor bound, quadratic ideal factorization and unit theorem, Dirichlet, and the elementary continued-fraction results of [OPEN](../z132/OPEN.md) §§1–3, [Z68_SIGN](../../Z68_SIGN.md) §2 and [DEDEKIND_ES](../../DEDEKIND_ES.md) §4. The finiteness argument in §2 is unconditional.

Scope: Soluble primes chosen **after** the fixed bounds. Only labels of bounded length are admitted to the pool. Tests at rescaled labels may use all factors of the three corresponding integers but do not feed those additional factors back to the pool. No uniformity in the bounds, no obstruction to all inductions, and no proof or disproof of ordinary ES. Internal comparison only, no priority claim.

Review: none.

Triage: BARRIER-SCOPED (merge with z132 OPEN).

STATUS delta: none.

## 1. Exit and missing implication

A least ordinary failure would be prime by scaling, in the six Mordell classes. At a prime `p≡1 mod 840` call an integer negative when `χ=(·/p)` is −1. A shift `ap+b`, positive integral a,b, is active if it has a negative divisor, and has price ab. There is always an active shift below the least nonresidue ℓ: use `a=1`, `b=[−p]ℓ` (least positive residue). In fact the minimum price is also the two-deletion minimum of [z127 WILD](../z127/WILD.md) §1. Prices one through four pay by its §2. I tried to use simultaneous failure at **all** the activations, including both orientations of a shift and all reassignments of their factors. No extra hypothesis on the answers at smaller primes is used.

For `1<q<p` write `HJ(p/q)` for the negative continued fraction with digits ≥2 and `K` for the negative continuant, `K(∅)=1`. A negative label q of length ≤3 pays by [DEDEKIND_ES](../../DEDEKIND_ES.md) Cor. 4.6. At **any** integer `k≡3 mod 4`, `0<k<p`, test for positive integers x,y:

    X: 4xy | p+k,     k | x+y  or  k | px+y;
    S: 4xy | k+1,     k | px+y;
    Y: 4xy | pk+1,    k | x+y.                                        (1)

These are the whole reduced-numerator tests of [VEER](../z134/VEER.md) §6 with credit one. Indeed removing the denominator `(p+k)/4, p(k+1)/4, p(pk+1)/4`, respectively, leaves `k/N` with `N=p(p+k)/4, p(k+1)/4, (pk+1)/4`. A two-term split of this reduced fraction is equivalent to `uv|N, k|u+v` (reduce the ratio of denominators, or use the denominators `N(u+v)/(ku), N(u+v)/(kv)`). In S the p-letter is necessary by size. Thus any one hit suffices. No comparison of subgroup sizes or of signed generators with actual divisors is needed.

**Search.** Fix arbitrary integers `T≥5, B≥1, L≥36T`. Give the pool the primes ≤B and every prime factor of every negative divisor `<p` of every `ap+b` with `ab≤T`. Admit **any** negative `q<p` supported on the pool, with length ≤L. On admission add to the pool all prime factors of the nonempty proper prefix continuants of `HJ(p/q)`. Iterate without a limit on the number of moves. At every admission try length ≤3 and (1) at every integral `k=q u/v` with `1≤u,v≤B` in range. No need to impose the length bound on k. The pool remembers all earlier additions and has unlimited exponents. This includes reversal (the last proper prefix is the inverse label), and [OPEN](../z132/OPEN.md) (1) at any cut: its entire shift factors as q times a proper prefix. The question is whether bounded detours or these unrestricted factorizations at the visited levels force a payment, already in the first case not covered by the price-four theorem.

**Theorem under (HL).** There are infinitely many primes `p≡1 mod 840` with ★ and least active price five for which every initial negative divisor `<p` has length ≤L, yet the entire search misses. Only `p+5` and its multiples are active through price T. We can make p arbitrarily deep in the class 1 at each of any fixed finite list of primes.

(HL) is the usual asymptotic prime-tuples conjecture for any **fixed** finite list of primitive pairwise nonproportional affine integer forms with positive slopes and admissible product, on dyads, including after any fixed admissible progression restriction. In particular it gives the relative frequencies in §3. We use neither a uniform conjecture for growing tuples nor prime values of nonlinear polynomials.

This changes [OPEN](../z132/OPEN.md) from length six to **arbitrary fixed** length and from a one-edge choice to unrestricted multiplicative pooling, adding the full exits (1). For pooling and all the exits we strengthen its qualitative Dickson hypothesis. Limits below are first in Z for fixed W, then with W arbitrarily large, all with the bounds fixed. We use the asymptotic input only to construct examples against this search, not to infer anything at a prescribed prime.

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

In fact the whole word is `A,M,D,R`: the first remainder is `g t W+5`, and the block M leaves consecutive values `gW+5z,5C` by the continuant determinant identity (the zero t case uses `C=1`, M empty). More explicitly `C(g t W+5)−t d=5C` and `C(gW+5z)−z·5C=d`. Use the empty word for `1/0`. The condition on Z just ensures the first digit is ≥2; the same calculation works whenever `d<p`, since `W>5C` gives the displayed range of t. These formulas bound the length by `1+(C−1)+5C≤6s`. For fixed s, matching (2) sufficiently precisely fixes all constant digits and the two affine digits, giving a dictionary word if its length is ≤L. In particular this covers the starts in §1 with `s|6a, ab≤T`.

Suppose only that the variables match (2) modulo a fixed N divisible by 6. Write `C₀=(C,N), n=C/C₀`. For a word as above of length ≤L,

    3[g t + f ρ (k+5z) + 6(1+ρ)] / C   belongs to (1/n)ℤ,
    s ≪_L n^{E_L},                E_L=2^{3L+1}.                     (4)

Indeed `t≡−f Z, k+5z≡−g W mod C₀`, giving the first claim. For the second use the positive unit fractions of `t/C,z/C,k/(5C)` as in (3). The implied constant is independent of N. The statements also hold after interchanging Z,W. In particular imposing many profile digits cannot make the cost of infinitely many smooth multipliers disappear.

## 3. Two counting details for the construction

**Short words occupy few grid cells.** Let F consist of zero and the reciprocal HJ fractions of length at most L. On any circle grid of m equally spaced points the number in F is `O_L(m^{1−δ})`, `δ=2^{−L}`. Indeed F is covered by `O_L(m^{1−δ})` intervals of length `1/m`. Induct on L starting with one point. Digits `b>m^δ+1` in the first position give an interval next to zero of length `O(m^{−δ})`. For smaller b use that `x↦1/(b−x)` is 1-Lipschitz on `[0,1]`, and the preceding covering exponent is `1−2δ`.

**Summable exclusions.** We spell out how to take infinitely many grid tests without uniform prime tuples. Fix one admissible list of J forms in a progression parameter, restrict the parameter to a dyad of size X and count **relative to simultaneous prime values**. For a fixed modulus m, (HL) gives the uniform law on residues where every form is a unit modulo m: the local factors off m are unchanged and the factors on m are identical for the surviving residues. If a form takes a prime value dividing a fixed m this contributes nothing eventually.

Suppose a countable list of tests, indexed with multiplicities by positive integers d supported on a **fixed finite** prime set, uses `d≪X`, at most bounded multiplicity, and moduli m on that support with `d≪m≪d`. Here constants and the finite set can depend on everything fixed before X. Suppose each test loses `O(m^{−δ})` of the ordinary residues. The upper limiting relative loss is at most the sum of its individual limiting losses. To justify the tail:

* For `m≤√X` the relative count per residue is `O(1/m)` with a constant allowed to depend on this fixed list and support. Indeed on a progression of that residue, sieve out primes outside the support and a fixed finite set containing the coefficient and pairwise resultant primes. There are exactly J forbidden classes at every remaining sufficiently large prime. The classical fixed-dimensional upper-bound sieve on an interval of length `Y≈X/m` gives `≪ Y/(log Y)^J`: for instance use level `Y^{1/2}`, sifting limit `Y^{1/(2s)}` with s a sufficiently large constant, and remainder per squarefree h at most `J^{ω(h)}` (sum `≪ Y^{1/2} log^{O_J(1)}Y` by the divisor bound in mean). The product estimate is Mertens; the prime values are larger than the sifting limit. Divide by the (HL) lower bound. Now `∑ d^{−δ}<∞` on the fixed support.
* For larger m, ignoring primes costs a factor `O(log^J X)` and counting integers in the classes costs at most another constant factor since `m≪X`. There are only `log^{O(1)} X` tests, so the loss tends to zero.

Apply the finite union bound first, then let its cutoff tend to infinity. Thus we can use **exact fixed-test frequencies** when comparing the losses at different choices of the preceding parameters. In our applications all primes in m either give no forbidden class (already fixed to be units), or belong to a bounded list of primes tending to infinity. So in the limit the price of conditioning on prime values is at most twice the ordinary fraction, uniformly once these primes are sufficiently large. The constants for the tail argument itself need not be uniform. A test of bounded d occurring with a range restriction is simply overcounted by the whole residue test.

## 4. The primes and the alphabet

Here and in §§5–6 we use the elementary polynomial shapes in OPEN §3, which require no length cutoff in their derivation. For each dictionary word its label Q has shape

    Q = α p + β W   or   α p + β Z,        α≥0, β>0,

with fixed rational coefficients. Indeed in the first orientation `U Q=L₀p+j W`, where `L₀` is the first-deleted neighbor of P. Proper prefix continuants are constants, affine `λ Z+c` with `λ>0,c≥0`, or `α p+β Z` with `α,β>0`, and their interchanges: between the two moving digits the intercept is a nonnegative difference of reciprocal convergents, and after the second it is a strictly positive such difference times Z (OPEN §3). Thus after taking primitive polynomial parts we need just Z,W, one-variable affine forms with positive intercept, and mixed forms `αp+βW` or `αp+βZ` with both coefficients positive.

Require simultaneous primality **after removing fixed contents** of these forms, p, and the following additional forms (an overall rational scalar never matters):

* `ap+b` for `ab≤T, b≠5a`;
* for every rational rescaling `k=Q u/v` of §1, `k+1, k+p`. In the mixed case `k=αp+βR`, `R=Z or W`, the only split is `α=1/5` for `k+1`; then use both factors `R, 6R′+5β`, with R′ the other variable;
* for pure `k=tW` also `pk+1`. A nonintegral rational t can be ignored in this last requirement since W will be a sufficiently large prime.

The first two bullets give the same kinds of forms, now allowing mixed `r₁ZW+r₂Z+r₃W+r₀` with `r₁r₀≠0, r₂ r₃=0` and either sign of the constant. The last is `6t Z W²−5tW+1`. All evaluations at (2) are nonzero. As in OPEN §4, for each primitive integer polynomial F remove the fixed positive integer `c_F` having at each prime exactly the valuation of F at that profile. These are finite since the odd-prime evaluation is a fixed nonzero integer. Match (2) to sufficient precision to give those valuations. In particular Z,W,p lose no factors. We may merge proportional forms. For fixed large W the Z-dependent forms after substitution are affine; if two are proportional, use them once (the primitive integral forms on the final progression then coincide).

Let S be a finite set of primes containing those ≤B and ≤6T, those of all fixed contents and all rational scalars in the pool polynomials, and those of the constant prefix continuants and 840. This set is fixed **before** the next cutoff. At sufficiently precise agreement on S, all its primes have positive character at p by reciprocity. Take `s₀` a sufficiently large constant, depending on L and S, as specified by §5. Choose a fixed modulus N and classes of W,Z modulo N matching (2) so that:

1. All precision conditions above, all dictionary digits, and the pure-word formulas in §2 for every `s≤s₀` in either orientation are settled. The latter requires just the residues fixing t and k in that calculation and hence A,D as affine polynomials. Include any additional fixed precision requested in §1.
2. All primes in S, all coefficient primes of the primitive forms (nonzero coefficients), and all primes through twice the number of forms plus 10 are included. Use enough precision so all `F/c_F` are integral polynomials in the two progression parameters and units at every included prime.
3. For ★, choose a fixed integer `u₀>T+5` and a sufficiently large fresh prime `l≡−1 mod 4u₀` by Dirichlet. At this prime only, impose `p≡−u₀`, i.e. `ZW≡(5−u₀)/6`. We may avoid zeros of every listed form: none vanishes identically on this hyperbola by the displayed shapes and `b≠a u₀` for the extra shifts. Use the resulting residues in N. Then `V₀=(p+u₀)/l`, `C★=(l+1)/(4u₀)` give `p=4u₀ V₀ C★−u₀−V₀`. Only the precision at primes of S will be used in (4) for S-supported s, so the extra digit is harmless.

Choose W first on its progression with the W-only forms prime after content removal, then Z on its progression with the Z-dependent forms prime after content removal. Both lists are admissible, even before additional avoidance. At primes outside N the slopes of W-only forms are units. For a Z-form, in a mixed form either the intercept in Z is a fixed nonzero constant or the slope is proportional to W and the intercept reduces to a fixed nonzero constant at W. This also holds for `6t ZW²−5tW+1`; Z-only slopes are units. Thus no specialized form vanishes identically at a prime outside N; these primes exceed the number of forms. The local tests imply primitivity. In what follows we restrict these two (HL) choices by small relative losses, taking W arbitrarily large, then Z arbitrarily large depending on W.

At such a pair, `Z,W≡11 mod 20`, so `χ(Z)=χ(W)=−1` by `p≡−5` at both. Every additional shift `ap+b` with `b≠5a` has fixed part `a+b`, positive in χ, and a single residual prime, also positive since `χ(ap+b)=χ(b)=1`. For `b=5a` only the factors `sZ,sW` with `s|6a` are negative divisors; all are below p for sufficiently large variables. This verifies the active prices and initial lengths. The pool can stay in the following **fixed dictionary alphabet**: S together with the primes left after content removal from its labels and proper prefixes, and Z,W. In particular we do **not** give the pool the other auxiliary primes used to test (1). We now prove that this alphabet suffices to contain every learned prime by showing that every admitted short negative label still belongs to the dictionary.

## 5. Closing the pool with arbitrary multiplicities

Use the alphabet of §4 even before the words giving it have been reached. There are finitely many kinds of nonconstant prime in it, with sizes comparable to W, Z or `WZ`, with absolute comparison constants once the dictionary is fixed. The W-size ones are W and values `λW+c, c>0`, up to the fixed normalization already absorbed into the coefficients. Likewise for Z. The last kind has shape `αp+βR`, `R=W,Z`, both coefficients positive. All products below are multiplied by an arbitrary S-supported positive integer s. We take `W` large and `Z` sufficiently large after W; S-supported integers alone have positive sign.

**A single pure factor, `sZ` or `sW`.** These are the delicate cases: simply deleting residues uniformly modulo s after matching a long initial segment of the profile would be wrong. For `s≤s₀` use §2. For `s>s₀` put `g,C,f,n` as in (4). There is a fixed `η>0` depending only on L, for example `1/(2E_L)`, such that only `n≥s^η` need be considered, for large enough `s₀`. For `sZ`, use (4) in the interchanged order, since `s<6W` and Z can be arbitrarily large after W. For `sW`, if `n<s^η` then `s≤6N n` bounds s in terms of N alone; choose W large enough for (4) to apply also here. The primes relevant to `C₀` in that argument belong to S.

* For `sZ`, in the **W choice**, the fraction `t/C`, `t=[−f W]_C` (zero allowed), must be in F by §2. In the progression parameter it runs through a grid of size `C/(C,f N)=n/(n,f)≥n/6`.
* For `sW`, in the **Z choice**, the first remainder `r=[−p]_{sW}` must have `r/(sW)∈F`, by deleting the first HJ digit. The grid has size `s/(s,6N)=n`, whether or not `W>5C`.

Thus each limiting loss is `O_L(s^{−ηδ})` by §3. For each fixed N these grid moduli are comparable to s, supported on S, and `s<6W` or `s<6Z` respectively. The summable-exclusions argument gives loss less than 1/10 in each choice by taking `s₀` sufficiently large **before** choosing N. All implied constants in the individual limiting losses are independent of N.

**Only W-sized primes, not the preceding case.** For W now fixed, use all products d of S-supported numbers and these primes, with `d<p`, except for S alone and `sW`. In the Z choice the first-remainder grid has size `m=d/(d,6WN)`. Uniformly for W large, `m≫d^{1/3}`: if `W∤d` then `d≫W` and `m≥d/(6N)`; otherwise `d≫W²`, and `m≥d/(6WN)`. Also `m≫_{W,N}d`. The variable primes in m outside S have size comparable to W and bounded cardinality, so §3 applies with individual limiting losses `O_L(d^{−δ/3})`. Their sum tends to zero as W grows, by finite geometric series products over S and the bounded number of primes of size comparable to W, requiring at least one of the latter. This argument allows the number of copies to tend to infinity with Z.

**At least one Z-dependent prime.** By size, at most one. A prime of the mixed kind can occur only with a bounded s and no other nonconstant prime. A Z-sized prime can occur with `s≪W` and no other nonconstant prime, or with one W-sized prime and bounded s. The pure product `sZW` has positive sign since `6ZW≡5 mod p`. We treat the remaining shapes as follows.

1. For the finite list `d=αp+βW` or `αp+βZ`, `α,β>0`, use OPEN §3 item 1. Its calculation is independent of the ceiling: in the first case write `α=L₀/U` in lowest terms, `α<1`, `j=Uβ`. Then `U d=L₀p+jW` forces j integral. Use `P=HJ(U/L₀)`; the following ratio is `D₀/(jW)` with `D₀=(p+i jW)/U`, i the last-deleted neighbor. Its first digit is affine in Z after fixing residues modulo `U j`. The succeeding remainder is `(mW+5)/U`, `0≤m<Uj`. Reducing `m/(Uj)=t/C` gives the constant block `HJ(C/t)` followed by a ratio with numerator `(jW+zV)/C`, denominator `V=5C/U`, z the last-deleted neighbor; V is integral by the continuant determinant identity. The next digit is affine in W and the end block constant after fixing residues modulo `CV`. All required residues can be included at (2) in N, since there are finitely many choices **independent of N**. Interchange W and Z as necessary. This proves membership in the dictionary if the length is ≤L, not just integrality of one specialization.
2. The remaining shapes are `s(λZ+c)` with `c>0, s≪W` supported on S, or a bounded multiple of `(λZ+c)(μW+c′)` with `c,c′≥0`, not both zero. Here λ,μ are fixed positive rationals. For W fixed there are `log^{O(1)}W` choices. We recall the grid calculation of OPEN §3 item 2, checking the dependence on s. Write `d=(C₁ Z+D₁)/J` with integral coefficients depending on W and fixed positive denominator J. Take N divisible by these finitely many possible J. Set

       g=(6JW,C₁),   x=6JW/g,   y=C₁/g,    R=x d−y p=xD₁/J+5y.

   Discard nonintegral d or R, and `y≥x`. Here `R≫W` and `(g,R)=O(1)` uniformly. In the first shape `g=O(1)` since W is prime outside S and `D₁≥1`; likewise in the product shape if `c′>0` since the coefficient `C₁` has a fixed nonzero constant term as a function of W, and y grows. If `c′=0`, x,y are fixed, `c>0` and `R` is proportional to W plus `5y`. This gives both assertions.

   At large Z, `HJ(p/d)` starts with `HJ(x/y)` and the remaining ratio is `D/R`, `D=(p+x′R)/x`, with `x′` the last-deleted neighbor; this follows from `x d−y p=R`, `x′ y≡1 mod x` and `D>R`. Thus `[−D]_R/R` must lie in F. In the Z progression D steps by `g N/J`, giving grid size `≫_N W`. If d is nonintegral throughout the progression there is no test. Even allowing prime conditioning, all these tests together lose `o(1)` in the Z choice as W grows: for each fixed W use (HL) at these finitely many moduli, whose unit conditioning costs at most `O_N((log(3R))^{O(1)})` by Mertens since there are a bounded number of forms. Here `R≪W^{O(1)}`. This is beaten by the grid saving `W^{−δ}`.

All extra fixed precisions mentioned here can be imposed when selecting N in §4, before either variable grows. The two choices therefore leave positive relative lower proportions for all large W-dyads and then for all large Z-dyads at each selected W. Every permitted label in the entire alphabet is a dictionary label. This proves closure by induction on moves, and excludes the length exit by §2.

## 6. Excluding actual payments at all visited labels

Use (1) at **every** indicated rational rescaling of the finite dictionary, not merely the labels used to get the starts. The auxiliary primality requirements in §4 already handle X,S and one branch of Y. In fact if the relevant dividend `p+k, k+1, pk+1` is one listed nonsplit form, its prime after content removal tends to infinity, while its cofactor is fixed. Each possible x or y in (1) is then a fixed positive rational constant or such a constant times the dividend, at most one using the latter option. For the split dividend each of the two indicated factors may be assigned to at most one of x,y, up to fixed positive rational constants. There are finitely many assignments (clear denominators and use the fixed contents).

**Pure levels `k=tR`, `R=W,Z`.** Here t is a fixed positive integer since R is a large prime. Use `p≡−5 mod R`. For X and S the nonsplit dividends reduce to −5 and 1, respectively. If neither variable takes the large factor then `k|x+y` is impossible; `k|px+y` requires `y=5x`, by size modulo R. Hence `k|6ZW x` and `(x,k)=1` by (1). Thus `t|6` for large Z,W. Since `R≡k≡3 mod 4`, this forces `t=1`, but both `R+1` and `R+p` are nonzero modulo 5.

If one variable takes the large factor, let λ be its fixed positive rational coefficient of the entire dividend and c the other variable (a fixed positive integer). Modulo R, the only possible cancellation for `x+y` on X or `px+y` on X or S would be `c=5λ`: on X the two mixed expressions reduce to `25λ+c` or `−5(c+λ)`, and on S they are `−5λ+c` or `−5c+λ` (the latter would give `λ=5c`, impossible since `4λc≤1`). But `c=5λ` forces the integral remaining factor to be `1/(4λ c)=5/(4c²)`, impossible. These reductions are comparisons of fixed rational numbers at unbounded primes. Finally at `k=tW`, Y uses the listed `pk+1`, which is 1 modulo W; `x+y` again reduces to a fixed strictly positive rational, impossible. Pure `tZ` at Y is treated below.

**Mixed levels `k=αp+βR`, `R=W,Z`, `α,β>0`.** Test X and S first. For any one of the finite assignments above the required divisibility by k must hold polynomially in `ℚ[Z,W]` to survive for arbitrarily large W and then arbitrarily large Z. Indeed k is irreducible, linear and primitive in Z over `ℚ[W]` (also when `R=Z`). A nonzero remainder in `ℚ(W)` stays nonzero outside finitely many W. For fixed such W clear the denominators of the univariate quotient and remainder; the integer k at a hit would divide a fixed nonzero integer, impossible as Z grows.

Modulo k the variable R is free and `p=−βR/α`. For X the dividend reduces to p. Thus `x+y` is a nonzero polynomial in p with positive coefficients, and likewise `px+y`. For S with nonsplit `k+1`, `px+y` is again nonzero. For the only split S case write `k=(p+jR)/5`, `j=5β`, necessarily integral j since `5k−p=jR` and R is prime. Put `F=6R′+j`, so `k+1=RF/5` and `F=5/R` modulo k. The condition `y=jRx` in this quotient forces the exponents of R in the two monomials to differ by one. With at most one copy each of R and F across both sides, the only options are:

* x is constant, `y=jRx`. Then `20j x²|6R′+j`, so `j|6` and `5|6R′+j`. But `R′≡1 mod 5` and no divisor of 6 is 4 modulo 5.
* y is constant, `x=yF/(5j)`. Then `4y²|jR` by the budget, while `j|6y` by integrality of x and primality of the large R′. The first requires `ν₂(j)≥2+2ν₂(y)`, the second `ν₂(j)≤1+ν₂(y)`.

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

For fixed W the Z dyad has p comparable to Z with fixed constants, so these finitely many deletions have zero relative cost in (HL). This completes the theorem.

**What failed.** The coincidence with the first unpaid price is real, not an arbitrary costly launch: `p+5=6ZW`, and (for example) `2Z` gives a negative word of length four by the calculation in [z127 WILD](../z127/WILD.md) §2. Nevertheless the large factor supply from all reached labels and prefix continuants can sustain neither a short-word exit nor a payment at their bounded rational multiples. The positive relation (3) and partial-precision bound (4) are what let this persist for every prescribed fixed length and with no cap on the exponents. A proof by such moves would need to use information absent from this model, for example admitting growing word lengths, feeding back other factors, or using the full least-failure assumption rather than just the shifts of p. Nothing here guarantees any such exit at a prescribed prime.
