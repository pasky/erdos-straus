# REVIEW_WIDE_OPUSH — hostile cross-lab review of z131 WIDE §§7–9 (`643c46606`)

Reviewer: Claude Opus (Pi side agent z131-rwideh). The author is Astra (GPT). This is an internal review, not a refereed one.
Object: `git show 643c46606:notes/z131/WIDE.md` (SHA-256 of the blob text `7b6f2766…9e5e64`). The diff `0c563b8d6..643c46606` touches
only this note: §0 gains the §§7–9 Result and Label, and §§7–9 are added. There are no scripts or data in the diff.

**Verdict: ACCEPT-WITH-FIXES** for §§8–9 at the proposed triage **NULL** (partial sign input) with STATUS delta none.
I found no flaw that breaks the deduction chain of §8.3, §8.4 or §9, and no claimed proof of ES. The fixes are about scope
and form: one sign statement is missing its hypothesis, the §0 label omits two dependencies, and one paragraph is muddled.
The verdict is **conditional on §7**, the new determinant variant on which (8) rests entirely. I checked §7 only for its
parameter arithmetic, not against Hughes's proof itself (see Coverage).

## 1. Coverage (exactly what was and was not checked)

| part | depth |
|---|---|
| §8 statement, §8.1 weights | line by line, all quantifiers |
| §8.2 R₀ expansion, divisor moments, truncations, bilinear set-up, length check | line by line; the identity is replayed |
| §8.3 m₀, (9), subset inversion, model comparison, the ∑I_s lower bound | line by line; the inversion bounds are replayed |
| §8.4 diagonal, Chebyshev, the passage to distinct multipliers | line by line, with the exponent bookkeeping redone by hand |
| §9 | line by line. The credit and debt identity is replayed. The CHARGE §3 (2) lock is checked by hand against CHARGE §3 (read at `a0563abc2`) |
| §7 | the length and parameter arithmetic only: (7), the choice of j, the N_β saving against the exp(o(l/w²)) measure, the nonprincipality of λψ, the Lemma 35 and cube-side scaling, and the randomization of ξ. I compared it with CORREL §6 (`48288297a`), its template, which I read. **Hughes's paper was not opened.** The claim that the minor-arc machinery tolerates `M,N′≥x^{1/(2w²)}` is not verified beyond the listed exponents |
| §§1–6 | **not reviewed**. They are older text outside this diff. I used theorem (4) of §4 only as an input to §9 and checked only the §5 lock sizes that §9 reuses |
| CORREL §§4–5 | read for the quoted devices: the subset-inversion error `(1+3^r)binom(T,r)` and the union bound on large factors |

No broad computation was run. The replay consisted of two Python scripts of under 90 s each, run under `ulimit -v 2000000`
in `mktemp -d` scratch (`/tmp/wide_opush.D1YVuz`, `chk.py` sha256 `56ba4331…`, `chk9.py` `1b6b1128…`). They are not committed,
per the task. Their content is summarized in §4.

## 2. Main deductions: what holds

**W₁>0 ⇒ every prime of n_s splits.** I(n) excludes primes ≤z. M allows primes in (z,Z₀] only as split band or profile
hits. R₀=∏_{r>Z₀}(1+λ(r)) vanishes if any large prime is inert. The Q-primes exceed Z₀ and are covered by R₀. Since n<p,
no prime of n is ramified. ✓

**§8.2 expansion.** `R₀(n)−1=∑_k λ(k)C(n/k)` holds when no large prime square divides n. A d with j large primes receives
j shares of weight 1/j, and the identity is replayed (§4). With squares kept, the expansion equals the bilinear sum
exactly, so there is nothing to subtract. The square error is `(XJ′/Z₀)^{1/2}X^{1/2}L^C≪XU^{−20}`. The divisor moments
follow from `τ^j≤τ_{2^j}` (replayed at prime powers) and the omit-a-largest-factor count, using `(8XJ′)^{1−2^{−j}}<X` for
fixed j because `J′=X^{o(1)}`. Truncating at U⁵ costs `XU^{−100}L^C`. The lengths are fine: if k∈Q, then m/u has a
Q-prime, and otherwise it has two. So both sides are at least `Z₀/2≥x^{1/(2w²)}`. The factorization `s n_u=a·h` is unique
because the multipliers have no band primes and h/s is required to be band-free. Every IM test of n_s is a function of m,
since k>Z₀. ✓

