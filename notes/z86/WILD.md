Result: At every large prime p, a negative Hirzebruch–Jung word exists of length ≤ (3/(π²√e)+o(1)) log p log₂ p, and ≤ (24/π²+o(1)) log₂ p log₃ p under Dirichlet GRH; at p≡1 (4) also ≪ log(2q) log₂(3q) for any odd negative prime q.            Label: PROVED rel. ABH, Mertens, Burgess (§2.1), lower linear sieve and Weil–Estermann (§3), Dirichlet GRH only in §2.2 (unrefereed Lean verification reported in `notes/z84/LIT_SCOUT.md` §2)
Scope: The λ(p) relaxation only. This does not reach λ ≤ 3, imply ES or give any uniform finite length bound. §4 separates the glues from short words (PROVED rel. sterile-line and ET inputs) and from any single polynomial output coordinate with unrestricted completion (CONDITIONAL on Dickson). §5 finite checks only (CERTIFIED, one engine).
Review: none
Triage: RECORD (repository comparison on a relaxation; cross-review owed, no priority claim)
STATUS delta: §1B optional: For all large primes λ(p) ≤ (3/(π²√e)+o(1)) log p log₂ p, or (24/π²+o(1)) log₂ p log₃ p rel. Dirichlet GRH, via ABH on two short blocks; for p≡1 (4), λ(p) ≪ log(2q) log₂(3q) for any odd prime nonresidue q (rel. also to lower linear sieve and Weil–Estermann); not λ ≤ 3.

# Carry reduction and a two-block forcing argument at one prime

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

Then b is an integer `≥2` by CRT and size. Glue `reverse(HJ(X/X′)), b, HJ(Y/Y′)`. Its continuant is p and the denominator A satisfies `XA=Y mod p`, so `χ(A)=−1` by construction (`Z68_SIGN.md` Lemma 1). The words are distinct: all other letters are ≤max(X,Y), while `b> N` is uniquely largest and recovers the cut.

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

**Smaller K.** First ignore the unit restriction on Y. Write `V=U/T`. In the lattice `Λ={(c,l): c≡p l mod X}` use the box `|c|≤2KU`, `|l|≤L`, of area `8VX`. For a given k impose also `k|c`; this sublattice has determinant `kX` since c ranges over all integers in Λ. If the sublattice points in the box span the plane, their count is `≪V/k`, by convexity and area (triangulate their hull, each nondegenerate lattice triangle has area at least `kX/2`). If they lie on a line and contribute `≤V/k` points, the same bound holds. These cases summed over k cost `O(V)`.

In the remaining case all points of interest lie on a line on which the primitive Λ-vector has `≥V/(3k)` positive multiples in the box. In fact the primitive sublattice step is a multiple of that vector and the box is centered. Thus there are `≫ U^{.19}` multiples, for large U. Count such lines **once in Λ**, not once per k. Classify the non-axis lines by putting the number of positive multiples in `[J,2J)`, with J dyadic. Their primitive representatives lie in the box divided by J. If these span the plane, area bounds their number by `O(V/J²)`; otherwise there is at most one such line. Hence the number of non-axis lattice points on all these lines in the original box is

    ≪ ∑_{J≫U^{.19}} (V/J + J),

with the sum cut at `J≤√(2KUL/q^{3/2}) ≤ √2 U q^{−1/4}` by (3.2). Multiplying by the maximal divisor count `τ(|c|)=U^{o(1)}` to allow **all** `k|c` still gives `o(V)`, since q is a fixed power of U. This proves (3.3).

Summing (3.3) bounds the count of digits ≥T by `O(U log U/T)`. Discard Y having any digit `>R log U`, then sum the bounds for integer T up to `R log U` and use Markov on the remaining digit sums. This proves the lemma.

### 3.3 Joining

Choose separated u of the more frequent sign among the `≫U/log B` candidates; take **both** u and Y from this sign subclass. There are `≫U²/log² B` ordered pairs. Discard those sharing a prime: at most `U²∑_{n>B}n^{−2}`. This leaves `≫U²/log² B` for large enough fixed B. The sign of `XY=q u Y` is negative. By §3.2 all but `O(U²/R)` have short left block. For the right block use ABH directly, since for fixed Y the map `u→−p/(qu) mod Y` on units has bounded multiplicity on the interval (`Y>U/2`). Thus for sufficiently large fixed R some pair has both lengths `O_R(log U log₂ U)`. In fact `≫_B U²` pairs survive. Glue as in §2 with the central letter uniquely largest since `p>(q U)³`; this contradicts the assumed failure. This proves the stronger form and the stated q bound.

