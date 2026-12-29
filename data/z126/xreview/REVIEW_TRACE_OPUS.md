# Hostile cross-model review: z126 TRACE §§0–3 (Opus, independent)

Target: `notes/z126/TRACE.md` and `scripts/z126_trace.py` at `64098a08f` (diff `c284767f2..64098a08f`, Astra-authored).
Reviewer: Claude Opus (side agent z126-rtrace). Scope given: §0 and §§1–3, meaning the factor transfer, the timing theorem and its proof (CRT, Linnik, uniformity of timing, no retention, singleton). §§4–6 and the author script's §5 controls are reviewed separately, and I did **not** review them here.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in §§1–3. Every step of the proof was hand-checked, and the construction was replayed end to end on two tiny instances with genuine primes `p` of 3873 and 5835 digits. The fixes concern scope (chiefly: the "arbitrarily long" delay is at most logarithmic in p), one under-justified decomposition step, and form. No proof or disproof of ES is CLAIMED, and none is implied.

Triage: I agree with **BARRIER-SCOPED / METHOD-CX**, `STATUS delta: none`. At most one FRONTIER §6 line, with F1's scope.

## 1. What was checked, line by line

**§1, the factor transfer.**
* The payments (3) were checked by substitution:
  * Type I `(DCA,DCB,pDAB)` with `DAB=Y_g`;
  * Type II `(DAB,pDCA,pDCB)` with `DAB=X_g`;
  * the additive face `(X_g, CpX_g/A, CX_g/B)` with `A+pB=gC`.
* Recovering g as the least positive residue of `−1/p` or `−p` mod `4AB` is correct on the `g|A+B` face, because `g≤A+B<4AB`. It is not claimed for the `A+pB` face.
* The gcd-cancellation remark is correct: `(A/d)(B/d)=lcm(A,B)/d` still divides the row.
* The supports of W_i and Z_i are invariant under `k=Kj²`.

**§3, the sign test.** For an odd prime ℓ of a row:
* `p≡−g` or `−1/g (ℓ)`, so `(ℓ/p)=(p/ℓ)=(−g/ℓ)=(ℓ/g)` by Jacobi reciprocity with `g≡3 (4)`.
* For ℓ=2, `p≡1 (8)` and an even row forces `g≡7 (8)`.
* `A≡−B (g)` gives `(AB/g)=−1`, so some prime of AB has negative character. On the `A+pB` face this needs `p≡1 (g)`, which is imposed.

A numeric check of the prime-level identity over all `p≡1 (840)` in `[10⁶, 1.4·10⁶]`, at `g∈{3,7,11}` with `p≡1 (g)`, found 1440 prime factors and no failure.

**Planting q, equation (5).**
* I re-derived:
  * `4kb≡9−δ²=4η(3−η)`;
  * `b≡s(3−η)`;
  * hence `ks²≡1 (q)`.
* The recurrence becomes `X_{i+1}=r_i−X_i`, `r_{i+1}=4X_{i+1}−r_i` (mod q). It is solved by `X_i=η+iδ`, `r_i=3+2iδ` in both directions.
* Zeros mod q:
  * `r_i≡0` iff `i≡u (q)`;
  * the ends vanish iff `2u≡2i∓1 (q)`;
  * `hF_i≡(r_i−δ)²+r_i²` and `hG_i≡(r_i+δ)²+r_i²`, which are nonzero because `q≡3 (4)`.
* q divides no other row, since `g₁g₂−1, g²−1 < T² < q`.
* All the units are fine (η, 3−η, b, h, n, k), given `q>2T+1`.

**The mod-3 pattern.** `(x_i,r_i) ≡ (1,0),(−1,1),(−1,0)`, and the map `(x,r)↦(r−x,x+r)` squares to −1 mod 3. So `3|F_i,G_i` at every odd i. Then `9|F_iG_i`, which together with `g'|h` gives `g|hF_iG_i` when `27∤g`.

