# REACH — projective transport of entire Egyptian paths

## §0

Result: Fixed Type II lists at every smaller prime having an answer of this type can simultaneously fail **direct** projective transport to p. Off a density-zero subset of these targets, each donor (1) at `q≤H` reaches p via one intermediate solution at some integer `n<p`, `n≡3 (4)`, iff `(qG/p)=−1`. Label: PROVED rel. Bombieri–Vinogradov, Brun–Titchmarsh, PNT in fixed progressions, Mertens, quadratic reciprocity and the elementary ES parametrizations (§§1–6).
Scope: Positive lower proportion among primes on dyads for each fixed profile of §1, all exhibited targets soluble and `1 mod 840`. Asymptotic, ineffective; no relay rate, no prime requirement on n, no prescribed-p solution or ES counterexample. Lists fixed before p; guaranteed complete for Type II through fixed H, not necessarily beyond. No priority claim.
Review: cross-model (Opus 5.5, [ACCEPT-WITH-FIXES](../../data/z136/xreview/REVIEW_REACH_OPUS.md), report `2cb99a3fd` on `0477dfea0`). §§0–6 and screens read in full; displayed identities and asymptotic arguments checked by hand. Report §2 gives exact independent finite coverage: cross-ratios at n=3…59, sign at primes `1 mod 4` below 700, I forms below 500, II forms through 31, test (4) on 1,274 donor–target pairs, §6 prime-k relay on 675 eligible primes below `3·10⁶`. No density sweep or numerical check of asymptotic constants. Wording and scope fixes below not re-audited.
Triage: BARRIER-SCOPED
STATUS delta: none

## 1. Attempt and threshold

A solution at n, ordered as `(x,y,z)`, gives four points on the projective line:

    0,   1/x,   1/x+1/y,   4/n.

Try transporting the **whole path**, changing all three gaps. A direct move sends the set to the corresponding set of a solution at another input by a nonsingular real fractional linear map. We allow all slot orders on either side and even arbitrary bijections of the four points. In a sequence of moves the order may change at every intermediate solution. We count moves, not the cost of finding a map. Compare the fixed-slice moves of [AMPLIFY_EXCEPTION §2](../../AMPLIFY_EXCEPTION.md), the common translations of [CONV §§5–6](../z96/CONV.md) and the finite-tree adversary of [WILD3 §5](../z126/WILD3.md). Here even the list of inputs, answers and the transfer searches can all grow; the **map** is restricted.

Use the squarefree normalization of Type II at an odd prime q:

    (GAB, qGAt, qGBt),    q=4GAB−m,     A+B=tm,     A≤B,      G squarefree.       (1)

Write `D=Gt`. Fix J and H before choosing targets. For every odd prime `q≤H` list **all** Type II answers. At each prime `q>H` list **all** Type II answers with `D≥log^J(2q)`; if none meet that threshold, list **all** Type II answers at q. The list is empty only when no Type II answer exists. At 2 allow `(1,2,2)`. As in [FRONTIER §2.1](../../FRONTIER.md), (★) at q means `q=4uBC−u−B` in positive integers.

**Theorem.** There are absolute `J,Y₀` such that, for every fixed `Y≥Y₀`, every fixed `H≥Y` and every prescription of Legendre signs on the primes `Y<q≤H`, the following properties hold jointly on a set with positive liminf of its proportion among **all primes** in `(X,2X]` as `X→∞`. The lower bound may depend on Y,H and the signs. The theorem is ineffective.

* `p≡1 (840)`, all primes through Y are residues, and the prescribed signs hold. There is a (★) solution at p.
* No direct move to **any** solution at p from any listed answer at **any** prime `q<p`, even using the complete Type II lists up to H.
* For **each** answer (1) at `q≤H`, if `(qG/p)=−1`, it reaches p in **two** moves, via a solution at a single integer `n<p`, `n≡3 (4)` (not necessarily prime; n may depend on the answer and p). For the positive sign, no number of moves through arbitrary inputs suffices. The two-move existence follows by deleting a density-zero set for fixed H, without a rate or a claim at any particular small p.

