# SCALE — two whole-debt drops using a balanced factor of a quadratic value

## §0

Result: At each sufficiently large hard prime, three direct Type II lifts transfer the entire preceding debt twice with strict drops under **different restrictions** (credit `≤L²⁰`, coefficient divisible by A, credit divisible by b); the outgoing roots satisfy `H<k₀/2`, `b<k₁/2` and even the opening price H is paid.

Label: §§1, 3–5 PROVED rel. the CM count (1), [CHARGE §1](../z129/CHARGE.md), the elementary and classical inputs there and Dirichlet GRH (external Lean check reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed; deductions not formalized). **Conditional on (1)** pending specialist scrutiny. §2 gives an unpublished careful-sketch derivation, not a quotation: Blomer–Brumley–Khayutin (BBK) §9 and the squared cuspidal Waldspurger formula (BBK (10.1), Waldspurger Prop. 7 / File–Martin–Pitale Thm 1.1) with local bounds as in the proof of BBK Lemma 10.3, the classical Hecke unfolding of §2.1 for the continuous spectrum, Michel–Venkatesh (MV) Thm 1.1, Kim–Sarnak, Hoffstein–Lockhart with Goldfeld–Hoffstein–Lieman, Siegel, and standard Hecke/CM and spectral theory. **No reliance on BBK 10.5 or Wu.** No effective onset or priority claim.

Scope: Two decreases of actual debts on three selected levels, not descent of a minimum over levels or iteration from an arbitrary state. No compactness claim, no conclusion that the unrestricted minimum falls, no payment of the last debt, no ES conclusion. The enormous coefficient used at the middle level is essential to this version.

Review: Cross-lab Opus, all ACCEPT-WITH-FIXES. [A](../../data/z131/xreview/REVIEW_SCALE_OPUS.md) `429e4e5fe` at `c525ff388`: §§1, 3–5 arithmetic and (1)'s interface, assuming (1); 327 toy middle guards, 255 exits and separate Pell examples. [B](../../data/z131/xreview/REVIEW_SCALE_OPUSB.md) `0b1296115` and [C](../../data/z131/xreview/REVIEW_SCALE_OPUSC.md) `e92f0091d` at `c525ff388` plus `2ea69e000`: §§1, 3–5 by hand, §2 including packet geometry, period estimates against BBK and MV's statement, conductor and spectral summation at careful-sketch level. Toys: 67/144 middle guards, 46/105 exits respectively, index and density checks; B also 735 Hecke multiset checks and a level-one Eisenstein check. Their continuous-spectrum discussion predates §2.1. [D](../../data/z131/xreview/REVIEW_SCALE_OPUSD.md) `21c486994` at `1f225e75b`: §2.1 line by line, CM-packet bridge, recurrence algebra and test support; numerical unfolding at `D₀=164`, levels 50 and 450, `Re s=3,4`, not on the unitary line. Not an independent check of the underlying period formulas, all external input hypotheses, asymptotic ranges or priority. Replays are reviewer-side only; no lane scripts or data. The clarifications below were not separately re-audited.

Triage: NULL (pointwise partial descent).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No negative q or split old t of class 3 mod 4 at an odd unit square.|
|F2 numerator eight|The square coefficient 4, the congruence at 4b and the factorization of (p+q+b²)/4 are used. No extra factor of two required or inference at 131,241.|
|F3 composites|Prime p used for the sign projections, coprimalities and strict residue inequality. No prediction at 4545.|
|F4 restricted|Not an integral solution, let alone ★, López or II₁. No restricted prediction at 409,2521,3361.|

The input p is fixed, even near squares. The power supply counts partial transfers only. The tied divisor still needed at the last level is identified in §6.

## 1. Statement

For p prime in the six Mordell classes use [SIGN §1](../z129/SIGN.md): at `0<k<p`, `k≡3 mod 4`, `x=(p+k)/4`, take positive integers `G|x`, `u`, `k|T+4Gu²` for `T=p` (II) or `T=1` (I), with

    d=(u,x/G),   credit=Gd,   debt=u/d,   price=Gu.

