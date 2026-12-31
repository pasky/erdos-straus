# ISOLATE — maximal signed demand, two isolated primes

## §0

Result: A miss at a prescribed prime permits at most six distinct singleton prime heads on S, yet at constructed soluble primes all three faces can miss on one negative label despite strongly connected signed systems attaining the maximum disjoint head count.

Label: PROVED elementary §1 and the algebra of §§3–4. The construction in §§2–5 is PROVED rel. PNT including fixed progressions, elementary divisor bounds, Mertens, Linnik, the fixed-dimensional sieve fundamental lemma, and the clean-scale prime estimate of [z111 STEER §4](../z111/STEER.md) (Landau–Page, classical Dirichlet zero-free region, smooth explicit formula and log-free density (7) there, quoted from the Montgomery–Vaughan III draft). No GRH or prime-tuples hypothesis. No priority or effective onset claim.

Scope: Ordinary ES. A falsifier of **signed** saturation and dispersion, not of [DEVIATE](../z135/DEVIATE.md) §§3–4. Here the uses of a block can be signed independently, the reserves have unbounded arity (not one or two positive targets), R is not required to be a prime power and the X p-card is absorbed into a block with 3 rather than heading a row by itself. We do not isolate which departure breaks the positive argument. Only the stated label is tested, not necessarily the first negative one. No ES conclusion at all prescribed primes.

Review: Cross-lab hostile [Opus](../../data/z136/xreview/REVIEW_ISOLATE_OPUS.md) `b300b63ed` on `515fdaa16`, ACCEPT-WITH-FIXES. Hand audit §§0–5, including the sieve transfer and the inherited clean-scale interface. Independent scratch replays: all seven-index columns, §3 residue model at `(a,y)=(1,0),(2,0),(70,7)`, §4 block models at `(4,0),(10,7),(14,11),(20,13)`, and an `H=1,a=1` prime example with prime D,G (full doubled-word enumeration) and separate switches, omitting the π/★ and V prescriptions. No re-derivation of STEER (7), explicit-formula bookkeeping or fundamental-lemma constants; no numerical test of composite residuals or rich-case actual primes. Post-review edits not separately audited.

Triage: BARRIER-SCOPED / METHOD-CX.

STATUS delta: none.

**Actual exit.** For a prime `p≡1 (8)` and positive `R≡3 (4)`, work on one face at a time:

|face|base N|budget Z|range|
|---|---|---|---|
|X|`(p+R)/4`|`pN`|`R<p`|
|Y|`(pR+1)/4`|`N`|all R|
|S|`(R+1)/4`|`pN`|`R<p`|

For positive rationals w write `B(w)` for numerator times denominator reduced. A hit is `w≡−1 mod R, B(w)|Z`; a miss means no such w on that face at that label. The slots `N,pN,pN` respectively leave `R/Z` from `4/p`, split by denominators `Z(1+w)/R,Z(1+1/w)/R`, both positive integers ([VEER](../z134/VEER.md) §6). An occurrence of a prime in Z is a card. Use **actual** positive rational heads r and reserves M:

    r²≡−M mod R,       B(r) B(M) | Z.                                (1)

Heads are disjoint if `∏ B(r)|Z`; M may use other heads, in either orientation, and different reserves need not be disjoint. One exit: **seven distinct primes dividing `(R+1)/4`, each individually satisfying (1) on S**, suffice. Section 1 gives the stronger criterion; the primes need not be specified in advance. We do not force this input. The constructions below test what happens if many heads *are* supplied but the prime factor bottleneck persists.

|Screen|Check|
|---|---|
|F1 odd squares|At a unit odd square kept as one letter all budget factors have Jacobi sign + at R by reciprocity (2 occurs only at `R≡7 (8)`), so (1) is impossible. The constructed p has negative sign at R. No distance-from-square assumption.|
|F2 numerator eight|The slots and the simultaneous identity `R=4N_S−1` use four. No halving at 131 or 241.|
|F3 composite zeros|p is an indivisible prime card on X,S. No assertion at 4545.|
|F4 restricted primes|No universal ★, López or fixed-field claim at 409,2521,3361. The constructed ★ is planted separately.|

