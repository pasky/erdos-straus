# REVIEW_PATH_OPUS — independent hostile review (Opus, other lab) of z109 PATH

Target: `notes/z109/PATH.md`, `scripts/z109_path.py` at **212ecf9b6** (range `main..212ecf9b6` = this one commit).
Reviewer files: `data/z109/xreview/rev_path_51769.py` and `rev_path_toy.py` (independent; no author code reused).

## Verdict

**ACCEPT with minor fixes. No MUST-level mathematical error found. No ES claim; correctly scoped. Label PROVED (finite part
elementary; family rel. §3 inputs) is justified. Triage BARRIER-SCOPED / STATUS delta none: agreed.**

| claim | verdict |
|---|---|
| §1 identities: steps (1), payment ⇔ mutually inverse steps with equal label, `h=(Z_y−Z_x)/4`, `gcd(h,y)=gcd(A,y)`, `y∣h` ⇔ the edge pays | ACCEPT (hand check; asserted exactly in both replays) |
| §2 at 51769: orbit `1,2,5,6,17,38,73→6`, labels `23,55,111,79`, errors `8,14,−8,−14`, exit `73→6→17`, `t=23,k=1679,u=185,d=2227`; fresh list through 185 with only `(89,169,222,6)` paid; missed by least continuation | ACCEPT. Author script reruns. Independent engine (label by search, not `pow`) agrees |
| §3–§6 Theorem (long trap) | ACCEPT as PROVED rel. sterile π (z86/z99 §3), GTZ (or classical, see S3), Heath-Brown, QR, Linnik, PNT |

## What was checked in the theorem (hand, line by line)

* **(3) arithmetic:** `r∈(.4906,.4914)Y`, `b≡7 (8)`, `S/4=2r−a≡1 (4)`, `2r<Y`. The labels `Z_a=a+2r`, `Z_b=2b+S/4`,
  `Z_r=Z_{2r}=2r+a_j` are correct, including mod 8 at `2r`, and each is below `4x`. Step forcing: `m=2` or `l≥1` overshoots
  Y. The tight case is `b+S/4>1.011Y`. Hence `a_i→2r_i→a_{σ(i)}` only, with no step from `b` or `r`.
* **Type I exclusion:** a primitive payment is a pair of opposite steps with the same label. An endpoint ≤Y containing a
  selected prime is in `{a,b,r,2r}`, since `2a,2b,3r>Y`. A permutation with no fixed point kills every case. Unedited
  endpoints go to π. The argument is complete.
* **Fresh window:** `n≤4x/(.649Y)<4·.681/.649<5`, so `n≤4` (the note states this without computing it, S4). The cases
  `n≤3` are paid by z102 §1 and excluded. For `n=4` the endpoints are odd and coprime and lie in `[.649,.681]Y`. The
  selected-endpoint case is the exact partner. The unedited case gives `x∣y+4` or `y=x+4`. Correct. The rows are unpaid
  (`d≡2 mod 4`) and have opposite signs.
* **Signs:** `χ(a)=(−1/a)(8r/a)=−(r/a)` (a≡5 mod 8) and `χ(2r)=(p/r)=(a_j/r)=(r/a_j)`. With the diagonal and successor
  symbols equal to σ, every edge has opposite signs. (4) is necessary for (2) at `x=2r_i`. At `x=a` the predecessor is
  even, which is impossible. Correct.
* **Type II case split complete:** `A∈{a,b}` with B unedited, B in its own triple (`ab∣(a−b)²−4f` and the
  `8mr²≡4f / 20f` congruences, which I rederived), or B in another triple (degree `O(Y^δ)`). `A∈{m r_i}` with B unedited,
  `B=m′r_{succ}` (`r_i∣m′a_jr_j−f`, rederived), or a third index l. The predecessor's r falls in the third-index case.
  `A∈{r}`, `B∈{a,b}` reorients. Deletions made before the cycle exists are monotone under thinning. The successor-dependent
  prescription at `r_i` is handled correctly by deleting edges rather than vertices.
* **Counting:** the §5 deletions are `O(Y^{2−δ})+Y^{3/2+o(1)}+O(Y^{1+δ})=o(Y²/log³Y)`. The independent-set size is
  `Y^{1/2+7ε/8}/log³Y≥N`. The §6 per-source costs are `O(√Y+Y^{2/5}+Y^β+Y^{1/2+o(1)})=o(N)`. The sampling exponents are
  `M₁Y^{1−β}/N=Y^{−ε/4}` and `M₁²/N=Y^{5ε/4−1/2}`, which needs ε<2/5, so ε<1/3 suffices. The final steps check out:
  Chebyshev and Markov on the hypergeometric outdegrees, conflict deletion leaving `o(M₁)` low-degree vertices, minimum
  outdegree `≥M₁/6`, and a directed cycle longer than `M₁/6`. The label-coincidence counts `O(N²)` and `O(N³)` are
  correct.
