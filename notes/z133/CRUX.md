# CRUX — private denominators and the two orientations of a Type II receiver

## §0

Result: At **every prime `p≡1 (4)`**, the number of repeated Type II p-slots is exactly the number of unordered ★ hits with an endpoint divisible by four, plus a recurrent correction `N(p)≪_ε p^(1/7+ε)`. On each Mordell progression the correction has a limiting distribution and finite mean in `(0,1/5)` (§4). A short direct argument recovers the private denominator property: every positive triple has a denominator used by no other positive triple, in Type II a p-multiple. The latter follows already from [WINDSEMI](../z116/WINDSEMI.md) §§12–13; see priority below.

Label: PROVED elementary at fixed p (including the standard divisor bound and polynomial resultant; Type I privacy already in [WINDMILL](../../WINDMILL.md) §2.7). Distribution relative to Brun–Titchmarsh and PNT in fixed progressions. The control progressions in §5 also use Dirichlet's theorem. No external priority claim.

Scope: Ordinary **positive** solutions, not signed triples, bounded-debt lifts, or moves retaining the least denominator. We count each unordered triple once. Each Type II solution has at least one private p-slot; some have exactly one. This does not compare the number of Type I and Type II solutions. It supplies **no** unconditional solution at the prescribed prime.

Review: none yet.

Triage: NULL for STATUS unless the count refinement is promoted. Matching and positive collision recursion anticipated.

STATUS delta: none.

**Prior comparison (corrected after the first pin).** [WINDSEMI](../z116/WINDSEMI.md) §13 proves at most two positive unordered Type II triples **per inverse label** `[n]={n,n⁻¹} mod p`, one per primitive c parity. A shared p-slot fixes the label by (2), so ordinary privacy follows: two neighbors sharing different p-slots would give three triples in one class. Its §12 (16) gives the same positive doubles by a different recursion; in our notation below its `C=A`, its two multipliers `D,E` are our `b,a` respectively (the smaller divisor `a S` there is `E c²`, the larger differs by `n E`; the two complementary divisors differ by `n D`). Our contribution here is the short joint proof, determinant test, symmetric recurrence with one coefficient λ and the §4 counts, not priority for the ordinary matching or collision list.

[SIGNED_REFACTOR](../../SIGNED_REFACTOR.md) §5 already bounds each Type II p-fibre by **two**, even signed, and gives a factorization-free decoder; its bound for the graph on **triples** allows three-vertex stars. We exclude those stars in the positive graph. Its signed character theorem separates the sign sectors there. [WINDMILL](../../WINDMILL.md) §2.7 already proves Type I privacy. [Invol_topological](../../BRAINSTORM/invol_topological.md) Prop K's elementary uniqueness is for a **pair** of fixed denominators. The option matching in [FLOW](../z120/FLOW.md) §18.1 fixes a split `hv` at a given `q=4hv−1`, not just q. We use its orientation idea in §2. [SMALL](../z131/SMALL.md) §§1,4, [LAST](../z132/LAST.md) §§8–10 and [HINGE](../z132/HINGE.md) §6 study competitors at *unpaid* triples with restrictions on debt, credit or shape, not these pairs of ordinary triples. The present recurrence is an integer descent in the spirit of SMALL §4. [LIFT](../z122/LIFT.md) §§1–4 and its comparison with Liu I §9 concern repeated small **p-free** denominators, not this matching. These comparisons are local to the cited statements.

|Screen|Where|
|---|---|
|F1 odd squares|The accepted label n has `(p/n)=−1` by §1. No such certificate at a unit square. No assertion against mixed or scaled solutions.|
|F2 numerator eight|The residue `k≡3 mod 4` conflicts with a sum in `(0,2)` in §2. Neither that argument nor the receiver test forces the extra divisibility needed for 8; §5 includes 241, not 131 outside the class.|
|F3 composites|Primality fixes the two multiplicity patterns and unit cancellations. No Type II existence claim at 4545.|
|F4 restricted|All Type II, not just ★, López, `II₁` or prime labels. Only the base of the repetition list needs ★. See §5.|

