# BRACE — programming exactly which shared primes are one copy short

## §0

Result: A p-free doubled-budget word is private on each moving face; a collision **between** X and Y at coprime labels forces an actual Type I payment by Vieta descent. Nevertheless at selected soluble primes in the hard class `p≡1 mod 840`, `(log p)^{1−o(1)}` negative prime labels can miss on **all three actual faces**, even with a common prime reserve per moving face and almost every pair sharing a unique one-copy repair on X and likewise Y; every repair and reserve prime itself misses even with doubled budgets.

Label: PROVED elementary §1 (output as in [z134 VEER](../z134/VEER.md) §6); finite countertest at 649321 CERTIFIED (inline Python; independent Opus replay of all six slots using the same engine, not a second implementation, [review §2 item 1](../../data/z135/xreview/REVIEW_BRACE_OPUS.md)); §§2–6 CONDITIONAL on GRH for Dirichlet L-functions (verification report as in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2, unrefereed), using the classical GRH prime-count estimate in progressions, PNT in fixed progressions, CRT, quadratic reciprocity, the ordinary divisor and totient bounds, cyclicity at primes and elementary finite geometry. No priority claim.

Scope: At **one prescribed prime**, §1 constrains what joint failure can look like; no supply. The construction chooses p **last** and rules out an inference from shared actual costs, full generation, near-tight local load and testing the repair labels themselves. Not a whole interval, not a closed graph under arbitrary prime divisors, not a counterexample to ES. The word used for repair may vary at every row.

Review: Internal hostile cross-lab [Opus 5.5](../../data/z135/xreview/REVIEW_BRACE_OPUS.md) `fda64adb2` on `e8f791111`, ACCEPT-WITH-FIXES. All main deductions §§1–6 by hand (orders of magnitude in §§4–6); replayed 649321 including the common word and separate ★, 291,733 reduced descent words (1,348 coprime cross-pairs), and incidence on PG(2,2) and PG(2,3) with the digit ranges in review §2. No end-to-end array instance, explicit constants, independent VEER (8) or GRH literature audit, review of SS8/ANCHOR comparisons or priority check. These clarifications not separately reviewed.

Triage: METHOD-CX.

STATUS delta: none.

|Screen|Check|
|---|---|
|F1 odd squares|The selected labels and all repair primes have negative sign at p. At a coprime odd square even doubled budgets have only positive Jacobi sign at these labels (VEER §§4,6; keep the square as one letter). For §1’s enlarged collision test see the direct square check below.|
|F2 numerator eight|The receiving slots, the factor 4 in the privacy bound and the odd budgets at labels `3 mod 8` use four. No prediction for 8/131 or 8/241.|
|F3 composites|Prime p supplies a single letter; no conclusion for 4545.|
|F4 restricted|No restricted assertion at 409,2521,3361. A separate ★ is planted, not inferred.|

**Notation by section.** X, Y, S name faces throughout, except that S paired with R in §1 is a second label and Y in §6’s size estimates is a real parameter. `B(w)` is always cost. In §1’s descent B is a squarefree part, F the sum of numerator and denominator, D a divisor of N, u the quotient `jt/S`, U the factor j and H the residual numerator `(RS−1)/4`. These letters reset after §1: D is the root budget `Z/M`, B the incidence matrix in §3 and (7), `u_j` private primes, U and H scales in §§4–6, and F the tail `N/P`. Only in ★ notation do u and B denote the two outer parameters.

## 1. At the prescribed prime: exit, polarity and privacy

Let `p≡1 (8)` be prime. Use `1<R<p` (Y also allows `R≥p`), `R≡3 (4)`, and positive rationals w in lowest terms, of cost `B(a/b)=ab`. The budgets Z are

    X: p N, N=(p+R)/4;     Y: N=(pR+1)/4;     S: p(R+1)/4.

**Exit.** We have `(R,Z)=1` on X and S since `R<p`, and on Y for every allowed R. One `w≡−1 mod R` with `B(w)|Z` pays, without a credit guard. Indeed `R/Z=4/p−1/x` with `x=N,pN,Z` respectively; the remaining two denominators are `Z(1+w)/R,Z(1+1/w)/R`. Conversely any split of `R/Z` into `1/y+1/z` gives `(Ry−Z)(Rz−Z)=Z²`, both factors positive, so `w=(Ry−Z)/Z` works: it is `−1 mod R` and each absolute prime valuation is at most that of Z. Call `w≡−1` with `B(w)|Z²` a doubled word. The missing input is just one such word without excess: we do not even assume that doubled words exist. For a VEER root `r²≡−M`, `B(M)B(r)|Z`, the ratio `r²/M` is a doubled word. Define the **repair set**, with no frequency or ordering restriction, by

    E(Z,R) = {q prime dividing Z : some w≡−1 mod R has B(w)|q Z}.

