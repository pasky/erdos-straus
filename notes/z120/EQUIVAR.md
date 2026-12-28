# z120 EQUIVAR — marked vectors and a quadratic-field leading-term test

## §0

Result: Individual odd-twist readings determine integral completability where integral images can fail; in a second pass, a noncancelling quadratic-field coefficient test on `REGULATOR.md`'s pencil separates a short rational direction from twist rank, with a sharp exponent 1/2 for the auxiliary near-floor height supply.

Label: PROVED (finite algebra; §2 rel. elliptic heights and Nagell–Lutz; §4 rel. standard elliptic local factors, Hasse, modularity, Kummer theory, Chebotarev, Hoeffding, fixed-AP PNT and Dirichlet; §5 rel. Dirichlet GRH, smooth explicit formula, Mertens and linear sieve; §§6–7 rel. Dirichlet, Linnik, BV, BT, Mertens, linear and higher-dimensional sieves and the `../z111/STEER.md` §4 clean subsequence input). CERTIFIED (finite examples, §8). CONDITIONAL on Dickson only for the indicated infinite complete-window extensions. Assessment for manuscript transfers.

Scope: Tests and obstructions at specified windows, **not ES or positivity at every prime**. The calibrated central statistic is a ratio with and without punctures. Its local evaluation is elementary; for the products of elliptic curves used here continuation is available classically. The common instrument in §4 can be fixed before p is given, but selecting the readings uses the actual factorization; neither the external manuscripts nor the test supplies a successful window.

Second pass (§§9–13, separate from §§1–8): PROVED rel. `REGULATOR.md` at `08b16ed24` §§2–6,10,12–13 (including its sieved k supply only where cited), standard elliptic heights, reduction, Kummer theory, modular quadratic twist sign, divisor bounds and elementary geometry of numbers. The analytic implication is CONDITIONAL on the stated 387 rank, finiteness and leading-coefficient inputs; finite arithmetic §13 CERTIFIED, one engine only. No universal leading-term estimate, no ES proof or disproof.

Review: cross-model (Opus 5.5, scoped to the sections audited at `4e3cc6b04`: [EQUIVAR](../../data/z120/xreview/REVIEW_EQUIVAR_OPUS.md)).

> **Erratum (z120, Dec 28):**
>
> * §§9–13: METHOD-CX / NULL, not an independent target. Use REGULATOR F, G, (10),(19) and §14 descent as interfaces. Under the stated VII hypotheses either success of (10) already forces rank two over ℚ and μ<(1+c)A, hence eventual success in REGULATOR (28). With the H(U) normalization the infimum μ/A does not vary with D; otherwise H(v₀)/B_D≥1.
> * The 4/3 improvement is to B_D, not the threshold for μ. Outside the exceptional set H(v₀)>(4/3)M makes the M−1 test vacuous; even the new test requires H(v₀)<1.467M for c≤.1, still in (11)’s sparse range.
> * For μ≥A use REGULATOR §4’s positive lower margin extended by continuity to sufficiently small δ.
> * In §6 shift **both** signs by t. In §4 the instrument is fixed but the b_j depend on the factorization.


Triage: METHOD-CX (§§1–8); METHOD-CX / scoped lower-tail restriction (§§9–13), not a new unconditional ES target

STATUS delta: none

## 1. Route and screens

Fix a prime p ≡ 1 (8), a prime q ≡ 3 (4) below p, x=(p+q)/4. Take **any** packet N dividing px, with G=(ℤ/q)×, t=−1. For the full test take N=px. For a Type II test take N dividing x. Opposite divisors a,b of N, after cancellation, have ab|px, and give

    y=(px/b)(a+b)/q,   z=(px/a)(a+b)/q,   1/x+1/y+1/z=4/p.

Conversely a completion gives (qy−px)(qz−px)=(px)², hence such a pair in the full packet, by reducing (qy−px)/(px). See `../z84/SUMPROD_EXPAND.md` §1. Write g₁,…,gₙ for the prime factors of N with repetitions, reduced in G; n=Ω(N). Use each occurrence once, independently. Define

    D=∏ᵢ(1+[gᵢ]) in ℤ[G],    *=inversion.

These are binary choices, not uniform divisor weights when there are powers. Support is unchanged. We want [t] in DD*, equivalently t as a product of the letters with exponents 0,±1. A hit gives an actual triple, even if the detector does not name a,b: the finite list can then be searched. Call q forced if (p/q)=−1, which supplies a negative label but not necessarily a hit.

| Screen | Boundary |
|---|---|
| F1 odd squares | At coprime windows for an odd square in place of p, every prime of x is positive in the Jacobi sign by reciprocity and the supplement at 2; the square as one letter is positive. No opposition or forced q. Not a claim against scaled solutions. |
| F2 numerator 8 | q ≡ 3 (8) in the large supply and trades below, so (p+q)/8 is not integral. The group test alone is numerator-blind. Full smallest-coordinate checks at 11,17,131,241 in §8. |
| F3 composite controls | No prime inference for composite inputs; 4545 passes no coprime Type II test in §8. |
| F4 restricted controls | No forced success on (★), a particular prime-offset line, or `II₁ ∪ I_q`. We check an actual q for each of the 14 (★) zeros and 3361; the 2521 control also enters the sharpness example. |

`FRONTIER.md` §§2–4,7: no averaging in p for the transfer, no two-sided asymptotic or power-scale main term, no reflection, descent or relaxation. Actual classes of large factors enter, with the original exponent limits. Growing q and auxiliary dimension are allowed. The positive input not supplied is a **one-sided** separation of at least one measured vector from the missed packets. This is the B2 step, not an inference from any of B1, B3–6 or a statement about weak arithmetic. Compare `../z103/FOURIER.md` §§1–3, `../z112/GAIN2.md` §4 and `../z117/CAT4.md` §9; in particular the elementary even-minus-odd energy formula is **not** new. `../z117/MACH386.md` §8's inversions cannot toggle this signed test. Here the operator itself will change by a nontrivial unit, without translating the target.

## 2. What the manuscripts supply, and what to measure instead

**Static readings, unverified claims.** VI, VII, VIII refer to the Dec 25 `openai/math` manuscripts at `0364b3e06d1c3b91010358658966a9ae79491f15`, by lines of `paper6.tex`, `paper7.tex`, `paper8.tex` in the z120 cache (`papers` index). `lean/docs/387.md` distinguishes the untwisted number-field leading coefficient comparator from `EquivariantBSDRank` (order of the Artin twist at 1, **not** its leading coefficient). No independent check of 387 assumed. The Dec 20 check of 386 is different (`../z119/SWEEP.md` §3).

* **VI, Synthetic arithmetic cohomology IV**, 1884–1940, 2216–2254, 2374–2429. Opening a good prime ℓ gives a two-term differential `1−ℓ^(−z)F` on disk germs. Its degree-two cokernel counts zeros with positive real length twice multiplicity. The potential increment is `2 log|P_ℓ(ℓ^(−z))|`. A simple zero is not a zero of a positive integral coordinate. In the normalization z=s−1 the factor is a **unit** at zero: eigenvalues on the good homology have modulus ℓ^(−1/2), not 1. The undetected-factor example in VI also cautions against recovering an entire potential from just deletion laws and central data.
* **VII, BSD for abelian varieties over number fields**, 3459–3566, 3999–4008, 4620–4641, 5332–5353, 5542–5609. The score energy is a threshold integral of maxima over subobjects; for simultaneous coordinates it is the squared norm of the mean score. A positive gap from overlap of omitted digits on the near graph conflicts with averaging derivatives along a trace period at the far sinks. This requires the same source readings and the transport estimates; positivity of the energy alone is not the assertion. The resulting smooth sum runs over the primes in a window, not those dividing one prescribed x. Even 7953–8069 (many symbols) varies the prime and fixes the exponent bound on the auxiliary character group. Here the needed characters can have order q−1. Below we test the common-coordinate energy and much higher joint moments without assuming transport.
* **VIII, Artin twists**, 2577–2659, 3059–3115, 3542–3638, 3752–3808, 3869–3890. Acyclicity on each projected central fibre and the split torus give the rank singularity. For the Euler comparison they adjoin Frobenius **before** separating embeddings. Integral units and conjugation force the ranks of the joint field factors to be equal across embeddings; a fixed projector with the induced ball retains disk estimates. The central torsion formula concerns the **modulus** of a leading coefficient. A general arithmetic phase and the integral equivariant comparison remain open there (353–375, 2812). The explicit four phases in the quintic example (4802–4880) use extra modular-symbol calculations. The regular lattice calculation at 14271–14427 is for multiquadratic fields with strong local and Selmer hypotheses. We will not assume those hypotheses at cyclotomic levels. The contact criterion at 6043–6208 tests generation in a finite group and a nonsingular pairing on relations, under hypotheses including a fixed polarized variety and residual image; it does not bound the coefficients of a relation by the available valuations.

* An especially relevant device is **VIII:1199–1247, 3946–3986**. At `3/2+it` the same prime phase acts on every component. Product Fejér weights approximate chosen phases on a small prime set; distinct rational frequencies are separated by their heights. The joint range is compared with a sum of disks in the trace directions, up to bounded error for fixed data. In §4 we instead need **sub-unit absolute precision** at 1 on varying data. We realize simultaneous phases by Galois conjugation, on an entire omission set, retaining all first terms of interest and cancelling harmonics 1–3 on the others. This is a new finite construction, not a uniform-in-the-variety extrapolation from that claim.

**A genuine height reading (PROVED).** Use the point in one coordinate of a Weil restriction as in VIII:4802–4822, but let K=ℚ(ζ_q), A=Res_{K/ℚ} E_K for E: y²=x³−2, and P=(3,5) of infinite order (Nagell–Lutz). In A(K)=∏_G E(K) take P at the identity, zero elsewhere, denoting this point by v. Its translates give an actual regular ℤ[G] lattice; it need not exhaust the Mordell–Weil lattice. Use the product polarization and normalize the height pairing by the squared length of v, so the orbit is orthonormal. Then

    ⟨Dv,tDv⟩ = [t](DD*) = |G|⁻¹ Σ_χ χ(t) |χ(D)|².             (1)

