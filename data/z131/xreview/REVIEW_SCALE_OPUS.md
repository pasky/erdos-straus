# Hostile cross-lab review of z131 SCALE (Opus) at `c525ff388`

Reviewer: Opus (Claude), independent of the Astra author. Object: `notes/z131/SCALE.md` at `c525ff388`. Between
`a0563abc2` and `c525ff388` the diff is this single note, with no scripts or data. Mandate: arithmetic §§1, 3–5 (the
locks/guards, exact scope, divisibility). §2's spectral count (1) is **assumed provisionally**, as instructed. I checked
only its interface with §3.

**Verdict: ACCEPT-WITH-FIXES** for §§1, 3–5 relative to (1) and Dirichlet GRH. I found no arithmetic error. All the
required fixes are about form and labels. Triage NULL is confirmed. STATUS delta none is confirmed. Nothing here is a
CLAIMED proof of ES, and nothing is a major flaw.

## 1. What was checked line by line (by hand)

**Level k₀ (§1 table, §3 end, §4 first paragraph).**
* p is in the Mordell classes, so p≡1 mod 24. With t≡3 mod 4, k₀=(p+4H²)/t≡3 mod 4.
* t·x₀=p(t+1)/4+H², so x₀=k₀(t+1)/4−H² (verified algebraically).
* (H,k₀)=1, since a common prime would divide p and H<p. Hence d₀=(H,(t+1)/4)≤(t+1)/4.
* CHARGE §1 hypotheses at C=L²⁰: D=d₀≤L⁸≤C, and 4C²W²≤16p/L²⁰=o(p/L⁸)=o(k₀). So W is the minimum over credit ≤L²⁰,
  both types. That is exactly what is claimed, and no more.
* W≥2Y/L⁸ and b<2X give W/b≫L²² ✓.
* H<k₀/2 ✓.

**Level k₁ (§3).**
* With C=qD and HC=B²+N, N=(p+q)/4, we get 4qA=b²+p+q, hence x₁=qA.
* (4A−1)(b²+q)=4Ab²+p (verified), so k₁ | p+4Ab².
* q∤B because B²≡−N≡−p/4≢0 mod q. Hence d=(b,q)=1, credit A, debt b.
* 36P|b, from 9P|B and B even (the 2-adic condition). k₁≡3 mod 4 because q≡3 mod 8 and 16|b². f|k₁ because 4B²≡−q.
* Residue compatibility at 9, q, t, f and P: each prime is split for −N, as §2 requires.
  * At 3: q≡1 mod 3 gives N≡2 mod 3.
  * At q: (−p/q)=(−1/q)χ(q)=1.
  * t and f split by their prescriptions.
  * (M,N)=1.
* Density: φ(9P) triples, each costing ≍1/M². This gives ≍1/(P L^{O(1)}). The summed error is h·P·N^{−δ}, which is
  negligible because P=p^{o(1)}.
* The cusp region has Im z≍L³⁰ and |Re z|≍L^{−30}. Its mass is ≍L^{−60}, and its invariant derivatives are ≍L⁶⁰, which
  is polylogarithmic. So it satisfies §2's hypotheses.
* h(−4N)≫√p/L^{O(1)} under GRH ✓.

**Character independence (§3).**
* N≡2 mod 3, so N is not a square. N=n₀m² with n₀≡1 mod 4 and n₀>1, so D₀=−4n₀ has even conductor. p∤N and q∤N.
* The characters χ₄, (·/q), (·/n₀) and χ are therefore independent for the t, f and q supplies. The bank twists are
  nonprincipal, as claimed: (·/s) is odd-conductor and nontrivial, the χ_{D₀} factor carries the 2-part, and the χ-twist
  carries p.
* The bank probabilities are ≤.51 by GRH at Z=L²⁰ with conductor ≤p^{2+o(1)}.
* The union bound exp(.01n)·.51ⁿ=o(1) holds. The collision probability is o(1). log P=O(w⁴) ✓.