We use this at misses; the extra copy is not part of a payment. For the collision theorem alone, **enlarge** the p-free doubled-word condition to `B(w)|4N²` (still `w≡−1`); this extra 4 allows the full pair of slots, not just triples scalable down by four.

**Polarity.** Under failure at p no negative prime q (`(q/p)=−1`) can divide both moving budgets at the same R. Otherwise `q|N_X,N_Y` (p does not divide `N_Y`), so `p²≡1 mod q`. By reciprocity q must be `3 mod 4` and `p≡−1 mod q`, giving payment at S with label `q≤N_X<p`. More generally, if R and q are both negative primes `3 mod 4`, then `q|N_X` or `q|N_Y` at R precludes R in **either** moving budget at q: `(q/R)=(−R/q)=(p/q)=−1` (for Y use the inverse), whereas `(R/q)=+1`. For the reverse claim take `q<p`.

**Theorem (whole word, not just a large factor).** The two descents are unconditional, allow composite labels and do not assume failure at p. On X or Y separately, the *same* enlarged word cannot occur at two distinct labels. Between X at R and Y at S, if `(R,S)=1`, even one common enlarged word forces an actual payment, **at both those slots in the same triple**. More generally the latter assertion holds if the sum of numerator and denominator is divisible by `RS`, and that version is an equivalence (below). Only the following consequence uses failure, polarity and prime labels: under failure at p each **unenlarged** p-free doubled word occurs at most once in the union of X and Y over prime labels: at the same prime label R the word's negative Jacobi sign requires a common negative prime, excluded by polarity. Indeed `(q/R)=(q/p)` for odd q dividing either N by reciprocity, also for 2 since its occurrence requires `R≡7 mod 8`. This supplements [SS8 Lemma 2.3](../../SYNTHESIS_SPARKS8.md), even for words built entirely of small primes. It does **not** make a repair prime private.

**Proof.** In lowest terms write `w=A P²/(B Q²)`, with A,B squarefree. Put `C=ABPQ`, `F=A P²+B Q²`. Thus `C|2N` at either occurrence, and each label divides F and is coprime to `4C`. Use `D=C/(C,2)` so `D|N`, and `κ=4D/C∈{2,4}`. For the unenlarged test one can instead take `D=C, κ=4` throughout. We use S below as a second label, not a face.

*Same face.* Suppose `R>S` and put `R−S=4Dj=κCj`, `j≥1`, by the two divisibilities (for Y invert p). Write `F=tR`. Then `S|κCjt` and `(S,κC)=1`, so `u=jt/S` is a positive integer and

    A P²+B Q² = κ A B u P Q S + (u/j) S².                            (a)

There is no positive integer solution P,Q,S of (a) with `S≡3 mod 4`, `(S,ABPQ)=1`, `4|κABPQ`, at these fixed A,B,u,j,κ. Take one minimizing `P+Q+S` and by exchange of names take `A P²≥B Q²`. Put `c=P−κBuQS`, nonzero since `S∤P`. If `c<0`, then

    A P(−c) = B Q² − (u/j) S² < A P².

Replacing P by `−c` is a Vieta flip preserving (a), the gcd and the parity of P, a contradiction. If `c>0`, put `d=S−κABj c Q`. Direct substitution gives

    A c²+B Q² = (u/j) S d = κABu c Q d + (u/j)d².

Thus `d>0`, and `c,Q,d` is a smaller solution: `c≡P mod 2` gives `4|κABcQ` and `d≡S mod 4`, while `(S,c)=1` and `(d,ABcQ)=(S,ABcQ)=1`. Neither step requires the changed integers to divide the original budgets.

*Opposite faces.* Here `RS=1+4Dj=1+κCj` with `j≥1`, since `p≡−R` and `pS≡−1 mod 4D`. Use `RS|F` (automatic under coprimality): `F=aRS` for a positive integer a. We show `j|D` using

    A P²+B Q² = κABja P Q + a.                                      (b)

