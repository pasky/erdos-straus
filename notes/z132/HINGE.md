# HINGE — the two surviving forms of a paid second denominator

## §0

Result: At almost every prime `p≡1 mod 4` there are **two power-factor drops ending in payment** at three jointly chosen Type II levels (§5), with unique unrestricted unpaid minima and the displayed payment keeping the entire preceding credit and second denominator.

At a prescribed sufficiently large prime the low-price, low-debt version of this final move is equivalent to a short ★ hit with one parity condition (§6). A separate construction (§3) gives `≫log p` parameter pairs with a direct transfer from a power-sized unrestricted minimum y to one, crediting y and retaining the second slot `pC` but not all the credit. This gives exact equality `hk′=v` in the bound of [EIGHTH](EIGHTH.md) §5. Its payment (5) from `4p+y+m=16ytm` is classical; the extra assertion is the old minimum. Below equality there is only one further algebraic form outside power exceptions, also attained at genuine minima on progressions.

Label: §§1–2 and §4 PROVED elementary, §1 relative to EIGHTH §5 at `aaa59e166` (divisor bound, CRT and Rankin), §4 progression supply relative to Dirichlet, CRT and fixed-AP PNT for density. §3 PROVED relative to Bombieri–Vinogradov, Brun–Titchmarsh, PNT, partial summation, Cauchy–Schwarz, elementary divisor and squarefree counts and CRT. §5 PROVED relative to §2 including uniqueness, §3's standard inputs (BT inessential) plus [CHARGE](../z129/CHARGE.md) §3 (elementary lock), Mertens and the fixed-AP PNT. §6 PROVED elementary, using §2 (interpretation uses reciprocity; comparison with Burgess as in [LEAST](../z127/LEAST.md)). Neither almost-all construction relies on the exclusions or analytic inputs of EIGHTH. No GRH or prime-values hypothesis.

Scope: Positive transfer on a distribution family, **not** at every prescribed prime. Counts of parameter pairs in §3 or triples in §5, not of distinct starting minima. In §5 the payment is supplied by the input ★ identity `p=4ABt−A−B` (FRONTIER §2.1); the auxiliary first level is linked only by numerical divisibility `2rc|rt`. The finite λ-list argument gives no rate for §5's exceptional proportion. Partial credit is essential to these examples. No ES exceptional-set improvement or priority claim. In the positive result the old minimum is manufactured from data giving a classical two-divisor payment already. No descent from arbitrary states.

Review: Independent cross-lab Opus (ACCEPT-WITH-FIXES except J: ACCEPT). Each report details exclusions and replay ranges. No priority audit, asymptotic-scale test of the distribution results, or separate review of all later edits.
* At `4a3e5c3b1`, [A](../../data/z132/xreview/REVIEW_HINGE_OPUS.md) `b4f8f029e`, [B](../../data/z132/xreview/REVIEW_HINGE_OPUSB.md) `e812b9d40`, [C](../../data/z132/xreview/REVIEW_HINGE_OPUSC.md) `c57a77391`, [D](../../data/z132/xreview/REVIEW_HINGE_OPUSD.md) `599798c21`: §§1–4 including the §2 lock, identities, §3 BV steps, and model independence. EIGHTH §5 used at its interface (see §1 for its audits). Finite checks included bounded minima on and off the size hypotheses; C’s extra large §4 run timed out.
* At `0565630e4`, [E](../../data/z132/xreview/REVIEW_HINGE_OPUSE.md) `8fd449c75`, [F](../../data/z132/xreview/REVIEW_HINGE_OPUSF.md) `78eac5769`, [G](../../data/z132/xreview/REVIEW_HINGE_OPUSG.md) `04768e449`: §5, including both lock interfaces, the exact payment, the correlated c-factors and the two BV applications. F replayed 36 toy chains outside CHARGE’s sufficient range. E found five misses among 100 undersized examples, none among four meeting both proof inequalities; runs that timed out excluded.
* At `2931fa5f4`, [H](../../data/z132/xreview/REVIEW_HINGE_OPUSH.md) `8f0309eee` and [I](../../data/z132/xreview/REVIEW_HINGE_OPUSI.md) `54531de9f` checked the §6 pointwise rigidity and ★ equivalence, and the proposed one-predecessor corollary; H also checked the §2 lock. Small-size differences outside the hypotheses are real. At `f36584cd8`, [J](../../data/z132/xreview/REVIEW_HINGE_OPUSJ.md) `88e1880f0` independently verified just the added numerical illustration in §5 by exact enumeration in both types.

