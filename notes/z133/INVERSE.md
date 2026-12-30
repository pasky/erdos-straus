# INVERSE — crossing the two orientations of the residual five

## §0

Result: Reverse a residual split of `5p+1` and refit the **first** denominator there. A signed divisor test on the reversed credit pays the other orientation’s isolated debt three, without retaining any denominator of that isolated vertex. For arbitrarily large fixed screens and arbitrarily many simultaneous splits, on the affine prime populations in §3 the needed extra divisors occur on a relative-density-one subset under quantitative Dickson; one payment can also be imposed under qualitative Dickson (§2). The WILD tests at all price-five labels fail first.

Extension (§§4–7): For a prime factor Q of the split retained in the paid direct denominator x, with debt three covered in the new credit, **Type I can do more than Type II**. Type II forces `m≥(80Q−7)/3`; Type I forces `Q≤(m+19)²/380−16/19` at `m≥5000`. Both bounds admit equality; at Type I equality, adding just `3Q` to the unpaid direct denominator pays from an unrestricted minimum. In particular this retains the factor Q and covers 3 with both integral slots changed. The new shift is not a reversed square lift. Conditional on Schinzel H this edge has infinitely many examples on the all-one branch with only `5p+1` active through price five and no NF1 payment at any of its negative labels.

Label: §1 PROVED elementary, using [z132 ISLAND](../z132/ISLAND.md) §§1–3 for the old minimum and isolation, [z127 WILD](../z127/WILD.md) §§2–2.1 for the comparison. §§2–3 CONDITIONAL on the specified affine prime-tuple inputs, plus Dirichlet, CRT, reciprocity, Mertens in fixed progressions and the standard Selberg upper-bound sieve. §§4–6 PROVED elementary (including reciprocity, examples checkable by trial division); §7 prime supply CONDITIONAL on Schinzel H and using CRT and the WILD comparison.

Scope: In §§2–3 each screen and list of split factors is fixed **before** the primes grow. The pointwise bounds §§4–5 require the prescribed factor in x (not necessarily in the credit); no global optimum. Section 6’s sharp example is itself a special polynomial locus, not the general mechanism of §1. Not a criterion proved for arbitrary residual inputs, not an exclusion of other ES payments or of longer HJ walks, not a prime-counting improvement for ES. No general B2 shortcut.

Extension (§8, PROVED elementary): At a **prescribed** split with Q prime, m squarefree, `U²<m, Q≥10⁵m U⁶`, all the inverse-five debts `y≤U`, `y≡±3 mod 10` attain unrestricted minima, except possibly one. A Type I payment in the range at another level eliminates even that exception. For `Q≥10m²` all those y through `√m` work with no exception. Section 9 (PROVED relative to the smooth character estimate under Lean-checked Dirichlet GRH as in z84 LIT_SCOUT; unrefereed) obtains `≫U/log U` distinct starts making a strict move on such splits when `U≥log³m` and m grows; no prime-tuple assumption, no generated divisor assumption, no power-factor-drop claim. Section 10 gives a fixed-length chain into §6 conditional on Schinzel H.

Review: none.

Triage: NULL (positive conditional partial transfer).

STATUS delta: none.

|Screen|Check|
|---|---|
|F1 odd squares|An odd factor `Q≡11 mod 20` of `5p+1` forces `(p/Q)=(−5/Q)=−1`, impossible at squares.|
|F2 numerator eight|The changed level and split use 4, not 8. `131` is outside the domain; at `241`, `(5p+1)/6=201` does not have the required all-one support.|
|F3 composite controls|The split identity is algebraic; the signs, locks and supply concern primes only. `105,4545` are not in the progression.|
|F4 restricted|No universal ★, Type A or single-field claim. `409` has the wrong residue mod 5, and `(5p+1)/6` at `2521,3361` is respectively `2101=11·191`, `2801` (prime by trial division); the extra credit test is not automatic. At `2521` neither split meets (9).|

**Interface.** A fixed prime and one split first, then any qualifying divisors of the opposite credit; no averaging in this implication. Input and output have unrestricted minima at their respective levels. The middle reversed representation is a bookkeeping device, not a minimum. This evades [EIGHTH](../z132/EIGHTH.md) §1 and [HINGE](../z132/HINGE.md) §6 by releasing the second denominator and the old credit, not by solving the sharp retaining equation. B2 remains at the fixed-prime divisor test; it is controlled on the stated distribution family only. No near-square restriction on the algebra, no combining primes across levels, no thin-family-to-general inference. The polynomial condition (3) in [FIVE](../z132/FIVE.md) is not used.

