# TOWER — moving divisors in the all-squares test

## 0. Result

Result: At a hypothetical odd all-squares prime P, a degree-2-power family of binary forms has every positive divisor of its primitive values in just two dyadic classes; actual coprime values force the negative class, even at *all* ordinary precisions simultaneously in IE₁.
Label: PROVED rel. the inputs below; no existence assertion about the model.
Scope: Signed U-models, and explicitly stronger hypotheses in §3. No decision of nonresidue existence or ES in U, IE₁ or ℕ. No host model, factorization axiom or internal ray class field theory assumed.
Review: cross-model report `data/z111/xreview/REVIEW_TOWER.md` (coverage per report).
Triage: BARRIER-SCOPED (logic: moving-prime spectra).
STATUS delta: none.

| Screen (`FRONTIER.md` §4 and `data/z58/screens/`) | Application |
|---|---|
| F1 odd squares | P is a prime element, not merely positive with square residues. In particular P is nonsquare in the fraction field. |
| F2 numerator 8 | No decoder or hit claim at 131, 241, or any of the C-even zeros. |
| F3 composite zeros | A divisor of a form value can be composite. No passing from a composite denominator to a prime hypothesis. |
| F4 restricted zeros | No positivity assertion on the 14 star zeros, 38 restricted zeros or any other line. |

**Inputs.** Use the results at `0421c518d` of `notes/z110/ARTIN.md` §§1–2,4 (ordinary ray tests), `QUAD.md` §§3–4,10–11 and `FIBRES.md` §§1–2,6 (including the proof in §6 for a map to a composite quotient). These use e.g. z79 Bézout, z84 positive Gram LLL in fixed rank, z110 UNITS and BRAUER, and the classical inputs listed there, including ordinary ray class theory, Kummer theory, the Brauer comparison and local reciprocity. The theory U is as in `notes/z83/IE1_DECIDER.md` §10. In IE₁ only, use also bounded existential leastness and Wilmers' nonstandard PA initial segment as in `QUAD` §§8–9. No literature priority claim.

## 1. The rotating divisor test

Work in a signed U-model R at an odd positive prime P where every unit modulo P is a square. Thus P is infinite; write `K=Frac R`, `A=R[1/(2P)]`, and a subscript 2 for the map of R to ℤ₂ given by ordinary remainders. We use `i²=−1`, conjugation indicated by a bar, and `L(t)=t t̄`.

Choose

```
              α = a + ib ∈ R[i],      L(α)=P,      α₂=1.               (1)
```

Indeed `k=R/PR` contains i. Its absolute Galois group has no nontrivial finite 2-group quotient by Kummer theory. At the degree-one point of `ℚ(i)` use `ARTIN` §4 (or §1 and class number one) for a generator α of the ideal above P with norm P. In each ray group of modulus `2^j`, the class of this ideal as defined in `ARTIN` §1 is trivial: the group is a quotient of the finite 2-group of residue units, and the single Artin element of §2 acts trivially. Thus modulo each `2^j` the generator agrees with an ordinary Gaussian unit. One choice works at every precision by finiteness; divide it out. In particular a is odd and b even. Also `(α),(ᾱ)` are distinct maximal ideals over P by the split fibre, and `α/ᾱ` has a simple zero at the first one.

**Theorem.** For every ordinary `N=2^r`, `r≥1`, take *any* `t∈R[i]` with coprime coordinates, odd norm L prime to P. Write

```
             α t^N = d + is.
```

Then d is nonzero and odd, `(d,PL)=1`, P is square modulo d, and

```
             h>0,  h|d      ⇒      h ≡ +1 or −1   (mod 2N).           (2)
```

In particular every positive divisor h of `|a|` satisfies `h₂=±1` and `|a|` has no ordinary divisor greater than 1. This last assertion is about **one and the same** a.

*Proof.* `d²+s²=P L^N`; P is not a square in K by primality and normality. Oddness follows by reduction modulo 2. At any maximal containing d and either P or L, also s vanishes. In the Gaussian algebra over that residue field either t or α is invertible, respectively. In the first case α would vanish (impossible by its norm and primality), in the second `t^N=0` so t would vanish by étaleness in odd characteristic, contradicting primitivity. Bézout gives the asserted coprimality. `s/L^{N/2}` gives the root of P modulo d.

Put `u=α/ᾱ`, a unit of norm one over A. Consider the finite étale A-cover

```
                 z z̄ = 1,           z^N = −u                         (3)
```

