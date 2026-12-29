# OPEN — trapping all paths through length six at active price five

## §0

Result: Under Dickson, infinitely many primes `p≡1 mod 840` have `H=5` with `p+5` the only active shift through price five and all prime factors of `(p+5)/6` equal to 1 mod 5 (so the first [z127 WILD §2](../z127/WILD.md) exit misses), but **no** path in its §4 search from any price-five label to HJ length at most three through lengths at most six; they have ★ elsewhere.

Label: CONDITIONAL on qualitative Dickson for finite lists of affine forms (§4); also Dirichlet, CRT, Mertens, quadratic reciprocity, the negative continued-fraction identities in [Z68_SIGN §2](../../Z68_SIGN.md) and the ES decoder in [DEDEKIND_ES §4](../../DEDEKIND_ES.md). §5 is EVIDENCE only.

Scope: Answers the last question in z127 WILD §4 conditionally, for `p+5`, **not** the inverse `5p+1` branch. **Unbounded number of moves** from all eight starts (including the length-six labels), arbitrary reversals, every cut and every negative divisor including composites. Not a fixed-tree obstruction. This does not treat ceilings above six, other starts or other ways of paying, including NF1 at W (WILD §2.1). This is not the [z126 R=5 prefix](../z126/WILD.md) suggested as a test; Z is not shown to be the least nonresidue. No explicit trapped prime is known here; small examples do escape (§5). No proof or disproof of ES.

Review: cross-model, both Opus audits of `bf65f51ed` ACCEPT-WITH-FIXES. [A](../../data/z132/xreview/REVIEW_OPEN_OPUS.md) `27be2ee65` and [B](../../data/z132/xreview/REVIEW_OPEN_OPUSB.md) `25e27bd5c` checked §§1–4 by hand, including the finiteness argument, residue count and Dickson admissibility. Independent bounded word enumerations (A: `C≤1000`, block continuants ≤5000; B: `a,b≤400`), simulated closures and small-prime searches; details and limits in their reports. Neither audit verified Dickson, a genuine trapped instance, numerical residue avoidance at asymptotic size or priority. [Opus C](../../data/z132/xreview/REVIEW_OPEN_OPUSC.md) `74abe266b` ACCEPT-WITH-FIXES on the delta to `79fe7641d`: audited and replayed the script, independently enumerated (3) through block continuant 2500 (complete for `C≤500`), checked the §4 shapes on all 216 label and prefix forms from the table, ★, start lengths and the z127 escape. Re-read §§2–4 without independently re-deriving finiteness or the density estimate. Final editorial fixes not re-reviewed.

Triage: BARRIER-SCOPED.

STATUS delta: none.

| Screen | Check |
|---|---|
| F1 odd squares | The starts require negative units; no such Jacobi sign at a square. |
| F2 numerator eight | The short negative word decoder is for four, not eight. The separate ★ uses `ℓ★≡−1 mod 28` and one may take `ℓ★≡27 mod 56` so its middle digit is 4 mod 8. No conclusion for 8/131 or 8/241. |
| F3 composites | The construction requires primality, including the character at p. It gives no implication at 105, 4545 or other composite zeros. |
| F4 restricted zeros | The trap need not occur at every soluble prime. No assertion that ★ or either López branch always succeeds; no prediction on 409, 2521 or 3361. |

**Approach.** At each cut, the walk can use every negative divisor of the product of the label and the prefix continuant. We first prove finiteness of a set of polynomial words without bounding its constant digits in advance, then choose the primes to keep the walk inside that set by excluding nonpolynomial short arrivals at growing moduli.

## 1. Statement and setup

Let `K` denote the negative continuant (diagonal digits, adjacent entries −1), `K(∅)=1`. Write `HJ(n/m)` for the ceiling continued fraction with digits ≥2, using the empty word for `1/0`. At a prime `p≡1 mod 840` call an integer negative if `χ=(·/p)` takes value −1 there. A shift `a p+b` for positive integers a,b has price `ab` and is active if it has a negative divisor. At a negative label `1<q<p` with `w=HJ(p/q)` allow reversal (`q↦q⁻¹ mod p`) or, at **any** `2≤i≤len(w)`, replacement by **any** negative divisor below p of

    K(w₂,…,wᵢ₋₁) p + K(wᵢ₊₁,…,w_end) = q K(w₁,…,wᵢ₋₁).             (1)

