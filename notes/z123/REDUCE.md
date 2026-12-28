# REDUCE — comparing doubled minima at two dyadic Fricke midpoints

## §0

Result: For sufficiently large primes `p≡1 (8)` a near-corner negative Fricke cell M of parameter `Q≤p^.32` has `r_M>r_N` for its §1 dyadic neighbor N, where `r_M` is the minimum odd winding of `J J*` over directed `J: O→M`. For sufficiently large primes `p≡1 (4)`, at every prescribed negative cell with `K≤(log p)^B₀` and either prescribed lift, there are `≫p^(18/23)` distinct symmetric returns at a common odd cost `≪p^(1/23)` (ineffective; constants may depend on fixed `B₀`). Only existence of a cell with polylogarithmic K at every such prime uses Dirichlet GRH here.

R2 result: For the rational chart limits with a same-type matched slit, active sides and their deterministic pairing are locally constant off arbitrarily small intervals about a finite phase set; incident high crossings have a uniform positive cusp determinant there (§§7–9). Without the type hypothesis the literal port statement fails, even along actual prime-level charts (§10).

R2 label and scope: PROVED rel. [UNWIND](../z120/UNWIND.md) §2 for the phase and the high-arc rule, elementary geometry, and Weil–Estermann for the prime approximation only. This is local stability, **not** a bound on how long nearby trajectories can follow cycles or an improved winding estimate. Review: none. Triage: BARRIER-SCOPED (local lemma and scope of the method). STATUS delta: none.

R1 Label: PROVED rel. [THREE](../z122/THREE.md) §8, [EISEN](../z114/EISEN.md) §§5,6,8,10–11, [MINWIND](../z115/MINWIND.md) §8, [WINDSEMI](../z116/WINDSEMI.md) §§19.1,19.3,19.5–7 and [FLOW](../z120/FLOW.md) §§0,2–8,13 (including erratum; Bourgain–Gamburd, classical theta inputs and [UNWIND](../z120/UNWIND.md) §4 pressure, replayed in FLOW §13). Existence of a polylogarithmic diagonal additionally relative to Dirichlet GRH (Lean-checked, unrefereed, [LIT_SCOUT](../z84/LIT_SCOUT.md) §2; deduction here not formalized) and the standard GRH prime number theorem for characters. Ineffective constants. No priority claim.

R1 Scope: Full, undeleted graph. Minimum **among returns made by doubling a path to the specified cell**, not the global minimum. The comparison combines independent bounds at two cells. It neither shortens an input path nor uses any relation between their paths; any other cell with `K≤p^.32` could replace N. No descent at an arbitrary cell. Symmetric cost one with the midpoint allowed to vary is exactly `II₁`, not full Type II. No numerical control on the asymptotic bounds of §§3–5. No ES proof or eventual ES claim.

Review: cross-model [Opus B](../../data/z123/xreview/REVIEW_REDUCE_OPUSB.md) (`16437c26b`, reviewing `abb95db84`), ACCEPT-WITH-FIXES, R1–R7 addressed. Checked §§3–5 line by line, including chart algebra, backward reading, uniformity, retention, FLOW transfer hypotheses and pressure spot checks; also §1 dyadic algebra and §6 GRH existence. Did not check §2 (including (2)), reprove upstream expansion or audit FLOW internally beyond the transfer; clearance by reading.

R1 main review: cross-model [Opus](../../data/z123/xreview/REVIEW_REDUCE_OPUS.md) (`f8b572860`, reviewing `abb95db84`), ACCEPT-WITH-FIXES, F1–F5 and F7 addressed, F6 notation clarified. Checked §§1–3,6 by hand, bounded Euclid and dyadic replays, §§4–5 interfaces and FLOW exponents. No re-audit of FLOW internals, core, pressure, Cantor construction or THREE §8, tape exchange tested only for finite consistency, GRH prime input read only. The §6 FREEFORM cross-reference is a later scope clarification.

R1 Triage: BARRIER-SCOPED for the non-iterating fixed-cell comparison; DATA for B's supply, a property extension to a prescribed midpoint and lift, not an unrestricted exponent improvement.

STATUS delta: none proposed separately. Optional clause for §1B odd winding after review: PROVED rel. z120 inputs and, **only for existence of a polylogarithmic K**, Dirichlet GRH: the same exponents `1/23,18/23` hold with Fricke symmetry through any prescribed negative midpoint with polylogarithmic K and either lift at sufficiently large primes `1 mod 4` (`notes/z123/REDUCE.md` §§3–6). Symmetric cost one is exactly `II₁`, already false at 13, 37, 97, 3361.

