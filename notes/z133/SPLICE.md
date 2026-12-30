# SPLICE — changing the middle debt, using the repeated prime factors on their own shift

## §0

Result: Given one KIT bank at `X=L^1000`, `L=log p`, a source (1) at `B≍X²` with `I≥10⁶+ω(B)+2` primes `q′≡7 mod 8` and **no** squarefree veto (2) gives two strict whole-debt decreases among unrestricted minima ending at the KIT debt b. A bounded-length version keeps all three debts polylogarithmic (§§1,4). The modified TENSOR law of §5 uses one dyad `(32X²/P₀,64X²/P₀]` with `P₀=L^o(1)` the product of J tags `3 mod 8`. Under the failure hypothesis of the §5 Join, outside μ-mass `o(1)` after tag choice there is a single veto `d|B` against **every** incident q′, with `d>exp(.01J)` and `B/d>exp(.5J)` (both thresholds `L^o(1)`).

Extension (§7): Under the respective chain failures one odd quadratic character must be trivial on **all actual prime divisors through the indicated cutoff** of `B²+4pg′`. Row 2 permits an opening debt up to `p^.12`, not a polylogarithmic bound. Section 7.2 uses a **modified** SOLID law: `D_SOL=8J` in SOLID notation, low and high classes 7 and 1 mod 8 respectively, `J₀` tags chosen as in §5. No contradiction to its class-balance conclusion.

Labels and inputs:

* PROVED, elementary: §3 and the §2 algebra and locks given (4)–(6) with the stated sizes and coprimalities (CRT, Hensel, reciprocity, binary linear algebra, [CHARGE](../z129/CHARGE.md) §3 at both ends); §4 given §§2–3.
* CONDITIONAL, §§1–2 assembly and §7.1: on the §1 source hypotheses as applicable, one [KIT](../z132/KIT.md) §1 bank, the Dirichlet GRH prime-character estimate for (5), and [BACKBANK](BACKBANK.md) §§9–11 (`d3012fea6`) with its inputs. The even modulus 4at requires its unsifted law, including Dedekind ERH and KIT §7.2’s uniform primitive Hecke explicit-formula input. The [SEED](SEED.md) §1 use 2 destination (`495db1976`) enters §7 only **if given**.
* CONDITIONAL, §5: additionally on [DIRECT](DIRECT.md) §7 (`daa9aac62`) and [TENSOR](TENSOR.md) §9 (`f0cc18dc8`) with their §0 inputs; (9)–(10) use sketch-level adaptations of TENSOR §8, KIT §2 and DIRECT §6.2, not full reproofs for the mod-8 and even-J changes. Includes [CUT](../z132/CUT.md) §§1–2 launch arguments, Dirichlet GRH, fixed-AP PNT, Erdős–Turán, the dimension-one lower linear sieve, CRT and Gram bounds.
* CONDITIONAL, §7.2: on §7.1 and the tag argument of §5, Markov and the sketched adaptation of [SOLID](SOLID.md) §§1–5 (`9be5d09a5`) with its §0 inputs, including TENSOR §§3,7–8 (Kummer theory and the primitive Hecke explicit formula), Mertens, PNT and Bonferroni.

External GRH checks as reported in KIT; deductions not formalized. Given the destination, no Hughes input; the separate diffuse outcome in KIT §1 needs its §0 inputs, including adaptations of Hughes. Sibling links resolve on integration.

Scope: At each sufficiently large prescribed hard prime, for a modified earlier law, not for arbitrary given debts. Two separate products, **never** a product of factors from different shifts. The new middle debt y replaces B, and the original incoming denominators are not retained. No proof that even one repeated arrival passes the sign test; neither payment nor ES. No effective onset or priority claim.

Review: Internal cross-lab Opus, both ACCEPT-WITH-FIXES. Post-review edits not separately audited.

