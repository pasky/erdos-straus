# Hostile review B of z124 OFFAXIS (commit e054a6963), Opus

Reviewed: `git show e054a6963:notes/z124/OFFAXIS.md`. The commit range 903e8d724..e054a6963 adds only the note: no scripts and no data.
Scope: the central argument in §§1–4, with a second full audit of the trace disjointness and injectivity claim in §4. §5 is replayed as an example. §6 was only read; its algebra was not audited.
Sources compared: CAP_TO_ZERO §1, MINWIND §§6–7, EISEN §5 (the conventions and (5)), WINDSEMI §5 (Ω), and the Elsholtz–Tao Type I parametrization.

**Verdict: ACCEPT-WITH-FIXES.** All fixes are minor and concern form, attribution and scope. I found no mathematical error in §§1–4, and no CLAIMED ES result is made. Triage stays BARRIER-SCOPED. §4's injectivity statement is a clean PROVED structural fact. Cross-review is owed until the fixes land.

## 1. Hand checks, line by line

**§1.**
* (1)⇒(2): `1/(Knrx)+1/(Knry)=h/(Kxy)`, and adding `r²/(pKxy)` gives `4/p`. ✓
* `J=z(X+Y)²/(XY)=pK(x+y)²/r²=pN`. ✓
* Comparison with CAP_TO_ZERO (1)–(2) at `c=1, M=4`: the denominators are `(ktra, ktrb, pkab/r²)`. ✓
* Squarefree change `k=Kj²`, `x=ja, y=jb, n=jt`. ✓ This moves j into x, y and n but never into r. So an ET Type I tuple (`4kab=ph+1`, `h t=a+b`; ET `(a,b,c,d)` ↔ `(a,b,t,k)`) lands at r=1. In the direct channel, by contrast, `Dr²` can absorb a root. That asymmetry is correct and is the reason "Type I ⇔ r=1" while "Type II ⇔ r|g".
* Parity: if r is even then `4|ph`, so `(r,h)>1`. Hence r is odd. Then `hF=4Kx²+r²≡1` and `F≡−p≡3 (4)` give `h≡3 (4)`. (F is used before it is defined; see fix F5.)
* (3): the r-quadratic is `r²−4Ksx·r+(4Kx²+ph)=0`, and `r′≡−r (h)`. ✓
* (4): with `α=2√K x`, `β=r`, `μ=√N`, `ph=2μαβ−α²−β²≥(μ−1/μ)αβ`. ✓
* Character: `−K(2x)²≡r² (F)`, F≡3 (4), so `(K/F)=−1`. The Kronecker character of a positive K is even, so `(K/p)=(K/−F)=(K/F)=−1`. ✓
* `p|h` would give `−K≡□ (p)`. ✓ Hence `p∤N` and `K>1`.

**§2.**
* `det M=(4Kxy−r²)/h=p`. ✓
* Integrality from `τ≡−Kx/r (h)`. ✓
* M ≡ I (2). The diagonal entries are `≡rh` and `−r` (4), equal because h≡3. ✓
* The fractional-shear conjugate is `[1−4nhτ, 8nτ²; −2nh², 1+4nhτ] = W A^(−n) W⁻¹`. ✓
* W can be completed in Sanov's group: since h≡3 (4), the column is negated, and then α≡1 (4) is forced once γ is chosen even. ✓
* Removing W's initial B-power is τ↦τ+ch on M's top row. ✓
* Converse: I re-derived it from the entries (2,1) and (1,1) of `M′X=Y′M′`, with `Y′=[1−4N, 2Kn; −2nh², 1]`. This gives `a=−d/h` and `b=K(c−2sr)/h`, which is exactly `[r/h, −2Kx/h; 2y, −r]`. ✓
* `|W₂₂|=h` from the trace: `tr Y_new=2−4Kn²v²`. ✓
* Ω/ν: with `Ω=(Φ+2e)/3`, EISEN (5) becomes `4ν=Ω∘f−Ω∘g`. Homogenizing, `ν=(2−(−2))/4=1`, with f↔X and g↔Y for `M=V⁻¹ΔU`. ✓

