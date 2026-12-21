## §0

Result: Fixed curves and specified power-rate contacts over auxiliary denominators force ordinary solutions (§3 unconditional; other transfer tests rel. (V) and the stated inputs), but the explicit signed contacts (§15) miss the radical condition, and the strict excess supplied at four on `p≡1 (8)` (§21) uses precisely the moving target that does not transfer.
Label: PROVED rel. z111 BLIND, Mertens and Bézout (§1, adapting Xu's determinant; no dependence on the new AP theorem); §§2–3 PROVED unconditionally (rel. QR, DEDEKIND_ES §4 and Siegel's integral point theorem, **no Vojta**); §6 classification PROVED rel. §3; §§4,6 radical bounds and §§7–12 transfers and §12 obstruction rel. rational TruncatedVojta (Lean-checked 383, unrefereed; bridge caveat there); §§13–14 transfers PROVED rel. the same (V) and Kawamata's logarithmic addition theorem in relative dimension one (Kyoto 1977, §13.1), plus the cited classical inputs. §15 supply PROVED rel. Dirichlet, CRT and Hensel; §15 radical costs rel. (V); §16 rigidity rel. §14, binomial criterion, and for the density clause the classical prime-distribution inputs there. §17 rel. §§13–14, elementary Kummer theory, Capelli's criterion and Northcott; §§18–23 rigidity rel. (V), including its abc consequence and, for §§21–23, the classical surface inputs of §12; §21 supply rel. PNT in fixed progressions. For (V) the statement-to-paper match is unaudited here.
Scope: Necessary restrictions and sufficient tests, **not ES**. No joint supply meeting all conditions of a sufficient test at a prescribed prime. §1's avoidance model is not all the shifts of one size-constrained prime.
Review: RVOJTAINV (Claude Opus), live cross-model R1–R20 through `d6bc6ad77` (§§1–23 and four-script replay). ACCEPT or ACCEPT-WITH-FIXES, all requested fixes applied. Structural rather than line-by-line checks of the §21.2 surface step, §§22.2–3, §23.2 crossing list and §23.5. Self-audit `23f889f08` supplies the extra second-pole exclusion in §23.5 and the constant-fibre control; R21 ACCEPT on both.
Triage: BARRIER-SCOPED (§§1,6,12,16–17,22–23) / METHOD-CX (§§5,8,9.4,15,18–21) / sufficient criteria, no promotion
STATUS delta: none

# VOJTAINV — inverse lines and reverse approximation

### Reading guide

* **Xu (§1).** His line sieve needs simultaneous small slope sets. One profinite profile avoiding the seven charts defeats concentration for every almost-linear array of small vertical fibres and every fixed nonconstant rational-function centre. This is not a height-constrained prime.
* **Prime powers (§§2–6).** At a failure, all primitive rows with the prescribed phases, including intermediate depths, escape every fixed curve (§3, no Vojta). For the two pure sectors at `p≡1 (4)` there are exactly seven Type I and five Type II polynomial deformations per respective ordinary row. (10) holds there irrespective of failure, rel. (V).
* **Moving denominators (§§9–14).** Aligned rational triples specialize over a moving set of primes. For `P=p(1+t)^m` the tests in §§13–14 allow any fixed power rate without a multiplier ceiling, subject to (22), including both exponent phases; §13 uses `p≡1 (4)` and even m. The mixed pentagon has a four-specific payment.
* **Near-supply and obstruction (§§15–17).** At any `p≡1 (8)` prime, for any fixed `0<δ<1`, we supply growing pentagons with a unique slot divisible by four but not eight, negative sign and contact `O(Q^(−δ))` in the Q-scale, with the exponent phases but not small radical of `Q−1`. Both F2 failures admit the corresponding relaxed h=8 rows. Smoothing alone cannot repair those depths. The signed test has only elementary lifts at 59929 and on a set of soluble primes of positive lower relative density. Even with unrestricted F at `p≡1 (24)` a fixed finite menu of deformations of ordinary solutions suffices in §14, independently of target and rate, not of onset. These are **negatives for this flip**; the lifts need not all be elementary.
* **Conjugate denominators (§§7–8,10,18–19).** A split rational symmetric ratio and subpower squarefree discriminant allow quadratic quasi-rows. The balanced ratio is impossible with those costs. At inverse-P rate, any fixed power saving in that cost suffices with the local checks of §19. Omitting one check gives a real four-only exception on `p≡1 (8)`.
* **No discriminant test (§§20–22).** At low-radical P with one moving simple prime and `(kW,P)=1`, `z≠c` forces `log⁺(1/|z−c|)≤log rad(kW)+o(log P)` for fixed positive algebraic c. We have no fixed-target supply with strict margin. The moving-target supply distinguishes four from eight at `241` but also works at `8/131`: it is the square (42) with denominator P. §22 shows this is the only spurious branch for compact low-radical ratios of log height `O(log P)` and subpower k in II.
* **Twisting the square (§23).** Even arbitrary small-height quadratic corrections in the affine quotient `f=(αa+βb+γ)/k`, `αβ≠0`, leave `sf(|Δ|)≥P^(1−o(1))` in II for comparable coprime low-radical a,b. No markers, k-size bound or target approximation needed. At `log z=o(log P)` this extends to **any** bounded-degree subpower-height implicit relation between f and W nontrivial in f at the actual W (§23.5). The square of §21 attains this lower bound, but cannot supply split denominators this way.

| Screen | Use |
|---|---|
| F1 odd squares | The obstruction is not a positivity argument. A constant square profile can give a genuine line (§1.4); this does not give a witness. |
| F2 8/131, 8/241 | No inference from mere avoidance to unusual clustering or high multiplicities. Such an inference would need to distinguish these full failures. |
| F3 4545 | No inference from a sign to a hit on Type II; 4545 is not a prime and misses that entire family. |
| F4 14 (★) prime zeros, 3361 | The trial graph below is not asserted to pay a mark. `data/z58/screens/star_prime_zeros.txt` and 3361 also rule out treating (★) or `II₁ ∪ I_q` respectively as universal at primes. |

## 1. Xu gate

### 1.1 What the input really is (source audit, Assessment)

Shisong Xu, arXiv:2612.26206v1 (`D/sources/xu_2612.26206.html`, cached Dec 16 2026 version), unrefereed, §4 Prop. 4.1. Fix `0<κ≤1, B≥1`. There are effective `δ₀>0,k₁,H₀,Z₀` depending on those two parameters. At `k≥k₁` one needs **one** set `P` of at least `κk` integer pairs `(f,i)` in `[1,k] × [0,k−1]`, at most `B` per f. At **every** prime `q≤k` except a set of total weight `∑(log q)/q ≤ B`, one needs

    i+τ_q = λ f  in F_q,   λ ∈ Λ_q,    1 ≤ m_q = |Λ_q| ≤ B(δ₀+q^(−1/14))q.       (X)

The centre `(0,−τ_q)` can vary freely with q, **not** per point. If `q|f` the centre itself is compulsory. The quantifier is containment, not avoiding `m_q` slopes, and `δ₀` need not tend to zero: the proof uses `(m_q+1)/q≤10^(−8)` above a fixed bound, then shrinks `δ₀` further in the final step. The conclusion is a line `i=v+αf`, `v=c/D` reduced, supporting `≥k/H₀` points with `0<D≤2H₀`, `|c|≤4H₀k`. At all retained `q>Z₀` both denominators are units, `v=−τ_q` and `α∈Λ_q` modulo q.

I checked the §4 argument: divisibility of a monomial determinant gives low-degree support, translation and Bézout remove nonlinear components, and a larger sieve in **short intervals of length H²** for lines with ≥k/H points gives common compatible primes of weight ≥(log H)/8. At `H=k^(1/5)` this forces equality of rich-line intercepts over ℚ; running again over the slopes at varying H gives `J(H)≤√H` such rich lines and hence one with bounded H. The final reduction at every retained large prime uses `(m_q+1)(k/q+1)` as an upper bound on the population of an incompatible line. I found no gap in those steps; I did not verify the entire AP theorem.

The substantive input **before** §4 in Xu is not the privacy of large prime factors alone. With `N_i=n+id`, primitivity gives privacy above k; a perfect-power hypothesis then forces each large valuation to be a multiple of the same prime exponent ℓ. Xu §§2–3 extract dense groups with `N_{i+s_j f}=f β_j x_j^ℓ` for fixed small coefficients and offsets. For large ℓ the Frey curves lower to bounded level. A common residual trace class, the trace-class bound and a degree-six j-map give (X) with `τ_q=n/d` and `m_q/q ≪ 1/ℓ+q^(−1/14)`. In contrast on the (★) trial graph `i=−p mod f`, `f≡3 (4)`, prime p, `f≠p`, `p∤f`, failure just says `i ∤ (f+1)/4`. The natural slope at `q∤f` is `(p+i)/f mod q`. Even taking f itself prime only forbids `τ((f+1)/4)` of the `f−1` unit classes of p (`τ` here is divisor count). This does **not** establish a common trace class or a width bound on the quotients.

### 1.2 A width test even after selecting the pairs (PROVED)

Here is a version avoiding dependence on the tiny unspecified constant and allowing thin selections and sparse prime bands. Write `ω(Q)=∑_{q∈Q}(log q)/q`. Fix `0<a<b<s<t<1/4` and `0<η≤1`. Inside `k^a≤q≤k^b` take **any** prime set Q and centres `τ_q`. Suppose

    max_{0<D≤k^t, |c|≤k^(1+t)} ω{q∈Q : c+Dτ_q=0 mod q} = o(log k).               (NC)

Here c,D are integers. For any P in Xu's box with `|P|≥k^(1−o(1))`, vertical multiplicities `≤k^o(1)`, and any slopes of sizes `m_q≥1` covering it as in (X) (not assuming Xu's width bound),

    ∑_{q∈Q} log q / max(m_q,ηq) ≤ (2+o(1)) log k.                                   (1)

In particular the primes with `m_q≤ηq` have weight at most `(2η+o(1)) log k`. Thus even a positive weighted band of *sufficiently* concentrated primes is impossible. The array can depend arbitrarily on the centres and on k.

**Proof.** Adapt Xu §4. Put `R=⌊k^s⌋`, `N=(R+1)(R+2)/2`, `S=∑_{j=0}^R j(R−j+1)`. A nonzero N-row evaluation minor of the monomials of total degree ≤R has absolute value ≤`N! k^(2S)`. For each q replace each column `X^i Y^j` by `X^i Y^(j−m_q h) F_q^h`, with `h=⌊j/m_q⌋`, `F_q=∏_{λ∈Λ_q}(Y+τ_q−λX)` lifted integrally. This is unitriangular in Y-degree. Its q-divisibility gives valuation at least `S/m_q−N`, which is `≥(1−o(1)) S/max(m_q,ηq)` uniformly as `m_q≤k^b=o(R)` (use sets without repeats). This proves (1) if the rank is full.

Otherwise P is on a curve of degree ≤R. For an irreducible nonlinear component over ℂ of degree r not fixed under conjugation up to scale, there are ≤r² real points. For a real one, divide the box into squares of side `w=⌈k^(1/4)⌉`; grid intersections and the leftmost point of each component wholly inside a square (`G=G_Y=0`) give `O(rk/w+r²)` occupied squares. Mark one point in each. For each nonzero displacement of sup norm ≤w there are ≤r² pairs by Bézout with the translate: invariance would force a line. Nonlinear components in all thus cost `O(Rk/w+R²w²)=O(k^(1−Ω(1)))`. Vertical lines cost `≤R k^o(1)`. Some nonvertical line therefore contains `n≥k^(1−s−o(1))` points with distinct f. Spacing gives `Di=c+Af` in integers with `0<D≤k^t, |A|≤k^t/2, |c|≤k^(1+t)` for large k (the primitive direction `(D,A)` has sup norm `≤k/(n−1)`). Except on the primes in (NC) for this c,D, each slope gives at most one class of f: `(Dλ−A)f=c+Dτ_q` has nonzero right side, including when `q|D` (then also `q∤A` by primitivity). Counting ordered pairs of distinct first coordinates coinciding modulo q and charging divisibility to their differences gives

    ∑_{q not excepted in Q} (1/m_q−1/n) log q ≤ log k.

The subtracted term is `o(1)` since `b<1−s`. The excepted contribution to (1) is `≤η^(−1)o(log k)`. This proves the assertion. ∎

### 1.3 Simultaneous seven-chart avoidance (PROVED rel. `notes/z111/BLIND.md` Thm A and Mertens)

There is **one** profinite unit x avoiding every ET class in all seven charts at every period, with arbitrary prescribed tail quadratic signs after the BLIND square prefix, for which (NC) holds for **every** fixed nonconstant `F∈ℚ(T)` at `τ_q=F(x_q) mod q`, whenever defined. Poles can be omitted; their weight on these bands is negligible. Thus the array needed in (X) cannot follow just from the corresponding profile misses and signs, even for arbitrarily chosen pairs, including the direct shifts and the reciprocal shifts. For instance take `a=1/20,b=1/10,s=3/20,t=1/5`: Mertens gives weight `(1/20+o(1)) log k`, and (1) contradicts Xu's `10^(−8)` for all but bounded omitted weight.

**Proof.** On the branching tree of BLIND sample each coordinate conditionally by normalized Haar measure on the permitted choices intersected with the required sign. Above a large enough prefix this intersection has measure ≥1/4 among units. The tree from BLIND §3 uses measurable exclusions and budget inequalities. For `F=U/V` in coprime integral polynomials, outside fixed bad primes, `U,V` are linearly independent modulo q. For each *primitive* `(c,D)` the conditional probability of `cV+DU=0 mod q` is `O_F(1/q)` by the polynomial root bound. This includes poles by using `(1,0)`. Up to k the probability of at least `L=⌈log k⌉` such primes beyond the fixed initial exceptions is at most

    (C_F ∑_{q≤k} 1/q)^L / L! = k^(−ω(1))

by summing over increasing tuples, with no independence assumption. Union bound over all pairs of size ≤k², then Borel–Cantelli and countability of F. Nonprimitive pairs cost at most `O_a(1)` additional prime divisors of the content in the band. Even `O(log k)` primes there have weight `o(1)`. ∎

### 1.4 Height lock and scope (PROVED consequences; Assessment of the gap)

* For an actual prime p, (NC) is automatic, e.g. `τ_q=p` when `k^(1+t)<p≤k^C` for fixed C, by counting primes in the band dividing `0≠c+Dp`. Likewise `τ_q=1/p` using `cp+D`. But this fact **alone cannot exclude a proof by contradiction**: deriving concentration from failure using the actual size and factors would be exactly the missing new input. The adversarial theorem concerns profiles, not that derivation.
* Conversely concentration at a small scale may not contradict anything. With p replaced by the all-1 profile (a unit square), `i=f−1` gives `λ=1, τ_q=1` for the whole graph. For any fixed k, primes `p≡1 mod lcm(1,…,k)` reproduce this graph and miss all ET periods ≤k. Xu's line is genuine. No assertion concerning larger periods.
* At **fixed p** with k growing, any fixed rational `F(p)` gives the very intercept `−F(p)` over ℚ, so (NC) fails on a full band. Here even a rich line through that intercept would not be a contradiction. Xu §5 gets divisibility of `Dn+cd≠0` by almost all large primes up to k, then obtains three ℓ-th powers in arithmetic progression and uses Darmon–Merel. A transfer would have to supply **both** the width input and a contradiction from the line (with a step specific to four); none was found.
* Replay: the proofs use no computations. Source locations are Xu v1 §§2–4 (especially (3.4)–(3.5), (4.1)–(4.5)) and the branching estimate in BLIND §§1,3. Nothing here rules out nonlocal centres chosen using the full factorization, or producing a Frey packet using a new 4-specific constraint.

## 2. A single chart for arbitrary intermediate depths

Fix a prime `p≥5`, write `E(h,p)` for a three-term positive integer unit-fraction representation of `h/p`. At `P=p^j`, j positive odd, take `0≤r≤j`, `L=p^r`, `C=P/L`. Use positive integers

    (A,B)=1,   p∤ABEFk,   hEAB=P+k,   Fk=A+LB,
    Q=hEFB−1 ≥ 1,        ord_p Q=r.                                              (2)

We take `h=4,8`, or separately `h=1,F=1` in §2.2. The two rational coordinates and the denominators are

    x=k/P,    R=A/(LB),          X=EAB,    Y=C E F A,    Z=P E F B.               (3)

Thus `h/P=1/X+1/Y+1/Z`; the shares after multiplying by P are `h/(1+x)` and the remaining `hx/(1+x)` split in ratio `1:R`. In particular `x,R` parametrize a fixed surface even though the depth splitting can change. In the notation of GEOM §1, the three share valuations are `j,r,0`. The earlier sector uses only the endpoints r=0 or j. The identities

    A Q=P F+L B,               B(hEFA−L)=P F+A                                   (4)

will also control p-integrality in §3.

### 2.1 Completeness (PROVED)

For `h=4,8` this accounts for **every** solution at P with at least one denominator prime to p. To see the only possible cancellation obstructions, use this sign calculation for positive coprime a,b:

    w|a+b,   4ab | P+w or 1+Pw      ⇒      (ab/p)=−(−1/p)                       (5)

when `p∤ab`. Indeed w is odd, congruent to `−p mod 4`. At every odd prime `q|ab`, `w≡−P` or `−1/P mod q`; reciprocity gives `(q/w)=(q/p)`, using Jacobi symbols on the left. For 2 if present, `w≡−p mod 8` gives the same. Hence `(ab/p)=(ab/w)=(−1/w)`. In particular `p∤a+b`.

Write X for a p-free denominator. The largest p-exponent in the other two is at least j; if larger it is repeated, say `j+s`, `s>0`. Write the other two as `p^(j+s) g A,p^(j+s) g B`, `(A,B)=1`, `p∤gAB`. With `k=hX−P` we get `p^s k g AB=X(A+B)`. Hence `AB|X`, `k|A+B`, `p|A+B`. This contradicts (5). So the other denominators can be ordered `C g A,P g B`, `(A,B)=1`, `p∤gAB`. Now `k g AB=X(A+L B)` and `gcd(X,k)=1`. Thus `X=EAB`, `g=EF` with F integral. This gives (2) except possibly the last valuation. For `r<j` use (4). For `r=j`, `Q=P(F+B)/A`; `(F,B)=1` by (2). Take `a=F,b=B,w=Q/P` in the second alternative of (5), using `p∤A`. Then `p∤F+B` as required.

### 2.2 A four-specific entry: a mixed pentagon (PROVED)

Take `p≡1 (8)`, `h=1,F=1` in (2). **No divisibility of E by four is required.** Write `D=Q/L`, `J=EA−L`; both are positive integers and

    AD=C+B,    EB=1+L D,    BJ=P+A,    DJ=EC+1.                                  (6)

This is the pentagon of `LENGTH_THREE.md` §1 with the p-power split. The following sign picks out exactly the five slots:

    4 divides one of A,B,D,E,J    ⇔    χ(AB)=−1 for r even, χ(B)=−1 for r odd,   (7)

where `χ=(·/p)`. Call this a negative row. On specialization `P=p`, `r=0` or 1, any of the five slots pays **four**.

Here are the details. For a positive word `n=tuv−u−v≡1 (8)` with unit continuants, `DEDEKIND_ES.md` §4 gives the five-slot equivalence for `(tu−1/n)` (Jacobi symbol of `tu−1` modulo n), also `(tv−1/n)` by reversal. For a boundary letter 1 this is elementary: `n+1` splits into two factors `(u−1)(v−1)` for `t=1` or `(t−1)v` for `u=1` (and symmetrically), of opposite parity with even factor twice an odd integer. The sign of the dividing continuant is negative exactly when the odd factor is `3 mod 4` by QR. In the first split this gives a slot at its successor; in the second, either `4|t` or `v≡3 mod 4, t≡3 mod 4, 4|tv−1`. If the odd factor is `1 mod 4`, the odd part of the even factor is too and none of the five slots works.

* For r even use the word `(u,t,v)=(A,E,B)`, so `n=P+(L−1)B≡1 (8)` and its slots agree modulo 4 with the five in (7). Its sign is `(AB/n)` since `B(EA−1)≡A mod n`; A,B are units by coprimality. On odd parts of A and B reciprocity computes this sign with `n≡−B mod A, n≡−A mod B`. But `C≡−B mod A`, `P≡−A mod B`, C and P are odd powers of p, and their supplements at 2 agree with n. This gives `χ(AB)`.
* For r odd use `(A,D,J)`, so `n=P+(C−1)J`, `AD−1=B+C−1`, `DJ−1=EC`. Again all slots agree modulo 4. We have `gcd(E,L)=1` and `p∤J` by (6), so `gcd(EC,n)=1` using `n=AEC−J` and `J=EA−L`. Since C is square, the sign is `(E/n)`, equal by reciprocity to `χ(E)` since `n≡L mod E`. This is `χ(B)` by (6).

At `P=p` the appropriate n is exactly p. Thus the five-slice theorem including the boundary gives `E(4,p)`. There is no analogous payment for eight. This step uses the full mod-four slot equivalence, not simply the existence of nonresidues. It is the **payment** that is four-specific; (7) re-identifies a sign on available rows and does not produce even one of them.

## 3. Fixed curve theorem (PROVED rel. Siegel, §2)

Suppose `j→∞`, `j→1` in the profinite integers and `r→ε` there with `ε=0` or 1. Take rows (2) with either `h=4,8` or the negative `h=1` test of §2.2. If infinitely many `(x,R)` in (3) lie in **any fixed proper algebraic subset of the plane**, then `E(h,p)` in the first case, `E(4,p)` in the second. There is no multiplier ceiling, shape restriction, closeness hypothesis or need for two synchronized rows. In particular at a failure every such sequence eventually avoids *each* fixed curve. This is not a statement with uniformity in the choice of curve.

### 3.1 Two ends

By `ord_p x=−j` the points are unbounded in height. On an irreducible curve through infinitely many (geometrically integral by density), take its smooth projective model. The following functions have values in `ℤ[1/p]` by (2):

    x,    (1+x)R,    (1+x)/R,    (1+x)(R+1)/x.                                  (8)

For example the last is `hEAF/L`. They recover the function field. By Siegel the union of their geometric poles has at most two points and, when there are two, the genus is zero. Indeed use the affine image by (8) and omit the finite bad locus of the birational parametrization.

One end is seen at p since `|x|_p=P`. At the real place pass to limits of x,R on the compactified positive half-lines. For `x→0` the last function diverges. For x tending to a finite positive value, R cannot also tend to a finite positive value. Otherwise `A≍LB`, `k≍P`, `A≥cP` and `EAB≪P`, forcing bounded E,B,F and `L≫P`, impossible since `L|Q=hEFB−1>0`. So one of the middle two functions diverges. In either case the second end has x finite. If `x→∞` instead, then

    h E F B=(1+1/x)(1+1/R) ≥ 2,

so R stays bounded at the real end. Here `r→∞` in ordinary size: for bounded r, `h E F≤2(1/B+L/A)` would bound E,F and at least one of A,B. Then (4) and positivity of both parenthesized multipliers give `A,B=O(P)`, so `k=(A+LB)/F=O(P)` contradicts `x→∞`. Thus at p we have `|R|_p=L→∞`. In this last case R distinguishes the ends. Compactness on each local projective curve justifies taking the limits; one end, but not the other, is a pole of x or, in the last case, of R. Hence there are **two distinct rational** poles in the union, since this distinction is Galois invariant.

