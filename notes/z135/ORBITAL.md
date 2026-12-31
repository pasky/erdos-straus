# ORBITAL — the first change of sign in the directed divisor graph

## §0

Result: For each sufficiently large prescribed prime least nonresidue ℓ, the first negative layer from 1 can have depth `z ≍ ℓ^{1/(1+ρ)}` (`ζ(ρ)=2`; achievable, not claimed optimal), with exponentially many eligible negative vertices and all three slots empty throughout the ball; at the activating parent the divisor ratios of `X_z` (equivalently `p X_z`) miss **only** −1.

Extension (§7): The same conclusions at the same depth even with both `y|p+x` and `y|px+1` as arrows, on a separate prime family. The constant numerator of a reduced affine vertex cannot increase when following a split quadratic to a moving child.

Label: CONDITIONAL on the quantitative Hardy–Littlewood prime-tuples hypothesis for finite affine systems (§2); also Dirichlet, quadratic reciprocity, the divisor bound and elementary quadratic ideal theory. §7 uses Schinzel H up to degree two and the affine hypothesis just for `W,4W−1`; no Pell count there. §1 and the counting bound in §3 are PROVED (for the mixed edge decoder using DEDEKIND_ES §4).

Scope: Infinitely many soluble primes per ℓ. The graph takes every divisor below p of `p+x` from the current x, without a color restriction. All three slots at visited levels are tested, not all used to generate edges. No obstruction to other roots, later layers, or unrooted forcing. No ES proof or disproof.

Review: Cross-lab hostile [Opus 5.5](../../data/z135/xreview/REVIEW_ORBITAL_OPUS.md), `241a4c657`, ACCEPT-WITH-FIXES on `169125c80` (base `189688fc7`, §7 extension `169125c80`). Checked §§1–7 and §8’s table by hand, line by line. R1–5: exponent boxes for all 14 eligible W below 700, ordered-factor count for integer `T<1500`, symbolic §6 identities and sampled §7 split algebra, formal trees at `z=11,43,59`, all four §8 rows. No recheck of the DEDEKIND_ES decoder, z122 WILD beyond restated arguments, other comparisons, priority or Lean; no numerical instance of the conditional construction. F1–7 addressed here; edits not re-audited.

Triage: BARRIER-SCOPED / METHOD-CX.

STATUS delta: none.

## 1. Fixed-prime exit and what to shorten

Use the graph of [z122 WILD §§1–2](../z122/WILD.md), here at any prime `p≡1 (8)`: all `1≤x<p`, arrows `x→y` iff `y|p+x`, signs `χ(x)=(x/p)`. A mixed cycle visits both signs. The target is a **mixed two-cycle anywhere**, not an arbitrary cycle through a negative vertex. Indeed `x↔y` implies `(x,y)=1` and `p=txy−x−y`, and `χ(ty−1)=χ(xy)`; the negative word pays by [DEDEKIND_ES §4](../../DEDEKIND_ES.md), including Cor. 4.6 for boundary words. For `x≡3 mod 4` there is the independent exit through any one of the three slots

    X_x=(p+x)/4,      p C_x=p(x+1)/4,      p Y_x=p(px+1)/4.                (1)

It pays if this denominator occurs in any positive solution, equivalently if a ratio of two divisors of `p X_x`, `p C_x` or `Y_x`, respectively, is −1 modulo x. In fact the residual is `x/N` for the stated budget N, coprime to x. Reducing the ratio of the two remaining denominators gives `u+v=nx, uv|N`; conversely, for `N=g u v` use denominators `g u n,g v n`. An opposite divisor pair reduces to such a pair by cancelling its gcd. Call `x≡3 mod 4` eligible.

The ball `B_j` of vertices reached in at most j arrows from 1 contains `1,…,min(j+1,p−1)`: each `m>1` has a strictly smaller predecessor `[−p]_m` (least positive representative). Thus the first negative depth d exists, and

    d ≤ [−p]_ℓ < ℓ,                                                       (2)