This is the two-deletion rule (the equality follows by continuant expansion or Z68_SIGN Lemma 1(ii)). Only the *new* length is tested, even if the arriving divisor is smaller than the product of the two remaining continuants.

**Theorem.** Under Dickson there are infinitely many such primes

    p = 6 Z W − 5,     Z,W distinct primes ≡11 mod 20,

with the only active shift through price five equal to `p+5`. Its negative divisors are `h Z,h W` for `h=1,2,3,6`; the lengths for these four h are `6,4,4,6` respectively. The closure from all eight starts under (1) and reversal restricted to lengths ≤6 has no label of length ≤3. Yet p has a negative label of length three even on ★. Here ★ means `p=4u v d−u−v` with positive integers, giving `4/p=1/(u v d)+1/(p v d)+1/(p u d)`.

Here `H` denotes the least active price. We use two independent variables Z,W. Their **profile** is a target pair in the product of the local rings `∏ℓ ℤ_ℓ`, not an equality for actual integers:

    (Z,W) = (1,1) at all odd primes,   (3,1/3) at 2.                     (2)

Thus p has profile 1 everywhere. A rational affine digit is allowed when its value lies in each local ring at the indicated pair. For any finite list of digits these are finite congruence tests. Actual Z,W need match (2) only to fixed precision at the primes of the initial modulus in §4. When interchanging Z and W, test the renamed word at the swapped dyadic pair `(1/3,3)`. In particular for fixed positive integers h,j, there are only finitely many positive integers n dividing `h Z+j` at the profile: the odd part divides `h+j` and the dyadic valuation is bounded. The same holds for W.

## 2. The finite set

Consider **all** polynomial words

    P, A, M, B, T,          K(P,A,M,B,T)=6 Z W−5                         (3)

of length ≤6, where P,M,T are constant blocks of digits ≥2, A a rational affine digit of positive slope in Z and B likewise in W, both integral at (2). Include the other order of variables. Denote the label by the continuant after deleting the first digit. We prove that the set of words is finite and their lengths are all ≥4.

Put `U=K(P), C=K(M), V=K(T)`. Write i for K of P with last digit removed, k for K of T with first removed, and t,z for K of M with first, respectively last, removed. A deletion from an empty block has value zero. Thus `tz≡1 mod C`, and each neighbor is strictly smaller than its block value and coprime to it. The two-digit continuant expansion gives

    C p = (U C A − i C − U t)(V C B − k C − V z) − U V.

Indeed the two factors are `K(P,A,M)` and `K(M,B,T)`; use the determinant-one continuant matrix across M. Since p has no linear terms, the factors equal `h Z, j W`, with positive rational slopes satisfying

    h j = 6 C,             U V = 5 C.

Both slopes are integers: the factors are integral at (2) and Z,W are local units. At the profile `gcd(h,C)=gcd(U,C)` by the first factor, and likewise `gcd(j,C)=gcd(V,C)`. If both U,V were divisible by 5 these gcds together would supply one more 5 than in C, impossible. Reverse if necessary to put the factor 5 in U. Write `a=U/5, b=V`; then `C=ab`. At every prime the gcds give `a|h, b|j`, since `gcd(U,C)=a` and `gcd(V,C)=b` by `5∤b`. The remaining factors multiply to six:

    U=5a, V=b, C=ab,  5∤b,   h=e a, j=f b,   ef=6.

This gives the exact congruences at (2)

    e Z ≡ −i b − 5t  (mod 5C),        f W ≡ −k a − z  (mod C).          (4)

Multiplication gives `1≡i b z+5k a t mod C`, since `Z W=1`. In particular

    (a,b)=1,           t≡i b mod a,           z≡5k a mod b.              (5)

At `C=1`, the block of value 5 has `i≡−e mod 5`, so i is not 1; the length is at least four. At `C>1` this follows from P,M nonempty. For finiteness it suffices to bound a,b; each block with fixed continuant has only finitely many choices by the ceiling algorithm, and then A,B are fixed.

