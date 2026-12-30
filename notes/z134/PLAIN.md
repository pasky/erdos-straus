# PLAIN — prescribing which carries actually pay

## §0

Result: For any set S of `K≤T^(1/7)` different carries in `[T,2T]`, one can make the set of Type II solutions of carry d either empty or of size exactly `2^{b_d}` (any `b_d≥1`), independently for each `d∈S`, while each selected carry has arbitrarily many inverse pairs of the required negative character. In the nonempty case we also prescribe the gcd of the two p-slots after removing p. At a selected prime carry the signed count can exceed the prescribed count by a factor `2^⌊T^(1/3)⌋`.

The lift obstruction itself needs no sieve: for any prime `p≡1 mod 4`, any miss (1) with `(d−1)(d−2)/4<A,B<p` admits no solution by positive lifts of A and B modulo p (§1). The contribution of §§2–4 is coexistence with exact counts and sign supply. There we also exclude further solutions by negating or inverting the **F-classes** (`F=4A−1`) modulo p, not by negating the A-classes.

Label: PROVED (§§1–4, elementary, quadratic reciprocity, Dirichlet, Mertens, divisor bound and Bombieri–Vinogradov, using the bin sieve of [z132 FORCE §4.2](../z132/FORCE.md)). §5: fixed-p upper bound `U−4` PROVED elementary; sharpness and prefix extension CONDITIONAL on affine Dickson, computer-assisted (one short Python check inline).

Scope: Infinitely many soluble primes per sufficiently large T and fixed data, not a prime-uniform construction of a solution. No count is prescribed outside S, including on the carry of the independently planted ★. We do **not** fill or rule out an initial interval of arbitrary length unconditionally. No proof of ES. No priority claim.

Review: Cross-lab Claude Opus [ACCEPT-WITH-FIXES](../../data/z134/xreview/REVIEW_PLAIN_OPUS.md) (`9bc9936fa` on `2585d112f..632e994d8`). Hand audit of §§1,3–5 including §2 conclusions; BV/Cauchy checked against FORCE, not re-derived. Replayed §5 inline check and independently tested the bit-zero choice through `d≤2·10^5` (remaining reduced cases same engine only); checked §1 at `d=422`, §5 Proposition on 765 primes below `3·10^5`, and two §3 toy plants at `d=12` with prime cofactor. No numerical sieve, full precedent audit, §6 screen audit or Lean. Post-review edits not re-audited.

Triage: BARRIER-SCOPED (merge lifts with z133 LOOP §6); NULL/DATA for §5’s fixed-p proposition.

STATUS delta: none.

## 1. The target, and how far changing representatives can go

Fix a prime `p≡1 mod 4` in this section. At a **carry** d take unordered pairs of positive integers

    F F′ = N_d := 1+4pd,       F=4A−1,   F′=4B−1,   (F/p)=−1.          (1)

The sign is the same at both ends; here and below it means the Legendre symbol, **not** a negative denominator. The test for payment is

    d | A²   ⇔   F ≡ −1 mod M_d,       M_d=4R_d,   R_d=∏_{ℓ^v∥d} ℓ^⌈v/2⌉.   (2)

The other end then passes too: `N_d≡1 mod M_d`. This is [z133 CRUX §1](../z133/CRUX.md) (its **F** is our **d**); see also [z84 GEOM_LATTICE §2](../z84/GEOM_LATTICE.md). Indeed `FB=A+pd` and `(F,d)=1`, so `d|A²` iff `d|AB`; the actual triple is

    AB/d,   pA,   pB.                                                (3)

Conversely every Type II triple gives such a pair and passes: write `x,pA,pB`; then `x(A+B)=(4x−p)AB` with `(4x−p,x)=1`, so `d=AB/x` is integral and (1) follows. Each prime dividing A has Jacobi symbol +1 modulo F, by reciprocity and the supplement at two. Thus `(d/F)=1` by (2), and `(F/p)=(p/F)=(−d/F)=−1`. This gives the sign requirement even for composite F. A Type I triple cannot contain `pA` since it would require `p|4A−1`.

