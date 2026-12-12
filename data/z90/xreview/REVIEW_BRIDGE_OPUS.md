# z90 BRIDGE R1a/R1b: hostile cross-lab review by Opus

**Assigned commit: `799336ecb8752dc3c96dc43a2a8752a7e9a45b3d`** (R1a = `7b3ff43a7`, R1b = `799336ecb`). It is merged in this
checkout as `9d20a24e6`. `git diff 799336ecb HEAD -- notes/z90/BRIDGE.md scripts/z90_bridge*.py` is empty, so the reviewed
text is exact. Scope: `notes/z90/BRIDGE.md` §§0–6, `scripts/z90_bridge.py`, `scripts/z90_bridge_cut.py`, and the inputs in
`data/z58/screens/`. The commit touches no master file. Reviewer: Claude Opus (author lane: Astra). Single pass, no
descendants.

Dependencies cited by the note: Dirichlet GRH (the standard statement for primitive characters, via `notes/z84/LIT_SCOUT.md`),
PNT, Brun–Titchmarsh, elementary square sieve, `notes/z84/GEOM_LATTICE.md` Thm 1 and §7, `notes/z76/ALPO_TRANSFER.md` §6,
`notes/z79/WILD_ES.md` §§1–3, 8–9, and `Z68_PC2.md` §§3.4, 4.

## Verdict

**ACCEPT the mathematics as labelled (PROVED rel. Dirichlet GRH, PNT and BT for §§2, 5–6; EVIDENCE for finite tests).
REQUEST three wording fixes in §0/§5 before any master-file quote.** I found no mathematical error:

* the tube lemma (§1);
* the GRH cusp supply (§2);
* the translate geometry and area bound (§3);
* the first-moment supply in the Theorem of §5;
* the second moment, including both off-diagonal regimes;
* the avoidance-product computation (§6).

The quantifiers are correct. Every positive statement in §5 concerns **alternative digits** (replacement residues a mod q,
with n ≠ p in general). Every statement about the **actual** p is the contrapositive "p fails ⇒ p mod q ∉ H(q) for all
q". The note does not conflate the two in any theorem, and the §6 hostile control (Q=p) shows correctly why it must not.

**Triage NULL is right. There is no ES advance and no STATUS promotion.** At most there should be a WAVES line, and
possibly one FRONTIER §6 line with the exact scope below. The reason is the substance of required fix R1. The "one unpaid
prime digit" is the divisibility q | p+4eb²/… itself. Together with the cheap condition R | p+4eb², this is exactly
Elsholtz–Tao II.b with A=qR (`GEOM_LATTICE` Thm 1). Nothing in the original problem has been reduced: the step moved
from "find A" to "find the prime factor q of A".

## Required fixes

**R1. §0 Result and §5 heading: "pays both factors exactly except for one prime digit" overstates.**

What is proved: for alternative residues at q, the II.b class A=qR ≡ −1 (mod 4eb) with R | p+4eb² is supplied ≍L³ times.
The missing "digit" is the condition q | (p+4eb²)/R, and it carries all of the content of II.b for this family.

* R is ≤T⁴, so R | p+4eb² is met by fixing e in one class mod R.
* q is free, so A ≡ −1 (mod 4eb) is met by putting q in one class mod 4eb.

Neither of these is a payment wrung from p. Replace the wording with something like: "supplies ≍log³Q sign-compatible
replacement digits per q at which the II.b/CRT-twisted class is met. The actual condition q | p+4eb² (=II.b) is not
addressed."

**R2. §5 "Actual payment": D is logically idle.**

* *Idle for the ES implication.* The triple (ebd, nebf, nedf) with s=(n+4eb²)/A, d=fs−b needs only A=qR | n+4eb² and
  A ≡ −1 (4eb). Agreement with p mod R suffices; agreement mod D is not needed.
* *Idle for the order of the count.* Dropping D still gives Σ1/R · Σ1/b · Σ1/e ≍ L³, and the second-moment proof itself
  "drops D entirely".

The CRT-root rewriting (X,Y = U±2Dt mod DA, gcd((X−Y)/2, DA)=D, twist t ↦ D²t) is correct. I replayed it, and the script
asserts it. But it applies to *any* II-witness with a prime D | b, D ∤ A and (−en/D)=1. So "the twist of t by D² is
retained" is a re-reading of 4eb | A+1 with b=Dt. No §4-type multiplicative amplification is achieved: the twist is met by
choosing the free modulus q to fit the root, not by finding roots that fit a given M/D+1. State this in a sentence.

In the miniature, removing the D filter raises the digit counts 4–5× and leaves the same single (engineered) actual hit.
See the replay section.

