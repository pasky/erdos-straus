## §0
Result: On a pair of integral factorials a common negative top carry pays Type I, and a nearby downward valuation step with negative complement pays Type II; all rescalings by factors of (p−1)/4 collapse to one gcd at each eligible pair of edges. Label: PROVED (elementary implications); EVIDENCE (finite tests, one engine)
R1b: A dyadically scaled tower at one window has a sharp fall threshold G, achievable at G∼(k−1)/(2(z+2)) with 2^z∥(k+1)/4 and z unbounded. Label: PROVED (threshold elementary; family rel. Dirichlet; supply limitation rel. Brun–Titchmarsh and PNT in fixed progressions). Mixed off-strip identity at 302445361: CERTIFIED (Python, independent Opus replay). Adverse scan: EVIDENCE (one C++ engine; independent small-range predicate check).
Final: At one window the joint fall and mixed masks can cover all phases while neither alone does; the fall-size bound under mixed failure is asymptotically attained even under joint failure for selected towers at Dirichlet-realized primes (residual cofactor uncontrolled). Label: PROVED (elementary sets, planted families rel. Dirichlet).
Scope: Sufficient conditions on integer factorials of a prescribed prime p ≡ 1 mod 24; G and the joined masks concern only specified towers at that window, not all funded tests or ES. No universal carry supply.
Review: cross-model Opus at 20507b466 (`4951facf7:data/z106/xreview/REVIEW_BINOMIAL_OPUS.md`, R1 hypothesis clarified below, including converse strip check); accepted through ef7af23f3 (`24c4e52cf:data/z106/xreview/REVIEW_BINOMIAL_R1B_OPUS.md`) and 0725f8eac (`5e51d0009:data/z106/xreview/REVIEW_BINOMIAL_FINAL_OPUS.md`).
Triage: NULL
STATUS delta: none

## 1. Two integral factorials

Fix a prime p ≡ 1 mod 24 (includes all six Mordell classes), P=(p−1)/4. Take 1≤m,n<p and form

    X_m = binom(P+m,m),       Y_n = ∏_{b=1}^n (pb−P)/b.

The numerator progressions are precisely the two windows A_a=P+a=(p+k)/4, B_b=pb−P=(pj+1)/4, k=4a−1, j=4b−1. For each prime power L=ℓ^h with ℓ≠p let i_L,t_L be the unique representatives in [1,L] of −P and P/p modulo L. The contribution at level L to the valuations of X_m and Y_n respectively is

    [i_L ≤ m mod L],          [t_L ≤ n mod L].                     (1)

Indeed full blocks cancel against the denominator and only the trailing block can pay. At p neither denominator has p; this also proves integrality. These are simultaneous constraints on two tables of *integers*, not independent prime models. In particular do not infer a common carry at level h just from a common total valuation h, which might be earned at other levels.

**Top strip.** If L>mn has both carries in (1), and χ_p(L)=−1 (Legendre), then ES(p). More generally take a≤m and b≤n, and a negative integer in the character sense, i.e. d>0 with χ_p(d)=−1. It suffices that

    d | gcd(A_a,B_b),         d > ab.                              (2)

For L>mn the carry version implies (2) at a=i_L,b=t_L,d=L. Conversely a composite (2) need not be a single carry, or even divide the common factorial gcd. The exact simultaneous endpoint contributions credited from d at lengths a,b are the levels ℓ^h|d with ℓ^h∤P: since ℓ^h divides both endpoints the only way either terminal remainder is zero is ℓ^h|P. Thus d/gcd(d,P) divides both factorials; **if (d,P)=1 each occurrence in d is actually credited on both sides**. This only uses endpoint levels and makes no claim to account for other contributions.

