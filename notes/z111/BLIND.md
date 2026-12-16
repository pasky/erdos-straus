Result: For each sufficiently large B a suitable all-square prefix through B extends to an uncovered profinite unit with **any** later quadratic signs; dense profile covering PC(F,η) fails for every F.
Label: PROVED rel. Elsholtz–Tao class description and square exclusion, classical Mertens and the z78 `WILD_ES` §6.2 moment (reproved); Dirichlet for finite prime realizations. No GRH.
Scope: All seven families and all periods simultaneously on profiles. No bound asserted on the initial threshold; in particular no conclusion at B=7. A finite-period test at fixed y also fails for unrestricted primes; no refutation with y tied to prime size as `(log p)^A`, A>1. **Not ES**, no failing integer.
Review: cross-model reports `data/z111/xreview/REVIEW_BLIND.md`, `REVIEW_BLIND2.md`, coverage per report. Director revision of scope, references and consequences from the original committed theorem.
Triage: REFUTATION (hypothesis in `FRONTIER.md` §7, z68, not the conditional implication) / BARRIER-BROAD (profile tests, §1)
STATUS delta: §4 refute z68 PC(F,η) for all F,η, not z84 PC. Update FRONTIER §§3,4,7 (z68, z76, z84), WAVES z68/z76 and OPERATIONS z76 accordingly.

# BLIND — can the global character force a class?

## 0. Checks and the distinction at issue

| Screen | Outcome |
|---|---|
| F1 odd squares | The initial segment of the construction uses unit squares precisely because no ET class contains one. The eventual profile may be a nonsquare at **every** later prime. No assertion that a square integer fails ES. |
| F2 numerator 8 | No positivity inference at any numerator. In particular no implication for 8/11, 8/17, 8/131, 8/241 or for the C-even subline at the 12 `r8_zeros_1e10` or the later large zeros. |
| F3 composite zeros | No inference from admissible local signs to R, Type II or ES. This includes the 285 (★) composite zeros in `data/z58/screens/`, 105 and 4545. |
| F4 prime line zeros | Neither the 14 (★) zeros nor the 38 𝔊* zeros are claimed to lack ES solutions. Even a full solution at a prime does not imply a hit on every profinite unit with the same quadratic signs. |

I checked the four lists in `data/z58/screens` and replayed the small integer controls with `(ulimit -v 900000; timeout 60 uv run --offline --no-project python -B scripts/z76_alpo_transfer.py)`: in particular R vanishes at 409,4545 and the five test squares, not at 193,2521,3361, and direct enumeration gives zero sorted triples for 8/131 and 8/241. These are scope controls, not computational inputs to the proof.

During the blind phase I tried to use a least quadratic nonresidue and the following descent. For a prime p ≡ 1 mod 8, take 4ut=p+a with a positive. For any odd u, and also even u here, `(u/p)=(u/a)` by reciprocity and the supplements. This controls a sign but not the needed divisor residue. Even folding the inverse `r = (−4u)⁻¹ mod a` to `min(r,a−r)` and taking the new u to be the next integer above p divided by four times that minimum does not preserve a negative sign (p=9601, u=13, t=185, a=19, r=4). The sparse-profile obstruction I found via splitting the active parts of the parameters is superseded by `Z68_PC2.md` §§2–3. The next question is whether *arbitrarily many* nonresidues force a hit. For the precise profile version the answer is no.

## 1. Statement

Use `Z66_UCOVER.md` §1 notation: a profile is a point of `∏_q ℤ_q^×` over primes q, and U is the set in **none** of the seven Elsholtz–Tao (ET) Prop. 1.9 family classes. A class r mod m means the usual cylinder; r must be a unit mod m to matter. Use the actual periods, not necessarily minimal ones. These are exactly the seven rows in `notes/z78/WILD_ES.md` §6 defining the menu for `Z68_PC2.md` §1 (split I3 into its unit roots and discard all non-unit residues). This U is not a set of primes. Write μ_q for normalized Haar measure on the q-adic units.

**Theorem A (branching).** Fix `0<β<1`. For every sufficiently large B there is an assignment of square units at all primes through B with the following property. At each next prime q, in increasing order and given all earlier choices on the tree, there is a set of allowed q-adic units of measure at least

    1 − 2 / D_q,    D_q=max(8,(log(3q))^β).

Every path following these choices lies in U. In fact the proportion of initial assignments with this property, in product Haar measure on the square subgroups, is at least `1−B^(−1+o(1))`.

In particular one can impose *any* sets of measure strictly greater than `2/(log(3q))^β` on the next coordinates, even depending on what has been chosen. For signs one only needs measure 1/2.

**Consequences.**

