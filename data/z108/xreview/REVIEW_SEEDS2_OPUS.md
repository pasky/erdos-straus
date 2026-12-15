# z108 review: `notes/z108/SEEDS.md` @ 934aaa6c8, second blind hostile audit (Claude Opus 5.5)

Reviewer: Claude Opus 5.5, cross-lab, blind: I did not read any other review. The author file was read with `git show 934aaa6c8:notes/z108/SEEDS.md`.
Cited sources consulted: z81 `notes/z81/GAP_ES.md` §§1–2 and z82 `notes/z82/GAP11_JLL.md` §4.1 (Thm 3a), both at 934aaa6c8. Also D/news `pt1`, whose sha256 `e9beaed2…` matches `url-batch`, and `gh-6`, the Potter–Foxworth `DETERMINISTIC_PROOF.md` and README at 9c104281.

## Verdict
**ACCEPT (the mathematics is valid as scoped), with minor precision fixes.** I found no gap that breaks the theorem in §2. The label is PROVED rel. PNT/Mertens in fixed progressions, BV, the fundamental lemma, Iwaniec's semilinear (κ=1/2 β-)sieve and an upper sieve. That label is appropriate. The triage BARRIER-SCOPED and the STATUS delta "none" are appropriate. This is not a claim about ES; the scope is stated correctly in §0 and in the "Still missing" section.

Priority: I did not do a literature or priority check. Per the parent, overlap with z84 `BUDGET_MULTI` will be credited explicitly. That credit **must** appear in §1 of the note before export.

## Claim-by-claim checks (all done by hand unless marked replay)

**§2 success criterion.** For 0<k<p with k≡3 (4), gcd(px_k,k)=1 holds automatically: a common prime would divide p. Success is equivalent to −1 being a signed-exponent box element of px_k mod k. Both factors of (ky−N)(kz−N)=N² negative is impossible, since then 1/y+1/z>2k/N.
* *Replay*: the criterion agrees with a direct search for y in all 5687 pairs (p<6000, k<60): 0 mismatches.
* *Replay*: on the 1115 primes p≡1 (840) below 3·10⁶, the 3-window fails ⇔ every factor of x₃ is ≡1 (3). The 7-window succeeds ⇔ x₇ has an odd nonsquare-mod-7 prime factor. 0 mismatches.

**§1 Potter–Foxworth.**
* *Replay*: p=2689 and x=677 are prime, (p/19)=−1, and 673 is prime with 673≡1 (3). −px≡13 (19), and the residue set is exactly {1,3,5,6,10,11,12,15,17}. Window 19 fails by direct search.
* The Step 3 criticism is fair: the modulus ∏u≈e^U is much larger than n, so the full-period density is not a count in the initial interval.
* The README (gh-6) indeed marks the relevant Lean items as `True` placeholders.

**§3 nonresidue construction and residue roles.** All correct.
* *q_s are nonresidues.* (b/q)=(q/b)=−1 because b≡1 (4), and (q_s/p)=(p/q_s)=(b/q_s)=−1.
* *Every other prime ℓ<q_R is a residue:*
  * ℓ=2 because p≡1 (8);
  * odd ℓ≤B because p≡b≡1;
  * ℓ=l_i because (b/l_i)=(l_i/b)=1, using l_i≡1 (4b);
  * ℓ=b and the other primes ≤Y because those classes are square units.
  Enough square units remain, since ℓ>B>10J.
* *The offsets.* The k≡−b (4q_s) are exactly 4iq_s−b. All offsets are ≡3 (4), distinct, and ≠3,7.
* *Integrality and units.* p≡b to precision v_ℓ(4i)+1 at ℓ≤B (at least 3 at 2) and mod q_s² gives F_k=1+(p−b)/(4iq_s)≡1 at every ℓ≤B, every l_j and every q_t. So F_k is odd. x₃ and F_{q_s} are nonzero mod ℓ≤B, l_i and q_t: the (b+q_s)=2q_t exclusion and l_i∤4i+1 are both needed, and both are stated.
* *Two-exponent lemma.* Mod l_i: p≡b, q_s≡b/(4i), the primes of i have exponent ≤v_ℓ(i), and F_k≡1. Mod q_s at k=q_s: F≡b/4. With constant exponent on a squarefree F_k, −1≡c forces l | numerator(1+c)>0, which is excluded by size. Correct.
* The "group contains −1" remark at k=q_s is correct (q≡3 (4)) and is used only as commentary.

