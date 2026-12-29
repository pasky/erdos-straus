# CUBE — turning a sign cube into a paid divisor and a small floor

## §0

Result (§§1–5): At every sufficiently large prime `p≡1 (24)`, one short label k gives `≥exp(.6n)=p^{o(1)}` roots per test with a planted common divisor `Y/3<D≤Y` of the root and its budget. Here `n∼ε log p/(400 log log p)`, `log Y=10⁻⁵n/s₀`, `Z=Y^1000`. The moving floor at `(p+k)/4` has `D|e` but no smallness guarantee. After transposition (3) gives `D|e`, `0≤e≤U/Y²` and `e/u≤2/Y`: exponential saving in n, **subpower** in p. The cofactors specified in §1 are squarefree with all primes `>Z`.

Label: PROVED relative to Burgess for a prime modulus, Mertens, Brun–Titchmarsh (BT), Linnik, PNT including fixed progressions, quadratic reciprocity, Erdős–Turán and the lower fundamental lemma of sieve theory in dimension at most two. No GRH. Effective in principle but no numerical onset or external priority claim. The scales are astronomical: even with `ε=.01` as a limiting example and `s₀=100`, `Y≥2` needs `log p` of order `10¹³`; below that the planted divisor can be 1.

Scope: One prescribed p in §§1–5. The many prime factors are in the **label**, not required in the denominator. The two sides can use different squarefree coefficients and different root signs. Only `D=p^{o(1)}` is guaranteed paid, with `log D/log u→0`; the remaining test concerns `r=u/D≥p^{δ−o(1)}` and the absolute error allowance in (2) is still `≥p^{δ−o(1)}`. Filtering roots for `D|u` costs a factor D in the main count, not a net gain of D towards zero. **Not** linked cap one or ES.

Result (§6, dyads `P<p≤2P`): Either static wing with nonzero error admits any completion at its indicated denominator on at most `P^{.830+o(1)}` inputs, without requiring richness of x or k. For the rich labels of §1, static zero (equivalently price one) and moving Type II payment together cost `≤P^{1−c_ε+o(1)}` inputs for some `c_ε>0`. The exclusion for arbitrary moving completions from the planted power alone is subpower. PROVED rel. Mertens, Stirling, the divisor bound and [SCARCITY §§1–2,4.2](SCARCITY.md) at `35f2d156f` (including [EXTREME §1](../z80/EXTREME.md) for the subpower exclusion); the director's adaptation for the other rounding is written out in §6.

Review: Cross-lab Opus, all ACCEPT-WITH-FIXES. At `82116a9dc`, [A](../../data/z128/xreview/REVIEW_CUBE_OPUS.md) `fdb12e095`, [B](../../data/z128/xreview/REVIEW_CUBE_OPUSB.md) `ba3f20a90`, [C](../../data/z128/xreview/REVIEW_CUBE_OPUSC.md) `f7ede8b43` and [D](../../data/z128/xreview/REVIEW_CUBE_OPUSD.md) `852fc2fc5` checked §§1–6 by hand, including the circuit/character alternative, twisted mass, sieve, square tails and original static-zero count. Toy checks: A 612 circuits, 1,810 states and Fourier; B sign identities and all roots in 12 toy constructions; C 25,120 states and 200 Fourier cubes; D 207 static nonnegative, 1,561 negative and 182 moving states plus Fourier. At `a3ec0c91f`, [E](../../data/z128/xreview/REVIEW_CUBE_OPUSE.md) `4fe8a725d` checked the change to variable `s₀`, the `X₊` exclusion line by line and the fresh-cut identity, with wider hand checks except §3 multiplicativity and §4's pattern-cost detail; replayed 3,163 `X₊`, 1,176 compact states and 386 fresh-cut hits. No asymptotic or onset tests, independent proofs of black-box inputs or priority checks. Fixes applied; later edits including the moving exclusions and `e>0` extension not independently re-audited.

Triage: NULL (positive partial-payment mechanism, not a STATUS record); §6 BARRIER-SCOPED (merge with SCARCITY)

STATUS delta: none

