# DIRECT — charge one prime at a time inside a common fibre

## §0

Result: For **each** bank of [KIT](../z132/KIT.md) §1 one odd subset realizes any requested class in the **full unit group**, outside a small exceptional set of candidate receivers (§§1–4); among the new earlier incidences of §5, either a strict bridge exists or nearly all the mass is at multiplicities above `exp(w^1.03)`. No bound forcing the first alternative.

Result §6: Spending also an even number of the common primes in P, one actual odd subset in the enlarged bank covers any one prescribed class in the full group except on an earlier incidence mass `≤n^{−δ+o(1)}` at multiplicity `≤n^{1−δ}`, for any fixed `0<δ<1`. This uses a special P admissible at the original KIT destination, and the incoming law of [TENSOR](TENSOR.md) §8 **conditioned away from at most 16 fixed primes** (retaining `1−o(1)`), not §5. It fills TENSOR §9's small residual test **with the extra primes**, not with its listed reserve alone. For the needed **single target −1**, §7 arranges the same saving without conditioning away any earlier primes by prescribing a sign of the later q before the bank cut. The higher multiplicity alternative remains open.

Label: CONDITIONAL on the applicable inputs of KIT §§1–2,7.2 including Dirichlet GRH, Dedekind ERH, uniform primitive Hecke explicit formula there, Kummer and abelian class field theory, the dimension-one lower linear sieve, Erdős–Turán, Mertens, PNT, reciprocity, CRT and [CHARGE](../z129/CHARGE.md) §3; §6 additionally on TENSOR §§7–9 (`4fa180a40`, including §3's degree-sensitive Hecke bound and Kneser's theorem), Bessel/Gram and Hoeffding. External Lean checks of GRH reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2 and [z99 LIT_UPDATE](../z99/LIT_UPDATE.md) §1 (unrefereed; deductions not formalized). No Hughes input **given** the bank. No effective onset.

Scope: At one sufficiently large prescribed hard prime, for a modified earlier supply at `Y=X²`, not KIT §2's original P′. Not simultaneous in the banks. This is not a full-group hit on the original sparse KIT law, a pointwise proof of two strict drops without a multiplicity alternative, or an integral exit. No ES conclusion or priority claim.

Review: none.

Triage: NULL (conditional full-group bridge; high multiplicity remains).

STATUS delta: none.

## 1. Arithmetic and interface

Fix a prime `p mod 840 ∈ {1,121,169,289,361,529}`. Put

    L=log p,   X=L^1000,   l=log X,   w=log l,   Y=X²,   V=log Y,
    n=⌈exp(w^1.2)⌉,         Z=exp(w^1.06).

Take **one** KIT bank A of n distinct primes `X^.9<q<64X` at `X<b<2X`, with `g=1` or 2 and a common odd P supported on primes below Z, `P=X^o(1)`. It has

    Pq | b²+4pg,       Pq ≡ −1 mod 4g          for all q∈A.

For `Y<B≤2Y`, all prime factors `>Z`, ask for

    m=P∏_{q∈S}q ≡ −1 mod B,          S⊆A, |S| odd.                  (1)

Since each unit has square one modulo `4g`, the label satisfies `4g|m+1`. Unique factorization and `q∤P` give `m|b²+4pg`; `log m=O(nl)=o(L)`. A hit gives `H=(m+1)/4` divisible by B, so `H≥B>b`. For the direct level `k=(p+4H²b²/g)/m`, `x=(p+k)/4`, take

    T=p,    G=g,    u=(H/g)b,    d=(u,x/G),   credit Gd,   debt u/d.

Indeed `4H≡1 mod m` proves integrality, `k≡3 mod 4`, `0<k<p`, and `x=H I` with `m I=p+(H/g)b²`, `(I,b)=1`. Thus `G|x`, `k|T+4Gu²`, credit H and debt b. Since `Gu²,x/k,b=p^o(1)` and `k=p^{1−o(1)}`, the inequalities of CHARGE §3 hold with squarefree g and `b>1`. This displayed lift realizes the **unrestricted minimum** over `T=1,p`, all positive `G|x` and all admissible positive u at k. Consequently an earlier strict transfer `H′→B` of that kind appends to `H′→B→b`. This releases the previous credit and retains no denominator by requirement; the new price is Hb, not b. It is not a payment at b.

