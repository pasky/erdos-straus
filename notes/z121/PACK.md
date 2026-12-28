# PACK — a seventh shift scatters losses across all six keys

## 0. Result

Result: The actual six-fibre packing test (32) of `notes/z120/RECIPROCITY.md` is negative infinitely often in **each** hard class, even with an explicit peak and even if all digits up to any fixed bound get full credit.
Label: PROVED relative to the projective lemma and score formula in `notes/z120/RECIPROCITY.md` (including `notes/z116/WINDSEMI.md` (29)), its §§3.1,6 (score positivity and peak), fixed-AP PNT, Mertens, divisor bound, Bonferroni and the clean-scale prime transfer (3) taken as stated there (z79 `WILD_ES` §8, z111 `STEER` §4: explicit formula, Landau–Page and log-free density).
Scope: A method counterexample on **soluble primes**, not a failure of ES, nor an obstruction to new nonlocal allocations or to additional decoders. Adding the two keys `t(u+w), w(t+v)` collapses the planted block and its reversal to one fibre each, of mass at most one each; such packings remain open. No priority claim.
Second result: PROVED (§6, elementary) a missing subproduct forces a nonprincipal character of total absolute phase `O(log²|G|)`; PROVED (§7 rel. Lean-checked Dirichlet GRH, unrefereed, z84 `LIT_SCOUT` §2; deduction not formalized; §8 additionally rel. §§1–5 inputs and Siegel–Walfisz) an exact small-quotient reduction and a prime-factor cover criterion which makes large subfamilies of the dispersed losses themselves pay. No supply at an arbitrary prime. No priority claim; literature not checked.
Review: cross-model (Opus 5.5, [§§1–5](../../data/z121/xreview/REVIEW_PACK_OPUS.md) and [§§6–8](../../data/z121/xreview/REVIEW_PACK_OPUS2.md), fixes applied).
Triage: METHOD-CX
STATUS delta: none

Write R20 for `notes/z120/RECIPROCITY.md`.

| Screen | Application |
|---|---|
| F1 odd squares | The K₄ support is empty there (R20 §3.1, negative Jacobi sign). |
| F2 C-even / 8 | We keep the 4-spaced split, not extra multiplier parity. No implication for 8/241; 131 is outside the classes. |
| F3 composites | The selection step produces primes; the digit test pays I **or** II, not II at 4545. |
| F4 restricted | Not just (★) or the López Type A line. The obstruction even includes the latter's peak at 22, not a claim that such a peak occurs at 193, 2521 or 66529. |

## 1. Statement and mechanism

Use R20 (4): an ordered word has positive digits with

    p=(4tu−1)(4vw−1)−4tw,       N=(p−1)/4.

Its six keys in position are `tw,uv,tu,vw,t/v,w/u`. Collapse equal six-tuples to cells; `L` counts cells sharing at least one key in the same position, including self. Call a cell credited if **some splitting** has a digit dividing N or a digit ≤K, where K≥4 is any fixed integer. Set F=1 on credited cells, otherwise the maximum of the two Hardy scores over all splittings, as in R20 §15. By (29) in `WINDSEMI` and reversal the scores are positive and bounded by `1/u+1/w, 1/t+1/v`. Thus the enlargement can only increase the sum in (32).

**Theorem.** In each of the six classes `1,121,169,289,361,529 mod 840` there are arbitrarily large primes p with a peak at 22 and

    Σ_credited 1/L = o( Σ_uncredited, F≥ε 1/L ),                     (1)

for some fixed ε>0, with the right sum tending to infinity. In fact in the proof one may restrict the right sum to `F→1/b` for a fixed prime `b>max(K,11)`. Thus `Σ F²(2F−1)/L < 0`, including for the original (32). Also the maximum number of pairwise key-disjoint credited cells is little-oh of the corresponding maximum for the losses on the right (unit weights).

The new shift is

    H=4t(u+w)−1,     p+H=4vw(4tu−1).                                 (2)

Unlike the block in R20 §13, these words need not share **any** key. Fix t=b. Plant `d=4bu−1` and w independently as products of medium primes, with `H=d+4bw`. Pay for all these products simultaneously by one congruence `p≡−H mod Q`. The main difficulty is to keep unrelated words from swamping the block. Simply allowing all medium primes in Q would be expensive: we thin the pool randomly and use **also** the average over the integer H to control the new near-resonances. Both averages are for constructing counterexamples to the **six-key** test only, not for proving positivity at a prescribed prime.