|Screen|Where|
|---|---|
|F1 odd squares|The sign construction forces `(p/k)=−1`; impossible at a coprime odd square.|
|F2 numerator eight|The transposition uses `4Gu²` with 4 a square and `k≡−1 mod 4G`; no assertion at 131, 241, or on C-even hits.|
|F3 composites|Prime p throughout, including Burgess on a translate. No claim at 4545.|
|F4 restricted|Neither floor is shown to vanish. Even `J=1` below would ask for a restricted hit at zero; no such prediction at the ★ zeros, 2521 or 3361.|

**Prior and screen.** The moving test retains [BANK §8](../z127/BANK.md)'s original budget at the very label used as a secondary in [REMDESC §1](../z116/REMDESC.md) on the transposed test. This gives simultaneous partial states, not a deduction from one to the other. The Fourier product and discrepancy device in §5 are from [JOINT §18](../z90/JOINT.md); (4) at `G=J=1` is its R3a identity with `A=k,d=T`. JOINT used Dirichlet GRH in the selection. Here a fixed-pattern S and one varying prime suffice, with the label sign forced by a finite-group alternative and Burgess; we use the varying prime again to remove large squares. We allow G,J and a price interval starting at 1, but do not recover JOINT's coefficient range up to `p^{.2+o(1)}`, sign on the cut, primitive-order corrections or level count. No finite menu, pooling private factors, or inference from a generated subgroup. [SCARCITY §4](SCARCITY.md) at `35f2d156f` assumes many distinct primes in `(p+k)/4`; this is not our hypothesis. All SCARCITY and review links here refer to the cited commits on the main or review branches, not to this lane's base.

## 1. Simultaneous statement

Write `L=log p`, `θ=1/(4√exp(1))`, `0<ε<.01`; e below is a floor error. We use `p≡1 (24)` only through `p≡1 (4)` and `(3/p)=1`. Fix an absolute `s₀≥100` sufficiently large for the lower fundamental lemma in §5 and put

    δ=ε/20,   n=⌊δ L/(20 log L)⌋,   Z=exp(.01n/s₀),   Y=Z^.001.

Let `D_s,D_m` be respectively the largest powers of 2 and 3 not exceeding `Y=p^{Θ(ε/log log p)}`. There is a squarefree `p^δ≤k≤p^(θ+ε)`, `k≡3 mod 4`, `(p/k)=−1`, `n+2≤ω(k)≤n+4`, and squarefree `G_s,G_m≤L^o(1)` with the following properties. In both tests u is an actual positive integer with

    4Gu²≡−p mod k,      0<u<k/2,       T=(p+4Gu²)/k.                  (1)

* **Moving**, `G=G_m`, `D=D_m`. At `x=(p+k)/4`, `GD|x` even if `3|G_m`, since the modulus `D_mF_m` in (5) contains `3D_m`. For at least `exp(.6n)` different u in `k/4<u<k/3`, `u=D r` with r squarefree and all its prime factors above Z. Thus D divides the compact floor error `e` of BANK §8: `e` is the least nonnegative residue of `(T+1)/(4G)` modulo u. Indeed `x/G=k(T+1)/(4G)−u²` and `(k,u)=1`. Here `T+1` is divisible by `4G` since `k(T+1)=4(x+Gu²)`; this identity also verifies the floor formula.
* **Static then transposed**, `G=G_s`, `D=D_s`. Now `U=(k+1)/(4G)` is integral and divisible by D. For **each** `1≤J≤Y` coprime to k there are at least `exp(.6n)` different u with

      u=D r,   0≤e=U−Ju≤U/Y²,   r and |1−4Ge| squarefree,              (2)
      every prime in these two numbers above Z.

  Put `X=(p+T)/4`, `v=JT−u`. Then

      X/G=UT−u²=uv+Te,       0≤e≤2u/Y,       D|e,    D|X/G.          (3)

  In particular this is an actual [REMDESC §1](../z116/REMDESC.md) Type II state, `0<u<T/2<v`, with `J=⌊U/u⌋`. Its secondary label `(p+4Gu²)/T` is precisely k. Here and on the moving side `T∼p/k≫k`, since `Gk²=o(p)`. The T's for distinct u are distinct. To pass from (2) to (3) use `J≤Y` and `U≤Ju/(1−Y^(−2))`.