Write `L=log p`, `w=log L`, `Y=√p/L³⁰`, `X=√p/L⁶⁰`.

**Theorem.** For all sufficiently large such p there are `X^{1−o(1)}` distinct b in `(X,2X)` with three Type II lifts as follows:

|direct level|G|u|credit|debt|
|---|---|---|---|---|
|`k₀=(p+4H²)/t`|1|H|`d₀`|`W=H/d₀`|
|`k₁=b²+q`|`A=HD`|b|A|b|
|`k₂` least positive `−p mod 4b`|`G₂`|`(b/G₂)c`|a multiple of b|`≤c≤k₂/4<b`|

Here `Y<H<2Y`, `t,q` primes in `(L⁸,2L⁸]`, `(L¹⁴,2L¹⁴]` respectively, `d₀≤(t+1)/4`, `G₂|b`. Thus `W/b≫L²²`, `H|A`, and `b` enters the last credit. The second move releases A. One can minimize at the last level over **all** lifts with credit divisible by b and retain the strict drop (the displayed formula is for the constructed lift).

* `H<k₀/2`, `b<k₁/2`. At the first level W is the minimum over **both types** at all credits `≤L²⁰`. At the middle level b is the minimum over **both types** for all coefficients divisible by A, including arbitrary lifts. Neither is asserted for all credits and coefficients together. In particular this does **not** solve the unrestricted-minima test of [BIT §3](../z129/BIT.md).
* Compare [DEFECT §4](../z128/DEFECT.md): that two-step construction has an opening root much larger than its level and a middle level exceeding p. The change `G=A` gives a small middle level `b²+q`, and factoring A supplies a separate opening root H in the direct short range. Forcing this factor uses a CM packet, not an independence assumption on the digits of p. We then use a **direct** small exit as in [SWAP §4](../z128/SWAP.md), not a sign on `4bs−1`.

## 2. Analytic input: a CM count with prescribed split form residues

Here are details on the uniformity needed. Write `N≡1 mod 4`, positive and nonsquare, `N→∞`. Take M odd, `(M,N)=1`, every prime dividing M split for `−N`, and `J=2M²=N^{o(1)}` (in §3, `M=9qtfP` with `P=exp(O(w⁴))=p^{o(1)}`). Consider primitive positive forms

    [H,2B,C],    HC=B²+N,     z=(-B+i√N)/H.

At M prescribe a single triple `(H,B,C)` modulo M satisfying this equation. At 2 require `H,C` odd, equivalently B even. For any smooth `0≤Φ≤1` supported in `|Re z|≤1/4, Im z≥2` inside the open level-one fundamental domain with support height and each fixed-order `C^k` norm bounded by fixed powers of `log N`, the sum of `Φ(z)` over these **forms**, not classes, is

    h(−4N) [ (∫ Φ dμ) / [Γ:Γ₀(2M²)] + O(N^{−δ+o(1)}) ].            (1)

Here `Γ=PSL₂(ℤ)`, μ is hyperbolic measure normalized to give the modular surface volume 1. With the absolute saving `δ_MV` of MV Thm 1.1 take `δ=min(δ_MV,25/128)−ε` for any sufficiently small fixed `ε>0`. We sketch the deduction to avoid invoking fixed-level Duke with changing moduli.

**Level.** On primitive forms of determinant N the prescribed residue at each odd prime power `l^e||M` is in the single `SL₂` orbit of `2B₀xy`, with `B₀²=−N`. Indeed the two transverse isotropic lines give a basis, scaled to determinant one, and their order chooses the sign. Its determinant-one stabilizer is diagonal: an interchange preserving the split form has determinant −1. Modulo 2 the reduction of the polynomial is the nonzero linear function `Hx+Cy` on the two-dimensional binary space (if both even the form is imprimitive); `H=C=1 mod 2` chooses its zero line. For integral primitive forms this line is the ramified 2-isogeny direction since `−4N` has fundamental part of 2-valuation two. Use CRT and surjectivity of reduction in `SL₂(ℤ)`. After an integral change of basis the joint stabilizer is `c≡0 mod 2M, b≡0 mod M` on entries `b,c` off the diagonal. It is conjugate by `diag(M,1)` to `Γ₀(2M²)` (conjugating the latter **by** this diagonal gives the displayed stabilizer).

