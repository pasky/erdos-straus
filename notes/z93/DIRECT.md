## §0
Result: The first same-split even return can be 4 instead of 2 (infinitely often under Dickson), simultaneous supply of power marks can still miss the base, strict chords fail at two primes and common-level critical traces require e+f≥2d and fail at 3361. Label: PROVED (order and sign tests); CERTIFIED (first return 4 at 422041, 424 primes with return 2); CONDITIONAL on Dickson (infinitude)
Scope: Power-transfer tests, a two-donor construction and a separate trace test on restricted inputs, plus an unfinished first-failure argument, not ES or an implication from solubility of squares.
Review: cross-model (§10: `b4a407c9b:data/z93/xreview/REVIEW_DIRECT_R2B_OPUS.md`, accepted as scoped); cross-model (§§8–9: `a61988828:data/z93/xreview/REVIEW_DIRECT_R2_OPUS.md`, accepted with labels and wording fixed); cross-model (§§6–7: `a2de543bb:data/z93/xreview/REVIEW_DIRECT_R1C_OPUS.md`, accepted with label and parity clarification); cross-model (§§4–5: `fc73b5da8:data/z93/xreview/REVIEW_DIRECT_R1B_OPUS.md`, accepted with attribution and label fixes); cross-model (§§1–3 at 9ca5ec6a5, `0676c9ec5:data/z93/xreview/REVIEW_DIRECT_OPUS.md`, accepted with label and wording fixes applied)
R1b: PROVED (elementary base equivalence and large-prime lemma; rel. Bombieri–Vinogradov, ineffective threshold, linear sieve, Mertens for quantitative supply on every odd exponent progression); CERTIFIED (fixed-H examples; independent Opus replay).
R1c: PROVED (elementary reciprocal chord recovery and a family); CERTIFIED (finite §7 table, independent Opus replay). R2a: even allowing all donor types, strict chord supply fails at 5410441 and 1378441 (CERTIFIED, §8 independent Opus enumeration and projective collision test; positive stress panel EVIDENCE).
R2a pivot: PROVED (elementary critical-trace supply, separation and lifting); CERTIFIED (absence of common levels at 3361, second method in Opus review); EVIDENCE (other numerical checks).
R2b: PROVED (sample reconstruction elementary; applicability rel. ET; variation bound rel. Burgess r=2, fundamental lemma of the sieve and Mertens). The signs leave an open gap, not an induction proof.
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

Use the three-step sum of `notes/z92/ADVERSE.md` §§1,3 with the valuation-one lemma (`SIGNED_REFACTOR.md` §2); the twist here is to vary the exponent on one modulus. At any positive H coprime to p, write D for the divisors of H and mark a unit r mod 4H when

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

**Gap and screens.** The proof uses no mean over p, only auxiliary primes q and the explicitly stated mean over exponents. It pays the whole divisibility test at the indicated powers; odd j and (p/q)=−1 are indispensable (F1); 1+2q+p^j need not be 0 mod 16 (F2, e.g. p=17, q=3, j=1), and the claim is not for composites or restricted zeros (F3–4 as §3). It is no estimate on the polylog base count. On the enlarged progression j=1 mod lcm(M,all t_q) **none** of these firings remain. One cannot pass to the limit H→∞ in this argument: the witnesses can escape every fixed height, even though their log height is polynomial in log M. **Even mixing these large primes cannot help at p** (compare the true-conductor restrictions of `notes/z92/ADVERSE.md` §§6–7). More generally let K be any integer prime to p. Adjoining to K any primes >3pK, to any multiplicity, does not change whether p is marked. Divide the congruence by the enlarged height: three positive terms 1/n or p/n, n dividing that height, sum to a multiple of 4. All terms with n∤K together sum to less than 1/K; the others are in (1/K)ℤ, so the former are absent. Conversely marks persist by scaling. Taking K=2 (unmarked since p≡1 mod 8 and 2+2+2<8) proves that the very same H in the theorem leaves p unmarked. Thus there is no non-circular return here even with every mixed divisor. New supply would have to involve small primes of the actual base denominator, not just auxiliary congruences. No conclusion on ES at p.

