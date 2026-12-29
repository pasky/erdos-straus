# HARMONIC — removing repeats of one correction at a terminal debt

## §0

Result: At every sufficiently large prime p in the six Mordell classes the two-drop supply can retain `≥X L^{κ−.0003}` **distinct (terminal debt, correction) pairs**, `κ>.005` as in COSINE §5. The number of distinct debts c is not improved over COSINE §4. The sufficient collision test (6) involves only different corrections with disjoint large prime supports of the labels. The key estimate is a summable `g^{−4/3}` bound for three short divisors in one common unit class (§2).

Label: §§1–3 PROVED relative to [COSINE](COSINE.md) §§1–3 and §5's dyad supply at `590036b7c` and the inputs there, in particular [CORREL](CORREL.md) §§1,5 at `48288297a`, [COVER](COVER.md) §§2–3 at `34d59edc1`, Hughes arXiv:2612.15815v1 **as adapted in CORREL**, and Dirichlet GRH (external Lean check reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; both unrefereed), Mertens, CRT and elementary estimates. §2 is elementary. The fixed-p third drop in §4 is CONDITIONAL on (6), relative also to COSINE §5's `.163` exception bound (including CORREL §6). No effective onset; the scales are astronomical (§3).

Result (§5): On each interval of length `T=P^.11` in `[P,2P]`, (6) holds even for the unthinned **different-g** pairs except at `O(T/(log P)^1.07)` primes. PROVED relative to Mertens, elementary CRT/profile estimates and COSINE §§2–3's parameter relations and numerics ((3), (5), `e≤A_W` there); the dyadic proportion also uses PNT, and the third-drop corollary at nonexceptional Mordell primes uses the full §§1–4 inputs above.

Result (§6): At fixed p, even reselecting the correction, a single global collection of `exp(L^.515)` values serves at most an `O(L^−.0028)` share of §3's actual pairs before thinning, not excluding smaller subpopulations. Even allowing multiplier reselection within the specified profile, `exp(L^.024)` values miss almost all the actual b there. Label: (8) and the upper bounds PROVED rel. Dirichlet GRH, CRT, Mertens, Stirling and COSINE §§2–3's parameter relations; comparisons with the actual supply additionally use the full §§1–3 inputs above.

Scope: At each **selected** level the debt minimizes over both types, all lifts and all credits, not over levels. No inverse-log density of the debts alone or ES conclusion. §5 averages p, excluding same-g pairs; its exceptional count is absolute relative to T, not relative to the primes present, and gives no pointwise estimate.

Review: Independent cross-lab Opus, all ACCEPT-WITH-FIXES. [A](../../data/z131/xreview/REVIEW_HARMONIC_OPUS.md) `867360830` and [B](../../data/z131/xreview/REVIEW_HARMONIC_OPUSB.md) `0a458d7c2` checked §§0–4 at `52c05848a` including the three-divisor proof, thinning, conditional reduction and input interfaces. Each replayed 3,000 decompositions and toy determinant and CRT counts; A also sampled harmonic sums. They took COSINE §5's exception claim as input; its then-outstanding review was subsequently supplied by [COSINE C](../../data/z131/xreview/REVIEW_COSINE_OPUSC.md) `1bd8738ad` at `daab2c924`, integrated in `590036b7c`. [C](../../data/z131/xreview/REVIEW_HARMONIC_OPUSC.md) `0057bd869` checked §5 and its §0 edits at `0f176804f` line by line, §4's Cauchy–Schwarz step and COSINE/DENSE interfaces; replayed exponents and the composite CRT control. [D](../../data/z131/xreview/REVIEW_HARMONIC_OPUSD.md) `cd79220ee` at `e42962d7c` checked §6 line by line and the new §3 cap, replayed both numerical margins, checked §§2–4 and spot-checked §5 (not its two discards or Bonferroni union mass). No full re-audit of input proofs, GRH or Hughes, actual collision census or asymptotic-scale replay. Post-review edits not separately audited.

