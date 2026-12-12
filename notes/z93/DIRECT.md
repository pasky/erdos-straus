## §0
Result: The first same-split even return can be 4 instead of 2, infinitely often under Dickson. Label: PROVED (order and sign tests); CERTIFIED (first return 4 at 422041, 424 primes with return 2); CONDITIONAL on Dickson (infinitude)
Scope: Transfer test, not ES or an implication from solubility of squares.
Review: none for §§4–5; cross-model (§§1–3 at 9ca5ec6a5, `0676c9ec5:data/z93/xreview/REVIEW_DIRECT_OPUS.md`, accepted with label and wording fixes applied)
R1b: PROVED (rel. Bombieri–Vinogradov, linear sieve, Mertens) quantitative supply of powers on every exponent progression, not at exponent 1; EVIDENCE (finite tests).
Triage: METHOD-CX
STATUS delta: none

## 1. R1a. Try to make square solutions pay

Hold the prime p≡1 (8) fixed. `AMPLIFY_EXCEPTION.md` §3.2 and `PROPAGATION_CLOSURE.md` §3 study mixed solutions on the square, **not** strict ET witnesses. My attempt is to use infinitely many squares as one simultaneous source for a single base-level solution, without scaling the triple. Write X_t=(p^t+k)/4 with k positive, 3 mod 4 and prime to p. A mixed residual split for 4/p^t after 1/X_t is

    AB | X_t,   k | p^i A+B,    gcd(A,B)=1,   0≤i≤t.             (1)

Indeed put C=p^i A, D=B; CD|p^t X_t and k|C+D. The two remaining denominators are (p^t X_t/C)·((C+D)/k) and (p^t X_t/D)·((C+D)/k). Conversely reduce their ratio and use (k,p^t X_t)=1. Every divisor of X_t has Jacobi sign (−k/·)=(p/·)^t, including the dyadic supplement when needed (if X_t even then k≡7 mod 8); by reciprocity this is its symbol modulo k. For even t therefore (p/k)=−1 and i is odd, extending the square sign lemma of `PROPAGATION_CLOSURE`. So no transfer at the same reduced ratio to i=0 (Type II); the i=1 branch targets Type I directly.

**Order test.** A base-level i=1 triple in (1) persists at some even t with that very same k,A,B and i=1 iff ord_{4AB}(p) is odd. In fact 4AB|p+k gives 4AB|p^t+k iff t≡1 mod ord_{4AB}(p). Thus one return gives infinitely many. A primitive candidate for forcing is to exploit odd-order factors of X_1 to get pA+B divisible by k: then it solves infinitely many squares and p at once. There is *no* such inference merely from having solutions at infinitely many powers. E.g. if q≡3 mod 4 is prime and (p/q)=−1, then already k=q and i=(q−1)/2, A=B=1 works at every t≥i by Euler's criterion. Getting i=1 with the order and budget intact is essential.

## 2. First return and a deformation with exact control of the large factor

Call the first return the minimum even t≥2 over common data in (1) at 1 and t. The two ordinary anchors of one Type I solution cannot both recur at even powers. Write a=A, b=B, x=abd, c=(pa+b)/k. The other denominators are y=bcd and z=pacd. We have (b,c)=1 by reduction modulo any prime dividing b, and p∤abc. At y the pair is c,b. Taking symbols in k|pa+b using §1 at t=1 gives χ_p(ab)=−χ_p(k)=−χ_p(abd) where χ_p is Legendre; thus χ_p(d)=−1. Also 4acd≡1 mod p by clearing denominators, so χ_p(ac)=−1 (the standard orientation sign of `notes/z84/EGYPT_DESCENT.md` Lemma 2). But odd order modulo 4ab forces χ_p(a)=+1 by reciprocity and χ_p(2)=1, and similarly for c at y.

**Example.** At P=422041=120·3517+1 (both P and 3517 prime), k=23, a=1,b=9 gives order 3 and x=105516. There is no order 1 solution. For the latter finite check the exact criterion is

    ab | (p−1)/4,  (a,b)=1,  k | pa+b,  k≡−1 mod 4ab.           (2)

