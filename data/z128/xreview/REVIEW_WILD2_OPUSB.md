# Hostile cross-lab review of z128 WILD2 (Opus, reviewer B)

Object: `notes/z128/WILD2.md` at 02114f708. This is the only file in `752b47eba..02114f708`; the lane added no scripts
and no data. Author: Astra. Reviewer: Opus (Claude), independent.

**Verdict: ACCEPT-WITH-FIXES. Triage NULL confirmed.** No CLAIMED proof. No major flaw. ES stays open, and the note says so.

The theorem in §1 is correct. I checked it line by line relative to the stated inputs, and the decisive input is Dirichlet
GRH. A toy replay of the exact algebra in §§3–4 passes. The note also correctly concludes that nothing is transferred to p.

There are two substantive points:
1. The "smaller prime donor" framing does no work. q<p and the leastness of p are never used.
2. The final "less redundant next test" is not new. It is already covered by `AMPLIFY_EXCEPTION.md` Thm 2.2 (slice
   isolation) together with B2.

The remaining fixes are wording and one small error in the recovery argument.

## 1. Line-by-line check

**§1 setup.** If r≡3 (4) is prime and r|p+1, put a=1, b=(p+1)/r, C=(r+1)/4. Then 4abC−a−b = b r−1 = p. ✓

The hypothesis p≡1 (8) makes x=(p+k)/4 an odd integer for k≡3 (8). ✓ All hard classes mod 840 (1, 121, 169, 289, 361,
529) are ≡1 (8), so "hard prime" in §0 is consistent with the §1 hypothesis.

**§2 level supply.**
* The letters satisfy A=L^(.0005+o(1)), and none divides p+1 by the ★ assumption. ✓
* The class k≡4A−p mod 8A² gives x≡A mod 2A². Hence each w‖x, k≡3 (8), and k≡−p≢0,1 mod w. The last step uses w∤p+1. ✓
* (k/p)=(p/k) holds by reciprocity, since p≡1 (4). ✓
* The weighted mass is IK/(2φ(8A²)φ(d))+O(√K L). This matches `notes/z120/EQUIVAR.md` §5 with a different modulus. Every
  twisted character carries the conductor-p factor (·/p), so it is nonprincipal. ✓
* The summed error is L^.02·L^1.05·L = L^2.07, against a main term L^(2.099−o(1)). ✓
* The sieve parameter is s=log(L^.02)/log(L^.005)=4. Then f(4)=e^γ log3/2≈0.98>0. ✓
* The count is ≫L^(2.1−.001−o(1)) ≥ L^2.098. ✓

**§3 lattice.**
* Deletion cost: the integer P−N has at most O(sB log log L/log L) prime factors in the dyad. The note's O_s(B) is an
  overestimate, which is harmless. ✓
* The letters are fixed before k is chosen, so the union bound over k is legitimate. ✓
* s=3000 gives n^s B^(s+1)=L^(2.0967+o(1)). s=4 gives L^(5·.415)=L^2.075. Both are o(L^2.098), and the survivor count
  L^2.098−o(L^2.098) ≥ L^2.097. ✓
* Pigeonhole: a proper subgroup has index >z, so its size is <L^2.095, while the box has ≥L^2.096 points. ✓
* Ω(|H|) < 2.1/.005 = 420. Each maximal subgroup contains w² for at most 2999 letters, so at most 420·2999 letters are
  deleted. ✓
* Minkowski II for the sup norm: vol([−1,1]^4)=16=2^4, so λ₁…λ₄ ≤ det = |H| < K. This gives λ₄ < L^(2.1−1.245) = L^.855. ✓
* Covering: nearest-integer rounding in a basis of four independent short vectors gives |·|∞ ≤ 2λ₄. Floor rounding would
  give 4λ₄; either fits inside T=L^.87 after translation. Translating the box keeps surjectivity, because the image is a
  coset of a full group. ✓

