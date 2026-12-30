# z133/SEED — many simultaneous marks by coding the dirty tuples

## §0

Result: Two strict whole-debt decreases among unrestricted minima at every sufficiently large hard prime, down to the scale `Y=exp(exp(10²⁴(log t)³))`, `t=log log p`; see §1 for the debts at this scale. Also, at `X=(log p)^1000`, a variant of [KIT](../z132/KIT.md) §1's dichotomy gives larger banks (`⌈exp(w⁴)⌉` instead of `⌈exp(w^1.2)⌉`, `w=log log X`) at the price of a weaker diffuse count for two strict decreases. The number `J₀=⌈10⁹ Z log Z⌉` of primes in the common P, and hence the overlap budget, now use `Z=w⁴` rather than `w^1.2`. The new determinant step is §§2–3: the dirty Schur bound needs a code, **not uniqueness**, on the excited positions. All bands can have comparable prime heights.

Label (§§1–6): CONDITIONAL on Dirichlet GRH ([z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2 reports Sutherland's external Lean comparator and kernel checks of Dirichlet L-function statements for all moduli and characters, not the general Hecke statements; unrefereed, deduction here not formalized), the correctness of the internal Hughes adaptations as specified in §§2–4, and the inputs listed here. In particular use Hughes [arXiv:2612.15815v1](https://arxiv.org/abs/2612.15815), *Two-point Chowla and multiplicative functions at shifted primes*, §§4–9 **through proofs**, not his Theorem 24 or 28 with new parameters. PDF hash and local text pointer: [WIDE](../z131/WIDE.md) §0. Use WIDE §§1–3,7, [CORREL](../z131/CORREL.md) §§2–4,6, [PRIMITIVE](../z131/PRIMITIVE.md) §§1,4–6, [CUT](../z132/CUT.md) §§2–4, [DENSE](../z131/DENSE.md) §2, [CHARGE](../z129/CHARGE.md) §3 at `64dabdfcc`, and their applicable inputs (including HARMONIC §3 via PRIMITIVE §6 and BIT §2 via DENSE §2 as cited there, PNT, GRH prime-character estimate, Mertens, reciprocity, CRT and Hensel, Dirichlet polynomial mean value, Borel–Carathéodory, truncated Perron, Erdős–Turán and elementary moments). No adoption of an external formalization, effective onset, or priority claim. The X dichotomy as a whole uses Hughes; the launch and the inference of banks from concentrated incidences do not.

Scope: At a prescribed prime; improves PRIMITIVE's double-exponential scale parameter `10²⁰√t log t` asymptotically. Not polylogarithmic in p, not an iteration at previously given levels. The X dichotomy does not give two drops at X in both alternatives, nor does it transfer KIT §§2–7 to the larger banks. The bank size parameter remains `o((log p)^ε)` for every fixed ε. No density or payment at a last divisor and no ES conclusion.

**Numerically vacuous.** Use 1 already needs `10²⁴(log t)³≤t+log(.05)` (roughly `t≳3·10²⁹` on the large branch), and use 2 needs `w≥64·10²⁴(log w)³` (roughly `w≳2.4·10³¹`). These are not sufficient onsets. The estimates also need `K≥10⁵ log Z`, the small margin in (5) after `K log K` losses, and `W≫3000 log U`.

Separate result (§§7–10): Require one `F=4g′p+B²` with `g′=1,2`, odd `Y<B≤2Y`, `Y=exp λ`, `2000t≤λ≤exp(w^3.1)`, `w=log log X`, `I≥λ²⁰` distinct prime factors in `(Y^.4,Y²]`, and the §7 sign span through `Y²`. A **nested** sequence of divisors of this F gives `s≫log I` strict whole-debt decreases among unrestricted minima. The last debt y can be chosen in a prescribed reduced class modulo `M≤Y^s`, `(M,16g′B²)=1`. Given also a destination bank of §1 use 2, the chain can end at its **actual b at X**, without assuming any balance at that bank. Compare [SPLICE](SPLICE.md) §§1–3,7 (`bedad8ac1`) and [RESONANCE](RESONANCE.md) §4; sister and review links resolve on integration.

Scope (§§7–10): This note does not establish even one instance of the full source hypothesis in the asymptotic range. It is not a horn of §1's dichotomy. **Assessment:** a Poisson model of mean `log 5` predicts at most `exp(λ−(20−o(1))λ²⁰ log λ)` expected sources per unit λ-window at a given large p (§10), not an impossibility theorem. The extra moves give no endpoint gain over a successful shorter splice, and no payment. Numerically vacuous: even the destination pool comparison `w⁴>1000 log t_*+log log R` across the §7 range needs `log log log p` roughly `≳2·10³` before constants, apart from the much larger thresholds above.

Label (§§7–10): §8 nested construction and lock PROVED (elementary CRT, Hensel and binary linear algebra) given the source. The opening and chain (7) are CONDITIONAL on the §7 source and Dirichlet GRH, relative to the prime estimate, PNT, lower linear sieve, Mertens, Kneser and CHARGE §3 as in CUT §1. The transfer to b is CONDITIONAL additionally on the destination and [BACKBANK](BACKBANK.md) §§9–11 (`66e4948df`) as adapted in §9, including its Dedekind ERH and uniform Hecke inputs. No Hughes for this implication from the source and the destination bank.

Review: Internal hostile cross-lab Opus, all ACCEPT-WITH-FIXES. Post-review edits not separately audited. No full reproof of the inherited analytic machinery, external formalization, priority or effective onset check.

* At `495db1976` (§§0–6), [A](../../data/z133/xreview/REVIEW_SEED_OPUS.md) `42addc9ec`, [B](../../data/z133/xreview/REVIEW_SEED_OPUSB.md) `8cc0e2cb6` and [C](../../data/z133/xreview/REVIEW_SEED_OPUSC.md) `26642db53` checked §2 line by line, §3 at parameter and Hughes-interface level, the §1 identities, §4 and the two uses. A checked selected §5 costs; B and C checked §5 interfaces including the thinning estimates; C checked the lock sizes. All replayed the code deduction; B and C also replayed lift identities, not minimality. See the reports for the individual Hughes passages and exclusions.
* At `81b574fcf` (§0 additions and §§7–10 only), [D](../../data/z133/xreview/REVIEW_SEED_OPUSD.md) `e901c4290` and [E](../../data/z133/xreview/REVIEW_SEED_OPUSE.md) `f133d030d` checked the sizes, Hensel chain, lock, opening and BACKBANK interface (D at `d3012fea6`; E compared `66e4948df` and checked the SPLICE interface). Both replayed lifting and nested arithmetic and checked §10's example minima; E also tested 18 nested level minima. No numerical replay of the asymptotic opening or pool, no bank-supply audit in these reviews.

Triage: NULL (partial descent and an analytic input; §§7–10 conditional long chain).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No split launch prime `3 mod 4` for `−p` at an odd unit square. The large-prime twist must remain nonprincipal at p. The code itself is square-blind.|
|F2 numerator eight|The label `4bs−1` and the square coefficient 4 enter the lift. No even-factor prescription or claim for 131,241.|
|F3 composites|Primality in the twists and gcds. No prediction at 4545.|
|F4 restricted|Not even an ES solution, much less ★, López or a single-field witness at 409,2521,3361.|

Near-squares are included in the stated ranges; every average below keeps p fixed. Large families are of **unpaid** minima. The method was motivated by the need for many correcting primes on a `ph+v` shift and a diffuse alternative at the **same** scale, not by an inference of a character sign from the total product. The common endpoint obstacle B2 is untouched.

## 1. Statement and arithmetic before estimation

Let p be prime in `{1,121,169,289,361,529} mod 840`, `L=log p`, `t=log L`, `X=L^1000`. Use real parameters

    X≤Y≤p^.05,   l=log Y,  w=log l,    w≤Z≤t,    w≥10²⁴(log Z)³,
    T=exp Z,     S=⌊T²⌋,             U=exp(10¹² Z(log Z)²),
    K=⌊.01 Z/log Z⌋.

At `0<k<p`, `k≡3 mod 4`, `x=(p+k)/4`, minimize debt over **both** `T₀=1,p` and all positive integers `G|x, u` with `k|T₀+4Gu²`. The gcd is `d=(u,x/G)`, credit `Gd`, debt `u/d`. We use the credit of a displayed minimizer. Each new credit must contain the entire previous debt as a divisor, but may release earlier credit; no denominator is required to remain fixed. There is no minimum over levels.

Use the exact preparation of CUT §2 replacing its X by Y and its spacing parameter by Z: take `D,E,P` products of respectively `⌈10000 Z⌉, ⌈100Z⌉, J₀=⌈10⁹ Z log Z⌉` distinct primes from the dyads starting at `Z²⁰,Z⁴⁰,Z³⁰`. E will satisfy PRIMITIVE (6); P splits for `−p g₀` with `g₀=1` or 2. Put

    R₀=4g₀D²E,  B=R₀P,  Ω={Y<b<2Y : R₀|b, b²≡−4pg₀ mod P}.

In particular `log B≤4·10¹⁰ Z(log Z)²`, `|Ω|∼2^J₀ Y/B=Y^{1−o(1)}`. Let `I_b` be the number of primes q giving the following launch at b, counting each `(b,q)` once:

    32Y<m=Pq=4H−1≤64Y,     g₀|H,   m|b²+4pg₀,
    L⁸<r≤L¹⁶ prime,  r≡3 mod 8,  r|p+4H²,  (H,(r+1)/4)=1.

For sufficiently large p, uniformly in the parameters, one can make these preparations so that

    ∑_{b∈Ω} I_b ≫ |Ω|/l,        I_b ≪ L/l.                           (1)

**For all but `O(|Ω|T^−1.95)` b in Ω** the following holds for *every* launch there. There are `≥T^1.9` distinct `1≤s≤S` with `(4bs−1|p)=−1` giving the three Type II (`T₀=p`) levels below. For each such s the last debt c can be in **any** prescribed residue modulo `M≤T` coprime to `4bs−1`, inside **any** open subinterval of `(Y/T,2Y/T)` of length `Y/T²`. The exhibited pairs are (credit, minimum debt):

    (1,H) → (H,b) → (bs,c),       4b<H≤17Y.

Explicitly these lifts have

    k₀=(p+4H²)/r,             G₀=1,   u₀=H,
    k₁=(p+4H² b²/g₀)/m,       G₁=g₀,  u₁=(H/g₀)b,
    k₂=(p+4G₂u₂²)/n,          G₂=e a²,  d₂=bs/G₂,   u₂=d₂c,
    n=4bs−1,   e|E,   a|D,    (a,c)=1,      n|c²+4pe a².            (2)

The first two levels and the last are integral by the launch conditions, `4H≡1 (m)` and `4bs≡1 (n)` respectively. They are `3 mod 4` and in `(0,p)` by size; `r x₀=p(r+1)/4+H²`, `x₁=H V₁, m V₁=p+(H/g₀)b²`, `x₂=bs V₂, n V₂=p+d₂c²`. Hence `(H,x₀)=(b,V₁)=(c,V₂)=1`. At the last lift squarefree reduction to `e,a u₂` keeps debt c as `(a u₂,x₂/e)=a d₂(c,aV₂)=a d₂`. At each lift `x_i/k_i≤p^{.05+o(1)}`, `k_i≥p^{.95−o(1)}`, `G_i u_i²≤p^{.2+o(1)}` and debt `≤p^{.05+o(1)}`; CHARGE §3 (2) has both left sides `≤p^{.7+o(1)}`. Thus all three displayed lifts attain the unrestricted minima at their respective levels. Their different debts distinguish the levels.

**Two uses.**

1. Take `Z=t`, `exp(exp(10²⁴(log t)³))≤Y≤p^.05`. There are `≫|Ω|/L` distinct b giving two strict drops, and at least `Y exp(−O(t log t [log t+log(L/l)]))` distinct c, including when a common subinterval of the indicated length is required. There is no need to identify the high-multiplicity incidences. At the lower endpoint `log Y=exp(10²⁴(log t)³)` exceeds every fixed power of t and is below `exp(t^δ)` for every fixed δ>0.
2. Take `Y=X, Z=w⁴`, writing `w=log log X`. With `n_*=⌈exp(w⁴)⌉`, either `≫|Ω|/(l n_*)` distinct b have two strict drops, or there are banks as in KIT §1 with this new size `n_*` and the P above. Each at a single b consists of `n_*` distinct q in `(32X/P,64X/P]` with `Pq|b²+4pg₀, Pq≡−1 mod 4g₀`; each such pair allows the first arrow. At a given b the banks are disjoint. With `N` the number of primes of the dyad and `D₀=C 2^J₀/R₀` for an absolute C, no q is in more than `D₀` banks and the total bank cardinality is `≫N D₀`. At least `≫|Ω|/L` distinct b in this case have a bank. The alternative concerns the **actual** incidence weights, not the distribution of B-values in a fresh progression.

Use 2 is a tradeoff relative to KIT §1: larger banks but a weaker explicit diffuse count, still `X^{1−o(1)}`. Both `J₀` and `R₀` in the overlap bound `C 2^J₀/R₀` now correspond to `Z=w⁴` rather than `w^1.2`. In fact any `w²≤Z≤t` with `w≥10²⁴(log Z)³` works in use 2 with `n_*=⌈exp Z⌉` and the corresponding preparations. Using comparable bands lets this ledger go beyond the spaced-band ceiling `K=O(w)`, whose `O(w²)` exponent cannot pay `Z(log Z)²` for `Z≥w²`. No KIT §§2–7 conclusion for these banks is claimed.

## 2. Replacement for the spaced dirty estimate

Here and in §3 notation follows WIDE §2 and Hughes §§4–8 locally. Put `x=MN′`, `λ=log x=(1+o(1))l`. Local symbols:

|Symbols|Meaning in §§2–3|
|---|---|
|`x,λ,λ′`|bilinear scale, its log, register lines|
|`D,P,H`|omission product, full list product, common excited product|
|`S,I,r′,r_{z′}`|sector indices, slope ratios, not the §1 cutoff or launch prime|
|`Z₁,Z₂,T_f,T_arc`|remaining excited products, free product, arc cutoff; `Z,T` still as in §1|
|`B_*,W,j`|excitation cap, band log floor, determinant in §2 but moment exponent on major arcs|

Take

    J=⌊λ^.37⌋,   R=⌈λ^.40⌉,   B_*=KR,   W=l^.01/2,   f=exp W,
    P_i={primes in (exp(W(1+(i−1)/K)),exp(W(1+i/K))]},  1≤i≤K,
    V_i=∑_{q∈P_i}1/q,     T_arc=U^1000.

Then `1/(3K)≤V_i≤2/K` by Mertens (the error `O(1/W)` suffices), all bands are disjoint, and the following margins hold:

    K=λ^o(1),    log K=o(log λ),     K log λ ≥ 10⁸ log U,
    K log K=o(log U),    log U=λ^o(1),     log f ≫ log U.

Use the kernel (4.1) with major arcs through denominator `T_arc`, radius `2T_arc/Y′`, where `Y′` is Hughes's dyadic product scale (`ψ₀(a/Y′)` nonzero). In particular `Y′≥f/4`, `log Y′≤λ^.02`, and the scale of the shared product D in (4.1) satisfies `log d₀≤λ^.39`. Keep the first goodness test exactly; **replace (4.3)**. It is necessary to bound the number of compatible *tuples* of excited primes jointly, not demand uniqueness from the largest one.

**New second test.** At a state with lists G of `J+1` primes per band and slope ratio `r′ mod 1`, consider every nonempty set I of k bands. Choose one prime per band outside I independently with masses `1/(q V_i)` and denote their product by `T_f` (empty product 1). Except for total mass `≤f^−.25` we require, for every `C⊆I` with `k−|C|≤⌊k/10⌋`,

    ‖(D Z₁−D′ Z₂) T_f r′‖ ≥ 100 exp(−|C| W)                        (3)

whenever `D Z₁≠D′ Z₂`, D and D′ are omission products of G (delete one entry per band), and `Z₁,Z₂` are arbitrary products of one band prime per band in `I∖C`. The norm is distance to the nearest integer. This test is imposed for each I, not one common exception in a product of different spaces.

For fixed G the bad measure in `r′` is `≪f^−1/3` as in Hughes (8.5). Indeed fix I and the free tuple. For each C put `m=k−|C|`. There are at most `(J+1)^{2K} exp(4mW)` tests since `|P_i|≤exp(2W)`, with exceptional measure at most `200 exp(−|C|W)` each since the nonzero multiplier is integral. The prefactor `200·2^k(J+1)^{2K}` including all C is `exp(o(W))` as `K log λ=o(W)`. The exponent `(5m−k)W` is at most `−.5 k W` for `k≥10`, and is `−kW` for `k<10` since then `m=0`. Uniformly the cost is `≤f^{−1+o(1)}`. Average over the free tuple (mass 1), apply Markov at `f^−.25` to get `f^{−.75+o(1)}` and sum over `≤2^K` sets I. The first test costs `O((J+1)^K (Y′)^−.5)`. Both fit the stated estimate.

**Raw Schur bound.** Use Hughes (5.2)–(5.6), (7.1)–(7.2) unchanged. For the forward sum at `t′=(z′,G′,E′,λ′)` the variables are the omitted primes `a_i` of G′, a free prime `b_i` in each band outside I, an excited `b_i∈E′` at each `i∈I` (`|E′|≤B_*`), and the position z. Write `a=∏a_i, b=∏b_i, P=Da=∏G′`. In the raw term

    j=det(z′,z)=D(a−b)=P−D b,     z=j w_{z′}+h z′,
    h+j r_{z′}∈[1/16,16]                                            (4)

with the real lift of the ratio corresponding to `w_{z′}`. At each excited `q=b_i` the line `[z]_q=λ′_q` fixes h modulo q or is impossible: `j≡P≠0 mod q` by disjointness of G′ and E′, and `w_{z′},z′` form a basis modulo q. The class uses only the source and q, independently of D, the other excited primes and `T_f`.

For `I≠∅` fix nonexceptional free primes as in (3). Suppose two successful excited tuples agree on a set C as in (3), with common product H there. The primes at C are distinct, so CRT on the fixed classes gives `h₁≡h₂ mod H`, with `H>exp(|C|W)`. Now `j₁−j₂=−H T_f (D Z₁−D′ Z₂)`. Subtracting (4) and dividing by H gives a distance `<16/H<16 exp(−|C| W)`, contradicting (3) unless `D Z₁=D′ Z₂`. Unique factorization separates D (from G′) and `Z₁` (from the disjoint E′). Hence the omission and the entire excited tuple agree. In particular projection to **any fixed** `k−⌊k/10⌋` excited positions is injective on the possible tuples with omissions. One such C suffices to bound the count by `∏_{i∈C}|E′∩P_i|≤B_*^{k−⌊k/10⌋}≤B_*^{.9k+1}`, each with at most 16 positions z by (4.2). This is the Singleton bound: with all C tested, different successful pairs differ in more than `⌊k/10⌋` excited coordinates. For `k<10` this simply makes the omission unique given the whole tuple.

The omission has weight `(J+1)^−K`, the free-prime measures `ν_i(q)=1/((q+1)V_i)` are bounded by the test measures, and each excited position costs `1/V_i≤3K`. On the exceptional free set allow every omission and all `B_*^k` tuples. Thus the raw forward Schur sum is `≤16` for empty I and otherwise at most

    16(3K)^k [ B_*^{k−⌊k/10⌋} (J+1)^−K + B_*^k f^−.25 ]
        ≤ exp(−.008 K log λ).                                       (5)

The bound increases with k, so take `k=K`. The first term has log at most `−.01 K log λ + 1.9 K log K + .40 log λ + O(K+log K)` by `.9·.40−.37=−.01`; `K→∞` and `log K=o(log λ)` absorb the losses. The second has log `−W/4+o(W)`. The backward sum has the same bound according to emptiness of S (Hughes's other sector index). In the dirty part at least one such saving occurs. This is the only use that formerly required the exponentially spaced bands in (4.3).

## 3. Determinant transfer with the new parameters

For `M,N′≥x^{1/6}`, `1≤|ν|≤U`, arbitrary 1-bounded α, β on `(M,2M]`, `(N′,2N′]`, β supported on integers free of prime factors through `exp(λ^.95)`, and arbitrary 1-bounded γ, use WIDE §2 (2) in the form

    ∑_{a∈𝒜,h≥1} χ(a) γ(h) ∑_{mk+ν=ah} α_m β_k ≪ x U^−100,           (6)

where `χ=(·/p)`, `𝒜` products of one prime per new band. For clarity we claim (6) only with the §4 application of β: a prime in the indicated dyad and a specified unit class modulo `≤4U³`, weighted by `χ(k) k^{−σ+iτ}`, `0≤σ≤1, |τ|≤x⁵`. We detail the uniformity ledger; the ingredients below refer to Hughes's equation numbers. The previous internal estimates are used through their proofs rather than their stated ranges. In particular `K²≫log U` here: no implicit `exp(O(K²))` can be absorbed as `U^o(1)`. The K-dependent combinatorial and normalization costs per application from Hughes §§5–8 are at most `exp(O(K log(Kλ)))` (sector counts, `V_i^−1`, omission and excitation counts); the larger path, state and moment products are accounted for separately below. Even `exp(O(K log λ))` is not charged to `U^o(1)`: only `exp(O(K log(3K)))` is, with larger factors retained against their specific savings.

**Model moment.** The register representation and line-basis lift in (5.1)–(5.6) are identities with the same normalization (Lemma 25), the sum of squared starting norms remains at most 1, and the number of sector pairs is `4^K=U^o(1)`. For the clean block in Lemma 26 the ordered-list isometry, block restriction to shared lines and reduced lattice (6.1) use only the first test. The additional cost of `Y′m(a)` there is at most `4(3K)^K=U^o(1)`. Thus the Fourier and equal-prime deletion bounds of WIDE §2.1 become at most

    U^o(1) [ T_arc^−1 log(2Y′)+(Y′)^−.1 log(2Y′)+K(1+T_arc³)/f ].

Indeed the harmonic measures have mass at most one, and forcing one prime costs `≤3K/f`. For dirty comparison terms the one-line argument at (6.1) in Lemma 27 costs `U^o(1) T_arc³` with no excited position in the indicated direction, and at most `U^o(1) B_*^K T_arc³ (f^−1+(Y′)^−.1)` with one or more. Here the prime chosen for the line restriction need not be largest: it is prime to D, the line is nonzero in the reduced coordinates, and its modulus exceeds f. Since `log(B_*^K)=o(log f)`, the geometric mean in (7.1) saves every fixed power of U on these comparison terms. For the dirty raw part (5) after a square root saves more than `U^1100` as a factor. Summing sectors gives the replacement for (4.5),

    M_R^{1/(2R)} ≤ U^−950,

also with an individual starting list as in (8.8) when retaining its squared norm before taking the root. This is an upper bound on the model moment, not a prime-cancellation assertion.

**Minor arcs.** Apply Cauchy in h on each dyad as in WIDE §2.2, targeting `Q_{Y′}≪x Y′ U^−210`. In (8.1) the raw determinant is `bmk−ars=ν(a−b)`; take `𝔐_ν={θ:−νθ∈𝔐₁}`. Shared-prime errors and zero determinant errors in the comparison are `≪x Y′ U^{O(1)}/f` as there (for the zero determinant also `1/Y′≪1/f`). Indeed the band primes exceed `|ν|`, `τ(a)τ(b)=4^K`, and the normalization `∏V_i^−2≤(3K)^{2K}` is `U^o(1)`; the comparison allows `O(1+|ν|)` choices of `rs` per `mk` and conversely. Likewise `∑|D(a,b)|≪xY′ U^{O(1)}`. The positions `(D b m,s),(D a r,k)` at nonzero determinant are primitive since a common prime would exceed `exp(λ^.95)` but divide the determinant divided by D, of size `≪U Y′`. Use the unimodular band values in (8.3); the endpoint sup bound is 1 and (8.4) costs `≪d₀Y′ x` by the exact factorial normalization.

For the proof of Lemma 32, the modified (8.5) was proved in §2. At the root `r′=−νr mod 1` is uniform in the model; the coordinate identities of Lemma 31, including the comparison term, are unchanged as every prime in the lists exceeds `|ν|`. The modification to (3) involves only `exp(o(λ))` integer multipliers of size `exp(o(λ))` even listing all the free tuples; the bad-free-mass cutoff changes value only where one of the underlying distance tests changes. Each path of length `2R` uses at most `K(J+1+2R)` primes, so the joint modulus in (8.9) has log `o(λ)`. Even counting independent lists, all positions in the enlarged box `|z|≪(1+|ν|)R d₀Y′` at each step, the absolute path costs including `C_*²` have log

    O( R K(J+1)(λ^.02+log(J+1)+log(3K)) + R log(U R d₀Y′) ) = o(λ).

Here `R K J λ^.02=λ^{.79+o(1)}`; no fixed-K estimate is used. On the allowed ratio intervals the derivative of `τ(w_z)/τ(z)` is `−ν/τ(z)²`. The position boundaries and the distance tests therefore have the same `exp(o(λ))` boundary and derivative bounds as in WIDE §2.2. In (8.8)–(8.9) cubes of side `x^−1/3600` cost `x^{−1/3600+o(1)}` relatively at boundaries, and Lemma 35 on the root box with both lengths `≥x^{1/6}` costs `x^{−1/600+1/1200+o(1)}` in total. Thus (8.6) retains `x^−1/4000` error. For (8.7) use the same single-edge proof with the bad measure of §2; (4.2) and the harmonic masses give the same cost as there up to `U^o(1)` factors, still negligible after any fixed powers of U.

As `R log U=o(λ)`, (8.10) follows with trace `≪d₀Y′ x U^{−1900 R}`. In (8.11) the slope intervals interact with `O(U)` others and have at most `O(d₀Y′)(O(λ))^{K(J+1)}` states each. Their count raised to `1/(2R)` is bounded since `log(d₀Y′)≤2λ^.39` and `KJ log λ=o(R)`. WIDE's trace Hölder argument gives `≪d₀Y′ x U^{1−950}`. Removing good-state restrictions and auxiliary draws as in (8.12) costs `O(K²(J+1)²/f)` for collisions and avoidance against the absolute sum, and the harmonic sum cancels `d₀` exactly; `O(λ)` dyads cost `U^o(1)`. Thus the difference from the major arcs is `≪xY′ U^−940`.

**Major arcs.** Use WIDE §§2.3,7 and CORREL §6 (5) and its central-integral split as in CUT §3. Here `V₁^−1` is not bounded uniformly and the band primes at X need not exceed `log p`; the cancellation below is on the large prime, not on a band. Only powers of U are lost in counting arcs, expanding the six rational residue factors and separating the real kernel: denominators `q≤U T_arc`, scaled widths `≪T_arc/|ν|`, and the transform in (8.13) decays as

    ≪_j U (1+|t′|/(x T_arc U²))^−j (1+|s′|/(T_arc U²))^−j

for fixed j. Thus the tails beyond `x T_arc U³,T_arc U³` use (8.14) and save arbitrary fixed powers of U. In the central range both Dirichlet-polynomial frequencies have absolute value `≤x²`. For each fixed A the normalized band polynomial `B_λ` of (8.13) exceeds `U^−A` only on a set of measure `exp(o(λ))`: raising it to `j=⌊log(x²)/log(4Y′)⌋`, the mean-value bound is

    ≪ x² U^{2Aj} (j!)^K (exp(O(K log(3K)))/Y′)^j.

Indeed the band coefficients before normalization by `Y′` and the bounded smooth cutoff cost at most `∏V_i^−1≤(3K)^K`, and each j-fold product has at most `(j!)^K` assignments by the disjoint bands. The log bound is `O(log(4Y′)+j(log U+K log λ))=o(λ)` since `log Y′≫λ^.01`; the same argument applies to the conjugate copy. On this exception the large-prime polynomial `N_β` saves `x^.015` as a factor uniformly, by the GRH estimate of CORREL §6 after projection by the specified class characters and the arc character. The product modulus off p is `≤4U⁴ T_arc<p`, and `L≤x^.0011` (including `Y=X`), so the normalized bound `≪(N′)^−1/4 (L+λ)² λ^{O(1)}` suffices even at Perron height `2x⁵`. The companion factor `M_α^{(s₀)}` is trivially `O(1/s₀)` on multiples of `s₀`, so on the exception the integral of `|B_λ M_α^{(s₀)} N_β|²` is `≪s₀^−2 x^{−.03+o(1)}` by the measure bound and `|B_λ|≤x^o(1)`. Off the exception the band saving and (8.14) give `≪s₀^−1 U^{O(1)−2A}`. Apply this split separately for the other copy, then Cauchy in frequency as in CORREL §6; this gives WIDE §7's central mean-square saving with factor `1/s₀`, sufficient after the rational expansions and the `s₀,s′₀` sums as in WIDE §2.3. Hence the major arcs save any fixed U power. The dyads after Cauchy give (6).

## 4. Relative exceptional count on the launch progression

Restore §1 notation, in particular `P,D,B,S,T`, retaining §2's bands and using `W₀` for a weight, not the band floor W. Fix one of the classes `b≡v mod B` of Ω. Take `𝒮` to be those `s≤S` with `(4vs−1,P)=1`, losing relative `O(J₀/Z³⁰+J₀/S)=o(1)`. Write `n_s=4bs−1`; this is a unit at B. As in WIDE §3 with Boolean test 1, let `W₀(n)` be zero unless **exactly one** prime from each of the new bands divides n and that prime divides to exponent one; otherwise count its prime divisors in `Q=(Y^.18,Y^.19]`. Then `0≤W₀(n_s)≤6` and the independent mean

    m₀=(∑_{q∈Q}1/q) ∏_i [V_i ∏_{q∈P_i}(1−1/q)] ≥ exp(−K log K−O(K)) ≥ T^−.02.

This explicit loss matters: the bands are much thinner than in WIDE. The formula uses exact exponent one in the independent prime-power model.

For distinct `s,u∈𝒮`, the mean on the class of `χ(n_s)W₀(n_s)χ(n_u)W₀(n_u)` is `≪U^−20`. Indeed extract `k∈Q` from `n_s`, use `mk=u n_s`, `mk+(u−s)=s n_u=a h` with a the product of the band primes from `n_u`. The congruence `mk≡u(4sv−1) mod 4suB` splits k into classes, fixing a class of m and forcing `u|m`. As in WIDE §3 take the first band restrictions on `m/u` and `χ(m/u)` in α, the selected prime, class and `χ(k)` in β, and `s|h`, `χ(h/s)`, no band prime in `h/s`, and the Q-count there in γ (bounded by 6 on support). All the marked primes exceed `4suB`. The decomposition on the second side is unique on its support. Truncated Perron at half-integer endpoints and height `x⁴` costs `O(λ)` mass and `O(x^−2)` error per box as in CORREL §3. Here `x≍Ysu`, `log x=(1+o(1))l`, and both dyadic lengths exceed `x^{1/6}`; β is in the allowed class in §3. The dyads, classes, Perron and conversion to relative mass cost at most `U^10`, absorbed by (6).

The corresponding unsigned first and distinct-pair means are `m₀+O(U^−20)` and `m₀²+O(U^−20)`. In WIDE §3's inversion on the band hits take truncation `r=⌈100 log U⌉`. The independent total hit mass is bounded (sum of the V's bounded), so `(1+3^r)O(1)^r/r!` suffices. The two labels have distinct root classes at each tested prime; the error of replacing their joint law by independent copies and the band-square errors cost `O(1/f+Y^{−1+o(1)})` as there. Expand the two Q-counts separately: all term and rounding costs are as in WIDE with `Y^{.38+o(1)}` terms because `rW=o(l)`; the progression costs `O(B/Y)` per rounding and coefficients are `Y^o(1)`. These errors justify the transfer before any selection by sign.

The centered unsigned second moment and uncentered signed second moment for sums over 𝒮 are `O(S m₀)` since `W₀²≤6W₀` and `S² U^−20≪ S m₀`. Chebyshev at a quarter of the unsigned expectation leaves exceptional relative mass `O(1/(S m₀))≪T^−1.98`. Elsewhere the negative-sign weight is at least a quarter of that expectation and gives `≥T^1.9` distinct s.

## 5. Supply and transfer

Both uses fit the §1 box. The condition `w≤Z` gives `log U/w→∞` so that fixed log costs remain `U^o(1)`, and `O(l+Z)=O(T)` dyads in the harmonic E-test below. With `w≥10²⁴(log Z)³` we have `K, log U=λ^o(1)`, `K log λ≥10⁸ log U` and `K log K=o(log U)`. These checks apply in particular when `Z=t` even if `w²>t`. The stronger `w²≤Z` in the bank tradeoff ensures `T^.95≫l` for the diffuse deletion.

For completeness we give the precise interfaces for (1) and (2) with the changed parameters. Choose E as in PRIMITIVE §4 (6): the sum of `1/f′` over odd nonsquares `1<f′≤√(8YT²)` with `(r/f′)=1` for every prime `r|E` is `≤T^−10`. For `f′≤exp(5000 Z log Z)` the GRH test uses only these auxiliary conductors and costs at most `.51` per draw. At larger `f′` count by periods modulo `4E`, costing `O(2^−⌈100Z⌉)` per dyad with `O(l+Z)=O(T)` dyads. Choose `P,g₀` by fixed-AP PNT and pigeonhole among primes with `(2/r)=−1` as in CUT §2. All sizes for Ω follow as there, now `B=Y^o(1)`.

There are `≫Y/(P l)` split q and they are relatively equidistributed on units modulo P, and separately at the moduli through `8L³²` needed to test the launch prime r: the GRH log-weighted error `O(√(64Y/P)L²)` per class costs `≤Y^{−.466+o(1)}` relatively, by `L≤Y^.001`, and the twist survives at p. For the old-lock test as in DENSE §2 take split r with `r≡3 mod 8` and bounded `∑_{z|(r+1)/4, z prime}1/(z−1)`, of reciprocal mass `≫1`. All prime factors of P are smaller than r (`P<r` as an integer is **not** needed). On `m=Pq` require the class `−1 mod 4g₀` and one unit orientation of `p+4H²≡0 mod r` (at most one fails). Exclude `m≡−1 mod z` for each prime `z|(r+1)/4`; this is automatic at divisors of P. The remaining exclusions cost a bounded factor. Thus for each r the probability is `≫1/r`, and for distinct r the joint orientations cost `O(1/(rr′))`. By Cauchy a positive fraction have some r.

On **all** the split q, the roots `z/m` of `R₀²z²≡−4pg₀ mod m` have normalized discrepancy `≤exp(−10⁷ Z log Z)` off an `o(1)` fraction, by the CRT cosine argument of CUT §2. Indeed the multiplier is a unit and at frequencies through `exp(2·10⁷ Z log Z)` only `O(Z)=o(J₀)` prime factors of P divide the frequency. Thus the mean absolute Fourier coefficient on the split q is `≤(1+o(1))2^{−(J₀−o(J₀))/2}` by relative uniformity on units mod P. Use Erdős–Turán and Markov. This deletion is compatible with the positive fraction above. The normalized target length `≥1/(64R₀)` gives `≫2^J₀/R₀` roots `b=R₀z` per retained q, also `≪2^J₀/R₀` if we keep only q passing the discrepancy test. This gives (1); the upper bound there is from the size of `b²+4pg₀≪p`.

Exactly as in PRIMITIVE §5, except at relative cost `O(T^−8)` in Ω the symbol columns from E at the distinct prime divisors of each `n_s` span the hyperplane orthogonal to valuation parity. Each column has total sign `(r/n_s)=1` since `r|b`. Any extra annihilator gives a nonsquare `f′≤√(8YT²)` in the E-test dividing `n_s` (take the smaller of an extra squarefree divisor and its complement), costing `≤2/f′` on that class since `(n_s,B)=1`, `B√(8YT²)=o(Y)`. Sum over s. Thus at a negative sign `(−p/n_s)=1` gives `e|E` with `−4pe` a unit square at every prime and hence modulo `n_s`.

Use PRIMITIVE §1 with the K primes marked in §4. Indeed `K≥10⁵ log Z`, `W≥Z(log Z)³` eventually. On each class of Ω the exact exponent-one conditions at one prime `r_i` per band give independent uniform digits `n_s/r_i mod r_i` on the complete residue space. The switches in PRIMITIVE (2) are independent punctured grids for fixed local orientations; no control of their translate from unlisted primes is needed. Its exceptional cost `T^−300/∏r_i` per list and prescribed residue parameter sums since `∏ V_i≤1`. Rounding costs `Y^{−1+o(1)}` comparatively since all list products and their number are `Y^o(1)`. Union over `s≤S, e|E, M≤T`, and the translation parameter modulo M costs at most `T^{75}`; remove a further relative mass `O(T^−100)`. The interval condition `M n_s T^−8≤8Y T^−5<Y/T²` and `D²E|bs` give `a|D` and c of (2) with the specified primitivity. Together with §4 these deletions prove the stated `O(|Ω| T^−1.95)` bound.

For use 1, (1) leaves `≫|Ω|/L` distinct b after deletion since `T=L`. The distinct c count follows by the same thinning as PRIMITIVE §6, with `V₆=⌈10¹⁴ t(log t)²⌉, t₆=⌈10¹⁴ t log t⌉, H₀=Y^{1/V₆}`. The input lower bound on Y ensures `H₀→∞` and `l≫t(log t)²`. Thus the exceptions `A>Y^.1` or `ω(Q₆)>t₆` there for `n=A Q₆` cost `o(|Ω|/L)` even charging all s. For fixed `c,G₂`, primes above `H₀` dividing `c²+4pG₂` number `O(V₆ L/l)` with multiplicity. Counting `Q₆,s,G₂` costs `exp(O(t log t [log t+log(L/l)]))`: use the at most `t₆` distinct large prime factors and at most `2V₆` occurrences of any one. The second moment for `A≤Y^.1` costs `Y l^{O(1)}` by the lcm calculation there. Cauchy gives the asserted count, since `Y/l→∞` and `l^{O(1)}=exp(O(t))`.

For use 2 keep the launches passing the discrepancy test. If at least half the retained mass has multiplicity below `n_*`, there are `≫|Ω|/(l n_*)` distinct b there; the §4–5 deletions cost `o(|Ω|/(l n_*))`. Otherwise partition each high-multiplicity fibre into sets of `n_*` primes, discarding the remainder, and retain at least half its mass. The upper count per q proved above and (1) give exactly the claimed bank bounds. This argument makes no inference from the number of arrivals to actual payment.

## 6. What remains

The new scale is still far above X: `log Y=exp(10²⁴(log t)³)` at its lower end. The dirty bound tolerates comparable bands, but each marked label costs about `exp(K log K)` in probability. The present launch requires progression log-size `O(Z(log Z)²)` and the displayed minor-arc bound gains only order `K log l` in the exponent. Taking `Z=t`, `K≍t/log t` and `l=t^A` with fixed A would not close that ledger. Nor does use 1 link its last debt to use 2's b; they are different populations. A proposed alternative would need a single actual factor with the required square class or full class in the two free shift coordinates of [RESONANCE](RESONANCE.md) §4 (`49e340ed9`, separate branch; link resolves on integration), not just an activated sign as in [FORCE](../z132/FORCE.md). No new ES coverage is asserted.

## 7. A single high-multiplicity shift can be used repeatedly

Only the optional destination uses the larger bank threshold at X from §1 use 2. **This is not a conversion of §1's bank alternative into a long chain.** Its b is divisible by `4g₀`, at `λ=1000t` rather than the range below, and there is no sign span supplied. The source must be given separately. Without the destination one can stop at y.

Keep the same hard prime p as in §1 (so `p≡1 mod 4`), reset `L=log p, t=log L, X=L^1000, w=log log X` and use local notation throughout §§7–10, in particular `s,W,D,F,Q,J,N,I` (I as a number is a factor count, not the type). For the **source** take

    Y=exp λ,   2000t≤λ≤exp(w^3.1),
    Y<B≤2Y odd,     h=4g′ with g′=1 or 2,    v=B²,   a=hv,
    F=ph+v,        Q a set of I≥λ²⁰ distinct prime divisors of F
                   in (Y^.4,Y²].

The lower limit `2000t` is chosen to start at `X²` for comparison with SPLICE, not asserted necessary; it gives ample room for `s≤.005 t` in (9) and `Y^.4≥L^800` in §9. The upper limit eventually includes even the lower endpoint of §1 use 1, once `w^3.1≥10²⁴(log t)³`. Require that in the elementary two-group

    (ℤ/8)^× × ∏_{r|B, r prime} {±1},

where the vector of z consists of its residue and the symbols `(z/r)`, the vector of `−1` is in the span of the vectors of all prime factors of F through `Y²`. All these primes are odd units at B. By Hensel, a unit m has that vector iff `−m` is a unit square modulo `4a`. Equivalently [SPLICE](SPLICE.md) §7.1's odd-character veto (12) with this cutoff is absent; the assertion below needs just the displayed span. For example, at `Y=X²` take SPLICE §§1–3 (`bedad8ac1`) with its odd B and (1) there, no veto, and **add** `I≥λ²⁰` (not implied by its lower bound). Its Q-primes lie in `(L^1900,L^2001)⊂(Y^.4,Y²]`; its small primes dividing `P₀` are also below `Y²`. SPLICE (4) then gives the vector of `−1` as a product on this list. Here the displayed span itself suffices, without prescribed q-classes.

Let `I₀=min(I,⌊exp(t/2)⌋)`, `s=⌊.01 log I₀⌋`. For large p these give `I₀≥λ²⁰`, `s≫log I` since `I≪L/λ` by size. Given these data, there are squarefree divisors

    m_s | m_{s−1} | ... | m₁ | F,     D_i=F/m_i,  D_i | D_{i+1},
    −m_i a unit square mod 4a,        m_i=p^o(1),

and a strict chain of Type II (credit, minimum debt) pairs

    (D₀,W/D₀) → (G₁D₁,G₂) → (G₂D₂,G₃) → ... → (G_s D_s,y),
    G_{s+1}=y,       G_i=(m_i+G_{i+1}²)/(4a).                        (7)

Every debt here is `p^o(1)`. The first arrow credits even W; each next arrow credits even `D_i G_{i+1}`, not necessarily all previous credit. **After the m's are fixed**, y may be required to be in any reduced class modulo any `M≤Y^s` prime to `4a`, with

    Y^{3000s} < y ≤ Y^{2·10⁸ s}.

Given in addition one **destination** bank of §1 use 2 (letters `𝒜`, odd `P=X^o(1)`, coefficient g and debt b there), this same prescription is possible while appending

    (H,b),    4H−1=P ∏_{q∈S₁}q,    S₁⊆𝒜 odd,    y|H.                (8)

In fact `≫Y^{3000s}/(sλ)` distinct y work with one common H for each prescription. No factors of the two different shifts are pooled to obtain a divisor. The prefix uses the one shift F throughout; the product in (8) divides `b²+4pg`. We do not require any of the earlier denominators to remain fixed.

The growth in (7) is different from [PUSH](../z132/PUSH.md) §5: there the same m and same d can support many levels on an engineered factorization of `5p+1` by taking the debts themselves from d, and §§5.2–3 already pay by other divisors. We vary m in a nested family; none of the internal debts `G_{i+1}` has to divide `D_{i+1}`. We do not have a new supply theorem for p, nor a proof that these hypotheses ever occur outside known exits.

## 8. Divisors, ramified lifting and exact locks

**Increasing the size by a zero-sum.** The dimension of the displayed group in §7 is `d=2+ω(B)≤3λ` eventually. Fix a basis of the available span using at most d actual primes. These may lie outside Q or have higher exponent in F; each enters a divisor at most once. Set `N_s=⌈10⁹λ⌉`, `N_i=16^{s−i}N_s`. Choose `N_s` elements of Q outside the basis. Adjust their product by a subset of the basis to give the vector of `−1`; call the result `m_s`. For `i=s−1,...,1`, use fresh elements of Q not dividing `m_{i+1}`. Take a basis of their span, choose `N_i` elements outside this basis, and correct **to the identity** with its subset. Multiply `m_{i+1}` by this new product. There is room since `N₁≤I₀^{.08}` eventually (`16^s≤I₀^.028`, `λ≤I₀^.05`). Each m uses only `≤∑_{j≥i}(N_j+d)≤1.1N_i` primes. Thus

    Y^{.4N_i} ≤ m_i ≤ Y^{2.2N_i},    m_{i+1}²=o(m_i),
    Y^{4·10⁸s}=o(m_s),      Y^{2I₀}=p^o(1).                         (9)

The third estimate uses `s≤.005 t, λ≥2000t`. The divisors are squarefree even if F is not. Deliberate overlap **between** them does not violate squarefreeness at an individual step.

**A single progression of y.** Set `A=4a`. Start with any unit target `G₁ mod A`. Given a unit target `G_i mod A^i`, solve

    G_{i+1}² ≡ A G_i−m_i   mod A^{i+1}.

At every odd prime of A the right side is a nonzero square in the residue field and a unit root lifts. At two we have `16|A` and `−m_i≡1 mod 8`. Every odd number `1 mod 8` has a square root at all higher dyadic precisions: from a root mod `2^j`, `j≥3`, adding `2^{j−1}` toggles the next bit. Thus a unit choice is available at each stage. Fix one class of `y=G_{s+1} mod A^{s+1}`. Reconstruct the **integer values** backwards by (7); each division by A loses only one A-adic digit. The results are positive and units at A. Combine with the prescription mod M by CRT, at a total modulus `k_*≤(Y³)^{s+1} Y^s≤Y^{7s}`. Without (8) the y interval trivially contains representatives. Moreover for **any** of its representatives in that interval, (9) gives inductively

    G_{i+1}²=o(m_i),      m_i/A<G_i<2m_i/A,     G_{i+1}=o(G_i).

**Arithmetic.** At stage i write `m,D,G,z=m_i,D_i,G_i,G_{i+1}` respectively. Use

    x=G D v,    k=4x−p=(v+D z²)/h,     m k=p z²+4Gv²,
    coefficient G,    u=D z.

The identities follow from `4hvG=m+z²`, `mD=ph+v`. Hence k is direct, `3 mod 4`, `k=p^{1−o(1)}` with `x/k≤p^o(1)`; the strict upper bound follows from `z²=o(m)` and `Gv²=p^o(1)`. Since `(z,v)=1`, the gcd is D. Multiply `k|v+D z²` by `4GD` to obtain the Type II congruence. This verifies the pairs and the internal divisibility in (7) without an averaging argument.

**Lock without a coprimality assumption between layers.** Put `J=Gv²`. If a prime r divides z, it does not divide `4a` and

    v_r(J)=v_r(G)≤1,

because `m=4aG−z²` is squarefree. In particular overlap with m is harmless; a requirement `(z,m)=1` would make the simultaneous lifting argument incomplete. Consider any competitor at the same k, of either type, with `x=E c V`, coefficient E, gcd c, root `c u′`, debt `u′≤z`. Multiplying its congruence by V and using `p z²≡−4J (k)` gives

    I: k | z² V−4J c (u′)²,      II: k | V+c (u′)².

Equality to zero in I implies `D z²=4v E c² (u′)²` on multiplying by `Ec` and cancelling Gv, impossible as D and z are odd. Hence `V≥k/(2z²)` or `c≥k/(8J z²)` in I, and the same dichotomy holds in II since `V+c(u′)²≥k`. In the first range `Ec²≤(x/V)²≤p^o(1)`. The original I congruence is too small; in II multiply by `z²` to force `E c²(u′)² z²=J` by size, impossible by the valuations since `z>1`. In the second range `E V²≤(x/c)²≤p^o(1)`. Multiply the congruences above by `E V z²` and use `x z²≡−J (k)`. The dividends become

    I: E V² z⁴+4J² (u′)²,         II: E V² z²−J (u′)².

Both have absolute value `<k`, excluding I and forcing `z²|J(u′)²` in II, hence `z|u′`. All estimates are uniform over the chosen `s` stages by (9). This proves the claimed unrestricted minima. Neither uniqueness nor equality of all minimizing credits is needed: for instance, if `ℓ²|G` with ℓ prime, replacing `(G,u)` by `(G/ℓ²,ℓu)` keeps the congruence and, when `ℓ∤z`, gives gcd `ℓD`, the same debt z and credit `GD/ℓ`. We use the displayed minimizer.

## 9. Two ends of the nested chain

**Opening.** We need a debt exceeding `G₂`, not a launch prime splitting along an iterated polynomial. Use the unused Q-primes of `D₁`, excluding all primes in `m₁` (even if repeated in F) and all reserved basis primes. There are enough since `∑(N_i+d)=O(N₁)`. We detail the adjustment of CUT §1. Reserve one such prime `q_*`; use `⌈λ⁵⌉` blocks of `⌈1000 t⌉` others, and a disjoint initial group of `⌊I₀/4⌋` primes. This fits by `I₀≥λ²⁰`. Take primes r in `(L⁸⁰,2L⁸⁰]`, `r≡3 mod 4`, with `−p` square, `q_*` nonsquare, and `(r−1)/2` free of primes `≤λ⁵`. Their count is `≫L⁸⁰/(t log λ)`. Indeed in the class and sign projections with `j|r−1` for odd squarefree `j≤L`, the main term is the dyadic logarithmic integral divided by `8φ(j)` and the GRH error `O(L⁴²)`: the p and `q_*` twists remain ramified away from `4j` since `q_*>Y^.4≥L^800`, and the modulus log is `O(L)`. The dimension-one lower linear sieve at level L with densities `1/(z−1)` on odd primes z gives the count by Mertens since `t/log λ→∞`; the summed errors are negligible.

Each block has `N=2^⌈1000t⌉` distinct subset products. Two different products coincide at at most `O(λ)` of these r by the size of their difference (log `O(tλ)`). Hence the expected number of ordered collisions in a block is at most

    N+O(N² λ t log λ/L⁸⁰).

Support below `L⁸⁰/λ⁴` forces more than `N² λ⁴/L⁸⁰` collisions; thus for some r at least half the blocks have larger or equal support. Kneser as in CUT §1 shows that their joint product set has stabilizer of index at most two: any larger index exceeds `λ⁵`, and the sum over good blocks of the support lower bound minus `2 L⁸⁰/λ⁵` would exceed the group size. The extra choice of 1 or `q_*` covers both cosets. Multiply also by the initial group, so one such product W satisfies `4W²≡−p mod r`. All its primes are larger than r. Thus

    W|D₁,   Y^{.4⌊I₀/4⌋}≤W≤Y^{2I₀},    (W,(r+1)/4)=1.

Use the opening `k₀=(p+4W²)/r`, Type II with coefficient 1 and root W. It is integral, direct by (9), `3 mod 4`; `r x₀=p(r+1)/4+W²` gives `D₀=(x₀,W)=1`. CHARGE §3 (2) holds as `k₀=p^{1−o(1)}`, `x₀/k₀,W=p^o(1)`. The first debt W exceeds even `G₁` by (9), and divides the next credit as required.

**Destination.** Given the additional bank in (8) we need the unsifted pool proof of BACKBANK §§9–11 (`66e4948df`), not its literal fixed-C statement with L. Use there

    L_* = Y^s,    t_* = log L_*=sλ,     w_*=log t_*,    C=10,

instead of its L,t,w,C in the **pool calculation**, retaining the actual bank at X and modulus `k_*`. We specify why the changed scales are admissible. For all sufficiently large p, `log t_*≤2w^3.1`. Thus `n_*=⌈exp(w⁴)⌉` dominates every fixed power of `t_*`; `n_*≥exp(w_*^1.15)` as well, since `3.1·1.15<4`. The bank primes are distinct and larger than `t_*^10000` by a factor tending to infinity (`log q≥.9 log X`), with `log q=O(t_*)`, `log P=O(t_*)`. The log cutoff `log k_*≤7t_*` is adequate also for the GRH tests of the unsifted pool.

In detail, sample at most `2t_*^7` primes from the dyad at `t_*^10000`, and `⌈t_*^12⌉` distinct bank primes for the test against a near character chosen before the latter sample. The threshold `t_*^−1000` in BACKBANK (11) gives (12) there with probability `1−o(1)`. For a high local order `>t_*^100` the fibre in the other coordinates has size `≥2^{⌈t_*^12⌉−1}/exp(O(t_*^8))`; distinct integer products have log `O(t_*^13)`. Hence the collision bound in §10 there is unchanged. For smaller local orders every nonconstant monomial in the character weight has a bank prime with exponent `±1` above every order, so its Kummer and log-conductor bounds for (13) there apply with `t_*` (`log` radicand after reduction `O(j t_*^13)` at order j). The empty and nonempty support costs are therefore bounded as in the final display of that section. Consequently with probability `1−o(1)` the entire product of the pool primes is squarefree without a near character. It also avoids `2gP`, by a union bound using `log P=O(t_*)`.

Use `⌈4(C+3000)t_*/w_*⌉` blocks each of `⌈t_*³⌉` draws. The unsifted block mean-square test in BACKBANK §11 applies since `log k_*=O(t_*)`; in particular the sum of expected absolute products for all nonprincipal characters is `≤k_* (2/t_*)^{⌈4(C+3000)t_*/w_*⌉}=o(1)`. Pool primes may divide `k_*`, including factors of B or M: characters are extended by zero, and squarefreeness gives at most `O(t_*)` such draws in total, so the principal product is `≥1−O(t_*/⌈t_*³⌉)`. Thus (14) there gives `≫L_*^3000/t_*` choices of y in the required class, each a divisor of the same pool product R, in `(L_*^3000,L_*^{50000(C+3000)}]`, within §7's range. The sum of the absolute nonprincipal odd-subset transforms mod R is `≤2R exp(−n_* t_*^−1000/4)=o(1)` since `log R=O(t_*^4)`. This is the full group, so one product (8) equals `−1 mod R` and covers every chosen y. For this single H, the second lift of (2) with `m=4H−1` and `g₀=g` applies directly by the same calculation: `4g|m+1` by odd parity, `m|b²+4pg`, `log m=O(n_* log X)=o(L)` and `H≥y>b`. Thus the last minimum is b. This transfer does not use any §7 source factors as additional letters for the destination.

## 10. Reuse and the remaining inputs

The simple nested formula `y_i=G_{i+1}` cannot repeat m when `m≥(4a)²` at a direct level, since then `y_i>m/(4a)≥√m` but directness requires `p y_i²+4G_i v²<pm`. This explains the different sizes in (9); it is not an absolute non-reuse result. Even within that formula reuse below the threshold is possible. Take `g′=1`, `B=5`, `a=100`, `m=78791=400·197−9`. It is prime (trial division through 280), coprime to 840. At all sufficiently large primes `p≡1 mod 840`, `4p≡−25 mod m` (a reduced progression by CRT and Dirichlet), take the two debts 197 and 3. Their G's are 294 and 197 respectively. Both squares of the debts are below m, so the two levels are direct for large p. The §8 lock applies with constants in place of its subpower bounds; this verifies a strict whole transfer, not a chain of growing length. Not an example in §7's asymptotic Y-range.

A root condition on a supplied divisor in §7 is weaker than demanding that **this divisor** be `−1 mod 4a`; compare `78791≡−9 mod 400`. No separation is asserted after searching every divisor. Even if `−m_s` is a square locally at every prime of `4a`, the progression prescribed for y need not contain 1. No supply at every prescribed p of the repeated shift with the span, or forcing of a paid final label in (8), has been proved. The screens in §0 apply separately here: the opening r cannot split for `−p` at an odd unit square; (7) uses the coefficient 4 and does not address the extra parity condition for eight; primality enters the opening and lock; no restricted or integral solution follows. No averaging over p enters (7) or (8); the progression example tests only the height limitation. The long arrow count measures the value **if** enough distinct prime divisors coexist, not evidence that they do.

**Assessment, not a supply bound.** For a random integer of comparable size the independent divisibility model assigns mean `∑1/q≈log 5` to primes in `(Y^.4,Y²]`. Extrapolating a Poisson law to `I≥λ²⁰` gives probability `≤(e(log 5+o(1))/λ²⁰)^{λ²⁰}` per shift. In a unit window `j≤λ<j+1` enlarge the prime interval to `(exp(.4j),exp(2j+2)]`, still with mean `log 5+o(1)`. Even counting `O(exp j)` choices of `(B,g′)` without the sign condition predicts at most `exp(j−(20−o(1))j²⁰ log j)` expected sources. Summing from `j=⌊2000t⌋` gives `o(1)` in this model at a given p. This far-tail heuristic proves neither absence at any particular p nor impossibility of exceptional primes. No non-vacuity theorem is offered here.

For a **separate** lower-collision observation see [PINCH](PINCH.md) §§1–3 (`edb1d2c5c`): 43 observations under its own eligibility and exception tests suffice for **three** strict whole transfers via a different opening. This shorter chain neither requires nor supplies the §7 source, and does not append (8).