**Choosing h, n and b.**
* The congruences on h are compatible: `h≡7 (12)`, `h≡δ²/c (q)`, and `g'|h` with g' the prime-to-3 part of each marked g.
* `(r_i,h)=1` because `r_i≡±3 (h)`.
* The progression for b is a reduced class: b is odd, `≡−1` at 3 and at the primes of h, a unit at q, and `≡3hA−1≠0` at R′.
* The R′ trick forces `n≥A` because `0<A<R′`.

**Nonvanishing, equation (6).**
* `k<0` at both specialisations, since `ch>9`.
* The sign-alternation and magnitude induction holds in both directions.
* `F₀=(27n−c)/b>0` and `G₀=3n(9−ch)+c<0`.
* For `i≠0`, `|r_i|>3+(ch−9)/3`, and `4|k|n/c>1/4` needs only `h>36g`, while `h>100T` holds.

**Specialisation and the CRT.**
* As a polynomial in p, Z_i has degree at most `7|i|+3` over `ℤ[1/4b]`. So `(4bg)^{20(|i|+1)}` clears the denominators. Any exponent would do; only `log P≪T³L` matters, and that bound I confirm.
* If an odd prime ℓ with `ℓ∤bg` divides both a row and Z_i, then `ℓ | numerator Z_i(−c)`, so ℓ divides P and `p≡1 (ℓ)`. Hence `(ℓ/p)=+1`.
* b and w divide no row (`0<gh−9, h−9g < b < w`).
* The reserved q's are consistent: q divides only its own row, and in that row only Z_u.
* All the CRT conditions on p are unit conditions and are mutually compatible.
* `w∥k` gives `log p ≥ T(1+|S|)`, so `n,b,h=p^{o(1)}`.
* Linnik gives `log p≪T³L`.
* I checked the final bound `T≫(log p/log log p)^{1/3}` for |S|=1.

**At the marks.** At g=3, `q∥row` follows from the q² lift. The rows at 3 are odd (`p≡1 (8)`), and `p≡1 (ℓ)` gives row `≡1 (ℓ)`, so the gcd is exactly q. The Type I payment is a new packet (1) with `r=1`, `h=g`, `n=C`, `k=D`. Neither payment has a denominator divisible by w.

**Singleton.**
* The two roots of `4Kz(jnh−z)≡1 (p)` are `j/3` and `jb/3`, because `4kb=ph+9`.
* `|ξr′−3x′|<p` needs `b≤Kn`, which holds since `K≥w>b`, together with OFFAXIS (4) `p>K(jn)x′r′`.
* The homogeneous form then forces `λ²=1`, so there is a single reduced orbit.

**No retained slot, equation (7).**
* The reduction to the two cases is correct. It uses `(FV−pU)(FW−pU)=(pU)²`, takes `e=1` versus `e∈{0,2}`, and uses `p≡4U (F)` with `4U²` a unit mod the odd F.
* I checked `F=(4ka²+9)/h` for both `a=1` and `a=b`.
* Case 1:
  * I checked the identity `3knah+hzB=zt(4ka²+9)`.
  * The size argument needs `k > poly(h,n,b)`, which holds since `k≥exp(T(1+|S|))` and `log(h,n,b)≪L`.
  * It then yields `hB=9t`, which is impossible since `3∥U` (`k≡−1`, `n≡1`, `b≡−1` mod 3).
* Case 2:
  * The three congruences are correct.
  * The bounds are `u,d≤k^{1/2+o(1)}<F`.
  * The case ends with `a²d=9tu ⇒ 3|k`, a contradiction.
* The 2p² bound on p-unit denominators is correct, and so is the first-step slot ratio `(1+o(1))h/36>2`.

## 2. Independent replay (EVIDENCE, reviewer engine)

I wrote my own implementation from the text alone, without reusing `z126_trace.py`. It ran in a `mktemp -d` scratch directory as one process with `ulimit -v 2000000`, using `uv` with `gmpy2` and `sympy`. The run took 85 s for instance B, and instance A ran in an earlier pass. The script is reproduced in the appendix.