Triage: NULL for STATUS (partial descent with independent payment); §§1,6 BARRIER-SCOPED, merge with EIGHTH.

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|In §3, `D=16yt−1` gives `(−y/D)=−1` by Jacobi reciprocity (`D≡−1 mod 4y`, y odd). But (4) gives `4p≡−y mod D`, impossible at squares. §5 uses ★, also square-obstructed.|
|F2 numerator eight|The numerator enters both the two-divisor identity and the sign of the class of v. No claim for 131,241 with numerator eight.|
|F3 composites|Prime progression counts and primality exclude `v|d` in the old lock. No prediction at 4545.|
|F4 restricted|A Type II construction outside an exceptional set only. No implication at 409,2521,3361.|

The §3 count below produces actual tied divisors on the distribution family. It is not a lower bound at a fixed p or near a given square. Compare the exceptional-set and solution-count background of Vaughan and Elsholtz–Tao (STATUS §1A); no competitive exceptional bound is intended. Numerically vacuous: already §3’s range requires `P^.004≥3`, i.e. `P≥3^250`; the BV constants are ineffective.

## 1. Completing the classification up to power exceptions

Use [EIGHTH](EIGHTH.md) §5 (reviewed at `aaa59e166` by [G](../../data/z132/xreview/REVIEW_EIGHTH_OPUSG.md) `e37b0957f`, [H](../../data/z132/xreview/REVIEW_EIGHTH_OPUSH.md) `8c141ee11` and [I](../../data/z132/xreview/REVIEW_EIGHTH_OPUSI.md) `f13af41b9`), including its unpaid Type II hypothesis and notation:

    x=Gdv=(p+k)/4,   k h=v+dY,   Y=y²,   (v,y)=1,   C=hGd,
    4/p=1/x+1/(pC)+Y/(pGvh).                                        (1)

We take `P<p≤2P` prime, `1≤hv≤Z≤P^.06`, `0<k<p`, `k≡3 mod 4`. A solution retaining `pC` necessarily supplies `R′|C²`, `n=4C−1`, `k′=(p+4R′)/n≡3 mod 4`, `x′=(p+k′)/4=C k′−R′`. Conversely these data give the integral solution with denominators

    x′, pC, p C x′/R′,                                               (2)

by direct subtraction and `R′|C²`. The third denominator is integral since `x′=C k′−R′`.

**Claim.** With at most the order of exceptions in EIGHTH (9), all such solutions are of the following two forms. In each row **still require** the stated divisibility `R′|C²` and integral `R′,k′>0` with `k′≡3 mod 4`.

* Equality: `hk′=v`, `R′=dY/(4h)`.
* Strict: `h=1`, `N=v−k′>0`, `Y=4G N`, `R′=N/4`.

Indeed EIGHTH gives `N=v−hk′≥0` off its exceptions, and the identities imply

    4h R′=d(Y−4hGN)+N.                                               (3)

Both rows give (3), which is equivalent to `n k′=p+4R′`. For `N>0` the vanishing coefficient of d forces `h=1` by `(y,h)=1`. We show all other `N>0` possibilities are sparse.

Fix h,v,N; there are at most `Z^{2+o(1)}` choices altogether. For `y>P^{1/6}`, `dY<hp` gives `O(hP^{5/6})` pairs y,d by summing the inverse squares. Now `dY+N≡4CN mod R′` by (3), so `R′|(dY+N)²` by `R′|C²`, leaving only divisor-many choices for R′. This first count can be sharpened on summing: `∑_{hv≤Z} hv≪Z² log(2Z)` bounds the sum of h over all the triples. These pairs cost `P^{5/6+o(1)} Z²`. For `y≤P^{1/6}`, positivity in (3) gives `G≪Y+1`. For fixed G,y we have `R′|h²G² N²` by substituting `d(Y−4hGN)≡−N mod R′` in `R′|C²`, and then d is fixed by (3) since `Y≠4hGN`. This costs `P^{1/2+o(1)}Z²`. In either case p is recovered from (1). Adding these two errors to EIGHTH (9) does not change its order. In the strict row itself `Y=4G N` forces y even; no oddness of y is required for the next lock. ∎

