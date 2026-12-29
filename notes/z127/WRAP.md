# WRAP — from an unbroken odd pair straight to a three

## §0

Result: **§2, factor-rich N only, rel. Lean-checked Dirichlet GRH (unrefereed):** a symmetric unbroken odd pair of winding R≥3 refits to three by variable wraps after redistribution if `N=1+4R²p` has at least `n≥(log Y)^(2+ε)` distinct prime factors ≤Y, `Y` sufficiently large, `R≤(log n)^A`; **§§3–4, unconditional:** at fixed R the lower tail for distinct wrap indices after redistribution has `≪_R X exp(−c_R(log X)^(2/3))` exceptional primes.

Label:
* §1 PROVED rel. [EISEN](../z114/EISEN.md) §§5,6,8–10 (based positive dictionary), [BYPASS](../z126/BYPASS.md) §§2,5.2,8 (unbroken pairs and completion). The identities are hand-proved; no lane replay artifact for §1.
* §2 PROVED rel. §1, Bombieri–Vinogradov (BV), dimension-one linear sieve, Mertens, DeVos–Goddyn–Mohar–Šámal Thm 1.5 and the standard prime character bound on Dirichlet GRH (Alpöge, Lean-checked, unrefereed, [LIT_SCOUT](../z84/LIT_SCOUT.md) §2; deduction not formalized). Only the index-two Legendre test in (7) uses GRH.
* §§3–4 PROVED rel. §1, BV, Brun–Titchmarsh, Mertens and PNT with de la Vallée Poussin error, adapting [WILD_ES](../z79/WILD_ES.md) §§2–3 independently of §2 here. The other allocations at five use BYPASS §10.
* §5 label and payment implications PROVED rel. §§1–2 and [TILT](../z124/TILT.md) §1; remaining question Assessment. Small control EVIDENCE rel. [DIAMOND](../z126/DIAMOND.md) §5 and BYPASS §11 (inline integer check; review replays below). No priority claim.

Scope: At prescribed prime `p≡1 (4)`, §1 is constructive on any supplied hit and §2 forces hits under its hypotheses, strictly dropping when R≥5; at three this is an equal-cost change. Selection at every global minimum is open. The counting results concern these actual wraps, not a new almost-all bound for ES or a lower bound for ES at one prime. No assertion that a minimum admits this shape or that its product has many small prime factors. The constants in §§2–4 are ineffective here; the guaranteed regime is far beyond the computations (see Opus B §1.1, item 5).

Review: Cross-model Opus, all ACCEPT-WITH-FIXES at `14e48be49`.
* [A](../../data/z127/xreview/REVIEW_WRAP_OPUS.md) `5109b5899`: §0, §§1–2 line by line incl. DGMS statement, §§3–5 main deductions; 2,826 oriented inputs, 200,000 template checks, 3,000 generated and 21 searched completions, 204 successful subset transfers among 288 attempts at six 167-digit inputs, §5 replay and divisor search `b<600`.
* [B](../../data/z127/xreview/REVIEW_WRAP_OPUSB.md) `7e8adc650`: §§1–4 by hand, §5 Type I algebra, 6,300 exact completions, 5,742 converse checks, §5 replay and divisor search `b<200`, small-H samples. DGMS compared with BUDGET_MULTI; not the §5 TILT label or BYPASS §10–11 claims.
* [C](../../data/z127/xreview/REVIEW_WRAP_OPUSC.md) `bac40f7a1`: §§1–4 by hand incl. DGMS statement, §5 Type I algebra, 5,000 prefixes, 20,000 continuant checks, 3,000 matrix replays, §5 replay and divisor search `b≤59`, small §2 examples. Not the TILT label, linear-sieve constants or BV uniformity.

A F1–6, B F1–5, C F1–5 addressed below and in §0 (NULL per director). No numerical test of the asymptotic thresholds, upstream geometry or Lean re-audit, priority check or independent review of these edits.

Triage: NULL

STATUS delta: none

