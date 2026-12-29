# REVIEW_SCARCITY_OPUSG — hostile cross-lab review of z128 SCARCITY §4 (at 10ae2ecab)

Reviewer: Claude Opus (Pi side agent z128-rscarcityg), independent of the Astra author.
Object: `git show 10ae2ecab:notes/z128/SCARCITY.md`, diff `616bc4304..10ae2ecab` (note only; that commit has no scripts or data).
Priority as instructed: §4 intro and dictionary, §4.1, §4.2 (third face first). §§1–3 not re-proved. §4 depends on them only through §2's subset count (first face at k).

**Verdict: ACCEPT-WITH-FIXES.** The fixes are about form and precision. I found no mathematical gap in §§4–4.3. No CLAIMED proof of ES, and nothing in it concerns ES at all inputs. Triage BARRIER-SCOPED and STATUS delta none: I agree (it is one family and one step, so one FRONTIER §6 line).

## 1. Coverage

| item | depth |
|---|---|
| §4 theorem statement, constants, hypotheses (9) vs BANK §8 | checked against `notes/z127/BANK.md` §8 at 10ae2ecab |
| Mark dictionary, (10), residual denominators, coprimality | line by line by hand; brute force (below) |
| Two-divisor criterion as used ("coprime a,b, ab∣N, z∣a+b") | re-derived from (zy−N)(zw−N)=N² |
| §4.1 subset/f-union, (11), second and third faces at k | line by line |
| §4.2 faces 1, 2 at m incl. equality/transpose cases | line by line; brute-force structural check |
| §4.2 face 3: (a,g), (a,j)+monic degeneracy, (g,j)+(12), gj²=k, Δ=0, Pell/ideal count, exponent | line by line; sympy for all identities |
| §4.3 W, all four positions incl. the three polynomial-identity exclusions | line by line; sympy solve of coefficient systems |
| **Not checked** | §§1–3 (only used as stated); z80 EXTREME moment; BANK §8 proof (only its sizes); REMDESC §22.1 "three-face split" remark; the effective size of "X sufficiently large" |

## 2. Main deductions checked

**Dictionary.** II mark 4gab=p+t′, a+b=jt′ gives 4/p=1/(gab)+1/(pgja)+1/(pgjb), and I mark 4gab=1+pt′ gives 1/(pgab)+1/(gja)+1/(gjb). Secondaries are 4gja−c. The denominators in (10) are correct for each of the four positions (II-prim and I-sec → (p+z)/4; II-sec → p(z+1)/4; I-prim → p(pz+1)/4). The residuals are z/[p(p+z)/4], z/[p(z+1)/4] and z/[(pz+1)/4], and they are coprime for z<p (z odd). The two-divisor criterion follows: α/β = (zy−N)/N in lowest terms has α,β∣N, so αβ∣N, and z∣α+β. Only the necessity direction is used, as the note says.

**§4.1.** f is the product of the h smallest odd primes of x, so f ≤ x^{h/ω_odd} = X^{1/20+o(1)} < X^{.06}. Σ1/f ≤ (Σ_{r≤X^{.06}}1/r)^h/h! = X^{−c/20+o(1)}. In (11), (k,f)=1 because (k,x)∣(k,p). The CRT count is X/(kf)+1 with kf ≤ X^{.222}, so the +1 terms are negligible.
* Face 2: the p-free pair has a+b ≤ (k+5)/4 < k. Otherwise p ≡ −b/a mod k with ab∣(k+1)/4, which gives τ(A)² classes depending only on k. ✓
* Face 3: k∣4a²g+1 follows from b≡−a. The class of w mod f/(f,st) comes from p≡−k (f). The interval of w has length ≍ Xk/(st) ≥ (Xk)^{1/3} ≫ kf, so there is no +1 loss. Σ(f,st)/(st) ≤ (1+log N)²3^{ω(f)}, via (f,st) ≤ Σ_{d∣(f,st)}d and assigning the primes of d to s or t. ✓

