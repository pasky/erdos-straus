Result: At every large prime p, a negative Hirzebruch–Jung word exists of length ≤ (3/(π²√e)+o(1)) log p log₂ p, and ≤ (24/π²+o(1)) log₂ p log₃ p under Dirichlet GRH; at p≡1 (4) also ≪ log(2q) log₂(3q) for any odd negative prime q.            Label: PROVED rel. ABH, Mertens, Burgess (§2.1), lower linear sieve and Weil–Estermann (§3), PNT and Dirichlet GRH only in §2.2 (unrefereed Lean verification reported in `notes/z84/LIT_SCOUT.md` §2)
Scope: The λ(p) relaxation only. This does not reach λ ≤ 3, imply ES or give any uniform finite length bound. §4 separates the glues from short words (PROVED rel. sterile-line and ET inputs) and from polynomial output coordinates with unrestricted completion except `f(P)=P D(P), D(0)=1/4` (CONDITIONAL on Dickson). §§6–7 force many matched blocks at large products, **not** an exit (PROVED rel. Bettin–Chandee, Burgess, Weil and ET). §§5,8 finite checks only (CERTIFIED, coverage in §§5,8).
Review: cross-model (`data/z86/xreview/REVIEW_WILD_LAMBDA_OPUS2.md` §§2–3 and `REVIEW_WILD_SUPPLEMENT_OPUS.md` remaining sections, same reviewer; §4B restricted after review)
Triage: RECORD (repository comparison on a relaxation; no priority or effectivity claim)
STATUS delta: §1B optional: For all large primes λ(p) ≤ (3/(π²√e)+o(1)) log p log₂ p, or (24/π²+o(1)) log₂ p log₃ p rel. Dirichlet GRH, via ABH on two short blocks; for p≡1 (4), λ(p) ≪ log(2q) log₂(3q) for any odd prime nonresidue q (rel. also to lower linear sieve and Weil–Estermann); not λ ≤ 3.

# Carry reduction and a two-block forcing argument at one prime

**Guide for hostile review.** The proposed λ record is §§2–3 only. The key checks are that the transfer needs `N³<p` as stated, that (3.1) would follow from *failure* of the many-word claim, that the two rough numbers kill all short vectors at once, and that the exceptional lines in §3.2 are charged only once before divisor multiplicity. §4 is not an ES result. R2 (§§6–8) moves to `XY≍p` without using the earlier λ proof. It forces an arbitrarily prescribed complementary HJ block up to a power of p, with two large straddling letters. A direct exit if the block occupies the whole interior does not extend to an occurrence deep inside a word. The inter-word hit at 322030801 uses an unrestricted pair of divisors, not the local contraction. No priority claim or external review.

## 1. First checkpoint

Take a prime `p=1 mod 8`. At any odd `1<f<p` with `(f/p)=−1`, let `a,b` in `[1,f)` represent `−p,−1/p` and put `h=(ab−1)/f`, `m=(p+a)/f`. Compare `Z68_U7F.md` Lemma 1 at `f=7 mod 8`: heights 0 and 1 already give U₇ there. I tried minimizing the height among **all** odd negative moduli and descending from a small minimum. In particular a lift can change the parity of the modulus, and the target need not be Type II.

If `h>0`, `h|m` and `(h/p)=+1`, put `v=m/h`. Then `p=v(ab−1)−a`. If `v>1`, `a,b>1` and the HJ denominator `ab−1=hf` is negative, so `DEDEKIND_ES.md` Thm 4.5 gives an actual ES triple. If `v=1`, `a(b−1)=p+1` and `ab−1=p+a` is negative, so the boundary test of Cor. 4.6 fires. At `h=0`, `a=1` and `f|p+1`, also the boundary test. **At height two both conditions are automatic**: `a,b` odd, hence `m` even, and `(2/p)=1`. E.g. `p=3361` at `f=17` gives `a=5,b=7,h=2,v=99`, the Type I slot `4|7·99−1`. This is an elementary observation within the five-slice family, not a new identity family.

The hoped-for descent needs more than these facts. At the least nonresidue `q=11` for this same input, `h=4`, `m=306`, so lifting by `gcd(m,h)` leaves an even modulus of height two with odd new multiplier: the automatic step is lost. For the gap-record input `3153419441929`, `q=41` has `(a,b,h)=(27,38,25)`, `m=16 mod 25`; it is instead the modulus 53 with `(a,b,h)=(32,5,3)` that lifts to 159. A way to cross between odd negative moduli, or a mechanism independent of word sign, is needed. The tie in this attempt is `a|(hf+1)` with `f|p+a`; no counting or positive-density step is being used. At `229849`, the least nonresidue 23 has `(a,b,h)=(13,16,9)` with `m=4 mod 9`. Instead `f=31` has `(16,2,1)`. At `322030801`, 17 has `(12,10,7)` and `m=2 mod 7`, but 67 has `(9,15,2)`. These tests use all odd negative moduli, not a restriction to divisors of `p−1` plus `q`; a full divisor-ratio hit at 23 is not tested by this criterion.

## 2. Two variable blocks (PROVED relative to the stated inputs)

Write `log_j` for j-fold iterated log, `χ=(·/p)` and `r(D/a)` for negative (HJ) continued-fraction length, all digits ≥2. Let `λ(p)` be the least `r(p/A)` with `1≤A<p`, `χ(A)=−1`. The previously quoted pointwise bound here was `(6/π²) log p log₂ p + O(log p)` by ABH on denominator p (`ZAREMBA_TRANSFER.md` §2 attribution). Rather than use ABH at p we can afford to glue two **much smaller denominators**, if the signs mix on that scale. For HJ expansions with numerator p this counts a very sparse set: the middle digit is huge.

**Transfer.** Suppose `N→∞`, `N³<p` and each character sign occurs at least `δN` times among `[1,N]`, for fixed δ>0. There are `≫_δ N²` different negative words with

    length ≤ (12/π²) log N log₂ N + O_δ(log N),
    a digit ≥ p/N².

