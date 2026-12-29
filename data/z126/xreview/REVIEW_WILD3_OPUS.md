# Hostile cross-lab review of `notes/z126/WILD3.md` (at 1f51cacba)

Reviewer: Claude Opus (Pi side agent z126-rwild3). Author lab: Astra (GPT). Object: `git show 1f51cacba:notes/z126/WILD3.md`
(171 lines). The diff `c284767f2..1f51cacba` touches only this note: no scripts and no data to replay.

**Verdict: ACCEPT-WITH-FIXES.** The fixes are minor: scope, wording and form. I found no mathematical error in
Theorems A and C or in Lemma B. Every step I checked can be filled in with standard arguments. Several steps are written
at sketch density (§2's `u>R⁴` range, the tail in (3), the clean-scale PNT, §5's freezing), but none hides a gap that I
could find. **No CLAIMED proof of ES. No major flaw.**

**Triage:** BARRIER-BROAD. It extends the "B1 with oracles" line (`Z53_NONCRTLOGIC.md` Thms A/T, FRONTIER §6 z53 line)
and the prime-argument oracle exclusion of `notes/z108/NUMERATOR.md` §4. Those notes explicitly leave "calls at
arbitrary composites" open. WILD3 closes that case for bounded trees whose queries are affine in p and whose witness
choice is adversarial. Suggested placement:
* one FRONTIER §3 extension of the B1/oracle entry, merged and not stacked;
* one §4 checklist question: "If the argument uses ES witnesses at smaller inputs, does it use more than a bounded tree
  with adversarially chosen witnesses (e.g. a loaded hypothesis, a least-witness rule, or a p-dependent loop length)?".

**STATUS delta:** none (agree).

## 1. What is claimed (restated precisely)
* **Thm A.** There is a profinite unit α ≡ 1 (840), nonsquare at one large prime L and square elsewhere, that avoids
  every atom of the seven ET rows. Every nonzero F∈ℤ[P] has `F(α_l)` nonzero, and a unit for almost all l. For every
  affine `Q=(AP+B)/C` (A,C>0, B≠0) integral at α and every m≥1 there are infinitely many polynomial triples for m/Q that
  are valid on finite-modulus classes through α:
  * shape (1), strict Type II, except when m is odd and Q(α) is even;
  * shape (2), strict Type I, when Q(α) is a unit at 2m.
* **Lemma B.** An averaged mixed-period bound at donor primes r ≡ −1 (M).
* **Thm C.** Fix a finite adaptive tree before p. It may use p, the least nonresidue, field operations, floor, gcd,
  modular inverses, arbitrary branch tests, ES-witness oracle calls at any formed q<p with adversarial choice, and
  polynomial-root output predictions. Then on a progression of soluble primes with that least nonresidue it fails
  against a legitimate oracle.
* **Cor D.** Adding factorization, CONDITIONAL on H.

## 2. Hand checks, line by line

### §1 (sterile profile, distortion argument)
* **V-bookkeeping.** This is a constant-D version of `notes/z111/BLIND.md` §3, which I re-read.
  * The q-part of V equals `D²w_q²`, because once q is next every prime of `h=[u,v]` is revealed, so the product in (4)
    is empty. Hence V≤1 gives `w_q≤1/D`. ✓
  * Terms with q | h have Haar mean equal to their old weight divided by D (the indicator of one class mod `q^j`
    replaces `D/φ(q^j)`). Markov then bounds the exceptional set by 1/D. ✓
  * The good set at odd q, taking squares, is ≥ 1/2−1/32−1/32−1/8 = 5/16, so the density is ≤ 16/5 < D. At 2 (which
    is handled by the 840 conditioning) it is ≥ 1/16, so the density is ≤ 16 ≤ D. ✓
* **Tail ≪ log^K(3Y)/Y.**
  * I checked the Euler factor at `l^j∥u`: `Σ_i W(l^{max(i,j)})/W(l^j) = j+1+1/(l−1)`. ✓
  * The off-u product is ≪(log q)^{O(D)}. ✓
  * `2N N ≤ N²+N²`. ✓
  * The dyadic use of (3) with `D^ω ≤ τ^5` gives polylog/Q per block. ✓
* **Law (5).**
  * Ordinary sampling multiplies residue probabilities by ≤D per prime, so C₀ is unchanged. ✓
  * Conditioning on events of probability >1/2, or on positive-probability finite digits, multiplies C₀ by a finite
    factor. ✓
  * The law stays absolutely continuous, so the finite-valuation partition used for F before activation is legitimate. ✓
