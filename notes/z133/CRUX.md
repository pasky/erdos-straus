# CRUX — private denominators and the two orientations of a Type II receiver

## §0

Result: At primes `p≡1 (4)` the number of repeated Type II p-multiples equals the unordered ★ count with an endpoint divisible by four plus `N(p)≪_ε p^(1/7+ε)`; the proportion of Type II triples sharing a p-multiple has order `1/log P` both in mean over primes and in ratio of totals (§7).

Label: §§1–5 PROVED elementary at fixed p (divisor bound and polynomial resultant; §5 infinitude also Dirichlet), §4 limiting law PROVED rel. Brun–Titchmarsh (BT) and PNT in fixed progressions. §6 signed extension PROVED elementary. §7 PROVED rel. BT, Bombieri–Vinogradov, PNT in fixed progressions and divisor moments for `E J≍L²`; the lower bounds on both sharing proportions also use [Elsholtz–Tao, corrected arXiv:1107.1010v6](../../sources/lit2026/audit-elsholtz-tao-1107.1010.txt) Thm 1.1, fourth line (no log log). For `E T≫L³` on the fixed class, the sharing upper bounds and conditioning on `T>0` we use the internal, unrefereed [R_BELOW_619](../z80/R_BELOW_619.md) §4 (6), including the [LOWER_TAIL](../z79/LOWER_TAIL.md) Haar moments. Ineffective statistics; no external priority claim.

Scope: Unordered positive triples except §6. In any fixed reduced class `1 mod 4` modulo 840, §4 uses uniform primes `p≤P`: `N(p)` has a limiting distribution with mean in `(0,1/5)`. §7 uses uniform primes `P<p≤2P` in the class; the sharing proportion `U=0` when no Type II triple exists, and `U=(log P)^(−1+o(1))` in prime probability. §6 excludes three-vertex stars even for signed Type II and bounds triples by two per inverse label. No result on arbitrary moves retaining the least denominator or on existence at a prescribed prime.

Review: Six independent hostile cross-lab Opus reviews, all **ACCEPT-WITH-FIXES** on their mathematical scopes below. Subsequent fixes not separately re-audited. No external priority search or fresh proof of the cited analytic inputs. The reports specify their own exclusions. Prime ranges below restrict to `p≡1 (4)`.

* At `52017bc0f`, [A](../../data/z133/xreview/REVIEW_CRUX_OPUS.md) `ee645a192` and [B](../../data/z133/xreview/REVIEW_CRUX_OPUSB.md) `70ece4e26`: §§0–5 including the original 1/4 bound, not the later 1/7 or distribution, and WINDSEMI priority. A enumerated both types through 15000 plus seven fibre scans; B both types below 400, Type II below 3000 plus 8521 and 679249. Neither audited all interface comparisons.
* At `5260b7709`, [C](../../data/z133/xreview/REVIEW_CRUX_OPUSC.md) `2c89e354f`: §4 resultants, 1/7, CRT law and mean, revised priority and §5 control delta, not a new §§1–2 audit. Replays include recursion through `A=6000`, the WINDSEMI dictionary, and truncated means (§4).
* At `7a0882802`, [D](../../data/z133/xreview/REVIEW_CRUX_OPUSD.md) `5782e06ef` and [E](../../data/z133/xreview/REVIEW_CRUX_OPUSE.md) `393b22e3e`: §§0,6–7, ET and z80 statements. D checked signed triples at primes below 4000 and in `(5900,6200)`, plus 11 positive examples; §§1–5 only as used. E also checked (11) and the §4 mean bound, not full tail convergence; signed through 6000 plus 6089, positive through 20000 and §5 controls.
* At `7a0882802`, [F](../../data/z133/xreview/REVIEW_CRUX_OPUSF.md) `8ebc21fb0`: §7 and its §§2–4 interfaces, including the mean bound, ET version and z80 statement; not §6 or the resultants. Replayed five controls, 30 sampled hard primes and the conditional mean at three moduli. No finite replay tests an asymptotic rate.

Triage: NULL for STATUS (scoped statistics; §6 structural sharpening of a signed move bound). A–E favored no separate promotion; F suggested at most a clause on §7 among averages. Ordinary privacy and collision recursion are prior.

