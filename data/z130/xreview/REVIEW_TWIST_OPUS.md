# Hostile cross-lab review of z130 TWIST (`notes/z130/TWIST.md` at `95967d104`)

Reviewer: Opus 5.5 side-agent z130-rtwist (Claude), reviewing Astra-authored work. Inputs read: TWIST at `95967d104`;
BIT, SIGN, CHARGE at `17a4f6ec8`; HEIR at `bdaa9c043`. The commit range `17a4f6ec8..95967d104` adds only the note
(no scripts or data to audit).

**Verdict: ACCEPT-WITH-FIXES.** Triage NULL for STATUS agreed; STATUS delta none agreed. No CLAIMED proof, no major flaw.

## 1. Coverage

* §§1–3: checked line by line by hand, including every exponent, the quantifiers, and the interface with BIT §§1–2,
  SIGN §§1,4 and CHARGE §3.
* §4: checked at sketch level against HEIR §§2–3 (bank sizes, GRH moduli, M₁ size, coprimality, lock sizes).
* Toy replay (scratch `mktemp -d`, script not committed; sympy, p∈[10¹³,10¹⁵] in the six Mordell classes,
  b=2310·m, s≤5, letters {2,3,5,7,11}, 700 trials, 46 s):
  * 1,712 instances of the §3 final algebra: k integral, k≡3 mod 4, 0<k<p, x=bsV, nV=p+dc², (V,c)=1,
    (u,x/g)=d, credit exactly bs, debt c. No failures.
  * 316 instances of the converse: χ(n)=+1 ⇒ no G|bs with −pG a square at every prime of n. No failures.
  * 16 brute-force unrestricted minima (both types, all G|x, d, h<c) at exhibited levels with c<800. The exhibited c was
    the minimum each time. These toys are **outside** the CHARGE lock range, so this is a sanity check only.
* **Not checked:** the external analytic inputs (Dirichlet GRH and the prime-character bounds); BIT's rank deletion and
  pooled-lock supply (taken from its reviews A–C); HEIR's own correctness beyond the points TWIST §4 uses (HEIR is
  unreviewed); asymptotic constants numerically; onset; priority.

## 2. The original-Ω claim and its order of supply: correct

Ω is BIT's set, unchanged. TWIST uses only B|b (so g|b, every M≤L^.0001 divides lcm(1..A), and n≡−1 mod every prime
≤A), the exclusions at P, the scale X, and the CRT classes. All three TWIST deletions (BIT's rank deletion, the
F-existence deletion and the ω bound) are measured against **all of Ω** and come after BIT §2's pooled supply. They are
o(|Ω|/w), so ≫|Ω|/w BIT arrivals survive. This is unlike HEIR §4, which re-prescribes the stage class mod M₁ before
supply. The claim "we do not thin Ω" is accurate.

## 3. Exception and sampling estimates (§2): correct

* **The CRT probability is `1/d+O(PB/X)` (an absolute error).** For d coprime to 4sPB there is one class mod d per class
  mod PB, and the count per class is X/(PBd)+O(1). ✓
* **μ.** ∑ 1/l over (L², exp(L^.06)] is .06w−log w−log 2+o(1) = (.06+o(1))w. ✓ The primes of P are both negligible
  (J/L²⁰) and impossible anyway (1+64ps² exclusion).
* **Bonferroni.** 2^(−Z)=Pr(no retained prime divides n) under independent retention with probability ½. Even-order
  truncation is therefore an upper bound. ✓
* **Truncation error.** There are p^{o(1)} terms (exp(10w·L^.06)), so the CRT error is p^{−.045+o(1)}. The tail is at
  most (μ/2)^r/r! ≈ (.008)^{10w}, negligible against L^{−.03}. ✓
* **Pr(Z<j₀).** 2^{j₀}·exp(−μ/2) = L^{−.03+.0208} = L^{−.0092+o(1)}. ✓
* **Union over s.** Over s≤L^.0001 this gives L^{−.0091} = o(1/w). ✓
* **Square loss.** ∑_{l>L²}1/l² plus p^{−.045+o(1)}. ✓
* **ω(n).** No prime ≤A divides n, and none of s, P or B does. There are ≤6 primes above p^.01. The expected count in
  (A,p^.01] is w−log w+O(1)=O(w). Markov at L^.3 and a union over s give o(1/w). ✓
* **Simultaneous scopes.** Per b, the deletions are simultaneous in s≤L^.0001 (and rank in s≤S). For each favorable s and
  each (M,v) the existence is deterministic. The good-g set depends on M; the note correctly says "for each requested M
  separately", and the theorem's quantifier "for each M and v" matches. No single g is claimed for all M at once. ✓

## 4. Mixing and the lift (§3): correct

* **Conditioning cost.** The required sign vector of −p at the primes of n lies in the valuation-weighted hyperplane,
  because (−p/n)=−χ(n)=1. By BIT rank the fibre has size exactly 2^{R−ω+1}. The inverse probability is therefore
  2^{ω−1}, which is ≤2^ω as stated. ✓