**Pointwise interface.** We release both old slots, the credit constraint and all predecessor conditions. The input is p alone; choose a putative static label `n=4C−1` after p. §1 handles *all* g and b jointly in the modulus-b test of [ROUTE](ROUTE.md) §1 / [MICRO](../z131/MICRO.md) §5, not the stronger `4b` test in [FREESLOT](FREESLOT.md) §1. The output at acceptance is an integral triple, with the direct level and all denominators specified. The useful new step is that the two least residues that could pay cannot both extend across an entire edge (§2); the remaining double hits have their own shrinking recursion (§3). This beats a local ambiguity, **not B2**: there is no guarantee of even a first acceptance. No sign-to-class inference, finite cover, averaging over p to prove a prescribed-p hit, or exemption for near squares.

## 1. Joining the orientations at one label

Take p prime `1 mod 4` throughout. Clearing shows one or two denominators are divisible by p (all three would give `4≤3`). In Type II write the triple

    x, pA, pB;     k=4x−p,     n=4A−1,     m=4B−1.

Then `p/4<x<p/2` by the equation, since `1/A+1/B≤2` and p is odd. Also `p∤n m`: for instance if `p|n` then `n/(pA)=1/x+1/(pB)` is p-integral on the left but not the right. Conversely the p-slot `pA` of a Type I solution must have `p|4A−1` by taking the sum of the two p-free fractions. Thus **the same p-multiple cannot occur in both types**. The two p-slots in II differ: `A=B` would give `2x=A k`, hence `k|2` as `(x,k)=1`, impossible.

From `x(A+B)=k A B`, `(x,k)=1`, write

    F=A B/x=(A+B)/k,      E=A²/F=A k−x=n x−pA.                    (1)

Here both E and F are positive integers. In particular

    E F=A²,          n k=p+4E,          n m=1+4p F.                (2)

Conversely at **any** `A≥1`, `n=4A−1`, `p∤n`, use any positive `E F=A²` with `n|p+4E`. The latter is equivalent to `n|1+4p F` since `16E F=(n+1)²`. Then

    k=(p+4E)/n,     x=(p+k)/4,      B=(A+p F)/n=x F/A

are positive integers by (2), and `(1)` gives the desired identity. It is Type II: `p∤x` since otherwise all denominators are multiples. This proves the equivalence without a preliminary size bound on the label.

Write `E=g z²` with g squarefree. Then `A=g z c` for some c by `E|A²`. Setting `b=4g z` gives exactly

    n|p+4g z²,      n≡−1 mod b,      x=g z(kc−z),
    pA=p g z c,    pB=p g c(kc−z).                               (3)

This explains the connection to the moving divisor. In the lift notation `G=g,u=z` the credit is `g z`, debt one, at the direct k. No requirement to pay a previous b. Also every prime dividing A has Jacobi symbol `+1` modulo n by reciprocity and the supplement at two; thus `(p/n)=(−4E/n)=−1`.

**Factor-free filter.** Put `u=[−p]_n`, `v=[−1/p]_n` (least positive representatives), `D=(uv−1)/n`. This is the determinant in [WILD](../z126/WILD.md) (1), allowing also `n>p`. All the possibilities at n are:

* `D=0`: one completion `E=F=A`.
* `D>0`: for `r=u` try `E=r/4`; for `r=v` try `F=r/4`. In each orientation the necessary and sufficient test is

      4|r,           4r | (D−1)².                                 (4)

Indeed `min(4E,4F)≤4A=n+1`. Equality occurs exactly at `E=F=A` and forces `u=v=1`; conversely those residues give that completion only (no multiple of 4 below n represents 1). In every other case the smaller number is `<n` and equals its indicated residue. Its test is `4|r`, `4r|(n+1)²`, equivalent to (4) because `(D,4r)=1` when `4|r`, and `D(n+1)=D−1+uv` with `2|(D−1)`. A successful pair of orientations gives **distinct** triples since the two smaller factors cannot be from the same split.

## 2. A private slot even at a double hit

**Theorem.** Each Type II triple has a private p-slot. In particular in the graph on unordered Type II triples joining two when they share a p-multiple, every component is a point or an edge.

Suppose both `pA,pB` in (1) are shared. Then `n,m<p`: for `n>p` the residue `u=n−p≡2 mod 4` cannot give a double; `n=p` was excluded. Consequently `A,B≤(p−1)/4<x`. In (1) the actual exponents at the two slots are

    E_A=A x/B=A²/F>A,     E_B=B x/A=B²/F>B.

So the *other* completions at these slots must have `0<E′_A<A` and `0<E′_B<B`. By (2), `E′_A≡E_A mod n` and `E′_B≡E_B mod m`. Therefore

    4 E′_A/n + 4 E′_B/m ≡ 4 E_A/n + 4 E_B/m
                       = k + (A/n+B/m)/F       (mod 4),             (5)