where ℓ is the least nonresidue. A shortest mixed cycle **through 1** has length `d+1`, since every vertex points to 1. A direct payment at any eligible x requires a negative divisor of `p+x`: for each prime `r|X_x`, `(r/x)=χ(r)` by reciprocity, also for 2 since then `x≡7 mod 8`. The p in the budget has symbol `(p/x)=χ(x)`, itself the product sign of `X_x`. A static payment requires `χ(x)=−1`, since every prime of `C_x` has symbol + at x by the same calculation with 1 in place of p. Similarly every prime of `Y_x` has symbol χ at x since `p≡−1/x` at its odd factors. So an inverse payment needs a negative factor of `Y_x`, **not** necessarily one of `p+x`.

I tried to extract a reciprocal edge or payment at the first change of sign, allowing all ties. The result below defeats even testing the **whole ball** through that layer. Compare the reciprocal-edge forest of [LOWER_TAIL_ASTRA §3](../../LOWER_TAIL_ASTRA.md), the sign-preserving saturation of [z83 ES_JUGULAR §1](../z83/ES_JUGULAR.md), the minimum **product** of [z122 WILD](../z122/WILD.md) and selected cycles of [WILD2](../z122/WILD2.md). Here the paths may keep changing their affine formulas and need not be shortest or sign-preserving. The extremal half-progression at an individual window has finite precedents in [z84 SUMPROD_EXPAND §3](../z84/SUMPROD_EXPAND.md); compare also the shift programming in [z132 FORCE §3](../z132/FORCE.md). No priority claim.

## 2. Statement

Assume that any fixed admissible list of k distinct nonproportional integer affine linear forms with positive slopes takes simultaneous prime values at `≫ T/(log T)^k` integers in `(T,2T]`, with the constant and onset depending on the list. Write `ρ∈(1,2)` for the solution of `ζ(ρ)=2`. For **each sufficiently large prime ℓ**, there are `z ≍ ℓ^{1/(1+ρ)}` prime and infinitely many primes `p≡1 (840)` with least nonresidue ℓ such that:

* `d=z`; the only parent in `B_{z−1}` sending an edge to a negative is z, reached by `1→2→…→z`. At least `2^{(1/4−o(1))z}` different negative children are eligible, all on shortest mixed cycles through 1.
* The divisors of `X_z` occupy exactly half the units modulo z; their ratios occupy **every unit except −1**. Both assertions remain true with `p X_z` instead. There are `(1/4+o(1))z` distinct negative primes in `X_z`.
* Every slot (1) at every eligible `x∈B_z` misses. Yet p has a (★) solution, where ★ is the `c=1` Type II line `p=4uBC−u−B` ([FRONTIER §2.1](../../FRONTIER.md)).

The asymptotics in z are as ℓ grows; the infinitude in p is after ℓ is fixed. This achievable depth comes from the ℓ-digit budget against `O(z^{1+ρ})` formal entries. The general upper bound here is only `d<ℓ` in (2); whether d can reach `ℓ^{1−o(1)}` is open. Neither the location of the **unrooted** shortest mixed cycle nor the smallest successful denominator is optimized here.

## 3. Counting the complete affine list

Take `z` with `c ℓ^{1/(1+ρ)} < z < 2c ℓ^{1/(1+ρ)}`, `z=4W−1` and `W≡3 mod 4` prime, where c is a sufficiently small absolute constant. This is possible by §2's hypothesis on the two forms `4t+3,16t+11` (at 2 both are odd, at larger primes at most two exclusions; use `T=c ℓ^{1/(1+ρ)}/16` and discard O(1) endpoints). Treat z as fixed henceforth.

The regular list starts with all constants `b≤z+1`, `b≥1`. Write each entry as `x=(A p+B)/D`, initially `(0,b,1)` with B=b throughout. Its height is `h=x(1)=(A+B)/D`. Allow strings of at most z operations

    x ↦ (p+x)/a,    a≥2,    a|h+1;    (A,D) ↦ (A+D,aD),    h ↦ (h+1)/a.    (3)

All heights are integers in `[1,z+1]` and `0≤A<D`. We overcount by allowing arbitrary starting constants at full depth.

**Count.** There are `O(z^{1+ρ})` entries including multiplicity of the strings. Delete the final string of steps from height 1 (necessarily `a=2`). In the remaining steps the starting heights decrease by a factor at least `4/3` until they stop. Thus their reciprocal sum is bounded absolutely. If H is the ending height of this shortened string,

    H ∏ a = b ∏ (1+1/h) ≤ C z

