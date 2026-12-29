# TWIST — inheritance on the original BIT progressions

## §0

Result: At fixed sufficiently large hard p, `L=log p, w=log L`, outside `o(|Ω|/w)` b in z129 BIT's original Ω, hence at `≫|Ω|/w` actual arrivals, a favorable bit at any of the first `⌊L^.0001⌋` multipliers allows the next exact minimum debt in **any** prescribed class of modulus `≤L^.0001`. Class control costs drop size: a factor `>L^.0001/2` instead of BIT's much larger `(A+1)/(4s)`. A **rescaled** HEIR bank then allows `⌊.04 log w/log log w⌋` further rounds conditional on HEIR's Jacobi tests, with gains `>exp(.001 J′_i)/2` (§4).

Label: §§1–3 PROVED relative to Dirichlet GRH (external Lean check reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed; deductions not formalized), GRH prime-character bounds, PNT, Mertens, CRT, Hensel, reciprocity, Bonferroni, Markov, Fourier inversion, Erdős–Turán, [BIT](../z129/BIT.md) §§1–2, [SIGN](../z129/SIGN.md) §§1–4 and [CHARGE](../z129/CHARGE.md) §3 at `17a4f6ec8` including their inputs. §4 implication PROVED relative also to [HEIR](HEIR.md) §§2–3 at `d876f4ba8` and their inputs (Opus reviews and post-review edits as in HEIR §0).

Scope: Not every arrival. Entry at bank parameter `log log p`, not a guarantee of entry at HEIR's original scale. No proof of the required sign, the two-shift estimate, or ES. These are noncompact-method transfers at selected levels, not descent of a minimum over levels. Numerically vacuous: even `j₀≥1` needs `w≥100/3`, and `Y<X/2` requires `w>10000 log 2>6931`. No effective onset.

Review: Independent cross-lab Opus [A](../../data/z130/xreview/REVIEW_TWIST_OPUS.md) `edb9d067d` and [B](../../data/z130/xreview/REVIEW_TWIST_OPUSB.md) `d1cefcb4a`, both ACCEPT-WITH-FIXES at `95967d104`. Both checked §§1–3 by hand and the §4 rescaling against HEIR `bdaa9c043` (A at sketch level, B including parameter inequalities). A replayed 1,712 lift identities, 316 converse checks and 16 unrestricted minima outside the lock range. B tested elementary estimates, the full 21-letter mixing cube, nine locked minima and 46 off-lock controls (one cheaper competitor). No independent audit of inherited analytic inputs, BIT supply or sign rank, no actual asymptotic arrival or bank replay, onset or priority check. Edits including the expanded §4 proof not separately re-reviewed.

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

The drop is `b/c > L^.0001/2`, only of order `L^.0001`. At the same label BIT already gives a factor at least `(A+1)/(4s)`, far larger throughout this range. The gain here is control of the class of c, not a better contraction.

## 2. A small part of the actual label

Retain BIT §2's simultaneous sign-rank deletion. Outside a further `o(|Ω|/w)` b, simultaneously for all `1≤s≤L^.0001`, we can choose `j₀=⌊.03w⌋` primes in

    (L², exp(L^.06)]

occurring to exponent exactly one in n; denote their product by Q. Also `ω(n)≤L^.3`.

Here are the tail details. The probability over Ω of `d|n` for any d coprime to `sPB` is `1/d+O(PB/X)` by the individual CRT classes. Omit primes of P from the interval; they cost `o(1)` in reciprocal mass, and primes of Bs are already absent. The remaining primes have reciprocal sum `μ=(.06+o(1))w` by Mertens. For Z the number dividing n, expand `2^(−Z)` by inclusion-exclusion with weights `1/2` truncated above at the next even order after `10w` (Bonferroni, or independently retain each prime with probability half). There are `p^o(1)` terms, so the CRT error is negligible. The independent-model truncation differs from the product by at most `(μ/2)^r/r!` for the first omitted order r. Thus

    Pr(Z<j₀) ≤ 2^j₀ E 2^(−Z) ≤ L^(−.03+.03 log 2+o(1)).

The square-divisibility loss is `O(L^(−2))+p^(−.045+o(1))` by the same count. For ω, primes dividing `sPB` cannot divide n by BIT's exclusions, those above `p^.01` number O(1), and the rest have expected count `O(w)` by CRT. Markov and a union bound over the stated s give total exceptional proportion `o(1/w)`.

