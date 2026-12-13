# CLOSURE — the horizontal line test

## 0. Checkpoint

```
Result: A single two-input U theorem fails in any tested ring containing an upper indeterminate T under the §2 hypotheses, even allowing generic scalar-coefficient norm spheres at arbitrary new targets.
Label: §§1–5 PROVED rel. z84 IE1_ALGO §4 (rank-four LLL), Brauer injection for quadrics of form rank ≥5 as in its §9 (Arason; also Picard–Brauer), Chevalley constructibility, and the stated upper-edge hypotheses. The explicit power-cut application also uses z81 profiles, full pullback and division. Independent of success of z101 §§2–6 or §§14–19.
Scope: Discretely ordered Bézout subrings in §2 with a cut input outside K[T], or the explicit transverse input of §4. Not a no-go for arbitrary power cuts, U or IE₁. No ordinary counterexample or provability claim.
Linked repair: CONDITIONAL on the enlarged stage interfaces of §6. A different, horizontally twisted inventory would also admit all positive determinant-one Gram forms in rank ≤4 without a supplied action, including (H). Not arbitrary determinants or ranks. §11 PROVED (rel. the specified upper edges, z84 §4.1 and conic Brauer kernel): even this inventory misses a determinant-nine rank-four Gram test.
Review: §§1–5 cross-model (data/z105/xreview/REVIEW_CLOSURE_OPUS.md at e69f9363c, ACCEPT with wording fixes on 37b9c9d8d, applied); §§6 onward none
Triage: METHOD-CX (potential BARRIER-BROAD for the upper-edge inventory after review)
STATUS delta: none
```

The order of tests matters. `notes/z101/NONSCALAR.md` §§2–6 and §§14–19 (`c8bcd29fe`, Opus R1, R3) are **CONDITIONAL** on the respective extended interfaces there. The latter addresses **scalar** determinants. When referring to the positive model we assume z81 §3 free-line freeze on new edges, §12 pairs at marked places, z82 §§3.1,9,10 root, geometry and content in the new inventory, z83 §7 unique branch on three provisional lines, and z84 §8 insertion; none is inferred from this note. Here the modulus is a **polynomial in the old indeterminate**, hence a nonunit upstairs. The same obstruction applies even granting that construction every one of its proposed conclusions. It does not retract any of those conclusions.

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

lie on `(1,t)` modulo `m`, and its determinant there is the norm. Explicitly if `m q₁=−c+i d−tu`, `m q₂=a−i b−tv`, then `N=m(uq₂−vq₁+b²+d²)`. Thus `m|N`. Discreteness leaves `m` or `2m`. In the second case `m` is odd so exactly two coordinates are odd by squares mod 4. In the Hamilton order choose the pure basis unit `e` whose right multiplication swaps the two odd indices up to signs, hence also the even pair. Right multiply by `1+e` and divide all coordinates by 2. They are integral, the norm halves, and the two column conditions survive since the matrix presentation is multiplicative modulo `m` and 2 is a unit. The steps are fixed algebra, division and finitely many parity cases after the `U`-provable LLL graph. The input `x=0` is harmless. No general integer-search principle is being inserted.

## 2. Which towers are excluded?

Let `K` be any ordered field of characteristic zero. All upper algebras are domains over `K`, beginning with `K[T]` for an indeterminate `T`; allow any further polynomial seed coordinates as free extensions. Work in a directed **chain** of finite histories with injective maps, using the following edges:

1. A polynomial edge or a generic affine line over the old fraction field with constant contraction. In the latter case we require that the old prime fibres used below persist with injection of the old fibre. For a row `a u+b v=1` with coprime pivots in the upper UFD this is automatic: localize in turn at the surviving pivots, and use the domain charts. Over a prime fibre at least one pivot survives, and the charts cover with dense overlap if both survive. This includes the upper polynomial presentations of floors, paired lines, `DL` marks and free-coordinate births; vertical markings need not be generic.
2. A full monic sphere edge `q(X)=s`, where `q` is any nonsingular diagonal quadratic form over **`K`** in at least four variables, `s` any nonzero old upper element, and the upper ring is the entire coordinate ring over the old one. A constant linear change is immaterial. This includes all the scalar and nonscalar Hamilton spheres and all the `(-α,−β)` **unit** spheres of z101, and even permits their nonscalar-target analogues. No irreducibility condition on `s` is needed. It does not include choosing an arbitrary rational chart and then adjoining inverses of old nonunits.

