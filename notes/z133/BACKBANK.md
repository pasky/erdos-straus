# BACKBANK — one-use products in the group of the actual payment test

## §0

Result (§§1–6): At each sufficiently large hard prime, a one-use prime bank on its own payment integer permits arbitrary unit prescriptions at **any two** primes `u,v|z` in `(W,W²]` selected after arrival. At `t=1` one can credit `16d` with `u|d|z`, `v∤d`, for a drop between unrestricted minima by the factor `16d>16W`, **not** a whole-debt transfer. The guaranteed factor `16W` is `X^o(1)`. Independently of the gcd gain, one can cover every quotient of order `≤exp(.2J)` separately, including the small-prime part B simultaneously with the two primes. Here `J∼(log X)^(3/4)`, `W=exp(10^−6 J)` at the §1 scale X.

Label (§§1–6): The partial transfer and the two-prime prescriptions **without B** are PROVED rel. Dirichlet GRH, elementary [CHARGE](../z129/CHARGE.md) §3, the GRH prime-character estimate as in [CUT](../z132/CUT.md) §§1–2, quadratic reciprocity, CRT, finite abelian Fourier analysis, Erdős–Turán, the dimension-one lower linear sieve, Mertens, PNT, elementary moments and divisor bounds (§5.1). Coverage including B and arbitrary quotients up to that order is CONDITIONAL additionally on Dedekind ERH for all number fields and the uniform Hecke explicit-formula input of [z132 KIT](../z132/KIT.md) §7.2, using Rankin's trick, Kummer theory, Artin reciprocity and conductor-discriminant. As in KIT, the uniform degree dependence of that input is **not independently verified** (here degrees up to `exp(.2J)`); external GRH verification reports as there, unrefereed, deductions not formalized. No Hughes input here. Sources at `64dabdfcc` unless pinned separately. No effectivity or priority claim.

Scope (§§1–6): A new population, not KIT §1's concentrated alternative, and larger than its polylogarithmic scale. B alone does not force any nontrivial divisor of z into the gcd: that requires a full local class. No passage from different subsets in every small quotient to one subset in the full group. Nowhere in this note is ES, termination at one or a minimum over levels claimed.

Result/Label (§§7–8): PROVED, elementary (period interpretation via Elsholtz–Tao and [WILD_ES](../z78/WILD_ES.md) §6). Even near-full credit at a level dividing N times a small modifier is sparse over p, uniformly for the rich arrivals of §1. Separately, for a long bank product M the seven-chart tests at periods **exactly M or 4M** collapse to the standard class; not for arbitrary powers of two times M (see review C for counterexamples at `8M`, `p≡5 mod 8`). Neither excludes exits at other levels or periods.

