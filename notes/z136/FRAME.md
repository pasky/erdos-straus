# FRAME — determinant two survives a global change of order

## §0

Result: Fix `0<β<λ<1/3`, `0<δ<1−3λ`. At infinitely many primes `p≡1 (2520)` the global minimum of `(D+1)(1+log h)³` over **all** negative labels is attained only at `2f`, with determinant two. The entire sublevel through `(log p)^(1−δ)` has just eight labels, including `2W` with the same determinant, distant only in size (`∼p/(3f)`, signed height `3f`). **Unpaid** means all three tests (2) miss for every positive lift `k≡3 (4)`, `p∤k`, in (4): `±(a/b) f^z mod p`, `1≤a,b≤exp((log p)^β)`, `0<|z|≤(log p)^(1−λ)/log log p`. This includes the stated multipliers on products or quotients of up to `(log p)^β` occurrences from the table with nonzero net f-exponent. No exclusion at `z=0` or beyond the exponent range. These primes are ES-soluble by ★ at g in (6); the **unweighted** minimum is zero at `2g`.

Label: PROVED relative to the inputs in §1: quadratic reciprocity, divisor bounds, Mertens, fixed-AP PNT, log-free density (Gallagher/Bombieri, STEER (7)), Landau–Page, zero-free region and smoothed explicit formula; internal BYPASS §§4,6,8–9 (Opus-reviewed, post-review fixes not re-audited), BLIND, STEER, WILD_ES, POINTWISE_OMEGA10/11, H4_NOT_POLYLOG Lemma 5, ALLOY §2, CROSS §4 and DEDEKIND_ES §4. §§1–2 and the elementary arguments of §§4–5 cross-reviewed. **§3 is a compressed adaptation, not fully audited**: a dedicated analytic check of the new multiplicity moments, f-multiple Hölder envelope, (7) upper sieve and (8) remains outstanding. The potential uses our §3.1 moments, not BYPASS's general §3 alphabet sketch. Clean subsequence of dyads only, not every large N. No prime tuple conjecture or GRH used.

Scope: A counterexample for this **specific weight**, not for arbitrary changes of order or a length objective. The cube enters the level cost `∑ t_d³` in (11): with exponent `0<κ<3(1−δ)` in place of three, already the cutoff for fixed d would budget a term of order at least `L^{3(1−δ)/κ}`, not `o(L)`. No proof or disproof of ordinary ES, even eventually. No priority claim.

Review: Two independent hostile cross-lab Opus reviews of `449823049`, both ACCEPT-WITH-FIXES; fixes below not re-audited.

* [A](../../data/z136/xreview/REVIEW_FRAME_OPUS.md) `f8e725a1f`: §§1–2 including the optimizer and exceptional contacts; §3 pin and exponent bookkeeping, (8) union loss, majorant mean and unit replacement; §4 and selected §5 sieve uses, not the full §5 algebra. Replayed (5) through height 60 at three primes and (3)'s arithmetic at `p=1144081` (not the sublevel claim).
* [B](../../data/z136/xreview/REVIEW_FRAME_OPUSB.md) `29240a98a`: §§1–2,4–5 line by line, including (14)–(15); §3 interfaces and exponent consistency only. Replayed (3) at nine primes, 90 short X/S cases per face, 168 S lifts, identities on 270 solutions and (5) at 179 labels. Neither review re-proved the inherited analytic inputs or five-slot theorem, checked §3 end to end (in particular the divisor moments and (10)), realized the asymptotic sieve or audited priority.

Triage: BARRIER-SCOPED (compare z126 WILD, z127 WILD, z133 CONTRARY, z135 LOGJAM).

STATUS delta: none.

## 1. Exit and result

At a prime `p≡1 (840)` write `χ=(·/p)` and call `1<q<p` negative if `χ(q)=−1`. Use [MIRROR §18](../z111/MIRROR.md) and [AXLE §1](../z135/AXLE.md):

    r=[−p]_q,       s=[−1/p]_q,       D=(rs−1)/q,
    v=(p+r)/q,      u=(ps+1)/q,       u=sv−D,       ru=pD+v.              (1)

Brackets use least positive residues. A negative q at D zero or one pays by the five-slot test; **even** q give AXLE's one-leg target. For a different exit, replace q by k and try **every** divisor split at each of

    X=(p+k)/4,          pS=p(k+1)/4,          pY=p(pk+1)/4.                (2)

Here `k>0`, `k≡3 (4)`, `p∤k`, with **no** upper bound. An exit means a positive solution for `4/p` containing that denominator. Equivalently two positive integers of product dividing `N=pX,pS,Y`, respectively, add to zero mod k. This needs `(k,N)=1`, true on all three faces since `p∤k` and `4X=p+k, 4S=k+1, 4Y=pk+1`. Subtract the displayed reciprocal and reduce the ratio of the two remaining denominators. Conversely if `ab|N, k|a+b`, then `k/N` splits with denominators `N(a+b)/(ka), N(a+b)/(kb)`. This is the ordinary test, not a subgroup or repetition test. For S the p-letter is necessary by size.

