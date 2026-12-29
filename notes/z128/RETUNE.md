# RETUNE — prescribed divisors at independently chosen levels

## §0

Result: At each sufficiently large hard prime a single-level lemma supplies an exact prescribed divisor `d=D≤B` of a root at `k≤p^{1/(4√e)+ε}`. Applying it independently at `≫_ε √(log p/log log p)` preset decreasing scales lets d grow by factors planted in the previous lift. A separate subsequence of at least `(n+1)/8` stages fixes G and one CRT-chosen root residue mod q, **not** the integer root.

Label: §§1–3 PROVED rel. Burgess and Mertens as in [LEAST §2](../z127/LEAST.md), Brun–Titchmarsh, quadratic reciprocity, PNT, Siegel–Walfisz and Linnik; elementary divisor counts and Bonferroni. No GRH; onset depends on ε, treated as ineffective here (Siegel–Walfisz). §4: (7) and the D=9 implication PROVED (elementary); otherwise Assessment.

Scope: Each stage accepts any D in range. Choosing it after factoring the old root adds no strength, and no usable factor of the unplanted part is guaranteed. The drop in (3) comes from shrinking the scale by `B^R`; the comparison covers only credit `Gd≤Z=B^{2C₀}`. At each stage `h≥k/B^{4C₀}`, with no improvement proved for `h/k`, and `h_n≥qB^{7C₀}`. The remaining square denominator is large and unlinked. In §4 the specified q-retaining switches only refactor `kQ′`; D=9 gives a sufficient cap-one test including known [CAP_ZERO §3](../z81/CAP_ZERO.md) packets, not supply. No improvement to capped ES, no funded root forced, no proof or disproof of ordinary ES.

Review: Cross-lab Opus, all ACCEPT-WITH-FIXES. At `75851eccb`, [A](../../data/z128/xreview/REVIEW_RETUNE_OPUS.md) `0f62f0608` and [B](../../data/z128/xreview/REVIEW_RETUNE_OPUSB.md) checked §§1–3 line by line and the original §4 algebra; [C](../../data/z128/xreview/REVIEW_RETUNE_OPUSC.md) `88b7d1fd1` checked the same deductions at careful-sketch level and compared PIVOT, REMDESC, BANK and LEAST. Independent toy checks: A both sign branches, ten chains and small credit minima; B 13,280 identities and a four-stage chain; C 19,080 lifts, both sign branches (surrogate large-ℓ sign) and negative control. [D](../../data/z128/xreview/REVIEW_RETUNE_OPUSD.md) `eb8499619` checked the §4 extension at `7fd677bff` only, including (7), the D=9 implication and 1,208 toy states. Not numerical checks of asymptotic ranges, independent proofs of cited inputs or checks of priority. Fixes applied below, not independently re-audited.

Triage: NULL for promotion (partial descent only)

STATUS delta: none

|Screen|Where|
|---|---|
|F1 odd squares|At an odd square N, `(k,N)=1` implies `(G,N)=1` for every divisor G of x. For odd G, `(G/k)=(N/G)=1` by reciprocity, incompatible with `(−N/k)=−1` in (1). No statement on scaling.|
|F2 numerator eight|The character calculation uses the square 4. Starting at D=1 keeps D and x odd (not true of arbitrary even initial D); no all-even transfer, no assertion for 8/131 or 8/241.|
|F3 composite zeros|The supply uses the prime character at p and Burgess. No strict-type implication at 4545.|
|F4 restricted primes|No witness on ★, the López line, `II₁`, or even full Type II is inferred. No conflict at 409, 2521 or 3361.|

There is no averaging over p. We use a growing search, not a bounded menu. The missing tied divisor is explicit in §4. [BANK §8](../z127/BANK.md) gives many starts at one level. Here there are many levels with designed Type II lifts, outside the level-sharing rules of [REMDESC §1](../z116/REMDESC.md). Its §17 already prescribes an odd paid part up to `p^{1/3−5θ/6−δ}` under its Type I hypotheses; we do not improve that size (`D≤p^{o(1)}` at maximum length). Our longer sequence of independent selections is **not** an improvement over [PIVOT §7](../z121/PIVOT.md), which constrains the move from the current state. Compare also [WILD2 §§7–11](../z122/WILD2.md) on designed gcd drops for different charges.

## 1. Cost and claims