## 2. A sparse pool

Take X on the unbounded clean scales of R20 (3), `Z=log X, Y=√Z, R=Y^n`, with a fixed odd `n>100000`. Constants may depend on n,b and the chosen class. Use H in `[R,C R]`, with fixed `C>(1+4b)2^n`, and write

    h=(H+1)/4,      P=(p+H)/4=N+h

when integral. Prescribe p in the chosen class and `p≡−1 mod 11b`; call this reduced class `r mod M` (`M=840·11b`). Restrict H to `H≡−1 mod 4b` such that `(r+H)/4` is odd and prime to M. In averages over H sum over these admissible H and **divide by R**, not by their number.

Use primes `Y<q≤2Y` with `q≡±1 mod 4b`, excluding divisors of `H(H+1)`. Independently include each in the squarefree product Q with probability `Y^−.499`. Thus `Q≤exp(O(Y))` even without thinning, and for every positive integer a,

    Pr(a|Q) ≤ a^−.4989                                                (3)

for large Y. Let B₀ count pairs `(d,w)` with `dw|Q`, each a product of n distinct primes, d from the minus pool and w from the plus pool, `d+4bw=H`. Then

    (1/R) Σ_H E B₀ ≥ R^(.002−o(1)).                                    (4)

Indeed start with all pairs *before* excluding divisors of `H(H+1)`. There are `≫R²/(log Y)^(2n)` giving admissible H. Impose fixed classes at 3,5,7,11 to make w equal to 1 there and d a unit avoiding `−r−4b` there (prescribe one factor of d and take all others 1 there). At 2 take each minus prime `−1 mod 8` and each plus prime `1 mod 8`, giving `H≡3 mod 8`; at b the required conditions already hold. Apply fixed-AP PNT, allowing bounded permutation multiplicity. No prime in dw divides H. If one divides H+1, on fixing that product and one of its prime factors the other product lies in one residue modulo that prime. This loses `O(R²/Y)` pairs in total. The retention probability for the rest is `Y^(−.998n)`, giving (4).

## 3. Controlling all other words

Use the following exceptional sets, including their reversals:

* **sum:** (2);
* **old:** `4vw−1=H` or `w=Hu`;
* **degenerate:** `t=v(H−(4vw−1))`.

Let U count all words outside these sets over **all integer levels** `p∈(X,2X)` with `p≡−H mod Q`. We prove

    (1/R) Σ_H E [(Q/X) U] ≤ Z^4 R^o(1).                                (5)

Here and below `o(1)` in a divisor estimate can be made arbitrarily small. The savings in the large-a cases below are fixed.

Free the largest digit, using reversal to take it t or u. Its coefficient m satisfies `m≍` the product of the other three digits and `m≪X^(3/4)` by R20 (5). Write the level `m·(free digit)−c`. For `a=gcd(m,Q)` compatibility requires `a|c−H`; there are `O(Xa/(mQ))` possibilities since `mQ<X`. Thus by (3) we need to sum over squarefree a and the three remaining digits ≤2X with

    a|m,     a|c−H,     gcd(a, 2H(H+1))=1,

with weight `a^.5011` times the reciprocal of the three-digit product. We retain only exclusions involving those three digits. Put `d=4vw−1` **in this section**. The congruences are:

* t free: `m=4(du−w), c=d`. Modulo a, `4vw≡H+1`, `w≡Hu`, `4Huv≡H+1`. Any digit fixes both others in unit classes.
* u free: `m=4td, c=d+4tw`. Allocate `a=AB`, `A|t, B|d`. Then

      t≡0, 4vw≡H+1 (A);      4vw≡1, 4tw≡H, t≡Hv (B).                   (6)

  Either v or w fixes both others modulo a. Given t, both others are fixed modulo B.

### 3.1. Small a

Bound the pool probability by (3) uniformly in H before interchanging sums. For `a≤R^1.98`, average over H first, at cost `O(1/a+1/R)` for `a|c−H`. At fixed a, the harmonic mass of triples with `a|m` and possible compatibility is `≪ Z³ a^(−1+o(1))` if at least one digit is ≥a. Indeed in the first case the linear congruence for a large digit has unit coefficient by the unit conditions above. Indeed when t is free, compatibility forces d and d+1 to be units modulo a, hence v, w and u are units. In (6) use `O(Z/A)` for t. For `vw≡1/4 mod B` the harmonic mass is `≪ Z² B^(−1+o(1))`: group `j=vw≥B/4`, using `τ(j)≤B^o(1)` up to `B²`; above that, on `[J,2J]`, summing over the smaller divisor gives `O(J log(2J)/B+√J)` splittings. There are `a^o(1)` allocations. If all three digits are <a, instead fix the triple and sum over divisors of `m≪R^6` with `a^.5011(1/a+1/R)≪1`. These bounds suffice since `1.98·.5011<1`.

