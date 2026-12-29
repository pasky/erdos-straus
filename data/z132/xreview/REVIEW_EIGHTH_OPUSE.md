# REVIEW_EIGHTH_OPUSE — hostile Opus review of EIGHTH §1 "All debts" at e94b6bc05

Reviewer: Claude Opus (Pi side-agent z132-reighthe). Author lab: GPT (Astra). Object: `git show e94b6bc05:notes/z132/EIGHTH.md`,
delta `git diff fe02eeb19..e94b6bc05` (only `notes/z132/EIGHTH.md` changed: a rewritten §0 Result sentence and the new
§1 paragraph **All debts**; no scripts or data in the delta). Input: FIVE §§1–2 at `df7bb0aa9`.

**Verdict: ACCEPT-WITH-FIXES (minor, presentation only).** No mathematical error found. The `P^{5/6+o(1)}` all-debt bound
is correct as stated, and the exponent is *exactly* the optimum of the three-bound argument, so it has no slack and no
overclaim. Triage: I propose **BARRIER-SCOPED** (one FRONTIER §6 line, mergeable with the FIVE/PUSH retention lines) rather
than NULL. STATUS delta: none (agree). No CLAIMED proof of ES, and no major flaw.

## 1. Dependencies from FIVE at df7bb0aa9 (checked)

FIVE (2): `M≡14 mod 20`, `B≥1`, `L=5Y−4MB`, `J=dL−5M>0`, `5GJ=B(dY−M)`, `M|d(25G−B)`, plus the factorization
`J(5GL−YB)=(2MB)²`. EIGHTH writes `J₀` for FIVE's J, because J is the shift cutoff in §2. The bound uses only the
**necessary** direction (retention ⇒ (2)). By hand, I re-derived the following:
* The factorization: `JV = B[(dY−M)L − JY] = B[5MY−ML] = BM(5Y−L) = 4M²B²`. ✓ V is an integer, and `V>0` because `J>0`.
* FIVE's integrality of B: `R′=GdM+A`, so `20R′≡dY−M+20GdM≡−M (mod d)`, and `20C²≡0 (mod d)`. This gives
  `d | M·C²/R′`. ✓ (This is what makes `M|d(25G−B)` part of the criterion.)
* `dY−M>0`: `5GJ=B(dY−M)` has a positive left side. ✓ `L>0` is in EIGHTH's restatement of FIVE (2), and it implies
  `4MB<5Y`. ✓

## 2. Line-by-line check of "All debts"

**(2a), first part.** From `J=5dY−4dMB−5M` we get `5(dY−M)=J+4dMB`. Substituting into `25GJ=5B(dY−M)` gives
`(25G−B)J=4dMB²`. ✓ (The right side is positive, so `25G−B>0`.) Write `d(25G−B)=Mt`. Then `JMt=4d²MB²`, so
`Jt=4d²B²`. ✓ This is `J₀|4d²B²`.

**(2a), second part.** `[5(dY−M)]² = (J+4dMB)² ≡ 16d²M²B² = 4d²(2MB)² ≡ 0 (mod J)`, using `J|(2MB)²`. ✓ "All divided
quantities nonzero" ✓.

**Block constraints.** `dY<dm=5p+1` gives `DR²≪P`. ✓ `4MB<5Y` gives `HK≪R²` (and hence `H≪R²`, which is used later). ✓
Every parameter is `≤P^{O(1)}` (`d≤5p+1`, `y<√m`, `M,B≤5Y/4`). So there are `O((log P)^4)` blocks, and all divisor
functions are `P^{o(1)}`. ✓ (The note does not say this explicitly.)

**Bound 1 (`DHR`).** Fix d, M, y. Then `J₀ | 25(dY−M)²`, so there are `P^{o(1)}` choices of J₀. B is recovered linearly from
`J₀=5dY−(4dB+5)M`, which I re-derived ✓. G is recovered from `5GJ₀=B(dY−M)`, and then `m=20G−Y` and `p=(md−1)/5`. ✓

**Bound 2 (`DK+R`).** Fix `n=dB`. The splitting `n=d·B` and the choice `J₀|4n²` cost only divisor factors. Reducing
`J₀=5dY−M(4n+5)` modulo `4n+5` gives `5dY≡J₀`. ✓ The note asserts that `q` (the 5-free part of `4n+5`) is coprime to `5dJ₀`
but gives no reason. The reasons are:
* `(4n+5,d) | 5`, since `d|n`;
* `(4n+5, 4n²) | 25`, since `(4n+5,n)|5` and `4n+5` is odd;
* `5∤q`.

So the claim is true ✓, but it should be written out (Fix 2). Since `y²≡J₀(5d)^{-1}` is a unit modulo the odd q, there are
`≤2^{ω(q)}` classes. ✓ Only the congruence modulo q is used; the 5-part is discarded. This is a valid upper bound. Counting:
* `#n` with `5^v|4n+5`, `n≍DK`: `≪DK/5^v` (and `5^v≤4n+5≪DK`) ✓;
* `#y≍R` per class: `≪1+R5^v/(DK)` ✓.