| Screen | Check |
|---|---|
| F1 odd squares | The signed cover changes sheet on the doubled paths; this fails at squares. A unit square cannot supply `Q≡3 (4)` with `−p` square mod Q. |
| F2 numerator 8 | Two width-two generators; at 241 the symmetric unit-cost criterion does not impose an even ET multiplier (e.g. `K=7, h=2, U=35`, `Q=19`, gives multiplier 1). 131 outside the prime class. |
| F3 4545 | Prime-field tile labels, their bounded multiplicity, the two types of cusps in the slit geometry and the congruence expansion are prime-level inputs. An odd path alone need not pay there. |
| F4 restricted | No assumption of ★, of a paying even donor, or of symmetric one at `II₁` zeros such as 13, 37, 97, 181, 193, 3361. The short *odd* symmetric paths, even when supplied on both lifts, do not imply one. |
| R2 F1–F4 | The stability lemma itself is local and supplies no quadratic sign (F1), extra factor for numerator 8 (F2), or passage from odd winding to one at 4545 (F3) or to a restricted solution at 3361 (F4). The application to signed prime-level paths would still need the R1 prime and sheet inputs. The example uses primes only to realize its local perturbations. |

## 1. Statement

Let p be prime, `p≡1 (4)`. Use the original g tape and the lifts with diagonals `1 mod 4`:

    A=[1,0;2,1],   B=[1,−2;0,1],   D=diag(p,1).

Paths here are physical directed dual paths of EISEN §8, positive in `A,B` on f and in `B⁻¹,A⁻¹` on g. A star reverses a path and applies Fricke. A negative fixed cell has relative chart

    M = [−U,−h;−h,−K],      U,K≡3 (4),   UK−h²=p,   h even,
    0<|h|<min(U,K),         U,K>0.                                     (1)

Every such matrix gives an actual cell (THREE §8). Namely the fixed point in f coordinates is `(−h+i√p)/U`, inside the standard quadrangle with vertices `0,1,∞,−1`, and its M-image is `−1` divided by this point. In the quotient choose a chart whose f bottom row spans the row line of M mod p; the simultaneous chart exists by that same argument. The origin O has relative chart D. Let `r_M` be the minimum odd winding of `J J*` for directed `J: O→M`. These paths exist by strong connectivity and are automatically odd by definiteness (THREE §8). Cost below is winding, not length. If `r` is the minimum odd based winding and `r_sym` its symmetric counterpart, `r≤r_sym≤r_M`; neither equality is assumed. The based winding is one quarter of total switches on both tapes. In particular a pair X,Y of first-half words with `D X=Y M` doubles to the f word `X Yᵀ`, with original g word `Y Xᵀ`.

**A. Near-corner cost.** With `Q=(U+K−2|h|)/2` one has

    r_M ≥ (√p/Q−1)/2.                                                  (2)

**B. Cheap unbalanced cell.** For any fixed `0≤θ≤.32` write `δ_θ=(1−2θ)19/23`, `σ_θ=(1−δ_θ)/4`. If `K≤p^θ (log p)^B₀` for a fixed `B₀≥0`, then

    r_M ≪ p^σ_θ.                                                        (3)

Moreover, at every sufficiently large p with this cell, and prescribing either lift of M in the χ cover starting at `O₊`, there are `≫ p^(δ_θ−σ_θ)` symmetric returns **at one common odd winding** `≪ p^σ_θ` going through that lift on the way out. Their g words are prefix-free as *letter* words. The common cost may depend on the lift, M and p. The implicit constants in B may depend on `θ,B₀`, not on the cell. At `θ=0` this gives `1/23` and `18/23` as in FLOW, now with symmetry and prescribed midpoint.

**Comparison.** Take `p≡1 (8)`. At any M with `Q≤p^.32` put

    N = −[(U+K+2|h|)/2, (U−K)/2; (U−K)/2, Q].                          (4)

This is the dyadic change of basis to the sum and difference, scaling the form by 1/2, allowing a sign change. It satisfies (1). Indeed `U=K` would force `U−|h|=1, U=(p+1)/2≡1 (4)` by primality, impossible. Write `a=U−|h|`, `b=K−|h|`; the off-diagonal has absolute value `|a−b|/2<Q` and is even. By `2Q U=p+a²≡2 (8)`, `Q≡3 (4)`. The two new diagonal magnitudes differ by `2|h|≡0 (4)` and the determinant is unchanged. For sufficiently large p,

    r_N ≪ p^(.176) < (√p/Q−1)/2 ≤ r_M,

since `σ_.32=(1−.36·19/23)/4<.176` and `.5−.32=.18`. The strict inequality holds also for the actual constructed common cost with its implied constant. This is just (2) at M and (3) at N. It does not shorten any path through M, use a loan from it, or require `r_M=r`. Any other negative cell with bottom-right diagonal magnitude `≤p^.32` would give the same comparison. Equivalently, (2) forces every midpoint attaining `r_sym` to have `Q≥√p/(2r_sym+1)`. It does **not** act again on N by the same argument: the corner parameter of N is `min(U,K)`, while `U,K>|h|=(p−ab)/(2Q)≥(p−Q²)/(2Q)`.