Choose a rational parameter T zero at the p-end and infinite at the real end. All four functions are Laurent polynomials. Outside p both T and its inverse have uniformly bounded finite-place costs: each extreme power at a pole gives a monic polynomial equation for T or its inverse with coefficients linear in the corresponding integral value and fixed rationals. The root bounds are 1 off finitely many denominator primes, fixed otherwise. Thus on a subsequence `T=c p^n`, c fixed nonzero rational, `n→∞`. If x has pole order d at zero then `j=dn+b` eventually for a fixed integer b. As `b≡1 mod d`, rescale by a fixed rational to use

    Y₀=p^((j−1)/d),        P=p Y₀^d,       L=p^ε Y₀^m,       0≤m≤d.                 (9)

Indeed `ord_p R=−r` gives `r=m(j−1)/d+b′` with fixed integral slope m in the parameter exponent, and `b′=ε` by the phase (`(j−1)/d→0` profinitely).

### 3.2 Specializing at one, not at a root of the curve

Use Y₀ as polynomial variable. By the pole order, `k=P x` is polynomial. The rational function `L R` is a ratio of coprime integral polynomials. Their common divisor at integer arguments divides a fixed nonzero integer by the polynomial Bézout identity. Fix it and the signs along a subsequence. Hence the actual A,B are rational polynomials as well. E,F from (2) are now rational functions integer-valued on an unbounded sequence of integers, so are polynomials: the proper-fraction remainder tends to zero while the polynomial part has bounded denominators. The equations (2),(4) hold identically. All of `A,B,E,F,k` have p-unit constant terms, since `Y₀→0` p-adically and their values are p-units.

The p-integrality argument is essential. For the multiplicative p-adic Gauss norm `‖·‖` on these polynomials, each norm is at least 1. As `‖P‖=1/p` and `‖L‖≤1`,

    ‖E‖‖A‖‖B‖=‖k‖,        ‖F‖‖k‖≤max(‖A‖,‖B‖).

Thus `‖E‖=‖F‖=min(‖A‖,‖B‖)=1`. In the second identity of (4), `hEFA−L` has p-unit constant term by the identity itself, whence `‖B‖≤‖A‖` and `‖B‖=1`. Now `‖Q‖≥p^(−ε)`: if `m<d`, compare the coefficient of degree m in `A Q=P F+L B`, whose lower coefficients vanish. For `m=d, ε=0` the same coefficient is a unit. For `m=d, ε=1` we have `r=j` and the coefficient has order one, since `p∤F+B` at the actual points by (2),(4), hence also at zero. Thus `‖A‖‖Q‖≤p^(−ε)` gives `‖A‖=1`, and `‖k‖=1`. This adapts the Gauss idea in `notes/z109/RETURN.md` §9 without requiring equal leading degrees.

At `Y₀=1` all five polynomials therefore have p-integral values. At every other prime they take integral values by continuity, since `Y₀→1` there by phase. All five are positive for large positive real arguments and stay positive down to 1: at a first zero, `hEAB=P+k>0` and `Fk=A+LB>0` in succession preclude any zero. We have obtained (2)'s two polynomial identities in **positive integers** at `P=p, L=p^ε`; these suffice in (3), without coprimality conditions. For §2.2 we also need the five slots: `D=Q/L` is polynomial by (4) and `A(0)≠0`; at 1 its denominator divides `p^ε` by `EB=1+LD`, and it is p-integral too: `Q=hEFB−1` is p-integral coefficientwise, and when `ε=1` the identity `A Q=P F+L B` gives `‖Q‖≤1/p`. Thus dividing by `p Y₀^m` is legitimate. J is also positive integral by `BJ=P+A` and `J=EA−L`. All slots persist modulo four by continuity. The word at order one now pays by §2.2. ∎

## 4. All-sequence repulsion under failure

**Input (Assessment of status).** Andrew Sutherland's Dec 15, 15:13 UTC rerun, cached `D/sources/sutherland_vojta_dec15.html`, reports all checks pass on `TruncatedVojta`, `EffectiveVojta`, `UnboundedVojta` at `d8a83e95f278`; the three solution exports are byte-identical to Dec 12, the comparator change concerned instance priorities in challenge files. I use only `truncated_height_inequality`, degree one over ℚ, in the form of `notes/z108/GEOM.md` §3 (4): for a smooth projective geometrically integral variety and reduced SNC boundary D, big H and any rational `δ>0`, off a proper closed set

    h_{K+D} ≤ N^(1)(D)+δ h_H+O(1).                                                (V)

Here the count charges each prime meeting D just once, off a fixed bad set. Label: **rel. Lean-checked 383, unrefereed**, using the informal specialization in `notes/z108/HU.md` §3; the statement-to-paper match, including counting-model definitions, is not certified by the rerun or independently audited here. Also use the usual height machine and blowup formula. No effectivity or uniformity over ε, varieties or p is inferred.

**Theorem (rel. (V)).** Fix the assumptions of §3 except the algebraic subset condition. Assume failure of `E(h,p)` (of `E(4,p)` in the negative pentagon case). Put `H=log P`. Then every such sequence satisfies

    log rad((P+k)(A+LB)) = log((P+k)(A+LB)) + o(H).                                (10)

Moreover consider `S=Bl(ℙ¹_x × ℙ¹_R)` at `(0,−1),(−1,0),(−1,∞)`, with boundary Δ the **strict transforms only** of the four toric sides. For **any fixed closed point** of S not at a boundary crossing, the height of the exceptional divisor of its blowup on the lifted sequence is `o(H)`. E.g. on the torus the sum over all places of the minimum of the two log proximities to prescribed nonzero rational `x₀,R₀` is `o(H)`, and any power contact at p to a fixed algebraic value of R in the open side `x=∞` suffices for payment. Similar tests are allowed after any fixed sequence of boundary-corner blowups with reduced total boundary. Thus one may measure secondary directions even at the vertices, but not count approach to a crossing alone.

**Proof.** By §3 the points eventually avoid every fixed proper closed subset, including any chosen exceptional set of (V), also after fixed birational lifts isomorphic over a dense open. Heights of any fixed birational coordinates are `O(H)` by (3) and rational formulas: sorting denominators gives the least ≤`3P/h`, the next ≤`2P` times the least, the last ≤P times their product by positivity. For (10) use the six coordinate sections at `0,−1,∞` on the product. The log canonical height is `ht(x)+ht(R)+O(1)=log((P+k)(A+LB))+O(1)` since both fractions in (3) are reduced. Outside p, the support is among the primes of `k(P+k)AB(A+LB)`, hence among the primes of the product in (10). Apply (V) with arbitrarily small fixed δ.

On S we have `K+Δ∼0`, since each centre was on just one side. Off p the reductions miss Δ: a zero of x costs at most the order of `R+1` by (2), and a zero or pole of R at most the order of `1+x`. In the respective blowup charts these inequalities avoid the strict transforms. Hence `N^(1)(Δ)=O(1)`, also after fixed lifts using only reduced inverse images. Corner blowups add no discrepancy with that boundary. Blowing up the stated point adds one exceptional divisor to the log canonical class, whether the point was on exactly one boundary component or off the boundary entirely. The lifted boundary is still SNC. Applying (V) again proves the claim; the local minimum formula is the usual Weil function for the point ideal. ∎

**What this changes (Assessment).** No ceiling on k, no prior requirement of comparable labels, and no demand for the middle valuation to be 0 or j at each finite stage. In contrast with `notes/z112/DRIFT.md` §§13–14 only **one** row is needed, and the conclusion under failure is for the whole population at the indicated phases. This does not resolve that note's two-row real-only question. The test on the negative pentagon is four-specific even though the geometric repulsion is not.

## 5. Controls and missing supply

**The intermediate phase is indispensable (PROVED).** Take `h=8`, `(p,k)=(131,21),(241,7)`, `r=3`, `A=B=1`, `F=(1+p³)/k`, `E=(P+k)/8` at any odd `j>3`. These are primitive (2) by substitution. They give a constant `R=1/p³` even with `j→1` profinitely, at two actual failures. Thus a bound on r, or a phase just on the maximum depth, is not a replacement for §3. Here `X,Y,Z` would use `C=p^(−2)` on naive specialization. For four the analogous blind construction would not establish (7).

**Finite replay (EVIDENCE, one Python integer implementation).**

```sh
ulimit -v 600000; timeout 60 uv run --offline --no-project python -B scripts/z116_vojtainv_mixed.py
```

This uses the divisor identity for the two-term remainder and `z108_geom.py`'s square divisors. Every sorted solution at `5³,5⁵,7³,11³,13³,17³` for `h=4,8` was checked for the §2.1 decoder when primitive. E.g. at `4/5⁵` the populations at `r=0,…,5` were `18,32,48,52,56,36` plus 106 scaled; thus the intermediate case is substantive. Also zero triples at `8/p` for `p=11,17,131,241`, the wrong-phase controls, first unrestricted witnesses for all 14 (★) prime zeros and 3361, §2.2 at `P=p` in a bounded box, and (7) for `j=3`, `A≤120` at `p=17,41,73,89` (respectively 206,188,280,368 negative rows across r). No assertion of a restricted hit. Squares have no negative unit character and the proof uses one prime place; no assertion for 4545. No finite computation is an input to §§3–4.

**Gap (Assessment).** Missing is a supply of negative pentagons or full rows with a forbidden concentration, not ordinary local points. In particular a generic power-scale p-adic approach to a boundary **corner** at intermediate depth has zero log discrepancy. A fixed p (not an averaged integer) and an additional matching datum are essential. In particular any proposed construction with a squarefull part `≥P^c` (`c>0` fixed) of `(P+k)(A+LB)` would contradict (10); if it also worked at `8/131,8/241`, it would contradict (V) there. This is a gate, **not** evidence that squarefull examples exist at soluble primes.

## 6. Pure sectors: exact list at fixed arithmetic phase

**Theorem (PROVED rel. §3 for completeness, no (V)).** Fix `p≡1 mod 4` prime, `h=4,8`. Keep `j→∞, j→1` profinitely. In just the two pure sectors `r=0,j` there is a *single finite menu* of polynomial triples in P with the following properties:

* For **each** fixed proper algebraic set in the `(x,R)` plane, eventually every row in that set comes from this menu. Conversely all menu rows lie on a fixed proper algebraic set. The onset can depend on the set.
* The number of distinct **unordered** menu rows at each sufficiently late order is exactly `7 n_I+5 n_II`, with `n_I,n_II` the unordered ordinary counts at p (respectively one and two p-divisible denominators). Every ordinary solution contributes. This counts these deformations, **not all solutions at P**.
* **Radical corollary (rel. (V)).** Throughout both sectors, **without assuming failure**, (10) holds. Thus even a four-specific proposal to feed the flipped theorem using a fixed positive log share in repeated powers of that product would fail here. In contrast non-corner contact can occur on the menu.

### 6.1 Finding the menu

If a fixed algebraic set contained infinitely many rows off the indicated list below, apply §3.1–2 on their curve without any assumption of failure. We obtain polynomials with `P=pY₀^d`, p-integral coefficients and unit constant terms for `E,F,A,B,k`. Write a lower-case letter for polynomial degree just in the degree arguments, with `a,b` for A,B, `e,f` for E,F. Positive leading coefficients allow degree comparisons for sums.

**II (`r=0`).** Swap A,B to have `a≥b`. Put `M=h E F`. From (4),

    (MA−1)(MB−1)=1+h E F² P,       h E F A B=P F+A+B.

Modulo p the first product is one, so E,F,A,B all reduce to nonzero **constants**. We have `k=O(P)` along the sequence by the real estimate of §3.1, so `e+a+b=d` by `hEAB=P+k`, and `f≤a`. At degree d the coefficient of `P F` has valuation one. The second identity therefore requires one of E,F,A,B to have degree at least d: otherwise every product making that degree has two nonconstant coefficients, hence valuation at least two. Thus either `a=b=0` or `a=d,b=e=0`. In the latter case `MB−1` divides `P+h E B²` by `A(MB−1)=PF+B`; the binomial is irreducible by the root valuation of denominator d. Hence F has degree zero or d, and correspondingly k has degree d or zero. The **five deformations**, starting at an ordinary row at p, are:

1. Fix A,B,F (and k), `E=(P+k)/(hAB)`.
2. In either orientation fix E,B and k, `A=(P+k)/(hEB), F=(A+B)/k`.
3. In either orientation fix E,B and F, `A=(PF+B)/(hEFB−1), k=(A+B)/F`.

**I (`r=j`).** Here X and Y in (3) are p-free. Interchange them if necessary, i.e. B and F, and put

    W=(B+F)/A=(h E B F−1)/P,     K=h E A F−P,     K B=A+P F.                     (11)

W is polynomial by (4) and `A(0)≠0` (or by polynomial division from integral values). Its Gauss norm is at most 1 by `AW=B+F`. It has unit constant term by the noncancellation of §3.2. Thus `h E B F≡1 mod p` gives constant reductions of E,B,F, and `AW=B+F` gives the same for A,W. Take `b≥f`. Comparing degrees in `h E B F=1+P W` and `A W=B+F` gives `e+a+f=d`.

If `b<d`, the degree-d coefficient of `P W` forces `e=d`, exactly as for II. So `a=f=0` and `K B=A+P F` forces B constant since this binomial is irreducible. If `b≥d`, then `deg K≤d+f−b≤f`. For `f<d` the degree-d coefficient of `h E A F=P+K` is p, so exactly one of E,A,F has degree d, the others zero; in particular `f=0` and K is constant. For `f=d` we have E,A constant and

    K k=P²+h E A²,                k=h E A B−P.

This last binomial is irreducible in `ℚ[Y₀]`: a root generates the imaginary quadratic field `ℚ(√(−hE))` as a subfield by taking its d-th power and rescaling. At the odd p this quadratic field is unramified since `hE` is a p-unit. Its extension by the root has degree at least d by valuation `−1/d`. Thus `deg K≤d` forces K constant. The **seven deformations** are:

1. Fix A,B,F (and W), `E=(1+P W)/(hBF)`.
2. Choose either p-free slot for Y. Hold its shift K and two of E,A,F fixed. Solve `h E A F=P+K` for the third, then `B=(A+P F)/K`.

### 6.2 Integrality and counting

In the converse direction start with any fixed ordinary solution. These rational polynomials match it at `P=p` by (2),(4),(11); use (3) for the actual triples. All fixed positive denominators in the formulas are p-units by §2.1, including `hEFB−1` in II and K in I. The remaining shift `k=h E A B−P` is polynomial. The equations for the two sectors hold identically, e.g. in I case 2 multiply `K B=A+P F` by `h E A` to get (11)'s product `K k=P²+h E A²` and substitute to get `Fk=A+P B`. Hence the values are integral at P sufficiently close to p modulo a fixed p-unit modulus, which holds eventually by phase. They stay p-units whenever they were p-units at p, since `P≡p mod p`. In I case 2 the identity `A W=B+F` and its nonzero residue persist; in all cases (2)'s valuation follows from (4). To retain `(A,B)=1`, take the progression sufficiently fine at all primes dividing any fixed label A or B, so the unchanged opposite value modulo these primes suffices. In the only case with both A,B moving (I case 2 with A varying), `KB=A+PF` forces a common prime to divide fixed F or p, again excluded by the progressions. Here the ordinary coprimalities include `(A,F)=1` and `(B,F)=1` by (2). All polynomials used for positive quantities are positive at sufficiently large arguments. Conversely §3.2 already gives integrality and positivity at order one. All labels remain p-units there by the constant reductions. Any fixed prime dividing both `A(1),B(1)` divides both values along the sequence eventually by continuity (away from p). This contradicts primitivity. Thus decoding at order one recovers the labels in the formulas.

Each deformation gives a rational parametrization in (3), hence fixed algebraic dependence. Different ordinary solutions cannot give the same unordered polynomial triple by specialization. Nor can different deformations from one solution do so. At p there are no repeated denominators (see `notes/z81/B2_DUALITY.md` §E; doubling converts an eight-solution to a four-solution). Thus identify the slots by their values at p. The labels in (2) are recovered on the infinite sequence by §2.1. In II the alternatives distinguish constant labels, growing A with fixed k or growing A with fixed F, and their swaps. In I case 1 both p-free slots grow linearly; in case 2 only Y does, X growing quadratically by `kK=P²+h E A²`. Then exactly one of E,A,F grows. This proves distinctness as polynomial triples; accidental coincidences are finite. The same list covers every ordering within a sector.

### 6.3 The radical check

On each deformation `G=(P+k)(A+LB)=h E F A B k` is a squarefree polynomial in P up to its nonzero rational scalar and `G(0)≠0`.

* In II the varying factors are either one linear polynomial or two distinct linear polynomials. Indeed with k fixed the two possible roots are `−k` and `−k−hEB²`; with F fixed they are `−B/F` and `−hEB²` (distinct since `hEFB>1`). In I case 1, the roots `−1/W` and `−A/B` are distinct since `AW=B+F`.
* In I case 2 keep the orientation of (11). The product `E F A B` is the same in both orientations; the extra factor is constant K or the other shift `k=(P²+h E A²)/K`. A common root of k and E,A or B is impossible by `k=h E A B−P` and nonzero constant terms. Use the following table, suppressing nonzero rational factors. The varying one of E,A,F equals a constant times `P+K`.

| varying | B | k |
|---|---|---|
| E | `A+P F` | `F P²+A P+A K` |
| A | `(H+1)P+K` | `(H+1)P²+2P K+K²`, `H=h E F²` |
| F | `P²+K P+h E A²` | `P²+h E A²` |

In the A row the quadratic has negative discriminant. In the F row the first discriminant is nonzero since K is odd, and neither polynomial vanishes at `−K`; the quadratics have no common root since they differ by `KP` and have nonzero constant. In the E row a coincidence of the linear roots or a repeated quadratic root would require `A=FK` or `A=4FK` respectively. But `K B=A+P F` at p would then imply `K|F` since K is a p-unit. This contradicts `(A,F)=1` since `K≡3 mod 4` at `p≡1 mod 4`.

Apply (V) on the P-line with divisor `0,∞` and the distinct roots of G, so log canonical degree `deg G`. The count outside finitely many places costs at most `log rad(G(P))+O(1)` since P is a power of the fixed p. This proves (10) on the menu. Off the menu §6.1–2 give the density property needed in §4 for **every** fixed proper exceptional set. This proves the radical corollary without assuming failure. ∎

**Finite check (EVIDENCE, same-lane Python).** `ulimit -v 600000; timeout 60 uv run --offline --no-project python -B scripts/z116_vojtainv_lifts.py`. Enumerate every ordinary solution at the 51 primes `p≡1 (4), 5≤p<600`. For each base row, test positivity, integrality, distinctness within that row, p-units, exact valuations, coprimality and the equation at one large **polynomial argument in a progression** (not an actual power). Counts for h=4: `664,336` bases I,II, 6328 lifts; h=8: `361,118` bases and 3117 lifts. This does not test (V) or completeness.

## 7. A two-integer test with no square requirement

**Theorem (rel. (V) only in degree one, §3 and §6).** Fix a prime `p≡1 (4)`, `h=4,8`. As before `P=p^j`, `H=log P`, `j→∞`, `j→1` profinitely. Choose either pure chart. Use **arbitrary positive integers k,W** subject to `p∤kW`, `h|W` and `h|N`, with positive discriminant as stipulated below, where

    I: N=1+P k,       II: N=P+k.

Put

    z=k² W/N,       Δ=W(k² W−4N),         sf(n)=positive squarefree part of |n|.

Require `Δ>0`, and for some fixed rational `c>4` with `c(c−4)` a rational square and fixed `δ>0`,

    |z−c| ≪ P^(−δ),                 log sf(Δ)=o(H).                               (12)

Then **eventually `z=c` and Δ is a square**, and `E(h,p)` follows. Conversely an ordinary solution gives such a sequence in one of the charts, with sf equal to 1. In fact (12) in I forces a Type I solution at p, and similarly for II. The test only needs a small squarefree part, not bounded discriminant, and neither factor of Δ individually has to be powerful. It will not suffice to drop the split test or to set `c=4` (see §8). No production of these two integers satisfying (12) at every p is claimed.

**Reason for the test.** With `M₁,M₂=(kW±√Δ)/2`, both `M_i/h` are algebraic integers by their monic equation. The denominators

    I:   M₁/h, M₂/h, P N/h,               II:    N/h, P M₁/h, P M₂/h

are positive, with reciprocal sum `h/P`. The two conjugate labels have symmetric ratio `(M₁+M₂)²/(M₁M₂)=z`. When Δ is square these are primitive integer solutions of the specified type, since `M₁M₂=WN` is a p-unit. In the converse direction take B,F in (11) as labels in I, A,B in II. Call the two labels a,b, the sum quotient `(a+b)/k` f and the multiplier of `hab` in N e. In I this k is W of (11), not the shift k there. Hold `a,b,k,f` fixed as P increases and take `e=N/(hab)`, integral eventually by phase. Set `W=h e f²`; then `z=(a+b)²/(ab)>4` by non-repetition and the discriminant is square. All required p-units follow from §2.

### 7.1 The rational surface with both discriminant branches

No degree-two Vojta or uniform family of twists is needed. Use **rational** points

    I: (u,v)=(kP,W/P²),          II: (u,v)=(k/P,PW),
    z=u²v/(1+u),       v(u²v−4u−4) = Δ/P² in I, Δ in II.                           (13)

The following proof works also if `c=4, Δ>0` and the convergence condition in (12) holds. We first prove the points lie on a fixed proper algebraic set eventually. Take `X=ℙ¹_u × ℙ¹_v`, with reduced divisor

    u=∞,    v=∞,    v=0,    G: u²v=4(1+u).

Its log canonical class before resolution is `(1,1)` since G has bidegree `(2,1)`. Let `a=log k`. From `z≍1` we have `k=O(P)`, `W≍P/k` in I, and `k=O(√P)`, `W≍P/k²` in II, by positivity. Define `B₀=H` in I and `B₀=H−a` in II. Resolve as follows with **reduced total** boundary.

* At `(∞,0)` the local branches in coordinates `t=1/u,v` are `t=0, v=0, v=4t(1+t)`. One blowup suffices, subtracting its exceptional divisor from the log canonical class by the ordinary triple point formula. Its height is at most `a+H+O(1)` in I (real) and `H+O(1)` in II (p-adic), using the minimum of the two log proximities.
* At `(0,∞)` with `w=1/v` the branches are `w=0` and `w=u²/(4(1+u))`. Blow up once (no correction), then blow up the ordinary triple point `u=w/u=0` (subtract its exceptional divisor). The latter height is bounded above by the first exceptional height plus `O(1)` by pullback. This is at most `H+O(1)` in I (p-adic), `H−a+O(1)` in II (real). In both bullets off p there is no contribution at finite places: u,v are integral there. The other intersections are transverse.

These costs leave log canonical height at least `B₀−O(1)`: before resolution the coordinate heights total `3H+a` in I and `3H−2a+O(1)` in II. For `c≠4` there is an extra gain at a **point**, not along an interior curve. In I the real points approach `t=0, v/t=c` on the first exceptional, since `v/t=z(1+t)`. In II they approach `u=0, w/u²=1/c` on the last exceptional since `w/u²=1/(z(1+u))`. These are smooth points of one component, not crossings; the approaches have power rate by (12) and `u≤O(P^(−1/2))` in II, `t≤1/P` in I. Blow up that point and gain `≫H`.

In every case the truncated count on the resolution is at most

    log rad(Δ)+O(1) ≤ ½(log Δ+log sf(Δ))+O(1)

by (13). At `c>4` this is `≤B₀+o(H)` by (12) and `Δ=W N(z−4)`. At `c=4` we do **not** make the extra blowup: the same identity makes the count `≤B₀−δH/2+o(H)`. All ample heights on the fixed models are `O(H)` by rational formulas. Thus (V) forces the asserted proper closed set. Only fixed models were used. This step itself needs only that `log sf(Δ)` be below `2δH` (for `c>4`, with δ reduced if needed to the chart approach rate) or `δH` (for `c=4`) by a positive multiple of H. The next step uses the full `o(H)`.