**§4.2 faces 1–2.**
* The size step |ga²−D| < m holds because ga² < (k+1)²/4 and D ≤ X^{.334} < m ≍ X^{.838}.
* From ga²=Gu² with G squarefree we get a∣u and Gu∣ga, hence Gu∣(k+1)/4 (because (m,D)=1).
* The transposed mark (t′=m, arms u,(p+m)/(4Gu), j=(k+1)/(4Gu)) has II-secondary label 4Gju−1=k at u. So this branch reduces to §4.1. ✓
* In the p-branch: m∣4a²g+1 forces b<m; the equality b=4Da forces a=1 and D∣(k+1)/4; the other case gives a>m/(4D), bg ≤ (k+1)D and m∣b²g+4D² ≠ 0. ✓
* Face 2: the equality case gives D∣x=k(m+1)/4−D. The zero case b²g=D gives Gu∣(m+1)/4, hence Gu∣x. Both are paid roots u∣x/G, i.e. marks at primary k, excluded by §2. ✓

**§4.2 face 3 (priority).**
* gaj ≤ (pm+1)/(2m), and the smallest pairwise product is ≤ (gaj)^{2/3}.
* (a,g): m∣4ga²+1. ✓
* (a,j): b∣j²(pm+1) ≡ ka²−4Dja+j² (mod b) (sympy remainder 0). At zero, T=j/a is a root of the monic T²−4DT+k, so T∣k and p ≡ −(T+k/T) (mod k). That is τ(k) classes depending on k only, so (11) applies legitimately. Note that this needs the ω(x) hypothesis, which (9) supplies. ✓
* (g,j): (12) and Δ=B²−4AC=16gk(gj²+4D²−k) are verified symbolically.
  * gj²=k: g(b−a)²=4Dm−1 (verified). The count ≪ √(DX/k) with D/k < Gk/4 ≤ X^{.172} totals X^{.92} over the triples.
  * Δ=0 forces k>gj², so A<0, hence a unique a and m.
  * Δ≠0: z²−Aw²=Δ with polynomially bounded z,w.
    * A a positive square: use the divisor bound.
    * Otherwise: count elements of O_K ⊇ Z[√A] generating ideals of norm |Δ|. That gives X^{o(1)} ideals, ≤ 6 units in the imaginary case, and O(log X) units in the real case (both embeddings lie in [X^{−C},X^{C}], and ε₀ ≥ golden ratio).
  * z determines a and w determines m (A≠0). ✓
* **Tight exponent.** Triple count Σ_{k≤K}(k/2)·X^{.01} ≤ X^{.33328}/4. θ+.01 = 0.1616327 < .16164 (margin 7.3·10⁻⁶). .33328+2/3 = 0.999947 < .99995 < 1−.00002. ✓ (see fix F5).