* [A](../../data/z133/xreview/REVIEW_SPLICE_OPUS.md) `6821a4cdf` on `b953b0e10`: §§1–4, §5 tag deletion exponents and Join, BACKBANK, DIRECT/TENSOR and CHARGE interfaces. Toy replays of the launch, middle identities and minima, and veto duality. Not (9)–(10)’s supply adaptations or the inherited proofs.
* [B](../../data/z133/xreview/REVIEW_SPLICE_OPUSB.md) `106684116` on `c796700b4`: §7 extension, including the widened sizes, locks, duality, pool deletion, SEED interface and progression deletions. Toy replays of the character identity, duality and lift identities, not minimality. Plausibility check only of the SOLID class changes, not a reproof of its estimates or the inherited analytic inputs.

Triage: NULL (conditional splice and remaining sign obstruction).

STATUS delta: none.

## 1. Fixed data and tests

Let p be prime in `{1,121,169,289,361,529} mod 840`. At each direct `0<k<p`, `k≡3 mod 4`, write `x=(p+k)/4`. Minimize the debt over **all** lifts

    T=1 (I) or p (II),     G|x,   u>0,     k|T+4Gu²,
    D=(u,x/G),     credit G D,     debt u/D,

with positive integers G,u. Only the displayed minimizer has to credit the preceding debt; a minimum is at its own level, not over levels. Put

    L=log p,   X=L^1000,   l=log X,   w=log l,   Y=X²,
    n=⌈exp(w^1.2)⌉,   Z=exp(w^1.1),   K=10⁶.

**Destination.** Assume one bank as in KIT §1, with `X<b<2X`, `g∈{1,2}`, common odd `P=X^o(1)` and n distinct primes in A satisfying

    X^.9<q<64X,     Pq|b²+4pg,     Pq≡−1 mod 4g.

**Source.** Take odd `Y<B≤2Y` free of primes `≤Z`, `g′∈{1,2}`, and distinct primes r in `(w^40,2w^40]`, all `3 mod 8`, whose product is `P₀=L^o(1)`. Let Q be any set of `I` distinct primes `L^1900<q′<L^2001` of class `7 mod 8`. Require

    P₀ ∏_{q′∈Q} q′ | B²+4pg′,     I≥K+ω(B)+2.                       (1)

Write `ω(B)` for the number of distinct primes of B. The law in §5 supplies the size and divisibility conditions whenever its multiplicity is high; (1) is **not** known unconditionally at the prescribed p.

**Test.** A veto is a squarefree divisor `d>1` of B with

    (d/r) constant on the tags r|P₀,     (d/q′)=−1 for EVERY q′∈Q.    (2)

The constant may be either sign. Here and below single prime denominators indicate Legendre symbols. If there is **no** veto, then we get a chain, in (credit, minimum debt) notation,

    (D₀,G/D₀) → (G D,y) → (H,b),      G/D₀ > y > b,      y|H,       (3)
    L^3000 < y ≤ L^355000000,          log G ≪ l²/w^1.1.

`D₀` denotes the gcd in the first lift, not the number of root classes. There are `≫L^3000/log L` distinct y for the same choice of the source product made below. Both transfers are whole; even the first **price** G is in the next credit. The last transfer need not credit G D. The existence of such a path was not inferred from a choice in each quotient.

More precisely the absent veto is **equivalent** to availability of a product

    m = ∏_{r∈E} r ∏_{q′∈S} q′,   |E| even,   |S| odd,   K≤|S|≤K+ω(B)+1,
    m ≡ −square of a unit mod 4h v,     h=4g′,   v=B².               (4)

Here E and S are subsets of the indicated actual primes. Every (4) gives (3) and `G≤L^{2002(|S|+1)}`. In particular **tag rank alone** suffices at bounded length: if there is no squarefree `1<d|B` with `(d/r)` constant, take any `K+1` primes q′, and all three debts in (3) are polylogarithmic. Section 4 gives a different bounded-length test on the full Q.

