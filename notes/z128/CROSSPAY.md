# CROSSPAY — a Type I search from a divisor of the old inverse minor

## §0

Result: §1 tests a subfamily of the standard Type I parametrization at **different** additive levels using old-level divisors, without factoring the new budgets. This is an arithmetic search, not a REMDESC graph edge. Neither a Type II root nor its failure is needed.

Result (§2): Fix `0<η<.01`, `c=c₀η` for an absolute `c₀>0`, `L=log p/log log p`. In infinitely many dyadic ranges `(P,2P]`, at least `P^(1−η)` primes p are 1 modulo every integer through `c log p` and admit `≥exp(cL)` BANK-shaped starts at a common prime `p^c<k<p^η` constructed with the family. All three old faces are empty. Even with the exact same `G=1` start the search finds outputs on both sides of k. Each output additive denominator has just one unordered completion, of Type I.

Result (§6): For fixed `0<c<1`, at most `P^(1−c/2+o(1))` primes in `(P,2P]` admit the integral-R search hit of §1 at any `k≤P^.16164` with `ω(X)≥c log P/log log P`, even for composite k.

Label: §1 PROVED, elementary (quadratic reciprocity for the Jacobi remark). §6 PROVED rel. Mertens, Stirling and the divisor bound, adapting [SCARCITY §§2,4.1](SCARCITY.md) at `35f2d156f` (also the pin for (9) and the label dictionary below). §§2–5 PROVED rel. PNT in fixed progressions, Linnik, quadratic reciprocity, the divisor bound, Siegel's real-zero bound and Gallagher (G0),(G1) with the provenance and qualifications of [H4_NOT_POLYLOG §5 Lemma 7b](../../H4_NOT_POLYLOG.md). Ineffective. See also [SIGNED §1](../z127/SIGNED.md), [LIFT §2](../z127/LIFT.md) and [REMDESC §1](../z116/REMDESC.md) for the payment and state dictionaries. The square-root supply on this family is checked directly; no analytic input from BANK.

Scope: Sufficient condition at one prime, realized on a constructed family. Not on every BANK output; the exponents and multiplicities depend on η. No assertion that the condition holds somewhere for each prime; no ES or large-prime proof. No priority claim.

Review: Cross-lab Opus, all ACCEPT-WITH-FIXES. [A](../../data/z128/xreview/REVIEW_CROSSPAY_OPUS.md) `ef2ed8155` on `9324823c6`: §§0–1 only, by hand and 36 hits plus root-free and Jacobi checks. [B](../../data/z128/xreview/REVIEW_CROSSPAY_OPUSB.md) `f1656cec2`, [C](../../data/z128/xreview/REVIEW_CROSSPAY_OPUSC.md) `4ff10bb51` and [D](../../data/z128/xreview/REVIEW_CROSSPAY_OPUSD.md) `a17188180` on `d9424cb82`: §§1–6 by hand, screens (D lightly), SCARCITY references and the (G0),(G1) application at the level of stated inputs and parameters, not their proofs or provenance. Independent §1 replays (187 forward and 194 converse, 172 random, 728 bounded, respectively), §2 toy constructions, B/C static tests and C's 9,903 checks of (7). No end-to-end numerical check of the asymptotic exclusions or onset. Sign typo and scope fixes applied; not independently re-reviewed.

Triage: BARRIER-SCOPED

§6 confines this search from rich levels `k≤P^.16164` to a power-saving exceptional set. §2 shows the set can have size `≥P^(1−O(c))`; the exponent loss is linear in c up to constants.

STATUS delta: none.

| Screen | Check |
|---|---|
| F1 odd square | For an odd square p with `(p,k)=1`, every prime of X has Jacobi sign + at k by reciprocity from `4X=p+k`, including 2 by `k≡7 (8)` if it occurs. Thus `−X/G` has sign −, whereas (2) forces sign + (§1), even without a root assumption. Not about scaled triples. |
| F2 numerator eight | The transfer uses the actual factor 4 in `nk−1=4m`, `nf−1=4kQ` and `4X=p+k`. It does not impose an extra factor of two. No implication for 8/131, 8/241 or C-even zeros. |
| F3 composites | The exhaustive payment dichotomy (7) uses prime p; no prediction for II at 4545. |
| F4 restricted | No assumption of ★, López or a fixed-gcd solution, in particular none at 3361 or 2521. The constructed owner and additive offset both grow. |

