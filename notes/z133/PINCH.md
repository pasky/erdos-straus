# PINCH — a constant collision cap or three whole transfers

## §0

Result: For each sufficiently large hard prime p and each allowed `λ,D,v`, after the §1 preparation either **(A)** some `B∈Ω∖V` has `I(B)≥43`, giving three strict whole-debt decreases among unrestricted minima, or **(B)** `I(B)≤42` throughout `Ω∖V`, giving a fraction `≫1/log λ` of Ω as distinct actual first arrivals (5). Here `I(B)` counts (1) with the `f_*` sign when applicable; V is the constant-sign exception in §1. Which case occurs is unknown. The §3.1 fallback avoids the higher-degree input at 115 observations or at one observation plus the exceptional product test (10). §5.1 permits rough B and §5.2 instead permits a planted even divisor.

Label: PROVED relative to Dirichlet GRH and Dedekind ERH (external Lean checks reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2 and [z99 LIT_UPDATE](../z99/LIT_UPDATE.md) §1; unrefereed; deductions not formalized), the classical GRH prime character and prime ideal estimates, Mertens, PNT, reciprocity, CRT, Hensel, Erdős–Turán and [z129 CHARGE](../z129/CHARGE.md) §3. No use of Hughes, INTERSECT, SIDESTEP or a destination bank. Only §3 uses Dedekind ERH and the prime ideal estimate; §3.1 can replace it for the weaker cap. §5.1 also uses the dimension-one linear sieve. No effective onset, priority claim or external review.

Provenance and comparison, not further hypotheses: [SPLICE](SPLICE.md) §§1–3,5 (`bedad8ac1`), [SEED](SEED.md) §§7–8 (`ffd0d67a2`), [SOLID](SOLID.md) §§7–8 (`afa581cb9`), [BACKBANK](BACKBANK.md) §§14–16, [z132 CUT](../z132/CUT.md) §2 and [GRAFT](GRAFT.md) §§1–2 (`2bbeb2119`; its [A](../../data/z133/xreview/REVIEW_GRAFT_OPUS.md) `bdae67bad`, [B](../../data/z133/xreview/REVIEW_GRAFT_OPUSB.md) `becfbf74f`). Sibling and review links resolve on integration. The SEED §8 lock is rederived in §2 and the GRAFT switch rechecked in §5.2; the only internal proof input not reproduced is CHARGE §3.

Scope: Per-level minimum over both types and all lifts and credits. No assertion that a large collision exists or that the diffuse outcome supplies a third move; no payment or ES. The density is in a sparse **union of progressions**, not on the ambient interval. The opening and levels are selected together, never on a prescribed path. The range `λ=log Y≥10¹² t log t`, `t=log L`, `L=log p`, forces `Y≥L^{10¹² log t}`: **super-polylogarithmic**, not CUT's `L^1000`. For example `λ=t²` eventually qualifies.

Review: Internal hostile cross-lab Opus, all **ACCEPT-WITH-FIXES** (scope and presentation).

* At `68462dc2b`, [A](../../data/z133/xreview/REVIEW_PINCH_OPUS.md) `de1c45911` and [B](../../data/z133/xreview/REVIEW_PINCH_OPUSB.md) `838b43afc` checked the base §§1–5 by hand, including the CHARGE interface, donor lock, degree-16 opening, veto and incidence estimates. A replayed identities and one toy tower; B tested six toy tower polynomials, a root count and row identities. The toys do not test the asymptotic directness and size bounds.
* At `edb1d2c5c`, [C](../../data/z133/xreview/REVIEW_PINCH_OPUSC.md) `2f446f2b1` checked the added §§3.1,5.1–5.2 and §0/F1 changes, including row identities, cumulative threshold, rough sieve and parity, with toy replays of the even rows, lifting, reciprocity and square screen. Not a second audit of the base analytic arguments.
* No independent reproof of the external estimates, priority check or re-audit of the edits after review.

Triage: NULL (partial descent and a bound on the complementary case).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|The degree-16 opening uses `ℚ(√−p)≠ℚ(i)`, and the ordinary launch needs a `3 mod 4` split prime for `−p`. Neither holds at an odd unit square. At `p=s²`, m dividing `B²+4gs²` and coprime to `2B` forces `(−g/m)=1`, whereas `m≡7 mod 8` gives `(−g/m)=−1` (§3.1).|
|F2 numerator eight|The coefficient 4, parity of the shifts and exact labels `4H−1` are used; no even-factor condition, no result at 131 or 241 for eight.|
|F3 composites|Prime p enters the norm obstructions, twists and gcds. No prediction at 4545.|
|F4 restricted|Not even an integral solution, much less ★, López or a single-field witness at 409,2521,3361.|