for absolute C, with h the starting height at each step. The reversed rule `h=a h′−1` recovers b from H and the ordered factors. The number `F(T)` of strings of integers ≥2 with product ≤T, empty included, satisfies `F(T)≤T^ρ` for `T≥1`: induct in `F(T)=1+∑_{2≤a≤T}F(T/a)`, using `T^ρ∑_{a>T}a^{−ρ}≥1` (clear below 2; above, integrate from `T+1`, giving at least `T²/(T+1)` since `ρ<2`). Hence `∑_{H≤Cz}F(Cz/H)≤2(Cz)^ρ`. Restoring the tail costs at most `z+1` choices.

Choose a nonsquare unit digit of p modulo ℓ such that

    (A+D)p+B ≠ 0 (mod ℓ)   for every regular entry,
    p b+1 ≠ 0 (mod ℓ)       for 1≤b≤z+1.                                 (4)

Each condition costs at most one digit since `B≤z+1<ℓ`. For small enough c the count above leaves such a digit. Every D is an ℓ-unit by (3). The large possible dyadic tail cannot be treated by assuming the affine coefficients are less than ℓ.

## 4. A single planted split

Put `N=z−1`, `g=N/ord_z(W)`. Then g is even since `W≡1/4 mod z` and `g=o(z)` since `4^{ord_z(W)}≡1 mod z`. Choose a primitive root λ with `W=λ^g mod z`: for any initial generator the exponent of W is g times a unit modulo `N/g`, lift that unit to one modulo N by CRT. Put

    M=(N/2−1−g)/2 = (1/4+o(1))z.

This is integral since `z≡3 mod 4`. Choose by Dirichlet distinct primes `R_1,…,R_M`, product R, all equal to λ modulo z and 1 modulo `4ℓ`. We take them in order, each greater than ℓ, each 1 modulo all earlier ones, each larger than `100z⁷` times the product of its predecessors, and larger than every nonzero `|(A+D)z−B|` in §3. Choose `v=4z+3` and an additional prime `U≡−1 mod 4v`, bigger than all parameters and absolute nonzero numerators arising by evaluation at `p=−v` in the following list. U will force ★ elsewhere.

Prescribe p as in (4), `p≡−v mod U`, and `p≡−z+R_i mod R_i²` for each i. At all other required primes take p arbitrarily close to 1, in particular `p≡1 mod 840`, modulo `16z` and at every prime below ℓ. Require primality of p and of these affine forms:

1. `(p+x)/(h+1)` for every regular entry except the constant z;
2. `P=(p+z)/(4W R)`;
3. `(p+b)/(1+b)` for `b=W r`, `1<r|R`, and `(p b+1)/(b+1)` both for these b and all `1≤b≤z+1`.

**Admissibility.** At ordinary primes the forms have value 1 at `p=1`, except P which gives the unit `1/R`. The only nonordinary primes are ℓ, the `R_i` and U. For item 1 all denominators are units there. The ℓ-test is (4), and `(A+D)z=B` would require the omitted constant z; similarly `(A+D)v=B` is impossible. In item 2 the ℓ-test is again (4), and at `R_i` the prescribed valuation is exactly one before dividing. For item 3 at ℓ the large b reduce to W, so both tests are covered. At `R_i` every b in item 3 reduces either to 0 or to a positive integer `b₀<R_i/(2z)` by the hierarchical choices: take only the factors with index below i if `R_i∤b`. For the large b this `b₀` is either W or greater than z. Thus `b+1` and `1−zb` are units, and so is `b−z` whenever the direct form in item 3 is needed. At U neither `b−v` for the large b nor `1−vb` vanishes. The asserted sizes can be imposed after the finite lists have been formed, as v, R and all regular entries are independent of U.

Use a single arithmetic progression, to enough precision at all denominator primes and all primes through the number of forms to make the forms integral and units at these primes, with all prescribed congruences. At larger primes outside this modulus there are fewer forbidden residues than the prime (the slopes are positive; include all primes dividing any slope numerator in the modulus too). The resulting integer forms are primitive: primes in the modulus see units, the others nonzero slopes. Discard duplicates. Thus §2 supplies `≫ T/(log T)^K` candidate p of size `≍T` for fixed parameters, K the final list length. We shall discard `O(T^{1/2+o(1)})` values in §6. All implicit constants hereafter may depend on the fixed data.

