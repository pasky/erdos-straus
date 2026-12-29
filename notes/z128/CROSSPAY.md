# CROSSPAY — spend a signed square residue, not the failed square

## §0

Result: An exact test on the old level and its common inverse residue can turn failed Type II starts into Type I triples at **different** additive levels, without factoring the new budgets.

Result (§2): In infinitely many dyads, at least `P^(1−η)` hard primes have exponentially many such starts on the `log p/log log p` scale at a common k with **all three old faces empty**. Even the exact same `G=1` start pays on both sides of k. Each output additive denominator has just one unordered completion, of Type I. Conversely (§6) rich starts giving this exit are confined to a power-saving exceptional set, despite changing all labels.

Label: §1 PROVED, elementary. §6 PROVED rel. Mertens and the divisor bound, adapting [SCARCITY §§2,4.1](SCARCITY.md). §§2–5 PROVED rel. PNT in fixed progressions, Linnik, quadratic reciprocity, the divisor bound, Siegel's real-zero bound and Gallagher (G0),(G1) with the provenance and qualifications of [H4_NOT_POLYLOG §5 Lemma 7b](../../H4_NOT_POLYLOG.md). Ineffective. See also [SIGNED §1](../z127/SIGNED.md), [LIFT §2](../z127/LIFT.md) and [REMDESC §1](../z116/REMDESC.md) for the payment and state dictionaries. The square-root supply on this family is checked directly; no analytic input from BANK.

Scope: Sufficient condition at one prime, realized on a constructed family. Not on every BANK output; the exponents and multiplicities depend on η. No assertion that the condition holds somewhere for each prime; no ES or large-prime proof. No priority claim.

Review: none.

Triage: BARRIER-SCOPED with positive family; the power loss in §6 is necessary for **this** move under the richness hypothesis, and can be of order the richness exponent.

STATUS delta: none.

| Screen | Check |
|---|---|
| F1 odd square | A unit II start at an odd square p is impossible: each prime of X has Jacobi sign + at k by reciprocity from `4X=p+k`, including 2 by `k≡7 (8)` if it occurs. But `X/G≡−u²` has sign −. Not about scaled triples. |
| F2 numerator eight | The transfer uses the actual factor 4 in `nk−1=4m`, `nf−1=4kQ` and `4X=p+k`. It does not impose an extra factor of two. No implication for 8/131, 8/241 or C-even zeros. |
| F3 composites | The exhaustive payment dichotomy uses prime p; no prediction for II at 4545. |
| F4 restricted | No assumption of ★, López or a fixed-gcd solution, in particular none at 3361 or 2521. The constructed owner and additive offset both grow. |

## 1. The transfer at a prescribed prime

Take a prime `p≡1 (4)`, `3≤k<p`, `k≡3 (4)`, `X=(p+k)/4`. Suppose `G|X` is squarefree and `u` is **any** root of `4G u²≡−p mod k` (as in [BANK §8](../z127/BANK.md)). Paying II with this lift requires `u|X/G` for positive u. Instead choose **any** `a|X/G`, not necessarily a divisor of u. Put

    Q=G a²,   R≡(u/a)² mod k,   f=k+4QR,   N=X+QR.                  (1)

Allow either sign of R, requiring `f>0`. All divisions modulo k are by units. In particular `Q|X²` and `k|N` since `QR≡−X`. As `Ga|N`, we already have `kGa|N`. Thus the new owner `D=kQ` is fully funded: `D|N²`.

**Test.** For any positive `n≡3 (4)` with `pn≡−1 mod k`, put `m=(nk−1)/4`. If

    Q | m,           4kQ ≡ −1 mod n,                                (2)

then one of the two representatives `−k<R<k` in (1) gives a genuine Type I solution containing N. The test only uses the old factors and n. In fact take

    R = (k−m/Q)/n,          f=(4kQ+1)/n.                            (3)

Conversely a payment on this owner, i.e. `f|4kQ+1`, yields exactly (2)–(3) with this quotient n. The **same n** may work at many different Q. Equivalently, if the owner can vary, try the divisors `Q|gcd(X²,m)` at `−1/(4k) mod n` (retaining only the G with a root if a Type II start is required). This is still a tied class condition; `Q|X²` is equivalent to `Ga|X` on writing Q uniquely in this way.

