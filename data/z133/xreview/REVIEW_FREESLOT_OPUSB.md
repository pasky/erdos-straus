# Hostile cross-lab review B: `notes/z133/FREESLOT.md` §4 at `b1e4c34df`

Reviewer: Claude Opus (Pi side agent z133-rfreeslotb), independent of the Astra author.

Object: `git show b1e4c34df:notes/z133/FREESLOT.md`. `git diff aa71c0fd3..b1e4c34df` touches only this note: §0 Result and
Label, and the new §4 ("Either complementary label of a Type II payment"). There are no scripts or data. §§1–3 are
unchanged and were reviewed in `data/z133/xreview/REVIEW_FREESLOT_OPUS.md` (commit 363460305, ACCEPT-WITH-FIXES).
This review covers §4 and its interface with §§0–2.

## Verdict

**ACCEPT-WITH-FIXES.** I checked §4 line by line and found no mathematical error and no proof gap that changes a claim.
Every congruence, coprimality, zero-case and elimination step holds by hand, and all of them pass an exhaustive toy
replay (§3 below). The fixes are about wording and scope:
* the "first/initial reduction" citations point to the wrong step;
* one Δ≠0 is unjustified;
* the new §0 sentence and the §4 "In particular" sentence omit §2's ranges.

The earlier review's fixes F1, F2 and F4–F8 are still unapplied at `b1e4c34df`; only F3 (Dirichlet in the Label) was
done. They carry over.

Triage: **BARRIER-SCOPED**, unchanged. This is one FRONTIER §6 line, merged with the MICRO §5 / ET tied-test line, and
§4 widens it from the direct label to all three labels. STATUS delta: none. There is no CLAIMED proof and no major flaw.

## 1. What §4 claims, read exactly

Setting: a Type II direct lift, `k≡3 (4)`, `x=(p+k)/4=Gav`, `kc=v+ah²`, credit `Ga` with `b|Ga`.
The ranges are §2's:
* `L^1000≤X≤P^.06` and `X<b≤2X`;
* `g,h≤X^.005`;
* outside `O(PX^{-.05})` primes `p∈(P,2P]`.

Then:
1. If `(4Gac−1, M)≥√X`, then (5) holds, for every debt h in the range.
2. If h=1 and g is squarefree, then `(4Gvc−1, M)<√X`.

The labels are the two cofactors of k: `k(4Gac−1)=p+4Ga²h²` and `k(4Gvc−1)=p+4Gv²` (h=1). Both identities are verified.
So with §2 this covers all three labels of a II payment. The "static labels" in the task are these cofactor labels.

## 2. Line-by-line audit of the §4 proof

**z-reduction.** Write `z=(a,v)` and replace `(G,a,v,c)` by `(Gz²,a/z,v/z,c/z)`.
* `z|c`: z divides `kc=v+ah²`, and `(k,x)=1`. ✓
* The reduction preserves x, both labels, `Ga²h²`, h and `(v,h)=1`. ✓
* It multiplies the credit by z, so `b|Ga` survives. ✓
* Conclusion (5) depends only on `Ga²h²`, k and b, so it is invariant. ✓

**Rows.**
* `d+e=kc` ✓, `(d,e)=1` ✓, `x=Gde/H₀` ✓, `kn₀=p+4Gd²/H₀` ✓.
* `(d,e)=1` in row one needs `(v,h)=1`, as stated.

**Coprimality.**
* Row one: j is prime to `2Gac`, hence to b (because `b|Ga`) and to g (because `r|g, r|M ⇒ r|b`).
* Row one, h: `pc+ah²=n₀v` ✓, so a common prime of j and h would divide pc, and `p∤M` because `b<p`. ✓
* Row two: a prime of j dividing b must divide 4gp, hence g. For squarefree g it has `v_r(M)=1`, so removing these
  primes costs at most `g≤X^.005`, which gives `j≥X^.495`. ✓

