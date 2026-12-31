# THROAT — count the launches before asking for a second root

## §0

### Theorem B (supplement §§6–8)

Result: **CONDITIONAL** — uniformly for primes `p≡1 (4)` and `H≥p`, there are `≪_ε H^ε` distinct `(m,X,w)` with `m,X` positive integers, `4|m`, `p<mX≤H`, `R/Z=m/p−1/X` reduced, `w>0` rational, `w≡−1 mod R`, `B(w)≤H` and `rad B(w)|Z`, where `B(u/v)=uv` in lowest terms; `p|m` gives no hits.

Label: **CONDITIONAL** on empty-boundary rational Vojta over ℚ (special case of OAI26 Thm A) and Barreto–Price's unrefereed deduction of Cor. 1.4 (§6). Independent of the Hu adaptation. Ineffective, internal only; no priority claim.

Scope: Upper bound only, across all m together; no valuation cap. Includes linked packets `m/p=1/X+1/Y+1/W`, `X,Y` positive integral, `W` positive rational, `rad den(W)|Y`, `m,X,Y≤p^A` for fixed A (at fixed cap, `m,X≤p^A` suffice). Not existence or finiteness at unrestricted height. The integral ES special case is not new.

Review: Internal hostile cross-lab Opus [D](../../data/z136/xreview/REVIEW_THROAT_OPUSD.md) `b985e865f`, [E](../../data/z136/xreview/REVIEW_THROAT_OPUSE.md) `57a4bb11b`, [F](../../data/z136/xreview/REVIEW_THROAT_OPUSF.md) `ed6a330ab`, all ACCEPT-WITH-FIXES on `25c551dd9`. Each checked §§6–8 by hand against BP's statements, not its proof. D checked the corresponding §0 claims and replayed 1,783 packet hits, E tested 5,018 signed words including S-integrality at d=2 and 158 integral packets, F checked 570 hits, the 2521 seed and small-height counts; all checked the SWITCH example. These are not audits of §§1–5 (F spot-checked (1), the m bound and the §5 product identity).

Triage: RECORD (conditional upper side, repository comparison only).

STATUS delta: Compress into §1B's existing all-numerators row, retaining REFINE's no-height clause: “CONDITIONAL on empty-boundary rational Vojta over ℚ and Barreto–Price Cor. 1.4 (unrefereed deduction), uniformly at primes `p≡1 (4)`, `H≥p`, `m,X∈ℤ_{>0}`, `w∈ℚ_{>0}`, `R/Z=m/p−1/X` reduced: `#{(m,X,w): 4|m, p<mX≤H, w≡−1 mod R, B(w)≤H, rad B(w)|Z} ≪_ε H^ε` (`p|m` empty; B = reduced numerator × denominator). Includes linked `m/p=1/X+1/Y+1/W`, `Y∈ℤ_{>0}`, `W∈ℚ_{>0}`, `rad den(W)|Y`, `m,X,Y≤p^A` for fixed A (fixed cap: `m,X≤p^A` suffice); ineffective upper bound only, no existence (`notes/z136/THROAT.md` §§6–8).”

### Original count (§§1–5)

Result: **CONDITIONAL on (V) and the Hu argument as adapted below** — for each prime `p≡1 (4)`, distinct doubled words `(face,R,w)` on X, S and Y with `R≤p^A`, `w≡−1 mod R`, `B(w)|Z²` number `≪_{A,ε}p^ε` for fixed A, uniformly in p; this also bounds the subset with `ht(w)≤p^A` and, separately, cap-one packets with first slot `≤p^A`.

Label: §§2–3 **PROVED** relative to BDPP, the marked Hom-scheme dimension bound, resolution and spreading out. §§1,4–5 **CONDITIONAL** on rational-point truncated Vojta (V) and Xiyu Hu's unrefereed §§3–6 argument as adapted here (Hexagon 2612.02171v1), not just his stated count; §5's orbit bounds also relative to RAW §14, HSUPPLY §1 and CAP_TO_ZERO §1. Ineffective, internal only; no priority claim.

Scope: Upper bounds, not existence, a height-free vertex count, a bound on the least launch or ES. In the table below `R<p` on X and S; §5 allows `R≤p^A` with `p∤R` there. Height `ht(u/v)=max(u,v)` in positive lowest terms. Under the doubled budget the height is automatically polynomial, possibly with a larger exponent. No average over the input.

Review: Internal hostile cross-lab Opus [A](../../data/z136/xreview/REVIEW_THROAT_OPUS.md) `621293c1e`, [B](../../data/z136/xreview/REVIEW_THROAT_OPUSB.md) `0e018af54`, [C](../../data/z136/xreview/REVIEW_THROAT_OPUSC.md) `b3a750bc9`, all ACCEPT-WITH-FIXES on §§0–5 at `a3a0aa944`. Hand audits of the geometry, counting and applications, with symbolic arithmetic checks; A also checked cited interfaces and sampled L with S empty, B replayed 2,000 positive rows under flips and sampled doubled words, C sampled L at 73 and X-face words. They used internal Hu audits, not a new paper audit; see reports for exact coverage. Across both groups: no independent verification of Vojta, Lean statement match, or priority; no computation needed for the proofs. Post-review fixes not re-audited.

Triage: RECORD (conditional upper side for relaxations, repository comparison only).

STATUS delta: Within the same §1B row if space permits: “CONDITIONAL on rational truncated Vojta and Hu's unrefereed deduction as adapted (internal review only; ineffective): at height `≤n^A` ordered positive rational triples with pair products, or two slots and the triple product, integral away from n number `≪_{A,ε} n^ε` over all numerators at n (`notes/z136/THROAT.md` §§1–4).”

**Actual exit.** For `p≡1 (4)` prime, `R>0`, `R≡3 (4)`, take `(X,Z)` equal to

    X face: ((p+R)/4, p(p+R)/4),    S: (p(R+1)/4, p(R+1)/4),
    Y:      (p(pR+1)/4, (pR+1)/4).

