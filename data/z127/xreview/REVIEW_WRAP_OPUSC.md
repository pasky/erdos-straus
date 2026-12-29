# Independent hostile review of z127 WRAP (`notes/z127/WRAP.md` at `14e48be49`)

Reviewer: Claude Opus (Anthropic), cross-lab review of Astra-authored work. Read via `git show 14e48be49:notes/z127/WRAP.md`.
`git diff 446540a69..14e48be49` touches only the note (189 lines). No scripts or data were added, so the only lane replay
is §5's inline snippet.

## Verdict

**ACCEPT-WITH-FIXES.** I found no mathematical gap in §§1–4. §1 is exact algebra, and I replayed it on 3,000 random
instances, including the full tape equation. §2 (rel. Dirichlet GRH) checks line by line. That includes the subset-sum
step: I checked the DeVos–Goddyn–Mohar–Šámal statement against the paper. §§3–4 are a sound adaptation of the WILD_ES word
sieve. The fixes are about form: a non-standard triage field, label granularity, one missing input (PNT), and wording.
There is **no CLAIMED proof of ES** and none is suggested. The note scopes itself correctly as a descent on a specific
shape of the odd-winding relaxation.

**Triage I recommend.**
* §2: **BARRIER-SCOPED**. It further restricts a hypothetical symmetric unbroken global odd minimum `R≥5`. Merge it into
  the existing FRONTIER §6 line for BYPASS §§8–10 (same root cause: forced drops at unbroken pairs).
* §§1, 3–4: **NULL**, i.e. a `WAVES.md` line only. The §4 exceptional-prime bound is about refits, not ES. ES
  almost-all bounds are already far stronger.
* **STATUS delta: none.** I agree with the note.

## Coverage

| item | how checked | result |
|---|---|---|
| §1 congruence bookkeeping: `Rr=g+C`, `Cs=4Rg+1`, `RU≡−g−C (4Rg)`, the class of `C` modulo `4Rg`, positivity and integrality of `(gq+1)/R` | by hand | correct |
| §1 prefix values (`K=U,V`, first-deleted `2g,2Rg`, tails `4Rb−1,C`) | by hand; numerically on 5,000 random `(R,b,x,y)` | correct |
| §1 general continuant lemma ("last digit") | numerically, 20,000 random lists | correct |
| §1 (4), the completion, the tape equation `D F=(J G J) D`, positivity, diagonals `{q,Q+4R²gp}`; the original symmetric pair from (1) | exact matrix replay on 3,000 random instances, `R∈{3,…,13}`, `b≤30`, q built by CRT | 3000/3000 for every check |
| §2 sieve, character test, T₁/T₂ tests, DGMS step, coset/Cauchy contradiction, handling of `V∣q`, multiplicity count | line by line, by hand | correct (details below) |
| DGMS Thm 1.5 statement | checked against the paper (arXiv math/0612045 / Acta Arith. 129). Σ includes the empty sum, as the note uses it | matches |
| §2 example `ω(N)≥(log p)^(2/3+ε)` | by hand: exponent arithmetic, primes above Y, the A→A+1 step | correct |
| §3 (9) incl. the lcm double sum `≪t⁵`, moment transfer, rounding, distinct-g step | by hand | correct; PNT input missing from the label (F3) |
| §4 dyadic transfer, Rankin step, partial-product redistribution, `φ(q′)/q′≫1` | by hand | correct |
| §5 Type I identity `4/p=1/S+…` and the residue claims for `d₁,d₂` | by hand | correct |
| §5 control at 62253361 | replayed the snippet (12/12 candidates, 0 hits at each diagonal); independently a full divisor search of `(gq+1)/3` for `b≤59`: 504 and 1,006 divisors, 0 hits; also checked `47119·47563=1+36p` and primality of p, 47119, 47563 | confirmed |
| a small-scale look at the §2 mechanism (EVIDENCE only) | `R=3`, 8 primes `p≈10⁶` with `ω(1+36p)=6`, all 16 allowed splits, `b∈{4,8,12}` | 1 hit (p=1058329, b=8). This matches §2 being purely asymptotic; no counterevidence |

