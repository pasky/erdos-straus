# TWIST — inheritance on the original BIT progressions

## §0

Result: At fixed sufficiently large hard p, keep z129 BIT's original Ω and its order of supply. For each of the first `⌊L^.0001⌋` multipliers a favorable bit allows the next exact minimum debt in **any** prescribed class of modulus `≤L^.0001`. In particular it can enter a rescaled HEIR bank.

Label: PROVED relative to Dirichlet GRH (external Lean check reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed; deductions not formalized), GRH prime-character bounds, PNT, Mertens, CRT, Hensel, Erdős–Turán, [BIT](../z129/BIT.md) §§1–2, [SIGN](../z129/SIGN.md) §§1–4 and [CHARGE](../z129/CHARGE.md) §3 at `17a4f6ec8` including their inputs; §4 also [HEIR](HEIR.md) §§2–3 at `bdaa9c043`. No effective onset.

Scope: A deletion negligible relative to BIT's lower bound, **not** every arrival. No proof of the required sign, the two-shift estimate, or ES. These are noncompact-method transfers at selected levels, not descent of a minimum over levels.

Review: none.

Triage: NULL for STATUS (conditional-use inheritance).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No negative unit bit or BIT split t of class 3 mod 4.|
|F2 numerator eight|Uses the square 4 and signs at `4bs−1`; no extra even factor or prediction at 131,241.|
|F3 composites|Primality in BIT and the gcd calculation; no prediction at 4545.|
|F4 restricted|Not an integral solution, let alone ★, López or II₁ at 409,2521,3361.|

All sampling is auxiliary at fixed p. Even near squares, the final tied divisor would still be needed. The large counts below are of partial payments only.

## 1. Statement

Use [BIT](../z129/BIT.md) §1 literally, with `L=log p`, `w=log L`, `X=p^.05`, `J=⌊L/(4000w)⌋`, `A=⌊J/10000⌋`, `B=lcm(1,...,A)³` and any admissible P of that note. Thus

    Ω={X<b<2X : B|b, b²≡−4p mod P}.

The arrivals of interest have already passed through unrestricted direct minima with `(credit,debt)=(1,H),(H,b)`, `H>8X`. At a direct `k≡3 mod 4`, `0<k<p`, `x=(p+k)/4`, minimize over positive `G|x, u`, `k|T+4Gu²` for `T=1,p`; credit is `Gd` and debt `u/d`, `d=(u,x/G)`.

**Theorem.** Outside `o(|Ω|/w)` b, simultaneously for `1≤s≤L^.0001`, put `n=4bs−1`. If `(n/p)=−1`, then for **each** `1≤M≤L^.0001` and residue v mod M, at least `exp(.5 π(A))` distinct integers

    Y<c<2Y,   c≡v mod M,    Y=X L^(−.0001)

are attained as unrestricted minimum debts, with an exhibiting Type II lift (`T=p`) of credit exactly bs and complementary label `(p+4Gu²)/k=n`. Conversely a negative sign is necessary even for any II lift at this label by SIGN §4. In particular this equivalence holds at `≫|Ω|/w` actual arrivals by BIT §2. Unlike HEIR's launch, we do not thin Ω to make the n contain banks of primes.

## 2. A small part of the actual label

Retain BIT §2's simultaneous sign-rank deletion. For each s outside a further negligible exceptional set of b, we can choose `j₀=⌊.03w⌋` primes in

    (L², exp(L^.06)]

occurring to exponent exactly one in n; denote their product by F. Also `ω(n)≤L^.3`.

Here are the tail details. The probability over Ω of `d|n` for any d coprime to `sPB` is `1/d+O(PB/X)` by the individual CRT classes. Omit primes of P from the interval; they cost `o(1)` in reciprocal mass, and primes of Bs are already absent. The remaining primes have reciprocal sum `μ=(.06+o(1))w` by Mertens. For Z the number dividing n, expand `2^(−Z)` by inclusion-exclusion with weights `1/2` truncated above at the next even order after `10w` (Bonferroni, or independently retain each prime with probability half). There are `p^o(1)` terms, so the CRT error is negligible. The independent-model truncation differs from the product by at most `(μ/2)^r/r!` for the first omitted order r. Thus

    Pr(Z<j₀) ≤ 2^j₀ E 2^(−Z) ≤ L^(−.03+.03 log 2+o(1)).

The square-divisibility loss is `O(L^(−2))+p^(−.045+o(1))` by the same count. For ω, primes dividing `sPB` cannot divide n by BIT's exclusions, those above `p^.01` number O(1), and the rest have expected count `O(w)` by CRT. Markov and a union bound over the stated s give total exceptional proportion `o(1/w)`.

