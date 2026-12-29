# BANK — all unit classes at a single short window

## §0

Result: At every sufficiently large prime `p≡1 (4)`, within `k≤p^(1/(4√e)+ε)` there is a window where the prime factors of `x=(p+k)/4` generate **the full unit group** modulo k; in fact every unit is represented by a divisor of x times a square on one short list of small primes dividing x, with subpower excess exponents.

Label: §§1–6 PROVED rel. effective Burgess and Mertens as in [LEAST](LEAST.md) §2 (here without its lower power cutoff), PNT, Montgomery–Vaughan Brun–Titchmarsh, primitive multiplicative large sieve, quadratic reciprocity and Gallagher (G0),(G1), including Landau–Page, with the provenance and qualifications in [H4_NOT_POLYLOG](../../H4_NOT_POLYLOG.md) §5 Lemma 7b. We re-prove the collision count of LEAST §7 and diameter argument of [CAP_TO_ZERO §6](../z84/CAP_TO_ZERO.md); no dependence on LEAST §§5–8. No GRH, no effective onset claimed. §7 Assessment; §8 a separate PROVED corollary on many compact starts rel. LEAST §§1–3, PNT and REMDESC §19.2, not requiring Gallagher.

Scope: Prescribed p, varying the offset; sufficiently large p only, no finite fallback. For `p≡5 (8)` this is just the classical integral `k=3` case. The primes in the list are actual factors; their **extra copies** are not funded. One linked square-denominator packet uses only polylog-sized primes in its root. The bound `log(1+cap) ≪ √(log p log log p)` is worse than LEAST §5; there is no cap record. No integral ES, no assertion about the first successful window, no priority claim.

Result (§8): Separately, for sufficiently large `p≡1 (8)` one such level has `≥exp(c_ε log p/log log p)` squarefree G in compact Type II states, without forcing a mark.

Review: Cross-lab Opus 5.5, all ACCEPT-WITH-FIXES. At `99ac3e9ce`, [A](../../data/z127/xreview/REVIEW_BANK_OPUS.md) `0ea4d8efc`, [B](../../data/z127/xreview/REVIEW_BANK_OPUSB.md) `1c2da99b7`, [C](../../data/z127/xreview/REVIEW_BANK_OPUSC.md) `0aeee671a`, [D](../../data/z127/xreview/REVIEW_BANK_OPUSD.md) `8166f392c` checked §§1–6 by hand. All flagged the same §5 omission: ℓ must stay out of **both** lists or the parity condition can consume its sign column. Fixed explicitly. Toy checks include A's 177 joint tests and 41 packets, B's sign/coverage checks, C's 400 packets and odd-square tests, D's 956 coprime-order checks and 187 packets. At `270c969b7`, [E](../../data/z127/xreview/REVIEW_BANK_OPUSE.md) `7a42fdf25` and [F](../../data/z127/xreview/REVIEW_BANK_OPUSF.md) `8e2fab1cd` checked the 2521 paragraph and §8 line by line, and §7 for scope, not external priority. E checked toy starts at 2,099 primes and F checked 6,512 states. The checks do not test the asymptotics, independently prove (G) or establish numerical onsets. Fixes applied, including use of the smaller §8 cutoff in **both** branches; later edits not independently re-audited.

Triage: RECORD qualifier only on LEAST's K_sub row, no new exponent. A preferred WAVES alone; following B–D's limited option because the strengthened subgroup conclusion qualifies that same bound. §8 NULL for promotion, 2521 METHOD-CX already recorded. Neither adds a STATUS row. Not a published record claim.

STATUS delta: after the effective LEAST result: “At some such window even full unit generation for sufficiently large p (`notes/z127/BANK.md` §§1–6, additionally rel. PNT, (G) and primitive large sieve; no effectivity claimed), not with actual divisor budgets.”

|Screen|Where|
|---|---|
|F1 odd squares|At an odd square, for a coprime window, every prime of x is Jacobi-positive at k by reciprocity, including 2 if present (`k≡7 mod 8`). Full generation is impossible.|
|F2 numerator eight|`4x=p+k` makes 4 a square in every odd sign coordinate, unlike 8. No extra even ET multiplier and no claim at 241 or 131.|
|F3 composites|Prime p is used for the nonprincipal character, unit conditions, and reciprocity. No assertion for the 4545 formal control.|
|F4 restricted|Not a prediction of any integral line or either Type; the output is capped, not integral.|

