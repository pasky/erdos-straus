# REVIEW — z134 VEER (`notes/z134/VEER.md` at `2a3a645c8`), independent hostile cross-lab review (Opus)

Reviewed object: `git show 2a3a645c8:notes/z134/VEER.md` (198 lines). The range `2585d112f..2a3a645c8` (commits
`17376cade`, `2a3a645c8`) touches only this note. There are no scripts or data, so nothing could be replayed from the lane.
The reviewer's own replays are described in §C. They ran in `mktemp -d` scratch under `ulimit -v 2000000` and `timeout 45`,
with one process and <1 s each.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in §§1–6. Every identity and divisibility in the main line
was rechecked by hand, and the key ones were also replayed. The fixes concern the statement and form: one loose threshold
phrase, §6's headline being weaker than what is proved, undefined terminology, and the §5 numerical example. No CLAIMED
proof is made. ES is not addressed outside a prescribed-prime sufficient test. **Triage NULL is endorsed** (§E).

## A. Line-by-line check of the main deductions

**§1, payment before the path.**
* `p≡1 (8)`, `R≡3 (4)` ⇒ `4|p+R` and `4|pR+1`. Both N are integral, and conversely `R≡3 (4)` is necessary (§4's remark is correct).
* X: `1/(AUV)+1/(pAUt)+1/(pAVt) = (pt+U+V)/(pAUVt) = (p+R)/(pN) = 4/p` ✓.
  Y: `(pV+t+pU)/(pAUVt) = (pRt+t)/(pAUVt) = 4/p` ✓.
* X lift: `p+4AU² = 4AU(U+V)−R` (since `4AUV=4N=p+R`) ✓, so `R | p+4AU²`.
  Y lift: `R·4AUt = 4AU²+pR+1` ⇒ `k=(4AU²+1)/R`. Also `k<p ⇔ 4AU²+2<4AUV ⇐ U<V` ✓.
* In both rows `gcd(U, x/A)=U`, the credit is `AU=N/V` and the debt is 1 ✓. In Y, `x=AUt<p/2`, so `p∤t`, and `p∤N`, so the lift is Type I ✓.
* The orientation remark (Y cannot swap U,V) is correct and matters in §2: the A-case bound puts `r_nV`, not `r_nU`, under `W_n`.

**§2, theorem.**
* `W_{j+1}/W_j = r_{j+1}/(r_j,r_{j+1})` ✓. Both forms of (5) are equal, by telescoping `a_j−a_1` ✓.
* "Equals the lcm iff each prime power's occurrences form an interval" ⇔ each valuation sequence is unimodal ✓. The
  up-crossing count is correct.
* Units: `(N,R)=1` (X: `R<p`, p prime; Y: `(pR+1,R)=1`) ✓. `z_i²≡1` ✓.
* **A.** `P_J=V/U>1`. The numerator's valuation is `≤Σ(a_i−a_{i+1})_+ = w_n−a_n` and the denominator's is `≤ w_n−a_1`. So
  `UV|W_n` (only one side is positive at each prime) and `r_nV|W_n`. Then `UV|D|N` and `e r_n V | eW_n | D | N` ✓.
  The **terminal credit** `b=e r_n` is covered whatever J is, including when `n−1∉J` ✓.
* **B.** The rewrite `T = r_1 r_{j+1} ∏_{i<j,i∉J} r_{i+1}/r_i` checks out (using `∏_{i≤j} r_i/r_{i+1}=r_1/r_{j+1}`). It gives
  `T≤r_1r_{j+1}<r_1²<M` ✓.
  * Positive part `≤a_{j+1}+w_j`, from `T=r_{j+1}r_jP_{J∖j}` ✓.
  * Negative part `≤ Σ_{i<j}(a_i−a_{i+1})_+ − a_1 − a_{j+1} ≤ w_n−a_n` ✓ (with slack).
  * `L|W_jr_{j+1}` and `r_nB|W_n` ⇒ `eL|D`, `er_nB|D`, `LB|D` (coprime) ⇒ `UV | LBM | N` and `er_nV | er_nBM | N` ✓.
  * `T≠M`, since `2M≢0 (R)` ✓.
* **"s funded cuts suffice."** If A fails and B fails at every funded cut, the images of the s funded `z_j` in
  `H/⟨−1⟩` (dimension `s−1`) are each outside the span of *all* their predecessors. So they are independent, which is
  impossible ✓. Hence §0's "at most ω(R)−1 cuts survive" ✓.
* Coprime consecutive pair ⇒ funded, via `W_{j+1}=W_jr_{j+1} | W_n` ✓.
* Product budget ⇒ all cuts funded, since `W_jr_{j+1} | ∏_{i≤j+1}r_i` ✓.
* The square of `r_{j+1}` is not double-spent ✓. The exponent of `r_{j+1}` in T is `2−1=1`.

**§3, character alternative.**
* A fails ⇔ there is a functional killing `span{z_i}` with `−1↦1` ⇔ there is an odd 2-power-order character constant on the `r_i` ✓.
* B fails at j ⇔ `z_j ∉ span{z_{<j},−1}` ⇔ there is an even character, constant on `r_1..r_j`, that flips at `r_{j+1}` ✓.
* Extension: on the cyclic factor of order `2^a u`, the local −1 is `g^{2^{a−1}u}`. A primitive `2^a`-th root sends it to
  `(−1)^u=−1` ✓. Legendre symbols realise the bit only at primes `≡3 (4)` ✓.
* **Block iff (product budget, `ord(t₀ mod H)>n+2`).**
  * Forward: the telescoped exponents lie in `{0,±1}`, with `r_{j+1}` to exponent 1 and M to exponent −1 ✓.
  * Converse: `|Σc_i+2c_M|≤n+2` forces exponent 0. The support is nonempty, since otherwise the product is `1≠−1`, and it
    has even size. Pairing consecutive support members gives disjoint edge intervals. The σ-product −1 gives A; +1 gives B
    at the last edge, which is funded ✓.

**§4, actual lifts and parity.**
* `k_i=(v+dy_i²)/h = 4G_idv−p`. Use `hv=R` and `md=hp+v` ✓.
* `p+4G_id²y_i² ≡ 4G_id(v+dy_i²) = 4G_idhk_i ≡ 0` ✓.
* `k_i<p ⇔ d(m−y_i²)>2v` ✓.
* `gcd(dy_i, dv)=d`, from `(y_i,R)=1`, which follows from `(4N,R)=1` ✓. The credit is `G_id` and the debt is `y_i` ✓.
* **Exact parity dependence.** `y_i²≡−m (4)`, so the parity of all debts is fixed by m ✓.
  * Odd debts: m is odd (indeed `≡3 (4)`), so `4|d`, with `M=m`, `D=d/4`.
  * Even debts: `4|m`, with `M=m/4`, `D=d`.
  * In both cases `MD=N`, `r_i²≡−M`, and `r_1²<M ⇔ y_1²<m` ✓.
  * `eW_n(r) = y_n∏y_i/(y_i,y_{i+1}) = W_n(y)`, using `(y_i/2,y_{i+1}/2)=(y_i,y_{i+1})/2` in the even case ✓.
  * Every `y_j | d`, so every displayed credit `G_id` covers all the debts ✓.
  * The interval-path remark is correct in both parities ✓.
* Even y in Y is not minimal: `G=d, u=y/2` gives `1+4d(y/2)²=Rk_i` and a Type I lift of debt `≤y/2` ✓. This matches PUSH §1.
* Common-shift reduction `(h,v,d,G)→(h/g,v/g,d/g,g²G)`: `x_i` is preserved, the credit grows by g, and `g|d` holds since `g | dy²` with `(g,y)=1` ✓.
  It is irrelevant to the two rows, where `g=1`.
* **Minima interfaces** (checked against the sources at `2585d112f`).
  * X ↔ HINGE (1)/§2 with `h=1, v=R` (`x=G_idR`, `k=R+dy²`). HINGE requires G squarefree, `(G,v)=1`, `v>1`, `y>1` and
    `G,v,y≤p^.06`. VEER imposes the first two; the others follow from `R<m/2`, `G_i<m`, `y_i<√m` and `m≤p^.06` ✓.
  * Y ↔ PUSH §1 (1),(3) with `h=R`. `(G_i,y_i)=1` and "no prime of `y_i` divides `d/4` twice" give `W₁=W₂=y_i` ✓.
  * PUSH (2): `16C²G²y⁸ ≤ 4m⁴y⁴`, against `k≥py²/m`. The ratio is `4m⁵y²/p ≤ 4m⁶/p = O(p^{−.64})` ✓, as stated.
  * "Final level must be new": a debt-1 payment cannot sit at a level whose unique/unrestricted minimum is `y_i>1` ✓.
* **Square check (F1).**
  * At an odd square q: `l | N` ⇒ `(−R/l)=1` ⇒ `(l/R)=1`. The reciprocity step `(−R/l)=(l/R)` for `R≡3 (4)` checks out.
  * `2|N` ⇒ `R≡7 (8)` ⇒ `(2/R)=1`. Thus every divisor M has `(M/R)=+1`, while (2) forces `(M/R)=(−1/R)=−1` ✓.
  * Indeed §1 itself is impossible at squares: `(UV/R)=(−U²/R)=−1` ✓. The falsifier screen passes.

**§5, sharpness.**
* `t₀^j∈H ⇔ 2^{2j}≡1` at the large prime `P>2^{2(s+3)}` ⇒ `ord>s+3` ✓.
* The vectors `0,e_1,…,e_{s−1}` (P-bit 0) are affinely independent modulo the all-ones vector, because all-ones has P-bit 1.
  This is exactly "no nonempty even subset sums to 0 or to −1", so the §3 converse rules out every block hit ✓.
* Adding a further root gives s funded cuts, and the theorem pays ✓.
* m prime with `m≡−t₀² (4R)` makes `m+y_i²≡0 (4R)` ✓ (t₀ odd, so `m≡3 (4)`). The CRT classes are compatible (y_i, m are
  units mod R, prime to 840). `G_i` is prime to `y_i`, since otherwise `y_i|m` ✓.
* Explicit example:
  * `R=195`, `m=414131 > 643²=413449`.
  * `G=(1061,733,565,543)` ✓.
  * The σ-patterns at (3,5,13) are `(0,1,1),(0,0,0),(0,1,0),(0,0,1)` ✓.
  * `ord_{H}(7)=6`, and the order of 7 at 13 is 12 ✓.
  * `U=10166473`, `V=164410007`, `U+V=174576480=195·895264` ✓.

**§6, generalized weighting.**
* Output rule, all three faces: the triples and Type labels were rechecked, and an exhaustive toy run checked the face
  identities (§C3).
  * X with p in `B(w)`: `V(1+4AU²) ≡ V+pU ≡ 0 (R)` ✓.
  * S: if p is absent, `U+V ≤ (R+1)/4+1 < R` ✓. `k=(p+4AU²)/R < p` from `4AU² ≤ (R+1)·U ≤ (R+1)²/4 < p(R−1)` for `3≤R<p` ✓.
  * `b|A` in every case ✓.
* List exclusion:
  * Repetition: `r²/M`, with `B(r²/M) | B(M)B(r)²` ✓.
  * Distinct members: the §2 dependence in `H/⟨−1⟩` ✓, with exponents in `{0,±1}` ⇒ `bB(w) | bB(M)D | Z` ✓.
  * The subfamily bound `1+dim` is correct, since the edge classes lie in the ratio span ✓.
* (8) via slots: `E|X∩X′| = Σ_l (E a_l)²/d_l` ✓. The slot sets of a clique certify `∏B(r)|D`. The empty selection is
  excluded because `1∉ℛ` ✓. Motzkin–Straus then gives `P(edge) ≤ 1−1/ω`, so `P(meet) ≥ 1/s` ✓.
* (7)⇒(8) by Cauchy ✓. (8)⇒(7) via the first-order condition at a minimizer on the finite simplex: `ℛ` is finite because
  `B(r)|D`, and `λ=u/(f d)` has cost `1/f ≤ s` ✓.
* Join paragraph:
  * `R | vT+(p+R)dy² ⇒ R | v+(p/T)dy²` ✓.
  * `bB(M)D | Gv(p/T)d | px=Z_X` ✓.
  * Two representatives `≡y` pay via `rr′/M` ✓.

## B. Challenges and stress points (none fatal)

1. **§6's headline is weaker than its proof.** The proved combinatorial fact is the list exclusion: no `s+1` members of ℛ,
   repetitions allowed, have `∏B(r)|D`, with the subfamily refinement. (7)/(8) is exactly its fractional (Motzkin–Straus)
   relaxation. A miss implies (7), but a violation of (8) is just a fractional certificate that some `(s+1)`-list fits.
   §0's second paragraph advertises the price form as the result. It should lead with the list exclusion and call (7)/(8)
   an equivalent-to-fractional, strictly weaker corollary. This is a scope and honesty fix, not an error.
2. **"Gap first: the threshold ω(R)+1 refers to funded roots."** This is loose. The theorem needs **s funded cuts** (or a
   single success of A or B). `s+1` roots suffice only when all their cuts are funded, e.g. under the product budget.
   Funded roots without funded cuts give nothing beyond test A.
3. **Strength of the test.** For `s=1` this is the classical pairing (two roots in the same or the opposite class pay). The
   new content is the rank bookkeeping for `s≥2` and the exact valuation accounting (5). The supply of roots under (3) at
   one integer is, as the note says, entirely open. The §5 sharpness is on the block budget only, and other divisors of N
   are free. I agree with the note's own gap statements. Nothing in §§2–6 approaches a pointwise ES argument.
4. **The §5 explicit example, n=4.** `ord=6=n+2`, so §3's iff does *not* apply to all four roots (the replay finds 8 signed
   block hits with all four). The "no three" claim uses `6>5` correctly. The text should say so explicitly. Otherwise a
   reader can mistake the four-root case for a §3 instance.