## 1. The transfer at a prescribed prime

Take a prime `p≡1 (4)`, `3≤k<p`, `k≡3 (4)`, `X=(p+k)/4`. Choose squarefree `G|X` and positive `a|X/G`. Put

    Q=G a²,   R≡−X/Q mod k,   f=k+4QR,   N=X+QR.                   (1)

Require integral R of either sign and `f>0`, so `4N=p+f>0`. We have `(X,k)=(p,k)=1`, so all divisions modulo k are by units. In particular `Q|X²` and `k|N` since `QR≡−X`. As `Ga|N`, we have `kGa|N`. Thus the new owner `D=kQ` is fully funded: `D|N²`.

**Test.** For any positive `n≡3 (4)` with `pn≡−1 mod k`, put `m=(nk−1)/4`. If

    Q | m,           4kQ ≡ −1 mod n,                                (2)

then one of the two representatives `−k<R<k` in (1) gives a genuine Type I solution containing N. The test only uses the old factors and n. In fact take

    R = (k−m/Q)/n,          f=(4kQ+1)/n.                            (3)

Conversely **within the integral-R family (1)** a payment on this owner, i.e. `f|4kQ+1`, yields (2)–(3) with this quotient n. The **same n** may work at many different Q. Equivalently, try the divisors `Q|gcd(X²,m)` at `−1/(4k) mod n`: `Q|X²` is equivalent to `Ga|X` on writing Q uniquely in this way. The modulus n also determines the integer m whose divisor is needed.

**Proof.** From (2), `m≡kQ mod n` and `(Q,n)=1`, giving integral R. We have `k+4QR=(4kQ+1)/n` and `QR≡1/(4n)≡−X mod k`, since `nQR=kQ−m≡1/4 mod k`. In particular R is nonzero and `R=k/n−k/(4Q)+1/(4Qn)` lies strictly between `−k/4` and `k/3`. Conversely `nf=4kQ+1` in (1) gives `n≡3 (4)`, `pn≡−1 mod k`, `m=Q(k−nR)`. If `R>0`, then `m>0` gives `n≤nR<k`, so n is the least positive representative in its class. Negative R can use the same n.

For the promised payment put `d=kG`, `c=N/(da)`, `b=nc−a`. Then

    4dab=n(p+f)−4kQ=pn+1,          a+b=nc.

Thus b is positive and `N=dac, dbc, pdab` solve `4/p` by substitution. They are Type I since `p∤dab` and `p∤c` (otherwise all three denominators would be multiples of p, impossible). The multiple of p is **always** `p(pn+1)/4`. The inverse label n here is not the old II level k. If `n<k`, a negative displacement requires `4Q<n` and there is at most one such Q by (2). ∎

**Scope and credit.** The final identity is the standard Elsholtz–Tao Type I parametrization (2013; see [GEOM_LATTICE §2, Thm 1](../z84/GEOM_LATTICE.md)). The search selects the subfamily with multiplier n, `d=kG`, owner `da²=kQ`, `Ga|X` and `Q|N−X`. It finds the needed factors without factoring N. It is not a new solution class or a REMDESC graph edge. The direct Type I test at X with this n asks for `m|X²` since `nk=4m+1`. The key identity is `(pn+1)/4=nX−m`: given `Ga|X`, the weaker `Ga|m` suffices for `kGa|(pn+1)/4`. Together with `n|4kQ+1` this also gives a Type I triple: `b=(pn+1)/(4kGa)` and `n|a+b` since `4kGa(a+b)≡4kQ+1 mod n` and `4kGa` is a unit. But R need not then be integral; §6 concerns (1)–(3), not this relaxation.