For the polynomial primes used below, the second edge preserves domain fibres even on specialization to target zero: the homogeneous rank is at least four, and the monic normal form injects the fibre into the generic one. A sphere in a changed basis using an **old nonconstant** matrix is covered if the upper extension is actually isomorphic over the old ring to one of these edges. An invertible change only over the old *field* is not enough. For comparison, z84 `IE1_ALGO` §10 already uses a horizontal seed prime from `T²+1` for the different Th/`Q₂,₃` test; its root dilatations and field-norm hypersurfaces are not assumed here. The successful partial responses in z101 §§8,10 on their constructor-chosen moduli adjoin quotient coordinates, not just ordinary upper spheres: excluding such changes at the tested polynomial divisor matters.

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

## 6. Linked repair: a genuine change to the upper algebra

**CONDITIONAL positive result (§§6–10, not used in §§1–5).** There is an extension argument for **every** integral positive definite symmetric `4×4` matrix `G` of determinant one, with **no supplied quaternion action**, in a changed inventory. It yields an integral equivalence to the identity, not just approximate reduction. It would also meet (H) on all inputs. This is a new issue compared with adding scalar-determinant *right* lattices: e.g. `BᵀB/m` in §5 has determinant one although `m` may be a horizontal prime. Use the same polynomial protected prime as in z81 and retain the positive `T_Π` queue, including Lag, and `¬ES(P)`.

**Hypotheses, not inherited theorems about this new inventory.** In this part change notation back to z81: `B≡ℤ` is the uncut signed PA scalar ring, `K=Frac B`, `C` its subpower reserve, `F=Frac C`, `A` a finite upper algebra, `E=Frac A`, `R` the arithmetic pullback or an uncut temporary completion, `S=R[C⁻¹]`. The **core** of §3 is not being used. Assume the enlarged interfaces in the **CONDITIONAL** result at `c8bcd29fe:notes/z101/NONSCALAR.md` §§0,14,18–19, **also with the twisted edges below interspersed**:

* z81 `FAREY_PROOF` §§3–5,7,12 free-line first-digit freezes, floor/row and Lag completions, scalar profiles, reserve digits, relative order and pair embeddings at marked places, together with the cut and reciprocal descent.
* z82 `FAREY_IE1` §§3.1,9,10 root orientation, geometric cover and scalar-point arguments, and content comparison at maximal localizations for these histories; z83 `IE1_DECIDER` §7 uniquely specified local branches on the three provisional lines; z84 `IE1_ALGO` §8 insertion and temporary prefixes. In particular use the **scalar determinant** right-lattice procedure of z101 §19 over the new histories. R3 there is not a review of this use.

Below I check the new edges against those hypotheses and give the reductions explicitly. There is no independent replay of those consequences on the enlarged inventory. Classical inputs include characteristic-zero Brauer purity on smooth varieties, the residue map at DVRs, Hochschild–Serre, Kummer and étale comparison, quaternion classification over ℚ and the compact-orbit facts cited in z101 §3. No positive conclusion of this part is used to deny `U` to the earlier inventory.

### 6.1. Working conventions

Use Hamilton quaternions `D` with the four-coordinate order, norm `N` and `L_a` denoting left multiplication. All lattice operations concern four-entry **columns**. Words such as scalar lattice allow fractional scalar bases over `K`; extension means taking their `R`-span. Constant denominator clearing over `B` is harmless when *testing* simultaneous arithmetic congruences, not when asserting equality of two integral lattices.

We can temporarily complete by ordinary floor/row edges and keep a finite prefix for finite data. In this completion the union `A∞` upstairs is a PID: localizing `R` by all nonzero scalars gives `A∞` by the profile property, hence Bézout. Every element has finite factorization into persistent upper primes. A nonzero ideal is principal by taking an element of minimum total prime multiplicity and forming a Bézout gcd with each other element. The same holds for `A∞[√−1]`: it is a finite étale domain over a PID, thus of dimension at most one and Noetherian, and a UFD by the geometric UFD/persistence property. This statement concerns the **upper** ring, never the discrete arithmetic ring. A chosen finite basis, its inverse module relations and all auxiliary coefficients in this union already occur in a finite prefix. In particular this use of completion does not appeal to a completed tower already solving the new tasks.

