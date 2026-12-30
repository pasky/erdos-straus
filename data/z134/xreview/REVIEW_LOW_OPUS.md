# Hostile cross-lab review: z134 LOW (`notes/z134/LOW.md` at `1c2c6646e`)

Reviewer: Opus (Claude), independent of the Astra author. Pin: `1c2c6646e`; diff `2585d112f..1c2c6646e` touches only
`notes/z134/LOW.md` (209 lines; no scripts or data in the lane commit).

**Verdict: ACCEPT-WITH-FIXES.** Not a CLAIMED proof of ES, and it does not claim to be one. At the constructed primes the
global minimum is H=1, because ★ gives an X:II debt-one lift at label u+B, which is far above T. The scope says this
honestly. I found one written proof gap, in §4 (Y, e=2). It can be repaired in a few lines with the note's own mod-4g
trick. Everything else I checked holds as written, up to form issues. Triage **METHOD-CX** agreed (FRONTIER §6, one line,
merged with the BYPASS/FALL/DASH root cause "prefix or local data do not force a drop"). STATUS delta none agreed.

## 1. What was checked, and how

| part | depth | outcome |
|---|---|---|
| §1 rows, S→X conversion `k=(p+4Ga²h²)/q`, `c=b` | line by line, by hand | correct (check `kb=v+ah²`) |
| §1 identity (2), `p∤k`, `k≡3 mod 4`, `p∤G` in both types | by hand and replay | correct |
| §1 simultaneous character consequence (both bullets, root reduction to `0<h≤B−1`, the 4\|F case giving `bc≡3 mod 4`) | by hand and replay | correct, given `B≤J≤√p` |
| §3 the atom table (9 X/Y rows, S, (2) I/II), the elimination derivations, automatic coprimalities `(q,2Uh)=1`, `(h,q)=1` for true splittings | by hand | correct; the rows match FALL §1's seven periods (I1=X:I r1, I2=X:I r0, I3=X:I r2, I4=Y r0, II1=X:II r0, II2=S, II3=X:II r1) plus the three extra rows (X:II r2, Y r1, Y r2) |
| §3 square safety, all 12 atom families | by hand (Jacobi and reciprocity) and replay | correct |
| §4 pin progression: reducedness, `E≡1 mod j g^30`, `R∤f+1`, `(g/f)=1`, negative pinned digit, Linnik window | by hand | correct |
| §4 rigidity (4), every case | line by line | **one gap** (F1 below); all other cases correct |
| §4 planted levels: integrality, `(j,V)=1`, CHARGE §3 lock with `g=g₀s²`, `U=sj`, `D=s`, `W=j`; the S minimum at f | by hand (CHARGE §3 read at source) | correct |
| §4 illustration | full replay | matches exactly |
| §5 derivation of (5); count of pin products; first-moment tail for pin atoms with B₀-smooth residual period | by hand | correct |
| §5.1 moment (6) | careful-sketch level: root counts per row, the Landreau-type block bound, Rankin tail, power-mean bookkeeping | plausible; no line-level reproof of every row's root count |
| §5.2 distortion potential: AM–GM step, lcm local sums, `(8w)^a≤1`, Markov discard, pins measured on remaining lifts, deterministic first digits at pins above q, the exponent check `aσ/(1+σ)>4` | by hand | correct |
| §5.3 greedy covering: the r² exclusion, ≥(r−1)/5 available classes, large-sieve bad-r bound `O((D+Z/B)/|S|)=o(1)`, disjoint covering, fraction ≥⅛log(1+σ) (the stated 1/16 is weaker), the Y/X/S lifts and their sign identities | by hand | correct |
| §6 return to primes: finite valuations, precision mod `4Dq` and `4bcD`, support transfer for X/Y/(2) (including the complement cases giving X r0 of period 4ab and Y r0 of period 4ac), ★ via `p≡−u mod r`, Dickson admissibility (units ≤W and at r, slopes, form count < W) | by hand | correct |
| Labels, scope, F1–F4 screens, Dickson boundary | read against the text | mostly correct; fixes F2–F4 |

**Replays** (each script under 45 s and under 2 GB, one process, scratch directory `/tmp/lowrev.oL9wL8`; the scripts were not committed):
* *§4 illustration.* p=5409103561 is prime by trial division to √p, and it is 1 mod 840.
  * Pins (19,1,3) and (83,3,2) satisfy `p≡−R mod f`.
  * The two `(k,x)` are (284689663, 1423448306) and (65169923, 1368568371), with `k≡3 mod 4`.
  * The only X hits with h≤j over both types are (3,1,1423448306,1) and (2,1,456189457,1); the second credit is 3.
  * The only S hits are (3,1,5) and (2,1,7).
  * X at 83 pays (1161∣X, 83∣1162).
* *§3 square safety.* 59,920 atoms over all 12 families with small parameters (q≤47, factors≤12, h≤5; S with G,a,b≤7; (2) with bc small, M<200). I tested all 1,801,664 unit squares at the periods: **0 violations**.
* *§1.* At all primes `p≡1 mod 8` below 3000 and coprime b,c with `2≤bc≤12`, `bc≤√p`: I verified 7,208 instances of identity (2), with `k>0`, `k≡3 mod 4`, `kc=b+αah²` and `p∤k`. There were 1,418 cases where −1 lies in the span of p and the odd primes of F modulo squares mod 4B, and 469 cases of the 4∣F variant mod B. All 1,887 yield an actual (2) solution with `h≤B−1`, **0 failures**.
  * Control: if I drop the `B≤√p` restriction, five spurious "failures" appear at p=17. This confirms that the `J≤√p` hypothesis is necessary and correctly stated.