* **Other side of the same rounding**, same k,G,D,J as in (2), a separate `exp(.6n)` choices satisfying (2) with `−U/Y²≤e≤0` instead. For `h=1−4Ge`, `v=JT−u`, the different denominator `X₊=Guv` has

      4X₊−p=hT,     1≤h≤1+(k+1)/Y²,     u+v=JT.                    (4)

  Thus u and v divide `X₊` and are opposite modulo the cut T (a divisor of the full modulus `hT`). This pair pays, meaning `hT|u+v`, iff `h=1` since `(h,J)=1`. On both wings `h=1−4Ge≡1 mod 4G` and `h=1 ⇔ e=0`; at `e>0`, `h<0` so `Guv<p/4` is not a denominator. At `e<0` this is a cut assertion, **not** a compact nonnegative state.

In particular the remaining r and the absolute prices `|1−4Ge|` in (2) each have `O_ε(log log p)` prime factors. The exact test in (3) is `r|U/D`; at these nonnegative floors this is equivalent to `e=0`. There is no claim of independence of r and the budget.

## 2. Two disjoint sign alphabets

Put `B=(log log L)²`. Split the primes through B alternately into two lists, 2 in the static list and 3 in the moving one. Write `F_i` for their products (`i=s,m`), so `F_s F_m=L^o(1)`. Our congruence target z modulo `M=4D_s D_m F_s F_m` is

    z≡−1 mod 4D_s F_s,        z≡−p mod D_m F_m.                     (5)

This is a unit. On the static side allow each squarefree product of the static letters as G; on the moving side use only products with `(G/p)=1`. These choices form vector spaces over the binary field (multiply modulo squares). Let `v_i(a)` be the linear functional on the respective space giving the Jacobi sign `(G/a)`, with − encoded as 1, for odd a prime to M. These are functions on the units A modulo M by reciprocity. Together they map A **onto** the two dual spaces: fix `a≡1 mod 4`, choose its lift mod 8 and each odd Legendre digit independently, then restrict to the indicated subspaces. Also `v_i(z)=0` on both sides: the characters are even, and on the odd moving list `(G/z)=(G/p)` by (5) and reciprocity.

Choose n distinct primes `s_j` in `[L²,2L²]`, all `5 mod 24`, with common values of `(p/s_j)` and of both `v_i(s_j)=w_i`. This follows by pigeonholing the fixed-AP PNT over at most `2^(1+π(B))=L^o(1)` patterns. Each w is nonzero: test 2 and 3 respectively (`(3/p)=1`). Put `S=∏ s_j≤p^(.11δ)` for large p. Let `π_i` be the quotient of `v_i` by the line spanned by `w_i`, with values in `W_i`. Both dimensions grow.

**Circuit rule.** Seek `k=S t₁⋯t_j≡z mod M` with distinct additional primes off S and with `(p/k)=−1`. It suffices that, in *each* projection, the first `j−1` vectors `π_i(t)` be independent and the last their sum (automatic from the total class). Indeed on the original dual space prescribe the values of G at w and at the first `j−1` vectors `v_i(t)` to give

    (G/l)=(−p/l)     for each prime l|k.                             (6)

Those functionals are independent, repeated S conditions agree, and the final one follows since `v_i(k)=0` and `(−p/k)=(−1/k)(p/k)=1` by the required negative p-sign. This works separately for each i, providing both square roots in (1). We will use `2≤j≤4`.

## 3. Producing the circuit, with one large variable prime

We prove that k and the two G's can be chosen as follows, **before** selecting the root signs:

    k=m λ,     λ∈ℋ primes in [H,2H],     |ℋ|≥H/Y⁴,
    H≥p^δ,     S|m,      m≤H^.4,       k≤p^(θ+ε),                    (7)

where m and both G's are fixed throughout ℋ, and `(p/k)=−1`, (5), (6) hold. We cannot simply prescribe the class of λ modulo M and its sign at p together: this would require information modulo pM at a scale far below p. The alternative below avoids that step. Here a,b,c denote classes in A.