* **Atoms with u∈{1,4} cannot hit.**
  * α ≡ 1 (8) and α_r is a square, so α mod `r^a` or `4r^a` is a square class, and ET atoms contain no unit square. ✓
  * Remark, not an error: more generally no atom whose period is prime to L can hit, so H could be restricted to L | u.
    The overcount is harmless.
* **Reduction to coprime (a,b) in I4/II1.** e is a unit mod 4ab, so e | (a+b)/g. Then the atom of (a,b,e) is contained
  in the atom of (a/g, b/g, e), whose period 4ab/g² divides 4ab. The union is preserved, so avoidance of the reduced list
  is avoidance of all. ✓
* **Compactness.** The supports are nested, every needed condition is clopen, and the donor condition "α_r ∈ the digit
  list" is clopen. Each planting yields one u: which digit is not fixed, but every digit is a donor. ✓

### §2 (Lemma B)
* **Row list (7) against the z78 table / BLIND §2 counts.**
  * I1: `τ(4a²d+1)`. With r|d this is `4rA²d+1`; with r|a it is `4r²A²d+1`, where u=4Ad. ✓
  * I4/II1: `τ(a+b)`. With r|a this is `rA+b`, where u=4Ab. A=b forces A=b=1, i.e. u=4, which is omitted. ✓
  * II2: `τ₃((ru+1)/4) ≤ τ(ru+1)²`. Here u=1 is exactly the `τ(r+1)` blow-up, and it is omitted. ✓
  * I2/I3/II3: `τ₃(·)2^ω`, which costs polylog per r. ✓
* **Constants F(−1).** They are `1−u`, `b−A`, `1−4A²d`, `1+4A²d`, all nonzero on the reduced lists. ✓
* **Root counts after dividing by g=(M,F(−1)).** For the linear forms the coefficients are coprime after division. I
  checked the l-adic split `v_l(F(−1))` ≥ or < `v_l(M)`. ✓ For `4A²d(Mt−1)²+1`:
  * at l | Ad (off M) the form is ≡1, so there are no roots;
  * at 2 it is odd;
  * at l | M with l | F(−1) the derivative at −1, `−8A²d`, is a unit, so there is ≤1 Hensel root;
  * otherwise the form is constant ≢0, so there are no roots;
  * off 2AdM the discriminant `−16A²dM²` is a unit, so there are ≤2 roots. ✓
* **Exponent ≥2 terms.** Cauchy plus `Σ_{r~R}Σ_{r²|n}1/n ≪ polylog/R` give `√R polylog`, which is ≪ R/M because M=R^{o(1)}. ✓
* **Range u>R⁴.**
  * The larger split variable is ≥R². ✓
  * The values are bounded by fixed powers of that variable. ✓
  * The slope r in rA+b is harmless because r∤b. ✓
  * The Rankin-tail restoration matches BLIND §2. ✓
* **Exponent bookkeeping.** All log exponents are absolute: they depend on D=32 and fixed τ-powers, not on M, J or the
  history. ✓

### §3 (donor planting)
* **Identities.** (1): `muvd=v(r+1)=Q+u+v`, and `1/(uvd)+1/(Qud)+1/(Qvd)=m/Q`. (2): `1/(Qrd)+1/(rcd)+1/(cd) =
  (c+Qce)/(Qrcd) = m/Q`. ✓ (Replay §3.)
* **Strictness in (1).**
  * u is prime to every prime ≤T. Its primes lie beyond T, where AP+B is active, so they are nonzero.
  * `v_s(r+1)=v_s(m)` for s∈S gives `v_s(d)=0`.
  * Odd s∤m with r≢−1 (s) gives s∤d.
  * `(Q,u)=(Q,d)=1` and `rv=Q+u` give `(Q,v)=1`. ✓
  * Parity exception: with m odd and Q even, `muvd` is odd while `Q+u+v` is even, so no strict (1) exists. ✓
  * These progressions are mutually consistent with r≡−1 (mhM). ✓
* **Strictness in (2).**
  * `e≡h≡−Q⁻¹ (m)` via l_i≡1 (m) gives m | Qe+1.
  * r | Qe+1 follows from the digit.
  * `(Q,d)=1` because d | Qe+1. r∤Q.
  * The primes of c=(r+1)/e lie either in S, which is excluded by r≢−1 (s), or beyond T, where they are active. ✓