**§8.3 m₀.** In (i) the exponent is `η+∑h_i(1−ρ_i+ρ_i log ρ_i+ρ_i log 2)`. I recomputed it from three pieces:
* no hits on `(J′,L²⁰)`, which costs O(1) mass, and on `(exp(L^{1−η}),Z₀]`, which costs `ηw−O(log w)`;
* in each block, no inert hits (mass `h_iw/2`) and exactly ⌊ρ_ih_iw⌋ split hits (mass `h_iw/2`), evaluated by the
  elementary symmetric sum and Stirling;
* the bands, which cost `exp(O(K))=L^{o(1)}`.

All K bands lie at (log log r)/w ≈ .05, inside one block, and that block's count minus K is positive for large w. Note that
a≥1/2+η, with the minimum at ρ=1/2, so (i) is nontrivial only for σ>a. In (ii), m₀=L^{−1+o(1)} because
`log z/log Z₀=L^{−1+o(1)}`. ✓

**(9).**
* The diagonal is ≤J′m₀, using `M≤10`.
* Off the diagonal, the CRT model makes I (primes ≤z) independent of M (primes >z).
* Ordinary primes give disjoint classes, with ratios `1+O(r^{−2})` (no hit) and `1+O(1/r)` (one hit).
* Deleted double hits cost relatively `O(1/z)`. This uses the conditional selection probability `O(1/r)`; I checked the
  ratio (order k)/(mass)·1/(r−1).
* Exceptional primes r>z dividing `su(s−u)` cannot occur in (i), where z=J′. In (ii) they are all forbidden, so only
  no-hit probabilities change.
* Q-primes cannot be shared, since `q>J′` and `q|b` would give `n≡−1`.

The total is `J′²m₀²O((1+log J′)/z)`. The transfer works as follows. Moduli are at most `Z₀^{2r}X^{.76}=X^{.76+o(1)}`, there
are `X^{.76+o(1)}` terms, and each term rounds with error `O(1/X)`. In (ii) the I factor is non-periodic, because
`exp(z)≫p`, but it is correctly folded into the same inversion: primes up to z, with modulus `z^r=X^{o(1)}`. In (i) it is
periodic with period `X^{o(1)}`. ✓

**Subset inversion.** The error `≤(1+3^r)binom(H,r)` follows from `|g(T)|≤2^{|T|}` and `binom(H,t)≤binom(H,r)binom(r,t)`;
it is replayed on random Boolean F. The majorant `binom(H,r)≤∑_{j=⌈r/2⌉}^r 3^j binom(T,j)` is correct, since each prime
carries at most two positions; it is replayed for T<45 with H up to 2T. With r=⌈w^{3/2}⌉ the majorant's expectation is
`exp(−(1/8+o(1))w^{3/2}log w)≪U^{−20}`, but only asymptotically: the j=r/2 term is a saving only once
`log w>2log(162e)`. That is within "sufficiently large p", but the onset is astronomically late. ✓

**∑I_s lower bound.** In (ii), the fundamental lemma at level `J′^{1/2}` and cutoff `J′^δ` gives `≫J′/(δ log J′)` for every
b. Primes dividing 4b sift nothing. In (i), the fundamental lemma up to `J′^δ` is followed by uniform digits on
`(J′^δ,J′]`. The persistence probability is ≥δ (more when r|s). The bounded differences are `c_r≤2(J′/r+1)`, with
`∑c_r²=O(J′^{2−δ})`, so McDiarmid gives the deviation bound `exp(−cJ′^δ/log²J′)`. The transfer to integers uses the period
`exp(O(J′))=X^{o(1)}`. ✓

**§8.4.**
* **Diagonal.** The tail of `ω_{>Z₀}` is handled by taking the k=⌊w/√log w⌋ smallest of 4k factors. Their product is at
  most `n^{1/4}<X^{.3}`, and the mass is `O(log w)`, so the tail is `L^{−(1+o(1))√log w}`. This saves every log power, and
  off the tail `R₀≤L^{o(1)}`. ✓