**(8).** All three dividends follow from `p≡−4Gd²/H₀` and `4Gdc≡H₀ (mod j)`. Checked by hand and in the replay.

**Zero first dividend, row one.** It gives `b²=16gGa²h²`. Together with `Ga=bs` this gives `b=16gsah²`, so `16g|b`.
Then `N=p+4Ga²h²`, so `k|N`, and `N/k=4Gac−1≡−1 (4b)`. So this case is exactly (5); it does not need g squarefree. ✓

**Zero first dividend, row two.**
* For squarefree g, `b²=16gGv²` forces `G=gw²` and `b=4gwv`.
* `b|Ga` and `(a,v)=1` give `v|w`, hence `w²≥b/(4g)`, so `w≥X^.49` for large X.
* The count `∑_w P L/(gw²)` and the Cauchy step with `∑τ(a+v)²≪PL^7` give `PL⁴X^{−.245}`. ✓
* `τ²≤τ₄` holds since `(a+1)²≤C(a+3,3)` ⇔ `a≤a²`. ✓
* b is determined by `(w,v)`, so there is no sum over b. ✓

**Convention.**
* Large-prime branch: `O(L)` primes divide the nonzero Δ, with proportion `≤2(1/q+1/W)≤L/Y`. W≫X^.49 handles the
  rounding even when `q>W`. ✓
* Smooth branch: `q∈[Y,Y²]` exists because `j≥X^.495>Y`.
* Rounding when `q>W` (possible in the large-e charts, where `W≍√X`): the free proportion is
  `2^{ω}(1/q+1/W)≤2^{ω}(1/Y+1/W)`. It is fine, but only implicit in the note.
* Root counts: for `y²≡T (r^i)`, r odd, there are `r^{⌊i/2⌋}` roots if `T≡0` and `≤2r^t` if `v_r(T)=2t<i`. Unit
  cubics have `≤3` roots. Verified exhaustively (§3).
* The Euler product `∑6^{ω}s(q)/q≪L^{12}` holds, since the prime and prime-square terms each contribute `6/r`. ✓
* The CRT factor `1/b₁` needs `(b₁,j)=1` ✓ and `W≥X³≥b₁X` ✓.

**Both d,e small (`≤X^6`).**
* `u≫P/X^{13}≫X` needs `X<P^{1/14}`, which holds with `.06`.
* `c|d+e` gives `X^{o(1)}` choices of c.
* `Δ=b²c−4gd` has size `X^{O(1)}`.
* Zero case: `(c,d)=1` holds in both rows. In row one, `r|c,r|a⇒r|v`, and `r|c,r|h⇒r|v`, contradicting `(v,h)=1`. In
  row two, `r|c,r|v⇒r|a`.
* So the zero case gives `c|4g`, and fixes `t≫X^{.98}` (row one) or `v≫X^{1.99}` (row two). ✓

**Large d.**
* Box product `≍b₁H₀P` (row one); row two counts `t=e/b₁`. ✓
* `(c,b₁)=(k,b₁)=1`, so `kc≡e (b₁)` is a single class. ✓
* Free k: `Δ=Gb²c²−gH₀`, linear in u with a unit coefficient, and a unit square in c. ✓ **The note gives no reason for
  Δ≠0** (it holds because `Gb²c²≥b²>X²>gH₀`). **Fix R3.**
* Free c: the elimination to `Δ=H₀(4gk−b²)²−16Gb²ge²` is verified. If Δ=0 then `b|h(4gk−b²)`, so `b|4gkh`. This is
  impossible because `(b,k)=1` and `4gh<b`. ✓
* e (row one) and a (row two) need not be units at j. The translated-square bound covers k and e, and the
  `∑_{e∼E}(e²,q)≤2Eτ(q)s(q)` device covers the non-unit coefficient of u. The bound `#{e∈[E,2E): s*|e}≤2E/s*` holds
  also for `s*>E`, so it is correct. Verified numerically (§3).