STATUS delta: none.

**Prior comparison (corrected after the first pin).** [WINDSEMI](../z116/WINDSEMI.md) §13 proves at most two positive unordered Type II triples **per inverse label** `[n]={n,n⁻¹} mod p`, one per primitive c parity. A shared p-slot fixes the label by (2), so ordinary privacy follows: two neighbors sharing different p-slots would give three triples in one class. Its §12 (15) already gives a factorization-free two-candidate test at a slot, and (16) the positive collision recursion, including its initial family. See §3 for the dictionary. Here we give a short mod-four proof of the privacy corollary, a least-residue test, the explicit pair (8) and the count separating the ★ base from the recurrent correction.

[SIGNED_REFACTOR](../../SIGNED_REFACTOR.md) §5 already bounds each Type II p-fibre by **two**, even signed, and gives a factorization-free decoder; its bound for the graph on **triples** allows three-vertex stars. We exclude those stars even in the signed graph (§6). Its signed character theorem separates the sign sectors there. [WINDMILL](../../WINDMILL.md) §2.7 already proves Type I privacy. [Invol_topological](../../BRAINSTORM/invol_topological.md) Prop K's elementary uniqueness is for a **pair** of fixed denominators. The option matching in [FLOW](../z120/FLOW.md) §18.1 fixes a split `hv` at a given `q=4hv−1`, not just q. We use its orientation idea in §2. [SMALL](../z131/SMALL.md) §§1,4, [LAST](../z132/LAST.md) §§8–10 and [HINGE](../z132/HINGE.md) §6 study competitors at *unpaid* triples with restrictions on debt, credit or shape, not these pairs of ordinary triples. The present recurrence is an integer descent in the spirit of SMALL §4. [LIFT](../z122/LIFT.md) §§1–4 and its comparison with Liu I §9 concern repeated small **p-free** denominators, not this matching. These comparisons are local to the cited statements.

|Screen|Where|
|---|---|
|F1 odd squares|The accepted label n has `(p/n)=−1` by §1. No such certificate at a unit square. No assertion against mixed or scaled solutions.|
|F2 numerator eight|The residue `k≡3 mod 4` conflicts with a sum in `(0,2)` in §2. Neither that argument nor the receiver test forces the extra divisibility needed for 8. The 241 example in §5 is for 4 only; 131 is outside the prime class.|
|F3 composites|Primality fixes the two multiplicity patterns and unit cancellations. No Type II existence claim at 4545.|
|F4 restricted|All Type II, not just ★, López, `II₁` or prime labels. Only the base of the repetition list needs ★. See §5.|

**Pointwise interface.** We release both old slots, the credit constraint and all predecessor conditions. The input is p alone; choose a putative static label `n=4C−1` after p. §1 handles *all* g and b jointly in the modulus-b test of [ROUTE](ROUTE.md) §1 / [MICRO](../z131/MICRO.md) §5, not the stronger `4b` test in [FREESLOT](FREESLOT.md) §1. The output at acceptance is an integral triple, with the direct level and all denominators specified. No Type II triple has both p-slots shared (§2). The descent in §3 describes exactly the slots that are shared. This controls ambiguity, **not B2**: there is no guarantee of even a first acceptance. No sign-to-class inference, finite cover, averaging over p to prove a prescribed-p hit, or exemption for near squares.

## 1. Joining the orientations at one label

Take p prime `1 mod 4` throughout. Clearing shows one or two denominators are divisible by p (all three would give `4≤3`). In Type II write the triple

    x, pA, pB;     k=4x−p,     n=4A−1,     m=4B−1.

Then `p/4<x<p/2` by the equation, since `1/A+1/B≤2` and p is odd. Also `p∤n m`: for instance if `p|n` then `n/(pA)=1/x+1/(pB)` is p-integral on the left but not the right. Conversely the p-slot `pA` of a Type I solution must have `p|4A−1` by taking the sum of the two p-free fractions. Thus **the same p-multiple cannot occur in both types**. The two p-slots in II differ: `A=B` would give `2x=A k`, hence `k|2` as `(x,k)=1`, impossible since `k≡3 (4)` and `k≥3`.

From `x(A+B)=k A B`, `(x,k)=1`, write

    F=A B/x=(A+B)/k,      E=A²/F=A k−x=n x−pA.                    (1)