A large label need not be expensive to specify. Put

    h(q)=min {max(|a|,b): q≡a/b (p), a∈ℤ, b>0, p∤b},
    E(q)=(1+D(q))(1+log h(q))³.

**Theorem.** Fix `0<β<λ<1/3` and `0<δ<1−3λ`. For arbitrarily large primes `p≡1 (2520)` with a boundary ★ solution (`p=4CV−1−V` from (6)), there is a prime `f≡11 (20)`, `log f ∼ (log p)^λ`, with

    p+5=6 f W,            W≡11 (20).

The **complete** negative sublevel `E(q)≤(log p)^(1−δ)` is

    q         f    2f    3f    6f     W    2W    3W    6W
    D         4     2     3     4     4     2     3     4
    h         f    2f    3f    6f    6f    3f    2f     f.               (3)

In particular `2f` is the unique global optimizer, also if only even labels are allowed. Take **every positive lift** `k≡3 (4)`, `p∤k`, satisfying

    k ≡ ±(a/b) f^z mod p,      1≤a,b≤exp((log p)^β),
    z∈ℤ,             0<|z|≤(log p)^(1−λ)/log log p.                      (4)

Then all three tests (2) miss. In particular **any** of the eight labels, their inverses, and even any product or quotient using up to `(log p)^β` occurrences, can be tried with these signed rational multipliers, provided the net exponent of f is nonzero. Here use `W≡5/(6f) (p)` to collect exponents; constants from the product can be absorbed by using a slightly larger β in (4). The result includes W itself, of order `p^(1−o(1))`; modular division and arbitrary lifts are important. There is no exclusion for arbitrary exponents or products which cancel f. A pure product/quotient of an odd number of these labels cannot cancel f, since each contributes `+1` or `−1` to its exponent.

The pair and the eight shapes at price five come from [z127 WILD §2](../z127/WILD.md). That note uses actual divisors of one shift; (3) compares **all** labels, including ones unrelated to the shift. [z126 WILD §§1,6](../z126/WILD.md) isolates a two on ordinary prefixes; [CONTRARY §§5–7](../z133/CONTRARY.md) gives exclusions on prescribed finite lists of shifts (all remote divisors under Dickson). [FREE §1](../z110/FREE.md) and [BYPASS §§6–9](../z133/BYPASS.md) separate short words by **positive** height. Here the price is the determinant itself, not length, and the obstruction allows growing determinants. The targeted slot veto uses a relative **upper** sieve on the avoided fibre; an absolute exceptional count for a small planted label need not be smaller than the population. Unlike [LOGJAM](../z135/LOGJAM.md) we do not close a pool under unbounded feedback.

**Inputs.** Quadratic reciprocity, divisor bounds, Mertens, fixed-progression PNT. For the sparse fibre and prime transfer we use [BYPASS §§4,6,8–9](../z133/BYPASS.md), specifically the higher moment potential, ordered-square energy (7), local deletion estimate, projection and clean-subsequence arguments, not the general alphabet moment sketch of §3 there. Thus also the cited [BLIND §§2–3](../z111/BLIND.md), [STEER §§2–4](../z111/STEER.md), [WILD_ES §§8,9.3](../z79/WILD_ES.md), POINTWISE_OMEGA10 Lemma 3.1 and Thm 3.4, POINTWISE_OMEGA11 Lemma 1.1 and H4_NOT_POLYLOG Lemma 5 inputs (digit matching, log-free density STEER (7), zero-free region, Landau–Page, smoothed explicit formula). The use of these internal inputs is at their proved interfaces. §5 adapts [CROSS §4](../z121/CROSS.md). The five-slot implication above uses [DEDEKIND_ES §4](../../DEDEKIND_ES.md); no pointwise existence follows from any sieve in this note.

|Screen|Check|
|---|---|
|F1 odd squares|No negative unit at an odd square. Negative signs on the tested periods are essential. No claim about scaled solutions.|
|F2 numerator eight|The boundary uses a divisor 3 mod 4 of `p+1`, and (2) spends divisibility by four. No conclusion at 8/131, 8/241 or on the even-C line.|
|F3 composite zeros|The p-letter, character and split into one or two p-slots use primality, not an assertion at 105 or 4545.|
|F4 restricted primes|Both types and all three slots remain available in the test. No claimed success of ★, López A or a fixed field at 409, 2521 or 3361.|

## 2. A small determinant at a small *signed* height

Here p is prescribed. Write `d=D(q)`. If `h=h(q)` and `100(d+1)h⁴<p`, the reduced representative of that height (unique since `2h²<p`) is **positive**, and one of the following necessary congruences holds. A row is indexed by the indicated data; n is its period. In the last two rows the variables refer to (1).

    A: n=q≤h,   r | dn+1,             p≡−r mod n;
    B: n=u≤h,   s | n+d,              p≡−1/s mod n;
    C: n=rv,    r,v≤h,   (r,v)=1,     p≡−r mod v,   p d≡−v mod r.       (5)

Keep only unit residues with Jacobi sign −1 at the odd part of n. In C require `(d,r)=1`. In each case `χ(n)=−1`: indeed `q u≡1` and `q v≡r mod p`. This ensures the lists contain no unit-square atom. A and B have `n>1`, as does C.

