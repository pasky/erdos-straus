# Hostile review: z126 SYNC at `0e4154644` (Opus, cross-lab review of Astra work)

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in the theorem, in the projected O/E protection of §2, in the
switch bookkeeping of §3 or in the first-return argument. The required fixes are about the dependency chain and labels
(R1, R6), quantifier order and implicit conventions (R2, R3), and making two terse steps explicit (R4, R5). Triage: agree
with **NULL** (a structural supply lemma, WAVES line only), **STATUS delta: none**. This is not a CLAIMED proof of ES or of
any family, and nothing in it can be read as one.

Scope of this review: `git show 0e4154644:notes/z126/SYNC.md`, whose diff `a8389d655..0e4154644` touches only that note (no
scripts or data). Inputs read: CONTROL §§1,3–5,7 at `f6bf5b9ce` and its Opus C review `f0d349fca`, THREE §8, SWITCH §§1–2
(including the portal lemma), FREEFORM §0 and §§12–13 ("Generic negative midpoints"), and CORNERS §2.

## 1. Dependency check (form, required)

* `f6bf5b9ce` (CONTROL) is **not an ancestor** of `0e4154644`. It is on `side-agent/z126-control`, with merge-base
  `c284767f2`. `notes/z126/CONTROL.md` does not exist in the SYNC tree, so the link `[CONTROL](CONTROL.md)` is dead there.
  SYNC is load-bearing on CONTROL §4 (the arm (6), and specifically its *upper* bound `2k=a+T/h+O(1)`) and on §5 (the
  seam argument and the definition of I). It must not land before CONTROL does.
* CONTROL is reviewed: Opus C `f0d349fca`, ACCEPT-WITH-FIXES. Its fixes F1–F7 are about framing, scope, the composites
  and notation; none changes §4's arm algebra, which that review checked (`2k=a+T/h+O(1)`, `Im f≍L`, the row test). SYNC's
  label should say this, and should also inherit CONTROL §4's own inputs (FREEFORM §§1,3,4,6–13, EISEN §10), not only
  "CONTROL §§1,4–5".

## 2. Line-by-line check of the main deductions

**§1, conventions.** I checked:
* `SAS⁻¹=B`, `SBS⁻¹=A`, `σ diag(p,1)=diag(1,p)`, `σM=[−K,−z;−z,−U]`, which is the stated `(U,K,z)↦(K,U,−z)`;
* σ commutes with transpose on cells (S is orthogonal).

Writing a path as `R₀F=G̃R₁` makes σ (conjugation of F, G̃ and the cells) an automorphism that preserves directions. The g
tape stays in the `A⁻¹,B⁻¹` alphabet. ✓

**§1, the midpoint.** FREEFORM §12 counts matrices (16) with signs and orders, so the involution is a bijection of that
finite list. A good set of proportion `>2/3` meets its σ-preimage. ✓ The relative matrix of an actual path has diagonals
≡1 mod 4: Sanov words, and D≡I mod 4 on the diagonal. Hence `U,K≡3 (4)` pins the negative-definite lift, and THREE §8's
`Dγ=YMYᵀ` really is negative. ✓ This is implicit in the note and should be said (R3). `z` is automatically even, since
`UK≡1 (4)`.
* **Caveat:** the *stated* FREEFORM §12 conclusion is `r_M≤p^ε` for all but `o(1)`. SYNC uses an intermediate of its
  *proof*: all but `O(αh)` representatives lie in a compact B with full marked clearance, i.e. are ordinary. That use is
  legitimate, but the note should cite it as such (R2).

**§1, the loop L.** Symbolically I get `M A^a M⁻¹−I = (2a/p)[−zK,−z²;K²,zK]`, whose lower-left entry is `2aK²/p` ✓. For
`B^a` the upper-right entry is `∓2aU²/p` ✓. Since `a≤|L|≪p^δ<p`, `K,U<p` and p is an odd prime, neither entry is integral.
* The empty case: `X=I` forces `Y=±I`. Here `+I` is the empty path on the same sheet, which contradicts "opposite lift",
  and `−I∉⟨A,B⟩` (Sanov). The note leaves this contradiction implicit (R3). ✓