|Screen|Check|
|---|---|
|F1 odd squares|At a square p the input (1) is empty: `q≡3 (4)` would force `−1` square modulo q. The sieve in q does not supply this input.|
|F2 numerator eight|The two doubled alphabets give numerator four. In fact the two new half-widths in §1 are both odd, with no unequal-valuation tag as needed at one for eight (EISEN §6); no implication at 241 or at 131 outside the input class.|
|F3 composite|No inference from the existence of an odd pair to existence of one turn. Even the formal three at 4545 does not imply a formal one (EISEN §§6,9). Prime realization is used only at prime level.|
|F4 restricted|One would mean full II, not ★ or symmetric one (the latter fails at 3361); three need not certify any of them. The replacements need not preserve symmetry.|

Screening: The new moving class is displayed in (2). §2 varies only an auxiliary prime V at **fixed p**. It uses actual prime factors, including factors potentially much larger than V; it is not transparent coverage of an ET window. §§3–4 instead average q and then bound bad p by incidence. Neither generated groups nor multiplicity at a common higher price certify an ES payment.

## 1. Variable wrap at either diagonal

Take an odd `R≥3`. Use the symmetric unbroken pair of BYPASS (6), (15): the two power lists are reverses with `2R` switches each and all interior powers one. Its absolute diagonals satisfy

    q Q = 1+4R²p,       q,Q ≡ 2R+1 (4R).                          (1)

Conversely any such factorization gives the pair: use exterior powers `((q−1)/(2R)+1)/2` and `((Q−1)/(2R)+1)/2` on the first tape. Indeed the widths are `2R` and the bottom-left magnitude is `2Rp` by the continuant determinant. This includes every `q≡2R+1 (4R)` dividing the right side, since that class is self-inverse. No end balance or minimality is required.

**Theorem.** Fix either orientation of (1). Put `C=2R+1`. For any positive integer b set

    g=4RCb−3R−1.    Test:   V | (gq+1)/R,    CV ≡ −1 (4Rg),   V>0.   (2)

The integer tested is positive since `g≡−1 (R)`; `C` is a unit modulo `4Rg` since `2g≡1 (C)`. A hit gives a based paired-positive return of winding three with diagonals `q,Q+4R²gp`. In particular the wrap index of BYPASS is `R²g`, different for each b, and no small-sector or payment condition on p is needed. The test is also necessary for the following displayed template, not for arbitrary replacements.

Write `U=(gq+1)/(RV)`, and

    d=4R²b−(3R−1)/2,      r=4Cb−1,     s=4d−1,
    x=(U+r)/(4g),         y=(V+s)/(4Rg).

These are positive integers: `Rr=g+C`, `Cs=4Rg+1`, and

    RU ≡ −C(gq+1) ≡ −g−C (4Rg)

since `Cq≡1 (4R)`. Use these two lists of **powers** (K takes the negative continuant of doubled entries, empty value one):

    L = (x,R,b,C,R²y−(R−1)/2,1),     M = (y,(R+1)/2,1,d,x,R).       (3)

The power on L containing y is positive already at `y=1`. The identities are

    K(L)=K(M)=q,       X=K(L without first)=2RV,
                       Y=K(M without first)=2R²U,
    XY = 4R²(gq+1).                                                (4)

To check them, for the four-power prefixes of L,M the full K-values are U,V and their first-deleted K-values are `2g,2Rg` respectively. The two three-power tails of these prefixes have last-deleted values `4Rb−1,C`. Thus the recurrence gives

    X = 2[4g(R²y−(R−1)/2)−(4Rb−1)−g] = 2RV,
    Y = 2R[4Rgx−C]−2Rg = 2R²U.

For a list the product of the last-two-deleted and first-deleted K-values minus the product of the full and first-and-last-two-deleted K-values is the last digit, by two successive continuant determinants. Hence `UX−2gK(L)=2`, `VY−2RgK(M)=2R`. This proves (4). In fact for **every** positive `(b,x,y)`, set `U=4gx−r`, `V=4Rgy−s`; both are positive by `Rr=g+C`, `Cs=4Rg+1`. The same identities give `K(L)=K(M)=(RUV−1)/g≡C (4R)`: expanding leaves `(Rrs−1)/g=s+4R≡C (4R)` modulo `4R`. Thus at a prescribed q, (2) is exactly membership in this three-parameter family.

