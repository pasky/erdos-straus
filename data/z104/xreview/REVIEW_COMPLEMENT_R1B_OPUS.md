# Opus hostile cross-lab supplement review: z104 COMPLEMENT R1b (dd7b62d53..f55a99f56)

Reviewer: Claude Opus (author Astra). Scope: the diff `git diff dd7b62d53 f55a99f56`, which covers the
`notes/z104/COMPLEMENT.md` §0 relabel, the §§3/6 edits, the new §7 (4K gap and scaling) and §8 (complementary split), and
`scripts/z104_complement_gap.py`. Dependency read: `notes/z96/CONV.md` §8, eq. (8.1). The §§1–6 base was reviewed in
`45c3bc9ae:data/z104/xreview/REVIEW_COMPLEMENT_OPUS.md`.

**Verdict.** §7 and §8 are mathematically correct as written. Three **scope corrections are required**:
- the §8 donor wording for L>1;
- the §7 "pays 5569" headline must not suggest anything beyond an ordinary Type II hit;
- the §8 forced-construction conclusion should state its exceptional-set scope.

The §0 edits applying my R1 suggestions (CERTIFIED for the §6 gap-four 5569 miss, H=gcd(m,n), and the B>0 qualifier) are
correctly worded. METHOD-CX triage is unchanged. Nothing approaches CLAIMED.

## 1. §7 audit (4K gap)

* **Identity.** With an−md = bm−nc = 1 and A = B+4K:
  4Kmn(Acd−Bab) = 16K²·md·nc − 4KB(md+nc) − 4KB, and (4Kmd−B)(4Knc−B) differs from it by B²+4KB = AB.
  Hence XY = 4Ep+1 with E = Kmn/(AB) = Kuv. p = 4Kcd − Bt, and B is odd because p is odd. ✓
* **Example.** B=1, K=2, m=2, n=9, a₀=1, d₀=4, c₀=1. p = 31+71h, and h=78 gives 5569. (a,b,c,d) = (157,5,1,706) and t=79.
  X = 11295/9 = 1255 and Y = 71, with XY = 16·5569+1. q = gcd(314,4) = 2, e=1, f=2, i=157, j=9.
  The triple is (1413, 1748666, 100242) ✓; the script asserts the identity. The divisor criterion is
  71i = 2p+9 ⇔ 71 | p+324, and 5893 = 71·83 ✓.
  The note itself says this is an ordinary Type II (e,f) = (1,2) hit. The m=K, n=A, c=1 non-generalization (K | 4K+2) ✓.
* **Scaling.** A common prime of K and H divides p = 4Kcd − BHg, which is impossible since (K,p)=1. So H ∈ {1,p} as in §6.
  The H=p case: 4Kc′d = Bg+1 and 4Ka′b = Ag+1. This gives m ≤ p(A+B+2)/(4K) and n ≤ (A+B+2)/(4K), so
  Kmn ≤ p(A+B+2)²/(16K) < ABp². The inequality (B+2K+1)² < 20KB(B+4K) holds for K≥2, B≥1. ✓
  (AB,K)=1 gives AB | mn. The forced allocation, F ≡ D and G ≡ C (mod 4), and rC−sD = K all check. ✓
  **Exact test:** Ku | r² and Kv | s² ⇔ E | x². This holds because F and G are units at K·u and K·v, and lcm(Ku,Kv) = Kuv.
  Example: r=2, s=0, u=2, v=1. ✓
* **Exhaustion bound.** c₀d₀ ≥ (T−1)/2 and B < T give p > (2K−1)T − 2K and T² ≥ AB ≥ 4K+1, so the loop over K is finite.
  The script's monotone `break` conditions are valid. The J/L unitary enumeration with m<n is complete for m,n ≥ 2, using
  the exchange (a,b,c,d) → (b,a,d,c). The m=1 line reduces to (★) with E = Kn/(AB) (re-derived), so it is excluded only
  at (★)-zeros. The note states this correctly ("no exclusion for m=1" at 3361).
* **Common-scaling moves.** Let Z = Xα/β with gcd(Z,X) split off. Z | kFGX together with (Y,FG)=1 gives α | k, and
  similarly β | k; also k | t. Conversely, take k = t: then δ₁ = tFGβ/α and δ₂ = tCDα/β are integral with product ABt².
  So "only by Xα/β, Yβ/α with α|gcd(Y,t), β|gcd(X,t)" is correct. The test 16E | (Z+1)² encodes Z ≡ 3 (mod 4) and
  E | x². ✓
* **Replay of the author script** (2.0 s, 35 MB). Reproduced exactly:
  - 5569: bases 792084, raw 13, one payment, the stated triple.
  - 577: raw 1, pay 0. 9601: raw 7, pay 0. 3361: raw 1, pay 0.
  - 409: raw 3, pay 2, triples (117,818,95706) and (105,5726,12270).

  **Not independently replayed.** My independent divisor engine for general K (E-filtered, including m=1) exceeded the
  90 s bound at all five targets and was not re-run, per instruction. The §7 counts therefore remain single-engine
  EVIDENCE, as the note says. Only the 5569 hit and the exhaustion algebra were checked by hand.

## 2. §8 audit (complementary split)

