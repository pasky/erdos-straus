# EXIT — moving the final label after a bounded arrival

## §0

Result: For **any bounded incoming debt**, at each sufficiently large hard prime, one can arrange packets of new direct levels in which either a Type II payment credits the debt in full, or the product of the radicals above `(log p)^1.16` is at least `p^{J−1−o(1)}` across J levels. At each unpaid level the small primes have total log-radical weight `o(log p)` (§§1–5). Separately (§6), a whole-debt exit from [FALL](FALL.md) §8 occurs on actual primes with **all seven periods arbitrarily late**; at that last level every payment needs at least a constant times the square root of the new prime label in distinct, **positive-sign**, arbitrarily large prime bases.

Label: PROVED rel. the classical smooth explicit formula under Dirichlet GRH, the one-dimensional lower linear sieve, CRT, Dirichlet, quadratic reciprocity, Kneser and integer abc for §§1–5. See [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2 and [z99 LIT_UPDATE](../z99/LIT_UPDATE.md) §1, [ENDPOINT](../z99/ENDPOINT.md) (1) for the reported external Lean checks of GRH and integer abc (unrefereed; deductions not formalized). No Vojta or moving-polynomial abc assumption. §6 separately PROVED relative to CRT, Dirichlet, reciprocity, the ordinary divisor bound, Mertens, Brun–Titchmarsh, Bombieri–Vinogradov, the fundamental lemma in dimensions one and two, [z111 BLIND](../z111/BLIND.md) §1 and FALL §8 at `8e5b3c8a8` including their inputs, not GRH or abc. No effective onset, priority claim or external review.

Scope: A **sufficient condition**, not a supply of the small joint tail in that condition. The last theorem supplies actual hits by choosing p last, **not** by proving the tail small. The prescribed-p packet uses any fixed J, not J growing with p. No ES proof, exceptional-set improvement or claim that failures of the new tests are rare. The last theorem is local to **one** chosen direct level, not every solution at p.

Review: none.

Triage: NULL for STATUS (conditional transfer and a planted exit); §6 METHOD-CX for always replacing a paid positive bank by a bounded sublist, even given all the remaining factors.

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|The new prime q has `(p/q)=−1`; impossible at squares.|
|F2 numerator eight|The pivot equation uses `4x=p+tq`, and the shift pair uses 4 modulo 5. No eighth or halving assertion, in particular none at 131,241.|
|F3 composites|Primality enters reciprocity, independence of characters and reduction of the two-unit split. No assertion at 4545.|
|F4 restricted|No universal supply of a hit, in particular not of a restricted line at 409,2521,3361.|

**Comparison.** [z91 HEIGHT](../z91/HEIGHT.md) §§10–11 gives the eleven/five cascade and a linear index bound on the number of nonsplit occurrences. [z84 WORD_SIGN](../z84/WORD_SIGN.md) §§1,5 and [BUDGET_MULTI](../z84/BUDGET_MULTI.md) §§1,6 use growth by short products and program actual prime supports, including much larger anchor requirements with negative marks. Here the new steps are to **make the odd part alone sufficient at a family of translates after b is known**, to couple their losses at one p by an ordinary abc estimate uniform in the changing label, and in §6 to make a positive subgroup correction genuinely indispensable even with arbitrarily late periods. No use of private factors on a different shift. Near squares are not excluded. Period avoidance concerns the charts, not all searches.

## 1. Payment before sampling

Let p be prime in `{1,121,169,289,361,529} mod 840`, `L=log p`. At a direct `k≡3 mod 4`, `0<k<p`, put `x=(p+k)/4`. Use [z129 CHARGE](../z129/CHARGE.md) §1's lifts `G|x`, `u>0`, `k|T+4Gu²` with `T=1` (I) or p (II), credit `Gd` and debt `u/d`, `d=(u,x/G)`. A **positive divisor** `a|x`, `a≡−1 mod k` gives

    G=x/a,     u=d=a,     T=p,    credit=x,   debt=1,
    4/p = 1/x + 1/(p x j) + 1/(p G j),     j=(a+1)/k.

Indeed `4Gu²≡pa mod k`. Likewise `a|x`, `pa≡−1 mod k` gives the same credit and debt with `T=1`, denominators `x, p x j, G j`, `j=(pa+1)/k`. These are unrestricted minima, not upper bounds on a ceiling-restricted minimum. Requiring `b|x` pays the whole preceding debt b. We do not require retention of either old denominator or of old credit.

**A packet.** Fix integers `B≥1`, `J≥2`. For all sufficiently large p, for **any** `1≤b≤B` chosen after seeing p, there are distinct primes `t_i≡1 mod 4` and positive integers `D_i` (`1≤i≤J`), all bounded solely in terms of B,J. There are

    ≫_{B,J} L^2.9/(log L)²    primes     L^2.9<q<2L^2.9,    q≡3 mod 4,
    (p/q)=−1,        P⁻((q−1)/2)>L^.17,

where `P⁻` means least prime factor. The same t's and D's work for all these q. For each q put

    k_i=t_i q,   x_i=(p+k_i)/4,   b|x_i,   D_i|x_i,
    Z_i=x_i/D_i,    Z_i≡−1 mod t_i,      (Z_i/q)=−1.                    (1)

The levels are direct and distinct. For `n>0` write `R_Y(n)=∏_{r|n, r prime, r>Y} r`. Take `Y=L^1.16`. **At every such q**, either there is a payment of the first kind above at some `k_i`, with credit `x_i`, or

    ∏_{i=1}^J R_Y(x_i) ≥ p^{J−1−o(1)}.                                (2)

Thus any fixed positive saving on the exponent `J−1` suffices for the actual last move. Under a miss at p at most `1/δ+o(1)` of the levels in each packet can have `R_Y(x_i)≤p^{1−δ}` for fixed δ>0. The sign of `t_i` at p is **not** prescribed; q, not necessarily every `k_i`, is a nonresidue.

Here is the arithmetic of the class. In `(ℤ/k_i)^×` put

    U_i = {u : u≡1 mod t_i, (u/q)=1}.

If the ordinary divisors of `Z_i` represent this subgroup, choose an actual `d|Z_i` with `d≡−Z_i mod k_i`. Then `a=Z_i/d` works. In particular a miss implies that the stabilizer H of the set of divisor classes of `Z_i` **does not contain** `U_i`, since the set contains 1. We bound what may happen in this latter case; there is no assertion that generation is coverage.

**Link to FALL.** In [FALL](FALL.md) §8 fix ℓ, the dyadic parameter and K. Pick any of its arrivals in either shape with minimum b greater than one; their labels and hence b are bounded in terms of those requests. Apply the packet after that choice. If (2) fails by the stated margin, this gives a strict third level after `H→b`, paying the entire b, in general without keeping `pH`. The previous direct levels are of order p, the new ones polylogarithmic. No conditional independence of the new divisors from the preceding parameters is needed. There is no uniformity here for the growing b of FALL §5. Section 5 below gives a different **unlinked** test using the least nonresidue itself when it is `3 mod 4`.

## 2. Bounded adjustments with one common progression

We first make (1) work at **every** prime `q≡v mod M` with `(p/q)=−1` large compared with the auxiliaries, provided the resulting levels are direct. We want `4|M`, `v≡3 mod 4`, `(v,M)=1`, and

    v≢1 mod r     at every odd prime r|M.                              (3)

This last condition is needed for the sieve on `q−1`. The numbers `M,t_i,D_i` must stay bounded in terms of B,J. We use a variant of FALL §8's homogeneous-sign refinement; it is important to choose **several auxiliaries with the same class at every old prime**.

If no bound works at all sufficiently large p, take a sequence of counterexamples to increasing bounds, with b fixed along a subsequence and p tending to infinity. Pass to compatible limiting unit digits P at every fixed prime power. At odd primes r call `(P/r)` the sign of r. If there is a negative prime choose one and call it e (necessarily `≥11`); otherwise omit e throughout. At the primes dividing `4b` and at e choose a common unit class for the future `t_i`, equal to 1 modulo 4, avoiding `−P` at all odd primes in this list, and a nonsquare modulo e if present. At e both requirements are compatible even if `e|b`. Use sufficient digits to fix a class modulo `lcm(4b,e)` with the omission convention.

There is a progression inside `1 mod 4` and a sign σ such that every reduced refinement has infinitely many primes of sign σ. Indeed either this holds there for `+1`, or in a refinement with finitely many positive primes use Dirichlet and `−1`. Write F for its modulus. Choose distinct fresh primes `t_i` in the common class, prime to F and avoiding all previously used primes. Write `η_i=(P/t_i)` and put `e_i=1` if `η_i=1`, `e_i=e` otherwise. Thus `(e_i/t_i)=η_i` since `t_i≡1 mod 4`. The desired unit

    c_i=−P/(4e_i) mod t_i

has symbol `+1` there. Choose two distinct fresh primes `r_i,s_i` of sign σ in the refining progression, avoiding all the earlier data and the other t's, with

    r_i s_i≡c_i mod t_i,      (r_i/t_i)=(s_i/t_i)=−σ.

Specify the first class with this sign and use the product for the second. These are allowable refinements since `t_i` is prime to F. Use disjoint pairs. Put `D_i=e_i r_i s_i`.

Prescribe `v≡−P/t_i` modulo `4b` and e if present (the same class for all i), and modulo `r_i s_i` separately for each i. Take M the lcm of these moduli. At a fresh prime r of the pair, `(−P/t_i mod r | r)=−1` in Legendre notation, since `r≡1 mod 4`, `(P/r)=σ` and `(t_i/r)=−σ`. Thus (3) holds there as well as at the old primes. For `q≡v mod M`, `(r/q)=−1` for the two fresh primes by reciprocity. Also `(e/q)=(−q/e)=(P/t_i mod e | e)=+1` when e is present. Therefore `(D_i/q)=+1`.

For all sufficiently late p on the sequence these fixed digits agree with p. For the indicated q, `b,D_i|x_i` separately (no disjointness between b and e required). The product prescription gives `D_i≡−p/4 mod t_i`, so (1) follows. This contradicts the failure of bounded choices. The proof gives no useful size for the bound.

## 3. Large odd index and small prime factors

**Supply, at the fixed p.** With `Q=L^2.9` count primes in `(Q,2Q]` in the progression of §2 with `(q/p)=−1`, using weights `(log q)w(q/Q)` for a fixed nonnegative nonzero smooth test supported inside `(1,2)`. For odd squarefree `d≤L^.40`, `(d,M)=1`, the extra restriction `d|q−1` leaves weight

    Q ∫w /(2φ(M)φ(d)) + O_{B,J}(√Q log p).

Use orthogonality at `Md` and the sign projection; all p-twists are nonprincipal since `p∤Md`. The **smooth** GRH prime bound used here is `O_w(√Q log(2Q conductor))` for a nonprincipal primitive character (likewise the error in the principal estimate): the fixed smooth Mellin transform decays faster than any power on the critical line and the local zero count at height T is `O(log((2+|T|)·conductor))`. Prime powers cost `O_w(√Q log Q)` and imprimitive deletions cost `O_w(log(2Md))`. See also [z128 DEFECT](../z128/DEFECT.md) §3 for this smooth convention. The unsmoothed estimate with a squared logarithm is not sufficient here.

Sieve `q−1` at the odd primes up to `L^.17` outside M. The local density is `1/(r−1)` with dimension one and Mertens product `≫_{B,J}1/log L`; the lower linear sieve applies since `.40/.17>2`. Summed errors `O_{B,J}(L^2.85)` are negligible, and (3) takes care of the other odd primes. Dividing by the maximum weight proves the claimed supply.

**Cost of a miss.** Fix one i, write t,k,Z for its data, `G=(ℤ/k)^×`. Let H be the stabilizer in §1. If `U_i` is not contained in H, the projection of H modulo q does not contain the squares: otherwise raising to `φ(t)` kills the other component and is a bijection on the squares since `((q−1)/2,φ(t))=1`. Thus the projection has index `>L^.17` by the sieve (a subgroup of index one or two would contain the squares). By character orthogonality and the ordinary GRH prime bound `O(√Y log²(qY))` for nonprincipal characters at q, the log weight of **all** primes through Y in this projection is

    ≪ Y/L^.17 + √Y log²(qY) = o(L).                                   (4)

We must also handle actual divisors outside H. The linear Kneser bound alone could lose more than L here. Use the short-product growth argument of [z84 WORD_SIGN](../z84/WORD_SIGN.md) §1 on the **outliers from the final stabilizer**, without any individual sign condition. For `s` distinct primes through Y dividing Z with classes outside H we claim

    s ≪ (|G| log(2|G|))^{1/3}.                                        (5)

Indeed `Y²<q` so all unordered products of two different such primes are distinct modulo k. Assume s large and put `N=binom(⌊s/2⌋,2)`. While at least half the primes remain unused a block can be grown to unsigned subset-product size at least `N/2` using `O(log(2|G|))` primes: from current size `|S|<N/2`, among at least N pair multipliers h some `hS` intersects S in at most `|S|²/N` points by summing intersections over G. Add both letters, growing by at least `3/2`. Thus we get `≫s/log(2|G|)` disjoint blocks, or (5) already holds by small s. If `|H|≤N/4`, each finished block contributes at least `N/4` to the Kneser lower bound for the full divisor set (sum `|S_j H|−|H|` over factors plus `|H|`, including the remaining prime occurrences as singleton choices). If `|H|>N/4`, each of the s individual choices `{1,r}` contributes `|H|`. Either bound must fit in G, proving (5).

Since `|G|≪_{B,J}Q`, even multiplying (5) by `log Y` costs `o(L)`. With (4) and the bounded `D_i`, we have proved at **each** miss

    log rad(x_i) ≤ log R_Y(x_i) + o(L).                               (6)

This test is not a prime-factor count at a generic translate. Every factor counted outside H is a prime of this x. In particular the entire presence or absence of enough outliers is an arithmetic question at p.

## 4. Why the rough parts must pay jointly

Here the choice `k_i=t_i q` matters. We cannot simply use a conjectural uniform polynomial abc estimate on varying translates. Instead use the fixed rational points `−t_1,…,−t_J` evaluated at `p/q`.

For completeness there is a rational polynomial f of some degree n taking all these points into `{0,1}`, with **all finite critical values** in `{0,1}`. First affinely scale their interval to `[0,1]`. While the image contains an interior rational `a/b`, compose with

    z ↦ z^a (1−z)^{b−a} / ((a/b)^a (1−a/b)^{b−a}).

It maps the real interval into itself, sends both endpoints to zero and this rational to one, and has only the required finite critical values by differentiation. The finite image shrinks strictly, retaining the two endpoints. The squarefree part of `f(f−1)` has degree `n+1` because the excess multiplicities sum to `deg f′=n−1`. Hence besides the indicated linear factors its squarefree part has degree `n+1−J` left.

Write `f(p/q)=A/C` by clearing a fixed common denominator and `q^n`, so `C=O_f(q^n)` with `rad C≪_f q`. The gcd of A,C is bounded in terms of f by reduction at q (q is eventually larger than the fixed leading coefficient after clearing denominators). Also `|A|≍_f p^n` as `q=p^{o(1)}`. Integer abc applied after cancellation to `A−(A−C)=C`, rearranging signs, gives

    p^{n−o(1)} ≤ rad(A C (A−C))
             ≪_f q · p^{n+1−J} · ∏_i rad(p+t_i q).

For the upper bound homogenize the remaining fixed polynomial at `(p,q)`, absorbing fixed content and denominators. For the lower bound use abc at arbitrarily small **fixed** exponent excess, then take the liminf. Only finitely many f occur at fixed B,J. Removing factors of four costs a fixed factor. This proves (2) by (6). In particular when (2) fails by a fixed power the proof gives a divisor in the **actual moving class**, not just in a prescribed quotient.

## 5. At the first change of sign, without a prescribed old debt

There is also a no-adjustment pair for **any** prime `q≡3 mod 4` with `(q/p)=−1`, `5q<p`, in particular `q=ℓ` if the least nonresidue has this parity. Use `k=q,5q` and `x_k=(p+k)/4`. At q use §1 with `D=1` and trivial t-component. At `5q`:

* If `p≡1 mod 5` then `x_{5q}≡−1 mod 5`, so the same complement move works with `D=1`.
* If `p≡−1 mod 5`, use the other orientation: a divisor of `x_{5q}` representing `−1/p mod 5q` pays in I. The target is 1 mod 5 and a square mod q, so the very same subgroup is sufficient.

In either case debt one has full credit. Both q and `5q` are nonresidues at p. As one concrete consequence, suppose q grows, `q≤L²`, `P⁻((q−1)/2)>L^.17`. At `Y=L^1.16` either one of these two levels pays, or

    R_Y(x_q) R_Y(x_{5q}) ≥ p^{1−o(1)}.                                (7)

Indeed use (4), with `φ(t)` equal to 1 or 4 in the projection argument. For `s` distinct outlier primes as in (5), repeat its proof with **singletons**: while half remain they represent at least `N₁=⌈s/(2(1+Y/k))⌉` distinct multipliers by integer spacing. The same two Kneser cases, at threshold `N₁/4`, give `s N₁≪q log(2q)` and hence `s≪√((q+Y)log(2q))`. (If `s≪log(2q)` no blocks are needed.) This is `o(L/log Y)` for `q≤L^{1.99}`. For larger q use pairs as in (5), replacing N by `⌈N/(1+Y²/q)⌉` since any product class has at most `1+Y²/q` representatives. This gives `s≪((q+Y²)log(2q))^{1/3}`. Again the log weight is `o(L)`. Now `x_{5q}−x_q=q` and the entries are coprime, giving (7) by integer abc. No frequency of such least nonresidues or such small tails is asserted.

**Small controls (EVIDENCE).** Trial division, including primality, and exact rational replay give `(p,q,k,x,a,G,j)=(534241,19,95,133584,759,176,8)` in the complement orientation and `(1566769,19,95,391716,36,10881,593723)` in I. The full ordinary divisor set of x contains `U_i` with `t_i=5` in both examples (enumerate each `d≤√x` dividing x and the complementary quotient). These check the maps, not an asymptotic cutoff or the leastness of q.

## 6. A real linked exit requiring arbitrarily large positive letters

This separate theorem tests whether the change of label can do more than the bounded checks of FALL §9. It does **not** realize the radical hypothesis. Fix a sufficiently large **constant** prime least nonresidue ℓ and the fixed requests of FALL §8. There are fixed opening and receiving data there, ending at an unrestricted minimum `b>1`, and arbitrarily large primes `q≡3 mod 4`. For each such q, for **any finite `T≥q` chosen afterwards**, there are arbitrarily large hard primes p with these data and the following simultaneous properties:

* All seven actual ET periods exceed T. The least nonresidue is ℓ and `(q/p)=−1`.
* The new level `k=q` pays in II with full credit `X=(p+q)/4`, `b|X`. Hence a chain of unrestricted level minima `H→b→1`. The bounded labels of FALL need not themselves pay.
* There is a specified bank W of `O(√q)` distinct primes above T dividing X to valuation one, all **positive** at p. Even using every other factor and the p slot, **every** pair `A B′|pX`, `A/B′≡−1 mod q` needs `≫√q` distinct primes of W after cancellation. Constants may depend on the fixed data but not on q,T. This tests all completions at X by the two-divisor criterion ([z84 SUMPROD_EXPAND](../z84/SUMPROD_EXPAND.md) §1). There is no such exclusion at other levels.

**Fix the arrival.** Use BLIND §1 at a sufficiently large fixed starting bound smaller than ℓ, following a path with signs positive up to ℓ and negative at ℓ. We can demand `1 mod 840` at the start since that is a fixed positive proportion of the initial square choices and BLIND's discarded fraction tends to zero. Follow an extendible path of its tree at all later primes. The proof of FALL §8 on this profinite point uses only finitely many digits for any chosen successful bounded link; alternatively approximate the path by primes using Dirichlet, apply FALL §8 and take a constant subsequence of its bounded data. The conditions needed for (3)–(4) there and its opening are finite congruences and size inequalities valid at all sufficiently large primes with those digits. Retain one link, choosing b in its standard shape. Freeze the path through a fixed prime bound U containing those finite coordinates, all primes of b, and ℓ. Increase U if needed so that BLIND permits excluding a set of density `1/4` at each subsequent prime.

Choose arbitrarily large primes q in a fixed progression `q≡−P mod 4b` where P denotes the frozen digits, prescribing enough additional digits at every prime through U so that the part C of `(P+q)/4` supported through U has fixed **finite** valuations. Here at 2 take account of the division by four. This is possible by choosing q a unit at each prime, taking one extra digit to avoid deeper cancellation, and using Dirichlet; P is frozen to the required precision. Thus `q≡3 mod 4`, `b|C`. We will arrange

    X=C W V,      W≡1 mod q,      V≡β/(4C) mod q,    p≡β mod q.        (8)

Write `h=(q−1)/2`, `N=⌈10√q⌉`. For a generator g of the squares mod q take the residues `g^j`, `j=±1,…,±N`, one prime of W in each. They are distinct for large q. The unsigned product support contains **all squares**, already from the positive indices by the interval of subset sums. Thus `−X` is represented when β is negative, giving a payment with full credit by the complement argument at q.

**Keeping short combinations away.** Let `S` run over the finite signed ratio set of divisors of C, considered first as positive rationals. For a sufficiently small fixed `η>0`, choose g and the nonsquare β so that for every `s,t∈{−1,0,1}` and every S,

    g^w ≠ −S⁻¹ (4C)^s β^{−s−t} mod q       for |w|≤ηq.                (9)

For `s+t=0` each target is a fixed negative rational, never 1 over the rationals. Ignore nonsquares; for a target that is square its order d goes to infinity along the relevant q since each fixed power equalling 1 modulo q excludes all sufficiently large q unless the rational is `−1`, which is not square here. For a uniformly chosen generator the discrete exponent divided by h is uniform on the reduced fractions of denominator d modulo 1 (units mod h surject onto units mod d). By inclusion–exclusion the fraction in the forbidden arc is `O(η)+O(τ(d)/φ(d))=O(η)+o(1)`. A union bound fixes g. With `s+t≠0` each w rules out at most two β per target, so we lose `O_C(ηq)+O_C(1)` digits. These estimates allow both choices in (9), even requiring that β be available at the next step of the BLIND tree at q.

Indeed after U continue that tree through T, excluding `p≡−q mod r` for every prime `U<r≤T`, `r≠q`, and choosing β as above at q. Retain digits sufficient for every period through T and the valuation conditions through U. Thus no prime in `(U,T]` divides X. Choose the `2N` distinct primes of W above T by Dirichlet with the indicated residues at q, and fix `p≡−q` at each to valuation exactly one in `p+q`. All this is one fixed progression `p≡a mod M`, with `4CW|M`, `rad(M)|M/(4CW)` by taking spare digits. V is integral and a unit at every prime of M. This realizes (8), and it never changes the forbidden-period digits.

**Allowing all factors of V.** We include the sieve argument since treating V as opaque would prove a weaker result. It is the one-form last-factor switch of [z84 BUDGET_MULTI](../z84/BUDGET_MULTI.md) §1.2, now with the exponents of a positive bank in an interval rather than repeated negative marks. Fix all preceding data, let `P₀→∞` and count `P₀<p≤2P₀`. For an absolute small δ>0, at least an absolute constant times

    U₀ = P₀/(M log² P₀) · (M/φ(M))²

of the primes have V squarefree with no prime factor below `P₀^δ`. Indeed off M each small prime removes one of the `r−1` prime classes since `p≡−q mod r` and `q|M`. Sieve at level `P₀^{1/3}` by the lower fundamental lemma with dimension one and BV (M fixed, so the full moduli fit eventually). The product is comparable to `(M/φ(M))/log P₀` by Mertens, since all its omitted primes divide M and the local ratios to `1−1/r` differ by `O(1/r²)`; 2 is omitted. For the squarefree removal sum `O(P₀/r²+1)` over `P₀^δ≤r≪√P₀`. Thus the constants can be absolute with onset depending on M. The number of factors of V is bounded by an absolute integer D.

A signed payment has W-exponent w of absolute value at most N times its number of used W primes. If the V-exponents are all equal, `|w|≤ηq` is impossible by (8)–(9). For nonconstant exponents list the prime factors of V in order, writing their last as Z and the product of the rest as u. For fixed u the number of possible Z is `≪_δ U₀/u`. In fact `p=4CWuZ−q` fixes Z in one class modulo `M/(4CW)` with interval length `P₀/(Mu)+O(1)≫ P₀^δ/M` for feasible u. Sieve Z and p for primality to `P₀^{δ/10}`; outside M and u there are two distinct roots, at M both forms are units, and factors of u exceed this sieve range. The upper fundamental lemma with sufficiently small fixed sieve exponent if necessary and level `P₀^{δ/2}` gives the bound by Mertens (dimension two, remainder `O(P₀^{δ/2+o(1)})` from counting the residue classes). Constants again do not grow with M after increasing the onset.

Subtract the Z-exponent from every other V-exponent using (8). Fix the exponents, S and all factors of u but one with nonzero difference. For each w the remaining prime is in at most two classes modulo q since the difference is `±1` or `±2`. With `|w|≤ηq` its harmonic sum on `[P₀^δ,3P₀]` is `O_δ(η+1/q)` by Brun–Titchmarsh and partial summation; each other prime costs `O_δ(1)`. Summing the upper bound for Z over all lengths and exponent choices therefore loses `O_{δ,C}(η+1/q)U₀` primes. Choose η small enough at the outset and q sufficiently large. Some primes remain, proving the claimed lower bound `ηq/N` on the number used. This proof varies p only for the examples. ∎

## 7. Remaining gap

The packets prepay the auxiliary congruences and can be made *after* a bounded arrival. They do not force the medium prime divisors or their positions in the odd subgroup. In particular (2) seems compatible with typical rough tails at polylogarithmic levels: the condition giving payment is a substantial joint loss, not an expected consequence of smoothness heuristics. The construction in §6 supplies corrections from arbitrarily large primes, but requires choosing their incidence before the input prime. Neither direction gives the missing correction at an arbitrary prescribed p.
