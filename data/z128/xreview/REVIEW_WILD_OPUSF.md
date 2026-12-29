# REVIEW_WILD_OPUSF — focused hostile review of z128 WILD §2.1 (expanded endpoint proof) at `ad764150c`

Reviewer: Claude Opus (session z128-rwildf), cross-lab review of Astra-authored work. Pin: `ad764150c:notes/z128/WILD.md`.
Diff examined: `7c91ca0e9..ad764150c` (note only; no lane scripts or data changed).

**Verdict: ACCEPT-WITH-FIXES (editorial only).** I found no gap in the expanded §2.1 endpoint proof that the concentration
lemma (3) needs. M1–M4, E1–E3 and the interface to §2.3 check out line by line, at the level of a hand audit. The fixes
below are clarifications; none changes a statement, an exponent or a label.
No CLAIMED proof of ES; the note's §4 "Gap to ordinary ES" scoping stands.

## 1. Coverage

* **Checked line by line:** §2.1 in full (endpoint lemma statement, M1, M2, M3, M4, E1, E2, E3 steps 1–3); the §2 lemma
  statement; the closing assembly paragraph of §2.3 (overlap and disjointness with the endpoints, mean plus lower bound
  giving concentration); the §1 "Per-k estimate" and "Full first moment" paragraphs, only as far as M2 and E3 step 2 call them.
* **Checked as an interface only:** in §2.3, the use of "the metrical fact" (M1) for the reversed block prefixes, the
  cylinder-endpoint count against Erdős–Turán, and the block-disjointness inequality. Also §4's application of (3) at
  `m=Y`: exponents `2.77/2.889≈.9588>.955`, `Y^ξ=q^{.000289}<q^{.0005}` with ξ=.0001.
* **Not checked:** §2.2 (estimate (4)), the first half of §2.3 (the J₀ misses, the shared-factor cost and the (2)
  applications), §§3–5, and the §0 crossovers. Also the upstream inputs as such: ABH Thms 1/6 with Barkan–Hickerson for
  the full parity sums (used in M4), the GLUE §9.1 lattice calculation, and Weil–Estermann. No asymptotic numerics and no
  priority check.
* **Replay** (one process, under 1 s, `ulimit -v 1e6`, mktemp scratch):
  * On 206,707 (fraction, index) cases with random `a/d`, `d<10⁹`: the reversal numerator `q_{n−1}≡±a⁻¹ mod d`, the M4
    continuant bracket `d/(2Q_i)≤K(a_{i+1..n})≤d/Q_i`, and `Q_{i+1}K(a_{i+2..n})≤d`. There were 0 failures.
  * The M1 constants over `n₁,n₂<60`: the two-digit branch derivative max is `.25` and the log-Jacobian derivative max is
    `1.967<2`. Also `5δ·max h/e^{−3}=.721<1`.

## 2. Line-by-line findings

**M1 (real inputs).** This part is correct.
* `Ph=h` telescopes: `∑1/((n+y)(n+y+1))=1/(1+y)`.
* Two-digit inverse branch: `|ψ′|=(n₁n₂+1+n₁y)^{−2}≤1/4`. The log-Jacobian derivative is `2n₁/(n₁n₂+1+n₁y)<2`. Together
  they give `|F′|≤4·¼+2=3` for F, and `F≥e^{−3}` from `∫F=1`.
* The splitting `F=δh+(1−δ)f₁`: `|F′−δh′|≤3F+δh≤4(F−δh)` is equivalent to `5δh≤F`, which holds (`|h′|≤h`).
* Residual densities are `≤e⁴` (log-Lipschitz 4, mass 1). The odd step uses positivity. Prefix-conditioned tails have
  log-derivative `≤2q_{k−1}/q_k+1≤3`.
* The ψ-mixing display follows from `ν(A∩T^{-(i+j)}B′)=∑_c ν(c)∫_{B′}P^j f_c`, for A a union of rank-i cylinders. At
  `j=0` it gives a bounded constant, which the variance sum needs.
* Lévy: the identity `∏T^ix=1/(q_n+q_{n−1}T^nx)` gives the `O(1)` claim. Then L¹ approximation by cylinder functions
  (stationarity) and Chebyshev.
* Truncated digits: the mean `log₂(T₀+1)` is exact. The second moment is `≍T₀`. The variance
  `O(log m·(T₀+log²T₀))=O(log²m·log log m)=o(W²)`. The truncation probability is `O(1/log log m)`. Normalising with
  `n/2=(6t log2/π²)log m` gives `C t W`. The deterministic-length sandwich and the max-digit / crossing-denominator
  remarks are correct.

