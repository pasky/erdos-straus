## §0
Result: The ≍H log D distinct inverse labels need not be distinct demands; after alias collapse repeated small charges concentrate on divisors of w p²−x, and genuine right cofactor sharing across products has the unconditional bounds in §6. Label: PROVED (elementary including divisor bound in §§4–6; §1 rel. Burgess and Weil for Kloosterman/Salié sums); EVIDENCE (tests)
Scope: Pointwise supply and exclusions, not a proof of any eventual ES assertion. The short two-level payment assertion J fails at 1201.
Review: cross-model Opus `data/z90/xreview/REVIEW_JOINT_OPUS.md` at 44cb85c03 (review file at 63ff744c4); required R1,R2 alias corrections applied including reduced-count tests. §6 onward unreviewed.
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

**Comparison to BRIDGE** (`799336ecb:notes/z90/BRIDGE.md` §§5–6 and the final complementary-S question there). Write `A S=p+4eb²`, `A=4ebF−1`. This is *exactly* a paid static label with k=A, h=S. For `g=(F,b)` take

    m=F/g, B=b/g, L=ebg, f=(FS−b)/g.

Indeed `p m+B=A f` and `B|L`. In the opposite direction take `e=L/B, b=B, F=m` on a paid label. Different g presentations are not new demands. Thus the original qR divisor is the left k; the complementary S is h, **not** generally the right f in the linear product. The p-independent product `1+4eb²` is the partnered moving chart, with the left factor now required to be −p mod 4eb. BRIDGE has extra sign, digit and size restrictions not implied by this dictionary.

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
