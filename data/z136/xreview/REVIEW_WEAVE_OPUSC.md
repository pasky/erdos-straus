# REVIEW — z136 WEAVE (Opus, hostile cross-lab, reviewer C)

Target: `notes/z136/WEAVE.md` at `949f7d96b`; diff `fe0055107..949f7d96b` touches **only** that note (3 commits
ead11a0e4, 069f34234, 949f7d96b; no scripts, no data). Read via `git show`. Author lab: Astra (GPT). Reviewer: Claude Opus.

**Verdict: ACCEPT-WITH-FIXES.** No mathematical error found in the parts checked (§§1–2, §3.1 algebra, §5 word
classification, §5.1 payments, all of §6, all of §7 modulo BANK). Fixes are scope wording and notation; none changes a
conclusion. No ES proof claimed or implied; nothing to alert. Triage **METHOD-CX / BARRIER-SCOPED** agreed; **STATUS
delta none** agreed (at most one merged FRONTIER §6 line).

## 1. Coverage

| part | how checked | result |
|---|---|---|
| §1 VEER formulas, X and Y rows | by hand: the unit-fraction sums reduce to `(p+R)/(pAUV)` resp. `(pR+1)/(pAUV)`, i.e. `4/p` | OK |
| §2 compression | by hand, all branches (`UV∤D` repeat; `h<r`; `h=r` and the inequality `y+|2y−m|≤m+d`); `B(s′)|D` checked prime by prime | OK; scope remark F2 below |
| §3.1 residues | by hand (`r_i≡−Tε_i`, `P≡∏ε_i=−1`, switch exponents ±1 on a hit, ±2 on a miss, the credit claim for both versions, the rational ordering scheme) | OK |
| §3 three-root tables | script: n=8, integral version, all index triples/quadruples | 3-tables equal on hit and miss rows; 4-tables differ (consistent with the §6 four-moment remark) |
| §4 deletion | read line by line; the size bookkeeping (Y^{1/5}>H, R^{.32}<R, `log^4X₀·R^{−.01}→0`, `Σ_{l>7}1/φ(l²)<1/7`, the 2-adic / c₀ arguments) | plausible and internally consistent; **not** replayed |
| §5 payments | by hand, plus script: n=8, d∈{−1,0,1}^8, all 61 tags | hit: exactly `±(−σ)` (P^{±1}); miss: none |
| §5 root families | script: n=8, e∈{−1,0,1}, d∈[−2,2]^8, grouped by J's odd-digit signature | exactly two multi-root families, each of size 8 (the n roots at M and at 1/M); hit and miss |
| §5 S face | by hand (`a(4khb−d)=k+e′b` case split) | OK but terse (F6) |
| §5 TOLL lifts | `k=R+dy²` (X), `k=(1+dy²)/R` (Y) checked; TOLL §4 joint lock **not** re-audited | arithmetic OK |
| §5.1 ω≤2 threshold | by hand (two classes mod global sign; even-count argument; opposite integral pair pays) | OK |
| §5.1 prime-R payments | script: n=10, all 534 tags incl. 400 signed four-tags, d∈{−1,0,1}^10 | hit: exactly P^{±1}; miss: none. Root families at n=10 **not** enumerated (5^10×534 too costly) |
| §6 theorem | full hand proof check (below) + randomized exact test | OK |
| §6 n=4 example | exact minors + coset search + planted-alphabet word census at a real R | OK, "even one minor 2" literally true |
| §6 four-moment identity | by hand | OK, trivial |
| §7 | line by line against `notes/z127/BANK.md` §§1–6 | OK modulo BANK |

All runs: `uv run --offline --no-project python`, `ulimit -v ≤1.5 GB`, `timeout 45`, one process, each in its own
`mktemp -d`; each finished in a few seconds.

## 2. §6 determinant argument

The proof checks out step by step.
* `Q=B B_I^{-1}`: by Cramer each entry is (±maximal minor of B)/det B_I ∈ {0,±1}. So Q is integral, and since every
  k×k minor of the non-I rows extends by identity rows to a maximal minor, Q is totally unimodular. `Λ⊆Λ′`, and
  `[Λ′:Λ]=h` by projection to I. Correct.
* Conformal 0/±1 decomposition in Λ′: the polytope `{y: (Qy)_l` between 0 and `sign x_l`, `=0` off the support} is
  bounded (identity rows), nonempty with a nonzero point (`x/‖x‖_∞`), and has integral vertices (TU). So it has a
  nonzero integral vertex. Subtracting it keeps conformality and lowers ℓ¹. Correct.
* Grouping into Λ: the pigeonhole on `h+1` partial sums in `Λ′/Λ` gives blocks of ≤h summands in Λ, and the
  remainder is in Λ. Each block is conformal with entries ≤h. Correct.