Use `R<p` on X and S. Write `B(u/v)=uv` in positive lowest terms. Then `4/p−1/X=R/Z` in lowest terms, and one `w≡−1 mod R` with **`B(w)|Z`** pays:

    (X, Y, W) = (X, Z(1+w)/R, Z(1+1/w)/R).                        (1)

A doubled word only asks for `B(w)|Z²`. In particular `U+pV≡0 (R), (U,V)=1, UV|(Z/p)²` on X or S gives the word `U/(pV)`. A single positive rational root `r²≡−M₀`, `B(r)B(M₀)|Z`, gives `w=r²/M₀`. As in [ALLOY](../z135/ALLOY.md) §1, a second root s with `B(r)B(s)B(M₀)|Z` and `r≡±s` globally gives payment by `r/s` for minus and `rs/M₀` for plus. The conditional bound applies *before* getting that second root. It does not exclude a single in-range launch, even an already paid one, at every p.

## 1. Two enlargements of the integral count

**Theorem (conditional on (V) and the Hu argument as adapted).** Fix `A,B₀>0`, `H≥2`, and a set S of rational primes with `∑_{l∈S}log l ≤ B₀ log H`. Use ordered positive rational triples `(x,y,z)` of multiplicative heights at most `H^A` with

    1/x + 1/y + 1/z = 1.

There are `≪_{A,B₀,ε} H^ε` such triples for every `ε>0`, uniformly in S with ineffective constant, subject to **either** of these hypotheses:

* M: `xy,xz,yz` are S-integers;
* L: `x,y,xyz` are S-integers (z is the distinguished slot).

Here an S-integer is integral **outside** S. The inputs M and L allow small numbers of integral slots in different ways. Use (V) precisely in the form [FIBRE §2](../z108/FIBRE.md): for any smooth projective geometrically integral variety over ℚ with reduced SNC divisor D, big line bundle L₀ and positive rational α, off a proper closed subset containing D,

    h_{K+D}(Q) ≤ N⁽¹⁾(D,Q) + α h_{L₀}(Q) + O(1)                   (V)

at rational points. Count each good prime meeting the model boundary once with weight log l. See [VOJTAINV §4](../z116/VOJTAINV.md) for the status of the external input. No claim to audit the Lean statement match or Hu's paper; [HU](../z108/HU.md) and [FIBRE](../z108/FIBRE.md) are the internal reference audits of Hu, not reviews of this extension.

**Applications.** At any integer `n≥2`, count all tuples `(m,X,Y,W)` with `m≥1` integral, `X,Y,W` positive rational of height `≤n^A`, `m/n=1/X+1/Y+1/W`. Each of the following counts is `≪_{A,ε} n^ε`:

1. `XY,XW,YW` integral away from primes of n;
2. `X,Y,XYW` integral away from primes of n;
3. `X` integral and (1) with `R/Z=m/n−1/X` reduced positive, `w≡−1 mod R`, `B(w)|Z²` (here (1) denotes the formula for Y and W alone).

Indeed `m≤3n^{A+1}`. Scale `(x,y,z)=(m/n)·(X,Y,W)`; in 1,2 take S the primes of n. At a fixed scaled point the part of m coprime to n divides the reduced numerator of `n²xy` in 1 and of `nx` in 2; this gives subpower multiplicity by the ordinary divisor bound. For the other part the number of S-supported integers up to `3n^{A+1}` is subpower too: for any fixed `0<σ<1` it is at most `(3n^{A+1})^σ ∏_{l|n prime}(1−l^(−σ))^(−1)`, and the Euler product has log `O_σ((log n)^{1−σ})` by comparison with the first `O(log n)` integers. In 3, for `w=u/v` in lowest terms, `w≡−1 mod R` means `gcd(v,R)=1` and `G=(u+v)/R` is integral. Then `Y=ZG/v, W=ZG/u` have product integral, reduced denominators dividing Z, and `Z|nX`. Thus M applies, and m divides `nx=mX`. The ordered point determines w by (1). In particular all polynomially bounded R in the table give polynomial heights by `uv≤Z²`; for any one w there are only divisor-many single roots within the budget (`B(r)|Z`, `M₀=r²/w`). Here and throughout the cap-one application, a fixed permutation factor is immaterial.

For cap one at `m=4`, `W=Z₁/r²` reduced with r odd squarefree prime to n and `r|Y`, and `X,Y` integral, one also has `r|X`: at each prime dividing r, the negative valuation of `1/Y` must be matched by `1/X`. Hence `XYW` integral. This goes beyond [REFINE §2](../z108/REFINE.md) in the allowed denominator, but **not** in the allowed height: there `r²|gcd(X,Y)` would suffice with *no* height bound. In item 2 only polynomial height of X and Y is needed as long as m is polynomially bounded, since W is determined. For cap one even a polynomial bound on X alone suffices: `r≤X`, and, writing `m/n−1/X=R/Z` in lowest terms, `(RY−Z)(RZ₁−r²Z)=r²Z²` with positive integral factors. Unrestricted height must not be silently inserted into these arguments; compare the growing rational packets of [CAP_TO_ZERO §3](../z84/CAP_TO_ZERO.md) with root dividing both slots but without its squarefreeness, and the unbounded weighted supply of [HSUPPLY §8](../z113/HSUPPLY.md).

## 2. Two affine surfaces and their polynomial curves

Map the normalized row to one of the following surfaces; the coordinates have logarithmic heights `O_A(log H)` and are S-integral in the corresponding case:

    M:  (a,b,c)=(yz,xz,xy),     (a+b+c)²=abc;
    L:  (x,y,P),   P=xyz−xy−x−y,    (x+y)²=P(xy−x−y).               (2)

