> Independent Opus 5.5 review of the z120 pin `4e3cc6b04` (2026-12-28 UTC). Line numbers and verdicts refer to that pin.

# Review of `notes/z120/CUTS.md` (z120 CUTS): rational-ray rigidity, the sharp half-gap, the 1/6 exponent, the fan radius and the U₇ transfer

**Pin:** `4e3cc6b047020fe0d9c099e9e07c006f458b6d96` (fresh worktree). The note cites FLOW at `b880ef9ed`, and I read that version.
**Reviewer:** an independent cross-lab reviewer (Claude) of Astra work. I used read and bash only, inside a private scratch directory `/tmp/cutsrev`. No edits, commits or delegation.
**Coverage, in priority order:**
- §§11–13, line by line.
- §14.1 radius theorem and the §14.2 donor and transfers.
- §16 in full.
- Checked by derivation plus replay: §2 seam lemma, §3 split test, §8 interlacing, the §9/§10 exponents.
- Spot-checked only: §§4–7, §14.3, §17.

## Verdict summary

| Part | Verdict | Nature of issues |
|---|---|---|
| §11.1 rigidity at a fixed rational slope α>1/4 | **ACCEPT** | cosmetic only |
| §12 sharp gap (11) at α=1/2 | **ACCEPT-WITH-FIXES** | local: statement can be strengthened; define 𝔐; constants 7/6 and 3/2 are also attained |
| §13 sharp exponent, 0<ξ<1/6 | **ACCEPT** | cosmetic (pointer for GRH) |
| §11 (10) and the "no retention" corollary on FLOW survivors | **ACCEPT-WITH-FIXES** | it is relative to FLOW, which is itself unreviewed; label that |
| §14.1 frame identity (13) and radius theorem | **ACCEPT** | none |
| §14.2 donor, small-radius deduction, survivor radius, positive transfer | **ACCEPT-WITH-FIXES** | local: cite the z79 *proof-internal* atom boxes precisely |
| §14.3 global involution | **UNCHECKED** beyond the replay and the mod-8 parity step | – |
| §16.1–16.4 U₇ → radius-two transfer | **ACCEPT** | cosmetic |
| §§1–3 | **ACCEPT** (examples replayed, §3 dichotomy derived) | – |
| §§4–6 polynomial one-word/two-word separation | **plausible, spot-checked**; not verified case by case | – |
| §7, §17 bounded arithmetic-tree theorems | **UNCHECKED** line by line; scope wording is honest | owes a dedicated review before PROVED is used in any master file |
| Triage "HEADLINE candidate (§§11–13)" | **Disagree** | form: see the triage section below |

I found nothing fatal.

## 1. §11.1 rigidity: re-derived in full

**p-multiple x.** If x = kp with |x−αp| ≤ H and p > C_α·H, then k = α, which requires α to be an integer.
- Type I is impossible for large p, because 4α = pe+1.
- In Type II the cases Dac = α are finitely many affine families b = (pc+a)/(4Dac−1). ✓

**Type II, non-multiple x = Dab.**
- From 4Dab − p = (a+b)/c we get (4x−p)/x = (1/a+1/b)/(Dc). Since x/p ≈ α > 1/4, this is bounded below, so aDc is bounded.
- Then x = p·Dac/(4Dac−1) + Da²/(4Dac−1). Either the slope equals α, which is an affine family, or p ≪_α H. ✓

**Type I, x = Dac.**
- I verified 4(x−αp) = pt/(bv) + c/b, with t = va − ub.
- Also a/b → u/v, a ≍ b ≍ p/(Dc), and c/b = O(1). These give Dc|t| ≪ H.
- At t = 0 the normalization (a,b) = (u,v) is legitimate: e is prime to ab, so g = gcd(a,b) divides c, and one can rescale D → Dg².
- I re-derived e | 4Dt² + (u+v)², using t ≡ −(u+v)b and 4Db² ≡ −1 (mod e).
- (D,c,t,e) determines (a,b) because the determinant is u+v ≠ 0.
- The count is O(H log²H)·H^{o(1)} by the divisor bound. The size bound is p ≤ Dc²e ≪ (Dc|t|)². ✓

