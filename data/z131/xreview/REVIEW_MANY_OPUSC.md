# Hostile review C of z131 MANY at `24920c116` (Opus, cross-lab on Astra work)

Reviewed: `git show 24920c116:notes/z131/MANY.md`, the only lane file in commit `24920c116`. No scripts or data
belong to this note. Antecedents were read at the cited commits: COVER §§1–3, CHARGE §3 and CORREL §3 at `24920c116`;
WIDE at `643c46606`, all of it; INTERSECT §§1–3 at `23d29bcd8`, which is the source of (H).

**Verdict: ACCEPT-WITH-FIXES.** Triage **NULL** (partial-transfer input) agreed. STATUS delta: none. No CLAIMED proof,
and no major flaw found. The label CONDITIONAL on (H) is honest. Every deduction I checked from (H) and the inherited
inputs goes through. The fixes concern pinning (H), the citation trail, one sieve constant and §0 wording.

## 1. What MANY claims, restated

At a fixed large prime p ≡ 1 (4), take a progression b ≡ v mod B with a planted bank D of d ≈ .002w/log w primes. Take
multipliers s ~ z = 2^{w−d/3} ≈ L^{.69} and corrections g | D, so there are 2^d of them. For an arbitrary Boolean test Φ
on the 𝓜*-primes of F = b²+4pg₀ and of b, one has ℙ(Φ ∧ failure) ≤ π·2^{−2d/3+o(d)} + O(L^{−20}). Here success means:

* there are 2^{2d/3−o(d)} distinct s with some g such that n_s = 4bs−1 is all-split for −pg;
* n_s has an exact 𝓜* profile of w−o(d) primes;
* the roots of c² ≡ −4pg (mod n_s) are 2^{−w+d/6}-dense;
* this yields a Type II lift of credit bs with unrestricted minimum debt c ∈ (X/4, X/2).

The mechanism is as follows. A single g gives an expected count z·m_g ≈ 2^{−d/3}, below one. Summing over the 2^d
planted g gives z·m = 2^{2d/3+o(d)}. The diagonal costs only z·m and not z·m·2^d, because m_{gg′} ≈ 2^{−2w}.

## 2. Line-by-line checks (by hand)

**Parameters.**
* D ≤ (2w³)^d = L^{.006+o(1)} ≤ L^{.007}. ✓
* z·m. From log m_g = −w log 2 − (1−log 2)w^{.98} + O(w^{.3} + w^{.1} log w), I get z·m = 2^{w−d/3}·2^d·m_g = 2^{2d/3+o(d)}. This
  needs w^{.98} = o(d) = o(w/log w), which holds asymptotically (see §4 for the onset). ✓
* The 𝓜* count. Nj ≥ (1−η)w − N = w − w^{.98} − w^{.1} = w − o(d). ✓
* Q-pair counts are at most 10, since n_s ≤ X^{1.001} has at most five Q-primes. ✓

**(5), the means.**
* No-hit mass on (z, Z₀]: log log Z₀ − log log z = w − 3 log w + O(1). ✓
* Per block, with j = ⌊hw⌋ and split mass hw/2 (hw/4 for two characters), Stirling gives hw(1−log 2), respectively
  hw(1−2 log 2), up to O(log w).
* Total for m_g: −w + (1−η)w(1−log 2) = −w log 2 − ηw(1−log 2). ✓
* Total for m_{gg′}: −2w log 2 − (1−2 log 2)w^{.98}. ✓
* Note: λ_g λ_{g′} = (g″/·), with g″ = gg′/(g,g′)² ≠ 1. This character is **unramified at p**, of conductor ≤ 4D. Its
  nonprincipality, which the note states, is what is needed. The GRH or Siegel–Walfisz tail from L^C is negligible. ✓
* All K = w^{.3} bands lie inside the first 𝓜* block, since (log log r)/w ≈ w^{−.3} < h ≈ w^{−.1}. That block loses mass
  O(K + log Cw). This is within the stated O(K + log w + N). ✓

**(2), the profile bound.** This is a Poisson large-deviation bound per block. The mass-error propagation
∑|ε_i|(1+t_i) ≤ (N + 100/h)·O(log w + K) = O(w^{.4}) = o(d) checks out. ✓ (Informational only; it is not used in the
proof.)

**§2, (H) ⇒ (3).**
* Identities: u·n_s + u − s = s·n_u, and mk ≡ u(4sv−1) mod 4suB. The congruence forces u | m because k > Z₀ > u is prime. ✓
* The R−1 expansion R−1 = Σ_k λ_g(k)·C_g(n_s/k): each nonempty subset S gets total share |S|·(1/|S|). ✓ The square
  bound a·Σ_j binom(a,j)/(1+j) ≤ 2^{1+a}. ✓
