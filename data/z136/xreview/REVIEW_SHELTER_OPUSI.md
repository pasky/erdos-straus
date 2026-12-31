# REVIEW_SHELTER_OPUSI — hostile Opus review of SHELTER §8 (rigidity + BP Thm 1.3 transfer) at `24108dc03`

Reviewer: Opus (Claude), cross-lab review of Astra work. Scope: `24108dc03:notes/z136/SHELTER.md` §8 and the §0
"Supplement §8" paragraph only, plus the proposed STATUS §1B clause. I assumed §§1–7 are correct as previously reviewed
(A–H, Export C). Diff `58e1978be..24108dc03` touches only SHELTER.md (§0 supplement plus §8 and a one-word §7 edit). No
scripts or data changed.

**Verdict: ACCEPT-WITH-FIXES.** No CLAIMED proof of ES, and no major flaw. The rigidity lemma is correct and elementary.
The BP Thm 1.3 transfer is correct. The parent's proposed strengthening (§5 below) is also correct.

## 1. BP input (checked against the cached PDF text)
The cached `bar.pdf` has sha256 `223322556dfa…6c2e`, which matches `data/z136/PRIORITY/sources.tsv`. I read `bar.txt`
ll. 94–146 (Thm 1.3, Cor 1.4) and 300–335 (Lemma 2.3).
* Thm 1.3: C=C(s,D,ε) holds for **every** closed V⊂𝔸^s of degree ≤D. It gives m≤C, **deg Yᵢ≤C**, Uᵢ⊂(Yᵢ)_sm,
  V(ℚ)=∪Uᵢ(ℚ), and N_{Uᵢ}(P)≤C P^{a⁺(Yᵢ)+ε}. The cover is independent of P, and the bounds are "independent of the heights
  of the equations". §8 needs exactly this: the dilates `n⁷·V₃` (and §2's `Q·V_d`) have fixed degree, and their
  positive-threshold curves have degree ≤C. By Lemma 2.3 these curves are polynomial, with a birational ℚ-parametrization
  of max degree equal to deg Y. ✔
* The parametrization is the normalization of Y: it is finite because only ∞ lies over the boundary. So smooth rational
  points have rational parameters, and two ℚ-parametrizations differ by an affine change of t. The §8 valuation
  argument is therefore independent of which parametrization is chosen. ✔
* Label "CONDITIONAL on BP Thm 1.3 under the same Vojta input" is accurate.

## 2. Rigidity (hand-checked line by line): correct
Let M_D be the space of (x,G,L)∈ℂ[t]^3 of degree ≤D with ((x−1)G−1)L=x^{2d}. M_D is of finite type.
* A component whose evaluation map is not dominant has an irreducible image closure of dim ≤1. All its nonconstant
  members then share that one image, since nonconstant polynomial maps are finite and so have closed image. ✔
* In the dominant case, ℂ(V_d)=ℂ(x,J) (G=(J+1)/(x−1), L=x^{2d}/J), so x and J are algebraically independent in K(t)
  and dx, dJ are independent. Then ι_{∂t}(dx∧dJ)=x′d_KJ−J′d_Kx≠0 **provided (x′,J′)≠0**. **Gap (F1):** the component
  of constant maps (≅V_d) *is* dominant, and there x′=J′=0. The note's "ignoring constants" must be made explicit at
  this step. The fix is easy: constancy is a closed condition, so a component either consists of constants or has a
  nonconstant generic member. In the latter case x,J∈K would force G and L constant too, a contradiction.
* Choose δ∈Der_ℂ(K) pairing nonzero with that element, which is possible since Ω_{K/ℂ} is finite-dimensional, dual to
  Der. Set φ=ω(δ,∂_t)∈K(t)^×, where ω=dx∧dJ/((x−1)J).
  * At π|x−1: J≡−1, and ω=dx∧dG/J, so φ is regular.
  * At π|J: π|x (JL=x^{2d}) and x−1≡−1. I expanded x=π^a u, J=π^b v. The π^{−2} terms cancel (ab(δπ·π′−π′·δπ)),
    leaving at most a simple pole, which the factor x (a≥1) kills.
  * At ∞ (s=1/t, δs=0): with x−1=s^{−k}u, J=s^{−j}v and u(0),v(0)≠0, the relative part has at most a simple pole.
  * So deg div(φ dt)≥−1. A nonzero differential on ℙ¹_K has degree −2, a contradiction. ✔
* I checked the identity dlog(x−1)∧dlog J = dx∧dG/J symbolically with sympy (difference 0).
* This argument is in substance the standard fact that an affine surface with a nonzero section of K+B (THROAT §7) is
  not 𝔸¹-ruled, specialised to bounded degree. It is a fine self-contained proof. **Label it PROVED (elementary)
  separately in §0 (F4).**

## 3. Uniform cubic count: correct
* With a fixed ℚ-parametrization from the finite list, c₀x∈ℤ[t]. t=A/B is a root of c₀n·x(t)−c₀N, so the rational root
  theorem gives B | n·c₀·lc(x). Hence τ(cn)=H^{o(1)} choices of B. ✔
* With P,Q coprime and without real zeros, set P̃=B^U P(A/B) and Q̃=B^V Q(A/B), cleared. Then:
  * gcd(P̃,Q̃) is bounded by the resultant, since the forms have no common projective root (leading coefficients ≠0);
  * gcd(P̃,B) | lc_P because (A,B)=1;
  * so B(w) ≫ |P̃|·B^{U−V}|Q̃| ≫ max(|A|,B)^{U+V}, the forms being definite on ℝℙ¹. ✔
* The box is P≤n⁷H^{O(1)}≤H^{O(1)} since n<mX≤H. The degree lemma (§7, not re-audited) uses only "n odd, 4|m", so it is
  uniform. ✔