For arithmetic lattice tests one can localize the uncut Bézout domain `R[1/2]` at its maximal ideals (valuation rings), then extend the valued field to an algebraic closure. Membership in an old nonsingular basis descends by testing the entries of its inverse times the given columns. Similarly a finite ideal equality can be checked by the minimum value of its generators. The order `D` splits integrally after this extension since 2 is a unit. Right lattices become two copies of a column lattice under the matrix units, as in z101 §15. This paragraph concerns **all arithmetic** localizations after inverting 2, not just the z82 scalar content valuations.

## 7. Twisting the unit sphere of a right lattice

First take an integral basis matrix `H` with `det H=m²`, `m>0` arithmetic and odd, **not necessarily scalar**. Assume its image is right-stable and

```
                           G=HᵀH/m
```

is integral. Thus `det G=1`. Keep all these certificates in the current finite stage. Obtain `Q_*` of norm `m` in an old Lag prefix. The new upper trial is exactly

```
                        ZᵀG Z=1,               Q=H Z.                 (T)
```

It is **not** the unrestricted sphere `N(Q)=m`. In particular `Z` is to be regular upstairs even over the horizontal zeros of `m`.

**Horizontal trivialization after scalar extension.** Over `A∞[√−1]` in §6.1, the columns of the split right ideal `H` range independently over the same rank-two lattice. Take a two-column basis `W` there. Its determinant generates `(m)`, since its square generates `(m²)` and the ring is factorial. Rescale one column by a unit to make `det W=m`. Thus over a finite prefix after adjoining `√−1`, the coordinate map on `HZ` is `W X` where `X` runs over **four free matrix entries** under an invertible linear change from `Z`. This follows from the basis equalities in both directions, not just inclusion. The equation of (T) becomes `det X=1` even at the horizontal zeros, by cancelling `m` as a polynomial identity before taking fibres. In particular (T) is a torsor for right multiplication by `SL₁(D)`, with action defined over `A` by the right-stability matrices. This uses the constant quadratic extension to verify the torsor identity, not to change the ordered ring.

Consequences: after this constant extension the edge is a product with `SL₂`, smooth with geometrically integral fibres. Old prime persistence, constant contraction, geometric units and factoriality follow there as in z101 §12. Over a finite scalar extension not containing `√−1`, descend factoriality by normality and Hilbert 90: the pullback of a divisor is principal and the conjugate ratios of a defining function are constant units, so it can be rescaled to descend, with coefficient one on pullback of unramified prime divisors. Old fibres are geometrically integral relative to their generic fields by the torsor calculation. The generic fibre is rational over the old field by `H⁻¹ Q_*` and the unit sphere; its geometric finite covers are trivial. The scalar-point argument can choose an old positive chart avoiding `m=0` and specialize the same point there. The degree filtration on the generic fibre still has integral associated graded cone, and the leading degree of a regular function over the old field is nonnegative. Taking its negative gives reciprocal descent as in z81 §4 with the constant contraction just proved. This explains why the change is compatible with ordinary ES protection, yet not covered by §3: the variable change trivializing the group is over the quadratic extension and is not asserted over the old ordered upper ring.

### 7.1. One simultaneous vertical prescription

Write `m=c h`, `c∈B⁺` its scalar content; `h` has value zero at all scalar primes. Then `c` is odd and `h,c` are coprime by factor calculus. Off the support of `c`, `U_*=H⁻¹ L_{Q_*}` is an integral isometry with integral inverse from the unit sphere to (T) in local coordinates. On the support one cannot use `H⁻¹` on an arbitrary norm point. Construct a single `y∈H R⁴` with `N(y)≡m mod c²` as follows (skip if `c=1`).