For clarity, complete by appending `(pY+X′)/(2q)` to L, appending `(pX+Y′)/(2q)` to M and then reversing the completed M. Here `X′,Y′` are the last-deleted K-values, even and inverse to X,Y modulo q. The new powers are positive integers by `pXY≡−1 (q)` and parity. This is the construction below BYPASS (12): the common diagonal, the widths and the determinant give the two-tape equation, and both six-switch lists give the same lift sign. The opposite diagonal is `(1+pXY)/q=Q+4R²gp`. Moreover U,V are odd by the formulas for x,y. The method is a strict shortcut from **every** input R≥5 passing (2), even if none of its old labels pays a specified static test. It is not a shortcut from three to one.

## 2. Pointwise selection: use the actual prime factors of N

**Theorem (PROVED rel. Lean-checked Dirichlet GRH, unrefereed, and §0 inputs).** Fix `ε,A>0`. At a prime `p≡1 (4)` suppose (1) holds and `N=qQ` has **at least** n distinct prime factors at most Y, where

    n ≥ (log Y)^(2+ε),      R ≤ (log n)^A,      Y ≥ Y₀(ε,A).           (5)

For **every** `b=(R+1)j`, `1≤j≤(log n)^A`, there is a redistribution (1) on which (2) fires. From **either oriented split** one need change the allocation of only `O(n^(1−δ))` distinct primes ≤Y for some `δ=δ(ε)>0`, and no primes above Y. Moreover at each such b there are `≥2^(n−o(n))` possible hitting diagonals if allowed to vary the split freely below Y. Hence, rel. Dirichlet GRH, at a prime `p≡1 (4)` satisfying (5) with this factor count, no unrestricted global odd minimum of winding `R≥5` is a symmetric unbroken pair. The target three is not assumed to be minimal.

For example, for any fixed `0<ε<1/3`, A positive, and p sufficiently large, `R≤(log log p)^A`, the single condition

    ω(N) ≥ (log p)^(2/3+ε)

on the number of **distinct** prime divisors suffices given (1). Indeed `log N≤2 log p`; take `Y=exp(4(log p)^(1/3−ε))`, leaving at least half the required number below Y. Then (5) holds with the same ε and A increased by one. This is a restriction on a particularly factor-rich product, not typical or forced factorization at the minimum.

**Proof.** For the allocation bound take any n of the indicated prime factors, starting at any split and assigning each of the n primes to a side where it occurs. By pigeonhole choose a set S on one side in a single class mod `4R`, of size

    s₀=⌈min(√Y, n^(1−δ))⌉,

where `0<δ<1/2` is small depending on ε, with `(1−δ)(2+ε)>2`. This is possible since `s₀≤n/(2φ(4R))` for large n. Let the common residue have order h. Put

    H=⌊s₀²/(10⁶h)⌋,        D=4Rg,        θ=1/4−η,

where `η>0` is sufficiently small depending on ε,δ. We have `n^(1−o(1))≤H≤Y/2` since `n≤Y`, `h≤φ(4R)`. Also `log Y ≤ H^(1/4−2η)` by (5) if the second term defines `s₀`, and immediately if the first does. Indeed `h≤(log n)^O_A(1)` and `(2−2δ)(2+ε)>4`. Finally `D≪_A (log H)^(5A)`.

**Choice of a prime V.** The primes in

    H<V≤2H,   CV≡−1 (D),   V−1 free of odd prime factors < H^θ       (6)