**Ambient theorem.** Let `P₀≤exp(w^1.09)` be a positive integer supported on primes `≤Z`, and take any `D₀≥1` distinct classes modulo P₀. Among **all** `Y<B≤2Y` with no prime factor `≤Z` in these classes, apart from at most

    (Y D₀/P₀) exp(−w^1.035)                                        (2)

integers, (1) holds, in fact with **any unit target** in place of `−1`. This bound is uniform for each bank and all such progressions. In §§2–4 one just needs the distinct primes and size bounds, not their relation to b.

**Screens.** F1: a prime `3 mod 4` split for `−p` at launch in §5 is impossible at an odd unit square. The ambient theorem by itself does not detect squares. F2: the square coefficient 4 and label `4H−1` are literal; no extra even-factor target or conclusion for 8/131 or 8/241. F3: primality enters twists and gcds; nothing predicted at 4545. F4: neither ★, López nor II₁ is produced; no restricted predictions at 409,2521,3361. All variation below fixes p, including near squares. The new step over [CUT](../z132/CUT.md) §5 is not to pay a worst-case divisor count on subset differences: detect a large local order **after fixing a fibre**. This does not break B2: even a hit here does not hit `−1 mod b` in [MICRO](../z131/MICRO.md) §5.

## 2. A prime-fibre collision lemma

Call a nonprincipal character χ modulo B near if for some sign ε

    ∑_{q∈A} (1−ε Re χ(q)) ≤4 log(4Y).                               (3)

We can discard B sharing a bank prime: the cost per class is at most `O(n(Y/(X^.9 P₀)+1))`, by CRT. Then if (1) fails for any unit target a near character exists. In fact for a uniform odd subset the transform, up to `χ(P)`, equals `∏_q ((1+χ(q))/2) − ∏_q ((1−χ(q))/2)`. Without (3) the sum of absolute nonprincipal transforms is less than one by `|(1±z)/2|≤exp(−(1∓Re z)/4)` on the unit circle and `φ(B)≤2Y`. Apply Fourier inversion.

We can discard nonsquarefree B as well. Summing over `Z<z≤√(2Y)` prime, per class the cost of `z²|B` is at most `O(Y/(P₀ Z)+√Y)`. For squarefree B the conductor D of χ is the product of primes z where its local component has order `s_z>1`.

For each B admitting (3), choose just one such χ and sign in advance. Sample `h=⌈10V⌉` distinct bank primes `q_1,…,q_h` uniformly without replacement. With probability at least `1−O(h log(4Y)/√n)=1−o(1)` this character satisfies

    |χ(q_i)−ε| ≤ n^(−1/4)          for every sampled q_i.            (4)

Indeed `|χ(q)−ε|²=2(1−ε Re χ(q))`. It therefore suffices to bound the number of B with a character satisfying (4) **for any fixed sample**, then double. The character is allowed to depend on B, the bank and even this sample for that upper bound.

**Lemma.** Fix the sample and any `1≤d≤2Y` coprime to its primes. Let `2≤J≤exp(w^1.12)`. For primes z not dividing d or any sampled prime, `dz≤2Y`, for which **some** character modulo dz satisfies (4) and has local order `>J` at z,

    ∑_z 1/z ≪ l²/J.                                                (5)

**Proof.** Among all `2^(h−1)` products of even subsets of the sample take a largest fibre modulo d, depending only on d and the sample. It has `N≥2^(h−1)/d>Y²` distinct integers by unique factorization. The factor of the character on d is constant there. Hence the local character at z takes these products into a chordal ball of radius `h n^(−1/4)=o(1/J)` about one unit complex number, by (4) and the parity. Among the `s_z` roots of unity the arc contains `O(1+s_z/J)` values. Thus these products represent `O(z/J)` classes modulo z, as the fibres in the unit group have size `(z−1)/s_z` and `s_z>J`. Cauchy gives `≫N² J/z` ordered collisions, still so after deleting the diagonal. Each nonzero difference has log absolute value `O(hl)=O(l²)`, hence has `O(l²)` possible prime divisors. Summing gives (5). No assumption about the number of prime factors of d is needed. ∎