First there are `≫_δ N²` coprime pairs `X,Y≤N` of opposite sign. Indeed fix a sufficiently large integer `B=B(δ)` and take all numbers `Z≤N` prime to `B!`. Their count is `~N∏_{ℓ≤B}(1−1/ℓ)` (products here over primes). Whichever sign occupies at least half the Z, pair it with the opposite sign in the original set. Pairs with a common prime cost at most `N²∑_{n>B}1/n²`, smaller than half the lower bound by Mertens and the choice of B. Discard endpoints 1. We can also discard coordinates `≤c_δ N` for some fixed small `c_δ>0` and retain the same order of magnitude.

On these pairs take the unit representatives

    X′ = −p/Y mod X,     Y′ = −p/X mod Y,
    b = (p+X′Y+XY′)/(XY).

Then b is an integer `≥2` by CRT and size. Glue `reverse(HJ(X/X′)), b, HJ(Y/Y′)`. Its continuant is p and the denominator A satisfies `XA≡+Y mod p` (no factor `χ(−1)`), so `χ(A)=−1` by construction (`Z68_SIGN.md` Lemma 1). The words are distinct: all other letters are ≤max(X,Y), while `b> N` is uniquely largest and recovers the cut.

Use Aistleitner–Borda–Hauke, arXiv:2210.14095, Theorems 1 and 6 and Barkan–Hickerson as specified in `ZAREMBA_TRANSFER.md` §2: for each denominator `D∈[c_δ N,N]` (not necessarily prime), all but `O(φ(D)/t)` of its unit representatives a have

    r(D/a) ≤ (6/π²) log D log₂ D + O(t log D)

for any sufficiently large fixed t, uniformly as N tends to infinity. Indeed HJ length is one plus the even-index digit sum of `a/D=[0;c₁,…,c_s]` up to a terminal correction of at most one; half the total plus half the alternating sum has this upper bound. For fixed X the map `Y→X′` hits any residue at most `N/X+1` times. The exception count summed over X is `O(N²/t)`, and similarly on the other side. Choose t large depending on δ to finish. No independence of the two slopes, or of slope quality and sign, is needed. This use of ABH averages over an auxiliary block only: the prescription p stays fixed.

### 2.1 Unconditional sign supply

Let `θ>1/(4√e)` be fixed near this endpoint, `θ<1/3`, and put `L=p^θ`. We show some `L^η≤N≤L` has both signs in proportions bounded below, with constants `η,δ>0` depending only on θ.

First `∑_{n≤L,χ(n)=−1}1/n ≫_θ log L`. Otherwise pass to a sequence on which this is `o(log L)`. Choose fixed `κ>0` and `β>1/4` with `1<β/((1−κ)θ)<√e`. Write `S` for the negative primes ≤`L^{1−κ}`, `H=∑_{ℓ∈S}1/ℓ`, and `w(n)=∑_{ℓ∈S,ℓ|n}1`. Then

    ∑_{n≤L,χ(n)=−1} w(n)/n ≥ (κ−o(1)) H log L,
    ∑_{n≤L} w(n)²/n ≤ (1+log L)(H+H²).

For the first line take `n=ℓm` and count all positive-sign m up to `L/ℓ`; for the second expand and use the least common multiples. Cauchy implies `H=o(1)`. Thus the proportion of negative integers up to `p^β` is at most

    H + ∑_{L^{1−κ}<ℓ≤p^β} 1/ℓ = log(β/((1−κ)θ))+o(1) < 1/2 − c_θ,

since each negative integer has a negative prime divisor. This contradicts Burgess for the interval `[1,p^β]` (choose β<1), proving the claim.

Also `∑_{n≤L}χ(n)/n ≥ −1` by summing the nonnegative convolution `1*χ` up to L and replacing floors with their arguments at cost ≤L. Thus the positive harmonic mass is `≥(1/2+o(1))log L`. By partial summation, for sufficiently small fixed η, each sign has a positive proportion in **some** prefix of length in `[L^η,L]`. If the two prefixes do not already give a mixed one, interpolate the sign proportions between them: each changes by `O(1/N)` on a unit step. This argument from harmonic mass to a mixed prefix is valid whenever `1≪L<p` and both harmonic masses are `≫log L`. Apply the transfer and then take θ arbitrarily close to `1/(4√e)` to get

    λ(p) ≤ (3/(π²√e)+o(1)) log p log₂ p.

### 2.2 Dirichlet GRH

For fixed small ε>0 set `N=⌊(log p)^{2+ε}⌋`. For each `1≤m≤(log p)^{ε/2}`, there are `≫ N/(m log N)` primes of **each** sign in `[N/(2m),N/m]`. Indeed the smooth explicit formula with a fixed nonnegative nonzero bump supported in `(1/2,1)` gives character sum over primes with log weights `O(√x log(px))` at scale x for the primitive quadratic character under Dirichlet GRH (zero sum with rapidly decaying Mellin transform; prime powers cost `O(√x log x)`); the untwisted sum is `≫x` by PNT. This suffices at `x=N/m ≥ (log p)^{2+ε/2}(1−o(1))`. Products `mℓ` thus populate both signs with `≫_ε N` distinct integers: the large prime is unique since `ℓ>√N`. The transfer yields, taking ε arbitrarily small,

    λ(p) ≤ (24/π²+o(1)) log₂ p log₃ p.

This clause uses Dirichlet GRH only in the supply step, in the status reported in `notes/z84/LIT_SCOUT.md` §2. Neither deduction is formalized.

## 3. Sparse negative signs: a uniform bound in terms of **one** negative prime

**Theorem (PROVED rel. ABH, the lower linear sieve, Mertens and Weil–Estermann).** If `p≡1 mod 4` and q is an odd prime with `χ(q)=−1`, then

    λ(p) ≪ log(2q) log₂(3q).

In particular take the least nonresidue at a hard prime. The constant here is not optimized. Neither GRH nor a bound for q is needed. This is different from §2: restricting X to multiples of q can cost *all* the good pairs furnished by a density argument at denominator X. We address that sparse case by an extra two-factor selection and a lattice estimate for the actual short list of slopes.

