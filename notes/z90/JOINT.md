## §0
Result: A hypothetical prime failure forces ≍H log D distinct inverses to carry simultaneous divisor deficits, including a prescribed subfamily with both levels in the same dyadic range and the square part of the test already paid. Label: PROVED (rel. Burgess and Weil for Kloosterman/Salié sums); EVIDENCE (tests)
Scope: Pointwise supply and exclusions, not a proof of any eventual ES assertion. The short two-level payment assertion J fails at 1201.
Review: none
Triage: NULL
STATUS delta: none

## 1. Packing the two rows onto one permutation

Take p prime, 1 mod 4, with χ the Legendre symbol mod p. Use **all** k≡3 (4) below p, X=(p+k)/4. At **every** divisor d of X, writing c=X/d, use

    t = least positive inverse of 4c mod p,
    h = (4ct−1)/p,     a = dh−t = (kt−d)/p,     kh−4ca=1.

These are integer identities. Retain k>d so 0<a<k. Then h≡3 (4) and Y_h=(ph+1)/4=ct. The two rows involve no invented factors. The change from k to h is not an iteration; I need the *number of distinct inputs* t to these equations as k,d vary.

**Simultaneous demand.** Set

    g=(a,d)=(a,t),      b=a/(a,d²)=a/(a,t²),     u=a/g, v=d/g.

Indeed (a,h)=1 by the determinant identity. At any ES failure, for every such entry,

    b ∤ c                 and               uv ∤ (k+1)/4.                 (1)

For the first test, b|c iff a|d²c iff uv|dc=X (prime by prime, a|d²c iff a|g²c). Now k|pu+v. For any positive L with uv|L, k/(pL) splits at denominators `(L/(uv))·((pu+v)/k)` times pu and v respectively. Use L=X after 1/X or L=(k+1)/4 after 1/(pL). On the Y side b|c is also exactly a|t²c, i.e. `(a/g)(t/g)|Y_h`, giving the split of h/Y_h at the ratio a:t since h|a+t and (h,g)=1. Thus the first two apparent moving-row chances are **one** demand, not independent. In particular b=1 pays without factoring c. For k=3 mod 4 and d|X we have χ(d)=(d/k) by reciprocity (if d is even then k≡−p mod 8); hence χ(t)=χ(c)=χ(k)χ(d). We will pack only χ(k)=−1 for a prime-specific supply, not because other rows are unavailable.

**Full-family version and redundancy check.** Start instead with *any* c,t>0 satisfying 4ct≡1 mod p and set h=(4ct−1)/p. This allows every factorization Y_h=ct, not just a least inverse. For every d with k=4dc−p>0, a=dh−t>0, (1) holds by the same proof: (k,g)=1 follows from (k,d)=1 when p∤d, and in general g|t with p∤t so still (k,g)=1. Writing M=(p−1)/4 and T=t/g gives u=vh−T. The static payment uv|(k+1)/4 is **exactly**

    v | M   and   u | (h+1)/4.

Indeed (u,v)=1, (k+1)/4=gvc−M, and multiplying this by h modulo u gives ct−Mh=(h+1)/4 with (h,u)=1. Thus this second channel is a mixed Y incidence with v|M, as in `notes/z89/OBSTRUCT.md` §§1–2. It is not a new independent source guaranteed to exist. The moving payment is simply u|gc. The full progression restriction alone is only a dictionary; what is pointwise nonempty is the supply below.

**Pointwise packing lemma.** Let H=⌊p^α⌋ and D=⌊p^δ⌋, with fixed δ>0, α+δ<1, α−δ>1/4. Use all negative k≤H and all d≤D as above with k>d. For every sufficiently large such p there are

    (1+o(1)) H log D / 8

