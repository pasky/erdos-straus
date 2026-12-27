# RARETAIL — a fixed-prime test for the short Hardy exit

## 0. Checkpoint

Result: The independent-coordinate Hardy target at score 1/2 has at most `p^{1+o(1)}` cells; even optimal uniform short-frequency matrix estimates used blockwise cannot certify a grid minorant there.  Label: PROVED (elementary below, relative to `notes/z116/WINDSEMI.md` §§5,7,18 for interpretation).
Scope: Signed grid minorants and the specified rate envelopes only, not graph-only inequalities or a theorem about ES. ES is OPEN.
Review: none
Triage: BARRIER-SCOPED
STATUS delta: none

`W` denotes `notes/z116/WINDSEMI.md`. Work at one prime p ≡ 1 mod 8. No averaging over p. First screening (`FRONTIER.md` §§2–4, `notes/z119/SWEEP.md` §3):

| Screen | Where it enters |
|---|---|
| F1 odd squares | `H_p(y)=−1` requires negative Jacobi, impossible on square units (W §5). |
| F2 8/131, 8/241 | W §18 uses the 2-by-2 shear steps and p ≡ 1 mod 8 (not 131); no extra even multiplier for 8 at 241. |
| F3 4545 | Not prime; the score is not a Type II decoder alone (W §18 reports the I peak at 41). |
| F4 14 ★ misses, 3361 | Both I and II allowed. Not asserting ★, `II₁`, or a prime-modulus certificate. |

## 1. How sparse is the Hardy test before inversion?

Set `D={1,…,p−1}`; x and y range independently over D. The actual graph is `4xy≡1 (p)`. With W's notation set

    j=J_y(p),  k=J_x(p),  F=x+pk,   E=(4yF−p²−1)/p.

Allow E rational. Let T consist of the pairs satisfying

    H_p(y)=H_p(x)=−1,    j>0,     2j(E+2y−j) ≥ (y+1)².                 (1)

Requiring the second H loses nothing on the graph by W §7. Hence a graph hit in T is sufficient for ES by W §18.

**Lemma.** For `Y≤p` one has `∑_{y∈D, Y≤y<2Y}|J_y(p)| ≤ Y p^{o(1)}`. Consequently `|T|≤p^{1+o(1)}`.

Indeed `J_y(p)=−∑_{1≤b<y}(−1)^floor(pb/(2y))`. Expand the sign function on residues mod `4y`, taking values +1 on `[0,2y)` and −1 elsewhere. Its mean is zero, and coefficients on positive or negative frequency h with `1≤|h|≤2y` are `O(1/|h|)` by the geometric series. Summing over b costs `O(Y/r)` with `r=|hp|_{4y}` the least absolute residue, `1≤r≤2y` since `(p,4y)=1`. For fixed positive h and r, each such y divides `hp±r`, of size `O(p²)`. If `hp=r` then h=1 since `r≤2y<2p`, and `4y | hp−r=0` gives no bound. In **this** case sum directly: `O(Y/p)` per y for h=1, hence `O(Y)` total. For all other cases use the elementary divisor bound then sum `O(Y/(hr))` over `1≤h,r≤4Y`, at cost `Y p^{o(1)}`.

By (1), `4y(k+x/p) ≥ p+1/p+j−2y+(y+1)²/(2j)`. The right side is at least `c(p+y²/j)` for an absolute c>0: reserve `y²/(8j)` and bound `j+3y²/(8j)≥√(3/2)y` with `y<p`. Thus `1+|k| ≫ y/j`. For each y the first moment over x bounds the number of partners by `p^{1+o(1)}j/y`; sum dyadically using the lemma. This uses actual arithmetic of J even though inversion has not yet been imposed.

## 2. A dual obstruction even for sums of low-rank tests

For a prime p, write `P` for uniform product measure on `D²` and `O` for uniform measure on `4xy≡1`. Consider real functions f, required to be nonpositive **everywhere off T**, not necessarily bounded on T. Allow an arbitrary function of x plus an arbitrary function of y for free. Allow an arbitrary finite sum of complex products `a(x)b(y)` beyond these, real in aggregate. For a product with discrete Fourier supports in intervals of lengths `M,N` mod p, charge

    d(M,N) ‖a‖₂ ‖b‖₂,       ‖a‖₂²=p⁻¹∑_{x mod p}|a(x)|²,                (2)

