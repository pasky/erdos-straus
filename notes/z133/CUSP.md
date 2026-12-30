# CUSP — position at the small direct level

## §0

Result: At every sufficiently large hard prime, for any fixed `A>0` and arbitrarily small fixed exponent slack, a whole-debt drop from an unrestricted minimum reaches a level `k≍p^.05` whose minimum over **all lifts with `x/G≤p^δ`** is `k (log p)^(−A+O(slack))` (§§5–7). Separately, on a denser family using [z131 DILATE §2](../z131/DILATE.md), we can transfer local profile deletions to actual linked triples (§§1–4), not arbitrary exceptional sets.

Label: PROVED internally relative to Gauss reduction, Weil–Estermann, Erdős–Turán, Dirichlet GRH (external Lean check reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed; transfer not formalized), its classical character bounds, Mertens, CRT and [CHARGE](../z129/CHARGE.md) §3, [FLIP](../z131/FLIP.md) §§2–4 and [COVER](../z131/COVER.md) §1 with their applicable inputs (including iterated van der Corput). Additionally §§5–7 use the dimension-three lower and upper fundamental lemma, PNT, Hensel and reciprocity. No GLN spectral claim used. Scale comparisons are Assessment.

Scope: One strict move to an **exhibited** (§§1–4), or **coefficient-restricted minimizing** (§§5–7), lift at a new level at every sufficiently large hard prime p. A count of (level, gcd, debt) triples, not of distinct debts at the same scale. The progression is the new level's `k≡−p mod 4g`, **not** [SMOOTH](../z132/SMOOTH.md) (Q) or [QUADRATIC](../z132/QUADRATIC.md) (A)/(B). No payment, ES conclusion, effective onset or priority claim.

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

## 5. A log-scale minimum, allowing **all** large coefficients

The next application uses the actual position estimate to control competitors, not just the multiplicity or a profile. Its family differs from §1's and from the long representatives in [STABLE](STABLE.md). Use the same `p,L,w,X` and direct conventions but not (1)–(2). The marker idea comes from [SEAM](../z132/SEAM.md) §§2–4. Here we retain **both** the markers and the complementary roughness in the position count. A loss of even one fixed log power there would spoil arbitrary precision in the exponent.

**Theorem.** There are absolute `ρ,δ>0` such that, for every fixed `A>0, 0<ε<A` and sufficiently large hard prime p, there are `X^{1−o(1)}` distinct direct levels `X<k≤2X` with these properties:

* For some `X p^ρ<b≤X p^{2ρ}`, b is the unique unrestricted minimum debt at `k₀=(p+4b²)/t` for a prime `t∈(L⁸,L¹⁶]`, with Type II credit 1. We have `k=4b⌈p/(4b)⌉−p`, `x=b V`.
* At k minimize over **both types, all credits and all lifts**, subject only to `x/G≤p^δ`. The minimum h satisfies

      X L^(−A−ε) < h ≤ X L^(−A+ε).                                    (8)

  Every lift in this range of coefficients is Type II and covers b in its credit; in particular this is a strict whole-debt transfer **at every such minimizer**. The upper endpoint can even be attained as an upper bound by a full-credit lift. Thus (8) holds separately for that further restricted minimum too.

* The lower bound remains true for **every** direct Type I lift with `G≤p^δ` and `(u,x/G)=1`, after replacing the lower endpoint in (8) by half that endpoint. Indeed such a lift of debt z gives the full-credit II test `k|1+G (2z)²`. No claim for unrestricted debts in I or II.

In particular the price of moving to this small discriminant is a real coefficient restriction: the theorem does **not** minimize even over all full-credit lifts with arbitrary gcd. The second level is far below the initial level. The quantity compared with h in (8) is the new level size, not b. The free exponent A is fixed before p; it cannot be chosen to make the right side bounded.

**Arithmetic.** Write `x=G d e, u=d z, (z,e)=1`. Multiplying by e as in DILATE §1 shows that the direct lift condition is exactly

    II: k|e+d z²,          I: k|e+p d z².                               (9)

All divisors of x are units at k. We construct fixed odd squarefree products Q and B and use

    Q|k,       x=B b v,       V=Bv,        b,v,k/Q rough through p^δ.   (10)