* **Chebyshev.** In (i) the exceptional set is `L^{−σ+a+o(1)}`, from both (9) and the E-sum. In (ii) the terms are:
  * `L^{1+o(1)}/J′`;
  * `polylog·J′^{−δ}`;
  * `U^{−20}L^{2}`.

  All are `≪J′^{−δ/2}`, because `J′^{δ/2}=exp(O(w(log w)²))≪U^{20}`. ✓
* **Distinct multipliers.** In (i), weights are at most `L^{o(1)}` after a union bound over the J′ values of s. In (ii),
  the bound `P(τ>J′^{1/4})≤L^{C_{16}}J′^{−4}` holds, with `C_{16}=2^{16}−1` fixed and `J′=L^{A(log w)²}`. This gives a
  count `≥J′^{3/4}L^{−1−o(1)}/log J′≥J′^{1/2}`. ✓

**§9.**
* **Exceptions.** Take A>4·10⁶/δ. Then the (ii) exceptions number at most `Y·exp(−2·10⁶w(log w)²)`, against the supply
  `X·exp(−10⁶w(log w)²)` of (4). That is an o(1) fraction, and the class mod D₀ is irrelevant.
* **The count.** `J′^{1/2}≥exp(w(log w)²)`. ✓
* **The identity.** With `N=4cj−1` and `u=cjd`, one has `N|p+4u²` (via `16c²j²≡1`), `xN=cj(p+cjd²)`, `(d,V)=1` (a common
  prime would divide p, and d<p) and `k≡3 mod 4`. So the credit is cj and the debt is d; this is replayed in §4.
* **The lock.** It is CHARGE §3 with `t=N, R=u², g=1, D=cj, W=d`. The proof's need for `U∤x/g` is exactly W>1, and the d=1
  case is a payment. The sizes are `u≤p^{.1+o(1)}`, `x/k≤p^{.05+o(1)}` and `W≤p^{.05+o(1)}`, so both left sides of (2) are
  at most `p^{.7+o(1)}<k≈p^{.95}`. ✓

  The §0 qualifier "need not be a decrease" is honest: `d<N/2<2cj` allows an overshoot up to 2J′.

**§7 (parameter level only).**
* **(7).** With `j≍l/log Y≤8l^{.95}`, all of `Kj log j`, `Hjw^{5/4}`, `Kj` and `log(x²/Y^j)≤log(4Y)+j log4` are
  `o(l/w²)`. ✓
* **N_β.** `N_β≤N′^{−1/4}l^{O(1)}≤exp(−l/(8w²)+O(log l))` beats that measure. ✓
* **Nonprincipality.** λψ with ψ mod dq, `4dq<p`, has conductor divisible by p. ✓
* **Lemma 35 and the cube side.** `x^{−1/600}→x^{−1/(200w²)}` is linear scaling of the length exponent. Side
  `x^{−1/(2000w²)}` with cube-count cost side^{−3} nets `x^{−7/(2000w²)}`. ✓
* **Coefficients.** Writing ξ as the mean of independent unimodular coefficients works because the form is linear in ξ(a)
  before Cauchy. ✓
* The diagonal a=a′ after Cauchy is harmless for non-oscillating ξ, since `Y≥f/4≫U^{210}`.

  **Not checked:** whether any other step of Hughes §§4–9 uses `M,N′≥x^{1/6}` beyond the steps the note lists.

## 3. Required fixes (by location)

1. **§8 theorem, "In particular χ(n_s)=−1".** This needs **p≡1 mod 4**. For p≡3 mod 4, all-split gives χ(n_s)=+1 by
   reciprocity. Replay: all-split N≡3 mod 4 had χ(N)=−1 in 4762/4762 cases with p≡1 mod 4, and +1 in 4681/4681 cases with
   p≡3 mod 4. §8 does not inherit §4's p-classes explicitly. Either state p≡1 mod 4 in §8, or write
   `χ(n_s)=−(−1)^{(p−1)/2}`. §9 needs p≡1 mod 4 independently, for k≡3 mod 4: in the replay, k≡1 mod 4 always when p≡3
   mod 4. Say this there too.
2. **§0 Label (§§7–9).** §9 is relative also to theorem (4), and hence to the full §§4–6 dependency list (DENSE, COUNT,
   FLIP, COVER, COSINE), and to the **CHARGE §3 (2) lock**. Add these. Also add the elementary divisor moments and the
   CORREL §5 large-factor union bound used in §8.4. Update "Review: none" to cite this file.
