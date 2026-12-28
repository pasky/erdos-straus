# Hostile cross-lab review — `notes/z122/WILD2.md` at `96ca4c1c9` (Opus 5.5)

Reviewer: Claude Opus 5.5 (side agent z122-rwild2). Author: Astra. Diff `b417d43b5..96ca4c1c9` touches only the note
(113 lines). There are no scripts or data to replay.

## Verdict: **ACCEPT-WITH-FIXES**. Triage **BARRIER-SCOPED / METHOD-CX** confirmed. STATUS delta: none

I found no mathematical error in §§1–4. I checked every main deduction line by line (below). The algebraic identities
and the §1 framework claims were also replayed by machine. The sieve steps in §3 follow the reviewed z121 BANK §5
template, and I checked them at that template's level of detail. The required fixes are about scope and labels: the
theorem is easy to over-read as "mixed cycles cannot force payment". Here is what it actually shows. At some soluble
primes, a **programmed, bounded family** of cycles of one rigid shape can miss everywhere.

No CLAIMED proof. No major flaw.

## 1. Replays (sympy, `uv`, `ulimit -v 4000000`, single process, < 1 min each; scripts kept out of tree)

| item | method | result |
|---|---|---|
| (4) `(Aty−Da)(p+y)=t(Ay²−By+D)` | sympy, eliminating p via `Dx=Ap+B`, b via `a+b=tx`; reduced mod `4gab=px+1` | remainder 0 |
| `y=(4ga²+1)/x` from `y=4gat−p` | same | 0 |
| Pell form `(2Ex+B)²−4AgE(2a−tx)²=B²+4AE`, `E=Agt²−D` | same | 0 |
| E=0: `Ag(2a−tx)²=Bx−A` | same, D=Agt² | 0 |
| §1 least denominator `<p/2` | all 1192 solutions, all 51 primes `p≡1 (8)`, `17≤p<1400` | 0 violations |
| (1) face test ⇔ level occurs in a solution | same primes; the solution-side levels are computed independently of the u,v test (divisors of `d²`) | sets equal at all 51 primes |
| cycle identities `h x_i=C_i`, `h≡7 (8)`; reciprocity `(w/p)=(w/h)` for `w∣M`, h prime; sign change ⇒ a letter with `(m/h)=−1`; 2-cycles pay (reverse edge `a=1`, and the inverse face at h) | all simple cycles of length ≤4 for primes `p≡1 (8)<700` (20 cycles, 5 of length 2, 8 sign-changing) | 0 failures |
| paid reversal ⇒ direct-face hit at x (needed to connect the theorem to §1's invariant) | every edge and every `a∣m/4` for primes `p≡1 (8)<900` (988 paid reversals) | 0 failures |

The construction itself cannot be replayed numerically: `L≥3` needs `h≥3¹²⁰`.

## 2. Line-by-line check (all OK unless flagged)

**§1.**
* The least-denominator argument is correct. If `a>p/2`, then `p` divides c only. Type I then forces `k≤1` against
  `k≡3 (4)`, and Type II forces `a≤p/2`.
* The iteration `(M−1)x_1=pC_1` is correct, as is the converse via `m_iC_{i+1}=C_i+M−1` with `(h,m_i)=1`.
* `3C_i<M` holds by the geometric bound with `m≥4`.
* Reciprocity at w=2 and for odd w is correct: `(w/h)=(h/w)(−1/w)=(p/w)=(w/p)`.
* The face triple (1) is correct, including that k is coprime to each B.
* "Two steps pay" is correct: the reverse edge gives `x_1∣p+x_2`, and `m_1·1∣M/4`.

**§2.**
* Alphabet count: 8+24+64+2=98.
* Sign programming: `(x_i/p)(x_1/p)=(D_i/h)` via §1 reciprocity, and the free letter sets the sign entering each block.
* Generic choice avoiding (2): the triangular exponent change makes any nonzero vector a nonconstant monomial in the
  pairwise nonassociate linear forms `v_1,…,v_{j−2},−1−Σv`. The bad set is `O(L¹⁰⁰/h)` of all `h^68·h²` choices. The
  sign-admissible set has proportion about `2^{−98}`. `L¹⁰⁰/h=h^{−1/6}→0`.
* Exponent ranges in (2) are sufficient. On the inverse face the 2-exponent is at most `≈396L≤500L` after rewriting
  `Q_b≡b/4` and `T≡K^{−1}`, and `|e_b|≤2L`.
* Prefix-sum coprimality to every `Q_b` is correct: reduce mod Q, truncate at the first occurrence, set later primes to 1,
  and use the size bound. A_n uses only `m_1…m_{n−2}`, so r and m_n never enter.
* Simplicity is correct: a subcycle avoiding the last edge has product `≤dr<p`.
* (3), `B≍r` and `x_n≍P/r` are correct.

**§3.**
* Progression compatibility is correct: `−1/h≡1 (2^J)`, and `h≡1` modulo the odd part keeps `p+h` and `ph+1` at 2 there.
* `v₂(p+h)=J+1` and `Q_b∤p+h` hold.
* Level-3 solubility is correct: `l∣(p+3)/4`, `l+1≡0 (3)`, and l divides neither tail.
* Single-letter closure is correct on all three faces of h. The static face misses by size without p. With p it loses
  `h^{o(1)}` classes. On the direct face, `p²≡−2^f` is impossible since `−2^f` is a nonresidue.
* Lower count N and BV moduli `Wrd'≤P^{.26}` are correct, with r recovered as the unique prime above z.
* The upper-sieve comparison ratio is `O(1/σ)`, independent of h: the `W/φ(W)` from Mertens cancels.
* The tail-digit elimination is correct: the largest group goes, the rest is `v≪P^{2/3}`, the marked prime lies in ≤2
  classes mod h, and the loss is `O(L^{99}/h)N`.
* Order of quantifiers: σ is absolute, then J(w), then h large, then P.

**§4.**
* First vertex: `r∤(p+B)(pB+1)` holds because `A_n−1≠0≠h²−A_n` are fixed. The elimination form, with `|j|≤2` and
  `1≤|k|,|l|≤2`, is correct. The j=0 size bound is correct (the true bound is `≥B^{1/4}/2`; `B^{1/10}` is generous). The
  harmonic count is right, and the total is `P^{1−δ/10+o(1)}+P^{2/3+10δ/3}=o(N)`.
* Later vertices, direct/static:
  * Reduction to `x∣FU+GV`, `(F,G)∈{(1,1),(−B,A)}`, is correct.
  * Nonzero case: `VW≪r²`, and the right sides are odd and `O(r⁵)<x` in all three (F,G) orientations (checked).
  * Zero case:
    * Static gives `B/g∣Ap+D`, with gcd(A_i,D_i)=1 so the count is honest.
    * Direct gives `B/g∣A+D`: impossible for i<n by size.
    * At i=n, `g=1` and the condition reduces exactly to `A_n∣m_n/4`, which is impossible since `m_n∣KT`, A_n is coprime
      to K, and T is rough.
* Later vertices, inverse: the lemma's chain `P≪tHy²`, `g²t³≪H³P`, `O(H^{3/2}√P)` pairs, then `P^{o(1)}` per pair
  (positive RHS needs `B²>4AD`, which holds at i<n and at i=n for large r) is correct.
* Root exclusion at i=n: with `y∈{y',y'r}`, `y'∣d`, each case pins r to a fixed number or forces `h²=1`. The note's
  "product A vs A/h²" phrasing is a correct compression.
* §5 (heuristic) is also consistent. The resonance gives `xy−1=4gu²`, `p+y=4guv`, hence `pu/v≡−1 (mod y)` with
  `pu·v∣p(p+y)/4`. That is a direct-face Type I hit at y (one denominator divisible by p).

## 3. Required fixes (by location)

1. **§0 Scope**: add the shape of the counterexample. As p→∞:
   * h is fixed, so `h=p^{o(1)}`.
   * L, the number of cycles `2^L−4` and all lengths are fixed.
   * Every selected cycle has bounded labels except `m_{n−1}=4Q_b r` with `r∈(p^{.001},p^{.002}]` and a single rough
     label `m_n≍p^{1−O(δ)}`.
   * The vertices are `x_1≍r`, `x_2…x_{n−1}≍p` and `x_n≍p/r`.

   State explicitly what is **not** addressed: product levels `h≥p^c`; cycles with all labels `≤p^{1−ε}` (smooth M);
   cycles through a prescribed vertex (e.g. the least-denominator shell); minimal or extremal cycles (minimality is
   unused, as in z121 CROSS); and all cycles at p.
2. **§0 Result / commit wording**: "exponentially many" means `2^L−4` in L. That number is fixed (bounded) relative to p.
   Say so.
3. **§0 Label**: add **quadratic reciprocity**, which the sign claim `(x_i/p)=s_i(x_1/p)` needs through §1. Also add the
   **divisor bound**, the elementary Jacobi-sum count and the polynomial zero bound over `F_h` (all used in §§2–4).
4. **§1 or Theorem**: state the refuted hypothesis explicitly. For example: H = "if, at p, mixed cycles of all sign
   patterns and lengths 3..L share one product level h, then h or some vertex of these cycles has a paid reversal or face
   hit". Add the one-line link: a paid reversal at x (`x∣y+a` or `x∣y+pa`, `a∣m/4`) is a direct-face hit at x with
   `(u,v)=(y,a)` or `(y,pa)`. So the theorem kills every paid reversal on every selected edge. This was replayed in §1
   above.
5. **§0 Review**: point to this file.

Nits (optional):
* §4 lemma: `y≤p+1`, not `y≤p`; it is used only for size.
* §0 "Two steps would pay" → "(length-2 cycles always pay, §1)".
* Mention that the result is non-vacuous only for `h≥3¹²⁰`.

## 4. Triage and export

* **BARRIER-SCOPED / METHOD-CX.** It has the same root cause as z121 `BANK` §5, `FREE` §§2–5 and `CROSS` §§1–4: the
  rough-tail digit closure shuts any fixed finite configuration of levels at soluble primes.
* **Merge** it as one clause into the existing FRONTIER §6 line "Returning from square multiples" (the line already
  listing BANK/FREE/CROSS). Do not add a new line.
* WAVES `−` line only. STATUS: none.

## 5. Coverage: what was not checked

* Not checked beyond reading:
  * BV, fundamental-lemma and upper-sieve error bookkeeping (it follows the BANK §5 template, accepted at that level);
  * the Dirichlet/CRT existence of the Q_b and of h;
  * the cited sources z120 `LIULIFT` §5, z84 `GEOM_LATTICE` §2, z83 `ES_JUGULAR` §1, `Z52D_HYPERBOLA` §2, z116 `REMDESC`
    §12 and `notes/z122/WILD.md`. The face test (1) and the shell implication were replayed directly instead.
* The asymptotic construction itself was not replayed (infeasible).
* Priority: not checked; no priority claim is made.

---

# Supplement R1: delta `96ca4c1c9..f8413fbea` (final R1 pin `f8413fbea`, author commit "include marked edges and couple return charges")

## Final R1 verdict on `f8413fbea`: **ACCEPT-WITH-FIXES**

* §§1–4 at `f8413fbea`: BARRIER-SCOPED / METHOD-CX, unchanged.
* New §6: elementary METHOD lemma plus Assessment. Its algebra and Jacobi claims are correct and replayed.
* No CLAIMED proof. No major flaw. STATUS delta: none.
* The verdict on `96ca4c1c9` above stands. All of fixes 1–5 in §3 above still apply to `f8413fbea`, because none were
  addressed by this delta. Fix 3 now also covers §6.

## S1. Changes to §§1–4 (checked by reading and algebra)

* **Edges with `2∣m`, `4∣m_n` only.**
  * `h≡7 (8)` still holds: `v₂(M)≥2+(n−1)≥3`.
  * The new bound `C_i/M≤1−2^{−n}<1−1/M` (needs `M≥2^{n+1}`, true since `m_n≥4`) correctly replaces `3C_i≤M−1`.
  * Simplicity still holds (subcycle product ≥2).
  * The 2-cycle payment still holds: the paid reversal is on the last edge with `4∣m_2`, and `m_1∣M/4` since `4∣m_2`.
* **Vertex classes.** `x_i≡1 (4)` iff `v₂(m_i)=1` (`m_ix_{i+1}≡2`, so `x_i≡2−p`), and `x_i≡3` iff `4∣m_i`. Correct.
  * *Wording fix:* "all vertices are odd by `p+x_i=m_ix_{i+1}`" does not follow from that equation. The reason is
    `hx_i=C_i` with `C_i≡1 (2)`.
  * Classes `≡1 (4)` are never levels. All three faces give numerators `≡3 (4)`, and reduction only removes a power of
    p. So restricting §4 to class-3 vertices is legitimate.
  * All §4 inputs survive: A_n is odd and coprime to K, A and B are odd, `4∣m_n`, D_i is fixed for i<n, and `c_n=3`
    keeps x_n eligible.
* **Two realizations `2Q_{b,1}`, `4Q_{b,2}` (196 primes).**
  * The dyadic budget is correct: `2(n−1)` from the letters, with `v₂(m_n)≥2` iff `n≤L`.
  * Q-usage is at most `n−1<L`.
  * The widened (2) suffices. Per prime the digit is ≤2L (L from M/4 plus L from `T^{±1}`), so `|e_b|≤4L` after grouping.
    The 2-exponent is about `2L+98·(2L+4L)+2L≈592L≤1000L`.
  * The test count stays `O(L^{99})`, so the loss is still `O(L^{100}/h)`.
  * The §3 correction ("`O(L^{99})` distinct residues, not words") is **needed and correct**. There are `O(L^{197})`
    small-digit words now, but the marked-prime cost counts distinct target classes mod h.
* **WILD marked edge.** `c_1=3`, `c_2=1`, `s_2=−1` gives `4∣m_1`, `x_2≡1 (4)` and `(m_1/p)=(x_2/p)(x_1/p)=−1`.
  Correct.
* **WILD cross-claim.** I checked it against `notes/z122/WILD.md` §2 at `6b2b199bf`, which is not in the f8413fbea tree.
  There `H=(kx−1)/a`, `(N/a)x=y+Hp`, hence `x∣1+aH`, and §6's `D=N/a`. Correct. WILD also requires `y≡1 (4)`, which §6
  drops.

## S2. New §6 (line by line)

**Definitions and identity.**
* `D=ky−H=(pH+y)/x` is correct, using `ay−x=p`.
* `pk+1=aD` is correct, using `xk=1+aH`.
* The identity `4/p=1/(uy)+1/(puD)+H/(uyD)` is correct: `ayD=pD+xD=pD+pH+y`.

**The gcd equalities.** `g=(H,uyD)=(H,uy²)=(H,uD²)` holds because `D≡ky`, `y≡xD (mod H)` and k, x are units mod H.

**The Jacobi relations (5).**
* x and k are odd and ≡3 (4): `p+x=4uy`, and `1+aH≡1 (4)`.
* For odd `l∣uy`: `(l/x)=(−x/l)=(p/l)`. For odd `l∣uD`: `(l/k)=(−k/l)=(p/l)`.
* At 2: `2∣uy` forces `x≡7 (8)`, and `2∣uD` forces `k≡7 (8)`.
* Hence `(a/x)=(a/k)=χ_p(a)=−1`, and `aH≡−1` with `(−1/x)=(−1/k)=−1` gives `(H/x)=(H/k)=1`.
* `(g,xk)=1`, so `(R/·)=(g/·)=χ_p(g)` using both gcd forms. Correct.

**The "not 2 or 3" consequences.**
* R=2 forces `x≡7 (8)`, then `2∣uy`, then `2∣g`.
* R=3 forces `x≡2 (3)`, so `3∣p+x` (since `p≡1 (3)`), then `3∣uy`, then `3∣g`.
* Corollaries: H≤3 always pays, and `H=2b,3b` with `b<Q` pays. Correct.

**At the minimum.**
* `H_*<Q` or `<3Q` is correct. The edge has `y=1`, `x=Q` or `3Q≡3 (4)`, and `χ_p(3)=1` at `p≡1 (12)`.
* The proof of `Q<√p` is correct: `p=qQ+r` gives `χ(r)=−χ(q)`.
* `k<a` is correct: minimality forces `H<x`.
* `x<a` holds via `x'=x−a`, `H'=H−k`. There is one edge case, `H=k`, which forces `H=1, x=a+1` and pays anyway.
  *Nit:* say "unless H=1".
* Prime absorption `l<Q` is correct: the label la is still negative, and the charge is `H/l`.
* The unpaid-4 conditions are correct: `y,D` odd, `v₂(a)∈{2,3}`, and `x≡k≡3` resp. `7 (8)`.
* The unpaid-5 conditions at `1 (840)` are correct: `x≡k≡1 (5)`.
* "6 need not follow" is correct.

**Replay** (`uv`/sympy, `ulimit -v 4000000`, one process, about 25 min). Coverage: all 383 primes `p≡1 (24)` in
`(100,30000)`, all 4 730 154 edges with `4∣a`, `χ_p(a)=−1`, `x<p`, at the least H and at H+x.

| check | result |
|---|---|
| identity, D integrality, `pk+1=aD` | 0 failures |
| the three gcd forms coincide | 0 failures |
| (5) | 0 failures |
| R∈{2,3} with `χ(g)=1`, `(R,g)=1` | 0 |
| H≤3 unpaid | 0 |
| global minimum `H_*<Q` / `<3Q` | 0 failures |
| `x<a`, `k<a` at the minimum | 0 failures |
| small-prime absorption at the minimum | 0 failures |

* **The unpaid-4 and unpaid-5 branches are vacuous in this range.** The restricted minimum triple **paid at all 383
  primes**. This is EVIDENCE the author does not state. Suggestion: add it as EVIDENCE with its range, and do not upgrade
  it.
* So the unpaid-4 and unpaid-5 statements were checked only by algebra, not by instances.

## S3. Additional required fixes for `f8413fbea`

6. **§0 Label**: add "§6 elementary (Jacobi reciprocity, least-nonresidue bound)". In general add quadratic/Jacobi
   reciprocity (fix 3).
7. **§0 Triage**: add "§6: METHOD (elementary reduction) + Assessment; no forcing". Suggest a one-clause FRONTIER §7
   refinement only if an existing MIRROR-minimum lead is kept. Otherwise WAVES only.
8. **§2 wording**: give the parity reason for odd vertices (`C_i` odd), as noted in S1.
9. **§6**: add "unless H=1" in the `x<a` step.
10. **§6**: say "restricted minimum" consistently, with "every actual WILD §2 return" pointing to WILD.md, and make
    clear that this is an upper bound on the WILD minimum, not an equality.

## S4. Not checked in the delta

* z111 `MIRROR` §18: only the "direct minimum" paragraph was read. The "restricted-modulus variant" is Assessment.
* z112 `DRIFT` §7 and z121 `CROSS` §1 cross-references: not read.
* No instance of an unpaid restricted minimum was found, so the §6 branch conditions are untested numerically.
