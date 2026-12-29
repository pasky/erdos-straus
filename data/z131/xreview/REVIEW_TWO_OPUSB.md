# Hostile cross-lab review B: z131 TWO (commit 1f084f40f)

Reviewer: Claude Opus (side agent z131-rtwob), independent of the Astra author.
Object: `notes/z131/TWO.md` at `1f084f40f`. `git diff a0563abc2..1f084f40f` touches only `notes/z131/COVER.md` (the
pinned input, parent commit `d0f247406`) and `notes/z131/TWO.md`. The commit contains no scripts or data.
Inputs read at their pins with `git show PIN:notes/z131/NAME.md`: DENSE `76f61b8d4`, COUNT `e3bf33684`, FLIP `56f6ae5e3`
(§3.1 interface only), DUAL `43e4c4382`, CORREL `032665d07`, COVER `d0f247406`. I also read z129 CHARGE §3, z130 HEIR
§§2–3 and z130 TWIST §4 at `a0563abc2`. For the gate I read the verdicts and required-fix lists of the existing input
reviews in `data/z131/xreview/`.

**Verdict: ACCEPT-WITH-FIXES.**
* The §1 Theorem follows from the six inputs as stated at their pins, and I found no gap in the assembly.
* Every exponent and inequality in §2 checks out, all with positive (though in places tiny) margins.
* §3 is a plausible conditional reduction to TWIST §4, but it is only sketched. Its label should say so.
* The fixes concern form, labels and scope, plus one clarification in §3.
* No CLAIMED proof of ES and no major flaw. Nothing needed escalating.
* Triage: **NULL for STATUS**, agreed. The FRONTIER §7 rewording of the "second move" question is appropriate at export,
  but should be reconciled with DUAL §5 (`08b2b42d6`, see F6).

## 1. What TWO claims (restated)

Fix a large prime p in the six Mordell classes, conditional on GRH. Then there are at least `X L^{−.2222}` values
b ∈ (X,2X), each with three direct levels whose exhibited Type II lifts attain the unrestricted minimum at their level.
The (credit, debt) pairs are `(1,H) → (H,b) → (bs,c)` with `H>4b` and `c∈(Y,2Y)`, where `Y=XL^{−.01}`.
* There are at least `L^{.238}` values of s ≤ `L^{.36}` with `(4bs−1|p)=−1`, and each admits such a third level.
* c can be placed in any class mod `D≤L^{.005}` with `(D,n)=1`, and inside any subinterval of length `YL^{−.004}`.
* Minima are per level, not over levels. Nothing is cumulative or compact. All debts are `p^{.05+o(1)}`.

## 2. Line-by-line check of §2 (the assembly)

**Parameters.** TWO takes `η=10⁻⁶`, `N=10⁶` and `h=(1−η)/N`. These satisfy every input's mesh hypothesis:

| input | hypothesis | holds? |
|---|---|---|
| DENSE | η ≤ .005 | ✓ |
| COUNT | η ≤ 5·10⁻⁶, h ≤ 10⁻⁵ | ✓ |
| DUAL | η ≤ .001, h_i ≤ .0005, α=.60 | ✓ |
| CORREL (4a) | η ≤ 5·10⁻⁶ | ✓ |
| COVER | any fixed η | ✓ |

In every input W is the same maximum over dyads of profiled divisors of `b²+4p` in 𝓜, with ⌊.60hw⌋ primes per block. ✓

**Step 1.**
* DENSE gives `ν(A) ≥ L^{−η−(1−η)D(.6)+o(1)}`. I replayed `η+(1−η)D(.6)=.0935055<.09351`. ✓
* COUNT (1): a set with μ ≤ `L^{−.233}` has ν ≪ `L^{−.098}`, for **any** set, with B ≤ L. ✓
* COUNT (3): after deleting any set of ν-mass O(`L^{−.09355}`), some profile still retains μ ≥ `L^{−.2222+1.375D(v)}` ≥
  `L^{−.2222}`. ✓
* The quantifier order is right. TWO's deleted sets are defined before COUNT chooses v, and COUNT (3) allows an
  arbitrary deletion. ✓