This change of target is important. A divisor `m|B²+4pg′` is **not** being asked to hit `−1 mod B`. Even a positive solution to (4) is not a payment; it buys freedom to choose y from a reduced progression before spending the other bank. Compare [RESONANCE](RESONANCE.md) §4 (`49e340ed9`), independently using the free h,v shift at activated prices `hv≡1 mod 4`, and [FORCE](../z132/FORCE.md) §1. Here h is even and the normalized price is a multiple of four. The middle lock is the same argument as RESONANCE §4, excluding zero by `(D,v)=1` and `v>1` instead of `D≡2 mod 4`.

## 2. Transfer from one long square-class hit

Fix (4). Put `a=hv`, `D=(ph+v)/m`. The primes of m are prime to B by (1), and `m≡7 mod 8`. The size bounds give

    a≤L^4001,      L^(1900K) < m ≤ L^{2002(|S|+1)} = p^o(1),

since `ω(B)≤log(2Y)/log Z`. Choose a prime `L⁸<t≤2L⁸` satisfying

    t≡3 mod 4,    (−p/t)=1,    ((m²+4a²p)/t)=−1,    t∤a m.          (5)

Indeed `Δ=m²+4a²p` is coprime to p and not a square: otherwise `(√Δ−m)(√Δ+m)=4a²p` has both factors positive and `<p`, impossible. Thus `−1,−p,Δ` are independent rational squareclasses. The Dirichlet GRH prime estimate for a nonprincipal character of modulus f on `(U,2U]` costs `O(√U log²(2Uf))` in log weights. Here `log f=O(L)`, and after projection the main term is `∼L⁸/8`; removing primes dividing am is harmless. No condition on the factors of `t+1` is needed.

For `z²≡−p mod t`, the two residues `−m±2az` have product Δ. Exactly one is a nonzero square. Require y in one of its square-root classes and also in a root class of `−m mod 4a` from (4). This fixes a **unit** class mod `4at≤L^4100`. Apply BACKBANK §§9–11 with `C=4100`, after choosing t and these roots. We get `≫L^3000/log L` distinct y as in (3), and on each y

    M=P ∏_{q∈S₁} q ≡ −1 mod y    for some odd subset S₁⊆A.         (6)

In addition `(y,m)=1`: use the construction there, whose y are products of primes in `((log L)^10000,2(log L)^10000]`, above every r and below every q′. This avoids applying an avoidance claim for a polylogarithmic integer to a possibly larger m. The two products m and M are **separately** used. Set

    G=(m+y²)/(4a),           H=(M+1)/4.

Thus `t|p+4G²`, `g|H`, `y|H` (y odd), and `y²=o(m)`, `G≫m/L^4001`. The three Type II lifts are

    k₀=(p+4G²)/t,              coefficient 1,   root G,
    k =4G D v−p=(v+D y²)/h,   coefficient G,   root D y,
    k₁=(p+4H² b²/g)/M,        coefficient g,   root (H/g)b.        (7)

For the first one `t x₀=p(t+1)/4+G²`, so `D₀=(G,x₀)=(G,(t+1)/4)≤(t+1)/4`. This gives `G/D₀>y`, since `1900K>355000000+4011`. At the last one odd-subset parity gives `M≡−1 mod 4g`; `4H≡1 mod M` and `M|b²+4pg` give integrality. We have `x₁=H V`, `M V=p+(H/g)b²`, `(V,b)=1`. At both ends `k_i=p^{1−o(1)}` are direct and `3 mod 4`, with `x_i/k_i`, the coefficient times the square of the root and the indicated debts all `p^o(1)` (in particular `log M=O(nl)=o(L)`). Thus the two strict size tests of CHARGE §3 hold with squarefree coefficients, and these are unrestricted minima.

For the middle lift, `x=G D v`, `m k=p y²+4G v²`, so `k=p^{1−o(1)}` and `0<k<p`, `k≡3 mod 4`. Indeed `y²=o(m)` and `G v²=p^o(1)`. Since y is a unit modulo 4a and `v|a`, we have `(y,v)=1`, so the gcd is D. Multiply `v+D y²≡0 mod k` by `4G D` and use `4x≡p` for the required congruence. This verifies all credits and debts in (3).