**M2.** For a fixed `(c,l)`, the number of units g with `gl≡c (d)` is at most `(l,d)≤|l|≤d^{.1}`. The pairs number
`O(d^{.1}log d)`, so a separated g exists. The §1 count at `T≍δW(m)` has main term `≍φ(d)log d/T=o(φ(d))`. The first
digit (`k=1`, `l=a`) and the last digit (`l=1`) are both inside the counted range. The proof is correct. Note that the
ξ=.1 used here is local and distinct from the lemma's ξ (fix F4).

**M3.** The count is correct:
* Crossing cylinders with `Q_{N+1}≤m^{t+η}` number `O(m^{2t+2η})`.
* Each interval has normalized unit-count discrepancy `O(2^{ω(d)}/φ(d))`.
* Endpoints have denominators `<d`, so a reduced `a/d` is interior and its first `N+1` digits are determined. No
  terminal-digit ambiguity arises.

The sentence "M2 permits omitting the crossing digit" is not needed, because by the stated convention the crossing digit
is never counted. It does no harm (fix F1).

**M4.** This part is correct, and I checked it numerically (above).
* Bracket: the reversed prefix of length `n−i` has continuant `>m^{β₀−t−η}`, so it contains every reversed digit through
  that cutoff. The prefix of length `n−i−1` has continuant `<m^{β₀−t+η}`, so the suffix is at most the reversed sum
  through `m^{β₀−t+η}` plus one boundary digit.
* For `η<t−β₀/2` both cutoffs are pre-middle, so M3 applies two-sidedly to `q_{n−1}/d`, whose law is at most twice
  uniform.
* The terminal adjustment `…,a₂,1→…,a₂+1` changes only reversed positions `n−1,n`, which are outside the first `n−i`
  positions once `i≥2`. Since `Q_{i+1}≤(W+1)^{i+1}`, i tends to infinity with high probability.
* Subtracting from the ABH full parity sums `(Cβ₀+o(1))W(m)` gives both bounds. Unreduced grids: `P(gcd>m^η)≤τ(c)m^{−η}`,
  and the conditional law is uniform on reduced fractions.
* One thing should be stated explicitly: M3/M4 hold uniformly over denominators `d∈[m^{β₀−η},m^{β₀+η}]` as η→0. This
  follows from the "arbitrary sequences" formulation by contradiction, and the gcd mixture needs it (fix F3).

**E1.** Correct.
* Incomplete Kloosterman sums with Fourier weights `≪min(|I|,1/|h|)` give normalized discrepancy `m^{1/2+o(1)}/U` per
  interval.
* There are `O(m^{.25})` endpoints, so the total is `m^{.75+o(1)}/U≤m^{−.2}`.
* The reversal sign `±a⁻¹` costs a factor of at most 2 for exceptional unions; reflecting E keeps its measure.
* The reduced `b/m` cannot be a cylinder endpoint.

**E2.** Correct.
* For `u=u₀+j`, `0≤j<c`, the drift is `|j(cβ−b₁)/c|≤1/⌊U⌋≲1/c`. So a union of N intervals has normalized excess `O(N/c)`,
  which with `N=O(m^{.25})` and `c≥m^{.26}` is `o(1)`.
* Padding is at most a factor of 2. Nonunits are `o(1)` because `∑1/ℓ→0`.

**E3.** This is the part not previously reviewed in detail. It is correct.
* Identities:
  * `β=b₁/c+l/(cm)` exactly.
  * `c≡−gl (m)` follows from `l≡−cg⁻¹`, and (1) is applied to `(c,−l)`.
  * `l≠0` because β has reduced denominator `m>c`. The note uses this without saying so (fix F2).
  * `|l|≤m/⌊U⌋≤2R`, `c≥m^ξ/2`, `√(c/2)≤D₀≤cm^{−ξ/2}`. Hence `β₀/2≤s≤β₀−ξ/2`. In particular `s>0`, which is used for
    `η<s`.
* Geometry: each residue class mod c is an arithmetic progression with mesh `|l|/m` and about `U/c` points, spanning
  length `w(1+O(c/U))` from the grid point. This gives the per-interval `O(c/U)` comparison.
* **Step 1:**
  * By M2, every grid digit is `≤M=m^{(s−t₁)/3}`. Then `Q_{N+2}≤(M+1)²m^{t₁}<m^{β₀−o(1)}`, so there are at least two more
    digits.
  * The tail satisfies `y≥1/(M+1)` and `1−y≥1/(2(M+1))`. That is actually `≫1/M`, which is stronger than the stated
    `M^{−2}`.
  * The distance to the rank-N endpoints is therefore `≫m^{−2t₁}/M`, against `w=m^{−2s+o(1)}`. The ratio is
    `m^{(4/3)(s−t₁)+o(1)}→∞`.
  * Only the rank-N cylinder is preserved, not the crossing digit. That suffices for a lower bound, because x's prefix
    through `m^{t₁}` contains the grid's first N digits (fix F2: say so).
  * For `t₁>β₀/2` the argument is pointwise, as the note says. M4 is two-sided there.