## 1. Isolation at a prescribed prime

Under a miss `B(r²/M)∤Z`. At each prime where this divisibility fails the head must spend at least one copy: the reserve alone cannot exceed the valuation of Z. In particular different **singleton prime** heads have distinct words `r²/M` even up to inversion. More generally, if a fixed word up to inversion occurs n times on disjoint heads, any excess e at a prime q requires `ne≤ν_q(Z)`: for each occurrence `|ν_q(r²/M)|≤ν_q(Z)+|ν_q(r)|`.

On S every reserve uses p. Indeed its Jacobi sign at R is negative, whereas every prime of `(R+1)/4` is positive by reciprocity. Orient the rows by inverting both r and M if necessary, so `M=p M₀`. Thus `ρ=r²/M₀≡−p`, with `B(r)B(M₀)|N`. On X, given disjoint heads, omit at most one head using p, then separate two classes: `M=M₀` without p and `M=p M₀` as before. On Y use just `M=M₀`. In **each** class the positive rationals `ρ=r²/M₀` have the same unit residue. Among disjoint heads let n count distinct ρ in a single class. Then

    n≥7  ⇒  R<N;       log R < (1/2+O(n^−1/2)) log N   (n≥2).        (2)

In particular S always has `n≤6`. Under a miss every prime except at most six in its N is unavailable as a singleton head, in either orientation. On X at `R≥p/3` the analogous bound is twelve available primes of N. For each fixed `δ>0`, the number of available prime heads on a miss is `O_δ(1)` on X at `R≥p^(.5+δ)` or Y at `R≥p^(1+δ)` by the second inequality. These tests are on the full budgets; a composite head need not have any available individual prime.

**Proof of (2).** Order one representative of each `ρ_i` decreasingly. Give each prime occurrence l of N weight `log l`. On each occurrence write its signed digit `z_i` in `ρ_i`, using disjoint positions for the heads; independently in each row put `M₀` in the remaining positions of that row, with its digits negated. Thus `|z_i|≤1` except at most one digit per column can be `±2`. For `i<j` the reduced numerator of `ρ_i/ρ_j` exceeds R since the difference from the denominator is a positive multiple of R. Therefore

    log R < ∑_columns (z_i−z_j)₊ log l.

On seven indices sum adjacent edges with weight 2 and distance-two edges with weight 1, total 17. First clip each column to `[−1,1]`. Its contribution before multiplying by `log l` is at most 14: by convexity maximize on binary signs. If `c₁,c₂` count descents `+→−` at distances one and two, `2c₁+c₂≤7`. Indeed `c₁≤3`, `c₂≤3` by parity subsequences; at `c₁=3` there is at most one equal adjacent pair, and every distance-two descent requires its own such pair. Undoing the clip adds at most 3 by the weighted in- or out-degree. This proves the first assertion.

For the second assertion sum all pairs within each sliding window of length `h₀=⌊√n⌋` (use 2 for small n). In a clipped column write `x₊=(|x|+x)/2`. The absolute half contributes at most `h₀²/4` per window, again by binary signs. For the linear half all interior indices cancel since they occupy every position once; the two boundaries together cost `O(h₀³)`. Undoing one clip costs `O(h₀²)`. Divide by `(n−h₀+1)h₀(h₀−1)/2`. This proves (2). ∎

## 2. Simultaneous test on actual budgets

There are arbitrarily large primes `p≡1 mod 840` of least quadratic nonresidue tending to infinity, having ★, and labels `R≡7 (8)`, `(p/R)=−1`, `R<p`, `log R ≍ log p`, with the following simultaneous properties. Write `T=(R+1)/4=2^a 3^b H`, `(H,6)=1`, `a+b≍log p`.

