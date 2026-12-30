# REVIEW_COST_OPUSE — hostile cross-lab review (Claude Opus) of z133 COST at `63c7803ed`

Target: `notes/z133/COST.md` at `63c7803ed`, the delta `6d0b1c0ce..63c7803ed` (only COST.md changed: §0 Label/Scope
edits plus the new §6 paragraphs "Cost of selecting the last correction"). No scripts or data in the delta.
Reviewer: Claude Opus (author lab: Astra/GPT). Read-only on the lane's work.

**Verdict: ACCEPT-WITH-FIXES** (minor, form and self-containedness; no mathematical error found in the delta).
No CLAIMED proof or disproof of ES; nothing here bears on ES directly. Triage NULL is acceptable; see §4.

## 1. Coverage

Checked line by line by hand:
* §0 Label/Scope edits in the delta.
* §6 new paragraphs: (a) the population and multiplicity claim, (b) the exclusions `k₂<p^.45`,
  `ω(k₂)>⌊L^.75⌋/2`, (c) the Type II payment exclusion via Elsholtz–Tao (ET) Prop. 1.7, (d) the `pA` aside,
  (e) the Type I argument (both the `c≥p^.2` and `c<p^.2` cases), and (f) all size comparisons against §5's count.
* Against SCALE §5 (`notes/z131/SCALE.md` at `63c7803ed`) for the `g a²`, `a≤3`, `c≤k₂/4`, credit `b(c,V)`,
  debt `c/(c,V)` conventions, and against SIGN §1 for the lift/debt dictionary.

Toy replay (reviewer-side, `mktemp -d`, `uv --with sympy`, `ulimit -v 2000000`, `timeout 45`, one process,
first 60 primes `p≡1 mod 4` in `[10⁴,3·10⁴)`, `b∈{6,12,…,54}`, `k₂=(−p mod 4b)>3`): all exact algebra in (c),(e).
* 3,858 debt-1 Type II lifts (`x=Guv`, `k|p+4Gu²`): every one has `k|u+v` and satisfies
  `4/p = 1/x + 1/(pmGv) + 1/(pmGu)` with `m=(u+v)/k` (exact rationals), i.e. is an ET Type II triple with
  p-free denominator `x₂`.
* Every Type I lift with `G|b`, `u=(b/G)c`: `k|G+4b²c²`; 233 paid ones (`c|V`): every one has `k|p²+4Gv²`;
  57 pairs of paid ones: every pair has `k|G₁c₂²−G₂c₁²`.
* The size-forcing steps are asymptotic and cannot be tested at toy size.

**Not checked:** (CM)/(3) and §§1–5 themselves (taken as given, unchanged in the delta except §0 wording); §§7–8
(unchanged); the statement numbering and exponent of ET Prop. 1.7 against the paper itself (checked only against
consistent repository usage: `f_II(p)≪p^{2/5+o(1)}` for p dividing exactly two denominators, e.g. `PARITY_AUDIT.md`
header, `DEPTH_ASPECT.md` Thm 3.1, `FRONTIER.md:495`); priority.

## 2. Line-by-line check of the delta

**(a) Multiplicity.** For Type II (resp. I) the correction g must satisfy `(g/ℓ)=(−p/ℓ)` (resp. `(−1/ℓ)`) at every
prime `ℓ|k₂`; `k₂` is odd and coprime to P, so prime powers impose nothing more. With full sign rank (COST §5) the
fibre of the F₂-linear sign map `{g|P}→F₂^{ω(k₂)}` has size `2^{n−ω(k₂)}≥2^{n/2}`, `n=⌊L^.75⌋`. Correct; gives
`exp(Ω(L^.75))` for each type. The `a≤3` Dirichlet step and `G=g a²|9P|B|b` hold since COST §3 fixes `B≡0 mod 9P`.

**(b) Exclusions.** `k₂<p^.45`: at most `p^{.45}/P` levels in the progression, `τ(x₂)=p^{o(1)}` b each — negligible
(not written; F2). `ω(k₂)>n/2`: `#≤2^{−n/2}∑τ(k₂)` and the AP divisor sum is `≪(X/P)L+√X`; the ratio
`2^{−n/2}L^{O(1)}exp(O(wL^.65))→0` against §5's `(X/P)exp(−O(wL^.65))` levels. Correct (the block argument of
(6) is overkill but valid). Retained b `= p^{1/2−o(1)}` since `log P=O(wL^.75)`. ✓

