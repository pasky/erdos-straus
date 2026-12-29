# Hostile cross-lab review: z128 SCARCITY §4 at 10ae2ecab (Opus, reviewing Astra)

Object: `git show 10ae2ecab:notes/z128/SCARCITY.md`, diff `616bc4304..10ae2ecab`. Only the note changed (+102/−1): the new §0
line "Result (§4 …)", the Review line, and §4 (theorem, mark dictionary, §§4.1–4.3, Limit). No scripts or data in the diff.

**Verdict: ACCEPT-WITH-FIXES.** The fixes are form, label and scope wording. I found no mathematical gap in §4.
**Triage agreed: BARRIER-SCOPED, STATUS delta none.** It is a one-step, almost-all obstruction on the REMDESC §1 level graph,
not a statement about ES exceptions. No CLAIMED proof, and no major flaw.

## 1. Coverage

Checked line by line by hand, with symbolic or numeric replays where noted:
* Mark dictionary against REMDESC §1 (state `4G(uv+te)=P+ct`, labels `t, L_u, L_v`, moves = share any label). The
  secondary formula `4gja−c`; all labels ≡3 mod 4 at p≡1 (4); the three denominators and that they sum to 4/p; the
  face list (10); the three reduced residuals and their coprimality for z<p.
* Start labels: `m=4G(ju+e)−1`, `W=4G(jv+e)−1`, `v=(p−lk)/(4Gu)`, and identity (13) `RW=(p−lk)²+4Dp`.
* §4.1: all three faces at k, the h-smallest-primes trick (f≤X^{.05+o(1)}), `Σ1/f≤X^{−c/20+o(1)}`, the CRT count (11), the
  third-face w-count including the `(f,st)` bookkeeping and the bound `Σ(f,st)/(st)≤(1+2log X)²3^{ω(f)}`.
* §4.2: all three faces at m, including the size argument forcing `ga²=D`, the squarefree step `a|u`, the two
  "transposes" back to §4.1/§2, both `b=4Da` equalities, the second-face zero case (Gu|x gives a paid root), and all three
  third-face branches. Those are (a,g); (a,j) with the monic-root degeneracy routed through (11); and (g,j), meaning
  `gj²=k`, discriminant zero, and nonzero discriminant via ideal counting plus units.
* §4.3: all four roles (II primary and secondary, I primary and secondary), the size reductions, the parameter counts, the
  integer comparison in I secondary, and all three polynomial-identity contradictions.
* Exponent bookkeeping: triples `X^{.33328}`, quadruples and R `≤X^{.49492}`, and the face totals `X^{.83}`, `X^{.92}`,
  `X^{.999947+o(1)}`, `X^{.9898+o(1)}`. Also η, and that the BANK §8 sizes fit (9).

Replays (scratch `mktemp -d`, uv + sympy, each under 90 s, one process, well under 1 GB):
* SymPy: (12) is exactly `k·(state equation)` plus the right side. The discriminant is `16gk(gj²+4D²−k)`. Solving the
  coefficient identities gives exactly the claimed relations: II secondary `D(l−1)=l²k`; I primary is equivalent to
  `(lk−D)s=k` (checked by multiplying the radical solutions); I secondary `H=4k(k+1)`, `D(2k+1)=lk(k+1)`.
* Exact enumeration at p≡1 (8) primes <1500: 1601 marks of both types (II all t; I with t≤4p). Every label ≡3 mod 4. The
  secondary formula, the 4/p sum and the face map (10) hold. The I-secondary product `L_aL_b=p²+4gj²` holds. On 623 II
  states with 0<e<u<k/2 (k<60) the formulas for m, W and v and identity (13) all hold. 0 failures.
* Illustration p<6000, k<40 (I marks only with t≤4p). Where W>2p+4, the regime that §4.3 actually uses, the only label
  coincidence was 1 hit in I primary, and it satisfies the §4.3 equation. With no size restriction, II-primary and
  II-secondary-at-a hits do occur, but only where `R≳p`. That is outside (9), where `R≤X^{.495}`, so this is consistent
  with §4.3's size reductions, not a counterexample. This is only a sanity check, not evidence for the asymptotic count.

Not checked: §§1–3, which per the brief are taken as given. That includes the EXTREME §1 moment and the §2 theorem used
on the first faces. BANK §8 itself was not checked; only its size parameters were compared with (9). REMDESC beyond the §1
definitions was not checked. No larger numerical sweep was run.

## 2. Substance: the sharpest points, stress-tested

1. **Mark dictionary (priority).** Correct, and consistent with REMDESC §1. SCARCITY relaxes the mark conditions: g need not
   be squarefree, u<v is not required, and t′≡3 mod 4 is derived rather than assumed. Only necessity is used, so the
   relaxation is safe for upper bounds. The face reduction (10) is sound for z<p, which holds for k and for m
   (`m≤(p+X^{.334})/3`). §4.3 correctly avoids (10) for W, which is ≫p^{1.5}, and argues from the mark equations directly.
   The note uses four roles (II pri, II sec, I pri, I sec) and three faces (II pri = I sec on face 1). Both decompositions
   are exhaustive.