number `≫_{ε,A} H/(φ(D) log² H)`. Indeed the class is reduced by §1. No odd prime of D divides `C+1=2(R+1)` since `g≡4b+2≡2 (R+1)`. To sift the others, the extra condition `d|V−1` for squarefree odd d prime to D is one reduced class modulo Dd. Its main term is `(Li(2H)−Li(H))/(φ(D)φ(d))`. Apply the lower linear sieve at level `H^(1/2−η)`; the ratio `(1/2−η)/θ>2` gives a positive lower function. The local densities `1/(ℓ−1)` off `2D`, zero on it, have the uniform dimension-one upper product bound by Mertens (enlarge the inverse product to all odd primes), and the sifted density is `≫1/log H`. Bombieri–Vinogradov bounds the sum of absolute progression errors over d up to the level by `O_B(H/(log H)^B)` for arbitrarily large fixed B, since D is polylogarithmic. This proves the claimed supply.

All but a vanishing fraction of these primes V lie outside S and satisfy all of

    |∑_{a∈S} (a/V)| ≤ s₀/2,
    T₁(V) ≤ H^(1/4−3η/2),     T₂(V) ≤ (s₀⁴/H) H^(1/4−3η/2).         (7)

Here `S₁=S`, `S₂={aa′: a<a′ in S}`, and `T_i(V)` counts unordered pairs of different integers of `S_i` congruent mod V. The first symbol is Legendre. Sum the square over **all** primes in the dyad. The diagonal costs `O(s₀H)`. For distinct a,a′ use the nonprincipal quadratic character of discriminant dividing `4aa′` at the prime variable, giving in total `O(s₀² √H log²(HY))` by Dirichlet GRH and the classical explicit formula. The roots at a or a′ cause no error. Since `log²(HY)≤4H^(1/2−4η)`, the number failing the first test is `≪ H/s₀+H^(1−4η)=o(H/(φ(D) log² H))`. For the other tests, each nonzero difference in `S_i` contributes to `≤i log Y/log H` primes, so `∑T_i(V)≤i s₀^(2i) log Y/log H`. Since `s₀²≪hH` with h polylogarithmic, the number failing either test is again negligible. The size `s₀` of S is negligible too. Call V good when it satisfies (6), (7) and `V∉S`.

**From the spread to a paid subproduct.** In `G=ℤ/h × (ℤ/V)×` use the set of letters `(1,a mod V)` from S, dropping V itself and keeping one representative per residue. By (7) the resulting set E has `s₀−o(s₀)` elements. Take all subset sums (products on the second coordinate) including the empty sum, with stabilizer P. The quadratic bound of DeVos–Goddyn–Mohar–Šámal, *A quadratic lower bound for subset sums*, Thm 1.5 (also used in [BUDGET_MULTI](../z84/BUDGET_MULTI.md) §6), gives

    |G| ≥ |P| + |E ∖ P|²/64.

Thus `|E ∖ P|≤8√(2hH)<s₀/50`. If P is proper, its fibre above 1 is nonempty and is a coset of a proper subgroup of `(ℤ/V)×` (a full fibre would generate G). This coset is contained in one of prime index t. Index two contradicts the character test in (7), since the coset contains `>0.95s₀` members of S. Otherwise `t≥H^θ`. Counting the members alone need not force collisions since `2H/t` may exceed `s₀`. But their unordered two-prime products are `≥0.4s₀²` **distinct integers** by unique factorization, all in one coset of the same subgroup. Distributing them over at most `2H/t` residues forces, by Cauchy,

    T₂(V) ≥ (0.4s₀²)² t/(4H) − s₀²/2,

contradicting (7) for sufficiently large n. So P is all of G.

**Using the subproduct without changing large factors.** Any good V not dividing the first diagonal q is usable. If fewer than two good primes divide q, just skip them. Otherwise any of those dividing q can be used too: they are all in the same class `−C mod 4R` by (6). From q move all occurrences of the chosen V to Q, and if needed one copy of one other good prime dividing q to make the transfer 1 mod `4R` (`−C` has order two). These primes are ≤Y and outside S. In both cases the current split is still (1), with first diagonal `q₀` prime to V.

The full subset support gives a subset of S of cardinality 0 mod h with product `−(gq₀)⁻¹ mod V` if S is assigned to the second side, `−gq₀ mod V` otherwise. Transfer one occurrence of each chosen prime to the other side. The resulting first diagonal is C mod `4R` and has `V|gq+1` in the new notation. Since `(V,R)=1`, this proves (2), changing at most `s₀+φ(4R)` allocations.