## 3. Two order cutoffs

Use `J₀=exp(w^1.04)`, `J₁=exp(w^1.12)`, `R=J₁^100`. For each fixed sample, outside `o((2))` integers (meaning little-oh of the bound (2)), every (4) must satisfy

    s_z≤J₀ at every active z    if D≤Y/P₀,
    s_z≤J₁ at every active z    otherwise.                         (6)

For the first line, write `D=dz` at any violating z. The number of B in the classes divisible by D is at most `3 D₀Y/(P₀ D)` by CRT; `D≤Y/P₀` matters here. For each d the sum over z uses (5) with `J=J₀`, and `∑_{d≤2Y}1/d=O(l)`. Thus the cost is `O((Y D₀/P₀) l³/J₀)`. For the second line drop all classes, use the upper bound `2Y/D` and (5) with `J=J₁`. The cost `O(Y l³/J₁)` suffices even after losing P₀.

We may also discard B whose product of prime factors `≤R` exceeds `Y^.1`. For squarefree integers, letting `α=1/log R`, even without the classes this costs at most

    2Y exp(−.1 V/log R) ∏_{z prime ≤R}(1+z^(α−1)) = o((2))

by summing over divisors and using Mertens. Thus for `D>Y/P₀` the part of D above R exceeds `Y^.89`. This lets us leave all local orders unrestricted at primes below R **in the large-conductor case only**.

## 4. Paying for the residual characters

Here we adapt the positive Kummer tests of KIT §7.2–3; compare the independent mixed-order variants [TENSOR](TENSOR.md) §§3–4 (`cfc8d4267`) and [RESONANCE](RESONANCE.md) §2 (`e49c13491`). For distinct sampled primes, sign ε and any character χ under test, put

    F(χ)=∏_{t=1}^h ((1+ε Re χ(q_t))/2) = ∑_a c_a χ(A_a),
    A_a=∏_t q_t^{a_t},      a_t∈{−1,0,1},    ∑|c_a|=1,   c_0=2^−h.

This is nonnegative, and (4) implies `F≥1−h/(4√n)>1/2`.

**Local bound.** For any dyad `(U,2U]` and `a≠0`, at prime z in the dyad excluding sample primes, sum `θ(A_a)` over characters of exact order `2≤s≤J` modulo z, and over z. The absolute value is

    ≪ √U s⁶ l^C                                                     (7)

when `U≥Z, J=J₀` or `U≥R, J=J₁`, with absolute C. Indeed `s<min q_t`. The KIT §7.2 proof with principal twist applies: at a sampled prime with nonzero exponent the valuation is `±1` and that prime is unramified in `K=ℚ(ζ_s)`. The Kummer character of `K(A_a^{1/s})/K` is nonprincipal of order s. At primes `z≡1 mod s` the degree-one ideals give exactly the sum over θ; at the other primes there are no degree-one ideals away from ramification. Reducing the exponents mod s gives radicand with log `O(s l²)` and the relative binomial discriminant has absolute norm of log `O(s³ l²)`. Use conductor-discriminant and the uniform square-log GRH explicit-formula input of KIT §7.2 on partial dyads, then partial summation; `log(2U)=O(l)` here. The cost of higher powers and higher-degree primes is `O(s√U log²(2U))` in log weights. Unlike KIT the q's can meet this dyad, so delete the degree-one terms over primes dividing `s∏q_t` explicitly at cost `O(s(h+log(2s)) log(2U))`. This proves (7). In either range the sum of the bounds through J is `O(U^.6)`, since `log Z≫w` and `log J₀=o(log Z)`, or `J₁≤U^.01`.

**Summing over supports.** For `D≤Y/P₀` charge each possible conductor weight `1/D` times the sum of F over its characters with (6). Split its `k≥1` ordered prime factors into dyads starting at Z, of lower endpoints `U_j`, and write `H=∏ U_j≤2Y`. Enlarge the weight to `1/H`, drop distinctness and the size condition **before** expanding F, keeping sampled primes excluded. Repeated primes can be included by multiplying the local characters in the test. For a fixed `a≠0` the sum factors, at cost `C^k H^−.4` by (7). For `a=0` use all characters trivially, at cost `2^−h C^k H`. There are `O(l)^k` dyad lists for each `k≤log(2Y)/log Z`. Hence the nonconstant terms over all lists cost `O(l Z^−.4)`, by `H≥Z^k`. The constant term costs `2^−h Y^(1+o(1))`, since `k w=o(l)` uniformly. Multiply by `3Y D₀/P₀` by the CRT count in §3, and by a factor at most four for the two signs and the lower bound on F. This gives `o((2))`.