To see completeness, write `q b=i p+ε a`, `u a=j p+ε b` for the representative `ε a/b`, `a,b>0`, `ε=±1`. If either coefficient of p vanishes we have A or B with positive sign. Otherwise both are positive, `q,u≥(p−h)/h`, `s=(qu−1)/p≥p/(5h²)`, `r=(dq+1)/s≤5(d+1)h²`. Now `1≤i≤b` and `i r≡ε a mod q`. Since `ir+a<q`, we must have `i r=a`, `ε=1`; then `iv=b` and reduction forces `i=1`. This gives C including its congruences. Thus a change to a small fraction does not give a new free divisor: it tests a small label, an inverse label or the literal pair `(r,v)`.

### 2.1. The exceptional digit

Use a growing dyadic scale `N<p≤2N`, `L=log N`, and choose

    H=L^(1−δ/2),      T=exp(4H^(1/3)),      log f ∼ L^λ,   f≡11 (20) prime.

Forbid (5) for `0≤d≤H`, using the individual variable cutoff `T_d=exp(2(H/(d+1))^(1/3))` in place of h. Thus `n≤T`. This covers the desired sublevel for large N. We shall pin `p≡−5 mod f` and require that `W=(p+5)/(6f)` have **no prime ≤T**. The second requirement will be imposed by individual residue exclusions, not primality.

For `f|n`, discard atoms incompatible with the pin. The following exceptional contacts may be **left out** of the exclusion list, since every actual trial in them is either impossible or in (3):

* A with `r=5`. Then `q|p+5`, so `q=f m, m|6`.
* B with `v=(u+d)/s=5d`. Here `d>0` and `ru=d(p+5)`. Write `5s−1=i f`, so `u=d i f`, `i|6W` and `i≡4 (5)`. Since `i≤u≤T_d≤T` and W has no prime ≤T, `i|6`, impossible modulo five.
* C with `f|v, r=5`. Now `v=f m, m|6`, so `q=6W/m`.
* C with `f|r, v=5d`. Again `d>0`, so `r|p+5` by coprimality with d. Then `r=f m, m|6`, but `5|v|p+r` forces `m≡4 (5)`.

For the remaining compatible f-multiples the total unconditioned harmonic mass **per d** is `≪ L^C/f²` with some fixed C. In A use `rs=dn+1` with `s=(dn+1)/r`. The classes at f are `r≡5, s≡1/5`, both representatives `≫f` after the omission; `d=0` is impossible. Sum `1/n≤2d/(rs)` over the two progressions. In B `s≡1/5, v≡5d`, again both `≫f`, and `1/n≤2/(sv)` since `n≥f`. In C the two variables are either `v≡0, r≡5` or `r≡0, v≡5d`, both `≫f`. All sums use progressions modulo f with polynomially bounded log ranges. The exceptional rows are omitted only at f-multiples.

Finally `(f/p)=(−5/f)=−1` and `χ(W)=−1` by the product, since 2,3,5 have positive signs. All eight labels have `r=5`, so `d=[−1/q]_5` (the charge is below 5), giving the table since `W≡11 (20)` by `p≡1 (120)`. Their signed heights follow from the literal small fractions `m f` and `5/(m f)` (`m|6`); two different reduced fractions of these sizes cannot be equal modulo p by cross multiplication. They fit the sublevel by `3λ<1−δ`. Comparison within the table for large f gives the stated unique minimum.

## 3. Prime supply with a relative progression bound

Write `β<γ<λ`, `B=exp(L^γ)`, `I=⌈2 L^(1−λ)/log L⌉`. Fix a prime `g≡3 (4)` between `T⁴ f^(I+1)` and twice that quantity; both pins exist by the fixed-progression PNT. In particular `g=N^{o(1)}`. Require

    p≡1 mod lcm(840,9),     p≡−5 mod f,      p≡−1 mod g.                (6)

The g pin gives ★: `p=4C V−1−V`, `C=(g+1)/4, V=(p+1)/g`, with denominators `CV,pC,pCV`. It also gives an even negative `q=2g<p` with **unweighted** determinant zero by reciprocity. The ★ solution's own X and two S labels have residues `(g+1)/g`, g and `1/g` modulo p, all outside (4): their reduced heights are at least g, whereas (12) has height at most `B f^I<g` and cross-products are `o(p)`. The 9 in (6) forces `3∥p+5`, and the 8 forces `2∥p+5`. To ensure the property of W, add `p≢−5 mod l` at every prime `7≤l≤T` other than f, and `p≢−5 mod f²`. At 2,3,5 the desired valuations are already fixed. As in §2.1 forbid the remaining (5) atoms, always with the negative sign filter.

Here are the estimates needed on this family. They are relative estimates, with the *same* density on both sides. On unbounded dyads there is a further fixed progression through (6) of modulus `M=f g M₀=N^{o(1)}`, with M₀ supported through `Y=L^K` for a large fixed K. Let `θ=N^{−o(1)}` be the probability of avoiding all remaining atoms on the uniform unit fibre, and `𝒫` the primes in this progression meeting the avoidances in the dyad. Then

    |𝒫| ≫ N θ/(M L),
    #{p∈𝒫:p≡z mod d} ≪ (N θ/M) 2^{ω(d)} (M,d)/d + N^{o(1)}            (7)