**Stronger form used below.** For all sufficiently large q and `p>q^{310}`, there are at least `q^c` distinct negative glued words of length `≤C log q log₂ q` with `2≤X,Y≤q^{101}`, for absolute `c,C>0`. Thus each has a central digit `≥p/q^{202}`. This suffices: for bounded `q<p`, take `A=q` (HJ steps strictly decrease); for `p≤q^{310}` the ABH bound at p in `ZAREMBA_TRANSFER.md` suffices. Put `U=q^{100}`. Suppose for contradiction that along some sequence `q→∞` with `p>q^{310}`, the assertion fails with `C→∞, c→0`. The mixed-prefix transfer of §2 implies

    ∑_{n≤U, χ(n)=−1} 1/n = o(log U),
    ∑_{ℓ≤q^{30}, χ(ℓ)=−1} 1/ℓ = o(1)                                    (3.1)

(the second sum is over primes). Indeed the positive harmonic mass is always `≫ log U` by the convolution argument, and for the second line use the same second-moment argument for `w` as in §2.1, with `L=U`, `κ=7/10`. We may use (3.1) even if q is not the least nonresidue.

### 3.1 Forcing a long shortest product

We will use `X=q u`, `U/2<u≤U`, `q∤u`. Call u separated if

    0≠c, 0≠l, c ≡ p l (mod X)    ⇒    |c l| > q^{3/2}.                 (3.2)

Both signs of each coordinate are allowed. There are `≫ U/log B` separated u prime to `B!` for any sufficiently large **fixed** B along our sequence, with an absolute lower constant.

Let Z be the integers in `[q^{20},q^{21}]` without prime factors `≤q²`. We use two facts:

* `∑_{z∈Z}1/z ≫ 1`, also with the condition `(t/z)=−1` (Jacobi), uniformly for signed nonzero `|t|≤q^{3/2}` with `(t/q)=−1`.
* `∑_{z∈Z, χ(z)=−1}1/z=o(1)` by (3.1). Indeed remove a negative prime factor; the remaining reciprocal sum of rough integers is bounded by the Euler product on `(q²,q^{21}]`, which is `O(1)` by Mertens.

For the first fact use the dimension-one lower linear sieve on each dyadic interval `(V,2V]` inside the range. On the odd integers with `(t/n)=−1` the density is `ρ=φ(4|t|)/(8|t|)` since the real character on units modulo `4|t|` is nonprincipal (test at q). For squarefree d coprime to `2t` divisibility by d has count `Vρ/d + O(4|t|)` by complete periods, with zero count for other d. At level `q^8` and sieving limit `q²` the ratio is 4, and the total remainder `O(q^{8+3/2})` is negligible. The sieve dimension condition is bounded by that for all primes by Mertens; the omitted prime factors of `2t` exactly cancel in `ρ ∏_{ℓ≤q²,ℓ∤2t}(1−1/ℓ) ≫1/log q`. This gives the lower bound after summing over `≫log q` intervals. Dropping the sign restriction follows too (take a nonresidue modulo q smaller than q).

Choose any `z₁∈Z`. All pairs `c,l` violating (3.2) already modulo `q z₁` have the **same rational slope** `c/l`: their cross determinants are multiples of `q z₁` of absolute value `≤2q³`. If there are any, write that slope in lowest terms `a/b`, `b>0`, put `t=ab`, and note `(t/q)=−1` since q cannot divide either coordinate (`q²>q^{3/2}`). Choose `z₂∈Z` with `χ(z₂)=+1` and `(t/z₂)=−1`, available with reciprocal mass `≫1` uniformly by the two facts. If there is no such short pair at `q z₁`, any `z₂∈Z` suffices. Then (3.2) holds at **every** multiple X of `q z₁ z₂`. Otherwise all primes dividing z₂ exceed both absolute coordinates of the alleged pair, so `p≡a/b mod z₂`. Quadratic reciprocity for `p≡1 mod 4` would give `χ(z₂)=(t/z₂)`, a contradiction.

Take `u=z₁ z₂ w` with `U/2<u≤U`, `w` prime to `q B!`. For fixed B this gives `≫ U/(z₁ z₂ log B)` choices by inclusion-exclusion and Mertens. Each u occurs boundedly often since it has at most 50 prime factors above `q²` counted with multiplicity. This proves the claimed supply.

### 3.2 The short list of slopes at a separated modulus

**Lemma.** For each separated u, `X=q u`, all but `O(U/R)` integers `1≤Y≤U`, `(Y,X)=1`, satisfy

    r(X/X′) ≪ R log U log₂ U,    X′=−p/Y mod X,

for each sufficiently large fixed R as `q→∞`, with absolute constants. We prove it by counting individual large digits on this list. Uniformity in the multiplier p matters.

Reverse the HJ expansion, preserving length, to replace `X′` by its inverse `a=−Y/p mod X` (continuant matrix of determinant one). Use that HJ length is at most one plus the ordinary continued-fraction digit sum of `a/X`. Each ordinary digit ≥T has a preceding convergent of denominator k with `1≤k<X`, `0<|l|≤X/(kT)`, `a k≡l mod X`, by the convergent inequality. The denominators k increase strictly except for a possible repeated 1. Thus it suffices to count

    K≤k<2K,  1≤Y≤U,  (Y,X)=1,  0<|l|≤L=X/(KT),  kY≡p l mod X,          (3.3)

for dyadic K (negate l). We show `≪U/T` uniformly for `1≤T≤(log U)²` and each K.

**Large K, `K≥U^{4/5}`.** Fix l. The number of points is

    ≪ KU/X + X^{1/2+o(1)} |l|^{1/2}.

Indeed `k≡p l/Y mod X`. Complete both intervals by Fourier inversion. At frequency pair `(j,h)` on `(k,Y)`, Weil–Estermann gives `τ(X)√(X gcd(j l,h,X))`; `(0,0)` costs at most `KU/X` up to an absolute constant. For clarity, `(j,h)≠(0,0)` uses `gcd(jl,h,X)≤|l| gcd(j,h,X)` and normalized interval coefficients `≪1/(1+|j|),1/(1+|h|)` in centered representatives (`K≤X`). Bound `√gcd(j,h,X)` by `∑_{d|X,d|j,h}√d`; the nonzero pairs divisible by d have total coefficient bound `O(log²(2X)/d)` since at least one coordinate is nonzero. This gives the displayed error. As `X≤U^{1.01}`, `L≤U^{.21}`, summing the errors costs `≤U^{.82+o(1)}`, sufficient.

