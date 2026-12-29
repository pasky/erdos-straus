# REVIEW_MICRO_OPUSD — hostile cross-lab review of z131 MICRO §§5–6 at `3a11f0c74`

Reviewer: Claude Opus (Pi side agent z131-rmicrod). Author: Astra. Object: `git show 3a11f0c74:notes/z131/MICRO.md`.
The diff `cace352f9..3a11f0c74` touches only `notes/z131/MICRO.md`: one Scope sentence, the "tied test" paragraphs of §5 and the new §6. There are no
new scripts or data. As instructed, §§1–4 and the first paragraph of §5 are treated as earlier lemmas. I re-checked only the numerical margins of §4
that §6 modifies.

**Verdict: ACCEPT-WITH-FIXES.** No CLAIMED proof, no major flaw, no service issue. Triage NULL for STATUS (agree), STATUS delta none.
§5's identity and logic are correct, but its content is the classical Type II debt-one divisor criterion. The note should say so and must not present
it as a new necessary condition. §6 is a correct, rescaled restatement of TWO §3, conditional on HEIR (1). Its label and onset need tightening.

## 1. §5, the "tied test"

**Identity, checked by hand.** Put B=4g, b=Bz and N_b=p+4gz². Then F=b²+4pg=4g·N_b. Suppose n|N_b and n=bj−1. Then:
* n·4x = n(p+k) = pn+N_b = 4gz(pj+z). Since n=4gzj−1 we have (n,gz)=1, so n|pj+z and x=gzV with nV=pj+z.
* V+z = (pj+z+z(4gzj−1))/n = j·N_b/n = jk.
* Hence 4/p−1/x = k/(pgzV) = (V+z)/(pgzVj) = 1/(pgzj)+1/(pgVj). ✓
* k ≡ 3 mod 4 holds because N_b≡p≡1 and n≡3 mod 4. This also shows n≠N_b.
* 0<k<p holds because 4gz²<p(4gz−2). It needs only z<p, and z<b<p.
* q∤4g holds because q>Q=32X/P is large. So every product of distinct q divides N_b. ✓

**Replay.** `uv`, `ulimit -v 2000000`, `timeout 85`, `mktemp -d` scratch. I took the first 60 primes ≡{1,121,169,289,361,529} mod 840,
g∈{1,2,3,5,7,11} and 1≤z≤24. That is 48,085 divisors of N_b, of which 553 satisfy n≡−1 mod 4gz. For all 553, every claim of the paragraph (k range,
k mod 4, V integral, x=gzV, kj=V+z, the exact Fraction identity) holds. 0 failures. Note that the identity holds for any g,z≥1 and any p≡1 mod 4, so
it needs neither primality nor B|b.

**Novelty.** In SIGN §1's data this is the Type II lift T=p, G=g, u=z, k=N_b/n. It has d=(z,x/g)=(z,zV)=z, so its debt is u/d=1. SIGN §1 already
says "Debt 1 suffices for ES". The divisor form (a divisor ≡−1 mod 4cd of p+4c²d) is the classical Elsholtz–Tao Type II parametrisation, cf.
FRONTIER §2 / `CONDITIONAL_ES.md` §1. So the second display line of §5 is just "¬ES(p) ⇒ no debt-one Type II lift at (g,z)". This holds for **every**
z≥1 and every g, whatever (M), Q_b or the multiplicity. The only non-classical content is the first display line: under ¬(1), the high-multiplicity
set carries incidence mass ≥(X/2)l^−.07001. The juxtaposition says that this mass sits on N_b's whose divisors avoid −1 mod b, which is true but is
not new.

**Logic of the first line, checked.**
* B|b restriction. m≡−1 mod 4g, so B is a unit mod m, and z ↦ Bz is a bijection on roots. In the CRT cosine bound z_r becomes B⁻¹z_r, still a
  fixed unit root, so averaging over q still gives cos² mean 1/2. The normalized length of the z-interval is X/(Bm)≥1/(64B). Erdős–Turán with o(1)
  discrepancy still gives ≫2^J roots.
* Slack. The §2 exponent is −1+τa(1−log a+log(1−δ)) = −0.0699920 (replayed). That is 1.8·10⁻⁵ above −.07001, which absorbs the constant 1/B. ✓
* Restriction. §§3–4 are upper bounds and exceptional-set counts in the ambient ν over all b, and the restricted supply is compared in the same ν. So
  restriction is legitimate. The second and third rows also survive 4g|b: (b,V)=1 still holds because a common prime would divide p; V is odd; e and
  the columns are M-primes, unaffected by the factor 4g.
* Hence restricted (M) ⇒ (1) with B|b, so ¬(1) ⇒ ∑_{B|b,Q_b≤l^.053}I_b<Xl^−.07002. With the restricted (2) this gives the displayed (X/2)l^−.07001,
  for l^.00001≥2. That is asymptotic only, consistent with "no effective onset". ✓

**Entropy sentence, misleading.** "Even l^.053 distinct q are far short of the entropy…" is true at the threshold. But the alternative set is
Q_b>l^.053, and at X=L^1000 Q_b can reach ≍L/l = X^.001/l, which is ≫ log₂φ(b) ≈ 1.44l. In that range counting does **not** exclude covering −1
mod b by subset products. The phrase invites the reader to think the high-multiplicity alternative is entropy-poor. The window l^.053<Q_b<1.44l is
entropy-poor; beyond it, counting is silent. ("No coverage assumption is made" is correct.)

## 2. §6, inheritance

