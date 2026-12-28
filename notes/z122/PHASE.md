# PHASE — odd characters sharing one prime component on a signed fan

## §0

Result: At **each** sufficiently large hard prime, for many splits of one parent product, the **parent's** two ESCAPE cuts and a matching ordinary window miss: separately chosen odd characters with one shared prime component have total absolute phase `≤exp(−(log p)^.1)` on the two respective inventories. Each such parent also admits many strict signed, activated drops.

Label: PROVED relative to the following inputs. §§2–4 and §7's strictness estimate are unconditional (Mertens, dimension-one upper linear sieve, second derivative bound, Erdős–Turán, Koksma). Dirichlet GRH as in [z84 LIT_SCOUT §2](../z84/LIT_SCOUT.md) (external Lean verification reported, unrefereed; deductions not formalized) is used only for the prime supply of H and the factors of S and B (twisted prime number theorem with error `O(√Y log²(qY))` for log-weighted primes up to Y and characters modulo q), and in §6 (also PNT, standard explicit formula and partial fraction expansion for primitive Dirichlet L-functions). Activation uses [z121 REM §4](../z121/REM.md) and its inputs; §1.1 uses [z121 PACK §6](../z121/PACK.md). No priority claim.

Scope: A branch means a kept divisor a of the parent product. The obstructions concern the ordinary window `X=(p+W)/4` and that parent's ESCAPE (2) tests, not the δ-children's own tests. The children are nonterminal, but **not shown unpaid at their own sites**. Only selected starts, one generation. §1 uses a nonleast parent v; §7 gives both v's least with ordinary offset `3W` instead of W. No ES proof or disproof.

Review: cross-model [Opus, ACCEPT-WITH-FIXES](../../data/z122/xreview/REVIEW_PHASE_OPUS.md), author `dd00678ec`, review `34d2eab8e`. §§1–7 checked, including toy replays of the site algebra, payment and reciprocity; not the §2–3 selection in a full instance, detailed sieve bookkeeping or all explicit-formula constants. Prior notes taken as cited. F1–F9 addressed below and in the export proposal, not re-reviewed.

Triage: METHOD-CX (proposed export: merge into the z121 BUDGET §4 line in `FRONTIER.md` §6, not a new line; mention in the z122 `WAVES.md` entry).

STATUS delta: none

|Screen|Use|
|---|---|
|F1 odd squares|The signs of the markers and initial diagonals, in particular, are impossible there.|
|F2 8/131, 8/241|The offset `4X−p` and the reset congruence `δQ≡−1 mod 4t'` with `t'=4` use numerator four. No payment claim at either numerator, or on the C-even part of ★.|
|F3 composites|The prime sign supply and the ordinary completion test use primality. There is no Type II implication at 4545.|
|F4 restricted zeros|Both types are allowed at the ordinary window. No inference to any prescribed line, prime modulus or small control input.|

**Screening.** The average is over auxiliaries at the prescribed p, not inputs. No BM-to-class inference, no use of a fixed search, no copying a factor to a new quotient and no transport of a lifted solution. I tried to use all-failure to force the inverse characters of [z121 PACK §§6–7](../z121/PACK.md) into a contradiction across branches. At these moduli even a `log |G|` absolute-phase allowance would be very expensive. The result below rules out a particular shortcut past that cost: on whole true inventories one can have an allowance tending rapidly to **zero**, even with many common negative markers and sign-changing re-splits. The only overlap of distinct moduli is one prime `H≤(log p)^10`: their quotients by H are pairwise coprime, so prescribing the same component at H suffices by CRT. This says nothing against arguments using a large common factor, or requiring the **same** character on both rows at a fixed W.

Compare [z103 FOURIER §§9–10](../z103/FOURIER.md) on hitting subboxes passing short-translation joint odd-character Gram tests, [z108 POWER §7](../z108/POWER.md) on a single late slot with a large private prime, [z117 CAT4 §9](../z117/CAT4.md) on forced windows whose signed divisor ratios miss −1, and [z121 BUDGET §§3–4](../z121/BUDGET.md) on why one cannot identify lifts at unrelated moduli.

## 1. Statement