For `D>Y/P₀` use separate dyads for the small primes `(Z,R]` and the large ones `>R`, now cutting the last small dyad off at R. Write `H_s,H_b` for their lower-endpoint products. Count only patterns with `H_s≤Y^.1, H_b≥Y^.88` as justified in §3 (`2^k=Y^o(1)`). Repeat the enlargement with weight `1/H` and use (7) only on the large primes. Even the trivial count on the small factors gives `C^k H_s H_b^−.4` in the nonconstant terms. Including dyads and patterns costs `Y^o(1)` and the constant term has the same bound as before. Multiply by `2Y` instead of `3Y D₀/P₀` and allow both signs as before. The power saving absorbs P₀. This proves (2) by §§2–3. ∎

## 5. Earlier strict arrivals: the loss still to beat

In KIT §2 take `Y=X²`, but use `j=⌈w^1.08⌉` distinct primes of `(w^10,2w^10]` for P₀, split for `−pg′` with common `g′∈{1,2}`. There are enough by fixed-AP PNT at primes with `(2/r)=−1`. Set `D₀=2^j`, `Q′=32Y/P₀`; then `P₀≤exp(w^1.09)`. Count incidences `(B,q′)` at `Y<B≤2Y`, `q′∈(Q′,2Q′]` prime, with

    m′=P₀q′ | B²+4pg′,     m′≡−1 mod 4g′,      H′=(m′+1)/4,

B free of primes `≤Z`, and the launch t condition of KIT §2: a prime `L⁸<t≤L¹⁶`, `t≡3 mod 8`, `t|p+4H′²`, `(H′,(t+1)/4)=1`. Count each pair once. As in KIT §2 and CUT §1, these give strict transfers of displayed (credit, minimum debt)

    (1,H′) → (H′,B),       4B<H′≤17Y.

The first Type II level is `k′₀=(p+4H′²)/t`, `G=1,u=H′`; `t x′₀=p(t+1)/4+H′²` gives the required gcd one. The second uses §1's formula with `m′,H′,B,g′` in place of `m,H,b,g`. Both locks apply with the same subpower bounds.

**Supply.** There are `≫Y D₀/(P₀ l²)` such pairs. Here are the changes to the KIT §2 proof. As there a positive proportion of split q′ meet the class and launch test by CUT §2, since `P₀=X^o(1)` and the GRH estimates apply individually at P₀ and launch moduli `≤8L³²` with relative error `O(exp(−.4V))`. For each fixed `d≤Z^100` coprime to P₀ consider the `2D₀` roots `v/m′` of `d²v²≡−4pg′ mod m′`. In the Erdős–Turán argument through `⌈Z^1000⌉`, only `O(w^1.06/log w)=o(j)` primes of P₀ can divide any positive frequency. The mean absolute cosine product over split q′ thus costs `≤(1+o(1))2^{−(j−o(j))/2}≤Z^−3000`, by GRH uniformity in unit classes modulo P₀, exactly as there. Hence mean discrepancy `O(Z^−999)` and outside a negligible set discrepancy `≤Z^−500` simultaneously for all these d by Markov. For each surviving q′ the number of roots B divisible by d in the interval is `2D₀(Y/(d m′)+O(Z^−500))`. No B is divisible by a prime of P₀. The dimension-one lower linear sieve with densities `1/r` outside P₀, level `Z^100`, costs negligible total remainder `O(D₀ Z^−400)` and leaves `≫D₀/log Z≫D₀/l` roots per q′. This gives the count.

Write `I(B)` for the multiplicity in these pairs. The B occupy D₀ classes modulo P₀. For each bank, bad B with `I(B)≤exp(w^1.03)` therefore carry at most

    (Y D₀/P₀) exp(w^1.03−w^1.035)

