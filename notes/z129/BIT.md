# BIT — a log-log density of eligible arrivals at the sign test

## §0

Result: At each sufficiently large hard prime, one can retain `≫1/log₂p` of the **entire** set in SIGN (3), with every multiplier through `c log p/log₂p` available for the one-bit test. Here `log₂p=log log p`. This makes a one-sided `o(1/log₂p)` correlation estimate sufficient, not proved.

Label: §4 PROVED relative to Dirichlet's theorem and the CHARGE lock. §§1–3 PROVED relative to Dirichlet GRH as in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2 (external Lean check reported, unrefereed; deductions not formalized), GRH prime-character bounds, PNT, reciprocity, CRT and Erdős–Turán, [SIGN](SIGN.md) §§2–4 at `d7d5ef947` and its [CHARGE](CHARGE.md) §3 lock. Conditional implication only in §3.

Scope: Modified parameters in SIGN; no common initial t, and the density is relative to the indicated union of progressions, **not all b**. No second full drop forced, no compactness, no iteration to debt 1 and no ES proof or disproof. §4 tests enlarging the multiplier range uniformly at a single arrival outside the asymptotic supply.

Review: none.

Triage: NULL (partial forcing); §4 METHOD-CX (uniform amplification only).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No split t in the required class for a square; all unit bits then positive.|
|F2 numerator eight|The square coefficient 4 and SIGN's reciprocity at `4bs−1` are used. No even-multiplier requirement or claim for 131,241.|
|F3 composites|Prime p in the sign projections and gcds. No prediction at 4545.|
|F4 restricted|Not a result on an integral triple, let alone ★, López or II₁ at 409, 2521 or 3361.|

All sampling is auxiliary at **fixed p**. The powers in the count are of noncompact partial payments, not solutions. Even a favorable sign at a near-square prime would not pay the resulting debt at that level; the remaining divisor test is still tied to its shift.

## 1. Statement

For p prime in the six Mordell classes take

    L=log p,   X=p^.05,   J=⌊L/(4000 log L)⌋,   A=⌊J/10000⌋,
    B=lcm(1,...,A)³,   S=⌊A/10⌋,   χ=(·/p).

Take P **any** product of J distinct primes in `(L^20,2L^20]` split for `−p`, excluding divisors of `1+64p s²` for all `1≤s≤S`. As in SIGN §2–3 this is possible by GRH; only `O(S L)` primes are excluded. Write

    Ω={X<b<2X : B|b, b²≡−4p mod P}.

Here `P=p^{.005+o(1)}`, `log B∼.0003J` by PNT, and `|Ω|∼X 2^J/(PB)` by CRT.

**Theorem.** For `≫|Ω|/log L` distinct b in Ω, there are two direct levels as in SIGN (1)

    k₀=(p+4H²)/t,       k₁=(p+4H²b²)/m,       m=4H−1=Pq,
    32X<m≤32X exp(.001J),       L⁸<t≤L¹⁶,

where q,t are split primes. The Type II lifts with `G=1` have (credit, unrestricted minimum debt) respectively `(1,H)` and `(H,b)` in SIGN §1 notation. For **every** `1≤s≤S`, a Type II recipient with complementary label `n=4bs−1`, credit a multiple of b and attaining the unrestricted minimum there with debt `≤4bs/(A+1)` exists **iff** `χ(n)=−1`. This gives a strict second drop if a bit is favorable. The credited factor is the previous debt, not all previous credits. As in SIGN the minimum ranges over both types and all lifts and credits at the indicated direct level.

## 2. Proof

Two changes to SIGN §2 matter: the first root is allowed to use **many** t, and we take **many dyads** of q before deleting for sign rank. We need the whole width of the CRT short-root interval, not just a single m scale.

**Old locks at positive density.** There is an absolute C such that the primes

    L⁸<t≤L¹⁶,     t≡3 mod 8,    (−p/t)=1,
    ∑_{r|t+1, r odd prime} 1/(r−1) ≤ C

have reciprocal sum `≫1`. Indeed the first three conditions give `(1/8+o(1))log 2` by GRH and partial summation: project by the characters modulo 8 and the independent symbol at p. The reciprocal-weighted mean of the sum in the last condition is bounded even over all primes in that interval. Primes `r>L` contribute `O(log L/L)` pointwise. For odd `r≤L`, primes t with `t≡−1 mod r` have reciprocal mass `≪1/(r−1)` by the ordinary GRH progression estimate on this range, and `∑1/(r−1)²` converges. Thus take C sufficiently large. Call the resulting set T.