**Case `b=1`, `C=a>1`.** If M has one digit, `a|f W+1`, giving finiteness. If P has one digit then `t≡1 mod a` by (5), hence `t=z=1` and the same applies. Otherwise both have two digits because their total length is at most four. Then `tz=a+1, i|5a+1`, and `i=t+h₀ a`, `0≤h₀≤4`. If `h₀=0` then `t|4`. Otherwise `n=(5a+1)/i≤5` and `(5−n h₀)a=nt−1` with positive left coefficient (equality zero would give `i=5a+1`). Thus `a≤5t`, bounding z. In either case `a|f W+z` and `a|f W t+1` bound a by the profile observation.

**Case `b>1`.** If M has one digit, `a|f W+1, b|e Z+5` suffice. Otherwise M has two and P,T one each, so `i=k=1, tz=ab+1`. From (4)–(5) we have

    a|f W+z,    b|e Z+5t,    a|f W b+1,    b|e Z a+1.

For the last two multiply by t or z and use `5∤b`. If either a or b is bounded both are. Assume therefore a sequence with both tending to infinity. Write `t=b+u a, z=5a+v b` with integers u,v.

* For b odd, `b|e a+1` and `b|e+5t` give `b|5u−e²`. This multiple is nonzero, so `|u|≫b`. Since `t>0`, `u>−b/a`, hence u is positive eventually. But then `t≫ab`, z is bounded, a contradiction.
* Otherwise a is odd, so `a|f b+1, a|f+z` give `a|v−f²`. If the multiple is nonzero the same argument (`v>−5a/b`) bounds t, a contradiction. If `v=f²` then `t=(ab+1)/(5a+f² b)<a/f²` for large a, while `a|f t+1`. This forces `f=1, t=a−1`, giving `b=5a(a−1)−1` odd, a contradiction.

This proves finiteness without restricting the number of moves or assuming the polynomial labels exhaust actual short labels. The ceiling six enters here through `len(P)+len(M)+len(T)≤4`; the residue estimate of §3 alone would work for any fixed ceiling. See §5 for the small list observed in bounded enumeration.

## 3. One step from the finite set

All statements now involve just finitely many polynomials. Take W large, then Z sufficiently large depending on W. Impose as much finite precision of (2) as needed below. Every word in (3) then specializes to a genuine HJ word, closed under reversal. The initial labels are included: for `q=h Z` prefix `(6/h)W` to `HJ(hZ/5)` (and interchange). Here `hZ≡h mod 5`, so after the first varying digit of `HJ(hZ/5)` the remaining word is `HJ(5/[−h]₅)` with brackets least positive residues, giving the stated lengths.

The polynomial label Q of (3) and any proper nonempty prefix continuant D have these shapes, with positive rational coefficients unless otherwise specified:

* `Q=αp+βW`, `α≥0, β>0`, with α zero exactly when P is empty. Indeed `U Q=L p+j W` by Z68_SIGN Lemma 1(ii), L the first-deleted neighbor of P.
* D is constant before A. From A until just before B it is `c Z+d`, `d≥0`. In fact for a prefix `M₀` of M with continuant `C₀` and first-deleted neighbor `t₀`, it equals `(C₀/C) h Z + U C₀(t/C−t₀/C₀)`. The parenthesis is nonnegative since reciprocal HJ convergents increase.
* From B on, D has shape `α′ p+β′ Z` with both coefficients positive. Expand across M with the prefix `T₀` of T in place of T. Writing `V₀,k₀` for its continuant and first-deleted neighbor gives `D=(V₀/V)p+h Z V₀(k/V−k₀/V₀)`, with strict inequality in the parentheses because the prefix is proper.

Use the interchanged shapes too. All nonconstant factors displayed are irreducible over the rationals (a mixed one has nonzero constant term and just one pure linear term). They have nonzero values at both local pairs in (2). We arrange in §4 that **each** equals a fixed positive rational constant times a prime, with the constant determined before specialization. Consequently every divisor of `Q D` in (1) belongs to a fixed finite list of positive rational multiples of subproducts of these factors. Indeed clear denominators; each fixed denominator cancels against the fixed numerator since all the variable primes are arbitrarily large. This allows coincidences of primes.