No average over p. Unlike the profinite trap, we allow the needed alphabet and the number of copies to grow. Unlike a geometric turn test, this really reaches the target residue `−1` at the designated k; it is the excess valuation, not a local-global inference, that is still outstanding.

## 1. Statement

Fix `0<ε<.01`, `θ=1/(4√e)` with Euler's e. Put

    L=log p,   D=√(L log L),   n=⌈L/D⌉,   Y=L^100.

**Theorem.** For all sufficiently large primes `p≡1 (4)` one can choose a product k of two or three distinct odd primes (or `k=3` at `p≡5 (8)`), `k≡3 mod 4`, `k≤p^(θ+ε)`, and `V` consisting of ≤4n distinct primes in `[Y,2Y]` dividing `x=(p+k)/4`, with the following simultaneous property. Every unit class mod k has a positive representative

    w = W ∏_{v∈V} v^(2j_v),      W | x,       0≤j_v≤exp(O(D)),         (1)

where W is squarefree and at each v in V the valuation of W agrees in parity with the valuation of x. The constants in `O(D)` can be absolute. No p factor is adjoined to the subgroup. In particular at the class −1 set

    y=px(1+w)/k,      z=y/w.

These are a positive integer y and positive rational z giving `4/p=1/x+1/y+1/z`. At every prime of w the valuation of y is exactly that of x. Thus `den(z)=r²`, `(r,2p)=1`, `rad r | y`, `log rad r ≤ (400+o(1))D`, `max_l v_l(r)≤exp(O(D))`. In comparison, [SYNTHETIC P](../z120/SYNTHETIC.md) controls the **number** of root primes and gives much smaller cap but may use a large prescribed nonresidue in the root. Here they are all ≤`2(log p)^100`, in a Burgess window. Here `ω(r)≤4n=O(√(log p/log log p))`, not a constant bound; §4 even gives `log rad r≤(200+o(1))D`. In LEAST §8 the final power may overdraw primes from W outside the small alphabet. Neither our support condition nor full generation alone implies cap zero.

**Idea.** Make the projections of a planted list onto the individual prime factors of k surjective outside thin exceptional sets. This does not imply joint surjectivity. Arrange that the local **square** groups have pairwise coprime orders. The remaining one-bit costs come from actual factors of x. To avoid a possible exceptional real character, in one branch we choose even the number of prime factors of k only after seeing its sign.

## 2. A small list generating almost every prime component

We will need two alternative disjoint lists, each itself the union of two disjoint banks of 2n primes apiece. Exclude any one specified prime from their union in advance. For each bank, outside `O(P/L^25)` primes t on every dyad `(P,2P]`, `exp(D)≤P≤p`, the following hold:

1. the bank generates `𝔽_t^×`;
2. products of its squares with individual nonnegative exponents ≤`exp(O(D))` cover all squares there.

Use a fixed dyadic grid starting at `exp(D)`; we allow arbitrary subintervals by using their containing dyads with comparable scale. Statements of small exceptional size below refer to the ambient scale, not a relative estimate in short intervals.

Choose the first n primes of each bank arbitrarily in `[Y,2Y]`, all distinct and avoiding the excluded prime. Put `R=⌈P^(1/n)⌉≤2 exp(D)` and `N=R^n`. As in LEAST §7 consider the N integer products of the squares with exponent vectors in `[0,R)^n`. They are distinct in the integers. Each pairwise difference has log absolute value `O(R D)`, hence has `O(R)` prime factors in the dyad. Including diagonal pairs, the sum of the ordered collision counts over t is `O(PN+RN²)=O(RN²)`. Cauchy therefore gives at least `P/(R L^30)` images for all but `O(P/L^30)` primes. The index of the group generated by these first n primes is then at most `2R L^30≤exp(2D)` for large p.

We kill this residual index with the last n primes. First, for all but `O(P^.8)` primes t **every** nonprincipal character mod t has relative mean ≤`Y^(−1/10)` over the pool of primes `[Y,2Y]` with the first lists and excluded prime removed. Indeed put `j=⌊2 log P/log(2Y)⌋`. On the ordered j-fold products the squared coefficient sum is at most `j! M^j` for pool size M by unique factorization. The primitive multiplicative large sieve (length at most `P²`, conductors ≤`2P`) bounds the number of bad characters by

    O(P² (j Y^(.2)/M)^j) ≤ P^.8