* **Digits (9).**
  * Type (1): Q≡−u ⇔ P≡−(Cu+B)/A. ✓ Type (2): Q≡−1/e ⇔ P≡−(C+Be)/(Ae). ✓
  * They are distinct and reduced, because the heights are R^{o(1)}, the maps are injective and s∥numerator makes them
    nonzero. ✓
* **Square digits.**
  * s∥(Ch+B) and u≡h (s²) give s∥(Cu+B). s does not divide A, e or the r-modulus.
  * So the Kronecker character `(−A(Cu+B)/·)` (resp. with the e factor) has s in its conductor and is nonconstant on
    the progression. The PNT then gives about half the primes for each digit, and averaging gives a fraction ≥1/3 of
    primes with ≥k^J/4 square digits. ✓
* **Consistency check (mine, not in the note).**
  * For m=4 and r≡−1 (4u), the class −u is always a nonsquare mod r (Replay §3: 4898/4898).
  * So (1) needs Q(α_r) to be a nonsquare while α_r is a square. This is possible only because B≠0, which confirms the
    note's F2 remark that "the nonzero intercept is essential".
  * With B=0 it would contradict sterility, as it must.
* **Clean-scale PNT.**
  * The Landau–Page argument matches `notes/z79/WILD_ES.md` §8: 2c<c_P, the same character is forced forever, and its
    zeros are bounded away from 1. ✓
  * With R=exp((log U)²), the truncation height H=U gives error `R(log R)²e^{−√log R}`. Zeros in the box contribute
    ≤`R e^{−c√log R}` times `Σ1/|ρ| ≪ log²`.
  * The moduli are ≤`exp(C₁(log R)^{1/4}) = exp(C₁(log U)^{1/2}) ≤ U`. ✓
  * The main term dominates. ✓

### §4 (placement cost and exponents)
* **Hit probability at r.**
  * It is ≤`Σ_E C₀W(u)·4/(k^J r^{a−1}) = O(C₀H(r)/k^J)`. The r-draw is uniform over a deterministic digit set
    independent of the history, so there is no correlation issue. ✓
  * Averaging over the good r: `Σ_good H ≤ (R/M)log^K R` and #good ≫ R/(M log R). This gives
    `O(C₀ log^{K+1}R/k^J)`. ✓
* **New potential.**
  * The expectation is ≤ C₀·O(R/k^J)·(empty-history tail beyond r, `≪log^K R/R`), which is `O(C₀ log^K R/k^J)`.
  * This bounds the **whole** post-r potential afresh, so no slack is needed in V≤1. ✓ (I first suspected an
    accumulating-slack gap here; it does not exist.)
* **Exponents.**
  * `k^J ≈ (log R)^{J/4}`, and J>4(K+3) leaves the costs `≪C₀(log R)^{−2}`. ✓
  * C₀, h, T and the l_i are fixed before R, and clean R are unbounded. ✓
* **Distinctness of triples.** The Q-slot ratio is `(Q+u)/(ru)`, so the triples are distinct as functions. In (2) the
  ratio is r. ✓

### §5 (Thm C)
* **Freezing.**
  * Floors reduce to the polynomial part plus a fixed correction.
  * A nonpolynomial rational function is eventually nonintegral: multiply by the denominator N of the polynomial part,
    and the proper part tends to 0 without vanishing.
  * The gcd is bounded by the Bézout constant and is therefore fixed by congruences.
  * The Bézout inverse argument works.
  * So every growing valid query is affine with B≠0, since an integral rational multiple of p is ≥p. ✓
  * The witness components (v, d) are affine and integral at α, so they are themselves covered by Thm A when they are
    re-queried. ✓
* **Blocking.**
  * I checked ET Prop 1.9 in `sources/elsholtz-tao-1107.1010.pdf`, pp. 7–8: "all sufficiently large primes … lie in
    one of a **finite number** of residue classes". This finiteness is exactly what the Dirichlet-plus-sterility
    contradiction needs. ✓
  * Factors of T-degree ≥2 are blocked: Hilbert gives irreducibility and Jordan gives a derangement, so Chebotarev
    gives a prime ℓ with no root mod ℓ, avoiding the leading coefficient. ✓
  * Arbitrary branch tests only select among finitely many blocked paths. ✓
  * The planted target `u=1, d=(f+1)/4, v=(p+1)/f` gives `4vd = v(f+1) = p+1+v`. ✓
  * The fresh primes f and ℓ are >L, so the least nonresidue is unchanged (p≡1 (8), reciprocity). ✓

