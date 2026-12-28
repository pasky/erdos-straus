> Independent Opus 5.5 hostile review of Astra's z121 FREE (2026-12-28 UTC). The final verdict is on author pin
> **`ce0f1c125`** (`ce0f1c125a470a198345d3be6dff5f42192abeff`, 2026-12-28 02:37 +0100). It supersedes the first pin
> **`aeb3c9ed5`** (`aeb3c9ed5b1149b5ca687852be8cec5a3617bba5`), which was reviewed too. Base: `11bdbc0f9`. Line references are to `ce0f1c125:notes/z121/FREE.md`.

# Review of `notes/z121/FREE.md`: simultaneous short charges at one level, and their companions

**Reviewer:** an independent cross-lab reviewer (Claude) of Astra work. I read the note with `git show` and did not check out
or merge the lane. Scratch replays ran in `/tmp/freerev` (uv, sympy, `ulimit -v 2000000`, one process, each under 15 s
wall). They are not committed. No other agents were used and no edits were made to the work under review.

**What the diffs contain.** `11bdbc0f9..aeb3c9ed5` adds only `notes/z121/FREE.md` (123 lines). `aeb3c9ed5..ce0f1c125`
changes only that note (+25/−23). There are no lane scripts or data. Every claim is on paper, so the replays below are mine.

## Verdict summary

**Overall verdict on `ce0f1c125`: ACCEPT-WITH-FIXES.** The required fixes concern form and scope wording. I found no gap in
the mathematics. The same verdict would hold for `aeb3c9ed5`, restricted to its narrower scope (charge 4 only, and
`k≡3 (8)`, `k≡1 (3)`).

| Part | Verdict | Nature of issues |
|---|---|---|
| §1 slot equivalence (1), the charge ≤3 and `c\|S²` exits, joint test (4) | **ACCEPT** | derived, and replayed by brute force |
| §2 sharpness theorem, growing case (`t≍log p/log log p`, all `c_i=c≥4`) | **ACCEPT-WITH-FIXES** | the §0 label and Result wording (F1, F2); one scope sentence about `S>1` (F4) |
| §2 "every fixed c≥4" recipe | **ACCEPT** | replayed for every c in 4…2999 |
| §2 converse (arbitrarily many markers) | **ACCEPT** | valuations replayed for m=4 |
| §3 prime selection and size bookkeeping | **ACCEPT-WITH-FIXES** | write "clean V" (F3); the hypothesis `(p/k)=−1` is never used (cosmetic) |
| §4 level k, fixed companions `h_i`, exhaustion (item 3) | **ACCEPT** | notation only (F5) |
| §5 moving companions `q_i`, including the reciprocal slot | **ACCEPT** | the redundant `BZ` case (cosmetic); notation (F5) |
| §6 screens and the gap paragraph | **ACCEPT** | honest scope |
| Triage BARRIER-SCOPED, STATUS delta none | **Agree** | §0 should propose the FRONTIER §6 line (F6) |

This is not a proof or disproof of ES, and the note does not claim one. Every prime constructed is soluble by design,
through a fixed (★) level `w`. No major claim needs flagging, and I saw no service error.

## 1. What is actually proved (my restatement)

Let `p≡1 (840)` and let `k≡3 (4)` be a prime level. Take distinct primes `R_i‖X_k=(p+k)/4` with charges `c_i` satisfying
`4R_ic_i≡−p^{τ_i} (mod k)` and `(c_i/k)=1`. Let `S=gcd(210,C_k)`.

**Pointwise (§1).**
* If `c_i` divides X_k or S², the level pays.
* An odd multiplicative relation (4) pays.

**Sharpness (§§2–5).**
* *Hypotheses.* Fix a list: either a fixed finite list with `c_i≥4`, or a growing one with all `c_i=c≥4` and `t≍k^{1/100}`
  copies of each type. Fix a progression of k with `S` constant and `c_i∤S²`.
* *Conclusion.* There are infinitely many soluble `p` for which:
  * at level k the only hits are exactly the formal relations (4);
  * neither of the other two slots at k pays;
  * every type-I companion `h_i=(4R_ic_i+1)/k` and every type-II companion `q_i=(p+4R_ic_i)/k` fails at all three slots.
* *Growing case.* (4) is empty by 2-adic valuation. Moreover every divisor `D|X_k` with a charge `c'≤c` lands on one of the
  listed companions.

**Scope.** One level, its two companion families and their nine slot types. Nothing is excluded at other levels.

