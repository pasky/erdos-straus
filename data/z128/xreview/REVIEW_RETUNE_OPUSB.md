# Hostile cross-model review B of `notes/z128/RETUNE.md` at `75851eccb` (Opus)

Reviewer: Claude Opus (side agent z128-rretuneb). Author lane: Astra. Object: `git show 75851eccb:notes/z128/RETUNE.md`.
`git diff 752b47eba..75851eccb` touches only that note (124 lines). There are no scripts or data to replay.

**Verdict: ACCEPT-WITH-FIXES.** The fixes are to wording and scope only. I found no mathematical error in the main
deductions. **Triage NULL is correct, with STATUS delta none.** No proof or disproof of ES is claimed, and none is
implied. Main substantive finding (§2 below): the "repeated positive transfer" is formally true. But the chain is a
concatenation of independent single-level instances. The decrease in (3) is inherited entirely from the preset scale
schedule, and the transferred factors are planted by design. §0 should say so in those words.

## 1. Line-by-line checks (hand, plus the numerical replays in §4)

* **§1 identity (2).** Q′≡3 (4) holds since p≡1 (4) and k≡3 (4). `kC=x+Gu²`. `(k,x)=(k,p)=1` because 0<k<p, so
  `(k,Gd)=1`, `Gd|C`, and `kb=a+dh²`. Then `4/p−1/x=k/(px)`, and `k/(px)−1/(pC)=Gu²/(pxC)=h²/(pGab)`. ✓
  `(h,x)=1` gives `(h,b)=1`, because a prime dividing h and b divides a, hence x. With `h<p` the numerator h² is reduced. ✓
  At h=1 we get Type II (two p-denominators). ✓
* **(5) ⇒ (4) divisibility.** `4x=p+k≡4FDc mod 8FDm` gives `FD|x` and `x/(FD)≡c mod 2m`, so it is coprime to 2m. p≡1 (8)
  gives k≡3 (4) for every D, and x is odd iff D is odd. The class is reduced: at most two forbidden classes of c at
  each prime of m, and m is odd. ✓
* **Least nonresidue > 7.** In the six Mordell classes, (2/p)=(3/p)=(5/p)=(7/p)=1. ✓ Hence b∈{5,7,b}, which in case 2
  are all < ℓ, are QRs of p. Reciprocity with k≡3 (4) and k≡−p mod b gives (b/k)=(−k/b)=(p/b). ✓
* **Case 1 (ℓ≤B^A).** In 𝔽₂³ with coordinates (q,s,t), v₅=(1,0,·) and v₇=(0,1,·) are independent and both even-weight,
  so they span the even-weight plane. v_ℓ is odd-weight, since (ℓ/k)=(ℓ/p)=−1. So the span is all of 𝔽₂³ and any
  target (−p/·) is matched, with no condition on (−p/k). ✓ Sizes: `t≪(8FDm)^H≤B^{(6H+2)H+o(1)}<B^{50H²}`, and q exceeds
  the modulus. ✓ The largest prime s determines k, so the levels are distinct. ✓
* **Case 2 (ℓ>B^A).** Vinogradov–Burgess gives the mass `Σ_{ℓ≤q≤Y,(q/p)=−1}1/q ≥ 1/2−log((1/4+ξ)/(θ+ε/4))−o(1)`. This
  is ≫_ε 1 for `ξ<ε√e/4`, since the ratio is `√e(1+4ξ)/(1+ε√e)`. ✓ The discard: the modulus is
  `4∏b=exp(O((log L)²))`, and `q≥ℓ>B^A≥M²`. Brun–Titchmarsh by dyads gives `O(2^{−J}log L)=o(1)`, with
  J≫(log L)²/log log L. ✓ The column argument: the images of s₁ and s₂ in 𝔽₂³/⟨v_q⟩≅𝔽₂² are distinct and nonzero, so
  they are independent there, and with v_q≠0 the three columns are independent. ✓ Pigeonhole on the majority signs gives
  (s₁s₂/p)=1. With t<ℓ we get (p/k)=−1·1·1, so (−p/k)=+1. Every b|F has (b/k)=+1, so both the target and each v_b are
  even-weight on (q,s₁,s₂,t). Matching on (q,s₁,s₂) therefore forces a match at t. ✓
