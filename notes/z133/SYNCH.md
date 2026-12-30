# SYNCH — a backward test for three whole moves

## §0

Result: At a fixed sufficiently large hard prime, **any** medium complementary divisor passing (1) licenses three strict whole-debt decreases by exhibited unrestricted minimizers, without the open signed inputs of z131 THREE. The test allows a moving two-coordinate shift, prime powers, and some even divisors. In fact existence in (1) is equivalent to existence of a Type II level minimizer in the corresponding shift-price and complementary-divisor ranges, with **no** condition on its debt, credit or predecessor (§1). We reconstruct the minimum, not necessarily at the original level.

Label: Minimizer ⇒ (1) and the shift lock PROVED elementary; (1) ⇒ existence of the second-level minimizer alone PROVED rel. CRT, Mertens and the lower linear sieve (§1). The other locks are elementary rel. [CHARGE](../z129/CHARGE.md) §3. The four-level chain GIVEN (1) is PROVED relative to [BEND](BEND.md) §§1–3 at the post-review pin `70d8cff89` (link resolves on integration), [PRIMITIVE](../z131/PRIMITIVE.md) §§1,3–6 **and correctness of BEND's adaptations**, not Dirichlet GRH alone. In particular BEND §3 adapts the Hughes arXiv:2612.15815v1 proof internals (unrefereed) via WIDE/CORREL/PRIMITIVE at the new multiplier range `S=⌊T²⌋`, not the `S=L²` covered by the PRIMITIVE reviews. Use their applicable inputs including Dirichlet GRH (external Lean verification reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed, deduction not formalized), the classical GRH prime-character estimate, fixed-AP PNT, Mertens, reciprocity, CRT, Hensel, Erdős–Turán and elementary moments; additionally the lower linear sieve. No effective onset, priority claim or independent audit of those inputs.

Scope: **No supply of (1) at every p**, no extension of a given pair of levels, no payment or ES conclusion. The three decreases are on one population at that p. The first-level minimizer is unique; every third-level minimizer covers 2H. Coverage of G at level two and b at level four is asserted only for the displayed minimizers. The last debt remains `X^(1+o(1))`. Not a claim that the test is needed for arbitrary three-step paths. Earlier wave inputs at `64dabdfcc`.

Review: Internal hostile cross-lab Opus [ACCEPT-WITH-FIXES](../../data/z133/xreview/REVIEW_SYNCH_OPUS.md) `c850ac060` at `945977ee0` (links resolve on integration). §§1–4 by hand, including the locks, progression, sieve and BEND interface; exhaustive cheaper-lift replays of the four toy levels and 40 further shift locks (six even), plus two Type I ties. No reproof of BEND §§2–3 or inherited estimates; GRH and sieve inputs at parameter level only; no priority or asymptotic test. BEND reviews [A](../../data/z133/xreview/REVIEW_BEND_OPUS.md) `5d2824f86`, [B](../../data/z133/xreview/REVIEW_BEND_OPUSB.md) `0684223cf` at `ef7026559` both ACCEPT-WITH-FIXES, also without re-proving the upstream inputs. Post-review edits here, including the separate §1 sieve argument, not independently re-reviewed.

Triage: NULL (partial descent on a branch).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|The split prime t in §3 is impossible at a coprime odd square; the sign twist at p also needs ramification there.|
|F2 numerator eight|The labels `8H−1=4·(2H)−1` and `4bs−1` are for numerator four, as is the direct equation. No extra dyadic condition or prediction at 131,241.|
|F3 composites|Primality in cancellation and twists; no assertion at 105,4545.|
|F4 restricted|Not even an ES solution, much less ★, López or a single-field witness at 409,2521,3361.|

**Comparison.** [PUSH](../z132/PUSH.md) §§1–4 and [SHOULDER](../z132/SHOULDER.md) §§2–3 treat the special `h=5,v=1,m≡11 (20)` branch, with a higher upper cutoff in SHOULDER and a further move conditional on THREE. [RESONANCE](RESONANCE.md) §4 (`49e340ed9`) allows both shift parameters, `hv≡1 (4)`, on the way to a bank-dependent subset test. Here no KIT bank, conditions on the unpaid divisor's own other prime factors, or assumption on a future arrival are needed. We use a **fixed** opening prime t, then choose the BEND prime in a progression charging the full cost of t and the prescribed orientations. Doubling a credit, not a debt, frees the parity of that progression. This enlarges the backward input, not the known set of primes with ES. All sampling keeps p fixed, including near squares. The counts are of unpaid minima: no error estimate on a final moving divisor (B2) is obtained.