**Large e, row one.**
* Both conditions are verified.
* Free `b₂` gives `Δ=64gb₁u²t³h²c−1≠0`. ✓
* Free `b₁` with `Δ=b₂−16gut²h²`: the note calls it "nonzero by the initial reduction". **That is the wrong reason.**
  Δ=0 is exactly the row-one zero-dividend case, i.e. the (5) conclusion itself, which is excluded from the count
  because it is the claimed alternative. The z-reduction does not exclude it. The logic is fine, but the citation is
  wrong. **Fix R1.**

**Large e, row two.**
* `Δ=b²−16gGv²≠0` "by the first reduction" means the sparse w-case, not the z-reduction.
* The last paragraph's "adding the cost of the first reduction" also means the sparse case: the z-reduction costs
  nothing.
* Meanwhile "(b₁,vc)=1 by reduction" in the same paragraph does mean the z-reduction. The same word names two steps.
  **Fix R1.**
* Free `b₁`: the label 4b₂uvc−1 serves as Δ, with a unit square-root test for b₁ ✓.
* Free `b₂`: `Δ=b₁²−64gu²v³c` ✓.
* Its zero case: `(b₁,v)=(b₁,c)=1` force `v=c=1`, hence `g=1` and `b₁=8u`, so `k=a+1≡1 (4)`, a contradiction. ✓
* The k-last `1/b₁` saving: k scale `≫X³≥b₁X`. ✓

**Cost.**
* Per (g,h): `PH₀L^{19}X^{−.49+o(1)}`, plus `PL⁴X^{−.245}` for the sparse case.
* Summed over `g,h≤X^.005` this is `≤PX^{−.2}`, within `O(PX^{−.05})`. ✓

**Case coverage.** The cases are both ≤X⁶; d≥e; e>d in row one; e>d in row two. They are exhaustive. Every chart
determines p (`p=4x−k`). ✓

**Dependencies.** §4 is self-contained apart from the definition of (5) and §2's ranges. Its external inputs are the
divisor bound, CRT, Mertens (the `L^{12}` Euler product) and the `τ₄` mean. It does **not** use §2's Hölder/(7) or
CHARGE. The "both slots change from (2)" deduction uses §2's remark that the second denominator is `p(n₀+1)/4`, so
`n₀≠m`. ✓

**Interpretation check.** If both orientations pay b and (5) holds (h=1), then in the swapped orientation (5) is
exactly the row-two zero case. So such p fall in the sparse exceptional set. This is consistent: there is no
contradiction between bullets 1 and 2. It is worth one sentence in the note (optional).

## 3. Independent replays

Setup for all replays:
* scratch `mktemp -d` (`/tmp/tmp.uQW3gRFEyz`), not committed;
* `uv run --offline --no-project python`, `ulimit -v 2000000`, one process.

**Replay 1: §4 algebra, exhaustive in a box (6.5 s).**
* Scope: every prime `p≡1 (4)`, `p<5000`; every `k≡3 (4)<p`; every ordered factorization `x=Gav`; `h∈{1,2,3}` with
  `(v,h)=1` and `k|p+4Ga²h²`. That gives **27,986 lifts**, of which **3,806** needed the z-reduction.
* Tests: every divisor `b>1` of the original credit and `g≤6`, giving **1,030,926** row-one tests and **322,255**
  row-two tests (row two with h=1 and squarefree g).

Asserted, all passing:
* the label identities;
* invariance under the z-reduction;
* `z|c`, `(c,b₁)=(k,b₁)=1`;
* row-one `(j,2Gacbgh)=1`;
* row-two g-prime removal (`v_r(M)=1`) and `(j,2Gvcbg)=1`;
* all three dividends of (8) in both rows;
* every chart congruence: the large-e row-one pair and the eliminated Δ; the row-two pair and `b₁²−64gu²v³c`; the
  free-c elimination `H₀(4gk−b²)²−16Gb²ge²` and `(4gk−b²)c≡4ge`;