## 6. R1c. Construct the exact denominator by intersecting reciprocal lines

Discard the powers. Use **two one-odd inputs** from a different numerator and try to construct a point with all its prime powers from those. No dependence on recurrence: at 3361 the maximum core of `notes/z92/ADVERSE.md` §9 has no crossing. In contrast the input pool here consists of triples for 2/p with one odd and two even denominators (as in `notes/z92/COVER.md` §9). No all-even triple is allowed as a donor. The operation here does not keep a fixed denominator or take a geometric mean at a slot.

Take the primitive projective reciprocal coordinates of an ordered triple x,y,z (lcm divided by each denominator). Remove a factor p from each coordinate containing it, writing the result R=(a,b,c), and record the coefficients U=(1,1,p) or (p,p,1) up to permutation. Exclude the all-p-divisible source. For each U use chords joining distinct donors P,Q in this projective plane. Write n for their primitive cross product. Require the three components of n and those of C=U×n all nonzero: no ratio of two denominators and no denominator is held fixed.

**Recovery.** On this chord test only a|C₁, b|C₂, c|C₃, positive, solving n·R=0. Require primitive pairwise coprime entries prime to p. A payment is exactly 4abc|U·R. Indeed the projective coordinates with p restored are UᵢRᵢ, and clearing by p abc·((U·R)/(4abc)) gives three integral denominators summing reciprocally to 4/p. Conversely every aligned prime solution on the chord passes these tests: divisibility by each entry follows from clearing and gcd, and R×C=−n(U·R) by the vector triple product. Equivalently modulo a, both equations n·R=0 and U·R=0 mod a annihilate (b,c), with b a unit, so a|C₁; likewise cyclically. This gives a finite divisor search on numbers determined by the two donors, not requiring a target to start. A zero nᵢ would mean the other two projective coordinates stay in a fixed ratio; a zero Cᵢ means Rᵢ/(U·R) stays fixed. These restrictions are to test genuine three-slot interpolation, not necessary for ES.

**Completeness of the donor and target tests.** For 2/p every denominator has p-valuation at most 1. Otherwise two are ≥p², and the third t>p/2 must give a residual ≤2/p². Hence t=(p+1)/2 since at (p+3)/2 the residual already exceeds that bound. At (p+1)/2 the residual is 2/(p(p+1)), strictly between 3/(2p²) and 2/p², impossible with two p²-multiples. For 4/p use §4. With L the lcm, any prime ℓ≠p dividing two of the three reciprocal labels L/xᵢ divides the third as well by summing to 2L/p or 4L/p, impossible. At least one denominator contains p, and after the exclusion there are exactly the two U patterns. The stripped primitive labels Rᵢ divide L/p, so abc|L/p. For 2/p, d=(U·R)/(2abc)=L/(p abc) is odd exactly on the one-odd inputs: the denominators are p abc d/(UᵢRᵢ) and exactly one of a,b,c is even. Conversely primitive data with that odd integral d produce donors by the same formulas. In both types c|a+b. Thus one can generate donors by choosing a,b freely and c dividing their sum, testing prime-to-p, coprimality and the **odd** quotient only. The all-even population is not needed for reconstruction.

**Analytic family from two universal donors.** U=(p,p,1), P=(1,1,2), Q=(1,2,1) have d=(p+1)/2,(3p+1)/4, both odd. They give −3a+b+c=0, C=(p−1,−p−3,4p). Take c=1 and b=3a−1. For a≥1 and p=1+4am with m positive and am even, 4ab divides p(a+b)+1 iff b|p−m iff m≡−3 mod b (use 3(4a−1)≡1 mod b). Thus m=(3a−1)t−3>0 works. The subfamily p=4s²−3 with s≡5 mod 6 takes a=(s+1)/3, b=s, t=3. This constructs a simultaneous payment on the chord at 3361 with R=(10,29,1); the factor 29 lies outside the 3361 recurrent conductor. No claim this elementary family is new as an ES family or extends to arbitrary p.