### 3.2. Large a, at least one long digit

Take dyads `D≤a<2D` above the cutoff, so `H≤D^.506`. We show a summable saving in D. First suppose at least one digit is `≥D^.502`. If the other two are `≤2D`, fix them. They restrict a to `D^o(1)` choices:

* t free: a divides one of `d−H, w−Hu, 4Huv−H−1`, all nonzero by the exclusions or size.
* u free: A divides t or `d−H`, and B divides d, `4tw−H` or `t−Hv`, using in each case a pair not involving the long digit. Again all used dividends are nonzero (`4tw≠H` by parity).

These integers are polynomially bounded in D. The remaining digit is fixed mod a, so costs `O(Z D^−.502)` harmonically. This beats `D^.5011`.

If at least two digits exceed `2D`, fix a. The congruences give harmonic cost `≪Z³ D^(−2+o(1))`: fix the third digit if it determines the other two. In (6) if the large pair is v,w, t costs `O(Z/A)`, v costs `O(Z/B)` and w costs `O(Z/a)`. Summing over `O(D)` moduli suffices.

### 3.3. Short triples

Now all three digits are below `D^.502`. The following counts are over the whole a dyad, *before* the factor `a^.5011`.

**t free.** Write `4vw−H−1=k a`, `Hu−w=j a`. The exclusions and sizes give `1≤j,k≤D^.01`, `u≥D^.494`, `vw≥D/4`. But

    w(4jv+k)=j(H+1)+kHu.

Thus for fixed H there are only `D^(.522+o(1))` possibilities: choose u,j,k, then a divisor w, recovering v and a. The harmonic cost is more than sufficient.

**u free.** Use dyads with lower endpoints T,V,W for t,v,w. The sum exclusion gives

    d+4tw−H=k a,      1≤k≤D^.005,      W, max(T,V) ≥ D^.497.            (7)

The last inequalities follow from `4w(t+v)>a`. We prove harmonic cost `≪D^−.509` up to dyadic logarithms, allowing the H average.

First suppose `R<D^.47`, so `H≤D^.471`. The integer `j=t(t−Hv)/a` is nonzero by (6) and the old exclusions. Eliminate a:

    j(4w(t+v)−H−1)=k t(t−Hv).

Hence `t+v` divides **both** `(H+1)(j+k t²)` and `(H+1)(j+k v²)`. Neither vanishes: the respective equalities would give `4tw=H` or the degenerate exclusion `t=v(H−d)`, by expansion. Choose the shorter of t,v, choose k and `0<|j|≪T(T+HV)/D`, and use the divisor bound to get the other digit; w and a follow. Dividing by TVW, the bound is

    ≪ D^(.005+o(1)) T(T+HV)/(D max(T,V) W) ≪ D^(−.519+o(1)).

It remains to consider `R≥D^.47`. Write

    t=A r₁,   d=B s,   t−Hv=B e,   e≠0,
    kA=4w e+(H+1)s,       A(kv−r₁s)=e+v s.                            (8)

For `A<D^.1`, `B>D^.9`, `s, |e|≤D^.115`. Choose t,k,A,s,e. These determine w by (8), then B up to `D^o(1)` choices since `B|4tw−H`, and v follows. This costs `≪T D^(.335+o(1))` choices. Since `VW≫B>D^.9` up to constants, this suffices even for fixed H.

For `A≥D^.1`, `B≥D^.498`. Necessarily `v≥D^.02`: otherwise `|e|+vs<D^.06` by the sizes in (8), forcing `e+vs=0`, exactly the degenerate case. So `WV≥D^.516`, `d≫H` with ratio tending to infinity. Split A into dyads of lower endpoint A₀ (cut at `D^.1`). Fix v,w, then `B|d`, k and `r₁≪T/A₀`. Now

    H=d+A(4w r₁−kB).

