# FREESLOT — changing both denominators on a quadratic arrival

## §0

Result: A strict special case of the Elsholtz–Tao Type II test gives **credit exactly b** with both integral slots changed (§1), and in the ranges below large overlap with the incoming quadratic forces that test or is excluded (§§2,4).

Label: §§1–4 PROVED elementary (classical divisor bound, CRT, Mertens and Euler products); unrestricted starts relative to [CHARGE](../z129/CHARGE.md) §3, §3's example relative to Dirichlet and CHARGE §3. No new ES criterion or external priority claim.

Scope: Put `L=log P`. For `L^1000≤X≤P^.06`, outside `O(P X^−.05)` primes `P<p≤2P`, `p≡1 (4)`, consider transfers from (2) changing both integral slots, **crediting b in full**, with `X<b≤2X`, `g,h≤X^.005`. Overlap `≥√X` with `M=b²+4gp` on the direct label excludes I and forces (3) in II, in particular `16g|b`, not just `4g|b`. The second label in II gives the same implication; third-label overlap in II is excluded for `h=1` and squarefree g. No effective onset: already the nonempty large-X range requires `log p≳2·10⁵`. No fixed-p exclusion or supply, or exclusion at smaller overlap or a changed debt. Minima are unrestricted over both types and all lifts and credits at a specified direct level, never over levels.

Result (§5): At almost all primes in `1,121,169,289,361,529 mod 840`, a CRT-selected subfamily of CUT-shape first-arrow incidences (`X=L^1000`, `16gD²E|b`, `L⁹<t≤L¹⁰`, `40X<m≤60X`) gives at least `L^(1−ε)` distinct exits b separately for the old label dividing k or n, for every fixed `0<ε<1`.

Label (§5): PROVED relative to §1 and CHARGE §3, CRT, Chebyshev, Markov, Cauchy–Schwarz, PNT in fixed progressions, Mertens, Brun–Titchmarsh, Siegel–Walfisz and Bombieri–Vinogradov. Exceptions `O_ε(P L^(−1−ε/2+o(1)))`, ineffective. Not a result on CUT's retained arrivals; this almost-all supply uses neither GRH nor Hughes and does not replace CUT's GRH/Hughes every-p dichotomy.

Review: Independent hostile cross-lab Claude Opus, all **ACCEPT-WITH-FIXES**. The links give exact exclusions and replay ranges. The following fixes were not separately re-audited; none of the reviews reproved CHARGE §3, tested the asymptotic bounds numerically or checked external priority.

* [A](../../data/z133/xreview/REVIEW_FREESLOT_OPUS.md) `363460305` on `aa71c0fd3`: §§1–3 by hand, CHARGE lock interface, ET containment and screens. Replay: 388,700 lifts (`p<2000`, representatives below k), 59 receiver instances, square and numerator-eight controls, two §3 probable-prime examples including the lock inequalities, not direct minimum searches.
* [B](../../data/z133/xreview/REVIEW_FREESLOT_OPUSB.md) `9de713766` on `b1e4c34df`: §4 and its §§0–2 interface, not a fresh §§1–3 audit. Replay: 27,986 lifts (`p<5000`, `h≤3`), both rows' congruences, reduction, zero cases and bounded prime-power root and gcd-sum checks.
* [C](../../data/z133/xreview/REVIEW_FREESLOT_OPUSC.md) `15e233438` on `4c553b01c`: §5, including moments, transfer, rate and comparison to CUT's shape, plus the changed §0 and §1 interfaces, not §§2,4 or CUT's internal supply proof. Replay: three §3 primes, 400 toy §5 chains (200 per placement; identities and slot changes, not numerical minima) and 8/131, 8/241.

Triage: BARRIER-SCOPED (reusing the incoming quadratic); NULL for the distribution family.

STATUS delta: none.

|Screen|Check|
|---|---|
|F1 odd squares|The receiver requires `n≡−1 mod 4b` dividing `p+4b·(b/(16g))` with `b/(16g)|b`. At `p=s²`, `s²≡−g(8a)² mod n`, `a=b/(16g)`, with `(n,2b)=1` and hence `(n,s)=1`. But `(−g/n)=−1` by reciprocity since `n≡−1 mod 4b` and `16g` divides b.|
|F2 numerator eight|The stronger payment (3) would even pay `64g/p` by cancelling `16g` from all slots, hence would imply `8/p`. This cannot happen at 131 or 241 (131 outside the prime class); no 4-specific supply.|
|F3 composites|Prime p yields `(k,x)=1` and the unit cancellations below. No claim at 4545.|
|F4 restricted|No universal supply or restricted-family prediction at 409,2521,3361. The transfer is Type II, not required to be ★ or to have a prime label.|

