# CLOSURE — the horizontal line test

## 0. Checkpoint

```
Result: A single two-input U theorem fails throughout the ordinary upper-edge inventory of the z101 quaternion repairs, even allowing generic scalar-coefficient norm spheres at arbitrary new targets.
Label: PROVED rel. z84 IE1_ALGO §4 (rank-four LLL), the rank-five quadric Brauer injection as in its §9, and the prescribed upper-edge hypotheses below; not conditional on success of z101 §§14–19.
Scope: Discretely ordered Bézout subrings in §2 with a cut input outside K[T], or the explicit transverse input of §4. Not a no-go for arbitrary power cuts, U or IE₁. No ordinary counterexample or provability claim.
Review: none
Triage: METHOD-CX (potential BARRIER-BROAD for the upper-edge inventory after review)
STATUS delta: none
```

The order of tests matters. `notes/z101/NONSCALAR.md` §§14–19 (`3e0a9f114`, Opus R3), addresses **scalar** determinants only relative to the enlarged interfaces listed there. When referring to the positive model we assume z81 §3 free-line freeze on new edges, §12 pairs at marked places, z82 §§3.1,9,10 root, geometry and content in the new inventory, z83 §7 unique branch on three provisional lines, and z84 §8 insertion; none is inferred from this note. Here the modulus is a **polynomial in the old indeterminate**, hence a nonunit upstairs. The same obstruction applies even granting that construction every one of its proposed conclusions. It does not retract any of those conclusions.

## 1. One actual theorem-rule request

**PROVED, rel. z84 `IE1_ALGO` §4.** For signed inputs `x,t` put `i=2x`, `m=1+i²`. Require integers `a,b,c,d` with

```
                a²+b²+c²+d² = m,
            −c+i d ≡ t(a+i b)    mod m,
                a−i b ≡ t(c+i d)    mod m.                        (H)
```

Include the two quotient witnesses. This is a `∀E₁` theorem of `U`. It makes no primality, nonsquareness, residue-field, leastness or large-input test. For a common polynomial bound on all witnesses take `10(1+|x|+|t|)^4`: the norm bounds each coordinate by `1+2|x|`, then bound the two differences. Allowing `2m` as a second norm already suffices for the obstruction.

Indeed write `u=a+i b`, `v=c+i d`; this is an integral triangular change retaining `b,d`. Since `2i·(−x)≡1 mod m`, the two congruences are exactly

```
            b ≡ −x(u−t v),             d ≡ −x(tu+v)    mod m.
```

Use the displayed representatives plus `m` times two free integers, and invert the triangular change. This gives a **polynomial** basis of determinant `±m²` for the whole lattice. A `3/4`-LLL basis has first squared length `N` satisfying `N⁴≤2⁶ m⁴`, by the Gram–Schmidt ratios in z84 §4, so `0<N<3m`. The columns of

```
                         [ a+i b    c+i d ]
                         [−c+i d    a−i b ]
```

lie on `(1,t)` modulo `m`, and its determinant there is the norm. Thus `m|N`. Discreteness leaves `m` or `2m`. In the second case `m` is odd so exactly two coordinates are odd by squares mod 4. In the Hamilton order choose the pure basis unit `e` whose right multiplication swaps the two odd indices up to signs, hence also the even pair. Right multiply by `1+e` and divide all coordinates by 2. They are integral, the norm halves, and the two column conditions survive since the matrix presentation is multiplicative modulo `m` and 2 is a unit. The steps are fixed algebra, division and finitely many parity cases after the `U`-provable LLL graph. The input `x=0` is harmless. No general integer-search principle is being inserted.

## 2. Which towers are excluded?

Let `K` be any ordered field of characteristic zero. All upper algebras are domains over `K`, beginning with `K[T]` for an indeterminate `T`; allow any further polynomial seed coordinates as free extensions. Work in a directed **chain** of finite histories with injective maps, using the following edges:

1. A polynomial edge or a generic affine line over the old fraction field with constant contraction. In the latter case we require that the old prime fibres used below persist with injection of the old fibre. For a row `a u+b v=1` with coprime pivots in the upper UFD this is automatic: localize in turn at the surviving pivots, and use the domain charts. Over a prime fibre at least one pivot survives, and the charts cover with dense overlap if both survive. This includes the upper polynomial presentations of floors, paired lines, `DL` marks and free-coordinate births; vertical markings need not be generic.
2. A full monic sphere edge `q(X)=s`, where `q` is any nonsingular diagonal quadratic form over **`K`** in at least four variables, `s` any nonzero old upper element, and the upper ring is the entire coordinate ring over the old one. A constant linear change is immaterial. This includes all the scalar and nonscalar Hamilton spheres and all the `(-α,−β)` **unit** spheres of z101, and even permits their nonscalar-target analogues. No irreducibility condition on `s` is needed. It does not include choosing an arbitrary rational chart and then adjoining inverses of old nonunits.

For the polynomial primes used below, the second edge preserves domain fibres even on specialization to target zero: the homogeneous rank is at least four, and the monic normal form injects the fibre into the generic one. A sphere in a changed basis using an **old nonconstant** matrix is covered if the upper extension is actually isomorphic over the old ring to one of these edges. An invertible change only over the old *field* is not enough.