Rough means no prime divisor at most the cutoff. Thus every `de=x/G≤p^δ` divides B if `B≤p^δ`, as will hold, and `Gd=x/e` covers b. On the other hand **all** `de|B` are allowed for the comparison; dropping `(z,e)=1` only increases the count of rivals.

Put `C=100+10A`, `J=2C`. Choose `m=⌊A w/log 2⌋` primes q in `(L^C,2L^C]`, `q≡3 mod 4, (p/q)=1`, and one further prime `q_*` there, `q_*≡1 mod 4, (p/q_*)=−1`. Let Q be their product. Choose distinct primes for B in `(L^J,2L^J]` as follows:

* one prime `r₀` negative in Legendre sign at every q and positive at `q_*`;
* `n=⌈√w⌉` reserve primes r positive at every prime of Q and with `(p/r)=−1`.

These choices exist by the GRH log-weighted prime bound and PNT. For B expand the projectors, with log main term `≫L^J/2^{m+2}` versus error `O(L^{J/2+2})` since the conductor divides `4pQ` and every nonempty twist is nonprincipal by the separate ramified primes. Here `log(BQ)=O_A(w²)`. At `q_*` every `de|B` is a square, excluding I in (9). At Q the candidate `d=g,e=1` passes the II sign test for every g consisting of `r₀` times a product of the reserve primes. For `k/Q` we arrange full reserve rank below.

## 6. Supplying the marked level

Take `ρ=10^−12`. Take δ sufficiently small in terms of ρ that the dimension-three lower fundamental lemma at level `p^ρ` and cutoff `p^δ` gives at least half the sieve main term. All constants in this section may also depend on these absolute choices.

**Reciprocal count.** Use disjoint dyads `D<b≤2D` wholly in `(X p^ρ,X p^{2ρ}]`; there are `≍L` such dyads in a doubling sequence. For each `a,j≤p^{3ρ}` and one pair of classes of b modulo a and v modulo j, the count

    X<k=4B b v−p≤2X

in the dyad is

    X log 2/(4B a j) + O((D/a)p^(−100ρ) + X/(B D)).                   (11)

Indeed difference the two floors for v. The harmonic sum over b gives the displayed main term and second error term. In either endpoint fractional part the phase before a constant translation is `(p+iX)/(4B j b)` for `i=1,2`. For frequencies `1≤u≤p^{200ρ}`, the size `F=u(p+iX)/(4B j D)` has `18.99<log F/log N<19.01` for `N=D/a`. As in FLIP §2.1 the twentieth derivative in the progression index has constant sign and magnitude comparable to `F N^−20`. After 18 positive-shift differences through `N^.01`, the second derivative has size comparable to this times the product of the shifts, between `N^−1.02` and `N^−.80` for large p. The second-derivative test and 18 iterations of the normalized van der Corput inequality save at least `N^{.01/2^{18}}` up to constants, greater than `p^{1000ρ}`. Erdős–Turán then gives discrepancy `O(p^{−100ρ})`, as needed. In particular v is unique if present, and `Bv=⌈p/(4b)⌉` since `2X<4b`.

**Launch and sieve.** Take primes t as in (2) split for `−p`, with reciprocal sum `≍1` as in §3. For each choose one root class for b and impose `t∤v k`. These conditions are disjoint in prime support from B and Q. In addition require `Q|k`, with exponent one at each prime of Q, and the roughness in (10). For each t the count in this dyad is

    ≫ X/(B Q t L³).                                                  (12)

Indeed, modulo Q take b a unit and solve for v, costing `φ(Q)/Q²≍1/Q`. The restriction at t costs `≍1/t`, since at most two v-classes are forbidden. For each other prime `l≤p^δ`, the excluded density for `l|b v (k/Q)` under the Q conditions is

    3/l−2/l²  for l∤2BQ,    2/l−1/l² for l|2B,    1/l for l|Q.

The last entry imposes exponent one by excluding the unique bad second digit of v for each lift of the b digit. CRT multiplies the local densities. For a squarefree sieve divisor `s≤p^ρ` all tests are on two variables modulo `t Q² s≤p^{ρ+o(1)}`; even using all such pairs of classes and summing over s, (11)'s errors total at most

    p^{3ρ+o(1)}(D p^(−100ρ)+X/(BD)),

