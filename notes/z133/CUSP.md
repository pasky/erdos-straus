# CUSP — position at the small direct level

## §0

Result: For the **full-credit, small-gcd Type II** switch of [z131 DILATE §2](../z131/DILATE.md), the actual progression in the level admits a power-saving position count at fixed p. A locked-start family can pay the multiplicity to use this count, losing arbitrarily small log powers. This controls local profile deletions, not arbitrary exceptional sets.

Label: PROVED internally relative to Gauss reduction, Weil–Estermann, Erdős–Turán, Dirichlet GRH (external Lean check reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed; transfer not formalized), its classical character bounds, Mertens, CRT and [CHARGE](../z129/CHARGE.md) §3, [FLIP](../z131/FLIP.md) §§2–4 and [COVER](../z131/COVER.md) §1 with their applicable inputs (including iterated van der Corput). No GLN spectral claim used. Scale comparisons are Assessment.

Scope: One strict move to an **exhibited**, not necessarily minimizing, lift at a new level at every sufficiently large hard prime p. A count of (level, gcd, debt) triples, not of distinct debts at the same scale. The progression is the new level's `k≡−p mod 4g`, **not** [SMOOTH](../z132/SMOOTH.md) (Q) or [QUADRATIC](../z132/QUADRATIC.md) (A)/(B). No payment, ES conclusion, effective onset or priority claim.

Review: none.

Triage: NULL (position estimate for a partial transfer).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No split launch t of class 3 mod 4 at an odd unit square. Also `(g/k)=(p/g)=1` when p is a unit square, excluding (1).|
|F2 numerator eight|The square coefficient 4 and `4x=p+k` are used; no extra even factor or prediction at 131,241.|
|F3 composites|Primality in gcd and sign arguments. No prediction at 4545.|
|F4 restricted|Not an integral solution, let alone ★, López or II₁ at 409,2521,3361.|

All sampling, also near squares, fixes p. The large population does not count integral completions. The moving class is retained but its modulus is subpower and the remaining debt is power-sized.

## 1. Interface and switch

Fix a prime p in the six Mordell classes. At `0<k<p, k≡3 mod 4`, set `x=(p+k)/4`. Take positive integers `G|x, u`, with `k|T+4Gu²` for `T=1` (I) or `T=p` (II), and put `d=(u,x/G)`; credit is `Gd`, debt `u/d`. Write

    L=log p,   w=log L,   X=p^.05,   Y=X L^(−γ),   0<γ<log 2 fixed,
    𝓜=[L²⁰,exp(L/exp(w^.98))] on primes,
    𝒢={squarefree g supported on 𝓜, ω(g)≤100w}.

Use the following ambient family, counting each triple just once:

    X<k≤2X,  g∈𝒢,  Y<c≤2Y,   k≡−p mod 4g,    k|1+g c².            (1)

**Before any averaging**, take a positive b with `b|x`. Set `G=x/g`, `u=g c`. Then `p+4Gu²≡p(1+g c²) mod k`. The gcd is exactly g. This is the DILATE row with `α=1`: Type II, credit x covering b, debt **exactly c**. The enormous coefficient is essential here. We keep no old denominator and require no nested credits beyond the numerically trivial initial credit 1.

Call a triple *linked* if there are `X<b<2X` and a prime `t∈(L⁸,L¹⁶]`, `t≡3 mod 8`, with

    k=4b⌈p/(4b)⌉−p,   t|p+4b²,    (b,(t+1)/4)=1.                    (2)

Then b itself is the unique unrestricted minimum at `k₀=(p+4b²)/t`, attained in II by `G=1,u=b`, credit 1. Indeed `t x₀=p(t+1)/4+b²` gives the gcd and [CHARGE §3](../z129/CHARGE.md) (2) applies with `R=b², W=b, x₀/k₀=L^{O(1)}`, both left sides `≤p^{.4+o(1)}`. Both levels are direct; `c<b` eventually. All triples in this note are **unpaid lifts**, meaning debt >1, not assertions about solubility of the denominator by other lifts.

**Theorem.** For all sufficiently large such p,

    Y L^{1−o(1)}  ≤  #linked  ≤  #(1)  ≤  Y L^{1+o(1)}.              (3)