3. **§8.3, the inversion paragraph (line 284).** Delete the abandoned alternatives (`2^r binom(T+r,r)`,
   `O(3^H)1_{H≥r}≤O(9^T)1_{T≥r/2}`). The second is not a bounded-degree divisibility polynomial, so it does not transfer.
   State only the transferable majorant `(1+3^r)∑_{j=⌈r/2⌉}^r 3^j binom(T,j)`, with T's indicators
   `1[r|n_s]+1[r|n_u]`, or a single class at r|(s−u).
4. **§9, "the same identity and lock as in §§5–6 apply".** Spell out the CHARGE §3 instantiation above (t=N, R=u², D=cj,
   W=d, the left sides `≤p^{.7+o(1)}`, and that U∤x is the same as d>1). This is one or two sentences.

Recommended, not blocking:
* **§8 (i).** Note that it is nontrivial only for σ>a≥1/2+η.
* **§8.3, "fix the digits of b there".** Change to "at primes ≤(J′)^δ".
* **Notation clashes.** a is both the §8 exponent and a∈𝒜 (§8.2). σ is both the exponent in `J′=L^σ` and the real part in
  §7's β. z is the sieve cutoff, a Hughes variable (§2) and a root (§5). m is |𝒮|, `4H−1` and a bilinear variable.
* **F1 row.** Add that in §§7–8 the cancellation is λ on the large prime. At an odd square p=m², λ=χ₋₄ on units and becomes
  constant on the classes mod 4su, so (8) correctly fails there. The replay found zero all-split n≡3 mod 4 at p=225,
  consistent with this.
* **§0.** Flag §7's shortened lengths `x^{1/(2w²)}` as the single load-bearing new adaptation of Hughes, and list the
  steps that use the length hypothesis.

## 4. Replay summary (scratch, uncommitted)

* **R₀ expansion identity:** 3000 random sign patterns (λ∈{−1,0,1}, up to 7 primes), 0 failures.
* **τ^j≤τ_{2^j} at prime powers:** e<40, j<7, all true.
* **Positions majorant `binom(H,r)≤∑_{j≥r/2}3^j binom(T,j)`:** all T<45, T≤H≤2T and every r: true.
* **Truncated subset inversion:** random Boolean F on up to 9 positions, all r and S. The error was always
  `≤(1+3^r)binom(H,r)`, with worst ratio .25, and `|g(T)|≤2^{|T|}`.
* **§9 identity:** the first 200 primes p≡1 mod 4 in (1000, 9000), c∈[3,11], j∈[1,14], all all-split N=4cj−1<p and all
  roots d<N/2. In all 2572 cases with k<p, k≡3 mod 4, credit (u,x)=cj and debt d hold exactly. The other 10247 cases had
  k≥p, as expected because 4u²<p fails at small p; the size conditions are only asymptotic.
* **min_ρ(1−ρ+ρ log 2ρ):** 1/2, at ρ=1/2.

## 5. Challenges considered and answered

* **Could (8) be fooled by λ-structure in α or γ?** α and γ are arbitrary, and the a-side has no cancellation. Taking
  ξ=λ, α=λ(m) and γ=λ(h) reduces it to a two-point λ-correlation, which is the Hughes-type statement and not a
  counterexample. The odd-square falsifier fails exactly at the nonprincipality step, as it should.
* **Could §8(ii) be done by Type I sums alone?** No. Writing `r(n)=∑_{d|n}λ(d)` and using the hyperbola method leaves the
  factor `1+λ(n_s)`. "Almost all b" needs a second moment, and the second moment brings back the two-point problem. So the
  bilinear input is genuinely needed. A first moment would give only a positive proportion of b.
* **Is "almost all c" in §9 overstated?** No. It is an o(1) fraction of the specific supply (4), and the exceptional count
  is absolute.
* **Overclaim risk.** None. §0 scopes the result as no third strict drop and not ES, and triage NULL is right. There is no
  item for STATUS.

## 6. Triage

Agree: **NULL** (partial sign input), STATUS delta none. A WAVES line at most, noting "§§7–9 Opus cross-review
ACCEPT-WITH-FIXES, conditional on the §7 Hughes adaptation (not line-checked)".
