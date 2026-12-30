# DASH — a second negative prime or a primitive norm

## §0

Result: Relative to Dirichlet GRH, every hard prime p with least nonresidue `ℓ≥ℓ₀` admits the Type II whole-debt link of [FALL](FALL.md) §5 between unrestricted direct minima, with complementary labels `n≤ℓ^{5/2+o(1)}`, `m=ℓ^{4+o(1)}` for g prescribed as in §1. The first label n is chosen before m. If no prime `q∈(ℓ,Y₀]` has `(q/p)=−1`, a primitive norm gives `(n,m)=ℓ`; otherwise n contains such a q and `(n,m)=1`. Here `Y₀=ℓ^{3/2}R` with R as in §1.

Label: PROVED rel. Dirichlet GRH (external Lean verification reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed; deductions not formalized), the classical GRH prime-character estimate and least-nonresidue bound, PNT including fixed progressions, divisor bound, elementary maximal order bound for ω, Mertens, CRT, quadratic reciprocity, Hensel, Erdős–Turán and [z129 CHARGE](../z129/CHARGE.md) §3. Uses the sampler and terminal arithmetic of FALL §§5–6 (compared at `a7d4abc1f`); details of the size change below.

Scope: A strict drop at two jointly constructed direct levels, **not ES or payment**. As `ℓ₀` grows these primes have relative density tending to zero among hard primes (CRT and PNT in fixed progressions). The bounds are uniform as ℓ grows for the allowed g,D; no bounded-ℓ claim here (compare FALL §8). No transfer from arbitrary arrivals. The opening label may have factors above ℓ; in §§1–4 the second has only primes below ℓ besides ℓ itself. No effective onset, priority claim or bound for the minimum over levels. In particular linked debts are `o(log p)` for growing `ℓ≤(log p)^{1/4−ε}`; this does not assert such debts for all large p.

Extension (§§5–7): If g is chosen **after** the second label, the same drop and both shapes are available at `m≤ℓ^{13/4+o(1)}`, hence at linked debts `o(log p)` for growing `ℓ≤(log p)^{4/13−ε}`. All prime factors of `m/ℓ` still have positive sign, but need not be below ℓ. Label: PROVED rel. the above inputs including GRH character selections modulo `4ℓ` for B and `4B` for P, plus the fundamental lemma of the sieve in bounded dimension and Weil–Estermann for Kloosterman sums (citation at (9)). Screening as in §§1–4. This extension supplies many admissible sign corrections before the b's, not the last divisibility `w|J`.

Comparison: With only m required to contain ℓ, these bounds supersede FALL §5's linked exponents `(3,5)`. For the larger label the gap from 2 to 5 narrows to 2 to 4 with prescribed g, or 2 to 13/4 with adaptive g. This does not improve the standalone exponent or assert a coprime link when no second negative is known. FALL §7's exclusions through `ℓ^{2−ε}` are compatible: one may take `0<ε<1/2` there (hence also exclude any smaller cutoff), so that the constructed sign profile has no second negative through Y₀ and lies in the shared branch.

Review: Cross-lab hostile Opus, both ACCEPT-WITH-FIXES. Corrections incorporated, not separately re-audited. No asymptotic-scale or priority check; external GRH and CHARGE §3 used at their interfaces.