Work in a temporary completion. The right lattice `J=H R⁴+c² R⁴` has scalar determinant in absolute value since it contains `c²R⁴`. At all scalar primes of `c`, `H` already spans `c² R⁴` in the sense of containing it locally by the adjugate, since `v_q(m)=v_q(c)`; off `c` the sum is full. Thus the determinant is `c²`. Split modulo `c²` by a scalar matrix presentation as in z101 §14.1. By the column argument of z101 §19 the two columns range independently over a module whose preimage has basis `W` of determinant `c`: indeed it contains `c²R²`, and after exact local splitting the two-copy determinant is the determinant of `J`. The matrix `W diag(1,h)` belongs to the prescribed module on each column and has determinant `m`. Lift its residue to `y∈H R⁴` by definition of `J`. Only finitely many old rows and equalities are retained. The congruence now holds in the actual ring, not merely prime by prime.

At `q|c` let `λ²=m/N(y)`, `v_q(λ−1)>0`. The ratio differs from 1 by positive value, and 2 is a unit. The branch is unique in the valued algebraic closure and lies in the old henselization. Set `V_q=y λ` there and `V_q=Q_*` elsewhere. Then

```
         U_q=H⁻¹ L_{V_q},          U_qᵀ G U_q=1,          det U_q=1.
```

On the support the entries are integral by right stability and `y∈H R⁴`; determinant one gives the integral inverse. This construction does not require the arithmetic ideal `(m)` to be generated by a scalar.

Take the provisional three free lines and integral stereographic unit quaternion `X` of z101 §14.2, and use `Z=U_q X` at every place. The provisional denominator has value zero everywhere by the three first freezes. The vertical assignment is injective on the sphere field by algebraic independence over the old henselization. On the marked support every fraction is evaluated using old and provisional parameters and **one** uniquely specified square root, so the z83 §7 profile and common-digit argument, with pair embedding as in z101 §18, applies. Off the support it is a rational change over the old field. The `λ` are not new upper coordinates.

For a function `f(Z)` integral in the trial, let `w_q(X)=f(U_q X)` in monic normal form. Its coefficients are integral up to a common `C` denominator, just as in z101 §18. Indeed off `c` apply the inverse stereographic coefficient bound. On `c` the product `w_q(X) w_q(−X)` descends to one function over the old field by evenness in `λ`. The two factors have the same monic minimum `μ_q`, their product has minimum `2μ_q` since the residual unit quadric is integral in odd characteristic, and the provisional evaluation of the product has value at most `2μ_q+v_q D₀` for one `D₀∈C⁺` by the backwards-coefficient estimate. Each factor is ≥`μ_q` in value and the chosen one is ≥0, so `μ_q≥−v_q D₀`. This proof does not interchange one finite precision at small primes with all `C` precisions.

### 7.2. Angular dichotomy for a torsor

Use the order trial `Z=U_* X` with fresh unit angular residues as in z101 §14.2, independently of the vertical charts. This field change is over the old ordered field, so the relative size group and Cauchy residue conditions are those for a unit sphere. If the hull condition survives, we have an upper section over the **new** stage, namely its generic point. If it fails, I claim there is an upper section already over the **old** stage. It need not be arithmetic.

Take a bounded violating function `f` in the localized pullback, nonconstant on the fibre by contraction. Write `w(X)=f(U_* X)`, an element of a fixed degree representation of `SL₁(D)` over the old field. Its monic coefficients are order-bounded by the angular test. For a point `z` of (T) define the vector `w_z(X)=f(z·X)` using the torsor action. This is regular in `z`, and changing the point acts by a left substitution in the argument. Each polynomial invariant therefore descends to an element of **`A`**, not merely of `E`: check on the product after adjoining `√−1`, where invariance means constant along the group, and descend. By §7.1 these invariants have vertical integrality up to `C`, and order boundedness puts them in `F`. This argument avoids assuming that an entry of `U_*` with denominator `m` is regular upstairs.

Take a scalar point `o` of the full chart as above and let `w₀=w_o`. The compact-form closed-orbit argument of z101 §3 applies to the ordered generic vector and this scalar vector. The map from (T) factors through that same closed orbit: its equations hold on the generic torsor, hence everywhere by regularity. Over a geometric trivialization the locus `w_z=w₀` is the pullback of the ordinary orbit transporter, so globally it is a torsor over `Spec A` under the stabilizer of `w₀` (right action). Its group is finite or has torus identity component, as in z101 §3. After extending constants algebraically the finite component cover is trivial by the divisorial cover property; the residual torus torsor is trivial by geometric factoriality. A section normalized to take the chosen value at `o` is unique by constant geometric units, so descends. This proves the claim. It is the **reduction of a potentially nontrivial torsor**, not an invocation of an old integral quaternion generator on the horizontal line.