**Relation to BANK.** In Jacobi notation, `4kGa²≡−1 mod n` gives `(−kG/n)=1`, hence `(n/k)=(G/n)` by reciprocity. Therefore `(−pG/k)=(n/k)(G/k)=(G/(4m+1))=1`: each odd prime of G divides m, and if `2|G` then `4m+1≡1 (8)`. Thus `−X/G` has sign +, also in the weaker test. For prime k this forces the II root `4Gu²≡−p mod k`; for composite k the sign alone need not suffice (e.g. `p=233,k=35,n=3,Q=1` satisfies (2) but 3 is not a square modulo 35). If a root exists then `R≡(u/a)² mod k` for every lift. Neither u nor its failure to divide `X/G` enters the Type I proof.

Example: `p=15121`, `k=131`, `X=3813`, `(G,u,v,e)=(1,36,95,3)` in the floor-lift start of [BANK §8](../z127/BANK.md). Here `36∤3813`. With `a=1`, `n=7`, `m=229` we have `R=−14≡36² mod 131`, `f=75`. The triple is `3799,767398,400131902`. These checks use just substitution and trial division for primality.

## 2. Simultaneous crossing on a family

**Theorem.** Fix `0<η<.01`. For `c=c₀η` with some absolute `c₀>0` and arbitrarily large P, at least `P^(1−η)` primes `p∈(P,2P]` are 1 modulo every integer through `c log p` and have the following property. Write `L=log p/log log p`. At **one prime** `p^c<k<p^η`, `k≡3 (4)`, with `ω(X)≥cL`:

* No triple contains **any** of `X, p(k+1)/4, p(pk+1)/4`.
* At least `exp(cL)` distinct squarefree `G|X`, `G<p^η`, including 1, give starts of the [BANK §8](../z127/BANK.md) shape via its floor at this constructed k: `0<e<u<k/2<v`, `X/G=uv+ke`, `k|u+v`. Even `u/gcd(u,X/G)>k^.48`. The prime factors of X generate a subgroup of odd index modulo k.
* For each such G the §1 search succeeds at some `k<f<p^η`. Even at `G=1`, keeping exactly the same `u,v,e` (which the test does not need), one has at least `exp(cL)` choices of **different** `f>k`, and one `0<f<k`. The auxiliary paid a can change. All use **one and the same** prime `n=exp(Θ_η(L))` in (2), the least positive representative of `−1/p mod k`.
* For each of these shifts, N has exactly one unordered completion, the indicated Type I. Distinct shifts yield distinct triples. No claim of uniqueness at the common p-multiple.

Thus the starts satisfy [SCARCITY §4 (9)](SCARCITY.md), for sufficiently small c, without requiring a specific primorial. These are **not** shared-label moves in that section's graph: even the other two labels of each start differ from every output mark label (§5). This gives no bound on graph paths of two or more incidence steps. Neither the population nor its exponent is claimed sharp for that graph obstruction. A positive fraction of the full prime population is not asserted.

### 2.1. Preparing the common n and k

Let Y grow, `W=lcm(1,…,⌊Y⌋)`. Start with w primes `q≡1 (3)` in `(Y,2Y]`, taking them all, so `w∼Y/(2 log Y)`. Take a prime `n≡−1 (120)` in `[2^(w/4),2·2^(w/4)]`. Delete from the w primes all divisors of `n²−1` (at most `O(log n/log Y)=o(w)`); let H be the product of those left. Thus `log W∼Y`, `log H∼Y/2`. By pigeonholing the divisors of H modulo `n²` there is a set S of at least `2^(w/2−o(w))` divisors all in one unit class l. Fix `s∈S`.

Take a prime `B≡1 (3)` in `[n^.25,2n^.25]` avoiding `n²−1` (fixed-AP PNT). By Linnik take a prime `A≡1 (3)`, `n+1<A≤n^O(1)` with `A l≡B mod n`; use the lift of `B/l mod n` between `2n` and `3n` modulo `n²`, forcing `A>n+1`. The restrictions to `1 mod 3` on primes of HAB just fix a convenient prime pool; no extra sign property is needed. Our Q choices are

    B²;         A² s t,   A² t²    (t∈S).                          (4)

