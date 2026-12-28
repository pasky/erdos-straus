# Hostile cross-lab review: z123 ORBIT round 2 (§5), commit 383f59803

Reviewer: Claude Opus (this session, `smart`/Opus lane). Author: Astra. Scope: **only** the round-2 diff
`git diff 740339b2a..383f59803 -- notes/z123/ORBIT.md`. This is §5 plus the §0 edits. No scripts or data changed in that range.
§§1–4 are taken as stated (separate reports). I checked only their interfaces with §5: (3), (4), (6), the §4 ending-type
classification, THREE §8 and EISEN (7).

**Verdict: ACCEPT-WITH-FIXES.** The fixes are minor wording, clarity and replay items. I found no mathematical flaw. There
is no CLAIMED proof of ES here and none is asserted. Triage METHOD-CX (FRONTIER §6, one line), STATUS delta none: both
agreed.

## 1. What I checked, line by line

**§5.1 construction and arithmetic (all verified by hand and replayed).**
* `P=4w−q=8R²−64R+1`, `z=P−5` even, `K=6z−P=5(P−6)≡7 mod 8`, `P≥73`, `K>z>4`.
* Mod 5: `R≡4` gives `q≡0`, `P≡3`, and `−24+2z−w≡0`. Hence the reduction of `K | 3V−w+z/2` to
  `3(q/5)a≡(24+2R²−2z)/5 mod P−6` is right.
* `gcd(3q/5,P−6)=1` holds: `P−6≡1 mod 3`. Also `512P≡1 mod q` (since `64R≡1`), so `512(P−6)≡−3071`, and
  `gcd(575,3071)=gcd(5²·23,37·83)=1`. `gcd(840,P−6)=1` holds because P mod 1680 is fixed by `R mod 840`. That also makes
  `z/2 mod 840`, and hence `p≡1 mod 840`, well defined (at R=9, a=1 we get p=21841≡1).
* Identities (10): `p=qe−64R²=VP−2wz` and `UK=p+z²`.
* Reducedness: `p≡−64R² (q)`, `p≡−2wz≡10R²·2 (P)` with `5∤P`, `p≡−z²≡−1 (P−6)` and `p≡1 (840)`. All are units.
* `U≡3 (4)` from the determinant. U>K and the size conditions follow for large a.

**Linnik clause (AP existence and magnitude).**
* Let `a₀∈[R¹³,R¹³+T)` be in the a-class. Since `2^hT>4R¹³` and `h≥1`, we get `a₀<R¹³+T<2^hT`. So a₀ is the least
  positive member of its class modulo `2^hT`.
* Every prime p in the class has `a>0`, because `a≤0` gives `e<0` and so `p<0`. Hence `a≥R¹³` and both size conditions
  hold automatically.
* The modulus of the p-progression is `qP·2^hT ≤ 2^12·R^16`. It is reduced, because 2 already divides T. Linnik gives
  `p≤R^{O(1)}`, so `R/8≥p^δ` with `δ≈1/(16L)`.
* Note that `a≥R¹³` forces `p>R^14`, so **δ<1/14 is inherent** in this construction. The claim is correct as "some
  absolute δ>0".

**§5.2 approach, payment and r_M=3.**
* The matrices at the cut, after `a,1`, and at the end follow from (6) and (9)–(10). All three are replayed.
* Overlap at the cut: the images of ±1 are `(e−2w)/(q−16)>0` and `−(e+2w)/(q+16)<0` once `e>2w`. Their geodesic, a
  diagonal of MQ, crosses the imaginary axis, a diagonal of Q, at an interior point. So the claim is correct.
* NB `e>2w` fails at a=1 (21841: `e=47<324`). That is why §3 uses different images there. The size hypothesis covers it.
* λ=4/R² in lowest terms (R odd), `a=8`, `b=gcd(2R,s)=2R` since `s=2R(e−R)`. The primewise interval of (5) gives exactly
  `t∈{R/8,R/4,R/2,R,2R}`, consistent with the claimed minimum.
* The outputs `(R,16,e−R),(16(e−R),1,16R)` satisfy EISEN (7): `p=64R(e−R)−e`. This is Type II with `D₀=16, d=1`.
* At `t=R/2` the outputs `(4R,4,4(e−R))` are mutual reverses, so the II₁ remark is right.
* Cost (4) of J: `(3+2+1)/2=3`.
* Cost one is excluded. Mixed: `2z|K+1 ⇔ 2z|z+4`, impossible. B₀B₀: needs K>U. A₀A₀: I recomputed `z=2u−2hK` with
  `K=4ui−1`, and `z=−2b+2hK` with `K=4bi−1`. Both contradict `0<z<K`.

**§5.3 optimality.**
* (11) follows from EISEN (7) for either tape. The symmetry identity is `4u′v′w′−u′−w′=pv`.
* Exhaustiveness: a winding-one output needs `sw(F′)+sw(G′)+[last letters differ]=2`. I enumerated (2,0), (0,2),
  (1,1, both ending in B₀), (1,0 differing), (0,1 differing) and the empty-projection cases. Each maps to one bullet:
  1, 2, 4, 3 and 2 respectively. Partial runs are allowed. The case `i=v` in bullet 3 has a complete block and is
  bullet 1 (see fix F3).