**Proof.** From (2), `m≡kQ mod n` and `(Q,n)=1`, giving integral R. We have `k+4QR=(4kQ+1)/n` and `QR≡−1/(4n)≡−X mod k`, proving (1). In particular R is nonzero and `R=k/n−k/(4Q)+1/(4Qn)` has absolute value less than k. Conversely `nf=4kQ+1` gives `n≡3 (4)`, `pn≡−1 mod k`, `m=Q(k−nR)`. Hence the case `R>0` uses the unique n below k in its residue class, if it exists. Negative R can use the same n. No sign has been changed on a denominator.

For the promised payment put `d=kG`, `c=N/(da)`, `b=nc−a`. Then

    4dab=n(p+f)−4kQ=pn+1,          a+b=nc.

Thus b is positive and `N=dac, dbc, pdab` solve `4/p` by substitution. They are Type I since `p∤dab` and `p∤c` (otherwise all three denominators would be multiples of p, impossible). The multiple of p is **always** `p(pn+1)/4`. The inverse label n here is not the old II level k. If `n<k`, a negative displacement requires `4Q<n` and there is at most one such Q by (2). ∎

For comparison the direct Type I test at X with this same n asks for `m|X²`: indeed `nk=4m+1` and the candidate owner is m. The point of (2) is to spend only a **funded divisor** Q of a failed m, multiplying by the old level k at the new slot. No new factor of N is assumed. The transfer uses u only through its actual squared residue in (1), not the particular lift or its remainder e. Failure of II alone is **not** the sufficient hypothesis. Indeed if one drops the root requirement entirely, (2) still pays by the same algebra with `Q|X²` and (3).

Example: `p=15121`, `k=131`, `X=3813`, `(G,u,v,e)=(1,36,95,3)` in the BANK floor. Here `36∤3813`. With `a=1`, `n=7`, `m=229` we have `R=−14≡36² mod 131`, `f=75`. The triple is `3799,767398,400131902`. These checks use just substitution and trial division for primality.

## 2. Simultaneous crossing on a family

**Theorem.** Fix `0<η<.01`. For `c=c₀η` with some absolute `c₀>0` and arbitrarily large P, at least `P^(1−η)` primes `p∈(P,2P]` are 1 modulo every integer through `c log p` and have the following property. Write `L=log p/log log p`. At **one prime** `p^c<k<p^η`, `k≡3 (4)`, with `ω(X)≥cL`:

* No triple contains **any** of `X, p(k+1)/4, p(pk+1)/4`.
* At least `exp(cL)` distinct squarefree `G|X`, `G<p^η`, including 1, give [BANK §8](../z127/BANK.md) starts `0<e<u<k/2<v`, `X/G=uv+ke`, `k|u+v`. Even `u/gcd(u,X/G)>k^.48`. The prime factors of X generate a subgroup of odd index modulo k.
* Every such selected start pays by §1 at some `k<f<p^η`. Even at `G=1`, keeping exactly the same `u,v,e`, one has at least `exp(cL)` choices of **different** `f>k`, and one `0<f<k`. The auxiliary paid a can change. All use **one and the same** prime `n=exp(Θ_η(L))` in (2), the least positive representative of `−1/p mod k`.
* For each of these shifts, N has exactly one unordered completion, the indicated Type I. Distinct shifts yield distinct triples. No claim of uniqueness at the common p-multiple.

Thus the starts satisfy [SCARCITY §4 (9)](SCARCITY.md), for sufficiently small c, without requiring a specific primorial. These are **not** shared-label moves in that section's graph: even the other two labels of each start differ from every output mark label (§5). Neither the population nor its exponent is claimed sharp for that obstruction. A positive fraction of the full prime population is not asserted.

### 2.1. Preparing the common n and k

Let Y grow, `W=lcm(1,…,⌊Y⌋)`. Start with w primes `q≡1 (3)` in `(Y,2Y]`, taking them all, so `w∼Y/(2 log Y)`. Take a prime `n≡−1 (120)` in `[2^(w/4),2·2^(w/4)]`. Delete from the w primes all divisors of `n²−1` (at most `O(log n/log Y)=o(w)`); let H be the product of those left. Thus `log W∼Y`, `log H∼Y/2`. By pigeonholing the divisors of H modulo `n²` there is a set S of at least `2^(w/2−o(w))` divisors all in one unit class l. Fix `s∈S`.