### 7.2 From the exceptional curve to a square

Pass to a fixed curve carrying infinitely many of the points, as in §3. The functions u,v are S-integral, `S={p,∞}`. In I, u has a pole at the real end and tends to zero at p, v has a pole at p and tends to zero at infinity. In II the roles are reversed. The two-pole proof of §3.1 applies verbatim (the valuation of u at p is `±j`). Thus on a subsequence

    T=p^((j−1)/d),    P=pT^d,    k,W∈ℚ[T].                                     (14)

Indeed u,v are Laurent with precisely the indicated p-end orders `j,−2j` or `−j,j` on the points; after extracting P from (13) no negative powers remain. Both k and W have p-unit constant terms. For any fixed nonzero `D(T)∈ℚ[T]` taking nonzero integer values at these arguments, we have

    log sf(D(T)) ≥ (deg J₀−o(1)) log T,

where `J₀` is the product of the distinct monic irreducible factors other than T occurring with odd multiplicity. Indeed apply (V) to the T-line with boundary zero, infinity and the roots of `J₀`. Off fixed primes the count is bounded by the log radical of an integral scalar multiple of `J₀(T)`, so the latter has full radical up to `o(log T)`. Higher powers cost `o(log T)` in total, and fixed primes also cost only `o(log T)` with multiplicities by the same estimate. Square factors of D do not affect parity. The constant case is immediate.

Consequently Δ is a constant times a power of T times a polynomial square. For `c>4` its degree is even and its leading coefficient a rational square: `Δ/(kW)²→1−4/c`. Thus Δ itself is a square polynomial in `ℚ[T]`. The denominators above are now ordinary integral ones. The coordinates (3) of these rows are rational functions of T (recover them from the three shares), hence on a fixed algebraic set. In §6 a compact ratio of the two p-free slots in I only occurs with both B,F constant; dually in II the ratio of the two p-multiple slots is compact only for A,B constant. Thus z is eventually from a finite set and must be c. The proof applies starting with any countersequence, as required.

## 8. Why not aim for equal conjugates?

**Theorem (rel. (V), as in §7).** With all the preceding hypotheses except that now `c=4` and `Δ>0`, (12) is impossible. In particular a power approach to the diagonal with subpower squarefree cost cannot be supplied even assuming ordinary solubility. At exact equality a rational repeated denominator would be needed. In II this also follows from `k²W=4(P+k)`, odd `k≡3 mod 4` and `p∤k`. In I it follows from `k²W=4(1+kP)` in the same way.

**Proof.** By §§7.1–2, (14) holds and `Δ` is a square polynomial up to scalar and a power of T. On writing `T=Y²`, both roots `M₁,M₂` are polynomials in Y over a fixed real number field. Use the Gauss norm over a completion above p, as in §3. Their constant terms are p-units since their sum is p-integral and their product a unit at zero. Thus both norms are at least 1.

**II.** Put `m_i=‖M_i‖`. Then `m₁ m₂=‖W‖‖k‖` by the product, while `‖W‖‖k‖≤max(m₁,m₂)` by the sum. Also `(M₁−1)(M₂−1)=1+P W`, with both constant terms on the left p-units. Thus `max(m₁,m₂)≤max(1,‖W‖/p)`, forcing all norms to be 1. Reduction of this last product makes both M's constant modulo the maximal ideal, hence also k,W by the sum. Now `k²W∼4P` at infinity, so its leading coefficient has p-order one. Since k has rational coefficients, it must be constant. W has degree d in T and leading coefficient of order one. It has a non-T factor to odd multiplicity: otherwise `W(0)` a unit would imply even valuation of the leading coefficient. Such a factor must divide `P+k` by the square class of Δ, hence must be the whole irreducible binomial (p-order of roots `−1/d`). So W is proportional to `P+k`. Then z is constant 4, impossible.

**I.** Here `m₁m₂≤‖W‖ max(1,‖k‖/p)`, and `‖W‖‖k‖≤max(m₁,m₂)` forces `‖k‖=1` since `min(m₁,m₂)≥1`. Then `min(m₁,m₂)=1`. Neither can be larger: if `m₁>1`,

    (k M₂−1−P k) M₁=(1+P k) M₂

would give `‖k M₂−1−P k‖<1`, whereas its constant coefficient is a unit by this same identity. Thus all norms are 1. Modulo the maximal ideal `(k M₁−1)(k M₂−1)≡1`, making k and the M's constant in reduction, hence W also. As `k W∼4P`, one of k,W is constant. With k constant use the preceding odd-factor argument on W and `1+kP`, irreducible again, to get `z=4` identically.

Finally let W be constant and put `V=k W−2P`, with `P=pY^(2d)`. Consider the real polynomials

    (V+√Δ)(V−√Δ) = 4(P²+W).

Each factor has degree `2d` with leading coefficient `2p`, since `Δ=o(P²)`. All roots have modulus `R=(√W/p)^(1/(2d))` and none is real, so both constants equal `2√W`. In particular `√W` is rational, hence integral as W is an integer. After scaling `Y=R Z` the two polynomials are self-reciprocal (conjugation pairs inverse roots). Thus for the rational coefficients of V at indices i and `2d−i`, if nonzero, the ratio `R^(2d−2i)` is rational. Its exponent at p forces `d|i`. Hence

    V=2P+bY^d+2√W,      Δ=4pbY^(3d)+(8p√W+b²)Y^(2d)+4b√W Y^d.

If b is nonzero the quadratic in `Y^d` after division by `Y^d` must have a repeated root (Δ is a polynomial square over ℂ). Its discriminant is `b⁴−48p√W b²+64p² W`, whose vanishing would require `b²=8p√W(3±2√2)`, impossible since b and `√W` are rational. Thus `k W=4P+2√W`. At `T=1` k must be an odd integer by phase and p-integrality. But the even p-unit `√W` now divides `4p`, leaving only 2 or 4; these give respectively `p+1` or `(p+2)/4`, neither an odd integer. ∎

**Controls and gap (PROVED by substitution, Assessment of supply).** This is a fixed-prime test, not a way of providing a favourable square class. At the actual failures `(h,p)=(8,131),(8,241)` take II with `k=5,7` respectively and `W=8(P+k)`. Then `z=8 k²` is constant, `Δ=8(8k²−4)(P+k)²` has bounded squarefree part, but `z(z−4)` is not square (an integer `c>4` has `c(c−4)` strictly between consecutive squares `(c−3)²,(c−2)²`). Conversely rounding `W` to a nearby multiple of eight prime to p around `9(P+k)/(2k²)` gives a fixed split target `9/2` at rate `O(1/P)` even there, with no small squarefree bound. These two examples do not combine. The criterion has no supplied four-specific step. As in §5 no square or composite base or restricted line is covered by a positivity claim. No new computation is used in §§7–8.

## 9. Moving bad primes and two different ends

Let `p≥5` be fixed prime, `h=4,8` or (for §9.3) 1. Use **positive rational** denominators `z₁,z₂,z₃` for `h/p`, so `u_i=z_i/p` have reciprocal sum h. Write D for the lcm of the three reduced denominators of the z's. The point about moving primes is that one can control just the **denominator primes and their exponents**, not where in the triple they occur. They can be shared.

### 9.1 Hypotheses and result

Call a sequence of positive integers D *aligned* here if `D→∞`, its least prime factor tends to infinity, `log rad D=o(log D)`, and for each fixed pair of positive integers d,M eventually

    q^a ∥ D,    d|a         ⇒         q^(a/d) ≡ 1 mod M        for every such prime q.       (15)

This works in particular for `D=Q^m`, `Q>1` an arbitrary integer with least prime factor tending to infinity, `m→0` profinitely through positive integers. Another option is arbitrary growing multiplicities with **all** q tending to 1 profinitely, uniformly over the support. The height assumption on the radical is separate if multiplicities need not grow. Any unbounded sequence of unitary divisors tending to infinity retains (15) and the least-prime condition, but needs its own radical check.

**Moving denominator theorem (rel. (V) in §4).** Let D be aligned. Each of the following suffices for `E(h,p)`:

1. Infinitely many rows lie in a fixed proper algebraic subset of the reciprocal surface.
2. There is positive-rate approach to any fixed non-corner point as in §4, now on the model of `notes/z108/GEOM.md` §3: use the share plane with its three base points blown up and boundary the three strict edges. More precisely the height of the point ideal is `≥δ log D` infinitely often for some fixed `δ>0`; this may include **all** places, and may be tested after any fixed list of corner blowups.

In either test a subsequence of the z's converges at **every finite prime** to a *single* positive integral solution (ordinary integers embedded diagonally). No bounded set of bad primes, absolute multiplier ceiling or preassigned p-adic pole order is required. In particular any single algebraic interior-of-edge target for the shares with real error `O(D^(−δ))` works; a vertex alone does not. No uniformity over targets is used.

### 9.2 Proof

For height bounds scale the z's by D: the three integers solve `h/(pD)`, so the §4 sorted bound gives `O(log D)` logarithmic heights, and at least one z has height `≥(log D)/3`. Use the model in 2: `K+boundary∼0`, the pole supports of the three u's are exactly the three boundary components, and positive rows are in the open where shares and denominators are mutual inverses. The count on any of the stated models with **reduced inverse-image boundary** is `≤log rad D+O(1)`; outside fixed bad primes pole contact requires a denominator prime. Thus the blowup proof of §4 gives 1 from 2. All models and heights are fixed first.

Restrict to a geometrically integral curve carrying an infinite subsequence and take its smooth projective model. Include in the reduced boundary precisely the union of the poles of the three z's. It has the same count upper bound: away from fixed primes the morphisms to projective lines extend with the prescribed inverse images of infinity. The curve has ample height `≍log D` along this subsequence by any nonconstant coordinate and the original height bounds. By (V) its genus g and number of geometric punctures b satisfy `2g−2+b≤0`. This step replaces Siegel; **S is not fixed**.

There must be exactly two punctures, both rational. At any puncture at least one z has no pole, by the nonzero reciprocal sum. If there is only one puncture, or the two are conjugate, this coordinate is therefore constant. The remaining two have reciprocal sum c constant and positive. Then `(c z_i−1)(c z_j−1)=1`. A nonconstant such function has a zero and a pole, both punctures, and they cannot be conjugate since the function is rational over ℚ. This excludes both alternatives. There must be a pole since the curve is nonconstant.

The curve is now a rational line with coordinate T taking the values 0 and ∞ at the punctures; all three z's are Laurent polynomials in T over ℚ. Make T positive on a subsequence by changing its sign if needed. Let `b₀,b∞` be the largest pole orders at 0 and ∞. Outside finitely many fixed primes, take Laurent coefficients integral, with extreme nonzero coefficients units. Then

    ord_q D = b₀ ord_q T   if ord_q T>0,     −b∞ ord_q T   if ord_q T<0,
            = 0            otherwise.                                             (16)

At each of the fixed primes D is eventually a unit. The T-valuations are bounded there since an extreme Laurent term would otherwise dominate at one of the two ends and force a nonintegral z. Fix these finitely many valuations on a subsequence. Thus `T=γ ∏_{q|D} q^(ord_q T)` for a fixed positive rational γ. By (15) with `d=b₀,b∞`, `T→γ` at every finite prime, even if the product takes factors at **both** ends and its number of factors is unbounded. Hence each `z_i(γ)` is integral everywhere finite, thus an ordinary integer. These values are positive: all are finite on the positive T-axis, and the interval of positivity containing any one row cannot end at a first zero since each positive denominator is at least `p/h` there. This proves both the theorem and the simultaneous convergence. ∎

### 9.3 Mixed four-specific version

For a concrete entry not assuming any h=4 or h=8 triple, take `p≡1 (8)`. Put

    P=pU=LC,    L=p^ε L₀,   C=p^(1−ε) C₀,    ε∈{0,1},    U=L₀C₀,

with U aligned, `L₀,C₀` odd squares **each tending to 1 profinitely**. For example take `L₀=Q₁^m,C₀=Q₂^m` with `m→0` profinitely and `Q₁Q₂` as in §9.1 (overlapping prime supports allowed). Take (6) in positive integers, `gcd(A B E,P)=1`, with `χ(AB)=−1` when `ε=0`, `χ(B)=−1` when `ε=1`. Apply §9.1's test to the normalized h=1 row

    (u₁,u₂,u₃)=(EAB/P, EA/L, EB).

**Then `E(4,p)` follows (rel. (V), QR and the five-slice theorem).** Indeed `D` of §9.1 equals U by the coprimality condition (distinct from the label D of (6)). The character calculation of §2.2 is unchanged: in the first case C and P are p times squares, in the second C is square and L is p times a square. All relevant Jacobi denominators are units by (6) and the stated coprimalities: in particular `AD=C+B` and `(A,C)=1` give `(A,B)=1`, `EB=1+LD` gives `(E,L)=1`, and `DJ=EC+1` gives `(J,C)=1`. Thus a four-slot exists. On the subsequence of §9.2 the labels themselves converge at every finite place to positive ordinary integers: recover `A=P u₁/u₃`, `B=C u₁/u₂`, `E=u₃/B`, then `D=(C+B)/A`, `J=(P+A)/B`. The inputs converge to positive rationals, and each limiting rational is integral at every prime by continuity. The slot survives reduction at 2; at `P=p,L=p^ε` it pays by §2.2. This is still a transfer, not production of those signed labels.

### 9.4 Aggregate phase is insufficient (PROVED rel. Dirichlet)

Even one moving prime, a p-free and q-free first denominator after clearing, and `D→1` profinitely do not replace the **roots** in (15). Use the failures `h=8, (p,k)=(131,5),(241,7)`. Let q range over primes tending profinitely to `−1` (successively modulo `n!`, with `q>p+10`), take odd `a→∞`, `T=q^a`, `P=pT²`, `L=T`, `C=pT`. In (2)–(3) take `A=B=1`, `F=(1+T)/k`, `E=(P+k)/8` (use just the polynomial identities, not the p-unit hypothesis on F). The integer denominators for `8/P` are `E,pT E F,P E F`; `gcd(E,pq)=1`. For the z's, `D=T²` and `x=k/P=(k/p)R²` in (3), a fixed curve. Yet (15) fails at `d=2`, and `F` approaches zero at the signed specialization `T=−1`. This is not a positive integral row. Conversely cheap inheritance by scaling `8/U` up to `8/(pU)` makes all three integer denominators multiples of p. With (15) such a family could **not** enter §9.1's tests: the simultaneous limit would have all three z's divisible by p and give a positive representation of `8/1` by three integer unit fractions. The moving theorem does not simply assume away this case.

## 10. Allowing auxiliary factors even inside k and W

**Theorem (rel. rational (V)).** Keep the two-integer test of §7 with `c>4`, replacing `P=p^j` by `P=pU` for **any aligned U**. Remove `p∤kW` and do not demand any coprimality to U either. Keep positivity, `h|W`, `h|N`, `Δ>0` and both parts of (12) with `H=log P`. Then `E(h,p)` follows. Conversely an ordinary solution still gives the test along any such U by the final construction in §7's statement, since `P→p` profinitely. Here we only need payment, not a classification of all polynomial families.

### 10.1 Forcing a curve

Use the same rational surface and fixed blowups as §7.1. The count is bounded by `log rad P+log rad Δ`, up to fixed primes. We verify explicitly that shared factors do not consume the real contact gain. In the following local calculations write `m=ord_q P`, `a_q=ord_q k`, `b_q=ord_q W` for `q|P`.

* In II the first coordinate height is `log(P/gcd(P,k))+O(1)`; any loss cancels since the total proximity to the triple point `(∞,0)` is at most this same height. The other costs are unchanged. Thus the lower bound before the contact blowup is still `B₀−O(1)`.
* In I the height of v loses `∑ min(2m,b_q) log q` compared to §7.1, and that of u is unchanged. The real cost at `(∞,0)` remains the same. The second blowup over `(0,∞)` has local cost `max(0,m−a_q−b_q) log q`: in coordinates `u,w/u` the orders are `m+a_q,m−a_q−b_q` when the point lifts into that chart of the first blowup, and a nonpositive latter order gives no further proximity. Thus compared with `B₀=H` the net loss per q, in units of log q, is at most

      min(2m,b_q)+max(0,m−a_q−b_q)−m ≤ b_q/2.

  But in the count outside primes of P use `rad(n)²≤|n| sf(n)` just on the P-coprime part of Δ. This saves at least `½∑ b_q log q` since `W|Δ`. The primes of P themselves cost only `o(H)`.

The real power gain is unchanged in either chart, so (V) again forces a fixed proper closed set. Take a curve as in §7.2. With the poles of u,v as boundary its truncated count is `o(H)` since u,v are integral away from P. It has height `≍H` on the sequence by (13) (u in I or v in II), so by (V) there are at most two geometric punctures. There are exactly two rational ones. In I, u blows up and v tends to zero at the real end; v must also have a pole somewhere since it is nonconstant. In II use the reverse. The two poles are unique for their respective functions: v and u cannot have a common pole at the other end, since one of them is an integer on the sequence and the other has **unbounded denominator** (`W=O(P/k), k=O(√P)` in the respective charts I, II). Indeed any pole at a new denominator prime must reduce to the pole of the latter function and cannot reduce to a pole of the integral one: outside fixed bad primes the two maps from the smooth model have their prescribed inverse images of infinity. These primes grow because at p the possible denominator is bounded by `p²`. This distinguishes the ends over ℚ.

### 10.2 Why only whole prime powers must be stripped

Write u,v as Laurent polynomials over ℚ with positive parameter T, using the real end at infinity and passing to a subsequence. In particular `T→+∞` over ℝ. The denominator prime assertion and the unique poles show that the T-valuations at every fixed prime are bounded, by the same root bound as (16). At any other prime outside U they are zero. At new primes in U they are nonnegative (a negative valuation would give a pole of the integral function). We may thus take `T=γ Y` with fixed positive rational γ and positive integers Y supported on U; `log Y≍H` by height comparison. We now use Y as the Laurent parameter, absorbing γ into the coefficients.

The Laurent polynomial `f=v(u²v−4u−4)` is a square in `ℚ[Y,Y⁻¹]`. Indeed its squarefree part off primes of P has log cost `o(H)` by (13) and (12). Apply the §7.2 T-line argument to its nonzero roots of odd multiplicity, if any, now charging the primes of P separately at `o(H)`; powers of Y do not affect those roots. None can remain. The leading exponent is even and leading coefficient a rational square by `f/(uv)²→1−4/c`. In particular `u,v` stay positive on the whole positive Y-axis. Starting from large Y they cannot hit a first zero: while positive, `u²v≥4(1+u)` by f, and there are no poles at finite positive Y.

In II, at zero in Y let u have pole order d and let v have zero order e. There is indeed a zero since at each prime of Y the valuation of v is at least m. At such a large prime, writing `n=ord_q Y`, we have

    d n=m−a_q,     e n=m+b_q.

Hence `e≥d`; but `u²v/(1+u)≥4` down to zero forces `e≤d`. Thus `e=d`, `a_q=b_q=0`, `dn=m`. Likewise in I write d for the zero order of u and e for the pole order of v. Then

    d n=m+a_q,     e n=2m−b_q,

so `e≤2d` while positivity forces `e≥2d`. Again `a_q=b_q=0`, `dn=m`. The orders are read at good primes by the extreme Laurent terms; all primes of Y are good eventually. This is where real positivity controls **moving finite places**, not just the signs at specialization.

Consequently `Y^d` is a unitary divisor of U. For the remaining product `J=U/Y^d` the poles are absent: `J|k` in II and `J²|W` in I. Set

    P′=p Y^d,    II: k′=k/J, W′=J W;         I: k′=J k, W′=W/J².

The coordinates u,v and z in (13) are unchanged; also `h|N′` and `h|W′`, since J is odd. Now k′,W′ are rational polynomials in Y by the end orders just proved. By (15), `Y→1` at every finite prime, so at 1 these polynomials are ordinary integers retaining the divisibilities. They are positive there since u,v are. The discriminant at 1 is a rational square by f and (13); a zero is harmless for the algebraic-integer argument. Thus the monic equations and denominator check in §7 give a positive integral representation at p. ∎

**Limits.** This does not use a conjecture on primes other than the Dirichlet input for the §9.4 control. The (V) hypotheses in §§9–10 are always those of §4 on fixed rational models; neither p-adic integrality at `Y=0` nor the pure-sector list of §6 is used for moving primes. The F1–F4 domains are unchanged, with the single p at the target, not a claim for mixed points over a square or a Type II assertion for composites. The payment in §9.3 is four-specific; neither the availability of fresh primes nor the relaxation in §10 is. A joint supply is not established. Replay for §§9–10 is by the displayed identities only; there are no numerical inputs.

## 11. Matching a full moving conductor

**Theorem (rel. rational (V)).** Keep the three positive rational denominators z for `h/p` in §9, now allowing the following very different regime:

    Q=a+b→∞,    a,b positive coprime integers,    H=log Q,
    log rad(ab)=o(H),     log a ≫ H,     a→0, b→1 profinitely,
    D=lcm of reduced denominators of the z's = Q^m,     m≥1 FIXED.                  (17)

E.g. `Q=1+(n!)^n`. For each row suppose the **nonempty set of indices i with `ord_q z_i<0` is the same at every prime `q|Q`**. There is no prescribed pattern for the magnitudes, beyond the **exact** lcm: in particular an extra fixed prime factor of D is not allowed. Then either of these tests suffices for `E(h,p)`:

1. Infinitely many of the rows lie on a fixed curve as in §9.1.
2. For a fixed admissible centre as in §9.1 the height of its point ideal is at least `H−o(H)` infinitely often. For example, real distance `≤ Q^(−1+o(1))` to a fixed algebraic open-edge point works.

Again along a subsequence the z's converge to the **same positive integer triple** at every finite place. Here `log rad Q=H+o(H)` by (V) on the line for `t=a/b` with boundary `0,−1,∞`: this costs at most `log rad(abQ)+O(1)` and `ht(t)=H+O(1)`. Thus in 2 we can just **match** the natural truncated count; no fixed positive excess is required. This is a fixed finite collection of models argument, not an appeal to (V) with vanishing ε.

### 11.1 Absorb the count over −1

In 2, take X to be the §9.1 surface including the corner blowups and the blowup of the chosen point; B its reduced boundary and E the last exceptional. Thus `K_X+B∼E`. The z's give rational points away from B with heights `O(H)` as in §9.2. We may discard finitely many coincidences with a fixed centre by unbounded height. The boundary count costs at most `log rad Q+O(1)`. Outside fixed primes, whenever a prime meets B it divides Q, so t reduces to `−1` there.

Use `X×ℙ¹_t` with boundary from B and `t=0,∞`. Blow up each component of B over `t=−1`, with reduced inverse image of the boundary, taking successive strict transforms of the centres. Each blowup adds one exceptional to the log canonical class by codimension two and generic boundary multiplicity one. The centres are transverse coordinate strata if we temporarily include the fibre `−1` as an extra divisor for tracking SNC **but not in the count**. The resulting total log canonical height on the lifts is at least

    ht_E(z) + N^(1)(B) − O(1).

Indeed every good prime hitting B is charged at least once by the pulled-back exceptional divisors: the reduction already lies over a centre and is either taken at its first applicable step or hits an earlier centre. The count is at most `N^(1)(B)+o(H)` since the only extra primes divide ab. All lift heights remain `O(H)` by fixed rational formulas. Thus (V) forces containment of `(z,t)` in a fixed proper subset. **Here any fixed positive fraction of H would do**; the matching threshold is used only in §11.2. In both tests we can now work on a locus of dimension ≤2. Take an irreducible locus minimal on an infinite subsequence so that proper closed subsets may be discarded, and pass to smooth projective resolutions resolving all indicated maps and boundaries. It is geometrically integral by density and dominates the t-line.

