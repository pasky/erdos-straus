# TOLL — a moving floor, including all the primes at the forced shifts

## §0

Result: Relative to Dirichlet GRH (Lean verification reported, unrefereed), at constructed soluble primes, at **every** forced label through a cutoff `T≥(log p)^(1−ε)` (`∼f^δ/4` labels, `0<δ<ε/10⁴`), both the X and Y shifts of [VEER](../z134/VEER.md) give paths through `2^n=p^{o(1)}` **unrestricted level minima**, `n≥(log p)^(1−ε)`, with two more whole moves to J (even J=2). Yet through T every drop below J requires two fresh negative prime factors on a shift **not** touched by the unique small nonresidue prime. This includes other choices of labels, coefficients and credits in the specified search.

Label: PROVED rel. [LOW](../z134/LOW.md) §§1,3–6 (in particular the pin rigidity and uniform residual-period moment), [CHARGE](../z129/CHARGE.md) §3, [FORCE](../z132/FORCE.md) §1 sign lemma, Linnik, CRT, quadratic reciprocity, the ordinary divisor bound, Mertens, Brun–Titchmarsh, Bertrand, Dirichlet and the classical prime-in-progression estimate under Dirichlet GRH (external Lean verification reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed; transfer not formalized). The §5 sieve argument is a **careful sketch** adapting [REMDESC](../z116/REMDESC.md) §22, with two different roughness thresholds. The growing-J clause uses LOW §5.1 (6) with constants uniform in J as specified in §3 below. No Dickson input. No effectivity or priority claim.

Scope: A method obstruction on **constructed** primes. H is the true global minimum of [LEASTDEBT](../z133/LEASTDEBT.md) §1; **H=1** on these examples, not J. In particular we do **not** realize all the unrestricted small-B separators of LOW §1. We do realize the full tests on touched shifts, not just tests using a bounded alphabet of their actual prime factors. The large primes on untouched shifts remain free. Not a proof or disproof of ES.

Review: Internal hostile cross-lab [Opus](../../data/z135/xreview/REVIEW_TOLL_OPUS.md) `bd0976084` on `4ac9d3186`, **ACCEPT-WITH-FIXES**. Hand checks of §1 exits and examples, §2 sizes and labels, §3 touched count and profile at exponent level, §4 planting, joint lock and receivers, §5 Bonferroni and GRH counts at careful-sketch level and tail/switch exponents, §6 signs and separators. Independently reproduced both §4 examples, enumerating all four minima. No reproof of LOW (including growing-J uniformity), CHARGE or FORCE beyond interfaces, review of the VEER context or REMDESC comparison, GRH transfer or Linnik exponent audit, numerical test of §§3,5 or priority check. These fixes not separately reviewed.

Triage: METHOD-CX (merge with LOW in FRONTIER §6).

STATUS delta: none.

|Screen|Check|
|---|---|
|F1 odd squares|The sole negative prime f through the cutoff and the forced shifts are impossible at coprime squares. No assertion about scaled solutions.|
|F2 numerator eight|The shifts, the static split and the rising levels use division by four; neither the pins nor the separate payment require the additional dyadic digit. No inference for 8/131 or 8/241.|
|F3 composites|Prime p in the sign laws, the coprimalities and the locks. No claim for 4545.|
|F4 restricted|The separate ★ is planted outside the search, not inferred at a prescribed prime. No assertion on ★, López or II₁ at 409,2521,3361.|

## 1. Exit and missing step at a prescribed p

Fix a prime `p≡1 (8)`. At a positive `q≡3 (4)`, write `X=(p+q)/4`, `Y=(pq+1)/4`. Use positive integers throughout. The tests for debt h are

    X: X=Gab,       q | b+α a h²,     α=1,p,   p∤q;
    Y: Y=Gab,       q | b+a h²;
    S: (q+1)/4=Gab, q | p b+a h².

H minimizes h over the X,Y rows with no upper bound on q. Include S at `q<p, h<p` and also the [LOW §1](../z134/LOW.md) pair test

    F=cp+b,   B=bc,    (b,c)=1,   p∤B,
    m|F,      m≡−α h² mod 4B,     α=1,p,    h<√p.                 (1)