Triage: NULL for STATUS (pointwise partial descent); §6 BARRIER-SCOPED for limiting the collection of corrections.

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No split auxiliary prime 3 mod 4 at launch or negative bit at a unit square.|
|F2 numerator eight|The square coefficient 4 and label `4bs−1` give the lift and product parity. No even-factor condition or claim at 131,241.|
|F3 composites|Primality in gcd and character projections. No prediction at 4545.|
|F4 restricted|Not even an integral solution, let alone ★, López or II₁ at 409,2521,3361.|

All sampling in §§1–4,6, even near squares, fixes p. §5 averages p to price the congruence cost only. The large counts are of unpaid minima. In the collision estimate the residue class is tied to the divisor, but we need only **upper** bounds; the final tied-divisor payment remains open.

## 1. Statement

For p prime in the six Mordell classes take `L=log p`, `w=log L`, `X=p^.05`, `Y=X L^−.0002`, `V=(Y,2Y)`. At a direct `0<k<p`, `k≡3 mod 4`, set `x=(p+k)/4`. Minimize the debt for

    T=1 or p,    G|x,    u>0,    k|T+4Gu²,    d=(u,x/G),    credit Gd,    debt u/d.

Use the admissible joint profile supplying the arrival mass in COSINE §§2–3, with `D₀=1`, `L^σ/2<s≤L^σ` and `κ=σ−D_τ(ρ)−β>.005` as in its §5. Write

    n=4bs−1,   F_g(c)=c²+4pg,   H₀=exp(w^{3/2}),   G_* = exp(w L^.599).

Consider the triples `(b,s,g)` counted at `c∈V` in COSINE §5: in particular `X<b<2X`, `g|b` squarefree, `g≤G_*`, `n|F_g(c)`, and thus `n≡−1 mod 4g`. We may select one g and one c per retained `(b,s)` to give `≥X L^{κ−.0003}` **different pairs `(c,g)`**, all with `g≥H₀`. Each comes from three Type II lifts attaining the unrestricted minima with respective (credit, minimum debt)

    (1,H) → (H,b) → (bs,c),    H>4b,    Y<c<2Y.                     (1)

The first two lifts are those of DENSE §1 with its §4 profile change; at the last, `G=g, u=(bs/g)c, k=(p+4gu²)/n`. This adds a multiplicity conclusion to the supply, not a third drop. In fact (1) is still at scale `p^(.05+o(1))`.

## 2. Three equal residues

For each integer `H₀≤g≤G_*` count ordered triples of **distinct** positive odd divisors `A₁,A₂,A₃` of `F_g(c)` such that

    A_i ≤ X^.1,     ω(A_i) ≤ 2w,    A₁≡A₂≡A₃ mod g,    (A₁,g)=1.     (2)

Here ω counts distinct prime factors. These triples, summed over all integers `c∈V`, number

    ≪ X L^{12} g^{−4/3}.                                              (3)

No profile, split prime or orientation hypothesis is needed. The unit class in (2) is **not** fixed in advance.

**Proof.** Write, with `{i,j,k}={1,2,3}`,

    A_i = B x_i y_j y_k,       [A₁,A₂,A₃] = B ∏ x_i y_i.

Here brackets mean lcm. Put each prime-power layer into B if common to all, into `x_i` if only in `A_i`, into `y_i` if only missing from `A_i`. Thus `(x_i,y_i)=1`, even when the A's have repeated prime factors. All these integers are units mod g and the three positive rational numbers `x_i/y_i` are distinct but equal modulo g. By CRT, for fixed A's with lcm D the number of c is at most

    2^{6w}(Y/D+1) ≪ X L^{6 log 2}/D.

Indeed `D≤X^.3<Y<p`, so `Y/D+1≤2Y/D`. By (2) we have `(D,2pg)=1`, hence all local roots are simple. Thus B costs only `O(L)` in harmonic weight. For the other six variables take dyads `X_i≤x_i<2X_i`, `Y_i≤y_i<2Y_i` starting at 1, and put `Z_i=X_i Y_i`.