* **Step 2:**
  * Boundary loss is at most `2m^{−2s−2η}/w=m^{−2η+o(1)}`.
  * Jump event: the subinterval where `a_{N+1}` exceeds its threshold is a monotone interval inside each prefix cylinder,
    so there are `O(m^{2s+2η})≤m^{.24}` intervals. Its endpoints have denominators `<m`.
  * A jump needs a digit `≥m^η/2≫T₀`, which §1's tail bound on the actual list excludes. The comparison works in both
    directions, so the list→continuous transfer is legitimate.
* **Step 3:**
  * The block tail density under Lebesgue measure on a full cylinder is `≤e²`, so M1 holds uniformly.
  * The total denominator is `≤2m^{s+2η}m^{t−s−5η/2}≤m^t`. The success set is a global union of `O(m^{2t})≤m^{.24}`
    cylinders, transferred back with cost `O(m^{.26}c/U)`.
  * The step-1 digits (`Q≤m^{s−η}`) and the block digits (after `Q_{N+1}>m^{s+η}`) are disjoint. The loss `O(η)CW` then
    tends to 0.
* Stress test: could a hostile g put `c<m^{.26}` with s close to `t`? Then step 2's crossing at `m^{s+η}` might reach
  past `m^t`. But `η<(t−s)/4` guarantees `s+2η<t`, and the `s≥t` case is handled entirely by step 1. I found no regime of
  (β₀,s,t) left uncovered: `s∈[β₀/2,β₀−ξ/2]`, `t≤.12`, and either `s≥t` or `s<t`.

**Interface to §2.3.**
* The forward prefix (`Q_i≤m^{.12}`), the middle blocks and the reverse suffix read pairwise disjoint digit indices.
  Middle blocks read digits with `Q_i∈(m^{t−b},m^t]`, using `k≥H/J₀` and `k/(2m^{b−η/2})>m^{t−b}`. The reverse suffix
  has `Q_{i−1}≥m^{.88+η}/2>m^{.88}`.
* The endpoint lemma's range `t≤.12` matches §2.3's start at `.12`, and `k≥m^{.12}/J₀≥m^{.119}` meets the K-range of (4).
* The final step is correct: a nonnegative X with `EX≤C+o(1)` and `X≥C−o(1)` in probability tends to C in probability.
  It uses the §1 truncated mean with no truncation w.h.p. Then (3) follows by Barkan–Hickerson `±1`. Both parities are
  lower-bounded at every stage, so the reversal-parity alignment is harmless.

## 3. Fixes (all editorial, none blocking)

* **F1 (§2.1 M3, last sentence):** delete or rephrase "M2 permits omitting the crossing digit". The cutoff convention
  already excludes the crossing digit, and M3 does not use M2.
* **F2 (§2.1 E3):**
  * In the opening line, add "`l≠0` since β has reduced denominator m>c".
  * In step 1, add that only the rank-N prefix cylinder is preserved, and that x's own prefix through `m^{t₁}` contains
    these N digits (lower bound only).
  * Optionally replace `≫M^{−2}` by `≫M^{−1}`.
* **F3 (§2.1 M4, last two sentences):** state the uniform-in-d form explicitly: for every ε there are η and m₀ such that
  the M2–M4 conclusions hold with error ≤ε for all `d∈[m^{β₀−η},m^{β₀+η}]`, `m≥m₀`. The gcd mixture in E3 step 1 uses
  exactly this.
* **F4 (§2.1 M2):** call its separation exponent something other than ξ (e.g. ξ₂=.1). It is local and unrelated to the
  ξ of (1) and (7).
* **F5 (§0 Review line, orchestrator):** replace "Fixes below, including the expanded §2.1 proof, not re-reviewed" by a
  pointer to this review (§2.1 and the §2.3 interface covered; §2.2, the first part of §2.3 and §§3–5 at this pin not
  re-reviewed here).

## 4. Labels, scope, triage

* §2.1 now does make the metrical inputs self-contained, as §0(a) claims: ψ-mixing, Lévy and the Khinchin-type weak law
  are proved in M1. The remaining external inputs it uses are exactly those listed in §0(a): ABH and Barkan–Hickerson
  (full parity sums), Weil–Estermann, Dirichlet approximation, the divisor bound and GLUE §9.1.
* The lemma (3) label "unconditional" is supported, as far as §2.1 and the §2.3 assembly go.
* Scope is unchanged: repository q-coefficient only; no ES, no length-three claim.
* Triage: I agree with **RECORD (repository q-coefficient only)**. This review settles the "§2.1 expanded proof not
  re-reviewed" caveat. The other promotion conditions, including §§2.2–2.3 at this pin, are the orchestrator's to verify.