**§3.**
* `ker M (p)` has slope `(r,2y)`. It is an eigenline because `X(r,2y)∧(r,2y)=2s(r²−4Kxy)=−2sph≡0`. ✓
* The eigenline set is `⊆{(r,2x),(r,2y)}` in both cases: split, or a repeated eigenvalue when `x≡y`. X is nonscalar mod p because `p∤2s`. ✓
* The adjugate argument for `M₂M₁⁻¹∈Γ(2)`. ✓
* The A-exponent sum is a conjugacy invariant of `F₂≅Γ(2)/±`, so n is pinned and hence h is pinned. ✓
* Direct channel: with the MINWIND conventions F=L²=A and G=R⁻²=B (MINWIND §1 l.31 and EISEN §5 agree with OFFAXIS), the canonical direct M is `[[r,−2Cx],[2y,−Dr]]` (MINWIND §6 with j=h=1). It intertwines the **same** `X=A^sB^{sK}` after the §7 replacement makes C and D squarefree. Exponent-sum matching gives `sD=n` and `sC=Kn=CD·sD`, hence `D²=1`, which contradicts `D≡3 (4)`. This already excludes conjugacy without any cyclic-reduction argument. It is also robust to a global sign convention: if X were replaced by X⁻¹, the signs of the exponent sums would clash instead.
* Mark count: for a passing mark j, `ζ^(−j)T=b_j+i·ℝ`, because the paired terms are `b_{j+i}(ζ^i−ζ^(−i))`. The points `ζ^(−j)T` are distinct points on a circle of radius `|T|>0`, and at most two of them lie on `Re=−Kn`. ✓
* m is odd because W starts with A and ends with B. That rules out proper powers: q|m with q≥3 would give ≥3 marks. ✓
* Centralizer: `G=Y^j`, so `M₂=M₁X^j`. Right multiplication by X sends `[2y,−r]` to `[−2x,4Ksx−r]`, which is exactly (3). ✓

