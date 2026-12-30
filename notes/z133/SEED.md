# SEED — many simultaneous marks by coding the dirty tuples

## §0

Result: Two strict whole-debt decreases among unrestricted minima at every sufficiently large hard prime, down to the scale `Y=exp(exp(10²⁴(log t)³))`, `t=log log p`; see §1 for the debts at this scale. Also, at `X=(log p)^1000`, either two strict decreases or [KIT](../z132/KIT.md) §1-type banks with threshold `n=⌈exp((log log X)^4)⌉` and a changed tag count. The new determinant step is §§2–3: the dirty Schur bound needs a code, **not uniqueness**, on the excited positions. All bands can have comparable prime heights.

Label: CONDITIONAL on Dirichlet GRH (external Lean check reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; deduction not formalized), the correctness of the internal Hughes adaptations as specified in §§2–4, and the inputs listed here. In particular use Hughes [arXiv:2612.15815v1](https://arxiv.org/abs/2612.15815), *Two-point Chowla and multiplicative functions at shifted primes*, §§4–9 **through proofs**, not his Theorem 24 or 28 with new parameters. PDF hash and local text pointer: [WIDE](../z131/WIDE.md) §0. Use WIDE §§1–3,7, [CORREL](../z131/CORREL.md) §§2–4,6, [PRIMITIVE](../z131/PRIMITIVE.md) §§1,4–6, [CUT](../z132/CUT.md) §§2–4, [DENSE](../z131/DENSE.md) §2, [CHARGE](../z129/CHARGE.md) §3 at `64dabdfcc`, and their applicable inputs (including PNT, GRH prime-character estimate, Mertens, reciprocity, CRT and Hensel, Dirichlet polynomial mean value, Borel–Carathéodory, truncated Perron, Erdős–Turán and elementary moments). No adoption of an external formalization, effective onset, or priority claim. Conditional even for the application at X; no Hughes input for the launch alone.

Scope: At a prescribed prime; improves PRIMITIVE's double-exponential scale parameter `10²⁰√t log t` asymptotically. Not polylogarithmic in p, not an iteration at previously given levels. The X dichotomy is not a proof of two drops at X unconditionally on its alternatives. The bank size parameter is much larger than KIT's, still `o((log p)^ε)` for every fixed ε. No density or payment at a last divisor and no ES conclusion.

Review: none.

Triage: NULL (partial descent and an analytic input).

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

    X≤Y≤p^.05,   l=log Y,  w=log l,    w²≤Z≤t,   w≥10²⁴(log Z)³,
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

1. Take `Z=t`, `exp(exp(10²⁴(log t)³))≤Y≤p^.05` (the stated `w²≤Z` restriction can be dropped here as explained in §5). There are `≫|Ω|/L` distinct b giving two strict drops, and at least `Y exp(−O(t log t [log t+log(L/l)]))` distinct c, including when a common subinterval of the indicated length is required. There is no need to identify the high-multiplicity incidences. At the lower endpoint `log Y=exp(10²⁴(log t)³)` exceeds every fixed power of t and is below `exp(t^δ)` for every fixed δ>0.
2. Take `Y=X, Z=w⁴`, writing `w=log log X`. With `n_*=⌈exp(w⁴)⌉`, either `≫|Ω|/(l n_*)` distinct b have two strict drops, or there are banks as in KIT §1 with this new size `n_*` and the P above. Each at a single b consists of `n_*` distinct q in `(32X/P,64X/P]` with `Pq|b²+4pg₀, Pq≡−1 mod 4g₀`; each such pair allows the first arrow. At a given b the banks are disjoint. With `N` the number of primes of the dyad and `D₀=C 2^J₀/R₀` for an absolute C, no q is in more than `D₀` banks and the total bank cardinality is `≫N D₀`. At least `≫|Ω|/L` distinct b in this case have a bank. The alternative concerns the **actual** incidence weights, not the distribution of B-values in a fresh progression.

## 2. Replacement for the spaced dirty estimate

Here and in §3 notation follows WIDE §2 and Hughes §§4–8 locally. Put `x=MN′`, `λ=log x=(1+o(1))l` (not a line label). Take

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

For fixed G the bad measure in `r′` is `≪f^−1/3` as in Hughes (8.5). Indeed fix I and the free tuple. For each C there are at most `(J+1)^{2K} exp(4(k−|C|)W)` tests with exceptional measure at most `200 exp(−|C|W)` each, since the nonzero multiplier is integral. Thus even summing over C the cost is `≤exp(−.5 k W+o(W))`; for `k=1` it is `≤exp(−W+o(W))`. Uniformly this is `≤f^{−1+o(1)}`. Average over the free tuple, apply Markov at `f^−.25` and sum over I. The first test costs `O((J+1)^K (Y′)^−.5)`. Both fit the stated estimate.

**Raw Schur bound.** Use Hughes (5.2)–(5.6), (7.1)–(7.2) unchanged. For the forward sum at `t′=(z′,G′,E′,λ′)` the variables are the omitted primes `a_i` of G′, a free prime `b_i` in each band outside I, an excited `b_i∈E′` at each `i∈I` (`|E′|≤B_*`), and the position z. Write `a=∏a_i, b=∏b_i, P=Da=∏G′`. In the raw term

    j=det(z′,z)=D(a−b)=P−D b,     z=j w_{z′}+h z′,
    h+j r_{z′}∈[1/16,16]                                            (4)

with the real lift of the ratio corresponding to `w_{z′}`. At each excited `r=b_i` the line `[z]_r=λ′_r` fixes h modulo r or is impossible, since `j≡P≠0 mod r`. This fixing uses only the source and r, not the other choices.

For `I≠∅` fix nonexceptional free primes as in (3). Suppose two successful excited tuples agree on a set C as in (3), with common product H there. By (4) their h's agree modulo H, while the two j's differ by `±H T_f (D Z₁−D′ Z₂)`. Subtracting (4) and dividing by H gives a distance `≤16/H≤16 exp(−|C| W)`, contradicting (3) unless `D Z₁=D′ Z₂`. Unique factorization separates D (from G′) and `Z₁` (from the disjoint E′). Hence the omission and the entire excited tuple agree. In particular projection to **any fixed** `k−⌊k/10⌋` excited positions is injective on the possible tuples with omissions. There are at most `B_*^{.9k+1}` choices, each with at most 16 positions z by (4.2). This projection is the code bound.

The omission has weight `(J+1)^−K`, the free-prime measures `ν_i(q)=1/((q+1)V_i)` are bounded by the test measures, and each excited position costs `1/V_i≤3K`. On the exceptional free set allow every omission and all `B_*^k` tuples. Thus the raw forward Schur sum is `O(1)` for empty I and otherwise at most

    16(3K)^K [ B_*^{.9K+1} (J+1)^−K + B_*^K f^−.25 ]
        ≤ exp(−.008 K log λ).                                       (5)

Here `.9·.40−.37=−.01`, and `K→∞`. The backward sum has the same bound according to emptiness of S (Hughes's other sector index). In the dirty part at least one such saving occurs. This is the only use that formerly required the exponentially spaced bands in (4.3).

## 3. Determinant transfer with the new parameters

For `M,N′≥x^{1/6}`, `1≤|ν|≤U`, arbitrary 1-bounded α, β on `(M,2M]`, `(N′,2N′]`, β supported on integers free of prime factors through `exp(λ^.95)`, and arbitrary 1-bounded γ, use WIDE §2 (2) in the form

    ∑_{a∈𝒜,h≥1} χ(a) γ(h) ∑_{mk+ν=ah} α_m β_k ≪ x U^−100,           (6)

where `χ=(·/p)`, `𝒜` products of one prime per new band. For clarity we claim (6) only with the §4 application of β: a prime in the indicated dyad and a specified unit class modulo `≤4U³`, weighted by `χ(k) k^{−σ+iτ}`, `0≤σ≤1, |τ|≤x⁵`. We detail the uniformity ledger; the ingredients below refer to Hughes's equation numbers. The previous internal estimates are used through their proofs rather than their stated ranges.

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

**Major arcs.** Use WIDE §§2.3,7 and CORREL §6 as in CUT §3. Only powers of U are lost in counting arcs, expanding the six rational residue factors and separating the real kernel: denominators `q≤U T_arc`, scaled widths `≪T_arc/|ν|`, and the transform in (8.13) decays as

    ≪_j U (1+|t′|/(x T_arc U²))^−j (1+|s′|/(T_arc U²))^−j

for fixed j. Thus the tails beyond `x T_arc U³,T_arc U³` use (8.14) and save arbitrary fixed powers of U. In the central range both Dirichlet-polynomial frequencies have absolute value `≤x²`. For each fixed A the normalized band polynomial `B_λ` of (8.13) exceeds `U^−A` only on a set of measure `exp(o(λ))`: raising it to `j=⌊log(x²)/log(4Y′)⌋`, the mean-value bound is

    ≪ x² U^{2Aj} (j!)^K (exp(O(K log(3K)))/Y′)^j.

Indeed each j-fold product has at most `(j!)^K` assignments by the disjoint bands. The log bound is `O(log(4Y′)+j(log U+K log λ))=o(λ)` since `log Y′≫λ^.01`; the same argument applies to the conjugate copy. On this exception the large-prime polynomial `N_β` saves `x^.015` as a factor uniformly, by the GRH estimate of CORREL §6 after projection by the specified class characters and the arc character. The product modulus off p is `≤4U⁴ T_arc<p`, and `L≤x^.0011` (including `Y=X`), so the normalized bound `≪(N′)^−1/4 (L+λ)² λ^{O(1)}` suffices even at Perron height `2x⁵`. The companion factor `M_α^{(s₀)}` is trivially `O(1/s₀)` on multiples of `s₀`; outside the exception use the band saving with (8.14). This gives WIDE §7's central mean-square saving with factor `1/s₀` and likewise for the other copy, sufficient after the rational expansions and the `s₀,s′₀` sums as in WIDE §2.3. Hence the major arcs save any fixed U power. The dyads after Cauchy give (6).

## 4. Relative exceptional count on the launch progression

Fix one of the classes `b≡v mod B` of Ω. Take `𝒮` to be those `s≤S` with `(4vs−1,P)=1`, losing relative `O(J₀/Z³⁰+J₀/S)=o(1)`. Write `n_s=4bs−1`; this is a unit at B. As in WIDE §3 with Boolean test 1, let `W₀(n)` be zero unless **exactly one** prime from each of the new bands divides n and that prime divides to exponent one; otherwise count its prime divisors in `Q=(Y^.18,Y^.19]`. Then `0≤W₀(n_s)≤6` and the independent mean

    m₀=(∑_{q∈Q}1/q) ∏_i [V_i ∏_{q∈P_i}(1−1/q)] ≥ exp(−K log K−O(K)) ≥ T^−.02.

This explicit loss matters: the bands are much thinner than in WIDE. The formula uses exact exponent one in the independent prime-power model.

For distinct `s,u∈𝒮`, the mean on the class of `χ(n_s)W₀(n_s)χ(n_u)W₀(n_u)` is `≪U^−20`. Indeed extract `k∈Q` from `n_s`, use `mk=u n_s`, `mk+(u−s)=s n_u=a h` with a the product of the band primes from `n_u`. The congruence `mk≡u(4sv−1) mod 4suB` splits k into classes, fixing a class of m and forcing `u|m`. As in WIDE §3 take the first band restrictions on `m/u` and `χ(m/u)` in α, the selected prime, class and `χ(k)` in β, and `s|h`, `χ(h/s)`, no band prime in `h/s`, and the Q-count there in γ (bounded by 6 on support). All the marked primes exceed `4suB`. The decomposition on the second side is unique on its support. Truncated Perron at half-integer endpoints and height `x⁴` costs `O(λ)` mass and `O(x^−2)` error per box as in CORREL §3. Here `x≍Ysu`, `log x=(1+o(1))l`, and both dyadic lengths exceed `x^{1/6}`; β is in the allowed class in §3. The dyads, classes, Perron and conversion to relative mass cost at most `U^10`, absorbed by (6).

The corresponding unsigned first and distinct-pair means are `m₀+O(U^−20)` and `m₀²+O(U^−20)`. In WIDE §3's inversion on the band hits take truncation `r=⌈100 log U⌉`. The independent total hit mass is bounded (sum of the V's bounded), so `(1+3^r)O(1)^r/r!` suffices. The two labels have distinct root classes at each tested prime; the error of replacing their joint law by independent copies and the band-square errors cost `O(1/f+Y^{−1+o(1)})` as there. Expand the two Q-counts separately: all term and rounding costs are as in WIDE with `Y^{.38+o(1)}` terms because `rW=o(l)`; the progression costs `O(B/Y)` per rounding and coefficients are `Y^o(1)`. These errors justify the transfer before any selection by sign.

The centered unsigned second moment and uncentered signed second moment for sums over 𝒮 are `O(S m₀)` since `W₀²≤6W₀` and `S² U^−20≪ S m₀`. Chebyshev at a quarter of the unsigned expectation leaves exceptional relative mass `O(1/(S m₀))≪T^−1.98`. Elsewhere the negative-sign weight is at least a quarter of that expectation and gives `≥T^1.9` distinct s.

## 5. Supply and transfer

For the second use of §1 all parameters already meet the displayed conditions. For the first use we may drop `w²≤Z` in §§1–4 whenever `Z=t` and `w≤t`, with the following checks. The stronger lower bound on K from `Z=t` retains `K→∞`, `K log λ≥10⁸ log U`, `K log K=o(log U)`; `log U≫w` with ratio tending to infinity so all fixed log costs remain `U^o(1)`. Still `K, log U=λ^o(1)` by `w≥10²⁴(log t)³`, and there are `O(l+Z)=O(T)` dyads in the harmonic E-test below. These are all uses of the order of w and Z besides the explicit checks here. Thus we can and do use the same construction at every scale in the first use, including if PRIMITIVE's original scale condition also holds.

For completeness we give the precise interfaces for (1) and (2) with the changed parameters. Choose E as in PRIMITIVE §4 (6): the sum of `1/f′` over odd nonsquares `1<f′≤√(8YT²)` with `(r/f′)=1` for every prime `r|E` is `≤T^−10`. For `f′≤exp(5000 Z log Z)` the GRH test uses only these auxiliary conductors and costs at most `.51` per draw. At larger `f′` count by periods modulo `4E`, costing `O(2^−⌈100Z⌉)` per dyad with `O(l+Z)=O(T)` dyads. Choose `P,g₀` by fixed-AP PNT and pigeonhole among primes with `(2/r)=−1` as in CUT §2. All sizes for Ω follow as there, now `B=Y^o(1)`.

There are `≫Y/(P l)` split q and they are relatively equidistributed on units modulo P, and separately at the moduli through `8L³²` needed to test the launch prime r: the GRH log-weighted error `O(√(64Y/P)L²)` per class costs `≤Y^{−.466+o(1)}` relatively, by `L≤Y^.001`, and the twist survives at p. For the old-lock test as in DENSE §2 take split r with `r≡3 mod 8` and bounded `∑_{z|(r+1)/4, z prime}1/(z−1)`, of reciprocal mass `≫1`. All prime factors of P are smaller than r (`P<r` as an integer is **not** needed). On `m=Pq` require the class `−1 mod 4g₀` and one unit orientation of `p+4H²≡0 mod r` (at most one fails). Exclude `m≡−1 mod z` for each prime `z|(r+1)/4`; this is automatic at divisors of P. The remaining exclusions cost a bounded factor. Thus for each r the probability is `≫1/r`, and for distinct r the joint orientations cost `O(1/(rr′))`. By Cauchy a positive fraction have some r.

On **all** the split q, the roots `z/m` of `R₀²z²≡−4pg₀ mod m` have normalized discrepancy `≤exp(−10⁷ Z log Z)` off an `o(1)` fraction, by the CRT cosine argument of CUT §2. Indeed the multiplier is a unit and at frequencies through `exp(2·10⁷ Z log Z)` only `O(Z)=o(J₀)` prime factors of P divide the frequency. Thus the mean absolute Fourier coefficient on the split q is `≤(1+o(1))2^{−(J₀−o(J₀))/2}` by relative uniformity on units mod P. Use Erdős–Turán and Markov. This deletion is compatible with the positive fraction above. The normalized target length `≥1/(64R₀)` gives `≫2^J₀/R₀` roots `b=R₀z` per retained q, also `≪2^J₀/R₀` if we keep only q passing the discrepancy test. This gives (1); the upper bound there is from the size of `b²+4pg₀≪p`.

Exactly as in PRIMITIVE §5, except at relative cost `O(T^−8)` in Ω the symbol columns from E at the distinct prime divisors of each `n_s` span the hyperplane orthogonal to valuation parity. Each column has total sign `(r/n_s)=1` since `r|b`. Any extra annihilator gives a nonsquare `f′≤√(8YT²)` in the E-test dividing `n_s` (take the smaller of an extra squarefree divisor and its complement), costing `≤2/f′` on that class since `(n_s,B)=1`, `B√(8YT²)=o(Y)`. Sum over s. Thus at a negative sign `(−p/n_s)=1` gives `e|E` with `−4pe` a unit square at every prime and hence modulo `n_s`.

Use PRIMITIVE §1 with the K primes marked in §4. Indeed `K≥10⁵ log Z`, `W≥Z(log Z)³` eventually. On each class of Ω the exact exponent-one conditions at one prime `r_i` per band give independent uniform digits `n_s/r_i mod r_i` on the complete residue space. The switches in PRIMITIVE (2) are independent punctured grids for fixed local orientations; no control of their translate from unlisted primes is needed. Its exceptional cost `T^−300/∏r_i` per list and prescribed residue parameter sums since `∏ V_i≤1`. Rounding costs `Y^{−1+o(1)}` comparatively since all list products and their number are `Y^o(1)`. Union over `s≤S, e|E, M≤T`, and the translation parameter modulo M costs at most `T^{75}`; remove a further relative mass `O(T^−100)`. The interval condition `M n_s T^−8≤8Y T^−5<Y/T²` and `D²E|bs` give `a|D` and c of (2) with the specified primitivity. Together with §4 these deletions prove the stated `O(|Ω| T^−1.95)` bound.

For use 1, (1) leaves `≫|Ω|/L` distinct b after deletion since `T=L`. The distinct c count follows by the same thinning as PRIMITIVE §6, with `V₆=⌈10¹⁴ t(log t)²⌉, t₆=⌈10¹⁴ t log t⌉, H₀=Y^{1/V₆}`. The input lower bound on Y ensures `H₀→∞` and `l≫t(log t)²`. Thus the exceptions `A>Y^.1` or `ω(Q₆)>t₆` there for `n=A Q₆` cost `o(|Ω|/L)` even charging all s. For fixed `c,G₂`, primes above `H₀` dividing `c²+4pG₂` number `O(V₆ L/l)` with multiplicity. Counting `Q₆,s,G₂` costs `exp(O(t log t [log t+log(L/l)]))`: use the at most `t₆` distinct large prime factors and at most `2V₆` occurrences of any one. The second moment for `A≤Y^.1` costs `Y l^{O(1)}` by the lcm calculation there. Cauchy gives the asserted count, since `Y/l→∞` and `l^{O(1)}=exp(O(t))`.

For use 2 keep the launches passing the discrepancy test. If at least half the retained mass has multiplicity below `n_*`, there are `≫|Ω|/(l n_*)` distinct b there; the §4–5 deletions cost `o(|Ω|/(l n_*))`. Otherwise partition each high-multiplicity fibre into sets of `n_*` primes, discarding the remainder, and retain at least half its mass. The upper count per q proved above and (1) give exactly the claimed bank bounds. This argument makes no inference from the number of arrivals to actual payment.

## 6. What remains

The new scale is still far above X: `log Y=exp(10²⁴(log t)³)` at its lower end. The dirty bound tolerates comparable bands, but each marked label costs about `exp(K log K)` in probability. The present launch requires progression log-size `O(Z(log Z)²)` and the displayed minor-arc bound gains only order `K log l` in the exponent. Taking `Z=t`, `K≍t/log t` and `l=t^A` with fixed A would not close that ledger. Nor does use 1 link its last debt to use 2's b; they are different populations. A proposed alternative would need a single actual factor with the required square class or full class in the two free shift coordinates of [RESONANCE](RESONANCE.md) §4 (`49e340ed9`), not just an activated sign as in [FORCE](../z132/FORCE.md). No new ES coverage is asserted.
