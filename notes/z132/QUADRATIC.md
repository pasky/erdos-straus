# QUADRATIC — separating sparse and crowded landings

## §0

Result: For the fixed-length descent of [SMOOTH](SMOOTH.md) at `cc2067698`, the open (Q) can be replaced by two raw estimates. On crowded landings only an **upper bound with loss `exp(w^1.05)`**, not even a fixed log power, is needed. On single labels it suffices to compare to the **empirical** root count at that label, to relative model scale `exp(−w^.99)`, testing `o(w)` further primes. Here `w=log log p`. Neither estimate in its full required range is proved.

Label: CONDITIONAL on (A),(B) in §1 and SMOOTH §§1–4's other inputs, including the z131 adaptations [INTERSECT](../z131/INTERSECT.md) (9) and [SIDESTEP](../z131/SIDESTEP.md) (4) of Hughes arXiv:2612.15815v1 proof internals and Dirichlet GRH (external Lean verification reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; both unrefereed). The reductions also use elementary independent moments, CRT, Stirling, Mertens, Brun–Titchmarsh, Hölder, Sperner's theorem and SMOOTH §3's matrix count. SMOOTH is a sibling note: use `git show cc2067698:notes/z132/SMOOTH.md` if not integrated. All z131 references at `471e59584`.

Result (§2): In the single-label test the empirical base has the expected upper order (even a relative asymptotic with GRH), uniformly over the prime progression. Label: PROVED relative to the elementary inputs just listed and Brun–Titchmarsh for the upper bound; GRH for the asymptotic. The grid estimate in §2 uses no hypothesis on the translating root. Some ranges of (B) also follow elementarily.

Scope: At each sufficiently large hard prime, any **fixed** number of strict whole-debt decreases among unrestricted minima at selected levels, with exactly the conclusion and limits of SMOOTH (1), **conditionally** as above. Not from arbitrary states, no minimum over levels, debt one, ES, effective onset or priority claim.

Review: none.

Triage: NULL (weaker conditional analytic inputs).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No split launch prime in class 3 mod 4 at an odd unit square. The signed forward comparison needs ramification at p. The inverse upper bound alone need not fail there.|
|F2 numerator eight|The label `4bs−1` and square coefficient 4 are used literally. No even-factor assertion or prediction at 131,241.|
|F3 composites|Prime p used for the twists and exact gcds. No prediction at 4545.|
|F4 restricted|Not even an integral triple, much less ★, López or II₁ at 409,2521,3361.|

The prime stays fixed, including near squares. These power counts of unpaid minima are not estimates for payment in a final tied divisor class.

## 1. Two replacement targets

Use SMOOTH §§1–4 verbatim for notation, in particular `L=log p, X=p^.05`, step `i≥2`, previous and next banks `D,E`, keys `f,g`, multiplier dyad `(S/2,S]`, label `Pq=4bs−1`, `D|b`, `E|c`, `Pq|F_g(c)=c²+4pg`. Here P has j primes in each of N medium blocks (`J=Nj`) and one prime in each of the omitted bands. We restrict s further to `ω(s)≤w^.7` (distinct primes). The forward conclusion (7)–(8) of SMOOTH survives: delete the other s from all its sums. The absolute pairwise variance bounds still apply, and `∑ I_s≫S/log S` is unchanged in order since by `∑_{s≤S}2^{ω(s)}≤∑_{s≤S}τ(s)≪S log S` the number deleted is `o(S/log S)`. All mean and spacing bounds there are uniform per retained s. No extra scarcity assumption on actual arrivals is used.

For one or `n=⌈w^.1⌉` distinct tags `(P_a,s_a)`, take a common dyad `Q<q≤2Q` for a possible prime q (`Q≍_r XS/P_a`, P ratios bounded, r the fixed length; use ordinary consecutive powers of two). Put

    R = lcm_a P_a,      k₀=4D lcm_a s_a.

Require compatible `P_a q≡−1 mod 4Ds_a` for all a; thus the P's agree mod D. Impose also at most `100nw` distinct extra medium primes (at most `100w` in the one-tag case) on q, one unit class at each, chosen to hit at least one of

    (P_a q+1)²+64pf s_a² ≡ 0.                                         (1)

Write `q≡v mod K` for the resulting unit class, including the conditions at `k₀`. For one tag `(P,s)` we have `(K,P)=1`: at a medium prime of P the constant in (1) is nonzero by the omissions in SMOOTH §2. Define at a squarefree product W on the medium and band primes

    Λ(W)=∏_{l|W} ρ_g(l)/l,       ρ_g(l)=#{c mod l : l|F_g(c)},
    H(W)=∑_{Q<q≤2Q prime, q≡v mod K} #{0<c≤2X : E|c, qW|F_g(c)},
    M(W)=X Λ(W)/(E L φ(K)).

Zero densities cause no issue. All K and EW below are below SMOOTH's Z by the bounds on medium primes and `O(nw)` total factors; all q are in its (Q) range by its (5). Use the same Q,K,v on both sides of any comparison. The following **suffice**:

* **(A) One tag.** For any nonempty squarefree product U of `≤2w^.99` medium primes off P,

      |H(PU) − Λ(U) H(P)| ≤ exp(−w^.99) M(PU).

* **(B) n distinct tags.** If `K>exp(.5 w^1.05)` and `RQ/X>exp(.5 w^1.05)`,

      H(R) ≤ exp(w^1.05) M(R).

Both targets follow from (Q) by summing over the `WΛ(W)` compatible c-classes modulo EW; the main term before any q-asymptotic is proportional to Λ(W). For (B) the upper bound on this main term follows already by Brun–Titchmarsh. In (A), **no** q-asymptotic is required to cancel the main terms. These are restrictions on raw observations, before marking any earlier arrival. In particular (B) does not test a single additional c-prime. Counting a higher moment, with a penalty for the number of medium factors already visible in the union R, is what permits this omission.