* Band-uniqueness on the u side via s | h′ and no band prime in h′/s. ✓
* Q-pair bookkeeping when k ∈ Q. ✓
* Size ranges: M ≥ uX^{.18}/2 and N′ ≥ Z₀/2 ≥ x^{1/(2w²)}. ✓
* Losses against the saving: L^{12}·L^{10}·suB ≪ L^{200−40}. ✓
* (H) versus INTERSECT (1) at `23d29bcd8`:
  * |ν| = |u−s| ≤ z ≤ L. ✓
  * Class modulus 4suB ≤ L^{1.42} ≤ L^{10}. ✓
  * g ≤ L^{.007}. ✓
  * x ≍ Xsu ∈ [p^{.049}, p^{.051}]. ✓
  * The bands (K = ⌈w^{.3}⌉, w₁ = e^{w^{.7}}, spacing 16) are identical. ✓
  * The 𝓜* upper end exp(L^{1−η}) = exp(L/e^{w^{.98}}) at η = w^{−.02} is exactly INTERSECT's 𝓛 endpoint. ✓
  * There are three marks per prime: C = −u from b ≡ 0, and two F-roots C = 4sub − u. C ≡ 0 or C + ν ≡ 0 happens
    exactly at the primes dividing 1+64pg₀s² or 1+64pg₀u², which matches the stated exclusion. ✓
  * The extra character (g/k) is constant on classes mod 4g | 4suB. ✓
  * **The lower end does not match:** INTERSECT's 𝓛 starts at L^{10⁹}, while MANY allows "C ≥ 1000" (fix 1).

**§3, transfer and (6)–(8).**
* Disjointness of the b, F and n_s classes off 1+64pg₀s². ✓ The total-variation cost Σ_{𝓜*} r^{−2} + O(L)·L^{−C}
  is absolute, so it correctly lands in the absolute remainder rather than relative to π. ✓
* Off the diagonal, n_s and n_u share no prime r > z. The relative ratio is 1+O(1/z) from the no-hit primes below L^C, and
  1+O(1/r) at the w selected primes ≥ L^C. ✓ Hence the second term π·z·m² in (6). ✓
* The diagonal across g ≠ g′ is 4^d·m_{gg′} ≪ m. ✓
* Inversion tail with t = ⌈w^{1.5}⌉: exponent t(log 3 + log(360e) − .125 log w + …) → −∞ faster than −100w. ✓
* CRT modulus Z₀^t·X^{.76}·B = X^{.76+o(1)}. ✓
* The choice e = the ⌊a/20⌋ smallest large primes (product ≤ n^{1/20} ≤ X^{.06}) gives 2^{qa} ≤ 2^{19q}·2^{20qω(e)}. ✓
* The divisor-weight log cost is 2^{20q+1} log w. At q = .04 log w this is ≈ w^{.555} log w = o(d). ✓
* (7): e is supported in (Z₀, X^{.06}] and is disjoint from the 𝓜* primes (exp(L^{1−η}) ≪ Z₀) and the small tests. ✓
* (8), the diagonal: |E| ≤ W·2^{a_s}, then (7) at q = 2, giving 2^d·m_g + 4^d·m_{gg′}. ✓

**§4, distinct multipliers.**
* Chebyshev at level c·zm/log z, with Φ-restricted second moments, gives π·log²z·w^{O(1)}/(zm) = π·2^{−2d/3+o(d)}. ✓
* Discarding a second g costs π·z·4^d·2^{−2w+o(d)}. ✓
* Markov at a_s > 3d/q costs π·2^{−7d/3+o(d)}. ✓
* Each surviving weight is T ≤ 2^{75d/log w + O(1)} = 2^{o(d)}. ✓
* The sieve and bounded-differences step: Σc_r² = O(z^{2−δ}). ✓ The period e^{(1+o(1))z} = X^{o(1)}. ✓
  **But** the sieve constant δ needs fixing (fix 3).
* Reciprocity: for odd g_i | b, (g_i/n_s) = (n_s/g_i)(−1)^{(g_i−1)/2} = 1 since n_s ≡ −1 (g_i) and n_s ≡ 3 (4). Hence
  1 = (−pg/n_s) = −(n_s/p). ✓

**§5, spacing with vanishing slack.**
* Phase 1:
  * Successes needed: log(4/λ)/log(2−ξ) ≈ w − d/6 + d/(200·2 log 2) + 2 ≈ w − .163d ≤ w − d/8. ✓
  * Failure bound: (u + O(2^{m′}/r))/ξ ≤ δ/ξ = 5·10⁴·w^{−.1} log w. ✓
