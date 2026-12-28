# REDUCE — comparing doubled minima at two dyadic Fricke midpoints

## §0

Result: For sufficiently large primes `p≡1 (8)` a near-corner negative Fricke cell M of parameter `Q≤p^.32` has `r_M>r_N` for its §1 dyadic neighbor N, where `r_M` is the minimum odd winding of `J J*` over directed `J: O→M`. For sufficiently large primes `p≡1 (4)`, at every prescribed negative cell with `K≤(log p)^B₀` and either prescribed lift, there are `≫p^(18/23)` distinct symmetric returns at a common odd cost `≪p^(1/23)` (ineffective; constants may depend on fixed `B₀`). Only existence of a cell with polylogarithmic K at every such prime uses Dirichlet GRH here.

Label: PROVED rel. [THREE](../z122/THREE.md) §8, [EISEN](../z114/EISEN.md) §§5,6,8,10–11, [MINWIND](../z115/MINWIND.md) §8, [WINDSEMI](../z116/WINDSEMI.md) §§19.1,19.3,19.5–7 and [FLOW](../z120/FLOW.md) §§0,2–8,13 (including erratum; Bourgain–Gamburd, classical theta inputs and [UNWIND](../z120/UNWIND.md) §4 pressure, replayed in FLOW §13). Existence of a polylogarithmic diagonal additionally relative to Dirichlet GRH (Lean-checked, unrefereed, [LIT_SCOUT](../z84/LIT_SCOUT.md) §2; deduction here not formalized) and the standard GRH prime number theorem for characters. Ineffective constants. No priority claim.

Scope: Full, undeleted graph. Minimum **among returns made by doubling a path to the specified cell**, not the global minimum. No descent at an arbitrary cell. Symmetric cost one with the midpoint allowed to vary is exactly `II₁`, not full Type II. No numerical control on the asymptotic bounds of §§3–5. No ES proof or eventual ES claim.

Review: cross-model [Opus B](../../data/z123/xreview/REVIEW_REDUCE_OPUSB.md) (`16437c26b`, reviewing `abb95db84`), ACCEPT-WITH-FIXES, R1–R7 addressed. Checked §§3–5 line by line, including chart algebra, backward reading, uniformity, retention, FLOW transfer hypotheses and pressure spot checks; also §1 dyadic algebra and §6 GRH existence. Did not check §2 (including (2)), reprove upstream expansion or audit FLOW internally beyond the transfer; clearance by reading. Separate main review pending.

Triage: BARRIER-SCOPED for the non-iterating fixed-cell comparison. B is a property extension to a prescribed midpoint and lift, not an unrestricted exponent improvement.

STATUS delta: none proposed separately. Optional clause for §1B odd winding after review: PROVED rel. z120 inputs and, **only for existence of a polylogarithmic K**, Dirichlet GRH: the same exponents `1/23,18/23` hold with Fricke symmetry through any prescribed negative midpoint with polylogarithmic K and either lift at sufficiently large primes `1 mod 4` (`notes/z123/REDUCE.md` §§3–6). Symmetric cost one is exactly `II₁`, already false at 13, 37, 97, 3361.

| Screen | Check |
|---|---|
| F1 odd squares | The signed cover changes sheet on the doubled paths; this fails at squares. A unit square cannot supply `Q≡3 (4)` with `−p` square mod Q. |
| F2 numerator 8 | Two width-two generators; at 241 the symmetric unit-cost criterion does not impose an even ET multiplier (e.g. `K=7,h=2` gives multiplier 1). 131 outside the prime class. |
| F3 4545 | Prime-field tile labels, their bounded multiplicity, the two types of cusps in the slit geometry and the congruence expansion are prime-level inputs. An odd path alone need not pay there. |
| F4 restricted | No assumption of ★, of a paying even donor, or of symmetric one at the `II₁` zeros 13, 37, 97, 181, 193, 3361. The short *odd* symmetric paths, even when supplied on both lifts, do not imply one. |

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

**Descent.** Take `p≡1 (8)`. At any M with `Q≤p^.32` put

    N = −[(U+K+2|h|)/2, (U−K)/2; (U−K)/2, Q].                          (4)

This is the dyadic change of basis to the sum and difference, scaling the form by 1/2, allowing a sign change. It satisfies (1). Indeed `U=K` would force `U−|h|=1, U=(p+1)/2≡1 (4)` by primality, impossible. Write `a=U−|h|`, `b=K−|h|`; the off-diagonal has absolute value `|a−b|/2<Q` and is even. By `2Q U=p+a²≡2 (8)`, `Q≡3 (4)`. The two new diagonal magnitudes differ by `2|h|≡0 (4)` and the determinant is unchanged. For sufficiently large p,

    r_N ≪ p^(.176) < (√p/Q−1)/2 ≤ r_M,