for **every** `d≥1,z`, with uniform error. Also for all `p∈𝒫`,

    gcd(M₀, a p+c) ≤ f^.01                                             (8)

whenever `(a,c)=1`, and each of `a,|c|` is a positive integer ≤B times a power `f^i`, `0≤i≤I`.

### 3.1. Selecting the fibre

We give the changes to [BYPASS §§4,8–9](../z133/BYPASS.md), including the cost of the new determinant list. Put `b=L^(1−δ/4)`, `η=1+1/log L`, `ρ=(3/4)log η`. Condition only on the small part of (6) to start. For fixed `d` from (5), the multiplicity at n is bounded by

    τ(dn+1)+τ(n+d)+τ(n).

Its harmonic sum through `exp t` is `≪(1+t)² L^{o(1)}`, and each fixed positive integral moment in harmonic measure there is `≪(1+t)^{O(1)} L^{o(1)}`, uniformly for `0≤d≤H`. Indeed below `2H` use the divisor bound. On a dyad of scale `J≥H` these linear arguments are `O(J²)` and except for the constant 1 have at most one root per modulus. Count divisors through `O(J)` for the first moment, costing `O(log(2J))` harmonically per dyad. For a fixed higher power of τ, discard the bounded number of primes above J and group the rest into consecutive maximal blocks of product ≤J; consecutive blocks have joint product >J. Thus the power is bounded by a constant times a fixed larger power of τ of one divisor ≤J. Sum over these divisors by the root bound and harmonic divisor moments. The same estimates hold with `V^{o(1)}` in place of `L^{o(1)}` whenever `V≥b/2`.

First take only f-free tests, including the single-prime tests above b. Here and below f-free refers to the period. Their total multiplicities `N_n` satisfy

    ∑_{P⁺(n)≤2V} N_n^a / n ≪ H^a V^{o(1)}      (V≥b/2)

for every fixed integer `a≥1`. This follows from the moment bounds by summing norms over d, first through `log n≤log³(2V)` and then on doubling log ranges by Cauchy with the Rankin harmonic tail `≪(log(2V))^C exp(−log n_min/log(2V))` on each range. Here `P⁺` is largest prime factor. Thus BYPASS §4's a-copy potential on whole prime coordinates applies: for sufficiently large fixed `a>32/δ` its initial tail above b is `≪∑_{V} H^a V^{1−a+o(1)}=o(1)` over doubling V starting at b. Explicitly, the additional factor `τ(n)^c` for fixed c in the potential sum costs at most `(∑ N_n^{2a}/n)^{1/2}(∑ τ(n)^{2c}/n)^{1/2} ≪ H^a V^{o(1)}` for the weighted sum `∑ N_n^a τ(n)^c/n`, with every sum over `P⁺(n)≤2V`; the second moment factor is polylogarithmic in V by Euler products.

Draw independent Haar square units through b, conditioned at each on (6) where relevant and on avoiding the single-prime `−5` tests there. These are possible (at `l≥11` remove at most one of `(l−1)/2` residues). The probability of any unit class mod m on those primes is `≪8^{ω(m)}/φ(m)` with an absolute constant, including the 9 condition. This is the bound required in the potential proof; all small (5) tests already miss by sign. Condition on initial potential ≤1, costing a bounded factor. Continue uniformly on the retained sets of BYPASS §4 up to Y, without prescribing further signs. This gives a path avoiding every f-free test supported there, still with

    Pr(path ≡ z mod m) ≪ 8^{ω(m)}/φ(m)         (P⁺(m)≤Y).                (9)

In particular (8) holds with probability `1−o(1)` even using **all** of the chosen local digits: at fixed `(a,c)`, a divisor m of the linear form must be prime to a. Sum (9) with weight `m^(1/log Y)` over m supported through Y; the Euler product is `≪(log Y)^C` by Mertens. Thus the union loss is `≪ B² (I+1)² (log Y)^C exp(−.01 log f/log Y)=o(1)`.

For clarity we detail the projection estimates. As in BYPASS §8 let

    Z_E = η^{ω(n)}/φ(n) · ∏_{l^v∥n, l≤Y} ∑_{i=0}^v φ(l^i) [path agrees with E mod l^i]

at a test E of period n. Delete incompatible tests at f and multiply `Z_E` by `f−1` on remaining f-multiples. This majorizes `x_E=η^{s_E} Pr(E)` on *every* uniform fibre fixing any initial segment of the path at each prime and both large pins; `s_E` counts primes with free digits used by E. Write `n_Y` for the Y-smooth part. For fixed d the expected sum of `Z_E(1+log n_Y)` **before pins** is

    ≪_σ L^σ t_d²,             t_d=1+log T_d,                         (10)

