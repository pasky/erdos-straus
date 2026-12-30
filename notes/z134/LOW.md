# LOW — pinning the bottom of an unpaid search

## §0

Result: At a prescribed prime a global floor J forces odd quadratic characters blocking **all** the factor lists in §1. Separately, at constructed soluble primes, arbitrarily many whole links to `J≥2` and simultaneous split activations coexist with an exact S-prefix floor J, no §3 atom below J of period through T and no support-restricted X/Y/(2) hit below J in §2(c). Extending that floor to unrestricted X/Y/(2) prefixes and realizing all of §1's separators is conditional on Dickson.

Label: PROVED §1 (elementary; nonemptiness via Dirichlet and quadratic reciprocity). PROVED §§2–6 relative to [z129 CHARGE](../z129/CHARGE.md) §3, Linnik, Dirichlet, PNT and Mertens in fixed progressions, quadratic reciprocity and the elementary divisor bound, apart from the §4 illustration (EVIDENCE); **only** the removal of the support conditions in §2(c) is CONDITIONAL on Dickson's prime tuples conjecture. Also used: CRT, Hensel, Cauchy–Schwarz and power mean, Rankin's trick, a Landreau-type divisor block bound (§5.1) and the elementary additive large sieve (§5.3), the latter two proved inline. The distortion proof adapts [z133 BYPASS](../z133/BYPASS.md) §§2–4 (details here, no growing alphabet or imported moment estimate). No effective onset, priority claim or external review.

Scope: Global exclusions in §1 at one input. The obstruction in §2 chooses p **last**, at soluble primes. The selected direct levels lie **above T**; their complementary S labels are inside the prefix. Whole links mean divisibility by the previous debt at the next independently planted minimum. At every constructed prime `H=1` by ★ (`p=4uBC−u−B` in positive integers, [FRONTIER §2.1](../../FRONTIER.md), §6 below). This does not exclude using the size of p, later labels or different assignments of the large prime factors. ES open.

Review: Independent hostile cross-lab Opus [ACCEPT-WITH-FIXES](../../data/z134/xreview/REVIEW_LOW_OPUS.md), `8e55867e5` on `1c2c6646e`. Hand checks of §1, §3, §4 (gap in Y at `e=2,v=0`, repaired below), §5's residual periods, §§5.2–5.3, §6 and scope; CHARGE §3 at its interface, (6) at careful-sketch level. Replayed §4 illustration, 59,920 atoms against 1,801,664 unit-square tests and 7,208 §1 identities; 1,887 successful span-to-lift checks. No reproof of CHARGE, line-level audit of (6), asymptotic numerical test, Linnik exponent or priority check; comparisons checked only for the FALL §1 period dictionary. Repairs and expanded proof of (6) not separately reviewed.

Triage: METHOD-CX (deducing a cheaper lift in a bounded continuation of supplied minima). Suggested FRONTIER §6, merge with BYPASS/FALL: At soluble primes, exact unpaid minima on arbitrarily long whole-link chains to J coexist with an S-prefix floor J and simultaneous split activations; the enlarged prefix floor is support-restricted unconditionally, unrestricted under Dickson.

STATUS delta: none.

|Screen|Check|
|---|---|
|F1 odd squares|The negative unit digits at the planted primes are impossible at coprime squares. No forbidden chart class contains a unit square (§3).|
|F2 numerator eight|The coefficient 4 is used in the shifts, the two parity cases in §1 and the unit-square test at 2. No extra factor of two is forced; no inference for 8/131 or 8/241.|
|F3 composites|Prime p is used for the units and exact credits; no conclusion at 4545.|
|F4 restricted controls|No restricted line is asserted at a given prime such as 409, 2521 or 3361. The separate ★ in §6 is imposed, not deduced.|

## 1. An exit at the given p; a necessary splitting condition if all exits fail

Let p be a prime `1 mod 8`. Use the global minimum H of [z133 LEASTDEBT](../z133/LEASTDEBT.md) §1, **not** its direct-only D. Thus for `q≡3 mod 4`, `q>0`, put `X=(p+q)/4`, `Y=(pq+1)/4`. Minimize h over positive integers in the rows

    X: X=Gab,   q | b+α a h²,    α=1 (II) or p (I),   p∤q;
    Y: Y=Gab,   q | b+a h².

One may also read a Type II lift from the static row

    S: (q+1)/4=Gab,     q | p b+a h².                                (1)