The coefficient has size `≍WV/A₀` whenever there is any admissible A. This is the step using the average: **all** `H∈[R,CR]` together allow `O(1+R A₀/(WV))` choices of A. Divide by R and TVW. The resulting bound is

    ≪ D^(.005+o(1)) (1/(A₀ R)+1/(WV)) ≪ D^(−.511+o(1)).

This completes the short triples. The estimates absorb `D^.5011` and sum geometrically over large dyads (with at most `O(Z³)` harmonic factors in §3.2), proving (5).

## 4. One prime keeping the block

By (4) and (5), averaging `B₀−R^.001 (Q/X) U` gives a choice of H,Q with

    B₀≥R^.0019,       (Q/X) U≤R^−.001 B₀.                               (9)

Indeed `Z=R^(2/n)` and the total averaging mass is ≤C. Keep primes `X<p<2X` with

    p≡r mod M,       p≡−H mod Q,       every prime ≤H dividing P divides Q.      (10)

There are `≫X/(Q Z log H)` such primes uniformly. Here are details to specify the transfer cost. The two fixed prescriptions are coprime reduced ones, and already exclude small divisors of P at primes of M. For every other prime `l≤H`, `l∤QH`, delete one unit class `p≡−H mod l`; primes of H cannot divide P. The survival product under independent uniform units is `δ≫1/log H` by Mertens. Use lower odd Bonferroni truncation through degree `J≍log log H` with a sufficiently large constant. Its mean differs from δ by `o(δ)` on the prescribed fibre: bound by the degree-J elementary symmetric sum, at most `(O(log log H))^J/J!`. For this truncation S and survival event A, `S≤1_A` gives `S⁻≤1_A−S`, hence `E|S|≤ES+2E(1_A−S)=δ+o(δ)`. After multiplying by the fibre indicator both means acquire the factor `1/φ(MQ)`. All moduli in this signed combination of unit classes are `≤MQ H^J=X^o(1)`. R20 (3) bounds the error in its smoothed prime-log sum by `IX/5` times the **absolute first moment of the combination**, not the sum of absolute coefficients. This gives the claimed lower bound by boundedness and positivity of the smooth weight (nonnegativity suffices).

Over all integers in the progression the sum of `τ(N)` is `≪(X/Q)Z`: `gcd(Q,H+1)=1`, so divisors `≤√X` of N cost at most `O(1+X/(Q·divisor))` each. By this bound, (9) and Markov, one prime satisfying (10) has

    τ(N)≤Z⁴,       # nonexceptional words at p ≤ R^−.0009 B₀.             (11)

The peak is automatic: `p≡−1 mod 11` in these classes gives `p=88t−23` for an integer t, the word `(t,1,6,1)` with `y=22` (R20 §6).

## 5. All competitors and all splittings at this p

Every divisor `D≤H` of P is congruent to `±1 mod 4b` by (10); in particular if `D≡3 mod 4` then `D≡−1 mod 4b`. Also `b∤P N`. The degenerate set of §3 is empty: `t=v(H−d)` with `d=4vw−1<H` would give

    p+H=d(H−d)(4uv−1).

Then `d|P`, whence `b|H−d`, impossible.

The old set lies on four single-key fibres, including reversals. Thus its total contribution to the left of (1) is ≤4: for any such fibre of q cells each has `L≥q`. Moreover, for a cell outside it the set contributes at most an absolute constant to L. Indeed the old key and a distinct shared key fix at most two cells by R20 §15, part 2.

For a sum word in orientation (2) we have

    t|h,    u+w=h/t,    d=4tu−1<H,    P=d w v.

Thus `d≡−1 mod 4b` and `b|tw`. Since `w|P`, this forces `b|t`. In particular t neither divides N nor is ≤K. And `v≫X/H²` cannot divide N since it divides P and is larger than h. A credit therefore fixes u or w among at most `K+τ(N)` choices, giving `O(τ(h)(K+τ(N)))` credited sum words in both orientations. This counts **all** possible splittings: (2) is a condition on `tu+tw`, invariant in a cell, and its reverse is likewise invariant.

At **any one** of the six keys in either orientation there are `O(τ(h))` sum words. Indeed fix `t|h`. Then `u+w=h/t` and the keys `tw,tu,w/u` determine w, `vw=P/d` determines u, `t/v=tdw/P` gives a quadratic, and `uv=uP/(dw)` also gives a nonconstant quadratic equation after clearing. Reversal permutes the keys.

Finally every pair from §2 gives a sum word

    (b, (d+1)/(4b), P/(dw), w).