**Avoiding the families at p ≡ 1 (M_α).**
- In II, 0 < a+c < 4Dac−1.
- In I, e ≡ −1 (mod 4uv) is incompatible with e ≤ u+v < 4uv−1.
- At α = 1/2 there are none: Dac/(4Dac−1) = 1/2 is impossible, and e | 2 contradicts e ≡ 3 (mod 4). ✓

**Independent control** (brute force over all denominators): at α = 1/3, for primes p ≡ 1 (mod 12) below 60000 (no affine family there), min|x − p/3|/√p ≥ 0.076 for p > 1000. For p ≡ 2 (mod 3) the family x = (p+1)/3 shows up, as predicted.

## 2. §12 sharp half gap

I re-derived the identities:
- p = Dc²e − F
- h = Dct − F
- p = h²/F + 2h + (h+F)²/(Fg)
- F = (Dt²+1)/e is an integer.

**Case F ≥ 2.** Then g ≥ 3F−1 ≥ 2F, so p ≤ (5/8)H² + (5/2)H + 1/2. This is below (23/22)(H+1)² − 1 for every H ≥ 2, and it excludes H = 1. ✓

**Case F = 1.** Then p+1 = (1+1/g)(h+1)² ≤ (1+1/g)(H+1)². This also covers negative h. Going through the cases:
- g ≥ 2 gives the constant 3/2.
- At p ≡ 1 (mod 8): v₂(D) = 1, c and t are odd, and g(g+1) ≡ De ≡ 2 (mod 8), hence g ≡ 6 (mod 8) and the constant 7/6.
- g ∈ {6, 14} is squarefree, which forces t = 1 and 3 | p+1. That is excluded at p ≡ 1 (mod 3), so g ≥ 22 and the constant is 23/22. ✓

**Equality example.** (D,t,c,e) = (22,1,85,23) gives p = 3655849, which is prime and ≡ 169 (mod 840), with x = 1826990. My scan confirms that H = 1869 is the first |p−2x| at which this p has any denominator.

**Brute-force check of (11)**, scanning every H below the critical value for each prime:

| Constant | Primes checked | Count | Violations |
|---|---|---|---|
| 3/2 | all p ≡ 1 (4) < 3·10⁴ | 1611 | 0 |
| 7/6 | p ≡ 1 (8) < 6·10⁴ | 1491 | 0 |
| 23/22 | 𝔐 < 4·10⁵ | 1005 | 0 |
| 23/22 | **p ≡ 1 (24)** < 1.5·10⁵ | 1691 | 0 |

**Required fixes (local):**
1. **Strengthen the scope.** The proof uses only p ≡ 1 (8) and p ≡ 1 (3). So (11) with constant 23/22 holds for **all p ≡ 1 (mod 24)**, which my check above confirms. Either state that, or say why 𝔐 is kept.
2. **Define 𝔐** in the note. Replace "At a hard prime" by "at p ≡ 1 (3)".
3. **Add the other attainment cases.** 7/6 is attained at p = 41, x = 18, triple (18, 24, 2952). 3/2 is attained at p = 5, x = 2. So all three constants are sharp, not just 23/22.

## 3. §13 sharp exponent (ξ < 1/6)

**Construction.** It needs gcd(a,b) = 1. The coprimality gcd(um−1, v) = 1 holds only because v | M | m. The note does enlarge M by 4uv, but the sentence "since gcd(a,b)=1" should cite that.

I verified the rest of the construction:
- For σ = −1: 4(x−αp) = −(p−1)/b.
- For σ = +1: 4(x−αp) = (pu/v+1)/b.
- p ≡ 1 (M).
- e ≡ 3 (4).
- The I seam identity 4Da²+1 = e·B₀. ✓

