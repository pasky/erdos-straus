# Hostile review C of `notes/z136/CONE.md` at 8aab7c44c (Opus, cross-lab vs Astra author)

**Verdict: ACCEPT-WITH-FIXES.** Triage BARRIER-SCOPED, STATUS delta none: I agree with both. No claimed proof of ES, and no
major mathematical flaw. Every deduction in §§1–6 that I checked by hand holds, and the sharp coefficient 4 in (7) and the
§6 profile were replayed exactly. The fixes concern form and framing: one headline is close to a tautology, two links
dangle, and some notation clashes.

Scope of the diff `fe0055107..8aab7c44c`: the lane commit adds only `notes/z136/CONE.md`. The lane has no scripts or data,
so every claim in it is a hand proof. The other two files in the range are z135 export reviews and are not reviewed here.

## 1. What I checked, and how

**By hand, line by line**
* **Exit/(1):** the payment triple `GdU, pN, GdV` sums to `4/p`. Decomposition (1) works for coprime `U,V`
  (valuation argument), and `ab|S ⇔ N|E ⇔ UV|N`.
* **F1:** `−H ≡ (hb/a)²` mod R. For `l|N`, Jacobi reciprocity with `R≡3 (4)` gives `(l/R)=(p/l)`. `2|N ⇒ R≡7 (8)`. Hence
  `(H/p)=−1`, and `p∤d`.
* **§1:**
  * `L>2p` and the integrality of `D`.
  * Invariant (2) at `n=−1`, its ×p² propagation, and positivity.
  * `ρ·ρ̄=1` and the alternation of `√h,√j`.
  * The sum/product relations in (4), `(y−x)(z−x)≥0 ⇒ p^{2m}d≥(L−2p)x²`, and the identity `d(Bxv−p^{2m})=p(x²+v²)`
    (Vieta).
  * The bracket gap: `p·Bxv∈4ℤ`, and `p^{2m+1}≡1 (4)` makes `p(Bxv−p^{2m})≡−1 (4)`, so it is ≥3. **This uses p≡1 (4),
    which the text leaves unstated.**
  * Both identities in (5) and their mutual consistency, the positivity of X, and (6) ⇔ `w_{m±1}≥w_m`.
* **§2:**
  * The odd-power argument (`η+η⁻¹=2X√H` is irrational).
  * The descent to `√ε`, where X₁ and Y₁ have integral coefficients and are positive via the norm.
  * The multiplication by `ε=1+2DY₁²+2X₁Y₁√HD`, which preserves `X mod D` and both parities.
  * `D≡3 (4) ⇒ R≡3 (4)`, the computation `4EY²=DR²−2pR−1 ⇒ EUV=N²`, and `0<Y<R`.
  * Recovery of (1), including `S|N` and `H|N/S`.
* **§3:**
  * `pY>d`, giving `pX/(2S)>d²`.
  * `HX₁X₂−d²≡0 (D)`, from `2SHX_i≡−p` and `(D,2SH)=1`.
  * `u>1`, and `X₂>uX₁≥(1+D/d²)X₁ ⇒ a₂b₂>S` through `2Dab=pX+2Sd²`.
  * The ν/primitivity bookkeeping, including `Y≡2 (4)` for `4|d` and x odd for `2|d`.
  * The class-quotient formula, and the fact that the scalar part of ε² is ≡1 mod 2D.
  * Reconstruction: I re-derived `2D·N/(SH)=pX+2Sd²` as a formal identity.
* **§4:**
  * The initial equality and the Vieta step `(A,B,s,t,k)→(B,A,t,r,k−2)`. r is integral by `gcd(p²,As)=1`, and `p∤r`.
  * The k=1 exit. Minimality from `p√C>1` and `q√C>p`.
  * `m₁≤(i+3)/6` against `p^{2m₁}≥L−2p>p^{i/2+1}`. The AM-GM step `(p²+q)√C≥2p√(qC)` is fine.
  * The same-L payment ceiling `L²/4=Gd²(pR+1)≤p(p+k)²/(4k)+(p+k)³/(16k)≤3p³/2`, the paid ceiling `R≤p²+1`, and the
    Euler/reciprocity conditions in the fixed-reserve family (`q≡3 (4)` from `p^i+1≡2 (8)`).
  * `4HD=(p^i+Cp²+1)²−4Cp²`. The quartic's roots are distinct and nonzero, because `c−2p√C=(p√C−1)²>0`, so Siegel
    applies.