All sampling, also at near-squares, fixes p. We pinch the inverse multiplicity of a **first** arrival, not the last tied divisor of FRONTIER B2. The count is of unpaid minima. Arithmetic at a collision uses only factors of the same shift.

## 1. Statement and order of choices

Let p be prime in `{1,121,169,289,361,529} mod 840`,

    L=log p,   t=log L,    10¹² t log t ≤ λ ≤ L^.01,    Y=exp λ,
    J=2⌊.00005 λ/log λ⌋,    U=exp(.001 J).

In particular `J≥10⁷ t` eventually, `J=o(λ)`. Fix **any** integer `1≤D≤U` and any residue v modulo `2D` represented by an odd integer. No coprimality with D is required. There exist `g∈{1,2}` and a product P of J distinct primes `3 mod 8` in `(λ²⁰,2λ²⁰]`, split for `−pg` and prime to `2D`, with the properties below. Set

    F(B)=B²+4pg,    Ω={Y<B≤2Y : B≡v mod 2D,    P|F(B)}.

Thus `|Ω|∼Y 2^J/(2D P)`, `P≤Y^.003` by size. Take primes q with

    Y U < Pq ≤ Y U²,   q≡7 mod 8,    q|F(B).                         (1)

Section 4 selects at most one exceptional odd squarefree `1<f_*≤2Y` before counting q. If it exists, impose `(f_*/q)=1`. Let `I(B)` count all q satisfying (1) and this sign if imposed, not requiring a launch. Let `I₀(B)` count just those having a prime r with

    L⁸<r≤L¹⁶,    r≡3 mod 8,    r|p+4H²,     H=(Pq+1)/4.              (2)

Each `B∈Ω` with `I₀(B)>0` has a strict whole transfer from a minimum `>B U^.9` to the minimum B (§2). We prove

    ∑_{B∈Ω} I₀(B) ≫ |Ω| J/λ.                                       (3)

Let V consist of B in Ω admitting an odd squarefree `1<f|B`, other than `f_*` if present, with `(f/l)` constant over primes `l|P`. These signs are nonzero since `(P,B)=1`. Off V only `f_*` can give such a constant sign, and it has positive symbol at every counted q. We show

    ∑_{B∈V} I(B) ≤ |Ω| exp(−.02J).                                  (4)

**(A)** If **any** `B∈Ω∖V` has `I(B)≥43`, there are three strict whole transfers at the same p, with four different Type II levels, all minimizing. The ratios exceed `Y⁴`, the final debt lies in `(Y^6.1,2Y^6.1]`. This alternative does **not** end at B. It replaces the opening by an earlier lift and uses three large divisors on the B-shift (§3.1 instead uses four divisors and no opening). In particular it does not count (2) as an extra move on the new path.

**(B)** If `I≤42` throughout `Ω∖V`, then after deleting **any** subset E of Ω of size `o(|Ω|/log λ)`, there remain

    ≫ |Ω|/log λ distinct B∈Ω∖E with I₀(B)>0.                          (5)

Indeed `I≤42` off V, so E costs at most `42|E|` there, and (4) pays for V without a worst-case multiplicity assumption on E. In particular the absence of the chain in (A) implies this cap; the cap itself does not exclude other chains. All constants are absolute. `D,v` are chosen before P; E may depend on all these and on the entire incidence table.

**Changes from the source laws.** In SEED §§7–9 many donor primes supply a long nested chain and a launch via extra unused divisors. We use **three** donor levels, and instead of reserving any primes for that launch we put an iterated square root in a small residue field (§3). This brings the required multiplicity down to a constant. To get (4), make the earlier tag set so large that its sign savings exceed **the entire** size loss for repeated B, not just a cutoff on the multiplicity. For the one possible exceptional character we project q at launch, not B. Finally we spend a positive proportion of the log root entropy on **many** q dyads in (3). This last gain would be lost if the inverse cap applied separately in each dyad. Contrast SOLID §8 (a first moment on a critical factorial law) and BACKBANK §§14–16 (inverse arcs for partial arrivals). Here the first arrow is whole and it is its own quadratic equation that pays for excessive collisions. We give first the arithmetic for both cases.

## 2. Two kinds of receivers