These are distinct cells (different `bw`). They have no other splitting: `gcd(b,v)=1` by (10) and `gcd(u,w)=1` since `w|Q` and `u+w=h/b` with `gcd(Q,H+1)=1` (R20 §15). Since `d,w∈(Y^n,2^nY^n]`, both are `≍R` with n fixed. None lies on an old fibre: `tu<h`, `vw>h`, `t/v<1` and `w/u=O(1)<H`. Uniformly the score on `(t,v)` tends to `1/b` and the other to zero. Indeed

    1−R_x=16u²tv(t−1)(v−1)/(4tuv−t−v+1)²

and `u,w,v→∞`. Discard the credited sum words and every planted cell sharing any key with a nonexceptional word. The latter discards at most `O(τ(h) R^−.0009 B₀)` cells by (11) and the one-key bound. Thus `B₀−o(B₀)` planted cells remain, each with `L≪τ(h)` **against the whole population**. Their reciprocal-L mass is `≫B₀/τ(h)`. Greedy deletion also gives `≫B₀/τ(h)` pairwise disjoint uncredited cells.

The entire credit mass is at most

    4 + O(τ(h)(K+Z⁴)) + R^−.0009 B₀ = o(B₀/τ(h))

by (9), `τ(h)=R^o(1)` and `n>100000`. Even the cardinality of **any** disjoint packing of credited cells obeys the same bound, since the four old fibres give at most four members. This proves (1), including the disjoint version. All other uncredited terms have `F≤2/(K+1)<1/2` and cannot help (32). ∎

## 6. A nonlinear repair: inverse theorem with **absolute**, not squared, phase

The seventh shift suggests using the prime **occurrences** of P as the allocation units. Key-disjointness does not control the number of times one such occurrence is requested. The next lemma allows a common reserve for all the relations, rather than a new supply per proposed repair. The lemma itself does not use K₄ words or their six keys.

**Lemma.** Let G be finite abelian of order `g≥2`, and `a_i` any list in G, repetitions allowed. Write `χ(a_i)=exp(2πi θ_{χi})`, `−1/2<θ_{χi}≤1/2`. If the products of subsets of the list fail to cover G, some nonprincipal character satisfies

    Σ_i |θ_{χi}| ≤ 10⁶ log²(2g).                                      (12)

These are **positive** subproducts. Independent fair coins alone give the familiar squared-phase bound (compare `notes/z112/GAIN2.md` §4 and `Z72_PAIR_PHASE.md` for a sharp two-factor signed result). The point of (12) is that many tiny phases can now force coverage even if their squared sum tends to zero.

**Proof.** Put `l=log(2g)`. Suppose (12) fails for all nonprincipal characters. We construct a law on subsets with every nonprincipal Fourier coefficient smaller than `1/g` in modulus; inversion then proves the assertion. Call a nonprincipal character weak if `Σ_i θ_{χi}²<32l`.

Take a maximal dissociated list of weak characters `ψ₁,…,ψ_r`, i.e. all its subset products are distinct. Thus `r≤log₂ g` (base 2) and every weak character is a product of the ψ's with exponents in `{−1,0,1}`, by maximality. If there are no weak characters the fair-coin law suffices by `|cos πx|≤exp(−2x²)` on the phase interval. Otherwise put `z_i=(θ_{ψ₁i},…,θ_{ψ_ri})`. Set aside exceptional i with `‖z_i‖₂²≥1/(9r)`. There are at most `288r²l`, hence the total absolute phase lost by **any** weak character is at most `96rl` by Cauchy. On all other indices each weak character has

    θ_{χi}=c_χ·z_i,        c_χ∈{−1,0,1}^r,

as a real equality, since the dot product has absolute value <1/3.

Assign the exceptions to the reserve, and each other i independently to the reserve with probability 1/2, otherwise uniformly to one of `B=⌈256l⌉` blocks. Fix an assignment with

* squared phase on the reserve ≥`8l` for each nonweak nonprincipal character;
* absolute phase on **every** block ≥`16r` for each weak character.

Indeed in the first test use weights `4θ²≤1` of expected sum ≥`64l`, in the second weights `|θ|≤1` of expected sum ≥`(10⁶l²−96rl)/(2B)>1900l` per block. The independent bounded-summand Chernoff half-mean bound `exp(−mean/8)` and a union bound over `g(B+1)` tests give existence (sum the first bound over just g).