**§4.3.**
* (13) and l=4Ge−1 ≥ 3 (needs e>0, from §4.1's first face) are verified. W ≍ p²/R ≫ p.
* II-prim: W ≤ (p+4)/3 is impossible.
* II-sec: W sits at the larger arm and Tt′ ≪ R. The identity system solves to D=kl²/(l−1) (sympy), which is impossible by parity since (l−1)∣k.
* I-prim: 4gj²sW=(p+s)²+4gj² and gj²s ≪ R. The identity gives (lk−D)s=k (sympy: D=(3kl±√(k(kl²−8)))/4, s=2D−lk), and then (s,k)=(2D,k)=1 together with s≡3 (4) is a contradiction.
* I-sec: sW=p²+4gj² is verified. s≠R by parity, the error is o(1/R), so s>R and H ≍ R/(s−R). The identity gives D(2k+1)=lk(k+1) (sympy: H=4k(k+1)), impossible since (k,D)=1, k≥3.
* Totals: Σ_quad R ≤ X^{.99}. ✓

**Exceptional set.** It is X^{1−c+o(1)} (§2) + X^{1−c/20+o(1)} ((11), face 3 at k) + X^{.83}, X^{.92}, X^{.99995} (§4.2) + X^{.992} (§4.3). That is ≤ X^{1−η} with η=min(c/40,.00002) for large X. ✓

## 3. Independent replays (scratch `mktemp -d`, uv, ulimit 2 GB, <90 s each, one process)

* `alg.py` (sympy): the identities above, the (a,j) remainder, and the three identity systems of §4.3 solved for (·,·,D). All match the note.
* `bf.py` / `bf2.py`: for all primes p≡1 (8), p<6000:
  * all ES solutions (via the divisors of N²) → intrinsic labels by type and position, checked against (10) and the 3 mod 4 rule (no failure);
  * all compact II starts with e<u<k/2, G squarefree, restricted to the regime 4Gk³<p, where the size steps of §4.2 apply.

  Results:
  * 159 face-1 coincidences of m with a p-free pair. All have Gu∣(k+1)/4, and in every one k is a II-secondary label, as §4.2 predicts.
  * No W at II-primary in that regime. W at I-prim and I-sec never occurs there; W at II-sec occurs, which is consistent with the non-identity count.
  * Without the regime restriction, both "violations" occur, as expected for small p. For example W at II-prim at p=41, k=7. This confirms that the asymptotic size hypotheses are genuinely needed.

  This is a sanity check of the lemma structure, not evidence for the asymptotic count.

## 4. Required fixes (all minor; no change of label)

* **F1 (§0, §4 line).** "In any of the nine pairs of positions" is ambiguous, because marks have four positions (II/I × primary/secondary). Say "for each of the three start labels and every position of either type (four positions, grouped into the three faces of (10) for k and m, and treated directly for W)".
* **F2 (§4 theorem, label).** The dependencies should list §2's subset count (divisor bound, Mertens, Stirling), and Mertens for Σ1/f in §4.1. The REMDESC dictionary is used only definitionally; necessity (10) is verified in the note. Say so, so that the reliance on REMDESC is not overstated.
* **F3 (§4 theorem, (9)).** State how c relates to BANK, e.g. "for BANK starts take any 0<c<min(1,c_ε/log 2), as in §2". Otherwise "covers BANK §8" leaves c implicit.
* **F4 (§4.2 face 1).** The sentence "In fact to see k as a secondary one must use G with these arms" is garbled. Replace it with: "This mark has II-secondary label 4Gju−1=k at arm u (j=(k+1)/(4Gu)), so the case is excluded on the good set of §4.1."
* **F5 (§4.2 end / §4 theorem).** Record that the exponent margins are 7·10⁻⁶ (k) and 3·10⁻⁵ (face 3). "X sufficiently large" means at least log X ≳ 1.6·10⁴ for the k-exponent alone, and the X^{o(1)} divisor losses need far more. The result is asymptotic only, and no numerical range is implied.
* **F6 (§4.2 Pell).** Add that A need not be squarefree: count elements of O_K ⊇ Z[√A] of norm Δ. This is harmless but should be stated.
* **F7 (§4.3).** "O(R log³(2R)) per quadruple": the argument gives O(R log(2R)) per case. Either fix the exponent or say where the cube comes from.

## 5. Substance and scope challenges (no change required, but the scope must stay as written)

* §§4.2–4.3 never use ω(x) or F, except for the (a,j)-degeneracy, which uses (11). They exclude the labels m and W for **all** compact starts in the size range. Only the small label k needs richness. The note could say this (it strengthens the statement and clarifies where BANK's richness actually hurts), but this is optional.
* The theorem is one-step and concerns marks only. It allows paths through intermediate non-mark states sharing labels, and REMDESC strict-drop searches at positive cost. The "Limit" paragraph states this correctly, and BARRIER-SCOPED is the right triage. It is not BARRIER-BROAD: it excludes no proof class beyond "pay a BANK start by one refit".
* Almost-all only. There is no statement at a hypothetical least counterexample, and the note correctly says so.