for large p: `j≤O(L)`, `M≫Y/log Y`, so the parenthesis is `≤Y^(−.77)` and `j log Y=(2−o(1))log P` uniformly. All nontrivial characters here are primitive.

For the four second halves draw 4n primes independently with replacement from this one shared pool (all four first halves and the excluded prime removed), splitting them into consecutive groups of n. We require global distinctness at the end. For any t meeting both bounds, failure of generation implies containment in the subgroup of index l for some prime l dividing the previous index. Each draw lands there with probability ≤`1/l+Y^(−1/10)` by orthogonality using all powers of a character of order l. There are `O(D)` such primes l. Thus the failure probability is `O(D(.51)^n)`. By Markov and a union over all `O(L)` dyads and four banks we can simultaneously keep exceptions within the asserted bounds. Repeats between new draws have probability `O(n²/M)=o(1)`. This proves 1. For 2, the symmetric exponent cube of radius R on all bank squares has size ≥`P/(R L^30)` and generates the squares. On a shortest path using that cube as step set, balls of radius one every three vertices are disjoint. Thus the diameter is `≤6R L^30`. Multiply by R for a covering exponent radius, round up, and translate all exponents by this radius. This proves 2. No distribution of individual discrete logarithms is assumed.

## 3. Selecting primes without losing the list

Write `T=log L`, `U=4∏_{3≤s≤T} s` over primes, so `U≤L²` eventually. We use dyads of primes of size `X=exp(C D)` and moduli `m≤exp(C₀ D)` with C₀ fixed and C sufficiently large in terms of C₀. In every unit class a mod m there are

    ≫ X/(φ(m) log X)                                                  (2)

primes in `(X,2X]`, **except** that if the possible exceptional real primitive character ψ in (G) has conductor dividing m we use only classes `ψ(a)=−1`. Indeed take the same conductor bound `exp(C₀ D)` in (G) at both endpoints. Use [H4 §5, Lemma 7b](../../H4_NOT_POLYLOG.md), `C≥6cC₀` and `C/C₀` sufficiently large. At `z=X,2X`, (G0) gives error `≤C_G z (exp(−C/(κ_G C₀))+o(1))`. In (G1) the bound is `C_G z (1−β)log z (exp(−C/C₀)+o(1))` with `(1−β)log z≤(C+o(1))/(κ_G C₀)`. Thus the total primitive error is `<X/8` at each endpoint in either case. At a single modulus distinct induced characters have distinct primitive parts, with at most `O(φ(m) log m)` total correction for removed primes; the exceptional main term has favorable sign. Orthogonality gives (2). We use exactly the parameter and provenance qualifications of [H4_NOT_POLYLOG](../../H4_NOT_POLYLOG.md) §5 and its references. By fixed-AP PNT (or nonvanishing at 1 for the finitely many nonprincipal real characters of bounded conductor) an exceptional conductor, if present, tends to infinity.

Call a residue class deficient at X if it contains more than a sufficiently small fixed multiple of `X/(φ(m)log X)` primes exceptional in §2 for either bank of our chosen list. The total number of deficient classes is `O(φ(m)L^(−24))`. Thus on a nondeficient class satisfying (2) we can discard all exceptions and retain a constant fraction of the lower bound. We use a union bound, **not** an assumption that almost all primes remain good inside an arbitrary progression.

The following two elementary estimates handle common factors of group orders. Put

    B(t) = Σ_{s>T, s|t−1} 1/(s−1)                                (s prime).

* On an unrestricted prime dyad of size P as in §2 the sum of B(t) is `≪ (P/log P)/(T log T)`. For `s≤√P` apply Brun–Titchmarsh at s and sum `1/(s−1)²`; for larger s use the size of `t−1`.
* On a class mod m in (2), after omitting `s|m` from B the same estimate holds with scale `X/(φ(m)log X)`. Apply Brun–Titchmarsh at ms for `s≤√X`, taking C large so `m<X^.1`. For any specified earlier prime q with small B(q), excluding all `t≡1 mod s` for `s>T`, `s|q−1`, `s∤m` costs at most

      O(B(q) X/(φ(m) log X)) + O((1+log q/log X)(√X+1)).

  For the second error count trivially at `s>√X`; it is negligible for `q≤p`. Thus we can choose up to three distinct primes successively on nondeficient favorable classes, avoiding all common s outside m, provided each earlier B is below a sufficiently small absolute constant. If all large factors of m are avoided as divisors of `t−1` for the first primes, the second estimate also lets us enforce this B condition on them.