for every fixed `σ>0`. Indeed the harmonic multiplier in expectation is bounded by a constant times

    V_n=η^{ω(n)}(n/φ(n))(1+log n_Y) ∏_{l^v∥n,l≤Y}(1+8v).

Its fixed moments through `exp(2t_d)` are `≪ t_d L^{o(1)}` by Euler products: primes ≤Y cost powers of `log Y`, above Y the first-prime coefficient is `1+O(1/log L)`, and `1+log n_Y≪τ(n_Y) log Y`. Apply Hölder exactly as in BYPASS (12) to the multiplicity to power `1−a′`, the multiplicity to power `a′`, and `V_n` with exponents `1/(1−a′),2/a′,2/a′` for sufficiently small fixed `a′>0`. At compatible f-multiples instead use `a′=1/4` and §2.1 for the first factor. Even **after** the pin, summed over d these cost `≪L^C/√f`; the extra test at f² costs `O(1/f)`. Single-prime tests away from f cost at most powers of `log L` by Mertens (for those through Y use `log n_Y≤log Y`).

For f-free terms BYPASS (13) gives

    𝔼 ∑_{l>Y} (∑_{E:l|n_E} Z_E)² ≪_K L^{C₀}/Y,

with `C₀` independent of K. Indeed a pair at m,n costs `≪V_n V_m (n_Y,m_Y)/(nm)` by (9). For `l>Y` dividing n, the sum of `(n_Y,m_Y)/m` over `m≤T, l|m` is `≪ (1+log T)τ(n)/l` by expanding the gcd. Use `2xy≤x²+y²` at `x=N_n V_n,y=N_m V_m`, the moment bounds and `ω(n)≪log T`.

Choose K large. Hence one path has (8), total f-multiple envelope ≤`ρ/2`, each f-free load at `l>Y` at most `ρ/2`, and total envelope weighted by `1+log n_Y` and additionally by `1+log n` bounded by

    O_σ(L^σ ∑_{d≤H} t_d³) = O_σ(L^σ H log(2H)).                     (11)

This is Markov on the total bounds, not simultaneous selection separately for each d. Start with (6), and whenever a prime ≤Y has total incident free load >ρ, fix one further digit there along the path. Each log cost is charged to its incident envelopes times `log l/ρ` as in BYPASS §8, with at most `ν_l(n)` charges per test. There is no deterministic true test: the path avoids the f-free ones and f-multiples have total envelope <1. Thus we get M and the required uniform fibre. With `σ<δ/4`, `log M=o(L)`, and `∑ x_E (1+log n_E)=o(L)`. The local lemma there gives `θ≥exp(−4∑x_E/3)=N^{-o(1)}`.

### 3.2. Relative counting, including the upper side

The ordered-square minorant of BYPASS §6 has level `exp(o(L))`: (11) suffices and the extra log-level cost is `O(log² T)=o(L)` since the number of tests is `T^{O(1)}`. On the fibre it has mean at least `.99 θ` and absolute mean at most `1.03` times its mean. Extend by zero off the fixed unit fibre. The first estimate of (7) follows by the **clean subsequence** transfer of BYPASS §8 with `N=U^A`, U an unbounded clean scale and A sufficiently large fixed. Indeed the combined conductors are `exp(o(L))≤U`, each character coefficient is bounded by `1.03` times the extended mean, and the smoothed primitive log-prime errors sum to less than `1/5` of the principal scale on those dyads. All event and fixed primes are below N, and the extended mean is at least `.99 θ/φ(M)`. No appended prime is needed to ensure size on a dyad.

For the **upper bound**, impose an extra progression of step d. Drop every test using free digits at a prime dividing d. The remaining avoidance probability `θ′` is at most `θ exp(4ρ ω(d)/3)` by local deletion. Its indicator F on the remaining unit fibre has a nonnegative majorant with mean `≤2θ′`, of the same level order. In detail let `I_i` be its forbidden indicators ordered as in BYPASS §6, and `G_i` earlier avoidance on `I_i=1`. For J tests use their truncated orthogonal projections `u_i` constructed after (7) there, so

    𝔼[I_i (G_i−u_i)²] ≤ .01 θ′/(J+1)³.

Use the square `(1−∑ I_i u_i)²`. It is one on avoidance, and on a hit `∑ I_i G_i=1`, so Cauchy gives the mean bound. The square is a combination of at most `N^{o(1)}` congruence cells with absolute coefficients `≤N^{o(1)}`: for components through modulus `D=N^{o(1)}` there are at most `∑_{m≤D} m` digit subsets (at a given m, at most `∏ 2^{ν_l(m)}≤m`), each component has sup norm ≤m by inclusion-exclusion of conditional expectations, and after multiplication by `I_i` it is constant on cells through modulus `m n_i`. These bounds survive summation and squaring.

To count **integers**, at every prime off M replace a nonunit by an independent uniform unit there, taking the expectation of the majorant. This preserves nonnegativity and the majorant's value on every prime in the dyad, since only primes below N are used. It still gives a cell expansion with the same bounds: a unit residue indicator mod `l^e` becomes itself plus `[l divides the input]/φ(l^e)`. On any compatible progression combining M and d, all used free digits are uniform over a full period with this replacement, since none uses a prime of d. Counting each cell costs at most one rounding error. Hence the count is at most `2θ′ N/[M,d]+N^{o(1)}`, with brackets here denoting lcm. Since `exp(4ρ/3)=η<2`, this proves (7).