**§4 lower bound (the weighted BV and the two-segment combination).** Correct.
* Segment 1, (Y,X^β]: dimension J+½, fundamental lemma at X^{δ/4} with s=1/(4δ), error e^{−c/δ}.
* Segment 2, (X^β,X^a]: inert primes only, κ=½. With g=0 below X^β, the dimension hypothesis still holds (checked). s=(½−δ/2)/(½−δ)∈(1,2). f(s)=A asinh√(s−1)/√s with A=2√(e^γ/π), so f(s)≍√δ; this matches z82 §4.1.
* Because the segments have disjoint prime supports, d₁d₂ are coprime and g(d₁d₂)=g₁(d₁)g₂(d₂). The vector-sieve cross-density issue handled in z82 via Nath–Xie does **not** arise here.
* The pointwise minorant ab ≥ a′B+Ab′−AB is valid, from (A−a)(B−b)≥0 with A,B≥0. Total level X^{1/2−δ/4} is within BV. The ρ(d)≤(J+1)^{ω(d)} CRT weights are handled by Cauchy with the trivial bound. Standard.
* *Tail.* x₃<X/2 and x₃≡1 (3) leave exactly 0 or 2 inert factors ≥X^a. The cofactor m≤X^{2δ} is split-supported.
* (3): the t-interval has length ≥X^a ≫ X^{1/5} level. Summing gives O(δ)·(δL/log Y)^{½}. With W/φ(W)≍log Y this is ≪δ^{3/2}V, against the lower bound ≫√δ V. Bookkeeping verified.
* *g>7 bound.* Extra dimension ½ gives a relative (log Y/L)^{½}→0. Valid as an upper bound, even though the class at primes ≤Y does not control x₇.

**§5 large primes and uniformity.** Correct.
* With r,t of different exponents, rt is fixed mod l and r^{e−f} is fixed with 0<|e−f|≤2. So r lies in ≤2 classes per exponent assignment. There are 3^{O(1/β)} assignments, a constant depending on β and J only.
* The t-progression mod W/(4s_k) is kept. Dimension count: t prime 1, p prime 1, x₃ inert ½, others J−1, total J+3/2. Summing 1/(mr) gives ≪_β 1/(l−1), uniformly over the ≤l−1 classes.
* The ratio to V is ≍(φ(W)/W)log Y/(l−1)≍1/(l−1).
* Order of choices is consistent: J,M → B,b → δ,β → l_i → q_s → Y,W → X→∞. Every constant compared across steps is independent of l, W and Y once Y≫_J 1.
* Note: the x₃ inert-free condition in this sieve is **essential**. Without it the exponent drops to J+1 and the bound loses (L/log Y)^{½}. It is present.

## Fixes (none blocking)
1. **(MUST at export) Priority.** Add explicit credit for, and a delineation from, z84 `BUDGET_MULTI` in §1. Also set the `Review:` field once reviews land.
2. §4: spell out the main-sum inequality in one line. Writing L_i ≤ V_i ≤ U_i for the lower and upper main sums of segment i:
   `L₁U₂+U₁L₂−U₁U₂ = U₁L₂ − U₂(U₁−L₁) ≥ V₁V₂[f(s) − o(1) − O(e^{−c/δ})F(s)]`.
   This uses L₂≥0 for s>1. At present "the resulting coefficient is ≫_J √δ" is only asserted.
3. §5: say that c depends on m's factorization and on the exponent assignment, and that the bounded number of assignments (3^{O(1/β)}) multiplies the two classes. ω(F_k)≤1/β suffices.
4. §4 tail: the case r=t, i.e. x₃ divisible by r², is covered either by the overcount or by an O(X^{1−a}) square cost. One clause would make this explicit.
5. §3: state that x₇'s primes ≤Y are not prescribed, and that this is harmless because only an upper bound on 7-failure is used.

## Coverage
* Fully hand-checked: §§1–5 and the F-table.
* Replays: `/tmp/rs2/chk.py` (sympy) checked the criterion, the Potter–Foxworth example and the 3/7 window logic, as reported above.
* A toy CRT replay of the §3 bookkeeping (`/tmp/rs2/toy.py`) hit its 600 s timeout before printing anything. **It is not part of this verdict**; per parent instruction it was not retried.
* Not done: an external literature or priority search, and the cited classical sieve theorems, which were taken as standard.
