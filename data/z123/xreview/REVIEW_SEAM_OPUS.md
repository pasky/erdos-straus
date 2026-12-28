# Hostile review: z123 SEAM (Opus), commits `64e1ddcab` and `a4de1562a`

Reviewer: Claude Opus (side agent z123-rseam), independent of the Astra author.
Objects: `notes/z123/SEAM.md` and `scripts/z123_seam.py` as of `64e1ddcab` (§§0–4) and `a4de1562a` (adds §5 "R2", the EXIT
cross-reference and §5 script asserts). The final verdict is on **`a4de1562a`**.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in a deduction. There are two numerical/typographical slips in the
§5 example (one of them reproduced in the script), one overstatement in §0/§4 about what the 3361 seam does, and some form
issues. No ES claim is made, and none is implied. **Triage: NULL** (a method plus examples; WAVES line only). STATUS delta:
none.

## 1. What I replayed independently (coverage)

* **Author script.** `scripts/z123_seam.py` at both pins passes (`SEAM: OK`, 0.1 s, `ulimit -v 500000`).
* **§1 tail lemma, numerically and in full generality.** I wrote a separate check with 4000 random integer contacts (both
  signs, arbitrary determinant) and random positive tails of length 0–6 on each tape. In every case:
  `T_{i,j}(N)=N` at (1); the four letter identities `HAH⁻¹=BS` etc. hold projectively; and the new endpoint
  `(E₀c_{1−i}(F)E₀)⁻¹ N c_j(L)` is projectively equal to `T_{i+|F|,j+|L|}(N_end)`. **0 failures.** I also checked by
  hand that `c_k` swaps switches with repetitions, and that H, S and E₀ permute the vertices `0,±1,∞` of Q. So overlap is
  preserved under the anti-Möbius convention.
* **§2, by hand.** I checked (3) and its converse, (5), the bound `|z′|<min`, `U=K ⇒ U=(p+1)/2≡1 (4)` and the diagonal
  classes mod 4 (both z cases). I also checked the bit-parity argument: the determinant forces λ=±1, so mod-2 comparison is
  legitimate.
* **§3 family.** In sympy I checked N, M′ and the payment identity `p(v+l)=4s(v+l)−(1+s)` (giving
  `4/p=1/s+1/(wp)+1/(wps)`, `w=v+l`) symbolically in l and E. I checked M symbolically in E for l=5,9,13,17. I also checked
  `M′=τ(HMH⁻¹)` and, for general l, the inversion giving M. I redid the unit-price exclusion (cases AA-pure-g, AA-pure-f,
  BB, and both mixed orientations) by hand. The mixed `(u),(w,t)` orientation gives `|z|=2w`, `K=4tw−1`, which is the same
  divisibility condition. Dirichlet progression: `p=2E(E+2)l−(E²+4)` is linear in l, `121321≡361 (840)`, and the gcd holds.