## 4. Paying after a fractional change: the small tests

We exclude (2) **uniformly** over the reduced residues

    k ≡ C/Q mod p,      (C,Q)=1,      (|C|,Q)=(a F,b) or (a,b F),
    1≤a,b≤B,       Q>0,      F=f^i,    1≤i≤I.                            (12)

Here F is a power, unrelated to the avoidance indicator. This covers (4) and the product assertion: the labels are congruent to `m f` or `5/(m f)` with `m|6`, and `γ>β`. In §§4–5 an exclusion is either an impossibility or a deletion of `o(|𝒫|)` primes in total. Powers of B and L are `f^{o(1)}`. Put `P₀=N θ/M`; then `|𝒫|≫P₀/L`, `P₀=N^{1−o(1)}`.

We use this direct consequence of (7)–(8). For a form `A p+c` as in (8) with `f∤A p+c, g∤A p+c`, one may exclude divisors m of its value with

    f/6≤m≤N^.6,       m in a given class mod f.                        (13)

Indeed `(m,A)=1`, and the sum of `1/m` over the indicated m is `O(L/f)`. By Cauchy with `∑_{m≤N²} 4^{ω(m)}/m≪L^4`, (7) costs `≪ P₀ f^{−.49+o(1)}+N^{.6+o(1)}`. This works over `B^{O(1)}` choices of forms and classes. We use (13) with `Q p+C` for **positive** C in (12).

**Short k.** Write `Q k=α p+C`. If `α=0`, then `k=m F`, `m≤B`. Treat all such k. On X or Y write the budget away from p as `A D V`, with

    X: A+V≡0  or  A+pV≡0 (k);        Y: A+V≡0 (k).

Modulo f, `4ADV≡−5` on X and `≡1` on Y. In the first congruence one may eliminate either A or V, obtaining `4D V²` or `4D A²` congruent to 5 on X or −1 on Y. In the second one has `A≡5V`, and the two eliminations give `4D V²≡−1, 4D A²≡−25`. The equality `A=5V` is impossible: `k|p+5` since V is a unit at k, so `i=1` since `f∤W`, and then `m|6W` and `m≡1 (4)` force `m=1`; but `5∤p+f`. Thus in each case the **two smaller factors** x,y satisfy a unit congruence mod f with at most two choices of either given the other, and `max(x,y)≫ f^(1/3)`. Indeed if D is largest use `A≡−V` or `A≡5V` with `A≠5V`, giving `max(A,V)≥f/6`. In the quadratic tests no exact equality with the right side is possible (5 is not a multiple of four; −1 and −25 are negative). Their harmonic cost is `≪L² f^(−1/3)` by summing first over the larger. There are finitely many orderings.

For fixed x,y require `4xy|p+k` or `4xy|pk+1`. The first gives a class mod `4xy`; so does the second since k must be a unit there. Neither form is divisible by f or g by (6) and size. By (8) the gcd loss in (7) is at most `f^.01`. Since `xy≤N^{2/3+o(1)}`, the resulting cost over all short k is

    ≪ P₀ f^{.01−1/6+o(1)} + N^{2/3+o(1)},

by Cauchy with the harmonic moments of `4^{ω(xy)}`. This proves both full exclusions, using no primality of the remaining factors.

For S write `4DAV=k+1`, `k|pV+A`. At `i≥2` there are `F^{o(1)}` triples by the divisor bound. Each prescribes p mod k. Since `(M,k)≤fm`, (7) costs `≪ P₀ f F^{−1+o(1)}+N^{o(1)}` for each m,F, negligible even after summation. At `i=1` the equality `A=5V` again implies `k|p+5`, hence `m|6`, `m≡1 (4)` and `m=1`; then `5∤f+1` rules it out. Thus `max(A,V)≥f/6`, and the other factor times D is `O(B)`. But `4D V²≡1/5` or `4D A²≡5 mod f`, respectively, is impossible for that smaller factor by size and integrality.

## 5. All remaining lifts, without an upper bound on k

Use the elementary split of [ALLOY §2](../z135/ALLOY.md), with notation changed. With `(U,V)=1`, `U+V=e t`, the triples and equations are

    II: D U V, p D U t, p D V t;       4D U V=p+e;
     I: D U t,   D V t, p D U V;       4D U V=p e+1.                     (14)

In this section D is the common gcd, **not** the determinant; h in §§5.1–5.2 is a signed integer quotient, not the height function. The three letters `U,V,t` are pairwise coprime. All three and D are units mod p: in II `p/4<DUV<p/2` by the reciprocals and `t≤U+V≤UV+1`; in I use the equation and the p-free legs. For completeness, clearing denominators gives one or two p-multiples. In II write the two as `p G U,p G V`, and x for the third. Then `e=4x−p`, `e G UV=x(U+V)`, and `(e,x)=1`, giving `x=D U V, G=D t`. In I write the two p-free slots as `G U,G V` and the other as `p x`. Now `p|4x−1`, and `e=(4x−1)/p` gives the same cancellation. In particular `e≡3 (4)` in both. All presentations with `p∤k`, allowing exchange, are

    X-II: k=e;            S-II: k=4D U t−1 ≡ U/V (p);
    Y-I:  k=e;            X-I:  k=4D U t−p ≡ t/V (p).