Here both E and F are positive integers. In particular

    E F=A²,          n k=p+4E,          n m=1+4p F.                (2)

Conversely at **any** `A≥1`, `n=4A−1`, `p∤n`, use any positive `E F=A²` with `n|p+4E`. The latter is equivalent to `n|1+4p F` since `16E F=(n+1)²`. Then

    k=(p+4E)/n,     x=(p+k)/4,      B=(A+p F)/n=x F/A

are positive integers by (2), and `(1)` gives the desired identity. It is Type II: `p∤x` since otherwise all denominators are multiples. This proves the equivalence without a preliminary size bound on the label.

Write `E=g z²` with g squarefree. Then `A=g z c` for some c by `E|A²`. Writing `b₀=4g z` for the modulus called b in ROUTE gives exactly

    n|p+4g z²,      n≡−1 mod b₀,     x=g z(kc−z),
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

**Simultaneous choices at distinct x.** A list of r distinct least denominators admitting Type II has representatives with pairwise disjoint denominator sets on at least `⌈r/2⌉` of them: choose arbitrarily, then trim each matched conflict. If each x in the list has at least two Type II completions, **all r** can be kept. Indeed select two options per x and draw the matched conflicts as edges between their x's (no loop since two shared denominators determine the triple). Each option is in at most one conflict by the two-completion bound in §1 and (5); the multigraph has degree ≤2. Orient each path and each cycle consistently, including double edges. Choose the option of the outgoing edge where present, and otherwise an option in no conflict. No edge is chosen at both ends. This last orientation is as in FLOW §18.1. More generally, using *all* options, a component with an unmatched option can orient a spanning tree toward its vertex, and one with a cycle can use that cycle and orient all paths to it. Only a tree with no unmatched option must lose one vertex (it has fewer edges than vertices); deleting one root suffices there. This is a matching statement on **available** solutions, not a way to exhibit the first x.

## 3. Exact classification of shared p-slots

At a double `pA`, let `e=E_small<A` and `f=F_small<A`, from the direct and inverse tests respectively. Then `e,f|A²`, `n|16ef−1`, `n|p+4e`. Conversely these conditions suffice, by §1. We now remove p from the first two conditions and enumerate **all** their possibilities by descent.

**Recursion.** Start at any ordered pair `a,b≥1`, and put `λ=ab`. Starting at index 0 set

    A=4λ,    S=1,   σ=−1.

At each step use the updates in the indicated order:

    S ← S+4A+σ,      A ← A+4λ S,       σ ← −σ.                     (6)

Use **only even indices** for solutions. At any such index put

    n=4A−1,    e=a S,    f=b S.                                   (7)

The single remaining test is `n|p+4e`. If it holds, the two triples are precisely

    (x,   pA, p(B+b p)),      (x+a, pA, pB),
    x=(pA+e)/n,                 B=(A+p f)/n.                      (8)

Each shared slot at this p occurs once, with this ordering determined by increasing least denominator. Thus (6) is not just a list of upper bounds. In particular `4ab|A` throughout by (6).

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

**Dictionary with [WINDSEMI](../z116/WINDSEMI.md) §12 (16).** Its `C,D,E` are our `A,b,a`. Write u for its variable named a. At even steps `A=b u c`, `S=c²` is an odd square, and `b u²=a(c²+n)`. Indeed start with `u=4a,c=1`. One update of (6) gives `S′=b u²/a`, `A′=b u c′`, `c′=c+4b u`; the next gives `S″=c′²`, `A″=b(u+4a c′)c′`, preserving the identity. These are precisely WINDSEMI's two updates. Its smaller divisor is `a c²`, the larger exceeds it by `n a`, and the complementary divisors differ by `n b`.

**Base case.** At index zero, `p=(16ab−1)k−4a`, hence

    p=4(4a) k b−4a−k.                                            (10)

This is exactly ★ with one endpoint divisible by four. Conversely an unordered ★ hit of this shape specifies the even endpoint `4a` uniquely by parity, and gives the shared slot `A=4ab` by (7). No cofactor condition on k besides the equality with positive variables. This is a bijection for **one ordering up to the endpoint swap**, not a factor two. In (8) the larger x-slot `x+a=4ab k` gives the ★ triple. The smaller x-slot is `a(4bk−1)` with `p+4a=(16ab−1)k`; the divisor `16ab−1≡−1 mod 4a` is on the López line. There is no inheritance from the base to subsequent steps for the same p.