## 4. Large least nonresidue

Let ℓ be the least quadratic nonresidue of p. Use §2 excluding ℓ in **both branches**, and choose A sufficiently large for (2) at `X=exp(A D)`, `C₀=600`, with `exp(600D)<X^.1`. Throughout we can take p so large that `T≥13`. A 4n-letter list Λ has product F at most `exp((400+o(1))D)`. Suppose `ℓ>X³`. By the proof of LEAST §2 the primes q with

    ℓ≤q≤p^(θ+ε/2),      (q/p)=−1

have reciprocal mass `≫_ε 1`. Here **no fixed lower power of p is required**: count negative integers through `p^(1/4+ξ)` by Burgess, with `(1/4+ξ)/(θ+ε/2)<√e`; those having a prime factor above the upper limit cost at most `(log((1/4+ξ)/(θ+ε/2))+o(1))` times the length by Mertens. Every remaining negative has some such q factor.

Choose Λ from the two alternatives so that the exceptional conductor does not divide `m=U F` unless it already divides U (coprimality of the lists). In the latter case its odd prime support has a member `s≥5` for large p. For h choose a unit class mod U avoiding 1 at every odd prime of U, of prescribed sign mod 4, with `ψ(h)=−1` when necessary. This works since at such an s either Legendre sign has a representative other than 1. For each q prescribe

    h≡−q mod 4,      h≡−p/q mod F;      k=qh.

The class mod U may be fixed in advance for either q mod 4. Discard q with bad banks, q equal to 1 mod any prime of F, q with B(q) above the small constant of §3, and those yielding a deficient h-class. Their total reciprocal mass is `o(1)`:

* §2 costs `O(L/L^25)`, and Brun–Titchmarsh at each prime of F costs `O((n/Y) log L)`.
* The first B estimate costs `O(log L/(T log T))=o(1)` by summing the dyads.
* At most `O(φ(m)L^(−24))` classes mod F for q can give deficiency, by inversion. Use Brun–Titchmarsh mod F (here `q≥X³`); this costs `O(U L^(−24) log L)`.

We may now select q, then a good h by §3 avoiding all common odd prime factors of `q−1,h−1`. They are distinct and `h<ℓ`. Thus `k≡3 mod 4`, `k≤p^(θ+ε)` eventually, and the product F of Λ divides x. Also `(x/q)=−1`, `(x/h)=+1` by reciprocity and `4x≡p` at both primes. Choose b in the second bank nonsquare at q; it exists by generation. Then `(b/k)=(−k/b)=(p/b)=+1` since `b<ℓ`, so b is nonsquare at h as well. The classes of x and b span the two sign bits. Use **only the first bank** as the list V in the theorem, keeping b as a sign letter outside it. Thus the size and support bounds still hold.

## 5. Small least nonresidue

Now suppose `ℓ≤X³`. At `p≡5 (8)` simply take `k=3`, `x=(p+3)/4` even and `w=1,2` for the two residues (empty list).

For `p≡1 (8)` use **both lists excluding ℓ** as in §4, even if `Y≤ℓ≤2Y`. Choose `X′=exp(A′D)` with A′ large for (2) relative to `C₀′=3A+600`. In this section ψ refers only to the possible exceptional character at level `exp(C₀′D)`, not the level in §4. The resulting k is `exp(O(D))`. At this scale use `m=lcm(U,ℓ) F`, choosing a list V with the possible exceptional conductor not dividing m unless it divides `lcm(U,ℓ)`. The aim is `k=t₁⋯t_j≡−p mod m`, with j either two or three. Take three if ψ has conductor dividing m and `ψ(−p)=−1`, otherwise two. For three prescribe every `t_i≡3 (4)`; for two prescribe 3 then 1 mod 4. Thus the local square groups will have pairwise coprime orders once odd coincidences are removed.

Here are the class choices in detail. At every odd prime of m the product of the residues must be `−p`. Avoid 1 at all but possibly the last position. If necessary reserve one prime d in the conductor of ψ tending to infinity (take its largest odd prime), to set the required ψ signs. Such a prime exists since the 2-part divides 4 and the odd part is squarefree; in particular `d>13` eventually. At the other primes fix the first `j−1` residues different from 1, the last determined by the product, subject to these extra rules:

* The sign column of ℓ, with entries `(ℓ/t_i)`, has product `(-k/ℓ)=(p/ℓ)=−1`. Choose `j−1` different auxiliary primes from 7,11,13, excluding ℓ and d. For each, the first `j−1` signs can be prescribed arbitrarily by reciprocity, still avoiding 1; the total product is fixed by the same reciprocity formula. Choose these columns so that, after multiplying each negative-product column by the ℓ column, the resulting columns form a basis of the positive-product hyperplane. For j=2 take the adjusted column `(−,−)`; for j=3 take `(−,+,−)` and `(+,−,−)`. Prescribe the first `j−1` signs in each column, undoing the ℓ adjustment before imposing the residues. The last sign follows from the required product. If the signs of ℓ are needed to do this, set its first residues first. When `d=ℓ` there is no circularity: the auxiliary primes are then smaller than ℓ so already have positive product.
* At d assign the first `j−1` residues the Legendre signs needed to make their full ψ values negative, still avoiding 1. The last ψ value is then automatically negative by the choice of j.

Thus among the primes dividing x outside V, ℓ and the auxiliary primes give a full sign basis. We can choose all classes of the t's nondeficient: take the classes just described modulo U as fixed, and choose residues at the large primes of m uniformly over their allowed first `j−1` values, independently at each prime. If ℓ exceeds T it is the only possible constraint there besides avoidance of 1, and its own signs can be fixed in advance. More precisely, if `ℓ>T`, fix its first `j−1` signs before the auxiliary columns unless `d=ℓ`; then they are determined at the d step. When d divides U and `ℓ>T`, ψ omits ℓ by maximality of d. Only after all these sign choices do we draw the actual residues at primes above T. For any position, including the last, each single class mod m has probability `O(φ(U)/φ(m))`: at unconstrained primes use `∏_{s|F}(s−1)/(s−2)=O(1)` and at ℓ a bounded extra factor. The product constraint at the last position costs no more, by conditioning on the other `j−2` positions. Section 3 now gives nondeficiency simultaneously. Choose the primes in `(X′,2X′]` by (2) and §3. They are distinct, satisfy the stated order condition, and `k≤p^(θ+ε)` for large p.

## 6. Paying all signs and all remaining square classes

In either construction first prescribe the signs of (1). In §5 start with the primes of the list occurring to odd valuation in x, and adjust using the external sign basis. In §4 take the squarefree kernel of x (its odd-valuation primes), optionally remove b if present or insert it if absent, to obtain two possibilities with negative total Jacobi sign. To obtain positive total sign, take just the odd-valuation primes of x belonging to the list, with the same b toggle. All list letters have positive total sign in §4 by the same calculation as for b. In particular the parity condition on W holds in all cases. These choices give a squarefree divisor of x.

It remains to pay an arbitrary square modulo k using squares of the list letters. Their projections generate all the local square groups by §2. These have pairwise coprime orders `(t−1)/2`, so their product is generated as well. In §5 reducing each exponent modulo the order of the product already gives `exp(O(D))`. In §4 the symmetric cube on the first bank of radius `exp(O(D))` projects onto all squares at q by §2. Its image in the square group at k thus has relative size at least `1/h`. The same diameter and translation argument as in §2 costs at most another factor `O(h)=exp(O(D))`. This proves (1).

**Limit.** At the very same window the required class is reached with only small primes supplying extra copies. But the product bound on the alphabet is also the obstacle: for any fixed power of x, its divisor count is `p^o(1)` and cannot cover every unit class if k has polynomial size. Thus in the polynomial-size regime full coverage cannot remove the excess: one needs targeted control for −1. This counting argument does **not** preclude full coverage for subpolynomial k, in particular in §5 where `k=exp(O(D))`.

**Even exact full generation can miss at that window (elementary).** Reuse the fixed-x counterexample of [z81 CAP_ZERO §3](../z81/CAP_ZERO.md) and note the primitive root. At `p=2521`, `k=11`, `x=633=3·211`, the factor `211≡2` has order 10 and `211⁵≡−1`. But the divisors of `px` give only `1,2,3,4,6 mod 11` (`p≡2`), disjoint from their negatives. There is no integral completion with this x: `(ky−px)(kz−px)=(px)²` would give a positive divisor of `(px)²` congruent to `−px`, hence on dividing by px a ratio of two divisors of px congruent to `−1`. This is a fixed-window example, not a prime missing ES, nor an instance of the asymptotic construction.