All transfer algebra fixes p, including near squares. The counts **vary** p to test a proposed universal strategy, not to infer the required tied divisor at any given p. Compare [FREE](../z131/FREE.md) §§1–3: that fixed-p deletion is over certain odd arrivals, whereas the count here allows the actual even arrivals, arbitrary direct credit decompositions paying b, and much smaller overlap. We release both slots, not the credit requirement. The equal-slot obstructions of [ISLAND](../z132/ISLAND.md) and [LAST](../z132/LAST.md) do not imply this restriction and are not bypassed on their particular populations by any supply theorem here.

## 1. Receiver at the prescribed prime

Take a prime `p≡1 (4)`. Write a direct lift at `k≡3 (4)`, `0<k<p`, as

    x=(p+k)/4=G a v,    u₀=a h,    (v,h)=1,
    k|T+4G u₀²,         credit Ga,    debt h,     T=p (II) or 1 (I).

All parameters are positive integers. Equivalently `k c=v+αa h²`, with `α=p/T`. This gives the three denominators

    x,    p G a c,    (p/α)G v c/h²,                                  (1)

by substitution in `4/p`. The c is integral by multiplying the k test by v, using `4x≡p` and cancelling T. Thus `(h,k)=1`. At II the second denominator equals `p(n+1)/4`, `n=(p+4G u₀²)/k`.

**Input.** An unpaid arrival of exact debt b. For the main application take the II arrival of [CUT](../z132/CUT.md) (2) or [CHARGE](../z129/CHARGE.md) (4):

    M=b²+4gp,     m|M,   H=(m+1)/4,   g|H,
    k₀=(p+4H² b²/g)/m,   x₀=H V,    mV=p+(H/g)b²,                     (2)

with `1<b≤p^.061`, `H≤p^.07`, `g` squarefree and `m≡3 (4)`. The label m can be selected before any paid test. Then `k₀` is integral by `4H≡1 mod m`, direct for large p, `(b,V)=1`, and the lift `G=g,u₀=(H/g)b` has `(credit,debt)=(H,b)` and second denominator `pH`. This **is** the unrestricted minimum at `k₀` for large p: use CHARGE §3 with `R=H² b²/g≤p^.262`, `x₀/k₀≤m/2≪p^.07`, `k₀≫p^.93`. Its larger inequality has left side `O(p^(.14+.524+.244))=O(p^.908)`. The third denominator `p g V c/b²` is nonintegral: `(b,c)=1` by `k₀ c=V+(H/g)b²` and `(b,V)=1`, so `(b,pVc)=1` while `b²∤g`. We do not require a transition into (2); when supplied the preceding history may be kept. Here and below a strict move requires divisibility of the new credit by the old debt, not by the old credit.

**Acceptance, before choosing k.** Require

    16g|b,     N=M/(4g)=p+b²/(4g),
    n|N,      n≡−1 mod 4b,          n≠m.                                (3)

Equivalently the divisor `N/n` has residue `−p mod 4b` since `N≡p mod 4b` and p is a unit. Either orientation of a supplied factorization may be used. Then take

    k=N/n,   x=(p+k)/4,   G=16g,   u₀=a=b/(16g),   v=x/b.

Indeed `k≡−p mod 4b`, `0<k<p` by size, `G a²=b²/(16g)` and `k|p+4G a²`. This II payment has **credit exactly b**, debt 1 and `c=(n+1)/(4b)`. Allowing nonsquarefree G matters: reducing the coefficient to g first would give the visibly smaller base credit `b/4`. The old `x₀` cannot occur by its unrestricted minimum and `x₀<p`; `pH` is neither new p-slot since `n≠m` and `16g v c≫p/b>H`. Thus both old integral denominators really change. For other arrivals with the same b the calculation of the payment needs only (3) without `n≠m`; slot inequalities would have to be checked separately.

The payment is very special: cancelling `16g` gives `64g/p=1/(av)+1/(pac)+1/(pvc)`, with `64g a v c=p c+a+v`. This is a receiver condition on actual divisors of **one** integer, not a way to realize them. In fact (3) implies the classical Elsholtz–Tao Type II test of [MICRO](../z131/MICRO.md) §5: on the same `N=p+4g(b/(4g))²` that test needs only `4g|b` and `n≡−1 mod b`. Our stricter hypothesis is not a new sufficient criterion for ES; the addition is credit exactly b with the slot change. Next we test whether the extra factor four or the allocation in (3) can be evaded while still using a factor of M.

## 2. A converse with no restriction on the other factors of k