## 4. Supported words at q∥b: correct
* x is nonconstant, and x>1, J>0 on ℝ (§2) at any curve carrying a counted point, so K=deg x is even, hence ≥2.
* At a prime q good for the curve (integral coefficients, unit leading coefficient), v_q(x(t)) is either ≥0 or
  K·v_q(t). So v_q(b)=1 is impossible.
* Thm 1.3 covers all of V(ℚ), so counted points lie only in Uᵢ of threshold-zero strata. These contribute C·P^{ε′} per
  dilate, and the Rankin count of dilates is unchanged. ✔
* Quantifiers: d>3/ε, then slack ε′, then degree bound C(3,max(3,2d),ε′), then the finite list, then the bad primes.
  So the threshold depends on ε **only** (A plays no role: F3, cosmetic).
* §§3–4 at n=p: b∈{1,p}, and b=1 satisfies the old root condition with s=a−1≡3 (4). Nothing else in §3 uses p mod 4. ✔
  For (S), the exponent is rescaled before the threshold is fixed; the note says so. ✔
* **Falsifier check (supports the scope):** the §6 curve has x=ah/192. I recomputed its coefficients:
  [85683/64, 6591/16, 3211/32, 169/16, **325/192**], with K=4. So 3 is a bad prime, and v₃(x(t))=−1 at 3-integral t.
  §6 shows the supported count (B(w)≤H, rad B(w)|Z, m=4) is ≫H^{1/12} at n=3. A threshold is therefore genuinely
  necessary (C(ε)≥3 for ε<1/12). This is consistent with §8 and worth stating (F4).

## 5. Parent's proposed strengthening (b whose primes ≡3 (4) all exceed C, any powers): CORRECT
* On a curve carrying a counted point, both K=deg(x−1) and deg J are even: x>1 and J>0 on ℝ, and both are nonconstant
  (§2).
* With deg J/K=u/v in lowest terms, v=K/gcd(deg J,K), so K/v=gcd(deg J,K) is even.
* §2's (3) holds at every prime of b, so b=b₀^v with this curve's v.
* At a good prime q|b: v_q(b)=K·(−v_q(t)), hence v_q(b₀)=(K/v)·(−v_q(t)) is **even**.
* If every prime ≡3 (4) of b exceeds the bad-prime bound, then b₀≡1 (4), b is odd (4|a, (a,b)=1), and b≡1 (4).
  §2's Jacobi chain uses only b≡1 (4) and b₀≡1 (4) for this one v, so the contradiction goes through and no counted
  point lies on a listed curve.
* Hence (2) and (S) hold for all odd n whose prime factors ≡3 (4) all exceed C(ε), with arbitrary exponents and
  arbitrary primes ≡1 (4). This subsumes "large p≡3 (4)", "large squarefree", and the old "all factors 1 mod 4".
* It also explains the §3 remark on b=q² for large q: K must be 2, so v=1 and b₀=q².
* Caveats:
  * It does **not** subsume the q∥b variant, which allows small primes ≡3 (4) in b next to one large q.
  * §1's hypothesis must be restated curve-free, as "every prime ≡3 (4) of b exceeds C(ε)". The "every representation"
    clause is not needed in that variant.
  * Small primes ≡3 (4) genuinely fail (n=3, 9 by §6).

## 6. Required fixes
* **F1 (§8 rigidity, minor, substantive wording):** exclude the constant-map components explicitly before "not both line
  derivatives vanish", using the closedness-of-constancy argument in §2.
* **F2 (§8 rigidity, cosmetic):** define the contracted differential as φ dt with φ=ω(δ,∂_t). State that each
  non-dominant component yields at most one nonconstant image.
* **F3 (§8 "Supported words", cosmetic):**
  * write C=C(ε), since A plays no role;
  * say "relevant" means carrying a counted point, which is needed for positivity;
  * say "excludes every counted point with a rational parameter (all of Uᵢ(ℚ))".
* **F4 (§0 Supplement §8, label/scope):**
  * label rigidity PROVED (elementary) separately;
  * add that the threshold is necessary (the §6 curve has bad prime 3; the supported count fails at n=3, 9);
  * record C(ε) as ineffective and non-uniform.
* **F5 (STATUS clause).** "Both bounds" is ambiguous inside a row that also carries the Hu and REFINE counts. Suggested
  replacement: "CONDITIONAL on BP Thm 1.3 (same Vojta input), the supported-word and square-split counts (4|m retained)
  also hold at every prime p>C(ε), in particular p≡3 (4) [or, with §5's strengthening: every odd n whose prime factors
  ≡3 (4) all exceed C(ε)]; C(ε) ineffective; fails at n=3 (SHELTER §6, §8)."
  * Triage: the scope extension of an existing conditional upper row is acceptable as a half-line clause, with no new
    row.
  * Its ES relevance is low, since primes ≡3 (4) are ES-trivial. Its value is methodological: the Jacobi sign is not
    needed at large primes. Keep it short, within the 6-line cap.
* **F6 (optional):** adopt the §5 strengthening in §8 with the evenness argument above and the caveats.

## 7. Coverage
* **Checked:** §8 line by line by hand; the §0 supplement; the STATUS clause; BP Thm 1.3, Cor 1.4 and Lemma 2.3 text
  against the cached PDF text (sha-matched).
* **Replays:** one sympy run (<1 s, ulimit 2 GB, mktemp scratch) of the §6 x(t) coefficients and the dlog identity.
* **Not checked:** BP's proof or (V); THROAT §7's surface threshold; §7's degree lemma (assumed, from G/H); §§1–6; any
  scripts or data. I did not audit effectivity (none is claimed).
