# Hostile cross-lab review of z132 FIVE (Claude Opus) — at 19688fb61

Reviewed: `notes/z132/FIVE.md` at `19688fb61` (only file in 471e59584..19688fb61; no scripts or data in the lane diff).
Context read: ISLAND at `0cb4014ca`, PUSH §1 at `1a8d3708c`, z131 SMALL §1, z127 WILD §2.

**Verdict: ACCEPT-WITH-FIXES** (minor fixes, all about form and scope; no mathematical error found). No CLAIMED proof of ES. Triage NULL agreed; STATUS delta none agreed.

## 1. What I checked by hand, line by line

**§1 setup.** (m,6)=1 follows because an m divisible by 3 would force a cofactor ≡2 mod 5 inside (5p+1)/6. W≡11 mod 20 and d≡6 mod 20 hold, but **only if p≡1 mod 8** (to get (5p+1)/6≡1 mod 4); the note does not state this (Fix 1). G is integral, k=(1+dY)/5≡3 mod 4, and 0<k<p ⟺ d(m−Y)>2. I checked identity (1), n=5p+dY, and that n/(pC) is reduced.

**§1 criterion (2), both directions.**
- Two-unit-fraction split: a+b≤C+1<n, so p must divide one side, giving rt|C, n|pt+r ⟺ R′|C², n|p+4R′. The payment formulas k′ and x′=Ck′−R′ check out.
- Why R′<R: n | dYt−5r. In the strictly negative case r=C, t=1, which forces dY=C+1, false mod d. The equality case forces Y|25G, hence Y|m, which contradicts Y≡4 mod 5.
- A, M, R′=GdM+A, the two forms of B, and the integrality of B (via 20R′≡−M mod d) are all correct. The algebra gives 5GJ=B(dY−M) and M|d(25G−B).
- Converse: A is integral because dY≡14 mod 20, and C²/R′=Gd²B/A=d(25G−B)/M.
- I verified the factorization J(5GL−YB)=(2MB)².
- **y=3 claim:** M≥14 and B≥1 give 4MB≥56>45. Valid with no size hypothesis. In fact it covers every Y<12, and among admissible y that is only y=3.

**§2.** With L=5, B=5sz, J=20sz², the forms of (3) follow: Y=1+4Msz, d=M+4sz², G=sU, A=zG, C²/R′=5sd², and M|d(25G−B) holds automatically. I checked 4G(d−z)−p=e, 5de−(d−z)=5G/s and identity (4) directly. The **actual payment is a genuine ES identity whenever U, e and p are integral** (no primality needed). The new x is x−Gz.

**§3.**
- Sizes ≍ y⁴, y², y⁶ are correct, so m≍p^{2/3}.
- Price five: 2, 3 and 5 are residues at p≡1 mod 840, so every cofactor in (5) is positive. m and W are negative: (p/m)=(−5/m)=−1.
- (G,y)=1 because y≡1 mod s and U>y is prime.
- **Local prescriptions** at ℓ≥7, at 3, at 5 (Hensel root s≡3 mod 25, U unit, M≡4 mod 5) and at 2 (s(3−4s)=1, m=3, W=1/3≡3 mod 4, M≡2 mod 4): all values recomputed by hand and correct.
- Degree count 64 and the non-identical vanishing at ℓ|sz: correct.
- Irreducibility: I checked the Y-forms of d, U, m and p (including Qm via 4sQ=R², and P−T=Q+1), the three sign-change intervals with |c|≤24, the endpoint bounds (each needs only Q>~100), the rational-root argument (denominator | 3, nonzero centre values), and the step from Y=y² via a negative conjugate (Capelli). All correct.