**Step 2 (CORREL (4a)).**
* Here `M=|S|=⌊L^{.36}⌋` and `μ=L^{−.1208915+o(1)}`. I replayed the cost `D(.5505)−.5505 log(1−η)=.1208915<.121`.
* So `Mμ=L^{.2391+o(1)}`, and the Chebyshev exceptional fraction `1/(Mμ)` is below `L^{−.233}`. ✓
* The count `≫Mμ` exceeds `|S|L^{−D(.55)}` because `D(.55)−.12089=.0003>0` absorbs the constants. ✓
* The count `ω_𝓜(n)=⌊.5505w⌋` holds because 𝓜 ⊂ P₀ ∪ bands eventually. This needs `exp(ηw)>20w²` (see F5 for the
  onset), and F excludes P₀∖𝓜. ✓
* Exponent one on 𝓜 comes from the bands plus a union bound costing `XL^{.36−20}`. ✓
* The exceptional set is unweighted. Converting it through COUNT (1) is legitimate whatever the bias of A, because
  COUNT (1) holds for arbitrary E. This is the key interface idea, and it is sound. ✓

**Step 3 (DUAL).**
* Every s from step 2 has `ω_M(n)=⌊.5505w⌋≤.551w`, so DUAL (1) applies at each s with B=1.
* Summing over s gives pair weight `≪XSL^{−D(.55)−.11}`.
* Markov: the set E₂ of b losing at least half of `SL^{−D(.55)}` has `ν(E₂)≤2L^{−.11}`. ✓
* The margin against `ν(A)` is `L^{−.0165}`. This is exactly the thin margin that DUAL's reviewers flagged, and it is
  positive. ✓
* For a nonbad pair with zero deletion, the columns span the hyperplane orthogonal to the valuation vector. The target
  `−p` lies in it iff `(−p/n)=1`, which (as p ≡ 1 mod 4 and n ≡ 3 mod 4) holds iff `(n/p)=−1`. Hensel then lifts
  (`l∤2pg`, since `g|b` and `l|4bs−1`). ✓
* The remaining count is `SL^{−D(.55)}/2 ≥ L^{.2388}/2 ≥ L^{.238}`. ✓

**Step 4 (COVER).**
* The parameters fit: `ρ=.55`, `γ=.38<.55 log 2=.38123`, `ρ≤2`, `α=.36<γ`, `K=2≥1+α`, and C=19 exceeds the needed
  `2ρ log 2+γ+2≈3.14`. ✓
* COVER's statement is simultaneous in s ≤ `L^K` and in **every** g. So choosing s and g after seeing the signs is
  harmless. ✓
* The exceptional set is `O(XL^{−A})`, hence a ν-cost of `O(L^{−.098})` by COUNT (1). ✓
* The class prescription works with `j=D^{−1} mod n`. This is the COVER review's fix 1. The local value of j at each r is
  independent of n. ✓
* Interval arithmetic: `n<8XL^{.36}`, so `DnL^{−.38}<8XL^{−.015}<XL^{−.014}=YL^{−.004}`. The c-interval maps to a
  y-interval of length `<n`, which is a genuine arc. ✓
* `(Y,2Y)⊂(1,b)`. ✓

**Exit algebra, replayed by hand and by script.** Put `d=bs/g`, `u=dc` and `k₂=(p+4gu²)/n`.
* Since `4(bs)²≡bs mod n`, we get `4gu²≡dc²`. Then `dc²≡d(−4pg)=−4pbs≡−p mod n`, so k₂ is integral.
* `nx₂=bsp+gu²=bs·nV` with `nV=p+dc²`.
* `(u,x₂/g)=d(c,V)=d`, because `c<p`. So the debt is c and the credit is bs.
* CHARGE §3 applies with `R=gu²`, `W=c>1`. Both left sides of its (2) are `p^{.7+o(1)}<k₂≈p^{.95}`, and every minimizer
  is Type II. ✓
* The drop factor is `b/c>X/(2Y)=L^{.01}/2`. ✓
* The first level is exactly DENSE's, with `H>8X>4b`. ✓

