# REVIEW_SEAM_OPUSB — independent hostile cross-lab review of z132 SEAM

Reviewer: Claude Opus (side agent z132-rseamb). Subject: Astra-authored `notes/z132/SEAM.md` at `0155ee4c2`. The diff
`471e59584..0155ee4c2` contains only this note: no scripts or data.

**Verdict: ACCEPT-WITH-FIXES.** All fixes concern form and precision. I found no gap in the mathematics at the level checked.
**Triage:** I agree with NULL (pointwise partial transfer). STATUS delta: none. There is no CLAIMED proof and no statement
about ES itself; the note's scope already allows a debt-one solution at the recipient.

## 1. Coverage
* **Checked by hand, line by line:**
  * The §1 statement against §§2–4.
  * All of §2: existence of q, t, B and P by GRH character projection, with explicit L-powers; the identity t·x_D=p(t+1)/4+D²;
    (D,x_D)=1; H≡P mod t from W≡B⁻¹; k_D≡3 mod 4; and the CHARGE §3 (2) hypotheses at g=1, root D.
  * The exponent bookkeeping of (4).
  * The §3.1 local densities and remainder sum.
  * All of §3.2: the sign transfer, the two U-ranges, (6) against (5), P|V, P∥x and the involution.
  * All of §4: the reciprocity, the rank-failure deletion, the choice G=Pb′, (8), and the representative-killing argument.
* **Toy replays** (sympy via `uv`, `ulimit -v 2000000`, each run under 35 s, in a `mktemp -d` scratch directory):
  * (a) 400 random levels with p≈10⁶ and one marker q. This covered 2,690 involution tests G↔x/G (I↔II). It also covered
    288 brute-force lift-existence vs unit-square tests (k<3000), 274 tests of (G/q)=−1 at lift-supporting G, and 246
    reciprocity tests (b/k)=(p/b) for b|x. Finally it ran 783 exact-credit constructions checking gcd(dh,x/G)=d and
    credit C.
  * (b) 12 CHARGE-type locks k_D=(p+4D²)/t, p≈10¹², D≤10. Here (2) was verified numerically, and the exact unrestricted
    minimum debt D was found by enumerating every G|x, every root mod k and every d|x/G.
  * (c) 281 planted SEAM-shaped levels k=4PB·m−p with p≈10¹¹, J=2 or 3 markers and one bank prime. For each P-free lift,
    G/(G,B) had all marker signs −1. At the 140 levels with no excluded small U, every lift had G and x/G ≥ min(P,A+1).
    There were 523 exact-credit lifts of shape G=P or PB, C=PBw.
* **Not checked:**
  * proofs of the external analytic inputs (GRH prime-character bound, second-derivative test, Erdős–Turán, Koksma, the
    lower fundamental lemma);
  * the CHARGE §3 lock proof (reviewed earlier; I checked only its hypotheses, plus toy b);
  * any numerical test at the asymptotic scale;
  * onset or effectivity;
  * priority.

## 2. Findings, line by line (verified unless flagged)

**§1 setup and theorem.**
* (x,k)=(x,4x−p,k)|(p,k)=1, so G is a unit mod k.
* k|T+4Gu² is equivalent to −TG being a unit square mod k: (2Gu)²≡−TG, and conversely any square root gives u. So "lift
  exists" is a unit test, as §3.2 asserts.

**§2 markers and launch.**
* *q:* the conditions q≡3 (4) and (q/p)=+1 have main log-weight L¹⁰⁰/4 against an error of O(L⁵²). There are many such q
  compared with J=⌈100w⌉.
* *t:* t≡3 (4) with (−p/t)=+1 means (p/t)=−1, which exists. At odd squares it fails, so the F1 line is correct.
* *B:* there are J+1 sign conditions, giving a main term L³⁰⁰/2^(J+1)=L^(230.7−o(1)) against an error of
  √(L³⁰⁰)·O(L²)=O(L¹⁵²). This holds.
* *Nonprincipality:* products of Legendre symbols at distinct odd primes are nonprincipal. (·/p) enters through
  reciprocity, since p≡1 (4).