For every `a∈A` with both projections nonzero choose one prime `t_a≡a mod M` by Linnik, `t_a≤M^O(1)=p^o(1)`. It cannot divide S. Put `f(a)=(p/t_a)`. First take trial primes λ in `[p^(4δ),2p^(4δ)]`. On picking the most frequent pair of **nonzero** projections `α_i=π_i(λ)` we have `≥p^(4δ)/L^(1+o(1))` choices. Indeed classes with either projection zero have proportion o(1) and are negligible by BT at modulus M; then pigeonhole. Write `τ_i` for `π_i` further projected modulo the line of `α_i`.

**Alternative.** Suppose some `a,b∈A` with `τ_i(a),τ_i(b)` independent for each i satisfy `f(ab)≠f(a)f(b)`. Put `c=z/(S λ a b)` in A. We can complete `S λ` by either `t_a t_b t_c` or `t_{ab} t_c`. All projections used are nonzero and both lists, with λ first, are circuits by independence modulo the α lines. Exactly one product has the required p-sign. Keep a single class of λ modulo M and a single sign `(p/λ)` by pigeonhole. There are enough for (7) since `M≤Y^(2+o(1))`; the additional primes and the functionals and signs determining both G's are now fixed. Here and below the small completing primes are distinct by independence of their projected vectors whenever there is more than one, and λ exceeds all of them.

Otherwise f agrees with a character χ of A on `𝒟={a:τ_s(a),τ_m(a) both nonzero}`. To see this, for `z′∈A` compare `f(z′a)/f(a)` for all `a,z′a∈𝒟`. Given two such a choose b with each `τ_i(b)` avoiding zero, `τ_i(z′)` and the corresponding projections of both a's and both `z′a`'s. Joint surjectivity and large dimension permit this. For either a,

    f(z′a) f(b) = f(z′ab) = f(z′b) f(a)

by the no-flip hypothesis. The common quotient defines χ. Multiplicativity follows by telescoping at an a with `a,z′a,z″z′a∈𝒟`, available in the same way. On `z′∈𝒟` choose a with independent images from z′ in both further quotients to get `χ(z′)=f(z′)`.

In this character case put `σ(q)=(p/q)χ(q)` on primes off M and p. We need one or two primes in 𝒟 with product of σ signs equal to

    −(p/S) χ(z/S).                                                   (8)

For two, insist their τ images are independent on both sides. Indeed for their product P use the single additional prime `t_{z/(SP)}`: its class lies in 𝒟. This gives `(p/k)=−1` by (8), and the circuit rule applies. A prime of P cannot be in S, and in the two-prime case the completing prime has distinct projections from both.

If (8) is negative, §4 gives reciprocal mass bounded below for negative primes in 𝒟 up to `p^(θ+ε/2)`. If at least half the lower bound is above `p^δ`, some dyad there supplies `≫_ε H/L` choices for λ alone (start the grid at `p^δ`). Otherwise fix one negative q in 𝒟 at most `p^δ`. If (8) is positive, try instead primes in 𝒟 in `[p^δ,2p^δ]`: use λ alone if at least half are positive, and otherwise fix a negative q there. These dyads contain `≫ H/L` primes in 𝒟 by PNT and BT. In either fixed-q case, take λ in `[p^(4δ),2p^(4δ)]` with τ vectors independent from q in both further quotients. Again BT removes only o(1) of the primes. Keep the more frequent σ sign; use λ alone if correct, qλ otherwise. Finally retain a single λ class modulo M and a single p-sign. This gives (7), since a fixed q costs at most `2p^δ` only at `H=p^(4δ)`; the remaining factors of m are S and a bounded number of `p^o(1)` primes. This finishes the alternative.

## 4. Twisted negative prime supply

This version of [LEAST §2](../z127/LEAST.md) must avoid two small projected spaces even if the first negative prime is tiny. Any sign character χ in §3 factors through `8F_s F_m=L^o(1)` since at odd prime powers the kernel of reduction modulo the prime has odd order, and at powers of 2 every unit congruent to 1 modulo 8 is a square. Take `y=p^(θ+ε/2)` and `V=p^(1/4+ξ)` with `1<log V/log y<√exp(1)` for fixed small ξ. On integers prime to M the negative signs of `(a/p)χ(a)` through V have count `(1/2+o(1))Vφ(M)/M` by Burgess on the translates obtained by splitting into allowed classes modulo `8F_s F_m`. Those with some prime factor greater than y cost at most

    V φ(M)/M · (log(log V/log y)+o(1)) + O(2^π(B) π(V))

