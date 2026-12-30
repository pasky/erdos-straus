# FUSE — what a diagonal miss costs in the actual bank

## §0

Result: On a modified [KIT](../z132/KIT.md) §1 incidence law at one p, one common tag set removes the low-order Fourier obstruction **on the payment modulus `4b` of that very incidence**, up to a possible favorable quadratic term. Outside `o(1)` of the law at multiplicities `n≤I_b≤K`, a miss forces at least `N^{1/2−o(1)}` times the uniform collision rate for products of just `(1+o(1))log X/log N` primes from **every** subbank of size `N≥n` there. Here `K=n^{(1+o(1))log log(w^1.2)}`. This is a one-sided test, not a proof of the required upper bound or a bound on the mass at `I_b>K`.

Result/Label (§6): PROVED rel. the §2 incidence supply: outside `X^{−.008+o(1)}` of μ, **no single q with any of the common tags** pays the negative target. Not an exclusion of the complementary target.

Label (§§1–5): CONDITIONAL on the applicable [CUT](../z132/CUT.md) §§1–2 and KIT §§1,7.2 inputs at `64dabdfcc`, including Dirichlet GRH, Dedekind ERH, Kummer theory, conductor-discriminant and the uniform Hecke explicit-formula input of KIT §7.2 (external Lean verification reports for the RH inputs as there, unrefereed; no formalization or independent verification here). Also fixed-AP PNT, Brun–Titchmarsh, Mertens, reciprocity, CRT, elementary moments, finite Fourier analysis, Gram matrix bounds and Hoeffding. Only the optional diffuse conclusion uses KIT §1's adaptations of Hughes including proof internals and its further §0 inputs.

Scope: At each sufficiently large prescribed hard prime, no effective onset or priority claim. No claim that concentration occurs. No transfer from independent earlier receivers to the diagonal. No ES conclusion. The [DIRECT](DIRECT.md) §7 (`daa9aac62`) sign selection and [BACKBANK](BACKBANK.md) §5 (`642ebe5f0`) twisted Kummer test are adapted here; sibling links resolve on integration. Compare also [TENSOR](TENSOR.md) §9 (`f0cc18dc8`) and [BUNDLE](BUNDLE.md) §3 (`c8ed66df6`); in their absolute collision bounds the tested receiver can vary **after** the bank is fixed.

Review: Independent hostile cross-lab Opus 5.5, [ACCEPT-WITH-FIXES](../../data/z133/xreview/REVIEW_FUSE_OPUS.md) (`9ac7243f5`, link resolves on integration) on `4b83e9792` §§0–6, by hand at parameter level including the BACKBANK §5.2 and CUT §2 interfaces. Exact payment replays (3,636 hits mod 4b and 6,452 mod b), small exhaustive subset Fourier checks, toy Parseval and parameter arithmetic. Not a reproof of the modified CUT discrepancy or launch constants, KIT's Hecke input, GRH/ERH or Hughes diffuse branch; no onset, priority or large-scale collision check. The new §6 short-label exclusion at `19796b5ad` was **not independently reviewed**; the director checked the short j count and q divisibility. Review fixes here not separately re-audited.

Triage: NULL (partial diagonal test).

STATUS delta: none.

## 1. Payment and one-sided test

Fix a prime `p mod 840 ∈ {1,121,169,289,361,529}`. Use

    L=log p,   X=L^1000,   l=log X,   w=log l,   a=w^1.2,
    n=⌈exp(a)⌉,   K=⌊exp(a log log a)⌋,   J=2⌈10⁹ a log a / 2⌉.

The sampling in §2 gives pairs `(b,q)` with common `g∈{1,2}` and a common product P of J distinct small primes `r≡3 mod 8`. For `Q=32X/P` it has

    X<b<2X,   4g|b,    Q<q≤2Q prime,    q≡7 mod 8,
    Pq | b²+4pg,          P=X^o(1).

