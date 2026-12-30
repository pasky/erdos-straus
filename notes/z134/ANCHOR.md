# ANCHOR — simultaneous phase compression and a closed family of actual misses

## §0

Result: At one prescribed prime a miss forces **one** large-order character with small sum of **absolute** phase distances on all the available prime occurrences, giving `N^{1−o(1)}` instead of `N^{1/2−o(1)}` collision excess in [FUSE](../z133/FUSE.md) §1. But even a whole connected component of the **actual** incidence graph, with branching on both sides to growing depth and full generation at every internal bank, can miss both targets at every vertex b, even using every divisor of its shift.

Label: Theorem A PROVED relative to the tag hypothesis in §1 (finite Fourier analysis, discrete Loomis–Whitney, multiplicative Chernoff, Markov, dimension-one lower linear sieve and Mertens). Theorem B except its tag conclusion PROVED relative to Dirichlet GRH, its classical prime-character estimate, PNT, Mertens, CRT and FUSE §2's preparation including [CUT](../z132/CUT.md) §2; also Erdős–Turán, Rankin, Markov, finite Fourier analysis, dimension-one lower linear sieve for `t₀` and Bonferroni truncation for both counts in §6. The `1−o(1)` tag conclusions (absolute incidence mass with cutoff in §1, per selected q in §4 condition 1) are CONDITIONAL also on FUSE §§3–5 incl. [KIT](../z132/KIT.md) §7.2's Hecke input and Dedekind ERH. Inversion for exponent-≤K quotients in §1 is our extension of FUSE's stated size-≤K result. Theorem C CONDITIONAL on these inputs, FUSE (5), the variant of A and our **not fully audited** β-order-only extension of FUSE §§3–5 in §7; also Hoeffding, Erdős–Turán and elementary moments. GRH/ERH verification reports as there, unrefereed. All imports at `2585d112f`; no Hughes input. No effective onset or priority claim.

Scope: FUSE's diagonal Type II discharge, not arbitrary exits. The examples are ★-soluble hard primes. A positive fraction of the neighbours of **one** q is not a positive fraction of the total incidence law; the planted components have vanishing mass and almost all their b-vertices are degree-one leaves, outside the intermediate tier. No obstruction to forcing on closed components with minimum b-degree n. At positive mass in the intermediate tier, §7 forces simultaneous phase restrictions on a subgraph with large minimum degrees on both sides and pairwise coprime large-prime parts around each q. No ES conclusion.

Review: Two independent hostile cross-lab Opus reviews of `17dcb27a2`, both ACCEPT-WITH-FIXES (links resolve on integration).

* [A](../../data/z134/xreview/REVIEW_ANCHOR_OPUS.md) `a8aeeff08`: §§1–2 line by line, §7 at parameter level, §§3–6 structural and parameter pass, §8 read. Replayed 1,054 payments, 60 deletion/Fourier toys and 2,000 lcm combinations.
* [B](../../data/z134/xreview/REVIEW_ANCHOR_OPUSB.md) `b42bae9f6`: §§1–7 line by line except the §7 large-coordinate extension (plausibility only); checked freezing, launch and closure counts and screens. Replayed 244 payments, 300 deletion lists, 141 coset cases, 3,000 combination tests and interval fibres through modulus 59.
* Both checked the §1 exponent inversion against FUSE's outputs and found the incorrect §4 (7) implication, replaced below. Neither independently verified the Kummer/Hecke internals, the β-only extension end to end (A checked the free-α counts), GRH/ERH, onset or priority. Post-review fixes not separately audited.

Triage: METHOD-CX (also a stronger necessary condition).

STATUS delta: none.

## 1. Exit and statements at one p

Use FUSE §§1–2. Fix a sufficiently large prime `p mod 840 ∈ {1,121,169,289,361,529}`. Put

    L=log p,   X=L^1000,   l=log X,   w=log l,   a=w^1.2,
    n=⌈exp(a)⌉,   K=⌊exp(a log log a)⌋,   J=2⌈10⁹ a log a / 2⌉.

The preparation gives `g=1` or `2`, `R=4g D²E`, `log R≤.00045J`, and a product P of J distinct `3 mod 8` tag primes in `(a³⁰,2a³⁰]`, `P=X^o(1)`. Join b and q by an edge for an actual FUSE incidence:

    b∈Ω={X<b<2X : R|b, P|b²+4pg},   Q=32X/P,
    Q<q≤2Q prime,    q≡7 mod 8,     q|b²+4pg,

including FUSE's discrepancy, possible exceptional sign and launch tests. In particular with `H=(Pq+1)/4` there is a prime `L⁸<t₀≤L¹⁶`, `3 mod 8`, dividing `p+4H²` with `(H,(t₀+1)/4)=1`. Write `I_b` for degree and μ for the projection of uniform edge measure to b.