* Minimality: `x−2y` has the same sign (Λ maps to involutions); `|x_l−2y_l|<|x_l|` iff `0<|y_l|<|x_l|`. So a minimal x
  has disjointly supported blocks, `|x_l|≤h`, hence `|c_l x_l|≤hc_l≤d_l`. Correct. Coprimality of Z to R holds on X
  and Y.
* **Randomized exact test** (strongest form: the universal sign map Λ→Λ/2Λ). I drew 4000 random integer matrices
  (k≤6 rows, m≤3 columns, entries in [−2,2]) whose nonzero maximal minors share one absolute value h, giving 2545 with
  h=1, 1255 with h=2 and 200 with h=3. For each one I enumerated `x_I∈[−h,h]^m` exactly through `B_I^{-1}`. Every coset
  of 2Λ had a representative with `‖x‖_∞≤h`, with **0 failures**.

**n=4 counterexample (verified).**
* Columns `r_i/r_4`: rows g1..g4, then tags.
  * X: rows `(1,1,0),(1,0,1),(1,0,1)`. All 24 nonzero 3×3 minors are ±1, and all 8 cosets of 2Λ meet `‖·‖_∞≤1`. In
    particular `y=(1,−1,−1)` gives `r_1r_4/(r_2r_3)`.
  * Y: rows `(1,1,0),(1,0,1),(0,−1,−1)`. There are 28 minors of ±1 and exactly **one** of ±2 (the three tag rows). The
    global-minus coset `y≡(1,1,1)` has no `‖·‖_∞≤1` representative (hand: the tag rows force `y1=−y2=−y3=−y2`).
  * Since the four ε are distinct with product −1, the three ratio signs are independent. Global minus is then exactly
    `y≡(1,1,1)`, for every ordering of ε.
* **Planted-alphabet census at a real modulus.** `R=1008767761·3414290881·7303866571≈2.5·10^28` (each factor ≡1 mod
  3·5·7·11·13·17·19, R≡3 mod 8), with l=11,13,17 and the actual CRT sign vectors. I took 6 of the 24 ε orderings per row.
  * The residue identities `r_i≡−Tε_i` and `r_i²≡−M` hold.
  * Enumerating all 5^8 words in M, g1..g4 and the 3 tag primes with digits in [−2,2], the words ≡−1 mod R coincide
    **exactly** with the solution set of the §5 exponent equations: 14 per row.
  * Affordable (|digits|≤1): X has exactly P^{±1} with g-digits `∓(1,−1,−1,1)`; Y has none.
  * No pair `r_i≡−r_j`.

  This confirms the stated split on the planted alphabet. The full-Z claim (no payment *anywhere* on Y) rests on the §4
  deletion, which was **not** replayed.

## 3. §7 BANK estimates (checked against BANK §§1–6)

* `log F≤4n(100 log L+log 2)=(400+o(1))D`, so `F≤T^{1/12}` needs `log T≥(4800+o(1))D`. "Dyad constants above 10000"
  suffices. The same condition gives `m=UF<T^{.1}` in the §4 branch. In the §5 branch `m≤exp((3A+400+o(1))D)` needs
  `A′>10(3A+400)`, which is covered by "sufficiently large as there".
* t is the last prime. In §4 it is h, selected after q (BANK: "select q, then a good h"). In §5 it is the last `t_j`, in
  one class mod m fixed by the product. BANK §3 leaves `≫T/(φ(m)log T)` choices there, after B-exclusions with small
  B(q). Correct.
* `v∥N`: `v²|p+tk′` is one of v lifts of the class mod v. `v∤U` (`v≥L^100`) and `gcd(k′,v)=1` (size). The cost
  `Σ(2T/(mv)+1)` is negligible because `|V|log T≍AL≪L^100`. Imposing v∥N does not touch BANK's (1) or generation.
  Correct.
* Discard for (5): `≪T^{3/4}log T` pairs, each with `≪L/log T+1` prime divisors above T. That is
  `o(T^{.9}/log T)≤o(T/(φ(m)log T))`, since `T^{.15}≫L(log T)²`. The dividends are nonzero because `b′≤T^{3/4}<p`.
  Derivation of (5) for u<0 (swap), u=0 (`a+b′<t`) and u>0: correct.
* Bullet 1: the residual cost is `≤4^bW^{2b}<T^{3/4}` when `W≤T^{1/(3b)}`, and `|u|≤2b≤4`. The root case uses
  `B(r²/M)|Z²` from `B(M)B(r)|Z`. Correct.
* Bullet 2: the W-part cost is ≤W^4, `|j|≤4`, `|u|=|i+δj|≤8` (this is why u≤8), and the residual is `≤256W^8<T^{3/4}`.
  The 2-adic step forces j=0 for odd W. The `gcd(W,C)=1` hypothesis is genuinely needed and is used. Correct.