Write `I_b` for the number of q paired to b. Sample the pairs with equal weights, projecting to μ on b; **do not condition on concentration**. At a given b use any N of its q's, a set A. We use `n≤N≤I_b≤K` for the quantitative test. Put

    M=4b,      Γ=ker[(ℤ/M)^× → (ℤ/8)^×],     t=b/(4g),     F=p+4g t².

Every

    m=∏_{r∈E} r ∏_{q∈S} q,     E⊆{r:r|P prime}, |E| even,
                                S⊆A, |S| odd                              (1)

is `−1 mod 8`, divides F, and has `log m=O(Kl)=o(L)`. Indeed `4gF=b²+4pg`, and q's and tags are all distinct. We seek either `m≡−1 mod M` or `m≡−p mod M`. These are stronger sub-tests of [MICRO](../z131/MICRO.md) §5: already `m≡−1 mod b` or `m≡−p mod b` pays. In the first case set `k=F/m`; in the second set `k=m`. In both, `k≡−p mod b` since `F≡p mod b`, `0<k<p` by size, and `k≡3 mod 4` follows from `m≡−1 mod 8` and `F≡1 mod 4`. At `x=(p+k)/4` the Type II lift `G=g,u=t` has `G|x, k|p+4Gu²`, credit `Gt=b/4`, debt one. Explicitly `x=gtV` and `j=(V+t)/k` is integral by `k|4gt(V+t)` and `(k,4gt)=1`; the denominators are `x,pgtj,pgVj`. No earlier denominator or credit retained, and this **need not credit all of b**. Compare [MICRO](../z131/MICRO.md) §5 and [RELEASE](RELEASE.md) §4 (`d1047aec6`); we do not require payment at the given unpaid level or with its second slot.

**Theorem.** For the §2 choices there is a set of b of μ-mass `1−o(1)` on which the following implications hold simultaneously. If `n≤I_b≤K`, then for **every** A as above:

* In every quotient of Γ of size `≤K` the values `−m` from (1) hit the identity, even with S any fixed odd subset (E may depend on the quotient and S).
* If (1) misses `−1 mod M`, there is a character χ of Γ of order `>K` and a sign η with

      ∑_{q∈A} (1−η Re χ(−q)) ≤ 5l.                                    (2)

  Put `h=⌈(l+2 log N)/(log N−2w)⌉`. For two independent uniform h-subsets B,C of A,

      Pr[B≠C, ∏_{q∈B}q ≡ ∏_{q∈C}q mod M]
          ≫ √N/(h√l |Γ|) = N^{1/2−o(1)}/|Γ|                            (3)

  (the equality denotes the scale of the lower bound). Here `h=(1+o(1))l/log N`. In particular an upper bound `N^.49/|Γ|` on this off-diagonal probability at **one such good b and one A** would pay, by one actual (1).

There is no assertion of a conditional probability `1−o(1)` **within** a rare tier. In particular, if the b's in this tier admitting any A with that upper bound have μ-mass bounded below, there is a payment for all sufficiently large such inputs. Under failure of ES at p, either the optional KIT diffuse conclusion holds or all but `o(1)` of μ lies in the **union** of `{I_b>K}` and the good tier `n≤I_b≤K` with (2)–(3) for every A. In the latter alternative no claim that both parts have positive mass.

**Screens.** F1: `q≡7 mod 8` split for `−pg` is impossible at an odd unit square for either g. F2: literal `4g`, square 4 and label parity; no extra even-factor assertion for 8/131,241. F3: p prime in sign twists and unit checks; no assertion at 4545. F4: neither (1)'s hit nor ★, López or II₁ is asserted at 409,2521,3361. The proof includes near-squares in the fixed-p range. No products from different b, generation with repetitions, two-sided asymptotic or average over p. The new step toward B2 is charging a possible small-order obstruction **at b** despite the tag divisibilities fixing b-classes. The collision gap at this same b is substantial (§6).