The sum over v gives `DK+R log P`. ✓ Then M comes from the same linear equation, and G and p follow. ✓

**Bound 3 (`R(K+H/D)`).** `5GJ₀=B(dY−M)<BdY<20BdG` gives `J₀<4Bd` ✓, so `L=(J₀+5M)/d<4B+5M/d`. ✓ For L the count is
`≪1+K+H/D`, which is `≪K+H/D` since `K≥1`. The reconstruction runs as follows. The equation `5Y−L=4MB` gives (M,B) up to
`τ`, and `J₀V=(2MB)²` gives (J₀,V) up to `τ`. Then `d=(J₀+5M)/L`, `20G=4(V+YB)/L`, `m=20G−Y` and p follow. ✓

**Combination.** `min(a,b+c)≤min(a,b)+c≤√(ab)+c` ✓.
* **`D≤R`:** `√(DHR·DK)+R ≤ DR^{1/2}·R+R = DR^{3/2}+R`, using `HK≪R²`. Next, `DR^{3/2}=(DR²)^{5/6}(D/R)^{1/6}`. I checked
  the exponents: `5/6+1/6=1` for D and `5/3−1/6=3/2` for R. ✓ Finally `R≪P^{1/2}`. ✓
* **`D≥R`:** `√(DHR·RK)+RH/D ≤ √D R²+RH/D`. Next, `√D R²=(DR²)^{5/6}(R/D)^{1/3}`, where D gets `5/6−1/3=1/2` and R gets
  `5/3+1/3=2`. ✓ Then `RH/D≪R³/D≤R²`, and `R³≪P` gives `R²≪P^{2/3}`. ✓

**Exactness of the exponent (independent LP replay).** In log-scale exponents `(δ,ρ,η,κ)` I maximised the minimum of the
three bounds, `min(δ+η+ρ, max(δ+κ,ρ), ρ+max(κ,η−δ))`. The constraints were `δ+2ρ≤1`, `η+κ≤2ρ`, all `≥0`, on an exact
rational grid of step 1/60.
* The maximum is **exactly 5/6**.
* It is attained at `d≍y≍P^{1/3}`, `M≍P^{1/6}`, `B≍P^{1/2}`. There all three bounds equal `P^{5/6}`, and `Y≍m≍P^{2/3}`.

So the note's two-case analysis is tight for this method. Using all three bounds at once does not improve it, and neither
does the older `D⁵P^{−1/2}` bound: at the extremal point `y≍P^{1/3}`, where that bound is `P^{7/6}`. A future improvement
would need a new ingredient, not a better optimisation.

**Scope of the conclusion.** The bound counts primes in `(P,2P]` for which **some** `(m,d,y)` in the §1 setting admits
**some** completion retaining `5px`, with no minimality. That is what §0 and the paragraph say. ✓ Primality and the residual
hypotheses enter only through FIVE's criterion (necessity). The counting itself is purely algebraic, so it is in fact a
bound on integers `p=(md−1)/5`. The closing disclaimer is correct and adequate: one way of paying, not solubility, not the
size of the branch. Two points are not stated and should be (Fix 5):
* The residual branch is expected to have `P^{1−o(1)}` primes per dyad, heuristically `≍P/(log P)^{1+3/4}`. This is what
  makes the `1/6` a genuine power saving, but no lower bound for it is proved, so the saving is relative to the trivial
  bound `P/log P`.
* There is a gap between the conditional realisation count (the fixed-M family gives only `≍P^{1/8}` per dyad, by the
  rigidity paragraph) and the upper bound `P^{5/6}`. No sharpness of 5/6 is claimed. ✓ The note should not be read as
  claiming any.

## 3. Replays (scratch directory `mktemp -d` = `/tmp/rev8.7mBh`; uv, `ulimit -v 1000000`, `timeout 90`, one process, every run <10 s)

1. **Generator of all integer solutions of FIVE (2) with `y<200`.** For each y, M and B, and each `J|(2MB)²`, it
   reconstructs d, G, m, p. It requires `m>Y`, `m≡11 mod 20` and `5|md−1`, but **not** p prime or residual. This gave 2701
   solutions. On every one, `check_MB` asserted all of the following:
   * the factorization and `V>0`;
   * both parts of (2a), `(25G−B)J₀=4dMB²`, `5(dY−M)=J₀+4dMB` and `J₀=5dY−(4dB+5)M`;
   * `4dB+5 | 5dY−J₀` and `gcd(q,5dJ₀)=1`;
   * `J₀<4Bd` and `L<4B+5M/d`;
   * `dY<5p+1` and `4MB<5Y`;
   * Bound 1's reconstruction of B, G and `md=5p+1` from `(d,M,y,J₀)`;
   * Bound 3's reconstruction of d and G from `(y,L,J₀,V)`.

   There were **0 failures**. As a side check on FIVE's converse, every solution with FIVE's residues (`d≡6 mod 20`,
   `p≡1 mod 5`; 257 cases) yields an actual triple `4/p=1/x′+1/(5px)+1/w` at level `(M+1)/5`, with 0 failures. Outside
   those residues the converse fails, as expected, since FIVE's converse uses the residues. This does not matter here,
   because only necessity is used.