**Proof of payment.** Put K=(kj−1)/4=4ab−a−b=jA_a−B_b. Thus K=cd with 1≤c<4. Reciprocity gives χ_p(d)=(d/k): for each odd ℓ|d use p≡−k mod ℓ and k≡3 mod 4; for ℓ=2, k≡7 mod 8 and p≡1 mod 8. Also (K/k)=−1, so (c/k)=+1. If c=2 this forces k≡7 mod 8, hence 2|A_a. If c=3 it forces k≡−1 mod 3, hence 3|A_a. Therefore c|A_a in all three cases. This uses the whole small multiplier, not a general inference from a sign to a class. We get

    K | A_a²,   K | B_b²,   K ≡ −B_b mod j.

No coprimality of c and d was assumed: each divides A_a, hence their product divides its square. Since (B_b,j)=1, the three denominators

    (B_b+K)/j,    (B_b+B_b²/K)/j,    p B_b                        (3)

are positive integers. The first two reciprocals sum to j/B_b, giving exactly 4/p. This cross-window use is not multiplying an A-only factor by a B-only factor (`notes/z100/UNFOLD.md` §§2,7). It is joint divisibility of a specific determinant.

**Finite range for the adverse test.** In (2), j≥3 and if c=3 then j≡11 mod 12 since k≡11 mod 12 and kj=12d+1. From kj=4cd+1≤c(p+k)+1 we have k≤(cp+1)/(j−c)<p (for c=2 use j≡7 mod 8 by kj≡1 mod 8 and k≡7 mod 8). Also j≤c+(cp+1)/k<p since k≥3 and for c=3, k≥7. Thus enumerating k<p, d|A_a and the three c, reconstructing j and checking d>ab is exhaustive. For general a,b the condition K|A_a², without the strip, still pays by (3); our issue is *forcing* a covered entry, not checking one.

## 2. Use the falling steps of the same integer

Keep A=A_a, 1≤a≤P, k=4a−1. Use **all** divisors w of P. Put R=P/w and replace X,Y by

    X_i(w)=binom(R+i,i),     Y_t(w)=∏_{s=1}^t (ps−R)/s.

These are again integers through index p−1, by (1). For ℓ∤pR and L=ℓ^e write Δ for the difference from the preceding index. Use actual valuations, including multiplicity:

    Δv_ℓ(X_i(w)) ≥ e    iff L | R+i,
    Δv_ℓ(Y_t(w)) ≥ e    iff L | pt−R,
    Δv_ℓ(Y_t(w)) ≤ −e   iff L | t.                               (4)

These are exact because the respective numerator and denominator of the last ratio cannot both contain ℓ. Thus not only a common *rise*, but a rise and a *fall*, give information on ordinary ES at this p. Set a=wi, b=wt and d=wL. A rise of X at i gives d|A. For each such rise consider these necessary conditions if neither (3) nor (6) pays at any of the indicated cells (in particular if ES(p) fails):

* (+) If χ_p(L)=−1 then **no rise** of the indicated size in Y at 1≤t<L/(wi).
* (−) If χ_p(A/d)=−1 then **no fall** of the indicated size in Y at

      A/(kw) < t ≤ A/(kw) + 3L/k.                               (5)

Only positive indices <p are used. In (+), w|P implies χ_p(w)=1 by reciprocity and the supplement, so violation is (2) with d=wL>ab. The relevant t satisfies t<L, hence Y is tested at its *first* L-multiple in the numerator progression. In particular with w=1 and negative L the positive edge cannot use a later occurrence in either progression.

**Proof for (−).** More generally let d|A, d|b, χ_p(A/d)=−1 and

    H=kb−A=(k(4b−1)−p)/4=hd,   1≤h≤3.

This applies to a violation of (5). Now A/d≡−h mod k and (A,k)=1 because k<p. As in §1, (h/k)=+1 by reciprocity, hence h|A even if (h,d)>1. Therefore H|A², H≡−A mod k. Use denominators

    A,    p(A+H)/k,    p(A+A²/H)/k.                             (6)