Indeed `v=(p b+a h²)/q` gives the X row at `k=4Ga v−p=(p+4Ga² h²)/q` with b replaced by v, for `q<p, h<p` (then `p∤Ga v`). Every X debt can be reduced if `(h,b)>1` by transferring that gcd from b to a and dividing h by it. This is the [CHARGE](../z129/CHARGE.md) debt after reduction. H exists by a prime `q≡3 mod 4` with `−p` square modulo q, using Dirichlet and reciprocity. Debt one pays by the identity below or LEASTDEBT §1. Thus on a hypothetical failure `H≥2`.

Here is another cut of the *same* identity. Take arbitrary coprime positive b,c with `p∤bc`, put `F=pc+b`, `B=bc`. If

    M | F,     M ≡ −α h² mod 4B,      α=1 or p,     1≤h<√p,             (2)

then `H≤h`. Namely `a=F/M`, `G=(M+α h²)/(4B)` give

    4Gabc=b+pc+α a h²,
    4/p = 1/(Gab) + 1/(pGac) + α h²/(p Gbc).

This is X at `k=4Gab−p`, since `kc=b+α a h²`. We have `p∤ab`, and `p|G` would force `p|M` in I, or `M≥4pbc−h²>pc+b` in II. The identity can give `k≥p`; that is why the unrestricted comparison matters. Conversely fixing b,c cuts any such primitive identity by (2). The key use of a global minimum is not just to test `h=1`.

**Simultaneous consequence.** Suppose `2≤J≤min(H,√p)`, J integral. At **every** `B≤J` as above:

* There is an odd quadratic character on the units modulo `4B`, equal to +1 on p **and every odd prime dividing F**.
* If `4|F`, there is also an odd quadratic character on the units modulo B, equal to +1 on p **and every prime dividing `F/4`**, including 2 if present.

The characters may depend on the pair and the test. For the first assertion take the unit group modulo squares. If the class of `−1` is generated by the indicated letters, a subset product M of the actual odd prime divisors, times `1` or p, gives this class. Thus `−M/α` is square. A unit root modulo `4B` can be reduced modulo `2B` up to sign, giving the same square with `0<h≤B`; equality with B is impossible for `B>1`. This contradicts (2). Separating by a binary linear functional proves the assertion. For the second, B is odd and `B≡3 mod 4`; use the same argument modulo B on `F/4`, multiply the selected divisor by 4 and double a least absolute root. Then `0<h≤B−1`. This uses **one occurrence** per selected prime and allows a different type and both new levels. It does not infer a class from the Jacobi symbol of the total product. Neither argument uses a distance from a square.

In particular failure of one of these character conditions gives an explicit drop, without assuming that any active label is close to `3J`. For larger B the exit still works with a short root but not merely a square class. The construction below shows that all these small-B character conditions can coexist (under Dickson), even with designated unpaid minima.

## 2. A prescribed bottom, including exact minima on both sides of each planted link

Fix `ε>0`, an integer `J≥2`, and set `σ=min(1/8,ε/8)`, `B₀=max(C_ε,⌈J^{1+σ}⌉)` with an integer `C_ε` sufficiently large depending only on ε. Put `Z=B₀^{1+2σ}≪_ε J^{1+ε}`. Take an arbitrary **finite** list of debts `J_i≥J`, containing J, and arbitrary requests `L_i≥1` with `(L_i,J_i)=1`. Choose fixed distinct primes `f_i>2Z`, `f_i≡3 mod 4`, and coefficients `g_i` divisible by `L_i`, as in §4, with `g₁` sufficiently large as in §5.2. These choices precede **any finite cutoff** `T≥max f_i`. There are arbitrarily large primes `p≡1 mod 840` with ★ and the following simultaneous properties:

**(a) Exact minima.** In II the lift

    k_i=(p+4g_i J_i²)/f_i,      G=g_i,    u=J_i

has credit `g_i`, debt `J_i`, and realizes the unrestricted minimum over **both types and all lifts and credits** at `0<k_i<p`. Here at a direct level k use the [CHARGE](../z129/CHARGE.md) notation: `x=(p+k)/4`, `G|x`, `k|p/α+4Gu²`, `d=(u,x/G)`, credit `Gd`, debt `u/d`, with no squarefreeness restriction. In §1 this is `a=d,b=x/(Gd),h=u/d`. At the other label `q=f_i` the minimum in S over *all* splittings is also exactly `J_i`. For example take any number of copies of `J+l,J+l−1,…,J`, for any l, with `L_i` the preceding debt within each copy (1 at a start). Every arrow is strict and credits the whole preceding debt. The credits need not be cumulative. All displayed minima are unpaid. There is no claim of uniqueness or absence of shortcuts inside the path (compare [z133 STAIR](../z133/STAIR.md) on that issue).

