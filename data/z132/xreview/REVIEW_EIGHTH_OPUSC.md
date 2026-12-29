# Hostile cross-lab review: z132 EIGHTH at `d0e2ee4bf` (Opus, reviewer C)

Object: `notes/z132/EIGHTH.md` at `d0e2ee4bf` (the commit adds only this note, with no scripts or data). Compared against
`notes/z132/FIVE.md` at `df7bb0aa9` and ISLAND (1) at `d0e2ee4bf`. No literature or priority check was requested, and none was done.

**Verdict: ACCEPT-WITH-FIXES** (minor: wording and rigor of the presentation; I found no substantive error).
**Triage:** I agree with NULL for STATUS. At most it merits one FRONTIER §6 clause merged into the existing FIVE/ISLAND
retention line ("retaining 5px on the inverse-five residual branch needs y≫p^{1/8}; sharp under H"). STATUS delta: none.
I see no CLAIMED proof of ES and no major flaw.

## 1. What I checked, and how

All scratch work was done in `mktemp -d` (/tmp/rev8.*), with `uv`, `ulimit -v 4e6` and timeouts under 600 s, one process at a time.

1. **Symbolic algebra (sympy, exact).** Every identity in §§2–4 vanishes identically in (M,s,y):
   * (4): `Ad=(Y−1)²+T`, `20MsU=Y²−Y+T`, `Mm=Y²−(M+1)Y+T` and `5Tp=(…)(…)−T`;
   * `k=(1+dY)/5`, the level `4G(d−z)−p=(M+1)/5`, and `5de−(d−z)=5U`;
   * the payment (5) and the starting identity (1);
   * FIVE (2) with `L=5`, `B=5sz`: `J₀=20sz²`, `5GJ₀=B(dY−M)`, and `d(25G−B)/M=5sd²` (so `M|d(25G−B)` holds);
   * the factorization `J₀V=(2MB)²`;
   * the T-discriminant `[(M−1)²+4f]Y²+2[M−1−f(M+3)]Y+(1+f)²` and its Y-discriminant `−16f(M−f)²`;
   * `Φ(Y):=Y((Y−1)²+T)+A = 5Ak`.

   So the family really does satisfy the FIVE §1 criterion and pays by FIVE (4), without using FIVE's `a`. Fixing M and s is legitimate, because criterion (2) only needs `M≡14 mod 20` and integrality.
2. **§1 by hand.**
   * L>0 follows from `J₀>0`.
   * V>0 follows from `J₀V=(2MB)²`.
   * `4MB<5Y` gives `J₀,V≤(2MB)²<25Y²/4` and `M,B<5Y/4`.
   * Then `d=(J₀+5M)/L` and `m<20G=4(V+YB)/L`.
   * Explicitly, `d<(25/4)Y(Y+1)` and `m<30Y²`, so **`p<75Y⁴`**.

   The deduction is correct and elementary. It needs only FIVE §1 (the criterion and the factorization), not FIVE §2.
3. **Independent replay of §1 and the FIVE §1 criterion by brute force.** The universe was:
   * all primes `p<2·10⁵` with `p≡1 mod 30`;
   * every prime factor of `(5p+1)/6` congruent to 1 mod 5;
   * every divisor `m≡11 mod 20` of `5p+1`;
   * every odd y with `Y≡9 mod 20` and `Y<m`.

   That gives **8494 cases**. For each case I decided directly whether `(4C−1)/(pC)` (with C=5x) splits into two unit fractions, scanning all X in `(Q/n,2Q/n]`. This is independent of FIVE's divisor reduction. I then compared the result with the existence of (M,B) satisfying FIVE (2).
   * Mismatches: **0**.
   * Retaining cases: 2, namely `(p,m,y)=(124021,103351,177)` and `(167221,139351,167)`, both with d=6.
   * The largest value of `p/Y⁴` was `2.8·10⁻¹³`, far inside the bound.

   This is consistent with the bound but does not test it sharply: small-p retentions only occur at huge Y.
4. **Local data in §3, by hand.** I checked all four local prescriptions:
   * away from 2,3,5, `(6,1/72,0,1)`;
   * at 3, `(5,1/100,−5,0)`;
   * at 5, the Hensel root `s≡3 mod 25`, `M=6−4s≡19 mod 25`, `U=(37−24s)/5≡−7`;
   * at 2, `s≡7 mod 16`, `M≡6 mod 16`, `v₂(4Ms)=3`, `1+4Ms≡9 mod 16`.

   Each one gives `d,m,p` as stated, with `p=1`, unit values, `M≡14 mod 20`, `m,W≡11 mod 20`, `Y≡9 mod 20` and y odd. Both Hensel roots are simple. Integrality of `z,U,G,p,e` holds at every prime: the primes of 4Ms are all prescribed or "new" and handled.