The `o(1)` in a lower bound means any fixed positive loss in the exponent, with threshold depending on it. For fixed g the position test in §2 allows simultaneous progressions in k and c of subpower modulus. In particular one may delete a local event of cost `L^{−δ}` for any fixed `δ>0`, in the precise senses below, and retain the lower bound. No claim that every sparse **arbitrary** c-set can be deleted. At each c there are only `p^{o(1)}` possible pairs k,g by (1) and the elementary divisor bound, so one gets `X^{1−o(1)}` distinct c but this last argument alone does not save log powers.

## 2. A position count at discriminant −4g

Fix odd squarefree `g=X^{o(1)}`. Take any interval of k in `(X,2X]`, any k-class modulo `K=X^{o(1)}`, imposing also `(k,gM)=1`, and any `a mod M`, `M=X^{o(1)}`. Write `ρ_g(k)=#{c mod k:1+gc²≡0 mod k}`. In this section ρ is not SMOOTH's large-discriminant root count. For any interval I of length `|I|` inside `[0,2X]`, uniformly over these choices,

    ∑_k #{c∈I : c≡a mod M, k|1+g c²}
       = |I|/M · ∑_k ρ_g(k)/k + O(X^.995).                            (4)

There is no primality requirement or sieve for k. In fact (4) has the following extension when **only** `(k,g)=1` is imposed. Put `m=(k,M)`. Replace `ρ_g(k)` on the right by `m · #{c mod k: k|1+g c², c≡a mod m}`. This factor is important for shared digits.

**Proof.** Each term on the left corresponds to a positive integral Gram matrix

    [ k    gc ]
    [ gc   g h],       k h=1+g c².

Take one reduced matrix F per proper class of integral positive symmetric matrices of determinant g. There are `g^{O(1)}` choices with entries `O(g)` by ordinary binary reduction. The off-diagonal entry represents **half** the middle coefficient. Write the matrix as `(W,Z)ᵀ F (W,Z)` for integral columns with `det(W,Z)=1`, dividing by the finite proper automorphism count of F. Conversely if `k=Wᵀ F W` is a unit at g, prescribing `B=Wᵀ F Z≡ga mod D`, `D=gM`, ensures the lower right entry is divisible by g, and `c=B/g` has exactly the required class. For each primitive W, Z varies by `Z→Z+jW`, so B varies by `B→B+jk`. In a fundamental period `B mod k` the classes with their automorphism weights count each root `c mod k` exactly once: multiplication by g permutes residues modulo k and any representative `B=gc` gives the indicated matrix. Thus there are m classes of Z modulo D for a W with compatible c-digit modulo m and none otherwise. For each allowed class the continuous interval count is `g|I|/(Dk)`, giving the main term including the stated extension. We verify the error rather than summing endpoint errors.

Write `W=(r,s), Z=(u,v)`. We have `|r|,|s|≤X^{1/2+o(1)}` by the eigenvalue bounds on F. Use `r>0` and double by simultaneous sign, dropping `|r|<X^.48` at cost `O(X^{.98+o(1)})` in both counts (per W the cost is `X^{o(1)}`). Put `n=lcm(K,D)` and factor `r=r₀ r₁` with `r₀` supported on primes of n and `(r₁,n)=1`. Drop `r₀>X^.02` at cost `O(X^{.99+o(1)})`: indeed

    ∑_{j>X^.02, rad j|n} 1/j ≤ X^−.01 ∏_{l|n prime}(1−l^−.5)⁻¹
                                 ≤ X^{−.01+o(1)}.

For fixed retained r take a class of s modulo `n r₀`. Retain only classes primitive together with r at primes of n; all restrictions modulo n on W are fixed. Fix a class `(u₀,v₀)` modulo D satisfying `r v₀−s u₀≡1 mod D` and the B prescription. For `(s,r₁)=1` there is exactly one u modulo `Dr` giving this Z-class: solve

    u≡u₀ mod D,     su≡rv₀−1 mod Dr,

using `v=(1+su)/r`. In the first congruence write `u=u₀+D j`; the second determines j modulo r since `(s,r)=1`. Modulo `D r₀` the answer u is fixed by the s-class. Modulo `r₁` it is `−s⁻¹`.

On these s, the circle coordinate `u/(Dr)` is equidistributed with a power error. More precisely per r, s-class and Z-class and any subinterval of s, the exponential sum at `1≤j≤X^.04` is

    ≪ X^{o(1)} (1+X^.5/(n r₀ r₁)) r₁^.5 (j,r₁)^.5
    ≤ X^{.29+o(1)}.