## 3. Mixing squarefree coefficients **after** the sign tests

Fix a remaining b,s with favorable sign. Let g be a random squarefree product of the `m=π(A)` primes through A (independent fair bits), conditioned on

    (g/l)=(−p/l)    at all primes l|n.                              (1)

By the BIT/SIGN rank conclusion this costs exactly `2^(ω(n)−1)` in inverse probability: the image is the valuation-weighted parity hyperplane of codimension one, and the target has the required parity by `(−p/n)=1`. We claim that g mod Q is within `exp(−.05 m)` in total variation of uniform units in the square coset specified by (1).

Indeed, for each character ψ mod Q with `ψ²` nonprincipal, every twist by an arbitrary product λ of the quadratic signs in (1) has **unconditioned** coefficient

    |E ψ(g)λ(g)| = ∏_{r≤A prime} |(1+ψ(r)λ(r))/2| ≤ exp(−(.0625−o(1)) m).

For `|z|=1`, `|(1+z)/2|≤exp(−(1−Re z²)/16)` by `1−Re z²≤4(1−Re z)`. Apply this with `z²=ψ²(r)`: the sign twist disappears. GRH and partial summation give `∑_{r≤A prime}ψ²(r)=o(m)` uniformly since `log Q≤j₀ L^.06`, using the log-weighted error `O(√A log²(AQ))`. Expand the indicator of (1) as an average of signed λ, and pay the conditioning factor. Quadratic and trivial coefficients already agree exactly with the specified coset (Q squarefree). Fourier inversion proves the claim since `ω(n)+log Q=o(m)`.

Now draw g as above and independently choose all orientations of the roots `c²≡−4pg mod n` uniformly by CRT. For `0≤v<M` consider least representatives `z=(c−v)/M mod n`; M is a unit since `M|B`. At frequency `1≤j≤exp(.02j₀)` the absolute normalized Fourier coefficient over orientations at fixed g is bounded by

    ∏_{l|Q} |cos(2π j u_l (M n/l)^(−1)/l)|,

where `u_l` is either local root and inversion is mod l. This uses exact exponent one; the omitted prime powers cost at most one. Under the uniform coset law the pairs `±u_l` are independent uniform unit pairs, since `−4pg` is uniform on the squares at each l. No l divides j. Hence the mean bound is `2^(−j₀/2)` by the cosine second moment under the uniform coset law U, plus at most `2 exp(−.05 m)` for our law μ, using `E_μ f≤E_U f+2 TV(μ,U)` for `|f|≤1`. By Markov at `exp(−.1j₀)` and a union bound over j, at least half the conditioned g have normalized discrepancy `O(exp(−.02j₀))` by Erdős–Turán. This is for each requested M separately.

The interval `Y<v+Mz<2Y` is inside the representative range and has normalized length `Y/(Mn)≫L^(−.0003)` versus discrepancy `O(L^(−.0006))`. Thus each such g supplies a c as asserted. Different g give different c by the root congruence since `g≤exp((1+o(1))A)<n`. There are at least `2^(m−ω(n))≥exp(.5m)` good g.

Finally set `G=g, d=bs/g, u=dc, k=(p+4gu²)/n`. This is integral since `4bs≡1 mod n`. It is `3 mod 4` in `(0,p)`, and `x=bs V` with `nV=p+d c²`, hence `(V,c)=1` and the credit and debt are as claimed. In CHARGE §3, `gu²≤p^(.2+o(1))`, `x/k≤p^(.05+o(1))`, `k≥p^(.95−o(1))` and `c≤p^.05` eventually, so the larger left side of CHARGE (2) is at most `p^(.7+o(1))`. This locks the minimum. ∎

## 4. What can repeat

We use only HEIR §§2–3, **not** its launch. Keep p unchanged, but set

    L′=w,   w′=log w,   S′=⌊(w′)²⌋,   R′=⌊.04 w′/log w′⌋,
    J′_i=⌊w^.8/(w′)^{6(i−1)}⌋,   N′_i=⌈J′_i (w′)³⌉   (1≤i≤R′),
    X′₁=Y,   X′_{i+1}=X′_i exp(−.001 J′_i).