The last two reciprocals sum to k/(pA), so this is a literal Type II solution. No exponent in A² is overspent; for example one does **not** need hd|A. This fall search is finite: k≤A/d+3≤A+3, hence 3k≤p+12 and b≤4A/k<p. The same proof would handle a candidate with k≥p except that the bound excludes it before reciprocity.

**What scaling does.** For either test take a common endpoint factor d (of A,B_b or of A,b respectively). The only decomposition d=wL with w|P and (L,P/w)=1 is w=gcd(d,P). This w divides a,b. Thus every such d with d/gcd(d,P) a nontrivial prime power is covered by (4), including the cases where small prime levels were lost to factorial cancellation at w=1. The factor w comes from actual common endpoints, not from either factorial twice. No scaling creates a factor not in those endpoints. For a raw prime power (w=1) in (+), even c=2,3 gives K|A since c|P and (d,P)=1; the rescaled rule does not require this stronger divisibility.

**One coupled restriction.** The strips are on the *same* jumps, not two samples. At an X-rise with χ_p(L)=−1 let t₊ be the first Y-rise at level e, and let t₋ be its first level-e fall strictly above A/(kw). Here one can continue the progressions formally to define the indices; t₊≤L, t₋ is a multiple of L. With b₊=wt₊, b₋=wt₋, form

    c = (kb₊−a)/d,     h = (kb₋−A)/d.

These are integers, both in [1,k−1]: the first from jA−B_b, b₊≤d, k>a and −4cd≡1 mod k; the second from rounding to the next multiple of d, with (A,k)=1. In particular

    h ≡ pc mod k.                                                 (7)

If neither (3) nor (6) pays at these cells (in particular if ES(p) fails), **c≥4** by the §1 payment proof. If χ_p(A)=+1 then **h≥4** too. In fact the two inequalities under these sign conditions also follow from emptiness of the respective strips: for (+) one must check the converse *with the negative sign*. If c≤3 then d/(ab₊)=(4−1/a−1/b₊)/c. For c=1 this is ≥2. For c=2 the sign forces k,j≡7 mod 8 so a,b₊≥2, giving ≥3/2. For c=3 similarly k,j≡11 mod 12 give a,b₊≥3, hence ≥10/9. Thus d>ab₊, exactly the (+) inequality. For (−), h≤3 gives (5) directly and the finite bound places the index in range. In (7) the common multiplier p cannot be adjusted from cell to cell. These restrictions do not bound how close a different jump comes to its own threshold. For the falling branch the test also uses *positive* L when χ_p(A)=−1. Merely computing total valuations on whole prefixes loses (4).

**Collapse across all scales (elementary).** Despite the family of factorials the physical endpoints of a scaled success are forced *before* selecting w. More precisely, for a given prime power L coprime to p:

* For (+) with χ_p(L)=−1 use only a=i_L, b=t_L from the unscaled (1). Set W=gcd(P,a,b). There is a (+) violation for some w if and only if a≤P and **ab<WL**. Indeed a,b≥w, so ab<wL forces both a,b<L. They are the unique positive representatives modulo L, since L divides A,B_b. Conversely L is coprime to P by the sign, hence W and L together divide both endpoints and one can take w=W. If a≤P then L≤A<p, so these indices are in range.
* For (−), fix also a≤P with L|A and take only **b=L(1+⌊A/(kL)⌋)**. Set W=gcd(P,a,b). A (−) violation exists for some w at a,L iff (L,P/W)=1, WL|A, WL|b, χ_p(A/(WL))=−1 and kb−A≤3WL (test divisibilities first). In fact 3w≤k since w|a, so the interval for b in (5) has length at most L: only this multiple of L can work. At any success w|W and (L,P/w)=1, so W/w is coprime to L and has positive character. Enlarging w to W preserves both divisibilities and the sign and relaxes the bound. Conversely these tests give the violation at W by (4); b<p follows from the fall bound. The separate divisibility tests matter when (L,W)>1.

The first assertion tests *both first carries*, not the sign of a product of pooled private factors. The second uses a first multiple after a moving cut and allows later occurrences of the X-rise.