## 2. Selecting the tags and sampling b

Use CUT §2's `D,E` (the letter E in (1) is unrelated), now with parameter `Z=a` as in KIT §1. Thus D has `⌈10000a⌉` distinct prime factors in `(a²⁰,2a²⁰]`, E has `⌈100a⌉` in `(a⁴⁰,2a⁴⁰]` chosen with CUT's sign test for the optional diffuse outcome. Take

    R=4g D²E,       log R≤.00045J,
    Ω={b=Rz : X<b<2X, (Rz)²≡−4pg mod P},       M₀=2^J X/(RP).

In particular `|Ω|∼M₀`. Only the prime ranges and size of R are needed outside the optional conclusion.

**Gram selection, including the 2-part.** In `(a³⁰,2a³⁰]` take primes r in class `3 mod 8`. Choose g so that at least half of this class split for `−pg`, possible since `(2/r)=−1`. Write C for this split pool. Consider primitive Dirichlet characters of conductors `≤exp(.006J)`, identifying characters differing by a twist modulo 8 (equivalently their quotient on common units factors through 8). Ignore the principal equivalence class. Each representative has mean `o(1)` on the **whole** prime class, and representatives of different equivalence classes there have inner product `o(1)`, uniformly: the quotient remains nonprincipal on twisting by 8. Use Dirichlet GRH as in CUT §2 with log moduli `O(J)`, at length `a³⁰`, and fixed-AP PNT. Prime divisors of the moduli omitted in comparisons cost `O(J)` terms. In particular representatives in the same equivalence class have means of equal modulus up to `o(1)` on C.

At most one equivalence class has a representative with mean of modulus `>.73` on C. Indeed if C has relative density c, two give projections of `1_C−c` of total squared modulus `≥2(.73c−o(1))²>(1+o(1))c(1−c)` for `c≥1/2`, contrary to the two-vector Gram bound (inner product normalized on the whole class). If present, the exceptional class equals its conjugate up to twisting by 8: one can also compare the representative directly with its conjugate. We cannot rule out this exception by the same GRH estimate: the split pool C involves the p-character on primes of size only `a³⁰`, too short for that estimate at conductor p. Write ψ for the exceptional representative and f for its conductor. Thus `ψ²` factors through 8 and ψ on the kernel of reduction to 8, taken modulo `lcm(8,f)`, has order two.

Select J distinct r in C as P so that every nonexceptional character in the test, including all its representatives of the indicated conductors, has **absolute real part of its empirical mean** at most `.97`. For independent uniform draws the failure probability per character is `≤2 exp(−(.24−o(1))²J/2)` by Hoeffding, against at most `exp(.012J)` characters. Repetitions cost `O(J²/|C|)=o(1)`. Fix P before sampling q. Its product is `1 mod 8`.

**Launch.** Use the incidences in CUT §2 (5) with this P and R. Require `q≡7 mod 8`, and if there is an exception require

    (q,f)=1,      ψ(−q)=1.                                           (4)

Count each `(b,q)` once with `b∈Ω`, q a prime in `(Q,2Q]` as above, `q|b²+4pg`, q passing the CUT discrepancy test and admitting some prime `L⁸<t₀≤L¹⁶`, `t₀≡3 mod 8`, `t₀|p+4H²`, `(H,(t₀+1)/4)=1`, `H=(Pq+1)/4`. These are actual KIT first transfers with (exhibited credit, minimum debt) `(1,H)→(H,b)` at their two direct levels, minimizing over both types and all lifts separately at each level, by CUT §§1–2. We use just the incidences. In particular

    ∑ I_b ≫ M₀/l,       I_b≪L/l,
    μ{d|z} ≪ 1/d + exp(−.009J)       (1≤d≤W²),      W=K^100.         (5)