## 2. Core deductions checked

**§1 slot equivalence.**
* For each slot I recomputed the residual `l/N`: `4/p−1/X_l=l/(pX_l)`, `4/p−1/(pC_l)=l/(pC_l)`, `4/p−1/(pY_l)=l/Y_l`.
* *Forward direction:* `jN/a, jN/b`.
* *Converse:* write `x=ga, y=gb`. Then `ab|N` follows from `(ab,a+b)=1`, and `l|a+b` follows from `(N,l)=1`. Each of the
  three N is prime to l, including composite l.

**Jacobi transfer.**
* For odd `z|X_k`: `(z/p)=(−k/z)=(z/k)`, using `k≡3 (4)`.
* At 2: `(2/k)=1` iff `k≡7 (8)` iff `8|p+k`.

**Charge exits.**
* `c≤3` forces `c|X_k`, as in BINOMIAL §1.
* `S|X_k` because `X_k≡C_k (mod 210)`, since `210|(p−1)/4`.
* If `c|S²` and `R` is prime to S, then `cR|X_k²` and `pD/X_k` (I) or `D/X_k` (II) is ≡ −1.

**(4).** `∏R^{e}≡−p^{−j}/d` when `Σe` is odd, so `d·p^j∏R^e≡−1`. The budget fits in `pS∏R_i`.

**Companions.**
* `h,q≡3 (4)`; `R|Y_h`; `R|C_q`.
* `Y_h/R=hX_k/R−c`, `C_q=(X_k+Rc)/k`, `1−kh=−4Rc`, `p=kq−B`, `q≡−1 (R)`.
* All of these were checked on random instances (below).

**§3 parameters.**
* `log W≈20t log K≈0.02 log V`, so `W≤V`.
* `t≍K^{1/100}≍log p/log log p`.
* Counts of the monomials (3·(2t+1)² per function, three functions, plus c·… extra ones in the growing case). Every degree
  is `<k−1`, so the root bound is legitimate.
* Constant exclusions: `O(K^{.63})` primes k. Nonconstant exclusions: `O(K^{.63})` residues P.
* BV at level `K^{10}` for moduli `~K`.
* The lifts mod `k²` for `h_i≢0,−P,−1/P` cost `O(K^8)` out of `K^9/log K`.
* Discarding `R_i²|X_k` costs `O(tM/K^{10})`.

**§4 box count.**
* The middle variable lies in `K^{o(1)}` classes mod l: linear, or a square root counted by `2^{ω(l)}`.
* The largest variable lies in one class mod J, provided the fixed factors are units up to a bounded gcd. I re-derived the
  three unit bullets:
  * at `R_i`, `1−k²≠0`;
  * at `R_j`, `1−kh_i=−4R_ic_i`;
  * at k, the excluded `Ph≡−1`.
* `D≥(MJ)^{1/3}≫J` needs only `L≫W^4K^{O(1)}`, which holds with `A>100`.
* Total loss `K^{−.05+o(1)}M=o(M/log L)`, because `log L=K^{.01+o(1)}`.

**§4 one-large-factor reduction.**
* The three tests `f, T/f, Tf` are correctly identified as `F, u/F, uF`.
* The tail `T±1` needs `∏(4c_i)^{1∓e_i}=4·(S/d or Sd)`. Here `S/d` and `Sd` are integers dividing S². Hence some
  `4c_i|4m` with `m|S²`, contradicting `c_i∤S²`. Correct.
* For tail 1 this is exactly (4).
* At `Y_{h_i}` the positive candidates `c_i, 4c_i, 1/(4c_i)` each force `c_i|T²`. The claim `c_i∤T²` holds because
  `v_ℓ(hQ−c)=v_ℓ(Q)` at any ℓ with `v_ℓ(c)>2v_ℓ(Q)`.

**§4 exhaustion (item 3).**
* Small `a` gives `4c'da=(4c)^s`, `Στe=τ`, s odd. Then `a=1`, and `s=1` because `(4c)^2>210`. Hence `Dc'=R_ic`.
* Small `T/a` gives the formal value `c'd(4c)^{2t−s}/S` with `2t−s` odd and ≥1. Its 2-adic valuation is ≥1, but T is odd.
  Correct.