## 3. Adverse tests and bridge

Replay `(ulimit -v 600000; timeout 30 uv run --offline --no-project python -B scripts/z106_binomial.py)`. EVIDENCE, one Python engine. For the four controls below `cells` trial-divides A over 1≤a≤P and reconstructs every qualifying index: (+) uses §1's enumeration; (−) uses the least residue h of −A/d modulo k (h=k impossible). The tests below count (2) only for the rise, not every possible K|A². A **raw power** means w=1 and d a prime power, i.e. *all* its levels line up without rescaling, not just some individual level. Scaled powers use (4) with w arbitrary.

|p|all (2)|raw power +|coprime (d,P)=1 +|scaled power +|raw power either|first scaled edge (a fall here), (a,b,d,w,h)|
|--:|--:|--:|--:|--:|--:|:--|
|20521|5|0|2|2|2|(3,472,59,1,1)|
|118801|12|0|0|3|1|(15,504,7,1,3)|
|21169|1|0|1|0|2|(9,152,19,1,1)|
|52369|11|0|3|0|0|(12,279,9,3,1)|

Thus the raw power top strip fails even allowing *all* lengths. Conversely Opus found no scaled fall at 241 and 1201 (R1 review; replay by filtering `cells(p)` on `r[0]=='-' and r[-1]`). At 21169 the sole (2) has a=8, b=43 and d=1325=25·53: no individual prime power does its job, even with scaling. At 52369 the two raw edge tests fail together; the scaled fall has R=4364, i=4, t=93, L=3. In the unscaled table d=9 loses the level 3 because 3|P. The scaled test counts exactly the remaining factor 3, with w=3 at both endpoints. At 2521 the fall (6,28,4,2,2) has A=636 and H=8, so H∤A; the squared budget is material.

|screen (`data/z58/screens`)|result / scope|
|:--|:--|
|F1 odd squares|No negative Jacobi sign on units for a square in place of p; zeros of the symbol are not negative. The signs in the two tests are on d and A/d respectively.|
|F2 numerator 8|The top carry **itself survives** at 241: with 8 in place of 4 take P=30, a=1,b=9,k=7,j=71,d=31; A=31, B=2139=69·31, d>ab, χ=−1, c=2. But A is odd: k≡7 mod 8 no longer forces 2|A. The 4-specific payment genuinely fails. No 8 conclusion at 11,17,131,241 or the R₈ zeros; 6/12 of the latter are in scope for 4 and pass a scaled power test.|
|F3 composite zeros|No inference about the 285 composites (including 105 and 4545); the column integrality proof uses p prime and the signs use reciprocity at that prime.|
|F4 restricted zeros|All 14 (★) zeros, all 30 of 38 𝔊* zeros in scope, 193,2521,66529,3361,5101441 and the four PC misses of `notes/z84/SUMPROD_EXPAND.md` §5 pass a scaled power test with (3) or (6) checked. This does not claim either single line.|

**Screen and gap (Assessment).** B1: unbounded actual factorials and w, not fixed menus. B2 remains: (7) involves exact classes at the moving k. Once (4) is applied the factorials so far are bookkeeping for divisibility; none of their integrality alone forces a step in the stipulated range. B3/B6: no lower bound from a power-sized count or average over p. B4: no coset saturation or reuse of private factors; endpoint divisibility is indispensable. B5 and numerator tests above. Compare `Z62_INVERSE.md` §§2–3 and `Z62_INVERSEF.md` §§2–3: negative factors alone do not control a class. Unlike `notes/z91/AMPLIFY.md` §§13–21 these are not mod-p moments or a free translation of a carry table. Unlike `notes/z93/CRITICAL.md` §§6–10 there is no assumption of a run of marked rows near a global minimum, or descent with one complement held fixed. Neither the finite profiles nor cross pairs of `notes/z100/UNFOLD.md` §§2,7 give these aligned valuations.

