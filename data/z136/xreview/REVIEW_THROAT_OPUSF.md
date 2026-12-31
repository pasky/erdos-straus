# REVIEW_THROAT_OPUSF — hostile cross-lab review (Opus) of `notes/z136/THROAT.md` at 25c551dd9

Reviewer: Claude Opus (side agent z136-rthroatf). Author: Astra. Object: `git show 25c551dd9:notes/z136/THROAT.md`;
`git diff fe0055107..25c551dd9` touches only that lane file (plus two z135 review files). No scripts or data were added
by the lane, so there is nothing to replay from the lane. BP is taken as given from
`.pi/side-agents/campaign-z136/bp/bar.txt` lines 42–67, 94–146, 316–335 ((V) over ℚ, Thm 1.3, Cor 1.4, Lemma 2.3). I did
not audit BP itself.

## Verdict

**ACCEPT-WITH-FIXES for Theorem B (§§6–8), as CONDITIONAL on (V) over ℚ with empty boundary plus BP Cor. 1.4 (unrefereed).**
I found no mathematical gap in §§6–8 as an application of BP. The required fixes are about form and scope: §0 and the
STATUS delta leave out the congruence and the numerator hypotheses, and §0 is not in the required format. **§§1–5 are
NOT reviewed here** apart from the spot checks listed in §4. Their STATUS delta needs its own review before promotion.

Triage: **RECORD (conditional, upper side)**. Merge it into the existing STATUS §1B row "All numerators — CONDITIONAL…"
(line 83 at 25c551dd9) as a replacement for that row's last sentence. Do not add it as a new "prioritized" row (6-line cap).
No ES consequence follows, and nothing here is a CLAIMED proof.

## 1. Theorem B: line-by-line audit

**Table (§7) and reduction of R/Z.** With p∤m: if p∤X then gcd(mX−p,pX)=1, so R=mX−p and Z=pX. If X=pT then
`(mT−1)/(pT)`, gcd(mT−1,T)=1. This gives S (p∤mT−1) or Y (R=(mT−1)/p, Z=T; this stays reduced even if p²|mT−1). The
values of x−1 (R/p, R, pR) are correct. R≡3 (4) holds on all faces and uses 4|m and p≡1 (4). The three faces are exhaustive.
p|T on S is not a gap: there χ(R)=χ(−1)=1, so (6) excludes it.

**p|m vacuity (§6).** R=(m/p)X−1, Z=X, and 4|(m/p). For odd l|X, reciprocity with R≡3 (4) gives (l/R)=(−1/l)(R/l)=+1,
since R≡−1 mod l. If 2|X then R≡7 (8). So (w/R)=+1≠(−1/R)=−1. ✔ (In the replay below, 0 hits with m=4p.)

**Necessary tests (6).** I checked all three faces by hand, including l=2 (R≡−p mod 8 on X and Y, matching χ(2)) and the
p-letter (p/R)=χ(R), which equals χ(mX) on X. ✔

**V_d and its threshold.** Irreducibility: the polynomial is linear in L, and (x−1)B−1 is irreducible and does not divide
x^{2d}. sympy confirms this for d=1,2,3. The 2-form identity dx∧dJ=(x−1)dx∧dB holds. dlog∧dlog has at most simple poles.
At divisors centred in the affine part: if v_E(J)=0, dx∧dB/J is regular. If v_E(J)>0, JL=x^{2d} forces v_E(x)>0, and the
factor x/(x−1) kills the simple pole. This also covers divisors over affine singular points. So K+B is effective and the
threshold is 0. ✔

**Polynomial-curve exclusion (§7).** I checked every step:
* x is nonconstant, since JL=x^{2d} with x constant forces a point. J is nonconstant, since otherwise J≡−1 at a root of
  x−1, against J>0. At the zeros of J, x=0, so A=B=−1.
