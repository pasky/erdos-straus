# Hostile cross-lab review — z131 HARMONIC (Opus 5.5, reviewer B)

Target: `git show 52c05848a:notes/z131/HARMONIC.md` (114 lines). In `a0563abc2..52c05848a`, restricted to the lane
note, scripts and data, the only HARMONIC change is the note itself (commit `52c05848a`). There are no scripts and no data.
The other files in the range are reviews of other notes and the notes COUNT/COVER/DENSE/TWO, which are not under review here.
Author lab: Astra (GPT). Reviewer: Claude Opus 5.5. Internal only, not refereed.

**Verdict: ACCEPT-WITH-FIXES.** I found no gap in §§1–4. The new lemma (§2, the `g^{−4/3}` three-divisor bound) is
correct and elementary, and I re-derived it by hand. The thinning in §3 is correct, and so is the reduction in §4.
The required fixes are about form and labels. The most important one: COSINE §5 at `daab2c924`, which HARMONIC uses, has
**not** been reviewed. The two COSINE reviews are pinned at `51ae2e9cb`, before §5 was added. Triage NULL and STATUS
delta none: agreed. There is no CLAIMED proof of ES, no major flaw and nothing to escalate.

## 1. What I checked, and how

* **§2, line by line, by hand, in full.** This covers the layer decomposition, the CRT count, the box count, the
  feasibility inequalities, the truncation step and the exponent `7+6 log 2`. See §2 below.
* **§3, line by line, by hand.** This covers the modified Boolean test against CORREL §1 and §5 (4a) at `48288297a`, the
  correction count, the selection of `g≥H₀`, (4) with its three exceptional counts, the Q and s multiplicities, the
  charging to (2), and (5).
* **§4, by hand.** This covers the gcd lemma, coprimality of the large parts, `n₁≠n₂`, and the Cauchy–Schwarz
  sufficiency of (6) using the COSINE §5 exception claim.
* **Interfaces read at the pinned commits.** COSINE §§1–5 at `daab2c924` in full. COSINE's diff `51ae2e9cb..daab2c924`
  only adds §5 and changes the label and scope; §§1–4 are unchanged. CORREL §1 and §5 at `48288297a`: the definition of
  P₀, (1), (4a) and (4b). COVER §§2–3 at `d0f247406`: is it uniform in g? Yes: "for **every** squarefree g supported on
  the M-primes of b". The verdict lines of both COSINE reviews (`df6b43420`, `5e27048f9`).
* **Replays** (scratch from `mktemp -d`, `uv run --offline --no-project --with sympy`, `ulimit -v 2000000`,
  `timeout 90`, one process, each run under 30 s):
  * Decomposition `A_i=B x_i y_j y_k`: on 3000 random triples ≤5000, the identity, `(x_i,y_i)=1` and
    `lcm=B∏x_i y_i` gave **0 failures**.
  * Box count, coprime `(x,y)` in dyadic boxes with `x≡ay mod g`, 400 random `(g,X,Y,a)`: the maximum of
    `count/(1+4XY/g)` was **0.955**, which agrees with `O(1+Z/g)`.
  * Three distinct coprime fractions in one unit class modulo g, sorted in decreasing order, 8500 samples:
    `x₁y₂≥g`, `x₂y₃≥g` and `∏x_i y_i≥g²` each had **0 violations**.
  * A toy version of (3) at `p=nextprime(10⁶)`, `c∈[1500,3000)`, odd unit divisors `≤3000` of `c²+4pg`, counting
    ordered distinct triples in a common class. The normalised quantity `T·g^{4/3}/Y` was
    `244, 37, 3.4, 0.78, 0, 0, 0, 0` for `g=3,7,15,31,61,127,251,509`. The count decays at least as fast as `g^{−4/3}`.
    At this scale this is only a sanity check; it cannot test the log powers.
  * Constants: `7+6 log 2=11.159<12`. `D(.42)=.2156`, so the CORREL condition `μ≥L^{−A}` with `A=1` holds with room.
    `.48 log 2−.001−D(.48)=.1640`, which agrees with COSINE §5's `.163` (I checked only this exponent of COSINE §5).

**Not checked.** I did not check the proofs of COSINE §5's exceptional-set claims beyond the one exponent above (the
`.163/.225/.277` savings, the rank savings, the CORREL §6 transfer at scale Y, the calibration `κ+.043`). I also did not
check COSINE §§2–3 beyond its interfaces (it was reviewed twice at `51ae2e9cb`), or the CORREL §§2–4 Hughes adaptation,
COVER §1, DUAL rank, GRH, or effective onsets.

## 2. §2 (three equal residues): correct