Write `A` for the upper union and `S⊆A` for the signed arithmetic ring being tested. We require `S` discretely ordered, containing `T`. There are two versions of the obstruction:

* For the explicit version, it suffices to have a transverse residue as in §4. No Bézout hypothesis is needed.
* Without assuming transverse residue data, it suffices that `S` be Bézout and **not contained in `K[T]`**. For example `T` positive and four squares in `S` suffices for the latter condition: a sum of squares in `K[T]` has even degree by formal reality. No assertion here that `U` forces four squares.

The following proof works without knowing the valuation profiles of a single added quaternion. It uses no `T_Π` construction or truth transfer from a PA subring. In contrast with z84 §9 the new valuation need **not** make every nonconstant polar.

## 3. Keep the entire norm core

**Relative pole lemma.** There is an upper subalgebra `C⊆A` (not the z81 scalar reserve) containing `K[T]` such that:

1. `C` is built from `K[T]` by just the sphere edges whose targets are already in the current `C`. Include *all* their new coordinates. Do not retain free or row variables. At each finite prefix `A_j,C_j`, `Frac C_j` is relatively algebraically closed in `Frac A_j` and `A_j∩Frac C_j=C_j`.
2. Every Hamilton quaternion with entries in `A` and norm in `C` has all entries in `C`.
3. For any irreducible `p∈K[T]`, the compatible maps of fibres `C_j/p→A_j/p` are injections of domains. If `t mod p` at some stage of `A` is transcendental over the fraction field of that stage's core fibre, it stays so over `Frac(C/p)`.

*Proof of 1–2.* At each finite stage construct a valuation on the full fraction field trivial on `Frac C_j`, negative on `A_j∖C_j`, with anisotropic Hamilton norm on the residue field. Start with the trivial valuation, since `K(T)` is formally real. For a generic line first use minus degree on the line and then the old valuation on its residue. Constants contract, so no regular element outside the core escapes. Iterate for several variables.

On a sphere with `s∈C_j`, use the coefficient minimum in monic normal form (degree ≤1 in the first variable). This is a valuation: after scaling by a coefficient of minimal value, nonzero normal forms remain nonzero and the reduced ring is a domain. Any coefficient outside the old core makes the value negative. A nonzero polynomial with only core coefficients has value zero and the extension is trivial on the new core field. The residue is the field of a smooth affine quadric with **nonzero** target: the old valuation was trivial on the entire core. Its projective closure has dimension at least three. As in z84 §9 the old Brauer group injects into this function field (geometric Picard generated by the already rational hyperplane, Picard–Brauer sequence and regularity). Thus the Hamilton class stays nonzero, equivalently the norm remains anisotropic. In particular a scalar norm birth merely enlarges the core; it does not force the isotropic **zero** cone into this residue.

For `s∉C_j`, `v(s)<0`. Use the z84 §9 scaled extension: choose a scale `d` of value `v(s)/2`, adjoining `√s` only if the half value is missing. In the latter case the index two forces residue degree one. In `X/d` take the monic coefficient minimum at the unit target `s/d²`, then restrict. Again the residual projective quadric gives the Brauer injection. For a monic normal form `Σ b_I X^I` the value is `min_I(v(b_I)+|I| v(s)/2)`. Every nonzero old upper coefficient has nonpositive value. Thus any nonconstant dependence on these variables is polar. The core stays unchanged. These arguments need not give an order-compatible valuation, or even a simultaneous limit valuation. Dividing a tuple by a coordinate of most negative value shows that its norm has twice that value by residue anisotropy. A common finite stage suffices, proving 2 and the ring intersection in 1.

For regularity of the field extension in 1, adding a variable or a geometrically integral generic sphere preserves regularity over the old core field. If the sphere is in the core, base-change the old regular extension to the enlarged core field instead; this gives exactly the new full field on taking fractions. This proves 1.

*Proof of 3.* The core fibres are successive monic sphere rings over `K[T]/p`; they remain domains including at zero targets. Full fibre injections hold by §2. On adding a core sphere the new full fibre is the base change of the old full fibre by the new core fibre, by the identical equation. This base change is free, hence flat, by the monic normal form. It preserves any injection from a polynomial algebra over the old core fibre, in particular on one previously transcendental element. Noncore edges just inject the full fibre and do not change its base. This proves 3. The preservation of **algebraic independence on the fibre**, not just the nonappearance of new scalar constants, is essential.

## 4. A horizontal modulus forces failure

Take an ordinary positive integer `n`, `p_n=1+4n²T²`, irreducible over `K` by orderability. Suppose `t∈S` has residue outside `Frac(C/p_n)` in `Frac(A/p_n)`. Apply (H) at `x=nT,t`. Every proposed quaternion of norm `p_n` or `2p_n` has all entries in `C` by §3. They cannot all vanish in `A/p_n` since then `p_n²` would divide that norm upstairs and `p_n` remains a nonunit. The matrix map is invertible modulo `p_n` (`2` and `2nT` are units there), hence at least one column is nonzero. Its top entry cannot vanish, and the ratio would put `t` in `Frac(C/p_n)`. Contradiction. **There is no lattice short vector of the indicated bound, much less an LLL basis.** This uses an actual `U` theorem on a polynomial input basis. It makes no assumption that `p_n` is prime in the arithmetic ring, or that its scalar content is small.

