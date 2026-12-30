# FREESLOT — changing both denominators on a quadratic arrival

## §0

Result: At fixed p a divisor test on the incoming quadratic pays the **entire** debt b with both integral slots changed (§1). Apart from the exceptional primes of §2, any transfer covering b with small debt and sharing even a moderately large factor of the quadratic on its **direct** label forces that exact test and an immediate payment. The same conclusion holds on the **second** label in II, while overlap on the third label of a II payment with squarefree g is excluded (§4). In particular on this route `16g|b` is essential for the original b, not just `4g|b`.

Label: §§1–4 PROVED elementary (including the classical divisor bound, CRT, Mertens and Euler products; §3's nonempty family also relative to Dirichlet); the application to unrestricted starts uses [CHARGE](../z129/CHARGE.md) §3. Supply references in §1 are for comparison, not inputs to the counts. No external priority claim.

Scope: A sufficient receiver test and an exceptional-set obstruction, **not** its supply at a prescribed p. No fixed-p exclusion inferred from the count. Small common factors and changing the input debt are not excluded. Minima are unrestricted over both types and all lifts and credits at a specified direct level, never over levels.

Review: none.

Triage: BARRIER-SCOPED (reusing the incoming quadratic).

STATUS delta: none.

|Screen|Check|
|---|---|
|F1 odd squares|The receiver requires `n≡−1 mod 4b` dividing `p+4b·(b/(16g))` with `b/(16g)|b`. At an odd square, for unit labels this is impossible: each prime dividing `b/(16g)` or b is a square in Jacobi symbol at n by reciprocity, but −1 is not.|
|F2 numerator eight|The stronger payment (3) would even pay `64g/p` by cancelling `16g` from all slots. Hence (3) itself cannot occur at 131 or 241 in range; no 4-specific supply.|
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

with `1<b≤p^.061`, `H≤p^.07`, `g` squarefree and `m≡3 (4)`. The label m can be selected before any paid test. Then `k₀` is integral by `4H≡1 mod m`, direct for large p, `(b,V)=1`, and the lift `G=g,u₀=(H/g)b` has `(credit,debt)=(H,b)` and second denominator `pH`. This **is** the unrestricted minimum at `k₀` for large p: use CHARGE §3 with `R=H² b²/g≤p^.262`, `x₀/k₀≤m/2≪p^.07`, `k₀≫p^.93`. Its larger inequality has left side `O(p^(.14+.524+.244))=O(p^.908)`. The third denominator in (1) is nonintegral since `b²∤g`. We do not require a transition into (2); when supplied the preceding history may be kept.

**Acceptance, before choosing k.** Require

    16g|b,     N=M/(4g)=p+b²/(4g),
    n|N,      n≡−1 mod 4b,          n≠m.                                (3)

Equivalently the divisor `N/n` has residue `−p mod 4b` since `N≡p mod 4b` and p is a unit. Either orientation of a supplied factorization may be used. Then take

    k=N/n,   x=(p+k)/4,   G=16g,   u₀=a=b/(16g),   v=x/b.

Indeed `k≡−p mod 4b`, `0<k<p` by size, `G a²=b²/(16g)` and `k|p+4G a²`. This II payment has **credit exactly b**, debt 1 and `c=(n+1)/(4b)`. Allowing nonsquarefree G matters: reducing the coefficient to g first would give the visibly smaller base credit `b/4`. The old `x₀` cannot occur by its unrestricted minimum and `x₀<p`; `pH` is neither new p-slot since `n≠m` and `16g v c≫p/b>H`. Thus both old integral denominators really change. For other arrivals with the same b the calculation of the payment needs only (3) without `n≠m`; slot inequalities would have to be checked separately.

The payment is very special: cancelling `16g` gives `64g/p=1/(av)+1/(pac)+1/(pvc)`, with `64g a v c=p c+a+v`. This is a receiver condition on actual divisors of **one** integer, not a way to realize them. Compare [MICRO](../z131/MICRO.md) §5: for `4g|b` that test already pays ES at modulus b, **without** asking to credit b in full. Next we test whether the extra factor four or the allocation in (3) can be evaded while still using a factor of M.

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

Such an allocation exists prime by prime, without coprimality hypotheses. The five factors of x are units at k, also `(j,2gh)=1` since `j|b²+4gp`. The crucial two tests in II are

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

In particular, at `16g∤b` the receiving label k cannot even share a factor `≥√X` with M outside the stated exceptions, regardless of type, if it credits b and attains debt `≤X^.005`. At `16g|b`, allowing arbitrary other factors of k under this overlap and a small non-unit debt has led back to the **exact** moving divisor class (3), not a proper quotient test. The step beyond a slot-retention argument in this count is splitting b across G and a in (6a), then using that one congruence forgets the larger piece while the other recovers it. This is not a step beyond B2 for existence: (3) still lacks a lower bound. No claim about arbitrary new labels with smaller overlap, or payments at which b is not required in the credit.

**Nonempty test (relative to Dirichlet).** For any fixed `b>1` divisible by 16 and congruent to `2,1,1,2` modulo `3,5,7,11` respectively, put `g=1, H=2b+1, m=8b+3, n=12b−1`. Prescribe primes

    p≡1 mod 840,   p≡−b²/4 mod mn,    p≡−4H² mod 11.

Indeed `3m−2n=11`; m and n are units at `2,3,5,7,11`, with `(m n,b)=1`, `(11,H)=1`. Take arbitrarily large p in this reduced class. Then `m|M`, `n|N`, `m≠n`. We may start even earlier at `(p+4H²)/11`, with coefficient 1 and root H. Its x satisfies `11 x=3p+H²`, so `(x,H)=1` by `3∤H`, and CHARGE §3 gives unrestricted minimum H. Thus `(1,H)→(H,b)→(b,1)` with both old integral slots changed on the last move, and even `m|k` there. The final quotient c is 3. This only plants the paying divisor, not a method of finding one: b fixed before p also need not meet §2's growing-scale range.

## 4. Either complementary label of a Type II payment

**Theorem.** In §2's ranges with the same order of exceptional primes (enlarge the set), for a **Type II** lift with `b|Ga` one has:

* If `(4G a c−1,M)≥√X` then (5) holds. This includes the same non-unit debts h.
* If `h=1` and g is squarefree then `(4G v c−1,M)<√X`.

The orientation of a and v is dictated by the credit. If both orientations pay b, the second claim can be applied in each orientation. In particular with squarefree g, reusing a factor `≥√X` on **any** of the three labels in a II payment of b forces (3) if both slots change from (2). The converse under the any-label condition needs no lower bound for k: `n≡−1 mod 4b` in (3) itself provides the overlap. There is no assertion on a Type I inverse label here.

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

* If j has a prime factor exceeding `Y=X^.49`, use it as q: `O(L)` choices from Δ and proportion `O(L/Y)` including rounding. Else take `Y≤q≤Y²` dividing j. If `|Δ|≤X^{O(1)}` then the divisor bound gives total proportion `X^o(1)/Y` since also `2^{ω(q)}≤X^o(1)`.
* Otherwise, in every use below there is a second variable in Δ of scale at least X. With the others fixed, `q|Δ` permits (except for the one linear test discussed below) at most `3^{ω(q)} s(q)` classes for it, where `s(q)=∏_{r^i∥q} r^⌊i/2⌋` over primes r. Indeed a linear test has one class; a unit monomial test of degree two or three has at most `3^{ω(q)}` classes by cyclicity at odd prime powers. For a translated square with unit leading scale the target need not be a unit: modulo `r^i` a zero target has `r^⌊i/2⌋` roots, and one of valuation `2t<i` has at most `2r^t`, by division and lifting. Count the second variable first, then the free one. Since `q<X`, rounding in the second variable costs a constant factor. The proportion is at most

      ≪ Y^−1 ∑_{q≤X} 6^{ω(q)} s(q)/q ≪ L^12/Y,

  since the terms at a prime and its square each cost 6 divided by that prime; higher powers are summable. We will specify which variables can be used, dropping the second-variable test in favor of the divisor bound if all these scales are below X. All estimates are upper bounds for the original tuples; no assertion of independence is needed.

**Both d,e small.** If `max(d,e)≤X^6`, use the five variables of §2, product `≍P`. Then `u=x/(b₂ a v)≫P/X^13≫X`. There are `X^o(1)` choices of c for fixed `b₁,b₂,t,v`, as `c|d+e`. The free variable is u from `4G d c≡H₀ mod j`, with `Δ=b² c−4g d`. If Δ vanishes, `(c,d)=1` gives `c|4g`. In row one this fixes `t=b₁ b₂² c/(4g h²)≫X^.98`; in row two it fixes `v=b² c/(4g)≫X^1.99`. Count without the fixed variable, saving at least `X^.98` up to `X^o(1)`. Otherwise use the convention above. From now on assume `max(d,e)>X^6`.

**Large d (`d≥e`).** Use the variables `b₁,b₂,u,e,k,c` with `d=kc−e`. Their product is `≍b₁ H₀ P`, so a factor `1/b₁` must be saved in each box. In row two e is a multiple of `b₁`; in that row write `e=b₁t` and count t instead. In row one `kc≡e mod b₁`, a single class on either k or c given the other, since `b₁|a` and `(a,v)=1`. Take as free variable the larger-scale of k and c, of scale `≫X³`. Its conditions are:

* Free k: `Δ=G b² c²−g H₀≠0`; the middle test of (8) fixes k modulo j. Use u or c for the second variable if needed.
* Free c: `Δ=H₀(4g k−b²)²−16G b²g e²`. Indeed `(4gk−b²)c≡4g e mod j` and the last test in (8) gives the result, also specifying c by a unit square-root test. Equality `Δ=0` would give `b|4g k h`, impossible since `(b,k)=1` and `4gh<b`. For the second variable here we can use k or e (respectively t for `e=b₁t` in row two) whenever either has scale at least X, by the translated-square bound of the convention since `b₁` is a unit at j.

In the free-c case the coefficient of u may not be a unit. If both are small and only u is large, counting by the linear congruence for u modulo q loses at most `(e²,q)`. In this case first fix q and sum over e (or t) as well: for the e scale E, `∑_{e∼E} (e²,q) ≤ 2E ∑_{s|q} s/∏_{r^i∥s}r^⌈i/2⌉ ≤ 2E τ(q) s(q)` by counting multiples, also true in t since `(b₁,q)=1`. This replaces the second-variable factor by `τ(q)s(q)` instead of `3^{ω(q)}s(q)`, harmless since `q≤X` and `τ(q)=X^o(1)`. The congruence class modulo `b₁` in row one is imposed on the free variable only. This proves the claimed saving in both rows.

**Large e (`e>d`), row one.** Now take `b₁,b₂,t,u,c,k` with product `≍P`, since `v=kc−a h²` and `kc≤2v`. The two conditions are `j|b₂−16gu t² h²` and `j|4b₁b₂tu c−1`. Use the larger-scale one of `b₁,b₂` as free variable, determined linearly. For free `b₁` take the first dividend as Δ (nonzero by the initial reduction), with possible second variables u or t. For free `b₂` substitute its value from the first into the second to get `Δ=64g b₁ u² t³ h² c−1≠0`, with possible second variables u, t or c. The convention applies.

**Large e, row two.** Take `b₁,b₂,u,v,k,c` with `a=kc−v` and product `≍b₁ P`. If c has the larger scale of k,c, use it as free variable, also in one class modulo `b₁` since `kc≡v` there. Take `Δ=b²−16gG v²`, nonzero by the first reduction, with possible second variables u or v; the label fixes c. Otherwise k has scale `≫X³`, so it pays the `1/b₁` factor by `kc≡v mod b₁` **after** the other choices. The two conditions on the other variables are `j|b₁²b₂−16gu v²` and `j|4b₂u v c−1`. Use the larger-scale of `b₁,b₂` as free variable. For free `b₁` the label serves as Δ and a unit square-root test recovers `b₁`; the second variables can be u, v or c. For free `b₂` the label fixes it and elimination gives `Δ=b₁²−64g u² v³ c`, with the same possible second variables. If Δ were zero, `(b₁,vc)=1` by reduction would force `v=c=1` and `4|b₁`. But then `k=a+1≡1 mod 4`, impossible.

All variables in these charts determine p. Except for the separate first reduction, the cost is `≪P H₀ L^19 X^(−.49+o(1))` per g,h by the convention, including box count and rounding. Since `H₀≤X^.01`, summing over g,h and adding the cost of the first reduction proves the theorem. ∎