On **every** dyad `(Q,2Q]` fully inside `(32X/P,32X exp(.001J)/P]`, a positive fraction of split prime q give an old lock for some `t∈T`. To see this, write `m=Pq`, and require `m≡3 mod 4`. For each t pick one orientation of `p+4H²≡0 mod t` avoiding `4H≡1 mod t`, i.e. one unit class for m mod t. At each prime `r|(t+1)/4` exclude `m≡−1 mod r`. All r are odd and distinct from t and from factors of P. The fraction in the uniform unit model on the combined modulus `4t rad((t+1)/4)` is

    1/(2(t−1)) ∏_{r|(t+1)/4} (1−1/(r−1)) ≫ 1/t,

where the product is over prime divisors, by the bound C. For two distinct t,t′ the intersection costs `O(1/(tt′))` by retaining only their respective orientation conditions. These estimates hold for actual split prime q by GRH: in each unit class of these polylogarithmic moduli the main term is half the usual prime main term, with relative error `p^{−.0225+o(1)}` since `Q=p^{.045+o(1)}`. The projected twist remains nonprincipal by ramification at p. Thus the number of admissible t per split q has first moment `≫1` and second moment `O(1)`. Cauchy gives the asserted fraction. The conditions give `(H,(t+1)/4)=1`.

**Root interval.** On each dyad, for all but an `o(1)` fraction of split prime q, the roots `B²z²≡−4p mod m` have normalized discrepancy `≪exp(−.01J)`. Indeed in the argument of SIGN §2 the q classes modulo P are still relatively equidistributed with error `p^{−.0175+o(1)}` by GRH (`P=p^{.005+o(1)}`). Average over **all** split prime q of the dyad, not just those with an old lock. For `1≤j≤exp(.02J)`, the absolute CRT Fourier coefficient is bounded by the product of the J absolute cosines from P. At most `o(J)` primes of P divide j, and the other factors average independently to at most `1/√2` each over uniform units. Thus the mean bound `exp(−.3J)`, Markov at `exp(−.1J)`, the frequency union bound and Erdős–Turán apply unchanged. All errors are uniform in the dyad.

Now `X/(Bm)≥exp(−.001J)/(32B)≫exp(−.01J)`. The interval `(X/(Bm),2X/(Bm))` for `z/m` gives `≫2^J X/(BPQ)` choices `b=Bz` per good q. There are `≫Q/L` good q also having an old lock, so the count of pairs `(q,b)` per dyad is `≫|Ω|/L`. Take disjoint successive dyads from the lower endpoint; there are `≫J`. Each b has `O(1)` possible q **across all dyads together**, since each divides `4p+b²` and is `p^{.045+o(1)}`. This gives `≫|Ω|/log L` distinct b.

**Deletion and payment.** SIGN §3 still discards `o(|Ω|/log L)` b to obtain simultaneous sign rank. In detail the smaller nonsquare obstruction f there satisfies `f≤√(8XS)` and `(l/f)=1` for every prime `l≤A`. The GRH bound `√A log²(fA)=o(A)` for `f≤exp(L^.07)` excludes this range. Above it the test with `⌊L^.04⌋` odd primes, of product `exp(o(L^.07))`, costs a proportion `≪2^{−⌊L^.04⌋}` on each dyad of f. Since `(f,P)=1` by the exclusions in §1, and `(f,Bs)=1` when `f|4bs−1`, the cost per f and per class in Ω is `O(X/(PBf))` including rounding (`PB√(8XS)=p^{.03+o(1)}`). The total discarded is `≪|Ω| S L 2^{−⌊L^.04⌋}`.

The algebra in SIGN §4 applies verbatim: `g a²|B` for every squarefree product g of primes through A and `1≤a≤A`, as each prime's required exponent is at most three times its exponent in the lcm. The enlarged t,m,s preserve `R≤p^{.2+o(1)}`, `W,x/k≤p^{.05+o(1)}` and `k≥p^{.95+o(1)}` in the unrestricted lock. In particular at the second recipient the approximation bound is `4bs/(A+1)<.4b`. This proves the theorem. ∎