All are `B² mod n`, and the A choices agree even modulo `n²`. The squarefree parts G of `A²st` are distinct as t varies (symmetric differences of supports). Every `A²t²` and `B²` has `G=1`. Count `A²s²` just once when `t=s` occurs in both lists.

Choose k prime in the following classes:

    k≡3 mod 8,    k≡1 mod 3 and mod 5,
    k≡−1/(4B²) mod n,       k≡1/n mod H³A²B².                     (5)

This gives `4Q|nk−1` and `n|4kQ+1` for every Q in (4). In advance of choosing k, specify its unit residues also at primes `7≤q≤Y`. We want `k≠−1 mod q` and `f=(4kQ+1)/n≠−1 mod q` for `Q=B²` and **both** A choices for each retained t. For each t at most four units per q are forbidden. Independent uniform choices meet all requirements for that t with probability at least `∏(1−4/(q−1))≥Y^(−O(1))`, using `Σ_{q≤Y}1/q=O(log Y)`. The expected retained count is at least `|S|Y^(−O(1))=exp(Ω(w))`, so some choice retains this many t. Hereafter keep just those t. At 3 and 5 the f exclusions hold automatically since `n≡−1` and the Q are units there. Also `f≡3 mod 8` since Q is odd.

To fix the scale, strengthen `k≡1 mod 3` to `k≡1 mod 3^h` for the first h with `3^h>exp(10000Y)`. All constraints are compatible reduced classes; Linnik gives

    10000Y < log k ≪ Y,          W H⁴ A² B² n < k^.001.             (6)

Every `f` is in `[k^.999,k^1.001]` for large Y and differs from k: for `B²` it is smaller, and otherwise larger. Distinct Q give distinct f.

### 2.2. The prime progression

Choose `P=k^C` for a sufficiently large constant C depending on η. Use a single progression for p modulo `D₀=W H⁴ A² B² n k²<k^2.001`:

    p≡1 mod W,                 pn≡−1 mod k²,
    p≡−k+4H³ mod H⁴,           p≡−k+4A mod A²,   p≡−k+4B mod B².

At n choose any unit avoiding `−k,−1/k,−f` for every f. There are at most four forbidden classes: the A choices agree modulo `n²`, so their `f=(4kQ+1)/n` agree modulo n, and `B²` gives at most one more f class. This is a reduced progression. In it the following table is exact. Each row gives the entire part of the integer supported at primes of `D₀`; call that part D and the remaining unit factor T.

| integer `D T` | D |
|---|---|
| `X=(p+k)/4` | `ABH³` |
| `Z=(pk+1)/4` | `1` |
| `N=(p+f)/4`, `Q=A²st` or `A²t²` | `kQ/A` |
| `N=(p+f)/4`, `Q=B²` | `kB` |

Indeed the entries are odd and units at the odd primes of W and at n. For Z use `1−k²≠0` modulo each prime of HAB by the choices avoiding `n²−1`. For N use `nN=nX+kQ−m`: at primes of H, `H³|X,m` so the valuation is that of Q, at most two. At A and B the valuation of X is one and that of m at least two. Exactly one of A,B divides Q and does so twice. At k, `nN=(pn+1)/4+kQ` has valuation one. This proves the table. In particular every `Ga|X` for `Q=Ga²` in (4).

**Actual starts.** By (5) and reciprocity, `(n/k)=(−k/n)=1`, hence `(−p/k)=1` and `(X/k)=−1`; this gives the subgroup assertion since k is prime. For all G in (4), `(G/k)=(−k/G)=(−n/G)=(G/n)=1` by the common residue of s and t (trivial for `G=1`). Thus take the unique `0<u<k/2` with `4Gu²≡−p`. Put `j=⌊(X/G+u²)/(ku)⌋`, `v=jk−u`, `e=(X/G−uv)/k`. The floor gives `0≤e<u` and `v>k/2` by `Gk²=o(P)`. At `G=1` this is a single fixed start for each p, independently of t. Every selected Q pays by (1)–(3). We now exclude unwanted payments, **including all other completions at N**.

