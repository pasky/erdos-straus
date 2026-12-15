## §0
Result: A bounded translation can erase the unique, invisible Type I solution on a common prime support without changing any of its Legendre signs, leaving neither type anywhere on that support; two off-support Type II exits defeat the construction. Label: CERTIFIED (pair above 10¹⁹, two independent engines, §4); CONDITIONAL (infinite paired version on Bateman–Horn for five explicit polynomials after progression; elementary reductions PROVED rel. z84/z89)
Scope: Arbitrary powers on the indicated support of the least denominator, no restriction on the other denominators. **Not** erasure over all integers, nor a counterexample to ES. §5 separately conditional on Hu Thm 2.2.
R2 (§§6–11): For almost all primes **every** solution has at least two primes occurring to exponent one in its least denominator, even after deleting any one prescribed poly(log log X)-sized set of primes. Also `x/P⁺(x)>(log p)^γ` for every fixed `γ<2 log 2−1` almost always. Label: PROVED rel. §6 inputs; no claim of external priority.
Review: cross-lab Opus ACCEPT, `data/z108/xreview/REVIEW_STANDARD_OPUS.md`: `e16867c08` on `ba24cfb8d` §§1–5 (finite coverage §4); addendum `bf8d188f9` on `ac7cf598f` §§6–11 (analytic, including the moving-center majorant and CRT errors at the level of z104 §14.1; no numerical or priority check). Separate orbit-specific review `a9fc9659c:data/z108/xreview/REVIEW_ORBIT_OPUS.md` accepts the §9 shear and exponent bookkeeping, taking the old z80 sparse-set transfer as input.
Triage: NULL §§1–5; RECORD candidate §§6–11 (new statistic, not a larger bound on the single largest prime)
STATUS delta: proposed §1D: For any one predetermined set of ≤`(log log X)^B` primes (fixed B>0), outside `≪X/(log X)^{1+.05/max(B,2)−o(1)}` primes in `(X,2X]`, every solution's least x has two distinct prime factors occurring exactly once outside the set. Separately, almost always `x/P⁺(x)>(log p)^γ` for fixed `γ<2 log 2−1`. PROVED rel. Mertens, Brun–Titchmarsh, Siegel–Walfisz (ineffective), Selberg 3/16, z80 `EXTREME` §1 and z104 `COMPLEMENT` §14 (z108 `STANDARD` §§6–11).

## 1. Attack the missing tail directly

For prime p≡1 (24), the negative-seed projection in `notes/z89/OBSTRUCT.md` §11 sees every Type II but can miss a Type I triple

    (ebd, etd, pebt),    k=4ebd−p,   H=(4ebt−1)/p,    b+t=dH,    kH=4eb²+1.

At 200041 the hidden triple uses d=1. Try to make **all three** letters e,b,t prime and of negative, negative, positive character respectively. Then t must be odd, so d cannot be 1. Take d=2. To keep the hidden k large choose `k=2ab+c` with c an odd square, b≡3 (4); this gives `(p/b)=(−c/b)=−1`. A balanced factorization taking care of both carries is

    c²e=nk−a²,   c²H=4nb²−2ab+c,   t=2H−b,   p=8eb−k.

It makes the last equation of the display above automatic. Take `(a,c,n)=(37,9,4)`. Write b as variable, P for this p, Q=P−D with D=114240. Thus

    k=74b+9,    81e=296b−1333,     81t=32b²−229b+18,
    81P=2368b²−16658b−729.

D was chosen by searching multiples of 840 keeping primality and the three characters, **not** to preserve the factorization. The experiment is to knock out the hidden solution by a bounded translation, demanding that no other factor allocation repair either type, even far from the original denominator. This differs from killing small k, small norm rows or a family of fixed ET periods (`notes/z101/OBSTRUCTION.md` §§4–6). It still has a support cost.

**Exact tests.** For `p/4<x≤3p/4` and `j=4x−p`, a triple with least denominator x requires one of

    II: j | u+v,      I: j | p u+v,                      u,v | x.             (1)

Indeed the remainder `j/(px)` splits iff two divisors of px are opposite mod j (cancel their ratio in `(jy−px)(jz−px)=(px)²`); equal p-content cancels. Conversely with `c'=(u+v)/j` use `c'px/u,c'px/v`, or with `c'=(pu+v)/j` use `c'x/u,c'px/v`, checking the ordering if needed. The equivalent shell tests from `notes/z84/GEOM_LATTICE.md` Thms 1,3 require `x=FUV` with

    II: j | U+V,      I: j | 4FU²+1 and (F/p)=−1.                           (2)