## 2. A lock with h=1

In (1) suppose h=1, G squarefree, `(G,v)=1`, `v>1`, `p` prime, `y>1` and `G,v,y≤p^.06`. Then for all sufficiently large p, y is the unrestricted minimum at k, uniquely. For the size comparisons below `p^.04>300` suffices.

Here the proposed Type II lift is `F=G,u=dy`, with gcd d and debt y. For any competitor with debt `z≤y`, put `x=F a V`, `a=(u,x/F)`, `u=a z`. As in [ISLAND](ISLAND.md) (1), we require

    k | V+p^δ a z²,      δ=0 (II) or 1 (I),      pY≡−4Gv² mod k.

Here `k≥dY≥p/(4Gv)≥p^.88/4` and `x/k≤Gv`. In I exact equality `YV=4Gv²a z²` is impossible: `v²|V` would give `v|d` and then `v|p` by (1). In I we thus have `V≥k/(2Y)` or `a≥k/(8Gv²y²)`; in II take `V≥k/2` or `a≥k/(2y²)`.

For large V in either case, `F a²≤(2GvY)²≤4p^.48`. Thus in I, `k|1+4F a² z²` is impossible; in II, `k|Y F a² z²−Gv²` forces equality by size, hence `Y|G`, impossible for `y>1` and G squarefree.

For large a, `F V²≤(8G²v³y²)²` would be too crude. Instead use `x/k≤Gv/Y` from `k≥dY`, giving `F V²≤(8G²v³)²≤64p^.60`. Multiply the test by `F V`, using `xY≡−Gv² mod k`:

    I: k | Y² F V²+4G²v⁴ z²,       II: k | Y F V²−Gv² z².

Both dividends are `O(p^.84)` in absolute value. Thus only II and `Y|G z²` are possible. Squarefreeness of G gives `y|z`, proving the lock. At equality the only surviving branch gives `Y F V²=Gv² y²`, so `F=G b²`, `bV=v` by squarefreeness, thus `ab=d`. But `(d,v)=1` by primality and `p=(4Gv−Y)d−v`, forcing `b=1`. ∎

## 3. Equality: both a retained denominator and credit of the old minimum

Take odd squarefree y and an odd prime m with `m>2y`, set `v=(m+y)/4≡3 mod 4` integral, and require

    4p+y=m(16yt−1),       t>0 integral.                              (4)

Then `p=4yt m−v`, `(y,v)=1`. Take `G=y,d=4t,h=1` in (1); `k=v+4t y²`, direct for large parameters as below, `x=4yt v, C=4yt`. The old third denominator `pv/y` is nonintegral when `1<y<p`. At the new direct level `k′=v` use the Type II lift

    x′=yt m,   F=t,   u=y,   gcd=y,    V=m,    R′=t y².

Indeed `m+y=4v`, so the new quotient is 4. Thus **the new credit ty is divisible by y**, and we have the exact payment

    4/p = 1/(yt m) + 1/(4pyt) + 1/(4ptm).                            (5)

This is an equality-row realization of §1, even without discarding the power exceptions. It also makes clear why (4) is substantial: it supplies an elementary ES solution on its own.

**Supply.** For all but `o(P/log P)` primes `P<p≤2P`, `p≡1 mod 4`, we get `≫log P` pairs y,m as above with

    P^.002<y≤P^.004,        P^.03<m≤P^.04.                           (6)

These satisfy §2, `v≤P^.06`, `0<k<p` and `0<k′<p` by the sizes and formulas. They are in the price range of §1. The proof counts primes p; we do not claim a power saving for the exceptional count. Positive density of any fixed reduced subclass inside these primes gives the same almost-all consequence there.

Let `𝒴` denote the odd squarefree y in (6). Count (4) by the simultaneous residue conditions

    p≡1 mod 4,      m≡−4p−y mod 16y,      4p≡−y mod m.                (7)

These are equivalent since `(16y,m)=1`; the first two imply `m+y≡−4 mod 16`. For the expectation calculations let p be a uniform unit on all needed residue rings, subject to `p≡1 mod 4`, using CRT. Equivalently use normalized measure on the units of the common lcm with this condition; only pairs of tests will be evaluated. For a fixed p residue define

    S(p)=∑_{y∈𝒴} ∑_{m≡−4p−y (16y)} 1/(m−1),