Let `L=log P`, `L^1000≤X≤P^.06`, all sufficiently large. Except at `O(P X^−.05)` primes `P<p≤2P`, `p≡1 (4)`, the following holds simultaneously for **all** integers

    X<b≤2X,   g,h≤X^.005,    g,h≥1,

and all direct lifts of debt h at k with

    b|Ga,           j=(k,b²+4gp) ≥ √X.                                (4)

There is no I lift of this description. Every such II lift satisfies

    16g|b,     G a²h²=b²/(16g),     k|N,       N/k≡−1 mod 4b.           (5)

In particular the direct level **already pays** by the allocation of §1, even if the lift was not assumed to be minimizing. When b comes from (2) and the lift changes both slots, its second denominator forces `N/k≠m` as well. Conversely (3) suffices even without (4); for the equivalence *within* (4) additionally impose `N/n≥√X`.

No bound on the new G, the ratio `Ga/b`, the quotient c or the unfunded factor v. For example, taking `X=(log(2P))^1000` the exception count is `O(P/L^50)`; at a power scale it saves a power of P. One can cover the moving dyads in CUT or HUB by boundedly many fixed dyads, with harmless constant factors at the endpoints in the proof. Only the arithmetic inputs (2), (4) matter, not the process of selecting them.

**Proof.** Split the divisibility of the credit by writing

    b=b₁ b₂,     a=b₁ t,     G=b₂ u,     x=b₁ b₂ t u v ≍ P.

Such an allocation exists prime by prime, without coprimality hypotheses. Since `(k,x)=1`, all five factors of x are units at k and `(j,b)=1`. Thus `(j,g)=1` by `j|b²+4gp`, and `(j,2h)=1` by oddness of k and `(h,k)=1`. The crucial two tests in II are

    k | b₁ t h²+v,              j | b₂−16g u t² h²                     (6a)

Indeed `p≡−4G a²h² mod k`; substitute in M and cancel `b₁² b₂` modulo j. A zero second dividend gives (5) immediately, using `b|x` for the final congruence. We count only its nonzero case.

In I we have

    k | 1+4b₁² b₂ u t² h²,        j | 4g v−b₁³ b₂² t h²,
    j | b₁⁴ b₂³ h² + 64 g² u v².                                      (6b)

The middle divisibility comes from `k|v+p a h²`; square the resulting congruence for t and substitute in the first to obtain the last. A zero middle dividend fixes `v≥b²/(4g)` after fixing the other four factors. We count this case as exceptional too.

**Unweighted five-tuples.** Fix g,h and use dyadic boxes of product `≍P` (at most `O(L⁵)` boxes). In II choose as free variable the larger-scale one of `b₁,b₂`, so its scale is `≫√X`. In I choose the largest-scale one of `t,u,v`, of scale `≫(P/X)^{1/3}≫√X`. For the zero middle dividend in I, whether or not v is this choice, specifying v uniquely costs only `O(Pg/X²)` tuples per box. In the remaining cases there are two conditions:

* A nonzero integer Δ independent of the free variable is divisible by j. For II take the *other* dividend of (6a), i.e. the one not containing the free variable. For I with free variable `t,u,v`, take respectively the last, middle, first dividend of (6b).
* For any divisor d of j, the free variable is specified in one class modulo d by the remaining congruence. Use the middle test for t or v in I, the first for u.

If j has a prime factor exceeding `√X`, fix all other variables. The nonzero Δ of size `P^{O(1)}` gives `O(L)` possible primes, so this costs `O(P L/√X)` tuples per box, including rounding. Otherwise j has a divisor `√X≤d≤X` by multiplying successive prime factors. If all variables from `t,u,v` appearing in Δ have dyadic scales below X then `|Δ|≤X^{O(1)}` since `b₁,b₂≤2X`; the divisor bound gives `X^o(1)` possible d, sufficient. Otherwise choose a variable from `t,u,v` appearing in Δ with scale `W≥X`, and count this variable and the free variable together at each d. With the rest fixed, `d|Δ` gives at most `2^{ω(d)}` classes for that variable: the equation is linear or a unit square-root test at odd d. Thus the proportion in the box is

    ≪ X^−1/2 ∑_{d≤X} 2^{ω(d)}/d ≪ X^−1/2 L²,

using `W≥d` for rounding in this variable. In total at most `P L⁷ X^(−1/2+o(1))` tuples remain for fixed g,h, absorbing absolute constants into the o(1).

**Counting possible k.** Each tuple gives at most `τ(Q)` choices for k, with `Q=b₁ t h²+v` in II, `Q=1+4 b₁² b₂ u t² h²` in I. In II keep only the divisor count of the part of Q prime to `2b₁ b₂ u t v h`, which still includes k. Denote the resulting count in either type by A. We show

    ∑ A^(3/2) ≪ P L^133 X^o(1)                                       (7)