A hit at any d suffices. My attempted shortcut was to use the abundance of actual inverse pairs (1) and choose positive representatives of the two modular classes *after* obtaining the sign. Here is a sharp limit on that step. Compare [z133 LOOP §6](../z133/LOOP.md), which already isolates arbitrarily many empty slots at carry four.

**Lemma.** Suppose `A,B<p`. A solution with p-slots `p(A+ip),p(B+jp)` for integers `i,j≥0` has `ij=0`: the smaller of the two reduced p-slots is at most `(p+3)/6`, since `x≥(p+3)/4` implies `1/(A+ip)+1/(B+jp)≥12/(p+3)`. With `i=0`, the necessary and sufficient test is `d+jF|A²`. If `j>0` and `j≠d` this requires

    A ≤ (d−1)(d−2)/4.                                               (4)

If `j=d`, it requires exactly `4d|A`, so the original pair already pays.

Indeed (1) just changes d to `d+jF`. From `d+jF | A²` we get `d+jF | (d−j)²` by reducing `4jA`. For `j>d`, the inequality `d+jF≤A²` gives `j<A`, but then `(j−d)²<jF`. For `0<j<d`, `4jA≤(d−j)(d−j−1)`, proving (4). The same proof applies with the ends reversed. In fact keeping even one of the slots `pA,pB` forces the other modulo p by (1).

**Sharpness on misses.** Take any `d≡2 mod 420`, `d>2`, `A=(d−1)(d−2)/4`, `F=d²−3d+1`. Then `(F,840d)=1`. Take arbitrarily large primes `p≡1 mod 840`, `4pd≡−1 mod F` by Dirichlet. Here `F>d`, so `B=(A+pd)/F<p` for large p. The sign follows from `d+F=(d−1)²` by reciprocity. We have `d∤A²` since `(d,A)|2` and `d>4`, but `d+F|A²`: the first positive lift pays at equality in (4).

## 2. Simultaneous separation

**Theorem.** For every sufficiently large integer T choose any `K≥1` distinct integers `d∈[T,2T]` forming a set S with `K≤T^(1/7)`. At each d fix independently

* a bit `ε_d` and an integer `b_d≥1`;
* if `ε_d=1`, any integer `G_d|d` with `d|G_d²`.

Fix any lower bound `H≥1` on the least nonresidue and the labels. There are infinitely many primes `p≡1 mod 840` satisfying ★, with least nonresidue above H and all the following properties simultaneously:

1. At every selected d there are at least `2^{b_d+J_d}` pairs (1), with `J_d=⌊(log T)^.1⌋` or, for d prime, `J_d=⌊T^(1/3)⌋`. They include at least `J_d+1` different residues F modulo the actual modulus `M_d` (allow both orientations). **Every** pair (1) there has `max(H,d²)<A,B<p`, including pairs not supplied by the construction.
2. There are **exactly** `ε_d 2^{b_d}` unordered Type II triples of carry d. Each has `(A,B)=G_d` if the bit is one. All their p-slots are distinct even across d, and they have distinct p-free slots.
3. Starting from any of the pairs in item 1, allowing **all** positive lifts modulo p of both A and B gives no further hits. Even retaining just the class of **one** of `F,F′` modulo p up to sign and inversion as a Type II label gives no further hit. Negating the A-class instead is not covered: `4(−A)−1≠−F mod p`. Type I cannot use a p-slot with any of the retained F-classes since they are nonzero.
4. On each carry there is a prime `q>p^{1/(100001K)}` with `(q/p)=−1` dividing one of the two labels of **every** pair (1) on that carry. Retaining even a factor q of either label at a different carry forces that carry above `p^{1/(100001K)}`. This last assertion concerns actual divisibility, not a comparison of classes modulo p.