2. **§4.3 large-label identities.** All correct.
   * *II primary:* `t′≤(p+4)/3<W`.
   * *II secondary:* the label at the smaller arm is ≤2p/t′+1, so W sits at b and `4Tt′W=(p+t′)²+4Tp`, with `Tt′≪R` from
     `t′≤(p+4)/3` and `W≥p²/(2R)`. The identity forces `D(l−1)=l²k`. Here `l−1=4Ge−2` is even and coprime to l, so it
     divides odd k, which is impossible. This needs e≥1, secured in §4.1.
   * *I primary:* `s≤p+2/t′`, so s≤p since t′≥3. Then `4gj²s(W−1)≤4p²` gives `gj²s≪R`. The identity gives
     `(lk−D)s=k`, `s=2D−lk`, so `(s,k)=(2D,k)=1`. With `s≡3 (4)` this is impossible.
   * *I secondary:* W sits at the larger arm. The integer comparison is right. `(s−R)/R` is a nonzero multiple of 1/R
     (s odd, R even), the error `O(X^{−.666})` is `o(1/R)`, so s>R. Then `(1+s/p)²≤4` gives `H≤8R/(s−R)`, and the
     `(s,H)` count is `≪R log R`. The identity gives `D(2k+1)=lk(k+1)`, so k|2k+1, impossible for k≥3.
   * Each nonidentity is a nonzero polynomial of degree ≤2 in p, so it has ≤2 roots. Total
     `Σ_quad R log R ≤ X^{.9898+o(1)}`.
3. **§4.2 nondegenerate (g,j) case.** Correct. For A>0 a square, the divisor bound applies. Otherwise the principal ideal
   of `z+w√A` divides `(N)`, N≠0, giving `X^{o(1)}` ideals. Units: ≤6 in imaginary fields, O(log X) in real fields,
   because both conjugates are polynomially bounded and have product |N|≥1. The degenerate cases are complete: A=0 ⇔
   gj²=k (counted, `X^{.919}` total), and discriminant 0 forces A<0, leaving a single point.
4. **Tight margin.** The (a,g)/(a,j)/(g,j) total is `X^{.33328+.66667+o(1)}=X^{.999947+o(1)}` against 1−η≥.99998. That
   is valid but only `3·10^{−5}` of room. It is worth stating explicitly; see fix F5.
5. **Transposes.** In §4.2, face 1, the sub-case `Gu|(k+1)/4` depends only on (k,G,u). It produces a genuine mark with
   primary m and II secondary k, so it is rightly charged to the §4.1 second face at k. That uses the ω(x) hypothesis
   through (11). The logic is sound. The wording "one must use G" should be "one can use G" (F4).
6. **Scope and Limit.** "Limit" is accurately scoped: a mark at the end of any path must avoid all three start labels, so
   at least one intermediate state is needed. No multi-step, component or pointwise claim is made. Hard classes mod 840
   have positive density, so "density one" also holds inside each hard class. Falsifier screens are unaffected. The
   statement is almost-all (F4-compatible), and it uses the 4-specific residue facts (labels and s ≡3 mod 4), so F2 is
   fine. No claim is made at composites or squares.
7. **Non-vacuity.** §4 goes beyond §2, which only removes face 1 at k. Away from (9), label sharing really occurs: the
   unrestricted replay finds hits. So the size hypotheses matter, as the note says.

## 3. Required fixes, by location

* **F1 (§0, "Result (§4 …)" line; §4 theorem header): label.** "PROVED rel. REMDESC" is wrong in form. REMDESC is an
  internal note, and no REMDESC theorem is used, only the §1 definitions of state, mark, label and move. (10) is reproved
  in the note. Replace it with: "PROVED (elementary): §2 (hence §1/EXTREME §1, divisor bound, Mertens, Stirling), divisor
  bound, unique ideal factorization and unit bounds in quadratic fields; definitions from REMDESC §1." Keep triage
  (BARRIER-SCOPED) separate from the label field.
* **F2 (§0 §4 line): scope.** "in any of the nine pairs of positions" is unclear. Write: "for each of the three start
  labels, in every mark role (II/I primary or secondary, i.e. all three faces of (10))". Write "any start (3) satisfying
  (9), F|x not required; this includes every BANK §8 start" instead of "any BANK §8 start of (9)".
* **F3 (§4 theorem): BANK fit.** Make explicit that BANK §8 starts need `0<c<min(1,c_ε/log 2)`, as in §2, and that for fixed
  ε<.01 one has `k≤(2X)^{θ+ε}≤X^{.16164}` and `G≤(2X)^ε≤X^{.010}` for large X.
* **F4 (§4.2, first face): wording.** "to see k as a secondary one must use G with these arms" should read "one can use
  G…". State why `(m,4D)=1` holds: gcd(m,D) divides p and D<p, and m≡3 (4). This is what licenses cancelling 4D in
  `m|4a²g+1`.
* **F5 (§4.2, end): margin.** State the margin explicitly: `.33328+2/3=.999947<1−.00002`.
* **Minor (optional).**
  * In §4.1, "From the primes counted in (9)" should read "For p admitting a start with (9)".
  * In §4.3, `O(R log³(2R))` can be `O(R log(2R))`.
  * In the mark dictionary, the pointer "REMDESC §22.1" should be "REMDESC §§21–22 (three faces)".

Gate: this is a single cross-lab hostile review, sufficient for BARRIER-SCOPED. Nothing is to be promoted to STATUS.