* *(2):* the main term is R/(2^J(t−1)L) against an error O(√R L²); R^(1/2)=p^(.03+ρ). This holds.
* (D,(t+1)/4)=1 for D=P,H: P>t, the B-primes exceed L³⁰⁰>t, and W is p^c-rough. Since H≡P mod t, both satisfy
  4D²≡−p mod t.
* CHARGE §3 (2) with g=1, U=D, D_CHARGE=1, W=D>1: the first left side is p^o(1)D², and the second is
  64(x/k)²D⁸+4D⁶=p^o(1)D⁸. With H=PBW≤p^(.12+ρ+o(1)) this is ≤p^(.96+8ρ+o(1))=o(k_D). So part 1 holds, and the minimizer
  is in fact **unique** (D=1 case of CHARGE §3).

**§3 reciprocal arcs, (4).**
* *Phase exponent:* the phase is h(p+iK)/(4PBb(an+r)). With D∈[p^(.06−10ρ),p^(.06+5ρ)], a,b≤p^(3ρ) and h≤p^(200ρ), I get
  log F/log N ∈ [14.6666666653, 14.6666666733] (script arithmetic). This is well inside (14.66,14.68).
* *Choice of 13 differencings:* 12 differencings leave λ₂≈N^(.67)>1, and 14 give N^(−1.33)<N^(−1). Thirteen gives
  λ₂∈[N^(−.334),N^(−.320)], including the shifts ≤N^.001. Constant sign and the ratio ≤2¹⁶ across the interval hold, since
  f^(15) ∝ (an+r)^(−16). The second-derivative test gives normalized saving ≪N^(−.16), so the stated O(N^(−.14)) is safe.
* *Weyl–van der Corput:* the saving N^(−.001/8192)≤p^(−7.3·10⁻⁹) is far below p^(−100ρ)=p^(−10⁻¹⁰), and Erdős–Turán to
  M=p^(100ρ) closes. Koksma at each endpoint is correct.
* *Main term against errors:* the main term is ≥p^(.06−5ρ−o(1))/a, the discrepancy error ≤p^(.06−95ρ)/a and the harmonic
  error K/(PBbD). All are fine. Minor: the second error is K/(PBbD), not K/(PBD); this is harmless since b≥1.

**§3.1 sieve.**
* Local bad densities: 3/l−2/l² generic (V≡0 and V≡p/(4PBW) are distinct); 3/4 at 2 (k is automatically odd and ≡3 mod 4);
  2/l−1/l² at l|B (b∤k since k≡−p mod b); 2/t at t; 1/q at q (q²|k). All are correct and multiplicative, of dimension 3.
* Remainder: summing over e≤p^ρ and all class pairs gives ≤p^(3ρ+o(1))(Y p^(−100ρ)+K/(PBY))=p^(.06−97ρ)+p^(2ρ+o(1)). This
  is negligible against (5)=p^(.06−2ρ−o(1)).

**§3.2 exclusion.**
* (G/q)=−1 at every q for both types, because (−1/q)=−1 and (T/q)=+1; the toy confirms this.
* G/(G,B)|WV, using B squarefree and coprime to WV (WV is p^c-rough).
* (b/q)=+1 gives (U/q)=(G/q).
* *Lower range:* the count per dyad is ≤(D/Q+1)φ(Q)/2^J. The Z-rounding is absorbed because K/(PBUQ)≥p^(8ρ−o(1)) for
  U≤p^(.06−10ρ). This is implicit in "including rounding"; state it.
* *Upper range:* the error comparisons as stated hold.
* *(6) against (5):* the ratio is ≤2L¹²/L^(69.3). This holds.
* The O_c(1) multiplicity and the P|V deletion (P²>2K) hold.
* *Involution:* −pG ≡ −4xG = −(x/G)(2G)² and −G·(2x/G)² = −4x²/G ≡ −p(x/G), both correct. Hence (1), "x/G≥P" (A>2R), the
  √k p^ρ bound (R>√2·p^(.06+ρ)) and the V-coprime and "prime of V" consequences all hold.

**§4 rank and exact credits.**
* *Reciprocity:* (b/k)=(k/b)(−1)^((b−1)/2)=(p/b), using k≡3 (4) and k≡−p (b). With (b/Q)=1 this gives (b/n)=(p/b).
  Toy-confirmed.