## 3. Exact remaining sign test

One sufficient **open** estimate, with the progression restrictions in Ω but **no** q, t or root selection, is

    ∑_{b∈Ω} ∑_{1≤s≠u≤S} χ((4bs−1)(4bu−1)) ≤ o(|Ω| S²/log L).

Indeed the diagonal contributes only `|Ω|S`; if there is no second drop among the theorem's arrivals, all S signs there are positive and those b alone contribute `≫|Ω|S²/log L` to the completed square. The same test works with any subset of `≫(log L)²` multipliers with S in the bound replaced by its size. This is only an implication. In particular, GRH prime estimates on the full linear progressions used in §2 do not give this upper bound on correlations of **two** distinct shifts. I cannot exclude their joint bias at a prescribed prime.

## 4. A favorable bit need not suffice for larger multipliers

A structural test for amplifying §3: maximizing over **all** square multipliers instead of an initial interval, and even reallocating factors of s to the credit, cannot uniformly beat the first missing prime by much in a single squareclass. With very large s the obstruction can cover **all** classes. This concerns individual genuine arrivals, not the uniform-in-p population of §1.

Let `b>1`, `n=4bs−1>7` prime, `ℓ` a prime not dividing bs with `ℓ<2s`. Prescribe

    −4p ≡ 1/ℓ² mod n.                                               (5)

Then `χ(n)=−1` at a hard prime p, since n is 3 mod 4. There is a Type II lift at this label paying b: take `G=1`, `u=b r` with `r≡s/ℓ mod n`, `1≤r<n`; for sufficiently large p this gives a direct level as in SIGN §4. But no lift here paying b with **square** coefficient has debt `<b`. Indeed for any such recipient with credit C, debt h and arbitrary coefficient G, write `j=bs/C`. By SIGN §1 we have `b|C|bs`, `G|C`, `u=Ch/G`, hence

    ℓ² h² ≡ G j² mod n,         4(C/G) ℓ² h² ≡ j mod n.               (6)

For `G=a²` the first gives `ℓh≡±aj mod n`. Both positive numbers would be below `n/2` for `h<b` (`aj≤s√b`), giving equality and contradicting `ℓ∤bs`. In particular, even if b contains `lcm(1,...,A)³`, this problem can arise at `s=O(A)`: take a prime `A<ℓ<2A`, s a power of two in `[2A,4A)`, and choose n prime `≡−1 mod 4s lcm(1,...,A)³`, `≡1 mod ℓ` by Dirichlet, setting `b=(n+1)/(4s)`.

**All coefficients.** For any fixed `b>1` and odd prime `ℓ∤b` we may instead take s with all prime factors `>4ℓ²b³`, `s>1`. Such s with n prime exist by Dirichlet: choose a unit progression for n by imposing `n≡4b−1 mod 4b·rad(2b)`, and `n≡1 mod r` for every odd prime `r≤4ℓ²b³` not dividing b. Now `j>1` in (6) implies `j>4ℓ²b³`, and, for `h<b`,

    0 < 4(C/G) ℓ² h² ≤ 4b s ℓ² h²/j < s < n.

Thus the second congruence would be equality, impossible since `ℓ∤j`. For `j=1`, both sides of the first congruence lie in `(0,n)` as `G≤bs` and `ℓ²b²<n`. Equality would force `ℓ|G`, again impossible. In this example even a **prime** complementary label with the favorable bit cannot pay b and drop its debt.

**Realization at two unrestricted minima.** In both cases fix a prime `m=4H−1>max(n,4b)` and then a prime `t>m`, `t≡3 mod 8`, `t≡1 mod r` for all odd primes `r|H`. In addition to (5) prescribe `p≡1 mod 840`, `p≡−4H² mod t`, `4p≡−b² mod m`. Dirichlet gives arbitrarily large primes p. Since `(H,(t+1)/4)=1`, the levels `k₀,k₁` of §1 give exact pairs `(1,H),(H,b)` as in SIGN §4: all parameters are fixed as p grows, so the lock inequalities eventually hold. These examples do not exclude varying s, using other arrivals, or average improvements over roots. They do preclude a uniform short-root lemma at such larger s based only on payment flexibility and (5)'s favorable bit.