**Not checked.**
* The upstream EISEN/BYPASS dictionary (the meaning of "based paired-positive", the lift signs). I checked only the
  matrix equation.
* TILT `E(6,4)` and its reversal.
* The F2/F4 screen assertions at 241, 131, 4545 and 3361.
* §5's claim that "★ `k∣8p+1` is narrower".
* The linear-sieve constants and the exact uniformity of BV.
* Priority or the literature, and anything in Lean.

Scratch work was in a `mktemp -d` directory. The scripts ran under `ulimit -v ≤2e6` and `timeout ≤90 s`, one process
each, and each finished in under 1 s apart from the 3,000-instance replay.

## Pointwise audit

### §1
* `g≡−1 (R)` and `q≡C≡1 (R)` give `R∣gq+1`. `2g≡1 (C)` holds because `2R≡−1 (C)`.
* Multiplying `RUV=gq+1` by C and using `CV≡−1 (4Rg)` gives `RU≡−C(gq+1)`. Then `C²≡1 (4R)` gives `Cgq≡g (4Rg)`. Hence
  `U≡−r (4g)` and `V≡−s (4Rg)`, so x and y are positive integers. U and V are odd. `d` is an integer because R is odd.
* The replay builds `L,M` from (3), appends `(pY+X′)/(2q)` and `(pX+Y′)/(2q)`, and reverses the completed M. It checks
  the following exactly, for composite as well as prime p:
  * `K(L)=K(M)=q`;
  * `X=2RV` and `Y=2R²U`;
  * the divisibility of the appended powers;
  * that all powers are positive;
  * `D·F=J·G·J·D` with `A=[1,0;2,1]`, `B=[1,−2;0,1]`;
  * the absolute diagonals `{q,Q+4R²gp}`.
* Each list has seven powers and six switches, so the winding is 12/4=3.
* The converse "any such factorization gives the pair" also replays: the symmetric lists `(u,1,…,1,w)` and reverse satisfy
  the same equation.
* So F3 (composite) is respected only because the note never infers anything from a formal three. That is correct as
  stated.

### §2 (rel. Lean-checked Dirichlet GRH, BV, linear sieve, Mertens, DGMS)
* **Choosing b and the V-supply.**
  * The choice `b=(R+1)j` is essential: `g≡4b+2 (R+1)` gives `gcd(g,R+1)∣2`. Then no odd prime of `D=4Rg` divides
    `C+1=2(R+1)`, so `V−1` is automatically prime to `D`'s odd part. Without this, a small odd `ℓ∣gcd(g,R+1)` would
    divide every admissible `V−1` and destroy the roughness.
  * The linear sieve at `s=(1/2−η)/(1/4−η)>2` with BV at a polylog fixed modulus is standard.
* **(7), the character test.**
  * The Legendre symbol `(aa′/V)` is a nonprincipal character of conductor dividing `4aa′≤4Y²`.
  * GRH gives `≪√H log²(HY)` per pair, uniformly in the modulus. This is the essential use of GRH, since Y can be as large
    as `exp(n^{1/(2+ε)})` while `H≈n^{2−2δ}`.
  * `log Y≤H^{1/4−2η}` turns the error into `H^{1−4η}`. This needs `(1−δ)(2+ε)>2`, as stated.
* **(7), the T tests.**
  * Each nonzero difference `≤Y^i` has `≤i log Y/log H` prime factors above H.
  * Markov's inequality then gives negligible failure counts for both T thresholds. I checked the exponents: the failure
    counts are `≪hH^{1−η/2}/log H` and `≪H^{1−η/2}/log H`, against a supply of `H/polylog`.
* **The DGMS step.**
  * `|G|<2hH`, and `H≤s₀²/(10⁶h)` gives `8√(2hH)≤0.0114s₀<s₀/50`.
  * The fibre/coset argument is right. A full fibre over 1 gives `(1,1)` and all of `{0}×(ℤ/V)^×`, hence G. The fibre lies
    in a coset of a maximal subgroup of prime index `t∣V−1`.
  * Index 2: at least `0.96s₀` equal symbols contradicts `|∑|≤s₀/2`.
  * Odd t: `t≥H^θ` by roughness. At least `C(0.95s₀,2)≥0.4s₀²` distinct products lie in at most `2H/t` residues. Cauchy
    then gives `T₂≥0.04s₀⁴t/H−s₀²/2`, which exceeds `(s₀⁴/H)H^{1/4−3η/2}`, since `t≥H^{1/4−η}` and `s₀²≍hH`. Correct.