Here are the changes in that proof. Project at the fixed 8-class instead of `4g`. If an odd prime of f divides P, ψ cannot occur on Γ since `(M,P)=1`; in that case we still impose (4) but do not need it in the Fourier argument. When f has an odd prime factor λ, require `t₀≢−1 mod λ` for one such λ. This preserves a positive reciprocal mass in CUT's split `t₀` pool by the same GRH projection (`λ≤f=L^o(1)`, loss at most half before the bounded-sum restriction; take its absolute cutoff sufficiently large). For each `t₀`, at λ the launch test on q is free, so (4) halves its unit-class main term: the local component of ψ there is nontrivial quadratic. If f has no odd factor, the sign halves the lift count above the 8-class. The joint upper bound for two `t₀` uses only the two orientation classes as in CUT. The splitting twist remains nonprincipal at p, and per-class relative GRH errors remain power small since `8f L³² L²/√Q=X^{−.466+o(1)}`. Thus the same positive proportion of the split dyad up to constants passes launch. The discrepancy deletion over the **entire** split dyad costs `o(1)` relatively. It gives `≫2^J/R` roots per retained q and at most `O(2^J/R)` there; changing J by at most one does not affect the cosine proof in CUT. For the last estimate in (5), repeat that discrepancy argument at the single multiplier `Rd` in place of R, before launch. A common factor of d and P forbids the event; otherwise `d<q`, and the averaged absolute cosine estimate is unchanged. With frequency cutoff `exp(2·10⁷ a log a)` the mean discrepancy is `≪exp(−.01J)` for large p. The normalized interval length at this d is `≤1/(32Rd)`; divide the resulting pair upper bound by the lower bound in (5). This proves (5) since `log R≤.00045J`. There is no uniformity assumption on q conditional on b.

For the optional diffuse claim, **if `μ{I_b<n}≥n^−.5`**, the distinct count is `≫M₀/(l n^1.5)`, so the deletions of relative sizes `O(n^−1.98+n^−8+n^−100)` in CUT §§3–4 as adapted in KIT §1 give its diffuse conclusion. These deletions precede requiring q. This is why the absence of that conclusion would leave `1−o(1)` mass at `I_b≥n`.

## 3. Keeping the number of low-order characters under control

Write `z=z₀v` with z₀ supported on primes `≤W`, v on primes `>W`. In (5) one can discard `z₀>exp(.0001J)` at μ-cost `o(1)` **without** a multiplicity cutoff. Indeed the expected log contributed by prime powers `y^j≤W²`, `y≤W`, is `O(log W)` by (5) and Mertens. A larger power requires a power in `(W,W²]`. For the latter the sum of reciprocals is `o(1)` (split the bases at `√W`, using a geometric tail for each and exponent at least two above `√W`); the discrepancy terms are negligible. Now `log W=o(J)`.

The remaining deletions in this section are ambient in Ω, each at most `O(M₀ K^−5)` integers, hence cost `o(1)` in μ **restricted to `I_b≤K`**, by (5). We can suppose v squarefree: for `y>W`, `y²≤X/(RP)` count multiples in each of the `2^J` classes at cost `O(M₀/y²)`; for larger y use `O(X/(Ry²))` without classes. We may also suppose some prime of z exceeds `P⁸`: the count of `P⁸`-smooth integers `≤2X/R` is `≪(X/R) exp(−c l/log P)` up to a factor polynomial in `log P`, by Rankin with exponent `1−1/(8 log P)` and Mertens. Here `log P=O(a(log a)²)`.

For **each** positive `s≤K`, define

    C_s(v)=∏_{y|v prime} gcd(s,y−1).

We can suppose `C_s(v)≤exp(.0001J)` simultaneously. This counts characters of order dividing s on v, not just individual local orders. Put `σ=(log log J)/(20 log J)`. Uniformly for these s,

    ∑_{e≤2X} C_s(v(e))^σ/e ≤ exp(w^{1+o(1)}),                        (6)