Necessity and sufficiency follow immediately from (1) and the order test. The complementary factor h=(pa+b)/k is −a−b mod 4ab, so it suffices to check pairs with (4ab−1)(4ab−a−b)≤pa+b. `scripts/z93_direct_power.py` checks all 34 such pairs by trial division; it also checks the 59 unordered Type I solutions by enumerating x≤3p/4 with y≥x, then both anchors and orders (elementary totient reduction). The smaller ordinary denominator is ≤2p/3 since 1/z≤1/p. All 424 primes 1 mod 8 in [17,15000) admit t=2 in this test. Independent Opus replay (§3 of the review): P including both anchors, and (2) for the 424 primes (not a second full enumeration of their Type I solutions).

**Proposition (Dickson).** Infinitely many primes in P's Mordell class have first return 4.

*Proof.* Seek p=120T+1 with T prime. First suppose T|ab in (2), hence ab=sT for s|30 at large T. Write

    k=4abD−1,  h=4abE−a−b,  D,E≥1.

Since 6s²DET²≤kh=pa+b≤122sT² for T>30, DE≤21; if T|b this is impossible by size (a≤30). If a=uT with ub=s, compare as polynomials in T. The coefficient of T in kh is u−4sE−4sbD, strictly below u in pa+b. Hence there are only finitely many T from these finitely many equations.

It remains to suppress (2) for the finitely many coprime pairs ab|30. Take all linear forms T,p,pa+b for these pairs. Restrict T to 3517 modulo a fixed integer M containing 840 and 36·23. Include in M all primes ℓ≤29 and all primes dividing any Pa+b; for every ℓ|M impose v_ℓ(M)>v_ℓ(120)+max_{a,b} v_ℓ(Pa+b). These primes exclude 3517 and P: the number of forms is at most 29 and 3517>a+b, P>b. Take M supported just on these primes and the displayed initial factors. Divide each pa+b by Pa+b; on the progression the resulting linear forms are integral and equal 1 at its initial point. T,p remain units there at all primes dividing M. At ℓ∤M the reduced forms in (T−3517)/M have constant term 1, hence are either constant 1 or have one root mod ℓ. T,p have invertible slopes there, so altogether at most 29 roots, fewer than ℓ. Dickson therefore gives simultaneous primes (duplicates may be deleted).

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

## 4. R1b. Power data *without* knowing a base solution

Change the object being returned. At any positive H coprime to p, write D for the divisors of H and mark a unit r mod 4H when

    0 ∈ D+D+rD   or   0 ∈ rD+rD+D          (mod 4H).

Any mark at p suffices outright: divide the positive sum by pH to get 4w/p as three unit fractions for an integer w≥1 and then scale all denominators by w. In particular we may use **all** windings w, not just w=1. The test allows both Types, and is invariant under r↦1/r. A mark at r=p^j alone pays only at exponent j. Can one fill the powers other than ±1 on the same modulus and force the last one? The initial attempt, taking exponents 3 and 5 generating 1 additively, fails already at H=44,p=17. Even *all* other odd powers can occur with a gap at ±1. With H=1456 and p=18553 the order mod 4H is 24, and precisely ±1 among the 12 odd classes are unmarked. Both finite tests enumerate the entire D³ at misses (`ulimit -v 500000; timeout 12 uv run --offline --no-project python -B scripts/z93_direct_winding.py`, one engine). These are not ES counterexamples: H is fixed.

For context the test over unrestricted H prime to p really targets ES: a solution has p-valuation at most one in each denominator. Indeed the smallest denominator x is at most 3p/4 and the residual (4x−p)/(px) has numerator prime to p. If either other denominator has valuation ≥2 then both must, at the same valuation, giving total ≤2/p² for those two reciprocals; this is impossible since (4x−p)/(px)≥3/(px)>2/p². At least one denominator contains p. Now take H to be the lcm after stripping p from each denominator and clear by pH. This necessity is only for the base prime. No assertion that arbitrary power-level solutions induce marks at the corresponding powers.