where inner sums are over primes in (6). **Condition on p modulo 4 and all y.** The larger primes m are independent of these coordinates. For the same m two distinct y cannot satisfy the last condition of (7), since `|y−y′|<m`. Hence the count of hits has conditional mean S and conditional variance at most S (independent indicators per m).

For every such residue p the class of m is a unit. Brun–Titchmarsh and partial summation give `S(p)≪∑_{y∈𝒴}1/φ(16y)≪log P` (use `∑_{n≤x}1/φ(n)≪log(2x)` by expanding `n/φ(n)`). In fact uniformly

    S(p) = [log(.04/.03)+o(1)] ∑_{y∈𝒴}1/φ(16y) ≍ log P.             (8)

To see this apply Bombieri–Vinogradov (BV) to m for moduli `16y≤16P^.004`, well below the square-root range at `P^.03`, with maximum over reduced classes and endpoints. On each dyadic m-interval of scale U the summed counting error is `≪_A U/(log P)^A` for any fixed A; partial summation and summing dyads cost at most one logarithm after weighting. The main term in (8) comes from integrating `1/((u−1)log u)`; odd squarefrees have positive density by Möbius inversion. For scale, `∑_{y∈𝒴}1/φ(16y)∼(.002/16)log P`: the odd-squarefree weight `1/φ(y)` is the convolution of `1/n` with an absolutely summable sequence of sum `1/2` (Euler factors after removing `1/n`: `1−2^{−1−s}` at 2, `(1+ℓ^{−s}/(ℓ−1))(1−ℓ^{−1−s})` at odd primes; terms beyond the constant have total absolute mass `O(ℓ^−2)` per odd prime at zero). Apply the harmonic sum and dominated convergence at each endpoint, then divide by 8. Thus the mean below is only about `3.6·10^−5 log P`. Thus the model count has first moment `μ=(log(.04/.03))∑_{y∈𝒴}1/φ(16y)` up to `o(1)` and variance `O(log P)` (the absolute error in S is `o(1)`).

Transfer both moments to actual primes p by BV again. Each test with `m+y≡−4 mod 16` is one reduced class modulo `4ym` (invert 4 modulo the odd part y in the middle congruence), and impossible otherwise. Two tests are incompatible or give one reduced class modulo `4 lcm(y,y′) lcm(m,m′)≤4P^.088`. Their normalized prime main terms, dividing by `(Li(2P)−Li(P))/2`, are exactly the model probabilities. Each modulus q arises with multiplicity at most `τ(q)^4` for each moment, since y,y′,m,m′ divide it. For clarity write E(q) for the maximum absolute dyadic prime count error on reduced classes. Then

    ∑ τ(q)^4 E(q) ≤ (∑ E(q))^{1/2} (∑ τ(q)^8 E(q))^{1/2}
                   ≪_A P (log P)^{−A}

in this range: apply BV with a sufficiently high log saving, use `E(q)≪P/φ(q)+1` from trivial counting (indeed `≪P/q` here since `q/φ(q)≪log log P` and the main term includes a log saving) and `∑_{q≤P} τ(q)^8/q≪(log P)^256` by the Euler product (`τ(r)^8=256` at primes r). Normalizing by the actual number of primes in the class rather than the Li main term changes the moments by `o(1)` by PNT in the fixed class with log savings. Chebyshev now gives the assertion (in fact `O(P/(log P)²)` exceptional primes). ∎

## 4. The strict row is not empty

Fix `N₀` a multiple of 840, a prime `G>5` not dividing `N₀`, and a prime `k′>4G` congruent to 3 mod 4 not dividing `G N₀`. Put `v=k′+4G`, `y=4G`, `h=1`, and let

    p=4G k′ d−v ≡1 mod N₀

run over primes with positive integer d. There are infinitely many, indeed a positive lower relative density: `(v,4Gk′)=1`, `−v≡1 mod 4` and `(N₀,4Gk′)=4`. Then `k=v+d y²<p` eventually by `k′>4G`; `(v,y)=1`. The old triple is unpaid (its third denominator `pv/(16G)` is nonintegral since v is odd); y is its unrestricted minimum by §2 once p is large enough in terms of G and k′. Here `N=v−k′=4G`, `Y=4G N`, `R′=G|C²` and the new lift at `x′=G(d k′−1)` has `F=G,u=1`, credit G and uses the same `pC=pGd` (quotient d). In contrast to §3 this lift does not credit y. These inputs already have the displayed elementary payment. ∎