All parameters precede p. In particular the block may be consecutive. For `G_d=d` these are ★ hits at `C_star=d` (in the notation `p=4C_star αβ−α−β`). For `G_d<d` they are not ★ triples: a ★ triple has reduced p-slots `C_star α,C_star β` with gcd `C_star`, since a common prime of α and β would divide p and `α,β<p`. This choice is available at every non-squarefree d. The same proof works for `K≤T^θ` with any fixed `θ<1/6`, or `θ<1/3` if all d are squarefree and one uses just the smaller J throughout.

**Distinctions.** Carry d orders the *products* in (1), not either label, the seven periods or the determinant `(rs−1)/q` of [z111 MIRROR §18](../z111/MIRROR.md). Compare the prescribed initial determinant obstruction in [z126 WILD §§1,6–9](../z126/WILD.md), [z133 CONTRARY §§5–7](../z133/CONTRARY.md) (remote divisors of `ap+b` under Dickson; unconditional two-sided rough support in its sieve), and the least-period and HJ obstructions in [z79 WILD_ES §§8–9](../z79/WILD_ES.md). For sign, inversion and factor preservation at one example see [z98 SEVENTEEN §19](../z98/SEVENTEEN.md), `p=2521`. The variable-dimension sieve and independent switches have close precedents [z116 REMDESC §§22.1–4](../z116/REMDESC.md) (minimum caps on forced residual numerators) and [z132 FORCE §4.2](../z132/FORCE.md); we adapt their sieve with one whole rough divisor and its complement. Neither the sign nor the slot test is new. The point here is exact programming of positive counts **after testing the entire divisor sets**, including splittings of the still-uncontrolled rough parts on *both* sides, with unbounded sign supply on the very same carries. The sieve step concerns selected counterexamples to a method, not a typical-input estimate used to infer a solution at a prescribed prime.

## 3. Putting the signs and counts into one progression

Suppress d subscripts, put `m=4d+1`, `M=4R`, `J=J_d`. First, among `a|m` **none** is −1 mod M and only `1,m` are 1 mod M. Indeed `m≡1 mod M`, so both complementary divisors would be in the same class. The product of two integers at least `M−1` exceeds m since `M≥4√d`.

Choose one unit class r modulo `16d` with

    r≡3 mod 4,     (d/r)=1.                                         (5)

The symbol here is Jacobi for odd positive representatives. It depends only on r modulo M: odd primes use reciprocity and for even d we have `8|M`. For bit zero choose r so `ar` is never −1 mod M for any `a|m`. At least `φ(M)/4` classes modulo M satisfy (5), since the class of −1 does and the conditions fix two character values; `τ(m)=T^o(1)` and `φ(M)≥T^(1/2−o(1))`. Lift to `16d`, which has the same prime support. For bit one take

    r = 8d−1  if G=d,        r = 4G−1  if G<d.

Both are −1 mod M by `R|G`. In particular (5) holds.

Now choose a unit class h modulo M such that `h≡1 mod 4`, `(d/h)=1`, and

    h^i ≠ 1,      a r^e h^i ≠ −1 mod M
    (1≤i≤J, a|m, e=0,1).                                           (6)

The congruence convention applies to both tests. At least `φ(M)/4` units meet the two character conditions. Each equation `h^i=c` on units has at most `i^{ω(M)+1}` solutions by CRT and the cyclic structure at odd primes (at most two cyclic factors at 2). For the smaller J this costs at most `T^(.1+o(1))` even summed over i and all the tests, since `ω(M)≤(1+o(1))log T/log log T` by the factorial bound. At prime d, the kernel size is at most `2i` on `M=4d`; the cost is `T^(2/3+o(1))` versus `φ(M)≫T`. This proves existence in both cases.

Fix `Z>100(H+T²+K+840)` sufficiently large. At each d select distinct primes above Z, all choices also disjoint across d, by Dirichlet:

* one prime in class r modulo `16d`;
* `b−1` primes in class 1 modulo `16d`;
* J primes in class h modulo M.

Write C for m times their product. Prescribe p in one reduced progression modulo W so `N_d=C Q_d` with `Q_d` coprime to W for all d:

* At every prime `q≤Z` prescribe `p≡1` to precision exceeding all `v_q(m_d)` and sufficient for `1 mod 840`. Thus `v_q(N_d)=v_q(m_d)`.
* At each selected prime ℓ prescribe `4pd≡−1 mod ℓ` but not modulo `ℓ²`, using one lift. No other `N_{d′}` acquires ℓ since `0<|d−d′|<ℓ`.
* At a fresh prime `f>Z`, `f≡3 mod 4`, impose `p≡−1 mod f`. This affects none of the valuations since `f∤1−4d`, and gives ★ via `α=1,β=(p+1)/f,C_star=(f+1)/4>2T`.

W is the product of those prime powers. At sufficiently large primes p in the progression the least nonresidue exceeds H by reciprocity. At each planted ℓ we have `(ℓ/p)=(−d/ℓ)`; precisely the prime of class r is negative. Thus among divisors L of C we have at least `2^{b+J}` signed choices `L≡3 mod 4`: include the r prime, choose either `1` or m and any subset of the other primes. Their residues include `rh^i` for `0≤i≤J`. For fixed data and sufficiently large p, all these give different unordered pairs since `C²<N_d`.

By (6) the only divisors L of C in class −1 modulo M are the following: **none** with bit zero; with bit one, use the r prime, `1` or m, any subset of the `b−1` primes of class 1 and none of the J primes. There are exactly `2^b` such L. At `F=L`, `A=(F+1)/4`, we have `(A,B)=(A,d)` by `FB=A+pd` and `A<p`. For `G<d`, `A≡G mod d`; hence `(A,B)=G` and neither endpoint is divisible by `4d`, since `(B,d)=(A,d)=G`. For `G=d`, we have `F≡−1+4ds mod 16d` with `s=2,1` respectively for the two choices `1,m`. Since `F′=(1+4pd)/F`, its corresponding parameter is `−1−s mod 4` as `p≡1 mod 4`, again 1 or 2. Thus `(A,B)=d` but again neither is divisible by `4d`. This last precision is needed to prevent the `j=d` lift in §1.

## 4. Excluding all other hits, not just small labels

Let X tend to infinity **after all the choices above**. Write

    z=X^{1/(100000K)},    P={primes q≤z : q∤W},
    V=∏_{q∈P}(1−K/(q−1)),      N=X V/(φ(W) log X).

Sift the primes `X<p≤2X` of the progression so every `Q_d` has all prime factors `>z`. The two bounds we use have absolute constants, with the onset in X allowed to depend on all fixed data:

1. At least `N/3` primes survive.
2. If additionally `u|Q_d` at a specified d, where `u≤X^.51` and all its prime factors exceed z, at most `O(K N/u)` primes survive.

Here are details to track the K loss. These are the bin estimates of FORCE §4.2 and REMDESC §22.2 with the present parameters. In 1 the forbidden density at q is `K/(q−1)` since the K roots `−1/(4d)` are distinct and nonzero. For 2 impose the extra progression modulo u (unique since `(4d,u)=1`; take z larger than all fixed primes), then count **integers**, excluding also p divisible by q. The density is `(K+1)/q`.

In either model, split P into bins `(z^{2^{−i−1}},z^{2^{−i}}]` for `i≥0`, ignoring empty bins. Each sum of local densities is at most `2(K+1)` by Mertens since all primes exceed Z, and each density is at most `1/2`. Use the even Bonferroni upper truncation `U_i` through order `n_i=100(K+i+2)` and lower `L_i` through `n_i−1`. For the independent model with bin survival `P_i≥exp(−4(K+1))`, the expected difference is at most `(2e(K+1)/n_i)^{n_i}` by the elementary symmetric sum bound. The sum of the ratios of these errors to `P_i` is below `1/10`. The upper product and that product minus `Σ_i(U_i−L_i)∏_{j≠i} U_j` bracket the true indicator pointwise by telescoping. By independence their model expectations are within factors `1/2,2` of the survival product. Squarefree moduli w in either expansion obey `w≤z^{Σ 2^(−i)n_i}≤X^.01` with coefficients `O(1+log log X)`.

