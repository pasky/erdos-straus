# Hostile cross-lab review: z136 TURNSTILE (Opus 5.5 on Astra work)

Target: `notes/z136/TURNSTILE.md` at `e3518ffcf`. The diff `fe0055107..e3518ffcf` touches only this note: no scripts or data.
Reviewer: Claude Opus (side agent z136-rturnstile). Internal review only, not refereed.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in §§1–5. The fixes below are a small justification gap in §2,
an undefined symbol, and wording that could be misread. No CLAIMED proof of ES, and no major flaw.
**Triage:** I agree with BARRIER-SCOPED. The root cause is the same as RANKS: short multiplicative relations modulo a large
label are rare, and small labels are not covered. So in FRONTIER §6 merge it into the RANKS/CIRCULATE line rather than
adding a new one. STATUS delta: none (agree).

## 1. Line-by-line checks (by hand)

**§0 setup.**
* X: `4/p−1/N=R/(pN)`. Y: `4/p−1/(pN)=R/N`. S: `4/p−1/(pN)=R/(pN)`, with `N=(R+1)/4`. All three are correct.
* Splitting `R/Z` with `w=u/v` is correct, since `(R,Z)=1` on X and Y.
* Dictionary semantics: `−a²/b ∈ H∖(−P₀)` exactly when `b/a² ∈ H∖P₀`, so the correction z exists. Correct.

**§1 Proposition.** Every step checks:
* **Lifts in `E₂`.**
  * X: `p≡4N=m (mod R)`, so the cost after substitution divides `mN | m²`.
  * S: a hit must use p, because `u+v≤N+1<4N−1`. Then `p≡−r^{∓1}` with `B(r)|N`, so the substituted cost divides `N²`.
  * Y: no substitution is needed.
* **Primitivity and lattice.**
  * X: `|v_l(t)|∈{1,2}` at a simple prime, and a square cannot be `≡−1`, since `(−1/R)=−1`.
  * Y: the 2×2 determinant at two simple primes is `v_{l2}(t)−v_{l1}(t)∈{±1,±2}`. Index 2 would make one of `m, t, mt` a
    rational square. m is excluded by its simple prime; t and mt are `≡−1` and excluded by Jacobi.
  * Hence every integral vector of L gives a class `±1`, and this holds on all three faces.
* **Determinant doubling.** `w_i²/w_{i+1} ∈ E₆` has class ±1, so `v(w_{i+1}) ≡ 2v(w_i) (mod L)`.
  * The extra column exists: row-reduce on the invertible simple-column block.
  * My own bounds are `|det| ≤ 4M` (S), `8M` (X) and `12M` (Y, a 3×3 matrix with 6 terms), where `M=max v_l(m)`. All are
    below the stated `24M`.
  * The same argument also shows that no `q₀≠1` in D can have `q₀²=1` with `q₀²∈D`, so D contains no nonidentity class
    of 2-power order either.

**§2 X before payment.**
* **Active t.** `t = ã²/(b̃z̃) ∈ E₄`: before substitution each slot is used at most twice, and z sits on reserved slots,
  disjoint from the positions.
* **Order of γ.** "Order 2h, `γ^h≡−1`" is correct even for composite R. If `γ^e=−1` then `e/h=2e/ord` is odd, so
  `γ^e=(γ^h)^{odd}=γ^h`.
* **h ∈ {1,3}.** e is odd and `|e|≤4` at the simple prime l, so `h∈{1,3}`. All active t are powers of γ, so they all use l.
* **h=3 branch.**
  * `P₀∈{1,⟨γ²⟩}`, and `γ²∉−P₀` in both cases, so γ² must be represented.
  * Its representative r̃ is `γ^j` with `j≡2 (6)` and `|j|≤2`, so `|v_l(r̃)|=2`. This forces both p and l onto the reserve.
  * Then `|v_l(t)|≤2<3`. Correct.
* **Arrow count (H={±1}).**
  * Odd case: each target holds exactly one of the slots {p, l}.
  * Even case: each head holds one, unless some target holds both. In that case every other arrow's head is that
    position, and heads are distinct.
  * Either way there are at most two active arrows. Correct.
* **Cycle case.** Length 2, with `b̃=ã^{−1}`, since the classes are ±1 in `⟨γ⟩/±1 ≅ ℤ/3`.
  * With p upstairs, the product `m·r` satisfies `r≥1/N`, so it is `≥4`. Correct.
* **Gap (fix 1).** "Any full squaring orbit in D has all its substituted lifts in L … In particular this holds on the
  projected dictionary H/⟨−1⟩" does not by itself cover dictionary elements of 2-power order. Those are not on a squaring
  cycle. The conclusion is still true: doubling is injective on `ℚⁿ/L`, and every squaring sequence inside the finite
  subgroup ends up periodic, hence in L. Going back, the starting vector is in L too. This needs one sentence.

