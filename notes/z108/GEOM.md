## §0

Result: At a fixed odd prime p≥5, ES(p) is equivalent to positive-rate real boundary approximation on one log Calabi–Yau surface by positive ℤ[1/p]-points in a specified p-adic sector, along a prescribed sequence of pole orders; the converse rigidifies even slowly moving targets.  Label: CONDITIONAL on rational-point truncated Vojta as specified in §3 (elementary in the fixed rational, exponent >1/2 version).
Scope: A bidirectional reduction and gap theorem, not an existence proof for the approximants. Also works as a test for 8/p, including its failures. No general strong approximation claim.
Review: none
Triage: TARGET
STATUS delta: none

# GEOM — approximation to the open edges, not to the vertices

## 1. Statement

Fix **h=4 or 8**, prime **p≥5**, throughout. Write E(h,p) for `h/p=1/X+1/Y+1/Z` in positive integers. Consider one fixed affine surface in the positive octant

    u_i ∈ ℤ[1/p],   t_i = 1/u_i,   t₁+t₂+t₃=h.

The `u`, **not** the shares `t`, are to be integral outside p. For `P=p^j` impose the following sector and height:

* `v_p(t_i)∈{0,j}` with both values occurring; the sum of the terms of valuation j has valuation **exactly j** (`v_p(p)=1`).
* `max u_i ≤ P^{1+o(1)}` in the real embedding.

For coprime positive integers a,b put `q(a,b)=(ha/(a+b),hb/(a+b),0)`; permit permutations. Distance is the ordinary max norm on the share simplex. Consider:

**A.** For infinitely many integers `L→∞`, at pole order **`j=1+(hL)!`**, there is a point in the sector and height above with

    dist(t,q(a,b)) ≤ P^{-δ},      1≤a,b≤L,                     (1)

for some fixed `δ>0`. Both a and b may vary. There is no prescribed congruence on the *values* of the approximants away from p.

**B.** For some sequence `j→∞` with `j→1` in `ℤ̂`, there are such points approaching a **fixed real algebraic** open-edge point at some positive power rate `O(P^{-δ})`. Here `j→1` means eventually `j≡1 (mod M)` for **each** fixed M; in particular this is not just p-adic convergence.

**Theorem.** Relative to §3, **E(h,p) ⇔ A ⇔ B**. In A one may replace the displayed factorial orders by arbitrary `j=j(L)→∞` with **`lcm(1,…,hL) | j−1`** (only the individual order divisibilities are used). For the reverse implication with fixed rational targets and `δ>1/2`, no Vojta assumption is needed; the same holds in A for `δ>1/2` even with the targets moving. Thus one may also take `δ=2/3` and obtain an elementary equivalence for A or the rational-target version of B. In either A or B every such sequence eventually consists of the elementary lifts in §2 from the **finite** set of solutions at p. In particular:

* Every successful target is eventually from a fixed finite set of rational points (for A this is a conclusion about the actual `q(a,b)` in (1)). The rate then equals `Θ(P^{-1})`. Conversely each solution supplies a target with that rate along **every** sequence `j→∞, j→1` in `ℤ̂`.
* Even at a soluble p, along these sequences the possible positive-rate limit points do **not** fill an interval of the edge. For each fixed algebraic point not on the finite list the distance is eventually `>P^{-δ}` for every fixed `δ>0`, in the stated height regime. At a hypothetical ES failure the forbidden set includes the **entire moving net** of A.

This is a restricted approximation spectrum, not ordinary density off S or a rephrasing of nonemptiness at pole order 1. The input of the difficult direction may use points at astronomically large orders, unrelated to one another, arbitrarily small positive exponent, and (A) no fixed target. The estimate forcing them onto a curve or relative curve uses a boundary blowup with log discrepancy gain 1. §5 tests why the order and rate questions matter. Compare `GEOMETRY_ES.md` §§2,4, `notes/z84/GEOM_LATTICE.md` §2 for the underlying surface and integer identities.

## 2. Elementary transfer and the p-adic normalization

Every solution at p has either one or two original denominators divisible by p (clear fractions, and `h>3`). We give the formulas for general h as here.