* **§3 guard.** There are Z(1+log Z) pairs (G,d) with Gd≤Z. The h below the threshold lie in at most 2 classes mod q,
  giving O(T/B^{3C₀}) of them. p+4Gd²h² has ω=O(L), hence O(L⁴) squarefree divisors with ≤4 primes. The product is
  `T·B^{−C₀}·L^{O(1)}=o(T/L²)`. ✓ Every G|x is covered, so this is a superset count. ✓
* **Lift (6).** The root's q-component is chosen by CRT. Primes of k already miss v₀, a unit. The remaining O(L) primes
  each forbid one class of the index. Odd Bonferroni truncation at K≈100 log L: the main-term tail is ≤`(ey/K)^K`, y≈log L,
  which is `L^{−Ω(100)}`. The error is `exp(O((log L)²))`. ✓ The bound `u≤D m k e^{O((log L)²)}≤qTB^{2C₀}` holds, as
  `W≥√(L log L)≫(log L)²`. ✓
* **Exactness d=D.** `gcd(Dmv, D·(F/G)·x′)=D·gcd(mv,(F/G)x′)=D`, using (m,Fx′)=1 and (v,x)=1. This holds even if D shares
  primes with F. ✓ Then h=mv, its part on primes ≤2W is exactly m, and r_i|D_{i+1}|x_{i+1} is coprime to h_{i+1}. ✓
* **Scales.** `T₀=B^{R(n+1)}≤p^{ε/4+ε/8}`. Levels are `≤qTB^{C₀}≤p^{θ+ε/4+ε/2+ε/80}`. Ratio:
  `μ_Z(k_i)/max(k,u,h)_{i+1} ≥ B^{R−5C₀}=B^{5C₀}`. `μ_Z(k_n)≥qB^{7C₀}≥B`. The constant-G credit is
  `G·D≤B^{C₀+1}≤Z`. The prime supply: 2n≪√(L/log L)/R ≪ π(2W)−π(W)≈2√(L/log L), and `(2W)^{2n}<e^{W/2}`. ✓
* **Constant-G version.** Pigeonhole over τ(F)≤8 gives (n+1)/8 stages. The redo with m_i=P/D_i divides the old request,
  so coprimality is kept and the guard (a property of k alone) still holds. `gcd(P,x_i/G)=D_i`, `h_i=(P/D_i)v_i`,
  `v_{i+1}≤v_i/B`, and `h_J=v_J≥B`. ✓
* **§1 floor construction.** `x/G+u²≡0 mod k` (multiply by 4G). `v>u` follows from `x>Gu²+Gku`, both o(p). Then
  `0≤(x/G−uv)/k<u`. ✓
* **§4 test.** `k′Q″=p+4G′h²w²` with `Q″≡−1 mod 4G′h` gives `k′≡−p mod 4G′h`, `G′h|x′`, and k′≡3 (4). The algebra
  needs only p∤k′. ✓
* **F1.** For a square N, `(G/k)=(N/G)=1`, which contradicts `(−N/k)=−1`. This tacitly needs (G,N)=1, which follows
  from (k,N)=1. See fix 6.

## 2. Substance: the priority questions