Take a prime `B≡1 (3)` in `[n^.25,2n^.25]` avoiding `n²−1` (fixed-AP PNT). By Linnik take a prime `A≡1 (3)`, `n+1<A≤n^O(1)` with `A l≡B mod n`; use a lift between `2n` and `3n` modulo `n²`. Our Q choices are

    B²;         A² s t,   A² t²    (t∈S).                          (4)

All are `B² mod n`, and the A choices agree even modulo `n²`. The squarefree parts G of `A²st` are distinct as t varies (symmetric differences of supports). Every `A²t²` and `B²` has `G=1`.

Choose k prime in the following classes:

    k≡3 mod 8,    k≡1 mod 3 and mod 5,
    k≡−1/(4B²) mod n,       k≡1/n mod H³A²B².                     (5)

This gives `4Q|nk−1` and `n|4kQ+1` for every Q in (4). In advance of choosing k, specify its unit residues also at primes `7≤q≤Y`. We want `k≠−1 mod q` and `f=(4kQ+1)/n≠−1 mod q` for `Q=B²` and **both** A choices for each retained t. Uniform independent unit choices meet all these requirements for a given t with probability at least `∏(1−4/(q−1))≥Y^(−O(1))` (even summing over integers suffices). Thus there is a choice retaining `exp(Ω(w))` values of t. Hereafter keep just those t. At 3 and 5 the f exclusions hold automatically since `n≡−1` and the Q are units there. Also `f≡3 mod 8` since Q is odd.

To fix the scale, strengthen `k≡1 mod 3` to `k≡1 mod 3^h` for the first h with `3^h>exp(10000Y)`. All constraints are compatible reduced classes; Linnik gives

    10000Y < log k ≪ Y,          W H⁴ A² B² n < k^.001.             (6)

Every `f` is in `[k^.999,k^1.001]` for large Y and differs from k: for `B²` it is smaller, and otherwise larger. Distinct Q give distinct f.

### 2.2. The prime progression

Choose `P=k^C` for a sufficiently large constant C depending on η. Use a single progression for p modulo `D₀=W H⁴ A² B² n k²<k^2.001`:

    p≡1 mod W,                 pn≡−1 mod k²,
    p≡−k+4H³ mod H⁴,           p≡−k+4A mod A²,   p≡−k+4B mod B².

At n choose any unit avoiding `−k,−1/k,−f` for every f (at most four forbidden classes by (4)). This is a reduced progression. In it the following table is exact. Each row gives the entire part of the integer supported at primes of `D₀`; call that part D and the remaining unit factor T.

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

**Common estimate.** At X use signed ratios of `pX` modulo k, at Z signed ratios of Z modulo k, and at N use (7) modulo f. Each factor of T in the §2.2 table can be assigned a digit `−1,0,1` for the ratio tests, or `0,1,2` for the divisor of the square. Group copies of primes by digit into three positive integer factors with product T, allowing 1's. The analogous choices on D, and on the extra p at X, cost `k^o(1)` possibilities by the divisor bound. All estimates are for large k with C fixed.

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

**Unpaid factor.** `4nG u²≡1 mod k` gives `u≥√(k/(4nG))`. Exclude `gcd(u,T)>k^.01` in the X row. For each of the `k^o(1)` possible u this costs `≪(P/D₀) k^(−.01+o(1))` by summing the progression counts over divisors of u above the cutoff, prime to `D₀`. The fixed D is below `k^.001`, proving the claimed `k^.48` bound. In particular `e>0` since `X/G≡ke mod u`. The same estimate applies if one actually changes lifts to `a r` with `0<r<k/2`, `r²≡R mod k`: use `4nQ r²≡1` and `gcd(ar,X/G)=a gcd(r,X/(Ga))`. This change is **not needed** in (1).

## 5. Realizing primes and checking the labels