## 8. From an upper section to scalar similarity

In either branch there is now a point `z` of (T) regular upstairs. Put `Q=Hz`. By the torsor isomorphism the matrix `W=L_Q⁻¹ H` and its inverse are regular upstairs: left multiplication by `Q` generates the upper right lattice, as can also be checked after splitting by the determinant-one matrix in §7. `det W=1` and `Wᵀ W=G`. Its column module over the arithmetic ring is right-stable even if `W` has some vertical denominators: the right-action matrices in the basis `W` are those of `H`.

Clear the fractional scalar profiles by a minimal positive common denominator `d∈B`. The 2-part of `d` is at most 2. Indeed the norms of the columns are integral; at the dyadic place a primitive integral four-tuple has sum-of-squares value at most 2 by squares mod 8 (use the pair embedding or the residue digits). Thus an entry of negative value has value at least `−1`. Now `d W` is an arithmetic right lattice of scalar determinant `d⁴`. If `d=2d₁` with `d₁` odd, replace it temporarily by the sum of that lattice with `d₁⁴ R⁴`. This has determinant `d₁⁴`: check the valuations on the scalar determinant as in §7.1. The sum contains the original lattice and 16 times the sum lies in the original by adjugates. For odd `d` no replacement is needed.

Apply the assumed z101 §19 scalar-determinant right-lattice procedure to the odd lattice in a finite continuation. It gives **similarity by left multiplication to a scalar fractional lattice**, not merely a bound on a first vector. Restore the original lattice by the reserve digit argument of z101 §17 on the index sandwich with 16. In particular in the original basis of `H` the form `G` is integrally equivalent to a **scalar** Gram matrix: a common left multiplier scales norms by its scalar norm, and after undoing `d` the scalar Gram entries are arithmetic by the original integral `G`, hence in `B`. Its determinant is 1. A positive integral scalar form of determinant one in dimension at most four is isometric to the identity by true arithmetic: the ball of squared radius 2 has volume greater than `2^n` for `1≤n≤4`, so Minkowski gives a norm-one vector and an orthogonal integral splitting; iterate. This argument justifies the use in `B` by transfer of the fixed-dimensional arithmetic conclusion. It does not import convex-body theorems into `U`.

**Variant for later use.** Every full-rank integral Hamilton right lattice, even without any normalized determinant condition, can be made similar by a common left multiplier to a scalar fractional lattice. Indeed work temporarily over the Bézout completion. For a basis `J` take `δ=|det J|` and let `b` be the positive gcd of the Gram entries. Over `R[1/2]`, `(δ)=(b²)`: check in each valuation as in §6.1, where the lattice becomes `Y M₂(𝒪)` and the norm Gram ideal is generated by `det Y` (determinant as a quadratic form is unimodular up to powers of 2). To use this equality **first divide out the content of all sixteen entries**. This changes neither the problem up to a scalar if that content is scalar, nor the more general conclusion allowing a common left multiplier of nonscalar norm. In this variant we allow the latter; a central arithmetic factor is absorbed into the left multiplier. After normalization a column is primitive modulo 2, so the power of 2 dividing `b` is at most 4 by squares mod 8. Write `b=2^e m` with `m` odd. The equality after localization gives `δ=2^f m²` with `f` an ordinary nonnegative integer: the only positive units after inverting 2 are ordinary powers of 2 by discreteness, and `m` is odd. Take the sum of the normalized lattice with `m² R⁴`. It is right-stable, unchanged after inverting 2, has determinant `m²` (it contains `m² R⁴`, so has odd determinant), and has integral Gram divided by `m`, by the localized equality and oddness. It is therefore a task of §7. Multiplying the sum by `2^f` puts it in the initial normalized lattice. Restore that finite-index change by reserve digits as before, and multiply back the content. The new scalar basis is fractional; only the common left factor need not have scalar norm. Conjugation gives the reversed statement for left lattices.