* **All three faces miss.** On each one **every** doubled word `w≡−1, B(w)|Z²` exceeds the budget **among primes of T** at exactly one prime, either 2 or 3, by exactly one occurrence. On X,Y it may also overdraw the marker P or the residual U of §3. Both core alternatives occur. Thus (1) can never give a singleton head other than 2 or 3, even with arbitrary rational M.
* Each face has exactly `a+b` as its maximum number of disjoint heads (1). On X and Y this is attained on a partition of **all** prime occurrences of Z into rational blocks. Each reserve is a product of some **other entire blocks**, each used with exponent `±1`; the digraph from each head to its reserve blocks is strongly connected. This includes the X p-card, in a head with 3. On S the same holds on T with **one shared external p** in each reserve; p cannot be in a head. The arities are not bounded.
* One option is `H=1`. Even using just ordinary prime occurrences as heads, **every** one of the `a+b` occurrences of T is available. Outside T there are at most `2+b₀` prime occurrences on each face: p on S, p and the primes of D on X, F and the primes of G on Y, with at most `b₀` primes in either residual (§5). An alternative with `H>1` and least quadratic nonresidue `≫log p` gives `≫log p/log log p` different heads and as many different reserves even up to inversion in the simultaneous block systems, and `exp(Ω(log p/log log p))` different individually affordable heads with different reserves. On S in that alternative, for any fixed rational reserve there is **at most one** root in (1). These two diversity orders are maximal up to constants in the first bound and in the exponent in the second: `Z=O(p²)` here; at most `O(B_* log(2B_*))` rationals have `B≤B_*`, so at least half any n different heads cost `≥√n` for large n, and all individual heads number `≤τ(Z²)`.
* **Switching verdicts.** Separately the outcome on X and Y can be set independently to hit or miss while keeping the same T, R and S verdict, changing p. The doubled-word and exact-maximum assertions above concern the simultaneous misses, not the switched hits.

This differs from [COSTS](../z135/COSTS.md) §§4–6, where the many heads live on a simple cycle and the unused slots are independent modulo its subgroup, on **prime** labels. Here a full signed strongly connected system itself fails, and *all* rows, regardless of block partition, pay the same two-prime toll. We do not retain the initial-offset, prime-label or generation prescriptions of COSTS.

## 3. The two prices

Take an integer y tending to infinity. Write `V=∏_{5≤q≤y} q` over primes. Use either

    H=1,   W=1,    a∈y! ℕ (positive);       or       H=V³,   W=V,    a=10y.

Put `b=40a`, `T=2^a 3^b H`, `A=4T`, `R=A−1`. Thus `H=W³≤2^a` eventually by PNT. In each case `(R,6V)=1`: for `H=1`, `R≡3 mod q` at the primes of V. The two prices are

    t=2·3^(b+1),           t′=t/A=3/(2^(a+1)H).

They agree modulo R and are units of positive Jacobi sign there. Suppose for now p and a prime F satisfy

    p=A d+1,  p≡F≡−t mod R,   d+1=u D,   Rd+1=v F G.                (3)

Here u,v are small prescribed multipliers, `D,G` integers; for the simultaneous misses `u=v=1`. The budgets are

    X: p T u D,       Y: T v F G,       S: p T.

The marker P is p on X,S and F on Y. Require D,G squarefree, D prime to `pT`, G prime to `FT`, F prime to T; p is larger than A. The additional condition needed for the misses is:

> If `u=1`, every doubled word on X uses a **constant** signed digit on the primes of D; if `v=1`, likewise on Y for the primes of G.

Section 5 supplies this without a prime-tuples hypothesis. Take `u=v=1` for now. Write `U=D` on X and `U=1/G` on Y; by (3) both `P,U≡−t mod R`. Every doubled word is

    P^e U^f z,        |e|,|f|≤2,    B(z)|T²,

