# Hostile cross-lab review B — z136 FRAME (`notes/z136/FRAME.md` at `449823049`)

Reviewer: Claude Opus (side agent z136-rframeb), independent of the Astra author. Read via
`git show 449823049:notes/z136/FRAME.md`. `git diff --stat fe0055107..449823049` contains only the note (302 lines). There
are no lane scripts or data, and the note makes no CERTIFIED numerical claim.

**Verdict: ACCEPT-WITH-FIXES.** The fixes concern form and scope. I found no mathematical error in the elementary
deductions of §§1, 2, 2.1, 4 and 5, which I checked line by line. §3 (prime supply, (7), (8)) was checked only at its
interfaces and for internal consistency of exponents. It is a new compressed adaptation of BYPASS, and the label should
say so (fix L1). **No CLAIMED proof of ES.** The note is honestly scoped as a counterexample to a method.

**Triage:** BARRIER-SCOPED, agreed. **STATUS delta:** none, agreed. For FRONTIER §6 I suggest **merging** into the existing
z126/z127 WILD / z121 CROSS / z133 CONTRARY line. The root cause is shared: rational-neighbourhood vetoes at sieved primes
which have ★ elsewhere. Do not add a separate line.

## 1. Coverage

**Checked by hand, line by line.**
* (1): the identities `u=sv−D` and `ru=pD+v`.
* §1:
  * the three face reductions `k/(pX)`, `k/(pS)` and `k/Y`, and the converse split;
  * "p-letter necessary on S" by size;
  * the reduction of (4) to (12), including that `a,b<f` keeps `f^z` unreduced, and the product/quotient remark with its
    constant absorption.
* Theorem table (3):
  * `r=5` for all eight labels, `D≡−1/q mod 5`, the D row and the h row;
  * the signs: `(f/p)=(−5/f)=−1` and `χ(W)=−1`;
  * `W≡11 (20)` from `p≡1 (120)`;
  * the uniqueness of the E-minimum at 2f, including among even labels.
* §2: the completeness argument (rows A, B, C), including `ε=+1`, `i r=a`, `iv=b`, `i=1`, the A/B/C congruences, `(d,r)=1`
  and `χ(n)=−1` via `qu≡1` and `qv≡r`.
* §2.1: all four exceptional contacts and the `≪L^C/f²` per-d mass of the remaining f-multiples. The residues are
  `s≡(4f+1)/5`, `v≡5d` and `r≡5` (mod f), all `≫f` after omission.
* §3: the (6) arithmetic, as follows.
  * ★ at g: `p=gV−1`.
  * `2g` has `r=s=1, D=0` and `χ(2g)=−1`.
  * The 9 forces `3∥p+5`, and 8 forces `2∥p+5`.
  * The (8) union bound: `E[gcd^{1/log Y}]≪(log Y)^C`, and the loss `B²I²(log Y)^C exp(−.01L^λ/(K log L))=o(1)` since `γ<λ`.
  * The Cauchy majorant mean `≤(1+ε)θ′+(1+1/ε)·.01θ′/(J+1)≤2θ′`.
  * The level budget `∑_d t_d³≍H log H`.
  * The size claims `g,M,f^I=N^{o(1)}`.
* (13): `(m,A)=1`, the class sum `O(L/f)` and the Cauchy loss `f^{−.49}`.
* §4:
  * the X/Y quadratic and linear congruences mod f;
  * the exclusion of `A=5V` (`k|p+5 ⇒ i=1, m|6, m≡1 (4) ⇒ m=1`, `5∤p+f`);
  * the "no exact equality" residues 5, `f−1`, `f−25`. These are not `≡0 (4)` because `f≡3 (4)`. Also checked: `5V`, and
    `A+V<f`;
  * `max(x,y)≫f^{1/3}`, and the costs;
  * S at `i≥2`, with `(M,k)≤fm`;
  * S at `i=1`, which is deterministic: `max(A,V)≥f/6`, `D·other=O(B)`, and `4DV²≡(4f+1)/5`, `4DA²≡5` are impossible.