In II put `f=(U+V)/j`, `A=4FfU−1`. Then `AV=pf+U`, so `χ(UV)=χ(A)=−1` by z84 Thm 3(a), where χ is the Legendre symbol mod p. Thus in either case x has a negative prime. We never infer (1) or (2) from that sign.

## 2. An actual translated pair

Use

    b*=724634171, e*=2648045843, t*=207444810506743291,
    P*=15350915980075480561, Q*=15350915980075366321.

All five are primes. Both inputs are 1 mod 840 and on the alphabet `2,3,5,7,b*,e*,t*` the signs are `+,+,+,+,−,−,+`. On **every** least denominator whose prime support is contained in this alphabet, arbitrary exponents, the verdicts are:

| input | eligible x in the entire size interval (before signs) | Type I | Type II |
|---|---:|---:|---:|
| P* | 9894 | only the §1 triple | none |
| Q* | 9894 | none | none |

The survivor has `k=53622928663, H=103722405615688731`. It is invisible, not merely a large-k visible triple. In fact `k>8 max(e,b)`, `H>4 max(e,b)`, `t min(e,b)>P`. The only negative divisors of `X_k=2eb` are e,b,2e,2b; of `Y_H=ebt` they are e,b,et,bt. So none lies respectively in `(k/4,P)` or `(H/4,P)`. The other p-free denominator exceeds P. The remaining p-multiple cannot come from a canonical C label either: `4ebt−1=PH`. This is the z89 §11 visibility test. Primality of e,b,t and these inequalities remove **all** the divisor ambiguities, including the opposite end of the P-multiple.

**Forced alternative.** The alignment `b≡−1 mod 36` gives `P+9=b(8e−74)`; therefore (★) itself fires at `u=9, B=8e−74, C=(b+1)/36`, with moving gap `9+B`. Here C is odd. At Q* the much cheaper alternative is `92|Q*+3`, so after `(Q*+3)/4` the divisors 1,23 are opposite mod 3. Both exits are actual off-alphabet solutions. The Q choice did not screen out this easy route. Thus even a *successful* total erasure with these supports is not evidence that Q is unusually hard. The point of the pair is to test using all signs and allocations in a hostile solution's own factors to capture the other solutions.

## 3. How often can an outside split return on the same alphabet?

**Conditional theorem.** Take any finite set S containing `2,3,5,7`, disjoint from the five starred primes, such that all its primes have positive character at both starred inputs. S can be arbitrarily large, e.g. add primes congruent to 1 modulo `8P*Q*` by Dirichlet. Subject to the prime-value lower bound below there are infinitely many b for which the verdicts of §2 (not the counts of eligible x) hold with `S∪{b,e,t}` replacing the seven letters, including invisibility, equal signs and both outside exits. Here `k` grows like `√P` and `H` like P. In particular S is fixed before counting b, not allowed to absorb arbitrary new prime factors of x.

*Progression.* Keep `b≡b* mod L` with

    L=81·8·840·36·23·38083·677·97·9462239·∏_{r∈S} r.

This ensures integrality, the indicated congruences, and the same symbols on S. For prime values of all five forms, `(P/b)=−1` since `P≡−9 mod b`, and `(P/e)=−1` since `4P≡−37² mod e` (both b and e are 3 mod 4). Then `4ebt=PH+1` gives `(ebt/P)=+1`, hence `(P/t)=+1` by reciprocity. For Q, use `−(9+D)` at b and `−(37²+4D)=−677²` at e up to a square, with `9+D=3·38083`. Since `Pb≡−2 mod t`, at t the ratio of the two symbols is `(J/t)` in Jacobi notation with numerator `J=1+mb`, `m=D/2=57120`. Since `J≡1 mod 4` and `81m²t≡32+229m+18m²=64·97·9462239 mod J`, reciprocity fixes `(J/t)` along the progression at its starred value +1.

In particular the outside Q exit persists by the factor 23 in L. For `b=b*+Lz` the five polynomials `b,e,t,P,Q` are integral, irreducible and admissible: the last three discriminants before substitution, after multiplying the polynomials by 81, are respectively `50137,284394052,87932977732`, positive nonsquares. At primes dividing L the five values are constant nonzero modulo the prime (the factor 81 beyond the other factors covers denominators), by the starred values. Else the total degree eight bounds the roots, and such a prime exceeds eight. Bateman–Horn predicts `≫_S N/(log N)^5` simultaneous prime values for `N≤b≤2N` in this progression. In fact any lower bound `≥N^η` with fixed `η>0` along an unbounded sequence suffices. **Unconditionally** among simultaneous prime values at most `N^{o(1)}` parameters b in such a dyadic interval can disobey the two support verdicts, as follows. The inequalities for invisibility in §2 hold for large b by the displayed coefficients.