## 4. Counting the higher steps

Write `N(p)` for the number of nonbase matched moves on Type II triples. For every ε>0,

    N(p) ≪_ε p^(1/7+ε).                                          (11)

Moreover, for `P≥Y≥2`, the total number, counted with multiplicity over primes `p≤P`, `p≡1 (4)`, of **nonbase** moves at `n>Y` is

    ≪ P Y^(−2/3) log(2Y).                                        (12)

Thus the number of **distinct p-multiples** on the Type II list equals twice its unordered count minus the number of unordered (10) hits minus `N(p)`. The first correction is at most `R(p)/2` in [FRONTIER](../../FRONTIER.md) §2.1, so at most `O_ε(p^(6801/21497+ε))` relative to the z79 bound on R cited there in §3. The new estimate is the *smaller*, nonbase correction, not an upper bound on the full number of ES solutions.

**Proof.** At index i, `S≥(16λ)^i` and `A≥4λ S`, by (6). In particular `n≥(16λ)^(i+1)−1`. For a double, `n<p` by §2. Thus `i≪log p`. For `i≥6` we have `λ≪p^(1/7)`; counting ordered factorizations harmonically gives `O(p^(1/7) log²(2p))` possibilities in total.

At `i=2,4`, `k=(p+4e)/n≤p/n+1`. Hence `(ab)³ k≪p` and at least one of a,b,k is `≪p^(1/7)`. Each fixed value of **any one** of these variables costs `p^o(1)`:

* Fix k. Then `x=(p+k)/4` is known and `S|x²` since `e=A k−x` divides `A²`. At fixed i≥2, S is strictly increasing with λ by (6), so `τ(x²)` choices for S suffice. Use the divisor bound for this and `τ(λ)`.
* Fix a. Regard `n=n_i(λ)` and `S=S_i(λ)` as integer polynomials given by (6), of fixed degrees i+1 and i, leading coefficients `16^(i+1)` and `16^i`. The number `n_i(λ)` divides the integer resultant of `n_i(T)` and `p+4a S_i(T)` by the polynomial Bézout identity. This resultant has size `p^{O(1)}` and is **nonzero**: modulo p the polynomials have no common root since `a<p`, and `n_i(T)` divides `16T S_i(T)²−1` as polynomials by (9) with `ef=λ S²` and `d=A−4λ S`. The leading coefficient of n is a unit. Thus there are only divisor-many possible n, and n is strictly increasing in λ.
* Fix b. Now `n_i(λ)|b p+4λ S_i(λ)`. Repeat with `b p+4T S_i(T)`; the very same identity also excludes `T=0` at roots of n modulo p. This proves (11).

For example at the first nonbase index `r=16ab+1`, `S=r²`, `n=r³−r−1`. Fixed a gives `(p+4a)r≡−4a mod n`, fixed b gives `(4bp+1)r≡−4bp mod n`, so one can instead use the respective nonzero multiples `(4a)³+p(p+4a)²` and `(4bp)³+(4bp+1)²` of n.

In a dyad `T<n≤2T`, indices `i≥2` cost `O(T^(1/3) log(2T))` possibilities including ordered splits: i=2 gives the displayed order by `λ≪T^(1/3)`, all subsequent even i together cost `O(T^(1/5) log²(2T))`. Each class `p≡−4e mod n` costs `O(P/T)` integers, absorbing rounding since `n<p≤P`. Sum over the dyads to obtain (12). Only the upper count here varies p; it supplies no hit.

**Limiting law.** Fix any reduced class `c mod 840` with `c≡1 (4)`, including each of the six Mordell classes. At a row with `n|p+4e`, `k=(p+4e)/n≡3 (4)` is at least 3, while `4e<n`; hence `3n≤p+4e<p+n`, so `n<p/2`. Thus `N(p)` is the full sum of the indicators `p≡−4e mod n` over the nonbase rows of (7), without an extra size cut-off. For uniform primes up to P in this class, `N(p)` converges in law and mean to the sum of the corresponding indicators `ω≡−4e mod n` under Haar measure on `Ẑ^×` (uniform units at every finite modulus), conditioned on `ω≡c mod 840`. The limiting mean is

    Σ  φ(gcd(n,840))/φ(n),