## 7. A square-mimic pressure test

`first` in `scripts/z93_direct_chords.py` constructs donors as above using min(a,b)≤40 and max(a,b,c)≤64 (5000 for 120121); take lines by increasing maximum donor coordinate. Enumerate divisors at the two smallest |Cᵢ|, solve the linear equation for the remaining coordinate, then check the full payment and unit fractions. The table shows the first successful line and the achieved triple of labels. CERTIFIED, exact integer and Fraction checks, independent Opus enumeration and incidence test (§0 review).

    p        U type     P             Q             R              min height   incidences
    3361        I     1,1,2         1,2,1         10,29,1                2           5
    876481      I     1,1,2         1,2,1         8,23,1                 2          16
    1724209     I     1,2,1         5,1,6         2,13,1                 6          23
    422041     II     1,34,1        9,50,1        69,170,1              50           8
    120121     II     6,589,17      14,4295,31    4,3875,1            4295           1

At 120121≡1 mod 120120, the two donor quotients are 17 and 1. The primitive normal is (−1053,1,337), C=(−119784,−126487750,1054); the payment quotient (U·R)/(4abc)=2 gives actual denominators 930937750,960968,31000. A search among just the smallest donors misses this line.

**Separate falsifier.** The last two columns test *all* donors and targets at those inputs. `pressure` enumerates 2/p by least denominator x∈(p/2,3p/2] and all divisors ≤px in `(ky−px)(kz−px)=(px)²`, k=2x−p. The C++ helper factors x by a largest-prime-factor sieve; possible repeated divisors at x=p are deduplicated. Take the all-even triples as targets after stripping, one per exchange of a,b, with a≤b; fix that orientation, allow both orientations of each one-odd donor of matching type. For each target R group the donors P by primitive normal of P×R up to sign, excluding the fixed-slot and fixed-ratio degeneracies. Incidences count unordered distinct donor pairs in each such group summed over targets; minimum height means the least maximum of the six donor coordinates. Thus the last input has a **unique** incidence in these conventions despite 58 ordinary triples. These selected successes give neither a prevalence estimate nor an implication from ES to chord existence.

Replay in repo root:

    ulimit -v 500000
    timeout 30 uv run --offline --no-project python -B scripts/z93_direct_chords.py
    mkdir -p data/z93/direct
    timeout 12 g++ -Wall -O3 scripts/z93_direct_donors.cpp -o data/z93/direct/donors
    timeout 30 uv run --offline --no-project python -B scripts/z93_direct_chords.py data/z93/direct/donors

**Gap (universal supply now refuted in §8).** The two smallest projections Cᵢ cannot in general force divisor choices reconstructing a positive R with the third coordinate and dyadic budget already paid. At a hypothetical failure every such line has only odd quotients among integral numerator-two points. The tie includes the exact linear relation among three divisor choices and 4abc|U·R, not just two independent projection conditions. No p-average, signed reflection, polylog search bound or assertion that small factors or a main term cover all classes. F1–4: strict ET orientation is still required (odd squares fail); 4abc instead of 8abc matters, e.g. the 3361 quotient 113 is odd. Neither composite nor restricted zeros are targets; 1724209 is a (★)-zero. No general result for ES.

## 8. R2a. Strict chords miss even without alignment

The §7 pressure test gives an aligned transverse chord at all 14 (★)-zero primes of `data/z58/screens/star_prime_zeros.txt` (one incidence each at 1726201 and 8813281). It also gives one or more at 7909441 and 8604961 (`Q3_PIVOT.md`) and 944329 and 1915201 (`notes/z84/SUMPROD_EXPAND.md` §5). But at the remaining large PC miss **5410441** it gives **none**, likewise at **1378441** found screening 1 mod 840 with 11,13,17 residues. This falsifies the hoped-for chord theorem, not ES.

**Even stronger check (same triple engine).** Include *every* one-odd 2/p source, even the all-p-divisible source, every permutation and all types, without requiring the same p pattern between the two sources or with the target. For every unordered all-even 2/p target (x,y,z), look for equal rational slopes among donors (a,b,c), in reciprocal coordinates. The slope used is

    (1/a−1/x)/(1/b−1/y) = (x−a)by / ((y−b)ax).