**Smaller K.** First ignore the unit restriction on Y. Write `V=U/T`. In the lattice `Λ={(c,l): c≡p l mod X}` use the box `|c|≤2KU`, `|l|≤L`, of area `8VX`. For a given k impose also `k|c`; this sublattice has determinant `kX` since c ranges over all integers in Λ. If the sublattice points in the box span the plane, their count is `≪V/k+1` (the extra 1 costs `O(K)=o(V)` on summation), by convexity and area (triangulate their hull, each nondegenerate lattice triangle has area at least `kX/2`). If they lie on a line and contribute `≤V/k` points, the same bound holds. These cases summed over k cost `O(V)`.

In the remaining case all points of interest lie on a line on which the primitive Λ-vector has `≥V/(3k)` positive multiples in the box. In fact the primitive sublattice step is a multiple of that vector and the box is centered. Thus there are `≫ U^{.19}` multiples, for large U. Count such lines **once in Λ**, not once per k. Classify the non-axis lines by putting the number of positive multiples in `[J,2J)`, with J dyadic. Their primitive representatives lie in the box divided by J. If these span the plane, area bounds their number by `O(V/J²+1)`; otherwise there is at most one such line. Hence the number of non-axis lattice points on all these lines in the original box is

    ≪ ∑_{J≫U^{.19}} (V/J + J),

with the sum cut at `J≤√(2KUL/q^{3/2}) ≤ √2 U q^{−1/4}` by (3.2). Multiplying by the maximal divisor count `τ(|c|)=U^{o(1)}` to allow **all** `k|c` still gives `o(V)`, since q is a fixed power of U. This proves (3.3).

Summing (3.3) bounds the count of digits ≥T by `O(U log U/T)`. Discard Y having any digit `>R log U`, then sum the bounds for integer T up to `R log U` and use Markov on the remaining digit sums. This proves the lemma.

### 3.3 Joining

Choose separated u of the more frequent sign among the `≫U/log B` candidates; take **both** u and Y from this sign subclass. There are `≫U²/log² B` ordered pairs. Discard those sharing a prime: at most `U²∑_{n>B}n^{−2}`. This leaves `≫U²/log² B` for large enough fixed B. The sign of `XY=q u Y` is negative. By §3.2 all but `O(U²/R)` have short left block. For the right block use ABH directly, since for fixed Y the map `u→−p/(qu) mod Y` on units has bounded multiplicity on the interval (`Y>U/2`). Thus for sufficiently large fixed R some pair has both lengths `O_R(log U log₂ U)`. In fact `≫_B U²` pairs survive. Glue as in §2 with the central letter uniquely largest since `p>(q U)³`; this contradicts the assumed failure. This proves the stronger form and the stated q bound.

## 4. Can one overlap, shorten, or keep just **one** output coordinate?

A successful negative three-letter word at a small split `(X,Y)` forces `X′=Y′=1`. Allowing larger wings, one can retain the displayed digit and try `x=bXY/4` when integral; the residual is `4(X′Y+XY′)/(pbXY)`. Separate terms would require `4X′|bX, 4Y′|bY`, hence `lcm(X′,Y′)|b`, and then `gcd(X′,Y′)|p`, so `X′Y′|b` in the small range. This is the contractible case of `Z68_SIGN.md` §§2–3, not an available consequence of the glue estimate. More ambitiously, keep just one coordinate from **any** of the long or short cuts and allow an unrestricted, non-polynomial completion in the other two slots. There is a separation even for this approach.

**Theorem (part A on short words unconditional; part B CONDITIONAL on ordinary Dickson for finite linear tuples; both rel. ET Prop. 1.9, Dirichlet and the internal sterile-line existence of `notes/z80/R17_WALK.md` with its dependencies).** Fix a prime `q≥83` or `q=73`. For every finite list `F⊂ℚ[P]` there are infinitely many hard primes p with least nonresidue **exactly q** for which ES holds and:

* A. No `A` giving a negative word `p/A` of length ≤3 belongs to `{f(p):f∈F}`. In particular for any bound `H=H(q)` there is no such A of the form `A=Y/X mod p` with `1≤X,Y≤H`. Taking all the §3 glues (when q sufficiently large), any fixed finite list of rational operations on their denominators modulo p — even combining overlapping words — has the same limitation. Indeed every such field expression is a fixed rational modulo p after the finitely many X,Y are selected, barring division by zero. Its least positive representative lies in a fixed finite affine list. A selection with *unbounded* arithmetic complexity as p grows at fixed q need not be of this form.
* B. **No denominator in any ES solution** belongs to `{f(p):f∈F}` **after omitting** the polynomials `f(P)=P D(P)` with `D(0)=1/4`. In particular any finite bound depending only on q can be imposed on sizes of both cut wings, the number of cuts used together and the arithmetic formulas (polynomials or quasi-polynomials on finitely many classes, subject to the exclusion on each piece) giving a single denominator. An arbitrary full two-term solver after such an output, or just retaining an affine window from a cut, need not work. The length bound in §3 is still available. No such restriction is placed on all possible uses of long words.

*Construction.* In the profinite units take a point π equal to 1 off q, nonsquare at q, avoiding all seven ET families. By positive sterile measure we can require that its q-component be irrational. By ET Prop. 1.9 **no** identity by positive rational-coefficient polynomial denominators can hold integrally on a progression through π: such a progression is primitive and its sufficiently large primes would lie in finitely many ET classes. Pass to a smaller progression through π avoiding those closed classes and use Dirichlet (`paper/es-coverings-note.tex`, Cited Theorem ET19). In particular along any prime sequence converging to π no fixed polynomial triple can work infinitely often: the equalities become identities, the eventual signs are positive, and integrality is periodic.

*A.* Take any prime sequence `p→π`. A polynomial yielding a negative HJ denominator on an infinite subsequence and of length ≤3 there would give a polynomial ES triple on a further infinite subsequence. Indeed in at most three steps the HJ recursion takes ceilings of rational functions and polynomial remainders. Each ceiling eventually agrees on residue classes with a rational polynomial: divide first, then the proper part tends to zero with fixed sign and the polynomial part takes values on a fixed grid. Pass to a subsequence fixing length, branches and residues. At length 3 the five slots give polynomial coordinates by `DEDEKIND_ES.md` Cor. 1.2 and Thm 4.5 (if a rational expression occurs, its integrality infinitely often forces it to be polynomial by the same grid argument). At length 2, `A|p+1` and its odd part d is `3 mod 4` by reciprocity and `v₂(p+1)=1`. Then `p+1=dB` gives the (★) triple `u=1,C=(d+1)/4,B` with polynomial entries. Length 1 is positive. This proves the exclusion. To insist on ES itself, impose `p≡−1 mod r` for a fresh large prime `r≡3 mod 4` at each stage, using Dirichlet; then the same boundary solution with d=r applies. The least nonresidue eventually equals q by reciprocity. Therefore this is an obstruction **between** the short glued words of §3 and the length-three goal, not a prime failure of the latter. It uses no numerical tests of three-letter coverage at particular q.