Here the lists above H are substantial: for every fixed C, except at `O_C(Q/log^C Q)` primes in `(Q,2Q]` they include `≫_C log Q` distinct (★) answers even with `D≥Q^{δ_C}`, `δ_C>0` (§4). The direct obstruction is therefore not a choice between just two special witnesses. Conversely the theorem does **not** preclude a favorable answer of small D at a larger q, or using Type I donors, a new target calculation, or multiple moves. In particular with first negative prime `q₀≡3 (4)` above Y and `q₀≤H`, every Type II answer at `q₀` is eligible, since `G<q₀`; to see nonvacuity take `G=A=1, B=(q₀+1)/4, t=B+1, m=1` in (1).

## 2. Pointwise exit; one free intermediate input

**Cross-ratio.** For the four points `s₀<s₁<s₂<s₃` put

    u=(s₁−s₀)(s₃−s₂)/((s₂−s₀)(s₃−s₁))=1/(1+4R),     R=xz/(ny).

The second equality uses `4xyz=n(xy+xz+yz)`. The orbit of the cross-ratio under permutations has only `u,1−u` in `(0,1)` (possibly equal), corresponding to `R,1/(16R)`. Equality of u in the displayed order suffices by triply transitive projective coordinates, with the fourth point determined. Thus even with repeated reordering the positive squarefree integer

    K=sf(nxyz)       (sf = representative modulo rational squares)

is invariant: `nxyz/R=(ny)²`, and `(1/(16R))/R` is a square.

At any odd prime, the other type, I, has the form

    (K a b, K a c, p K b c),      4Kbc=ph+1,       b+c=a h,       K squarefree.       (2)

These are the elementary normal forms of [GEOM_LATTICE §2](../z84/GEOM_LATTICE.md), taking the square part of the common parameter into all three letters. They also follow by removing the prime from its slots and factoring the three pairwise products. The forms work at 3 by the same algebra. In (1), `2GAB≤q<4GAB`, since `m≤A+B≤2AB`; `A,B≤AB≤q/2` and `t≤A+B≤AB+1≤q/2+1<q`. The three possible R values there are

    qGt²,   GA²/q,   GB²/q.                                           (3)

In (2) they are `Kb²,Kc²,Ka²/p²`, with `p∤Kabc`. In particular `K` in (2) is the intrinsic invariant, and in (1) it is `qG`. The squarefree normalization in (1) is unambiguous: `qGt²` is the only integral value, so determines G and t, then the slots give A and B. At a larger prime p, no Type II solution can be reached from (1), even indirectly, since its invariant would be divisible by p. For a direct move, the two nonintegral entries in (3) have denominator q, and all three complements have even denominator. Thus a direct move requires (2) with

    K=qG,   b=t    (exchange b,c if needed).

The **exact test** for it is

    N=1+4qGt²,     k|N,      p≡−k (mod 4qGt)                          (4)

for some positive k. Indeed `k=4K a t−p` has `kh=N`. Conversely take `h=N/k, a=(p+k)/(4K t), c=a h−t`; `4K t c=p h+1` proves positivity and (2). The map exists by (3). The Type I divisor criterion itself is old; the identification of what even unrestricted projective transport must retain is the point here.

**Break the direct premise.** If the target has *any* solution (2) with `K=qG`, regardless of b and c, one intermediate solution suffices. Use

    n=4Ktb−1,      (Kt(t+b), Kb(t+b), nKtb).                          (5)

