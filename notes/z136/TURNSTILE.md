# TURNSTILE — where projected squaring must stop

## §0

Result: Outside explicit short-relation exceptions paid shifts have no nontrivial funded subgroup modulo sign, and X permits at most two active arrows of a partial permutation even before payment (attained at `p=54049`, §2). At selected soluble primes this excludes subgroup-assisted hits on **all** S labels, and on **all Jacobi-negative** X,Y labels for arbitrarily chosen squarefull reserves, including dyadic reserves, even allowing unrestricted factors in the payment. The latter sign restriction can be dropped conditionally.

Label: §§1–4 PROVED relative to elementary divisor estimates, [RANKS](../z135/RANKS.md) §2 and the standard quadratic ideal and unit facts in §4 (trial division and modular powers for §2's example). §5 PROVED additionally relative to PNT in fixed progressions, Mertens and the classical upper-bound sieve; its unsigned extension CONDITIONAL on fixed-list affine Hardy–Littlewood. No priority claim.

Scope: Obstructions to particular methods, not to ES. The large-label restrictions of §3 cover all of X and S above a log power but only a range on Y. §5 has no label-size cutoff on payments, but restricts the source of the subgroup on X,Y. On Jacobi-negative paid X labels a fixed-alphabet tag plus p still excludes nontrivial dictionaries except the single `H={±1,±y}` shape at composite R specified there. The counts vary p to test universality, **not** to prove existence at a prescribed prime. [CIRCULATE](../z135/CIRCULATE.md) supplies definitions and motivation only, not a required exit theorem; now [Opus-reviewed](../../data/z135/xreview/REVIEW_CIRCULATE_OPUS.md) `c0309cc4e` on `0e70aeb61`, fixes recorded at `42766c8a3`.

Review: Independent hostile cross-lab Opus, both ACCEPT-WITH-FIXES. [A](../../data/z136/xreview/REVIEW_TURNSTILE_OPUS.md) `bf9274d4d` on `e3518ffcf`: hand checks §§0–5, including the counting and local-law arguments (not a detailed rederivation of the upper sieve or admissibility); small replays of §1 chains and §2 orders at `p<700`, (2) at `p<400,R<200`, S signs at `R<20000` and dyadic seeds `M=3…11` (EVIDENCE; ranges in review §2). [B](../../data/z136/xreview/REVIEW_TURNSTILE_OPUSB.md) `114d7c7d5` on delta `e3518ffcf..349d3c078` only: all changed lines, §2 correction and `54049` replay including disjoint partial permutations and S exit, `3361` slice, §5 p-letter argument relative to (4) and abstract checks at 14 composite labels. No fresh audit of RANKS, CIRCULATE or LOGJAM inputs, numerical asymptotic tests, Lean or priority check. Post-review fixes not separately audited.

Triage: BARRIER-SCOPED.

STATUS delta: none.

**Exit first.** For a prime `p≡1 (8)` and positive `R≡3 (4)` take one budget

    X: N=(p+R)/4, Z=pN, R<p;   Y: N=(pR+1)/4, Z=N;   S: N=(R+1)/4, Z=pN, R<p.

A hit is `w≡−1 mod R`, `B(w)|Z`, with `B` the product of the reduced numerator and denominator of a positive rational. Indeed the remainder after a first unit fraction at `N, pN, pN` respectively is `R/Z`. For `w=u/v` use the other denominators `(u+v)Z/(uR),(u+v)Z/(vR)`. A position is such a rational block without the congruence. Disjoint positions require the product of their costs to divide Z. A slot is one prime occurrence.

In the notation of [CIRCULATE](../z135/CIRCULATE.md) §§1–3 let `P₀≤H≤G=(ℤ/R)×`, `−1∈H∖P₀`, with every class in `H∖(−P₀)` represented on the reserved slots. Draw `a→b` between remaining disjoint positions when `b/a²∈H`; activity means `b/a²∉P₀`. Only one old correction is needed: there is a reserved z of class `−a²/b` on an active arrow. In particular a cycle whose product is outside `P₀` pays: the product lies in H by multiplying around the cycle, so multiply it by its negative inverse from the reserve. For a prescribed prime it would suffice to force just one such cycle. We do not assume the supply of an initial arrow, much less closure.

## 1. Short relations and the first missing class

Use `Q=G/⟨−1⟩`, `m=4N` and the additive valuation vector `v(f)` of a positive rational f. Use the **actual** image `D⊂Q` of all `B(w)|Z`. Put

    E_j = {f : B(f)|m^j},
    L = span over ℚ of v(f) with f∈E₆, f≡±1 mod R.

Call an odd prime dividing N exactly once simple. Use the following tests, separately:

* S at a hit: `dim L=1` and N has a simple prime.
* X: `dim L≤1`, and every `t∈E₄` of class `−1` uses some simple prime.
* Y at a hit `t`: `dim L≤2`, and two simple primes have different valuations in t.

**Proposition.** On each paid face passing its test, D contains no nonidentity class together with all its successive squares. In fact for `q₀≠1` in Q,

    q₀^(2^i) ∈ D for 0≤i≤j     ⇒     2^j ≤ 24 max_l v_l(m).          (1)

There is no nontrivial dictionary `H/⟨−1⟩`. This prohibits arbitrary successive changes of basis as well as closed projected cycles on nonidentity classes. It does not prohibit the single class `−1` upstairs.

**Proof.** Each class in D has a lift in `E₂`. In X replace p by m, in Y do nothing. In S a hit necessarily uses p since the sum of the terms of a ratio of cost dividing N is at most `N+1<R`. Thus modulo global sign replace p by a ratio of cost dividing N, using that hit. This is a deduction **from** payment, allowing a doubled N, not a way to fund a new payment.

On S the vector `v(m)` spans L and is primitive by the simple prime. On X a hit yields `t∈E₂` of class `−1`. Its valuation at a simple prime has absolute value 1 or 2. Hence `v(t)` is primitive: a square cannot be `−1 mod R` by Jacobi. On Y, `v(m),v(t)` are independent since the two specified columns have determinant of absolute value 1 or 2. They span L and generate its integral lattice: otherwise an integral vector with half-integer coefficients would make one of `m,t,mt` a square in ℚ, impossible by a simple prime for m and Jacobi for the others. In particular on all three faces any rational unit with valuation vector in L reduces to 1 in Q.

Choose lifts `w_i∈E₂`. Then `w_i²/w_{i+1}∈E₆` reduces to 1 in Q. Thus `v(w_i)` doubles modulo L. Use the displayed basis vectors of L and append `v(w_i)` as last row. Take the indicated simple column(s) and one further column giving a nonzero determinant for i=0, possible because `q₀≠1`. The determinant doubles at each step from a nonzero integer. At a simple prime the basis entries have absolute value at most 2, the last row at most 2; at the extra column multiply the bounds by `max_l v_l(m)`. In dimension three the basis bounds are both 1 before this multiplication. This gives (1). Finally the dictionary represents H modulo sign since an excluded element has its negative included. ∎

## 2. X even before payment

At an X passing its test, take **any** dictionary and an arbitrary partial permutation of disjoint positions (distinct heads, distinct targets). Then at most two arrows are active. A genuine active cycle, meaning one with some nonidentity class in `G/H`, is impossible.

**Proof.** Use tildes for the substitution `p↦m`. Each active edge gives

    t = ã²/(b̃ z̃) ∈ E₄,       t≡−1 mod R.

Indeed before substitution no slot is used more than twice, including a possible loop. If there is activity, all such t are powers of the positive rational γ whose primitive valuation vector spans L. Its class in G has even order `2h` with `γ^h≡−1`, and each exponent is an odd multiple of h. Since t is not a square, the exponent is odd. At a simple prime l used by one t, all these exponents have absolute value ≤4, hence `h=1` or `3`.

For any sequence of successive squares staying in D, the valuation vectors of the substituted lifts double modulo L by §1. Choose one lift per class. Once the classes cycle with period d, the corresponding vectors modulo L are killed by `2^d−1`, hence zero in the rational quotient space. Doubling there is injective, so every earlier vector is zero modulo L as well, including for a starting class of 2-power order that reaches the identity. This applies to every class in the projected dictionary `H/⟨−1⟩`, a finite subgroup of Q, and we may choose any lift at the start. A nontrivial such dictionary therefore needs `h=3`, and then `H=⟨γ⟩` of order six. Since `−1∉P₀`, `P₀` has order 1 or 3. Either way the **positive** lift `γ² mod R` itself is required. Its substituted representative must be `γ^j`, `j≡2 mod 6`; at l the absolute valuation is at most 2, so `j=2` and both the p and l slots must be reserved. But t needs magnitude 3 at l, impossible using these slots only once in z. Thus activity requires `H={±1}`. Take `z=1` on all active arrows; the resulting t's still reduce to −1, hence are odd powers of the same γ.

All valuations at l of the active t's are nonzero and of the same parity. Only the positions holding p or l can contribute, once each before doubling the head. If odd, each target must hold exactly one of those two slots. If even, each head must hold one, unless a target holds both. In that last case every active arrow touches their common position. Each possibility gives at most two active arrows.

In a cycle on nonidentity classes the projected positions themselves give full orbits in D, so the substituted positions are powers of γ and `h=3`. Each such position needs p or l. Thus the cycle has length two (a squaring fixed point is trivial), with one slot in each position, both powers of exponent `±1` by the valuation at l. This makes their substituted values equal up to inversion. But no signed product of those two disjoint positions using p can become 1 as a rational under substitution: oriented with p upstairs it is at least `4N/N=4`. This proves the assertion. If the projection is trivial and an edge is active, its target was already a hit. ∎

**Sharpness and a change of face.** At `p=54049`, `R=9103`, `q=3947`, `N=4q`, there are two consecutive ordinary active arrows

    1/4 → p → q          with successor ≡ −(predecessor)².

Indeed `256q+1=111R`, `p≡16q`. All three numbers p,R,q are prime by trial division through 232. The order of 2 mod R is `4551=3·37·41` (power 4551 gives 1; dividing this exponent by 3,37,41 gives residues 4723,2158,8139 respectively), unchanged modulo sign. Thus `2^i q^j∈E₆` with `|i|≤24, |j|≤6` is ±1 only at `i=8j`. This gives the X test, yet X misses: a hit `2^i q^j p^k` would need `i=8j+4k` with `|i|≤2, |j|,|k|≤1`, possible only for the identity.

However the **first** arrow here already pays S at the same R. In general an ordinary arrow `1/u→p` on X with u even and `p≡1 mod 2u` implies `R|u²p+1` and `2u|R+1` since `u|N`. With `A=(R+1)/(2u), c=u/2` one has `pc/A≡pu²≡−1` and `cA=(R+1)/4`. In fact `B=((u²p+1)/R+1)/(2u)` is integral and `p c=4AB c−A−B` gives denominators `AB,pAc,pBc`. This uses the `d=1` Type II slice, not universally available (`3361`, [GEOM_LATTICE](../z84/GEOM_LATTICE.md) §§7,12). It does not force the opening arrow.

## 3. Which genuine levels pass the tests?

For every fixed `B>0`, there is C such that off `≪_B P/(log P)^B` primes `P<p≤2P`, `p≡1 (8)`, the tests of §1 hold **simultaneously** as follows:

    X: all (log P)^C ≤ R < p, even on a miss;
    S: all hits with (log P)^C ≤ R < p;
    Y: every hit with (log P)^C ≤ R ≤ P^(1/200).

In particular these are not assertions about small moving labels. The Y restriction comes from needing the large free variable in the count below, not from an ES cutoff.

**S is sparse independently of p.** There are `≪_ε U^(1−1/13+ε)` exceptional S labels `U≤R<2U`. Those lacking a simple prime are `≪√U`: write the odd squarefull part as `a²b³`, b squarefree, and sum over powers of 2. Otherwise `v(m)∈L`, and rank exceeding one gives an `f∈E₆` of class ±1 with valuation vector independent of `v(m)`. Group the occurrences of primes in N by their digit in `−6,…,6`, so

    N=∏ y_i,        f=2^e ∏ y_i^i,      |e|≤12.

Some `y_i≫U^(1/13)`. After fixing the other twelve, `f/m^i` is fixed and is not 1 as a rational. Its numerator plus or minus its denominator is divisible by R; there are `U^o(1)` choices, each determining N. The twelve remaining factors have product `≪U^(1−1/13)`, proving the claim by the divisor bound. Each exceptional S label needs p in at most `τ(N²)` classes for a hit. Summing `O((P/R)τ(N²))` over the indicated exceptional labels proves the S statement.

**X,Y rank count.** Use dyads `T≤R<2T`. We give the adaptation of [RANKS](../z135/RANKS.md) §§2–4 because the ranks needed here concern arbitrary short relations, not mixed roots. Rank failure provides two independent relations f,g in `E₆` on X; on Y take f,g independent together with m, since `m≡1`. Group prime occurrences in N now by the two digits as above, giving at most 169 variables. Work in dyadic boxes of product `≪P` on X, `≪PT` on Y; there are `log^{O(1)}(2P)` boxes. Two facts used below:

1. An independent set of one or two columns of bounded monomial exponents lets us save `∏ min(Y_i,T) T^(−ε)` over box volume in the corresponding variables of sizes `Y_i` at a specified R (implicit constants depending on ε). Indeed a nonzero minor fixes bounded powers up to signs, and odd-modulus power fibres on units have size `O(1)^{ω(R)}≪_ε T^ε`.
2. If a nonzero integer combination of the rows eliminates these columns, the corresponding rational monomial squared is 1 mod R but not rationally 1. Its eligible divisor count, averaged over the remaining box, costs at most log powers by RANKS §2. Here and below choose combinations with bounded coefficients using minors. The average is over the whole remaining box, counting only nonzero differences and excluding divisors sharing primes with the monomial factors. In particular R can be chosen **before** recovering the eliminated variables.

In X a variable in f has size `≥T^(1/2000)` for large T. Otherwise the reduced numerator plus denominator is `<T` since `169·6<2000`. Eliminate this variable between f and g, then recover it from f. This gives a saving at least `T^(1/2000−ε)` up to log powers. In Y a largest variable y has size `≫(PT)^(1/169)≫T`, using the prescribed range. Dividing f by an appropriate power of m eliminates y and leaves a nonidentity rational of class ±1, with variable exponents at most 12 in absolute value. A variable of size `≥T^(1/3000)` occurs there since `169·12<3000`. Its column and that of y are independent. Eliminate both via the three rows, then recover both, saving `T^(1+1/3000−ε)` up to log powers. This covers the extra T in the volume. In each count the variables and R determine p.

**Simple-prime condition.** Write `V=η(N)` for the product of the exact prime powers of N of exponent ≥2. On X if a negative t as in §1 uses no simple prime then `B(t)|(8V)^4`. On Y if a hit t has constant valuation j on the simple primes (use `j=0` when none), `t/m^j` still has class `−1` and cost dividing `(8V)²`. Thus in either case R is one of `≪_ε V^ε` divisors of sums of terms, and `V≫T^(1/4)`. Since `V|N`, each V,R costs `O(P/V+1)` inputs by a progression. Here `V≪P^1.01`, and there are `O(√W)` squarefull integers through W. Summation gives `≪P T^(−1/10)+P^.52` for small ε. Together with the rank count this proves the simultaneous statement by choosing C sufficiently large. ∎

## 4. A tail estimate on the unbounded inverse shift

**Lemma.** Outside `O(P^.999)` primes in the same dyad, every Y hit satisfies `η(N)≤P^1.97`. Here η is the squarefull part, not just the largest square divisor. This auxiliary estimate handles very large repeated reserves in §5 where counting a residue of p modulo the reserve alone would fail.

Write the paid ratio as `a/b` in lowest terms with `a<b`, and `N=abd, a+b=cR`. Set `x=acd`, `k=4x−p`. Then

    kR=4da²+1,          kb=pa+c,         p/4<x<p,         R≤p²+1.      (2)

Indeed `4da²<pR+1` gives `1≤k≤p`, so `x≤p/2`, and `R≤4da²+1≤4x²+1`. The integer x is the small p-free denominator. We can discard every input with any such `η(x)>P^.01` at cost `≪P^(.995+o(1))`: the number of such x is bounded by the sum of `2P/V` over squarefull `V>P^.01`, and for each x there are `P^o(1)` choices of `a,c,d` then k by (2), fixing p. This is the sparse-slot argument of [SCARCITY](../z128/SCARCITY.md) §1.

Suppose `η(N)>P^1.97`, and put `H₀=N/η(N)` and `d₀=d/(d,b)`. Every prime occurring just once in ad and not in b contributes to `H₀`. Since `(a,b)=1`, this gives `H₀≥a d₀/η(ad)≥a d₀/P^.01`. Consequently

    P^1.97 < η(N) ≤ P^.01 b d/d₀ ≪ P^2.01/(k c d₀),
    k c d₀ ≪ P^.04.                                                 (3)

We used `b≪Pa/k` and `acd≪P`. If `d>P^.1`, choose `a≪P^.9` and `k,c,d₀` satisfying (3). Since `d/d₀|ak−c` by (2), this leaves only `P^o(1)` choices for d. The difference is nonzero: `ak=c` forces `a=1` by coprimality of a,c, then `k=c|p` with `3≤k≤x<p`. The count is `≪P^(.94+o(1))`.

If `d≤P^.1`, the product of the primes occurring exactly once in b and not dividing d is at most `H₀ P^.01/a` (their occurrences in `H₀` are disjoint from the contribution of the simple primes of ad used above). Thus the product of **all** primes occurring exactly once in b is at most `d H₀ P^.01/a ≪ P^.14`, since `H₀=N/η(N)≪P^.03 a` by (2). Write `b=r s²` with r squarefree. The remaining primes of r have exponent ≥3 in b, so

    r ≪ P^.14 b^(1/3) ≪ P^(.14+2/3).

For fixed `c,k,d,r` the equation `kb=4cda²−ka+c` gives

    (8cd a−k)² − 16cd k r s² = k²−16dc² ≠ 0.

This costs `P^o(1)` possibilities. For square coefficient of `s²` factor the difference of squares. Otherwise in the real quadratic field of that square root the associated algebraic integer generates an ideal of absolute norm `|k²−16dc²|`, giving at most `τ(|k²−16dc²|)` ideals by prime ideal factorization. All coordinates and conjugates are polynomially bounded in P; within each principal ideal generators differ by units, costing `O(log P)` choices by the uniform gap above 1 for the absolute value of a real quadratic unit (use the integral trace and norm ±1). Thus the count in this case is `≪P^(.04+.1+.14+2/3+o(1))`, sufficient. This proves the lemma. ∎

## 5. All labels, with a restriction on where the subgroup comes from

Fix integers `M≥3`, `J≥1`. Take **any fixed set** ℱ of positive integers with `#(ℱ∩[1,U])≪U^θ`, `θ<1`. It may include all numbers with `η(F)≥F^.999` (there are `O(U^.5005)` of them, by summing `O(√(U/h))` over `h≤U^.001`), all powers `q^a`, `q≥2,a≥2`, and all numbers on any fixed finite prime alphabet. It can also include all F with `rad(F)≤F^(1−δ)` for fixed `δ>0`: such F have `η(F)≥F^δ`, giving `O(U^(1−δ/2))` by dyadic summation over squarefull divisors.

Write ★ for `p=4uvd−u−v` with positive integers u,v,d.

**Theorem.** A positive lower relative density of primes p have ★, `p≡1 mod lcm(840,2^M)`, and simultaneously:

1. Every S hit satisfies (1) at its label, with no cutoff on R. In particular no nontrivial projected cycle or nontrivial dictionary at **any** paid S label.
2. At every X or Y hit with `(p/R)=−1` (Jacobi), let `F|N` belong to ℱ. In Y only, require also `F≤p` **or** `η(F)≥F^.999`. There is **no** rational

       g≠1,      B(g)|(4F)^J,      g≡±1 mod R.                         (4)

   There is no restriction on the factors used in the hit itself.

**Conditional extension.** Assuming the ordinary affine Hardy–Littlewood asymptotic (HL) for each fixed admissible list as in [LOGJAM](../z135/LOGJAM.md) §1, there are infinitely many such primes with (4) excluded **at every X,Y hit**, subject to the same tag restrictions but without the Jacobi restriction. At `R≤K` in the proof there are no X,Y hits at all, not an absence of relations (4) on unpaid shifts. We do not assert positive relative density in this extension. Neither statement excludes other X,Y payments.

**Reading of (4).** Take e.g. `J=6`. A nontrivial subgroup of Q represented elementwise from the tag F would contradict (4). Even allowing `B(g)|(4F)²` per representative, squaring along a full orbit gives (4) unless all these squarings are exact rational identities, impossible by finiteness for a nonidentity starting class. On Y one can therefore include the entire remaining factor `N/F` as an extra signed block in forming the subgroup: replace it by `1/(4F)` before squaring. In X one can include this factor and p if their two exponents cancel in the replacement `N/F↦p/(4F)`. In particular no nontrivial CIRCULATE dictionary from these resources can be used there. The final hit may split **everything**, in contrast with a restriction to one opaque factor in the payment. Within these tag resources even one arrow `a²≡±b` needs exact rational equality after the indicated replacements.

**The X prime letter at negative labels.** One can also prescribe that all primes in any fixed finite alphabet are squares modulo p: enlarge W in the proof to contain the alphabet, then use reciprocity at the odd primes and `p≡1 (8)` at 2. Include all products on that alphabet in ℱ. Suppose F is supported there, `J≥4`, and the dictionary uses only slots of F and the p slot, **no slot of N/F**. At a paid X label with `(p/R)=−1`, the only possible nontrivial dictionary then has

    H={±1,±y},    P₀={1,−y},    y²=1, y≠±1, (y/R)=1.

Indeed every F slot is Jacobi-positive at R. For odd `l|F`, `l∤R` since otherwise `l|p` but `N<p`, and `(l/R)=(−R/l)=(p/l)=1`. If `2|F`, then `R≡−p≡7 (8)` and `(2/R)=1`. Thus every represented Jacobi-positive class uses only F, and (4) forbids representing such an element of order 2, 3 or 4, or a full nontrivial subgroup (the squaring argument above needs only `J≥3` for representatives of cost dividing F). Put `H⁺=ker(Jacobi|H)`; it projects isomorphically to `H/⟨−1⟩`. Its odd-order subgroup has no element in `−P₀` (raise to its odd order) so must be trivial. Likewise `H⁺∩P₀` is trivial. Thus `P₀` has size at most two and at most one element of `H⁺` can be missing. A 2-group of size greater than two has at least two elements of order 2 or 4. This leaves only the displayed case, impossible at prime-power R. No exclusion for a dictionary using both p and the opaque factor with unbalanced exponents follows here.

There are nonetheless arbitrarily many actual dyadic seeds. For each `3≤j≤2M−3`, `R=2^j−1`, X and Y contain `2^floor(j/2)` as a divisor of N (for large p), by `p≡1 mod 2^M`. Its signed powers cover `⟨2⟩` of order j. In the conditional construction they never pay even with all other factors. In the unconditional construction their labels can be taken Jacobi-positive at p; we do **not** infer their full X,Y failure.

### Proof: choosing the local conditions

Here the varying-prime argument only constructs obstructions. Fix a large cutoff K, in particular larger than the dyadic labels just mentioned. In the unconditional version take just the primality condition on p. For the conditional extension include **both** `p+R` and `pR+1` for every `R≡3 mod 4`, `3≤R≤K`, to be made prime after stripping some fixed contents. Let n be the number of forms including p. Take a fixed `W>2n+K+840`.

At all primes `l≤W` choose independent uniform l-adic unit squares for p, subject to the fixed base class `1 mod lcm(840,2^M)`. Freeze finitely many digits to fix these conditions and, in the conditional version, the exact valuations at these primes of all the displayed forms (discard the measure-zero exact roots). This is a countable union of cylinders; choose the first sufficient precision at each prime, at least one digit beyond all valuations and sufficient for the base and square conditions. Each cylinder gives a progression of p, with uniform higher digits. Strip all the frozen factors. The resulting forms in its progression parameter are integral affine with positive slopes and pairwise nonproportional, units at the frozen primes. At larger primes the slopes are units and at most n classes are forbidden. This proves admissibility.

For any **one** cylinder, condition on prime values of these forms for `P<p≤2P`. In the first version PNT in progressions applies, in the second use (HL), giving a count `≍P/(log P)^n` with constants depending on the cylinder. At each fixed auxiliary modulus the limiting law is uniform on the allowed classes: at primes above W avoid all the form roots, and at the frozen primes use uniform higher digits. Indeed the singular-series factors for a further fixed progression are equal for every surviving class; this is also immediate for the single prime by PNT. At coprime moduli the limiting laws are independent. In particular, **averaging these limiting laws over cylinders with their original weights**, any prescribed residue of p modulo d costs at most

    C_M · C^ω(d)/d                                                     (5)

for an absolute C. At odd frozen primes a unit square restriction costs at most `2l/(l−1)`, at 2 or the fixed base primes absorb the extra precision in `C_M`; at primes above W at least half the classes survive. This average is for choosing a cylinder, not a claim about their actual relative counts. Pinning p to 1 at every small prime rather than using squares would not give (5).

At `R≤K` all labels have `(p/R)=1` and S misses by size and Jacobi: every prime of `(R+1)/4` has positive Jacobi sign at R by reciprocity. In the conditional version each X,Y budget has only positive slots there. For an odd stripped prime l, `(l/R)=(−R/l)=(p/l)=1`, including the inverse shift; a surviving 2 requires `R≡7 mod 8`. The total sign of N is positive, so the single residual prime is positive as well. This takes care of every small label in both versions.

### Proof: summing the remaining tests

For S use the exceptional labels of §3 above K, testing at most `τ(N²)` classes per R. Their mean total limiting loss by (5) tends to zero as K increases. For X,Y, (4) at given F requires R to divide the sum or nonzero difference of the terms of g. There are `O_{J,ε}(F^ε)` choices of R, all `≪_J F^J`, by the divisor bound applied to the list of g's and then to the terms' sums and differences. At each such R the requirement `F|N` costs just one residue of p modulo F or is impossible. The mean total limiting loss for `R>K` tends to zero by (5) and the thinness of ℱ, since `F≫_J K^(1/J)`. These estimates are independent of W and n. Thus choose K large, then a cylinder on which the **sum** of these limiting losses is below `1/4`.

We can also demand a prime `l>W`, `l≡3 mod 4`, dividing `p+1`, at limiting loss below `1/4` on this cylinder. Use a sufficiently large fixed finite set: the class `p≡−1` is available at each such prime, has limiting probability at least `1/l`, and the reciprocals diverge. This gives ★ since `p=4·1·V·C−1−V` for `V=(p+1)/l, C=(l+1)/4`.

It remains to justify the infinite tail of the fixed tests. Use `d=R` in S, `d=F` in X,Y. For each d the list uses `O_ε(d^ε)` residues; the number of possible d through U is `O(U^β)` for some `β<1`. Work now on the **fixed** chosen cylinder.

* For `d≤√P` the relative count per residue is `≪_ε d^(−1+ε)`, allowing the constant to depend on this cylinder and all fixed forms. For detail, in the further progression the parameter interval has length `Y≍P/d` if compatible, with fixed-modulus factors absorbed. Sieve at primes not dividing d and outside a fixed finite set including all slope and resultant primes. There are n distinct forbidden classes at each such prime. The classical fixed-dimensional upper-bound sieve with level `Y^(1/2)` and sifting limit `Y^(1/(2s))` for sufficiently large fixed s costs `≪Y(log Y)^(−n) ∏_{l|d}(1+O_n(1/l))` by Mertens. Interval errors summed to the level cost `≪Y^(1/2) log^{O_n(1)}Y` by the divisor bound in mean. Eventual prime values exceed the sifting limit. Dividing by the cylinder count gives the estimate. Thus after any sufficiently large **fixed** secondary cutoff the tail here is uniformly small, using `β+2ε<1`. Below it the exact fixed-test laws apply.
* For `√P<d≤2P` use `O(P/d)` integers per residue, which saves a power of P in total by the same thinness. This exhausts S, X, and the `F≤p` alternative in Y.
* For Y with `2P<F≤P^1.98` and `η(F)≥F^.999`, even one integer per residue costs only `O_ε(P^(1.98·.5005+ε))`. For still larger F, `η(N)≥η(F)>P^1.97`, impossible at any hit outside the power-saving exception of §4.

All power savings absorb the fixed cylinder and log losses. A positive fraction of its prime tuples remains on each sufficiently large dyad, proving both versions. ∎

## 6. Gap and controls

A solution still needs one true exit, for example §0's cycle with product outside `P₀`. On X and S the pointwise test explains how an orbit can stop early even if every square has a formal modular representative. It does not show that some other shift must supply a longer orbit. On Y the large-label rank problem remains beyond §3, and a dictionary on arbitrary untagged factors is outside §5. A plain hit does not require any nonidentity subgroup; the trivial projected loop test can already contain the answer.

* F1: At a unit odd square kept as an unsplit letter, reciprocity gives only positive Jacobi slots as in §5; no activity giving a negative class. No assumption on distance from a square.
* F2: The budgets and costs use division by four; no transfer to numerator 8 at 131 or 241 or the even-C line.
* F3: The p-letter is a single slot. No Type II claim at composites such as 4545.
* F4: No universal ★, López or single-field prediction at 409, 2521 or 3361. The separately arranged ★ in §5 ensures solubility, not the exclusion or inclusion of an exit at a prescribed prime.