using any extensions at zero. Here `d` is any valid uniform upper bound for the absolute covariance `|(O−P)(a b)|/(‖a‖₂‖b‖₂)` for such intervals, **uniform in their translates**. It can even be the optimum. This permits nuclear norm cost by singular-value decomposition on any such frequency rectangle. A blockwise certificate would be `Pf > total charge`.

**Theorem.** No such certificate exists at large p. More generally the same holds whenever `T⊂D₁×D₂`, with `D_i⊂D`, `|D_i|≤(1−c)|D|`, c fixed positive, and `|T|=o(p^{4/3})`.

*Proof.* First `d(M,N) ≫ √(max(M,N)/p)`. Indeed in discrete additive characters the covariance matrix is the Fourier change of basis of the centered permutation on D multiplied by `p/(p−1)` with zero rows and columns padded at residue 0 in physical space. Its squared Frobenius norm is `(p−2)(p/(p−1))²`. The mean squared Frobenius norm on translated blocks is therefore `≫ MN/p`. Divide by the rank bound `min(M,N)` and take square roots. The same lower bound holds for the common bandwidth version with one frequency interval centered at zero excluding its zero mode and the other allowed to translate: every nonzero frequency row has squared norm `≍1` by Parseval (its restriction to D has mean `−1/(p−1)` and variance `1−1/(p−1)²`). This covers the row restriction of Kim–Lee Prop. 3.3, not just translated boxes.

Delete the mass of each forbidden pair from P. Per deleted unit at `(x,y)` add the laws of `(x,Y)` and `(X,y)` and subtract the law of `(X,Y)`, with X,Y independent uniform on `D∖D₁,D∖D₂` respectively. This keeps both marginals, and gives a probability Q supported off T since the subtraction in the safe rectangle costs only `O_c(ρ)` of each entry, `ρ=|T|/|D|²`. Relative to P the signed change has `L¹` norm `O(ρ)`, `L∞` norm `O_c(1)` and hence `L²` norm `O_c(√ρ)`. For any product in (2), Cauchy and separately the supremum bound from Fourier support give

    |(Q−P)(a b)| ≪_c min(√ρ, ρ√(MN)) ‖a‖₂ ‖b‖₂.

Relative to (2) this is `O_c(√p ρ^{3/4})=o(1)` by taking the geometric mean of the two bounds. So `Qf≤0` implies `Pf≤o(1)·total charge`. For T in §1 the projections lie in the negative Legendre half, by W §5. ∎

**Variation is different.** With fixed `0<θ<1`, one may also allow a product of two bounded functions with variation `≤p^θ` after normalizing each to supremum one, charged the uniform supremum-norm covariance rate for this class. Even the optimal such rate is `≫p^{θ−1}`: take the indicators of `⌊p^θ/3⌋` points and their graph partners, interpolated on the circle. Their covariance is `(1+o(1))⌊p^θ/3⌋/(p−1)`. For T in §1, the change to Q against any such normalized test is `≤4ρ=p^{−1+o(1)}` as an upper bound. This permits mixing these products with the matrix terms (finitely many fixed θ's). Allowing auxiliary residue tests in a uniform class does not decrease its optimal rate. The same argument applies after fixed permutations of the coordinates, e.g. rescaling to `AB≡−1`, if the estimates are taken in those coordinates.

**Comparison (Assessment).** El-Baz–Strömbergsson–Wu, arXiv:2612.39726v1 Thm 1.2, supplies a power saving for the primitive-pair Kloosterman matrix on short translated intervals; at prime modulus only `(0,0)` is removed, with axes handled directly. Kim–Lee, arXiv:2612.32020v1 Prop. 3.3, concerns short frequency support, whereas Thm D (3.6) uses bounded variation with fixed auxiliary level, after Fejér approximation. Neither paper's claims are assumed for this obstruction. Compare `Z60_DYNAMICS.md` §5 Prop. 3 (Fourier ℓ¹ and ★), `notes/z117/CAT4.md` §§2–4,12 (carry polynomials and algebraic decoders). Our dual measure is **not** on the inverse graph. It excludes only the specified blockwise estimates for grid minorants, not graph-specific cancellation, conditioning on exact common H, or finding a different thick set f positive on no false **graph** point.