* **Handling `V∣q`.** `−C` has order exactly 2 modulo `4R` for `R≥3`. So at most one extra good prime W is moved, and
  "at most `φ(4R)−1`" is correct but loose. W may still divide `q₀`, which is harmless. The class of `q₀` is preserved.
* **Transfer.** A subset of cardinality `≡0 (h)` keeps the class modulo `4R`, so `q′≡C (4R)` and `Q′≡C (4R)`. Then
  `V∣gq′+1`. `(V,R)=1` gives (2). The other condition `CV≡−1 (4Rg)` holds by construction (6).
* **Multiplicity.**
  * There are at most `2φ(4R)` groups, which costs `(n+1)^{O(φ(4R)²)}=2^{o(n)}`.
  * The preimage bound `∑_{i≤s₀+φ}2^i C(n,i)=2^{O(n^{1−δ}log n)}` is right.
  * This needs the changed primes (V, W and members of S) to be among the counted primes ≤Y. That holds if n is the full
    count of distinct prime factors ≤Y (F4).
* **The example.** With `Y=exp(4(log p)^{1/3−ε})`, the primes above Y number at most `(log p)^{2/3+ε}/2`. The exponent of
  `(log Y)^{2+ε}` is `2/3−5ε/3−ε²<2/3+ε`. And `log n≍log log p` justifies `A→A+1`. Correct.
* **Hypotheses.** They can be met (for example via Linnik in a primorial class), but only on a zero-density set of p.
  Typical p have `ω(N)≈log log p`. The note says so ("not typical or forced factorization").

### §3
* **Disjointness.** For each ℓ at most one atom is active: g is fixed by the large digit since `g<ℓ`, and then k is fixed
  since `k≤K₀<4Rg`. So W is conditionally Poisson-binomial.
* **(9).**
  * The lower and upper bounds via `g/φ(g)=∑μ²(d)/φ(d)` are fine.
  * `∑_{k,k′≤K₀}1/lcm≪(log K₀)³` gives `t⁵`, and Cauchy–Schwarz with `E(g)≪1/φ` closes it.
  * **However**, for `∑_gE(g)≪t^{−A}` the main term `log 2/φ(4Rg)` needs `∑_{√Z<ℓ≤Z}1/ℓ=log 2+O(e^{−c√t})`. That is
    the PNT with de la Vallée Poussin error, not Mertens alone: Mertens' `O(1/t)`, summed against `∑_g1/φ(4Rg)≍t`,
    gives `O(1)`, not `o(1)`. The input is standard but should be named (F3).
* **The rough-k first version.** The multiplicative harmonic lower bound is right. So is `∑_{ℓ∣q,ℓ>log H}1/ℓ≤1/log log H`.
* **The moment transfer.**
  * The 2j-th centered moment is `≤(C₀jM₀)^j`.
  * The coefficient sum is `exp(O(jt))=H^{O(α³)}`, since `M₀t≍α³log H` in both versions.
  * The intersections are single classes, so the rounding is ≤1 each. Correct.
* **Distinct g.** Pairing gives `≥c₀M₀/8` disjoint same-g pairs. `max_gμ_g≪K₀/φ(4Rg)≤e^{−.03t}` by Brun–Titchmarsh
  (modulus `≤Z^{.1}`, primes `>√Z`). Correct.

### §4
* Each q has `O_R(X/q)` primes p with `q∣1+4R²p`, and the larger diagonal is in `[√X,O_R(X)]`. The dyadic sum loses only
  `log X`. Correct.
* **Rankin.**
  * A smooth part `≥X^{1/4}` yields a divisor in `[X^{1/4},X^{1/4}(log X)²]`.
  * The Euler product is `exp(O((log X)^{1/2}/log log X))`.
  * Total `X^{15/16+o(1)}`.
