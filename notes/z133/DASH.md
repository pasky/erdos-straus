# DASH — a second negative prime or a primitive norm

## §0

Result: At each hard prime as the least nonresidue ℓ grows, the whole-debt link to both shapes in [FALL](FALL.md) §5 can be made with complementary labels `n≤ℓ^{5/2+o(1)}`, `m=ℓ^{4+o(1)}` instead of `ℓ^{3+o(1)}`, `ℓ^{5+o(1)}`, **if only the second label must contain ℓ**. The first is chosen before the second. Both direct minima are unrestricted. A dichotomy at the same prime p replaces one progression search by a primitive binary norm in a prescribed genus.

Label: PROVED rel. Dirichlet GRH (external Lean verification reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed; deductions not formalized), the classical GRH prime-character estimate and least-nonresidue bound, PNT, divisor bound, Mertens, CRT, quadratic reciprocity, Hensel, Erdős–Turán and [z129 CHARGE](../z129/CHARGE.md) §3. Uses the sampler and terminal arithmetic of FALL §§5–6 (compared at `8e5b3c8a8`); details of the size change below.

Scope: A strict drop at two jointly constructed direct levels, **not ES or payment**. No transfer from arbitrary arrivals. The opening label may have factors above ℓ; the second has only primes below ℓ besides ℓ itself. No effective onset, priority claim or bound for the minimum over levels. In particular linked debts are `o(log p)` for growing `ℓ≤(log p)^{1/4−ε}`; this does not assert such debts for all large p.

Review: none.

Triage: NULL for STATUS (pointwise partial link).

STATUS delta: none.

|Screen|Check|
|---|---|
|F1 odd squares|No negative unit prime ℓ; the required negative character at each label fails.|
|F2 numerator eight|The complementary test uses `4Gd≡1` and the square 4. No numerator-eight valuation guarantee or inference at 131,241.|
|F3 composite controls|Primality enters the least nonresidue bound, signs and exact gcds. No prediction at 4545.|
|F4 restricted controls|No paid line asserted at 409,2521,3361 or any of the restricted zeros.|

All sampling below fixes p, including when p is near a square. We save on the **label size**, not the cost of the missing divisor. The use of all prime signs in a growing range is essential; there is no assertion that the sign of a product supplies the divisor in the terminal class.

## 1. Interface before sampling

Take p prime in `{1,121,169,289,361,529} mod 840`, `χ=(·/p)`, ℓ its least positive quadratic nonresidue. Write `l=log ℓ`, `E=exp(√l)`, `R=exp(l/√(log l))`. Throughout ℓ is sufficiently large. Prescribe `1≤D≤E` and a squarefree `1≤g≤2l¹⁰` with `ψ_g(ℓ)=−1`, where `ψ_d=(−4d/·)` on units mod `4d`; use `g≡3 mod 4` for both shapes, otherwise only the standard one. As in FALL §6 such a prime g in `(l¹⁰,2l¹⁰]`, avoiding D, exists by GRH: the two independent signs modulo 4 and ℓ leave main log-weight `≫l¹⁰`, error `O(l⁷)` and `O(log E)` weight excluded by D.

We construct `G=G₀ a²` with G₀ squarefree, and

    n=4Gd−1≤ℓ^{5/2+o(1)},   m=4H−1=ℓ^{4+o(1)},   H=16gD J,
    n|H²+4pG,   (a,H)=1,   ℓ∥m,   (n,m)∈{1,ℓ}.                     (1)

After **both labels are fixed**, there are at least `E^{600}` choices b in each requested shape, satisfying

    H/E²<b<2H/E²,    m|b²+4pg,    ℓ²∤b²+4pg,
    standard:  b=4gz,   z=4D w,   w odd,
    signed:    b=2gz,   z odd.                                         (2)

Here is the arithmetic transfer, to make its scope explicit. At `k≡3 mod 4`, `0<k<p`, `x=(p+k)/4`, a direct lift has `F|x`, `k|T+4Fu²`, `T=p` (II) or `1` (I), credit `F(u,x/F)` and debt `u/(u,x/F)`. With gcd h and `x=FhV` the congruence becomes `kc=V+(p/T)h(u/h)²` for some positive integer c. Thus

    4/p = 1/x + 1/(p F h c) + (u/h)²/(T F V c).

Use (1)–(2) at the following two II levels:

    k₀=(p+4Gd²H²)/n,   x₀=Gd V₀,   n V₀=p+d H²,    F=G,  u=dH;
    k₁=(p+4H²b²/g)/m,  x₁=H V₁,    m V₁=p+(H/g)b², F=g,  u=(H/g)b.

All expressions are integral by `4Gd≡1 (n)` and `4H≡1 (m)`. All parameters of polynomial size in ℓ are `p^o(1)` by Ankeny's GRH bound, so the two levels are direct, distinct and `p^{1−o(1)}`. We have `(H,V₀)=(b,V₁)=1` by primality and size; the first coefficient can also be reduced to `G₀` with root `adH` and gcd `ad` by `(a,H)=1`. Thus the displayed pairs of credit and debt are

    (Gd,H) → (H,b).