* Bullet 1: `p≡−R (q)`, so `m=64L`, and `64∤16R` (R odd). Correct.
* Bullet 2: `vp=qs−w` and `4vp≡−P (Q₁)`. Then `Ptm−v=kQ₁`, `1≤k<Pt<m` and `k≡v (m)`, so `k=v`, `Pt=4v·s/m`,
  `gcd(P,8R)=1`, hence `4v|t`. Contradiction. Correct, and it only needs `e≳R⁵`.
* Bullet 3: the new w is increasing in s′. At s′=s it is `≤(v−1)e−s=w−e<0`, so λ<0. Correct.
* Bullet 4: EISEN (7) yields `e·g=u/v₁′+u′/v₁` with coprime parts. So "e divides" holds with the stated k, m. Then
  `m<16R/n` and `0<n²m/k<16R²<e`. Correct; it only needs `e>16R²`.
* Exchange remark: swapping F and G gives `N′=−adj N`, so λ becomes 1/λ and t becomes 1/t. Correct; the note states
  this without proof.

## 2. Independent replays

All replays used uv, `ulimit -v ≤1.5 GB`, one process and exact integers/Fractions. The scripts are not committed; the
note's own replay style is the template.

1. **Identities at four instances:** R=9 with a = 56281, 112561, 168841, and a=2541865882921 with prime
   p=106694820435588841 and e>R¹².
   * Checked: (10), all three stage matrices, the payment and t=R/2 reversal, `p≡1 (840)`, `gcd(p,qPT)=1`, U>K, `U≡3 (4)`
     and e>2w.
   * The class and gcd claims were also checked at R=9+840·3071 and R=9+2·840·3071. All passed.
2. **Bullet-level exhaustive checks** at the e>R¹² prime above:
   * Bullets 1, 2 and 4 found no candidates.
   * At R=2579649 with a≥R¹² (p not tested for primality, which is irrelevant to the algebra), bullets 1 and 2 also found
     no candidates. Bullet 2 ran over all integers t<R/8.
3. **Generic fold brute force over every cut** (partial runs included, all switch patterns giving winding one) at the
   prime p=11811786841 (R=9, a=281401, e≈2.05·10⁷, j=1449005). It used a merged-run integrality checker and asserted
   `mat(P,R)=(p,0,0,1)` for every hit.
   * The t-candidates are forced by complete runs: t=L/8 with L≤9, and t∈{1,2} for type (0,2). This is complete for
     t≤9/8.
   * Result: **no fold with t<9/8.** There are 70351 cuts paying at t=9/8: the exhibited cut plus 70350 retimed cuts
     (8,18,a′),(s′), all with the same output.
   * The run took 162 s, which exceeds the 90 s guideline; it was not rerun.
   * Note: the instance is below the theorem's e>R¹² hypothesis but above the bounds the proof actually uses.
4. **The same brute force at 21841** (a=1, outside the size hypothesis): the only winding-one fold with t≤9/8 is t=9/8 at
   (8,18),(684), giving (9,16,38),(608,1,144). Thus the least t on the §3 pair is 9/8, and §3's t=9 is not minimal.

## 3. Critique and scope

* The theorem is correct as scoped: one prescribed shortest approach J, a fixed projection order, all formal cuts on J,
  one-turn output. It is honestly delimited: these primes are Type-II-solvable, even II₁, at the same cut.
* **Interpretation (debate).** "Arbitrarily large scalar" means large relative to constants, not relative to the tape.
  * By (5), t always lies in a gcd interval bounded by the input run lengths, here `t≤b=v=2R`.
  * The witness just exchanges the magnitudes of two runs of size ≤2R. Relative to p the scale is tiny (δ<1/14).
  * So the METHOD-CX kills only "redistribute by a bounded/constant factor" variants. It does **not** touch "search the
    full primewise interval (5)", which the note correctly leaves as the Next question.
  * The FRONTIER §6 line should say this.
* The interfaces used without re-proof are taken as stated, not checked here:
  * the §1 realization of several ordered cuts as one directed path;
  * interior fixed point ⇒ final overlap (THREE §8);
  * odd parity of costs at a negative cell, so excluding cost one gives `r_M=3`. This is the same convention as §4's
    21841 check; cost 2 is not separately excluded in the note.

## 4. Required fixes (by location)

* **F1 §0 Result:** "even a power of p" is ambiguous. Write "≥p^δ for an absolute δ>0 along a sequence (rel. Linnik)".
  Define "hard primes" as p≡1 mod 840.
* **F2 §5.1 power paragraph:**
  * Say explicitly that a₀ is the least positive member of its class mod 2^hT (`a₀<R¹³+T<2^hT`).
  * Drop or justify "for all sufficiently large R" (it is always possible since h≥1).
  * Optionally note that δ<1/14 is inherent.
* **F3 §5.3 bullet 3:** add "(i=v is the first bullet)".
* **F4 §5.2:**
  * Add one clause: the final overlap comes from the interior fixed point (THREE §8).
  * State that r_M=3 uses the odd-cost parity at negative cells from THREE §8.
  * Note that e>2w needs the size condition (it fails at a=1).
* **F5 (recommended):** add a short §5 replay block covering the identities, payment, and bullet checks at one prime,
  matching §4.
* **F6 (optional) §3:** on the 21841 pair the least scalar is t=9/8 (D₀=16, the a=1 member of the §5 family).
* **F7 §0 Review:** cite this file and the companion cross-review once the fixes are made.

**Not checked:** §§1–4 beyond the interfaces; Linnik's constant L; the 3361 material; no Lean.
