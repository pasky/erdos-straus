# REVIEW_SIGNATURE_OPUSB — independent hostile cross-lab review of z133 SIGNATURE

Reviewer: Claude Opus (cross-lab, for Astra-authored work). Target: `notes/z133/SIGNATURE.md` at `4df970878`.
The diff `d5079e0e6..4df970878` touches only that note (82 lines). There are no scripts or data to replay.

## Verdict: **ACCEPT-WITH-FIXES**

I found no mathematical error in §§1–4. The fixes are about form, labels and scope. The most important one: §0 does not
describe the note's main content (§§3–4). This is not a proof of ES, and nothing in it claims one. No CLAIMED item, no
major flaw, no service issue.

## 1. What was checked, and how

### §1 (decoder (1)), hand-checked and replayed
* Algebra: x = ebd = eb(fk−b) = k(A+1)/4 − eb² = (p+k)/4. Also 1/(pebf)+1/(pedf) = kf/(pebdf) = k/(px), so
  1/x + k/(px) = 4/p. d>0 because fk > (p+4eb²)/(4eb) ≥ b. Correct.
* KIT §1 interface (read from `4df970878:notes/z132/KIT.md`): T₀=p, G=e, u=b. Then k | p+4eb², gcd(u, x/G) = gcd(b, bd) = b,
  so the credit is Gd = eb and the debt is u/d = 1. Also k ≡ 3 (4) because p ≡ 1 (4). Correct. The note reuses the letter
  d for its own d=fk−b, while KIT's d means the gcd, which is confusing.
* F1: −4eb² ≡ m² mod A, and A is coprime to 4eb because A ≡ −1 mod 4eb, so m is a unit and (−e/A) = +1. But A ≡ −1 mod 4e
  gives (−e/A) = −1, a contradiction. Replay: all A ≡ −1 mod 4e with e<40 and A<4000 give −1, with 0 exceptions.
* Replay (sympy, exact fractions, within 45 s, in a mktemp dir): the identity was asserted for every hit. p=409 has 11
  hits, 4 of them with b=1. p=2521 has 4 hits and **no b=1 hit**, which matches the F4 claim "b=1 misses 2521". p=3361 has
  3 hits, p=241 has 4. Every prime p ≡ 1 (8) below 2·10⁴ has a solution of (1) in the bounded search, so (1) is not
  vacuous. The ★ and II₁ claims at 409 and 3361 were not checked (their definitions were not loaded).

### §2 (dyadic twist removes (H2)), hand-checked
* The character facts are right. (ℤ/2^r)^× = ±1 × ⟨5⟩. An even η with η(5) of order 2^{r−2} is primitive, and η² has
  conductor 2^{r−1}. Because r−1 > v₂(N), cond₂(ψ₀η²) = 2^{r−1} ≥ 16.
* Hecke: from a′(m) = η(m)a(m) and Shimura's T(ℓ²) formula (with ψ′ = ψη²) I re-derived T′(ℓ²)F′ = η(ℓ)²λ_ℓ F′ term by
  term. So the Shimura lift is φ⊗η², and φ′⊗(ψ₀η²)⁻¹ = G exactly at the level of representations.
* **Robustness note (strengthens the claim):** (H2) also holds through its third alternative, 16 | M(φ′). Twisting φ
  (2-adic conductor exponent a(φ) ≤ v₂(N)) by η² of exponent c = r−1 > a(φ) gives a(φ⊗η²) = 2c ≥ 8. So the conclusion
  does not depend on reading "(b) 16 | cond χ₀" exactly as transcribed in `Z59_WALDS.md` §2 (W-T1).
* On the class C: Théorème 1's local c_p are ℤ_p^{×2}-invariant at p | N_W (which has the same primes as N, since Q is a
  power of 2) and equal 1 elsewhere for squarefree t. So a_t(F′) = K′(F′) t^{(κ−1)/2} A′(t) on C, and B = A′/η has |B|² = |L|.
  η is not constant on C, which is why B is only a function, and the note handles this correctly.
* Sign: for t ∈ C we have t>0 and t ≡ 1 (8), and t is a square at every odd ℓ | N. Hence χ_t(−N_G) = 1, and by (IK)
  ε(G⊗χ_t) = ε(G). So ε = −1 kills the whole class. If the class contributes but a₁ = 0, then L(½,G) = 0 with ε(G) = +1, so
  the order of vanishing is even and ≥ 2. Correct.