## 1. Input, converse and transfer

Take p prime in `{1,121,169,289,361,529} mod 840`. For a direct `k≡3 (4)`, `0<k<p`, set `x=(p+k)/4`. Minimize over all positive integer lifts `F|x, u`, with `k|κ+4Fu²`, `κ=1` (I) or `p` (II). Gcd `a′=(u,x/F)`, credit `F a′`, debt `u/a′`. This minimum is per level, not over levels. In II write `F=G`, `a′=d`, `x=Gdv`, debt H; by multiplication by v and `4x≡p (k)`, equivalently

    (H,v)=1,      kh=v+dH²,       u=dH.

Thus `4/p=1/x+1/(pGdh)+H²/(pGvh)`. The shift price is `hv`, not the lift price `Gu`. A whole transfer requires the preceding debt to divide the new displayed credit; no retention of earlier credits or slots.

Use BEND's notation

    L=log p,   W=log L,   exp(exp(10²⁰ √W log W)) ≤ X ≤ p^.04,
    l=log X,   w=log l,   Z=10^(−24)(w/log w)²,    T=exp Z,
    V=exp(Z log Z),    Y=X/T.

In particular `Z≥10¹⁵ W` eventually; the lower end is numerically vacuous. Here is the entire extra input in positive integers:

    (h,v)=1,   a=hv≤T^1.8,       m | ph+v,
    1024V² X²≤m≤p^(1/8)/L⁴,      m odd or v>1,
    r²≡−m mod 4a for some r.                                        (1)

The square need not be a unit at 2. Because `(m,a)=1`, even m requires `4|m` and a odd. Set `d=(ph+v)/m`.

**Theorem.** Under §0, for all sufficiently large hard primes p, uniformly over X in the stated range and all data satisfying (1), there are four exhibited Type II lifts attaining unrestricted minima, in (credit, minimum debt) notation,

    (1,G) → (Gd,H) → (2H,b) → (bs,c),                               (2)
    G=(m+H²)/(4a),     4V b<H≤17V X,      X<b<2X,    Y<c<2Y.

Here `G/H≫m/(aVX)` and `b/c>T/2`. There are `≥X exp(−O(w²))` distinct b. For each such b we can fix the first three levels and have `≥T^1.9` choices `1≤s≤T²`. After choosing one we can require **any** class of c modulo `M≤T` coprime to `4bs−1`, in **any** open subinterval of `(Y,2Y)` of length `Y/T`. The first arrow even covers the whole opening price G, **using the displayed second-level minimizer**. If `v=1` and `4|d`, the Type I lift with coefficient `d/4` and root H also attains H: its dividend is `1+dH²`, and `(H,4G)=1` by (3) and oddness. Its credit `d/4` need not cover G (see the review §1, replay 3). The first-level minimizer is unique; every third-level minimizer credits a multiple of 2H by CHARGE §3's equality case. At the fourth level only the displayed minimizer is asserted to cover b.

**Converse on the branch.** For any Type II lift, `m=4Ghv−H²` satisfies `md=ph+v` by substitution ([FORCE](../z132/FORCE.md) §1). Even if `(h,v)=s₀>1`, we have `s₀|d` by the displayed equation in k. Replace

    (h,v,d,G) by (h/s₀,v/s₀,d/s₀,Gs₀²).

This keeps x,k,H,m and gives an actual lift, increasing the credit. If the original lift minimized, so does this one. At normalized `v=1`, an even H cannot minimize: `k|1+dH²` gives the Type I lift of coefficient d and root `H/2`, with debt at most `H/2`. Thus **any** Type II minimizer with `hv≤T^1.8` and this m-range gives (1) for the normalized shift. Conversely (2) will realize exactly the given primitive h,v,m. This proves the equivalence of the two existence tests, not that every minimizer has the required price or m. For the even branch the requirement `v>1` is therefore essential after normalization.

For **the second level alone**, no BEND estimate or prime t is needed for the reverse implication. Choose `8VX<H<16VX` in a class modulo `4a` solving `H²≡−m`; for even m use the parity choice of §3 to make G odd. At odd primes dividing a, H is already a unit. In this progression of length `N′≍VX/a=X^(1+o(1))`, sieve out `H≡0 mod r` for odd prime divisors `r≤L³` of md outside a. Each squarefree sieve modulus has density its reciprocal and rounding error at most one. Mertens and the lower linear sieve at level `X^.1` leave `≫N′/log L` choices; larger primes cost `O(L(N′/L³+1))` by `ω(md)=O(L)`. Thus `(H,Gv)=1` since any common odd divisor of G and H divides m; when `v=1`, H is also coprime to d. The second row and shift lock of §2 now apply.