* **Unit letters.** All letters r≤A are units mod F·rad(n), since n≡−1 mod B and the primes of F exceed L²>A. So |z|=1. ✓
* **The inequality.** |(1+z)/2|² = 1−(1−Re z)/2. Also 1−cos2θ = 4cos²(θ/2)(1−cosθ) ≤ 4(1−cosθ). Together these give
  |(1+z)/2| ≤ exp(−(1−Re z²)/16). The twist λ drops out because λ²=1. ✓
* **GRH sum.** The bound is √A·log²(AF) ≈ L^{.5}·(.03wL^{.06})² = L^{.62+o(1)} = o(A). ✓
* **Fourier.** Quadratic and trivial ψ have exact coefficients ∏ε_l, which match the coset. Characters with ψ²
  nonprincipal vanish on the coset. TV ≤ φ(F)·2^ω·e^{−(.0625−o(1))R} ≤ e^{−.05R}, using log F + ω = o(R). Here
  R≈L/(4·10⁷w²) and log F≈.03wL^.06. ✓
* **CRT cosine formula.** The phase is (±u_l−v)(Mn/l)^{−1}/l, so the ± average gives |cos|. ✓
* **Uniform coset law.** It makes −4pg uniform on the squares at each l|F, independently across l. Also j≤L^.0006<L²<l,
  so no l divides j. The mean is ≤2^{−j₀/2}+e^{−.05R}.
* **Markov and union.** Markov at e^{−.1j₀} plus a union over j≤e^{.02j₀} leaves a 1−o(1) fraction of good g. The
  Erdős–Turán discrepancy is O(L^{−.0006}), against a normalized length ≥ L^{−.0003}/8. ✓
* **The interval** lies inside [0,n), since 2Y<4X≤n. ✓
* **Distinct g give distinct c** (g≤e^{(1+o(1))A}<n), so the count is 2^{R−ω} ≥ e^{.5R}. ✓
* **Lift algebra** (replayed): 4gd=4bs≡1 mod n, so the condition is c²≡−4pg mod n. Also x=bsV and (u,x/g)=d. ✓
* **Lock.** gu² ≤ p^{.15+o(1)}, and k ≥ p/n ≥ p^{.95−o(1)}. The CHARGE (2) left sides are ≤p^{.6+o(1)} (the note's .7 is
  a safe overestimate). Also U∤x/g, since c>1 and (c,V)=1. ✓
* **Converse** via SIGN §4 (3⇒1). ✓

## 5. §4 (repeat): plausible but sketch-level, and its scope is understated

* **The original HEIR bank is not reachable.** Its log M₁=O(L^.8 w⁴) is far above L^.0001. Only the **rescaled** bank
  (L′=w) enters.
* **Rescaled HEIR checks.**
  * N₁≈w^.8(log w)³ = o(w) = o(L′).
  * The GRH modulus exp(.02N₁) is fine at Y=w⁴⁰.
  * log M₁=O(w^.8(log w)⁴) ≤ .0001w eventually.
  * All bank primes are ≤A, so M₁|B and (M₁,n)=1.
  * The sizes stay p^{.05+o(1)}.

  So the entry is valid relative to HEIR.
* **What the rescaled HEIR buys.** It has R′=⌊.04 log₃p/log₄p⌋ rounds, S′=(log₃p)² multipliers, and per-round gains
  exp(.001J′_i) with J′₁≈(log₂p)^.8. The note writes only "the stated number of further drops". The reader should see
  that this is a triple-log number of conditional rounds.
* **HEIR is unreviewed** (`Review: none` at `bdaa9c043`), yet the §0 label lists it as a plain PROVED input.

## 6. Required fixes (by location)

1. **§0 Label.** Split it:
   * §§1–3 PROVED relative to the stated inputs.
   * §4 PROVED relative to the **unreviewed** HEIR §§2–3 under rescaling, at sketch level. Its bank-scale replacements are
     not written out.

   Also add the elementary inputs: Bonferroni, Markov, Fourier inversion, and reciprocity via SIGN §4.
2. **§0 Result/Scope and §4.** State explicitly:
   * that only a rescaled HEIR (bank parameter log log p) can be entered, not the original;
   * the number of conditional rounds ⌊.04 log₃p/log₄p⌋ and their gains.

   Replace "the stated number of further drops" with these.
3. **§0 Result.** Add "at all but o(|Ω|/w) b∈Ω, hence at ≫|Ω|/w BIT arrivals". The current sentence reads as if it holds
   at every arrival; the Scope line says otherwise.
4. **§1 after the Theorem.** Note the trade-off. The TWIST debt c≈X·L^{−.0001} gives a drop of only a factor ≍L^{.0001}.
   That is far weaker than BIT's own guarantee 4bs/(A+1) at the same label. Class control is bought with drop size.
5. **§1/§0.** Add BIT-style numerical vacuity: j₀≥1 needs log log p≥34, and Y<X/2 needs log log p>6,931.
6. **§3 (minor).** Write the conditioning cost as exactly 2^{ω(n)−1} (hyperplane codimension one) and the good-g count
   as 2^{R−ω(n)}. Optionally lower the lock bound to p^{.6+o(1)}.
7. **§0 Review.** Record this review.

No change is needed to the F1–F4 screens: they are accurate. The gap paragraph (the first sign, the two-shift correlation,
staying far above debt 1) is honest and correctly scoped. BIT §3's correlation test does apply with M=L^.0001
multipliers, since M/log L→∞.
