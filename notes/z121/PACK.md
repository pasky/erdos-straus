# PACK — a seventh shift scatters losses across all six keys

## 0. Result

Result: The actual six-fibre packing test (32) of `notes/z120/RECIPROCITY.md` is negative infinitely often in **each** hard class, even with an explicit peak and even if all digits up to any fixed bound get full credit.
Label: PROVED relative to the projective lemma and score formula in `notes/z120/RECIPROCITY.md` (including `notes/z116/WINDSEMI.md` (29)), its §§3.1,6 (score positivity and peak), fixed-AP PNT, Mertens, divisor bound, Bonferroni and the clean-scale prime transfer (3) taken as stated there (z79 `WILD_ES` §8, z111 `STEER` §4: explicit formula, Landau–Page and log-free density).
Scope: A method counterexample on **soluble primes**, not a failure of ES, nor an obstruction to new nonlocal allocations or to additional decoders. Adding the two keys `t(u+w), w(t+v)` collapses the planted block and its reversal to one fibre each, of mass at most one each; such packings remain open. No priority claim.
Review: cross-model (Opus 5.5, [§§1–5](../../data/z121/xreview/REVIEW_PACK_OPUS.md), scope and detail fixes applied).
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