*Removing varying smooth cofactors.* Use `p=P−δ`, `δ=0,D`. The least denominator has size comparable to `b²`. A product entirely from S and t has no negative letter. With just one b or e and no t, write `x=sR`, `R=b` or e, with s supported on S. The number of s up to `O(N²)` and the total number of their ordered three-factor splittings are polylogarithmic in N by counting exponent choices. In (2) the right-hand test polynomial has **degree at most one** in b for fixed splitting: in I the negative letter must be in F, and in II it occurs exactly once in UV by the sign condition. Meanwhile `j=4sR−p` is quadratic with fixed nonzero leading coefficient.

Each splitting admits at most `N^{o(1)}` integer b. Indeed clear fixed denominators, obtaining an integral quadratic dividing a nonzero polynomial of degree ≤1, with coefficients polynomially bounded in N. For nonzero resultant the quadratic value divides that integer, so use the divisor bound. In the common-factor case the quotient of quadratic by linear is a nonconstant rational linear polynomial with a common denominator of polynomial size (polynomial long division); its value must be the reciprocal of an integer, so its cleared numerator divides that fixed denominator. The positive test value does not vanish. This whole exceptional set is negligible under the stated prime-value hypothesis.

*Two moving letters.* The remaining possibilities are `x=s b²,s e²,s eb` with bounded positive s. For each fixed splitting a nonidentical polynomial divisibility can hold only finitely often by polynomial division over the rationals: a nonzero proper part tends to zero, while the polynomial part has bounded denominator. Check the potential identities:

* `x=s R²`, `R=b,e`. In variable R the polynomial j is quadratic (leading coefficient respectively `4s−2368/81,4s−648/296`), with nonzero linear term. In II the only quadratic sum is `C R²+C'`, impossible. In I a negative F must contain exactly one R, giving a linear test or `C R³+1`, `C>0`. The latter's only real quadratic factor up to scaling is `R²−rR+r²` for `r=C^{−1/3}`. In variable b the constant and linear terms of j are both positive. In variable e the size interval forces `s=1` since `e/b→296/81`. Then the squared linear coefficient `(81/4−8·1333/296)²` is smaller than the product of leading and constant coefficients `(4−648/296)(1369/4+δ)`.
* `x=s eb` requires `s≥2`. For `s>2`, `j=4(s−2)eb+k+δ`. In II a quadratic sum is `C eb+C'`, not proportional to j. In I the negative F contains exactly one moving letter. Unless the test is linear, reduce the cubic modulo j to `1−C(k+δ)R/(s−2)` with `R=b` or e and `C>0`. This quadratic has negative leading coefficient and positive value at b=0 since `e(0)<0`; j has positive leading coefficient and positive value there. Thus it cannot be a multiple.
* `x=2eb`. Now use (1) modulo the linear `j=k+δ`, by evaluating at `b₀=−(9+δ)/74`, `e₀=−(1369+4δ)/81`, `p₀=8e₀b₀`. For δ=D the three rationals `2,b₀,e₀` are multiplicatively independent by valuations at 38083,677,2. At δ=0 there is a relation; use that only ratios `u/v=2^i b^h e^l` with exponents in `{−1,0,1}` occur. At δ=0 the 37-valuation of such a ratio is `−h+2l`; to equal −1 as a rational number would need `h=l=0` and gives positive sign. For the other test `u/v=−1/p₀` the 37-valuation must be −1. The options `(h,l)=(1,0),(−1,−1)` have respectively negative and positive sign, so only `(1,0)` remains. The exact ratio is then `b/2` since `4e₀b₀²=−1`. This gives the §1 triple uniquely. For δ=D the valuations force either the positive ratio 1 for the first target's magnitude, or `1/(8eb)` for the second magnitude (outside the exponent range), neither with negative sign.

This finishes the conditional count. No assertion about a triple whose least denominator has even **one** further prime is implicit.

## 4. Replay and screens

`ulimit -v 900000; timeout 60 uv run --offline --no-project python -B scripts/z108_standard.py`