### 11.2 The missing strict excess from the zero fibre

In dimension two first suppose W, the resolved surface, dominates X via π. This case is only needed in 2. Take as boundary on W the reduced inverse image of B together with the reduced fibres of t at `0,∞`. Let F be the sum of components of the zero fibre **not** contained in the inverse image of B. Then

    K_W + boundary ≥ π* E + F                 up to linear equivalence.            (18)

Indeed π is generically finite, so pullback of a nonzero log volume form is nonzero and logarithmic along the inverse image of B (locally pull back regular differentials and `df/f`). Outside that inverse image it is regular, so adding F is allowed. Equivalently pull back the section of `K_X+B` vanishing along E, using the determinant of log differentials; the remaining boundary components contribute effectively.

The height of F is `≫H` along the sequence. In fact at finite places dividing a, the full zero fibre **with multiplicities** has total proximity `log a+O(1)`. The components contained in the inverse image of B together cost only `O(1)` there: bounded as divisors by a fixed multiple of `π*B`, they contribute nothing at good primes, and at each fixed prime the z's are eventually integral. More explicitly B on X is supported on the poles of the z's and is dominated by the sum of their pole divisors, giving bounded local heights at fixed primes from their integral values. The remaining multiplicities are bounded by a fixed constant of W, proving the assertion. This argument needs no unramifiedness over zero.

Now (18) gives `≥H+Ω(H)` by test 2, versus the count `≤H+o(H)` from Q and ab. Again any fixed ample height is `O(H)` on the dense open by lifting from the original pair. This contradicts (V) on W. The fixed positive fraction furnished by F may depend on the surface; the second use of (V) comes **after** it is fixed.

### 11.3 Image curve and graph curve

If the two-dimensional locus instead maps to a curve in the reciprocal surface, it is birational to `C×ℙ¹_t` with C the smooth projective model of that curve. With the poles of z as boundary on C, perform the blowups of §11.1 over `−1` on this product. They again absorb the pole count, which is supported on Q up to fixed primes. If the punctured C had positive log canonical degree, its height contribution would be `≫H` (the coordinate heights are `O(H)` with at least one `≫H` by D). This is impossible by (V) and density. Thus C has two rational punctures as in §9.2, and the z's are Laurent in a parameter T.

The subsets of coordinates having poles at these two ends are **different**: otherwise one coordinate would have no pole and, with that coordinate constant, the other two have distinct poles by the product identity in §9.2. Thus for all good primes in Q the T-valuations select the same end by the assumed index condition. Fix this end on a subsequence, take it at zero, and let d be the largest pole order there. By (16) and bounded valuations at fixed primes, with γ a fixed positive rational after a further extraction,

    T=γ Q^(m/d).

Here `d|m`, since full radical of Q implies there is a prime occurring just once for all large indices. Thus `T→γ` at every finite place and §9.2 proves the conclusion. This is why the individual prime factors of Q need not satisfy (15).

Finally in dimension one take the smooth model of the curve of pairs. For its boundary use all points above `t=0,∞` and the poles of the z's **except those above `t=−1`**. These other poles add no moving primes: away from fixed primes they could only be met over primes dividing Q, where `t=−1` in reduction; the images of their t-values are disjoint from `−1` after good reduction. The count is `o(H)`. By (V) this is a genus zero curve with just two punctures, the unique points over `0,∞` respectively, both rational. We have `t=c S^d` with rational `c>0`, integer `d>0` and rational parameter S positive on a subsequence. There is no pole of any z at zero: S tends to zero at every fixed prime by (17), and the z's are eventually integral there. Consequently all `z_i(0)` are ordinary integers. There are also no poles on the positive S-axis, since any finite nonzero pole is over `t=−1`. Thus positivity extends down to zero by the reciprocal-sum bound as in §9.2. ∎

**Four-specific entry and limit (PROVED by substitution; Assessment).** In §9.3 we may now take `U=Q^(2s)`, `L₀=Q^(2r)`, `C₀=Q^(2s−2r)` for fixed `s≥1, 0≤r≤s` and Q as in (17), instead of aligned U. Indeed the q-valuations of z divided by `ord_q Q` are `−2s,−2r,0` by coprimality; the finite-place limit recovers all five labels just as there. This includes the negative character test but does not produce a negative row. In particular supplying arbitrary rows with no contact, or contact of height only a small fraction of H, would not suffice by this argument. The same F1–F4 restrictions apply; at the two F2 failures test 2 is excluded for h=8 even at matching height. No numerical inputs in §11.

## 12. Two independent low-radical axes cannot carry the family

In (17) take `a=t,b=1`, and impose

    (ord_p t) log p ∼ H.                                                       (19)

For instance `t=p^((n!)²) (n!)^(n!)` works. In §12.3 we also put a phase on `ord_p t`. We can now address **arbitrarily small fixed power rates** given a small-radical multiplier. We isolate the two-axis argument as it does not depend on the choice of chart or on the particular contact that has cut the dimension.

### 12.1 Surface obstruction (PROVED rel. (V))

Use positive rational triples z for `h/p` as in §9, now with `D|Q^m` sufficient, `Q=1+t`, m fixed. Let w be any nonzero rational, a p-unit, with

    ht(w) ≍ H,       log rad(num(w) den(w))=o(H).

Suppose w is given by a **fixed rational function of t and z** defined on the rows (more generally a fixed polynomial equation in w over t,z, nonzero on specialization at every row). Then **no fixed algebraic locus of dimension ≤2 contains infinitely many `(t,w,z)`**. In particular these rows cannot have *any* of §11's fixed noncorner contacts with height `≫H`, by the reduction in §11.1. In using that reduction with divisibility rather than exact lcm, constant z and algebraic w over t alone would already give dimension ≤1. We do not use §11.2 or the uniform pole pattern here.

**Proof.** Suppose otherwise. Invert w if needed so `log |num(w)|≫H` on a subsequence. Work on a minimal irreducible locus on that subsequence. A fixed monomial `t^r w^s` has height `≫H` for any integer pair other than `(0,0)`, by (19) at p if `r≠0`, by assumption otherwise. In particular the locus dominates the two-axis plane: on a curve of pairs take as punctures the zeros and poles of the axes. Their count is `o(H)`, so by (V) the curve has genus zero and just two punctures, forcing a monomial relation. Thus our locus has dimension two.

Use a smooth projective resolution W over ℚ with a morphism to `(ℙ¹)²` by t,w and SNC reduced inverse axis boundary B (zeros and poles of t,w). Its ample height on the lifted sequence is `O(H)` by the sorted bound and rational formulas, and `N^(1)(B)=o(H)`. We use any fixed further log resolutions as needed. Two observations:

* **No nonconstant rational function on W over ℚ can have height `o(H)`**, even after passage to a subsequence. Otherwise use it as base, resolving and taking Stein factorization. Over the function field K of that base, the geometric generic curve has log canonical degree ≤0 with the axis boundary. This is the relative argument of `notes/z108/GEOM.md` §4: if the degree were positive, subtract an ample divisor from a sufficiently large multiple of `K_W+B` and get a section on the generic fibre by Riemann–Roch. Extend after adding a pullback from the base to clear vertical poles. The base height is `o(H)` even after Stein factorization. The resulting lower bound contradicts (V) on the dense sequence. Since at least one axis is nonconstant on the generic fibre, both axes are constants times monomials on a twice-punctured line there. Thus a nontrivial monomial is in K (geometric integrality), of height `o(H)` on specialization, impossible.
* Consequently `h⁰(n(K_W+B))=1` for every positive integer n, also geometrically. The logarithmic volume form `Ω=dlog t ∧ dlog w` is nonzero and supplies a section. Two independent sections over ℚ would give a nonconstant ratio of height `o(H)`, since (V) with arbitrarily small fixed ε gives this upper bound for the line bundle height, and the rational map is given by the two sections. Dimension is unchanged by extension of scalars. The same holds if we add more components to B over ℚ with SNC and count `o(H)` in total.

We give the required surface detail to avoid any structural assumption on the cover of the axes. Over ℂ, every regular one-form on W is a constant linear combination of `dlog t, dlog w`: wedge with each and use the one-dimensional space of logarithmic top forms. The residues are the orders of the two axes and span rank two (an integer relation would make a nontrivial monomial constant), so this regular form is zero. Hence `H¹(O_W)=0` by Hodge symmetry. Also B is connected: the full pullback of the toric boundary is nef and big, and a disjoint splitting would give two orthogonal nonzero effective classes of nonnegative self-intersection with one positive, contradicting Hodge index. By the restriction sequence for B and Serre duality,

    H¹(K_W+B)=0.

For a smooth geometric irreducible curve C not in B and dominating the t-line, `B·C≥2` from t's zeros and poles. Therefore

    h⁰(K_W+B+C) ≥ 2,                                                          (20)

by adjunction and the residue exact sequence: `ω_C(B|C)` has a section by Riemann–Roch. When needed resolve the conjugate curves first, taking B still just the reduced axis boundary; the argument applies anew on that model.

On the geometric generic fibre over t (take Stein factorization as before), w is a finite map to the line. There is **no ramification away from `0,∞`**: its horizontal closure C would occur in the zero divisor of Ω as log section, by differentiating along the fibre. Hence (20) contradicts `h⁰(2(K_W+B))=1`. Riemann–Hurwitz now gives a rational curve with one point over each of `w=0,∞`, both rational over the Stein base field. In particular there is a unique horizontal divisor over each end.

Nor can any z have a horizontal pole C away from these ends. Indeed `N^(1)(C)=o(H)` for all its conjugates together. Away from fixed primes, reduction to this pole requires a prime of Q, hence reduction to `t=−1`. Its image in the axis plane must be among finitely many fixed geometric points of that fibre (C dominates t and is a curve). The height of the ideal of each closed point there is `o(H)` on `(t,w)`: blow it up on the toric plane, using reduced inverse boundary, and apply (V) as in §4. None is a corner and the pairs are dense even after subsequences. Properness and good reduction of these fixed maps justify this count also when C meets the axis boundary. Thus adding the conjugates contradicts (20) by the second observation.

Finally the unique horizontal divisor over `w=0` is not a pole either. At primes dividing the numerator of w its whole zero fibre has total proximity `log |num(w)|+O(1)`. Vertical components lie over finitely many points of the axis plane on `w=0`. Away from the corners the same point-ideal argument bounds their total contribution by `o(H)` (use a fixed multiple of the pullback ideal order, or the minimum of the two local proximities). At the corner `t=0` it is bounded by a constant times `log gcd(t,|num(w)|)+O(1)=o(H)` by (19) and `ord_p w=0`; at `t=∞` by `O(1)` since t is integral. Thus the horizontal divisor contributes `≫H`. But if it were a pole, at these finite places it could contribute only over `q|Q` up to bounded fixed costs, since the z's are integral otherwise and their pole divisors dominate the component. Over `q|Q` use the point `t=−1,w=0`, again of height `o(H)`. This is a contradiction.

It follows that each z is a **polynomial** on the rational generic fibre with its only possible pole at the point above `w=∞`. This description specializes over an open set of the Stein base, with coefficients and degrees preserved. On a real specialization through a row, all three polynomials stay positive on the whole real parameter line: a first zero is impossible by the reciprocal sum. If any were nonconstant, at infinity the constant terms of the triple (the coordinates which are constant polynomials) would alone have reciprocal sum `h/p`, impossible at the row. Hence all z are constant on the generic fibre. Since w is algebraic over the field generated by t and z by hypothesis, w too would be constant on the geometric generic fibre, a contradiction. ∎

### 12.2 Consequence for multipliers, without assuming failure

In either pure chart take positive integers A,B,k,

    gcd(A,B)=gcd(k,P)=1,      P=p Q^m,     k|A+B,      hAB|N,
    I: N=1+P k,              II: N=P+k,         h=4 or 8.                         (21)

**ABC-type bound (PROVED rel. (V), independent of ES).** Then `log rad k=o(H)` implies `log k=o(H)`. Indeed if not, pass to `log k≫H`. Put `E=N/(hAB)`, `F=(A+B)/k`, `R=A/B`, and use

    I: x=P k,     z/p=(EAB, EFA/P, EFB/P),
    II: x=k/P,    z/p=(EAB/P, EFA, EFB).

These are reciprocal triples as required, `D|Q^m`, and k is rationally recovered from t,z. Its height is `O(H)` by the sorted bound. Use the surface S of §4 with its reduced boundary and **add** the exceptional over `x=0,R=−1`, so the log canonical class is this exceptional. Its height is at least `log k−O(1)` since the orders of x and `R+1` at each prime of k are at least the order in k. The count outside the primes of P costs at most `log rad k+O(1)`: use the same inequalities as §4 (`N` supplies the zeros of `1+x`, `k|A+B` supplies those of `R+1`). On the product with the t-line use the §11.1 blowups over `−1` to absorb all counts from Q; the remaining count is `o(H)`. The argument only charges the exceptional gain at primes of Q, not at the other primes hitting the added component. Hence (V) forces a locus of dimension ≤2 for `(t,x,R)` and therefore for `(t,k,z)`. This contradicts §12.1 with the recovered axis `w=k`. This obstruction is independent of payment and of which fixed prime p is in question.

### 12.3 Any power rate with a low-radical multiplier

**Theorem (rel. (V)).** In (21), assume `ord_p t→0` profinitely as an integer exponent as in the example, and `log rad k=o(H)`. If `R=A/B` approaches a fixed positive real algebraic number ρ at rate `O(Q^(−δ))` for **any fixed `δ>0`**, then eventually `R=ρ`, k is bounded and there is a solution at p. The same conclusion holds for either chart separately. No bound `δ≥1` as in §11 is needed.

By §12.2 k has small logarithmic height. Here are details of the one-axis argument (compare `notes/z109/RETURN.md` §§2–3). Take a minimal locus of `(t,k,R)` on a subsequence, passing to smooth models over the small base k, possibly constant, and using Stein factorization. Use boundary the inverse image of the t-ends and the pullbacks of the **strict transforms only** of `R=0,∞` on the blowup of the `(N,R)` product of lines at `(0,0),(0,∞)`, resolving maps and taking reduced support. The count is `o(H)` since at every prime `|ord R|≤ord N` and N is integral. On the generic fibre t is nonconstant. Suppose R were independent of t there. For a nonzero rational top differential η on the base (1 on a point), take the nonzero form

    ω = dlog t ∧ dlog R ∧ η.

At horizontal divisors it has at most simple poles. An R zero or pole not counted in the boundary must lie over `N=0`, with t finite and nonzero. There

    ω = [N/(t·∂N/∂t)] dlog N ∧ dlog R ∧ η

since base differentials wedge to zero against η. Here `∂N/∂t` is a unit (`t=−1` is not a root). The factor N removes the possible logarithmic pole: writing N and R as units times powers of a common local uniformizer, the wedge of its log differential with itself is zero. This also handles divisors over the two `(N,R)` blowup centres.

Resolve also the pullback of the blowup at `t=∞,R=ρ` in the `(t,R)` product, including all conjugates. The centre lies on just the single `t=∞` boundary component in this chart, so there is an exceptional gain of one. Explicitly at every horizontal prime above the centre use `dlog R=((R−ρ)/R)dlog(R−ρ)` after scalar extension. The prime is in the t-boundary, hence the log divisor of ω dominates the exceptional pullback there, whose order is the minimum of the orders of `1/t` and `R−ρ`. Thus `div ω + boundary` dominates that pullback modulo vertical divisors. All vertical losses, including those from η, can be cleared by adding the pullback of a fixed effective divisor on the base, costing `o(H)` because the base is finite over k of small height. The exceptional height is `≫H` by the real contact, contradicting (V). This proves algebraic dependence over the base.

On the relative curve the same log-degree argument as §12.1 gives just the two t-ends as punctures. Thus `t=c T^d` with T rational on the curve, c on the small base; every other zero or pole of R lies above N=0. Specializing the identity in this polynomial ring is legitimate away from finitely many base points. The mark `N(c T^d)` is irreducible over ℚ on each late specialization: `ord_p c≡ord_p t≡0 mod d`, and each root has p-order `−(1+m ord_p c)/(md)` of reduced denominator `md`, since `1+c T^d` at a root has order `−1/m` in either chart. Here k is a p-unit. Consequently

    R=γ T^b N^e,       ht(γ)=o(H),

with fixed integers b,e after extraction (factor over the base first, use bounded degrees and leading coefficients). As R,N are p-units and `ord_p T≫H`, necessarily `b=0`; real boundedness gives `e=0`. A rational of height `o(H)` at the stated distance from ρ must equal it by the elementary algebraic height lower bound. Thus A,B are fixed, k divides their sum, and `P→p` profinitely pays (21) at p after fixing k on a subsequence. The argument on every contrary subsequence proves eventual equality. ∎

**Scope.** These transfers still do not supply joint contact. The two-axis contradiction in §12.2 applies even to positive instances of ES, so an attempted direct supply via a large powerful multiplier in this regime is ruled out, not supported. The same restrictions as §11 apply to F1–F4; neither a restricted class nor the `h=8` analogue is asserted to supply a row. The arguments in §12 involve no finite computation.

## 13. Arbitrary-rate pure test without a multiplier bound

**Theorem (PROVED rel. (V) and the logarithmic addition theorem for relative curves as specified below).** Fix a prime `p≡1 (4)`, `h=4,8`. Take positive integers t tending to infinity and to zero profinitely, with

    Q=1+t,   H=log Q,   log rad t=o(H),   (ord_p t) log p ≫ H,
    ord_p t → 0,     ord₂ t → 1        profinitely as exponents.                   (22)

For example take `t=2 (n!)^(n!) p^((n!)²)`. Use (21) with fixed **even** `m≥2` and in I require also `gcd(F,Q)=1`. Assume just that

    A/B = ρ + O(Q^(−δ)),          ρ>0 fixed real algebraic,    δ>0 fixed.          (23)

Then `E(h,p)` follows. There is **no bound on k or its radical**. Conversely any ordinary solution supplies such a sequence: keep the ordinary A,B,k fixed and use the new N in (21). The fixed labels divide as required by phase, including `gcd(kF,Q)=1` eventually. Use (11) for the ordinary charts. In contrast with §9, the cost of the new primes is `H+o(H)`, even if δ is tiny. In contrast with §12.3, the conclusion needed here is payment, not a classification of all rows in the test.

### 13.1 Cutting to a surface and a log-degree dichotomy

Use the z of §12.2. The exact lcm and common index set in §11 hold: `N` is prime to Q, and in I we imposed the condition on F. Use the share model X in §9, with its strict-edge boundary. In I we have an open-edge contact of height `≫H` at the real place: `x=P k` tends to infinity and the last two shares have ratio determined by R. In II, `k≤A+B≪√(P+k)` by comparability, so `x=k/P≪P^(−1/2)`. Blow up the corresponding vertex of X with reduced inverse boundary; R is the direction coordinate, again giving real power contact at a noncorner. In each case blow up the contact point as well (all conjugates) to form X′. The log form on X

    Ω_X = dlog x ∧ dlog R

has divisor minus the boundary (substitute the shares to get up to sign `h ds₂∧ds₃/(s₁s₂s₃)` with `s_i=p/z_i`). Thus on X′ its log divisor is precisely the last exceptional, with real proximity `≫H`.

By §11.1 the pairs `(z,t)` lie on a locus of dimension ≤2. The cases of a curve or a two-dimensional locus with curve image in X are finished by §11.3. We can therefore assume a surface W dominating X with a dense sequence as before. Take the smooth projective resolution mapping to X′ and the t-line. The smooth projective Stein base over t is a rational line with coordinate T such that

    t=c T^d,    c∈ℚ*,    d>0,

by (V) on the base punctured over `0,∞`: those primes cost `o(H)`. Designate the ends in this order. The polynomial `1+c T^d` is irreducible over ℚ because `ord₂ c≡1 mod d` by (22), so the 2-adic order of a root has reduced denominator d.

Use on W a reduced SNC boundary B consisting of the fibres of t at `0,∞` and the poles of z **except vertical components over `t=−1`**. Resolve further so that the horizontal pole curves are pairwise disjoint over `−1` (separate their branches and do not include the new verticals there). Then

    h_{K_W+B} ≤ o(H).                                                         (24)

Indeed the count off primes of Q is `o(H)` by integrality and (22). At primes of Q a reduction meeting B must lie in the finite intersection of a horizontal pole curve with the fibre `−1`, up to fixed primes. Each such point lies on only one boundary component. Blow up these fixed closed points with reduced total boundary. The log canonical gain absorbs that portion of the count as in §11.1, yielding (24) by (V) and arbitrary fixed ε. This applies on any of the stated models with those separation properties. We may discard all proper closed exceptions by the minimal-locus choice.

Here is the classical log addition input used in this section: for a dominant morphism of smooth complex quasi-projective varieties with connected general fibre of dimension one, log Kodaira dimension of the source is at least the sum for base and general fibre (Y. Kawamata, *Addition formula of logarithmic Kodaira dimensions for morphisms of relative dimension one*, in *Proceedings of the International Symposium on Algebraic Geometry*, Kyoto Univ., Kyoto, 1977, Kinokuniya, Tokyo, 1978, 207–217). Apply to `W∖B → ℙ¹_T∖{0,∞}`. The base has log Kodaira dimension zero. If the geometric generic fibre with its z-poles removed has **positive log canonical degree**, some `n(K_W+B)` has two independent sections. We use only this implication. It descends by base change of section spaces, so (24) gives a nonconstant rational function f over ℚ of height `o(H)` on the sequence as in §12.1. We handle this case in §13.3. First we exclude the alternative.

### 13.2 Logarithmic derivative on the generic cylinder

If the generic log degree is nonpositive, §9.2's two-pole argument works over `ℚ(T)`: z generates a nonconstant curve over this field, and the poles are exactly two rational points. Indeed a constant coordinate leaves a nonzero constant reciprocal sum for the other two by positivity on specialization. Use parameter y on that fibre with ends `0,∞`. On W the form

    Ω₀ = dlog T ∧ dlog y

has effective log divisor `J₀=div Ω₀+B`. Horizontally this is immediate. Vertically away from `0,∞`, `dT=(T−T₀)dlog(T−T₀)` removes any log pole of the wedge over `T=T₀`, even on components omitted at `t=−1`. At the ends the fibres are included. Thus `h_{J₀}=o(H)` by (24).

The ratio `π*Ω_X/Ω₀`, where π denotes the map to X′, has no horizontal poles: `Ω₀` has log order exactly zero horizontally and the horizontal boundary contains the poles of z, hence the horizontal inverse boundary of X′. The ratio is therefore a **nonzero rational function J(T)**. In fact

    J(T) = ± T U′(T)/U(T),      U∈ℚ(T)*.                                      (25)

To see this take residue at `y=0`. Write the first terms of x and R as `x₀(T)y^a` and `R₀(T)y^b`. Expanding the wedge gives the formula with `U=x₀^b/R₀^a`. This uses equality of differentials in the function field, not differentiation of a row.

There can be no pole of J away from `t=−1`. Otherwise above that point the effective log divisor of `π*Ω_X` there would force `J₀` to contain the entire fibre with multiplicities. This is impossible by its small height since `ht(T)≍H`. Include conjugates for a nonrational point. The effectiveness here follows by log pullback, since away from `−1` all inverse boundary components are included. Moreover `J(0)=0`: at primes of t the zero fibre of T has total proximity `≫H`, and its components inside the inverse X′ boundary contribute only bounded costs, as in §11.2. Some remaining component has coefficient zero in `J₀` since its total height is small (pass to a component with proximity `≫H` along a subsequence). Along that component `Ω₀` has a pole and `π*Ω_X` is regular, forcing the zero.