5. **New-prime prescriptions.**
   * At `r|M`, the reductions `d≡4sz²`, `U≡z/5`, `m≡4sz−1` and `5p≡(4sz−1)4sz²−1` are correct. Each value of (6) excludes at most 3 classes of z, so `r>D` leaves room.
   * At `r|s`, with `y≡1 mod r²` (squarefree s) one gets `z≡0`, `d≡M`, `U≡M²/5`, `m≡−1`, `p≡−e`, and `bp+c≡c−be≠0` because s avoids the primes of `be−c`. Note `be−c≥e−J>0`.
   * At the remaining primes, the leading y-coefficients `1/M`, `1/(6A)`, `1/(20Ms)`, `1/(5T)` and `b/(5T(b+c))` are units. Since `deg<r`, there is no fixed divisor. The polynomials in (6) are pairwise non-proportional.
6. **Irreducibility.** The discriminant computation is correct (item 1). `f=5c/b−1≠0` because `(b,c)≠(5,1)` and `gcd(b,c)=1`. `M≠f` because `M>100J≥f`. The leading coefficient `(M−1)²+4f>0`. Hence Δ(Y) has two distinct roots, at least one nonzero, and `Δ(y²)` is not a square in ℚ(y). The conclusion is correct; the wording is imprecise (fix F3).
7. **§4 rigidity, by hand.**
   * The lift congruence `k|v+p^δah²` from ISLAND (1) uses `gcd(k,x)=gcd(p,x)=1`, and `p≡4sdU mod k`. Formula (7) is right, including `W=d/6 ⇒ 6^{b−j}d^{j−b}`.
   * Φ is strictly increasing for T>1/3, and `Φ(−1)=−4−4M²s(M−1)<0<Φ(0)=A`. So Φ is irreducible and its real root lies in (−1,0).
   * Since M and s are **fixed**, the field and the remainders are fixed. `|B₀(h²−r(Y))|≪Y²<k≍Y³` forces `h²=r(Y)` numerically. A quadratic remainder is then impossible by size.
   * The affine and constant cases split into "βy²+γ not a square in ℚ[y]", handled by a fresh nonsquare prime (this covers Pell-type solutions, which a pure identity argument would miss — correctly handled), and "κ or κY with κ a positive square".
   * The constant case is killed by the real sign: d>1, and `5U=Md+z>0` for **all** s≥1, so the note's "s sufficiently large" is not needed here.
   * The conjugate asymptotics are correct. Real root `→−1/M`. Complex roots `≈±i√T`, so `|d|,|U|≍T^{−1/2}`. `5U/d=M−θ(θ−1)/(4Ms)` tends to `M+M²` at the complex roots and to M at the real one. These force `i=j=0` for `|i|,|j|≤2` once s exceeds a bound depending on M. The ordering (M, then s large via HIT and squarefree density, then the y progression) is consistent.
   * The two exponent solutions (II: `b=1`; I: `l=1`) and the valuation arguments are correct. 6s is squarefree because s is a unit at 2 and 3, and y is odd.
   * The starting lift `F=G,u=dy` gives `a=d,v=1` with `1+dY=5k`.
8. **Rigidity stress test with no primality.** I took 27 structured instances (M≤194, s≤29 odd, y<6000) with gcd(x,k)=1, and enumerated all `av|x`, δ and `h<y` against `k|v+p^δah²`. Rivals with h<y appeared **only** at the smallest instance (`M=14,s=13,y=27`, 6 hits). The other 26 had none. This is consistent with §4, which needs prime W,U and large s and does not claim small cases.
9. **Sign and price versus FIVE.**
   * `(m/p)=(−5/m)=−1` for `m≡11 mod 20`, and the same for W.
   * With `p≡1 mod N`, N containing 840 and all integers ≤2J: `(b+c)|(bp+c)` since `b+c≤J+1≤2J`. The cofactor has symbol `(c/p)=+1`.
   * This matches FIVE §5's use of primitive pairs `bc≤J`. EIGHTH correctly omits FIVE §5's extra `4bc|N` because it makes no NF1 claim.
   * The price is bc, the level is `e=(M+1)/5`, and the sign is the Jacobi symbol at p. All are used consistently with FIVE.