For clarity the prime input gives `≫(P/D₀) k^(−.005)` primes in this one class for large k. Apply [H4 §5 Lemma 7b](../../H4_NOT_POLYLOG.md) (G0),(G1) with conductor cutoff `U=k³` at P and 2P. By orthogonality the weighted main term is `P/φ(D₀)` unless the possible exceptional conductor divides `D₀`; then the bracket in the numerator is `P−ψ(p)((2P)^β−P^β)/β` with ψ evaluated on the fixed class. This is at least `P(1−P^(β−1))≫P min(1,(1−β)log P)`. Each primitive character induces at most one character at `D₀`, with total correction in the numerator `O(φ(D₀) log D₀)` from omitted primes. Taking C a sufficiently large fixed constant, (G0) costs less than `P/10` per endpoint; in (G1) the exponential in `−C/3` makes the cost less than a tenth of the lower main term per endpoint, since `(1−β)log P` is bounded by a constant times C. Siegel gives `1−β≫k^(−.003)` here (use exponent .001 at the conductor), absorbing the omitted primes and the final logarithm for unweighting. This proves the stated prime input. No effective onset is claimed.

There are `k^o(1)` rows, so (8) and the unpaid-factor losses together cost `≪(P/D₀) k^(−.01+o(1))`. This leaves at least `P^(1−η)` primes on taking `C=C₁/η` for a sufficiently large absolute `C₁>6`. Since `log k≍Y`, `log p∼C log k` and `log log p∼log Y` for fixed η, the estimates in §2 give all sizes and multiplicities, after decreasing the absolute c₀. Distinct f give distinct triples because N is their least denominator: `N<p/2` and in the formula of §1 `b=nc−a>a` by `nN>2kQ` (here c denotes the integer in that formula).

Finally the other two labels on each old start are `(p+4Gu²)/k≍p/k` and `(p+4Gv²)/k≍p²/(G u² k)` since `G k²=o(p)` and `uv=X/G−ke`. They exceed all new `n,f`. The output labels are n, f and `(1+4kG b²)/n`; the latter is `≥p²/f` by multiplication of the two secondary labels (`f·(1+4kG b²)/n=p²+4kG c²`). It exceeds even the largest old label by `4nG u²≥k` and `f≤k^1.001`. Here `kG` is already squarefree. Thus these transfers use no common label.

## 6. What survives of the scarcity obstruction

**Proposition.** Fix `0<c<1`. At most `P^(1−c/2+o(1))` primes in `(P,2P]` admit the transfer of §1 at **any** `k≤P^.16164` with `ω(X)≥c log P/log log P`. This includes composite k, either sign of R, all positive lifts n and no cutoff on G; we need not check for a root. This is not implied by the common-label exclusion [SCARCITY §4](SCARCITY.md); the proof borrows its small-alphabet count.

First `Q≤k²`. For `R>0` use `n<k` and `Q|m`; for `R<0` use `k+4QR>0`. Write `Q=G a²` as before, so `Ga≤k²`. Let F be the product of the `h=⌊(c/2) log P/log log P⌋` smallest odd prime factors of X, without multiplicities. By geometric means, `F≤P^.51` eventually. With k,Q fixed, there are `P^o(1)` choices of `n|4kQ+1`. For fixed F as well we need

    p≡−1/n mod k,        p≡−k mod lcm(F,Ga).

The moduli are coprime for any hit, and their product is at most `k³F≤P^.99492`. Hence at most `O(P gcd(F,Ga)/(k F Ga))` inputs per choice. At fixed k,F the sum of `gcd(F,Ga)/(Ga)` is `P^o(1)`: group by `b=Ga≤k²`, with at most `τ(b)` choices, and use `Σ_{b≤k²} gcd(F,b)/b ≤ τ(F)(1+2 log k)`. Sum harmonically over k. The sum of `1/F` is at most `(Σ_{q≤P prime} 1/q)^h/h!=P^(−c/2+o(1))` by Mertens and Stirling. This proves the proposition. In particular, as c tends to zero through fixed positive values, the exponent loss can be linear in c by §2 and must be at least linear in c here; no optimal constant is claimed.

**Gap and next test.** The constructed family programs a common n and preserves factors in `m` as well as `X²`; it cannot support a universal argument with the same richness. On **levels without a richness requirement**, test the least positive `n≡−1/p mod k`, `n≡3 (4)`, for `Q|gcd(X²,(nk−1)/4)` with `−p/Q` square mod k and `Q≡−1/(4k) mod n`, allowing either sign of R. The incidence—not the launch count—is missing. In particular no reduction from the failure of every Type II test to this condition has been proved.