## 5. Two power drops to one with no credit released

**Theorem.** For almost all primes `p≡1 mod 4` there is a chain of three Type II lifts attaining unrestricted minima, of the form

    (credit, minimum debt)     (1, 2rc) → (rt, 2r) → (rt, 1),     2c|t.      (9)

Both ratios c and 2r exceed `p^.002` for large p. The first two minimizing lifts are unique; the last is a specified payment, not a claim about all minimizers there. Not only does each credit contain the previous debt, but `1|rt|rt`, and the last denominator triple retains the middle triple's second denominator `prt`. There is no claim of retaining a denominator on the first arrow, or of paying the whole middle **price** `2r²t`. The factors in (9) are supplied jointly using the elementary ★ solution itself. This is not a proof for an arbitrary starting prime.

**Arithmetic.** In `P<p≤2P` take odd squarefree `r≡1 mod 4` in the y-range of (6), q prime in the m-range of (6), and a prime `P^.006<c≤P^.008`. Require

    v=r+2q,        p=8rtq−v,        2c|t.                               (10)

The middle lift in (1) uses `G=r,d=t,y=2r,h=1`, `k=v+4r²t`, `x=rtv`; `(2r,v)=1`. Thus the third denominator `pv/(4r)` is nonintegral. The lock of §2 applies, since `q≫r`, `k<p`, and all three parameters there are below `p^.06`.

At `k′=v` take `x′=2rtq, F=t,u=r`, gcd r, quotient one, credit rt. This is §1 equality with `R′=tr²`. The payment is exactly

    4/p = 1/(2rtq) + 1/(prt) + 1/(2pqt).

Finally take a **fixed** prime `λ≡3 mod 8` and suppose

    W=2rc,    λ|p+4W²,    (W,(λ+1)/4)=1.                              (11)

At `k₀=(p+4W²)/λ`, a direct level, `x₀=(p+k₀)/4` is coprime to W since `λ x₀=p(λ+1)/4+W²` and `(W,p(λ+1)/4)=1`. By CHARGE §3 (2) with `g=1,U=W,D=1`, `F=1,u=W` uniquely attains the unrestricted minimum W: `x₀/k₀=O_λ(1)` and `W≪P^.012` leave both inequalities strict. This proves (9) given the parameters. The auxiliary c can be chosen from the qualifying factors of t without changing either of the last two levels: no shared denominator is required for the first move.

**Supply for fixed λ.** Fix a reduced class of p modulo `16λ` with `p≡1 mod 4`, `(−p/λ)=1`. In the preceding ranges take r coprime to `λ(λ+1)/4` (which is odd), and for each r take c in **one** reduced class modulo λ satisfying (11). The target on q is exactly

    q≡−(p+r)/2 mod 8rc,      2q | p+r.                                (12)

In fact `p+r+2q=8rtq` must be a multiple of `16rcq` when `2c|t`. Thus the modulus on q is **8rc**: the conjunction with `q|p+r` suffices since `q∤16rc`. This uses the fixed 2-adic digit modulo 16. Since `p+r≡2 mod 4`, the class of q is odd and prime to r. It is a unit unless `c|p+r`, in which case there is no hit. For a fixed r,c,q the test on p is

    p≡−r−2q mod 16rc,       p≡−r mod q,                               (13)

compatible with our fixed class or not, and reduced (r,c,q pairwise coprime and `c∤r+2q` required; discard tests with `c|r+2q` since p is a unit). The last discard is automatic in the unit model.

Use the §3 unit model conditional on the fixed class modulo `16λ` and reveal p modulo all r,c. For each q at most one r satisfies the second test, but several c can be counted. Write B for the count of triples `(r,c,q)`. Its conditional expectation is

    S=∑_{r,c} ∑_{q≡−(p+r)/2 (8rc)} 1/(q−1)
     = log(.04/.03) ∑_{r,c: c∤p+r} 1/φ(8rc) + o(1).                   (14)