Indeed CRT gives a fixed phase times `e(−j (D r₀)⁻¹ s⁻¹/r₁)` (inverses modulo `r₁`); complete the invertible-step progression in s, using the ordinary Weil–Estermann Kloosterman bound and the log cost of interval completion. Erdős–Turán therefore gives absolute error `O(X^{.29+o(1)}+X^−.04 · #s)` for intervals on the circle. Signed s and endpoint choices cause no change. Here `#s` counts just the eligible s in that subinterval.

The coordinate actually needed is

    B/(Dk)=u/(Dr)+(F W)₂/(Dkr).

The last term is `O(X^{−.98+o(1)})`. Split k into `O(X^.02)` intervals of relative width `≤X^−.02`, costing at most two s-intervals each. Replace the endpoints `gI/(Dk)` on each by fixed endpoints with error `O(X^−.02)` and sandwich the count, including the last term above. The integer translates correspond exactly to all lifts `Z+jDW`. The interval can wrap; complete turns give their exact length, leaving only endpoint arcs. The aggregate length error and the `#s` part of the discrepancy contribute `O(X^{.98+o(1)})`. The other errors sum to at most `X^{.5+.02+.02+.29+o(1)}` over r, classes (`r₀≤X^.02`), k intervals and forms. This proves (4). ∎

**Main-term cost for (1).** Uniformly in g from `𝒢`, and positive `d=X^{o(1)}` coprime to `4g`,

    ∑_{X<k≤2X, k≡−p mod 4g, d|k} ρ_g(k) ≪ X L^{o(1)} 2^{ω(d)}/(gd).   (5)

Indeed `ρ_g(dj)≤2^{ω(d)} ρ_g(j)` for odd j prime to g by lifting. Write `χ=(−4g/·)` (Kronecker character modulo `4g`); on odd j coprime to g we have `ρ_g(j)≤∑_{l|j}χ(l)` by Euler factors. Count j in the resulting unit class modulo `4g` by the Dirichlet hyperbola: each half has a harmonic sum of χ through `√Z` and error `O(√Z)` for an endpoint `Z≍X/d`. For the half with the smaller cofactor use `χ(j/l)=χ(j)χ(l)` and χ(j) fixed on the class; the square overlap on the hyperbola can simply be bounded by `O(Z/(4g)+√Z)`. Only units l enter, automatic in the character sum. The harmonic sum is `L^{o(1)}`: periodicity gives the value at 1 up to `O(g/√Z)`; use the classical GRH upper bound `≪log log(3g)` for primitive characters, with imprimitive factors at 2 bounded. This proves (5), using differences at the two endpoints.

Since `∑_{g∈𝒢} 1/g ≤ ∏_{r∈𝓜}(1+1/r)≤L^{1+o(1)}`, (4),(5) give the ambient upper bound (3). There are `p^{o(1)}` possible g, so summing the errors is harmless. For a fixed progression `c≡a mod M` with `M=X^{o(1)}` the same proof, grouping by `m=(k,M)` and using (5) with `d=m`, gives an upper bound

    Y L^{1+o(1)} / M · ∑_{m|M} 2^{ω(m)}.                              (6)

For example the extra factor is `L^{o(1)}` for products of `o(w)` distinct primes. No averaging of a or of the large prime p has been used.

## 3. Paying for the switch with actual locked starts

Fix `ε>0` sufficiently small in terms of γ. The lower bound below loses `O(ε)` in the log exponent; ε can be arbitrarily small. Let `b∈(X,2X)`, `V=⌈p/(4b)⌉` and `k=4bV−p` throughout this section.

**Initial levels.** A proportion `≫w^−2` of b gives (2) with `X<k≤2X`. Indeed take `X<b<1.5X` and `1−{p/(4b)}∈(.25,.27)`; these suffice for the k interval. Use primes t as in (2) split for `−p`. By the GRH log-weighted prime-character estimate as in [MESH §2](../z131/MESH.md), their reciprocal sum is bounded above and below by positive constants (project the class modulo 8 and the independent sign ramified at p). At each t choose one root class for b. Among the integers in the b interval, adding the coprimality in (2) and the fractional-part restriction gives density `≫1/(tw)` since `φ((t+1)/4)/((t+1)/4)≫1/w` by Mertens. This uses precisely the progression discrepancy proof of [FLIP §2.1](../z131/FLIP.md): on one class modulo `t(t+1)/4≤L³²` take frequency on `p/(4b)` itself, i.e. omit its additional division by the modulus. Both the interval length and derivative-size exponents there are unchanged and the power saving absorbs all classes and t. Two distinct t cost `O(1/(tt′))` by retaining just their orientation classes. Cauchy–Schwarz proves the proportion.