**§4 donor q.**
* CRT compatibility at w∈S: p≡−k mod w because w|x. ✓
* The class −k+4w^(2T+1) is a unit mod w^(2T+2). ✓
* v_w(x')=2T+1 on S. For w∈J∖S, w²≤4log²L≤D, so x'≡x mod w² and the valuation is 1. ✓
* 840 divides M, since S contains no prime ≤7. ✓
* log M=(1+o(1))D. The GRH-PNT main term exp((3−o(1))D) beats the error exp(2D)D². ✓
* q<2e^(4D)<p, because 4L^.9<L. ✓

**§4 item 3.**
* −p/(4G) is a square, because both −1 and p are nonsquares and G is a square. ✓
* Exactly one of ±r has r/W square, because −1 is a nonsquare. ✓
* Gu|x': G and W are coprime, so the exponent at w∈S is ≤1+2T. ✓
* x'≡p/4 mod k gives v≡−u, so k|u+v. ✓
* 1/x'+k/(qx')=4/q. ✓
* log u=O(T log log L)=o(D), so v>u. ✓
* The count (3^|J|+∏(2+(w/k)))/2 is multiplicative bookkeeping. ✓

**Error (minor).** The recovery step reads "W as the squarefree kernel of u". The radical of u also contains every w∈S∖W
with e_w>0. The correct statement is that W is the product of the primes dividing u to an **odd** power. Injectivity still
holds, so the count is unaffected.

**"Where the lift stops."** Keeping (k,G,u) works at p exactly when Gu|x. That happens iff all e_w=0, because v_w(x)=1 on
S. ✓

With e=0 the condition becomes k|p+4GW². Each p+4GW² has O(L/log L) prime factors in the dyad, and there are 3^n=L^(o(1))
pairs, so at most L^(1+o(1)) values of k qualify. ✓ The remark "k>F²" plays no role in this count; drop it or explain it.