Python integers, recursive Lucas primality with trial-division leaves, streaming smooth products, exact opposite-residue hash on px at the surviving labels, Fraction replay. Uses `scripts/z101_obstruction.py` for controls and fraction checking. Opus replayed this script and independently confirmed the §2 counts with `data/z108/xreview/REVIEW_STANDARD_OPUS_engine.{c,py}` (`e16867c08`): for each of the 9894 eligible x per input, **without** filtering by sign, test all `a|(px)²`, `a≤px`, for `j|px+a` and check ordering and fractions. `REVIEW_STANDARD_OPUS_checks.py` independently verified the five primes by deterministic Miller–Rabin, signs, inequalities and identities. The z101 controls were replayed, not independently reimplemented.

| screen (`data/z58/screens/`) | result |
|---|---|
| F1 odd squares | Missing negative alphabet; no such prime sign construction. |
| F2 numerator 8 | Neither of P's two displayed triples is all even: `Pebt` is odd in I, and `PuC` is odd in (★). No 8 conclusion. The reused controls verify numerator-four Type II hits on all 12 C-even zeros. |
| F3 composites | The prime type split is essential; no absence inference on the 285 composites or 4545. |
| F4 known zeros | Both hidden 200041 and the 3361 labels x=841,850 replay, full 3361 set compared to direct splitting. Type II hits on 14 star and 38 gstar controls via z101. |

B1–6: no fixed progression forces the prime values, no averaging infers a hit at a specified prime, and the transferred signs are only necessary. The moving tied modulus in (1) is tested exactly inside the alphabet. A standard disproof still needs an unrestricted reason that **every** candidate x at the selected prime can be put in a controlled family. In particular a fallback using only the actual support of the hostile triple and any chosen fixed positive letters is not such a reason.

## 5. Hu compression check (separate conditional observation)

Xiyu Hu, Hexagon `2612.02171v1`, Thm 2.2 (shared text `news/h2171.txt`; unverified preprint relying on the cited `[OAI26]` Thm A case of Vojta) would obstruct one attempt to turn subpower counts into a genuine absence. Try to pack solutions at power-many distinct primes p into signed rows summing to one with fixed length, all coordinates of height `O(log H)` and denominators supported on common S of weight `O(log H)`. Suppose the three terms are `a/x,a/y,a/z`, with **common fixed** nonzero rational multiplier a of height `O(log H)` and `p≤H`, and assume no vanishing subsum. Then simply compress them to `4a/p`, i.e. the reciprocal coordinate `p/(4a)`. Nondegeneracy persists; adjoining 2 and the primes of the numerator of a to S costs `O(log H)`. By that theorem there are only `H^{o(1)}` possible primes already for these *compressed* rows. In particular a construction of the auxiliary terms with nondegenerate compressed sum cannot exist on the desired scale even **without** asking for ES. This does not address nonlinear encodings or imply an absence at any prescribed p.

## 6. R2: erase **one unrestricted external prime**, with arbitrary powers elsewhere

Drop the polynomial family. A prime R not in the dictionary can occur to the first power in any of the three slots of (2). Its magnitude, residue, sign and corresponding gap are now unrestricted. The large-k Type I case with R on the **squared** slot is crucial: a small-denominator argument or a sieve on short arithmetic progressions would not cover it.

**Theorem.** Write `L=log X`, `λ=log L`, use natural logs, and count primes `X<p≤2X`. Only positive integral solutions of `4/p=1/x+1/y+1/z` with `x≤y≤z` are meant. In particular x is always the least denominator. All estimates are for the number of input primes having **any** of the indicated solutions.

1. Fix `0≤γ<2 log 2−1`. For any `1<β<2` with `I(β)>γ` put

       I(β)=1−β+β log β,     J(β)=2−β+β log(β/2),
       δ=min(I(β)−γ,J(β))>0.

   There are at most `X/L^{1+δ−o(1)}` primes with a solution at **any** `x=sR`, `s≤L^γ`, R a prime. In particular almost always `x/P⁺(x)>(log p)^γ` for every solution (increase γ slightly). For γ=0 the choice `β=1/log 2` gives `δ=1−(1+log log 2)/log 2=.08607…`, the Erdős–Ford multiplication-table exponent (compare K. Ford, *The distribution of integers with a divisor in a given interval*, Ann. of Math. 168 (2008), on `H(x,y,2y)`). This is a comparison, not an input.