Once more order `A P²≥B Q²`. For `c=P−κBjaQ` we have `A P c=a−B Q²`. Positive c is impossible since then `P>κBjaQ>a`. If c is negative replace P by `−c<P`, preserving (b) and preserving both coordinates modulo `κj` up to sign. Repeat, switching the role of P and Q as necessary. The descent ends at zero c, hence one coordinate there is a multiple of `κj`. So one original coordinate was as well, proving `κj|C` and thus `j|D`. In fact `a=1`: the flips preserve `(AP,BQ)=1`, so at `P=κBjaQ` we have `B=Q=1`, `a=B Q²=1` (or the symmetric case).

Set `G=D/j`, `U=j`, `V=N_Y(S)/D`. Then `4GU²+1=RS`, `4GUV=pS+1`. Hence `S|U+V`, and `m=(U+V)/S` gives the three denominators

    GUm=(p+R)/4,               pGUV=pN_Y(S),                GVm.

Here `U<V` since `R<p`; direct substitution gives `4/p`. In the unenlarged case `4|G` by `4j|C` so the result would even give `16/p`. There is no such common divisor guarantee in the enlarged argument (`p=17,R=3,S=7,w=20` gives denominators `5,510,30`). At odd square inputs coprime to both labels the same argument cannot produce the triple: `G` divides `N_Y(S)` so has positive Jacobi sign at S by VEER §4, whereas `4GU²≡−1` requires negative sign.

*Converse.* Write `H=(RS−1)/4`. The residual after both slots is `H/(N_X(R) N_Y(S))`. A payment implies `H|N_X N_Y`; since `N_Y=S N_X−H`, `(H,S)=1`, this implies `H|N_X²,N_Y²`. Now the integer `4H` is an enlarged word at both labels, with `F=RS`. Thus the test with `RS|F` catches exactly the pairs admitting payment. It is the descent that allows a fractional word or merely a multiple of RS to be used, not a supply of such coincidences. ∎

**Noncoprime countertest.** At `p=649321≡1 mod 840` take `R=79, S=6083=79·77`, `w=191²/17`. Then `F=36498=6S`, `17·191` divides both `N_X(R),N_Y(S)`, and even the **unenlarged** word is common. Yet all three slots at both labels miss. There is ★ elsewhere (`u=4,B=6835,C=6`). Here is a full finite check (Python, divisor residues of Z; two divisors in opposite classes are equivalent to an affordable word after cancellation).

```python
from math import isqrt
p = 649321
assert all(p % q for q in range(2, isqrt(p)+1))
for L in (79, 6083):
    for z in (p*(p+L)//4, (p*L+1)//4, p*(L+1)//4):
        d = {1}
        q = 2
        while q*q <= z:
            v = 0
            while z % q == 0:
                z //= q
                v += 1
            d = {x*pow(q,j,L)%L for x in d for j in range(v+1)}
            q += 1
        if z > 1:
            d |= {x*z%L for x in d}
        assert not d.intersection(-x%L for x in d)
        print(len(d))  # 39,14,9; 8,48,18
```

## 2. Simultaneous countertest to pooling

Let s run through sufficiently large primes, `h=s+1`, `n=s²+s+1`, and let t be the next prime after n, so `t∼n`. There are primes `p≡1 mod 840` with ★ and the following two sets of primes, all `3 mod 8`, all negative at p:

* `𝒬=𝒬₀∪{M_X,M_Y}` of size `nt+2`, at scale `exp(s⁴)`, with `nt` repair primes in `𝒬₀` and two distinct reserve primes;
* `𝓡` of size `t²⌈exp s⌉=(log p)^{1−o(1)}`, at scale `exp(s¹⁰)`.

Scales mean between the indicated number and twice that number. All these primes are below p. For **every** label in `𝓡∪𝒬` all X,Y,S miss, even allowing every factor. For each of these budgets a single prime in the budget generates the whole unit group. All S and all budgets at labels in `𝒬` miss even doubled.

At each R in `𝓡`, X and Y have **disjoint** repair sets of size n in `𝒬₀`. On either face each q in `𝒬₀` belongs to exactly `|𝓡|/t` repair sets. For `1−o(1)` of the ordered pairs of rows in `𝓡`, their X sets meet in exactly one prime and so do their Y sets. Every q in a repair set has valuation one in that budget. There are no other one-copy repairs, even at unprogrammed large primes. In fact **every** doubled word must overspend a designated q.