### §6 (Cor D)
I checked the structure only. It is the formal-prime mechanism of Z53/POINTWISE_SIZE at α, with contents finite by A.
Using a general u for the ★ planting so that h(−u)≠0 is a sensible correction of the u=1 choice. I found no
fixed-prime-divisor issue (primitive h, the modulus covers the primes up to Σdeg).

## 3. Required fixes (minor)
1. **§0 Result** is three sentences; AGENTS asks for one. Compress it. Put "adversarial witness choice" into the Result
   itself, not only the Scope.
2. **§0 Scope: loaded induction.** Add a sentence that strengthened (loaded) induction hypotheses are excluded only when
   the property Π is satisfied by the donor shapes (1)/(2). Those shapes are strict Type II/I with u,d (resp. r,c,e)
   constant, so many natural Π are covered. Witness *selection rules* (least witness, extremal denominators) and
   p-dependent loop lengths are not covered.
3. **§5, "lower segment soluble" remark.** The precondition must concern numerator 4, or only the numerators that the
   induction itself proves. With m=8 in the list it can never hold (8/11, 8/17), so as written the remark is
   vacuous for such lists.
4. **§2 Lemma B.** State that the sum in (6) runs over **all integers** r≡−1 (M) in (R,2R], bounding H by its divisor
   majorant, or over primes with this majorant. The proof uses integers.
5. **§2.** Cite the N_m divisor bounds per row explicitly (`notes/z111/BLIND.md` §2 bullet list), next to the z78 table.
6. **§6.** The phrase "A's **nonsquare** profile" is unclear. Write "the profile α of Thm A (nonsquare at L)".
7. **§0 Review line.** Point to this file once it is merged.

Optional:
* Note that H may be restricted to periods divisible by L, because α is square elsewhere.
* Remark that m=4 forces Q(α_r) to be a nonsquare at donor primes. This is the precise reason B≠0 is needed.

## 4. Replays (scratch `mktemp -d`, `ulimit -v 1000000`, `timeout 90`, uv, one process, under 90 s each)
* **Identities and strictness**, with random A,B,C,m,u,e and actual primes r and integers P≈10⁶:
  * (1) holds on 2516 instances, with 0 cases where `(Q,u)=(Q,d)=1` but `(Q,v)>1`;
  * the parity exception is confirmed (`uvd` is even whenever m is odd and Q is even);
  * (2) holds on 135 instances. All with exact Fraction checks.
* **Square-class consistency (m=4):** −u is a nonsquare mod r for every prime r≡−1 (4u), u<60: 4898/4898.
* **Lemma B sanity** (small scale, heuristic only): M = 3³·5²·7·11, r prime ≡−1 (M) in (10⁷,2·10⁷], 23 primes, against
  23 random primes in the same range:

  | quantity | progression mean | random mean |
  |---|---|---|
  | `τ(r+1)` (u=1) | 286 | 29 |
  | `Σ_{2≤u≤120} τ(ru+1)/u` | 69.1 | 87.1 |
  | `Σ τ(rA+b)/(Ab)`, coprime A≠b<30 | 134.5 | 171.0 |

  The predicted u=1 blow-up appears and there is no inflation for the retained rows, consistent with the omission of
  u∈{1,4} and with (6).

## 5. Coverage and what was not checked
* **Fully hand-checked at proof-sketch level:** §0–§4 (Thm A, Lemma B, sterile profile, donor construction, exponents),
  including the inherited inputs as used: the z78 §6 table, the BLIND §§2–3 mechanism, ET Prop 1.9 (wording in the
  PDF) and the z79 §8 clean scales.
* **Main deductions checked:** §5.
* **Structure only:** §6.
* **Not re-verified:**
  * BLIND's moment proof itself (inherited and cross-reviewed in z111);
  * ET Props 1.6/1.9 proofs and the square-class exclusion for every row;
  * the elementary Landreau-type divisor inequality (standard; stated in BLIND §2);
  * the full details of the u>R⁴ tail restoration and of the explicit-formula bookkeeping beyond what is written above;
  * the Hilbert/Chebotarev step beyond the logic;
  * all of Cor D's H-application details.
* The Lemma B numerics are a small-scale heuristic, not a test of the asymptotic.