* **Independent directed-graph engine (mine, not VERIFY's).** It uses 0–1 BFS on canonical charts. Moves are `NA,NB,BN,AN`,
  and a cell is kept iff Q and NQ have overlapping interiors. I test that by checking that the four images of `−1,0,1,∞`
  do not all lie in one closed arc of Q's boundary. Switches are counted per tape and `r_M=(s+[last≠])/2`. The cell counts
  match VERIFY §4 exactly: 26246 at 577 and 233702 at 3361, with the r-distribution 20×(r=3) and 4×(r=5) at 3361. Results:
  * The §3 family has `r_M>1` and `r_{M′}=1` at all ten primes I tested: 137, 257, 577, 617, 857, 977, 1097, 2089, 2593,
    3593 and 5881, covering (l,E) up to (37,3) and (21,11). r_M equals the input price at l=5 and l=9. For larger l it is
    smaller than the input price, as the note says.
  * At 577 the input `(1,16),(147,1,1,1,1)` is one of the 2 shortest pairs at M=(47,38,43). The output `(1,21),(146)` is
    the unique shortest pair at (7,2,83).
  * **3361:** M=(103,48,55) has exactly **one** shortest pair, `(872,1,1,1),(1,7,5)`, at r=3. This independently confirms
    the VERIFY §4 uniqueness that SEAM leans on. M′=(31,24,127) has r=3 with **12** shortest pairs. These include both the
    seam output `(873,1,1,1),(1,7,1,3)` and the test output `(2,1,1,17),(505,1,1)`, so both are physical.
* **Turns and private I (my own label code).** I computed the labels from the bottom row of the f-prefix matrix mod p,
  following SWITCH §1, rather than with the script's recursion. My I test requires `e>0` and allows any companion `rs=uv`
  with `r,s≤H`. The six original turns match the note, and none passes, in either coordinate order. **The seam output
  path itself has no I turn either.** Its turns are (873,821), (1105,822), (1106,1192), (248,1196), (249,847) and (1,840).
  The I turn (505,198), with companion (90,1111), lies on the other pair. The Type I identity for 3361 is exact.
* **Context at 3361 (new).** Of the 20 r=3 cells, **16** carry a private-I turn on some shortest pair. The labels are
  {9,1027}, {13,711} and {505,198}, which is consistent with SWITCH §5's list. **Only the four-cell orbit**
  `(103,±48,55),(55,±48,103)` of M lacks one.
* **§5 theorem, brute force.** I enumerated all directed approaches with mixed ending (f ends B, g ends A) to every negative
  cell with z>0:
  * at cost r_M for 22 primes ≡1 (8) between 17 and 1009, plus 2017 and 3361;
  * at cost ≤ r_M+2 for 17 primes between 17 and 601, plus 137, 1009, 1129, 2017 and 3361;
  * at cost ≤ r_M+4 for primes ≤113.

  In total that is more than 100k distinct word pairs. For each pair I computed M₁ and M₂ (letters in the maximal
  alternating suffixes), and every actual cut whose tails are suffixes of those alternating strings. I tested the contact
  equation for both signs and compared the result with the solution set of (8) in range and with the two divisions (7).
  Then I applied (2) and recomputed the price. **0 failures** for any of the following:
  * the "iff" statement;
  * second sign only;
  * `m+n≡1 (4)`;
  * exactly one index at its maximum;
  * the new center being a negative fixed cell, with both new tapes starting A;
  * the drop `(m+n−1)/2`;
  * identity (10);
  * the brackets (11), including the all-unit-g exception `v=M₂`.

  Both divisions passed in 61 approaches, each time giving two pairs; this is allowed by the wording. Separately, at six
  primes no mixed B,A-ending cell had z<0, and no A,B-ending cell had z>0. So the z>0 hypothesis is automatic (see S1).
* **§5 proof, by reading.** I checked: (10) from `(zt−K)(zw−U)=p`; `p=2Q₀z+A₀B₀=P₀Q₀−h²`; the class argument mod `2Q₀`;
  the formula for `n−v` and the strict <1/2 bound; the exclusion of `n=v`; the identification `T_{1,1}(M)=M₀` and
  `S·T_{0,0}(M)·S=M₀`; (12) and the elimination of ε=+1 via (11); and the converse via invertibility of `T_{0,1}`. A
  remark on the converse: the tail identity without a contact hypothesis reads `T(C)·tails′ = T(C·tails)`, which is what
  makes "N₀ = T_{0,1}(C)" valid for a formal cut. It is correct, but the note could say so in one clause.

**Not checked:** the realization and equality rules of MINWIND §5 and EISEN §§8,10, and the THREE §8 midpoint theory, beyond
their agreement with my engine on the instances above. I did not check the GEOM_LATTICE `II₁` miss itself; my engine only
confirms that there are no r=1 cells at 3361. I did not check the REDUCE, FREEFORM, EXIT or CRTWIND comparisons, or §5 for
primes p≡5 (8), which are outside the note's scope. No Lean. Resource note: one §5 run (3361 with slack 2) used about
3.4 GB RSS under `ulimit -v 5000000`. That is above the <1 GB preference but within AGENTS limits; every other run stayed
below 1.4 GB and 10 s.

## 2. Substance: critique and challenges

1. **§1 is sound and is the note's real content.** The algebra is a clean projective identity. Physicality is reduced to
   endpoint overlap via the realization rule, which my engine confirms on every instance. Integrality and the level-two lift
   are automatic, because the new charts are literally `Y′⁻¹DX′` with positive words. The bit-parity observation in §2
   (tail length odd on any approach to a negative fixed cell) is a useful corollary. §5 uses it ("opposite parity was
   already forced"), so it should be stated explicitly in §2 (S4).
2. **§3 is correct, and its scope is honest.** The descent is of a *prescribed-cell* minimum, and the global minimum at
   these primes is 1 (the output pays `II₁`). The progression is a polynomial transfer with no new coverage, as the note
   says.
3. **§4 overstates in §0.** The seam takes the unique minimum at M to the dyadic mate M′, but **the seam output itself has
   no I turn**. The I turn comes from a *different* shortest pair at M′, one of 12, supplied by an auxiliary sufficient test
   (least j only). Moreover, only M's four-cell orbit is obstructed at 3361; any move to any of the other 16 r=3 cells would
   do. "Admitting a direct Type I turn" also reads as a directed traversal. SWITCH §2 I uses signed axes, i.e. backwards g
   pieces, and SWITCH §2 says both whole forward gaps can never be retained. §4's body is careful about this ("not a forward
   traversal of both gaps"); §0 is not (R3).
4. **§5 is correct as stated**, and is more substantive than §§3–4. It is a complete and cheap test for alternating
   terminal contacts at mixed approaches, with exact cost. The challenge is what it buys. At 3361 not one of the ~24k
   mixed approaches of cost ≤5 that I enumerated passes the test, which is consistent with "does not resolve 3361". At
   primes ≤113, even at slack 4, every pass is a trivial `m+n=1` (zero drop). Real drops appear only at primes with r=1
   cells (e.g. 137 and 577). So, empirically, the test detects descent where `II₁` already exists, and the remaining
   question (§5 end) is the whole problem. The note says this. I agree, and record it as evidence for NULL triage.
5. **Labels.** "PROVED rel. …" is appropriate for §§1–3 and §5. The numerical claims in §§3–5 are exact substitutions and
   should carry CERTIFIED (direct substitution, script) (S5). The 3361 minimality is correctly attributed to the `II₁` miss,
   and uniqueness to VERIFY. Uniqueness has now also been replayed by an independent engine (this file).

## 3. Required fixes (by location)

* **R1 — §5 example, `M₁`:** `f=(259,1,1,1)=A²⁵⁹BAB` has alternating suffix ABAB, so **M₁=4, not 3**. This is consistent
  with (11): s=3 exactly lies in [3,3.5). The f test is then `(2·4·115+173)=1093 ∤ 472851` (remainder 675); it still fails,
  so the conclusion is unchanged. **Script:** `assert (p + 2 * 115**2) % (2 * 3 * 115 + 173)` tests the wrong divisor (863).
  Replace 3 with 4.
* **R2 — §5 example, tails:** "the tails `AB,ABA` become `BBB,AA`" should read **`BBB,BB`**. The bits at M are (0,0), giving
  B powers, and `c₁(AB)=BB`; the displayed lists `(259,4),(431,2)` and the script already use BB.
* **R3 — §0 Result and §4:** replace "admitting a direct Type I turn" with something like: "where a *different* shortest
  pair, found by an auxiliary test, has a turn passing SWITCH §2's private-I test (signed axes, not a directed
  traversal)". State that the seam output `(873,1,1,1),(1,7,1,3)` has no I turn. Optionally add the context that at 3361
  only the orbit of M lacks an I turn among the r=3 cells (16/20 have one; this review).
* **R4 — §0 form:** use one triage class, **NULL** (the current "NULL on forcing; method and examples" is not a class in the
  AGENTS table). Update `Review:` to point at this file. Make the Result a single sentence, or at least keep it to the
  required one-line form.

## 4. Suggested (non-blocking)

* **S1 — §5 hypotheses:** "mixed (f B, g A) with z>0". By the note's own `n=0` argument, B,A forces z>0, and I confirmed
  this empirically. The other mixed ending is its tape-exchange image (z<0). Say this, and state in §0 which mixed
  orientation is meant.
* **S2 — §3:** "not as p^.32" is unexplained; cite the source or drop it.
* **S3 — script:** in `check_family`, assert the displayed N `(−E,2−2lE,2,−(2l−1)E)` rather than only the contact relation.
  Note in the replay paragraph that the §3 exclusion and the §5 theorem are not machine-checked by the script (only the
  §5 example is).
* **S4 — §2:** state explicitly that on any approach to a negative fixed cell a contact's tails have odd total length.
* **S5 — Label:** add "numerical identities in §§3–5 CERTIFIED by direct substitution (`scripts/z123_seam.py`)".

## 5. Appendix: the independent engine (core, for replay)

```python
def arcs(n,d):                      # closed arcs of ∂Q containing n/d: bits for [−1,0],[0,1],[1,∞],[∞,−1]
    if d<0: n,d=-n,-d
    if d==0: return 12
    return 8 if n<-d else 9 if n==-d else 1 if n<0 else 3 if n==0 else 2 if n<d else 6 if n==d else 4
def actual(N):
    a,b,c,d=N; return arcs(-a+b,-c+d)&arcs(b,d)&arcs(a+b,c+d)&arcs(a,c)==0
canon=lambda N: N if N[0]%4==1 else tuple(-x for x in N)
fA=lambda N:(N[0]+2*N[1],N[1],N[2]+2*N[3],N[3]); fB=lambda N:(N[0],N[1]-2*N[0],N[2],N[3]-2*N[2])
gA=lambda N:(N[0]-2*N[2],N[1]-2*N[3],N[2],N[3]); gB=lambda N:(N[0],N[1],N[2]+2*N[0],N[3]+2*N[1])
# 0–1 BFS over states (chart, last f letter, last g letter) from ((p,0,0,1),A,A), cost +1 per switch on a tape;
# r_M = (s+[last f≠last g])/2 at symmetric charts with negative diagonals. Tight-predecessor backtracking with
# word-pair sets gives the shortest pairs; a budgeted version (cost ≤ s_min+2k) gives the §5 enumeration.
```