Terms growing faster than p cannot be arriving labels. Thus apart from constants we need consider only:

1. `d=αp+βW` or `αp+βZ` with `α≥0, β>0` (including pure multiples);
2. linear `d=λ Z+d₀` or `λ W+d₀` with `λ,d₀>0`, or `d=(λ Z+m)(μ W+i₀)` with `λ,μ>0, m,i₀≥0` (positive rational factors).

In particular no square in one variable occurs: a pure W label requires P empty, and then every nonempty prefix involves Z. All constants have positive character at sufficiently high precision of (2), by reciprocity. So do pure multiples of `Z W` in item 2, since `6 Z W≡5 mod p`. This sign exclusion matters: the proof does not prevent short **unsigned** arrivals among these two kinds. In §5's simulation, for example, constants 2 and 3 would be immediate terminals.

**Item 1.** Every such arriving label below p of length ≤6 produces a word from (3). Here are details to handle the specialization issue. For the W version write `α=L/U` in lowest terms (`0/1` allowed); `α<1` is necessary. Write `j=Uβ`; `U d=L p+j W` forces j integral as W is a sufficiently large prime. Take P with `HJ(U/L)` as digits, with last-deleted neighbor i (`iL≡1 mod U`). Then

    p = U D − i j W,                  D=(p+i j W)/U.

D is integral by the label relation. The word starts with P followed by `HJ(D/(jW))`, by matrix multiplication and `D>jW` (also `gcd(D,jW)=1` by primality of p). Its next digit and remainder are

    A=ceil((6 Z+i j)/(U j)−5/(U j W)),     R=A j W−D=(s W+5)/U,
    s=U j A−6 Z−i j,                     0≤s<U j.

For `W>5` the slack in the ceiling is less than `1/(U j)`, so A is affine in Z once `Z mod U j` is imposed. Write `s/(U j)=t/C` reduced, using `0/1` at zero. Then `C R−t j W=5C/U=:V` is integral and positive. As above, `HJ(jW/R)` starts with `M=HJ(C/t)` followed by `HJ(D′/V)`, where `D′=(jW+z V)/C` and z is the last-deleted neighbor of M. Indeed `D′` is integral by `tz≡1 mod C` and `D′>V`. Its first digit B is affine in W after `W mod C V` is imposed and its remaining digits T are constant, since `B V−D′` is fixed. All imposed residues can be taken from (2): a failing integrality congruence simply removes the candidate. The identities give (3) polynomially, since `U C A−i C−U t=6 Z C/j` and `V C B−k C−V z=j W`. The other orientation is identical.

**Item 2, nonmonomial.** We will exclude even *unsigned* short lengths using one moving congruence per candidate. With W fixed, write `d=C₁ Z+D₁` with nonnegative rational coefficients depending on W, and fix a common constant denominator J for these coefficients. Put

    g=gcd(6 J W,J C₁),    x=6 J W/g,   y=J C₁/g,
    R=x d−y p=x D₁+5y.

Here x,y are coprime; for `C₁=0` they are 1,0. Discard `y≥x` (then `d≥p`) and nonintegral R. We have `R≫W` and `gcd(g,R)=O(1)`:

* If `C₁=0`, d is linear in W with positive constant term, giving this directly.
* If `C₁` has nonzero constant term then g is bounded (W is prime); R grows since either `D₁` is positive or y grows. This includes `C₁` constant with `D₁>0`.
* Otherwise `C₁` is proportional to W; x,y are fixed, `D₁` is a positive multiple of W after excluding pure `Z W`, and the assertion follows from `5y>0`.

Let `x′` be the last-deleted neighbor of `HJ(x/y)`. For Z sufficiently large, by the same continuant split as in item 1, `HJ(p/d)` starts with `HJ(x/y)` and then `HJ(D/R)` where `D=(p+x′R)/x` is integral and exceeds R. Thus a necessary condition for length ≤6 is that

    r=[−D]_R,              HJ(R/r) has length ≤6.                        (6)