## 9. Removing the supplied action in rank four

Now let `G` be an **arbitrary** positive definite symmetric arithmetic `4×4` matrix with `det G=1`. Two issues intervene before §8 applies: isometry over the fraction field, and separating the two sides of a matrix lattice. Neither right stability nor an integral Gram factor is part of the input.

### 9.1. Rational isometry

**Brauer descent.** On a finite upper stage the oriented even Clifford algebra of this form has quaternion components, Azumaya since 2 and the determinant are units upstairs and the discriminant is a square. Let `b` be the generic class of a component. It comes from `Br(K)`. Here is the argument, with the geometric hypotheses visible.

Induct backwards on the field tower, maintaining absence of ramification at each height-one prime of the corresponding upper ring. Restrict first to the generic affine fibre over the previous field. It is affine space or a smooth affine quadric of dimension three (we use only rank-four sphere edges in this positive construction). Its codimension-one points are height-one after localization. By purity the class extends to the fibre, whose Brauer group is the image of the base field: for the affine quadric over algebraic constants this is `SL₂`, with zero Picard and geometric Brauer group (Kummer and comparison with `S³` in every finite order); apply Hochschild–Serre. Affine space is immediate by the same reasoning. For an old prime divisor, the surviving prime over it has index one and geometrically integral residue extension: a polynomial or nonempty row chart, a rank-four sphere even at a zero target, or the twisted torsor of §7. Thus the residue character of the descended class injects under restriction there, by regularity and the DVR residue formula. It is zero. This descends *unramifiedness*, without applying smooth purity to possibly singular total stage rings. At the polynomial seed use affine space again.

Choose a scalar point of a positive finite open chart avoiding all denominators of the generic Brauer equivalence. Such points exist by the assumed density interface, including the scalar chart in §7. More explicitly the equality of Brauer classes can be spread by a matrix-algebra isomorphism with finitely many denominators, and positivity by the principal minors. Specializing shows that the constant class is represented by a definite quaternion `D₀/K` (for diagonal coefficients `a,b,c,d` with square product take `(-b/a,−c/a)`).

**No odd ramification.** At every odd PA prime `q` the original arithmetic Gram matrix is integral in the corresponding elementary local-field pair with determinant one. In such a field every integral unimodular rank-four form with determinant one is isometric to the identity, by transfer from ordinary odd local fields (finite-field classification by determinant, then lifting an invertible matrix by smoothness since 2 is a unit). Hamilton splits there, so `D₀` splits as well. This gives a **scalar** splitting test: clear scalar denominators of a norm form of `D₀`; for every scalar precision take a primitive zero modulo the full `q`-part, by approximating an integral local zero with a unit coordinate and reflecting the existential arithmetic test in the pair. In ordinary arithmetic this all-precisions test is equivalent to local splitting by compactness of the `q`-adic integral ball. The statement that a definite rational quaternion passing these tests at every odd prime has Hamilton class is true by rational quaternion classification and reciprocity (only 2 can accompany infinity). It is first-order in the scalar arithmetic with the just-described congruence criterion and a rational algebra isomorphism as conclusion. Transfer that statement to `B`. There is no attempt to use reciprocity in `S` or to choose a single common valued host.

Hence over `E` the form is similar to Hamilton norm. Indeed diagonalize with first pivot `a=G₁₁`; after dividing by `a` the last entry agrees with the product of the middle two up to a square. The resulting quaternion form is precisely the norm of the component just classified. Obtain a Lag witness of norm `a>0` in a finite continuation; left multiplication realizes the scaling by `a`. Thus there is a field matrix `U` with `G=Uᵀ U` and `det U=±1`.

### 9.2. Two sides, not one

Clear `U` by a nonzero arithmetic element `d` and let `M=dU R⁴` in the Hamilton algebra over the fraction field. This is possible since vertical scalar denominators and upper denominators can be cleared; here `d` can be nonscalar. Put

```
       I=M D(R),          J=D(R) M,       c=gcd(entries of dU),
```

where products denote spans. They have finite bases by Bézout. The key identity is

```
                        I J = c M            over R[1/2].           (4)
```

