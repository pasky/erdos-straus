## §0
Result: The ≍H log D distinct inverse labels need not be distinct demands; after alias collapse repeated small charges concentrate on divisors of w p²−x, and genuine right cofactor sharing across products has the unconditional bounds in §6. Label: PROVED (elementary including divisor bound in §§4–6; §1 rel. Burgess and Weil for Kloosterman/Salié sums); EVIDENCE (tests)
Result (R2a): Exact I₄ multiplicity and a rank-sensitive parity formula on a full normal period, with an independent binary-lattice evaluation; the rank-three part can supply or cancel the odd count. Label: PROVED (rel. Legendre three squares, elementary binary norm counts, Hermite bound in ranks 2,3 and internal `notes/z84/GEOM_LATTICE.md` Thms 1,3); EVIDENCE (tests).
Result (R2b): Dyadic saturation recovers all Type I boundary parity and a separate divided marking sees selected Type II; even after coupling both types, the proposed inter-mark cancellation fails. Label: PROVED (rel. same inputs and quadratic reciprocity); EVIDENCE (finite tests).
Result (R2c): The fourth and fifth pooled unit traces detect an integral lower bound, but up to o(1) use only a sparse small-order part; even inside height a sign-matched comparator can predict growing mass on an empty-boundary packet. Label: PROVED (rel. §12, divisor bound; §17 also Dirichlet GRH as in z84 LIT_SCOUT and BRIDGE §2, unrefereed); EVIDENCE (tests).
Result (R3a): At every sufficiently large prime p≡1 (8), one actual complementary pair pays a near-full high cut (whole row by this pair only for h=1), with a second prescribed array of primitive-order corrections and a rough residual. Label: PROVED (rel. Dirichlet GRH as in z84 LIT_SCOUT, unrefereed; Erdős–Turán, linear sieve, Mertens and internal `e9de73b0c:notes/z90/BRIDGE.md` §§2,17).
Result (R3b): For variable e up to p^.01, linked CRT root signs give small lifts on both sides and exact absorption of prescribed omitted factors, leaving one rough price to divide a specific integer. Label: PROVED (rel. §18 inputs and two-dimensional Erdős–Turán–Koksma); EVIDENCE (tests).
Scope: Pointwise supply and exclusions, not a proof of any eventual ES assertion. The short two-level payment assertion J fails at 1201. R2 parity is a restricted Type I detector, not all ES.
Review: cross-model Opus `data/z90/xreview/REVIEW_JOINT_OPUS.md` at 44cb85c03 (review file at 63ff744c4); required R1,R2 alias corrections applied including reduced-count tests. Opus `data/z90/xreview/REVIEW_JOINT_R1C_OPUS.md` at ad3687dae (file at 86af5f510), C1 applied. Opus `data/z90/xreview/REVIEW_JOINT_R2_OPUS.md` at e54cc8c83 (file at 7017f16e4), L1 applied. Opus `data/z90/xreview/REVIEW_JOINT_R2B_OPUS.md` at 0440f300f (file at 1fc81e213) and `REVIEW_JOINT_R2C_OPUS.md` at 23b6b687f (file at 59a664083) cover §§12–17. Opus `data/z90/xreview/REVIEW_JOINT_R3_OPUS.md` at 27d122964 (file at 4d98b1e95) covers §§18–19, Q1–Q4 applied. §20 onward unreviewed.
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

*Proof.* t determines c because 1≤c<p. Then k=4dc−p with spacing 4c>p/D>H, so t determines d and k too. This avoids paying τ(pu+v) for repeated rational labels only in counting t, **not** in counting demands. For each d, Burgess on the interval of progression indices in P_d (extract χ(4d), translate mod p) gives a power saving relative to H/d, uniformly by α−δ>1/4. Summing half the progression lengths proves the first assertion. For (2) impose kt=d mod p and weight with (1−χ(k))/2. Complete both progression indicators on the additive group mod p; each normalized transform has ℓ¹ norm O(log p) by the geometric series after permuting frequencies. At zero frequency the inner sum over k≠0 with t=d/k is (p−1)/2. At every other frequency the Kloosterman and χ-twisted Kloosterman sums are O(√p) by Weil (one-frequency cases are geometric or Gauss sums). This proves (2), absorbing the zero-frequency rounding.

**Demand count (Opus R1).** For g=(d,t)=(a,d), each e|g gives another packet entry at d/e with c multiplied by e, t and a divided by e, and the same k,h. Conversely a/d=r/X_k, r=(kh−1)/4. Hence both tests in (1) are invariant under these aliases, and the distinct (k,h) are represented precisely once by (d,t)=1. This is not a claim of statistical independence or distinct solutions. For α>δ+1/2, Möbius inversion of (2) over e|d with t≡0 mod e gives `(1+o(1))H Σ_{d≤D} φ(d)/(8d²) ∼ (6/π²)H log D/8`; the error from completion is `Oε(D^(1+ε)√p log²p)` and AP rounding costs `Oε(D^(1+ε))`. Here use `Σ_{e≥1} μ(e)/e²=6/π²` after harmonic summation. For α−δ≤1/2 (including J), (2) need not give any saving even on the full packet; under the Burgess hypothesis above we have at least `(1+o(1))H/8` demands from d=1. The finite label main term before quotienting is H Σ_{d≤D}1/d /8.

**A strip with square divisibility (Opus R2).** Now take 3/4<α<1, 0<δ<min(1−α,α−3/4). For *every* d≤D we can request

    H/2≤k,s≤H,    t=ds,    s≡−1/p mod d,    χ(k)=χ(s)=−1.

The counts are asymptotic to H²/(32 p d²) for each d, uniformly, still with distinct t. Indeed use the proof of (2) with H/2≤k≤H and t in [dH/2,dH] in the single prescribed class mod d². The error per d is O(√p log²p). Here ks≡1 mod p, and ks≡1 mod d, so

    a=d² b,       b=(ks−1)/(pd) ≍ H²/(pd),       h=s+db.

In particular both moving levels lie in [H/2,H+H²/p]. For every such demand at a failure,

    b ∤ c=(p+k)/(4d),      db ∤ (k+1)/4.                              (3)

There are ≍H²/(p d²) such labels for each d. But g=d here: the **entire strip** at every d≥2 is already present at d=1, t′=s, a′=db=(ks−1)/p, c′=X_k. In particular (3) just says db divides neither X_k nor (k+1)/4. The square divisibility is rescaling, not a way to pay more. Across all d there are asymptotically H²/(32p) distinct (k,h), the d=1 count. The associated b take at least H²/(p d²)·p^{−o(1)} different values per d by the divisor bound on 1+pdb. Taking d growing does not collapse the two restrictions into small costs: c/b ≍ p²/H² still grows. The two denominators in (3) are **not** being treated as independently random integers.

## 2. First falsifiable lemma and tests

J: at p≡1 (24), take H=⌊p^0.7⌋, D=⌊p^0.2⌋. Among the packed t with **also h≤H**, some b=1. The packing asymptotic applies to the whole packet, not necessarily this intersection. J would give a genuine integral split, but is **false**. At 1201, H=143, D=4 there are 41 entries; just three lie in the intersection and none even has b|c. Their (k,d,h,c,t,a) are (91,1,71,323,66,5), (115,1,103,329,94,9), (23,3,71,102,209,4). Off the intersection (k,d,a)=(31,4,16) pays. This is a failure of J, not a prime obstruction. I also tried to spend the square first and then claim delivery in the comparable k,s strip. At 183783601, same exponents, the strip supplies 100 entries without any b|c (not an asymptotic-regime claim). By contrast 11,153 entries have h≤H, of which 43 have b=1 and 124 have b|c. At 8813281, a (★) zero, the analogous figures are 1,988, 12 and 84. On all 14 (★) prime zeros and the four PC misses of `notes/z84/SUMPROD_EXPAND.md` J holds individually. These are counts of labels, not distinct solutions. **Reduced replay:** at 1201, 8813281, 183783601 all labels reduce to 27, 23900, 227964 distinct (k,h), respectively. Restricting to h≤H leaves 3, 1146, 6872 classes; 0, 18, 32 pay b|c. Of those, 0, 7, 18 admit a b=1 alias but only 0, 1, 11 have b=1 *at the primitive representative*. J's cheap test, unlike (1), depends on the alias: already at 409 the two cheap classes have no primitive cheap representative. The comparable k,s strip at 183783601 gives only 66 distinct demands, all present with d=1. The script checks the lookup and both components of (1) at every alias.

Replay (EVIDENCE, single lane, integer roots; checks injectivity, digit equations and every reported b|c triple by multiplication):

    (ulimit -v 500000; timeout 55 uv run --offline --no-project python scripts/z90_joint.py)

|Screen|Scope|
|---|---|
|F1 odd squares|No negative unit k for a Jacobi character at an odd square. Field completion and Burgess use p prime.|
|F2 numerator 8|Replacing 4 changes both progressions and the set of allowable levels. Inverse supply alone is not 4-specific; it cannot force a hit at 8/11,17,131,241 and says nothing on R₈ at 1590284203561 or 6955940568721.|
|F3 4545 and Z₇|No prime permutation count asserted for these composites, or for `data/z58/screens/composite_zeros_le8e6.txt`.|
|F4 restricted zeros|All `data/z58/screens/star_prime_zeros.txt` tested above; no (★) conclusion and no composite assertion at 17401609.|

## 3. What is missing

`Z62_INVERSE.md` §§1–3 and `Z62_INVERSEF.md` §§2,6–8 warn against turning sign or a bounded slice summary into a hit. Here the packing does not condition on pre-existing solutions or mixed incidences; it uses actual X and Y factors on polynomial scales. Unlike `notes/z81/B2_DUALITY.md` §1 or `notes/z89/OBSTRUCT.md` §11, no return along arrows or projection of existing triples is assumed. The common deficit is related to `notes/z88/EXTRACT.md` §9 (there a short digit below the modulus); here t+a=dh allows repeated turns, but the apparent square cancellation in the strip is entirely an alias (§1). `notes/z84/BUDGET_MULTI.md` A and `notes/z86/PAYMENT.md` A do not give or preclude this polynomial-scale supply at prescribed p. No collision of private primes, covering from small factors, signed reflection or positive BM inference is used.

The result does **not** break B2. In (3) b|c asks k≡−p mod 4db *after* learning b; in (2) the residue was specified before learning t. Even the elementary one-sided plan of shrinking the t interval until a≤d² is out of scale: on k≍H this takes length ≍pd²/H, predicting only order d entries per d before a|d², versus error √p log²p. Counting labels at power scale is not counting witnesses (B3).

**Next attack.** Use the entire permutation, not only short h. For each c fix t and h and now take all d>p/(4c). The price progression a=dh−t must miss divisors of ct²; across c, distinct t are known even when collisions among u/v are uncontrolled. The concrete question is whether *signed* cross-fibre cancellation of these divisor omissions is forced by the involution c↔t, retaining the exclusions from the static side of (1) only where the mixed incidence exists. Test dependence first: swapping c,t preserves h and its Y split, so any argument counting that split twice is spurious. The new input required is a constraint surviving this identification; (2) alone gives no such constraint.

## 4. R1b: full price progression, alias collapse, shortage at the top

