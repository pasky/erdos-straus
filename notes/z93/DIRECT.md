## §0
Result: The first same-split even return can be 4 instead of 2, infinitely often under Dickson. Label: PROVED (order test and example via finite checks); CONDITIONAL on Dickson (infinitude)
Scope: Transfer test, not ES or an implication from solubility of squares.
Review: none
Triage: METHOD-CX
STATUS delta: none

## 1. R1a. Try to make square solutions pay

Hold the prime p≡1 (8) fixed. `AMPLIFY_EXCEPTION.md` §3.2 and `PROPAGATION_CLOSURE.md` §3 study mixed solutions on the square, **not** strict ET witnesses. My attempt is to use infinitely many squares as one simultaneous source for a single base-level solution, without scaling the triple. Write X_t=(p^t+k)/4 with k positive, 3 mod 4 and prime to p. A mixed residual split for 4/p^t after 1/X_t is

    AB | X_t,   k | p^i A+B,    gcd(A,B)=1,   0≤i≤t.             (1)

Indeed put C=p^i A, D=B; CD|p^t X_t and k|C+D. The two remaining denominators are (p^t X_t/C)·((C+D)/k) and (p^t X_t/D)·((C+D)/k). Conversely reduce their ratio and use (k,p^t X_t)=1. Every divisor of X_t has Jacobi sign (−k/·)=(p/·)^t, including the dyadic supplement when needed (if X_t even then k≡7 mod 8); by reciprocity this is its symbol modulo k. For even t therefore (p/k)=−1 and i is odd, extending the square sign lemma of `PROPAGATION_CLOSURE`. So no transfer at the same reduced ratio to i=0 (Type II); the i=1 branch targets Type I directly.

**Order test.** A base-level i=1 triple in (1) persists at some even t with that very same k,A,B and i=1 iff ord_{4AB}(p) is odd. In fact 4AB|p+k gives 4AB|p^t+k iff t≡1 mod ord_{4AB}(p). Thus one return gives infinitely many. A primitive candidate for forcing is to exploit odd-order factors of X_1 to get pA+B divisible by k: then it solves infinitely many squares and p at once. There is *no* such inference merely from having solutions at infinitely many powers. E.g. if q≡3 mod 4 is prime and (p/q)=−1, then already k=q and i=(q−1)/2, A=B=1 works at every t≥i by Euler's criterion. Getting i=1 with the order and budget intact is essential.

## 2. First return and a deformation with exact control of the large factor

Call the first return the minimum even t≥2 over common data in (1) at 1 and t. The two ordinary anchors of one Type I solution cannot both recur at even powers. Write a=A, b=B, x=abd, c=(pa+b)/k. The other denominators are y=bcd and z=pacd. We have (b,c)=1 by reduction modulo any prime dividing b, and p∤abc. At y the pair is c,b. Taking symbols in k|pa+b gives χ_p(ab)=−χ_p(k)=−χ_p(abd) where χ_p is Legendre; thus χ_p(d)=−1. Also 4acd≡1 mod p by clearing denominators, so χ_p(ac)=−1 (the standard orientation sign of `notes/z84/EGYPT_DESCENT.md` Lemma 2). But odd order modulo 4ab forces χ_p(a)=+1 by reciprocity and χ_p(2)=1, and similarly for c at y.

**Example.** At P=422041=120·3517+1 (both P and 3517 prime), k=23, a=1,b=9 gives order 3 and x=105516. There is no order 1 solution. For the latter finite check the exact criterion is

    ab | (p−1)/4,  (a,b)=1,  k | pa+b,  k≡−1 mod 4ab.           (2)

Necessity and sufficiency follow immediately from (1) and the order test. The complementary factor h=(pa+b)/k is −a−b mod 4ab, so it suffices to check pairs with (4ab−1)(4ab−a−b)≤pa+b. `scripts/z93_direct_power.py` checks all 34 such pairs by trial division; it also checks the 59 unordered Type I solutions by enumerating x≤3p/4 with y≥x, then both anchors and orders (elementary totient reduction). The smaller ordinary denominator is ≤2p/3 since 1/z≤1/p. One engine, two checks by the author. All 424 primes 1 mod 8 in [17,15000) admit t=2 in this test (EVIDENCE, same engine).

**Proposition (Dickson).** Infinitely many primes in P's Mordell class have first return 4.

*Proof.* Seek p=120T+1 with T prime. First suppose T|ab in (2), hence ab=sT for s|30 at large T. Write

    k=4abD−1,  h=4abE−a−b,  D,E≥1.

Since kh=pa+b and each factor is ≫ab times its respective multiplier, D,E are absolutely bounded; if T|b this is impossible by size (a≤30). If a=uT with ub=s, compare as polynomials in T. The coefficient of T in kh is u−4sE−4sbD, strictly below u in pa+b. Hence there are only finitely many T from these finitely many equations.

It remains to suppress (2) for the finitely many coprime pairs ab|30. Take all linear forms T,p,pa+b for these pairs. Restrict T to 3517 modulo a fixed integer M containing 840 and 36·23. At every prime ℓ up to the number of forms, and every prime dividing any value Pa+b, include high enough powers in M to fix all valuations of the latter values at T=3517. These primes exclude 3517 and P: the number of forms is at most 29 and 3517>a+b, P>b. Take M supported just on these primes and the displayed initial factors. Divide each pa+b by Pa+b; on the progression the resulting linear forms are integral and equal 1 at its initial point. T,p remain units there at all primes dividing M. Elsewhere the union of roots cannot cover: each reduced form is primitive by its value 1, and T,p have no constant prime divisor there. Dickson therefore gives simultaneous primes (duplicates may be deleted).

Now k in (2) is either a divisor of Pa+b or such a divisor times the single new prime, which is 1 mod 4ab since 4ab|120. Either case would give (2) at P. Finally k=23, a=1,b=9 retains the return at 4 by the initial progression. ∎

## 3. Checks and gap

Replay: `(ulimit -v 500000; timeout 60 uv run --offline --no-project python -B scripts/z93_direct_power.py)`.

|Screen|Scope|
|---|---|
|F1 odd squares|Mixed p-adic splits on squares are allowed, not strict ET. At the prime input χ_p(d)=−1 is essential.|
|F2 numerator 8|All returns require the 4AB budget, not 8AB; at p=241 the order-one k=11, a=b=1 uses 4∥252 and cannot be used at 8. No 8-hit claimed at 131,241 or R₈ zeros.|
|F3 composite zeros|No assertion of transfer to the 285 composites.|
|F4 restricted zeros|Type I ordinary anchors, not (★) or 𝔊*; the 14 and 38 zeros do not obstruct these tests.|

B1–6: This is not a count or a congruence proof of ES. No large factors pooled, no signed reflection, no p-average used to infer a hit, no claim of a positive pigeonhole surplus. The moving tie remains k|pA+B, 4AB|p+k. The odd-order restriction leaves infinitely many possible powers but does not yet produce a single base payment. Next pressure test: deform a seed to suppress all returns through a prescribed even height, by factoring p^j−1 for the corresponding odd j; the nonlinear factors, their fixed divisors and admissibility all need control.