Indeed p modulo q is independent of the revealed digits; this uses BV exactly as in §3, uniformly since `8rc≪P^.012` at `q>P^.03`. Each modulus 8rc occurs once because c is the largest prime factor of rc. The unrestricted main term (without `c∤p+r`) is a constant `μ_λ(P)≍_λ log P`, by Mertens for c in the prescribed fixed prime classes and positive density of the allowed r by squarefree counting. The expected omitted mass is `O_λ(P^−.006 log P)` since p modulo c is uniform on the units and independent of p modulo r. Thus `E(S−μ_λ(P))²=o(1)` as even the maximal omission is `O_λ(log P)`.

For clarity, `E(B−μ_λ(P))²=E Var(B|revealed digits)+E(S−μ_λ(P))²`. The conditional variance is bounded by the sum of conditional second moments of the individual q-contributions (conditional independence). The diagonal terms average to `E S`; the distinct-c terms use a **common** r. For each fixed r,q the probability of compatible tests at c and c′ is at most

    1 / [φ(r)(q−1)(c−1)(c′−1)]

by CRT, uniformly in the fixed class (the 2-adic factor is 0 or 1). Summing this bound costs `O((log P)·1·1²)` by the same reciprocal sums. Hence the model variance is `O_λ(log P)`. As in §3 BV transfers both moments to actual primes, now with pair moduli at most `16λ P^.104` and multiplicities at most `τ(modulus)^6`; use the identical weighted error proof with a larger fixed log power. This proves supply outside a relative `o_λ(1)` in each fixed split class.

Apply this last result to any finite list of distinct λ, covering all but a proportion `2^{−#list}` of the primes `1 mod 4` up to `o(1)` by CRT and the fixed-AP PNT. Take the limsup before enlarging the list. This proves the theorem without any uniformity in λ. ∎

**One small instance (EVIDENCE, not in the asymptotic ranges).** Take `p=1645561≡1 mod 840`, `(r,c,q,t,λ)=(5,11,17,2420,67)`. The three levels k and their displayed (credit, debt) are

    25283    (1,110)       242039    (12100,10)       39    (12100,1).

The integral payment denominators are `411400, 19911288100, 135396759080`; the middle triple already has `19911288100`. Replay in integer arithmetic: check primality by trial division through `⌊√p⌋`. For each of the first two levels put `x=(p+k)/4`. Loop over `F|x, a|x/F, 1≤z≤110` (respectively `≤10`), keeping `(z,x/(Fa))=1`. For both `T=1,p` test `k|T+4F a² z²`, credit `Fa`, debt z. Counting both types, out of 5052 and 23004 tests respectively the only hits `(T,F,a,z)` are `(p,1,1,110)` and `(p,5,2420,10)`. This checks the minima **only at these levels**. The first arrow changes all denominators.

## 6. A pointwise converse when no credit is released

This last result is independent of every prime-distribution and exceptional-set argument above. Write ★ as in FRONTIER §2.1, with variables A,B,t. Take any sufficiently large prime `p≡1 mod 4`.

**Equivalence.** The following are equivalent:

1. An unpaid lift (1) with `hv,y≤p^.06` attains the unrestricted minimum at its direct level. At a direct level there is a paid Type II lift (debt one) with the **same second slot** `pC`, whose credit is divisible both by the old credit Gd and by the old debt y.
2. There is a solution

       p=4ABt−A−B,       A<B,      A+B≤p^.06,
       A=g b²,      g squarefree,      bt even.                       (15)

The squarefree decomposition in (15) is just notation: the parity condition is **t even or 4 dividing the smaller variable A**. Section 5 uses `b=1`, `A=r`, `B=2q`; §3 does not retain the old credit. The pointwise threshold is effective but not computed. The orientation in 1 matters: we evaluate credit with `pC` as the **second** denominator in (1). The two p-slots of a debt-one Type II lift may always be swapped (swap its gcd and complementary factor at debt one), but this can change the credit. The debt and credit divisibilities are separate, not product divisibility.

**Rigidity.** In fact suppose only that `hv,y≤Z=p^.16` (or `p^{1/6−ε}` for any fixed `0<ε<1/6`), the old triple is unpaid, and an integral solution keeps `pC` with a direct denominator `x′` divisible by Gd. We do not assume minimality for this part. Put `x′=Gd w`, `j=v−w`. From (1), `n=4C−1`, `k′=4x′−p` and the integral last denominator we have

    R′=C k′−x′>0,     R′|C x′,      R′|C².

