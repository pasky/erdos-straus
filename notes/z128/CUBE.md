# CUBE — turning a sign cube into a paid divisor and a small floor

## §0

Result: At every sufficiently large prime `p≡1 (24)` a common short label k supports both actual partial root payment at `(p+k)/4` and, on transposing to genuinely different denominators, actual partial payment with an exponentially small relative floor error. The remaining factors in §1 are squarefree and rough.

Label: PROVED relative to Burgess for a prime modulus, Mertens, Brun–Titchmarsh (BT), Linnik, PNT in fixed progressions, quadratic reciprocity, Erdős–Turán and the lower fundamental lemma of sieve theory in dimension at most two. §6 also uses the classical divisor bound and the director's SCARCITY argument. No GRH. No numerical onset or external priority claim.

Scope: One prescribed p, not an average. The many prime factors are in the **label**, not required in the denominator. The two sides can use different squarefree coefficients and different root signs. A partial divisor is not the final divisor; in particular this is **not** a linked cap-one theorem or ES.

Review: none

Triage: NULL (positive partial-payment mechanism, not a STATUS record); §6 BARRIER-SCOPED (merge with SCARCITY)

STATUS delta: none

|Screen|Where|
|---|---|
|F1 odd squares|The sign construction forces `(p/k)=−1`; impossible at a coprime odd square.|
|F2 numerator eight|The transposition uses `4Gu²` with 4 a square and `k≡−1 mod 4G`; no assertion at 131, 241, or on C-even hits.|
|F3 composites|Prime p throughout, including Burgess on a translate. No claim at 4545.|
|F4 restricted|Neither floor is shown to vanish. Even `J=1` below would ask for a restricted hit at zero; no such prediction at the ★ zeros, 2521 or 3361.|

**Prior and screen.** Compare [BANK §8](../z127/BANK.md), [REMDESC §§1,19.2](../z116/REMDESC.md) and [JOINT §§18–21](../z90/JOINT.md). JOINT uses CRT root signs to reach an exponentially thin interval and sieve a rough residual on a high cut, relative to Dirichlet GRH. We move the mixing to one varying prime, force the required product signs by a finite-group alternative and Burgess, and use that prime again to dispose of large squares. No finite menu, pooling private factors, or inference from a generated subgroup. All counts below are of *preliminary* states, not triples. [SCARCITY §4](SCARCITY.md) assumes many distinct primes in `(p+k)/4`; this is not our hypothesis, nor are we forcing an exit sharing even one label. In fact §6 warns against insisting on one here too.

## 1. Simultaneous statement

