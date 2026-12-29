# RETUNE — paying selected factors of the old root at a new level

## §0

Result: At each sufficiently large hard prime, one can make `≫_ε √(log p/log log p)` successive changes of level, keeping the paid divisor d of the root and funding another **actual factor of the current unpaid cofactor** on each change. Each new cost beats even the old minimum with bounded credit, by a factor `≥exp(√(log p log log p))`. All levels are `≤p^{1/(4√e)+ε}`. In a separate same-length version, G and the exact root modulo one common large prime of all levels stay fixed (§3).

Label: PROVED rel. Burgess and Mertens as in [LEAST §2](../z127/LEAST.md), Brun–Titchmarsh, quadratic reciprocity, PNT, Siegel–Walfisz and Linnik. No GRH. No effective onset asserted.

Scope: An online partial descent at fixed p. Credits are divisors, not subgroup elements. The drops use successively smaller ranges and the guaranteed next factors use designed lifts. The **unlinked** square denominator remaining at the end is large; no improvement to capped ES, no funded root forced, no proof or disproof of ordinary ES.

Review: none

Triage: NULL for promotion (partial descent only)

STATUS delta: none

|Screen|Where|
|---|---|
|F1 odd squares|At an odd square input N with unit window, every odd `G|x` has `(G/k)=(N/G)=1` by reciprocity, incompatible with `(−N/k)=−1` in (1). No statement on scaling.|
|F2 numerator eight|The character calculation uses the square 4. We can keep x odd throughout; no all-even transfer, no assertion for 8/131 or 8/241.|
|F3 composite zeros|The supply uses the prime character at p and Burgess. No strict-type implication at 4545.|
|F4 restricted primes|No witness on ★, the López line, `II₁`, or even full Type II is inferred. No conflict at 409, 2521 or 3361.|

There is no averaging over p. We use a growing search, not a bounded menu. The missing tied divisor is explicit in §4. Compare [BANK §8](../z127/BANK.md) (many starts at one level), [REMDESC §§1,17,19,22](../z116/REMDESC.md) (level-sharing moves, a prescribed part for I and compact starts for II) and [WILD2 §§7–11](../z122/WILD2.md) (designed gcd drops for a different pair of charges). Here the next input can be chosen **after factoring the current root**, the paid divisor grows by divisibility, and an all-lift lower bound at bounded credit guards against obtaining a drop just by inflating an earlier root.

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

* At stage i, `0≤i≤n`, give **any** integer `D=D_i≤B`. One obtains a level `k_i≤p^{θ+ε}` divisible by q with (1), `G_i|F`, `F D|x_i`, **`d_i=D`**, and `(h_i,x_i)=1`. For each G that occurs one may preassign either of its two root residues modulo q to use throughout. We may start with `D_0=1` or a supplied credit, e.g. a selected divisor `≤B` of a donor's `x/G`. Neither a long primorial at the original x nor the same G is required.
* Before taking this output one may ask for `m=m_i` equal to 1 or a product of one or two distinct primes in `[W,2W]` coprime to FD. Then the part of `h_i` on primes through `2W` is **exactly m**. More generally one may request any odd `m≤B` prime to FD, then `h_i=m v` with v coprime to m and free of primes through `2W`.
* After seeing the output, for `i<n` choose **any** `r_i>1` dividing `h_i` such that `D_{i+1}=D_i r_i≤B`. Then the next stage works, with a new request m allowed. In particular `k_{i+1}≡k_i mod 4q F D_i`, `D_i r_i|u_{i+1},x_{i+1}/G_{i+1}`, and `r_i` disappears completely from the debt. The full earlier reserve `F D_i` still divides `x_{i+1}`. This is not a claim that the numerical G remains the same.
* Uniformly over these choices,

      max(k_{i+1}, u_{i+1}, h_{i+1}) ≤ μ_Z(k_i)/B,      μ_Z(k_n) ≥ B.     (3)

  Thus the decreases are not just in the chosen lifts. At each old level one can first optimize over **every** coefficient and lift of credit ≤Z, forgetting even the required factors of h, and still not match the next cost. There is no lower bound for unrestricted credit.