In one such box the number of coprime pairs with `x_i/y_i` in a given unit class modulo g is `O(1+Z_i/g)`. The real fractions are distinct, spaced by at least `g/(4Y_i²)` by their nonzero determinant and in an interval of length `O(X_i/Y_i)`. Hence each constrained box costs `O(1/Z_i+1/g)` in harmonic weight. Take the box of **smallest area free** to determine the class: its `O(Z_i)` pairs each cost at most `1/Z_i`, hence the free box costs `O(1)`.

For feasible boxes, every pair has `Z_i Z_j≫g` by the determinant bound. Moreover `Z₁ Z₂ Z₃≫g²`: order the three fractions decreasingly, say in order 1,2,3, so `x₁y₂≥g` and `x₂y₃≥g`. Thus the product of the two larger areas is `≫g^{4/3}`. Even truncating those areas at g preserves this lower bound, since the middle area is `≫g^{1/2}`. The two constrained boxes together therefore cost `O(g^{−4/3})`. Sum over `O(L⁶)` dyad choices and restore B. This gives (3) since `7+6 log 2<12`. ∎

## 3. Thinning the actual supply

**A large correction is available.** Use the actual arrivals in COSINE §3 with s in the dyad of §1, as in COSINE §5. There are `≥X L^{κ−.0002}` pairs `(b,s)` available there with the following minor extra restriction:

    ω(n) = (ρ+o(1)) w.

The rank hyperplane has dimension `ω(n)−1` on **all** primes of n, so to count corrections we need more than `ω_M(n)`; the bound also ensures the ω cutoff in (2). In the Boolean test of CORREL §1 at `48288297a` require **no** primes of `P₀` outside COSINE's `M=[L²⁰,exp(L^τ)]`, in addition to the stated exact count inside. Here `τ=1−10⁻⁷`; at `A=1` the range of `P₀` is `(L¹⁹,X^{1/w²}]` minus the fixed marked bands, all inside M eventually. Thus `P₀∖M` has reciprocal mass `log(20/19)+(1−τ)w−2 log w+O(1)` by Mertens. This costs just `L^{−10⁻⁷+o(1)}` extra in the independent probability as in CORREL §5 (4a); its §5 tail bound gives `o(w)` primes outside the entire tested range except on `O(X L^−2)` b. Thus COSINE's lower count `2J L^{−D_τ(ρ)−.00005}` of negative bits before rank deletion still holds (`J` the dyad size), with the exceptional fraction still `o(L^−β)` by its (5). Rank-failure, square and spacing deletions are unchanged: their upper bounds need only the exact count in M, not the extra restriction.

Retain `⌊L^{σ−D_τ(ρ)−.0001}⌋` surviving multipliers at each of `≥X L^−β` such b; this still gives the stated pair lower bound. The number of squarefree correcting products of the `vw` allowed primes of b is then `2^{vw−ω(n)+1}` by full rank and the negative bit, so at least `L^.0004` by `(v−ρ) log 2≥.0005` in COSINE (5). At most `L^{o(1)}` choices can have product below `H₀`: each prime exceeds `L²⁰`, so at most `√w/20` primes can occur. We can select `g≥H₀`: [COVER](COVER.md) §2 at `34d59edc1` is uniform for **every** squarefree g supported on the M-primes of b, and `M′⊂M`. Select one c per pair as there. This gives (1).

**Few possible large parts.** Put `Z=X^{1/(1000w)}`, `t₀=⌊w/√(log w)⌋` and split `n=A_s Q_l` with `A_s` containing all powers of the primes `≤Z` and `Q_l` the remaining part (subscripts denote small and large). Except on `O(X L^−20)` integers `1≤n≤8XL`, we have

    A_s≤X^.1,   #{r>Z prime : r|Q_l}≤t₀,   #{r≤L prime : r|n+1}≤t₀.   (4)

For the first bound take `a=1/log Z`. The mean of `A_s^a` over these n is at most

    ∏_{r≤Z prime} (1−r⁻¹)/(1−r^{a−1}) ≪ 1.