Set `t=b/(4g)`, `F=p+4g t²`, `M=4b`, `U=(ℤ/M)^×`, `Γ=ker(U→(ℤ/8)^×)`. Then `P|F` and every neighbour q divides F. A **single** `m|F` congruent to `−1` or `−p mod b` suffices. Indeed `F≡p mod b`; take `k=F/m` or `m`, respectively, so `k≡−p mod b`. Since `4|b` and `p≡1 mod 4`, `k≡3 mod 4` and `k>1`. Also `F≡1 mod 4`, so `F/k≡3 mod 4` and `k≤F/3<p` since `F≤p+X²`. At `x=(p+k)/4=gtV`, `k|4gt(V+t)` and `(k,4gt)=1`, so `j=(V+t)/k` is integral. This gives denominators `x,pgtj,pgVj`, debt one, without retaining any old slot or requiring credit b.

**Tag hypothesis.** Use even subset products of the tags. For some `Γ₀≤Γ` of index at most two containing every `−q` at b, require: in every quotient of Γ of **exponent** at most K, these products cover the image of `Γ₀`. Here and below coverage allows a different subset per target. Extending FUSE §5's inversion from quotient size to exponent, this holds off absolute `o(1)` of μ among `I_b≤K`. Indeed the *sum* of absolute Fourier coefficients over nonprincipal characters of order `≤K` is `o(1)` after omitting at most the exceptional quadratic restriction ψ, not just for quotients of size `≤K`. Take `Γ₀=ker ψ` if this exception occurs, otherwise Γ. Its term at these targets is nonnegative or negligible, and `ψ(−q)=1`. This uses the good-b conditions in FUSE §§3–5; the same inversion applies below n on those conditions, as in [GRAFT](../z133/GRAFT.md) §3.

**Theorem A.** At any b with the tag hypothesis and at least one neighbour, let `D′|F` be any multiple of P and of at least one neighbour. If no divisor of `D′` is `−1 mod M`, there is a character χ of U with

    ord(χ|Γ)>K,      ∑_{r prime} v_r(D′) ‖χ(r)‖ ≤ l^15,              (1)

where `‖e^{2πiθ}‖` means distance of θ to the nearest integer. In particular take `D′=F` under failure of ES at p. Or take P times the product of a bank, in which case it suffices to miss with the even-tag, odd-q rule of FUSE (we verify this in §2).

For **every** subbank A of N neighbours dividing that `D′`, `n≤N≤K`, put `h=⌈(l+2 log N)/(log N−2w)⌉`. Two independent uniform h-subsets B,C of A then satisfy

    Pr[B≠C, ∏_{q∈B} q ≡ ∏_{q∈C} q mod M] ≫ N/(h l^15 |Γ|).         (2)

This is `N^{1−o(1)}/|Γ|` on the right, at the same `h=(1+o(1))l/log N` as FUSE. Thus, for example, `N^.99/|Γ|` as an upper bound at **one** such actual subbank would pay. There is no assertion that the tier has mass or that its complement pays.

## 2. Absolute rather than squared phase distances

We give the inverse argument. Use additive notation temporarily in a finite abelian group of order `≤8X`. Take any list `x₁,…,x_s`, `s≤2L`, and the set S of its distinct subset sums, including zero. Write `S_i` for the image omitting slot i. The deletion observation in [z99 LIT_UPDATE](../z99/LIT_UPDATE.md) §6A applies: take the lexicographically first binary representation of each point. Deleting a coordinate leaves the first representation of its own sum on the remaining slots. Discrete Loomis–Whitney gives `∏ |S_i| ≥ |S|^{s−1}`. Consequently

    δ_i=|(S+x_i)∖S|/|S| ≤ 1−|S_i|/|S|,      ∑ δ_i ≤ log |S|,

since `S_i+x_i⊆S`. For an empty list the sum bound is automatic.

Normalize the squared Fourier magnitudes of `1_S` to a probability ν. For every integer `j≥1`, translation, Parseval and the triangle inequality for symmetric difference give

    E_ν (1−Re χ(x_i)^j) ≤ j δ_i.

At `0<u≤1/2`, averaging `1≤j≤⌈2/u⌉` costs `O(δ_i/u)` and the average integrand is `≥1/2` if `‖χ(x_i)‖≥u`, by the geometric series. Integrate the resulting tail bound `min(1,O(δ_i/u))`. Since positive `δ_i≥1/|S|`,

    E_ν ∑_i ‖χ(x_i)‖ ≪ (1+log |S|)².                                (3)

The powers here are a **boundary test**, not extra copies in a subset.

Partition the list into two disjoint parts so that for every character with full sum of distances `>l³` each part has at least one quarter of that sum. Independent fair assignment works: for a sum T of weights in `[0,1]`, the lower tail below `T/4` is `≤exp(−cT)` by the multiplicative Chernoff bound, and there are at most `8X` characters. Let H be generated in the dual by all characters with full sum `≤l³`. For the two subset images `S₁′,S₂′`, (3) gives `1−O(1/l)` of each Fourier energy on H. Thus for each image some coset of `H^⊥` has density `>1/2` in the sense that the image occupies more than half of it: projection onto H averages the indicator on those cosets, and the ratio of projected to total squared norm is the average coset density seen from a uniform image point. The sum of the two images therefore contains a **whole coset** of `H^⊥`, by intersection inside the subgroup. Its representative can be taken to be an actual subset sum.

