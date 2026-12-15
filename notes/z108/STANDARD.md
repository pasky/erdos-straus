## §0
Result: A bounded translation can erase the unique, invisible Type I solution on a common prime support without changing any of its Legendre signs, leaving neither type anywhere on that support; two off-support Type II exits defeat the construction. Label: EVIDENCE (exact pair above 10¹⁹, one engine); CONDITIONAL (infinite paired version on Bateman–Horn for five explicit polynomials after progression; elementary reductions PROVED rel. z84/z89)
Scope: Arbitrary powers on the indicated support of the least denominator, no restriction on the other denominators. **Not** erasure over all integers, nor a counterexample to ES. §5 separately conditional on Hu Thm 2.2.
Review: none
Triage: NULL
STATUS delta: none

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

In II, `χ(UV)=−1` by reciprocity on divisors of x, where χ is the Legendre symbol mod p. Thus in either case x has a negative prime. We never infer (1) or (2) from that sign.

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

This ensures integrality, the indicated congruences, and the same symbols on S. For prime values of all five forms, `(P/b)=−1` and `(P/e)=−1` by `4k≡37² mod e` and `e≡3 mod 4`; `(P/t)=+1` by the z89 Type I sign law `χ(bt)=−1`. For Q, use `−(9+D)` at b and `−(37²+4D)=−677²` at e up to a square, with `9+D=3·38083`. Since `Pb≡−2 mod t`, at t the ratio of the two symbols is `(J/t)` in Jacobi notation with numerator `J=1+mb`, `m=D/2=57120`. Since `J≡1 mod 4` and `81m²t≡32+229m+18m²=64·97·9462239 mod J`, reciprocity fixes `(J/t)` along the progression at its starred value +1.

In particular the outside Q exit persists by the factor 23 in L. For `b=b*+Lz` the five polynomials `b,e,t,P,Q` are integral, irreducible and admissible: the last three discriminants before substitution, after multiplying the polynomials by 81, are respectively `50137,284394052,87932977732`, positive nonsquares. At primes dividing L the five values are constant nonzero modulo the prime (the factor 81 beyond the other factors covers denominators), by the starred values. Else the total degree eight bounds the roots, and such a prime exceeds eight. Bateman–Horn predicts `≫_S N/(log N)^5` simultaneous prime values for `N≤b≤2N` in this progression. In fact any lower bound `≥N^η` with fixed `η>0` along an unbounded sequence suffices. **Unconditionally** among simultaneous prime values at most `N^{o(1)}` parameters b in such a dyadic interval can disobey the two support verdicts, as follows. The inequalities for invisibility in §2 hold for large b by the displayed coefficients.

*Removing varying smooth cofactors.* Use `p=P−δ`, `δ=0,D`. The least denominator has size comparable to `b²`. A product entirely from S and t has no negative letter. With just one b or e and no t, write `x=sR`, `R=b` or e, with s supported on S. The number of s up to `O(N²)` and the total number of their ordered three-factor splittings are polylogarithmic in N by counting exponent choices. In (2) the right-hand test polynomial has **degree at most one** in b for fixed splitting: in I the negative letter must be in F, and in II it occurs at most once. Meanwhile `j=4sR−p` is quadratic with fixed nonzero leading coefficient.

Each splitting admits at most `N^{o(1)}` integer b. Indeed clear fixed denominators, obtaining an integral quadratic dividing a nonzero polynomial of degree ≤1, with coefficients polynomially bounded in N. For nonzero resultant the quadratic value divides that integer, so use the divisor bound. In the common-factor case the quotient of quadratic by linear is a nonconstant rational linear polynomial with a common denominator of polynomial size (polynomial long division); its value must be the reciprocal of an integer, so its cleared numerator divides that fixed denominator. The positive test value does not vanish. This whole exceptional set is negligible under the stated prime-value hypothesis.

*Two moving letters.* The remaining possibilities are `x=s b²,s e²,s eb` with bounded positive s. For each fixed splitting a nonidentical polynomial divisibility can hold only finitely often by polynomial division over the rationals: a nonzero proper part tends to zero, while the polynomial part has bounded denominator. Check the potential identities:

* `x=s R²`, `R=b,e`. In variable R the polynomial j is quadratic (leading coefficient respectively `4s−2368/81,4s−648/296`), with nonzero linear term. In II the only quadratic sum is `C R²+C'`, impossible. In I a negative F must contain exactly one R, giving a linear test or `C R³+1`, `C>0`. The latter's only real quadratic factor up to scaling is `R²−rR+r²` for `r=C^{−1/3}`. In variable b the constant and linear terms of j are both positive. In variable e the size interval forces `s=1` since `e/b→296/81`. Then the squared linear coefficient `(81/4−8·1333/296)²` is smaller than the product of leading and constant coefficients `(4−648/296)(1369/4+δ)`.
* `x=s eb` requires `s≥2`. For `s>2`, `j=4(s−2)eb+k+δ`. In II a quadratic sum is `C eb+C'`, not proportional to j. In I the negative F contains exactly one moving letter. Unless the test is linear, reduce the cubic modulo j to `1−C(k+δ)R/(s−2)` with `R=b` or e and `C>0`. This quadratic has negative leading coefficient and positive value at b=0 since `e(0)<0`; j has positive leading coefficient and positive value there. Thus it cannot be a multiple.
* `x=2eb`. Now use (1) modulo the linear `j=k+δ`, by evaluating at `b₀=−(9+δ)/74`, `e₀=−(1369+4δ)/81`, `p₀=8e₀b₀`. For δ=D the three rationals `2,b₀,e₀` are multiplicatively independent by valuations at 38083,677,2. At δ=0 there is a relation; use that only ratios `u/v=2^i b^h e^l` with exponents in `{−1,0,1}` occur. At δ=0 the 37-valuation of such a ratio is `−h+2l`; to equal −1 as a rational number would need `h=l=0` and gives positive sign. For the other test `u/v=−1/p₀` the 37-valuation must be −1. The options `(h,l)=(1,0),(−1,−1)` have respectively negative and positive sign, so only `(1,0)` remains. The exact ratio is then `b/2` since `4e₀b₀²=−1`. This gives the §1 triple uniquely. For δ=D the valuations force either the positive ratio 1 for the first target's magnitude, or `1/(8eb)` for the second magnitude (outside the exponent range), neither with negative sign.

This finishes the conditional count. No assertion about a triple whose least denominator has even **one** further prime is implicit.

## 4. Replay and screens

`ulimit -v 900000; timeout 60 uv run --offline --no-project python -B scripts/z108_standard.py`

Python integers, recursive Lucas primality with trial-division leaves, streaming smooth products, exact opposite-residue hash on px at the surviving labels, Fraction replay. One lane; uses `scripts/z101_obstruction.py` for controls and fraction checking. No independence claim.

| screen (`data/z58/screens/`) | result |
|---|---|
| F1 odd squares | Missing negative alphabet; no such prime sign construction. |
| F2 numerator 8 | Neither of P's two displayed triples is all even: `Pebt` is odd in I, and `PuC` is odd in (★). No 8 conclusion. The reused controls verify numerator-four Type II hits on all 12 C-even zeros. |
| F3 composites | The prime type split is essential; no absence inference on the 285 composites or 4545. |
| F4 known zeros | Both hidden 200041 and the 3361 labels x=841,850 replay, full 3361 set compared to direct splitting. Type II hits on 14 star and 38 gstar controls via z101. |

B1–6: no fixed progression forces the prime values, no averaging infers a hit at a specified prime, and the transferred signs are only necessary. The moving tied modulus in (1) is tested exactly inside the alphabet. A standard disproof still needs an unrestricted reason that **every** candidate x at the selected prime can be put in a controlled family. In particular a fallback using only the actual support of the hostile triple and any chosen fixed positive letters is not such a reason.

## 5. Hu compression check (separate conditional observation)

Xiyu Hu, Hexagon `2612.02171v1`, Thm 2.2 (shared text `news/h2171.txt`; under audit) would obstruct one attempt to turn subpower counts into a genuine absence. Try to pack solutions at power-many distinct primes p into signed rows summing to one with fixed length, all coordinates of height `O(log H)` and denominators supported on common S of weight `O(log H)`. Suppose the three terms are `a/x,a/y,a/z`, with **common fixed** nonzero rational multiplier a of height `O(log H)` and `p≤H`, and assume no vanishing subsum. Then simply compress them to `4a/p`, i.e. the reciprocal coordinate `p/(4a)`. Nondegeneracy persists; adjoining primes of the numerator of a to S costs `O(log H)`. By that theorem there are only `H^{o(1)}` possible primes already for these *compressed* rows. In particular a construction of the auxiliary terms with nondegenerate compressed sum cannot exist on the desired scale even **without** asking for ES. This does not address nonlinear encodings or imply an absence at any prescribed p.
