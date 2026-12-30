# COST — using a second CM count to screen the middle coefficients

## §0

Result: At a prescribed large hard prime, an extra bank on `b²+q` leaves only A in Type II and q in Type I at SCALE's middle level (exact Type II minimum, unrestricted minimum `>p^{1/8−ε}`). Separately, a new exception bound for unrestricted locks charges the credit to a divisor count; factoring the opening debt gives a density-one lock through every fixed exponent below 1/6, even within subpower progressions.

Label: CONDITIONAL on (CM) in §2 (the split-residue estimate of [SCALE](../z131/SCALE.md) §2 with subpower support and test norms and translated strips), relative also to Dirichlet GRH as in SCALE §0, its standard prime-character estimate, the order class number formula, quadratic reciprocity, quadratic ideal factorization, divisor bounds, Mertens, PNT and SCALE §§3–5 as specified. Section 6 also uses Elsholtz–Tao Prop. 1.7 for the Type II upper bound. The counting-to-debt deductions are not formalized. The GLN comparison is a budget, not adoption of an external result.

Label (§§7–8 separately): PROVED elementary (including the divisor bound) for §7 (9)–(11), relative to Mertens and the upper linear sieve for (12); relative also to Dirichlet GRH, its prime-character estimate, CRT, PNT, reciprocity, Erdős–Turán and [CHARGE](../z129/CHARGE.md) §3 for the §7–8 supplies. No CM assumption there.

Scope: New populations at fixed p. In §§1–6 the exact minimum is **within Type II** over all its coefficients at the middle level, not an unrestricted lock there or at the first or last level. Sections 7–8 use different levels. No theorem on a prescribed arrival; no ES lower bound. No effective onset, priority claim or independent audit of the analytic inputs.

Review: none.

Triage: NULL (partial descent; one remaining coefficient for the middle lock).

STATUS delta: none.

## 1. What is bought

Use [SCALE](../z131/SCALE.md) §1: hard prime `p`, `L=log p`, `w=log L`, `Y=√p/L³⁰`, `X=√p/L⁶⁰`. A direct lift at `0<k<p`, `k≡3 mod 4`, `x=(p+k)/4` uses

    T=1 (I) or p (II),     G|x,     k|T+4Gu²,
    d=(u,x/G),     credit Gd,     debt u/d.

**Theorem conditional as in §0.** For any fixed `0<ε<1/8`, at each sufficiently large p there are `p^{1/2−o(1)}` distinct b in `(X,2X)` in the following construction. Take q prime of size `L^{O(1)}`, `q≡3 mod 8`, `N=(p+q)/4`. A form `HC=B²+N` supplies

    b=2B,   36|b,    Y<H<2Y,    C=qD,    A=HD,   q∤bA,
    k=b²+q,    x=qA,    p+4A b²=(4A−1)k.                           (1)

We can take **A squarefree**. At k:

* The only coefficients possible, at **any debt**, are `G=A` in II and `G=q` in I. Here `x=qA` itself is squarefree; there is no restriction on G.
* The minimum over all II is exactly b, attained uniquely at credit A by `G=A`, `u=b`.
* In I the minimum over all coefficients is exactly

      min { z>0 : ∃d|A, (z,A/d)=1, k | 1+4q d² z² }.               (2)

  It is `>p^{1/8−ε}`. Thus the unrestricted minimum exceeds this bound too. A strict competitor to b requires (2); I cannot be eliminated by just another Legendre test on k, since `−q≡b² mod k`.