over all tuples at fixed g,h; this does not use (4). In II average over the larger-scale variable of `t,v`, and in I the larger-scale one of `u,t`; write W for its dyadic scale. If `W≤X^100`, then `Q≤X^{O(1)}` and the divisor bound suffices. Otherwise `Q≤W^3.1` for large X. Drop prime occurrences larger than `W^.1` (at most 31, costing only an absolute factor in divisor counts). Partition the remaining eligible prime powers, as lists of occurrences, greedily into blocks of product ≤W. Every closed block except possibly the last has product `>W^.9`, so there are at most four blocks. By submultiplicativity of τ, the block with largest divisor count gives

    A^(3/2) ≪ ∑_{d≤W, d|Q, eligible} τ(d)^6.

For d eligible the possible values of the averaged variable are in at most `2^{ω(d)}` classes, again by a linear or unit square-root test (in I, Q itself is prime to all its nonconstant monomial factors and 2). The mean is at most

    ≪ ∑_{d≤W} 2^{ω(d)} τ(d)^6/d ≪ L^128,

by the Euler product, since the prime coefficient is 128 and higher prime powers are summable. This proves (7) by the box count, padding to full boxes where necessary.

Hölder with (7) bounds the count including k, hence p, by

    ≪ P L^91 X^(−1/6+o(1))

per g,h. Summing costs `≤X^.01`, and `L^91≤X^.091` gives the stated result. ∎

## 3. Meaning for the last move

For `L^1000≤X≤P^.06`, `X<b≤2X`, `g,h≤X^.005`, outside `O(P X^−.05)` primes in §2, at `16g∤b` the receiving label k cannot share a factor `≥√X` with M, regardless of type, if it credits b in full. This does not cover all (2)-arrivals: for example `g>b^.005`, `b<L^1000` or `2P^.06<b≤p^.061` are outside the converse. At `16g|b`, allowing arbitrary other factors of k under this overlap and a small non-unit debt has led back to the **exact** moving divisor class (3), not a proper quotient test. The step beyond a slot-retention argument in this count is splitting b across G and a in (6a), then using that one congruence forgets the larger piece while the other recovers it. This is not a step beyond B2 for existence: (3) still lacks a lower bound. No claim about arbitrary new labels with smaller overlap, or payments at which b is not required in the credit.

**Nonempty test (relative to Dirichlet).** For any fixed `b>1` divisible by 16 and congruent to `2,1,1,2` modulo `3,5,7,11` respectively, put `g=1, H=2b+1, m=8b+3, n=12b−1`. Prescribe primes

    p≡1 mod 840,   p≡−b²/4 mod mn,    p≡−4H² mod 11.

Indeed `3m−2n=11`; m and n are units at `2,3,5,7,11`, with `(m n,b)=1`, `(11,H)=1`. Take arbitrarily large p in this reduced class. Then `m|M`, `n|N`, `m≠n`. We may start even earlier at `(p+4H²)/11`, with coefficient 1 and root H. Its x satisfies `11 x=3p+H²`, so `(x,H)=1` by `3∤H`, and CHARGE §3 gives unrestricted minimum H. Thus `(1,H)→(H,b)→(b,1)` with both old integral slots changed on the last move, and even `m|k` there. The final quotient c is 3. This only plants the paying divisor, not a method of finding one: b fixed before p also need not meet §2's growing-scale range.

## 4. Either complementary label of a Type II payment

**Theorem.** In §2's ranges with the same order of exceptional primes (enlarge the set), for a **Type II** lift with `b|Ga` one has:

* If `(4G a c−1,M)≥√X` then (5) holds. This includes the same non-unit debts h.
* If `h=1` and g is squarefree then `(4G v c−1,M)<√X`.

The orientation of a and v is dictated by the credit. If both orientations pay b, the second claim can be applied in each orientation. In particular, for `L^1000≤X≤P^.06`, `X<b≤2X`, squarefree `g≤X^.005` and `h=1`, outside `O(P X^−.05)` primes in §2, reusing a factor `≥√X` of M on **any** of the three labels in a II payment crediting b in full forces (3) if both slots change from (2). The converse under the any-label condition needs no lower bound for k: `n≡−1 mod 4b` in (3) itself provides the overlap. There is no assertion on a Type I inverse label here.