**Multiplicity.** For this claim take n to be the **full count** of distinct prime factors of N at most Y. This preserves (5), only enlarges the range of j, and ensures every changed prime is counted. Before applying the allocation bound, form many splits (1) by transferring one copy of selected primes among the n, in the direction allowed by the initial assignment. Group by direction and residue, choosing from each group a number divisible by the order of its residue and as close as possible to half its size. This gives `≥2^(n−o(n))` distinct first diagonals: in each group of size m the binomial coefficient is at least `2^m/(n+1)^(1+φ(4R))` by comparison with the central coefficient, and there are at most `2φ(4R)` groups. Apply the result from each split. A final diagonal can account for at most `∑_{i≤s₀+φ(4R)} 2^i binom(n,i) = 2^o(n)` initial choices: off those i changed primes the transfer bits are determined by the exponents. This proves the claimed multiplicity. ∎

## 3. A lower tail in the diagonal, independent of p

Fix R as in §1, and let `H→∞`. Two versions, for integers `H<q≤2H`, `q≡C (4R)`:

* For all q take `m=(log H)^(2/3)/(log log H)^(1/3)`.
* Restricting to `φ(q)/q≥δ` for any fixed `δ>0`, take `m=(log H)^(2/3)`.

In either version all but `O(H exp(−c m))` such q have hits in (2) at `≥c m` **different b**. Constants may depend on R and, in the second version, δ. No primality or companion Q is required for this assertion. The second version also holds in any interval of H consecutive positive integers.

**Atoms.** Put `t=α(log H log log H)^(1/3)` in the first version, `t=α(log H)^(1/3)` in the second, for a sufficiently small fixed α. Use `Z=exp(t)`, `K₀=⌊Z^(.01)⌋`. To avoid dependence on α in the choice of constants write `M₀=t²/log t` or `t²` respectively; `M₀≍_α m`. Choose

    Z^(.05)<g≤Z^(.1),       g ≡ −3R−1 (4RC),
    k≤K₀,   gcd(k,4RC)=1,    √Z<ℓ≤Z prime,   Ckℓ ≡ −1 (4Rg).         (8)

In the first version additionally exclude all `k` divisible by primes `≤log H`. Each atom `(g,k,ℓ)` tests `gq≡−1 mod kℓ`. For `q≡C (4R)` a hit gives (2) with `V=kℓ`, because V is prime to R. We can count the tests over all q and restrict to that class afterwards.

**Conditional incidence.** Give q uniform CRT digits on `lcm(1,…,K₀)` and each large prime ℓ. Conditional on the small digits, require first `gq≡−1 (k)`. For a given ℓ the active tests are disjoint: `g<ℓ` is determined by the large digit, then `k<4Rg` is fixed by (8). Thus the number W of hits is conditionally a sum of independent Bernoullis. For J the permitted k prime to the small digits of q, the conditional mean satisfies uniformly

    μ ≍_R t ∑_{k∈J} 1/k.                                         (9)

Here are details. For each such k, g runs through a single class modulo `4RCk`, prime to k. Hence over the indicated range its sum of `1/φ(4Rg)` is `≍_R t/k`. For the lower bound sum `1/g`; for the upper, in a dyadic block of size D use `g/φ(g)=∑_{d|g} μ_Mob²(d)/φ(d)` (Möbius function). Dropping the fixed congruence, `d` is coprime to k, giving an upper bound `≪∑_{d≤2D}(1/(dk)+1/D)/φ(d)≪1/k` per block by the same identity and convergence of `∑1/(dφ(d))`.

For each g the reciprocal prime sum in any reduced class mod `4Rg` differs from `log(2)/φ(4Rg)` by at most E(g), where `∑_g E(g)≪_{R,A} t^(−A)` for every fixed A by Bombieri–Vinogradov and partial summation over `[√Z,Z]`. Here PNT with de la Vallée Poussin error gives `∑_{√Z<ℓ≤Z} 1/ℓ=log 2+O(exp(−c√t))` over primes. One may take the maximum absolute discrepancy over the reduced classes; the moduli are `O_R(Z^.1)`. Also `E(g)≪_R 1/φ(4Rg)` by Brun–Titchmarsh and partial summation. To pay multiplicity, if `w(g)` counts active k, then

    ∑_g w(g)²/φ(4Rg) ≪_R t² ∑_{k,k′≤K₀} 1/lcm(k,k′) ≪_R t⁵.