**Analytic part.**
- I checked the density input against the archived Montgomery–Vaughan draft (`sources/omega9/montgomery-mnt3.pdf`, Theorem 28.6, (28.30)). The statement is N₂(θ,Q,T) ≪ (Q²T)^{3(1−θ)/(2−θ)} log⁶, uniformly for 1/2 ≤ θ ≤ 1. That is exactly the form used here.
- Ordinary zero counting needs 2ξ+η < ν.
- Conductors R ≤ E need 6ξ+3η < 1.
- Conductors E < R ≪ E² need max_{w≤ν}[(12ξ+3η)w/(1+w) − w] < ξ. At η → 0 this is ξ(11w−1) < w(1+w). For 11w > 1 the worst case gives (1−3w)(1−2w)/6 > 0 when w ≤ 2ξ < 1/3. This step is what fixes the limit at 1/6, and it is correct.
- The multiplicity count of m with r | Q_m is ≪ R^{o(1)}(1+E/R), at most two roots per prime power. ✓
- The Siegel–Walfisz cutoff, the Mellin tail and the prime-power terms (Q_m√N = o(N) for ξ < 1/4) are all fine.

**Overlap.** A common prime for m and n needs gcd(Q_m,Q_n) | (u+v)(m−n). The total overlap is O(E² + N·E^{−2+o(1)}), which is negligible against N/(E log N). ✓

**Averaging leak.** There is none: the average over m is used only for the lower count, as the note says.

The GRH range ξ < 1/4 is correct (needs E² ≪ √N/log²N).

**Cosmetic:** the GRH pointer "(`STATUS.md` §1B, unrefereed)" is odd. Cite the hypothesis itself.

## 4. §11's use of FLOW: equation (10)

I checked (7) ⇔ (2i−1)/p < 1/(2r) < 2i/p < 1/(2r−1). I also checked that B₀ ≡ 3 (mod 4) forces min(r,i) ≥ 2 and min(r,i) < √p, so whole-slit deletion (15) kills every interlaced address.

Equation (10) follows from FLOW §9.2 (u > M or s > M) together with (2r−1)(2i−1) < p. The corollary (at most N^{1−ξ+o(1)} primes) then follows correctly from §11.1 at α = 1/2 with H ≍ N^{1−ξ}.

**Fix (local):** FLOW is itself a provisional, unreviewed z120 lane. §11's survivor statements and the §14.2 "FLOW survivors" paragraph should say "relative to FLOW §9.2 (unreviewed)". The theorems §§11.1–13 are independent of FLOW, and the note's Guide already says so.

## 5. §14.1 frame identity and radius theorem

**Frame identity.** By hand:
- K A^s H₀ = A^{(p+1)/2−s}, with H₀² = I.
- −H₀ B^{1/p} A^p H₀ = B^{1/p}.
So (13) holds, and the complement is (A^r B^{j/p})^{−1}.

**Radius theorem, both directions re-derived:**
- I, forward: (j,r,V) = (c, Da, a), with B₀b = pa+c and B₀e = 4Da²+1.
- II, forward: (a, Db, b).
- Converse: I returns at (g, ec−g, c, a′b′); II returns at (a, b, (a+b)/B₀, gr/b), using gcd(B₀, x) = 1.
- The range p/4 < rj ≤ (p−1)/2 is automatic, and H ≤ p/(4R₀) forces r ≥ R₀.

**Independent brute force.** For every prime p ≡ 1 (4) with 13 ≤ p < 1300 and H ∈ {1,2,3,5} (412 cases), I compared two sets:
- the triples produced by the seam-lemma outputs with j ≤ H and r ≤ (p−1)/2;
- the ET-enumerated set {I with c ≤ H} ∪ {II with min(a,b) ≤ H}, classified from all triples.

The sets were identical, with matching types, in all 412 cases. The test is not vacuous: for example p = 4801 at H = 1, 2, 4 gives 10, 17, 21 triples. As expected, 2521 has none at H = 1 and 193 has exactly one.