These follow by substitution. In particular a II p-slot cannot be Y since its S label is a unit. Throughout (12) both `|C|,Q≤B f^I=N^{o(1)}`, and `α≥1` after §4, so `k≥N^{1−o(1)}`.

### 5.1. Type II

On X, order `U≤V`; then `D U t≤2DUV/k=N^{o(1)}`. We have `k<p`, `α=N^{o(1)}`, and

    p=(4D t U−1) k−4D U².

Substituting `Q k=α p+C` and comparing the coefficient of p (all other terms are `N^{o(1)}`) gives `α=1, Q=4D t U−1, C=4D U²` by coprimality. But `Q≤B` gives `C=4DU²≤4(DU)²≤4B²<f`, too small for (12); `f|Q` would require `C≡5 (f)` since `p≡−5`, impossible for a multiple of four at `C≤B`.

On S exchange the legs and invert the residue if necessary, so `U≥V`. It suffices to exclude `U/V≡C/Q (p)` with either sign as in (12), irrespective of the size of the exchanged label. If equality holds over the rationals, `U=C, V=Q`. Then `e≡5 (f)` and `et=m F+n`, `1≤m,n≤B`, with n the smaller of C,Q. For `i≥2` there are `F^{o(1)}` choices for e at fixed m,n,F. Each requires `p≡−e (F)`, so by (7) the same total exclusion as on S in §4 applies. For `i=1`, since `e≡3 (4)`, `e≥f+5`, so `t≤2B` and `5t≡n (f)` forces `5t=n`. Now `t|m f` and `(t,m f)=1`, so `t=1`, `e=m f+5`. This gives

    6W=m(20D−1),

impossible since `m|6` but `m≡4 (5)`.

Otherwise write `Q U−C V=h p`. Since `D U V<p/2`, we have `U≥N^{1−o(1)}`, `V,D,|h|≤N^{o(1)}`, `h>0`. Thus

    (4D V h−Q)U=h e−C V.

If the coefficient on the left vanishes, then `h e=C V`, `Q=4D V h`. As `(e,V)=1` and `(C,Q)=1`, this forces `h=V, e=C`. Use `t e=U+V` and `p+e=4DUV`: we have `U≡−V (e)`, hence

    e | p+4D V² = p+Q.

For `f|C` this requires `Q≡5 (f)`, so `Q=5`, impossible since `4|Q`. For `f|Q` we have `f|D V`, forcing `C=e≡5 (f)`, again impossible since `C≤B` and `e≡3 (4)`.

If the coefficient is nonzero, `e≥N^{1−o(1)}` and `t≤N^{o(1)}`. Multiply by t to get `((4D V h−Q)t−h)U=(h−Ct)V`. Thus `h=Ct`, `Q=C(4D V t−1)`, and `C=1`. This gives the actual smaller S label `4D V t−1=Q=b F`, excluded in §4. This proves the S assertion including exchanges.

### 5.2. Type I, X

Put `j=4D V t−p`. By (14)

    k V=p U+t,    j U=p V+t,    e j=4D V²+1,    k j=p²+4D t².

Both k and j are positive `3 mod 4`. As `t≤U+V`, `k≥N^{1−o(1)}` gives `V/U≤N^{o(1)}` and `j≤N^{1+o(1)}`, so `D V t≤N^{1+o(1)}`.

First suppose `Q t=C V`. Then `t=C>0, V=Q` by coprimality. We have

    U j=p Q+C,    p+j=4D Q C,    U=e C−Q.

Hence `j≡5 (f)`, so `j≥f+5`. Also `e≡1/5 (f)` by `pe+1=4DUQ` if `f|Q`; thus `U≡C/5 (f)` in that case, and `U≡−Q (f)` if `f|C`. In the first case `5U=C` would force `U=1, C=5` since `(U,t)=1`. Then `e=(1+b F)/5`, forcing `b≡4 (5)`, and `kQ=p+5` gives `b|6W`, impossible. Thus in both cases `U≥f/6` for large f. The smaller of `U,j` is `≤N^{1/2+o(1)}` and lies in one of these two specified classes. Apply (13) with `Q p+C`; the form is prime to f and g since `Q,C` are coprime, `p≡−1 (g)`, and `Q,C` are distinct and below g.

Otherwise put `h=Q U−α V=(C V−Q t)/p`, nonzero. We have `|h|≤N^{o(1)}` by `D V t≤N^{1+o(1)}`. If `Q t≥p/2`, then `D,V≤N^{o(1)}`, so `e j=4D V²+1` makes e and j small. Also `p+j=4D V t`, so

    (4D V h+Q)p=4D C V²−Q j.