## 2. Two even Euclidean tests, and the long compulsory endings

Tape exchange (SPLICE §1 in [z120](../z120/SPLICE.md), undo normalization) sends M to `p E M⁻¹ E` with `E=[0,1;1,0]`, changing the sign of h and preserving cost. Take `h>0`. Write the first rows of X,Y as `(a,b),(e,f)` respectively, so

    (e,f)=(−Ka+h b,h a−U b).                                         (5)

Here X starts A and Y starts `B⁻¹`; both are nonempty by THREE §8. Let l count runs of X *after* the initial A-run and m **all** runs of Y. Then

    x=b/a ∈ [0,1) ∪ (−∞,−1),       y=f/e ∈ (−1,0) ∪ (1,∞).

Indeed the first row starts with ratio zero and the changes on X are `x→x−2v` at B and `x→x/(1+2v x)` at A, v the positive exponent. On Y use `−y` in the same recurrence. Nonnegative x corresponds to even l, negative y to even m. The paired cuts here are not subject to a matching heuristic: in the exact row test one tries primitive `(a,b)` with `a≡1 (4)` and b even. Test `(a,b)` as the first row of a word W starting B (or empty), and (5) as first row of a nonempty word Y starting `B⁻¹` in the g alphabet. These are signed even Euclidean divisions with **no** free terminal quotient. For example on X if `x<−1`, add the unique positive even integer putting x in `[0,1)`; if `0<x<1`, subtract the unique positive even integer from `1/x` putting it in `(−1,0)`, and invert. Failure of existence rejects. The larger absolute coordinate strictly drops at each division, and the final row must be `(1,0)`. Use the same rule with the second coordinate negated for Y.

**Sufficiency.** If both tests pass, form `X=D⁻¹ Y M`. Its first row is exactly `(a,b)`, so it is integral, determinant one with off-diagonals even, hence `X=A^u W` for an integer u. In fact `u>0`. The bound `|e|=|a|(K−h x)>1` excludes pure `B⁻¹` powers. Thus with `g₀=Y₂₁`, `0<g₀/e<1` by the continuant recurrence (read the first-column ratio, starting with the leftmost doubled shear). More explicitly `e/g₀` is the negative continued fraction of the doubled powers from the left through the last `A⁻¹`, hence `>1`. If c denotes the lower-left entry of X, then

    c/a=p g₀/e−h/(e a)>0,

since `|g₀ a|≥1` and `p≥2h+1`. The corresponding ratio of W is nonpositive (zero for a pure B or the identity, otherwise the negative reciprocal of the analogous continued fraction), so u is positive. Both words are legal: the endpoint (1) is an open overlap, and a generic geodesic between the initial and endpoint cells reads these reduced words on the two free tile trees, as in EISEN §10. A common slit cannot be traversed with the required signs. Thus the procedure reconstructs an actual half-path and **all** half-word pairs are obtained. Its cost after doubling is `(l+m)/2` if the letters at the join of `X Yᵀ` differ, `(l+m−1)/2` otherwise, by the number of B-runs in this A-starting and A-ending word. No bound on how many rows to try follows just from Euclid.

**Product law.** Put `α=U−h, β=K−h, n=α+β=2Q`. Define

    s=1/(1−x),       t=1/(1+y).

Then

    (n s−α)(n t−β)=p,        n s−α>0,    n t−β>0.                    (6)

Indeed `y=(U x−h)/(K−h x)`, hence `n s−α=(β+α x)/(1−x)>0` by `1+y>0`, and `t=(β s+h)/(n s−α)`. Now `s≤l+1`, `t≤m+1` by the all-2 comparison. In detail the reciprocal of a nonzero ratio of magnitude less than one is, up to sign, a negative continued fraction of all the relevant doubled digits in reverse. For d digits it is ≥`(d+1)/d`, by monotonicity. More precisely for nonnegative x, `⌊s⌋−1` counts the complete terminal unit runs among the l, and for negative y the same holds with t,m. In the reversed fraction each initial digit 2 adds 1 to `1/(1−1/CF)` by substitution, a digit ≥4 at the head gives a result in `(1,3/2)`, and an empty tail gives 1. For negative x or positive y the respective parameter is `<1/2`. If the central letters agree, either x is negative (join at B) or y positive (join at A), so the savings in that parameter exceed the one merged run. Consequently `s+t≤2ν(J J*)+2`, and AM–GM in (6) gives (2). In particular large cost at this cusp is not inferred just from the size of the entries: **long alternating terminal words** are forced.