These primes have the required least nonresidue by reciprocity. They are soluble: `p+v=U j`, `U=4tv−1`, giving `p=4tvj−v−j`, i.e. ★ with `(u,B,C)=(v,j,t)` (denominators `tvj,ptj,ptv`). Also `P≡1 mod 4` and `P≡λ^{−M} mod z`. Each `χ(R_i)=(−z/R_i)=(R_i/z)=−1`. Thus `X_z=W R P` has M or `M+1` negative primes. Its divisor exponents to base λ modulo z run over

    [0,M]+{0,−M}+{0,g}=[−M,M+g].

Here `g≤2M+1` eventually. This is a half-interval by the choice of M. Differences run from `−(N/2−1)` to `N/2−1`, missing just −1 as a unit. The p factor is 1 modulo z. In particular neither the number of negative primes nor this almost-full signed box pays the direct slot.

## 5. All paths, including the first mixed cycles

In the ball through depth z, as long as a path has not taken an arrow **out of** the constant z, every visited x is regular. In fact at regular x other than z, `p+x=(h+1)Q` with Q the prime in item 1. Its divisors are constants dividing `h+1`, or `(p+x)/a` with `a|h+1`; `a=1` is excluded by the vertex bound. These are precisely a reset to a constant or a step (3), subject to that bound. At depth j the height is at most `j+1`, and increases by one only at the maximal constant reset. This proves the assertion by induction and shows that reaching the constant z needs at least `z−1` edges, with equality only on `1→…→z`, which exists because `p≡1` at the small moduli. Nonconstant entries grow with p and cannot accidentally equal a small constant for large p.

Every such regular vertex is positive in character: the small primes of `h+1` are positive, and `χ(p+x)=χ(x)` forces the sign of Q inductively. This excludes direct and static slots there, using item 1 even at the last layer and §4 for the exceptional direct slot at z. Item 3 excludes the inverse slot at all small constants by the same prime-sign argument (`χ(p b+1)=1`).

The only extra vertices needed are thus the children of z. An eligible child must be of the form

    x=W r    or    x=W r P=(p+z)/D,    r|R,   D=4R/r,                        (5)

since all odd factors other than W in `p+z=4W R P` are 1 modulo 4. For odd numbers of factors in r, `W r` is negative; these give `2^{M−1}` distinct eligible vertices at depth z. They close the indicated simple mixed cycles by going back to 1. No other parent can have sent an edge to a negative at depth ≤z. These statements also hold after the deletion in §6.

**Constant children.** It remains here to treat `x=W r` with `1<r|R`. Write `C=C_x`. By item 3 the budgets `X_x` and `Y_x` are each C times one prime congruent respectively to p and 1 modulo x. As `p≡−z mod x`, any of the three payments would give

    x | u + (−z)^j w,     u w|C,    0≤j≤2,

by cancelling the common factors and interchanging the sides if necessary. We have `z∤C`: the contrary would give `W λ^i≡−1 mod z` with `1≤i≤M`, impossible by the exponent interval of §4. Hence the displayed sum is not zero as an integer. The larger of `u,w` is at least `x/(1+z²)`. Write it as `C/e`, so `e≤1+z²` and the other factor divides e. Multiplying the congruence by `4e` gives either `1+4e(−z)^j w` or `4e u+(−z)^j` divisible by x. Both are nonzero by parity, and their magnitudes are `O(z⁶)`. Since `R_1>100 z⁷` this is impossible (the magnitudes are ≤`1+4(1+z²)² z²`).

**Moving children: direct and static.** Take Z equal to `X_x` or `C_x` at the second form in (5). A payment gives `J|Z²`, `0<J≤Z`, `J≡−p^e Z mod x` with `e∈{0,±1}` by stripping p from the ratio, orienting the remaining ratio ≤1 and multiplying by Z. Since `p=D x−z`, the residues are the rational numbers

    c=−(−z)^e Z(0),    Z(0)=−z/4 or 1/4