where `v(e)` denotes the part above W, with the same product definition even if e has repeated factors. Indeed the log of the Euler product upper bound is at most

    O(w) + O(1)∑_{d|s} d^σ ∑_{W<y≤2X prime, y≡1 (d)} 1/y
       ≪ w ∑_{d|s} d^σ/φ(d).

Use Brun–Titchmarsh on dyads since `d≤K=W^.01`. The log of the final divisor sum is `≪∑_{r|s prime} r^{−1+σ}` by its Euler factors. Through `J²` this is `O((log J)^.1 log log J)` by Mertens, and above `J²` it is `o(1)` since `log s≤J`. Thus the divisor sum is `w^o(1)`.

To average over Ω single out a prime `Y>P⁸` of z and write `e=z/Y`. At fixed e there are `O(M₀/e)` possibilities for Y by the classes, even ignoring primality; e is a unit mod P and `e≤2X/(RP⁸)`. This last factor costs at most `K^σ` in the moment. By (6), Markov and a union over s, the ambient exception is

    ≪ M₀ K^{1+σ} exp(w^{1+o(1)}−.0001Jσ) ≪ M₀ K^−5,

since `.0001Jσ≥1000 log K` for large p. These bounds apply also to all divisors of the remaining v. By CRT, `Γ=Γ_α×(ℤ/v)^×` with `Γ_α=ker[(ℤ/(4Rz₀))^×→(ℤ/8)^×]`, since v is odd and coprime to `4Rz₀`. Thus at most `|Γ_α|·C_s(v)` characters of Γ have order dividing s. In particular the total number of characters of Γ of order `≤K` is at most

    4R z₀ · K exp(.0001J) ≤ exp(.0007J).                            (7)

The same bound works if any subset of the v-components has been stripped away. This use of a small moment for **one s at a time** avoids a bound exponential in `ω(v) log K`.

## 4. A twisted tag test on this diagonal

For a character χ of Γ, extend it to a character on units modulo M (finite abelian character extension). Write its value as `α β`, with α on `4Rz₀` and β on v. Only the two signs below can interchange under changing the extension, since all r are `3 mod 8`. Define

    F_±(χ)=∏_{r|P prime} (1±Re χ(r))/2.

Let d be the conductor of β. On the surviving z in §3, the ambient sum of `F_++F_−` over z and characters of order `≤K` on Γ with `d≥exp(.005J)` is

    ≤ M₀ exp(−.0012J).                                              (8)

All local orders of β are `≤K` since the entire v unit group is in Γ. We give details, because testing a fixed character independently of b, or ignoring the factor P in the ambient cost, would not prove this.

**Local estimate.** At a prime y in a dyad `(U,2U]` above W (partial dyads allowed), sum the phase `θ(B)` over y and all local characters θ of exact order `2≤s≤K` at y for a positive rational `B=∏_{r|P}r^{c_r}`, `c_r=0,±1`, with some nonzero exponent and no r in the support dividing s. The absolute bound is `≪√U s⁶ l^C` with absolute C. The same holds with a factor `2^J` on the right when requiring `(R e y)²≡−4pg mod P` at fixed `(Re,P)=1`, for `U≥P⁸/2`.

Indeed use KIT §7.2 as in BACKBANK §5.2. Over `ℚ(ζ_s)` the Kummer symbol of B is of order s by the unit-size nonzero valuation `±1` at an unramified r. The degree-one primes over y give the indicated sum of exact-order characters, with multiplicity. For the classes modulo P project by Dirichlet twists, costing at most `2^J` in absolute coefficients. For `s>2` the symbol cannot cancel a norm twist: complex conjugation on ideals inverts the symbol of the rational radicand but preserves the norm twist. The primitive nonprincipal Hecke explicit-formula bound specified in KIT §7.2 gives the estimate: the positive integral representative after reducing exponents has log `O(s log P)`, the relative binomial discriminant has norm of log `O(s³ log P)`, and the norm-lift modulus divides `P𝒪` at finite places. Thus the squared log cost is `O(s⁶ l^C)` including field discriminant and degree terms; removing higher powers and higher degrees costs `O(s√U log²(2U))`, and primes of `sP` are below the dyad. Apply partial summation. Without twists the argument works also at `s=2`. With the classes and `s=2` use ordinary reciprocity: on either odd class mod 4 the symbol is a fixed sign times the product of `(y/r)` on the nonzero exponents. Flipping one such root of y modulo r interchanges the signs since `r≡3 mod 4`; main terms cancel over the **whole list** of root classes, and Dirichlet GRH bounds the error. There is no such cancellation claimed on an individual root class.

