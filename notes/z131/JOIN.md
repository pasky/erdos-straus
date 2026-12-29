# JOIN — a mixed payment from individually sterile labels

## §0

Result: At almost all hard primes one can first choose prime factors r,s of `9p+1` giving a classical Type II payment at `F=rs`, then construct **two strict whole-debt drops** with r,s as proper factors of the respective receiving labels m,n. Each `3 mod 4` divisor of t, m or n (namely t,q,m,s,n) is sterile on all three faces. This does **not** extend to products across labels: F pays on its middle face. Outside p the new denominators have arbitrarily small power overlap with the old ones (§2).

Label: PROVED relative to [CHARGE](../z129/CHARGE.md) §3, the elementary divisor bound, PNT and Mertens in fixed progressions, Elsholtz–Tao Thm 1.1 and Dirichlet GRH (external Lean check reported in [LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed), via its classical prime-character error. No effective onset. §1 elementary.

Scope: **Almost all**, by averaging p, with the same lift equations as [TWO](TWO.md), not its sampled population. No third strict transfer (the join need not credit c), no descent over levels, no pointwise supply, no improved ES exceptional estimate or priority claim. The actual payment is classical II2 (Elsholtz–Tao parameters `(1,B,9,D)`), with `9pD=p(F+1)/4` the middle face of F; it does not require the chain once F is known. The result is the compatibility with the sterile locks, **not** necessity of using two labels to solve ES at these primes.

Review: Independent cross-lab Opus [A](../../data/z131/xreview/REVIEW_JOIN_OPUS.md) `d9802e1f7` and [B](../../data/z131/xreview/REVIEW_JOIN_OPUSB.md) `ba143a5eb`, both ACCEPT-WITH-FIXES at `18a45b6a2`. Both checked §§0–5 by hand, including the three CHARGE interfaces and §§4–5 at exponent and multiplicity level. A replayed 411 s-face tests, 13 payments and 11 nondirect toy chains; B replayed 66 middle-face tests, 50 other-face pairs and three toy chains including two direct examples with debt searches below 5000 (not full minimum checks at the middle level). No reproof of the lock or analytic inputs, asymptotic-scale computation or priority audit. Subsequent fixes not independently reviewed.

Triage: NULL (positive example of a method, not a STATUS result).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|The split prime t in class 3 mod 4 and `s≡7 mod 8` dividing `9p+1` both exclude unit squares.|
|F2 numerator eight|(1) needs `4av`, not `8av`; the example classes happen even to give `72∣F+1`. The supply averages over large primes, with no prediction at 131,241.|
|F3 composites|Prime p used for character sums, locks, gcds and the face tests. No prediction at 4545.|
|F4 restricted|An explicit II2 subfamily, no universal claim even on that line or at 409,2521,3361.|

## 1. The tied test at one p

Write `m=4H−1, n=4b−1`, and take two Type II receivers as in TWO with multiplier one, coefficients 1 and g, so

    m | b²+4p,       n | c²+4pg,       g|b.

Choose coprime `r|m, s|n`, `F=rs`. For positive integers a,v, require

    4av | F+1,       r | v b²−4a,        s | v c²−4ag.                 (1)

Then `F|pv+a` since `(g,n)=1`. With `D=(F+1)/(4av), B=(pv+a)/F`, one obtains the integral denominators

    aBD,   pavD,   pBvD.                                              (2)

Indeed `4aBD=p+(a+B)/v`. This is precisely [z78 WILD_ES](../z78/WILD_ES.md) §6 II2, or [z127 FRESH](../z127/FRESH.md) §1.1's II test on `vp+a`. The root congruences in (1) **are** the residue test on this particular divisor, not a deduction from signs. The modulus of the class `−1` is `4av`.

Use `a=1, v=9, g=2` and primes `r≡41, s≡7 mod 72` with

    3b≡2 mod r,       9c²≡8 mod s.

In §4 the primes r,s dividing `9p+1` are chosen **before** the chain. Then `F≡−1 mod 36`, and `9pD=p(F+1)/4` is the middle face of the composite label `F|mn`. Neither prime is `−1` or `−p mod 36` for hard p (then `p≡1 mod 24`), so neither suffices by the two individual tests of FRESH at these a,v. **Any** divisor of `9p+1` in either class would suffice independently. For the latter class `f≡−p mod 36`, put `B′=(9p+1)/f, D′=(f+p)/36`; the Type I identity is `4/p=1/(B′D′)+1/(9D′)+1/(9pB′D′)`. In particular at almost all these p even a *single other prime* `≡35 mod 36` works by the same prime-divisor moment as below. Compare also [z126 WILD2](../z126/WILD2.md) §6's different class `11 mod 36` at `9p+1`.

## 2. Simultaneous conditions

Take primes p in the six Mordell classes in `(P,2P]`, `X=P^.05, L=log P`. For every fixed `ε>0`, at relative density one there are distinct primes `t,r,s,q,l`, and integers H,b,c, with

    L¹⁰<t≤2L¹⁰,   t≡3 mod 8,      r,s as in §1,    r,s≤P^.001,
    m=rq=4H−1 ∈ (32X,64X],        n=sl=4b−1 ∈ (4X,7X],
    q≡3 mod 4,    l≡1 mod 8,      X/4<c<X/3,

such that (1) holds as specified, and the direct levels

    k₀=(p+4H²)/t,       k₁=(p+4H²b²)/m,       k₂=(p+2b²c²)/n         (3)

have exhibiting Type II lifts of (credit, unrestricted minimum debt)

    (1,H) → (H,b) → (b,c).

Here as in TWO at `0<k<p, k≡3 mod 4, x=(p+k)/4` minimize `u/d`, `d=(u,x/G)` over positive integral `G|x, u, k|T+4Gu²` for either `T=1` or p; credit is `Gd`. The exhibited lifts use `T=p`, `(G,u)=(1,H),(1,Hb),(2,bc/2)`. Moreover:

* For **every** divisor `z≡3 mod 4` of t,m or n (namely `t,q,m,s,n`), no ES solution at p contains any of `(p+z)/4, p(z+1)/4, p(pz+1)/4`. None contains any `x_i=(p+k_i)/4` either.
* Put `C=(t+1)/4`, `x₁=HI, x₂=bV`. Then

      gcd(9DB, C x₀ H I b V) ≤ P^ε.                                  (4)

  Thus (2) reuses no larger factor away from p of **any** of the denominators in the old identities `4/p=1/x_i+1/(pC_i)+h_i²/(p Z_i)` with `(C_i,h_i,Z_i)=(C,H,Cx₀),(H,b,I),(b,c,2V)`. Here b is even. This is a denominator comparison, not a ban on sharing factors of labels: F intentionally uses both r and s.

More precisely, for any fixed `0<α<.001`, **every** indicated pair r,s above `P^α` dividing `9p+1` admits this realization apart from a relative `o(1)` of the p. For fixed α this can be vacuous. Given `δ>0`, choosing α sufficiently small guarantees a pair on at least fraction `1−δ` for all large P, giving the density-one assertion without a fixed lower power. No uniformity as α decreases is needed.

## 3. Individual faces

For unconditioned p as in §2, apart from relative `o(1)`, at most `L⁶` labels z pay on any of the three faces. Indeed each denominator fixes at most one z per face, giving at most `9f(p)` paying (z, face) pairs for `f(p)` solutions; `f(p)≤L⁶/9` suffices. Apply Elsholtz–Tao Thm 1.1 and Markov as in [z129 PIVOTS](../z129/PIVOTS.md) §4. This will suffice for `t,q,m,n` by multiplicity, but **not** for s.

For primes `P^α<s≤P^.001` of our class with `9p≡−1 mod s`, `p(s+1)/4` is sterile for `s≥79`. Indeed put `N=(s+1)/4`. Since `(s,pN)=1`, splitting the remainder `s/(pN)` into two unit fractions requires coprime positive `d₁,d₂` with `d₁d₂|pN` and `s|d₁+d₂`, as in [SMALL](SMALL.md) §1. Without p their sum is at most `N+1<s`, so `s|pa+b′` with `ab′|N`. Thus `9b′≡a mod s`. Equality forces `9|N`, impossible. Otherwise `b′>s/9`, so writing `ab′w=N` gives `aw≤2` and `s|4a²w−9∈{−5,−1,7}`, impossible for `s≥79`.

At the other two faces use the divisor-ratio test on `pX_s` or `Y_s` modulo s, `X_s=(p+s)/4, Y_s=(ps+1)/4` (factor the two-unit-fraction equation). A hit requires

    p^i A/B′≡−1 mod s,        AB′E=Z,

where `Z=X_s, i=0,±1` or `Z=Y_s, i=0`. Eliminate a largest of the three factors A,B′,E, leaving two factors u,v with `uv≤Z^(2/3)`. This gives a monomial in u,v with nonzero exponents of absolute value 1 or 2, using

    p≡−1/9,     X_s≡−1/36,     Y_s≡1/4        mod s.

If `u,v<s^.1`, the relation holds over the rationals by size. This is impossible at Y by positivity, and at X because `3∤X_s` (`s,p≡1 mod 3`): if the eliminated digit is j in `1,−1,0`, negativity needs `i+j` odd, giving nonzero 3-valuation `−2(i+j)`.

Otherwise, say `v≥s^.1`. For fixed u the admissible v occupy at most two classes mod s, with reciprocal sum `≪s^−.1+L/s`. For fixed u,v the count of p is `≪P/(suv)` even ignoring primality: `uv|Z` imposes one class mod uv since `(s,uv)=1`, and `suv≪s(Ps)^(2/3)=o(P)`. Sum harmonically over u, then over s: the total is `≪P L² P^(−.1α)=o(P/L)`. This is the short-factor argument of [z128 CROSSPAY](../z128/CROSSPAY.md) §§3–4 with a different rational residue. Sterility on these other two faces is only an **averaged, asymptotic** assertion. The saving `P^(−.1α)` must beat `L³` even for this step, numerically vacuous at accessible scales; [review A](../../data/z131/xreview/REVIEW_JOIN_OPUS.md) §2 gives small examples of hits on both faces.

## 4. Supplying the locks with p averaged

Work within any one hard class mod 840. For each of the r,s classes, count prime divisors of `9p+1` in `(P^α,P^.001]`. The mean is `μ+o(1)`, `μ=log(.001/α)/φ(72)`, and variance `≤μ+o(1)` by Mertens in progressions and the GRH progression estimate for one or two such primes. Each condition costs `1/(r−1)` or `1/(s−1)` and distinct ones multiply up to power-small errors. Thus Chebyshev gives the asserted supply by taking α small. The same proof applies to `35 mod 36` in §1. The expected number of pairs r,s is `O_α(1)`.

Fix r,s and condition on their divisibilities. For **each** allowed t, condition further on any unit class of p mod t with `−p` square there and `9p+1` nonzero there. For p in this progression arrange H in one root class `4H²≡−p mod t` avoiding `4H≡1 mod t` (one orientation works), and `(H,C)=1` by requiring `m≠−1 mod j` for primes `j|C`. Fix just one unit class of q mod `4t rad C` meeting all these requirements and `q≡3 mod 4`. This is possible since C is odd, `r>C`, and the restrictions are on `m=rq`. Count primes q in that class with m in §2's band, and primes l as there with `3b≡2 mod r` (equivalently `3sl≡5 mod r`), in one unit class mod `8r`. The counts are respectively

    Q≥(X/r)L^−O(1),       J≫X/(srL)

by GRH, since the moduli are at most `P^(.001+o(1))` against lengths `≥P^.049`. They are disjoint by their classes mod 4. For each l use all c in the given interval with `9c²≡8 mod s`, in just one orientation; it exists since `(2/s)=1`. Their number is `K≍X/s`.

The remaining event for a trial `(q,l,c)` is

    4p≡−b² mod q,       8p≡−c² mod l.                               (5)

For each b discard `q|b`, at most `O(1)` such q by the size of their product. Likewise discard `l|c`, at most `O(1)` c **per l** since c runs over a single class mod s in length less than sl. Also discard `q|9b²−4` or `l|9c²−8`, at the same costs. Thus no successful trial has `ql` sharing a prime with `9p+1`.

Use the model of independent uniform nonzero p-digits at q,l. Each event costs `1/((q−1)(l−1))≍rs/X²`. This reproduces the first and second moments of the trial count with relative errors `O(P^−.25)` by GRH: incompatible prescriptions are impossible, and any compatible joint modulus including `840rst` is `≤P^(.203+o(1))`. Indeed up to modulus `P^.22` the usual `O(√P L²)` log-weight error and partial summation give this relative error even for individual classes. All probabilities below are on primes in the conditioned progression.

The mean M has `M≍QJKrs/X²≥P^(.048−o(1))`. To bound the model second moment, pairs with disjoint primes contribute at most the squared model mean. At fixed l each l-digit permits at most two c: at most two residues solve the quadratic, and the candidates are distinct modulo l since their differences are multiples of s and smaller in magnitude than sl. At fixed q each q-digit likewise permits at most two b since they lie in one class mod r over length less than rq. Thus with just q shared, after fixing a successful trial, only `O(1)` possible other l remain and their sum of conditional c-event probabilities is `O(1)` per l. With just l shared there are `O(1)` possible c and the other q-events cost `O(Qr/X)=O(1)` in sum. With both shared the conditional count is bounded too. These contributions are `O(M)`, so the relative variance on the actual primes is `O(1/M+P^−.25)`.

The old faces of `q,m,n` remove `O(L⁶)` successes on the good primes of §3. For each q at most two b and then at most two c work. For each l, b fixes q up to `O(1)` possibilities since `q|4p+b²` and `q≥P^.049`; again at most two c. The same multiplicities apply for m and n respectively. We handle t and the exceptional-set bookkeeping after (4).

## 5. No large denominator retained

Take `0<η<min(.001,ε/20)` and require `(t,D)=1` throughout this section. We can discard trials with `gcd(D,Hb)>P^η` at negligible relative cost `P^(-η/2+o(1))` in M. Indeed if `d|D` exceeds `P^(η/2)`, `d|H` costs one additional class of q mod d (`d` necessarily coprime to `4t rad C` for odd d, and C odd; at 2 take the class mod 4d instead). Here `(D,rs)=1` and `(H,C)=1`. In fact `72|rs+1`, so D is always even and the 2-part must be included. The elementary interval count in the resulting progression costs proportion `≪L^{O(1)}(1/d+r/X)` among q, since `D≤P^.002`. For `d|b` the class is `sl≡−1 mod 4d` in addition to the l progression, costing `≪L(1/d+rs/X)` (at 2 there is at most an extra constant). Sum over `P^{o(1)}` divisors.

For a remaining trial condition also on (5). For `A=x₀,I,V` respectively,

    t x₀=p C+H²,        m I=p+H b²,       n V=p+(b/2)c².              (6)

The event `gcd(A,D)>P^η` costs `P^(−η+o(1))`: each candidate common divisor d above the cutoff divides the right side, prescribing one class for p mod d. For the first equation `(C,H)=1` ensures the coefficient is a unit if possible. We have `(D,rstql)=1`: `36D=rs+1`, t was excluded above, and `D≤P^.002<q,l`. Thus the overlap with the old modulus costs at most 840. Use the same GRH estimate as §4 (`d≤P^.002`).

For `A=H,b,x₀,I,V`, a divisor `d|gcd(A,B)` must divide respectively

    H,  b,  9H²−C,  9Hb²−1,  9(b/2)c²−1.

These are nonzero and `≤P^(.15+o(1))`. For each such `d>P^η`, `d|B` requires the full `rsd|9p+1`, **including extra powers** at r,s; it is impossible if d meets t,q,l. Thus the modulus grows by at least `d/840` after (5), and stays `≤P^(.253+o(1))`. Here we only need the conditional upper bound `≪P^{o(1)}/d`, not §4's relative error `O(P^−.25)`. GRH gives this by the ratio of totients since the `O(√P L²)` log-weight error is smaller than the main term uniformly for moduli `≤P^(1/2−δ)` for any fixed `δ>0`. Summing the divisor choices gives the same negligible bound. These checks and `C=L^{O(1)}` imply (4) by multiplying the pairwise gcd bounds.

Consequently for fixed t and each allowed p-class there, except for conditional probability `O(P^(−η/3))` by Markov and §4's variance bound, at least `M/2` successes remain before the face exclusions. Average the classes at t (ignoring p with t not allowed), sum over `O(L¹⁰)` t and then over r,s with expected pair count `O_α(1)`. This loses relative `o(1)` of the hard primes. For each retained p and pair, `≫L¹⁰/log L` primes t in the band are `3 mod 8` with `−p` square by GRH at fixed p (the twist ramified at p is nonprincipal); `O(L)` divide `D(9p+1)` and at most `L⁶` pay on the three faces. Use any surviving t. By §3 and the multiplicities in §4 some trial survives all exclusions.

Finally (5) plus the r,s conditions give integrality in (3) and (6). The k are direct since the numerators in (3) are `p+o(p)` and the labels exceed one and are `3 mod 4`. The gcds follow from `(H,C)=1` and `(b,I)=(c,V)=1` by (6). For each row the CHARGE §3 lock applies: `R=Gu²≤p^(.2+o(1))`, `x/k≤p^(.05+o(1))`, debt `≤p^(.05+o(1))`, `k≥p^(.95−o(1))`, so both left sides there are `≤p^(.7+o(1))`. Thus all minima and the exclusions at each `x_i` are exact. This completes the proof.

The remaining issue at a prescribed prime is the joint digit event (1). For example this choice of a,v needs a divisor `≡−1 mod 36` of `9p+1`, even before asking for the chain. Spacing of the c roots on log-power arcs in [COVER](COVER.md) is not an exact residue prescription at a power-sized s. None of the large trial counts above is a pointwise lower bound for paid outputs.
