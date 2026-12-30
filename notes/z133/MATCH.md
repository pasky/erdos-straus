# MATCH — costs at the next credit, even after changing both slots

## §0

Result: At fixed p, outside `o(X L^−.13)` integers `X<b<2X`, every Type I lift covering b has (credit × new debt) `> X L^a` for any fixed `a<.37`. For Type II the corresponding obstruction is `(second denominator / p)^(2/3) × new debt > X^(1−ε)` for each fixed ε>0. These deletions fit the **actual** two-drop HUB population at b. In particular a Type II payment covering b cannot stay within a subpower factor of the old second slot on the surviving population, even if it releases the entire old credit.

Label: PROVED relative to the elementary divisor bound, CRT, Mertens, Chebyshev and Stirling, adapting [FLIP](../z131/FLIP.md) §3's pivot and packing method. Application relative also to [HUB](../z132/HUB.md) §§1–5 with its §0 inputs, including Dirichlet GRH and Hughes v1 proof internals as adapted there (unrefereed). Repository inputs at `64dabdfcc`. No effectiveness or priority claim.

Scope: Absolute upper bounds on **distinct incoming debts**, followed by a fixed-p comparison. No lower bound on payment incidence; even one discarded b could pay. The Type I comparison does not simply pass to the thinner distinct terminal debts c. No ES conclusion.

Review: none.

Triage: BARRIER-SCOPED (next credit on HUB).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|The upper bounds are not positivity inputs. The HUB supply needs a split prime `3 mod 4` for `−p`, impossible at an odd unit square.|
|F2 numerator eight|The label `4C−1` and square coefficient 4 enter literally, with no claimed numerator-eight supply or payment at 131,241.|
|F3 composites|Primality gives the unit cancellations and enters HUB. No prediction at 4545.|
|F4 restricted|No positive solution, in particular none asserted on a restricted line at 409,2521,3361.|

Near squares are not excluded. All counts fix p, also in the auxiliary progressions; the input and comparison sizes both refer to integers, not to uniform residues at one chosen divisor. This is a restriction on shortcuts past B2, not a way around B2.

## 1. Two output tests

Let p be a sufficiently large prime in the six Mordell classes, `X=p^.05`, `L=log p`, `w=log L`. At any direct `k≡3 mod 4`, `0<k<p`, let `x=(p+k)/4`. Write a lift in either type as

    x=F d v,    u=d z,    (v,z)=1,    A=F d,    k | T+4F u²,
    T=1 (I) or p (II),       A credit,    z debt.

Thus `d=(u,x/F)`. Covering b means `b|A`. The lift need not minimize. Debt one pays: in II, `k h=v+d z²` gives

    4/p = 1/x + 1/(p h A) + z²/(p h F v),                            (1)

and in I, `k h=v+p d z²` gives `4/p=1/x+1/(p h A)+z²/(h F v)`. The respective congruences follow by multiplying the lift test by v, using `4x≡p mod k` and `(p,k)=1`. We test all new data, not a specified choice of F or an assumption of minimum debt on arrival.

**II.** Put `C=h A`, `n=4C−1`. For any `1≤Y≤p`, the number of positive integers b covered anywhere by a Type II lift with `C^(2/3) z≤Y` is at most

    Y p^{o(1)}.                                                     (2)

Indeed `n k=p+4F d² z²`, and

    n | p h + d z²,          n | 4p F h² + z².

The first divisibility follows from `n v=p h+d z²`; multiply by `4Fh` for the other. Among `Fd,dh,Fh` one product is `≤C^(2/3)≤Y/z`. Choose z, the pair making that product, and a divisor n of the corresponding positive integer in these three tests. Then `C=(n+1)/4` determines the third factor and there are at most `τ(A)` choices of b. All integers have polynomial size in p. Summing `O((Y/z) log(2Y))` pairs for each z proves (2). In the payment case this covers both orientations by relabelling the two p-slots *before* testing the credit. At fixed small C even dropping coverage does not give a large supply of payable C: the same proof at z=1 counts C themselves.