2. For each fixed `B>0`, choose **one** set S of at most `λ^B` primes, arbitrarily, even varying with X. Outside `≪X/L^{1+.05/max(B,2)−o(1)}` primes, every solution has **at least two distinct primes outside S occurring to exponent exactly one in x**. In particular almost always the second largest such prime exceeds any fixed power of log log p (choose S to include the small primes). Equivalently this excludes in both types every x with arbitrary powers of S, arbitrary additional prime powers of exponent ≥2, and one free prime. The quantifiers do not allow choosing S separately after seeing each p.
3. **Composite version (one slot).** With `d_B=.05/max(B,2)`, choose `0<α<1` so `h(α)=α(1−log α)<d_B`. Except at `≪X/L^{1+d_B−h(α)−o(1)}` primes, for every solution **either** more than `αλ` distinct primes outside S occur to exponent exactly one in x **or** these primes occupy at least two different slots in **every** factor allocation `FUV` of (2) satisfying the appropriate divisibility. Thus one may even let the external factor be an arbitrary product of up to `αλ` such primes if it can be placed in one slot. The two-slot alternative, not splitting the factor into a longer list of fixed options, is essential in the argument.

**Inputs and comparison.** Elementary shell classification (`notes/z84/GEOM_LATTICE.md` Thm 1, applied without character assumptions), Mertens, Brun–Titchmarsh, Siegel–Walfisz (hence ineffective constants), `notes/z104/COMPLEMENT.md` §§14.1–14.2 (binary reduction, Selberg 3/16 and spherical kernel bound; extension justified in §9), `notes/z80/EXTREME.md` §1 (sparse-set transfer relative to ET). The latter and `notes/z80/ES_JUGULAR.md` §9 already force **one** much larger prime (also with exact valuation one) almost always. That leaves `x=sR` open. We need an imbalance in the number of small prime divisors as in z104 §§14–15, but for the entire least-denominator problem with one free prime, including linear rows, unbalanced quadratic rows and arbitrary smooth or powerful tails. Neither Hu nor Bateman–Horn is used in R2.

## 7. The per-s bound and its common weights

Fix `s≤L^A` for any fixed A>0. For a solution at `x=sR`, `R` prime, we have `R≫X/s`, `j=4sR−p>0`, `j≤2p`. In particular `R>s` for large X. For each of the `L^{o(1)}` assignments of s and R to `FUV` use the corresponding divisibility in (2), **not** its sign clause (unneeded at any p and not asserted here at `p≡3 mod 4`). We prove:

* A crude bound `X L^{−1+o(1)}/s` per assignment.
* A sharper bound `X L^{−1−I(β)+o(1)} + X L^{−1−J(β)+o(1)}/s` per assignment.

The `o(1)` is uniform for `s≤L^A`; all constants may depend on A,β. Summation gives part 1 (the second bound has a harmonic sum on the low side). We use the same letter D for a new determinant below, unrelated to the translation in §§1–3.

**Branches.** When j divides a positive constant depending on the assigned small factors only (R in V of I, or F of II), there are `L^{o(1)}` choices of j. For fixed j sieve `R,4sR−j` for primality in `R≪X/s`. This costs `≪(X/s)L^{−2+o(1)}`, sufficient for both bounds. Otherwise:

* Linear: `j | aR+c`. In I with `F=R f`, `(a,c)=(4fU²,1)`; in II move R to U by symmetry, `U=R u`, `(a,c)=(u,V)`. All constants are positive polylogarithmic. Write `h=(aR+c)/j`. Then

      aR=jh−c,    ap=j(4s h−a)−4s c,    N(p)=ap+4s c=j(4s h−a).             (3)

* Quadratic: in I with `U=R u`, `s=F u V`, we have `j|4Fu²R²+1`, hence

      j | N(p)=p²+D,             D=4F V²                               (4)

  since `p≡4sR mod j`. This implication only enlarges the problem.

**High side.** For (3) and (4) let Z count distinct prime factors of `N(p)` up to `Y=X^{1/λ²}`, omitting primes dividing `2sac` or `2sD`, respectively. The number of roots mod each remaining prime ℓ is `ρ(ℓ)=1` or `1+(−D/ℓ)` respectively, all units. We have

    Σ_{ℓ≤Y} ρ(ℓ)/ℓ = λ+o(λ).

Indeed the quadratic character is nonprincipal even for square D; its conductor is polylogarithmic, so use Siegel–Walfisz and partial summation above `exp((log X)^ε)`, Mertens below, then ε arbitrarily small. Excluding prime divisors of any nonzero integer of polynomial size in X costs `o(λ)` in reciprocal mass, by Mertens through `L²` and trivial counting above. By z104 §14.2's argument, `Z≥βλ` occurs for `≪X L^{−1−I(β)+o(1)}` primes. Indeed expand `Σ_{r≤⌊βλ⌋} binom(Z,r)(β−1)^r` (at least `β^{⌊βλ⌋}` on the event), use Brun–Titchmarsh at squarefree moduli ≤`Y^{βλ}=X^{o(1)}`, and bound the main product by `exp((β−1)λ+o(λ))`.