* **Identities.** 1/r + 1/s = 4/p + (r−s)²/(prs). 1/r − 1/(r+d) = 1/(r(r+d)/d), which is integral iff d | r². D = CS − w².
  The exact test for p ≡ 1 (mod 4) is: p ∤ xy, D | S, and S/D ≡ 3 (mod 4). (p | D would force p | xy.) ✓
  The scripts hard-code ≡3, which is correct for the hard classes. The first rounding y = ⌊px/(4x−p)⌋+1 follows from
  D ≤ S ≤ 2x < 4x−p. ✓
* **Independent replay at L=1** (different method; <1 s). I enumerated all Type I pairs via kS = D + 4y², so D | 4y², for
  y ∈ (p/4, 2p/3]. The donor test uses d | r² ⇔ d | x² and e | s² ⇔ e | y² with d+e = C, in both orientations.
  - Type I pair counts: 9, 11, 13, 17, 17 at 409, 577, 3361, 5569, 9601.
  - Donor hits: exactly the note's, namely 3361: (1975,1386,79,36); 5569: (3403,2166,41,171) and (3476,2093,632,13).
  - None at 409, 577 or 9601.

  So "the full two-donor rule misses 409, 577, 9601" is **confirmed by a second engine**. It could be CERTIFIED for these
  five inputs if wanted.
* **REQUIRED scope fix 1 (L>1 donors).** For L>1 the note keeps d | r² and e | s² and says "the donors now come from
  L/r + L/s". But L/r = 1/x + d/(rx). The donor fraction is a unit fraction iff d | rx (equivalently dL | r(r+d)), which
  is not the same as d | r². Two of the three table rows fail this:
  - 577 (L=5): rx/d = 1535.2 and sy/e = 7958.8, so neither donor is integral;
  - 9601 (L=7): the s-side is non-integral;
  - 409: both donors are integral.

  The ES triples themselves are fine (Type I). Either change the condition to d | rx and e | sy, or say that for L>1 the
  "donor" terms are rational bookkeeping only. Since the note itself shows every Type I pair lifts for unrestricted L,
  this does not change any conclusion. The "next sharp test" (e = L², d = Lu with u | Lr₀²) inherits the same wording.
* **Forced construction at large hard p** (PROVED relative to Burgess). Checked:
  - R is an odd prime ≥ 11, since 2, 3, 5 and 7 are residues at hard p, and R ≤ p^0.16 by Burgess (exponent 1/(4√e) ≈ 0.152).
  - The rule d ∈ {1,3} gives R ∤ p+d. This is needed: otherwise R | e identically, because e ≡ −(p+d) (mod R).
  - The C-progression steps are units at each excluded prime. Sieve main term p^{ε−o(1)}, error 2^ω = p^{o(1)}.
  - S − e = p+d, so (e,S)=1.
  - The z conditions are coprime: (2ed, L) = 1. They give d | x and e | y.
  - gcd(w,S) = R·gcd(z,L) = R, hence gcd(D,S) = gcd(xy,S) = R. D/R = CL − Rz² ≡ 8R − 3p ≡ 1 (mod 4).
  - D ≪ √p·R^{5/2}·p^{5ε/2}; the note's 7ε/2 is a harmless overestimate. This is o(p).
  - Both first roundings hold, as does (S−1)(S−1−p) − w² = D − 2S + p + 1 < 0.

  "Correct quadratic sign": I verified that D = R prime at payment forces (R/p) = −1. The argument: L ≡ 3 (mod 4),
  −Rz² ≡ 1 (mod L) and pL ≡ −1 (mod R), then reciprocity. ✓
  **Toy run** at three hard primes 8.4·10⁸, 8.4·10¹⁰ and 8.4·10¹² (sympy):
  - all forced properties assert true (gcd = R, D/R ≡ 1, D<S, first rounding, minimal S);
  - none of the three is paid (D/R ≫ 1), as expected.
  At 5569 the recipe fails (z < 0, because e·2 > √(CS)/R). This is consistent with "sufficiently large" only.
* **REQUIRED scope fix 2.** "(8.1) of CONV §8 also applies … cannot itself give all large primes" is true but understated.
  Take a = b = 1, r = D = R, m = 0, T = 1. Then 1+|h| ≪ √(Cp), and the product is ≪ p^{0.745}. By CONV (8.1) this
  construction can therefore pay at most O(X^{0.75+o(1)}) primes p ≤ X: a density-zero set, not merely "not all".
  State the exceptional-set scope explicitly, so the partial result is not read as "forced except for the last step at
  most primes".

## 3. §0 / headline wording (REQUIRED scope fix 3)

"The gap 8 pays 5569 forward" should add: "by an ordinary Type II (e,f) = (1,2) solution found by a forward search; this
is not a supply mechanism, and no gap-K route is shown to pay all hard primes". §7's body already says this; §0 should
not drop it. "Admits forced sign-compatible first roundings" should add "(at large p; paying at most O(X^{3/4+o(1)})
primes by CONV (8.1))".

## 4. Not checked / coverage

* §7 counts (792084 / 13 / 1, and 577, 9601, 3361, 409): single engine only. My independent run timed out at 90 s.
* No check of §7 at K with (K,p)>1 (excluded by K<p anyway).
* No literature check. CONV §8's proof of (8.1) was not re-audited; I checked only its applicability.
* The §8 "next test" is a proposal and was not audited beyond the identities x = r₀+u, y = p−r₀+L and e = L² | s².

Replays (all ≤60 s, `ulimit -v 1500000`; scripts in /tmp, not committed): the author script; an L=1 Type I/donor
engine; L-row donor integrality; and the forced-construction toy at three large hard primes.