This is (2)'s identity with letters `a=t+b, b=t, c=b, h=1`, not assuming n prime. Its two integral R values `Kt²,Kb²` give the successive moves. Therefore at a prescribed larger prime **arbitrary intermediates are exactly as powerful as one**, if their size is unrestricted. The condition missing from a positive proof is now exact: one Type I solution with squarefree coefficient in the available `qG` list. Equivalently, (4) with t replaced by a freely chosen positive b. This is still a tied divisor condition, not supplied by the sign. Indeed `p≡1 (4)` requires `(K/p)=−1`: every prime of `k|1+4Kb²` splits for the odd character `χ=(−K/·)` of modulus dividing `4K`, whereas `χ(k)=χ(−p)=−(K/p)`. For `q=2` the listed solution has `K=2`, impossible at the theorem's `p≡1 (8)`.

## 3. Direct transfer tail: count before imposing primality of the receiver

**Lemma.** Put `L=log(2X)`. For `V≥1`, the number of primes `p∈(X,2X]` receiving any direct move from (1) at any odd prime `q<p` with `Gt≥V` is

    ≪_ε X L^C / V^{1−ε}                                               (6)

for an absolute C and `0<ε<1/2`. Large source primes cannot simply be handled by the `+1` in counting a progression in (4).

Work on dyads for `q,G,t,A,m` of sizes `Q,U,T,F,M` respectively, each variable between its size and twice it. As `tm/2≤B<tm`,

    Q ≍ U T F M.

There are `O(L⁵)` choices. We give details of the uniform divisor estimate used on both sides of the split. For fixed `G≍U`, `1≤d≪T`, and either choice of signs appearing below, we have

    Σ_{A≍F,m≍M} τ(|4Gd A ± 1|) τ(|4Gd(d m ± A)−1|)
       ≪_ε F M (UT)^ε L^C.                                            (7)

The variables and all polynomial sizes here are bounded by fixed powers of X. A nonconstant integer linear polynomial of size `O(Z⁴)` on a dyad of size Z, with at most one root modulo every prime power and no zero there, has divisor-count second moment `≪ Z log^C(2Z)` uniformly. Indeed strip the boundedly many prime factors exceeding Z, and greedily split the remaining factors into blocks of product ≤Z. Adjacent blocks have combined product >Z, so there are boundedly many blocks. Bound the square of the divisor count by a constant times `Σ_{h|P, h≤Z} τ(h)^j` for an absolute j using a block maximizing τ. Count roots and sum `τ(h)^j/h` by Mertens. This is the elementary argument in [EXTREME §1](../z80/EXTREME.md); bounded Z is harmless.

For the first factor of (7), average in A if `F≥UT`, otherwise its magnitude before τ is `O((UT)²)` and the elementary divisor bound suffices. For the second, average in A if `F≥max(M,UT)`, with constant term prime to the coefficient. If `M≥max(F,UT)` average in m; the constant term is prime to `4Gd²` as well. If both are below UT the polynomial is `O((UT)³)`. The averaged polynomial sizes are `O(Z³)` at the corresponding scales Z, and none vanishes. Cauchy proves (7), after decreasing the loss exponents. The same proof allows one extra factor `τ(a)` for any `1≤a≪T`.

*Short periods.* For `qGt≤2X`, (4) costs `O(X τ(N)/(QUT))` target integers per donor. But

    N=(4Gt A−1)(4Gt(tm−A)−1).

Summing (7) with `d=t` over G and t bounds the cost by `O_ε(X L^C (UT)^{−1+ε})` per dyad.

*Long periods.* For `qGt>2X`, the target slot `qG a t` exceeds p, as does or equals the multiple of p. Thus `qG a c` is least and at most `3p/4`, giving

    a c ≪ X/(QU) ≪ T.

By (2) with `b=t`, the integer `t+c=a h` divides `aN`. Reduce the **two donor factors** of N at `t=−c` to get

    t+c | a(4Gc A+1)(4Gc(cm+A)−1).                                   (8)

