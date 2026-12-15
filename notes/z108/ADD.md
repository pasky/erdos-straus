## §0
Result: Over the stated open-induction base the eventual conjectures separate both ways; in ℕ neither summand of p+1 can be an ES denominator at almost all hard primes even allowing the marked cofactor, fixed rational oracle reductions have obstructions both ways, and for `3/4<θ<1` the count of hard primes in `(X,2X]` admitting a denominator within `X^θ` of p is `X^{θ+o(1)}` (Theorem E, lower bound relative to Dirichlet GRH).   Label: PROVED (relative to the inputs specified in §§1–8,10, including Dirichlet GRH for §10's lower bounds); CONDITIONAL on the stated additive supplies or Hu where invoked; EVIDENCE (§9 checks)
Scope: Weak-base separations, including an unconditional two-way separation of **eventual** statements. Ordinary-integer restrictions on witness reductions, not an independence result in PA, an ordinary counterexample or a proof of either conjecture.
Review: Cross-model internal hostile (Opus), `2b4ca5874:data/z108/xreview/REVIEW_ADD_OPUS.md`: §§0–9 at `f648c888b` and R2 at `1f643312b` (new §10 and §0/§2 updates), A, B(i), C–E, B(ii) except full verification of (6.5); §10.3 checked at argument level, not constants or explicit-formula truncation details. Supplement `a9fc9659c:data/z108/xreview/REVIEW_ORBIT_OPUS.md` at `1f643312b` accepts B(ii)'s §6.3, including (6.5), and checks (6.2). Both author scripts replayed in the first review; separate engines check B(i) below 400000 and the √p neighborhood at hard primes through 3000000, not all screen rows. Internal only.
Triage: BARRIER-SCOPED
STATUS delta: none

# Additive oracles in both directions

## 1. What can be separated?

Write `E(n)` for a positive integral ES triple at n and `G(N)` for N a sum of two positive primes (equality allowed). ES quantifies over n≥2, GB over even N≥4. An eventual version permits an arbitrary threshold. Use signed rings, with arithmetic on the nonnegative cone. Take as a common base B open induction, Bézout, prime divisors for every n≥2, Bertrand, internal Dirichlet (primes arbitrarily far out in each primitive progression, with variable modulus), and all true **universal ring** sentences of ℤ (no order in this last scheme). Here primes can be defined by irreducibility. All constructions are countable discretely ordered external PIDs. No induction on formulas involving primality is assumed.

**Theorem A (PROVED relative to the z73 line/row tower, odd-square specialization there, Chebotarev, smooth lifting and ordinary Bertrand and Dirichlet).**

* `B + eventual GB` does not prove `eventual ES`, and `B + eventual ES` does not prove `eventual GB`.
* `B + GB` proves `eventual ES` **iff GB is false in ℕ**. `B + ES` proves `eventual GB` **iff ES is false in ℕ**. The same biconditionals hold with full instead of eventual conclusions. On the “false” side the theory with the false premise is inconsistent: an ordinary counterexample for GB is bounded, and for ES the finite search bound is provable already in discrete ordered rings. Indeed sort x≤y≤z; then x≤3n/4, y≤2nx since 4x−n≥1, and z≤nxy since `4xy−n(x+y)≥1`. Every standard initial interval consists of its numerals. This qualification cannot in general be removed from a full-premise nonimplication.
* These separations persist if both theories are strengthened by the same internal **positive-slope Dickson scheme** (each standard finite arity; variable coefficients and threshold). This is an optional additional axiom, not asserted true in ℕ. It asks for simultaneous primes arbitrarily far out for distinct primitive linear forms of positive slope with no fixed prime divisor of their product. In fact our models have the much more local property in §2.

For the direction from additive supply, we may require that at **every infinite even N**, every subinterval of `[0,N]` of infinite length contain a prime r with N−r prime. Thus for every fixed integer j≥2 one may demand `r^j<N` at every such N, even with arbitrarily many distinct pairs in the small range. For example take an interval inside the first half of the j-th root, using the integer part in the real closure. For any one infinite W all intervals of length ≥W qualify, so the block-hitting version with one existential common threshold is internal. This is not a coded cardinality assertion. No assumption on standard small-summand thresholds is needed. Conversely all **infinite** n can satisfy ES while `G(P−1), G(P+1), G(4P)` all fail at primes P in every interval of infinite length on the positive ray, even restricting P to `1 mod 840`.

This targets the fixed input, not a prime-density analogy. In particular P is not a divisor extracted from some unknown exceptional even integer. The limitations of the base matter: in an external PID no nonzero element can be divisible by all the numerals ≥1, let alone all positives up to an infinite bound. There is no assertion here about IE₁, PA, ZFC, or truth in ℕ.

## 2. Simultaneous prescription

Here is the stronger construction proving Theorem A. “Infinite” means above every standard integer. Fix a finite list of types `(e,S)` where `e∈{0,1}` and S is any subset of `{T−1,T+1,4T}`. Use at least one type. Produce distinct infinite marked primes P, labelled by the types, with each type in every positive-ray interval of infinite length and every standard primitive unit-square class `r mod M`. A mark of bit `e=0` is an ES failure; every **other** infinite prime satisfies (★) with u and C standard (not uniformly bounded). The set of even infinite Goldbach failures is **exactly**

    H = { F(P) : P a mark, F in its list S }.

The sets are external; the properties at any individual marked input refer to the ordinary internal predicates. E.g. one model can realize both truth values for E(P) with either truth value for G(P+1), and independently for G(P−1) and G(4P). A single type `(0,∅)` or `(1,full)` gives the two eventual separations. In the latter model every infinite n has an infinite prime factor by external finite factorization, so scaling supplies E(n). Standard elements and their bounded tests are unchanged; thus the full-premise assertions in §1 follow too.

**Tuple property.** For any standard finite list of distinct linear forms `h_i(Y)=a_i+b_i Y` in the ring with nonzero slopes, primitive coefficient pairs and no fixed prime divisor of the product, consider any interval with ring endpoints of infinite length throughout whose interior all values are positive. If no pair `h_i+h_j` is identically a member of H then at some integral Y inside, **all** the values are prime. This includes `Y,N−Y` at every even infinite `N∉H`: modulo 2 one unit choice remains and at each larger prime at most two residues are excluded. It also includes all true local tests for arbitrary positive-slope tuple sizes one at a time. Any single such progression has primes beyond any threshold, and the interval property with one form gives Bertrand at infinite n. For standard n use ordinary Bertrand. One can in particular impose `r≡a mod d` on the first Goldbach summand in intervals of length infinite relative to d, provided `(a,d)=(N−a,d)=1`: use `a+dY,N−a−dY`, rounding inwards first. Here `(a,d)` denotes gcd up to units. For definiteness interval assertions use ring endpoints; positivity on the interval can be checked in the ordered field, or one may shrink each end by one if only positivity on interior ring points is given.

There are two distinct constraints. Giving a member of H *no* representations requires controlling **all** primes, not just the extra primes inserted for these tuples. Giving a prime a triple cannot rely on its unnormalized residue. The device of steering that residue by one extra place was also found independently by the z108 COMPLEX lane (`4cfd75957:notes/z108/COMPLEX.md` §4, especially the non-line operation on its branching QR tower). We prove it here with the additional forbidden-additions, tuple and square-mark constraints; no complexity result is used.

## 3. Tower with only finitely many columns settled at a time

We use `Z73_PID_SQUARE.md` §§1–4, `Z73_OPEN_BEZOUT.md` (approximation step), `LOGIC_PID_INTERVAL_AUDIT.md` §§1,3 and `LOGIC_PID_DIRICHLET_AUDIT.md` for the one-form precedent. We describe the scheduling in detail because a generic adelic choice followed by arbitrarily changing one old coordinate need not work.

Start with `ℚ[T]` for an unmarked positive infinite indeterminate T (initialize the 2-column by a transcendental 2-adic value). Form a countable union of smooth factorial affine ℚ-algebras A by the z73 operations: a free polynomial step for each unmet real-closure approximation request and a row `au+bv=1` for coprime nonzero pairs not yet generating 1. Dovetail over all finite stages. Old primes stay prime nonunits, the units are rational constants, elements bounded by a standard integer are exactly ℚ, and each stage has a purely transcendental fraction field with a basis of rational parameters. Every finite stage contains a dense open isomorphic to an open in affine space, by choosing the nonvanishing pivots in the rows. Mark variables are among the parameters. Additional free steps put a new variable Y in an interval `(l,l+b)` with b infinite positive: order Y as `l+√b·z` where `1<z<2` has residue transcendental over the old real closure's natural residue field. For a polynomial over the old algebra of degree j>0 the leading coefficient in z is infinite (`lc·b^(j/2)`); the Gauss valuation prevents cancellation. The same facts hold for the resulting tower.

Maintain a **finite** set of ordinary primes ℓ called settled columns, including 2, each with a field embedding of the current fraction field into ℚ_ℓ. Every extension of a column is an actual embedding: choose a transcendental lift in the specified nonempty open over the countable old image. Row and approximation steps have no new local requirements. Also maintain a finite list of frozen horizontal primes (elements irreducible in the rational algebras up to rational associates). Their positive normalized representatives Q have valuation zero in **every** settled column and must have valuation zero at every future column. Some regular functions, including the tuple variables, may in addition be required to be integral everywhere. Bit-zero marks must be square units everywhere. The congruences at primes dividing a mark modulus M are settled at birth. No two frozen positive representatives, including repeats, or one such representative and a positive ordinary prime, sum to an already forbidden value. Two standard primes cannot give an infinite value.

**Ordinary fresh columns.** Any finite current list of these requirements is feasible at every sufficiently large unassigned ℓ. Use the affine parameter open, avoiding zeros and poles of the finitely many nonzero expressions, and impose nonzero square residues on the bit-zero mark parameters. In d variables with s such marks this leaves `((ℓ−1)/2)^s ℓ^(d−s)` candidates before `O(ℓ^(d−1))` deletions (for d=0 just clear rational constants). Lift independently in the cylinders; nonzero square residues at odd primes lift to squares. Maintain as invariant that feasible **ordinary** choices exist at **every** still unassigned ℓ, not merely almost all. Before strengthening requirements settle all finitely many possible small exceptions using the old requirements, extending to a new variable as in §4 where applicable. When freezing a prime represented by f the rational rescaling may itself depend on these extra columns: determine the largeness threshold for the *unscaled* f first. The rescaling uses only settled primes. Also settle the first still-missing ordinary prime periodically.

**Fair service.** Besides the approximation and row requests, enumerate all horizontal primes of each countable stage for freezing, all interval/mark requests and all candidate tuples with intervals from that stage. Membership of finitely many coefficients and endpoints in the eventual integral pullback can be decided *before* inserting a tuple: freeze every horizontal prime in their finite factorizations first. Their remaining rational scalars determine integrality and pairwise gcd tests. For the tuple one only needs to check fixed divisors at the standard primes ≤ the number of forms; settle those columns too. Indeed in the final PID the other residue fields have more elements than the number of forms (the standard smaller differences do not vanish at an infinite prime), and no primitive form vanishes identically there. Conversely a failed test at such a standard prime stays failed. Interval positivity is an order test, and a constant sum in the old algebra cannot become a newly forbidden value since each future mark is transcendental over it. These are external countable choices, not a proposed decision algorithm. All tasks, including preliminary freezes, take finitely many steps each. Already frozen primes must never be rescaled again.

## 4. Inserting a mark or a prime tuple

For a mark P use the interval step, taking endpoints eligible already in the rational stages. Prescribe P to be a unit at every place, square for bit zero, and in the required class at divisors of M. Settle the latter in advance. These choices are all possible, including on a sufficiently small unit-square cylinder at 2 in the bit-zero case. For bit one additionally use one fresh large standard prime `m≡3 mod 4`, not dividing M, to prescribe `P≡−1 mod m`. Thus P is frozen without scaling. In introducing the new forbidden values none is a sum of two old primes by transcendence; none is 2P or P plus a positive ordinary prime, and none is P plus an old horizontal prime (compare coefficients and constants). A sum involving P cannot equal an old target either. This explains the choice of polynomials; e.g. `2T` would be impossible.

For an eligible tuple adjoin Y by the interval step. The new h_i are primitive linear polynomials over the old factorial algebra, hence prime. They are nonassociate to old primes and each other: two proportional primitive forms would differ by a rational unit of the algebra, necessarily ±1 by arithmetic primitivity (take the minimum valuation of the coefficient pair at each ℓ), with +1 forced by positivity. At each settled ℓ choose an integral Y making all h_i units. This is possible by the fixed-divisor tests; the same reasoning works when first settling small exceptional columns. At future large columns the ordinary rule in §3 applies to the enlarged list with Y integral and these primes frozen. No old prime or standard prime can complete any h_i to an old target by transcendence, and the constant sums of two new ones have been screened.

**Shift collision.** If `h_j=c(h_i+1)` in the old field, no place with this ratio a unit can force `h_i≡−1` and keep h_j a unit. The local tests do allow `h_i=2Y+1,h_j=Y+1`. For each i choose an ordinary positive integer u avoiding the finitely many identities `b_i a_j=b_j(a_i+u)` for `j≠i`. At a **separate** fresh large prime `m≡−1 mod 4u` (ordinary Dirichlet), choose the old parameter point avoiding also zeros and poles of `b_i, b_i a_j−b_j(a_i+u)` for `j≠i`. Set `Y≡−(a_i+u)/b_i mod m`; all forms are units, with `h_i≡−u`. Then `(u,(h_i+u)/m,(m+1)/(4u))` is an actual (★) witness. All other horizontal primes apart from bit-zero marks and tuple outputs use `u=1`. This adjustment is essential when asking for tuples rather than just Goldbach pairs.

## 5. Freezing an arbitrary remaining horizontal prime

Let f be the positive associate chosen in a finite rational stage A, not yet frozen. Here positive refers to the order, before rescaling by a positive rational. The following construction is at the **current** stage, even for primes from much earlier levels.

1. On the smooth affine variety `Spec A` choose an algebraic point x on `f=0` at which that divisor is smooth and every old frozen representative is nonzero. This is possible: `(f)` is prime, characteristic zero gives a dense smooth locus of the divisor, and no old prime vanishes identically there. The ambient variety is smooth and `df` is nonzero at x. Let K be a finite Galois extension of ℚ containing its coordinates and square roots of the values there of all bit-zero marks (nonzero by avoidance). It is important that this choice precedes m. Spread the finite stage, the point and the functions to be controlled away from finitely many rational primes. At all sufficiently large primes ℓ split in K the point gives a smooth reduction with the same nonvanishings, square residues and `df≠0`. There is a nonempty ℓ-adic open of integral lifts with **exact** `v_ℓ(f)=1`: move in the transverse coordinate modulo ℓ² and apply smooth lifting. This open contains a generic point over ℚ, i.e. evaluation gives a field embedding. Indeed a proper algebraic subset has empty interior in a smooth local chart of the geometrically integral variety (e.g. by étale local coordinates and dimension), and one avoids countably many closed nowhere dense loci in a compact ball by Baire. This argument does not assume that x lies in the particular rational parameter open used for ordinary columns.
2. Before freezing f, settle the small outstanding columns so that at every remaining place an ordinary choice can also make f a unit. Settle one more arbitrarily large prime `m≡3 mod 4` unramified in K, using such an ordinary choice. Set `c=∏ ℓ^{v_ℓ(f)}` over the columns now settled; c is rational positive, an m-unit, and `f/c` has unit values in those columns. At every future place except one we shall require f a unit. Choose the **one** special ℓ split in K as in step 1 with

       ℓ ≡ −φ_m(f/c) mod m,

   where φ_m is evaluation in the already settled column. Infinitely many such ℓ exist by Chebotarev: K is disjoint from the m-th cyclotomic field since every nontrivial subfield of the latter ramifies at m. Now `Q=f/(cℓ)` is normalized at every settled place, including the special ℓ, and in the m column `Q≡−1`. This gives the (★) formula with u=1. The invariant at still outstanding places holds because the rescaling adds no other prime support.
3. Omit finitely many special ℓ before making the choice. For every current target H and every already frozen positive Q′, the equations `Q+Q′=H` and `2Q=H` each exclude at most one ℓ. For **all** ordinary primes q at once, `Q+q=H` excludes at most one ℓ for this H: two different choices would give a nonzero rational multiple of f in ℚ. Thus there are always choices avoiding every forbidden pairing. This is what would be lost by choosing all normalizations in a single uncontrolled specialization.

**Limit check.** Write A∞ for the union with field F. Each nonzero rational function in F has finite valuation support by its finite factorization as a fraction in a rational stage and eventual freezing. Put `R={a∈A∞: φ_ℓ(a)∈ℤ_ℓ for all ℓ}`. By `Z73_PID_SQUARE.md` §2 the finite-support CRT shift gives floors, hence IOpen by Shepherdson, and R is a PID: ordinary primes have residue field 𝔽_ℓ and all other positive primes are exactly the normalized horizontal ones. Briefly, division by a normalized horizontal prime preserves integrality in the columns, and factoring in A∞ then leaves an integral rational scalar. Bézout coefficients for a coprime pair in A∞ can be adjusted along the row by one rational CRT correction at their finitely many bad places. Atomic Bézout gives PID. In particular congruences paid in one ordinary column really are congruences in R. The intervals, tuple conclusions and failures of sums now follow by construction.

For bit-zero P the square pullback of `Z73_PID_SQUARE.md` §§3–4 still applies. Reorder the finite rational tower containing the putative triple and type certificates to start with this P as in `LOGIC_PID_INTERVAL_AUDIT.md` §3. Earlier stages are simply extended by the P-line. Every extra mark or tuple is a free line, not a prime-locus deletion. The ordinary local evaluations, with a square root of P, give the needed points on `P=t²`. Integral approximation off infinity for this fixed tower lands the triple and its quotients or Bézout identities at a positive odd square, and positivity transfers by connectedness over `t>0`. Thus it is strict Type I or II there, impossible by the Jacobi argument in z73 §4. No primality or auxiliary interval is required to specialize. The same source's last paragraph gives the true universal ring theory (one can just use the original tower without a square pullback if there is no bit-zero mark). This completes Theorem A.

**Cost to a proposed equivalence.** A proof of one eventual statement from the other must already go beyond this base, even allowing the additional positive-slope tuple scheme. Conversely it would be wrong to infer that a reduction with ordinary analytic inputs and stronger induction is excluded. In particular these models need not even have the usual first-order prime-gap behavior at nonstandard scales.

## 6. Ordinary integers: can one select the right summand from the entire row?

**Inputs and scope.** `notes/z99/LIT_UPDATE.md` §3 and `notes/z104/COMPLEMENT.md` §§1–3,13–15,17–21 distinguish prime supply from actual payment. Here take the literal additive target `p+1`, and allow *arbitrary selection* and *arbitrary completion of the other denominators*. The new inputs are used only to compare with the available supply, not in the impossibility proof.

* W. Aquila, [Hexagon 2612.01859v1](https://hexagonmath.org/2612.01859v1), Prop. 12, states that for fixed `1/15<θ<1` outside `O_A(X/log^A X)` even N in `(X,2X]` there are `≫_θ X^θ/log² X` Goldbach pairs with a summand at most `X^θ` (under Dirichlet GRH, a power exceptional saving for each `0<θ<1`). This transfers to almost all p on `N=p+1` in each hard class; **not** to each prescribed p. Thm 16's pointwise covered pairs allow an almost-prime, not two primes.
* [Zenodo 25208409](https://zenodo.org/records/25208409), *Goldbach with an asymptotically small cofactor under GRH*, §§2,14: Thm 2.1 claims for every fixed sufficiently large K and fixed `1/10<α₁<⋯<α_K<1/5`, at every large even N, the number of triples

      N = r + A q,     A = m₁⋯m_K,
      r,q,m_i prime,  m_i∤N,  exp((log N)^α_i) < m_i ≤ exp(2(log N)^α_i)

  is `(S(N)(log 2)^K+o(1))N/log² N`, S the Goldbach singular series, relative to Dirichlet GRH. The displayed Lean conclusion is a limit along `N=2n`, counting triples with marked-product membership, not requiring q distinct from the marks; GRH quantifies over all moduli including 1 and all characters, open strip. The authors report `Target2.theoremD` and a cofactor corollary checked with standard axioms only, Lean 4.36.0, [source](https://github.com/sx349/goldbach-small-cofactor-asymptotic-lean); no independent kernel replay or source audit here. No `K=0`, prescribed individual marks, or uniformity in K is asserted. Both papers are read as unrefereed statements, not assumed in Theorem B.

**Theorem B (PROVED relative to the ET dictionary in `notes/z78/WILD_ES.md` §6, and for (ii) also Selberg 3/16 and the radial spectral bound of `notes/z104/COMPLEMENT.md` §14.1, elementary reduction and Mertens).** Let p be prime `1 mod 24`.

1. No summand of **any** two-prime representation of p+1 occurs anywhere in an ES triple at p.
2. For the marked ranges above, any fixed K≥1, the number of such `X<p≤2X` with **any** representation `p+1=r+Aq` for which Aq occurs anywhere in an ES triple is

       ≪ X (log X)^{−6/5+o(1)}.

   There is no condition on how the summand was chosen or how the triple was completed. The prime summand r is excluded by (i)'s argument also in (ii), including the case `q=3` by size. In particular even with the whole reported marked supply at every prescribed input, *neither* summand works on a relative density one set in each hard class. These p can simultaneously be taken ES-positive, by the known exceptional-set bound. We do not exclude arbitrary arithmetic combinations of the summands.

**Proof of (i), including r in (ii).** Consider a prime denominator x with `p+1=x+z` where z is prime or the marked product times a prime. We have `x>p/4`, `x<p`; and for large p in the marked case, if `3|z` then `z=3A=p^{o(1)}`. For two primes `3|z` gives z=3. If `3∤z`, both x,z are `1 mod 3` since `p+1≡2`, so `3|4x−p`. In the ET parameters take the following two cases, swapping a,b as needed:

    Type I:   x=acd,  ce=a+b,   4abd=pe+1,   f=4x−p,  fe=4a²d+1.
    Type II:  x=abd,  ce=a+b,   4abd=p+e.

In II, `e=4x−p≡3 mod 4` divides `x+1` or 2, impossible both when `3|e` and when `z=3` or `z=3A` (then `e>x+1`). In I, f is also `3 mod 4`. If x=c then f divides 5; if x=a then f divides `p²+4` (reduce `4(4a²+1)` modulo f), which has no prime divisor `3 mod 4`. If x=d then f divides `4x+1`, hence `p+1`, impossible both when `3|f` and when `f>p+1`. The inequalities used for z=3 hold already for p≥25.

### 6.1 A common three-prime sieve

Let `L=log X`. Set `x=Aq`, so `p/4<x<p`, `q=X^{1−o(1)}`. The marks are odd distinct for large X and q is outside them. In all bounds replace the marked ranges by the fixed envelopes with lower endpoint from X and upper endpoint from `2X+1`. Their reciprocal prime sums are bounded, the number of assignments is `X^{o(1)}` and `log A≪L^{1/5}`. All splittings of the K marks into a bounded number of labelled factors cost `O_K(1)` per A. Write `s=4x−p` in both types; then `p=4x−s`, `r=3x−s+1`.

We use this elementary sieve bound on intervals with at most H integers. For three nonconstant integral linear functions with coefficients bounded by `X^{O(1)}`, pairwise nonproportional, simultaneous positive primality costs

    ≪ H L^{−3+o(1)} + X^{o(1)}.                                      (6.1)

Indeed sieve by primes up to `y=X^{1/(log L)²}`, ignoring primes dividing leading coefficients or pair determinants. Their product before taking radicals is polynomially bounded, so the omitted reciprocal sum is `O(log log L)` by Mertens up to L² and counting above L². Each other sufficiently large prime excludes three distinct roots. Truncate inclusion-exclusion at the least even order ≥100 log L. The excess over the independent product is `≪Σ_{j≥100 log L}(4 log L)^j/j!≪L^−100`; the aggregate interval counting error is `X^{o(1)}` since all moduli are `X^{o(1)}` and each has `3^{ω}` selected classes. Primes equal to a sieving prime cost `O(y)` further parameters. This proves (6.1), uniformly even for progressions after substitution.

### 6.2 Linear cases

**Small s-list.** If q divides c in I, write `c=Cq`, so `A=aCd` and `s|4a²d+1`. If q divides d in II, write `d=Dq`, so `A=abD` and `s|a+b`. At fixed s the three forms `q,4Aq−s,3Aq−s+1` in q are nonconstant and pairwise nonproportional (`s≡3 mod 4` excludes 1 and 4). Use (6.1) with `H≪X/A`.

For clarity the worst weighted loss on the s-list satisfies

    Σ_{marks} τ(w)/A ≪ L^{9/5},     w=4a²d+1 or a+b.                   (6.2)

For constant w this follows from the reciprocal sums. Otherwise fix all marks except the largest one appearing in w. On a dyad `(M,2M]` of that mark t, `w=w(t)≤M^{2+o(1)}` since the other participating ranges are separated by distinct fixed log powers. We have

    τ(w) ≪ Σ_{h|w, h≤M} τ(h)².

Remove primes above `M^.01` (bounded number, with multiplicity), greedily form consecutive blocks of product at most `M^.25` from the rest, obtaining at most nine since all but the last exceed `M^.24`. Pad to nine by 1. Use a geometric-mean argument on the 4-subsets of the nine blocks **after multiplying their entries**. For a prime occurring with total multiplicity v, the expected selected multiplicity for a uniform 4-subset is `4v/9`; by concavity `log(1+j)≥(j/v)log(1+v)` for `0≤j≤v`. Thus some four-block product h has `τ(h)≥τ(remaining product)^{4/9}` without any coprimality assumption. Use `τ(h)^{9/4}≤Σ_{k|h}τ(k)²`, by checking `n(n+1)(2n+1)/6≥n^{9/4}` for integers n≥1.

The polynomial in t is linear with coprime coefficients or `Bt²+1` with B divisible by 4, with at most `2^{ω(h)}` roots modulo h. Count **all integers** t on this dyad at cost `O(M/h)` per root. After weighting by `1/t` the sum is `≪∏_{ℓ≤M}(1+8/ℓ+O(ℓ^−2))≪(log M)^8`. The number of dyads is `O(L^{1/5})`; restore the other reciprocal prime sums to prove (6.2). Thus these two cases together cost at most `X L^{−6/5+o(1)}`. All `X^{o(1)}` errors here sum to `X^{o(1)}`.

**Product linear in q.** In II with `b=Bq` set `A=adB`. In I with `d=Dq` set `A=acD`. The respective parameters satisfy

    II:  c e = a+Bq,       x=ad(ce−a),        s=e;
    I:   f e = 1+4a²Dq,    x=c(fe−1)/(4a),    s=f.                        (6.3)

Choose the smaller factor j on the left, `j≤X^{1/2+o(1)}`. The other factor runs in a single progression of modulus B or `4a²D`, respectively (in II `(a,B)=1` by squarefree A, hence `(j,B)=1`). The interval for q has length `O(X/A)`, hence `O(1+X/(Aj))` possible positions in this progression. The forms q,p,r in its integer parameter have integral coefficients. If s is fixed use the earlier nonproportionality check. If s varies, all slopes are nonzero by (6.3) and integrality of the fixed parameters (in I, the slopes for p,r in f are `ce/a−1, 3ce/(4a)−1`; the first could vanish only if `ce=a`, impossible since b>0, and the second cannot vanish since ce is odd). The common roots of pairs `(q,p),(q,r),(p,r)` would respectively require `(s,x)=(0,0),(1,0),(4,1)`. The first is impossible. The second requires `c=a` in II, where `r=(3a²d−1)(e−1)` is composite, or `e=1` in I, where `r=aD(3c−4a)q` cannot be prime (coefficient 1 would give `a=D=1,3c=5`). The third requires `ad(4c−a)=1` in II or `c(4e−1)=4a` in I, both impossible (c odd in I). Thus (6.1) and the harmonic j-sum give `≪ X L^{−2+o(1)}` plus `X^{1/2+o(1)}`.

### 6.3 The quadratic case, including the long divisor

It remains to consider I with `a=Bq`, `A=Bcd`, `s=f`,

    fe = 4a²d+1,   f=4acd−p,   r=3acd−f+1.                         (6.4)

For `f≤X^.8` sieve the same three forms in q in each root class modulo f. The number of classes is bounded by `ρ(f)`, the number of roots of `z²≡−d mod f` (f odd and coprime to dB). For odd f, `ρ(f)≤Σ_{j|f}χ(j)` where χ is the Kronecker character of discriminant `−4d`: check prime powers using squarefree d. The nonprincipal character has partial sums bounded by `4d`; hence `|Σ_{j≤H}χ(j)/j|≪log(2d)` for every H. By interchanging the divisor sums, `Σ_{f≤X^.8, f odd}ρ(f)/f≪L log(2d)`. Using `H≪1+X/(Af)` in (6.1) and `ρ(f)≤τ(f)` gives `≪X L^{−9/5+o(1)}+X^{.8+o(1)}` after summing assignments.

For larger f use the positive definite integral symmetric matrix

    H = [ f   2ad ; 2ad   de ],     det H = d.

On a dyad `U<f≤2U`, `X^.8/2≤U≪X`, set `λ=X/(cU)`, `J=diag(√λ,1/√λ)`. Equation (6.4) implies `tr(Jᵀ H J)≪X/c` since `a≪X/(cd)`. As in `notes/z104/COMPLEMENT.md` §14.1 write `H=gᵀFg` with `g∈SL₂(ℤ)` and one of `O(√d log(2d))` reduced F, using squarefreeness of d. For each F there is one nonnegative smooth majorant of these g whose mass in **each** residue class modulo M in SL₂ is

    V_F / |SL₂(ℤ/M)| + O(X^{.85+o(1)}),     V_F ≪ X/(c√d).           (6.5)

We move the right center and extend the cited argument from polylogarithmic determinant to `d≤exp(O(L^{1/5}))`; its polynomial loss in d remains `X^{o(1)}`. Set `R=d^{−1/4}F^{1/2}`. The squared Frobenius norm of `RgJ` is the scaled trace divided by `√d`, i.e. twice cosh of the distance from `R⁻¹i` to `gJi`. Use the disk with the stated trace bound, increased in radius by 2, and smooth both centers with positive radial bumps of mass one and radius at most one, as there. The constant projection is bounded by area divided by level index (including the central factor as there). Selberg 3/16 and the radial spectral bound of that section cost `O(X^{3/4} log X)` times the two periodized L² norms, uniformly in principal level and coset. The first is `d^{O(1)}=X^{o(1)}`. At `Ji=λi` the number of level-one overlaps is `O(1+λ+1/λ)`: conjugating a bounded-displacement matrix by J gives bounded diagonal entries and off-diagonal entries `O(λ),O(1/λ)`. Thus the second norm is `O((1+λ+1/λ)^{1/2})≤X^{.1+o(1)}`. Integral translates for cosets have the same overlap bound by conjugation. This proves (6.5); in particular no uniform compact-center assumption is made at the short end of the dyads.

At each prime dividing d require divisibility of the lower-right entry by that prime. The reduced F has rank one there and the proportion is `1/(ℓ+1)` by the second column. At primes dividing B require divisibility of the off-diagonal entry: since `ℓ∤2d` this costs `O(1/ℓ)`. The total retained proportion is `≪_K 1/(dB)`. Indeed at every odd ℓ not dividing d we have the uniform orbit of symmetric matrices of determinant d by finite-field binary-form classification (one can flip orientation), of size `ℓ(ℓ+(−d/ℓ))` as in z104. Write f for the first entry and `a=H₁₂/(2d)` there. At `ℓ∤6A` exclude zeros of

    a,    4cda−f,    3cda−f+1.

Each condition costs at least `ℓ−1` matrices by taking `f≠0` and solving for the last entry. Each pair intersects in at most one matrix: for `(p,r)` one needs `f=4`, and at `a=0` the determinant forces `f≠0`. Each condition also costs `O(ℓ)` including `f=0` (at most two off-diagonal entries there, each with the last entry free, hence at most `2ℓ` additional matrices). Thus deletion probability is at least `3/ℓ−O(1/ℓ²)` and `O(1/ℓ)`. All three primes must actually exceed y: for r this follows since `f | 4(r−1)²+9c²d` by (6.4), impossible for `r≤y` here.

Apply the same even-order Bonferroni bound as in (6.1), increasing its constant if needed. CRT on SL₂ makes the local proportions independent in the main term. Every modulus including dB is `X^{o(1)}`, so even summing (6.5)'s errors over all classes, all terms, forms, dyads and mark assignments costs `X^{.85+o(1)}`. Summing the main term over F costs `≪ X log(2d) L^{−3+o(1)}/A` per dyad and assignment, and there are `O(L)` dyads. Thus this last range costs `≪X L^{−9/5+o(1)}` as well. This finishes (ii). ∎

## 7. Decoding the supply without fixing any denominator

A solution-preserving oracle reduction must accept **any** correct answer, unlike §6's selection question. We give results in both directions. A rational menu is a fixed finite list of tuples of rational functions over ℚ of the supplied data; a successful output need only be on the list, so arbitrary predicates to choose a branch are allowed. The following quantitative argument is elementary and does not assume Hu's estimate.

**Lemma.** Let `L=log p`, `exp(L^δ)≤T≤p^C` with fixed `0<δ<1, C>0`. A nonpolynomial rational function of t of bounded degree with integral numerator and denominator coefficients `≤p^{O(1)}` in absolute value takes integral values at `≪T^{1−η}` integers in any interval of length T, for some fixed η>0. Constants may depend on all fixed bounds.

Reduce and clear denominators (bounded degree preserves polynomial height by the factor bound). Write D for the primitive part of the denominator, d its positive degree. At an integral value, `D(t)` divides a fixed nonzero resultant R with `|R|≤p^{O(1)}`. The values `|D(t)|≤T^{1/2}` cost `O_d(T^{1/2})` by counting images. The t where some prime `ℓ|R` above `T^{1/4}` divides `D(t)` cost `O_d(L(T^{3/4}+1))`, using primitivity. Otherwise one can take a divisor h of `|D(t)|` in `[T^{1/2},T^{3/4}]` supported on primes dividing R by multiplying one prime at a time.

For `ℓ^k` the root proportion of D is at most `d ℓ^{−⌈k/d⌉}`: d+1 roots distinct modulo `ℓ^{⌈k/d⌉}` would by Lagrange interpolation make every coefficient divisible by ℓ, since each interpolation denominator has valuation ≤`d(⌈k/d⌉−1)<k`. Write ρ(h) for the root count modulo h. With `β=δ/(2d)` the interval cost is at most

    2T^{1−β/2} ∏_{ℓ|R} (1+Σ_{k≥1} ℓ^{βk}ρ(ℓ^k)/ℓ^k)
        ≤ 2T^{1−β/2} exp(O_d(Σ_{ℓ|R}ℓ^{−1+δ/2})) = T^{1−β/2+o(1)}.

Indeed the sum over `O(L)` distinct primes is `O_δ(L^{δ/2})`. The usual `τ(R)=p^{o(1)}` estimate alone would not have handled these marked axes. ∎

**Theorem C (elementary bound, supply comparisons conditional on §6 inputs).** For any fixed rational menu reading p and the marked representations in §6, including each individual prime, some fixed multiple M of 840 has the following property. At every sufficiently large prime `p≡1 mod M` the menu outputs an ES triple on at most

    O(p exp(−c (log p)^.1))

of the representations, for some c>0. The same holds for any fixed list of **independent** marked row queries `N_j(p)` given by positive-degree polynomials, even and positive for large p in the progression, replacing p outside the exponential by `∏N_j(p)` and counting lists of responses. One can count labelled marks. This gives an exponentially small fraction in `L^.1` relative to the stated asymptotics. For ordinary Goldbach queries `p+1` with a first summand up to `T=⌊X^θ⌋`, fixed `0<θ<1`, the analogous bound is `O(T^{1−η})` at such primes in `(X,2X]`, versus `≫T/log² X` answers at almost all these primes relative to Aquila Prop. 12 in its stated ranges.

**Proof.** Eliminate each r by `r=N_j−Aq`. Split each mark into dyads of size U and use a q-interval of length `O(N_j/∏U)` (this upper box length is itself `p^{deg N_j−o(1)}`). Each box thus has volume `O(∏N_j)` and minimum side `≥exp(L^.1/2)` for large p. There are only log-power many boxes. For ordinary Goldbach use just the first summand, with the other eliminated by subtraction.

If the cleared ES equation on a menu branch is not an identity in p and the free axes, it is nonzero as a polynomial of the axes for all sufficiently large p. Its zero proportion costs at most degree over the shortest axis by polynomial root counting. If an identity depends nontrivially on an axis, freeze all other axes. Except where a fixed nonzero coefficient polynomial vanishes (same bound), dependence persists: use the numerator of a nonzero partial derivative. As functions of this one axis the three slots cannot all be polynomials if there is any positive solution there. Indeed the positive sector extends to the whole real line by continuity and the lower bound p/4; nonconstant positive polynomials tend to infinity at infinity, so the reciprocals of the constant slots alone would have to sum to 4/p. Apply the lemma to a nonpolynomial slot, uniformly in the frozen values, with e.g. `δ=.09`; since the saving is a fixed power of the actual length, this gives the claimed bounds. This quantitative argument extends the rigidity in `notes/z84/CAP_TO_ZERO.md` §3.

Finally a branch constant in all axes is rational in p only. A nonpolynomial slot is integral only finitely often by polynomial division (the polynomial quotient is on a fixed rational grid and the proper remainder tends to zero). For polynomial slots include denominators of **all coefficients** in M. Positivity at p propagates on the ray down to 1 by the same reciprocal lower bound, now `p/4` at each varying input. Integrality at `p≡1 mod M` gives integrality at 1, impossible. ∎

**What Hu would add.** [Hu, Hexagon 2612.02171v1](https://hexagonmath.org/2612.02171v1) Thm 1.1 asserts `Σ_m f_k(m,p)≪_{k,ε}p^ε` for fixed k and every ε>0 via a truncated Vojta inequality. Conditional on that bound (no audit here), even an arbitrary decoder mapping **all** marked responses on `p+1` into positive k-term representations of *any* `m/p` must have a fibre of size `p^{1−o(1)}` at each sufficiently large p with the stated supply. This follows by pigeonhole, allowing the fixed `k!` order factor. It does not force any particular numerator or rule out an almost constant decoder. Theorem C addresses that escape for fixed rational formulas without requiring bounded fibres.

## 8. ES oracle to Goldbach on ordinary integers

**Theorem D (PROVED relative to Chebotarev, PNT in fixed progressions and the classical density-one ES result among primes, e.g. Vaughan).** Consider a finite adaptive tree of ES queries with rational expressions for queries and outputs in p and earlier replies, arbitrary branch predicates, and an oracle returning any solution on soluble positive inputs ≥2, a failure symbol otherwise. Repeated inputs can be required to give identical replies. On **every** fixed primitive progression of primes p (in particular any hard class), some further primitive progression has this property: at every sufficiently large p there, one consistent oracle defeats the tree's attempt to output a Goldbach pair for `p+1`. The defeating replies can even be chosen polynomially in p on each path. If ordinary ES is true there are no failure replies on valid inputs. Almost all these p nevertheless have many pairs by §6's cited additive result. There is also a version for the unrestricted even input `2n` rather than `p+1`, with n on a further progression of any given progression of positive integers.

**Proof.** For prime p refine the progression first by `p≡−1 mod m`, m a fresh prime `3 mod 4`. This supplies a polynomial answer for p from (★) with `u=1,B=(p+1)/m,C=(m+1)/4`. Process all nodes in depth order. Maintain one progression, valid for *all* prepared nodes, on which each oracle argument has become a rational function in p. Ignore undefined paths and assign the failure symbol to invalid queries. A nonpolynomial rational function is eventually nonintegral. For polynomial queries, integrality can be made constant by refining modulo the coefficient denominators along one reduced class; sign and the bound ≥2 stabilize. Identical functions reuse their answers; distinct ones eventually never coincide. Constant arguments have fixed replies. For a nonconstant valid query `g(p)=F(p)/D` in integer coefficients, `D>0`:

* If `F(0)=0`, p divides `g(p)` for all sufficiently large primes p. Multiply the prepared triple for p by the polynomial `g(p)/p`.
* Otherwise choose a fresh prime ℓ at which F has a nonzero root, with E(ℓ) true. Indeed split a root field completely, avoiding the finitely many bad primes including those dividing `F(0)D` or the current modulus; the positive prime density and the density-one ES theorem suffice. Refine p to this root class and scale a fixed triple for ℓ by `g(p)/ℓ`.

Thus any output pair is now rational in p. To work infinitely often both slots must be polynomial, add identically to `p+1`, and be eventually positive, hence affine. At least one nonconstant slot has nonzero intercept, unless the other slot is the constant 1 (already invalid). For each surviving pair take a different fresh prime at which this nonconstant slot vanishes at a **nonzero** residue. Impose these by CRT. The slot is eventually larger than that prime and cannot be prime. There are infinitely many primes left by ordinary Dirichlet. Replies to unasked queries may be filled in arbitrarily, separately at each p. For even input `2n` instead, no initial prime witness is needed; in the root step zero residues are allowed, and at the output one kills any nonconstant slot in the same way. ∎

These are two different tests. Theorems C–D do not bound algorithms with loops over the answers, unrestricted factoring as an output operation, floor gates, or a special ES selector. Theorem B excludes even an unlimited selection for one natural reading of the additive row. The exceptional set there is **not** turned into a fixed-prime existence claim.

## 9. Screens, replay and decision

Falsifier screens considered before developing the reductions; finite checks below are EVIDENCE, not inputs to the proofs. Replay from the root (stdlib, single trial-division engine; review coverage in §0):

    ulimit -v 900000; timeout 30 uv run --offline --no-project python -B scripts/z108_add.py

| Screen | Outcome |
|---|---|
| F1 odd squares | The obstruction in §5 is exactly **strict** Type I/II specialized at an ordinary odd square. No assertion about full ES failure there. The progressions in §7 use evaluation at 1. |
| F2 numerator 8 | No upgrade from `4u` to `8u`; `P≡−1 mod m`, `m≡3 mod 4` need not give `m≡−1 mod 8`. In §6 the shift `4x−p` and the three linear forms are specific to 4. No inference for 131 or 241. The 12 R₈ screen rows have Goldbach pairs at p+1, 6 in (i)'s scope. |
| F3 composite zeros | A pair exists at n+1 on all 285 screen inputs, no assertion on prime type exhaustion or completion there. |
| F4 prime zeros | A pair exists on all 14 (★) and 38 restricted rows (14 and 30 respectively in (i)'s scope); the first pair on each in-scope row has neither summand completable. Also first pairs at `193,2521,3361,66529,5101441` respectively `(3,191),(19,2503),(3,3359),(7,66523),(43,5101399)`, neither summand completable. |

The script tests completion of a specified x independently of the ET split via `(dy−px)(dz−px)=(px)²` for `d=4x−p>0`. The stronger guess “no marked hits” already fails at `97+1=13+5·17`, `K=1, α₁=.15` (not a claim about the paper's large-K threshold). There is an actual triple `(85,34,16490)`; this positive example was found forward, using only the two-prime factorization of 85. For the interval check note `4<log 98<5` and `5^.15<1.5<log 5<2`.

**Decision.** Existing supply is real but not targeted. For the most direct additive reading, even selecting among all the new marked-prime answers and factoring arbitrarily to finish is typically insufficient. B2 remains open if the target denominator is *constructed* rather than read off: §7 rules out dense success, not finding a special tuple. The asymmetry in §8 is that an ES oracle need not reveal any new prime on a whole subprogression. A genuine escape would be a different forced arithmetic extraction with large fibres, or a method selecting rare additive answers other than the two anchors themselves. No implication between ES and binary Goldbach in ordinary stronger mathematics is claimed.

## 10. Building a denominator by rounding across the short rows (R2)

**Question.** Can we turn the large prime summand r into a denominator x by changing it a little, possibly using *all* pairs on nearby even rows at once? The answer for the near-p range has a sharp size exponent. There is also a region in which **no** additive supply can do this. This section does not depend on the three new preprints.

**Theorem E.** Let `H=X^θ`, `0<θ<1` fixed. Let `X<p≤2X` run over primes in Mordell's six hard classes. Count p having *any* ES triple with *any* denominator in `[p−H,p+H]`.

* The count is `≤H X^{o(1)}`. Even pointwise the distance of such a denominator from p is at least `(√(57/92)−o(1))√p`. PROVED rel. ET and the small modular check below. Thus changing a summand by `O(H)` in **any number** of rows `p+O(H)=r+s, 0<s≪H` cannot reach more than `X^{θ+o(1)}` inputs. No limit on the arithmetic used or on the other denominators.
* For `3/4<θ<1` there are `≥H X^{−o(1)}` such p even in `1 mod 840`, with a **specific rounding decoder** from pairs in the nearby even rows: `s≍H`, `|r+s−p|≪D`, `|r−x|≤D`, with `D=X^γ` for **any** `1/2<γ<2θ−1`. At each such p there are `≫D²/log² X` working prime pairs. For `8/9<θ<1, (3+θ)/5<γ<2θ−1` we can instead insist on the **single** row `p+1=r+s`, with `≫D/log² X` working pairs per p. For the entire range `3/4<θ<1, (3+θ)/5<γ<θ`, that single-row result holds with a search of `O(1+DX/H²)` nearest integers instead of just one. PROVED relative to Dirichlet GRH (unrefereed Lean-check status as in STATUS §1B; these deductions not formalized), standard Dirichlet explicit formula/zero counting, the GRH ψ estimate for characters, van der Corput's second derivative estimate and elementary Fourier facts below. This matches the upper bound in the exponent even though `D=o(H)`; it is not every p.

### 10.1 No small change near p

The denominator p itself is impossible since `3/p` cannot be a sum of two unit fractions: `(3y−p)(3z−p)=p²` would need a divisor `−p mod 3`. For x near p with `x≠p` it follows that p does not divide x. In Type II `e=4x−p≤a+b≤x+1` by §6, impossible. Write x as `acd` in Type I. Then

    t=3b−a,   ce=a+b,   4abd=pe+1,
    x−p=(1−ad t)/e,     e | d t²+4,    e≡3 mod 4.                     (10.1)

The divisibility follows from `t≡4b mod e`, `4b²d≡−1 mod e`. Also `t≠0` since the odd e cannot then divide 4. We have `x/p=(1+1/(pe))(a+b)/(4b)`, so `a/b=3+o(1)`, `a/e∼3c/4` and `cd|t|≪H`. Sum over the `O(H log²(2H))` choices of c,d,t; each gives `X^{o(1)}` possibilities for e by the divisor bound and fixes `b=(ce+t)/4`, a and p. This uses the same weighted-line variables as `notes/z104/COMPLEMENT.md` §21 at slope 1:9 but with **fixed** slope, either side of the endpoint and a distance cutoff, not its wide-line hypothesis.

For the explicit gap, `adt` grows in absolute value: if a,d were bounded, so would b,e,p be. Consequently with `n=dt²` we have

    (x−p)²/p ∼ 3n/(4e).

If `e<n+4`, then `n/e≥2n/(n+4)`; for `n=1,2` the only possible proper divisor `e≡3 mod 4` is 3 at n=2, which would give `n/e=2/3`. But n=2 gives d=2, `|t|=1`, `4abd=pe+1` impossible at `p≡1 mod 8,e=3`. For n≥3 the proper-divisor lower bound is ≥6/7. If `e=n+4`, the only options with `n<19` are `n=d=3,7,11,15`, `t=±1`. In these cases

    4p=3c²de+2cdt−1,    4 | ce+t,

and checking c modulo 3360 excludes all six hard classes. This gives `n/e≥19/23`, as claimed. The edge `d=19,e=23,t=1,c=85` gives the hard prime `2368801`, x=`2367590`. Taking `c=85+3360j` keeps the congruence and gives the limiting constant **from below**: `(x−p)²/p=(57c−1)²/(4(1311c²+38c−1))<57/92`. ET's equations produce a triple on this integer family; infinitely many primes on it are **not** known here. The `−o(1)` cannot simply be dropped at finite primes: the same parameters with `c=25` give `p=205081`, `x=204725`, distance `≈0.78612√p`.

### 10.2 A high-multiplicity decoder

Given p and a prime pair r,s, take the nearest integer

    b = round((3p+1)/(6s−4)),   a=3b−2,   d=(3p+1)/(4ab),   c=(4b−2)/3.

Keep positive integral parameters. Set `s₀=(3p+1)/(6b)+2/3`. The output is

    x = r + (p+1−r−s) + (s−s₀),     y=bcd,     z=pabd.               (10.2)

Indeed `p+1−s₀=acd`, and `e=3` gives both ET equations. This is a fixed small rational operation with **rounding**, not the polynomial decoder excluded by §7. Here the exact correction on `p+1` is the rounding error in the original s-coordinate. The mechanism behind its large fibres is that the true parameter b is coarser than the supplied s, and not that primality enforces the final integer division. In fact (10.2) also works for suitable composite summands.

**Force the rounding and the division simultaneously on many p.** Choose `X/H≤b≤2X/H`, b odd, `b≡2 mod 3`, `b≡1 mod 35`. Then `(ab,210)=1`. Require

    p≡1 mod 840,     3p≡−1 mod 4ab.

These agree modulo 4 and specify one reduced class modulo `≍b²`. Relative to GRH it contains `≫X/(b² log X)` primes in the dyad since `b²≪X^{2−2θ}` with `2−2θ<1/2`; the ψ error is `O(√X log² X)`. Summing and bounding repetition by `τ(3p+1)` yields `≥H X^{−o(1)}` distinct p. At each such p, `s₀` is integral and in `[H/4,H+2/3]`, `0<p−x=s₀−1≤H`. For every `|s−s₀|≤D` the rounding is correct for large X, since `XD/H²=o(1)`. Independently pick primes within D of each of x and s₀; the same GRH estimate gives the nearby-row assertion. The exact-row version needs more care: an unquantified almost-all result would lose the entire family.

### 10.3 Force the exact row inside the thin family

Fix `(3+θ)/5<γ<θ`, set `D=X^γ` and choose `Q=X^κ` with `2−2γ<κ<min(1/2,3γ−1−θ)` (possible since γ>3/4 and `5γ>3+θ`). Take **any one** block `[T,T+D]` inside `[H/8,2H]`. Except at `≪D X^{−η}` even N for some η>0 in `[X,2X+1]` there are `≫D/log² X` prime pairs summing to N with s in this block. Here is a proof to specify the rate and the translation uniformity.

Use nonnegative smooth bumps `w(t/X)` and `v((t−T)/D)` with w supported in `(1/2,3)` and 1 on `[.8,2.2]`, v nonzero supported in `(0,1)`. Write S and B for the Λ-weighted exponential sums on the long and block scales with these weights and positive phase `e(αn)`. Use I and J for the respective unweighted Fourier **integrals** at frequency β. On the disjoint arcs `α=a/q+β`, `(a,q)=1`, `q≤Q`, `|β|≤2Q/(qX)` on the circle, put `S₀=μ(q)I(β)/φ(q)`, `B₀=μ(q)J(β)/φ(q)`; use zero elsewhere. Relative to GRH, for `q≤X` on any such rational approximation, the errors from the displayed main expressions satisfy

    S : ≪ X^{o(1)}√(qX)√(1+X|β|),      B : ≪ X^{o(1)}√(qH)(1+D|β|).

Expand the phase on units in Dirichlet characters: the sum of absolute normalized Gauss coefficients is at most `√φ(q)` by Parseval, and the principal coefficient is `μ(q)/φ(q)`. For B apply `ψ(u,χ)=1_{principal}u+O(√u log²(2qu))` at the endpoints and by partial summation, charging the variation over the **width** of the bump. Prime powers at primes dividing q cost `O(log² X)`.

For S we use the stated estimate for `U=1+X|β|≤1+2Q`. Pass to the inducing primitive character (same prime-power cost). Use the classical truncated von Mangoldt explicit formula, at a good height in `[X^4,X^4+1]`, on `X/2≤u≤3X`. Under GRH it gives `ψ(u,χ)=1_{principal}u−Σ u^ρ/ρ+O(log² X)` over nontrivial zeros up to this height in absolute ordinate; the usual nearest-prime-power error is `O(log X)` even at a jump and a possible real zero on the critical line is included. This is the standard truncated Dirichlet explicit formula with the zeta case for conductor one; GRH bounds low-zero contributions to the constant term. Partial summation costs `O(U log² X)` from the remainder. By GRH the zero of ordinate t costs at most √X times the absolute integral of `w(v)v^{−1/2} exp(i(t log v+2πβXv))` over v. Up to `|t|≤100U` this integral is `≪(1+|t|)^{−1/2}` by the second derivative test; farther out it is `≪|t|^{−2}` by integrating twice. With `O(log(q(2+|t|)))` zeros per unit interval this gives `≪√(XU) log² X` per character, sufficient.

Off the arcs Dirichlet approximation with denominator ≤`⌊X/Q⌋` gives `q>Q, |β|≤2Q/(qX)`; the long main term there is `≪X^{1+o(1)}/Q`. Hence globally `‖S−S₀‖∞≪X^{1+o(1)}/√Q` (on major arcs `qU≤3Q`, on minor arcs `qU≪X/Q`). Parseval gives

    ∫ |SB−S₀B₀|² ≪ X^{2+o(1)} D/Q + X^{1+o(1)} H Q.

For the second term, integrate `|S₀|²|B−B₀|²` using `|I(β)|≪X(1+X|β|)^{−3}`; at each q the contribution is `≪X^{1+o(1)}H q/φ(q)` after summing arcs. Both bounds are power smaller than `D³` by the strict inequalities on κ.

The N-th coefficient of `S₀B₀` is `D(∫v) Σ_{q≥1} μ(q)² c_q(N)/φ(q)² + o(D)` with Ramanujan sum c_q. Indeed on a completed arc Fourier inversion gives the weight convolution, exactly `D∫v` on this N-range. The total tail costs `≪D X^{o(1)}/Q`, by `|J|≪D`, the I bound and `|c_q(N)|≤(q,N)`; explicitly sum `q^{−2+o(1)}(q,N) min(1,(q/Q)²)` by divisors of N. The convergent singular series is bounded below by the positive twin-prime product at even N. Proper prime powers in either slot contribute `O(X^{1/2+o(1)})` uniformly. Parseval now proves the block claim.

Use a grid of blocks of length D in `[H/8,2H]` containing every possible s₀ in their union. The union of bad N has size `≪H X^{−η}`, power smaller than H. Thus after discarding all bad inputs `N=p+1` the count of p from §10.2 is still `≥H X^{−o(1)}`. In the block containing s₀ apply (10.2), including all integers within `O(DX/H²)` of the rounding center when that error is not o(1). Since `(3+θ)/5<2θ−1` for `θ>8/9`, the stated single-nearest regime follows. This proves E. ∎

**Replay and boundary.** `ulimit -v 900000; timeout 12 uv run --offline --no-project python -B scripts/z108_add_round.py` (one exact trial-division engine; review coverage in §0). E.g. at `236881+1=226129+10753` the decoder recovers `b=11,a=31,d=521`, changes the larger summand by `−15`, and outputs `(226114,80234,42084515341)`. F1–4: strict Type I, e=3 fixed, numerator 4 and the six hard classes used explicitly; no square, numerator-8, composite exhaustion or restricted zero inference. The prime-pair theorem is applied on a family whose size beats its loss, not at an arbitrary p. The shift rule pays the division on that family **only**. The first natural escape from the upper bound is to give up the near-p anchor entirely, for example use the position of two separated blocks to make the ratio x/p vary on an interval, not within `o(1)` of 1.