## 2. Arithmetic on the same H

We will have a prime `L⁸<t≤2L⁸`, `t≡3 mod 8`, and positive integers with

    4a|m+H²,     t|p+4G²,       (G,(t+1)/4)=1,       (H,Gv)=1,
    (H,d)=1 if v=1,          j=8H−1 | b²+4pg₀,      g₀=1 or 2,
    n=4bs−1 | c²+4pF,        F=e f²|bs,     e squarefree,   (f,c)=1. (3)

Here and below the notation `j=8H−1 | …` includes both the definition and divisibility. All size conditions of (2) apply. The actual four levels in order are

    (p+4G²)/t,       k=4Gdv−p=(v+dH²)/h=(pH²+4Gv²)/m,
    (p+4g₀(2Hb/g₀)²)/j,      (p+4F(bs c/F)²)/n.                    (4)

The first has coefficient 1 and root G. Its gcd is 1 since `t x₀=p(t+1)/4+G²`. By `G≤p^(1/8)/L⁴`, its CHARGE §3 lock (2) has both left sides `O(L¹⁶ G⁸+1)=O(p/L¹⁶)` against level `≥p/(2L⁸)`. The second has coefficient G and root `dH`; the displayed identities give the quotient h and exact credit and debt. Each level is integral, direct, `3 mod 4`: at k use `k=4Gdv−p` for integrality and parity, `H²≤289m/1024`, `4Gv²=o(p)` for size; at the two last levels use `4·2H≡1 mod j`, `4bs≡1 mod n` and the size bounds.

For either of the last two rows put `B=2H,bs`, `y=b,c`, `J=j,n`, `A=g₀,F` respectively. With coefficient A and root `u=(B/A)y` we have `x=B I`, `J I=p+(B/A)y²`, so `(I,y)=1`. Thus credit B, debt y. For the last row reduce to coefficient e with root `f u`; the gcd there is `f(bs/F)` since `(c,f I)=1`. The debt remains c; use the **unreduced** row to credit b. Both locks follow from CHARGE §3 after squarefree reduction: `B,J,y≤p^(.04+o(1))`, `Au²≤p^(.16+o(1))`, `x/k_i≤p^(.04+o(1))`, so the left sides are at most `p^(.56+o(1))` against `k_i≥p^(.96−o(1))`. By CHARGE §3's equality case the gcd 1 at the first level gives uniqueness, and every third-level minimizer credits a multiple of `g₀·(2H/g₀)=2H`. On the last row the reduced minimizer credits only `e f(bs/F)=bs/f`, divisible by b iff `f|s`, not required. All minimum debts differ and all exceed one.

**The shift lock, including the even case.** Write `R=Gv²≤p^(.125+o(1))`, `C=x/k≤p^.125` since `k≥pH²/m≥p^.875`. For a competitor `x=A D B` of coefficient A, gcd D, debt `z≤H≤p^(.04+o(1))`, multiplication by B and `pH²≡−4R (k)` give

    I: k|H² B−4R D z²,          II: k|B+D z².

Equality to zero in I implies `dH²=4v A D² z²` on using `x=Gdv`. Thus `v|d`, so `v=1` by `(d,v)=1`, using (1) and primality. Now H is odd and coprime to x by (3), so `H|z` as `AD|x`. This disposes of I equality without a condition on `d mod 4`, allowing ties at `z=H` as in §1.

Otherwise either `B≥k/(2H²)` or `D≥k/(8R H²)`. In the first case `A D²≤4 C² H⁴`. The original I dividend `1+4A D² z²` is smaller than k. In II, `k|A D² z² H²−R`, of absolute size at most `p^(.570+o(1))`, forcing equality, impossible since `(R,H)=1` and `H>1`. In the second case `A B²≤64 C² R² H⁴`. Multiply the **original** I dividend `1+4A D² z²` by `A B² H⁴`, respectively the **original** II dividend `p+4A D² z²` by `A B² H²`. In I use `x² H⁴≡R² (k)`; in II use `4x² H²≡−pR (k)` and cancel p. Equivalently, multiply the two already reduced dividends `H² B−4R D z²` and `B+D z²` above by `A B H²` and use `x H²≡−R (k)`. Both derivations give

    I: k|A B² H⁴+4R² z²,       II: k|A B² H²−R z².

Their sizes at most `p^(.820+o(1))` exclude I and give equality in II, hence `H|z`. This proves the unrestricted lock. In particular even H works at `v>1` because the Type I equality cannot occur there.