Use every factorization `N=4r+1=k h`, k,h positive 3 mod 4, including both orientations. The same r may occur at many h. Let `L_k=(r,X_k)`, `B_k=r/L_k`. For every occurrence in §1 we have `r=c a`. Conversely each `c|L_k` gives an occurrence since `4Y_h=h p+1=4h X_k−4r`; put `t=Y_h/c, d=X_k/c, a=r/c`. Thus there are exactly τ(L_k) aliases at k, all with the same static test in (1) since u/v=r/X_k reduced, and **every one** has the same moving hit indicator `r|X_k²`, equivalently `B_k|L_k`. For instance `a|d²c` is precisely that condition. In fact `a/t=r/Y_h` is constant over those aliases. Two labels represent the same ordered ratio on the same Y row only if they have the same r,k. Swapping the two terms in that ratio requires `r*=Y_h²/r`; this is integral **iff** paid, since `(r,Y_h)=L_k`. When integral, `4r*≡−1 mod h` by `4Y_h≡1` and `4r≡−1`, giving the partner `k*=(4r*+1)/h`. The partner is distinct, as r=Y_h would require h|2. Thus hits have a twofold orientation symmetry after alias collapse and misses have none. Merely interchanging k,h need not preserve payment. The static grid test at k,h is `s=r−M>0, s|C_k²`, `C_k=(k+1)/4`, as a separate test: since `4s≡−p mod k`, the ratio s/C_k is −p mod k. This need not be the static test of the alias at that same h. Indeed `uv|C_k` in (1) gives static label `s′=C_k v/u`, with `k|4s′+p` but no requirement that s′=s. No solution assumption is needed for these identities.