**(a) "True repeated positive transfer" (§§1, 3).** Formally it is true. D_i|D_{i+1}=d_{i+1} exactly, r_i was a factor
of h_i, and r_i is coprime to h_{i+1}. In the constant-G version all of P is paid by the end, not just its radical. But:
1. **The transfer carries no information.** The supply works for *any* D≤B (Theorem bullet 1, §2). The only data passed
   from stage i to i+1 is the integer D_i, which is our choice, together with the fixed q, F and root residue mod q. So
   the theorem is equivalent to a single-level lemma: for every D,m≤B and every scale T there is a generic level with
   FD|x and d=D, plus scale separation. The chain is a concatenation of n independent instances. Online choice after
   factoring is allowed but never used. The note concedes the point in §4 ("even to pay a prescribed D≤B unrelated to
   the previous levels"). §0 does not.
2. **The transferred factors are planted.** Factors of h_i are guaranteed only for the requested m, which is injected
   into u_i by the lift and then paid. Natural factors of v_i (free of primes ≤2W) are not guaranteed to be ≤B/D_i.
   "Funding another actual factor of the current unpaid cofactor" in §0 is accurate only in this planted sense. The
   Scope's "designed lifts" mentions it, but the Result line reads as organic.

**(b) Non-artificiality of the decrease.** The guard μ_Z does exclude the specific cheat of inflating an earlier lift.
That claim is correct and proved. It does *not* exclude the other artifact: the decrease is inherited from the preset
schedule `T_i=B^{R(n+1−i)}`. The guard gives `μ_Z(k)≥k/B^{4C₀}`, and the construction gives `h≤k B^{O(1)}`. So the
level-normalised cost `h_i/k_i∈[B^{−4C₀},B^{2C₀}]` is flat along the chain, and the final state is no better than a
direct start at T_n. In case 2 every level is divisible by q≥ℓ, so the whole descent lives in the band
`[qB^R, q p^{ε/2}]` above a floor of size ≥ℓ, and `h_n≥qB^{7C₀}`. The phrase "credit ≤Z" is not "bounded credit":
`Z=B^{2C₀}=exp(O(√(L log L)))`.

**(c) Exact paid divisor vs same root.** The paid divisor is exact (d_i=D_i). The root is **not** retained. u_{i+1} is a
fresh root modulo a new k_{i+1}. The only shared data is divisibility by D_i r_i (resp. P) and the residue mod q, which
is one of the two square roots of −p/(4G) mod q, fixed by CRT at no cost. "The exact root modulo one common large prime
… stays fixed" (§0) is true but nearly free. It should not be read as root retention. Retaining the root is precisely
the missing tied divisor of §4, and the note says so correctly.

**(d) Scope interpretation.** "Online partial descent at fixed p; no capped-ES improvement; no forced funded root" is
accurate. Label PROVED rel. the listed inputs is appropriate. The Siegel–Walfisz step needs modulus ≪(log L)² at height
`log x≥√L`, so it is actually effective (Page/Landau). "No effective onset asserted" is fine but conservative. The §4
"better test" at w=1 is exactly a Type II solution with u=h (an ES restatement). It is a target, not a reduction.

## 3. Required fixes (by location)
1. **§0 Result.** After "actual factor of the current unpaid cofactor", add: "(guaranteed only for factors planted by the
   preceding lift request; since any D≤B is admissible, the link to the old cofactor is bookkeeping)".
2. **§0 Result / Scope.** Add: "The chain is a concatenation of independent single-level instances at the preset scales
   T_i. The cost decrease in (3) comes from the scale drop B^R. h_i/k_i does not improve, and h_n≥qB^{7C₀}."
3. **§0 Result and §1 (3) comment.** Replace "bounded credit" with "credit ≤Z=B^{2C₀}".
4. **§0 last sentence and §3 constant-G version.** State that the fixed residue mod q is one of two CRT-chosen square
   roots (free), and that u_i and u_{i+1} are otherwise unrelated: no root retention.
5. **§2 case 2 / §4.** Note that all levels are ≥q≥ℓ, so the descent lies in a band of width p^{ε/2}.
6. **Minor.** In the F2 row, "x odd throughout" holds for odd D (automatic on r|h chains from D₀=1, not for an arbitrary
   even supplied D₀). F1 needs (G,N)=1. §4 should mark the w=1 test as a Type II restatement. SW is effective here
   (optional).

## 4. Replays and coverage
Scratch dir from `mktemp -d`. Runs used uv+sympy, `ulimit -v 2000000`, `timeout 90`, one process each, each <90 s.
* For 15 Mordell-class primes in [10⁴,3·10⁵], k<200, k≡3 (4), G≤59, G|x, the two roots, and 4 lifts each: 13,280 cases.
  (2) holds in exact rationals, together with Q′≡3 (4), (k,Gd)=1 and Gd|C. `(h,x)=1⇒(h,b)=1` held throughout, with
  0 failures. 293 cases had h=1.
* The least QNR was ≥11 at 40 Mordell primes. `(b/k)=(p/b)` for b≤23, k≡−p mod 4b and k≡3 (4): 0 failures.
* F1: odd squares N=s², s<80, k<400, odd G<40, (GN,k)=1. 6,918 cases, no root found.
* Toy chain: p≈10¹⁵, F=5·7·13, a q with (q/p)=−1, W=40, and 4 stages paying one planted prime per step. This checked
  d=D exactly, the ≤2W-part of h = m exactly, (h,x)=1, the root congruence, and paid r_i coprime to h_{i+1}. It is
  mechanics only. Scales, k<p and the guard were not respected or checked numerically.

**Not checked:** LEAST §2 itself, which is cited and was previously reviewed. Also not checked: explicit Linnik
constants; the BANK, REMDESC and WILD2 comparisons and priority; the F3/F4 screen rows (no-statement claims); the
asymptotic statements, other than by the hand checks above.