omitting U on S. Jacobi forces `e+f` odd since every prime of T has sign +. Invert so `h=e+f` is 1 or 3. Then `z(t′)^h≡1`. Write `z=2^i 3^j c`, `|i|≤2a, |j|≤2b`, `B(c)|H²`. Choose `|k|≤2` integral with `|j+h+bk|≤b/2`. The positive rational

    z(t′)^h A^k = 2^(i−(a+1)h+(a+2)k) 3^(j+h+bk) c H^(k−h)

has both terms below R, since `2^(7a+7) 3^(b/2) H^7 < R`. It is therefore 1 **as a rational**. Now `j=−h−bk` excludes `k=2`, and `i=(a+1)h−(a+2)k` excludes `h=3` and `k<0`. Thus

    h=1,     z=1/t  or  1/t′.                                       (4)

The two z alternatives overdraw just 3 or just 2 in T, respectively. In fact (4) leaves just `(e,f)=(−1,2),(0,1),(1,0),(2,−1)` on X,Y, only `(1,0)` on S. Conversely **all** the listed choices work in the doubled budget by (3). On X,Y a digit of magnitude 2 on P or U also overdraws that marker or residual, respectively: e.g. `P²/(U t)` overdraws P, and `U²/(P t)` overdraws U. But `P/t, P/t′` need just the indicated extra copy in T. This proves the miss and the sharp two-prime bottleneck. In (1) with `w=r²/M` a corresponding occurrence must be in r, giving the upper bound `a+b` on disjoint heads. On S for fixed M orient the reserve to contain p positively. The two possible squares of r then differ by the factor A if they differ at all. For `H=V³` this is not a rational square; positivity proves uniqueness.

To switch on just X take `(u,v)=(3,1)`, just Y `(1,3)`, both `(2,4)`. The respective hits `P/t` for a 3 and `P/t′` for a 2 now fit the budget. The unswitched faces still miss provided the constant-digit condition holds there; on X its proof above needs only `u=1`, on Y only `v=1`.

## 4. Saturating the blocks, even the p block

First work on T using one external P. Write `m=ω(W)`. Form two lists of blocks

    r_i=3 e_i  (b blocks),         s_j=1/(2 f_j)  (a blocks),

where the nontrivial `e_i` are the primes of W once each and the nontrivial `f_j` the same primes twice each. All other entries are 1, called blanks; choose `e_1=f_1=1`. There are ample blanks since `a≥3m+4`, `b≥2m+4` for large y. These blocks partition T by cost. Use reserves `P m_i` and `P n_j`, where

    m_i=r_i²/t=e_i²/(2·3^(b−1)),      n_j=s_j²/t′=2^(a−1) H/(3 f_j²).

They have the right residue by (3). Here are signed products paying their nonmarker parts from **other whole blocks**:

* For `m_i` take all other r's inversely, giving `e_i/(3^(b−1) W)`. The remaining `W e_i/2` uses inverse s's for the primes of `W e_i` with multiplicity, say l entries, then `l+1` blank s's directly.
* For `n_j` take all other s's inversely, giving `2^(a−1) W²/f_j`. The remaining `W/(3 f_j)` uses direct r's for the primes of `W/f_j`, say l entries, then `l+1` blank r's inversely.

This works on S and also when leaving P,U external on X,Y. For `H=1` inverting the s rows (head and reserve together) gives the promised ordinary prime heads.

**Absorb the marker and residual on X,Y** when `u=v=1`: replace the first r and first s by `r_1/P, s_1/U`. Do not use any external P. In each of the above products use the new blocks as follows:

* At an r other than the first, avoid the first s in the blank choices. The inverse first r automatically supplies P. At an s other than the first, avoid the first r; the inverse first s supplies U.
* At the first r choose the first s among its direct blanks. This gives `m_1/U`, congruent to `−(r_1/P)²`. At the first s, include the first r **directly** and take one further inverse blank r beyond the original `l+1` (which avoid the first r). This preserves the nonmarker product, supplying `n_1/P≡−(s_1/U)²`.