**(b) Every short period misses below J.** No atom of §3 of period `≤T` holds at `h<J`. This includes the seven periods of [z133 FALL](../z133/FALL.md) §1, the three extra elimination rows and both (2) tests with the periods specified there. In particular S has **no** debt below J through label T. Nonetheless all primes `q≡3 mod 4` in `(B₀,T]` can simultaneously have `−p` square modulo q, activating X and S (in S take `a=b=1`). More generally the quadratic signs at primes above `B₀` through T other than the pins can be specified arbitrarily, instead of this last request. The signs through `B₀` are positive. Signs here mean `(r/p)` for primes r, equal to `(p/r)` at odd r.

**(c) Actual factor tests.** There is a common cutoff `W≥T` fixed before p. Even at arbitrarily large periods, no `h<J` works

* in X or Y at `q≤T` if at least two of `G,a,b` are supported on primes `≤W`;
* in (2) at `bc≤T` if M or its complement is supported there.

Unconditionally the S floor through T is exactly J by (a),(b), and it remains J on adjoining these support-restricted tests. Under **Dickson** we can drop both support conditions: the entire remaining factor of each relevant integer is prime, occurring once. Only then do we assert the exact floor J on the combined unrestricted X,Y,S prefix through T with all (2) at `bc≤T`, and hence the coexistence of §1's character conditions by the same subset-product argument. The **direct** levels in (a) are outside this prefix, accounted for by their complementary S labels.

**(d) Cheap lifts despite the exclusions.** With all prime signs negative above `B₀` through T, we can additionally require a fraction `≥log(1+σ)/16` of the primes `q≡3 mod 4` in `(Z,2Z]` to have lifts on **all three** X,Y,S with `J≤h≤Z` (possibly different h). The X,Y lifts use at most one factor outside the support in (c), so this holds without Dickson. In each such Y an actual prime `B₀<r≤B₀^{1+σ}`, `r≡3 mod 4` of negative sign occurs exactly once and is used in the lift. The assertion is simultaneous in q at the same p. It does not place the first activation at `3J`.

Relative to BYPASS §1, it is important to install an exact unpaid minimizer **before** the continuation bound, not merely to make all cheap lifts absent. Relative to FALL §§5–9 or [z133 DASH](../z133/DASH.md), a large number of near-terminal whole links, or even a specified last debt, does not force the next drop in any bounded continuation of this kind. These comparisons concern the indicated information, not every extra bank prescription in those notes.

## 3. Congruence tests

Write P for a unit variable, with positive integers in all other slots. Always take `1≤h<J`. An atom specifies a single reduced residue of P at its period m; split all alternatives into such atoms. In X and Y keep `q≡3 mod 4`, `q>0`, `(q,2Uh)=1` and always impose

    X: P≡−q mod 4U,             Y: P q≡−1 mod 4U.

In addition require q to divide the displayed expression. A row **without P** in that expression has `m=4U`; a row **with P** has `m=4Uq`. In each row only the two factors of U and q need be indexed (in addition to h).

|row|U|X:II|X:I|Y|
|---|---|---|---|---|
|0|`ab`|`b+a h²`|`b+P a h²`|`b+a h²`|
|1|`Ga`|`P+4G a² h²`|`1+4G a² h²`|`1+4G a² h²`|
|2|`Gb`|`4G b²+P h²`|`4G b²+P² h²`|`4G b²+h²`|

These eliminate one of the three factors using `4Gab≡P` or 1 modulo q. Thus a true splitting produces every indicated test, provided p is a unit at the period. For S take `m=q=4Gab−1`, `P b+a h²≡0 mod q`, `(h,q)=1`. For (2) use `m=M` in II, `m=4bcM` in I. Require `P c+b≡0 mod M`, `M≡−α h² mod 4bc` with `α=1,P`, and `(b,c)=(M,bc)=(h,bc)=1`. Indeed the last two gcds follow from a true (2) since `p∤bc`. In I there are at most four residue classes: P is fixed modulo M and modulo bc. In II the second congruence is a parameter restriction, not a test of P.

**Safety at unit squares.** For `q≡3 mod 4` and `−q` square modulo `4U` each prime dividing U has Jacobi symbol +1 at q by reciprocity and the supplement at 2. This rules out the nine X,Y rows at square P: row 0 would require `(ab/q)=−1`, rows 1,2 require `(G/q)=−1`. In S all factors of Gab have symbol +1 at q, again impossible. In (2) with h odd we have `M≡3 mod 4`, `−M` square modulo `4bc` at square P (in II even without P), yet `−bc` square modulo M. If h is even then `4|M` and `−bc` is square modulo M, so `bc≡3 mod 4` and `(r/bc)=1` for every odd prime `r|M`. If `8|M` then also `(2/bc)=1`; otherwise `v₂(M)=2`. This contradicts `(M/bc)=−1` from the other congruence. Hence **no atom** contains a unit square at its period.