when Z is written as an affine function of x. The denominators are units modulo x because `(x,4z)=1`. None is integral. From `Z=O_D(x)`, J lies on one of finitely many lines `J=c+t x`, where t has bounded magnitude and bounded denominator. On any line occurring infinitely often, J is nonconstant and proportional to Z: writing `Z=αx+β`, we have `δ=tβ−αc=tZ−αJ`. Clearing fixed denominators, `J|Z²` implies `J|(mδ)²` for fixed m with `mt,mα` integral, so `δ=0` as J grows. But then `J/Z=−(−z)^e` is positive and ≤1, so it is `1/z`. This would give `z|Z`, i.e. `D≡−1 mod z` since `p≡1 mod z`. That is impossible: `D≡λ^{i−g}` with `0≤i≤M`, and `|i−g|<N/2`. This excludes those slots for large p.

## 6. The moving inverse slot

We include the counting argument adapted from [z122 WILD §6](../z122/WILD.md) because the exceptional coincidence there need not be checked separately **when all earlier direct tests have failed**. For any eligible nonconstant entry `x=(A p+B)/D` in the regular list or (5), `A>0, 1≤B≤z+1`, and `x≍p`. A payment at `pY_x` gives positive integers

    a≤a′,    a+a′=nx,     4saa′=px+1.

Then `f=(4sa²+1)/x` is a positive integer with `4san=p+f`; in particular `f≡3 mod 4` and `X_f=san` is one of the two remaining denominators. Substitution gives

    (A n f−D a)x = a(A f−B)+A n.                                         (6)

If the left coefficient vanishes, `f<B/A`, hence `f≤z`: the direct slot at f was already excluded in §§4–5. This is where checking the *whole* ball is useful.

Otherwise, `sn≪p/a` since `a′≥nx/2`, and `nf=(4sa²n+n)/x≪a`. Thus (6) gives `x≪a²`, so `sn≪√T`. For fixed s,n we have

    A s(nx−2a)² = Δ x²+B x−A,      Δ=A s n²−D.

Negative Δ is impossible for large x. For Δ zero there are only finitely many s,n and `O(√T)` choices of x. For positive Δ,

    (2Δ x+B)²−4Δ A s(nx−2a)²=B²+4AΔ

has `T^{o(1)}` possibilities for x. Indeed all quantities are polynomial in T; for a square coefficient factor the difference of squares. Otherwise in the full quadratic integer ring the principal ideal of the associated element divides the nonzero right side, giving at most its divisor count squared in possibilities. Each allows `O(log T)` generators in the indicated range, since both conjugate magnitudes lie between reciprocal polynomial and polynomial bounds and real quadratic unit growth is uniformly bounded away from 1. Summing over `O(√T log T)` pairs and the fixed finite list gives the claimed deletion. This proves §2.

## 7. Including the inverse arrows

**Variant.** Add every arrow `x→y` with `y|px+1`, still `1≤x,y<p`. This includes, e.g., every divisor below p of either dynamic inventory `X_x,Y_x` at eligible x. The static inventory is still only tested for payment. Assume Schinzel H for finite admissible lists of distinct nonproportional irreducible integer polynomials of degree ≤2, positive leading coefficients, and retain the prime-tuple assumption on the two forms for W and z. On a separate family of primes all conclusions of §2 hold for this **larger ball**, still with `z ≍ ℓ^{1/(1+ρ)}`. The two-cycle decoder of §1 is only for the original arrows; in the variant the cycles through the first negative layer exhibited in §5 still use those arrows. We prove the variant, including the inverse-slot exclusion, without any estimate for the number of simultaneous prime values in Schinzel H.

### 7.1 The larger regular list

Take z as before, allowing a smaller absolute c. Generate a formal tree from 1 to depth z. Write `x=(A p+B)/D` in lowest terms, `0≤A<D`, `B>0`, `h=(A+B)/D` integral; thus `(A,D)=1`. For the direct arrows take the constant resets and (3), omitting all outgoing **direct** arrows at the constant z as before. For inverse arrows, normalize `px+1` as `(h+1)` times one or two polynomials with value 1 at `p=1`. Request prime values for these polynomials. Here are all cases:

* At constant b the polynomial is `(b p+1)/(b+1)`; apart from divisors of `b+1` the only child is that prime itself, since twice it exceeds p.
* At a nonconstant x, if `A p²+B p+D` is irreducible, the single polynomial is `(px+1)/(h+1)`. It grows quadratically so only divisors of `h+1` are children.
* Otherwise choose positive integers `u+v=B, uv=A D` by the discriminant. The normalized factors are `(u p+D)/(u+D)` and `(v p+D)/(v+D)`, counted with multiplicity. Their product exceeds p eventually. Besides divisors of `h+1` the only children are one of the two factors times `d|h+1` with slope `<1` (slope 1 also exceeds the vertex bound because the constant term is positive).

Heights increase by at most one. Nonconstant entries always lose at least one unit against the upper bound `h≤j+1` at depth j: the first nonconstant step cannot attain that increase. Thus the first arrival at z still needs `z−1` steps and has only the constant path. These assertions concern all sufficiently large specializations; a nonconstant formula cannot then equal a small constant.

**Split step.** For the factor from u put `u=a f, D=b f, (a,b)=1`; then `v=b c, A=a c`. We have

    h+1=(a+b)(f+c)/(b f),       b | f+c,       f | a+b.

Indeed `(f,c)=1` by `(A,D)=1`. Write `s=(a+b)/f, t=(f+c)/b`. At a moving child with multiplier d the new coefficients are

    (A′,B′,D′)=(d a/L,d b/L,(a+b)/L),    L=(d,a+b).

Since `d|st`, `d/L|t`, giving `B′≤b t=f+c≤a f+b c=B`. Also `D′|f s`, so every prime of `D′` divides D or `h+1`. The other factor is symmetric. This is the reason repeated arbitrary choices of the quadratic branch cause no blowup in the constant numerator.

On direct moving steps B also cannot increase after reduction. Hence `B≤z+1` throughout. If `D>2(z+1)` then `h=1`, `A>D/2`, and `B²<4AD`: no inverse split is possible. By the denominator property every D has prime factors ≤`z+2<ℓ`, allowing even §3’s overcount from the constant `z+1`.

**Cost of the last split.** The count of distinct formulas is still `O(z^{1+ρ})`. In fact take all possible split parents, not just reachable ones, with `H≤h<2H` dyadic. Swap u,v if needed so that `a/b≤c/f` (this exchanges `(a,b)` with `(c,f)`). We have

    ac<bf,   h=a/b+c/f+ac/(bf),   a<b,   h/3≤c/f≤h,   af+bc≤z+1.

Indeed `ac/(bf)≤c/f` since `a<b`. In particular `f≤a+b<2b`, `b≤f+c≤4c`, so `b≪√z`, `H≤3c/f<3b/a≪√z`, `bfH≪z`. On dyadic scales `b≍L, f≍F`, count choices in order:

* `a≪L/H`, `f≍F`;
* `b≡−a mod f`: `O(L/F)` choices since `F≪L`;
* `c≡−f mod b`, `c≪FH`: `O(FH/L)` choices since `L≪FH`.

This costs `O(LF)=O(z/H)` per box. Each parent supplies `z^{o(1)}` split-child choices by the divisor bound. From each child of height ≤`2H+1` there are `O(z H^ρ)` possible suffixes of direct moving steps by §3 (delete the dyadic tail and bound the remaining product by `O(H)`). Thus all suffixes after a **last** split since the last constant cost at most `z^{2+o(1)} (√z)^{ρ−1}=o(z^{1+ρ})`. Without such a split there is just the original direct list, or one inverse step from a constant to height one followed by a dyadic tail (`O(z²)` possibilities). This covers arbitrary alternations without counting the histories of each split parent.

### 7.2 Avoiding unintended marker activations

Apply item 1 of §4 to the new regular list and require the normalized inverse factors above at every regular node of depth `<z` and at every eligible last-layer node. At ℓ, in addition to the constraints of type (4) and those for the small constants, exclude zeros of `A p²+B p+D` on the regular list and of `p²+z p+4`. This still costs `O(z^{1+ρ})` digits, permissible for small c. The normalizing denominators are units there: on a split, `D≤2(z+1)` and `u,v≤z+1`.