by counting the unit cofactor by inclusion-exclusion and using Mertens. The error is negligible. Each remaining negative has some negative prime q off M through y; the number of its unit multiples is at most `Vφ(M)/(qM)+O(2^π(B))`. By reciprocity this proves `Σ_{q≤y,σ(q)=−1}1/q≫_ε 1` over primes off M.

For each i, failure of membership in 𝒟 on that side confines the full list of raw signs `(b/q)` on primes b of its alphabet to at most eight patterns (one possible dimension lost to the restriction on G, two to the projections). To see the reciprocal cost is o(1), use dyads `[Q,2Q]` starting at B, and just the letters up to `R=min(B,(log Q)/10)`. Modulo 8 times the product of those odd letters, a modulus `≤√Q` eventually by PNT, the proportion is `O(2^(−π(R)/2))` by independence and the alternating lists. BT bounds the dyadic reciprocal cost by this quantity times `O(1/log Q)`. Before R reaches B the sum is the tail of a convergent series, by PNT. Afterwards it costs `O(2^(−π(B)/2) log L)=o(1)`. All smaller primes divide M. This proves §3's assertion.

## 5. Sieve on the actual root signs and a large-square switch

Use (7). At each k and for each G fix any signs of the roots of (1) at primes outside S. The `2^n` remaining sign choices give distinct u modulo k. For all but `o(|ℋ|)` primes λ simultaneously on both sides, the points

    ((u−a)/b mod k) / k,      b≤exp(.02n),    (b,k)=1,

have discrepancy `O(exp(−.02n))` uniformly in the integer shift a. Here division is modular. Indeed, at frequency `1≤j≤exp(.02n)` the absolute Fourier coefficient is

    ∏_{s|S prime} |cos(2π j z_s · (b k/s)⁻¹ /s)|,

where `z_s` is a fixed root at s and the inverse is modulo s. The formula follows by expanding u by CRT; shifts and the other roots give a unit phase. For uniform λ among units modulo S the factors average independently. At each `s∤j` the second moment is at most 1/2 by additive orthogonality (all primes are odd), so the first absolute moment is at most `1/√2` by Cauchy–Schwarz. Only `o(n)` primes can divide j. Thus the product mean is `≤exp(−.33n)` eventually. Bounding the number of λ per class by `1+H/S` and using `S≤H` and (7) costs `O(Y⁴)` in the mean. Markov at `exp(−.1n)`, a union over j,b and both sides, then Erdős–Turán prove the claim.

Use the moving interval `k/4<u<k/3` and the two static intervals in §1. On either side require `D|u` and write `u=D r`. Sieve out primes through Z from r and, on either static interval, also from `h=4GJu−k`. Primes of k are already excluded since u and J are units there. At any remaining prime w the forbidden classes of r are one or two: zero, and on the static side the distinct class `k/(4GJD)` if the coefficient is a unit. Thus there is just one at 2. For squarefree `d≤exp(.01n)` supported on sieving primes the joint forbidden conditions cost a fraction

    ρ(d) · ( |I|/(D d k) + O(exp(−.02n)) )

of the cube, where I is the u-interval and ρ is multiplicative with the indicated local counts. Each class specifies `u≡a mod Dd`. As `I⊂(0,k)` this and `u∈I` are equivalent to the modular quotient for `b=Dd≤exp(.02n)` lying after normalization in the arc `(I−a)/(Ddk)` modulo 1. The sum of the errors is `≪exp(−.01n)(1+n)` by `ρ(d)≤τ(d)`. By Mertens the density product through Z is `≫(log Z)^(−2)` and the dimension-two upper product condition holds uniformly. The lower fundamental lemma with level `Z^s₀` therefore leaves a fraction `≫|I|/(D k n²)≥Y^(−5)` eventually (on the static side `|I|=U/(JY²)`, `G=Y^o(1)`). The values `h=±1` pass the sieve vacuously; `h≡1 mod 4G` rules out both −1 and 0.

