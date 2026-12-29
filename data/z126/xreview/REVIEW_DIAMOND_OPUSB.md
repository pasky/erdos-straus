# REVIEW — z126 DIAMOND at `0524054c3` (Opus 5.5, hostile cross-lab, reviewer B)

Object: `git show 0524054c3:notes/z126/DIAMOND.md`, `scripts/z126_diamond.{c,py}` (diff `c284767f2..0524054c3`).
Author lane: Astra. Reviewer: Claude Opus 5.5 (other lab). No edits to the work.

**Verdict: ACCEPT-WITH-FIXES.** No claimed proof of ES or a major flaw. One substantive scope error in §5
("free final refit"): the claim is false under the note's own wording. It is correct only for the narrower
list the note actually computes (R1). The remaining fixes concern form and labels.
**Triage:** METHOD-CX / NULL as proposed. STATUS delta none (agreed). At most one FRONTIER §6 line, merged with
the TILT/MIN trap line.

## 1. Coverage

| item | how checked | result |
|---|---|---|
| §1 strict Monge law | proof line by line; numeric check on the §5 rectangle | correct. Minimum `q+q′−a−c` is `L=2630` there |
| §1 global flip law, layer minimality, tie independence | line by line (`D` monotone in both indices via line convexity and Monge; layer differences equal `D` on the previous layer) | correct |
| §2 action identity | algebra (`S(1,b₁)=b₁+(1+p)/b₁`, step rule); 300 random shuffles of the §5 rectangle all give exactly `31584` | correct |
| §2 exclusion (1) | `S(a,q)+S(q,c)=(1/a+1/c)(q+P/q)` rederived; admissibility via TILT §3; `b∈Q` | correct, for the length-tiebroken minimum-winding pair only, as scoped |
| §3 deletion test | proof checked: minor of the rank-two form is `−pU_hV_k` by the continuant identity, one-parameter `t`, valuation argument for `t`, interior determined by the determinant recursion | correct |
| §3 collapse (2) | numeric: brute-force closing positive rectangles at primes 13–101 (`(n,m)=(4,4)`, 13 primes; `(2,6)`, 6 primes; ≈640 interior cells). Compared (2) with the general §3 test in exact rationals; every pass rebuilt constructively (even digits, `det=−p`, corner 1, TILT closure) | 0 mismatches; 16 passing cells, all realized. Sample is small; sufficiency also checked by hand |
| §4 (3) fixed-product Type II | derived `(4Dac−1)(4Dbc−1)=1+4pDc²`, `J=Dc²`, `J/s ∣ lcm(v,t)`, converse with `c=s` (`s∣J/s`) | correct (classical) |
| §4 flat (4), winding-three alternatives | `(6,6)`: `A≡B≡7 (12)` makes a factor `≡5 (12)` sufficient, and conversely. `(2,10)`: bag argument in `(ℤ/20)^*=⟨3⟩×⟨11⟩` redone, including cross-bag products. `(4,8)` parity | correct |
| §4 examples 47881, 1790401 | factorizations, primality (trial division), `L` identities, the Type I tuple `(1,4354,13,921)`, `47∣8131=1+6Y`, the three complementary cells `(1,5),(3,3),(5,1)` miss | all verified |
| §5 input facts | `p` prime, `≡121 (840)`, `≡1 (8)`; `36p+1=47119·47563`, both prime `≡1 (3)`; `20p+1=3·415022407` (prime, `≡7 (20)`); `X,Y,L`; `⌈√(p+3)⌉=7891`, `2·7891+10=15792=` the pair's length; the winding-one witness `4·6·1054·2461·37=1054+2461+37p` | all verified |
| §5 replay | the note's exact command in `mktemp -d` (`ulimit -v 680000`): C took 12.6 s, Python 1.6 s, 325 tuples | output identical to the note |
| §5 ET enumerator completeness | C code reparametrised in `p`, compared with brute force over all `4/p=1/x+1/y+1/z` at **all 119 primes `p≡1 (4)` below 1600**; also checked injectivity | sets equal and no duplicates at all 119. The int64 and loop bounds (`Dac≤3p/4`, `a≤b` ⇒ `hi`, II bounds) were checked by hand |
| §5 one-turn length formula `(k+D/k)(a+b+c)` and "II list contains every non-base entry of every one-turn rectangle and both middle digits" | brute-force enumeration of all positive closing `2×2` rectangles (digits up to `2p`) at the 15 primes `p≡1 (4)` below 140 | set of lengths = formula set; minimum equal; 0 entries outside the II target set |
| §5 least one-turn length 17760 | independent recomputation from the validated tuple list | `(17760,1054,2461,37,6,2)` |
| §5 refit closure | code read line by line (scale set = TILT §2, exponents (4) including the ghost `p·j,p·i` at index −1, bridge tests are supersets of TILT (3)/(7), smaller mixed intermediate with all four `x,z` choices, depth-one arm with `x∈{1,p}`, exchange/reversal closure of the arm set). **Detection-power test:** the same `refits` run on non-trapped flat `(6,6)` pairs at 20341 and 20929 | at those primes it does report costs other than the input's own (e.g. 4056 vs 2736; 2688, 3216, 24444 vs 4608). So the uniform `31584` at 62253361 is not an artefact of a blind test |
| §5 source/target sets | independent rewrite (my code, not the lane's) | `1602 / 3965 / 0` reproduced **for the list as coded**. See R1 |

Not checked: §3's remark that the symmetric case "cannot pay at 3361"; the 4545 assertion in the F3 screen (its
source MIN is not in this commit, R4); SWITCH (1) / WINDSEMI (3) identifications inside §5's source and target
descriptions (the turn-ratio and gap-power inclusions taken as given); EISEN §10 realization; EXIT (11) beyond its
stated slope-argument derivation and the arithmetic match; priority. Necessity in §3 was checked only by hand. The
numeric sample tests (2) against the general test with `N=M=2` only.