By (25), every finite nonzero zero or pole of U is a pole of J. Irreducibility of `1+c T^d` now gives `U=const·T^a (1+cT^d)^b` with integer exponents. Vanishing at zero makes `a=0`; `b≠0` as J is nonzero. Thus J is a **unit at infinity**. This contradicts the real contact: near the fibre at infinity the log divisor of `π*Ω_X` dominates the pullback of the last exceptional of X′, so its real proximity is `≫H`. Yet it equals `J₀+div J(T)` and hence has real proximity `o(H)` there. For this comparison divisors supported over other fixed finite T-values cost `O(1)` at the real place as `|T|→∞`. This proves the exclusion.

### 13.3 A small function forces polynomial lifts

Suppose f as in §13.1 exists. Resolve the map to its line and take Stein factorization. On this new base all heights are `o(H)`. The function t is nonconstant on the generic fibre by its height. Apply §12.1's relative log-degree argument with **just the t-ends** as boundary. Thus on the new rational generic fibre

    t = γ S^e,      e≥1,     γ on the small base.

Here S is rational on the rows, `ht(γ)=o(H)`. After specialization rescale S by a rational power of p (integer exponent) so `ord_p γ=0`, using `e|ord_p t` eventually by (22). This rescaling has logarithmic height `o(H)`. The actual S has `ord_p S≫H`, denominator of log size `o(H)` since t is integral, and `log |S|≍H` at the real place.

We detail the passage to polynomials since the labels are not assumed to be functions on W. On specializing, R and k are rational functions of S of bounded degrees with coefficient heights `o(H)`. Write R in lowest polynomial terms. After clearing coefficients and the small denominator of S, the gcd at the actual argument has logarithm `o(H)` by the polynomial Bézout identity with resultant of small height (and at most bounded powers of that denominator). Divide both by this signed gcd to realize the **actual** coprime A,B as values of rational polynomials of bounded degree with coefficients of height `o(H)`. Now k, E and F too are polynomials: for each rational function divide out its polynomial part. All coefficients still have small heights. A proper fraction is exponentially small at S while a nonzero difference between an integer and the polynomial part has log size bounded below by `−o(H)`, even with the small denominator of S. Thus the remainder vanishes at S, hence identically by the root bound. Likewise (21)'s identities hold polynomially; a nonzero bounded-degree polynomial of these heights cannot vanish at the actual S. Sign S positive by orientation if necessary. A,B are of equal degree by (23), since a disparity costs an exponential factor.

Work in this specialized polynomial ring with `P=p(1+γ S^e)^m`, `n=me`. All five constant coefficients are p-units by the actual p-units and `ord_p S≫H`. Indeed `p∤EABk` follows from (21); `p∤A+B` follows from the sign (5), still valid for `P=p Q^m` because m is even, Q is odd and `gcd(AB,P)=1`. Thus `p∤F` too. Use the multiplicative p-adic Gauss norm of §3.2 at radius one. In particular `‖P‖=1/p`.

**II.** As in §3.2, `‖E‖‖A‖‖B‖=‖k‖`, `‖F‖‖k‖≤max(‖A‖,‖B‖)` force `‖E‖=‖F‖=min(‖A‖,‖B‖)=1`. Then `A(hEFB−1)=P F+B` and its mate force both norms 1 (the parenthesized constants are units). Reduction of `(hEFA−1)(hEFB−1)=1+hE F² P` makes both factors constant, hence A,B,E,F and k constant in reduction. If A,B both have positive degree b, `deg k≤b` in `hEAB=P+k`, so `deg P≥2b` and the leading coefficient on the right has order one. That on the left has order at least two, impossible.

**I.** Now `‖E‖‖A‖‖B‖≤max(1,‖k‖/p)` with the same bound on `‖F‖‖k‖`, so all norms are 1. Modulo p the product `hEAB≡1` makes these three constant, hence F,k too by the sum. Suppose again b is positive. Write `κ=deg k≤b`. Then `deg E=n+κ−2b≥0`, so `b≤n`. If `b<n`, A,B,E,k all have degree `<n` and all their nonconstant coefficients are divisible by p. Use instead radius `p^(1/n)`: after scaling the argument by an element of this absolute value their reductions are still constant. But P now reduces to a nonzero monomial of degree n. This contradicts `hEAB=1+P k`.

For `b=n`, necessarily `κ=n`, E and F constant. The identity

    (hEF A−P)(hEF B−P) = P² + hE F²

is impossible. Indeed (5) as just extended gives `(AB/p)=−1` on the actual row. Thus `−hE` is a nonsquare unit at p by `hEAB≡1 mod p` and `p≡1 (4)`. A root of the right side generates a p-adic extension containing the unramified quadratic field, and has order `−1/n` since `P=p(1+γ S^e)^m`. Its degree is at least `2n` by residue degree and ramification. The two left factors have degrees at most n, a contradiction.

In either chart R now has logarithmic height `o(H)` so (23) forces `R=ρ` by algebraic spacing. Fixing A,B and then a divisor k of their sum, the phase `P→p` pays the ordinary row. This finishes the proof. ∎

**Scope and replay.** No new computations. Log addition here is used as the named classical relative-dimension-one theorem, not an assumption of uniformity in moving models. This takes away the multiplier ceiling in the matched pure charts but still requires a genuine power contact. The reciprocal implication from the ordinary row is not a supply argument. The same F1–F4 restrictions apply; in particular this is a necessary absence of contacts at the F2 failures in its domain, not an existence assertion for h=8.

## 14. Mixed power contact for the full-radical shift

**Theorem (PROVED rel. the inputs of §13).** Let p be an odd prime ≥5. Use (22) and set, for fixed positive integers r,s and `ε=0,1`,

    L=p^ε Q^r,      C=p^(1−ε) Q^s,      P=LC.

Take `h=4,8` or `h=1`. Use positive integers with

    gcd(A,B)=gcd(ABEFk,P)=1,      hEAB=P+k,       Fk=A+LB,
    D=(hEFB−1)/L   integral and prime to p,      J=hEFA−L.                                      (26)

If `R=A/(L B)` approaches any fixed positive real algebraic ρ at rate `O(Q^(−δ))`, δ fixed positive, then `E(h,p)` follows. There is also the following **payment for four**: take `h=1,F=1` and require `4` to divide some slot among `A,B,D,E,J`, with `p≡1 (8)`. Then `E(4,p)` follows. For even r,s the slot condition is exactly the negative sign of §9.3. In that signed case `p∤D` is automatic: when `ε=0` use `AD=C+B`; when `ε=1` a p-divisible D would give `B≡−1 mod p` since `Q≡1 mod p`, contradicting the sign. We do not need a sign equivalence when either exponent is odd. This mixed test has no ceiling on k, no low-radical condition on k, and **both depths grow**.

### 14.1 Reduction and leading orders

Here D denotes a label, not a denominator lcm. We have

    AD=C F+B,    BJ=P F+A,    DJ=1+hE F² C,    kD=C+hE B².                        (27)

Thus D,J are positive. Take `z/p=(EAB/P,EFA/L,EFB)` as in (3). The denominator lcm is `Q^(r+s)` with common pole set `{1,2}`. Moreover `A≍LB`, `k≤A+LB≪LB` and `hEAB=P+k` imply `B≪√C` and `k/P≪1/√C`. We have the requisite power contact after one corner blowup, as in II of §13.1. In cases settled by §11.3 we get simultaneous finite-place convergence and hence payment, also for the five slots by the recovery in §9.3 when `F=1` (no squares needed for that recovery). The entire dominant-surface argument in §§13.1–2 depends on no other chart data. Thus it remains only to treat §13.3's small function case.

Use the polynomial reduction of §13.3 with `Q=1+γ S^e`, `ord_p γ=0`, `S` of p-order `≫H` and of real absolute value exponential in H. Use `LR` to get A,B in lowest terms, `P x` for k. D as a rational function also becomes polynomial by integrality. The identities hold identically. All coefficients have logarithmic height `o(H)`; those of A,B,E,F,k at zero are p-units by (26). By the same orientation and positivity as before take S positive. The labels A,B,E,F,k stay positive on the positive real line and at zero by (26) at a putative first zero, and similarly D,J by (27). The leading ratio for R is **exactly ρ**, by comparing the leading terms (lower powers cost exponentially little) and algebraic spacing. In particular ρ is rational.

Write `b=deg B`. Hence `deg A=re+b`, `deg k≤re+b`. The identity `hEAB=P+k` gives

    deg E+2b=se,      deg k < (r+s)e.

Indeed if `deg A≥(r+s)e` then `b≥se>0`, so the left side would have degree exceeding either term on the right. The radius-one Gauss norms are all 1 for A,B,E,F,k: as in §3.2 one gets `‖E‖=‖F‖=min(‖A‖,‖B‖)=1`, and `BJ=P F+A` gives `‖B‖≤‖A‖` since `J(0)` is a unit. Thus `‖B‖=1`. Finally `AD=C F+B` gives `‖A‖=‖D‖=1` since `D(0)` too is a p-unit by hypothesis and `ord_p S≫H`.

### 14.2 The prime-to-L orientation

Use `ε=0`. Both D and J are p-integral coefficientwise by (27) and (26) with the norm bounds. They reduce to constants since `DJ≡1`. Also `B≡A D` coefficientwise. The larger degree of A means its leading coefficient vanishes modulo p. But the sum of the p-orders of the leading coefficients of E,A,B is exactly 1 by `hEAB=P+k`, so those of E,B are units. Now `Fk=A+LB` has unit leading coefficient, as does F. In `AD=C F+B` we have `se>b`, so comparison gives unit leading coefficient of D. Its constant reduction implies D is **constant in S**, thus a positive integer of height `o(H)` (not yet bounded).

We have

    hEFB=1+D Q^r,      R=(p Q^(s−r) F/B + Q^(−r))/D.

Normalize to the variable `Y=γ^(1/e) S`, positive on the row, so `Y^e=t, Q=1+Y^e`. In Y the rational function `B/F` has leading coefficient `p/(Dρ)`, exponent `(s−r)e`, and all zeros and poles among the roots of `1+D(1+Y^e)^r`. At every prime q dividing D all these roots have order `−ord_q D/(re)`, strictly negative; the argument Y is integral there. On the other hand the actual B,F are q-units. Thus the leading coefficient and the signed number of roots give

    0=ord_q(p/ρ)−(s/r)ord_q D.                                                  (28)

As `s>0`, D is bounded. This is a finite-prime constraint on the **leading ratio**, not a claim that a bounded-degree polynomial with very small moving coefficients specializes integrally for free.

Fix D on a subsequence. There are now only finitely many possible functions `B/F` in Y, since the roots, multiplicities and leading coefficient are from fixed finite sets. At zero its value is a positive rational `b₀/f₀` in lowest terms (use the original S-polynomials), fixed on a subsequence. The actual ratio converges to it at every finite prime: `Y^e=t→0` there and the chosen algebraic coefficients are fixed. One may extend any fixed embedding of the coefficient field at a prime to each successive argument. Since `(B,F)=1` and `hBF|1+D Q^r`, valuation by valuation we have `h b₀ f₀|1+D`. Also `D|p f₀+b₀` by `AD=C F+B` and the fact B,F are D-units. Take

    A₀=(p f₀+b₀)/D,       E₀=(1+D)/(h b₀ f₀),      k₀=(A₀+b₀)/f₀.

The last is integral since D is prime to `f₀` and `D(A₀+b₀)=p f₀+(D+1)b₀`. These positive integers give the identities at `P=p,L=1`. If `h=F=1` in the input, `f₀=1` and all five slots themselves converge at every finite place by (26)–(27), so the four-slot passes to the limit.

### 14.3 The p-divisible L orientation

For `ε=1` we have `hEFB≡1` by `EB hF=1+LD` and the norms just proved. Thus E,F,B reduce to constants. At least one of E,B has positive degree, and both cannot since the leading p-orders of E,A,B sum to one. Hence A has unit leading coefficient. In `Fk=A+LB` the leading term is a unit too, so F is constant. There are two possibilities.

* **E constant.** Write `U=hE F²`, a positive integer. Then `DJ=1+U Q^s` and

      R=(J+L)/(L(1+LD)).

  Thus `J/D` in Y has leading coefficient `p²ρ` and exponent `2re`: here `deg J=deg A= re+b>re` and L has positive degree. At each prime of U the actual D,J are units. Computing orders of the roots of `1+U(1+Y^e)^s` as in (28) gives `0=ord_q(p²ρ)−(2r/s)ord_q U`, so U and hence E,F are bounded. Fix them. The product and leading ratio of J,D now fix their leading coefficients up to finitely many choices, and the root set is fixed. Their values at zero are positive rationals, and are ordinary integers by simultaneous convergence as in §14.2. The same holds for A,B by `A=(J+L)/(hEF)`, `B=(1+LD)/(hEF)`.
* **B constant.** Then `AD=F Q^s+B`, and A in Y has leading coefficient `pρ B` and degree re. At any prime of B the argument Y is integral and Q a unit, F is a unit, and so is `F Q^s+B`. Every root in Y is integral there, so all monic root factors at the argument are units. As the actual A is also a unit there, `ord_q(pρ B)=0`. Hence B is bounded. At any prime of F the roots have order `−ord_q F/(se)`. As `(A,F)=1`, we have `0=ord_q(pρ B)−(r/s)ord_q F`, bounding F too. Thus A and D have only finitely many possible polynomials in Y. Convergence to positive integral values at zero follows as before, and extends to E,J by (26)–(27).

In both cases k also converges by (26); the identities give positive ordinary denominators by (3), and any four-slot survives at the prime 2. ∎

**Controls and gap.** The F1–F4 domains are as in §9; no square or composite specialization, no assertion confined to a restricted line, and h=8 would require the same contact hypothesis at a failure, impossible by this result. This proves payment for negative mixed rows with power contact, not their existence with (22). Replay is by the displayed identities only.

## 15. Supplying the signed contact — but at a radical cost

**Near-supply theorem (PROVED rel. Dirichlet, CRT, Hensel).** Fix any positive r, set `s=2r+1`, `ε=0`, and write `η=1−1/(2s)`. There are rows of (26), `F=1`, at **every** fixed `p≡1 (8)` prime with `h=1`, such that all five slots tend to infinity,

    (A,B,D,E,J) ≡ (7,4,3,1,6) mod 8,          (AB/p)=−1,
    R−p ∼ p b/D² = Q^(−η+o(1)),               H=log Q.                            (29)

Here b is a positive construction parameter. These give exactly the B slot for four and none for eight. Both exponent phases and the profinite limit of t in (22) hold, with `ord_p(t) log p∼H/(2s)`. **The one condition not met is `log rad t=o(H)`.** Indeed we show below, rel. (V),

    log rad t ∼ η H,       log rad Q ∼ H.                                        (30)