**Proof.** Reduce first by `z=(a,v)` if necessary: replace `a,v,c` by `a/z,v/z,c/z`, `G` by `G z²`. Then `z|c` since `(k,x)=1`. This preserves the labels, h, x and `G a² h²`, and multiplies the credit by z. Hence `(a,v)=1` may be assumed. The split `a=b₁t,G=b₂u` of §2 is taken **after** reduction; `b=b₁b₂`. Use one of the following rows:

    label             d        e       H₀
    4G a c−1         a h²      v       h²
    4G v c−1         v         a       1      (h=1 only).

Thus `d+e=k c`, `(d,e)=1`, `x=G d e/H₀`, and the label is `n₀=4G d c/H₀−1`, with `k n₀=p+4G d²/H₀`. Here `(d,e)=1` uses `(v,h)=1`. Take `j=(n₀,M)≥√X`. In row one j is coprime to `2G a c b g h`: indeed it is prime to `2G a c`, so also to b and g, and `p c+a h²=n₀ v` excludes common factors with h since `p∤M`. In row two j is coprime to `2G v c`. If a prime of g divides j then it divides b, and it occurs just once in M by squarefreeness of g and `p∤g`. Remove all these primes from j. Now, still writing j, we have in both rows

    j≥X^.495,    (j,2G d c b g H₀)=1,
    j| b² H₀−16g G d²,   j|b² c−4g d,    j|G b² c²−g H₀.             (8)

These follow from `k n₀` and `4G d c≡H₀ mod j`. A zero first dividend in row one gives (5) by §2. We show that all remaining cases in both rows are exceptional.

A zero first dividend in row two would give `G=g w²`, `b=4g w v` by squarefreeness of g. Since `b|G a` and `(a,v)=1`, `v|w`. Thus `w²≥b/(4g)` and `w²|x`. This case is sparse: write `G=g w²`, choose `w≥X^.49`, then `a v≤P/(g w²)` up to a constant. These choices cost `O(P L X^−.49)` by harmonic summation, and b is fixed. Each admits at most `τ(a+v)` values of k. For clarity about this weight at polylogarithmic X, use Cauchy with

    ∑_{G a v≤P} τ(a+v)² ≪ P L^7

(or any fixed constant multiple of P in the cutoff). In dyadic boxes of product `O(P)` average over the larger-scale one of `a,v` of scale W. Here `a+v≤4W`; the sum of `τ(n)²` up to `4W` is `O(W log³(2W))` by `τ(n)²≤τ₄(n)` and harmonic summation. The displayed weaker bound follows on summing boxes. The case costs `≪P L⁴ X^−.245` for fixed g.

**Counting convention for the rest.** Use boxes in at most six positive variables of size at most `P^{O(1)}`, hence `O(L⁶)` boxes. We explain the repeated saving. One variable of scale `W≫X^.49` is free for a congruence with `O(2^{ω(q)})` classes modulo `q|j`; j divides a nonzero Δ of size `P^{O(1)}` independent of that variable. If there is a separate prescription of one class modulo `b₁` on this same variable, we will have `W≥b₁ X` and `(b₁,j)=1`. In that case include a further factor `1/b₁` in the following estimates by CRT.

* If j has a prime factor exceeding `Y=X^.49`, use it as q: `O(L)` choices from Δ and proportion `O(L/Y)` including rounding. Else take `Y≤q≤Y²` dividing j. Even for `q>W` the free proportion is `≪2^{ω(q)}(1/q+1/W)≪2^{ω(q)}/Y` before any extra CRT prescription. If `|Δ|≤X^{O(1)}` then the divisor bound gives total proportion `X^o(1)/Y` since also `2^{ω(q)}≤X^o(1)`.
* Otherwise, in every use below there is a second variable in Δ of scale at least X. With the others fixed, `q|Δ` permits (except for the one linear test discussed below) at most `3^{ω(q)} s(q)` classes for it, where `s(q)=∏_{r^i∥q} r^⌊i/2⌋` over primes r. Indeed a linear test has one class; a unit monomial test of degree two or three has at most `3^{ω(q)}` classes by cyclicity at odd prime powers. For a translated square with unit leading scale the target need not be a unit: modulo `r^i` a zero target has `r^⌊i/2⌋` roots, and one of valuation `2t<i` has at most `2r^t`, by division and lifting. Count the second variable first, then the free one. Since `q<X`, rounding in the second variable costs a constant factor. The proportion is at most

      ≪ Y^−1 ∑_{q≤X} 6^{ω(q)} s(q)/q ≪ L^12/Y,

  since the terms at a prime and its square each cost 6 divided by that prime; higher powers are summable. We will specify which variables can be used, dropping the second-variable test in favor of the divisor bound if all these scales are below X. All estimates are upper bounds for the original tuples; no assertion of independence is needed.