Apply this in U to the prime slots of `D′` (with multiplicity), first putting aside one copy of each tag and one neighbour `q₀`. Also put aside up to `d−1` occurrences in each class of `U/Γ₀` of order d, taking all if fewer. The quotient has size at most eight, so these reservations cost `O(1)` further slots. The near generators of H use the full **non-reserved** list only; the omitted slots cost `O(J+1)` in (1). Whatever representative c of the whole coset is obtained, reserved slots of the last kind can multiply it into `Γ₀`: each class used in c has enough copies in reserve to negate its count modulo d. Multiply further by `q₀`. The non-tag choices thus cover `−c′ H^⊥` for some `c′∈Γ₀` (these choices may use further copies of tags when present).

If the restriction of H to Γ has exponent `≤K`, the tag hypothesis on `Γ/(Γ∩H^⊥)` corrects `c′` to the identity there. We get `−1 mod M`, a contradiction. When `D′` is P times just the bank primes, all tags occur once and were reserved, so the coset representative and non-tag corrections use q's only. This hit uses an odd number of q's since it is `7 mod 8` and the even tag product is `1 mod 8`.

Thus the restriction exponent exceeds K. It is the lcm of the restriction orders of the near generators. Choose `O(l)` of them realizing this lcm by strictly increasing it at each step. They can be combined to a single character of that restriction order with coefficients at most `l^9`. Indeed given current and new restrictions α,β, for `αβ^c` to retain their maximum order at each prime r of the lcm one must avoid at most one class of c mod r: on the r-primary part raise to `r^{e−1}` for the maximal exponent e, obtaining a vector equation over `𝔽_r` with at least one nonzero vector. For `r≤l²` the dimension-one lower linear sieve through level `l^8` leaves `≫l^9/log l` integers `1≤c≤l^9` (densities `≤1/r`, Mertens, unit rounding errors); the `O(l)` larger primes delete `O(l^8)` of them. Iterate, keeping the previous coefficient one in each multiplication. The triangle inequality and the trivial cost `O(J+1)` for all omitted slots now give (1).

For `j≤N/(20h l^15)`, the mean distance in turns of `∏_{q∈B} χ(q)^j` from 1 is at most `jh l^15/N`. Thus the mean phase has modulus at least `1/2`. Negate all q to work in Γ; this only multiplies the phase by a constant. These restriction powers are distinct. Parseval for the h-subset distribution proves the collision bound including the diagonal. Subtract `1/binom(N,h)≤1/(XN²)` since `h≤l²` and `binom(N,h)≥(N/h)^h`. This proves (2). ∎

## 3. The local forcing premise fails, even on a closed component

**Theorem B.** Choose `N=n` or `N=2K`. At infinitely many primes `p≡1 mod 840` with ★, there is a FUSE preparation with `g=1` and a **connected component** of its bipartite graph which is a tree rooted at a prime q. With

    d=⌊.0001 l/J⌋ → ∞,

its layers alternate q,b, ending in b at distance `2d−1` from the root. The following hold simultaneously:

* Every q vertex has its **full** `≍2^J/R` actual neighbours, not a selected subtree. At each such q, `1−o(1)` of those b satisfy the tag hypothesis with `Γ₀=Γ` (this clause uses FUSE's Hecke inputs). In particular this is true at the root where **all** adjacent b are internal.
* Every internal b has exactly N neighbours, the leaves have one. At every internal b the ratios `q_i/q_j` of neighbours generate **all of Γ** modulo `4b`.
* At **every** b in this component,

      m|F  ⇒  m≢−1,−p mod b.                                        (4)

  There is no restriction on the prime factors, size or multiplicities of m, and the modulus here is b, **not** `4b`.

The component has `≤L^.2` vertices; compared with FUSE (5) its total μ-mass is `≤X^{−.999+o(1)}`. This does not realize the concentrated alternative on appreciable mass. The last b layer outnumbers the preceding b layer by a factor `≍(N−1)2^J/R`, as at each transition. Hence `1−o(1)` of b-vertices are degree-one leaves. At `N=n` only the internal b lie in the tier `n≤I_b≤K`; `N=2K` tests the higher-multiplicity alternative `I_b>K` internally, with **no** b in the intermediate tier. This refutes local forcing even with arbitrarily many full layers around the root, not forcing from minimum b-degree n on a closed component. In contrast with [TENSOR](../z133/TENSOR.md) §10, b is tied to every one of its q's, the common tags may be used separately, the q's are shared by many banks, and (4) includes both targets and the unprogrammed cofactor. We vary p **only to disprove a local forcing principle**.

Here is the construction. First make an incidence tree by prescribing p modulo small primes, one q at a time. At each b put its outgoing q's into one of many boxes in Γ. We keep the spread **inside** that box for generation, while spending the choice **between** boxes to make the harmonic weight of accidental completions small. Then sieve p in the resulting progression, including an upper sieve after fixing an unprogrammed divisor. Simply avoiding each extra neighbour separately by a union bound would not work for this many vertices.

### Freezing the scales

Temporarily use a reference `X=(log Y)^1000`, `L=log Y`, and seek p in

    Y<p≤Y+Z,       Z=Y X^−10.

The resulting change of X is `O(X^−9)`. Take arbitrarily large reference values `X=m+1/3` with m integral. No b or q crosses an endpoint: `32X/P` and `64X/P` have distance at least `1/(3P)` from integers for every possible P. We may assume all floors and ceilings of `n,K,J,d`, the D,E counts and the tag-pool endpoints at powers `a²⁰,a³⁰,a⁴⁰` (including twice these powers) are stable throughout. Indeed over a dyad of reference X the monotone quantities have `X^o(1)` integer crossings, including for d by splitting at the J jumps. Delete the `O(1)` nearby m per crossing. Use D,E from FUSE §2. The optional CUT §2 test for E is p-independent given X and `T=exp(a)`: it bounds the reciprocal sum over odd nonsquares `1<f≤√(8XT²)` with `(r/f)=1` for every prime `r|E` by `T^−10`. Use the largest X and T in this tiny interval (the prime pool and count are unchanged), which only strengthens the test. The discrepancy margin below is strict. Other inequalities on the reference scales will have slack.

Write C for the full prime class `3 mod 8` in the tag dyad. Prescribe

    p≡1 mod 840,      p≡−1 mod 11,       p≡−1 mod r  (r∈C).           (5)

Thus all of C splits for `−p`, and there is no exceptional ψ in FUSE §2 by its whole-class GRH bound. Fix P satisfying that section's empirical tests. Now `Ω` uses the roots `±2` at its tags. This is a legitimate choice for all eventual p in the progression. Also `11|p+1` gives ★ with `(u,B,C)=(1,(p+1)/11,3)` in FRONTIER §2.1's notation.

Let `𝒯` contain all positive products of primes dividing `840·11·∏_{r∈C}r` with exponents between 0 and `⌈10l⌉`. Thus `|𝒯|=X^o(1)` and `max_{T∈𝒯} log T = X^o(1)` since `|C|≪a³⁰`. We arrange later that this includes all divisor contributions from these primes. Call a b admissible here if it lies in Ω and

    ω(b)≤l^.25,      b∤T u+1     (T∈𝒯,  1≤u≤X^.05),
    ∏_{r in (5)} r^{v_r(b)} ≤ X^.01.                                (6)

There are `o(Q/l)` exceptions in Ω, the budget needed for §4's two-q observation. Indeed `∑_{b≤2X} 2^{ω(b)}≪X log X` by summing squarefree divisors, while `log P=o(l^.25)`. With the ω cutoff, each `T u+1` has only `X^o(1)` possible b divisors: choose at most `l^.25` primes among `O(log(Tu+1))` and their exponents at most `O(l)`. The count for the second condition is `≤X^{.05+o(1)}`. The last condition costs at most `2X · X^−.005 ∏_{r in (5)}(1−r^−.5)⁻¹ = X^{.995+o(1)}` integers by summing over divisors and Rankin. In particular there is an admissible seed since `|Ω|∼2^J X/(RP)`.

## 4. One q with all its neighbours

Fix an admissible b. For a candidate prime `Q<q≤2Q`, `7 mod 8`, `q∤b`, the prescription `p≡−b²/4 mod q` gives precisely the b-side neighbours

    𝒩_b(q)={c∈Ω : c≡±b mod q},

provided the q tests pass. For the root use the seed as b, making it one of the first-layer vertices. Otherwise b is the previously constructed parent. All but `o(Q/l)` candidates meet the following conditions, uniformly in b:

1. The FUSE discrepancy test holds, `|𝒩_b(q)|≍2^J/R`, all members are admissible, and a fraction `1−o(1)` satisfy the tag hypothesis with `Γ₀=Γ`.
2. For every `c∈𝒩_b(q)`,

       c∤q T u+1       (T∈𝒯, 1≤u≤X^.05).                           (7)

First enforce admissibility in condition 1. For any fixed `c≠b` there are at most two q in question: one each from `b±c` since `Q²>4X`. Thus (6) removes only `o(Q/l)` candidates, and b itself is admissible by assumption.

For (7) take `c=σb+hq` with `σ=±1`, `|h|≤4X/Q≤P`. At `c=b` we have `σ=1,h=0` since `q∤2b`. A violation puts q in at most one class modulo b for fixed T,u, hence gives at most one q since `2Q<b`. This case is needed for the seed at the common root q; at later insertions the parent's outgoing q's are also controlled by §5. For `c≠b` we have `h≠0`. Multiplying `qTu≡−1 mod c` by h and using `hq≡−σb mod c` gives

    c | σbTu−h,           q=(c−σb)/h.

The dividend is nonzero since `|h|≤P<X<b` and its log absolute value is `X^o(1)` by the height of 𝒯. Count only admissible c: with `ω(c)≤l^.25` there are `X^o(1)` possible divisors in range by the prime-and-exponent count in §3, without bounding the unrestricted divisor function. Each fixes the common q, so summing over σ,h,T,u removes at most `O(P)|𝒯| X^{.05+o(1)}=X^{.05+o(1)}` candidates, even testing **all** its neighbours.

For the remaining assertions it matters that the q-root is **prescribed by the parent**, not an independent uniform root. For any fixed `1≤e≤W²`, `W=K^100`, prime to P, consider the `2^{J+1}` roots for `c=Re z` modulo `Pq` with the above signs. The mean discrepancy of `z/(Pq)` on the circle, averaged over the candidate primes, is `≪exp(−.017J)`. Indeed in the CRT cosine product omit the q-coordinate, whose phase may depend on the parent. At any frequency `1≤j≤exp(.02J)` all but `o(J)` tags do not divide j. On uniform unit digits q modulo P the mean squared cosine at each of these coordinates is at most `1/2` by the geometric series, independently. The factors `Re` only permute these digits. By Dirichlet GRH in classes modulo `8P` the actual digit probabilities are `≪1/φ(P)` (omitting `q|b` loses at most one prime). Cauchy and Erdős–Turán prove the mean bound. At `e=1` discard `o(Q/l)` candidates to get discrepancy `≤exp(−.012J)`, stronger than the test. The interval length `X/(RPq)` then proves the stated degree by `log R≤.00045J`.

Here are details on retaining the FUSE tag test. For each e the same calculation with interval length `X/(RePq)` gives average fraction of neighbours with `e|c/R` at most `O(1/e+exp(−.015J))` among the retained q (zero if `(e,P)>1`). As in FUSE §3, the expected log contributed by prime powers `y^j≤W²`, `y≤W`, is `O(log W)` by Mertens. A larger power requires one in `(W,W²]`, of total reciprocal weight `o(1)` for bases `≤W` (split at `√W` and sum the geometric tails). The discrepancy costs are negligible since `log W=o(J)`. Thus only `o(1)` on average have part of `c/R` supported through W exceeding `exp(.0001J)`. The other FUSE §§3–5 deletions cost `O(|Ω|(K^−5+exp(−.0002J)))` **ambient** c. Those tests use the fixed tag roots, not the unknown p beyond (5). By the two-q observation their average fraction is `O(l(K^−5+exp(−.0002J)))+O(R/2^J)=o(1)`, allowing the parent itself. Markov gives condition 1. This last tag paragraph may be omitted, along with the corresponding clause of Theorem B, without the Hecke inputs.

### Avoiding unwanted edges while growing

At each insertion require that q is new, divides no existing vertex b-value, and that no old b-value other than the parent occurs in `𝒩_b(q)`. For each old prime q′, require that no new c is `0` or either old root modulo q′. The first restrictions lose `O(1)` candidates per old vertex by size. For the last ones write `c=±b+hq`, `0<|h|≤4X/Q≤P`; for each h and old q′ a forbidden congruence costs `O(1)` candidates since `|h|<q′`. Thus these costs are `O(P)` per old vertex. These conditions also ensure that no programmed prime q divides **any** b-value, since `q∤b` at its insertion.

The root and every new q take **all** their neighbours. At each internal b we will add `N−1` new q's, each with its own new children. The size cap throughout these choices follows from the depth: at most `2^{J+1}` neighbours per q even before discrepancy, `N≤2K=exp(o(J))` per b, hence the vertex count is `≤(2^{J+1}·2K)^{d+1}≤L^.2`. Thus the avoidance costs are negligible even in the smaller pools below.

## 5. Selecting the outgoing bank at b

Let `q₀` be its incoming prime. The prime factors of `F(b)` at **programmed** primes will only contribute divisors from the following list, by §6:

    e = T q₀^ε ∏_{q∈S} q,       T∈𝒯, ε=0,1, S any subset of the outgoing q's.

Use just e prime to b. Let `𝓔_b` be their set of residues modulo b. We will have

    |𝓔_b|≤X^{.8+o(1)},      ∑_{u≤2√Y : −1∈u𝓔_b mod b} 1/u ≤ X^−.04.     (8)

The terms with `S=∅` alone, including all terms at a leaf, satisfy this: (6) and (7) exclude `u≤X^.05`. For a given residue the remaining reciprocal sum is `O(X^−.05+L/b)` by spacing. There are `X^o(1)` residues in this part.

For an internal b write Γ as a product of cyclic groups of orders `m_i≥2` using `r≤ω(b)+1` factors by CRT and the prime-power unit theorem (at `2^v∥M`, `v≥4`, the units `1 mod 8` form a cyclic group of order `2^{v−3}`). In each cyclic coordinate partition consecutive residues into `⌊m_i^.2⌋` intervals of lengths differing by at most one. Every length is at least two, at most `3m_i^.8`, and at least `m_i^.8/2`. Their products are boxes. Use the coordinates of **`−q`**. For one box B and `1≤j≤N−1`, let `C_j(B)` be the set of sums of j points of B, allowing repetition **only for this upper bound**. Then

    |C_j(B)| ≤ ∏_i (4j m_i^.8) ≤ X^{.8+o(1)},

since `r log(2K)=o(l)`. Thus selecting all outgoing q's from one B proves the first bound of (8), allowing the sign `(-1)^j` for actual products and projecting from M to b.

We choose the box before choosing individual primes. Give it cost equal to the sum in (8) with only the nonempty S, enlarged to the union of the translated projected `C_j(B)` just described. For fixed `u,T,ε,j` the number of candidate primes q whose box can incur this test is at most `X^{.8+o(1)}`. Indeed a prescribed residue mod b has at most four lifts mod M, and a nonunit product cannot give `−1`. At each lift the coordinate of `j(−q)` in additive notation must be within `3j m_i^.8` of the prescribed coordinate since all j factors come from its box. Each allowed coordinate has at most j preimages. This gives `∏_i O(j² m_i^.8)` possibilities, and `q≤2Q<M`. Thus the mean cost over the `≫Q/l` prime candidates is `≤X^{−.2+o(1)} L` by the harmonic sum over u. Boxes of cost above `X^−.10` lose `o(Q/l)` primes. This is a class calculation, not a count of the exponentially many subsets.

### Generation is retained

Before requiring the conditions of §4 or the cost bound, the primes `7 mod 8` in the dyad, discarding nonunits of M, give the Haar proportion on Γ within absolute error `X^{−.5+o(1)}` for each box and each intersection of a box with a fibre of **any** character. Indeed in normalized finite Fourier expansion an interval has coefficient absolute sum `O(log(2m_i))` by a geometric sum, so the box costs `X^o(1)`, and a character fibre costs at most one by orthogonality. Extend characters of Γ to U and project at 8. For nonprincipal restrictions all twists remain nonprincipal; the Dirichlet GRH prime-character error is `O(√Q log²(MQ))` before normalization, and omission of primes dividing M is harmless. The box Haar masses are `≥X^{−.2−o(1)}`. For a nonprincipal character fix all coordinates except one on which it is nontrivial. At most `2/3` of a consecutive interval of length at least two can have one character value there, since a fibre is a class modulo an integer at least two.

The failed conditions of §4, avoidance of the prior tree and high costs removed `o(1)` of the candidate primes. Hence some box of low cost retains at least `.99` of its count. In its retained pool, of size `≥X^{.8−o(1)}`, no nonprincipal character fibre has proportion above `.8`. Take `N−1` independent draws. For a fixed character the chance that all values coincide is at most `.8^{N−2}` by conditioning on the first. Even summing over `≤8X` characters this tends to zero. Repetitions and violations of §4's avoidance between different draws cost `o(1)` as well: expose in order, and for each earlier vertex at most `O(P)` candidates are forbidden. Thus distinct outgoing q's can be chosen with their ratios generating Γ by character duality. Together with the empty case, the cost bound proves (8). This completes the tree choices.

## 6. Making the whole tree actual; all remaining factors

Let 𝔅 and 𝒬 denote its two vertex sets. Complete (5) to a single reduced progression `p≡v mod A` as follows.

* For each prime r in (5), lift to modulus `r^{⌈10l⌉}` avoiding `p≡−b²/4` there for all `b∈𝔅` at odd r. There are more lifts than forbidden classes since `|𝔅|≤L^.2`; at 2 the shift F is odd. This explains 𝒯.
* At each `q∈𝒬` take the root prescription of §4, lifting mod `q²` so `q²∤F(b)` for every b, possible since `q>|𝔅|`. Exactly the incident q's divide each F among 𝒬.
* For each q choose a distinct prime `t₀∈(L⁹,2L⁹]`, `3 mod 8`, with `H=(Pq+1)/4`, `(H,(t₀+1)/4)=1`. Exclude primes dividing H or any `b(b²−16H²)`, `b∈𝔅`. No factor is zero since `4H>32X`; these exclusions and previous choices cost `O((|𝔅|+|𝒬|+1)l)`. To see supply, sieve the `3 mod 8` primes against `−1` at odd `r|H` through `l⁴`, level `l^40`. Densities `1/(r−1)` have dimension one by Mertens, and summing the Dirichlet GRH progression errors `O(L^{9/2} log² L)` suffices. This leaves `≫L⁹/(l log l)` primes. Larger r cost `O(l(L⁹/l⁴+1))` even counting integers; `(t₀+1)/4` is odd. Set `p≡−4H² mod t₀`; then `t₀∤F(b)` throughout. This gives the required launch without further restrictions on p.

These sets of primes are disjoint, and `log A≤L^.3` by the vertex cap, `|C|≪a³⁰` and the sizes of the individual prime powers. Only primes from (5) can divide both A and any b, so by (6)

    (A,b)≤X^.01.                                                    (9)

The product of distinct primes alone would not bound this gcd with the lifted progression.

### Closure sieve

For each prime s in `(Q,2Q]` not in 𝒬 forbid p in the nonzero classes `−b²/4 mod s` for `b∈𝔅`. This is stronger than excluding extra edges. Let `h_s≤L^.2` be the number of such classes and

    ρ=∏_s (1−h_s/(s−1)) ≥ exp(−O(L^.2)).

There are `≫ Zρ/(φ(A)L)` surviving primes in the progression in our interval. Here and for the upper count below one can use plain Bonferroni through adjacent orders near `L^.4`. Indeed the sum of densities is `O(L^.2)` by Mertens. The exponential-series tail at this truncation is `o(ρ)` by the factorial bound. The total number of terms after expanding residue classes is `≤exp(O(L^.4 log X))=Y^o(1)`. Dirichlet GRH gives absolute error `O(√Y L²)` per class (all moduli `Y^o(1)`), negligible in total even in the short interval. This proves the lower count by CRT. Every programmed q now passes the actual tests, and its entire Ω-neighbourhood is exactly the one taken in §4. Conversely there is no further q at any constructed b. Since P and the choice of Ω apply globally, this proves component closure.

We will also count surviving primes from above by **integers** in an additional class modulo B, compatible with the progression and with `lcm(A,B)≤Y^.6`. If B contains at most one sieving prime, omit it. The resulting bound is

    ≪ Zρ / lcm(A,B).                                                (10)

The densities here are `h_s/s`; replacing `s−1` by s changes the product by `1+o(1)` since `∑ h_s/s²=o(1)`, and omitting one s does too. The same truncation and the integer rounding cost `Y^o(1)` suffice. This comparison avoids paying `ρ^−1` when testing a completion.

### Unknown factors, with no smoothness cutoff

If (4) fails then, by taking a complementary divisor if necessary, some `m≤√F≤2√Y` has one of the two residues (`F≡p mod b`). Write it `m=e u` with e supported on A and `(u,A)=1`. Then `e mod b∈𝓔_b`, and u is coprime to every sieving prime by closure (the omitted zero p-class cannot occur at a prime `p>2Q`). Necessarily `p≡−b²/4 mod u`. Compare every count to the lower count in the closure sieve.

* For `m≡−1 mod b`, use (10) with `B=u` just **once per u**, irrespective of which e worked. By (8) the total relative cost is `≪L X^−.04` at this b.
* For `m≡−p mod b`, impose also `p≡−e u mod b` for each of the `≤X^{.8+o(1)}` residue choices. We need `(b,u)=1`, and at most one sieving prime divides b since `Q²>2X`. Apply (10) with `B=ub` to each compatible class: `lcm(A,B)=Aub/(A,b)≤Y^{.5+o(1)}`. Thus the relative cost is

      ≪ L X^{.8+o(1)} (A,b)/b · ∑_{u≤2√Y} 1/u ≤ L² X^{−.19+o(1)}.

Even after summing over all `≤L^.2` vertices b the loss tends to zero, since `L=X^.001`. This finishes Theorem B. ∎

## 7. What an appreciable mass of misses would force instead

Here p is prescribed again. Put `W=K^100`, `D₀=2^J/R`, `U₀=Q/l`. We give an implication distinguishing the global case from Theorem B. Use Theorem A's inputs **including** the FUSE tag estimates.

**Theorem C.** Suppose b with `n≤I_b≤K` missing `−1 mod M` among all divisors of F have μ-mass at least a fixed `δ>0`. There is a subgraph on such b with `≫_δ U₀` prime vertices, in which

* each retained b has degree `≫_δ I_b` and one χ as in (1) with `D′=F`, satisfying `‖χ(q)‖≤l^16/I_b` on **every retained edge**;
* at every retained q there are at least `K^19` neighbours, with the parts of their b's supported above W **pairwise coprime**. Each χ has order `>K` already on those large prime coordinates, not necessarily at a single prime.

Thus, at one q, the large-coordinate restrictions live on disjoint factors in the CRT product, not necessarily independently distributed values. The phase statement is on the **full** character. In particular there must be cycles with the phase restrictions in force on both sides, not just many branches with one common parent. No assertion that this rules out the hypothesis.

**Large coordinates in (1).** On FUSE's survivors write `b=R z₀ v`, with `z₀` supported through W and v above W. In the tag hypothesis we may allow all quotients in which just the image of `(ℤ/v)^×` has exponent `≤K`. This is a slight extension of the stated FUSE estimate: in its §§3–5 test all characters `αβ` on `Γ=Γ_α×(ℤ/v)^×` with `ord β≤K`, leaving α free. Bound (7) there already counted **all** `|Γ_α|` choices, including on every stripped residual list. In (8) a selected active prime of v still has order `≤K`, and after removing it or the greedy product of active primes, the residual β still has order `≤K`. Both nonnegative enlargements use only those facts and the same residual count; the Kummer estimates sum only local orders on v, with α a fixed phase. For small β-conductor the bound on `4Rz₀` still gives the same Gram test. Thus the same absolute Fourier sum, Markov deletion and exceptional-sign correction apply on this larger list. In §2 use this quotient criterion and take lcm's and combine generators on `(ℤ/v)^×` in place of Γ. This proves the asserted variant of (1) outside an absolute `o(1)` of μ in the indicated tier.

**The common-q arithmetic.** The number of ordered triples `(q,b,c)` of two edges, `b≠c`, with any common prime `y>W` dividing b and c, is

    ≪ U₀ D₀² K^−99.                                                 (11)

Unlike the three-output argument of [ONETAG](../z133/ONETAG.md) §5, here `log W=o(J)` and we need the remaining signs even for two outputs. Orient c by `ε=±1` so `b≡εc mod q`. Let A be the tags where the roots b and εc differ, `P_A` their product and `P_* = P/P_A`. Then

    b−εc=R q P_* u,        0<|u|<P_A/(8R).                           (12)

In particular A is nonempty. For `|A|>3J/4` count sign patterns trivially. For each q and A, the signs of b at P and q, and ε, specify both roots modulo `Pq>32X`, hence at most one pair. This costs `O(U₀ 4^J exp(−J/8))` by the binomial tail, within (11).

For the remaining A, fix ε and b's signs at `P_A`. We can charge q by uniform unit digits modulo P times `O(U₀)` for upper bounds independent of the particular root at q, by GRH in progressions. On the A digits, (12) specifies u modulo `P_A` since `R q P_* u≡2b mod P_A`. Thus u is unique if present, and these digits pass at probability `O(1/R)` by counting nonzero integers in the interval, with `P_A/φ(P_A)=O(1)`. Freeze them. A common prime y as above must divide u, since b is a unit at `Pq` and `y∤R`. There are `O(log P)` choices, now fixed **before** the complementary q digits.

For each candidate y prime to P (automatically `<q` by (12)) the fraction of the remaining `2^{J−|A|}` tag orientations giving b in range with `Ry|b` is, on average over these complementary digits, `O(1/(Ry)+exp(−.03J))`, for either q-root. Indeed use `b=Ry z` and the interval `0<z/(Pq)<1/(16Ry)` on the circle. Discard the q and A factors of the Fourier magnitude as in §4; the remaining independent cosine second moments give mean absolute coefficient `≤2^{−(J/4−o(J))/2}` through frequency `exp(.04J)` since only `o(J)` tags can divide such a frequency. Erdős–Turán gives the claimed bound with a majorant depending only on the complementary digits: the arbitrary rotations from q and A do not matter. This justifies charging q by its unit digits, without assuming uniform roots at q. Summing signs and A costs at most a constant times `4^J`; altogether this case costs

    ≪ U₀ 4^J (log P)/R · (1/(RW)+exp(−.03J)),

which proves (11).

**Pruning.** The whole graph has `≍U₀D₀` edges and maximum q degree `O(D₀)` by FUSE §2. Keep the indicated b outside the deletions and remove their edges violating the phase bound; (1) costs at most `I_b/l` edges per b. Independently sample each remaining b with probability `K^20/D₀`. The expected edge count is `≫δ U₀ K^20`; the expected sum of original degrees of sampled b is `O(U₀ K^20)`. By (11) deleting all edges involved in a shared-large-prime conflict costs `O(U₀ K^−59)` in expectation. Truncate q degrees at `C_δ K^20`: the expected loss is `O(U₀ K^20/C_δ)` by the binomial second moment at each q. Finally repeatedly delete q vertices of degree below `K^19` or b vertices below `c_δ I_b`. The total further cost is at most `O(U₀ K^19)` plus `c_δ` times the sum of sampled original degrees. Choosing the constants in order, some outcome has `≫_δ U₀ K^20` edges left, proving C by the truncation. ∎

## 8. Scope of the obstruction

Theorem A compresses the whole available list, not just one fixed random half, and (2) uses products near the first degree with enough subsets. Theorem B precludes discharging an arbitrary local cluster merely from genuine divisibilities, full q-neighbourhoods, generation and the stated tag proportions: the boundary leaves are real and no extra factor of F saves any b in it. At internal b passing the tag test, A therefore forces (1) despite full generation; the ratios generating Γ do not guarantee a one-use hit. The missing step is still to use the **size or global distribution** of the law, or another exit. Under a counterexample at p, (1) with `D′=F` would have to hold simultaneously on every tagged b; a proof excluding this only at exceptional multiplicities would still need a supply theorem there. None of the construction's p-averages is a prescribed-p inference.

**Screens.** F1: `q≡7 mod 8` split for `−pg` is impossible at an odd unit square, both g. F2: the literal 4 in `F`, `4H−1`, the credit and payment formulas gives no extra even factor for `8/131,8/241`. F3: primality in the twists, sieving and gcd checks; no inference at 105 or 4545. F4: neither the existence of a successful window nor ★, López or `II₁` is asserted at 409,2521,3361. No exclusion of near-squares in A. All hits are one-use products on one integer, never a pool across b.