**The first possible cost at `U≥K`.** Here `x<−1` is impossible since `β+α x` would be negative. Thus `l` is even. Also `m≥2` by the strict bound on `|e|`. If `y>1` then `m≥3` is odd and `l≥2` since at `x=0` the ratio y is negative. Thus cost one requires `l=0,m=2`, and conversely. This means

    r_M=1  iff  2h | K+1                 (h>0, U≥K).                  (7)

In fact (5) is then `(-K,h)`, the row of `B^(−h/2) A^(−(K+1)/(2h))`. In particular changing the initial power or attempting more than one choice of row cannot produce a missing unit-cost path at a prescribed such cell. In N of (4) the payment would require `|U−K| | Q+1`. That extra condition is not used in the descent.

## 3. Backward anchors at a prescribed small diagonal

We prove B. Use the same bounded-digit Cantor set as FLOW §13 (EISEN §11 Step 3 with finite blocking, WINDSEMI §19.6). Its fixed cylinder exponent δ can be chosen strictly above `19/23` and below 1. For any large H it gives `≫H^δ` points x in a fixed compact subinterval of `(0,1)` separated by `C/H`, for any fixed C (thin by a constant). They have uniformly bounded even negative digits and bounded runs of digit 2. In particular `|u x+v|≫1/|u|` for integers `u≠0,v` by MINWIND §8.2. The letter x now denotes a Cantor point, not the row ratio in §2.

Choose one lift of M to the signed cover, and work in its two local charts `z` on f and `g=M z` on the original g plane. Set

    H=p/K²,      a=h/K ∈ (−1,1),     w=−1/z,
    g=a−H/(w−a),                    w=a−H/(g−a).                      (8)

Here H tends to infinity uniformly by the size assumption. The fixed point has `w=g=a+i√H`. In these charts we produce paths **backwards from M**, so f reads inverse A (right translations in w), and the g word must use positive A,B. Choose `y=x−4`, `d=a−y∈(2,5)`. First go horizontally in g to `y+i√H` and then vertically down at real part y, to a height t between `L/H` and `2L/H` for a sufficiently large fixed L. The first piece reads two B's on g. After recentering by those B's the vertical ray tends to x and reads only positive syllables by the reflected vertical-ray argument of EISEN §11 Step 3. There are `O(log H)` switches by the convergent growth there. In w on the first piece the real part increases (`H u/(u²+H)` increases up to `u=d` for large H) and height stays `≫√H`. On the second piece

    Re w=a+H d/(d²+t²),        Im w=H t/(d²+t²).

Take `L>25`. As t decreases the real part increases and the height stays `≥(L/25)(1−o(1))>1` (use the lesser endpoint height). Thus f crosses only verticals, reading `A⁻¹` throughout. All crossings are backwards on both systems, so none can be common. Generic perturbations avoid crossing vertices; endpoints can be chosen off all slits.

At the end `Re w=a+H/d+O_L(1/H)`, and `Im w` is bounded above and below by fixed multiples of L. Thus the f tile from M has label obtained by right multiplication by `A^(−j)`, `2j=a+H/d+O(1)`. We may use **all** the bounded additional shifts `j→j+i`, `0≤i≤J₀`, of MINWIND §8.2. To see it, on the g ray choose t in the stated band at uniform positive distance from all g slits. Such clearance is possible uniformly for large H: by bad approximation all points of these shifted rays with height ≤1 are in one compact modulo `Γ(2)`, by the height formula in MINWIND §8.2. Otherwise a limit of segments of length `log 2` would lie entirely on a slit and the full extended limiting geodesic would stay in that compact, impossible for a cusp-to-cusp slit (the same compact works after any fixed enlargement in geodesic time). This argument gives a clearance independent of fixed L as the height band tends to zero. Travel horizontally right by `2i` on w; the hyperbolic distance traversed is `O(J₀/L)`, hence no g slit is crossed for large enough L. The points in their recentered f charts stay in a fixed compact. By taking C large in the spacing of x, all shifted j's for different x are distinct by (8). They lie in `(0,p)` as `H≤p`, `d>2`. The starting f label has row line `[−h:−K]` modulo p with `p∤K`, so the j's give distinct f labels even downstairs.

## 4. Why these anchors pass the strong comparisons

The extra issue beyond compactness is proximity to nearly aligned slits in the two charts. Use MINWIND §§8.1–3 exactly with the following check. At these f tiles the row lattices are

    Λ=p^(−1/2) ℤ² M A^(−j),

since left multiplication by the old g chart does not change the lattice. For integers u,v a normalized row of this lattice (using `−M`) satisfies

    V₂=(u a+v)/√H,
    V₁=√H u−(2j−a)V₂=−√H (u y+v)/d+O(|V₂|).                        (9)