negligible against (12). The excluded densities are less than one including at 2 and 3. Mertens and the dimension-three lower sieve give (12). With two distinct t the same count is `≪X/(B Q t t′ L³)` by the upper sieve with both local conditions and the same error argument; the local product is `≍L^−3` since the changing primes dividing `t t′ B Q` have bounded total reciprocal mass. Cauchy, using also the one-t upper bound, gives `≫X/(B Q L³)` distinct b per dyad with at least one t. For these b the roughness supplies `(b,(t+1)/4)=1`. Thus the launch level is direct and the same CHARGE §3 lock as in §1 applies, since `b⁸≤p^{.4+16ρ}` and `x₀/k₀=L^{O(1)}`.

Summing the dyads recovers a factor L. At any one k, b divides `x/B=b v`, with at most `2^{1/δ}` choices by roughness. Hence we have at least

    ≫ X/(B Q L²)                                                      (13)

**distinct k**. Keeping the same dyad for b and k in this construction would not recover the extra L.

**Rank.** Write `N=k/Q`. Full rank of the reserve columns `(r/l)` at the distinct prime divisors l of N fails at `o(X/(B Q L²))` of these levels. Indeed by reciprocity `(r/k)=(p/r)=−1` for the reserves, and `(r/Q)=1`; thus a nonempty squarefree divisor H annihilating all the columns cannot be N. Put `f=min(H,N/H)`. Then `p^δ<f≤√(2X/Q)`, and `(r/f)` is either +1 for all n reserves, or −1 for all of them. No coprimality of H and its complement is needed.

On one dyad `U<f≤2U`, enlarge the range for `z=N/f` to `1≤z≤2X/(QU)`. We require `Q f z≡−p mod 4B`; of the pairs of classes modulo `4B`, at most `O(B 2^−n)` are possible by reciprocity on f at the reserve primes, with z then determined. Both interval lengths exceed `p^{δ/2}`. Besides these classes, f,z and `(p+Qfz)/(4B)` must be rough. Impose this only up to `Z=exp(L/w²)`, skipping primes of `2B Q`. At each other prime the excluded density is `3/l−2/l²`. Upper Bonferroni through an even order just above `100w` costs at most `O(w⁶/L³)` of the class-pair volume: the first omission in the independent model is at most `(4w)^j/j!` at that order j, and Mertens gives the displayed product bound. All moduli, terms and residue-pair counts are `p^{o(1)}` against the two power lengths, so rounding adds a power-small relative error. Thus even after `O(L)` dyads the count is

    ≪ X w⁶ 2^−n/(B Q L²) = o(X/(B Q L²)).

This explains why we can keep the number of reserve letters **sublinear** in w. Dropping roughness in this deletion could require enough extra letters to affect the later position count.

**Attaining the upper endpoint of (8).** For surviving k choose g as above by full rank on N to make `−g` a square at all prime divisors of k, then lift. At fixed g and fixed choices of orientations away from the m primes q, the CRT switches on those m primes have the form in §3 with `z_q` a root of `1+g z_q²≡0 mod q`. On the digits of b,v modulo `Q²`, conditional just on the exact first powers in k, these shifts are independent uniform nonzero grids: `k/q mod q` is an invertible affine function of v's second digit given b. Apply COVER §1 with `m=⌊(A/log 2)w⌋` and arc exponent `A−ε/2`. Its grid-size hypothesis holds since `C>2A+(A−ε/2)+2`. The failure probability is `O(L^−10)` uniformly in the translate. Charge the failure by (11) in the pairs of classes modulo `Q²`, imposing the exact first powers but no roughness or t. This costs `O(X L^−10/(BQ))` per dyad per g plus power-small errors. There are `2^n=L^{o(1)}` g choices and `O(L)` dyads, negligible against (13). Thus one can take a positive z below `X L^{−A+ε}` since its normalized interval length is at least `L^{−A+ε}/2`. This is a DILATE lift: `G=x/g, u=g z`, full credit, debt z. Here and below the upper bound is attained in the sense `z≤X L^{−A+ε}`, not equality with a real endpoint.

## 7. Suppressing all smaller rivals in the coefficient range