Write `L=log p`, `θ=1/(4√e)` (Euler's number), `0<ε<.01`. Fix an absolute `s₀≥100` sufficiently large for the lower fundamental lemma in §5 and put

    δ=ε/20,   n=⌊δ L/(20 log L)⌋,   Z=exp(.01n/s₀),   Y=Z^.001.

Let `D_s,D_m` be respectively the largest powers of 2 and 3 not exceeding Y. There is a squarefree `p^δ≤k≤p^(θ+ε)`, `k≡3 mod 4`, `(p/k)=−1`, and squarefree `G_s,G_m≤L^o(1)` with the following properties. In both tests u is an actual positive integer with

    4Gu²≡−p mod k,      0<u<k/2,       T=(p+4Gu²)/k.                  (1)

* **Moving**, `G=G_m`, `D=D_m`. At `x=(p+k)/4`, `GD|x`. For at least `exp(.6n)` different u, `u=D r` with r squarefree and all its prime factors above Z. Thus D divides the compact floor error `e` of BANK §8: `e` is the least nonnegative residue of `(T+1)/(4G)` modulo u. Indeed `x/G=k(T+1)/(4G)−u²` and `(k,u)=1`. Here `T+1` is divisible by `4G` since `k(T+1)=4(x+Gu²)`; this identity also verifies the floor formula.
* **Static then transposed**, `G=G_s`, `D=D_s`. Now `U=(k+1)/(4G)` is integral and divisible by D. For **each** `1≤J≤Y` coprime to k there are at least `exp(.6n)` different u with

      u=D r,   0≤e=U−Ju≤U/Y²,   r and |1−4Ge| squarefree,              (2)
      every prime in these two numbers above Z.

  Put `X=(p+T)/4`, `v=JT−u`. Then

      X/G=UT−u²=uv+Te,       0≤e≤2u/Y,       D|e,    D|X/G.          (3)

  In particular this is an actual [REMDESC §1](../z116/REMDESC.md) Type II state, `0<u<T/2<v`, with `J=⌊U/u⌋`. Its secondary label `(p+4Gu²)/T` is precisely k. Here and on the moving side `T∼p/k≫k`, since `Gk²=o(p)`. The T's for distinct u are distinct. To pass from (2) to (3) use `J≤Y` and `U≤Ju/(1−Y^(−2))`.
* **Other side of the same rounding**, same k,G,D,J as in (2), a separate `exp(.6n)` choices satisfying (2) with `−U/Y²≤e≤0` instead. For `h=1−4Ge`, `v=JT−u`, the different denominator `X₊=Guv` has

      4X₊−p=hT,     1≤h≤1+(k+1)/Y²,     u+v=JT.                    (4)

  Thus u and v really divide `X₊`, are opposite modulo the entire cut T, and miss the full modulus by exactly h since `(h,J)=1`. They pay at `X₊` iff `h=1`. This is a cut assertion, **not** a compact nonnegative state when `e<0`.

In particular the remaining r and the absolute prices `|1−4Ge|` in (2) each have `O_ε(log log p)` prime factors. The exact test in (3) is `r|U/D`; at these nonnegative floors this is equivalent to `e=0`. There is no claim of independence of r and the budget.

## 2. Two disjoint sign alphabets

Put `B=(log log L)²`. Split the primes through B alternately into two lists, 2 in the static list and 3 in the moving one. Write `F_i` for their products (`i=s,m`), so `F_s F_m=L^o(1)`. Our congruence target z modulo `M=4D_s D_m F_s F_m` is

    z≡−1 mod 4D_s F_s,        z≡−p mod D_m F_m.                     (5)

This is a unit. On the static side allow each squarefree product of the static letters as G; on the moving side use only products with `(G/p)=1`. These choices form vector spaces over the binary field (multiply modulo squares). Let `v_i(a)` be the linear functional on the respective space giving the Jacobi sign `(G/a)`, with − encoded as 1, for odd a prime to M. These are functions on the units A modulo M by reciprocity. Together they map A **onto** the two dual spaces: fix `a≡1 mod 4`, choose its lift mod 8 and each odd Legendre digit independently, then restrict to the indicated subspaces. Also `v_i(z)=0` on both sides: the characters are even, and on the odd moving list `(G/z)=(G/p)` by (5) and reciprocity.

Choose n distinct primes `s_j` in `[L²,2L²]`, all `5 mod 24`, with common values of `(p/s_j)` and of both `v_i(s_j)=w_i`. This follows by pigeonholing the fixed-AP PNT over at most `2^(1+π(B))=L^o(1)` patterns. Each w is nonzero: test 2 and 3 respectively (`(3/p)=1`). Put `S=∏ s_j≤p^(.11δ)` for large p. Let `π_i` be the quotient of `v_i` by the line spanned by `w_i`, with values in `W_i`. Both dimensions grow.

**Circuit rule.** Seek `k=S t₁⋯t_j≡z mod M` with distinct additional primes off S and with `(p/k)=−1`. It suffices that, in *each* projection, the first `j−1` vectors `π_i(t)` be independent and the last their sum (automatic from the total class). Indeed on the original dual space prescribe the values of G at w and at the first `j−1` vectors `v_i(t)` to give

    (G/l)=(−p/l)     for each prime l|k.                             (6)

Those functionals are independent, repeated S conditions agree, and the final one follows since `v_i(k)=0` and `(−p/k)=1`. This works separately for each i, providing both square roots in (1). We will use `2≤j≤4`.

## 3. Producing the circuit, with one large variable prime

We prove that k and the two G's can be chosen as follows, **before** selecting the root signs:

    k=m h,     h∈ℋ primes in [H,2H],     |ℋ|≥H/Y⁴,
    H≥p^δ,     S|m,      m≤H^.4,       k≤p^(θ+ε),                    (7)

where m and both G's are fixed throughout ℋ, and `(p/k)=−1`, (5), (6) hold. In (7) only, h denotes the variable prime, not the price of (4).

For every `a∈A` with both projections nonzero choose one prime `t_a≡a mod M` by Linnik, `t_a≤M^O(1)=p^o(1)`. It cannot divide S. Put `f(a)=(p/t_a)`. First take trial primes h in `[p^(4δ),2p^(4δ)]`. On picking the most frequent pair of **nonzero** projections `α_i=π_i(h)` we have `≥p^(4δ)/L^(1+o(1))` choices. Indeed classes with either projection zero have proportion o(1) and are negligible by BT at modulus M; then pigeonhole. Write `τ_i` for `π_i` further projected modulo the line of `α_i`.

**Alternative.** Suppose some `a,b∈A` with `τ_i(a),τ_i(b)` independent for each i satisfy `f(ab)≠f(a)f(b)`. Put `c=z/(S h a b)` in A. We can complete `S h` by either `t_a t_b t_c` or `t_{ab} t_c`. All projections used are nonzero and both lists, with h first, are circuits by independence modulo the α lines. Exactly one product has the required p-sign. Keep a single class of h modulo M and a single sign `(p/h)` by pigeonhole. There are enough for (7) since `M≤Y^(2+o(1))`; the additional primes and the functionals and signs determining both G's are now fixed. Here and below the small completing primes are distinct by independence of their projected vectors whenever there is more than one, and h exceeds all of them.

Otherwise f agrees with a character χ of A on `𝒟={a:τ_s(a),τ_m(a) both nonzero}`. To see this, for `z′∈A` compare `f(z′a)/f(a)` for all `a,z′a∈𝒟`. Given two such a choose b with each `τ_i(b)` avoiding zero, `τ_i(z′)` and the corresponding projections of both a's and both `z′a`'s. Joint surjectivity and large dimension permit this. For either a,

    f(z′a) f(b) = f(z′ab) = f(z′b) f(a)

by the no-flip hypothesis. The common quotient defines χ. Multiplicativity follows by telescoping at an a with `a,z′a,z″z′a∈𝒟`, available in the same way. On `z′∈𝒟` choose a with independent images from z′ in both further quotients to get `χ(z′)=f(z′)`.

In this character case put `σ(q)=(p/q)χ(q)` on primes off M and p. We need one or two primes in 𝒟 with product of σ signs equal to

    −(p/S) χ(z/S).                                                   (8)

For two, insist their τ images are independent on both sides. Indeed for their product P use the single additional prime `t_{z/(SP)}`: its class lies in 𝒟. This gives `(p/k)=−1` by (8), and the circuit rule applies. A prime of P cannot be in S, and in the two-prime case the completing prime has distinct projections from both.

If (8) is negative, §4 gives reciprocal mass bounded below for negative primes in 𝒟 up to `p^(θ+ε/2)`. If at least half the lower bound is above `p^δ`, some dyad there supplies `≫_ε H/L` choices for h alone (start the grid at `p^δ`). Otherwise fix one negative q in 𝒟 at most `p^δ`. If (8) is positive, try instead primes in 𝒟 in `[p^δ,2p^δ]`: use h alone if at least half are positive, and otherwise fix a negative q there. These dyads contain `≫ H/L` primes in 𝒟 by PNT and BT. In either fixed-q case, take h in `[p^(4δ),2p^(4δ)]` with τ vectors independent from q in both further quotients. Again BT removes only o(1) of the primes. Keep the more frequent σ sign; use h alone if correct, qh otherwise. Finally retain a single h class modulo M and a single p-sign. This gives (7), since a fixed q costs at most `2p^δ` only at `H=p^(4δ)`; the remaining factors of m are S and a bounded number of `p^o(1)` primes. This finishes the alternative.

## 4. Twisted negative prime supply

This version of [LEAST §2](../z127/LEAST.md) must avoid two small projected spaces even if the first negative prime is tiny. Any sign character χ in §3 factors through `8F_s F_m=L^o(1)` since it is trivial on squares and the odd higher-unit kernels have odd order. Take `y=p^(θ+ε/2)` and `V=p^(1/4+ξ)` with `1<log V/log y<√e` for fixed small ξ. On integers prime to M the negative signs of `(a/p)χ(a)` through V have count `(1/2+o(1))Vφ(M)/M` by Burgess on the translates obtained by splitting into allowed classes modulo `8F_s F_m`. Those with some prime factor greater than y cost at most

    V φ(M)/M · (log(log V/log y)+o(1)) + O(2^π(B) π(V))

by counting the unit cofactor by inclusion-exclusion and using Mertens. The error is negligible. Each remaining negative has some negative prime q off M through y; the number of its unit multiples is at most `Vφ(M)/(qM)+O(2^π(B))`. By reciprocity this proves `Σ_{q≤y,σ(q)=−1}1/q≫_ε 1` over primes off M.

For each i, failure of membership in 𝒟 on that side confines the full list of raw signs `(b/q)` on primes b of its alphabet to at most eight patterns (one possible dimension lost to the restriction on G, two to the projections). To see the reciprocal cost is o(1), use dyads `[Q,2Q]` starting at B, and just the letters up to `R=min(B,(log Q)/10)`. Modulo 8 times the product of those odd letters, a modulus `≤√Q` eventually by PNT, the proportion is `O(2^(−π(R)/2))` by independence and the alternating lists. BT bounds the dyadic reciprocal cost by this quantity times `O(1/log Q)`. Before R reaches B the sum is the tail of a convergent series, by PNT. Afterwards it costs `O(2^(−π(B)/2) log L)=o(1)`. All smaller primes divide M. This proves §3's assertion.

## 5. Sieve on the actual root signs and a large-square switch

Use (7), denoting its variable prime by l. At each k and for each G fix any signs of the roots of (1) at primes outside S. The `2^n` remaining sign choices give distinct u modulo k. For all but `o(|ℋ|)` primes l simultaneously on both sides, the points

    ((u−a)/b mod k) / k,      b≤exp(.02n),    (b,k)=1,

have discrepancy `O(exp(−.02n))` uniformly in the integer shift a. Here division is modular. Indeed, at frequency `1≤j≤exp(.02n)` the absolute Fourier coefficient is

    ∏_{s|S prime} |cos(2π j z_s · (b k/s)⁻¹ /s)|,

where `z_s` is a fixed root at s and the inverse is modulo s. The formula follows by expanding u by CRT; shifts and the other roots give a unit phase. For uniform l among units modulo S the factors average independently. At each `s∤j` the second moment is at most 1/2 by additive orthogonality (all primes are odd); only `o(n)` primes can divide j. So the mean is `≤exp(−.33n)` eventually. Bounding the number of l per class by `1+H/S` and using (7) costs `O(Y⁴)` in the mean. Markov at `exp(−.1n)`, a union over j,b and both sides, then Erdős–Turán prove the claim.

Use the moving interval `k/4<u<k/3` and the two static intervals in §1. On either side require `D|u` and write `u=D r`. Sieve out primes through Z from r and, on either static interval, also from `h=4GJu−k`. Primes of k are already excluded since u and J are units there. At any remaining prime w the forbidden classes of r are one or two: zero, and on the static side the distinct class `k/(4GJD)` if the coefficient is a unit. Thus there is just one at 2. For squarefree `b≤exp(.01n)` supported on sieving primes the joint forbidden conditions cost a fraction

    ρ(b) · ( |I|/(D b k) + O(exp(−.02n)) )

of the cube, where I is the u-interval and ρ is multiplicative with the indicated local counts. Indeed each class specifies u modulo Db, and the interval in the modular quotient for that class has length `|I|/(Dbk)` on the circle. The sum of the errors is `≪exp(−.01n)(1+n)` by `ρ(b)≤τ(b)`. By Mertens the density product through Z is `≫(log Z)^(−2)` and the dimension-two upper product condition holds uniformly. The lower fundamental lemma with level `Z^s₀` therefore leaves a fraction `≫|I|/(D k n²)≥Y^(−5)` eventually (on the static side `|I|=U/(JY²)`, `G=Y^o(1)`). The sieve includes `h=1`, not `h=0`.

**Large squares.** For fixed side and J, count lost pairs `(l,u)` from any `w²|r`, `w>Z` prime. The positive integer r is `≤2mH` and

    m l | p+4G D² r².

For fixed r there are `O_ε(1)` possible primes l by (7) and the polynomial size of the right side. Modulo m the displayed congruence permits at most `2^ω(m)≤8·2^n` classes, all units. Thus summing `O(2^n(H/w²+1))` through `√(2mH)` costs `O_ε(2^n(H/Z+√(mH)))`. Exactly the same argument applies to the signed h on the two static intervals: `|h|≤2mH` eventually and

    m l | h²+4Gp J².

The right side is positive and the classes are units since `(J,k)=1`. This switch needs a varying **prime** l, not any assertion of independence of a large factor from the chosen root. Summed even over all `J≤Y` the loss is `o(|ℋ| 2^n Y^(−5))` since `m≤H^.4` and `Z=Y^1000`. Consequently at a common good k (in fact at all but a vanishing fraction in (7)) every requested interval retains at least `2^(n−1)Y^(−5)≥exp(.6n)` choices. This proves §1.

## 6. The payment gap

In (3), `gcd(u,X/G)=gcd(u,U)` since `(u,T)=1`; in the moving test the exact divisor required is `u|x/G`. In both tests the unfunded factor `u/gcd(u,X/G)` (use x for X on the moving test) divides the squarefree rough r. As an identity, with `A=X`, `t=T` on the static test, `A=x`, `t=k` on the moving test and `C=(A+Gu²)/t`, one has

    4/p = 1/A + 1/(p C) + Gu²/(p A C).

Here G divides both A and C and `(u,t)=1`. Thus the reduced denominator of the last *argument* `p A C/(Gu²)` is exactly the square of the unfunded factor. Every prime of that factor is coprime to A and C: it is above Z, avoids GD, and occurs only once in u. It is therefore **unlinked**, not the capped relaxation; the pivot obstruction of [CAP_TO_ES §1](../z82/CAP_TO_ES.md) applies.

**Why not force zero by refining this same cube?** Even with no richness requirement on x, the many different prime factors of k itself prevent this from being a universal recipe for zero in (2). In a dyad `P<p≤2P` all such k satisfy `ω(k)≥c_ε log P/log log P` and `k≤P^.17` eventually. At zero, `Gu|(k+1)/4` so for fixed k there are `P^o(1)` possibilities for G,u, each forcing one p class by (1). The harmonic mass of the k's is `≤P^(−c_ε+o(1))` by selecting that many prime factors, using Mertens and dividing by the factorial, exactly the factorial tail in SCARCITY §2 (reduce `c_ε` if needed). Hence only `P^(1−c_ε+o(1))` inputs can pay this way. The same warning applies to `h=1` in (4). This is about keeping this auxiliary label, not a bound for unrestricted ES.

**Even changing the ratio at (4) fails as a universal route (director's argument, cf. [SCARCITY §§1,4.2](SCARCITY.md) at `10ae2ecab`).** Outside a power-saving exceptional set in the same dyad, *no* such `X₊` admits any completion. For `h>1`, write `A=Gu²`, so `p=kT−4A`, `X₊=(k+h)T/4−A`. A completion requires coprime a,b with `abg=X₊` and either `hT|a+b` or `hT|pa+b`. In the first case order `a≤b`. Then `b≥T/2`, `ag≪k`, and `ga²≡A mod T` forces equality by size. Since `ga(a+b)=(k+h)T/4`, we get `h|k`, impossible by `(h,k)=1`.

In the second case `T|b−4Aa` and `T|4ga²+1`, the latter by substituting in `4gab≡−4A mod T` and cancelling the unit A. Thus `b<T`, since otherwise `ag≪k` is impossible by size. Equality `b=4Aa` forces `4A|X₊`, hence `A|(k+h)/4=GJu` since `(A,T)=1`, impossible as `u>J`. Otherwise `a≥T/(4A)` gives `bg≪kA`, and `T|b²g+4A²` by multiplying `b≡4Aa` by bg. For fixed k,u,G the number of b,g is `≤P^(.496+o(1))` using `k,u≤P^.162`, `G≤P^.010`; each gives `P^o(1)` choices for T and T fixes p, independently of h. The number of k,u,G triples is `≤P^.334`, sufficient. No label count from the original denominator x is assumed here.

**A test that changes the cut (Assessment; open).** With `h=4GJu−k` on either static wing, the exact identity

    4GJ²p+1 = k(4GJ²T−k−2h) − (h²−1)

suggests trying *all* the supplied k, not just shifting one u. Look for an actual divisor `K≡−1 mod 4GJ` of the left side with `0<|K−k|≤k/Y`, not requiring the old dyadic factor D in the new budget. Then `u′=(K+1)/(4GJ)`, `T′=(p+4Gu′²)/K` give an integral solution with first denominator `(p+T′)/4=Gu′(JT′−u′)` and the remaining two `pGJu′, pGJ(JT′−u′)`. Here `T′≠T`: otherwise `|K−k|T=4G|u′²−u²|≪k²=o(T)`. This is a new tied-divisor test, **not** a consequence of the small error: the left side is independent of k at fixed G,J, and many choices of k must not be counted as independent opportunities at those G,J. No positive lower bound for passing it.
