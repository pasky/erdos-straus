# SPLICE — changing the middle debt, using the repeated prime factors on their own shift

## §0

Result: Given one KIT bank at `X=(log p)^1000`, a second, highly repeated arrival at `B≍X²` needs only a **quadratic** test on its own prime factors to give two strict whole-debt decreases among unrestricted minima ending at the KIT debt b. Failure has a single squarefree witness `d|B` on which **every** repeated prime has one prescribed adverse sign. At almost all incidences both d and B/d must be large. A bounded-length version keeps all three debts polylogarithmic (§§1,4).

Label: CONDITIONAL on [BACKBANK](BACKBANK.md) §§9–11 (`d3012fea6`, including Dedekind ERH and its uniform Hecke input); [DIRECT](DIRECT.md) §7 (`daa9aac62`) and [TENSOR](TENSOR.md) §§8–9 (`f0cc18dc8`) with their §0 inputs for the joined alternative in §5. Also [KIT](../z132/KIT.md) §2 and [CUT](../z132/CUT.md) §§1–2 launch arguments, [CHARGE](../z129/CHARGE.md) §3, Dirichlet GRH and its ordinary prime-character estimate as there, CRT, Hensel, fixed-AP PNT, reciprocity, Erdős–Turán, the dimension-one lower linear sieve, Gram bounds and elementary linear algebra. External GRH checks as reported in KIT; deductions not formalized. Given the destination, no Hughes input; the separate diffuse outcome in KIT §1 needs its §0 inputs, including adaptations of Hughes. Sibling links resolve on integration.

Scope: At each sufficiently large prescribed hard prime, for a modified earlier law, not for arbitrary given debts. Two separate products, **never** a product of factors from different shifts. The new middle debt y replaces B, and the original incoming denominators are not retained. No proof that even one repeated arrival passes the sign test; neither payment nor ES. No effective onset or priority claim.

Review: none.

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

This change of target is important. A divisor `m|B²+4pg′` is **not** being asked to hit `−1 mod B`. Even a positive solution to (4) is not a payment; it buys freedom to choose y from a reduced progression before spending the other bank. Compare [RESONANCE](RESONANCE.md) §4 (`49e340ed9`), independently using the free h,v shift at activated prices `hv≡1 mod 4`, and [FORCE](../z132/FORCE.md) §1. Here h is even and the normalized price is a multiple of four. The lock below avoids the `D≡2 mod 4` test of RESONANCE.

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

For the middle lift, `x=G D v`, `m k=p y²+4G v²`, so `k=p^{1−o(1)}` and `0<k<p`, `k≡3 mod 4`. Indeed `y²=o(m)` and `G v²=p^o(1)`. Since `(y,v)=1` the gcd is D. Multiply `v+D y²≡0 mod k` by `4G D` and use `4x≡p` for the required congruence. This verifies all credits and debts in (3).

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

then **every** nonempty sublist of at most f primes from Q has a veto (2) on that sublist, possibly a different d on each. Indeed lack of a veto on the sublist gives a solution of (8) there of length at most f. Outside that solution there are at most `2^{ω(B)}` different `u_{q′}`, hence at least `K/2` disjoint pairs of equal value for large p. Adjoin that many pairs to the solution for (4), preserving parity and the image in W, and adjust the even tags as before. The upper bound `K+f` here replaces `K+ω(B)+1` if necessary, with identical size estimates in §2. This would give (3).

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

The missing input is not rank at a random modulus: (2) involves the actual primes of the *same* shift `4pg′+B²`, all chosen after B in that test. Even a small ambient exception estimate for tag rank must pay `I(B)≪L/l` on this law; `2^J=L^o(1)` does not suffice. The orientation argument for the complement in §5 loses the full number of possible e, and the sign argument for small d has no estimate of occurrence at middle d. We do not exclude (2) at all the needed B. Even its exclusion would not make b equal one. No arithmetic combining m and M into one payment divisor was found.

* F1: the split launch at `t′≡3 mod 4`, and the independent signs at t in (5), are unavailable at odd unit squares. No averaging of p, also for near-squares.
* F2: the literal 4 and its square and the class `4H−1` are used in the three locks. No claim for 8/131 or 8/241 or for an even-coefficient subline.
* F3: primality enters (5), the gcds and the locks; no extension to 105, 4545 or other composites.
* F4: neither ★, López nor II₁ is produced. No restricted prediction at 409, 2521 or 3361.