* **§5:**
  * (8) via `R<2V/d`.
  * `Bxv≤4p^{2m}` (which needs `L>4p`), and that m=0 is impossible.
  * (9) and all four inequalities of (10). The case `u>λ` uses `(1+t)²≤16t/3` on `[1,3]` (roots 1/3 and 3).
  * `δ≥m(λ−3)−2λ`, and the step `mλ≤δ+O(λ)`. The text skips that step: it needs `m≤2λ+4` from `λ>6`, `δ<λ²`.
  * Completing the square.
* **§6:**
  * Identities (12) and (13), including the divisibility `C²≡−16D²fpt³ (s)`.
  * Both edges, `T<4p²s`, `k≤T³`, `T³/k≤T³`, and `C<4T`.
  * The example identities `pr=4es−u`, `ru=pes²+1`, `C=4u−p²s=1`.
  * The BV bookkeeping: `α<1/2`, and the main term `≍X/(α log X)`.

**By independent replay** (my own Python under `uv`, `ulimit -v 2e6`, each run under 5 s, in a `mktemp -d` scratch
directory; nothing committed)
* **(a) Brute force over all form-(1) decompositions,** with non-coprime U,V and non-squarefree h,j included. Scope: all
  `R≡3 (4)<1200` for `p∈{17,41,73,89,97,113}`, which gives **918** decompositions.
  * Checks: F1, `p∤Rd`, the integrality of D, (2) to (6) in 600-digit decimals (min index m up to 59), the bracket ≥3, and
    the integrality and positivity of (5).
  * The §5 bounds (8) and (9), and all §6 identities (12), (13), the divisibility, and the edge identities.
  * For the 37 paid launches: `L²/4≤3p³/2` and `R≤p²+1`.
  * Result: **0 failures.**
* **(b) §3 test:** 540 (E,d) keys after deduplication by (R,U,V). No key has two paid launches, and no paid launch is
  non-least. This test is weak: only 2 keys had ≥2 coprime launches in range.
* **(c) §2 test:** 146 deduplicated d=1 launches with `HD≤10⁹`, using the fundamental Pell unit from continued fractions.
  In every case η² is an odd power of ε. Two cases are non-fundamental (k=3, at `p=17,R=247` and `p=41,R=1159`). In both,
  η·ε⁻¹ reconstructs an integral launch with `R₁=7≡3 (4)`.
* **(d) §4 test:** I ran the construction at
  * p=17, i=3, q ∈ {3, 7, 27, 63, 91, 351, 819};
  * p=17, i ∈ {5, 9, 13}, q=3;
  * p=41, i ∈ {3, 5}, q=3.

  Every assertion in the Vieta descent holds. The launch is **Pell-fundamental (k=1)** in all 12 cases. The 6 cases I
  walked have `m=(i+1)/2`, `z_m=1`, `z_{m+1}=q√C`, and none is paid.
  * A small explicit instance: p=17, i=3, q=819, C=6 gives `U=23²`, `V=6·1499²`, `R=13482535`, `N=277·6·23·1499`.
  * The fixed-reserve family with C=6 at p=17, i ∈ {3, 5, 7, 9, 11}, matches the 4HD formula exactly. Its squarefree
    kernels of HD are pairwise distinct, though the kernels used trial division only.
* **(e) Sharpness of the 4 in (7):** p=17, q=3, i ∈ {5, 9, …, 41}, with exact integers up to roughly 1000 digits.
  * `log_p(R/s²)−2i=1.23` is constant, and `δ=i²/4−O(i)`.
  * `4√δ−log_p(R/s²)` converges to −2.615. That is a bounded O_p(1) excess, so the coefficient 4 is attained and cannot
    be lowered.
* **(f) §6 examples:** for p ∈ {2521, 9241} (both ≡1 mod 840) and every `s≡3 (4)`, `s|16p+1`, `R/(p⁶s⁴/16)=1.000000`.
  The δ values run from 0.31 to 1.05.

