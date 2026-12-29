# Hostile cross-lab review of z132 FIVE (Opus, reviewer C)

Target: `notes/z132/FIVE.md` at `19688fb61` (the only file in `git diff 471e59584..19688fb61`; no lane scripts or data were committed).
Reviewer: Claude Opus (side agent z132-rfivec). Author lane: Astra.

**Verdict: ACCEPT-WITH-FIXES.** No mathematical error found in §§1–4. All required fixes are about scope and presentation (below).
**Not a CLAIMED proof of ES**, and the note does not present it as one. Triage NULL and STATUS delta none: agreed.

## 0. What was checked, and how

Scratch: `/tmp/tmp.hwi2W6VAab` (mktemp -d). All runs used `uv run --offline --no-project`, `ulimit -v ≤3 GB`, one process each and ≤90 s.

| item | method | outcome |
|---|---|---|
| §1 criterion: proof, all steps incl. `R′<R`, `R′≠R`, B integral, converse, `J(5GL−YB)=(2MB)²`, `y=3` exclusion | by hand, line by line | correct |
| §1 criterion against direct splitting of `n/(pC)` | exhaustive splitting (every coprime `a,b` with `ab∣pC`, `n∣a+b`) compared with exhaustive solution sets of (2), as sets of R′ | (i) residual-branch primes `p<4·10⁵`: 1,100 `(p,m,y)` cases, all agree, **none** has any completion (123 at y=3); (ii) generalized hypotheses (`p≡1 (20)`, any `m≡11 (20)` dividing `5p+1`, Y∤G), `p<6·10⁴`: 6,817 cases agree, 1 nonempty; (iii) family (3) at prime p, `s,z≤12, a<80, p<10¹⁷`: 7/7 agree, each with exactly the (4) completion and no other |
| §2 identities (3),(4), `L=5,B=5sz,J=20sz²`, `A=zG`, `C²/R′=5sd²`, `x′=Ck′−R′`, `4G(d−z)−p=e`, `5de−(d−z)=5G/s` | sympy, symbolic in s,z,a | all identities hold |
| §3 substitutions `Rd`, `5R²U`, `Qm`, `5RQp`, `P−T=Q+1`; degrees 6,4,2,4 and leading coefficients | sympy | correct; total degree 64 confirmed |
| §3 irreducibility | by hand (interval and sign-change argument, rational roots with denominator dividing 3, negative real conjugate); plus exact checks for `(s,z)=(52903,183001),(101,1),(103,7)`: sympy `factor_list` of all 12 polynomials in a, and exact-rational endpoint, magnitude (>24RQ) and centre tests for all nine c | correct; all 12 irreducible; all interval claims hold |
| §3 local preparation | by hand at 2, 3, 5 and generic q (Hensel roots, `m=1/3`, `U` unit, `W=1/3≡3 (4)`, `e` integral); then a CRT build of s,z,a exactly as prescribed, checked on 40 members of the class | prescriptions consistent. With precision 2³,3³,5³ (q¹ for 7≤q≤97), all 40 members satisfy every stated outcome: U,p,e,W integral, `m,W≡11 (20)`, `p≡1 (840)`, `p≡1 mod q` and all 12 list values units at every q<100, `y≡±3 (10)`, `y≡1 (s)`, `Y<m`. Precision 2² fails, as expected ("sufficient finite precision") |
| §3 price-five rigidity (only 5p+1 active for `bc≤5`) | by hand (reciprocity; 2,3,5 positive; the 10 pairs `(b,c)` enumerated) | correct. No numerical instance with all 12 primes (infeasible) |
| §4 lock: derivation of (6), K-reduction, size step, conjugate-ratio lemma, the II/I square cases | by hand | correct (details in §1 below) |
| §4 classification | exact arithmetic in `K=ℚ[D]/(DH(D)+1)`, for `(s,z)=(52903,183001)` and `(101,1)`: all `(a₀,v₀,b,c,f,g,δ)` tuples, classifying (7) as constant, multiple of H(D), or neither | constants occur exactly at the two predicted exponent patterns and are all negative. H-multiples occur exactly at II `b=1`, rest 0 (values `6v₀/a₀`; the squares are 1, 4, 9, 36, all ≥1) and I `g=1`, rest 0 (values `v₀/(4s a₀)`, always with negative 2-adic valuation). Matches the note |
| §4 lock, raw definition, no use of (6) or of K | for every `F∣x`, `A∣x/F`, `T∈{1,p}`: a debt `h<y` exists iff the least residue of `−T(4FA²)⁻¹ mod k` is a square below Y. This is exact, because `h²<Y<k` | **0 hits with h<y** in 2,853 instances (s=52903, z=183001, local class at 2,3,5,7, W and U prime) and in 1,631 instances (s=763234903, z=37038001, also z≡0 mod 11·13). No fresh-prime congruences were imposed, so these are stronger than the note needs. Starting lift (debt y) verified each time; (4) verified as an exact ES identity each time |
| genuine residual-branch prime | search in the same class | `a=232006695346` (s=52903, z=183001): p (103 digits), m, W, U all prime; `p≡1 (840)`, `m≡W≡11 (20)`; lock 0 hits over 486 tuples; (4) valid. The eight list primes (5) were not imposed |

**Not checked:** the Schinzel-H application itself, beyond the absence of fixed prime divisors and irreducibility; any instance satisfying all 12 primality conditions; priority or novelty of (4) as an ES identity; the PUSH, WILD and SMALL inputs, beyond reading the interfaces used; the effective size of "large a".

## 1. Substantive audit and challenges

