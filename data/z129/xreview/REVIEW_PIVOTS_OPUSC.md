# REVIEW_PIVOTS_OPUSC — independent hostile Opus review of z129 PIVOTS at `017f5b5ee`

Reviewer: Opus (Claude), cross-lab review of Astra-authored work. Object: `git show 017f5b5ee:notes/z129/PIVOTS.md`. The diff
`f1bceddb6..017f5b5ee` touches only this note: the §0 "Result (§4)" line, the parenthetical in §1, and the new §4. There are
no new scripts or data. This is a **focused supplemental review** of §4 and the changed text, including the polynomial
count and the slot formulas.

**Verdict: ACCEPT-WITH-FIXES** (fixes F1–F5 are presentation, citation, labelling and triage; I found no mathematical error).
**Triage:** the main theorem stays NULL (positive partial step). §4 is **BARRIER-SCOPED** for this pivot's terminal exit.
It has the same root cause as z128 SCARCITY §4 and z126 TWINS (a prescribed label or slot almost never occurs in an ES
triple), so merge it into that FRONTIER §6 line rather than adding a new one. **STATUS delta: none.**
No CLAIMED proof or disproof of ES. No major flaw.

## 1. Coverage

* **Checked by hand, line by line:**
  * the new §1 parenthetical;
  * all of §4: the opposite-divisor identity, the slot formulas (3), coprimality, the two-divisor reduction, the
    middle-slot argument, the first- and third-slot polynomial counts, Markov, the eligible-R comparison, the 840/44
    example, and the "Next test" congruences.
* **Replayed** (Python, `uv`, `ulimit -v 2000000`, `timeout 90`, scratch `mktemp -d` = `/tmp/pivots_rev.TVIb91`, each run
  under 90 s): see §3.
* **Not checked:**
  * §§1–3 beyond the tie algebra: the GRH equidistribution, the Fourier/Erdős–Turán step for (2), and §3's
    Gauss/Kloosterman count and large common-divisor count;
  * the eligible-R lower bound `E^(9+o(1))` beyond the arithmetic `13−4=9`;
  * Elsholtz–Tao, z128 SCARCITY §4.1 and the STATUS §1A sources themselves.
* **Numerics are not tests of the asymptotic.** The theorem's R scale `E^13` is `≈1` at any accessible p.

## 2. Line-by-line findings

**§1 parenthetical, "(R,B)=1 by R|N(B)".** Correct, since `R|4GB²+1` forces `R∤B`. The "exactly" also needs
`(B,4G)=1`. This holds because `B≡1 mod 2G` makes B odd and prime to G. Then `T≡R⁻¹` modulo both 4G and B. So
`4GB|p+TU ⇔ U≡−Rp mod 4GB`, and with `U=1` this is `4GB | Rp+1`, i.e. `B|P`. The A-row equivalence also checks out:
`Q≡1 mod A` and `mod 4G`, and `p+T≡R⁻¹(Rp+1)≡0 mod 4G`.

**§4 ¶1, the opposite-divisor identity.** We have `4GP=Rp+1≡1` and `4GB²≡−1 mod R`, so `B·(P/B)=P≡−B·B`. Since B is a
unit mod R, `P/B≡−B mod R`. Correct. Both divisors divide `P | GP=(pR+1)/4`, the third-face budget. So U=1 at any G and
any B with `R|N(B)` (nothing from (2) is needed) gives an ES solution at `x=p(pR+1)/4`.
* The implication runs one way: third-face solubility is necessary for the exit, not sufficient. The text uses it only
  that way. Good.
* The bad-R set depends only on p, not on G or M. That is what justifies "uniformly in the launch", but the note never
  says it explicitly (F4).

**The slot formulas (3) and their residual budgets.**
* The three identities hold:
  * `4/p−4/(p+R)=R/(p(p+R)/4)`;
  * `4/p−4/(p(R+1))=R/(p(R+1)/4)`;
  * `4/p−4/(p(pR+1))=R/((pR+1)/4)`.
* All three budgets are prime to R, because `R<p`.
* Integrality: `p≡1 (8)` and `R≡3 (4)`. Note that `Rp≡−1 mod 4G` already forces `R≡3 mod 4`.
* The map (R, slot) → ES triple is at most 3-to-1. Given x, slot 1 is the case p∤x. Otherwise `4x/p−1` equals R
  (slot 2) or pR (slot 3), and the two are distinguished by whether p divides it.