Put `L=log p`, `J=⌊L^.02⌋`. Fix **any** prime `H≤L^10`, `H≡3 mod 4`, `(H/p)=−1`. A hard prime here belongs to the six Mordell classes of `STATUS.md`. We use `(H/p)=−1` only to ensure `H≠3,7`, since 3 and 7 are squares modulo p. Such H exist by Dirichlet GRH: in `[Y,2Y]`, `Y=L^8`, sum `log b` over primes b, selecting `b≡3 mod 4` by the two characters modulo 4 and weighting by `(1−(b/p))/2`. The sum is `Y/4+O(√Y log²(pY))`.

There are `p^(.5−o(1))` choices of a parent product `x=p+w`, `√p/1000≤w≤√p/900`, each with the following simultaneous properties. There are `≫J` distinct odd divisors `a` of x, all `p^o(1)`, on a single divisibility chain with **successive ratios squares**. At **each** `W=4w−a≡3 mod 4` include both rows:

| row | full inventory N |
|---|---|
|ordinary at `X=(p+W)/4`| `p+W=4X` |
|parent's reduced ESCAPE inventory| `4p+W=4x−a=qQ/7=q'u'`, independent of δ |

Distinct W's have gcd **exactly H**, with `H∥W`. Some J distinct primes b occur in **every** a, and another J in **every** X, all `b≡1 mod 16`, `(b/p)=−1`, `b≤2L^100`. For each a take the following [PIVOT §7 (7)](../z121/PIVOT.md) starts and children:

```
 t=1, v=7,   q=7a=4s−1,   u=x/(7a),   Q=4uv−1,   r=7(4w−a)=7W,
 q'=δQ,   u'=a/δ,     t'=4,    w'=W,    v'=⌈q'/(4W)⌉.
```

Both sites can be required signed negative and activated, with the opposite pair compulsory given the first two runs, and `r'<4W<r`. For **each** a at least `2^(J−1)` choices of δ from the squarefree products of the first J markers work. The parent splits change u and q; this is neither a fixed `(q,z)` orbit of REM nor the simultaneous CRT schedule of PIVOT. At the parent `2w<q` is **not** required (REM §4), and v is not least; see §7 for least v.

There is an odd character `χ_W` modulo W at each row, with the **same prescribed component** `(·/H)` at H, even component on `W/H`. Thus choosing **either row at each W**, even with the choices varying, gives component selections of one character on the lcm. I suppress the row index; I do not identify the two characters at one W. Write `‖z‖` for absolute argument in turns (`≤1/2` on the unit circle). Then

    ‖χ_W(p)‖ + ‖χ_W(2)‖ + Σ_{b prime | N} v_b(N) ‖χ_W(b)‖ ≤ exp(−L^.1).    (1)

In addition, **after the rows have been fixed**, for each W prescribe arbitrary unit-circle values on any list of up to `ε L/log L` further distinct primes `≤L^100` prime to `2NW`, for a sufficiently small absolute `ε>0`. The characters can meet all these prescriptions to within `L^−8` in turns, still with (1). Each list may depend on the rows and choices already made on other rows, but is fixed **before choosing its own character**, not by inspecting that character. In particular the list may be drawn from the primes through `2 log²p`, or through any fixed multiple of `log²p`.

