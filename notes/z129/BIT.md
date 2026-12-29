# BIT — a log-log density of eligible arrivals at the sign test

## §0

Result: At each sufficiently large hard prime, with `L=log p`, one can retain `≫1/log L` of Ω (§1, the analogue of SIGN (3) at BIT's parameters) for the Type II one-bit test simultaneously for `1≤s≤S`, `S∼L/(4·10⁸ log L)`. A favorable bit drops debt by a factor at least `(A+1)/(4s)` (only a constant guarantee at S). A one-sided `o(1/log L)` correlation estimate suffices; it is not proved.

Label: §4 PROVED relative to Dirichlet's theorem, reciprocity, CRT, Bertrand and the CHARGE lock. §§1–2 PROVED relative to Dirichlet GRH as in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2 (external Lean check reported, unrefereed; deductions not formalized), GRH prime-character bounds, PNT, reciprocity, CRT, Erdős–Turán, Dirichlet approximation, Hensel lifting, Cauchy–Schwarz (second moment), Markov and partial summation. §3 second drop CONDITIONAL on the displayed pointwise correlation bound and §§1–2; single-shift comparison relative also to truncated Perron, Borel–Carathéodory and Hadamard three circles. No effective onset.

Inputs: [SIGN](SIGN.md) §§2–4 at `d7d5ef947` (Opus [A](../../data/z129/xreview/REVIEW_SIGN_OPUS.md) `d6356e692`, [B](../../data/z129/xreview/REVIEW_SIGN_OPUSB.md) `46fb38c14`, ACCEPT-WITH-FIXES; updated note `1de590e94`) and [CHARGE](CHARGE.md) §3 (Opus A–D as recorded there, integrated `885ec88aa`, lock unchanged at `3f3df6fcf`). The pooled t second moment, multi-dyad count and new lcm³ deletion parameters are proved here, not covered by those input reviews.

Scope: Modified parameters in SIGN; no common initial t, and the density is relative to the indicated union of progressions, **not all b**. No second full drop forced, no compactness, no iteration to debt 1 and no ES proof or disproof. §4 tests enlarging the multiplier range uniformly at a single arrival outside the asymptotic supply.

Review: Cross-lab Opus, all ACCEPT-WITH-FIXES. [A](../../data/z129/xreview/REVIEW_BIT_OPUS.md) `f14001d23` and [B](../../data/z129/xreview/REVIEW_BIT_OPUSB.md) `70df23b7e` checked §§0–3 at `9407b4a34` by hand including the exponent bounds, SIGN adaptation, lock inequalities and conditional implication; toys included pooled-lock gcds, payment identities and correlations, not the asymptotics. [C](../../data/z129/xreview/REVIEW_BIT_OPUSC.md) `1ea212dd7` checked §4 at `4a5bc1a02` line by line and §§1–3 at sketch level, replaying congruences (44 square-case and 36 all-coefficient examples, plus controls). C's end-to-end §4 replay timed out at 600 s and was not rerun: no full realization with actual p, brute-force minima or concrete lock inequalities checked there. No independent audit of external analytic inputs, onset or priority. Edits including the §3 single-shift proof not re-reviewed.

Triage: NULL (partial forcing); §4 METHOD-CX (uniform amplification only).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No split t in the required class for a square; all unit bits then positive.|
|F2 numerator eight|The square coefficient 4 and SIGN's reciprocity at `4bs−1` are used. No even-multiplier requirement or claim for 131,241.|
|F3 composites|Prime p in the sign projections and gcds. No prediction at 4545.|
|F4 restricted|Not a result on an integral triple, let alone ★, López or II₁ at 409, 2521 or 3361.|

All sampling is auxiliary at **fixed p**. The powers in the count are of noncompact partial payments, not solutions. Even a favorable sign at a near-square prime need not pay the resulting debt at that level; the remaining divisor test is still tied to its shift.

## 1. Statement

For p prime in the six Mordell classes take

    L=log p,   X=p^.05,   J=⌊L/(4000 log L)⌋,   A=⌊J/10000⌋,
    B=lcm(1,...,A)³,   S=⌊A/10⌋,   χ=(·/p).

Take P **any** product of J distinct primes in `(L^20,2L^20]` split for `−p`, excluding divisors of `1+64p s²` for all `1≤s≤S`. As in SIGN §2–3 this is possible by GRH; only `O(S L)` primes are excluded. Write

    Ω={X<b<2X : B|b, b²≡−4p mod P}.

Here `P=p^{.005+o(1)}`, `log B∼.0003J` by PNT, and `|Ω|∼X 2^J/(PB)` by CRT.

**Theorem.** For every sufficiently large hard prime p and every admissible P, with absolute implied constants, `≫|Ω|/log L` distinct b in Ω have two direct levels as in SIGN (1)

    k₀=(p+4H²)/t,       k₁=(p+4H²b²)/m,       m=4H−1=Pq,
    32X<m≤32X exp(.001J),       L⁸<t≤L¹⁶,

where q,t are split primes. The Type II lifts with `G=1` have (credit of exhibited minimizer, unrestricted minimum debt) respectively `(1,H)` and `(H,b)` in SIGN §1 notation. For **every** `1≤s≤S`, a Type II recipient with complementary label `n=4bs−1`, credit a multiple of b and attaining the unrestricted minimum there with debt `≤4bs/(A+1)` exists **iff** `χ(n)=−1`. The guaranteed improvement factor `(A+1)/(4s)` is `>2.5` but tends to 2.5 at `s=S`, unlike SIGN's `≫L^.25`. The credited factor is the previous debt, not all previous credits. In SIGN (4) it is the possibly nonsquarefree representation `G=g a²` that has credit `b(c,V)`; the canonical `(g,au)` has credit `b(c,V)/a` with unchanged debt. The minimum ranges over both types and all lifts and credits at the indicated direct level. The estimates are numerically vacuous at accessible sizes: even `S≥1` requires `J≥10⁵`.

## 2. Proof

Two changes to SIGN §2 matter: the first root is allowed to use **many** t, and we take **many dyads** of q before deleting for sign rank. We need the whole width of the CRT short-root interval, not just a single m scale.

**Old locks at positive density.** There is an absolute C such that the primes

    L⁸<t≤L¹⁶,     t≡3 mod 8,    (−p/t)=1,
    ∑_{r|t+1, r odd prime} 1/(r−1) ≤ C

have reciprocal sum `≫1`. Indeed the first three conditions give `(1/8+o(1))log 2` by GRH and partial summation: project by the characters modulo 8 and the independent symbol at p. The reciprocal-weighted mean of the sum in the last condition is bounded even over all primes in that interval. Primes `r>L` contribute `O(1/L)` pointwise since their number is bounded. For odd `r≤L`, primes t with `t≡−1 mod r` have reciprocal mass `≪1/(r−1)` by the ordinary GRH progression estimate on this range, and `∑1/(r−1)²` converges. Thus take C sufficiently large. Call the resulting set T.

On **every** dyad `(Q,2Q]` fully inside `(32X/P,32X exp(.001J)/P]`, a positive fraction of split prime q give an old lock for some `t∈T`. To see this, write `m=Pq`, and require `m≡3 mod 4`. For each t pick one orientation of `p+4H²≡0 mod t` giving a unit class for m mod t (at least one does; `4H≢1 mod t` is automatic for actual `m=Pq` since all its prime factors exceed t). At each prime `r|(t+1)/4` exclude `m≡−1 mod r`. All r are odd and distinct from t and from factors of P. The fraction among **all** units on the combined modulus `4t rad((t+1)/4)`, including the cost of `m≡3 mod 4`, is

    1/(2(t−1)) ∏_{r|(t+1)/4} (1−1/(r−1)) ≫ 1/t,

where the product is over prime divisors, by the bound C. For two distinct t,t′ the intersection costs `O(1/(tt′))` by retaining only their respective orientation conditions. These estimates hold for actual split prime q by GRH: in each unit class of these polylogarithmic moduli the main term is half the usual prime main term, with relative error `p^{−.0225+o(1)}` since `Q=p^{.045+o(1)}`. The projected twist remains nonprincipal by ramification at p. Thus the number of admissible t per split q has first moment `≫1` and second moment `O(1)`. Cauchy gives the asserted fraction. The conditions give `(H,(t+1)/4)=1`.

**Root interval.** On each dyad, for all but an `o(1)` fraction of split prime q, the roots `B²z²≡−4p mod m` have normalized discrepancy `≪exp(−.01J)`. Indeed in the argument of SIGN §2 the q classes modulo P are still relatively equidistributed with error `p^{−.0175+o(1)}` by GRH (`P=p^{.005+o(1)}`). Average over **all** split prime q of the dyad, not just those with an old lock. For `1≤j≤exp(.02J)`, the absolute CRT Fourier coefficient is bounded by the product of the J absolute cosines from P. At most `o(J)` primes of P divide j, and the other factors average independently to at most `1/√2` each over uniform units. Thus the mean bound `exp(−.3J)`, Markov at `exp(−.1J)`, the frequency union bound and Erdős–Turán apply unchanged. All errors are uniform in the dyad.

Now `X/(Bm)≥exp(−.001J)/(32B)≫exp(−.01J)`. The interval `(X/(Bm),2X/(Bm))` for `z/m` gives `≫2^J X/(BPQ)` choices `b=Bz` per good q. There are `≫Q/L` good q also having an old lock, so the count of pairs `(q,b)` per dyad is `≫|Ω|/L`. Take disjoint successive dyads from the lower endpoint; there are `≫J`. Each b has `O(1)` possible q **across all dyads together**, since each divides `4p+b²` and is `p^{.045+o(1)}`. This gives `≫|Ω|/log L` distinct b.

**Deletion and payment.** SIGN §3 still discards `o(|Ω|/log L)` b to obtain simultaneous sign rank. In detail the smaller nonsquare obstruction f there satisfies `f≤√(8XS)` and `(l/f)=1` for every prime `l≤A`. The GRH bound `√A log²(fA)=o(A)` for `f≤exp(L^.07)` excludes this range. Above it the test with `⌊L^.04⌋` odd primes, of product `exp(o(L^.07))`, costs a proportion `≪2^{−⌊L^.04⌋}` on each dyad of f. Since `(f,P)=1` by the exclusions in §1, and `(f,Bs)=1` when `f|4bs−1`, the cost per f and per class in Ω is `O(X/(PBf))` including rounding (`PB√(8XS)=p^{.03+o(1)}`). The total discarded is `≪|Ω| S L 2^{−⌊L^.04⌋}`.

The algebra in SIGN §4 applies verbatim: `g a²|B` for every squarefree product g of primes through A and `1≤a≤A`, as each prime's required exponent is at most three times its exponent in the lcm. The enlarged t,m,s preserve `R≤p^{.2+o(1)}`, `W,x/k≤p^{.05+o(1)}` and `k≥p^{.95+o(1)}` in the unrestricted lock. In particular at the second recipient the approximation bound is `4bs/(A+1)<.4b`. This proves the theorem. ∎

## 3. A sufficient remaining sign test

One sufficient **open** estimate, needed pointwise at each sufficiently large hard prime p for some admissible P, with the progression restrictions in Ω but **no** q, t or root selection, is

    ∑_{b∈Ω} ∑_{1≤s≠u≤S} χ((4bs−1)(4bu−1)) ≤ o(|Ω| S²/log L).

Indeed the diagonal contributes only `|Ω|S`; if no arrival in the theorem has a Type II drop at any label `4bs−1`, `1≤s≤S`, all S signs there are positive and those b alone contribute `≫|Ω|S²/log L` to the completed square. The same test works with any fixed subset of these multipliers independent of b, of size M with `M/log L→∞`, replacing S in the bound by M. SIGN's original density guarantee `≫1/(φ(M₀)L)` (M₀ its progression modulus) at `S=L^.1` would not absorb the diagonal by this argument. Even success here gives only the second transfer: there is no guarantee of `B|c/(c,V)` for a third.

**Single-shift comparison.** Relative to Dirichlet GRH, uniformly for `1≤s≤S`, `∑_{b∈Ω}χ(4bs−1)=o(|Ω|)`. For each of the `2^J` classes `b≡d mod PB`, the label runs over an interval in the class `4sd−1 mod 4sPB`. This is a unit even at P by the exclusions in §1. Character orthogonality costs at most the maximum of the interval sums of `χψ` for ψ modulo `4sPB`; each product is nonprincipal by ramification at p. The endpoints have size `p^{.05+o(1)}`, not p.

For clarity, for any nonprincipal Dirichlet character ξ modulo D, GRH gives `∑_{n≤y}ξ(n)≪_ε y^.75(Dy)^ε` for `y≥2`. On the disk of radius 1.49 about `2+it`, an analytic log of its L-function exists (also for imprimitive ξ) and its real part is `O(log(D(2+|t|)))` from above by partial summation with period bound D. Choose the Euler-product branch at the center. Borel–Carathéodory gives the same order in absolute value at radius 1.45, whereas at radius .8 it is bounded by absolute convergence. Three circles at radius 1.25 gives `o(log(D(2+|t|)))` as the argument of the log grows. Thus `|L(σ+it,ξ)|≪_ε(D(2+|t|))^ε` for `σ≥.75`. Truncated Perron at a half-integer cutoff `Y=⌊y⌋+.5`, height Y, line `1+1/log Y` costs `O(log Y)` in truncation by `|ξ(n)|≤1`; moving to `.75` gives the asserted bound, absorbing a logarithm into ε. Here `D≤4psPB=p^{1.005+o(1)}`, so summing over the classes costs `≤p^{.0375+o(1)}` (take ε arbitrarily small), below `|Ω|=p^{.045+o(1)}`.

Consequently a density `≥1/2+δ`, fixed `δ>0`, would suffice at even one s. The lower bound in §1 is much smaller. Neither this single-shift argument nor the prime estimates in §2 control **two** distinct shifts; the individual progression lengths `p^{.045+o(1)}` are below the classical Burgess range. I cannot exclude their joint bias at a prescribed prime.

## 4. Obstructions for square coefficients at `s=O(A)` and all coefficients at very large s

The first example blocks **only square coefficients** `G=a²`, including every credit reallocation at the specified multiplier. In the second, with b fixed and `s>4ℓ²b³` subject to a roughness condition, the obstruction covers **all** coefficients. Both concern individual Type II arrivals, not the uniform-in-p population of §1.

Let `b>1`, `n=4bs−1>7` prime, `ℓ` a prime not dividing bs with `ℓ<2s`. Prescribe

    −4p ≡ 1/ℓ² mod n.                                               (5)

Then `χ(n)=−1` at a hard prime p, since n is 3 mod 4. There is a Type II lift at this label paying b: take `G=1`, `u=b r` with `r≡s/ℓ mod n`, `1≤r<n`; for sufficiently large p this gives a direct level as in SIGN §4. But no lift here paying b with **square** coefficient has debt `<b`. Indeed for any such recipient with credit C, debt h and arbitrary coefficient G, write `j=bs/C`. By SIGN §1 we have `b|C|bs`, `G|C`, `u=Ch/G`, hence

    ℓ² h² ≡ G j² mod n,         4(C/G) ℓ² h² ≡ j mod n.               (6)

For `G=a²` the first gives `ℓh≡±aj mod n`. Both positive numbers would be below `n/2` for `h<b` (`aj≤s√b`), giving equality and contradicting `ℓ∤bs`. Here A is a free integer `≥2`, not `A(p)` from §1; b will be fixed as p grows, hence outside Ω. Even if b contains `lcm(1,...,A)³`, this square-coefficient obstruction can arise at `s=O(A)`: take a prime `A<ℓ<2A`, s a power of two in `[2A,4A)`, and choose n prime `≡−1 mod 4s lcm(1,...,A)³`, `≡1 mod ℓ` by Dirichlet, setting `b=(n+1)/(4s)`.

Nonsquare g from SIGN §4 remain available at this prime n: the letters through A are residues there. [Review C](../../data/z129/xreview/REVIEW_BIT_OPUSC.md) §2 found nonsquare-coefficient drops in 36 of 44 toys; attainment of the unrestricted minima in those toys was not checked.

**All coefficients.** For any fixed `b>1` and odd prime `ℓ∤b` we may instead take s with all prime factors `>4ℓ²b³`, `s>1`. Such s with n prime exist by Dirichlet: choose a unit progression for n by imposing `n≡4b−1 mod 4b·rad(2b)`, and `n≡1 mod r` for every odd prime `r≤4ℓ²b³` not dividing b. Now `j>1` in (6) implies `j>4ℓ²b³`, and, for `h<b`,

    0 < 4(C/G) ℓ² h² ≤ 4b s ℓ² h²/j < s < n.

Thus the second congruence would be equality, impossible since `ℓ∤j`. For `j=1`, both sides of the first congruence lie in `(0,n)` as `G≤bs` and `ℓ²b²<n`. Equality would force `ℓ|G`, again impossible. In this example even a **prime** complementary label with the favorable bit cannot pay b and drop its debt.

**Realization at two unrestricted minima.** In both cases fix a prime `m=4H−1>max(n,4b)` and then a prime `t>m`, `t≡3 mod 8`, `t≡1 mod r` for all odd primes `r|H`. In addition to (5) prescribe `p≡1 mod 840`, `p≡−4H² mod t`, `4p≡−b² mod m`. Dirichlet gives arbitrarily large primes p. Since `(H,(t+1)/4)=1`, the levels `k₀,k₁` of §1 give exact pairs `(1,H),(H,b)` as in SIGN §4: all parameters are fixed as p grows, so the lock inequalities eventually hold. These examples do not exclude varying s, other arrivals, Type I recipients, other credited divisors or average improvements over roots. They preclude a uniform Type II short-root lemma based only on the square class at `s=O(A)`, or allowing any class in the second example at `s>4ℓ²b³`.