## 3. Counting losses inside this progression

Here the estimates over possible inputs serve only to construct examples, not to infer a pointwise result for arbitrary p. We give details to separate the cost of a new divisor from that of the factors fixed in §2.2.

For prime p and a slot `V=(p+h)/4<p`, `h>0`, there are two exhaustive tests:

    II: a ratio of divisors of V is −1 mod h;
    I:  some U|V² has 4U≡−1 mod h.                                 (7)

Indeed `(hy−pV)(hz−pV)=(pV)²`. Split the p's one on each factor or both on one, use `p≡4V mod h` and `(h,pV)=1`. In I designate `p²U` as the factor with both p's: its congruence is `pU≡−V`, giving (7). For each U this determines the unordered completion uniquely. Equivalently, without distinguishing types, test signed divisor ratios of `pV` against `−1`. For the other two slots in §2's first bullet, subtract the unit fraction to obtain residuals `k/(p(k+1)/4)` and `k/Z`, respectively. Each again requires a divisor ratio of its reduced denominator equal to `−1 mod k` by the same two-factor identity.

**Common estimate.** At X use signed ratios of `pX` modulo k, at Z signed ratios of Z modulo k, and at N use (7) modulo f. Each prime factor of T in the §2.2 table, counted with multiplicity, can be assigned a digit `−1,0,1` for the ratio tests, or `0,1,2` for the divisor of the square. Group them by digit into three positive integer factors with product T, allowing 1's. The analogous choices on D, and on the extra p at X, cost `k^o(1)` possibilities by the divisor bound. All estimates are for large k with C fixed.

Eliminate a largest group of T, denoted w′, leaving factors z and y. At X and Z substitute `T≡−1/(4nD)` or `1/4` respectively modulo k. Thus for given fixed digits the test is a monomial congruence in z,y with nonzero exponents of absolute value 1 or 2 (subtract the eliminated digit). At N, when the largest group has digit zero, the test already has this form modulo f. All letters are units at the test modulus for prime inputs; when overcounting by integers keep the unit restrictions as needed.

In any of these monomial tests, having either remaining factor at least `k^.1` costs at most

    (P/D₀) k^(−.1+o(1))                                           (8)

possible p. Indeed `zy≪(Pk)^(2/3)≪P/D₀`. For fixed z,y, `zy|T` specifies one class of the progression parameter modulo zy since T varies with step `D₀/(4D)` (or `kD₀/4` at Z) and is prime to `D₀`. Thus the count is `≪P/(D₀zy)`. Fix the other factor and sum reciprocals of the large one: it is in at most `2^ω(h)=k^o(1)` classes modulo `h=k` or f by elementary root counting at odd prime powers. The reciprocal cost per class through `O(Pk)` is `O(k^(−.1)+log(Pk)/h)`. The remaining harmonic sum costs `O(log(Pk))`. This proves (8).

At N with largest digit nonzero, first fix z,y. The largest factor w′ varies in the resulting progression with step `D₀/(4D)`, and is confined by (7) to `k^o(1)` classes modulo f. Since `k∤f`, the step has gcd with f at most `D₀/k²<k^.001` (even if k remains in the step). Thus the number of possibilities is

    ≪ k^o(1) (1 + P k^.001/(D₀zy f)).

Summing gives a smaller bound than (8) since there are `≪(Pk)^(2/3) log(Pk)` pairs. All factors, not just ones below the modulus, have been allowed.

## 4. What the small groups force