For 1 the total progression error before this coefficient bound is at most `Σ_w K^{ω(w)} E(Ww)` with E the maximum absolute prime count discrepancy against the logarithmic integral in reduced classes. This is `O_{K,W,D}(X/log^D X)` for each fixed D by Cauchy, Bombieri–Vinogradov for `Σ E(Ww)` and the elementary bound `E(Ww)≪X/φ(w)` in the other factor, since `Σ_w K^{2ω(w)}/φ(w) ≪_K (log X)^{K²}` for squarefree w here. This is negligible as `V` has order `(log z)^{-K}` for fixed W,K. In 2 the interval errors are `≤X^{.01+o(1)}` in total by the divisor bound on `(K+1)^{ω(w)}`; the main upper bound is at most

    2X/(Wu) · V ∏_{q∈P}(1−1/q) ≪ X V/(u φ(W) log z)

by Mertens, giving 2 uniformly.

**Switching at the whole smaller divisor.** Suppose some `F F′=N_d` passes (2). Write `F=L u` with `L|C`, `u|Q_d`, using coprimality. Since the complement passes too, exchange the ends so `u≤√Q_d≤X^.51` for large X. For `u>1` this fixes u modulo M to one of at most `2(J+1)τ(m)` unit classes: use `u≡−1/L mod M`, independently of the size of `2^b`. For each such class c,

    Σ_{1<u≤X^.51, u≡c mod M, all prime factors >z} 1/u ≪ K/φ(M).   (7)

Indeed in each dyadic interval `(U,2U]` starting at `U≥z`, sieve the progression by all primes through `z^.0001` not dividing M. The same upper truncation above with dimension one (put the finitely many small primes below a sufficiently large absolute constant into an exact inclusion-exclusion) costs moduli at most `z^.1` apart from a fixed factor. Mertens bounds the main term by `O(U/(φ(M)log z))`, and the `z^{.1+o(1)}` interval error is negligible for large X. Summing after division by U proves (7).

By 2 and (7), the loss relative to N is

    ≪ K² Σ_{d∈S} (J_d+1) τ(4d+1)/φ(M_d) = o_{T→∞}(1).

Indeed the sum is `≤K T^{−1/2+o(1)}` since at primes the summand is even `≤T^{−2/3+o(1)}`. With squarefree d and the smaller J it is `≤K T^{−1+o(1)}`. Thus the loss is less than `1/6` for T sufficiently large. No estimate for just the distribution of individual prime factors would by itself have removed these composite u.

Now every hit has `u=1` in some orientation and so was counted in §3. Every negative label at a selected d, even in a miss, contains a prime above Z (all smaller primes are positive). Hence both ends exceed `4 max(H,d²)`. By their product they are also `<p/2` for sufficiently large p. This gives item 1 and permits §1 to exclude all further positive lifts: (4) is impossible and `4d|A` or `4d|B` would already require a hit, excluded at all counted hits by §3. Inversion mod p simply exchanges F and F′. In the negated classes, each putative label is `ip−F` or `ip−F′` with `i≡2 mod 4` by reduction modulo 4; both would exceed p. This contradicts the small-slot bound of §1. The two classes are forced by either one since the product is 1 mod p.

A label common to two carries would divide their difference since it is prime to `4p`; thus all the counted p-slots are distinct. At `F=L` the p-free denominator is `pA/F+A²/(dF)`. Its slope `A/F=(1+1/F)/4` differs at different planted F, which are fixed before X. For large X the denominators are distinct. Finally `(Q_d/p)=−1` since `(C/p)=−1` and `(N_d/p)=1`. Thus `Q_d` is nonsquare, and so is `N_d=C Q_d` by coprimality. In particular `A≠B`, and the counted unordered pairs correspond bijectively to the triples via (3). Any negative prime q of that cofactor exceeds `z>p^{1/(100001K)}` for large X. If any new label contains it at carry `d′≠d`, then `q|d′−d`; since `d<q`, we must have `d′≥d+q`. ∎