Check at a valuation as in §6.1. Over the algebraically closed valued extension, the unit-determinant Gram `G` is equivalent over the valuation ring to the split determinant form: diagonalize by unit pivots (a unit off-diagonal entry gives a unit norm by polarization if needed), and take square roots of units. Thus `M` has the shape `A M₂(𝒪) B'`. Indeed the field similitudes of the two-by-two determinant are left and right multiplication, possibly with transposition (preserve or exchange the two rulings of the projective rank-one quadric; after the induced projective linear actions the remaining map is scalar). Transposition preserves the whole standard module. Write `a,b` for generators of the fractional ideals of entries of `A,B'`. Matrix units give

```
       I=b A M₂(𝒪),       J=a M₂(𝒪) B',       (c)=(ab),
```

since all pairwise products of entries occur among the generators for `M`. This proves (4), with no scalarity assumption on `c`. Clearing a finite number of denominators gives the corresponding sandwich by ordinary powers of 2 over `R`. All these identities survive further scalar extensions of the arithmetic ring by their finite witnesses.

Apply the last paragraph of §8 successively to `I,J` (right, respectively left), in finite prefixes. Their product now has the shape `Q Λ Q'`, where `Λ` is a scalar fractional lattice: take the span of the products of the two scalar bases, using scalar Hermite reduction. It has full rank by (4). The dyadic sandwich shows that `M` is also of this form after absorbing `1/c` and a power of 2 into one multiplier and correcting the intermediate lattice by ordinary residue representatives as in §8. Dividing by `d` gives this description for the original `U R⁴`.

The resulting similarity scale `s=N(Q)N(Q')` (absorbing all common factors) is **now** scalar: `s⁴` times a nonzero scalar Gram determinant equals 1 by basis change; `K` is relatively algebraically closed in the upper field since each generic fibre is geometrically integral. Comparing the resulting basis with `U` therefore gives an integral equivalence from `G` to a scalar integral determinant-one form. Apply the last scalar argument of §8. This proves the promised identity equivalence without a right action on `G`.

## 10. What this repair would and would not give

Queue the finite tasks in the uncut tower. In the cut the identity equivalence `VᵀG V=1` is bounded: the square of each entry in row `j` of `V` is at most `(G⁻¹)_{jj}` by the metric Cauchy inequality. The inverse is integral and bounded by adjugates. The same argument applies to dimensions below four by padding with identities: the added unit vectors map to signed coordinate vectors by discreteness. For §5 this gives a vector of exact norm `m` on the prescribed line; the entire lattice obtains an orthogonal basis. The previous obstruction cannot be reapplied: the upper coordinate change on a twist is in general only obtained after splitting Hamilton, which would destroy the anisotropic-residue premise in §3.

This targets a class of **unimodular** inputs in a different inventory, conditionally on §6. It is neither the full LLL graph on arbitrary matrices nor an induction on theorem-rule derivations. In particular a diagonal form with nonscalar determinant need not have any scalar-basis transport, and dividing a general Gram by its determinant generally breaks integrality. The z101 power-cut assumptions, their new uses in §§6–9, and the two-sided lattice identity should be checked independently. The screens of §5 continue to apply.

## 11. Even after that repair: the obstruction moves to determinant nine

**PROVED, independently of whether the construction of §§6–10 works.** Add to §2's allowed inventory arbitrary twists of type (T) as used above: a full regular affine quadric with old constant contraction, prime-fibre injections as in §2, and generic quadratic part similar over the old field to Hamilton norm. Here require that all finite upper stages be geometrically integral over `K`, as in the intended application. For this obstruction assume the scalar Hamilton class `H` and `D₃=(−1,−3)` are independent of one another in `Br(K)[2]` (it suffices that `[D₃]` be outside `⟨[H]⟩`). This holds for `K=Frac B`, `B≡ℤ`: over `ℚ₃`, Hamilton splits but `D₃` does not, and absence of splitting for `D₃` and `D₃⊗H` over the rationals transfers by fixed-size algebra identities. This assumption on the constants is unnecessary for §§1–4.

