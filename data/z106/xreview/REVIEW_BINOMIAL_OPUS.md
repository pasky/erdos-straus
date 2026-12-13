# Hostile review: z106 BINOMIAL (Opus, cross-lab)

Assigned commit: **20507b466** (`notes/z106/BINOMIAL.md`, `scripts/z106_binomial.py`), read via `git show`.
Dependencies consulted: `data/z58/screens/{star_prime_zeros,gstar_zeros,r8_zeros_1e10}.txt`, `notes/z84/SUMPROD_EXPAND.md` §5
(the four PC-negative primes). Reviewer: Claude Opus. Wall time ≈10 min. No ES claim made or found.

## Verdict
* **§1 top strip / payment (3): CORRECT.** PROVED-elementary label is warranted.
* **§2 (4), (+), (−) payment (6), finite bounds, collapse across w: CORRECT.** One wording fix (R1 below).
* **(7) coupled restriction: CORRECT as arithmetic; mislabelled hypothesis (R1).**
* **§3 tables and screens: REPLAYED, all numbers match.**
* **Triage NULL, STATUS delta none: AGREE.** No promotion warranted; nothing here is a theorem about ES beyond known
  Type I/II sufficient conditions. A FRONTIER §6 line is optional at most.

## What I checked (by hand)
1. **Windows.** A_a=P+a=(p+k)/4, B_b=pb−P=(pj+1)/4 with k=4a−1, j=4b−1. ✓
2. **(1) carries.** #{a≤m : L|P+a} − ⌊m/L⌋ = [i_L ≤ m mod L], with i_L=L (L|P) giving 0. Same for Y with t_L≡P/p. Integrality,
   and no p in the denominators since m,n<p. ✓ Endpoint crediting: if L|A_a then the X-contribution is 1 iff L∤P, so
   d/gcd(d,P) divides both factorials. ✓
3. **Payment (3).** K=4ab−a−b=jA−B=kb−a; 0<K<4ab<4d so c∈{1,2,3}. χ_p(d)=(d/k) via p≡−k mod ℓ, k≡3 mod 4 (odd ℓ) and
   k≡7 mod 8 (ℓ=2); gcd(d,k)=1 since d|A, gcd(A,k)|p, p∤d. 4K≡−1 mod k ⇒ (K/k)=−1 ⇒ (c/k)=+1 ⇒ c=2: k≡7 mod 8 ⇒ 2|A;
   c=3: k≡11 mod 12 ⇒ 3|A (uses p≡1 mod 3). So K|A², K|B² (B≡jA mod K), K≡−B mod j, gcd(K,j)=1 ⇒ both denominators
   integral; reciprocals j/B + 1/(pB) = 4/p. ✓ (First denominator is just A.)
4. **Finite range §1.** k(j−c) ≤ cp+1 with j≥3 (c=1), j≡7 mod 8 (c=2), j≡11 mod 12 (c=3; the note's j≥7 is weaker but
   sufficient) ⇒ k<p ⇒ a≤P; j<p. Enumeration over a≤P, d|A, c, j=(4cd+1)/k is exhaustive. ✓ (Confirmed by brute force over
   all a,b<p, below.)
5. **(4).** Δv_ℓ = v(R+i)−v(i) and v(pt−R)−v(t); with ℓ∤pR the two terms cannot both be positive, so the three iff's hold. ✓
   χ_p(w)=+1 for w|P (p≡1 mod ℓ, p≡1 mod 8). ✓
6. **(−) payment (6).** k(b/d)=A/d+h ⇒ A/d≡−h mod k; same reciprocity on A/d ⇒ (h/k)=+1 ⇒ h|A ⇒ hd|A² (no hd|A needed;
   2521 example A=636, H=8 verified). H≡−A, gcd(H,k)=1 ⇒ A+A²/H≡0 mod k; reciprocals sum k/(pA); 1/A+k/(pA)=4/p. ✓
   Bounds k≤A/d+3, 3k≤p+12, b≤4A/k<p. ✓ Uniqueness of h∈[1,3] for k≥4 (h=k impossible since gcd(A,k)=1). ✓