Expand in nonnegative divisibility weights `r^{aj}−r^{a(j−1)}` at `r^j`; the logarithm of the product is `O(∑_{r≤Z} a(log r)/r)=O(1)` by Mertens. Markov at `X^{.1a}=L^{100}` suffices. For each of the other counts sum divisibility by products of t₀ distinct primes; both ranges (`Z<r≤8XL`, `r≤L`) have reciprocal mass `O(log w)`. Counting n or `n+1` in an initial interval therefore costs proportion `O((C log w)^{t₀}/t₀!)`, smaller than any fixed inverse log power. Each discarded n costs at most L selected pairs, since s determines b.

For fixed `c,g` the number of possible `Q_l` in (4) is `L^{o(1)}`. In fact `Q_l|F_g(c)≤X²²`, whose prime factors above Z have total multiplicity at most `22000w`. Choose at most t₀ of these primes and positive exponents of sum `≤22000w`; the number is at most

    ∑_{j≤t₀} binom(⌈22000w⌉,j)² = exp(o(w)).

Similarly for fixed n the number of possible s is `L^{o(1)}`: it divides `n+1`, is `≤L`, has at most t₀ available primes by (4), and total multiplicity at most `w/log 2`. The number of exponent vectors is at most `binom(t₀+⌊w/log 2⌋,t₀)`.

**Completing the count.** For fixed `c,g,Q_l`, each surviving n has `A_s` in the **same unit class** `−Q_l⁻¹ mod g`. Also `ω(A_s)≤ω(n)≤2w`. If three or more distinct small parts occur, charge their number to the number of ordered distinct triples (2). The same triple may be charged for several `Q_l`, and each n may recur at several s, hence both multiplicity factors `L^{o(1)}` above are needed. By (3), summed over g, all these groups together cost at most

    ≪ X L^{12+o(1)} H₀^{−1/3} = O(X L^−20)                          (5)

selected pairs. Delete them. Now each `(c,g)` has at most `L^{o(1)}` pairs remaining, proving the count in §1. The `.0001` slack absorbs factors `exp(O(w log log w/√(log w)))`; even `L^{12} H₀^{−1/3}<L^−20` alone requires `w>9216`. ∎

## 4. What still has to collide

From the survivors keep one representative per `(c,g)`. Write `R(c)` for the number of distinct corrections represented at c. For two surviving representatives at one c, with `g₁≠g₂`, necessarily

    gcd(n₁,n₂) | g₁−g₂.

Indeed subtract their dividends, and each label is prime to `4p`. Thus in particular the two large parts `Q_l` are coprime since `Z>G_*` eventually. Also `n₁≠n₂` since each is larger than `G_*`. The same-g problem of §2 no longer arises.

A sufficient remaining estimate, for **some** such choice of the representatives at each p with an implied constant uniform in p, is

    ∑_{c∈V} R(c)(R(c)−1) ≪ X L^{2κ+.16}.                             (6)

Every surviving representative is a distinct triple counted by COSINE §5, so `R(c)≤μ(c)` and COSINE (8) implies the weaker (6). We do not use its alternatives (8′)+(9) or the third moment. At `ϱ=.48`, COSINE §5 gives a set of `O(X L^−.163)` exceptions to the next whole-debt strict transfer. By Cauchy–Schwarz the represented mass on these exceptions is at most their size plus `O(X L^{κ−.0015})`, smaller than §1's lower bound. This uses the same exponents as its (8), but only on the indicated thinned set and **different** corrections. Under (6) we would therefore get the third move, not debt one.

I have no estimate (6) at every prescribed prime. In particular the disjointness of the large prime supports is not a CRT saving on c: a single unrestricted label already exceeds the length of V, and when the corrections differ the divisors are of *different* integers. For a common correction the short-divisor cost (5) exploited three equal residues **after** fixing `Q_l`. Distinct corrections cannot use that common large part. No bound here allows summing the remaining corrections by harmonic weight on the exceptional set.