* **Instance A**:
  * parameters: `T=3`, `S={(3,3,inv),(−1,3,add)}`, `q=83,107`;
  * this gives `h=55507`, `n=538402`, `b=89655239441` (prime), `w=89655239473`;
  * the CRT modulus has 3870 digits, and `p` is a 3873-digit probable prime (MR, 30 rounds).
* **Instance B**:
  * parameters: `S={(1,3,add),(−3,3,inv),(3,3,add)}`, `q=131,167,179`;
  * this gives `h=39318439`, `n=92780770`, `b=10943985136854089`;
  * `p` has 5835 digits.
* **In both instances** the following hold:
  * k is an integer with `w∥k`, and the packet is reduced and positive along `|i|≤3`;
  * `3|F_i,G_i` at odd i;
  * for every `(i,row)` the prime support of `gcd(row,Z_i)` contains no negative-character prime other than the planted q;
  * an exhaustive search of all `A,B` supported there, on both faces including `A+pB`, finds **exposures exactly equal to S**;
  * at the marks `gcd(row,Z_i)=gcd(row,r_i)=gcd(row,W_i)=q`;
  * the payments (3) verify by multiplication and are prime to w.
* **Deviations from the note.** The note takes w in `(e^{T(1+|S|)},2e^{T(1+|S|)})`. That interval lies below b at T=3, so I took w to be the next prime above b; this is harmless for parts 1–2. I took n minimal in its class with b prime instead of using R′. I computed P from the numerators of `Z_i(−c)` after stripping 2, g, b, q and w, which is equivalent for every prime outside `{2,g,b}`.
* **At T=11, labels 3, 7, 11, without building a prime p.** There were 40 random admissible marks `(u,g,type)` with random q, h, n and a composite `p≡−c (q)` with `4b|ph+9`. In all 40, q divided Z_i for exactly one index `i=u` in `|i|≤11` and divided no other row. In the same runs, (6) held exactly (with Fractions) at every specialisation and every index.

**Not checked:**
* part 3 numerically, since enumerating ES at p of thousands of digits is infeasible; it was hand-checked only;
* the singleton numerically at the constructed p; the algebra was hand-checked only;
* a full instance with a label g≥7, or with T large enough for the `o(1)` thresholds;
* the upstream OFFAXIS §§1,3 proofs, which I took as given;
* §§4–6, the author's §5 controls and `z126_trace.py`;
* priority.

## 3. Critique and required fixes

* **F1 (scope, §0 Result, §2 item 4 and "Meaning").** "Arbitrarily long blank initial interval" is true in absolute terms only. The construction has `T(1+|S|) ≤ log p` (from `k≥w`) and `T ≫ (log p/log log p)^{1/3}`. So the planted delay always lies between roughly `(log p)^{1/3}` and `log p` exchange steps. The theorem therefore **does not refute**, and is fully compatible with, any rule of the form "on a singleton orbit some exposure at a label ≤ X appears within O(log p) indices". The note must say this explicitly, both in §0 Scope and next to item 4. Otherwise "unbounded delay" reads as stronger than what is proved. Item 4 should also say that the slot sizes grow like `p^{O(|i|)}`, so the delay is at most polylogarithmic in p when measured in bits.
* **F2 (§3, no retained slot, case 2).** "This covers every J by putting the copies of primes in k in bins of weights 0,1,2" is literally valid only if k is squarefree and coprime to 3na. The construction guarantees neither: only `w∥k` is imposed, k may share primes with n, and `b|k` is possible if `b²|ph+9`. The conclusion still holds, and the fix is to replace the sentence by the general argument:
  * split `J=t·m` with `t|(3na)²` and `m|k²`;
  * at each prime with `ℓ^e∥k` and `ℓ^f∥m`, take `α=max(0,f−e)`, `β=f−2α`, `γ=e−α−β` (all ≥0) as the exponents of u, v, d;
  * then `k=uvd` and `m=u²v`.

  Everything after that is unchanged.
