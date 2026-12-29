# SHOULDER — buying an earlier minimum with only part of the coefficient

## §0

Result: An elementary lock for all but `(1+Y⁸/p)p^{o(1)}` candidate Type II roots W up to Y at a prescribed prime extends the opening range from an automatic lock below exponent 1/8 to a power-saving exceptional count below 1/7. In particular (together with a new divisor choice) the four-step construction of [PUSH](PUSH.md) §§1–3 works for every eligible m up to `p^.156` rather than `p^.124`.

Label: §1 PROVED (elementary, including the divisor bound; compare [CHARGE](../z129/CHARGE.md) §3). §§2–3 first two arrows PROVED relative to PUSH §1 at `1a8d3708c` (the §1 Type II split was corrected since the original `f4b35986b` and re-audited in [I](../../data/z132/xreview/REVIEW_PUSH_OPUSI.md); §§2–3 there are the method, not the numerical range used here), [MESH](../z131/MESH.md) §§1–5, including the CHARGE lock, Dirichlet GRH (external Lean check reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed), GRH prime-character bounds, Mertens, CRT, reciprocity, Bonferroni, partial summation and elementary moments. All four arrows CONDITIONAL also on the estimates and inputs of [THREE](../z131/THREE.md) §§0–2, in particular INTERSECT (1),(9), SIDESTEP (4) and Hughes arXiv:2612.15815v1 proof internals as adapted there (unrefereed). The z131 texts and CHARGE are at `471e59584`.

Scope: At fixed p in a divisor family. Not a supply of m at a prescribed prime, or an improvement to ES coverage. Unrestricted minimum over both types, all lifts and all credits at each selected level; **not** over levels. At each move a displayed minimizer pays the preceding debt; not necessarily the price or older credit. Numerically vacuous; the progression margin `.00005` and deletion margin `.0012` are asymptotic only. No effective onset or iteration to debt 1.

Review: Cross-lab Opus ACCEPT-WITH-FIXES at `6ae1bf278`: [A](../../data/z132/xreview/REVIEW_SHOULDER_OPUS.md) `042b7b3b0` (divisor proof and PUSH lock line by line, exponent check of §§2–3; 553 toy exceptions and 500 first arrows), [B](../../data/z132/xreview/REVIEW_SHOULDER_OPUSB.md) `3404c2277` (all sections and PUSH inequality, 5178 toy levels and 396 builds). No check of the underlying analytic inputs. Requested clarifications and corrected PUSH pin added after audit.

Triage: NULL (partial descent on a family).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|No split t of class 3 mod 4 at odd unit squares. The elementary exception estimate is not the forcing step.|
|F2 numerator eight|The same 4 occurs in the credit identity and the sign projection; no C-even requirement, no prediction at 131,241.|
|F3 composites|Prime p used in the sign projections and the direct-level unit arguments. No claim for 4545.|
|F4 restricted|Not even an ES solution. No claim on ★, López or II₁ at 409,2521,3361.|

The large families below are families of **unpaid** minima. Even near squares, averaging in §§2–3 is over auxiliary primes at fixed p. Any final tied-divisor choice remains to be made.

## 1. A divisor bound for broken locks

Let p be a sufficiently large prime `1 mod 4`. At a direct `k≡3 mod 4`, `0<k<p`, put `x=(p+k)/4`. Use positive integers

    F|x,   k|T+4F u²,   T=1 (I) or p (II),
    a=(u,x/F),   v=x/(Fa),   debt h=u/a,   credit Fa.

**Lemma.** Take any `2≤Y≤p^.15`. Except at `≤(1+Y⁸/p) p^{o(1)}` integers `1<W≤Y`, the following holds simultaneously for every t up to `p^{o(1)}` (fix such a cutoff in advance). If `k=(p+4W²)/t` is an integral direct level with `(x,W)=1`, then its unrestricted minimum is W, uniquely at `F=1,u=W` of Type II. The bound is uniform in Y. Thus at `Y=p^{α+o(1)}` with `0<α<1/7` the exceptions have a power saving against Y; the direct size test CHARGE (2) gives an automatic lock below `1/8`.

**Proof.** Consider any lift with `h≤W`. As `x≡−W² mod k`, multiplying the basic congruence by v gives

    II: k|v+a h²,        I: k|v−4W² a h².