incidences by (2). Thus if even an `exp(−w^1.03)` fraction of the earlier incidence mass has this multiplicity cap, **each** bank has a bridge (1), with a possibly different B. Without that assumption, failure for even one bank requires all but `o(exp(−w^1.03))` of the earlier incidences to have higher multiplicity. This is a true unresolved alternative: the size bound `I(B)≪L/l` is much larger. The law and cap are not the ones in KIT §6. Even if the assumption holds, the result gives a link ending at the chosen b, not debt one.

## 6. Spend the common primes on the small residual

Here **change the earlier supply** to TENSOR §§7–9 (`4fa180a40`), again `Y=X²` but now `Z=exp(w^1.1)` and

    P₀=∏_{j=1}^{⌈10⁵ w^1.1⌉} r_j,       w^40<r_j≤2w^40,
    D₀=2^⌈10⁵ w^1.1⌉,         P₀=n^o(1).

Let μ₀ be its earlier incidence law, I(B) the multiplicity; these use the same conditions as §5 with these new parameters and are independent of the destination bank draw. There are `≫Y D₀/(P₀ l²)` incidences. Use μ for μ₀ conditioned on B avoiding the fixed set ℰ of at most 16 primes selected in §6.1 (cost `o(1)` by §6.2). Use KIT §1's concentrated case, choosing its small prime product P **as below before** running its dichotomy. Write `a=w^1.2`, `j₀=⌈10⁹ a log a⌉` and `R=a^30`. These are KIT's destination parameters, not the earlier ones. Put `P=P_fix P_var` with `P_fix` equal to 1 if `j₀` is even and to a single tag prime otherwise. For each bank A use the actual labels

    m=P_fix ∏_{r∈E} r ∏_{q∈S} q,
    E⊆{r:r|P_var, r prime}, |E| even,       S⊆A, |S| odd.          (8)

All r tags in P are in the same class mod 8. Thus `∏_{r∈E}r≡P_var≡1 mod 4g`, so (8) satisfies the same `m≡−1 mod 4g` and `m|b²+4pg` as (1). In particular this is a **single odd subset** off `P_fix`, with its additional parity constraint; it is not a request for the entire P to remain in the label. The transfer at `m≡−1 mod B` is exactly §1. No B-dependent changes to the earlier or destination activation are necessary.

**Claim.** For any fixed `0<δ<1`, uniformly for each resulting A,

    μ{I(B)≤n^{1−δ} and (8) misses some unit mod B} ≤ n^{−δ+o(1)}.   (9)

Therefore if the earlier low-multiplicity mass is `≥n^{−δ/2}`, a bridge `H′→B→b` with `B/b>X/2` holds for each such bank. Even any list of up to `n^{δ/3}` banks can use one common earlier incidence, with separate last labels. The implication uses an actual count in that measure, not the crude bound `I(B)≪L/l`, which is insufficient. We claim no occurrence of the bank outcome or of this low-multiplicity condition.

### 6.1. Choice of P

Start with primes r in `(R,2R]` of class `3 mod 8`. At each such r exactly one of `−p,−2p` is a square. Thus for one `g∈{1,2}` the subpool C split for `−pg` contains at least half the primes of this class. Let 𝒟 be the nonprincipal primitive Dirichlet characters of conductors `d≤n^55` with no prime divisor `≤Z`. Their unit vectors on the **whole** class of primes, with the normalized counting inner product, have pairwise inner products `o(1)` uniformly. Indeed distinct primitives have nonprincipal quotient on the odd modulus given by the lcm, even on twisting by any character mod 8. Apply Dirichlet GRH with `log(d d′ R)=O(a)` at length R, and divide by the fixed-AP PNT count. No estimate at conductor p on this short prime interval is used.

There are at most 16 characters ψ in 𝒟 with `|avg_C ψ|>1/2`. Otherwise take 17 of them. The squared projections of the indicator of C, of mean `c≥1/2`, onto these unit vectors sum to more than `17 c²/4`, whereas the Gram operator bound is `(1+o(1))c`. Call these at most 16 characters exceptional. For each choose one prime divisor of its conductor. Let ℰ denote the resulting set of at most 16 primes, all `>Z`.