**Explicit application.** Take `n=1`, `T=P` at the linear seed or a free coordinate at the z84 norm seed. Any later free upper coordinate `Z` is transcendental mod `p₁` over the core when born, and stays so by §3. In the z81–z84 power-cut shape one can always use such a coordinate if the uncut ring has the profiles, full pullback and division: clear its vertical poles by a nonzero scalar `d` and take `t` the remainder of `dZ` modulo `p₁` in that ring. This lies in the cut as `0≤t<p₁` for cut `T`, and has transcendental residue since `d∈K*`. A genuine upper free coordinate is available already from the Dirichlet births of the positive `T_Π` schedule. No conjectural interface at a marked prime is needed to derive the obstruction. The conclusion also applies if the queue solves every right-lattice task in z101 §§14–19. Those determinants are scalar; `p₁²` is not. For the distinct z101 §§11–13 `IOpen` chart one can even take its `P` as the indeterminate here, put its own `T` in the coefficient field `ℚ(T)` (so the finitely many punctures are irrelevant), and take its `Y=⌊√P⌋` as the transverse free variable. Its order constraint does not impose a polynomial equation on `P,Y`. Thus that chart misses the instance `x=P,t=Y` independently of its gcd failure.

**No named transverse input necessary.** Suppose `S` is Bézout and contains `y∉K[T]`. Then `S` cannot be contained in the core. Otherwise write `y` in the iterated monic normal form in finitely many core variables and choose an ordinary integer `c` not annulling a nonzero positive-degree coefficient polynomial in `T`. In `C/(T−c)` the image of `y` is a nonzero nonunit: every such monic tower over `K` has only constant units by taking highest degree in the last sphere (the homogeneous cone is integral), recursively, even at zero targets. But `T−c` is prime in `C`. A Bézout generator in `S` for `(T−c,y)` would become a unit of `C` (it divides both and cannot be associated to `T−c`); its row expression contradicts the nonunit image. Thus some `t∈S` is outside `C`.

Fix a stage containing `t`. By §3 it is transcendental over `Frac C_j`. The finite-type morphism `Spec A_j→Spec C_j[Z]`, `Z↦t`, is dominant, so by constructibility its image contains a nonempty principal open `D(g)`. For all but finitely many `n`, `g mod p_n` is nonzero: expand a nonzero coefficient in the iterated monic normal form, then exclude the finitely many factors of a nonzero polynomial in `K[T]`. On these fibres the image still contains that dense open by restricting the preimages of its points. Thus `(C_j/p_n C_j)[Z]→A_j/p_n A_j` is injective. By §3 the needed residue remains transcendental forever. In this version a **single** `t` defeats (H) for all but finitely many ordinary `n`. This step only uses the Bézout row and the existence of a non-polynomial cut element, not an external PID or a PA model.

## 5. Exact gap and next falsifier

The geometric obstruction is to **untwisted upper edges**. It is not to extension by all positive Gram forms. For example, take the determinant-`m²` polynomial basis `B` of §1. The form `G=BᵀB/m` is integral (all norms and polar pairings are divisible modulo `m`, since 2 is a unit there), positive definite and has determinant 1. Its norm-one sphere would give the desired vector `Bz` directly. Its coefficients involve `t`, not just the norm target. Over the field this sphere is already rational by the point `B⁻¹(1,i,0,0)ᵀ` of `G`-norm one. Over the upper **ring** this inverse can have a pole at `m`; the pole lemma does not allow simply calling that sphere a constant unit sphere. A next test is to handle this specific twisted integral sphere including its fibre at `m`. Even if it works it is not the whole theorem rule.

|Screen|Application|
|---|---|
|F1 odd squares|No ES solution or impossibility at squares is used. `1+4n²T²` is chosen as a polynomial divisor with the specified root of `−1` on its fibre.|
|F2 C-even / numerator 8|No numerator-uniform ES substitution or claim at 131 or 241.|
|F3 composites|The `U` request has no primality guard. The arithmetic modulus may be composite.|
|F4 restricted zeros|No consequence for `(★)` counts, including 409, 577 and 5569.|

B1–6, §4.18: the protected `P` stays fixed. There is no lower-tail estimate, counting step, or extraction of `d|4CP+1, d≡−1 mod 4C`. A model must actually omit every positive triple at its marked input and still meet every theorem-rule obligation. This excludes the specified inventory *before* that conclusion can be drawn. By z83 `IE1_DECIDER` §10 a genuine `U+¬ES` model would give `IE₁ ⊬ ES`, not a standard counterexample; none is claimed. Replay: symbolic argument above, z84 `IE1_ALGO` §§4,9 for the cited LLL and valuation steps. No computation.