* The twisting lemma itself (level NQ², character ψη², theta multiplier) is only sketched. It is standard: Shimura 1973
  (Ann. Math. 97) Lemma 3.6. I checked the sketch's key point, d′ ≡ d mod 8 and mod the odd part of c because Q² | c, at
  the level of reciprocity bookkeeping only. I accept it as standard.

### §3 (sign estimate (3) and falsifier (4)), line-by-line hand check
* §3.1 Hecke bound: in normalized form the generating function is (1−bU)/((1−αU)(1−βU)) with |α|=|β|=1 (Deligne) and
  |b| ≤ ℓ^{−1/2} (Shimura). The degree-j coefficient is ≤ (j+1) + jℓ^{−1/2} ≤ 2(j+1), and ∏2(j_ℓ+1) = 2^{ω(m)}τ(m) ≤ τ(m)².
  Correct. The tail Σ_{m>z} τ⁴/m² → 0. Domination is legitimate. R(H_z) ≤ R(H) holds pointwise.
* The cross terms are handled correctly. Rankin–Selberg plus Wiener–Ikehara applied to the *sum* (nonnegative
  coefficients) gives additivity of the residues, by Petersson orthogonality of distinct (nebentypus, newform) components.
  This orthogonality is preserved by sieving because it is witnessed at good primes above z. The squarefree cross terms
  are bounded by tail(z)·√(RR′), which → 0 as z → ∞. So the squarefree second moment is ≫ X. Correct.
* Components after the projection are supported on units, not on the progression. The note says "units", which is the
  correct and sufficient statement.
* (5): c on squarefree n ≡ 1 (M) is a fixed combination of K_i B_i(n), and |c|⁴ ≪ Σ|L_i(½,G_i⊗χ_n)|². The conductor is
  n²·cond G, so the AFE has length J = X^{1+η}. For n ≡ 1 (4), χ_n(b₀) = (b₀/n). Heath-Brown's 1995 Thm 1 gives
  ≪ (X+J)(XJ)^ε Σ|coeffs|². So Σ|L|² ≪ X^{1+ε} unconditionally. Correct.
* (6): the large-d part comes to (Σ|c|²)^{1/2}(X^{.9+o(1)})^{1/2} = X^{.95+o(1)} < X^{.96}. For the small-d part I
  re-derived the cusp geometry: Im γz = X/(q²(1+v²)) ≥ X^{1−.4−.2} = X^{.4}, which gives exponential decay. The global bound
  X^{κ/2} handles |v| > X^{.1}. Correct.
* Assembly: Hölder gives Σ|c| ≥ (Σ|c|²)^{3/2}/(Σ|c|⁴)^{1/2} ≫ X^{1−ε}. (6) then gives each sign. Cauchy gives the count.
  (4): ET Thm 1.1 (checked in `sources/elsholtz-tao-1107.1010.pdf`: Σ_{n≤N} f_I, f_II ≍ N log³N, with Type I/II defined
  for all n by "n | x, coprime to y,z", resp. "n | y,z, coprime to x") shows that #{n: T(n) ≥ X^{δ−ε′}} ≤ X^{1−δ+ε′+o(1)}.
  So (4) fails on ≫ X^{1−ε}. Correct.
* Priority: unconditional ≫ X^{1−ε} sign changes are Lester–Radziwiłł Thm 2 (plus space, `data/z59/walds/lit_verify.md`
  item 11). The general-level, progression, squarefree version here is a routine adaptation. The note claims no novelty,
  and that is appropriate.

### §4 (fibre bound and constant branches), line-by-line hand check
* The **crux** is the gain from POINTWISE_TERNARY's n^{1/4} to n^{1/8}. Here is how it works:
  * real components have even degree, because the definite form has no real points at infinity; so there are no real
    lines and no real cubics;
  * non-real components have O(1) real points;
  * degree ≥ 4 gives B^{1/4+ε} with B = O(√n), i.e. n^{1/8+ε} (Pila (P), uniform in the curve);
  * degree 2 means a plane conic. Three integral points give a plane of height O(n). Completing the square gives
    U² + DV² = B of polynomial height, and #{U+V√−D of norm B} ≤ 6·#{ideals of norm B} ≪ n^ε.

  All correct and uniform in the branch coefficients. Toy sanity check: on x²+y²+z² = 2017 (144 points) the most points on
  one plane is 12, consistent with the n^ε conic count. A larger toy ran out of memory under ulimit and was not rerun.