For an always available path start at 1. At each stage before the last request two fresh primes as above and pay either or both next. There are enough: with the n below we have `2n log(2W)<W/2` and `2n+ω(F;[W,2W])<π(2W)−π(W)`, since F has at most three prime factors. Thus at least n distinct primes move from wholly unpaid to fully paid, with no reappearance. Take `m_n=1` if desired. Large other choices of r are allowed but may exhaust the reserve bound early. The smallest W gives the length in §0. At the opposite endpoint a **power-sized** factor of one debt can be carried across: choose e.g. a prime `B/3<m<B/2` outside F at `D_0=1`, and move to `D_1=m`.

The first congruence also gives a compact start by the argument of [BANK §8](../z127/BANK.md), centering the same root up to sign and taking the floor there (`G k²=o(p)`). Going to the marked lift at that level is free preparation, **not** counted as a decrease from the centered start. In fact all displayed lifts are still small enough for the positive floor construction: `G u²=o(p)` and `G k u=o(p)` by the bounds below, so `j=⌊(x/G+u²)/(ku)⌋` gives `v=jk−u>u` and `0≤(x/G−uv)/k<u`.

## 2. A supply with one scale free

Take an effective Linnik exponent `H≥2`, `A=6H`, `C₀=100H²`, `R=10C₀`. For all p in question we will fix F and a prime `B<q≤p^{θ+ε/4}` once for all stages. For **each**

    B^R ≤ T ≤ p^{ε/2},       D,m as above,

there are `≫ T/L²` distinct levels

    qT ≤ k ≤ qT B^{C₀},      q | k,    k squarefree with ≤4 prime factors,  (4)
    FD | x,       (x/(FD),2m)=1,

admitting (1)'s root congruence for some `G|F`. The choices need not be simultaneous across different D,m. In both cases prescribe

    k ≡ −p+4F D c  mod 8F D m,                                         (5)

where c is odd and nonzero modulo each prime of m and the displayed residue is also nonzero there. At most two classes at each odd prime are forbidden. This is a reduced class, and gives the divisibility and coprimality in (4). In particular `x` is odd for odd D.

Write ℓ for the least quadratic nonresidue at p, a prime `>7`. For any odd prime `b|F`, `(b/k)=(−k/b)=(p/b)`. First suppose `ℓ≤B^A`. Take `F=5·7·ℓ`. Use fixed-AP PNT to fix a prime `B^{C₀}<q≤2B^{C₀}` with the signs of `5,7` at q equal to `(−,+)`; this lies in the claimed range. For each of `≫T/log T` primes `T<s≤2T` with signs `(+,−)` use Linnik to get a prime t such that `k=q s t` satisfies (5). Indeed q,s exceed the modulus, and `t≪(8F D m)^H≤B^{C₀/2}` for large p, so `t<q<s`. In sign coordinates at q,s,t, the sign vectors of 5 and 7 are independent and have positive product; ℓ has negative product. Thus a divisor G of F matches `−p` in all three coordinates, giving the root by CRT. This proves (4) in this case.

Now suppose `ℓ>B^A`. Choose a prime q satisfying

    ℓ≤q≤p^{θ+ε/4},     (q/p)=−1,      (b/q)=−1

for some prime `13≤b≤(log L)^2`. Indeed the reciprocal mass with just `(q/p)=−1` in the range is `≫_ε 1` by the smooth-number argument of [LEAST §2](../z127/LEAST.md): apply Burgess through `p^{1/4+ξ}` with `1<(1/4+ξ)/(θ+ε/4)<√e`, then delete multiples of larger primes by Mertens. Before choosing b discard q with `(b/q)=+1` at every prime in that b range. Modulo 4 times their product these occupy a proportion `2^{-J}` of the unit classes, J the number of such primes. The modulus is `exp(O((log L)^2))`, less than the square root of the bottom scale `B^A`. Brun–Titchmarsh summed over dyads bounds the discarded reciprocal mass by `O(2^{-J} log L)=o(1)`. This leaves an eligible q.