## 4. A pin cannot create a test of tiny residual period

For one request write `j=J_i`, `L=L_i`. Pick an arbitrarily large prime z with `(z,j)=1` and `2Lz≡1` at every odd prime dividing j, by CRT and Dirichlet. Set `g=Lz`, taking `z>L` and `g>j^100`. Take f prime in the progression

    f ≡ 4g(1+j g^30)−1 mod 4j g^32,
    R=4g j²,                P≡−R mod f.                              (3)

The progression is reduced by the choice of z (at odd primes dividing j the residue is 1). By Linnik one can require `g^30<f≤g^A` for one absolute A (increase z as needed). Thus `f≡−1 mod 4g`, `((f+1)/(4g),j)=1`. In particular `R∤f+1` and `(g/f)=1` by reciprocity, so the pinned digit is negative at f. Choose the z's successively large enough that for pin i, `log f_i≥2^i`, `g_i^{1/20}>∏_{s<i} f_s`, and `f_i>2Z`.

**Rigidity.** For any test in §3, even with `1≤h<j`, if `f|m` and its P prescription agrees with (3), then

    d=m/f > g^{1/10}.                                               (4)

Suppose otherwise. In particular f occurs only once, `R≤4g^{1.02}`, `h<g^{.01}`. We give all cases since losing even one small period can leave no allowable continuation.

* X rows with P in the expression: if `f|4U` then `q≤d` but `q≡R mod f`, impossible since `q,R<f` and `q≡3`, `R≡0 mod 4`. If `f|q`, the expression modulo f is one of

      b−R a h²,    4G a² h²−R,    4G b²−R h²,    4G b²+R² h².

  All are nonzero and of absolute value below f since `U≤d`.

* X,Y rows with no P in the expression: `f|U` in exactly one factor, and the positive expression takes the form `C f^e+D`, with `e=1,2` and `1≤C,D≤4d² j²` by the table. Write it as `q t`. In X we have `q=R+f u` with `u≥1` since `q≡3 mod 4`. Hence `R t=D+f v`, `v≥1` since `D<R`. For `e=1` this gives `qt>f²/R`, impossible. For `e=2`, both u,v are `O(CR)` by `qt=C f²+D` and the lower bounds on q,t. Multiplication gives `f|Rv+D u`, again impossible by size.

  In Y, `R q=1+f u`, `u≥1`; thus `t=RD+f v`, `v≥0` since `RD<f`. Also `u≡1 mod 4g` by (3). For `e=2` expand `(1+f u)(RD+f v)=R(C f²+D)`. If `v≥1` then `t≥f` and `q≥f/R`, giving `q≤(C f²+D)/f` and `t≤R(C f²+D)/f`, so `u,v=O(CR)`. Now `f|RD u+v` is impossible by size. If `v=0`, the identity instead gives `D u=C f`. Reducing modulo `4g` gives `4g|C+D`, impossible since `0<C+D≤8d² j²<4g`.

  For `e=1` we have `t≤2CR<f`, hence `v=0`, `D u=C`. Thus `1≤u≤C<4g` forces `u=1` and `R|f+1`, a contradiction.

* S: `4Gab=f d+1`, `f|a h²−R b`. If `a h²=R b`, then `z|a`. Otherwise `max(a,b)≥f/R`. If b is that large, `Ga≤Rd`, and `f|4G a² h²−R` forces equality to zero over the integers. Thus `z|Ga`. If a is that large, `Gb≤Rd`, and `f|4R G b²−h²` is impossible by size. Whenever `z|Gab`, (3) implies `d≡1 mod z`, so `d=1` since `z>√g`. But then `(Gab,j)=1`, and either equality above forces `j|h`, impossible. This case also proves the lower bound j at the single static label f, independently of other pins.

* (2) in I: for `f|4bc` we would have `M≡R h² mod f` with `M≤d<R h²<f`; for `f|M` we would have `b≡R c mod f` with `b≤d<R c<f` since `bc≤d`. Neither is possible.

* (2) in II: `M=f d=4Gbc−h²` for a positive integer G, `f|b−R c`. If `b=R c` then `z|b`. Otherwise `max(b,c)≥f/R`. When b is that large we have `Gc≤Rd`, and `f|4G R c²−h²` is impossible. When c is that large, `Gb≤Rd`, and `f|4G b²−R h²` forces `G b²=g j² h²`, hence `z|Gb`. Either surviving case gives `d≡h² mod z` and therefore `d=h²`. Put `E=(f+1)/(4g)`, so `Gbc=g h² E`, `(E,j)=1`. If `b=R c`, substitution gives `4G j² c²=h² E`. In the other equality case division gives `b/c=j²/E`; thus `j²|b` and `G b²=g j² h²` again gives `j|h` since `(g,j)=1`. Both are impossible.