Draw `2⌊j₀/2⌋` primes independently and uniformly in C. By Hoeffding on the real and imaginary parts, the probability of empirical mean of modulus `>3/4` for any particular nonexceptional character in 𝒟 is `≤4 exp(−c₁ j₀)` with absolute `c₁>0`. There are `≤n^110` characters under test, `j₀/log n→∞`, and repetitions cost `O(j₀² log R/R)=o(1)`. Fix distinct primes passing all tests as `P_var`, and if necessary one more unused member of C as `P_fix`. This gives the prescribed KIT product: same count and dyad, same splitting requirement, and the class restriction on r adds no condition on the later q beyond KIT's own `Pq≡−1 mod 4g`. Its proof uses that split product after fixing it; `R` is the lower endpoint of its prime dyad.

For **every** divisor `d≤n^55` of a Z-rough B avoiding ℰ, the products over even E attain every unit mod d. Indeed at each nonprincipal character the inducing primitive belongs to 𝒟 and is nonexceptional, so the modulus of the empirical mean is at most `3/4` (all tags are units modulo d). The even-subset Fourier coefficient is the **sum** of the two products in §2, here over `P_var`, so is at most `2 exp(−2⌊j₀/2⌋/16)`. The sum over these characters is less than one for large p. For `d=1` use the empty subset. The subsets can differ with d; §6.2 asks for one d only.

### 6.2. The last choice and its cost

Use TENSOR §9. Fix a reserve in A of size `⌊n/3⌋`, and one prime `q_*` in it. Outside an exception of at most `Y n^{−1+o(1)}` candidate B that section gives a divisor `d_*|B`, `d_*≤n^55`, and a unit translate modulo `d_*` of the reserve's odd-subset image whose **entire inverse image** is covered by odd subsets of A. Here one can also discard any B sharing a bank prime as in that proof. In particular for some unit c modulo `d_*` all units mod B reducing to `c q_*` are covered. Given a unit target t modulo B, for B avoiding ℰ choose even E by §6.1 so that

    t/(P_fix ∏_{r∈E}r) ≡ c q_* mod d_*.

The left side is an actual unit modulo B. Hence there exists **one** odd S with that residue modulo B, giving the target by (8). This does not multiply two subsets on the same primes.

One additional deletion is required. For each `z∈ℰ`, we have `Z<z≤n^55` and `z∤P₀`. Without any multiplicity restriction,

    μ₀{z|B} ≪ l(1/z+Z^−900)=o(1).                                 (10)

Indeed the discrepancy argument in TENSOR §8 on the whole earlier q′ dyad applies at this **one** `d=z` even beyond its sieve range: `z<q′` and the multiplier z still permutes units modulo P₀. Count roots in the interval scaled by `1/z` before the other tests and divide by the supply, just as in KIT §2 (2). This proves that our conditioning to define μ retains `1−o(1)` of the law; `I(B)` on retained B is unchanged. The conditioning is material for (9) since (10) need not be `o(n^{−δ})`. Equivalently, on the unconditioned law include `gcd(B,∏_{z∈ℰ}z)=1` in the event of (9) and the mass hypothesis following it. This conditioning depends only on the common choice of g and tag pool, not on A, b or a later Fourier obstruction.

At multiplicity `≤n^{1−δ}` the TENSOR exception then costs at most

    O(Y n^{−δ+o(1)} / (Y D₀/(P₀ l²))) = n^{−δ+o(1)}.

This proves the claim with the stated conditioning. The same holds for any finite list with the union cost. Even for a successful bridge the new credit H merely contains B, not necessarily H′, and the debt b remains unpaid. ∎

## 7. Prescribe one bit at launch instead of deleting any earlier primes

**Claim.** With the following admissible change of destination launch, (9) holds on **μ₀** for a miss of `−1` in (8) (not necessarily every unit), for every fixed `0<δ<1`. In particular, if some resulting bank has **no bridge**, the TENSOR §8 mass at multiplicity `≤n^{1−δ}` is `≤n^{−δ+o(1)}`. This sharpened variant uses the same inputs as §6, including the prime-character input in CUT §2; the alternative diffuse third lift, not needed given a bank, still requires KIT §0's Hughes adaptation.