*B.* Construct a sequence `p→π` of primes such that `g(p)→∞`, where `g(p)` is the least positive `4x−p` in a solution. At stage T take all positive `k≤T`, `k≡3 mod 4`, and `x_k=(p+k)/4`. At every prime `ℓ≤3T+q+10` prescribe p sufficiently close to π to fix all valuations `v_ℓ(x_k)` (finite since `π_ℓ≠−k`); require also convergence to precision increasing with T. Write `D_k=∏ ℓ^{v_ℓ(x_k)}` over these primes. On this progression take `p` and each `x_k/D_k` simultaneously prime by Dickson. Indeed small primes have been excluded by exact valuations, and larger ones outside the period have fewer forbidden classes than residues. We may prescribe in addition `p≡−1 mod r` for a new prime `r≡3 mod 4`, `r>3T+q+10`; no `k−1` vanishes modulo r. This ensures an actual solution since r divides `p+1` and is a negative divisor at p (`DEDEKIND_ES.md` Cor. 4.6). Take p arbitrarily large, so it is hard with least nonresidue q by reciprocity.

Here for fixed k and all large T, `D_k` is constant: at primes other than q it is the corresponding prime part of `(1+k)/4`. If this k works infinitely often, the two-term test on `k/(p x_k)` gives coprime `u,v`, `uv|p x_k`, `k|u+v`. Both u and v are then from a finite list of polynomials (constant divisors times optional factors p and `x_k/D_k`), as is `p x_k/(uv)`. The two denominators are `(p x_k/(uv))((u+v)/k)` times u and v, impossible along this sequence. Thus `g(p)→∞`.

> **Correction (z86 Opus review, `REVIEW_WILD_SUPPLEMENT_OPUS.md` §3.2):** The unrestricted polynomial claim is withdrawn. At `z=pD(p)` with `D(0)=1/4`, the numerator `4D−1` is divisible by p and the reduced test below does not apply. For instance `z=p(3p+1)/4` leaves `3/D`, and our tuple does not control the factors of D.

*Why the stated polynomial coordinates are excluded.* Suppose such a coordinate `z=f(p)` occurs infinitely often. Write `z=p^δ D`, with `δ=1` if `f(0)=0` and 0 otherwise, D a fixed polynomial evaluated at p. Then D is integral on this subsequence for large p, since its fixed denominator is coprime to p. For δ=0 we have `p∤D`; for δ=1, `p∤4D−1` by the exception. The remaining two-term problem is

    k/(p D),     k=4D−p^{1−δ}>0,     (k,p D)=1.

Take `u≥v` coprime, `uv|pD`, `u+v=h k`, so the other coordinates are `h p D/u,h p D/v`.

If `D≫p²` (meaning `D≥c p²`), then `k≥3D`, `u≥3D/2`, forcing `p|u`. Write `u=p d`, `D=d W`; then `v|W`, `W≤2p/3`, `h≤2u/k≤2p/(3W)`. One of the other denominators is `hW`, with

    0<4hW−p=(h p^{1−δ}+v)/d ≪ p²/D.

This contradicts `g→∞`. The same conclusion holds when `D` is constant: necessarily `δ=1`; the two-term test with fixed k and fixed D would give a polynomial triple.

It remains that D is affine. Constant k reduces to bounded gap (`δ=0`); otherwise `k=(A p+B)/C` with fixed integers `A,C>0`. If `p∤uv`, then `uv|D`, `u≫p`, so `D/u,v` are bounded. Otherwise let `p d` be the p-divisible factor and w the other, so `dw|D`. Then `k|A w−B d` since `A(pd+w)−Ckd=Aw−Bd`. For nonzero right side, `max(d,w)≫p`; the other factor and `D/(dw)` are bounded. For zero right side the coprime d,w have fixed ratio and are bounded. In every case u, v and `p D/(uv)` are drawn from finite lists of polynomials. Also `h=(u+v)/k` must be a polynomial on an infinite subsequence: a nonzero proper remainder tends to zero, while a rational polynomial takes values on a fixed grid. This again produces a forbidden polynomial triple. This proves the theorem, by passing to a subsequence for any fixed finite list.

The large-D **inequality** and the affine case with **nonconstant** k use no tuple hypothesis. Dickson is used to get `g→∞`, hence for the large-D contradiction too, by preventing arbitrary private factors at constant k. Compare the finite prefixes of `notes/z84/CAP_TO_ZERO.md` §8; this argument is for exact ES only and gives no cap lower bound. It also explains why using failure of all short words with bounded side data against the gluing estimate alone cannot be enough: at fixed q the entire collection of such cuts may be present without allowing even one of the specified polynomial output coordinates, conditional as above.

## 5. Falsifiers and gap

**Finite controls (CERTIFIED, one lane engine; Opus replay plus independent check of the five F4 cut panels, not the full totals).** `scripts/z86_wild.py` uses exact Python integers, verifies the full continuant, sign, inverse and HJ expansion at each tested split, and checks contraction by multiplying back the proposed three letters. Cut bounds `2≤X,Y≤64`, `max(X,Y)³<p`, `χ(X)=−1, χ(Y)=+1` in the Jacobi convention, coprime. Counts are *pairs*, not solution counts. On five specific primes it tests unrestricted two-term completion of `bXY/4` when integral via all divisors of `p x` (opposite residues modulo `4x−p`).