5. **Minimality in §5 is asymptotic only.** It needs `m ≤ p^.06`, i.e. `p ≳ 10^{94}` for `m=414131`. My replay prime
   `p=20625389945164270561` witnesses the **payment** but not minimality. The note's wording ("sufficiently large such p")
   is correct; giving the scale would help.
6. **HINGE/PUSH uniformity.** HINGE §2 needs "all sufficiently large p" with an explicit size condition `p^.04>300`. The
   VEER interface inherits it with fixed labels. That is correct as stated. I checked the interface hypotheses, not
   HINGE §2's or PUSH §1's internal proofs, which have their own reviews.
7. **§4 converse claim** ("these are precisely the Type II lifts at the given h,v with common gcd d") is asserted without
   proof. It is not used downstream, but it sits inside "PROVED (§§1–4)".

## C. Independent replays (exact integer arithmetic; Python with uv, offline)

1. **§5 example.**
   * m and the four debts are prime (Miller–Rabin and trial division); `G_i` was checked.
   * A CRT search found the prime `p=20625389945164270561` with `p≡1 (840)`, `m | Rp+1` and `ν_{y_i}(Rp+1)=1`.
   * The §1 Y triple with `U=10166473`, `V=164410007` satisfies `UV|N`, `R|U+V`, `97 | N/V` and `Σ1/x=4/p` exactly. The
     level `k=(4AU²+1)/R<p` divides `1+4AU²`.
   * The σ-patterns and `ord_H 7=6` were confirmed. No 3-subset of the roots has a signed block hit with m (`3^4` sign
     vectors each). All four together have hits.