1. `Z68_PC2.md` §1, **PC(F,η) is false** for every F and every `0<η<1/2`. Take all nonsquares past B. One profile outside every ET class satisfies the nonresidue count for every sufficiently large y. This answers the dense-support question in that note §6 O2, superseding Cor K’s sparse obstruction without requiring the other coordinates to be 1. Compare `Z55_HCF.md` C3.3 for a smaller menu. It is not a statement about `PC` in the sense of `notes/z84/SUMPROD_EXPAND.md`. The conditional transfer in `notes/z76/ALPO_TRANSFER.md` §6 remains correct but its hypothesis fails even with no height limit.
2. More to the point, take **any** prime `p≡1 mod 8` square modulo all odd primes through B, with p>B. The signs at *all* odd q other than p may be prescribed as `(p/q)=(q/p)`, not merely chosen to have large counts in selected intervals. At p choose a unit: no local zero is being matched. One may even match the coset of p modulo the `k(q)`-th powers of the q-adic units for every q>B other than p if `1≤k(q)<(log(3q))^β/2`: for large B the index is `gcd(k(q),q−1)` by cyclicity mod q and lifting. Examples of arbitrarily large such p follow by Dirichlet with the finitely many square prescriptions. Through B only the signs of p are being matched; the profile starts with a good square assignment, not necessarily the actual q-adic values of p. Thus even quadratic statistics with the exact correlations of an actual prime character cannot prove a covering statement for **all profiles** with those data.
3. The quantifiers matter. Given a path and **finitely** many family classes, infinitely many primes avoid them, by Dirichlet and CRT, and can match any finite list of the path's local congruences. There is no single prime conclusion for infinitely many classes. In particular, for each sufficiently large fixed y and finite F(y), impose the path of item 1 at all odd primes through y to level one, and modulo every period ≤F(y). Some prime `p>max(y,F(y))` in that progression has the required nonresidue count but its induced profile (`π_q=p` off p, `π_p=1`) misses every such period. The size of p here is uncontrolled; the test with `y=(log p)^A`, `A>1`, is untouched.

**Barrier scope.** Even infinitely many adaptive local tests leaving measure `>2/D_q` at every successive prime beyond a sufficiently large square prefix cannot guarantee an ET hit over all profiles. Unlike finite-menu and sparse-survival tests, this admits densely prescribed nonresidues against the *entire* menu. A proof using exact residues of the same size-constrained integer rather than these local sets does not fall to this argument.

## 2. Analytic input

Consider any collection of unit residue atoms, with multiplicity `N_m` at modulus m, satisfying

* no atom contains a unit square;
* for every fixed positive integer j, `Σ_{m≤T} N_m^j/m ≪_j (log(3T))^{O_j(1)}`.

For clarity, the second is the elementary high-moment input already used for the seven charts in `notes/z78/WILD_ES.md` §6.2. Here is a verification. Count all parameter choices, including both orientations, with unit roots split into separate atoms. Using the chart table of that note §6 (ET Prop. 1.9), for `m=4h` the counts are bounded by

* I-1: `Σ_{ad=h} τ(4a²d+1)`;
* I-4, II-1: `Σ_{ab=h} τ(a+b)` each;
* I-2, II-3: `τ₃(h)` each, and I-3: `τ₃(h) 2^ω(h)` (unit square roots at an odd divisor).

II-2 has `m=4h−1`, count at most `τ₃(h)`. No other m enter. Square exclusion is as in ET Prop. 1.6 and `EXPONENT_COVERING.md` Theorem 1.2 (ET and the primitive square-class obstruction).

All fixed powers of divisor functions have polylogarithmic harmonic sums by Euler products. For the two divisor sums apply `(Σ_i z_i)^j ≤ (#i)^{j−1} Σ_i z_i^j` and Cauchy–Schwarz in the pair of factors with weight reciprocal to their product, peeling off the powers of τ(h). For the polynomial divisor weight, take dyadic boxes and fix the smaller-scale variable. In the larger variable x of scale X the polynomial is linear or quadratic, positive, `≪X³`, with at most two roots mod each prime power (for the quadratic `4dx²+1` there are none at 2 or primes dividing d). For any fixed k,

    τ(P(x))^k ≪_k Σ_{b|P(x), b≤X} τ(b)^{O_k(1)}.

Indeed strip the boundedly many prime factors exceeding X; group the others successively into maximal consecutive blocks of product ≤X. Two consecutive blocks have joint product >X, giving a bounded number of blocks. Bound the product of their divisor functions by a fixed power of the largest. Small bounded X can be treated separately. The number of x per b is `≪2^ω(b) X/b` by CRT; summing gives a polylogarithmic cost after harmonic weighting. There are only logarithmically many scales per variable. This verifies the second input.

Let `D_q=(log(3q))^β` for large q, increased to at least 8 everywhere, `D(m)=∏_{q|m}D_q`. For `P⁺(m)` the largest prime divisor (1 at m=1), we need

    Σ_{P⁺(m)≤Y} N_m² D(m) τ(m)² / φ(m) ≤ Y^{o(1)}.                  (1)