**One very large active prime.** If `y>P⁸` is active in β, write `e=z/y`. At fixed e list all residual characters on the remaining components of order `≤K` as in (7), with a fixed extension on the 2-part. Ignore later restrictions on y except its dyad, root classes and primality. For a fixed local order s drop from `F_±` the factors with `r|s`, losing `o(J)` factors. Expand the remaining product: absolute coefficient sum ≤1, constant coefficient `2^{−J+o(J)}` and the other terms are the local phases above times fixed phases. In this nonnegative enlargement y may even divide e: interpret the test as the product of separate evaluations. For the constant count all `≤K²` local characters summed over orders and all integers in the classes; for the rest use the local estimate. On the dyad the cost per residual character is

    ≪ 2^J ( 2^{−J+o(J)} K² U/P + √U K⁷ l^C ).

Here `P/√U≪P^−3`. Sum over e with `eU≤2X/R`, the `O(l)` dyads, signs and (7). This is `o((8))`, notation meaning little-oh of the right side.

**Only smaller active primes.** Now a prime `Y>P⁸` of z is inactive. Choose distinct active primes `W<y_i≤P⁸` greedily until their product D first reaches `exp(.005J)`. There are `m≤1+.005J/log W=O(log a)` of them. Write `z=eYD`; at fixed e,D the possible Y cost `O(M₀/(eD))` by classes modulo P. The test does not depend on Y. On ordered dyads for the `y_i`, of lower endpoints `U_i`, put `H=∏U_i`, so `H≥exp(.0049J)` for large p. Replace `1/D` by `1/H`. There are `exp(o(J))` choices of dyads and m, since `m=O(log a)` and `log l=w`.

For each fixed e and residual character in (7), sum over local orders `2≤s_i≤K`. Drop factors `r|∏s_i` in the nonnegative test; there are `o(J)` since `m log K≤.00005J+log K` and `log r≥30 log a`. Enlarge to allow repeated primes and overlaps before expanding. The constant term costs at most `2^{−J+o(J)} H (2K²)^m`. Every nonconstant term has a usable nonzero exponent at **each** local test; apply the untwisted estimate separately. After summing orders and dividing by H, the total is

    ≪ 2^{−J+o(J)}(2K²)^m + H^−.5 (C₁ K⁷ l^C)^m ≤ exp(−.002J)

for large p: `U_i≥W/2`, `W=K^100`, so the second term is at most `H^−.42`, and `m log K≤.00005J+o(J)`. The sum over e of `1/e`, the dyad lists, signs and residual characters cost at most `exp(.0007J+o(J))`. This proves (8). ∎

## 5. From a miss to collisions

By (8) and Markov, except on `≤M₀ exp(−.0002J)` ambient z, the inner sum is `≤exp(−.001J)`. This fits (5)'s deletion budget at `I_b≤K`. For uniform even E the Fourier coefficient of its product is

    ∏_{r|P} ((1+χ(r))/2) + ∏_{r|P} ((1−χ(r))/2),

with squared modulus `≤2(F_++F_−)`. Thus (7) and Cauchy bound the sum of the absolute coefficients on §4's list by `o(1)`.