An incompatibility of the two avoidance conditions in §2 for every fixed Mordell-class prime would give ordinary ES there by (3)/(6), hence all primes by the known easy classes, and then all n by scaling. **Missing:** a reason the two strips cannot both stay empty for all w,L. Individual valuation size and the character at p do not supply one. A falsifier for this proposed intermediate target is a single hard prime with no scaled power edge in either orientation; the raw and one-sided substitutes are already false. R1b tests the shared tower in §§4–6.

## 4. Shared prime-power tower: phase lock

Fix a≤P, k=4a−1. For w|gcd(P,a), ℓ∤p(P/w) and L=ℓ^r|A/w, retain *all* r from 1 to the available valuation. At d=wL let c(d),h(d) be the two charges of (7), whether or not the respective signs permit a strip test. These are determined at once by

    4d c(d) ≡ −1,    4d h(d) ≡ −p   (mod k),    0<c(d),h(d)<k.

In particular raising the tower multiplies both by the same ℓ-inverse, not by independent digits. A small h gives the physical falling endpoint b=(A+h d)/k. Different charges times d give *different* b. Even when the same b occurs at two scales this is only one possible payment, as the collapse in §2 warned.

**A genuine coupled exit outside both strips.** If c(d₁)+h(d₂)=k, then k|p d₁+d₂. Divide d₁,d₂ by their common gcd to get u,v; k still divides pu+v as k is coprime to A. Now uv|A since u,v are coprime divisors. With N=pA the denominators are

    A,  N(pu+v)/(kpu),  N(pu+v)/(kv).                              (8)

This is the standard divisor-ratio test, *not* a new classification. Within one tower it only uses the difference of the exponents after cancellation. A near equality or a large order by itself does not give it.

At p=302445361, k=103, a=26, ℓ=131, one has A=75611366, v_ℓ(A)=2, gcd(P,a)=2. Here is the full tower at this ℓ and a, including every rescaling:

    w      r       c       h
    1      1      80      26
    1      2      47      23
    2      1      40      13
    2      2      75      63

Neither strip fires there, but **80+23=103**, giving u=1,v=131 in (8). This does not need 131² in the final denominator budget. It is not a failure of the global edge target: other towers or other windows may pay. The table illustrates precisely what one loses by just looking for a single small charge.

## 5. Force a scaled strip, not just a mixed solution

Here is a forcing result that uses the successive *falling* indices in Y, all tied to one X-rise at each allowed scaling. Its scope is narrower than forcing (8) or arbitrary divisor-ratio coverage, in that it produces an actual (5) with a specified prime base. Compare the full signed-budget tests in `notes/z83/ES_JUGULAR.md` §2 (order and available negative letters) and `notes/z84/BUDGET_MULTI.md` §§2–3. There is no claim of beating those tests for ordinary ES. The intended gain is to avoid assuming either a complete orbit or any specified discrete logarithm of p.

**Threshold.** Let k be prime, 7 mod 24, a=(k+1)/4≤P, m=(k−1)/2. Put 2^z∥a (z≥1). Take p as before, with

    (p/k)=−1,     2^z | P,     ℓ>k prime generating QR modulo k,
    E=v_ℓ(A)≥1,   D=log_ℓ 2 mod k  (in the order-m group).

Define G as the largest circular gap in the set of starts

    {(g+2)D mod m : 0≤g≤z+1}                                      (9)

(singleton gap m). If E≥G, then **a scaled fall (5) occurs at this a on this ℓ-tower**. More precisely G is the exact threshold for covering every possible phase of −p with these dyadic scalings. When gcd(P,a)=2^z these are *all* scalings for this tower. We prove sharpness with actual hard primes below.