## 2. What can be proved at the actual roots?

**Easy ranges of (B).** With `K≤exp(.5 w^1.05)` count c first. Each c supports `O(1)` primes `q=p^{.05+o(1)}` dividing `F_g(c)≪pL`, and `ER=p^{o(1)}`. Thus `H(R)≪X Λ(R)/E`. With `RQ/X≤exp(.5 w^1.05)`, count q first by Brun–Titchmarsh, then c by CRT with the endpoint error:

    H(R) ≪ M(R) (1+ERQ/X).

Both give the bound in (B), since `E=L^{o(1)}`. No use of (A).

**Single-tag base.** Uniformly in §1, `H(P)≪M(P)`, with no GRH for this upper bound. With GRH one has more, allowing also an auxiliary squarefree product U of primes off `2pEgPK`, `1≤U≤exp(σ_i/4)` (including U=1):

    H(PU) = 2X Λ(PU)/E · ∑_{Q<q≤2Q prime, q≡v mod K} ρ_g(q)/q
              + O(exp(−c₀ σ_i) M(PU)),                               (2)

with an absolute `c₀>0`. Here H, Λ and M have their same definitions at the auxiliary primes. This is a relative estimate for positive density by the GRH prime-character estimate as in SMOOTH §5 (the split twist stays ramified at p). In the upper bound `H(P)≪M(P)` one can likewise include U as above with M(PU) instead. For U=1 the elementary per-orientation boundary error summed absolutely would lose order S times E. **This is not (A):** the first extra medium prime is already above `exp(σ_i/4)`, and its desired error is smaller.

We give the near-critical uniform arc argument. Assume `Λ(PU)>0`. For each fixed q, root mod q, orientation on the bands and choice of root mod U, the normalized roots of `F_g(Ez)=0 mod qPU` as `z/(qPU)` are a translate of the `2^J` subset sums of shifts

    [2z_l (E q U (P/l))^{-1}]_l / l,

where `l|P` runs over the medium primes and `z_l²≡−4pg mod l`. This is just CRT. For uniform unit q-digits at these l the shifts are independent uniform punctured grids. The arc length under consideration is `a=2X/(E q P U)`, with `2^J a≍_r exp(σ_i)/U` by SMOOTH (3); in particular `a<1` eventually. Its position can be arbitrary, even a function of all shifts.

**Grid lemma.** Put `C=exp(500)` and `c₀=1/C`. Except on a proportion `O(L^−20)` of those digits the arc count is `(1+O(exp(−c₀σ_i)))2^J a`, simultaneously in position and the stated range of lengths. Couple the shifts to independent Haar shifts with errors `≤2/l` each by rounding. Thus each subset sum moves by `O(w L^{−10⁹})`. It suffices to test arcs with endpoints on a mesh of width `≤L^−3` and `O(L³)` points, enlarging and shrinking by rounding outwards and inwards after the perturbation. These lengths have `2^J a≥exp(.7 σ_i)` and the mesh and perturbation errors are negligible relative to `a exp(−c₀σ_i)`. We use the notation a also for a tested length.

For the continuous shifts omit the empty subset at cost one. Expand the centered moment of even order `m=2⌈Cw/σ_i⌉` for this arc, indexing the factors by m nonzero binary rows of length J. If a row is outside the real span of all others, its circle value is independent Haar even given the others, so this term vanishes. Indeed one can translate along a real null vector of the other rows in the torus. Likewise rank k implies k independent uniform values. For a surviving matrix of rank k the absolute mixed moment is at most `2^m a^k`: expand the centering and note that dropping t rows costs at most t in rank and inserts `a^t`.

There are `≤(1+2^m)^m` column spaces, by choosing a basis of binary columns. Each k-space contains at most `2^k` binary vectors by injective coordinate projection. Put `d=m−k≥1`. After division by `(2^J a)^m` the contribution at this d is at most

    exp(O(m²)) (2^J a)^(−d).

For `d≥1000w/σ_i` this is `≤exp(−700w+o(w))`, since `m²=o(w)`. For the other d choose k independent coordinate rows and express the other d as linear forms on those k coordinates. Each of the k occurs with nonzero coefficient at least once, since otherwise the corresponding row would have been outside the span of the others. Some dependent row therefore involves `t≥k/d>C/1000` coordinates. For independent fair binary coordinates the probability its value lies in `{0,1}` is `≤2 binom(t,⌊t/2⌋)/2^t≤4/√t<exp(−200)`: flip negative coefficients, then each one-value family is an antichain, and use Sperner and Stirling. Thus the bound gains a factor `exp(−200J)` in this case. Since `J∼w` and `m c₀σ_i≤3w` eventually, Markov at relative error `exp(−c₀σ_i)` and the `O(L⁶)` arc union prove the grid lemma.

The exceptional proportion transfers to prime q in the desired class by applying Brun–Titchmarsh per unit class also modulo the medium part of P (`(P,K)=1`, `KP=p^{o(1)}`). This costs `O(L^−20 Q/(φ(K)L))` primes. Count all orientations at these exceptions, costing relatively `O(L^−20 /a)` against M(PU); the reciprocal arc length is `L^{log 2+o(1)}`. Else sum the estimate of the grid lemma, giving precisely the leading expression of (2) with its stated error, since the total orientation count is `ρ_g(q) PU Λ(PU)` and `a=2X/(E q P U)`. Brun–Titchmarsh bounds this expression by `O(M(PU))` without GRH, which itself is used only to compare the sum of `ρ_g(q)/q` with the prime integral divided by `φ(K)`.