At each direct `0<k<p`, `k≡3 mod 4`, `x=(p+k)/4`, minimize over all positive integers

    T=1 (I) or p (II),     C|x,     k|T+4C u²,
    d=(u,x/C),     credit C d,      debt z=u/d,       V₁=x/(Cd).

Then `(V₁,z)=1`, `k h=V₁+(p/T)d z²` for some positive h, by multiplying by `V₁` and using `4x≡p mod k`, and

    4/p = 1/x + 1/(p h C d) + (p/T) z²/(p C V₁ h).

Debt one suffices. A whole transfer requires the **entire** previous debt to divide the credit of a displayed minimizer at the next level. We do not require cumulative credit or slot retention.

**Ordinary launch.** At (1)–(2) write `m=Pq=4H−1`. We have `m≡7 mod 8` as J is even, so `g|H`. Use the Type II levels, coefficients, roots

    k₀=(p+4H²)/r,      C=1,   u=H,
    k₁=(p+4H²B²/g)/m,  C=g,   u=(H/g)B.

These are integral by (2) and `m|F(B), 4H≡1 mod m`. They are direct by size and residues, and `r x₀=p(r+1)/4+H²`, `x₁=H V′`, `m V′=p+(H/g)B²`. Thus `d₀=(H,x₀)≤(r+1)/4` and `(V′,B)=1`. We have

    (d₀,H/d₀) → (H,B),        H/d₀ > B U^.9,

in (credit,debt) notation by `J≥10⁷t`. All sizes `C u²,x_i/k_i`, debts are `p^o(1)` versus `k_i=p^{1−o(1)}`, with squarefree C and debt above one. Thus both left sides in CHARGE §3 (2) are `p^o(1)` and these are unrestricted minima.

**Three donor levels.** Suppose `B∈Ω∖V` and `I(B)≥43`. The operative property for each odd squarefree `1<f|B` is

    (f/l) constant over primes l|P  ⇒  f=f_* and (f/q)=1 for every counted q.  (6)

When `f_*` is absent, the antecedent never holds.

Set `h=4g`, `v₁=B²`, `A=4h v₁`. Within any 43 of the q take products of 43, 23 and 13 distinct q respectively. To each of the three products adjoin an even subset of P's primes so that the resulting squarefree products `m₁,m₂,m₃` respectively have

    m_i | F(B)=p h+v₁,        −m_i a unit square mod A.                 (7)

Indeed take vectors of Legendre signs on the primes dividing B, as binary vectors. The span of pair sums of tag vectors is realized by even subsets. A nonzero functional annihilating the span corresponds to a squarefree divisor `f>1` with `(l/f)` constant over the tags. By reciprocity this is the antecedent in (6). On the correction vector from an odd product of q's to `−1` this functional takes the multiplicative value `(−1/f)∏(q/f)=∏(f/q)=1`, by reciprocity as `q≡3 mod 4` and then (6). Hence the corrections belong to the span. At 2, `m_i≡7 mod 8`, sufficient; lift at odd primes by Hensel. The tags used for one level need not remain in the other product. All sizes satisfy

    Y^42.87 < m₁ < Y^43.01,   Y^22.93 < m₂ < Y^23.01,
    Y^12.96 < m₃ < Y^13.01.                                          (8)

by (1), `P≤Y^.003`, and `U=Y^o(1)`. Put `f_i(z)=(m_i+z²)/A` (functions, not the divisors f).

We will choose `G₄=y` in `(Y^6.1,2Y^6.1]`, set `G_i=f_i(G_{i+1})` for `i=3,2,1` in order, and use an opening prime `r₀≤2L²⁰`, `r₀≡3 mod 4`, with `r₀|p+4G₁²` (not the ordinary launch prime r). Section 3 gives all this with G's integral and with `G₂,G₃,y` units at A. Then `G_{i+1}²=o(m_i)` by (8) and backward induction: `Y^10.95<G₃<Y^11.02`, `Y^20.92<G₂<Y^21.02`, `Y^40.86<G₁<Y^41.02`. Write `Δ_i=F(B)/m_i`. Use the four Type II rows

    k₀=(p+4G₁²)/r₀,      C=1,       u=G₁,
    k_i=4G_i Δ_i v₁−p,   C=G_i,     u=Δ_i z_i,      z_i=G_{i+1},  i=1,2,3.

The first gives an unrestricted minimum by CHARGE as above, with gcd `d₀≤(r₀+1)/4`. In each other row

    k_i h=v₁+Δ_i z_i²,          m_i k_i=p z_i²+4G_i v₁².