This proves (4). The factor `g^30` is just slack. The point of the large prime z is to rule out exact wrap-free competitors, not just small nonzero wraps.

**The planted levels.** For any sufficiently large prime p with the pinned digit, write `E=(f+1)/(4g)` and

    k=(p+4g j²)/f,    x=(p+k)/4=g V,     f V=p E+j².

These are integers, `k≡3 mod 4`, `0<k<p`, and `(j,V)=1`. Thus `G=g,u=j` give the announced credit and debt, and S at f has `G=g,a=1,b=E`, cost j. Distinct f give distinct k for large p. For the unrestricted direct minimum reduce `g=g₀ s²`, `g₀` squarefree, and take `u₀=s j`; the gcd with `x/g₀` is s since `(g,j)=1`. The two left sides of [CHARGE §3 (2)](../z129/CHARGE.md) with `R_lock=g j²,W_lock=j` remain bounded since `x/k→(f+1)/4`, whereas k tends to infinity. Thus j is the unrestricted minimum there, although the original possibly nonsquarefree g is used to exhibit the full credit. Together with the S case of (4) this proves (a).

**Small illustration of the two minima only (EVIDENCE).** At `p=5409103561≡1 mod 840` take `(f,g,j)=(19,1,3),(83,3,2)`. These pins use `p≡−R mod f` but not the huge progression or profile selection. The two `(k,x)` are `(284689663,1423448306)` and `(65169923,1368568371)`. To replay, trial-divide p through its square root, then in X at k and S at f enumerate `a|x` or `a|(f+1)/4`, b dividing the remaining quotient, `1≤h≤j` and both X types. The only X hits in `(h,a,b,α)` are `(3,1,1423448306,1)` and `(2,1,456189457,1)` respectively; the only S hits in `(h,a,b)` are `(3,1,5)` and `(2,1,7)`. The second credit is 3. **Not** a test of (b),(c): X at 83 itself pays, using `a=1,b=1161,α=1`. Static and direct labels must not be identified.

## 5. Continuing the profile forever

Use all atoms in §3 with `h<J`, discarding incompatible ones. For period m let `Π=∏_{f_i|m} f_i`, `n=m/Π` the residual period. At a pin use the free coordinate `t∈ℤ_{f_i}` in `P=−R_i+f_i t`; elsewhere use the whole unit coordinate. Thus a test of residual period n fixes one cylinder at each prime power in n, of unconditioned mass at most the reciprocal of its totient, **including at higher powers of a pin**. If `Π>1` apply (4) at the last pin in Π. Then `n>g_i^{1/20}`, so

    m≤n^K                                                         (5)

for an absolute K, also when `Π=1`. For `n≤Z` there are `O(1+log Z)` possible products Π: every pin used has `2^i≤log f_i≤K log Z`. In particular no atom with a pin has residual period one. This is how we afford the prescribed digits, which could not be imposed by demanding a positive fraction of arbitrary choices at a prime.

### 5.1. Moment with residual harmonic weight

Here Z temporarily denotes a truncation, not §2's band scale. Let `N_n` count these atoms with multiplicity. For fixed positive integer r, fixed `δ>0`, `V≥B₀/2≥J` (enlarge `C_ε`),

    ∑_{P⁺(n)≤2V} (N_n τ(n))^r / n  ≪_{r,δ} J^r V^δ.                 (6)

**Truncation.** First sum through `Z≥2V` without the smoothness condition. We prove the bound `≪_{r,δ} J^r V^{δ/2} (log(2Z))^{O_r(1)}` with constants independent of the number, sizes and order of pins. For each n the counts add over `O(J log(2Z))` choices of h, Π and row by (5), with `τ(Π)≪log(2Z)`. By `(∑ x_i)^r≤l^{r−1}∑ x_i^r` for l nonnegative terms, it suffices to prove this bound without `J^r` for each fixed choice. Retain the restriction `m=nΠ≤n^K` even when discarding other tests. We repeatedly use `∑_{d≤Z} τ(d)^t/d≪_t (log(2Z))^{O_t(1)}` for fixed t, by the Euler product over primes through Z and Mertens.