**Middle lock.** Write `J₁=Gv²`. Then `(y,J₁)=1` by the formula for G and `(y,mv)=1`. For any competitor of debt `z₁≤y` write `x=F c V₁`, coefficient F, gcd c, root `c z₁`. Since `k|V₁+p^δ c z₁²`, `δ=0,1` in II,I respectively (multiply the lift test by `V₁`), we have

    II: k | V₁+c z₁²,          I: k | y² V₁−4J₁ c z₁².

Equality to zero in I would imply `D y²=4v F c² z₁²` by multiplying by Fc and cancelling Gv. But `(D,v)=1` by `m D=ph+v`, `(ph,v)=1`, and `v>1` is prime to y. Hence in either case `V₁≥k/(2y²)` or `c≥k/(8J₁ y²)`. In the first range `F c²≤(x/V₁)²=p^{o(1)}` as an upper bound. The original test excludes I by size, and in II gives `k|F c² z₁² y²−J₁`, hence equality by size, impossible by `(J₁,y)=1`, `y>1`. In the second range `F V₁²≤(x/c)²=p^{o(1)}` as an upper bound. Multiply by `F V₁ y²` and use `x y²≡−J₁ mod k`:

    II: k | F V₁² y²−J₁ z₁²,       I: k | F V₁² y⁴+4J₁² z₁².

Again size excludes I and forces equality in II, so `y|z₁`. This proves the claimed minimum, without requiring that G be squarefree or prime to v. ∎

## 3. Exact obstruction and how many one-use primes it costs

Use additive binary notation for the vectors of Legendre signs on the **distinct** primes dividing B. Write `[u]` for the vector of a unit u and let V be the span of `[r]+[r′]` over all tag pairs. Every element of V is the vector of an even subset of tags: combine pairs by symmetric difference. Let W be the quotient by V and denote the images of `[q′]` by `u_{q′}`, the image of `[−1]` by b₀. Because 3² is 1 mod 8, the parity requirements in (4) already give a square for `−m mod 4h` (h is 4 or 8). At odd prime powers Hensel applies. Thus without length bounds (4) asks exactly for

    (b₀,1) ∈ span{(u_{q′},1): q′∈Q}  in W × 𝔽₂.                    (8)

Nonmembership gives a functional `(ψ,e)` vanishing on these columns and taking 1 at `(b₀,1)`. It cannot have ψ zero. A nonzero ψ corresponds to a squarefree `1<d|B`, evaluating `[u]` by `(u/d)` in multiplicative notation. Vanishing on V says `(r/d)` is constant. Vanishing on the columns and not the target says `(q′/d)=−(−1/d)` for all q′. Since the tags and q′ are all `3 mod 4`, reciprocity gives exactly (2), and conversely. This proof includes non-squarefree B.

If (8) holds, keep a basis of the displayed span chosen from the columns and set aside K other primes of Q. Solve for the target minus the sum of those K columns using the basis. This is possible since every column is in its span. K is even; combining the two subsets yields an odd S with `K≤|S|≤K+dim W+1`. The even tags then supply the error vector in V. This proves §1, including the length bound. In particular it is unnecessary to use most of Q merely to preserve a long enough label. ∎

## 4. A bounded-length strengthening at extreme multiplicity

Suppose additionally `I≥2^{ω(B)+1}+K`. This holds throughout `I≥L^η` for **each fixed** `η>0` and large p by roughness. Fix any positive integer f independent of p. If there is no (3) with

    G ≤ L^{2002(K+f+1)},