* Phase 2: the near-period argument re-derived; mean of d(y) = u(1−u) against the k-fold sumset. Failure ≤ 1/k. kε = δ/4.
  Successes needed: O(w^{.2}) = o(d). ✓
* Phase 3:
  * The Markov bound gives √v + O(2^{m′}/(r√v)) ≤ 2√δ for v ≥ λ/4. ✓
  * The squaring recursion v → v^{3/2} needs O(log w) steps. ✓
  * The closing claim holds: an empty open λ-arc leaves at least 3λ/4 uncovered. ✓
* Failure count: failure needs at least l = ⌊d/20⌋ failed steps, since (w − o(d)) − d/20 > w − d/8 + o(d). ✓
  Then binom(m′,l)·w^{−.04l} = exp(−Ω(d log w)), with log(m′/l) = log(10⁴ log w). ✓
* Transfer:
  * The second digit makes n_s/r mod r uniform on nonzero residues, and Φ depends only on b mod r. ✓
  * The COVER §2 shift formula [2z_r(n_s/r)^{−1}]_r/r holds; the other primes give a translate. ✓
  * Moduli r² over t positions: exp(2tL^{1−η}) = X^{o(1)}. ✓
  * The lists' mass is 2^{−(1−η)w+o(d)} = 2^{−w+o(d)}. ✓
  * Summed over the z·2^d pairs, the result is beaten by exp(−Ω(d log w)). ✓

**§5, the exit (the exact transfer).**
* With A = bs, U = (A/g)c and 16A² ≡ 1 (mod n_s): p + 4gU² ≡ p − 16A²p ≡ 0. ✓
* k ≡ 3 (4) and 0 < k < p. ✓
* p + k = 4A(p + (A/g)c²)/n_s, so x = AV. ✓
* (V, c) | p, and c < p, so (V, c) = 1. ✓
* (U, x/g) = A/g, so credit is A and debt is c > 1. ✓
* CHARGE §3 (2) at exponent level:
  * 4R = 4A²c²/g ≤ p^{.2+o(1)}. ✓
  * 16x²W²/k² ≤ p^{.2+o(1)}. ✓
  * 64x²R²W⁴/k² ≤ p^{.7+o(1)}. ✓
  * 4R²W² ≤ p^{.5+o(1)}. ✓
  * All of these are below k ≥ p^{.95−o(1)}. ✓
* The arc fits in (X/4, X/2): n_s·λ ≤ 8X·2^{−d/6}, and 1/(32z) ≥ λ for d > 30. ✓

## 3. Replays

All replays ran in `mktemp -d` scratch (`/tmp/many_rev_exiZ`), under `ulimit -v 2000000`, with `timeout 90`, as a single
`uv` process each. Results:

* **Exit identities and reciprocity.** I took 40 primes p ≡ 1 (4) near 10⁷ and drew 2,400 tuples (g ⊆ {3,5,7,11,13},
  g | b, s ≤ 30).
  * (g/n_s) = 1 held in all 2,400.
  * 706 tuples were all-split for −pg. In every one, (n_s/p) = −1.
  * For 2,219 roots c > 1, every identity of the exit paragraph held: integrality, k ≡ 3 (4), x = AV, (V,c) = 1 and
    (U, x/g) = A/g. Zero failures.
* **The R−1 expansion.** The identity held exactly on 300 random ±1 sign sets of size ≤ 7. The square bound held for
  a < 30. ✓
* **Subset-inversion truncation.** The bound |f(A) − Σ_{|S|<t} g(S)| ≤ (1+3^t)·binom(|A|,t), together with
  |g(S)| ≤ 2^{|S|}, held in 11,060 random Boolean cases (n ≤ 8) with zero violations. The grouping bound
  binom(H′,t) ≤ Σ_{i≥t/4} 15^i·binom(V,i) held exhaustively for V ≤ 14 and H′ ≤ 4V. ✓
* **A toy for the spacing lemma.** I used m′ subset sums of uniform nonzero shifts on primes near 2^{40} and asked
  whether every open arc of length 2^{−m′+slack} is hit.
  * At m′ = 12, the hit fractions were 0, .62, .98 and 1 for slack 2, 3, 4 and 5 bits.
  * At m′ = 16, they were 0, .02, .98 and 1.
  * This is consistent with an O(1)-bit threshold, so slack d/6 → ∞ is ample. It is a qualitative sanity check, not
    an asymptotic test.
* **Where the o(d) comparisons start to hold.** I evaluated them numerically, with log w as the variable:
  * (1−log 2)w^{.98}/d < 1 only from log w ≈ 600.
  * w^{.98} ≤ .075d (needed for the l = d/20 failure margin) only from log w ≳ 750.
  * The spacing exponent beats (2/3) log 2 only from log w ≳ 650–700.
  * So the onset is at log w ≳ 750, i.e. p ≥ exp exp exp(750). This is consistent with "Ineffective", but it is worth
    stating.