**I.** For any fixed `0≤a<.5`, the number of `X<b<2X` covered anywhere by Type I with `A z≤X L^a` is

    ≤ X L^{a−1/2+o(1)}.                                            (3)

Here the choice of smaller side must be made before counting. Put

    k l=1+4F d² z²,    r=min(k,l) ≤ 3X L^a/√F.

Since `k≡−p mod 4A` and `kl≡1 mod 4A`, we have `A | N(r)` for one of

    N(r)=p+r,          N(r)=pr+1.

In particular both `F|N(r)` and `b|N(r)`. At every odd prime t dividing r, `−F` is a unit square by the product identity. This is a **condition on r**, not on the prime factors of b or on p. Fix `F≤L²`; apply §2 in the progression `F|N(r)` up to `R=3X L^a/√F`, with forbidden primes the odd t inert for `−F`. The bound is `(R/F) L^{−1/2+o(1)}` covering **all** eligible divisors b, without paying for `A/b` or z. Summing over F costs only `∑ F^−3/2=O(1)`. When `F>L²` use `r≤3X L^{a−1}` and §2 without any progression or inert screen, costing `≤X L^{a−1+o(1)}`. This proves (3).

## 2. Short divisor intervals with a simultaneous exclusion

For either N above, `X/L²≤R≤X L²`, integer `1≤f≤L²`, take the progression `1≤r≤R, f|N(r)`. Its size is `(1+o(1))R/f`. Let M consist of primes from `L²⁰` to `Z=exp(L/w²)` and let S be **any fixed subset** of M, possibly depending on p and f. Write `s=∑_{t∈S}1/t`. Then

    ∑_{r in progression, no t∈S divides r} #{b|N(r) : X<b<2X}
         ≤ (R/f) exp(−s+o(w)).                                     (4)

Errors are uniform; the exponent means that for every fixed ε>0 one may use `εw` for all sufficiently large p. For the inert set in §1, `s≥w/2−o(w)`. Indeed the real character `χ(t)=(−4F/t)` (Kronecker symbol) modulo `4F` is nonprincipal even when F is square, since it is odd. At `σ=1+1/log Z`, periodicity and partial summation give `0<L(σ,χ)≪1+log(4F)`, with L here the Dirichlet function. Hence

    ∑_{t≤Z prime} χ(t)/t ≤ log L(σ,χ)+O(1) ≤ O(log(2w)).

Use the absolutely convergent Euler product: prime powers beyond the first cost `O(1)`, and replacing the σ weights by truncated reciprocal weights costs `O(1)` by Chebyshev, using `∑_{t≤Z}(log t)/t≪log Z` and `∫_Z^∞ u^(−σ)/log u du=O(1)`. Removing primes below `L²⁰` costs `O(log w)`. Mertens gives `∑_{t∈M}1/t=w+O(log w)`, and M contains no conductor primes. This is only an upper bound on the signed sum, sufficient in this direction.

Here are details of the divisor loss in (4). Average uniformly over the progression **before** the exclusion. Factor `N=N_M N_o` by support on M and its complement. For each fixed `B≥1`,

    𝔼 τ(N_o)^B ≤ L^{o(1)},      𝔼 τ(N)^2 ≤ L^{O(1)}.               (5)

To check the first inequality directly, pack prime factors with multiplicity up to `X^.05` into successive maximal blocks of product `≤X^.1`. There are `O(1)` blocks since `N<X^22`; larger primes have bounded total multiplicity. Thus for an absolute integer J large enough, `τ(N_o)^B ≪_B ∑_{d|N_o, d≤X^.1} τ(d)^{JB}` by submultiplicativity and taking a maximum block, allowing d=1. The probability of `d|N` is `≤2(f,d)/d` from the progression count (all the moduli are coprime to p). In the harmonic Euler product the factors at primes not dividing f cost in log `O_B(∑_{t≤X^.1, t∉M} 1/t)=O_B(log w)`. At `t^j∥f`, the factor is `≤(1+j)^{O_B(1)}` by summing also the geometric tail above j. Their combined cost is `τ(f)^{O_B(1)}=L^{o(1)}`. Including M gives the second inequality.

