## §0
Result: An unsigned incoming step and outgoing label on a nonpaying cycle give a Type I exit at 51769; in contrast, arbitrarily many consecutive fresh maxima can feed one long simple cycle with opposite signs at every step, uniformly small nonzero two-step errors and no payments anywhere in the budget. Label: PROVED (finite example elementary; family relative to §3 inputs).
Scope: Every charge and lift through a growing initial budget; Type II exclusions bound both reduced endpoints. Also excludes §2's specified complementary exits without a budget bound. Not a full-path obstruction, not ES at arbitrary primes.
Result (R2): On a variant of the long traps, many simultaneous exits are forced by products of other visited prime labels, and every such exit at each specified pivot needs logarithmically many distinct funded labels even allowing arbitrary prime-factor splitting. Label: PROVED (relative to §3 inputs including Heath-Brown's quadratic large sieve, plus the classical multiplicative large sieve and elementary concentration).
Scope (R2): §§7–10, multiplier support from cycle labels in (2), deliberately supplied second-level inverse coincidences, no product prescribed and no supply claim at arbitrary p.
Review: cross-model Opus, `data/z109/xreview/REVIEW_PATH_OPUS.md` (`78177fb4d` on `212ecf9b6`, including independent 51769 check), `REVIEW_PATH_OPUS2.md` (`1a22108f7` on `0d29441cc` §§7–10, small subset-product checks). Both accept; scope clarifications applied.
Triage: BARRIER-SCOPED
STATUS delta: none

# Near-returns from consecutive fresh maxima

## 1. Integer return map and screen

Fix a prime p in a Mordell hard class, character χ. Use `notes/z99/RECORDS.md` §§1–3 and `notes/z102/RECORD.md` §§1,10–15. A fresh maximum is a strict increase by budget y of the running maximum of `x/n`, maximizing at y, over

    0<x<y,  p∤dxy,  χ(xy)=−1,  n=4dxy−p(x+y)>0.

It is primitive: dividing x,y,n by a common factor and multiplying d by it would preserve the slope at an earlier budget. For a primitive pair payment means `n|d`; its triple is `(dx,dy,pdxy/n)`. Any payment, fresh or not, reduces to a primitive one with no larger endpoints. At a primitive payment

    e=(x+y)/n,    4xy | pe+1,    e≡3 mod 4.

Conversely these conditions with n positive integral give payment with `d=n(pe+1)/(4xy)` if the entries are p-units; see z99 §1 for the forced opposite signs. We only need necessity for the budget exclusions.

For **either** endpoint x define `Z_x` to be the positive inverse of `−p mod 4x` below `4x`. Allow all steps

    x → y = m e − x > 0,    m≥1,    e=Z_x+4x l,    l≥0.          (1)

These supply the required divisibility at x. Exact return `Z_y≡e mod 4y` supplies it also at y. Require primitivity `(x,y)=(x,m)=1` separately (automatic for `m=1` since `(x,e)=1`); otherwise the two endpoint tests only imply divisibility by `4 lcm(x,y)`. The least continuation uses `l=0`, `y=−x mod Z_x` in `(0,Z_x)`.

On two consecutive steps `x→y→z` with `m=1,l=0` the return error is integral:

    h=(z−x)/4=(Z_y−Z_x)/4,    gcd(h,y)=gcd((p Z_x+1)/(4x), y).

Indeed `x A+ph=(p Z_y+1)/4` for `A=(p Z_x+1)/(4x)`, and `gcd(px,y)=1` (steps here use p-unit endpoints). Thus a small two-step error detects a near-return but only `y|h` pays this edge. The question is whether recurrence, even from many actual fresh maxima, can force an exact return or a different payment.

`FRONTIER.md` §§2–4: all comparisons are at fixed p. There is no lower-tail estimate, averaging transfer, signed reflection, relaxation or coset-cover argument. Moduli and the entire graph move with the input; the construction of bad prefixes deliberately uses B1. B2 remains even after one divisor comes free (§2). The family does not program any target payment.

|Screen, `data/z58/screens`|Check|
|---|---|
|F1 odd squares|No negative unit Jacobi symbol; alternating signs use prime reciprocity.|
|F2 numerator 8|Uses the step `4x`, the congruence modulo 8 at even vertices and a charge-4 obstruction; no inference for 8/131, 8/241 or C-even (★).|
|F3 composite zeros|No transfer to 4545; primitivity and the sign tests here are in the prime setting.|
|F4 line zeros|The exit is Type I, not (★), and the traps are budget exclusions, not a prediction of zeros of any of the listed lines.|

## 2. A complementary exit at 51769

On `v→x→y` with `m=1,l=0`, **v divides `px+1`** by the incoming step. Put `e=Z_x=x+y`. Try multiplying v by the outgoing label e, or more generally by a positive t:

    t | (px+1)/v,       k=vt≡−p mod 4x.                       (2)

Then `u=(px+1)/k, d=(p+k)/(4x)` give `4dxu−p(x+u)=1`, hence a genuine triple `(dx,du,pdxu)`. This can jump outside the visited vertices and the original budget. For `t=e` the second check is just `v e²≡1 mod 4x`. No assertion that the first check follows from the second.

At `p=51769` the least continuation from 1 runs `1,2,5,6,17,38,73,6,…`. The simple cycle has outgoing labels `23,55,111,79`, errors `8,14,−8,−14`; two edges have opposite signs, none pays by return. But at **`73→6→17`**, `t=e=23` divides `(6p+1)/73=4255`, and `k=1679≡−p mod 24` gives `u=185,d=2227`. Both edges here have **same** signs at their ends, unlike the alternating family below. Test (2) is the classical charge-one Type I test at x restricted to `v|k`, not a new identity: without this restriction even `k=23` works at 6 (`data/z109/xreview/rev_path_51769.py`). The cycle exit is a different solution from the only paid fresh maximum through budget 185, `(89,169,222,6)` in `(x,y,d,n)` order, which uses label 43 with `m=6` and is missed by least continuation at either end. Neither the cycle nor its exit needs a repeated unpaid fresh label. The complete fresh path on this input was checked in `notes/z108/RECORD.md` §§5,8; not needed here.

Replay (one elementary Python engine, no packages):

```
(ulimit -v 900000; timeout 12 uv run --offline --no-project python -B scripts/z109_path.py)
```

This also scans every `x<y≤185` with opposite signs at the least lift, which maximizes the slope there, and checks both reciprocals exactly.

## 3. Long traps — statement

**Theorem.** Fix `0<ε<1/3`. Infinitely many primes `p≡1 mod 840` of least nonresidue 73 have a budget `Y≍log p` with all the following properties:

* No Type I payment anywhere at reduced endpoint budgets ≤Y, and no Type II with **both** coprime endpoints ≤Y in the convention of z102 §12.
* There are `≫Y^ε` consecutive unpaid fresh maxima `(a_i,b_i,d_i,4)`. From each `b_i` there is no step (1) through Y. From the `a_i` there is a **single common simple cycle**, alternating between these vertices and an equally large set of other vertices. Its cyclic order need not be the fresh order. Every cycle vertex has exactly one continuation through Y even allowing **all** `m,l` of (1). Each uses `m=1,l=0`, all cycle labels are distinct and every edge joins opposite signs.
* At every position, `0<|h|≪Y^{1/2+ε}` although all vertices are `≍Y`. No position permits (2) with **any** `t≤√Y` or `t=e^j, 1≤j≤Y^{1/5}`, even if the new endpoint is allowed to be arbitrarily large.

Inputs: z99 §3's sterile point π (z86 `WILD` §4 construction relative to ET Prop. 1.9 and z80 `R17_WALK` with its dependencies), Green–Tao–Ziegler finite-complexity linear equations in primes (as in `notes/z100/MULTIPLE.md` §7, using the theorem itself), Heath-Brown's quadratic large sieve for odd squarefree variables, quadratic reciprocity, Linnik and PNT. The proof adapts z102 §§11–13's CRT and Type II exclusions; the issue is to impose a cycle on the same vertices as the fresh maxima. Selection is before the prime is chosen.

## 4. The rows and the budget proof

Take Y a large integer. Select triples of distinct primes across the whole list,

    .649Y<a<.650Y,   .680Y<b<.681Y,    b=8r−5a,
    a≡5 mod 8,       r≡1 mod 4.                                  (3)

Thus `.490Y<r<.492Y`, `b≡7 mod 8`. Require a,b strictly increasing together. Also choose a cyclic permutation i↦j of the triples with no fixed point. Put `S=a+b`. At each a,b prescribe `p S≡−4` modulo that prime. At each `r_i` prescribe `p a_j≡−1 mod r_i`. These are unit classes. Elsewhere take `p≡π mod 4M²` with `M=lcm(1,…,Y)` divided by all selected primes (all exceed √Y). The remaining modulus includes the lcm through `.48Y`. In particular `p≡1 mod 840`, the least nonresidue is 73 for large p, and `log p≍Y` by PNT and Linnik: p is 1 modulo all the unedited small primes other than 73 and the full modulus has log `O(Y)`.

The prescribed **least** labels are

    Z_a=2a+S/4=a+2r,    Z_b=2b+S/4,    Z_{2r_i}=Z_{r_i}=2r_i+a_j.

Indeed the first two are 3 mod 4 (`S/4=2r−a≡1 mod 4`), the last is 7 mod 8 and smaller than `4r_i`; all have the required residues. Each label exceeds Y, and adding four times its endpoint exceeds `2Y`. Thus (1) through Y forces `m=1,l=0` here. At b, `b+S/4>Y`, and at r, `r+a_j>Y`. At a and 2r the only steps are `a_i→2r_i→a_j`. No two-step return occurs in a cycle of length greater than two. In particular any primitive payment using a selected prime is impossible: its endpoint must be one of a,b,r,2r, and both directions with the same label would have to be available. If neither endpoint uses a selected prime, the polynomial-triple contradiction through π in z99 §3 applies (`4xy|4M²`). This proves the Type I exclusion.

The actual rows `(a,b,d,4)` have `d=(p S/4+1)/(ab)≡2 mod 4`, a positive p-unit below p. Their signs are opposite since `χ(ab)=(−4/a)(−4/b)(b/a)(a/b)=−1`. For the fresh assertion, up to the largest selected b consider any maximizing fresh row with `x/n≥min_i a_i/4`. It must have `n≤4` since `4·.681/.649<5`; by z102 §1 and nonpayment it has `n=4`. Its coprime endpoints are odd with sum divisible by 4, both in `[.649Y,.681Y]`. A selected prime in an endpoint must be a or b itself, and forces its exact partner by `p(x+y)≡−4` there and the interval length. Otherwise at least one endpoint avoids 73, and p acts as 1 modulo it. At x this forces `x|y+4`, impossible; at y it forces `y=x+4`, contradicting the sum modulo 4. Thus only the selected rows can cross this threshold or increase above it. Their strict order in a,b proves that they really are consecutive fresh maxima.

To alternate signs on the cycle, note

    χ(a_i)=−(r_i/a_i),    χ(2r_i)=(r_i/a_j).

It suffices to keep the diagonal and successor symbols all equal to one common sign σ. For (2), a vertex x=a has even predecessor so cannot pass the congruence. At `x=2r_i` it requires

    a_i t a_j ≡ 1 mod r_i.                                      (4)

These are the constraints to enforce in building the cycle.

## 5. Selecting many ordered rows without Type II conflicts

A Type II test with reduced endpoints A,B through Y needs `k|A+B, 4AB|p+k, (A,B)=1, k>0` (z102 §12). If neither endpoint uses a selected prime it is excluded by π, via the polynomial triple in that section. Otherwise orient a relevant endpoint as A. We first prevent **all** tests using a or b, so only A equal to r or 2r needs separate attention later.

There are `≫Y²/log³ Y` triples (3) by the finite-complexity prime theorem on the fixed open region in the two free variables `a=8u+5,r=4v+1`. The forms are pairwise nonparallel; oddness is built in, and at odd primes one may take `a=r=1` locally except at 3 where `a=1,r=−1` works. Set `δ=ε/8`.

For A=a or b, `k S≡4 mod A`, `1≤k≤2Y`. For fixed A and k this fixes the partner modulo A and hence uniquely in its interval. Delete all triples allowing such a k up to `Y^{1−δ}`; the cost is `O(Y^{2−δ})`.

If B uses no selected prime then `B=73^v B₀` with `B₀|k+1`. For fixed A and `k>√Y` we have `f=(A+B)/k≤2√Y` and `B₀|A+f`. Thus by the divisor bound there are `Y^{1/2+o(1)}` possibilities for B and k per A, including the `≤√Y` small k when counting k only. Delete these partners whether or not B will eventually be unedited. The very same bound applies at A=r or 2r later, with k fixing the successor a uniquely by `k a≡1 mod r`.

Within one triple, the test using A,B=a,b would require `ab|(a−b)²−4f`, strictly between zero and ab for large Y. For A=a or b and `B=m r, m=1,2`, we have `f≤2Y^δ`. At A=a, reducing `f k=A+m r` and `k S≡4` gives `8m r²≡4f mod a`; at A=b it gives `8m r²≡20f mod b`. These delete `O(Y^{1+δ})` triples in total, by at most two roots per fixed A,m,f and the short r interval.

On the surviving triples fix the more frequent σ for `(r/a)`. Partition the (a,b) region into squares of side `Y^{1/2+ε}`. Some square has `≫Y^{1+2ε}/log³Y` such triples. Some diagonal `b−a=constant` in it contains `≫Y^{1/2+ε}/log³Y`. Along it a,b,r all strictly increase, so no selected prime is repeated. For each of its triples and A=a or b there are `O(1)` k in the residue class through `2Y`, hence `O(Y^δ)` possible B via f. Draw an edge to any other triple whose selected prime could occur in such a B (a,b,r or 2r). This uses no information about the eventual successor of that other triple. The graph has average degree `O(Y^δ)`, so by the independent-set bound we can retain exactly

    N=⌊Y^{1/2+3ε/4}⌋

triples with no such conflicts. All deletions remain valid after further thinning, because the case of B avoiding the final selected primes was handled independently.

## 6. Closing the cycle without creating an exit

Use directed edges `i→j, i≠j`, whenever `(r_i/a_j)=σ`. Every two subsets of indices each of size `≫N` have edge density `1/2+o(1)` between them, even if they overlap. Indeed for either subset I of sources, Heath-Brown gives `Σ_j |Σ_{i∈I}(r_i/a_j)|² ≪ Y^{1+o(1)}|I|`. This bounds the bilinear symbol sum by `≪ Y^{1/2+o(1)} N` after Cauchy–Schwarz, since both prime lists have distinct entries `≤Y`. Loops cost `O(N)`.

Make the following deletions costing `o(N²)` edges in total:

* For (4), per source i remove the possible j for `t≤√Y` (at most one per t), and for `t=(2r_i+a_j)^l` with `1≤l≤Y^{1/5}` (at most `l+1` roots per l).
* For Type II at `A=m r_i, m=1,2`, put `β=1/2+ε/2`. Remove j allowing `k a_j≡1 mod r_i` with `k≤Y^β`, or allowing B with no selected prime as counted in §5. This costs `O(Y^β+Y^{1/2+o(1)})` per source.
* Now `f≤2Y^{1−β}`. For `B=m′ r_j, m′=1,2`, a necessary condition is `r_i | m′ a_j r_j−f`. For fixed j,m′,f this positive integer is `O(Y²)` and has only boundedly many prime factors in the r interval. Delete these `O(N Y^{1−β})` edges as well. A second occurrence of `r_i` itself is excluded by coprimality.

It remains to prevent a test with `B=m′ r_l` at a third retained index l. Each edge has `O(1)` possible k and hence `O(Y^{1−β})` possibilities for B, each identifying at most one l. Mark the resulting forbidden triples `(i,j,l)`. Also mark coincidences among the labels `a_i+2r_i` and `2r_i+a_j`. The former are strictly increasing. An edge label cannot equal a former label at one of its own two indices, and at most one other index can supply that value. Two edge labels sharing a source or a target cannot agree unless identical edges. Reverse edges will not be used together. For two remaining edges with equal label, any three free indices determine the fourth; with one shared index, two free indices determine the third by strict monotonicity of the lists (in the chain `2r_i+a_j=2r_j+a_l` fix i,j). Thus there are `O(N²)` label conflicts on triples and `O(N³)` on quadruples.

Take a uniform subset of `M₁=⌊Y^ε⌋` indices. The expected number of surviving conflicts is

    ≪ M₁³ Y^{1−β}/N + M₁⁴/N = o(M₁²).

Before sampling, all but `o(N)` indices have outdegree at least `N/3` by the subset density and the edge deletion bound. In the sample all but `o(M₁)` have outdegree at least `M₁/4` with probability tending to one (conditional on membership the neighbor count has hypergeometric variance `O(M₁)`; use Chebyshev and Markov). Choose both properties simultaneously, and delete an implicated directed edge for each surviving conflict. Only `o(M₁)` vertices now have outdegree below `M₁/5`; discard those vertices. The remainder has minimum outdegree at least `M₁/6`, hence a simple directed cycle of at least that length by looking at the last vertex of a longest simple directed path. Keep only the indices on this cycle.

This proves all selection claims. By `8r=5a+b`, each two-step error is one quarter of a nonzero difference between a's or between doubled r's varying in intervals of length `O(Y^{1/2+ε})`, giving the asserted bound. ∎

**Decision.** Exact recurrence of the orbit, even with uniformly small relative two-step errors and actual fresh sources, need not activate any return in the entire initial budget. The complementary jump in §2 can use more budget and solves the test input, but its stated multiplier ranges also fail simultaneously on the constructed cycle. Outside these ranges the remaining test in (2) is a divisor class of `(px+1)/v`. Nothing here prevents a payment later on the full path or a Type II exit using larger reduced endpoints.

## 7. R2: force a jump with no multiplier chosen

Use (2) at `v→x→y`. Call a visited prime label L **funded** at x if `L|(px+1)/v`. A way to recognize one when `x≡2 mod 4`, `x<L`, `L≡3 mod 4`, `p≡1 mod 4` and `L∤v` is a second inverse coincidence

    Z_L=3L+x.                                                        (5)

Indeed `3L+x≡3 mod 4`, so this is equivalent to `px≡−1 mod L`. At 51769 the outgoing prime label 23 is funded this way (`Z_23=75`). We now use **other** positions of the orbit.

**Pointwise criterion (standard Fourier subset-product estimate).** Suppose `x=2r` with r an odd prime, `v≡1 mod 8`, `p≡1 mod 8`, `r∤pv`. Suppose K distinct funded primes L, all `7 mod 8` and prime to r, satisfy

    |Σ_L χ′(L)| ≤ K/2     for every nonprincipal character χ′ modulo r,
    2(r−1)(3/4)^{K/2} ≤ 1/2.                                      (6)

Then at least `2^K/(4(r−1))` different squarefree products t of the labels give (2). In fact odd subset products cover **every** nonzero residue modulo r with at least this multiplicity. On `F_r^× × {±1}` the uniformly random subset product of `(L,−1)` has Fourier coefficients `∏_L [(1±χ′(L))/2]`. For nonprincipal χ′ their absolute values are at most `(3/4)^{K/2}` by applying AM–GM to the squared absolute values; the parity-only coefficient is zero. Fourier inversion gives the count. Use residue `−p/v` at r and odd parity: `vt≡7≡−p mod 8`. This is the entire `4x` test. Distinct primes account for the simultaneous divisibility budget, not just for subgroup generation.

**Theorem (R2).** For infinitely many primes as in §3, with `Y≍log p`, one can have the Type I and Type II exclusions of §3, `≫Y^{1/20}` consecutive fresh rows with one simple forced alternating-sign cycle as there, distinct labels, errors `0<|h|≪Y^{4/5}`, and the same exclusion of the small and own-power jumps of §3. Yet at `≫Y^{1/20}/log Y` different positions simultaneously, (2) pays with products of prime labels from **elsewhere on the cycle**. At each such pivot x:

* A separate bank of `K=⌈1000 log Y⌉` other labels satisfies (5)–(6). Each odd subset product in the right residue class works. No multiplier t or successful class representative is prescribed in choosing this bank.
* Even if t can be **any positive integer supported on the prime divisors of all the cycle labels**, every success in (2) uses `≫log Y` **distinct primes from that pivot's own bank**. Thus `log t=Θ(log²Y)` at every supported success, and `u=(px+1)/(vt)=p^{1−o(1)}`. This includes arbitrary powers, combinations with cancellation giving integral t, and arbitrary selection of individual factors. It is not a bound for unrestricted multipliers.

Here and below logarithms are natural. The theorem supplies coincidences by CRT, not a way to force them at a prescribed prime. Unlike prescribing the target solution, the same paid inventory will cover every possible nonzero target residue at r **before the successor fixing that target is selected**. The initial budget remains sterile. The family changes the cycle-length exponent in §3; it does not assert the additional exits on every cycle constructed there.

## 8. Pricing the other labels

Use §§4–6 with `ε=3/10`, replacing the congruence classes of (3) by

    a≡1 mod 8,     r≡3 mod 4,     a≡r≡1 mod 73,
    L=a+2r also prime.                                               (7)

The extra linear form is nonparallel to the other three. For every odd prime except 73 choose locally `a=r=1` except at 3 where `a=1,r=−1`; at 73 the prescribed residues work. All four forms are odd. Thus the same prime theorem gives `≫Y²/log⁴Y` triples. The checks needed in §4 still hold: `S/4≡1 mod 4`, `b≡3 mod 8` (still 3 mod 4), `2r+a′≡7 mod 8`, and the two sign formulas become `χ(a_i)=(r_i/a_i)`, `χ(2r_i)=−(r_i/a_j)` by reciprocity. Hence the common symbol σ still works. All square, diagonal and conflict counts of §§5–6 apply, using the extra log loss in the initial count. We obtain `N=⌊Y^{29/40}⌋` triples. Stop at the directed graph and forbidden tuples of §6, before sampling. The possible successors of i are j; the corresponding portion of the orbit is `v=a_i → x=2r_i → y=a_j`.

We will designate disjoint sets of K other retained triples per pivot i, using their prime labels L in (7). **Before choosing successors**, require `px≡−1 mod L` and `px≢−1 mod L²` at those primes (choose any such lift). At all other primes in `(Y,2Y]` take p equal to 1 locally. This extra data is compatible with every later choice of edges and retained triples containing the banks and pivots, because the funded primes are distinct and larger than Y. In addition to this data use precisely §4's classes on the primes through Y once the cycle is chosen. The log of the modulus is still `O(Y)` by PNT, and still `≫Y` already on the untouched primes through `.48Y`. As in §4, `p−1` is divisible by their product apart from 73, so `log p≍Y` for a Linnik choice. No primes in short intervals, no uniform prime-tuple hypothesis for a growing list of forms.

**Complete price bound.** Every cycle label is in `(1.62Y,1.64Y)`, is odd and is 3 modulo 73. None is divisible by a selected a,b or r: the only possible odd proper multiplier would be 3 at r and even that is too small there. At a selected pivot x, a prime funded to a different pivot `x′` cannot divide `px+1` since `0<|x−x′|<L`. All other primes of the labels outside the pivot's bank act as if `p=1` for the purpose of divisibility of `px+1` (apart from those other banks just excluded). Indeed primes above Y with `p≡1` exceed `x+1`. For any label prime `ℓ≤Y` the untouched `M²` of §4 includes `ℓ^{2⌊log Y/log ℓ⌋}`. Since `x+1<Y`, this is strictly higher precision than `v_ℓ(x+1)`, hence `v_ℓ(px+1)=v_ℓ(x+1)`. It follows that every supported t in (2) is of the form

    t=t₀ ∏_{L∈J} L,       t₀ | x+1,       J a subset of the pivot's own K labels.      (8)

The exponent bound one is exactly why the lift modulo L² was specified. We only need necessity for general t; for `t₀=1` the divisibility in (2) always holds because the bank primes exceed v.

## 9. Constructing the banks and the long cycle together

**Many usable pivots, before any successor.** Write `L_s=a_s+2r_s` for the N distinct primes of the diagonal. The classical multiplicative large sieve for primitive characters, at moduli `≤Y` and coefficient length `≤4Y²`, gives

    Σ_i Σ_{χ′≠1 mod r_i} |Σ_s χ′(L_s)|⁴ ≪ Y² N².

Indeed use coefficients counting ordered pairs with product `L_s L_t`; their squared norm is `≤2N²` by unique factorization, and the moduli are distinct primes. Only `O(Y²/N²)` indices can have even one absolute character sum above `N/4`.

**Connecting random indices.** In the §6 graph for (7) the deterministic deletions before the forbidden tuples cost `O(N Y^{.65+o(1)})` edges: `β=.65`. All but `O(Y^{.65+o(1)})` vertices have outdegree at least `N/3`. Also for each such i all but `O(Y^{.65+o(1)})` vertices j have at least `N/10` connectors c with `i→c→j`. For this quantitative form, given any set of `≥N/3` source vertices, the sum over targets j of the squared symbol sums from that set is `≪ Y^{1+o(1)} N` by the quadratic large sieve. Thus deviations above `N/20` cost `O(Y^{1+o(1)}/N)` targets; losing more than `N/40` edges per target to deterministic deletions costs `O(Y^{.65+o(1)})` more. This gives the connector assertion by taking the out-neighbors of i. For outdegrees use the transposed estimate with the full target set (reciprocity since all a are 1 mod 4). Loops cost at most one per vertex.

Take `m=⌊Y^{1/20}⌋` independently and uniformly sampled ordered indices from the N, cyclically. In consecutive disjoint blocks of `K+1` samples, designate the first as pivot and the next K as its bank; leave any final incomplete block unassigned. With probability `1−o(1)`:

1. The indices are all distinct, every pivot passes the `N/4` bound, and every successive pair has `≥N/10` connectors. This uses `m²/N=o(1)`, `m Y²/N³=o(1)` and `m Y^{.65+o(1)}/N=Y^{−.025+o(1)}`.
2. Every bank satisfies (6). Conditional on its pivot alone passing the bound, each nonprincipal character has sample mean with expectation of magnitude `≤1/4`. The probability of absolute sample mean above `1/2` is `≤4 exp(−K/64)` by Hoeffding on the two coordinates in `[−1,1]`, using deviation `1/(4√2)`. Union over at most `mY` tests suffices; the other inequality in (6) holds by choice of K. Here one fixes the pivot index with the stated bound and estimates over its K other independent draws, before conditioning on distinctness or good connectors.

Insert between each successive pair one independent uniformly chosen connector from its available set (expose all samples first; abort if the connector counts fail). This gives a directed cycle once collisions and forbidden tuples are avoided. Indeed the probability of prescribed values at any d distinct positions in the interleaved list and proceeding past the connector counts is at most `(10/N)^d`: sample positions are independent uniforms and, conditional on them, each connector costs at most `10/N`. Thus the chance of any collision, any forbidden triple or any forbidden quadruple of §6 is

    ≪ m²/N + m³ Y^{.35}/N + m⁴/N = o(1).

Here `.35=1−β`. Reverse edges are not used in a simple cycle of this length. This proves that label distinctness, the full Type II exclusions and all the deterministic edge tests survive without deleting any designated bank member.

**Defeat every short product at once.** For a pivot x corresponding to sampled i, its successor in triple indices is the random connector c immediately after it. By (4), for each proposed t the necessary congruence `a_i t a_c≡1 mod r_i` specifies at most one c, since the a interval is shorter than `r_i`. Conditional on the original samples the list (8) with `|J|≤⌊.01 log Y⌋` has size

    ≤ τ(x+1) Σ_{j≤.01 log Y} binom(K,j) ≤ Y^{.14+o(1)}

by the divisor bound and `binom(K,j)≤(exp(1)K/j)^j`. The list is independent of c: it uses the assigned bank and allows every divisor of `x+1` regardless of support. In particular the outgoing label `2r_i+a_c` can change with c, but the prime assignments above Y were fixed before c was chosen and §8 already accounts for all its possible contributions. The probability of any short hit at any designated pivot is at most `10m Y^{.14+o(1)}/N=o(1)`. Keep a realization passing all tests, finish the CRT as in §8, and apply §7 to each bank. This proves the theorem, including simultaneous length and growth: `log(vt)=Θ(log²Y)=o(log p)` by (8) and the short-hit exclusion, and `u=(px+1)/(vt)`. In particular `x<u<p` and `d=(p+vt)/(4x)<p` eventually. These solutions are distinct even up to permutation: the ratio of the two p-free slots recovers the reduced pair `x,u`, hence the pivot and its multiplier. ∎

## 10. Comparison and limit

In the second moving-anchor notation of `notes/z109/ANCHOR.md` §§1–2 (comparison at `cf6acbcd0`, not a proof input), the output has `h=x+u`, paid legs x,u and inventory `(ph+1)/4=dxu`. It is not an integer ratio since `gcd(x,u)=1` by the charge-one equation and both grow. No donor-charge representation is assumed. The long jump has a particularly high price relative to small initial windows: for **any** positive integer l with `V=(p+l)/2` integral,

    gcd(u,V) | l x−1,     u/gcd(u,V) ≥ u/(l x−1),

because `u|px+1`. Thus for `l=p^{o(1)}` the uncovered part on that leg alone is `p^{1−o(1)}`. The construction gets the full complementary slot u by division after paying for k, not by bounding that uncovered part.

The §1 screens apply; the parity adjustment in (7) is essential for the full modulus `8r_i`. There is no claim of funding (5) on arbitrary inputs or of an unconditional full-path hit. The new positive step is from multiple actual inverse coincidences with no selected multiplier to many paid jumps, with a matching order of growth for the minimum number of label primes on this family.