* the `kc≡e (b₁)` classes;
* row-one zero case (**247** instances) ⇒ the full (5), including `N/k≡−1 (4b)`;
* row-two zero case (**707**) ⇒ `G=gw²`, `b=4gwv`, `v|w`;
* `Δ_c≠0` whenever `b>4gh`;
* `b₁²≠64gu²v³c` always;
* both-small zero case (**7,242**) ⇒ `c|4g`.

**Replay 2: counting lemmas (<2 s).**
* Square roots modulo `3^≤7, 5^≤5, 7^≤4, 11^≤3, 13^≤3`: all targets have `≤2r^{⌊i/2⌋}` roots, and exactly
  `r^{⌊i/2⌋}` at 0.
* Unit cubes modulo `3^≤6, 7^≤3, 13^≤2`: `≤3` roots.
* `∑_{e∈[E,2E)}(e²,q)≤2Eτ(q)s(q)` for all odd `q<1200` and nine values of E up to 200. The maximum ratio is 0.745.

**Not checked:**
* the asymptotic exceptional-set bounds numerically (they are infeasible at any testable scale: the range needs
  log p ≳ 2·10⁵, see the earlier review's F4);
* the box and rounding bookkeeping beyond hand-checking;
* §§1–3 again (covered by the earlier review);
* CHARGE §3;
* priority and literature.

## 4. Debate and challenges

* *Is §4 just §2 with k and n₀ swapped?* No. The level n₀ need not be `<p`, and `(p+n₀)/4` need not carry the factor
  Ga, so §2 does not apply to n₀ directly. The new charts (both small / large d / large e) are genuinely needed. The
  added content is modest but real: the method-scoped no-go now covers **all three** labels of a II payment.
* *Does it move ES?* No. Like §2, it bounds only the exceptional set at almost all p for large-overlap receivers. Small
  overlap, debts above `X^.005`, `g>X^.005`, Type I inverse labels and fixed p are untouched (the note says the Type I
  part). It is a barrier against one receiver strategy, with no supply.
* *Thresholds.* The new exponents (`X^.495`, `Y=X^.49`, `X⁶`, `X³`, `P/X^{13}≫X`) are mutually consistent. The binding
  constraint is `X<P^{1/14}`. So the range could be widened to `X≤P^.065`, which would close the earlier F2 gap
  `b∈(2P^.06,p^.061]`, if §2 tolerates it. I found no use of `.06` in §2 beyond such size conditions (optional).

## 5. Required fixes (by location)

* **R1** (§4, Large e row one and row two, and the final paragraph): reserve "reduction" for `z=(a,v)`.
  * Row one: say that `Δ=b₂−16gut²h²=0` is the (5) case, which is the conclusion and is not counted.
  * Row two: say that `b²−16gGv²≠0` because its zero case is the sparse w-case.
  * Final paragraph: "cost of the first reduction" → "cost of the sparse case".
* **R2** (§0 Result, the new sentence, and §4 "In particular …"): state the scope:
  * outside `O(PX^{−.05})` primes;
  * `L^{1000}≤X≤P^.06`, `b∈(X,2X]`, `g,h≤X^.005`, overlap ≥√X;
  * the third-label claim needs `h=1` and squarefree g.

  Also note that arrivals (2) with `g>b^.005`, with `b<L^{1000}`, or with `b>2P^.06` are not covered. This is the
  earlier F2, now repeated by §4.
* **R3** (§4 Large d, free k): add "≠0 since `Gb²c²≥b²>X²>gH₀`".
* **R4** (§4 Large d, "If both are small"): name them, k and e (or t).
* **R5** (§0): update the Review line to cite both reviews. Apply the carried-over F1 (ET containment), F2, F4, F5, F6,
  F7 (Result as one sentence) and F8 from `REVIEW_FREESLOT_OPUS.md`.

Optional:
* one sentence on rounding when `q>W` in the convention;
* the swapped-orientation remark of §2 above;
* widening X to `P^.065`.