|Screen|Outcome in this box and logical scope|
|---|---|
|F1 odd squares|No negative pair for any square by Jacobi; zero pairs at all 51 odd squares `3²,…,103²`. The nonsquare supply step and the choice of q are essential.|
|F2 numerator 8|At 11,17,131,241 together only two glues and no negative contraction. At the 12 `r8_zeros_1e10` primes: 6,439 glues and 55 of length three. The parity step in `DEDEKIND_ES.md` Thm 4.5 needs **4** in one of five slots, not 8. Positive gluing alone does not give a numerator-4 theorem, let alone one at 8 or on the C-even line.|
|F3 composites|276/285 inputs in `composite_zeros_le8e6` have glues (45,205 pairs; 290 length three). No claim of (★), U₇, or strict Type II; §2–4 supply is for primes. At composite inputs contraction can alter sign and the multiplicative sign check is only used for unit factors.|
|F4 primes|All 14 `star_prime_zeros` have glues (3,684 pairs; 20 length three); all 38 `gstar_zeros` have glues (12,066 pairs; 121 length three). The existence claims here require no fixed line. At 3361 the 22 pairs have **no** direct contraction, even disregarding sign, and none of their five integral windows `k=19,27,71,159,227` completes; §1 succeeds instead. At 229849 there are nine negative contractions and ten completing windows, at 322030801 two and 28 respectively. Near-square controls 8089 and 260089 both have negative contractions and completing windows.|

```
ulimit -v 1500000
timeout 60 uv run --offline --no-project python -B scripts/z86_wild.py
```

**Screening / assessment.** `Z68_SIGN.md` Lemma 1 gives the cut algebra; its §§2–3 concern contraction and bounded selectors and §10 tests moves. `ZAREMBA_TRANSFER.md` §2 uses ABH at the input, not on two independent-sized blocks. The savings claimed here are against that repository comparison, not priority claims. Sections 2–3 use moving lists at prescribed p, average only over auxiliary variables (B6), and have power counts **only for the relaxation** (B3); no short denominator or divisor coverage from small factors (B1/B4), no signed reflection, no local-global or finite-menu transfer. Section 4 varies p only to disprove proposed transfers. For direct contraction the tie is `X′Y′ | b` after gluing; even at a retained integral x one still needs opposite actual divisors of `p x` mod `4x−p` (B2). The ABH input removes a small exceptional fraction, not all but a sparse exceptional fraction. It cannot force either that divisibility or length one on both sides. A next test would have to use cuts whose sizes grow with p **even when q stays fixed**, e.g. at `XY` comparable to p so that multiple neighboring large-product cuts of the same word can interact. Their central letter need no longer be uniquely large; this is outside the distinct-word count here. I have no forcing argument for a short overlap in that range. No ES proof or disproof.

## 6. R2: the critical-cut defect is a single integer all along the word

Work at fixed hard p. Unlike the large middle digit in §§2–3, allow `XY` comparable to p. At a cut with both sides nonempty use `X,s=X′,Y,t=Y′,b` of §2 (X and Y need not be small). Put `u=s⁻¹ mod X`, `v=t⁻¹ mod Y`, taking least positive representatives. Concretely, u and v are the **same wings with their outermost letters removed**, by reversal and determinant one. Put `A` equal to the full word's denominator, `B=A⁻¹ mod p` in `[1,p)`, and `H=(AB−1)/p`, the continuant after removing both outermost letters. Write `u′=(su−1)/X`, `v′=(tv−1)/Y` (zero allowed). The split identity on that inner word gives

    H = b u v − u′v − v′u,          p u v = H X Y − X u − Y v.

Consequently for any `D>0` and `k=4DXY−p`,

    k u v − X u − Y v = (4D u v − H) X Y.                         (6)

**Exact overlap.** If the right side vanishes, `u=v`. Indeed `uv|H` in the first identity gives `u|u′v`, `v|v′u` with coprime `(u,u′),(v,v′)`. Thus `ku=X+Y` and there is a genuine Type II triple

    DXY, p D u X, p D u Y.

Conversely if `4DXY=p+(X+Y)/h`, `h<min(X,Y)`, then `h≡−Y/p mod X`, `h≡−X/p mod Y`, hence `h=u=v` at this cut when the central digit is valid. In fact for coprime `X,Y>1` with those data `b=(p+sY+tX)/(XY)` is integral ≥2: `p/(XY)≥4−1/X−1/Y`. Equality in (6) means `b=4D` at `u=v=1`, or else `b=4D+1` and `u′+v′=u`. So longer words can exit here without a reduction to length three. The two continuants shrink/grow in opposite directions and can be equal at **at most one** internal cut (empty trimmed side has continuant 1). The integer H in (6) is shared by *all* neighboring cuts.

This also isolates the scale problem: every cut with `0<k`, `k u v < XY` and `X u + Y v ≤ XY` must hit by integrality. At a hit the two left-hand quantities `k u v` and `X u + Y v` agree, so strict `<` for one is equivalent to strict `<` for the other. One needs more than a moderately large central digit: simultaneously small trimmed wings relative to X and Y and proximity to the correct side of the critical product. The overlap is tested at the *inner continuant of the entire word*, not by jumping between arbitrary anchors of `p+2` (compare CARRY §§1,5, at R2 start). I have not forced the inequality.

The wrapping case is explicit too. Suppose `X≥Y`, `k>0`, `k≡3 mod 4`. Then `k|X+Y` iff

    H = 4D u v + (u−v)/Y.                                      (7)

Indeed `h=(X+Y)/k<X` must equal u and reduce to v modulo Y. Conversely substitute (7) into (6) to get `ku=X+Y`. Thus division by the *same* H is not a family of independent trials at the consecutive cuts. If `k|X+Y`, comparison in `p=bXY−sY−tX` gives `b=4D` or `4D+1` since `k≤X+Y` and `sY+tX<2XY`. In the first case `s=t=1` and `k=X+Y`: length three. In the second `s/X+t/Y>1`; both adjacent HJ digits cannot be ≥3, as either such digit gives its ratio `<1/2` (or `≤1/3` for a terminal letter). In fact if the left neighbor is `M≥3`, the right wing begins with at least `M−2` twos: `t/Y>1−1/(M−1)`, and subtractive HJ recursion removes one from `Y/(Y−t)` at each 2. Thus two huge **immediate** neighbors do not force a new split-ratio hit. The relevant forcing target has a complementary run, not two identical adjacent spikes.

## 7. Exact matching blocks with two large exterior digits, at the critical product