**(c) Type II exclusion — the key new claim, correct.** A paid II lift (debt 1) means `u|x/G`, so `x=Guv`; then
`p≡4Guv mod k` gives `4Gu(u+v)≡0`, and `(x,k)=(x,p)=1` gives `k|u+v`, hence the ET Type II triple above
(replayed). The p-free denominator is `x₂`, which is divisible by b; the triple fixes `x₂`, which leaves `τ(x₂)` b.
So at most `p^{2/5+o(1)}` b, a power below `p^{1/2−o(1)}`. Note the hypothesis "credit divisible by b" is
**unused**: the argument removes every b whose `x₂` carries **any** paid Type II triple (F3).

**(d) `pA` aside.** `p∤4A−1=(p+b²)/q` since `0<b<p`, `q≠p`. A triple containing `pA` cannot have three p-multiples
(`4=1/A+1/y'+1/z'≤3` is impossible), and has at least two (the reduced `(4A−1)/(pA)` keeps p), so it is ET Type II;
`B²=qA−N` recovers b. Correct, but its relevance (which middle-level payment it rules out) is not said (F5).

**(e) Type I.** With `x=bcv`, `4G v²(1+4b²c²/G)≡4Gv²+p²`, so `k₂|p²+4Gv²` ✓ (replayed). For `c≥p^.2`:
`V≤p/(4X)(1+o(1))=p^{1/2+o(1)}`, so `v≤p^{.3+o(1)}`; G ranges over `≤9·2^n=p^{o(1)}` values; the nonzero
`p²+4Gv²` has `p^{o(1)}` divisors `k₂`, each with `τ(x₂)` b: `≤p^{.3+o(1)}` b removed ✓. For `c<p^.2`:
`k₂|G+4b²c²` (multiply by `G|b`) ✓; for two payments `|G₁c₂²−G₂c₁²|<9P·p^{.4}=p^{.4+o(1)}<p^{.45}≤k₂`, so
equality, so equal squarefree parts `g₁=g₂` ✓. So on retained b, **at most one** g pays, over both types. The
statement correctly limits itself to the SCALE construction (`G=g a²`, `a≤3`) and does not exclude that one g.

**(f) Totals.** All removals `p^{.45+o(1)}`, `p^{2/5+o(1)}`, `p^{.3+o(1)}` and the ω-tail are `o(p^{1/2−o(1)})`. ✓

## 3. Required fixes (minor) by location

* **F1 §0 Result/Scope.** The delta's main new statement is not in §0. Add one sentence: on SCALE's last bank, all
  paid Type II lifts at `k₂` are confined to `p^{2/5+o(1)}` b (ET Prop. 1.7), and of the `exp(Ω(L^.75))` constructed
  sign corrections at most one can pay in Type I; whether it does is not decided. Scope: "no payment, and no
  exclusion of the remaining correction".
* **F2 §6 "Indeed exclude…".** State the cost of `k₂<p^.45` (`≤p^{.45+o(1)}` b) and the explicit inequalities used:
  `V≤p^{1/2+o(1)}`, `G≤9P=p^{o(1)}`, `9P p^{.4}<p^{.45}`.
* **F3 §6 Type II sentence.** Drop or explain "with credit divisible by b" (unused), and spell out the one-line
  dictionary `x=Guv`, `k|u+v`, triple `(x,pmGv,pmGu)`, so that the reader sees the campaign's `T=p` lift is ET's
  Type II (p divides exactly two denominators) — the whole exclusion rests on the 2/5 (not 3/5) exponent.
* **F4 §6 last sentence.** "The difficulty at this p is precisely selecting the possible exception, or escaping the
  prescribed lift" is an interpretation; label it Assessment (other Type I lifts outside the `g a²` family are not
  addressed).
* **F5 §6 `pA` aside.** Say which payment this excludes (paid triples through the middle data) and note the
  three-multiple impossibility explicitly; or drop it.

## 4. Triage and challenge

Substance: the Type II exclusion is a soft global count (ET's pointwise `p^{2/5}` against any family of
`p^{1/2−o(1)}` distinct direct denominators), not specific to the CM construction; the Type I uniqueness is a clean
two-congruence size argument. Together they say SCALE's last-step bank cannot be paid by "some correction among many":
the method must locate one exceptional g or leave the lift family. This is a scoped no-go for the selection step.
Triage NULL is acceptable; if the orchestrator records it, it is a **BARRIER-SCOPED** one-liner merged into the
existing SCALE/COST last-level line of FRONTIER §6 (same root cause: rank supplies no tied divisor `c|V`).
STATUS delta none — agreed. Labels: CONDITIONAL on (CM) for the population (inherits §5), plus ET Prop. 1.7 as now
stated in §0; correct.