## 5. A sharp prefix bound (sharpness conditional)

**Proposition (PROVED).** Say d is active if (1) exists. At any prime `p≡1 mod 4`, `p≡±1 mod 5` (in particular every prime in the six Mordell classes) and any integer `U≥6`, if no `d≤U` pays, then **at most `U−4`** of them are active. In particular this is necessary on every such prefix at a counterexample to ES.

Indeed (1) implies `(d/F)=1` since `(p/F)=(−d/F)`. Thus `1,2,3` are inactive: else `F≡−1` modulo `4,8,12` respectively. Moreover:

* At `p≡−1 mod 5`, `5|N₄`. If d=4 is active, F or F′ is divisible by 5. Its residue mod 8 is 7 or 3. In the latter case divide it by 5 and the new divisor is 7 mod 8. Both give (2).
* At `p≡1 mod 5`, `5|N₆`. At d=6 the classes `F≡3 mod 4`, `(6/F)=1` are `19,23 mod 24`. Again, on the side divisible by 5, either payment is immediate or division by 5 pays (`19/5≡23 mod 24`).

These are all cases. For the small real-character tests and the forced 5 at 6 compare [Z62_INVERSE Lemma 2 and Corollary 3](../../Z62_INVERSE.md), [Z59_MSPF §3.6](../../Z59_MSPF.md). We use the **full carry** modulus 8 at 4, not the ★ modulus 16.

**Sharpness and simultaneous switches (CONDITIONAL on qualitative Dickson for affine forms).** For every `U≥6` use §2 with `J=0` (or for sufficiently large d, with J as there taking T=d), using `K=U` for item 4. In this `p≡1 mod 840` construction, bit zero **with activity** is impossible exactly at `1,2,3,6` by the proposition and the check below. Bit one is available at every d, including those four: the explicit r in §3 needs no search. At those four we may instead leave the carry inactive. At every other d both bits are available independently with activity. For sharpness leave `1,2,3,6` inactive and take bit zero everywhere else: this attains `U−4`, with arbitrarily many negative pairs at each active carry and no solution even by the arbitrary lifts. In particular the first active carry is four.

Moreover we can insist at the same primes that no ES solution contains a denominator on any of the three faces

    (p+k)/4,    p(pk+1)/4,    p(k+1)/4      (k≡3 mod 4, 1≤k≤U).      (8)

The face exclusion is in the spirit of CONTRARY §§6–7, here on the simpler all-square prefix. The added issue is making it coexist with the active pairs and positive counts, not a new unconditional face exclusion.

**Small d check (computer-assisted).** With `J=0`, §3 needs only a choice in (5) for bit zero avoiding `ar≡−1 mod M`. Here only `a≡1 mod 4` need be considered. Write `d=s t²` with s squarefree, `M=4st`, and let V₁ be the residues mod M of divisors of `m=4d+1` which are `1 mod 4`. We have enough space if `4|V₁|<φ(M)` (or `2|V₁|<φ(M)` for `s=1`); the bars here indicate cardinality. A possible failure has

    M^.9/3 ≤ φ(M) ≤ 4τ(m) ≤ 16(5d)^.25,
    s^3 t² ≤ s^2.25 d ≤ (48·5^.25 / 4^.9)^5 < 2^22.

For the first inequality in the display multiply the factors `(q−1)/q^.9` below 1 at primes `q=2,3,5` (the product exceeds `1/3`; higher exponents only help). For `τ(m)≤4m^.25` at odd m, bound `(v+1)/q^{v/4}` by its maximum over `v≥0`: attained at `3,2,1,1,1` respectively for `q=3,5,7,11,13` by successive ratios, at zero beyond. The five maxima have product below 4. Direct integer check, author engine, output `4211 [1, 2, 3, 6]`:

```
(ulimit -v 600000; timeout 12s uv run --offline --no-project python -B - <<'PY'
from math import gcd,isqrt
N=2**22
assert 162**3>N and 48**20*5**5<4**18*N**4
bad=[];n=0
for s in range(1,162):
 if any(s%(i*i)==0 for i in range(2,isqrt(s)+1)):continue
 for t in range(1,isqrt(N//s**3)+1):
  n+=1;d=s*t*t;M=4*s*t;m=4*d+1
  phi=sum(gcd(i,M)==1 for i in range(M))
  V1={x%M for j in range(1,isqrt(m)+1) if m%j==0 for x in (j,m//j) if x%4==1}
  if (2 if s==1 else 4)*len(V1)>=phi:bad.append(d)
print(n,sorted(bad))
PY
)
```

**Prime construction.** Repeat §3 without the K limit. Include every `1≤d≤U`, leaving `C=m` only at the carries chosen inactive. For (8) add the forms `p+k, kp+1` with fixed factors `k+1`. They are different in slope-to-constant ratio from one another and from the `N_d`, since `k≡3 mod 4`. Take Z larger than `100(H+U²+840)` and every absolute pair determinant of the affine forms, and include the necessary valuation precisions for `k+1`. Instead of the auxiliary ★ at `f` in §3, take `R_*=4U+1` and a fresh prime `f≡−1 mod 4R_*` above Z and `4U R_*`, larger than every `|j−aR_*|` for the additional and original forms `ap+j`. Prescribe `p≡−R_* mod f`. None of the tested forms vanishes there, and ★ at `α=R_*,β=(p+R_*)/f,C_star=(f+1)/(4R_*)>U` follows for large p. This independent plant avoids any requirement of hitting the first shifts.

Apply Dickson to p and all the forms divided by their specified fixed factors on the progression parameter. They are integral affine with positive slopes, pairwise nonproportional. At primes dividing W they are units by the exact valuations and determinant exclusions. Every remaining prime exceeds the number of forms and divides none of their slopes, so the tuple is admissible. For arbitrarily large simultaneous prime values each `Q_d` is prime, so every pair has a side dividing C. The classification of §3 and the lifting argument of §4 are now exact without a sieve; with `C=m` the side dividing m has positive sign since every prime through Z does.

For (8), every divisor of `(p+k)/4` and `(pk+1)/4` has Jacobi symbol +1 modulo k. Indeed the fixed factor is `(k+1)/4`: its odd prime factors q satisfy `(q/k)=(−k/q)=1`, and if this factor is even then `8|k+1`, giving `(2/k)=1`. The prime cofactor in each case is `1 mod k` as `p≡1 mod k`. Thus for each face the reduced remainder after removing its unit fraction is `k/N` with N respectively `p(p+k)/4,(pk+1)/4,p(k+1)/4`, prime to k and having only positive-Jacobi divisors. A two-term completion would yield `k|a+b` with coprime `a,b` and `ab|N` by reducing the ratio of the two remaining denominators. But then `(ab/k)=(−1/k)=−1`. ∎

## 6. Failure of the proposed shortcut

The missing step is a lower bound of **one** in (2) at some d, or a Type I solution, for the supplied prime p. The obstruction does not rule out using d outside the chosen set, comparing different modular pairs by a rule changing both p-slots, or exploiting a relation across many more carries. In particular the asymptotic sieve fixes T before p and does not allow choosing `T=p^δ`. No average estimate here is used to infer a point at a prescribed prime, and the proof uses actual factors of individual shifts without moving any between them. The sign is necessary, not a substitute for the moving divisor class. Neither near squares nor other hard primes are assumed to have a special factorization in §1.

|Screen|Check|
|---|---|
|F1 odd squares|No negative unit Jacobi symbol, no start (1); no exclusion of mixed solutions.|
|F2 numerator eight|The integral test uses `4A−1` and exactly `4R_d`. It does not impose any extra factor two on the triple; no inference for `8/131`, `8/241` or C-even ★.|
|F3 composite zeros|Primality in §1 and in the progression argument; no claim at 4545 or other composite zeros.|
|F4 restricted primes|No universal claim on any slice at 409, 2521 or 3361. The constructed primes have an independently prescribed ★ elsewhere.|

The only computational input is the small-d check for the Dickson extension.