**Not checked:**
* Schinzel H and Hilbert irreducibility themselves (I checked the standard density form as applicable: integer specializations in a progression, with the exceptional set of density zero).
* The existence of an actual all-prime instance. A bounded search (M<200, s<30, y<6000, with the local data only partly imposed) found none, which is expected at sizes m,W,U ~ 10¹²⁺ and p ~ 10²⁵⁺. This is not evidence either way.
* FIVE §§3–5 and PUSH beyond the cross-references above.

## 2. Line-by-line critique and required fixes

**F1 (§1, first line; minor).** The residues `169,289,529 mod 840` are `≡4 mod 5` and so incompatible with `p≡1 mod 5`. Write `p≡1,121,361 mod 840`, or say "Mordell-hard and ≡1 mod 5".

**F2 (§0 Label; minor).** §1 uses FIVE **§1** only (the criterion (2) and the factorization), not "§§1–2". §2 re-derives the FIVE §2 identity independently, which I confirmed. Fix the citation.

**F3 (§3 irreducibility; wording, not substance).**
* Replace "Since its leading coefficient is positive, it has at least one simple nonzero root" by: "its leading coefficient `(M−1)²+4f>0` and its discriminant are nonzero, so it has two distinct roots, at least one nonzero".
* Replace "This proves irreducibility in ℚ(T)[y] by Gauss's lemma" by the actual chain: the T-discriminant is not a square in ℚ(y), so the polynomial is irreducible in ℚ(y)[T]. Being monic in T, it is irreducible in ℚ[T,y]. Its leading y-coefficient is constant, so it is primitive over ℚ[T] and hence irreducible in ℚ(T)[y]. That last form is what HIT needs.

**F4 (§4 notation; minor).**
* "Work in the field of a root Y of A(5k)=Y((Y−1)²+T)+A=0" conflates the integer Y with the root. Use θ and `Φ(θ)=θ((θ−1)²+T)+A`, noting `Φ(Y)=5Ak`.
* The exponent letter `j` is used twice: for the W-exponent of v and in `d^iU^j`. The note admits this ("the exponent j here is local"). Rename the second pair, e.g. `d^αU^β`.
* "forces equality over ℚ" should read "forces the numerical equality `h²=r(Y)` for each large y".

**F5 (§4; precision).** The positivity of U at the real embedding holds for every s≥1. Only the conjugate comparison needs s large. Say so; it shortens the dependency list.

**F6 (§1; optional strengthening, recommended).**
* State the explicit constant `p<75Y⁴`.
* Make the PUSH remark quantitative: since `Y<m` and `d≪Y²<m²`, retention needs `5p+1=md≪m³`, i.e. `m≫p^{1/3}`. This replaces the vague "the small-m transfers in PUSH cannot pay this way".

**F7 (§0 prose; clarity).** "The lower bound fixes p, not excluding near squares" is cryptic. Say what is meant: the bound holds for each fixed p with no exceptional (near-square) p removed. Similarly, "not all tied divisors" in the next sentence needs a referent.

**F8 (Scope, add one clause).**
* The "only 5p+1 active" statement concerns negative Jacobi divisors of primitive shifts with `bc≤J`. It makes no claim about NF1 or other payment types, unlike FIVE §5, which needed `4bc|N`.
* §1 bounds only completions retaining 5px from representation (1) at the given (m,d,y). It does not bound the minimum over all levels or over other factorizations of 5p+1.

## 3. Challenges considered and dismissed

* *"Fixing M breaks FIVE's local data."* No. The rewritten data give the same `d,m,U,p` values (item 4), and the M-congruences at 2 and 5 are tied to the Hensel roots of s consistently.
* *"Pell solutions `h²=βy²+γ` survive §4."* They are excluded by the fresh-prime nonsquare classes chosen before H (item 7). This is the right mechanism, since an identity argument alone would not do it.
* *"κY with κ>0 passes the real sign test."* True. That is why the conjugate-ratio argument is needed, and it is correct.
* *"Sharpness is only for one p-shape."* Correctly scoped in §0 and in the Limit paragraph: e is fixed, and the result says nothing about a prescribed p.
* *"Is the §1 bound vacuous because retention never happens?"* No. The family exhibits retention with `y≍p^{1/8}` (identities verified exactly), and the brute force found two small retaining primes (item 3).

Reviewer: Claude Opus (cross-lab, hostile). No changes were made to the work. No merge, no external posting.
