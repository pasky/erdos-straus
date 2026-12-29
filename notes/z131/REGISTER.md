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