* This exponent is exactly what is needed: s = j/2 + 1/4 against n^{j/2+1/8+o(1)}T(n), so δ < 1/8 works.
* Constant branches: the remainders being proportional is a Zariski-closed condition in n, so the ratio is rational in n.
  Integrality at infinitely many n forces polynomials. With D | M we get S(n) ≡ S(1) mod 1, and the reciprocal identity
  then holds identically. On the maximal positivity interval each x_i > n/4, so positivity reaches n=1, where
  4 = Σ1/x_i(1) ≤ 3 is impossible. Correct.
* Assembly: the surviving positive weight is ≤ #shells·#branches·n^{j/2+o(1)}·n^{1/8+ε}·6T(n). Correct.

## 2. Required fixes, by location
1. **§0 Result/Scope (must).** §0 describes only §2. The main theorem, the commit-message content and the focus of this
   review (§3 (3)/(4) and §4: no fixed-rational-decoder ternary one-sided charging on squarefree n ≡ 1 (M), even after
   cancellation) does not appear. Add it as a second Result line with its own Scope. Scope: squarefree inputs in one
   progression; fixed level; definite ternary shells; per-term size n^{j/2+o(1)}; fixed finite rational menu; M chosen
   after the menu.
2. **§0 Label (must).** "PROVED rel. Waldspurger …" lists only the §2 inputs. §§3–4 also use, unconditionally:
   * Rankin–Selberg/Eisenstein pole and Wiener–Ikehara;
   * Heath-Brown 1995 Thm 1;
   * the AFE;
   * Deligne and Shimura's T(ℓ²) relation;
   * Pila 1995 Thm A (via POINTWISE_TERNARY (P));
   * Elsholtz–Tao Thm 1.1;
   * Shimura 1973 Lemma 3.6 (twisting; cite it explicitly in §2 as well).

   "No GLN or GRH input" stays true.
3. **§4 Limit (must).** State explicitly that the barrier covers only *rational-function* decoders. Decoders using
   divisors, gcds or factorizations of polynomial values in v are not covered, and neither is any branch outputting an
   n-dependent solution independent of v (the trivial "ignore v" decoder, which gets around the theorem only because it
   is excluded by hypothesis). §1's own decoder is of divisor type (A | p+4eb²), so §4 says nothing against producing (1)
   from ternary data via divisor choices. At present "arbitrary n-dependent constants" appears only as a buried clause.
4. **§0 Triage (should).** §2 is not a barrier. It removes a hypothesis, upgrading WALDS Remark W3 from "needs (H2), else
   CONDITIONAL on (W-loc)" to PROVED for squarefree unit classes. This upgrade is quoted in `FRONTIER.md` lines 732–733 and
   `Z59_WALDS.md` §3.2/§6, so it should go through the export as an upgrade after review. Suggested triage:
   * §2: BARRIER-SCOPED/upgrade line merged into the FRONTIER WALDS entry, rewriting the "else CONDITIONAL on (W-loc)"
     sentence;
   * §§3–4: BARRIER-SCOPED, merged with the POINTWISE_TERNARY / SIGNED §5 line in FRONTIER §6 ("after cancellation:
     n^{1/8} rational fibres vs n^{1/4} cusp scale").

   STATUS delta: none (agree).
5. **Clarity (should).**
   * §1 reuses k (also the §2 weight) and d (also KIT's gcd).
   * F2 ("The 4 decoder does not give 8 at 241 or 131") is unclear: state what is predicted.
   * §4 "In particular a candidate intended for every large hard prime cannot avoid the nonzero-coefficient test" should
     say that it applies only if the candidate holds on all squarefree n ≡ 1 (M), not just on primes.

## 3. Not checked
* Waldspurger pp. 376–379 were not re-read; I relied on `Z59_WALDS.md` §2 and its source log, though see the (H2)
  robustness note.
* Not re-read either: IK Prop 14.20, Heath-Brown 1995, Pila 1995, the Rankin–Selberg details for half-integral weight on
  Γ₁ with mixed characters, and the unary-theta eigenvalue claim beyond the |ℓ+1| vs 2√ℓ comparison.
* Not checked:
  * the §1 ★ and II₁ misses at 409 and 3361;
  * F2 at 241 and 131;
  * the R(n) variant at the end of §4 (uBC ≪ X);
  * the claim that §4's regime is "exactly the regime left by SIGNED §§2–4 and CAT4 §7".
* No numerical replay of (3) or (5) (infeasible within the bounds), and no Lean.