**Both d,e small.** If `max(d,e)≤X^6`, use the five variables of §2, product `≍P`. Then `u=x/(b₂ a v)≫P/X^13≫X`. There are `X^o(1)` choices of c for fixed `b₁,b₂,t,v`, as `c|d+e`. The free variable is u from `4G d c≡H₀ mod j`, with `Δ=b² c−4g d`. If Δ vanishes, `(c,d)=1` gives `c|4g`. In row one this fixes `t=b₁ b₂² c/(4g h²)≫X^.98`; in row two it fixes `v=b² c/(4g)≫X^1.99`. Count without the fixed variable, saving at least `X^.98` up to `X^o(1)`. Otherwise use the convention above. From now on assume `max(d,e)>X^6`.

**Large d (`d≥e`).** Use the variables `b₁,b₂,u,e,k,c` with `d=kc−e`. Their product is `≍b₁ H₀ P`, so a factor `1/b₁` must be saved in each box. In row two e is a multiple of `b₁`; in that row write `e=b₁t` and count t instead. In row one `kc≡e mod b₁`, a single class on either k or c given the other, since `b₁|a` and `(a,v)=1`. Take as free variable the larger-scale of k and c, of scale `≫X³`. Its conditions are:

* Free k: `Δ=G b² c²−g H₀≠0` since `G b² c²≥b²>X²>g H₀`; the middle test of (8) fixes k modulo j. Use u or c for the second variable if needed.
* Free c: `Δ=H₀(4g k−b²)²−16G b²g e²`. Indeed `(4gk−b²)c≡4g e mod j` and the last test in (8) gives the result, also specifying c by a unit square-root test. Equality `Δ=0` would give `b|4g k h`, impossible since `(b,k)=1` and `4gh<b`. For the second variable here we can use k or e (respectively t for `e=b₁t` in row two) whenever either has scale at least X, by the translated-square bound of the convention since `b₁` is a unit at j.

In the free-c case the coefficient of u may not be a unit. If k and e (k and t in row two) have scales below X and only u is large, counting by the linear congruence for u modulo q loses at most `(e²,q)`. In this case first fix q and sum over e (or t) as well: for the e scale E, `∑_{e∼E} (e²,q) ≤ 2E ∑_{s|q} s/∏_{r^i∥s}r^⌈i/2⌉ ≤ 2E τ(q) s(q)` by counting multiples, also true in t since `(b₁,q)=1`. This replaces the second-variable factor by `τ(q)s(q)` instead of `3^{ω(q)}s(q)`, harmless since `q≤X` and `τ(q)=X^o(1)`. The congruence class modulo `b₁` in row one is imposed on the free variable only. This proves the claimed saving in both rows.

**Large e (`e>d`), row one.** Now take `b₁,b₂,t,u,c,k` with product `≍P`, since `v=kc−a h²` and `kc≤2v`. The two conditions are `j|b₂−16gu t² h²` and `j|4b₁b₂tu c−1`. Use the larger-scale one of `b₁,b₂` as free variable, determined linearly. For free `b₁` take the first dividend as Δ, with possible second variables u or t. Its zero case is exactly `b₂=16gu t² h²`, already giving (5) and therefore not counted. For free `b₂` substitute its value from the first into the second to get `Δ=64g b₁ u² t³ h² c−1≠0`, with possible second variables u, t or c. The convention applies.

**Large e, row two.** Take `b₁,b₂,u,v,k,c` with `a=kc−v` and product `≍b₁ P`. If c has the larger scale of k,c, use it as free variable, also in one class modulo `b₁` since `kc≡v` there. Take `Δ=b²−16gG v²`, nonzero outside the sparse w-case, with possible second variables u or v; the label fixes c. Otherwise k has scale `≫X³`, so it pays the `1/b₁` factor by `kc≡v mod b₁` **after** the other choices. The two conditions on the other variables are `j|b₁²b₂−16gu v²` and `j|4b₂u v c−1`. Use the larger-scale of `b₁,b₂` as free variable. For free `b₁` the label serves as Δ and a unit square-root test recovers `b₁`; the second variables can be u, v or c. For free `b₂` the label fixes it and elimination gives `Δ=b₁²−64g u² v³ c`, with the same possible second variables. If Δ were zero, `(b₁,vc)=1` by reduction would force `v=c=1` and `4|b₁`. But then `k=a+1≡1 mod 4`, impossible.

All variables in these charts determine p. Except for the sparse w-case, the cost is `≪P H₀ L^19 X^(−.49+o(1))` per g,h by the convention, including box count and rounding. Since `H₀≤X^.01`, summing over g,h and adding the cost of the sparse w-case proves the theorem. ∎

## 5. Realizing both placements of the old label