**Low side.** Count prime pairs with weight `t^Z` where `t=β/2` (or `t=1` for the crude bound). The goal is

    ≪ (X/s) L^{−2+t−(1−t)+o(1)} = (X/s) L^{−1−2(1−t)+o(1)}.             (5)

For `Z<βλ` divide by `t^{βλ}` to get the second term with exponent J. The crude version needs no high-side split.

Here are details on the sieving convention throughout. Test primality of p,R by giving weight zero on their forbidden residues at ℓ≤Y, and a distinct-prime factor test by weight t on the indicated roots, 1 otherwise. For an upper bound we can drop local factors; in particular one may throughout omit primes ≤20, so that a local product zero need never be divided out. For bounded local root counts or probabilities `≤C/ℓ`, truncate the product of `1−deletion probability` at even order `≥100(C+1)λ` (the first such order), using Bonferroni, including for weights in [0,1]. The tail of the main-term expansion is `≪exp(−10λ)` by the exponential series, since the total local mass is `≤(C+o(1))λ`. Every modulus and the number of terms are `X^{o(1)}`. Thus in an interval of polynomial length `≳X^c` with c fixed positive, one may multiply local means with an additive counting error `X^{o(1)}` plus the stated main-term truncation error; moduli already prescribed must be coprime to the tested primes and of size `X^{o(1)}`. For the shorter interval of length W below, use `Y_W=W^{1/λ²}`, with corresponding `W^{o(1)}` errors in counting a single progression. The latter follows since at most `W^{O(1/λ)}` squarefree products occur, each with at most `C^{ω}=W^{o(1)}` residues if the deletion sets have bounded size; if `Y_W<2` there are no terms beyond the constant. In orbit applications use the same expansion and sum the uniform orbit errors over all classes. This convention proves the fixed-j estimate too (two distinct roots away from primes of `2sj`).

## 8. The two linear factors may be at completely different scales

On (3), `jh ≍ aX/s`. Take the shorter variable w (j or h) in a dyadic interval `[W,2W)`; the longer variable lies in `[1,O(aX/(sW))]` of length `≫X^{.49}` for relevant W (enlarge the upper endpoint if needed). Require `jh≡c mod a`: with w fixed this is at most one progression of modulus `a/gcd(w,a)`. Omit primes of `2sac`.

For `W>L^{3A+20}` the short factor of N, meaning `w` for w=j or `4sw−a` for w=h, is nonzero. Sieve the longer variable for primality of p,R and impose weight t at roots of the **other** factor of N. Drop primes dividing the short factor, avoiding double charging. This leaves three distinct simple roots outside primes dividing a nonzero polynomial-sized integer. Explicitly:

* w=j: the long roots in h are `c/j`, `c/j+a/(4s)`, `a/(4s)`; exclude primes of j and `4sc−aj`. The latter integer is nonzero since `c≤s` and j large.
* w=h: the long roots in j are `c/h`, `4sc/(4sh−a)`, 0; exclude primes of `h(4sh−a)`.

Hence, with `F(w)` the short factor, the bound after the long sieve is

    ≪ X gcd(w,a)/(sW) · L^{−2−(1−t)+o(1)} · t^{ω₀(F(w))},

where `ω₀` on the short factor counts all primes through `Y_W` except those dividing `2sac` and primes ≤20 (extra exclusions for the long sieve do not apply here). The count is zero for insoluble congruences. For smaller W keep only the two primality tests on the long side; if `4sh=a` in the second case then p cannot be positive, and otherwise distinctness of the two prime roots still holds away from primes of the nonzero slopes and fixed constants. Summing the resulting bound uses `Σ_{w≤2L^{3A+20}} gcd(w,a)/w ≪ τ(a) log L=L^{o(1)}`. This contribution is `≪(X/s)L^{−2+o(1)}`.

For larger W, expand `gcd(w,a)=Σ_{d|w,d|a} φ(d)` and apply the short sieve on each progression `d|w` at the single root of F. The local mean product is `≪(log W)^{−(1−t)}L^{o(1)}` by Mertens, allowing `2 log λ` in the log of the product estimate for shortening the cutoff. The residue errors after weighting are ≤`a W^{o(1)}≪ W^{.8}` by the W threshold (`a≤4s²`); hence

    Σ_{W≤w<2W} gcd(w,a) t^{ω₀(F(w))} ≪ W (log W)^{−(1−t)} L^{o(1)}.

Summing over dyadic W costs `O(L^t)` after cancelling W. This proves (5) for both orientations of (3).

## 9. Squared large letter, including the moving tail