Here `R>1` and `gcd(D,R)=1` because p is prime and exceeds R. There are `O(R^(5/6) log⁴(2R))` possible r: the digit product lies between R and `2⁶ R` by the continuant recurrence, the largest digit is at least `R^(1/6)`, and the at most five others have product `≤2⁶ R^(5/6)` (sum the harmonic series in all but one free digit). Once they and the position are known, the missing digit is fixed by linearity with positive coefficient.

On Z in a fixed class modulo J the change of D per step is g. Thus (6) costs `O(R^(−1/6) log⁴(2R))` of the Z classes modulo `J R`, including the bounded gcd loss. If integrality fails on that class no arrival is possible. This is the only moving avoidance estimate needed.

## 4. Simultaneous prime choice

Use Dickson in the form: a finite list of distinct primitive integral affine forms of positive slope, with no prime dividing their product at every integer, takes simultaneous prime values arbitrarily far out. Apply it twice, not to bivariate polynomials.

Take the primitive integral representatives F of all nonconstant factors in §3, and also `Z,W,p`, `p+s` for `1≤s≤4` and `sp+1` for `2≤s≤5` (divide polynomial contents when needed). These extra mixed polynomials are of shape `r₁ Z W+r₀` with `r₁r₀≠0`. For each F prescribe the positive integer `c_F` with valuations exactly those of F at (2). This is finite because the odd-prime evaluation is a fixed positive integer and the dyadic evaluation is a nonzero rational integral at 2. For the unnormalized extra shifts the total prescribed constant factor is `s+1`, as p has profile 1. In particular Z,W,p have prescribed factor one.

Fix an initial modulus `N₀` and match (2) there to ensure the following. First determine the finite candidate lists and item 1 residue tests using the `c_F`, **before** choosing `N₀`.

* Include all fixed congruences and character tests of §§1–3, in particular `p≡1 mod 840`, the digit denominators in (3), the item 1 moduli `U j` and `C V` (both orientations), and the primes of all nonzero coefficient numerators and denominators of the candidate list. This includes the prime 29, for instance, from the odd-profile value of `(p+144W)/5` in §5.
* Include every prime of the `c_F` and of the nonzero coefficients of the primitive forms, and all primes up through the number of forms plus 7 so that larger primes cannot be covered by one root per form.
* At each included prime take enough precision that every F has valuation exactly as prescribed, preserved by further refinements, and `F/c_F` is integral and a unit there.

For a separate ★ choose a sufficiently large prime `ℓ★≡27 mod 56` by Dirichlet, outside `N₀`. Prescribe `p≡−7 mod ℓ★`, i.e. `6 Z W≡−2 mod ℓ★`. We may pin two nonzero residues avoiding every F there: none vanishes identically on this hyperbola (the extra shifts have `s≤5`, and the other mixed factors have a nonzero pure linear term). Substitution leaves only a bounded number of excluded W. Include ℓ★ in the fixed modulus with these new classes, not (2) at ℓ★.

First take W arbitrarily large on its progression making every W-only `F/c_F` prime. Dickson applies after substitution: primes of the modulus are avoided, others exclude at most one class per form. Next, with this prime W fixed, the remaining `F/c_F` are affine in Z, and **none** vanishes identically at a prime outside the modulus: every mixed `r₁ Z W+r₂ Z+r₃ W+r₀` in the list has `r₂ r₃=0` and `r₁ r₀≠0` by the §3 shapes and the added shifts. If `r₃=0` the intercept in Z is a nonzero fixed integer. Otherwise the slope is `r₁ W` and at primes dividing W the intercept reduces to `r₀≠0`. Coefficient primes were included. This also handles the added shifts; Z-only forms are immediate.

Refine the fixed Z progression to a modulus N divisible also by every `J R` in §3 item 2. We can take `N=W^{O(1)}` since the list is fixed. Among all residues, the fraction satisfying the fixed progression and avoiding zeros of all the remaining forms at the additional primes of N is `≫(log(3N))^{-O(1)}` by CRT and Mertens (at most the fixed number of forms excluded per prime). The total loss for (6) is `O(W^(−1/6) log⁴ W)`. Thus a class survives. Dickson on this progression gives Z arbitrarily large: primes of N are avoided and all others still exclude fewer than all classes. At each application these local tests imply primitivity, and any coincident forms can be taken once.