* §5:
  * the (14) split, both types and the four presentations, including "II p-slot is never Y";
  * all of §5.1 (X-II: coefficient comparison forces `α=1`, with `C=4DU²≤4B²`; S-II: rational equality with `i≥2` sieved
    and `i=1` impossible via `6W=m(20D−1)`; the `he=CV` case; the `U|h−Ct` case reducing to the short S label);
  * all of §5.2 (identities, the `Qt=CV` case via (13) with both classes, the `Qt≥p/2` case, the `e|4Dh²+(Q+α)²` case,
    the `α>N^{.1}` case);
  * all of §5.3 (the squared residue and its reducedness via `(j,4Dt)=1`, the `k>N^{1.05}` count, (15), the zero-RHS
    case `U=α`, the j-small divisor count, the Pell-type identity `R²−4GlZ²=J` and the Farey spacing count
    `N^{2/3+.15+o(1)}`).
* Exponent bookkeeping, in all cases: every exclusion is `o(|𝒫|)` against `|𝒫|≫P₀/L`.

**Independent replay.** Scratch directory `/tmp/frameopusb.LX6l` (from `mktemp -d`). `uv run --offline --no-project`,
`ulimit -v 2000000`, `timeout 45`, one process. Each run took under 45 s.
1. **Table (3), 9 primes:**
   * the primes are `p≡1 (2520)` with `p≡−5 (f)`, for `f∈{1031,2111,4111}` (three each, `p≈2.6·10¹¹…1.04·10¹²`);
   * W has no prime ≤60, and `f∤W`;
   * D, r, χ and the brute-force signed height (b ≤ 6f+5) of all eight labels match (3) exactly, and `W≡11 (20)`.
     **9/9 OK.**
2. **Short k = mf, m<40, k≡3 (4)**, at the same 9 primes, using the full divisor criterion (all `ab|N` with `k|a+b`):
   * S face: **0 hits out of 90**, as the deterministic §4 i=1 argument predicts;
   * X face: 3 hits out of 90. This is expected: X and Y are only *sieve*-excluded, and these toy primes are not sieved.
     It confirms that the sieve step is necessary rather than decorative.
3. **S face at lifts:** `k≡±(a/b)f^{±1}` with `a,b≤3` coprime, and the first three positive lifts `≡3 (4)` of each (up to
   `≈3p`). Pollard-rho factorisation of `(k+1)/4` and the full criterion `k|pA+B`, at two of the primes above:
   **0/168 hits.** This matches the deterministic S chain §5.1 → §4 at `i=1`.
4. **Identities:** for 270 random Type I/II solutions (prime p, exact `Fraction` check of (14)), all of the following
   hold, with **0 failures**:
   * the §5.1 formula for p and `k≡U/V`;
   * `kV=pU+t`, `jU=pV+t`, `ej=4DV²+1`, `kj=p²+4Dt²`;
   * the Y-I j;
   * (15), `G(V−U)²=lk²+Ck−α` and `R²−4GlZ²=J` (at 9 (α,Q) pairs).
5. **§2 completeness:** 4 random primes `p≡1 (840)` near 10¹³. I took every `±a/b` with `a,b<40` that is negative and
   satisfies `100(D+1)h⁴<p`: 179 labels. Every one is in row A, B or C with the stated data. **0 violations.**

**Not checked:**
* §3 beyond interfaces. That covers the higher-moment bounds for `τ(dn+1)+τ(n+d)+τ(n)`, the a-copy potential tail, (10),
  the Hölder steps including `a′=1/4` at f-multiples, the BYPASS (13) second moment with `C₀` independent of K, the
  digit-fixing/charging, the local deletion `θ′≤θη^{ω(d)}`, the truncated projections, the cell-expansion sizes and the
  clean-subsequence transfer.
* Any reproof of BYPASS, BLIND, STEER, WILD_ES, POINTWISE_OMEGA10/11, H4_NOT_POLYLOG or DEDEKIND_ES.
* ALLOY §2 completeness beyond re-deriving (14) and the four presentations.
* Any asymptotic-scale realization, and priority.

## 2. Required fixes (by location)

* **F1 — §0 Result, third sentence.** "Even signed rational rescalings mod p of their indicated products and quotients,
  followed by arbitrary positive lifts, miss all three full denominator tests" is stated without its hypotheses. Add them
  inline:
  * multiplier heights `≤exp((log p)^β)`;
  * at most `(log p)^β` factors;
  * net f-exponent `0<|z|≤(log p)^{1−λ}/log log p`;
  * `k≡3 (4)`.

  Also state that z=0 (pure small rationals, products cancelling f) and larger |z| are **not** covered. The theorem body
  says this; §0 should too.