Fix `de|B`. In (9) II use the Gram matrix

    [ k    d z ]
    [ d z  d H ],       k H=e+d z²,

of determinant `D₀=d e`. The proof of (4) applies unchanged to the z interval with no z-class condition, substituting `B′=d z` for the off-diagonal entry and imposing `B′≡0 mod d`. Indeed `k` is a unit at `D₀`, so this condition forces divisibility of the last entry by d and `z mod k` runs through exactly the roots of (9) II. Their number is `ρ_{D₀}(k)` by multiplication by `e⁻¹` modulo k. The length in the off-diagonal is multiplied by d, the period by the same d. For any one k-class modulo `p^{o(1)}` contained in `k≡−p mod 4B`, the count with `0<z≤Z₀=X L^(−A−ε)` is therefore

    Z₀ ∑_k ρ_{D₀}(k)/k + O(X^.995).                                   (14)

We must keep the `L^−2` in (13) on this upper bound. Sieve k in (14) with `k=Q N`, imposing roughness of N and `U=(p+Q N)/(4B)` only through `Z=exp(L/w²)`, skipping primes of `2B Q`. The desired count is bounded by the corresponding nonnegative even Bonferroni majorant of order just above `100w`, transferable by (14) at total error `X^{.995+o(1)}`. Indeed a term specifying divisibility by each chosen prime in N or U is one class modulo a divisor of `4B Q` times the product of the chosen primes, all `p^{o(1)}`. It remains to estimate the main term **after recombining** the majorant. We may now bound `1/k≤1/X` and

    ρ_{D₀}(Q N) ≤ 2^{m+1} ρ_{D₀}(N) ≤ 2^{m+1} τ_χ(N),
    χ=(−4D₀/·),     τ_χ(N)=∑_{l|N} χ(l).

These are nonnegative on the odd N here. The hyperbola calculation for this weight is as follows. Put `T=4B`; N is in the unit class `a=−p/Q mod T`. At a sieve prime r the exclusion `r|N U` is `N≡0 or −p/Q mod r`, the second being one unit. For a squarefree product s of tested primes, the weighted sum on `X/Q<N≤2X/Q` with all these exclusions met (at least one of the two residues per prime) is

    (X/(Q T)) (1+χ(a)) L(1,χ) ∏_{r|s} β(r) + O(X^{.5+o(1)}),
    β(r)=1−(1−2/r)(1−χ(r)/r).                                        (15)

To see this, first require the complementary condition at each prime of any subproduct u of s. This gives `∏_{r|u}(r−2)` unit classes modulo Tu. For each unit class the hyperbola proof of (5), now subtracting the overlap exactly, gives the displayed main coefficient with T replaced by Tu and the L-value multiplied by `∏_{r|u}(1−χ(r)/r)`. In detail at an endpoint W, the two halves through `√W` give the harmonic sum of the induced character times `W(1+χ(a))/(Tu)`, with total progression rounding `O(√W)`. Replacing the sum by the L-value costs `O(√W)` by periodicity modulo Tu. The overlap contributes `O(√W)` since counting the other factor gives a constant term times a partial sum of the nonprincipal induced character of length `√W` (bounded by Tu), plus `O(√W)` rounding. Inclusion-exclusion over u gives (15).

Here `0≤β(r)≤3/r`. The product `∏_{r≤Z, r∤2BQ}(1−β(r))` is `≤L^{−2+o(1)}`: Mertens treats `1−2/r`; for `1−χ(r)/r` use the GRH prime bound and partial summation above `L²⁰`, and the trivial `O(log w)` harmonic cost below. Removing the primes dividing `B Q` costs `o(1)` in log. The L-value in (15) is `L^{o(1)}` as in (5), since χ is nonprincipal and has conductor `≤4B`. The Bonferroni truncation error for the model product is negligible by the same factorial bound as in §6, and the summed errors in (15) are `X^{.5+o(1)}`. Thus the number of rivals for this d,e is at most

    O((Z₀/X) 2^{m+1} X L^{−2+o(1)}/(B Q)) + O(X^{.995+o(1)}).

Since `2^m≤L^A` and `3^{ω(B)}=L^{o(1)}`, the sum over all `de|B` is `o(X/(B Q L²))`. Delete the corresponding levels from (13). This proves (8) and the theorem. ∎