At the `R_i` the direct forms have no zero at `p=−z` as rational polynomials except at the omitted z: for a nonconstant entry `B=z(A+D)` would give `h>z`, impossible. The inverse polynomials require some care. At `p=−z` a zero would imply `z|D` and `B=A z+D/z`. In particular `B≤z+1` would force `A=1, D=z, B=z+1`, giving nonintegral `h=(z+2)/z`. For constants `1−zb` never vanishes. Thus all required regular polynomials are nonzero at `−z`, and likewise at `−(4z+3)` by size. Choose the `R_i` and U larger than all relevant nonzero regular numerators and denominators as in §4. Program them as before, with the following extra precaution for the moving inverse slots.

For a moving child in (5) let `S=R/r`, so `D=4S` and `x=(p+z)/(4S)`. Request also primality of

    (p²+z p+4S)/(4 S(W+S)) = Y_x/G,   G=(W+S)/4.

Here G is an integer since `S≡1 mod 4`. The discriminant `z²−16S` is negative for `S>1` and strictly between consecutive squares for `S=1` and large z. At ordinary primes the value at `p=1` is the unit `1/S`; at ℓ use `S≡1` and the extra excluded digit. At U evaluate at `−(4z+3)` and enlarge U if needed. No `R_i` divides `W+S`: if `R_i|S` then `W+S≡W mod R_i`; otherwise the residue of S is a product of earlier primes, too small. When `R_i∤S`, the numerator at `−z` is `4S`, a unit at `R_i`. When `R_i|S`, vary the prescription of §4 to `p≡−z+c_i R_i mod R_i²` with a nonzero digit `c_i`. After dividing the numerator by `R_i` its residue is `−z c_i+4S/R_i`, so at most one further digit per S is lost. We may choose every `R_i>2^M+2` in advance; none of the earlier tests needed a specific nonzero digit.

All other forms of §4 are retained. The congruence and primitive-polynomial argument there applies, using now twice the list length as small-prime cutoff and including primes dividing any leading coefficient numerator. An invertible affine change of variable preserves irreducibility over the rationals. Schinzel H gives simultaneous prime values for infinitely many p.

### 7.3 Exits still missed

The formal tree accounts for every actual path until it takes a direct arrow out of the constant z, by the prime factorizations above. Every regular reached vertex has positive sign: the direct argument is unchanged, and on inverse arrows the single normalized tail is positive in character since `px+1≡1 mod p`; each split tail has residue `D/(u+D)` or `D/(v+D)` modulo p, of positive sign by the bounds in §7.2 and leastness of ℓ. Thus not only direct and static but also inverse payments fail at all eligible regular vertices (with the direct exception z handled in §4). On the children (5) the constant and moving direct/static checks of §5 still apply. The only remaining inverse check has `Y_x=G Q` with Q the new prime. Modulo x we have `4G Q≡1`. Any opposite divisor pair reduces to `u+v≡0` or `4G u+v≡0 mod x`, with `u,v|G`, by cancelling a shared Q and clearing the unit denominator. This is impossible for large p since G is fixed and x grows. Hence all three slots still miss through depth z, proving the variant.

## 8. Scope and remaining gap

F1: The initial negative requires a nontrivial unit character, absent for odd squares. F2: The mixed two-cycle decoder is specifically the four-numerator sign theorem; (1) tests 4, not 8. No assertion for `8/131,8/241` or the even-C subline of ★. F3: The graph arguments use primality, for example to get a positive predecessor below every `m>1` in range. No inference at 105 or 4545. F4: No universal restricted-line conclusion; the ★ in §4 is deliberately planted. For contrast, the following paths actually pay at the indicated small primes (substitute in §1; in each case `u=1`):

|p|path|slot|other divisor v|
|---:|---|---|---:|
|241|1→11|direct|21|
|409|1→41→25→7|direct|13|
|2521|1→194→15|inverse|29|
|3361|1→41→3|direct|29|

The count over p is only to build method counterexamples. The positive input at **a prescribed p** is (2), not the engineered late ★. Although the first sign change may be followed through *all* its divisors, even the strongest possible miss at its parent can coexist with complete failure of all three slots on that layer. The planted primes already have an unrooted mixed two-cycle. What remains is to force one such reciprocal edge or any funded exit without assuming that it comes from the first rooted crossing. The obstruction does not rule out using the first crossing to reach later layers, nor any unrooted argument.