## 1. The transfer at one prime

Take a prime `p≡1,121,361 mod 840` with

    5p+1=6 Q m,     Q,m≡11 mod 20,      all prime factors of Qm ≡1 mod 5.

This is the all-one branch of WILD §2. Use `y=3` and the notation of FIVE §1 in **both** orientations. On the first side take

    G₀=(Q+9)/20,   d₀=6m,   x₀=G₀d₀,   k₀=(54m+1)/5,    C₀=5x₀.

Thus the Type II lift at `k₀` has root `3d₀`, gcd `d₀`, credit `x₀`, debt 3 and quotient 5. Under

    9·10000 Q⁵ ≤ p                                                       (1)

it attains the unrestricted minimum and is isolated even among debt ≤3 triples sharing a rational denominator (ISLAND §1 with `U=y=3`; `3∤Q`). No ES payment retains either integral denominator. The third is not integral, since `3∤G₀`. For the opposite orientation put

    G=(m+9)/20,    x=6QG,       k=(54Q+1)/5=4x−p.                      (2)

This k is direct: `6Q(m−9)>2`. The other quotient-five lift at x also has displayed debt three; **we make no minimality assumption here**.

**Sufficient condition.** Suppose positive A,V satisfy

    AV | x,       k | A+V,        3 | x/V.                              (3)

Set `F=x/(AV)`, `h=(A+V)/k`. Then the Type II lift at k with coefficient F, root A, gcd A, uncredited factor V and credit `FA=x/V` pays:

    4/p = 1/x + 1/(pFAh) + 1/(pFVh).                                  (4)

Indeed `k|A+V` gives `k|p+4FA²` and direct subtraction gives (4). Thus 3 divides the new credit and the output has minimum one. This is a strict whole-debt transfer from the first side, not a shared-slot move from it. From the other displayed representation the first slot x is unchanged but the second `5px` must be released (FIVE §1 at `y=3`); x already admits payment there, not a strict minimum drop there. The divisibility in (3) concerns the actual factors, not the group they generate.

Two ways to use (3):

* `A=6Q`, `V=V₀:=k−6Q=(24Q+1)/5`, **if `V₀|G`**. Then `h=1`, `F=G/V₀`. Here `p≡−6Q≡1/4 mod V₀` since `5V₀=24Q+1`; conversely that congruence forces `V₀|G` when `(V₀,30Q)=1`. Thus V₀ consists of positive-symbol factors, consistent with the negative Q. At `Q≡1 mod 25`, `5|V₀` conflicts with `p≡1 mod 5`; §2 avoids this case.
* `A=3a`, `V=b` where `ab|G`, `b/a≡−3 mod k`. Here `k≡2 mod 3`, `(G,k)=1` by primality and `k<p`; any factor set of G representing **all** unit classes by signed subproducts suffices. For example take `a=1`, b any prime divisor `≡−3 mod k`. Its sign is negative since `(b/p)=(−k/b)=(b/k)=(−3/k)=−1` for odd b. The shift is now `hp+b` of price `hb`, with `h=(3a+b)/k` not fixed. This is the flexible form used below.

## 2. Checking the small congruence payment against WILD

Fix `J≥5` and a modulus N. We construct a split as in §1 for infinitely many primes `p≡1 mod lcm(N,840)`, with `V₀|G`, subject to qualitative Dickson (simultaneous primes in every finite admissible list of nonproportional integral affine forms of positive slope). Both Q and m are prime. The **only** active primitive shift of price ≤J is `5p+1`; no [TRYHARD §2 NF1](../z113/TRYHARD.md) payment occurs at any such price, and none at either negative `3 mod 4` label Q or m at **any** price. These are comparison screens, not a ban on other ways to obtain the payment.

Enlarge N to be divisible by 840 and by every integer through `4J`. Let `S={(a,b):a,b≥1,(a,b)=1,ab≤J,(a,b)≠(5,1)}`. Choose a cutoff B larger than all primes of N, `20J`, 101, and `10+|S|`. Choose a fixed prime Q larger than B and `100J` such that

    Q≡3 mod 8,    Q≡11 mod 25,   Q≡1 mod ℓ for primes 3≤ℓ≤B, ℓ≠5.