Use independent fair coins on the reserve. For each block separately take the convex body

    K = {Σ_i b_i z_i : |b_i|≤1/4}

in its span, sums here over that block. Take U uniform in K and choose one representation b of U (measurably, e.g. triangulate the polytope and interpolate fixed lifts of the vertices). Conditional on b use independent coins with inclusion probabilities `1/2+b_i`. Different blocks and the reserve are independent.

Fix a weak χ on this block and put `s=Σ |θ_{χi}|`, `D=Σ θ_{χi}²`. The maximum of `c_χ·v` on K is `s/4`. Translate K by `(2/s)v` for a maximizing v. The two copies overlap in at least the fraction `(1−2/s)^r` by convexity: the intersection contains `(1−2/s)K+(2/s)v`. The translation reverses the exponential of `c_χ·U`, so its mean has modulus at most `1−(1−2/s)^r≤2r/s≤1/8`.

For `D<1/64` replace the random sum of the included phases by its conditional mean `Σ θ_{χi}/2+c_χ·U`. This changes the characteristic function by at most `2π² D/4` by Taylor's inequality and the conditional variance bound. For `D≥1/64` each conditional coin with probability q in `[1/4,3/4]` gives squared Fourier modulus `1−4q(1−q)sin²(πθ)≤exp(−3θ²)`. In either case the block coefficient has modulus at most `exp(−3/128)`. Thus weak coefficients are at most `exp(−6l)`, the others at most `exp(−16l)` by the reserve. ∎

## 7. A pointwise small-quotient reduction, and how the sum shift can pay

Use Dirichlet GRH as scoped in `notes/z84/LIT_SCOUT.md` §2 (external Lean verification reported, unrefereed; deduction here not formalized). Let `H≥3` be odd, `G=(ℤ/H)×`, `Y≥3`. Suppose a given integer P prime to H is divisible by a set S of M distinct primes in `(Y,2Y]`, with

    M ≥ C √Y log²(2HY)                                                (13)

for a sufficiently large absolute C. Here M is a count, not the progression modulus of §2.

**Theorem.** There is a subgroup J of index `j≪Y/(M log Y)` in G containing at least `M/2` of these primes modulo H such that **every** element of J is a product of a subset of `S∩J` (notation for the primes mapping into J). Consequently a target is attained by a divisor of P iff it is attained modulo J. Likewise for ratios `a/b` with `ab|P`.

**Proof.** The GRH prime character bound for each nonprincipal character mod H on this band is `O(√Y log²(2HY))` by the standard explicit formula and partial summation, including omission of primes dividing H. Thus for any subgroup of index j the count of **all** band primes mapping into it is

    ≪ Y/(j log Y)+√Y log²(2HY)                                       (14)

by character orthogonality. For a character of order m>1, primes whose absolute phase is ≤δ, `0<δ<1/8`, number

    ≪ (δ+1/m) Y/log Y + √Y log²(2HY).                                 (15)

Indeed use the Fejér kernel `|Σ_{0≤a<L} exp(2πi aθ)|²/L` with `L=min(m,⌊1/(4δ)⌋)`. It is `≫L` there, and every nonconstant mode is nonprincipal.

Start with J=G. As long as subproducts from `S∩J` do not cover J, take the character of J from (12) and replace J by its kernel. Suppose at least `M/2` primes remain before this step. Extend the character to G by finite abelian duality; extension also follows by adjoining one element at a time and taking a root of the prescribed value on its least power in the subgroup. At least `M/4` primes have absolute phase `≤δ=4·10⁶ log²(2H)/M`. In (15), δ is <1/8 and the δ term and error together are <M/8 by (13) with C large. Hence the extension has order `≪ Y/(M log Y)`, as does the step index r. The loss of primes at this step is at most `10⁶ r log²(2H)`, since each nonzero phase on J has size ≥1/r. Thus at least `M/4` remain even after the step. By (14) the **cumulative** index j is `≪Y/(M log Y)`. As the sum of step indices ≥2 is at most their product, the total loss so far is `≪ j log²(2H)<M/2`. This closes the induction and proves the subgroup assertion at termination. For a hit in the quotient, delete all occurrences of the retained primes from the witness, without affecting its image. Correct the residual element in J by a subset of those primes. This also proves the statement for signed ratios, with no reuse. ∎