* The local lemma (disks where ‖J‖=1):
  * The disks are disjoint because the norm is strictly monotone in the radius.
  * They cover |J|≤1, using the closest-root identity.
  * ‖A‖=‖B‖=1, from ‖A‖,‖B‖≥1 and ‖AB‖=‖1+J‖≤1.
  * Equal root fractions per disk: max/min principle on the tree. Leaves are at 0, and the outgoing slope is the sum of the
    incoming slopes. A positive maximum forces s_out≥0 and s_out≤0, which propagates down to a leaf. The edges are positive
    since disjoint disks merge at radius |c−c′|>ρ.
  * Matching gives J(t)/A(t)^h ≡ lc(J)/lc(A)^h. The resultant identity gives (lc J/lc A^h)^a=±1, so the value is ±1 over ℚ.
* X face: v_p(A)=−1 excludes |J|≤1 by bullet 1, which also covers e≥d; the text states this only as "so |J|>1", and a
  half-line would make it explicit. Then h=d−e and J/x^h=(mX)^e p^{−e}w≡±1, so χ=+1, contradicting (6).
* S face: e is odd, so e≠0. The swap J↔L stays on V_d with polynomial B′, using `1+L=1−x^{2d}+L·A·B`. |J|<1 gives A≡−1,
  so x≡0 mod p, a contradiction.
* Y face: A≡0, J is a unit, so B is integral and w≡J≡−1 mod p. Then χ(w)=1, a contradiction.
* p≡1 (4) is used through χ(−1)=1.

The smooth-point→rational-parameter step is correct. BP's birational polynomial map A¹→Y lifts to the normalization (A¹)
and is an isomorphism there, because ∞ maps to ∞.

**§8 cutoff.** For l∈S∖{p} the support condition gives |v_l(w)|>d·v_l(Z)≥d, so ∏l^d≤B(w)≤H, hence the product is ≤H^{1/d}
and there are ≤H^{1/d} sets. S-integrality: away from p, v_l(x)≥v_l(Z) on every face, so J and L are integral off S. At
l|x−1 we have l|R, l∤Z, x≡1 and w≡−1 mod l^{v_l(R)}, so B is integral. Rankin's count of S-supported Q is H^{o(1)}
(#S≪log H since p≤H). BP is applied to the dilate Q·V_d. That dilate is a linear map fixing the hyperplane at infinity,
and BP is uniform in the coefficients. The box is H^{O_d(1)}, giving H^{ε/3}. The splittings of mX=px are bounded by the
divisor bound. Total H^{1/d+2ε/3+o(1)}≤H^ε. ✔ Overcounting across (S,Q) is harmless.

**Linked packets (§6).** If W>0 then w=Y/W=(RY−Z)/Z>0. Also w+1=RY/Z≡0 (R), and w is an R-unit because (Z,R)=1. A
numerator prime q∤Z cannot divide Y, so it stays in D, contradicting rad D|Y. So rad B(w)|Z. ✔ Inverse via (1). ✔ The
fixed-cap remark is correct (b>a forces v_l(Y)=a, v_l(W)=2a−b, so b≤2a+2E). The phrase "cap E on a square denominator"
should be defined (v_l(D)≤2E?).

**Consequences.**
* §6 "bound R instead of mX": mX≤p(pR+1) on Y. ✔
* "At m=4 every polynomial-height supported word on all three faces, with p∤R on X,S". ✔
* An unstated consequence: integral W (D=1) gives f₃(4,p)≪p^ε for p≡1 (4) under BP. That is weaker-looking than Hu's
  truncated-Vojta input, but adds BP's deduction. The note should state it with a priority caveat (BP's own applications
  were not checked by me).
* Theorem B complements §5 rather than superseding it. §5 allows extra unsupported primes T with a cap, while Theorem B
  needs support (used in (6)) but no cap. The note should say this.

## 2. Falsification attempts (all consistent)

Scratch `mktemp -d` (/tmp/tmp.fBzqcMx2pJ), `ulimit -v ≤4 GB`, timeout 45 s, one process, each run <4 s.
1. **(6) necessity.** Exhaustive box: p∈{5,13,17}, m∈{4,8,12,4p}, mX>p, X<p²+2p, and all w=∏_{l|Z} l^{a_l} with
   |a_l|≤2. Result: **570 congruent hits (X 482, S 60, Y 28), 0 violations of (6), 0 hits with p|m.** R≡3 (4) was asserted
   for every row.