**Two-divisor reduction.** This is the Rav-type criterion: for `(m,n)=1`, `m/n=1/y+1/z` iff some u,v | n have `m|u+v`.
We may take u,v coprime, since their gcd divides n and so is prime to m. Sufficiency is via `K=n(u+v)/m`, `y=K/u`,
`z=K/v`. It was checked by brute force (§3).

**Middle slot.**
* If neither divisor carries p, then u,v | A and `u+v≤2A<R`; the note's `A+1` bound is for coprime pairs.
* Otherwise `R|pa+b` fixes `p≡−b a⁻¹ mod R`, since a is a unit because `a|A`.
* Each class has `≤X/R+1≪X/R` integers in (X,2X], using `R≤X^.01`. The note leaves this "+1" implicit (F5).
* `Σ_{A≤X^.01} τ(A)²/A ≪ log⁴X` (`τ²≤τ₄`) gives `≪X log⁴X`. Correct.

**First slot** (`abc=(p+R)/4`, coprime a,b).
* Case `R|a+b`.
* Case `R|pa+b`: from `p=4abc−R`, `R | b(4a²c+1)`, and `R∤b` because `b|(p+R)/4`. So `R|4a²c+1`. Correct.
* Avoiding w:
  * if w=c (case i) or w=b (case ii), then for fixed s,t the positive value `≤4X³+1` has `O(log X)` prime factors, and w
    ranges over `≤X/(st)+1`;
  * `w≥(X/4)^{1/3}` gives `st≪X^{2/3}`, so the +1 is absorbed.
* Otherwise w is a or c (case ii) or a,b (case i): it lies in at most 2 unit classes mod R. Here c is a unit because
  `c|(p+R)/4`. That costs `O(X/(Rst))`, valid since `X/(st)≫X^{1/3}≫R`.
* Total `≪X log³X + X log²X loglogX`. Correct.

**Third slot** (`4abc=pR+1`).
* `R|a+b`, together with `4abc≡1`, gives `R|4a²c+1` and `R|4b²c+1`. Correct.
* The three polynomials `a+b`, `4a²c+1`, `4b²c+1` avoid c, b and a respectively, so one always avoids w.
* For fixed s,t: `O(log X)` primes R. For each such R, w lies in one class mod R with `w≤(2XR+1)/(4st)`, giving `≪X/(st)`
  since `XR/(st)≫(XR)^{1/3}≫R`. The case is nonempty and `R≤X^.01`.
* Total `≪X log³X`. Correct, and it matches z128 SCARCITY §4.1 (third face) with the f-progression dropped.

**Markov and the comparison.**
* The number of (p,R) pairs is `≪X log⁴X`, so the number of p with more than `log⁸X` soluble R is `≪X/log⁴X`. This is
  `o(π(2X;8,1)−π(X;8,1))`.
* Eligible R in the dyad `[E¹³,2E¹³]`, in one class mod `4G≍E⁴`, number `E^{9+o(1)}` under GRH. The modulus is beyond
  Siegel–Walfisz, so GRH really is used here.
* The fraction is `≤log⁸X/E^{9+o(1)}→0`.
* This is **asymptotic only**. `E⁹>log⁸X` needs roughly `9·10⁻⁶ J > 8 log log p`, i.e. `log p ≳ 10¹¹`. That is harmless
  but worth one phrase (F2).

**"Not new as a scale".** True, and in fact stronger than stated. With the ≤3-to-1 injection above, Elsholtz–Tao's average
bound `Σ_{p≤N} f(p) ≪ N log²N log log N` (both types) gives the pair count `≪X log²X log log X`. That beats the direct
`log⁴`. The pointer "STATUS §1A" only quotes the internal `Σf_I ≪ N log²N` paper and mentions ET in passing (F1).

**The 840/44 example.**
* `p≡−3 mod 44` gives `11 | (p+3)/4`.
* `p≡1 mod 840` gives `p≡1 (3)`, so the budget `p(p+3)/4` is prime to 3, and `11+1≡0 (3)` pays at level 3.
* The classes are compatible mod 4, and `p≡1 (840)` implies `p≡1 (8)`.
* The exceptional set `X/log⁴X` is negligible in the class mod 9240.
* Correct. It shows that the obstruction is not evidence against ES.