**§4: injectivity and disjointness, against the original parametrizations.**
* Every unordered ES triple at a prime is Type I or Type II. "None divisible by p" would force `p|XYZ`; "all three divisible by p" would give `4=Σ1/X′≤3`.
* Type I: the triple determines N intrinsically (Z is the unique p-multiple). It maps to an r=1 reduced packet. h is pinned by §3.1, and `4Kx(s−x)=ph+1` then fixes `{x,y}`, with `x≠y` since `h>1`.
* Type II: MINWIND §7.1 (canonical squarefree packet, `N=Y+Z`, at most one).
* Disjointness: an inverse packet and a direct packet cannot share N (§3.1 as above).
* Untied orderings: in Type I, `x=y` would force h|1, so it cannot occur. In MINWIND, `x≠y`.
* An elementary proof of the h-pinning (both x's are roots of one quadratic mod p) fails when `s>p`, and s>p does occur. The matrix argument is genuinely needed.

## 2. Independent replays (Python via uv, ulimit 1 GB, single process, scratch scripts in /tmp)

1. **All ES solutions** at every prime `p≡1 (4)`, `p≤12000`: 44 970 triples (31 133 Type I, 13 837 Type II). The enumeration is exhaustive: `p/4<X≤3p/4`, with divisor pairs of `q²` for `1/Y+1/Z=m/q`, and each triple checked in Fractions.
   * **There are no trace collisions**, within Type I, within Type II, or between them, using the conventions Type I `N=Z(X+Y)²/(pXY)` and Type II `N=Y+Z`.
   * Every Type I has `(K/p)=−1`. **Every Type II also has `(K/p)=−1`**, so the quadratic character does *not* separate the two types. The disjointness is a nontrivial output of §3.
   * Up to 5000, every Type I triple maps to a valid reduced r=1 packet (K squarefree, `h≡3 (4)`, `Knx<p`, `Z=pKxy`).
   * The 12000 run took 122 s, over the 90 s guideline. The other runs took ≤32 s.
2. **Reduced packets** at primes ≤7000.
   * Inverse packets satisfy (1) and are reduced. Direct packets are MINWIND (6) with C, D squarefree.
   * At most 2 inverse orbits per N, and h is always unique. No N carries both inverse and direct packets. There is at most one direct packet per N.
   * Bound (4) was tested with a search box of 4p at p≤400: there are no reduced packets with `Knxr≥p`.
3. **§3 algorithm**, implemented as stated: build (5) and (6), decompose Y over A and B, test the marks, rotate, apply the converse, reduce by (3). On all 23 802 reduced inverse packets with p≤6500 it recovers **exactly** the enumerated set at N.
   * There are 8 two-orbit traces, at three N only: 95922, 1474245 and 6013512.
   * A second mark occurs on 16 of the 23 802 packets.
   * Naively, τ∈[0,h) need not give a cyclically reduced word. The note's B-power renormalization of W is required, and works.
4. **Direct-channel M X = Y M** holds on 1025 parameter tuples.
5. **Ω**: `Ω(X^j)=2j−1` and `Ω(Y^j)=1−2j` for j≤4 on six packets, including both 3361 packets, 733 and the §5 packet. Ω was computed by the product rule on the words.
6. **§5 example, fully reproduced**:
   * p is prime and ≡1 (840); `x=1422991159`; `det M₂=p`.
   * `W₂`, and `M₂XM₂⁻¹=ZR⁻¹ZRZ⁻¹R`.
   * `LM₂X⁻¹=[206175,−52;313618,−1]`.
   * The Type I triple `6587922, 10349394, 2772342953767770163` satisfies `4/p` exactly.
   * The algorithm gives marks {0,6} and orbits `(5545,…)` and `(1,99817,156809)`.
   * **733**: two orbits with r=23 and r=97, and the Type II triple `(184, 92p, 184p)` exists.

## 3. Required fixes (all minor)

* **F1 (§4, form/scope).** Replace "with their respective trace conventions" with the explicit formulas:
  * Type I: `N=Z(X+Y)²/(pXY)`, where Z is the p-multiple, so `N=K(x+y)²`.
  * Type II `(X,pY,pZ)`: `N=Y+Z`.

  Say that these are different rational functions of the triple. What they share is that `2−4N` is the trace of the intertwined `A^sB^{Ks}`. State the result as one sentence: *at a prime p≡1 (4), the map {unordered ES triples} → N defined this way is injective, Type I and Type II images being disjoint.* Without this, a reader cannot falsify the claim.
* **F2 (§4, citations).** The disjointness uses §3.1 **and** MINWIND §7.1, which gives the Type II ↔ canonical squarefree packet correspondence, and not only "direct uniqueness". Cite both.
* **F3 (§3.1, robustness).** Replace "impossible by cyclic free reduction" by the exponent-sum argument: `sD=n` and `sC=CDn` give `D²=1`, contradicting `D≡3 (4)`. It is shorter and does not depend on the sign or orientation conventions.
* **F4 (Label/Screen, attribution).** §3's kernel, adjugate and centralizer chain is MINWIND §6's two-eigenline rigidity argument transferred to the inverse channel. Say so. What is new here is the many-run Y, the Fourier bound on the marks, and the Type I trace injectivity. Compare also WINDSEMI §13 ("at most two" per inverse label). I found no earlier Type I trace-injectivity statement in the repository (`git grep`). No external priority check was done.
* **F5 (§1, order).** "h≡3 mod 4" is asserted before F is introduced. Either move the derivation `hF=4Kx²+r²≡1`, `F≡3` up, or point forward to it.
* **F6 (§3 proof, wording).** "If the two lines coincide the discriminant vanishes" reads as if the discriminant were proved nonzero. State instead that in both cases, split or repeated eigenvalue, the eigenline set is contained in `{(r,2x),(r,2y)}`, using `p∤2s` for nonscalarity.
* **F7 (form/AGENTS §2).** The commit has no replay script. §5's matrix identities and the 733 example should get a `scripts/` replay, or the note should say explicitly that they are unscripted hand-arithmetic claims. Set `Review:` to point to this file.

## 4. Remark for §6 and the falsifiers (no fix required)

τ satisfies `4τ²≡−K (mod h)`, by `4Kx²≡−r² (h)`. So the word (6) depends only on `(K,n,h,τ mod h)`, **not on p**. The existence of a second mark is therefore a p-independent involution on the roots of `4τ²+K` mod h; p only decides which roots are realized. This fits the recurrence of N=95922 at 397, 733 and 3461 and of N=6013512 at 3917, 5261, 6133 and 6197. It should sharpen §6's "sufficient non-averaged test": second marks are a finite combinatorial property of `(K,n,h)`, and they are rare (16 of 23 802 packets up to 6500). The switch mechanism is therefore thin.

## 5. Not checked

* MINWIND §§6–7, EISEN (5) and WINDSEMI §5 themselves were used as reviewed inputs.
* The existence of `M=V⁻¹ΔU`: I relied on MINWIND's row-lattice argument.
* The geometric "signed period/open cell" remarks.
* §6 (7) and its derivation.
* External priority.

## S1. Delta recheck: e054a6963 → 50fba4e3b (author pin)

Reviewed: `git diff e054a6963..50fba4e3b`. The diff touches only `notes/z124/OFFAXIS.md` (+17/−10). The pin still adds no scripts or data. The rest of the note is unchanged and is covered by the main review above, which was done on e054a6963.

**Final verdict on 50fba4e3b: ACCEPT.** All seven of B's fixes F1–F7 are applied correctly. The delta introduces no new error. Triage BARRIER-SCOPED and STATUS delta "none" are unchanged.

**Trace-invariant wording in §§1–4, rechecked line by line:**
* **§1 parity.** "r even ⇒ 4|h" contradicts `(r,h)=1`. Then `r²≡1 (4)` gives `ph≡−1 (4)`, hence `h≡3 (4)` without forward use of F. ✓ (fixes B F5). `N=Kn²h²≥9K` is correct; the parenthetical "(K>1 below)" is not needed for it, which is harmless.
* **§3 proof, eigenlines.** `K(x−y)²=(x+y)²K−4Kxy=(N−1)r²−ph` re-derived. ✓
  * `x≡y (p)` gives `p|(N−1)r²`, and `p∤r` then gives `p|N−1`. The discriminant `16N(N−1)` therefore vanishes and there is one eigenline. Otherwise the slopes `2y/r` and `2x/r` are distinct.
  * Nonscalarity from `p∤2s` (since `p∤N`). ✓ (fixes B F6)
* **§3 part 1, direct exclusion.** The A-exponent sums give `sD=n`. With `s=nh` this means `hD=1`, impossible since `h≥3`. That is even shorter than my suggested `D²=1` route, and both are now stated. The argument is purely abelian, hence convention-robust. ✓ (fixes B F3) The citation is now MINWIND §§6–7, which is correct, since the squarefree normalization is §7's replacement.
* **§4 Theorem.**
  * The two invariants are now explicit: Type I `N=Z(X+Y)²/(pXY)=K(x+y)²` at r=1, with Z the unique p-multiple; Type II `(X,pY,pZ)` with `N=Y+Z`.
  * They are flagged as different rational functions. Their common meaning is "`2−4N` is the trace of `A^sB^{Ks}`, K squarefree".
  * Exhaustion: none divisible by p is impossible, and three would give `4≤3`.
  * Type I uniqueness: §3.1 pins h, and the quadratic `4Kx(s−x)=ph+1` then fixes `{x,y}`. Type II: MINWIND §7.1. Disjointness: §7.1 together with §3.1.
  * This is exactly the statement my §2 replay tested exhaustively for p≤12000: no collisions within or across types under precisely these two formulas. ✓ (fixes B F1, F2)
* **Label/Screen/Review.**
  * Elsholtz–Tao is added as an input.
  * The §2 winding identification (EISEN, WINDSEMI Ω) is correctly separated from §§3–4, which do not use it. I agree: §§3–4 need only Γ(2) freeness, the kernel and adjugate argument, and MINWIND.
  * The MINWIND §6 attribution and the WINDSEMI §13 contrast are added (fixes B F4).
  * The examples are now declared unscripted hand-checks (fixes B F7). The Review line describes my coverage accurately.

**New material checked:**
* **F3 control at 2465 = 5·17·29**, with `K=3, n=1, h=s=79` and `N=18723`. All three of `(x,r)=(1,301),(2,109),(9,23)` with `y=79r−x` satisfy (1) and are reduced (`x≤y`, `r≤474x`, `(r,79)=1`). Three distinct reduced orbits at a composite therefore exist, confirming that primality (the field mod p) is genuinely used. ✓ (replayed)
* **F2 at 241: no two-orbit trace.** This is consistent with my exhaustive reduced-packet enumeration up to 2500: two-orbit traces occur only at 397, 733 and 2393. ✓
* **§6 wording.** (7) is now labelled "necessary, not sufficient". That is an improvement in scope; the algebra of (7) was still not audited.

**Not checked in S1:** the same exclusions as §5 of the main review.

**Optional nit:** drop "(K>1 below)" after `N≥9K`, or say `N≥18`.