Checked against TWO §3 (`1f084f40f`), TWIST §4 and HEIR §§1–3 (`a0563abc2`; HEIR is unchanged since TWIST's pin `d876f4ba8`), CORREL §5 (4a)/(4b)
and the tail estimate (`48288297a`), and COVER §2 (`d0f247406`).

* **Parameters.** R′=⌊.04 log w/log log w⌋ and j≤⌊(log w)²⌋ match TWIST §4's R′ and S′ at L′=w. M′₁ is a product of bank primes only (HEIR (2)), so
  it can be made coprime to n by avoiding n's primes in the bank draw. log M′₁=O(w^.8(log w)⁴)=o(w), so M′₁≤l^.001. COVER §2 is uniform over all
  D≤L^K, K=2 (by a union bound over inverse multipliers). So choosing the bank **after** (b,s) is legitimate. ✓
* **Scale independence.** HEIR §3 needs:
  * normalized lengths X′_{i+1}/(M′_{i+1}n_i)≥exp(−.002J′_i), which depend only on ratios;
  * frequency ranges in J′_i;
  * bank GRH errors at moduli ≤exp(.02N′_i) with prime scales w³⁰ and w⁴⁰, never conductor p;
  * the CHARGE upper bounds, which only improve at smaller X. k≥p/X^{1+o(1)}≥p^{.95−o(1)}.
  
  "log X′_i=l+O(w+w^.8)" is correct but should read l−O(w). ✓
* **Margins after adding (4a) (replayed numerically).**
  * min f=0.127279. After rounding, .307·.006, .00004 and .307η it is still 0.125353>.124.
  * min(σ−D(ρ))=0.15171 at ρ=.4749, so S l^{−D(ρ)−.00011}/2 still ≫l^.14.
  * The bad-pair exponent becomes .00016 against 0.129328 (= 1−2^−.45−.2λ, matching the note). ✓
* **The (4a) modification is unnecessary (not wrong).** Bank avoidance needs only the count of n's primes in (w³⁰,2w³⁰] and (w⁴⁰,2w⁴⁰] to be
  o(w³⁰/log w). These bands are far below l¹⁹, the bottom of CORREL's tested range P₀. CORREL §5's tail estimate already gives o(w) such primes
  outside O(X l^−2) b, **simultaneously for all s**, with no change to the test. The (4a) insistence only pins primes in P₀∖M; it is a valid but
  roundabout route to ω(n)=(ρ+o(1))w. The charge "(5) with β=2−o(1)" is fine. No union over s is needed, since the tail estimate is simultaneous in s.
* **Logical status.** §6 asserts only an implication: if HEIR (1) holds at each round, then a minimizing lift exists. The full Jacobi test is not
  reduced to one bit. "Even passage of all these tests leaves debt X^(1+o(1))" is correct, since the total log gain is O(w^.8).
* **Numerical vacuity is not stated.** R′≥1 needs log w/log log w≥25, i.e. log log log X≳120. The note should say this, as TWIST does.

## 3. Required fixes, by location

1. **§5, tied test (required).** Identify the criterion as the classical Type II debt-one lift: SIGN §1 with G=g, u=z, d=z; the divisor form of
   FRONTIER §2 / `CONDITIONAL_ES.md` §1; Elsholtz–Tao 2013. State that under ¬ES it holds for every g,z≥1, independently of (M), Q_b and B|b. Change
   "for every such b" to "for every b with B|b (in particular each such b)".
2. **§0 Scope (required).** Replace "§5 gives a necessary divisor avoidance in the small-scale high-multiplicity alternative" with wording that does
   not suggest a new necessary condition. For example: "§5 restates the classical Type II divisor condition on the high-multiplicity set that carries
   the incidences under ¬(1); no new obstruction."
3. **§5, entropy sentence (required).** Say that subset-product coverage is excluded by counting only for Q_b<log₂φ(b)≈1.44l. The alternative set
   allows Q_b up to ≍L/l (=X^.001/l at X=L^1000), where counting is silent.
4. **§0 Label (required).**
   * Add that §6 is CONDITIONAL on the HEIR (1) Jacobi tests at every round.
   * List HEIR §§2–3, TWIST §4 (both at `a0563abc2`) and COVER §2's uniformity over D as inputs. At present they appear only in Scope.
   * Add the onset: R′≥1 needs log log log X≳120.
5. **§6 (recommended).**
   * Either drop the (4a) modification or mark it as an alternative. Bank avoidance follows from CORREL §5's tail estimate on primes below l¹⁹,
     simultaneously in s.
   * Write log X′_i=l−O(w).
6. **§5 (minor).**
   * The tied test holds throughout L^1000≤X<exp(L^.95), not only at X=L^1000.
   * Spell out restricted (M) ⇒ restricted (1), and that the factor 1/2 is asymptotic.

## 4. Coverage

**Checked:**
* All of the new §5 text. The identity by hand and by exact replay (553 hits, 0 failures). The B|b restriction against §§2–4 and the slack.
* All of §6 against TWO, TWIST, HEIR, CORREL and COVER at their pins.
* The §4 margins as modified by η, replayed numerically.

**Not checked:**
* §§1–4 proofs beyond the margins.
* The internal proofs of CORREL, COVER, HEIR, TWIST, CHARGE and BIT.
* The Hughes and GRH inputs.
* Any asymptotic realization (impossible: vacuous onset).
* A priority search beyond recognizing the classical criterion.

Falsifier screens F1–F4: nothing new. The §5 identity is a sufficient condition valid for any p≡1 mod 4 and makes no prediction at 4545 or at
131,241, 409, 2521, 3361.