Both maps are injective on positive rows. For M use `a/(a+b+c)=1/x` and cyclically. For L, `F=xy−x−y>0`, `z=xy/F`, and `x²y²/F=xy+x+y+(x+y)²/F`. The Markoff coordinates are those of [CAP_TO_ES §1](../z82/CAP_TO_ES.md). L relates to the polynomial descent in [CAP_TO_ZERO §3](../z84/CAP_TO_ZERO.md); here no condition on the leading signs of a polynomial over a complex or finite field is available.

On M allow Vieta flips in any variable, e.g. `c↦ab−2(a+b)−c` with product of the two roots `(a+b)²`. On L keep P fixed and flip x or y, e.g. `x↦(P−2)y−P−x` with product `y(y+P)`. Call the following loci special, including their inverse images under **all finite words** of flips:

    M: a coordinate is 0 or 4;
    L: x or y is 0 or 1, or P is 0 or 4.

Every row in (2) avoids all special loci. In M the whole positive part is preserved by each flip, and `a=(a+b+c)²/(bc)>4` there, likewise b,c. In L the inequalities `x,y>1`, `F>0`, `P>4` persist: the new x is positive by the product, the equation gives positive F, and `(x+y)²≥4xy`.

**Polynomial-curve lemma.** Over an algebraically closed field of characteristic different from 2 every nonconstant polynomial curve on either surface is special. If its projective image in the usual `ℙ³` has degree ≤D, already a word of length `≤3D` makes it special in the displayed coordinates.

* M: assume no zero coordinate, order degrees `i≤j≤k`. If `k>j` then `k=i+j` by the equation; the mate of the last coordinate has degree at most `2j−k<k` or is zero. Descend. If `k=j>0` then `i=0`. With constant first coordinate a different from 0,4 the residual conic is a translated nondegenerate binary quadratic equal to a nonzero constant: the quadratic part is `b²+(2−a)bc+c²`, centre `b=c=2a/(a−4)`, value of the full equation (left minus right) there `a³/(a−4)`. Its two linear factors after translation would both have to be constant, impossible.
* L: by symmetry, if just one of x,y is constant, take it to be y. Values 0 or 1 are special; otherwise a root of `(y−1)x−y` does not annihilate `x+y`, impossible. If both x,y are constant, varying P needs `x=y=0`. If P is constant other than 0 or 4, use another translated conic: `x²+(2−P)xy+y²+P(x+y)=0`, centre `x=y=P/(P−4)`, value `P²/(P−4)`. Otherwise for `i=deg y≤j=deg x`, `i>0`, `k=deg P>0`, one has `i+j+k≤2j` and hence `j>i`. The mate of x has degree at most `i+max(i,k)−j<j` or is zero. Descend.

These are polynomial automorphisms; the curve cannot become constant. Set-theoretically each basic special locus is a union of affine lines or parabolas isomorphic to `𝔸¹`, as is immediate by taking the sum and difference in the two free variables at 4, and by substitution at 0 or 1. Thus the image closure of a nonconstant curve as above in affine space is itself isomorphic to `𝔸¹`. Parametrize it by that isomorphism. The maximum degree of the coordinate polynomials is the projective degree of the image (intersect with a general affine hyperplane, or homogenize with this maximum degree: no base point at infinity, degree one onto the image). Reapply the strict sum-of-degrees descent to this parametrization. This proves the word bound, including in positive characteristic.

## 3. Rigidity with a moving family

The special-locus argument and generic marking in the geometric lemma are our replacement for Hu, Hexagon 2612.02171v1 Lemma 3.1 and Proposition 3.2 ([FIBRE §3](../z108/FIBRE.md)), not results asserted by Hu. In contrast to his affine equations, neither whole target has the required rigidity. Positivity matters: M at `a=4` has `(b−c)²+8(b+c)+16=0`, with `≫H^{1/2}` integral points outside the positive locus in the box of size H (take `b−c=8t`, `b+c=−8t²−2`). We work on components meeting positive rows, **not** assuming a fixed positive point stays off the infinite list of bad loci upon reduction.

**A test for rigidity.** Let C be a smooth projective integral curve over an algebraically closed field, z a point, and J an effective divisor away from z. Fix an affine variety and a point b on it through which there is no nonconstant polynomial curve. Then there are only finitely many tuples of functions in `H⁰(C,O(J))` mapping generically to the variety and taking value b at z.

Indeed the tuples form a closed subset of a finite dimensional affine space, by clearing poles in the finitely many equations. If infinite, take a nonconstant irreducible curve of tuples and on its smooth projective model take a point at which some coefficient in a fixed basis has a pole. Use a uniformizer u there. Expand all functions in a local parameter T of C at z. The coefficients of `T^i` are Laurent series in u with orders bounded uniformly below by the least order of a basis coefficient. Some coefficient has negative order: the first polar coefficient of the tuple in u is a nonzero vector of functions, by independence, and its Taylor expansion cannot vanish. The constant terms in T are prescribed. Take

    λ = max { −ord_u(b_i)/i : i>0, b_i a nonzero coefficient of T^i } > 0.

This is attained, and rational. Substitute `T=u^λ t` (adjoin a root of u) and reduce at u. The result is a nonconstant polynomial tuple in t taking value b at zero, satisfying the same equations. Indeed only finitely many coefficients can survive, and reduction respects the polynomial identities coefficientwise. Contradiction.

**Geometric lemma.** Let W be smooth projective integral over ℂ with a morphism `Φ:W→(ℙ¹)^{3j}` birational onto its image, generically a tuple of j rows of (2) (use a fixed one of M,L). Assume its image contains an affine tuple of positive rows as in §2. Let D be the reduced union of the poles of all coordinates, SNC. Then `K_W+D` is pseudo-effective.