Result/Label (§§9–12): CONDITIONAL on a supplied KIT §1 bank. Every reduced progression of polylogarithmic modulus has polylogarithmic receivers with full unit coverage by one-use products. General moduli use the analytic inputs above including KIT §7.2; moduli with no prime factor `≤(log log p)^100` (including [HOP](HOP.md) §1's receiver) need only **Dirichlet** GRH given the bank, with the upper and lower linear sieves and Mertens. Uses the prime-fibre idea of [DIRECT](DIRECT.md) §2 at `fd1fde549`. The HOP application adds HOP §§1–2 and their inputs. Its contribution relative to HOP §6 is whole credit `c|H` from the long lift directly into the KIT minimum b.

Scope (§§9–13,17B): Only KIT §1's **banks** branch; occurrence is not established (the diffuse branch may hold instead). Bank construction within that branch uses KIT/CUT's Dirichlet GRH arguments, not Hughes. KIT §1 has post-review edits not re-audited per KIT §0. DIRECT was unreviewed at the cited pin; §9 uses DIRECT §1's application of the CHARGE §3 lock, not a new proof of minimality. At §9's opening we have a guard, not a minimality assertion; the middle c is **not** minimizing. The link leaves b unpaid, and gives no distinctness result on DIRECT §5's earlier locked population. Numerically vacuous (§11).

Result/Label (§13): A separate join to HOP §6, CONDITIONAL on a supplied KIT §1 bank via §§9–11's sifted argument at the rough modulus kn (Dirichlet GRH, upper and lower linear sieves and Mertens), HOP §§1–6 with their applicable inputs (not FALL), and CHARGE §3. Only the suffix is a path of minima.

Result/Label (§§14–16): PROVED rel. Dirichlet GRH, HOP §7, CHARGE §3, CRT, Cauchy, Hölder, Erdős–Turán–Koksma, elementary differencing, rational additive Weil and interval completion, plus the lower linear sieve and Mertens for §16's rough variant. The modified long path at unrestricted minima credits a divisor exceeding the preceding debt's `.525` power except on the last partial step (`.5005`). The following **whole** move uses an **exhibited** minimizing lift.

* §17A, ending at scale `Y/(log Y)^10` for every sufficiently large hard prime, **no bank assumption**: CONDITIONAL also on CUT's full §§2–4 proof inputs and their rescaling here (§17A), including internal adaptations of Hughes. No reproof of these inputs.
* §17B, ending at `b≍L^1000`: CONDITIONAL instead on one supplied KIT §1 bank and the unsifted §§9–11 and §16 rough inputs, including Dedekind ERH, Kummer and KIT §7.2's uniform Hecke estimate, lower linear sieve and Mertens. No Hughes given the bank.

HOP citations use final `2e0e6fdf4`, including §2's exclusion of `r|p+1`, the §4 lock bounds `O(p^.28),O(p^.88)` and §§5–7's minimizer clarifications. See HOP §0 for its own reviews; these changes preserve the joins. The scales are numerically vacuous: HOP's `p^.02≥L^10000` alone needs `log p` on the order of eight million or larger. These are jointly constructed paths, not a continuation rule or whole credit throughout.

Review: Independent cross-lab Opus, all ACCEPT-WITH-FIXES (sibling and review links resolve on integration).

* [A](../../data/z133/xreview/REVIEW_BACKBANK_OPUS.md) `406fc1a0a` and [B](../../data/z133/xreview/REVIEW_BACKBANK_OPUSB.md) `ee834aaee` at `b75bf05ae`: §§1–6 including arithmetic, lock hypotheses, arrival and deletion estimates, Kummer twists, order sums and coverage. Toy identities and Fourier checks; B also checked 12 toy minima.
* [C](../../data/z133/xreview/REVIEW_BACKBANK_OPUSC.md) `dace4af89` at `aff767eaa`: §§7–8, §0 additions and §5.2 cleanup. Toy counting checks and independent seven-row replay, including 96 cases in the size range; flagged the overbroad odd-part wording, now restricted to M or 4M.
* [D](../../data/z133/xreview/REVIEW_BACKBANK_OPUSD.md) `73dbfd730` and [E](../../data/z133/xreview/REVIEW_BACKBANK_OPUSE.md) `b55598455` at `642ebe5f0`: §§9–12 and §0 additions, including both pool laws, Gram bound, HOP and DIRECT interfaces; toys included both lifts, D's sifted means and E's subset transform. HOP was pending at D's comparison pin; the original §9 citation was `8b49e6278`.
* [F](../../data/z133/xreview/REVIEW_BACKBANK_OPUSF.md) `277a22be8` and [G](../../data/z133/xreview/REVIEW_BACKBANK_OPUSG.md) `874726b27` at `d3012fea6`: §§13–17 and §0 additions including the HOP modification (original pin `05aa09888`), pair arcs, moments, both endings and CUT's parameter interface. Exponent and lift replays; G tested six coprime pairs. Not a full internal re-audit of the CUT rescaling or its inherited proofs.

No independent verification here of the CHARGE proof, KIT bank supply, CUT/WIDE/Hughes internals, uniform Hecke input, external formalizations, asymptotic-scale numerics, effectivity or priority. Post-review fixes, including the sharper dependency split and final HOP compatibility language, not separately re-audited.

Triage: NULL (pointwise partial payment, exhibited bridge and terminal whole transfer); §§7–8 BARRIER-SCOPED.

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|Primes `3 mod 4` split for `−p` are needed in the bank and at launch; impossible for odd unit squares.|
|F2 numerator eight|The coefficient 4, its square property, and the label `4H−1` enter the locks and payment. No extra even coefficient assertion or prediction at 8/131 or 8/241.|
|F3 composites|Primality in gcds, p-twist and locks. No claim at 4545.|
|F4 restricted|Not even an integral solution is asserted, much less ★, López or II₁ at 409,2521,3361.|

Except for §7's upper bound over inputs, sampling fixes p, including near squares. Section 8 uses primality for `(a,M)=1`; the successful class is square-obstructed by the Type II test, not a prediction of success on any control input. There is no pooling across shifts. For the **equidistribution** assertion in §§1–6, the same primes are letters for characters of the target group and moduli fixing two classes of its defining integer. Those classes cancel a real twist in §5.2. The two-prime credit needs neither this step nor B; the full B2 test remains.

## 1. Statement and order of choices

Take p prime in `{1,121,169,289,361,529} mod 840`. At each direct `0<k<p`, `k≡3 mod 4`, set `x=(p+k)/4`. Minimize over positive integral lifts

    T=1 (I) or p (II),     G|x,     k|T+4Gu²,
    d=(u,x/G),     credit Gd,     debt u/d.

Take any real X with

    exp((log log p)^8) ≤ X ≤ p^.04,
    L=log p,   s=(log X)^(1/8),   J=2⌊s^6/2⌋,
    W=exp(10^−6 J),     K=exp(.2 J).

Thus `L≤exp(s)`; the estimates are uniform as s grows and numerically vacuous. For example §4's Rankin exponent is asymptotic to `s log s/1600` against `10s`, and inserting the crude factor-count bound in (3) gives an exponent of order `10^13 s^5` to absorb in a margin below `.014J`. These comparisons do not give a sufficient onset. Use `P` for a product of J distinct primes `r∈(exp(20s),2exp(20s)]`, all `≡−1 mod 64`. We can choose these r and one more prime `h∈(exp(21s),2exp(21s)]`, `h≡p mod 64`, all split for `−p`, **before** choosing the arrivals. Set `A=hP`, `Q=1024X/A`. In particular `log A=(20+o(1))s^7`.

There are `≫ X 2^J/(A s^18)` pairs `(z,q)` of an integer `X<z≤2X` and a prime `Q<q≤2Q`, `q≡−1 mod 64`, with

    b=16z,   N=p+64z²,     m₀=Aq|N,      H=(m₀+1)/4.

They give the two Type II unrestricted minima of §2 with (exhibited credit, minimum debt) `(1,H) → (H,b)`, `H>4b`. The integer z is odd squarefree, free of primes `≤W`, with at least two distinct prime factors in `(W,W²]`. A given z has at most `O(L/log X)` such q, so there are `X^{1−o(1)}` distinct b.

**Tied coverage.** For a `1−o(1)` fraction of these pairs (uniform weights), put `G_z=(ℤ/z)^×`. For each `t=1,h` take the actual one-use divisors of N

    m=t q ∏_{r∈S} r,       S⊆{r:r|P},   |S| even.                      (1)

In **every** quotient of `G_z` of order `≤K` these products attain every class, with relative error `o(1)` from uniform under a uniform even subset. In particular use the projection to the product of **all** primary components of `G_z` at primes `≤exp(s)`, called B below. One may simultaneously prescribe the reduction modulo **any two** primes `u,v|z` in `(W,W²]`, subject only to compatibility with B. This is coverage on the quotient image, not independent values on a product with common factors. The subsets may depend on all these choices.

Thus at `t=h` one can force `m≡−p mod 64` and `−p` on B and at both u,v by a single subset. The other prime components are still open. At `t=1` one can force `m≡−1 mod 64`, `−1` on B and at u, and a prescribed value **different** from `−1` at v compatible with B. This gives another Type II minimum with credit `16d` and debt `z/d`, where `u|d|z` and `v∤d`. The guaranteed drop factor is `16d>16W`, with `16W=X^o(1)`; at least v remains unpaid. This is **not** another strict whole-debt drop in CUT's sense. No old denominator is required to remain fixed.

The extra content over a planted example is freedom to select u,v **after** the arrival. Their full local classes give the gcd information. B alone forces no such factor: at every prime of regular z the projection to its small-prime part has nontrivial kernel (§4). Prescribing B in addition gives no extra guaranteed credit.

## 2. Arithmetic transfer, before any average

At each retained `(z,q)` we require some prime `L⁸<t₀≤L¹⁶`, `t₀≡3 mod 8`, with `t₀|p+4H²` and `(H,(t₀+1)/4)=1`. Then the first two levels and lifts are

    k₀=(p+4H²)/t₀,        G=1,   u₀=H,
    k₁=(p+4H² b²)/m₀,     G=1,   u₁=Hb.

Indeed `4H≡1 mod m₀` and `4N=4p+b²`. Both levels are `3 mod 4` and direct, with `H≥256 X`. We have `t₀ x₀=p(t₀+1)/4+H²`, and `x₁=H V`, `m₀ V=p+H b²`, giving the indicated credits and debts since `(b,V)=1`.

Here is the payment test for **any** m of (1). At `t=h`, `m≡−p mod 64`. A hit `m≡−p mod z` gives `m≡−p mod 4b` and hence, at

    k′=m,      x′=(p+m)/4,      G=16,     u′=z,

we have `b|x′`, `k′|p+4G(u′)²`. This is a Type II lift with exact credit b and debt one. Explicitly put `V′=x′/b`; then `k′|V′+z` by multiplying by `4b` and using `(m,4b)=1`. With `j=(V′+z)/k′`, the denominators are `x′, p b j, 16p V′ j`. Here `m≤2048 X<p` and `k′<k₁`. This is the complementary orientation of [z131 MICRO](../z131/MICRO.md) §5 (with the extra divisibility for credit b, as in the FREESLOT exchange).

At `t=1`, `m≡−1 mod 64`. Use instead

    k₂=N/m,      x₂=(p+k₂)/4,     G=16,     u₂=z.

Indeed `m x₂/16=p(m+1)/64+z²`, so `16|x₂` and `d=(z,x₂/16)=(z,(m+1)/64)`. This is a direct level since `m≥Q` and `N=p+o(p)`, and the lift has credit `16d` and debt `z/d`. Here too a full `−1 mod z` would pay, but is never available in (1) at `t=1`: `m+1<z` (§6). Thus the debt exceeds one even without prescribing v; `v∤d` gives the stronger lower bound v. The coefficient-one lift with root `4z` has exactly the same debt since `(4z,x₂)=4d`.

At all three large levels `k₀,k₁,k₂`, the unrestricted lock [CHARGE](../z129/CHARGE.md) §3 applies in the indicated unpaid cases to the coefficient-one lifts. In its notation `k≥p^{.96−o(1)}`, `x/k≤p^{.04+o(1)}`, `R≤p^{.16+o(1)}`, `W_lock≤p^{.04+o(1)}` and both left sides of (2) there are `≤p^{.56+o(1)}`. Thus the credit `16d` refers to an actual minimizer at k₂. There is no need to identify the minimum by a lock at the hypothetical paid level.

## 3. Arrivals for each choice of P

We adapt [KIT](../z132/KIT.md) §2 and [CUT](../z132/CUT.md) §2. We give the parameters to separate the incidence and ambient measures. There are enough r and h by the ordinary GRH weighted prime-character error `O(√Y log²(YD))` at scale Y and modulus D, projecting the fixed class and the splitting sign (the p-twist is nonprincipal, `L≤e^s`). The same projection and partial summation give `≫Q/log X` eligible q split for `−p` in their specified class, relatively equidistributed on units modulo A and separately at the odd launch moduli `≤L³²`. Relative errors are `≪(A+L³²)L²(log X)^{O(1)}/√Q=o(1)`; no independence between these two tests is used.

A positive fraction pass the `t₀` test of §2. As in CUT, the split primes `t₀≡3 mod 8` in the indicated range with bounded `∑_{l|(t₀+1)/4}1/(l−1)` over primes l have reciprocal mass `≫1`. Indeed the total mass before the restriction tends to a positive constant by GRH; primes `l>L` cost `O(1/L)` per t₀, and for `l≤L` the reciprocal t₀-mass in `−1 mod l` is `O(1/(l−1))` by GRH. At each t₀ choose a root `4H≡1+Aq` of `p+4H²≡0 mod t₀` avoiding the zero class for q (at most one orientation fails). Exclude `1+Aq≡0 mod l` at all `l|(t₀+1)/4`; l is odd and all primes of A exceed t₀. Thus the relative mass is `≫1/t₀` and the joint upper bound for two different t₀ is `O(1/(t₀t₀′))` keeping just their root classes. Cauchy–Schwarz proves the assertion.

For each integer `1≤d≤W^110` coprime to A, measure the discrepancy on `[0,1)` of the `2^(J+2)` roots `a/m₀` of `64d²a²≡−p mod m₀`. Averaged over the original eligible split q it is `O(W^−999)`. In fact in Erdős–Turán at frequencies through `⌈W^1000⌉`, omit the q and h factors of the absolute CRT cosine product. At most `O(J/s)=o(J)` primes r divide a frequency. On averaging over q modulo P the remaining cosine factors use independent uniform units up to relative `o(1)` in the nonnegative average. The multiplier d merely permutes them. At each r the average square is `≤1/2` by summing the nontrivial doubled frequency, so the mean product is `≤(1+o(1))2^{−(J−o(J))/2}`. This beats the asserted saving even with the harmonic frequency loss. Consequently off `o(Q/log X)` primes all these discrepancies are `≤W^−500` by Markov and a union bound. Intersect with the launch successes.

For each surviving q sum the following count over **all unordered pairs** of distinct primes `u,v∈(W,W²]`. Count z divisible by uv with `z²≡−p/64 mod m₀` in the interval of §1, sieving out prime divisors `≤W` not dividing A (the others are automatically excluded). For squarefree `a≤W^100` supported on these sieving primes the count at `d=uva` is

    2^(J+2) ( X/(m₀uva) + O(W^−500) ).

The dimension-one lower linear sieve at level `W^100` therefore gives `≫2^J/(uv log W)` survivors, using Mertens and the negligible summed error. Summing over unordered pairs costs a bounded reciprocal factor from below by Mertens. A survivor is counted `O(s⁴)` times at most since `Ω(z)≤2·10⁶ s²`. Thus there are `≫2^J/s^10` distinct z per q. This gives `≫X 2^J/(A s^18)` incidences, counting `(z,q)` once even if multiple launches work. For a fixed z the bound `O(L/log X)` on q follows from `q|N` by size.

**Existence alone.** Even `S=∅, m=q` can give *some* such drop. In the launch count also require `q≡−1 mod u` for some prime `W<u≤W²`. The second moment over `(t₀,u)` still gives a positive proportion: these additional primes exceed all launch moduli, their reciprocal mass is bounded above and below by positive constants, and for coincident u or t₀ charge its reciprocal only once. The same GRH projection works through `L³² W⁴` as this is `X^o(1)`. Remove discrepancy failures as before. Choose a different v in the band not dividing `q+1` (there are only `O(log X)` prime divisors to avoid), then use the fixed-pair sieve count above. This plants `u|d, v∤d`, with the §2 lock, but does not permit arbitrary post-arrival choices.

For deletions use the ambient mass

    M=2^(J+1) X/A,      z∈(X,2X],   z²≡−p/64 mod A.                 (2)

The residue condition gives precisely `2^(J+1)` classes. A deletion of `O(M exp(−5s))` z costs `o(M/s^18)` pairs, including the full q multiplicity and without averaging p. We may restrict the ambient count to `W`-rough z (all prime factors `>W`) when convenient. We have **not** used the incidence bound for an average of a character on q chosen after z.

## 4. Regularity of the modulus z

Off `O(M exp(−5s))` ambient W-rough z, the following properties hold. Write y for prime factors of z.

1. z is squarefree; every divisor `d>√X` has a prime `y>A^10`.
2. For distinct `y,y′|z`, `(y−1,y′−1)≤exp(10s)`.
3. For each y the part of `y−1` supported on primes `≤exp(s)` is `<exp(s³)`.

**Proof.** Throughout, each class in (2) allows `≤3X/(Ad)` multiples of d when `(A,d)=1, d≤X/A`; otherwise a nonunit d gives no multiples. For squares `y²>X/A` use the absolute count `≤2X/y²` without classes. Summing these bounds proves squarefreeness off the allowed exceptions.

For the remaining assertion of 1, greedily extract a divisor of a putative smooth d between `X^(1/4)` and `X^(1/4)A^10≤√X`. Its reciprocal sum over all `A^10`-smooth integers that large is `o(exp(−10s))`: use Rankin with `α=log(s)/(2 log(A^10))`, obtaining

    X^(−α/4) ∏_{l≤A^10, prime} (1−l^{α−1})^−1.

The log of the product is `O(√s log s)` by Mertens, while `α log X≫s log s`.

For 2 we adapt KIT §7.1, allowing overlap with A. For integers `r> X^.05` the count of z having two distinct primes `1 mod r` costs `O(X^.95 (log X)²)` without classes, by `∑_{1<y≤2X, y≡1 (r)}1/y≪(log X)/r` even ignoring primality. For `exp(10s)<r≤X^.05` and dyads `y∼U, y′∼V` (`∼` means `(U,2U]`), put `D=UV≤2X`. If `D≤X/A`, use `O(U/r), O(V/r)` choices and count multiples of their product in each class. This costs `O(X/(A r²))` per class. Otherwise fix `e=z/(yy′)≤2X/D`, a unit mod A, and impose the product class on `yy′` by characters ψ modulo A, dropping distinctness and the size coupling **before** the expansion. If ψ is not induced from `gcd(A,r)`, the sum of ψ on primes in either dyad in `1 mod r` is `O(√U (log X)^3)` or the V analogue by GRH projection (all twists nonprincipal). At most `(A,r)` characters are exceptional. For these use only the integer counts `O(U/r), O(V/r)` in `1 mod r` (if a dyad contributes, its upper endpoint exceeds r); no prime main term with denominator `φ(r)` is needed. Thus the count per e and class is

    ≪ D (A,r)/(φ(A) r²) + √D (log X)^6.

Here `A/φ(A)=1+o(1)` and

    ∑_{r>exp(10s)} (A,r)/r² ≪ exp(−10s) + ∑_{a|A, a>1} 1/a ≪ exp(−10s)

by expanding the gcd. The square-root error summed up to `X^.05` is power-saving since `D>X/A` and `A=X^o(1)`. Sum over e and `O((log X)²)` dyad pairs, proving 2.

For 3, a violation supplies a smooth `d|y−1` with `exp(s³)≤d≤exp(s³+s)` and largest prime `≤exp(s)` by greedy extraction. Its reciprocal sum is `≪exp(−s²+O(log s))` by Rankin with `α=1/s` as above. Count y on each dyad `U≥W` (dyads starting at W). For `2U≤X/A` count multiples of y per class, with `O(U/d)` choices. Otherwise fix `e=z/y≤2X/U` and impose the class of y modulo A and `1 mod d`; they are coprime moduli. By GRH this costs `O(U/(φ(A)φ(d))+√U (log X)^3)` per e and class. The error survives summing over **all** `d≤exp(s³+s)=X^o(1)` and `d/φ(d)≪log X`. This proves 3. ∎

Call such W-rough z regular. Every divisor f of regular z satisfies, with λ the exponent of the unit group,

    φ(f)/λ(f) ≤ ∏_{y<y′ | f} (y−1,y′−1) ≤ exp(O(s^5))=exp(o(J)),      (3)

where the product uses pairs of prime factors (check prime valuations). Thus for a fixed order `j≤K` there are `≤j exp(o(J))` characters of order dividing j on f, by the cyclic factor of order λ(f). The full B of §1 has order `≤exp(O(s^5))` by 3. Its joint image with the u,v components has order at most `|B| W⁴<K`. For v the projection to the smooth part of `(ℤ/v)^×` has nontrivial kernel, by `v>W` and 3. Thus there are compatible prescribed values at u,v as claimed, including the choice different from `−1` at v.

## 5. The same primes on both sides of the character test

For each sign `ε=±1` put

    F_ε(χ)=∏_{r|P, prime} (1+ε Re χ(r))/2.

We show that P can be chosen so that over regular z in (2),

    ∑_z ∑_{χ mod z, 1<ord χ≤K} ∑_ε F_ε(χ)  ≤  M exp(−.28J).          (4)

Use the primitive conductor d of χ. Since z is squarefree this is the product of the primes with nontrivial local characters. All letters are units.

### 5.1. Small conductor

Draw the J primes r independently uniformly in the stated split class, conditioning on distinctness (probability `1−o(1)` for distinctness). Keep h fixed. For `1<d≤√X` restrict to possible d, hence coprime to A (all d-primes exceed W) and satisfying (3). Each primitive character χ of such d has mean `o(1)` on the prime pool by GRH: its conductor is odd coprime to p, and after the class and splitting projections each twist remains nonprincipal. The relative error is `≪exp(−10s)(L+log X)^2 s=o(1)`. Thus `E F_ε(χ)≤2^{−J}exp(o(J))`, using nonnegativity before conditioning. Regardless of P, at most `3M/d` ambient z are multiples of d. Divide by the P-dependent M **before** averaging. By (3) the number of characters per d to charge is `≤K² exp(o(J))`. Summing the harmonic cost gives the expected small-conductor part of (4), normalized by M, at most

    exp((.4−log 2+o(1))J).                                          (5)

The bound on d only uses necessary conditions independent of the random P.

**Two-prime version without §5.2.** To prescribe only the two coordinates u,v in §1, count just conductors `1<d≤W⁴<√X` with prime factors above W, using at most d characters per d. The same argument bounds the normalized expectation by `W⁴ 2^{−J+o(J)}` without (3). Thus (4) for this restricted list follows for some P even without regularity deletions. The Markov and Fourier steps of §6 apply to the image modulo uv (order `≤W⁴<K`) for every eligible pair u,v, chosen after arrival. This uses only the Dirichlet inputs; squarefreeness if desired follows separately from the elementary square deletion in §4.

### 5.2. Large conductor and the Kummer twist

Fix P. If `d>√X`, pick a prime `y|d`, `y>A^10`, by §4. Write `z=f y` and `χ=χ₀ θ`, with χ₀ modulo f and θ a nonprincipal character modulo y. We can sum over every such possible y. Fix `f≤2X/A^10` coprime to A satisfying (3), a character χ₀ of order dividing `j≤K`, and a local order `2≤a|j` for θ. The y-interval is `(U,2U]`, `U=X/f≥A^10/2`. Drop all regularity, coprimality with f and order restrictions other than these before the nonnegative upper count; extend the displayed products by the separate evaluations even if `y|f`.

Delete the factors at `r|a` in F (they are ≤1); the remaining index set I has size `J−o(J)` since `log a≤.2J`, `log r≥20s`. Expand the product on I. Its constant coefficient is `2^−|I|`, the sum of absolute coefficients is 1, and all nonconstant terms are phases times `θ(B_c)`,

    B_c=∏_{r∈I} r^{c_r},   c_r∈{−1,0,1},    c≠0.

We claim that summing each such term over y satisfying `(fy)²≡−p/64 mod A` and over local characters θ of order a costs in absolute value at most

    O(2^(J+1) √U exp(O(J))).                                        (6)

For `a>2` project each of the `2^(J+1)` classes by Dirichlet characters ψ modulo A. The needed input is the estimate of KIT §7.2 with a **change in nonprincipality**. Over `E=ℚ(ζ_a)` the a-th power residue symbol of `B_c` defines a Hecke character η of exact order a, since a prime of nonzero exponent is unramified in E and has valuation ±1 there. For complex conjugation σ, `(B_c/σ𝔶)_a=σ((B_c/𝔶)_a)` by conjugating the defining residue congruence with rational radicand. Thus η on conjugate ideals is its inverse. But `ψ∘Norm` is invariant under that operation. Hence `η·(ψ∘Norm)` cannot be principal when `a>2`, **even though the primes in the radicand divide A**. As in KIT, prime ideals of degree one over an unramified y correspond to `y≡1 mod a` and enumerate all characters θ of exact order a on `B_c` including multiplicity.

For clarity we assume the uniform primitive nonprincipal Hecke GRH bound of KIT §7.2: the log-weighted sum over prime ideal powers in the dyad is

    ≪ √U (log(|disc E| Norm 𝔣)+[E:ℚ] log(2U))²

also on partial dyads, 𝔣 the conductor. Reducing the exponents mod a gives a positive integral radicand of log `O(a log A)`, so the relative discriminant has norm of log `O(a³ log A)` by the binomial polynomial discriminant. Conductor-discriminant, `log|disc E|≤a log a` and the norm-lift modulus `A𝒪_E` give a bound `√U exp(O(J))`. Removing prime powers, higher degrees and imprimitive or ramified factors and partial summation preserve this bound, as in KIT (at most `O(a√U log²(2U))` for powers and higher degrees; primes dividing aA are below U). This proves (6) in this case.

For `a=2` nonprincipality can fail. The summand is `(B_c/y)`. Split y into its two odd classes modulo 4 and apply ordinary reciprocity. In each class it is a constant sign times the product of `(y/r)` over the nonzero exponents. The allowed classes of y modulo A pair by flipping **one** of these local roots, keeping every other coordinate fixed. As `r≡3 mod 4`, this changes the sign. Thus the prime main terms modulo `4A` cancel and the GRH errors imply (6). This argument would not work on an arbitrary single root class.

For the constant coefficient the count uses also `y≡1 mod a`. For an **individual class modulo A**, imposing `1 mod a` is either inconsistent or gives one class modulo `lcm(A,a)`. This can cost a factor `φ((A,a))` over the coprime estimate. We therefore account for that factor in the order sum below. The constant term costs at most

    2^−|I| 2^(J+1) [ O(U φ((A,a))/φ(A)) + √U exp(O(J)) ],             (7)

by ordinary Dirichlet GRH and exactly `φ(a)` characters at a prime `1 mod a`. The modulus is `≤AK` and the absolute error allows the character count.

For fixed f, summing over the possibilities `j,χ₀,a` costs `≤K² exp(o(J))` even **with** the weight `φ((A,a))`. Indeed by (3) and `τ(j)=exp(o(J))` uniformly for `j≤K`, it suffices to bound

    ∑_{j≤K} j (A,j) ≤ K ∑_{d|A, d≤K} d ⌊K/d⌋.

The number of such divisors is `exp(o(J))`: each uses `O(J/s)` primes out of `J+1`. This gives the claim. In (6)–(7) the square-root errors are power-saving relative to `2^(J+1) U/A` even after `exp(O(J))` losses since `U≥A^10/2`, `log A/J→∞`. Summing over f costs only `O(log X)` after division by M. This proves the bound (5) for large conductors uniformly in P. Together with §5.1 and `.4−log 2<−.29` this gives (4) for some choice of P. ∎

## 6. What is forced, and what is not

Use the P just selected. By (4) and Markov, off `M exp(−.04J)` regular z the **inner sum** is at most `exp(−.24J)`. Delete these and the exceptions in §4 by the incidence bound following (2). For any q at a retained z and either t, the Fourier coefficient of uniform (1) at χ has absolute square at most `2(F_+(χ)+F_−(χ))`: expand the even-subset projector into the two products with factors `(1±χ(r))/2`; the multiplier `tq` contributes only a unit phase. For each quotient of order `≤K`, all its nonprincipal characters pull back to the list in (4). Cauchy bounds the sum of the absolute nonprincipal coefficients by `√(2K exp(−.24J))=o(1)`. Orthogonality gives the relative error in §1. No averaging of the target class is needed. The choices of u,v, quotient, t and compatible classes can all follow the arrival. This completes the proof.

**Limit.** At `t=h` the full `−p` hit is sufficient for ordinary payment, but (1) supplies only `2^(J−1)=X^o(1)` choices while `φ(z)=X^{1−o(1)}`. Although one subset hits all the indicated small-prime components at once, an unfunded residual group of size `X^{1−o(1)}` remains. At `t=1` even the magnitude is an obstruction to the full `−1` hit here: `m≤2048X/h<z−1`. There is no such magnitude argument for the complementary target `−p` because `p mod z` is not controlled. The residual is a **single-class** question, not a request for surjectivity. In fact at most 32 integers in the range `1≤m≤2048X` can be `−p mod 64z`. Any one-use family from a single `m₀≤2048X` has only `X^o(1)` labels by the divisor bound. This counting limit alone does not exclude hitting one class. No uniformity for rare concentrated z in KIT is inferred.

## 7. Pressure test: the partial drop cannot usually end near one on the same integer

**PROVED, elementary, independent of the analytic inputs.** Outside

    ≪ T exp(−c (log log T)^6 log log log T)

primes `T<p≤2T`, the following holds simultaneously for **all** X in §1 and all `X<z≤2X` with `N=p+64z²` divisible by J distinct primes in `(exp(20s),2exp(20s)]` (no class or splitting condition). Put

    E=exp(.2 s^6 log s).

There is no positive k satisfying both

    k/(k,N) ≤ E,                  z/(z,p+k) ≤ E.                     (8)

In particular no direct level dividing N times a multiplier `≤E` credits even a divisor of z of size `≥z/E`, by **any** lift of either type: every credit divides x. This rules out either full payment class in §2 even using all divisors of N. Namely `m≡−p mod z` gives `k=m` and `m≡−1 mod z` gives `k=N/m`. For the exhibited §2 lift at k₂ it also gives `z/d>E`, since `d|(p+k₂)`. This is a restriction on using one rich arrival, not an ES exceptional-set estimate. It is an upper bound over inputs, not an application of an average to a prescribed p. At a hypothetical failing prime we make no sparsity inference.

**Proof.** Group z into dyads `(Z,2Z]` meeting the stated ranges, set `σ=(log Z)^(1/8)`. Then `σ≥(1−o(1))log log T`, `s=σ+O(σ^−7)` and `Z≤2(2T)^.04`. Relax E to `D=exp(.25 σ^6 log σ)`. Choose `n=⌊.5 σ^6⌋` primes in `(exp(20σ)/2,4exp(20σ)]` dividing N, with product B. We have `D,B=Z^o(1)` and `(z,N)=1` by primality and size. We count possible p with such a B, retaining the coprimality condition where needed.

Write `k=r l`, `l=(k,N)`, `m=N/l`, `d=(z,p+k)`, `z=e d`; then `e,r≤D`, `d|p+r l` and `d|m+r` by multiplication by m and cancellation of p. At least one of l,m is `≤2√T`.

* For small l impose `p≡−r l mod d` and `p≡−64z² mod lcm(B,l)`. The moduli are coprime with product `≤2Z·B·2√T=o(T)`. Thus the count is `≪T/(d lcm(B,l))`. Summing over `d∈(Z/e,2Z/e]` costs a bounded harmonic factor. The l-sum of `1/lcm(B,l)` is `≪τ(B)log T/B` by expanding `(B,l)≤∑_{a|B,a|l}a`. This costs `≪T D² τ(B) log T/B` in total.
* For small m write `m=j d−r`, `j≤3√T`, `m≥j d/2` as `Z/D≫D`. Impose only `p≡−64z² mod lcm(B,m)`, costing `≪T/lcm(B,m)`. For each `a|B` and fixed j,e, with `g=(j,a)`,

      #{d∈(Z/e,2Z/e], 1≤r≤D : a|jd−r}
           ≤ (D/g)(Zg/(ea)+1) ≪ DZ/(ea).

  Therefore after expanding `(B,m)` as above and using `1/m≤2e/(j Z)`, the d,r sum costs `≪T D τ(B)/(B j)`. Summing j,e gives the same bound as for small l.

Finally `∑_B τ(B)/B≤C^n/n!` by the bounded harmonic sum over the band (even ignoring primality for that sum). Its log is `≤−(3+o(1))σ^6 log σ`. This pays the `D²` loss, the remaining log and the `O(log T)` possible dyads. ∎

Thus a full exit in either stated class on such a rich integer at **every** large hard p is false: the successful p in a dyad must lie in the indicated sparse exceptional set. This does not exclude a method targeting just a sparse set of p. For §1, **existence** of rich z is pointwise relative to the stated inputs. This is different from the KIT concentrated outcome, whose occurrence itself need not be typical.

## 8. The class for a long bank period

**PROVED, elementary.** Let `p≡1 mod 4` be prime, `a=4g z²>4`, g positive squarefree, `b=4g z`, `a<p`, `M|p+a`, `M>a^9`. Some row in the [seven-chart table](../z78/WILD_ES.md) §6 succeeds with period M or `4M` **if and only if**

    M≡−1 mod b.                                                     (9)

Here success means the indicated period tests, not that every solution has such a period. In KIT §1's concentrated case `b_i=4g z`, every bank subproduct of at least 21 q's (also with P adjoined) satisfies the size hypothesis for large p, since `q>X^.9` and `a≪X²`. The assertion concerns those products as entire periods M or `4M`; it does not address multiplying by additional even powers or other modifiers. In §1 of the present note the **short** products (1) do not satisfy the size hypothesis.

**Proof.** M is odd, `(a,M)=1`, `p≡−a mod M`. Use u,v for the positive coordinates called a,b in the linked table; c,d,e,f are as there. For the only odd period row II2, `M=4u c d−1` and `u≡a c mod M`. Write `a c=u+j M` with `j≥0` since `u<M`. If `j=0`, then `4a|M+1`, giving (9). Otherwise `3u d j≤a` since `M≥3u c d`, and

    c(4u d j−a)=j−u.

Here `c>a` by size, so `u=j` and `a=4u²d`. Squarefreeness of g gives `g z|u d`, hence (9). Conversely for (9) use II2 with `u=z, d=g, c=(M+1)/b`. This gives the standard [MICRO](../z131/MICRO.md) §5 payment, without requiring the extra factor four for full credit in §2.

For the remaining rows the period must be `4M`.

* **I1.** `M=u d`, `f|4uM+1`, `f=a+jM`, `j≥1` since `f≡3 mod 4`. Write `(4uM+1)/f=(1+tM)/a`, `t≥1` by reducing modulo M. Thus `(4a−d j t)M=d(a t+j)` and `d j t<4a`, giving `M≤4a(a+1)`.
* **II1.** `M=u v`, `e|u+v≤M+1`, `e≡a mod M`, `e≡3 mod 4`, impossible.
* **I4.** `M=u v`, say `u≤v`, `a e=1+tM`, `t≥1`, `c e=u+v`. Hence `c t u≤2a`, `(ctu−a)v=a u−c`. A negative coefficient would require `c>au≥a>ctu≥c`. For a positive coefficient `M≤4a³`. Otherwise `c=a u`, `u²t=1`, so `a|M+1`, giving (9).
* **I2.** `M=u c f`, `f=a+j u c`, `f|a u−c`. Here and in I3 and II3 below the analogous j cannot be zero since the last factor is `3 mod 4`, and `j<0` would give `M<a²`. Thus `j≥1`, `f>c`, and `t f=a u−c` with `t≥1` (c odd). Then `t j c<a` and `u(a−t j c)=a t+c`. Consequently `u c≤2a²`, `f≤a+a·2a²`, too small.
* **I3.** `M=c d f`, `f=a+j c d`, `j≥1`, `e f=a²+4c²d`. Set `t=j e−4c`; then `t f=a² j−4a c`. At zero, `4c=a j` would make `a/4>1` divide f. For `t>0`, `c d<a²`, `t<a²/(cd)`, `j≤4c+t≤5a²` and `M≤6a^6`. For `t<0`, `|t| j d<4a` and `c(4a−|t| j d)=a²j+|t|a`. Since `f` is odd we have `4|e`, hence `4|t`. Thus `j d<a` and `4a−|t|j d≥4`. Consequently `cd≤(a³+4a²)/4≤a³/2`, `f≤a+a⁴/2≤a⁴`, `M<a^9`.
* **II3.** `M=u d e`, `e=a+j u d`, `j≥1`, `e|a−4u²d`. Equality `a=4u²d` would force `ud|e` and hence `ud=1` by WILD_ES §6's reduced-class condition `(4ud,e)=1`, impossible. Thus `t e=4u²d−a>0`, and `v=4u−jt` satisfies `v e=a(j+4u)`, `v>0`, `j<4u`. Hence `v j d<8a` and `(v j d−4a)u=a(j−v)`. The coefficient cannot vanish: then `j=v` and `j²d=4a`, impossible by oddness of j,d. Thus `ud≤16a²`, `e≤129a³`, `M≤2064a^5<a^9` for `a≥8`. ∎

## 9. A separate bridge: all polylogarithmic receiver progressions

Notation resets. Let `L=log p`, `t=log L`, `w=log t`, `X=L^1000` and p hard as in §1. Fix any constant `C≥1` and take **one** bank as in [z132 KIT](../z132/KIT.md) §1 at X, i.e. `g∈{1,2}`, common odd `P=X^o(1)`, `X<b<2X`, `4g|b` and a set 𝒜 of n distinct primes satisfying

    X^.9<q<64X,     Pq|b²+4pg,     Pq≡−1 mod 4g.

We need `n≥exp(w^1.15)`, `n=exp(o(t))`, both satisfied by KIT §1. This is the banks hypothesis, not a conclusion that KIT's diffuse alternative cannot occur. Here and below p is sufficiently large, also in terms of C.

**Theorem.** For **every** `k≤L^C` and reduced class `a₀ mod k`, there are `≫L^3000/t` distinct squarefree integers c with

    L^3000<c≤L^{50000(C+3000)},    c≡a₀ mod k,    (c,2gP∏_{q∈𝒜}q)=1,

such that the divisors

    m=P∏_{q∈S} q,       S⊆𝒜,    |S| odd                              (10)

cover **all** units modulo c. This statement can be used after choosing the bank, k and a₀; the working c can depend on all three. No bound `c<k` or `c∼X²`. The construction permits avoiding any one additional integer `≤L^C` if fixed before the choice of c (§11). When every prime divisor of k exceeds `t^100`, the assertion needs only Dirichlet GRH given the bank, not the general Hecke input. HOP's k has this roughness by its fixed positive power lower bound on prime divisors.

**Application at the same p.** In [HOP](HOP.md) §§1–2 at `2e0e6fdf4`, choose a receiver level k and a small gcd `d₀` from its sign bank, with `v=1`, Type II. Here HOP's integer parameter, size scale and exponent are `t_HOP,U_HOP,C_HOP`, distinct from our `t,U,C`. This gives a unit root `a₀²≡−1/d₀ mod k` and `d₀|x=(p+k)/4`. Choose C large enough for `k≤4L^{2C_HOP}`. By the theorem choose c in this class. Thus the HOP lift `G=x/d₀, u=d₀c` has exact gcd `d₀`, credit x and debt c. It pays the entire opening HOP debt `H_old∼p/(4P_HOP)` by `x=P_HOP H_old`. The displayed opening and this debt decrease strictly, and even the opening minimum exceeds c by HOP's guard. The opening lift need not minimize, and this long c **does not**: HOP gives minimum `≤2k` while our construction has `c>L^{40000(C+3000)}`. The other type, alternate small-coefficient reading or further coprime unit prescriptions can be used whenever HOP's hypotheses hold, by enlarging C and applying CRT. In particular use `c≡1 mod v` when needed; `v|P_HOP` leaves kv rough through `t^100`.

Choose (10) with `m≡−1 mod c`, **one subset** for the full receiver. As in [DIRECT](DIRECT.md) §1, `m|b²+4pg`, `m≡−1 mod 4g` by the common q class, and `log m=O(n log X+log P)=o(L)`. With `H=(m+1)/4`, `c|H` and `g|H`. Then

    k′=(p+4H² b²/g)/m,    x′=(p+k′)/4,    G′=g,   u′=(H/g)b

is a direct Type II lift, as `4H≡1 mod m`, `m>1` and `m,H,b=p^o(1)`. It has `x′=H I`, `m I=p+(H/g)b²`, `(I,b)=1`, exact credit H and debt b, which is the unrestricted minimum by CHARGE §3 (`k′=p^{1−o(1)}` and the other sizes in its inequalities are subpower). Thus there is an exhibited chain

    (1,H_old) → (x,c) → (H,b),         H_old>c>b,      H_old|x,   c|H.

Compared with HOP §6's initial partial removal from c, this step credits the entire c directly at the KIT level (`c|H`). There is no denominator-retention requirement. This is **not** a proof of two strict drops among minima. Nor is c paid down to one: b is still a KIT debt. If one also wants a polylogarithmic shift price at the intermediate HOP level, use the displayed small-gcd choice: `(1+d₀c²)/k` is polylogarithmic. No assertion about a lift price at the same scale.

## 10. Pools without near characters

Call a nonprincipal character χ modulo D near if for some `ε∈{1,−1}`,

    n⁻¹∑_{q∈𝒜} (1−ε Re χ(q)) ≤ t^−1000.                              (11)

We only test D coprime to all bank primes. Take `1≤N≤2t^7` independent draws of uniform primes y from `(U,2U]`, `U=t^10000`. With probability `1−o(1)` they are distinct and their product D has **no** near character. The same holds for draws uniform on the **sifted primes** in this dyad,

    y≡3 mod 4,    (y−1)/2 free of primes ≤J₀=⌊t^100⌋,                 (S)

and for this version Dirichlet GRH suffices. All estimates are uniform for the given ranges and banks. The proof uses DIRECT §2's prime-fibre collision test and, only in the unsifted case, the Kummer estimates as in KIT §7.2.

**Proof.** The sifted pool has size `≍U/((log U)log t)`. More generally, if θ is any nonprincipal character of modulus `k≤L^C` with every prime divisor `>J₀`, then for any unit complex η the sum over the pool of `1−Re(η θ(y))` has the same order of magnitude with uniform constants. Indeed this nonnegative weight or weight 1 on primes `3 mod 4` has count in `y≡1 mod d`, odd squarefree d supported on primes `≤J₀`, equal to

    (Li(2U)−Li(U))/(2φ(d)) + O_C(√U (log(kdU))³),

by Dirichlet GRH (every twist of θ by a character modulo `4d` remains nonprincipal). The upper and lower linear sieves apply at level `t^1000` with `log(t^1000)/log J₀≥10`, densities `1/(l−1)` at odd primes l, product `≍1/log t` and dimension-one bound by Mertens. The summed errors are negligible. Repeats thus cost `O(N² (log U)(log t)/U)`. Whenever there is a near character, choose one and its sign before sampling `h=⌈t^12⌉` distinct bank primes `q₁,…,q_h` uniformly without replacement. With probability `1−o(1)` it satisfies

    |χ(q_i)−ε| ≤ t^−300     for every i,                              (12)

by (11), the squared-distance identity and a union bound `2h t^−400=o(1)`. Indeed any fixed power of t is eventually `o(n)`. It suffices to show probability `o(1)` over D of **any** such character for each fixed sample.

First suppose some local order exceeds `J₀`. Freeze all coordinates except this prime y, writing the frozen product as d. Take a largest fibre modulo d of the integer products of **even** subsets of the h sampled primes. Its size F is at least `2^(h−1)/d>U²` since `log d=O(t^8)`. These products are distinct as integers. For a character satisfying (12) the evaluations of its y-component on this fibre lie in a chordal ball of radius `h t^−300=o(1/J₀)` around one phase, since the d-component is constant. An order `j>J₀` character modulo y takes at most `O(1+j/J₀)` values there, with `(y−1)/j` residues per value. Thus only `O(U/J₀)` residues occur. This costs `≫F² J₀/U` ordered collisions off the diagonal by Cauchy. Every nonzero difference between fibre members has log absolute value `O(h log X)=O(t^13)`, hence has `O(t^13)` possible y divisors. Dividing by the number of allowed primes bounds the conditional probability by `O(t^13 (log U)(log t)/J₀)`. Even summing over N coordinates this is `o(1)`. We used the fibre to remove **all other** local components with no choice count on them.

For orders `≤J₀` consider the nonnegative weight

    F_ε(χ)=∏_{i=1}^h (1+ε Re χ(q_i))/2.

It is `>1/2` on (12). Expand as a sum of coefficients times `χ(B_e)` with `B_e=∏ q_i^{e_i}`, `e_i∈{−1,0,1}`, constant coefficient `2^−h` and sum of absolute coefficients 1. For each nonzero e,

    | E_y ∑_{θ mod y, 2≤ord θ≤J₀} θ(B_e) | ≤ t^−4000.               (13)

Indeed, for each order a the KIT §7.2 estimate applies without a progression twist: `a<min q_i`, so a prime with nonzero exponent gives valuation ±1 in `ℚ(ζ_a)` and the Kummer character has order a. The log radicand after reduction is `O(a t^13)`; the relative discriminant norm has log `O(a³ t^13)`. The explicit formula as in §5.2 with principal twist, and removing powers and higher degrees, cost `O(√U a⁶ t^30)` per order. The primes dividing the radicand are outside the dyad; if needed the ramified factors cost at most `O(a(h+log(2a))log(2U))` in log weights. Thus after partial summation, summing over orders and dividing by the prime count, the bound is `≪U^−.5 t^740`, sufficient. The trivial constant-frequency bound for the expectation is `J₀²`.

Here (13) is for the **unsifted** uniform law. For the sifted case, on distinct primes every nonprincipal local order `≤J₀` must equal 2. For each fixed nonempty support of size j count just order 2 there, enlarging to all primes on those j coordinates only. The cost is at most `(C₀ log t)^j` for an absolute constant `C₀≥1`, **not** the reciprocal of the joint sieve probability on all N draws. For order 2 the sum in (13) is the Legendre symbol `(B_e/y)` of a positive rational nonsquare. Thus ordinary reciprocity and Dirichlet GRH suffice for the same bound: the conductor has log `O(t^13)` after taking the squarefree kernel, and all sampled primes are outside the y-dyad.

In detail, for any fixed nonempty support of size j, use only its j coordinates, summing the expected nonnegative weight over the local characters there. Drop distinctness and the sieve **before** expanding, taking separate local evaluations even on repeated coordinates. The unsifted law uses the constant-term bound `J₀²` per coordinate with no sieve cost. The sifted law uses one quadratic character per active coordinate with the above `C₀ log t` cost after normalization, and inactive coordinates cost 1. Independence and (13) therefore give the following common upper bound for the sum over all supports for either sign:

    2^−h (1+C₀ J₀² log t)^N + (1+C₀ t^−4000 log t)^N−1 = o(1).

Together with the high-order bound and the probability of (12) this proves the pool assertion. ∎

## 11. Paying for the progression by a common pool of letters

Fix k. Let `m₁=⌈4(C+3000)t/w⌉`, `d=⌈t³⌉`. Choose `m₁` blocks of d independent primes each from `U=t^10000`, and write R for their joint product. Use (S) when all prime factors of k exceed `J₀`, and the unsifted law otherwise. For large t the number of draws is at most `2t^7`. Thus R is squarefree without a near character by §10 with probability `1−o(1)`, and we can demand `(R,2gP)=1`, also avoiding any prescribed integer `≤L^C`. The avoidance costs `o(1)` since only `O_C(t)` prime factors are forbidden.

We claim that with probability `1−o(1)`, when R is squarefree, products selecting **one prime per block** cover all units modulo k with at least

    d^{m₁}/(2φ(k))                                                  (14)

choices for each unit. For a character χ modulo k extended by zero, write `μ_χ` for its mean over the drawing pool. Its expected square modulus of a block average is `≤1/d+|μ_χ|²`. For `|μ_χ|≤1/t` the expected absolute product of block averages is at most `(2/t)^{m₁}` by independence and Cauchy; the sum over `≤L^C` such characters is `o(1)`. Under the unsifted law all nonprincipal characters satisfy this bound by Dirichlet GRH, giving `|μ_χ|≪(log U)(log(kU))²/√U=o(t^−3)`.

Under (S) all nonprincipal characters have `|μ_χ|≤1−δ` for some absolute `δ>0`, by §10 with the phase chosen to make the mean nonnegative real. At most `O(t² log t)` have `|μ_χ|>1/t`. Indeed take the inner product normalized over **all** primes of the dyad. Distinct characters modulo k have mutual inner products `O(t^−4000)` in absolute value by the unsifted GRH bound on their quotient. If there are m such large means, the sum of squared inner products of those characters with the indicator of (S) is at least `mρ²/t²`, where `ρ≫1/log t` is its relative size. By the Gram matrix row bound this sum is at most `ρ(1+O(m t^−4000))`, proving the count. The sum of the expected absolute products for these nonprincipal characters is then `O(t² log t (1−δ/2)^{m₁})=o(1)`.

Thus off negligible probability the **sum** of absolute products for all nonprincipal characters is `<1/4`. The principal product is `≥1−O_C(t/d)>3/4`: since R is squarefree, at most `O_C(t)` prime factors of k occur across **all** blocks combined. Orthogonality gives (14), even when k shares primes with R. Fix such a successful R also passing §10 and the avoidance tests. Its log is `O_C(t^4)`.

For uniform odd subsets of 𝒜 the Fourier coefficient of (10) on a character χ modulo R, up to `χ(P)`, is

    ∏_{q∈𝒜} ((1+χ(q))/2) − ∏_{q∈𝒜} ((1−χ(q))/2).

By `|(1±z)/2|≤exp(−(1∓Re z)/4)` on the unit circle and the absence of (11), the sum of the absolute nonprincipal coefficients is at most `2R exp(−n t^−1000/4)=o(1)`. Thus **every unit modulo R** occurs, so the same holds simultaneously at every divisor c of R. In particular a single m with `m≡−1 mod R` works for all the c constructed here. For (14) these divisors are distinct by unique factorization, and

    L^3000 < U^{m₁} < c ≤(2U)^{m₁} ≤ L^{50000(C+3000)}.

The number in (14) exceeds `L^3000/t` for large p. This proves §9. ∎

**Numerical scale.** These c actually exceed `L^{40000(C+3000)}`. The comparison `n t^−1000≫log R` using just the stated n lower bound needs `w^.15>1004` on the large branch (`w=log log log p` of order `10^20` or more), before implicit constants. These are asymptotic statements, not effective algorithms at tested sizes.

## 12. Scope of the bridge

Directly deleting the exceptional set in DIRECT §1 from a class modulo k would cost the full k in density, and k can be much larger than the saving there. Here we pay instead for a **common** set of small primes with no near character and use different divisors of it for each requested class. The output (10) never uses a letter twice.

The theorem supplies neither a density of distinct locked earlier debts in DIRECT §5 nor a good (10) for a prescribed earlier debt. In the HOP application the intermediate level can precede the choice of c, and any positive integer in a reduced class suffices for that lift. In DIRECT §5 one must instead have `P₀q′|c²+4pg′` with `P₀q′>16c`; (14) gives no representative of such small height relative to its modulus. The large class modulus and the height are tied again. These distinctions apply also near squares. The bank may be absent, and the AP statement alone is insensitive to the numerator and to squares. The HOP and KIT uses require the negative split primes and the coefficient 4 as in §0, and do not supply a restricted ES hit at any of the control inputs.

## 13. Ending HOP's repeated split by a whole transfer between minima

First a direct application of §9 at a **different** receiver from k there. Here and below HOP refers to `2e0e6fdf4`. Keep one KIT bank as in §9, and take HOP §6's k, `d_*`, n and `A=(n+1)/4`, so `L²⁰<n≤2L²⁰` is prime split for `−p`, every prime dividing k exceeds `L^100`, and `−1/d_*` is a unit square at k. Fix C with `kn≤L^C`, let `U=L^{50000(C+3000)}` and choose j maximal with `(4A)^{j+1} U≤p^.06`. Thus `j≫L/log L`. By §9, since kn is rough, one can take y in `(L^3000,U]` with

    n|y²+4p,      k|1+d_* c²,     c=(4A)^{j+1} y,

and a one-use (10) with `m≡−1 mod y`. The first two requirements specify a reduced class after choosing a root orientation at each modulus; `(4A,k)=1`.

In HOP §6 (14) use `y_i=(4A)^i y`, `0≤i≤j`. In displayed credit and debt the resulting chain is

    (1,H_old) → (x,c) → (A,y_j) → ... → (A,y) → (H,b),
    p^{.06−o(1)}≤c≤p^.06,          H=(m+1)/4.                          (15)

Indeed the first link is HOP §1 and the next levels are `K_i=(p+4A² y_i²)/n` with `G=1`, `u=A y_i`, exact gcd A by `n x_i=A(p+A y_i²)` and `(p,y_i)=1`. Integrality follows from `4A≡1 mod n` and the root at n. These levels satisfy HOP's §4 lock bounds (`n≤p^.06`, `A y_i≤p^.08`, debt `>1`). Hence the successive partial transfers credit A each time and attain unrestricted minima. But HOP §1 gives minimum `≤2k` at k, whereas `c=p^{.06+o(1)}` and the next minimum `y_j=c/(4A)=p^{.06+o(1)}`. Thus the minima **rise** after k. Only the suffix from `K_j` onwards is a chain at unrestricted minima; the last move is §9 from y, a genuine strict whole link. No prescribed old labels have been varied after reading an unknown minimum. Choosing the terminal y is essential, not a transfer law for given y.

## 14. A fresh descent with a whole terminal move

Here the initial two lifts without a minimality assertion are **not used**. We obtain a long path entirely at unrestricted minima. We give two terminal moves; one does not require the bank alternative at all. The new input is **density of reachable labels** via a pair of inverse arcs (§15), followed by an upper moment on the *same* terminal debts (§16). A lower bound just for the number of paths would not suffice.

Notation resets for §§14–17. Use [HOP](HOP.md) §7's scales, with t the log of L, not a bank multiplier. U,V denote local dyad sizes; N counts labels. D,Q,H in §15 are local differencing parameters; §17A uses CUT's own U,D and related symbols as specified there. In §17B h is a sample size.

    L=log p,   t=log L,   M₀=p^.02,   M_{i+1}=M_i^.995,
    R=max{i:M_i≥L^10000},      M=M_R,     W=M^.94,      Y=W^1.885.

In particular `R∼t/|log .995|`, `M<L^{10000/.995}`, `L^17000<Y<L^18000`. We keep the original scales through label `m_R`, changing its factorization. The new successive Type II minimum debts and exhibited credits are

    (F₀,y₀) → ... → (F_R,y_R) → (F,y) → (F_end,z),
    F_i=(m_i+1)/4 ≍ M_i,    y_i≍M_i^1.885     (0≤i<R),
    F_R≍M,       y_R≍M^1.878,     F≍W,       Y<y<2Y.                 (16)

Every arrow is a strict debt decrease; `F_{i+1}|y_i`, `F_{i+1}>y_i^.525` for `0≤i<R`. On the extra partial arrow `F|y_R`, `F>y_R^.5005` since `.5005·1.878<.94`. Finally **`y|F_end` for the exhibited minimizing lift**, not necessarily for every minimizer in A, with

* A. `Y/(log Y)^10 < z < 2Y/(log Y)^10`, `F_end/y≤(log Y)^20`, under the inputs of CUT §§2–4 (setup, §3 and first part of §4, including the Hughes adaptations), or
* B. `z=b∈(L^1000,2L^1000)` from any one actual KIT §1 bank, conditional as in §0. Here only `F_end=p^o(1)` is asserted as an upper size bound.

**Quantifiers.** These are separately chosen paths. For all sufficiently large prescribed hard p, A gives a path. B is for each such p and each one supplied bank, with a path allowed to depend on the bank. It does not assert existence of a bank, nor that the same y works for every bank. In both, `M=M_R` is determined before constructing the path. There is no invocation of a fixed-index estimate at a growing index: all prefix steps use HOP's uniform lower cutoff on their label scales, and only the final two transitions require the changed estimates below. There is no claim of continuation from any prescribed terminal label or debt. No earlier partial credit is required to persist, and no lower bound for a minimum across levels is intended.

Alternatively one may **fix the terminal scale**, even choosing any real `L^10000≤M≤L^{10000/.995}` separately at each p: work backwards by `M_{i−1}=M_i^(1/.995)` starting at M until the next such value would exceed `p^.02`. Then `p^.0199<M₀≤p^.02`, `R∼t/|log .995|`, with (16) read using this M₀. Indeed HOP §7's initial split-prime estimates apply throughout that interval for M₀, its upper lock bounds use only `M₀≤p^.02`, and every subsequent inequality uses the scale recursion and the same lower cutoff. In particular with `M=L^10000`, `Y=L^17719` exactly. This does not keep `M₀=p^.02` simultaneously.

**Construction through F.** Through `m_{R−1}` use HOP §7 with no additional prescriptions. Take `m_R` a product of **three** split primes for `−p`, respectively `1,1,3 mod 4`, in dyads of lower endpoints `M^.25,M^(1/3),M^(5/12)`. After fixing the preceding label and any one root there, at least `M^.87` distinct such products settle `y_{R−1}=F_R s_{R−1}` in HOP's range, `F_R=(m_R+1)/4`. To check this change in HOP §7.2, use the product of the last two primes instead of the second prime there. These products are distinct, in `(M^.75,4M^.75]`, and number `≫M^.75/(log M)²` by the separate class and splitting GRH estimates. Indeed at each prime dyad of lower endpoint V used for these last two split labels, `√V≫L^3` so the log-weighted `O(√V L²)` error suffices. The two-prime products and the first prime are units at the old label by the exponent gaps. Write `U=M^.25`, `V=M^.75`. The Cauchy step of HOP (20) enlarges to **all** integers in this longer second interval at constant extra cost, and the same pole check works as `2U<M_{R−1}^.25`. The loss of an extra logarithm after normalizing does not affect HOP's relative `O(M_{R−1}^−.118)` at `D=1` or the discrepancy `O(M_{R−1}^−.115)`. Thus the arc of relative length `≫M_{R−1}^−.11` gives the asserted count, since `.995−.11>.87`. See also the first-moment calculation below. Let 𝓜 be this set, `N=|𝓜|`. For each `m∈𝓜` fix any one root `r_m²≡−4p mod m`.

Take the next label `n=4F−1` to be a product of two split primes in dyads `W^.25,W^.75`, respectively `1,3 mod 4`. We must settle `y_R=F s_R` where

    M^.938<s_R≤2M^.938,       s_R≡r_m F^−1 mod m.                   (17)

This arc has length `≍M^−.062` in the unit circle. For each m at least `≫W M^−.062/(log M)²` distinct F work. Indeed, put `U=W^.25,V=W^.75`. For each frequency `1≤j≤M^.07` the relevant phase is `4j r_m (a b+1)^−1 mod m`, with `a,b` in the two prime sets; j is a unit at m. Nonunits `ab+1` remove at most `O(U(V/M^.25+1))` pairs. Cauchy in b and extending the outer sum to all integers in its dyad bound the squared sum by

    ≪ V(U V+U² √M log M).

On the off-diagonal the completed b-phase at each of the **three** primes of m has distinct simple poles since `2U<M^.25`; the rational additive Weil bound, CRT and interval completion give the displayed error as in HOP. Dividing by the squared pair count and taking the square root gives `≪(log M)³(U^−.5+M^.25 V^−.5)`, with powers `−.1175,−.1025`. Erdős–Turán through `M^.07` now suffices. The resulting labels determine their ordered pair of prime factors uniquely.

At each of the indicated levels, including the eventual terminal n and its y with `y²≡−4p mod n`, the actual lift is HOP §7's: for label `m_i=4F_i−1`, root `y_i`, use coefficient one, `u=F_i y_i` and `K_i=(p+4u²)/m_i`; likewise for n. Integrality uses `4F_i≡1 mod m_i`, and the gcd is exactly `F_i` since `m_i x_i=F_i(p+F_i y_i²)`. The labels are `3 mod 4`, between 1 and `p^.06`, and `u≤p^.08`, so HOP's §4 bounds apply to CHARGE. The changes in (16) preserve the uniform bounds on these quantities and the strict decreases (`1.885/.995>1.878>.94·1.885`). Choosing a root for the current label does not change the already settled debts at preceding labels. This also applies to the choice of y at n. The lift at each of these labels has squarefree coefficient and quotient one, so the minimizer is unique by HOP §5, “Credits of the minimizers” (CHARGE §3 equality case). The same applies to the ending in B. Strictly different minima force distinct levels.

## 15. The pair of arcs: many distinct reachable terminal labels

For each integer F in `(W/4,2W]` count `J(F)` of the m in 𝓜 for which (17) holds, requiring `(F,m)=1`. We claim

    ∑_F J(F)² ≪ W N² M^−.124.                                        (18)

Over this F interval a single m has `O(W M^−.062)` successes, by completing the inverse phase for each nonzero frequency through `⌊M^.126⌋`. The sum is `O(√M log M)` for these frequencies: inversion gives a rational phase with a simple pole, and each frequency is smaller than every prime of m. Nonunits take value zero. Thus Erdős–Turán applies on the remaining `≍W` integers. Pairs `m,m′` sharing a prime (including equal labels) number `O(N M^.75)` by ordinary integer counting per fixed m. With the single bound they contribute acceptably since `N≥M^.87`.

For coprime m,m′ we prove that the two-dimensional discrepancy on the `≍W` values of F prime to `m m′`, for the two coordinates `r_m F^−1/m, r_{m′} F^−1/m′` (inverses taken separately), is `o(M^−.124)`. Use Erdős–Turán–Koksma through `⌊M^.126⌋` in both variables. A single active frequency uses the previous bound with at most `O(W M^−.25+1)` further deletions. With both frequencies nonzero, CRT gives a phase `e_{mm′}(a F^−1)` with `(a,mm′)=1`, writing `e_v(x)=exp(2πi x/v)`.

Factor `mm′=D Q` with D the product of the two primes in the `M^(1/3)` dyad, so `D≍M^(2/3)` and `Q≍M^(4/3)`. Let f be the phase extended by zero off this F interval and on nonunits. With `H=⌊W/D⌋` we have

    |∑ f|²/W² ≪ 1/H + (1/H) ∑_{j=1}^{H−1} |∑_F f(F+jD) overline(f(F))|/W.

Indeed sum H translates by multiples of D and use Cauchy over a support of length `O(W)`. The fraction of j sharing a prime with Q is `O(M^−.25)`, counted trivially. For each other j the D-phase cancels; dropping its unit restriction costs `O(W M^(−1/3)+1)`. Over the interval of overlap the remaining Q-phase is a unit multiple of

    (F+jD)^−1 − F^−1 mod Q,

zero-weighted at poles. The poles are distinct and simple at every prime of Q even after any linear twist. Weil and completion give `O(√Q log Q)`. As `1/H,√Q/W ≪ M^{2/3−.94}`, each normalized two-frequency sum is `O(M^−.125)` after the square root. The trivial estimate for shifts sharing a prime with Q sets this exponent; the `O(log² M)` loss in discrepancy fits the narrow `M^.001` margin. Hence each coprime pair contributes `O(W M^−.124)` to (18), proving the claim.

By Cauchy, (18) and the §14 lower bound summed over 𝓜, the number of **distinct** reachable n of the required two-prime shape satisfies

    #𝒩 ≫ W/(log M)^4.                                                (19)

We used unrestricted integer F only in the upper bound. In particular no independence of the arcs after filtering for split primes has been assumed.

## 16. Counting the same terminal debts

For each `n∈𝒩` fix one path to n as above, and one root `a_n²≡−4p mod n`. A terminal arrival is any `Y<y<2Y` with `y≡a_n mod n`, counting the pair `(n,y)` once. Write `I(y)` for the number of such labels. For any one progression `y≡v mod B` with `B=Y^o(1)` (so `B<W^.25` eventually since `Y=W^1.885`), in particular `B=1`, we have

    ∑ I(y) ≫ (Y/B)t^−4,         ∑ I(y)^(4/3) ≪ Y/B,                (20)

summing on this progression. Indeed B is smaller than every prime in the labels; CRT gives the first assertion by (19). For the second let `U_j(y)` count all prime divisors of `y²+4p` in the respective dyads `W^.25,W^.75`. Then `I≤U₁ U₂`. The fourth moment of `U₁` and second moment of `U₂` are `O(Y/B)`: expand, group repetitions, and for each distinct list use at most two roots per prime. The modulus of the prime list is `O(W)` or `O(W^1.5)` respectively, and still shorter than Y after multiplying by B. The harmonic prime costs per dyad are bounded. Apply Hölder with exponents 3 and `3/2`.

Consequently deleting a relative fraction δ of the progression costs `O((Y/B) δ^.25)` incidences, **including** selection of the path. With `B=1`, if we require y free of primes `≤t^10000`, the lower bound in (20) loses at most a factor `O(log t)`: at each n apply the lower linear sieve at level `t^100000` with densities `1/l` at sieving primes l, using Mertens. None divides n, the initial progression has length `≍Y/W`, and the `O(1)` remainders per modulus sum to a negligible amount.

## 17. Last transfer on the actual path

### A. Without the bank hypothesis

Apply the **proof** of [CUT](../z132/CUT.md) §§2–4 at `X_CUT=Y`, with `T=(log Y)^10`. This ending inherits CUT §0's **full dichotomy input label**, in particular z131 WIDE §§1–3,7, CORREL §§2–4,6, PRIMITIVE §§1,4,5 and the applicable DENSE §2/BIT inputs as specified there. This includes the internal Hughes arXiv:2612.15815v1 adaptations (not just theorem statements), Dirichlet GRH, fixed-AP PNT, reciprocity, CRT and Hensel, Erdős–Turán, Cauchy, elementary moments, Dirichlet polynomial mean value, Borel–Carathéodory and truncated Perron. The new rescaling here received parameter-interface checks only, **not** a full independent review of the adapted proof; CUT's last fixes were not separately re-audited either. The inherited progression budget is numerically vacuous (`w=log log Y≳6·10^63` in CUT).

Use CUT's local notation `l=log Y`, `Z=10w`, `U=exp(w^(5/4))`, `R_CUT=4g D² E`, `B=R_CUT P`. Choose E by CUT §2's use of PRIMITIVE (6) at the new scale: the small tests still use auxiliary conductors and the dyad count above them is `O(l+Z)=O(T)`. Use one of its progressions `y≡v mod B` in Ω as the progression in (20); in particular `B=Y^o(1)`. The terminal labels n have primes `>W^.25>B` and impose no parity restriction on y. The multiplier test `(4vs−1,P)=1` and `R_CUT|y` make `4ys−1` coprime to B. We use neither CUT's arrival count nor its dichotomy. The applicable conclusion from its §3 and the first part of §4 is that off relative mass `O(T^−1.98)` on this progression, there exists `1≤s≤T²` giving the final unrestricted Type II lift with credit `y s` and debt in `(Y/T,2Y/T)`. The adaptation here is only to the base scale: `L^17000<Y<L^18000`, so `l=log Y≍t`, `w=log l`, `L≤x^.0011` at the large-prime GRH use `x≍Ysu` of CUT §3. Every other comparison there between K, bands, U, B and T uses just l and w. In particular `4su B≤U⁴`, `log B≤4·10¹⁰ log T (log log T)²<log U` eventually; the conductor with the p-twist remains nonprincipal, all auxiliary moduli are `p^o(1)`, and §4's CRT costs `B Y^{−1+o(1)}` and rank-test cost `O(T^−8)` retain the same savings. This imports the cited Hughes proof internals and adaptations, not just theorem statements.

For clarity, the selected root there is `z²≡−4p e a² mod (4ys−1)`, with `G=e a²|ys`, e squarefree, `(a,z)=1`. Set `d=ys/G`, `u=dz`, level `(p+4Gu²)/(4ys−1)`. Then `x=ys V`, `(4ys−1)V=p+d z²`, `(z,V)=1`. Reduction to e and root au keeps the debt z by `(au,x/e)=ad`, giving the unrestricted lock as in CUT §4. The original minimizing lift has credit `ys`, but the reduced minimizer has credit `ys/a`, which is divisible by y only if `a|s`. This is why A asserts the whole link only for the exhibited lift. The deleted fraction costs `O((Y/B)t^−4.95)` by (20), less than the actual incidence lower bound. This proves ending A.

### B. With one KIT bank

We need coverage at rough y in (20), not at the specially factored c of §9. This uses the §0 label for B: §§9–11 with the **unsifted** low-order estimate (KIT §7.2 Kummer input, Dedekind ERH and the uniform Hecke estimate) and §16's lower linear sieve and Mertens. We give the adaptation of DIRECT §§2–4 at this Y, using the simpler order split of §10. Among `Y<y<2Y` free of primes `≤Z=t^10000`, at most `O(Y t^−80)` fail to have (10) covering all units modulo y. Indeed remove those sharing a bank prime (cost `O(Y n_A/X^.9)` with `n_A=|𝒜|`), or divisible by the square of a prime `>Z` (cost `O(Y/Z)`). P has only prime factors below Z in KIT §1: they are at scale `(log log X)^{36}` up to constant factors. For a miss, the odd-subset Fourier estimate at the end of §11 forces a near character (11), since `log Y=O(t)` and `n_A` exceeds every fixed power of t. Sample `h=⌈t^12⌉` distinct bank primes as in §10; (12) holds with probability `1−o(1)` for a fixed such character and sign. It remains to bound failures of the sampled test for each fixed sample.

If a local order exceeds `J₀=⌊t^100⌋`, write `y=d l` at that prime l. In each dyad `U<l≤2U`, `Z≤U≤2Y`, and at fixed `d≤2Y/U`, the largest-fibre collision argument of §10 gives `O(t^13 U/J₀)` possible l (now absolute counts, no prime-density division). It applies unchanged: the largest fibre has `≥2^(h−1)/d>U²` products, bank primes dividing y were removed, and the sign disappears on even subsets. Sum over d and `O(t)` dyads for a cost `O(Y t^−86)`.

For the remaining characters charge the nonempty support of the primitive conductor by the product of its primes' reciprocal dyad endpoints, times `2Y` for multiples. For j ordered prime factors in dyads of lower endpoints `U_i≥Z` drop distinctness and the size restriction before expanding the nonnegative weight of §10, keeping sampled primes excluded. For any nonconstant frequency its local sum divided by `U_i` is `≤t^−4000` by the proof of (13): `log(2U_i)=O(t)`, and deleting the `h` sample primes now possibly in the dyad costs at most `O(J₀² h log(2U_i))` in log weights. The constant-frequency cost per factor is `≤2J₀²`. Since there are `O(t)^j` ordered dyad lists and `j=O(t)` at worst, the total after division by `2Y` is bounded by the sum over `1≤j≤O(t)` of

    (C t)^j (t^(−4000j) + 2^−h (2J₀²)^j) = O(t^−3999)

in aggregate (C absolute), allowing a constant factor for signs and the lower bound on the weight. Doubling these bounds for the sampling step proves the claimed exception estimate. Its cost by (20) at `B=1` is `O(Y t^−20)`, smaller than `≫Y/(t^4 log t)` rough incidences. Use a single actual (10) with `m≡−1 mod y` and §9's last transfer with y in place of c. This proves B. ∎

**Limit.** Neither version credits all earlier factors of the path. They give a genuine last whole-debt step after many strict partial steps, not an iteration of the last step. The new first-moment and pair estimates only vary labels and roots with p fixed. Negative split primes and the Type II coefficient four enter here as in §0; no further prediction on near squares, the control inputs or numerator eight is made.
