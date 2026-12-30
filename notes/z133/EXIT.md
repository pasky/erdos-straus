# EXIT — moving the final label after an arrival

## §0

Result: At each sufficiently large hard prime p, for any requested credit divisor `B≤L^21` (`L=log p`), one can select direct levels where a log-radical weight `>L^.999` from primes `≤L^1.01` at **one level** suffices for a full-credit Type II payment (§9 test 1), but such a level is expected to be extremely rare (§7).

Label: PROVED relative to the following inputs. The payment criteria **do not use abc**. The multi-level forms add no payments: (2) and (7) are the per-level miss bound (6) and its §5 analogue plus integer abc, and §9 item 2 is test 1 plus integer abc.
* §§1–5: the classical smooth explicit formula under Dirichlet GRH, the one-dimensional lower linear sieve, Mertens, CRT, Dirichlet, quadratic reciprocity and Kneser. See [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2 and [z99 LIT_UPDATE](../z99/LIT_UPDATE.md) §1, [ENDPOINT](../z99/ENDPOINT.md) (1) for the reported external Lean checks of GRH and integer abc (unrefereed; deductions not formalized). No Vojta or moving-polynomial abc assumption.
* §6: CRT, Dirichlet, reciprocity, the ordinary divisor bound, Mertens, Brun–Titchmarsh, Bombieri–Vinogradov, the fundamental lemma in dimensions one and two, [z111 BLIND](../z111/BLIND.md) §1 and [FALL](FALL.md) §8 at `8e5b3c8a8` including their inputs, not GRH or abc.
* §§8–9: Dirichlet GRH, smooth explicit formula, Mertens, PNT, one-dimensional lower linear sieve, multiplicative large sieve, CRT, reciprocity and Kneser. For the application add Ankeny's GRH least-nonresidue bound and FALL §§5–6,8 at `a7d4abc1f` including their inputs. §10 additionally uses BLIND §1 including Elsholtz–Tao Prop. 1.9's chart description, the stated FALL inputs, [z129 CHARGE](../z129/CHARGE.md) §3 for the locks and the GRH prime number theorem in progressions.

Scope: Credit requests can include the full price of the linked FALL §§5,8 arrivals. This supplies candidate levels, **not** the required weight at a prescribed prime. At one p only `O(L^.011)` levels in the §9 range can pass test 1; each such success supplies `exp(Ω(L^.999/log L))` triples. §§1–5 treat a different population with bounded credit request and fixed J. §§6 and 10 choose p last: §6 realizes a whole-debt exit with all seven periods arbitrarily late and `≫√q` distinct positive-sign arbitrarily large prime bases necessary for **every** payment at the chosen final q; §10 realizes test 1 simultaneously for a list of FALL §5 arrivals at primes with `ℓ≍log p` and all periods `>c log p`. No ES proof, exceptional-set improvement, effective onset, priority claim or external review.

Review: Internal cross-lab Opus, both ACCEPT-WITH-FIXES.
* [A](../../data/z133/xreview/REVIEW_EXIT_OPUS.md) `18f4fbca1` on `e87f2450f` (§§1–7): checked the §§1–6 identities, signs, sieve budgets, Kneser growth, abc reformulation and last-factor switch by hand, assessed the scope and replayed both §5 controls including subgroup coverage.
* [B](../../data/z133/xreview/REVIEW_EXIT_OPUSB.md) `7b6bb192e` on `a5d17cd09` (§§8–10 and added §0 text): checked both scale rows, sign and progression conditions, large sieve, growth, cardinality, multiplicity, FALL size and §10 modulus bookkeeping and order of choices, and replayed both §8 controls.
* Dependencies at their interfaces: no independent audit of FALL or BLIND proofs, CHARGE's final lock hypotheses, analytic constants, external Lean checks or priority. These review fixes, including the §5 range clarification and inline replay, were not separately audited. The FALL and review links refer to the integrated tree; the pinned sources can also be read by `git show PIN:path`.

Triage: NULL for STATUS (§§1–5,8–10: sufficient conditions and planted examples); §6 METHOD-CX for always replacing a paid positive bank by a bounded sublist, even given all the remaining factors.

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|The new prime q has `(p/q)=−1`; impossible at squares.|
|F2 numerator eight|The pivot equation uses `4x=p+tq`, and the shift pair uses 4 modulo 5. No eighth or halving assertion, in particular none at 131,241.|
|F3 composites|Primality enters reciprocity, independence of characters and reduction of the two-unit split. No assertion at 4545.|
|F4 restricted|No universal supply of a hit, in particular not of a restricted line at 409,2521,3361.|

**Comparison.** [z91 HEIGHT](../z91/HEIGHT.md) §§10–11 gives the eleven/five cascade and a linear index bound on the number of nonsplit occurrences. [z84 WORD_SIGN](../z84/WORD_SIGN.md) §§1,5 and [BUDGET_MULTI](../z84/BUDGET_MULTI.md) §§1,6 use growth by short products and program actual prime supports, including much larger anchor requirements with negative marks. Here the new steps are to **make the odd part alone sufficient at a family of translates after b is known**, and in §6 to make a positive subgroup correction genuinely indispensable even with arbitrarily late periods. No use of private factors on a different shift. Near squares are not excluded. Period avoidance concerns the charts, not all searches.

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

The payment criterion is **per level**: `log(rad(x_i)/R_Y(x_i))≥δL` for fixed δ>0 suffices by (6) without abc. Under a miss at p, (2) allows at most `1/δ+o(1)` levels in each packet with `R_Y(x_i)≤p^{1−δ}`. This count for the **full** radical already follows from abc without any miss assumption (§4). The sign of `t_i` at p is **not** prescribed; q, not necessarily every `k_i`, is a nonresidue.

Here is the arithmetic of the class. In `(ℤ/k_i)^×` put

    U_i = {u : u≡1 mod t_i, (u/q)=1}.

If the ordinary divisors of `Z_i` represent this subgroup, choose an actual `d|Z_i` with `d≡−Z_i mod k_i`. Then `a=Z_i/d` works. In particular a miss implies that the stabilizer H of the set of divisor classes of `Z_i` **does not contain** `U_i`, since the set contains 1. We bound what may happen in this latter case; there is no assertion that generation is coverage.

**Link to FALL.** In [FALL](FALL.md) §8 fix ℓ, the dyadic parameter and K. Pick any of its arrivals in either shape with minimum b greater than one; their labels and hence b are bounded in terms of those requests. Apply the packet after that choice. If the per-level criterion holds, this gives a strict third level after `H→b`, paying the entire b, in general without keeping `pH`. The previous direct levels are of order p, the new ones polylogarithmic. No conditional independence of the new divisors from the preceding parameters is needed. There is no uniformity here for the growing b of FALL §5. Section 5 below gives a different **unlinked** test using the least nonresidue itself when it is `3 mod 4`.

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

## 4. The abc form of the miss constraint

Here the choice `k_i=t_i q` matters. We cannot simply use a conjectural uniform polynomial abc estimate on varying translates. Instead use the fixed rational points `−t_1,…,−t_J` evaluated at `p/q`.

For completeness there is a rational polynomial f of some degree n taking all these points into `{0,1}`, with **all finite critical values** in `{0,1}`. First affinely scale their interval to `[0,1]`. While the image contains an interior rational `a/b`, compose with

    z ↦ z^a (1−z)^{b−a} / ((a/b)^a (1−a/b)^{b−a}).

It maps the real interval into itself, sends both endpoints to zero and this rational to one, and has only the required finite critical values by differentiation. The finite image shrinks strictly, retaining the two endpoints. The squarefree part of `f(f−1)` has degree `n+1` because the excess multiplicities sum to `deg f′=n−1`. Hence besides the indicated linear factors its squarefree part has degree `n+1−J` left.

Write `f(p/q)=A/C` by clearing a fixed common denominator and `q^n`, so `C=O_f(q^n)` with `rad C≪_f q`. The gcd of A,C is bounded in terms of f by reduction at q (q is eventually larger than the fixed leading coefficient after clearing denominators). Also `|A|≍_f p^n` as `q=p^{o(1)}`. Integer abc applied after cancellation to `A−(A−C)=C`, rearranging signs, gives

    p^{n−o(1)} ≤ rad(A C (A−C))
             ≪_f q · p^{n+1−J} · ∏_i rad(p+t_i q).

For the upper bound homogenize the remaining fixed polynomial at `(p,q)`, absorbing fixed content and denominators. For the lower bound use abc at arbitrarily small **fixed** exponent excess, then take the liminf. Only finitely many f occur at fixed B,J. Removing factors of four costs a fixed factor. Thus `∏_i rad(x_i)≥p^{J−1−o(1)}` by abc, **whether or not there is a payment**. Adding (6) proves (2). Conversely, a bound `∏_i R_Y(x_i)≤p^{J−1−δ}` forces `rad(x_i)/R_Y(x_i)≥p^{δ/J−o(1)}` somewhere. This already pays by (6) alone; the packet reformulation adds no instance to that test.

## 5. At the first change of sign, without a prescribed old debt

There is also a no-adjustment pair for **any** prime `q≡3 mod 4` with `(q/p)=−1`, `5q<p`, in particular `q=ℓ` if the least nonresidue has this parity. Use `k=q,5q` and `x_k=(p+k)/4`. At q use §1 with `D=1` and trivial t-component. At `5q`:

* If `p≡1 mod 5` then `x_{5q}≡−1 mod 5`, so the same complement move works with `D=1`.
* If `p≡−1 mod 5`, use the other orientation: a divisor of `x_{5q}` representing `−1/p mod 5q` pays in I. The target is 1 mod 5 and a square mod q, so the very same subgroup is sufficient.

In either case debt one has full credit. Both q and `5q` are nonresidues at p. As one concrete consequence, suppose q grows, `q≤L^2.9`, `P⁻((q−1)/2)>L^.17`. At `Y=L^1.16` either one of these two levels pays, or

    R_Y(x_q) R_Y(x_{5q}) ≥ p^{1−o(1)}.                                (7)

Indeed use (4), with `φ(t)` equal to 1 or 4 in the projection argument. For `s` distinct outlier primes as in (5), repeat its proof with **singletons**: while half remain they represent at least `N₁=⌈s/(2(1+Y/k))⌉` distinct multipliers by integer spacing. The same two Kneser cases, at threshold `N₁/4`, give `s N₁≪q log(2q)` and hence `s≪√((q+Y)log(2q))`. (If `s≪log(2q)` no blocks are needed.) This is `o(L/log Y)` for `q≤L^{1.99}`. For larger q use pairs as in (5), replacing N by `⌈N/(1+Y²/q)⌉` since any product class has at most `1+Y²/q` representatives. This gives `s≪((q+Y²)log(2q))^{1/3}`. Again the log weight is `o(L)` since `max(q,Y²)≤L^2.9`. Thus (6) holds per unpaid level. Now `x_{5q}−x_q=q` and the entries are coprime, giving (7) by integer abc, with no additional payment criterion. No frequency of such least nonresidues or such small tails is asserted.

**Small controls (EVIDENCE).** Trial division, including primality, and exact rational replay give `(p,q,k,x,a,G,j)=(534241,19,95,133584,759,176,8)` in the complement orientation and `(1566769,19,95,391716,36,10881,593723)` in I. The full ordinary divisor set of x contains `U_i` with `t_i=5` in both examples (enumerate each `d≤√x` dividing x and the complementary quotient). These check the maps, not an asymptotic cutoff or the leastness of q.

## 6. A real linked exit requiring arbitrarily large positive letters

This separate theorem tests whether the change of label can do more than the bounded checks of FALL §9. It does **not** realize the radical hypothesis. Fix a sufficiently large **constant** prime least nonresidue ℓ and the fixed requests of FALL §8. There are fixed opening and receiving data there, ending at an unrestricted minimum `b>1`, and arbitrarily large primes `q≡3 mod 4`. For each such q, for **any finite `T≥q` chosen afterwards**, there are arbitrarily large hard primes p with these data and the following simultaneous properties:

* All seven actual ET periods exceed T. The least nonresidue is ℓ and `(q/p)=−1`.
* The new level `k=q` pays in II with full credit `X=(p+q)/4`, `b|X`. Hence a chain of unrestricted level minima `H→b→1`. The bounded labels of FALL need not themselves pay.
* There is a specified bank W of `O(√q)` distinct primes above T dividing X to valuation one, all **positive** at p. Even using every other factor and the p slot, **every** pair `A B′|pX`, `A/B′≡−1 mod q` needs `≫√q` distinct primes of W after cancellation. Constants may depend on the fixed data but not on q,T. This tests all completions at X by the two-divisor criterion ([z84 SUMPROD_EXPAND](../z84/SUMPROD_EXPAND.md) §1). There is no such exclusion at other levels.

**Fix the arrival.** Use BLIND §1 at a sufficiently large fixed starting bound smaller than ℓ, following a path with signs positive up to ℓ and negative at ℓ. We can demand `1 mod 840` at the start since that is a fixed positive proportion of the initial square choices and BLIND's discarded fraction tends to zero. Follow an extendible path of its tree at all later primes. The proof of FALL §8 on this profinite point uses only finitely many digits for any chosen successful bounded link; alternatively approximate the path by primes using Dirichlet, apply FALL §8 and take a constant subsequence of its bounded data. The conditions needed for (3)–(4) there and its opening are finite congruences and size inequalities valid at all sufficiently large primes with those digits. Retain one link, choosing b in its standard shape. Freeze the path through a fixed prime bound U containing those finite coordinates, all primes of b, and ℓ. Increase U if needed so that BLIND permits excluding a set of density `1/4` at each subsequent prime.

Choose arbitrarily large primes q in a fixed progression `q≡−P mod 4b` where P denotes the frozen digits, prescribing enough additional digits at every prime through U so that the part C of `(P+q)/4` supported through U has fixed **finite** valuations. Here at 2 take account of the division by four. This is possible by choosing q a unit at each prime, taking one extra digit to avoid deeper cancellation, and using Dirichlet; P is frozen to the required precision. Thus `q≡3 mod 4`, `b|C`. We will arrange

    X=C W V,      W≡1 mod q,      V≡β/(4C) mod q,    p≡β mod q.        (8)

Write `h=(q−1)/2`, `N=⌈10√q⌉`. For a generator g of the squares mod q take the residues `g^j`, `j=±1,…,±N`, one prime of W in each. They are distinct for large q. The unsigned product support contains **all squares**, already from the positive indices by the interval of subset sums. Thus `−X` is represented when β is a nonsquare modulo q, giving a payment with full credit by the complement argument at q. For each prime r of W, `(r/p)=(p/r)=(−q/r)=(r/q)=+1` by (8), reciprocity, `q≡3 mod 4` and the square choice of the class of r.

**Keeping short combinations away.** Let `S` run over the finite signed ratio set of divisors of C, considered first as positive rationals. Write s for the signed exponent of V when used as a whole and t for the signed exponent of p. For a sufficiently small fixed `η>0`, choose g and the nonsquare β so that for every `s,t∈{−1,0,1}` and every S,

    g^w ≠ −S⁻¹ (4C)^s β^{−s−t} mod q       for |w|≤ηq.                (9)

For `s+t=0` each target is a fixed negative rational, never 1 over the rationals. Ignore nonsquares; for a target that is square its order d goes to infinity along the relevant q since each fixed power equalling 1 modulo q excludes all sufficiently large q unless the rational is `−1`, which is not square here. For a uniformly chosen generator the discrete exponent divided by h is uniform on the reduced fractions of denominator d modulo 1 (units mod h surject onto units mod d). By inclusion–exclusion the fraction in the forbidden arc is `O(η)+O(τ(d)/φ(d))=O(η)+o(1)`. A union bound fixes g. With `s+t≠0` each w rules out at most two β per target, so we lose `O_C(ηq)+O_C(1)` digits. These estimates allow both choices in (9), even requiring that β be available at the next step of the BLIND tree at q.

Indeed after U continue that tree through T, excluding `p≡−q mod r` for every prime `U<r≤T`, `r≠q`, and choosing β as above at q. Retain digits sufficient for every period through T and the valuation conditions through U. Thus no prime in `(U,T]` divides X. Choose the `2N` distinct primes of W above T by Dirichlet with the indicated residues at q, and fix `p≡−q` at each to valuation exactly one in `p+q`. All this is one fixed progression `p≡a mod M`, with `4CW|M`, `rad(M)|M/(4CW)` by taking spare digits. V is integral and a unit at every prime of M. This realizes (8), and it never changes the forbidden-period digits.

**Allowing all factors of V.** We include the sieve argument since treating V as opaque would prove a weaker result. It is the one-form last-factor switch of [z84 BUDGET_MULTI](../z84/BUDGET_MULTI.md) §1.2, now with the exponents of a positive bank in an interval rather than repeated negative marks. Fix all preceding data, let `P₀→∞` and count `P₀<p≤2P₀`. For an absolute small δ>0, at least an absolute constant times

    U₀ = P₀/(M log² P₀) · (M/φ(M))²

of the primes have V squarefree with no prime factor below `P₀^δ`. Indeed off M each small prime removes one of the `r−1` prime classes since `p≡−q mod r` and `q|M`. Sieve at level `P₀^{1/3}` by the lower fundamental lemma with dimension one and BV (M fixed, so the full moduli fit eventually). The product is comparable to `(M/φ(M))/log P₀` by Mertens, since all its omitted primes divide M and the local ratios to `1−1/r` differ by `O(1/r²)`; 2 is omitted. For the squarefree removal sum `O(P₀/r²+1)` over `P₀^δ≤r≪√P₀`. Thus the constants can be absolute with onset depending on M. The number of factors of V is bounded by an absolute integer D.

A signed payment has W-exponent w of absolute value at most N times its number of used W primes. If the V-exponents are all equal, `|w|≤ηq` is impossible by (8)–(9). For nonconstant exponents list the prime factors of V in order, writing their last as Z and the product of the rest as u. For fixed u the number of possible Z is `≪_δ U₀/u`. In fact `p=4CWuZ−q` fixes Z in one class modulo `M/(4CW)` with interval length `P₀/(Mu)+O(1)≫ P₀^δ/M` for feasible u. Sieve Z and p for primality to `P₀^{δ/10}`; outside M and u there are two distinct roots, at M both forms are units, and factors of u exceed this sieve range. The upper fundamental lemma with sufficiently small fixed sieve exponent if necessary and level `P₀^{δ/2}` gives the bound by Mertens (dimension two, remainder `O(P₀^{δ/2+o(1)})` from counting the residue classes). Constants again do not grow with M after increasing the onset.

Subtract the Z-exponent from every other V-exponent using (8). Fix the exponents, S and all factors of u but one with nonzero difference. For each w the remaining prime is in at most two classes modulo q since the difference is `±1` or `±2`. With `|w|≤ηq` its harmonic sum on `[P₀^δ,3P₀]` is `O_δ(η+1/q)` by Brun–Titchmarsh and partial summation; each other prime costs `O_δ(1)`. Summing the upper bound for Z over all lengths and exponent choices therefore loses `O_{δ,C}(η+1/q)U₀` primes. Choose η small enough at the outset and q sufficiently large. Some primes remain, proving the claimed lower bound `ηq/N` on the number used. This proof varies p only for the examples. ∎

## 7. Remaining gap

The packets prepay the auxiliary congruences after a bounded arrival (§§1–5), or even after a growing one (§§8–9). They do not force the prime divisors or their positions in the odd subgroup. The realizations in §§6 and 10 choose incidence before the input prime, not at an arbitrary prescribed p.

**Expected rarity (heuristic).** In a random prime-residue model for one direct level, with independent divisibility probabilities at most `1/(r−1)` for odd primes r, the log of the exponential moment at `1/2` of the small-prime log weight is `O(1+∑_{r≤Y}(√r−1)/(r−1))=O(√Y)`, allowing the prime 2 separately. At `Y=L^1.01` this gives probability `≤exp(−L^.999/2+O(L^.505))` for §9 test 1. Even summed over **all** `≤L^49` levels the expected count tends to zero; the deterministic `O(L^.011)` ceiling in §9 does not reflect this typical scale. The two-level hypothesis needs weight at least `(δ/2−o(1))L` somewhere by abc, rarer still. These model estimates are not a law for a specified p or independent predictions across levels.

## 8. Extension to growing arrivals: sample the multiplier after the sign pattern

Here the incoming datum is **any** integer `1≤B≤L^a`, depending arbitrarily on p. Use either row; j counts letters in the growth argument, not the quotient in §1.

    a        Q          j
    .45      L^2.98      2
    21       L^48.5     48

For every sufficiently large hard p we construct a prime `t≡1 mod 4`, `t≤2L^.0002`, a positive `D≤L^.011`, and a reduced progression `v mod M` satisfying (3), `v≡3 mod 4`, `4|M`, `M≤L^{a+.011}`. For every prime `q` in the progression with

    Q<q<2Q,    (p/q)=−1,      P⁻((q−1)/2)>L^.012,                      (10)

put `k=tq`, `x=(p+k)/4`. Then

    B|x,     D|x,     Z=x/D≡−1 mod t,      (Z/q)=−1,                 (11)

with `≫Q/(M (log L)²)` such q. This is a new selection, not an extrapolation of §1 as B grows. The two payoff conditions in §9 are uniform in B, including the choice of B after earlier level data. The construction permits a small multiplier whose sign at p is unknown **when its allowed classes are specified**.

**Initial prime.** Let ℓ denote the least nonresidue. Put

    e=ℓ, T=L^.0002       if ℓ≤L^.00002;
    e=1, T=L^.00001      otherwise.

If `e>1`, choose one common reduced progression `1 mod 4`, nonsquare mod e, avoiding `−p mod e`, of modulus `4e`; otherwise use `1 mod 4`. In either case `e≤T^.1`. There are

    ≫ T/(e log² T)

primes t in `(T,2T]` in that class, coprime to B, with `t≢−p mod l` at every odd prime `l|B`. In fact exclude the one class at each such `l≤T^.1` outside `4e`. Use the lower linear sieve, densities `1/(l−1)` with dimension at most one, level `T^.3`, and GRH at moduli `4ed`, `d≤T^.3`. The log-weighted main term on a d-intersection is `T/(φ(4e)φ(d))` and error `O(√T log² T)`, so the sum of errors is negligible. The surviving product is `≫1/log T`. Larger l cost `O((log L)(T/(e T^.1)+1))` integers by CRT, and prime divisors of B cost `O(log L)`. This is negligible for either T. In the case `e=1`, all these t are below ℓ, so have positive sign.

**The two fresh factors.** Take `R=L^.005` and primes `r≡1 mod 4` in `(R,2R]` not dividing B. Some sign σ at p occurs on a set A of `N≫R/log R` of them by the fixed-AP PNT. For one of the eligible t we have

    ∑_{λ≠1 mod t} |∑_{r∈A} λ(r)|² = o(N²).                           (12)

Indeed the multiplicative large sieve bounds the sum over all those t by `O((R+T²)N)` since all nonprincipal characters at a prime are primitive. Divide by the preceding count of t, noting `e≤T^.1` and `T²=o(R)`. This argument needs **no** distribution of the sign at p on one progression at scale R. By orthogonality the sum of squared deviations of the residue counts from `N/(t−1)` is `o(N²/t)`. Hence all but `o(t)` unit classes have at least two representatives.

Set `e′=1` if `(p/t)=1`, `e′=e` otherwise. As in §2, `−p/(4e′)` is square mod t. Choose distinct `r,s∈A` with

    rs≡−p/(4e′) mod t,      (r/t)=(s/t)=−σ;

this is possible since the required product pairs up the classes of this sign and only `o(t)` classes are unusable. Put `D=e′rs`, `M=lcm(4B,e)rs`, `v≡−p/t mod M`. By construction and reciprocity as in §2, (3) and (11) hold. In particular at r and s the digit v is nonsquare, not merely a unit; at e if present, `−v` is square. The possible overlap `e|B` is harmless. We have `M≪L^(a+.00002+.01)` and `D≪L^(.00002+.01)`.

**Arithmetic controls (EVIDENCE).** With `e=B=11,t=13,(r,s)=(5,37),M=8140,q=2903,k=37739`, the two rows `(p,D,Z)=(6590700481,185,8906403),(31948281961,2035,3924855)` check both adjustment choices at `σ=+1`. Trial division for primality and Euler's criterion give `(p/t)=+1,−1` respectively, `p≡1 (840)`, `p≡2 (11)`, the indicated class of q, the two fresh signs and (11). The §1 identity with `a=Z` holds by exact rational arithmetic (`(Z+1)/k=236,104` respectively). These test only the adjustment and decoding formulas, not the sizes, (12), (10)'s supply or a forced bank.

**Many simultaneous q.** Repeat the smoothed sieve of §3 with Q as in (10), level `L^.026` on `q−1` and sieve cutoff `L^.012`. The error on each intersection is `O(√Q L)` uniformly: the progression and twist conductors are at most `p M L^.026`, and the sum of absolute projection coefficients is at most one. Thus summed errors are `O(√Q L^1.026)` against a sifted main term `≫Q/(M log L)` (`2.516<2.519` and `25.276<27.489` for the two exponent comparisons). Removing the weights proves the count. Here, and in the example below, any fixed nonnegative nonzero smooth test supported **strictly inside** `(1,2)` suffices.

## 9. One payment test and its two-level abc corollary

Now put `Y=L^1.01` at the actual levels in §8.

1. If at **one** such level the distinct primes `r≤Y` dividing x have sum of logs `>L^.999`, then the §1 Type II exit works with **credit x**. The correcting divisor of Z may be taken to be a squarefree product of the available primes through Y. In fact one can use **any prescribed sublist** of these distinct primes whose sum of logs passes the threshold, removing those dividing D. The remaining whole cofactor is usable without factoring it.
2. **Corollary of 1 and integer abc, not a second payment mechanism.** For any two distinct such levels giving `x,x′`, if `R_Y(x) R_Y(x′) ≤ p^{1−δ}` for fixed δ>0, test 1 holds at one or both once p is large enough in terms of δ. The credit requests can even be different at the two levels; each payment covers its own request.

To prove 1 let H stabilize the ordinary subset products of the sublist after deleting the primes of D. If H contains `U={u≡1 mod t, (u/q)=1}` inside the group at k, pay by (11) and §1. Otherwise the projection argument of §3 is still valid, since `φ(t)<L^.012`. The analogue of (4) gives an upper bound

    O(Y/L^.012 + √Y log²(qY)) = O(L^.998)

for the log weight in H. Use the proof of (5) on this sublist with **its own** stabilizer, growing by j-prime products at a time (as in z84 WORD_SIGN §1). Indeed `Y^j<q` in both rows (`48·1.01=48.48`). With s outliers one replaces N there by `binom(⌊s/2⌋,j)≫_j s^j` when s is sufficiently large, and each block uses `O_j(log(2k))` letters. The same two Kneser bounds give `s≪_j(k log(2k))^{1/(j+1)}`. Thus the outlier log weight is `o(L^.998)` since `2.981/3,48.501/49<.998`. Removing primes of D costs `O(log L)`. This contradicts the hypothesis. All constants are uniform. To prove 2, were both tests for full-credit payment unsuccessful, the log weights of the small primes would each be `≤L^.999` by 1. But `0<|x−x′|≪L^48.501`, so applying integer abc after removing the gcd (at most this difference) gives `rad(x)rad(x′)≥p^{1−o(1)}`. This proves 2. In fact the two-level condition forces the one-level condition somewhere, since by abc the two small log weights must then sum to `≥(δ−o(1))L`.

**Significance: very few possible successes, many triples at one.** Among **all** direct `k≤L^48.501` at p, at most `O(L^.011)` can pass the weight threshold of 1, even allowing all choices of B. Indeed any two x's have gcd dividing the nonzero difference, so the common weight is `O(log L)`. Taking just `⌈3L^.011⌉` successes would give union weight at least `3L^1.01−O(L^.022 log L)`, impossible by PNT. Thus the number of q supplied in §8 cannot by itself force even one good q; this cardinality bound does not discard the possibility of a single one.

Conversely at a success as in 1 take a sublist above threshold and cut it in half by log weight after deleting primes of D. The two parts have weight `≫L^.999` as each item costs only `O(log L)`. Each has subset support containing U by the same proof since the actual miss bound was `O(L^.998)`. Among the `2^n` subsets of the first part with n letters at least `2^{n−2φ(t)+1}` have product in U. Indeed project to the group modulo U of size `2φ(t)` and include successive letters independently with probability one half. Whenever support does not grow its least positive atom cannot shrink, and on growth it can at most halve, with at most `2φ(t)−1` growths. The identity remains present. For every such subset the second part supplies a correction to `−Z`, giving a different divisor and a different `a` in §1. The largest denominator `p x (a+1)/k` distinguishes even unordered triples. Since `n≫L^.999/log L` this proves the multiplicity in §0. Compare the unused-subset argument of z84 WORD_SIGN §1. The profile is quite strong even for generating a **single** solution.

**Use after FALL.** In FALL §5 with ℓ growing, `H,b≤ℓ^{5+o(1)}` in the linked version. Ankeny's GRH bound `ℓ≪L²` therefore permits even `B=Hb≤L^{20+o(1)}` in the second row, absorbing the prior **price**. For any fixed ε>0, in the first row `ℓ≤L^{.09−ε}` permits `B=b`; `ℓ≤L^{.045−ε}` permits `B=Hb`. For the standalone arrival of that section `B=b` works in the first row through `ℓ≤L^{.45−ε}`. Bounded ℓ with fixed requests in FALL §8 is already covered. The new direct denominator is different since the old level was `p^{1−o(1)}`. Both new p-slots are `≫p²/k`: indeed `G j=(x+G)/k` in §1. So the old slot `pH` is released. This is **not** a retained-slot shortening as in [z132 HINGE](../z132/HINGE.md) §6. The test does not claim existence of large small-prime weight at these levels.

## 10. Simultaneous realization with a growing least nonresidue

For arbitrarily large hard primes p, `ℓ≍L`, one can first take the actual linked FALL §5 data with one common pair of labels. **For each** b on the lists in both shapes there one can then take a different level from (10)–(11) paying even `B=Hb`, **by test 1**. The sublists may consist entirely of primes positive at p, all `>L`. The seven ET periods at these same p all exceed `cL` for an absolute `c>0`. This is separate from §6: no assertion that a large number of the positive letters is necessary. It verifies nonvacuity of the one-level profile, not the two-rough-tail condition.

Take a parameter `L₀→∞` and any prime `L₀/100<ℓ<L₀/50`. Use the BLIND tree as in §6, starting with `1 mod 840` and prescribing positive signs below ℓ, negative at ℓ. Put `F₀=⌊L₀/20⌋`. Freeze all digits through the maximum powers of each prime not exceeding `F₀`, i.e. modulo `lcm(1,…,F₀)`. This excludes every seven-chart period through `F₀`. For an arbitrarily large auxiliary prime in this class, apply FALL §§5–6 in its **linked** version with dyadic parameter 1. Retain all the selected b in both shapes (at least `exp(600√(log ℓ))` in each). Their number is `L₀^{o(1)}`: they are representatives in `(0,m)` of unit square roots of `−4pg mod m` for the common odd m and g in FALL, hence at most `2^{ω(m)}` by CRT and Hensel. Refine the class at the auxiliary prime by including its digits modulo the two labels n,m, `ℓ²`, and every `4B` with `B=Hb`. These extra moduli cost `L₀^{o(1)}` in log since `B≤L₀^{10+o(1)}`. These same auxiliary data work at any prime in the refined class sufficiently large for the direct level inequalities: the root congruences, prescribed valuations and the least nonresidue persist. The gcd identities at both levels use those roots and primality; e.g. `nV₀=p+dH²` and `mV₁=p+(H/g)b²` force `(V₀,H)=(V₁,b)=1`. All the retained sizes besides the varying direct levels and their x's and cofactors are polynomial in ℓ, so the [CHARGE](../z129/CHARGE.md) §3 strict lock inequalities hold uniformly at `p∈(exp L₀,2 exp L₀]`. No upper bound on the auxiliary prime is required.

For each b run the choice of t,r,s in the **second** row of §8 with parameter `L₀`. All primes under consideration for those three roles are below ℓ (so σ is positive), and the class tests on p are frozen: they use only t and primes of B. Here `M=4Brs`, so `v` is fixed. Choose one prime q per b, distinct across the list, in its class meeting (10) **except for the sign**, with all scales given by `L₀` and the dyad restricted to `(1.2Q,1.8Q)`. The supply in each class dwarfs the list length, and distinct q force distinct k by the sizes. We may use the stronger roughness cutoff `2L₀^.012`. This follows by the same sieve omitting the p-character, with `.026/.012>2`. Prescribe p in any nonsquare class modulo q. Thus for the final p all strict range restrictions in §8 hold (choose t,r,s also in interior dyads); `L=L₀+O(1)`. To see directly that one can use this choice of multiplier in §8, note that the proof there works with all such pairs satisfying the displayed signs and product, whether or not selected by (12).

Per b choose `⌈2 L₀^.999⌉` distinct primes z in `(Y₀/2,3Y₀/4)`, `Y₀=L₀^1.01`, with `(−tq/z)=1`, and prescribe `p≡−tq mod z`. Use disjoint sets: by GRH for this nonprincipal quadratic character of conductor `≤4tq`, and PNT, the available count `≫Y₀/log Y₀` per b dominates even the total number `L₀^{.999+o(1)}` requested. Omit the primes of nm and of every B at a cost `L₀^{o(1)}`; the chosen primes exceed L eventually, so these digits are all new. Each is positive at p by reciprocity and divides `x=(p+tq)/4`. The sum of logs is `>L^.999`.

The full modulus of these p prescriptions has log `≤(.05+o(1))L₀`: the first lcm by PNT, all q by size and list length, and the extra primes cost `L₀^{.999+o(1)}=o(L₀)`. The class is reduced, so the GRH prime number theorem in progressions gives primes on the requested dyad (the error `O(exp(L₀/2)L₀²)` in log weight is negligible). This realizes all the assertions, e.g. with `c=1/25`. We designed the joint support **before** drawing the final p. This does not predict the existence of even one such heavy support at a specified p.

## Replay of the four arithmetic controls (§§5,8; EVIDENCE only)

```sh
(ulimit -v 850000; timeout 12 uv run --offline --no-project python -B - <<'PY'
from fractions import Fraction
from math import isqrt, lcm

def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n)+1))

def chi(a, p):
    assert prime(p) and a % p
    return 1 if pow(a, (p-1)//2, p) == 1 else -1

def check(p, k, x, a, G, j, type_I=False):
    assert prime(p) and 4*x == p+k and a*G == x
    assert k*j == (p if type_I else 1)*a+1
    den = (x, p*x*j, G*j*(1 if type_I else p))
    assert sum(Fraction(1,n) for n in den) == Fraction(4,p)

for p,x,a,G,j,I in [(534241,133584,759,176,8,False),
                     (1566769,391716,36,10881,593723,True)]:
    check(p,95,x,a,G,j,I)
    assert chi(19,p) == -1 and p % 5 == (4 if I else 1)
    U = {d for d in range(1,95,5) if d % 19 and chi(d,19) == 1}
    S = {v % 95 for d in range(1,isqrt(x)+1) if x % d == 0 for v in (d,x//d)}
    assert U <= S

e = B = 11
t,r,s,q = 13,5,37,2903
M = lcm(4*B,e)*r*s
for p,D,Z,j in [(6590700481,185,8906403,236),(31948281961,2035,3924855,104)]:
    check(p,t*q,D*Z,Z,D,j)
    assert p % 840 == 1 and p % e == 2 and chi(p,e) == chi(t,e) == -1
    assert D == r*s*(1 if chi(p,t) == 1 else e)
    assert chi(r,t) == chi(s,t) == -1 and chi(p,r) == chi(p,s) == 1
    assert M == 8140 and (t*q+p) % M == 0 and all(q % l != 1 for l in (e,r,s))
    assert D*Z % B == 0 and Z % t == t-1 and chi(Z,q) == chi(p,q) == -1
print('Four controls passed')
PY
)
```