* **Heath-Brown:** this works only in the mean-square form `Σ_{m≤Y}|Σ_{n∈V}(n/m)|²≪Y^{1+o(1)}|V|` followed by
  Cauchy–Schwarz over U. That gives `Y^{1/2+o(1)}(|U||V|)^{1/2}=o(|U||V|)` because `N²=Y^{1+3ε/2}`. The bilinear form
  `(M+N)‖α‖‖β‖` at `M=N=Y` would be trivial here (S2).
* **GTZ local conditions:** `a=8u+5`, `r=4v+1`, `b=32v−40u−17` are pairwise non-parallel. At ℓ=3, `a=1, r=−1` gives
  `b≡−1`. Correct.

**Toy replay (`rev_path_toy.py`, 168-digit p, Y=10⁷, K=8 triples, σ=−1, cycle found avoiding (4)):** every selected-prime
assertion holds exactly. These are the labels, unique continuation over all m,l, rows `(a,b,d,4)` with `d≡2 (4)`, all
signs, h and the gcd identity, (2) for `t≤√Y` and `t=e^l, l≤15` at both vertex types, distinct labels, and no Type I
payment with a selected endpoint ≤Y. The toy also has no Type II hit with a selected endpoint, but it makes no §§5–6
deletions, so this is anecdotal. The toy does **not** test the sterile-π parts (unedited endpoints) or the asymptotic
counts. The constants are tiny: only 9 triples of (3) exist at Y=10⁶ and 684 at Y=10⁷, so the theorem is genuinely
asymptotic.

## Quantifier comparison with z102 (§§11–14)

* **Run length.** PATH gives `≫Y^ε≍(log p)^ε` consecutive unpaid fresh rows with ε<1/3. That is far shorter than z102
  §11's `≫log p/log log p`, and comparable to §13's `(log p)^{1/(3(2−ε))}`.
* **Payment.** PATH forces **no** first payment: there is none anywhere through Y. z102 §11 forces the first payment right
  after the run.
* **Type II.** PATH uses the same convention as z102 §12, with both reduced endpoints ≤Y. It is **not** §13's `F^{2−ε}`
  range.
* **Labels and digits.** The labels `Z=S/4+2x` on the n=4 rows agree with z102 §14 (both digits 9).
* **What is new.** The forced single cycle through the a's via the `r_i` prescriptions, uniqueness over all `m,l`, small
  `h`, and the (2) exclusions for the specified t with no budget bound.

The precise §3 quantifiers are correct as stated. No overclaim relative to z102 was found.

## Prioritized fixes (author follow-up; none blocks acceptance)

1. **S1 (§0, §2 wording).** The exit vertex 6 sits between the two **same-sign** edges: χ(73·6)=χ(6·17)=+1, and only
   17→38 and 38→73 are opposite. So "actual incoming step" means an unsigned least-continuation step, not a signed or
   payable edge, unlike the theorem's all-opposite cycle. State this.
2. **S1′ ((2) and priority).** (2) is the classical n=1 Type I criterion at x (`k∣px+1`, `k≡−p mod 4x`), restricted to
   `v∣k`. My independent engine finds two unrestricted exits at x=6, `k=23` (`u=13505`) and `k=1679`; (2) selects 1679.
   Moreover 51769 has seven primitive Type I payments with y≤185, e.g. `(1,41;n=14)` and `(1,62;n=1)`. The example is
   illustrative, not evidence that the predecessor structure helps. State this.
3. **S2 (§6).** Spell out the mean-square Heath-Brown form and the Cauchy–Schwarz step, as above.
4. **S3 (§3 inputs).** Three pairwise non-parallel forms in two variables have complexity 1 (a ternary equation in
   primes). Classical circle method or Green–Tao complexity-1 suffices, so full GTZ is unnecessary. Optional.
5. **S4 (§4).** Show `n≤4` explicitly via `4·.681/.649<5`, and note that ε<2/5 is what the sampling needs.
6. **Export.** BARRIER-SCOPED: **merge** into the existing FRONTIER §6 z99/z102 RECORDS line, which has the same root cause
   (CRT-programmed selected primes plus the sterile point, B1). Do not add a new line. No STATUS change.

## Not covered by this review

* The sterile point π and the polynomial-triple exclusion (z86 WILD §4, z99 §3). These are previously reviewed inputs,
  not re-verified.
* The external theorems (GTZ, Heath-Brown, Linnik), quoted from memory.
* z108 RECORD §§5,8, which is cited but stated as not needed.
* Type I or Type II with a reduced endpoint >Y. In particular the general n=1 test at cycle vertices for other k is not
  excluded, and the note correctly says it is not.