**§14.2.** I checked:
- D ≥ 3 in Type I at p ≡ 1 (8), via (−D/e) and e mod 8.
- The full-radius statement at hard primes.
- The three rescues, including the 2521 II triple (636, 70588, 5611746) with F = 111 and R = 32 = 2·112/7.
- The donor and the "j = 1 complete miss" at 2521, by replay.
- The survivor radius: h₀ < p/J₀ and L ≥ J₀/2 − O(1) give radius ≈ J₀/4.

The small-radius deduction leans on the census in STATUS §1F (Type A fails only at 193, 2521 and 66529 up to 2·10¹¹). That census is an inherited interface, and the note labels it correctly as such.

**Positive transfer.** I checked the parameter boxes against the sources:
- Theorem L's proof: a = u ≤ Y^{1/50}, b = kℓ, e ∈ (Y^{1/10}, Y^{1/8}], c = (a+b)/e, which gives c ∈ (Y^{3/8}, 2Y^{26/25}]. ✓
- The atoms in `paper/es-threequarter-note.tex`: u ∈ (K^{10}, x_j^{1/6}]. The triple is II with (a,b,c,D) = (s, u, v, w), so the atom is one of the two II coordinates. ✓

**Fix (local):** both of these are lower tails of the *atom counts inside the proofs* (Z_I ≤ a·t³ in the proof of Theorem L, and the atom family behind Theorem J). The bare theorem statements f_I, f_II ≥ c·L^{3/4} say nothing about the range of j. Cite "proof of Theorem L, the Z_I lower tail" and the corresponding J step explicitly. I did not verify that J's s = 3 lower tail is literally on these paper atoms; that is reliance.

## 6. §16 U₇ transfer

**§16.1.** I derived T = {4d mod F : d | (F+1)/2}, which needs k ≥ 3 so that the two 2-adic layers cover everything. I also checked the U₇/T symmetric difference exactly, for every F ≡ 7 (mod 8) below 4000: no failures. The reduction to shape (14) is fine: an endpoint divisible by 4 gives Type A, 8 | XY, and an endpoint of 1 or 2 is caught by (★).

**§16.2.**
- II test: uw ≡ −2u², so the test is u² ≡ 1 (mod S).
- I test: Dw⁴ ≡ −1.
- I checked c = u − 2(u²−1)/S ∈ (1, u), c odd, p = qS − 16D, that the residue 16D is T-only, the coexistence condition p ≡ 1 (S), and the prime-power remark.
- For the multi-link construction I checked the CRT, u ≡ ∓1, distinct V, 16D ≡ −1, and both halves of the splitting argument (h = 4d contradicts v₂ ≤ 1; then 4d′h < 8uL < S−1).
- The example p = 16559929 replays independently: both tuples satisfy (2), and no divisor of x is ≡ −1 (mod S).

**§16.3.** Parameters check out: S ≡ −1 (mod 2^k), u² ≡ 1, and q ∤ S·u·w via A ≡ 1 (mod q) and q > 10λ.

One potential gap I looked at closely is **not** a gap: when m shares primes with V, the extra condition is modulo 8Vm, so lcm(Q, 8Vm) ≥ Q·m/2^{k−3}. The Brun–Titchmarsh saving ≫ φ(m)/O(1) survives, and m is prime to S and q automatically. The loss estimate τ(2V)·(log log N)·(1/L + log N/S) = o(1) and the 1/A′ overlap removal are fine. The final count N/(log N)^{3+2δ+o(1)} is correct.

**§16.4.** Replayed independently: uu′ = 4S+1, both diagonals fail, both crossed V give both branches, and j = 1 fails completely at x.

## 7. §§1–7 and §17: what I checked