**Fixed companions, other slots.**
* At `pC_h`, `p` must be used. This costs `K^{o(1)}(M/h+1)`.
* At `pX_h`, the conditions are `a+b≡0` or `4a²c+1≡0`, and `gcd(X_h,W/4)` is bounded (`|h−k|<R_j`, `P+h≢0`). Both
  sub-cases of the count are fine, and `D≫Wl` holds.

**§5 first two slots.**
* I re-derived the table: `Z≡−B/4` or `1/4` mod q, `p≡−B`.
* The resultant step: `γ·d−α·Z=const` gives `gcd(d,Z)|Δ`, and `d|Z²` gives `d|gcd(d,Z)²`, so `d|Δ²`.
* Proportional cases need `B|Z`. They are excluded by `R∤X_q` and by `c∤C_q²`, which uses the same valuation lemma. The
  constant `R c` is excluded in the same way.
* This is the ROTATE §9 technique. The note's claim that ROTATE §9 skips the reciprocal slot at large moving levels is
  accurate (ROTATE: "for them we consider only (6)").

**§5 reciprocal slot.** I derived each identity by hand and replayed it with sympy:
* `f=(4da²+1)/q`;
* `4dat=kq−B+f`;
* `(tf−ka)q=t+a(f−B)`;
* `d(tq−2a)²=Dq²+Bq−1`;
* `(2Dq+B)²−4Dd(tq−2a)²=B²+4D`.

I also checked the surrounding steps:
* *Bounds.* `td≪kq/a`, `f≪ka`, `t≪ka`. These give `q≪Ba²`, hence `td≪k√(Bq)` and `L^{1/2+o(1)}` pairs.
* *Degenerate cases.*
  * `tf=ka` forces `k=f(B−f)≥B−1`, which is impossible.
  * `D<0` is impossible because `q>B`.
  * `D=0` forces `t=1, d=k`, giving `L^{1/2+o(1)}` values of q.
* *Norm equation.* `L^{o(1)}` solutions per pair. Mapping to ideals of the maximal order handles non-maximal orders. The
  unit count is `O(log L)`.

**§2 recipe for every c≥4.**
* With `k≡−4 (ℓ)` at every prime `ℓ≥5` dividing `35c`, `ℓ∤C_k` and `(ℓ/k)=+1`.
* Normally `(2/k)=(3/k)=−1` and `S=1`.
* If exactly one of `v₂(c), v₃(c)` is odd, the flipped congruence makes that sign positive and makes `S` that prime. Then
  `c|S²` would force `c∈{2,3}`.

**Converse.** If `∏(4c_i)^{e_i}=1`, valuations force `e_i=−e_{m+1}`. Then `Σe=±(m−1)` is odd and `|j|=1`.

**Prior-art comparisons.**
* BINOMIAL §0 indeed leaves the residual cofactor uncontrolled.
* MIXGCD §§10–11 is the closest relative. It shows the same "only X_K hits, exactly a formal list" phenomenon with twists,
  bounded-order labels and a sieve. The note acknowledges this.
* The novelty claimed is the one I accept: residues dictated by (2), many dual levels, and a moving family checked at all
  three slots. It is modest.

## 3. Attempts to break the strongest claim

* **A forced hit missed by the formal analysis.** Such a hit would occur at every p of the progression. My toy instance
  replays the deterministic part of §5:
  * setup: k=211, c=4, w=11, six random nonsquares P and type-II primes `R₂∈(10³,10⁴)`;
  * result: in 900 prime p, no hit at `pX_q` and none at `pC_q`;
  * reciprocal slot: in 200 further primes, no hit at `Y_q` (`Y_q≈10^{24}`, factored).

  This is consistent with the claim. It is no proof: a toy cannot reach the asymptotic regime at level k, where accidental
  signed products are frequent at k≈200.
* **Cheaper charges from composite divisors.** Item 3 shows that they all land on the listed companions. There is one
  subtlety I would state explicitly (F4). When S∈{2,3}, a divisor `D=dR_i` with `d|S`, `d>1`, attains the lower charge
  `c'=c/d`. Example: c=8, S=2, D=2R_i at charge 4. The companion level is the same and the `c'|S²` exit does not apply,
  since D is not prime to S. So the claim survives, but "attains that charge" is not the minimal attained charge in those
  cases.
* **The uniform no-√W prime supply.** This is the one place where an unconditional statement could fail. With an
  exceptional zero, a Linnik-type bound loses `√W`, which would swamp the `K^{−.05}` savings. The note correctly uses
  STEER §4 at clean scales, where no conductor ≤V has a zero within `c/log V`. That input is internal and previously
  cross-reviewed (`data/z111/xreview/REVIEW_STEER.md`), and its log-free density form fits the "every progression of
  modulus ≤V" use. I did not re-audit STEER or z79 §8.