**R3. Terminology collision in §5.** "Actual payment" uses *actual* to mean "genuine, for each replacement n". Elsewhere
in the note, "actual" means the original p ("actual digits", "actual q", "For the actual p …"). Rename the heading, for
example "Genuine payment for each replacement n". The text that gets quoted must not suggest that p is paid.

## Optional

* **§0 Result:** "with ≍log³Q distinct winning replacements each at a positive proportion of primes at scale Q" can be
  read as "each replacement wins at a positive proportion of q". Say "at each of ≫Q/log Q eligible primes q∈[Q,2Q]".
* **§6:** "exponentially small fraction" means exp(−Θ(log³p)), which is quasi-polynomially small in p. Write the
  quantity rather than the adjective.
* **§6:** "The q product itself has log of order √p … by PNT with the two signs". For q ≤ √p with a character mod p, this
  is not plain PNT. It needs GRH, as in §2 (Siegel–Walfisz does not reach modulus p at x=√p). Say "rel. GRH as in §2".
* **§2:** the supply of primes r≡3 (4) with (r/p)=−1, r ≪ log²p, is the same least-prime Chebotarev input as z82
  `BEYOND_34.md` §9.4 (K_sub ≪ log²p, inert in ℚ(i) and ℚ(√p)). Cite it. There is no priority issue, since the note
  claims none.
* **§6 context:** in the independent-digit model the expected number of hits is Σ_q 2|H(q)|/q ≍ log³p. This is the
  Elsholtz–Tao mean order (FRONTIER §2 "Counts", and the almost-all f_II ≫ log³p of `notes/z79/LOWER_TAIL.md`). The
  avoidance probability exp(−Θ(log³p)) is the Poisson reading of a known mean. It carries no information about a
  specific p, which is consistent with what the note already says ("not for averaging p"). One sentence would pre-empt
  over-reading.
* **§0 Label:** add "elementary square sieve" to the dependency list.
* **§5 Theorem:** p≡1 (8) is not used in §5. Only p≡1 (4) is used, for reciprocity. This is harmless.

## Line-by-line checks (what I verified)

**§1 tube lemma.** I checked each step:

* Hyperbolic distance from z=x+iy to Re z=c satisfies sinh d=|x−c|/y. This gives 2f√p sinh d=|2fB−A|.
* B even and A≡3 (4) give 2fB−A≡1 (4). An open tube (<3) forces 2fB−A=1, so B>0 and A=4fb−1.
* 4bD=p+C and b+D=fC. The triple identity holds, and D>0 follows from 4bD=p+C>0.
* p∤A on the shell, because p|A ⇒ p|B ⇒ p|1.
* (r/p)=(−1/r) for every r|A, so (A/p)=(−1/A)=−1. This is impossible when n is an odd square (Jacobi).

The factor 3 is sharp: k=−3 occurs at 3361 (11,4,1) and at 11119687681 (59,4,7). I replayed both.

Brute force for primes p≡1 (8) below 3000: the shells with A<4p, all B, and f ≤ A+1 coincide exactly with the II.b e=1
pairs (b,f) with A<4p. My first attempt mismatched at p=41, but only because my own A cut-off was inconsistent (A=175>4p);
it was not a defect in the note.

**§2 (GRH).**

* The conductors are 4, p and 4p.
* The smoothed Λ error is O(√R log p) against a main term ≍R. So R=C₀log²p with C₀ large gives ≫R/log R primes, with
  absolute constants.
* An even root representative B∈(0,r) is unique.
* |2fB−r|<2fr for all f, so sinh d<R/√p trivially (height √p/r).
* The rounded f gives |k| ≤ B.
* "If the shell is attained with A=r then it is this B": 2fB=r+1 ⇒ 0<B<r, so B is the even root, and |k|=1<B makes the
  rounding unique.

The section correctly disclaims any contradiction.

**§3.**

* Endpoints are a/c and (a+mb)/(c+md).
* The degenerate cases are: c=0 or c+md=0 (vertical at n±1/m), and d=0 (semicircle of radius f centred at an integer).
* In the generic case the radius is m/(2|c||c+md|). Since |c|+|c+md| ≥ |md| ≥ m, the product is ≥ m−1 and the radius ≤ 1.
  I checked 120 406 random SL₂(ℤ)×m instances exactly.
* Area per geodesic is ≤ 2(ρ+w)·2 sinh w. Summed over f ≤ p this is O(ρ log p/√p) (using ρ ≥ p^{−1/2}).
* The cutoff f ≤ b+D ≤ 2bD ≤ p is correct.

The section is an Assessment comparison, and it is labelled correctly.

**§5 first moment.** I checked each step.