The levels are direct by size and residues, `k_i=p^{1−o(1)}`. Multiplying the first identity by `4G_i Δ_i` verifies the congruence, and `(z_i,v₁)=1` gives the exact gcd `Δ_i`.

**Unrestricted donor lock (SEED §8).** Drop the subscript i on `G,m,z,k`, and set `J′=G v₁²`. For each prime dividing z, (7) and `m=A G−z²` show its valuation in J′ is at most one by squarefreeness and `(z,A)=1`. Take a competitor `x=E c V′`, coefficient E, gcd c, root `c u′`, debt `u′≤z`. Using `p z²≡−4J′ mod k`, the conditions imply

    I: k | z² V′−4J′ c (u′)²,        II: k | V′+c (u′)².

Equality to zero in I would give `Δ_i z²=4v₁ E c² (u′)²` on multiplying by `Ec` and cancelling `Gv₁`. But B is odd by the prescribed class, hence `F(B)` and `Δ_i` are odd, and z is odd since it is a unit at A. Thus `V′≥k/(2z²)` or `c≥k/(8J′ z²)` in both types. In the first range `Ec²≤(x/V′)²≤p^o(1)`; the original I dividend is too small, and in II multiplying by `z²` forces `E c²(u′)² z²=J′` by size, impossible by the valuations. In the second range `E(V′)²≤(x/c)²≤p^o(1)`. Multiply the two congruences by `EV′ z²` and use `x z²≡−J′ mod k`; the dividends become

    I: E(V′)² z⁴+4(J′)²(u′)²,        II: E(V′)² z²−J′ (u′)².

Their magnitudes are smaller than k, excluding I and forcing `z²|J′ (u′)²` in II, hence `z|u′`. This proves the unrestricted lock. Therefore the four minimizing pairs

    (d₀,G₁/d₀) → (G₁Δ₁,G₂) → (G₂Δ₂,G₃) → (G₃Δ₃,y)

have precisely the desired three whole drops: every incoming debt divides the next credit, `d₀≤(r₀+1)/4=Y^o(1)` and even the last ratio exceeds `Y⁴`. Different debts force different levels.

## 3. An opening prime for a threefold preimage

We need `p+4[f₁(f₂(f₃(y)))]²≡0 mod r₀` for some small `r₀≡3 mod 4`. This step has a **higher-degree** GRH cost; merely requesting a prime split in a field that might contain i would not suffice.

Start with `K₀=ℚ(w₀), w₀=√(−p)/2`. Successively put

    w_j²=A w_{j−1}−m_j,     K_j=K_{j−1}(w_j),      j=1,2,3.

Each step doubles the degree, `K_j=ℚ(w_j)` and `i=√−1` is in none of the fields. To prove this claim, let `P₀(X)=X²+p/4` and

    P_j(X)=A^{2^j} P_{j−1}((X²+m_j)/A).

These are monic, of degree `2^{j+1}`. Inductively `P_{j−1}` is the minimal polynomial, and

    Norm_{K_{j−1}/ℚ}(A w_{j−1}−m_j)=P_j(0)=U_j(0)²+p V_j²

with `u=|U_j(0)|≥0`, `v′=V_j>0` integers of size `p^o(1)` for `j=1,2,3`. In fact `P_j(X)=U_j(X)²+p V_j²`, where `U₀=X, V₀=1/2` and

    U_j=A^{2^{j−1}} U_{j−1}((X²+m_j)/A),    V_j=A^{2^{j−1}}V_{j−1}.

The `U_j` are integral since the degree of `U_{j−1}` is `2^{j−1}`. The norm is not a square: otherwise `(√P_j(0)−u)(√P_j(0)+u)=p v′²` with positive integer factors smaller than p. Hence neither the radicand nor its negative is square in `K_{j−1}` (which has even degree). This gives doubling and prevents acquiring i: otherwise the new quadratic extension is obtained by adjoining i and the negative radicand must have been square. The base `K₀` does not contain i. Since `w_{j−1}=(w_j²+m_j)/A`, the assertions about generators and minimal polynomials follow.

Use the classical prime ideal theorem on Dedekind ERH in `K=K₃` and `K(i)` only. Both have bounded degree and discriminants `≤p^{O(1)}`: for K use the monic integral `P₃` of fixed degree and polynomial height, and for `K(i)` use also the relative discriminant dividing the discriminant of `1,i`. In each field the log-weighted count of prime ideals in `(R,2R]`, `R=L²⁰`, with norms rational primes, is

    R + O(√R log²(pR)).