Indeed the two small congruences give at most one class modulo the lcm, `≤K₀²`, and `g/φ(g)≪t` by Mertens. Group the double sum by gcd. Cauchy–Schwarz now makes the weighted discrepancy `o(1)`; this proves (9).

In the second version `μ≪_R M₀` always and `μ≫_{R,δ} M₀` whenever the actual q has `φ(q)/q≥δ`. In the first version the same upper and lower bounds with R alone hold on the relevant actual q. Indeed the harmonic mass of integers up to `K₀` excluding a finite set of primes is at least the full mass times the product of `1−1/ℓ` for the excluded primes (split off the part supported there, then extend the sum over that part to infinity). For the rough restriction use Mertens and the bound `∑_{ℓ|q, ℓ>log H} 1/ℓ=o(1)` on `q≤2H`; its upper bound, valid on all CRT fibres, follows by the Euler product for the primes between `log H` and `K₀`. Here `log log H≍log t` for sufficiently large H.

**A centered transfer.** In both cases the upper bound is uniform over the small digits. If `μ≥c₀ M₀` and `W≤c₀ M₀/2`, then `|W−μ|≥c₀ M₀/2`. The conditional moment of order `2j`, `1≤j≤M₀`, is `≤(C₀ j M₀)^j`: the two centered exponential moments at `±z` are bounded by `exp(O_R(M₀ z²))` for `0≤z≤1` by the Bernoulli formula; use `z=√(j/M₀)` and the even series. Take `j=⌊c₁M₀⌋` for small fixed `c₁>0`. Thus the unconditional CRT mean of `((W−μ)/(c₀ M₀/2))^(2j)` is exponentially small in M₀. It majorizes the low event on the stated inputs without needing to transfer the restriction on `φ(q)/q`. Each atom contributes one residue test mod `kℓ` to W and `1/ℓ` times a test mod k to μ. With `exp(O(t))` atoms the expanded absolute coefficient sum is `exp(O(M₀ t))`. Every intersection counts on any interval of length H with error at most one, so for small α the total rounding cost is at most `H^(1/2)`.

**Many indices, not just many factors.** For any fixed g its conditional mean is `≪_R K₀/φ(4Rg)≤exp(−.03t)` for large t. If `W>c₀M₀/2` but there are fewer than `c₀M₀/4` occupied g, one can take `j′=⌊c₀M₀/8⌋` disjoint pairs of hits matching g within each pair, by grouping within each g. All large primes used are distinct. Sum the indicators of such ordered collections of atoms, requiring distinct large primes. By conditional independence the mean is at most `(∑_g μ_g²)^(j′)`, where `μ_g` is that g's conditional mean: after taking expectations, drop the distinctness restriction in the nonnegative product sum. This is `≪exp(−c M₀)` by the bound just proved and `∑μ_g=μ`. The same coefficient and rounding bound applies. This proves §3.

## 4. Application to actual primes

For each fixed R and all but `O_R(X exp(−c_R(log X)^(2/3)/(log log X)^(1/3)))` primes `X<p≤2X`, `p≡1 (4)`, **every** factorization (1) has `≫_R (log X)^(2/3)/(log log X)^(1/3)` refits of §1 at its **larger** diagonal with different b. Indeed the larger diagonal is `≫√X` and `O_R(X)`. For each such q there are `O_R(X/q)` possible p by (1), so dyadic summation of §3 suffices.