These extra tests imply `H≤h`. At a direct `k≡3 (4)`, `0<k<p`, `x=(p+k)/4`, an unrestricted level minimum is the minimum over both X types, all factorizations and all lifts at k. In the lift notation `x=Gdv`, `k|p/α+4Gu²`, `d=(u,x/G)` the credit is `Gd` and debt `u/d`: multiply by v to get the X row with `a=d,b=v`. A whole move here goes to a strictly lower level minimum at a different level, by an exhibited minimizer whose credit contains the old debt, with no guard on competing minimizers.

If `2≤J≤min(H,√p)`, a single hit with `h<J` in any test contradicts this, **without** needing any link. This includes every failure of either odd-character separator at `B≤J` in LOW §1. For context, at arbitrary `q<p` the test of [VEER §6](../z134/VEER.md) (not reproved here) even with incoming credit request one gives such a contradiction by paying at h=1: on X,Y,S a funded dependence gives an opposite ratio in the respective budgets `pX,Y,p(q+1)/4`. On X invert to place the p-letter on the a side when used, and on S the p-letter is compulsory since the terms otherwise sum to at most `(q+1)/4+1<q`.

For instance, on the very last step `H>1`, every odd prime of `p+1` must be 1 modulo four, and every prime of `p+2` and `2p+1` must be 1 or 3 modulo eight. These are (1) at `B=1,2`: both odd shifts in the second test are 3 modulo eight, so a factor 7 or the complement of a factor 5 pays. Every prime of `(p+3)/4` and `(3p+1)/4` must be 1 modulo three by X,Y at 3. These restrictions are on **all** the primes, not just those detected through a cutoff.

The issue is to obtain a contradiction **somewhere**. We can arrange many individually funded roots on the sign-forced shifts, but place the whole displayed list behind one shared factor per shift. The following test of this route compares against all the short roots, not just unit debt or the particular root list. It uses no estimate averaged over p to infer an exit at a given p, and no lower bound on distance to a square.

## 2. Statement

Relative to the §0 inputs including **Dirichlet GRH**, for each fixed `0<ε<1/2` and fixed integer `J≥2`, there are arbitrarily large primes `p≡1 (840)` with the following simultaneous properties. Alternatively J may grow along a constructed sequence with `log J ≍ √log log p`. There are `T,n ≥ (log p)^(1−ε)` with `T,n<log p`, a constant `η=η(ε)>0` and a prime `f≡3 (4)` such that `f≤T<f²`, `T/f` grows at least as a positive power of `log p`, and f is the **only** negative prime through T, where negative means `χ(l)=(l/p)=−1`.

Take all X,Y,S labels `q≤T` as above and all pairs `B≤T` in (1). Call a pair touched if `f | B F`; call an X or Y shift touched by the same rule with `(b,c)=(q,1)` or `(1,q)` respectively. Thus every **forced** label, meaning `(p/q)=−1` (Jacobi), has both shifts touched: such labels are exactly `q=f s` with `1≤s≤T/f, s≡1 (4)`. Their count is `∼f^δ/4`, `0<δ<ε/10⁴`, by the choice of T in §3. Also `n=o(log p)`, so the path length `2^n` below is `p^{o(1)}`.

1. No test with `h<J` succeeds on S or on **any touched shift or pair**, with no support restriction. Nor does any atom of LOW §3 of period `≤T` hold at `h<J`. On every untouched X,Y or pair, any such hit needs at least **two distinct negative prime factors** of the corresponding F exceeding `exp((log p)^η)`. In (1) at least one must occur on each side of `m·(F/m)`.
2. At `q=f` the S minimum is exactly J. The corresponding X level `k=(p+4gJ²)/f` has unrestricted minimum J and an exhibited minimizer with credit g divisible by `J+1`. There is another unrestricted level minimum `J+1` with a whole move to this one.
3. For **each** forced q, separately for `N=X` and `N=Y`, one can take a prime `M|N` and `2^n` distinct positive roots y of `−M mod 4q`, each `y|N/M` with `y²<M`. Even one prime of `N/M` generates −1 modulo q. The roots in decreasing order give a path of `2^n` whole-linked **unrestricted direct minima**, each exceeding `J+1`, each exhibited credit divisible by **all** the roots on that path. The same minimum `J+1` in part 2 receives all paths, so the two further moves to J work on every path. There is no claim of no shortcuts. Each list even contains a nested subpath of length `n+1` satisfying VEER §§2,4's running budget (3). But each list uses a common prime once in every root, with just one occurrence available. No cut on that nested subpath is funded in the sense of VEER (4); no other dependence **giving payment on those shifts** works either by part 1.
4. A separate ★ gives `H=1`.