**Control.** At both failures `(h,p)=(8,131),(8,241)` there are actual h=8 rows of (26) with the same parameters, phases, costs and rate, now `R−hp∼hp b/D²`. Thus in either problem any prescribed `0<δ<1` in the Q-scale can be reached by choosing r **fixed first**. This is rate `δ/(r+s)` in P, not a rate uniform in growing r. **METHOD-CX (PROVED rel. Dirichlet, CRT, Hensel and §5's F2 check, no (V)):** the h=8 examples refute dropping the radical condition in the general §14 transfer, not the four-only slot statement in isolation. Here r and s need not both be even: the sign and slot in (29) are checked directly.

### 15.1 The parameters

Choose growing primes E and u and a still larger positive integer b as below. Use

    D=(hp b^s+E^(s−1))/u,     Q=(D²+b)/E,      t=Q−1,
    B=(1+D Q^r)/(hE),         A=(p Q^s+B)/D,   k=A+Q^r B,     J=hEA−Q^r.          (31)

We impose `E∤D`, `p∤D`. Then the divisibility underlying A comes from the **same** D that controls the leading term: `D|hp E Q^s+1` by reducing `E Q≡b mod D` and using `D|hp b^s+E^(s−1)`. With integral B and `(D,hE)=1` this gives integral A. The identities of (26) follow by multiplication. Moreover

    R = hp (1+b/D²)/(1+1/(D Q^r)) + 1/(D Q^r).                                 (32)

This cancellation is why E can vary while the target remains fixed.

### 15.2 Arranging all fixed phases

Use an outer index i tending to infinity. Take `j=1+i!`, and as an odd modulus M take the part of `i!` prime to `2p`, with i sufficiently large that every odd prime of s other than p is included. Take E a prime beyond `p+s+i`, `E≡1 mod i!`. Specify the following residues for u and b, using `u D=hp b^s+E^(s−1)`:

* Modulo M take `b=0, D=−1`, so `u≡−1`, `Q≡1`.
* Modulo `2^(j+1)` take D equal to 3 in the signed case, `−1` for h=8; take `b=E(1+2^j)−D²`. This sets u to an odd residue and gives `ord₂ t=j`.
* Modulo `E²` take `D=−1, b=E−1`. This gives u a unit residue, Q integral with `Q≡1 mod E`, and `E|1+D Q^r`.
* Modulo p choose D to be a nonsquare `d₀≠0,±1`, and take `u≡E^(s−1)/d₀`. For both controls such a choice exists too. Here `u≢1 mod p` for i large. Set `b≡E−d₀² mod p`, so `Q≡1 mod p` initially.

The prescribed u is a unit class. Choose a sufficiently large prime u in it by Dirichlet, with `log E=o(log u)`. Then `(s,u−1)=1` since s is odd and the primes of s were treated above. Thus choose b modulo u with `hp b^s≡−E^(s−1)`; this forces integral D. To prescribe `ord_p t=N` lift the b residue at p for the polynomial

    G(b)=(hp b^s+E^(s−1))² + (b−E)u² = E u² t.

Its derivative is `u² mod p`. Lift the root modulo `p^(N+1)` then add `p^N`. Take N a multiple of `i!` so large that `log(u E M)+j=o(N)` along the sequence. Use CRT with all prescribed b residues and choose b between the total modulus and twice it. In particular

    log b∼N log p,      log D∼s log b,       H∼2s log b.

This proves the phases and the rate by (32). All uses of o-notation in the choices can for instance be implemented with a factor i of separation.

For coprimality, `(D,E)=1` and `(D,b)=1` imply `(D,Q)=1`. Also `hE B=1+D Q^r` makes B a Q-unit, and E is one by construction. Modulo p, `hE B≡1+d₀`, `A≡B/d₀`, so A,B,k are p-units. Modulo Q, `A D≡B`, hence A and k too are units. Since `(B,pQ)=1`, `AD=pQ^s+B` gives `(A,B)=1`. Divisibility for B by the required h follows from the dyadic choice in the h=8 case. In the signed case compute the residues directly in (31) since Q and E are `1 mod 8`; the sign follows from `A D≡B mod p`. All five slots grow by the displayed sizes and `BJ=P+A`. This completes the unconditional construction. ∎

### 15.3 Why the shift does not have small radical (PROVED rel. (V))

In addition to G take `G₊=G+E u²`, so `G₊(b)=E u² Q`. Over `ℚ(E,u)` these degree-2s polynomials in b have simple disjoint roots. Indeed over `ℚ(E)[b]` each as a polynomial in u is primitive (the constant `hp b^s+E^(s−1)` squared is coprime to b and to `b−E` respectively) and has nonzero discriminant. Thus there are no repeated factors, also when read in b, and the difference separates the roots.

Use the fixed threefold of parameters `(E,u,b)` with boundary the two root divisors and `b=∞`, resolving to SNC. The sequence escapes each fixed proper subset by successive root bounds since `log E=o(log u)` and `log u=o(log b)`. On the generic b-line the log canonical degree is `4s−1`. Thus the log canonical height is at least `(4s−1) log b−o(H)`: the class of this degree on the line is pulled back from `b=∞` up to a principal divisor, and vertical corrections are bounded by pullbacks from the small base `(E,u)` as in §12.1. The count is at most `log rad(tQ)+o(H)` since E and u are small. By (V) we get `log rad(tQ)≥(4s−1) log b−o(H)`. But `ord_p t=N` alone gives `log rad t≤H−N log p+O(1)`. Together with `log rad Q≤H` this proves both asymptotics in (30). ∎

**Replay (EVIDENCE, Python integers + SymPy prime tests).**

```sh
ulimit -v 600000; timeout 60 uv run --offline --no-project python -B scripts/z116_vojtainv_near.py
```

Eight finite examples, `p=17,3361` at h=1 and both F2 controls, `s=3,9`, `N=24,120`, `j=3,7`, `105|t`. Checks include the exact fractions and lcm, coprimalities, sign and five residues in the signed case, and (32). Observed `−log(R−hp)/log Q` for s=9 between 0.9437 and 0.9448. The replay does not test (30) or any infinitary theorem. No square/composite input or restricted-family payment is asserted; in particular 3361 is a test of the auxiliary construction, not a new restricted witness.

**Remaining gap.** The contact and the relevant mod-four slot are simultaneous here, unlike the controls in §8. What fails is a different condition: (30) puts the radical of the additive shift itself precisely on the scale of the real gain. A method distinguishing four at this cost is missing. In fact §16 shows why just trying to lower the cost at the depths of (31) is misdirected.

## 16. Which signed contacts can survive the radical test?

**Rigidity theorem (PROVED rel. §14, Capelli's binomial criterion).** Use §14 with **all** its hypotheses including (22). For `ε=0`, D is bounded and necessarily `s≤2r` (even for general F). Thus the pattern `s=2r+1` in §15 cannot enter that transfer, **even at a soluble prime**.

Now restrict to the signed case `p≡1 (8), h=F=1` with a four-slot, either orientation. Call a pair of positive integers `(M,T)` an ordinary negative pivot if

    M|p+T,    T|M+1,    (M/p)=−1.                                                (33)

Call it sparse here if M or `M+1` is a perfect power, meaning `a^j` with `a,j≥2`. If p has **no sparse negative pivot**, every sequence in the signed test eventually consists of the following elementary lifts of **ordinary** four-slot pentagons:

* `s=r`: keep the ordinary B,D and calculate A,E from `AD=C+B`, `EB=1+LD`.
* `s=2r`: keep the ordinary D,E and calculate B,A from the same equations.

Here ordinary means (26) at `P=p,L=p^ε`, and the assertion is necessity, not that every arbitrary choice of constants works. It holds for every fixed choice of r,s and target, with no uniform onset. The restriction on pivots holds at 59929 and on a set of soluble primes of positive lower relative density among primes (§16.3). This concerns the **signed test**, not the existence or form of general h=4 solutions.

### 16.1 Retaining the polynomial description in every case

Apply the proof of §14 on any contrary subsequence. We may use the polynomial leading-order argument of §14.1 also in the two cases settled directly by §11.3:

* On a curve of pairs with `t=c S^e`, the argument is just §13.3 with constant small base. In particular `ord_p t→0` profinitely permits the p-unit normalization of c.
* In the product case z is Laurent in `γ Q^j` for fixed γ and a positive integer j by §11.3. Hence k and `LR` are rational functions of Q. Extract polynomial labels in Q by the same Bézout and remainder argument (now fixed coefficients up to finitely many choices). Use `Q=1+Y`, i.e. `e=1`, and the actual `Y=t` tending to zero at p. The same constant-term and leading-coefficient arguments apply.

Thus the alternatives of §§14.2–3 hold on a further subsequence. In particular when `ε=0` D is bounded by (28), and `deg B−deg F=(s−r)e`, while `deg B+deg F≤re` by `hEFB=1+D Q^r`. This gives the first assertion. Throughout the signed case use the normalized variable Y of §14.2, `Q=1+Y^e`. The value at zero is an ordinary positive integral pentagon with its four-slot, by the finite-place argument of §14. The fixed-degree descriptions are on subsequences; we do not need a bound on e.

### 16.2 An obstruction from the norm at zero

Use this observation. Let `G(Z)` be one of `1+M Z^n, Z^n+M` for positive integer M and positive n. If it is irreducible over ℚ and a rational function `V(Y)` with algebraic coefficients has its finite zeros and poles among the roots of `G(1+Y^e)`, with root multiplicities coming from a rational function over ℚ in `S=Y/γ^(1/e)` as in §14.2, then the signed multiplicity of the preimages of each root of G is the same. Indeed in S the projection is `Z=1+γ S^e` with rational γ, so use Galois invariance in S. Suppose V has leading term `λ Y^(a e)`, and `V(0),λ` are nonzero rationals. Taking e-th powers of the products of the roots (use absolute values) gives

    |V(0)/λ| = |G(1)/lead(G)|^(a/n).                                            (34)

In fact the common signed multiplicity is `ae/n`, and a root above θ has e-th power `θ−1`. This argument also allows quotients; it does not assert irreducibility after pulling back by `1+γ S^e`.

In each application below M is a nonsquare modulo p. If G is reducible then **M is a perfect power**: by the binomial criterion, either `−M` or `−1/M` as appropriate is an odd prime power in ℚ (i.e. a power with an odd prime exponent), or the exceptional negative-four-times-a-fourth-power case occurs. The latter would make M a rational square; so would any even-power alternative if possible. For the irreducible case `G=1+M Z^n`, the ratio `(1+M)/M` is not a nontrivial rational power since consecutive positive integers cannot both be powers with the same exponent. Thus (34) forces `n|a`. For `G=Z^n+M` it forces `n|a` unless `M+1` is a perfect power.

Here are the applications; use subscript 0 for the ordinary labels at zero. The signs in (33) follow from §2.2 at that ordinary pentagon, not from an unproved sign rule at odd powers of Q.

* `ε=0`: D is constant. Take `(M,T)=(D,B₀)`; `χ(D)=χ(A₀B₀)=−1` by `A₀D=p+B₀`. Apply (34) to B with `G=1+D Z^r`, `a=s−r` and `λ=p/(Dρ)`. In the absence of a sparse pivot, `r|s−r`. This excludes `−r<s−r<0`, so `0≤s−r≤r`. At zero degree B is constant; at degree re the complementary E is constant.
* `ε=1`, B constant: take `(M,T)=(B,A₀)`, with `χ(B)=−1`. Apply (34) to A with `G=Z^s+B`, `a=r` and `λ=pρ B`. Thus `s|r`; since `AD=Q^s+B`, this gives `s=r` and D constant.
* `ε=1`, E constant: take `(M,T)=(E,J₀)`. Indeed `D₀J₀=1+E`, `EB₀=1+pD₀` give `E|p+J₀` and `χ(E)=χ(B₀)=−1`. Apply (34) to `J/D`, `G=1+E Z^s`, `a=2r` and `λ=p²ρ`. Thus `s|2r`. Since `deg D≥0` and `deg D+deg J=se`, we get `s=2r` and D constant.

These are precisely the two elementary rules. Each ordinary pentagon ranges over a finite set: in (33), `M≤2p+1` since for `M>p+1` we have `p+T<2M`, hence `M=p+T` and `T|p+1`. The identified pivot determines the rest by the identities. The subsequence argument proves eventual necessity. ∎

### 16.3 A positive-density screen and a finite example

**PROVED rel. QR, PNT in fixed progressions, reciprocal prime sums in fixed progressions, Brun–Titchmarsh and the divisor bound.** There is positive lower relative density of primes `p≡1 (8)` with ordinary four-slot pentagons but no sparse negative pivot.

Condition first on `p≡1 (8)` and p being a nonzero square at every odd prime `q≤Y`, for a large fixed Y. This has positive relative density for each Y. By QR any negative pivot then has `M>Y`. Under this conditioning, for fixed M the upper relative density of any one unit class modulo M is at most

    4 · 2^ω(M) / φ(M),

by CRT, since we lose at most a factor two at each odd coordinate of M and four at 2. A nonunit class contributes at most finitely many primes for fixed M. There are at most `τ(M+1)` classes to check. The resulting sum over sparse `M>Y` tends to zero as Y grows, by the divisor bound and `O(√X)` perfect powers up to X. To justify passage from a finite union, truncate first at an arbitrarily large fixed Z. For `Z<M≤√X` use Brun–Titchmarsh without conditioning, giving a tail bounded in relative density by a constant depending on Y times `∑_{sparse M>Z} τ(M+1)/φ(M)` (the classes from `T|M+1` are units). For `√X<M≤2X+1` use `X/M+1` per class, giving `O(X^(3/4+o(1)))` by dyadic summation. Send Z to infinity for each fixed Y.

Independently of these initial square conditions, the event `p≡−1 mod q` for at least one prime `Y<q≤Y²`, `q≡3 mod 4`, has conditional density `1−∏(1−1/(q−1))` over this finite set by CRT. It tends to `1−2^(−1/2)>0`. Such a q gives (33) with `M=q,T=1` by reciprocity, hence a four-slot pentagon by §2.2 (in the first orientation use `D=M,B=T,A=(p+T)/M,E=(M+1)/T`). Subtracting the small upper density above proves the assertion. This argument makes no assertion about absence of ordinary solutions; it deliberately includes them.

**Finite check (CERTIFIED, Python integers; R11 independent Jacobi replay at both inputs).** `ulimit -v 600000; timeout 60 uv run --offline --no-project python -B scripts/z116_vojtainv_slots.py` enumerates (33) up to the proved bound and checks perfect powers of both neighbours. At 59929 there are 20 pairs and none sparse; one is `(59,15)`, giving `A=1016,E=4` in the first orientation. At 3361 there are eight pairs including a sparse `(99,5)`. This is a separate screen, not a correction of any F4 data.

**Implication for supply (Assessment).** It is not enough to repair (31)'s additive radical while retaining its depth pattern, or to hope for a universal supply through non-elementary signed deformations at other fixed depths. At the screened primes the only surviving signed rows start with an ordinary pivot. This argument about sparse pivots does not treat the general h=4 test with unrestricted F or other choices of auxiliary denominator.

## 17. Full chart with unrestricted F: a finite polynomial menu

**Theorem (PROVED rel. §§13–14, Capelli and Northcott).** Take the §14 test with `h=4,8`, `p≡1 (24)`, either orientation, no restriction on F beyond (26). For fixed `p,h,r,s,ε` there is a **finite set of tuples of real algebraic polynomials** in `Z=t^(1/L)` for bounded positive integers L with these properties:

* Each tuple satisfies (26)'s identities with `Q=1+Z^L` and at zero gives positive integral labels of an ordinary solution at p.
* For **any** fixed ρ and power rate as in §14, all sufficiently late rows are in this menu. No uniformity of onset in target, rate or p. In particular there are only finitely many possible limits ρ of such sequences. We do not require all candidate tuples to occur.

In the §13 pure charts (`p≡1 (4)`, m even) the simpler list with A,B,k fixed at ordinary values is already exhaustive. This is a restriction on how the reverse test could be fed. It does not show that one must know the ordinary solution before producing the approximants. In contrast with §16, the full-chart menu need not reduce to the elementary endpoint lifts, even at 59929.

### 17.1 Why a surface cannot be needed

In the pure case take any contrary sequence. The fixed-curve cases admit the polynomial argument of §13.3 by §16.1, exactly as does the small-function case. Thus A,B are constant polynomials on the extracted models, of small height on the rows, and hence fixed by spacing at ρ and coprimality. This fixes k up to finitely many choices and gives the asserted list.

In the mixed case we first show that for fixed target and rate the pairs `(t,z)` actually lie on fixed curves. Suppose we reached a minimal surface as in §13.1. If its image in X is a curve, §11.3 gives the z's Laurent in a fixed multiple of a fixed integer power of Q on an infinite subsequence, contradicting minimality. If dominant, apply §§13.2–14.3. In `ε=0`, D is fixed on a subsequence and `B/F` has only finitely many expressions in `Y=t^(1/e)` by (28). This determines the pair on a curve: use the formula for R in §14.2 and

    kD=C+(1+LD) B/F

from (27). The two `ε=1` cases give finite possibilities for the labels themselves as functions of Y by §14.3. Thus again we contradict minimality. This step only uses the conclusions with e fixed on a subsequence, not yet any independence of target and rate.

On an actual curve, as in §11.3 and §16.1, we have `t=c S^d` with **fixed** `c>0` rational, S positive after orientation. By multiplying S by a rational we can require every prime order of c to be in `[0,d−1]`. Thus c is integral, S is integral on the rows, `ord_p c=0`, and `ord₂ c≡1 mod d`. Extract fixed rational polynomials in S for all labels by §13.3 (bounded gcd choices, now fixed). Their values at zero are ordinary integral labels by convergence at every prime, positive by the same real argument, and still satisfy the coprimalities at p and between A,B by continuity. There are finitely many possible constant tuples for fixed p: sorting bounds all three ordinary denominators, and (3) recovers `k,A/B` for known L, then all labels by coprimality and the equations.

The degree argument of §14 gives the following list of polynomial factorizations. In each line the labels held constant are their ordinary values. The listed factors determine the other labels by the equations.

| case | fixed | factors | binomial in `Q=1+c S^d`, up to scalar |
|---|---|---|---|
| `ε=0` | D | E,F,B | `Q^r+1/D` |
| `ε=1`, E constant | E,F | D,J | `Q^s+1/(hE F²)` |
| `ε=1`, B constant | B,F | A,D | `Q^s+B/F` |

It remains to bound **effective** root extraction. A formal degree d can be increased arbitrarily by precomposition with a power map.

### 17.2 Compressing roots over the cyclotomic field

Fix one of the finitely many binomials `X^n+λ` from the table; `λ>0` rational. A root θ contributes the d roots of

    S^d=(θ−1)/c.                                                               (35)

Suppose some conjugate θ′ of θ gives a quotient `β=(θ−1)/(θ′−1)` not a root of unity. We prove that over a fixed finite normal field K containing all the θ's, extended by **all roots of unity**, the orders of extraction of `(θ−1)/c` are bounded independently of c. Indeed if it is an m-th power there, so is β by Galois conjugation.

Here are the details for β. Put `K∞=K(μ∞)`. Its Galois group over K acts on the roots of unity through an open subgroup of the profinite units (the intersection of K with the cyclotomic field is finite). There is a fixed even N such that the subgroup contains all units congruent to 1 modulo N. Choose σ whose character has component `1+ℓ^(ord_ℓ N)` for `ℓ|N` and 2 elsewhere. Thus for every m its exponent a modulo m satisfies `gcd(a−1,m)|N`. If `α^m=β` in `K∞`, write `σ(α)/α=ζ^b` for a primitive m-th root ζ. For any τ with exponent v and `τ(α)/α=ζ^w`, commutation gives `(a−1)w≡(v−1)b mod m`. Hence `α^(a−1)/ζ^b` belongs to K, and `β^(a−1)` is an m-th power in K. Bézout makes `β^N` an m-th power in K. Northcott bounds m, since these roots have positive logarithmic height `N ht(β)/m`.

Take the largest divisor g of d for which the right side of (35) is a g-th power in `K∞`. The roots of (35) are partitioned over that field into irreducible binomials in `S^(d/g)`: split off g-th roots first and apply Capelli, using all roots of unity (the exceptional fourth-power alternative would already give a square). Thus any factor in the table takes a union of such blocks. The same conclusion with g bounded holds whenever some extension of `ord₂` gives `ord₂(θ−1)≠1`. Use the cyclotomic descent just proved with `(θ−1)/c` itself, not just an order calculation on individual polynomial coefficients. Its N-th power would be an m-th power in K, so for `m|d` we have

    m | N e₂ (ord₂(θ−1)−1),

where `e₂` is the ramification index in K at the chosen place. This nonzero fixed integer bounds g, giving the required blocks over `K∞`.

### 17.3 The exceptions

It remains to treat θ all of whose shifted conjugates have root-of-unity quotients, with `ord₂(θ−1)=1` everywhere above 2. Such θ has degree at most two: its conjugates lie both on the circle about zero of radius `λ^(1/n)` and the circle about 1 of radius `|θ−1|`.

**Nonreal quadratic.** The field is imaginary quadratic and contains both `θ/conj(θ)` and `(θ−1)/conj(θ−1)` as roots of unity. They cannot both equal −1 (the real parts of θ and `θ−1` cannot both vanish). Thus the field is Gaussian or `ℚ(√−3)`. Take the conjugate in the upper half-plane and denote the arguments of θ and `θ−1` by α,β. They are multiples of `π/4` or `π/6`, respectively by field, and `0<α<β<π`. By the sine rule

    Norm(θ−1) = sin² α / sin²(β−α).

Its 2-order must be 2. This excludes the Gaussian values (nonzero sine squares 1 or 1/2), and in the other field requires `α=π/2` and `β−α=π/6` or `π/3`. Thus `θ=√−3` or `−1/√−3`, up to conjugation, and `λ=3^(±n/2)` with `n/2` odd.

The middle table entry has even `hEF²` and is impossible here. The last has `(BF/p)=−1` by (5) at the ordinary `h E F B=1+pD`, `D|F+B`; but 3 is a square at p. The first would require `D=3^(n/2)`. Every odd prime dividing `D+1` is 1 modulo 3 since `n/2` is odd and `−3` is then a square there. Also `D+1≡4 mod 8`. Thus in the ordinary `D+1=hEFB` we must have `h=4` and `B,F≡1 mod 3`, contradicting `D|pF+B` since `p≡1 mod 3`.

**Rational.** Now n is odd and `θ=−a` with a positive rational, `ord₂(1+a)=1`. Thus `a≡1 mod 4` in the dyadic units. This is impossible for the first two entries: `1/D≡3 mod 4` or `1/(hEF²)` is not a unit. In the last entry the other roots are `−aζ` with nontrivial n-th roots of unity ζ. Over `ℚ(ζ)` the prime 2 is unramified and `ord₂(−aζ−1)=0` since reduction preserves odd order. The order of each root of (35) for this other θ has reduced denominator d, so each entire d-block is irreducible there. Because the A label has degree `rd`, its roots among the exceptional rational θ's block of size d must number either zero or d. D receives the complement. This deals even with n equal to one.

Finally let L be the lcm of the bounded divisors g of d from the finitely many blocks, taking 1 for undivided blocks. All the table factors are polynomials in `S^(d/L)` by their root decompositions. After changing to `Z=c^(1/L) S^(d/L)` we have `Q=1+Z^L`. Each factor now divides a fixed polynomial up to scalar and has its fixed nonzero ordinary constant coefficient. This leaves only finitely many polynomials in Z. All other labels are recovered by the identities, with polynomiality preserved (a quotient of polynomials in `S^(d/L)` that is polynomial in S is polynomial in `S^(d/L)`). This proves the claimed finite menu. ∎

### 17.4 A genuinely varying pair (PROVED by substitution)

The unrestricted-F assertion really does allow more than §16's two elementary lifts. At the §16 screen `p=59929` take `h=4`, `ε=0`, `r=s=1`, `D=167`, `E=6`. At zero `B=1,F=7,A=2512,k=359`. For the positive integer argument S use

    Q=1+4(D+1) S⁴/D,      B=1+2S+2S²,      F=7(1−2S+2S²),
    A=(p Q F+B)/D,         k=(p Q+4 E B²)/D.

Indeed `4EFB=(D+1)(1+4S⁴)=1+D Q`; the other identities follow from the formulas. Use `S=(D/2) (i!)^(i!) p^((i!)²)`. Then Q,A,k are integral for large i by the fixed congruences at zero, and (22) holds since `ord₂(4(D+1)/D)=5` and `ord₂ S→−1` profinitely. Coprimality of B,F follows by subtracting the two primitive quadratics (difference `4S`) and `7|S`; the other coprimalities follow from the identities and reduction at zero modulo p. We get `R→7p/D` with error of order `Q^(−1/4)`. Both B and F vary; taking only constant letters or only h=1 signed pentagons would miss it.

**Assessment.** This identifies a rigidity of the shifted approach, not a way to produce a polynomial from an arbitrary prescribed prime. It leaves the adjustable-target problem, other denominator families and the original question of an ordinary solution open. No computation is an input to §17.

## 18. Near-integral lag: any power saving can suffice

Return to the quadratic-denominator approach. The following allows *much larger* squarefree part than §7, for a sharper approach. In particular it applies when testing nearby integer roundings to a split ratio. It will not be enough to round, even to a nearby multiple of h.

**Theorem (PROVED rel. rational (V)).** Use chart II of §7, `P=p^j`, `H=log P`, the same phase on j and positive p-units k,W, `h|W`, `h|N`, `N=P+k`, `Δ=W(k²W−4N)>0`. We may use any fixed prime `p≥5` such that `−p` is not a square modulo `h∈{4,8}`. Fix rational `c>4` with `c(c−4)` a rational square. Put

    A=k²W,    B=A−4N,     G=A−cN.

For **nonzero** lag G with `|G|≤P^(η+o(1))`, `0≤η<1/2`, write `α=limsup log k/H`. Then

    α ≤ a*(η) := (η+√(η²+4η))/2,
    liminf log sf(Δ)/H ≥ 2−4a*(η)−2η.                                         (36)

The second bound is only interesting when positive. For example `η=1/16` permits `log sf(Δ)≤0.7H` as a sufficient test for eventual exactness (the lower bound for nonzero lag is `>0.74`). For **subpower** lag (`η=0`), `log sf(Δ)≤(2−ε)H` for any fixed positive ε forces `G=0` eventually, hence ordinary solubility. This is measured against `Δ≪P²`. It is not a uniform assertion as the target moves. In fact exactness by itself pays: `k²|num(c)` since `(k,N)=1`. On fixing k, `c` is a p-unit by the equation. Phase gives `W₀=c(p+k)/k²` integral with the required divisibilities at p and away from p, and the discriminant at p is square by the split test, as in §7.

### 18.1 Two successive gains at the real point

Take a subsequence realizing α; we may suppose `α>η`. Positivity and the lag give `k≪√P` and `W≍P/k²`, so `α≤1/2`. Use §7.1's rational surface in II with `u=k/P,v=PW,z=A/N`. The starting height **after resolution** is at least `H−log k−O(1)`. Near the last real exceptional use regular coordinates `u,z−c` since `1/(vu²)=1/(z(1+u))`. Only one boundary component passes there. Blow up the centre as before. On its exceptional blow up once more at the direction `u=0,(z−c)/u=0`, again a smooth point of one boundary component. This is the direction of the strict transform of `z=c`, **not** of the old boundary.

Put `L=H−log k`, `M=−log |z−c|`. The two additional log canonical terms give at least

    min(L,M) + min(L,max(0,M−L)) − O(1) = min(2L,M) − O(1)

from their real proximities, hence `≥(1−η−o(1))H`. Use reduced inverse boundary throughout. Even without any squarefree assumption the count is at most `log Δ+O(1)=2L+O(1)`. The strict excess is `≥(α−η−o(1))H`; (V) therefore forces a fixed curve. This is why a lag small relative to **k**, not only to P, matters.

### 18.2 An elementary lacunary square-divisor bound

By §7.2's two-end argument, before using any squarefree information, take `P=p T^n` and k,W polynomials over ℚ with p-unit constant terms, `T=p^((j−1)/n)`. Write `a=deg k=αn`, `g=deg G≤ηn<a`. Now `deg A=n`, and `k²|A` in the polynomial ring. With `∂=T d/dT`,

    (∂−n)A = c(∂−n)k+(∂−n)G = c(a−n) k.

Indeed the expression is divisible by k, of degree a, with the indicated leading ratio. Thus `k=K T^a+l(T)` with `deg l=g` and `l(0)≠0`, by comparing `(∂−n)G=c(a−∂)k`. Write `n=q a+r`, `0≤r<a`, so `q≥2`.

We must have `(q+1)g≥a`. Otherwise reduce `cp T^n+G` modulo k, where `T^a≡−l/K`. If `r>g`, multiply first by `T^(a−r)` to get

    cp(−l/K)^(q+1)+T^(a−r)G ≡ 0 mod k.

This has degree `<a` and nonzero constant term. If `r≤g`, the direct reduction `cp(−l/K)^q T^r+G` has degree `<a` and must vanish identically. Degrees give `qg+r=g`, forcing `g=r=0`. In that case put `X=T^a`. The linear polynomial `K X+l` divides `cp X^q+c(K X+l)+G` twice. At `X₀=−l/K` the derivative gives `l=p q X₀^q`. This is impossible by p-order, since l is a p-unit but `0<1+ord_p q<q` for `p≥5`. This proves the claimed inequality. Consequently `η≥α/(⌊1/α⌋+1)≥α²/(1+α)`, proving the first bound of (36).

### 18.3 Two errors and the dyadic exception

Both errors

    A−cP=G+ck,        B−(c−4)P=G+(c−4)k

are `≤P^(a*(η)+o(1))` in absolute value. For large j the first cannot vanish because A is a p-unit. The second **cannot vanish either**. Otherwise `cP=k(kW−4)`, so `c∈ℤ[1/p]`. Since c is split, `c=2+x+1/x` with x positive rational. At every prime other than p, x must be a unit, so `x=p^i` for an integer i. Consequently all prime orders of c off p are even. The odd k is coprime to `kW−4`, forcing k square. This contradicts `k≡−p mod h`. Dropping that residue obstruction would invalidate this step.

Apply abc (from (V) on the line) to each displayed nonzero error after clearing fixed denominators. Each of A,B has log radical at least `(1−a*(η)−o(1))H`: the common gcd in a primitive sum costs at most the same log amount as is saved by dividing it out of the error, and the P-term has bounded radical. Also `gcd(A,B)|4N`, and since it divides A its logarithm is at most `log |G|+O_c(1)` by clearing denominators. Thus

    log rad(AB) ≥ (2−2a*(η)−η−o(1)) H.

Use `sf(Δ)=sf(AB)` since `AB=k²Δ`, then `rad(AB)²≤AB·sf(AB)` to get (36). ∎

### 18.4 Sharp caution at the square-root scale (PROVED by substitution, cost rel. (V))

The numerical threshold for the **curve step** is not by itself a payment threshold. At `h=8` take

    (p,d,e,l) = (131,8,2,562031), (241,44,2,3499383).

Here `D=de`, `2D l=p³d+2p+e` and `l+p²≡0 mod 8`. With `P=pT²` as in (14) set

    W=4D,     a=l/p−1/D,     k=a T+1/D,     c=4D a²/p.

Then c is split since `(D a)²−pD=((p³d−e)/(2p))²`, with `c>4`. The k's are eventually positive integers: at p use `T→0` p-adically and elsewhere `T→1`, with `k(1)=l/p`. The two p-unit and h-divisibility tests hold, and

    Δ=16D T ((D a²−p)T+a),       G=(8−c)aT+(4−c)/D.

Thus `|z−c|≍P^(−1/2)` (8 is not split), yet `log sf(Δ)=(1/2+o(1))H` by §7.2 on the linear factor, strictly below twice the log contact rate. No actual square is supplied. Both are failures. This leaves no h-blind inference from a strict excess in §7.1 to ordinary payment. The other screens remain as in §7; no computation beyond the displayed arithmetic is needed in §18.

**Gap (Assessment).** The new threshold allows almost the entire squarefree cost when the lag is subpower, but (36) says a fixed saving there is impossible off exact lifts, even at soluble primes. It does not show how to pick a successful rounding for four.

## 19. The other quadratic chart has a real exception

**Combined test (PROVED rel. (V)).** Fix `p≡1 (4)`, h and the pure quadratic data of §7, in either chart. Use a fixed split target `c>4` as there, a **p-unit**, and require `gcd(k,den(c))=1`. Then

    |z−c| ≤ P^(−1+o(1)),       log sf(Δ) ≤ (2−ε) log P                            (37)

for any fixed positive ε suffice: eventually `z=c`, so Δ is square and `E(h,p)` follows. The two local checks are automatic at exactness by `k²W=c N` since `(k,N)=1` and `p∤kWN`. The converse supply from ordinary solutions in §7 still works (with `0<ε<2`). Thus the stronger angular cost buys the relaxation from subpower squarefree part to **any** power saving in either chart. This is a fixed-p sufficiency criterion, not a way of obtaining (37).

**Proof.** II follows from §18. In I, `kW=cP+P^o(1)` in the sense of an absolute error at most `P^o(1)`. The real blowup of §7.1 now gains `≥(1−o(1))H`, since `1/u≤1/P`. Here `log Δ=2H+O(1)` so the count bound there saves at least `εH/2−o(H)` relative to the log canonical height with this gain. Thus on a contrary subsequence use (14) with `P=pT^n`. The polynomial `kW−cP` is a nonzero constant f, a p-unit by the constant terms. Hence `kW=cpT^n+f` is irreducible up to scalar, by root order `−1/n`. Either k or W is constant.

* For constant W,

      Δ=c(c−4)P²+(2c−4)f P+f²−4W.

  Its discriminant as a quadratic in P is `16(f²+c(c−4)W)>0`. The constant term cannot vanish: otherwise f is an integer and `cP=kW−f` integral, forcing c integral by the p-unit condition. No integer `c>4` is split (§8). Therefore `log sf(Δ)∼2H` by §7.2, contradicting (37).
* For constant k,

      Δ=((cP+f)/k) · (k(c−4)P+kf−4).

  Distinct linear factors with nonzero constant terms are excluded just as above. Coincident roots mean `kf=c`, giving exactness. The remaining case `kf=4` would give `cP=kW−4/k`. Its denominator is exactly k since k is odd. Hence `den(c)=k` by the p-unit assumptions. But `k≡−p mod 4`, so `k>1`, contradicting the coprimality test.

This also proves that the following is the **only possible off-exact family** in I under (37) and the p-unit condition, if that last coprimality test is removed. ∎

**Exception (PROVED by substitution).** Write `c=(r+s)²/(rs)` with positive coprime integers `r<s`; this is the split parametrization. The exceptional formulas are

    k=rs,       W=((r+s)² P+4)/(rs)²,       Δ=W P (r−s)².                          (38)

For fixed p and these fixed parameters, with `p∤rs(r+s)`, (38) works exactly when `h|1+p rs` and `h(rs)²|(r+s)²p+4`, by phase. Then the lag `k²W−cN=4−c` is nonzero and `log sf(Δ)∼H` rel. (V) by §7.2. At `p≡1 (8)` this actually separates four and eight: `h=8` would require `rs≡7 mod 8`, hence `r+s≡0 mod 8`, impossible by the second divisibility. At `p=21121, h=4, r=5, s=19` we have `k=95`, `1+p k≡0 mod 4`, `(r+s)²p+4=4·337·95²`. This is a counterexample to **exactness without the gcd**, not a failure of ordinary ES.

**Limit of this four-specific opportunity (PROVED, small finite screen).** The exception itself is not a universal source. At 241, using `h=4`, (38) requires `r≤√(p+1)` from `4r²s²≤p(r+s)²+4`, and `s|p r²+4`. Here is a complete short replay for this negative and the positive example (trial division including primality):

```sh
ulimit -v 600000; timeout 15 uv run --offline --no-project python -B - <<'PY'
from math import gcd, isqrt
for p in (241,21121):
    assert all(p%q for q in range(2,isqrt(p)+1))
    hits = []
    for r in range(1,isqrt(p+1)+1,2):
        x = p*r*r+4
        for d in range(1,isqrt(x)+1):
            if x%d: continue
            for s in {d,x//d}:
                k = r*s
                if s>r and gcd(r,s)==1 and (1+p*k)%4==0 and (p*(r+s)**2+4)%(4*k*k)==0 and k*(r+s)%p:
                    hits.append((r,s))
    print(p, hits)  # 241 []; 21121 [(5, 19)]
PY
```

As elsewhere, no statement here supplies a restricted family or a positive square/composite-base lift. The two F2 controls of §18.4 concern **slower** approach. The main cost in (37) is now the joint inverse-P approximation and power saving, not exact squareness as a premise.

## 20. A gap using only the radical of kW

The cost need not involve the discriminant at all if we can vary the denominator. The key is one new prime, which may be logarithmically negligible.

**Approximation theorem (PROVED rel. rational (V)).** Let P tend to infinity through positive integers with `log rad P=o(H)`, `H=log P`. Suppose there is a prime `q=q(P)→∞` with `q∥P`. Use any positive integers `k,W` with `gcd(kW,P)=1`, and set

    z=k²W/N,      I: N=1+P k,          II: N=P+k.

For **any fixed positive real algebraic c** on every sequence with `z≠c`,

    log⁺(1/|z−c|) ≤ log rad(kW) + o(H).                                         (39)

No primality of a target p, numerator restriction, or splitting condition is used. In particular with z close to c in II,

    |kW−c(P/k+1)| ≥ (kW/rad(kW)) P^(−o(1))    unless z=c.                        (40)

**Ordinary consequence.** Fix `p≡1 (4)` prime, `h=4,8`. Take `P=pU` as above with `U→1` profinitely. Such U exist: at index i first take a prime `q>i` congruent to 1 modulo `i!`, then a larger prime l and set `U=q l^(i!)`. In particular `log q≤log l` and the radical condition follows. Require `h|W`, `h|N`, fixed rational `c>4` split as in §7 and, at some fixed `δ>0`,

    |z−c| ≤ P^(−δ) / rad(kW).

Then `E(h,p)` follows, in the indicated chart. In II even `|kW−c(P/k+1)|≤P^(−δ)` suffices by (40). Indeed exactness follows eventually, so `k²|num(c)` and the §18 specialization applies also in I. Conversely an ordinary solution gives the test along **any** such P by §7, since all fixed divisibilities hold eventually and all fixed label primes outside p eventually avoid U. No production of these two integers for an unknown prime is assumed. The second II criterion is a nearer-than-usual approximation by a multiple of k, not rounding a generic rational with spacing one.

### 20.1 Proof

Suppose (39) fails by a positive multiple of H. Use coordinates

    I: u=P k, v=k²W,         II: u=P/k, v=kW,         z=v/(1+u).

Since `z≍1`, k is `O(P)` in I and `O(√P)` in II. Thus `L=log u≫H`, `log v=L+O(1)`, and both coordinate heights are `O(H)`. On the product of projective lines take all four toric sides. The log canonical class is trivial and the count is at most

    log rad(P k W) ≤ log rad(k W)+o(H) ≤ L+o(H).

Blow up the corner `(∞,∞)` (no correction with reduced inverse boundary). At its open exceptional use coordinates `1/u,z−c`, with c giving a smooth point of one component, taking conjugates together. As in §18.1 blow up there and once more in the direction `z=c`. With `M=−log |z−c|` the real gain is at least `min(2L,M)−O(1)`, exceeding the count by `≫H`. By (V) we reach a fixed curve.

On the smooth projective model of such a curve take the two **integers**

    I: U₁=u, U₂=v,        II: U₁=uv, U₂=v.

In either case `U₁/gcd(U₁,U₂)=P` by the coprimality hypotheses. Include just the poles of these functions and the zeros of `U₁/U₂` as reduced boundary. The count is `o(H)` by integrality and the displayed numerator identity. At least one zero lies away from the poles: otherwise at every good prime hitting this zero set one of the U's would fail integrality. The growing q rules that out. A pole also exists by unbounded height. As heights on the curve are comparable to H, (V) forces a rational line with one pole point and one other point, both rational, as in §9.2.

Use a rational coordinate T with the latter point zero and the pole at infinity. Now `U₁,U₂` are polynomials in T, and the reduced polynomial numerator of `U₁/U₂` is a constant times `T^d` for fixed `d≥1` (a zero at infinity would make no difference). On the rows the denominator of T is bounded, by the root bound for any nonconstant U with integral values. The polynomial Bézout identity for the reduced fraction then yields `P=γ T^d` with γ fixed rational on a subsequence. Indeed after fixing the denominator of T, the remaining gcd divides a fixed integer. Since `ord_q P=1` at a growing prime, **d is one**.

Consequently k and W are rational functions of P by the coordinate formulas, and polynomials by integral values at unbounded integer arguments. In II the bound on k forces k constant. In both charts `kW=αP+b` with fixed rational `α>0`, by `z→c`. Here `b≠0` by coprimality. Thus `log rad(kW)=H+o(H)` by abc on this linear relation and the small radical of P. But if `z≠c`, `|z−c|≍1/P`: in II substitute the constant k; in I `α=c` and `z−c=(k b−c)/(1+P k)`. This contradicts the assumed strict excess. ∎

### 20.2 Two sharpness checks

* **No strict excess (PROVED; radical cost rel. (V)).** At `h=8, (p,k)=(131,5),(241,7)` respectively, take the indicated `P=pU` and `W=8+9(P−p)/(2k²)`. These are eventually integral with both divisibilities and `(kW,P)=1` by phase (a prime dividing W and P divides `16k²−9p`, and W is a p-unit). With split target `9/2`, the lag is a nonzero constant. The contact height and `log rad(kW)` are both `H+o(H)`, even at these failures. Thus (39)'s scale cannot simply be admitted without a margin.
* **No moving simple prime (PROVED by substitution, general approximation statement only).** Take `T=98·7^n`, n tending to infinity through multiples of 80, and in II

      P=2T⁵,     k=10T²−10T+15,      W=9(T+2)/100,     c=9/2.

  We have `T≡98 mod 200`, W is an odd integer and `(P,kW)=1` by checking 2,7. Yet `k²W−c(P+k)=9(5T/4−3)` gives contact height `(4/5+o(1))H` versus `log rad(kW)≤(3/5+o(1))H`. There is no growing prime of order one. This shows why the marker cannot simply be deleted from (39); it is **not** a counterexample for h=4 or 8.

**Gap (Assessment).** The new criterion is again h-blind. It removes any need to estimate the discriminant of conjugate denominators in this regime but does not produce a strict-margin contact for four. F1, F3 and F4 are outside the ordinary consequence as in §9. The proof and both controls only require the displayed formulas.

## 21. A moving target attaining a strict excess

A natural attempt to feed §20 is to let the split ratio itself use the low-radical axes. This does supply a strict excess, **not** a fixed-target solution.

Let `a,b` be coprime positive integers, `a≍b`, `P=ab→∞`, `H=log P`, `log rad P=o(H)`. Assume each of a and b has a prime tending to infinity occurring to exponent one. Use chart II with

    c=(a+b)²/P,     z=k²W/(P+k),      log k=o(H).

**Theorem (PROVED rel. (V), classical inputs of §12).** With positive integer k,W the condition

    |z−c| ≤ P^(−δ) / rad(kW)    for fixed δ>0                                    (41)

forces, eventually,

    k | a+b,             W=((a+b)/k)².                                            (42)

Conversely (42) gives (41) for every fixed `δ<1/2`. It gives `z≠c`. The target c need not be bounded away from 4 in this statement. We give a direct proof with the two markers; §22 removes that restriction.

### 21.1 Actual supply and falsifier (PROVED rel. PNT in fixed progressions)

Take `p≡1 (8)` prime, `h=4`, or take `p=131,h=8`. In both cases there are sequences satisfying (41) with `P=pU`, `U→1` profinitely, `gcd(kW,P)=1`, `h|W`, `h|P+k`, and `a/b→2`. At every large index i:

1. Take a prime `k>max(p,i)` congruent to `−p mod h`. Choose distinct larger primes u,v congruent to 1 modulo `i!` and respectively `1,−p` modulo k.
2. Put `m=i!`. Choose distinct still larger primes l,L congruent to 1 modulo k, with `l/L` so close to `(2v/(pu))^(1/m)` that `a=p u l^m`, `b=v L^m` satisfy `|a/b−2|<1/i`. Use arbitrarily large sizes at each fixed stage, by PNT in fixed progressions.

The primes u,v are the markers. All phases and size conditions hold; `k|a+b`, and (42) gives the coprimality since `(a+b,P)=1`. For four the odd factors a,b of P have `a+b≡2 mod 4` and `4∥W`; at 131 they have `4|a+b`, so `16|W`. Here `z,c→9/2` and Δ is eventually positive. Indeed (42) gives `z=c P/(P+k)` and `rad(kW)=rad(a+b)≤a+b`, proving the converse estimate. But 131 fails at eight. At `241,h=8` no such strict excess can occur by the theorem: `a b≡1 mod 4` and odd k imply `4∥W`. This is a genuine distinction between four and eight on the hard `1 mod 8` class, not an ordinary solution: the moving target has reduced denominator P itself. It cannot replace the fixed target in (39).

### 21.2 The square-gap lemma

**Claim (rel. (V)).** For positive integers y distinct from `(a+b)²`,

    log rad y + log |y−(a+b)²| ≥ H−o(H).                                         (43)

Suppose a fixed fractional shortfall. The pairs a,b escape every fixed curve: no nontrivial monomial has height `o(H)` by sizes and coprimality, so use the two-puncture argument starting §12.1. In particular at the real place `b/a` cannot approach any fixed nonzero algebraic number at a power rate. Indeed on the toric plane blow up the corner at infinity and then that point on the resulting open edge; the cost is `o(H)`.

First force algebraic dependence of the three coordinates. Use the torus

    x=1/a,       u=b/a,        v=y/a²

with all three pairs of coordinate boundary components. Its count costs at most `log rad y+o(H)`. On `x=0` blow up the graph `v=(1+u)²` and then the direction `(v−(1+u)²)/x=0` on the new exceptional. These are one-component centres on the open chart where u,v and `1+u` are units. Resolve the closures, keeping just the reduced inverse boundary. The log divisor of `dlog x ∧ dlog u ∧ dlog v` is nonnegative everywhere by log pullback, so no negative global correction is needed at the omitted points of the chart. As in §20 the gain is at least

    min(2 log a, 2 log a−log |y−(a+b)²|)−O(1)

on our compact positive real range for u,v. This contradicts (V) unless we are on a fixed surface, since heights are `O(H)` and y is close to `(a+b)²` by assumption.

Take a minimal such surface W resolved over the a,b axes. In fact y is **rational in a,b**. To verify this step, use the argument of §12.1 through (20) with axis boundary only. It needs no p-heavy assumption there, only small radical and the absence of small monomials. Thus there can be no ramification divisor outside that boundary mapping onto a curve meeting the torus: on its smooth strict transform the log wedge vanishes and (20) contradicts uniqueness of the log bicanonical section. For (20) use whichever axis is nonconstant on the curve.

The Stein base over a has `a=γ T^d` by (V) on the base, and the marker in a gives `d=1`. Riemann–Hurwitz on the generic fibre gives `b=β(a) S^e`, with rational S and `β∈ℚ(a)*` (unique ends as in §12.1). At each finite nonzero value of a, there is a component mapping onto that vertical line, unramified at its generic point. Taking orders there shows `e|ord β` at that value. Thus, absorbing an e-th power, `β=β₀ a^i` with `β₀` a fixed rational. The marker in b forces `e=1`. This proves rationality.

Write `y=f(a,b)/g(a,b)` with coprime integer polynomials up to scalar. The gcd of the evaluations has log size `o(H)`: their simultaneous affine zero set is finite, the origin costs nothing by coprimality, and the heights of the remaining point ideals are `o(H)` by (V) on their blowups in the toric plane. For precision, the ideal of the reduced zero set raised to a fixed power is contained in `(f,g)` over ℚ; use integral coordinates and clear fixed denominators. Thus `log |g(a,b)|=o(H)` by integrality. But every nonconstant polynomial of degree l has log absolute value `(l/2+o(1))H` on the sequence: apply the real non-approximation above to the roots of its leading binary form at `(1,b/a)`; lower terms are smaller by a power. Hence y is a polynomial and

    y=(a+b)²+L(a,b)

with L nonzero of degree at most one by the same estimate.

A reduced quadratic here has `log rad y≥H−o(H)`. Indeed in `ℙ²` with the three toric sides add the homogenized zero divisor of y. It contains no side and contributes degree two to the log canonical class. The SNC resolution costs `o(H)`: the finitely many centres start at noncorner points, except possibly the affine origin which costs `O(1)` since a,b are coprime and large. The other corners are off this quadratic. Higher exceptional costs are bounded by fixed multiples of those initial point-ideal heights. Apply (V), counting outside the toric sides only primes dividing y up to fixed costs. If not reduced, y is the square of a rational affine linear polynomial and its reduced zero divisor similarly gives `log rad y≥H/2−o(H)`. In this case L is nonconstant, supplying the remaining `H/2−o(H)`. This proves (43).

### 21.3 From the gap to (42)

Put `y=k²W`, `d=y−(a+b)²`. We have `rad y=rad(kW)` and `|d−ck|≪P^(1−δ)/rad y`. On any contrary subsequence `d≠0`. By (43) the latter upper bound is `o(|d|)` by a power; hence `|d|=P^o(1)` and

    |c−d/k| ≤ P^(−δ+o(1)).

This is impossible. Indeed if `d/k` is fixed on a subsequence, apply the non-approximation for `b/a` in §21.2 to the finitely many roots of `(1+u)²/u=d/k`, allowing multiplicities. Otherwise the pairs `(u=b/a,w=d/k)` escape every curve since `ht(u)=H/2+O(1)`, `ht(w)=o(H)` and w varies. On the product of lines use the divisor `u=0,∞` and the graph `w=(1+u)²/u`, which is SNC (the poles are simple). The log canonical bidegree is `(2,−1)`, hence height `H−o(H)`. Yet the count is bounded by the log absolute value of the nonzero integer `k(a+b)²−d ab` plus `o(H)`, at most `(1−δ+o(1))H`. This contradicts (V). Thus `y=(a+b)²` eventually, proving (42). ∎

**Limits.** The argument does not assert any restricted hit or square/composite-base consequence. No computation in §21.

## 22. Which low-radical ratios can cause strict excess?

**Dichotomy (PROVED rel. rational (V) and the classical inputs of §12).** In II allow arbitrary positive integers P tending to infinity with `log rad P=o(H)`, `H=log P`. No moving simple prime or phase is required. Take positive integers k,W with `(kW,P)=1`, `log k=o(H)`. Use any moving target

    R=A/B≍1,    A,B coprime positive integers,   ht(R)=O(H),    log rad(AB)=o(H),
    C=2+R+1/R,       z=k²W/(P+k).

If `|z−C| ≤ P^(−δ)/rad(kW)` for some fixed positive δ, then eventually each row satisfies one of

    (i)   z=C;                      here ht(R)=o(H) along these rows;
    (ii)  P=A B,    k²W=(A+B)²;    here ht(R)=H/2+O(1).                           (44)

In particular the §21 example is the **only** kind of off-exact strict excess at this scale. Interleaving the two cases is allowed. The discriminant, the sign, the numerator h, and all divisibility requirements involving h are absent from this statement. The subpower condition on k is used.

**A sufficient test.** To use (44) for an odd prime p and `h=4,8`, additionally require `h|P+k` and `h|W`, `AB≠P` and `P≡p mod hAB`. In (i), `AB|P+k` and `k|A+B` by coprimality. With `F=(A+B)/k`, `W=((P+k)/(AB))F²`. If AB is odd, or alternatively if AB is even and F therefore odd, in either case `hAB|P+k`. Thus `hAB|p+k`, an ordinary II row. This is a target with an explicit phase at the target labels, not supplied by §21. Conversely an ordinary II solution gives such a sequence using its fixed labels and, for example, P as in §20. There is no claim of payment for arbitrary high split targets merely from the small radicals.

### 22.1 Small base and one extra coordinate

Suppose a contrary sequence; take subsequences freely, including to fix the limit of `ht(R)/H`. Exact rows already have `ht(R)=o(H)`: `AB|P+k` there, and `(P,k)=1` and abc give `log rad(P+k)=H+o(H)`. We may assume `z≠C`. Put `y=k²W`, so `log y=H+O(1)`, `rad y=rad(kW)`. Work on a minimal locus of `(P,R,k,y)`. Use as small base k, and **also R** if `ht(R)=o(H)`. The large axes are P alone in this case and P,R otherwise. No nontrivial monomial of the large axes has small height: use the real place for any nonzero P exponent, then the assumed large height of R if present.

We detail the relative applications of (V). All models are fixed on the chosen locus or on fixed projections, resolving maps and taking Stein factorizations when needed. A projective base of the small coordinates has height `o(H)`, also after Stein factorization (use rational formulas on the dense open and then finiteness). We work horizontally over its function field K. Any fixed vertical losses can be bounded by adding pullbacks of effective divisors on the base, costing `o(H)`. Indeed the images of their supports are proper closed and can be covered with the needed multiplicities. Bad reductions over a fixed proper subset of the base likewise cost `o(H)`. Horizontal log divisor computations give the corresponding bounds on the total space by wedging with a nonzero top differential on the base. All ample heights needed are `O(H)` by the original bounds and rational formulas.

The large axes are independent even over **any** extension of the small base by finitely many rational coordinates of height `o(H)` on this subsequence. Otherwise their projection over this enlarged base would have relative dimension zero or one. Zero contradicts their heights. In dimension one take boundary the zeros and poles of the axes. Their count is `o(H)`; by the relative argument of §12.1 the generic punctured curve has log degree ≤0, hence is rational with the two ends of any nonconstant axis as its only punctures. Both axes are monomials up to base scalars, giving the forbidden small monomial when there are two axes.

Now y is algebraic over the large axes and small base. Otherwise put `x=1/P`, `v=y/P`, using x,v and also R when large as torus coordinates over the base. Their boundary count is at most `log rad y+o(H)`. Use the ideal

    (x², v−C(1+kx))

near `x=0,v=C` where R and v are units and R is away from −1. Resolve its closure with the reduced inverse torus boundary. Its exceptional height at the real place is at least

    min(2H, −log |z−C|) − o(H).

Indeed `v−C(1+kx)=(1+kx)(z−C)`; the generators are on the indicated chart with R,v in a compact positive range, and small coefficient heights cost only `o(H)`. The logarithmic wedge of the torus coordinates has effective log divisor horizontally, dominating this exceptional term over the indicated chart. In the wedge replace `dlog v` by `(J/v)dlog J` for `J=v−C(1+kx)` (the omitted differentials are of x, R or the base). The factor J supplies at least the ideal order over this centre, where the x-boundary is included. Equivalently these are the two successive one-component gains of §18.1. Over the rest of the model log pullback is nonnegative; over special base points use the vertical convention above. This contradicts (V) since `log rad y≤H+O(1)` and the excess is strict.

### 22.2 The relative torus cover

Take Stein factorization over the small base again, incorporating the algebraic base extension into K. There are no further small functions on the resulting generic fibre: an additional nonconstant one would lower the relative dimension of the large axes over the enlarged small base, contrary to §22.1. With reduced inverse axis boundary the count is `o(H)`. Thus, exactly as in §12.1, the space of sections of any positive multiple of the generic log canonical bundle has dimension one: the logarithmic wedge supplies a section, and two would give a nonconstant small ratio. Sections defined on the generic fibre extend after clearing vertical poles. This applies also after adding any reduced horizontal boundary of count `o(H)` and resolving, and dimensions are unchanged by extension of scalars.

In relative dimension one the curve argument gives a coordinate X with `P=γ X^d`. In dimension two we obtain rational coordinates X,Z with

    P=γ X^d,      R=β X^i Z^e,       γ,β∈K*,      d,e>0,     i∈ℤ.                 (45)

Indeed on the geometric generic surface use §12.1's Hodge and residue argument through (20) (embed the finitely generated field in ℂ). It excludes any ramification divisor off the axis boundary mapping onto a curve meeting the torus. The Stein base over P has the two-point description `P=γ X^d` by the relative curve argument with just the P-boundary, since its height along our rows is `≫H` and the count `o(H)`. On its generic fibre R has no ramification off `0,∞`; thus `R=b(X) Z^e` by Riemann–Hurwitz with unique rational ends. At every finite nonzero value of X some component maps onto the corresponding vertical line in the X,R plane. It is unramified at its generic point (the power map from X to P is étale there). Hence the order of b at that value is a multiple of e. Absorb the e-th power into Z. This proves (45), including rationality over K.

In either dimension **y is Laurent** in the displayed coordinates. A pole in the torus would be an extra horizontal boundary of count `o(H)` by integrality. In dimension one this is impossible by degree. In dimension two its image is a curve in the axes by finiteness of the monomial map on the torus. Resolve the closure with its conjugates and add them to the boundary: (20) contradicts uniqueness as in §12.1. This argument may be performed on a common resolution. By (45) the new coordinates have heights `O(H)` and their zeros and poles cost `o(H)` in truncated count. Their nonconstant monomials have height `≫H` by independence in §22.1 (raise to a fixed power to return to the original axes). Since they are rational coordinates over K, we may now work birationally on a product of the small base with a split toric model. No uniformity over covers or moving fields of rational points is needed.

### 22.3 Weight and radical on the cover

Give X weight `1/d` and in dimension two Z weight `−i/(de)`, so the weights of P and R are 1 and 0. A term of weight w with nonzero base coefficient has real log absolute value `wH+o(H)`. For any nonzero Laurent polynomial G on the generic fibre write `w₊(G),w₋(G)` for its extreme weights. We use the following facts:

1. `log |G|=w₊(G) H+o(H)` on the rows.
2. If G has integral values, each term has denominator of log size `o(H)`. In particular each term has nonnegative weight, and a term of weight zero is in K.
3. For y as above let J be the product of its distinct nonunit irreducible Laurent factors, without repetition. Then `log rad y ≥ (w₊(J)−w₋(J))H−o(H)`.

Here are details. On a smooth toric compactification in the displayed coordinates, the height of any fixed ideal supported horizontally on finitely many **noncorner points** of a surface is `o(H)`. Blow up the reduced points and use the gain of one in (V) with the toric boundary, as in §4; fixed powers and vertical costs are harmless. For clarity, over the small base we blow up the closures of the generic closed points, after shrinking so they are smooth and disjoint with the specified boundary incidences. The gain is one both in the open torus and on a single side, using reduced inverse boundary. For a nonreduced ideal take a fixed power of the ideal of its reduction, as in §21.2. After resolving on the whole model, any remaining vertical losses cost `o(H)` by §22.1. This remains true on further toric subdivisions, which have zero log discrepancy. In dimension one we only use this assertion for empty horizontal support.

For 1 and 2, take projective coordinates consisting of 1 and the terms of G, including their coefficients. Subdivide the toric model so this monomial map is regular on the generic fibre and each toric corner has a unique dominant exponent among the distinct exponents. In dimension two one can just separate the finitely many rational tie rays by corner blowups and take regular cones. The hyperplane of the initial 1 pulls back to boundary components, while the sum of the **G-terms** can have a common zero with it only away from the corners, at finitely many points. Indeed on a boundary component where the initial 1 vanishes the surviving terms are a nonzero face polynomial in the boundary coordinate, with distinct monomials. Thus the ideal generated by the two hyperplanes has height `o(H)`. The same reasoning works if a term has exponent zero.

At the real place, when `w₊>0` any exponential cancellation in G would give positive-rate proximity to that ideal. For arbitrary `w₊`, first multiply G by a sufficiently large fixed power of P, then subtract its log size. At every finite place where G is integral the two proximities have minimum exactly the log of the maximum of 1 and the absolute values of its terms, in the usual projective normalization. Summing proves 2; a nonconstant monomial cannot have weight zero and subpower denominator since its height is large. These calculations are on projective coordinates with fixed hyperplanes; extending the maps across the base only costs vertical corrections as above.

For 3 use just the terms of J, with no extra 1. The hyperplane of their sum pulls back horizontally to the reduced closure of the zero divisor in the torus: no boundary component occurs by the same face calculation and no corner is met. Indeed at the generic point of a toric side divide all terms by their minimum order there. The surviving ratios are distinct characters of the side's open torus times base scalars, so their sum does not vanish identically. At a corner precisely one term survives. Its height is at least the difference of the extreme real weights times H up to `o(H)`, by comparing two coordinates. Resolve with the toric boundary. The log canonical divisor is this pullback up to corrections of height `o(H)`: all horizontal surface corrections start above finitely many noncorner points, including singularities in the torus, and in dimension one the reduced divisor already suffices. Outside the cost `o(H)` of the axes and of coefficients, reduction to this divisor forces a prime dividing the integer y by the factorization. Applying (V) proves 3. If J is a unit the bound is trivial.

### 22.4 Euler derivative

The top weight of y is 1, and its weight-one part must equal `P C`, by the real approximation, `log k=o(H)`, and fact 1 applied to the difference. Suppose first that there are lower terms. Let their maximal weight be w, `0≤w<1`, and let Θ multiply each monomial by its weight, a derivation over K. In the Laurent ring

    y/J divides y−Θ y.

This follows from the multiplicities of each irreducible factor. Extreme weights add under multiplication, since the top and bottom homogeneous parts multiply without vanishing. In `y−Θ y` the top weight is w and the bottom weight equals that of y. Comparing widths gives `w₊(J)−w₋(J) ≥ 1−w`. Thus `log rad y ≥ (1−w)H−o(H)`.

If `w>0`, fact 1 gives `log |y−C(P+k)|=wH+o(H)`, contradicting the strict excess. If `w=0` the lower part is in K by fact 2. A nonzero difference from `k C` would now have real log size `o(H)` by fact 1, again impossible. Consequently `z=C` (and R cannot be a large axis in this case). With **no** lower term, `y=P C=P(A+B)²/(AB)` implies `AB|P` and `P/(AB)=1` by `(P,y)=1`, the second case of (44). This proves the dichotomy. ∎

**Limits.** This result removes any need for unproved uniformity over a moving centre, but only in the stated regime. It does not construct an exact solution: §21.1 supplies the second branch, not the first. There are no computational inputs to §22; the same F1–F4 restrictions apply as in §21.

## 23. Can the dyadic square be repaired by a twist?

The §21 input has `4∥W` on the hard class. Try using this to make the quadratic denominators split, instead of trying to specialize a moving target by §20. One reason to **change** the square class is that an ordinary row in §7 at four with W square is already very restrictive. Its parameter `W=4e f²` forces e square, which can be absorbed by multiplying both labels and f by `√e`. Thus at `p≡1 (4)` it is on II₁: I₁ is impossible by `notes/z84/GEOM_LATTICE.md` Thms 1–2. In particular this misses 3361 by the census there. This observation concerns preserving a square through to the ordinary row, not every use of a square at an auxiliary denominator.

Here is the obstruction even after allowing small moving twists, translations of the two axes and affine corrections in the quotient. It does **not** require k to be small, or the two simple primes of §21.

**Theorem (PROVED rel. rational (V) and the §12 surface inputs).** Take coprime positive integers `a≍b`, `P=ab→∞`, `H=log P`, `log rad P=o(H)`. Take any six rational numbers `α,β,γ,u,r,s` of logarithmic heights `o(H)`, varying with the row, with `αβu≠0`. Suppose k,W are positive integers and

    L=αa+βb+γ,      f=L/k,      W=u f²+r f+s,
    Y=k²W,          G=Y−4ab−4k,      Δ=W G.                                      (46)

Then G is eventually nonzero and

    log sf(|Δ|) ≥ H−o(H).                                                        (47)

In particular no choice of the dyadic correction, even changing the square class of W by a moving subpower factor, can supply a split or subpower-discriminant II row this way. For `W=f²` this bound is sharp since `|G|≤P^(1+o(1))`. Even restricting k to a divisor of `a+b` and replacing W by `f²+s` with subpower s cannot yield a fixed fractional saving below H. This is a negative for this construction, **not** an exclusion of general perturbations of a split target.

### 23.1 Small coefficients and the two large axes

Argue on a contrary subsequence, with either G zero or a fixed fractional shortfall in (47), using minimal loci as in §22. The six small coefficients are the base. We may enlarge it by any finitely many rational quantities of height `o(H)` and take Stein factorizations as there. The axes a,b are independent over any such base: every nonconstant monomial has height `≫H` by coprimality, so use §22.1. On their toric plane `[a:b:1]` every finite collection of generic noncorner points has ideal height `o(H)` by §22.3, also over this base. In particular `log |L|=H/2+o(H)` (the only real cancellation at this scale would approach `[β:−α:0]`). The denominator of f has log size `o(H)` by the rational root bound applied to `u f²+r f+s−W=0`, clearing the small coefficients and using W integral. Thus `k≤P^(1/2+o(1))` since `L≠0`. Put `l=log k`; we have

    log W ≤ H−2l+o(H),      log |G| ≤ H+o(H)   if G≠0.                            (48)

We use `log sf(n)≥2 log rad n−log n` for positive integers. If `r²=4us`, W is a square times a small rational and costs only `o(H)` in square class. Otherwise both W and G will normally be charged together. Vertical and resolution costs are handled as in §§22.1–3, on fixed models; in particular avoiding a closed set with ideal height `o(H)` bounds the costs above that set by `o(H)` after resolution.

### 23.2 Independent k: removing the entire k-count

Suppose a,b,k are independent over the small base. Work on the toric three-space `[a:b:k:t]` at `t=1`; homogenize L using t. Add the quadric

    G=Y−4ab−4kt=0,      Y=uL²+r kL+s k²,

and, **only** if `r²≠4us`, the two planes of `Y=0`. Work geometrically with conjugates grouped over the base. G is reduced: a square would express the rank-four form `4ab+4kt` as a difference of forms of ranks at most two and one. No plane `L=λk` divides G, by restriction of that same rank-four form. G contains no coordinate plane (use the pure a² and b² terms). In particular G is nonzero on the generic sequence.

Blow up the line `k=L=0` with exceptional E, and use **strict transforms only**. The toric log canonical class stays zero (one side through the line); G contributes degree two with no subtraction, since the restriction to the line is `−4ab`. The Y planes when used contribute degree two minus `2E`. The height of E is at most `l+o(H)` by the generators k,L: finite costs are bounded above by the valuations of k up to vertical costs, and the real one is `o(H)` by §23.1. The count from the strict k-side is `o(H)`: at good primes contact there requires `ord k>ord L`, paid for by the denominator of f. Thus when counting both Y planes the extra primes from `Y=k²W` over primes of k need care. In the blowup chart with f finite, the strict plane equation is `f=λ`; meeting either plane forces reduction of W to zero. At `f=∞` neither plane occurs off bad primes. The count is therefore at most `log rad |WG|+o(H)`, or `log rad |G|+o(H)` with Y omitted.

Here are the SNC checks justifying that these estimates persist on resolution. We may omit sets of ideal height `o(H)`. In particular omit anything over finitely many affine points of the a,b plane (the origin costs nothing by coprimality), and over finitely many points of its line at infinity: there is no finite-place proximity to that line, and at the real place use comparability and §23.1. Projection is `[a:b:k:t]↦[a:b:t]`; its indeterminacy costs `o(H)` for the same reasons and the bound on k. For sets over those points one can use the pullbacks of their homogeneous ideal generators before projection.

* Over `k=0` omit the intersection with `abG=0`. At infinity the projected directions there are finite. At finite places one may impose L as well, since `ord L≥ord k` up to the small denominator of f; on `k=L=0`, `G=−4ab`. The projections with `ab=0` are finite. This ideal comparison works with multiplicities by taking fixed powers of reduced ideals. The same argument omits `k=L=t=0`. Elsewhere along the blown-up line only the distinct directions of the planes and the k-side occur, now disjoint. Away from the line on `k=0` just coordinate sides remain.
* On `t=0, k≠0` we may take `ab≠0`. There is no common Y and G zero. The Y planes meet the side transversely. In coordinates `v=αa+βb, w=αa−βb` the term in w of G is just `w²/(αβ)`, so any singularity on restriction to that side needs `w=0`, an omitted direction.
* On `t=1,k≠0` the G singular locus is empty, a point, or the transverse crossing line of two planes. The last locus has `w=0`, so it misses the a,b sides except over the origin. On `a=0` the restriction of G is smooth: in variables `L=βb+γ,k` it is a homogeneous quadratic minus `4k`, so a critical zero would have k zero by Euler's identity. Similarly on `b=0`. The Y planes have no common point here and are transverse to those sides, where they miss G. Finally on `L=λk`, the restriction of G is `−4(ab+k)`. For λ zero this is smooth on the plane; otherwise its zeros identify with `λab+αa+βb+γ=0`, with at most one singular point. Omit these finitely many projections. This verifies normal crossings, including for reducible G. If conjugate branches require separation, blowing up their transverse strata with reduced inverse boundary has zero log discrepancy.

Consequently with Y omitted, (V) gives `log rad |G|≥H−o(H)`, proving (47) by (48) and the small square class of W. With Y included it gives `log rad |Δ|≥2H−2l−o(H)`, again sufficient by (48).

### 23.3 Dependent k: the intermediate-degree case

Suppose k is algebraic over the axes and small base. Apply §22.2 with a,b in place of P,R. Both k and f are Laurent on the resulting two-dimensional monomial cover: their poles in the torus would add boundary of count `o(H)`, by integrality and the denominator bound. Work over the geometric generic base and embed the Laurent ring in a finite-index enlargement with `a=X^d, b=Z^d`, absorbing base scalars. This is only a factorization argument, **not** an application of (V) to algebraic points. In this ring k and f factor

    αX^d+βZ^d+γ.

Neither carries a monomial prefactor in X or Z. To see the required nonnegativity term by term, use §22.3 fact 2 on the original cover, multiplying f by its small denominator (include this integer in the small base from the start). Each Laurent term has subpower denominator. A fixed power of a term is a base scalar times `a^i b^j`; coprimality forces `i,j≥0`. This remains the assertion on exponents after geometric scalar extension. The pure terms in L now exclude monomial factors in either polynomial.

If `γ≠0`, L is irreducible even here, by Eisenstein in X at any root of `βZ^d+γ`. If `γ=0`, L is a product of distinct linear forms, none a coordinate axis. Thus either k or f is small (in the base), or they are homogeneous of respective degrees j and `d−j`, `0<j<d`, with γ zero. Treat this last case first.

**Key point:** G is reduced and has no common factor with W on the torus. Set `X=zT, Z=T`, write `k=K(z)T^j`, `L=B(z)T^d`. Then

    G/T^j = (uB²−4z^d) T^(2d−j) + r K B T^d + s K² T^j − 4K.                    (49)

This is Eisenstein at **any root of K**: the root is simple, nonzero and a root of B. There is no content in z by the leading and constant terms. Hence G is irreducible up to units there. It cannot divide W by T-degree (`2d−j>2d−2j`). If `r²≠4us`, W is also reduced: the nonzero fibres of a homogeneous polynomial of positive degree are smooth by Euler, and the zero fibre of f is reduced by the linear factorization.

Apply the toric divisor proof of §22.3 fact 3 to G alone in the square-class case, or to GW otherwise. Geometric reducedness on the enlarged torus suffices on the original one since the map is finite étale there. Use two **pure extreme monomials** rather than just the real weight width for the projective height in that proof. For G these are `uα² a², uβ² b²`; their ratio has height `H+o(H)`. For GW the two pure leading monomials have exponents `4d−2j` in X and Z respectively. Their ratio has height `(2−j/d)H+o(H)` by raising to a fixed power to return to a,b. Indeed all pure leading terms are nonzero and distinct, and the actual monomials with coefficients live on the original cover. Also `l=(j/(2d))H+o(H)` by §22.3 fact 1 with equal real weights for a,b. Thus the same two count lower bounds as in §23.2 follow, proving (47).

### 23.4 The two small ends

It remains to consider a small k or f. On the toric a,b plane every reduced quadratic below with pure a² and b² terms contributes `H−o(H)` to the log radical bound by (V); we can likewise sum degrees for coprime reduced quadratics. This is §21.2 over the small base: the corners at infinity are missed, the affine origin costs nothing, and all noncorner point corrections cost `o(H)`. The polynomials are evaluated at integers with small coefficient costs.

* For small f, W is small and `k=λa+μb+ν` with `λμ≠0`. The quadratic `G=Wk²−4ab−4k` is reduced. A double line would first require `Wλμ=1` from its leading form, which would then be `W(λa−μb)²`. The linear term `(2Wν−4)(λa+μb)` would have to vanish. But `ν=2/W` leaves the nonzero constant `−4/W`, impossible. Thus G supplies the bound.
* For small k the quadratics Y and G have no common factor: their difference is `4(ab+k)`, irreducible and not proportional to Y. They cannot both be double lines, again by this irreducibility over the geometric base. Charge the reduced ones to the count; any double line contributes only a small square class (normalize by its pure a² coefficient). Now (48) and the radical bounds give (47) in all cases. ∎

### 23.5 Not just polynomial twists

**Implicit-relation theorem (PROVED rel. the same inputs).** Keep the hypotheses on `a,b,α,β,γ,k,W` and the definitions of `L,f,Y,G,Δ` in (46), but **drop the quadratic formula for W**. Assume instead

    log z=o(H),       z=k²W/(P+k),
    F(f,W)=0,          F(T,W) not identically zero as a polynomial in T,         (50)

where F is any moving polynomial in two variables over ℚ of bounded degree with coefficients of height `o(H)`. The nonvanishing check uses the **actual value** of W. Then again G is eventually nonzero and (47) holds. This includes all fixed-degree nonconstant rational-function recipes for W in f with small coefficients (use reduced fractions). The log condition allows z bounded above and below by positive constants, not necessarily converging. Thus an implicit choice among algebraic branches of this kind cannot bridge the discriminant gap either.

**Proof.** From (50) and integrality `k≤P^(1/2+o(1))` (first exclude `k≥P`), so `log W=H−2 log k+o(H)` and `2 log |f|=log W+o(H)` by §23.1. Use subsequences as before. If W is small, so is f by the rational root bound in (50). Use §23 with `u=1,r=0,s=W−f²`. We can therefore assume `log W≫H`, `log |f|≫H`. Both have heights `O(H)` and are nonconstant over the small base, now including the coefficients of F. They generate a curve C over that base by (50); use its smooth projective model, enlarging the base by Stein factorization as in §22.1. The real growth forces a common pole of W and f on the geometric generic curve: otherwise their pole ideals are disjoint, and the minimum real proximity is bounded by the vertical costs `o(H)` (equivalently, the image in the product of lines misses `(∞,∞)` generically).

**First suppose C is independent of the two axes.** Use the product of C and the toric plane `[a:b:t]` over the small base, with reduced boundary given by the axes and on C by the poles of W and the zeros of f. The poles cost `o(H)` by integrality. At each zero of f not already a pole of W, blow up its product with the line `L=0` (homogenized); take just strict transforms. This does not change the log canonical class: the centre has codimension two and lies in one boundary component. It removes the count at that zero: reduction there at a good prime implies `ord L≥ord f` by `k=L/f` integral, at least the local order of the reduced zero, so the strict transform is missed. All centres are disjoint geometrically and transverse to the toric sides except possibly above toric corners, which cost `o(H)` by coprimality and comparability. Resolve there as in §23.2. The total count is now `o(H)`.

Consequently the generic log degree on C is nonpositive by (V): positive degree would have height `≫H` by comparison with W, as in §22.1. There are at least two punctures, a zero of f and the common pole. Hence C is a line with precisely these punctures, both rational over the base by uniqueness of the f-zero and of the common pole. Choose T vanishing and infinite there respectively. The zero **cannot also be a pole of W**: otherwise W is Laurent with a pole at each end, and integrality of W makes both numerator and denominator of T small by the rational root bound (clear the negative powers; both extreme coefficients are small). This contradicts the height of W. Thus W is a polynomial in T and

    f=T^m/D(T),      m>deg D,     D(0)≠0,

with base coefficients. In particular `log |T|≫H` by W, and the denominator of T has logarithm `o(H)` by the polynomial equation for W. The equality `L=k T^m/D(T)` makes the m-th power of the numerator of T divide the numerator of L up to factors of log size `o(H)`: after clearing small denominators, the common part with `D(T)` is bounded this way by Bézout with `T^m` and `D(0)≠0`. But the numerator of L has full log radical `H/2+o(H)` by (V) on the toric plane adding the line `L=0` (only possible corner through the line is the harmless affine origin). Its log size is also `H/2+o(H)`. This forces `m=1`.

**Otherwise C is algebraic over the two axes.** More precisely adjoining f,W to the function field of the axes is finite. Use the §22.2 monomial cover again. This time k,W are integral and hence Laurent; as in §23.3, both are polynomials on the geometric enlargement `a=X^d,b=Z^d`. The curve C is rational over the geometric generic base: restrict the dominant map from the plane to a general line and use Riemann–Hurwitz. A rational parameter T on it can be chosen so W is polynomial in T and T polynomial in X,Z. Indeed each pole value of W on C must have pullback avoiding all affine divisors since W is polynomial. Send one such value to infinity; the reduced denominator of T is then constant. A nonconstant polynomial assumes every finite value along an affine divisor, so there is no other pole of W.

Write `f=N(T)/D(T)` in lowest terms. Then `deg N>deg D` by the common pole at infinity. Now `N(T)` divides `L=αX^d+βZ^d+γ` in the polynomial ring by `k f=L` and the Bézout identity. This forces `deg N=1`. For nonzero γ use irreducibility as in §23.3. Otherwise L is squarefree homogeneous, so N cannot have a repeated root, and two distinct roots would give two nonconstant homogeneous factors `T−c₁,T−c₂` of L differing by a nonzero constant. Thus again f is linear in T.

In either case W is polynomial in f. The coefficients descend to the small base field by uniqueness and geometric integrality after the Stein step. They have height `o(H)` on the rows, so `2 log |f|=log W+o(H)` forces degree exactly two. This returns us to (46), proving the claim. ∎

**Why the fibre check matters (PROVED by substitution).** Take growing coprime comparable `a=A⁴,b=B⁴` of low radical, for example `A=2^n, B=3^⌊n log(2)/log(3)⌋`. Write `X=AB`, so `P=X⁴`. Set `k=X²+1, W=4`. Then `z→4`, `G=4X²`, `Δ=16X²`. The relation `W−4=0` vanishes on the entire f-line and indeed (47) fails. This control is for the general discriminant assertion only: `P+k` is odd and no numerator-four payment is present.

**Scope and controls (Assessment).** This attempt fails before any numerator or prime-base specialization. It includes the §21 supply at four and at `8/131`; it supplies nothing at `8/241`, nor any conclusion about squares, composites or restricted hits. It uses no numerical inputs beyond the separately cited II₁ control. Any repair in the range of (50) must break its small-coefficient dependence; a condition only on W, constant along the f-line, is not treated there. No construction fulfilling a sufficient test is known here.