The right side is positive and **independent of t**. Fix `G,A,m,a,c`; each divisor gives at most one t, which fixes q by (1), h by (2), and then p. Sum (7) with `d=c` and the extra `τ(a)` over G and `O(X L/(QU))` choices of `a,c`. This costs

    ≪_ε U F M · X/(QU) · (UT)^ε L^{C+1} ≪_ε X (UT)^{−1+ε} L^{C+1}.

Since `UT≥V/4`, summing over the dyads proves (6) on increasing C. No lower bound at an individual p is inferred from this count.

## 4. A nonempty supply except on a sparse set of donors

Fix C arbitrarily large, `r>C+2` an integer, `Z=Q^{1/(100r)}`. Use primes `Z<l≤Z²` and positive `u≤Z^.1` with `l≡−1 mod 4u`. At `q≡−u mod l` take

    d=(l+1)/(4u),     v=(q+u)/l,     q=4duv−u−v.

This is (★) with `(u,B,C)=(u,v,d)`. Writing `d=G w²`, G squarefree, gives (1) with `A=wu, B=wv, t=w`; `Gt≥√d≥Z^.4` for large Q. Distinct successful l give distinct answers since the smaller q-multiple is `qdu=q(l+1)/4`.

In the uniform integer CRT model the l-events are independent Bernoulli variables (u-classes disjoint for fixed l). Their total mean is

    μ = Σ_{u≤Z^.1} Σ_{Z<l≤Z², l≡−1 (4u)} 1/l ≍ log Z.

Indeed maximal-endpoint Bombieri–Vinogradov on dyads followed by partial summation gives the main term `log 2 · Σ 1/φ(4u)` with error `O(1)`; the harmonic lower bound and BT with `Σ_{u≤Y}1/φ(u)≪log(2Y)` suffice. The centered moment of order `2r` is `O_r(μ^r)` by expansion, since no singleton survives and each repeated variable costs at most its mean. Transfer to integers in `(Q,2Q]` costs `O_r(Z^{8r}/Q)` in expectation: at most `Z^{4r}` products of centered l-events, periods at most `Z^{4r}`, terms bounded by one. Markov below `μ/2` gives §1's assertion even counting exceptions among integers. In particular for each fixed J the primes needing fallback lists form a set E of size `O_{C,J}(Q/log^C Q)` on every dyad, for every C.

## 5. All smaller primes at once

First impose `p≡1 (840)` and require every prime through Y to be a quadratic residue. For `Y<q≤H` impose the prescribed sign, and **also** forbid all residues `−k mod q` in (4) from any Type II answer at q. These exclusions cost `O(q^{2/3+o(1)})` classes. In fact for `G≤q^{1/3}` fix G and `A≤√(q/G)`; `4GtA−1` divides `q+4GA²` by (1), giving `q^{o(1)}` possibilities for t, hence B in (1). For larger G there are `O(q^{2/3} log q)` possible pairs `A,B` by their product, then `t|A+B` fixes G. Finally `τ(N)≤q^{o(1)}`. Thus above an absolute cutoff the allowed set at each such q still contains at least one third of the unit classes. At `q≤Y` the sign obstruction applies because every prime of qG is at most Y (and at 2 use §2). This proves complete-list blocking through H.

The resulting fixed profile has positive relative density among primes by CRT, reciprocity and the fixed-AP PNT. All subsequent costs are **relative to this profile**. For `H<q≤X^{1/10}`, (4) for a given donor costs at most

    ≪ τ(N) · 4^{ω(Gt)} / φ(4qGt) ≪_ε τ(N) (Gt)^ε/(qGt).             (9)

Indeed the modulus of the joint conditions divides the fixed profile modulus times `4qGt≪q²`, so BT supplies an absolute constant relative to the predicted reduced residue density for all sufficiently large X depending on the profile. Conditioning on profile digits at primes of `Gt` loses at most 4 per prime apart from a bounded factor at 840; q itself is unconditioned. The constants in (9) are independent of Y,H and the signs.