**Block estimate.** Suppose a positive integer polynomial value `D(y)≪L^C` on the counted subset of a dyad `L≤y<2L`, and `D(y)≡0 mod s^e` has at most two roots for each power of an allowed prime s. Let `τ_*(D)` count divisors supported there. For `L≥2`, only boundedly many prime occurrences of D exceed L. Group the remaining allowed occurrences into consecutive maximal blocks of product `≤L`; adjacent blocks have joint product `>L`, so there are `O_C(1)` blocks. By submultiplicativity of τ and taking a block of largest divisor count (1 if none),

    τ_*(D)^t ≪_{C,t} ∑_{d|D, d≤L, allowed} τ(d)^{O_C(t)}.

Each d costs at most `2^{ω(d)}` classes by CRT, hence `O(2^{ω(d)} L/d)` integers in the dyad. Summing and dividing by L gives a bound `(log(2L))^{O_{C,t}(1)}` up to a constant for the harmonic sum of `τ_*(D(y))^t` on the subset. Bounded L is harmless. Only the degree-independent size exponent and the root bound matter.

**Rows with a divisor bound at m.** In X with P in the displayed expression, choosing q and the ordered factors of U at `4Uq=m` costs at most `τ(m)²`. Modulo `4U`, P is fixed, and modulo q the equation is either linear with unit coefficient or `P²≡−4Gb²/h²`. The latter has at most two roots per prime power by oddness and Hensel at unit roots. Thus at most `2^{ω(q)}` choices suffice. In (2) I there are at most `τ(m)²` choices of b,c,M and four residues each. These counts cost only log powers by `τ(m)≤τ(n)τ(Π)`.

**Linear polynomials.** In S there are at most `τ(m+1)²` choices of G,a,b; P is fixed modulo m. In (2) II, `M=m` and `4bc|m+h²` give at most `τ(m+h²)²` choices of b,c with P fixed modulo m. For `n≤V` both arguments are `O(V^{K+2})`, giving `V^{o(1)}` even after fixed powers, the factor `τ(n)^r` and the harmonic sum. For `n>V`, on any dyad of scale L both `nΠ+1` and `nΠ+h²` are `O(L^{K+2})` on the counted n. Neither has a root at primes of Π since `h<J<f_i` for every pin; elsewhere the slope is a unit. Apply the block estimate at power `4r` and Cauchy–Schwarz against `τ(n)^r`. Summing the dyads gives only log powers.

**Rows without P in the table expression.** Here `U=AB=nΠ/4`, where `(A,B)` denotes the ordered pair in the U column. Write `A=μ y,B=ν w`, `μν=Π`, `yw=n/4`. Every factorization is covered by allocating one occurrence of each pinned prime of Π to one factor containing it. There are at most `τ(Π)τ(n)` choices. For each, the number of q's is bounded by the divisor count `τ_*` of the displayed expression away from `2hΠ`, since `(q,2Uh)=1`; P is then fixed modulo m. For `n≤V` the expression is `O(V^{2K+2})` by (5), and the elementary divisor bound suffices as before. For `n>V`, the power-mean inequality and `τ(n)≤3τ(y)τ(w)` bound the contribution per allocation `μ,ν`, up to log powers in Z, by

    ∑_{V<4yw≤Z, m≤n^K} (τ(y)τ(w))^{2r} τ_*(D(y,w))^r /(yw).

On dyads of y,w take L the larger scale. Then `n≪L²` and `h≤V<n`, so `D≪L^{4K+4}` where counted. The allowed prime powers are odd and coprime to `hμν`. The possibilities are:

* X:II or Y row 0: `D=ν w+μ y h²`, unit slope in either variable.
* X:I or Y row 1: `D=1+4μν² y w² h²`.
* Y row 2: `D=h²+4μν² y w²`.

In the last two rows the constant is a unit. Varying y, if w is a nonunit there is no root, otherwise the slope is a unit. Varying w, if y is a nonunit there is no root, otherwise every root is a unit and simple, giving at most two by Hensel. Apply the block estimate at power `2r` in the larger variable at each fixed smaller variable, then sum the latter harmonically. Cauchy–Schwarz against `(τ(y)τ(w))^{2r}` in the pair measure costs only log powers by the ordinary divisor moments. There are `O(log²(2Z))` dyad pairs. This finishes the truncation.

**Smooth tail.** First take `log Z=(log(2V))³`. For `u<log n≤2u` with u doubling from `log Z`, Rankin's trick at `θ=1/log(2V)` gives

    ∑_{n>exp u, P⁺(n)≤2V} 1/n ≤ exp(−θu) ∏_{s≤2V prime} (1−s^{θ−1})^{−1}
        ≪ exp(−θu) (log(2V))^C