Use the **same M for all** R in `𝓡` on a given face: `M=M_X` on X and `M=M_Y` on Y. Then `M∥Z`, and writing `D=Z/M`, the **entire** set of integral roots `r|D, r²≡−M mod R` consists of n squarefree divisors. Their uniform law has maximum prime incidence `h/n→0`. Even minimizing over **all positive rational roots** with `B(r)|D`, [VEER (8)](../z134/VEER.md) has minimum exactly

    ∑_{l|D prime} (𝔼 |v_l(r)|)²/v_l(D)  =  (h²+1)/n  =  1+o(1).      (1)

Thus high overlap between rows need not force a common concentration prime. For example, on X average the displayed uniform laws equally over rows. The probability of each designated q is now `h/(nt)`; the only other primes used are private, one per root. The sum of **squared pooled** probabilities is `h²/(nt)+1/(n|𝓡|)=o(1)`, even though the rowwise threshold is met everywhere. For misses on the tested rows there is no pooled version of VEER (8) with these probabilities, pooled capacities `d_l=1` on the union of the root supports and a fixed positive lower bound.

## 3. Arithmetic pattern and consequences

Here is the pattern we will realize. At a row R of `𝓡`, on either moving face independently, index its designated set `Q⊂𝒬₀` by points of the projective plane over `𝔽_s`. Write B for its point-by-line incidence matrix (not the cost function). There are n points and n lines, h points on each line and h lines through each point, two distinct lines meet once. Thus `BᵀB=sI+11ᵀ`, with 1 the all-ones vector. Let `q_i` denote the point primes. There are private primes `u_j` (one per line), distinct from all labels and from one another across all these choices. In N all of `q_i,M,u_j` occur once. With g a unit modulo R they obey

    M≡−g²,              u_j ≡ g / ∏_{i∈j} q_i                 (mod R).    (2)

**Exact pattern.** Every doubled word is supported on just these primes. Write `f,c_j,d_i` for its exponents at `M,u_j,q_i` respectively. The exact test, besides all exponents in `[-2,2]`, is

    f=±1,                 ∑ c_j=−2f,                  d=Bc.              (3)

Sufficiency follows by substitution. Necessity and the exclusion of *all* unknown factors from a reduced doubled word are proved below. We even give each N a further private prime generating the units but unusable in any doubled word.

To see the veto, invert a word if necessary so that `∑c_j=2`. Some `c_j≥1`. On that line the entries of d sum to `s c_j+2>h`. Some point prime therefore has exponent 2. Conversely choose any two distinct lines through any desired point i, taking `c=1` on them and zero elsewhere, `f=−1`. Only `q_i` is doubled. This proves all assertions on one-copy repairs and misses. It also says that **for any reserve**, a VEER root must use a designated point prime: its doubled word must have exponent of absolute value 2 there, impossible from the reserve alone.

For the reserve M of (2) apply (3) to `r²/M`. Then r has just line and point exponents `z,y` in `[-1,1]`, with

    ∑ z_j=1,                            y=Bz.                          (4)

Conversely these suffice. Integral roots have exactly one line and its h points, and any two such roots share exactly one point. Even for rational roots `∑|z_j|≥1, ∑|y_i|≥h`, so Cauchy on the two lists of n means proves (1); the uniform law on integral roots attains it. This proves the claimed properties given the pattern.

## 4. The rows, the shared primes and the separate factors

Put `U=exp(s⁴)`, `T=exp(s¹⁰)`, `H=exp(s³)`. Use GRH in the form

    π(2V;m,a)−π(V;m,a) = (Li(2V)−Li(V))/φ(m) + O(√V log²(Vm))

for reduced classes. We only need moduli `V^{o(1)}` or, in the private-prime choice, `≤2V^{1/6}`. All selections below refer to the current s. To plant ★ separately let w be a prime `3 mod 4` in `(s²,2s²)` by fixed-AP PNT. Prescribe `p≡1 mod 8` and modulo all odd primes smaller than w, and `p≡−1 mod w`. This makes w the least nonresidue; ★ uses `1,(p+1)/w,(w+1)/4` in `4uBC−u−B=p`. Require all labels of `𝒬∪𝓡` to be `3 mod 8`, `1` at every odd prime below w and `2 mod w`. Thus their moving N are odd and have none of these small prime factors. This label modulus has log `O(s² log s)` even by trivial counting.