since `σ_.32=(1−.36·19/23)/4<.176` and `.5−.32=.18`. The strict inequality holds also for the actual constructed common cost with its implied constant. This is a fixed-p comparison, even if the input is *shortest* through M. It does not use a loan from that input or require `r_M=r`. It does **not** act again on N by the same argument: the corner parameter of N is `min(U,K)`, while `U,K>|h|=(p−ab)/(2Q)≥(p−Q²)/(2Q)`.

## 2. Two even Euclidean tests, and the long compulsory endings

Tape exchange (SPLICE §1 in [z120](../z120/SPLICE.md), undo normalization) sends M to `p E M⁻¹ E` with `E=[0,1;1,0]`, changing the sign of h and preserving cost. Take `h>0`. Write the first rows of X,Y as `(a,b),(e,f)` respectively, so

    (e,f)=(−Ka+h b,h a−U b).                                         (5)

Here X starts A and Y starts `B⁻¹`; both are nonempty by THREE §8. Let l count runs of X *after* the initial A-run and m **all** runs of Y. Then

    x=b/a ∈ [0,1) ∪ (−∞,−1),       y=f/e ∈ (−1,0) ∪ (1,∞).

Indeed the first row starts with ratio zero and the changes on X are `x→x−2v` at B and `x→x/(1+2v x)` at A, v the positive exponent. On Y use `−y` in the same recurrence. Nonnegative x corresponds to even l, negative y to even m. The paired cuts here are not subject to a matching heuristic: in the exact row test one tries primitive `(a,b)` with `a≡1 (4)` and b even. Test `(a,b)` as the first row of a word W starting B (or empty), and (5) as first row of a nonempty word Y starting `B⁻¹` in the g alphabet. These are signed even Euclidean divisions with **no** free terminal quotient. For example on X if `x<−1`, add the unique positive even integer putting x in `[0,1)`; if `0<x<1`, subtract the unique positive even integer from `1/x` putting it in `(−1,0)`, and invert. Failure of existence rejects. The larger absolute coordinate strictly drops at each division, and the final row must be `(1,0)`. Use the same rule with the second coordinate negated for Y.

**Sufficiency.** If both tests pass, form `X=D⁻¹ Y M`. Its first row is exactly `(a,b)`, so it is integral, determinant one with off-diagonals even, hence `X=A^u W` for an integer u. In fact `u>0`. The bound `|e|=|a|(K−h x)>1` excludes pure `B⁻¹` powers. Thus if g denotes the lower-left entry of Y, `0<g/e<1` by the continuant recurrence (read the first-column ratio, starting with the leftmost doubled shear). More explicitly `e/g` is the negative continued fraction of the doubled powers from the left through the last `A⁻¹`, hence `>1`. If c denotes the lower-left entry of X, then

    c/a=p g/e−h/(e a)>0,

since `|g a|≥1` and `p≥2h+1`. The corresponding ratio of W is nonpositive (zero for a pure B or the identity, otherwise the negative reciprocal of the analogous continued fraction), so u is positive. Both words are legal: the endpoint (1) is an open overlap, and a generic geodesic between the initial and endpoint cells reads these reduced words on the two free tile trees, as in EISEN §10. A common slit cannot be traversed with the required signs. Thus the procedure reconstructs an actual half-path and **all** half-word pairs are obtained. Its cost after doubling is `(l+m)/2` if the letters at the join of `X Yᵀ` differ, `(l+m−1)/2` otherwise, by the number of B-runs in this A-starting and A-ending word. No bound on how many rows to try follows just from Euclid.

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

Relative to Dirichlet GRH there is a prime `q≡3 mod 4` with `χ_p(q)=−1`, `q≤(log p)^5` at all sufficiently large `p≡1 (4)` prime. For instance expand `(1−χ₄)(1−χ_p)/4` on units in the von Mangoldt sum to x. All three nonprincipal characters have conductor ≤`4p`; the GRH bounds `O(√x log²(4px))` and the ordinary prime number theorem give positive mass even after discarding prime powers and the primes dividing `4p` at `x=(log p)^5`. Thus `−p` is a square modulo q by reciprocity. Choose the even representative `h`, `0<h<q`, of one of the roots; `K=q, U=(p+h²)/q` satisfy (1). Hence B gives the symmetric bound and prescription for this q. At `p≡1 (8)` the inverse construction of (4), using `U₀=(U+K+2h)/2, K₀=(U+K−2h)/2, h₀=(U−K)/2`, gives a cell (1) with corner parameter q by the same argument; the descent therefore has an input at each such sufficiently large p. **Neither** the descent nor the prescribed-cell bound needs GRH once the corresponding cells are given.

At the new small diagonal (7) is sharp. For instance `p=3361` has `K=11, h=4, U=307`, and `8∤12`. Better access to that very center cannot give a unit-cost symmetric path through it. The exact barrier at such K is `K | p+h²` with the extra `2h | K+1`; controlling the sign and making the Euclidean path short did not supply that divisibility. Nor is the reciprocal of the dyadic descent another decrease. A further step would need a different center change, or a switch to an asymmetric Type II or Type I payment. No hypothesis that any minimum at a prescribed cell coincides with the global minimum has been used.