summing over nonbase rows with `c≡−4e mod gcd(n,840)`. There is no independence assumption among the rows. Indeed each finite truncation has this transfer by PNT in fixed progressions, since `(4e,n)=1`. For fixed `Y≥2`, the limsup of the expected omitted count for `n>Y` is `≪_ε Y^(−2/3+ε)`. Up to `√P` use Brun–Titchmarsh on each row modulo `lcm(840,n)≤840√P`, costing `O(1/φ(n))` in relative mass per row; sum by the dyadic bound before (12) and `n/φ(n)≪_ε n^ε`. Beyond `√P` use (12), which costs `o(1)` in relative mass. The same convergent series controls the CRT tail. This proves convergence of means and, by Markov on the tails, convergence in distribution (even total variation).

There is positive occurrence and positive avoiding mass. For occurrence take `a=1,b=3,i=2`, `n=117599` coprime to 840. For the upper bound, n is odd, so `φ(gcd(n,840))≤48`. Also `n/φ(n)≤(5/4)n^(1/6)` by the Euler factors: `q/(q−1)≤q^(1/6)` for primes `q≥5`, and the factor at 3 costs `<5/4` extra. Using `n≥(1−1/4096)(16ab)^(i+1)` gives a total mean at most

    60 (1−1/4096)^(−5/6) · 16^(−5/2) ζ(5/2)² / (1−16^(−5/3)) < 1/5

by the integral bound `ζ(5/2)≤5/3`. Thus with limiting probability greater than 4/5, the only shared p-slots are exactly those in (10). This is a comparison over primes, **not** a guarantee for the given p.

**Calibration (EVIDENCE, not an estimate of the omitted tail).** [Review C §1.4 and appendix](../../data/z133/xreview/REVIEW_CRUX_OPUSC.md) reports that truncating the limiting mean at `n≤10¹³` gives about `1.19·10⁻³` for `c=169,289,529` and `4·10⁻⁵` for `c=1,121,361`. The difference is mainly the `n=4895` row, compatible only with `c≡4 mod 5`. The proved `1/5` is an upper bound, not a typical value.

## 5. Controls and gap

At `p=8521` (121 mod 840), `a=1,b=2,i=0` gives `n=31,A=8`; (8) gives

    (2199,68168,149901432),   (2200,68168,4686550).

These two distinct x's cannot both be kept with disjoint Type II denominator sets. Indeed the only `d|x²` with `d≤x`, `d≡−x mod 4x−p` are respectively 1 and 32 (check `2199=3·733`, `2200=2³·5²·11`). The test up to complementation is exact since the two p-cofactors B,A satisfy `(kA−x)(kB−x)=x²`. This attains the §2 worst case on a two-element list.

At `p=679249`, `a=b=1,i=2`, the states `(A,S,σ)` are `(4,1,−1),(68,16,+1),(1224,289,−1)`, and `4895|p+1156`. The least denominators are 169847 and 169848; the other p-slots have cofactors `(1224,719352)` and `(1224,40103)` respectively. The same nonbase match exists for arbitrarily large hard primes: keep p in that reduced class modulo `lcm(4895,840)` by Dirichlet. Thus some triples have only one private p-slot, and by PNT in fixed progressions this one nonbase row occurs on a positive relative density of the primes in `529 mod 840`.

At 241 the static orientation `n=7,u=4` gives `x=69` via (2) (no 8 implication). At 409 the same `n,u` give `x=117`. At 2521 use `n=87,v=44`, so `F=11`, `E=44`; at 3361 use `n=99,v=20`, so `F=5`, `E=125`. These are orientation checks, not predictions on missing lines. No positive input to (4) is asserted at the composite 4545.

The fixed-p exit still requires a genuine `D=0` or a hit in (4) at a moving n. In particular a prime with no Type II triple would automatically have an empty matching. The simplification controls reuse, not the first private denominator. I do not have a dichotomy forcing such a denominator from the failure at another choice of b,g.