**Theorem.** Take primes `P<p≤2P` in any of `1,121,169,289,361,529 mod 840`, `L=log P, X=L^1000`. Use the shape of [CUT](../z132/CUT.md) §2's preparation, but at this **dyadic** X rather than at `(log p)^1000`. To be explicit, set `Z=10 log log X` and allow any products D, A, E of respectively `⌈10000 Z⌉, ⌈10⁹ Z log Z⌉, ⌈100Z⌉` distinct primes of respective dyads `(Z^i,2Z^i]`, `i=20,30,40`. Notation warning: A denotes CUT's product P, not our prime scale P. At matching parameters our permitted E include CUT's admissible choices as special cases. We impose no PRIMITIVE (6) test on E and do not invoke its GRH-based supply. Take any `g∈{1,2}` with `−pg` a square modulo A. Such a choice of g and A is always possible for large P: use primes of the middle dyad with `(2/r)=−1` and pigeonhole the two signs. Take **any** of the CRT classes

    16g D² E | b,          b²≡−4pg mod A.                              (9)

The divisibility in (9) imposes an extra factor 4 (`16g` instead of CUT's `4g`). We do not identify this dyadic class with a subset of CUT's p-dependent Ω. For every fixed `0<ε<1`, outside `O_ε(P L^(−1−ε/2+o(1)))` such primes (ineffective via Siegel–Walfisz), simultaneously for all these preparations, there are at least `L^(1−ε)` distinct `1.2X<b<1.8X` in that class for which a chain of unrestricted minimizing lifts exists:

    (1,H) → (H,b) → (b,1),     m=A q=4H−1,   40X<m≤60X,   g|H,       (10)

with both slots changed on the last move as in §1. This holds **separately** for `m|n` and `m|k`, where k and n are the new direct and complementary labels, with `n>P^.07` and `k>P^.8`. Both divisibilities are proper. The two sets of b need not intersect.

Here q is prime and the first level is `(p+4H²)/t` for a prime `L⁹<t≤L¹⁰`, `t≡3 mod 8`, `(H,(t+1)/4)=1`. These CRT-selected first-arrow incidences match the shape in CUT (5), not necessarily its retained arrivals. The b,m,t intervals fit its moving size windows since `(log p)^1000=X(1+O(1/L))`; we do not require the preparation at `Z=10 log log X` to equal the preparation at CUT's p-dependent Z. The first minimum is H as in §3 since `t x=p(t+1)/4+H²`, `(t,H)=1` and `H,t=p^o(1)`; the other two assertions follow from §1. Unlike [HINGE](../z132/HINGE.md) §5 there is **no** nesting or retention requirement, the old complementary label itself is used as a factor, and there is no short-★ input. The first drop has ratio between fixed constants, not a power. The inputs here already have a solution even for `64g/p` by the receiver, so this is not new ES coverage. The scale assumptions are numerically vacuous: already the allowed A requires enough primes for its quota and `A<X`.

**Order of tests.** Fix the preparation, p's reduced class modulo `W=840A` and one b class (9). For each b in range, select the candidate q,t in (10), requiring `q∤b`, `t∤H` and the gcd test above. A launch asks for

    t|p+4H²,       q|N,      N=p+b²/(4g).

Thus `m|N` by (9). For `i=1` or 0 respectively the additional receiver test uses an integer d and prime r:

    d≤P^.03,   all its prime factors >X³,       P^.07<r≤P^.08,
    d|N,       r|N,        r≡−(m^i d)^−1 mod 4b.                     (11)

This works because the factors of `m d r` are disjoint between m,d,r, so `n=m^i d r` satisfies (3) and `m|k=N/n` if `i=0`. Only after (11) choose the paid level. At a fixed p this is an implication; now we **average p**.

**Mean.** In the CRT model condition on the W class and take p uniform on the units at every other prime power, consistently (only a finite lcm is needed). One tuple `(b,q,t,d,r)` satisfying the size and residue restrictions has success probability

    1 / [(q−1)(t−1) φ(d)(r−1)].

The four kinds of moduli are coprime to W and in disjoint prime ranges. For large P, `W,A,D,E=X^o(1)` and even the number of all preparations, classes and choices of i is `X^o(1)=L^o(1)` since `Z^40=o(log X)`. There are `X^{1−o(1)}` possible b, on the one specified class modulo `16g D² E A`.

The sum of `1/((q−1)(t−1))` over eligible q,t is `≫1/log X` uniformly in b. Indeed q is in a unit class modulo `4g`. First restrict t so `(t+1)/4` has no odd prime factor through a large fixed B; by fixed-AP PNT and Mertens the t reciprocal mass is `≫1/log B`, the q mass `≫1/log X`. Deleting `q|b` or `t|H` costs `o(1/log X)` by size (boundedly many such primes per b or q). Given t and an odd prime `l>B` dividing `(t+1)/4`, `l|H` is impossible if `l|A`, otherwise costs `O(1/(l log X))` in q weight by Brun–Titchmarsh since `l≤L¹⁰` and `q=X^{1−o(1)}`. For `l≤L³` the t weight in `−1 mod l` is `O(1/l)` by the same estimate and partial summation; each t has at most four larger factors. The total loss is `O((B^−1+L^−3)/log X)`, absorbed for large fixed B.

The d reciprocal-totient mass is `≪L` by an Euler product and `≫ L/log X`. For the latter use squarefree products of primes in `(X³,P^.001]` weighted by `1/φ(d)`. The untruncated mass has this order by Mertens, and the mean of `log d` is `∑ (log l)/l≤.002L` for large P, so truncation retains a positive fraction. For each b,q,d the r weight is `≍1/φ(4b)=X^{−1+o(1)}` by Siegel–Walfisz and partial summation, since `4b` is polylogarithmic in the lower endpoint. Hence the model mean μ of the count S of successful tuples is `L^{1+o(1)}`.

**Pairs.** Disjoint moduli give independence. In compatible pairs sharing a prime we count that condition only once, e.g. the d weight is `1/φ([d,d′])` with brackets denoting lcm. Its unrestricted sum is `O(L³)` by writing `d=f u,d′=f v` with `f=(d,d′)` and using `φ(fuv)≥φ(f)φ(u)φ(v)`. The q-pair and t-pair masses including coincidences are each `O(1)` by Mertens. A shared r or a common prime of d,d′ forces `b=b′`, since it divides `b²−b′²` and exceeds `X³`.

* For `b≠b′` the r-pair weight is `≤X^{−2+o(1)}`. A shared q forces `b′≡±b mod q`, leaving `X^o(1)` choices given q,b. If only t is shared then `H′≡±H mod t`, leaving two classes of q′ with total weight `O(1/t)` even counting integers; `∑_{t>L⁹}1/(t(t−1))≪L^−9`. Thus correlated distinct-b pairs cost `≪ L³ (X^{−1+o(1)}+L^−9 X^o(1))=o(1)`.
* At the same b, distinct r,r′ cost `≪L³ X^{−1+o(1)}` in total. For common r its weight is `≤X^{−1+o(1)}` and the d weight must now allow `q^i u≡q′^i v mod 4b`. When `u=v=1` the d sum is `O(L)`. Otherwise one of u,v is `>X³`, in one class modulo `4b` with the other fixed. Its reciprocal-totient sum is `O(L log L/X)` by the harmonic sum in the progression and `z/φ(z)≪log L` in range. Thus this latter d sum costs `O(L³ log L/X)`. Summing including b, the total expected number of ordered same-b pairs (diagonal included) is `≤L^{1+o(1)}`.

This proves `Var S≤L^{1+o(1)}` and controls the multiplicity on the **same** measure.

**Transfer.** Both moments and the same-b count transfer to primes with conditional error `O_C(L^−C)` for any fixed C. Each nonempty test is one reduced class modulo W times the lcm of at most two products `q t d r`, hence of modulus `z≤P^.23` for large P. Conditional prime main terms match the model by CRT. The multiplicity at z is `O(X² τ(z)^8)` as every modulus parameter divides z. Apply Bombieri–Vinogradov with arbitrary log saving: if `E(z)` is the maximal absolute dyadic prime counting error in reduced classes, Cauchy with `∑_{z≤P^.23} τ(z)^16 E(z)≪P L^{2^16}` suffices (trivial `E(z)≪P/z`, Euler product). Normalization by `≍P/(φ(W)L)` and replacement of main term by actual class size are harmless by Siegel–Walfisz. Incompatible tests give zero and all auxiliary primes are smaller than p.

Consequently outside conditional probability `O(L^{−ε/2+o(1)})` for `0<ε<1`, S exceeds `μ/2` by Chebyshev and the same-b count is at most `L^{1+ε/2}` by Markov. Cauchy gives at least `L^{1−ε}` distinct b. The number of tests of preparations and classes is `L^o(1)` as above, so a union bound proves (10). ∎

**Unpaid gap.** The b-set in this proof is selected jointly, not an arbitrary surviving set of CUT arrivals. The extra demand after the launch is an actual private prime r of **this** N in (11), with the translation by d allowing enough choices in the mean. Siegel–Walfisz counts possible primes in the class, not divisors of N at a prescribed p. No such single-p selection, or mechanism evading the test by a fresh label, has been proved here.
