# REGISTER — local data on a hit in the determinant estimate

## §0

Result: The extra sieve of INTERSECT can inspect the **whole band product a**, and on each hit it can inspect **all four variables modulo that prime**; one may also mark divisibility of h.

Label: PROVED relative to Hughes [arXiv:2612.15815v1](https://arxiv.org/abs/2612.15815) §§4–9 **proof internals**, as adapted in [CORREL](CORREL.md) `48288297a`, [WIDE](WIDE.md) `a772426e7` §§2,7 and [INTERSECT](INTERSECT.md) `23d29bcd8` §§1–5 with the local count replaced below; their inputs include Dirichlet GRH (external Lean check reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; both unrefereed). Also CRT, finite probabilities, Schur, Cauchy and quadratic reciprocity. No effective onset. For review: Hughes file path and hash in WIDE §0. Not a consequence of Hughes's theorems as stated.

Scope: An off-diagonal estimate, **not** a third strict drop or ES. In particular the residue of h does not generally supply residues of individual factors of h.

Review: none.

Triage: NULL (partial transfer input).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|The distinguished prime twist must stay nonprincipal at p, not true with a unit square in place of p.|
|F2 numerator eight|The estimate is not 4-specific; the application uses the square coefficient 4 and reciprocity at `4cs−1`, not an even-multiplier claim at 131,241.|
|F3 composites|Prime p used for the conductor. No prediction at 4545.|
|F4 restricted|No integral solution, let alone ★, López or II₁ at 409,2521,3361.|

All sampling, also at near squares, fixes p. These are counts of partial tests, not hits in a final tied divisor class.

## 1. Statement

Use INTERSECT §1 unchanged for `p,L,w,x=MN′,ν`, all moment and band parameters, `𝒜,𝓛` and `α_m,β_k,γ_h`. In particular `0<|ν|≤L`, `M,N′≥x^{1/(2w²)}`, `x∈[p^.049,p^.051]`. The extra primes r are outside the bands in `[L^{10⁹},exp(L/exp(w^.98))]`. Mark **up to four nonzero** classes C mod r of `t=mk`, independently of the summation variables. Thus `C=−ν` is allowed. At r observe either a blank or, on a hit, the class C and

    (m,k,a,h) mod r,                  mk+ν=ah.

For **any** complex 1-bounded function F of a and the entire list of observations,

    ∑_{a∈𝒜,h≥1} γ_h ∑_{mk+ν=ah} α_m β_k F(a; observations) ≪ x L^{−200}.     (1)

There is no further `ξ(a)` factor needed. In particular one may include in F a product of local Jacobi factors `(g/k)` where g is **any subproduct of the observed primes**, selected after seeing the list, provided the class of k modulo 4 is fixed (otherwise split into classes, or use `k mod 4` fixed in the application). The symbol is obtained by reciprocity from k modulo each such prime. The pre-existing twist at p in β remains. There is no extra cost for the number of possible g.

Example: `n_s=4cs−1`, `mk=u n_s`, `ν=u−s`, `ah=s n_u`, with distinct `1≤s,u≤L`. The classes for `r|c`, `r|c²+4pg₀` (`g₀` fixed) and `r|n_u` use at most four marks. Omit a zero class if necessary (for the quadratic, exclude factors of `1+64pg₀s²`). If g is selected from the c-hits, one may inspect `(g/l)` for **every** prime l in a or in the observed list dividing `n_u`, and inspect `(g/k)` as above. The full value of a can be used also for tests involving multiple band primes together. For odd `h/s`, if its class mod 4 is supplied separately and g is odd, one can read `(g/(h/s))` by reciprocity, hence also the symbol at a single leftover odd cofactor after dividing out known factors coprime to g. In contrast, if `h/s=P q k′` with P known and two unobserved primes, the product symbol need not determine `(g/q)`. In the residue data, replacing two unit factors by their products with `v,v^{-1}` modulo a prime dividing g can flip both signs. Formula (1) does not give γ arbitrary access to g, or F arbitrary access to h. The `m`-divisibility class `C=0` is not included in (1).

## 2. Arbitrary weight on a before adding the sieve

In the **unmasked Cauchy square** `Q_Y` of INTERSECT §2 one may replace the product weight by an arbitrary `|ξ(a)|≤1` on `𝒜`, retaining `Q_Y≪xY U^{−210}`. Here and below a,b denote the two band products in Hughes pp. 30–37. Instead of randomizing the coefficient on p. 31, use `σ=1` in (8.3) and put `ξ(a) conjugate(ξ(b))` in **both** terms of the joined-edge kernel, including the arithmetic and model kernels. The bijection and removal of the auxiliary harmonic draws in (8.12) still give exactly that factor. Shared-prime errors and bad states use absolute bounds. The dirty parts (5.5)–(5.6), Lemma 27 use the same domination. For the clean part of Lemma 26, first order the lists and fix their shared entries. The new factor then multiplies columns by ξ(a) and rows by its conjugate at b. Both are contractions; take them **outside** the Fourier estimate, before pulling back by the isometry of ordered lists. This works even though which product is omitted was not specified on an unordered list. All path coefficients remain functions of the lists and positions only with the same absolute bounds, so (8.6)–(8.11) are unchanged. In the major arcs use WIDE §7 (7), not the band-prime extraction after Hughes (8.15). That moment calculation uses only individual coefficient bounds and the `(j!)^K` product multiplicity, not multiplicativity. Thus the same distinguished-prime saving applies.

## 3. A shared digit and its conditional mean

For each r draw a common bit `W_r` with probability `1/r` of 1, independently across primes. Conditional on the bits W generate a synthetic observation for a as follows: at 1 take `t=−ν`, at 0 take t uniform outside `−ν`; take k uniform among units independently. At a hit use `m=t/k`, `h=(t+ν)/a`. All these formulas are in the field. Define `ξ_W(a)` to be the conditional mean of F in this experiment. Use fresh independent draws of t,k for b conditional on **the same bits**.

Take Cauchy in h. Subtract the W-average of the unmasked squares with weights `ξ_W` of §2. Thus on each raw edge the new kernel multiplier is

    H=F(a; first) conjugate(F(b; second)) − 𝔼_W ξ_W(a) conjugate(ξ_W(b)).   (2)

Use `H/2` for 1-bounded norms. At the arithmetic and model endpoints `P=(Dbm,k′)`, `Q=(Dam′,k)` the two observations are defined by these formulas and INTERSECT (3), in particular

    t=P₁Q₂/(Db),     t′=Q₁P₂/(Da),     b(t+ν)=a(t′+ν).

The formula defines a function even at endpoints where k or k′ would not be allowed arithmetically; at any nonzero hit its own k is automatically a unit.

**Local law (replacing the count in INTERSECT §3).** At a fixed model edge with random matrix in `SL₂(𝔽_r)`, if `a≠b mod r` then P,Q are uniform among all pairs of determinant `Dν(a−b)`. For a given nonzero C there are `r−1` choices of `Q₂=k`, each fixing `P₁=DbC/k`. There remain `r−1` choices of `(Q₁,P₂)` unless `b(C+ν)=aν`, in which case there are `2r−1` (product zero). Thus the probability is

    (r−1)²/[r(r²−1)]    or    (r−1)(2r−1)/[r(r²−1)]

respectively, not always `r/(r²−1)`. The ordinary case is `1/r+O(1/r²)`; the exceptional case is `O(1/r)`. At `C=−ν` both product constraints are nonzero and both k and k′ are independent uniform units conditional on the hit. If `a=b mod r`, Q is a fixed nonzero multiple of P, giving probability `1/(r+1)` for a specified nonzero class. All conclusions have the symmetric versions.

Consequently a prime hitting on either side costs at most `24/r`. For the joint comparison to the synthetic experiment exclude at r the classes of b given by `b=a` or

    b(C+ν)=a(C′+ν),       C,C′ in {marks,0} with C,C′≠−ν.

There are `O(1)` such classes. Outside them the `−ν` hit, if marked, has the common law just computed to variation `O(1/r²)`; every other possible hit is single, with uniform own k and correct mass to `O(1/r²)`. In the synthetic experiment simultaneous nonshared hits have probability `O(1/r²)`. Thus the joint variation is `O(1/r²)` outside these classes, `O(1/r)` inside by the hit bounds. These statements compare the **full** observations, since a,b are fixed and m,h are then determined at a hit. Sum over r by product-law total variation and then over the free b (or a) in the clean positive Schur sum as in INTERSECT (4). The result is `≪2^K ∑_r (r^{−2}+1/(Yr))≪L^{−10⁸}` for the mean of (2). Treating the two `−ν` hits as independent would not give this saving.

## 4. Transfer of the centered factor

The fixed-field estimate INTERSECT (5) holds with `8^{|J₁|}` in place of `6^{|J₁|}`. Indeed its affine congruence argument requires only nonzero C. In particular at `C=−ν`, if `Q₁=0` the test on t cannot hold (`t′=0` forces `t+ν≠0`); if `Q₂=0` it cannot hold either. When both are units the coefficient of the free h-coordinate of the lattice on Hughes p. 28 is nonzero. Likewise for the other test and reversed edge. Extra information is read only **after** the hit, so it creates no new alternatives in this count.

Now use INTERSECT §§4–5 for `H/2`. To spell out the uniformity: at a fixed edge the value on blanks and the erased-subset functions may depend arbitrarily on a,b. In the frame lift the fixed active point at r determines both observations, not just their hit classes. Averaging the other points uses only the hit probability. In §4.1 (7) replace `24^i` by `32^i`, `48/r` by `96/r`, and `L^96,96w` by `L^192,192w`. The savings still hold: `T₁ log B=o(log Y)`, the active-set term has the `L^{−10⁹}` or `Y^{−.1}` saving, and `(1+3^{T₁})(192w)^{T₁}/T₁!≪L^{−20000}`. The mean is small by §3 above. In (8) replace `48 R w` by `96 R w`; with `B=⌈10⁸Rw⌉` the squared tail is still `≤L^{−10⁷R}`. On any path the new data require only the same residue matrices and old lists, so all arithmetic-transfer costs in §5 there are unchanged. The two trace and pairing bounds of INTERSECT §2 now give the required raw difference `≪xY L^{−1000}`. Combining with §2 here and summing dyads after Cauchy proves (1). ∎

## 5. Separate result: an anchor in h, by freezing the short row

This result compares **squares**. It does not require the small-prime estimate (1), and permits `r|m` among the small tests. It does not prove that the *reference* square with those tests is small.

Use the parameters `p,L,w,x,ν,J,R,K,𝒜,𝓛` of §1, but change the lengths and allow arbitrary 1-bounded α,β with β supported on integers free of prime factors through `exp((log x)^.95)`. Set

    H₀=L exp(−w^.94),       H₀/2 ≤ log M ≤ 4H₀,      MN′=x,
    𝒬 ⊆ (exp(H₀),exp(2H₀)]   on primes.

Use F as in §1 with two enlargements:

* At every small prime `r∈𝓛` also allow the mark `r|m` (again revealing the full local tuple).
* Also reveal the set `W(h)={q∈𝒬:q|h}`, **not** any other residues at q.

For fixed W write `F_W` for the resulting small mask. Let `Q_Y(F)` be Hughes p. 30's Cauchy square with `ξ(a)` replaced **inside** the square by F (and likewise for the conjugate copy); thus with the normalization `∏V_i^{-2}` it sums over h the absolute square of the sum of `ψ₀(a/Y) α_m β_k F` on `mk+ν=ah`. Then

    Q_Y(F) = 𝔼_W Q_Y(F_W) + O(x Y L^{−1000}),                        (3)

where W is now independent Bernoulli by prime with probabilities `1/q`. In particular a uniform small-square estimate can be used after freezing this list. One may test a symbol at **an individual q dividing h**, with the numerator selected from c-hits, not just at the product h. This is the anchor issue of [SIDESTEP](SIDESTEP.md) `4a6e06976` §4, with the smaller band 𝒬 above (one must also lower its sieve ceiling Z to below this band, e.g. `exp(H₀/2)`). The prime-versus-rough comparison and the control of m-side tests in the reference square are separate issues; no terminal implication is claimed here.

### 5.1. Center on an edge

On the raw joined edge use as multiplier the product of the two F values (second conjugated) minus the mean of this product over a common W, **keeping the small data fixed**, all divided by 2. Denote it by Cₑ. The actual W in the first product is the common h-hit list. As in INTERSECT §2 it suffices to bound the good model moment summed over starting lists and the normalized transfer error each by `≪L^{−8000R}`. Indeed this is a raw comparison with unchanged endpoints. The shared-prime, primitivity, absolute bad-state and (8.10)–(8.12) arguments there apply unchanged: in the unmarked uses of Lemma 35 take cube side `exp(−H₀/2000)` and `min(d₀YM,N′)≥exp(H₀/2)`, giving error `≪exp(−H₀/3000)` after summation. No major arcs are used. Here and below the **logarithms** of the old absolute path mass (including `C_*²`), number of paths, derivative and boundary costs are `o(R²)` by WIDE §2.2: even

    R K(J+1)(exp(w^.75)+log(J+1)) + R log(L R d₀Y) = o(R²).

In the model use the independent small matrices of INTERSECT §2. For each **unordered joined state pair** e give the edge an independent Bernoulli list Wₑ as in (3), shared on reversal and every revisit, independent of all small matrices and band lines. Use Wₑ in the first product defining Cₑ. This model is justified below.

Tensor Hughes's old register isometry with the identities on small matrices and on these edge-list spaces. Compress the old sectors at `KR`. Dirty terms have the same absolute Schur norm bounds as INTERSECT §2 since each extra multiplication block has norm at most one. For the clean term also decompose each edge-list space into constants and their orthogonal complement; call a list active in a sector if in the complement. Only e can change in one step, so compress through R active lists for words of length R from the vacuum. On edge e the block with e inactive at both ends is **zero**, by conditional centering even at fixed small matrices. Every other block has norm at most one times the old scalar entry. Use the clean positive Schur weights ignoring the new active set. At a fixed input with e required active there are at most R eligible edges, each determining the whole neighbor, each of weight `≪2^K/Y` by (7.2); there are at most two choices of new sector per edge. Without this requirement the bound is `O(1)` by (4.2),(7.2). The same holds in reverse. Separate terms with active input and the rest, which require active output. The norm is `≪(R 2^K/Y)^{1/2}`, smaller than any fixed inverse log power. This block Schur argument uses Hilbert norms of the components, not their dimensions. Squaring the R-step bound and summing starting norms squared as on Hughes p. 35 gives the asserted model bound.

### 5.2. The long variable and a collision calculation

Fix a raw closed path of (8.9). Write the root matrix as

    ( u  c )
    ( v  d ),     ud−vc=1,     0≤c<u.

Here c is the completion entry, not a debt. Freeze the coprime first row. The second row ranges over `(v₀,d₀′)+n(u,c)` for n in an interval: all position inequalities are linear, and lists, goodness and real slopes depend only on the first row. Choose `0≤v₀<u`. Write `U_z,V_z` for the two coordinates of `gEz` at n=0, so the second coordinate becomes `V_z+nU_z`. We need only paths admissible for some n; then all `U_z` are positive, of log size `O(H₀)`.

At q in 𝒬, divisibility of h on the edge from §3 is

    U_z(V_z′+nU_z′)+Dbν = 0 mod q,

where `V_z′` denotes `V_{z′}` and similarly for U. If either upper coordinate is zero mod q this is impossible, by the reversed formula too. Otherwise the unique root is the reduction of

    nₑ = (a λ_z′ − b λ_z)/(b−a),        λ_z=V_z/U_z.                  (4)

Indeed `λ_z−λ_z′=Dν(b−a)/(U_z U_z′)` on a raw edge. The denominator `b−a` is nonzero and smaller in absolute value than q.

Distinct unordered edges in this path have distinct rational roots (4). To see this, write `y=c/u`. Then `u²(λ_z−λ_{e₁})` equals `1/(y−z₁/(νz₂))` for `z₂≠0` and 0 otherwise. Thus `u²(nₑ+λ_{e₁})` is a rational function of y with one or two distinct simple poles. Each pole identifies its position: the vectors are primitive and the sign is fixed by `τ(z)>0`. The only omitted position can be `e₁`. The coefficients of the two positions sum to −1, so even with one pole we recover both coefficients. They determine the ratio a:b up to simultaneous reversal, hence the coprime products a,b. The determinant now determines D, hence both full lists by unique factorization. Finally two different functions cannot agree at this particular y: clearing denominators gives a nonzero polynomial of bounded degree with integral coefficients of log size `O(log(L R d₀Y))=o(H₀)` by the position bound on Hughes p. 33. A reduced rational root would have denominator at most the absolute leading coefficient, whereas `u≥d₀YM≥exp(H₀/2)`.

Consequently for a given pair of different edges only `O(L)` primes in 𝒬 can give coincident roots: use the nonzero cross difference in (4), of log size `O(L)`. The same count applies to primes dividing either upper coordinate at any one edge. Under independent uniform n-digits at the extra primes, at every nonexceptional q the distinct edges therefore hit mutually exclusive classes, each of probability `1/q`; the variation from independent bits is `O(R²/q²)`. At exceptional q use `O(R/q)` by the union bound. Summing gives `O(R³ L exp(−H₀))` for replacing all the large lists by the model Wₑ's, uniformly at the frozen first row, independently of the small digits. No independence of hits on repeated traversals is asserted.

### 5.3. Justifying the digit averages

We give the error details because using full residue matrices at q in Lemma 35 need not work at these lengths. For fixed first row, replace the n-interval sum of the product of Cₑ's (conjugated where appropriate) by the interval cardinality times its independent n-digit mean at all extra primes. First set aside every small prime dividing some `U_z`, using its **whole** n-digit. Their product has log `O(R H₀)`. Elsewhere a hit somewhere along the path has probability `O(R/r)` at a prime r, by linearity in n with nonzero slope for t and t′ and by (4); the additional m-mark cannot occur there. Apply the erased-subset inversion of INTERSECT §4.1 on the union of hit primes outside the set-aside primes, through orders `<B′=⌈R³⌉`, at fixed set-aside digits. For N hit primes the error is bounded by `(1+3^{B′}) binom(N,B′)`. Its independent mean is at most

    (1+3^{B′})(O(Rw))^{B′}/B′! ≤ exp(−R³)

by Mertens. Both polynomial and majorant transfer by ordinary CRT with absolute rounding error `exp(o(L))` per first row and path: the log number of prime subsets, digits and coefficient costs together is `O((B′+R)H₀)=o(L)`. Indeed each retained prime is at most `exp(2H₀)`, the set-aside product has the stated bound, and `R³ exp(−w^.94)=o(1)`. With `A=d₀YM`, there are `O(A²)` first rows and `O(N′/A)` n per row. Thus normalized by `AN′` the rounding is `exp(−Ω(L))`. The mean error `O(exp(−R³))` and the variation error of §5.2 also survive the `exp(o(R²))` path costs.

After replacing the large lists, undo the n-digit averaging for the **small** observations alone by the same CRT proof, at fixed Wₑ's and then averaging. This leaves the original arithmetic sum with independent Wₑ's in place of large hits. Now transfer the small observations by the full-matrix proof of INTERSECT §5. Explicitly at a model edge a small prime has hit probability `O(1/r)` by §3 and `Pr(U_z=0 mod r)=1/(r+1)` for the m-mark. Use the same order `B′` inversion and majorant on all small observations on the path (without setting aside any primes), with model error `≤exp(−R³)`. The additional logarithmic modulus and expansion costs are `O(B′ L exp(−w^.98))=o(H₀)` even for full matrix classes. Lemma 35 and the cube side in §5.1 therefore suffice for the polynomial and positive majorant, with unchanged boundaries. This argument works termwise at fixed independent edge lists, since edge identities depend only on the path; integrate them afterwards. This proves transfer with the required error and finishes (3). ∎