Here one can use the GRH estimate for the ideal von Mangoldt function, subtract prime powers and higher degrees at `O(√R log² R)` by bounded degree, and enlarge the implied constant in the logarithmic error using the discriminant estimates. For odd rational primes, each degree-one prime in K gives two in `K(i)` if the rational prime is 1 mod 4 and none if 3 mod 4 (reduce `X²+1`, discriminant a unit). Conversely each degree-one prime in the extension lies over a degree-one prime. Thus subtraction of half the second count from the first leaves `∼R/2` log weight over `3 mod 4`. Exclude primes dividing A at cost `O(log A)`. At any remaining such prime r₀ the residue field in K gives `w₃ mod r₀` with the required threefold preimage by the recurrence. This proof uses neither unconditional effective Chebotarev in a polylogarithmic interval nor general Artin holomorphy.

Independently, to obtain integral G's choose a unit root `G₂²≡−m₁ mod A`. Next solve `G₃²≡A G₂−m₂ mod A²`, then `y²≡A G₃−m₃ mod A³`. At odd primes (7) gives unit roots and Hensel applies; at 2 the right sides are `1 mod 8`, hence have roots at every required precision. Each backwards division by A loses at most one A-adic digit. Thus a single class mod `A³` suffices. Combine with `y≡w₃ mod r₀`. Since `r₀A³=Y^{6+o(1)}`, the desired interval contains representatives. This yields §2's four rows using no unused q.

### 3.1. Without the prime ideal estimate; a cumulative test

In the following variant keep §1 through (4) and replace `43,42` in the collision test and deduction by `115,114`, and `6.1` by `8.1` in the final interval. Use **four** donor levels, with no preceding row at r₀. Indeed take 115, 59, 31 and 17 q's respectively (again one set may contain the next) with the same tag corrections (7). For the four sizes `b_i` in this list,

    Y^(.997 b_i) < m_i < Y^(b_i+.01).

Start with `G₂²≡−m₁ mod A`, and prescribe `G_{i+1}²≡A G_i−m_i mod A^i` for `i=2,3,4` as in §3. Take `G₅=y` in `(Y^8.1,2Y^8.1]` in the resulting class modulo `A⁴=Y^{8+o(1)}`. Reconstruct `G_i=f_i(G_{i+1})` downwards. Since `.997·17>16.2` and `.997 b_i>2(b_{i+1}−1.98)` at `i=1,2,3`, we have `G_{i+1}²=o(m_i)`, `m_i/A<G_i<2m_i/A`. The same elementary lock yields the four minimizing pairs `(G_i Δ_i,G_{i+1})` in order. This again has three whole decreases by factors `>Y⁴`. No number-field input is needed given (7).

Even without 115 q's, **one** observation at any `B∈Ω∖V` suffices for the same conclusion if

    ∏_{l|F(B), l prime, l≤Y²} l > Y^200.                            (10)

In fact keep one observed q, and from this product remove q and every tag. Partition the remaining primes by class modulo 8 and, when `f_*|B`, by the sign `(f_*/l)` (skip this if no exception). There are at most eight classes, with no zero sign since the odd part of `F(B)` is prime to B. Pair primes within each class, losing at most `Y^16` from unpaired primes. Each pair product is at most `Y⁴`, equals 1 modulo 8 and gives a square in the possible exceptional sign. Starting at the single q, multiply in pair products until first reaching exponent 17, then 39, 83 and 171, with exponents measured to base Y. This is possible by (10). At each stopping point independently correct by the even tags as in (7): the possible functional at `f_*` annihilates each pair by reciprocity and parity, so it still costs no correction. The four products in reverse order satisfy `Y^{b_i}≤m_i<Y^{b_i+4.01}` for `b_i=171,83,39,17`. Now `b_i>2(b_{i+1}+2.02)` at the first three indices and `17>16.2`; the same four-row calculation applies. Thus in the absence of this chain even the distinct-prime product through Y² is bounded by `Y^200` on **all** the surviving ordinary arrivals off V. This cumulative condition requires no other prime to be in the q dyads.

**Scale warning (Assessment).** (10) constrains only an extreme tail in the usual local model: summing log weights at heuristic frequencies `(1+(−pg/l))/l` through Y² suggests a scale around `2λ`, not the required `200λ`; the planted P itself contributes `∼.002λ`. This is not a mean estimate on Ω: large primes in that sum exceed the progression lengths. Likewise neither the 43 nor the 115 threshold should be read as typical from a launch count of scale `J/λ=o(1)` per B.