It remains to consider `z,y<k^.1`, with largest digit zero at N. After the substitutions below, each equality modulo k or f holds over the rationals if it holds at all: the absolute numerator and denominator of the monomial before reduction are `<k^.6` for large k. Indeed the two small groups together cost at most `k^.4`, and the fixed parts apart from k are bounded by (6) even after a bounded number (at most ten) of multiplications. Both moduli exceed `k^.99`.

* **X.** A signed ratio is `p^i T^j` times a positive word on D,z,y after elimination, `i,j∈{−1,0,1}`. Substitute `p≡−1/n, T≡−1/(4nD)`. A negative rational requires `i+j` odd, hence `±1`. It cannot equal −1 since the prime n divides none of `4Dzy`.
* **Z.** All substituted factors are positive, impossible.
* **N.** Write `D=kD′`. Substitute `k≡−1/(4Q) mod f`. In II orient the ratio so the k exponent is nonnegative. It must equal one for negativity; then the signed word on `D′,z,y` must equal `4Q`, impossible since N is odd. In I the k exponent must again be one. The remaining positive product must be Q. All primes of Q divide `D₀`, whereas T is coprime to `D₀`. Thus the only possible U is precisely `kQ` in (7). It is funded by (1).

**Static old face.** Put `J=(k+1)/4`. A signed hit on `pJ` without p is impossible since `2J<k`. With p, after cancellation and orienting, we need `nb≡a mod k` with `ab|J`. Equality would force `n|J`, impossible from `k≡−1/(4B²) mod n` and `1<4B²<n`. Otherwise `nb−a=i k` with `i≥1`. Hence `b>k/n`, `d=J/b<n`, `a≤d`, and `n(k+1)=4d(a+ik)` gives `k|4da−n`, impossible since n is odd and `4n²+n<k`.

**Unpaid factor.** `4nG u²≡1 mod k` gives `u≥√(k/(4nG))`. Exclude `gcd(u,T)>k^.01` in the X row. Since p modulo k is fixed on the progression, G determines u, with `k^o(1)` possibilities in total. For each u this costs `≪(P/D₀) k^(−.01+o(1))` by summing the progression counts over divisors of u above the cutoff, prime to `D₀`. The fixed D is below `k^.001`, proving the claimed `k^.48` bound. In particular `e>0` since `X/G≡ke mod u`. The same estimate applies if one actually changes lifts to `a r` with `0<r<k/2`, `r²≡R mod k`: use `4nQ r²≡1` and `gcd(ar,X/G)=a gcd(r,X/(Ga))`. This change is **not needed** in (1).

## 5. Realizing primes and checking the labels

The prime input gives `≫(P/D₀) k^(−.005)` primes in this one reduced class for large k. Apply [H4 §5 Lemma 7b](../../H4_NOT_POLYLOG.md) (G0),(G1) with conductor cutoff `U=k³>D₀` at P and 2P. Take `C=C₁/η` with `C₁>6` absolute, large enough that `C≥10` for §3, `C≥18c_G` for `U^(6c_G)≤P` (`c_G` is the exponent constant in (G)), and both error estimates below hold.

Use orthogonality on the log-weighted prime count. All bounds in this paragraph are for the numerator **before division by `φ(D₀)`**. The main term is P unless the possible exceptional conductor divides `D₀`; then it is `P−ψ(p)((2P)^β−P^β)/β`, with ψ evaluated on the fixed class. This is at least `P(1−P^(β−1))≫P min(1,v)`, where `v=(1−β)log P`, by integrating `t^(β−1)` over `[P,2P]`. Each primitive character induces at most one character at `D₀`, with total correction `O(φ(D₀) log D₀)` from omitted primes. At each endpoint (G0) costs at most `O(P)(exp(−C/(3κ_G))+o(1))<P/10`. In the exceptional case (G1) costs `O(vP)(exp(−C/3)+o(1))` per endpoint; since `v≤C/(3κ_G)`, this is less than a tenth of the lower main term for C sufficiently large. The little-oh terms are for fixed C, as k grows. Siegel gives `1−β≫k^(−.003)` here (exponent .001 at conductor ≤`k³`), absorbing the omitted primes and the final logarithm for unweighting. Dividing by `φ(D₀)` and `log(2P)` gives the stated prime input. No effective onset is claimed.