## 6. Signed extension: no three-vertex stars

This section alone allows nonzero denominators of either sign. Keep p prime `1 mod 4`. Every signed Type II triple has a private p-multiple, and there are at most two unordered signed Type II triples per inverse label `[n]`. A repeated coordinate inside one triple counts as belonging to just that triple. There is **no** assertion of privacy for all signed Type I triples, and unlike [WINDSEMI](../z116/WINDSEMI.md) §13 the two triples of a signed inverse class need not share an actual p-multiple. E.g. at `p=17` both `x=4, (A,B)=(−20,−5)` and `x=4, (A,B)=(−3,12)` work and have label `{4,13}`.

Take `x,pA,pB` as in §1. The equation gives `0<x≤p/2`, and (1)–(2) hold with signed E,F by identical algebra, so `p∤n m`. Privacy here is against **all signed triples**: a signed Type I p-slot still has `p|4A−1`, and three p-multiples would express 4 as the sum of three reciprocals of nonzero integers. Call A centered if `|A|≤(p−1)/2`. At least one of A,B is centered: otherwise `|4−p/x|≤4/(p+1)`, impossible since at `x≤(p−1)/4` the gap is at least `4/(p−1)` and at `x≥(p+3)/4` at least `12/(p+3)`.

For fixed A there is at most one centered partner B by `n m≡1 mod p`. There is also at most one noncentered partner, as in [SIGNED_REFACTOR](../../SIGNED_REFACTOR.md) §5. In our coordinates this follows from

    |F|=|n B−A|/p ≥ ((4|A|−1)(p+1)/2−|A|)/p > |A|,

so `|E|<|A|` and `4E≡−p mod n` determines E uniquely. A noncentered slot is private, since it can have only centered partners. The self-pair `A=B` forces `k=−1` by `k|2` and `k≡3 (4)`, giving `x=(p−1)/4`, `A=B=−(p−1)/2`. Its slot is private: `|E|=x<|A|` already fixes the only E in the noncentered-partner range, and it gives the centered self-pair.

Suppose both slots of a triple are shared. They are centered, and at A the alternative partner must be noncentered, giving `e=E_alt` of absolute value `<C=|A|`. For the central triple `f=F` must also have `|f|<C`: otherwise `|E|≤C` and `E≡e mod n` force equality since `2C<|n|`. As in §3, with `M=|n|=4C+σ`, `σ=±1`, we have `e,f|C²`, `M|16ef−1`. This time `ef` may be negative. Put

    Q=(C²−ef)/M,        d=C−4Q,        ef=(4d−σ)Q+d².

Then `Q>0` is integral, `e,f|Q`, and `Q<C/2` by `|ef|≤(C−1)²`. We claim `|f|>2|d|`. For `d≥0` this follows immediately from the last identity and `|e|≤Q`. Otherwise write `h=−d=4Q−C`, so `0<h<2Q`. Hence

    |f| ≥ |ef|/Q ≥ 4h−1−h²/Q > 2h−1.

Thus `Q≥|f|≥2h`; substituting gives `|f|≥(7/2)h−1>2h`, as claimed. Consequently `A/F` is within strictly less than `1/2` of `4ℤ`, since `C=4Q+d`. At B the same argument applies with **the same F**. But `(A+B)/F=k≡3 mod 4` cannot lie at distance `<1` from `4ℤ`. This excludes two shared slots.

At any inverse label there are at most two possible centered quotients, one per residue by the invertibility of 4 modulo p. With no triple joining centered quotients this gives the bound two immediately. If such a triple exists, it uses all available centered quotients (including a possible self-pair), and any additional triple must share one of its p-slots. Privacy and the two-partner bound again give at most two in total. The signed result does not transfer a signed input to positivity; §1's Jacobi obstruction concerns positive receivers only.

## 7. Both p-slots are usually private: the order of the exceptions

Return to positive unordered triples. Use the uniform measure on primes `P<p≤2P` (not `p≤P` as in §4) in any fixed reduced class modulo 840 that is `1 mod 4`. The six hard classes are not essential here. Let `T(p)` be the number of Type II triples, `J(p)` the number of repeated p-slots there, and

    U(p)=2J(p)/T(p)   if T(p)>0,    U(p)=0 otherwise.