For `d<exp(.005J)` the extended character has conductor `≤4Rz₀d<exp(.006J)`. Unless its restriction is principal or the exceptional ψ of §2, the selected r's give `F_±≤exp(−.015J)` by the empirical real-part bound and `1−u≤exp(−u)`. In passing to primitive characters no values on the tags are lost, as `(M,P)=1`. Sum by (7). Thus the **entire** low-order nonprincipal list except possibly ψ contributes `o(1)` absolutely. If ψ occurs then `f|M` (twists modulo 8 do not affect inducibility) and its even-subset coefficient is nonnegative or negligible: all r have the same `ψ²(r)=±1`. In the real case both products are nonnegative; in the imaginary case their sum has modulus at most `2·2^{−J/2}` and may instead be included in the error. By (4) every `−q` has ψ value one. On Γ the transform of `−m` is the tag coefficient times that of the odd-subset product of `−q`'s. The exceptional term therefore cannot cancel the principal one at the identity, up to the stated error. Fourier inversion on any quotient of size at most K gives the first assertion, with S fixed.

A miss in Γ implies some character of order `>K` has absolute odd-subset coefficient at least `1/(10X)`, since `|Γ|≤8X`, and every tag coefficient has modulus at most one. For uniform odd S the coefficient is the **difference** of the two products above with `χ(−q)` in place of `χ(r)`. The modulus is at most `∑_{η=±1} exp(−∑_A(1−η Re χ(−q))/4)`. This proves (2).

For a uniform h-subset B and each integer `1≤j≤√N/(10h√l)` the expected distance of `∏_{q∈B}χ(−q)^j` from `η^{jh}` is at most `jh√(10l/N)` by telescoping on the unit circle, Cauchy and (2). Thus its mean has modulus `≥1/2`. These powers of χ are distinct. Parseval for the h-subset distribution on Γ gives collision probability `≫√N/(h√l |Γ|)`; negating every prime does not affect equal-size collisions. Identical subsets cost `1/binom(N,h)≤1/(XN²)` since `h≤l²`, `binom(N,h)≥(N/h)^h` and by the choice of h. Subtracting proves (3). All character and subset choices here follow the draw of the **same b**. ∎

## 6. The single-q test and what remains

**Short negative labels.** Outside a μ-mass `≤X^{−.008+o(1)}` there is no divisor `m|F` with `m≡−1 mod 4b`, `m≤4b X^.99` and even one prime factor q in `(Q,2Q]` (whether or not paired to b). This includes every choice of a single bank prime and a subset of the common tags since then `m≤64X`. There is **no** multiplicity cutoff here.

In fact `j=(m+1)/(4b)` is an integer `≤X^.99+1` and

    q | 1 + 64pg j²,

by multiplying `b²+4pg` by `16j²`. These integers together have `O(X^.99 L/l)` possible q by size. At each q count at most `2^{J+1}` b by `Pq|b²+4pg` and `Pq>32X`; even charging **all** incidences at these b costs at most `O(X^.99 2^J (L/l)²)` pairs by (5). Divide by the supply in (5), using `RP=X^o(1)` and `L=X^.001`. The same calculation works with `−1 mod b` and the same height bound, replacing `64pg` by `4pg` and the j bound by `4X^.99+1`. The complementary target `−p mod 4b` does not give a short j by this argument. This is the short private-divisor obstruction also seen in MICRO §2, here measured on the entire incidence law, not a proof of failure on any particular b.

At fixed p all the labels in (1) live on the one integer F. A positive incidence mass at `n≤I_b≤K` alone does not force any upper estimate against (3). In particular picking B,C first and charging divisors of the nonzero difference does not sample the indicated law: two distinct q's of B already force `b²≡−4pg` modulo their product, which exceeds `2X` and leaves at most four b in range. This is quite different from testing a **different** receiver after choosing a bank. Nor do we get a bound on the weighted tail above K from `I_b≪L/l`. The result isolates a test at a degree near the first one with enough products to count, rather than a construction of the final subset.