Delete the event that `N_M` is nonsquarefree or `ω(N_M)>100w`: its probability is `O(L^−18)` by summing `O(t^−2)` and using the unordered `⌈100w⌉`-prime bound `2(w+O(log w))^{⌈100w⌉}/⌈100w⌉!`. To justify deletion at the divisor weight, take T a sufficiently large fixed constant. On the event `Ω(N_M)≤Tw` counting with multiplicity, expand `τ(N_M)^2=∑_{d|N_M}g(d)`, `g(t^j)=2j+1` multiplicative; all such d are `≤Z^{Tw}=X^{o(1)}` and the resulting mean is `≤2∏_{t∈M}(1+3/t+O(t^−2))≤L^{3+o(1)}`. The probability of `Ω(N_M)>Tw` is at most `2·2^{−⌈Tw⌉}∏_{t∈M}(1−2/t)^−1` by counting divisors with `⌈Tw⌉` prime factors, including repetitions, again at most `X^{o(1)}`. Thus the tail contributes `O(L^−10)` even at weight `τ(N)` by (5) and Cauchy. On `Ω(N_M)≤Tw` use Hölder with exponents `2,4,4` on `τ(N_M), τ(N_o)` and the indicator of the deleted event. Its contribution is `O(L^−2)`.

Partition M into a fixed number of successive blocks in `(log log t)/w` from 0 to `1−2 log w/w`, equal widths h with h arbitrarily small. For a profile of distinct hits on N put `m_i=ω_i(N)`, `v_i=m_i/(hw)`,

    I=∑ h D(v_i),     D(v)=1−v+v log v,     D(0)=1,
    Δ=max_{prefix} ∑ h (v_i log 2−1),

including the empty prefix. The probability of this profile with the exclusion is at most `exp(−s−wI+o(w))`. Indeed `t|N` and `t|r` are distinct classes at each `t∈M`; each has cost `1/t`. A specified list of N-hits has the product of those costs times at most `exp(−∑_{t∈M}1/t−s+o(1))` for avoiding all other N-hits and the forbidden r-hits. Use upper Bonferroni to an even order above `10⁴w`: the independent-model remainder `≤(3w)^j/j!` at that order is negligible even relative to the no-hit product. All lists and expansions have `O(w)` primes `≤Z`, so summing the progression rounding over `p^{o(1)}` terms costs `p^{−.05+o(1)}` in total. The listed primes alter the unused mass by `o(1)`. Sum the lists with factors `∏_i (hw+O(log w))^{m_i}/m_i!` by Mertens; Stirling gives the stated bound. There are `L^{o(1)}` profiles.

Let W be the maximum number of squarefree M-divisors on N in any interval `(y,2y]`. As in FLIP §3.1, for each fixed `ε>0` and sufficiently small h one has

    W ≤ L^{Δ+ε}

outside probability `O(L^−100)` on retained profiles, **without** conditioning on the exclusion. Here is the moment check. Count q ordered subsets (q arbitrarily large but fixed) with all log products within `log 2` of the first on the ordered hit lists, dividing by `∏ m_i!`. The cost of the listed primes is at most `2∏ 1/t`. For their q-row binary membership matrix project each column by subtracting its first entry and deleting the first row. Let `d_i` be the dimension over the reals spanned by projected columns in blocks i and later, appending 0. For fixed subspaces (finitely many), each block has `≤2^{(1+d_i)m_i}` matrices by coordinate projection. Choose independent pivot columns greedily from later blocks first; fixing all nonpivots confines each pivot log to an interval of bounded length depending only on q, by inverting a nonsingular minor with nonzero integral determinant. By Chebyshev its harmonic sum on block i is `O_q(L^{−(i−1)h})`. All nonpivot sums cost `≤L^{1+o(1)}` including the factorial division by the exponential series, padding each mass to at least 1. The saving exponent from pivots is `∑ h d_{i+1}`; subtracting it from `∑ h d_i v_i log 2` leaves at most `q(Δ+h)` by summation by parts. The qth moment on each profile is therefore `≤L^{100+q(Δ+h)+o(1)}` since `∑ m_i≤100w`. Markov with `h<ε/2` then q sufficiently large proves the assertion. This exceptional set costs `O(L^−2)` at divisor weight by the same tail split as above.