**Large squares.** For fixed side and J, count lost pairs `(λ,u)` from any `w²|r`, `w>Z` prime. The positive integer r is `≤2mH` and

    m λ | p+4G D² r².

For fixed r there are `O_ε(1)` possible primes λ by (7) and the polynomial size of the right side. Modulo m the displayed congruence permits at most `2^ω(m)≤8·2^n` classes, all units. Thus `w∤m` and CRT applies, irrespective of how the Linnik primes compare with Z. Thus summing `O(2^n(H/w²+1))` through `√(2mH)` costs `O_ε(2^n(H/Z+√(mH)))`. Exactly the same argument applies to the signed h on the two static intervals: `|h|≤2mH` eventually and

    m λ | h²+4Gp J².

The right side is positive, the classes are units since `(J,k)=1`, and h and λ determine u for fixed J. This switch needs a varying **prime** λ, not any assertion of independence of a large factor from the chosen root. Summed even over all `J≤Y` the loss is `o(|ℋ| 2^n Y^(−5))` since `m≤H^.4` and `Z=Y^1000`. By Markov, all but `o(|ℋ|)` choices of λ lose at most `2^(n−1)Y^(−5)` points in total. Outside both exceptional sets every requested interval therefore retains at least `2^(n−1)Y^(−5)≥exp(.6n)` choices. This proves §1.

## 6. The payment gap

**Exact payment (PROVED, elementary).** In (3), `gcd(u,X/G)=gcd(u,U)` since `(u,T)=1`; in the moving test the exact divisor required is `u|x/G`. In both tests the unfunded factor `u/gcd(u,X/G)` (use x for X on the moving test) divides the squarefree rough r. As an identity, with `A=X`, `t=T` on the static test, `A=x`, `t=k` on the moving test and `C=(A+Gu²)/t`, one has

    4/p = 1/A + 1/(p C) + Gu²/(p A C).

Here `C=GU` (static) or `(T+1)/4` (moving), and `t(C/G)=A/G+u²` with `(u,t)=1`. Hence `gcd(u,C/G)=gcd(u,A/G)`. Every prime of the unfunded factor is above Z, avoids GD, occurs only once in u, and divides neither A nor C. Thus the reduced denominator of the last *argument* `p A C/(Gu²)` is exactly the square of the unfunded factor. Any nontrivial debt is **unlinked**: none of its primes divides the integer coordinate `pC`. This is not the capped relaxation; the pivot obstruction of [CAP_TO_ES §1](../z82/CAP_TO_ES.md) applies.

**Rich labels (PROVED rel. Mertens, Stirling and the divisor bound).** In a dyad `P<p≤2P` all §1 labels satisfy `ω(k)≥c_ε log P/log log P` and `k≤P^.162` eventually, say `c_ε=ε/800`. Their harmonic mass is `≤P^(−c_ε+o(1))`: selecting `j=⌊c_ε log P/log log P⌋` prime factors gives an upper bound `(1+log P)(log log P+O(1))^j/j!` including the remaining cofactor, as in [SCARCITY §2](SCARCITY.md) at `35f2d156f`. At `e=0` in (2), equivalently `h=1` in (4), `Gu|(k+1)/4` so for fixed k there are `P^o(1)` possibilities for G,u, each forcing one p class by (1). Hence only `P^(1−c_ε+o(1))` inputs can pay this way.

The same bound covers **any moving Type II completion** at `x=(p+k)/4`, in particular `u|x/G`. Indeed by [SCARCITY §1](SCARCITY.md) the ratio without a p digit gives `x=abg`, `a≤b`, `k|a+b`. At fixed k for each `a≤P` we have `b≥k/2` and `Σ_{b≤P}1/b≪(log P)/k` restricted to `b≡−a mod k`, `b≥k/2`, by spacing. Summing `P/(ab)` choices for g gives `≪P log²P/k` inputs.

For moving completions of **either** type, the planted `D_m` alone yields a different, subpower saving: all x are multiples of the common power of 3 obtained at the dyad's lower endpoint, of size `exp(Ω_ε(log P/log log P))`. Cauchy with the second moment in [SCARCITY §1](SCARCITY.md) gives `≪P exp(−c′_ε log P/log log P)` inputs. We do not infer a fixed power saving for moving Type I from that bound.

