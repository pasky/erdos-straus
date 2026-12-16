# RAW — changing both ends of a square-root descent at one prime

## §0

Result: At each prime p ≡ 1 mod 4, all p-unit Type II root labels (1) lie in one component under positive moves retaining x or Y; in particular a single split launch suffices to reach *any existing* paid label.
Result (payment): A positive window with `k=4x−p | u+v`, coprime u,v and `uv|x²` descends to an ordinary Type II solution if `x·gcd(uv,x)/(uv)>p/4` (§14). The launch need not itself be paid or bounded. Real-order payment criteria in §§11–12.
Label: PROVED (relative to the classical inputs in §§2,5–7, including spin strong approximation and the congruence spectral gap; §§8–12 and §14 descent elementary); CONDITIONAL illustrations in §§13–14 on the unverified EMW inputs to DRIFT §9; Assessment on the missing descent.
Scope: Ordinary primes, unrestricted-height auxiliary labels for Type II at numerator four. Here p-unit means p∤x; intermediates need not be p-unit. No existence of a paid label (`h=1`) follows from connectedness. No proof or disproof of ordinary ES.
Review: internal hostile Astra, data/z112/xreview/REVIEW_RAW.md, same model, cross-lab review owed.
Triage: NULL
STATUS delta: none

The aim is the positive integral equation `4/p=1/x+1/y+1/z`. A solution at any prime divisor of n scales to n, but conversely a solution at a multiple need not descend. The prime 2 has `(1,2,2)`, and `p≡3 mod 4` has `((p+1)/4,p(p+1)/2,p(p+1)/2)`. The real target is the hard primes in `STATUS.md`. We work on Type II only: failure to get this stronger target would not disprove ES.

## 1. Three possible moves

Use positive integers throughout. A label at p satisfies

```
  4ebtf = pf + b + t h².                                           (1)
  x = ebt,   Y = eft,    k = 4x−p,   A = 4Y−1,   S = 4ebf−h².
  kf = b+t h²,     Ab = pf+t h²,     St = pf+b,
  kA = p+4et²h²,   kS = p h²+4eb²,   AS = h²+4ep f².
```

The last two lines follow by multiplication. In particular k,A,S are positive. The corresponding equation is

```
  4/p = 1/x + 1/(pY) + h²/(pebf).
```

A **paid** label means `h=1`. This is the Type II equation of [z84 GEOM_LATTICE §2](../z84/GEOM_LATTICE.md), there `d=t`. A label need not be normalized and h need not be the exact root of a reduced denominator. The moves allow *all* changes retaining x, retaining Y, or retaining the ray `x:Y=b:f`. In particular they are not restricted to the two conic exchanges of [z84 CAP_TO_ZERO §1](../z84/CAP_TO_ZERO.md) or to a fixed quadratic field. For the first two moves the exact tests on a proposed resplitting are respectively

```
  x=ebt,   k | b+t h²;           Y=eft,   A | pf+t h².
```

Use these divisibilities, **not** just the multiplied test on kA when cancellation might fail. For the third, at a *primitive* ray `a:c` the paid test is

```
  some S | pc+a has S ≡ −1 mod 4ac.                                 (2)
```

Indeed `b=ja, f=jc` gives `St=j(pc+a)`; at payment `S=4ej²ac−1` is prime to j. Conversely use `j=1, t=(pc+a)/S, e=(S+1)/(4ac)`. For general h the multiplier j cannot just be cancelled.

Call `e=t=1` a split label. For example take a prime `k≡3 mod 4` with `(p/k)=−1`, let `x=(p+k)/4=b`, choose `h²≡−p/4 mod k` and put `Y=f=(b+h²)/k`. Such k exist by Dirichlet and reciprocity. This is just an initial state. At a paid split label `p+4h²=p+4`, whereas even allowing **all t** at `e=1` misses e.g. 3361 (`GEOM_LATTICE` §§7,12).

**Sign and cut.** If `p∤bt`, (1) forces `(bt/p)=−1`. Indeed k is prime to bt, `−bt≡(th)² mod k`, and

```
     1 = (−bt/k) = (−bt/−p) = −(bt/p)
```

with Kronecker symbols: `k≡−p mod 4bt` (including modulus 8 if bt is even), and `p≡1 mod 4`. Every paid label has `p∤x`: otherwise all three denominators would be multiples of p. Thus in particular it passes the sign test. For a fixed eligible b,t, payment requires `k≤b+t≤bt+1<4bt`: of all windows `k≡−p mod 4bt` **only the least positive one** can work. Moreover it has to divide `b+t`.

## 2. Steering without a height bound

**Proposition (relative to the prime ideal theorem in ray classes).** Start at any split label. For any positive M prime to p, moves retaining either x or Y alone, staying split, reach arbitrarily large prime k′ with `k′≡−p mod 4M`. At that *same* `x′=(p+k′)/4` every pair b,t with `bt|M` and `(bt/p)=−1` can be used as the next pair of a label. The outgoing labels need not have the same h. Intermediates are auxiliary labels (no p-unit condition imposed).

**Proof.** With signed h, the split data are the matrices

```
    G = [ k   2h ]    k,A ≡ 3 mod 4,     det G = p,
        [ 2h   A ]    G positive definite.
```

Conversely set `b=(p+k)/4, f=(A+1)/4`: then `kf=b+h²`. Adding `2j` times column one to column two in the basis (simultaneous row operation on G) sends `h→h+j k` and preserves x; the reverse shear sends `h→h+j A` and preserves Y. Both retain the diagonal classes. A zero h would write the prime p as a product of two integers ≥3. Hence absolute values give legal labels throughout. These operations generate the action of `Γ(2)`: on the primitive first column `(u,v)` of parity `(1,0)`, subtract the nearest even multiple of the smaller entry from the larger. The new absolute value is strictly less than the smaller one by opposite parities. At `(±1,0)` there is just an even shear and possibly `−I`, which acts trivially.

Put `d=4M`. The form `Q(u,v)=k u²+4huv+A v²` takes the unit value `−p mod d` on a vector of parity `(1,0)`. At each odd prime dividing d it is nonsingular and represents every nonzero class (split binary form or finite-field norm); a nonzero partial derivative gives all lifts. At 2 take u odd, v equal to 0 or 2 mod 4, switching the value by 4 mod 8. For `j≥3`, adding `2^(j−1)` to u flips the next bit, modulo `2^(j+1)`. Combine by CRT.

To realize this vector class with prime value, take `O=ℤ[√−p]`, the full ring, and `I=(k,2h+√−p)`. It has norm k, with the displayed generators a ℤ-basis, by the congruence `(2h)²≡−p mod k`. For a representative `(u₀,v₀)` of the class put `α=ku₀+(2h+√−p)v₀`. Then `J₀=(α)I⁻¹` is integral of norm `Q(u₀,v₀)` and is prime to d even if I is not. Choose a prime ideal J of degree one and arbitrarily large norm k′ in its ray class modulo dO (prime ideal theorem in ray classes; degree ≥2 contributes only `O(√X)` up to norm X). Write `J/J₀=(λ)` with `λ≡1` locally modulo dO. Now `λα∈I` and `λα−α∈dI` by localization at each prime, so `λα=ku+(2h+√−p)v` for a vector in the prescribed class. Its Q-value is k′, hence it is primitive. Extend it to a determinant-one basis, adding the first column to the second if needed to get the identity modulo 2. The shears therefore reach k′.