## 2. Findings and required fixes

**R1 (substantive; §5 "Free final refit", item 1, and §0 "label-retention methods … fail").** The source list is
described as including "any horizontal, vertical **or mixed first difference** (`X−jL, Y−iL, −L`)". The value `−L`
is the mixed *second* difference. The natural mixed first difference is §1's own flip quantity
`D(i,j)=E(i+1,j)−E(i,j+1)=X−Y+(i−j)L`, and it is **not** in the coded source set. Adding the `D(i,j)` (with signs and
inverses, as for the other items) adds 44 residues and gives **2 intersections**:
* `−D(i,i)=Y−X=74` matches the target value 74 from 10 tuples. Among them: `2kc` for the least-length Type II
  tuple `(1054,2461,37,6)` with `k=1`; Type II `(37,1853,70,227)` (`2ka`) and `(17,37,2,24743)` (`2kb`); Type I
  `(37,533312,171,2460)`, `(37,85310230,1853,227)` and `(37,85310162,17,24743)` (`2ka`, `k=1`); and
  `(1853,4272425110,37,227)` (`2kc`);
* `1/74 ≡ 9253878` matches `2kb` for Type I `(37,533312,171,2460)` (`k=2460`), `(37,85310230,1853,227)`,
  `(37,85310162,17,24743)` and `(1,197,18,869019)` (`k=23487`).

Note that `74=2·(3964−3927)`, twice the difference of the two tapes' first powers. Fix: replace "mixed first
difference" by "mixed second difference `−L`". Scope the sentence "the entire rectangle is unusable for the
indicated one-coordinate rule" to the listed set. State that the opposing-label differences `D(i,j)` do match,
with the hits above. In §0, qualify "the label-retention methods below fail jointly" accordingly. Whether the
match is structural or coincidental is open. It is worth one sentence, since it is the least-length one-turn
word's middle power.

**R2 (label, §0).** §5 is an exact finite computation. By AGENTS.md §3 its label should be **CERTIFIED**
(engine: lane C + Python, one lane), not EVIDENCE. This review supplies a partial independent replay: an
independent source/target rewrite, brute-force validation of the enumerator at 119 small primes and of the
one-turn formula at 15, and a detection-power test of `refits`. It is not an independent reimplementation of
`refits`. Record exactly that coverage. "No independent review yet" should then cite this file.

**R3 (§1 wording).** "for *each* horizontal index i there is exactly one pair of consecutive **rows** across which
its slope changes sign". The sign change of `h_j` is in `j`, so it is between consecutive *columns*
`j,j+1`. Also, "horizontal" is used for the `i`-difference. Align the terminology with the "top edge/left edge"
picture, or drop it.

**R4 (form, F3 screen).** The link `[MIN](MIN.md)` dangles at `0524054c3`: `notes/z126/MIN.md` is on another
branch only. Either land MIN first or cite its commit. The 4545 claim was not reviewed here.

**R5 (§5 scope, minor).** The closure statement is correct for the move class as defined: twelve switches, at
most two reinserted steps, prefix and suffix arms taken as cells of the 7×7 rectangle, TILT §2 scales. Say
explicitly in §0 that refits preserve winding three by construction. Their failure therefore only concerns
whether they leave the pair (they never reach the winding-one words). It is not evidence about the same-product
test on *other* winding-three pairs. That is already implicit; one clause suffices.

**R6 (§5 replay, optional).** The "preliminary unpruned C version" is not in the tree. Either commit it or drop
the sentence. Consider adding the small-prime brute-force comparison as a self-test mode of `z126_diamond.c` (it is
a three-line `argv` change).

## 3. Debate points (no fix required)

* §2's (1) is a clean, correct restatement of TILT §3 costs through the exact action. Its strength is that it
  holds on *every* shuffle. Its weakness, honestly stated in §2/§6, is that it never forces a hit.
* §3's test is exact (necessary and sufficient). With (2) it is a genuinely nonlocal compression criterion. The
  flat-strip translation (`j∣A, i∣B` at complementary odd cells) makes clear why it is weaker than (3), and the
  1790401 example demonstrates the gap.
* §5 is an illustrative singleton, not a frequency or barrier claim; the note says so. The choice of 62253361
  (`(6,6)` corners prime and `≡1 (3)`, `20p+1=3·prime`) is engineered. That is fine for a METHOD-CX.

## 4. Replay notes

Scratch in `mktemp -d` (`/tmp/tmp.6hORegOUFI`), `ulimit -v ≤ 2 GB`, one process, each step under 120 s except
the small-prime brute force (under 300 s). Scripts are not committed, per the brief. The essential code is:
enumerator `p` from `argv`; a brute force over `x∈(p/4,3p/4]`, `y` with `2/y≥4/p−1/x`; a one-turn search over
`a₁,a₂,b₂` with `b₁` solved; collapse tests with exact `Fraction`s and valuation-chosen `t`; and an independent
source/target build with the optional `D(i,j)` augmentation.