then **every** nonempty sublist of at most f primes from Q has a veto (2) on that sublist, possibly a different d on each. Indeed lack of a veto on the sublist gives a solution S′ of (8) there of odd length `j≤f`. If `j≥K`, use it directly. Otherwise, outside S′ there are at most `2^{ω(B)}` different `u_{q′}`, hence at least `(I−j−2^{ω(B)})/2 ≥ (K+1−j)/2` disjoint equal-value pairs. Adjoin exactly `(K+1−j)/2` pairs, giving length `K+1≤K+f` and preserving parity and the image in W. In either case adjust the even tags as before. The upper bound `K+f` here replaces `K+ω(B)+1` if necessary, with identical size estimates in §2. This would give (3).

In particular, under this failure, either some d vetoes the *entire* Q or `dim W≥f`. In the latter case there are at least `2^f−1` different nontrivial d with the constant tag sign, since they are exactly the nonzero elements of the dual of W. This does not infer a single veto from successively larger **fixed** f.

## 5. On the earlier incidence law

Use [TENSOR](TENSOR.md) §8's construction with `J=2⌈10⁵ w^1.1/2⌉` tags, `P₀` their product, but use primes `r≡3 mod 8` and require `q′≡7 mod 8`. Choose the tags as below, before any q′. For one `g′=1` or 2 at least half the primes of this r-class in `(w^40,2w^40]` split for `−pg′` by `(2/r)=−1`; call that subpool C. Take q′ in `(32Y/P₀,64Y/P₀]`, `P₀ q′|B²+4pg′`, `Y<B≤2Y` free of primes through Z, and with the launch required there: for `H′=(P₀ q′+1)/4`, some prime `L⁸<t′≤L¹⁶`, `t′≡3 mod 8`, divides `p+4(H′)²` with `(H′,(t′+1)/4)=1`. Count each pair `(B,q′)` once. Write μ for the projection of the uniform pair law and let Q at B be its incident primes, `I=I(B)=|Q|`.

We have `P₀=n^o(1)` and

    # pairs ≫ Y 2^J/(P₀ l²).                                        (9)

Indeed `P₀≡1 mod 8` so `P₀ q′≡−1 mod 4g′`. The extra fixed class mod 8 in TENSOR §8 changes the launch count by at most an absolute factor in its first and second moment tests: `t′` and `(t′+1)/4` are odd, and the p-twist remains nonprincipal. The same applies to the split root-discrepancy estimate on units mod P₀ by CRT. The new J differs by at most one; the number of tag primes dividing any frequency through `Z^1000` is still `o(J)`, so the same `Z^−3000` cosine bound, `Z^−500` discrepancy and sieve at `Z^100` apply. This proves (9) by that proof. For each fixed prime `Z<z≤exp(.01J)` the one-divisor bound

    μ{z|B} ≪ l (1/z + Z^−900)                                      (10)

holds even beyond the sieve range, by the mean discrepancy for roots after rescaling by this single z, as in KIT §2 or DIRECT §6.2: z is below q′ and permutes units mod P₀. The law does not assume q′ uniform when B is specified.

**Tag choice and deletion.** There is a choice such that outside μ-mass `o(1)`, **every** squarefree `1<d|B` with `(d/r)` constant on the tags has

    exp(.01J) < d,                 exp(.5J) < B/d.                   (11)

For the first assertion consider all squarefree `1<d≤exp(.01J)` supported on primes `>Z`. The functions `(r/d)` are unit vectors on the whole indicated prime class, with mean `o(1)` and pairwise inner products `o(1)` uniformly by Dirichlet GRH: distinct such quadratic primitive characters have nonprincipal quotient also after twisting at 8, log conductor `O(J)`, prime length `w^40`. These estimates are not on the p-twist. At most one has `|avg_C (r/d)|>.9`. Otherwise project `1_C−c` for `c` the relative size of C onto two such vectors. The sum of squared inner products is `≥2(.9c−o(1))²` whereas the Gram bound gives `≤(1+o(1))c(1−c)`, impossible since `c≥1/2`. Draw J tags independently in C. For each other d, the probability of constancy is `≤2(.95)^J`. The union cost is `o(1)`, and so is the repetition cost by fixed-AP PNT. Fix a distinct successful list. For the one possible exceptional d, delete B divisible by one fixed prime factor using (10). Reciprocity converts the tag test to `(d/r)` constant.