**Guard at k₁ (§4).**
* A|G|qA forces G∈{A,qA} ✓.
* (x₁,k₁)|4x₁−k₁=p, so (x₁,k₁)=1 and A is a unit mod k₁.
* Type I is excluded at f. x₁≡p/4 there, so A≡p/(4q). Then (−A/f)=(−qA/f)=(p/f)=−1 ✓.
* For G=qA=x₁ the congruence is p(1+u²)≡0, so u²≡−1 mod k₁, which is impossible ✓.
* For G=A: u²≡b² mod k₁.
  * "So u≥b" is correct, but only by a size argument that the note omits. If u<b then 0<b²−u²<b²<k₁, a contradiction.
    Composite k₁ has other square roots of b², so the congruence alone does not suffice (fix F2).
  * For d=q, u=qh, the congruence gives k₁ | qh²+1, and h<b forces 1≤j<q ✓.
  * The identity (qh)²−qj·b²=q(jq−1) holds (verified). qj is a nonsquare.
  * The Pell count is O(L·τ²) per j, summed over j<q, giving L^{O(1)} deletions ✓. A unit >1 is ≥ the golden ratio
    in any real quadratic field. Distinct elements of a principal ideal of the maximal order with positive norm differ by
    such units.

**Distinctness (§5 first paragraph, (4)).**
* The multiplicity per B is ≤τ(B²+N).
* The j-sum: j|B²+N with r|j for some r|P is impossible, because (P,N)=1 and P|B.
* The "+1" terms total p^{.1+o(1)}≪X/P.
* The Euler factor bound uses ρ(l^a)≤4l^{⌊a/2⌋}, which gives a factor 1+O(1/l), hence a polylogarithmic total.
* Cauchy–Schwarz gives X/(P L^{O(1)}) distinct b.
* For k₂: P|b|x₂, so b/P | x₂/P. The values x₂/P are consecutive over k≡−p mod 4P. The τ² moment gives the stated
  count ✓.

**Rank argument (§5).**
* (r/k)=(k/r)(−1/r)=(−p/r)(−1/r)=χ(r), using k≡3 mod 4 and k≡−p mod r.
* A failure to span gives a nonempty subset, so h>1 is squarefree. Some r has χ(r)=−1, so k/h is a nonsquare.
* s=min(h,k/h) carries one of the two patterns. It is odd, coprime to P, and satisfies 1<s≤√(8X).
* For large s, reciprocity applied to m=⌊w^{1.5}⌋ primes gives proportion ≲2^{−m}+4E/S. The dyad lengths beat
  E=exp(O(w^{2.5})) because .01w³≫20w^{2.5}. This holds only for astronomically large w, which is fine asymptotically.
* The k count per s is O(X/(Ps)), using P√X=o(X).
* The deletion is (X/P)L·2^{−m}=o(X/(P L^c)) ✓.
* Remark: k with ω(k)>n are necessarily "bad". They are correctly caught by the same union bound, so there is no logical
  gap.

**Exit (§5 end).**
* (b,k₂)|p gives (b,k₂)=1.
* g|P with (g/ℓ)=(−p/ℓ) for all ℓ|k₂ makes −p/(4g(b/g)²) a square, by Hensel at odd prime powers.
* Dirichlet approximation with a≤3 gives 0<c≤k/4.
* G₂=ga²|36P|b|x₂. 4G₂u²=4g(b/g)²(c/a)²≡−p ✓.
* d=(b/G₂)(c,V), so credit b(c,V) and debt c/(c,V)≤k/4<b, using k<4b because p is odd ✓.

## 2. Toy replays (not asymptotic ranges)

Scratch was `mktemp -d` (`/tmp/tmp.9pYIDqPLlN`), run under uv with `ulimit -v 2000000` and `timeout 90`, in one process,
taking about 12 s. Nothing was committed besides this file.