* [A](../../data/z133/xreview/REVIEW_DASH_OPUS.md) `ad3943b0b` on `b09c49574`, §§1–4: transfer, lock inequalities, norm, both branches, sampler, positions and deletion; FALL mixing at interface. Toy replay of 300 norms (widened A range) and six chains across both branches with altered support and b range, including the lock tests, not the asymptotic supply.
* [B](../../data/z133/xreview/REVIEW_DASH_OPUSB.md) `7c3c03e1c` on `83864fa26`, §§5–7: sign gap, bank choices, (9) via standard Estermann, sieve and rank deletion, adaptive root law and composite-g transfer; §§1–4 spot checks only, no reproof of the fundamental lemma. Replayed (9) at four moduli and 26 toy sign instances (25 adaptive corrections and exact transfers, before the theorem's deletion; not the size or lock range).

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

Here is the arithmetic transfer, to make its scope explicit. At `k≡3 mod 4`, `0<k<p`, `x=(p+k)/4`, a direct lift has `F|x`, `k|ϑ+4Fu²`, `ϑ=p` (II) or `1` (I), credit `F(u,x/F)` and debt `u/(u,x/F)`. With gcd h and `x=FhV` the congruence becomes `kc=V+(p/ϑ)h(u/h)²` for some positive integer c. Thus

    4/p = 1/x + 1/(p F h c) + (u/h)²/(ϑ F V c).

Use (1)–(2) at the following two II levels:

    k₀=(p+4Gd²H²)/n,   x₀=Gd V₀,   n V₀=p+d H²,    F=G,  u=dH;
    k₁=(p+4H²b²/g)/m,  x₁=H V₁,    m V₁=p+(H/g)b², F=g,  u=(H/g)b.

All expressions are integral by `4Gd≡1 (n)` and `4H≡1 (m)`. All parameters of polynomial size in ℓ are `p^o(1)` by Ankeny's GRH bound, so the two levels are direct, distinct and `p^{1−o(1)}`. We have `(H,V₀)=(b,V₁)=1` by primality and size; the first coefficient can also be reduced to `G₀` with root `adH` and gcd `ad` by `(a,H)=1`. Thus the displayed pairs of credit and debt are

    (Gd,H) → (H,b).

These debts are minima over both types and **all** lifts at their respective k's, by CHARGE §3 (2) with the squarefree coefficients: `x_i/k_i`, the squared root times its coefficient, and the debt are all `p^o(1)` whereas the right side is `p^{1−o(1)}`. The whole old debt divides the new credit. No slot retention is required.

The standard branch gives `m|p+4gz²`, the signed one `m|(p+gz²)/4`, at exact ℓ-valuation one of the indicated integer. Each integer has positive χ since every prime of g is below ℓ, yet `χ(m)=−1` since `ℓ∥m` and all primes of `m/ℓ` have positive χ (below ℓ here; see (7) for the extension). Thus a further negative prime `>ℓ` occurs in **each actual integer**, not necessarily in a useful class. As in FALL §5, on the standard branch keeping the second slot `pH` one can use `k₂=(p+4gz²)/m`, `x₂=16gD V`, `mV=pJ+D w²`, coefficient `16g`, root `D w`. The gcd is `D(w,J)` since `(w,mp)=1`. This displayed lift covers the entire b iff `w|J`, when it pays. Otherwise it only reduces to `w/(w,J)`; the squarefree coefficient g with root `4D w` has the same debt by oddness of w, so again this is a minimum. This last test, **not** the existence of the b's, is a tied divisor condition. There is no proof it can be met here.

## 2. A small primitive norm in a ramified progression

The extra input compared with FALL is the following elementary construction with one prime chosen by GRH. Here `ℓ≤G≤5gDℓ` is odd, `α` is any unit modulo `4G` with `ψ_G(α)=1`, and `(G,ℓgD)=1`. There is an odd positive integer M with

    M≡α mod 4G,    (M,ℓgD)=1,    M=ℓ^{3/2} R^{o(1)},
    ψ_G(r)=1 at every prime r|M.                                      (3)

In particular the upper bound is uniform for our g,D. We make **no** assertion that all these r are below ℓ.

Choose a prime `√G<A≤2√G` with `A≡α (8)` (fix any odd representative for α) and `(A/r)=(α/r)` at each odd prime `r|G`. Indeed the independent characters for those signs and the progression mod 8 give a proportion `1/(4·2^{ω(G)})=G^{−o(1)}` by CRT and the divisor bound. The expansion as a sum of characters has absolute coefficient sum one. The GRH prime log-weight error `O(G^{1/4}log² G)` for nonprincipal terms is smaller than the main term by a power; the principal term uses PNT, dropping divisors of `2G`. Hence `ψ_G(A)=1` by reciprocity and `Aα` is a square unit mod `4G` by CRT and Hensel. Choose

    β²≡−G mod A,    |β|<A/2,       Z²≡Aα mod 4G,    4G<Z<8G.

Use the primitive integral form

    𝒬(x,y)=A x²+2βxy+((β²+G)/A)y² = ((Ax+βy)²+Gy²)/A.

In this genus the singular congruence has become a **linear equation**: choose even `0≤y₀<2A` with `βy₀≡Z mod A` and take `y=y₀+2At`, `x=(Z−βy)/A`. Then `M=𝒬(x,y)≡α mod 4G` for every integral t.

Impose `(x,y)=1` and `(M,ℓgD)=1` by avoiding at most two classes at each odd prime of `ZℓgD`. Indeed a common prime of x,y divides Z and it suffices to keep y nonzero there, except at A where x varies by the unit step `−2β`. At a prime of `ℓgD` the test `Z²+G y²≠0` excludes at most two residues and already excludes y zero if the prime divides Z. Such primes differ from A by size. At two, Z is odd and M is odd. With s distinct odd primes in this list, inclusion–exclusion on `1≤t≤2·9^s` has main term at least `2·9^s/3^s` and rounding error at most `3^s`. Since `Z<8G=ℓ^{1+o(1)}`, the elementary maximal order bound for ω gives `s≤ω(ZℓgD)=O(l/log l)`. Thus a choice exists with `t≤exp(O(l/log l))=R^{o(1)}`. With `√G<A≤2√G`, the lower bound in (3) follows from `Z>4G` and the upper from `Z<8G` and `y≪√G R^{o(1)}`. Finally every prime divisor r of M is odd and coprime to G. At `r≠A`, y is a unit mod r by primitivity and `𝒬=0 mod r`; hence `−G` is a square at r. At `r=A` this was imposed. This proves (3).

## 3. Dichotomy at the fixed input

Set `Y₀=ℓ^{3/2}R`. In both cases we provide G and an odd M, `(M,2GℓgD)=1`, `M≤2Y₀R=2ℓ^{3/2}R²`, with

    n=M or ℓM,    4G|n+1,    ψ_G(r)=χ(r) for every prime r|n.          (4)

Thus `−4pG` is a unit square at every prime of n. Choose an H₀ modulo M with `H₀²≡−4pG mod M` and `(4H₀−1,M)=1`, using the two opposite roots and Hensel at each prime power. We will require only

    m≡4H₀−1 mod M,      (m+1,a)=1                                    (5)

in addition to `ℓ|m` and the shape conditions. In the shared case the missing congruence at ℓ is enforced by G itself.

**A second negative exists.** If `ℓ<q≤Y₀` is prime with `χ(q)=−1`, choose a prime `G∈(l¹⁰,2l¹⁰]` coprime to `2gD` with `ψ_G(q)=−1`. This uses the same GRH sign selection as §1 with modulus q of log size `O(l)`. Choose a prime `r∈(R,2R]` with `r≡−1/q mod 4G`, excluding divisors of `gD`. The GRH progression error `O(√R log²(4G R))` is negligible compared with `R/φ(4G)`. Now `r<ℓ`, so `χ(r)=1=ψ_G(r)` by the chosen progression. Take `n=M=qr≤2qR≤2Y₀R=2ℓ^{3/2}R²`. The opening is coprime to ℓ and (5) makes `(n,m)=1`.

**No such negative.** Take G by CRT with `64pG≡−1 mod ℓ`, `G≡1 mod 2gD`, `ℓ≤G≤5gDℓ`. Then `ψ_G(ℓ)=−1`, so `α=−1/ℓ mod 4G` meets §2. Use (3) and set `n=ℓM=ℓ^{5/2}R^{o(1)}`; by (5) and `ℓ∥m` we have `(n,m)=ℓ`. In this case every prime of M has positive χ since `M≤Y₀`, `(M,ℓ)=1` and no second negative exists in range. This proves (4). Since `4H≡1 mod ℓ`, the prescribed G gives `H²+4pG≡0 mod ℓ`. Thus in either case (5) suffices for (1).

The split at `Y₀` matters: the norm controls χ only in the absence of another negative prime. Conversely a different negative prime, even without any specified residue, is enough for the independent opening.

## 4. Completing the sampler

Use the FALL §6 sampler with **four** sampled primes at `Y=(ℓ³R¹⁰)^{1/4}`. For clarity here are the inputs and margins. Choose `J₀=⌈1000√l⌉` distinct primes `r∈(l³⁰,2l³⁰]` with `ψ_g(r)=1`, excluding divisors of `2GgDM`, and let P be their product. The GRH prime estimate leaves ample choice after `O(l)` exclusions and `P=exp(O(√l log l))=R^{o(1)}`. Set `m=ℓ P Q` where Q is a product of four independent uniform primes in `(Y,2Y]` with `ψ_g=1`, excluding divisors of `2GgDMP`. Repetitions are permitted. All factors of PQ are below ℓ.

Impose `m≡−1 mod 64gD` and (5). For any prescribed unit class of Q modulo P the joint probability is

    2/φ(64gD M P) · ∏_{r|a, r prime}(1−1/(r−1))
        + O(2^{ω(a)} (l³/√Y)^4).                                    (6)

Indeed `64gD,M,P,rad(a)` are pairwise coprime and a odd. Each divisor prime of a forbids one unit class for Q. Modulo `64gD` the required class has `ψ_g=1` since `ψ_g(ℓ)=−1`; there is no other condition from that character. For any resulting modulus the probability of one such allowed class is `2/φ(modulus)+O((l³/√Y)^4)`: in multiplicative orthogonality the principal character and `ψ_g` are identically one on the sample, every other mean on one prime is `O(l³/√Y)` by GRH (project by `ψ_g`, use partial summation; all moduli polynomial in ℓ and the sample has size `≫Y/log Y`). This proves (6) by inclusion–exclusion. The error is `ℓ^{−3/2}R^{−5+o(1)}` by the divisor bound, whereas the main term is `≥ℓ^{−3/2}R^{−2−o(1)}` by `M≤2Y₀R` and Mertens. Thus even in the independent case the error is negligible. In both cases `m=ℓPQ=ℓ⁴R^{10+o(1)}=ℓ^{4+o(1)}`. Choices exist, and **conditional** on the requirements Q mod P has point probabilities `(1+o(1))/φ(P)` uniformly. We have (1), including the gcd condition by (5).

Finally use the uniform roots of `b²≡−4pg mod m` (each factor admits unit roots by the signs of ℓ and the primes of PQ). For `(B,v)=(32gD,16gD)` or `(4g,2g)` consider the representatives `z′/m∈[0,1)` with `z′≡(b−v)/B mod m`. For each frequency `1≤i≤E^{20}` the absolute Fourier coefficient is at most

    ∏_{r|P, r prime}|cos(2π i t_r (B·(m/r))^{−1}/r)|

by independent signs and CRT, with `t_r` any fixed unit root at r and inverse taken mod r. Averaging this bound over Q using (6) gives `≤(1+o(1))2^{−(J₀−o(J₀))/2}`: under uniform units mod P the local inverses are independent, their cosine second moments are `≤1/2` except at the `O(√l/log l)` primes dividing i. Markov at `E^{−100}` and a union bound over frequencies and shapes yield one m with discrepancy `O(E^{−20})` in both by Erdős–Turán.

Taking actual `b=v+B z′`, the target interval of (2) in normalized coordinates has length `H/(E² B m)≥E^{−4}` and lies inside `[0,1)` for large ℓ. Thus a fraction `≫E^{−4}` of the roots works. With signs frozen outside P, at most one such b in the subcube of `2^{J₀}` choices can meet `ℓ²|b²+4pg`: two would differ by a multiple of `ℓ m/P>m` by Hensel, impossible inside the interval. This deletion still leaves `≥E^{600}` choices per requested shape. This proves (2), not the `w|J` condition of §1.

## 5. A shorter second label if g may be selected afterwards

**Theorem.** For the same p,ℓ and any prescribed `1≤D≤E` as above, we can achieve (1)–(2) for *both* shapes, replacing the size of m in (1) and the requirements on g by

    m=ℓ M^{3/2} R^{20+o(1)} ≤ ℓ^{13/4+o(1)},
    g squarefree,  g≡3 mod 4,  (g,D)=1,  g=E^{o(1)},
    ℓ∥m,     χ(r)=1 for every prime r|m/ℓ.                              (7)

Thus §1's conclusions about the two direct levels and the further standard lift still apply. The label n and its orientation at M are chosen first. After m is fixed, there are multiple possible g's by a rank argument; below we only need one. Choose a correcting g before either b. In particular g need not be a prime, and the bound `g≤2l¹⁰` is **not** asserted here.

Use §3 with auxiliary parameter 1 in place of its g (that part never requires its sign). In the independent case choose q to be the **least** negative prime above ℓ. Put

    X=M^{3/4}R¹⁰,      Z=exp(l^.98),      s=⌈l^.1⌉.

We have `ℓ≤M≤2Y₀R=2ℓ^{3/2}R²`. In the shared case `M=ℓ^{3/2}R^{o(1)}`, hence `2X<Y₀` and `m=ℓ^{13/4}R^{20+o(1)}` by (7). In the independent case `qR<M=qr≤2Rq` so `2X≤2^{7/4}q^{3/4}R^{43/4}<q`, since `q>ℓ` and `R=ℓ^{o(1)}`. Here (7) gives `m=ℓq^{3/2}R^{43/2+o(1)}≤ℓ^{13/4}R^{23+o(1)}`. Thus **every** prime through `2X`, except ℓ, has positive χ. This is the reason to use two factors of size X rather than an arbitrary integer of size `X²`.

Choose a bank B consisting of the product of s distinct primes `h≡3 mod 4` in `(l¹⁰,2l¹⁰]`, avoiding divisors of `2GDM` and with **both** signs `(h/ℓ)` present (GRH as in §1). Choose `J₀=⌈1000√l⌉` distinct primes r in

    (exp(l^.2), 2 exp(l^.2)],    r≡1 mod 4,    (h/r)=1 for all h|B prime,

omitting divisors of `2GDM`. This uses the GRH log-weighted prime bound on the `2^{s+1}`-term character projector of absolute coefficient sum one: the signs are independent by CRT and reciprocity. Its main proportion `2^{−s−1}` leaves ample primes, since the nonprincipal log-weight error is `O(exp(l^.2/2) l²)` and only `O(l)` primes are excluded. Write P for their product. Then `B=E^{o(1)}`, `P=exp(O(l^.7))=R^{o(1)}` and the primes of P are split for **every** corrected `−pg` with `g|B`.

Seek ordered integer pairs

    X<x,y≤2X,   Q=xy,    m=ℓP Q,
    m≡−1 mod 64BD,    m≡4H₀−1 mod M,
    (Q,ℓ)=1,    (m+1,a)=1,    Q free of primes ≤Z.                     (8)

The congruences are one unit class `Q≡γ mod C`, `C=64BD M=M R^{o(1)}`. All restrictions are on the **same pair**; no inference is made from the distribution of unrelated shifts.

### Counting in progressions

We use this standard consequence of the composite-modulus Weil–Estermann bound (T. Estermann, *On Kloosterman's sum*, Mathematika **8** (1961), 83–86). If u and v run over two intervals of consecutive indices on progressions of unit step modulo c (that is, each step is coprime to c), of cardinalities U,V, the count `uv≡β mod c` for any unit β is

    UV φ(c)/c² + O((√c+(U+V)/c)c^{o(1)}).                            (9)

Here the `c^{o(1)}` can be taken `O(τ(c)² log²(2c))`. Indeed expand the two progression counts by additive Fourier inversion on the residues, giving Kloosterman sums. For nonzero frequencies the absolute normalized coefficients are `≪1/|j|` in least absolute frequency after multiplying by the unit step. Thus the sum on nonzero frequencies divisible by a divisor d of c is `≪log(2c)/d`. For two nonzero frequencies use `τ(c)√c` times the square root of the common gcd with c, summing over divisors d of that gcd at cost `∑d^{−3/2}` apart from logs. A single zero frequency contributes its normalized length times a Ramanujan sum, bounded by the gcd with c, giving the other error terms. This works also for intervals longer than c. In our applications `c=M R^{o(1)}` so these divisor and log losses are `R^{o(1)}`.

There are `≫X²/(C l⁴)` pairs in (8). Indeed at each prime `r≤Z` not dividing C, remove classes `r|xy` and also `ℓP xy≡−1 mod r` if `r|a`. No prime of C divides a. The densities are `2/r−1/r²` and `3/r−2/r²` respectively (the latter **total** when `r|a`, since a is coprime to `ℓP`). All are below one; they are multiplicative on squarefree moduli by CRT. For a modulus d composed of sieve primes, `(d,C)=1`, count the at most `d²` pairs of residue classes by (9) with steps d. The main term is the product density times `X²φ(C)/C²`, with rounding errors absorbed by (9). Through level `exp(l^.99)` the summed remainder is `≤√M R^{o(1)}` since `X/C=o(1)` and even the sum of the `d²` costs is `R^{o(1)}`. The fundamental lemma applies in dimension three (`≤3/r`, the finitely many small primes treated separately, Mertens, level divided on the log scale by `log Z` tends to infinity). It gives the stated lower order using `φ(C)/C≫1/l`, a sieve product `≫l^{−3}` and `X²/C=√M R^{20+o(1)}`.

At this point each Q has at most `exp(O(l^.02))` factorizations since `Ω(Q)≤log(4X²)/log Z`. For `r|a` above Z or `r=ℓ`, the remaining forbidden progression costs `O(X²/(Cr)+1)` **integers** Q by CRT with C. Thus over all such primes even the ordered-pair loss is negligible. This proves the claimed supply.

## 6. Excluding all defective sign profiles under that measure

For odd f coprime to B let `v(f)=((h/f))_{h|B prime}`, a sign vector with componentwise multiplication. Put `e=v(ℓ)` and `j` the constant minus vector; they are independent by construction. Since `m≡−1 mod 4B`, reciprocity gives `v(m)=1`, and `v(P)=1`. Hence

    v(Q)=e.

We can discard all pairs for which **any** divisor `1<f<Q` has `v(f)∈{1,j,e,je}`, with loss `o(X²/(C l⁴))`. By taking a complement we need only `Z<f≤2X`. Reciprocity restricts f to at most `4·2^{−s}φ(B)` classes modulo B: changing the odd class of f modulo four multiplies the profile by j, which preserves the forbidden set. We give the count since the cost of the large divisors is different from the cost of testing each f separately.

* Through `f≤M^.4` we have `f<X²/C` eventually. With `(f,C)=1`, the number of Q is `O(X²/(Cf))` by CRT; nonunits at C do not occur. In each dyad the harmonic sum over the allowed f is `O(2^{−s})` by counting periods (`Z>B`). Hence this loss in integers Q is `O(l 2^{−s} X²/C)`.
* On a dyad `F<f≤2F` with `M^.4/2≤F≤2X` write `Q=f t`, `1≤t≤4X²/F`. Once f's class modulo B is specified, t's class is fixed by γ. Apply (9) to the two progressions with step B modulo `C/B=64DM`. Their cardinalities are `O(F/B)` and `O(X²/(FB))`; the larger is `O(M^{1.1}R^{20})` and hence the error costs `√M R^{o(1)}` even summed over all classes and dyads. The main term per dyad summed over the permitted classes is `O(2^{−s}X²/C)`. This upper bound counts arbitrary t and f without any restriction on their factorization.

Returning to pairs that survived (8) costs only `exp(O(l^.02))` per Q, affordable against both `2^{−s}` and `R^{−20+o(1)}`. This proves the deletion. In particular Q is squarefree: the product of its primes of odd exponent is nontrivial since `v(Q)=e≠1` and cannot be a proper divisor.

Now the rows `j,e,v(r)` at primes `r|Q` have the **single** relation `∏_{r|Q}v(r)=e`: all others reduce to a forbidden proper product or a relation on j,e. Select `g|B` by choosing the corresponding columns to give `−1` on j (odd number of factors, so `g≡3 mod 4`), and `(g/r)=(−p/r)` at ℓ and all `r|Q`. The targets respect the only relation since `(−p/m)=1` by `χ(m)=−1`, `m≡3 mod 4`, and every prime of P gives `+1`. The rank is at most `2+Ω(Q)≪l^.02+1`; in particular multiple choices of g exist. The local roots of `−4pg` at all prime powers of m are now available. This step uses a bank chosen before m but a correcting divisor chosen **after** it, not full generation in place of a terminal divisor.

## 7. Root positions with adaptive g

Under the uniform law on the ordered pairs surviving §6, each unit residue of Q modulo P has probability

    ≪ l⁴ exp(O(l^.02)) / P.

Indeed count integers Q in that class and `γ mod C` by CRT (`X²/C≫P`), then use the same rough multiplicity and lower count as above. Q is a unit at P by (8). In §4's cosine products take **all** `g|B`, for both shapes. The required local roots at P exist even before selection of g. Against independent uniform units modulo P, the expectation of each product for `1≤i≤E^{20}` is at most `2^{−(J₀−o(J₀))/2}` as before; here every prime of P exceeds `exp(l^.2)`, so only `O(l^.3)` divide i. The preceding point bound loses at most `l⁴ exp(O(l^.02))` up to an absolute constant. The union over the `2^s` candidates for g costs `E^{o(1)}`. Thus the Markov and Erdős–Turán estimates of §4 still give a single pair with discrepancy `O(E^{−20})` for both shapes of **every admissible** g. The interval length is again `≥E^{−4}` by `g=E^{o(1)}`, and the same Hensel deletion works since `P<ℓ`. We obtain (2) and (7).

**Residual problem.** A size gain in the second label does not make the many b's into different independent tries on the final divisor. At fixed m and g the old second denominator is fixed. Even in the standard branch `w|J` needs an actual factor of `(m+1)/(64gD)` at a specified root, not just the short range and signs proved here. Nor does the separate negative prime forced in §1 automatically have its class modulo b.