On a q-dyad of size Q outside E, sum (9) in the boxes of §3 using the same factorization and (7). With `ε=1/8` the result is `≪log^C(2Q) · log^{−3J/4}(2Q)` for some absolute C, since `UT≫log^J(2Q)`. On E we need only `Gt<log^J(2q)`. For each such G,t and all q on the dyad the second moment of `τ(1+4qGt²)` is `≪Q log^C(2Q)` by the linear estimate in §3. Cauchy over E absorbs any fixed log power, even summing over all the polylogarithmically many pairs G,t. Each pair need only be counted once per q, since (4) is unchanged. Choose J large enough that the combined relative cost is `≪log^{−3}(2Q)`; summing from H up costs less than 1/4 for sufficiently large absolute Y₀.

For `q>X^{1/10}` the nonfallback lists cost `o(X/log X)` even absolutely, by (6) with `V=(log X/10)^J` and J sufficiently large. On E use `Gt<log^J(2q)` and the same Cauchy bound as above, this time counting target integers per pair by `O((X/Q+1)τ(N))` from (4). This gives `O_J(X/log^3 X)` after summing dyads, negligible in each fixed profile. The order of choices is J, then Y₀, then the fixed profile, then X. Thus the claimed direct exclusions leave positive lower density.

## 6. One relay really changes the outcome

For each of the finitely many eligible donors (1) through H put `K=qG`, `a=2t`. For almost every prime `p≡1 (4)` with `(K/p)=−1`, there is a prime `H<k<p` with

    k≡−p mod 4Ka,       k | p²+4Ka².

Indeed fix a unit class for p modulo `4Ka` with the indicated sign and congruence modulo 4. The indicated progression of k has divergent reciprocal prime sum. Take only `k>H`, hence coprime to the profile modulus and to `4Ka` by §2. Also, for any prime `k<p` satisfying the congruence, `gcd(k,Ka)=1` since a common factor would divide p. At each such odd k, `χ(k)=χ(−p)=1` by §2, so the divisibility permits two unit classes for p modulo k. For any finite list of distinct such primes k the relative miss density inside the original class, even intersected with a compatible fixed profile, is `∏(1−2/(k−1))` by CRT and fixed-AP PNT. Let the finite list grow after taking the limit; the restriction `k<p` loses nothing. A finite union of null sets remains null. This gives no rate or small-p guarantee: [review §2.6](../../data/z136/xreview/REVIEW_REACH_OPUS.md) found a prime `k<p` for the specified §1 donor at just 16 of 675 eligible test primes below `3·10⁶` (without imposing `k>H`).

Now `b=(p+k)/(4Ka)` is integral and `k|1+4Kb²` by multiplying by `4Ka²` modulo k. Thus (2) holds with `h=(1+4Kb²)/k, c=ah−b>0`; (5) has `n=(p+k)/2−1<p`. Finally almost every prime has (★), already by §4, so intersecting these density-one conclusions with §5 proves the theorem. Neither the finite-list sieve nor the inverse count (6) forces a hit at a prescribed prime.

**Screens** ([FRONTIER §4](../../FRONTIER.md), items 1–3 for F1–F2 and item 14 for the F3–F4 composite and restricted-prime panels). F1: the strict Type I criterion at an odd square fails by the same odd character in §2 (a common prime of the input and K would divide k, impossible); scaled triples at composite inputs are not excluded. F2: the maps use `4/n`, not an extra all-even condition for `8/n`; no inference for 131, 241, or C-even zeros. F3: prime slot classification is not asserted at composites, in particular 105 or 4545. F4: neither (★) nor a single level is assumed at an individual input such as 409, 2521 or 3361. The proof of abundance in §4 is only for varying donors; the prescribed-p exit in §2 permits arbitrary b and is unsolved. No sign-only inference, fixed-menu positivity, near-square extrapolation or two-sided pointwise estimate is used.