## 4. Can one overlap, shorten, or keep just **one** output coordinate?

A successful negative three-letter word at a small split `(X,Y)` forces `X′=Y′=1`. Allowing larger wings, one can retain the displayed digit and try `x=bXY/4` when integral; the residual is `4(X′Y+XY′)/(pbXY)`. Separate terms would require `4X′|bX, 4Y′|bY`, hence `lcm(X′,Y′)|b`, and then `gcd(X′,Y′)|p`, so `X′Y′|b` in the small range. This is the contractible case of `Z68_SIGN.md` §§2–3, not an available consequence of the glue estimate. More ambitiously, keep just one coordinate from **any** of the long or short cuts and allow an unrestricted, non-polynomial completion in the other two slots. There is a separation even for this approach.

**Theorem (part A on short words unconditional; part B CONDITIONAL on ordinary Dickson for finite linear tuples; both rel. ET Prop. 1.9, Dirichlet and the internal sterile-line existence of `notes/z80/R17_WALK.md` with its dependencies).** Fix a prime `q≥83` or `q=73`. For every finite list `F⊂ℚ[P]` there are infinitely many hard primes p with least nonresidue **exactly q** for which ES holds and:

* A. No `A` giving a negative word `p/A` of length ≤3 belongs to `{f(p):f∈F}`. In particular for any bound `H=H(q)` there is no such A of the form `A=Y/X mod p` with `1≤X,Y≤H`. Taking all the §3 glues (when q sufficiently large), any fixed finite list of rational operations on their denominators modulo p — even combining overlapping words — has the same limitation. Indeed every such field expression is a fixed rational modulo p after the finitely many X,Y are selected, barring division by zero. Its least positive representative lies in a fixed finite affine list. A selection with *unbounded* arithmetic complexity as p grows at fixed q need not be of this form.
* B. **No denominator in any ES solution** belongs to `{f(p):f∈F}`. In particular any finite bound depending only on q can be imposed on sizes of both cut wings, the number of cuts used together and the arithmetic formulas (polynomials, even quasi-polynomials on finitely many classes) giving a single denominator. The list is arbitrary, so an arbitrary full two-term solver after such an output, or just retaining an affine window from a cut, need not work. The length bound in §3 is still available. No such restriction is placed on all possible uses of long words.

*Construction.* In the profinite units take a point π equal to 1 off q, nonsquare at q, avoiding all seven ET families. By positive sterile measure we can require that its q-component be irrational. By ET Prop. 1.9 **no** identity by positive rational-coefficient polynomial denominators can hold integrally on a progression through π: such a progression is primitive and its sufficiently large primes would lie in finitely many ET classes. Pass to a smaller progression through π avoiding those closed classes and use Dirichlet (`paper/es-coverings-note.tex`, Cited Theorem ET19). In particular along any prime sequence converging to π no fixed polynomial triple can work infinitely often: the equalities become identities, the eventual signs are positive, and integrality is periodic.

*A.* Take any prime sequence `p→π`. A polynomial yielding a negative HJ denominator on an infinite subsequence and of length ≤3 there would give a polynomial ES triple on a further infinite subsequence. Indeed in at most three steps the HJ recursion takes ceilings of rational functions and polynomial remainders. Each ceiling eventually agrees on residue classes with a rational polynomial: divide first, then the proper part tends to zero with fixed sign and the polynomial part takes values on a fixed grid. Pass to a subsequence fixing length, branches and residues. At length 3 the five slots give polynomial coordinates by `DEDEKIND_ES.md` Cor. 1.2 and Thm 4.5 (if a rational expression occurs, its integrality infinitely often forces it to be polynomial by the same grid argument). At length 2, `A|p+1` and its odd part d is `3 mod 4` by reciprocity and `v₂(p+1)=1`. Then `p+1=dB` gives the (★) triple `u=1,C=(d+1)/4,B` with polynomial entries. Length 1 is positive. This proves the exclusion. To insist on ES itself, impose `p≡−1 mod r` for a fresh large prime `r≡3 mod 4` at each stage, using Dirichlet; then the same boundary solution with d=r applies. The least nonresidue eventually equals q by reciprocity. Therefore this is an obstruction **between** the short glued words of §3 and the length-three goal, not a prime failure of the latter. It uses no numerical tests of three-letter coverage at particular q.