**different integers t∈[1,p)** in the demands. At a putative failure, each has the two nondivisibilities (1). In fact fix any interval I⊂[1,p) and for each d a residue class R_d mod m_d, 1≤m_d<p. The number of these t in I with t≡R_d mod m_d is

    Σ_{d≤D} (#k's in P_d) (#t's in I∩(R_d mod m_d)) / (2p)
       + O(D √p log²p),                                                (2)

where P_d is d<k≤H, k≡−p mod 4d **without** the character restriction. No averaging over p or over the R_d.

*Proof.* t determines c because 1≤c<p. Then k=4dc−p with spacing 4c>p/D>H, so t determines d and k too. This avoids paying τ(pu+v) for repeated rational labels u/v; we do **not** assert all those labels are distinct. For each d, Burgess on the interval of progression indices in P_d (extract χ(4d), translate mod p) gives a power saving relative to H/d, uniformly by α−δ>1/4. Summing half the progression lengths proves the first assertion. For (2) impose kt=d mod p and weight with (1−χ(k))/2. Complete both progression indicators on the additive group mod p; each normalized transform has ℓ¹ norm O(log p) by the geometric series after permuting frequencies. At zero frequency the inner sum over k≠0 with t=d/k is (p−1)/2. At every other frequency the Kloosterman and χ-twisted Kloosterman sums are O(√p) by Weil (one-frequency cases are geometric or Gauss sums). This proves (2), absorbing the zero-frequency rounding.

**A square-paid simultaneous subfamily.** Now take 3/4<α<1, 0<δ<min(1−α,α−3/4). For *every* d≤D we can request

    H/2≤k,s≤H,    t=ds,    s≡−1/p mod d,    χ(k)=χ(s)=−1.

The counts are asymptotic to H²/(32 p d²) for each d, uniformly, still with distinct t. Indeed use the proof of (2) with H/2≤k≤H and t in [dH/2,dH] in the single prescribed class mod d². The error per d is O(√p log²p). Here ks≡1 mod p, and ks≡1 mod d, so

    a=d² b,       b=(ks−1)/(pd) ≍ H²/(pd),       h=s+db.

In particular both moving levels lie in [H/2,H+H²/p]. For every such demand at a failure,

    b ∤ c=(p+k)/(4d),      db ∤ (k+1)/4.                              (3)

This controls a real part of the tie: we can spend d² completely in the digit a while keeping both levels short and both signs negative. There are ≍H²/(p d²) such demands even when the final tests never pay. The associated b take at least H²/(p d²)·p^{−o(1)} different values per d by the divisor bound on 1+pdb. Taking d growing does not collapse the two restrictions into small costs: c/b ≍ p²/H² still grows. The two denominators in (3) are **not** being treated as independently random integers.

## 2. First falsifiable lemma and tests

J: at p≡1 (24), take H=⌊p^0.7⌋, D=⌊p^0.2⌋. Among the packed t with **also h≤H**, some b=1. The packing asymptotic applies to the whole packet, not necessarily this intersection. J would give a genuine integral split, but is **false**. At 1201, H=143, D=4 there are 41 entries; just three lie in the intersection and none even has b|c. Their (k,d,h,c,t,a) are (91,1,71,323,66,5), (115,1,103,329,94,9), (23,3,71,102,209,4). Off the intersection (k,d,a)=(31,4,16) pays. This is a failure of J, not a prime obstruction. I also tried to spend the square first and then claim delivery in the comparable k,s strip. At 183783601, same exponents, the strip supplies 100 entries without any b|c (not an asymptotic-regime claim). By contrast 11,153 entries have h≤H, of which 43 have b=1 and 124 have b|c. At 8813281, a (★) zero, the analogous figures are 1,988, 12 and 84. On all 14 (★) prime zeros and the four PC misses of `notes/z84/SUMPROD_EXPAND.md` J holds individually. These are counts of labels, not distinct solutions.

Replay (EVIDENCE, single lane, integer roots; checks injectivity, digit equations and every reported b|c triple by multiplication):

    (ulimit -v 500000; timeout 55 uv run --offline --no-project python scripts/z90_joint.py)

|Screen|Scope|
|---|---|
|F1 odd squares|No negative unit k for a Jacobi character at an odd square. Field completion and Burgess use p prime.|
|F2 numerator 8|Replacing 4 changes both progressions and the set of allowable levels. Inverse supply alone is not 4-specific; it cannot force a hit at 8/11,17,131,241 and says nothing on R₈ at 1590284203561 or 6955940568721.|
|F3 4545 and Z₇|No prime permutation count asserted for these composites, or for `data/z58/screens/composite_zeros_le8e6.txt`.|
|F4 restricted zeros|All `data/z58/screens/star_prime_zeros.txt` tested above; no (★) conclusion and no composite assertion at 17401609.|

## 3. What is missing

`Z62_INVERSE.md` §§1–3 and `Z62_INVERSEF.md` §§2,6–8 warn against turning sign or a bounded slice summary into a hit. Here the packing does not condition on pre-existing solutions or mixed incidences; it uses actual X and Y factors on polynomial scales. Unlike `notes/z81/B2_DUALITY.md` §1 or `notes/z89/OBSTRUCT.md` §11, no return along arrows or projection of existing triples is assumed. The common deficit is related to `notes/z88/EXTRACT.md` §9 (there a short digit below the modulus); here the integer parameter d allows repeated turns t+a=dh and an exact square cancellation. `notes/z84/BUDGET_MULTI.md` A and `notes/z86/PAYMENT.md` A do not give or preclude this polynomial-scale supply at prescribed p. No collision of private primes, covering from small factors, signed reflection or positive BM inference is used.

The result does **not** break B2. In (3) b|c asks k≡−p mod 4db *after* learning b; in (2) the residue was specified before learning t. Even the elementary one-sided plan of shrinking the t interval until a≤d² is out of scale: on k≍H this takes length ≍pd²/H, predicting only order d entries per d before a|d², versus error √p log²p. Counting labels at power scale is not counting witnesses (B3).

**Next attack.** Use the entire permutation, not only short h. For each c fix t and h and now take all d>p/(4c). The price progression a=dh−t must miss divisors of ct²; across c, distinct t are known even when collisions among u/v are uncontrolled. The concrete question is whether *signed* cross-fibre cancellation of these divisor omissions is forced by the involution c↔t, retaining the exclusions from the static side of (1) only where the mixed incidence exists. Test dependence first: swapping c,t preserves h and its Y split, so any argument counting that split twice is spurious. The new input required is a constraint surviving this identification; (2) alone gives no such constraint.
