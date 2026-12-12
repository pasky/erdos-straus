## §0
Result: A hypothetical prime failure forces ≍H log D distinct inverses to carry simultaneous divisor deficits; after alias collapse, repeated small charges across the full progression concentrate on explicit divisors of w p²−x, too sparsely to force a shortage by the tested bounds. Label: PROVED (elementary in §§4–5; §1 rel. Burgess and Weil for Kloosterman/Salié sums); EVIDENCE (tests)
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

## 4. R1b: full price progression, alias collapse, shortage at the top

Use every factorization `N=4r+1=k h`, k,h positive 3 mod 4, including both orientations. The same r may occur at many h. Let `L_k=(r,X_k)`, `B_k=r/L_k`. For every occurrence in §1 we have `r=c a`. Conversely each `c|L_k` gives an occurrence since `4Y_h=h p+1=4h X_k−4r`; put `t=Y_h/c, d=X_k/c, a=r/c`. Thus there are exactly τ(L_k) aliases at k, and **every one** has the same moving hit indicator `r|X_k²`, equivalently `B_k|L_k`. For instance `a|d²c` is precisely that condition. In fact `a/t=r/Y_h` is constant over those aliases. Two labels represent the same ordered ratio on the same Y row only if they have the same r,k. Swapping the two terms in that ratio requires `r*=Y_h²/r`; this is integral **iff** paid, since `(r,Y_h)=L_k`. When integral, `4r*≡−1 mod h` by `4Y_h≡1` and `4r≡−1`, giving the partner `k*=(4r*+1)/h`. The partner is distinct, as r=Y_h would require h|2. Thus hits have a twofold orientation symmetry after alias collapse and misses have none. Merely interchanging k,h need not preserve payment. The static grid test at k,h is `s=r−M>0, s|C_k²`, `C_k=(k+1)/4`, as a separate test: since `4s≡−p mod k`, the ratio s/C_k is −p mod k. This need not be the static test of the alias at that same h. Indeed `uv|C_k` in (1) gives static label `s′=C_k v/u`, with `k|4s′+p` but no requirement that s′=s. No solution assumption is needed for these identities.

**Shortage lemma (elementary).** Fix r and any two different labels k, k′ dividing N as above. Write D=(L_k,L_k′) and B=r/D=lcm(B_k,B_k′). Unconditionally `B≥1+√(4D+1)`. Under simultaneous failure of the moving tests this sharpens to

    B ≥ 2+√(8D+1).                                                   (4)

In particular at most one label in the full packet can have `B_k≤(8r)^(1/6)` at a failure. The single survivor, if any, must have `B_k≥2` and `B_k∤L_k`.

*Proof.* Write the two divisors in increasing order as xz, xy with y>z, (y,z)=1, and N=xwyz. Since both are −p mod 4D and x is prime to 4D, `y=z+4D l` with l positive. Then `xw z²=4D j+1`, j≥1 (j=0 would make xz=1), and

    B=j+xw z l=j+l√(xw(4D j+1)).

If j≥2 this gives (4); if j=1 and xw l²>1 then xw≡1 (4), xw l²≥4, also enough. In the remaining case x=w=l=j=1 we have D=(z²−1)/4, B=z+1, the two X's are DA and D(A+1) for some A. One multiple is even in units of D, whence `B|D A²` or `B|D(A+1)²` because B divides 4D. This pays a moving test, proving the improvement. The one-label claim follows from B³>8r and B≤B_k B_k′. ∎

At `p=409`, N=781=11·71, r=195, X=105 and 120, D=15, B=13: equality in (4), and neither moving test pays. The static test also misses both orientations (s=93, C=3 and 18). This is only a packet miss at a (★) zero, not an ES failure.

**Hostile check on the improvement.** The excluded equality family already contradicts the small-row screens: p≡−z mod z²−1. For z≡3 mod 8 this forces p≡5 mod 8. For z≡7 mod 8, (z−1)/2≡3 mod 4 divides p+1, triggering (★) at u=1. Thus (4) has a failure proof but this improvement by itself is not a new independent constraint once those screens pass.

## 5. Counting repeated charges globally

**Concentration (unconditional).** Over *all* R≤r<2R, the number of unordered pairs of different labels with `lcm(B_k,B_k′)≤T` is

    ≪ε (p R)^ε T³/R,             provided T³/(4R) < p².                 (5)