* **F3 (§0 Result).** Add "at odd indices `|i|≤T` and labels `3≤g≤T`, `g≡3 (4)`, for T beyond an absolute threshold". The odd-index restriction comes only from the decoration `rad g|hF_iG_i`. The planting itself works at any `u≠0`; say so or keep the restriction, but do not omit it from §0.
* **F4 (§2 item 1).** In "extends to the union over any collection of indices unmarked for that same row", add "within `|i|≤T`". Outside the interval q returns at `i≡u (q)`, and the `p≡1` controls cover only the interval.
* **F5 (§2 item 4 and "Meaning").** "Unboundedly many hard primes" should define "hard": soluble primes carrying an unpaid singleton orbit with no exposure before T. These primes are ES-soluble by construction, and "hard" invites misreading.
* **F6 (Label).** OFFAXIS §3 part 1 (all inverse packets at a trace have the same h), which the singleton step uses, is itself PROVED rel. the MINWIND §§6–7 direct-channel chart and freeness of the level-two group. The label should either name that dependency transitively or write "rel. OFFAXIS §§1,3 (and its stated dependencies)". Also note that Dirichlet's theorem already gives existence and that Linnik is used only for the size bounds in item 4.
* **F7 (§3 uniformity).** State once that the threshold `T₀` in "sufficiently large T" is absolute, i.e. uniform in S. It is: every `o(1)` compares `exp(O((1+|S|)log T))` against `w≥exp(T(1+|S|))`. This answers the "uniformity" question directly; currently it has to be reconstructed.
* **F8 (form).** At `64098a08f` the links `SEED.md` and `TWINS.md` do not resolve; those notes exist on `main` only. After merge this is fine. §0 says the no-retained-slot argument is "adapted" from SEED §5. I confirm that §3's version is self-contained, and it may say so. Update `Review:` to point to this file.

**Optional:**
* In §3 "(1+o(1)) h/36 > 2", spell out that only `h>72(1+o(1))` is needed.
* The remark "For Type II the inverse trace is disjoint from all direct payments by OFFAXIS §3" is not used anywhere. Drop it or say what it is for.

**Falsifier stress.** I tried several ways to break the result:
* a mark whose q leaks into a second row or index — impossible by the `T²<q` and `q≡3 (4)` arguments, and confirmed in the replay;
* an accidental common prime coming from h or n — covered, since these lie in P;
* the primes 2 and 3 — positive character, and the rows at 3 are odd;
* b or w dividing a row — impossible by size;
* a second reduced orbit through `x′/r′=jb/3` — excluded because `K≥w>b`;
* a slot completion with `p²|` one factor — handled as case 2.

I found no counterexample route.

## Appendix: reviewer replay script (abridged; rerun takes ≈85 s per instance)

```python
# orbit(): (2) forward keeps y, backward keeps x; asserts y_i = x_{i+1}.
# run(T, marks, qs): residues (5) per mark (q^2 lift at g=3 with q || row), h by CRT
#   (7 mod 12, δ²/c mod q, 0 mod g'), n by CRT (10 mod 12, 1/(ηh) mod q), n > 10T+max q,
#   b=3nh−1 prime; P = ∏ numerators of Z_i(−c) over |i|≤T, c∈{g,1/g}, asserting Z_i(−c)≠0,
#   stripped of 2,g,b,q,w; w = nextprime(b); p ≡ −9/h (b), ph+9 ≡ w (w²), p ≡ 1 (lcm(840,1..T+1,P)),
#   p ≡ lift (q²); search p prime (gmpy2.is_prime, 30). Then for each |i|≤T and row: gcd(row,Z_i),
#   factor, assert every nonresidue prime is a planted q, enumerate A,B over the supported part of
#   the row with AB | it, test g|A+B (and g|A+pB on the additive row); assert found == S;
#   at marks assert gcd(row,Z_i)=gcd(row,r_i)=gcd(row,W_i)=q and verify (3) and w∤ denominators.
run(3, [(3,3,'inv'), (-1,3,'add')], [83,107])
run(3, [(1,3,'add'), (-3,3,'inv'), (3,3,'add')], [131,167,179])
```