**Theorem (PROVED rel. Bettin–Chandee Thm 1, Burgess and ET Prop. 1.7).** Put `Δ=p^{−1/100}`. At *each* sufficiently large hard prime p, prescribe **any** `0<a<h≤p^{1/400}`, `(a,h)=1`. Define the block

    W = reverse(HJ(h/a)), 5, HJ(h/(h−a)).

Then `≫ p^{.97}/log p` distinct negative HJ words of numerator p contain W with letters `≫p^{1/200}` immediately outside **both** ends. At the 5, the two wings are balanced, `X,Y=(1+O(Δ))√p/2`, with `k=4XY−p ≍ Δp >0`. For `a=1` the forced block is `h,5,2,...,2` with **exactly h−1 twos** after the 5. All these words share a pattern that would give a genuine integral exit if it were the entire inner word, by (6) with `D=1` and `u=v=h`. This is not a claim that one can make it the entire inner word.

**Simultaneous failure of exits on most of these words.** At most `p^{.9+o(1)}` words in the whole numerator-p set allow any of the following products to divide **any denominator in any ES solution**, even with unrestricted two-term completion:

* `X_i Y_i` at any cut i (prefix and suffix continuants excluding letter i);
* either crossed product `X_i Y_j, X_j Y_i`, `i<j`, with intervening continuant `K(b_{i+1},...,b_{j−1})≤p^{.3}` (empty = 1). In particular **all adjacent cuts** qualify, irrespective of individual digit size. Even every cross-product within the prescribed W qualifies for large p, since `K(W)=4h²` by the identity for H.

This is a fixed-p comparison, not a proof of absence on the exceptional words. There could be precisely one useful match among them. It does mean that a positive density or even just the exhibited abundance and matching depth cannot certify a point by treating *each* occurrence as an exit.

### 7.1 Forcing proof

Use all coprime X,Y in the same interval

    I = (√p/2) [1+Δ, 1+1.01Δ],

with `χ(XY)=−1`. There are `≫|I|²` pairs. Indeed the coprime count is `~|I|²/ζ(2)` by ordinary Möbius inversion (total floor errors `O(√p + |I| log p)`). Its character-weighted version is `o(|I|²)`: truncate the gcd sum at a fixed large J with tail `O(|I|²/J + |I| log p + √p)`, and use Burgess on `I/d` for each `d≤J` before sending J to infinity. In particular no short *prime* interval estimate is required.

Prescribe `s/X∈[a/h+3Δ,a/h+4Δ]`, `s=−p/Y mod X`. There are `≫Δ |I|²` such pairs with the required sign. To see the saving use Erdős–Turán through `F=⌊p^{.011}⌋`. On frequencies `j∈[J/2,J]`, absorb the phases of the individual sums and the `1/j` weights into the third coefficient in Bettin–Chandee, *Trilinear forms with Kloosterman fractions* (1.2) (`sources/bettin-chandee-1502.00769.pdf`, p.2; compare `Z53_HYPKLOOST.md` K(c)). Split the sign projector into two products of bounded weights on I. With phase `−p j Y⁻¹/X`, norms product `≪ |I| J^{−1/2}` and both dyadic side scales `≍√p`, their bound is

    ≪ p^{o(1)} |I| [p^{7/20+1/8} J^{7/20} + p^{3/8+1/16} J^{1/2}].

Here `(1+pJ/p)^{1/2}≪J^{1/2}` absorbs the frequency norm. The larger exponent is at most `.49+.475+.011·.35=.96885`, strictly below `.97`. Summing the dyads and adding `O(|I|²/F)` proves the assertion. This directly controls a height-dependent pair selection at one p, at a power-density scale only.

Since `4−p/(XY)∈(7.9Δ,8.2Δ)` for large p, the identity `s/X+t/Y ≡ −p/(XY) mod 1` locates `t/Y` in `(1−a/h+3.9Δ,1−a/h+5.2Δ)` and gives `b=5`. For the HJ prefix assertion, a reduced `a/h` in `(0,1)` with `h/a=[[d₁,...,d_l]]` has the continuation after these digits given by

    (a T−a₀)/(h T−h₀) = a/h + 1/(h(h T−h₀)),

where `a₀/h₀` is the preceding reciprocal convergent (`a₀=0,h₀=1` at length one), by determinant one. Thus moving to the right by `ε≍Δ` gives the same prefix and next letter `⌈T⌉ ≫1/(h²Δ)≥p^{1/200}` up to absolute constants. Apply to both sides. A full word has `O(log p)` possible centers since each 5 at least quadruples the preceding prefix continuant. This gives the stated distinct count without assuming uniqueness of the large digit. The two neighboring products are `s(5Y−t)` and `(5X−s)t`, both `≍p` when `a/h` stays in a compact subinterval of `(0,1)`.

**Pooling labels from different words (PROVED rel. the same inputs).** For each prescribed block, every X in I with at most `p^{.4877+o(1)}` exceptions occurs in a match made by this construction. In fact apply the estimate with X restricted to a set E of exceptions. For each X the coprime opposite-sign Y count is `≫ |I|φ(X)/X`: use Möbius on divisors of X, Burgess for `d≤p^{.1}` (length `≫p^{.39}`), and the trivial `O(τ(X)(|I|p^{−.1}+1))` tail. Erdős–Turán's zero-mode error is negligible compared with `Δ |E| |I| p^{−o(1)}`; the BC bound gains `√(|E|/|I|)` from the X norm. Thus `|E|p^{.48−o(1)} ≪ p^{.96885+o(1)}√(|E|/p^{.49})`, as asserted. Interchange the orientations for the complementary block to get the corresponding supply on the other side. Pooling thus has access to nearly the whole interval of individual factors. It does **not** follow that any specified product of two accessible factors is an ES denominator.

One can even remove all exceptions on a slightly shorter side, without BC. Use the same relative interval at `X₀=p^{.45}/2`, `Y₀=p^{.55}/2` respectively. Fix any X in the first interval. The test on `s/X` and coprimality is a bounded X-periodic weight `w(Y)` on the second interval of length `L≍p^{.54}`. There are `≫L Δ φ(X)/X` successes ignoring sign: count full periods by inversion of units and the ordinary interval divisor bound. For sign, group Y by residue modulo X, drop w after Cauchy, and expand the square to get

    |∑ w(Y)χ(Y)|² ≪ X [ L + (L/X) √p log p ].

