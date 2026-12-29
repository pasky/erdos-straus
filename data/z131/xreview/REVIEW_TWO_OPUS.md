# REVIEW_TWO_OPUS — hostile cross-lab review of z131 TWO at `1f084f40f`

Reviewer: Claude Opus (Pi side agent z131-rtwo); author lab: GPT/Astra. Object: `git show 1f084f40f:notes/z131/TWO.md`.
Diff `a0563abc2..1f084f40f`: only `notes/z131/COVER.md` and `notes/z131/TWO.md`; no scripts or data. Inputs read at their pins:
DENSE `76f61b8d4`, COUNT `e3bf33684`, FLIP `56f6ae5e3` (only as quoted by COUNT and DUAL), DUAL `43e4c4382`, CORREL `032665d07`,
COVER `d0f247406`. Also HEIR, TWIST (z130) and CHARGE §3 (z129) at `a0563abc2`.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical gap in TWO's own deductions. Every interface parameter and exponent I checked
is consistent with the pinned inputs, and the weighted and unweighted bookkeeping is in the right currency at every step. The exact
debts and lifts replay by hand and in a toy script. The fixes concern labels, scope wording, numerical vacuity and the merge state.
The result stands or falls with its inputs. The load-bearing one is CORREL's adaptation of Hughes (§2 there, a two-shift bilinear
estimate at polylogarithmic shifts). I found no committed review of CORREL or FLIP (see §6).

**Triage (agree with the note):** NULL for STATUS. FRONTIER §7, item "Force a second whole-debt move": rewrite in place **after**
the CORREL and FLIP reviews return. It answers that item's question "Can one force a negative bit after an actual strict drop?"
affirmatively on DENSE's arrival population, relative to the inputs. Until then mark it "cross-review owed".

No CLAIMED proof of ES, and no claim that one is near. The debts stay at `p^(.05+o(1))`.

## 1. What is claimed, restated

At a large prime p in the six Mordell classes there are `≥ X L^−.2222` values `b∈(X,2X)`, `X=p^.05`, `L=log p`. Each carries a chain of
three direct levels with Type II lifts attaining the unrestricted minimum at each level:

    (credit,debt) = (1,H) → (H,b) → (bs,c),   H>4b,   c∈(Y,2Y),   Y=X L^−.01.

Here s ranges over `≥L^.238` values in `[1,⌊L^.36⌋]` with `(4bs−1|p)=−1`, and c can be put in any class mod `D≤L^.005` coprime to n in
any subinterval of length `Y L^−.004`. The drops are therefore `>4` and `>L^.01/2`. §3 is a conditional add-on: a TWIST §4 bank started
at c reduces each further drop to HEIR's Jacobi test (1).

Relative to z130, the new content is that the second sign is **forced** (rel. CORREL) at actual first-drop arrivals. BIT §3 and TWIST only
had it conditionally. The note says this correctly ("This is not a two-shift bound on z129 BIT's sparse Ω").

## 2. Line-by-line check of §2 (the assembly)

**Parameters.** TWO fixes `η=10⁻⁶` and `N=10⁶` equal blocks, so `h≈10⁻⁶`. All the inputs must use these same values:

| input | requirement | TWO | ok |
|---|---|---|---|
| DENSE (1) | `0<η≤.01`, fixed N, `B≤L^.15` | η=1e-6, B=1 | ✓ |
| COUNT | `η≤5·10⁻⁶`, `h≤10⁻⁵`, `B≤L` (1), `≤L^.15` (3) | ✓ | ✓ |
| CORREL (4a) | `η≤5·10⁻⁶`, `A=B=1`, `S⊂[1,L^A]`, `μ≥L^−A` | S=[1,L^.36], μ=L^−.1209 | ✓ |
| DUAL (1) | `η≤.001`, widths `≤.0005`, α=.60, `B,s≤L` | ✓ | ✓ |
| COVER §§2–3 | `0<ρ≤2`, `γ<ρ log 2`, `s≤L^α`, `α<γ`, `K≥1+α`, `D≤L^K` | ρ=.55, γ=.38, α=.36, K=2 | ✓ |

The ranges `M=[L²⁰,exp(L^{1−η})]` agree in DENSE, COUNT, DUAL, COVER and CORREL's 𝓜. CORREL's P₀ starts at `L^{10A+9}=L¹⁹<L²⁰`, and its K
bands lie inside 𝓜 eventually. W is literally the same function in DENSE, COUNT and DUAL (same blocks and α).