Suppose not. By BDPP duality there is a strongly movable curve of negative intersection: use a general smooth complete intersection of sufficiently ample divisors on a smooth projective modification mapping to W. Call the resulting map `f:C→W`. Use a general member meeting the affine open on which Φ has an inverse, with each nonconstant row projection on W still nonconstant on C. For the latter, any nonconstant coordinate gives a nonzero effective fibre divisor on the modification, of strictly positive intersection with the ample classes. Constant rows are fixed on W. The degrees of the coordinate maps to `ℙ¹` on C are fixed by these intersections. Take D₀ at least one and at least their sum. Each nonconstant projected affine row curve has projective degree at most D₀: the degree of the pole divisor bounding a general linear combination is at most that sum. Fix this numerical D₀ **before** choosing the member, and require that no row projection of C be contained in any special locus of word length `≤3D₀`. For a two-dimensional row image of W, each such locus pulls back to a proper closed subset on the affine open; a general member is not contained in any of the finitely many closures. For a curve image, its closure contains a positive row and thus is not special; the nonconstant projection of C has the same image closure. A constant row already equals a positive row.

Spread out W, D, C, f, Φ and the chosen opens over a finitely generated ℤ-algebra and take a good closed fibre over a finite field `𝔽_q` of odd characteristic. We only need the usual finite list of open conditions: smooth projective geometrically integral models, the coordinate and inverse maps on their opens, pole bounds and avoidance of generic containment in D, fixed degrees and intersection, constancy on W of any originally constant rows, and the finite noncontainments just imposed. These persist after shrinking: e.g. for each noncontainment spread out a point certifying it, and use the degree of the pulled back line bundles for the degree conditions. Fix a positive integer m₀ with each coordinate pole divisor bounded by m₀D, also in this reduction. By the word bound of §2 on the reduced C, the generic value of **every nonconstant row** avoids **all** special loci. Otherwise its projected curve, being contained in a transformed special line or parabola, would equal that affine curve after closure and admit a short reducing word, already excluded.

Work over `K=algebraic closure of 𝔽_q(C)`, including for the Hom scheme and rigidity test. Mark the K-point z of the base-changed curve supplied by its generic point. A closed point over `𝔽_q` would not suffice: the countable special loci might cover every `𝔽̄_q`-point. For arbitrarily large a, compose f with the `𝔽_q`-linear `q^a` power Frobenius endomorphism of the finite-field model of W, base changed to K, obtaining `f_a`. Then `f_a*D=q^a f*D` and the pulled-back degrees scale by `q^a`. This Frobenius commutes with Φ and the flips, all defined over `𝔽_q`. Hence `f_a(z)` stays on the inverse open and its nonconstant rows avoid every special locus. We fix the value `f_a(z)` for this a only; it need not equal `f(z)`.

By the dimension bound for the Hom scheme with `z↦f_a(z)` fixed (Kollár, *Rational Curves on Algebraic Varieties*, II.1.2, II.1.7; Riemann–Roch on `f_a* T_W` twisted by `−z`, with H¹ bounding obstructions), its local dimension at `f_a` is at least

    −q^a deg f* K_W − g(C) dim W.

Impose vanishing of the pulled-back equation of D on `J_a=f_a*D`; this costs at most `deg J_a=q^a deg f*D` conditions by restricting the tautological section to this finite scheme (a vector bundle of that rank on the parameter space). The remaining dimension is positive for large a. On a component through `f_a` the new pullbacks of D are exactly `J_a`: the degree is constant, and the marked value lies outside D. Thus there are infinitely many distinct tuples of coordinate functions in `H⁰(C,O(m₀J_a))` at the fixed marked value. Distinct maps give distinct tuples because the maps meet the inverse open at z. Constant rows on W cannot vary. For every other row, §2 and the rigidity test give only finitely many choices. This contradiction proves the geometric lemma. ∎

## 4. Counting, including concentration on moving curves

Here are the details of the transfer from §3 to §1. The minimal marked family and diagonal argument are Hu's §§4–6 (compare [FIBRE §3](../z108/FIBRE.md)). Use the affine surface V of one equation in (2). Let `A_H` denote the affine images of the rows under consideration, each of three coordinate heights at most `C log H` in logarithmic units. Suppose along a sequence `H→∞` that `#A_H ≥ H^η` for some fixed `η>0`; S can vary within §1's limit.

**Marked family.** Consider fixed constructible families over ℚ

    T ⊂ B × V,      B ⊂ V^l,      l≥0,

with fibre dimensions at most d, for which on a subsequence some `b_H∈B∩A_H^l` satisfies `#(T_{b_H}∩A_H)≥H^β` for some `β>0`. Start with l zero. Minimize `(d,e)` lexicographically with `e=dim B`, allowing arbitrary fixed l, subsequences and positive β. Necessarily `d≥1` by the uniform bound on zero-dimensional fibres of a fixed constructible family. By finite stratification, we may assume B smooth pure e, T smooth over B of pure relative dimension d, both locally closed, and membership on T specified by closed equations and `G(b,v)≠0` in the affine coordinates. Indeed stratify into smooth locally closed strata by generic smoothness and Noetherian induction in characteristic zero (stratify images as well), and cover open conditions by finitely many principal opens. One piece retains a power count; minimality prevents a dimension drop. Shrink the exponent if necessary and fix the resulting sequence, b and β.

For j copies of T over B write `W_j° ⊂ B×V^j` for the fibre power; it is smooth pure dimension `e+jd`. For **any** subsets `C_H⊂A_H∩T_{b_H}` of size at least `H^γ` for a fixed `γ>0`, a fixed constructible subset over ℚ of `W_j°` of smaller dimension captures an `o(1)` fraction of `{b_H}×C_H^j`. For `j=0` this is minimality of e. Induct, projecting off the last coordinate. The prefixes with fibre dimension at least d are in a fixed constructible set of dimension `<e+(j−1)d`, handled by induction. Elsewhere any such fibre meets `A_H` in at most `H^{o(1)}` points uniformly on the actual prefixes. Otherwise taking the `l+j−1` marked points as base gives smaller d. This proves the assertion. It will apply even to the congruence cluster selected last.