**Not checked**
* Siegel and BV themselves, which are cited.
* That each field occurs only finitely often, beyond the 5-term kernel check.
* The PORCH and BILATERAL cross-references, because those files are not in this tree.
* §3 effectivity on any case with d>1 and more than one class.
* Large-d launches.
* Screens F2 to F4 (boilerplate).
* Priority/novelty, which the note itself disclaims.

## 2. Challenges and debate

1. **The headline about "least launches in distinct fields" is close to a tautology (§0, §4 "Field variation").** At
   fixed p only finitely many launches have `R≤R₀`, by `SHab=N`, and the note says so itself. So *any* sequence of
   pairwise distinct fields has least launch heights tending to ∞. The only content is that the fixed-reserve family meets
   infinitely many fields, which is the Siegel step. The real barrier content is elsewhere and is correct:
   * the supplied launch is *already* the least d=1 launch at its E, and stays least after a changed reserve;
   * no label with the same L pays;
   * every paid label has `L≤√6·p^{3/2}` and `R≤p²+1`.

   §0 should lead with those facts, and should call the field-variation clause what it is (Siegel plus pigeonhole).
2. **The §0 Result sentence is overloaded.** It fuses three results and is not parseable by a reader of STATUS or
   FRONTIER. It should be split: (i) §4, fundamental and unpaid fixed-reserve supply; (ii) (7) with its sharp constant;
   (iii) (11) with its matching range `0≤δ≤1`.
3. **§1 bracket gap.** "At least 3/p" silently uses `p≡1 (4)`. It is true here because p≡1 (8), but it should be stated,
   since for p≡3 (4) the gap is only 1/p.
4. **§5, the step "mλ≤δ+O(λ) by δ<λ²".** As written it skips the bound `m=O(λ)`. That bound follows from
   `m(λ−3)≤δ+2λ<λ²+2λ` and `λ>6`, and the note should add the half-line.
5. **Is (7) "absolute"?** The O(log p) constant is absolute, which I confirmed by tracing every ≪ in the argument. The
   sharpness family shows only that the *coefficient* is optimal: the excess there is bounded but nonzero (about 2.6 at
   p=17). Saying "4 cannot be lowered" is correct. The note should not suggest that the O(log p) is sharp.
6. **§3 effectivity.** The reduction to `1<η≤ε²` per class is correct. Note that each class can have two
   representatives in that window (η and ηε), and that the window size grows with the regulator, so the reduction
   is not efficient. The note does disclaim any bound on E,d in terms of p.
7. **§6 provenance.** "The director's elementary two-arm argument (communicated during z136)" is not a verifiable source.
   The proof given is self-contained and correct, so the sentence should either cite a file or simply credit the director.

## 3. Required fixes (by location)

* **F1 (§0 Result and §4 "Field variation"):**
  * Reword per §2.1–2.2 above.
  * State explicitly that unboundedness in distinct fields is pigeonhole plus Siegel.
  * Lead with "supplied launches are Pell-fundamental, unpaid, and every paid label has `L²/4≤3p³/2`".
* **F2 (§0 Label, §4, §6):** fix the dangling links.
  * `PORCH.md` exists only on `side-agent/z136-porch`, at 48ff1204b and 3996d8e4f. It is neither in this commit's tree nor
    on `main`.
  * `BILATERAL.md` is on `main` but not in 8aab7c44c's tree.
  * Merge after those notes, or add a pointer with the commit.
* **F3 (§1, after (4)):** add "since p≡1 (4), p^{2m+1}≡1 (4)".
* **F4 (§5, "Otherwise mλ≤δ+O(λ)"):** add the bound `m≤2λ+4`.
* **F5 (§6, notation):** rename the §6 variables `D, C, k, u, e, T`. They collide with D (the discriminant), C (the §4
  reserve), k (the §4 exponent and the payment index), u (the §3 unit and §5 log) and e (the §1 coefficient). For example,
  use `𝒮` for the §6 D.
* **F6 (§6 provenance):** cite a file or drop "communicated during z136".
* **F7 (§0 Review line):** record the reviews.
* **Optional:** add the small §4 instance from §1(d) as a replayable sanity example.

## 4. Triage

BARRIER-SCOPED is correct: it means one FRONTIER §6 line, merged with the LADDER §6 "one root climbs" root cause, if one
exists. (7) and (11) are sharp structural height bounds for single-root launches. They are not records about ES itself,
so STATUS delta is none. Nothing here implies ES or ES for any family of primes.