Remove equal-coordinate or equal-pair-ratio matches first (exactly the fixed-slot and fixed-ratio degeneracies in §6 when aligned). Distinct sources on a common line through this target are now exactly collisions of the signed reduced slopes; the third coordinate follows by the common sum. Permuting every slot simultaneously allows the sorted target convention. At 5410441 there are 2853 ordered sources and 104 targets, zero collisions, and at 1378441 respectively 1899,132,zero. The largest p for these and the panel is below 10⁷: x≤1.5·10⁷, N≤1.5·10¹⁴, N²+N fits signed 128 bits, and the engine checks the reconstructed identities with arbitrary-precision integers. Reuse the §7 compilation, then:

    ulimit -v 500000
    timeout 130 uv run --offline --no-project python -B scripts/z93_direct_chords.py data/z93/direct/donors stress

The two zero-collision results are CERTIFIED with the independent projective test in the §0 review. Only the strict test is refuted; no claim about lines retaining a slot or pair ratio. I retire the donor approach.

## 9. R2a pivot: repeated-root interpolation within one divisor budget

For p≡1 mod 4, at a static level h≡3 mod 4 put N=(ph+1)/4. Seek two divisors of N which are opposite mod h; cancelling their gcd gives two labels with product dividing N and sum divisible by h, hence splits h/N after removing 1/(pN). Try to produce these from two *different* critical values of the trace map T(a)=a+N/a, a|N. Two distinguished discriminant-zero targets (not all CRT roots in general) are T(a)≡σ mod h, σ=±1: exactly h|(2a−σ)² since 4N≡1 mod h. For squarefree h no lift is needed: h|(2a−σ)² implies h|2a−σ, so divisors with the two specified signs are opposite. This does not start with a 2/p source. A source at +1 is guaranteed for every p≡1 (8): let 2a be the full dyadic part of p−1 and h=2a−1; then 4a|ph+1. A −1 source exists at h=3, a=1. The question is whether one can coordinate these or other actual factorizations at the same h, including a common lift of the root signs when h is not squarefree.

**Actual supply and separation.** Write h=d u², d squarefree (so d≡3 mod 4). At any critical pair a,b=N/a of sign σ,

    2a=duv+σ,  2b=duw+σ,  e=(v+w)/u,   p=dvw+σ e.                (3)

Indeed du is the least root of a square multiple of h; use h|(2a−σ)² and similarly for b, and substitute in the product. The parameters d,u,v,w are positive and odd; e is a positive even integer. Conversely such data produce a genuine factorization, with a+b≡σ mod h. Both signs with a common h give a payment from these two pairs exactly when v+r or v+s is 0 mod u, writing r,s for the minus pair's parameters, v,w for the plus pair's. This follows by adding the two displayed expressions for 2a at opposite signs, and w≡−v, s≡−r mod u. If it holds for divisors a,a′ then A=a/g,B=a′/g for g=gcd(a,a′) give denominators pN, (N/A)·((A+B)/h), (N/B)·((A+B)/h).

The e=2 populations have an unconditional full supply: take **every** squarefree 3 mod 4 divisor d of p−2σ, split (p−2σ)/d=vw arbitrarily and set u=(v+w)/2. This is odd since vw≡1 mod 4. Such d exist since p−2σ≡3 mod 4. These two populated sets are automatically disjoint in h, even allowing **every** allocation of factors. More generally if e,f are the plus and minus parameters at a common h, then

    e+f=d(rs−vw) ≥ 2d.

In particular no pair produced by keeping both e and f below d can work. Reducing the square root to du but not preserving the quotient u is insufficient: at p=193, h=63, N=3040 the factorizations 32·95 and 10·304 have the two signs, but among **all** divisors there is no opposite pair. In contrast at p=433,h=63, N=6820, the signs from 11·620 and 682·10 pay despite 2·11≢1 mod 63: 11+682=11·63.