These compatible classes give `Q≡11 mod 20`, and V₀ has no prime divisor ≤B: it is odd, `≡3 mod 5`, and `5V₀≡25 mod ℓ` at other odd small primes. Also `(V₀,Q)=1`. Prescribe p in the following progression:

* At all primes ≤B set p equal to 1 to high enough fixed precision to obtain the required class modulo N and keep `(ap+b)/(a+b)` a unit for every pair in S (include one digit beyond all denominator valuations). The quotient `(5p+1)/6` is a unit at each such prime, including 2 and 3 at enough precision. The form `(p+Q)/4` is a unit by the conditions on Q.
* At Q prescribe `5p+1≡0 mod Q` but not modulo `Q²`. All the shifted forms for S are units there since `0<|5b−a|<Q`. So are p and `(p+Q)/4`.
* At V₀ set `4p≡1 mod V₀`. For any prime divisor thereof, every `ap+b` for S is a unit by `a+4b≤5J`; the form `p+Q` reduces to `5/24` and `5p+1` to `9/4`, all units.

Use the list of integral forms on this progression

    p,   m=(5p+1)/(6Q),   (p+Q)/4,   (ap+b)/(a+b) for (a,b)∈S.        (5)

They have distinct rational roots as functions of p. They are units at the prescribed primes, and elsewhere each forbids at most one class, fewer in total than the prime. Dickson supplies arbitrarily large simultaneous primes. Now `(5p+1)/6≡1 mod 20` gives `m≡11 mod 20`; the local condition at V₀ gives (3). This uses no polynomial input from FIVE, though the AP deliberately plants this particular payment.

For all pairs in S, the whole shift has positive symbol at p and so do the factors of `a+b` since every prime through `2J` is positive at p. The remaining factor being prime, it too has positive symbol. On `5p+1=6Qm`, Q and m have negative symbol, but every divisor is 1, 2 or 3 modulo 5. An NF1 hit at price ≤J would need `f|ap+b` with `f≡−1 mod 4ab` since `p≡1 mod 4ab`; at coprime a,b this forces `(p/f)=(−ab/f)=−1` by reciprocity, impossible on S or at `(5,1)` by its divisor classes. Nonprimitive pairs reduce to primitive ones since f is prime to the common factor. WILD §2 gives just the negative labels `Q,2Q,3Q,6Q` and their m-analogues, none of length ≤3. Its §2.1 excludes NF1 at every such label except possibly Q for large m. At Q the only possible type is I, requiring

    p+Q=4D X Y,    Q|Xp+Y,   i.e. X≡5Y mod Q.

But `(p+Q)/4` is prime and is `−1/20 mod Q`. The only possible ratios X/Y modulo Q are `1,−1/20,−20`, none equal to 5 as `Q>101`. This finishes the screen. ∎

## 3. No payment congruence in the input

Fix N, J as above and an **odd** positive integer s. We choose s fixed primes `Q_i` and a fixed progression supporting the simultaneous affine prime list (6) below. Among the primes supplied by this list, **a relative-density-one subset** admits the §1 transfer simultaneously for **every** `Q=∏_{i∈I}Q_i` with `|I|` odd. There are `2^(s−1)` such transfers, between distinct old levels and distinct paid levels. No analogue of the V₀ progression condition, or primality of a factor of the opposite G, is imposed. The same WILD screens as in §2 hold at all these primes, with all the negative labels now allowed. The supply input here is **quantitative Dickson**: for any fixed admissible list of t nonproportional positive-slope integral affine forms the count of simultaneous primes in `(X,2X]` of the progression parameter is `≫ X/(log X)^t`, with constant allowed to depend on the list.

Increase B in §2 to exceed `10+|S|+2^s`. Use the same classes to choose the `Q_i`, also requiring each `Q_i>100J ∏_{j<i} Q_j` and `Q_i≡1 mod Q_j` at earlier primes. Put `Z=∏ Q_i`, `𝒬={∏_{i∈I} Q_i:|I| odd}`. At primes through B use the same p prescriptions as in §2; at **each** `Q_i` use its prescription there. Do not prescribe p at any other prime. Take the list

    p,  W=(5p+1)/(6Z),   (p+Q)/4 for Q∈𝒬,   (ap+b)/(a+b) for (a,b)∈S. (6)