**§1.** The reduction to `rt∣C, n∣pt+r` and its restatement `R′∣C², n∣p+4R′` are correct. I checked both directions of the `rt∣C ⇔ R′∣C²` step. For `R′≥R`, strict negativity forces `r=C, t=1, dY=C+1`, which is false mod d. Equality would need `Y∣G`, hence `Y∣m`, which is impossible because Y≡4 and every divisor of m is ≡1 mod 5. The residue facts used for integrality of A are `d≡6, Y≡9, dY≡M≡14 (20)`; they are correct, with `M≡14` from `k′≡3 (4)` (`k′≡−p mod 4`). The bound `M<5Y/(4B)` together with `M≥14` gives no completion at y=3. This is correct, but only under the §1 hypotheses.

**§2.** Correct. I note that (4) is simply a three-parameter polynomial ES identity valid for all integral parameter values (prime p or not). The novelty lies in its interface with the inverse-price-five lift, not in the identity. This is consistent with the note's NULL triage.

**§3.** I checked every local value by hand and by machine:
* the 5-adic root `s≡3 (25)`, `f′≡2`;
* the 2-adic root with `m=3`, `W=1/3`;
* `y=0` at 3. This is allowed, since nothing requires `3∤y`; `(G,y)=1` uses only s and U.

Exceptional primes q>100 not in the modulus (q∣z, or q=s) are handled correctly by the reductions given. The integrality of the polynomials in the progression variable ("expand at the representative") is correct once the modulus contains enough powers of 2, 3 and 5.

**§4: attempts to break the lock.**
1. *Missed coefficient.* F does not appear in (6) (`F=x/(AV)`). The enumeration over `A,V` with `AV∣x` is therefore complete, given that x=6sWU is squarefree with five distinct primes (needs `s∉{2,3}`, and W, U large). A is allowed to be any divisor, not only the exact gcd. This is a superset, so the exclusion is stronger. **Confirmed.**
2. *Unforced congruence.* The derivation needs:
   * `p≡4sdU (k)` (exact: `p=4x−k`, `x=sUd`);
   * `gcd(k,x)=1` (because `x<p`);
   * U reduced in K. I verified `U−(Q−1−D)/(5R)≡0 mod DH+1` symbolically.

   Clearing the denominator B₀ needs only `A(4sdU)^δ` to be a unit mod k, not B₀. **No unforced step found.**
3. *Borderline Type I entries.* The tuples `a₀=1, v₀=s` (value 1/4, i.e. h=y/2) and `a₀=s, v₀=1` (value `1/(4s²)`, i.e. h=y/(2s)) are genuine rational squares below 1. They are excluded **only** by y odd. The 2-adic argument in the note covers them. They should be named explicitly, since they are the one place where a hypothesis is sharp. They are the analogue of PUSH §1's even-y remark.
4. *Sporadic Pell-type coincidences* `h²=l(d)` for non-square l are correctly removed by the fresh-prime congruences. Empirically none occurred in 4,484 instances even without those congruences.
5. *Size step.* `k≍Rd²/5` against `B₀(Y+|l|)=O(d)` is correct. The threshold is ineffective but harmless for an infinitude statement.

**Challenge on framing.** The construction shows that the residual branch of z127 WILD / PUSH §6 is *not* an obstruction class for ordinary ES. This holds already unconditionally at the level of the identity, since (3)–(4) solve ES whenever the parameters are integral. H only places the primes in the rigid branch. The note says this, but §0 could make clear that the payment is unconditional for each such p and that H is used only for existence of the rigid primes. Nothing here bears on primes outside the image of (3).

## 2. Required fixes (by location)

1. **§1 line "This is the [PUSH §1](PUSH.md) full-credit lift"**: `notes/z132/PUSH.md` does not exist at `19688fb61`. It lives on the sibling branch `side-agent/z132-push`, which is not an ancestor. Either land PUSH first or pin the commit.
2. **§3 Theorem statement and §0 Result**: the lock holds on the sub-progression that includes the fresh-prime congruences of §4. Today this is only mentioned at the end of the §3 proof. Put it in the theorem statement, e.g. "for a in a fixed progression (incl. §4's extra congruences)".
3. **§0 Label**: split it as follows.
   * §4's lock argument is elementary for every large a in that progression with `s,W,U` prime and y odd.
   * H is needed only for the supply of the rigid primes.
   * The (4) payment is unconditional wherever the parameters are integral.
4. **§0 "impossible at y=3, with no size hypothesis"**: add "under the §1 residual hypotheses, for the lift (1)".
5. **§4**:
   * State explicitly that F is eliminated (`F=x/(AV)`) and that A need not be the exact gcd.
   * State `s∉{2,3}` where `x=6sWU` is said to be squarefree.
   * Name the two borderline Type I squares (1/4 and `1/(4s²)`) excluded only by y odd.
   * Optionally drop the vacuous "nonsquare constant" case (all constants are negative).
6. **Notation** (form): the following symbols are overloaded and should be renamed in §4 or §3:
   * A (§1 difference vs §4 gcd);
   * H (Schinzel vs H(D));
   * c (shift constant, cubic constant, U-exponent);
   * R (already flagged).
7. **Review line**: cite this review and the others at the final reviewed commit.

## 3. Triage

NULL for STATUS, as proposed. This is a conditional rigid-prime family with an unconditional polynomial payment and a scoped partial transfer. STATUS delta: none. Optionally, a FRONTIER §6 note that the inverse-price-five residual branch (WILD §2 / PUSH §6) is paid on the image of (3), so that branch alone is not an obstruction.