**Replay 1: 6,000 random primes.** These are random primes p∈[10¹¹,10¹²] in the Mordell classes, with the least
admissible q, t and f and a two-prime toy bank (one prime with χ=−1). I enumerated all primitive forms meeting every §3
prescription with H≤√N/2, B≡0 mod 18P and B<√p/2. That gave 327 forms. For each form:
* all of the level-k₀ and k₁ identities and coprimalities above hold;
* the exact minimum at k₁ over G∈{A,qA}, both types, u<qb (found via all square roots mod k₁) was always Type II with
  G=A and equal to b: 327/327, with no Pell exception met;
* (r/k₂)=χ(r) held 654/654;
* the level-k₂ exit verified in all 255 cases where the toy bank happened to span. The other 72 failed only because of
  the deliberately tiny bank, which is expected.

**Replay 2: Pell exceptions.** I searched directly for exceptions qh²+1=j(b²+q), h<b, at q=19, 43 and 67 with b<20,000.
There were 10, 5 and 4 hits respectively, for example (q,b,h,j)=(19,10,5,4), with geometric growth. So the §4 deletion is
genuinely needed and genuinely sparse, consistent with the Pell argument.

**Not checked:**
* §2 in any respect beyond its interface;
* the GRH error terms beyond exponent level;
* the τ²≪Σ_{j≤p^.1}τ(j)^C inequality (standard, Landreau-type);
* CHARGE §1 (previously reviewed; only its hypotheses were rechecked);
* DEFECT, SWAP and BIT comparisons;
* priority;
* any toy at the asymptotic parameter ranges, which are numerically vacuous.

## 3. Critique, scope and labels

* **Label overreach (required).** §0 says "PROVED relative to the analytic inputs in §§2–5". But (1) is not a published
  theorem. It is a new adaptation of BBK to growing split level 2M², nonfundamental discriminant and aligned packets,
  with a Hecke conductor recurrence. The note itself says that this adaptation "needs specialist scrutiny". Under AGENTS
  §3, "PROVED rel." should name published theorems.
* **The guarded quantities are three different restricted minima:** credit ≤L²⁰ at k₀; coefficient ⊇A at k₁, where
  A≈p/(4q) vastly exceeds L²⁰; credit ⊇b at k₂.
  * The scope, the §1 bullets and §6 say this honestly.
  * But the §0 Result headline "two strict full-debt drops" invites a reading as a descent of a single quantity.
  * The k₀ "minimum W" is irrelevant to the credit actually transferred. Unrestricted, k₀ may have a smaller debt.
* **Relation to SIGN §1.** SIGN transfers between *unrestricted* minima, with the second drop sign-dependent. SCALE makes
  the second drop unconditional, at the cost of restricted guards. This is a lateral trade, not a strengthening, so
  NULL is right.
* **Falsifier screens F1–F4.** I confirm F1: at a square p, χ(q)=−1 is impossible, and (−p/t)=(−1/t)=−1. The others are
  appropriate.

## 4. Required fixes (by location)

* **F1 (§0 Label).** Split the label:
  * §§1, 3–5: PROVED rel. (1), Dirichlet GRH (as cited), CHARGE §1 and elementary arguments;
  * (1)/§2: a sketched adaptation, labelled CONDITIONAL/Assessment until the §2 reviewers sign off.

  Do not list BBK/MV/Kim–Sarnak as if (1) followed from them as published.
* **F2 (§4, "so u≥b").** Add the size step: u<b would give 0<b²−u²<k₁=b²+q.
* **F3 (§0 Result).** Rephrase "two strict full-debt drops" as "two strict drops between differently restricted debts
  (credit ≤L²⁰; coefficient divisible by A; credit divisible by b)". Define or drop "without inflating either outgoing
  root by a period".

Optional:
* **F4 (§3).** The prescription H≢0 mod q is never used in §§3–5 (d=(b,q) does not need it). Say why it is there, or
  drop it.
* **F5 (§5).** Make explicit that the large-s step needs .01n>log(4E), i.e. w≫1, within "sufficiently large".

Triage NULL; STATUS delta none; no master-file action. This review is owed one §2 specialist-level review elsewhere.