**Budget (Assessment).** For one k the cube has `2^n=p^{o(1)}` points, against a remaining scale `u/D≥p^{δ−o(1)}`. Even counting all `O(H)` variable primes in (7) and all `J≤Y`, a heuristic uniform last residue with success probability `D/u` predicts at most `p^{o(1)}/m≤p^{−.1δ+o(1)}` successes since `S|m` and `S≥(L²)^n`. This is not an independence assertion; the dyadic rarity above is a separate proof.

**Both nonzero static wings (PROVED rel. the divisor bound and [SCARCITY §§1,4.2](SCARCITY.md) at `35f2d156f`; director's adaptation for (4), reviewer E's extension for (3)).** In the same dyad, outside `P^{.830+o(1)}` inputs neither `X₊` at `e<0` nor X at `e>0` admits **any** completion. The count is uniform for `k≤P^.162`, `u<k/2`, `G≤P^.010` with the indicated static identities, signs and size conditions (`G` squarefree, `(J,k)=1`, `u>J`, `0<e<u` on (3), `1<h≤k` on (4)). It requires no richness of x or k. Indeed on both §1 wings `u≥(1−Y^(−2))U/J≥(1−Y^(−2))p^δ/(4GY)>J` eventually.

Put `Q=Gu²`, and use `d=h` at `X₊`, `d=1` at X. Then `p=kT−4Q`, `(T,Q)=1`, and the denominator is `(k+d)T/4−Q≤p/2+Q<p` since `d≤k`. A completion requires coprime a,b with product times a cofactor g (unrelated to G) equal to that denominator and either `dT|a+b` or `dT|pa+b`. In the first case order `a≤b`. Then `b≥T/2`, `ag≪k`, and `ga²≡Q mod T` forces equality since `ga²≤(ag)²` and `Q,k²=o(T)`. Thus `ga(a+b)=(k+d)T/4`. At `d=h>1` this gives `h|k`, impossible by `(h,k)=(4GJu,k)=1`. At `d=1` the equality `ga²=Gu²` gives `a|u` since G is squarefree, hence `Gu|ga`. So `Gu|(k+1)/4=GU`, contradicting `0<e=U−Ju<u`.

In the second case `T|b−4Qa` and `T|4ga²+1`, the latter by substituting in `4gab≡−4Q mod T` and cancelling the unit Q. Thus `b<T`, since otherwise `ag≪k` is impossible by size. Equality `b=4Qa` forces `a=1`, hence `Q|(k+d)/4` since `(Q,T)=1`. At `d=h` this gives `u|J`, impossible. At `d=1` it gives `u²|U`, impossible since `U<(J+1)u≤u²`. Otherwise `a≥T/(4Q)` gives `bg≪kQ`, and `T|b²g+4Q²` by multiplying `b≡4Qa` by bg. For fixed k,u,G the number of b,g is `≤P^(.496+o(1))`; each gives `P^o(1)` choices for T and T fixes p, independently of h,J. The number of k,u,G triples is `≤P^.334`, yielding the stated bound.

**A test that changes the cut (Assessment; open).** With `h=4GJu−k` on either static wing, `k|4GJ²p+h²`. More precisely, the identity

    4GJ²p+1 = k(4GJ²T−k−2h) − (h²−1)

suggests trying *all* the supplied k, not just shifting one u. Look for an actual divisor `K≡−1 mod 4GJ` of the left side with `0<|K−k|≤k/Y`, not requiring the old dyadic factor D in the new budget. Then `u′=(K+1)/(4GJ)`, `T′=(p+4Gu′²)/K` give an integral solution with first denominator `(p+T′)/4=Gu′(JT′−u′)` and the remaining two `pGJu′, pGJ(JT′−u′)`. Here `T′≠T`: otherwise `|K−k|T=4G|u′²−u²|≪k²=o(T)`. Passing this test is exactly a Type II mark with coefficient G, multiplier J and secondary label K in the displayed window (conversely `K=4GJu′−1` and `K|p+4Gu′²`). It is Type II ES localized, not a relaxation or a consequence of the small error: the left side is independent of k at fixed G,J, and many choices of k must not be counted as independent opportunities at those G,J. No positive lower bound for passing it.