For the square screen of this variant, if p is replaced by an odd square, `m|B²+4pg` prime to `2B` forces `(−g/m)=1` by Jacobi symbols (any common prime of m with the square root would divide B). But (7) forces `m≡7 mod 8`, giving `(−g/m)=−1` for either g. As before all inputs used for existence and the locks are asserted only at primes.

## 4. Paying for the possible sign veto

In the class `3 mod 8` of primes in `(λ²⁰,2λ²⁰]`, choose g so that at least half the class is split for `−pg` (exactly one g works at each prime). Remove the prime factors of `2D`, at most `O(J)` primes, from this subpool. Its relative size c in the full class is `≥1/2−o(1)` by PNT. For all odd squarefree `1<f≤2Y` the functions `(f/l)` of the class prime l have mean `o(1)` in the full class and pairwise inner products `o(1)` for distinct f, uniformly. Indeed distinct f give a nonsquare product; twists by characters at 8 retain odd ramification. The classical Dirichlet GRH log-weighted prime character error `O(λ¹⁰ log²(Y λ))` here is negligible by partial summation; any missing primes of the imprimitive characters cost `O(log Y)` in log weights. This bound is for the **auxiliary** characters, not the twist at p.

At most one f has mean of absolute value `>.9` on the subpool. Otherwise project its indicator minus c onto the two functions at those f. The squared projections (squared inner products in normalized counting measure) sum to at least `2(.9c−o(1))²` against at most `(1+o(1)) c(1−c)` by the two-vector Gram bound, a contradiction. Call the possible exception `f_*`. If present, require `(f_*/q)=1` in (1). Choose J independent primes in the subpool. For every other f the chance that all signs agree and are nonzero is at most `2(.95)^J`. Repetition costs `o(1)` by the pool size. Thus by summing with weights `1/f` and Markov we may fix distinct tags so that

    ∑_{f∈𝒞, f≤√(2Y)} 1/f  ≤ exp(−.04J),                              (9)

where 𝒞 consists only of odd squarefree `f>1` different from `f_*` with constant nonzero sign on the tags; here `log λ=o(J)`.

Let V be those B in Ω with any odd squarefree `1<f|B` different from `f_*` with constant tag sign. For the upper count discard the progression mod `2D` but keep `P|F(B)`. For `f≤√(2Y)` the `2^J` classes mod P each admit `O(Y/(P f))` multiples since `(f,P)=1`, `P f=o(Y)`. Sum (9). Otherwise put `e=B/f≤√(2Y)`. Fixing e and the common sign specifies `(B/l)` at every prime l of P. The two opposite unit roots at l have opposite signs as `l≡3 mod 4`; hence at most **two** classes mod P are possible per e. Counting their multiples of e costs `O(Y/(P e))`, summed to `O(λ Y/P)`. We conclude

    |V|/|Ω| ≪ D (exp(−.04J)+λ 2^(−J)).

Since each `I(B)≪L/λ` by (1) and `F(B)≤9p`, this proves (4) by `D≤U, J≥10⁷ t`. For every remaining B the property (6) holds. This is a relative estimate for the whole union of root classes, not for individual root orientations on P.

## 5. Counting the first incidences on exactly Ω

First impose on q just its interval in (1), the class `7 mod 8`, splitting for `−pg`, and the one possible extra sign. The last two twists are independent after projection at 8, since p is not a prime factor of `f_*` and that odd squarefree integer is nontrivial. On every full dyad `(Q,2Q]` in the interval, `Q≥Y^.997` and `Q=Y^{1+o(1)}/P` in the sense `log(QP)/λ→1`. The Dirichlet GRH prime estimate gives `≫Q/λ` primes in this pool. It gives relative equidistribution on units modulo each modulus `N≤Y^.01` prime to `2p f_*` (omit the last factor if absent). We only use ordinary counts on units, with primes dividing N removed. Indeed the log-weighted main term per class is `≫Q/φ(N)` and the error `O(√Q L²)` is negligible uniformly, also after partial summation. Primes dividing the possible `f_*` or N can cost at most `O(λ)` in log weight.