For the second assertion, fix q′ and `e=B/d≤exp(.5J)`. Every r has two opposite unit roots for B, and their Legendre signs at r are opposite since `r≡3 mod 4`. But `(B/r)=(e/r)(d/r)`, so there are at most **two** possible root vectors for B mod P₀. Together with the two roots at q′ and `Y<P₀ q′` this leaves at most four B per e per q′, even ignoring the sieve and launch. Divide by (9) to get `O(l² exp(.5J)/2^J)=o(1)` on μ. This part does not charge a multiplicity loss. ∎

**Join.** For the destination choose the specific KIT variant in DIRECT §7 *before* testing for the existence of its bank. Given any such bank, if there is no path of two strict drops to b with all minimum debts `≤exp(C₀ l²/w^1.1)` for a sufficiently large absolute constant C₀, then for every fixed `0<δ<1`, outside μ-mass `o(1)`:

* `I>n^{1−δ}`;
* **some single d** satisfies (2) and (11).

Indeed the first follows by DIRECT §7's one-target assertion: its absolute TENSOR §9 deletion is `≤Y n^{−1+o(1)}`, applicable with this unchanged Z and independent of the earlier q′ tests. Multiplying by the cutoff and dividing by (9) gives `≤n^{−δ+o(1)}`. A successful direct hit appends to `H′→B` and gives `H′→B→b` with the original middle debt, all polylogarithmic, by DIRECT §§1,5–7. Above the cutoff `I≥K+ω(B)+2` eventually, so §3 and the tag deletion give the second assertion. If one excludes **only** paths with a fixed polylogarithmic bound `L^{2002(K+f+1)}` on the debts, the first assertion remains, and on the additional range `I≥L^η` the conclusion of §4 applies with (11) for every nontrivial tag annihilator. One cannot automatically impose that additional range on μ.

## 6. Gap and screens

The key input to §2 is a sufficiently long divisor of a small shift in the required square class. Repeated primes are one way to build it, not a necessary condition on all such divisors. The missing input is not rank at a random modulus: (2) involves the actual primes of the *same* shift `4pg′+B²`, all chosen after B in that test. Even a small ambient exception estimate for tag rank must pay `I(B)≪L/l` on this law; `2^J=L^o(1)` does not suffice. The orientation argument for the complement in §5 loses the full number of possible e, and the sign argument for small d has no estimate of occurrence at middle d. We do not exclude (2) at all the needed B. Even its exclusion would not make b equal one. No arithmetic combining m and M into one payment divisor was found.

* F1: the split launch at `t′≡3 mod 4`, and the independent signs at t in (5), are unavailable at odd unit squares. No averaging of p, also for near-squares.
* F2: the literal 4 and its square and the class `4H−1` are used in the three locks. No claim for 8/131 or 8/241 or for an even-coefficient subline.
* F3: primality enters (5), the gcds and the locks; no extension to 105, 4545 or other composites.
* F4: neither ★, López nor II₁ is produced. No restricted prediction at 409, 2521 or 3361.

## 7. A single field for all affordable prime factors; the SOLID progressions

Here the input field is **not** preassigned and may vary with B. Let `F=B²+4pg′` in §1. Below F is the shift, not §2’s competitor coefficient; Q and T in §7.1 are a prime set and a cutoff, R there is BACKBANK’s prime product, and J in §7.2 is SOLID’s auxiliary product, not §5’s tag count. We can weaken (1)'s size range to `L^900<q′<L^2001` without changing (3): in §2 replace `1900K` by `900K`, using `900K>355000000+4011` for the first drop and `900K>2·355000000` for `y²=o(m)`. We can use a destination from [SEED](SEED.md) §1, use 2 (`495db1976`), **if given** such a bank: keep just n primes from its larger bank. The P condition for BACKBANK and the support-below-Z condition for SOLID hold since SEED's primes of P have size `O(w^120)` and `log P=o(l)`. Neither the Hughes proof nor the stated occurrence dichotomy in SEED is needed given this input.