Indeed ℓ∤P since ℓ|P+a and ℓ>a. Reciprocity gives χ_p(ℓ)=(ℓ/k)=+1, so there is no (+) strip at any of its powers. Also χ_p(A)=(k/p)=−1; thus **every** d=2^u ℓ^r, 0≤u≤z and 1≤r≤E has the required complementary sign in (5). The only possible h≤3 are 1 and 2 since (3/k)=−1. A fall occurs exactly when

    −p ≡ 4·2^g ℓ^r mod k,      0≤g≤z+1,  1≤r≤E.                   (10)

For g≤z take w=2^g,h=1; for g=z+1 take w=2^z,h=2. Conversely every h=2 step with u<z just duplicates h=1 at the next w. To check the required Y endpoint, (10) gives k|A+hd, hence b=(A+hd)/k is integral and divisible by d, giving (4),(5) at t=b/w with t<p by §2. There is no use of virtual powers beyond E. Since −p is a square modulo k, its logarithm is in the union of the positive intervals of length E following the starts (9) exactly in case (10). These cover the circle iff E≥G. Each different pair (g,r) gives a different hd, since ℓ is odd. This uses all the candidate Y endpoints, not a simultaneous funding of their product. In particular with w=1 alone there are at most 2E phases; the dyadic shifts affect actual eligibility.

**Unbounded sharp families (rel. Dirichlet).** Even with z→∞ one can attain

    G = (1+o(1)) m/(z+2),                                        (11)

matching the elementary counting lower bound for this test. For each integer z≥1 choose a sufficiently large prime k with

    k≡2^{z+2}−1 mod 2^{z+3},       k≡1 mod 105.

Then k≡7 mod 24, 2^z∥a, (a,105)=1. Let n=ord_k(2); n≥log₂(k+1), n|m. As the generator ℓ varies, D runs through (m/n)b with b a reduced residue mod n: use a fixed generator and lift units from n to m by CRT. Every such generator is realized by primes ℓ>k. Choose b so b/n is within 1/(z+2)^4 of 1/(z+2). For each fixed z and all sufficiently large n this is possible by inclusion-exclusion: an interval of length n/(z+2)^4 contains φ(n)/(z+2)^4+O(2^{ω(n)}) units, positive eventually (e.g. φ(n)≥n/2^{ω(n)}, 4^{ω(n)}=n^{o(1)} by ω(n)!≤n). Now (z+1)D<m and G=max(D,m−(z+1)D), giving (11) upon choosing k in this order as z grows.

For any E≥1 and any desired phase v mod m, impose −p≡ℓ^v mod k, p≡−k+4ℓ^E mod ℓ^{E+1}, p≡1 mod lcm(840,2^{z+2}) and p≡2 mod every odd prime dividing a. These are compatible unit classes at pairwise coprime moduli. Dirichlet supplies infinitely many p with exactly the specified E, gcd(P,a)=2^z and all hypotheses. Thus a gap at E=G−1>0 is a **real** missed tower for these primes, not an abstract bad character list. Conversely at E=G one can pick a phase missed by w=1 if 2G<m, and force a nontrivially scaled hit. One can even choose a phase requiring the *last* exponent at a start followed by a maximal gap (the next start itself has shortest strictly positive distance G from the set of starts). This statement concerns (5) alone, not mixed exits, other prime towers, or absence of ES.

**Limits.** This does not manufacture a tower at a prescribed prime. In fact (11) still asks for log A≥E log ℓ and the construction chooses p after k and ℓ for sharpness, not in the fixed-p implication. The small charge 2 is paid using the forced 2 in A; this is precisely where the 8-control in §3 breaks. The F1–F4 and B1–6 screens of §3 apply. In particular, discrete-log intervals are used only with all their actual representative powers present, not as a proxy for the unbounded subgroup.

## 6. R1b stress, scope and remaining test