**§2, bound (1).** From CONTROL §4 with `a=x/d=2s/d` and `T=p/d²`:
* `2k=2s/d+T/h+O(1)` with `h≥3−ω>2`, so `k<s/d+p/(4d²)+O(1)`;
* `2l=2u/d+O(1)`;
* mergers add at most the (14) letter count plus `|L|=O_δ(p^δ)`. ✓ (Note that x=2s is the *f* neighbour, so the s/u
  assignment in (1) is right.)

**§2, projected tests.** I rederived them from `R₀F=G̃R₁`:
* on f: projected O at O-start ⇔ `W₂₁≡0`; projected E ⇔ `W₂₂≡0` mod p;
* on the normalized g tape: the column-line criterion gives the same entries (`G′₂₁`, `G′₂₂`);
* transport to a copy started at an actual E: the row line of `D_pW` equals the row line of `E·V`, and under σ
  `(SWS⁻¹)₁₁=W₂₂`. So "no projected E on P's B-run from O" ⇔ "no projected O on Q's A-run from actual E". ✓
* `(A^uB^v)₂₂=1−4uv`. With `4us=p+d`, `4uv≡1 ⇔ dv≡s (mod p)`, both directions, s being invertible. `gcd(s,d)|gcd(s,p)=1`
  since `s≤(p+d)/4<p`, and `d≡3 (4)` gives `d≥3`. Hence `v≥(s+p)/d`.
* The margin over (1) is `(p/d)(1−1/(4d))−O(p^δ)≥(11/12)c_ε⁻¹√p−O(p^δ)>0`. ✓ The same holds on g with u.

**§3, switch bookkeeping.** `w(B_l)=a₀+a_l+const`. All seams have fixed letter names:
* `C′=L C σL`;
* the `Q_0*|Q_l` seam at E is B|B on both tapes;
* `Q_l|D′` is fixed.

So `w(H_i)=ΣV+(m−1)(a₀+c)+β`, which does not depend on i. If m=1, no index has loops. ✓ Then:
* `w(H_iH_k*)=2w(H)+β′` gives one winding;
* `H_iH_i*` is symmetric through the negative M, so it is odd by THREE §8 (sign pinned as above);
* starts are `(u,s)` exactly, finishes `(t,v)`, and I is closed under interchange. ✓
* Size: `m≪p^δ`, so `w≪p^{2δ}` and `j≪p^ε` since `2δ<2ε/3`. ✓

**§3, first return.** An actual internal O visit has both prefixes nonempty: if one tape were empty, `G̃′=I`. It splits
the return into two based returns, each starting and ending with A and containing B (CONTROL §1). So on each tape the cut
is strictly inside a non-exterior A-run. `E₁₁=4rt−p>0` gives `max(r,t)>√p/2` on some tape, so the run there is long. I
checked the list of long A-runs and found it exhaustive:
* the four exterior runs;
* the protected runs of each `Q_l`, which σ turns from P's B-runs; they cannot merge outward, since σL contains B and Q
  starts with B;
* the reversed runs in the `Q_0*` and `Q_l*` copies.

P's long first runs become B under σ, and the long B-runs of P and P* are irrelevant because the cut lies in an A-run.
Everything else totals `O(p^{2δ})=o(√p)` letters (δ<1/8). An actual O visit is projected O on both tapes, which a protected
run excludes. Reversed copies: star the whole return. O is fixed, so actual O visits map to actual O visits, and `Q_l*`
inside `H_k*` becomes a forward `Q_l` started at an actual E inside `H_k` (R5). Any retiming is covered because the
argument starts from an arbitrary actual visit. It is consistent with the SWITCH portal lemma: there is no projected O
anywhere internal. ✓

**§4.** The p=231961 claim replays: p is prime and ≡1 (4), `X=57997=59·983`, the residues mod 27 are `{1,5,11}`, `p≡4
(27)`, and there are no pairs with `u+w≡0` or `u+pw≡0` mod 27. "At most one projected E at a minimum" matches the SWITCH
§2 portal lemma, so the construction, with its many E visits, is far from minimal, as the note says. ✓

**Stress points tried, no failure found:**
* m=1;
* unequal loop orders;
* a merger of a protected run with adjacent A letters;
* a cut in an exterior run;
* an O visit with an empty prefix;
* the sign of the lift at M;
* (1) near the extreme `u=1, s≈p/4` or `s=1` (the bound stays far below `(s+p)/d`);
* the Duke dependence. It is needed: FREEFORM §13's small-z route gives no letter bound on its terminal leg, and SYNC
  needs short letters for the `o(√p)` step.