## 4. Critique and debate

1. **(H) is INTERSECT (1) almost verbatim, but the note never says so.** The note says "the INTERSECT weighted
   determinant input". INTERSECT.md is not in the tree at `24920c116`; it lives on the sibling commit `23d29bcd8`
   and is unreviewed. A reader cannot audit the match. MANY is right to keep (H) as a hypothesis rather than relabel
   it "rel. INTERSECT". INTERSECT is itself only PROVED relative to Hughes's proof *internals*, with no review yet.
2. **The value of C.** INTERSECT gives (1) only for marks on primes ≥ L^{10⁹}. MANY's "C ≥ 1000 (intended 10⁹)" claims
   more than its source. All of MANY's L^{1−C} losses work at C = 10⁹, so nothing is lost by fixing C = 10⁹, or C ≥ 10⁹.
3. **Strength of the conclusion.**
   * 2^{−2d/3} = exp(−Θ(log₂p/log₃p)). This is L^{−o(1)}, weaker than any fixed log-power saving.
   * The absolute O(L^{−20}) dominates whenever π < L^{−20}. The note says this correctly ("For charging an arbitrary
     large weight…").
   * The exit debt c ≍ X is a constant-factor reduction below b. Even full use of the arc density gives only
     c ≈ X·2^{−d/6}, i.e. a p^{−o(1)} reduction.
   * So NULL is the right triage. "Strict whole-debt exit" in §0 should not be read as a drop at a locked incoming level:
     b is an arbitrary progression element here.
4. **Uniformity in s of the model law.** The note uses this without comment. It holds because every M/Φ prime exceeds
   z ≥ s and B's primes lie below z. Fine.
5. **No gap found** in the diagonal-versus-family accounting. This is the novel point and it is correct: the m_{gg′}
   diagonal is 2^{−2w+o(d)}, so the family of 2^d corrections is not paid for twice.

## 5. Required fixes (by location)

1. **§0 Label and §2 (H).**
   * Cite INTERSECT (1) at `23d29bcd8` (path `notes/z131/INTERSECT.md`, Review: none) as the intended source.
   * State the parameter match explicitly: 𝓛 = 𝓜* at η = w^{−.02}, three marks per prime, |ν| ≤ L, d ≤ L^{10},
     g ≤ L^{10}.
   * Replace "C ≥ 1000 (intended 10⁹)" by C = 10⁹ (or C ≥ 10⁹). As written, (H) at C = 1000 is not supplied by INTERSECT.
2. **§0 and §§2–4: references to WIDE.** WIDE.md is absent from this tree. Give `643c46606` at each pointer to WIDE
   §§3, 7, 8.2 and 8.3, or say these structures are re-derived here. WIDE is Review: none.
3. **§4, the sieve.** "δ sufficiently small" conflicts with "(all exceed B)", which needs z^δ ≥ B ≥ (primes of B). That
   requires δ ≥ .0145, given B ≤ L^{.01} and z ≈ L^{.69}. The lower fundamental lemma needs (1/2)/δ > 2. Fix δ, e.g.
   δ = 1/50, or treat fixed digits at primes of B above z^δ explicitly.
4. **§0 Result.**
   * Say "c < b (c < X/2 < b); no incoming minimum at b is asserted" in place of the bare "strict whole-debt exit".
   * Quantify the saving: 2^{−2d/3+o(d)} = exp(−Θ(log₂p/log₃p)).
   * Note that the o(d) comparisons (w^{.98} versus d, the phase-1 bound δ/ξ ≈ 5·10⁴·w^{−.1} log w, and the spacing
     exponent) only hold for log w ≳ 700.
5. **§5 (minor).** Spell out the phase-1 failure bound δ/ξ = 100w^{.9}/d ≤ w^{−.04}, so that "eventually" is checkable.

Optional: in §2 the q = 12 truncation via Cauchy really needs (4) at q ≈ 22. This is harmless, since (4) holds for every
fixed q.

## 6. What I checked and what I did not

**Checked by hand:** §§0–5 line by line, as in §2 above. This includes:
* the COVER-variant growth argument, with the near-period lemma re-derived;
* the transfer bookkeeping;
* the variance and diagonal accounting;
* the match of (H) to INTERSECT's statement;
* the exit against CHARGE §3 (2).

**Replayed:** the items in §3 above.

**Not checked:**
* the proof of INTERSECT, Hughes §§4–9 and WIDE §§2 and 7 (the analytic core of (H));
* the GRH prime-character inputs;
* CHARGE §3's proof, where I relied on its five prior reviews;
* the dimension-one fundamental lemma constants;
* any asymptotic-scale numerics;
* priority.