Take `nt+2` distinct primes `q∈[U,2U]` as above. Set two aside as `M_X,M_Y`, and index `𝒬₀` by `(a,b)` for a from any n distinct elements of `𝔽_t` and `b∈𝔽_t`. Prescribe a primitive root `x_q` for p modulo each q, extending arbitrarily to a unit modulo `q²`. We will specify genericity in §5; at this stage also avoid `−q′,−1/q′ mod q` for every other `q′∈𝒬`. There is an analogous private prime for each moving face at q: choose a primitive root `y_q` giving its residue as in §5. These choices do not use `𝓡`.

For every cell `(x,y)∈𝔽_t²` prescribe the X and Y sets by the respective lists of indices

    (a,y−ax),                   (a,y+1−ax).

Give every cell `⌈exp s⌉` distinct prime labels R in `[T,2T]`. Indeed at each q in the X or Y set **augmented by the respective reserve prime** require respectively

    R ≡ −x_q + q        or        R ≡ −1/x_q + q              mod q²,

using the fixed lift of `x_q`; at every other q require `R≡1 mod q²`. The sets are disjoint, and the two residues are distinct even modulo q since `x_q≠±1`. Each prescription gives exactly one factor q on the designated face and none on the other. The total log modulus is `O(nt log U+s² log s)=O(s⁸)`, so the prime estimate gives the choices with room to spare. Each q of `𝒬₀` occurs once per x on each face. For independently uniform cells, the first coordinates differ with probability `1−1/t`; conditional on that, the unique slope of the pair belongs to the n directions with probability `n/t`. This proves the overlap assertion.

At each R prescribe `p≡x_R mod R` with `x_R` primitive, also avoiding `−L,−1/L mod R` for every other label L in the two sets. Negative signs of all labels follow by reciprocity. For the assigned M on either face, `(M/R)=(−R/M)=(x_M/M)=−1` using the assigned class (or its inverse), so choose either root g in (2). Also choose a primitive root `y_R` as in §5. It is the class of an extra private prime on each face.

Now choose all the private primes **distinct** in `[T⁶,2T⁶]` in their prescribed classes modulo their respective labels: at R the `u_j` of (2) and one prime of class `y_R` for each face, at q just one prime of class `y_q` per face. The prime estimate supplies far more than needed. For a private prime l on X at label L require `p≡−L+l mod l²`, and on Y require `p≡−1/L+l mod l²`. Thus l occurs just once. It cannot divide another N: a common factor on like faces divides the label difference and on opposite faces divides `LL′−1`, both too small in absolute value (including the opposite face at L).

Let A be the resulting modulus for p and `p≡v mod A` the reduced class. At any label L in either set and either moving face, write

    N=P F,

with P the product of its designated q's, reserve M and private primes at R, or just its private prime at a label in `𝒬`. Then `(F,A)=1`, by all the avoidance conditions and exact valuations above; the own label never divides N. In particular P is squarefree. Moreover

    log A ≪ e^s s^4 (n+1) log T + nt log T ≪ e^s s^16.               (5)

## 5. Genericity: keeping a whole tail or only small exceptions

We justify the residue choices in §4 and isolate the short arithmetic calculation. Work locally modulo a label L. Write `x=x_L`, `y=y_L`, `δ=1` on X and 0 on Y. A doubled word has an exponent e on p with `|e|≤2` on X and `e=0` on Y; on P denote the signed product by W, with digits in `[-2,2]`. On F assign each occurrence of a prime a digit in `[-2,2]` giving the required total exponent; this is possible even with repeated factors. Group occurrences by digit into five integers `a_i`, `−2≤i≤2`, product F, empty product 1. Choose a largest group `a_k`. Eliminate it using `F≡x^δ/(4P)`. The test becomes

    x^{e+δk} W (4P)^{−k} ∏_{i≠k} a_i^{i−k} ≡ −1 mod L.            (6)

In this section allow arbitrary odd `1≤a_i≤H` prime to P for `i≠k` (indeed `H<U` so smaller than every programmed factor). The next section removes the size restriction.

If `L∈𝓡`, write W with exponents `f,c,d` as in §3 and digit b at the extra prime of class y. Substitution of (2) turns the left side into

    (−1)^{f−k} x^{e+δk} y^{b−k} g^{2f+∑c_j−(n+2)k}
      · 4^{−k} ∏ q_i^{d_i−(Bc)_i+(h−1)k} ∏_{i≠k} a_i^{i−k}.        (7)