The first equality for `V₁` uses `U=(p+h²)/K`, hence `uU+vh=up/K+h(ua+v)`; the second uses `2j−a=H/d+O(1)`. This holds also after any of the fixed shifts. No bounded nonzero rows with `V₂=o(1)` are possible as p tends to infinity. Indeed `u a+v=o(√H)`, `u y+v=O(1/√H)` would give `u d=(u a+v)−(u y+v)=o(√H)`, hence `u=o(√H)` since `d>2`, contradicting bad approximation for nonzero u, and forcing v zero when u is zero. In particular the lattices stay compact and no limiting lattice has a nonzero horizontal row.

For clarity, fix the comparison walk length and `J₀=2|B_l|+1` of MINWIND §8.1–2 (l here is the fixed walk length, `B_l` its finite direction set). Fix L and the compacts just used. The forward anchors from `O₊` of FLOW §2,13 and all the new shifts pass condition 1 for sufficiently small absolute η by (9) and the old no-horizontal property. After fixing the comparison paths and R in MINWIND §8.3, they pass condition 2 with small enough neighborhoods, since each excluded center lattice has a horizontal row. For small enough direction threshold at least one of the shifts per anchor passes condition 3: otherwise in a limit each of the shifts hits an exact direction of `B_l` with a bounded nonzero row. There are at most two rational directions in the unshifted limit lattice, since three would make it rational up to scaling (MINWIND §8.1); neither is horizontal, so each hits the finite set under at most `|B_l|` shifts. This proves retention with uniform fixed constants. Distinct signed labels can be kept for the two lists together by thinning: for two lists with at least N distinct labels each, take half of N in the first, then half in the second avoiding those. Choose the forward list with its original g prefix separation (WINDSEMI §19.7) before this thinning. Anchors on the new list lead **to** the chosen lift by reversing the paths of §3.

## 5. Distance transfer

Here are the quantitative details of the invocation of FLOW to allow this new terminal condition. Pick a fixed exponent `d₀` strictly between `δ_θ` and `(1−2θ)δ`. Each list has `≫p^d₀` distinct retained anchors since the terminal count is `≫(p/K²)^δ`. Use lists of equal size `≍p^d₀`. For any cut containing at least half the first and excluding at least half the second, the retained-label expansion and strong comparison paths of MINWIND §8 and WINDSEMI §19.3 give `≫p^d₀` segments crossing the cut in either direction combined, in fixed compacts, with each crossing-end determinant `≍√p`. This argument uses only the anchor labels in the retained set and the compact location of their points: assign these points as the label anchors and choose the other anchors generically in the fixed comparison compact. The bounded walk-length comparisons intersect each segment with bounded multiplicity. There is no assumption that the new anchors are at the base portal or that M belongs to the retained comparison graph.

Apply FLOW §§3–8,13 with `d₀` in place of its supply exponent. In particular (6) there follows from the preceding strong comparisons, and the general estimates through (14) are independent of the anchor families. The binding size condition is `d₀>1/5`, satisfied since `d₀>.36·19/23`. Choose `0<ε<(1−d₀)/1000` as in FLOW §8.5, sufficiently small that `T=p^((1−d₀)/4+ε)` and `A=cT` are below `p^.2` as required in FLOW §§5,8.2. The exception term `p^(1+ε)/T⁴=o(p^d₀)`. With ε further decreased, the weight gives outward mass Z and total outgoing volume V satisfying on these cuts S

    Z ≫ p^d₀,      min(V(S),V(Sᶜ)) ≪ p^((1−d₀)/4+67ε) Z.

This is the local imbalance and volume argument (14), including the explicit power ledger of FLOW §8.5. By FLOW §7's integral residual flow argument there are `≫p^d₀` directed paths with distinct initial and terminal anchors and `O(p^σ_θ)` edges on their middles. Indeed the unit attachments have zero cost; at flow values below a sufficiently small constant times `p^d₀`, a residual distance cut separating the external source and sink is substantial and loses at most that many bounded-weight arcs. The two displayed bounds give `O(p^((1−d₀)/4+67ε) log p)` distance by the dyadic layer argument there, absorbed by `p^σ_θ`. Attaching the old and new arms costs `O(log p)` switches including joins. Project and follow each J by its star, doubling its switch count up to two joining switches. The winding is odd by (1), and the initial g prefixes remain prefix-free. Pigeonhole over the winding values to obtain the asserted common cost and multiplicity. This uses a supply argument, **not** subtraction of windings on paths whose endpoints merely agree in projection.

## 6. Existence and gap

