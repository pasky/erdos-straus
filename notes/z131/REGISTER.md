# REGISTER — local data on a hit in the determinant estimate

## §0

Result (§§1–4): The extra sieve of INTERSECT can inspect the **whole band product a** and **k mod r** on a hit (the other local residues follow); at `r∈𝓛` one of the four marks may test `r|h`.

Result (§2): The unmasked Cauchy square is `≪xY U^{−210}` uniformly for arbitrary `|ξ(a)|≤1`, using Hughes's minor-arc method and the p-twisted β with WIDE §7 (7) for major arcs.

Label (§§1–4): PROVED relative to Hughes [arXiv:2612.15815v1](https://arxiv.org/abs/2612.15815) §§4–9 **proof internals**, as adapted in [CORREL](CORREL.md) `5b03c1cca`, [WIDE](WIDE.md) `eab23f878` §§2,7 and [INTERSECT](INTERSECT.md) `92b2e8b0c` §§1–5 with the mean argument replaced below; their inputs include Dirichlet GRH (external Lean check reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; both unrefereed). Also CRT, finite probabilities, Schur, Cauchy, Mertens, PNT and quadratic reciprocity. No effective onset. For review: Hughes file path and hash in WIDE §0. Not a consequence of Hughes's theorems as stated.

Result (§5): For `H₀=L exp(−w^.94)`, `H₀/2≤log M≤4H₀` (below §1's floor), arbitrary 1-bounded α,β with β rough through `exp((log x)^.95)`, the square comparison (3) allows both an extra `r|m` mark and the list of primes in `(exp(H₀),exp(2H₀)]` dividing h.

Label (§5): PROVED relative to Hughes Lemmas 25–27,31,35, (7.2) and the raw parts of (8.1)–(8.12), INTERSECT §§2,4.1,5, WIDE §2.2, Mertens, CRT and elementary inputs below. No major arcs or GRH in (3).

Scope: Off-diagonal inputs, **not** a third strict drop or ES. A residue of h need not supply individual factor residues. §5 reveals individual prime divisibilities only in a **comparison of squares**; it does not bound the reference square.

Review: Cross-lab Opus, all ACCEPT-WITH-FIXES. [A](../../data/z131/xreview/REVIEW_REGISTER_OPUS.md) `12017ba3a` and [B](../../data/z131/xreview/REVIEW_REGISTER_OPUSB.md) `4c71bd4e4` checked §§0–4 at `bb6b9af85`, including the arbitrary-weight argument, local laws, fixed-field count and exponent changes; both replayed local probabilities and variation, A also the affine counts. [C](../../data/z131/xreview/REVIEW_REGISTER_OPUSC.md) `075a77b53` and [D](../../data/z131/xreview/REVIEW_REGISTER_OPUSD.md) `a9fb2f8ff` checked §5 at `9954448e2` including model, collisions and CRT errors, replaying the edge algebra on 99 and 636 edges respectively; D also tested root injectivity with a small-denominator control and checked the lift's block structure. C/D only spot-checked §3 of the earlier material. No independent reproof of the inherited transfer, frame or GRH inputs, downstream application or re-review of fixes here.

Source pins: at the reviewed commits WIDE and INTERSECT were outside this tree; before integration use `git show a772426e7:notes/z131/WIDE.md` and `git show 23d29bcd8:notes/z131/INTERSECT.md`. WIDE §§2,7 match `643c46606` there (B); CORREL was `48288297a`. The labels above cite the later edits, including INTERSECT's §3 repair `92b2e8b0c` checked by A. For the inherited INTERSECT arguments see the Opus ACCEPT-WITH-FIXES reports `2bbf5f77d`, `023796247`, `1ddaadda8`, `b4d006bef` (not reviews of the later changes).

Triage: NULL (partial transfer input).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|In §§1–4 the distinguished prime twist must stay nonprincipal at p, not true with a unit square in place of p. §5 needs no twist and predicts no hit at squares.|
|F2 numerator eight|The estimate is not 4-specific; the application uses the square coefficient 4 and reciprocity at `4cs−1`, not an even-multiplier claim at 131,241.|
|F3 composites|Prime p used for the conductor. No prediction at 4545.|
|F4 restricted|No integral solution, let alone ★, López or II₁ at 409,2521,3361.|

All sampling, also at near squares, fixes p. These are counts of partial tests, not hits in a final tied divisor class.

## 1. Statement

Use INTERSECT §1 unchanged for `p,L,w,x=MN′,ν`, all moment and band parameters, `𝒜,𝓛` and `α_m,β_k,γ_h`. In particular `0<|ν|≤L`, `M,N′≥x^{1/(2w²)}`, `x∈[p^.049,p^.051]`. The extra primes r are outside the bands in `[L^{10⁹},exp(L/exp(w^.98))]`. Mark **up to four distinct nonzero** classes C mod r of `t=mk`, independently of the summation variables. Thus `C=−ν` is allowed. At r observe either a blank or, on a hit, the class C and

    (m,k,a,h) mod r,                  mk+ν=ah.

For **any** complex 1-bounded function F of a and the entire list of observations,

    ∑_{a∈𝒜,h≥1} γ_h ∑_{mk+ν=ah} α_m β_k F(a; observations) ≪ x L^{−200}.     (1)

There is no further `ξ(a)` factor needed. At a hit only k mod r is new beyond C and a: `m=C/k`, `h=(C+ν)/a` in the field. Thus one may include in F the Jacobi symbol `(𝔤/k)` where 𝔤 is **any subproduct of the observed primes**, selected after seeing the list, by reciprocity when k mod 4 is fixed (or split the β class mod d, requiring `lcm(d,4)≤L^10`). The pre-existing twist at p in β remains; its cancellation is used only in §2's unmasked major arcs. There is no extra cost for the number of possible 𝔤.

Example: `n_s=4cs−1`, `mk=u n_s`, `ν=u−s`, `ah=s n_u`, with distinct `1≤s,u≤L`. The classes for `r|c`, `r|c²+4pg₀` (`g₀` fixed) and `r|n_u` use at most four marks. Omit a zero class if necessary (for the quadratic, exclude factors of `1+64pg₀s²`). If 𝔤 is selected from the c-hits, one may inspect `(𝔤/l)` for **every** prime l in a or in the observed list dividing `n_u`, and inspect `(𝔤/k)` as above. The full value of a can be used also for tests involving multiple band primes together. Here `h/s=n_u/a` has class `−1/a mod 4` and residue `−1/a` at each c-hit, so `(𝔤/(h/s))` follows by reciprocity. More generally one can supply h mod 4 by splitting α on m mod 4 with k mod 4 fixed, since a is odd. A product symbol gives the symbol at a single leftover odd cofactor after dividing out known factors coprime to 𝔤. In contrast, if `h/s=Π q₁ q₂` with Π known and two unobserved primes, the product symbol need not determine `(𝔤/q₁)`. In the residue data, replacing two unit factors by their products with `v,v^{-1}` modulo a prime dividing 𝔤 can flip both signs. Formula (1) does not give γ arbitrary access to 𝔤, or F arbitrary access to h. The `m`-divisibility class `C=0` is not included in (1).

**Scale limit.** The proof needs `B log(max(𝓛∪{2}))=o(log x/w²)` at the degree B of §4. One cannot simply remove the upper cutoff. Take `ν=1`, `N′=x^.2`, `M=x^.8`, `α=γ=1` and β the untapered `(−p/k)` on all primes of the dyad. If primes `x^.25<r≤x^.30` were allowed, mark `−ν` there. A hit reveals k itself. Use `F=conjugate(β_k)` on any hit and zero otherwise. For each a,k,r the congruence `ar|mk+1` gives `≫M/(ar)` choices of m, since `a=x^{o(1)}`. Each h is counted `O(1)` times over r. Mertens, PNT and `∑_a 1/a=exp(−O(K))` therefore give `≫x exp(−O(K))/L`, contradicting (1).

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

There are at most 26 such classes. Including zero repairs the forced-zero omission of INTERSECT (4) at `23d29bcd8` (also corrected at `92b2e8b0c`). Outside them the `−ν` hit, if marked, has the common law just computed to variation `O(1/r²)`; every other possible hit is single, with uniform own k and correct mass to `O(1/r²)`. In the synthetic experiment simultaneous nonshared hits have probability `O(1/r²)`. Thus the joint variation is `O(1/r²)` outside these classes, at most `24/r` inside by the combined hit bounds (at most `16/r` actual and `8/r` synthetic). By conditional independence `𝔼_syn[F conjugate(F′)]=𝔼_W ξ_W(a) conjugate(ξ_W(b))`, so `|𝔼 H|≤2·TV` for the two full laws. These statements compare the **full** observations, since a,b are fixed and m,h are then determined at a hit. Sum over r by product-law total variation and then over the free b (or a) in the clean positive Schur sum as in INTERSECT (4). The result is `≪2^K ∑_r (r^{−2}+1/(Yr))≪L^{−10⁸}` for the mean of (2). Treating the two `−ν` hits as independent would not give this saving.

## 4. Transfer of the centered factor

The fixed-field estimate INTERSECT (5) holds with `8^{|J₁|}` in place of `6^{|J₁|}`. Indeed its affine congruence argument requires only nonzero C. In particular at `C=−ν`, if `Q₁=0` the test on t cannot hold (`t′=0` forces `t+ν≠0`); if `Q₂=0` it cannot hold either. When both are units the coefficient of the free h-coordinate of the lattice on Hughes p. 28 is nonzero. Likewise for the other test and reversed edge. Extra information is read only **after** the hit, so it creates no new alternatives in this count.

Now use INTERSECT §§4–5 for `H/2`. To spell out the uniformity: at a fixed edge the value on blanks and the erased-subset functions may depend arbitrarily on a,b. In the frame lift the fixed active point at r determines both observations, not just their hit classes. Averaging the other points uses only the hit probability. In §4.1 (7) replace `24^i` by `32^i`, `48/r` by `96/r`, and `L^96,96w` by `L^192,192w`. The savings still hold: `T₁ log B=o(log Y)`, the active-set term has the `L^{−10⁹}` or `Y^{−.1}` saving, and `(1+3^{T₁})(192w)^{T₁}/T₁!≪L^{−20000}`. The mean is small by §3 above. In (8) replace `48 R w` by `96 R w`; with `B=⌈10⁸Rw⌉` the squared tail is still `≤L^{−10⁷R}`. Even allowing `exp(O(K))` per absolute raw step in INTERSECT §4.2, the `L^{−5·10⁶R}` norm saving absorbs this cost and the telescoping sum, since `K=o(w)`. On any path the new data require only the same residue matrices and old lists, so all arithmetic-transfer costs in §5 there are unchanged. The two trace and pairing bounds of INTERSECT §2 now give the required raw difference `≪xY L^{−1000}`. Combining with §2 here and summing dyads after Cauchy proves (1). ∎

## 5. Separate result: an anchor in h, by freezing the short row

This result compares **squares**. It does not require the small-prime estimate (1), and permits `r|m` among the small tests. It does not prove that the *reference* square with those tests is small.

Use the parameters `p,L,w,x,ν,J,R,K,𝒜,𝓛` of §1, but change the lengths and allow arbitrary 1-bounded α,β with β supported on integers free of prime factors through `exp((log x)^.95)`. Set

    H₀=L exp(−w^.94),       H₀/2 ≤ log M ≤ 4H₀,      MN′=x,
    𝒬 ⊆ (exp(H₀),exp(2H₀)]   on primes.

F is any complex 1-bounded function **jointly** of a, the small observations of §1 and these two enlargements:

* At every small prime `r∈𝓛` also allow the mark `r|m` (again revealing the full local tuple).
* Also reveal the set `𝒲(h)={q∈𝒬:q|h}`, **not** any other residues at q.

For fixed 𝒲 write `F_𝒲` for the resulting small mask. Let `Q_Y(F)` be Hughes p. 30's Cauchy square with `ξ(a)` replaced **inside** the square by F (and likewise for the conjugate copy); thus with the normalization `∏V_i^{-2}` it sums over h the absolute square of the sum of `ψ₀(a/Y) α_m β_k F` on `mk+ν=ah`. Then

    Q_Y(F) = 𝔼_𝒲 Q_Y(F_𝒲) + O(x Y L^{−1000}),                        (3)

uniformly in F, where 𝒲 is now independent Bernoulli by prime with probabilities `1/q`, one frozen list common to both copies. In particular a uniform small-square estimate can be used after freezing this list. One may test a symbol at **an individual q dividing h**, with the numerator selected from c-hits, not just at the product h. This is the anchor issue of [SIDESTEP](SIDESTEP.md) `4a6e06976` §4, with the smaller band 𝒬 above (one must also lower its sieve ceiling Z to below this band, e.g. `exp(H₀/2)`, still above the β roughness ceiling `exp((log x)^.95)` eventually). The scale comparisons are only asymptotic: `3w^.86<w^.94` already requires w of order a million, and `H₀/2>(log x)^.95` needs vastly larger w. The prime-versus-rough comparison and the control of m-side tests in the reference square are separate issues; no terminal implication is claimed here.

### 5.1. Center on an edge

On the raw joined edge use as multiplier the product of the two F values (second conjugated) minus the mean of this product over a common 𝒲, **keeping the small data fixed**, all divided by 2. Denote it by Cₑ. The actual 𝒲 in the first product is the common h-hit list. As in INTERSECT §2 it suffices to bound the good model moment summed over starting lists and the normalized transfer error each by `≪L^{−8000R}`. Indeed this is a raw comparison with unchanged endpoints. Shared-prime pairs (including diagonals) are absorbed absolutely as on Hughes p. 30. Primitivity needs only roughness. The clean and dirty Schur bounds, goodness measures and (8.10)–(8.12) do not need the former M floor; the change is in Lemma 35 and the cube side, including for bad states: in the unmarked uses of Lemma 35 take cube side `exp(−H₀/2000)` and `min(d₀YM,N′)≥exp(H₀/2)`, giving error `≪exp(−H₀/3000)` after summation. No major arcs are used. Here and below the **logarithms** of the old absolute path mass (including `C_*²`), number of paths, derivative and boundary costs are `o(R²)` by WIDE §2.2: even

    R K(J+1)(exp(w^.75)+log(J+1)) + R log(L R d₀Y) = o(R²).

In the model use the independent small matrices of INTERSECT §2. For each **unordered joined state pair** e give the edge an independent Bernoulli list ωₑ as in (3), shared on reversal and every revisit, independent of all small matrices and band lines. Use ωₑ in the first product defining Cₑ. This model is justified below.

Tensor Hughes's old register isometry with the identities on small matrices and on these edge-list spaces. Compress the old sectors at `KR`. Dirty terms have the same absolute Schur norm bounds as INTERSECT §2 since each extra multiplication block has norm at most one. For the clean term also decompose each edge-list space into constants and their orthogonal complement; call a list active in a sector if in the complement. Only e can change in one step, so compress through R active lists for words of length R from the vacuum. After Lemma 25's lift the clean operator is a sum of list-weighted edge blocks `Kₑ ⊗ M_{Cₑ}` with multiplication `M_{Cₑ}` on the extra spaces. On edge e the block with e inactive at both ends is **zero** termwise, by conditional centering even at fixed small matrices. Every other block has norm at most one times the old scalar entry. Use the clean positive Schur weights ignoring the new active set. At a fixed input with e required active there are at most R eligible edges, each determining the whole neighbor, each of weight `≪2^K/Y` by (7.2); there are at most two choices of new sector per edge. Without this requirement the bound is `O(1)` by (4.2),(7.2). The same holds in reverse. Separate terms with active input and the rest, which require active output. The norm is `≪(R 2^K/Y)^{1/2}`, smaller than any fixed inverse log power. This block Schur argument uses Hilbert norms of the components, not their dimensions. Squaring the R-step bound and summing starting norms squared as on Hughes p. 35 gives the asserted model bound.

### 5.2. The long variable and a collision calculation

Fix a raw closed path of (8.9). Write the root matrix as

    ( u  c )
    ( v  d ),     ud−vc=1,     0≤c<u.

Here c is the completion entry, not a debt. Freeze the coprime first row `(u,c)`, not the root column `(u,v)`. The second row ranges over `(v₀,d₀′)+n(u,c)` for n in an interval: all position inequalities are linear, and lists, goodness and real slopes depend only on the first row. Choose `0≤v₀<u`, `v₀≡−c⁻¹ mod u`. Write `U_z,V_z` for the two coordinates of `gEz` at n=0, so the second coordinate becomes `V_z+nU_z`. We need only paths admissible for some n; then all `U_z` are positive, of log size `O(H₀)`.

At q in 𝒬, divisibility of h on the edge from §3 is

    U_z(V_z′+nU_z′)+Dbν = 0 mod q,

where `V_z′` denotes `V_{z′}` and similarly for U. If either upper coordinate is zero mod q this is impossible, by the reversed formula too. Otherwise the unique root is the reduction of

    nₑ = (a λ_z′ − b λ_z)/(b−a),        λ_z=V_z/U_z.                  (4)

Indeed `λ_z−λ_z′=Dν(b−a)/(U_z U_z′)` on a raw edge. The denominator `b−a` is nonzero and smaller in absolute value than q.

Distinct unordered edges in this path have distinct rational roots (4). To see this, write `y=c/u`. Then `u²(λ_z−λ_{e₁})` equals `1/(y−z₁/(νz₂))` for `z₂≠0` and 0 otherwise. Thus `u²(nₑ+λ_{e₁})` is obtained by evaluating a rational function of an indeterminate y with one or two distinct simple poles. Each pole identifies its position: the vectors are primitive and the sign is fixed by `τ(z)>0` at the actual `y=c/u`. The only omitted position can be `e₁`. The coefficients of the two positions sum to −1, so even with one pole we recover both coefficients. They determine the ratio a:b up to simultaneous reversal, hence the coprime products a,b. The determinant now determines D, hence both full lists by unique factorization. Finally two different functions cannot agree at this particular y: clearing denominators gives a nonzero polynomial of bounded degree with integral coefficients of log size `O(log(L R d₀Y))=o(H₀)` by the position bound on Hughes p. 33. A reduced rational root would have denominator at most the absolute leading coefficient, whereas `u≥d₀YM≥exp(H₀/2)`.

Consequently for a given pair of different edges only `O(L)` primes in 𝒬 can give coincident roots: use the nonzero cross difference in (4), of log size `O(L)`. The same count applies to primes dividing either upper coordinate at any one edge. Under independent uniform n-digits at the extra primes, at every nonexceptional q the distinct edges therefore hit mutually exclusive classes, each of probability `1/q`; the variation from independent bits is `O(R²/q²)`. At exceptional q use `O(R/q)` by the union bound. Summing gives `O(R³ L exp(−H₀))` for replacing all the large lists by the model ωₑ's, uniformly at the frozen first row, independently of the small digits. No independence of hits on repeated traversals is asserted.

### 5.3. Justifying the digit averages

We give the error details because using full residue matrices at q in Lemma 35 need not work at these lengths. For fixed first row, replace the n-interval sum of the product of Cₑ's (conjugated where appropriate) by the interval cardinality times its independent n-digit mean at all extra primes. First set aside every small prime dividing some `U_z`, using its **whole** n-digit. Their product has log `O(R H₀)`. Elsewhere a hit somewhere along the path has probability `O(R/r)` at a prime r, by linearity in n with nonzero slope for t and t′ and by (4); the additional m-mark cannot occur there. Apply the erased-subset inversion of INTERSECT §4.1 on the union of hit primes outside the set-aside primes, through orders `<B′=⌈R³⌉`, at fixed set-aside digits. For N hit primes the error is bounded by `(1+3^{B′}) binom(N,B′)`. Its independent mean is at most

    (1+3^{B′})(O(Rw))^{B′}/B′! ≤ exp(−R³)

by Mertens. Both polynomial and majorant transfer by ordinary CRT with absolute rounding error `exp(o(L))` per first row and path: the log number of prime subsets, digits and coefficient costs together is `O((B′+R)H₀)=o(L)`. Indeed `max(𝓛∪{2})≤exp(L exp(−w^.98))<exp(H₀/2)≤M` eventually, so 𝓛 lies below 𝒬 and each retained prime is at most `exp(2H₀)`, the set-aside product has the stated bound, and `R³ exp(−w^.94)=o(1)`. With `A=d₀YM`, there are `O(A²)` first rows and `O(N′/A)` n per row. Thus normalized by `AN′` the rounding is `exp(−Ω(L))`. The mean error `O(exp(−R³))` and the variation error of §5.2 also survive the `exp(o(R²))` path costs.

After replacing the large lists, undo the n-digit averaging for the **small** observations alone by the same CRT proof, at fixed ωₑ's and then averaging. This leaves the original arithmetic sum with independent ωₑ's in place of large hits. Now transfer the small observations by the full-matrix proof of INTERSECT §5. Explicitly at a model edge a small prime has hit probability `O(1/r)` by §3 and `Pr(U_z=0 mod r)=1/(r+1)` for the m-mark. Use the same order `B′` inversion and majorant on all small observations on the path (without setting aside any primes), with model error `≤exp(−R³)`. The additional logarithmic modulus and expansion costs are `O(B′ L exp(−w^.98))=o(H₀)` even for full matrix classes. Lemma 35 and the cube side in §5.1 therefore suffice for the polynomial and positive majorant, with unchanged boundaries. This argument works termwise at fixed independent edge lists, since edge identities depend only on the path; integrate them afterwards. This proves transfer with the required error and finishes (3). ∎