**Two multiples of p (Type II).** Write the solution as `(X,pa,pb)` with `p∤X`. Then `p/X=h−1/a−1/b` and, putting `M=ha−1`,

    D=MX−ap>0,     Db=aX.

In fact `p∤ab`: write `a=g r, b=g s` with `(r,s)=1`. Then `X(grsh−r−s)=pgrs`, so `rs|X` (reduce the equation modulo r and s). Writing `X=e rs` gives `e(grsh−r−s)=pg`; since `p∤e`, `e|g`, say `g=e f`. Thus `f(hX−p)=r+s≤X+1`, `X≤(p+1)/(h−1)` and `f≤X+1<p`. Therefore `p∤D M` as well. Since `(D,p)=1`, multiplying `aX` by M shows `D|a²`. The lift is

    u₁=X_P/P,   u₂=a,   u₃=b_P,
    X_P=(aP+D)/M,        b_P=(a²P/D+a)/M.                   (2)

For `P=p^j≡p mod M` these `X_P,b_P` are integers, p-units by the constant terms; their values are positive for every positive P. This is a one-pole sequence towards `(h−1/a,1/a,0)`.

**One multiple of p (Type I).** Write `(X,Y,pz)` with `p∤XY`. Then `hz−1=p k`, `k>0`, so `p∤z`; writing `X=g b, Y=g a`, `(a,b)=1`, gives `kgab=z(a+b)`. Thus

    z=eab,      k | a+b,      g=e d,     d=(a+b)/k,
    u₁=e_P d b/P,   u₂=e_P d a/P,    u₃=(kP+1)/h,
    e_P=(kP+1)/(hab).                                        (3)

Here `p∤abed`; the lift works for `P≡p mod hab`. Its edge is `q(a,b)`.

We need **`p∤k`**; otherwise the sum of the two small p-adic shares would have excessive valuation. Here is a descent. Put `m=hebd−p`, `M=hed`, `D=hed²`. From `k m=he b²+1` and `m(h e a d−p)=p²+D`, m is positive and divides `p²+D`. If `p|k`, then `p|m²+D` since `m≡Mb mod p`. Also `p+m=Mb`, so `(p,m)=1` and both are units mod M. Thus the positive pair `x=p,y=m` satisfies

    x²+y²+D = Cxy,     x+y≡0 mod M,    C∈ℤ,   C≡−2 mod M.

Indeed each of x,y divides the left, and `D≡0 mod M`. Here `C>2`. Replace the larger coordinate `y≥x` by `Cx−y=(x²+D)/y` whenever this decreases it, reordering as needed. Positivity, the equation and congruence persist. At a minimum `y²−x²≤D`. Since `x+y≥M`, `y−x≤D/M=d`, `x≥(he−1)d/2`. Hence

    0<C−2=((y−x)²+D)/(xy) ≤ 4(he+1)/(he−1)² < 4.

But `4|M` forces `4|C−2`, impossible. Thus (3) is in the asserted sector. This proof needs the prime p as initial input, not a tacit assertion that arbitrary prime-power rows have no cancellation.

Both lifts have `max u_i=O(P)` and converge at rate `Θ(1/P)` (look at the third share). Their moduli are p-units, so `j→1` gives the needed congruences by the multiplicative order of p. There are finitely many starting solutions: sort the denominators and successively bound the next by the number of terms remaining divided by the positive remainder.

**Elementary reverse tests.** Order the target so its third coordinate vanishes. The other shares are `≫1/L` in A and `≫1` in B. Pass to subsequences fixing the pole pattern. Each order-zero share is the reciprocal of an integer. In the one-pole case the pole cannot be at the vanishing share since two integer reciprocals total at most 2. Take it first. Then `u₂=a'` is integral, `a'≪L` in A and bounded in B. In A the reciprocal must equal the second target coordinate exactly (otherwise distance `≫1/L²`). Thus `ha'−1` is the ratio of the first to the second target coordinate and `ha'−1≤L`. In B take a constant subsequence. The identity (2) now follows at P by the same `D|a'²` computation with `p∤X_P a' b_P` from the sector; it gives `p∤M`. The order of p mod M divides `j−1` eventually (in B M is fixed). Specializing (2) to p gives positive integers; the formulas for **both** `X_p` and `b_p` use only that congruence, not division by D modulo M.

