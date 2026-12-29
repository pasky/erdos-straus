# REVIEW_DIAMOND_OPUSC — hostile cross-model review of DIAMOND R2 (§§7–10)

Reviewer: Claude Opus (Pi side agent z126-rdiamondc). Author lab: GPT (Astra). Target:
`a85c0a915:notes/z126/DIAMOND.md`. The diff `4f144c3fd..a85c0a915` touches only this note (no script or data changes).
I focused on §§7–10, especially the genuine same-sheet crossing lemma (§7) and the strict decrease (§9).

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in §§7–10. Every displayed identity and inequality in
§7, §8 and §9 was re-derived by hand. The algebra was replayed on exact integers (coverage in §3). All the fixes are about
form, definitions, notation and replayability. None changes a theorem. **No CLAIMED proof of ES, Type II or ES for all
large primes, and none is suggested.** Triage NULL (structural descent lemmas) is right; STATUS delta none is right.

## 1. Line-by-line audit

### §7 (a fixed J never fills a genuine crossing)
* **Setup.** At a meeting, `L=TX⁻¹=F_K F_I⁻¹` (the suffix V cancels), and `Q=±LU` (the prefix I cancels). The
  windings of the outputs are `r±(h(c)−h(c′))` by SPLICE (1). The two changes are opposite and, on one sheet, even. Both
  outputs are positive and odd, so minimality forces both to equal r. ✓ (rel. SPLICE §1).
* **Fiber facts.** Write `±F=[α,β;pG₁₂,δ]` from `DF=(JGJ)D`. Its diagonal product is N, and since det=1 its
  off-diagonal product is `N−1=p|β G₁₂|=4pJ`. So J is a function of the f-matrix alone. I checked numerically
  that the diagonal entries are the corners `E(n,0),E(0,m)` as a set, that the lift is positive, and that it is I mod 2
  (186 returns, §3). With a|N, b|N−1 and `gcd(N,N−1)=1`, the product `m=ab` gives back `a=gcd(m,N)` and `b=gcd(m,N−1)`. ✓
* **Distinctness.** If `F(IV)=±F(KV)`, freeness and cancellation give equal f-words. The paired equation then gives
  equal g-words, so I=K. ✓ `v=0` gives equal first rows. Together with the common N this gives T=X (the note leaves this
  last step implicit; see fix F2). The case `w=0` is symmetric. ✓
* **Quadratic.** I expanded it with `uz−vw=1`, `ad+bc=2N−1` and `cd=N(N−1)/m`. This gives exactly
  `uw m²+vw(2N−1)m+vzN(N−1)=0`. If u=0 it is linear with one root, but two distinct roots `m(X)≠m(U)` are required, so
  u≠0. Vieta then gives the sum. ✓
* **The two displayed identities.** I checked both. With Q positive, the sign `LU=+Q` is impossible since `Q₁₁B=−af<0`.
  So `LU=−Q`. Separating the N and N−1 parts gives `Q=X` and `U=T`, hence `L²=−I`. But `L≡I (mod 2)` gives
  `(L²)₁₁=u²+vw≡1 (mod 4)`. ✓ The proof is complete.
* This is a genuine strengthening of TIES §1 (`092b7292a`). The J-fiber contains the whole symmetry orbit
  `{X,Y,R,S}` that TIES §1 excludes.

### §8 (exchangeable cuts)
* `Ax−A₋d=pV`, `Ux−U₋d=B` and `Vy−V₋d=A` follow from `A₋U−AU₋=1`. ✓ The congruence `AU≡BV (mod d)` then follows from x≡y.
* **Equality case.** `(x−y)/d=U₋/U−V₋/V` is an even integer of absolute value below 1, so it is 0. Hence U=V, then A=B,
  and the lists are identical by the uniqueness of negative continued fractions. ✓
* **Corners.** `E(n,0)=(AD+pVR)/d` follows from the split `K(a₁…a_n)=(a_{i+1}A−A₋)R−AR₋` and `RX−R₋d=D`. ✓
  For (5), the difference of the corner products is `p(AU−BV)(DS−CR)/d²`. ✓
