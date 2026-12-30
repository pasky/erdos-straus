# ANCHOR — simultaneous phase compression and a closed family of actual misses

## §0

Result: At one prescribed prime a miss forces **one** large-order character with small sum of **absolute** phase distances on all the available prime occurrences, giving `N^{1−o(1)}` instead of `N^{1/2−o(1)}` collision excess in [FUSE](../z133/FUSE.md) §1. But even a whole connected component of the **actual** incidence graph, with branching on both sides to growing depth and full generation at every internal bank, can miss both targets at every vertex b, even using every divisor of its shift.

Label: PROVED relative to the tag hypothesis in §1 for the pointwise implication (elementary finite Fourier analysis, discrete Loomis–Whitney, lower linear sieve). PROVED relative to Dirichlet GRH, its classical prime-character estimate, PNT, Mertens, lower linear sieve, CRT and FUSE §2's preparation including [CUT](../z132/CUT.md) §2 for the examples. The `1−o(1)` tag conclusions (absolute incidence mass with cutoff in §1, and per selected q in §3) are CONDITIONAL also on FUSE §§3–5 incl. [KIT](../z132/KIT.md) §7.2's Hecke input and Dedekind ERH. GRH/ERH verification reports as there, unrefereed. All imports at `2585d112f`; no Hughes input. No effective onset or priority claim.

Scope: FUSE's diagonal Type II discharge, not arbitrary exits. The examples are ★-soluble hard primes. A positive fraction of the neighbours of **one** q is not a positive fraction of the total incidence law; the planted components have vanishing mass. No ES conclusion.

Review: none.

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

Set `t=b/(4g)`, `F=p+4g t²`, `M=4b`, `U=(ℤ/M)^×`, `Γ=ker(U→(ℤ/8)^×)`. Then `P|F` and every neighbour q divides F. A **single** `m|F` congruent to `−1` or `−p mod b` suffices. Indeed `F≡p mod b`; take `k=F/m` or `m`, respectively, so `k≡−p mod b`. We have `k>1`, and k is proper in F since `F≡1 mod 4`, hence `k<p` by size. At `x=(p+k)/4=gtV`, `k|4gt(V+t)` and `(k,4gt)=1`, so `j=(V+t)/k` is integral. This gives denominators `x,pgtj,pgVj`, debt one, without retaining any old slot or requiring credit b.

**Tag hypothesis.** Use even subset products of the tags. For some `Γ₀≤Γ` of index at most two containing every `−q` at b, require: in every quotient of Γ of **exponent** at most K, these products cover the image of `Γ₀`. Here and below coverage allows a different subset per target. By FUSE §5 this holds off absolute `o(1)` of μ among `I_b≤K`. Indeed the *sum* of absolute Fourier coefficients over nonprincipal characters of order `≤K` is `o(1)` after omitting at most the exceptional quadratic restriction ψ, not just for quotients of size `≤K`. Take `Γ₀=ker ψ` if this exception occurs, otherwise Γ. Its term at these targets is nonnegative or negligible, and `ψ(−q)=1`. This uses the good-b conditions in FUSE §§3–5; the same inversion applies below n on those conditions, as in [GRAFT](../z133/GRAFT.md) §3.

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

Apply this in U to the prime slots of `D′` (with multiplicity), first putting aside one copy of each tag and one neighbour `q₀`. Also put aside up to `d−1` occurrences in each class of `U/Γ₀` of order d, taking all if fewer. The quotient has size at most eight, so these reservations cost `O(1)` further slots. Whatever representative c of the whole coset is obtained, reserved slots of the last kind can multiply it into `Γ₀`: each class used in c has enough copies in reserve to negate its count modulo d. Multiply further by `q₀`. The non-tag choices thus cover `−c′ H^⊥` for some `c′∈Γ₀` (these choices may use further copies of tags when present).

If the restriction of H to Γ has exponent `≤K`, the tag hypothesis on `Γ/(Γ∩H^⊥)` corrects `c′` to the identity there. We get `−1 mod M`, a contradiction. When `D′` is P times just the bank primes, the only non-tag choices are q's; this hit uses an odd number since it is `7 mod 8` and the even tag product is `1 mod 8`.

Thus the restriction exponent exceeds K. It is the lcm of the restriction orders of the near generators. Choose `O(l)` of them realizing this lcm by strictly increasing it at each step. They can be combined to a single character of that restriction order with coefficients at most `l^9`. Indeed given current and new restrictions α,β, for `αβ^c` to retain their maximum order at each prime r of the lcm one must avoid at most one class of c mod r: on the r-primary part raise to `r^{e−1}` for the maximal exponent e, obtaining a vector equation over `𝔽_r` with at least one nonzero vector. For `r≤l²` the dimension-one lower linear sieve through level `l^8` leaves `≫l^9/log l` integers `1≤c≤l^9` (densities `≤1/r`, Mertens, unit rounding errors); the `O(l)` larger primes delete `O(l^8)` of them. Iterate, keeping the previous coefficient one in each multiplication. The triangle inequality and the trivial cost `O(J+1)` for all omitted slots now give (1).

For `j≤N/(20h l^15)`, the mean distance in turns of `∏_{q∈B} χ(q)^j` from 1 is at most `jh l^15/N`. Thus the mean phase has modulus at least `1/2`. Negate all q to work in Γ; this only multiplies the phase by a constant. These restriction powers are distinct. Parseval for the h-subset distribution proves the collision bound including the diagonal. Subtract `1/binom(N,h)≤1/(XN²)` since `h≤l²` and `binom(N,h)≥(N/h)^h`. This proves (2). ∎