Thus J really is the floor on adjoining all the tests in part 1 except for untouched shifts using the indicated fresh factors. The long paths are at large direct levels, not the small q of the receiving tests. Compared to LOW the cutoffs now grow with `log p`, and all `∼f^δ/4` forced labels and **all** other touched pairs have unrestricted factor tests without a prime-tuples hypothesis, **relative to Dirichlet GRH**. Compared to REMDESC §22 we test short debts, attach actual whole paths and include contamination of other shifts by the planted negative prime, not the enlarged cap alphabet there.

## 3. The pin and a controlled small part

Use the single pin of LOW §4 with `L=J+1`, `g=(J+1)z` for a large prime z satisfying `2g≡1` at odd primes dividing J. For fixed J use Dirichlet. In the growing option take z first and a power of two J with `log J ∼ .0005 √log z`; there is no odd condition. In either case `g>J^100`. As there, choose a prime

    f ≡ 4g(1+J g^30)−1 mod 4J g^32,    g^30<f≤g^A,
    R=4gJ²,         p≡−R mod f.                                      (2)

Here A is an absolute constant by Linnik, taken larger than 100. In the growing option z is chosen along a sequence tending to infinity. In particular `E=(f+1)/(4g)` is prime to J, and `p` has negative sign at f by reciprocity. Fix

    0<δ<min(ε/10000,1/(10000 A)),    T=⌊f^(1+δ)⌋,
    U=⌈10 T log(2T)⌉,                n=⌊f^(1−3δ)⌋.

There are at most `T(1+log T)` pairs `bc≤T` and at most `f^(2δ)` touched pairs for large f. Indeed `f|bc` costs `O((T/f) log(2T))`. In a dyad `b∼B₁,c∼C₁` with `b≡R c mod f`, distinct reduced fractions `b/c` are separated by at least `f/(4C₁²)` since the cross determinant is a nonzero multiple of f. Their range has length `O(B₁/C₁)`, giving `O(1+T/f)` choices. Importantly, **every touched B is at least g**. If `f|F`, either `b=R c` or `(1+R)bc≥f`, and `R≥g, f/(1+R)>g`. This also applies to touched X,Y moduli q.

We need a unit profile through U, square away from f, with (2) and `1 mod 840`, avoiding every LOW §3 atom at `h<J` supported there, and such that simultaneously

    D=D_{b,c}=∏_{l≤U} l^{ord_l(cp+b)},        τ(D)≤f^δ,               (3)

with each local power `≤U^6` (products over primes). These are conditions on profinite p for now. We detail the uniformity of the choice; just taking the fixed-J conclusion of LOW would not give the needed size control.

Use LOW §§4–5 with a single pin. For each compatible atom of period m let `d=m/(m,f)`; write `N_d` for the multiplicities. An atom with the pin costs `d>g^.1` by LOW (4), and at higher powers of f the remaining coordinate is Haar on the lifts. Pin-free atoms cannot hold on square units. For the start take `B₀=⌈exp(.01 √log g)⌉`, so `B₀≥J²` eventually.