* **Layers.** At each prime r with exponents `e₁,e₂,e₃`, the level-t layer goes to the set `{i:e_i≥t}`, and this set
  shrinks as t grows. So `A_i=B x_i y_j y_k` and `lcm=B∏x_iy_i`. Suppose r divided both `x_i` and `y_i`. Then for some
  `t′`, `t` we would have `t′≤e_i<t` and `t≤e_j<t′`, a contradiction. So `(x_i,y_i)=1` even with repeated primes.
  `A_i/A_j=(x_i/y_i)/(x_j/y_j)`, so the fractions are distinct and congruent modulo g. The A's are units because
  `(A₁,g)=1` and their residues are equal.
* **CRT.** `D≤X^{.3}<Y<p`, D is odd and coprime to g, and `p∤D`. So every prime of D lies outside `2pg`, giving at most
  2 Hensel roots per prime power. Then `#c≤2^{ω(D)}(Y/D+1)≤2^{6w}·2Y/D`. The note says "local roots are simple at odd
  primes outside pg"; it should say explicitly that D has no prime in `2pg` (fix H6).
* **Box count.** `x≡ay`, `x′≡ay′` give `g | xy′−x′y≠0`. So the spacing is `≥g/(4Y_i²)` on an interval of length
  `O(X_i/Y_i)`, and the count is `1+O(Z_i/g)`. With weight `≍1/Z_i`, the cost is `O(1/Z_i+1/g)`. The free box (the
  smallest Z) has harmonic mass O(1) and fixes the class; this is legitimate because Z is fixed in each dyadic choice.
* **Feasibility.** `Z_iZ_j=(X_iY_j)(X_jY_i)≥max(X_iY_j,X_jY_i)≫g`. In decreasing order, `x₁y₂−x₂y₁` and `x₂y₃−x₃y₂`
  are positive multiples of g, so `Z₁Z₂Z₃≥X₁Y₂·X₂Y₃≫g²`. The two larger areas then have product
  `≥(Z₁Z₂Z₃)^{2/3}≫g^{4/3}`, and the middle area is `≥(Z_minZ_mid)^{1/2}≫g^{1/2}`. **Truncation**, with
  `Z_a≤Z_b` the constrained areas: if both are ≤g we keep `Z_aZ_b`. If `Z_a≤g<Z_b`, the product is
  `Z_a g≫g^{3/2}`. If both exceed g, it is `g²`. In every case `≫g^{4/3}`.
* **Total.** `∑1/B=O(L)`, there are `O(L⁶)` dyadic choices, and the root factor is `L^{6 log 2}`. So the count is
  `≪XL^{7+6log2}g^{−4/3}`, which gives (3).
* **Design remark (a strength).** A pair version would give only about `L^C/g`, and summing that over `H₀≤g≤G_*`
  costs about `wL^{.599}`. That is why triples, and groups of size ≤2, are needed. The design is sound.

## 3. §3 (thinning): correct

* **Extra test.** In CORREL with `A=1`, `P₀=(L^{19},X^{1/w²}]`, so
  `P₀∖M=(L^{19},L^{20})∪(exp(L^τ),X^{1/w²}]`. The reciprocal mass of this set is
  `log(20/19)+ηw−2log w+O(1)`. "None in P₀∖M" therefore costs `L^{−η+o(1)}`, exactly as in CORREL (4a). CORREL §5 (1)
  handles the primes outside P₀ (`o(w)` outside `O(XL^{−2})` b). So `ω(n)=ρw+o(w)`. The CORREL lower count
  `Mμ=JL^{−D_τ(ρ)−η+o(1)}` is still `≥2JL^{−D_τ(ρ)−.00005}`. The exceptional mass `J^{−1}L^{D_τ(ρ)+η+o(1)}` is still
  `o(L^{−β})` by the `.005` slack in COSINE (5). Rank, square and spacing deletions are upper bounds on supersets, so
  they are unchanged. Correct.
* **Corrections.** The columns span the hyperplane, which has dimension `ω(n)−1`, so the target coset has size
  `2^{vw−ω(n)+1}=L^{(v−ρ)ℓ−o(1)}≥L^{.0004}`. Products below `H₀` have at most `w^{3/2}/(20w)=√w/20` primes, and there
  are `exp(O(√w log w))=L^{o(1)}` of them. COVER §2 is uniform over every admissible g, so choosing `g≥H₀` is free.
  Correct.
* **(4).** The Euler-product identity `1+∑_j(r^{aj}−r^{a(j−1)})/r^j=(1−1/r)/(1−r^{a−1})` checks out. The upper bound
  needs no rounding term because `⌊N/d⌋≤N/d`. Markov gives a factor `X^{.1a}=L^{100}`. Both reciprocal masses are
  `O(log w)`, and `(C log w)^t/t!=L^{−(1−o(1))√log w}`. Correct.
* **Multiplicities.** `F_g(c)≤4X²+4pG_*≤X^{22}`, so the primes above Z have total multiplicity `≤22000w`. The number
  of Q is `∑_{j≤t}binom(M,j)²=exp(O(t log log w))=exp(o(w))`. The number of s per n is `binom(t+w/ℓ,t)=exp(o(w))`.
  Correct.