2. **§2/§3 randomized check.**
   * 288 nondegenerate random instances: `R≡3 (4)` below 400, `M≤40R`, 2–5 roots with `r²<M`, `e∈{1,2}`, and D from
     `eW_n` up to small extra factors.
   * Every A-subset (184) and every B-subset at a funded cut (46) produced `U<V`, `UV|N`, `R|U+V`, `er_nV|N`.
   * Whenever there were ≥s funded cuts, a success existed (137 cases).
   * The §3 block iff (product budget, `ord>n+2`) held in all 173 eligible cases.
3. **§6 output rule.**
   * Exhaustive over primes `p≡1 (8)` below 1200 and `R≡3 (4)` below `min(p,200)` (Y: `R<60`), with `b=1`. Every coprime
     `a<c`, `ac | Z`, `R | a+c` gave a valid triple with `Σ1/x=4/p` on its face (X 904, Y 361, S 374).
   * On S, the p-free case never occurred, as §6 says.
   * The Type I congruence at level R (X, p-case) and `0<k<p`, `k | p+4AU²` (S) were checked.

Not checked:
* The internal proofs of HINGE §2, PUSH §1 and STABLE (only the interfaces).
* The §6 subfamily bound beyond hand proof.
* The "join" paragraph's STABLE specialisation.
* The §4 converse/generality remarks.
* §7's comparative remarks on HOP/BACKBANK/STABLE.
* Priority/literature.
* Any asymptotic counting (there is none in the note).
* The first commit `17376cade` separately: only the final state was reviewed.