**Total deletion.**
* The total is O(`L^{−.098}`) + O(`L^{−.11}`) + O(`L^{−.098}`), well within COUNT's allowance O(`L^{−.09355}`).
* The conclusion is ≥ `XL^{−.2222}` distinct b. ✓

## 3. §3 (third-step readiness)

The substance is plausible.
* TWIST §4's bank sits at prime scales `w³⁰` and `w⁴⁰`, far below 𝓜.
* n has `(.5505+o(1))w` primes by CORREL (4a). Removing them from `~w⁴⁰/log w` candidates changes the sampling means by
  o(1).
* `log M′₁=O(w^{.8}(log w)⁴)=o(w)`, so `M′₁≤L^{.005}`.
* The stage class `D′₁³M′₂|c`, together with the `P_{1,s}²`-classes, is a single class of c modulo `M′₁` coprime to n.
  COVER's D-prescription can therefore enter it.
* TWIST's interval ratios do not depend on the absolute scale.
* The test stated at `N′=4hj−1` is HEIR (1), and HEIR §3 gives the equivalence with existence of a Type II lift. ✓

The following is not written out:
* The bank now **depends on (b,s,n)**. It is chosen after n, not once at fixed p as in TWIST, and `M′₁|B` is replaced by
  the D-prescription. This is fine, because bank existence holds for every forbidden set of size O(w), but the note
  should say so.
* The note does not say that TWIST's "§1 launch" step is replaced entirely by TWO §2, step 4.
* §3 should carry its own label: "PROVED rel. TWIST §4/HEIR §§2–3 as sketched here; conditional on the stated sign
  tests". It should not be folded silently into the §0 PROVED label.

## 4. Attempted counterexamples and stress points

* **Bias of A against the signs.** This is blocked. CORREL's exceptions are unweighted and are charged by COUNT (1) for
  arbitrary E. DUAL's are W-weighted, so Markov applies directly. No conditional distribution on A is used.
* **Selecting g after the signs.** This is blocked, because COVER holds for all g and s simultaneously.
* **A mismatch between DUAL's rank condition and COVER's root hypothesis.** The sets match. Columns are 𝓜-primes of b;
  g is a squarefree product of them; rows are all primes of n, including the small and large ones outside 𝓜. Toy replay
  of the necessity direction: whenever `−pg` was a QR at every prime of n, I always found `(n/p)=−1` (1846 cases, 0
  violations).
* **Square factors of n.** These are handled. CORREL removes 𝓜-squares. Primes of n outside 𝓜 may repeat, but Hensel
  only needs `l∤2pg`.
* **Marked signs.** The s counted by (4a) also carry the K band marks and a Q-prime. These are extra conditions only, and
  TWO does not need them to be absent. ✓
* **Sparse classes.** The result is pointwise at each large p in the six classes. The nonprincipality of χ=(·/p) is used
  only through CORREL. No averaging over p occurs. ✓
* **Profile v of b.** COUNT's v ∈ (.599,1.49) plays no role in TWO. DUAL needs no b-profile. ✓
* **Overreading the headline.** "Two consecutive strict decreases" could be misread as consecutive levels or a global
  minimum chain. Scope excludes this, but the word "consecutive" should go (F2).

## 5. Required fixes (by location)

* **F1 (§0 Review / Label).**
  * Replace "Review: none" with "cross-review owed", then cite this review.
  * In the Label, record that every input now has at least one ACCEPT-WITH-FIXES Opus review:
    * DENSE: `a3aeb2754`, `10d970796`;
    * COUNT: `71c12f81c`, `c57bca160`;
    * FLIP: `169a9ec56`, `f2dcaabf5` at `c34429bf1`, with the §3.1 F-only variant checked in DUAL review B
      `ec9e87aa6`;
    * DUAL: `332c183b7`, `ec9e87aa6`;
    * CORREL: `0d09c415b` at `7cd06b59e`, plus `0d4bcec86`, which covers the `032665d07` §5 diff including (4a);
    * COVER: `2708dcfcf`, `f7b6a218c`.
  * State that the fixes from those reviews are not re-audited here.