The chosen packet on this cover has one point above each proper form class: the stabilizer acts transitively on its representatives with these residues. In the `Γ₀(2M²)` description this is the usual aligned Heegner packet: locally at `l^e||M` the two ordered eigenlines mod `l^e` give the two length-e legs in opposite directions of a split CM apartment, with the original lattice in the middle; shifting to an endpoint gives the cyclic horizontal isogeny of degree `l^{2e}`. Equivalently after putting the form in split position both outer coefficients are divisible by M, and changing variables `x→Mx` and dividing the form by M makes the leading coefficient divisible by `M²` with the middle root orientation fixed. At 2 take the zero line as the leading direction. The determinant is unchanged, and the transformed form stays primitive since its middle coefficient is a unit at M. More explicitly the split root modulo M uniquely determines the root modulo `M²` by Hensel. Write the transformed form as `[a,2B′,c]`; at 2, even a forces odd B′ and `ac=B′²+N≡2 mod 4`, hence `v₂(a)=1` and c odd. Thus one specifies `J|a` and one `B′ mod J`. The ideal `(J,−B′+√(−N))` has cyclic quotient of order J and is invertible since J is prime to the conductor. This identifies the fixed ideal giving the level structure, up to conjugation by the choice of convention. This is the classical form–ideal / cyclic CM isogeny correspondence (also [BBK](https://arxiv.org/abs/2212.06280v2) §§3–4, 9.1–2 for maximal orders). Each prescribed triple has its own isometric identification with the packet on `X₀(J)`; the error in (1) is uniform over triples because the archimedean isometry preserves the invariant Sobolev norms. Periodize Φ by the stabilizer before this identification; its translates are disjoint by the support in the open level-one fundamental domain. Its probability mean is the main term inside brackets, and its fixed-order Laplacian norms in probability `L²` are polylogarithmic. Its packet sum counts exactly the forms in (1).

**Spectral saving at fundamental discriminant.** Write `4N=D₀ F²`, `−D₀` fundamental. Here `F²|N`, N is odd and `(M,N)=1`, so `(F,J)=1`. First extend the level ideal to the maximal order; `B₁≡B′F⁻¹ mod J` gives its orientation there. This is the aligned packet of BBK (7.3), Lemma 7.4 and §§9.1–2: `J` is the norm of a primitive ideal (one split orientation per odd prime, ramified exponent one at 2), and `(J,d_B)=1` since the quaternion algebra is split, `d_B=1`. Use the optimal embedding given by a lattice basis adapted to the cyclic subgroup, with finite translation `g_f=e`. For a normalized cuspidal basis vector u as in BBK §9.4 or a unitary-axis Eisenstein vector of that expansion, the average over this fundamental packet is

    ≪ [J(2+|ν|)]^C D₀^{−δ₀}                                        (2)

with `δ₀=δ_MV−ε/2` (taking the intermediate ε-losses sufficiently small), absolute C, and ν the spectral parameter. Specifically use BBK (9.2), the squared formula and local estimates in the proof of Lemma 10.3, and §2.1 below, **not** their conditional mixing theorem. In the cuspidal bound the class-group character is trivial, so the central product is `L(1/2,σ)L(1/2,σ⊗χ_{−D₀})`. Use convexity for the first, [MV](https://arxiv.org/abs/0903.3591) Thm 1.1 for the second with analytic conductor `≪D₀² [J(2+|ν|)]^{O(1)}`. The square root times `D₀^{−1/4+ε}` saves a fixed power. For Eisenstein series we supply a direct calculation below; no use of BBK 10.5 (in particular, no exponential decay in the spectral parameter assumed).

For clarity, the losses allowed in the cuspidal use of BBK are as follows. In their (10.1) take the exceptional set of places over `JD₀∞`. Use the formula with L-factors outside this set. At infinity the conjugated compact torus fixes the spherical vector, costing `O(1)` in the local integral. At each finite prime l ramified in the field the integral costs `O(l^{−v_l(D₀)/2})` by unitarity and the quotient measure in BBK §3.4; bounded local constants accumulated over these primes cost `O_ε(D₀^ε)`. This includes the ramified level at 2. At a split level prime move the torus to the diagonal by a maximal compact element. The matrix-coefficient estimate in the proof of BBK 10.3 gives summable geometric decay in the **absolute valuation** of the torus coordinate with a loss polynomial in the size of the compact orbit of the vector, at most polynomial in `l^{v_l(J)}` since the vector is fixed by a conjugate of the local level subgroup. An exponent below 1/2 suffices; no full Ramanujan here. Inserting omitted finite Euler factors costs `≪_ε (JD₀)^ε` using Kim–Sarnak. The remaining factors in the denominator cost `≪_ε D₀^ε [J(2+|ν|)]^{O(1)}` on inversion by Siegel and Hoffstein–Lockhart as in BBK. Thus the squared estimate has prefactor `D₀^{−1/2+ε}` times polynomial level/spectral losses before the central values, as used in (2). The residual spectrum here is constants only.

**Conductor.** We give the Hecke argument because using (2) at the discriminant of a nonmaximal order without a conductor saving would be insufficient. Write `μ_f` for normalized averages at conductor f dividing F. Since `(F,J)=1`, every intermediate order has the same local maximal orders at J and inherits the same horizontal level structure and orientations. For `l∤J` let `T_l` average over the `l+1` cyclic neighbors. By the elementary CM isogeny counts, for `l∤f` and `χ=χ_{−D₀}(l)` one has

    (l+1) μ_f(T_l u) = (1+χ) μ_f(u) + (l−χ) μ_{fl}(u);
    (l+1) μ_{fl^a}(T_l u) = μ_{fl^{a−1}}(u) + l μ_{fl^{a+1}}(u)     (a≥1).

Indeed index-l neighbors are lines modulo l; at maximal local order the invariant lines number `1+χ`, the rest lower the order by l. At positive conductor exponent the unique overorder gives the upward edge, all others descend. Each image counted within a conductor is uniform by the transitive ideal action (or the constant numbers of reverse edges); the level at J is transported unchanged. Here and below take only steps needed through F. There are no extra units: `4|D₀` excludes discriminant −3 and N nonsquare excludes −4.

For `l∤J` every vector of BBK's `B_σ(J)` and `B_cont(J)` is a `T_l` eigenvector since the local component is spherical. Let `λ_l` be its eigenvalue for `(l+1)T_l/√l`. The two Satake roots have absolute values at most `l^{7/64}` by Kim–Sarnak (one for the unitary Eisenstein series). After rescaling the a-th average by `l^{a/2}` the recurrence has characteristic polynomial `z²−λ_l z+1`; the first rescaled coefficient is `(l λ_l−√l(1+χ))/(l−χ)`. Hence each prime power costs `O((a+1)l^{−a(1/2−7/64)})` relative to a=0, by the geometric-sum formula, including repeated roots. Their product costs `≪_ε F^{−1/2+7/64+ε}`. With (2) this gives a power of N even at small fundamental part.

Finally expand the periodization by BBK (9.9), or pair in `L²` after smoothing the finite packet by arbitrarily small radial probability kernels (spectral multipliers bounded by 1, tending pointwise to 1). Cauchy–Schwarz with a sufficiently high fixed power of `1+Δ` on the test and Plancherel bounds the nonconstant contribution by `N^{−δ+o(1)}`: the squared period bounds after division by this power are summable with polynomial J loss by the polynomial Weyl upper bound `≪J^{O(1)}(2+R)^{O(1)}` for cusp forms through spectral parameter R on `Γ₀(J)` and BBK §9.4's polynomial continuous multiplicity. This proves (1).

Even the following elementary Weyl upper bound suffices. For a finite linear combination of these cusp eigenfunctions the Dirichlet energy is at most `(2+R)²` times its squared norm. Over each cusp above height `T=100J(2+R)` in the usual unit-width level-one coordinates, the periodic width is at most J and the horizontal constant term vanishes. The one-dimensional Poincaré inequality bounds the total squared norm there by `J²/T²` times the energy. The rest consists of `[Γ:Γ₀(J)]` truncated copies of the modular domain. In each, flatten the bottom `y=√(1−x²)` by using `y−√(1−x²)` as vertical coordinate below height 2, rescaled to a unit interval, a bounded bi-Lipschitz change; above 2 use the rectangular strip. Take ordinary Euclidean means on cells of side lengths comparable to `c/(2+R)` in these rectangles. Simultaneous vanishing bounds the squared norm on the copies by `O(c²/(2+R)²)` times energy by Poincaré, since the area weight is bounded above and the Dirichlet energy is conformal. For small fixed c this forces the function to vanish. The number of means is polynomial in J and `2+R`.

### 2.1. Continuous spectrum at fundamental discriminant

This verification uses only BBK's induced-model convention, basis and spectral expansion (§§9.3–5), with ordinary, **finite** Dirichlet L-functions. Set `J=2M²` as above, and `s=1/2+iν` on the unitary line. First work in `Re s>1`, then continue meromorphically. A basis vector from BBK Lemma 9.3 has inducing character of conductor m with `m²|J`; at `l^k||J` write `e=v_l(m)`, choose `e≤j≤k−e`, and put `T=∏ l^j`. In the classical sum over primitive bottom rows `(c,d)` up to simultaneous sign the height factor is `y^s/|cz+d|^{2s}`. The finite weight is supported on `v_l(c)=j` for `j<k`, `v_l(c)≥k` for `j=k`. In the latter case the exclusion of zero in BBK Lemma 9.3's indicator is only valid almost everywhere: local constancy forces the value `A_k` at `c=0`. This matters in the pointwise sum. Write `c=T u`. Besides `(u,d)=1` this requires

* at ramified characters (`e>0`), both u and d units at l;
* at `e=0`, u a unit if `j<k`, d a unit if `j>0` (both when the inequalities overlap).

On these rows the finite weight is a fixed scalar of size `J^{O(1)}` times `ψ(ud)` for a Dirichlet character ψ modulo m. Indeed take an integral determinant-one matrix with this bottom row and top-left entry a. Its local ramified factor is proportional to the inducing character on `a/c`. Since `a≡1/d mod l^e`, this gives the inverse character on `ud` times the fixed value on `1/T`. At the other primes there are just the support restrictions and normalization constants `≪l^{j/2}` at level primes. This is the ordinary Eisenstein sum because the rational Borel cosets have these integral representatives, and the archimedean determinant is positive. We take `ψ≡1` even at zero for `m=1`.

At our CM point let `Q=[a₀,2B₁,c₀]` with `J|a₀` and `B₁≡B′F⁻¹ mod J`. The Eisenstein series is `Γ₀(J)`-invariant and this group preserves the two coefficient conditions, so the value at `z_Q` depends only on the indicated orbit. Write `Q_V=[a₀/V,2B₁,c₀ V]` for `V|J`. This stays primitive: `2B₁` is a unit at odd primes of J, and `v₂(a₀)=1`, `c₀` odd at 2. For every fixed V the forms represent the level-one classes once each as the packet runs: going along the fixed intermediate ideal `(V,−B₁+√(−D₀/4))` is a permutation of classes. Now

    y/|T u z+d|² = √D₀ / (2 T Q_T(d,−u)),
    Q_T(d,−u) ≡ −2B₁ u d mod m.

Here `m|a₀/T` and `m|T` by the bounds on j. Since m is odd and `2B₁` a unit at m, replace `ψ(ud)` by the norm weight `ψ(Q_T(d,−u))` times `ψ(−2B₁)⁻¹`. This enforces the ramified unit restrictions. The coprimality `(u,d)=1` at `l|J` is already enforced. Removing it elsewhere gives `1/L^{(J)}(2s,ψ²)` by Möbius inversion, omitting Euler factors at J. Let `R_u,R_d` be the products of primes with `e=0` and respectively `j<k`, `j>0` in the support conditions. Include–exclude these unit conditions, writing `u=δ u′`, `d=γ d′` with `δ|R_u`, `γ|R_d`. Then `V=Tδ/γ|J` and

    Q_T(γ d′,−δ u′) = γδ Q_V(d′,−u′).

Write `χ_l` for the local inducing characters, `ψ=∏_{l|m}χ_l⁻¹` on units, `κ=∏_{l|m}χ_l(T)⁻¹`, and `A_{j_l}` for the local normalization constants of BBK Lemma 9.3. In each ideal class the positive norm form lists norms of integral ideals in the inverse class with one generator per unit. Summing over the packet and all nonzero pairs and accounting for the simultaneous sign gives, before dividing by the class number,

    Σ_Q E(z_Q,s) = κ ψ(−2B₁)⁻¹ (∏_{l|J} A_{j_l})
        · Σ_{δ|R_u, γ|R_d} μ(δ) μ(γ) ψ(γδ) (√D₀/(2Tγδ))^s
        · (|𝒪^×|/2) L(s,ψ) L(s,ψ χ_{−D₀}) / L^{(J)}(2s,ψ²).

As a normalization check, the analogous level-one sum is `(√D₀/2)^s ζ_E(s)/ζ(2s)` for `E=ℚ(√−D₀)` with only the units ±1. The displayed exponential decay in BBK 10.5 appears inconsistent with this finite-L normalization; neither that bound nor its proof is used. After continuation the total scalar from the local normalizations, inclusion–exclusion, `(√D₀/(2Tγδ))^s`, the Möbius denominator and division by `h(−D₀)` is `≪_ε D₀^{−1/4+ε} [J(2+|ν|)]^{O(1)}` by Siegel and standard Dirichlet bounds on the 1-line (a pole in the denominator gives a zero). Use convexity on the first L-value, MV Thm 1.1 in degree one on the second with conductor `≪D₀ J(2+|ν|)`. This proves (2) also on the continuous spectrum.

## 3. Building the two outgoing levels

Use `χ=(·/p)`. By Dirichlet GRH choose a prime `q∈(L¹⁴,2L¹⁴]` with `q≡4−p mod 16`, `q≡1 mod 3`, `χ(q)=−1`. Thus `q≡3 mod 8`, `N=(p+q)/4≡1 mod 4`, and `−N` is a unit square at 3 and q. Choose distinct primes `t,f∈(L⁸,2L⁸]` not dividing `p q N`, satisfying

    t≡3 mod 4,  (−p/t)=(−N/t)=1;
    f≡1 mod 4,  (q/f)=(−N/f)=1, (p/f)=−1.

For t and f if N is a square the t prescription would be impossible; here `N≡2 mod 3`, so it is not. Its squarefree part is prime to pq. The independent square classes are therefore as required. All these supplies follow by expanding the fixed sign projectors and using the GRH log-weighted prime-character error `O(√Z log²(Z·conductor))` at scale Z, as in SIGN §2.

**Bank.** Put `n=⌊w³⌋`. Choose a product P of n distinct primes `r∈(L²⁰,2L²⁰]`, split for `−N`, with the following properties:

* at least one `χ(r)=−1`;
* for every odd nonsquare `1<s≤exp(.01n)` coprime to P, neither `(r/s)=1` for all `r|P` nor `(r/s)=χ(r)` throughout is possible (Jacobi symbols).

Draw independently from the split primes in that band. Each character `(·/s)` above has odd conductor and is nonprincipal, whereas the primitive character of `−N` has even conductor. Twisting the former by χ introduces p, absent from both. Thus by the same GRH estimate each specified equality on one draw costs at most `.51` uniformly; likewise for the first property. Sum the failure probabilities and discard collisions, of probability `o(1)`. Notice `P=exp(O(w⁴))`.

In (1) use `M=9qtfP`. Require:

* `9P|B`, `q|C`, `H≢0 mod q`;
* `p+4H²≡0 mod t` in one fixed orientation;
* `4B²≡−q mod f`.

These are compatible. Modulo `9P` choose any unit H and solve for C. At q choose a unit H and either root for B; the unit condition here is just a convenient subfamily. At t choose B freely and solve for C. At f the product HC is `p/4` modulo f, so choose H freely among units. The number of prescribed triples modulo M is at least `φ(9P)` by varying H there alone. Since `φ(P)≫P` and `[Γ:Γ₀(2M²)]≪M²`, these triples together cost at most `P L^{O(1)}` in density. No modulus at p enters this count.

Use a smooth inner cutoff for `Y<H<2Y`, `X<2B<2X` with a plateau on the middle third in each coordinate. It meets §2's conditions: `Im z≍L³⁰`, `|Re z|≍L^{-30}`, and its mass is `≫L^{-60}` by the hyperbolic area element. By the order class number formula `h(−4N)≫√p/L^{O(1)}` (Dirichlet GRH lower bound for the fundamental L-value and Mertens for conductor factors). Thus we have at least

    √p / (P L^{O(1)})                                                 (3)

forms. Indeed `P=exp(O(w⁴))=p^{o(1)}`, not necessarily polylogarithmic. Summing (1) over the `O(P L^{O(1)})` prescribed triples costs `h(−4N) P L^{O(1)} N^{−δ+o(1)}` in error, negligible compared to (3). For each write `C=qD`, `A=HD`, `b=2B`. Then `36|b`, `k₁=b²+q`, `x₁=qA`, `q∤b` and `f|k₁`. As `4A−1=(p+b²)/q`,

    p+4A b²=(4A−1) k₁.

This proves the middle lift, with credit A and debt b. At the old level the congruence at t gives integrality, and `x₀=k₀(t+1)/4−H²` gives `d₀=(H,(t+1)/4)` since `(H,k₀)=1`. Both levels are `3 mod 4` and in `(0,p)` by construction and size.

## 4. The guards

At `k₀` use [CHARGE §1](../z129/CHARGE.md) with credit ceiling `L²⁰`: `d₀≤L²⁰`, `1+4L⁴⁰W²≪p/L²⁰=o(k₀)`. The middle coefficient vastly exceeds this ceiling.

At `k₁` consider `A|G|x₁`. Type I is excluded at f: `x₁≡p/4` there, q is a square and −1 a square, so `−G` is a nonsquare for both G. In II, `G=x₁` is impossible since −1 is nonsquare modulo `k₁≡3 mod 4`. For `G=A` one has `u²≡b² mod k₁`, so `u≥b`: otherwise `0<b²−u²<k₁=b²+q` contradicts divisibility. A cheaper debt can occur only for `d=q`, `u=q h`, `h<b`. Then

    q h²+1=j (b²+q),    1≤j<q.

This removes only `L^{O(1)}` b. Indeed for each j,

    (q h)²−qj b²=q(jq−1).

Here qj is nonsquare since q prime and `j<q`. In the real quadratic field each solution gives an integral element of that positive norm, hence one of at most `τ(q(jq−1))²` principal ideals by unique ideal factorization. Generators of one ideal differ by a unit; their positive real embeddings lie between 1 and `p^{O(1)}`, and the ratio of successive distinct such values is at least the golden ratio. This gives `O(L)` possibilities per ideal and proves the deletion. We need no guarantee that A is squarefree; the guard does not include arbitrary square extraction from A.

## 5. Counting distinct arrivals and forcing the last drop

For fixed b the multiplicity in (3) is at most `τ(B²+N)`. Over the multiples of P in the B interval,

    ∑ τ(B²+N)² ≪ (X/P) L^{O(1)}.                                    (4)

Here are elementary details also covering nonsquarefree N. For `z≤2p` one has `τ(z)² ≪ ∑_{j|z, j≤p^.1} τ(j)^{C}` for absolute C: peel off the bounded number of primes above `p^.05` with multiplicity and group the others greedily into a bounded number of blocks of product `≤p^.1`, each finished block above `p^.05` except possibly the last. Use submultiplicativity and the largest block divisor count. Since `(P,N)=1`, each j in the sum is coprime to P and costs `O(X ρ(j)/(Pj))`, where `ρ` counts roots of `−N`. The Euler product costs only a log power since `ρ(l^a)≤4l^{⌊a/2⌋}` by removing common squares and counting unit roots. This proves (4). Cauchy therefore gives at least (3) distinct b, with possibly changed log power, still so after §4.

Set `k=k₂`, `x=x₂`. We have `k≤8X`, `k≡−p mod 4P`, `b/P|x/P`. Each k has multiplicity at most `τ(x/P)`, **not** charged the divisor count of P. The elementary second moment of τ through `O(X/P)` consecutive integers at height `≤p` is `≪(X/P)L^{O(1)}` by the same block proof counting multiples. Thus again (3) distinct k occur.

We show that on all but a negligible number of these k the Legendre columns of the primes of P span all binary sign vectors at the distinct prime factors of k. Otherwise some squarefree `h>1` dividing k has `(r/h)=1` for every `r|P`. Since `(r/k)=(p/r)=χ(r)` by reciprocity and the progression, `k/h` is nonsquare. Thus `s=min(h,k/h)≤√(8X)` is nonsquare with one of the two sign patterns of §3. Hence `s>exp(.01n)`. On any dyad above that threshold the possible s have proportion `≪2^{−⌊w^{1.5}⌋}`: test just `⌊w^{1.5}⌋` primes in P, fixing s mod 4 and counting complete residue blocks by reciprocity. Their product E satisfies `log(4E)=O(w^{2.5})<.01n` for sufficiently large w, so a last partial block is harmless. For each such s the count of k with `s|k` in the progression is `O(X/(Ps))` since `P√X=o(X)`. Summing the dyads gives `≪(X/P)L 2^{−⌊w^{1.5}⌋}`, negligible against any fixed log power loss in (3).

For each survivor take a squarefree `g|P` giving the signs of `−p` at k. Lift roots to get

    4g (b/g)² z² ≡ −p mod k.

By Dirichlet approximation take `1≤a≤3`, `c=|az−jk|≤k/4` for an integer j; `c>0` since z is a unit and `k>3` (discard that one level). Set `G₂=g a²|b` since `36P|b`, `u=(b/G₂)c`. This gives the direct congruence, and with `x=b V` the credit is `b(c,V)`, debt `c/(c,V)`. Finally `k<4b` strictly because p is odd. This proves the theorem. The same final construction works separately with `−1` in place of `−p` for Type I. ∎

## 6. What remains

At the last level this construction would pay if `c|V`. Rank gives no such divisor. At the first level the small-credit guard misses the middle coefficient, while the middle guard permits only two coefficients, so we have not forced two decreases of **unrestricted** minima. Even the direct small exit can have a long raw lift. The level-changing trick here does not give a new solution on any of the selected denominators. In particular it cannot be used to replace b by 1 in the CM count: then B is not in the real region being counted. The freedom to choose b on a nearly square-root scale is exactly what funds the count.