For each fixed R and every prime `X<p≤2X`, `p≡1 (4)`, outside a set of `O_R(X exp(−c_R(log X)^(2/3)))` primes, **every** factorization (1) admits the small-part transfer below, giving a split with `≫_R (log X)^(2/3)` different wrap indices by §3, version two. Write `N=1+4R²p`. Outside `O_R(X^(1−1/16+o(1)))` inputs its part supported on primes `≤(log X)²` is `<X^(1/4)`: otherwise take a divisor h of this support size in `[X^(1/4),X^(1/4)(log X)²]` by multiplying successive factors. For each h the count is `O_R(X/h)`, since `gcd(h,4R)=1`. Sum by Rankin's trick using `1/h≤X^(−1/16) h^(−3/4)` and `∏_{ℓ≤(log X)²}(1−ℓ^(−3/4))^(−1)≤exp(O(√log X))`, product over primes.

From the larger diagonal transfer to the smaller a subproduct of its small prime occurrences congruent to 1 mod `4R`, leaving fewer than `φ(4R)` such occurrences on the larger side of the **original** split. Indeed among any `φ(4R)` terms the list of partial products including the empty one has a repetition. The new diagonal there still satisfies (1), exceeds `X^(1/4)`, and has `φ(q)/q≫_R 1`: the remaining small factors cost a bounded factor, and the sum of reciprocals of prime divisors above `(log X)²` is `o(1)`. Apply the second estimate of §3 and the same dyadic summation. For R=5, the other unbroken allocations already drop by BYPASS §10 at `p≡1 (120)`.

## 5. The outstanding pointwise question

At an unrestricted global odd minimum `R≥5` with this shape, (2) must fail in both orientations at **every** redistribution (1), including after the transfers in §4. These are simultaneous actual-factor conditions independent of p apart from (1). The rarity of that diagonal set does not show it cannot contain a complementary pair.

**A test at three.** The boundary label `E(6,4)` in [TILT](../z124/TILT.md) §1 is, by reversal, `K(y,(R+1)/2)=2(R+1)y−1`. Thus under §2's hypotheses including (5), rel. Dirichlet GRH, even fixing an allowed b, §2 supplies `≫_{ε,A} H/(φ(D) log² H)` distinct such labels on threes at **one p**, by taking the usable V in (6)–(7); they give distinct y. They need not occur on one pair or be absent from every old rectangle. At `R=3` the labels are `k=8y−1`. For a Type I exit test the actual `L | ((p+k)/4)²` for `4L≡−1 mod k`. Indeed `k<p` here for large n, since `H≤n²`, `n≤log₂ N` (base 2), and y is `O(H)` by §1. With `S=(p+k)/4`, use `d₁=p² L`, `d₂=S²/L`: their product is `(pS)²`, both are `−pS mod k`, and

    4/p = 1/S + 1/((pS+d₁)/k) + 1/((pS+d₂)/k).

Only the middle denominator is a p-multiple. The static ★ test `k|8p+1` is narrower in numerator coverage (it forces C-even ★ in the notation of STATUS). The next question is whether any of the **usable** V over the indices of §2 must give a Type I exit or an unrestricted Type II exit under the extra assumption of global minimality. The quadratic subset estimate is on the old product N, not on these new additive inventories.

**Small control.** The selection hypothesis really matters for (2). At the soluble `62253361` in DIAMOND §5, the two diagonals `47119,47563` of the unbroken three are prime. BYPASS §11's different equal-cost template pays there; (2) misses both orientations. Indeed `U=4gx−r>3g`, `V=4Rgy−s>2Rg` by `Rr=g+C`, `Cs=4Rg+1`, so `q≥6R²g` using `RUV=gq+1`. Here `g=84b−10`, hence `b≤10`. The following tests 12 candidates at each diagonal with no hit (integer arithmetic, one engine):

```sh
(ulimit -v 680000; timeout 12s uv run --offline --no-project python -B - <<'PY'
for q in (47119,47563):
 c=t=0
 for b in range(1,11):
  g=84*b-10
  for V in range((-pow(7,-1,12*g))%(12*g), (g*q+1)//(9*g)+1,12*g):
   t+=1
   c+=(g*q+1)%(3*V)==0
 print(q,t,c)
PY
)
```

This control is not a global-minimum obstruction: the prime has winding one. Ordinary ES remains open.