**Full test fails even before lifting.** At p=3361 there are 15 levels for each sign, with **no** common level (positive, no cutoff). The smaller a of a pair is ≤(3p+1)/4: a+b≥h−1 gives b≥(h−1)/2, whence a≤(ph+1)/(2(h−1)). Enumerate every divisor h≡3 mod 4 of (2a−σ)² and retain integral b≥a. `scripts/z93_direct_trace.py` prints both complete lists and checks the 193 exclusion by trial division. CERTIFIED at 3361 with the independent Opus method in §0; unlike §8 this does not depend on enumerating triples.

    ulimit -v 500000
    timeout 12 uv run --offline --no-project python -B scripts/z93_direct_trace.py

**Screens.** This attacks the actual Type I budget, not the graph or donor setting. A success has the usual strict orientation: abelian signs alone cannot supply opposite divisors at an odd square (for N=(m²h+1)/4 every divisor has Jacobi + modulo h by reciprocity; if 2|N then h≡7 mod 8). F2: the critical values use 4N≡1; 8N≡1 changes the discriminant. F3–4: no claim about composites, (★) or restricted coverage. No p-average or assumed coset coverage. The obstruction in (3) concerns this supply, not all integral solutions. The issue at 3361 is that the critical values are too restrictive, not that any sign or norm test on N obstructs ES.

## 10. R2b. First failure and signed interpolation

Assume p is the first failing integer. I tried using the whole lower interval as sampling data for the exact periodic ET counts, with free corrections at the squares. This does not start with a special-value solution. The issue is the cost of negative samples, even if positive samples could exploit induction on many more primes than the height cutoff actually guarantees.

**What the induction would supply.** By scaling, p must be prime. Work at large p≡1 (8). Take T=⌊√p/8⌋. Let F(n) count the periods m≤T at which n belongs to at least one of the following classes, counting each m at most once. Use the union of I1,II1 of `notes/z78/WILD_ES.md` §6 Lemma E: m=4ad, n≡−f for f|4a²d+1; or m=4ab, n≡−e for e|a+b. Use only unit classes. Each hit at p gives ES(p), and F vanishes on squares by the ET class obstruction there (even squares excluded by units). Unlike `AMPLIFY_EXCEPTION.md` Thm 2.2, the proposal is not to send an individual solution at q along one of its periods.

For **every** odd prime q≤T/4 induction gives F(q)≥1, relative to ET's prime parametrization. In Type I take the smaller q-free slot x=acd; the other is bcd and the q-slot is qabd, so 4/q≤2/x+1/q and 4ad≤4x≤8q/3. In II the sole q-free slot x=abd satisfies 4/q≤1/x+2/q so 4ab≤2q. The q-free condition gives the unit restriction in both. A smaller input with a longer-period certificate alone need not contribute. We do not infer F(n)≥1 at composites just because they admit scaled ES triples.

**Simultaneous quadrature (elementary).** Without querying the hit classes at p one can construct real weights w₁,…,w_{p−1}, of total absolute mass O(T), with

    F(p)=Σ_{1≤n<p} w_n F(n).

In fact this holds simultaneously for any sum of functions of periods ≤T. Take Ω the distinct frequencies r/m mod 1 at these periods, K=|Ω|≤T². They are separated by δ=1/T². For M=⌊p/3⌋ let μ be the distribution of 1+i+j with independent i,j uniform on {0,…,M−1}. In L²(μ) form the Gram matrix of e(nθ)=exp(2πinθ), θ∈Ω. Its diagonal is 1. Each off-diagonal entry for a difference α is at most 1/(4M²‖α‖²) by geometric summation. The off-diagonal row sum is bounded by 2ζ(2)/(4M²δ²)<1/2 by ordering the two half-circles. Evaluation at p on the span therefore has norm ≤√(2K), by Cauchy on the coefficient vector. Take its Riesz representative, multiply its conjugate by μ(n), and take real parts to get w; Cauchy gives the asserted absolute mass. This matches all frequencies at once, not just averages over periods.