**§3 counts.**
* **S.** The label count `≪U^{1−1/13+ε}` uses 13 digit groups and `|e|≤12` (the two extra 2's of m). `f/m^i` is fixed, not
  1, and polynomially bounded. The no-simple-prime labels number `≪√U`. There are `τ(N²)` classes of p per label (coprime
  pairs with `uv|N`). The sum is `≪P(log P)^{−C/13+o(1)}`. Correct.
* **X rank count.**
  * There are 169 variables, and `169·6<2000` gives a variable of size `≥T^{1/2000}` in f.
  * Eliminate it with g, count R by RANKS §2, then recover it.
  * R is coprime to N on X and Y, and to the constant power of 2. Correct.
* **Y rank count.**
  * `T≤P^{1/200}` gives the largest variable `≫(PT)^{1/169}≫T`.
  * After dividing by `m^i`, the exponents are `≤12`, and `169·12<3000`.
  * The y and z columns `(1,i,·)` and `(1,j,·)` with `j≠i` are independent, and the `m,f` minor `j−i≠0` gives the saving
    `T^{1+1/3000−ε}`. Correct.
* **Simple-prime condition.**
  * I re-derived both cost bounds: `B(t)|(8V)^4` (X) and `(8V)²` (Y). The 2-adic cases `v_2(N)=0, 1, ≥2` were checked
    separately.
  * `V≫T^{1/4}` holds (Y even gives `T^{1/2}`).
  * The sum is `≪P T^{−1/8+ε}+P^{.505+ε}`. Correct.

**§4 lemma.**
* **Identities.** `kR=4da²+1` and `kb=pa+c` are correct, with `1≤k≤p` and `p/4<x≤p/2`. Also `k≡3 (4)`, since
  `4da²+1≡1` and `R≡3`.
* **Discarding large `η(x)`.** Costs `≪P^{.995}`, with p fixed via `k|4da²+1`.
* **Bounding `H₀`.**
  * `H₀≥a d₀/η(ad)`: primes of `(d,b)` are removed, and `η(ad)≤η(x)`.
  * The step `η(N)≤P^{.01}bd/d₀` then gives `kcd₀≪P^{.04}`.
* **Case `d>P^{.1}`.** `(d,b)|ak−c` holds (reduce `kb=4a²cd−ka+c` modulo `(d,b)`). For nonvanishing: `ak=c` forces
  `a=1`, since `(a,c)|b`. Then `k|p` with `3≤k<p`. Correct.
* **Case `d≤P^{.1}`.**
  * The two sets of simple primes are disjoint.
  * `H₀≪P^{.03}a`, since `N≪P²a` (even simpler than the note).
  * `r≪P^{.14+2/3}`.
  * The Pell-type identity `(8cda−k)²−16cdkr s²=k²−16dc²` is correct, and nonzero since k is odd.
  * The ideal and unit count is standard, and the exponent sum `.947<.999`. Correct.

**§5.**
* **★.** `p=4·1·V·C−1−V` and the denominators `VC, pC, pVC` sum to `4/p`. Correct.
* **Small labels.**
  * S misses at `R≤K`: every prime of `(R+1)/4` is Jacobi-positive at R (reciprocity, and 2 only when `R≡7 (8)`), so an S
    hit forces `(p/R)=−1`. In fact this holds at **every** R.
  * In the conditional version, all X,Y slots are positive at `R≤K`:
    * frozen l: `(l/R)=(−R/l)=(p/l)=1`;
    * the residual prime, by the total sign `(N/R)=1`;
    * 2: only when `R≡7 (8)`.
    So there are **no X,Y hits at R≤K**, which makes the small-label part of the "unsigned" extension vacuous (see fix 3).
* **Local law (5).**
  * Frozen odd l: `2l/(l−1)`. l>W: `≥1/2` of the classes survive since `W>2n`.
  * The averaging-then-choose-a-cylinder step is a valid Markov argument.
  * The singular-series uniformity holds, because the precision goes one digit beyond the frozen valuations.
* **Losses.**
  * X,Y: `R≪F^J` with `O(F^ε)` choices of R; `F≫K^{1/J}` for `R>K`; ℱ is thin. Converges.
  * The dyadic seeds (`F=2^a`, with p's base class making `F|N` certain) are correctly neutralised because their labels
    are `≤K` and Jacobi-positive.
* **★ arrangement.** The class `p≡−1` mod l is not among the forms' roots, since R≡1 (mod l) is impossible for
  `3≤R≤K<l`.
* **Tails.**
  * The fixed-dimension upper-bound sieve for `d≤√P` follows the standard pattern (not re-derived in detail).
  * `O(P/d)` for `√P<d≤2P`.
  * Y with `2P<F≤P^{1.98}` and `η(F)≥F^{.999}`: `P^{.991+ε}`.
  * `F>P^{1.98}`: `η(N)≥η(F)>P^{1.97}`, handled by §4. Correct.
* **Thin families.**
  * `η(F)≥F^{.999}`: `O(U^{.5005})`.
  * `rad(F)≤F^{1−δ}` implies `η(F)≥F^δ`, giving `O(U^{1−δ/2})`.
  * ℱ may contain all squarefull numbers, so "arbitrarily chosen squarefull reserves" means every squarefull divisor of N
    at once. Correct.
* **Reading of (4).** The exactness-along-the-orbit argument is correct, including for 2-power-order elements, where
  `w_q²≠1` contradicts (4) directly.
  * The Y replacement `N/F≡1/(4F)` and the X replacement `N/F≡p/(4F)` are correct.

## 2. Independent replay (EVIDENCE, small primes only)

Scratch: `mktemp -d`, `uv`, `ulimit -v 1000000`, one process, each run under 45 s. The scripts are not committed (only this
file is allowed); they are described here.

| check | range | result |
|---|---|---|
| §1 Prop.: X,S faces with `R<p`, Y with `R<40`. Brute-force D, L (rank over ℚ of the `E₆` vectors `≡±1`), the §1 tests, and every squaring chain in D (any return to a seen class or to 1 counted as a violation) | primes `p≡1 (8)`, `17≤p<700`: 5,124 faces, 2,715 tested, 429 pass | 0 violations; max `2^j/(24M)=0.133` |
| §2: X faces with `dim L≤1`, simple-prime test passing and some `t∈E₄` of class −1. Primitive γ, `ord=2h`, `γ^h≡−1`, `h∈{1,3}` | same p, all `R<p` | 93 faces, h=1: 80, **h=3: 13** (so the h=3 branch is live), 0 bad |
| §4 identities (2), `k≡3 (4)`, `(a,c)=1`, `R≤4x²+1` on all Y hits `a<b` | `p<400`, `R<200` | 105 hits, 0 bad |
| S slot signs: every prime of `(R+1)/4` Jacobi-positive at R | `R<20000` | 0 failures |
| Dyadic seeds: `2^{⌊j/2⌋}|N` on X and Y for `R=2^j−1`, `3≤j≤2M−3`, `p≡1 (2^M)` | `M=3..11`, 39 primes-or-not each | 0 failures |

**Not checked:**
* any numerical test of the asymptotic §3/§4/§5 counts (no practical cutoff);
* the upper-bound sieve and the admissibility details beyond the above;
* RANKS §2 itself (relied on its prior review);
* the correctness of CIRCULATE's exit mechanism (its cross-review is still owed);
* LOGJAM's HL formulation;
* priority, Lean, and the F1–F4 replays.

## 3. Required fixes (by location)

1. **§2, paragraph 2** ("Any full squaring orbit…"). Replace the full-orbit justification for the dictionary with the
   injectivity of doubling on `ℚⁿ/L`, which covers dictionary elements of 2-power order. The conclusion is unchanged.
2. **§5 Theorem, ★ undefined.** Define it in the note (`p=4uvd−u−v`, [LOGJAM](../../../notes/z135/LOGJAM.md) §1) or link it
   at first use.
3. **§5 Conditional extension.** State explicitly that at `R≤K` the statement holds because X,Y have **no hits at all**
   there. (4) itself fails at e.g. `R=3` (`g=2`, since `B(2)|4^J`) and at `R=2^j−1` (`g=2^j`) for every F. So "(4)
   excluded without the Jacobi restriction" must be read as "at every hit". A reader quoting (4) apart from "at every hit"
   would be wrong.
4. **§1 (1), notation.** Write the chain as `q₀^{2^i}∈D` for `0≤i≤j`. The current `q₀, q₀², …, q₀^(2^j)` reads like
   all powers.
5. **§5 Reading of (4), last sentence.** The phrase "common bounded extra expenditure is allowed" is unclear: (4) only
   allows cost dividing `(4F)^J`. Say what is meant, or delete it.
6. **§0 Label/Scope.** Note that CIRCULATE (cross-review owed) is used only for definitions and motivation. The barriers
   do not depend on its exit claims, but their *relevance* as a barrier does.
7. *(Optional.)* In §5(2), the Jacobi restriction serves only to force R to have a prime factor `>W`. The proof gives (4)
   at every `R>K`. Consider saying so, or state K-dependence instead.
8. **§0 Review line.** Update it to cite this review.

**Substance summary.** §§1–4 PROVED relative to the cited inputs, as labelled. §5 PROVED relative to PNT in fixed APs and
the upper-bound sieve, with the HL extension CONDITIONAL. All are scoped as method obstructions, not ES. The work does not
advance the existence of a hit at a prescribed p.