Finally, for each listed b,t take `e=x′/(bt)`. The sign calculation now gives `(−bt/k′)=1`, which at a *prime* gives a root of `t h²≡−b mod k′`; take `f=(b+t h²)/k′`. This proves the proposition. ∎

Thus any prescribed finite set of eligible products, even one chosen after seeing p, is simultaneously accessible. But for `k′>M+1` **none** of those outgoing pairs can be paid. This does not exclude other pairs using new factors of x′. In particular the proposition is not a reduction from the height-restricted target to a local existence theorem.

## 3. An actual descent and its limitation

Here is the reviewer's initial one-step trap at 3361 and a path out. Rows are `(x,Y; h; e,b,t,f)`.

```
  917   3     2      1 917  1 3
  924   3     3      1 308  3 1
  924  84     9     21  11  4 1
  990  90    14     30  11  3 1
  990 198     3      3   5 66 1
  850 170     1      5   5 34 1
```

These six substitutions in (1), and the sequence `Y,x,ray,x,ray` of retained data, suffice to replay it by hand. At the first state `k=307`, possible `b+t` with `bt|917` are `2,8,132,138,918`, missing multiples of k; at `A=11`, `pf+t` for `ft|3` misses 0 mod 11. The primitive ray has `pc+a=11000<4ac−1=11003`. Thus even the three full one-step tests fail. The final row gives `(850,170p,25p)`. This is a path to a known solution, not proof of a global descent.

## 4. Screens and references

|Screen|Check|
|---|---|
|F1 odd squares|The sign calculation for p-unit products would require a negative Jacobi symbol at a square. The split launch prime is unavailable. This does not exclude scaled solutions of the original equation.|
|F2 numerator eight|The data use diagonal classes 3 mod 4 and shifts by even shears, not classes fixed mod 8. Payment at 4 does not impose even normalized level `e gcd(b,t)²` as needed for the Type II doubling test (`GEOM_LATTICE` §4). At 131 and 241, `(e,b,t,f,h)=(1,44,1,1,1)` and `(1,69,1,2,1)` respectively pay at four with odd normalized level; neither supplies eight. The steering theorem itself assumes `p≡1 mod 4`.|
|F3 composite zeros|The proof uses primality, including in the p-unit check and the discriminant. No Type II conclusion at 4545, nor at the composites in `data/z58/screens/`.|
|F4 restricted zeros|No assertion of payment at `e=1`, `f=1` (the star line), `b=1`, or even middle letter. Thus neither the 14 star zeros nor 193,2521,66529 nor the R₈ zeros in `data/z58/screens/` or `FRONTIER.md` §4 contradict the statements. The 3361 example tests a real failure of the fixed field.|

Inputs: [z84 GEOM_LATTICE](../z84/GEOM_LATTICE.md) §§2,4,7,12 for comparison; [LATTICE_MEETING](../../LATTICE_MEETING.md) §§1.1–1.4 for the fixed-field obstruction; [FRONTIER](../../FRONTIER.md) §§2–4,7 for the screens and the distinction from a fixed-level hit. The ray-class prime input is the classical Dirichlet theorem for ray classes in its prime-counting form (equivalently Chebotarev in the ray class field). The proof does not average p, pool factors between unrelated shifts, use a signed ES solution, or infer a point from Brauer nonemptiness. The missing step is the exact moving class at the permitted height (B2), not the quadratic sign or the ability to specify many local conditions (B1/B4). No novelty claim.

## 5. One component — statement and split case

**Theorem.** For a fixed prime `p≡1 mod 4` any two labels (1) with `p∤ebt` are connected by a finite sequence of positive labels in which each step retains x or Y, not necessarily both. No ray moves needed. Internal vertices need not have `p∤ebt`. In particular from a single split launch one can reach every paid label at p, *if there are any*. Theorem and proof are about the unrestricted label graph, not the original integral solution graph, a fixed cap, or a bounded search.

The proof is in two parts: join split labels (even without the p-unit condition); then starting at a general p-unit label, keep x, change h, and resplit at the new Y to a split label. The second part is not an ordinary class-group walk. It changes the quadratic field even if both initial Type II end slices are nonsplit, as can happen at 3361.

**Joining split labels.** Continue §2 in `K=ℚ(√−p)`. For ideals prime to 2 use the ray group `G=Cl₂(K)` modulo `2O`. Two such ideals whose norms agree modulo 4 are in the same class in `G/G²`. Here are details to avoid an extra genus assumption at 2.

Conjugation acts by inversion, since an odd rational norm is 1 mod 2. A 2-torsion class represented by I therefore has `I/Ī=(η)`, with `η≡1 mod 2O` locally. Its norm is 1, so `η=γ/γ̄` by Hilbert 90. The valuation of γ at the prime above 2 is even: `π=1+√−p` has valuation one and

```
  π/π̄ = ((1−p)/2 + √−p)/((1+p)/2) ≡ √−p ≠ 1 mod 2O,
```

whereas conjugation is the identity modulo 2 on local units. Divide γ by a rational power of 2 to make it a unit there. The fractional ideal `I/(γ)` is invariant under conjugation and prime to 2; thus it is principal, by pairing conjugate primes and using that the only odd ramified prime ideal is `(√−p)`. So `G[2]` maps to the identity in the ordinary class group. The kernel has order at most two because `(O/2O)×` has order two (ray class exact sequence). Hence `|G/G²|=|G[2]|≤2`. The norm modulo 4 is trivial on ray principal ideals, since elements congruent to 1 mod 2 have norm 1 mod 4. It is nontrivial, e.g. on either ideal of §2 of norm `k≡3 mod 4`. This proves the assertion.

For the two split labels let `c_i=[I_i]⁻¹` with `I_i` as in §2. Choose `r,s∈G` with `rs=c₁, r/s=c₂` (take `s²=c₁/c₂`). Take degree-one prime ideals R,S in these classes over distinct odd rational primes different from p. Then `RS` and `R S̄` have the prescribed classes and the **same squarefree norm** n. For each i, multiplying the corresponding ideal by `I_i` yields a principal ideal with generator congruent to 1 mod 2. Relative to the §2 basis the first column has parity `(1,0)`, Q-value n, and is primitive by squarefreeness. The shears of §2 now reach a common first diagonal n from either label. Resplitting at this common x joins them. This use of two primes matters: a single prime need not be represented by both classes.

## 6. Changing to the split level

Take a label with `p∤ebt`, and put `D=et²`. Then `(k,2etp)=1`. At fixed x replace h by `|r|` with `r≡h mod k`, giving

```
  f′=(b+t r²)/k,    Y′=etf′,    A′=4Y′−1=(p+4D r²)/k.                (3)
```

It suffices that e be square modulo A′. Indeed `−p/4 ≡ D r² mod A′`, so we can take a positive root H of `H²≡−p/4 mod A′`. Then `e₀=t₀=1, f₀=Y′, b₀=(pY′+H²)/A′` give a split label retaining Y′. If e is a square this works immediately. Otherwise we force (3) by the **primitive** norm equation

```
   F(X,Z,r) = k X² − ek Z² + 4D r² = −p,    r ≡ h mod k,             (4)
   p∤r,     gcd(X,Z)=1.
```

For then `X²−eZ²=−A′`, Z is a unit modulo A′ and `e≡(X/Z)²`. We use no sign condition on X,Z or r in (4); (3) itself is positive. We prove that (4) has infinitely many solutions. This is a fixed-p auxiliary construction; taking `|r|` large is emphatically not an archimedean descent.