**Diagonal inequality.** Choose `0<θ<β/6` and then N so large that `c=(N−1)d` satisfies `(c−1)θ>B₀+2`. Consider the finitely many ℚ-components U of `W_N°` meeting the small diagonal and having a rational point whose rows are all positive-row images. Each is geometrically integral: the geometric components of a smooth variety are disjoint, and the component through a rational point is Galois fixed. The diagonal on U is smooth of codimension c, being open and closed in the copy of T on the diagonal.

Take a smooth projective compactification W of U with morphism to the ambient product of projective lines extending the coordinates, resolving the closure and the union D of the coordinate poles (reduced) away from U so D is SNC. By §3, `K_W+D` is pseudo-effective. Blow up the closed diagonal on U, extending this by blowing up its closure on W and resolving away from the blown-up U. Write `π:W′→W`, `D′=(π*D)_red` SNC, and E for the sum of the closures of the exceptional divisors of the blowup over U. Then

    K_{W′}+D′ ≥ π*(K_W+D) + (c−1)E.

Over U this is the smooth-centre formula. At other divisors it is the log-smooth inequality: the pullback of a local logarithmic volume form can have at most a simple pole, and only over D. The inequality is of divisor classes with effective difference.

For affine tuples Q off a fixed lower-dimensional subset of U, lifting to Q′, (V) implies

    (c−1) h_E(Q′) ≤ (B₀+1) log H + O(1)                            (3)

when the rows belong to `A_H`. In detail, the coordinate height sum on W is the height of a big divisor L₀ (birational coordinate map), bounded by `3C(l+N) log H + O(1)`. For any rational `α>0`, `K_W+D+αL₀` is big by pseudo-effectivity, hence has height bounded below off a proper subset (use a section of a multiple, which descends in existence by base change). Apply (V) with `π*L₀` and the same α, with `6αC(l+N)<1`. The remaining effective difference also has height bounded below off its support. The truncated count of D′ is at most `B₀ log H+O(1)` because D′ is set-theoretically the union of the inverse images of coordinate infinities. This equality spreads out away from a fixed finite set of primes; at any other prime outside S every coordinate is integral. In particular there is **no factor N** on the pole count. Remove also the diagonal and the projected proper exceptional sets from (V) and the height estimates; all deletions on the components have dimension `<e+Nd`.

**Cluster.** Take sufficiently many, but a fixed number of, distinct primes in `[H^θ,2^j₀ H^θ]` by Bertrand, with j₀ a sufficiently large constant. At most `B₀/θ` of them are in S. At each row `v∈A_H∩T_{b_H}` the nonzero `G(b_H,v)` of height `O(log H)` can fail to be a unit at only boundedly many. Hence some one prime q outside S is good for at least half the rows. Among those, one congruence class of the three affine coordinates has `≫H^{β−3θ}` rows; take these as `C_H`.

For large H every tuple of N such rows with base `b_H` lies on one of the considered components: both it and the tuple repeating its first row are integral points of the open model `W_N°` at q and have the same reduction. Indeed G is a unit, and all closed equations still hold. The decomposition into open-and-closed ℚ-components spreads out at all but finitely many primes, hence the two tuples belong to the same component. The marked-family assertion provides a tuple avoiding all deletions. Its lift reduces into E, by the blowup of the diagonal on this open model, where all maps and centres have good reduction. Consequently `h_E(Q′)≥log q−O(1)` by effectivity and the integral model local height at q. This contradicts (3) and proves the theorem. ∎

**Sharpness of a support charge.** If the extra primes needed in §1 outside the common S may vary by row, but have product `≤H^δ` per row, the same proof's conclusion becomes `≪_{A,B₀,δ,ε} H^{δ+ε}` just by summing over those products. The unit coefficient of δ cannot generally be reduced. At fixed `n=p≡1 (24)` prime set `X=(p+3)/4`, `Y=(pX+l)/3`, `W=pXY/l` for primes `l≡5 (6)` avoiding `pX` ([REFINE §2](../z108/REFINE.md)). These are positive triples for `4/p`, by `3Y=pX+l`. After scaling, either test in §1 works with common S consisting of the primes of p and with just l added. Primes `H^δ/2<l≤H^δ` give `≫ H^δ/log H` examples for fixed `δ>0`, `A>δ`, by PNT in the fixed class; both tests really need l since `l∤XY`. Here **p is fixed and H tends to infinity**; this is not a prime-density result.

## 5. What can cross the height cutoff?

**At the prescribed p, conditional on (V) and the adapted Hu argument.** The bound actually holds with **arbitrary bounded p-grade**, not just the two copies of p in the doubled budget. In the table of §0 allow `R≤p^A` on all three faces, requiring still `p∤R` on X and S. Write `Z₀` for the p-free part of Z. For any one set of primes T with `∑_{l∈T} log l≤B₀ log p`, include *every* positive ratio w of height `≤p^A`, `w≡−1 mod R`, with

    |v_l(w)| ≤ 2v_l(Z₀)    outside T ∪ {p}.                           (4)

Together these cost `≪_{A,B₀,ε} p^ε`. Indeed the argument for 3 in §1 gives M outside this enlarged set, all heights are still polynomial, and the face and X recover R. This includes any fixed number of copies of p upon enlarging A. If the extra violating primes off T and p have product ≤D₁, `1≤D₁≤p^A`, the bound becomes `≪ D₁ p^ε`. In particular, given `≥p^η` distinct `(face,R,w)` obeying the congruence and polynomial height restrictions, `η>0` fixed, outside *each* such T and p the product of primes violating (4) exceeds `p^{η−ε}` on all but `o(p^η)` of them (`0<ε<η`, take A large enough and use the preceding estimate with ε/2). This last assertion concerns distinct endpoints, not histories or auxiliary factorizations.

Two applications where the input height need not be prescribed:

* In the **unweighted** X problem `[R=4X−p, R|u+v, (u,v)=1, uv|X²]`, count alternating reflection orbits, not vertices. [RAW §14](../z112/RAW.md) and [HSUPPLY §1](../z113/HSUPPLY.md) give a vertex `X≤2p/3` in each, with `p∤X` and `u,v≤X²`. Their `(x,k,u,v)` give §1 item 3 with `X=x, R=k=4x−p, Z=px, w=u/v`, since `uv|X²` and `R|u+v`. This recovers the vertex up to interchange, so there are `p^{o(1)}` such orbits for `p≡1 (4)`.
* For the **`c=1` chart of root linkage** in [CAP_TO_ZERO §1](../z84/CAP_TO_ZERO.md), `p≡1 (4)`, count components under that note's two exchanges, allowing all root-linked vertices there, not only cap-one vertices. By its stopping result every such component meets `p/4<X≤9p/16`. At that vertex `4/p=1/X+1/Y+r²/Z₁` with `X,Y,Z₁` integral and `r|X,Y`. Then `r≤X`, and the identity with `κ=4X−p`,

      (κY−pX)(κZ₁−r²pX) = r²(pX)²,

  has both factors positive integers. All heights are polynomial. Use L since `XY Z₁/r²` is integral. At a counted `(X,Y,W)` there are at most divisor-many choices for `r|gcd(X,Y)`; `Z₁=r²W` and the chart data are then determined up to orientation. Thus there are `p^{o(1)}` components on this chart as well. The argument does not assert squarefreeness of r after the descent.

**Why these bounds do not pay.** For the primary p-weighted supply at `p≡1 (8)`, [HSUPPLY §8](../z113/HSUPPLY.md) chooses a negative prime `q≡3 (4)` at p, `p^i≡−1 mod q` for arbitrarily large odd i. Already at an in-range `q<p` the seed gives the word `p^i` at `X=(p+q)/4`; this uses just one prime outside the p-free budget, but has height `p^i`. Its weighted lowering gives actual doubled words at huge labels, not a simultaneous height and funding bound. At the opposite extreme [OVERFLOW §1 (2)](../z128/OVERFLOW.md) on its large-ℓ branch obtains `w=(X/b)∏v_i^{2d_i}` at short R. A simple change of representation spending p once is

    w′=p∏v_i^{2d_i}/(4b) ≡ w mod R.

At each of the odd correction primes (distinct, different from b), (4) with `T=∅` needs `d_i≤v_{v_i}(X)`; at two one needs `2|X`. Their cap bound does not give these conditions or a polynomial bound for the product. Even if obtained, these are doubled costs; (1) with this ratio would need `2d_i≤v_{v_i}(X)` and `4|X`. The counting theorem applies just as much after non-p-local starts, changes of slot, exchanges of field, or arbitrary resplitting. It prevents power-many distinct low-cost outputs, **not** a single one. I have no argument forcing a paid word or even one in-range doubled word at every hard p.

|Screen|Scope|
|---|---|
|F1 odd squares|No positivity inference from the upper bounds. At a coprime odd square, keeping the input intact, the negative-prime sign used by HSUPPLY is unavailable. No claim against scaling.|
|F2 `8/131,8/241`|The estimates are numerator-uniform upper bounds only. The ratio change uses `4X≡p`, with no spare dyadic digit guaranteed.|
|F3 composite zeros|The count permits composite n and empty sets, including on restricted models at 105 and 4545. No composite-to-prime transfer.|
|F4 restricted primes|No assertion of ★ at 409, López A at 2521 or a split field at 3361; the upper bounds do not require any near-square separation.|

There is no control here of a lower tail on a tied divisor, of residues by parity alone, or of unboundedly many paths into one point. No external priority search in §§1–5.

## 6. Supplement: all supported words, even with no valuation cap

**Theorem B (conditional on BP).** Let `H≥p` and p be any prime `1 mod 4`. Count the following tuples `(m,X,w)` together:

    m,X positive integers,   4|m,   p∤m,   p<mX≤H,
    R/Z = m/p − 1/X    reduced positive,
    w>0 rational,   w≡−1 mod R,   B(w)≤H,   rad B(w) | Z.           (5)

There are `≪_ε H^ε` for every `ε>0`, uniformly in p. The same holds allowing `p|m`: then `R=(m/p)X−1`, `Z=X`, and every prime of X has Jacobi symbol +1 at R (reciprocity; `R≡7 mod 8` when `2|X`), so (5) is impossible. No assertion for other numerator classes or primes `3 mod 4`. The restrictions `4|m, p≡1 (4)` supply `R≡3 (4)`, the dyadic congruences and `χ(−1)=1` in the reciprocity tests; apart from the integrality argument in §8, it is these tests that use `w≡−1 mod R` for the count.

In particular at `m=4` this counts **every** word of polynomial height, supported on Z, on all three faces of §0 with `R≤p^A` for any fixed A (height here also `≤p^A`, enlarge H by a fixed power; on X,S still require `p∤R` for the displayed reduction). Neither root multiplicities nor the primes used in w have to be prescribed. Equivalently for the count, over all `4|m` one may bound R instead of `mX` at a fixed polynomial cost by the table in §7. At unbounded heights the statement is a growth bound, not finiteness. The result complements §5: that count permits a common set of unsupported primes, while (5) dispenses with the exponent bound but requires support on Z.

**All linked packets.** Suppose `m/p=1/X+1/Y+1/W` with X,Y positive integral, W positive rational in lowest terms with denominator D, and `rad D|Y`. Then `w=(RY−Z)/Z=Y/W` is positive and satisfies the congruence. A prime of `RY−Z` not dividing Z cannot divide Y, so it remains in the denominator of `W=ZY/(RY−Z)`, impossible. Thus (5) counts all these packets at polynomial height, with no bound on D's individual exponents, no square requirement, and no condition on the p-divisibilities of X and Y. Bounding just X and Y polynomially and bounding m polynomially suffices. The tuple determines the packet by (1). For a **fixed** cap E on a square denominator (`D=r²`, `v_l(r)≤E` at every prime l), polynomial bounds on X and m suffice, with no bound needed on Y. Indeed, writing `w=(RY−Z)/Z`, at any `l^a∥Z` with `b=v_l(RY−Z)>a` one has `v_l(Y)=a` and `v_l(W)=2a−b≥−2E`. Thus `B(w)|Z^{1+2E}` and (1) determines Y. This last assertion needs the cap; the preceding count (5) does not. In particular at `m=4` the integral case gives `f₃(4,p)≪_ε p^ε` for these primes: put the smallest slot first so `X≤3p/4`, and use `E=0`. This special case is already covered under Hu's hypotheses; no priority claim.