### 7.1. Enlarging the test

Let `r_B=ω(B)+2`. More generally than (1), let Q consist of `≥K+r_B` primes in the indicated widened interval, of class `7 mod 8`, dividing F. We do not need tags for the deterministic assertion. Choose **either** of these cutoffs, with the corresponding bound on the opening size:

| cutoff T | upper bound for G in (3) |
|---|---|
| `L^C`, fixed `C≥2001` | `L^{2001K+C r_B}` |
| `p^(.11/r_B)` | `p^.12` |

In the second row, replace the `log G` bound in (3) with the table bound; y has the same polylogarithmic range in both. The first row still gives `log G≪_C l²/w^1.1`. In each row if **no** such chain exists, there are `i∈{0,1}` and a squarefree divisor `d|B` such that

    (−2^i d / z) = 1      at every prime z≤T dividing F.             (12)

In particular `d>1` and `(d/q′)=−1` on all of Q. This includes arbitrary additional small prime factors, not just those in the source law. If `P₀|F` with tags as before, then `(d/r)=(−1)^{1+i}` at every tag r. Conversely, (12) obstructs **all** products supported on these primes that are `−square of a unit mod 4h v`, not just long products or products of fixed parity. It need not obstruct an unrelated choice of shift.

**Proof.** In the elementary 2-group

    (ℤ/8)^× × ∏_{z|B, z prime} {±1}

take the vectors of all prime divisors of F through T, using the residue at 8 and the Legendre symbols on the right. All are units and the list contains Q (also in the second row because `r_B=O(l)`). If the vector of −1 belongs to their span, reserve a basis from the list, use K primes of Q outside the basis, then add a subset of the basis to reach −1. The resulting m has at most `K+r_B` prime factors, `m|F`, `m>L^(900K)` and `−m` a unit square modulo `4h v`; all factors in the product are distinct. Its size in the first case is at most the table bound, and in the second case `m≤L^{2001K}p^.11≤p^.12`. This is a sign correction with an actual bounded number of primes, not independent choices of products at each prime of B.

The proof of §2 works with this m. In (5) the square test still has `√Δ+m<p`, the conductor log is `O(L)`, and deleting prime factors of am is harmless. Avoid factors of m at the BACKBANK choice of y by excluding the product of those primes of m lying in its drawing pool: there are `O(l)` forbidden primes and the probability that any enters the common pool R is `O((log L)^7 l (log log L)²/(log L)^10000)=o(1)` using the prime pool counts in BACKBANK §§10–11. This is a deletion before fixing R, as in BACKBANK §11, **not** an invocation of its fixed-height avoidance bound with m as the forbidden integer. In the first row the remaining estimates of §2 are unchanged. In the second row the opening CHARGE lock has `x₀/k₀=p^o(1)`, its larger left side `≤p^{.96+o(1)}` and `k₀=p^{1−o(1)}`. At k we have `k≥p^.88`, `x/k≤p^.12`, `J₁≤p^{.12+o(1)}`. Thus the large-`V₁` competitor bound becomes `F_comp c²≤p^{.24+o(1)}` and the large-c one `F_comp V₁²≤p^{.48+o(1)}`, writing `F_comp` for the competitor coefficient. The largest dividend used for a size comparison there is `≤p^{.48+o(1)}`; the zero exclusions are identical. In particular no restriction was made on intermediate competitors at k. The last lock is unchanged.

If the target is not in the span, separate it by a linear functional. This gives a character which is **odd** on −1 and trivial on the listed primes. On odd units it has the form

    χ(u)=(u/d)(−1/u)^j(2/u)^i=(−2^i d/u),