### 6.1 Local points

At each finite prime ℓ require an integral point, X,Z not both zero modulo ℓ, and the indicated conditions at primes of kp. For `ℓ∤2ektp` take `r=0`; at p take `r=1`. In each case `−(p+4D r²)/k` is a unit and is represented by `X²−eZ²` by the nonsingular finite-field norm argument and lifting. At `ℓ|k` use `r=h+k n`; then `A′=A+8D h n+4D k n²`. Since h is a unit there, choose n making `−A′≡1 mod ℓ` and take `Z=0`. At odd `ℓ|et` take `r=h, Z=0`, since `−A≡1 mod ℓ`. At 2 take `r=h`; use `Z=0` when `−A≡1 mod 8`, and `Z=2` when `−A≡5 mod 8` (then e is odd). In either case `−A+e Z²` is a 2-adic unit square. There are real points on either sheet.

### 6.2 Integral approximation with any finite set of these conditions

Here are the global inputs and spinor check in detail. Use Hasse–Minkowski, Witt extension, the classical spinor norm and even Clifford algebra of a ternary space, the reduced norm theorem for quaternion algebras and strong approximation for the simply connected spin group off the real place. Hasse–Minkowski gives a rational vector v of norm `−p` (if the ternary form is isotropic it already represents every rational). For any finite set of required local approximations, choose local rotations `g_ℓ∈SO(F,ℚ_ℓ)` sending v to the target points; take `g_ℓ=1` elsewhere except at any denominators of v where we also choose integral targets. Witt extension suffices, correcting the determinant by a reflection in the perpendicular space.

The stabilizer of v has spinor norm the local norm group from K, modulo squares. In fact the determinant of the binary complement is `det(F)/(−p)=(2ekt)²/p` modulo squares, hence the binary form is a scalar times the norm form of K; products of two reflections give precisely that norm subgroup. Choose a rational scalar ρ matching the spinor norms of all `g_ℓ` **modulo these norm subgroups at every finite place**. At unramified inert primes the condition is valuation parity: multiply together the finitely many requiring odd valuation. Split primes do not matter. At p, if a switch is needed, multiply by a prime `q≡3 mod 4` with `(q/p)=−1`; it is split in K and is not a local norm at p. Finally at 2 one may switch by `−1`: this is a norm at p but not at 2, by the local Hilbert symbols `(-1,-p)_p=1, (-1,-p)_2=−1`. This uses the freedom of real sheet; no norm prescription is imposed at infinity.

There is a rational rotation g of spinor norm ρ modulo squares. Indeed `SO(F)` is the projective multiplicative group of the even Clifford quaternion algebra and the spinor norm is reduced norm modulo squares. The algebra is split over ℝ since F has signature `(2,1)`, so every nonzero rational is a reduced norm (Hasse–Schilling–Maass). Right-multiply each `g_ℓ` by a stabilizer element to arrange that `g_ℓ g⁻¹` lifts to Spin at each required place. Approximation of these lifts acting on `gv` yields an integral point approximating the given points. More explicitly include all primes of denominators of `gv`, or of the bad integral group model, among the finitely many places for this last step; where the old `g_ℓ` was identity its target v is already integral. Elsewhere require the spin elements to preserve the integral lattice. This is strong approximation: Spin is absolutely almost simple simply connected and noncompact over ℝ. Thus we can arrange the local conditions in §6.1 at any finite list including all primes dividing `2ektp`. Global coprimality is still to be proved.

## 7. Removing every common prime in (4)

We give the sieve argument rather than assume purity for an unspecified open surface. The auxiliary lattice and all implied constants can depend on p and the input label. Compare the congruence-orbit argument of [z98 SEVENTEEN §3](../z98/SEVENTEEN.md); here the *prime input stays fixed*, the stabilizer at infinity is compact, and the tail involves a quadratic polynomial rather than a free norm variable.

**Orbit.** Apply §6.2 with all primes dividing `2ektp`, all primes ≤100 and, if necessary, the fixed other bad primes of a spin model. Denote the resulting integral point by w. Take Γ to be the image on its real sheet of the rational spin elements integral in a compact open at the finite places. Use full integral spin groups outside that list, and small enough congruence subgroups on the list to preserve the conditions imposed at w. We can and do take Γ torsion free by a further principal congruence condition on the list. By the arithmetic lattice theorem (Borel–Harish-Chandra) this is a finite-covolume congruence lattice on the hyperbolic plane `F=−p` (one sheet with the metric rescaled to curvature −1). At each remaining ℓ, reduction is onto the finite spin image, by smooth lifting and strong approximation. That image is transitive on vectors of norm `−p` mod ℓ: SO is transitive by Witt, and the binary stabilizer realizes both spinor norm classes by the finite-field norm map. This orbit has size at least `ℓ(ℓ−1)` (a nonsingular ternary form over an odd finite field is a hyperbolic plane plus a line; count the hyperbolic product for each last coordinate). Bad reduction `X=Z=0` occurs at at most two vectors. Thus its proportion is at most `2/(ℓ(ℓ−1))`.

**Uniformity for the small primes.** Count `γw` at hyperbolic distance at most R from w, `T=exp R`. Distinct γ give distinct points because the stabilizer is compact and Γ is torsion free. For Γ or any single coset of the principal kernel `Γ(ℓ)` in Γ, the count is between

```
  area B(R±2η) / covolume(kernel)  ± O(T^(7/8)),                     (5)
```

with lower signs for the lower bound (kernel Γ for the full count). Here η is a fixed sufficiently small positive number ≤1/10. Use the standard hyperbolic radial spectral theorem and the `λ≥3/16` gap for nonconstant spectrum of congruence lattices from rational indefinite quaternion algebras (Selberg, with Jacquet–Langlands transfer in the division case). The gap applies since at each level the group contains the image of a principal congruence subgroup of the norm-one group of a maximal order; one can lift functions to that cover. These are the only spectral inputs.

Indeed, smooth the two centers on the kernel quotient by nonnegative mass-one bumps of radius η at w and a Γ-translate of w. The L² norms for unnormalized area stay bounded: take η inside the injectivity radius on the original quotient. Integrating the periodized ball kernel at radii `R±2η` against these bumps bounds the sharp count by unfolding and triangle inequality. Constants give the main term in (5). The other spectrum has ball transform `O((1+R)exp(3R/4))`: the spherical average of `(cosh u−sinh u cos θ)^(−s)` is `O((1+u)exp(−u/4))` for `1/2≤Re s≤3/4` by comparison with `(exp(−u)+exp(u)θ²)^(−Re s)` on `|θ|≤π`; integrate against `2π sinh u`. This proves (5) uniformly in ℓ.

Summing the upper bounds for bad cosets up to `ℓ≤T^(1/64)` costs error `O(T^(7/8+4/64))=o(T)` since the index is `O(ℓ³)` (the spin group has order `ℓ(ℓ²−1)` at these primes). The sum of the main terms is at most `2/100` times `area B(R+2η)/covolume(Γ)`. The lower bound for all points therefore leaves `≫T` after these removals, since the ratio of enlarged to shrunken areas tends to `exp(4η)`.