There are `k^o(1)` rows, so (8) and the unpaid-factor losses together cost `≪(P/D₀) k^(−.01+o(1))`. This leaves at least `P^(1−η)` primes since `D₀<k^2.001` and `C=C₁/η`. Since `log k≍Y`, `log p∼C log k` and `log log p∼log Y` for fixed η, the estimates in §2 give all sizes and multiplicities, after decreasing the absolute c₀. Distinct f give distinct triples because N is their least denominator: `N<p/2` and in the formula of §1 `b=nc−a>a` by `nN>2kQ` (here c denotes the integer in that formula).

Finally the other two labels on each old start are `(p+4Gu²)/k≍p/k` and `(p+4Gv²)/k≍p²/(G u² k)` since `G k²=o(p)` and `uv=X/G−ke`. They exceed all new `n,f`. The output labels are n, f and `(1+4kG b²)/n`; the latter is `≥p²/f` by multiplication of the two secondary labels (`f·(1+4kG b²)/n=p²+4kG c²`). It exceeds even the largest old label by `4nG u²≥k` and `f≤k^1.001`. Here `kG` is already squarefree. Thus these transfers use no common label.

## 6. What survives of the scarcity obstruction

**Proposition.** Fix `0<c<1`. At most `P^(1−c/2+o(1))` primes in `(P,2P]` admit a hit of (1)–(3) at **any** `k≤P^.16164` with `ω(X)≥c log P/log log P`. This includes composite k, either sign of integral R, all positive lifts n and no cutoff on G. This is not implied by [SCARCITY §§2,4](SCARCITY.md): N need not be rich (`Ga` can be 1), and the outputs need not share a label.

The first-moment count uses only `pn≡−1 mod k`, `n|4kQ+1`, `Ga|X` and `Q=Ga²≤k²`. After deriving the size bound it uses neither `Q|m`, the sign of R, a root nor primality of k. The saving comes from the cost of richness: to make it uniform over k, each Q restricts p modulo k to divisor-many classes, while `Ga|X` pays for the sum over Q.

First `Q≤k²`. For `R>0` use `n<k` and `Q|m`; for `R<0` use `k+4QR>0`. Write `Q=G a²` as before, so `Ga≤k²`. Let F be the product of the `h=⌊(c/2) log P/log log P⌋` smallest odd prime factors of X, without multiplicities. By geometric means, `F≤P^.51` eventually. With k,Q fixed, there are `P^o(1)` choices of `n|4kQ+1`. For fixed F as well we need

    p≡−1/n mod k,        p≡−k mod lcm(F,Ga).

The moduli are coprime for any hit, and their product is at most `k³F≤P^.99492`. Hence at most `O(P gcd(F,Ga)/(k F Ga))` inputs per choice. At fixed k,F the sum of `gcd(F,Ga)/(Ga)` is `P^o(1)`: group by `b=Ga≤k²`, with at most `τ(b)` choices, and use `Σ_{b≤k²} gcd(F,b)/b ≤ τ(F)(1+2 log k)`. Sum harmonically over k. The sum of `1/F` is at most `(Σ_{q≤P prime} 1/q)^h/h!=P^(−c/2+o(1))` by Mertens and Stirling. This proves the proposition. In particular, as c tends to zero through fixed positive values, the exponent loss can be linear in c by §2 and must be at least linear in c here; no optimal constant is claimed.

**Gap and next test.** The constructed family programs a common n and preserves factors in `m` as well as `X²`; it cannot support a universal argument with the same richness. On **levels without a richness requirement**, test the least positive `n≡−1/p mod k`, `n≡3 (4)`, for `Q|gcd(X²,(nk−1)/4)` with `−p/Q` square mod k and `Q≡−1/(4k) mod n`, allowing either sign of R. The incidence—not the launch count—is missing. In particular no reduction from the failure of every Type II test to this condition has been proved.