with d squarefree dividing B: oddness fixes `j≡1+(d−1)/2 mod 2`, and reciprocity gives the last identity (Jacobi symbols). This proves (12), its stated consequences by the prime classes, and the converse by multiplicativity. ∎

### 7.2. A veto on almost full short progressions

Use the low-low triple law of SOLID §1 with its notation, but take `D_SOL=8J` there instead of `4g₀J`, and a reduced low class `a≡7 mod 8`. Then the high class `a′=−(P₀a)⁻¹ mod D_SOL` is `1 mod 8`. Choose its `J₀` tags by §5 above with `J₀` in place of J in that tag choice (`J₀` is the smallest even integer `≥w^1.18`). Set `g′=g₀`. Only the mod-8 classes of the low and high pools, and not the random root orientation, are being imposed by this change. The proofs of SOLID §§3–5 apply: the new D is prime to the tags, still a multiple of `4g₀J` and of size `exp(O(w log w))`; the ratio of the two reciprocal prime masses is unchanged up to `1+o(1)`. The moduli in its prime projections increase by a factor at most two and both orientations at each prime remain available. Thus the launch and the forced matching of the second moments there hold with the same errors.

Suppose there is no two-drop chain ending at b with the chosen upper cutoff for the opening minimum: use `L^{2001K+C(⌈log(2Y)/log Z⌉+2)}` in the first row, or `p^.12` in the second. This in particular excludes the polylogarithmic SOLID bridge (opening `≤Y^{1+o(1)}`). Except on probability `O(ε)`, `ε=exp(−w^.04)`, under its uniform triple law there is a d satisfying (12) and

    exp(.01J₀)<d,       exp(.5J₀)<B/d.                               (13)

At **every low prime incident at B**, `(d/s)=−1`; at **every high prime incident there**, `(d/r)=1`. This uses the same d even for the additional factors of (12). Moreover outside an `O(√ε)` fraction of the root progressions in SOLID §1, these claims hold on all but an `O(√ε)` fraction of their rough members. The progression conclusion is not that d is constant there.

Indeed the low multiplicity `≥Z^.05` in SOLID eventually exceeds `K+r_B`, and its primes lie in the widened range. Use all these primes as Q in §7.1. For (13) use the §5 Gram argument: `log d≤.01J₀` still costs `O(w^1.18)` in log conductor, the same pool is long enough, and the union bound with `J₀` works. In this application delete the one possible exceptional d by deleting a fixed prime `z>Z` dividing it. For each low pair `s,s′` we have `M=P₀ss′≍Y/U²`, where `U=exp(w^1.14)`. The four root pairs at `s,s′` and the `2^J₀` orientations at P₀ give that many classes mod M. If `z|M` then `z|B` is impossible. Otherwise in each class at most `Y/(Mz)+1` members are divisible by z, against `≫U²/log Z` rough members by SOLID §5. This costs `O((log Z)(1/z+1/U²))=o(ε)` relatively even if z is above the sieve range. For `e=B/d≤exp(.5J₀)` use the two-orientation-vector argument in §5 here, giving at most eight classes mod M per e, each with `O(U²)` members. The relative cost is `O((log Z) exp(.5J₀)/2^J₀)=o(ε)`. This is a calculation on the actual low-pair law with the complete root classes; no count of d's after the sample has been ignored. Markov and the bounded ratio of the rough progression sizes give the last assertion.

**Remaining issue.** For a fixed d one could partition the prime pools by `(d/s)` before testing balance. This is not a partition fixed in advance for (12). Even in one good progression every such d can be different: a d in (13) cannot divide two of its members, since it is prime to M and `exp(.01J₀)>4U²` eventually. The same holds for the complements B/d. Thus the coherence of the obstruction over **all factors at one B** has not been made coherent over different B's. This also distinguishes a signed partition depending on the whole B from a fixed orientation at each low prime. I do not have a contradiction to SOLID's concentration or a new smaller Y from SEED.