Put `F=5·7·b`. Let the column of a prime s denote the three signs of `5,7,b` at s in additive `𝔽₂³` notation. The q column is fixed and nonzero. We want two more independent columns, without needing any distribution theorem for `(s/p)` at these scales. Take representatives of the three nonzero classes modulo the span of the q column. For each representative there are `≫√T/log T` primes `√T<s≤2√T` with that column. Indeed prescribe `s≡1 mod 4` and the three Legendre signs by CRT, and use Siegel–Walfisz since `4F≪(log L)^2`. In each pool keep a majority sign of `(s/p)`; two pools have matching signs. Take `s₁,s₂` from those two pools. Then the three columns of `q,s₁,s₂` are independent, and `(s₁s₂/p)=1`.

Use Linnik to get a prime t with `k=q s₁ s₂ t` satisfying (5). The first three primes are distinct by the columns and exceed the modulus, and `t≪(8F D m)^H≤B^{4H}<ℓ`, below all three. Hence `(p/k)=−1`, so `(−p/k)=1`. Every divisor of F has Jacobi +1 at k since its primes are below ℓ. Thus the divisor G matching `−p` at the first three primes automatically matches at t too. This gives (4), since a level has at most `4!` orderings. In particular the free pair need not lie below ℓ, which allows the whole range of T.

## 3. Paying, and the guard against inflated lifts

At each scale discard **all** levels with `μ_Z(k)< qT/B^{3C₀}`. For each `Gd≤Z`, the common prime gives `q|p+4Gd²h²`, leaving at most two classes of h modulo q (none if `q|Gd`). Thus there are `O(T/B^{3C₀})` possible positive h below that threshold. For each, k must divide the nonzero integer `p+4Gd²h²`. This has logarithm `O(L)` throughout these ranges, hence only `O(L⁴)` squarefree divisors with at most four primes. The discard is

    ≪ Z(1+log Z) (T/B^{3C₀}) L⁴ = o(T/L²).

Select any remaining k and its G. To make the exact payment choose `v>0` in a root class

    4G(Dm v)² ≡ −p mod k,        (v,m x ∏_{l≤2W} l)=1                 (6)

(product over primes). The class exists since `D m` is a unit modulo k; by CRT we can require `D m v mod q` to be the preassigned root for G. A lift `v≤k exp(O((log L)²))` suffices. Here are details so no assumption on a least prime in this particular progression is needed. Primes of the forbidden product dividing k already miss v; each of the others forbids one class of the lift index. Their number is `O(L)` by size, the reciprocal sum `≤log L+O(1)` even using all integers through the number of primes plus one. Thus the Euler product of surviving fractions is `≫L^{-2}`. Truncate inclusion–exclusion at odd order just above `100 log L`. The tail of the main terms is bounded by the exponential series tail at argument `log L+O(1)`, hence `o(L^{-2})`. The accumulated rounding error is `exp(O((log L)²))` by CRT, absorbed on an interval of that form with a sufficiently large constant. The lower Bonferroni bound proves (6).

Now set `h=m v`, `u=D h`. As `(m,x)=1`, (6) gives `d=D` exactly, the asserted small-prime part of h, and (2) in lowest terms on its last summand. In total

    qT/B^{3C₀} ≤ μ_Z(k) ≤ h ≤ u ≤ qT B^{2C₀},       Gd≤Z.

Use `n=⌊ε L/(4R W)⌋`, `T_i=B^{R(n+1−i)}`, `0≤i≤n`. All scales fit (4) for large p. Consecutive scales differ by `B^R`, giving (3) and the asserted heights. This proves the theorem.