With two poles the remaining integer `z` satisfies `P | hz−1`, hence must be at the vanishing share for large indices. Then `hz−1=Pk`, `p∤k` by the sector. Exactly as in (3) at P, the ratio of the first two shares in lowest terms is `a':b'`, with `a'b'|z`, `k|a'+b'`, `p∤a'b'`. **Once this ratio equals the target ratio**, it specializes: the order of p mod `ha'b'` divides `j−1` eventually. Indeed in A use `lcm(ha',hb')=ha'b'`, and each separate order is at most `hL`; in B use fixedness. Thus `hab|k p+1` for the target pair, giving a positive solution at p by (3). In particular no specialization at an arbitrary value of a Laurent parameter, which might have uncontrolled p-denominator, is required.

For `δ>1/2` and rational targets the needed ratio equality follows by spacing. In A `a'/b'≍a/b` and both directions are `O(L)`, so `a',b'≤P^{1/2+o(1)}` from `z≤P^{1+o(1)}`. Distinct ratios differ by at least `1/(b b')`, whereas (1) gives `O(L²P^{-δ})`; in B use a constant in place of L. The next two sections remove this exponent restriction.

## 3. Blow up the target, including when it moves

**Only nonclassical input.** Use the rational-point truncated Vojta inequality stated in X. Hu, Hexagon [2612.02171v1](https://hexagonmath.org/2612.02171v1), Thm 2.1 (citing OpenAI family 383 Thm A): on a smooth projective geometrically integral variety over ℚ, reduced SNC divisor D, big line bundle H, for each rational `ε>0`, outside a proper closed subset,

    h_{K+D} ≤ N^{(1)}(D) + ε h_H + O(1).                       (4)

The count charges `log ℓ` once for reduction to D outside a fixed bad set. See Sutherland, *Vojta’s conjecture and strong Bombieri–Lang: verification status*, archived by the parent as `D/news/mitvojta` (eight positive checks and comparator mismatch on auxiliary proof constants; no Lean replay or mathematical audit here). Treat (4) as an explicit hypothesis. We do **not** use Hu's upper bound or his geometric positivity assertion. Classical background: height machine and Northcott, resolution of singularities and of pairs in characteristic zero, generic smoothness, Stein factorization, Riemann–Roch on curves and properness. Heights below are logarithmic.

Use the model `X=Bl_{V₁,V₂,V₃} ℙ²` of `GEOMETRY_ES.md` §2.2, with homogeneous coordinates `s_i`, `σ=Σs_i`, `V_i={s_i=σ=0}`, boundary D the strict transforms of `s_i=0`. Thus `t_i=h s_i/σ`, `u_i=σ/(h s_i)`; each `u_i` extends as a morphism to ℙ¹ whose pole divisor is the corresponding strict transform. In particular D is SNC and `K_X+D∼0`. Away from finitely many primes including p the sequence avoids D upon reduction, because each `u_i` is integral there. On any proper model mapping to X we use **only** the reduced inverse image of D as boundary; after spreading the maps out this still costs `O(1)` in (4). The fixed prime p is allowed this bounded cost regardless of depth.

On X the height of the points for any ample bundle is `≍log P`: one u-coordinate has reduced denominator P, each has numerator `≤P^{2+o(1)}`, and the map to X from the affine coordinates is rational on this positive open. Equivalently embed the blowup using the plane and its three pencils. The same height upper bound holds on a fixed birational lift over its isomorphism locus, by bounded-degree rational formulas. The lower bound persists by functoriality. Write `H₀=log P`.

For B, blow up the open-edge target (all conjugates as one reduced closed centre) in X. It lies on exactly one component of D, not at a crossing. For A with varying ratios take `X×ℙ¹` with the last coordinate parametrizing the third edge by `a:b↦q(a,b)` (extended to the strict transform, isomorphic to ℙ¹). Blow up the graph of this map. Use the same construction as B if a ratio is fixed. The graph lies in `D₃×ℙ¹` and crosses the other boundary components transversely at the two vertices. In local coordinates there one can take the equations of D₃ and of the other component plus the difference between the edge parameter and the last coordinate: the centre is cut by the first and third, the boundary by the first and second. All blowups thus have SNC reduced total boundary. In each case the codimension is two, the generic boundary multiplicity one, and with exceptional divisor E

    K'+D' ∼ E                 (fixed),
    K'+D' ∼ E + pr₂* K_{ℙ¹} (moving).

The archimedean local height of E is at least `δ H₀−O(1)` by (1) or B (local generators at the graph are the vanishing coordinate and displacement along the edge). Uniformity up to the vertices follows from the same generators on the affine share chart, the compact real segment and smooth blowup. Other local heights of this effective divisor are bounded below in total by `−O(1)` with fixed choices. In A the subtracted base height is `≤2 log L=o(H₀)`. The points lift outside E, so (4) with sufficiently small ε forces containment in a **fixed proper closed subset**. This gains a codimension without a pre-existing tuple of points on a common fibre.

## 4. Relative curves cannot fake the contact

Suppose infinitely many two-pole rows evade the ratio equality of §2 (including every row if the target is irrational). Use such a subsequence in §3. Choose an irreducible closed locus of minimal dimension supporting an infinite subsequence, dense there and still infinite after deleting any proper closed subset. It is geometrically integral since it has dense rational points. Work with its image in X or `X×ℙ¹`; the blowup is an isomorphism off the boundary. In the fixed case this is a curve. In the varying case with distinct ratios it dominates ℙ¹ and is a surface: a generically finite map of curves would give height `O(log L+1)` on the normalization, impossible. Take a smooth projective resolution W making the reduced inverse image `D_W` of D SNC. Rational points lift on a dense open, and the same height and count bounds apply.

In the varying case, after Stein factorization W maps to a smooth projective curve B finite over ℙ¹. Its smooth generic fibre over `K=ℚ(B)` is geometrically integral; write `b_i` for the rational base points, with ample height `O(log L+1)`. For a fixed target read B as a point and `K=ℚ`. The geometric generic fibre has genus g and r distinct boundary points. Then

    2g−2+r ≤ 0.                                                 (5)

Indeed otherwise `K_W+D_W` has positive degree on the generic fibre (adjunction; horizontal boundary generically reduced in characteristic zero). For an ample H some fixed `m(K_W+D_W)−H` has a nonzero section there by Riemann–Roch. Extend as a rational section on W, clearing its vertical poles by adding a pullback of a fixed effective divisor on B. Outside its zero set this gives `m h_{K_W+D_W} ≥ h_H−o(H₀)−O(1)`, impossible by (4) on W and density. For B a point the same argument just uses positive degree on W.

There are **two distinct** boundary images generically. Over the reals the points approach the graph target; over ℚ_p they approach the opposite vertex `v=(0,0,h)` since `v_p(t₁)=v_p(t₂)=j`. For a fixed target the closed image contains both points by compactness, so (5) forces exactly two geometric boundary points, one over each. The vertex is rational; the other image and both preimages must therefore be rational too. For a varying target consider the closed image of W in `B×X`. If it did not contain one of the two sections, some defining polynomial in projective charts would be nonzero on that section generically. Evaluated at `b_i` and the section it is a nonzero rational of height `O(log L+1)` (choose normalized coordinates, in X use the affine share chart). Yet it vanishes at the actual point. By polynomial subtraction at the real or p-adic place its absolute value on the section is at most `exp(O(log L+1))` times `P^{-δ}` or `P^{-1}`, respectively. This contradicts the rational height lower bound for a nonzero value. Hence both sections are present generically. Again (5) gives one rational preimage over K for each. This also explains why the two limits cannot be taken on unrelated curves.

Consequently the generic fibre is ℙ¹ with exactly these two punctures. Choose a K-coordinate T with zero at the open-edge preimage and pole at the vertex preimage. After shrinking the base, the rational coordinate and inverse work on the family (spread out the generic isomorphism); all coefficient identities below specialize off finitely many base points. The u-coordinates are regular off the two punctures, with the displayed limits, hence

    u₁=f(T),     u₂=g(T),       u₃=w(T)=1/h+Σ_{s=l}^r c_s T^{-s},   (6)

where f,g are nonconstant polynomials, `1≤l≤r`, `c_l c_r≠0`. Here r is reused for the pole order at zero. All specialized coefficients have logarithmic height `o(H₀)`; degrees and nonzero leading terms persist. We now use both heights, not just the limiting images.

* Since `v_p(f(T_i))=v_p(g(T_i))=−j`, the p-adic absolute value of `T_i` grows at least as a positive power of P; thus the leading terms dominate there. Both degrees equal some d and `log |T_i|_p=(1/d+o(1))H₀`. By `v_p(hw(T_i)−1)=j` the **lowest** exponent l equals d.
* At every finite `ℓ≠p`, integrality of f and w bounds `|T_i|_ℓ` and `|1/T_i|_ℓ` by the maximum of 1 and the absolute values of the coefficients divided by the leading coefficient (include the inverse leading coefficient), using the two polynomial equations for T and `1/T`. Summing the log bounds costs `o(H₀)` since all coefficients have that height. By the product formula `log |T_i|_∞=−(1/d+o(1))H₀`. At the real place the **highest** exponent r dominates in w. The upper height in §1 gives `r≤d`. Without it the lowest-degree argument alone would not justify equality.

Thus `l=r=d`. Write `w=(1+C T^d)/(h C T^d)`. At each specialization `v_p(C)+d v_p(T_i)=−j`. Here `T_i` is rational, not just algebraic, and `j≡1 mod d` eventually. Consequently `1+C T^d` is irreducible over ℚ: all its roots have p-valuation `−v_p(C)/d` of reduced denominator d, so a rational factor has degree divisible by d. This is where the pole-order phase enters the geometric argument before the separate multiplicative orders in §2.

Finally the identity in the **whole specialized polynomial ring**, not just at `T_i`, is

    h f g = (f+g)(1+C T^d).

Writing `f=F A, g=F B` with coprime A,B gives `h F A B=(A+B)(1+C T^d)`, whence `AB|1+C T^d`. A and B have equal degree. Irreducibility forces both constant. Thus the ratio of the shares equals the target ratio exactly, contradicting the chosen subsequence. This proves the theorem, including eventual rigidity. The proof does not assume a uniform exceptional set as the targets move: it uses (4) on two **fixed** varieties successively.

## 5. Trying to force the approximants

**Phase mismatch is real.** At `h=8`, `p=131` and `241` both fail E (also `11,17`; exact finite replay below). Yet `p³≡−1 mod 7` for both. Take (2) with `a=D=1`, `M=7`, `X_P=b_P=(P+1)/7`. These points meet every geometric and p-adic condition at rate `Θ(P^{-1})` to the *same* edge point `(7,1,0)`, for **every** `j≡3 mod 6`. This even allows j tending to 1 in `ℤ_p` (CRT). It is the profinite condition, including the prime 3, that kills this family.

**A genuine fixed-p supply with the wrong height of target.** For any `M≥1` one can even prescribe `j≡1 mod M`, at the cost of allowing an uncontrolled moving edge point. Here is a construction for `p≥11`, both h, using just Dirichlet and quadratic reciprocity. Choose a prime `ℓ≡−1 mod h`, also `≡−1` at each odd prime dividing M other than p, and at p choose its nonzero residue different from `±1` so that `(p/ℓ)=−1`. This is possible since the sign from ℓ mod 4 is fixed and there are at least five residues of each character sign. Then `s=(ℓ−1)/2` is odd and coprime to M; CRT gives arbitrarily large `j≡s mod 2s`, `j≡1 mod M`. By Euler, `P≡−1 mod ℓ`. With `a=D=(ℓ+1)/h`, use (2), where its modulus is now ℓ. Thus

    u₁=a(P+1)/(ℓP),    u₂=a,    u₃=a(P+1)/ℓ.

All units are as required; the edge point has ratio `ℓ:1`. These are primitive at order j. This works even at 8/131 and 8/241. In particular with `M=(hL)!` and j chosen sufficiently large, one can bound ℓ by **any prescribed function tending to infinity of j**, keeping rate `O(P^{-1})`. But `s>1` for `ℓ≥7`, coprime to `(hL)!`, forces `ℓ>L`. Take `ℓ≥7` throughout. Thus merely replacing the net by a target of height `P^{o(1)}` with `j→1` profinitely is false as a sufficient principle. At large j the points can crowd near a vertex. The discrepancy for blowing up a boundary crossing with reduced inverse image is **zero**, not one. This construction therefore does not force the critical contacts; for instance it never covers the factorial net in A for h=8.

**Sterile fibres.** On the Type II fibre `Y_{n,c}:4abc d=a+b+nc` one cannot use only S-integral approximation with unrestricted residue phase. At `c=1,n=409`, take `ℓ=7` (`409≡3 mod 7`, `409³≡−1 mod 7`), `a=D=2` in (2). The solution is of the (★) form at `P=409^j`, with letters `1,(P+1)/7,2` for `j≡3 mod 6`. But there is no (★) point at 409. Even without restricting to `c=1`, for `n=c²+1` and even c the designated fibre is sterile (`notes/z76/DISPROOF_DEEP.md` §1). For `c=4,n=17` these same letters at `j≡3 mod 6` still work at height `17^j` on **another** fibre (`17≡3 mod 7`). The theorem asks for neither a universal fixed-fibre point nor a fixed-fibre projection from an arbitrary lift.

**Hu comparison.** On scaling by h, `h u_i` have reciprocal sum 1, denominator support `{p}`, heights `O(log P)`. Hu §2 Thm 2.2, if correct, supplies `O_ε(P^ε)` points up to this height (also if support weight `≤B log P` rather than `log p`). It does not force one at a specified order or even prohibit one per order. The theorem here instead gives an eventual **constant** number in the specified shrinking moving net with a **fixed** p. More precisely, for fixed `0<δ<1` and e.g. ceiling `max u_i≤P log P`, the rows in A at each sufficiently large L are exactly the lifts (2),(3), including permutations. The inclusion from the theorem follows by choosing a countersequence; the reverse inclusion uses §2. Distinct polynomial formulas for the three coordinates `P u_i` eventually give distinct rows, since two such vector polynomials agreeing infinitely often coincide (the coordinates can be quadratic). This is not a uniform-in-p count or an effective threshold. Hu controls an **upper** tail with a moving set of primes. Here the missing lower-tail statement can be posed on one fixed S-surface, but infinitude of its S-integral points, even along prescribed congruences of pole depth, is too weak.

## 6. A second height test on the lag

For the two-pole rows of §2 approaching a **rational** ratio `a:b` (fixed or as in A) but not equal to it, write `z=e a'b'`, `h z=kP+1`, `p∤k`, so `k=P^{o(1)}` by the height ceiling. Set `H=h/4`, `U=ab'+ba'`, `V=ab'−ba'≠0`. The integer relation

    S=H e U² = R + C,      R=ab kP,      C=ab + H e V²           (7)

links a p-power, a square and a small error. Here `|V|/U≤P^{-δ+o(1)}` and `ab=P^{o(1)}`. For `0<δ≤1/2` one has `S=P^{1+o(1)}`, `C≤P^{1−2δ+o(1)}`, `e≤P^{1−2δ+o(1)}`. The last bound uses **nonzero** lag. This is a more direct route than (4) at higher rates:

* Ordinary integer abc implies no such sequence for `δ>1/3` (using spacing above 1/2). Indeed put `G=gcd(R,C)`, use `rad(S)≤H e U≤P^{1−δ+o(1)}`, `rad(R)≤ab k p=P^{o(1)}`, `rad(C/G)≤C/G` on the primitive sum. It gives `(S/G)^{1−ε}≪P^{2−3δ+o(1)}/G`, impossible for small enough ε. This uses only the integer abc input as in `notes/z99/LIT_UPDATE.md` §1, not a varying-coefficient abc conjecture.
* **Family 385 test, conditional on its manuscript only.** In [openai/math at d8a83e95](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676), `Absolute-spectral-height-inequalities…/build/main.tex:663–858` Thm E permits rational or algebraic marks but charges the weighted heights of all rational targets and requires stability. One should not insert the moving ratio at all primes for free. In particular for the coordinate flags on the primitive `S:R`, the single order-one interval `[1,T)`, `1<T≤2`, and Euclidean metric, there is no inter-slot overlap. Even optimizing weights place by place, `I₁(x)≤c/2`; summing this ideal peak gives `≤(log(S/G)+log(R/G))/2` per unit of `dR`, below the Euclidean projective height of the mark. With T fixed, even that peak loses a fixed fraction under averaging (`I₁(x)=c/2−|x−c|/2`; one weight cannot give equality over an interval). Thus this choice alone has slack growing with height, not a contradiction. This is not an objection to the general inequality.
* A more powerful, explicit transfer uses the optimized tests in `Beals-conjecture…/build/main.tex:135–165,2736–2808`. Suppose all three primitive entries of (7) are **3-full** (unit allowed). Write `P₃(n)` for the product of primes ≥5 occurring to exponent exactly three. By its Thm *Primes of order three* applied to the pair `R/G,C/G`, for `M=S/G` one necessarily has

      M < 2^65 [ab k p · (C/G)^{1/3}]^{37500/5027}.

  Indeed `P₃(R/G)≤ab k p` and `P₃(C/G)³≤C/G`. Thus even before (4), such near rows at rate `δ` require `2δ≤1−3·5027/37500` asymptotically: use `C/G≤M P^{-2δ+o(1)}` and `M≤P^{1+o(1)}`. This is an explicit finite inequality with no ineffective discarded locus, not an improved asymptotic over abc under 3-fullness. The actual lag has a square factor, **not** generally a cube factor; neither failure of E nor the pole sector gives the required 3-fullness. The repulsion in §4 is not obtained by assuming these multiplicities.

## 7. Screens and replay

| Screen (`data/z58/screens`) | Consequence / test |
|---|---|
| F1 odd squares | Not prime initial inputs. The phase excludes **all** even j eventually. No deduction of primitive Type I/II at a square; scaling a row to higher depth is excluded by the exact pole order. |
| F2 numerator 8 | Same theorem, not uniform existence. At 11,17,131,241 no rows in the critical net eventually. At the latter two the wrong phase works perfectly (§5). All 12 `r8_zeros_1e10` admit full h=8 lifts despite absent even-(★) points. |
| F3 composite zeros | All 285 `composite_zeros_le8e6` and the Type II failure 4545 are outside the prime hypothesis. A replacement of p by a composite would forfeit the p-adic valuation and single-place denominator normalization; no such extension used. |
| F4 prime zeros | On the 14 `star_prime_zeros` and 38 `gstar_zeros`, h=4 gives lifts using the full set of solutions (not (★) or the constrained family). Also tested 193,2521,3361,66529,11119687681. |

**Finite check (one Python integer engine; no independent replay of the lift tests).** `ulimit -v 900000; timeout 30 uv run --offline --no-project python scripts/z108_geom.py`. The script searches for a first sorted solution at each prime by factoring the square in the two-term remainder identity, not by (2),(3); on each success it tests the transfer polynomials at three arguments including p and the sector's unit conditions. No evaluation of factorial-sized powers is required. On the 76 primes `5≤p<400`, first witnesses by type `(I,II)` are `(53,23)` for h=4 and `(58,14)` for h=8 with the four misses in F2. For `star,gstar,r8,extra` respectively the counts are `(8,6),(26,12),(9,3),(4,1)` with no misses. This checks algebra, not (4) or the eventual assertions.

**Next attack (Assessment).** Compared to elementary spacing and the ordinary abc test, the gain from the geometric converse in A is the two-pole sector at rate at most 1/3. To exploit it one would need a short ratio approximation along the prescribed high orders. The one-pole channel already specializes by elementary arithmetic; §5 shows why substituting plentiful unsynchronized returns is invalid. No recognized general conjecture of strong approximation or rational density is shown to imply this shrinking-target lower bound.