A positive fraction of the pool on **each** dyad satisfies (2). Take the primes r in its range and class split for `−p`, excluding divisors of `P f_*`. Their reciprocal sum is `≫1` by the same GRH estimate on dyads (`O(√R L²)` error at scale `R≥L⁸`), since the excluded primes have log product `O(λ)` with `λ≤L^.01`. For each such r a unit condition on q modulo r suffices: `Pq≡−1±2√(−p) mod r`, choosing a nonzero orientation. Its probability is `≫1/r`, and at two distinct r the joint upper bound is `O(1/(rr′))` since `L³²≤Y^.01` eventually. Cauchy and Mertens prove the positive fraction. We did not require a prescribed gcd in this ordinary launch.

For the remaining root estimate use the full dyadic pool **before** imposing (2). It may not be equidistributed on units modulo P if `f_*` shares primes with P. But its point probabilities on those units are at most `(2+o(1))/φ(P)` by removing the extra sign and using relative equidistribution without it. At each q take uniform independent root signs for `F(B)≡0 mod Pq`. Write `B=v₀+2D j`, `0≤v₀<2D` representing v. The inverse of `2D` exists modulo `Pq`. For any positive integer frequency `a≤exp(.03J)` the absolute Fourier coefficient on `j/(Pq) mod 1` is bounded by

    ∏_{l|P prime} |cos(2π a z_l (2D q P/l)⁻¹/l)|,

using any one unit root `z_l` at l, modular inverses taken at l and dropping the q factor of the cosine product. At most `O(J/log λ)=o(J)` primes l divide a. In the complete unit model for q modulo P the inverses are independent uniform units, with mean squared cosine at most `1/2` at each other prime by the geometric series. The average absolute bound on the actual pool is therefore `≤exp(−.33J)`. By Markov at `exp(−.1J)`, union over a, and Erdős–Turán, all but an `o(1)` fraction of q have discrepancy `O(exp(−.03J))`. Consequently a positive fraction satisfy both this and (2). The j-interval for `Y<B≤2Y` has normalized length `Y/(2D Pq)≥1/(2U³)` and lies within one turn. We obtain `≫2^J Y/(D Pq)` distinct B per such q, each in Ω. This proves a lower bound `≫|Ω|/λ` per full dyad. Summing over `≫J` disjoint full dyads proves (3). All errors are uniform in the dyad and no q is counted twice.

### 5.1. Rough variant, with an earlier product excluded

Suppose `(v,2D)=1`. Given beforehand **any** positive `P_*≤Y^10` (optionally multiplied by up to U further primes all `>Y^.25`) and `λ⁴≤Z≤exp(.00001J)`, one may require

    (Pq,P_*)=1,    Ω′={B∈Ω : (B,P_*)=1,  all prime factors of B exceed Z}.

Use Ω′ everywhere in (3)–(5) and in the collision test, with the original cap or §3.1. At `D=1`, `Y=X²`, one may copy the cutoff `Z=exp(w^1.1)`, `w=log log X`, of [DIRECT](DIRECT.md). But here `log X=λ/2≥5·10¹¹ t log t`: **DIRECT's actual `X=L^1000` is out of range**. The optional large primes allow avoiding even `⌈exp(w⁴)⌉` distinct primes `>X^.9` plus common tags `≤Y^10` in product, if given. This size is modeled on [SEED](SEED.md) §1 use 2 (`ffd0d67a2`), not DIRECT's `⌈exp(w^1.2)⌉`. Neither bank is supplied at the adjusted X by this comparison.

**Proof.** Exclude prime factors of `P_*` in the tag pool before choosing g and testing means, or just after choosing g as in §4; `O(λ)` deleted primes do not affect its relative size condition, and the optional large primes exceed the tag dyad. Exclude these factors among q as well, at negligible cost `O(λ(1+U))` in log weights per dyad. With

    ρ=∏_{l≤Z, l prime, l∤2DP}(1−1/l) ≫ 1/log Z,

we have `|Ω′|≍ρ |Ω|`. Indeed on any of the classes modulo `2DP` the usual linear sieve at level `Z^10`, densities `1/l` and individual errors `O(1)` gives both bounds before the extra avoidance. Primes of `2DP` cannot divide B; the dimension bound with Mertens is uniform on deleting primes. A prime `l>Z` of `P_*` removes at most `O(Y/(2DP l)+1)` per class. These losses are negligible even after summing over `O(λ)` primes since `Z≥λ⁴`, and over U optional primes since `U=Y^o(1)` and these exceed `Y^.25`. Thus (4) still holds with Ω′ by the slack in `D (L/λ)(exp(−.04J)+λ 2^(−J))`.