Indeed the remaining unit fraction is `R′/(pCx′)`; `p∤R′` since `4R′=n k′−p`, `nv=hp+dY` and `p∤k′dY`. The last divisibility follows from `R′|Cx′` and `(k′,x′)=1` by `C² k′=C x′+C R′` (a prime dividing both R′ and k′ would divide x′). Thus

    a=R′/(Gd)=h k′−w | h²Gd,     a=dY−(4C−1)j=d(Y−4hGj)+j.            (16)

If `j=0`, then `Y|h²G` would pay the old triple since `(h,y)=1`, impossible. Moreover

    a | h²G j,          a | h(dY+j),                                (17)

by (16) and `a|hC`.

If `j<0`, then `a≥(4C−1)|j|`, so `|j|≤h` and the first part of (17) gives `d≤h²`. But `a≫p/Z` since `C=hx/v`, whereas `h|dY+j|≪Z⁵=o(p/Z)`. Thus `dY=−j`, whence `a=4C dY|hC`, impossible since `(h,y)=1` and `y>1`.

If `j>0`, then `j<v` and positivity gives `4hGj<Y+j/d≤2Z²`, so `a≤h²G j≪Z³` by (17) and `hj<hv≤Z`. Now `d=x/(Gv)≫p/Z³` and `Z⁶=o(p)`; hence (16) forces `a=j` and `Y=4hG j`. Again `(h,y)=1` gives `h=1`. This is precisely the equality row, now with no exceptional primes.

**From 1 to 2.** A Type II lift of debt one has credit dividing its direct denominator and also the second denominator divided by p. Thus 1 gives the hypotheses of rigidity. Its new credit must equal `C=Gd`. With `A=j`, `B=w`, we have `k′=v=A+B`, `R′=CA|C²`, so `A|C`, say `C=At`. Now `x′=CB`, `p=4CB−v`, `k=v+4CA<p`, so `A<B`. If a prime ℓ has `ℓ²|G`, then `Y=4GA` implies `ℓ|y`, and replacing `(G,d,y)` by `(G/ℓ²,dℓ²,y/ℓ)` in (1) gives a lower debt at the same direct level, contradicting minimality. Thus `G=g` is squarefree; hence `A=g b²` and `y=2gb`. The remaining condition `y|C` says exactly `2|bt`.

**From 2 to 1.** Put `v=A+B`, `C=At`, `G=g`, `d=b² t`, `y=2gb`, `h=1`. We have `(A,B)=1` by primality and size; v is odd, so `(y,v)=1` and `v≡3 mod 4`. The bound `y≤2A<v` holds. Then `x=Cv`, `k=4x−p=v+4CA<p` since `B>A` and `C≫p^.94`. We get the unpaid lift (1) (its third denominator is `pv/(4A)`), uniquely minimizing by §2. At `k′=v` take `x′=ABt`, coefficient t and root A. This is a paid Type II lift with gcd A and quotient one, second slot `pAt`, credit C, and `y|C`. This proves the equivalence. ∎

**Corollary.** For fixed terminal payment with specified direct denominator `x′` and specified `pC`, there is at most one old direct level satisfying rigidity: `h=1`, `v=k′=4x′−p` force `x=Ck′`, and hence the whole old triple. So two distinct unpaid Type II triples (not merely distinct lifts) with `hv,y≤p^.16` cannot both keep this same second slot through to that payment while nesting credits: their credits would each divide the terminal credit, hence x′. This does not apply to the first move in §5.

**Interpretation.** Even before invoking any population bound, this kind of transfer at small height imposes a tied divisor condition, rather than providing a way around it. For instance (15) forces a prime nonresidue **below** `p^.06`: indeed `(AB/p)=−1` (FRONTIER §2.1, genus sign). Directly, for `v=A+B≡3 mod 4` and each odd prime ℓ dividing AB, `(ℓ/p)=(−v/ℓ)=(ℓ/v)` by reciprocity, also true at 2 by `p≡−v mod 8`. Thus `(AB/p)=(−A²/v)=−1`, and every prime dividing AB is smaller than v. A uniform theorem here without GRH would in particular go beyond the classical Burgess exponent `1/(4√e)` in this class. The price and debt limits concern the **old** lift. Neither (15) at every large p nor a pointwise extension of (9) is claimed.