At primes through B the new forms are units: in particular `Q≡3 mod 8` and `Q≡1 mod ℓ` at odd primes through B. At `Q_i` the forms `p+Q` do not vanish: if `Q_i∤Q`, Q reduces to a product of earlier primes (or 1), so `5Q−1` is nonzero there by size. Otherwise it is immediate. The remaining admissibility and distinctness checks are as before. Thus, writing t for the list length, we have `≫X/(log X)^t` simultaneous prime arguments. At large arguments `W≡11 mod 20` is larger than Z. Every Q in 𝒬 gives the split `m=m_Q=ZW/Q` of §1, and all negative labels `3 mod 4` are these Q and their complements m. Hence §2's screens apply word for word, using primality only of `(p+Q)/4`, not Q or m, in the ratio obstruction. Formula (1) holds for all Q eventually. Both lists of levels are distinct by (2) and the analogous formula for `k₀`; the old levels exceed all the new ones eventually.

For this fixed Q put `k=k_Q` and `G=G_Q` as in (2). For any fixed residue class c of units modulo k, the list (6) can be sieved for absence of primes `r≡c mod k` in G. Indeed G is another integral affine form on the progression (increase the initial 2,5 precision if needed), proportional to `p+k`. It has a different rational root from the t forms: `k>J`, and `k` cannot equal any member of 𝒬, by `10Q<k<11Q` and the growth of the `Q_i` (distinct subset products differ by a factor `>100J`). Exclude finitely many primes including all bad slopes and common-root primes. For every other r, primality of (6) excludes t distinct classes at primes up to a sufficiently small fixed power of X. Excluding the further root of G whenever `r≡c mod k` therefore costs an additional log exponent `1/φ(k)` by the Selberg upper sieve:

    #{arguments with (6) prime but no such r|G} ≪ X/(log X)^(t+1/φ(k)).

Explicitly the local counts are `ρ(r)=t+1_{r≡c mod k}`, with `ρ(r)<r` outside the finite set; CRT gives `ρ(d)` possible classes at squarefree d and remainder `O(ρ(d))`. In the standard Selberg bound take divisor support `≤X^.1`, sieve primes `≤X^δ` with `δ>0` sufficiently small in terms of the list. The total remainders with weights `3^ω(d)` cost `X^(.2+o(1))`. The Selberg denominator is bounded below by a constant times `∏(1−ρ(r)/r)^{-1}` over the sieve primes: in this product measure the expected log divisor is `∑ρ(r)log r/r≤(t+1)(δ log X+O(1))`, and Markov allows the support cut. Mertens in fixed classes gives the stated exponent. Taking `c=−3` now supplies §1 with `a=1,b=r`; the finitely many Q allow a union bound. There was no selection of p after a good r, and no changing p between payments. ∎

This argument only obtains actual divisors as a typical property **within the selected tuple**; it cannot force them at a given member. The loss `1/φ(k)` and the lower-bound constants give no growing-Q conclusion by substituting `Q=Q(p)`. Nor is the least-price comparison an exclusion of an unrelated payment. The population may not be identified with the entire inverse-five residual.

## 4. How large a factor can be kept? Type II

Keep the residual of §1 and now assume **Q prime**. We allow a fresh direct denominator x and a new lift of debt one at any direct level `K=4x−p`, `0<K<p`. Write `x=F A V`, with coefficient F, root and gcd A, credit FA and uncredited V. Ask only that

    Q|x,        3|FA.                                                 (7)

In particular `3Q|x`. This does **not** insist on keeping `A=6Q` as in [SKEW §4](SKEW.md), which has the stronger necessary `m+9≥96Q+4`. Throughout §§4–6 use

    5K=1+nQ,   x=QD,   D=(6m+n)/20,   n≡54 mod 60,    54≤n<6m.       (8)

Indeed `5K−1=20x−6Qm>0` and `3|D`; the residues follow from `m≡11 mod 20`. The upper bound follows from `K<p`. The input debt three can be displayed on either side of the split; only §6 requires a particular side and proves minimality.

**Type II bound.** Under (7), in Type II one necessarily has

    m ≥ (80Q−7)/3,      equivalently   p ≥ (160Q²−14Q−1)/5.            (9)

In fact `3|x` suffices in place of `3|FA`. Write `A+V=hK`, a positive multiple since `K|p+4FA²` and `4x≡p mod K`, `(K,4FA)=1`. If `Q|F`, then `D≥AV≥K−1`, giving strict inequality by (8). Otherwise by symmetry take `A=Qa`. We have

    i=(5V−h)/Q ∈ ℤ,      5a=nh−i.