If `v≥k/2`, then `F a²≤(x/v)²=p^{o(1)}` (as an upper bound). In the original congruence I is impossible, and II forces `F u²=W²` by size. Since `Fa|x` this gives `F=a=1`, `u=W`. If `v<k/2`, II requires `a≥k/(2W²)` and `Fv²≤(x/a)²≤W⁴ p^{o(1)}`. But multiplying by `Fv` gives `k|Fv²−W² h²`, forcing equality since `k≥p^{1−o(1)}`. This contradicts `(W,x)=1`.

It remains to count I when `v<k/2`. Put

    r=(4W² a h²−v)/k,      s=(Fv²+4W⁴ h²)/k.

These are integers, the second by multiplication by `Fv`. Both are positive: `4W² a h²−v>−k/2` gives `r≥0`, and `r=0` would give `W|v`. Now `4W⁴ h²≪p^.9`, so `Fv²≥k/2`. From `4x=k(t+1)−4W²` we get

    r F v=(t+1)W² h²−s,        F r² s≤2(r Fv)²/k≤(Y⁸/p) p^{o(1)}.

Here `sk≤2Fv²` gives the first inequality and `0<rFv≤(t+1)W²h²` gives the second. **Both** quotients can thus be fixed cheaply. Modulo `W²` we have `r² F² v²≡s²` and `t Fv²≡ps`, so

    W² | s(p F r² − t s).                                            (1)

The right side is nonzero since `ts≤p^{.2+o(1)}<p`, and bounded by a fixed power of p. For fixed `F,r,s,t` this leaves `p^{o(1)}` choices of W. There are at most `(1+Y⁸/p)p^{o(1)}` tuples by the product bound and the divisor bound. This proves the lemma. ∎

## 2. Sharing the cost between a release and the lock

Take p in the six Mordell classes and use `L=log p, w=log L, X=p^.05`. Suppose

    m|5p+1,      m≡11 mod 20,      1024 X²≤m≤p^.156.                 (2)

**Theorem.** Under the inputs in §0 the following Type II lifts attain successive unrestricted minima, in (exhibited credit, debt) notation, for each sufficiently large such p:

    (1,W) → (Gd,H) → (H,b) → (bs,c) → (cj,z),
    W|G,    W/H≫p^.025,    H>4b,    X<b<2X,
    X/4<c<X/2,       X L^−.005<z<2X L^−.005,
    d=(5p+1)/m,       G=(m+H²)/20.

The last three moves have the same counts as THREE (`≥X L^−.391` distinct b and `≥X L^−1.80` distinct c, not a product count). The construction here works also below PUSH's upper limit; there the original `W=G` gives a stronger opening ratio. We make **no** claim that primes satisfying (2) escape previously known solutions; in particular PUSH §4 and [z127 WILD](../z127/WILD.md) §2 apply.

We adapt PUSH §2. Use MESH at `B=D, D|b, g₀=1` as in THREE §1 and take each split profiled P of MESH §2. Thus `P=p^{o(1)}` and all its prime factors exceed `L^{10⁹}`. We must still retain enough split primes `Q<q≤2Q`, `Q=32X/P`, giving `4H−1=Pq` and `H≡3 mod 10`, `(H,m)=1`. To keep the opening root smaller than G we require a **released prime**

    p^.0249 < l ≤ p^.02495,     l∤m,      (−m/l)=1,       l|G,
    W=G/l,      t|p+4W²,       (W,(t+1)/4)=1                         (3)

for some prime t as below. In this display the sign at l is Legendre. The reciprocal sum of the allowed l before testing `l|G` is bounded below by a positive constant by partial summation of the GRH prime bound, since `−m` is nonsquare and the conductor is `≤4m`. The use of a whole fixed-width band of log-scales here is important; a single dyad would cost a log power.

Fix l. Impose `H²≡−m mod l` in one of the two opposite classes making `4H−1` a unit, and `Pq≡11 mod 40`. These are one reduced class modulo `40l` for q. The proportion of all split q (`−p` square mod q) in it is `≫1/l`. Even conditional on it we have relative equidistribution on each unit class of any further coprime modulus of size `p^{o(1)}` prime to p. Indeed project by characters as in MESH §2; the split twist stays ramified at p. The GRH error `O(√Q L²)` for log weights in one joint class costs relative `p^{−.025+.02495+o(1)}` or less. This is the reason for the upper cutoff on l.