* **Charging.** `n≡−1 mod 4g` gives `A≡−Q^{−1}`, distinct n with the same Q give distinct A, and `m≤m(m−1)(m−2)` for
  `m≥3`. Triples coming from different Q may coincide as A-triples, which is why the Q-count factor `L^{o(1)}` is needed.
  The note covers this with "repeated Q … costs", but tersely (fix H6). `∑_{g≥H₀}g^{−4/3}≪H₀^{−1/3}=L^{−√w/3}`. So (5)
  holds, and so does `≥XL^{κ−.0003}` distinct `(c,g)`.
* **Ineffectiveness (comment, not an error).** The `.0001` slack absorbs factors `exp(O(w log log w/√log w))`. Fitting
  them under `L^{.0001}` needs `log w` of order `10^{11}` or more, and `L^{12}H₀^{−1/3}≤L^{−20}` needs `w>9216`. The
  note says "no effective onset". Saying that the onset is astronomically large (tower-type in p) would be more honest
  (fix H5).

## 4. §4 (what still collides) and the link with COSINE `daab2c924`

* The gcd lemma is right: `n₁,n₂` are coprime to `4p`. With `Z>G_*` (`log Z=L/(20000w)` against `wL^{.599}`) and
  `n>4X−1>G_*`, the large parts are coprime and `n₁≠n₂`.
* **Sufficiency of (6).** `R≤√2·√(R(R−1))` for `R≥2`. So the mass on COSINE §5's `O(XL^{−.163})` exceptions is at most
  `O(XL^{−.163})+O(XL^{κ−.0015})`, which is below `XL^{κ−.0003}`. Correct, **given** COSINE §5's r=.48 claim.
* **Implication with COSINE.** Every survivor is a μ-triple of COSINE §5: it has the same profile, rank, simplicity and
  divisibility, and the extra test only shrinks the set. Distinct g at the same c are distinct triples, so `R≤μ` and
  COSINE (8) implies (6). HARMONIC therefore **strictly weakens** COSINE's sufficient hypothesis: it removes repeats of
  one correction. It does not replace that hypothesis. The note never says this explicitly (fix H2).
* **Challenge: how much is gained?** At fixed c and n, `g≡−c²(4p)^{−1} mod n`, and `g<G_*<n`, so g is unique. Each
  label therefore carries at most one correction at a given c. The remaining collisions in (6) are pairs of different
  labels. In COSINE's own independence heuristic (`.087`), same-g collisions are negligible. So HARMONIC removes a
  rigorous obstacle that was probably not the dominant term, and the hard part, (6), stays fully open, as the note says.
  The NULL triage is therefore right. The note's assessment that disjoint large supports give no CRT saving on c is
  correct (`lcm(n₁,n₂)≫Y`).
* COSINE also states the relaxation (9) at `.26` and the alternative `N₃(V)≪XL^{3κ+.30}`. Both carry over to R in place
  of μ by the same argument, but HARMONIC neither states nor excludes them (fix H2).

## 5. Required fixes, by location

* **H1 (§0 Label, required).** Say that COSINE §5 at `daab2c924` is `Review: none`; the existing reviews cover §§1–4 at
  `51ae2e9cb`, unchanged since. §1 uses only the §3 argument restricted to the dyad. The conditional §4 uses §5's
  `.163` exceptional-set claim. Label: "PROVED rel. COSINE §§1–3 (reviewed) and §5 (unreviewed), …".
* **H2 (§4, required).** State that `R≤μ` on the survivors, so COSINE (8) ⇒ (6), and the hypothesis is weakened.
  Require the implied constant in (6) to be uniform in p, as in COSINE. Either state the analogues of (9) and N₃ for
  R or scope them out.
* **H3 (§0 Result, wording).** "only collisions of different corrections … remain to force a third drop" should read:
  "the sufficient collision test (6) involves only different corrections (disjoint large supports)". Replace "hard
  prime" by "p in the six Mordell classes".
* **H4 (§§2–3, notation).** `t` (COSINE `t=.599`, used through `D_t`), `A` (COSINE `A=.01933`; CORREL `A=1`) and `Q`
  (the CORREL prime set) are redefined. Rename the smooth part, the large part and the prime-count bound.
* **H5 (§0 / §3, onset).** Say the onset is astronomically ineffective. The `.0001` slack absorbs
  `exp(O(w log log w/√log w))`.
* **H6 (§2/§3, explicitness).** Say that D has no prime factor in `2pg`. Say that P₀ starts at `L^{19}` at `A=1`, and
  give the reciprocal mass of `P₀∖M`. Say that a single A-triple can arise from several Q, hence the factor `#Q`.

**Triage:** NULL (WAVES line only). STATUS delta: none. The FRONTIER §6 dead end does not change, because (6) is open.