**Large primes.** The coordinates in this ball are `O(T)` by the hyperboloid model. For any one r there are `O_ε(T^ε)` pairs X,Z: `X+Z√e` has fixed nonzero norm `−A′=O(T²)` in the real quadratic field (e nonsquare), its principal ideal divides `(A′)`, and each ideal gives `O(log(2T))` possibilities by unit spacing with both conjugates bounded. Here and below use the elementary divisor bound.

A common prime ℓ forces `ℓ²|p+4D r²`. For `T^(1/64)<ℓ≤T^(2/3)` there are at most two root classes mod `ℓ²`, so altogether `O(T^(1−1/64)+T^(2/3))` possible r. Above `T^(2/3)` write `p+4D r²=mℓ²`, `m≪T^(2/3)`. Then

```
  (2D r)² − Dm ℓ² = −Dp.
```

For square Dm factor the fixed nonzero right side over ℤ. Otherwise the element `2D r+ℓ√(Dm)` has both conjugates `O(T)` and fixed norm. There are at most `τ(Dp)²` possible ideals in the maximal order uniformly in m, and `O(log(2T))` generators each, since a growing real quadratic unit has absolute value at least the golden ratio. Thus there are `O(T^(2/3)log(2T))` possibilities for r from this range too. Taking ε small in the bound at fixed r, all remaining bad points cost `o(T)`. This proves (4), with arbitrarily large `|r|`, and completes the theorem. ∎

**How far this takes the descent.** From any one launch there is no obstruction of component, sign of a root representative, or fixed level to reaching an *existing* Type II payment. For a direct numerical check at 3361, start at `(e,b,t,f,h)=(5,34,5,1,1)` with `x=850,k=39`. Use `(X,Z,r)=(91,76,40)` in (4): `A′=20599`, `Y′=5150`, `f′=206`. At the same Y′ take `(e₀,b₀,t₀,f₀,H)=(1,1281,1,5150,3013)` by substitution. The *reverse* path pays at a prime without a fixed `e=1` hit. What is missing is to force the component minimum of h to equal 1. In (4) the small-prime estimate and the large-prime tail force a primitive norm representation, not a prescribed representative for `t r X/Z mod A′`. A split resplit with `H=1` would even require `A′|p+4`, impossible along the large excursions. Neither the count on this high-multiplicity auxiliary graph nor its connectivity is a lower bound for integral solutions. The four screens in §4 remain unchanged.

## 8. Looking for the paid root from both directions

At x in (1), `k | 4eb²+p h²`. Thus `h²≡1 mod k` allows root 1, and `p h²≡1 mod k` pays **Type I** via `k | 4eb²+1` ([GEOM_LATTICE §2](../z84/GEOM_LATTICE.md)). The latter is not a necessary test: it would require p square modulo k. I therefore released the root and tried to force either type by simultaneous inverse steps.

Fix `P=(p−1)/4`. A sufficient test at `X=P+W, k=4W−1` with `p∤X` is any `D|X²` with `4D≡−1 mod k` (I) or `D≡−X mod k` (II). Indeed the residual `k/(pX)` splits with factors `T,p²X²/T` of `(pX)²` congruent to `−pX mod k`: take `T=p²D` in I and `T=pD` in II, using `4X≡p mod k` (require `p∤X`). The denominators are `(pX+T)/k,(pX+p²X²/T)/k`. This is the ordinary divisor test; for one direction of the inverse step below compare [z106 BINOMIAL §1](../z106/BINOMIAL.md).

**A four-way exit.** Seek positive W,Z such that

```
  L=4WZ−W−Z,    M=L−P>0,    M|WZ.                                   (6)
```

Normalize the rank-one rectangle, uniquely:

```
   [ M    Z   ]    =   G [ u ] [w  z],      gcd(u,v)=gcd(w,z)=1.
   [ W   WZ/M ]          [ v ]
```

Here G is the gcd of the four entries; divide the first column by its gcd to get `(u,v)`, then both columns are integral multiples of that primitive vector. We obtain

```
     P = G(4Guvwz − uw − uz − vw).
```

If **any one** of `u,v,w,z` divides P, there is an ordinary solution at p. The two entries u,w pay II and v,z pay I, in the following precise sense.

* `u|P` iff `u|Gw` iff `M|W²`. This is reduction of the displayed formula modulo u and cancellation of v, followed by the rectangle factorization. Likewise `w|P` iff `M|Z²`. For the latter, `X=P+W=kZ−M` makes `M|X²` and `M≡−X mod k`; exchange W,Z for the other. The windows are p-units: `P≥3WZ−W−Z≥2W−1,2Z−1`.
* Write `W=bα, Z=aβ, ab=M` (for instance `a=Gu, b=w, α=Gv, β=z`). Put `j=4αβ−1, d=bj−β, n=aj−α`. Then `P+W=ad, P+Z=bn`, `kj=4dα+1`, and symmetrically `ℓj=4nβ+1` for `ℓ=4Z−1`. Thus `D=dα` pays I at X precisely when `α|da²`, equivalently `α|aP` since `α|W`. This is `v|P` by primitive normalization: indeed `(a,α)` and `(b,β)` are positive multiples of `(u,v)` and `(w,z)` respectively. The other test `β|bP` is `z|P`.

In particular at the hard primes `6|P`, any normalized entry ≤3 suffices. For a hand check outside this strip take `p=246241, G=1, (u,v,w,z)=(8,11,16,11)`; only u divides P, and `M=128|176²` pays. These four tests are not necessary for ES.

### Why this particular rectangle

Start with any `1≤d<p` of character `−1`, take `1≤n<p` with `4dn≡1 mod p`, and put

```
  j=(4dn−1)/p,  a=ceil(p/(4d)), b=ceil(p/(4n)),
  k=4ad−p, ℓ=4bn−p,  α=aj−n, β=bj−d,  s=(4αβ−1)/j.
```

Then `j≡3 mod 4`; `a=ceil(n/j)` and `b=ceil(d/j)` since `p/(4d)=n/j−1/(4dj)` and `(j,dn)=1`. Thus `0<α,β<j` and `s` is a positive integer `≡1 mod 4`. Multiplication gives

```
  k j=4dα+1,  ℓ j=4nβ+1,  k=4bα−s, ℓ=4aβ−s,  kℓ=p s+4ab.
```

A return `s=1` gives exactly (6) at `W=bα, Z=aβ`; it includes `α=1` or `β=1` since then `s<4`. Conversely for (6) use any displayed factorization and the d,n above; `4dn=pj+1` by expansion, `d,n>0` and `d,n<p` from the window bounds. Also `d=bj−β≥bα` and `n=aj−α≥aβ` (use `4αβ−1≥α+β`), hence `k<4d, ℓ<4n` as required for the ceilings. Finally `(d/p)=(d/j)=−1`: at odd primes dividing d use `pj≡−1` and reciprocity, and if `2|d` use `j≡−p mod 8`. For the last sign use `d≡−β mod j` and `(β/j)=1` by `j=4αβ−1`, again including the supplement at 2. This also locates the square obstruction for unit data. Equivalently `p=K(2a,2β,2α,2b)` for the minus continuant K by expansion. This identity does not force such a short word.

The reviewer's adversarial return `p=33049, (a,b,α,β)=(5,7,4,15)` has `d=1658,n=1191,j=239,W=28,Z=75,M=35`, none of the four normalized entries dividing P. Even testing *all* divisors of X² at `X=P+28,P+75` misses both types: replay by listing divisors of `8290²,8337²` and using the first two congruences of §8. Thus increasing the number of resplittings **at those windows** does not give a universal transfer from a single return. In contrast at 3361 the return from `d=29,n=1130,j=39` has `α=1,b=1`.