* f<n holds also for non-squarefree n.
* s=min(f,n/f)∈(p^c,√(2K/Q)], with at most 2φ(B)/2^m classes mod B.
* *Loss against (7):* the ratio is ≤4t²L⁵/2^(m−J)≤L²¹/L^(138.6). The 1/P harmonic sum and the bounded P-multiplicity are
  correct, so (7)=K p^(−o(1)).
* G=Pb′ has the right Q-signs: (−1)(+1)(−1)(+1)=+1.
* *(8):* gcd(dh,d·x/C)=d·gcd(h,x/C). This is exact and toy-confirmed.
* *2^J representatives:* any two differ by jn with 0<|j|<Q. A prime ℓ|x/C has ℓ>p^c>Q and ℓ∤n, so it kills at most one
  representative. There are O_c(1) such ℓ, fewer than 2^J.
* The drop H/h > p^(.12+ρ)/(2p^(.12)) holds.

**Comparisons.**
* CHARGE §2: the recipient there is ≈p^(.07−ρ) (smaller), with exact credit PW and no guard on all credits. Accurate.
* RANK §§1–3: k=p^(6/19+o(1)) is larger, and its uniqueness is among credits coprime to V. Accurate.
* JOIN §2 (planted F) and DILATE §1: accurate.
* SEAM correctly does not claim RANK-type uniqueness.

## 3. Critique and challenges

1. **Why √k matters is not stated.** The trivial way to force every lift-supporting G and x/G above Θ is to make x
   Θ-rough, while G=1 Type II fails whenever (x/p)=+1, since Jacobi (−p/k)=−(x/p). This needs x free of primes below
   Θ=√k p^ρ on an interval of length ≍k. That is just past the linear sieve's s=2 limit, the parity barrier. SEAM
   replaces roughness by marker signs on small divisors. This is the real content, and the note should say so in one
   sentence. It also makes the title honest: the bound beats the trivial sieve threshold by p^ρ only.
2. **The P-forcing window is tiny.** "Below a larger cutoff, every credit contains P" concerns credits in [P,A], and
   A/P<p^(2ρ). Outside credits coprime to V, it says nothing about credits above A. §0 should give the window explicitly.
3. **The drop in part 3 is generic.** h<k is just a root representative, and the factor p^ρ/2 is H/k. Like SWAP, the note
   should say plainly that the debt gain comes from level size, not from control of h.
4. **Assessment content.** The "Remaining seam" paragraph ("cannot be counted a second time for free") is a heuristic. It
   should be labelled Assessment.
5. **Plausible failure points stressed and cleared:**
   * W itself having all signs −1, which is excluded at cost 2^(−J);
   * P|V;
   * non-squarefree n in the rank step;
   * t|k (sieved);
   * whether 13 differencings is the right number (it is uniquely right);
   * the sieve dimension at l=2 (3/4<1);
   * the B-signs at Q (zero columns, so (G/q)=(U/q)).

   None of these breaks the argument.

## 4. Required fixes (by location)
* **§0 Label:** add Koksma, quadratic (Jacobi) reciprocity and Hensel lifting, which are used in §§3–4.
* **§0 Result / Theorem part 2:** state the window: "every credit ≤A=p^(.06+4ρ), i.e. in [P,A] with A/P<p^(2ρ), and every
  credit coprime to V, contains P". Note that the √k p^ρ bound exceeds √k by only p^ρ.
* **§1 Theorem part 3 (or §4 end):** say that h is a generic representative below k and the factor p^ρ/2 is H/k (level
  size), as SWAP §1 does.
* **"Remaining seam":** label it Assessment.
* **§0 Review:** update it after reviews.

**Recommended, not required:**
* Add the one-sentence sieve/parity motivation from item 1 of §3 of this review.
* Write (4)'s error as K/(PBbD).
* In §3.2's lower range, state K/(PBUQ)≥p^(8ρ−o(1)).
* In part 1, note that the Type II minimizer is unique.
* Rename equation (1) to avoid a clash with list item 1.