**Shortage lemma (elementary; the unconditional spacing is in the vein of Lenstra's divisors in residue classes, `B2_ACROSS_FIELDS.md` row 8).** Fix r and any two different labels k, k′ dividing N as above. Write D=(L_k,L_k′) and B=r/D=lcm(B_k,B_k′). Unconditionally `B≥1+√(4D+1)`. Under simultaneous failure of the moving tests this sharpens to

    B ≥ 2+√(8D+1).                                                   (4)

In particular at most one label in the full packet can have `B_k≤(8r)^(1/6)` at a failure. The single survivor, if any, must have `B_k≥2` and `B_k∤L_k`.

*Proof.* Write the two divisors in increasing order as xz, xy with y>z, (y,z)=1, and N=xwyz. Since both are −p mod 4D and x is prime to 4D, `y=z+4D l` with l positive. Then `xw z²=4D j+1`, j≥1 (j=0 would make xz=1), and

    B=j+xw z l=j+l√(xw(4D j+1)).

If j≥2 this gives (4); if j=1 and xw l²>1 then xw≡1 (4), xw l²≥4, also enough. In the remaining case x=w=l=j=1 we have D=(z²−1)/4, B=z+1, the two X's are DA and D(A+1) for some A. One multiple is even in units of D, whence `B|D A²` or `B|D(A+1)²` because B divides 4D. This pays a moving test, proving the improvement. The one-label claim follows from B³>8r and B≤B_k B_k′. ∎

At `p=409`, N=781=11·71, r=195, X=105 and 120, D=15, B=13: equality in (4), and neither moving test pays. The static test also misses both orientations (s=93, C=3 and 18). This is only a packet miss at a (★) zero, not an ES failure.

**Hostile check on the improvement.** The excluded equality family already contradicts the small-row screens: p≡−z mod z²−1. For z≡3 mod 8 this forces p≡5 mod 8. For z≡7 mod 8, (z−1)/2≡3 mod 4 divides p+1, triggering (★) at u=1. Thus (4) has a failure proof but this improvement by itself is not a new independent constraint once those screens pass.

## 5. Counting repeated charges globally

**Concentration (unconditional).** Over *all* R≤r<2R, the number of unordered pairs of different labels in the same packet r with `lcm(B_k,B_k′)≤T` is

    ≪ε (p R)^ε T³/R,             provided T³/(4R) < p².                 (5)

Indeed in §4's notation `B³/r=B²/D>4xw l² j`. There are `Oε((T³/R)^{1+ε})` tuples x,w,l,j by the divisor bound (zero if T³≤4R). But now **D|w p²−x**: multiply `xw z²≡1 mod 4D` by x and use `xz≡−p mod 4D`. The integer is nonzero by xw<p². Each D fixes z by its square, then y,N and the two labels. This proves (5), taking T≤2R without loss, shrinking ε as necessary. This argument uses actual divisibility, not an assumption that private primes recur across levels. In particular with R polynomially comparable to p and R≤p², outside `Oε((pR)^ε R^{1−6η})` packets in the dyad at most one label has `B_k≤R^{1/3−η}` for fixed 0<η<1/3, by using T=R^{2/3−2η}. No independence between orientations is used.

**Failure-dependent moment constraint.** Write `A(r)=min_{ℓ^e∥r} ℓ^{⌊e/2⌋+1}` for r>1, primes ℓ. If the moving tests all miss, every B_k≥A(r), since B_k∤r/B_k. Consequently, with σ>0 fixed,

    Σ_k B_k^(−σ) ≤ A(r)^(−σ) + τ(4r+1) (8r)^(−σ/6).

On the nonexceptional packets of (5) the second factor `(8r)^(−σ/6)` can be replaced by `R^{−σ(1/3−η)}`. The static version at s>1 uses `J_k=(s,C_k)`, `E_k=s/J_k`; the condition for a hit is E_k|J_k. If D′ divides both J's then xz≥4D′−1 and y≥4D′+1 in the proof of §4, hence N≥16D′²−1. Thus `lcm(E_k,E_k′)≥4s/√(N+1)` and under static failure

    Σ_k E_k^(−σ) ≤ A(s)^(−σ) + τ(N) (√(N+1)/(4s))^(σ/2).

These inequalities identify the shortage a positive argument would need to contradict. At a fixed positive mass threshold the moving test actually leaves very little room: the runner-up contributes o(1) even **without** failure, by the unconditional part of §4. In particular no positive lower bound above 1/2 for σ=1 at growing r is possible without forcing B_k=1, a stronger test than B_k|L_k. Even single low charges are sparse at the long end: there are `≪ε (pR)^ε T²(1+p/R)` labels with B_k≤T on this dyad, T≤2R. Set m=X_k/L_k, so m≤T(p+8R+1)/(4R) and `k|p B_k+m` by `m(4r)=B_k(p+k)`. For fixed B_k,m each divisor k determines r. In particular at R≍p even the unconditioned mass of any fixed number of top cost classes cannot have a positive density lower bound. Neither the aggregate inequality nor the high multiplicity of the §1 packet proves any shortage on the demand side.

**Replay and stress test** (single engine, EVIDENCE; F1–F4 in §2 apply, with the packing identities here purely integer and not intended to distinguish squares or other numerators unaided):

    (ulimit -v 500000; timeout 55 uv run --offline --no-project python scripts/z90_joint_charges.py)

For every 1≤r≤20000 the script checks the alias identities for each divisor c and the pair formulas. Across 48,444 labels (111,537 within-packet pairs) at 409,1201,2521,8813281 respectively, there are 72,846 / 71,541 / 71,145 / 69,807 aliases. Only 3 / 1 / 3 / 1 pairs meet B³≤32r, **all** on entirely missing moving packets. Of 9 / 15 / 20 / 18 top labels with B_k⁶≤8r, 5 / 12 / 17 / 14 are on entirely missing packets. These are not counts of ES triples. Missing-packet base rates among labels are 48400 / 48418 / 48422 / 48412 out of 48444, so top labels are actually underrepresented there. The first equality printed is r=5, k=3 and 7. The sparse tail is real; no suggestion that a repeated top charge must exist at a given p.

**Next question.** Can a *single* top charge be constrained across different r by an arithmetic relation, not the within-r moment? At fixed cost B and m=X_k/L_k the possible labels k are divisors of pB+m with `4m|p+k`, and the inverted expression is `h=(pB+m)/(mk)+B/m`. More precisely `m h=B+(pB+m)/k`. The missing test B∤L_k can be studied jointly over divisors of pB+m; B=1 alone returns the unary tied problem. A productive attack needs a transfer across different B,m forcing a paid valuation, or a different global invariant. No ES conclusion.

## 6. R1c: actual sharing on both sides of p i+j

**Right-product test.** Work with the primitive charges, not the unreduced inverse labels. Use positive coprime i,j, take *every* factorization `p i+j=k f`, and test the following two modes. We require p∤m in the moving chart (in particular m<p is fine); the static chart works for every m. Set B equal to the missing multiplier, not necessarily prime. Each line only needs the condition in the third column *before* payment.

|mode|B,m|precondition defining L|complement h|packet|
|---|---|---|---|---|
|I, moving|i,j|k=4mL−p|4fL=p h+1|k h=4BL+1|
|II, static|j,i|k=4mL−1|4fL=p+h|k h=4BL+p|

In both rows `m h=B+f` and payment is **B|L**. For I, `m(4fL−1)=p(f+B)` so h is integral. For II, `m(4fL−p)=f+B`. The packet column follows by substitution. Conversely the gcd choices in §§4–5 give exactly these primitive data (`m=X_k/L` or `C_k/L`, `B=r/L` or `s/L`, (B,m)=1; the gcd L equals the table L by coprimality). The complementary f is positive since `k(mh−B)=pB+m` or `pm+B`, respectively. Thus at a failure every slot above has a prime with `v_ℓ(B)>v_ℓ(L)`. In product language this forbids divisors **−p and −1 modulo 4ij** of the same integer `p i+j`; the preconditions use only 4j or 4i. This is a joint exclusion, not a way to count those two classes as independent. Under either mode payment gives a genuine split as in §4.

**Comparison to BRIDGE** (`799336ecb:notes/z90/BRIDGE.md` §§5–6 and the final complementary-S question there). The dictionary is for **actual factorizations**, not §5's supply of replacement digits. In `f1b05e8f0:notes/z90/BRIDGE.md` §§7–7.1, the (7.1) slots are actual with partial payment: k=A, s=eb² in §4 and E_k need not be paid. For an actual hit write `A S=p+4eb²`, `A=4ebF−1`. This is *exactly* a paid static label with k=A, h=S. For `g=(F,b)` take

    m=F/g, B=b/g, L=ebg, f=(FS−b)/g.

Indeed `p m+B=A f` and `B|L`. In the opposite direction take `e=L/B, b=B, F=m` on a paid label. Different g presentations are not new demands. Thus the original qR divisor is the left k; the complementary S is h, **not** generally the right f in the linear product. In JOINT alone, the p-independent product `1+4eb²` gives the moving chart, with the left factor now required to be −p mod 4eb. BRIDGE has extra sign, digit and size restrictions not implied by this dictionary.

**Collective cofactor bounds, unconditional.** Take *all* the table slots with B≤T<p (integer T; no bound on m other than as specified). Repetition below means exact equality of the whole factor k or f, not just of one prime dividing it. Count distinct primitive slots, not ordered pairs of slots.

1. In either mode, `≪ε T p^ε` slots have their f occurring again in that mode. In fact every such slot has h<2T. If h≥2T then f=mh−B≥h/2. For fixed f and mode, h lies in a single class mod 4f (in I, p∤f by the table). Here h<4f and **every** possible h′≤f+T≤2f, so h is forced. Then the interval `0<m h−f≤T` forces m too. For the bound, sum over h<2T: at each h, f divides Y_h or X_h, and there are at most `1+T/h` choices per divisor. This is where the *whole* progression matters, not just aliases in a selected strip.
2. If f occurs in both modes on **different products**, f≤T². Write the two rows with costs/other coefficients `(B,m)` and `(C,n)`, complements h,H. Then `hH≡1 mod4f` and `hH≥4f+1` since both are 3 mod 4. Thus `mn≡BC mod f` and, for f>T²,

       mn=(f+B)(f+C)/(hH) ≤ (f+T)²/(4f+1) < f.

   Hence mn=BC; coprimality gives `m=C,n=B`. This would be the **same** product and same k. This calculation rules out using large complementary factors repeatedly across different lines, even outside a box of small m.
3. In total `≪ε T^(3/2) p^ε` slots share their right factor with a different product, including cross-mode coincidences. For f≤T² and h≤T^(3/2) use the divisor summation of item 1 up to that height. For larger h, `m=(f+B)/h≤2√T`; each (B,m) affords only `p^o(1)` divisors. Use items 1–2 for larger f. No lower bound is claimed on how many slots exist at these sizes.
4. Restrict now to the full square `1≤i,j≤T`. A shared left factor on different products is <T², since it divides the nonzero determinant `ij′−i′j`; this applies to any shared divisor, irrespective of placement. In particular at `p≥T⁴` a slot cannot share **both** whole factors with different products (even two different partners), since kf>p. More generally on the full interval of m, for two moving slots sharing k one has `k|B m′−B′m`; moreover `m,m′|X_k`. If m=d u and m′=d v with d their gcd then `k|Bv−B′u` since (k,d)=1. Thus `k<T max(u,v)` and `d u v|X_k`. The same holds for two static slots with C_k. This does not forbid sharing small prime *parts* on both sides.

**Which constraint uses failure?** Large f can indeed occur in both modes at a single product. For the common factorization with B=i, m=j we have `m|X_k, B|C_k`. Payment I is now equivalent to `B|M`, payment II to `m|M`, because M=X_k−C_k and (B,m)=1. Thus failure forces both off the divisor set of M. These are precisely mixed tests of the sort in `notes/z89/OBSTRUCT.md` §2, not fresh independent pressure: `(X_k/m)+(C_k/B)≡0 mod k` by `k|pB+m`. For repeated same-mode f at fixed h the demands are all `B=m h−f` on the single wealth `L=Y_h/f` or `X_h/f`. Missing them means these progressions miss the divisor set of L. Swapping the factors f,L does not create independent trials. All scarcity bounds above hold **without** failure, even if some valuations are paid. None forces even one paid valuation in the full interval.

**Counterfactual test** (single engine, EVIDENCE). In the primitive square T=40 compare actual payments, then remove all products with i|M or j|M *before* grouping. This tests whether genuine sharing itself forces payment away from the easy mixed channel. This restriction is diagnostic, not implied for every slot at a failure. `scripts/z90_joint_products.py` checks the chart equations, right bounds, same-product test, left determinant bound and double-sharing cutoff. Counts are slots; same and cross can overlap. F1–F4: as §2, the arithmetic identities are not a primality or numerator discriminator, and these small boxes do not classify any whole input.

    (ulimit -v 500000; timeout 55 uv run --offline --no-project --with sympy python scripts/z90_joint_products.py)

* At 1724209, a (★) zero, 261/842 slots share the right factor with another product; 14 of these pay. After the removal 286 slots remain (7 paid). All **74** genuinely right-shared slots now miss, including 70 sharing in the same mode and 18 across modes. At 8813281 all ten remaining right-shared slots miss, despite three payments in 87 slots. In the uncut square at 8813281, 30/40 same-product twin slots pay but only 2/171 genuinely right-shared slots do.
* At 1201 the filtered system has 79 slots, zero payments despite 32 left-shared and 48 right-shared slots, six sharing both. The unfiltered system has 15 payments. These finite failures of the intermediate test give no eventual obstruction. Conversely the cut does not tautologically prevent payment: at 83449 two of 64 remaining right-shared slots pay.

**Assessment.** This rules out no unrestricted approach. A neutral multiplicity bound on shared cofactors is not the missing lower-tail inequality; small common prime *parts* could still interact, but the surviving last congruence is just as in BRIDGE. No reason found to expect more pressure from counting further overlaps.

## 7. R2 proposal: singular frames, not more charges

A substantially different question is to force the rank-two boundary in a count of **all** integral frames with three prescribed off-diagonal entries. For positive integers x,y,z let `G=4 diag(x,y,z)−p 11ᵀ`, with 1 the all-ones vector. By the determinant lemma, or conjugating by the inverse square root of the diagonal, G is singular iff the desired ES equation holds, and then G is positive semidefinite of rank two. So seek integral vectors of rank two, pairwise dot products −p and squared lengths ≡−p mod 4. Conversely any such integral frame gives a triple immediately. No representation theorem for the converse embedding is being used.

First obstruction (elementary): ambient I₃ is **impossible** at p≡1 (8). Each vector of squared norm 3 mod 4 has all three coordinates odd and squared norm 3 mod 8, forcing x,y,z all odd. Clearing the ES denominators modulo 2 contradicts this. In I₄ all three vectors must have the same parity pattern (three odd coordinates, with the same remaining coordinate since the dot products are odd); the fourth coordinate can change the norm by 4 mod 8. This does not yet show I₄ suffices. The exact test to try first is whether the aggregate count in a height box, with the diagonal entries varying, can separate rank three by a divisibility law that leaves a nonzero boundary count at hard p. A rank-three orbit divisor shared by rank two would be useless; test on actual ES triples and empty numerator-eight boxes first. Distinct from the word-specific embeddings in `TWO_FIBRES.md`; still to screen in depth against the Gram/level and T1 barriers, in particular `DIFF_DEEP.md`. No claim that local or genus representability or a power-size interior count forces that boundary.

## 8. R2a: exact I₄ multiplicity, including the content

For odd n and numerator M=4 or 8, take any solution with positive x,y,z and count integral frames with Gram `G=M diag(x,y,z)−n 11ᵀ`, in that specified order. Let g=(n,x,y,z), D the gcd of the three principal 2-minors of G. Write r₃ for ordered signed three-square representations. The exact I₄ weight is

    R₄(G) = 8 Σ_{d|g} d r₃(D/d²).                                      (6)

In particular the frame exists iff D is not of the form `4^j(8a+7)` by Legendre. This is a binary representation formula (no priority claim), not a genus implication that a suitable G exists.

*Proof.* The saturated kernel is a primitive line; any integral realization kills it, so this counts representations of the quotient binary lattice. Its discriminant is D: in a unimodular basis with the kernel last the adjugate has just one nonzero entry, the binary determinant; on transforming back the three principal minors are that determinant times the squares of the primitive kernel coordinates. The content is g by the entries of G, and some diagonal is odd (needed). Choose a basis with Gram `[A,C; C,B]`, A odd (the original unit coordinate vectors are primitive in the source; alternatively at least one of any quotient basis pair has odd norm).

Use the Hurwitz order, Euclidean for norm by rounding to nearest integer components or half-integer components (distance squared <1). For vectors X,Y of norms A,B and dot C the quaternion `X̄Y=C+w` has `w∈ℤ³, |w|²=D`. Conversely, for each w count right ideals of norm A containing C+w. A generator X̄ of norm A gives Y by division. Among its 24 unit associates exactly eight are integral: a half-integral generator has an integral associate by choosing the signs of a half-unit so its numerator reduces mod 4 to the conjugate numerator of the generator, making their product integral. For an integral generator of odd norm precisely the eight integral units keep it integral. Then `Y=X(C+w)/A` has odd denominator and is Hurwitz, hence integral.

For clarity the ideal count is elementary. Such ideals contain A times the order and have additive index A². At odd ℓ^a∥A the order modulo ℓ^a is the full 2 by 2 matrix ring (take i the quarter-turn and j symmetric trace zero with first row u,v, u²+v²=−1 by intersecting square sets mod ℓ and lifting; 1,i,j,ij are a basis). Right ideals correspond to restricting both columns to one subgroup of index ℓ^a. Over ℤ_ℓ the matrix of C+w has elementary-divisor valuations j≤k where j is the minimum valuation of its four coordinates and j+k=a+v_ℓ(B) by norm. The number of allowed column subgroups is `Σ_{t=0}^{min(a,j,v_ℓ(B))} ℓ^t`: in a Smith basis use generators `(ℓ^i,0),(s,ℓ^{a−i})` with `0≤i≤min(a,j)`, `a−i≤k`, s modulo ℓ^i and `ℓ^{k−a+i}s=0 mod ℓ^i`. If k≥a this gives ℓ^i choices; otherwise shift i down by a−k. CRT and summation over w now give (6).

At primes p≡1 (4), g=1 (all denominators divisible by p would imply M≤3). For M=4 in the normalized coordinates of `notes/z84/GEOM_LATTICE.md` Thm 1, D=4e on Type I and D=4pe on Type II. Indeed a principal minor is `4pxy/z`; in Type I divide all three by 4e to get d²,p²b²,p²t², and in II divide by 4pe to get b²,t²,p²f². The stated gcd follows by normalization. Thus lifts are not automatic: at 73 the triple (21,140,30660) has D=28 and no lift, while (20,210,30660) has D=40 and 192 frames.

## 9. Two normalizations

Keep x,y,z in a fixed order (sort when summing over solutions). At p≡1 (24), M=4, every frame count at the boundary is divisible by 192. Indeed D/4 cannot be a square, twice a square or thrice a square: for Type I use `(e/p)=−1` (`notes/z84/GEOM_LATTICE.md` Thm 3), for Type II use p∤e. Outside these classes the signed permutation orbits of three-square vectors have size 24 or 48. A rank-three frame has stabilizer of order at most two under the signed permutations of I₄, so also has count divisible by 192. This kills the naive orbit modulus, **not** the parity after division.

In fact the boundary weight `R₄/192 mod 2` is 1 precisely for Type I where the odd part of e has just one prime q to odd exponent, `q≡3,5 mod 8` and `v_q(e)≡1 mod 4`. To see this remove powers of four from D and put the result t. The size-24 orbits have either a zero or two equal absolute components. Thus `r₃(t)/24 ≡ r_{1,1}(t)/8 + r_{1,2}(t)/4 mod 2` with ordered signed representations by `a²+j b²` in each term. The two counts are respectively 4 and 2 times the divisor sums of the characters of discriminant −4 and −8 (unique factorization in the two norm-Euclidean rings). After halving each divisor sum an odd result requires exactly one odd prime with odd exponent, that exponent 1 mod 4 and that prime split. Exactly one of the fields splits it iff q≡3,5 mod 8. In II the odd exponent at p itself rules this out. This is an exact prime-factor filter on all triples, not a proof of nonzero parity.

## 10. A full-period frame count with two evaluations

Fix p≡1 (24) prime. Take x<y positive, x+y odd, p∤xy, A=4x−p>0, Q=4xy−p(x+y)>0. Then Q is odd and coprime to pA. Use every integer `0≤n≤(Q−1)/2` for which

    h=(x+y+8n²)/Q is integral,    z=p(ph+1)/4.

Here n is a normal coordinate, not the original denominator. Then h≡7 mod 8, z even, and `det G=32p² n²` for G at (x,y,z), M=4. The Gram is positive definite off n=0, positive semidefinite there. Put R(n)=R₄(G)/192, using zero if h is nonintegral. Keep the indicated order, no further swaps. For divisors g of (x,y) with g²|Q set D_g=Q/g² and

    c_g = 2^(ω(D_g)−1) if −2A is a square mod D_g, else 0.

D_g>1 because Q is −4x² mod A, impossible for a square since A≡3 mod 4 and (A,x)=1. Then

    Σ_n R(n) ≡ Σ_g c_g   (mod 2),       R(0) ≡ Σ_{g: Q|xg} c_g   (mod 2).    (7)

In particular the large total of interior frames does not enter as a volume heuristic. Even the pair count on the right, which need not test any three-term split, is only sensitive modulo 2 to **prime powers** D_g.

**Reflection step.** For these triples, all integral I₄ frames have the same location of the even coordinate in each column. The even row cannot be zero since at least one norm is 7 mod 8. The only possible stabilizer under signed permutations of ambient axes comes from equal rows up to sign. Two disjoint repetitions or a triple repetition force rank at most two in an ambient plane with determinant 4 or 3, excluded by the boundary discriminant classes of §9. Thus the count modulo 384 comes just from the twelve distinct reflection planes `r_i=±r_j`, without overlap. Each plane is `J=diag(2,1,1)`. It follows that R(n) modulo two equals the number of J frames divided by 16, the order of O(J), which acts freely: the two unit axes are permuted with signs, the other axis has its own sign. Already the first two vectors have trivial stabilizer since their even coordinate is not identically zero, their doubled coordinate is odd, and the two single coordinates have opposite parity. This counts all I₄ frames with the specified Gram, not only a selected orbit.

**Normal period.** Write u,v for the first two vectors in J. The third is pW: mod p the pair spans a nondegenerate plane (determinant 4Q), and its orthogonal line contains no nonzero vector of zero norm. We need W of norm h with both products −1. With ordinary coordinate cross product set `r=diag(1,2,2)(u×v)`. The real possibilities are

    W = (−yu−xv ± n r)/Q,

by orthogonality and `|r|²_J=8Q`. At n=0 use only one choice. As n ranges over the folded period, the two signs give every residue mod Q once. Integrality forces h integral automatically. Write `w=(v−u)/2`, integral by parity. The pair u,w has Gram `[A,−2x;−2x,x+y]` of determinant Q. If its saturation index in J is g, then g²|Q and `gcd(Q,r_1,r_2,r_3)=g` by the minors formula and oddness. For each orbit of u,v, the signed n making W integral form either no class or one class modulo Q/g. The latter contributes g (odd) to the period count in J/16.

**Which pairs contribute?** Solubility requires an integral functional with values −1,0 on u,w given by pairing with W. On the saturation its kernel is generated by w/g up to sign: u maps to −1, and the index of the original span is g. Thus `g|2x`, `g²|x+y`, giving g|x,y. Conversely g|x,y and g²|Q imply g²|x+y by p∤Q. Every primitive embedding of the lattice on u,w/g admits this functional from J: at odd primes extend the functional on a primitive submodule and use unimodularity, and at 2 the binary determinant is odd. Equivalently apply Smith reduction to those two linear equations. For such an integral W satisfying the two linear equations, `QW+yu+xv` is a rational multiple of r. We need only the following odd-prime check on that multiple.

At odd primes a primitive pair u,w/g is independent modulo every ℓ, and its normal `r/g` is primitive there. As `QW+yu+xv` is divisible by g, its coefficient on r is integral at every odd prime. Thus the equation `n r ≡ yu+xv mod Q` is soluble at all primes dividing Q, hence integrally by CRT. This argument needs no parity of W. Finally n=0 works iff `Q|(x+y)` and `Q|2xg` by primitivity of u,w/g, equivalently Q|xg (since g|y and p∤Q).

**Counting the primitive embeddings.** For fixed g the complement has rank one and norm 2D_g: the index of the orthogonal sum is D_g at odd primes by unimodularity and primitivity, and odd by the unit determinant at 2 of the binary part. More explicitly the gluing group injects into each discriminant group, and its squared size times 2 is the product of their orders; at each odd prime these facts force equal orders and full gluing. The binary discriminant group is cyclic with generator of pairing A/D_g by the inverse Gram and (A,Q)=1. In the rank-one complement the order-D_g part has pairing 2/D_g. The integral gluings therefore correspond to units t with `A+2t²≡0 mod D_g`, up to sign on the complement, since the binary basis is marked. Each such graph in the two discriminant groups gives an integral overlattice by inverse image, with both summands primitive. Every positive integral ternary lattice of determinant 2 is J: the Hermite bound gives a unit vector, and another after splitting it off in rank two. Hence exactly c_g orbits contribute. This proves (7).

**Character filter and its limit.** Form `R(0)+Σ_{n>0}R(n)(Z^n+Z^(−n))` over characteristic two at a primitive Q-th root of unity. Each soluble pair orbit with class containing zero contributes 1: the nonzero choices cancel in pairs at each n. Otherwise the contribution is the class sum over the signed residues plus its inverse, zero when g>1 by the geometric series. Thus if c₁=0 it isolates the boundary. This does **not** evaluate it independently: the same geometric series over signed residues without folding kills even the zero-containing classes of size g>1. A fixed root order does not suffice in general. No Frobenius or congruence shortcut (compare `TORSION_FIRING.md`), nor a claim that arbitrary weights give a computable nonzero index (`Z62_PARITY.md` §1).

## 11. R2a pressure tests and gap

Single-engine EVIDENCE; replay each command under `(ulimit -v 650000; timeout 60 …)`:

    uv run --offline --no-project --with sympy python scripts/z90_joint_frames.py
    uv run --offline --no-project --with sympy python scripts/z90_joint_reflect.py

The first uses least-denominator enumeration and (6), checking directly on its small rows n≤17 with second vector norm ≤70 by listing pairs and solving for the third. The second explicitly enumerates the J pairs, checks their linear congruences over a full signed period, compares the primitive embedding formula and the folded parity, and tests the boundary against (6). The finite period table gives the odd coefficients R(n), then the two *integer* counts Σ c_g and Σ g c_g (before mod 2).

|p,x,y|Q|odd n-slots (including 0 if odd weight)|soluble pair orbits|J/16 period|
|---|---:|---|---:|---:|
|73,19,464|5|2|1|1|
|73,21,150|117|9,30,48|1|3|
|97,25,850|125|0,50|2|6|
|241,99,154|11|0|1|1|
|577,150,3765|45|0|1|3|

The auxiliary `same pair` scan in `z90_joint_reflect.py` also tests even Q outside §10; in particular 193,50,1450 is examined separately in §12. The numerator-eight and square controls below are not tests of (7). Nor can 1 mod 24 simply be replaced by 1 mod 8: at 257, (x,y)=(72,597), Q=3, h=223, (6) gives 64 frames, since e=3 is now possible (Opus O2). Both 2 and 3 need to be residues in §9.

So an odd period can come entirely from rank three. At 97 the interior at n=50 has J/16 weight 3, cancelling the boundary of weight 1. At 577 the primitive-root filter has c₁=0 (−2A is nonsquare mod 3) and value 1; at the second 73 example c₁=0 for the same reason but the filter gives 0. No forced nonzero value. In particular the entire 73 solution list has no boundary of odd weight in this opposite-parity x,y cut (its three odd weights have e=10,5,11; the relevant x,y have the same parity). This does not refute an eventual assertion.

|Screen|R2a outcome|
|---|---|
|F1|Full ES at squares is not sterile. At 9 and 25 all 6 and 10 sorted triples lift; at 49 only 13 of 18. The prime argument uses p∤xy and the normalized character restrictions.|
|F2|At 8/11,17,131,241 no triples. At 241 for numerator four, six lifts of eight triples and R(0)=1 at (99,154). The h≡7, opposite parity and normalized p formulas use 4. No inference about R₈ on its large zeros.|
|F3|At 4545, 1742 of 2127 sorted solutions lift; no strict Type II or U₇ inference. No prime formula applied to Z₇.|
|F4|At 409,577 respectively 14/15 and 15/18 sorted ES triples lift despite (★) being empty. The normalized total R₄/192 has opposite parity (85 and 172). No composite 17401609 claim.|

The object differs from `TWO_FIBRES.md` A (an embedding of pre-existing words with positive sign) and `DIFF_DEEP.md` §§1–4 (supersingular realization of preselected Gram indices). The larger set here includes interior frames before testing singularity. Sorting avoids `Z62_PARITYF.md` Lemma 3.1. But the new pair evaluation in (7) has not yet supplied an interior-free count in terms of p. B2 persists at `Q|xg`, B3 forbids simply keeping an interior main term, and no p-average occurs. **Next attack:** group the signed normal periods by the primitive binary discriminant D_g (only prime powers survive in the total parity). Seek cancellation of *nonzero* phase classes across different marked pairs rather than within each geometric series. Test first whether the boundary-free classes can imbalance the total even after summing all markings: `Q=g²D_g` gives `(4x−p)(4y−p)=p²+4g²D_g`, a finite divisor search at fixed g,D_g. Do not assume those marks are independent, or count swaps again.

## 12. R2b: remove the opposite-parity cut

**Extension of (7).** Keep p≡1 (24), x<y positive, A>0, Q>0, p∤xy. Allow x,y **both even** as well as of opposite parity; do not allow both odd. Write `Q=S²·2^ε·R`, S a power of two, ε=0,1 and R odd. Fold the period at `n=S b`, `0≤b≤(R−1)/2`, retaining `h=(x+y+8n²)/Q` integral and 3 mod 4, otherwise weight zero. This includes every Type I boundary (its two p-free denominators cannot both be odd by clearing the ES equation). The §10 reflection reduction is unchanged: at least one of the first two norms is 7 mod 8. For the opposite-parity case z is even as before.

Take g|x,y with g²|Q and `v₂(g)=v₂(S)`. Put

    X=x/g,  Y=y/g,  H=(x+y)/g²,  D=Q/g²=2^ε d,  d odd.

Then H is integral by p∤Q. Discard ε=1 with X odd. Set `c_g=2^(ω(d)−1)` when −2A is a square mod d, zero otherwise. Here d>1: for ε=0 use §10; for ε=1, A≡7 mod 8, `(2/A)=1` but `(Q/A)=−1`. Then the full folded parity is again Σ c_g, and the rank-two parity is Σ c_g over **d|X**. For ε=1 the assumed even X makes the latter equivalent to D|X. Thus the enlarged period sees the full I₄ parity in §9, including e even. It does not force its nonvanishing.

*Proof and a second chart.* Work in J with u,v as in §10. Use `w=(v−u)/2` and let the third vector W now have products **−p**, i.e. it is not divided by p. Require W≡u mod 2, automatic for a frame with all three norms 3 mod 4 and these dot products (write J inside I₄). Since p∤xy, W=p times an integral vector as before. Its products with u,w are −p,0. On the saturation T of u,w the functional given by W has values in pℤ, and after dividing by p we obtain a basis u,w₀=w/g as in §10. Moreover `w₀·u≡0 mod 2` by the parity of W, hence g|x and also g|y. In this basis

    T=[A,−2X; −2X,H],     det T=D.

At 2, u has odd doubled coordinate and one odd single coordinate. If H is even, w₀ has both single coordinates even by its product with u, and the doubled coordinate odd by primitivity. Then H≡2 mod 4 and v₂(D)=1. Otherwise D is odd. This proves the claimed v₂(g).

For H odd the gluing count is as in §10. For H even the orthogonal primitive vector has **odd norm**: with u's second coordinate odd and third even, `diag(1,2,2)(u×w₀)/2` is integral with second coordinate even and third odd. It has norm D/2 and is primitive (at odd primes use primitivity of the pair). The gluing index is d; the odd-order cyclic subgroup on T has generator twice the vector dual to w₀, pairing 2A/d. The complement generator has pairing 1/d. Thus the gluing count up to sign is the claimed c_g in either case. Conversely every such gluing gives J by the determinant-2 argument and yields the specified pair, since `v=u+2g w₀`. Here and below `×` is the ordinary coordinate cross product.

The projection of W onto T is `W₀=−p(Hu+2Xw₀)/D`. For H even, its 2-adic residue is u+Xw₀, and the normal has a nonzero third coordinate mod 2 while u,w₀ have zero there. Thus exactly X even is allowed. For H odd the projection already reduces to u. In either case all W with the given parity and linear products are

    W = W₀ + (2p a/d) ν,

where ν is the primitive normal of norm `2d` when ε=0 and `d` when ε=1. Indeed the normal coefficient has denominator dividing d by the gluing, is even at 2 by the parity check, and is a multiple of p locally at p since W≡0 mod p. The gluing prescribes a single class a mod d for each pair orbit; W₀ has integral pairings with T and is integral at 2. Zero belongs to the class iff d|X by the two projection coefficients and `D=A H−4X²`. The norm divided by p² is `(H+8a²)/D`, so n=g a. In the folded variable b each signed class occurs g/S times (odd), counting both signs but n=0 once. This proves the extension.

**Early test.** `scripts/z90_joint_even.py` compares direct pair orbits with the phase formula (same replay wrapper as §11). At p=73 the previously lost pairs (20,210), (20,220), (22,110) all give odd boundary, at g=1,4,2 and D=10,5,11 respectively. At p=193, (50,1450) has odd coefficients at b=0,25 and thus zero total parity. The two small even grids in the script exercise 59 pairs including empty ones, not a proof by test.

## 13. Complete markings and a Type II channel

Keep p prime, 1 mod 24. Fix an odd prime q≡3,5 mod 8 with (q/p)=−1. Use D=q or 2q in §12. All marked pairs are obtained by

    pH+D=4XY,     X+Y=gH,     X<Y,     x=gX, y=gY,
    A=4gX−p>0,    A H=4X²+D,   (p,gXY)=1,

with X even if D=2q. Indeed `A(4gY−p)=p²+4g²D`; try every divisor A below the square root with A≡−p mod 4g. The cofactor has the same residue, and `g≤(p+D+4)/4` by X+Y≤XY+1. The derived H is integral by p∤g. Conversely these equations give §12, including the dyadic constraints. For D odd, H is odd, so x,y cannot both be odd; for D even, H≡2 mod 4. Each mark gives **one** soluble pair orbit: from `(D/A)=−1`, and A≡7 mod 8 if D is even, `(q/A)=−1`, giving `(-2A/q)=1` by reciprocity. Its folded phase is the unique `0≤a≤(q−1)/2` with `8a²≡−H mod q`. It vanishes iff q|X: use `AH=4X²+D`. Thus interior phase and zero are evaluated by the same calculation, without looking for a third denominator. But a test solely for H=0 mod q would already be the desired output.

**A different marking, not I₄ parity.** To see Type II put D=pq and distinguish the p-free denominator x. Take

    H=4XV−q>0,   X+pV=gH,   x=gX, y=pgV,
    A=4gX−p>0,   p∤gX,    (A/p)=1,    qg<X.

These are finite: `A(4gV−1)=p+4g²q`, `g≤(p+1)(q+1)/4` from `X+pV≤(p+1)XV`. Now `AH=4X²+pq`, and `(pq/A)=−1` implies `(q/A)=−1`. Thus −2A is a square modulo both p and q. Take the **primitive** embeddings of `[A,−2X;−2X,H]` in J. There are exactly two orbits by the odd-discriminant gluing of §10. Use v=u+2g w₀; the third vector W has products −p, hence projection `−(Hu+2Xw₀)/q`. Its class in the dual modulo the lattice has order dividing q. The gluing therefore gives

    W=−(Hu+2Xw₀)/q+(2a/q)ν,       |W|²=p(H+8a²)/q,

where ν has norm 2pq. Here impose W≡u mod 2. At 2 the projection already reduces to u; the normal coefficient has denominator dividing q by the order of the class. Each gluing selects a single a mod q. The two orbits thus have the same folded phase, again the unique solution up to sign of `8a²≡−H mod q`; **divide their combined count by two before taking parity**. This normalization of the selected J pairs is essential: the raw I₄ parity of Type II is zero. No claim is made about accounting for all Type II interiors.

At phase zero, q|X,V and `x,y,z=(gqR,pgqU,pqRU)` with `R=X/q, U=V/q`, since `H/q=4qRU−1`. The orientation qg<X means y<z and avoids counting the reversed boundary twice. Also x<y follows from `R=(pU+g)/(4qgU−1)<pU`. Conversely these triples with R>g, `4qRgU=R+g+pU` and `(A/p)=1` supply the marks. In particular at p=97, q=5 the mark `(H,g,X,V)=(995,1,25,10)` gives `(25,970,4850)`. This channel is genuinely nonempty and independent of using Type I as a sufficient condition.

## 14. Cancellation test

Compare phase histograms of the **entire** marked families for D=q, 2q and pq (denote these I, I′ and II, with the normalization and the II orientation qg<X above). First try I and II: if every nonzero bin of the combined histogram were even, parity of the total marked-pair count, evaluated before the normal lift, would be boundary parity. At the first q=5 this works for the §11 obstruction primes: at 73 the I histogram `(1,0,5)` and II `(0,0,1)` give precisely one zero-phase count modulo 2. At 97 the two are `(2,2,2)` and `(1,0,0)`, again giving odd boundary. But **at 193** they are `(1,2,4)` and `(1,0,1)`: odd total, even boundary. These bins are a mod sign, not winding labels n=g a. The extension to include I′ does not repair it: at 193 I′ contributes `(1,1,0)`.

**First nonlinear test.** At q=5 take the six parity bits of the two nonzero bins in each of I,I′,II. A fixed cancellation built from a linear combination of these counts and pair correlations (products, including between different types), with coefficients depending on p mod 5, must make its non-boundary polynomial vanish throughout that residue class. Over F₂, after reducing squares there are 21 nonconstant monomials of degree ≤2. Both evaluation matrices have full column rank: in class 3 at 25 inputs through 5113, class 2 at 26 inputs through 7057, p≡1 (24). Thus even a quadratic correction in **these six bits** cannot give a nontrivial identically cancelling interior. This does not test varying weights depending on the marks themselves, a higher-degree construction, or a claim beyond a threshold. A projector weighting each mark by `1−1[q∤H]` is vacuous: that is the split itself.

**Hard zero.** At q=11, 1249 and 3361 have the same residue p≡6 mod q and the same I and II pair counts, 17 and 4. At 1249 the I mark `(H,g,X,Y)=(341,2,242,440)` pays. At **3361≡1 mod 840**, both these families and I′ miss entirely: the I, I′ and II histograms are `(0,4,5,3,4,1)`, `(0,0,0,0,1,0)`, `(0,0,0,1,2,1)`. This is also the least nonresidue q there. It is not a failure across q; q=13 pays on I and I′. Compare `notes/z84/GEOM_LATTICE.md` §§7,12 for the prior failure of II₁ and I₁₁.

**Replay** (EVIDENCE, single engine; no independence or priority claim). The script checks the factorizations, symbols and actual triples at every zero bin, and does binary elimination.

    (ulimit -v 500000; timeout 65 uv run --offline --no-project --with sympy python scripts/z90_joint_marks.py)

### 14.1. Is any odd coefficient left? (EVIDENCE)

The §11 opposite-parity cut really can be empty in hard classes. The dyadic extension is not just a second description of the same visible set. `scripts/z90_joint_boundary.c` checks individual Type I boundary coefficients, **not** parity of their sum, using the following small direct control. For M=4,8 enumerate `p/M<x≤3p/M`, `k=Mx−p`, `r|x²` with `k|Mr+1`. Then `Q=x²/r, y=(px+Q)/k`; require y≥x. These give exactly the sorted Type I triples. Indeed for any such triple `z=pZ`, `Q=Mxy−p(x+y)=xy/Z`, so `Q|xy`, `Q≡−px mod y` and `Q=ky−px` imply `Q|p x²`. Since p∤xy we get Q|x², and `k|Mr+1` follows by reducing `px+Q` modulo k (x and Q are units there). Conversely `Mr+1=k h`, `Z=(ph+1)/M` is integral since p≡1 mod M, and `xy=QZ` by substitution. The normalized form of `GEOM_LATTICE` Thm 1 works with M replacing 4 by the same gcd proof; `z/y=b(Mebt−1)/(b+t)>1` for x=ebd≤y=etd. Therefore `Q=e d²` in that notation (d here is the denominator parameter), `e=gcd(x,y)²/Q`. For M=8 the solution doubles into one at M=4 with the same Gram and normalized level 2e. Thus the §9 odd-part test applies unchanged; the extra Q odd comparison at M=8 is on the *undoubled* variables, not the opposite parity of the doubled solution.

    (ulimit -v 500000; cc -O3 -Wall -Wextra -o /tmp/z90-jb scripts/z90_joint_boundary.c && timeout 60 /tmp/z90-jb 100000)
    (ulimit -v 650000; timeout 60 uv run --offline --no-project --with sympy python scripts/z90_joint_even.py)

Among the 1181 primes p≡1 (24) through 100000, exactly eight have no odd §9 coefficient with Q odd at M=4: 73,193,1489,2689,3433,4801,67369,78241 (the hard ones are 2689,67369,78241). None lacks an odd coefficient after allowing even Q. At M=8, 80 lack such an odd coefficient with Q odd, 12 even without the Q restriction; 241 has no triple at all. Single C enumeration; only small overlaps with §11. The fourth count column tests dropping the exponent 1 mod 4 restriction on q while retaining the single odd-exponent prime and Q odd; the zero counts do not change in this sample.

**Screens.** F1: (6) does not exclude squares. The primitive charts use a unit p-free pair in I and an actual prime in the decomposition of D=pq and in the character test in II. The external requirement `(q/p)=−1` on §13 marks is impossible for a Jacobi square; it is automatic for the Type I hits at D=q or 2q by `GEOM_LATTICE` Thm 3 after removing the square of the common factor of the two outer parameters, but is a restriction on II. The divisibility and sign steps for denominators at primes do not transfer to composite inputs like 4545 (F3). F2: the unit 4 is used in the marked factorization and in the norm parity; the actual numerator-eight controls above do not follow from the I₄ multiplicity alone. F4: includes p=409,577 where (★) itself has no witnesses. No implication for (★), R₈, U₇, or composite 17401609.

**Remaining question.** A visible boundary at some odd q would suffice, not a proof of ES from genus solubility. At fixed q the first nonlinear parity idea does not give that: the zero phase is still a tied class (`q|X`). A different experiment would sum over q *before* folding, using that for fixed p,g,A the divisibility `A|p²+4g²q` fixes q in one progression (II: `A|p+4g²q`). To avoid the tautological boundary projector one would need a relation on this prime sum which retains singular terms after removing phases. Simply choosing marks with q|X or counting p-compatible residues before testing A repeats B2 or BRIDGE. No such relation is established.

## 15. R2c: integral traces before folding

Use the §12 Type I marking and **sum over all primitive discriminants**, not just q. Take all `p/4<x≤3p/4`, `g|x`, X=x/g, A=4x−p. At each keep every

    0<D=A H−4X²≤p,  Y=gH−X>X,  p∤Y,  4∤D,

with X even if D even. Put d=D/(D,2), and keep −2A square mod d. Here (A,D)=1, (p,D)=1, since `D=4XY−pH`. This gives exactly the marked pairs of §12 in these cuts, each with multiplicity `c=2^(ω(d)−1)`; indeed y=gY, Q=g²D, and the 2-adic requirements follow from the displayed data. All Type I zero-phase pairs of §12 are inside: x is the least denominator and D|X. For each gluing use the *oriented* residue a mod d of §12, before folding the two signs into one normal period. Its additive order is exactly

    r=d/(d,X).

Indeed the order of the class of `W₀=−p(Hu+2Xw₀)/D` in the dual modulo the saturated pair is `d/(d,H,X)=d/(d,X)` by `AH=D+4X²` and the dyadic test. The gluing identifies it with the opposite class of `(2pa/d)ν` in the normal discriminant group, also of order d/(d,a). This proves the assertion even with prime powers and makes the order independent of the choice of gluing and sign.

Here is a pooled arithmetic constraint. Use a common multiple m of all d in the packet, let `F(u)=Σ exp(2πi u a/d)` with multiplicities c understood as summing over gluings, and take

    M_j = average of F(u₁+…+u_j) over j independent uniform units modulo m.

This averages only the winding parameters, with p and the entire list fixed. One does not construct m. By the Ramanujan sum (prime powers by subtraction, then CRT), `M_j=Σ c T(r)^j`, `T(r)=μ(r)/φ(r)`. For odd r>1, `−1/2≤T(r)≤1/8` (the smallest two distinct primes are 3,5). Thus with Z the integer number of zero-phase pair orbits, every subpacket satisfies

    ceil((8M_{2j+1}−M_{2j})/7) ≤ Z ≤ floor(M_{2j})      (j≥1).           (8)

In particular failure forces `8M₅≤M₄` on the **whole sum**, regardless of the total rank-three mass. This is not parity of individual marks. It works with true multiple occupancies, not just prime d, and uses no n=0 slice in defining the moments. However it is not automatically independent *information*: in the available arithmetic evaluation r=1 is exactly the paid test. Already for `4^j>Σ c` the upper rounding is exact by exponential suppression, but this alone merely gives a near-projector. The question is whether at low j one can get the sign of (8) by a method that does not know which labels fire.

**A positive comparator, not a proof.** Replace the normal residue of each gluing by a uniform residue mod d, retaining the packet, then for one gluing

    E T(r)^k = (1/d) ∏_{ℓ|d}(1+(−1)^k/(ℓ−1)^(k−1)).

There are φ(r) residues of order r. In particular E T⁵ / E T⁴ exceeds 1/2 uniformly: the deficit is at most the sum over integers n≥2 of `1/n⁴+1/n³`, below 1/2 by summing the first term and integrating the tails. Thus even the *unrounded* lower expression predicts `≫Σ c/d`. Contrast `4b12d84bb:notes/z90/BRIDGE.md` §§14–15: low-order products of agreement bits there lose the rare event on a smooth law. Here each complete unit translation already sees every prime power of d. This is not a small-conductor transfer, and a uniform normal residue is generally not an admissible gluing at that mark. We test a version respecting the local split sign below.

## 16. Where the traces live

**Pointwise concentration, unconditional apart from the §12 dictionary.** The whole packet has at most `p^(1+o(1))` orbits: at x,g there are at most `1+p/A` choices of D, and both divisor multiplicities and c are `p^o(1)`. For **each** order r, the mass is at most `p^(2/3+o(1))`, uniformly. Indeed put `t=(D,X)`, so `D=rt` even in the even-D case (X even). Since A is prime to X, `t|H`; hence t divides Y. Write `X=t u, Y=t v, H=t s`. Then

    u+v=g s,                 4tuv=p s+r,
    A s=4tu²+r,               A v=p u+g r,
    A(4g t v−p)=p²+4g²t r.

As `g t u=x≤3p/4`, one of `tu,gu,gt` is at most p^(2/3). Given that ordered pair (t,u), (g,u) or (g,t), one of the last three positive products fixes at most `p^o(1)` choices for A. This determines everything else: recover g from A and tu, t from A and gu, or u from A and gt. The number of pairs with product bounded by p^(2/3) costs just a harmonic factor. This is a fixed-p argument over **all** the markings simultaneously. It used no absence hypothesis.

Consequently for fixed j≥2 and R≥1,

    Σ_{r>R} c |T(r)|^j ≪ p^(2/3+o(1)) R^(1−j),

by `1/φ(r)≤r^(−1+o(1))`. In particular up to `O(p^(−1/12+o(1)))` **both M₄ and M₅** in (8) come from at most `p^(11/12+o(1))` orbits, those with r≤p^(1/4). One can cut just above `p^(2/9)` for o(1). **An additional implication of failure across all saturations.** The identity `A v=p u+g r` suggests the moving table of §6. Put ν=(u,g); since (r,u)=1 and (A,u)=1, ν divides v. The primitive cost and other coefficient would be `B=u/ν, m=g r/ν`. Its precondition `m|x` holds iff **r|t**, and then B automatically divides x/m. Equivalently, if r²|d, then `r|t`, `r|s` by `A s=4tu²+r`, and another allowed saturation at the same x,y has

    g′=g r,   X′=X/r,   Y′=Y/r,   H′=H/r²,   D′=D/r²=t/r.

It has zero phase since D′|X′. The dyadic condition survives since r is odd, and every prime in the new gluing test was already tested. Thus failure forces **r²∤d at every mark**, not just r>1 at the selected saturation. In fact this is sharp for unweighted existence in a fixed x,y fibre: at each odd ℓ the condition `r²|d` says `2vℓ(X)≥vℓ(d)`, equivalently `2vℓ(x)≥vℓ(Q)` independently of g, and the 2-part already holds. This is Q|x² again, not a way to force an extra independent payment. In the gluing range `r²∤d` might hold even for many very small r.

**Numerical pressure, EVIDENCE.** Run `(ulimit -v 600000; timeout 38 uv run --offline --no-project --with sympy python scripts/z90_joint_trace.py)`. Single factorization engine, all choices above, no selected g or sign of χ(X); exact orders. It checks the three product identities, checks actual zero-phase and resaturated triples by multiplication, and bounds the roundoff of each pooled expression by directed rational integer floors after grouping by order. For `p=73,97,193,241,409,577,1201,2689,3361,4801`, the j=2 lower rounding in (8) gives respectively `3,3,4,1,5,8,4,6,6,4`, each equal to Z. These are orbit masses, not distinct triples. At 241 even the unrounded j=1 lower expression is negative. At 4801 there are 18668 orbits, of which just 27 have r≤p^(1/4). The only extra r>1 mark in this panel with r²|d is p=193, x=50, g=2, d=125, r=5, recovering g′=10 from §12. This is not a test of whether any of these moments can be *estimated* without exact phases.

## 17. Missing resonances in an in-height packet

Here the cost of the smooth-law step can be isolated even without looking at composite d. At every sufficiently large p≡1 (24), take g=1,

    p^.15 ≤ A ≤ p^.20,    A≡3 mod 4,
    p^.94 ≤ q ≤ p/8,      q prime, q≡3 mod 8, (q/p)=−1,
    q≡−p²/4 mod A,        D=q.

These are actual primitive marks: `X=(p+A)/4`, `H=(4X²+q)/A`, `Y=H−X>X`; apply §13. The gluing exists, `q<X`, and both q and the complementary quotient `(p²+4q)/A` are within the §15 enumeration. The arithmetic bound below is relative to Dirichlet GRH as in `notes/z84/LIT_SCOUT.md` and `4b12d84bb:notes/z90/BRIDGE.md` §§2,5. It is not conditional ES.

**A local model with the correct gluing test.** At each mark, only as a comparator, replace A mod q by a uniform unit a with −2a square, and calculate the local X,H by `4X=p+a, aH=4X²`. The conditional chance of zero phase is `2/(q−1)`: −p is allowed since (2p/q)=1. Otherwise T=−1/(q−1). Thus the expected contribution to `(8M₅−M₄)/7` is `2/(q−1)+O(q^−4)` (only linearity of the final sum is used). This matches the quadratic sign and quantization, not global consistency of local digits.

**Actual arithmetic.** On each full dyad `[U,2U]` of this prime range and for every such A, the sum of 1/q is `≫1/(φ(A) log U)`. Use a fixed nonnegative smooth bump inside the dyad and orthogonality modulo 8A with the two-sign projector at p. The weighted Λ-sum has a main term a positive constant times `U/φ(8A)`; twisted characters are nonprincipal since p∤8A, and the total GRH error is `O(√U log² p)` after character averaging, also allowing prime powers. The power margins make this uniform. Summing the dyads gives `≫1/φ(A)`; summing A gives **≫log p**. The orbit count is at least `p^(1−o(1))` even from a final dyad near p/8.

Now delete A dividing **any** `p u+1` for `1≤u≤p^.06`. This deletes at most `p^(.06+o(1))` A by the divisor bound. Its entire comparator mass is o(1) even by spacing: for each A at most `1+p/A` q's cost `O(p^−.94)` each. Yet all surviving marks have **empty boundary**. Indeed q|X gives `X=q u` with u in this small range and, reducing `4q u=p+A` modulo A and using the q progression, `p u≡−1 mod A`. This argument deliberately deletes a p-dependent set of potential carriers, not an assertion that the full packet avoids them. It exhibits a precise failure of any smooth comparison stable under a change of negligible comparator mass. On either packet the actual fourth and fifth moments equal the actual zero mass up to o(1), since every nonzero order is q. Thus on the surviving packet even the positive model of order log p has the wrong sign for the lower expression (8).

**Assessment at the checkpoint.** The rank-sensitive picture does distinguish integral phases, but the only evaluation of the new positive test already locates the small orders. An estimate of its diagonal alone would lose an exact cancellation: on a miss of order q the zero-frequency-in-the-sum probability `Pr(q|u₁+⋯+u_j)` is about 1/q, but the whole translation average is `(−1/(q−1))^j`. This is not a random fluctuation to bound in absolute value. No pressure survives here on a hypothetical failure at **all** levels. The §11/§14 controls apply: the new panel uses actual prime character −1, unavailable at a Jacobi square; the moments themselves work for arbitrary formal phases and have no numerator-four or prime positivity by themselves. I would retire the frame route unless there is a way to control the sparse carrier set without estimating away its entire effect.

## 18. R3a. Plant a complementary pair on a near-full cut

The low-cut construction in `e9de73b0c:notes/z90/BRIDGE.md` §17 chooses the row k as a smooth product and deletes the exceptional high agreements. Instead I use that product as a **coefficient A** on the other side of a quadratic relation and use a whole cloud of independent root signs. This constructs exceptional high agreements with the large factor consumed as one integer. It is not a proof that a smooth k of BRIDGE's stated size hits.

**Theorem.** Assume the Dirichlet GRH input of BRIDGE §2, §17. Fix p≡1 (8) prime sufficiently large, put L=log p, V=L/log L, and let m be odd, `√V≤m≤.01 V`. Put `η=exp(−.002m)`, `Z=exp(.00005m)`. There are `≥exp((19−o(1))m log L)` distinct levels k≡3 (4) with

    X=(p+k)/4=u v,       d=u+v,       k=h d,       η p≤k≤3η p,
    A=4u−h=exp((20+o(1))m log L),     η A<h<2η A,
    d∼p/A,     (p/d)=−1,     d≡3 (4),   h≡1 (4).

In particular at the upper end d is `p^(.8+o(1))`, and at the lower end `d=k^(1−o(1))`. A is a squarefree product of m primes r in `(L^20,2L^20)`, all 3 mod 4 and negative at p. The divisors u and v are literally opposite modulo d, not just equidistributed on small projections. The displayed pair pays the whole Type II row **only if h=1**, not achieved here. The underlying identity is trivial for any root `A|p+4u²`: set `d=(p+4u²)/A`, `h=4u−A`, `v=d−u`; then `4uv=p+hd`. The point is the small positive interval for h with simultaneous prescriptions and distinct rows. Onset is astronomical: even a nonempty m range requires V≥10⁴, and the example s≥1 below requires m≥10⁸ log L.

The following prescriptions come simultaneously. Use odd coprime squarefree D,R whose prime factors are 3 mod 4, negative at p and >3. Write R=∏r_i. Choose odd integers Q_i>1 coprime to DR, 1 mod D and mod every r_j other than r_i, and primitive roots mod r_i. Put Q=∏Q_i. Require `N=Q D R²≤exp(.001m)`. The empty choices are allowed. Then

* `D|d`, `(D,h)=1`, `h=R h₀`, `(d,R)=1`, `(h₀,R)=1`, and **every prime of h₀ exceeds Z**, so `Ω(h₀)=O(log L)`.
* `Q|u`. For every subset I the actual complementary pair `u/Q_I, Q_I v` with `Q_I=∏_{i∈I}Q_i` is opposite mod D, and at r_i is opposite **iff** i∈I. The unmodified pair retains the whole high cut d. This prescribes primitive-order corrections, not just their signs; the corrected pairs are not asserted to retain all of d.

For instance choose `s=⌊10^−4√(m/log L)⌋` primes in each of D and R from `(L⁶,2L⁶)` with the indicated signs (same prime input). Least positive odd CRT lifts give `Q_i≤2DR`, well inside the cost bound, since `log N≤(12+o(1))s² log L+O(s log L)`. One may instead use one prescribed r_i of size `exp(c m)` for small fixed c and a primitive root of that order scale. No requirement of prime Q_i.

**Root packing.** Choose `z_D,z_R` with `4z²≡−p` on the respective moduli, possible by the signs. Require

    A≡−4z_D mod D,      A≡4Q z_R mod R.

Sample m independent primes as in BRIDGE §17 on `(L^20,2L^20)` with smooth log weights and the two signs for A, excluding factors of N. Each point has mass `O(log L/L^20)`. Every nonprincipal character on a modulus of size at most p² coprime to 4p has mean `O(L^−9)` by the explicit formula with the two sign projectors (imprimitive prime deletions included, and `O(log N)` excluded primes). Thus the probability of the prescribed product digit modulo DR is `(1+o(1))/φ(DR)`, by Fourier inversion. The same holds with m−2 draws uniformly for any target. Conditioning on any two equal draws and applying the latter bound shows repeats cost o(1) of the target probability.

At distinct primes let u run uniformly over the `2^m` root choices `4u²≡−p mod A`. For every `l≤exp(.005m)` coprime to NA and every b mod Nl, the variable

    t=(u−b)/(Nl) mod A

has discrepancy `O(exp(−.015m))` on the circle t/A for almost all the selected A (fractions here mean modular inverses). Indeed for any frequency `1≤j≤exp(.015m)` the modulus of its Fourier coefficient is

    ∏_{r|A} |cos(2π j z_r · (Nl A/r)^(−1)/r)|,

where z_r is either root and the inverse is taken mod r. The translation by b disappears, so there is no union bound over b. Retain the first `a=⌊m/4⌋` factors only. Conditional on their distinct values of product P, the remaining product is pointwise uniform up to relative o(1) modulo `P D R` on units: `(PDR) O(L^−9)^(m−a)=o(1)`. To upper bound the sum on distinct tuples, drop the remaining distinctness requirement **after** retaining only the first factors, putting the retained expression zero on products not coprime to P or when (l,P)>1. Under uniform units with the prescribed DR digit the inverses in these factors are independent uniform units. Except for at most `log j/(20 log L)=o(m)` primes dividing the frequency, each absolute cosine has mean ≤1/√2 by its second moment. Hence the conditional expectation with distinctness and coprimality indicators, given the DR digit, is at most `exp(−.08m)` for large p. Markov at `exp(−.04m)` and the union bound over l,j suffice. Erdős–Turán gives the stated discrepancy. Conditioning only on the digit and then discarding repeats avoids assuming independence of the CRT signs of the *sampled primes*.

**Simultaneous subproducts (plain version).** With D=R=1 and no extra product digit, the discrepancy conclusion holds for almost all tuples even after deleting *any* even number of factors up to `.0001m`, retaining the original η, Z and the optional U alone. Indeed for any specified retained tuple the proof still uses the first `⌊m/4⌋` retained factors, with at least `.749m` factors left for mixing for large m. The probability of failure on distinct retained tuples is `O(exp(−.020m))` from the Markov and union bounds. Sum over at most `exp(.002m)` deletion patterns, throwing out repeated primes in the original tuple only once. The selected root need not be the reduction of one coherent global root. The following interval and sieve argument then works on each retained product separately (with its own size in place of A).

**Paying an actual cut.** For such A require

    u≡0 mod Q,    u≡z_D mod D,    4u≡A+R mod R²,
    (1+η)A/4 < u < (1+2η)A/4.

At l=1 the fraction of root choices here is `η/(4N)+O(exp(−.015m))`, by writing the interval in the variable t. For each squarefree l≤exp(.005m) coprime to NA, additionally requiring `l|h=4u−A` gives `η/(4Nl)+O(exp(−.015m))` (odd l only). The interval is inside (0,A), so reduction modulo A introduces no multiplicity. Apply the lower linear sieve at level exp(.005m), s=100, to odd primes ≤Z outside NA with density 1/ℓ. The sieve product is ≫1/log Z by Mertens and the dimension-one upper product condition follows from the same theorem. Total remainder `O(exp(−.010m))` is negligible compared with `η/(N log Z)`. Primes of A cannot divide h, and those of Q,D,R are handled by the prescribed digits (at D, `h≡8z_D`; at R, `h≡R mod R²`). This gives h₀ as claimed.

Put `v=(p+h u)/A`. It is integral by the root equation, and `A d=p+4u²`. Hence `4uv=p+h(u+v)` with `v∼p/A`, and d has the stated sign by `p≡−4u² mod d` and d≡3 (4). At D the root forces D|d. At r_i we have `u≡Q z_R`, `4uv≡p`, so `u/Q_I+Q_I v≡0` iff `(Q/Q_I)²≡1`, precisely the stated mask. In particular (d,R)=1. No factors of v were required.

**Independent core powers.** We can simultaneously require U|u and W|v for arbitrary odd U,W coprime to one another and to N, with 3∤W, if `NUW≤exp(.001m)`. In the preceding proof replace N by NUW for the discrepancy and the exclusions. Choose any unit b modulo W with `4b²+p` a unit, possible by CRT since each prime has more than two units. Add `A≡4b+p/b mod W` to the product digit (use DRW instead of DR), and `u≡0 mod U, u≡b mod W` to the root constraints. Then `h≡−p/b mod W` is a unit and `v≡0 mod W`, as required. This permits actual prime powers without any demand on factorization of the remaining cofactors. For example take R=D=1, W=1, and use the squarefree core sampled as in BRIDGE §17 with `n=⌊.0001m/log L⌋` primes in `(L⁴,2L⁴)`. Its argument applies unchanged (n→∞ and the number of characters is ≤`O(exp(.02n))`), and U fits the cost. Every divisor of U divides X. Thus in these same high-cut rows **every** unit residue in both tags is attained on every cut `b′|k` with `b′≤exp(.01n)`; coprimality with U is automatic. This asserts occupancy, not near-uniformity of all X divisors with possible extra powers of those primes.

Finally each unordered product A costs at most `m!(O(log L/L^20))^m≤exp(−(19−o(1))m log L)`, and the target digit costs only exp(O(m)). Distinct A give distinct k: from the equations `h/u=4k/(p+k+4u²)`; two such fractions for the same k differ by `O(p^(.4+o(1)) /p)` whereas their separation if distinct is at least `p^(−.4−o(1))`. Equality forces the same u by strict monotonicity and hence the same A. This proves the theorem.

## 19. What is left to pay

The construction is a genuine large-cut congruence with `X=uv` and no splitting of v. Equivalently `p=4uv−h(u+v)`, so at h=1 this is (★), middle letter 1. In fact allowing A≡3 mod 4 but composite still gives only the same middle letter at h=1. The small-error advantage is from taking the full CRT cube for one coefficient **before** choosing the level, not taking the nearest root at one prime as in BRIDGE §2. At fixed α in `A=p^(α+o(1))` this gives `h/A≤exp(−c log p/log log p)`. The sign `(p/d)=−1` is on the paid cut; it does not certify the sign on k. The full row would require an actual pair with ratio −1 modulo k, not decisions on its two projections separately. In particular swapping by Q_I changes the high congruence unless `d|Q_I²−1` since u,v are units there. Hitting dR is not implied by hitting d and DR with different pairs. The price h₀ is not assumed to be prime. There is no conflict with the deletion estimate of BRIDGE §17 (here number exponent .95α against allowance α), `notes/z84/BUDGET_MULTI.md` A,C (no fixed forced prefix or universal generation guarantee) or `notes/z86/PAYMENT.md` A (the actual k here is `p^(1−o(1))`, not bounded by a function of the least nonresidue).

**EVIDENCE** (scaled parameters, single exact engine, not the asymptotic construction or a census):

    (ulimit -v 500000; timeout 12 uv run --offline --no-project --with sympy python scripts/z90_joint_plant.py)

This is a small scaled analogue (pools below 900 or 2200, m=1,3) with no quantitative bearing on the theorem. Take eligible odd one- and three-prime products from the indicated short lists with `16A²<p`, `0<h<A/2`. At the (★) zero 8813281 there are 13 labels, best h/A at `(A,h,u,v)=(659,9,167,13376)`, `d=13543`. At 11119687681 all six have h>1. A direct positive control at 3153419441929 is `A=431,h=1,u=108,v=7316518427`. For the integer 3189177846574333650961 use three primes, R=19, D=1, Q=3 (order 18), and keep `h≡19 mod 19²` with no factors through 7 in h/19. Five labels; at `A=191·263·1823`, `h=1167493`, `u=23185563`, `v=34825948858280` the planted high pair and the 19 correction are checked directly. Neither it nor the other four pays the full k by either pair. This is not a full row search.

**Screens / next attack.** F1 the split signs for A are impossible at coprime odd squares; F2 the h=1 equation and root scale are numerator-four, not a proof of 8/131 or 8/241 (the small panel at 241 is empty); F3 no prime input claims at 4545 or other composites; F4 h=1 cannot hold at any (★) zero and even successful rows by another split need not be (★). No ES conclusion. A positive next step needs to vary the *price along with the cut*. One precise test: for `A|p+4u²`, use a proper factor B of A and an independent CRT sign choice t modulo B. If `4t|B+1` and `4t²≡−p mod B`, this is an actual II₁ exit at B. One must enforce the divisibility while constructing the subproduct, not simply show that the full sign cube has a short element. This particular exit cannot suffice at the II₁ zeros; a simultaneous extension to `4e t|B+1, B|p+4e t²` with variable e is needed. The useful new freedom is prescribing ordinary digits of u and v while keeping an exponentially small relative error, not treating a partial split as paid.

## 20. R3b. Two-sided sign planting and an exact extension test

Keep p≡1 (8). Now choose e **before** drawing the coefficient primes. They will be 3 mod 4 with `(−ep/r)=1`, not necessarily `(−p/r)=1`. Take a retained product B and an omitted product C, coprime. Look for positive t,f with

    p f+t=B S,       4e t f−1=B H.                                    (9)

Then `B|p+4et²` and `B|4ep f²+1`. Conversely at a squarefree B with the indicated signs, choose either root t of `4et²≡−p` at each prime, with **linked** `f≡−t/p`. These are exactly the local conditions in (9). The full exit is `H|S`: for A′=BH one has `A′|pf+t`, `A′=4eft−1`; setting v=S/H gives `4eftv=pf+t+v`, hence the integral triple `etv, petf, pevf`. This really allows *variable e*. An omitted subproduct C can be absorbed at both ends if `C|(H,S)`; the remaining price is H/C, to divide S/C. If H=C this is an actual paid exit at BC. Also, even if H>C, **another sign choice** with small enough lifts on the same subproduct can win. The following construction forces a specified C into the gcd, not the last divisibility.

**Early hostile control.** The original split pool cannot be used unchanged. At the II₁ zero 3361 the two sorted Type II solutions have `(x,y/p,z/p)=(841,290,8410),(850,25,170)`. Therefore their possible coefficients 4y/p−1 or 4z/p−1 are `1159=19·61,33639=3·11213,99=3²·11,679=7·97`; none is supported on 3 mod 4 primes negative at p. The first solution has e=29, the second e=5 in normalized coordinates. This is a genuine reason to change the split law, not evidence against all large primes.

**Target for the constructive step.** With the parameters of §18 and `m` near `.01V`, force `B≡−1 mod4e` even with e of small polynomial size; force small positive lifts of **both** t and f, prescribe the absorbed digits on C, and make the unabsorbed H/C rough. This keeps the actual factors rather than replacement digits of p. There is a crucial scale distinction: `H=1+4e j` since B≡−1 mod4e, so `t f<B` would already force H=1. The target for the two roots is multiplicative height, not just small relative coordinates.

## 21. Absorbing the omitted sign block

**Theorem (inputs of §18 and Erdős–Turán–Koksma).** Let m now be the largest odd integer ≤.01V and use η,Z of §18. Fix **any** integer `1≤e≤p^.01` at this prescribed p. There are `≥p^(.18−o(1))` different squarefree B with m primes r from `(L^20,2L^20)`, all `r≡3 mod 4, (−ep/r)=1`, with `4e|B+1`. The following holds for each such B simultaneously for **every** squarefree `C≤exp(.001m)` with `(C,2epB)=1`, `C≡1 mod 4e`, `(-ep/ℓ)=1` for every ℓ|C. Each C can use a different point of the same linked sign cube on B. In (9) one can achieve

    η B < t,f < 2η B,       H=C w,       S=C z,
    w≡1 mod 4e,       (w,C)=1,       P⁻(w)>Z,       Ω(w)=O(log L).

Moreover one can prescribe **either sign independently at every prime of C** for t. Thus `A=B C` is itself an actual coefficient supporting these roots, with t,f measured relative to the potentially much smaller B. The proper-subproduct condition requires C>1. The always available C=1 gives the large-e range without any nontrivial omission. For `e≤exp(.0001m)` one may in particular take a prime C in `[exp(.0008m),2 exp(.0008m)]`: prescribe `1 mod 4e` and positive character at p, which suffices by reciprocity. The GRH estimate of §18 gives a main term of order at least `exp(.0007m)` in smooth log weight, dominating the error `O(exp(.0004m) log² p)`; C is larger than the primes in B. For fixed e one can instead take two additional distinct primes from the coefficient pool in inverse classes modulo 4e, both 3 mod 4 (choose any unit class 3 mod 4 and its inverse, and prescribe the p signs accordingly); plenty remain outside B. The assertion gives no nontrivial C in this size range when 4e exceeds the cutoff.

**Proof: a two-coordinate cube.** Use the §18 weighted prime sample now conditioned on `r≡3 mod 4` and `(-ep/r)=1`. Expanding the projectors, on any modulus `4e P` below p² with P prime to 4ep the only character exceptions are the principal and the mod-4 sign: the other two twists have a nontrivial p-component (including when e is a square or even). All remaining means are `O(L^−9)` as there. Take B≡−1 mod 4e; it has probability `(2+o(1))/φ(4e)`, with repeats negligible by the m−2 argument. The mass bound of §18 gives the stated count. The first-block mixing below still holds after any one coordinate is set aside, even though its value must be included in the product digit. Indeed after exposing this coordinate and the first `a=⌊m/4⌋` retained primes of product P, Fourier inversion for the remaining product is pointwise uniform up to relative o(1) on units of the right mod-4 sign modulo `4eP`, since

    (4eP) O(L^−9)^(m−a−1) ≤ exp((1+5−6.75+o(1)) m log L).

The principal coefficients lose o(1) to collisions with P by the prime mass bound. In particular the marginal of the retained block conditional on the target mod 4e is bounded by 1+o(1) times its original law. As in §18 we may upper bound expectations with distinctness indicators by dropping the last-block distinctness after fixing P.

Let B′ be B or B with one factor removed. On B′ use the linked roots t,f of (9), each local sign uniformly and independently chosen. For almost all selected tuples the following holds for every B′, every M≤exp(.007m) prime to B′ and every pair of shifts b,c: the points

    ((t−b)/M mod B′, (f−c)/M mod B′) / B′

have box discrepancy `O(exp(−.019m))`. In fact take frequencies (i,j) not both zero of absolute values ≤exp(.02m). The absolute Fourier product has factors

    |cos(2π (j−p i) f_r · (M B′/r)^(−1)/r)|,

where f_r is a fixed local root. This is **one sign per prime**, not independent t and f signs. The integer j−p i is nonzero and has `O(L/log L)` prime factors in the pool. Averaged over a retained prime before conditioning, the chance of hitting such a factor is `O(L^−19)`. On any other retained prime the mean absolute cosine over the inverse digit is ≤1/√2. Retaining a factors, mixing the rest modulo P and averaging the independent first draws therefore costs `≤(1+o(1))(1/√2+o(1))^a ≤exp(−.085m)` including the indicators (distinct, (M,B′)=1). This averaging over products is needed: the integer j−p i could contain many primes. Markov at `exp(−.03m)` and the union bound cost only `exp((.03+.04+.007+o(1))m)` before that saving. Two-dimensional Erdős–Turán–Koksma gives the discrepancy. In fact **all** the eligible B′ sign clouds thus coexist. The conclusion does not assert independent new demands from the same rational label.

**Exact two-sided absorption.** Pick the linked signs on C so `p f+t=4e t f−1=0 mod C`. Lift these to two prescribed residues mod C² keeping `v_ℓ(4e t f−1)=1` for all ℓ|C; the derivative in t is a unit there. For each such choice and the displayed size intervals, the fraction of root choices on B is

    ρ+O(exp(−.019m)),      ρ=η²/C⁴ ≥ exp(−.008m).

Indeed in each coordinate the interval for the shifted modular quotient has normalized length η/C²; it lies inside the complete period, using shifts in `[0,C²)`. For odd squarefree l≤exp(.005m) prime to eBC, imposing l|H costs the multiplicative main factor `φ(l)/l²` since there are φ(l) residue pairs, with error `O(l exp(−.019m))`. The total remainder is `O(exp(−.009m))`. The lower linear sieve at s=100, as in §18, leaves `≫ρ/log Z` with w free of all these primes up to Z. Factors of 2e are impossible and C was dealt with at the lift.

One must also avoid **repeated valuation at coefficient primes** r|B. Fix the sign at r. Among the r² pairs of lifts modulo r² of that prescribed pair mod r, precisely r have `4e t f≡1 mod r²`. Use the discrepancy for B′=B/r with M=C²r². Per such lift the two intervals in the new coordinates have normalized length `η B/(C²r² B′)=η/(C²r)`, so the bad fraction is at most `ρ/r+O(r exp(−.019m))`. Summing over r costs `o(ρ/log Z)`. Thus w is Z-rough and `Ω(w)≤log H/log Z=O(log L)`. Finally `w≡1 mod4e` by (9) and `BC≡−1 mod4e`. ∎

## 22. Actual exit and outstanding payment

At the selected lifts the necessary last condition for this particular split is `w|z`. Indeed `4eft−1=BC w`, `pf+t=BC z`; in root language the remaining primes must divide **both** integers to the required valuations. The theorem really imposes the full lifts on C, not just factors whose characters would allow them. But the roughness relates only to w. Equivalently `tf<BC` forces w=1 by the displayed congruence, whereas the constructed window has `η² B/C < tf/(BC) < 4η² B/C` (still power-sized, so the w=1 shortcut is actually unavailable in this window). Reusing both signs independently at a *new* prime would be invalid: f is fixed by t. We cannot select w and then apply the C conclusion to a new pair as though w stayed unchanged. The theorem controls simultaneous short positions on the modular hyperbola, not their product at its quantization threshold. `notes/z84/BUDGET_MULTI.md` A,C and `notes/z86/PAYMENT.md` A address prefix obstructions or universal budgets; here B is polynomial in p and no small prefix in the least nonresidue or universal coverage is asserted.

**Pressure, EVIDENCE.** `scripts/z90_joint_twist.py` tests all squarefree B≡3 mod 4 from 7 to 1499, `e>1` dividing `(B+1)/4`, both positive lifts below B/2. Prime factors of B need not all be 3 mod 4 here. This checks the algebra in a small analogue, not §21's asymptotic ranges. Single factorization engine, checks (9) and multiplies out every successful triple.

    (ulimit -v 500000; timeout 12 uv run --offline --no-project --with sympy python scripts/z90_joint_twist.py)

At the II₁ zeros 3361 and 11119687681, respectively 2/388 and 9/387 pairs actually pay, e.g. `(B,e,t,f)=(679,5,34,1)` and `(39,5,2,1)`. These have H=1. A genuine **proper**-subproduct exit at 3153419441929 is `(B,e,t,f,H)=(719,20,212,17,401)`: here H divides S and is coprime to B. The omitted 401 is itself 1 mod 4e. This was the only paid coprime H>1 among 300 labels in that panel. The mixed sign law is essential: 401 is 1 mod 4, not a §18 coefficient prime. At 3189177846574333650961 another exit uses H=33 at B=263. For these two successful extensions the script also checks that **no** divisor of `((B+1)/4)²` is −p/4 mod B; not even changing e can pay the smaller coefficient B directly. Thus the enlarged coefficient has done genuine work in the examples. F1: the supply uses the p component of the twist; for variable e, existence of roots alone need not fail at odd squares. F2: the proof uses the precise 4e digit, not 8e. F3: no transfer to 4545. F4: at 409,577,8813281 the same test pays 4,7,5 times, respectively, beyond the (★) restriction. No ES proof or disproof.

**Proposed next point of attack.** Do not discard the unused freedom in e *after* obtaining a lift. For fixed B,C,t,f, the allowed positive `e′=e+BC j` keep `z=(pf+t)/(BC)` fixed and replace w by `w+4tf j`. Therefore **any** divisor of z in this progression gives a true larger coefficient, even if it is not the first rough w. For example, the script's separate `shift` column (C=1, not counted among the direct successes) checks at `3153419441929` that `(B,e,t,f)=(167,3,58,6)` has `w=25` not dividing z but `25199401≡25 mod 1392` dividing z: changing e to 3023204 really pays, verified by multiplying the three denominators. Conversely it is not enough to sample an independent z for each j. More aggressively permit negative j when e is large, or release one of the C factors and switch the progression with it. A useful next test would force the relevant residue among actual divisors of z for a prescribed p while varying the two root lifts; the tied modulus `4tf` and the alias `BC·(w+4tfj)` must both be retained.