For `i<0`, `h>Q`, so `D≥a>nQ/5`, enough. For `i=0`, `A=nQV` and `5p+1=nQ(20F V²−1)` give the forbidden divisor `n≡4 mod 5`. For `i>0`,

    ai=i(nh−i)/5 ≥ 4(n−4)/5.

To see this use concavity in i. The upper endpoint `nh−5` gives `nh−5` for the product. The lower endpoints for `h=1,2,3,≥4` are respectively `4,3,2,1` by `i≡−h mod 5`; all give the bound, with equality only at `h=1,i=4`. Now `6m=4F a(iQ+h)−n`. At `n>54` the displayed bound alone gives `6m>160Q−14`; at `n=54`, either `Fai≥41` (enough since `Q≥11`) or `F=1,h=1,i=4,a=10`. The latter gives equality.

Conversely at equality take `A=10Q`, `V=(4Q+1)/5`, `F=h=1` in the symmetric description. Then `3|V` since `3m=80Q−7`, and interchanging A,V pays with credit containing three. Example: `Q=97511`, `m=2600291`, `p=304268370841` are primes, `p≡1 mod 840` (test trial divisors up to each square root). This shows equality in the **output** bound; no old-minimum or WILD inactivity claim at this example.

## 5. Type I leaves a larger range

At `m≥5000`, every Type I lift of debt one satisfying (7) has

    Q ≤ (m+19)²/380−16/19.                                            (10)

In particular the same upper bound holds for either type by (9). In I write

    tK=4F A²+1,             t≡3 mod 4.

Here t is not the lift quotient, which is `(V+pA)/K`. Necessarily `F≥11`: the congruence gives `(−F/K)=1` and `(F/K)=−1`; for odd primes `r|F`, `(r/p)=(−K/r)=(r/K)` by reciprocity and `p≡−K mod r`, also `(2/p)=(2/K)` if F is even since then `p≡−K mod 8`. Thus `(F/p)=−1` and the small primes through 7 are positive in all the stated Mordell classes.

* If `Q|V`, `FA≤D`, giving `Q<(20 D²/11+5)/(3n)`.
* If `Q|A`, put `A=Qa`. We have `t=5+jQ`, `j>0` since t is positive, `Q≥11`, `t≡3 mod 4`. Thus `4F a² Q=n+jK`, so `l=(j+5n)/Q=20F a²−jn` is a positive integer and `4F a²+n²=l K`. As n is even, `4|l`. Consequently `Q<(20D²/11+5n²)/(4n)`.

Both bounds are strictly smaller than (10): `20D²/n=(6m+n)²/(20n)` decreases for `54≤n<6m`, so use its value at 54 and `5n/4<7.5m`. The resulting inequalities hold at `m≥5000` by expansion.

The remaining case is `F=Qf`, again `t=5+jQ`, `j>0`. Thus

    4f A²=n+jK,    j≡2 mod 4,    3|j,      f A V=D,
    Q=(20D²/(f V²)−5n−j)/(jn).                                      (11)

Here `3|j` uses `3|fA`, `3|n`, `3∤K`. If `n=54`, then `f V² j≥18`: immediate if `f≥3`, and otherwise `3|A` so `9|j`. Hence `Q<(6m+54)²/(20·54·18)`, strictly below (10). For `n≥114`, use `j≥6`, `f V²≥1` and the positivity of the numerator:

    Q ≤ [(36m²−120)/n+12m+n−100]/120.

The right side is strictly convex, and its maximum on `[114,6m]` for `m≥5000` is at 114, giving exactly (10). Equality requires `n=114, j=6, f=V=1`. ∎

## 6. Equality pays at displacement 3Q

Under the residual hypotheses, equality in (10) gives, with `B=(m+19)/10` an odd integer,

    Q=(5B²−16)/19,       m=10B−19,       p=(6Qm−1)/5.                 (12)

Assume `B≥1000`. Use the side with `d=6Q`, `G=(m+9)/20=(B−1)/2`, displayed debt three, full credit, old level `k=(54Q+1)/5`. The old and new direct denominators are

    x_old=3Q(B−1)   →   x=3QB,     K=(114Q+1)/5=6B²−19.

Now `F=Q,A=3B,V=1` give `4FA²+1=(5+6Q)K`. The Type I quotient `h=(1+pA)/K=5+6Q−3B` is positive. We obtain the genuine payment

    4/p=1/(3QB)+1/(3pQBh)+1/(Qh).                                    (13)