* **Feasibility.** The iff with `x≡y (mod 2d)` follows from TILT (3), using that i,j have equal parity at even depth. ✓
  The seam sum is unchanged, so total length is unchanged. ✓
* **Opposite portal.** At an odd/odd cut, A is even and U is odd, so `A²−pU²≡−1 (mod 4)`. ✓
* **K4 supply example.** Checked symbolically (`K(a,b,c)K(b,c,e)−K(a,b,c,e)K(b,c)=1`; the parities of `(q+3)/4`,
  `(w+3)/4` and `(w+3p)/4` are right) and numerically (§3). The Type-II-or-two-J dichotomy follows from EISEN's
  winding-one⇔Type II. ✓

### §9 (strict alternative at H and T)
* **Labels.** `E,q,2z` are the labels at (1,1), (2,0) and (2,1). ✓
* **(6).** The label is `CD·lab−cD·x−Cd·y+cd·z` at the state (2z, E, q, 2u). ✓
* **T-test chain.** I checked each step: `2z≥2q−2uv>q`; `E≤2u⇒2z≤q`, using `1−β≥1/D` and `(q−2u)C≥1`; the gap identity
  for `2z<E+q−2u` (expanded and confirmed); `S=x+vh+ℓ` and `E=h+4uℓ`; `h>(2ℓ−1)(q−2u)−2x≥−1`, using x≤uv; and h≡3
  (mod 4). ✓
* **H.** `U>u` follows from `E>2u>u`. `gcd(u,E)|p` and p∤2u give `S≡s (mod E)` and `iu=js`. ✓ `z=(v−i)E−s>0` gives
  v−i≥1. ✓
* **Chart identity.** I multiplied it out myself. Both charts equal `[−E,−2s;2u,1−4iu]` exactly, not just
  projectively. The T substitution `(i,S,E,s,j)→(v,x+vh,h,x,k)` satisfies the same hypotheses (`kx=uv`, and
  `4u(x+vh)−p=h`). ✓
* **J formulas.** `4J_in`, `4J_H` and `4J_T` all check (the empty-list convention 1,0 matters at n=2). The two "neither
  lowers" inequalities and the strict bound `<2(v−i+ℓ−1)` reduce to `2[(P−1)(1−β)+(ℓ−1)(1−α)+(1−α)(1−β)]>0`. The
  opposite bound is `s+x>2u(v−i+ℓ−1)`. ✓ The contradiction holds **for every H solution U** paired with T.
* **Example at 9627601.** Reproduced exactly: E=3119, q=3135, x=784, U=3135 (unique), s=768, i=48, j=k=ℓ=1, h=3055.
  J goes from 18980 to 698 (H) and to 171 (T). Both outputs are closed, positive returns. (Both also roughly halve total
  length, 284568 → 137928 and 137880, which the note does not claim.)

### §10 and §0
* The gap statements are honest and correctly scoped: there is no crossing supply, no payment at the changed J, and
  isolated words are not excluded.
* The §0 Result for R2 matches §§7–9.
* Label is PROVED rel. TILT, EISEN, SPLICE and SWITCH. This is adequate, since TIES and MIN are only cited, and §9
  re-proves the moves.

## 2. Required fixes (all minor; location → fix)
* **F1 (§0 Result, §7 ¶2).** Define "genuine" explicitly: the entering pairs I≠K and the leaving pairs V≠W as word
  pairs. Say that the meeting may be two cuts on one return. §0 currently uses the word undefined.
* **F2 (§7 proof, "v zero…").** Add "…; with the common N this gives T=X (resp. by the second rows for w)". This makes
  explicit that the same-J hypothesis is used there.
* **F3 (§7 last ¶).** "full shortest words" → "all odd-winding minimizers". In this note, "shortest" otherwise means
  letter length (§§2, 5).
* **F4 (§9).** Add "for each H solution U". Replace the jargon "T send from f" by "the T test (x | uv) is on the f
  tape". Note in a parenthesis that a passing T forces n≥4.