by Mertens since `s^θ≤exp(1)` and θ is small. By Cauchy–Schwarz this range costs at most the square root of that bound times the square root of the truncation at `2r,Z=exp(2u)`. The factor `exp(−θu/2)` absorbs every resulting power of u and the sum over ranges. Absorbing the initial log powers in `V^{δ/2}` proves (6).

### 5.2. Distortion

Here are details of the [BYPASS §4](../z133/BYPASS.md) device on the residual coordinates. Choose an integer `t>4(1+σ)/σ`. For ordered t-tuples of atoms having the same **largest residual prime** `q>B₀`, write `n_i=q^{e_i} u_i`, `d=[u₁,…,u_t]` (lcm). Require compatible prescriptions on d but not at q. Put weight

    ∏_{i=1}^t 8/φ(q^{e_i}) · ∏_{s^v∥d} 8/φ(s^v).

The total at `V<q≤2V` is at most

    ≪_t V^{−(t−1)}(log(2V))^{O_t(1)} ∑_{P⁺(n)≤2V} N_n^t τ(n)^{O_t(1)}/n.

Indeed use arithmetic-geometric mean on the multiplicities and fix the first residual period, hence q. Each other q-exponent sums at cost `O(1/q)`. At a prime `s<q` already present to exponent v the lcm sum is `≪_t (1+v)^{t−1}/φ(s^v)` by summing the other exponents through v then geometrically; at an absent prime it is `1+O_t(1/s)`. Use Mertens. By Cauchy–Schwarz, (6) at `2t` and harmonic divisor moments on smooth numbers by Euler products, the sum on the right is `≪_t J^t V^{1/4}`. Thus the dyadic total is less than one for sufficiently large `C_ε` since `B₀≥J^{1+σ}`.

Reveal independent Haar square units through `B₀`, conditioning on `1 mod 840`. Their mass on a local cylinder modulo `s^v` is at most `8/φ(s^v)` (including 7). Delete tuples contradicted so far and remove revealed local factors at primes of d in surviving terms. Expected weight does not increase. Pin-free tests ending here fail by square safety. A residual period smooth through `B₀` can still be arbitrarily large, so **for tests involving a pin we must control the first moment separately**.

Indeed choose `g₁` and all later g's still larger if needed. The expected number of true tests with a pin and residual period smooth through `B₀` is

    ≤ ∑_{P⁺(n)≤B₀, n>g₁^{1/20}} N_n 8^{ω(n)}/φ(n) = o(1)

as `g₁→∞` at fixed J, `B₀`, uniformly in the list. This follows by Cauchy–Schwarz with (6) at fixed `V=B₀`, the other factor being a convergent smooth Euler product tail with divisor weights. The pins are above `B₀`, so these residual conditions use only ordinary coordinates. Take the initial expected potential plus this count strictly below one, giving a starting history with no such hits and potential at most one. For pin-free tests ending here square safety suffices.

At each next prime q, let w sum `1/φ(q^e)` for atoms ending there with all earlier tests true. Their part of the current potential is exactly `(8w)^t`; hence the union of forbidden cylinders has mass `≤1/8`. For tuples ending later that involve q, the expected surviving weight after the reveal is at most one eighth of their current weight. Discard values increasing this part (mass `≤1/8`); tuples not involving q do not change. At least `3/4` of the coordinate remains, allowing any requested sign at unpinned primes. At pins this argument uses the Haar measure of the **remaining lifts**, not that of the prescribed digit. This continues forever. One can at each choice avoid the countable null set of exact local equalities `Pc+b=0` for positive b,c, also almost surely at the start. All sums use nonnegative measurable terms. The resulting profile avoids every test while keeping (3).

### 5.3. Simultaneous activation in the short band

Use the all-negative option of (b), and set `D₀=B₀^{1+σ}`, `Z=B₀^{1+2σ}` as in §2. Let Q be the primes `q≡3 mod 4` in `(Z,2Z]`. As each prime `r≡3 mod 4` in `(B₀,D₀]` is reached in §5.2, the acceptable choices **with negative sign** have measure at least `1/4` (no such r is a pin). Also exclude `r²|Pq+1` for any q in Q; this costs at most `|Q|/φ(r²)=o(1)` uniformly. Thus the set of available residues `−1/P mod r` has size at least `(r−1)/5`. Choose one covering the largest number of *still uncovered* q in that class, and an acceptable lift. All the §5.2 conditions persist. Later primes need no change of rule.

Let S be the **final** uncovered subset of Q; suppose `|S|≥|Q|/2`, else we are done. Even though S and all available sets depend on the choices, the following bound is uniform. Call r bad if every available class has fewer than `|S|/(2r)` elements of S. By additive orthogonality the sum

    ∑_{j=1}^{r−1} |∑_{q∈S} exp(2πi j q/r)|²