## 3. Replay (one process, under 2 GB, under 90 s, mktemp -d scratch)

A sympy/integer script checked:
* the σ identities;
* the conjugated pure powers;
* for 2417 pairs `(u,s)` at the primes 1000033 and 999961, with `3≤d<√p/4` and `d≡3 (4)`:
  * `gcd(s,d)=gcd(u,d)=1`;
  * the least `v` with `4uv≡1` satisfies `dv≥s+p` (likewise for g);
  * v exceeds `s/d+p/(4d²)` (minimum margin 4179.6, at `p=999961, d=239`);
* the p=231961 data.

Command: `(ulimit -v 2000000; timeout 90 uv run --offline --no-project --with sympy python chk.py)`, exit 0. The script was
in scratch and is not committed; it is reconstructible from this paragraph.

**Not checked:**
* FREEFORM (14) and the §12 hierarchy internals beyond their statements;
* CONTROL §4's geometry (taken from the Opus C review);
* EISEN §§8,10,13: realization, directedness, and σ as a graph automorphism;
* THREE §8's half-turn argument, beyond reading it;
* star conventions on normalized words;
* Duke.

The asymptotic statement is ineffective and not numerically testable.

## 4. Required fixes (by location)

* **R1 (§0 Label, links).** CONTROL is not on SYNC's line. Either rebase SYNC onto a CONTROL merge or make the
  dependency explicit; do not land SYNC first. Cite CONTROL's Opus C review (`f0d349fca`) and CONTROL §4's own inputs.
* **R2 (§1, the paragraph choosing M).** Give the explicit order of choices:
  1. α<1/3, using the compact B with clearance from the *proof* of FREEFORM §12, not its stated `r_M` conclusion;
  2. a joint `J_*` containing the witnesses of B, of σB and of the CONTROL §4 arm compacts;
  3. θ;
  4. the fixed center list;
  5. `r₀` as the minimum of both requirements;
  6. then `T₀(δ)` and `c_ε`.
* **R3 (§1).** Say that the 1-mod-4 lift pins the relative matrix to the negative M, so "opposite signed lift" refers
  to the character-cover sheet and not to −M. Otherwise THREE §8's negativity looks unjustified. Also state why an empty
  L is impossible.
* **R4 (§2).** Write out the projected-portal criteria (f and normalized g: lower-left for O, lower-right for E), the
  E-start transport `(SWS⁻¹)₁₁=W₂₂`, the reason `gcd(s,d)=1` (`s<p`), and the explicit margin `(p/d)(1−1/(4d))`.
* **R5 (§2–§3, reversed copies).** Replace "taking the star of the path for a reversed copy" with the whole-return star
  argument from §2 above.
* **R6 (§0 Review/Triage).** Point Review to this file. Use a standard class: `NULL` (supply lemma; WAVES only).

## 5. Recommended (optional)

* **Notation.** Several symbols clash:
  * `B_i` (loops) against the letter B;
  * `L` (loop) against CONTROL's `L` and THREE's letter length;
  * `D` (connector) against `D=diag(p,1)`;
  * `Q_i` against the quadrangle Q;
  * `j` (winding);
  * equation (1) against SWITCH (1) and CONTROL (1).

  Suggested: `Λ_l`, `Ω`, `C,C′`, `Π_i/Σ_i`.
* **§0 Result.** "the symmetric choices can all use one negative Fricke midpoint" understates the result: *all*
  `H_iH_k*` pass through the same M.
* **§4.** Echo CONTROL review F2: with full pools the CORNERS tests are the classical divisor criterion, so SYNC adds no
  constraint toward them. Any leverage must come from minimality, which this construction explicitly lacks.

## 6. Labels, scope, falsifiers

* **Label.** PROVED rel. the cited inputs (after R1) is appropriate. The result is ineffective and has no onset.
* **Scope.** "First return" means no internal O visit; E is visited, and the construction is not minimal. The note says
  both correctly.
* **Screens.** F1–F4 are adequate. F3 is right that primality enters both the `gcd(s,d)` step and the transport.
* **Falsifier.** A protected run carrying a projected O would break §2. It is excluded exactly by the congruence above;
  my numerical sweep found no violation, as expected.