## 3. Mixing squarefree coefficients **after** the sign tests

Fix a remaining b,s with favorable sign. Let g be a random squarefree product of the `R=π(A)` primes through A (independent fair bits), conditioned on

    (g/l)=(−p/l)    at all primes l|n.                              (1)

By the BIT/SIGN rank conclusion this costs at most `2^ω(n)` in inverse probability: the target has the required weighted parity by `(−p/n)=1`. We claim that g mod F is within `exp(−.05 R)` in total variation of uniform units in the square coset specified by (1).

Indeed, for each character ψ mod F with `ψ²` nonprincipal, every twist by an arbitrary product λ of the quadratic signs in (1) has **unconditioned** coefficient

    |E ψ(g)λ(g)| = ∏_{r≤A prime} |(1+ψ(r)λ(r))/2| ≤ exp(−(.0625−o(1)) R).

For `|z|=1`, `|(1+z)/2|≤exp(−(1−Re z²)/16)` by `1−Re z²≤4(1−Re z)`. Apply this with `z²=ψ²(r)`: the sign twist disappears. GRH and partial summation give `∑_{r≤A prime}ψ²(r)=o(R)` uniformly since `log F≤j₀ L^.06`, using the log-weighted error `O(√A log²(AF))`. Expand the indicator of (1) as an average of signed λ, and pay the conditioning factor. Quadratic and trivial coefficients already agree exactly with the specified coset (F squarefree). Fourier inversion proves the claim since `ω(n)+log F=o(R)`.

Now draw g as above and independently choose all orientations of the roots `c²≡−4pg mod n` uniformly by CRT. For `0≤v<M` consider least representatives `z=(c−v)/M mod n`; M is a unit since `M|B`. At frequency `1≤j≤exp(.02j₀)` the absolute normalized Fourier coefficient over orientations at fixed g is bounded by

    ∏_{l|F} |cos(2π j u_l (M n/l)^(−1)/l)|,

where `u_l` is either local root and inversion is mod l. This uses exact exponent one; the omitted prime powers cost at most one. Under the uniform coset law the pairs `±u_l` are independent uniform unit pairs, since `−4pg` is uniform on the squares at each l. No l divides j. Hence the mean bound is `2^(−j₀/2)` by the cosine second moment, plus `exp(−.05 R)` for our law. By Markov at `exp(−.1j₀)` and a union bound over j, at least half the conditioned g have normalized discrepancy `O(exp(−.02j₀))` by Erdős–Turán. This is for each requested M separately.

The interval `Y<v+Mz<2Y` is inside the representative range and has normalized length `Y/(Mn)≫L^(−.0003)` versus discrepancy `O(L^(−.0006))`. Thus each such g supplies a c as asserted. Different g give different c by the root congruence since `g≤exp((1+o(1))A)<n`. There are at least `2^(R−ω(n)−1)≥exp(.5R)` good g.

Finally set `G=g, d=bs/g, u=dc, k=(p+4gu²)/n`. This is integral since `4bs≡1 mod n`. It is `3 mod 4` in `(0,p)`, and `x=bs V` with `nV=p+d c²`, hence `(V,c)=1` and the credit and debt are as claimed. In CHARGE §3, `gu²≤p^(.2+o(1))`, `x/k≤p^(.05+o(1))`, `k≥p^(.95+o(1))` and `c≤p^.05` eventually, so the larger left side of (2) is at most `p^(.7+o(1))`. This locks the minimum. ∎

## 4. What can repeat

For example take `M=lcm(1,...,⌊.00002 w⌋)³`, `v=0`. More strongly, apply HEIR §§2–3 with **bank parameter** `L′=w, w′=log w` in place of its L,w and initial scale Y in place of X₁. Only the bank sizes, prime intervals, multiplier count `⌊(w′)²⌋` and number of rounds `⌊.04 w′/log w′⌋` are rescaled; p is unchanged. This works because the bank construction there tests only moduli of log `O(N_i)` with primes at scale `(L′)^40`, never a twist ramified at p. The discrepancy and gcd exclusions depend only on bank parameters. The exact locks still have the §3 size bounds up to `p^o(1)` as all scales are `p^(.05+o(1))` and the multipliers are subpower. The first bank modulus has log `O(w^.8 (log w)^4)=o(w)`, so its class is available here. Thus after the first favorable bit the stated number of further drops require only HEIR (1) at the chosen labels, **not** proved favorable and not necessarily single bits.

The missing first sign remains exactly the issue of BIT §3; its sufficient correlation test works on the restricted multiplier range above. Our mixing controls the coefficient once signs are compatible, not the signs of two translated labels. Even all these conditional drops would stay far above debt one.