## 5. Calibration with p averaged: even shared label factors fit

On any interval of length `T=P^.11` in `[P,2P]`, except for `O(T/(log P)^{1.07})` primes p, (6) holds even counting **all ordered pairs with different g** in COSINE §5's unthinned μ at c. This is simultaneous for the admissible joint profiles `(v,(z_i))` of COSINE §5 at each p, with ρ given by its §3 rounding rule. The exceptional count is absolute, not relative to the primes present. There is no lower bound used here for the number of primes in such a short interval, so it may be vacuous on individual intervals. Covering `[P,2P]` by `O(P/T)` such intervals gives `O(P/(log P)^1.07)` exceptions, a fraction `O((log P)^−.07)` by PNT.

**Corollary (relative also to the full §§1–4 inputs).** At each sufficiently large nonexceptional prime in the six Mordell classes, §4 now gives the third whole-debt strict transfer between unrestricted minima. It is not a chain record: see [SIGN](../z129/SIGN.md) §5 for much longer chains with p varying. The point is to test the numerical budget of (6) on the actual congruences, including shared factors, rather than a model of independent endpoints.

**Proof.** Here use `X=P^.05, L=log P, w=log L` for bounds up to constants. Freeze all profile blocks at the interval's left endpoint: each of the fixed finite number of endpoints moves by at most `P^{−.89+o(1)}` across this interval, hence changes at most one prime. Allow `O(1)` changes to all counts, costing `o(1)` in log exponents by continuity. There are only `L^{o(1)}` profiles, as the partition is fixed and counts are `O(w)`. Enlarge b, c to `X<b≤3X, 0<c≤3X` and s to `L^σ/3≤s≤2L^σ`. Use COSINE §§2–3 notation, writing d for its `d_b` here and in §6: `t=.599, τ=1−10⁻⁷, ℓ=log 2, d=D_t(v), I=∑h_i D(z_i)`. All correction sizes are `≤G=exp(2w L^.599)`.

Fix both triples and put `a=(n₁,n₂)`. A common endpoint forces `a|4p(g₁−g₂)`. Since p is prime and `a≤n_i<p` is odd, `a|g₁−g₂`, so `a≤G` for different corrections. Only now bound primes by integers: for each c the two congruences on p have at most one class modulo `N=n₁ n₂/a`, contributing at most

    ≪ T/N ≍ T a/(X² L^{2σ})                                         (7)

integers. Use (7) for a fixed **exact** gcd before enlarging the b-count to all `a|n₁,n₂`.

* A gcd containing a prime `>L²⁰/2` contributes `≪T X L^−15` in total. Indeed for fixed `g₁≠g₂` and a, each b has `O(X/(a g_i))` choices from `g_i|b_i, a|4b_i s_i−1` (coprimality is necessary). Summing s and c as well costs `≪T X/(a g₁ g₂)`. The sum of `1/a` over such divisors of `|g₁−g₂|` is `≪L^−19`: in the Euler product there are `O(log G)=O(L^.7)` large primes, each costing `O(L^−20)` for nontrivial powers, and the smaller primes together cost `O(w)` by Mertens. Sum over the g's with `∑1/g≪L`.
* Otherwise a is coprime to all profile primes and `∑1/a≪w`. At fixed a and s the crude total count of `(b,g)` is `≪∑_{g≤G} X/(ag)≪XL/a` by the same divisibility count. If some `r∈M` divides `n_i` and `F_j=b_j²+4p` (either j), then `c²≡g_i b_j² mod r`, at most two classes per r. This costs a fraction `≪∑_{r|n_i, r∈M}2/r≪L^−19` of the c range since there are `O(L)` candidates. Separately, if `r∈M` outside N divides both F's, then `b₁≡±b₂ mod r` costs `O(1/r)` beyond `O((X/a)²)` b choices, and the p class costs another `O(1/r)` in (7), since `N r≤P^{.10+o(1)}`. For this discard keep the b profile, so each b has at most `2^{vw+O(1)}≤L` corrections since `v<.77`. Sum `∑_{r≥L²⁰/2} r^−2≪L^−20`. Thus together the discards cost at most `T X L^{2+o(1)}·O(L^−19)≪T X L^−15`.