**§4.**
- (6) is equivalent to the lift condition because (V,k)=1.
- U≡(Q−1−D)/(5R) mod DH+1 is correct.
- The discriminant lies strictly between consecutive squares, and D₊∈(Q−½,Q).
- Conjugate ratios: |U₋/U₊|∈(1,2(Q−1)) and D₊/D₋=RD₊²>4(Q−1)². So D^iU^j is rational only for i=j=0 when |i|,|j|≤2.
- Square-polynomial cases: since d is affine in y², l is (γ+εy)² only if it is a constant or a multiple of H. This is complete, and covers the zero-discriminant-in-a case.
- II multiplier 6v₀/a₀: the only squares are 1, 4, 9, 36, all ≥1. I multiplier: negative 2-adic valuation.
- Fresh-prime exclusions: valid.

## 2. Independent replays (uv, ulimit -v 2 GB, timeout ≤ 88 s, one process, scratch `mktemp -d`)

- **A (§1 on generic primes).** All primes p≡1 mod 40 below 1.2·10⁶; every m≡11 mod 20 dividing 5p+1; every admissible y with y²<m. Brute force over all R′|C² with n|p+4R′, compared with an enumeration of (2).
  - All-one branch: 5,835 (p,m,y) cases, including 403 at y=3. **Zero completions** were found, matching (2) exactly. So on small generic inputs the test is satisfied only vacuously.
  - Non-all-one cases: 60,432, whose only completions are 482 equality cases R′=R. This confirms that the all-one hypothesis is needed exactly there.
- **B (§2 family).** I checked the (4) identity with exact fractions on every integral (s,z,a) generated: 8,640 tuples with s≤60, z≤30, a≤200, plus the larger run below.
- **C/D (§§1, 4 on the family).** Tuples (s≤150, z≤50, a≤120) with p prime, p≡1 mod 4, m≡11 mod 20, d≡6 mod 20, y≡±3 mod 10: **249 cases**, of which 5 are in the all-one branch and 2 have s, W, U all prime.
  - In every case the brute-force retention set equals the (2) set, which is exactly the planted R′=G(dM+z).
  - In every case an exhaustive check of (6) over all A·V|x, both types and all h<y found **no debt below y**. This holds even where the §3 primality and fresh-prime conditions fail.
- Not replayed numerically, only hand-checked: an explicit CRT construction of (s,z,a) at all ℓ≤100 together with a no-fixed-divisor scan; symbolic irreducibility for specific (s,z); and the enumeration of the 72 (7)-patterns.
- No §3 prime tuple satisfying the full list (5) was searched for; that is infeasible at these sizes. No priority check.

## 3. Scope versus ISLAND (0cb4014ca) and earlier price-five work

- There is no contradiction with ISLAND. ISLAND §2 forbids retaining 5px only under its (2), m⁵U⁴≤py²/10⁴, i.e. m≲p^{1/5}. FIVE has m≍p^{2/3}.
- It is also far outside PUSH's m≤p^{.124}.
- FIVE §1 is size-free, and its only unconditional negative is y=3.
- FIVE correctly says it does not release the lock at k (§4 proves the lock) and gives no descent from debt three.

## 4. Required fixes (by location)

1. **§1, first paragraph:** state p≡1 mod 8 (or "p in the six Mordell classes"). It is used for W≡11 mod 20 and d≡6 mod 20, and the converse of (2) needs it.
2. **§0 Scope / §3 last line:** add one sentence naming ISLAND §1 (2) and PUSH m≤p^{.124}, and say FIVE lies outside both (m≍p^{2/3}). Without it, (4) can read as contradicting ISLAND's "every integral completion retaining 5px" exclusion.
3. **§0 Result:** "the same retention is impossible at y=3" should read "on the §1 inputs (all-one branch, y²<m)".
4. **§0 Review:** update to this review, and add "fixes not re-reviewed" once applied.
5. Optional: rename §1's A/R/B or §4's A/B₀, which reuse letters with different meanings; and note that the 3-adic choice makes 3|y (harmless).

Triage: **NULL** (agreed); a FRONTIER §6 "retention beyond the ISLAND range" one-liner is optional.