- **§1 and §3.** The fourth contraction never pays: h ≥ 2ijk > ijk and p ∤ h. For the §3 dichotomy I derived the logs (3 → −2, 2 → 1, 6 → −1, −1 → 5). At p = 1358281 I confirmed by direct divisor enumeration that **no** triple contains x = 339573; 9526441 has both types.
- **§5, spot checks.** The P-valuation argument, the abd/acd/bcd shape, deg(acd) ≤ 2, the identity f·(4bcd−1) = 1 + 4Pc²d, the unit structure λX^j with |j| ≤ 2, and the first I-bullet (c = 11a, F ∈ {1,3} fails at Y ≡ 2, 6 (mod 11)). The remaining II sub-cases and the §6 Hilbert/Chebotarev/Schur bookkeeping I only read.
- **§7 and §17.** I read these for structure only. The reduction is sound in outline: all variables except the last are fixed for each copy, and P is affine in the last variable. Floors become eventually-polynomial with a finite branch set, gcd valuations are frozen locally, and the problem reduces to §5 or to the (16) classification. For §17 I checked that both lists in (16) sum to 4/P, that they are non-integral in the stated orientations (A = 2 and A = 16), and the step |j| ≤ 1 for units modulo P = XYZ−X−Z, using FG = 1+YP and a leading-form argument.

  These are long, model-specific arguments. **Before "PROVED" for §7 and §17 reaches a master file, they need their own hostile review.** The scope caveats are stated honestly: bounded trees, one supplied input, no oracle, and "neither implication between the unrestricted prime predicates is refuted". BARRIER-SCOPED is the right class.
- **§§8–10.** I checked the (7) equivalence and the threshold arithmetic (h−1 generators). In §9 I checked the Jacobi transfer (ℓ/B₀) = (ℓ/p) (including ℓ = 2), the q-toggle argument for both classes, the entropies (0.900 and 1.040), the margin 1/4 − 5θ/4 − κ/2 ≈ 2·10⁻⁴ > 0, and the §10 resultant argument.

## 8. Triage and form (cosmetic, but relevant to the gate)

- **§§11–13 should not be HEADLINE.** They are clean, elementary-to-moderate theorems about where ES denominators can sit. They neither advance ES nor improve a listed record, and external priority is unchecked. The near-p/2 rigidity in particular is very likely folklore-adjacent: it follows in half a page from the ET parametrization. Under the AGENTS.md STATUS test, a reader of STATUS alone would miss nothing important.
- **Where they belong instead:**
  - FRONTIER §6 as a BARRIER-SCOPED line: retaining a denominator within O(p^{1−ξ}) of p/2 is possible at only N^{1−ξ+o(1)} primes, and the exponent is sharp for ξ < 1/6.
  - At most a ≤2-line §1D bullet, with "priority unchecked".
- **Proposed STATUS delta text, if kept:** say "p ≡ 1 (24)" (or keep 𝔐 deliberately), and keep "outside finitely many affine ET families (none at p ≡ 1 mod M_α)".
- **Notation overload hurts verification.** H is a window (§11), the radius (§14), a trace bound (§8), a polynomial (§6) and a frame (H_v). D, T and s are each reused in three or more senses. Rename locally, at least within §§11–14.
- **Label line:** list FLOW at `b880ef9ed` as *unreviewed*, and list the z79 proof-internal atom lower tails.

## 9. Replays run

All runs used `ulimit -v 1800000` and `timeout 600`, with my own code in `/tmp/cutsrev` only.
- The author script `scripts/z120_cuts.py` exits 0. Its output matches §15: 865 words, 154 misses and 479 hits, the 23929/83449 I-pairs, the 3361 toggle 99 → 1, all fan triples, and the 2521 j = 1 miss.
- My independent checks: §2 gap scans; the α = 1/3 control; the equality example and its first-hit H; the radius-theorem brute force (412 cases); the T/U₇ identity for F < 4000; the 1358281/9526441 test; and the §16.2 and §16.4 examples.

**Residual uncertainty:**
- Interfaces I did not verify: the prime ET parametrization and WINDSEMI §§1–2 completeness (prior reviewed); FLOW §9.2 (unreviewed); the z79 J/L atom lower tails; the Montgomery bound (checked against the draft only); and the census.
- The §5 II sub-cases, §6 exclusions, §7, §14.3 and §17 are not verified line by line.