This is exactly the "last exact payment test" endpoint of `notes/z127/BANK.md` §8 ("Neither the number of such starts …
forces a mark e=0"), restated for these donors.

**Classification and transports.** The Type I/II parametrisation (4abd=q+e or qe+1, ce=a+b) is Elsholtz–Tao's; the
sketch is correct. I re-derived the d|g steps. In Type I, q|4dab−1 because q∤c, since q∤y. The transports
4ab|p−q (type kept) and 4ab|pq−1 (type switched) are correct.

## 2. Substantive challenges

**C1. The donor framing is inert.**
* Item 3's solutions at q are **explicit constructions**. They are not supplied by "p least, so q is soluble".
* Nothing in §§1–4 uses q<p or any failure at p. The same theorem holds verbatim for a q above p (the toy replay below has
  q>p).
* So the note is a structured-solution existence result at auxiliary primes q≡p mod M′. It is not an induction step. The
  "escape" from `notes/z126/WILD3.md` §5 in §1 ("numbers … unbounded, unlike WILD3") is moot: WILD3 constrains how
  oracle-supplied smaller witnesses are used, and WILD2 queries no oracle.
* §0 Scope should say this plainly.

**C2. The proposed next test is the known endpoint.**
* For constructed q-solutions, any AMPLIFY transport is symmetric with the slice (a,b,c,e) fixed (`AMPLIFY_EXCEPTION.md`
  Thm 2.2(a)). A successful transport is therefore literally a solution at p with that slice, i.e. a direct construction at
  p. For item 3's solutions, 4ab=4uv/g² has size about q/G, so the transport condition is a divisor event on p−q or pq−1
  whose modulus is part of the solution: B2.
* For leastness-supplied solutions, a law conditioned on W(q) is the tautology of Thm 2.2(b). An input-only version is B2
  again.
* So "seek a donor solution with 4ab∤M but 4ab|pq−1" is not "less redundant". It is Thm 2.2/B2, and it should be labelled
  as such. The note currently cites AMPLIFY_EXCEPTION §2 only for the transport formulas, not for this endpoint.

**C3. "Four" is forced by this method, not optimal.**
* With s letters, deletion needs B^(s+1)<L^2.098, and then λ_s ≤ K/B^(s−1).
* For s=3 this gives λ₃ ≤ L^1.051 > L. Then log u > log p, and no q<p exists.
* The underlying cause is GRH's √K error, which forces K>L². With K=L^(2+ε), s=3 still gives L^(1+ε/2).
* A typical 3-letter lattice would allow exponents of about |H|^(1/3)≈L^.7, so three letters probably suffice for most k.
  The deletion argument cannot show it.
* Not an error. It would help to say it, so that "four" is not read as intrinsic.

**C4. Onset and the role of GRH (scope, not error).**
* J≥4 needs n>420·2999+4. That means log L ≳ 6.3·10^10, i.e. p > exp(exp(6.3·10^10)). "No numerical onset" is honest,
  but the onset is at a triple-exponential scale. Worth one clause.
* GRH is essential in §2: primes k≍(log p)^2.1 with (k/p)=−1 are far below the unconditional least-nonresidue range.
* In §4, GRH is only a convenience. Linnik/Xylouris (x≥Q^5) with the dyad at exp(6D) would still give q<p.

**C5. Labels and screens.**
* "PROVED rel. Dirichlet GRH" is accurate. The Lean parenthetical follows the campaign convention in
  `notes/z84/LIT_SCOUT.md` §2.
* F1–F4 are fine. For F1: at a square n, (k/n)=+1 kills the sign step, so the construction does not apply. For F2:
  (p+k)/8∉ℤ.
* Triage NULL is right. The only no-go content is the e=0 sparsity, which BANK §8 already has.

## 3. Required fixes, by location

1. §4, recovery sentence: replace "squarefree kernel of u" with "the product of primes dividing u to an odd power".
2. §0 Result and Scope: rewrite without jargon ("fund a root", "eligible pair", "matching small digits"). Suggested text:
   "explicit Type II solutions with e=k at auxiliary primes q≡p mod k·lcm(1..D) away from four letters; G·u is supported
   on primes of x and exceeds x's valuations only on S". Add: "the solutions at q are constructed, not obtained from
   leastness; q<p and failure at p are not used". State the hypothesis as "p≡1 (8) and p+1 free of primes ≡3 (4)".
3. §4, last paragraph: cite `AMPLIFY_EXCEPTION.md` Thm 2.2 (slice isolation) and B2 as the endpoint. Mark the "less
   redundant next test" as already covered there, or delete it.
4. §4: drop or justify "and k>F²".
5. Optional:
   * §3: say "nearest-integer rounding".
   * §1/§3: add one clause each on the onset scale (C4) and on four being forced by the method (C3).
   * Label: note that GRH is essential only in §2.

STATUS delta: none. WAVES: one NULL line, ending at B2 via `notes/z127/BANK.md` §8 (e=0) and `AMPLIFY_EXCEPTION.md` Thm 2.2
(transport).

## 4. Independent replay (scratch, not committed; run via uv with ulimit and timeout, each under 30 s)

**(a) Toy instance of §§3–4 with exact arithmetic.**
* Parameters: p=1000081 (≡1 mod 8, p+1=2·500041 with 500041≡1 mod 4), letters {3,7,11,19,23}, k=1018859 (≡3 mod 8,
  (p/k)=−1, (k−1)/2 prime, every w‖x).
* For each of the five four-letter subsets S I computed:
  * the minimal covering box T ∈ {33…38}, against |H|^(1/4)≈26.7;
  * a donor prime q by CRT (modulus k·lcm(1..600) with S lowered, plus the w^(2T+2) conditions; q has 1.7–2.0k bits).
* Checks, all passing for every S:
  * q≡p mod 840 and mod k;
  * v_w(x')=2T+1 on S and 1 on J∖S;
  * for every (G,W): Gu|x', v>u, k|u+v, and the triple sums exactly to 4/q;
  * distinct unordered triples = pairs = the formula's value = 162;
  * "Gu|x ⟺ all e_w=0".
* No pair had e=0 (consistent with sparsity).
* This toy deviates from the note in four ways: there is no mod-8A² imposition (I checked w‖x directly), (k−1)/2 is prime
  rather than merely rough, q>p, and there is no Minkowski step (I used a direct minimal box).

**(b) Classification and transports.**
* I enumerated all 444 solutions of 4/q for primes q<120. Each one fits Type I or Type II with positive integers in ET
  letters.
* For every prime p′<4000 I applied the transports 4ab|p′−q and 4ab|p′q−1. All 44160 constructed triples sum to 4/p′.

**Not checked:**
* the GRH explicit-formula constants and the imprimitive-character bookkeeping beyond order of magnitude;
* the linear-sieve remainder form beyond the standard statement;
* the contents of `notes/z120/SYNTHETIC.md` §5 beyond its heading;
* priority;
* the asymptotic regime, which is not numerically testable at this onset.