This follows also by multiplying by the common denominator. The old credit and new credit have gcd `3Q` and 3 is paid. Neither old integral denominator is kept: `Qh>x` and the p-slot changes from `5p x_old` to `p x h`. Here `n=114=6·19` is not six times a square, so the change does not merely select a different debt in (2).

**Old minimum.** Put `D=3(B−1)`, `k=(54B²−169)/19`. A competing lift of debt `z=1,2` has `x_old=F A V=QD`, gcd A and root `A z`. If Type II, `k|V+A z²`, say `V+A z²=h k`. If `Q|F`, `V+A z²≤4D+1<k`. Otherwise `h≤(4x_old+1)/k<5B`, and modulo Q one has `h≡5V` if `Q|A`, or `h≡5A z²` if `Q|V`. These are equalities since the right sides are `≤20D<Q`. Thus `A z²=54Q V` or `V=54Q A z²`. Either forces `9|D` although `3∤B−1` since `3∤m`.

In I write `t k=4F A² z²+1`. The same three cases as in §5 give

    U L k=36 z²(B−1)²+C U,

where `(U,L,C)` equals `(F(V/Q)²,t,1)` for `Q|V`, `((F/Q)V²,j,−54)` for `Q|F`, or `(FV²,l,54²)` for `Q|A`, using `j,l` from §5 with `n=54` and inserting `z²` with the square. In particular U and L are positive integers. Since `k−54²>2.79 B²`, `UL≤52`. Clearing 19 gives

    |54UL−684z²| B² ≤ 5472B+2736+(169+19·54²)52.

But the absolute coefficient on the left is at least 18 for `z=1,2`, impossible at `B≥1000`. Thus the old unrestricted minimum is three. This uses no simultaneous prime hypothesis.

A finite example of (12) is `B=19619`, `Q=101290831`, `m=196171`, `p=23844388329721≡1 mod 840`; the last three numbers are prime (trial division through their square roots). **Here `8803|p+1` pays elsewhere**. Section 7 deals separately with this concern.

## 7. WILD controls on the Type I edge

Subject to Schinzel H there are infinitely many instances of §6, with `p≡1 mod 840`, where only `5p+1` is active through price five and no negative label at that shift admits an NF1 payment. This is a different supply from §§2–3: both Q and m are growing; we cannot prescribe arbitrary N.

Put `P(B)=60B³−114B²−192B+361`, so `p=P(B)/19`. Ask that Q, m, p, all the eight shifts `(ap+b)/(a+b)` for S of §2 at `J=5`, and the four forms

    B,    R=(3B−5)/76,    T=(20B²−3B−69)/2,    U=(30B²−57B−1)/38      (14)

are prime. Indeed `(p+Q)/4=2RT`, `(p+m)/4=BU`. For irreducibility the quadratics have nonsquare discriminants (`320`, `5529`, `3369` before scaling). For the nine cubics `aP+19b` in the order

    (1,0),(1,1),(1,2),(1,3),(1,4),(1,5),(2,1),(3,1),(4,1)

respective primes at which they remain cubic with no root (check the residue classes) are

    7,7,11,23,17,11,17,23,31.

All polynomials have positive leading coefficients, and none are proportional by the coefficients. To see admissibility, prescribe the following local values of B at every prime through 36, to sufficiently high fixed precision:

    prime    2  3  5  7 11 13 17 19 23 29 31
    B        3  2  3  5  7  8  2  8  3  1  1

Substitution gives unit values for the whole list at each place, including the displayed divisions (at 19, `5·8²−16=304` and `Q=16` locally; `3·8−5=19` and `30·8²−57·8−1=1463=19·77`). These also give `p≡1 mod 840` and `B≡3 mod 8`, so `m≡11 mod 20` and likewise Q. The prescription is only to sufficient precision, not an assertion that those central values are global integers. For example take precision exponent 10 at each listed prime; all coefficients in the progression parameter are then integral by expansion. The total degree is 36 and all further primes exceed 36 with all leading coefficients units. This proves admissibility, hence H supplies the primes.