Let p be a prime in the six Mordell classes, `x=(p+k)/4`, `k≡3 mod 4`, `0<k<p`. Use positive integers with

    G | x,       4G u² ≡ −p mod k,        d = gcd(u,x/G),      h = u/d.     (1)

We call `Gd` the credit, h the unpaid cofactor. This is not the floor remainder e of REMDESC. We allow all lifts. For `Z≥1` let `μ_Z(k)` be the least h in (1) with `Gd≤Z`, even allowing nonsquarefree G (minimum of the empty set = ∞). The lift with `h=1` is an actual payment. Indeed set

    Q′=(p+4G u²)/k,    C=(Q′+1)/4,    x=Gd a,     C=Gd b.

Here `k C=x+G u²`, `(k,Gd)=1`, `k b=a+d h²`. Thus

    4/p = 1/x + 1/(p C) + h²/(p G a b).                              (2)

In our construction `(h,x)=1`, `h<p`, so `(h,b)=1` and `h²` is the **reduced** numerator of the third term. In particular even its prime support is absent from both paid slots. This is not a linked capped packet as in `STATUS.md` §1B. When (1) pays and `u|x/G`, (2) gives Type II directly, with no bound on `u/k` required.

Fix `0<ε<.01`. Write `θ=1/(4√e)` (Euler's e), `L=log p`.

**Theorem.** There are absolute constants `R>C₀>1` such that the following holds for large p. Take

    √(L log L) ≤ W ≤ ε L/(8R),        B=exp(W),         Z=B^{2C₀}.

There are an odd squarefree F, `F≤B^{C₀}`, a prime `q>B`, and `n≫_ε L/W` successive transitions, with these rules:

* At stage i, `0≤i≤n`, give **any** positive integer `D=D_i≤B`, not necessarily odd or coprime to F. One obtains a level `k_i≤p^{θ+ε}` divisible by q with (1), `G_i|F`, `F D|x_i`, **`d_i=D`**, and `(h_i,x_i)=1`. For each G that occurs one may preassign either of its two root residues modulo q to use throughout. We may start with `D_0=1` or a supplied credit, e.g. a selected divisor `≤B` of a donor's `x/G`. Neither a long primorial at the original x nor the same G is required.
* Before taking this output one may ask for `m=m_i` equal to 1 or a product of one or two distinct primes in `[W,2W]` coprime to FD. Then the part of `h_i` on primes through `2W` is **exactly m**. More generally one may request any odd `m≤B` prime to FD, then `h_i=m v` with v coprime to m and free of primes through `2W`.
* After seeing the output, for `i<n` choose **any** `r_i>1` dividing `h_i` such that `D_{i+1}=D_i r_i≤B`. Then the next stage works, with a new request m allowed. In particular `k_{i+1}≡k_i mod 4q F D_i`, `D_i r_i|u_{i+1},x_{i+1}/G_{i+1}`, and `r_i` disappears completely from the debt. The full earlier reserve `F D_i` still divides `x_{i+1}`. This is not a claim that the numerical G remains the same.
* Uniformly over these choices,

      max(k_{i+1}, u_{i+1}, h_{i+1}) ≤ μ_Z(k_i)/B,      μ_Z(k_n) ≥ B.     (3)

  This rules out a decrease obtained merely by inflating an earlier lift: the old minimum includes every coefficient and lift of credit `≤Z=B^{2C₀}`, forgetting the required factors of h. It says nothing about unrestricted credit. The next level is itself much smaller and the endpoint can be obtained directly without any earlier stage.

For an always available path start at 1. At each stage before the last request two fresh primes as above and pay either or both next. There are enough: with the n below we have `2n log(2W)<W/2` and `2n+ω(F;[W,2W])<π(2W)−π(W)`, since F has at most three prime factors. Thus at least n distinct primes planted in the lifts move from wholly unpaid to fully paid, with no reappearance. Take `m_n=1` if desired. Large other choices of r are allowed but may exhaust the reserve bound early. The smallest W gives the length in §0. At the opposite endpoint a **power-sized** factor of one debt can be carried across: choose e.g. a prime `B/3<m<B/2` outside F at `D_0=1`, and move to `D_1=m`.

The first congruence also gives a compact start by the argument of [BANK §8](../z127/BANK.md), centering the same root up to sign and taking the floor there (`G k²=o(p)`). Going to the marked lift at that level is free preparation, **not** counted as a decrease from the centered start. In fact all displayed lifts are still small enough for the positive floor construction: `G u²=o(p)` and `G k u=o(p)` by the bounds below, so `j=⌊(x/G+u²)/(ku)⌋` gives `V=jk−u>u` and `0≤(x/G−uV)/k<u`.

## 2. A supply with one scale free

Take an effective Linnik exponent `H≥2`, `A=6H`, `C₀=100H²`, `R=10C₀`. For all p in question we will fix F and a prime `B<q≤p^{θ+ε/4}` once for all stages. For **each**

    B^R ≤ T ≤ p^{ε/2},       D,m as above,

there are `≫ T/L²` distinct levels

    qT ≤ k ≤ qT B^{C₀},      q | k,    k squarefree with ≤4 prime factors,  (4)
    FD | x,       (x/(FD),2m)=1,

admitting (1)'s root congruence for some `G|F`. The choices need not be simultaneous across different D,m. In both cases prescribe

    k ≡ −p+4F D c  mod 8F D m,                                         (5)

where c is odd and nonzero modulo each prime of m and the displayed residue is also nonzero there. At most two classes at each odd prime are forbidden. This is a reduced class, and gives the divisibility and coprimality in (4). In particular `x` is odd for odd D.

Write ℓ for the least quadratic nonresidue at p, a prime `>7`. For any odd prime `f|F`, `(f/k)=(−k/f)=(p/f)`. First suppose `ℓ≤B^A`. Take `F=5·7·ℓ`. Use fixed-AP PNT to fix a prime `B^{C₀}<q≤2B^{C₀}` with the signs of `5,7` at q equal to `(−,+)`; this lies in the claimed range. For each of `≫T/log T` primes `T<s≤2T` with signs `(+,−)` use Linnik to get a prime t such that `k=q s t` satisfies (5). Indeed `8FDm≤280B^{6H+2}` by `F=35ℓ` in this branch, so q,s exceed the modulus and `t≪B^{H(6H+2)}≤B^{C₀/2}` for large p. Thus `t<q<s` and the largest prime s distinguishes the levels. In sign coordinates at q,s,t, the sign vectors of 5 and 7 are independent and have positive product; ℓ has negative product. Thus a divisor G of F matches `−p` in all three coordinates, giving the root by CRT. This proves (4) in this case.

Now suppose `ℓ>B^A`. Choose a prime q satisfying

    ℓ≤q≤p^{θ+ε/4},     (q/p)=−1,      (f/q)=−1

for some prime `13≤f≤(log L)^2`. Indeed the reciprocal mass with just `(q/p)=−1` in the range is `≫_ε 1` by the smooth-number argument of [LEAST §2](../z127/LEAST.md): apply Burgess through `p^{1/4+ξ}` with `1<(1/4+ξ)/(θ+ε/4)<√e`, then delete multiples of larger primes by Mertens. Before choosing f discard q with `(f/q)=+1` at every prime in that f range. Modulo 4 times their product these occupy a proportion `2^{-J}` of the unit classes, J the number of such primes. The modulus is `exp(O((log L)^2))`, less than the square root of the bottom scale `B^A`. Brun–Titchmarsh summed over dyads bounds the discarded reciprocal mass by `O(2^{-J} log L)=o(1)`. This leaves an eligible q.

Put `F=5·7·f`. Let the column of a prime s denote the three signs of `5,7,f` at s in additive `𝔽₂³` notation. The q column is fixed and nonzero. We want two more independent columns, without needing any distribution theorem for `(s/p)` at these scales. Take representatives of the three nonzero classes modulo the span of the q column. For each representative there are `≫√T/log T` primes `√T<s≤2√T` with that column. Indeed prescribe `s≡1 mod 4` and the three Legendre signs by CRT, and use Siegel–Walfisz since `4F≪(log L)^2`. In each pool keep a majority sign of `(s/p)`; two pools have matching signs. Take `s₁,s₂` from those two pools. Then the three columns of `q,s₁,s₂` are independent, and `(s₁s₂/p)=1`.

Use Linnik to get a prime t with `k=q s₁ s₂ t` satisfying (5). The first three primes are distinct by the columns and exceed the modulus `8FDm≤280(log L)²B²`, and `t≪(8F D m)^H≤B^{4H}<ℓ`, below all three. Hence `(p/k)=−1`, so `(−p/k)=1`. Every divisor of F has Jacobi +1 at k since its primes are below ℓ. Thus the divisor G matching `−p` at the first three primes automatically matches at t too. This gives (4), since a level has at most `4!` orderings. In particular the free pair need not lie below ℓ, which allows the whole range of T.

## 3. Paying, and the guard against inflated lifts

At each scale discard **all** levels with `μ_Z(k)< qT/B^{3C₀}`. For each `Gd≤Z`, the common prime gives `q|p+4Gd²h²`, leaving at most two classes of h modulo q (none if `q|Gd`). Thus there are `O(T/B^{3C₀})` possible positive h below that threshold. For each, k must divide the nonzero integer `p+4Gd²h²`. This has logarithm `O(L)` throughout these ranges, hence only `O(L⁴)` squarefree divisors with at most four primes. The discard is

    ≪ Z(1+log Z) (T/B^{3C₀}) L⁴ = o(T/L²).

Select any remaining k and its G. To make the exact payment choose `v>0` in a root class

    4G(Dm v)² ≡ −p mod k,        (v,m x ∏_{l≤2W} l)=1                 (6)

(product over primes). The class exists since `D m` is a unit modulo k; by CRT we can require `D m v mod q` to be the preassigned root for G. A lift `v≤k exp(O((log L)²))` suffices. Here are details so no assumption on a least prime in this particular progression is needed. Primes of the forbidden product dividing k already miss v; each of the others forbids one class of the lift index. Their number is `O(L)` by size, the reciprocal sum `≤log L+O(1)` even using all integers through the number of primes plus one. Thus the Euler product of surviving fractions is `≫L^{-2}`. Truncate inclusion–exclusion at odd order just above `100 log L`. The tail of the main terms is bounded by the exponential series tail at argument `log L+O(1)`, hence `o(L^{-2})`. The accumulated rounding error is `exp(O((log L)²))` by CRT, absorbed on an interval of that form with a sufficiently large constant. The lower Bonferroni bound proves (6).

Now set `h=m v`, `u=D h`. As `(m,x)=1`, (6) gives `d=D` exactly, the asserted small-prime part of h, and (2) in lowest terms on its last summand. In total

    qT/B^{3C₀} ≤ μ_Z(k) ≤ h ≤ u ≤ qT B^{2C₀},       Gd≤Z.

Use `n=⌊ε L/(4R W)⌋`, `T_i=B^{R(n+1−i)}`, `0≤i≤n`. Since `T_0≤p^{3ε/8}` and `B^{C₀}≤p^{ε/80}`, the scales fit (4) and all levels are in `[qB^R,q p^{ε/2}]`, with `q≥ℓ` in the large-ℓ branch. The scale ratio `B^R` gives (3) because `R≥5C₀+1`, and `μ_Z(k_n)≥qB^{R−3C₀}=qB^{7C₀}`. In particular `B^{−4C₀}≤h_i/k_i≤B^{2C₀}` throughout; there is no corresponding decay estimate for the ratio. This proves the theorem.

**Constant G and one common residue (separate, not online).** Choose n distinct primes `a₁,…,a_n` in `[W,2W]` outside F. Use `D_i=a₁⋯a_i`, `m_i=D_n/D_i`, so even before selection every u is divisible by the same `D_n`. Each old level can go directly to any later level, paying `D_j/D_i | h_i`. Select a subsequence of at least `(n+1)/8` stages with the same G, using `τ(F)≤8`. For the length claim take `W=√(L log L)` so n tends to infinity. Write J for the last selected index and `P=D_J`. After selecting the subsequence, redo (6) on these same levels with `m_i=P/D_i`: this divides the old request so the needed coprimality still holds. Now **each** retained state has

    u_i=P v_i,    v_i≡v_* mod q,     gcd(P,x_i/G)=D_i,     h_i=(P/D_i) v_i,

where `v_*` is one of the two root residues for G divided by P modulo q. Choosing this sign by CRT is free. The old and new lifts differ by a multiple of `qP`, but are otherwise fresh choices: the integer root is not retained. The level changes by a multiple of `4q F D_i` and the entire planted P is paid by the end. Even the rough factors `v_i` decrease by at least B at each step since `u_i=P v_i` and (3) holds. The remaining `v_J=h_J` still exceeds B.

## 4. Last step (Assessment and elementary criterion)

**Assessment.** Independent supply at any `D≤B` does not force any of the unplanted factors to be paid. At the end (3) still leaves large unpaid factors, not another reservoir of smaller guaranteed levels. A large-credit payment would solve ES; the guard does not exclude it. Full generation or many starts do not establish it ([BANK §§6,8](../z127/BANK.md), [CAP_ZERO §3](../z81/CAP_ZERO.md)).

Keeping the exact `G,u` for full payment would require a divisor `k′` of `p+4G u²` in `−p mod 4G u`, or equivalently the complementary divisor in `−1 mod 4G u`. That also requires a solution denominator divisible by every marker ever paid. One test is to **release D** and pay the whole remaining h instead. This could widen the search for full payment only outside the q-retaining regime below. For instance at a clean `m=1` end, with `h>B`, look for `G′` and `1≤w≤B` prime to p with

    Q″ | p+4G′ h² w²,       Q″ ≡ −1 mod 4G′ h.

This gives `k′=(p+4G′ h² w²)/Q″ ≡−p mod 4G′ h`, hence a new root `h w` with unpaid part dividing w. Here we may drop `k′<p` from (1): the algebra in (2) only needs `p∤k′`, automatic for `p∤G′w`. At `w=1` this is exactly the Type II divisor test with prescribed root h and `G′h|x′`: a restatement of the missing tied-modulus event ([FRONTIER §3 B2](../../FRONTIER.md)), not a weaker target or a proposed STATUS TARGET. Even variable w would give a decrease below the guaranteed endpoint range, but the new credit is at least `G′h≥h`, above Z at the constructed endpoint.

**Anchored criterion (PROVED, elementary).** Requiring `q|k′ Q″` and `G′≤F B`, existence in the preceding variable-w test is equivalent to the following single switch on the *old* product:

    some Q″ | k Q′ = p+4G D² h²   satisfies   Q″ ≡ −1 mod 4G h.          (7)

Indeed q is odd and `q∤h` since `q|k`, `q∤p` and `4G u²≡−p mod q`. Cancelling `4h²` gives `G′w²≡G D² mod q`. Both sides are positive and at most `F B³<q`: in the first branch `F B³≤35B^{6H+3}<B^{C₀}<q`, in the second `F B³≤35(log L)²B³<B^{6H}<ℓ≤q`. Thus they are equal; squarefreeness of G gives `G′=G j²`, `jw=D`, proving necessity. Conversely (7) permits `G′=G`, `w=D`. The old Q′ itself cannot work, since `Q′+1=4G D b` with `(h,G D b)=1` and h odd.

In particular `w|D`. The new lift pays in full iff `G′h w=G j D h` divides x′, equivalently `Q″≡−1 mod 4G j D h`. The weakest choice is `j=1`, exactly `Q″≡−1 mod 4G u` for the original `G,u`. Thus under these restrictions releasing D buys nothing for full payment; (7) only guarantees a residual divisor of D.

**Single-level variant (PROVED, elementary).** Take a fresh `D=9` start in §1, independently of any chain. Strengthen (7) to `Q″≡−1 mod 12G h`. Then `3h|x′/G`, so with the same `u=9h` the remaining cofactor divides 3 and both paid slots are multiples of 3. This is why we use 9: starting with `D=3` and paying only h would not force linkage at 3. If the remaining cofactor is 3 then `d′=3h`, `3∤a′` by the gcd and `3∤b′` by `k′b′=a′+27h`. Also `3∤G` by the choices of F. The third term of (2) is therefore `1/z` with `den z=3²`; `r=3` and `rad r | y=p C′`, giving cap ≤1 in the [STATUS §1B](../../STATUS.md) sense.

**Assessment.** This includes known root-3 packets, with no novelty asserted. [Review D](../../data/z128/xreview/REVIEW_RETUNE_OPUSD.md) reproduced the [CAP_ZERO §3 Proposition S](../z81/CAP_ZERO.md) example at `p=2521`, `k′=11`, `(x′,y,z)=(633,826620774,1305878/9)`; that same x′ admits **no** integral completion there. We have no supply of (7) or of the unrestricted test, even varying the anchor and terminal data. The argument moves k *before* learning the rough part of its root, not after. Neither the short-lift window nor the rich BANK level is assumed universal.