## 5. A quantitative supply without any base witness

**Theorem.** Fix p as above. For every sufficiently large even M (threshold depending on p), there is **one** H prime to p with log H ≪ (log M)^24 such that **in every odd exponent class a mod M** a relative density ≫_p 1/log log M of the j≥1 in that class have p^j marked at H. The marks can even be made at submoduli 2q with q≤(log M)^24 prime. In particular this works on the progression j=1 mod M without presupposing solubility at p. The supply below uses one explicit subfamily; those particular certificates do **not** work at j=1.

*Proof.* Put z=(log M)². Take primes q between z^9 and z^12 with q≡3 mod 4, (p/q)=−1, t_q=(q−1)/2 free of primes ≤z, (t_q,M)=1. Then

    Σ_q 1/t_q ≫_p 1/log z.

Here are details. Fix one class 3 mod 4 and a nonsquare mod p by CRT. On each dyad (X,2X] in range, sieve its primes for (q−1) free of odd prime factors ≤z; p itself is already avoided. The densities are 1/(ℓ−1) at odd ℓ≠p, dimension one by Mertens. Bombieri–Vinogradov gives sum of absolute remainders O_p(X/log^5 X) through level z³ (moduli 4pd with d squarefree and (d,2p)=1; z³≤X^{1/3}); use the prime-counting version. Thus the lower linear sieve at s=3 gives ≫_p X/(log X log z) primes. The condition at 2 follows from q≡3 mod 4. Remove multiples in q−1 of primes >z dividing M: at most O((log M)(1+X/z)), negligible. Sum the reciprocal lower bounds over ≫log z full dyads.

For any j multiple of t_q, j odd, Euler gives p^j≡−1 mod q. At H_q=2q take x=1,y=2q,w=1: x+y+p^j w is 0 mod q and 0 mod 8 since p≡1 mod 8. This marks at H_q, hence at H=lcm H_q by multiplying the three divisors by H/H_q. The stated height follows by the Chebyshev bound. The displayed certificate itself fails at j=1 since q>p+1.

On j=a mod M the periodic count Z of firing q (t_q|j) has mean Σ 1/t_q by coprimality. Its second moment is Σ_{t,u} 1/lcm(t,u) with t,u among the t_q. For each fixed t,

    Σ_u gcd(t,u)/u ≤ Σ_{d|t} Σ_{v≤z^12, v free of primes ≤z} 1/v ≪ 1.

Indeed separate d=gcd(t,u), write u=dv and enlarge; t has at most 12 prime factors counted with multiplicity, and the reciprocal sum is bounded by the Euler product on (z,z^12], bounded by Mertens. Thus E Z²≪E Z, proving the density by Cauchy. ∎

**Gap and screens.** The proof uses no mean over p, only auxiliary primes q and the explicitly stated mean over exponents. It pays the whole divisibility test at the indicated powers; odd j and (p/q)=−1 are indispensable (F1); 1+2q+p^j need not be 0 mod 16 (F2, e.g. p=17, q=3, j=1), and the claim is not for composites or restricted zeros (F3–4 as §3). It is no estimate on the polylog base count. On the enlarged progression j=1 mod lcm(M,all t_q) **none** of these firings remain. One cannot pass to the limit H→∞ in this argument: the witnesses can escape every fixed height, even though their log height is polynomial in log M. **Even mixing these large primes cannot help at p.** More generally let K be any integer prime to p. Adjoining to K any primes >3pK, to any multiplicity, does not change whether p is marked. Divide the congruence by the enlarged height: three positive terms 1/n or p/n, n dividing that height, sum to a multiple of 4. All terms with n∤K together sum to less than 1/K; the others are in (1/K)ℤ, so the former are absent. Conversely marks persist by scaling. Taking K=2 (unmarked since p≡1 mod 8 and 2+2+2<8) proves that the very same H in the theorem leaves p unmarked. Thus there is no non-circular return here even with every mixed divisor. New supply would have to involve small primes of the actual base denominator, not just auxiliary congruences. No conclusion on ES at p.