There is an alternative return: even allowing larger a,b than the ceilings, `s=p` is exactly `abj=ad+bn`, giving `(ad,bn,pdn)` directly. At fixed d,n this asks for a positive `aj−n|dn`, since the complementary divisor is automatically `−d mod j`. **At the ceilings it cannot supply a hard-prime hit** (reviewer's observation): `k,ℓ<3p` and if `a≥2` then `k<4d≤p/(a−1)`; likewise for b. Hence `kℓ=p²+4ab` requires one of a,b to be 1, say b, and `a≤3`. Now `k|p²+4a` forces `(−a/k)=1`, contrary to `k≡−p mod 4a` and `(a/p)=1`. At larger lifts the exact divisor is not forced.

**Gap.** Neither a return with a paid normalized entry nor the unrestricted alternative is established at a prescribed prime. All of §8 is elementary. The parity `4dn=pj+1` and `4W−1` test do not demand divisibility by eight (F2), the inverse system is prime-only (F3), and neither the star nor a single level or split is predicted universally (F4). The finite examples test formulas, not densities.

## 9. Two complementary Pell descents

I now look for an unbounded auxiliary label that **forces** payment somewhere on its orbit. Mere reachability under §5 is not sufficient. There is a subgraph on which one can settle this question exactly from two bounded minima, with a sufficient test depending only on the levels. No general supply of a successful orbit is known.

Use a label (1), with `p∤e`. Impose

```
  m=(b+f)/h ∈ ℕ,       N=e m²>1,        R=N−1,      Δ=(p−1)²+4Np.
```

This m uses `b+f`, **not** `b+pf`; compare the root-linked exchange of [z84 CAP_TO_ZERO §1](../z84/CAP_TO_ZERO.md) with its different pair of integral coordinates. All paid labels satisfy the integral m test, and at payment `m≥2`. A general root label need not pass it. Unnormalize to the `t=1` data

```
   B=bt,  F=ft,  H=ht,        B+F=mH,       4eBF=pF+B+H².              (7)
```

Normalize by taking `t=gcd(B,H)=gcd(F,H)`; then `gcd(h,bf)=1`. We test the entire orbit of the two reflections

```
  at B:   H′=m k−H,    F′=mH′−B,       k=4eB−p;
  at F:   H′=m A−H,    B′=mH′−F,       A=4eF−1.
```

These are x- and Y-moves in the graph. The products `H H′` are respectively `B(k+1)` and `F(A+p)` by (7), so the new roots are positive. The changed coordinate is positive by `kF′=B+H′²` or `AB′=pF+H′²`; the identities follow by the quadratic root exchange. The sum of both neighboring H-values is `(4N−2)H−m(p+1)`. It would be wrong to test only the minimum of this **unnormalized** affine recurrence. At a vertex the third denominator is

```
   peBF/H² = pebf/h²,
```

integral iff `h²|e` by primitivity and `p∤e`. In that case replace `(e,t,h)` by `(e/h²,t h²,1)` to pay. This is a test of these particular rational triples, not of all other resplittings at their x or Y.

**Paired theorem.** On the bi-infinite walk alternating the reflections, normalize at every vertex. Each parity separately has a constant positive integer

```
   C=4ebf−h²=R h²−e(f−b)²,       C t=pf+b.                           (8)
```

Write C for the starting parity, C* for the other. The primitive heights of each parity satisfy the homogeneous recurrence with neighboring sum `(4N−2)h`. At the starting label let

```
   z=(k+1)/h,     g=gcd(t,z);        C C* g²=Δ.                       (9)
```

Here z is integral. Both parities have global positive minima, denoted by `h₀,h*₀` without requiring uniqueness. At a minimizing vertex on the first parity,

```
   h₀ ≤ 2em min(b,f),    h₀² ≤ N C/R,    2 R h₀ min(b,f) ≤ m C.       (10)
```

Likewise for the other parity, and `g h₀ h*₀` is the minimum over the whole walk of the two numbers `k+1, A+p`. A payment of the indicated triples somewhere on the walk is equivalent to `h₀²|e` or `(h*₀)²|e`. In particular for an odd prime e the following condition on **either** D=C or D=C* suffices for an actual integral solution, from a launch of arbitrary height:

```
   D ≡ −1 mod 4e,              N D < R (2e−1)².                       (11)
```

**Proof.** From (1) and `b+f=m h` we have `h|k+1` by `kf=b+t h²` and primitivity, and similarly `h|A+p`. Put `w=(A+p)/h`. Direct substitution in (8) gives

```
    C z=4em b+(p−1)h,   C w=4em p f−(p−1)h,
    z+w=4em t,          z w−4e t²=Δ/C.
```

For the last identity expand the product after multiplying by C² and subtract `4e(pf+b)²`; use `b+f=m h` and `4ebf−h²=C`. Thus C divides Δ. The first step retaining B gives `H′=b z, F′=b(mz−t)`; normalizing gives the starred data

```
    b*=t/g,   f*=(m z−t)/g,   h*=z/g,   t*=b g.
```

Consequently `g² C*=4et(m z−t)−z²=z w−4et²`, proving (9).

Follow with the step retaining F′. Its normalized data are

```
   h₊=4em b−h,     f₊=b,     b₊=m h₊−b,     t₊=m z−t.                (12)
```

Indeed `h t₊=m+b z` by `f z=m+t h`, so the second H-value is `m(4eF′−1)−b z=h₊ t₊`; normalization follows from `(b,h₊)=1`. Substitution preserves `4ebf−h²`. Backwards the other two-step height is `h₋=4em f−h` (invert (12)). This proves the recurrence and constancy on each parity, with the time direction reversed when starting at a starred vertex. Index the starting parity by i so (12) advances i by one. Then

```
   z_i+z_{i−1}=4em t_i,       t_i+t_{i+1}=m z_i,
   C z_i=p h_i+h_{i+1}.
```

For example `z_{i−1}=w_i` by the displayed formulas for Cz and Cw. Thus g is constant, and the starred heights between i and `i+1` are `z_i/g`.

The positive integer sequences are strictly convex by their recurrence, so downhill steps reach a global minimum (a pair of equal adjacent minima is allowed). If `h_i=h₀`, the minimum of `p h_j+h_{j+1}` over j is at `i−1` or i by monotonicity on either side. Since `k_i+1=h_i z_i, A_i+p=h_i z_{i−1}`, and each intermediate vertex shares one of these two numbers with each neighbor, this proves the product assertion. The first inequality of (10) is the local minimum test from (12); it gives `|f−b|≤R h₀/(em)` and hence the second by (8). For the third put `r=min(b,f)`. Then `2r/m≤h₀≤2em r`, and the concave function `4em r−4e r²/h−h=C/h` at these fixed r,m,e has the value `2Rr/m` at both endpoints.

Each step within a parity negates the primitive height modulo `4em`. A positive height with square dividing e is at most `√e<2em`, so no smaller positive height in its signed residue classes is possible. Thus a paying height is necessarily the parity minimum. Finally (11) forces the corresponding minimum to be odd and equal to ±1 modulo e, and strictly below `2e−1`, hence 1. ∎

## 10. Actual exit and failed forcing

For an explicit check, at `p=3361` take `e=29,m=11` and the unnormalized launch in the first row. The subsequent rows are reflections from (7), with the primitive h and the factor t of (8) on the right.

```
       B            F            H       h       t
   210360   2951785544    268363264   19136   14024
   210360           15        19125    1275      15
       29           15            4       4       1
       29          290           29       1      29
```

Here `C=50444, C*=1159, g=1`; the complementary level satisfies (11). The last step **increases** H from 4 to 29 and pays at `(841,8410p,290p)`. This path was constructed in reverse from a known hit; it checks the paired descent, not its supply. In particular e need not be a square, and neither first-row slot could itself be an integral Type II slot in this orientation: `x≤p/2` and `Y≤x+x²` at a paid label by the two residual denominators and the divisor split.

Neither integrality of m nor even the first congruence in (11) suffices on this orbit test. The reviewer's input `p=1129, e=m=3, (b,f,h,t)=(11,4,5,9)` has `C=503≡−1 mod 12, g=3`; the adjacent normalized tuple `(3,9,4,33)` has `C*=308`. Both heights meet the first inequality of (10), hence are the two minima by the neighbor formulas; neither pays. This is not a failure of ES at 1129.

The missing step is to force an orbit satisfying a paid minimum criterion, not merely a large input for the affine recurrence. In particular `m` integral on a primitive launch is equivalent to `h|k+1` (use `k f=b+t h²`, `(k,h)=1` by `(b,h)=1`). Thus the launch itself still ties a root of `−b/t mod k` to a divisor of `k+1` when t is a unit. The inverse levels and both parity minima depend on this same launch. No inference from local solvability of a Pell equation is made. The checks are by the displayed integer substitutions; F1–F4 are as in §4 with the same Type II target.

## 11. Forcing a payment by additive indecomposability

The aim here is to lose the vertical size of the Pell labels altogether. Two **additive** atoms in the right multiplicative factorization suffice, even when **neither** can be made into a root-one factor by the period shifts. The integer p is still prescribed. No prime ideal theorem in the varying order is assumed.

Take `e≥1, m≥2` and work in the order `O=ℤ[ω]`, not necessarily maximal, where

```
  ω²−4emω+4e=0,    λ=mω−1,    T=4em²−2,    λ²−Tλ+1=0.
```

Indeed `(em−1)² < e(em²−1) < (em)²`. Write `ω₋<ω₊` for the two real roots; `0<ω₋<1` and `4em−1<ω₊<4em`. The open mixed cone consists of elements positive at the small embedding and negative at the large one. Its integral elements are `h−bω` with `h>0` and `1/ω₊ < b/h < 1/ω₋`, so `b,f=mh−b` are positive (`1/ω₋+1/ω₊=m`). A cone element is an **atom** here if it is not a sum of two integral cone elements. This says nothing a priori about irreducibility as a ring element. The totally positive unit λ and its inverse preserve the cone and its atoms.

**Theorem.** Either of these hypotheses suffices for Type II at p:

1. `1+pλ` has a mixed divisor in O of absolute norm `<8em−4e−4`.
2. `1+pλ=gηξ`, where `η,ξ` are atoms, g is a positive integer and `4g|m²`.

The second hypothesis allows an arbitrary power of λ absorbed into either atom. Here **nonbasic** means not of the form `λ^i(1−bω)`, `i∈ℤ, 1≤b<m`; no claim that λ generates all units is needed. In the case in which both atoms are nonbasic, existence over the parameters in 2 is equivalent to existence of a paid label (1) with level E whose squarefree part (kernel, not radical) divides `P=(p−1)/4`. Thus this case has an additional price; the theorem does **not** show that arbitrary primes satisfy either hypothesis.

**Factorization and period.** A mixed divisor and the complementary quotient are both in the mixed cone. The factorization

```
  1+pλ=(h−bω)(z−tω)
```

is equivalent to a label with `b+f=mh` and `z=(k+1)/h` integral. Indeed compare the two coordinates to get `h z=1−p+4ebt` and `b z+h t=m(hz−1)`. Then `fz=m+ht` gives `kf=b+t h²`; conversely substitute (1). The factors have negative norms `−C` and `−(4emt z−z²−4et²)` as in (8)–(9). For the converse, negative norm and positive constant coefficient put both in the required cone (use `w=4em t−z` and `C|Δ` for a primitive label, or directly multiply the norms). If the first factor has nontrivial content, divide by it and put it into the second factor to normalize. In particular with primitive first factor in §9, `g=gcd(z,t)` divides m by `fz=m+ht`. Multiplication of the first factor by λ gives exactly (12) in the `(h,b)` coordinates.

**All the atoms.** Up to powers of λ they are

```
  1−bω    (1≤b<m),        a−ω    (2≤a≤4em−2).                       (13)
```

All are in the cone and are atoms because one positive integral coefficient is 1. To prove exhaustion choose the representative with smallest h in its unit-power orbit. As in (12), multiplying by λ or its inverse gives constant coefficient `4em b−h` or `4em f−h`, so `h≤2em min(b,f)`. If `h≥2` and `b,f≥h`, split b as a sum of h integers in `[1,m−1]`, giving a decomposition. If `2≤b<h`, split h as a sum of b integers in `[1,4em−1]`, also a decomposition. For `2≤f<h` use the additive cone involution `η↦−λ conjugate(η)` interchanging b,f at fixed h. In the remaining cases `b=1` gives the second type or `f=1` gives it after multiplication by `λ⁻¹` (constant coefficient `4em−h`). This proves (13).

The lists are disjoint up to powers of λ: the constant coefficient changes only by a sign modulo `4em`, by (12). The least possible absolute norm of an atom is `4e(m−1)−1`, attained at the end of the first list. On the second list the absolute norm `a(4em−a)−4e` is at least `8em−4e−4`. Every cone element splits into atoms by descent on its positive constant coefficient, and a sum of two has square root of absolute norm at least the sum of those two square roots by the two embeddings and AM–GM. Hence every nonatom has absolute norm at least `4(4e(m−1)−1)≥8em−4e−4`. A divisor under hypothesis 1 must therefore be of the first type up to a unit power. This pays by the factorization identity: the constant coefficient 1 is the desired `h=1`. This argument also handles either basic atom in hypothesis 2 with no scalar restriction.

**Crossing from two nonbasic atoms.** Suppose then that

```
  1+pλ = g λ^i (a−ω)(b−ω),      2≤a,b≤4em−2.
```

The scalar divides m and `p−1` by coefficient comparison and `p∤g` (g divides `1−p` and `mp`). Set `L=m/g`. In the rational basis `1,λ`, the coefficients of `g(a−ω)(b−ω)` are

```
   (mab−a−b)/L,          (4em−a−b)/L.
```

The first exceeds 1, the second is greater than `−4eg`. This forces `i=1`: for `i≤0` the constant coefficient of `λ^(−i)(1+pλ)` is at most 1; for `i≥2` its λ-coefficient is at most `−T−p < −4eg`. Both bounds follow by `λ²=Tλ−1`: the λ-coefficients of positive powers begin 1,T and strictly increase by the recurrence, the constant coefficients are the negatives of the previous λ-coefficients, and conjugation negates the λ-coefficient.

Thus the displayed pair is `p+T,−1`. Put `u=4em−a, v=4em−b, Q=4eg−1`. Substitution gives

```
   u+v=LQ,             p+Q=g u v.                                   (14)
```

If `4|g`, take `(E,B,D,F)=(g/4,u,v,L)` in the paid equation `4E B D F=pF+B+D`. Otherwise `4g|m²` implies L even. The product `g u v` is divisible by 4 and `u+v` is even, so u,v are both even. Now take `(E,B,D,F)=(g,u/2,v/2,L/2)`. This gives the ordinary Type II triple `(EBD,pEDF,pEBF)` in both cases. This last step is specific to four; one cannot infer an all-even triple or payment at eight.

**Converse on this branch.** In both cases the squarefree part of E divides `P=EBD−eg`. Conversely let a paid tuple have `E=g d²`, g squarefree dividing P. Put `Q=4EBD−p=(B+D)/F`, `e=(Q+1)/(4g)`, `m=2dgF`, `u=2dB, v=2dD`. Then e is integral, `4g|m²`, and (14) holds. Reversing the calculation with `a=v+L,b=u+L` gives the two nonbasic atoms; their parameters are in the required range since `u,v≥2`. Thus the nonbasic exit has exactly the asserted scope. At `3361` take `e=2,m=10,g=5,a=70,b=12`; the two coefficients are `4159,−1` with `T=798`, giving `Q=39, (u,v)=(10,68)` and `(850,170p,25p)`. Requiring `4|m` instead of `4g|m²` would unnecessarily exclude this representation. The pairing does not contradict the fixed `e=1` failures; its output level can differ from its input e.

**Unresolved supply.** A norm divisor of `Δ=Norm(1+pλ)` is not itself a mixed divisor in O, much less an additive atom. The ordinary signs, primitivity, order and heights matter. In particular the real-order step does not turn quadratic splitting of some prime into a prescribed factorization. The examples and coefficient checks above are exact substitutions, not a census.

## 12. A gap that suffices with no additive test

In the same order, change the target from `1+pλ` to `p(1+λ)`. No additive test is needed: the gaps below force an atom automatically. The size restriction is on its *norm*, not its coefficients or its position under the unit action. A separate exit outside the even gap can use nonatoms.

**Scalar criterion.** Suppose `γ=h−bω` is a primitive mixed divisor of `pmω` in O, i.e. `gcd(h,b)=1` and `pmω/γ∈O`. Put

```
  C=−Norm(γ),    d=gcd(h,4e),   V=4e/d,   D=C/d,   R=em²−1.
```

If `m<D<6R/m` and D is even, Type II pays. Conversely every paid label supplies such a divisor over varying `e,m`. For odd D one sufficient replacement is `m<D<4R/m` with `4D|pm`. The prime p is prescribed throughout.

**Proof.** Write `f=mh−b`. Since `C=4ebf−h²`, `gcd(C,h)=d`. The quotient is integral exactly for `D|pm`, by `ω conjugate(γ)=hω−4eb` and `gcd(h,4eb)=d`. Thus for `D>m` we have `D=pL` with `L|m`, using primality. Write `J=m/L`.

Replace γ by a power-of-λ translate with smallest positive constant coefficient h. This preserves C, d (the constant coefficient changes sign modulo `4e`), primitivity, and divisibility. Put `q=h/d`, `r=min(b,f)`, `A=qr`. From `2r/m≤h≤2em r` as in §11 we get, by the concavity calculation of (10) with no label needed,

```
  2R A/m ≤ D = 4em A−V r²−d q²,       p + (V r²+d q²)/L = 4eJ A.    (15)
```

If D is even then d and V are both even. Indeed `D=Vbf−dq²` and `gcd(q,V)=1`: odd d would make V even and q odd, while odd V would make d even, hence h even and b,f odd. Thus q,r are odd. Under the even cutoff `A<3`, so `A=1`. More generally **any** `A|J` pays here: put

```
  E=J/A,    B=V r²/2,    T′=d q²/2,    F=L/2.
```

Then `E B T′=eJA` and `4E B T′−p=(B+T′)/F`, giving a paid label. Under the odd cutoff we have `A<2` and `4|J`, so use `E=J/4, B=V r², T′=d q², F=L` instead.

Conversely suppose `4E B T′ F=pF+B+T′`. Take `e=B T′, m=2EF, γ=2B−ω`; this lies in the cone by the root bounds of §11. Here `d=2B`, `D=4em−2(B+T′)=2pF`, so `D|pm` and D is even. We have `D>m` since `E≤E B T′<p` by §1 (`4E B T′≤p+B+T′≤p+E B T′+1`). Also `D<4em<6R/m` since `em²≥4`. ∎

**Which factors can enter?** In both gaps `A=1` gives `r=1`, hence an atom by §11 (apply the involution if `f=1`). In the even gap `h=d` is even and `d≤2e` since V is even; thus it is nonbasic. In contrast the reviewer's `p=53,e=2,m=6,γ=2−3ω=(1−ω)+(1−2ω)` is a sum. Here `C=212,D=106>6R/m=71`, `L=2`, and `h=2` is minimal by the two neighboring heights and convexity. The general even test `A=3=J` gives `(E,B,T′,F)=(1,18,1,1)`.

**Splitting and exact price on the even branch.** For any even D above m, not imposing the upper cutoff, put `a=d/2, c=V/2, F=L/2`, so `ac=e` and `x=eJA`. Then `k=4x−p=(c r²+a q²)/F>0`. From (15) we get `x≤p em²/(2R)≤2p/3`. Thus `p∤x`, and `k≡−p mod 4x` is coprime to x. In particular `−e≡(cr/q)² mod k`, so `(e/p)=−1` by the sign calculation of §1. Also

```
   4e q²r² R ≡ (c r²−a q²)² mod p
```

by squaring `4e J F q r≡c r²+a q²`. The difference is nonzero modulo p, since its vanishing would make `e=ac` a square. Thus `(R/p)=−1` too: p splits in the real field but in neither constituent quadratic field. This rules out using ramification at p to supply the even divisor.

At this x the remaining denominators in the indicated split are `pJF·a q/r` and `pJF·c r/q`, by direct substitution. We have `gcd(r,aq)=gcd(q,cr)=1` by primitivity and `gcd(q,V)=1`. Also `F|c r²+a q²` implies `gcd(F,A)=1`. Since `p∤A`, both denominators are integral **iff** `A|J`, not just if. This necessity need not hold for different splits at x.

Thus to force an ordinary solution it would suffice to find *one* mixed divisor in the even gap; a divisor of the integer norm without an element in the indicated order is not enough. For example the converse at `p=3361` with `(E,B,T′,F)=(5,5,34,1)` gives `e=170,m=10,d=10,D=6722`. Unlike simply insisting on the input level `e=1`, the criterion can handle that prime. It does not remove the need for a supply theorem. F1–F4: as in §4; specifically the step `D>m ⇒ D=pL` would be invalid for arbitrary composites, and both halvings in (15) use four.

## 13. Does simple-prime mass force this descent?

**Conditional only.** Use the following implication of (13) of [DRIFT §9](DRIFT.md) as communicated at commit `d057a171b`, conditional on its unverified EMW spectral and local inputs: for moving integers `n,W,a,b₀,c` with `n→+∞`, `a b₀ c≠0`, `a n²+b₀=c W²` and `log|a b₀ c|=o(log n)`, one has `Σ_{ℓ∥n} log ℓ ≥ ((5−√10)/9−o(1))log n` over primes ℓ. In particular negative `b₀` and `c=1` are allowed. This is not an input to §§1–12. For a primitive mixed element as above, put `n=h,b,f` in turn. We have

```
   R h²−C = e(f−b)²,     4eR b²−C = (h−2em b)²,     4eR f²−C = (h−2em f)².
```

Consequently whenever `n→∞` with `log(emC)=o(log n)`, simple prime factors of n contribute at least `((5−√10)/9−o(1))log n`. They can be taken private to that coordinate of the triple `(h,b,f)`: h is coprime to b and f, and `gcd(b,f)|m`. In a primitive label from §9 one even has `gcd(h,t)|(p−1)` by `Ct=pf+b`; hence if also `log p=o(log h)` then the simple primes of h outside `petbf` still have that lower bound. In particular these excursions cannot supply radical linkage to `Y=eft` away from the parameters.

This implication does not select a paid minimum. On the `1129` orbit of §10, on **both** parities, all three coordinates tend to infinity on either tail (use the recurrence for h and `h²<4ebf, b+f=mh`), while `e,m,C` on each are fixed. Thus even the simultaneous conditional bounds apply arbitrarily far out on walks with neither parity paying. Likewise translating by λ does not vary D in §12. In the opposite direction the reduced height satisfies `h²≤em² C/R` by (10), so the small-coefficient hypothesis just used on h is unavailable at an unbounded sequence of minima. No assertion about other payments at the same prime, or failure of stronger conditional arguments, is intended.

## 14. Descent from a doubled exponent budget

Here is a direct way to use the scalar idea with **no** parity restriction on the excess factors. It gives a price test before reducing, even for arbitrarily large launches. Use the positive Type II signed multiplier `u/v` of [z81 CAP_ZERO §2](../z81/CAP_ZERO.md) with `δ_p=0`. The ordinary test is `uv|x` and `k|u+v` with k as in §1. We now allow **twice the available valuation at each prime of x**. This is not a fixed additive cap.

**Theorem.** Let `p≡1 mod 4` be prime and take positive integers `x,u,v` with

```
   k=4x−p>0,     gcd(u,v)=1,     k|u+v,     uv|x².
   ρ=uv/gcd(uv,x),          H=x/ρ.
```

If `H>p/4` there is an ordinary Type II solution **at H**. More precisely write

```
   q=u/gcd(u,x),    r=v/gcd(v,x),    a=u/q²,    c=v/r²,
   J=H/(ac),        F=(u+v)/k.
```

Then all these numbers are positive integers and `4H−p=(a+c)/F` under that hypothesis. Thus the solution is `(H,pJFa,pJFc)`. Conversely every paid label supplies such a launch; also, for this descent `H>p/4` is necessary for any point of its orbit to pay by `uv|x`.

**Proof.** At `ℓ|u` let `s=v_ℓ(u), t=v_ℓ(x)`. Then `s≤2t` and `v_ℓ(q)=max(0,s−t)`. Hence `q²|u` and `aq|x` with equality in valuation if `ℓ|q`. Likewise on the disjoint support of v. Thus `ρ=qr`, `x=acJqr`, `gcd(aq,cr)=gcd(J,qr)=1`. We have

```
    pF=4acJF q r−a q²−c r².                                          (16)
```

With all other parameters fixed use either reflection

```
    q ↦ 4cJF r−q,       r ↦ 4aJF q−r.
```

These preserve (16) and positivity, by the root products `(pF+c r²)/a` and `(pF+a q²)/c`. The two coprimalities remain true by reduction modulo `cr` and J, or `aq` and J. So at each step `x=Hqr, u=a q², v=c r²` still give a launch with the same H: for example `gcd(u,x)=a q gcd(q,cJr)=a q`. Payment by `uv|x` is now exactly `qr=1`. This already proves necessity within the orbit.

Decrease the positive integer `qr` as long as possible. At a stop, writing `s=q/r`, we have

```
   1/(2aJF) ≤ s ≤ 2cJF,
   p/(Hqr) = 4−s/(cJF)−1/(aJF s) ≥ 2−1/(2HJF²).
```

The concave expression has equal values at the endpoints. Hence `qr≥2` would give `4H≤p+1/(JF²)≤p+1`, impossible since `4H≥p+3`. This proves the claimed identity and integrality with no need to run the reflections. Conversely a paid label gives `uv|x` on dividing its b,t by their gcd, which is coprime to k since `p∤x` at payment. ∎

**Rational form.** For `p∤x` it suffices to find positive integers y,z such that

```
    (4x−p)/x² = 1/y + 1/z,            gcd(x,y,z) > p/4.               (17)
```

Indeed write `(y,z)=s(u,v)` with u,v coprime. Then `k s u v=x²(u+v)`, so `uv|x²` and `k|u+v` since `gcd(k,x)=1`. As `s=x²F/(uv)` and `gcd(F,uv)=1`, `gcd(x,y,z)=gcd(x,s)=H` by the same valuation calculation. Conversely the launch gives the indicated y,z by that formula. This moves the demand for exact integrality to a common divisor, not a continuity argument near rational triples. The p-unit qualification matters here. Without it, `p=17, (x,y,z)=(306,81,1836)` gives (17) with gcd 9, but even an arbitrary payment at first denominator 9 is impossible: the residual `19/153` would require a divisor of `153²=3⁴·17²` congruent to `−153≡−1 mod 19`, and the fifteen residues `3^i 17^j` (`0≤i≤4,0≤j≤2`) miss −1.

**Checks and scope.** At `3361`, a reverse reflection from a known hit gives `x=84150, u=5, v=333234, k=333239`. Then `ρ=99, H=850`, and `(a,c,J,F)=(5,34,5,1)` gives `(850,25p,170p)`. In contrast `p=97,x=30,u=1,v=45` gives `k=23,ρ=3,H=10`; no ordinary payment by this orbit test, although ES holds at 97. The examples replay by substitution.

**A conditional check on trying to grow the launch.** Even without `H>p/4`, the stopping inequality gives `H≤x_stop≤2p/3`. Also `F≤u_stop+v_stop≤x_stop²+1`, so `a,c,J,F` are bounded polynomially in p, independently of the starting x. In particular any family of launches with `log p=o(log x)` and `x→∞` has `log q,log r∼(log x)/2`: use `qr=x/H` and `q<4cJF r, r<4aJF q`. Completing the square gives

```
  (4H²F²−ac)r²−a pF = (a q−2HF r)²,
  (4H²F²−ac)q²−c pF = (c r−2HF q)².
```

Thus **conditional on the §13 input**, even with the parameters moving arbitrarily in this regime, primes occurring exactly once in ρ and outside `pH` contribute at least `((5−√10)/9−o(1))log x` to its logarithm: add the two bounds using `gcd(q,r)=1`, then discard the primes in `pH`. Each such prime occurs exactly once in x and twice in uv. The estimate forces many excess factors in logarithmic weight but gives no lower bound for H; indeed iterating alternating outward reflections from the `97` example leaves `H=10` fixed while x tends to infinity (at each step reflect the smaller of q,r to at least three times the larger). This distinguishes the payment threshold from a claim about simple primes.

F1–F4: for p-unit x the launch requires `(uv/p)=−1` by the sign argument of §1 prime by prime, since `rad(uv)|x` (if even, `8|4x`) and `−uv≡v² mod k`. The reflection argument can adapt to higher numerators and so cannot be its own supply mechanism at four. The theorem neither predicts launches at composite zeros nor fixes a support, star or level. Even a launch of unlimited height that meets the price forces the small exact identity at H. I do not have a way to force such a launch at a prescribed prime.