**Next test.**
* `UH=N(v)≡1 mod 4Gv`, so `V≡−pH` iff `4Gv|p+UV`.
* `gcd(UV,UH)=U·gcd(V,H)`, so `D=V/gcd(V,H)`, and `D=1 ⇔ V|H`.
* Given that, `p(H/V)≡−1 mod 4Gv`.
* The exponent comes from §3's `U≈G²B^{1.6}` and `1/1.6=.625`.
* All correct. The paragraph is heuristic and should carry an Assessment tag (F3).

## 3. Replays (scratch `/tmp/pivots_rev.TVIb91`, `check.py`, `emp.py`)

* **Slot formulas and coprimality:** exact `Fraction` check at 100 primes `p≡1 (8)` in `[10⁴,2·10⁴]` × 40 primes
  `R≡3 (4)`, `R<400`, × 3 slots. 0 failures.
* **Two-divisor criterion versus brute force** `m/n=1/y+1/z`: 0 mismatches in 2,889 random coprime (m,n) with `n<4000`.
* **Genuine U=1 instances:** G ∈ {3,7,11,19,23,31,43}, 400 primes p, `R<400`, every `B|P` with `B≡1 (2G)` and `R|N(B)`.
  297 instances; example `(p,G,R,B)=(10289,3,7,3001)`. For each:
  * asserted `4GB|p+T`;
  * asserted `D₂=1`;
  * asserted the explicit §1 Type I triple sums to 4/p;
  * asserted `P/B≡−B mod R`;
  * asserted the induced third-face completion `R/((pR+1)/4)=1/(K/B)+1/(K/(P/B))`.
* **Next-test algebra:** 9,000 random (G,v,U|N(v),p,V). The asserted items were `4Gv|p+UV`, `D=V/gcd(V,H)`, and
  `V|H ⇒ p(H/V)≡−1`. All pass.
* **Structural claims on all divisor pairs.** At X=3·10³ and X=3·10⁴ (all `p≡1 (8)` in (X,2X], 40 R<400): 0 violations.
  Checked:
  * no middle-slot pair inside A;
  * slot-1 case (ii) gives `R|4a²c+1`;
  * slot 3 gives both `R|4a²c+1` and `R|4b²c+1`.
* **Small-scale evidence only.** At X=3·10⁴, small R are often soluble: 41% of R<400 per p. The soluble share per R dyad
  falls roughly like 1/R:

  | R dyad | soluble share |
  |---|---|
  | [100,200] | 35% |
  | [400,800] | 12% |
  | [1600,3200] | 3.2% |

  The count per p per dyad stays at about 3–4. This matches the `polylog/R` mechanism of the proof. It does not test the
  theorem's regime.

## 4. Required fixes (by location)

* **F1 (§4, "not new as a scale" sentence).** Cite Elsholtz–Tao's average bound directly (both types,
  `≪N log²N log log N`), not STATUS §1A, which quotes only f_I. State the ≤3-to-1 injection (R, slot) → triple. Note
  that this route gives a better exponent than the direct `log⁴` proof, which is kept only as a self-contained check.
* **F2 (§0 "Result (§4)").** Split the label:
  * the exceptional-set bound `O(X/log⁴X)` is unconditional and elementary (divisor and harmonic sums, `ω≪log`, Markov);
  * GRH enters only in the lower bound `E^{9+o(1)}` on eligible R;
  * add "asymptotic, no numerical onset", since it needs `log p ≳ 10¹¹`;
  * give §4 its own Scope clause: "one fixed R per pivot; the terminal exit at that R for any G, B; not adaptive R and not
    other exits".
* **F3 (§0 Triage, §4 "Next test").** Add the §4 triage (BARRIER-SCOPED; merge with the SCARCITY §4 / TWINS FRONTIER §6
  root cause; STATUS delta none). Mark the "Next test" paragraph Assessment.
* **F4 (§4 ¶1 and "Thus for those p").** Say explicitly:
  * the exceptional R-set depends only on p, which is why the result is uniform in M, G and the launch;
  * the exit implies third-face solubility (necessary, not sufficient);
  * no hypothesis from (2), and not even `B≡1 (2G)`, is used.
* **F5 (§4 middle slot, minor).** Say that `X/R+1≪X/R` uses `R≤X^.01`. Write "coprime pair" where `a+b≤A+1` is used;
  otherwise use `≤2A<R`.

No substantive defect found in the changed text. Main deductions verified: the U=1 ⇔ B|P tie and its third-face
consequence, (3), all three slot counts, and Markov.