This works with SCALE's opening `k₀=(p+4H²)/t` for a split prime `t≍L⁸`: the same small-credit guard gives `W=H/(H,(t+1)/4)` at credit ceiling `L²⁰`, and `W|A`, `W/b≫L²²`. The construction releases A on the next step. At `k₂` the least positive `−p mod 4b` we retain SCALE's sign bank and displayed lifts of credit divisible by b and debt `≤k₂/4<b` (both types separately). This gives a strict second drop from the **entire Type II minimum** (not just SCALE's `A|G` restriction). That minimum may still exceed the minimum over both types. The different restrictions do not give [HUB](../z132/HUB.md)'s chain.

The new step is to detect all small **and balanced** divisor squareclasses of A. Mark k by a large product F of split primes; after fixing b modulo F, counting `h|A` by congruences in b alone loses the interval near `h=√A`. In that range **replace H by h in the CM count**, dividing out the content first. The CM packet now upper-bounds forbidden coefficients, not payments. Only after this deletion is it useful to estimate the inverse root problem (2).

## 2. Analytic price

**(CM).** Assume [SCALE](../z131/SCALE.md) §2 (1) with some fixed `δ>0`, still for primitive forms `[H,2B,C]` of determinant N, `N≡1 mod 4` nonsquare, odd H,C, B even, one prescribed triple modulo odd M split for `−N` with `(M,N)=1`, `J=2M²=N^{o(1)}`. Allow `0≤Φ≤1` smooth in any horizontal translate of `|Re z|≤1/4, Im z≥2`, with support height, translation size and fixed-order test norms `N^{o(1)}`. Write `I_J=[Γ:Γ₀(J)]=J∏_{l|J}(1+1/l)`. Per triple the estimate assumed is

    h(−4N) [ μ(Φ)/I_J + O(N^{−δ+o(1)}) ].                          (3)

Here μ is level-one probability area on the strip. This is a mild **extension**, not literally SCALE (1). In its proof sketch translations do not require a change of residues: translates of each strip by the modular group have disjoint interiors, since at height ≥2 a transform with lower left entry nonzero has height ≤1/2, and integer translates are disjoint. Periodize by the specified stabilizer, then use its archimedean isometry as there. Subpower rather than polylogarithmic invariant derivatives still cost `N^{o(1)}`. The underlying period argument still needs scrutiny; assume (3) directly.

**Ledger.** Here is an explicit test of prospective stronger inputs, not an assertion of polynomial-level uniformity. Suppose after the conductor step individual normalized periods are bounded by

    N^{−δ+o(1)} J^β (2+|ν|)^a

with the level exponent β stated separately, in a probability-orthonormal expansion. Use the crude cuspidal count `≪J^{2+o(1)}(2+R)^3` through R from SCALE §2's cell proof (`I_J` copies of height `O(J(2+R))`, cells of side `≍1/(2+R)`); the continuous count suffices with the same bound, by the basis description in §2.1 there (`m²|J`, at most m characters and `τ(J)` indices each, integrating through R). With `4s>2a+3`, Cauchy–Schwarz as in SCALE bounds the normalized error per triple by

    ≪ N^{−δ+o(1)} J^{β+1+o(1)} I_J^{−1/2} ‖(1+Δ)^s Φ‖₂ .          (4)

Indeed the periodized test has probability norm after these derivatives exactly `I_J^{−1/2}` times the one-copy norm. On identical supports the number of triples multiplies **both** main term and error; the relative cost is `N^{−δ+o(1)} J^{β+3/2+o(1)} ‖(1+Δ)^s Φ‖₂/μ(Φ)`. For `H≍Y`, `2B≍X`, smooth inner cutoffs as in SCALE §3 have `μ(Φ)≍X/√p=L^−60` (Jacobian `dH dB/√N H`), and the ratio of norm to mass is `O_s(L^{120s+30})` since one invariant derivative costs `O(√p/X)`. Section 4 will use smaller H and split strips, still at subpower cost.

With these losses and `M=N^{α+o(1)}`, even extrapolating (4) to powers with the same β and subpower test complexity gives a sufficient exponent margin only for `(2β+3)α<δ`. Compare SCALE's proposed `δ=min(δ_MV,25/128)−ε` with hypothetical `δ=1/4−ε` from [GLN](../z132/GLN.md) §3. Even setting `β=0` in the latter gives only `α<1/12` this way. Neither the central-value nor the normalization and uniformity assumptions for that extrapolation are asserted. **All** applications here have `α=0`; any fixed saving works.

## 3. Planting the two sign banks

Choose sufficiently large absolute constants R, K with `K>R+100`, to be fixed after the elementary moment below, and a prime `l₀∈(L^K,2L^K]`. Modify SCALE §3 to take

    q∈(L^{8K},2L^{8K}],   q≡4−p mod 16,   q≡1 mod 3,
    (q/p)=−1,              q≡l₀−p mod l₀²,
    l²∤p+q  for primes 5≤l≤L^R.

Then `N≡1 mod 4`, `N≡2 mod 3`, `l₀∥N`, and `−N` splits at 3 and q. Dirichlet GRH gives q by projection onto the unit class and the negative sign: before the last restrictions the weighted main term is `≫L^{6K}` and error `O(L^{4K+2})`. Each additional forbidden class costs `1/φ(l²)` of that main term plus the same error. The main losses sum to at most `∑_{j≥5}1/(j(j−1))=1/4` and the errors to `O(L^{R+4K+2})`. Choose t as in SCALE §3 (`t≍L⁸`, `t≡3 mod 4`, `−p,−N` split there). All the fixed-sign prime supplies below use its GRH prime-character estimate, not the CM hypothesis.

Use two disjoint squarefree products:

* `P` of `⌊L^.75⌋` primes in `(L²⁰,2L²⁰]`, split for `−N`, with SCALE §3's two bank properties (a negative p-bit, and the two excluded patterns on odd nonsquares through `exp(.01⌊L^.75⌋)` coprime to P). Its proof works unchanged: all character moduli have log `O(L)`, and repeat probability is `o(1)`.
* `F` of `n=⌊L^.65⌋` primes f in `(L⁵⁰,2L⁵⁰]` satisfying

      f≡1 mod 4,    (p/f)=−1,    (q/f)=(−N/f)=1.

  For every odd nonsquare `1<h≤exp(.01 n)` coprime to `q l₀ F`, the signs `(h/f)` are neither all positive nor all negative. Indeed choose f independently among the indicated primes. The sign of h is independent of the four constraints at the squareclass level: `l₀∥N`, `q∤N`, `p∤qN`, `h<p`, and h is positive and prime to `q l₀`. Each prescribed sign has probability ≤.51 per draw for large p by the GRH estimate; if f divides h it cannot supply a unit sign. Union bound over h and discard collisions.

Fix **one** class for B modulo `M₀=9PFq`: zero modulo `9P`, one root of `4B²≡−q mod f` at every f, and one root of `B²≡−N mod q`. Take B even as always. Use (3) at

    M=M₀ q t,     J=2M².

Require H a unit at M, in one root class `4H²≡−p mod t`, B free at t and taking all `q−1` lifts at `q²` with `q²∤B²+N`. Then C is determined. The number of triples is exactly `φ(M₀q) t(q−1)≍M q`; `I_J≍M²` since the prime reciprocal sums are bounded. Hence density `≍1/(M₀t)`. We get (1) with H in the specified interval and at least

    ≫ X/(M₀ L^{10})                                                  (5)

forms, by (3), the support mass and `h(−4N)≫√p/L²` (order class number formula, Dirichlet GRH and Mertens). All sums of packet errors here are `≪p^{1/2−δ+o(1)}`. No restriction that k be squarefree.

There is an absolute C₀, independent of K, for which on this B progression with `q²∤B²+N`,

    ∑ τ(A)² ≪ (X/M₀) L^{C₀} .                                      (6)

Use the block proof of SCALE §5 (4), applied to `A=(B²+N)/q≤p`. Each `j|A`, `j≤p^.1` is prime to `M₀` (at F use `4x≡p`, at q the second digit). The CRT count is `≪Xρ(j)/(M₀j)` where ρ counts roots of `−N`; the same divisor-weighted Euler product costs an absolute log power. Explicitly at primes `ρ(l)≤2`, and for `a≥2`, `ρ(l^a)≤4l^{⌊a/2⌋}`, so the local weighted sum at any fixed divisor power is `1+O(1/l)`. Fix `R>C₀+100`. Delete `l₀|B`; the loss in forms is `≪(X/M₀)L^{C₀/2}/√l₀` by (6) and Cauchy, since H divides A. Thus `q l₀` is coprime to A. This is why the extra q prescription is needed: the squareclass of N would otherwise be invisible to F.

## 4. A second CM count

At each surviving b we want

    e|A,   (e/f)=1 for every f|F    ⇒    e is a square.             (7)

Indeed `(A/f)=−1` at every f. If (7) fails, `h=min(e,A/e)≤√A` is a nonsquare with a constant sign across F, positive or negative. It is odd, prime to `q l₀ F`, and exceeds `exp(.01n)`. We bound b admitting such h by `≪(X/M₀)L^{−D}` for every fixed D. This suffices even in the measure of (5), by (6).

**Small divisors**, `h≤X/M₀`. As in (6), count by CRT. For the sign pattern test just the first `m=⌊L^.6⌋` primes of F. Their product has log `O(w L^.6)=o(n)`, so counting complete periods plus one on each dyad gives `∑1/h≪L 2^{−m}` on the indicated patterns. Also

    ∑_{h≤p} ρ(h)^{3/2}/h ≤ exp(O(√L+w)).

At primes outside `2N` this costs a log power. At primes dividing `2N` the bound of §3 gives local factor `1+O(l^{−1/2})`, and summing `l^{−1/2}` over `O(L)` distinct primes costs `O(√L)`. Hölder thus makes `∑ρ(h)/h` on this set smaller than any inverse log power.

**Balanced divisors**, `X/M₀<h≤√A≤√(p/q)`. Use the form `[h,2B,x/h]`, first dividing it by its content y. Since the outer coefficients are odd, `y|B`, `y²|N`, `(y,M₀)=1`, and the primitive determinant `N′=N/y²` is still `1 mod 4` and nonsquare. In this application y need not have been small a priori. Discard `y>p^.01` first: each such y imposes `y|B` on the original progression, giving a total `≪τ(N)(X/(M₀p^.01)+1)` b. For the rest `N′≥p^{.98+o(1)}` and the splitting at `M₀` is unchanged.

On a dyad `h≍U` the CM coordinates are `−B/h,√N/h`. They have height `≍√p/U`, between 2 and `p^{o(1)}` for large p. Use `O(1+X/U)` smooth strip majorants of width ≤1/2 covering the real range, with smooth height support enlarged by a constant factor; each has mass `O(U/√p)` and fixed invariant derivative norms `p^{o(1)}`. If `U>X`, instead use a single cutoff of width `O(X/U)` (a bounded number of strips near equality); hence total mass `O(X/√p)` in either case. Now B/y is fixed modulo `M₀`, `h/y` is a unit with one of two prescribed sign vectors at F, and the other outer coefficient is determined. There are at most `2φ(M₀)2^{−n}` triples, level `2M₀²`. By (3) with `h(−4N′)≪(√p/y)L^{O(1)}` the main bounds summed over y and dyads are

    ≪ (X/M₀) 2^{−n} L^{O(1)} ,

using `∑_{y²|N}1/y≪L`. The errors cost `≪p^{1/2−.98δ+o(1)}` in total, since all levels, strip counts, norms, numbers of triples and `τ(N)` are subpower. The map for fixed y recovers B and h from the primitive coefficients. This proves the required deletion and (7).

## 5. From signatures to debts

**Squarefree sieve.** It suffices to retain a constant fraction of the original smooth main term in (5), since all §3–4 deletions are little-oh of (5). For `5≤l≤L^R` dividing N we already have `l²∤x`, since `l²∤N`; otherwise `l²|x` requires splitting for `−N`. Primes dividing `9PFq` cannot contribute by construction, nor can 2. At a new split prime apply (3) with `M l²` and the **same test**. For `l²|x` the number of extra triples is `2(3l²−2l)`: two roots for B and `HC≡0 mod l²`, counted by whether H has valuation zero, one or ≥2. The index ratio is `l⁴+l³`, so the main loss is at most `6/l²`. At t use `Mt`; H stays in one unit class modulo t with t lifts, B takes two root classes modulo `t²`, so the main loss is `2/t²` (t pairs originally, `2t` after lifting and an index ratio of `t²`). Even over all odd integers ≥5 the losses sum to `≤6(1/25+∫₂^∞ (2s+1)^{−2}ds)=.84`. The errors are still `≪p^{1/2−δ+o(1)}` in total.

For `L^R<l≤p^.4` not already excluded, count B in the original progression by summing `ρ(l²)(O(X/(M₀l²))+1)`. For primes outside N the root count is at most two. At primes of N it is at most l and there are `O(L)` such primes. The loss is therefore `≪(X/M₀)L^{1−R}+L p^.4` in b, negligible in (5) by (6). For `l>p^.4`, use `B²−m l²=−N` with `m≤p^.2`. Each m costs `p^{o(1)}` pairs by the ordinary Pell bound. Throughout this proof for `U²−m V²=d≠0` at positive m and polynomial heights, use integer factorization if m is square, otherwise at most `τ(|d|)²` ideals of norm `|d|` in the real quadratic field and `O(log p)` possible unit multiples (as in SCALE §4; the conjugate is polynomially bounded too). No dependence on a lower bound for the regulator other than the absolute one.

**Coefficients.** Write `G=q^i e` with `e|A`, `i=0,1`. In I it must have `(G/f)=1` at every f, so `e=1` by (7) and squarefreeness. The choice `G=1` is impossible as `k≡3 mod 4`. In II it must have `(G/f)=−1`, hence `A/e` is square by (7), giving `e=A`. The choice `qA` is impossible since `p≡4x mod k` would make `−1` square. This proves the coefficient assertion. Both surviving classes have roots; in I use `−q≡b² mod k`.

In II at `G=A` and debt `z≤b`, write `u=d z`, `d|q`. Then

    u²−b²=j k,    u²−(1+j)b²=j q,    0≤j≤q².

For `j≠0` the Pell bound removes `p^{o(1)}` b (including all j). Thus `u=b` and the gcd is one.

In I we have (2) exactly. If `u=d z≤p^{.75−ε/2}`, put `j=(1+4q u²)/k≤p^{.5−ε+o(1)}`. The equation

    (2q u)²−qj b²=q(jq−1)

removes `≪p^{.5−ε+o(1)}` b. Otherwise if `z≤p^{1/8−ε}`, then `v=A/d=A z/u≤p^{3/8−ε/2+o(1)}`. Multiplying the congruence by `4qv²` gives

    k | p² z²+4q v² .                                               (8)

Each z,v leaves only divisor-many k and hence b; this removes `≪p^{.5−3ε/2+o(1)}` b. These and all previous power deletions cost negligibly in (5), even with `τ(A)=p^{o(1)}` forms per b. This proves §1's lower bound, and (6) gives `≫X/(M₀ L^{C₀+20})` distinct b up to a constant.

The opening uses precisely SCALE §3's calculation at t and §4's ceiling inequality. To retain its final bank, repeat SCALE §5: each `k₂≡−p mod 4P` has multiplicity at most `τ(x₂/P)` on b, `x₂=(p+k₂)/4`. The `O(X/P)` consecutive-integer second moment there gives at least `(X/P) exp(−O(w L^.65))` distinct levels by Cauchy. To remove failures of sign rank use its same argument on `s≤√(8X)` (one of two sign patterns at P), testing `⌊L^.70⌋` primes once the cutoff `exp(.01⌊L^.75⌋)` is passed. Their product has log `o(L^.75)`; losses `≪(X/P)L 2^{−⌊L^.70⌋}` are negligible even here. Delete `k₂≤3`. Its final `g₂|P`, `a≤3`, `c≤k₂/4` construction now works for each type. This completes the conditional theorem.

## 6. Screens and remaining lock

F1: no negative p-bit at a unit square, nor a split t of class 3 mod 4 there. F2: the factor 4 in (1), the direct-level convention and the square coefficient in the roots are literal; no transport to `8/131,8/241`. F3: prime p is used for the twists and coprimalities, not a criterion at 4545. F4: neither ★, López nor II₁ is supplied at 409, 2521 or 3361. No exclusion of near-square p. Counts fix p throughout; (5) counts only partial lifts. The new sign test is a negative test on coefficients, not a claim that signs select a divisor (FRONTIER §§3–4).

The still-uncontrolled I case for the exact lock is (2) below b, with `u>p^{.75−ε/2}` and (8) too expensive to sum. A failure of this lock is not a payment; even success would not specify `c|x₂/b` in SCALE §6. No conclusion that a better period exponent alone supplies either event.

**Cost of selecting the last correction.** On the population of §5 one can retain `p^{1/2−o(1)}` distinct b with `exp(Ω(L^.75))` available squarefree sign corrections `g₂|P` for each type at `k₂`, yet **at most one** such correction can pay by SCALE's `c|V`, `V=x₂/b`, even considering both types. This does not exclude that one choice.

Indeed exclude `k₂<p^.45` and `ω(k₂)>⌊L^.75⌋/2` before picking one b per surviving level. The latter exclusion costs `≪(X/P)L^{O(1)} 2^{−⌊L^.75⌋/2}` levels by the divisor first moment in this progression (use the block argument of (6) on k₂, coprime to `4P`), negligible by §5. Full sign rank gives the multiplicity by rank-nullity; for each correction the `a≤3` lift is available. At most `p^{2/5+o(1)}` b at fixed p can have **any** paid Type II lift with credit divisible by b: it gives a Type II triple with direct denominator divisible by b, so use Elsholtz–Tao Prop. 1.7 and the divisor bound. The same count excludes all appearances of `pA` in a paid triple for these fixed p,q: `4A−1=(p+b²)/q` is prime to p, so subtracting `1/(pA)` forces a second p-multiple, and A recovers b.

For I, put `G=g₂ a²`. If `c|V`, write `v=V/c`; then `k₂|1+4G(bc/G)²` implies `k₂|p²+4Gv²` by `p≡4bcv mod k₂`. For `c≥p^.2` there are `v≤p^{.3+o(1)}`, only `p^{o(1)}` choices of G, then divisor-many `k₂` and b. For smaller c we have `k₂|G+4b²c²`, so two successes would give `k₂|G₁c₂²−G₂c₁²`. This forces equality by size and thus identical squarefree parts. All these exclusions fit §5's count. The difficulty at this p is precisely selecting the possible exception, or escaping the prescribed lift.

## 7. A different lock count: recover the credit before the complementary label

Here the CM construction stops. We give an elementary exception lemma generalizing [SHOULDER](../z132/SHOULDER.md) §1; the credit need not be small or fixed. This is applicable to **other** launches, not the levels (1) at square-root scale. Reset letters. Keep p prime `1 mod 4` and the direct conventions of §1. Take a Type II lift in [CHARGE](../z129/CHARGE.md) §3:

    kt=p+4R,    R=g U²,   g|x squarefree,   D=(U,x/g),
    W=U/D>1,    Q=gD,    R=QD W².

Then `t=4Q s−1` with s a positive integer: reduce `kt=p+4R` modulo `4Q` and use `k≡−p mod 4Q`, `(p,4Q)=1`. We say this lock **breaks** if a lift of either type has debt `≤W` other than a II lift with `F u²=R`, F its coefficient. As in CHARGE, the latter lifts have debt ≥W: `F=g b²`, `bu=U`, `b(u,x/F)|D`. Thus if unbroken W is the unrestricted minimum and every minimizer has credit divisible by Q, with uniqueness for D=1.

**Lemma.** Impose

    1+16x²W²/k²+4R < k,    4x²W⁴/k²+R W² < k,    8R² W² < k,
    2(t+1)² R² W⁴/k ≤ E < p,         1≤s≤S.                          (9)

Over all direct levels, all Q and all R satisfying these conditions at this p, at most `S E p^{o(1)}` data `(k,t,R)` break. In particular **do not** multiply this bound by the size of the credit interval.

**Proof.** Write the competitor `x=F a v`, `u=a z`, `a=(u,x/F)`, `z≤W`. As in CHARGE §3,

    II: k | v+a z²,          I: k | v−4R a z².

For `v≥k/2` the first inequality in (9) makes I impossible and forces `Fu²=R` in II. For `v<k/2` in II, `a≥k/(2W²)`; hence `Fv²≤(x/a)²≤4x²W⁴/k²`. Multiplying by Fv gives `k|Fv²−R z²`, forcing equality. Then `F=g b²`, `bv=Uz` implies `U|x/g`, impossible.

In I with `v<k/2` put

    j=(4R a z²−v)/k,    m=(Fv²+4R² z²)/k,    n=F j².

Both quotients are integers by the same multiplication. They are positive since `j≥0` and `j=0` would give `R|x`. As in SHOULDER, `m k≤2Fv²` by (9), and

    j F v=(t+1)R z²−m,     n m ≤ 2(jFv)²/k ≤ E.

But `n k=F j(4R a z²−v)≡m mod R`, so

    R | n p−t m,                  Q | n p + m.                        (10)

This version has no extra m on the right of the first divisibility. With n,m fixed (at most `E p^{o(1)}` pairs), the second recovers Q up to divisor-many choices, then s recovers t. Now the first recovers R up to divisor-many choices: `m<p` and `t<p` by (9) and `k≥3` (`2(t+1)²/k<p` and `k<p` suffice), so `np−tm≠0`. All integers here have polynomial size. This proves the lemma.

**Prescribing a factor of the opening debt.** Fix `0<α<1/6`, `Y=p^α`, a subpower cutoff on t, and `r≥1`, `r≤Y`. For all but

    ≪ (1+Y⁸/(p r²)) p^{o(1)}                                        (11)

multiples W of r through Y, **every** integral direct opening `k=(p+4W²)/t` under the cutoff with `(W,x)=1`, `W>1`, has unique unrestricted minimum W at `F=1,u=W`. The `r²` in the denominator is important. Indeed `Q=D=1`, `R=W²`, (9) holds with `E=(Y⁸/p)p^{o(1)}`. In (10) both n and m are units modulo W since `(x,W)=1`, `Fv|x`, `(k,W)=1`, `jk≡−v` and `mk≡Fv² mod W`. Divide n,m by their gcd. For fixed t the reduced pair still satisfies `W²|np−tm`. Count primitive pairs on a dyad `n≍A, m≍B`, `AB≤E` (take lower endpoints). The congruence modulo `r²` makes the determinant of two pairs divisible by `r²`, since `r<p`. Distinct reduced fractions `n/m` in this range have spacing `≥r²/(4B²)` in an interval of length `O(A/B)`. Thus there are `O(1+E/r²)` such pairs. Now use the full `W²` condition and the divisor bound, and sum over dyads and t.

For example, for each `1/7<α<1/6`, **any** `r≍p^{4α−1/2}` leaves at most `p^{o(1)}` exceptions on its multiples. On **every** subpower progression compatible with these multiples and having the opening conditions, the dyad `(Y/2,Y]` has `p^{1/2−3α+o(1)}` such W. For any prescribed r in this range one can actually choose such a progression at each hard p, with a prime `t=p^{o(1)}`, `t≡3 mod 4`, split for `−p`, with `(r,t(t+1)/4)=1`.

**Compatibility detail.** For an arbitrary r do **not** assume the small primes avoid `(t+1)/4`. Put `w=log L`. Require `t≡3 mod 8`, and `t≢−1 mod l` at the odd primes `l|r`, `l≤L²`. Expand by inclusion–exclusion to odd Bonferroni order `2⌈100w⌉+1`, choosing t in `(Z,2Z]` with `Z=exp(w³)`, not necessarily in the smaller band. The split sign and `3 mod 8` have independent main density `1/8`; the excluded primes have factors `1/(l−1)`. By Mertens their sum is `O(log w)` and the product of survival is `≫1/w` (compare with `∏(1−1/l)` using the convergent quotient product). The first omitted term `O((C log w)^j/j!)`, `j=2⌈100w⌉+2`, is negligible. There are `exp(O(w²))` terms, each with log-weighted prime error `O(√Z L²)` by Dirichlet GRH including the split projection. Primes `l|r` above `L²` exclude at most `O(L(Z/L²+1))` integers by counting multiples of l in `t+1`; after multiplication by `O(w³)` this is negligible. Also discard `t|r`. Now prescribe `4W²≡−p mod t` in one orientation and W a unit at every prime of `(t+1)/4`; this gives the claimed progression since `x=k(t+1)/4−W²`. This construction proves the assertion with **subpower** t, not with a guaranteed polylogarithmic t.

**All W in a subpower progression.** In fact the exceptional count for `1<W≤Y=p^α`, fixed `0<α<1/6`, `t≤T=p^{o(1)}`, in **any one** class modulo `M=p^{o(1)}`, is

    ≪_α (Y/M) (1/w + log(MT)/L) = o(Y/M).                           (12)

This controls failure of the implication in (11): the opening must be direct, integral and coprime as specified there. One can therefore take a class ensuring these conditions for a particular t, or count W with **some** failure up to T, not count pairs. This is a fixed-p bound, not an average over p. Compared with SHOULDER the gain is the range, not a power saving on the whole dyad.

To see (12), take `0<δ<min(α/10,1−6α)` fixed. Before the sum over `t≤T`, the `p^{o(1)}` in the proof of (11) can be bounded by `exp(C L/w)` times a fixed power of T, by the usual maximal divisor bound and `E≪T³Y⁸/p`. In particular after that sum the bound is at most

    exp(C L/w) T^C (1+Y⁸/(p r²))

for some absolute C. Take `η=10(C+1)(1/w+log(MT)/L)`, eventually `<δ`. Discard `W≤ηY`, costing `O(ηY/M)` sites. All but `O_α(ηY/M)` sites have a prime divisor `l∈(p^η,p^δ]`: use the dimension-one upper linear sieve on the progression at level `Y^{1/2}` (sifting ratio `α/(2δ)>5`). These primes exceed M, so local densities are `1/l`, with rounding errors at most one per squarefree product, total `O(Y^{1/2})`; the density product is `O_δ(η)` by Mertens. For each remaining W take `r=W/l`, then

    η Y/p^δ ≤ r ≤ Y/p^η.

Summing (11) over **all integers** in this range, without charging the number of possible l again, bounds the remaining exceptions by

    ≪ exp(C L/w) T^C (Y/p^η + Y⁷ p^δ/(η p)) = o(η Y/M).

The first term uses the definition of η, and the second uses `6α+δ<1`. This proves (12). There is no assertion at every W, at the endpoint `1/6`, or that every such debt can be transferred to a smaller one.

## 8. A strict drop with two exact, unrestricted locks

This separate application illustrates the credit count in (10). For every fixed `0<α<1/12` and all sufficiently large hard p, put `X=p^α`. There are `X^{1−o(1)}` distinct b in `(X,2X)` in the following pairs of unrestricted unique minima:

    k₀=(p+4Q²)/l,   (credit,debt)=(1,Q),
    k₁=(p+4Q b²)/t, (credit,debt)=(Q,b),  t=4Q−1,  4X<Q<9X,
    t | p+b²,        Q squarefree.                                   (13)

Both lifts are II and use coefficients `1,Q` and roots `Q,b` respectively. This is a **single** drop, with `Q>2b`. The new exception count extends the direct size test's `1/13` range here (see below); the value of enlarging the scale is methodological, not an ES record.

Take a prime `l≍L⁸`, `l≡3 mod 8`, split for `−p` by the GRH estimate. Put t in one unit class modulo `M=8l rad((l+1)/4)` that forces Q odd and coprime to `(l+1)/4`, `4Q²≡−p mod l`. Indeed at l take one of the opposite roots avoiding `4Q−1=0`. At each odd prime of `(l+1)/4` avoid `Q=0` and `4Q−1=0`. Take `t=Pq` where P is the product of `⌊w²⌋` distinct split primes for `−p` in `(L²⁰,2L²⁰]`, and q is prime, split for `−p`, with `16X<Pq<32X`. Then `P=p^{o(1)}`, `(P,M)=1`, and among q in the required class modulo M there are `p^{α−o(1)}` choices with the sign, uniformly distributed among units modulo P to relative `p^{−α/2+o(1)}` against the common prime main term. This is the GRH estimate in the combined classes, with the p-twist still ramified, followed by partial summation.

We can retain a constant fraction with Q squarefree. For primes `r∤MP`, `r≤p^{α/10}`, the condition `r²|Q` costs `1/φ(r²)` of the common main term plus `p^{α/2+o(1)}` in the count by the same GRH estimate. The sum of main costs is `≤∑_{j≥3}1/(j(j−1))=1/2`; primes dividing MP never divide Q. Above this cutoff the number of possible Q even without primality is `O(X p^{−α/10}+√X)`, by counting multiples. No equidistribution conditional on squarefreeness is needed.

For all but a vanishing fraction of the **original** choices of q, the roots of `−p` modulo t hit `(X,2X)`. Indeed in the uniform choice of root signs, bound the absolute Fourier coefficient at a fixed nonzero frequency by the product of the absolute cosines on the primes of P, dropping the q factor. Each argument is `2π` times that frequency times a fixed unit times `q^{-1}` divided by its prime, by CRT. Over uniform units modulo P its mean is at most `2^{−⌊w²⌋/2}` at any bounded nonzero frequency by independence and the cosine second moment. Use the preceding prime equidistribution, Markov and Erdős–Turán through a sufficiently large **constant** cutoff: the normalized interval has length `X/t>1/32`. This proves the assertion as in [CHARGE](../z129/CHARGE.md) §4. Each b determines t up to divisors of `p+b²`.

At `k₀`, `(Q,x₀)=1` by the prescription at l and `x₀=k₀(l+1)/4−Q²`; CHARGE §3 gives uniqueness since `Q⁸=p^{8α+o(1)}=o(p)`. At `k₁`, `4Q≡1 mod t` gives integrality, and `x₁=QV` with `tV=p+b²`, `(b,V)=1`. Both k are direct by size and parity. Here `R=Qb²`, `W=b`, `D=1`, and the first three inequalities of (9) hold since `k₁≍p/X`, `x₁/k₁≪X`, `R≪X³`; in particular `R²W²≪X⁸`. Take `E=C X^{13}/p` with a sufficiently large constant C in (9). Thus only `O((X^{13}/p)p^{o(1)})` pairs can break, a power saving against the supply: `s=1`, Q and b are determined by t,R. This proves (13). CHARGE's direct size bound instead compares `x₁²R²W⁴/k₁²≍X^{12}` with `k₁≍p/X`.

No local-to-global inference is used: the sign projections in the supplies require a nonsquare p, and (13) uses `4Q−1` and the literal square coefficient 4. The growth rates are asymptotic only, with no conclusion at the restricted-family zeros or for numerator eight; primality is used in (10) and the gcd calculations. The new populations are unpaid and do not supply a divisor at a terminal level.