* **Choice of R.** R=hr with r≡h (4) gives R≡1 (4). (r/p)=(h/p) gives (R/p)=1. r>T≥h makes R squarefree and lets R
  determine (h,r).
* **r-sum.** It is ≫1 uniformly in h, since it depends only on h mod 4 and (h/p). At the lower edge x ≥ T² ≥ (log p)⁴,
  error/main ≪ log p/√x ≤ 1/log p.
* **D and t.** D is prime with D≠r and D>T≥h, so D∤R. Coprime t is counted with error τ(R)=T^{o(1)} against dyads
  ≥T⁵.
* **The class of e.** e lies in one unit class mod R (needs (b,R)=1, which holds) and in (D−1)/2 classes mod D.
* **Squarefree count.** The union bound over j² with (j,RD)=1 is legitimate. Prime ℓ|RD cannot have ℓ²|e, because e is a
  unit there. The constant is π²/6−1<1 and the error O(√E) ≪ E/(RD), since RD ≤ T⁷ ≤ √E.
* **The q-class.** The class −R⁻¹ mod 4eb is reduced and ≡3 (4). The twisted characters mod 4ebp are non-principal
  because p∤4eb.
* **GRH error for q.** It is O(√Q log²(Qp)) ≤ Q^{0.501} against a main term ≥ Q^{0.958}/4. This holds uniformly on
  (log p)^{2000} ≤ Q ≤ p, so the lower edge is safe because log²p ≤ Q^{0.001}.
* **Injectivity.** 4eb² ≤ 4T^{51} < Q, so the integer 4eb² is recovered. Squarefree e then determines (e,b). R < 4eb
  is fixed by R ≡ −q⁻¹ (4eb). There are at most 4 choices of D, since D ≥ T² and b ≤ T⁹.
* **Sign facts.** (−e/R)=(p/R) follows from R | p+4eb² with (R,eb)=1. (−e/qR)=−1 because the character is odd and
  qR≡−1 (4e). Hence (a/q)=(−e/q)=−1 and (−ep/q)=1. I asserted all of these in the independent replay.

**§5 second moment.** I checked each step.

* *Reduction.* Each triple constrains q to one progression mod 4m. |H(q)| ≤ #triples. BT applies with modulus
  ≤ 4Q^{0.084}, and log(Q/k) ≍ log Q.
* *Identity.* φ(m)φ(m′)=φ([m,m′])φ(g).
* *Small g (≤ T²³).* The d=g term dominates φ(g), so summing over all d ≤ T²³ is a valid overcount.
* *Splitting d.* A d | eb splits as i | e, j | b (take i=(d,e)). Also φ(ab) ≥ φ(a)φ(b).
* *Class of e₁.* e₁ runs in one class mod R, which needs (i,R)=1 (holds, since (R,e)=1). The lower end is
  T^{32}/i ≥ T⁹.
* *The 1/φ(n) estimate.* Σ1/φ(n) over a unit class mod R in [V,2V] is ≪ 1/R + log V/V via n/φ(n)=Σ_{l|n}μ²(l)/φ(l).
  When (l,R)>1 the class is empty, which is consistent with the bound.
* *σ(d).* σ(d) ≤ τ(d)(d/φ(d))²/d, so Σσ(d)² converges and Σ_{d≤T²³} dσ(d)²T⁻² = T^{−2+o(1)}.
* *Large g (> T²³).* R ≡ R′ (mod g) with |R−R′| < T⁴ forces R=R′. Then R | g(ub−vb′) and (R,g)=1 give R | ub−vb′,
  and this is ≠0 because eb²=e′b′² with e, e′ squarefree means the triples are identical.
* *Moduli for g.* J | g, and J is coprime to R. RJ ≤ T²² < T²³ < g, so each dyad gives ≪ 1/(RJ).
* *The 1/[x,y] sum.* Σ1/[x,y] ≪ (log)³.
* *Injectivity.* (u,v,b,b′,R,g) ↦ the pair is injective.

The total off-diagonal is T^{−2+o(1)}. The diagonal is ≪ L³. The Cauchy–Schwarz extraction of ≫Q/log Q primes q with
|H(q)| ≍ L³ is standard. **I found no gap.**

**§6.**

* In the band p^{1/4} ≤ Q, 2Q ≤ p^{1/2}: R, D ≤ p^{0.0021} < Q. So the varied q never enter an R or D test, and H(q)
  depends only on retained residues ((R/p)=(p/R) since p≡1 (4)).
* Per-dyad removed mass is ≍ L³/log Q ≍ log²Q. The upper bound comes from Cauchy with the second moment.
* Each fraction is ≪ Q^{−0.949}, and there are ≍ log p dyads, so the product is exp(−Θ(log³p)).
* The hostile control is correct: qR ≥ p^{1.002} > p+4eb² at Q=p, and q=p is excluded because (p/p)=0.
* The final "next bottleneck" equivalences hold. N ≡ p (4eb), so qR≡−1 ⇔ S≡−p. Also (p+S)/4=ebd is the first
  denominator.