**Uniformity for growing J.** We use [LOW §5.1](../z134/LOW.md#51-moment-with-residual-harmonic-weight) lines 151–155 at `f5a0ead89`: for fixed r and `ξ>0`, `V≥B₀/2≥J`, the sum of `(N_d τ(d))^r/d` over `P⁺(d)≤2V` is `≪_{r,ξ} J^r V^ξ`. The choices `h<J` cost `J^r` by the power-mean step at line 155. In lines 163–177 the uniform estimates use `h≤V`, `h<f` and the absolute power bound on m in terms of d; lines 179–184 take the smooth tail at twice the moment, then a square root, preserving `J^r`. We do not use the fixed-J limit on LOW line 204 for the pin tail.

In the distortion proof of LOW §5.2 use eight copies: by (6) and the lcm estimate there (lines 192–196, absorbing log powers by taking ξ small), the dyadic potential above `B₀` is `≪J^8 V^(−7+1/4)` at `V<q≤2V`. This is summably `o(1)` since `J^8≤B₀^4`; the larger copy count in LOW for a shorter initial block is not needed. For pin atoms smooth in d through `B₀`, the initial expected number is

    ≤ ∑_{P⁺(d)≤B₀, d>g^.1} N_d 8^ω(d)/φ(d)
      ≪ J B₀^.1 (log B₀)^C exp(−log g/(20 log B₀)) = o(1).

Indeed use Cauchy with LOW (6) at power two and exponent .2 and the harmonic smooth tail with `θ=1/log B₀` on the second factor; fixed divisor weights there cost only log powers by the Euler product. The initial units through `B₀` are independent Haar squares conditioned on `1 mod 840`, as in LOW. Thus conditioning on no initial hit and potential at most one costs at most a factor two. Continue as in LOW §5.2: at each subsequent coordinate at least `3/4` of Haar measure avoids the ending tests and does not increase the potential, so for unpinned coordinates at least `1/4` remains even imposing a square. At f use the lift coordinate. Draw uniformly on these sets through U. This yields the asserted avoidance and gives every prescribed cylinder of modulus m supported through U probability at most

    2·8^ω(m) / φ(m/(m,f)).                                           (4)

This follows by successive conditioning; the bound on the initial block uses the joint law just given. The moment input from LOW is for bounded powers, independent of the growing J after the displayed `J^r` loss there.

For fixed b,c, divisibility by any prime power in (3) prescribes at most one unit class since `(b,c)=1`. By (4), uniformly `𝔼 τ(D)^a ≪_a (log U)^{O_a(1)}` for each fixed positive integer a: expand `(e+1)^a` by nonnegative differences, giving a local factor `1+O_a(1/l)` except `O_a(1)` at f. Take `a>4/δ` and use Markov and the pair count. The probability of any local power exceeding `U^6` is `O(U² f/U^6)` by the first exceeding power and (4). This proves (3). Fix the profile modulo the least powers of each prime through U reaching `U^16`; these suffice for all valuations and for all moduli `4BD` (and the short periods). The log modulus is `O(U log U)`.

For future integer p matching these digits we therefore have the following **common-tail exclusions**:

* On X,Y no hit with `h<J` assigns every prime occurrence above U to a single one of `G,a,b`. The elimination row on the other two factors in LOW §3 has period dividing `4qD`.
* In (1) no hit with `h<J` has either m or `a=F/m` supported through U. In the former case the period divides `4BD`. In the latter, as in LOW §6, II gives `k c=b+a h²` at `k=4Gab−p` and X row 0 of period `4ab`; I gives `q′ b=c+a h²`, `p q′=4Gac−1` and Y row 0 of period `4ac`, where `G=(m+αh²)/(4B)`. These periods divide `4BD`; the unit conditions follow from primality and `p∤abc`, `(h,B)=1`.

These exclusions concern the indicated pairs `B≤T` and labels `q≤T`, and include the possibility of no tail. In the following construction we will even be able to let several planted primes above U change roles independently.

## 4. A single spent prime beneath many funded roots

At each forced `q=f s` take the two distinct pairs `(b,c)=(q,1),(1,q)`. In each such F plant distinct primes

    r, t₁,…,t_n, M,     t_j≡1 mod 4q,     M≡−r² mod 4q,
    r primitive mod f,   r≡−1 mod s,     M>(r∏t_j)².                 (5)

Use primes larger than `3T²` and force valuation exactly one in F by a digit of p modulo the square of each. They cannot divide any other F, since the nonzero cross determinants have absolute value at most `T²`. Each `r,t_j` can have log size `O(log f)`: use CRT and Linnik with distinct extra residues exceeding `3T²` at a common auxiliary prime of size `≍T³` (there are `O(f^δ n)` requests). Choose distinct larger M's in the same way, using a common auxiliary prime exceeding twice the largest required lower bound and of log size `O(n log f)` by Bertrand. By design `r^((f−1)/2)≡−1 mod q`.

**Choice of r.** We choose its primitive digit to exclude all `h<J` tests at this F in which the **remaining** tail after (5) has a common digit, even though the planted primes need not have that digit. For X,Y the test is

    α h² a′/b′ ≡ −1 mod q,     a′ b′ | F/4,

with `α=1,p` on X and 1 on Y. Thus each prime occurrence contributes a digit in `−1,0,1` to `a′/b′`. For (1) the digit for m is in `0,1`. For either test take a common digit e on the remaining tail. Its full product is `(F/D)/(r M ∏t_j)`, with `F/D mod 4q` fixed. After substitution the exponent of r modulo f is

    i=(e_r−e)+2(e_M−e).                                              (6)

Here `e_r,e_M` are the chosen digits on r and M. If `i=0`, necessarily `e_r=e_M=e`: at `e=0` the first digit has absolute value at most one, and at either endpoint the differences have the same weak sign. Changing all `t_j` to digit e does not change the test even modulo `4q`, and gives a common tail as excluded in §3. If `i≠0`, the equation at f prescribes at most `|i|≤6` unit classes for r; h is a unit at f. For instance `α=1, b′=M, a′=1` has `i=−2`: the otherwise available `h≡±r mod q` is excluded at small h already modulo f. Altogether at most `O(J τ(D)²)` classes are forbidden, since the neutral primes have no effect and the signed small part has at most `τ(D²)≤τ(D)²` ratios. This leaves primitive classes by (3) and `φ(f−1)=f^{1−o(1)}`. All other touched F have no planting (5) and keep the original common-tail exclusion.

**The paths and a common receiver.** In each (5) take all `y=r∏_{j∈I} t_j` for subsets I, ordered by strictly decreasing value. For `I={1,…,j}` in decreasing j the list is nested, so VEER (3) with e=1 costs just `r∏t_j | N/M`, `N=F/4`. But every cut (4) there would spend r twice. Even on the entire list the individual roots are funded and each squared root is too expensive in that one coordinate.

For clarity, these are genuine direct minima, not just paths of residues. Write

    (h₀,v)=(1,q) or (q,1),     F=h₀ p+v=M d,
    G=(M+y²)/(4q),   x=Gdv,   k=4x−p=(v+d y²)/h₀.                    (7)

For the primes in §5 all programmed numbers `q,G,M,y` are `p^o(1)`, and `k≥p^{1−o(1)}`. Also `0<k<p` since `d(M−y²)>2v`. The Type II lift with `u=d y` works by `k|v+d y²` and has credit Gd and debt y. Each credit contains all the y's in that list. We have `(y,Gv)=1` by (5), `y` odd squarefree and `ord_l(d)=1` for `l|y`.

Here is the joint lock, adapting [HINGE §2](../z132/HINGE.md) and [PUSH §1](../z132/PUSH.md); we do **not** need G squarefree. Put `Y₀=y²`; then `xY₀≡−Gv² mod k`. A competitor `x=A a B`, debt `j<y`, needs

    II: k|B+a j²,                I: k|Y₀ B−4Gv² a j².

Equality to zero in I gives `d Y₀=4v A a² j²`. For `v=q` this contradicts `(q,d y)=1`. For `v=1`, at every `l|y` the left side has valuation three while `Aa|x` has valuation at most one, so `l|j`, impossible for all l. Otherwise `max(a,B)≥p^{1−o(1)}`. For large B, `A a²=p^o(1)`; the original lift congruence in I `k|1+4A a² j²` is impossible, and II gives `k|Y₀ A a² j²−Gv²`, forcing `y²|Gv²`, impossible. For large a, `A B²=p^o(1)`; multiply the displayed tests by `A B Y₀`. In I this gives `k|Y₀² A B²+4G²v⁴ j²`, impossible. In II it forces `Y₀ A B²=Gv² j²` and thus `y|j`. This proves the claimed unrestricted minima. Distinct y in one list give distinct levels by (7).

**Small illustration of the path only (EVIDENCE).** Take `q=11, r=13, t₁=89, M=1338751`. For the X role use `p=30910545004081`, `d=23089092`; separately for Y use `p=43854008336041`, `d=360331452`. In both cases `(p/q)=−1`. The two levels k in (7) for `y=1157,13`, respectively, are `30908189916719,3902056559` on X and `43850667080759,5536001399` on Y. Their minima are those y's. Replay by trial division for the primes and, for each level, by looping over `a|x`, `B|x/a`, `1≤j<y`, `α=1,p`: no `B+α a j²` is divisible by k. This is not a test of the simultaneous selection or of the asymptotic bounds.

Let `g₊` be the product of **all** the primes r and `t_j` in (5) across both shifts at all forced q. Choose a new prime `f₊=4g₊E₊−1` with `(E₊,J+1)=1`, larger than every prime so far and `10T·4g₊(J+1)²`. This costs log size `O(f^δ n log f)`: at each odd prime of `J+1` choose a unit digit for `E₊` avoiding `4g₊E₊=1`, at 2 take it odd, then force the lower bound with an auxiliary prime and use Linnik. Put `p≡−4g₊(J+1)² mod f₊`; no F vanishes there by size. At this pin and (2) write `(g′,f′,j)=(g₊,f₊,J+1)` or `(g,f,J)`. Then

    k′=(p+4g′ j²)/f′,    x′=(p+k′)/4=g′ V,   f′ V=p(f′+1)/(4g′)+j².

Thus `G=g′,u=j` give debt j and credit g′, since `(j,V)=1`. To check the unrestricted minimum write `g′=g₀ a²` with `g₀` squarefree and use CHARGE §3 with `U′=a j`, `D′=(U′,x′/g₀)=a` by `(g′,j)=1`. Its inequalities (2) hold since `x′/k′,g′,j=p^o(1)`, `k′≥p^{1−o(1)}`. The two levels are distinct by their different minima. The S lift at f has `G=g,a=1,b=E`, debt J by (2), and §3 rules out lower debt. This proves the links. In particular only the **last** of the two receiving pins has complementary label within the cutoff.

Finally choose a prime `l>3T²+T` of log size `O(log f)` with `l≡−1 mod 4u`, `u=2T`, avoiding all primes already used. For instance take it above all the polynomial-size root primes and below the M's by Linnik with one more large auxiliary modulus; the M's exceed every fixed power of T. Install `p≡−u mod l`. No F vanishes, and `p=4u C B−u−B` with `C=(l+1)/(4u)`, `B=(p+u)/l` gives ★. All the prescriptions form a single reduced progression `p≡a₀ mod W` with

    log W ≪ U log U + f^δ n log f ≤ f^(1+2δ)                          (8)

for large f. The precision at the small primes in §3 and the exact valuations in (5) are part of W.

## 5. Two sieve thresholds and a uniform last-factor switch

Choose `X₀=exp L`, `L=f^(1+ε/2)` and take primes `X₀<p≤2X₀` in the progression. The changes from REMDESC §22 are that W and both dimensions now grow **with** the interval, and we must protect the exceptional large-factor calculation even after sieving *all* pairs to a lower threshold. Put

    Z₀=exp(f^(100δ)),       Z=X₀^(1/f^(20δ)),       Y*=X₀^(2/f^(8δ)).

Thus `U<Z₀<Z<Y*`. At primes `t∤W` with `U<t≤Z₀` exclude divisibility of **any** F; at `Z₀<t≤Z` exclude just the touched F. Let `ρ(t)` count the distinct forbidden unit classes, not the forms (collisions are allowed). Then `ρ(t)+1<t/2` for `t>U`, since `U≥5·#pairs` by §3. The two dimensions are at most `d₀=f^(1+2δ)`, `d₁=f^(2δ)` respectively. Set

    V=∏_{U<t≤Z, t∤W} (1−ρ(t)/(t−1)),         N₀=X₀ V/(φ(W)L).

Mertens and (8) give `log(X₀/N₀)≤f^(1+3δ)` eventually. We will use the following bounds:

* At least `N₀/2` primes meet the sieve.
* For any one F, `u≤X₀^(1−1/f^(8δ))`, `(u,W)=1`, all prime factors of u above Z, there are `≪ f^(20δ) N₀/u` such primes with `u|F`. This also holds for `u=t²` at any one prime `t>Z₀`, prime to W, in the same size range.

**Proof (careful sketch of the growing-dimension sieve).** We use elementary Bonferroni inequalities with the truncation order depending on each dimension, not a fixed-dimension fundamental lemma. In each tier split the primes into bins `(Z_i^(2^(−j−1)),Z_i^(2^(−j))]`, `j≥0`, truncated to the tier, where `Z_i=Z₀,Z` respectively. Use even Bonferroni upper truncation of order `2⌈C(d_i+j+1)⌉` and lower through the next odd term. In the independent model with local masses `ρ(t)/(t−1)` their difference costs at most `2^(−j−10)` times the bin avoidance probability for large absolute C: the sum of masses is `O(d_i)` by Mertens, survival is `≥exp(−O(d_i))`, and the elementary symmetric polynomial of order b costs at most `(O(d_i))^b/b!`. These same assertions hold with masses `(1+ρ(t))/t` when also sieving integers for primality. Indeed for either model, writing λ for the mass sum of a bin, survival is at least `exp(−2λ)` by the half bound; for `b=2⌈C(d_i+j+1)⌉+1`, the relative difference is at most `exp(2λ)(eλ/b)^b`, uniformly small as claimed. For the bin indicators `I_j` (indexing both tiers) and upper and lower polynomials `A_j,B_j`, telescope `∏A_j−∏I_j` and use `0≤I_j≤A_j`, `I_j≥B_j` to bound it by `∑_j (A_j−B_j)∏_{i≠j} A_i`. Thus both model bounds are within 1% relatively in the two tiers together. Each squarefree modulus r has coefficient bounded by one (a difference uses the unique odd bin), with

    log r ≪ d₀ log Z₀ + d₁ log Z ≤ L/f^(17δ)                           (9)

for large f. The number of classes per r is at most `(1+d₀)^ω(r)≤r^O(log f)`. Summed over the support this costs at most `X₀^(1/f^(15δ))` eventually.

**GRH is essential to this lower-count argument.** We count primes in a single prescribed class modulo W, not on average over W. For `Q=Wr≤X₀` and each reduced class a, use the Dirichlet-GRH estimate on `(X₀,2X₀]` with main term `(Li(2X₀)−Li(X₀))/φ(Q)` and error `O(√X₀ log²(X₀Q))` uniformly. This follows by character orthogonality from the classical GRH bound `ψ(x,χ)=1_{χ principal}x+O(√x log²(xQ))`, removing prime powers and partial summation; the `1/φ(Q)` offsets the character count. Thus the main term uses the prime model, and the aggregate error `X₀^{1/2+o(1)}` is negligible against `N₀=X₀^{1−o(1)}` by (8)–(9).

For the upper bound count integers in the class modulo Wu, adding exclusion of zero at all sieving primes. The local identity is `1−(ρ(t)+1)/t=(1−ρ(t)/(t−1))(1−1/t)`. For a prime square u drop its prime from the sieve if present, costing at most a constant. All remaining moduli are coprime to Wu. The model upper bound is

    ≪ X₀/(Wu) · V ∏_{U<t≤Z,t∤W}(1−1/t) ≪ X₀ V/(u φ(W) log Z),

since W contains every prime through U. Interval rounding errors cost at most `X₀^(1/f^(15δ))` in total; even at maximum u the bound on the right is `≥exp(L/f^(9δ))` eventually. This proves both estimates.

**Large square factors.** Remove primes p for which any F has `t²|F`, `t>Z₀`. At `t|W` this is already impossible by the planting and noncollision. For `t≤X₀^(.25)` use the second bound and `∑_{t>Z₀} 1/t² ≪ 1/Z₀`. For larger t the trivial interval bound `O(X₀/t²+1)` summed to `√(3TX₀)` suffices. Total loss over all pairs is `o(N₀)`.

**Touched tails.** In each touched F strip D and (5) if present, leaving a squarefree tail with all primes above Z. Its log is `(1+o(1))L` by (8). If every factor is `≤Y*`, the sum of products of logs over six ordered distinct factors is `≫L⁶`, since after each choice only `o(L)` is removed. Apply the second bound with u their product, admissible by size. By Mertens this costs per tail

    ≪ f^(20δ) N₀ ( (1/L)∑_{t≤Y*} (log t)/t )⁶ ≪ f^(−28δ) N₀,

hence `o(N₀)` summed. Otherwise write the tail as `u l*` with `l*` its largest prime. Then `u≤3TX₀/Y*≤X₀^(1−1/f^(8δ))`. For a hit with `h<J` the tail digits cannot be constant by §§3–4. Mark a prime `t|u` with digit different from that of `l*`. Eliminate `l*` using the known residue of the full tail: use modulus q for X,Y, B in (1). These residues are fixed by W, since F modulo `4BD` is fixed and all planted factors are units at B. All primes in the varying tail are units too. In (1), F is prime to B even when m is even.

Given the other factors and digits of u, the digits on D and the nonneutral planted letters, h, type and the two marked digits, t now satisfies a power equation with exponent of absolute value 1 or 2 at that modulus. The neutral `t_j` in (5) need no enumeration. At modulus `B≥g` (including `B=q`), there are at most `2^(ω(B)+1)` classes by CRT. The harmonic mass of possible t in `(Z,3TX₀]` is

    ≪ 2^ω(B) log f / φ(B) ≤ f^(−1/A+o(1))

by Brun–Titchmarsh and partial summation, since `log(3TX₀)/log Z ≪ f^(20δ)`. Sum the second sieve bound over u. All other primes of u and their digits cost at most

    ∏_{Z<t≤3TX₀} (1+3/t) ≪ f^(60δ).

There are `O(J τ(D)²)` remaining choices per test, including the bounded digits on r,M. Thus over all touched pairs the loss relative to `N₀` is

    ≪ f^(2δ+20δ+60δ+3δ−1/A+o(1)) = o(1).

The estimate uses the actual differing digit and counts the largest prime only by divisibility of F by u; it never treats that last prime as independently distributed. In particular it uses the upper sieve **after** fixing u. The dimensions above are growing, so incurring an unspecified constant depending on either dimension for each u would not suffice. This proves the unrestricted veto on every touched shift, leaving primes in our interval.

## 6. What is still free

At any remaining untouched X or Y, every prime l of `F/4` satisfies `(l/q)=χ(l)` by reciprocity, also at 2 by the supplement. The total is positive since `4X≡p`, `4Y≡1 mod q` and `(p/q)=1`. The row congruence requires Jacobi sign −1 on ab since `q≡3 (4)` and h is a unit, so G also has sign −1. Thus both factors are needed in `F/4`, not necessarily both in the ratio `a/b`. At an untouched pair `χ(F)=χ(b)=1`. In (1) one needs `χ(m)=−1` for either α by [FORCE §1](../z132/FORCE.md), since here `χ(B)=1` (for even h, `4|m` and `B≡3 mod 4` give the same sign law). Hence m and its complement each need a negative prime. Every such negative prime is above `Z₀`: through U only f is negative, f does not occur, the primes of W above U do not divide these F, and the low tier covers the rest. The large square exclusion makes the two negative primes distinct. We may take `η=50δ`; the sizes of n,T and the growth option for J follow from the choices of L,f,g. The distinct f tend to infinity.

For example on **all** `B≤J` the letters in LOW §1 restricted to the small primes, even with the whole remaining cofactor as one letter, really do have the required separators: use `(−4B/·)` on odd units and, when `4|F`, `(·/B)` on units modulo B. Indeed `B≤J<g` is untouched; reciprocity gives `(−4B/l)=χ(l)` for odd `l|F`, and in the second case `B≡3 (4)` with `B≡7 (8)` if `2|F/4`. Both characters are positive on p and the total odd part or quarter in the respective tests. **Splitting** the remaining cofactor is different. Nothing here rules out a cheaper lift at an untouched pair such as `p+3` via those factors, or outside T. At a hypothetical genuine `H>1` even those cheaper lifts must all fail. I have no way to force one such fresh occurrence and its required class at the prescribed prime.