**Input BP.** [Barreto–Price, *Concentration of rational points, Hypothesis K, and the weak Manin conjecture*, Hexagon 2612.02325v1](https://hexagonmath.org/pdf/2612.02325v1), pp. 1–3, Corollary 1.4 and §2 Lemma 2.3. We assume their statement under just the **empty-boundary** version of rational (V) over ℚ, i.e. `h_K≤η h_L+O(1)` off a proper closed set on each smooth projective geometrically integral variety with L big, for each positive rational η. No independent audit of their proof or of the external Vojta input. For an affine closed V in fixed ambient dimension and of bounded degree, and **any subset** of its integral points, their bound for those of sup norm ≤P is `≪_ε P^ε` if every geometrically integral closed subvariety over ℚ whose **smooth locus** meets the subset has nonpositive log Fujita threshold (positive part zero). Uniform in the defining coefficients; constants may depend on the degree and dimension bounds. It suffices that on a projective resolution of the closure with reduced SNC boundary at infinity, `K+boundary` be pseudo-effective. Points qualify automatically. For a curve the only exception is a polynomial curve: its smooth completion has genus zero and one geometric point over infinity, so its affine normalization is `𝔸¹` over ℚ. A smooth rational point thus has a rational parameter. What matters for the local test is that the **polynomials** have rational coefficients; the calculation itself works at any `ℂ_p` preimage. BP also gives an alternative route to §1 once its hypotheses on subvarieties are verified: clear one common S-supported denominator, of which there are subpower many by §1, and use the uniformity on dilates. The proof of Theorem B is independent of §§2–4.

## 7. A single surface and three local tests

Write `x=mX/p>1`. For `p∤m` the full reduced table is

    face    original X     R                 Z        x−1
    X       X, p∤X         mX−p              pX       R/p
    S       pT             mT−1, p∤R         pT       R
    Y       pT             (mT−1)/p          T        pR    (p|mT−1).

In particular `R≡3 mod 4` in each row. Write `χ=(·/p)` on p-units and `e=v_p(w)`. The three necessary tests from `w≡−1 mod R` are

    X: χ((mX)^e p^(−e) w)=−1;
    S: e odd, χ(R)=−1, p∤T;
    Y: e=0, χ(w)=−1.                                                (6)

Indeed every odd prime l of X in the first row satisfies `(l/R)=(−R/l)=(p/l)=χ(l)` by reciprocity. Likewise for l dividing T in Y since `pR≡−1 mod l`. At 2 if present, `R≡−p mod 8` in either case. In S every prime of T has symbol +1 by the same calculation with 1 replacing p. In X,S the p-letter itself contributes `(p/R)=χ(R)`, which in X equals `χ(mX)`. This proves (6), including the exclusion of `p|T` in S since `χ(−1)=1`. No symbol modulo p is taken on R in Y.

Fix an arbitrary integer `d≥1`. With rational w as in (5) take

    J=x^d w,    L=x^d/w,    G=(J+1)/(x−1),
    V_d:  ((x−1)G−1)L=x^{2d}                                       (7)

in three coordinates `x,G,L` (G is the coordinate called B at `25c551dd9`, as used in [SHELTER §2](SHELTER.md) at `14ddd1f90`). V_d is geometrically integral by primitivity and linearity in L. Its log threshold is zero: on any log resolution of the projective closure use the rational two-form

    ω = dlog(x−1) ∧ dlog J = dx ∧ dG / J.

It is nonzero since x,G are birational coordinates. The first expression gives pole order at most one at any divisor (the two possible uniformizer logarithms wedge to zero). At a divisor centred in the affine surface with J a unit, the second is regular. Otherwise `JL=x^{2d}` gives positive order of x; use `ω=x/(x−1) dlog x ∧ dlog J` to see regularity. Thus `K+boundary` has a nonzero section. This argument also treats all divisors over affine singularities.

**Polynomial curves cannot meet the points (5) at smooth points of the curve.** Otherwise use the rational parameter from BP to write the coordinates as polynomials over ℚ, and let t be the parameter of such a point. The polynomial x cannot be constant: its value is `>1`, and (7) would force J,L,G all constant. Nor is J constant: if so it would be −1 by evaluation at a root of `x−1`, contradicting positivity. Put `A=x−1`. At every geometric zero of J one has `x=0`, hence `A=G=−1` as `J=AG−1`. This also excludes constant G by positivity. We use the following strengthened local calculation of [SWITCH §2](../z87/SWITCH.md), proved below:

* At `|J(t)|_p≤1` both A and G have integral values at p; if `<1` they both reduce to −1.
* At `|J(t)|_p>1` one has `log|A(t)|_p/deg A=log|J(t)|_p/deg J`. If `h=deg J/deg A` is integral, `J(t)/A(t)^h` reduces to `±1` modulo p.

In X the pole of `A=R/p` has order one in p, so `|J(t)|_p>1` by the first bullet (in particular `e≥d` is impossible). The second gives `h=d−e` a positive integer. As `x/A≡1 mod p`, the unit `J(t)/x(t)^h=(mX)^e p^(−e) w` reduces to `±1`, contrary to (6). In S orient w with `e>0`, replacing it by its inverse if necessary **on the polynomial curve**: interchange J and L, and the corresponding G is polynomial since `1+L=1−x^{2d}+L(J+1)`. The preceding nonconstancy and root argument applies anew. Then `|J(t)|_p<1`, so `A(t)≡−1`, contrary to `p∤mT`. In Y one has `A(t)≡0`, `x(t)≡1`, and `J(t)` a unit by (6). Thus G is integral at p and `w≡J(t)≡−1`, again impossible. This excludes every positive-threshold curve required by BP.

**Local calculation.** Work over `ℂ_p` with the usual p-adic absolute value. For each root of J grow a closed disk centred there to the unique radius where the Gauss norm of J reaches one. The norm on a disk of centre c and radius ρ is

    ‖f‖ = |lc(f)| ∏_{α:f(α)=0} max(ρ,|c−α|)

with multiplicities, equivalently the maximum of the coefficient norms of `f(c+T)` weighted by the corresponding powers of ρ. It is multiplicative. The distinct disks are disjoint: nested disks with a root inside the smaller cannot both have norm one at different radii. They cover `|J|≤1`, by taking a closest root; the disk about that root through the point has norm equal to the point value in absolute value. This also shows that `|J|<1` lies in the strict interior in radius around some root. On each disk `‖A‖,‖G‖≥1` by evaluation at the centre, and their product is at most one by `AG=1+J`. Hence both have norm one, and strictly inside the radius both reduce to their centre values −1. All roots of A and G lie in the union since J is −1 there.

Grow these disks, merging at contacts, up to a single disk containing them all. On the finite tree so formed the function

    log ‖A‖/deg A − log ‖J‖/deg J

is zero on the initial disks and piecewise linear in log radius. Its slope on each segment is the difference of the fractions of all roots inside, by the norm formula. At a merger the outgoing slope is the sum of incoming slopes; at the top the outgoing slope is zero. It vanishes identically by the maximum and minimum principle on this tree: a strict positive maximum or negative minimum would propagate along all branches to a leaf. In particular **each initial disk contains the same fraction of roots** of A as of J (also immediate for a single disk). For t outside the union, evaluating the product formula for the polynomials gives the claimed equality of normalized logs: inside each disk all distances from t are equal, and `log|lc(A)|/deg A=log|lc(J)|/deg J` by the identity at large radius.

For integral h, match every root of A, repeated h times, to the roots of J in the same disk. For each matched pair α,β the quotient `(t−α)/(t−β)` reduces to 1, since t is outside that disk. Thus `J(t)/A(t)^h` reduces to `lc(J)/lc(A)^h`. The latter rational number is **exactly** `±1`: for `a=deg A, j=deg J`, the resultant taken both ways gives

    lc(A)^j (−1)^a = (−1)^{aj} lc(J)^a (−1)^j

because `J=−1` at zeros of A and `A=−1` at zeros of J. This proves the strengthening used in X. ∎

## 8. Removing the exponent cutoff

For `0<ε<1` choose a fixed integer `d>3/ε`. At a tuple (5) let S contain p and precisely the other primes l where `|v_l(w)|>d v_l(Z)`. Their product off p is at most `H^{1/d}` by the bound on `B(w)` and the support hypothesis. There are at most `H^{1/d}` choices of this set, including the empty extra support. This cutoff argument was suggested by the director.

All coordinates of (7) are S-integral. Indeed away from p one has `v_l(x)≥v_l(Z)` by the table, so J and L are integral outside S. If l outside S divides `x−1`, its valuation there equals that in R. Then w is an l-unit since `(R,Z)=1` and `rad B(w)|Z`. Thus `w≡−1 mod R` gives `J+1≡0` through the entire prime power since `x≡1` there, so G is integral there too. The heights of the three coordinates are `≤H^{C_d}` for some fixed `C_d` by (5); the least common denominator Q of their reduced expressions is also at most `H^{O_d(1)}`. For each S there are `H^{o(1)}` possible Q uniformly: for fixed `σ>0` upper-bound the count up to `H^{C′}` by

    H^{C′σ} ∏_{l∈S}(1−l^(−σ))^(−1).

For `0<σ<1` the product has log `O_σ((log H)^{1−σ})` since `#S≪log H`. Take σ arbitrarily small at fixed d.

Apply BP to the integral dilates `Q(x,G,L)` at each S,Q on the corresponding dilate of (7), of degree `max(3,2d)`. This is a linear change extending to projective space and preserving the hyperplane at infinity, hence it preserves the thresholds, the smooth-locus tests and the degree bound. All the required thresholds vanish by §7, for points, curves, and the surface. The box is polynomial in H with degree depending only on d, so BP gives `≪_{d,ε} H^{ε/3}` points per S,Q. Recover `w=J/x^d`. At the same point the integral product `mX=px` admits `H^{o(1)}` splittings by the divisor bound. This proves (5) with the claimed `H^ε`, **over all m together**. ∎

**Why local restrictions matter.** It would be false simply to replace `xyz` in §1 L by `(xy)²z`. Take the polynomial example of [SWITCH §7](../z87/SWITCH.md), normalized here to reciprocal sum 1. Put

    D=1+3t²,   a,b=D(D+6) ± 6t(D+2),    ab=D⁴+48,
    x=D(D+6)a/24,   y=D(D+6)b/24,   z=(D⁴+48)/D⁴.

The sum and product identities follow by expansion. Both x,y are positive (use the sum and product of a,b), and `x,y,(xy)²z` are S-integers for every integer t with the fixed set `S={2,3}`. For positive t the images are distinct since z decreases, and their heights are `O((1+t)^8)`, contradicting a subpower bound for that larger set. This is not a counterexample to (5): the enlarged S-integral hypothesis alone does not impose (6). In particular one cannot discard the polynomial curves by simply extending the positive-real argument of §2.

**Screens.** The supplement is an upper bound. The prime sign in (6) does not give a lower bound at odd squares, 4545, or any of the restricted zeros. Even the numerator-eight case works as an upper bound at 241; 131 is outside the prime class. No prescribed modulus is forced, and (5) still demands *support*, not just a small-height representative. The target `B(w)|Z` at one prime and one actual row remains open.