2. **Brute force on actual residual primes.** The run covered primes `p<10⁶` in the residue classes 1, 121 and 361 mod 840,
   with all primes of `(5p+1)/6` congruent to 1 mod 5. For each, it took every divisor `m≡11 mod 20` of `5p+1` and every
   `Y<m` with `Y≡9 mod 20`: 2035 triples. Every two-unit-fraction completion of `n/(pC)` was enumerated independently of
   FIVE, via `(na−Q)(nb−Q)=Q²`. There were **0 completions**, and direct enumeration of (2) agreed (empty) for all of them.
   This is consistent with the note, but it is a vacuous test of FIVE's necessity on real primes. I found no small residual
   prime that has a retention. A quick search of the (3) family is killed by the mod-840 classes at small parameters.
3. **Exponent LP**, as in §2: the maximum is 5/6, attained at (1/3, 1/3, 1/6, 1/2).

Script hashes (sha256 prefix): `replay.py` bdfeb62b0b29e551, `gen.py` 88f308038a599c71, `opt.py` 1dbba66ef80fbd44. These
are scratch files, not committed. The logic is fully described above.

**Not checked:**
* the sufficiency direction of FIVE §1 beyond replay 1;
* FIVE's splitting lemma and its `R′<R` argument, which I took as input (it is reviewed elsewhere);
* EIGHTH §§2–4, which are unchanged in this delta and were covered by the fe02eeb19 delta review;
* the earlier §1 paragraphs, beyond re-deriving (2), the rigidity claim and the `D⁵P^{−1/2}` count. These all hold: from
  `pL²≪Y⁴`, the number of L per y is `≪y⁴/√P`.

## 4. Required fixes (by location)

1. **§1 All debts, the block definitions (notation).** D, R, H and K collide with earlier uses:
   * D is the y-cutoff in the preceding paragraph and the degree sum in §3;
   * R is used in FIVE, and in FIVE §3 it means something else.

   "D reset" is too terse. Use fresh symbols, for example `Δ,ϒ,𝓗,𝓚`, or say "scale parameters, unrelated to D above and
   D in §3".
2. **Bound 2.** Justify "q coprime to 5dJ₀": `(4n+5,d)|5` and `(4n+5,4n²)|25`. Say explicitly that only the congruence
   modulo q is used and the `5^v`-part is dropped. Write the y-count as `≪2^{ω(q)}(1+R/q)` with `q≍DK/5^v`.
3. **Bound 3.** Spell out `J₀<4Bd` as `5GJ₀<BdY<20BdG`. The L-count is `≪1+K+H/D`, which reduces to the stated bound
   because `K≥1`.
4. **The combination, case `D≥R`.** `RH/D≪R²` uses `H≪R²`, which comes from `M≤5Y/4`. Say so. Also state once that all
   variables are `≤P^{O(1)}`, so the dyadic and divisor losses are `P^{o(1)}`.
5. **Scope.**
   * Add one sentence noting that the bound is purely algebraic once FIVE's necessity has been applied.
   * Add that `5/6` is the exact optimum of the three bounds, extremal at `d≍y≍P^{1/3}`, `M≍P^{1/6}`, `B≍P^{1/2}`
     (replay 3), so improving it needs a new ingredient.
   * Add that the conditional family realises only about `P^{1/8}` primes per dyad, so 5/6 is not claimed sharp.
6. **The "Power sparsity" paragraph.** The `D⁵P^{−1/2}` bound beats the new bound only for y-cutoffs below `P^{4/15}`.
   The sentence on `.30−ε` is superseded for `ε<1/30`. Add a one-line cross-reference so that ".30" is not read as the
   frontier.
7. **§0.**
   * Change the Review field from `none` to this file (together with the fe02eeb19 delta review).
   * Triage: propose **BARRIER-SCOPED**, a one-line FRONTIER §6 entry stating that retaining the inverse-five `5px` pays for
     at most `P^{5/6+o(1)}` primes per dyad. Merge it with the existing FIVE/PUSH retention line if one exists. STATUS
     delta: none.

Fixes 1–4 are presentation only. None changes a statement or a label. The label "§1 PROVED elementary (rel. FIVE §§1–2 at
`df7bb0aa9`)" stands.