**Good b and cost of repetitions.** Use the smaller fixed-width band `M₀=[L²⁰,exp(L^{1−η})]` contained in 𝓜 eventually. Take `η>0` sufficiently small in terms of ε and FLIP, then sufficiently many fixed equal blocks as in FLIP. Outside `O(X L^−δ)` b for some `δ>0`, we have:

* For each block of width h, the counts of distinct prime factors of x and k are respectively `(2+O(ε))hw` and `(1+O(ε))hw` (one can take error `εhw`); no such prime divides x or k twice.
* The binary sign columns of these primes of x span all rows at the **distinct prime factors of k**, including those outside the band.
* `#{b′∈(X,2X): b′|x} ≤ L^{2 log 2−1+O(ε)}`.

Here are details on the use and precision of FLIP. Take its `B=1`. For the first assertion use the arc law for `(b,V)` in §§2.1–2.2, or its profile bound (3) and tail estimate; square costs are `O(∑_{r≥L²⁰}r^−2)` plus power-small errors. For the second, apply (8),(9) there on these typical profiles, with the original fixed slacks of those inequalities. The suffix loss Ψ is zero since `(2−ε)log 2>1` in every block. The exponent E is `≥(1−η)(1−2ε) log 2`, so we have room even after summing the profiles. The exceptional b removed in §§2–3 there cost a fixed log power; no arrival weight is needed here.

For the last assertion the fixed slack `.003` of FLIP (5) is **not** enough for (3). Use instead §3.1 (6) at fixed integer moment order `q>1000/ε` and `h<ε`, with the full binary subsets of the x-hits. The maximum number of those products in a dyad is `≤L^{Δ_x+2ε}` except at mass `O(L^−50)` by Markov on that moment (`200/q<ε/2` and there are `L^{o(1)}` profiles). Here `Δ_x≤2 log 2−1+ε` by the first assertion. For the part U of x outside `M₀`, use the block argument of FLIP §3.2 at fixed moment order `q′>100/ε`. In detail, pack the prime factors with multiplicity up to `p^{σ/8}` greedily into blocks of product `≤p^{σ/3}`; all finished blocks before the last exceed `p^{σ/8}`. The boundedly many larger primes cost a constant. Thus

    τ(U)^{q′} ≪ ∑_{d|U, d≤p^{σ/3}} τ(d)^{C q′},

with `σ=10^−14, C=⌈100/σ⌉`. By the same reciprocal arc estimate the probability for a d supported outside the band is `≤τ(d)/d+O(d²p^{−10^−10})`, counting `d|bV` via divisors of d. The errors sum to a power saving; the Euler product for the main bound is `≤L^{2^{Cq′+1}η+o(1)}` by Mertens. Choose η small enough that the exponent is below one. Markov gives `τ(U)≤L^ε` off mass `O(L^−50)`. Each such divisor only translates the dyad for the inside divisors. This proves the assertions with arbitrarily small slack in the **unweighted** count.

**Mass at one k.** Write `a=ω_{M₀}(x)`. For each remaining k there are exactly `2^{a−ω(k)}` squarefree products g of the indicated factors of x such that `−g` is a unit square at k, by full rank and prime-power lifting. Each has `2^{ω(k)}` root classes c modulo k. Each g belongs to 𝒢.

Choose fixed ρ with `γ<ρ log 2<γ+ε`, and `γ′∈(γ,ρ log 2)`. For small enough η and ε there are at least `m=⌊ρw⌋` primes in `M₀` dividing k exactly once. Outside a further `O(XL^−2)` b we can vary the orientations at just m of these primes to meet every arc of length `L^{−γ′}` in the c/k circle, **whatever** the other orientations. Indeed this is [DILATE §2](../z131/DILATE.md)'s transfer: specify the product J of the m primes and write `g=g₁g₂` with `g₁|b,g₂|V`. Under the uniform `(b,V)` law modulo `gJ²` the cost of the prescribed divisibilities and exact first powers on k is `≤1/(gJ)`. Given them, `k/r mod r` for `r|J` are independent uniform units by the bijection `V↦4bV−p` at `r²` for fixed unit b. The CRT switches are the shifts `[2z_r (k/r)⁻¹]_r/r` for local roots `1+g z_r²≡0 mod r`; if any are absent g is irrelevant. Apply [COVER §1](../z131/COVER.md) on the nonzero grids with `C=19`, allowed since `ρ<1`. It gives failure `O(L^−10)` uniformly in the translate. Sum over g and J using `∏_{r∈M₀}(1+1/r)^3≤L^{3+o(1)}`; the arc law errors are power-small even after all `p^{o(1)}` choices and classes. Only the m orientations are used in each cover. The `.60` in the cited application came from a different arrival supply, not the grid lemma.