Each group has every internal arrow except loops, with arrows both ways across the groups. There is no repeated use of a block in one reserve. The total cost of all heads is precisely Z even on Y where U is inverted. For clarity the original `r_1=3,s_1=1/2` occur in the displayed congruences. This proves full signed saturation and the maximum. In the rich option the `3q` for primes `q|W` already give m distinct heads with distinct reserves, even up to inversion. Their reserves after absorption are still `P m_i`; they all use one common price `r_i²/m_i=t`. Also each `r=3e, e|W` individually takes `M=P e²/(2·3^(b−1))` on all three faces. These individual heads and reserves are distinct even modulo R within their respective lists, since `9 W²<R`. PNT gives `m≍log R/log log R`.

## 5. Realizing the budgets

This adapts the rough-residual strategy in [COSTS](../z135/COSTS.md) §§5–6. We need two shifts with a large **shared** part, a possibly composite R, and only the single residue −1 in the doubled box. The counts here vary p to test a proposed universal method, never to infer a solution at a prescribed input.

Use a prime `F>2R` in the class `−t mod R`, `F≤R^K` for a fixed K, and another prime `π≡3 mod 4` in `(3R,4R)`, distinct from F. For F apply Linnik to a lift modulo `5R` in the interval `(2R,5R)` coprime to 5 (`5∤R`). Enlarge K by an absolute constant as needed. Impose on d a class modulo

    Q=72 V R F² π,        B₀=A Q ≤ R^K.

The factors in Q as written are pairwise coprime. For the four patterns take

|`(u,v)`|d mod 8|d mod 9|
|---|---|---|
|`(1,1)`|0|0|
|`(3,1)`|0|2|
|`(1,3)`|0|−2|
|`(2,4)`|5|0|

At V take `d≡0`; at R take `d≡−t−1`. At `F²` require `Rd+1≡F`, and at π require `A d+1≡−1`. This gives (3) and an arithmetic progression for p of modulus `B₀`. All of `p,D,G` are units at the primes of `B₀`: the table strips the exact 2- and 3-parts using `R≡−1 mod 72`, and the F-condition the exact F-part; at F the other two unstripped values are `−1/R, (R−1)/R`. At π the two unstripped shifts are `±(R−1)/(R+1)`. The other assertions follow directly from the prescriptions. In particular any prime p here is `1 mod 840` and has least nonresidue greater than y by reciprocity. It has ★ elsewhere: π divides `p+1`, and with `C_*=(p+1+2π)/(8π)` integral by `p≡1 (8), π≡3 (4)`, one has `p=4·1·(2π)·C_*−1−2π`.

**Prime supply at a power scale.** In this paragraph X denotes the dyadic scale, not a face. Use the clean subsequence estimate of [STEER §4](../z111/STEER.md), following [z79 WILD_ES §8](../z79/WILD_ES.md). Precisely, for a fixed nonnegative smooth g supported inside `(1,2)` of integral `I>0` there is `L=L(g)` such that on all sufficiently large members Λ of the infinite sequence of clean scales of z79 §8 (defined independently of L), at `X=Λ^L`

    ∑_{primitive χ, conductor ≤Λ} |∑_{p prime} χ(p) g(p/X) log p − [χ=1] I X| < I X/5.

This is the log-free version on the clean scales, **not** a per-progression bound or an estimate on every scale. Put `η=1/(4L)`, take fixed `δ>0` sufficiently small relative to η for the sieve below, and set `b₀=⌈2/δ⌉`. Choose the §3 parameters with `a≍c log Λ` for sufficiently small absolute `c>0`: in the rich case use `y=⌊c log Λ⌋`, and for `H=1` use `y=⌊√log log Λ⌋` and round `c log Λ` up to a multiple of `y! = (log Λ)^o(1)`. Since `log R≍a`, choose c so `B₀ R<X^(δ/10)` and `B₀ X^η<Λ`. Thus `log R≍log X` and in the rich case `y≍log X`.