**Use at the seventh shift.** Fix p prime `1 mod 4`, `H≡3 mod 4` coprime to p, `P=(p+H)/4`. In G the target is −1: `ab|P`, `H|a+b` gives the triple `(P, paDE, pbDE)` with `D=P/(ab), E=(a+b)/H`. This split does not require the extra parity for 8. At an odd square in place of p, each odd prime factor of P has Jacobi symbol +1 modulo H by reciprocity, as does 2 if present (`H≡7 mod 8`); thus it cannot pass. This sufficient split is not claimed at composite 4545 or on a restricted line at the F4 controls.

At H satisfying (13) in the sense above, one can spend relations

    d_i+4t_i w_i=H,       t_i|(H+1)/4,       ∏_i d_i w_i | P,          (16)

in positive integers, for instance from words in (2). If H is a prime power, `j−1` such relations suffice, in particular `C′Y/(M log Y)` suffice for an absolute C′. Indeed `t_i|(H+1)/4` for every word in (2). Then `(t_i/H)=+1` by reciprocity (an even t requires `H≡7 mod 8`). Each `d_i/w_i=−4t_i` in G is nonsquare, hence generates a subgroup containing −1 since G is cyclic. More generally one needs only this latter property, also at composite H. Optional multiplication by these ratios in the quotient grows the set of attainable products by at least one per step until the target is reached: a stabilized set contains the subgroup generated by that multiplier. The quotient theorem lifts the hit. It is the product condition in (16), **not** key-disjointness, that budgets these multipliers. Alternatively if H is prime, `(p/H)=−1` and `(H−1)/2` has no prime divisor ≤`C′Y/(M log Y)`, the quotient has order ≤2 and P itself hits the target there; no relations are needed.

**Prime-factor cover criterion.** At prime-power H use any family of the relations `d+4tw=H`, `t|(H+1)/4`, `dw|P` with **all** primes of dw in `(Y,2Y]`. No joint divisibility is required here. If every set of primes meeting every dw has size ≥`C √Y log²(2HY)`, then some squarefree product of the incident primes is `−1 mod H`. Indeed the *distinct* incident nonsquare primes form a cover since `d/w` is nonsquare. Apply the theorem to those primes. J contains at least one retained nonsquare prime, hence contains −1 since G is cyclic. Thus −1 is a subproduct of distinct retained primes. In particular a fractional packing of this size with unit capacities on the **primes**, not the keys, suffices, by summing the capacity constraints of any cover.

Compare the distinct-product/Kneser packing in `notes/z84/WORD_SIGN.md` §1. Here even for H a very high fixed power in Y we need only slightly more than √Y primes, with an explicit quotient left. This is a pointwise test, not a proof of supply. For example (13) at a growing H already forces `log P≥M log Y≫log² H`, prohibitive for `H≥p^δ` with fixed δ>0. Nor do the many cells in (1) automatically give (16) with comparably many factors: an individual medium prime can occur in many cells.

## 8. The repair works even on arbitrary large subfamilies of the counterexample

**Claim.** With §7's additional GRH input we can take the shift H in §§1–5 prime. Among the `B₀−o(B₀)` surviving uncredited planted cells in §5, take **any** subfamily of size ≥`B₀ Y^−.0001`. Then the prime-factor cover criterion applies to that subfamily: there is an ES solution of 4/p with first denominator P using only its incident primes for the opposite divisor (§7). Here `b|h`, H is prime `≡3 (8)`, `p≡1 (8)`, `dw|Q|P` with Q odd, and `gcd(P,H)=1`. This is a joint decoder at the **new** shift, not a way of forcing some cell to pass the old digit test.

### 8.1. Making H prime

We justify (4) with H restricted to primes. In §2 choose the fixed residue classes so that at `l=3,5,7,11` one has `d≡2r` and `w≡−r/(4b)` modulo l instead of `w≡1`. Thus `H≡r mod l` is a unit with `l∤(r+H)` as needed. The prescriptions at 2,b are unchanged. Fix one class mod M for each of the 2n factors consistent with these product classes. We need `≫R²/(log Y)^(2n+1)` pairs giving prime H before thinning; the `O(R²/Y)` exclusion still suffices.

Here are the circle method details. Allow repeats initially. With `e(x)=exp(2πi x)`, let `D(α),W(α)` sum `e(αd),e(αw)` over ordered products of primes in those classes; `T(α)=Σ_{l≤CR prime} (log l)e(αl)`. Integrate `D(α) W(4bα) conj(T(α))` on the circle. Put `F=(log R)^(10n+20)`. Use disjoint major arcs `α=a/q+β`, `(a,q)=1, q≤F, |β|≤2F/R`.