where the difference in the congruence is in `4ℤ`. The left side lies strictly between 0 and 2. But `k≡3 mod 4` and `0<(A/n+B/m)/F≤2/3`, impossible. ∎

In Type I at least one p-free denominator is `>p/2` since otherwise their reciprocals alone sum to more than `4/p`. Such a denominator s is private, even by the following positive-only version of WINDMILL §2.7. Type II is excluded by size. The third slot in I has form `pA` with `A=(pH+1)/4`, `H≥3` since `p|4A−1`. Thus the other p-free denominator t satisfies `t=1/(4/p−1/s−1/(pA))`. Writing `R=4/p−1/s>2/p`, all possibilities lie in an interval of length at most

    4/[p(3p+1) R(R−4/(p(3p+1)))] < p/(3p−1)<1.

This proves the stated privacy for **all** ordinary solutions in the prime class. In particular the solution-by-denominator incidence matrix contains an identity minor on all its rows. Privacy does not imply disjointness of triples.

**Simultaneous choices at distinct x.** A list of r distinct least denominators admitting Type II has representatives with pairwise disjoint denominator sets on at least `⌈r/2⌉` of them: choose arbitrarily, then trim each matched conflict. If each x in the list has at least two Type II completions, **all r** can be kept. Indeed select two options per x and draw the matched conflicts as edges between their x's (no loop since two shared denominators determine the triple). Each option is in at most one conflict by (5); the multigraph has degree ≤2. Orient each path and each cycle consistently, including double edges. Choose the option of the outgoing edge where present, and otherwise an option in no conflict. No edge is chosen at both ends. This last orientation is as in FLOW §18.1. More generally, using *all* options, a component with an unmatched option can orient a spanning tree toward its vertex, and one with a cycle can use that cycle and orient all paths to it. Only a tree with no unmatched option must lose one vertex (it has fewer edges than vertices); deleting one root suffices there. This is a matching statement on **available** solutions, not a way to exhibit the first x.

## 3. Exact classification of shared p-slots

At a double `pA`, let `e=E_small<A` and `f=F_small<A`, from the direct and inverse tests respectively. Then `e,f|A²`, `n|16ef−1`, `n|p+4e`. Conversely these conditions suffice, by §1. We now remove p from the first two conditions and enumerate **all** their possibilities by descent.

**Recursion.** Start at any ordered pair `a,b≥1` (b is local, not the modulus in §1), and put `λ=ab`. Starting at index 0 set

    A=4λ,    S=1,   σ=−1.

At each step use the updates in the indicated order:

    S ← S+4A+σ,      A ← A+4λ S,       σ ← −σ.                     (6)

Use **only even indices** for solutions. At any such index put

    n=4A−1,    e=a S,    f=b S.                                   (7)

The single remaining test is `n|p+4e`. If it holds, the two triples are precisely

    (x,   pA, p(B+b p)),      (x+a, pA, pB),
    x=(pA+e)/n,                 B=(A+p f)/n.                      (8)

Each shared slot at this p occurs once, with this ordering determined by increasing least denominator. Thus (6) is not just a list of upper bounds. In particular **all** such `A` are divisible by four.

**Proof.** Allow the extra sign `σ=+1` in the auxiliary system

    1≤e,f<A,      e,f|A²,     M=4A+σ,       M|16ef−1.

Write `D=(16ef−1)/M=4d−σ`, `d≥0`, since `D≡−σ mod 4`. Then

    Q=(A²−ef)/M=(A−d)/4 ∈ ℕ,           ef=D Q+d².                 (9)

Indeed `M|16A²−1`. Both e and f divide Q since they divide its numerator and are units modulo M. If `d=0` we have `σ=−1`, `D=1`, `A=4ef`; these are exactly the starts.

Otherwise e and f are both `>D` by (9) and `e,f|Q`. Both divide `d²` since `A≡d mod Q`. Descend to

    (d, d²/e, d²/f, −σ).

The new middle entries are positive and `<d` since `e,f>D≥3d`. The new modulus is D; modulo D, `16ef≡1` and `16d²≡1`, proving the product condition. This is a strict descent since `d=A−4Q`. Its inverse at a current state is

    e′=A²/e,   f′=A²/f,   M′=(16e′f′−1)/M,   A′=(M′+σ)/4.