* **F2 — §0 Result, "unpaid".** Define it in §0: "no exit through (2) at any lift of any k in (4)". Add that these
  primes are ES-soluble, through ★ at g and the D=0 label 2g. Scope implies this only through "the latter is zero".
  Also, "distant" for 2W means distant in size only: its signed height is 3f, adjacent to 2f in (3). Say so.
* **L1 — §0 Label.** "PROVED relative to the inputs in §1" is too flat. BYPASS's own label carries a sketch-level §3 and
  an owed uniform-moment cross-review. FRAME §3 adds **new** analytic steps at outline density:
  * the moment bounds for the new three-divisor atom list;
  * the relative upper bound (7) via deletion, the Cauchy majorant and unit replacement;
  * the gcd control (8);
  * the f-multiple envelope with Hölder `a′=1/4`.

  Suggested label: "PROVED rel. inputs; §§1–2, 4–5 elementary (cross-reviewed); §3 a compressed adaptation of BYPASS
  §§4,6,8–9 whose new steps ((7) upper side, (8), moment bounds) await a dedicated analytic audit." The current wording
  does not avoid BYPASS's §3 sketch issue by fiat: §3.1 still relies on BYPASS §4's potential "with extra divisor powers
  absorbed by Cauchy", and that is asserted, not shown.
* **S1 — Scope.** Say that the result is specific to the weight `(1+D)(1+log h)³`. The cube matters to the method. The
  level cost `∑_d t_d³` must be `o(L)`, and for `(1+D)(1+log h)^κ` with `κ<3(1−δ)` the analogous sum is
  `L^{3(1−δ)/κ}≫L`. So the construction does not cover, for example, `D·log²h` or length-type weights. FREE and BYPASS
  treat the latter separately.

## 3. Recommended (minor) clarifications

* §1: the forward direction of "two integers of product dividing N add to zero mod k" uses `(k,N)=1`. This holds on all
  three faces (`(k,p(p+k))=1`, `(k,k+1)=1`, `(k,pk+1)=1`). State it: for non-coprime N the criterion is false, e.g.
  `5/5=1/2+1/2`.
* §2.1, B bullet: "impossible since i≤T" should spell out: since W has no prime ≤T, `i|6`, and no divisor of 6 is
  `4 mod 5`.
* §3, (6): explain the 9 (it forces `3∥p+5`, so `(W,30)=1`). Also explain why `g>T⁴f^{I+1}` is needed. It keeps ★'s own
  exits out of (4). The X label is `k=V+1≡(1+g)/g`, and the S labels are `g` and `p+V≡1/g`. None is `≡±(a/b)f^z`,
  because `g∤b(1+g)f^{|z|}`. I checked this as a consistency test; it is worth one sentence.
* §4, "two smaller factors": say explicitly that when D is the largest, the relation is the linear one between A and V
  (`A≡−V` or `A≡5V`, with `A≠5V`), giving `max≥f/6`. Also list the excluded exact residues (5, `f−1`, `f−25`, none
  divisible by 4 since `f≡3 (4)`).
* §5.1 X-II: "C too small" means `C=4DU²≤4(DU)²≤4B²<f`.
* §5.1 S-II and §5.2: "e≥f+5" and "j≥f+5" are valid, though `f+5≡0 (4)`, so the true bound is `2f+5`. This is harmless.
* §5.3: state the j-small count, `N^{.05+2/3+o(1)}`, explicitly.

## 4. Debate and challenges considered

* **Is the sublevel really complete?** The weak points would be q with representative denominators divisible by p
  (excluded by definition), periods divisible by g (impossible, since `n≤T<g`), and f²-multiples (an upper-bound mass
  only, with `f²∤p+5` imposed). The §2 lemma applies to every representative of height `≤T_d`, not just minimal ones, so
  any sublevel label hits a forbidden or exceptional atom. Within the stated sieve inputs, this holds.
* **Could ★ itself or 2g contradict the veto?** No (§3 above): it is consistent by the size of g.
* **Sieve versus deterministic.** S face for `|z|=1` is deterministic, and the replay confirms it. X/Y short labels and
  the §5.2 `Qt=CV` branch and §5.3 are sieve exclusions, and the replay shows X hits occur at unsieved primes. The note
  is correct not to claim more.
* **Method relevance.** The barrier blocks an E-greedy search that starts at the optimiser 2f and explores rational
  neighbourhoods with nonzero f-exponent. It does not block the z=0 neighbourhood (small-height k), arbitrary exponents,
  or searches that use the remote D=0 label. §6 says this honestly. It is a scoped barrier, not a broad one.