## D. Required fixes, by location

1. **§0, second paragraph, and §6 "Price test":** state the list exclusion (no `s+1`, or `1+dim`, members of ℛ with
   `∏B(r)|D`, repetitions allowed) as the result. Present (7)/(8) as its fractional relaxation, equivalent by
   Motzkin–Straus/LP duality to a fractional packing bound and strictly weaker than the list exclusion.
2. **"Gap first":** replace "threshold ω(R)+1 refers to funded roots" with "s funded cuts (e.g. s+1 roots with every cut
   funded)".
3. **§0, first paragraph:** define "odd dyadic character" as "an odd character of 2-power order modulo R".
4. **§5 explicit example:** note that `ord=6=n+2` for the four roots, so §3's iff covers only subsets of size ≤3; the
   four-root payment comes from §2 directly. Add the minimality scale (`p ≫ m^{1/.06}`). Optionally add a replay pin
   (e.g. the prime p above) or a small script under `scripts/`.
5. **Label:** either prove the §4 converse ("precisely the Type II lifts…") in one line or mark it as a remark outside
   "PROVED".
6. **Review line:** cite this report.

Optional: say why `p≡1 (840)` is imposed (the Mordell-hard class). It is not needed for any deduction except `p≡1 (8)`.

## E. Triage and label

* Label: PROVED elementary (§§1–3, §4 main line, §6), with the §4 minima rel. PUSH §1/HINGE §2 and §5 rel. Dirichlet/CRT.
  Endorsed after fix 5.
* Triage: **NULL**, endorsed. It is a prescribed-prime sufficient test with a scoped sharpness example and no ES conclusion.
* STATUS delta: none, endorsed. At most, the §5 rank-sharpness on the block budget could become a single FRONTIER §6
  METHOD-CX line, merged with existing "even dependencies among unrelated labels" items. Not required.