By (5) we may also discard `τ(N_o)>L^ε` at negligible divisor cost using arbitrarily high fixed moments. Each divisor of `N_o` translates the interval in W, so the remaining divisor weight is `≤L^{Δ+2ε}`. Finally `Δ≤I` since `D(v)−(v log 2−1)=2−v+v log(v/2)≥0` and D is nonnegative. Summing the profile bounds and letting ε be arbitrarily small proves (4). ∎

## 3. Application and gap

At each sufficiently large fixed hard prime take the b of [HUB](../z132/HUB.md) §5: ≥`X L^−.13` distinct b with `(1,H) → (H,b) → (bs,c)`, `H/b>4 L^.47`, `s≤L^.27` and `c∈(X L^−.09,2X L^−.09)` (or the other row). Each level has an exhibited Type II unrestricted minimizer; coverage means divisibility of the preceding minimum into the exhibited credit. Old b has second slot `pH`, since `m=4H−1` and `m k₁=p+4H² b²/g`. It has **large** shift price `v=x₁/H=p^{.95+o(1)}`, not [HINGE](../z132/HINGE.md) §6's small height.

For any fixed `0≤a<.37`, `0<ε<1`, deleting all b in (3) and (2) with `Y=X^(1−ε)` costs `o(X L^−.13)`, independently of how H, s, c and every target are selected. Thus on all but that absolute loss, paying b in I requires credit `>X L^a`, paying it in II requires `C>X^{(3/2)(1−ε)}`. In I with a new debt z just require `A z>X L^a` instead. In II even a next slot as small as `C=X^{1+o(1)}` requires new debt at least `X^{1/3−o(1)}` in the sense of each fixed power margin. The latter is compatible with the supplied c. Bound (2) also fits any `X^{1−o(1)}` **distinct** terminal c: in HUB §5's second row divide the count of distinct `(c,e)` by the number of possible e, at most `exp(100w L^τ)=X^{o(1)}` from the stated medium prime count. This division does **not** justify (3) on that population.

For orientation-specific retention the obstruction is even simpler, independently observed by RELEASE. Write `C₀=H` or `bs`, incoming debt `y=b` or c, coefficient `e=g` or e respectively, so `4C₀−1 | y²+4pe`. In the orientation keeping `pC₀` second, a Type II payment covering y forces `y|C₀` even with no nesting of old credit. Then `j=C₀/y=L^{O(1)}` and `4C₀−1 | 1+64pe j²`, leaving only `p^{o(1)}` possibilities by the divisor bound. This uses the actual coefficient bound, not an independence assumption.

The tests differ from [FORCE](../z132/FORCE.md) §1: its shift price is `hv` at our output, not `Az=Fu` or `C=hA`. For example at `A=X^{1+o(1)}` one automatically has `hv≥v=x/A=p^{.95+o(1)}` in the sense of a lower power bound. In particular neither (2) nor (3) uses a controlled list of active low-price shifts. [FREE](../z131/FREE.md) §§1–5 rules out large overlaps of the **new level k** with old cofactors such as `c²+4pe` at almost all distinct odd COSINE landings. Here there is no assumption on that gcd or on sharing an old label, no oddness requirement, and a different cost cutoff. The Type I comparison is at the first b, not at FREE's landing. HINGE §6's rigidity has neither our deletion nor our price range and also needs nesting. No strengthening of those results on their full domains is meant.

The unrestricted next level is still free. No test above precludes larger credits, the opposite payment type where its own cost allows it, or a single exceptional b. These populations consist of unpaid arrivals, not an average of ES solutions.