in the norm-one torus of `A[i]/A` (z has two coordinates). Over `A[i]` it becomes the ordinary radical cover with one coordinate, the other being inverse. Its Galois closure is of 2-power degree by adjoining `2N`-th roots of unity and the radical; conjugation only adds inverse roots. It is connected, even generically after adjoining i, by Eisenstein at the simple zero of u. Here one can use the normal ring `R[i]` localized at `(α)` (`UNITS` §1): the constant term belongs to its principal maximal ideal but not its square, and any monic factorization has integral coefficients there.

For `h|d` as in (2), `A/hA=R/hR` and (3) has the point `z=t̄/t` there, since `α t^N=−ᾱ t̄^N` there. At 2, `u₂=1`. The geometric points over ℚ₂ are indexed by primitive `2N`-th roots ζ of unity (use the first coordinate in the split torus). The action of an element g of the absolute dyadic group on this index is

```
                ζ ↦ ζ^{χ(g) ε(g)},         ε(g)= +1 if χ(g)≡1 (4),
                                                  −1 otherwise,
```

where χ is the 2-adic cyclotomic character: acting on i also exchanges the two coordinates if i is negated. Thus every point stabilizer has χ-value `±1 mod 2N`.

Apply the norm calculation of `FIBRES` §6 to this cover and point modulo h. To recall why this works, the kernel of evaluation is an invertible ideal of determinant h over A. By 2-divisibility of Pic on the cover it is principal times an N-th power. Taking norms and adjusting an ideal generator over the punctured dyadic valuation ring before specializing as in `FIBRES` §5 gives h, up to an A-unit and an N-th power, as a product of dyadic field norms. The A-unit specializes to a signed power of 2 (`P₂=1`); the odd part of the N-th power is 1 modulo `2N`. The odd parts of the norms lie in the χ-images of the point stabilizers by ordinary local reciprocity. This proves (2), including when h is not prime. No assertion that P is a power modulo every prime or that the residue fields of the divisors have two squareclasses is used. Take `t=1` at every r for the last assertion; the sign is determined already modulo 4. ∎

Unlike using just the ordinary primes where the binary form has roots, (2) also restricts its actual moving divisors. We next force values on the negative side of (2) rather than assume that this side must occur.

## 2. Producing the negative side

**Finite-parameter conclusion in U.** Given any ordinary positive H and N as in §1, there are H pairwise coprime positive D of sizes `≍√P` (ordinary constants depending on H,N) with

* `D≡−1 mod 2N`, and every positive divisor `≡±1 mod 2N`;
* `P` square modulo D and `(D,H!)=1`.

We give the construction also in a version usable in a PA cut. Use a list of H distinct positive integers `e_j` all divisible by N, with

```
         |e_j−e_k| divides e_j     (j≠k),          e_j/I near 1.       (4)
```

To get such a list start with `{1}`, append 0 to a current set, and translate by a positive common multiple of its nonzero members and all nonzero differences. Indeed every old difference divides the corresponding old members and every new difference from 0 does too. Translation preserves all these divisibilities. At the end multiply by N and translate by I, a sufficiently large multiple of all differences and N. We can make I arbitrarily large with the untranslated list fixed.

Let `L₀=(2H)!`, `T=B+iL₀` with `B≡1 mod L₀`, B positive and `I L₀/B` near `157/100`. Thus T is primitive, of odd norm. For I large, uniformly in the list, the directions of `T^{e_j}` are within `1/100` of i on the unit circle, since `e_j arctan(L₀/B)` tends to `157/100`. Consequently there is **one** `f∈{1,2,3,4}` such that

```
     D_j=−Re(α T^{f e_j}) ≥ √P · |T|^{f e_j}/2 .                     (5)
```

Indeed, among the four exact directions `i^f` one has real projection against α at most `−√(P/2)`, and the error on raising to f is at most `4/100`. These comparisons may be made over the chosen real closure; the circle estimates here concern ordinary constants. By (1) and `T^N≡1 mod 2N` when `T≡1 mod 2` (successive squaring), `D_j≡−1 mod 2N`. Use §1 with `t=T^{f e_j/N}`, primitive as its norm is odd and no reduction of T at a prime can be nilpotent in the odd Gaussian algebra. Modulo `H!`, `D_j≡−a`; use §1 again.

For the coprimality, the determinants of the two linear forms in `a,b` are up to sign

```
        L(T)^{f min(e_j,e_k)} Im(T^{f |e_j−e_k|}).                    (6)
```

These are nonzero: `T/T̄` is not a Gaussian root of unity since `B>L₀>0`. A common divisor divides this determinant by `(a,b)=1`. At a common prime q, odd and prime to `P L(T)` by §1, we have in the Gaussian algebra over `R/qR`

```
          u · (T/T̄)^{f e_j} = u · (T/T̄)^{f e_k} = −1.
```