7. **Decomposition d=wL.** Valuation-wise, w=gcd(d,P) is the unique w|P with (L,P/w)=1, and always satisfies it. ✓
8. **Collapse (+).** ab<wL with a,b≥w ⇒ a,b<L ⇒ a=i_L, b=t_L; w|W; χ_p(L)=−1 ⇒ L odd-exponent power of a non-residue prime
   ⇒ (L,P)=1, so W works. ✓ **Collapse (−).** 3w≤k (w|a, k=4a−1≥3a) ⇒ admissible b∈(A/k, A/k+3wL/k] ⊂ (A/k, A/k+L], so b is
   the first L-multiple above A/k, independent of w ✓; passage w→W via (W/w,L)=1, χ_p(W/w)=1, bound relaxes ✓; converse ✓.
9. **(7).** c=K/d∈[1,k−1] (b₊≤d), h∈[1,k−1] (gcd(A,k)=1 excludes h=k), 4cd≡−1, 4hd≡−p mod k ⇒ h≡pc mod k. ✓
10. **F2 (numerator 8) example at 241.** P=30, A=31, B=2139=69·31, k=7, j=71, K=62=2·31, χ_241(31)=−1, d=31>9; K∤A²=961. ✓
11. **Reduction remark** (Mordell classes ⊂ p≡1 mod 24; easy classes otherwise). ✓

## Independent replays (all <5 s; `/tmp/rb/indep.py`, not committed)
* Lane script replayed: 1.1 s; every printed number equals the §3 tables (column order and (a,b,d,w,h) tuples checked).
  Screens: 14/14, 30/38, 6/12 in scope and paid; the 9 listed primes include exactly the four PC-negative primes
  87481, 944329, 1915201, 5410441 of SUMPROD_EXPAND §5.
* **Independent brute force** at 17 primes p≡1 mod 24 (73…2521): all pairs 1≤a,b<p (not just a≤P), all divisors d of
  gcd(A,B) resp. gcd(A,b): the (+) set {(a,b,d): d>ab, χ=−1} and the (−) set {(a,b,d): 0<kb−A≤3d, χ(A/d)=−1} equal the
  lane `cells` sets exactly; every element pays an exact Type I/II identity.
* **(4)-framework from raw valuation increments**, all w|P, all prime powers L with ℓ∤pR, both orientations: the violation
  set equals the lane's "scaled power" rows exactly at all 17 primes; the (+) collapse criterion ab<WL holds on each.
* Small census (164 primes ≡1 mod 24 below 12000, lane `cells`): every prime has a scaled-power edge (no falsifier of the
  proposed target); scaled (+) present at all 164; scaled (−) absent at **241 and 1201** — so the (−)-only substitute is
  also false, supporting the note's "one-sided substitutes are already false" (the note only exhibits the (+) side).

## Required fixes
* **R1 (wording, §2 "One coupled restriction").** "At joint failure c≥4" and "h≥4" do not follow from emptiness of the two
  strips (c≤3 does not imply d>ab). They follow from failure of the payments (3)/(6), e.g. at a hypothetical ES
  counterexample. Say "if neither (3) nor (6) pays at these cells (in particular if ES(p) fails)". The parenthetical
  already half-says this; the term "joint failure" should be defined that way.

## Optional
* O1. §3 table column "a scaled power fall": the script prints the *first scaled row of any orientation*; it happens to be
  a fall at all four primes. Either filter on '−' or relabel.
* O2. §1 finite range: for c=3 one has j≡11 mod 12 (stronger than j≥7); harmless.
* O3. Add one line that the (−)-only substitute also fails (241, 1201 above), making the falsifier statement two-sided.
* O4. Hostile framing: once (4) is applied, every condition is plain divisibility of window values (L|R+i, L|pt−R, L|t);
  the factorials are bookkeeping and the edges are Type I/II solutions with multiplier c,h≤3 and d/gcd(d,P) a prime
  power. The note's B2 line concedes this; the "Missing" paragraph correctly identifies no mechanism forcing an edge.

## Not checked
* Priority/novelty beyond the repository pointers cited (no literature search).
* The cited comparison notes (Z62_INVERSE, z91 AMPLIFY, z93 CRITICAL, z100 UNFOLD) were not reread; distinction claims
  taken on trust.
* r8 zero claims "no 8 conclusion at 11,17,131,241" beyond the 241 example; F1/F3 screen statements (qualitative).
* Primes beyond 12000 except the lane's own listed panel.