is r times the sum over all classes of the squared deviations from `|S|/r`, hence `≥|S|²/40` for bad r. Summing over `L<r≤2L` costs `O((Z+L²)|S|)` by the elementary additive large sieve: the frequencies are `≥1/(4L²)` apart on the circle, so bound the value of the squared modulus of the trigonometric sum at each by its average on a disjoint interval of that length plus the integral of the absolute derivative of the squared modulus there. Parseval and Cauchy–Schwarz bound the total derivative cost by `O(Z |S|)`. Thus the bad primes' reciprocal sum is `O((D₀+Z/B₀)/|S|)=o(1)` by dyadic summation and PNT in the fixed class.

At every other r, some available class contains at least `|S|/(2r)` elements **even of S**, so the greedy choice covered at least that many then. These newly covered sets are disjoint. Since the total reciprocal sum of the r's is `½ log(1+σ)+o(1)` by fixed-progression Mertens, the fraction covered is at least `⅛ log(1+σ)+o(1)`, hence at least `log(1+σ)/16` for sufficiently large `B₀`.

For every covered q, the chosen r satisfies `r∥pq+1` on matching the digits, and `(−r/q)=(q/r)=(−p/r)=1`. In Y at q take `a=1,b=r` and a least absolute root of `−r`. In X take `G=a=1,b=X,α=1` and a least absolute root of `−p/4`; in S use `a=b=1` and a least absolute root of `−p`. These exist since q has negative sign. Each cost is below Z, and each is at least J by (b),(c) as proved next. Even gcd reduction on X cannot bypass (c): it can move only factors of the cost, all below W. This proves (d) on returning to actual primes.

## 6. Returning to primes

Fix T now. Use all the affine forms `cP+b` for coprime positive `bc≤T` (in particular `P+q` and `qP+1` through T). Take W larger than `T,840` and the number of these forms plus one. At each prime `≤W` take enough digits of the profile to fix its signs, all residues through T, and the exact valuations of every form, finite by §5. Denote the fixed part supported through W of each form by D. Increase the precision at the **same primes** to preserve the profile modulo `4D q` for the two label forms and `4bcD` for the pair forms. These are finitely many requests. The resulting reduced class for p keeps all the pins and proves (b) for sufficiently large p.

If two X or Y factors are supported through W their product U divides the corresponding D, and the appropriate elimination row in §3 has period dividing `4Dq`, impossible. In (2) a supported M gives period dividing `4bcD`. If instead `a=F/M` is supported through W, II gives `k=4Gab−p`, `kc=b+a h²` and X row 0 of period `4ab`. In I we have `p(c+a h²)=b(4Gac−1)` with `p∤b`, hence `n=(4Gac−1)/p≡3 mod 4`, `nb=c+a h²`, giving Y row 0 of period `4ac`. Both periods divide `4bcD`. In these rows the required unit conditions hold by `p∤abc`, `4Gab=p+k` or `4Gac=pn+1`, and `(h,bc)=1`. Thus in each case a true test at p would also be true at the profile.

For an independent payment choose an integer `u>T`, then a prime `r>W+uT+T` with `r≡−1 mod 4u`. Impose `p≡−u mod r`. Dirichlet supplies infinitely many p; then `B=(p+u)/r`, `C=(r+1)/(4u)` give ★, `p=4uBC−u−B` ([FRONTIER §2.1](../../FRONTIER.md)). This is X:II with `G=C,a=u,b=B,c=1,h=1` at `k=u+B>T`, a p-unit for large p. Thus `H=1`: the hypothesis `H≥J≥2` of §1 never holds at these primes. This congruence affects none of the forms at primes through W and none vanishes modulo r.

Under Dickson require p and all the stripped forms `(cp+b)/D` prime in this progression. These affine forms have positive slopes and distinct roots by coprimality. They are units at primes through W and at r. Every other prime exceeds the number of forms, divides none of the slopes and cannot obstruct. Thus Dickson supplies arbitrarily large p; the one prime outside each D can occur in only one factor of any factorization. This proves the last assertion of (c).

**Gap.** Given a genuine global minimum `H>1`, take `2≤J≤min(H,√p)`. Then §1's separators must coexist with every other exclusion at that p. The examples can meet all the displayed tests below J to arbitrary *finite* cutoffs, even after specifying many exact arrivals at J and allowing new labels and both types. They do so by taking p large after the cutoffs. The factorization of a residual cofactor into several fresh primes at a given p, or a label forced by the size of p, is not simulated. I cannot force a violating pair or other cheaper lift from those data.