Use the same core as §3, **never** retaining a twist even if the ordinate target is 1. Maintain `[D₃]` outside the subgroup generated by `[H]` over the residue field of the pole valuation. The untwisted sphere steps preserve this by the same Brauer injection as before. On a twist take minus degree over the old field first. Its residue is the function field of the projective zero cone of the generic quadratic part, isomorphic over the old field to the **constant** Hamilton projective cone. One can now extend the old valuation by generic reduction in those constant coordinates and compose; this use of a field change in the *first residue* is legitimate even if the coordinate change has poles for the old valuation. The final residue is the function field of the Hamilton norm-zero surface over the previous residue field. The surface is the product of the image and kernel conics (split over an algebraic closure, descent by conjugation); over either conic the other becomes rational. Thus the Brauer kernel is precisely the Hamilton subgroup by the conic kernel theorem (also z101 §7). This preserves the invariant. Any nonconstant dependence on the twist was already polar in the first component; remaining constants contract. The proof of §3.3 about transcendence on the horizontal fibre uses only injection on this edge. The no-named-input proof also works: if needed, regularity of the generic extension on a twist follows from geometric integrality of that affine quadric. We get §3's norm-core conclusion for `N₃=a²+b²+3(c²+d²)`.

Take `i=6nT`, `m=1+i²`, and the two congruences for the matrix

```
                      [ a+i b        c+i d ]
                      [ 3(−c+i d)    a−i b ].
```

The polynomial basis calculation works as before: `u=a+i b,v=c+i d`, `2i b≡u−tv`, `6i d≡tu+3v`, with inverses `−3nT` and `−nT` respectively. The input basis `B` has determinant `±m²`. The z84 §4.1 Gram theorem with metric `D=diag(1,1,3,3)` gives a positive first norm `M` with `M⁴≤2⁶·9m⁴`, so `M=j m`, `1≤j≤4`. This is again a genuine `U`-provable bounded graph with quotient witnesses: the calculation uses fixed-rank LLL and no assertions about prime fields. Equivalently feed the **integral positive Gram** `Bᵀ D B/m` to the graph on the standard basis; its determinant is **9**, not 1. Its entries are integral even as polynomials: the columns satisfy the two line equations formally mod `m`, and 2 is a unit there, so all polar pairings vanish. Norm-core descent and the transverse-slope contradiction of §4 apply without change. With the explicit free coordinate one can take `n=1`; for the general Bézout version use the cofinite choice there. Thus the obstruction survives all the Hamilton twists used to repair determinant one.

More generally, for a finite collection of twist types with generic quadratic parts similar to **fixed scalar** quaternion norms, use the same proof with the subgroup they generate, and an outside definite class of type `D_r=(−1,−r)` for fixed ordinary `r` if available. Use `i=2r nT`, and the bound `j≤√(8r)`. Such an `r` exists for finitely many ordinary rational twist types over the true-arithmetic scalar field by choosing a prime `3 mod 4` away from their finite rational ramification sets. This does **not** refute a queue with variable horizontal twists. The distinction from z101 §7: **untwisted** scalar-coefficient spheres here can already include every type at every target; the horizontal line forces a new constraint on the **twists**.

**Replay of a finite sanity check (not evidence for the tower).** For `x=1,…,7`, `0≤t<m=1+4x²`, direct ordinary enumeration gives 567 inputs and 4,536 norm-`m` points, eight per line. This checks only the signs of §1's triangular formula and one finite control. Reproduce in the repository with `ulimit -v 6000000; timeout 60 uv run --offline --no-project python -B -` and the following input:

```python
from math import isqrt
from itertools import product
for x in range(1, 8):
    i = 2*x
    m = 1+i*i
    J = range(-isqrt(m), isqrt(m)+1)
    pts = [p for p in product(J, repeat=4) if sum(a*a for a in p) == m]
    for t in range(m):
        n = 0
        for a,b,c,d in pts:
            u,v = a+i*b,c+i*d
            hit = (-c+i*d-t*u)%m == (a-i*b-t*v)%m == 0
            assert hit == ((b+x*(u-t*v))%m == (d+x*(t*u+v))%m == 0)
            n += hit
        assert n == 8
```

Next geometric question: can a version of (T) use all variable scalar types on horizontal line moduli, and what *non-quaternionic* test would survive? Do not infer this from §7 at primes where the integral order has bad reduction.