First, for every fixed j, `Σ_{P⁺(m)≤Y} N_m^j/m ≪_j (log(3Y))^{O_j(1)}`. Up to `log m≤log³Y` this follows immediately. In the remaining blocks `t<log m≤2t` with t doubling from log³Y, use Cauchy–Schwarz with the 2j moment and

    Σ_{P⁺(m)≤Y, log m>t} 1/m ≤ exp(−t/log Y) ∏_{q≤Y}(1−q^{−1+1/log Y})⁻¹
                               ≪ exp(−t/log Y) (log Y)^{O(1)}

by Mertens. This gives a summable tail. Next choose a fixed `r>1` so close to 1 that `rβ<1`. In harmonic measure the r-th moment on these smooth numbers of `D(m) τ(m)² m/φ(m)` is at most

    ∏_{q≤Y}(1+O_r(D_q^r/q)) ≤ exp(O_r((log(3Y))^{rβ} log log(3Y))) = Y^{o(1)}.

Apply Hölder with the preceding smooth moment (rounding the exponent on N up) to get (1).

## 3. Revealing one whole prime at a time

For an atom E of modulus `m=q^a u`, `q=P⁺(m)`, let E⁻ be its restriction to the primes dividing u. **All** atoms ending at q are treated at once, with arbitrary prime powers and smooth cofactor. For a pair E,F ending at the same q with moduli `q^a u,q^b v`, put `d=[u,v]` (lcm). Discard the pair if the old prescriptions E⁻,F⁻ conflict. Otherwise they specify one unit residue mod d.

Define a potential on a history, with primes up to some cutoff already revealed. Sum over ordered pairs as above whose q is still in the future. If the history conflicts with either old prescription give the term zero; otherwise give it weight

    D_q² / (φ(q^a) φ(q^b)) · ∏_{ℓ^j∥d, ℓ still in the future} D_ℓ/φ(ℓ^j).         (2)

All sums are nonnegative. At the empty history restrict q to `q>B`. The cost of this tail is `≤ B^(−1+o(1))`, as follows. Drop incompatibility and use `2N_m N_n ≤ N_m²+N_n²` with symmetry, `n=q^b v`. For fixed u,

    Σ_{P⁺(v)<q} D([u,v])/φ([u,v])
    = D(u)/φ(u) · ∏_{ℓ|u}(v_ℓ(u)+1+1/(ℓ−1)) · ∏_{ℓ<q, ℓ∤u}(1+D_ℓ ℓ/(ℓ−1)²)
    ≤ q^{o(1)} D(u) τ(u)² / φ(u).

Here the last product is `q^{o(1)}` as in (1). The b-sum of `1/φ(q^b)` is `q/(q−1)²`. Thus the cost for `V<q≤2V` is at most

    V^(−1+o(1)) Σ_{P⁺(m)≤2V} N_m² D(m) τ(m)² / φ(m) ≤ V^(−1+o(1))

by (1), absorbing a remaining logarithmic factor in V. Sum dyadically.

Now draw independent Haar square units through B. Each old residue on a prime power has probability at most `4/φ(ℓ^j)` (index at most 4 even at 2), so the expected remaining potential is at most this tail. All atoms ending through B are false. By Markov, except on a set of relative measure `≤B^(−1+o(1))` the potential is ≤1.

Start with any such history. At the next prime q the fraction of units excluded by current atoms is bounded by

    w = Σ_{E ending at q, E⁻ satisfied} 1/φ(q^{a(E)}).

The q part of the potential is **exactly** `D_q² w²` (diagonal and both orders; do not test compatibility on the q-coordinate). Hence `w≤1/D_q`. For the strictly later terms, now average the next potential over a uniform unit at q. Terms not involving q in d are unchanged, not discounted. To make the argument explicit, split the later potential into a constant part L and a q-dependent budget J consisting of the terms with `q|d`. The expected new value of that latter part is `J/D_q`, because at a compatible unit value one removes the factor `D_q/φ(q^j)` in (2). Except on a set of measure ≤`1/D_q` the new value is ≤J (also true if J=0). Discard this exceptional set and the current exclusions. On the remaining set the potential stays ≤1 and every current atom is false. All these conditions are measurable by countable summation. Continue indefinitely. Each modulus ends at a finite step, proving Theorem A. ∎

This is a covering-system distortion argument, cf. Hough and Balister–Bollobás–Morris–Sahasrabudhe–Tiba for the method (context: `BRAINSTORM/covering_distortion_dual.md`), not a claim of priority for the technique. The high moment is crucial here: the per-modulus bound `N_m≪_ε m^ε` alone does not give (1). Paying for the **old** overlap only, not for agreement on the new prime, supplies the summable largest-prime gain. A positive inference from prime characters would still have to use constraints not preserved by these large sets of choices at the individual primes.