## 3. Buying the two backward conditions before the BEND launch

**Fixed opening prime.** Put `Δ=m²+4a²p`. This is not a square: `Δ=z²` would give `(z−m)(z+m)=4a²p` with both factors positive and `<p`, impossible. Also `p∤Δ`. If m is odd then Δ is odd, and if `4|m` then `Δ/4` is odd since a is odd. Moreover `3∤Δ` by `p≡1 (3)`, `(m,a)=1`. Thus the squarefree part of Δ contains a prime outside `6p`.

Choose one prime `L⁸<t≤2L⁸` with

    t≡3 mod 8,    t≡1 mod 3,    (−p/t)=1,    (Δ/t)=−1,    t∤a m.     (5)

Indeed the two Legendre conditions are independent modulo 24 by the separate ramification. Dirichlet GRH gives log-weighted main term `≫L⁸` and error `O(L⁶)` after projection (log conductors `O(L)`), and the exclusions cost `O(L)`. For `z²≡−p mod t`, the two factors `−m±2az` have product Δ modulo t. Exactly one is a nonzero square. Pick one of its two roots for H avoiding `8H≡1 mod t`. This ensures `4aG≡±2az mod t`, hence `t|p+4G²`. The root condition is not a claim about a prime factor of a preassigned `p+4G²`.

**Progression.** Put `t₁=(t+1)/4`, coprime to 6. Prescribe a class `H≡H₀ mod N₀`,

    N₀=4a t rad(t₁),      N=8 N₀≤T^1.81,

with the t digit above, `4a|m+H²`, `(G,t₁)=1`, `8H−1` a unit at N, and the following coprimalities at primes dividing N: H is prime to `Gv`, and when `v=1` also to d. Here `rad(1)=1`. The bound on N uses `Z≥10¹⁵ W`.

* At an odd prime dividing a, H is a unit. Pick the sign of a root supplied by (1) avoiding `8H≡1` at that prime; if it also divides `t₁`, the extra digit can avoid `G≡0` because `2H` is a unit there.
* At a prime `r|t₁`, `r∤a`, exclude `H≡0,8H≡1,H²≡−m mod r`; at most four classes since `r≥5`. The chosen t-digit itself is nonzero.
* At 2, odd m gives odd H. For `4|m` take H even with `H/2` of parity opposite to `m/4`, making G odd (`a` odd); this uses only H modulo four. Here `v>1`. In all cases the class modulo the 2-part of `4a` exists by (1).

**BEND data.** Use D,E of BEND §2, in particular its harmonic nonsquare test (4). Put `J=⌈10⁹ Z log Z⌉` and take `g₀∈{1,2}` and a product P of J distinct primes in `(Z³⁰,2Z³⁰]` splitting for `−pg₀`, avoiding N. This is possible exactly as there (primes `3 mod 8`, deleting `O(Z)` divisors of N). Use

    R₀=8g₀ D² E,   B₀=R₀P,   Ω={X<b<2X : R₀|b, b²≡−4pg₀ mod P}.

These are BEND's data with its `A=2`, keeping all its size bounds (5): `|Ω|∼X 2^J/B₀` and `log B₀≤4·10¹⁰ Z(log Z)²`. We do **not** impose BEND's old `2|H` prescription or its first label; our given t and the shift replace that entire row. Still `g₀|2H`, regardless of the parity required by the shift.

Choose primes `q∈(Q,2Q]`, `Q=64VX/P`, split for `−pg₀`, with

    Pq≡8H₀−1 mod N,           H=(Pq+1)/8.

This is one reduced class, giving `8VX<H≤17VX`. On this class the prime count is `≫Q/(N l)` and the primes are relatively equidistributed on units modulo P. Indeed `N P=X^o(1)`, `L=X^o(1)`, and even on each joint class the GRH log-weighted error `O(√Q L²)` is negligible against `Q/(NP)`; the sign twist remains ramified at p.

Require H to avoid all **odd** prime divisors of md not already dividing N. At divisors of P this is automatic. This leaves `≫Q/(N l log L)` q. To see it, sieve the remaining such primes `r≤L³`. Each forbidden digit `Pq≡−1 mod r` costs one of `r−1` reduced classes. At squarefree sieve modulus `d′≤X^.1` this gives density `1/φ(d′)` and log-weighted remainder `O(√Q L²)` by the same GRH projection, since the base and sieve moduli are coprime. The summed errors are negligible, and the lower linear sieve applies: dimension at most one by Mertens, product `≫1/log L`, level ratio `log(X^.1)/log(L³)→∞`. Larger divisors cost at most `O(L(Q/(N L³)+1))` by counting integers and `ω(md)=O(L)`. This is negligible since `l≤L`. Together with the prescribed digits, `(H,Gv)=1` now follows: any odd common prime of G and H divides m. Also `(H,d)=1` when `v=1`. All the imposed old conditions hold on this population.