Relative to Dirichlet GRH there is a prime `q≡3 mod 4` with `χ_p(q)=−1`, `q≤(log p)^5` at all sufficiently large `p≡1 (4)` prime. For instance expand `(1−χ₄)(1−χ_p)/4` on units in the von Mangoldt sum to x. All three nonprincipal characters have conductor ≤`4p`; the GRH bounds `O(√x log²(4px))` and the ordinary prime number theorem give positive mass even after discarding prime powers and the primes dividing `4p` at `x=(log p)^5`. Thus `−p` is a square modulo q by reciprocity. Choose the even representative `h`, `0<h<q`, of one of the roots; `K=q, U=(p+h²)/q` satisfy (1). Hence B gives the symmetric bound and prescription for this q. At `p≡1 (8)` the inverse construction of (4), using `U₀=(U+K+2h)/2, K₀=(U+K−2h)/2, h₀=(U−K)/2`, gives a cell (1) with corner parameter q by the same argument; the comparison therefore has an input at each such sufficiently large p. **Neither** the comparison nor the prescribed-cell bound needs GRH once the corresponding cells are given.

For existence at the weaker size `K≤p^.32`, this note did not independently verify the unconditional least-prime input. See instead [FREEFORM](FREEFORM.md) §§1,3,5 for an unconditional supply at `p≡1 (8)` near `p^(1/4+η)`, via Burgess and Siegel. Its small U can be used as K in (1) by interchanging the two diagonal magnitudes to form a new cell; no invariance of the cost under that interchange is needed. FREEFORM also obtains its own stronger supply bound by combining many endpoints.

At the new small diagonal (7) is sharp. For instance `p=3361` has `K=11, h=4, U=307`, and `8∤12`. Better access to that very center cannot give a unit-cost symmetric path through it. The exact barrier at such K is `K | p+h²` with the extra `2h | K+1`; controlling the sign and making the Euclidean path short did not supply that divisibility. Nor is reversing the dyadic comparison another decrease. A further step would need a different center change, or a switch to an asymmetric Type II or Type I payment. No hypothesis that any minimum at a prescribed cell coincides with the global minimum has been used.

## 7. R2: a local phase lemma for the rational limits of aligned slits

This argument is separate from §§1–6. Use **two original charts**, each with the open standard quadrangle `P` of vertices `0,1,∞,−1`. Now `M∈SL₂(ℝ)` is a normalized transition, so the open cell in the first chart is `P ∩ M⁻¹P`. Allow it to be empty. A port is one of the four labeled sides of P in either chart, restricted to where the other chart is in the open quadrangle. Thus each nonempty port is a single open segment, possibly unbounded, by convexity. A shared boundary on both sides is not a port. Use the crossing directions of EISEN §8 (left to right across the oriented slits): on f the arrows point to color 1, on g away from color 1. Color means a primitive cusp column mod 2, with `1=(1,1)`. A **type** here means color 1 versus the other two colors together, not F-type versus G-type at prime level.

Use the phase `b₀=B_f+B_g` of UNWIND §2, with the second summand evaluated at the M-image. For a cusp v, set `Y_v(z)=Im z/|det(v,(z,1))|²`; `B` in its chart is `±log Y_v` when `Y_v>1`, with plus at an arrow target and minus at a source, and zero outside these open horoballs. Along a slit in its arrow direction the chart's own B is log ordinate after straightening the source to 0 and the target to ∞, and the sum is continuous nondecreasing. These statements also hold for real M: the other B is 1-Lipschitz. Within a closed quadrangle only its four vertex heights can exceed 1, as follows also by splitting into the two standard Farey triangles. Indeed an open horoball above height one at ∞ meets only triangles incident to ∞ (all nonvertical Farey sides have height at most 1/2), and we can straighten any other cusp first.

At level u a port is active if it contains a point with `b₀=u`. Work on `|u|≤R`, R fixed. Choose a fixed transcendental `D>100 exp(R)`. A point of the level is **high** for the arc rule if its two chart heights exceed 1, their product exceeds D and the two corresponding cusp columns have normalized determinant `0<h<1/(2√D)` in the common plane. That is, for cusp straightenings of those vertices to ∞, h is the magnitude of the lower left entry of the resulting transition. Both heights then exceed 10 and the signs are opposite. Pair consecutive high crossings on the same directed high arc within the cell as in UNWIND (3). Pair the remaining incoming and outgoing active ports in fixed label order. Only generic levels are used below.

**Hypothesis on C.** Let `C=L/√det L`, with L primitive integral and `det L>0`. Somewhere in the two full tessellations C carries one f slit exactly onto a g slit with the color-1 end mapped to the color-1 end. This need not be a side of either displayed quadrangle. Equivalently for this hypothesis one can change charts by arbitrary level-two matrices on both sides and then exhibit the match.