* **Composite fixed companions `h_i`.** The slot equivalence holds for composite l, and `(N,l)=1` holds in all three slots.
  The square-root class count uses `2^{ω(h)}`. No problem.
* **A collision of w with T.** `w|X_k` is possible when `k≡1 (w)`, but w lies outside the support of every formal constant.
  The gcd with J stays bounded. Harmless.

## 4. Required fixes (by location)

* **F1 (§0 Label).** Use the repository format: "PROVED rel. fixed-AP PNT, Bombieri–Vinogradov, quadratic ideal counting,
  and the internal clean-scale supply of `notes/z111/STEER.md` §4 (cross-reviewed; itself rel. `notes/z79/WILD_ES.md` §8,
  log-free density, Landau–Page); §1 elementary". "Relative to the inputs in §3" is too indirect for a master-file quote.
* **F2 (§0 Result/Scope).**
  * Say in the Result sentence that the primes are soluble by construction, through a fixed (★) level, so the barrier is
    for a forcing step at one level.
  * Add the hypothesis `c_i∤S²` and the "S fixed" progression to Scope.
* **F3 (§3 Inputs).** Replace "for arbitrarily large V" with "for arbitrarily large **clean** V (z79 §8)". As written it
  overstates the unconditional input.
* **F4 (§2, after "Every fixed c≥4 is possible").** Add one sentence: when S>1, item 3 includes divisors `D=dR_i`, `d|S`,
  attaining the lower charge `c/d` at the same companions. "Attain that charge" refers to the prime `R_i`.
* **F5 (§§4–5 notation).** Disambiguate the overloaded symbols:
  * t: copies vs `(a+b)/q`;
  * d: the S-ratio vs the divisor of Z² vs the cofactor in the Y_q slot;
  * D: the item-3 divisor vs the largest box size vs `dt²−k`;
  * c: the charge vs the third factor of `T=abc`;
  * a: the ratio numerator vs the divisor of T in the exhaustion.

  At minimum, rename the §5 variables. Optionally drop `BZ`, which is excluded by `d≤Z`. The hypothesis `(p/k)=−1` is
  imposed but never used: either say why it is kept (alignment with the BINOMIAL hard-prime setting) or drop it.
* **F6 (§0 Triage/Review).**
  * Keep BARRIER-SCOPED and STATUS delta none.
  * Propose the FRONTIER §6 line, merged with the root cause of the z106 BINOMIAL / z120 MIXGCD sharpness entries:
    "single-level charge forcing, even with all companions, is realizable as barren".
  * Update `Review:` to cite this file.

None of these blocks acceptance of the result as stated. F1–F3 should be applied before any master-file quote.

## 5. Coverage

**Independently checked:**
* All of §1.
* §2 statement vs proof, the recipe and the converse.
* §3 parameter bookkeeping.
* §4 counts, unit bullets, one-factor reduction and exhaustion.
* §5 in full, including the norm-form count.
* §6 F2 arithmetic: `(241+7)/8=31` is odd.
* The ROTATE §9 and BINOMIAL comparison claims.

**Replays** (`/tmp/freerev/checks.py`, `checks2.py`, `toy.py`, `toy2.py`; not committed):
* *Identities* (`checks.py`): the companion and tail identities on random instances, the Y_q algebra in sympy, and the (★)
  identity for w∈{11,19,23,31,43}.
* *Constructions* (`checks.py`): the c-recipe for every c in 4…2999 (0 failures), the converse winning vectors for m=4
  (exactly ±(1,1,1,1,−1)), and emptiness of the growing-case (4).
* *Brute force* (`checks2.py`):
  * the equivalence between (1) and a direct two-fraction search: 12 726 (p,l,slot) cases, `p<1500`, `p≡1 (24)`;
  * the `c|X_k` or `c|S²` exits: 66 instances, all paying.
* *Toy instance* (`toy.py`, `toy2.py`): the no-hit results of §3.

**Not independently checked:**
* STEER §4 and z79 §8 (taken as reviewed inputs).
* The BV and PNT applications beyond their statement.
* The asymptotic claims at level k and at `h_i`, numerically. Toy sizes cannot reach them, so they rest on my reading of
  the counting argument.
* No Lean formalisation exists.