## 7. Comparison (Assessment, 2026-12-29)

The comparison for BANK and LEAST is internal, with z116 REMDESC §§19–21, z85 CAP and z120 SYNTHETIC. A limited web search on ES, multiplicative subgroups, least nonresidues and small first denominators did not identify a matching theorem; not a priority determination. In the retrieved excerpts, [arXiv:2608.24035](https://arxiv.org/html/2608.24035) Thm 4.6 gives a necessary local nonresidue condition for a divisor pair, not this pointwise supply; [Cheng](https://rxiverse.org/pdf/2611.0032v1.pdf) distinguishes local signs from actual success in a finite search. The [Zenodo abstract](https://doi.org/10.5281/zenodo.24695010) on common divisors has an exceptional set and a different target. For a stronger-sounding [bounded-parameter claim](https://github.com/pottertech/erdos-straus-divisor-residue) see [z108 SEEDS](../z108/SEEDS.md) on the specific earlier revision, not an audit of subsequent versions. No external result in this comparison is used as an input.

## 8. Many actual compact starts (separate corollary, no (G))

**PROVED rel. LEAST §§1–3, effective Linnik and PNT;** we use the elementary floor in [REMDESC §§1,19.2](../z116/REMDESC.md). Not the full-generation window of the preceding theorem. Fix `0<ε<.01`. At every sufficiently large prime `p≡1 (8)` there is **one** `k≡3 (4)`, prime or a product of two distinct primes, `k≤p^(θ+ε)`, giving at least `exp(c_ε log p/log log p)` different squarefree `G≤p^ε` in compact Type II states

    t=k,    0≤e<u<k/2<v,    k|u+v,    4G(uv+ke)=p+k.

The prime factors of `x=(p+k)/4` also generate an odd-index subgroup there. A **single** start at this p-scale already follows by the same floor from LEAST §3: in its small-ℓ branch take `G=1` or `ℓ` to get the required squareclass, and in its large-ℓ branch take `G=1` or b according to the common sign of `−p` at q and h. Both give `Gk²=o(p)` there. This is a p-form improvement for compact launch cost versus z116 §19, not an ℓ-form improvement; the point here is the count. Neither the number of such starts nor a strict drop from costs above k forces a mark `e=0`. The screens of LEAST §4 apply unchanged.

Indeed with Linnik exponent `H₀≥1` take `δ=ε/(10H₀)` and let F be the product of the odd primes up to `(δ/(2H₀))log p` excluding ℓ, the least quadratic nonresidue. Then `F≤p^(3δ/(4H₀))≤p^δ`, `ω(F)≫_ε log p/log log p`. We make all letters of F divide x.

* For `ℓ≤p^δ` take a prime `k≡−p mod 4ℓF` by Linnik, so `k≪p^(2H₀δ)` and `(ℓ/k)=−1`. For each divisor of F use either it or ℓ times it as G to make `−p/G` square mod k; exactly one works.
* Otherwise choose q by LEAST §2 with `κ=δ`, including a bounded odd prime b nonsquare mod q (hence `b|F` eventually). Take h prime `≡−q mod 4`, `≡−p/q mod F`, so `h≪F^H₀≤p^(3δ/4)` by Linnik. Thus `h<ℓ≤q` eventually. Put `k=qh`. As in LEAST §3, the signs of x are `−,+` and those of b are `−,−`; every prime dividing F has equal signs in both positions by reciprocity. So does `−p`, since `k≡3 mod 4` and `(p/k)=−1`. Exactly half the divisors G of F make `−p/G` a square modulo k by toggling b.

In each case the indicated signs span the squareclasses, `k≤p^(θ+ε)` eventually, and the distinct G divide x and satisfy `G≤p^ε`. For each G choose a root `4Gu²≡−p mod k` in `0<u<k/2`. Put `j=⌊(x/G+u²)/(ku)⌋`, `v=jk−u`, `e=(x/G−uv)/k`. The root ensures integrality, the floor gives `0≤e<u`, and `Gk²=o(p)` gives `j≥1`, hence `v>k/2`. For this lift u (other lifts at the same k,G are not excluded), the last exact payment test is `u | x/G`: indeed `x/G≡ke mod u` and `(k,u)=1`. We have many genuine divisors G, not a way to make that final test succeed.