* **F2 (§0 Result).**
  * Say "conditional on GRH (and CORREL's adaptation of Hughes v1)" in the Result sentence itself.
  * Replace "two consecutive strict decreases" with "two successive whole-debt transfers between selected unrestricted
    minima", matching DUAL §5's phrasing.
  * Add the count `XL^{−.2222}` of b.
* **F3 (§3).**
  * Add a separate label (conditional reduction, sketched).
  * State that the bank is chosen after (b,s,n), and that TWO §2 step 4 replaces TWIST's `M′₁|B` launch.
  * Delete "at the same time" from the §0 Result clause about the third step, or qualify it as "conditionally".
* **F4 (§2 step 3).** State that the DUAL Markov margin against `ν(A)` is only `L^{−.0165}`. This is the thin point of
  the whole assembly.
* **F5 (§0 or §1).** Say that the result is numerically vacuous.
  * The block counts need `⌊.6hw⌋≥1`, i.e. `w≳1.7·10⁶`.
  * CORREL's 𝓜 ⊂ P₀ needs `exp(ηw)>20w²`, i.e. `w≳4·10⁷`.
  * So `log p>exp(4·10⁷)` at the very least. DENSE has a similar sentence.
* **F6 (triage / export).**
  * DUAL §5 at `08b2b42d6` (two minutes later, off another branch) proves an overlapping two-transfer theorem: drop
    factors `>4L^{.58}` and `>L^{.35}/2`, only `XL^{−.30}` b, and classes mod `D₀≤L^{.0005}`.
  * The two results are incomparable: TWO has more b and a larger class modulus, DUAL §5 has larger drops. TWO also has
    §3.
  * At export, use one FRONTIER §7 sentence and one WAVES line citing both. Neither should be presented as the sole
    second-move result. TWO should cross-reference DUAL §5 once that is merged.
* **F7 (cosmetic).**
  * In §2 step 1, say "COUNT (3) with B=1".
  * In step 2, "partition into boundedly many sets" is unnecessary, since `1/(Mμ)=L^{−.239}` is already below
    `L^{−.233}`.
  * `I(z)` duplicates the inputs' `D(z)`. Use one symbol.

None of these fixes changes the Theorem, the label class or the triage.

## 6. Coverage

**Checked by hand:**
* TWO §§0–3 in full.
* The statements, and the interface-relevant proofs, of:
  * DENSE §§1–3 (arrival definition, lock);
  * COUNT §§1, 3 (quantifiers of (1) and (3));
  * DUAL §1 "Use" and §4 margin;
  * CORREL §1 profile version and §5 (4a), including its μ computation and the inclusion 𝓜 ⊂ P₀;
  * COVER §§2–3 in full;
  * CHARGE §3;
  * HEIR §§2–3;
  * TWIST §4.

**Replayed numerically** (uv, `ulimit -v 1000000`, under 1 s each, fresh `mktemp -d`):
* constants: `I(.55)=.1211896`, `D(.5505)=.1208910`, `.36−I(.55)=.23881`, `.55 log 2=.381231`, `D(.6)=.0935046`;
* the DUAL §4 saving lower bound `D(.55)+.1164`;
* onset thresholds.

**Toy scripts:**
* The exit algebra (integrality, `k≡3 mod 4`, `x=bsV`, `(u,x/g)=d`, Type II divisibility) on 660 (b,s,g,c) tuples at
  p=1009. There were 0 failures. This uses no lock inequality, since toy k is not below p.
* The reciprocity necessity at five primes ≡ 1 (4): 1846 cases, 0 violations.

**Not checked:**
* The deep analytic content of the inputs: Hughes's determinant method, the CORREL §2 adaptation, FLIP §3.1's moment,
  DUAL §3's enumeration, COVER §1's growth lemma and DENSE's Erdős–Turán averaging. These are taken from their
  dedicated reviews.
* GRH itself.
* Whether later versions of the inputs (DENSE `a2037c810`, COUNT `bf8094408`, DUAL `08b2b42d6`, CORREL `48288297a`)
  changed anything TWO uses. I skimmed DENSE's and DUAL's diffs and saw no change to the pinned statements.
* Priority and the literature.
* TWIST §4's own internal proof.