**The same counting measure.** On the original split q progression, before the sieve, use BEND §2's CRT argument for roots of `R₀² z′²≡−4pg₀ mod Pq`. The discrepancy of `z′/(Pq)` on the uniform root set is `O(exp(−.02J))` outside relative mass `O(exp(−.2J))`: up to frequency `exp(.03J)` the absolute Fourier coefficient is bounded by the product of the absolute cosines from P alone. Averaged over the uniform q-digits, each prime not dividing the frequency has mean at most `1/√2` by the second moment. Only `o(J)` primes divide the frequency. Relative equidistribution transfers this nonnegative bound giving mean `≤exp(−.33J)`, so Markov at `exp(−.1J)`, a union bound and Erdős–Turán suffice. This deletion is negligible even after the sieve. The target `X<R₀ z′<2X` has normalized length `≥1/(128 R₀ V)≫exp(−.001J)`. Each remaining q therefore gives `≫2^J/(R₀ V)` different b in Ω, independently of the translating q-root. This proves the j condition in (3).

In total this gives `≫|Ω|/(N l log L)` incidences, and each b has at most `O(L/l)` q by `q>X^.9` and `q|b²+4pg₀≤9p`. Thus at least `|Ω| T^−1.82` distinct b occur, by the bounds on N and Z. On **the same Ω**, BEND §3 removes at most `O(|Ω| T^−1.98)` for its signed test, `O(|Ω| T^−8)` for rank and `O(|Ω| T^−100)` for the primitive arcs. That argument only uses `R₀,P` and the class of b modulo `B₀`, not H or the opening t. It gives the stated multiplier, interval and class choices, with `e|E, f|D` in (3). These deletions cost `o(|Ω| T^−1.82)` and complete (2). ∎

**Illustration only of (3)–(4) (EVIDENCE, not a computational certificate; outside asymptotic ranges, no archived script).** At `p=102024721≡1 (840)`, take `h=1,v=3,m=788,d=129473`; this is the even branch. Take `H=28,G=131,t=19,j=223,g₀=1,b=6,s=17,n=407,c=4,F=1`. The levels and (credit, minimum debt) are respectively

    5373335, 101506835, 459535, 252311;
    (1,131) → (16960963,28) → (56,6) → (102,4).

Single inline integer check, reproducible by trial division for primality, and for each k looping over `C|x, D|C, 1≤z<displayed debt`, `(z,x/C)=1`: neither `1+4CD z²` nor `p+4CD z²` vanishes modulo k. This exhausts cheaper lifts by `F=C/D,u=Dz`. Check the displayed roots in order `131,3625244,336,408` with coefficients `1,131,1,1`. No test of the prime supply or analytic estimates.

## 4. Gap at a prescribed prime

This is a test **in principle only**. Even nonemptiness of the X-range requires `√W>10²⁰ log W` on the large-W branch, far beyond feasible prime sizes or factorization of `ph+v`. No path is needed for the test: for each coprime shift through the price cutoff, factor **one** `ph+v` and test its medium divisors for a negative square modulo `4hv`, discarding the indicated even full-credit case. In the subcase `m≡−1 mod 4hv` there is already payment: set `H=1`, `G=(m+1)/(4hv)` in the shift row of (4); the identity in §1 gives an integral triple. For general (1) we only know how to place a **large** H in that square class compatible with the next label. At each of the four selected levels the minimum excludes payment at that x by CHARGE §3. In particular there is no inference of a payment from a bank of such arrivals.

I cannot force (1). For example taking the entire shift as m, as in [SKEW](SKEW.md) §1, misses the upper cutoff even for `h=1`; taking a small divisor `m≤hv` by a progression in h or v misses the lower cutoff. [FORCE](../z132/FORCE.md) §§1–3's conditional traps at fixed multiples of the least nonresidue warn against inferring square compatibility from activation; they do not address our full price range. Conversely one cannot simply fund a new predecessor by retaining BEND's opening level: at its coefficient-one row with credit A the squarefree lock forces `u=AH` and fixes `D=(AH,x)=A` for the coefficient-one minimizer. More generally the equality case there gives credit `b′A` with coefficient `F′=b′²`, `b′|A`, hence at most `A²=o(H)`. Here one must change the level, as (4) does. No unrestricted third drop at every prescribed prime follows.