We show that

    ≫ X/(B₀ log³ X)                                                    (5)

primes in the progression in `(X,2X)` have D,G both squarefree and free of primes `≤X^δ`. Outside `B₀` the forms exclude at most two nonzero residue classes of p at each sieving prime l, corresponding to `p≡−R,−1/R`. A collision is harmless. On independent uniform unit digits at these l the avoidance indicator J has mean `≫1/log² X`: the local densities for exclusion are `≤2/(l−1)`, dimension at most two by Mertens, and all `l≤3` divide `B₀`. Apply the fixed-dimensional fundamental lemma at level `X^η` with sifting limit `X^δ` on this **product law**. In the lower-weight form this gives a minorant `J₋≤J`, a linear combination of intersections of exclusions on squarefree moduli `≤X^η`, of mean `μ≥.9 𝔼J` for sufficiently large `η/δ`. In particular `𝔼|J₋|≤2𝔼J−μ<2μ`.

Multiply the minorant by our single progression indicator modulo `B₀`. Expand on the units modulo the product of `B₀` and the sieving primes. The principal coefficient is `μ/φ(B₀)`; every coefficient is bounded by twice this by the absolute first moment. Each primitive character induces at most one character here and only conductors `≤B₀ X^η` occur, since each cell factors through such a modulus. No prime in the support of `g(p/X)` divides the product. Thus the displayed estimate gives a weighted sum `≥.6 I X μ/φ(B₀)` for primes satisfying the progression and both roughness constraints. Dividing by `O(log X)` gives the order in (5). Finally prime squares `l²` with `l>X^δ` divide either residual on at most `O(X^(1−δ)/B₀+√(R X))` inputs: each l fixes at most two progression-index classes modulo `l²` outside `B₀` and `D,G≪RX`. This proves (5). Both residuals now have at most `b₀` prime factors.

**All nonconstant digits.** On each face requiring the constant-digit property, denote its residual by Y₀ (D or G). When d runs through its progression, Y₀ runs through a fixed unit class modulo the step `Q/u` or `RQ/(vF)` respectively, and has fixed unit residue modulo R. Write `Y₀=w λ` with λ its largest prime factor. For given w the class of λ modulo that step is fixed by coprimality. There are

    ≪ X/(B₀ w)

possibilities for λ even over integers: the interval length divided by the step is of this order, and the rounding term is absorbed since `λ>X^δ`, the step is `≤R B₀`, and the interval before division by the step has length comparable to λ at any feasible point. This does not impose primality on the resulting p.

In a putative doubled word, fix the digit on the marker P, the word on T, and the digits on the ordered primes of Y₀. There are `O_δ(τ(T⁴))=R^o(1)` choices. Replace `λ mod R` by `Y₀/w` using the fixed residue of Y₀. If the digits are nonconstant, some prime of w now has a nonzero exponent of magnitude at most four. Once the other primes of w are fixed, this prime must lie in at most `4^ω(R)=R^o(1)` classes modulo R by cyclicity at odd prime powers. Each such class in `[X^δ,X²]` has harmonic sum `≪(log X)/R` even over integers, since `R<X^δ`. The remaining primes have harmonic sums `O(log X)` each. Summing the last count over w therefore excludes at most

    ≪ (X/B₀) R^(−1+o(1)) (log X)^b₀

inputs per face, negligible compared with (5) since `log X≍log R`. No independence between the two shifts was used. This supplies the missing condition and proves §2. ∎

**Gap.** At a prescribed prime the genuine singleton demands of §1 need not be supplied just by having the right signs, distinct composite heads, or many disjoint blocks. Even the p-card can be absorbed into the signed system without supplying a row for p itself. The examples do not veto other labels or a forced **positive** reserve pattern. I do not have a way to force such a pattern or any payment on one of the moving labels.