**Type check (suggested by FREEFORM).** Every exact coincidence of slits for C then has opposite arrows, including any between the displayed sides. Indeed if `det L` is odd the induced permutation mod 2 fixes color 1. Otherwise L mod 2 has rank one. On any matched slit exactly one endpoint has kernel color: they have different colors, and two nonkernel columns would both have the same image color, that of the image line, even after primitive reduction. If the kernel color is 1, the given match shows the image line is not 1, and all matches send the kernel end to 1. Otherwise that given match shows the image line is 1, and on every match it is the nonkernel end that has color 1 and maps to 1. The argument does not assert type preservation at arbitrary cusps.

**Stability theorem.** For any finite list of such C there is a finite exceptional set of phases. Delete arbitrary open neighborhoods of these phases, with as little total length as desired. For M sufficiently near C and u in the remaining closed band:

1. The set of active ports and their incoming/outgoing labels are exactly those for C at u, including in degenerating cells. Each active point is unique.
2. The high-arc prescription and the whole ordered pairing are the same as for C at u. The determinant h of every incident high crossing is bounded away from zero (one may take half the least positive value on the finite list of cusp pairs at the centers, or any positive constant if there are none).

The neighborhoods in matrix space can depend on the deleted phase neighborhoods. The theorem does not require the phase to be the same on different applications. Within any component of the band avoiding the exceptional phases, at C the discrete data are constant. No uniformity over unbounded lists is claimed.

## 8. Escapes, collisions and active sides

Here is the finite exceptional list, taking unions over the given centers:

* For every pair of vertices of the two quadrangles identified at C with opposite signs, take the limiting signed log height ratio. In cusp straightenings with transition `[a,b;0,d]`, it is `±log d²`, using the f sign.
* Take the phases of all transverse side intersections and of any coincident sides. On the latter the phase is constant, since the arrows are opposite by §7 and the two B's change at opposite unit speeds.
* Include all constant pieces of the phase on either side restricted to the opposite closed quadrangle, and phases of side points with the two vertex heights above 1 and product D. For finiteness, straighten the side from source 0 to target ∞ and put `z=i t` there. Its own B is `log t`. A vertex height in the other chart has the form `t/(c²t²+d²)` after straightening that vertex; use the inverse transition for the reversed roles. Thus the phase is one of `log t`, `log t ± log(t/(c²t²+d²))` on finitely many intervals, each piece constant or strictly increasing. Boundaries between pieces cause no difficulty; one may include those values as well. At a product-D point the product is either `t²/(c²t²+d²)` or `1/(c²t²+d²)` since the side's high end is one of its two ideal endpoints. Neither can be identically D: the squares of all chart entries at C are rational. This proves finiteness. For the same reason no pair at C has `h=1/(2√D)`.

**Escape calculation.** Suppose `M_i→C` and points in the closed overlaps at phases `u_i→u` escape a compact exhaustion of the plane. Pass to a subsequence tending to an ideal vertex in each quadrangle; these are identified by C. In fixed cusp charts the points have coordinates `z_i=x_i+iY_i`, `w_i=(a_i z_i+b_i)/(c_i z_i+d_i)` with bounded real parts and both heights tending to infinity. Here i in `iY_i` denotes the imaginary unit. The transition tends to `[a,b;0,d]`, `ad=1`. For bounded phase the signs must be opposite. Boundedness of `Re w_i` implies

    |a_i c_i| Y_i² ≪ 1+c_i² Y_i²,          |c_i| Y_i² ≪ 1,

by expanding its numerator `(a_i x_i+b_i)(c_i x_i+d_i)+a_i c_i Y_i²` and absorbing since `a≠0, c_i→0`. Thus `Y_i/Im w_i=|c_i z_i+d_i|²→d²`, giving precisely the first exceptional value above. At a bounded point of a putative high pair with `h_i→0` the same conclusion follows from this ratio immediately, since the heights there stay above 10 and the signs are opposite. Therefore outside the deleted neighborhoods all active points stay in a compact part of both planes, and zero determinants at C cannot generate incident high crossings under perturbation.

**Port stability.** In any contradicting sequence take a limiting phase u in the remaining closed band. A limit of active points exists by the escape calculation and cannot be on a side of the other quadrangle: any such meeting is a coincidence or a transverse crossing, already excluded. Thus it gives an actual active port at C. Conversely at an active port at `(C,u)` take two nearby points on either side inside the opposite quadrangle, with strictly bracketing phases (no plateau). They remain bracketing under small changes of M and u, so activity persists. If two different points on that port at nearby parameters had the same phase, monotonicity would give a plateau. The side formulas show such a plateau requires `c=0` or `d=0` in one of the finitely many other vertex charts and has value given by the corresponding nonzero coefficient. Passing to the limit would give a constant-piece value at C, or the end of such a piece. More explicitly the plateau can be sampled at a point with the other height above 1; if the limiting height equals 1, this is a piece boundary on the displayed side at C, also excluded. The incoming/outgoing choice depends only on the side. This proves item 1, including when there is no open limiting overlap, by applying the same argument to the constant sequence of matrices C as well as to `M_i`.