**Size of the two signs (unconditional, rel. Burgess r=2, fundamental lemma and Mertens).** I also tried to save the negative side by imposing exactness only for unit nonsquare classes at each modulus m≤T, allowing arbitrary errors on square classes. Even for that weakened quadrature, let W₊,W₋ be the positive and absolute negative weight sums over *non-perfect-square integers* 1≤n<p. Then

    W₊ ≫ T/log p,       W₋ = (1+o(1)) W₊.

This statement still asks for all unit nonsquare classes at once, **not just** the actual ET classes. Fix s sufficiently large, D=p^(1/16), z=D^(1/s), and take **all** integers m in (T/2,T] free of prime divisors ≤z. Denote this set by B. Then |B| ≫_s T/log p, and for every nonsquare n∈[1,p] uniformly, the proportion of m∈B with Jacobi (n/m)=−1 is 1/2+O(η(s))+o_s(1) with η(s)→0 and absolute O constant.

To see this take the primitive quadratic character χ of the field ℚ(√n), of conductor ≤4p. For weights 1±χ(m), nonnegative including at ramified primes, the sums on d|m in the interval are

    T/(2d) + O_ε(1+(T/d)^(1/2) p^(3/16+ε)),     d≤D.

Use complete multiplicativity and the Burgess character sum bound with r=2 (primitive character, arbitrary modulus; complete periods may be discarded, the trivial bound suffices at short lengths). The errors sum to O_ε(p^(15/32+ε)). Apply the dimension-one fundamental lemma at level D with density 1/ℓ on all sieve primes ℓ, including 2, using Mertens. Each sifted sum equals (T/2)∏_{ℓ≤z}(1−1/ℓ) times 1+O(η(s))+o_s(1). Their average counts B. Outside O_s(T/z) exceptions with (m,n)>1 (at most 16s prime factors of n exceed z), χ(m)=(n/m)=±1. This proves the proportion.

Use first a fixed large s and the m∈B with (p/m)=−1. For each such m the positive nonsquare mass on n≡p mod m is at least 1 by exactness for this unit nonsquare class. Each n<p serves at most O_s(1) such m: the part of p−n composed of primes >z has at most 16s prime factors with multiplicity. This gives the lower bound. Now for any fixed sufficiently large s, average the exact evaluations of the indicators [(n/m)=−1] over B; these are unions of unit nonsquare classes and vanish on squares. Thus

    |W₊−W₋−1| ≤ (O(η(s))+o_s(1)) · (1+W₊+W₋).

Let p grow first, then s. This gives the balance. The same two bounds hold for the masses restricted to **odd nonsquares**, even if the quadrature only matches all unit nonsquare classes at periods divisible by 4, as appropriate to the two chosen charts. Indeed take B instead in (T/8,T/4], apply the first test at the single class p mod 4m, and average the second test [n odd, (n/m)=−1] using the classes mod 4m. The sieve calculations change only by constant factors. No estimate averaged over a free p is substituted for reconstruction at the given p.

**Where the attempt ends.** One sufficient inequality using just the induction lower bounds is

    Σ_{odd prime q≤T/4, w_q>0} w_q  >  Σ_{n<p, w_n<0} |w_n| F(n).

The right side involves actual counts only at earlier arguments. But even replacing it by a uniform allowance of **two** per odd nonsquare negative sample costs more than the entire positive odd nonsquare mass. The variation calculation does not exclude concentrating negative weights at actual low-count sites, using only the ET atoms in place of arbitrary nonsquare classes, or choosing a different nonperiodic statistic. I have no estimate controlling the needed weighted lower tail. Simply enlarging T to guarantee an input from every earlier prime leaves the separated-frequency range of this reconstruction, and near-flat prior counts are not given by leastness. So the argument does not force any individual I1/II1 residue at p. F1 uses exact zeros on squares; F2 uses 4ad,4ab not 8ad,8ab; F3–4 require neither a composite lower bound nor a hit in a fixed line. B1–6: p stays fixed and both the interpolation and its sign cost concern the full growing period range, not a local move, density-to-pointwise inference or proof of a class hit by reciprocity. I close without a bridge from minimality to ordinary ES.