**Effect on payment.** At an ordinary row there is no completion: two opposite divisor residues of `pX` would give a signed product of value −1, impossible by (1). For the exact equivalence factor `(Wy−pX)(Wz−pX)=(pX)²`, as in BUDGET §1. At the parent fan row neither `E≡−1` nor `E≡−p mod W` is possible for **any** `E|N`. Thus both of the **parent's** [ESCAPE §1 (2)](../z121/ESCAPE.md) tests fail: with `ρ=7W` these require one of the indicated residues modulo `784W` for `E|7N`, hence `7∤E` and `E|N`. The δ-children share the product `q'u'=N`, but their **own** ESCAPE tests would be on `q'Q'=16v'p+r'`, `Q'=4u'v'−1`, and are not addressed.

By subadditivity of absolute phase, any total `<1/2` in (1) already excludes a signed product of value −1. Thus (1) tolerates enlarging the exponent allowances by `exp(L^.1/2)`. Nor can any unpaid auxiliary prime ℓ as above equal **either sign** of such a product modulo W: prescribe `χ_W(ℓ)` within `L^−8` turns of `i`, a quarter turn from both 1 and −1, while the two signs of the product lie within `exp(−L^.1/2)` turns of those points. The character may be chosen separately for each attempted rewrite. These are modular exclusions, not just identities in the rationals. A paid prime in a different row does not cease to be unpaid here.

### 1.1 Why an odd character?

For **any** list of units modulo W with −1 missing from the signed products (one digit `0,±1` per entry), PACK §6 actually yields an **odd** character with sum of absolute phases at most `10⁶ log²(2φ(W))`. Indeed otherwise run its proof only on the odd characters: take a maximal dissociated sublist of the weak odd ones and test only the odd nonweak ones on the reserve. Maximality still expresses every tested weak character with coefficients `0,±1`, and the block and reserve estimates and union bounds are unchanged. The resulting law on positive subset products has Fourier moduli `<1/φ(W)` at every odd character. Its autocorrelation at −1 is positive by inversion: the squared moduli occur with positive sign on the even characters, including the principal term 1, and negative sign on the odd ones. This supplies two opposite products, a contradiction. This is a signed-box statement, not an odd-character version of arbitrary unsupplied targets.

Conversely (1) is much stronger than that necessary test. Even if the packets are selected depending on earlier choices, every path with the stated total per-prime exponent allowances has phase `o(1)` **at the row actually funding it**. A long word with those net exponents need not be short as a formal word. Neither the necessity nor the construction permits moving a packet between the two inventories for free.

## 2. A majority large-factor lemma at the square-root scale

Here p need not be prime. Uniformly on an interval of length `T≍√p` around numbers `≍p`, in **any one** progression modulo `A≤exp(L^.12)`, more than `.51` of the entries have a prime factor exceeding `p^(.5+δ)` for an absolute `δ>0` and sufficiently large p. The implied constants for the interval may be fixed, e.g. lower and upper length ratios `10^−5,1`, location ratios `1/2,6` suffice below. No reducedness required.

**Middle band.** For `0<δ<.001` the expected number of prime factors in `[p^(.5−δ),p^(.5+δ)]`, counted once, is `O(δ+1/L)`, with constant independent of δ. For clarity, write the progression as `n≡c mod A`. On a dyad `R≤r<2R` meeting the band, count pairs `n=rs` with r prime. Fix `r≡b mod A` a unit class; then `s≡c/b mod A`. For squarefree `d≤p^.01` prime to A, the number of such pairs with **integer** r divisible by d is

    T log 2 / (A² d) + O(p^.48).                                      (2)

Indeed r runs on one progression of step `Ad`. For each r count s by subtracting floors at the two interval endpoints U; the phases are `(U/r−c_b)/A` with `c_b` a representative of `c/b`. The smooth term is `(T/A)Σ_r 1/r`, with endpoint error `O(T/(AR))`. Through frequencies `1≤j≤p^.03` the second derivative in the progression index has magnitude `≍j p A d²/R³`, between `p^−.51` and `p^−.44` for large p. The second derivative test divided by the progression length `M≍R/(Ad)` costs `≪p^−.22+p^.255/M`. Erdős–Turán gives discrepancy `O(p^−.03)` and Koksma's inequality gives the same bound on the mean sawtooth error, since the sawtooth has bounded variation on the unit interval. This gives (2), allowing endpoint conventions by taking a half-open interval.

Apply the upper linear sieve to r at level `p^.01`, sifting primes below `p^.004` off A; the dimension-one product hypothesis follows from Mertens since omitting primes decreases each inverse product. The main cost is `≪(T/A²)·A/(φ(A)L)` and the summed errors are `≪p^.49` per b. Summing over the unit b gives `O(T/(AL))` pairs; primes r dividing A cannot occur in this band. Sum `O(1+δL)` dyads. Prime squares in the band contribute negligibly: in `n=m r²` one has `m≪p^{2δ}` and `O(1)` choices of r per m by the interval length. Higher powers cannot occur.

**A strict gain over half.** Let f be the log of the `p^(.5+δ)`-smooth part of n divided by L. Below the band sum the prime power divisibility probabilities. For primes off A they are `1/r^j+O(A/T)` at each power; the total normalized rounding cost is `o(1)` since there are `O(p^(.5−δ) L)` such powers up to the upper endpoint. At primes of A allow the forced powers through `v_r(A)` and sum the remaining geometric probabilities with that shift and the same rounding error. The extra cost is at most `(log A)/L`. Thus by Mertens and the band bound `E f≤.5+O(δ)+o(1)`. Fix δ so small this is at most `.501` eventually.

Let `g=L^−1 Σ_{r≤p^.1 prime, r∤A, r|n} log r`. By Mertens and partial summation, `E g=.1+o(1)`, `E g²=.015+o(1)`: the diagonal contributes `.005`, the off-diagonal `.01`, using the same rounding bound on products. Omitting primes of A changes the first sum before normalization by at most `log A`, and the diagonal by at most `.1 L log A`. Let B be the event of no prime factor above the threshold. On B, `f=1+O(1/L)`, so `Pr(B)≤.502`, and

    E(1_B g) ≤ √(.502·(.015+o(1))) < .087.

Off B we have `f≥g`, giving `E(1_{Bᶜ} f)>.012`, hence `Pr(B)<.49`. This proves the lemma. The strict improvement is useful: a single application to each of two related inventories now gives a positive joint proportion without an independence assumption.

## 3. Uniform elimination of small relations

Consider `N=g p+W`, `g=1` or `4`, `W≍√p` odd, `H∥W`. Set `M=W/H`. Restrict to N with the large prime R of §2. For all but `o(√p exp(−L^.13))` values of W the following holds simultaneously:

* On the primes of `2N`, and **any** list of auxiliary primes as in §1, there is no nonzero vector of integer coefficients `j_b` satisfying

      ∏ b^{j_b} ≡ ±1 mod M,
      |j_b| ≤ 3⌈exp(2 L^.1)⌉     on primes of 2N,
      |j_b| ≤ 3⌈L^10⌉           on the auxiliary list.               (3)

All axes are units. In this step the exception count is on the **whole interval**, before any progression restrictions. Indeed we may discard `ω(N)>L^.2` or `ω(W)>L^.2`: use `2^{ω(n)}≤τ(n)` and the bound `O(√p L)` for the sum of τ on each interval by counting the smaller divisor. Here ω counts distinct primes.

Write `N=R T₀`, with `T₀≪p^(.5−δ)`. The large prime occurs once. Substitute `R≡gp/T₀ mod M` in (3). What remains is a positive rational F depending only on `T₀`, the list and the coefficients, **not** on W or R. It cannot be 1: the p valuation is `j_R`, and with this zero use unique factorization on the other axes. Thus M divides one of two nonzero integers `num(F)±den(F)`, of log size `≤exp(3 L^.1)` for large p. Each has at most `exp(O(L^.1))` possible prime powers dividing it; with `ω(M)≤L^.2` there are `exp(O(L^.3))` candidates M, which fixes W. This is the reason to count prime powers up to the specified **distinct** support, not to apply a worst-case divisor estimate at this height.

For fixed `T₀` the coefficients off the auxiliary list cost `exp(O(L^.3))` choices. The lists and their coefficients cost at most `exp(112ε L+o(L))` by direct enumeration. Choose `112ε<δ/2`. The total count after the ω discard is `≤p^(.5−δ/2+o(1))`, proving the assertion. This argument uses a private large prime **inside each actual inventory**. No smoothness of the remaining cofactor is needed.

## 4. From elimination to compatible phases

Use uniform **even** characters of M. The mean of their monomial of frequencies `j_b` is zero unless the axes multiply to ±1 modulo M. Thus by (3) the law on their values on these axes agrees with independent circular Haar measures on all trigonometric polynomials of the indicated coordinate degrees. For an integer `B≥2` use the circle probability density proportional to

    |1+z+⋯+z^(B−1)|⁴ .

Its degree is `2B−2` and its mean of `|1−z|²` is `O(B^−2)`: before normalization the denominator is `Σ_j (B−|j|)₊² ≍ B³` and the numerator the sum of squared consecutive differences, `2B`, by Parseval. Center at any desired value on each axis and multiply the densities, using B the respective ceiling in (3) without the factor 3. The mass is exactly one also on the character ensemble, and the weighted mean of the sum of the chord errors squared times `B²` is `O(#axes)`, by the same polynomial identities. Hence some even character has every error in turns `≪√L/B`.

Use the desired values divided by `(b/H)` on these axes; multiply that even character by the prescribed H-component. Target 1 on all primes of `2N`, use the requested values on the auxiliary list. This gives (1) including p since `p≡N/g mod W`, and proves the prescription assertion. It remains to produce the linked rows: when their pairwise gcd is H to the first power, all the other moduli M are coprime, so **any** chosen even components give the asserted single character on the lcm by CRT.

## 5. Realizing a large signed subfan

All choices are at the given p. In particular H is not 3 or 7, by the hard classes. Choose a product S of J or J+1 distinct primes of negative character at p so that

    S≡1 mod 16H²,         S≡p mod 7,         (S/p)=−1,

with each prime `1 mod 16H²`. Use an odd number of primes and impose 1 modulo 7 except for one factor. For a product B of J other such negative primes use the classes 1 throughout. The interval `[L^90,2L^90]` suffices: in each desired class modulo `112H²`, the sum of `log b` over primes b with `(b/p)=−1` is `L^90/(2φ(112H²))+O(L^45 log²(pL^90))` by Dirichlet GRH. The factor `1/2` comes from weighting by `(1−(b/p))/2`; every character modulo `112H²` twisted by `(·/p)` is nonprincipal. Thus these are genuine primes, selected before w. Put

    P₀ = product of primes ≤ 2J+7,       b₀=1+16H²·7 B P₀,
    a_i=S b₀^{2i},    1≤i≤J,          D=a_J.

Every a has precisely the prime support of D, is `1 mod 16H²`, and is negative at p. All are `p mod 7`, and `S mod B`. In particular `D` is prime to `2·7·H·B`. Also `log D ≪ J² log L` by Chebyshev.

Choose one progression for w with

    w≡−p mod 28D,     4w≡1+H mod H²,      4w≡S−p mod B.              (4)

Write `W_i=4w−a_i`. These congruences make `H∥W_i`, force `7a_i|x` with `4|x/(7a_i)`, and `B|(p+W_i)/4`. No 2,7 or prime of DB divides any W: at 7 its residue is `−5p`; at odd primes of D and B the residues are `−4p` and `−p`, respectively. For every other prime different from H dividing some `a_i−a_j`, `i≠j`, impose on w a class making **all** `4w−a_i` units there. This is possible: through `2J+7` there is only one residue to avoid since `b₀≡1` there; beyond there are at most J. Hence the pairwise gcds are H. The resulting progression modulus A has `log A ≪ J⁴ log L` by the sizes and number of differences.

As w varies on this progression in the stated interval, each inventory `p+W_i` and `4p+W_i` traverses an interval of length `≍√p` on one progression of modulus `4A`. Thus by §2 and inclusion-exclusion, for each index a proportion `>.02` have the requisite large factor on **both** rows at that index. The exclusions in §3 for either row are negligible even on this progression. Summing over the indices, a positive proportion of w have `≫J` good indices, giving the count and §4 for both systems. We keep only those indices: no claim about every divisor a of x. The other markers in §1 are the factors of B.

Finally verify the dynamics. For a kept a one has `q≡−1 mod 4`, `χ_p(q)=−1` since `(7/p)=1`, and `Q≡−1 mod 16`. Any squarefree product δ of the first J markers is `1 mod 16`, so `7δ|q` and `δQ≡−1 mod 16`. Half those products give `χ_p(δQ)=−1` since flipping any marker changes the sign, and `p∤Q` by `aQ=4p+W`. Thus the displayed reset is valid, `q'u'=4p+W`, `r'=4v'W−q'` lies strictly between 0 and `4W`, and `0<r=7W<4w·7`. Here **v need not be least at the parent** (`q<4w` for large p); this is the arithmetic transformation (7), not the `r<4w` regime of PIVOT's order bound. Both sites satisfy `p>16 max(w_site,r_site)²` since `W<4w`, `w≤√p/900`. Apply REM §4. The parent has `r>1` by size. At a child, `r'=1` would be equivalent to `δQ≡−1 mod 4W` by the choice of `v'`. But `δQ|aQ=4p+W`, so (1) excludes even `δQ≡−1 mod W`. This proves nonterminality, not failure of the child's own ESCAPE tests. ∎

## 6. How much of the Legendre link is missing?

At either inventory `N=gp+W`, `g=1,4`, the odd Jacobi character `λ_W=(·/W)` has

    λ_W(b) = (−W/b) = (p/b) = (b/p)

on every odd prime b of N, by reciprocity and g square. In particular this holds on the many negative markers. Consequently `ν_W=χ_W λ_W` is **even**, trivial on the H component, and agrees to within `exp(−L^.1)` in turns with `χ_p=(·/p)` on the odd prime factors. Taking `χ_W(b)` near `λ_W(b)χ_p(b)` on further odd primes gives

    ν_W(b) ≈ χ_p(b)    (within L^−8 in turns)

on the union of **all odd primes of N and any requested sparse list** of §1, omitting nonunits. The same list can be used on both rows. For example, include the odd prime factors `≤L^100` of the other inventory in a common list: these are at most `2L^.2` and were not needed to prove (1). For the statement about `ν_W`, use the letter prescription only on odd primes not already paid. This link does not assert agreement of the characters on all primes, or agreement between inventories outside the indicated tests.

**On dense lists this cannot happen.** Quantitatively, for any odd character χ modulo `W≍√p` and the corresponding `ν=χ λ_W`, each of the following occurs at `≫L²/log L` primes b not dividing `2pW`:

* `b≤2L²`, χ(b) bounded away from 1;
* `b≤3L²`, ν(b) bounded away from `χ_p(b)`;
* `b≤16L²`, `(b/p)=−1` and χ(b) bounded away from 1.

The constants in “bounded away” are absolute. Here is the calculation to specify the GRH input. For any nonprincipal character θ of modulus `m≤6p²`, conductor f, and `Y=C L²` with fixed positive C,

    |Σ_{b≤Y prime} θ(b) log b log(Y/b)| ≤ √Y (log f + o(L)).         (5)

For the primitive character the smoothed explicit formula for `−(L'/L)(s,θ)Y^s/s²` gives the nontrivial-zero terms `−Σ_ρ Y^ρ/ρ²` and `O(log(2f) log²(2Y))`. For detail, shift to `Re s=−1/2` as in the standard explicit formula, on which the functional equation bounds the logarithmic derivative by `O(log(f(2+|Im s|)))`; the only other pole crossed is at zero. After removing a possible trivial-zero term there, the constant and linear Taylor coefficients of the logarithmic derivative are `O(log(2f))`, by the gamma factors and partial fractions (subtract the logarithmic derivative at 2; the zero sum of `|ρ|^−2` is `O(log(2f))` by the calculation below with σ=2, with a constant comparison of denominators). Prime powers and omitted Euler factors cost `O(√Y log²(2Y)+log(2m) log²(2Y))`, using Chebyshev for the former. By the real part of the partial fraction formula at `σ=1+L^−.5`,

    Σ_ρ (σ−1/2)/|σ−ρ|² = (log f)/2 + O(1+1/(σ−1)),

by absolute convergence of the Euler logarithmic derivative and GRH for the left side. Since `|σ−ρ|²≤(1+O(L^−.5))|ρ|²`, this gives `Σ|ρ|^−2 ≤ log f + o(L)` as required. All these estimates are uniform here; L denoting `log p` outside the L-function notation.

The full positive weight is `Y+o(Y)` by PNT. For the first two claims apply (5) to χ and `ν χ_p`, whose log conductors are at most `(.5+o(1))L` and `(1.5+o(1))L` respectively; the latter character is nonprincipal by the p component. For the third sum `(1−χ_p)(1−Re χ)` with the same weights and use (5) on the three nonconstant terms: the loss is at most `(3+o(1))L√Y`. All three inequalities leave a positive fixed share of Y as phase deficit. Deleting primes below `ηY` for sufficiently small absolute η costs arbitrarily little of this share by PNT and partial summation; the remaining weights are `O_η(log Y)`. This proves the claims.

## 7. Both v's least and still a strict drop

**Variant.** One can instead take `q=a`, `v=t=1`, `r=W=4w−a≡1 mod 4`, `Q=4u−1`, `u=x/a`. Take the ordinary offset `3W`, i.e. `X=(p+3W)/4`, in place of W. Use the same `q',u',t',w',v'` and conclusions of §1, with `r'<W` and at least `2^(J−4)` choices of δ per kept a. The phase modulus is W on **both** rows, thus a projection at the ordinary offset, enough to exclude a completion there. Here `qQ=4p+W` is exactly the **parent's** ESCAPE inventory. Since `v=t=1` and `(4p+W,4W)=1`, failure of both parent cuts exhausts the (19a) integrality test on that ordered pair by ESCAPE §1. The δ-children's own cuts remain untested. This is a separate choice of parent products. Now `0<r<4w` as well as `0<r'<4W`, i.e. both v's least. Still `2w<q` is false at the parent.

**Changes in §5.** Replace 7 by 3 in the AP prescriptions on the individual primes, taking them 1 mod 3 throughout. Use J negative markers in S as before, and multiply them by one further distinct prime `3 mod 16`, `1 mod 3H²`, of the sign making S negative. This gives `a_i≡3 mod 16`, `a_i≡1 mod 3H²`. Use `b₀=1+16H²·3 B P₀`. Replace (4) by

    w≡−p mod 4D,     w≡2 mod 3,     4w≡1+H mod H²,     4w≡S−p/3 mod B.

Then `W_i≡1 mod 3`, all overlap exclusions work as before, and `B|(p+3W_i)/4`. In §2 the ordinary progression modulus is `12A`; in §3 take `N=p+3W`, still `N≡p mod M`. These changes have no effect on the proofs of (1)–(3). For the Legendre link on odd unit primes of N use the odd character `(−W/·)` of modulus `4W` for the fan, and `(·/(3W))` for the ordinary row: each equals `χ_p` on these primes, with H-component `(·/H)`. For (5) the extra factors in conductors cost `O(1)` in logs only.

**Strictness.** It suffices to add an event of probability `1−o(1)` at each index before summing in §5. On the full progression there, consider

    z = Q/(4W) = p/(aW)+1/(4a).

Its fractional parts have discrepancy `O(p^−.04)` uniformly in the index: through frequencies `h≤p^.04` the second derivative in the progression index has magnitude `h p^(−.5+o(1))`, the length is `p^(.5+o(1))`, and the normalized second derivative bound and Erdős–Turán suffice as in §2. For a squarefree product δ of the J markers let the desired event be `{δz}∈(3/4,1)`. It gives exactly the strict inequality `r'<W` with the least `v'`. On the circle the mean is `1/4` and two distinct δ's have covariance

    O(gcd(δ₁,δ₂)²/(δ₁δ₂)) = O(L^−90).

Indeed the interval indicator has nonzero Fourier coefficients `O(1/|n|)`, and common frequencies after dilation are multiples of the lcm (use Parseval). Since the squarefree products differ, `δ₁δ₂/gcd(δ₁,δ₂)²` contains a prime marker from their symmetric difference, hence is at least `L^90`. Passing to the progression costs `O((δ₁+δ₂)p^−.04)=o(1)` in each mean and joint mean since the event and intersection are unions of that order of intervals or fewer. Thus within **each** parity of the number of markers the fraction of products giving this event has variance `o(1)`, including the diagonal contribution `O(2^−J)`. Except on an `o(1)` fraction of w, both parities give at least a `1/8` fraction each. Choose whichever parity makes `χ_p(δQ)=−1`. This gives the claimed multiplicity, sign, strictness and least exponents together, with activation by the same size checks. ∎

## 8. Gap and next test

At the examples even testing every *individual* unpaid small prime for a cheap rewrite fails, and any sparse choice of auxiliary phases fixed before the character still leaves a feasible character. On the other hand (5) says that any character as in (1) has a positive proportion of the negative primes through `16L²` refusing such concentration. A different approach could try to leave the generic large-factor case of §3 **before** seeking a low-cost rewrite: for both inventories at a common W require a mixed relation modulo `W/H` on their actual factors which survives neither single-row elimination. To see the scale, suppose the two respective cofactors had product `<p^(.5−η)` for fixed η. Then the enumeration of §3 would remove the two large factors at once: enumerate both cofactors at cost `O(p^(.5−η) L)` and both large-prime exponents, substituting for each as in §3. A resulting rational identity has opposite large-prime exponents by the p valuation, hence is a power of the tautological relation `4(p+W)≡4p+W` by unique factorization. All other bounded relations cost the same divisor estimate (decrease ε in terms of η). The majority lemma does not give that: the cofactor product may be nearly p. Finding a common character for the two inventories at one W remains open here, and an arbitrary mixed signed relation need not be spendable in either row. The needed bridge is to cancel one inventory with actual capacity on the other, or force rows outside the selected families by a genuinely dense constraint. I have neither. No assertion here about all starts or about ordinary ES at any uncovered prime.