Indeed M′ is a positive integer by the same modular calculation, and `Q′=(e′f′−A²)/M=A²Q/(ef)` is a positive integer. Expanding gives `A′=A+4Q′`. Also `e′,f′|Q′` since they divide `e′f′−A²` and are units at M. So `e′,f′|A′²`, `e′,f′<A′`, and (9) at the new sign has `d′=A`, as required. All steps are reversible.

The invariant `Q²/(ef)=λ` is immediate from the inverse, and holds at the start. We have `Q′=Q+λ M` by (9)'s first expression. Hence `S=Q/λ` follows (6), and `e′/Q′=f/Q`, `f′/Q′=e/Q`, giving (7) at the even steps. Finally the two E's differ by `A²/f−e=n Q/f=n a` and the F's by `A²/e−f=n b`. Substitution in (1)–(2) gives exactly (8). ∎

**Base case.** At index zero, `p=(16ab−1)k−4a`, hence

    p=4(4a) k b−4a−k.                                            (10)

This is exactly ★ with one endpoint divisible by four. Conversely an unordered ★ hit of this shape specifies the even endpoint `4a` uniquely by parity, and gives the shared slot `A=4ab` by (7). No cofactor condition on k besides the equality with positive variables. This is a bijection for **one ordering up to the endpoint swap**, not a factor two. In (8) the larger x-slot `x+a=4ab k` gives the ★ triple. The smaller x-slot is `a(4bk−1)` with `p+4a=(16ab−1)k`; the divisor `16ab−1≡−1 mod 4a` is on the López line. There is no inheritance from the base to subsequent steps for the same p.

## 4. Counting the higher steps

Write `N(p)` for the number of nonbase matched moves on Type II triples. For every ε>0,

    N(p) ≪_ε p^(1/7+ε).                                          (11)

Moreover, for `P≥Y≥2`, the total number, counted with multiplicity over primes `p≤P`, `p≡1 (4)`, of such moves at `n>Y` is

    ≪ P Y^(−2/3) log(2Y).                                        (12)

Thus the number of **distinct p-multiples** on the Type II list equals twice its unordered count minus the number of unordered (10) hits minus `N(p)`. The first correction is at most `R(p)/2` in [FRONTIER](../../FRONTIER.md) §2.1, so at most `O_ε(p^(6801/21497+ε))` relative to the §3 cited z79 bound on R. The new estimate is the *smaller*, nonbase correction, not an upper bound on the full number of ES solutions.

**Proof.** At index i, `S≥(16λ)^i` and `A≥4λ S`, by (6). In particular `n≥(16λ)^(i+1)−1`. For a double, `n<p` by §2. Thus `i≪log p`. For `i≥6` we have `λ≪p^(1/7)`; counting ordered factorizations harmonically gives `O(p^(1/7) log²(2p))` possibilities in total.

At `i=2,4`, `k=(p+4e)/n≤p/n+1`. Hence `(ab)³ k≪p` and at least one of a,b,k is `≪p^(1/7)`. Each fixed value of **any one** of these variables costs `p^o(1)`:

* Fix k. Then `x=(p+k)/4` is known and `S|x²` since `e=A k−x` divides `A²`. At fixed i≥2, S is strictly increasing with λ by (6), so `τ(x²)` choices for S suffice. Use the divisor bound for this and `τ(λ)`.
* Fix a. Regard `n=n_i(λ)` and `S=S_i(λ)` as integer polynomials given by (6), of fixed degrees i+1 and i, leading coefficients `16^(i+1)` and `16^i`. The number `n_i(λ)` divides the integer resultant of `n_i(T)` and `p+4a S_i(T)` by the polynomial Bézout identity. This resultant has size `p^{O(1)}` and is **nonzero**: modulo p the polynomials have no common root since `a<p`, and `n_i(T)` divides `16T S_i(T)²−1` as polynomials by (9) with `ef=λ S²` and `d=A−4λ S`. The leading coefficient of n is a unit. Thus there are only divisor-many possible n, and n is strictly increasing in λ.
* Fix b. Now `n_i(λ)|b p+4λ S_i(λ)`. Repeat with `b p+4T S_i(T)`; the very same identity also excludes `T=0` at roots of n modulo p. This proves (11).