**Claim.** After a favorable §1 bit, one may choose c as a first stage debt `b₁` for `R′=⌊.04 log₃p/log₄p⌋` further rounds (iterated logs). At each round choose `1≤s_i≤S′` and put `n_i=4b_i s_i−1`. The condition is HEIR (1): `(−p/f)=1` for every squarefree `f|n_i` with `(r/f)=1` for every prime `r|b_i s_i`. If it holds, the whole `b_i` enters credit `b_i s_i` at a new unrestricted minimum `b_{i+1}` with `b_i/b_{i+1}>exp(.001 J′_i)/2`. Later tests need not be single bits. Even if all pass, the summed log gain **in these further rounds** is `O(w^.8)`, much smaller than the scale `L^.8` in HEIR's own launch with `⌊.04w/log w⌋` rounds. We do not supply entry to that original bank here.

**Proof.** Uniformly `w^.55≤J′_i≤w^.8` eventually since `(w′)^{6R′}≤w^.24`; also `N′_i=o(w)`. HEIR §2 applies at these parameters: take its disjoint products `P′_{i,s}` at prime scale `w³⁰`, `D′_i` at `w⁴⁰`, using `J′_i` and `N′_i` factors respectively. The total counts are `O(w^.8 (w′)³)` by geometric summation, so there is room by PNT and the random draws for D have collision probability `o(1)`. For the two bank properties the modulus has log `≤.02 N′_i`, since `log P′_{i,s}=O(J′_i w′)=o(N′_i)`. The GRH error for the prime sums is `O(w²⁰(log w+N′_i)²)=o(w⁴⁰)`, with no twist ramified at p. Thus both properties follow by HEIR §2's sampling proof: its exponentially small failure probabilities in `N′_i` sum to `o(1)` over i,s.

Use HEIR (2) to define the stage classes `v′_i mod M′_i` backwards from `M′_{R′+1}=1`. The primes exceed S′, and `log M′_i=O(J′_i (w′)⁴)` by summing the logs of the cubed D and squared P products. Hence `log M′_{i+1}=o(J′_i)` and `log M′₁=o(w)`. In particular `M′₁≤L^.0001`; its primes are `≤2w⁴⁰<A` with exponents at most three, so `M′₁|B`. Apply §1 in this class, giving `b₁∈(X′₁,2X′₁)`.

Inductively take `b_i` in its stage class and `(X′_i,2X′_i)`. Under the stated test HEIR §3 supplies a squarefree sign-correct `g|b_i s_i`. Its orientation and square-multiplier argument applies with `D′_i,P′_{i,s_i},M′_{i+1}`: the congruences (HEIR (2)) give exact exponent one at the P primes and ensure the tested moduli `M′_{i+1}` and `M′_{i+1}r` for `r|D′_i` prime are units mod `n_i`. At frequencies through `exp(.02J′_i)` only `O(J′_i/w′)` of the P primes can divide the frequency. Thus the same mean bound `exp(−.30 J′_i)` and Markov argument give discrepancy `O(exp(−.02 J′_i))` simultaneously at those moduli, since `log(N′_i+1)=o(J′_i)`. The next interval has normalized length `X′_{i+1}/(M′_{i+1} n_i)≥exp(−.002 J′_i)` as `log S′=o(J′_i)`. The gcd exclusions cost an `o(1)` fraction since `∑_{r|D′_i prime}1/r≤N′_i/w⁴⁰` and the summed discrepancies are negligible. This gives HEIR (3) with next debt in its class and interval.

Finally `∑ J′_i=O(w^.8)`, so all these scales are `p^(.05+o(1))`. In HEIR §3's exact lock, `G u²≤(b_i s_i)² b_{i+1}²≤p^(.2+o(1))`, `x/k≤p^(.05+o(1))`, `k≥p^(.95−o(1))`. Thus CHARGE (2) again has both left sides `≤p^(.7+o(1))`, establishing minimality with the displayed credit as there. The interval ratios give the claimed gains, and telescoping gives the total bound. ∎

The missing first sign remains exactly the issue of BIT §3; its sufficient correlation test works on the restricted multiplier range above. Our mixing controls the coefficient once signs are compatible, not the signs of two translated labels. Even all these conditional drops would stay far above debt one.