Since `Y/k≥L^−γ/2` and `2Y<k`, at each g this leaves `≥2^{ω(k)−m}` different c, by fixing the other orientations arbitrarily. Thus each good k contributes `≥2^{a−m}≥L^{2 log 2−γ−O(ε)}` triples. The initial supply and b-per-k bound give `≥X L^{1−2 log 2−O(ε)−o(1)}` distinct such k. Multiplying proves (3). The repeated states have thereby been charged in the same counting measure used for the upper bound.

## 4. Local profiles on the new debt

Here is a concrete deletion rule. For each g separately, mark at most three classes of c at each `r∈𝓜`, recording the class on a hit. Suppose the primes at which a marked class also satisfies `1+gc²≡0 mod r` number `O(L²)` uniformly in g. Let `E_g` be **any** Boolean event on the record. It may depend on p and g. Write `π_g` for its probability on independent uniform c-digits. Among (1) its count is

    ∑_{g∈𝒢} π_g  Y ∑_{k} ρ_g(k)/k + O(Y L^−10),                      (7)

where the inner k sum is just over the interval and class in (1). In particular if all `π_g≤L^−δ` for a fixed δ>0, the event is negligible **even on the linked triples** by (3). This does not claim an asymptotic there.

**Proof.** First use the following model of mass `Yρ_g(k)/k` per k: sample a uniform root mod k, use its digits at `r|k` and independent uniform digits elsewhere. For any specified list of hits, (4) with its shared-digit extension gives exactly the model main term by CRT, at error `O(X^.995)`. This includes the empty list.

At a given g discard k sharing any of the exceptional primes in the hypothesis with the marks. Their model mass is `≪ Y L^{o(1)}/g · O(L²/L²⁰)` by (5), and the actual count satisfies the same upper bound plus power-small total error by (4) with that k restriction. On the remainder, marks at `r|k` cannot occur. Above we can equally work on **all** k by first suppressing the exceptional cases as follows: replace the marks at an exceptional r by the same marks with the additional condition `r∤k`, in both actual and model counts. Apply (4) with the resulting k conditions by congruence splitting on just the primes of the tested list. Each list of `O(w)` hits costs `X^{o(1)}` classes and all choices of lists up to any fixed multiple of w cost `X^{o(1)}` as well. This modification avoids expanding all the exceptional k exclusions together.

Expand a bounded Boolean event by subset inversion through degrees `<T=⌈1000w⌉`. With H the number of hits, the coefficients at size i have modulus `≤2^i`; truncation is exact below H=T and otherwise the error is at most `(1+3^T) binom(H,T)`, by counting sublists of each T-subset. The model T-subset expectation per k is at most `(4w)^T/T!` by Mertens since the modified model is independent with some marks suppressed. The actual T-subset sum transfers to it by the same list estimate. Even after multiplying by `1+3^T` both errors fit (7), using (3)'s ambient upper bound or (5) for the model. Finally in this model suppression changes the independent probability at any k by `≤3∑_{r|k,r∈𝓜}1/r≪L^−19`. Restoring the exceptional cases proves (7). ∎

For example mark `c≡0` and `c²+4pf≡0` for one `1≤f≤L` chosen per g; exceptions divide `1−4pfg`, nonzero and of log size `O(L)`. In any fixed finite partition in `(log log r)/w` the count of distinct hits for each polynomial separately is within `εw` of its block width times w on all but a negligible share of linked triples, for every fixed ε>0. Indeed the means have this normalization up to `o(w)` by Mertens and the GRH weighted prime bound for the nonprincipal twist ramified at p (partial summation from `L²⁰`); ordinary exponential moments of independent indicators give `L^−δ` tails for some `δ(ε)>0`. The same conclusion holds simultaneously for `L^{o(1)}` such keys by union. This reaches the actual multiplying-prime range beyond a uniform-in-translate spacing test, but with a different switch, not the old label.