* **Redistribution.** Repetition among the `φ(4R)+1` partial products gives a consecutive block `≡1`. The new diagonal is
  `≥√N/X^{1/4}≫X^{1/4}`, with `φ(q′)/q′≫_R1`. Applying §3 version 2 in dyadic ranges `≥X^{1/4}` gives the stated
  `(log X)^{2/3}` rate. Correct.

### §5
* The Type I identity holds:
  * `4S≡p (k)` gives `d₁=p²L≡−pS` and `d₂=S²/L≡−pS`.
  * `k/(pS)=1/x+1/y` by `d₁d₂=(pS)²`.
  * p divides only the middle denominator, since `k<p` and `p∤S`.
* `k<p` follows from `y≤V≤2H≤2n²≪log²N`.
* The control replays exactly. It is not a minimum obstruction, as the note says.

## Challenges and debate

1. **What it is.** §2 is a pointwise statement, but only about an asymptotically thin, ineffective set: `ω(N)` must be
   `≥(log p)^{2/3+ε}` against a typical `log log p`. It cannot be used to exclude any concrete hypothetical minimum. The
   note is candid about this ("restriction on a particularly factor-rich product"). The §0 Result should still not read
   like a general descent. It does not, but "Pointwise (§2)" invites skimming; adding "on factor-rich N only" to the
   first clause would help.
2. **GRH.** It is genuinely needed only because the n small primes may sit near Y, with `Y≫H^{O(1)}`. In the branch
   `s₀=⌈√Y⌉` (`Y≤n^{2−2δ}`), Heath-Brown's quadratic large sieve gives the mean square unconditionally (`≪(HY)^ε(H+Y)s₀`
   against the needed `s₀²H/polylog` with `s₀=√Y`, `H≍Y/h`). So §2 looks unconditional in that branch, i.e. whenever (5) holds with `Y≤n^{2−2δ}`; the
   failure count becomes `≪Y^{1/2+ε}=o(H/polylog)`. This is my sketch, not checked in detail. Optional remark; no fix required.
3. **What it adds to STATUS.** By the AGENTS test, a number theorist reading only STATUS would miss nothing important.
   STATUS stays unchanged.
4. **Falsifiers.**
   * F1 is correctly argued: `p=m²` would make all prime factors of `1+(2Rm)²` be `1 mod 4`, contradicting `q≡3 (4)`.
   * F3 is respected, as above.
   * F2/F4 I took on reading only. "Half-widths `RV,R²U` both odd" is correct.

## Required fixes (by location)

* **F1, §0 Triage.** "NULL for uniform selection; positive scoped descent and lower tail" is not an AGENTS §2 triage
  class. Replace it with "BARRIER-SCOPED (§2; merge with the BYPASS §§8–10 FRONTIER §6 line); NULL (§§1,3–4)", or with
  the orchestrator's equivalent.
* **F2, §0 Label.** Give per-section labels:
  * §1: PROVED rel. EISEN/BYPASS (exact algebra);
  * §2: PROVED rel. Lean-checked Dirichlet GRH (unrefereed; deduction not formalized) plus BV, linear sieve, Mertens,
    DGMS;
  * §§3–4: PROVED rel. BV, BT, Mertens, PNT.

  The current single sentence is right but easy to misread as GRH-free for §2's headline.
* **F3, §3, "For each g the reciprocal prime sum…".** Name the PNT (with error term) as the source of `log 2+O(e^{−c√t})`.
  Mertens' `O(1/t)` is not enough for `∑_gE(g)≪t^{−A}`. Add PNT to the §§3–4 label.
* **F4, §2 statement.** Write "N has **at least** n distinct prime factors ≤Y", and in the multiplicity proof take n to be
  the full count. The changed primes (V, W and members of S) must be among those counted.
* **F5, minor wording.**
  * §2: "one copy each of at most `φ(4R)−1` other good primes" can say "at most one", since `−C` has order 2.
  * Define "good V" in one place: (6), (7), `V∉S`.

## Triage recommendation

* §2: BARRIER-SCOPED, as one merged FRONTIER §6 line.
* §§1, 3–4: NULL, as a WAVES line.
* STATUS delta: none.
* There is no claimed proof, and I found no major flaw and no service issue.