The pairing is **nonnegative by the marked coefficients**, not because a positive definite form pairs any two vectors nonnegatively. The equivariant order and the actual L-function of A on any fixed idempotent image do not distinguish generators of the same image. Even the integral sublattice and its height form, not just its index or regulator (VIII:1874–1918), will agree in §6. The individual vector matters. Conversely, losing phases is less damaging than losing individual magnitudes: (1) needs no phase, and in fact we can throw away the even characters (§3).

## 3. Odd components alone: sharp log resolution without a phase

**Theorem (PROVED).** Put m=(q−1)/2. Give n and, for each orbit of odd characters under Galois conjugacy, either the zero flag `χ(D)=0`, or

1. the exact product of `|χ(D)|` over that orbit;
2. estimates of `log|χ(D)|` with **mean absolute error** over that orbit strictly less than `(log φ)/2`, where `φ=(1+√5)/2`.

This determines hit versus miss. There are no even data, no orientations of the letters, no accuracy growing with n, and no multiplicative-independence assumption. The strict error threshold is sharp, even on complete Type II windows at primes 1 mod 840. These are measurements of the **marked endomorphism**, not assertions about leading coefficients of L(A,χ,s). §4 gives a different reading by actual central deletions.

**Proof.** Write G=C₂ × C_m by the quadratic sign and a generator of its kernel, and write the letters as `(s_i,a_i)` with `s_i=±1`, `0≤a_i<m`. Set

    Z(X)=∏ᵢ(1+s_i X^{a_i}) mod (X^m−1).

Its coefficient at j is the difference of the two sign counts there. There is a hit iff `‖Z‖₁ < 2ⁿ`. The odd values are exactly Z on m-th roots. The orbits are indexed by d|m, the order of the argument. Orbit d is active (nonzero) iff no negative letter has d|a_i, hence activity persists on passing to multiples dividing m. If no orbit is active the test is immediate.

Compare two packets satisfying the data, with polynomials Z and W. In each active orbit their ratio at a primitive d-th root is a unit. Indeed the ideal of each nonzero `1±ζ_d^a` is invariant under every automorphism: taking a coprime **odd** power preserves the ideal by polynomial divisibility in both directions. The products have equal absolute norms, so equal valuations at all places over each prime (transitivity). Thus u, the ratio times its conjugate, is a totally positive unit. If u≠1 put `b=mean |log σu|` over the embeddings. By the product formula for u and the integral nonzero norm of u−1,

    0 ≤ mean log|σu−1| ≤ b/2 + log(1−exp(−b)).

Here use concavity of `log(1−exp(−x))`. Thus `b≥2 log φ` (the elementary totally real height gap). But the common estimates give `b<2 log φ`. So the magnitudes agree exactly.

**Gluing signs, including prime powers.** For any primitive d-th root ξ in an active orbit, conjugating the product gives `Z(ξ)=(∏ s_i) ξ^{Σ a_i} overline{Z(ξ)}`, and likewise for W. The total signs coincide: otherwise the square of the ratio would be minus an odd-order root of unity, impossible in an odd cyclotomic field (it would contain i). Fix u modulo m with 2u the difference of the two exponent sums. Then

    W(ξ)=ε_d ξ^u Z(ξ),    ε_d=±1,

where the sign is common on the orbit. We claim `ε_d=ε_{d/r}` whenever r is prime dividing d and both orbits are active. Write d=r^b f, (r,f)=1, and take ξ=λ η_b, with λ primitive of order f and η_j primitive of order r^j, `η_{b−1}=η_b^r`. Compare with `λ η_{b−1}` at the lower order. Work at a place over r. Factors other than the negatives with f|a_i are units with the same reduction at the two arguments: λ retains its order, r odd. For such an exceptional negative, `v=v_r(a_i)≤b−2` by activity downstairs, so there are none when b=1. For j=b−1,b,

    (1−η_j^{a_i})/(1−η_j)^{r^v} reduces to a_i/r^v mod the place.