## Replay and independent coverage

All replays ran under `ulimit -v ≤ 2000000`, each in under 1 s except the II₁ search (~minutes). The scripts are kept
outside the repository (`/tmp/xrb/`); the key code is in the appendix.

1. **Author scripts.** `scripts/z90_bridge.py` reproduces every §4 number: star 14/14/11, G-star 38/37/30, R₈ 12/12/11,
   composite 285/284/183, and 241→(7,2,2), 3361→(11,4,1) k=−3, 11119687681→(59,4,7) k=−3, 3153419441929→(239,12,10).
   `scripts/z90_bridge_cut.py` reproduces the whole §6 table, including the control (12043,13,1,5,5) at 854655481.
2. **Independent engine for the §6 miniature (SymPy; different loop order).** For each eligible q and each (e,b), the
   script derives R=(−q⁻¹ mod 4eb) and tests squarefreeness, Jacobi (R/p)=1, R | p+4eb² and the D filter with Legendre
   symbols. It asserts a nonresidue, (−ep/q)=1 and (−e/q)=−1 for every digit. It also checks that no digit arises from two
   triples, which is the injectivity claim. All six rows match exactly, with duplicate digits 0. The control satisfies
   854655481 ≡ 1 (840) and ≡ −100 (13·12043).
3. **D filter removed (R2).** Distinct digits become 423/653/654/503/1142/499, against 94/26/119/103/226/63 with the
   filter. The actual hits are unchanged (only the engineered control).
4. **II₁ emptiness** (cited from `GEOM_LATTICE` §7) at 3361 and 11119687681. I ran an exhaustive search over b ≤ √(p/2)
   (enough, by b ≤ d symmetry) for a divisor A of p+4b² with A≡−1 (4b). There is none in either case.
5. **§1 and §3 algebra.** Brute-force and random exact checks, as described above.

## What I did NOT check

* The cited GRH explicit-formula constants: I took the standard smoothed bounds as given.
* `LIT_SCOUT`'s formulation of GRH.
* Whether the elementary positive-density facts (odd squarefree h with φ(h)/h ≥ c) need p-independent constants: they do,
  trivially, but I did not write out the constant.
* The prior-screen paraphrases of `WILD_ES` §§8–9 and `Z68_PC2` §§3.4/4, which I did not reopen. They are used only as
  disclaimers.
* §1's remark that the middle coefficient equals −2B in `GEOM_LATTICE` §14.
* The asymptotic theorem numerically: its ranges (e up to T³³, T=Q^{1/1000}) are far out of computational reach. The
  miniature is not a test of it, and the note says so.
* A literature priority search beyond the repository.

## Promotion recommendation

* **STATUS:** none.
* **WAVES:** one NULL line. For example: "BRIDGE R1b (PROVED rel. Dirichlet GRH, BT): ≍log³Q sign-compatible II.b
  replacement digits per q for ≫Q/log Q primes q∈[Q,2Q], (log p)^{2000} ≤ Q ≤ p; actual divisibility (=II.b) not
  addressed; avoidance in the independent-digit model exp(−Θ(log³p)), matching the Elsholtz–Tao mean; no transfer."
* **FRONTIER §6:** optional. Merge it with the existing "alternative digits / profile covering is not standard" line
  (`Z68_PC2`), rather than adding a new one. It must not be phrased as "pays the twist".

## Appendix: independent miniature engine (core)

```python
from sympy import isprime, jacobi_symbol as J, legendre_symbol as L, primefactors, factorint
from math import gcd
sqf=lambda n: all(v==1 for v in factorint(n).values())
qs=[q for q in range(12001,24000) if isprime(q) and q%4==3]
def run(p):
    for q in [q for q in qs if J(p,q)==-1]:
        H={}
        for e in [e for e in range(1,9) if sqf(e)]:
            for b in range(3,19):
                m=4*e*b
                if gcd(q,m)!=1: continue
                R=(-pow(q,-1,m))%m
                if R<5 or not sqf(R) or J(R,p)!=1 or (p+4*e*b*b)%R: continue
                if not [D for D in primefactors(b) if D%2 and (e*R)%D and L((-e*p)%D,D)==1]: continue
                a=(-4*e*b*b)%q
                assert L(a,q)==-1 and L((-e*p)%q,q)==1 and J(-e,q)==-1 and a not in H
                H[a]=(e,b,R)
        # tally len(H), nonempty, max, and actual hits (p-a)%q==0
```