**Threshold vs ordinary payment.** At k=103, ℓ=131 as in §4, D=16, m=51, z=1. The starts are 13,32,48, so G=19. At E=18 only phase 32 is missed. At E=19 it requires r=19, g=2, i.e. the scaled w=2 and h=2. These phases can be realized by the same CRT proof as in §5 (a=26, odd part coprime to 105). Yet at E=18, phase 32, (8) already pays: 32≡−16−3 mod 51, so −p≡1/(2ℓ³), d₁=2ℓ⁴, d₂=ℓ. This prevents reading the sharp strip threshold as a necessary ES threshold, even restricting to the same tower. The Python replay in §3 now checks the §4 example and enumerates (10) at these parameters.

**Adversarial search (EVIDENCE, single C++ engine; no new census proposed).** Sought a hard prime defeating *both* scaled strips on every tower; no candidate from the following test. Independent in the sign calculation from the Python implementation, but not a second range replay. Each d|A with d/gcd(d,a) a nontrivial prime power is eligible, by §2. For multiplier s=1,2,3 test k|4sd+1 or k|A/d+s. By the signed converse in §2 these are exactly the two edges after requiring (s/k)=1: always for s=1, k≡7 mod 8 for 2, k≡2 mod 3 for 3. Indeed the sign of d or A/d in the corresponding orientation is −(s/k), from the divisibility itself. No extra sign test is needed. The scan stops on a candidate or after the hard primes through the argument; it does not count successes. Memory: 2 bytes per integer for a divisor sieve (largest run about 1 GB) plus a single row's divisors.

    (ulimit -v 1350000; exe=$(mktemp /tmp/z106_R1b.XXXXXX) &&
      timeout 20 g++ -O3 -Wall -Wextra -std=c++17 scripts/z106_binomial_adverse.cpp -o "$exe" &&
      timeout 30 "$exe" 500000000)

**Self-attack on supply of the §5 sufficient threshold.** In fact positive lower relative density among primes can miss *every* instance of E≥G in §5. This says nothing against actual falls at E<G. Take a sufficiently large fixed B, M=840 times the product of primes ≤B, and restrict to primes p≡1 mod M. Thus (p/k)=−1 requires k>B. Put F(k)=⌈(k−1)/(2(log₂ k+2))⌉ with log₂ here base two. A threshold success at p≤X requires E≥G≥F(k)≥4 and

    ℓ^{F(k)} | p+k,     k<ℓ,     ℓ^{F(k)} ≤ A < X.

Consequently k=O(log X), since F(k) log k ≍ k. When ℓ^{F(k)}≤X^{1/3}, the two residue requirements on p give one unit class modulo Mℓ^{F(k)}. By Brun–Titchmarsh for sufficiently large X depending on B this costs at most 4X/(φ(M)φ(ℓ^{F(k)}) log X). The sum of 1/φ(ℓ^{F(k)}) over k>B and ℓ>k tends to zero with B, by comparison with 2∑_{k>B}∑_{n>k} n^{-4}. For the larger powers count integers, at most X^{2/3}+1 per pair and O(X^{1/4} log X) pairs. The fixed-progression PNT therefore leaves a positive fraction of the progression without any such tower. This average only limits an auxiliary sufficient hypothesis; it does not enter the pointwise forcing proof or select a specific exceptional prime. As a finite control, 52369's scaled hits in §3 (all three from `cells`) use only k=47 and 255, outside §5.

**Remaining bridge.** All three exits (3), (6), (8) are integral and sufficient for ordinary ES. The tower calculation has not forced *any* of their hypotheses at an arbitrary hard prime. The shared ℓ-adic digits do real work for the restricted strip problem, but after (4) they are rotations at one fixed k; a missing large-scale input is to make the phases from different k interact, or to force a much shorter inhabited interval than the worst-case G. §7 tests joining distinct towers at the same k.

## 7. Final: two masks at a single window

Use the k,a,z,m,P hypotheses of §5, in particular (p/k)=−1 and 2^z|P. Put Q=QR mod k, v=−p mod k in Q. Take **distinct actual primes** ℓ>k dividing A with residues in Q (no generator hypothesis now). Let T⊂Q consist of their nontrivial powers through the paid exponents, i.e. ℓ^r for **positive** r≤v_ℓ(A), including residue 1 if it occurs. For S⊆Q write [i,j]S for its union of translates by 2^g, i≤g≤j. Consider only the following two masks:

    D=[0,z]T,       F=4[0,z+1]T,       M=D/D=[−z,z](T/T).