Use the candidate pool and characters of §6.1, but take as exceptional means of modulus `>.9`. There is **at most one** such primitive ψ. Indeed center `1_C` to `1_C−c` on the entire prime class, of squared norm `c(1−c)`. Each character has mean `o(1)` on the whole class by the same Dirichlet GRH bound. Two exceptions give projections of squared norms summing to at least `2(.9c−o(1))²>(1+o(1))c(1−c)` since `c≥1/2`, contrary to the two-vector Gram bound. If there is one, its complex conjugate is exceptional too, so it is quadratic. Make the same independent selection as in §6.1 for all other characters with empirical bound `.95` instead of `3/4`. Thus even E still cover **every** class of a Z-rough `d≤n^55` if the exceptional conductor f is absent or `f∤d`, and at least every class with `ψ=1` if `f|d`. In the latter case the only additional nonprincipal transform term is the one induced by ψ, and its coefficient is nonnegative: the two products of `(1±ψ(r))/2` are nonnegative. It adds at a class with `ψ=1`; the other errors still sum to `o(1)` since `j₀/log n→∞`.

When ψ exists require **every** q in the KIT destination cut to have

    ψ(q)=ψ(−1) / ψ(P_fix).                                         (11)

This is imposed at fixed p and P **before counting any incidences**. Here are the details that ensure this is not a request about the contents of pre-existing banks. We have `f≤n^55=X^o(1)` and its prime factors exceed `Z=exp(w^1.1)`, in particular they are odd and do not divide P. The CUT §2 split launch primes t with bounded `∑_{r|(t+1)/4}1/(r−1)` have reciprocal mass `≫1` in `(L⁸,L¹⁶]`, where in this sum r runs over primes. Drop t with `(t+1,f)>1`: the cost is `O(∑_{r|f}1/(r−1))+o(1)=o(1)` by projecting `t≡−1 mod r` on each dyad and partial summation using Dirichlet GRH (or Brun–Titchmarsh; `r≤f=L^o(1)`, `ω(f)=O(log n)`). Also `t>f`. For an individual t, its congruence and exclusions on q use primes coprime to f; for two distinct t the upper bound uses just the two orientation classes. In either case projection of (11) halves the split main term: the ψ twist is nonprincipal at a factor of f, and the p-twist remains nonprincipal at p. Equivalently one can count unit classes modulo f in addition to the test modulus `≤8L³²` since there are exactly `φ(f)/2` allowed classes. The relative equidistribution error per unit class stays power-small since `f L³² L² /√Q=X^{−.466+o(1)}` with `Q=32X/P`. The first and second moment tests therefore still give a positive proportion of q. As in KIT §1, the root-discrepancy exceptional q across the entire split dyad cost `o(1)` in proportion, with no conditioning needed. The incidence lower bound, overlap upper bound and the multiplicity split in KIT §1 hold up to absolute constants. There is no change in its diffuse analysis after this launch as that analysis deletes b **before** requiring q. This establishes admissibility of (11).

Apply TENSOR §9 exactly as in §6.2. If `f∤d_*` there is no new restriction. Otherwise the translate c there has `ψ(c)=1`. Indeed `c q_*` modulo `d_*` has a lift achieved by an odd subset of A, and by (11) its ψ value is the same as `ψ(q_*)`. This uses `f|d_*`, not just `f|B`. Therefore `−1/(c q_* P_fix)` has ψ value one, and some even E attains this class. The same completion as in §6.2 gives one actual (8) at `−1 mod B`. No deletion (10) is needed; apply the last multiplicity count of §6.2 directly on μ₀. ∎

**Remaining gap.** The factor `n^{−1+o(1)}` is an absolute receiver-density bound from TENSOR §9. Requiring simultaneous failure for many banks has no evident multiplicative saving: multiplying the lower fractions of coincident pairs `≫J/z` in r separate fibres at the same prime z would charge `(J/z)^r`, *less* when `z≫J`, while the general upper count of common prime divisors of r nonzero differences still uses just the size of one difference. This calculation is not an impossibility theorem. The unweighted size bound `I(B)≪L/l` remains much larger than n. No estimate placing a positive fraction below `n^{1−δ}` and no private divisor test at b have been proved.