For fixed a with only small prime factors and the two multipliers, count each b in its class from `a|n` (if possible), imposing the b and n profiles. The cost per b is

    ≤ (X/a) L^{−d−D_τ(ρ)+o(1)}.

Indeed the `M′` b-hits and M n-hits are disjoint at each prime, of respective total masses `tw+o(w), τw+o(w)`. Each b allows at most `L^{vℓ+o(1)}` corrections. Now fix these data and c. In (7) retain the two F profiles and require that no M-prime divides p, necessarily true for the primes p being counted. This multiplies the bound by at most

    L^{−2I−τ+o(1)}.

To check this, omit primes of N (no F-hits left there). In each block the F-hit lists are disjoint by the discards, and each listed prime specifies a nonzero p class. At unlisted primes exclude the union of the three classes `0,−b₁²/4,−b₂²/4`. Its mass over M is `3τw+o(w)` unless `b₁=b₂`, in which case both F-hit lists would be empty, impossible since the selected F profile requires W positive. Otherwise overlaps and omissions at factors of `b₁b₂(b₁²−b₂²)N` cost `o(1)` harmonic mass.

Both profile bounds use the same CRT calculation as COSINE (2): upper Bonferroni to an even order `10⁴ w+O(1)` for the unlisted hits gives the exponential of minus the union mass up to `exp(o(w))` (next term bounded by `(4w)^j/j!` at the omitted order j). The list sums cost the corresponding harmonic masses to the listed counts divided by factorials; apply Stirling. All lists, moduli and residues beyond the initial progression cost `P^{o(1)}` since each uses `O(w)` primes `≤exp(L^τ)`. Thus termwise rounding errors are negligible relative to the estimates: the progression lengths are `≫P^{.05−o(1)}` for b and `≫P^{.01−o(1)}` for p.

Multiplying and summing gives total at most

    T X L^{−τ+2(vℓ−d−I−D_τ(ρ))+o(1)} + O(T X L^−15).

Here `vℓ−d−I−D_τ(ρ) = κ + e + (v−ρ)ℓ + .002 < κ+.043` by COSINE §§2–3 (`e≤.01933+o(1)` and its rounding rule). Markov at `X L^{2κ+.16}` and the profile count give the stated exceptions. ∎

Thus the gcd weight costs only `L^{o(1)}` **in this average**. At a single p, (7) has a rounding error of one per compatible pair and c, not a fraction of order `1/N`. The large-prime disjointness of §4 does not remedy that error.

## 6. A fixed-p obstruction to restricting the corrections

Return to the joint profile of §§1,3. Write `A_W=.01933`, `t=.599`, `ℓ=log 2`; retain `I,d,v,e` as in §5 and COSINE §2, so `d=D_t(v)`, `β=d+I+e`, `d+e≤A_W`. Let Γ be **one global collection** of positive integers, allowed to depend on p and on the entire population. Count pairs `(b,s)` in the indicated ranges with the selected b and `F=b²+4p` profiles, and with `n=4bs−1` having `⌊ρw⌋` M-primes, none dividing F. Count a pair if **some** `g∈Γ`, a squarefree product of the M′-primes of b, makes `−pg` a unit square at every M-prime of n. No sign requirement at the other primes, no arrival or root-size test.

* For `|Γ|≤exp(L^.515)` there are `≪X L^{κ−.003}` such pairs. Even choosing anew, Γ serves at most an `O(L^−.0028)` share of the pairs selected in §3 before thinning, and at most an `O(L^−.0027)` share of the representatives in §4.
* For `|Γ|≤exp(L^.024)` there are `≪X L^{−β−.002}` such pairs, hence at most this many distinct b even if s is chosen anew in the dyad under the same n profile. This misses a proportion `1−o(1)` even of the distinct b in §4: their number is at least `X L^{−β−.0002}` by §1's pair bound and §3's cap of `L^{σ−D_τ(ρ)−.0001}` selected multipliers per b.
* For `|Γ|≤L^{O(1)}` the counts are `≪X L^{κ−.30}` pairs and `≪X L^{−β−.03}` distinct b.