Here `B1=h1`. If `L∈𝒬`, W has just one private digit c, so the expression instead is

    x^{e+δk} y^{c−k} · 4^{−k} ∏_{i≠k} a_i^{i−k}.                    (8)

Choose the primitive pair x,y to make all these tests impossible whenever either displayed exponent of x,y is nonzero. There are `exp(O(s³))` tests per label, since there are at most `5^{2n+2}` possibilities on P and at most `H⁴` small tuples. At R the q's, their assignment and both choices made for g (one per face) are already known; at q formula (8) only uses the two residues being chosen, not any later R. Each nontrivial test has `O((n+1)L)` solutions among all unit pairs by solving one nonzero power equation of degree `O(n+1)` after fixing the other coordinate. This also allows the `O(|𝓡|+|𝒬|)` forbidden x values at R and `O(|𝒬|)` at q. For S at L, exclude doubled words as well: without p all factors of `(L+1)/4` are quadratic residues modulo L by reciprocity (this integer is odd); with p at nonzero exponent of absolute value at most two, at most `6τ((L+1)/4)^4=L^{o(1)}` x values suffice to exclude them, counting all signed products on the remaining letters. The exclusions leave primitive pairs since `φ(L−1)²=L^{2−o(1)}` and `exp(O(s³))=L^{o(1)}`. This completes the generic choices.

When the x,y exponents vanish, in (8) the remaining positive rational has numerator and denominator `≤exp(O(s³))`, so cannot be −1 modulo L. In (7) put `m=2f+∑c_j−(n+2)k`. Square the congruence and replace `g^{2m}` by `(−M)^m`. The resulting rational has absolute numerator and denominator `≤exp(O(s³+nh log U))=exp(O(s⁷))`, since `|m|=O(n)`. Thus congruence to 1 is equality over the rationals. The valuation at M forces `m=0` since M is distinct from the point primes and coprime to every small group. At 2 oddness forces `k=0`, hence `e=b=0`. At the point primes we get `d=Bc`. The residual positive rational `∏_{i≠0} a_i^i` must be 1: even if a prime occurs in several groups, its net exponent is zero. Finally the **unsquared** (7) now forces f odd, and `∑c_j=−2f`. This proves precisely (3), including the support assertion, for the case in hand.

## 6. The actual factors; still no shared payment

Set `Y=exp(e^s s^20)` (a size parameter, not the face). By (5), `A=Y^{o(1)}`. The prime estimate gives `≫Y/(φ(A) log Y)` primes `p≡v mod A`, `Y<p≤2Y`. We discard primes admitting (6) at any moving row when **some non-eliminated** `a_i>H`. For actual digits `a_i` are units modulo L, and

    D₀=∏_{i≠k} a_i ≤ F^{4/5} ≤ (2YT)^{4/5} ≤ Y^{.81}.

For each tuple, `D₀|N` imposes at most one class for p modulo `D₀` (on Y the label is a unit), and `(D₀,A)=1`. Counting integers in the combined progression costs `O(Y/(A D₀))`, including rounding. Relative to the prime supply this costs `O((log Y)/D₀)`.

For fixed non-tail digits, k, an index `i≠k` with `a_i>H`, and the other three retained groups, (6) permits at most four residues modulo L for `a_i`, since `0<|i−k|≤4`. Their harmonic weight through `2YT` above H is `O(1/H+(log Y)/L)` by spacing. The three free harmonic sums cost `O((log Y)³)`. Thus **all** discarded primes together cost a relative fraction

    ≪ (|𝓡|+|𝒬|) 5^{2n+2} (log Y)⁴ (1/H+(log Y)/U) = o(1).

Indeed the prefactor is `exp(O(s²))`, while `H=exp(s³)` and `U=exp(s⁴)`. This is a union bound, not independence of the unknown tails. The surviving primes have the exact pattern, and the scales in §2 follow from `log log p∼s`. ∎

**Gap.** The array may be tested with all the actual divisors and contains even the labels of its shared one-copy repairs, not just a list of internally compatible signs. But arbitrary other labels are free; in particular this is a sparse selected part of the range. One still needs an input at the prescribed p that forces a different local configuration or uses further relations between rows. The comparison with [z134 ANCHOR](../z134/ANCHOR.md) §§3–6 is methodological: we also program residues and sieve out unprogrammed successes, here for signed doubled words with exact overlapping repair sets, not on the FUSE graph or at positive incidence mass.