These debts are minima over both types and **all** lifts at their respective k's, by CHARGE §3 (2) with the squarefree coefficients: `x_i/k_i`, the squared root times its coefficient, and the debt are all `p^o(1)` whereas the right side is `p^{1−o(1)}`. The whole old debt divides the new credit. No slot retention is required.

The standard branch gives `m|p+4gz²`, the signed one `m|(p+gz²)/4`, at exact ℓ-valuation one of the indicated integer. Each integer has positive χ since `g<ℓ`, yet `χ(m)=−1` since all primes of `m/ℓ` are below ℓ. Thus a further negative prime `>ℓ` occurs in **each actual integer**, not necessarily in a useful class. As in FALL §5, on the standard branch keeping the second slot `pH` one can use `k₂=(p+4gz²)/m`, `x₂=16gD V`, `mV=pJ+D w²`, coefficient `16g`, root `D w`. The gcd is `D(w,J)` since `(w,mp)=1`. This displayed lift covers the entire b iff `w|J`, when it pays. Otherwise it only reduces to `w/(w,J)`; the squarefree coefficient g with root `4D w` has the same debt by oddness of w, so again this is a minimum. This last test, **not** the existence of the b's, is a tied divisor condition. There is no proof it can be met here.

## 2. A small primitive norm in a ramified progression

The extra input compared with FALL is the following elementary construction with one prime chosen by GRH. Here `ℓ≤G≤5gDℓ` is odd, `α` is any unit modulo `4G` with `ψ_G(α)=1`, and `(G,ℓgD)=1`. There is an odd positive integer M with

    M≡α mod 4G,    (M,ℓgD)=1,    M=ℓ^{3/2} R^{o(1)},
    ψ_G(r)=1 at every prime r|M.                                      (3)

In particular the upper bound is uniform for our g,D. We make **no** assertion that all these r are below ℓ.

Choose a prime `√G<A≤2√G` with `A≡α (8)` (fix any odd representative for α) and `(A/r)=(α/r)` at each odd prime `r|G`. Indeed the independent characters for those signs and the progression mod 8 give a proportion `1/(4·2^{ω(G)})=G^{−o(1)}` by CRT and the divisor bound. The expansion as a sum of characters has absolute coefficient sum one. The GRH prime log-weight error `O(G^{1/4}log² G)` for nonprincipal terms is smaller than the main term by a power; the principal term uses PNT, dropping divisors of `2G`. Hence `ψ_G(A)=1` by reciprocity and `Aα` is a square unit mod `4G` by CRT and Hensel. Choose

    B²≡−G mod A,    |B|<A/2,       Z²≡Aα mod 4G,    4G<Z<8G.

Use the primitive integral form

    Q(x,y)=A x²+2Bxy+((B²+G)/A)y² = ((Ax+By)²+Gy²)/A.

In this genus the singular congruence has become a **linear equation**: choose even `0≤y₀<2A` with `By₀≡Z mod A` and take `y=y₀+2At`, `x=(Z−By)/A`. Then `M=Q(x,y)≡α mod 4G` for every integral t.

Impose `(x,y)=1` and `(M,ℓgD)=1` by avoiding at most two classes at each odd prime of `ZℓgD`. Indeed a common prime of x,y divides Z and it suffices to keep y nonzero there, except at A where x varies by the unit step `−2B`. At a prime of `ℓgD` the test `Z²+G y²≠0` excludes at most two residues and already excludes y zero if the prime divides Z. Such primes differ from A by size. At two, Z is odd and M is odd. With s distinct odd primes in this list, inclusion–exclusion on `1≤t≤2·9^s` has main term at least `2·9^s/3^s` and rounding error at most `3^s`. Thus a choice exists with `t≤exp(O(l/log l))=R^{o(1)}` by the elementary maximal order bound for ω. Since `A≈√G` (within a factor two), the formula for M gives (3)'s size from `Z>4G` and `y≪√G R^{o(1)}`. Finally every prime divisor r of M is odd and coprime to G. At `r≠A`, y is a unit mod r by primitivity and `Q=0 mod r`; hence `−G` is a square at r. At `r=A` this was imposed. This proves (3).

## 3. Dichotomy at the fixed input

Set `Y₀=ℓ^{3/2}R`. In both cases we provide G and an odd M, `(M,2GℓgD)=1`, `M≤Y₀ R^{o(1)}`, with

    n=M or ℓM,    4G|n+1,    ψ_G(r)=χ(r) for every prime r|n.          (4)

Thus `−4pG` is a unit square at every prime of n. Choose an H₀ modulo M with `H₀²≡−4pG mod M` and `(4H₀−1,M)=1`, using the two opposite roots and Hensel at each prime power. We will require only

    m≡4H₀−1 mod M,      (m+1,a)=1                                    (5)

in addition to `ℓ|m` and the shape conditions. In the shared case the missing congruence at ℓ is enforced by G itself.