By §§1–2 (at most two completions per slot and a private slot per triple), this counts the proportion of Type II triples that **do not** have both p-slots private. It concerns these specific denominators only; the least denominator may still be shared. For `L=log P` and expectation over the specified primes,

    E U(p) ≍ 1/L,      2 E J(p) / E T(p) ≍ 1/L,
    J(p)=L^(2+o(1)),   U(p)=L^(−1+o(1))    in prime probability.   (13)

In fact for each `w=w(P)→∞`, the probability of `1/(w L)≤U(p)≤w/L` tends to one. The first expectation in (13) has the same order **conditioned on `T>0`**. The second quantity in (13) is the proportion when sampling uniformly from all Type II solutions on all the primes in question instead of weighting every prime equally. None of these assertions uses a conjecture that Type II always exists. The lower bound on the frequency of sharing is from the base, not from the correction N. For the **ordered** unrestricted ★ count R of [FRONTIER](../../FRONTIER.md) §2.1, the order `E R≍L²` over primes and the almost-all lower bound `R≫L²` are known (compare [Z53_PZ](../../Z53_PZ.md) §9.1 for the first-moment lower bound, [NONCRT_POINTWISE](../z84/NONCRT_POINTWISE.md) §§6,8 and [STATUS](../../STATUS.md) §1A). The issue here is the identity `J=#(10)+N` and the restriction to `4|endpoint`. We give the restricted moment argument rather than assuming an unrestricted estimate transfers to a subfamily.

**Upper mean.** Each unordered (10) hit contributes both orderings to R, so `J≤R/2+N`, and `E N≪1` by §4 (subtract two initial intervals, or bound by the mean through `2P` times a bounded factor). The bound `E R≪L²` follows already from [NONCRT_POINTWISE](../z84/NONCRT_POINTWISE.md) §8 and the size of `M₀`; alternatively here is a direct proof. In `p=4u v t−u−v`, `u v t≪P`, so the two smallest letters have product `≪P^(2/3)`. With t largest, use Brun–Titchmarsh on `p≡−u−v mod 4uv`; the sum of `1/φ(4uv)` over these u,v is `O(L²)` by `φ(ab)≥φ(a)φ(b)` and `Σ_{m≤H}1/φ(m)≪log(2H)`. With v largest use `p≡−u mod 4ut−1`, and symmetrically for u largest. Each dyadic box of u,t has bounded sum of `1/φ(4ut−1)`: on fixing the smaller-scale variable and summing the other of scale Z, expand `j/φ(j)=Σ_{d|j} μ²(d)/φ(d)` at `j=4ut−1`. Each `d≪Z²` costs `O(1+Z/d)` values, so the sum of `j/φ(j)` is `O(Z)`. Divide by the box product and sum the fixed variable. All periods are smaller than p for large P and any occupied class is reduced. Normalization by the prime count in the chosen AP costs a constant factor. This proves `E J≪L²`.

**Lower count at almost all these primes.** Put `H=P^(1/20)`. Use the ordered rows

    H<a,b≤H^1.1,      840|a,      n=16ab−1,      p≡−4a mod n.

These are the `s=2` trial rows of [R_BELOW_619](../z80/R_BELOW_619.md) §4 / [LOWER_TAIL](../z79/LOWER_TAIL.md) §§1–4 (period `4u t−1`, target `−u`), with `u=4a`, `t=b` and `840|a`. This is purely asymptotic: already `840≤H^1.1` requires `P≥840^(200/11)>10^53`. Here n is a unit at 840 and `n≤P^.12` for large P. Each hit gives a shared slot by §3. Equal slots would give equal n and `a≡a′ mod n`, hence `a=a′` as both lie in `(0,n)`, then `b=b′`. Let W be the sum of hit indicators with weights `φ(n)/n≤1`. Thus `W≤J`. For uniform CRT units conditioned on the given AP, its mean is `μ=Σ 1/n≍L²` by harmonic summation. We show `Var W=o(L⁴)`.

For rows `i,j` write `d=gcd(n_i,n_j)`. Their contribution to the second moment is

    φ(d) 1[a_i≡a_j mod d] / (n_i n_j).                            (14)