Indeed in §4's notation `B³/r=B²/D>4xw l² j`. There are `Oε((T³/R)^{1+ε})` tuples x,w,l,j by the divisor bound (zero if T³≤4R). But now **D|w p²−x**: multiply `xw z²≡1 mod 4D` by x and use `xz≡−p mod 4D`. The integer is nonzero by xw<p². Each D fixes z by its square, then y,N and the two labels. This proves (5), taking T≤2R without loss, shrinking ε as necessary. This argument uses actual divisibility, not an assumption that private primes recur across levels. In particular with R polynomially comparable to p and R≤p², outside `Oε((pR)^ε R^{1−6η})` packets in the dyad at most one label has `B_k≤R^{1/3−η}` for fixed 0<η<1/3, by using T=R^{2/3−2η}. No independence between orientations is used.

**Failure-dependent moment constraint.** Write `A(r)=min_{ℓ^e∥r} ℓ^{⌊e/2⌋+1}` for r>1, primes ℓ. If the moving tests all miss, every B_k≥A(r), since B_k∤r/B_k. Consequently, with σ>0 fixed,

    Σ_k B_k^(−σ) ≤ A(r)^(−σ) + τ(4r+1) (8r)^(−σ/6).

On the nonexceptional packets of (5) the second factor `(8r)^(−σ/6)` can be replaced by `R^{−σ(1/3−η)}`. The static version at s>1 uses `J_k=(s,C_k)`, `E_k=s/J_k`; the condition for a hit is E_k|J_k. If D′ divides both J's then xz≥4D′−1 and y≥4D′+1 in the proof of §4, hence N≥16D′²−1. Thus `lcm(E_k,E_k′)≥4s/√(N+1)` and under static failure

    Σ_k E_k^(−σ) ≤ A(s)^(−σ) + τ(N) (√(N+1)/(4s))^(σ/2).

These inequalities identify the shortage a positive argument would need to contradict. At a fixed positive mass threshold the moving test actually leaves very little room: the runner-up contributes o(1) even **without** failure, by the unconditional part of §4. In particular no positive lower bound above 1/2 for σ=1 at growing r is possible without forcing B_k=1, a stronger test than B_k|L_k. Even single low charges are sparse at the long end: there are `≪ε (pR)^ε T²(1+p/R)` labels with B_k≤T on this dyad, T≤2R. Set m=X_k/L_k, so m≤T(p+8R+1)/(4R) and `k|p B_k+m` by `m(4r)=B_k(p+k)`. For fixed B_k,m each divisor k determines r. In particular at R≍p even the unconditioned mass of any fixed number of top cost classes cannot have a positive density lower bound. Neither the aggregate inequality nor the high multiplicity of the §1 packet proves any shortage on the demand side.

**Replay and stress test** (single engine, EVIDENCE; F1–F4 in §2 apply, with the packing identities here purely integer and not intended to distinguish squares or other numerators unaided):

    (ulimit -v 500000; timeout 55 uv run --offline --no-project python scripts/z90_joint_charges.py)

For every 1≤r≤20000 the script checks the alias identities for each divisor c and the pair formulas. Across 48,444 labels (111,537 within-packet pairs) at 409,1201,2521,8813281 respectively, there are 72,846 / 71,541 / 71,145 / 69,807 aliases. Only 3 / 1 / 3 / 1 pairs meet B³≤32r, **all** on entirely missing moving packets. Of 9 / 15 / 20 / 18 top labels with B_k⁶≤8r, 5 / 12 / 17 / 14 are on entirely missing packets. These are not counts of ES triples. The sparse tail is real; no suggestion that a repeated top charge must exist at a given p.

**Next question.** Can a *single* top charge be constrained across different r by an arithmetic relation, not the within-r moment? At fixed cost B and m=X_k/L_k the possible labels k are divisors of pB+m with `4m|p+k`, and the inverted expression is `h=(pB+m)/(mk)+B/m`. More precisely `m h=B+(pB+m)/k`. The missing test B∤L_k can be studied jointly over divisors of pB+m; B=1 alone returns the unary tied problem. A productive attack needs a transfer across different B,m forcing a paid valuation, or a different global invariant. No ES conclusion.