**A second negative exists.** If `ℓ<q≤Y₀` is prime with `χ(q)=−1`, choose a prime `G∈(l¹⁰,2l¹⁰]` coprime to `2gD` with `ψ_G(q)=−1`. This uses the same GRH sign selection as §1 with modulus q of log size `O(l)`. Choose a prime `r∈(R,2R]` with `r≡−1/q mod 4G`, excluding divisors of `gD`. The GRH progression error `O(√R log²(4G R))` is negligible compared with `R/φ(4G)`. Now `r<ℓ`, so `χ(r)=1=ψ_G(r)` by the chosen progression. Take `n=M=qr`. The opening **need not contain ℓ**.

**No such negative.** Take G by CRT with `64pG≡−1 mod ℓ`, `G≡1 mod 2gD`, `ℓ≤G≤5gDℓ`. Then `ψ_G(ℓ)=−1`, so `α=−1/ℓ mod 4G` meets §2. Use (3) and set `n=ℓM`. In this case every prime of M has positive χ since `M≤Y₀`, `(M,ℓ)=1` and no second negative exists in range. This proves (4). Since `4H≡1 mod ℓ`, the prescribed G gives `H²+4pG≡0 mod ℓ`. Thus in either case (5) suffices for (1).

The split at `Y₀` matters: the norm controls χ only in the absence of another negative prime. Conversely a different negative prime, even without any specified residue, is enough for the independent opening.

## 4. Completing the sampler

Use the FALL §6 sampler with **four** sampled primes at `Y=(ℓ³R¹⁰)^{1/4}`. For clarity here are the inputs and margins. Choose `J₀=⌈1000√l⌉` distinct primes `r∈(l³⁰,2l³⁰]` with `ψ_g(r)=1`, excluding divisors of `2GgDM`, and let P be their product. The GRH prime estimate leaves ample choice after `O(l)` exclusions and `P=exp(O(√l log l))=R^{o(1)}`. Set `m=ℓ P Q` where Q is a product of four independent uniform primes in `(Y,2Y]` with `ψ_g=1`, excluding divisors of `2GgDMP`. Repetitions are permitted. All factors of PQ are below ℓ.

Impose `m≡−1 mod 64gD` and (5). For any prescribed unit class of Q modulo P the joint probability is

    2/φ(64gD M P) · ∏_{r|a, r prime}(1−1/(r−1))
        + O(2^{ω(a)} (l³/√Y)^4).                                    (6)

Indeed `64gD,M,P,rad(a)` are pairwise coprime and a odd. Each divisor prime of a forbids one unit class for Q. Modulo `64gD` the required class has `ψ_g=1` since `ψ_g(ℓ)=−1`; there is no other condition from that character. For any resulting modulus the probability of one such allowed class is `2/φ(modulus)+O((l³/√Y)^4)`: in multiplicative orthogonality the principal character and `ψ_g` are identically one on the sample, every other mean on one prime is `O(l³/√Y)` by GRH (project by `ψ_g`, use partial summation; all moduli polynomial in ℓ and the sample has size `≫Y/log Y`). This proves (6) by inclusion–exclusion. The error is `ℓ^{−3/2}R^{−5+o(1)}` by the divisor bound, whereas the main term is `≥ℓ^{−3/2}R^{−1−o(1)}` by §3 and Mertens. Thus choices exist, and **conditional** on the requirements Q mod P has point probabilities `(1+o(1))/φ(P)` uniformly. We have (1), including the gcd condition by (5).

Finally use the uniform roots of `b²≡−4pg mod m` (each factor admits unit roots by the signs of ℓ and the primes of PQ). For `(B,v)=(32gD,16gD)` or `(4g,2g)` consider the representatives `z′/m∈[0,1)` with `z′≡(b−v)/B mod m`. For each frequency `1≤i≤E^{20}` the absolute Fourier coefficient is at most

    ∏_{r|P, r prime}|cos(2π i t_r (B·(m/r))^{−1}/r)|

by independent signs and CRT, with `t_r` any fixed unit root at r and inverse taken mod r. Averaging this bound over Q using (6) gives `≤(1+o(1))2^{−(J₀−o(J₀))/2}`: under uniform units mod P the local inverses are independent, their cosine second moments are `≤1/2` except at the `O(√l/log l)` primes dividing i. Markov at `E^{−100}` and a union bound over frequencies and shapes yield one m with discrepancy `O(E^{−20})` in both by Erdős–Turán.

Taking actual `b=v+B z′`, the target interval of (2) in normalized coordinates has length `H/(E² B m)≥E^{−4}` and lies inside `[0,1)` for large ℓ. Thus a fraction `≫E^{−4}` of the roots works. With signs frozen outside P, at most one such b in the subcube of `2^{J₀}` choices can meet `ℓ²|b²+4pg`: two would differ by a multiple of `ℓ m/P>m` by Hensel, impossible inside the interval. This deletion still leaves `≥E^{600}` choices per requested shape. This proves (2), not the `w|J` condition of §1.