**Step 1 (DENSE + COUNT).** `ν(A)≥L^{−η−(1−η)D(.6)+o(1)}`, with `D(.60)=.0935046`, so `≥L^−.09351` ✓. COUNT (1) says that
`μ(E)≤L^−.233` implies `ν(E)≪L^−.0980`, because `.421·.233=.098093` and the loss `.00003` leaves `>.0980` ✓. COUNT (3) allows deleting
ν-mass `O(L^−.09355)` and still leaves `μ≥L^{−.2222+1.375D(v)}≥L^−.2222`. Its contradiction margin is
`.421·.2222−.00003=.0935162>.09351` (thin, `6·10⁻⁶`, but positive and not TWO's responsibility). Deleting `O(L^−.098)` fits inside
`O(L^−.09355)` ✓. COUNT (3) is stated for *remaining arrivals*. Its proof (pigeonhole on ν after deletion, then (2) on the survivors) really
does allow deleting sets of large μ but small ν. This is the key point that makes the mixed currencies legitimate.

**Step 2 (CORREL (4a)).** Profile cost `D(.5505)−.5505 log(1−η)=.120891+6·10⁻⁷<.121` ✓. Exceptional fraction `1/(Mμ)=L^{−.36+.1209}=L^−.2391`,
which is inside `L^−.233` ✓. The count `≫Mμ=L^{.2391}` is `≥|S|L^{−D(.55)}=L^{.2388}` for large L ✓ (the margin of `.0003` in the
exponent absorbs the implied constant). The tail and `q²|n_s` deletions are tiny. The note says to partition the `O(XL^−.233)` exceptional
set into boundedly many pieces for COUNT (1). That is correct, since (1) holds for *any* subset of the threshold size. A direct unweighted
path would also have worked here (`L^−.239<L^−.2222`), but the mix with step 3 forces ν, and the note uses ν. ✓

**Step 3 (DUAL).** DUAL (1) is per s and uniform in s≤L. Summing over `s≤⌊L^.36⌋` gives pair weight `≪S L^{−D(.55)−.11}` ✓. Let G(b) be the
number of bad s. Markov on `∑W(b)G(b)/X` at threshold `½S L^{−D(.55)}` gives deleted ν-mass `O(L^−.11)` ✓. This works directly in ν. Every
arrival has W≥1 (its own `P | F`), so weight-zero sets are not an issue. The surviving good s number `≥½⌊L^.36⌋L^−.12119≥L^.238` ✓
(`.36−.121190=.23881`). CORREL's s have `ω_M(n)=⌊.5505w⌋≤.551w`, so DUAL's profile condition holds ✓. Non-bad with zero deletions implies
spanning, so DUAL's "Use" gives g from the M-primes of b with `−pg` a unit square at **all** primes of n (the rows include non-M primes).
That is exactly COVER's hypothesis. The Hensel lift is fine: `(g,n)=1` since `g|b`, and `p∤n` since `n<p`.

**Step 4 (COVER).** `.55 log 2=.381231>.38` ✓. `r_i>L²⁰>L^C` with `C>2ρlog2+γ+2≈3.14` ✓. CORREL gives `⌊.5505w⌋≥⌊.55w⌋` M-primes of
exponent one ✓. COVER is uniform over every g supported on the M-primes of b and over the multiplier list `j=D⁻¹ mod n`. So the selection
of s and g after the signs cannot bias it ✓. The interval arithmetic is
`D n L^−.38<L^.005·8XL^.36·L^−.38=8XL^−.015<XL^−.014=YL^−.004` ✓ for `L^.001>8`. The interval lies in `(1,b)` because `2Y<X<b`. This also
meets main COVER's later explicit fit condition `D<(b−1)L^γ/n≈L^γ/(4s)`, since `L^.005≪L^.02/4`. The exceptional set `O(XL^−A)` costs
nothing in ν ✓.

**Total.** `O(L^−.098)+O(L^−.11)+O(L^−.098)+o` is `O(L^−.098)`, inside COUNT (3)'s allowance ✓. All four deletions concern b only. They are
made before COUNT (3) picks its profile v, which is the order COUNT requires ✓.

## 3. Exact debts and minimality (hand replay)

* **Level 0:** `k₀t=p+4H²` and `tx₀=p(t+1)/4+H²`. `(H,x₀)=1` by DENSE (2), so credit 1 and debt H ✓.
* **Level 1:** `m=4H−1 | b²+4p` implies `m | p+Hb²`. Then `mx₁=H(p+Hb²)`, so `x₁=HI` with `(I,b)|p`, hence `(I,b)=1`. So `d=H(b,I)=H`,
  credit H and debt b ✓. `H>8X>4b` ✓.
* **Level 2:** `nk₂=p+4g u²` with `u=(bs/g)c`. `n x₂=bs(p+(bs/g)c²)` gives `x₂=bsV` with `nV=p+dc²`, `d=bs/g`. Then
  `(u,x₂/g)=d(c,V)=d`, because a common prime would divide p and `c<p`. So credit bs and debt c ✓. Also `k₂≡−p≡3 mod 4`, and `k₂<p` iff
  `4gu²<(n−1)p`, which holds since `gu²≤p^{.2+o(1)}` ✓.
* **CHARGE §3 lock at k₂.** `R=gu²≤(bsc)²≤p^{.2+o(1)}`, `x/k≤p^{.05+o(1)}`, `W=c>1`. Both left sides of CHARGE (2) are `≤p^{.7+o(1)}<k₂` ✓.
  The lock is correctly applied at the level k₂ with complementary label n (CHARGE's "t"), as the note stresses.

**Toy replay** (`uv`, `ulimit -v 2GB`, mktemp scratch, <90 s, one process):
* 40 primes `p∈[10⁵,4·10⁵]` in the six classes, random `b<60`, `s<6`, squarefree `g|b` from the odd primes of b.
* Whenever `c²≡−4pg mod n` had a root, the negative bit `(n/p)=−1` held. This is the necessity direction; 0 failures.
* For 1,015 (g,c) cases with `k₂<p`, all of these passed: integrality, `k₂≡3 mod 4`, `x₂=bsV`, `nV=p+dc²`, `g|x₂`, `(u,x₂/g)=d` and `(c,V)=1`.
* 1,420 further cases had `k₂≥p`. This is the expected toy-scale failure of `gu²≪p` and is not a counterexample.
* Brute-force unrestricted minima at 31 sampled toy levels matched c in 17 cases. This is outside the lock range, so it is informative only:
  minimality genuinely needs CHARGE's size regime.

**Numerics replayed:**

| quantity | value |
|---|---|
| D(.55) | .1211896 |
| D(.5505) | .1208910 |
| D(.60) | .0935046 |
| .55 log 2 | .3812309 |
| .36−D(.55) | .2388104 |
| .421·.233 | .098093 |
| COUNT margin | .0935162 |

## 4. Hidden dependence, selection bias and the weighted/unweighted split

* **Selection bias:** none found. CORREL's per-b count holds at *every* non-exceptional b, whatever the first-drop selection. DUAL is an
  upper bound over all b. COVER is uniform in the post-hoc g, s and multiplier. Nothing conditions on A as a distribution, and the note
  says so explicitly.
* **Currency.** The pattern is: unweighted exceptions are converted to ν by COUNT (1), the weighted exception (DUAL) is paid directly in ν,
  and ν is converted back to an unweighted survivor count by COUNT (3). This is coherent. Main's DENSE calibration later showed that the
  total ν-mass over all b is only `L^{o(1)}`-scale (`≤L^δ`). This makes COUNT (1) plausible, since there is no hidden `L^.9` of mass that
  a thin set could carry.
* **FLIP appears twice** (COUNT and DUAL). Both use the same F-only §3.1 moment at the same pin, so there is no version skew.
* **Post-pin input edits.** I diffed pin to branch head for DENSE, COVER (main), COUNT, DUAL and CORREL. I found no retraction or change of
  the interface statements TWO uses. COVER's later edits make the `±D^{±1}` multipliers explicit and scope the guarantee as an implication;
  TWO uses it only that way. DENSE's later edit to the first-block `L^{o(1)}` factor is harmless to the exponents.

## 5. §3 (third step) — check and challenge

The mechanics are correct:
* The bank is chosen **after** (b,s) and avoids the `O(w)` primes of n (`ω(n)=(.5505+o(1))w` by CORREL). This leaves the w³⁰ and w⁴⁰
  sampling means `o(1)`-perturbed.
* `log M′₁=O(w^.8(log w)⁴)=o(w)` is below `.005w`, so `M′₁≤L^.005` is an allowed D, coprime to n.
* `X′₁=Y`, and TWIST §4's interval ratios do not depend on the absolute scale.
* HEIR §3's equivalence of test (1) with the existence of a II lift is correctly quoted.

Challenges:

1. **No single-bit reduction.** HEIR §4's launch deletes the other annihilators f so that one bit suffices. Nothing comparable is done at c,
   so the very first further test is a multi-sign Jacobi system. The body says this ("need not reduce to the product bit"), but §0's
   "prepare the third step for a local sign test" reads as a single bit. Fix R2.
2. **Iterating TWO itself is not available.** To force the third drop as in steps 2–4, one would need a *dense weighted supply* of second
   arrivals c (an analogue of DENSE + COUNT at c). The c here are COVER-selected from a thin, b-dependent set, so CORREL's density
   argument does not transfer. The note does not claim it can; a FRONTIER line should state this obstruction rather than "again a sign
   question".
3. **The gain is tiny.** Even if every test passed, the further gain is `O(w^.8)` in log debt, which the note says.

## 6. Form, labels, scope, falsifiers

* **Review status of inputs.** §0 lists the inputs but not their review state. At the time of writing:
  * DENSE (A, B at the pin; C on §4) and COVER (A, B at the pin) are ACCEPT-WITH-FIXES on main.
  * COUNT (rcount, rcountb) and DUAL (rdual, rdualb) reviews on side branches read ACCEPT-WITH-FIXES.
  * **No committed review found for CORREL** (branches `rcorrel…rcorrelg` have no review file yet) **or FLIP** (`rflipd`).
  * Since CORREL carries the only genuinely new analytic content (Hughes adaptation), TWO's "PROVED rel." should name this explicitly.
* **"Consecutive" and "unrestricted minimum"** in the Result line. The Scope correctly says the decreases are between selected levels and
  not a minimum over levels. The quotable Result sentence does not. A master-file reader could take it as a descent of min-over-levels.
* **Numerical vacuity is not stated.** With `N=10⁶` and `h≈10⁻⁶`, each block needs `⌊.6hw⌋≥1`, i.e. `w=log log p>1.67·10⁶`. Until then
  the profiled weight is degenerate. So there is no falsifier at any accessible p. TWIST and HEIR state the analogous vacuity, and TWO
  should too. The F1–F4 screens are otherwise correctly answered (no prediction at 131, 241, 4545, 409, 2521, 3361).
* **Merge state.** TWO is already on main (`git ls-tree main notes/z131/` contains only COVER, DENSE and TWO), but its links to COUNT,
  FLIP, DUAL and CORREL point to files that exist only on unmerged side branches. Its pins `e3bf33684`, `56f6ae5e3`, `43e4c4382` and
  `032665d07` are reachable only from those branches. These links are broken on main, and the pins would be orphaned by a squash or
  branch deletion.
* **Notation (minor).**
  * `I(z)` here is `D(z)` elsewhere, and clashes with COUNT's block functional `I(t)`.
  * S means `⌊L^.36⌋` here but `1−η` in COUNT.
  * D is both a modulus and the function D(·).
  * K means a power in COVER but the band count in CORREL.
* Theorem quantifiers ("for each b… then choose s… at each such s… prescribe c") match what the proof delivers. The non-disjointness
  disclaimer across b is appropriate.

## 7. Required fixes (by location)

* **R1 — §0 Label/Review.** Add the review state of the six inputs at their pins (as in §6). State that CORREL §2 (Hughes adaptation) and
  FLIP §3.1 are unreviewed at the time of writing. Set Review to "cross-review owed (this file)" and do not promote until CORREL is cleared.
* **R2 — §0 Result.** Say "between three selected levels (each an unrestricted minimum at its level, not over levels)" and "relative to
  GRH and CORREL's Hughes adaptation". Replace "prepare the third step for a local sign test" with "…for HEIR's Jacobi test (1), not
  necessarily a single bit".
* **R3 — §0 Scope.** Add numerical vacuity: no nonempty profile block unless `log log p>1.67·10⁶`, and no effective onset. There is no
  numerical falsifier.
* **R4 — merge (orchestrator).** Land COUNT, FLIP, DUAL and CORREL (or at least make the pins reachable from main) before or with any
  master-file quote of TWO. Fix the broken relative links on main.
* **R5 — §3, last paragraph (recommended).** State that steps 2–4 cannot be iterated at c without a dense weighted supply of second
  arrivals. Say this is the obstruction to a forced third drop.
* **R6 (optional).** Harmonize notation (`I`→`D`, rename S or M) and cite main's COVER §2 explicit `±D^{±1}` multiplier list.

## 8. Coverage

**Checked:**
* By hand: all of §§0–3 of TWO, line by line.
* Every interface parameter against the pinned statements of DENSE §§1–3, COUNT §§1,3 (statement and final deduction), CORREL §1, §4
  (final step) and §5 (4a), DUAL §§1,4 and COVER §§1–3 (statements and the §3 exit).
* HEIR §§2–3 and TWIST §4 for §3, and CHARGE §3's lock.
* Toy replay of the third-level identities and the necessity of the negative bit; all decimal constants.
* Pin-to-head diffs of the inputs, for retractions.

**Not checked:**
* The proofs inside the inputs: CORREL §2's Hughes adaptation (minor and major arcs, uniformity in ν), FLIP §3.1, COUNT §2's Bonferroni
  and profile bounds, DUAL §§2–3 and COVER §1's probability argument.
* Hughes arXiv:2612.15815 itself, and GRH.
* Any asymptotic realization (vacuous), effective onset or priority.