## 9. Pairing stability

For phases in question the incoming and outgoing counts match. Trace the boundary of the overlap, oriented with the cell on the left. Crossings of the phase from below to above and from above to below give opposite port directions, and there are equally many. Indeed the phase is continuous at finite vertices. At a shared ideal vertex the two limits agree, finite for opposite signs by the ratio calculation, or the same signed infinity otherwise. A coincident boundary at C is constant at an excluded phase. For nearby M the same reasoning applies: there cannot be a coincident boundary with aligned arrows, by finiteness of the side list and the hypothesis at C. Opposite-arrow coincidences stay off the remaining band by continuity of their constant values; a shared cusp ratio also stays off that band. If the open overlap is empty there is nothing to pair.

Every high port keeps its ordered pair of cusps under sufficiently small changes, and nonhigh active ports remain nonhigh. To see this take subsequences as in §8: high points have both heights above 10, so no change of the maximizing vertices is possible there. Product D and equality at the h cutoff were excluded, and a limiting zero h on a high pair is impossible by §8. The positive lower bound on h now follows from the finite lists.

For each ordered high cusp pair there are at most two such ports, and if two they must be paired. Indeed after real translations in the cusp charts the map is `z↦−1/(h² z)`. At fixed phase the high arc is the single semicircle portion `h² |z|²=exp(±u), sin²(arg z)>D h²`. In the two charts the real coordinates vary strictly monotonically in opposite senses. Both heights exceed 10, so the only quadrangle boundaries there are the two verticals in each cusp strip. The portion inside both open strips is an interval. Thus two port points are its consecutive ends inside the high arc; they give the directed traverse by the opposite signs, as in UNWIND §2. One port alone gives no internal high pair. In particular this prescription is determined by the high port data, with no numerical comparison of two nearly equal crossing times. The ordered pairing of the remainder is now fixed. This proves item 2 and local constancy in phase by the same bracketing argument.

## 10. Why the type hypothesis matters

The unrestricted statement about the eight literal ports would be false. Take `C=[0,1;−1,1]`, sending the f side `0→1` to the g vertical `1→∞` with **aligned** arrows and the two interiors on the left. Indeed `z=i t/(1+i t)` maps to `1+i t` and `b₀=2 log t`. At `M=[1,ε;0,1] C` with small negative ε, the f side is inside the g quadrangle at heights near 1 and crosses phase zero there, whereas the g side is outside the f half-plane. With small positive ε the roles reverse. Strict bracketing around the limiting points proves the same statement throughout a fixed interval of phases around zero, uniformly for small nonzero ε. Thus no deletion of arbitrarily small total phase length fixes the literal port problem in this generality.

These open perturbations can even be approached by genuine normalized prime charts. Fix either perturbation and a sufficiently small open neighborhood preserving the indicated port test. For each sufficiently large prime `p≡1 (4)` take an even c nearest `−√p`, `m=2|c|`. Seek integers a,d in fixed small intervals of length `≍√p` around `−ε√p, (1+ε)√p` with `a≡1 (4)` and `a d≡p (m)`. Then `d≡1 (4)`, `b=(a d−p)/c` is even and `[a,b;c,d]/√p` lies in the indicated neighborhood by continuity, taking the intervals sufficiently short. Existence follows by the standard incomplete Kloosterman estimate: split the indicator of `a≡1 (4)` into its four additive modes modulo m, since `4|m`. Equivalently expand each interval indicator first, summing over units `a≡1 (4)` and substituting `d=p/a` modulo m. The constant term is `φ(m)/2` times the two relative lengths. For the nonconstant terms the Weil–Estermann bound gives `O(m^(1/2+o(1)))`: for frequencies r,s on the two intervals the complete sum is bounded by `τ(m)√(m gcd(r+j m/4,s,m))` for each `0≤j≤3`. For `s≠0` use `gcd(s,m)` and the coefficient bound `O(1/(1+|s|))` at centered frequencies; for `s=0,r≠0` use `gcd(r+j m/4,m)≤4 gcd(r,m)`. Indeed summing `√gcd(s,m)/|s|` costs at most `τ(m) O(log m)` by summing over divisors. This error is smaller than the main term. The simultaneous chart construction after (1) uses only the row line, the parity and diagonal classes and the determinant, so applies to these matrices too. The strict bracketing gives actual open overlap. This is a counterexample to dropping the type hypothesis, not to the required restricted lemma.