Just as in §2 only `5p+1` is active through price five. No other shift of price ≤5 can give NF1: even when p need not equal 1 modulo 16, at price 4 an odd divisor `f≡−p mod 16` has `f≡3 mod 4`, hence `(−4/f)=−1`. At Q and m, WILD leaves only the Type I test `X≡5Y` with `XY|(p+Q)/4` or `XY|(p+m)/4`, at that respective modulus. Modulo m the factors B and U give `19/10,−1/38`; no product with exponents in `{−1,0,1}` equals 5 in ℚ (the negative factor must be omitted). This excludes equality modulo all large m too. Modulo Q consider `2^e R^f T^g` with the same exponent range. The product RT equals `−1/40` modulo Q, and R is a nonconstant affine expression in B. For `f=g` one gets `2^e(−1/40)^g`, never 5. Otherwise equality would give a nonconstant power of R, exponent `±1,±2`, equal to a fixed nonzero rational modulo Q. In `ℚ[B]/(5B²−16)` neither R nor its square is rational (both have nonzero linear term after reduction), so clearing denominators gives a linear remainder `cB+d` with `c≠0`. It is nonzero and of size `<Q` for large B, impossible. This excludes every negative label as claimed. ∎

The fixed-input opening in §§4–6 is the `Q|F` branch of (11). It changes type while retaining Q as a factor, even though no Type II payment with this factor and credit can exist at these sizes. Reaching equality is restrictive: the sharp input itself is a polynomial locus. No argument here forces an arbitrary residual split onto this locus, or supplies the divisor in (3) at that split.

## 8. Simultaneous locks without a planted payment

Now let **any** split be given at the prescribed prime as in §1, with Q prime and m squarefree. Suppose for integer `U≥3` that

    U²<m,       Q≥10⁵ m U⁶.                                          (15)

For **all but at most one** of the integers `y≤U`, `y>0`, `y≡±3 mod 10`, the following full-credit lift has unrestricted minimum y:

    G_y=(m+y²)/20,   x_y=6Q G_y,   k_y=(1+6Q y²)/5,
    F=G_y,    root=6Q y,    gcd=6Q,    quotient 5.                     (16)

The formula is FIVE §1, and directness follows as in (2). The possible exception comes solely from Type I. In particular at the §6 split, for all sufficiently large B and every U satisfying (15) with `U≥5`, there is **no** exception, as the paid Type I level K has `n=114≤6U²` but `114/6=19` is not square. These assertions are about level minima, not graph isolation.

**Type I rigidity.** In fact among **all** direct `K=4QD−p=(1+nQ)/5` with `1≤n≤6U²`, there is at most one n supporting any Type I lift of debt `z≤U`. No divisibility by 3 required. Use `D=(6m+n)/20<.6m`, and `x=QD=F A V` as in §§5–6. The Type I relation is `tK=4F A² z²+1`. As there, for positive integers W,L,

    W L K=4D² z²+C W,

where `(W,L,C)` equals `(F(V/Q)²,t,1)` for `Q|V`, `((F/Q)V²,j,−n)` for `Q|F`, or `(FV²,l,n²)` for `Q|A`. Here `t=5+jQ` in the last two cases and `l=(j+5n)/Q` in the last, as in §6. Put `J=n W L`. Since `K−n²>nQ/6`, we obtain

    J/z² ≤ 24D²/Q < 9m²/Q,
    Q J/z²=(6m+n)²/20+(5C−L)W/z².                                   (17)

The last summand has magnitude at most `6n² WL/z² ≤54n m²/Q`. Consequently `|Q J/z²−(9/5)m²|≤2mn`. For two competitors the rational values `J/z²` then differ by at most `24m U²/Q<1/U⁴`, forcing equality. Comparing (17) again, the two squared terms divided by 20 differ by at most `648 U²m²/Q<.6m`, so n too must be identical. This second comparison uses the positive linear coefficient in n.

**Type II at (16).** Consider a competing `x_y=F A V` with `z<y`, so `V+A z²=h k_y`. If `Q|F`, the left side is at most `D(1+z²)<k_y`. Otherwise `h≤2x_y U²/k_y≤6m U²<Q`, and if `Q|A` we have `h≡5V mod Q`, whereas if `Q|V` we have `h≡5A z² mod Q`. The right sides are ≤`5D U²<Q`, forcing equality. The first gives `G_y z²=F y² V²`, the second `G_y=F y² A² z²`. Every prime of y occurs in `G_y` with exponent at most one (squarefree m, `y` coprime to 10). Hence the first forces `y|z`, and the second is impossible. This proves the theorem.