Division and (4) give `u=−1`, so `q|a`. Here a common divisor >1 really would give a prime q: the determinant is ordinary. But no ordinary prime divides a. This proves the finite conclusion without a primality search on the D themselves.

## 3. Exact moving spectra in IE₁

**Theorem.** Under the same hypothesis on P, now in IE₁, there is an infinite H and an H-indexed family of pairwise coprime positive D as in §2, avoiding all primes `≤H`, such that simultaneously

```
     D₂=−1,           h>0, h|D  ⇒  h₂=±1,            P square mod D,
     P < D^{2+ε},     D < P^{1/2+ε}     (each ordinary rational ε>0).
```

In particular, for each index there is a prime divisor q of D with `q₂=−1`, `q>H`, `q<P`, and P square modulo q. The indices use different primes. No coding of a list of the primes in the model is asserted.

*Proof.* Use a nonstandard PA initial segment C as in `QUAD` §9; `P>C`, since a prime of C already has a nonsquare there and every full-model root could be reduced into C. By §1, a is a unit up to sign or has no ordinary nonunit divisor. In the latter case if `|a|>1` take its least divisor greater than 1 by bounded existential leastness. If this divisor belongs to C it is infinite.

Perform the coefficient construction of §2 in C with infinite H, `N=2^H`. In (4) choose I for example a common multiple as there times H times one plus the largest untranslated member, so all `e_j/I` are infinitesimally close to 1. Choose B by rounding in the indicated progression so `I L₀/B` is infinitesimally close to `157/100`. All integer constructions, powers and tables including (6) for `1≤f≤4` are PA-total, using just bounded tables, products and recursion (one may use products as common multiples). Choose H sufficiently small that **all these coefficient data in absolute value**, including the determinants, are below the least divisor just described when that divisor is in C. Indeed take a PA-computable nondecreasing bound in H, increasing it to be at least H. It is ordinary at each ordinary input; by PA leastness the last input with bound below that infinite divisor is infinite. If there is no such divisor in C no extra restriction is needed.

For clarity the directional estimate does not need any analytic theorem over R. In C put `w=L₀/B` and `n=e_j`; uniformly `nw` has ordinary part `157/100`. Then `(1+iw)^n` has ordinary real and imaginary parts those of `exp(157i/100)`: each fixed term of the binomial expansion has the asserted ordinary part, and the tail from any ordinary `k≥4` is bounded by `2·2^k/k!` since the consecutive absolute term ratios there are at most `2/(k+1)`. These finite identities and geometric bounds hold by PA induction. Thus normalized directions have the same limits and (5) follows for one f. Nonvanishing in (6) also holds in C: a primitive Gaussian integer of odd norm has primitive powers by reduction modulo primes, so a real power would be `±1`, impossible by the norm. Likewise the primitive powers used below are primitive in R by Bézout in C.

Take `D_j` as in (5), using the two coordinates of each computed Gaussian coefficient in C and ordinary linear arithmetic with a,b in R. For **each fixed ordinary** `N′=2^r`, we can use §1 with `t=T^{f e_j/N′}` computed in C; its norm is prime to P by `P>C`. The same congruence as in §2 and (2) give all the dyadic assertions. Avoidance through H follows from `T≡1 mod H!` and the bound on divisors of a. A hypothetical common nonunit divisor divides (6), so belongs to C. Its prime divisor in C stays prime by initiality. The quotient and exponent relations in the coprimality proof of §2 are now computed **in C** modulo this prime (the Gaussian powers are in C; u occurs only in the first two equalities before cancellation). Thus this prime divides a but lies below every nonunit divisor of a, a contradiction. This explains the need for (4), not just pairwise distinct angles. The size bounds follow from (5), `D_j≤√P·|T|^{f e_j}` and the fact that every fixed positive integral power of each coefficient norm still belongs to C.

Finally minimize a positive divisor `3 mod 4` of each D, starting with D. This uses only bounded existential leastness. It is prime, since in any nontrivial binary factorization one of the smaller factors would be `3 mod 4`. Hence its 2-adic value is exactly `−1` by the divisor test. ∎

**Boundary and replay.** No computation is used. Check the twist by the action on i in (3), the coprimality hypotheses of the composite-quotient norm argument, the divisibility after translating the list, and which of the powers and divisors belong to C. The finite construction asserts no prime divisor in U. The last theorem uses an actual initial segment in IE₁, not in arbitrary U. These spectra coexist formally with the shadow `P₂=1`; neither a negative 2-adic prime value nor a square root of P there is a contradiction. A further step would need to conflict with the *varying* supported divisors, or to construct the model realizing them.