2. **2521 root-linked seed** (646, 76228, 11304164/289) from CAP_TO_ZERO §1. It is on the X face with R=63 and
   w=17³/2521. It satisfies the congruence and the support condition, with v₁₇(w)=3>v₁₇(Z)=1, so the transfer counts
   uncapped valuations. The root-exchange chain there grows geometrically, so it contributes only O(log H). There is no
   conflict with H^ε. The HSUPPLY p^i words are likewise O(log H) per R.
3. **Growth sanity check** at p=13. All tuples (5) with max(mX,B(w))≤H give counts
   840/1424/2018/3028 at H=4k/8k/16k/32k, a local exponent of about 0.5–0.8. That is **not** evidence against H^ε. The
   bound is ineffective, and a heuristic count of the same tuples is of order Σ_{n≤H}2^{ω(n)}/rad(n)·H^{o(1)}=H^{o(1)}
   (de Bruijn), which looks like a power at these ranges. The hits are dominated by w=kR−1 supported on primes of
   pk(kp+1). Neither replay can falsify an ineffective bound; they only check the arithmetic and the plausibility.
4. **§8 SWITCH example.** ab=D⁴+48, Σ1/·=1, and (xy)²z has only {2,3} in its denominator at t=1..5 (sympy). ✔
5. **Resultant identity** Res(A,J)=lc(A)^j(−1)^a on an example with J=AB−1. ✔

## 3. Required fixes (by location)

1. **§0, "Stronger result" and STATUS delta.** State the congruence `w≡−1 mod R` explicitly. "Signed words supported on
   the residual budget" means nothing without it: dropping it gives ≫H tuples, for example w=X. Also state `4|m, p∤m`
   (p|m vacuous), `p≡1 (4)`, `rad B(w)|Z`, the joint bound `mX,B(w)≤H`, upper bound only, ineffective.
2. **§0 format.** Give Theorem B its own AGENTS §0 block (Result / Label / Scope / Review / Triage / STATUS delta), separate
   from §§1–5, and change "Review: none" to point to the reviews. The label is "CONDITIONAL on (V) over ℚ with empty
   boundary, via BP Cor. 1.4 (unrefereed); independent of §§1–4 and of Hu's extension".
3. **STATUS delta.** Fold it into the existing §1B conditional row (replace its REFINE sentence by a sentence that covers
   rad D|Y at polynomial height plus D|gcd without height). Drop "prioritize". Keep the §§1–4 sentence out of STATUS
   until §§1–4 have had their own cross-lab review.
4. **§7 X face.** Add the half-line that e≥d is excluded because A=R/p is not integral (bullet 1).
5. **§6.** Define "cap E on a square denominator" (presumably v_l(D)≤2E). Add the f₃(4,p)≪p^ε corollary with a priority
   caveat (or say explicitly why it is omitted). Add one sentence on the relation to §5: complementary, not superseding.
6. **§0 "Actual exit".** Drop the `p≡1 (8)` restriction or explain it: the table and (1) need only p≡1 (4).

## 4. Coverage

* **Checked by hand:** all of §6 (Theorem B, p|m, linked packets, cap remark, Input BP against bar.txt), §7 (table, (6),
  V_d, ω, the polynomial-curve exclusion on all three faces, the full local calculation incl. tree and resultant), §8
  (cutoff, S-integrality, Rankin, dilation, recovery). From §5 only the root-linkage identity
  (kY−pX)(kZ₁−r²pX)=r²(pX)². From §1 only m≤3n^{A+1} and (1).
* **Replayed:** the computations in §2 (scripts inline below).
* **Not checked:** §1's theorem and §§2–4 (Hu adaptation: polynomial-curve lemma, rigidity test, Frobenius/Hom-scheme
  argument, marked-family and diagonal counting), §4's sharpness example, §5 apart from the identity above and its
  orbit/component applications, and BP and (V) themselves. Also no priority search.

## Appendix: replay snippets (scratch only)

`chk.py`: (6) box, 2521 seed, SWITCH identities, V_d factorization, resultant. `cnt.py p H`: counts all (m,X,u/v) with
4|m, p∤m, max(mX,uv)≤H, rad(uv)|Z, R|u+v. Both run under `uv run --offline --no-project --with sympy`. They are short
enough to rewrite from this description.