On the complement Dirichlet approximation gives `F<q≤R/F`, `|α−a/q|≤1/q²`. Write D as a bilinear sum with lengths `U=2Y, V=(2Y)^(n−1)` and bounded coefficients (bounded permutations per product). By Cauchy and a geometric sum,

    |D|² ≪ UV (U + Σ_{1≤h≤V} min(U, 1/‖αh‖))
          ≪ UV (U + (1+V/q)(U+q log(2q))).

Here `‖·‖` is distance to an integer; use blocks of length `⌊q/2⌋`, with spacing at least `1/(2q)`. Thus `|D|≪R √(log R/F)`. The other two factors have L² norms `O(√R log R)` by Parseval. The minor arcs give `o(R²/(log Y)^(2n))`.

On major arcs use prime distribution in unit classes modulo `lcm(M,q)` (Siegel–Walfisz suffices since `MF=(log Y)^{O(1)}`) and partial summation. The main term of D is

    E[e(a d/q)] · R/(φ(M) log Y)^n · I_Y(βR),
    I_Y(z)=∫_[1,2]^n e(z∏x_i) ∏(log Y/log(Y x_i)) dx.

The expectation uses independent uniform lifts of the prescribed classes to units modulo `lcm(M,q)`. The term for W uses its classes and `4ba,4bβ`; that for T is `μ(q)/φ(q) · R ∫₀^C e(βR x) dx`. Each error is `O_A(R/log^A R)` for any fixed A: on replacing one variable at a time the variation loss is `O(1+|β|R)=O(F)` with all others frozen, the number of classes polynomial in F and the single prime sum saves an arbitrary fixed log power in Y (in R for T). As the arcs have total length `O(F³/R)` their combined error is negligible.

After scaling by `R²/(φ(M) log Y)^(2n)` the real integral tends to 1. Indeed all three transforms at the rescaled variable are `≪1/(1+|z|)` by integration in one coordinate, and in the limit the sum of the two product variables (second scaled by 4b) lies strictly inside `(0,C)`; use Fourier inversion of the convolution. The arithmetic factor is absolutely convergent: only squarefree q contribute, and CRT gives local factors `1−1/(l−1)²` for `l∤M` (each product uniform on units; sum over reduced numerators), `1+1/(l−1)` for `l|M` (the sum `d+4bw` fixed and a unit). The product is strictly positive. Removing repeated prime choices costs `O(R² log R/Y)` in the weighted count. Divide by the maximum weight and the bounded permutation multiplicity to get the required pairs.

### 8.2. The allocation

Let A count ordered pairs of retained pairs at the same H (diagonal allowed) sharing at least one prime in dw. With §2 normalization over prime H,

    (1/R) Σ_H E A ≪ R^.004 Y^−.501.                                   (17)

Indeed fix a first pair, then `g=gcd(d,d′), f=gcd(w,w′)` among boundedly many divisor choices. There is no cross-sharing between the plus and minus pools. If s primes are shared, `gf≥Y^s`. For distinct pairs the nonzero difference `d−d′=4b(w′−w)` is a multiple of gf, giving `O(R/Y^s)` choices, hence `O(R³/Y^s)` ordered pairs before thinning over all H. Retention costs `Y^(−.499(4n−s))`. Sum over `1≤s≤2n`; the diagonal contributes `O(R^.002)`, absorbed since n is large.

Select in §4 by averaging instead

    B₀−R^.001 (Q/X) U−Y^.2504 √A.

Equation (17) and Cauchy make the new cost `O(R^.002 Y^−.0001)`, negligible in (4) since n is fixed and its loss is only logarithmic. Thus (9) holds with `B₀≥Y^.2504 √A`. For any indicated surviving subfamily, assign each member to one of its primes in an arbitrary cover. The sum of squares of the loads is at most A. Hence by Cauchy the cover has size at least

    (B₀ Y^−.0001)²/A ≥ Y^.5006.

This exceeds the threshold (13) because `H≤CY^n`. Apply §7. ∎

**Gap.** The construction has many incompatible losses if charged by the old six keys, yet enough *joint* factor supply for the new decoder. At a prescribed p we have no lower bound for such a cover number, or even for existence of a sum word. A loss-to-credit proof has to handle sparse families too.