Fix `η=1/100`. First let `j≤X^{1−η}`. We must have `gcd(j,4s)=1` since `p=4sR−j` is prime and exceeds `4s`. Use each root `p mod j` of (4), together with `p≡−j mod 4s`. Give j the weight `t^{ω₀(j)}` up to Y (here only primes not dividing `2sD` are used). In each progression for p, sieve p,R and keep the norm weight at allowed primes not dividing j. The roots are distinct from those of p and R except at primes dividing `j²+D`, which can be dropped, at reciprocal cost `o(λ)`. Indeed in p-coordinates the prime roots are `0,−j` and the others satisfy `p²≡−D`. Thus the count is

    ≪ (X/s) L^{−2−(1−t)+o(1)} Σ_{j≤X^{1−η}, (j,4s)=1} ρ(j)t^{ω₀(j)}/j,

where `ρ(j)` counts roots modulo j. Here the progression modulus may be large: apply §7's sieve to the **index** of the progression, of length `≫X^{η/2}`; its slope is invertible at all retained primes. Since `gcd(j,4s)=1`, every prime of j is prime to `2D`, so at allowed prime powers `ρ(ℓ^r)=ρ(ℓ)≤2`. The sum restricted to those j is `≤L^{t+o(1)}` by the Euler product using §7 and Mertens above Y. This proves (5) in the small-j range.

**Large j.** Take `K≤j<2K` with `X^{1−η}≤K≤4X`. Consider

    H=[A' B'; B' C']=[j p; p (p²+D)/j],    det H=D,  H>0.

The primes to sieve on the orbit are `B'` and `(A'+B')/(4s)`, not the original z104 trace difference. Two changes to the orbit argument of `notes/z104/COMPLEMENT.md` §14.1 are needed.

1. For arbitrary `D=4F V²≤4s²`, the number of reduced integral positive forms needed to write `H=gᵀF₀g` with `g∈SL₂(ℤ)` is `≪√D L^{o(1)}`. Indeed a reduced first entry a is `O(√D)`, and its off-diagonal entry of magnitude `≤a/2` lies in a root of `−D mod a`. The elementary prime-power bound by extracting the common square is `≪2^{ω(a)}√gcd(a,D)` (absolute extra factor at 2). Sum using `√gcd(a,D)≤Σ_{d|a,d|D}√d` and the polylog size. No squarefreeness or primitivity required.
2. `tr H` need not be `O(X)`. Instead use `T=diag(√(X/K),√(K/X))` so `tr(Tᵀ H T)≪X`. In (14) of the cited note this replaces the right center i by Ti: for `R₀=D^{−1/4}F₀^{1/2}`, `‖R₀gT‖_F²=2 cosh dist(R₀^{-1}i,gTi)`. The majorant by a disk enlarged by two and smoothed on both sides still gives, in each residue class modulo M of SL₂,

       V_{F₀,K}/|SL₂(ℤ/M)| + O(X^{3/4+2η+o(1)}),     V_{F₀,K}≪X/√D.

   Indeed the overlap count at Ti is bounded by the number of level-one integral matrices moving Ti distance ≤4. Conjugation by T bounds their entries by `O(X^η)`, giving `O(X^{4η})` overlaps and `O(X^{2η})` in the L² norm. Translates by an integral representative have the same bound. At the other center it remains polylogarithmic. The principal congruence spectral norm on the nonconstant part by Selberg 3/16 and the radial disk integral is `≪(1+r)exp(3r/4)` for radius `r≤log X+O(1)`, as in §14.1. Thus this uniform positive majorant still has a power-saving error, including for `M=X^{o(1)}`.

At level `4s` require `A'+B'≡0` and `A'` a unit. The proportion in each orbit of a fixed `F₀` is at most `1/(4s)` **even for nonprimitive forms**: right multiplication of g by `[1 n; 0 1]` keeps A' and replaces B' by `B'+nA'`. Average over n modulo `4s`.

At each retained ℓ the determinant-D symmetric matrices form one SL₂ orbit, with `ℓ(ℓ+χ)` elements, `χ=(−D/ℓ)`, by the finite-field argument in z104 §14.2. The prime exclusions `B'=0, A'+B'=0` are disjoint, each of size `ℓ−1`. The norm test `B'²+D=0` has `(1+χ)(2ℓ−1)` elements and intersects their union in at most two. Thus the mean of the local weight is

    1−[2+2(1−t)(1+χ)]/ℓ+O(1/ℓ²).