This forces `h<0, Q=4D V (−h), C V=(−h)j`. Since `(j,V)=1` and `(C,Q)=1`, `C=j, Q=4D V²`. Then `j` is the other direct X label. If `f|C` this is a short excluded label; if `f|Q`, then `5≡j=C (f)` by `p+j=4D V t`, impossible. It remains to consider `Q t<p/2`, which requires `|C|V≥p/2` and hence `D,t≤N^{o(1)}`.

If `α≤N^.1`, reducing (14) mod e with `U≡−V` gives

    e | 4D h²+(Q+α)².

This would imply `U+V=e t≤N^{.2+o(1)}`, contradicting `4D V t>p`. Otherwise `k≥N^{1.1−o(1)}` and `j≤N^{.9+o(1)}` by the product. As before

    (4D t h−C)p=C j−4D Q t²,

so `C=4D t h, h j=Q t`. Since `(j,t)=1`, `(Q,C)=1`, we have `C=4D t²`, `Q=j`. If `f|C`, then `p+j=4D V t` gives `j≡5 (f)` with `j≤B`, impossible. If `f|Q`, this again supplies a short excluded X label at j.

### 5.3. Type I, Y, including the very large lifts

Here `k=e`, `U≤V`, and `U+V=t k`. Use the complementary label

    j=(4D U²+1)/k=4D t U−p>0,        j≡3 (4).

We have `D t U≤2D U V/k≪N` and `D t² j≪N²/k`. First let `k>N^{1+.05}`. Then the residue in (12) gives

    p | Q j²+4D t²(Q−C j),

by squaring `j≡4D t U mod p`. The right side cannot vanish. Indeed `(j,4D t)=1` by the displayed formulas (p does not divide `4Dt`), so in that case

    C/Q = (j²+4D t²)/(4D t² j)

is already reduced. If `Q≤B` this gives `C≤B²+B`, and if `C≤B` it gives `Q≤B^(3/2)`, both impossible in (12). There are at most `N^{.95+o(1)}` triples `(D,t,j)` by the product bound and only divisor choices for p. This exclusion uses no bound imposed in advance on k.

Otherwise `1≤α≤N^{.05+o(1)}`. As in CROSS (4),

    4D U(Q U−α t j)=j(C−α j)−Q.                                     (15)

If the right side is zero then `j|Q`, `C=α j+Q/j≥2√Q`, and `Q U=α t j`. Thus `Q=b≤B`, `C=a F`, `U=α`, `t=Q/j` by coprimality (`(α,Q)=1`, `(U,t)=1`). For each `j|b` the integer `α=(C−Q/j)/j` is fixed and at least `F/(2B)`. We require `α|p+j`. Since `j≡3 (4)` it is neither 1 nor 5, so f and g do not divide `p+j` by (6). By (8) the gcd loss in (7) is at most `f^.01`. Since `2^{ω(α)}≤F^{o(1)}`, summing over (12) and these j costs `≪P₀ f^{−.99+o(1)}+N^{o(1)}`.

For nonzero right side, fix (12) and α. Through `j≤N^{2/3}` (15) leaves only `N^{o(1)}` divisor choices for `D,U` per j, then determines t and p using `p=4D t U−j`. This costs `N^{2/3+.05+o(1)}` including the choices of α and (12). For larger j one has `D t²≤N^{1/3+o(1)}`. Fix such `D,t`; put `G=α D`, `l=G t²−Q`. Then

    G(V−U)²=l k²+C k−α.

Negative l is impossible. At zero there are only divisor choices for `(D,t)` since `α D t²=Q`; each allows at most `N^{.525+o(1)}` choices of `V−U`, each fixing k. At positive l put `R=2lk+C, Z=V−U, J=C²+4α l`. Then `R²−4G l Z²=J>0` and `J≤N^{1/3+.10+o(1)}`. On any dyad `R∼R₀` all fractions `Z/R` are distinct since J is fixed and positive; they lie within `O(J/R₀²)` of `1/√(4G l)` and are spaced by at least `1/(4R₀²)`. Thus there are `O(1+J)` choices per dyad. Summing over the `N^{1/3+o(1)}` choices of D,t, then over α and (12), costs `≤N^{2/3+.15+o(1)}`. All costs in §§4–5 together are `o(|𝒫|)` by (7). This proves the theorem. ∎

## 6. What remains

At each selected p, even if a search can change order anywhere inside (3), a payment via (2) requires leaving the indicated signed rational neighbourhoods modulo p. This includes disjoint or overlapping root payments whose output is (2) at such a label. The veto is on arithmetic payments, not on modular roots. No product or sign inference is made across shifts. The counting variable in §§3–5 is p only to construct soluble counterexamples to a method; no lower bound for solutions at a prescribed prime is inferred.

For the unweighted problem the global comparison still missing is the decisive one. A trial at `D=2, q=2Z, r,s≡1 (4)` need not supply even one of the tested exits, but if **no smaller D exists anywhere**, a contradiction or an exit beyond (4) could still follow. The constructed primes have an explicit smaller D far away in signed height. Neither (5) nor the sieve gives a way to force such a remote label, or a payment there, at a hypothetical failure.