Indeed every nonzero displacement jX with `|j|≤L/X` contributes `O(√p log p)` by Fourier completion of `χ(Y(Y+jX))` and the mixed Weil bound (distinct roots modulo p). The square root is `O(p^{.52}√log p)`, smaller than `p^{.53−o(1)}`. Thus the same matching and sign can be forced with any prescribed X there. This is coverage of labels, not of their tied divisors.

### 7.2 Testing the whole matching region for exits

For a fixed denominator z in an actual ES triple, a divisor `X_i Y_i|z` gives only `p^{o(1)}` possible A by factoring and `X_i A=Y_i mod p`. For crossed products use

    X_j Y_i − X_i Y_j = p K(b_{i+1},...,b_{j−1}),

by the adjacent determinant identity and the continuant recurrence. Each choice of the intervening continuant and of one product dividing z therefore determines both products; splitting them and reading A from a single cut gives `p^{o(1)}` choices. Here all wings are `<p`, and `z≤p^{O(1)}` by the elementary sorted two-residual bound (least denominator at most p, second at most `2p²`, third at most `2p⁴`). ET Prop. 1.7 gives `f(p)≤p^{.6+o(1)}`. Multiplying proves the exceptional-word bound. This argument even allows gluing two positions separated by an unbounded number of small letters within the specified continuant budget.

### 7.3 Where a direct ES proof would have to sharpen it

The critical arithmetic is particularly visible if `e=hs−aX`, `f=ht−(h−a)Y`:

    hk=eY+fX,       (4hX−e)(4hY−f)=4h²p+ef.

The matched shape alone need not make either **outer tail** e,f equal 1. They are `≍ h√p Δ` in the forced family. In fact `k>X+Y`, so the direct split ratio cannot work there. For `e=f=1` we get an actual hit. For the larger tails, existence of a two-term completion at `x=XY` requires the full tied divisor test, not just the matching. For comparison with CARRY's §5, here the determinant is p, the same H is retained across positions in *one* word, and the change `ef` on the right is paid by the exterior tails; there is no assumption of a simultaneous correction at anchor `4M`. The single-frequency control just proved cannot be extrapolated to a strip of thickness `1/(h√p)` on both coordinates. This is the remaining single-prime shortage.

## 8. R2 controls and cross-word test

**CERTIFIED, exact Python plus independent Opus replay of the table, terminal counts and cut identities (`REVIEW_WILD_SUPPLEMENT_OPUS.md` §§2,5).** The second script checks (6), the wrapping rule (7), the adjacent determinant, and the immediate digit restriction at all positions of all words of length ≥2 for primes `193,241,409,577,2521,3361`. For the terminal test `W=(2,5,2)` as **entire inner word**, the end letters `l,r≥2` give `X=2l−1,Y=2r−1`. Thus `16p+1=(16l−9)(16r−9)`, necessary and sufficient, and checking all divisors gives the terminal column and the panel counts below. These are finite control parameters, **not** the asymptotic cutoffs of §7.

A different test accepts arbitrary exteriors: enumerate `√p/2<X<Y≤(1+1/w)√p/2` coprime, opposite signs, central letter 5, adjacent 2s and both next letters at least L. The exact filter on `s/X` is `0<2s−X<X/(2L−3)` from `T>L−1` in §7.1, and similarly on the right. For each match try every product `X_iY_i` and both products across **each adjacent** pair of positions along the entire word as an exact denominator, unrestricted completion. Then, without any requirement that the labels ever shared a word, pool the six wing sizes at the three positions of W across *all* matches, and test **every** unordered pair with repetition as an exact product when it exceeds `p/4`. These finite tests are at the product itself, not at arbitrary multiples. Each completion test is exhaustive: divisors of `p x y` are the products of divisors of `p,x,y` even with common factors, and we test opposite residues mod `4xy−p`. No generated Cartesian arrays of pairs are stored.

|p|w,L|matches (cut pairs)|any same-word success in these tests|pooled labels|successful pooled pairs / tested|terminal words up to reversal|
|---|---|---:|---:|---:|---:|---:|
|322030801|10,6|131|0|543|1 / 101596|0|
|11119687681|80,16|140|0|676|0 / 156898|0|
|8813281|10,6|2|0|11|0 / 48|0|

**The single escape is real.** At `322030801` the two central pairs `(8976,9139)` and `(9009,9052)` supply the crossed product `8976·9009=80864784`, completing with `18231683184,13040757476762734026`. The pooled factors even share 33, so cannot form the two sides of one p-word. The larger `11119687681` is the §1F `II₁` adversary; this time even pool recombination fails. The script rechecks the first triple by cross multiplication. No claim that all other possible neighborhoods or products fail.

* F1: At an odd square, opposite unit signs are impossible for this input condition. The split identity itself is sign-blind. §7 uses sign abundance at the prescribed prime, not local solubility.
* F2: The sample terminal test passes on 6 of the 12 R₈ zeros, not a C-even claim. Equations (6)–(7) ask for `4D` and allow odd D. The 241 control has no implication to 8/241; there is no universal positivity step even at 4.
* F3: The arithmetic of cuts does not supply signs for arbitrary composites, nor does the test predict Type II at 4545. No upgrade from §5's 285 controls.
* F4: 5 of the 14 (★) zeros and 10 of the 38 restricted zeros have a terminal word in this specific test. For `3361,229849,471241,2031121,266401` and near-squares `8089,260089`, the `(10,6)` finite box has no match. The terminal test has two words at 229849 and one at 8089, none on the other five. Neither the finite box nor a null there measures the large-p estimate.

```
ulimit -v 1500000
timeout 130 uv run --offline --no-project python -B scripts/z86_wild_overlap.py
```

**Bottom line.** The adjacency calculation finds a real structural restriction (opposite sides of the run are complementary) and §7 forces its local pattern at power depth. The actual equalities involve the entire word, and the pooling experiment shows that even a successful product need not come from a single word. The count upper bound in §7.2 does not extend to products of labels from independent words. The missing step is now to give an arithmetic reason why a pair of the available labels, perhaps far from the balanced box, admits a genuine two-term completion. Nothing proved here supplies it.