**Not checked:**
* the full row-by-row proof of (6), including constants;
* a reproof of CHARGE §3 (I relied on its five prior Opus reviews; I re-read the statement and the hypotheses (2));
* the Linnik exponent and any effective onset;
* the comparisons with FALL §§5–9, DASH, STAIR and BYPASS §1 beyond the FALL §1 period dictionary;
* priority;
* any numerical test at the asymptotic sizes (`g>j^100`, `f>g^30`; impossible by brute force).

## 2. Required fixes

**F1 (proof gap, §4, rigidity (4), "X,Y rows with no P", Y, e=2).** The note says "`u,v=O(CR)` by `t≥RD`, `q≥f/R`". That
gives `v=O(CR)`, but **not** u. In the subcase `v=0` (so `t=RD`), the bound obtained is only `u≤Cf/D`. The size argument for
`f | RDu+v` then fails, since `RDu` can reach `RCf`.

*Repair:*
* If `v≥1`, then `t≥f`, hence `q≤(Cf²+D)/f`, and `u≤Rq/f=O(CR)` as claimed.
* If `v=0`, the identity `(1+fu)(RD+fv)=R(Cf²+D)` gives `Du=Cf`. With `u≡1` and `f≡−1 mod 4g` (from (3)) this forces
  `4g | C+D`, impossible since `0<C+D≤8d²j²<4g`.

The repair is the same device as the note's e=1 Y case, so the theorem stands. The text must be amended.

**F2 (form; ★ undefined, §2 and §6).** "★" is used in §2 and F4 but never defined in the note. §6 imposes `p=4uBC−u−B`
without naming it. Write it out, cite FRONTIER §2.1, and add one sentence: it is the X:II lift with `h=1` at label
`k=u+B>T` (with `G=C, a=u, b=B, c=1`). So H=1 at every constructed p, and §1's hypothesis `H≥J≥2` never holds there.
This makes the method-counterexample reading unmistakable.

**F3 (scope sharpening, §0 Result and §2(c)).** "Conversely one can prescribe an exact floor J≥2 on arbitrarily long
prefixes…" should state the unconditional and Dickson parts separately:
* Unconditionally (b)+(c) give:
  * exact floor J on the **S** prefix through T (S atoms have period q≤T);
  * avoidance of all §3 atoms of period ≤T;
  * the support-restricted X/Y/(2) floor.
* Only the full X/Y/(2) prefix floor is Dickson-conditional.
* The coexistence of the §1 character conditions is likewise shown only under Dickson. "Conversely" should not suggest
  an unconditional converse to §1.

The note already says most of this in (c) and at the end of §1. The §0 sentence should not be readable more broadly.

**F4 (label inputs, §0 Label).**
* Add the inline-proved tools: the additive large sieve, Rankin's trick, the Landreau-type divisor block bound,
  Cauchy–Schwarz/power mean, CRT and Hensel.
* §5.1 is a compressed sketch, not line-level: either say "careful sketch" for (6), or expand the per-row root counts.
  This matters because the whole §5.2 budget rests on (6) being uniform in the number, sizes and order of the pins.

## 3. Recommended (non-blocking)

* §4, X rows with P, case f∣4U: say explicitly that `q≠R` because `q≡3`, `R≡0 mod 4`. In (2)-I say `M=Rh²>d` and
  `b=Rc>d` are excluded by size.
* Notation collisions. Rename at least the following:
  * the distortion exponent `a` (also a factor);
  * the dyad scale `X` in §5.1 (also `(p+q)/4`);
  * the dyad `H` in §5.3 (also the global minimum);
  * the triple use of B (as bc, as B₀, as `(p+u)/r`);
  * the triple use of D (as the W-part, as `B^{1+σ}`, as a constant in §4).
* §2(d) states 1/16, while §5.3 proves 1/8: harmless, but say "at least" or align the two.
* §2(a): "whole links" are numerical divisibilities between independently planted levels. All of them lie **outside**
  the T-prefix, and only their complementary S labels are inside it. The note says this; consider repeating it in §0
  Scope.
* For the orchestrator, give a proposed FRONTIER §6 line. Suggested text: "LOW (z134): exact unpaid minima on arbitrarily
  long whole-link chains to J, with an S-prefix floor J and simultaneous split activations, coexist with soluble p (★).
  So no bounded continuation of such data forces a drop (support-restricted unconditionally, full prefix under Dickson)."

## 4. Stress points examined and found sound

* **The infinite set of atoms.** It is handled correctly by splitting into three classes:
  * pin-free atoms with B₀-smooth period, by square safety;
  * pin atoms with B₀-smooth residual period, by the first moment, which tends to 0 as `g₁→∞` since (4) forces
    residual period `>g₁^{1/20}`;
  * all others, by the potential at their largest residual prime.
* **Order of quantifiers.** The pins are chosen before T, the profile is chosen once, and p is chosen last for each T.
* **The ★ congruence at r>W.** It touches no form at primes ≤W, and no form vanishes mod r (`|b−cu|<r`, `b≠cu` since
  `b≤T<u`).
* **Dickson admissibility.** The forms are units at all s≤W and at r. Every other prime exceeds the number of forms and
  divides no slope.
* **Square safety and the planted negative digit.** The pinned digit `−R` is a nonresidue at f, so the pins never collide
  with square safety. Signs through B₀ are forced positive; signs above B₀ are free except at the pins.

## 5. Bottom line

The note's sharpest assertions are:
* the §1 character obstruction (elementary);
* the exact unrestricted minima at the planted direct levels and at their S labels;
* the unconditional avoidance of every §3 atom of period ≤T at h<J, together with simultaneous activation of a positive
  proportion of labels in `(Z,2Z]`;
* the Dickson-conditional full prefix floor.

All survive review, after the F1 repair in §4. This is a correct METHOD-CX at the indicated scope. ES remains open.