Applying the CRT and the §7 truncation with the uniform majorant, summing over reduced forms, gives

    ≪ (X/s) L^{−2−2(1−t)+o(1)} + X^{3/4+2η+o(1)}

per K. Summation over `O(L)` bands proves (5). In particular there is **no** unsieved residual interval at `j≈p`. This finishes the per-s bounds.

## 10. From a free prime to the second valuation-one prime

Let `𝒟` be the positive integers in which every prime outside S has exponent zero or ≥2. If the second conclusion fails, `x=sR`, `s∈𝒟`, with R either prime or 1. Uniformly for each fixed `0<θ<1/max(B,2)`,

    Σ_{s∈𝒟} s^{−1+θ} ≤ O_θ(1) ∏_{ℓ∈S}(1−ℓ^{−1+θ})^{−1} = L^{o(1)}.

The squarefull Euler tail converges; the log of the displayed product is `O_θ(1+λ^{Bθ})=o(λ)` even replacing S by the first that many integers ≥2.

Take `γ=.05`, `β=3/2` in part 1, giving `δ>.05`. This excludes `s≤L^.05` at the asserted cost (R=1 there is too small). For `L^.05<s≤L^A`, R must still be prime. Sum the crude per-s bound with the harmonic tail from the display to obtain `≪X L^{−1−.05θ+o(1)}`. Finally take A sufficiently large depending on θ. The set of **integers** `x≤2X` with any divisor `s∈𝒟` exceeding `L^A` has size `≤2X L^{−Aθ+o(1)}`. By z80 `EXTREME` §1 the number of input primes with any such least denominator is `≪X L^{(C−Aθ)/2+o(1)}` for an absolute C. This uses a set of x fixed across the full dyadic interval, not a set chosen after seeing p. Letting θ approach the stated endpoint gives part 2 with the `o(1)` convention (each fixed smaller saving). These results are nonvacuous on the hard classes by the almost-all ES results, or the elementary `k=3` argument on `1 mod 840` in z80 §1.

**Composite strengthening (part 3).** Suppose all the primes occurring exactly once outside S divide a single slot of a successful (2). Take R to be their product, including 1 if empty, and `s=x/R∈𝒟`. The case `s>L^A` is already covered by the sparse-set bound with no condition on R. For `s≤L^A` repeat §§7–9 with R **a variable integer** occupying that slot of the allocation. There is no enumeration over the factors of R. In particular (3),(4) still follow; the variable need not be prime, coprime to s or squarefree in the upper count. The high side, counting p alone, is unchanged. For `ω(R)≤αλ`, replace the prime sieve on R by weight α at its zero residue mod each sieving prime (deduct this weight test only once per prime: the local factor is α there, 1 away, multiplied by the other tests). This modification includes the fixed-j branch. At actual inputs the product of the R weights is ≥`α^{αλ}`. In each long sieve and the orbit sieve the R root density was `1/ℓ+O(1/ℓ²)` away from the listed exclusions. It is disjoint from the other roots except for the `O(1/ℓ²)` overlap already accounted for on the orbit. Hence the cost relative to the old **upper bound** is `≤L^{α+o(1)}` in the local means, using the very same truncation, with the short-variable weights unchanged. Dividing by `α^{αλ}` loses in total only `L^{h(α)+o(1)}`. This proves part 3 by the identical summations in part 2. In particular it is placement in one slot, not the primality of a postulated witness, that makes the arithmetic sieves applicable.

## 11. Decision and screens for R2

This **does** erase the free-prime construction globally in x for most p. It does **not** eliminate the case of two unrelated prime factors to exponent one in different slots, and the density-one set still has ES. Part 1 says that even the unrestricted prime factor cannot be accompanied only by an arbitrary small cofactor. Once two free primes can be sent to different slots of (2), there need not be a single norm with coefficients bounded by a fixed power of log X. In particular (4) may acquire a square of the *other* moving prime in D. Neither the orbit uniformity nor the high-side union here permits that choice. Increasing the dictionary cannot solve this.

| screen | R2 result |
|---|---|
| F1 odd squares | Neither a positive assertion nor an extension of the prime type split to squares. |
| F2 numerator 8 | An exclusion, not existence. No use of numerator-blind signs as a sufficient condition. |
| F3 composites | The proof counts primes via their two exact types, not 4545 or the composite zeros. |
| F4 known zeros | No line assumed positive, no exceptions-free claim at any control. The script in §4 is not evidence for the asymptotic. |

B1–6: the upper counts can drop congruences but not infer a hit. They average over **p** for this exclusion only. No fixed-p deduction, constructive search or nonstandard model. R2 is analytic; no additional numerical dependencies or replay commands.