**Longer range when `Q≥10m²`.** Then all `y²<m` in (16) attain their unrestricted minima without (15). Indeed the Type II argument just uses `Q>6m y²`, and in Type I `n=6y²<6m` still gives `K−n²>nQ/6` for `m>18`; hence the first bound of (17) contradicts `J/z²≥n/z²≥6`. For `m≤18` the only allowed m is 11, and `n=54`, `Q≥1210` gives `K−n²>0` though not necessarily `>nQ/6`. In this case `D=6`, `z≤2` gives `4D² z²≤576<K−n²` already. ∎

## 9. Strict moves at the given split

Assume (15), or the last case of §8 with any `U²<m`. Let m grow, `U≥(log m)³`. Then at this **one** split there are `≫ U/log U` distinct y in (16) with a strict whole-debt move to another (16) of smaller minimum, relative to Dirichlet GRH as in §0. The number of distinct arrivals is `≫ U/log m`. Primality of Q and the squarefree residual support remain inputs; these conditions are not claimed for every active shift.

Take a prime `U/4<q<U/3`, `q≡1 mod 10`, `(−m/q)=1`. We have `≫U/log U` such primes. Indeed `(−m/q)=(q/m)` by reciprocity. The odd squarefree `m≡3 mod 4` is coprime to 10; the Jacobi character times any character mod 10 is nonprincipal. Insert a fixed nonnegative smooth bump supported inside `(1/4,1/3)` on the q/U scale. The standard smooth GRH explicit formula gives `O(√U log(2mU))` error in each von Mangoldt sum, also for the main term against just the mod-10 projector (cf. [SKEW §3](SKEW.md)); prime powers and the primes dividing m contribute `O(√U log U+log m)`. These are `o(U)` in this range. Thus the two projectors have a positive main term, giving the count.

Start at `y=3q`. For a representative `0<r<q` of a root of `−m mod q`, one of

    r, r+q, r+2q, q−r, 2q−r, 3q−r

is `±3 mod 10`. Indeed for `r mod 10` the first three cover `{3,7},{2,6},{1,5}` and the other three cover `{8,4},{9,5},{0,6}`. Choose any such z. Then `z<3q`, `q|G_z`, so **the next full credit `6QG_z` contains the preceding debt `3q`**. The first and second denominators both change (and the quotient stays five). One exceptional level from §8 costs at most one start and `O(log m/log U)` q as arrivals: at a fixed z all these q divide `m+z²<2m`. This is `o(U/log U)`; the same multiplicity bound gives the number of distinct arrivals. Thus the comparison is between actual unrestricted minima. There is no lower bound for the ratio beyond strictness.

Without GRH the six-residue step and its exception count apply to any supplied set of such q. If there is no exceptional y, even one q suffices. For example `q=3^(2a)` with `a≥1` works as a composite substitute when `m≡2 mod 3`, `3q≤U`: the unit square roots lift by Hensel, and for `q≡−1 mod 10` negating all residues in the table gives the same conclusion. This last assertion is not a prime-count estimate. None of these strict moves forces the terminal divisor.

## 10. Several moves into the Type I payment

Under the same Schinzel H input as §7, for any **fixed** j one may reach (13) by a chain of j strict whole-debt moves, keeping that section's WILD controls. Only the last move changes type. This is a separate programmed family, not a way to choose the next root on an arbitrary arrival.

Take `j≥1`, `y_j=3`. Choose primes `y_i≡3 mod 10` backwards for `i=j−1,…,1`, each sufficiently large compared with all later ones and the primes of §7. Require

    B ≡ (19−y_{i+1}²)/10 mod y_i.

This prescribes `m≡−y_{i+1}² mod y_i`. All §7 prime polynomials may be kept units: at the first new center `B=1` (successor 3) their values are nonzero rationals (`Q=−11/19`, `m=−9`, `p=115/19`, and the four in (14) are nonzero). At every later center B is negative with large magnitude, avoiding the finite set of roots of the same polynomials. Choose each new prime by Dirichlet beyond all prime divisors of the nonzero numerators and denominators there. Thus the §7 admissibility argument still applies and we obtain arbitrarily large prime inputs. Since `Q≍m²`, (15) holds eventually with `U=max(5,y₁)` fixed, and §8 gives every old minimum (16) on the list. Each new prescription supplies `y_i|G_{y_{i+1}}`. Finally `3|3QB` in (13). This proves the assertion. **The completion does not depend on the chain**, and the fixed-list supply does not iterate §9.