For the incidence lower bound work before imposing (2), as in §5. For each squarefree `d≤Z^10` supported on the sieve primes, combine `d|B` and the class `v mod 2D` into one class modulo `2D d`. The estimate in §5 applies to this modulus in place of `2D`: it is prime to `Pq` and changes the inverse at each tag by a unit factor only. Use also each individual `d=l>Z` prime dividing `P_*`; if `l|2D` the exclusion is automatic. In this last use the modulus need not be small: the integer interval for the quotient j is read as a cyclic arc, with its exact real endpoints. Its length on the circle is still `Y/(2D d Pq)`; only an **upper** bound is needed there. Union over these `≤Z^10+O(λ)+U` tests retains the simultaneous discrepancy `O(exp(−.03J))` off an `o(1)` fraction in the dyadic pool, by the Markov and frequency estimates of §5. On each remaining q the number of roots with `d|B` is therefore

    2^{J+1} (Y/(2D d Pq) + O(exp(−.03J))).

Here each orientation vector contributes at most one integer since the interval is shorter than one turn; the count is of actual B. The total remainders after summing to the sieve level and over the extra primes are `o(2^J ρ/U³)`. Apply the same lower sieve and subtract the extra prime exclusions as above. This gives `≫ρ 2^J Y/(D Pq)` surviving B per retained q, compatible with the positive fraction passing (2). The dyad sum proves (3) on Ω′ and the previous deduction gives (5). ∎

### 5.2. Even arrivals, by the GRAFT switch

Separately from §5.1, the §1 result including (3)–(5) and the fallback §3.1 holds with **`8|2D, v≡0 mod 8` instead of v odd**. Thus `B` may be required to carry a common even bank, for example by taking `v=0`. The collision arithmetic now uses [GRAFT](GRAFT.md) §§1–2 at `2bbeb2119`. Here are all changes.

* Keep the polynomial `F(B)=B²+4pg` and all tests on q and P, but in §2 use `h=1`, `v₁=B²/(4g)`, `A=4v₁` (a multiple of 16), `Δ_i=(p+v₁)/m_i`. Each tag and q is odd and divides `p+v₁=F(B)/(4g)`, which is odd and prime to `v₁`. This replaces the equality `F(B)=p h+v₁` in (7) by `F(B)/(4g)=p h+v₁`. Use vectors on the **odd** primes of B, and odd squarefree f only in (6). The criterion at 2 is unchanged. For (10), remove also the factor 2 before pairing; `200−16−1.01−.003>171` leaves slack even after this constant loss. The remaining odd primes of `F(B)` are prime to B. In the square screen of §3.1 use the original `m|B²+4pg`.
* `A≍Y²` and the identities `m_i=A G_i−z_i²`, `m_i k_i=p z_i²+4G_i v₁²`, `k_i h=v₁+Δ_i z_i²` hold just as before. Oddness of `Δ_i z_i²` still excludes zero in the Type I test. Thus all the growth, lifting, opening and lock arguments survive with the same exponents. The ordinary launch with `m=Pq` needs no oddness of B: `(V′,B)=1` still follows from `mV′=p+(H/g)B²`.
* The full Ω count in §4 already used only odd f; the complement e may be even since P is odd. The root rescaling in §5 uses any residue v. No density statement is obtained outside this new union Ω, and in particular this is a choice of new launch **before** drawing the multiplicities, not a transfer from a given rich b at `X=L^1000` or with different tags. At `λ=t²` one may take `D=4D₀² E₀` for any products with `log(D₀ E₀)=o(t²/log t)`, for instance the D and E sizes in GRAFT §1 using `w=log λ`; then `v=0` gives `4gD₀² E₀|B` for either g.

## 6. The open part of the meet

In the low-multiplicity outcome, a sufficient input for three moves is now that, on this prepared union Ω, all but `o(|Ω|/log λ)` B admit **two** further strict whole transfers beginning with credit a multiple of B at the first new level. The ordinary launch can then be imposed by (5); the exceptional set may depend on the preparation. We have no such input. In particular with `λ=t²` the preparation costs `log P∼.002λ`, much more than the polylogarithmic-in-λ log progression budget of CUT. Nor is the set in (5) dense in `(Y,2Y]`: dropping the congruence before using an absolute bound on bad receivers would have to pay `D P/2^J`. The extra first-arrow density versus a single dyad and the constant cap do not remove either loss.

For an integral payment on a new level the identity in §2 would require an actual budget match (e.g. debt one). The large q's here certify the three moves **if** bunched together; in the other case they need not even co-occur. We neither force that bunching nor get a Type I or II discharge at the terminal label.