Fix `Y≥2` and take `M=lcm(1,…,⌊Y⌋)` with all factors at 2,3,5,7 removed. Replace d in the numerator of (14) by `(d,M)`. The resulting total is the second moment of the conditional mean of W given the digits mod M: a single row has conditional expectation

    φ(h) 1[p≡−4a mod h] / n,             h=(n,M).

For fixed M its sum over rows is `(1+o(1))μ` uniformly on unit digits. Indeed the weights `1/n` are uniformly `(1+o(1))/(16ab)`, giving asymptotically uniform mass on pairs of residue classes of a,b modulo M by harmonic summation (the fixed factor 840 is coprime to M). Multiplying these two residues by a unit and its inverse leaves h unchanged and acts transitively on the unit digits p. Thus the main term is constant and equals the unconditional mean. This gives `(1+o(1))μ²` for the modified second moment.

The modification is exact at `d≤Y`. For an upper bound add the **original** contributions at `d>Y`. The diagonal is `O(μ)`. For distinct rows compatibility implies also `b_i≡b_j mod d` since `16a_i b_i≡16a_j b_j≡1 mod d`; hence `d≤H^1.1` by a nonzero difference. Fix four dyads for the four coordinates. There are at most d possible common residue pairs `(a,b) mod d`. At `d≤H` a coordinate of scale Z costs `O(Z/d)` choices, hence after weighting by `d/(n_i n_j)` each d costs `O(1/d²)` in the box. At `H<d≤H^1.1` replace each coordinate cost by `O(H^.1 Z/d)`, so the total over these larger d is `O(H^−.6)`. Summing the `O(L⁴)` boxes and taking `P→∞` then `Y→∞` proves the variance claim.

**Prime transfer.** The first two moments transfer with multiplicative normalization `1+o(1)` and additive error `O_A(L^−A)` for every fixed A. Indeed each row or compatible pair uses one reduced class modulo `840z` with z the period or the lcm, coprime to 840, `z≤P^.24`. The CRT probabilities are `1/φ(z)`; the normalization is PNT on the fixed AP. Multiplicity at z is bounded by

    m_z=(Σ_{d|z} τ(d+1))².

Use ordinary Bombieri–Vinogradov at arbitrary log saving for the maximal dyadic prime error `E(840z)` and Cauchy on `Σ m_z E(840z)`: the trivial `E(840z)≪P/z` suffices for the weighted square factor since `Σ_{z≤P^.24} m_z²/z≪L^C` for an absolute C. Indeed `m_z²≤τ(z)³ Σ_{d|z} τ(d+1)^4`; write `z=d j`, use submultiplicativity, and sum by Cauchy and the standard harmonic divisor moments at `d,d+1,j`. These follow for fixed powers from `τ(m)^k≤τ_{2^k}(m)` and harmonic summation. Incompatible pairs give zero on both measures. This proves the transfer and by Chebyshev `J≥W≫L²` with probability tending to one.

**Conclusion.** Use [Elsholtz–Tao, corrected arXiv:1107.1010v6](../../sources/lit2026/audit-elsholtz-tao-1107.1010.txt) Thm 1.1, fourth line: `Σ_{p≤X} f_II(p)≪X log² X`, hence `E T≪L³`. The count `f_II=2T` orders the two distinct p-slots. The absence of the extra log log in the earlier bound discussed after the theorem (Jia's observation) matters for both lower bounds on sharing. The all-prime ET lower bound alone does not give a lower bound inside the fixed class. Instead [R_BELOW_619](../z80/R_BELOW_619.md) §4 (6) gives `T≫L³` off relative probability `O(L^−3)` there, since the fixed class on the dyad has a positive proportion of the primes up to `2P`. This yields `E T≫L³`. Thus with `E J≍L²` proved above we get both sides of the ratio of totals. For the mean of ratios, on that good set `U≪J/L³` and elsewhere `U≤1`, so `E U≪1/L`. On a positive proportion both `J≫L²` and `T≪L³` by the lower count and Markov with a sufficiently large constant, giving the other direction. Since `T=0` has probability `O(L^−3)`, conditioning as stated changes this mean by a factor `1+o(1)`. Letting the Markov thresholds grow proves the probability statements. All averaging in this section is over **input primes** or the comparison CRT law; none recovers a lower bound at an individual prime.