F is exactly the union of the dyadically scaled (5) phases by (10), and M exactly the phases in (8) from these d₁,d₂. Ratios are valid even with overlapping prime support by the gcd cancellation in (8). No (+) at these powers by their positive signs. Thus v∈F∪M suffices. **Joint** failure says vD∩D=∅ and v∉F. There is no third independent test from equality of residues at the two ends of (8): it is the ratio condition itself.

**Restriction and its price.** If the mixed test fails, then

    |F| ≤ (z+2)|D|/(z+1) ≤ m(z+2)/(2(z+1)).                      (12)

Indeed each new translate adds weakly fewer elements than the previous one: translate the previous union by 2 and compare. Also vD and D are disjoint. This is pigeonhole, not an independent divisor supply theorem (compare `notes/z84/SUMPROD_EXPAND.md` §§3–4). In particular full F already implies full M: for any x∈T, both x and 2x belong to D so F⊂8x M.

**The extra exclusion v∉F can still decide a case.** Use k=103, z=1, and write exponents to base 2 in Q (order 51). Take twelve different primes with exponent labels T={−16,−12,…,28} in steps of four, all at depth one. Then

    F=T+{2,3,4},             M={−44,−40,…,44}+{−1,0,1} mod 51.

F has size 36 and M misses exactly ±2, both in F. Thus these actual tower data force a payment whatever the phase, though neither mask alone covers. For example phase −2 needs F among the two. Phase 33 needs M and genuinely uses **distinct** towers: 33=28+1−(−4). Even allowing the bare dyadic factors, 33 is absent from {0,±x}+{−1,0,1} and {0,x,2x}+{2,3,4} for each x∈T. These include the mixed tests and (6) with H dividing (2ℓ)² of each single selected tower. No assertion about unrelated factors or general ES at this window. Replay these finite set operations only: `(ulimit -v 600000; timeout 12 uv run --offline --no-project python -B -c 'from scripts.z106_binomial import joint; joint()')`.

**Joint failure does not lower the asymptotic size bound (12).** For fixed z use the growing k of §5, n=ord_k 2→∞, R=2z+2, s=⌊n/R⌋. In each coset of ⟨2⟩ in Q choose a representative (1 in the identity coset), multiplied for T by the powers

    2^{z+Rj},    2≤j≤s−3.          Choose v=2^{3z+3}.

F misses v: in the identity coset the first exponent is 2R+z+2>3z+3 and the last is below n. For M only same-coset differences could pay v, and those have exponents Ri+δ with |i|≤s−5 and |δ|≤z. Their absolute values are below n−(3z+3), and 3z+3≡z+1 mod R is impossible. Yet the F intervals are disjoint in each coset, giving |F|/m=(s−4)(z+2)/n→(z+2)/(2(z+1)). This is sharp for the **two specified masks**, not for products of more letters.

**Realization and gap.** For either design choose one prime ℓ>k per label by Dirichlet and require p≡−k+4ℓ mod ℓ² simultaneously. Combine with the §5 CRT for −p=v, prescribing p≡1 mod lcm(840,2^{z+3}) so v₂(A)=z (at k=103 use odd part 13 of a). Dirichlet gives hard primes realizing the selected towers at exactly depth one and every indicated phase; the residual cofactor is not controlled. The finite comparison is therefore not a claim that one can vary v after factoring a fixed p. Conversely neither joint mask is forced to cover at an arbitrary prescribed p. Even full union needs m≤(z+2)|T|+(2z+1)|T|²; equal residues do not increase |T|. The decisive missing step remains to force the actual v into a paid set at **some** k, not just to bound that set's possible size. The §3 screens still apply; no p-average or extra census.