* Bullet 3: on pF, `d_l=1` forces `c_l=1` and h=1 when active. The §6 decomposition gives 0/±1 pieces supported on pF
  with square ≡1 mod t, which (5) kills. Injective on Λ implies injective on its real span, hence codim ≥|V|+1.
  Correct. "Full lattice of sign relations" (finite index in ℤ^coords) therefore cannot satisfy (4): correct.

## 4. Required fixes (by location)

* **F1 §0 Label (form).** One blanket "PROVED" covers three different dependency levels. Write it per section: §§1–2,6
  (theorem and four-moment identity) elementary; the §6 n=4 example and §§3–5 rel. the analytic list; §7 rel. BANK.
  Add that BANK's own reviews were ACCEPT-WITH-FIXES with "later edits not independently re-audited" (BANK §0), and that
  TOLL §4 is imported unaudited here.
* **F2 §0 Result sentence 1 and §2 (scope).** "Compresses to two individually funded roots" should say that the
  compressed pair may use a **rational reserve** (`q²/w` or `M/h²`). In the `UV∤D` branch the "pair" is the payment w
  itself, re-expressed as a repeated prime root. That is a near-tautology, not a structural compression. Only the
  `UV|D` branch is substantive. Also reword "In particular this works for squarefree N": (3) is still required.
* **F3 §5 notation clash (form, real ambiguity).** "for each of the four index classes C" reuses C, the cofactor
  `N=FC` of §4 that is used in the same paragraph. Rename the index classes (e.g. Γ).
* **F4 global notation (form).** Overloaded symbols:
  * h is used for the §2 cofactor, the TOLL `(h,v)` of §5, the §6 minor, the S-face cofactor and BANK's prime h in §7;
  * T is the §3.1 constant, the §7 dyad scale and BANK's `log L`;
  * L is the §3 modulus and the §7 `log p`;
  * D is `N/M` in §2 and `√(L log L)` in §7;
  * e is Euler's number and the M-digit;
  * k is the TOLL level, the BANK label and the S-face multiplier;
  * Y is a face and a scale (acknowledged).

  At minimum rename §3/§4 L and §6 h, or add a §7 notation line.
* **F5 §6 "Sharp at one versus two" (precision).** It is true that exactly one minor equals 2 on Y; I checked this. But
  the content is better stated as: "saturation (gcd of maximal minors 1), or a single non-unit minor, does not suffice".
  Add the one-line remark that the theorem is the standard conformal (Graver) decomposition for totally unimodular /
  regular lattices, plus an index-h grouping step. The no-priority disclaimer is already present; a pointer to the
  standard fact helps a reader.
* **F6 §5 S face and §1 (form).** S's budget `p(R+1)/4` and its exit formula are never defined in §1's table, but §3
  and §7 use S. Add a row, or a pointer to VEER. The S-face case split (`4khb−d≤0` vs `≥1`) should be written out; as
  given, "forces a to be `O_n(√R)` as well, impossible" skips the step `kR=da+e′b=O(√R)`.
* **F7 (replayability, recommended).** The note ships no certificate. Add a small script covering:
  * the n=4 minors and cosets;
  * the n=8 payment and root-family census;
  * the n=10 §5.1 payment census;
  * the n=8 3-/4-table comparison.

  Each runs in seconds (the checks in §1–§2 above).

## 5. Challenges considered and dismissed

* *Is §6's sign map well defined on Λ?* Yes: Λ is the ℤ-span of the actual `ν(a_i)/c_l`, and Z is coprime to R on
  X and Y.
* *Could §5's "fixed rational must equal 1" fail by accidental congruence?* Not for large R at fixed n: the sizes are
  bounded. The census at R≈2.5·10^28 found no extra −1 words.
* *Do switches leak in four-sets?* The switches contain {5,6}; the four-set tags are distinct primes. Payment
  enumeration confirms that only P^{±1} survives on a hit.
* *Could §7 bullet 3 be vacuous?* It concerns only lattices satisfying (4), and the codim bound is a real constraint on
  using planted letters. The note correctly says "not a failure of payment".
* *Gap honesty:* §7's "Gap" and the Scope ("Neither supplies a payment at an arbitrary prime") are accurate. No ES
  claim, no "almost all" leakage.

## 6. Not checked

* §4 Siegel–Walfisz and the cofactor-deletion asymptotics (read only, not replayed).
* The §5.1 root-family uniqueness at n=10, and the rational-version ordering by computation (checked by hand only).
* TOLL §4 joint lock; BANK's internal analytic inputs (taken as reviewed).
* VEER §§2,4,6 statements as cited.
* Any priority or literature questions.