* **F5 (§§8–9 notation).** A, B, D, E, S and d are reused for continuants against the generator matrices, diag(p,1),
  E(i,j), S(a,b) and the label d. Add one line warning that they are local, or rename `d` in §9 (deleted-first K of D)
  to `d̄`.
* **F6 (replay, §§8–9).** R2 adds no script. The 9627601 numbers are only "direct continuants", and the K4 supply
  construction has no instance at all. Add a short exact check, or cite this review's instance: p=257, (a,b,c,e)=(2,2,4,26),
  q=13. It gives the doubled lists `(180,12,2,2,6,4,2,2,2);(2,2,4,222,198)` with J=662704, and the exchanged
  `(180,206,198);(2,2,4,28,2,2,6,4,2,2,2)` with J=1471149, both at winding 3.
* **F7 (§0 Review).** Replace "R2 none" with this review and its coverage below.

## 3. Independent replay (own code, exact Python integers, `ulimit -v ≤2 GB`, each run <35 s, scratch via `mktemp -d`)
* **Return population.** I generated returns by meet-in-the-middle TILT (3) joins of prefix pairs. Labels were at most 400,
  and each candidate was checked by full-rectangle positivity, `E(n,m)=1` and the terminal neighbours. The first run used
  p∈{5,13,17,29}, digits {2,4,6} and length ≤5, giving 186 returns of windings 1–5. The second used the first 120 primes
  ≡1 mod 4 (<1200), digits {2,…,30} and length ≤3, giving 2710 returns.
* **§7 fiber facts.** Corner = lift diagonal, N=1+4pJ, positivity and I mod 2 hold on all 186 returns.
* **§8.** I checked by explicit construction of the exchanged pair: closure and positivity, the two d formulas, the
  integrality of both factors, (5) exactly, the corner formulas, the zero⇔identical criterion, the unchanged length, and
  J≠J′ at d=1 odd/odd. All pass on **5256** exchangeable cuts (524 at the opposite portal). 18666 cuts had x≢y.
* **§9.** H and T outputs were built explicitly for all four orientations and iterated as a BFS 4 levels deep, over 5714
  distinct returns. Results: 23088 H moves and 204 T moves, all closed and positive, with all J formulas exact. h>0, E>2u
  and 2z<E+q−2u held at every T. There were no T hits at n=2. **The only simultaneous H,T instance found is the
  9627601 example**, so the strict alternative itself is checked numerically on one instance and otherwise rests on
  the (fully hand-verified) proof.
* **§7 lemma by brute force.** I took all positive det-1 fiber matrices with diagonal product N, for N≡1 mod 4 and
  3≤N<400, with I mod 2 imposed. Over 2,111,348 triples (X, T≠X, U≠X), **no** `±TX⁻¹U` lies in the fiber. As a
  positive control I dropped the mod-2 condition: there were 196 hits, every one of the exact form U=T, Q=−X, L²=−I. So
  the parity step is essential and correctly placed.
* **§8 K4 construction.** I scanned p<20000 prime ≡1 mod 8 with doubled digits <40 and q|p+16, q≡5 mod 8.
  There were **5764** (p,(a,b,c,e),q) instances. Both joins were closed and positive at winding 3, with distinct J, and the
  (7,1) label was 1 in every one.

## 4. Not checked
* R1 (§§1–6) beyond reading. It was reviewed earlier, and only the F-screen lines changed.
* The upstream inputs: SPLICE (1) and its positivity and sheet parity, EISEN §§6 and 10 realization, SWITCH no-wrap,
  and the TILT (3) converse.
* Physical (non-formal) crossings, and whether any crossing exists at a real minimum.
* Primes with a global minimum r>1. Priority.

## 5. Challenges for the author (no fix required)
* §7 gives an exit from a J-fiber but no direction. §9 gives a direction only when H and T are both active, which I
  found to be very rare (1 instance among about 5.7k returns). At a hypothetical least-J representative, this seems
  unlikely to bite without a supply argument.
* At 9627601, both moves also cut the total length by about half. A combined (winding, J, length) potential might give a
  sharper descent statement than J alone.