At the resulting p, `χ(Z)=χ(W)=−1` by reciprocity using `p≡−5` at these primes and `Z,W≡11 mod 20`. The other shifts listed have only positive factors: the fixed factor `s+1` has only small positive primes and the whole shift is positive in χ, so its remaining prime is positive. This exhausts shifts through price five since a common factor of a,b can be removed there. The price-five labels are therefore exactly the starts specified. The finite set in §2 contains them and remains closed for every admissible step by §3. Yet `p=ℓ★ v−7` with `v=(p+7)/ℓ★`, giving the ★ word `[[v,(ℓ★+1)/7,7]]`. Its label ℓ★ is negative since `χ(ℓ★)=(−7/ℓ★)=(ℓ★/7)=−1`. This completes the conditional construction. It leaves open any general rule forcing the final divisor outside that closure.

## 5. Bounded replay (EVIDENCE, not a proof input)

Here are the words found for `C≤1000`, normalized by putting 5 on the U side. Each row occurs in both variable orders and also has its reversal. Digits inside a block are comma-separated; `–` is empty. The two missing affine digits are determined by `h=e a, j=6b/e` and the two factors in §2.

| a,b,e | P | M | T | length |
|---|---|---|---|---|
| 1,1,1 | 2,2,2,2 | – | – | 6 |
| 1,1,2 | 3,2 | – | – | 4 |
| 1,1,3 | 2,3 | – | – | 4 |
| 1,1,6 | 2,2,2,2 | – | – | 6 |
| 1,2,1 | 2,3 | 2 | 2 | 6 |
| 1,2,3 | 5 | 2 | 2 | 5 |
| 1,3,2 | 5 | 2,2 | 3 | 6 |
| 1,4,1 | 5 | 4 | 4 | 5 |
| 1,24,1 | 5 | 24 | 5,5 | 6 |
| 2,1,2 | 2,2,4 | 2 | – | 6 |

For example, `(1,24,1)` gives `[[5,(Z+29)/120,24,(W+1)/4,5,5]]` with label `(p+144W)/5`. The script presupposes the §2 normalization and (4)–(5), so checks the table, not that reduction. For independent enumerations directly from (3) see [A §3.2](../../data/z132/xreview/REVIEW_OPEN_OPUS.md) and [C §1, replay 2](../../data/z132/xreview/REVIEW_OPEN_OPUSC.md). The script loops over `C=ab≤1000` and `ef=6`. By (4), `t≡−1/(f W) mod a` and `t≡−e Z/5 mod b`; (5) ensures CRT applies. This determines t, then z, i and k, hence the blocks by HJ (reverse for i). The observed maximum C is 24. **No claim of numerical exhaustiveness beyond the cutoff:** §2 proves finiteness, not that 24 is the global maximum.

[Lane replay](../../scripts/z132_open.py), exact integer arithmetic:

```sh
(ulimit -v 900000; TMPDIR="$(mktemp -d)" timeout 30 uv run --offline --no-project python -B scripts/z132_open.py)
```

A separate simulation takes representatives matching (2) modulo the eighth power of the product of primes ≤100, with offsets specified in the script. It treats each Q and each prefix D after stripping those primes as having at most one remaining prime factor; it does **not** check this assumption or primality of Z,W,p. At every step it allows all resulting divisors, excluding only small-prime constants and multiples of `ZW`, and checks that every retained label through length six belongs to the table. Of the 40 specialized labels, 36 are reached (8,8,20 at lengths 4,5,6). Before the sign exclusions, the additional short arrivals from this set are `2,3,4,5,6` and `κZW` for `κ=1,2,3,4`; only 2 and 3 have length ≤3. This is one simulated closure, not an actual instance of §4 or a test of the density argument. The two independent reviews report similar simulations and the same table in their bounded ranges.

The real prime `1423321≡361 mod 840` in [z127 WILD §4](../z127/WILD.md) is **outside** the §§1,4 family already on congruence grounds (`p≢1 mod 7`). It escapes through `302→906→111→5604`. The second step uses the prefix `1138971=3·31·37·331` and a negative factor 37. The profile and prime choices, not the shape `p=6ZW−5` alone, are essential to our argument.