**Proof.** Write `δ=.515` or `.024`, `u=δ+.0001`. For the log-power case take `δ=.0009`, so `|Γ|≤exp(L^δ)` eventually. Fix s and a candidate g with `j=ω(g)≤vw`. The cost of `g|b` is `1/g`, forcing j of the b-hits. At the other primes the b, n, F lists are disjoint on the counted pairs. The no-other-hit factor remains `L^{−t−2τ+o(1)}` as in COSINE (6): omitted factors of g and possible coincidences of n and F (primes dividing `1+64ps²`) have negligible reciprocal mass. The mass for n in the list numerator, however, is only `τw/2+o(w)` by GRH, since the nonprincipal character of `−pg` has conductor divisible by p and modulus at most `4pG_*`. Use the same estimate from `L²⁰` for the F-hit masses `h_i w+o(w)`. Thus, with `m=⌊ρw⌋`, `m_i=z_i h_i w`, the normalized count at fixed g is at most

    (1/g) L^{−t−2τ+o(1)} (tw)^{vw−j}/(vw−j)! · (τw/2)^m/m! · ∏_i (h_i w)^{m_i}/m_i!.

Here `L^{o(1)}` absorbs uniform `o(w)` errors in each mass. As in §5 the CRT transfer uses upper Bonferroni to an even order `10⁴ w+O(1)` for the unlisted hits (next term bounded by `(4w)^k/k!`), with power-small total rounding costs: all moduli including g are `≤G_* exp(O(w L^τ))=p^{o(1)}`, the list and residue counts per g are `p^{o(1)}`, and the number of g summed is at most `|Γ|≤exp(L^δ)=p^{o(1)}`.

For fixed j the sum of `1/g` over the candidates is at most

    ((u+o(1))w)^j/j! + exp(L^δ−L^u).

Indeed above `exp(L^u)` use cardinality, below it use Mertens on the available primes. Convolution over j in the b term replaces `t` by `t+u` in its numerator only. By Stirling and summing s the pair count is at most

    X L^{σ−d−I−D_τ(ρ)−ρℓ+v log(1+u/t)+o(1)}.                       (8)

Compared to exponent κ the saving is `ρℓ−e−v log(1+u/t)`. By COSINE §3's rounding, `ρℓ≥vℓ−e−.00057`. Thus at `u=.5151` the saving is at least

    2D_t(v)+v log(2t/(t+u))−2A_W−.00057+o(1)
    ≥ 2t−√(2t(t+u))−2A_W−.00057+o(1) > .0034+o(1).

Compared instead to `−β`, the saving at `u=.0241` is at least

    D(v)+D_t(v)−v log(1+u/t)−A_W+.002−10⁻⁷+o(1)
    ≥ 1+t−2√(t+u)−A_W+.002−10⁻⁷+o(1) > .0029+o(1),

since `σ=ρℓ−.002`, `ρ≤v<1`, `D_τ(ρ)≥D(v)−10⁻⁷`. Both minima follow by differentiation; the final decimal comparisons follow by squaring. For `u=.001` the same lower bounds exceed `.30` and `.03` respectively, proving the log-power case. The first two comparisons have thin margins (savings before rounding down are about `.003481` and `.002936`); changes to `A_W`, ρ rounding or the offset in σ require rechecking them. ∎

This only obstructs retaining a **positive fraction** with one global collection. The losses are log powers and need not preclude a useful smaller subpopulation. The argument does **not** address collections chosen separately for each b, s or c (in particular it does not bound `R(c)`), another profile (in particular the nearly full split profile in [THIRD](THIRD.md) §2 at `a6b426195`), or counting a different statistic.