**Constant G and exact retention (separate, not online).** Choose n distinct primes `b₁,…,b_n` in `[W,2W]` outside F. Use `D_i=b₁⋯b_i`, `m_i=D_n/D_i`, so even before selection every u is divisible by the same `D_n`. Each old level can go directly to any later level, paying `D_j/D_i | h_i`. Select a subsequence of at least `(n+1)/8` stages with the same G, using `τ(F)≤8`. For the length claim take `W=√(L log L)` so n tends to infinity. Write J for the last selected index and `P=D_J`. Redo (6) on these same levels with `m_i=P/D_i`: this divides the old request so the needed coprimality still holds. Now **each** retained state has

    u_i=P v_i,    v_i≡v_* mod q,     gcd(P,x_i/G)=D_i,     h_i=(P/D_i) v_i,

where `v_*` is the fixed root for G divided by P modulo q. Thus on every step the exact old and new lifts differ by a multiple of `qP`, the level changes by a multiple of `4q F D_i`, and the entire reserved P is paid by the end, not just its radical left in the generated group. Even the rough factors `v_i` decrease by at least B at each step since `u_i=P v_i` and (3) holds. The remaining `v_J=h_J` still exceeds B.

## 4. Last step (Assessment and elementary criterion)

The proof can retune after **any** incoming factorization, even to pay a prescribed `D≤B` unrelated to the previous levels. This is also its weakness. The guaranteed small factors can be put in by the lift, and the numerical saving spends a fresh interval of levels each time. At the end (3) still leaves large unpaid factors, not another reservoir of smaller guaranteed levels. The guard deliberately does not protect against a large-credit payment: such a payment at one of these k would solve ES. Full generation or many starts cannot supply it ([BANK §§6,8](../z127/BANK.md), [CAP_ZERO §3](../z81/CAP_ZERO.md)).

Keeping the exact `G,u` for full payment would require a divisor `k′` of `p+4G u²` in `−p mod 4G u`, or equivalently the complementary divisor in `−1 mod 4G u`. That also requires a solution denominator divisible by every marker ever paid. A better next test is to **release D** and pay the whole remaining h instead. For instance at a clean `m=1` end, with `h>B`, look for `G′` and `1≤w≤B` prime to p with

    Q″ | p+4G′ h² w²,       Q″ ≡ −1 mod 4G′ h.

This gives `k′=(p+4G′ h² w²)/Q″ ≡−p mod 4G′ h`, hence a new root `h w` with unpaid part dividing w. Here we may drop `k′<p` from (1): the algebra in (2) only needs `p∤k′`, automatic for `p∤G′w`. It pays directly at `w=1`, and even variable w would give a decrease below the guaranteed endpoint range.

**If retaining q in either factor** and `G′≤F B`, the preceding test is equivalent to the following single switch on the *old* product:

    some Q″ | k Q′ = p+4G D² h²   satisfies   Q″ ≡ −1 mod 4G h.          (7)

Indeed `q|k′ Q″` requires `G′ w²≡G D² mod q`. Both sides are below q since `F B³<q` in each branch. Thus they are equal; squarefreeness of G gives `G′=G j²`, `jw=D`, proving necessity. Conversely (7) permits `G′=G`, `w=D`. The old Q′ itself cannot work, since `Q′+1=4G D b` with `(h,G D b)=1`. Thus even before full payment it matters which divisors of the exact root product occur. In particular with `D=9` (allowed on its own by §1) strengthening (7) to `−1 mod 12G h` already gives cap at most one: `3h|x′/G`, so with the same `u=9h` the remaining cofactor divides 3 and both paid slots are multiples of 3. In (2) if that cofactor is 3 then `3∤a b` in the new state, and `3∤G` by the choices of F, giving reduced square denominator 9.

We have no supply of (7) or of the unrestricted test, even varying the anchor and terminal data. The argument moves k *before* learning the rough part of its root, not after. Neither the short-lift window nor the rich BANK level is assumed universal.