For this l take primes `L⁸<t≤L¹⁶`, `t≡3 mod 8`, `t≡1 mod 15`, not dividing m, with

    (−p/t)=1,       ((m²+100l²p)/t)=−1.

Their reciprocal sum is `≫1` uniformly. As in PUSH, `m²+100l²p≡5 mod 8` is odd and coprime to `5p`, so its squarefree part is neither 1 nor 3 and contains a prime outside `2,3,5,p`. This proves independence of the characters after the fixed congruences; the same GRH bound with log-conductor `O(L)` and partial summation suffices. For `Z²≡−p mod t`, the two units `−m±10l Z` have nonsquare product. Choose the square one and take one of its two square roots H with `4H−1` nonzero mod t. This class has probability asymptotic to `1/(t−1)` and ensures `t|p+4W²`.

For each t exclude `m+H²≡0 mod r` for `r|(t+1)/4` prime, and `H≡0 mod r` for primes `r|m`, `r≤L²`. The former primes are all at least 7. As in PUSH at most two of `r−1` unit classes are excluded for `r≥7` and at most one at 3. We have `l∤40Pt` by size. No r is l or divides `40Pt`; testing `r|m` here means a prime factor of m, not a new residue condition on q. The survival product is `≫w^−2` by Mertens. This model count, including the prescribed orientation at t, transfers with negligible relative error by lower Bonferroni at odd order just above `100w`: the first omitted model cost relative to the t class is at most `(O(log w))^j/j!` at that order j, and across the `exp(O(w²))` terms the additional moduli and counts of residue classes are `exp(O(w²))=p^{o(1)}`. Two distinct t cost `O(1/(t t′))` jointly by dropping all exclusions. Thus a proportion `≫w^−4` in the conditioned q class has a suitable t by the second moment.

Finally for `r|m`, `r>L²`, exclude `r|H`. If `r|P` no exclusion is needed. Through `L⁴` the conditional class bound costs `O(1/r)` per prime. Above `L⁴` the trivial count `O(Q/(lr)+1)` per prime costs `O(L/r+lL/Q)` in proportion, and there are `O(L)` primes throughout. Thus the loss is `O(L^−1)` uniformly. Summing over l gives `≫Q/(L w⁴)` pairs `(l,q)`. Each q occurs `O(1)` times since the corresponding l divide the same `G≤p^.156`. No independence of the different l tests is needed.

## 3. Paying for the larger range

For the remaining pairs `p^.075≪W≤p^.1311`. At `k₀=(p+4W²)/t` we have `(W,x₀)=1` by (3) and `t x₀=p(t+1)/4+W²`. This is a direct level by the sizes and `t≡3 mod 4`. Apply §1 with `Y=p^.1311`. At most `p^.0488·p^{o(1)}` W must be deleted, which is affordable **even at each fixed P**. Indeed for fixed W we have

    H²≡−m mod W,       (W,m)=1.

The gcd follows from `(m,H)=1` and `20G=m+H²`. There are `p^{o(1)}` such unit root classes (including the 2-part). Since `W>17X`, each fixes at most one H in the range, hence also q and l. Thus the deletion leaves `≫Q/(L w⁴)` pairs. This is where the total over bad roots, not just a density statement among possible W, matters.

PUSH (3) at `h=5, y=H` gives `k₁=(p H²+4G)/m`, debt H and full credit `Gd` paying W. In PUSH §1 we have `4∤d`, `(H,G)=1`, and the numerical sufficient inequality there holds since `5·.156+2·.05=.88<1` (use `G≪m`, `x₁/k₁≤m/(2H²)`, `k₁≥pH²/m`). There is no need to change any later parameters. Exactly as in PUSH §3, the unrestricted q-discrepancy estimate of MESH §2 deletes an exponentially small fraction in w, hence is compatible with the new `≫w^−4` supply. It gives the same weighted launch and the remaining deductions of THREE §§1–2. No part of those deductions requires the factor l to remain in later credits. ∎