Indeed expand the r^v-th power first; the intermediate binomial coefficients are divisible by r, of order φ_E(r^j)=r^{j−1}(r−1) in units of `1−η_j` (φ_E denotes Euler's totient). Then take the remaining prime-to-r power. Thus at both orders each product, divided by `(1−η_j)` raised to the sum of those r^v, reduces to the **same nonzero element**. The sums for W and Z agree by the equality at the upper order. Reducing the normalized equations proves the sign claim since r is odd. Connecting all active d to m proves `W=±X^u Z` in the cyclic ring, hence equality of the ℓ¹ norms. ∎

This is identification, not efficiency: one can compare finitely many candidate multisets with these strict margins.

**Sharpness.** At q=11 take `p=12r−11` with `(p,r)=(128521,10711)` or `(2521,211)`. Then x=3r; use 3 as the order-five generator. The r residues are `−3,−9`. For N=x we get `(1+X)(1−X)` and `(1+X)(1−X²)`, with ℓ¹ norms 2 and 4. At 1 both vanish. At primitive fifth roots their ratio in the second-to-first direction is `1+X`, of norm one and log modulus `±log φ`. Midpoint estimates at the endpoint permit opposite answers. For these primes even including the p-axis gives respectively hit and miss, though that is not the sharp-error example.

The norm input cannot just be dropped at this tolerance. At q=7 take generator 2 of the squares, and compare `Z=4(1−X)` with `W=(1−X)²(1−X⁻¹)` in the order-three ring. Both use three letters, have the same total class and vanish at 1. Yet `‖Z‖₁=8`, `‖W‖₁=6`, and the modulus ratio at both primitive roots is 4/3, below φ. These lists are actual subpackets by CRT and Dirichlet as in §6, without requiring the forced sign at 7.

## 4. A single central deletion ratio with a real integral lift

At s=1 a literal factor `1+χ(g)` could vanish and is **not** an inverse local elliptic factor. Even nonsplit multiplicative reduction would give `1+χ(g)/ℓ` for g=ℓ, and dropping that weight is not a valid equality. We instead calibrate the first term of the **logarithm**, uniformly for a whole list of windows at a prescribed prime. No assertion identifying D with an Euler factor is needed.

**Theorem (PROVED in terms of local factors).** For one window as in §1 with n≥1, there is an abelian variety B/ℚ of dimension at most `3 max_{ℓ|N} v_ℓ(N)√ℓ`, a product of quadratic twists of one elliptic curve, and a set S of primes dividing N, such that the following real data suffice:

* n, the prime occurrences in N through `(64n)²`, and
* measurements, indexed by odd characters χ of G, of

      Λ_χ = log |L^{S,*}(B,χ)/L^*(B,χ)|,                       (2)

  with mean absolute error ≤1/3. Here `L^{S,*}/L^*` means the ratio of leading coefficients at 1 with and without omission of S, hence just the product of inverse local factors there. The orders of the two germs always agree.

Here and below the **error is on logs**. If `m>1` has least prime factor `>4n`, **one Galois orbit** suffices: the faithful χ, with the same mean error promise on that orbit. This does not mean one complex number. If the least factor is `>64n+1` it suffices to sample `O(n² log(2m))` of those characters with RMS error ≤1/3; the sampling set can be chosen knowing only n,m. Repeated samples are allowed. The true answer is for the original integral packet, not for unbounded powers.

**Construction.** Let S be the primes ℓ of N above the cutoff and `e_ℓ=v_ℓ(N)`. At each choose an elliptic curve over the residue field of trace `a_ℓ` with `√(ℓ−1)≤|a_ℓ|≤2√ℓ`. For the lower bound average the squared character sum for `X³+aX+b` over the two independent coefficients: at distinct abscissae the two values are independent, so the average is ℓ−1. Singular cubics give absolute sums at most one by removing the square factor. Hasse gives the upper bound. CRT lifts one equation E over ℚ with all these good reductions. Set

    w_ℓ = nearest integer to 2 e_ℓ ℓ / |a_ℓ|,   W=max w_ℓ.

Take W quadratic twists of E. At ℓ, for `j≤w_ℓ` prescribe that twist j have trace `−|a_ℓ|`; for `j>w_ℓ` make its quadratic character ramified. These are simultaneous CRT prescriptions (a chosen nonzero square class, or valuation exactly one; positive representatives are possible). Take B their product. A ramified twist has no inertia invariants here since E has good reduction and χ is unramified at ℓ. Thus the active factors in (2) at ℓ are w_ℓ copies of

    1+|a_ℓ| z/ℓ+z²/ℓ,   z=χ(ℓ) or its inverse.

Inversion is immaterial for real parts. This uses precisely the **tensor before inertia** convention in VIII:2598–2615. We have `w_ℓ≤3 e_ℓ√ℓ`. If S is empty use the empty product and just the known small terms.

Write `F(χ)=Σ_i (χ(g_i)+χ(g_i)⁻¹)` and `F_small` for the supplied small part. The terms of log modulus beyond the first per copy cost at most `2 Σ_{j≥2} ℓ^{−j/2}/j ≤ 2/ℓ`. Including rounding,

    |Λ_χ + F_small(χ) − F(χ)| ≤ Σ_{ℓ∈S} 7 e_ℓ/√ℓ ≤ 7/64.      (3)

Thus even with the stated measurement error the mean error for F is `<1/2`.

**Decoding.** Write each letter as `(s_i,a_i)` as in §3. Define an integer histogram on C_m

    C = Σ_i s_i ([a_i]+[−a_i]).

Its transform at ψ is F at the odd lift `(−,ψ)`. With all odd characters, invert and round: every coefficient error is <1/2. If `‖C‖₁<2n`, some two opposite signs are at equal or inverse projected residues, already an allowed ratio or product giving t. If equality holds we recover the full list up to permutation and inverting individual letters (halve the multiplicity at zero). Those operations preserve the exact signed box. Thus this recovers even a hit **requiring more than two occurrences**, not just a pair certificate. The search for opposite divisors of the original N is justified by §1.

For faithful χ, consider two possible histograms. Their difference has support size ≤4n. The columns `ζ_m^{ka}` indexed by a, on uniform k coprime to m, have squared norm 1 and off-diagonal inner products of absolute value ≤`1/(P⁻(m)−1)` by the Ramanujan sum (the ratio is `μ(h)/φ_E(h)` for `h=ord(ζ_m^{a−b})`). Hence the relevant Gram matrix is strictly diagonally dominant. If the difference is nonzero its values there are conjugate nonzero algebraic integers. The mean absolute value is ≥1 by the norm. This contradicts two errors each <1/2. For the sample form choose independent uniform k; by Hoeffding on the real and imaginary parts and a union bound, `O(n² log(2m))` samples suffice with positive probability to approximate every off-diagonal entry within `1/(64n)`. Hence each relevant least eigenvalue exceeds 7/8, and a nonzero integer difference has RMS `≥√(7/8)>2(1/3+7/64)`. This is a uniform finite sampling statement, not an independence assumption about factorizations. ∎

**Arbitrary q, if all odd characters are available.** The all-odd inverse and the sample variant (sample all odd characters, not just faithful ones) also hold for composite q≡3 (4) below p. The Jacobi sign splits off t, replace C_m by its kernel H, and halve the multiplicity at **each** self-inverse element of H. The full Gram matrix is the identity by orthogonality, so the same sampling proof uses `O(n² log(2|H|))` samples without roughness. This is not a phase-gluing claim for §3 on noncyclic groups.

### One common instrument, fixed before the input (PROVED)

For all sufficiently large X, one B of dimension `O(√X)`, one S and one auxiliary Dirichlet character θ suffice **simultaneously** for every prime p≤X as in §1, every prime q there, and every packet N. Give the small occurrences through `R=(256 H²)²`, `H=⌈2 log₂ X⌉` (base 2). In (3), replace Λ_χ by the average of four readings (2) at `χ θ^{b_j}`, where the b_j are units modulo the order of θ. For each packet the **same four powers** work for all χ. If q itself lies in S, first subtract its known local log increment from each reading (this correction vanishes for faithful χ). In particular at fixed q all the faithful readings, even for different p, belong to a single Galois orbit. The error promises are on the selected readings, not on the ambient orbit as a whole. There is no small conductor claim.

Use all primes `R<ℓ≤X` as S. Build B as before but put `k_ℓ=⌊log X/log ℓ⌋` in place of `e_ℓ` in w_ℓ. Every actual prime power of N is ≤X (p and x are coprime), and `k_ℓ√ℓ≪√X`. Away from q the inactive copies remain killed at ℓ by their own quadratic ramification; θ will be unramified throughout S. Choose distinct primes `M_ℓ>X³`, `M=∏ M_ℓ`. We can choose θ of order M with `θ(ℓ)` primitive of order M_ℓ for each ℓ. Indeed in ℚ(ζ_M) the primes in S are independent modulo M-th powers by valuations since they are unramified. In the Kummer extension by their M-th roots, prescribe these multipliers on the roots and apply Chebotarev over ℚ to the conjugacy class of that element. Choose an auxiliary rational prime >X and outside M with this class and a place giving this element. It splits completely in ℚ(ζ_M). Raising to `(Norm(place in the cyclotomic field)−1)/M` in that residue field gives θ after identifying the roots of unity. This construction may use an enormous auxiliary prime; no uniform Chebotarev estimate or effective low-height supply is used.

At retained ℓ (i.e. e_ℓ>0), take four desired phases, twice each of the conjugate points of real part `e_ℓ/k_ℓ`. At every other ℓ take the four fourth roots of unity. For j=1,…,4 approximate the j-th desired phase at every ℓ by `θ(ℓ)^{b_j}` to angle `≤2π/M_ℓ` with b_j a unit, by CRT. This is an actual arithmetic version of simultaneous phase selection, not a free phase per embedding. The choices use only the exponents e_ℓ, not the character χ. Since M is coprime to q−1, the orbit assertion also follows by CRT.

For the exact desired phases, (3)'s first-term calculation at retained primes costs at most `7 Σ_{e_ℓ>0} k_ℓ/√ℓ ≤7 H²/√R`. At the remaining primes the first three harmonics of the local log vanish in the average, leaving at most `1/ℓ²` per copy by geometric summation. Their total is `≤3H Σ_{l>R} l^{−3/2} ≤ 6H/√R` (integer sum). Here skip ℓ=q: q∤N and we explicitly remove its known local term when present. Its ramification could cancel that of an inactive quadratic copy, but not for faithful χ when q>R since χ then has order >2 on inertia. The total phase rounding costs `O(H/X²)` since the angular derivative per active copy is bounded by `2/(√ℓ−1)`. These errors together are `<7/64`. In particular a common S works in §5 on the polylogarithmic menu by raising R to at least twice its upper scale.

**Global meaning.** For these twists only, no 387 assertion is required to interpret the ratio globally. For each elliptic factor, modularity over ℚ gives the finite L-series with all local factors. Twisting the coefficients by the primitive Dirichlet character (or its inverse for the Frobenius convention) gives continuation near 1 by the Mellin transform: the Gauss sum expression is a finite sum of rational translates of a cusp form, exponentially small at infinity and, up to a power of y, as y→0 at the rational cusps. This series omits primes ramified in the character. Restoring any missing full local factors is regular and nonzero near 1: the reciprocal roots on inertia invariants have moduli ≤√ℓ, as is also seen after a local extension killing the character and giving semistable reduction (take the corresponding Frobenius power on the original invariant subspace). Products and omissions therefore have nonzero leading terms. This argument does not give a rank formula.

**Scale is necessary for this normalization.** For one omitted good prime ℓ, dimension D, the change in log modulus at 1 is at most `2D (−log(1−ℓ^(−1/2)))` by Weil, also with a one-dimensional twist unramified there. The same bound follows for elliptic factors at bad reduction from their local polynomials. Thus a normalized order-one response at a singleton large prime costs `Ω(√ℓ)` total dimension in this unscaled deletion method. Concretely, at q=11 take one prime ℓ in the class −1 and another ℓ′ in the class −3, both in `[Y,2Y]`, by fixed-AP PNT. CRT and Dirichlet realize them in one x with p≡1 (840) and e.g. p≡2 mod 11. The two one-letter packets have opposite answers, but **all** such log readings on the respective singletons with `D=o(√Y)` are compatible with measurements identically zero at fixed absolute tolerance. The packet data n and the empty small lists agree. No barrier to using the names of the primes, unbounded scaling or higher precision is claimed.

**Actual non-pair calibration (§8).** At `p=188943058921`, q=227, `x=3·70001·224929`, use N=x. Modulo 227 the logs to base 2 are 46,110,43. No one- or two-letter hit exists, even after adding p. The only signed hit up to reversal uses `3·70001` against `224929`. For `Y²=X³+X+b` take b=1,2 at the two large primes, with actual traces 444,−622, hence w=315,723. The small term is 3. Here m=113 so the one-orbit reading applies. The large-prime valuations and analytic precisions are paid explicitly; no global L-value numerical evaluation is asserted.

## 5. How many test levels are available at one input?

**PROVED relative to Dirichlet GRH** as scoped in `../../STATUS.md` §1B (unrefereed), smooth explicit formula, Mertens and the dimension-one linear sieve. For every fixed ε>0, every sufficiently large p≡1 (8), and `Q=(log p)^{6+ε}`, there are `≫_ε Q/log²Q` forced primes q in `[Q,2Q]`, q≡3 (8), at which the sampled faithful test applies even to N=px. The common instrument above works with X≥p (e.g. p in `(X/2,X]`) and cutoff raised to 2Q if necessary. No guarantee that any of these tests returns yes.

Indeed, put `L=log p`, `z=L^{1+ε/12}`, `D₀=L^{2+ε/4}`. Weight primes q by `log q` times a fixed nonnegative smooth bump of positive integral I supported in `(1,2)` at q/Q. For odd squarefree d≤D₀, impose `q≡1 mod d`, `q≡3 mod 8`, `(q/p)=−1`. The weighted mass is

    IQ/(8 φ_E(d)) + O(√Q log(pQd)).

By reciprocity this is the desired sign. To see the single log, expand the progression and sign in Dirichlet characters; the absolute coefficient sum is bounded, and the p-twisted characters are nonprincipal since d<p. The smoothed explicit formula under GRH costs `O(√Q log(pQd))` per character, summing the rapidly decreasing Mellin transform over zeros by the unit-interval zero count. Removing prime powers costs `O(√Q log²Q)` absorbed here; imprimitive omissions also fit. The sum of errors is `O(Q L^{−ε/4})`. The local densities `1/(ℓ−1)` over odd primes satisfy the usual dimension-one product estimate by Mertens. Since `log D₀/log z>2`, the lower linear sieve (standard form as in `../z84/WORD_SIGN.md` §1) leaves `≫_ε Q/log z` weight with every prime of `(q−1)/2` at least z. The cutoff z exceeds `64n+1`, since `n≤2 log₂ p` (base 2). Dividing by the maximal weight gives the claim. The prime-averaged variable was q, not p.

**Attempt at forcing by the energy.** On the odd characters a miss gives `mean F²=‖C‖₂²≥2n` by (3)'s integer target and absence of opposite signs in the same projective inverse pair. A strictly smaller value therefore wins. But this shortcut sees only very short hits; in the 227 example the mean is exactly 6. The rank comparison of VII needs a second reading of the same observations with a controlled change. The true class-dependent data are at the primes of x, not a smooth Frobenius sum over a dyadic prime interval. Even the whole list in §5 does not make the arithmetic coefficients of B fixed as p grows. In fact bounded-degree moment comparisons alone have the following obstruction.

## 6. A positive unit preserving all proper quotients, but not the hit

**Trade theorem (PROVED).** Fix a moment bound L≥1. For arbitrarily large prime q≡3 (8), there are two squarefree packets realizable simultaneously as subpackets of one x at primes p≡1 (840), `(p/q)=−1`. They have the same size, total product class and multiset of letter orders, and:

1. In **every proper quotient of G**, even the multisets of prime-factor classes agree (no labels identifying a given prime across projections). There are opposite projected divisors whenever the image of t is nontrivial. The odd character values of D outside the faithful orbit vanish.
2. In the **full** ℤ[G], `D₁=U D₀` for a unit U, `U*=U`, all `χ(U)>0`, augmentation 1. Thus the image ideals and the actual point sublattices generated by the translates of the two marks agree, also after any base change. The kernels agree. The phases at every nonzero component agree, and the magnitude products over each Galois orbit agree. After matching individual letters by order, even the principal ideals of all partial products agree.
3. For each orbit of odd χ, all joint moments of the scores `F(χ^j)` of **weighted degree** ≤L (each j nonzero costs |j| per use) agree on the two packets, where F is defined as in §4 also at even arguments. In particular these include the scalar energy when L≥2. The individual readings on the faithful orbit do not agree.
4. Packet 0 misses. Packet 1 hits, but every hit there spends **more than L** occurrences.

This is not a relabeling of the output, or just the existence of marginal hits as in `../z117/CAT4.md` §9. It is also not agreement of individual twisted leading moduli of the calibrated abelian varieties, which would contradict §4 at sufficiently rough m. Compare `../z103/FOURIER.md` §3's moment construction for a different object, the feasibility of small leakage tests.

**Construction.** First take `m=∏_{i=1}^s r_i` with s≥2 and r_i distinct odd primes sufficiently large in terms of L,s. Existence for prime q=2m+1 is detailed in §7. Write G additively as `C₂ × ∏ C_{r_i}`, t=(1;0). Choose `B=L+1`. For each corner ε of the binary s-cube take

    g_ε = (sB+|ε| mod 2 ; B+ε_1,…,B+ε_s).

Use a separate prime for each of ±g_ε and also B pairs ±h_i for every i, with `h_i=(1;e_i)` and e_i the i-th basis vector. Packet 1 replaces all g_ε by g_ε+t but leaves the h_i. Take e.g. `r_i>(10(2^s+1)+L)(B+1)`, allowing the moment expansions to use letters repeatedly.

* All products are the identity because of the inverse pairs. Packet 1 hits using the all-zero corner and −B copies of each h_i (i.e. choose B inverse letters); thus even an actual divisor has class t. Packet 0 misses: any signed sum projecting to zero in the odd part has integer sums zero in every coordinate by size, hence sign zero by summing those coordinates mod 2. In packet 1 a hit must therefore have odd total coefficient on the main cube. A sum of at most L signed letters, even with repetitions, of that parity has every odd-part coordinate of the form `kB+O(L)` with k odd and error of absolute value at most L. It cannot vanish.
* Every nontrivial quotient kernel contains t or some whole C_{r_i}. In the latter projection pair corners by toggling bit i. The h_i give t there and kill every odd nonfaithful component of D. In the original group, toggling one chosen bit matches letters with the same sign and the same order of the projection, hence with the same order in G. Each matched pair consists of coprime powers of one another, using odd powers, so the two `1+[g]` generate the same ideal by divisibility both ways.
* For the full unit claim first omit the h_i, writing D′ for the remaining product. In the faithful cyclotomic factor each `1+[g]` then has unit value: it is `1±ζ` for a primitive m-th root ζ, and `Φ_m(1)=Φ_{2m}(1)=1`. Elsewhere `D′₁=D′₀`. In `ℤ[G]≅ℤ[X]/(X^{2m}−1)` multiply `D′₁−D′₀` by an integral polynomial representing the inverse of `D′₀` in `ℤ[ζ_{2m}]`, then add 1. This gives U equal to `D′₁/D′₀` on faithful components, 1 elsewhere. Interchanging 0,1 constructs its integral inverse, since evaluation on all components is injective. Its values are strictly positive by the inverse pairs. Reinsert the common factors. This proves 2, including the orbit products since a unit has absolute norm one. The operator-change identity concerns a generator, not the assertion that U preserves the height metric. On a common regular representation the spans and inherited metrics coincide **as sublattices**, while the new generator's mixed height changes.
* To average the moments over **all** odd χ, expand a monomial. Each term is an odd character on a sum of letters with total absolute multiplicity ≤L. Only a sum trivial in the odd part contributes. A term changing sign between the packets would have odd main coefficient, excluded above. The contributions of all nonfaithful orbits agree separately by proper projection, giving the faithful moment assertion by subtraction. Individual faithful F values cannot all agree, by §4's exact decoder. Thus in particular an energy comparison on common-coordinate scores need not see the change. This does not realize the two transport graphs of VII.

Dirichlet supplies distinct prime representatives of the letters, avoiding 2,3,5,7,q. Impose p≡−q at all these primes and prescribe p≡1 (840) and a nonsquare modulo q. CRT and Dirichlet give the asserted prime realization. These are **subpackets**, not an empty full x with a successful subpacket.

**Complete-window control (CERTIFIED, §8).** A small variant already works without any conjecture on two **whole** packets of prime inputs. Use q=1787, `m=19·47`, base 2. In additive logarithms modulo 1786 use `a=470,b=570` for the two odd coordinate generators. Use the paired cube with B=1, **one extra unchanged pair** at the all-zero corner, and one pair ±h_i for each i. The two packets have 14 letters each before adjoining 3 and a last prime R. Use the lists in `scripts/z120_equivar.py`, with product T of the 14 primes and `p=12TR−1787`. In both cases `R≡128`, `p≡1536` mod 1787, `(p/1787)=−1`, p≡1 (840).

| Packet | R | p | [t](DD*) for x; for px |
|---|---:|---|---:|
| 0 | 363449123 | `139666802195218126374499714656891760665588195303620914537097600621161` | 0; 0 |
| 1 | 2145013069 | `44610612934872947533091517079368302652005053339603144089566285530921` | 12106512; 24326032 |

Properties 1 and 2 hold verbatim for both N=x and N=px by the paired cube proof, inserting the extra common letters. **Not** the long-support or moment claim: in packet 1 the primes 15287 and 16879 are opposite. The counts are ordered pairs, not distinct triples. CONDITIONAL on Dickson the control repeats infinitely: in each row allow R to run in its class modulo `70q`, asking for R and `12TR−q` prime. The two forms are admissible: at 2,5,7,q both units; at any other prime at most two forbidden residues, since a constant second form there is a unit. The input congruence and both G-classes persist.

## 7. Increasing q and simultaneous complete windows

There is a version on full prime windows not requiring the simultaneous primality of a prescribed pair. It preserves the **odd image** rather than all of 1–3. This distinction matters: in particular the unplanned number of large primes is not fixed.

**Theorem (PROVED relative to the sieve inputs below).** Fix J,L≥1. There are arbitrarily large scales P with the same J prime offsets `q_i≍_{J,L} log P` for all `2^J` strings. For each string choose a prime p≡1 (840) in `(P,2P)`. Its first J forced offsets k≡3 (4) (including composite k, Jacobi sign −1) are exactly these q_i. At each zero the **full** x_i=(p+q_i)/4 cannot be completed, even allowing p; at each one there is a Type II solution and every completion requires more than L prime occurrences in the signed product, even allowing p. At a given i the following agree across all strings:

* p mod q_i, and the fact that x_i generates G; the packets x_i are squarefree.
* For each of N=x_i and N=px_i, the principal ideal of the image of D in `ℤ[G]/([t]+1)` (equivalently the image lattice on the integral odd regular module). Every odd nonfaithful value is zero. At faithful characters the orbit product of magnitudes is fixed, and the component ideals are fixed. In particular the ratio for the two nonzero `DD*` values in the faithful cyclotomic field is a totally positive unit.

No matching of n, even spectra or all moments on these **full** packets is asserted. Unforced windows may solve ES earlier. This strengthens the type of information matched, not the number of forced offsets obstructed; see `../z116/REMDESC.md` §§21–22 for longer menus and `../z117/CAT4.md` §9 for the rough-tail switch used below.

### Choosing the offsets

For every large Q we can take J distinct primes q in `(Q/2,Q]`, q≡3 (8), q≡2 (9), q≡2 mod every prime from 5 through `2J+11`, for which `m=(q−1)/2` is squarefree with **at least two** prime factors all `≥ Q^{1/100}`. Here is a sieve verification to avoid relying on safe primes. Count pairs q,r with r prime in `[Q^{1/10},Q^{11/100}]` dividing m. For the q variable use the indicated fixed reduced class modulo M (product of these coprime moduli) and 1 modulo r. Sieve away `q≡1 mod ℓ` at primes ℓ below `Q^{1/100}` outside M, at level `Q^{1/10}`. The main mass before sieving is the dyadic li difference times `Σ_r 1/((r−1)φ_E(M)) ≫_J Q/log Q` by Mertens. For squarefree sieve divisors d the local densities are `1/(ℓ−1)`; the summed AP remainders for `Mrd` are negligible by Bombieri–Vinogradov, since the total level is `≤M Q^{21/100}`, and r is uniquely identifiable as the only prime of its size (the other primes of d are smaller). Thus the ordinary dimension-one lower linear sieve leaves `≫_J Q/log²Q` pairs. Each q contributes ≤10 choices. Removing m divisible by any `ℓ²`, `ℓ≥Q^{1/100}`, costs `O(Q^{99/100}+√Q)` integers. Also r<m. This proves the assertion and gives `2≤s≤100`, sufficient for §6, with the size bound on the r_i there valid eventually.

### Planted packets

Fix one of these q and use the two packets of §6. All ensuing counts of prescribed letters are bounded in terms of L alone, though the bounds can be large. We may scale the odd coordinates of the entire construction by a common unit modulo m. Append a single 3 (positive at q), a placeholder ρ for the rough tail and, optionally, a letter 12ρ for p. We can arrange that ρ and 3ρ generate G, the packet-0 box including 12ρ misses, and on packet 1 even including 12ρ there is no hit using ≤L occurrences.

Indeed with the placeholder and p exponents e,c in `0,±1`, and exponent a on 3, a target equation would be

    Y 3^a 12^c ρ^{e+c} = t,                                      (4)

where Y is a signed product of planted letters. First handle `e+c=0`. With `a=c=0` the prohibited cases were excluded by §6 (for packet 1 only require short Y). Otherwise `3^a 12^c` is a fixed positive rational different from 1, hence not ±1 mod q for large q. If the projection of Y to C_m is nontrivial, its power under uniform unit scaling is uniform among elements of its order, a set of size ≥`Q^{1/100}−1`; a trivial projection cannot work. Avoid the bounded collection of bad cases at once, using the same scaling in both packets. Then the equations with `e+c≠0` each forbid at most two values of ρ. Among negative ρ, a proportion `1−O(Σ_{r|m}1/r)=1−o(1)` have both ρ and 3ρ generating since 3 is positive. We can also exclude `12ρ≡−q_j mod q` for every selected q_j.

In each pattern let F_i be the product of the planted primes (not 3), all distinct, `>2Q`, `≤Q^{O(1)}`. Use Linnik with distinct tags modulo one prime of size ≍Q³ as in `../z117/CAT4.md` §9. Then `F_i≡1 mod q_i`. Set

    D_i=12 F_i,    R_i=(p+q_i)/D_i,
    W=8·9·(∏_{5≤ℓ≤Q} ℓ) ∏_i F_i²                          (prime product).

Impose one class of p modulo W: 1 mod 8,9 and at the designated small primes, `12ρ_i` at q_i, and a nonzero square avoiding every `−q_i` at remaining primes through Q (more than J choices). At each planted prime r of F_i take `p≡−q_i+r mod r²`. Then p and every R_i are units at all primes of W: at 2 and 3 the valuations removed are exact, and the planted primes are private. Also `rad(W)|W/D_i`, `log W≪_{J,L} Q`, `R_i≡ρ_i mod q_i`. The only Jacobi-forced offsets through Q are the q_i, since a negative sign needs one of these prime factors and each exceeds Q/2.

### Rough tail and odd lattice

We give the transfer details since the residues of the unplanned factors, not just roughness, matter. Use the clean subsequence input in `../z111/STEER.md` §4 (Landau–Page, standard zero-free region, smooth explicit formula and Gallagher/Bombieri log-free density (7), with the clean scales of `../z79/WILD_ES.md` §8). Namely at `P=U^A` for arbitrarily large U and sufficiently large constant A, for a fixed smooth nonnegative bump in `(1,2)` of integral I the **sum over primitive characters of conductor ≤U** of absolute errors of smoothed prime-log sums from their principal term is `<IP/5`. Take δ>0 sufficiently small in terms of A,J and `z=P^δ`. Set `Q=α log P`, α>0 so small that `W≤P^{δ/4}` for all patterns, `WU^{1/2}≤U`. Constants below may depend on J,L,A,δ.

Sieve out `p≡−q_i mod ℓ` at primes ℓ<z not dividing W. These are J distinct nonzero residues. On units the local densities are `J/(ℓ−1)` with product of surviving fractions

    V ≍ ((W/φ_E(W))/log P)^J

by Mertens (all primes of W are <z). By the dimension-J fundamental lemma at level `U^{1/2}` as in `../z84/BUDGET_MULTI.md` §1.2, including the W-condition gives a minorant of mean `μ≥V/(2φ_E(W))` on the product of the relevant unit groups. Its positive part is at most the survivors' indicator, so its absolute first moment is ≤3μ. Each Fourier coefficient therefore has modulus ≤3μ, and only conductors ≤U occur, since each summand uses modulus ≤`WU^{1/2}`. Primes in `(P,2P)` are units at all these places. The clean input gives smoothed survivor mass `≥ (1−3/5)IPμ`, hence at least a constant times

    M₀ = (P/W) ((W/φ_E(W))/log P)^{J+1}

prime survivors. Those with a square ℓ² dividing a tail, ℓ≥z, cost `O(P/z+√P)=o(M₀)` even over integers. Thus each tail R_i has between 1 and `O(1)` distinct primes, all ≥z.

At one window write these in order `l₁,…,l_b`, `u=∏_{j<b}l_j`. For fixed earlier factors the possible last primes are `O(M₀/u)`. Indeed in `p=D_i u l_b−q_i` they lie in one unit class modulo `W/D_i` in an interval of progression length `P/(Wu)+O(1) ≫ z/W` whenever feasible. Sieve the `J+1` forms `l_b,p,R_j (j≠i)` in the progression parameter. At primes of W all are units, and outside W up to `P^η`, `0<η≪_Jδ`, slopes are units and roots distinct (corresponding to `p=−q_i,0,−q_j`). The elementary interval upper sieve at level `P^{δ/3}` thus gives the estimate, with rounding error `O(P^{δ/3}(log P)^{O_J(1)})` absorbed since `z/W≥P^{3δ/4}`. This is the last-prime switch of `../z117/CAT4.md` §9; no simultaneous-primality hypothesis on the R_i.

Now exclude two events.

1. A prohibited hit after replacing the placeholder by its **actual** prime factors. Equal digits on all tail primes give (4), with a short Y in the short test. Otherwise substitute `l_b≡ρ_i/u mod q_i`: some earlier exponent difference is nonzero of absolute value at most 2, forcing that earlier prime into at most two classes with the other earlier residues fixed.
2. Some tail prime failing to generate the odd part. The bad fraction of classes is `O(Σ_{r|m}1/r)=o(1)`. For the last prime, use its residue `ρ_i/u`, which varies bijectively with any one earlier residue when b≥2. At b=1 it generates by design.

Each unrestricted earlier prime has bounded harmonic mass on `[z,3P]`. A fraction β of the classes modulo q_i costs `O(β)` there by partial summation of Brun–Titchmarsh (`q_i≍log P`). Summing the upper bound over earlier factors, bounded lengths and boundedly many sign choices gives `o(M₀)` removals. This works simultaneously by a union bound, and separately for each pattern at the same scale. The positive hits use the planted primes alone. In particular every pattern with at least one 1 has a direct ES solution; no claim that the all-zero pattern fails ES.

Finally map `ℤ[G]` to `ℤ[C_m]` by taking the sign as a scalar. The result on D is Z of §3. Every nonfaithful odd value vanishes because of the h_i. On the faithful factor the tail multipliers are units, since the projections generate and m has at least two prime factors. The same holds for the cube multipliers. The common factors (3, markers, and optionally p, which is fixed in G) are nonzero there: none of their letters is t, by (4) for packet 0. Thus the ratio between any two patterns is a cyclotomic integer unit on that factor. Lift the ratio and its inverse separately to integer polynomials in the generator. Each takes one Z to the other by equality at the faithful roots and vanishing elsewhere. This proves equality of the **integral** odd image ideals without asserting that either lift is a global unit. ∎

**Infinite complete trades with all the data of §6 (CONDITIONAL on Dickson).** In the same construction at fixed q_i and W use the J+1 linear forms p,R_i in the progression parameter. They are nonproportional and admissible by the unit checks and the root count outside W (all primes outside W exceed J+1). Thus all R_i can themselves be prime. Their residues are fixed. Properties 1 and 2 of §6 persist on x and px. Property 3 uses a little care since it tests powers, not just the signed box. In preparing the scaling and ρ exclude also **trivial projective** relations of total absolute multiplicity ≤L with odd main-cube coefficient, allowing repetitions. For `e+c=0`, Y projects nontrivially by the size argument of §6, and the same scaling exclusion works; for `e+c≠0` at most `2|e+c|` roots are lost per relation. The total is bounded in terms of L,s. This proves 3 by the same moment expansion, and leaves 4 unchanged. This extension is separate from the §7 theorem without Dickson: there the tails need not have matching lengths or classes. No q versus log p rate here.

**Error-scale check.** Even on the unconditional subpacket pair in §6, all the stated bounded-degree moments of the *actual calibrated* readings (2), using the single-packet construction, can be made arbitrarily close. For fixed L,q,n choose every prime representative above Y. The pointwise approximation loss in (3) is then `≤7n/√Y`, valid also at even twists. The difference of any compared moments is `O_{n,L}(1/√Y)` by telescoping since `|F|≤2n`. The same applies to the complete trades under Dickson as Q grows, using Λ plus the common known small term from 3 and choosing all other primes above Q (including the tails). Thus common-coordinate energy and these bounded moments at fixed tolerance cannot replace **indexed** observations in (3). No equality of the exact analytic logs or of their moments is claimed.

## 8. Replay, self-attack and remaining step

```
(ulimit -v 900000; timeout 12 uv run --offline --no-project python -B scripts/z120_equivar.py)
```

**CERTIFIED, one engine, no independent replay.** Integer arithmetic and trial division or recursive Lucas witnesses, verifying the whole factorization of n−1 for each large prime proved; the factor proposals for the examples were found with SymPy, not trusted by the script. It checks the paired logarithm lists in §6, all three maximal proper quotient histograms and projected sign symmetry where applicable, the complete binary distributions by convolution and cancellation, and a rational identity at each displayed success. Also checks the 11 examples, the finite-field traces at 227's two large primes and all `3⁴` signed vectors on that full packet. F1, F2, F3 checks as scoped in §1 (squares 121,625; coprime smallest-coordinate range; the composite denominator itself is one letter at squares, absent at 4545). For F4 the first successful prime q for opposite divisors of x at the 14 controls in file order is `7,3,7,19,7,11,7,3,23,3,7,23,11,3`; at 3361 it is 3. Not necessarily forced q. No recheck of the (★)-zero classification.

**What survives (Assessment).** The striking point is that erasing phases need not be fatal, whereas replacing a marked generator by its entire integral equivariant image can be. Even at an arbitrary large fixed p we can calibrate one common source and keep the exact class through bounded log errors. But the right side of (2) is a local ratio: the global leading term, its regulator and the twisted rank all **cancel**. The resulting observable can be built from the true factors, not forced by a positivity theorem for the ambient variety. It would be circular to assert a prescribed pattern of the individual differences for free. Neither the order comparator nor the magnitude statement in VIII yields an ES implication here.

**Next test.** At the levels in §5 try to transport **individual centered scores** between rows using the common B, rather than compare their unmarked energies. In the sparse sample model a miss forces the corrected log vector within RMS `7/64` of the Fourier image of an integer C with `‖C‖₁=2n`, whose uniquely read inverse classes have no odd signed relation. To exploit more than pair cancellation, exclude that set even when `‖C‖₁=2n` (the 227 example). This requires a new comparison on the **large-prime part**: their local punctures are private to the rows except p, and the four-phase average on all other rows removes their first three harmonics. The explicit aggregate substitutions of §§6–7 fail. A transfer would have to constrain how these disjoint parts can vary at one p, or use further global readings that do not cancel. No such inequality is obtained here.

## 9. Second pass: keep the global leading term; separate the two characters integrally

The first pass through §8 was pinned at `3266c58bd`. New notation; no punctures or factorization of a prospective ES window. Use **one** coefficient of `L(E/F,s)=L(E,s)L(E^D,s)` over moving imaginary quadratic fields F, **not** a ratio between L-functions. We will not ask for either individual order as input on the constructed family. Even the alternative “one old rational point, two twist directions” can be excluded by size. The remaining problem is a lower tail of normalized leading values. In §10 the auxiliary direction can be supplied within **additive O(1)** of its ramification floor on every fibre. In §11 a strict coefficient bound would then force the rational hit. In §12 we count the auxiliary supply uniformly over the moving menu, bound the much thinner success set, and raise the allowed coefficient by a factor asymptotic to **4/3** off a sparse exceptional set, without producing an actual passing coefficient.

Use the broad menu (23) of `REGULATOR.md` (pin `08b16ed24`; 'R' below). Briefly, for `m=2p` with p odd prime, `m^.256≤k≤m` odd, put

    Y=(m/k)^(1/3),   K=kY,   A=log K−(log k)/2,   N=m+t,
    0<t≤δY,   4|t,   1.5Y≤s₀≤2Y,   k|m+s₀,   d₀=s₀−t positive squarefree.

Here δ is sufficiently small fixed and m sufficiently large. On

    E:  y²+(ktx−k²m)y=x(x+k)²,      P=(−k,0),      h=H(P)

use the **absolute** canonical height H for `2[O]`, i.e. the naive x-height limit. Write Δ for this equation's discriminant `−k⁷N²(−16+27km²+18kmt−kt²+k²mt³)`, `|Δ|≪m¹²`. No minimality or coprimality hypotheses. Let Γ impose `E₀(ℓ)+ℤP` on rational points at every finite prime, using nonsingular reduction on this equation. By R §§2–6,10,12, Γ is torsion-free, P primitive, `h=A/2+O(1)`. Let μ be its first nonzero **squared** projected length perpendicular to P, infinite if there is none. For small fixed δ, `μ≥A`: R's real cost is bounded below by a positive constant, and a projected length squared ≤A would have lift height ≤`A+o(1)` by R (10). R Theorem F gives

    μ ≤ (1+c)A  ⇒  p=4kuvw−u−v,  2(u+v)=s₀,  2w=d₀,  u,v,w>0.                 (5)

Use `c=.002` throughout, or `.01` for k with no prime factor below `m^.016`, or `.10` for `k≥m^.9`. This gives the actual ES denominators `uvkw,pvkw,pukw`. It is not a test of a squareclass or of solubility over F.

**Screens before transfer.** F1–F4 are R §0's for (5): no decoded positive word on odd squares, odd `kw` not the numerator-eight adaptation, no such word at 4545 or at the fourteen (★) zeros, the sole 3361 word off the small scaled range. No assertion about a small-m onset. The auxiliary construction below does not distinguish primes from odd composites. In particular it works even on R §13's thin block with its counting obstruction; we do **not** target that block alone. The extra analytic hypothesis must discriminate. No inference from an average over p, over all curves, or even over all twists of one curve.

Let `F=ℚ(√D)` with D negative fundamental, **split at every prime of 6Δ**, generator σ of the Galois group. Define

    M = (log |D|)/4 + (log K)/2,      M ≥ 3A,
    Λ = {R'∈E(F): (R'₁,R'₂) ∈ E₀(ℓ)² + ℤ(P,P) at each ℓ|Δ}.

The subscripts are the two local embeddings. The **same multiple** at the two places is important. Λ is a stable finite-index subgroup and has rational part Γ. Let `π₋=(1−σ)/2` in the real point space modulo torsion. This is orthogonal projection, **not** multiplication by an integral character sum. Write `W=π₋Λ`, a lattice since its double lies in the point lattice.

**Ramification floor (PROVED).** Λ is torsion-free, `ker(π₋|Λ)=Γ`, and

    0 ≠ v ∈ W  ⇒  H(v) ≥ M−1.                                                (6)

Indeed if `Z=R'−σR'≠O`, then at every ramified prime ℓ, good and odd, Z reduces to the origin by inertia. In the local degree-normalized sum it contributes at least `log ℓ`: a pole has even order ≥2 upstairs and ramification index two. One cannot charge `2 log ℓ` just because `x(Z)` is rational. At every prime of Δ the diagonal condition puts Z in `E₀`, so there are no negative finite costs. The other good places cost nonnegatively. At infinity use R (6) on the scaled equation, now over **ℂ**. The max norm of the limiting duplication pair `(X⁴−2XZ³,4X³Z+Z⁴)` on max-norm-one inputs is ≥1/2. For `Z=1`, if the second term is smaller, `1/2<|X|` and `|X³|<3/8`, giving the bound by the first. For `X=1`, if the first is smaller, `|Z|³>1/4` and use the second. Thus the scaled norm lies in `[1/4,16]` for the small parameters here. The archimedean contribution is `2 log K+log⁺|x(Z)/K²|` with error between `−(log 4)/3` and `(log 16)/3` by telescoping. Hence `H(Z)≥4M−1`. This excludes nonzero torsion differences as well as proving (6); a torsion point of Λ must then belong to Γ. The determinant for the absolute pairing satisfies exactly

    det Λ = det Γ · det W.                                                     (7)

Use a basis of the kernel and lifts of a basis of W. No assumption of splitting of the **integral** point module was used. In particular in the entire field lattice Λ any nonzero projection off P of cost ≤`(1+c)A` already comes from Γ. Taking just the trace of an arbitrary independent point would not give this.

## 10. Supply at the floor, simultaneously with the bad-place conditions

**Theorem (PROVED).** On **each** fibre above, for any real `Z≥m^13` there are

    ≥ K² Z² (KZ)^(−o(1))

**distinct fields** as in §9, `|D| ≍ K⁶ Z⁴`, with an explicit anti-invariant point `U∈Λ`,

    H(U)=M+O(1)=log Z + 2 log K + O(1).                                      (8)

All constants here are uniform. In particular U gives a **primitive projected direction**, not just a twist point. If the anti-rank is one then `Λ=Γ⊕ℤU`. These statements neither require nor imply a second rational point. The power 13 is for a simple moving-coefficient proof, not an optimized field size.

*Proof.* Write

    C(a,b)=4a(a+kb)²+(kt a−k²m b)² b,       D=b C(a,b)/(2¹⁰·3²).

Choose integer pairs in `Z≤b≤2Z, −4K²Z≤a≤−3K²Z`. Thus `−4≤a/(bK²)≤−1.5`. The discriminant in y on the scaled equation at z differs from `4z³+1` by `O(δ)+o(1)` here, hence is negative and separated from zero. In particular `−C≍K⁶ Z³`. Require

    b=2⁸·3² b₀,   b₀≡a≡1 (24).

Then `C/4≡1 (24)`, `D=b₀ C/4≡1 (24)`. At each `ℓ≥5` dividing Δ take b nonzero mod ℓ, and choose `a/b` such that `C(a/b,1)` is a **nonzero** square mod ℓ. Indeed the cubic has a repeated root (complete the square). This root is rational by uniqueness, and after removing the square factor the remaining factor is linear. Exclude the repeated root and the zero of the linear factor; at least `(ℓ−3)/2` choices survive. Since `b C(a,b)=b⁴ C(a/b,1)` this is the desired splitting. By CRT take **all** the resulting progressions, common modulus `J≪m¹²` supported on `6Δ`. The number of pairs per progression is `≍K² Z²/J²`. Write `ρ` for the number of these progressions divided by `J²`. Then `ρ≥m^(−o(1))`: the density at each prime ≥5 is bounded below by an absolute positive constant, and `ω(Δ)=o(log m)`.

Here are details of the moving squarefree sieve; no uniformity extrapolated from a theorem for a fixed form. At a prime `ℓ∤J` discard pairs with `ℓ²|b C(a,b)`. For a primitive pair this requires one of at most four projective roots mod `ℓ²` (the b-line or a simple lifted root of the cubic). Nonprimitive pairs cost another `1/ℓ²`. The total fraction modulo `ℓ²` is at most `5/ℓ²`. Up to `L=m^.2` the box count in each residue within any one progression has relative error `O(J L²/Z)=o(1)` by CRT. The union bound suffices since `5∑_{j≥5, j odd} j⁻²<1`.

Above L, ignoring the progression, pairs divisible in both coordinates cost `O(K² Z²/L)` by summing over multiples (both coordinates nonzero). Each projective root mod `ℓ²` gives a lattice of determinant `ℓ²`. There are `O(1+K² Z²/ℓ²)` **primitive** pairs in the box per root. Indeed rescale the rectangle to bounded size: if the vectors span a line there are at most two primitive vectors; otherwise both successive minima are bounded and the usual planar lattice count is `O(1/determinant)` in the rescaled coordinates (or use a reduced basis). No prime above `O(K³ Z^(3/2))` occurs, since it must square-divide b or C separately on a primitive pair. Thus the remaining tail costs

    O(K² Z²/L + K³ Z^(3/2)) ≪ K² Z² m^(−.2),

negligible against the count over **all** progressions.

This proves the claimed supply of pairs. For each surviving pair D is a negative squarefree fundamental discriminant, split at all the indicated places. Given D, `b₀` divides it, and C at fixed b is cubic in a, so the multiplicity is at most `3 τ_div(|D|)=(KZ)^o(1)`.

In fact there are `≫ρ³ K² Z²/log⁴(KZ)` distinct fields. To control repeated D, sum the divisor counts of `b₀` and `−C/4` **separately** over surviving pairs. The former sum is `≪K² Z² log Z` by the elementary divisor sum over b. For the latter, pair divisors and sum over divisors `r≪K³ Z^(3/2)` only. They are prime to J and squarefree. Each gives at most `3^ω(r)` roots of the cubic in the affine chart (b must be a unit mod r), hence as many lattices of determinant r. The primitive count above gives total `≪ K² Z² log³(KZ)` using `3^ω(r)≤d₃(r)`, the ordered triple divisor count, and `K³ Z^(3/2)≤K² Z²`. At least half the surviving pairs have **both** divisor counts at most a sufficiently large constant times `ρ⁻¹ log Z`, `ρ⁻¹ log³(KZ)`, respectively, by Markov. Their product bounds the divisor count of `|D|`, proving the improvement.

**Dyadic placement.** For any `X≥m^60` we can put the fields in `X≤|D|≤2X`, with count at least `K⁻¹ m^(−o(1)) X^(1/2)/log⁴ X`. Indeed at the box centre `|D|=c_E K⁶ Z⁴` with `c_E` uniformly bounded above and away from zero. Choose Z giving `3X/2` there, so `Z≥m^13` since `K≤m`. Use a fixed sufficiently small concentric subbox throughout (bounded coefficients and derivatives in the scaled variables). All counts above hold up to absolute factors.

Take `x(U)=a/b`, with `2y(U)+kt x(U)−k²m=2⁵·3√D/b²`. Thus `σU=−U`. At 2,3 it is a pole; at the other primes of Δ the y-partial is a unit. Therefore it belongs to Λ. The finite height is exactly `log b` by coprimality and nonsingular reduction, and the complex calculation of §9 gives (8). Since `π₋U=U` in the real space, (6) rules out any proper division there **inside W**. If the rank of W is one, subtracting multiples of U gives the splitting. ∎

**Even the full integral lattice (PROVED).** For the fields of this construction, in anti-rank one in fact

    E(F)=E(ℚ) ⊕ ℤU,        E(F)_tors = E(ℚ)_tors.                                (9)

For arbitrary `R'∈E(F)` run the same inertia argument. In the bad-place bound, the homogeneous resultant of R (6) is a nonzero integer `𝓡` with `|𝓡|≪m⁵⁶` (degree-four pair, coefficients `O(m⁷)`, Sylvester determinant). On primitive local inputs the common valuation of the output is at most the valuation of the resultant: multiply the Sylvester matrix by its adjugate to obtain the resultant times each degree-seven monomial in the ideal. Iterating costs at most `(log|𝓡|)/3` in the absolute sum. Hence every nonzero difference still satisfies

    H(R'−σR')/4 ≥ M−(log|𝓡|)/12−1 ≥ .60 M.

Use `M≥13 log m+O(1)`. There is no torsion difference, and (8) again precludes index ≥2 on projection. This proves (9). In particular one cannot invoke VIII:14271–14372's regular lattice conclusion to insert a missing factor of two. At any good `ℓ≥5` dividing `C/4` the reduction of U is a nonidentity 2-torsion point rational over the residue field, hence there is local rational 2-torsion by lifting. Such primes exist by the size and squarefreeness just proved and ramify in F, contrary to that theorem's local hypothesis. Also a Selmer **line** over ℚ would be inappropriate for the desired rank two.

## 11. One third derivative, no separate rank inputs on the marked family

**Coefficient conventions.** CONDITIONAL throughout the analytic statements here on rank equality over ℚ and F, and finiteness of Sha and the number-field leading-coefficient formula for `E/F` in VII:153–191,436–451 (unrefereed; no claim to a kernel check). The absence of punctures matters. Write

    L_F(s)=L(E/F,s),         J₃=L_F'''(1)/6,
    C_F=∏_{v finite} c_v(E/F),          Ω_F=Ω_F(E) as in VII.

Thus `Ω_F` includes `|D|^(−1/2)`, the complex measure `2 dx dy` times squared differential modulus, and the local Néron-line adjustments. The **summed**, not absolute, Poincaré pairing for the principal polarization is twice our pairing, up to immaterial sign: the addition pullback of `[O]` minus the two coordinate pullbacks uses height `H/2`, and one sums over a degree-two field (compare R §14). The rank-three regulator in VII is therefore **8 times** the absolute Gram determinant on `E(F)/tors`.

Use the finite group

    G_F = ∏_{ℓ|Δ} E(ℚ_ℓ)² / (E₀(ℓ)² + ℤ(P,P)),

with the quotient taken in each factor. For any multiple b of its exponent, map `Sel_b(E/F)` to `G_F` by local Kummer inversion and projection. Let `g_b` be the size of the image and set

    S_b=|Sel_b(E/F)| / (b³ |E(F)[b]|).

**Test (CONDITIONAL as above).** Use either

* a field with the mark of §10, **without any sign test on E**; or
* any field as in §9, if the rational root number is +1.

Put `B_D=M−1`, or in the marked case one may use `B_D=H(U)` instead. The sufficient inequality on one fibre, one D, one b is

    0 < g_b² J₃ / (8 S_b Ω_F C_F h A B_D) < 1+c.                               (10)

It forces rank **two over ℚ**, anti-rank **one**, and the word of (5). In the marked case the infimum over b for the `H(U)` test, when the ranks are 2 and 1, is exactly `μ/A`. With `M−1` it is `(μ/A)(1+O(1/M))`. Thus there is no fixed precision loss from the new direction, no assumed Sha order or index, and no hypothesis in (10) about a second rational point. One can test strict inequalities by finite enclosures: `L_F` is the product of two modular elliptic L-functions, so the split Mellin integrals with exponential tails apply as for R (28).

*Proof.* The quadratic factorization and coprime twist root-number formula give sign `χ_D(−N_E)=−1` for `L_F`, since all conductor primes split and D is negative. The old point and the mark give rank at least two in the first case; in the second, the old point and even sign give rational rank at least two. Thus the vanishing order is at least three, and `J₃>0` makes it exactly three. In the second case the rational rank is even, hence two and the anti-rank one. In the first case it remains possible at this stage that the rational rank is one and the anti-rank two.

Let `I_F` be the index of the image of Λ modulo torsion, `T_F=|E(F)_tors|`. The actual localization image has order `I_F T_F` by §9. We have `g_b≥I_F T_F` and `S_b=|Sha(E/F)[b]|`. Both are exact for the full localization and full Sha once `b/exp(G_F)` is divisible by the exponent of Sha, by R §14's descent argument: multiplication by this quotient kills the Sha image upon passage to the lower level, and the point quotients reduce naturally. By VII,

    g_b² J₃ / (8 S_b Ω_F C_F) ≥ det Λ,

with equality at these eventual levels. If the rational rank were one, `Γ=ℤP`, and (6)–(7) and the planar Hermite bound would give

    det Λ ≥ (3/4) h (M−1)² > (1+c) h A B_D.

Use `M≥3A`, `c≤.10` and, for the marked variant, (8). This contradicts (10) and is why a nonzero third derivative on the marked family does not have to come with an individual rational-rank certificate. In the remaining case

    det Λ = h μ H(v₀),

where `v₀` generates W. Here `H(v₀)≥B_D` by (6), and it is `H(U)` exactly on the marked family. Now use (5). ∎

**Less localization on the marked family.** There one may use the **rational** `g_b` of R §14 in (10) instead, requiring b divisible by that rational group's exponent, retaining the field `S_b`. To see this even before excluding the wrong rank split, take the determinant on the full point lattice and project by `π₋`. Its kernel modulo torsion is the rational lattice by the full difference bound of §10. Use `T_F=T_ℚ`, multiply by the square of the rational index, and replace the bound for the anti minimum by `.60 M`. The wrong split would still cost at least `(3/4) h (.60 M)²` (here `M/A≥26−o(1)`), and in the right split (9) gives equality with `h μ H(U)` after the exact index adjustment. Eventual exactness needs finiteness of rational Sha as well in this variant.

## 12. How sparse must a noncancelling comparison be?

**A sharp geometric sparsity law (PROVED).** Fix a fibre as in §9. Among `X≤|D|≤2X` as in §9, the number with a nonzero anti-projection of **any** point of `E(F)` of squared length at most

    (1+η)M + C₀,        η≥0, C₀ fixed,

is `O_{E,η,C₀}(X^((1+η)/2))`. At η=0 the exponent 1/2 is sharp up to `o(1)` for an absolute choice of `C₀`, even for projected points of Λ, in arbitrarily large dyads. The upper bound allows **gluing**, not only rational x-coordinates of anti-points. For the latter the exponent is immediate; for the former simply doubling a projected vector loses the result.

*Proof.* Pick a point R' giving the projection. Its trace is rational. Translating by a rational point preserves the projection; take the trace T in a fixed list of representatives for `E(ℚ)/2E(ℚ)`. This is a finite list by Mordell–Weil. For each T take the degree-two quotient of E by `R'↦T−R'`, over ℚ. Explicitly it is x if `T=O`, otherwise the pencil of lines through `−T` on the cubic, the base point removed. A line through `−T` has residual pair summing to T, including multiplicities. Denote the map by `f_T`. It takes R' to `ℙ¹(ℚ)` because conjugation exchanges that pair. The two points are distinct and determine F, since the projection is nonzero.

Choose once and for all a half S of T over the algebraic closure. Then `f_T` is a fixed fractional-linear transformation of `x(R'−S)`: they are degree-two maps with the same involution. Hence the absolute log height of this **rational** parameter is

    h_naive(f_T(R')) = H(R'−S)+O_{E,T}(1) = H(π₋R')+O_{E,T}(1).

Indeed `2(R'−S)=R'−σR'`. The count of rational parameters of log height ≤B is `O(exp(2B))`, giving the bound. For the lower count use §10's dyadic placement at fixed m. ∎

**Stronger for this pencil: the price of integral gluing (PROVED).** Suppose the rational rank is two. If `Λ≠Γ⊕Λ⁻`, where `Λ⁻` denotes the actual anti-points in Λ, then

    μ ≥ (3/2)A − O(1).

Indeed some point has trace in Γ but not `2Γ`; otherwise subtracting half the trace always gives an anti-point in Λ. Take Q a rounded shortest lift, so `P,Q` is a basis of Γ. The trace is a double in the cyclic component group generated by P at each prime of Δ, by diagonality. This remains true throughout its coset mod `2Γ`. Every nonzero T in that coset therefore satisfies `H(T)≥2 log K−log k−O(1)=2A−O(1)`: only classes 0,2 can occur at primes of k, with correction at most `ord_ℓ k`, only class 0 elsewhere, and use §9 at infinity. It cannot be the coset of P since `h=A/2+O(1)`. It thus contains `Q+iP` with i of a prescribed parity, chosen to have parallel squared length ≤h by rounding in steps of two. This gives `μ+h≥2A−O(1)` as asserted. In particular every successful (10) gives actual splitting of Λ, without assuming the word's local factorization. This is not a claim about the full group at arbitrary F.

**Uniform pure count, even with one-third relative slack (PROVED).** Without any rank assumption, for `0≤η≤1/3` the number of fields of §9 in the dyad with a nonzero **actual anti-point** in Λ of height ≤`(1+η)M+C₀` is

    ≪_{C₀} 2^ω(kN) K⁻¹ X^(1/2) log⁴ X.                                      (11)

This matches the K-dependence in §10 up to subpowers for `X≥m^60`. We give the moving-coefficient proof; no general twist-height priority claim. Write `x=a/b` in lowest terms with `b>0`, rational by anti-invariance. It determines the field uniquely since the point is not torsion. At each split bad place the common component is its own negative. Let g be the whole-prime-power part of k on class 2, and j the whole-prime-power part of N **outside k** on class 1. By R (5), §§3,10,

    g² | a,    j | a+kb,    finite local height sum = log b − log g − (log j)/2.

Indeed the first divisibility is the class-2 congruence. At `ℓ|j` the point has no pole, both P-shifts are in class 0, and the parallelogram formula gives `ord_ℓ(x+k)≥ord_ℓ N`. Primes dividing k and N together have correction at most `ord_ℓ k` on the allowed classes 0,2, exactly as counted in g. With `V=exp(C₀)(2X)^((1+η)/4) K^((1+η)/2)` the archimedean lower bound of §9 now gives

    |a| ≪ V g√j,       b ≪ V g√j/K².

The congruences define a lattice of determinant `L=g²j`, since g and j are coprime. The **primitive** rectangle bound as in §10 already gives `O(1+V²/K²)` for each of the at most `2^ω(kN)` assignments. Thus the congruence index pays for the **entire** possible local height loss in the count. For η positive we still need to save the power from the enlarged rectangle.

**The extra square.** With C as in §10,

    b C(a,b) = D L² q²,          q ∈ ℕ.

Indeed its squareclass is D, which is squarefree; the g-congruence forces a factor `g⁴` in C, and the j-congruence a factor `j²` since `kt a−k²m b=kt(a+kb)−k²N b`. D is prime to L. For fixed g,j,q the pairs in question lie in `O(4^ω(q))` lattices of determinant `≳Lq²`. Here are the details, including primes dividing Δ. Put `F₀(x)=C(x,1)` and `r=ord_ℓ q>0`.

* At `ℓ|g` write `x=k²w` locally. The denominator b is a unit. The residual polynomial `F₀(x)/k⁴=4w(kw+1)²+(ktw−m)²` reduces to `4w+m²`, so w lies in one residue mod `ℓ^(2r)` by simple lifting.
* At `ℓ|j` write `x=−k+Nw`, b again a unit. Now `F₀(x)/N²=4(Nw−k)w²+(ktw−k²)²`. At odd ℓ the reduced polynomial has degree ≤2 and discriminant `16k⁵≠0` (if linear its slope is nonzero). At 2 it is odd. Thus at most two simple residue choices for w. In both bullets a residue in w multiplies the original congruence modulus in `a/b` by `ℓ^(2r)`.
* Away from L, at odd ℓ, a pole forces `ℓ^(2r)|b` since `C(a,b)≡4a³`. Otherwise `F₀(x)≡0 mod ℓ^(2r)`, at a **simple** root mod ℓ. Indeed the y-partial vanishes and the point reduces nonsingularly: even at a prime of Δ this is class 0. Completing the square gives the simple-root claim. Thus at most four choices including the pole. At 2 outside L use `C/4` integral, giving the same argument mod `2^(2r−2)`: for a pole `C/4` is odd, and for integral x the derivative of `F₀/4` mod 2 is the x-partial up to sign since `4|t, 2|m`. It is a unit by nonsingular reduction. Losing the factor four here costs only an absolute constant.

All are primitive linear congruences in the two coordinates; combine their prime powers by CRT. This proves the lattice claim.

**Thin angular sectors.** In coordinates `u=a/√L, v=K² b/√L`, the determinant is `≳K²q²` and

    Φ(u,v)=v {4u(u+e v)²+(τu−v)²v} = D K² q²,
    e=k/K²,   τ=t/Y,    max(|u|,|v|) ≪ V.

The limiting binary quartic `v(4u³+v³)` has only simple projective roots, so on the unit circle the portion with `|Φ|≤ε` lies in boundedly many arcs of length `O(ε)`, uniformly: near each limiting real zero the angular derivative stays bounded away from zero, and off their fixed neighborhoods the function stays separated from zero. Write `T_q=(X K² q²)^(1/4)`. On any radial dyad of size T we need `T≳T_q`, and the sectors lie in boundedly many centred rotated rectangles with sides `O(T)` and `O(T_q⁴/T³)`. Use the same primitive lattice bound after rescaling these rectangles. Summing dyadically, the 1 terms cost `O(log X)` per lattice; the area terms sum geometrically to `O(T_q²/(K²q²))=O(√X/(Kq))`. Here `M≥3A` implies `K≪X^(1/4)`. Thus

    q ≪ V²/(K√X) ≪ K^η X^(η/2) ≪ X^(1/4) ≪ √X/K.

Sum using `4^ω(q)≤d₄(q)`, `∑_{q≤B} d₄(q)≪B log³(2B)` and `∑_{q≤B} d₄(q)/q≪log⁴(2B)` by the harmonic sum. This proves (11). ∎

**At a prescribed p, over all fibres.** Count triples `(k,t,D)` with the above menu; s₀ is then unique. For `X≥m^60` the number supporting a nonzero pure anti-point in Λ of height ≤`M+C₀`, for a sufficiently large absolute `C₀`, satisfies

    m^(−.008−o(1)) √X/log⁴ X  ≤  count  ≤  m^(−.008+o(1)) √X log⁴ X.        (12)

The upper bound still holds for height ≤`(4/3)M+C₀`. For **successes of (10)**, for either normalization and any of the allowed c's, the corresponding upper bound is instead

    m^(−.256+o(1)) √X log⁴ X.                                                (13)

The latter also holds for smaller X with the menu's `M≥3A` condition, counting success for **some** descent level b. The geometric statement (12) is PROVED relative to R §13's k supply for the lower bound. The success bounds are CONDITIONAL only in converting (10) via §11. No lower bound on the number of successes is claimed.

*Proof.* On a dyad `k≍k₀` put `Y₀=(m/k₀)^(1/3), K₀=k₀Y₀`. Only `O(Y₀)` sums s₀ occur, and k divides `m+s₀`, giving `≤Y₀ m^o(1)` choices up to constants. Each allows `O(Y₀)` t. Thus (11) gives the upper in (12), since `Y₀²/K₀≤m^(−.008)` for `k₀≥m^.256`. Conversely, take just the k's of R Theorem G, `≫ m^.248/log m` with `k≍m^.256` and the indicated s₀, but reopen the **full** t-range. There are `≫Y₀` choices per k: `s₀≡−m (16)` fixes `ord₂(s₀−t)=1`, and deleting odd squares costs at most `(δY/4)∑_{i≥3}1/i² + O(√Y)` choices. No requirement on square factors of N. Now apply the dyadic supply of §10. This lower estimate counts pairs of a fibre with a field, **not** fields distinct across fibres.

For (13), a success forces the ranks and μ of §11, and `H(v₀)≤(1+c)(M−1)` in the `M−1` test since `μ≥A`; in the marked test use (8). The no-gluing result makes this a pure count, so apply (11). Also only `m^o(1)` choices of t per k remain: `s₀−t` must actually divide `(m+s₀)/k` by (5). Hence the coefficient of `√X log⁴ X` is at most

    m^o(1) max_{k₀≥m^.256} Y₀/K₀ = m^(−.256+o(1)).

This proves the bounds. For example at `X=m^60` the relative upper fraction from (12)–(13) is `m^(−.248+o(1))` or smaller, even counting **all** successes in the numerator rather than just those in (12). The power gap uses the necessary divisor filter; it is not independent analytic evidence of cancellation. ∎

**A simultaneous one-third improvement of the analytic threshold (CONDITIONAL as in §11).** For `X≥m^60`, outside at most `m^(−.008+o(1)) √X log⁴ X` discriminants in the dyad, on **all** the eligible split fibres of p with rational sign +1, one can take

    B_D = (4/3)M

in (10) and still conclude (5). Indeed discard the union counted by the enlarged (12). The rational sign and nonzero derivative give ranks two and one as in §11. If Λ fails to split, the gluing price and (6) put `det Λ` at least `h((3/2)A−O(1))(M−1)`, strictly larger than the allowed bound since `(4/3)·1.10<3/2`. Otherwise the generator of W is a pure anti-point so has height above the new threshold. This proves the claim. On an individual field one can just require absence of pure anti-points at or below `(4/3)M`, an independently bounded finite exclusion by the rectangle preceding (11) (to avoid any equality issue, exclude up to a slightly larger height). This is a more permissive **sufficient** inequality on those fields, not that any field passes it. Even in this version (13) continues to hold at `X≥m^60`: a success requires pure height at most `(4/3)·1.10 M < (1+.47)M`, and (11)'s proof works through `η=.47` here since `K≤m≤X^(1/60)` still gives `K^η X^(η/2)≪√X/K`.

**What this does not buy.** The product in (10) genuinely retains both first nonzero global terms in the successful rank split. It is not a puncture observable. But in that split (9) and exact descent show why varying even a large supply of near-optimal anti-points alone cannot lower the rational determinant: after normalization with `H(U)` the result is the **same** `μ/A` on every one of them. In particular under R §14's rational BSD inputs as well, a successful marked-field test implies eventual success of R (28), not vice versa unless one also has an appropriate rank-one twist. Nor is the archimedean normalization free: the field period carries `|D|^(−1/2)` and `C_F=(∏ c_ℓ(E/ℚ))²` since bad primes split. Replacing `S_b` by 1 can impose severe extra smallness in D. No inference of (10) from a central order or from a large count of fields is justified.

## 13. Second-pass replay and live question

**CERTIFIED, same command as §8, no independent replay.** `twist_marks()` checks the pinned word and congruence data at

    p=290967906978841 ≡ 1 (840),   k=1001423,  t=4,   (u,v,w)=(331,332,661),
    a=−3217999284738181905479,     b=2304,
    D=−32262614806291423858870041340073110529373801738076523849483900951.

It checks `t/Y≤.01`, `M≥3A`, the numerical menu ranges other than the unspecified small-δ cutoff, R (13)'s three coprimalities, the exact ES fractions, the negative scaled x interval of §10, `b C(a,b)=2¹⁰·3² D`, primality of `−D`, and complete splitting over `6Δ` by certified factors and Euler's criterion. This is a small **illustration** of the local setup, not the `Z≥m^13` construction, a numerical onset for (5), or a rank or L-value computation.

**Remaining step (Assessment).** For fixed hard p, try a lower-tail comparison on the broad (23) **restricted to the pure anti-parameters of (11)**, keeping the b-level correction. No trace-shifted pencils are needed in a successful Λ. A first falsifiable intermediate question is whether, on a rank-two fibre, even one of the marked imaginary fields from the two-dimensional boxes in §10 has `J₃≠0` (equivalently analytic order one on the twist under the stated rank inputs). This question is auxiliary, not sufficient for ES: the independent problem is then the smallness in (10) across the fibres of p. Neither VII's coefficient formula nor VIII's rank projector supplies this, and the thin-block and fixed-fibre tests above prevent two simple averaging shortcuts. No all-primes supply or indexed-score transport is claimed.