*B.* Construct a sequence `p→π` of primes such that `g(p)→∞`, where `g(p)` is the least positive `4x−p` in a solution. At stage T take all positive `k≤T`, `k≡3 mod 4`, and `x_k=(p+k)/4`. At every prime `ℓ≤3T+q+10` prescribe p sufficiently close to π to fix all valuations `v_ℓ(x_k)` (finite since `π_ℓ≠−k`); require also convergence to precision increasing with T. Write `D_k=∏ ℓ^{v_ℓ(x_k)}` over these primes. On this progression take `p` and each `x_k/D_k` simultaneously prime by Dickson. Indeed small primes have been excluded by exact valuations, and larger ones outside the period have fewer forbidden classes than residues. We may prescribe in addition `p≡−1 mod r` for a new prime `r≡3 mod 4`, `r>3T+q+10`; no `k−1` vanishes modulo r. This ensures an actual solution since r divides `p+1` and is a negative divisor at p (`DEDEKIND_ES.md` Cor. 4.6). Take p arbitrarily large, so it is hard with least nonresidue q by reciprocity.

Here for fixed k and all large T, `D_k` is constant: at primes other than q it is the corresponding prime part of `(1+k)/4`. If this k works infinitely often, the two-term test on `k/(p x_k)` gives coprime `u,v`, `uv|p x_k`, `k|u+v`. Both u and v are then from a finite list of polynomials (constant divisors times optional factors p and `x_k/D_k`), as is `p x_k/(uv)`. The two denominators are `(p x_k/(uv))((u+v)/k)` times u and v, impossible along this sequence. Thus `g(p)→∞`.

*Why polynomial coordinates of any degree are excluded.* Suppose a single coordinate `z=f(p)` occurs infinitely often. Remove one p if present, writing `z=p^δ D`, `δ=0,1`, with D a fixed polynomial on a subsequence (a rational-coefficient polynomial with nonzero constant term is eventually nonzero modulo p). The remaining two-term problem is

    k/(p D),     k=4D−p^{1−δ}>0,     (k,p D)=1.

Take `u≥v` coprime, `uv|pD`, `u+v=h k`, so the other coordinates are `h p D/u,h p D/v`.

If `D≫p²` (meaning `D≥c p²`), then `k≥3D`, `u≥3D/2`, forcing `p|u`. Write `u=p d`, `D=d W`; then `v|W`, `W≤2p/3`, `h≤2u/k≤2p/(3W)`. One of the other denominators is `hW`, with

    0<4hW−p=(h p^{1−δ}+v)/d ≪ p²/D.

This contradicts `g→∞`. The same conclusion holds when `D` is constant: necessarily `δ=1`; the two-term test with fixed k and fixed D would give a polynomial triple.

It remains that D is affine. Constant k reduces to bounded gap (`δ=0`); otherwise `k=(A p+B)/C` with fixed integers `A,C>0`. If `p∤uv`, then `uv|D`, `u≫p`, so `D/u,v` are bounded. Otherwise let `p d` be the p-divisible factor and w the other, so `dw|D`. Then `k|A w−B d`. For nonzero right side, `max(d,w)≫p`; the other factor and `D/(dw)` are bounded. For zero right side the coprime d,w have fixed ratio and are bounded. In every case u, v and `p D/(uv)` are drawn from finite lists of polynomials. Also `h=(u+v)/k` must be a polynomial on an infinite subsequence: a nonzero proper remainder tends to zero, while a rational polynomial takes values on a fixed grid. This again produces a forbidden polynomial triple. This proves the theorem, by passing to a subsequence for any fixed finite list.

The large-D **inequality** and the affine case with **nonconstant** k use no tuple hypothesis. Dickson enters at constant k to prevent arbitrary private factors from being used by the unrestricted completion. Compare the finite prefixes of `notes/z84/CAP_TO_ZERO.md` §8; this argument is for exact ES only and gives no cap lower bound. It also explains why using failure of all short words with bounded side data against the gluing estimate alone cannot be enough: at fixed q the entire collection of such cuts may be present without allowing even one polynomial output coordinate, conditional as above.

## 5. Falsifiers and gap

**Finite controls (CERTIFIED, one lane engine; no independent check).** `scripts/z86_wild.py` uses exact Python integers, verifies the full continuant, sign, inverse and HJ expansion at each tested split, and checks contraction by multiplying back the proposed three letters. Cut bounds `2≤X,Y≤64`, `max(X,Y)³<p`, `χ(X)=−1, χ(Y)=+1` in the Jacobi convention, coprime. Counts are *pairs*, not solution counts. On five specific primes it tests unrestricted two-term completion of `bXY/4` when integral via all divisors of `p x` (opposite residues modulo `4x−p`).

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