For example at the first nonbase index `r=16ab+1`, `S=r²`, `n=r³−r−1`. Fixed a gives `(p+4a)r≡−4a mod n`, fixed b gives `(4bp+1)r≡−4bp mod n`, so one can instead use the respective nonzero multiples `(4a)³+p(p+4a)²` and `(4bp)³+(4bp+1)²` of n.

In a dyad `T<n≤2T`, indices `i≥2` cost `O(T^(1/3) log(2T))` possibilities including ordered splits: i=2 gives the displayed order by `λ≪T^(1/3)`, all subsequent even i together cost `O(T^(1/5) log²(2T))`. Each class `p≡−4e mod n` costs `O(P/T)` integers, absorbing rounding since `n<p≤P`. Sum over the dyads to obtain (12). Only the upper count here varies p; it supplies no hit.

**Limiting law.** Fix any one class `c∈{1,121,169,289,361,529} mod 840`. For primes up to P in this class with the uniform measure, `N(p)` converges in law and mean to the sum of the same indicators `p≡−4e mod n` of (7) over all nonbase rows in uniform CRT unit digits conditioned on c. Thus the mean is

    Σ  φ(gcd(n,840))/φ(n),

summing over the nonbase rows compatible with c. There is no independence assumption among the rows. Indeed each finite truncation has this transfer by PNT in fixed progressions, since `(4e,n)=1`. For fixed `Y≥2`, the limsup of the expected omitted count for `n>Y` is `≪_ε Y^(−2/3+ε)`. Up to `√P` use Brun–Titchmarsh on each row modulo `lcm(840,n)≤840√P`, costing `O(1/φ(n))` in relative mass per row; sum by the dyadic bound before (12) and `n/φ(n)≪_ε n^ε`. Beyond `√P` use (12), which costs `o(1)` in relative mass. The same convergent series controls the CRT tail. This proves convergence of means and, by Markov on the tails, convergence in distribution (even total variation).

There is positive occurrence and positive avoiding mass. For occurrence take `a=1,b=3,i=2`, `n=117599` coprime to 840. For the upper bound, n is odd, so `φ(gcd(n,840))≤48`. Also `n/φ(n)≤(5/4)n^(1/6)` by the Euler factors: `q/(q−1)≤q^(1/6)` for primes `q≥5`, and the factor at 3 costs `<5/4` extra. Using `n≥(1−1/4096)(16ab)^(i+1)` gives a total mean at most

    60 (1−1/4096)^(−5/6) · 16^(−5/2) ζ(5/2)² / (1−16^(−5/3)) < 1/5

by the integral bound `ζ(5/2)≤5/3`. Thus with limiting probability greater than 4/5, the only shared p-slots are exactly those in (10). This is a comparison over primes, **not** a guarantee for the given p.

## 5. Controls and gap

At `p=8521` (121 mod 840), `a=1,b=2,i=0` gives `n=31,A=8`; (8) gives

    (2199,68168,149901432),   (2200,68168,4686550).

These two distinct x's cannot both be kept with disjoint Type II denominator sets. Indeed the only `d|x²` with `d≤x`, `d≡−x mod 4x−p` are respectively 1 and 32 (check `2199=3·733`, `2200=2³·5²·11`). The test up to complementation is exact since the two p-cofactors B,A satisfy `(kA−x)(kB−x)=x²`. This attains the §2 worst case on a two-element list.

At `p=679249`, `a=b=1,i=2`, the states `(A,S,σ)` are `(4,1,−1),(68,16,+1),(1224,289,−1)`, and `4895|p+1156`. The least denominators are 169847 and 169848; the other p-slots have cofactors `(1224,719352)` and `(1224,40103)` respectively. The same nonbase match exists for arbitrarily large hard primes: keep p in that reduced class modulo `lcm(4895,840)` by Dirichlet. This illustrates both sharpness of the privacy statement and why a small nonbase label cannot just be ignored in a density claim.

At 241 the static orientation `n=7,u=4` gives `x=69` via (2) (no 8 implication). At 409 the same `n,u` give `x=117`. At 2521 use `n=87,v=44`, so `F=11`, `E=44`; at 3361 use `n=99,v=20`, so `F=5`, `E=125`. These are orientation checks, not predictions on missing lines. No positive input to (4) is asserted at the composite 4545.

The fixed-p exit still requires a genuine `D=0` or a hit in (4) at a moving n. In particular a prime with no Type II triple would automatically have an empty matching. The simplification controls reuse, not the first private denominator. I do not have a dichotomy forcing such a denominator from the failure at another choice of b,g.
